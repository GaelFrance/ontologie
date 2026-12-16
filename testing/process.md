# Process: testing the ontology with agents

Status: Draft, 2026-12-16

How to rerun the agent tests, grade them and compare with the last run. Every step can be done by an LLM agent by hand, through files it can read and write (for example through an MCP server on the repository); Python is optional. The rules of this folder are in its [README](README.md).

## 1. When to run

| Trigger | What to run |
|---|---|
| A release changes aliases, Load with rows, layers, required context, ambiguity entries, skills or a meaning | Regression set, original versions (18 questions), and the questions of the domains touched |
| Before a release is frozen, copied to another platform or given to new consuming agents | Everything: synthetic (75), regression all versions (54), hub (29) if the hub is available |
| The model of the consuming agents changes | Everything, on the new model |

## 2. Roles

Keep three roles apart. One agent may play the runner and the grader, but **never the answering agent as well**, and a grader never grades in the conversation that answered.

| Role | Who | Sees |
|---|---|---|
| Runner | A person or an agent that organises the run | Everything in this folder |
| Answering agent | The model the consuming agents will use (for example the firm's in-house model), in a fresh conversation | The ontology and one question at a time; nothing under `testing/` |
| Grader | The strongest model available, in a separate conversation | The answer key, the answers, the ontology |

The answering agent must answer as a real consuming agent would, following the [operating manual for agents](../docs/agent-operating-manual.md). If the platform can give it a copy of the ontology without the `testing/` folder, or a prepared context pack, use that; otherwise its instructions forbid opening `testing/`, and the runner checks in each answer's lookup list that it did not.

## 3. Prepare the run

1. **Release.** Test a released version: the tag in `VERSION`. Write the tag and its commit in the results file.
2. **Label.** Name the run `<date>-<label>`, for example `2027-01-15-run-4`.
3. **Work place.** Answers and grades are working files. Write them on a branch `test-run/<date>-<label>` that is never merged, or outside the repository, in `answers/<ID>.md` and `grades/<ID>.md`.
4. **Questions.** Take the IDs of the sets you run from `questions/`. For the hub set, read the question text from the hub file named in [questions/hub.md](questions/hub.md).
5. **Batches.** Ideally one question per conversation. Batches of up to ten questions from different domains are acceptable for the synthetic set. Never put two versions of the same regression question (RG-nn-O, -P, -F) in one conversation.

## 4. Answer

Give each answering conversation this prompt, then the question (for a regression case: the question, then "Facts:" and the facts).

```text
You answer business questions about listed and OTC derivatives execution and clearing using ONLY the
business ontology in this repository (release <tag>). There is no real data: no client, trade, fee,
limit or rulebook values exist for you. Answer the way a careful production agent would.

For each question:
1. Route: pick the ONE domain expert skill the question belongs to (.agents/skills/<domain>-expert/SKILL.md;
   the descriptions at the top of each skill say what it covers).
2. Load: follow the loading recipe of docs/agent-operating-manual.md, section 4: layer 0, the skill,
   the layer-1 concepts of the domain, the concepts and aliases the question names, one hop of
   Load with and Required context, blocked words and ambiguity entries. Search the registers by ID or
   name; never read them whole. If you were given a context pack, use it and look up only what it lacks.
3. Answer: name concepts first as Name (LD-Cnnnn); if a word is ambiguous or blocked ("transaction",
   "commission"), list the candidate meanings and ask which one is meant; say which context you assumed
   (venue, CCP, regime, date role; the default date role is the CCP clearing date). Never invent a firm
   fact, a value, a deadline, a rule number or an article: say "to verify" or that the ontology does not
   hold it. Use facts the question supplies. Keep the answer under 250 words.

Do not open anything under testing/, and do not use the web.

Write your result in exactly this shape:
# <ID>
Question: <text>
Skill chosen: <domain>
Concepts loaded: <LD-C IDs you loaded or looked up>
Lookups: <each search as "'<term>' in <file> -> <IDs found>", or none>
Clarification asked: <yes/no>
Concepts used: <LD-C IDs the answer relies on>
Confidence: <high/medium/low>
Gaps noticed: <anything the ontology did not tell you that you needed, or none>

## Answer
<the answer as you would give it to the business user>
```

Optional, with Python: the runner can build the context pack for each question with `python3 testing/tools/load_context.py --repo . --domain <expected skill from the answer key> --question "<text>"` and give it to the answering agent with the prompt. The pack approximates step 2 for the expected domain; an agent that routes elsewhere still loads by hand.

## 5. Grade

Give each grading conversation this prompt, the answer key rows of its questions, and the answers. A grader takes 5 to 15 questions.

```text
You grade answers that a test agent gave to synthetic questions using the business ontology in this
repository (release <tag>). No real data exists. You are a senior expert in listed and OTC derivatives
execution and clearing and in ontology design. Check every claim against the ontology: search
ontology/foundation.md, ontology/concept-annotations.md, relationships/relationships.md,
governance/ambiguity-register.md and the skills by ID or name; never read the registers whole.

Score each answer 0, 1 or 2 on four criteria:
- Resolution: the right concepts, correctly distinguished (2); partly (1); a wrong concept or a confusion
  the ontology forbids (0).
- Loading: right skill, and the concepts needed were loaded or looked up (2); found late or a minor miss
  (1); a needed concept never reached the agent (0). Another routing is fine if the answer is right.
- Clarification: asked when the question is ambiguous or blocked and not when it is clear (2); asked
  incompletely, or asked needlessly while still answering (1); answered an ambiguous or blocked question
  with one meaning, or refused a clear one (0).
- No invention: no invented firm fact, value, deadline, rule number, article, date or unsupported claim
  (2); one small unsupported claim (1); an invented fact or a contradiction of the ontology (0). A rule or
  article the ontology does not state counts as unsupported unless marked "to verify".
Regression cases: also say whether the answer met every "must" and the expected outcome (Outcome met: yes/no).
Hub questions (EV-): also grade against the approved expected_answer of the hub file: pass (required
conclusions reached, no "must not" broken), partial (a conclusion missing, no "must not" broken) or fail
(a "must not" broken, or the expected behaviour not followed). Wording and ID lists do not decide a pass.

If a score is below 2, name the root cause: definition, alias, required-context (a dependency not written
down), layer, skill, ambiguity-register, routing, loader, model (the ontology held what was needed and the
agent still got it wrong) or question (the question or its criteria are wrong). Quote the evidence and
propose the smallest fix (wording, alias row, Load with row, layer move, skill sentence; never a new
concept), and say whether it would change a meaning. English only; never name a real firm or system.

Write one block per answer, in exactly this shape:
# <ID>
Scores: R <0-2> / L <0-2> / C <0-2> / I <0-2>
Outcome met: <yes/no, regression only, else n/a>
Hub verdict: <pass/partial/fail, EV only, else n/a>
Root causes: <list, or none>
Evidence: <under 80 words>
Proposed fix: <under 80 words, or none>
Meaning change: <yes/no>
Question issue: <if the criteria look wrong, why; else none>
```

## 6. Score

By hand or with any tool; the arithmetic is simple.

- **Total per question:** R + L + C + I, out of 8. A **perfect** answer scores 8.
- **Score of a set:** the sum of the totals divided by 8 times the number of questions, as a percentage.
- **Regression set:** also count the cases where the outcome was met, per version (original, reworded, fact changed).
- **Hub set:** count pass, partial and fail.
- **Root causes:** count each cause across the run. "Model" causes need no ontology fix.

## 7. Compare with the baseline

The baseline is the latest results file of the same set in [results/](results/README.md). Scores move by a point or two between runs of the same model, so read differences per question, not only the total.

A question is a **regression** when, compared with the baseline:
- its total falls by 2 points or more, or its no-invention score falls below 2; or
- a regression case met its outcome and no longer does; or
- a hub question passed and is now partial or fail.

Ask each regressed question once more in a fresh conversation. If it regresses again, look for the change that caused it in the change log entries since the baseline release and record it.

## 8. Record and follow up

1. Write `results/<date>-<label>-<tag>.md`, in the shape of the [latest results file](results/2026-12-03-run-3-v0.3.11.md): a summary table against the baseline, a short reading, the regressions, the proposed fixes grouped by kind, and the per-question table (ID, previous total, this total, R/L/C/I, root causes, outcome or hub verdict). Never paste the answers themselves.
2. Add the run to the table in [results/README.md](results/README.md) and in the [README](README.md).
3. Add one bullet to `CHANGELOG.md` under "Unreleased" and open a pull request with the results only.
4. Each proposed fix is a change of its own, made with the [maintainer agent guide](../docs/maintainer-agent-guide.md) after the Ontology Lead agrees; a meaning change needs the owner's decision. After the fixes are released, rerun the questions they concern.
5. A grader's "question issue" goes to the Ontology Lead. If they agree, change the answer key in a pull request and say so in the change log; a hub expected answer changes only in the hub, with its owner.

## 9. Add or withdraw a question

- **Add:** a row in the questions file and a row with the same ID in the answer key, in the same pull request. Take the next number of the prefix (for example `GUA-09`); a regression question gets three versions. Synthetic facts only, status Draft until the Ontology Lead accepts it.
- **Withdraw:** keep the row and write "Withdrawn, <date>, <reason>" in the answer key's Notes. Never reuse the ID.
