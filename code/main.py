"""Campaign-plan agent: one plan per marketing request -> output.csv.

    python code/main.py                       # full run on dataset/marketing_requests.csv -> output.csv
    python code/main.py --requests dataset/sample_marketing_requests.csv --out code/runs/sample_output.csv

Pipeline per case (see README.md):
  retrieve evidence (tools) -> compute metrics + default allocation (code) -> inspect creatives (vision)
  -> plan (LLM) -> verify (code) -> repair (LLM, once) -> clip (code) -> render output row + trace.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from agent.evidence import build_pack  # noqa: E402
from agent.llm import LLM, Usage  # noqa: E402
from agent.planner import plan_case  # noqa: E402
from agent.render import render_row, OUTPUT_COLUMNS  # noqa: E402
from agent.store import Store  # noqa: E402


def run_case(req: dict, store_root: Path, llm: LLM, args, trace_dir: Path) -> dict:
    store = Store(store_root) if args.isolated_store else SHARED["store"]
    store.trace = []
    t0 = time.time()
    pack = build_pack(store, req)
    plan, steps = plan_case(req, pack, store, llm, model=args.model, effort=args.effort,
                            media_dir=HERE / "runs" / "frames", use_vision=not args.no_vision)
    row = render_row(req, pack, plan)
    trace = {"case_id": req["case_id"], "seconds": round(time.time() - t0, 1), "tool_calls": store.trace,
             "default_allocation": pack["default_allocation"], "steps": steps, "final_row": row}
    (trace_dir / f"{req['case_id']}.json").write_text(json.dumps(trace, indent=1, default=str), encoding="utf-8")
    return row


SHARED: dict = {}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default=str(HERE.parent / "dataset"))
    ap.add_argument("--requests", default=None, help="defaults to <dataset>/marketing_requests.csv")
    ap.add_argument("--out", default=str(HERE.parent / "output.csv"))
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--effort", default="medium")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--cases", default="", help="comma-separated case_ids to run")
    ap.add_argument("--no-vision", action="store_true")
    ap.add_argument("--isolated-store", action="store_true")
    args = ap.parse_args()

    root = Path(args.dataset)
    reqs = Store.read_requests(args.requests or root / "marketing_requests.csv")
    if args.cases:
        want = set(args.cases.split(","))
        reqs = [r for r in reqs if r["case_id"] in want]
    if args.limit:
        reqs = reqs[: args.limit]
    run_name = Path(args.out).stem
    trace_dir = HERE / "runs" / "traces" / run_name
    trace_dir.mkdir(parents=True, exist_ok=True)
    usage = Usage()
    llm = LLM(HERE / "runs" / "llm_cache", usage)
    SHARED["store"] = Store(root)
    if args.workers > 1:
        args.isolated_store = True  # each worker gets its own trace list
    print(f"[agent] {len(reqs)} cases, model={args.model}, backend={llm.backend}, workers={args.workers}", flush=True)

    rows: dict[str, dict] = {}
    failures = {}
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(run_case, r, root, llm, args, trace_dir): r for r in reqs}
        for i, f in enumerate(as_completed(futs), 1):
            r = futs[f]
            try:
                rows[r["case_id"]] = f.result()
            except Exception as e:  # noqa: BLE001 - one bad case must not sink the run; it is reported
                failures[r["case_id"]] = "".join(traceback.format_exception(e))[-2000:]
                print(f"[agent] FAILED {r['case_id']}: {e}", flush=True)
            if i % 10 == 0 or i == len(reqs):
                print(f"[agent] {i}/{len(reqs)} done", flush=True)

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        w.writeheader()
        for r in reqs:
            if r["case_id"] in rows:
                w.writerow(rows[r["case_id"]])
    run_meta = {"requests": len(reqs), "written": len(rows), "failures": failures, "model": args.model,
                "effort": args.effort, "backend": llm.backend, "usage": usage.by_model,
                "est_cost_usd": {m: round(Usage.cost(m, v), 4) for m, v in usage.by_model.items()}}
    (HERE / "runs" / f"{run_name}_usage.json").write_text(json.dumps(run_meta, indent=1), encoding="utf-8")
    print(f"[agent] wrote {len(rows)}/{len(reqs)} rows to {args.out}; failures={len(failures)}", flush=True)
    print(json.dumps(run_meta["est_cost_usd"]), flush=True)


if __name__ == "__main__":
    main()
