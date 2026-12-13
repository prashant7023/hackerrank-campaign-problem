# Token usage and cost report

Run: the full scored run that produced the submitted `output.csv` (500 requests, 500 rows written,
0 failed cases). Planner model `claude-opus-5-5` at effort `medium`, called through
the `claude_cli` backend (`claude_cli` = Claude Code headless mode with its default system prompt replaced
and all tools disabled, so each call is one plain model request; `anthropic` = Anthropic Messages API).

Evidence retrieval, metric computation, default allocation, verification and the evaluator use no model calls.
Each request makes one planning call (with attached video frames / images), plus one repair call only when the
deterministic verifier finds a violation. Cached responses (same prompt hash) are counted as calls with their
original tokens and listed in the cache-hits column; the scored run is a fresh run.

## Per model

| Provider / backend | Model | Calls | Cache hits | Uncached input | Cache write | Cache read | Total input | Output | Total tokens | Est. cost (USD) |
|---|---|---|---|---|---|---|---|---|---|---|
| claude_cli | claude-opus-5-5 | 512 | 0 | 1,024 | 4,068,160 | 1,270,272 | 5,339,456 | 980,055 | 6,319,511 | $40.20 |

## Totals

| Metric | Value |
|---|---|
| Requests in run | 500 |
| Model calls | 512 |
| Input tokens (incl. cache write/read) | 5,339,456 |
| Output tokens | 980,055 |
| Total tokens | 6,319,511 |
| Average tokens per request | 12,639 |
| Estimated total cost | $40.20 |
| Estimated cost per request | $0.0804 |

## Price basis (USD per 1M tokens, Anthropic list prices)

| Model | Input | Output | Cache write | Cache read |
|---|---|---|---|---|
| claude-opus-5-5 | $4.00 | $20.00 | $5.000 | $0.20 |

Costs are estimates from token counts x list price. Through the `claude_cli` backend the calls were billed to a
Claude subscription rather than per token, so the figures show what the same run costs on the API.
