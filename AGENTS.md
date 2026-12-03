# Instructions for AI agents working in this repository

This file is read automatically by OpenCode, Roo Code and other coding agents. It tells you what this repository is, the rules you must never break, and the exact steps for the usual tasks. Follow it even if the model you run on has not seen this project before.

**Working through Bitbucket and an MCP server, without a local copy or without Python?** Also read [`docs/maintainer-agent-guide.md`](docs/maintainer-agent-guide.md): it gives the same procedures with passage-level edits, row formats and manual checks. **Using the ontology to answer questions, not changing it?** Read [`docs/agent-operating-manual.md`](docs/agent-operating-manual.md) instead. Every other guide is listed in [`docs/README.md`](docs/README.md).

## 1. What this repository is

A governed business ontology for listed derivatives execution, ETD clearing and OTC client clearing: what each business word means, how concepts connect, and which questions are still open. It is Markdown only. People read the pages in `domains/`; AI agents use the registers to answer questions without guessing.

Domain owners approve meanings; the sponsor arbitrates across domains. **Nothing you do approves a meaning.** A definition is Draft until it is approved, and an approval is recorded by a person in the decision log. On 2026-12-01 the Ontology Lead approved LD-C0001 to LD-C0276 for now (decision 32, "Approved (interim)" in the Approval status section of `ontology/concept-annotations.md`); a concept you add is Draft, and a concept whose meaning you change must leave the approved range and become Draft again.

### Who you are working for

Several people work on this repository, each on their own computer. Find out who you work for before your first change (ask if you do not know), and check `governance/experts.md`:

- **Ontology Lead**: maintains the tools, the agent setup and the domain classification, keeps the whole consistent, and follows the changes through the weekly report. Does not need to approve merges.
- **Domain owner** (one per domain, a few people in all): approves meanings in their domain and **merges pull requests**. A pull request that touches another domain needs that domain's owner's approval first; then any owner concerned merges.
- **Domain expert** (two or three per domain): asks questions, answers the questions for our firm in the domain's shared workbook, reviews their domain and proposes changes. An expert works only on a branch, proposes changes in a pull request for the domain owner, and does not edit concepts whose primary domain is another domain (comment on them instead).

Before a pull request is merged, run `python3 tools/pr_scope.py`. It lists the domains the branch touches, which owners must approve, the shared files changed, and stops on duplicate new IDs.

Read before your first change: `README.md`, `docs/maintenance-guide.md`, `docs/modelling-guidelines.md` and `docs/governance.md`. What each person does: `docs/contributor-guide.md`.

## 2. Where things are

| Path | What it holds | Edit? |
|---|---|---|
| `ontology/foundation.md` | Concept catalogue: one row per concept ID (LD-C) with name, module, type, definition (and level and domain for level-2 rows) | Yes, by hand |
| `ontology/concept-annotations.md` | Specialisations, resolution flags, aliases, required context, usage notes, priority and alignment, plain-language summaries, values, knowledge layers, load with (dependencies) | Yes, by hand |
| `relationships/relationships.md` | Relationships between concepts (LD-R) | Yes, by hand |
| `governance/ambiguity-register.md` | Ambiguous words and open meaning questions (LD-A) | Yes, by hand |
| `governance/review-domains.md` | The eleven domains, owners, reviewers, primary and "also shown" concepts, items outside the scope | Yes, by hand |
| `governance/decision-log.md`, `governance/open-questions-for-owner.md` | Decisions taken and questions for the sponsor | Only to record what a person decided or asked |
| `domains/<domain>/overview.md`, `domains/<domain>/company-questions.md` | Hand-written introduction and questions for our firm | Yes, by hand |
| `domains/<domain>/README.md`, `concepts.md`, `review.md`, `domains/README.md`, `glossary.md` | **Generated** pages | **Never by hand.** Rebuild them |
| `domains/<domain>/questions-for-experts.xlsx` | Interview workbook shared by the domain's experts, who fill in the yellow cells in Excel with their initials | **Never by an agent.** Rebuilt only with `tools/build_question_workbooks.py`, which keeps the answers; merged only with `tools/merge_answers.py` |
| `domains/<domain>/questions-for-experts.md` | The same workbook as plain Markdown, with stable question IDs (for example `RSK-q01`), for experts who cannot use Excel and for agents that cannot run Python | An expert may write in the fields after the colons. **An agent never writes answers in it**; rebuilt with `tools/build_question_workbooks.py`, which carries answers between it and the workbook and stops if the two differ |
| `.review-notes/owner-review/` | Owner review packs: one workbook and its Markdown twin per domain (not committed; filled packs stay inside the firm) | Generated by `python3 tools/build_owner_workbooks.py` when the Ontology Lead asks |
| `.review-notes/answers/<domain>.md` | The workbook's answers as a page you can read (not committed) | Generated by `python3 tools/read_answers.py <domain>`; read it, never edit it |
| `governance/experts.md` | Domain owners and experts by name | By the Ontology Lead |
| `.agents/skills/<domain>-expert/SKILL.md` | One expert skill per domain | Only when asked |
| `tools/` | `build_domain_views.py`, `build_question_workbooks.py`, `build_owner_workbooks.py`, `read_answers.py`, `merge_answers.py`, `pr_scope.py`, `weekly_report.py`, `next_ids.py`, `setup_computer.py` | Only when the Ontology Lead asks |
| `reports/weekly/` | Weekly reports of merged changes | Generated by `python3 tools/weekly_report.py`; never by hand |

