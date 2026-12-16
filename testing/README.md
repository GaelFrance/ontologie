# Testing the ontology with agents

Status: Draft, 2026-12-16

This folder holds everything needed to test how well AI agents answer business questions with the ontology: the questions, the answer keys, the procedure and the results of past runs. Any agent can rerun the tests, by hand without Python, and compare its results with the last run.

The tests use **synthetic questions only**: no real data, no firm facts, no client or internal system names. They test the ontology (meanings, aliases, Load with rows, layers, skills, ambiguity entries), not a business process.

## What is here

| File | What it holds | Who may read it |
|---|---|---|
| [process.md](process.md) | The procedure: when to run, roles, the prompts to paste, scoring, comparing with the baseline, recording results | Everyone |
| [questions/synthetic.md](questions/synthetic.md) | 75 synthetic questions across the eleven domains and cross-domain cases (PAR, IVC, SOM, EXE, GUA, CSA, MAC, FRC, REG, PTO, RSK, X) | The runner; an answering agent receives one question at a time |
| [questions/regression.md](questions/regression.md) | 18 regression questions with supplied facts, each in three versions (original, reworded, one fact changed): 54 cases (RG-01-O to RG-18-F) | The runner; an answering agent receives one case at a time |
| [questions/hub.md](questions/hub.md) | Where the 29 hub questions (EV-001-Q01 to EV-006-Q03) and their approved answers are | The runner |
| [answer-keys/](answer-keys/) | Expected skill, behaviour or outcome, concepts and criteria for each question | **Graders only, never an answering agent** |
| [results/](results/README.md) | Scores of each run and the per-question baseline for the next one | Everyone |
| `tools/load_context.py` | Optional: builds the context pack the loading recipe gives for one question (Python 3, standard library) | The runner |

## The sets

| Set | Questions | Use |
|---|---|---|
| Regression, original versions | 18 | Quick check after a release that changes aliases, Load with rows, layers, skills, required context or a meaning |
| Regression, all versions | 54 | Checks that answers follow the meanings and the facts, not the wording |
| Synthetic | 75 | Full check of every domain |
| Hub | 29 | Owner-approved expected answers on give-up, accounts, margin and fees; needs the hub repository |

## Results so far

| Run | Date | Ontology | Set | Score |
|---|---|---|---|---|
| 1 | 2026-12-01 | v0.3.4 | Synthetic and hub, 104 | 85.2% |
| 2 | 2026-12-02 | decision 42 branch | Synthetic and hub, 104 | 90.6% |
| Robustness | 2026-12-02 | v0.3.5 | Regression, 54 | 92.4% |
| 3 | 2026-12-03 | v0.3.11 | Synthetic and hub, 104 | 92.5% (synthetic 95.0%) |

Details and the per-question baseline: [results](results/README.md). Each run led to small fixes (decisions 42, 43 and 46); none added a concept.

## Rules

- An answering agent never sees an answer key, a result file or another agent's answer.
- Never change an answer key to fit an answer. A grader who thinks a criterion is wrong says so; the Ontology Lead decides, and the hub's expected answers change only with their owner.
- Question IDs are permanent: never renumber or reuse one; a withdrawn question stays listed with "Withdrawn".
- The answers that agents write are working files: they stay on a test branch or outside the repository and are never merged (phase gates: no worked question-to-answer demonstrations on main). Only the results file is merged.
- A fix found by a test goes through the normal change cycle of the [maintainer agent guide](../docs/maintainer-agent-guide.md); a meaning change needs a decision by a person.
