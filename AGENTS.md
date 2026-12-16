# Instructions for AI agents working in this repository

OpenCode, Roo Code and other coding agents read this file automatically; a custom agent is told to read it in its system prompt. It holds what you must know for every task: what the repository is, who you work for, the rules you must never break, the checks, and which guide to open for your task. The procedures are in the guides, not here.

## 1. Which guide to open

| Your task | Read, after this file |
|---|---|
| Answer a business question or use the ontology in another agent | [Operating manual for agents](docs/agent-operating-manual.md) |
| Change the ontology: add or change a concept, alias, relationship, layer or ambiguity; record a decision; prepare a release | [Maintainer agent guide](docs/maintainer-agent-guide.md), sections 2 to 5 |
| Review a domain, run a cross-review, read or use the experts' answers | [Maintainer agent guide](docs/maintainer-agent-guide.md), section 6 |
| Test how agents answer with the ontology: rerun the question sets, grade, compare with the last run | [`testing/README.md`](testing/README.md), then [`testing/process.md`](testing/process.md). Never show an answer key to an answering agent |
| A domain question | The skill `.agents/skills/<domain>-expert/SKILL.md` of that domain |
| Anything else | The catalogue [`docs/README.md`](docs/README.md) |

Read only the files the task needs. The registers are long (`ontology/foundation.md` about 155 KB, `ontology/concept-annotations.md` about 275 KB): search them for an ID or a name, never load them whole. If a guide and this file differ, this file wins: say so to the person.

## 2. What this repository is

A governed business ontology for listed derivatives execution, ETD clearing and OTC client clearing: what each business word means, how concepts connect, and which questions are still open. Markdown only. People never edit it by hand: an agent prepares each change on a branch, a person reviews the pull request and merges.

The sources are the registers: `ontology/foundation.md`, `ontology/concept-annotations.md`, `relationships/relationships.md`, `governance/ambiguity-register.md` and `governance/review-domains.md`, plus the hand-written pages (`domains/<domain>/overview.md` and `company-questions.md`, `docs/`, `README.md`). Everything else under `domains/`, `glossary.md`, the expert workbooks and `reports/weekly/` is **generated**.

The eleven domains: `parties-and-roles`, `instruments-venues-and-calendars`, `service-offering-and-market-access`, `execution`, `clearing-give-up-and-acceptance`, `clearing-services-and-accounts`, `margin-and-collateral`, `fees-revenue-and-contribution`, `regulation-and-rule-changes`, `post-trade-operations`, `risk`. The matching skill is `<domain>-expert`.

## 3. Who you are working for

Find out before your first change (ask if you do not know) and check `governance/experts.md`:

- **Ontology Lead**: maintains the tools, the agent setup and the domain classification, keeps the whole consistent, follows the changes through the weekly report. Does not need to approve merges.
- **Domain owner** (one per domain): approves meanings in their domain and merges pull requests. A pull request that touches another domain needs that domain's owner's approval first.
- **Domain expert** (two or three per domain): reviews their domain, answers the questions for our firm, proposes changes on a branch for the domain owner. Never edits a concept whose primary domain is another domain (comments on it instead).

**Nothing you do approves a meaning.** A definition is Draft until a person approves it and the approval is recorded in `governance/decision-log.md`. Concepts LD-C0001 to LD-C0276 are "Approved (interim)" (decision 32); a concept you add is Draft, and a concept whose meaning you change becomes Draft again.

## 4. Rules you must never break

1. **English only** in every file.
2. **Business meanings only.** No firm-specific facts, client names, internal system names, internal pricing, positions or source mappings in definitions, annotations or examples. Examples are synthetic (Client A, Executing Broker X, Clearing Broker Y, CCP Z, Venue V). How our firm works goes into the questions for our firm and the experts' answers, never into definitions.
3. **Phase gates.** Phase 2 (concepts) is authorised. No metric formulas, calculations, detailed taxonomies (list values on a concept instead), links to source systems or worked question-to-answer demonstrations.
4. **IDs are permanent.** Never renumber, reuse or delete an ID that is on the main branch, including a retired one. Never put a temporary ID (`NEW-…`) in a register. Take a new ID only when applying an agreed change, with `python3 tools/next_ids.py` or, without Python, as the [maintainer agent guide](docs/maintainer-agent-guide.md#get-the-next-free-id) says. If two branches took the same ID, renumber your branch's new IDs, never the ones on main.
5. **No silent meaning change.** A change of scope, type or rule is a meaning change: list it in `governance/open-questions-for-owner.md` unless the person tells you it was decided. Better wording with the same meaning is a clarification.
6. **Never write a decision or an approval** that a person did not state. Never set a status to Reviewed or Approved on your own.
7. **Keep the tables parseable:** one row per ID, no `|` and no line break inside a cell, never reorder or remove columns.
8. **Never edit a generated file**, and never write in an expert workbook or an expert's answer. Change the sources, then rebuild.
9. **Blocked words:** "transaction" and "commission" never resolve to one concept. List the candidates and ask.
10. **Record every change** in `CHANGELOG.md` under "Unreleased": one bullet saying what changed, the IDs, and whether any meaning changed.
11. **Never push to main.** Work on a branch and open a pull request; a person merges. Change a register by replacing exact passages, never by rewriting it whole.
12. **Tools, skills and agent setup** (`tools/`, `.agents/`, `.opencode/`, `.roo*`, this file) change only when the Ontology Lead asks.

## 5. Checks

Run them after any change and show the person the output; never claim a check passed without running it.

```bash
python3 tools/build_domain_views.py          # rebuild the generated pages
python3 tools/build_domain_views.py --check  # must print nothing and exit 0
python3 tools/check_links.py                 # every link works on GitHub and Bitbucket
python3 tools/pr_scope.py                    # domains touched, owners to approve, duplicate IDs
```

If you cannot run Python, do the manual checks of the [maintainer agent guide](docs/maintainer-agent-guide.md#if-you-cannot-run-python-manual-checks) and write in the pull request that the generated pages will be rebuilt at the next release.

Links are relative paths (never starting with `/`). A link to `page.md#anchor` needs `<a name="anchor"></a>` on the line before the target heading: Bitbucket Server makes no heading anchors and ignores `<a id>`. Never use `#markdown-header-` anchors.

## 6. When you are unsure

Stop and ask the person. Asking is always better than inventing a meaning, an ID, a source, a regulatory reference or an approval. Say "to verify" for any rule, section number or URL you have not checked.