The eleven domain folder names are: `parties-and-roles`, `instruments-venues-and-calendars`, `service-offering-and-market-access`, `execution`, `clearing-give-up-and-acceptance`, `clearing-services-and-accounts`, `margin-and-collateral`, `fees-revenue-and-contribution`, `regulation-and-rule-changes`, `post-trade-operations`, `risk`. The matching skill is `<domain>-expert` (for example `execution-expert`).

## 3. Rules you must never break

1. **English only** in every file.
2. **Business meanings only.** No firm-specific facts, client names, internal system names, internal pricing, positions or source mappings in definitions, annotations or examples. Examples are synthetic (Client A, Executing Broker X, Clearing Broker Y, CCP Z, Venue V). How our firm works goes into the questions for our firm and the answers in the expert workbooks, never into definitions.
3. **Phase gates.** Phase 2 (concepts) is authorised. Do not write metric formulas, calculations, detailed taxonomies (list values on a concept instead), links to source systems or worked question-to-answer demonstrations.
4. **IDs are permanent.** Never renumber, reuse or delete an ID that is on the main branch, including a retired one. Never put a temporary ID (`NEW-…`) in a register. Get new IDs only from `python3 tools/next_ids.py`, and only when applying an agreed change. Several branches can take the same new ID: after merging the main branch into yours, run `python3 tools/pr_scope.py`, and if it reports a duplicate, renumber **your branch's new IDs** (never the ones already on the main branch).
5. **No silent meaning change.** A change of scope, type or rule is a *meaning change*: list it for the sponsor in `governance/open-questions-for-owner.md` unless the person tells you it was decided. Better wording with the same meaning is a *clarification*.
6. **Never write a decision or an approval** that a person did not state. Never change a status to Reviewed or Approved on your own.
7. **Keep the tables parseable:** one row per ID, no `|` inside a cell, never reorder or remove columns. Downstream tools read `ontology/foundation.md`, `ontology/concept-annotations.md`, `relationships/relationships.md` and `governance/ambiguity-register.md`.
8. **Do not edit generated files.** Change the registers, then rebuild.
9. **Words that are blocked:** "transaction" and "commission" never resolve to one concept. List the candidates and ask.
10. **Record every change** in `CHANGELOG.md` under "Unreleased", one short bullet saying what changed and whether any meaning changed.

## 4. Checks to run

Run them after any change to a register or a hand-written page, and fix every failure before you say the work is done. If you cannot run Python, do the manual checks of the [maintainer agent guide](docs/maintainer-agent-guide.md) and say in the pull request that the generated pages still need a rebuild:

```bash
python3 tools/build_domain_views.py          # rebuild the generated pages
python3 tools/build_domain_views.py --check  # must print nothing and exit 0
python3 tools/check_links.py                 # every link must work on GitHub and Bitbucket
```

Links: write relative paths (never starting with `/`). A link to a place in a page (`page.md#anchor`) needs `<a name="anchor"></a>` on the line before the target heading, because Bitbucket Server makes no heading anchors and ignores `<a id>`. The generator adds these anchors to the generated pages; in a hand-written page, add it yourself. Never use `#markdown-header-...` anchors.

If you changed `company-questions.md` or the review questions, also run `python3 tools/build_question_workbooks.py` (needs `openpyxl`). It keeps the answers already entered; if it stops because an answer no longer matches a question, tell the person and never use `--force` unless they ask. Show the person the output of the checks; never claim a check passed without running it.

