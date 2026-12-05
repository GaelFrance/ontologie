# Governance and contributing

Status: Draft

## Who decides

Domain owners approve meanings in their domain; the sponsor arbitrates across domains; the Ontology Lead maintains IDs, consistency, traceability and releases. Owners and reviewers per domain are in [review domains](../governance/review-domains.md); the full operating model (bodies, reviewer list, RACI, workflow) is in the [governance model proposal](../governance/governance-model-proposal.md), pending sponsor decision. Decisions are recorded with date and evidence in the [decision log](../governance/decision-log.md); questions only the business can answer are in [open questions](../governance/open-questions-for-owner.md). An ambiguity entry may carry a proposed answer but stays Open until a recorded decision resolves it.

<a name="who-merges"></a>
## Who merges

The repository has one main branch; every change reaches it through a pull request, after `python3 tools/build_domain_views.py --check` passes. `python3 tools/pr_scope.py` says who may merge a branch:

**Domain owners merge; the Ontology Lead does not need to approve.**

- **Within one domain** (its workbook, its hand-written pages, concepts whose primary domain it is, their relationships and annotations): the **domain owner** approves and merges. If a concept changed is also shown in other domains, their owners comment first.
- **Across domains**: each owner concerned approves, then any of them merges.
- **Shared files** (tools, agent setup in `AGENTS.md`, `.agents/`, `.opencode/` and `.roo*`, documentation, the domain classification in `governance/review-domains.md`, the decision log, the list of owners and experts): an owner may merge, and says so in the pull request. These changes are listed for the Ontology Lead in the weekly report.

Every week, `python3 tools/weekly_report.py` writes `reports/weekly/<date>.md`: the changes merged, concepts added or changed by domain, the progress of the questions for our firm and the shared files changed. The Ontology Lead, or a person they name, runs it and shares it with the owners.

Merging a pull request accepts a Draft proposal into the ontology; it does not approve a meaning. Approval is recorded separately, as described below. If two branches took the same new ID, the branch merged second renumbers its own new IDs.

## Review status

- **Draft:** proposal, including unresolved issues. A concept added or whose meaning changes after 2026-12-01 starts as Draft.
- **Reviewed:** designated reviewers have assessed it; findings and remaining conditions recorded.
- **Approved:** the accountable owner explicitly accepts the definition and scope; approver, date and evidence recorded.
- **Approved (interim):** the Ontology Lead, as arbiter while the domain owners are not named, accepted the definition and scope (decision 32, 2026-12-01, all active concepts LD-C0001 to LD-C0276). The domain owner may confirm it or reopen it with a meaning change. The status of each concept is in the Approval status section of the [concept annotations](../ontology/concept-annotations.md#approval-status).

A passing check, a Git commit or AI review work never constitutes semantic approval. Deprecation is separate from review status and names the replacement where relevant.

## Making a change

1. Name the concept, relationship or ambiguity ID affected, and the business problem and context.
2. Check for an existing shared concept before adding one.
3. Keep IDs stable: never reuse or renumber one. Do not silently change a meaning; a breaking change needs a migration note.
4. Record sources and unresolved questions; do not invent approval.
5. Edit the registers, then run `python3 tools/build_domain_views.py` (and `--check`) and, if firm questions changed, `python3 tools/build_question_workbooks.py` (it keeps the answers already entered). AI agents follow the same steps: rules in [`AGENTS.md`](../AGENTS.md), procedures in the [maintainer agent guide](maintainer-agent-guide.md); see [working with AI agents](working-with-ai-agents.md).
6. Record the change in the [change log](../CHANGELOG.md) and get review from the owners concerned. Shared files need no approval from the Ontology Lead; the weekly report lists them ([who merges](#who-merges)).

A pull request states the business change (problem, affected IDs, intended meanings), its scope and evidence (domain or context, sources, unresolved questions, compatibility) and confirms: IDs and local references checked; no unintended concept duplication or alias equivalence; no invented source mapping; phase boundary respected; required reviewers and approval status identified. A checked list does not by itself approve business meanings.

Keep register tables parseable: no `|` inside a cell, no temporary `NEW-` IDs, columns appended only after checking the tools that parse the registers (see the [modelling guidelines](modelling-guidelines.md#authoring)).

## Content rules

English only. Business meanings only: no firm-specific facts, client names, internal system names, internal pricing, positions or source mappings; examples are synthetic. Answers to the questions for our firm are recorded in each domain's expert workbook in this repository; they inform the definitions, which stay generic. A sensitivity annotation is metadata, not enforcement of source-system permissions.
