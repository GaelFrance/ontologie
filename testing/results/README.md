# Results of the agent tests

One file per run, named `<date>-<label>-<tag>.md`. The latest file of a set is the baseline for its next run ([process, section 7](../process.md)). The answers and grades themselves stay outside the repository.

Answering model in runs 1 to 3: a smaller model standing in for an in-house model, answers capped at 250 words. Graders: three independent graders on a stronger model per run.

| Run | Date | Ontology | Set | Score | Perfect | Other | File |
|---|---|---|---|---|---|---|---|
| 1 | 2026-12-01 | v0.3.4 | Synthetic 75 and hub 29 | 85.2% | 35 of 104 | — | per question in run 3's file |
| 2 | 2026-12-02 | decision 42 branch (before v0.3.5) | Synthetic 75 and hub 29 | 90.6% | 56 of 104 | — | per question in run 3's file |
| Robustness | 2026-12-02 | v0.3.5 | Regression, 18 × 3 versions | 92.4% | 32 of 54 | Outcome met 45 of 54 | [2026-12-02-robustness-v0.3.5.md](2026-12-02-robustness-v0.3.5.md) |
| 3 | 2026-12-03 | v0.3.11 | Synthetic 75 and hub 29 | 92.5% (synthetic 95.0%, hub 86.2%) | 61 of 104 | Hub: 9 pass, 17 partial, 3 fail | [2026-12-03-run-3-v0.3.11.md](2026-12-03-run-3-v0.3.11.md) |

What each run led to: run 1 → decision 42 (Load with section, aliases; v0.3.5); robustness → decision 43 (v0.3.6); run 3 → decision 46 (v0.3.12). The baselines predate those last fixes, so the next run on v0.3.12 or later should score at least as well.