## 5. How to do the usual tasks

Work on **one domain at a time** and read only the files you need. The registers are long; search them (grep for the ID or the name) instead of reading them whole.

### Answer a business question
1. Load the skill of the domain the question belongs to.
2. Find the concepts by name and alias (`glossary.md`, then the Aliases section of `ontology/concept-annotations.md`). For each concept your answer relies on, also read the short meaning of the concepts listed for it in the Load with section and named in its required context; when a word matches an ambiguous alias, read the short meaning of each candidate.
3. If a word is ambiguous (see the skill's "Words people use" section and the ambiguity register), list the candidate meanings and ask which one is meant.
4. Answer in plain words, naming concepts first and giving the ID in brackets. Say which context you assumed (venue, CCP, regime, date role; default date role is the CCP clearing date).

### Review a domain (one expert)
1. Load `<domain>-expert`. Read `domains/<domain>/concepts.md` and `domains/<domain>/review.md`.
2. Apply the skill's review checklist to each concept: write *OK*, *Clarify* (with proposed wording) or *Meaning change* (with the reason).
3. Write the findings to `.review-notes/<yyyy-mm-dd>-<domain>.md` (this folder is not committed). Do not edit the registers during a review.

### Cross-review (several experts, then a supervisor)
1. One reviewer per domain as above, each in its own context (in OpenCode use the `domain-reviewer` subagent; in Roo Code the Orchestrator with the "Domain reviewer" mode).
2. The `cross-checker` reads the findings of all domains and looks for conflicts between domains, duplicate concepts, broken relationships and concepts shown in several domains whose owners disagree.
3. The `review-supervisor` consolidates everything into one decision list for the Ontology Lead: clarifications ready to apply, meaning changes for the sponsor, new concepts proposed, questions for the firm. It applies nothing.

### Apply an agreed change
1. Confirm the list of changes the person agreed to. Apply only those. A domain expert or owner applies changes only to concepts whose primary domain is their own. A new concept also needs its primary domain in `governance/review-domains.md`.
2. New concept: run `python3 tools/next_ids.py`; add a catalogue row in the right section of `ontology/foundation.md` (level-2 rows also fill Level and Domain); add its summary, aliases and required context in `ontology/concept-annotations.md`; add its relationships; list it as primary in exactly one domain in `governance/review-domains.md`.
3. Changed definition: edit the row in place, keep the ID; note in the change log whether it is a clarification or a meaning change.
4. Rebuild and check (section 4). Add the change-log bullet.
5. Commit on a branch with a message that names the IDs changed. Never push to the main branch: open a pull request. Run `python3 tools/pr_scope.py` and say in the pull request which owners must approve it and whether shared files changed.
6. If the branch is behind the main branch, merge the main branch into it, run the build again (generated pages are rebuilt, never merged by hand) and run the checks.

### Help an expert fill in the workbook
The expert fills `domains/<domain>/questions-for-experts.xlsx` in Excel; you never write into it. You can help them prepare: show the open questions (run `python3 tools/read_answers.py <domain>` and read the page), explain what a question means with the domain skill, and draft an answer in the chat that they paste into Excel. Remind them of the routine in `docs/contributor-guide.md`: get the latest version before opening the file, write their initials, send it back as soon as they finish.

### Read and use the experts' answers
You cannot read Excel files. Run `python3 tools/read_answers.py <domain>` and read `.review-notes/answers/<domain>.md`. If you cannot run Python, read `domains/<domain>/questions-for-experts.md` directly: it holds the same questions and the answers as of its last rebuild, each under a stable ID; a filled copy returned by an expert or owner (including an owner review pack's `.md`) is read the same way, field by field. Then:
1. Summarise what the answers say, question by question. List the answers without initials, the meanings an expert disagrees with, the cells marked CONFLICT and any answer where one expert disagrees with another (written after it with their initials). Never pick a side: a disagreement goes to the Ontology Lead and the domain owner.
2. If an answer shows a definition, an ambiguity or a missing concept should change, propose it as in "Review a domain" (Clarify, Meaning change or new concept). The answers describe how our firm works; they inform definitions, which stay generic, so never copy firm facts into a definition.
3. Write the result to `.review-notes/<yyyy-mm-dd>-<domain>-answers.md`.

## 6. When you are unsure

Stop and ask the person. Asking is always better than inventing a meaning, an ID, a source, a regulatory reference or an approval. Say "to verify" for any rule, section number or URL you have not checked.
