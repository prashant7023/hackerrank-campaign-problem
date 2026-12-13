# Evaluation report

Run file: `sample_output.csv` - 37 rows for 37 requests.

Each case's evidence pack is rebuilt independently from the dataset (no LLM) and the agent's row is checked for evidence (cited ids exist and were published by `as_of`; funded pairs cite their records), reasoning (metrics equal recomputed values; analyzed tests are real; test feasibility arithmetic), decision (budget, scope caps, governing ad limits, eligibility, client ads only, settled and passing evidence) and the output contract. FAIL = a hard check failed; WARN = soft issues only.

## Summary

| Verdict | Cases |
|---|---|
| PASS | 37 |
| WARN | 0 |
| FAIL | 0 |

Contract checks: all passed.

Plans that depart from the rule-based default allocation (LLM applied a request-specific rule): 0.

## Agreement with worked answers

| Check | Match |
|---|---|
| allocations | 37/37 |
| unallocated | 37/37 |
| metrics | 37/37 |
| analyzed_tests | 37/37 |
| proposed_tests | 37/37 |
| mean evidence recall | 0.59 |

## Verdict per case

| case_id | verdict | reason | steps |
|---|---|---|---|
| case_01 | PASS | all checks passed | 47 tool calls; plan -> verify -> clip |
| case_02 | PASS | all checks passed | 109 tool calls; plan -> verify -> clip |
| case_03 | PASS | all checks passed | 129 tool calls; plan -> verify -> clip |
| case_04 | PASS | all checks passed | 129 tool calls; plan -> verify -> clip |
| case_05 | PASS | all checks passed | 129 tool calls; plan -> verify -> clip |
| case_06 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_07 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_08 | PASS | all checks passed | 109 tool calls; plan -> verify -> clip |
| case_09 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_10 | PASS | all checks passed | 109 tool calls; plan -> verify -> clip |
| case_11 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_12 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_13 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_14 | PASS | all checks passed | 109 tool calls; plan -> verify -> clip |
| case_15 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_16 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_17 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_18 | PASS | all checks passed | 94 tool calls; plan -> verify -> clip |
| case_19 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_20 | PASS | all checks passed | 139 tool calls; plan -> verify -> clip |
| case_21 | PASS | all checks passed | 109 tool calls; plan -> verify -> clip |
| case_22 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_23 | PASS | all checks passed | 119 tool calls; plan -> verify -> clip |
| case_24 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_25 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_26 | PASS | all checks passed | 119 tool calls; plan -> verify -> clip |
| case_27 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_28 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_29 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_30 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_31 | PASS | all checks passed | 89 tool calls; plan -> verify -> clip |
| case_32 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_33 | PASS | all checks passed | 41 tool calls; plan -> verify -> clip |
| case_34 | PASS | all checks passed | 31 tool calls; plan -> verify -> clip |
| case_35 | PASS | all checks passed | 31 tool calls; plan -> verify -> clip |
| case_636 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
| case_637 | PASS | all checks passed | 16 tool calls; plan -> verify -> clip |
