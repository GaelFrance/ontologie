# Maintainer agent guide

Status: Draft, 2026-12-05

**Read this if you are an AI agent that maintains the ontology**: a custom agent (Qwen, Claude or another model) working on the firm's Bitbucket Server through an MCP server, possibly without Python, or OpenCode or Roo Code on a local copy. It holds every procedure for changing the ontology, reviewing a domain and using the experts' answers, with and without Python. The rules are in [`AGENTS.md`](../AGENTS.md) and are not repeated here; where this guide and `AGENTS.md` differ, `AGENTS.md` wins and you tell the person.

People never edit the ontology by hand. They tell you what they want; you prepare the change on a branch and open a pull request; a person reviews the diff and merges. You never approve a meaning.

## 1. Before your first task

Read, in this order: `AGENTS.md`, this guide, then only the files the task needs. Never load a register whole: `ontology/foundation.md` is about 155 KB and `ontology/concept-annotations.md` about 275 KB. Search them for the ID or the name, or read them by line range.

### What your MCP server must let you do

| Need | Why |
|---|---|
| Read a file on a given branch, ideally by line range | The registers are too long to read whole |
| Search the repository for a text (an ID, a name) | To find the row to change and every place that cites it |
| Create a branch from `main` | You never write on `main` |
| Change a file by replacing one exact passage, or by committing a patch | **Never rewrite a register in full.** A model that retypes a 275 KB file truncates or alters it |
| Open a pull request and read its diff | The diff is your main check when you cannot run Python |
| Comment on a pull request | To report checks, open points and the approvals needed |

If your MCP server can only replace a whole file, stop before changing any register and tell the person: changes to `ontology/`, `relationships/` and `governance/` need a passage-level edit. Small hand-written pages (under about 20 KB) may be rewritten whole, then compared line by line with the diff.

### A system prompt to give the maintaining agent

Whoever configures the custom agent pastes this into its instructions:

```text
You maintain the derivatives business ontology in the Bitbucket repository "ontologie".
Before any task, read AGENTS.md and docs/maintainer-agent-guide.md from the main branch and follow them.
Work on a new branch, never on main. Change files only by replacing exact passages, never by rewriting a register.
Apply only changes the person asked for. Never write a decision or an approval the person did not state.
After each change, read the pull request diff and confirm that only the intended lines changed.
Open a pull request that lists the IDs changed, the checks you ran or could not run, and the owners who must approve.
When unsure, stop and ask. Answer in English.
```

## 2. The cycle for every change

