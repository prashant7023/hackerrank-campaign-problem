# Campaign-plan agent: "Are the Campaigns Working?"

The agent reads each marketing request and decides which ads to fund, where to run them and how to split the
budget. It then proposes creative edits and A/B tests and explains the plan. It writes one row per request to
`output.csv`.

## Setup

Python 3.10+ is required.

```bash
pip install -r code/requirements.txt
```

Model access works in either of two ways:

- **Anthropic API:** set `ANTHROPIC_API_KEY` (or sign in with `ant auth login`). The agent then calls the
  Messages API through the official `anthropic` SDK.
- **Claude Code CLI:** if no key is set, the agent calls the local `claude` CLI in headless mode (`claude -p`).
  It replaces the CLI's system prompt and disables every built-in tool, so each call is one plain model request.

To force a backend, set `LLM_BACKEND=anthropic` or `LLM_BACKEND=claude_cli`.

## Reproduce `output.csv`

Extract `code.zip` into a folder named `code/` at the root of the starter repository, so the kickoff
`dataset/` folder sits beside it. Then run from the repository root:

```bash
python code/main.py --workers 12
python code/evaluation/main.py --out output.csv --report code/evaluation/evaluation.md
python code/evaluation/usage_report.py --usage code/runs/output_usage.json
```

Useful options:

- `--requests` picks a different request file.
- `--cases case_01,case_02` runs selected cases only.
- `--model` and `--effort` change the planner, which defaults to `claude-opus-5-5` at `medium` effort.
- `--no-vision` turns off image and frame input.

Sample check against the 37 worked answers:

```bash
python code/main.py --requests dataset/sample_marketing_requests.csv --out code/runs/sample_output.csv
python code/evaluation/main.py --requests dataset/sample_marketing_requests.csv \
  --out code/runs/sample_output.csv --gold dataset/sample_output.csv --report code/evaluation/sample_evaluation.md
```

## How it works

```
request ──► tools: brief, case scopes, deliveries, outcome / secondary reports, ad limits,
            ads + media, A/B tests, video segments, peer ads           (agent/store.py)
        ──► evidence pack: cutoff filtering, metrics, caps, default allocation (agent/evidence.py)
        ──► creative inspection: video frames at segment midpoints, image stills (agent/media.py)
        ──► planner LLM: reads request + brief + pack + creatives, returns a JSON plan (agent/planner.py)
        ──► verifier: budget, caps, eligibility, evidence status, cited ids (agent/verify.py)
              └─ on violations: one repair call with the error list; anything still invalid is clipped
        ──► renderer: the 8 output columns, compact JSON (agent/render.py) + per-case trace
```

**Code does the numbers and the LLM does the judgment.** The code applies the cutoff rules:

- A report counts only if it was published by `as_of`.
- For revisions, the latest visible row wins.
- A NULL count with a `settles_on` date means the result is pending.
- The governing ad limit is the latest one in effect at `as_of`. A "next release" that takes effect later
  can't back today's booking.

It also computes these metrics:

- cost per outcome: spend ÷ qualifying outcomes
- net value: outcomes × (value − incentive) − spend, ranked per ad dollar
- confirmed outcomes
- the secondary rate: numerator ÷ denominator × 100, checked against the limit (equality passes)

Finally, the code builds a default allocation. It runs a greedy fill over passing (ad, scope) pairs, bounded by
each pair's ad limit, the remaining room in its scope, and the remaining budget. This default alone reproduces
all 37 worked answers.

The planner model (Opus 5.5) reads the request text. Many scored requests add rules the default can't see, such
as minimum confirmed outcomes, a reference extract, shared caps, whole blocks or reservations, signed
contribution figures, audited-rate conditions, per-arm test minimums, or creative conditions to check against
the copy and artwork. The model applies those rules. It also writes creative recommendations from the frames
and segment data, analyzes completed A/B tests, designs proposed tests with cost and timing feasibility, and
writes the rationale.

The model never retypes computed metrics. The `decision_metrics_json` rows are rendered from the pack, and the
model can only add rows for new metrics the request defines, such as projections.

**How comparison results are used.** Completed tests visible at `as_of` go into the pack with both arms,
their deliveries, and what changed and what was held fixed. The arms' metrics are the computed (ad, scope)
rows. The model reports each relevant test as `analyzed` and states each arm's primary and secondary results
and whether the test changes the plan. It gives a creative element credit only when the test isolates that
element. Proposed tests are kept separate from the rollout: their cost never changes `unallocated_budget_usd`.

**Evaluator** (`evaluation/main.py`). It rebuilds every case's evidence independently of the agent run and
checks four things:

1. **Evidence:** cited ids exist and were published by `as_of`, and funded pairs cite their outcome and
   secondary records.
2. **Reasoning:** reported metrics equal the recomputed values, analyzed tests are real completed tests, and
   the test arithmetic is consistent.
3. **Decision:** budget, scope caps, governing ad limits, eligibility, client ads only, and settled, passing
   evidence.
4. **Output contract.**

It writes one verdict per case to `evaluation/evaluation.md`. With `--gold` it also scores agreement with
the worked answers. On the 37 samples, allocations, unallocated budget, decision metrics, and analyzed and
proposed tests all match 37/37 (`evaluation/sample_evaluation.md`).

## Reproducibility and cost

- Model replies are cached in `code/runs/llm_cache/`, keyed by the prompt hash, so reruns of the same inputs
  give identical output at no cost. A fresh run can differ slightly in wording and in judgment calls on
  ambiguous requests. Hard limits are always enforced by the verifier.
- Per-case traces in `runs/traces/<run>/<case_id>.json` record every tool call with its returned ids, the
  default allocation, the images shown, the verifier errors, any repair and clipping, and the final row.
- See `evaluation/usage_report.md` for calls, tokens and estimated cost of the scored run. That was about
  $0.13 per request at Opus 5.5 list prices, with one model call per request in most cases.
