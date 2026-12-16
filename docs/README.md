# Guides and documents

Status: Draft, 2026-12-16

Every document in this repository that is not the ontology itself, by reader. The ontology is the registers (`ontology/`, `relationships/relationships.md`, `governance/ambiguity-register.md`, `governance/review-domains.md`) and the pages generated from them; [how it is built](architecture.md#how-the-ontology-is-built).

When you add, rename or retire a guide, update this page in the same pull request.

## Start here

| Document | For | What it gives |
|---|---|---|
| [README](../README.md) | Everyone | What the ontology is, the eleven domains, where to start |
| [Architecture, scope and principles](architecture.md) | Everyone | Scope, phases, principles, how the ontology is built, maintained and consumed |
| [Change log](../CHANGELOG.md) and `VERSION` | Everyone, consuming agents | What changed in each release, with meaning changes flagged; the current release tag |

## For AI agents that use the ontology

| Document | What it gives |
|---|---|
| [Operating manual for agents](agent-operating-manual.md) | How the ontology is organised, what to load when (layers, Load with, aliases), how to answer, which version to use |
| Expert skills, `.agents/skills/<domain>-expert/SKILL.md` (eleven) | One expert per domain: scope, distinctions, pitfalls, lifecycle, words people use, what to ask |

## For the AI agent that maintains the ontology

| Document | What it gives |
|---|---|
| [`AGENTS.md`](../AGENTS.md) | The rules never to break, the checks and which guide to open for each task; read first by OpenCode, Roo Code and the custom agent |
| [Maintainer agent guide](maintainer-agent-guide.md) | Every procedure, with or without Python: the change cycle, row formats for each kind of change, checks, release, reviews and the experts' answers, when to stop |
| `.opencode/agents/`, `.opencode/commands/` | OpenCode reviewer subagents (domain reviewer, cross-checker, supervisor) and slash commands |
| `.roomodes`, `.roo/rules/`, `.roo/commands/` | The same for Roo Code: modes, a rule pointing to `AGENTS.md`, slash commands |

## For people: Ontology Lead, domain owners and experts

| Document | What it gives |
|---|---|
| [User guide: maintaining the ontology](presentations/ontology-maintenance-user-guide.pptx) ([PDF](presentations/ontology-maintenance-user-guide.pdf)) | Slide guide: why nobody edits by hand, who does what, how to ask the agent, how to review a pull request, releases |
| [Contributor guide](contributor-guide.md) | Each role's tasks, the commands, answering the questions for our firm |
| [Working with AI agents](working-with-ai-agents.md) | Setting up OpenCode or Roo Code with the firm's model; getting good results from a smaller model |
| [Governance and contributing](governance.md) | Who decides, who merges, review statuses, content rules |
| [Architecture and maintenance guide](maintenance-guide.md) | How the repository is built, which tool does what, routine maintenance, what to do when something breaks |
| [Modelling guidelines](modelling-guidelines.md) | Concept types, records and knowledge states, time, relationships, labels, authoring, knowledge layers, classification axes |
| [Presentations](presentations/README.md) | Executive deck and summaries, graph deck, business view |

## Testing the ontology with agents

| Document | What it gives |
|---|---|
| [Testing folder](../testing/README.md) | What is tested, the question sets, the rules, the results so far |
| [Test process](../testing/process.md) | When to run, roles, prompts for the answering agent and the grader, scoring, comparing with the baseline, recording results; no Python needed |
| `testing/questions/`, `testing/answer-keys/` | 75 synthetic and 18 regression questions (54 cases); answer keys for graders only; pointer to the 29 hub questions |
| [Results](../testing/results/README.md) | Scores of each run and the per-question baseline |

## Governance records

| Document | What it holds |
|---|---|
| [Decision log](../governance/decision-log.md) | Every decision with date and evidence |
| [Open questions for the sponsor](../governance/open-questions-for-owner.md) | Meaning questions only the business can settle |
| [Governance model proposal](../governance/governance-model-proposal.md) | Bodies, roles, RACI and workflow, pending sponsor decision |
| [Domain owners and experts](../governance/experts.md) | Who holds each role |
| [Weekly reports](../reports/weekly/README.md) | Changes merged each week (generated) |
| `domains/<domain>/company-questions.md`, `questions-for-experts.xlsx` and `.md` | Questions for our firm and the experts' answers |

## Tools

All in `tools/`, Python 3 (the workbook tools and the weekly report also need `openpyxl`). What each does: [maintenance guide, building blocks](maintenance-guide.md). `testing/tools/load_context.py` (optional) builds the context pack of one test question. `.github/workflows/release.yml` creates the release tag on GitHub when `VERSION` changes; on Bitbucket Server a person creates the tag.