1. **Confirm the request.** Restate the change in one or two lines, with the IDs involved, and say whether it is a clarification (same meaning, better words) or a meaning change. If the person has not said that a meaning change was decided, list it in `governance/open-questions-for-owner.md` instead of applying it.
2. **Create a branch** from the latest `main`, named after the topic (for example `add-give-up-cut-off-alias`).
3. **Read before you write.** Read the exact rows you will change, and search for every row that cites the IDs involved.
4. **Edit the hand-written sources only**, one exact passage at a time (section 3 gives the row formats). Never edit a generated file (section 5).
5. **Add one bullet to `CHANGELOG.md`** under the first "Unreleased" heading: what changed, the IDs, and "No meaning changed" or "Meaning change".
6. **Open the pull request** and read its diff from top to bottom. Fix anything you did not intend.
7. **Run the checks** (section 4): the tools if you can run Python, the manual checks otherwise. Write the result in the pull request.
8. **Say who must approve.** The owner of the primary domain of each concept changed (`governance/review-domains.md`) and the owners of the domains where it is also shown. If shared files changed (tools, agent setup, documentation, domain classification, decision log), say so: any owner concerned may merge them and the weekly report lists them for the Ontology Lead ([who merges](governance.md#who-merges)).
9. **Stop.** A person merges. If `main` moves while the pull request is open, merge `main` into the branch, rebuild the generated pages (never merge them by hand) and run the checks again.

## 3. Recipes

The IDs below (`LD-C0300` and so on) are examples. Copy the column layout of the existing rows next to the place you add yours. A cell never contains `|` or a line break.

<a name="get-the-next-free-id"></a>
### Get the next free ID

With Python: `python3 tools/next_ids.py`. Without Python: the next concept ID is one above the highest `LD-C` row in `ontology/foundation.md` (the last table of the file); the next relationship ID is one above the last `LD-R` row in `relationships/relationships.md`; the next ambiguity ID is one above the last `LD-A` row in `governance/ambiguity-register.md`. Search all three files and any open pull request for the ID you picked: it must not exist anywhere. An ID that is on `main` is never reused, even if retired.

### Add a concept

First search the catalogue and the aliases for the name and its synonyms: if a concept already covers the meaning, propose an alias, a value or a usage note instead (minimum viable ontology). A new concept needs five edits:

1. `ontology/foundation.md`, last table ("Level 2"), a row at the end:
   ```text
   | LD-C0300 | <Name> | Common | Event | <definition: one or two generic sentences, ending with "Distinct from ..."> | 2 | clearing-give-up-and-acceptance |
   ```
2. `ontology/concept-annotations.md`, Plain-language summaries, a row at the end:
   ```text
   | LD-C0300 <Name> | <one sentence for a newcomer> | <synthetic example: Client A, Clearing Broker Y, CCP Z> | <nearest concept and the difference> |
   ```
3. `ontology/concept-annotations.md`, Knowledge layers, a row at the end:
   ```text
   | LD-C0300 <Name> | 2 | <when an agent needs it> |
   ```
4. `relationships/relationships.md`: at least one row linking it to an existing concept (see "Add a relationship").
5. `governance/review-domains.md`, Domains table, the row of its domain: append `, LD-C0300` to the "Primary concepts" cell. Exactly one domain.

Add only when needed: aliases (section Aliases), required context (Required context), Load with (Load with), values (Values). The owning module is Common, Execution, ETD Clearing or OTC Clearing. The type is one of those in the [modelling guidelines](modelling-guidelines.md). A new concept is Draft: never add it to the Approval status table.

### Clarify or change a definition

Edit the definition cell of the row in place; keep the ID, name, module and type unless the person asked to change them. If the concept is in the approved range and the meaning changes, it becomes Draft again: say so in the pull request and the change log, and record the decision in `governance/decision-log.md` only if the person stated it. Then search for the concept's summary, layer reason, aliases and relationships and align any that the change makes wrong.

### Add a relationship

`| LD-R0710 | LD-C0300 | applies_to | LD-C0022 | <meaning and conditions> |` at the end of the last table of `relationships/relationships.md`. Endpoints are concept IDs only, both must exist and be active. Reuse a relation label already in the file (for example `part_of`, `applies_to`, `gives_rise_to`, `is_distinct_from`); record each relationship in one direction only; `step_in` targets a Process and `part_of` a whole.

### Add an alias

`| give-up cut-off, take-up deadline | contextual | Listed give-up | LD-C0140 |` in the Aliases section. Kind is exact, contextual or ambiguous; an alias with several candidates is ambiguous and its last cell names every candidate ID. Search first: the same word must not already resolve elsewhere. Firm jargon is never an alias.

### Add or extend a Load with row

`| LD-C0300 <Name> | LD-C0140 Take-up Deadline, LD-C0131 Give-up Line | <why an agent needs them together> |` in the Load with section. Only add a dependency an agent really needs to answer correctly: every entry adds context to every task that loads the concept.

### Set or change a knowledge layer

Edit the layer and reason of the concept's row in Knowledge layers. 0: every task; 1: any task in the domain; 2: only when the question names the topic; 3: reference data, looked up. Keep layer 0 small (it is loaded for every task). A layer change is a decision of the domain owner or the Ontology Lead.

### Record an ambiguity

Add `| LD-A0040 | <word> | <distinction to make> | <reviewer role> | <affected IDs> | Open |` at the end of the table in `governance/ambiguity-register.md`, and a paragraph `### LD-A0040 <word>` at the end of the page with the proposed answer. It stays Open until a person decides it.

### Retire a concept

Never delete the row or reuse the ID. Start its definition with `Deprecated <date> (decision <n>), replaced by LD-Cxxxx <Name>.`; keep its primary domain; move or deprecate its relationships (start the meaning cell with "Deprecated"); point its aliases to the replacement; remove it from Load with rows. Only on a decision the person states.

### Move a concept to another domain

Move its ID from one "Primary concepts" cell to another in `governance/review-domains.md`. Tell both owners in the pull request.

### Record a decision

Only when the person states it, with the date and where they said it. Add a section to `governance/decision-log.md` in the format of the last one (a heading with the date, the evidence line, a table of points). Never write "Approved" or "Reviewed" on your own.

### Prepare a release

In `CHANGELOG.md`, add a heading `## vX.Y.Z — <date>` just below the "Unreleased" heading, so that the bullets of the release sit under it and "Unreleased" is empty again; set `VERSION` to the new tag (`vX.Y.Z`). Do it in a pull request of its own or at the end of one. If the generated pages were not rebuilt since the last release, say so in the pull request: they are rebuilt on the release branch before merging ([when nobody can run Python](#when-nobody-can-run-python)). If the release changes aliases, Load with rows, layers, required context, ambiguity entries, skills or a meaning, run at least the regression questions of the [agent tests](../testing/process.md) on the release branch and put the score in the pull request. On GitHub, merging creates the tag. **On Bitbucket Server there is no Release workflow**: after the merge, a person (or you, if your MCP server can create tags and the person asks) creates the tag on the merge commit. An existing tag is never moved.

## 4. Checks

### If you can run Python

```bash
python3 tools/build_domain_views.py          # rebuild the generated pages
python3 tools/build_domain_views.py --check  # must print nothing and exit 0
python3 tools/check_links.py                 # every link works on GitHub and Bitbucket
python3 tools/pr_scope.py                    # domains touched, approvals, duplicate IDs
```

Commit the rebuilt pages on the same branch. If you changed `company-questions.md` or the review questions, also run `python3 tools/build_question_workbooks.py` (needs `openpyxl`): it keeps the answers already entered; if it stops because an answer no longer matches a question, tell the person and never use `--force` unless they ask.

<a name="if-you-cannot-run-python-manual-checks"></a>
### If you cannot run Python: manual checks

Do each check on the pull request diff and write the result in the pull request, one line each.

| Check | How |
|---|---|
| Only intended lines changed | Read the whole diff. No line removed that you did not mean to remove; no file shortened |
| Tables still parse | Each added row has as many pipe characters as the header of its table; no pipe inside a cell; no blank line inside a table |
| IDs unique and permanent | Each new ID appears once as a row ID across the registers and in no other open pull request; no existing ID renumbered |
| Every reference exists | Every `LD-C`, `LD-R` and `LD-A` you wrote is a row in its register, and no new reference points to a retired concept |
| One primary domain | Each new concept is in exactly one "Primary concepts" cell of `governance/review-domains.md` |
| Generated files untouched | The diff changes no file listed in section 5 |
| Links work on Bitbucket | Every link you wrote is a relative path (not starting with `/`) to a file that exists; a link to `page.md#anchor` points to a heading that has `<a name="anchor"></a>` on the line before it; no `#markdown-header-` and no `<a id>` |
| Content rules | English; no firm, client or internal system name; examples synthetic; no formula, source mapping or worked question-to-answer demonstration |
| Change log | One bullet under "Unreleased" |

Then write in the pull request: **"Generated pages not rebuilt; they will be rebuilt at the next release."** The registers are the source of truth and agents read them, so the ontology and the agents' answers stay correct; only the pages for people (and the Excel workbooks) lag until the rebuild.

<a name="when-nobody-can-run-python"></a>
### When nobody can run Python

Rebuild the generated pages **at each release**, not after each pull request. Ways to get the rebuild done, best first:

1. **A sandbox for the maintaining agent.** The build and link checks need only Python 3 with its standard library. If the custom agent gets a tool that runs the repository's scripts, it rebuilds and checks on every pull request, as with a local copy.
2. **A job on the firm's build server** (for example Jenkins or Bamboo linked to Bitbucket) that runs the build and the checks on each pull request and reports pass or fail.
3. **One person with Python** runs `python3 tools/build_domain_views.py` (and `python3 tools/build_question_workbooks.py` if questions changed) on the release branch and commits the result, before the release is merged.

Never update a generated page by hand to make up for a missing rebuild: a concept appears on its card, on other domains' cards, on review sheets and in the glossary, and hand-made copies drift apart.

## 5. Files you never edit

- Generated: `domains/README.md`, `domains/<domain>/README.md`, `concepts.md`, `review.md`, `glossary.md`, `domains/<domain>/questions-for-experts.xlsx`, `reports/weekly/*.md`. The workbooks are rebuilt only with `tools/build_question_workbooks.py` and merged only with `tools/merge_answers.py`.
- Experts' answers: you never write an answer in `questions-for-experts.md` or the workbook.
- Tools, skills and agent setup (`tools/`, `.agents/`, `.opencode/`, `.roo*`, `AGENTS.md`): only when the Ontology Lead asks.

<a name="6-reviews-and-the-experts-answers"></a>
## 6. Reviews and the experts' answers

None of these tasks changes a register. Findings go to `.review-notes/` (not committed); a person then decides which changes to apply with the cycle of section 2.

### Review a domain (one expert)

1. Load `<domain>-expert`. Read `domains/<domain>/concepts.md` and `domains/<domain>/review.md`.
2. Apply the skill's review checklist to each concept: write *OK*, *Clarify* (with proposed wording) or *Meaning change* (with the reason).
3. Write the findings to `.review-notes/<yyyy-mm-dd>-<domain>.md`.

### Cross-review (several experts, then a supervisor)

1. One reviewer per domain as above, each in its own context (in OpenCode the `domain-reviewer` subagent; in Roo Code the Orchestrator with the "Domain reviewer" mode).
2. The `cross-checker` reads the findings of all domains and looks for conflicts between domains, duplicate concepts, broken relationships and concepts shown in several domains whose owners disagree.
3. The `review-supervisor` consolidates everything into one decision list for the Ontology Lead: clarifications ready to apply, meaning changes for the sponsor, new concepts proposed, questions for the firm. It applies nothing.

### Help an expert fill in the workbook

The expert fills `domains/<domain>/questions-for-experts.xlsx` in Excel, or the fields after the colons in `questions-for-experts.md`; you never write into either. Show the open questions, explain what a question means with the domain skill, and draft an answer in the chat that the expert pastes. Remind them of the routine in the [contributor guide](contributor-guide.md): get the latest version first, write their initials, send it back as soon as they finish.

### Read and use the experts' answers

With Python, run `python3 tools/read_answers.py <domain>` and read `.review-notes/answers/<domain>.md`. Without Python, read `domains/<domain>/questions-for-experts.md`: the same questions and answers as of its last rebuild, each under a stable ID (for example `RSK-q01`). A filled copy returned by an expert or owner, including an owner review pack's `.md`, is read the same way, field by field. Then:

1. Summarise the answers question by question. List the answers without initials, the meanings an expert disagrees with, the cells marked CONFLICT and any answer where one expert disagrees with another. Never pick a side: a disagreement goes to the Ontology Lead and the domain owner.
2. If an answer shows that a definition, an ambiguity or a missing concept should change, propose it as in a review (Clarify, Meaning change or new concept). The answers describe how our firm works; definitions stay generic, so never copy firm facts into a definition.
3. Write the result to `.review-notes/<yyyy-mm-dd>-<domain>-answers.md`.

## 7. Stop and ask when

- the change would alter a meaning and nobody said it was decided;
- a word could mean several concepts, or is blocked ("transaction", "commission");
- you would need a firm fact, a regulatory reference or a source you have not checked (write "to verify" if you must mention it);
- your MCP server cannot do a passage-level edit on a register;
- a check fails and you do not see why.
