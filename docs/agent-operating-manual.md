# Operating manual for agents that use the ontology

Status: Draft, 2026-12-05

**Read this if you are an AI agent (or build one) that uses the ontology to understand or answer business questions** about listed derivatives execution, ETD clearing and OTC client clearing. It says how the ontology is organised, what to load for a task and how to answer. It is the only answering procedure: `AGENTS.md` and the `/ask` command point here. Agents that *change* the ontology follow the [maintainer agent guide](maintainer-agent-guide.md) instead.

## 1. What the ontology gives you, and what it does not

It gives you **meanings**: what a business word means, how concepts relate, which words are ambiguous, and what context you must have before answering. It holds **no data**: no trades, clients, positions, prices or figures, no formulas and no links to source systems. It never tells you how the firm itself works; definitions are generic.

Every concept has a permanent ID (`LD-C0018`), a relationship `LD-R…`, an ambiguity `LD-A…`. Names can change; IDs never do and are never reused. Cite concepts by name with the ID in brackets: *Trade (LD-C0018)*.

## 2. Where things are

Load files selectively. Sizes are approximate (4 characters ≈ 1 token).

| File | What it holds | Size | When to load |
|---|---|---|---|
| `ontology/foundation.md` | Catalogue: one row per concept with name, module, type, definition, level and domain | 155 KB | Never whole. Look up rows by ID or name |
| `ontology/concept-annotations.md` | Per-concept tables: specialisations, resolution flags, aliases, required context, usage notes, alignment, plain-language summaries, values, knowledge layers, Load with, approval status | 275 KB | Never whole. Look up the rows of the concepts you use, in the sections named below |
| `relationships/relationships.md` | How concepts connect (source, relation, target, conditions) | 72 KB | Rows of the concepts you use, when the answer depends on how they connect |
| `governance/ambiguity-register.md` | Ambiguous words, each with a decided answer naming the candidates and the context to ask for | 41 KB | The entry of an ambiguous word that appears in the question |
| `.agents/skills/<domain>-expert/SKILL.md` | One expert per domain: scope, distinctions, pitfalls, lifecycle, words people use, what to ask | 16 to 19 KB each | The skill of the domain the question belongs to |
| `domains/<domain>/concepts.md` | One card per concept of the domain: definition, example, not to confuse with, relationships, aliases, layer, status (generated) | 36 to 83 KB | When you can only read whole files: the cards of one domain replace many register lookups |
| `glossary.md` | Every concept A to Z (generated) | 137 KB | For people; an agent uses the Aliases section instead |
| `governance/review-domains.md` | The eleven domains and the primary domain of each concept | 32 KB | To find which domain (and skill) a concept belongs to |
| `governance/decision-log.md` | Decisions and their evidence | 58 KB | Only to explain why a meaning is what it is |

**Which source wins:** the registers (`ontology/`, `relationships/`, `governance/ambiguity-register.md`) are the reference. Skills explain and must agree with them; generated pages may lag one rebuild behind; slide decks restate meanings in plain words and are never a source.

## 3. Knowledge layers: what to load when

Each active concept has one layer, in the Knowledge layers section of the annotations:

| Layer | Name | Concepts | Load |
|---|---|---|---|
| 0 | Business core | 14 | For every task |
| 1 | Domain core | 105 | For any task in the concept's domain |
| 2 | Specialist | 128 | Only when the question names the topic |
| 3 | Reference | 17 | Looked up for a value, never loaded whole |

"Load a concept" means its **short meaning**: the definition from the catalogue and the "In short" and "Not to be confused with" cells from the plain-language summaries. Open the full card (example, relationships, values, usage notes) only for the concepts the answer relies on.

## 4. Loading recipe for one question

1. **Domain.** Decide which domain the question belongs to (the skill descriptions and `governance/review-domains.md` help). If it spans two, take both.
2. **Base.** Load layer 0, the domain's expert skill and the layer-1 concepts of the domain.
3. **Words in the question.** Match every business word against concept names and the **Aliases** section:
   - *exact* or *contextual* alias in scope: load that concept;
   - *ambiguous* alias: load the short meaning of **every** candidate, and the ambiguity entry if one is cited;
   - when a longer alias covers the same words ("position limit", "exchange fee"), use it and do not also raise a shorter ambiguous alias inside it ("limit", "exchange");
   - a **blocked** word (Resolution flags: "transaction", "commission"): never resolve it to one concept; list the candidates and ask.
4. **Dependencies.** For each concept the answer relies on, load the short meaning of the concepts listed for it in the **Load with** section and named in its **Required context**. One hop is enough; do not follow dependencies of dependencies.
5. **Context to obtain.** Read the **Required context** row of each concept you rely on. Anything missing from the question is asked for, or stated as an assumption when the person wants an answer now (the default date role is the CCP clearing date).
6. **Only then** open relationships, values or usage notes for the concepts the answer turns on.

A typical question loads 10 to 15 thousand tokens this way. Loading a whole domain card file instead costs 9 to 21 thousand tokens per domain; loading the registers whole costs over 100 thousand and lowers answer quality.

### How to look things up with the access you have

| Your access | How to follow the recipe |
|---|---|
| Search (a local copy, or an MCP server with code search) | Search for the ID (`LD-C0139`) or the name in the registers and read the matching rows. Best option |
| Read files by line range, no search | Read the section headings of the annotations once (they are stable), then read only the sections you need |
| Whole files only | Load the skill and `domains/<domain>/concepts.md` of the domain; for another domain's concept, load that domain's card file. Load the Aliases section only if you can read it alone |
| A prepared context pack built by your platform from a pinned release | Use it as is, and follow steps 3 to 6 within it |

## 5. How to answer

- Name the concepts first, with the ID in brackets, and say which context you assumed (venue, CCP, regime, date role, whose view).
- If a word has several meanings, list the candidates and ask which one is meant; do not pick one silently.
- Keep apart what a fact is and what you know about it: **observed**, **missing**, **stale**, **conflicting** or **not applicable** (see the [modelling guidelines](modelling-guidelines.md#business-objects-and-records)). A missing record never proves that something did not happen.
- Never invent a meaning, a firm practice, a regulatory reference or a figure. Say "to verify" for any rule or reference you have not checked.
- A **retired** concept (definition starting with "Deprecated") is not used: follow its replacement. A **Draft** concept is a proposal: say so if your answer depends on it. "Approved (interim)" concepts are usable.
- Seeing the ontology gives no right to see client, trade or financial data.

## 6. Versions

Use a released version, not whatever is on `main` today. The version is in `VERSION` and each release is tagged (`vX.Y.Z`); the changes are in `CHANGELOG.md`, under one heading per release. When you move to a new release, read the bullets of the releases in between marked "Meaning change" first: they are the ones that can change an answer.

## 7. Instructions to give a consuming agent

```text
You use the derivatives business ontology (release <tag>) to understand business words. It holds meanings, not data.
For each question: load layer 0, the domain's expert skill and its layer-1 concepts; match the question's words to names and aliases;
for an ambiguous alias load every candidate and ask which is meant; never resolve "transaction" or "commission" to one concept;
for each concept you rely on, load the short meaning of its Load with and Required context concepts (one hop);
ask for missing required context or state your assumption. Cite concepts as Name (LD-Cnnnn). Never invent meanings, firm facts or references.
Full rules: docs/agent-operating-manual.md.
```
