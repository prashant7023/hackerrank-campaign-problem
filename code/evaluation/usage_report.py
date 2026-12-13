"""Write evaluation/usage_report.md from the usage file the agent writes at the end of a run.

    python code/evaluation/usage_report.py --usage code/runs/output_usage.json
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from agent.llm import PRICES, Usage  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--usage", default=str(HERE.parent / "runs" / "output_usage.json"))
    ap.add_argument("--report", default=str(HERE / "usage_report.md"))
    a = ap.parse_args()
    run = json.loads(Path(a.usage).read_text(encoding="utf-8"))
    n = run["requests"]
    rows, tot = [], {"calls": 0, "cache_hits": 0, "in": 0, "out": 0, "cost": 0.0}
    for model, m in run["usage"].items():
        inp = m["input_tokens"] + m["cache_write_tokens"] + m["cache_read_tokens"]
        cost = Usage.cost(model, m)
        rows.append(f"| {run['backend']} | {model} | {m['calls']} | {m['cache_hits']} | {m['input_tokens']:,} | "
                    f"{m['cache_write_tokens']:,} | {m['cache_read_tokens']:,} | {inp:,} | {m['output_tokens']:,} | "
                    f"{inp + m['output_tokens']:,} | ${cost:,.2f} |")
        tot["calls"] += m["calls"]
        tot["cache_hits"] += m["cache_hits"]
        tot["in"] += inp
        tot["out"] += m["output_tokens"]
        tot["cost"] += cost
    total_tokens = tot["in"] + tot["out"]
    price_lines = [f"| {k} | ${v[0]:.2f} | ${v[1]:.2f} | ${v[2]:.3f} | ${v[3]:.2f} |" for k, v in PRICES.items()
                   if k in run["usage"]]
    md = f"""# Token usage and cost report

Run: the full scored run that produced the submitted `output.csv` ({n} requests, {run['written']} rows written,
{len(run['failures'])} failed cases). Planner model `{run['model']}` at effort `{run['effort']}`, called through
the `{run['backend']}` backend (`claude_cli` = Claude Code headless mode with its default system prompt replaced
and all tools disabled, so each call is one plain model request; `anthropic` = Anthropic Messages API).

Evidence retrieval, metric computation, default allocation, verification and the evaluator use no model calls.
Each request makes one planning call (with attached video frames / images), plus one repair call only when the
deterministic verifier finds a violation. Cached responses (same prompt hash) are counted as calls with their
original tokens and listed in the cache-hits column; the scored run is a fresh run.

## Per model

| Provider / backend | Model | Calls | Cache hits | Uncached input | Cache write | Cache read | Total input | Output | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|---|---|---|---|---|
{chr(10).join(rows)}

## Totals

| Metric | Value |
|---|---|
| Requests in run | {n} |
| Model calls | {tot['calls']} |
| Input tokens (incl. cache write/read) | {tot['in']:,} |
| Output tokens | {tot['out']:,} |
| Total tokens | {total_tokens:,} |
| Average tokens per request | {total_tokens / max(1, n):,.0f} |
| Estimated total cost | ${tot['cost']:,.2f} |
| Estimated cost per request | ${tot['cost'] / max(1, n):,.4f} |

## Price basis (USD per 1M tokens, Anthropic list prices)

| Model | Input | Output | Cache write | Cache read |
|---|---|---|---|---|
{chr(10).join(price_lines)}

Costs are estimates from token counts x list price. Through the `claude_cli` backend the calls were billed to a
Claude subscription rather than per token, so the figures show what the same run costs on the API.
"""
    Path(a.report).write_text(md, encoding="utf-8")
    print(f"[usage] wrote {a.report}: {tot['calls']} calls, {total_tokens:,} tokens, ${tot['cost']:.2f}")


if __name__ == "__main__":
    main()
