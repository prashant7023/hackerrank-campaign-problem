"""Evaluator for the campaign-plan agent.

    python code/evaluation/main.py --out output.csv                                   # scored run
    python code/evaluation/main.py --requests dataset/sample_marketing_requests.csv \
        --out code/runs/sample_output.csv --gold dataset/sample_output.csv --report code/evaluation/sample_evaluation.md

For every case it rebuilds the evidence pack independently of the agent's run (same tools, no LLM) and checks:
  Evidence  - cited ids exist and were published by as_of; funded pairs cite their outcome + secondary records.
  Reasoning - reported metrics equal the recomputed ones; analyzed tests are real completed tests at as_of;
              proposed-test feasibility arithmetic is consistent (available = budget - rollout, fits = cost<=available).
  Decision  - budget, scope caps, governing ad limits, eligibility, client-only ads, settled + passing evidence.
  Contract  - header, case coverage, JSON arrays of objects, unallocated = budget - allocations.
With --gold it also scores against worked answers (allocations, unallocated, metric flags, evidence recall).
Verdicts: PASS (no issues), WARN (soft issues only), FAIL (any hard issue).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from agent.evidence import build_pack  # noqa: E402
from agent.render import OUTPUT_COLUMNS  # noqa: E402
from agent.store import Store  # noqa: E402
from agent.verify import check_plan  # noqa: E402

JSON_COLS = [c for c in OUTPUT_COLUMNS if c.endswith("_json")]


def close(a, b, tol=0.011):
    if a is None or b is None:
        return a is None and b is None
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return a == b


def evaluate_case(req: dict, row: dict | None, pack: dict, gold: dict | None) -> dict:
    hard, soft, notes = [], [], []
    if row is None:
        return {"verdict": "FAIL", "hard": ["no output row"], "soft": [], "notes": [], "gold": None}
    parsed = {}
    for col in JSON_COLS:
        try:
            v = json.loads(row[col])
            if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
                hard.append(f"{col} is not an array of objects")
            parsed[col] = v if isinstance(v, list) else []
        except (json.JSONDecodeError, TypeError):
            hard.append(f"{col} is not valid JSON")
            parsed[col] = []
    allocs = parsed["allocations_json"]
    budget = pack["case"]["budget_usd"]
    total = sum(float(a.get("allocation_usd") or 0) for a in allocs)
    try:
        unalloc = float(row["unallocated_budget_usd"])
        if not close(unalloc, budget - total):
            hard.append(f"unallocated {unalloc} != budget {budget} - allocations {total}")
    except (TypeError, ValueError):
        hard.append("unallocated_budget_usd is not a number")

    # Decision: reuse the agent's hard checks against an independently rebuilt pack.
    plan = {"allocations": [{"ad_variant_id": a.get("ad_variant_id"), "scope_id": (a.get("scope") or {}).get("scope_id"),
                             "allocation_usd": a.get("allocation_usd")} for a in allocs],
            "evidence_refs": parsed["evidence_refs_json"], "comparisons": parsed["comparisons_json"]}
    for e in check_plan(plan, pack):
        (soft if "evidence_refs cites" in e else hard).append(e)

    # Evidence coverage: each funded pair should cite its outcome and secondary records.
    cited = {r.get("source_id") for r in parsed["evidence_refs_json"]}
    cands = {(c["ad_variant_id"], c["scope_id"]): c for c in pack["candidates"]}
    for a in plan["allocations"]:
        c = cands.get((a["ad_variant_id"], a["scope_id"]))
        if c and not (set(c["source_ids"]) & cited):
            soft.append(f"funded {a['ad_variant_id']}/{a['scope_id']} cites none of its outcome/secondary records")

    # Reasoning: reported metrics must match recomputed values.
    recomputed = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in pack["decision_metrics"]}
    for m in parsed["decision_metrics_json"]:
        sc = m.get("scope") if isinstance(m.get("scope"), dict) else {}
        key = (str(m.get("ad_variant_id")), str(sc.get("scope_id")))
        r = recomputed.get(key)
        if not r or (m.get("primary") or {}).get("name") != r["primary"]["name"]:
            continue  # extra metrics (projections, custom rates) are allowed; only canonical rows are checked
        for part in ("primary", "secondary"):
            got, exp = (m.get(part) or {}), r[part]
            if not close(got.get("value"), exp["value"]) or got.get("status") != exp["status"]:
                hard.append(f"{key} {part} {got.get('value')}/{got.get('status')} != recomputed {exp['value']}/{exp['status']}")
        if (m.get("secondary") or {}).get("meets_limit") != r["secondary"]["meets_limit"]:
            hard.append(f"{key} meets_limit mismatch")
    for cmp in parsed["comparisons_json"]:
        if cmp.get("status") == "proposed" and "estimated_cost_usd" in cmp:
            avail, est = cmp.get("available_for_test_usd"), cmp.get("estimated_cost_usd")
            if avail is not None and not close(avail, budget - total, 0.6):
                soft.append(f"available_for_test_usd {avail} != budget - rollout {budget - total}")
            if isinstance(est, (int, float)) and isinstance(avail, (int, float)) and "fits_budget" in cmp \
                    and cmp["fits_budget"] != (est <= avail + 1e-9):
                hard.append(f"fits_budget {cmp['fits_budget']} inconsistent with cost {est} vs available {avail}")
    if not str(row.get("rationale", "")).strip():
        hard.append("empty rationale")

    default = sorted((a["ad_variant_id"], a["scope_id"], round(a["allocation_usd"])) for a in pack["default_allocation"])
    got = sorted((a["ad_variant_id"], a["scope_id"], round(float(a["allocation_usd"] or 0))) for a in plan["allocations"])
    if got != default:
        notes.append(f"plan departs from the rule-based default {default}")

    g = None
    if gold:
        gal = sorted((a["ad_variant_id"], a["scope"]["scope_id"], round(a["allocation_usd"]))
                     for a in json.loads(gold["allocations_json"]))
        gm = {(m["ad_variant_id"], m["scope"]["scope_id"]): m for m in json.loads(gold["decision_metrics_json"])}
        om = {}
        for m in parsed["decision_metrics_json"]:  # canonical rows only (same primary metric as the objective)
            if (m.get("primary") or {}).get("name") == pack["case"]["objective"]:
                sc = m.get("scope") if isinstance(m.get("scope"), dict) else {}
                om.setdefault((str(m.get("ad_variant_id")), str(sc.get("scope_id"))), m)
        flags_ok = all(k in om and (om[k].get("secondary") or {}).get("meets_limit") == v["secondary"].get("meets_limit")
                       and close((om[k].get("primary") or {}).get("value"), v["primary"].get("value")) for k, v in gm.items())
        gref = {r["source_id"] for r in json.loads(gold["evidence_refs_json"])}
        gcmp = Counter(c.get("status") for c in json.loads(gold["comparisons_json"]))
        ocmp = Counter(c.get("status") for c in parsed["comparisons_json"])
        g = {"allocations": got == gal, "unallocated": close(float(row["unallocated_budget_usd"] or 0),
                                                             float(gold["unallocated_budget_usd"])),
             "metrics": flags_ok, "evidence_recall": round(len(gref & cited) / max(1, len(gref)), 2),
             "analyzed_tests": gcmp["analyzed"] == ocmp["analyzed"], "proposed_tests": gcmp["proposed"] == ocmp["proposed"]}
        if not g["allocations"]:
            hard.append(f"allocations differ from worked answer {gal}")
        if not g["metrics"]:
            soft.append("decision metrics differ from worked answer")
    verdict = "FAIL" if hard else "WARN" if soft else "PASS"
    return {"verdict": verdict, "hard": hard, "soft": soft, "notes": notes, "gold": g}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default=str(HERE.parent.parent / "dataset"))
    ap.add_argument("--requests", default=None)
    ap.add_argument("--out", default=str(HERE.parent.parent / "output.csv"))
    ap.add_argument("--gold", default=None)
    ap.add_argument("--report", default=str(HERE / "evaluation.md"))
    ap.add_argument("--traces", default=None, help="trace dir of the run (for step counts)")
    args = ap.parse_args()
    root = Path(args.dataset)
    store = Store(root)
    reqs = Store.read_requests(args.requests or root / "marketing_requests.csv")
    with open(args.out, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        header = rd.fieldnames
        rows = {r["case_id"]: r for r in rd}
    gold = {}
    if args.gold:
        with open(args.gold, encoding="utf-8", newline="") as f:
            gold = {r["case_id"]: r for r in csv.DictReader(f)}
    contract = []
    if header != OUTPUT_COLUMNS:
        contract.append(f"header {header} != {OUTPUT_COLUMNS}")
    extra = set(rows) - {r["case_id"] for r in reqs}
    if extra:
        contract.append(f"{len(extra)} rows for unknown case_ids")
    raw = Path(args.out).read_bytes()
    if b"\r\n" in raw:
        contract.append("file uses CRLF line endings")

    tdir = Path(args.traces) if args.traces else HERE.parent / "runs" / "traces" / Path(args.out).stem
    results = {}
    for r in reqs:
        pack = build_pack(store, r)
        res = evaluate_case(r, rows.get(r["case_id"]), pack, gold.get(r["case_id"]))
        tp = tdir / f"{r['case_id']}.json"
        if tp.exists():
            t = json.loads(tp.read_text(encoding="utf-8"))
            res["steps"] = f"{len(t['tool_calls'])} tool calls; " + " -> ".join(s["step"] for s in t["steps"])
        results[r["case_id"]] = res

    vc = Counter(v["verdict"] for v in results.values())
    lines = ["# Evaluation report", "",
             f"Run file: `{Path(args.out).name}` - {len(rows)} rows for {len(reqs)} requests.", "",
             "Each case's evidence pack is rebuilt independently from the dataset (no LLM) and the agent's row is "
             "checked for evidence (cited ids exist and were published by `as_of`; funded pairs cite their records), "
             "reasoning (metrics equal recomputed values; analyzed tests are real; test feasibility arithmetic), "
             "decision (budget, scope caps, governing ad limits, eligibility, client ads only, settled and passing "
             "evidence) and the output contract. FAIL = a hard check failed; WARN = soft issues only.", "",
             "## Summary", "", "| Verdict | Cases |", "|---|---|"]
    lines += [f"| {k} | {vc.get(k, 0)} |" for k in ("PASS", "WARN", "FAIL")]
    lines += ["", f"Contract checks: {'all passed' if not contract else '; '.join(contract)}.", ""]
    dep = sum(1 for v in results.values() if v["notes"])
    lines += [f"Plans that depart from the rule-based default allocation (LLM applied a request-specific rule): {dep}.", ""]
    if gold:
        gs = [v["gold"] for v in results.values() if v["gold"]]
        n = len(gs)
        lines += ["## Agreement with worked answers", "", "| Check | Match |", "|---|---|"]
        for k in ("allocations", "unallocated", "metrics", "analyzed_tests", "proposed_tests"):
            lines.append(f"| {k} | {sum(1 for g in gs if g[k])}/{n} |")
        lines.append(f"| mean evidence recall | {sum(g['evidence_recall'] for g in gs) / max(1, n):.2f} |")
        lines.append("")
    lines += ["## Verdict per case", "", "| case_id | verdict | reason | steps |", "|---|---|---|---|"]
    for r in reqs:
        v = results[r["case_id"]]
        reason = "; ".join(v["hard"] + v["soft"]) or ("all checks passed" + (" (" + v["notes"][0] + ")" if v["notes"] else ""))
        reason = reason.replace("|", "/")[:600]
        lines.append(f"| {r['case_id']} | {v['verdict']} | {reason} | {v.get('steps', '')} |")
    Path(args.report).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[eval] {dict(vc)} -> {args.report}")
    if gold:
        print("[eval] gold:", {k: sum(1 for v in results.values() if v['gold'] and v['gold'][k])
                               for k in ("allocations", "unallocated", "metrics", "analyzed_tests", "proposed_tests")})


if __name__ == "__main__":
    main()
