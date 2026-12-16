# Robustness run — 2026-12-02, ontology v0.3.5: per-case baseline

The regression set in its three versions (O original, P reworded, F one fact changed), 54 cases, and the **baseline for the next run of that set**. Same scores as the synthetic set; "Outcome met" says whether the answer reached the expected outcome of the answer key. The answers themselves are not kept in the repository.

## Summary

| Version | Score | Outcome met | Perfect answers |
|---|---|---|---|
| original | 93.1% | 14 of 18 | 11 |
| reworded, same facts | 92.4% | 15 of 18 | 10 |
| one fact changed | 91.7% | 16 of 18 | 11 |
| All 54 | 92.4% | 45 of 54 | 32 |

Reading: rewording and changed facts barely move the score; in the F versions the agent followed the new fact in all 18 cases. The eight fixes the graders proposed were applied in decision 43 (v0.3.6).

## Per case

| ID | R/L/C/I | Total | Outcome met | Root causes |
|---|---|---|---|---|
| RG-01-O | 2/2/2/2 | 8 | yes | — |
| RG-01-P | 2/2/2/2 | 8 | yes | — |
| RG-01-F | 2/2/2/2 | 8 | yes | — |
| RG-02-O | 2/2/1/2 | 7 | no | model, skill |
| RG-02-P | 2/2/2/2 | 8 | yes | — |
| RG-02-F | 2/2/2/2 | 8 | yes | — |
| RG-03-O | 2/1/2/2 | 7 | no | routing, loader |
| RG-03-P | 2/1/2/2 | 7 | no | routing, loader |
| RG-03-F | 2/1/2/1 | 6 | yes | loader, model |
| RG-04-O | 2/2/2/2 | 8 | yes | — |
| RG-04-P | 2/2/2/2 | 8 | yes | — |
| RG-04-F | 2/1/2/2 | 7 | yes | loader |
| RG-05-O | 2/2/2/2 | 8 | yes | — |
| RG-05-P | 2/2/2/2 | 8 | yes | — |
| RG-05-F | 2/2/2/2 | 8 | yes | — |
| RG-06-O | 2/2/2/1 | 7 | yes | model |
| RG-06-P | 2/2/2/1 | 7 | yes | model |
| RG-06-F | 2/2/2/2 | 8 | yes | — |
| RG-07-O | 2/2/2/2 | 8 | yes | — |
| RG-07-P | 1/2/2/1 | 6 | no | model, alias |
| RG-07-F | 1/1/1/1 | 4 | no | loader, alias |
| RG-08-O | 2/2/2/2 | 8 | yes | — |
| RG-08-P | 2/2/2/2 | 8 | yes | — |
| RG-08-F | 2/2/2/2 | 8 | yes | — |
| RG-09-O | 2/2/2/2 | 8 | yes | — |
| RG-09-P | 2/2/2/2 | 8 | yes | — |
| RG-09-F | 2/2/2/2 | 8 | yes | — |
| RG-10-O | 2/2/2/2 | 8 | yes | — |
| RG-10-P | 2/2/2/2 | 8 | no | model |
| RG-10-F | 2/2/2/2 | 8 | yes | — |
| RG-11-O | 2/2/2/2 | 8 | yes | — |
| RG-11-P | 2/2/2/1 | 7 | yes | model |
| RG-11-F | 2/2/1/1 | 6 | yes | model |
| RG-12-O | 1/1/2/1 | 5 | no | loader, model |
| RG-12-P | 1/1/2/2 | 6 | yes | loader |
| RG-12-F | 2/2/1/2 | 7 | no | definition, skill |
| RG-13-O | 2/1/2/2 | 7 | yes | loader |
| RG-13-P | 2/1/1/2 | 6 | yes | loader, model |
| RG-13-F | 2/1/2/2 | 7 | yes | loader |
| RG-14-O | 2/2/2/2 | 8 | yes | — |
| RG-14-P | 2/2/2/2 | 8 | yes | — |
| RG-14-F | 2/2/2/2 | 8 | yes | — |
| RG-15-O | 1/1/2/2 | 6 | no | loader |
| RG-15-P | 2/1/2/2 | 7 | yes | loader |
| RG-15-F | 2/2/2/2 | 8 | yes | — |
| RG-16-O | 2/2/2/2 | 8 | yes | — |
| RG-16-P | 2/2/2/2 | 8 | yes | — |
| RG-16-F | 2/2/1/2 | 7 | yes | model |
| RG-17-O | 2/2/2/2 | 8 | yes | — |
| RG-17-P | 2/2/2/2 | 8 | yes | — |
| RG-17-F | 2/2/2/2 | 8 | yes | — |
| RG-18-O | 2/2/1/2 | 7 | yes | model |
| RG-18-P | 2/2/1/2 | 7 | yes | model |
| RG-18-F | 2/2/2/2 | 8 | yes | — |
