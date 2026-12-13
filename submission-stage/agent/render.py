"""Turn a verified plan + evidence pack into one output.csv row (compact single-line JSON cells)."""
from __future__ import annotations

import json

OUTPUT_COLUMNS = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
                  "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]


def num(x):
    if isinstance(x, float):
        x = round(x, 2)
        return int(x) if x == int(x) else x
    return x


def _clean(o):
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_clean(v) for v in o]
    return num(o)


def dumps(o) -> str:
    return json.dumps(_clean(o), ensure_ascii=False, separators=(",", ":"))


def _objs(x) -> list:
    return [v for v in (x or []) if isinstance(v, dict)]


def render_row(req: dict, pack: dict, plan: dict) -> dict:
    budget = pack["case"]["budget_usd"]
    allocs = [{"ad_variant_id": a["ad_variant_id"], "scope": {"scope_id": a["scope_id"]},
               "allocation_usd": a["allocation_usd"]} for a in plan.get("allocations") or []]
    spent = sum(a["allocation_usd"] for a in allocs)
    base = pack["decision_metrics"]
    base_keys = {(m["ad_variant_id"], m["scope"]["scope_id"], m["primary"]["name"]) for m in base}
    extras = []
    for m in _objs(plan.get("decision_metrics_extra")):
        sc = m.get("scope") if isinstance(m.get("scope"), dict) else {"scope_id": m.get("scope_id")}
        prim = m.get("primary") if isinstance(m.get("primary"), dict) else {}
        if (m.get("ad_variant_id"), sc.get("scope_id"), prim.get("name")) in base_keys:
            continue  # model restated a computed row: keep the computed one only
        m = {k: v for k, v in m.items() if k != "scope_id"}
        m["scope"] = sc
        extras.append(m)
    metrics = base + extras
    refs, seen = [], set()
    for r in _objs(plan.get("evidence_refs")) + pack["base_refs"]:
        if r.get("source_id") and r["source_id"] not in seen:
            seen.add(r["source_id"])
            refs.append({"source_id": r["source_id"], "detail": str(r.get("detail", ""))})
    rationale = " ".join(str(plan.get("rationale") or pack.get("default_rationale", "")).split())
    return {
        "case_id": req["case_id"],
        "allocations_json": dumps(allocs),
        "unallocated_budget_usd": num(round(budget - spent, 2)),
        "decision_metrics_json": dumps(metrics),
        "creative_recommendations_json": dumps(_objs(plan.get("creative_recommendations"))),
        "comparisons_json": dumps(_objs(plan.get("comparisons"))),
        "evidence_refs_json": dumps(refs),
        "rationale": rationale,
    }
