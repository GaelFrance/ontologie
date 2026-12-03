# Architecture, scope and principles

Status: Draft

The architecture of the ontology: its scope, phases and principles, then [how it is built](#how-the-ontology-is-built), maintained and consumed. How the repository builds and checks its pages is in the [architecture and maintenance guide](maintenance-guide.md).

## Scope

| Domain | In scope |
|---|---|
| Listed Derivatives Execution | High-touch and electronic execution; orders, fills, instruments, venues, clients and accounts; brokers; revenue and costs; allocation, average pricing, give-up; corrections and cancellations; reporting; connectivity, routing, algorithms and market access; exceptions and reference data |
| ETD Clearing | Client clearing; CCP/member/broker relationships; registration and take-up; accounts and segregation; positions, margin, collateral and relevant default-fund concepts; fees and brokerage; settlement, cash movements, expiry, exercise, assignment and transfers; reconciliation, exceptions and reporting |
| OTC Clearing | Client clearing of IRS and other eligible OTC derivatives; submission, acceptance and legal transformations; accounts, positions, segregation, margin and collateral; settlement, compression and portability; fees, reconciliation, exceptions and reporting |

Regulatory concepts are contextual and versioned by jurisdiction, regime and effective date; nothing here asserts that an obligation applies universally. The catalogue (276 concept IDs, twelve of them retired; the 264 active ones Approved (interim) by decision 32) is a foundation, not a completeness claim. A concept found missing within the scope is added when it is found (decision 31); items left outside the scope by a decision are listed in the "Not yet in the catalogue" column of [review domains](../governance/review-domains.md).

## Phases

1. **Foundation** (approved 2026-09-20): architecture, concept template, first 50 concepts, relationships, ambiguities.
2. **Concepts** (authorised, in progress): Common, Execution, ETD Clearing, then OTC Clearing. Management revenue first, kept apart from contribution and profitability after costs.
3. **Taxonomies**: detailed participant, product, lifecycle, fee, account, position, margin, collateral, settlement and regulatory classifications (axes and seed values in the [modelling guidelines](modelling-guidelines.md#classification-axes)).
4. **Resolution demonstrations**: natural-language questions resolved and ambiguity handling tested.
5. **Physical mappings**: only after real source schemas are supplied.

Phase 2 approval does not approve individual definitions, metric formulas, detailed taxonomies, query-resolution demonstrations or physical mappings.

## Principles

1. Meaning precedes source systems and field names.
2. Shared meanings have one identity; domain specialisations state what changes.
3. A familiar label does not prove equivalence. Scope aliases and abbreviations.
4. Separate entities, roles, instructions, events, processes, states, obligations and measures.
5. Separate trade identity from operational records and preserve lifecycle lineage.
6. Separate a fee charge, recognised revenue or cost, a settlement obligation and the actual cash movement.
7. Distinguish requirement, call, eligible collateral, posted collateral and remaining shortfall.
8. Require viewpoint, grain, time and currency before adding up money.
9. Do not infer legal effect from a technical status or assume one CCP's workflow is universal.
10. Unknown, not applicable and not yet reviewed are different states.
11. Preserve uncertainty and validation questions; do not invent precision.
12. Keep source evidence, modelling proposals and business approval distinguishable.
13. Seeing the ontology does not grant access to the underlying client, trade or financial data.

## Five distinct assets

| Asset | Purpose | Here |
|---|---|---|
| Business glossary | Definitions, labels and usage notes for humans | [glossary](../glossary.md), domain pages |
| Taxonomy | Classification along explicitly defined axes | Phase 3 |
| Business ontology | Concepts, identity boundaries, typed relationships and constraints | registers |
| Semantic layer | Governed interpretation of questions and metrics | later phase (below) |
| Physical mapping | Correspondence to actual source fields, APIs and transformations | Phase 5 |

```text
Natural-language question
    -> concept and context resolution
    -> ontology relationships and semantic contracts
    -> appropriate domain / data product
    -> authorised access interface (API, MCP or query service)
    -> physical source
```

The last three stages need future source and service information. MCP is an interface, not the ontology or its source of truth.

## Modules and context

Common holds reusable meanings; Execution, ETD Clearing and OTC Clearing specialise or apply them without duplicating them. Owning domain means stewardship; applicable domains mean use.

A context can name the service or domain, observing legal entity, participant roles, contractual relationship, account, CCP or venue, jurisdiction, business date, effective period and management measurement basis. Require only the relevant dimensions. Context cannot silently redefine a concept: materially different meanings need separate concepts.

Model a party separately from a role assignment. Party Role (LD-C0003) is the party-in-role: it relates a party to a role kind, counterparties, a service (Clearing Service or Service Offering), an agreement where applicable, and an effective period; role kinds such as Client or Clearing Member are its specialisations. One entity can hold several roles at once. Entity-level regulatory statuses attach to the legal entity, relationship-level statuses to the role assignment, never to a commercial group. Trading Venue is distinct from its operator. CCP and Clearing Member are roles in a Clearing Service, which is distinct from the Service Offering sold to clients. An account's owner, operator, beneficiary and reporting attribution are never inferred from its label.

Currencies, units and date roles are governed reference vocabularies, not concepts; Business Calendar (LD-C0066) is a concept because circulars change calendars and cut-offs are expressed against them. Currency of charge, payment, collateral and reporting must be distinguished.

<a name="how-the-ontology-is-built"></a>
## How the ontology is built

### The building blocks

| Block | What it is | Where |
|---|---|---|
| Concept (`LD-C`) | One business meaning: name, owning module, type (Entity, Role, Event, Measure and so on), definition. The ID is permanent; a retired concept keeps its row | `ontology/foundation.md` |
| Annotations | What an agent or reviewer needs around a concept: plain-language summary, aliases, required context, usage notes, values, specialisations, alignment, knowledge layer, Load with, approval status | `ontology/concept-annotations.md` |
| Relationship (`LD-R`) | A typed link between two concepts (`part_of`, `applies_to`, `is_distinct_from` and so on), recorded in one direction | `relationships/relationships.md` |
| Ambiguity (`LD-A`) | A word with several meanings, with the decided rule naming the candidates and the context to ask for | `governance/ambiguity-register.md` |
| Domain | One of eleven business areas; each concept has exactly one primary domain, whose owner approves it, and may be shown in others | `governance/review-domains.md` |
| Module | Common, Execution, ETD Clearing, OTC Clearing: where a meaning is stewarded, not where it may be used (see "Modules and context" above) | catalogue column |
| Knowledge layer | 0 business core, 1 domain core, 2 specialist, 3 reference: when an agent needs the concept | annotations |
| Decision | What a person decided, with date and evidence; the only way a meaning is approved | `governance/decision-log.md` |

The registers are Markdown tables, one row per ID, and they are the single source of truth. Everything else is derived from them or explains them.

### Four parts around the registers

```text
                 ┌──────────────────────────────────────────────┐
                 │ REGISTERS (source of truth, Markdown tables)  │
                 │ catalogue · annotations · relationships ·     │
                 │ ambiguities · domains · decisions             │
                 └──────────────────────────────────────────────┘
        tools/build_*.py │                         ▲ pull requests prepared
                         ▼                         │ by the maintaining agent
 ┌───────────────────────────────┐   ┌──────────────────────────────────────┐
 │ GENERATED VIEWS (never edited)│   │ AGENT LAYER                          │
 │ domain pages, concept cards,  │   │ AGENTS.md, maintainer agent guide,   │
 │ review sheets, glossary,      │   │ operating manual, 11 expert skills,  │
 │ expert workbooks              │   │ OpenCode and Roo Code commands       │
 └───────────────────────────────┘   └──────────────────────────────────────┘
                 ┌──────────────────────────────────────────────┐
                 │ GOVERNANCE AND GUIDES                         │
                 │ governance model, experts, open questions,    │
                 │ guides for people, decks, change log, VERSION │
                 └──────────────────────────────────────────────┘
```

How the generated views are built and checked: [architecture and maintenance guide](maintenance-guide.md). Every document outside the registers: [guides and documents](README.md).

### How it is maintained

```text
person (owner, expert, Ontology Lead) ──asks──▶ maintaining agent (LLM + MCP)
   ▲                                              │ branch, passage-level edits,
   │ reviews the diff, merges                     │ change-log line, checks
   └──────────── pull request on Bitbucket ◀──────┘
merge ─▶ generated pages rebuilt ─▶ release: VERSION + tag ─▶ consuming agents move to the new tag
```

Nobody edits the ontology by hand: people decide, the maintaining agent writes, people review and merge ([maintainer agent guide](maintainer-agent-guide.md)). Merging accepts a Draft proposal; approval of a meaning is a recorded decision ([governance](governance.md)). The repository is hosted on the firm's Bitbucket Server; every link is a relative path and every anchor an `<a name>`, so pages read the same on Bitbucket and GitHub.

### How it is consumed

A consuming agent pins a release, then loads selectively: layer 0, the domain's expert skill and layer 1, the concepts the question names (by name or alias, every candidate for an ambiguous alias), and one hop of dependencies (Load with and required context). It never loads the registers whole. Details: [operating manual for agents](agent-operating-manual.md).

## Formats

Markdown is canonical (sponsor decision, 2026-11-01) because business reviewers must be able to read it. Machine-readable exports (JSON or YAML) are generated from it and are never a second source of truth. SKOS/OWL exports may be evaluated later; no graph database or ontology runtime is selected.

## Later phases: requirements already known

**Semantic contracts.** For each future metric, state: concept references, population, grain, dimensions, observing entity, management measurement basis, time basis, currency and FX policy, sign convention, aggregation, exclusions, reversal handling, internal elimination, double-counting controls, freshness and permissions. Keep revenue, contribution after named costs, and profitability after further allocation apart; Execution Revenue is not automatically the sum of client execution fees. No formula or default deduction is approved. When a question is ambiguous, resolution returns candidate concepts and the missing context; it never picks a source or invents a metric from a label.

**Physical mappings.** Start only with real schemas: source ownership, schema version and permitted access; target concept IDs and context; grain, keys, cardinality and temporal semantics; fields, transformations, code translations, units and sign conversion; tests of completeness, duplicates, reconciliation, reversals and lineage; gaps, owner review and effective dates. A shared field name is not evidence of shared meaning.

**Competency questions** the ontology must eventually support, or answer with the missing context: execution revenue by client; brokerage paid to executing brokers; clearing fees charged to a client; exchange fees last month; top clients by revenue; trades not successfully given up; margin required for a client; a client's cleared positions at a CCP. They must distinguish revenue from fees and cash, fees paid from pass-through charges, contractual clients from commercial groups, complete from partial give-ups, CCP–member from member–client margin, and gross from net positions.

## Background sources

W3C [SKOS](https://www.w3.org/TR/skos-reference/) and [OWL](https://www.w3.org/OWL) informed the vocabulary and ontology distinction; no implementation format is selected. Public CCP documentation (for example CME allocation management and LCH SwapClear risk management) illustrates context-dependent workflows, not universal rules. None of these is a source-level validation of a definition; for any adopted rule, record the exact document, version, section, date, jurisdiction or service, and reviewer.
