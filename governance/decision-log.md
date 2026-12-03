# Decision log

Status: Record of business-owner decisions. A decision narrows scope or modelling direction; it does not approve individual concept definitions, which remain Draft. The detailed review reports behind these decisions were removed on 2026-11-09 and remain in the repository history.

## Sponsor decision — 2026-09-20 (Phase 1 review)

Evidence: the sponsor answered the seven review points in the project conversation. This approves the architecture and development direction, not individual definitions.

| Point | Decision | Consequence |
|---|---|---|
| 1. Scope and architecture | Approved | Shared core plus Listed Execution, ETD Clearing and OTC Clearing modules. |
| 2. Foundation and sequence | Approved | The first 50 concepts are a provisional foundation; develop Common, Execution, ETD Clearing, then OTC Clearing. |
| 3. Client | Approved | Start with the contractual service-recipient role; distinguish legal entity, commercial group and beneficial owner. |
| 4. Revenue perspective | Management focus | Prioritise what the activity earns and what a client brings; accounting revenue is not the current priority. Revenue and contribution after costs stay distinct. |
| 5. Commission and Transaction | Deferred | Both stay Draft; firm-specific meanings unresolved. |
| 6. Relationships | Approach approved | Constraints refined by context; no universal fill-to-trade cardinality. |
| 7. Governance | Approach approved | Sponsor arbitrates; Operations, Finance, Risk and Legal review their subjects. |

## Sponsor answers — 2026-11-01

Evidence: sponsor answer in the project conversation, 2026-11-01, in reply to the execution reviewer's owner questions in the 2026-11 expert review (execution review, questions 1, 3, 4 and 8).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 1. Service mix | The firm offers execution-only, clearing-only and full execute-and-clear. Both give-up (out) and give-in directions must be supported. Revenue is attributed per service. | Service Offering (LD-C0052) carries the service kind; LD-C0022 covers both directions; revenue is attributed per service to that service's contractual client (LD-R0077). LD-A0014 narrowed. | LD-C0022, LD-C0039, LD-C0041, LD-C0042, LD-C0052, LD-R0077, LD-A0014 |
| 2. Revenue split by order handling channel | Yes: care, algorithm, DMA and sponsored access must be distinguishable. | Order Handling Channel (LD-C0061) added at P1 and made required context of Execution Revenue. | LD-C0016, LD-C0041, LD-C0061, LD-R0046 |
| 3. Third-party execution | In scope: executions routed through another venue member where the firm is not a member. Memberships are never inferred. | Trading Venue Member (LD-C0058) kept distinct from Executing Broker (LD-C0006); third-party access is an access model of LD-C0059. | LD-C0006, LD-C0058, LD-C0059, LD-A0035 |
| 4. Average pricing | Both venue or CCP average-price facilities and broker-side averaging are in scope. The treatment of rounding residuals is not known by the sponsor. | LD-C0021 qualifier "averaging performed by" takes both values. Residuals remain an open question for Finance and Operations; proposed default: separately identifiable amounts. | LD-C0021 |

## Sponsor decision — 2026-11-01 (give-up completion)

Evidence: sponsor accepted the suggested default for open question 1 ("ok défaut") in the project conversation, 2026-11-01.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 5. Give-up completion and authoritative record | A give-up is complete when the full allocated quantity is registered to the receiving clearing member's CCP account, per the CCP record. Partial take-ups are reported separately. Member acceptance and CCP registration times are both kept. When internal and CCP records disagree, the CCP record is authoritative for completion and the discrepancy is reported as a break, never silently resolved. | LD-A0010 decided for the default answer of the give-up and clearing acceptance agent; the definitions of LD-C0022, LD-C0023 and LD-C0053 remain Draft. | LD-C0022, LD-C0023, LD-C0053, LD-A0010, LD-A0034 |

## Sponsor decision — 2026-11-01 (meaning changes kept as Draft)

Evidence: sponsor answered "ok" in the project conversation, 2026-11-01, after an explanation of each change (open question 2).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 6. Meaning changes and clarifications from the expert review | Accepted as Draft: Instrument narrowed to standardised specifications; give-up as attribution at or after CCP registration; Clearing Acceptance as the CCP side with member take-up separate; Collateral as a State (title transfer or security interest); Party Role as the role assignment; Product relabelled Product Family. | The changes stay in the catalogue as Draft. This accepts the direction of the changes, not a Reviewed or Approved status for the definitions. | LD-C0003, LD-C0013, LD-C0014, LD-C0022, LD-C0023, LD-C0047 |

## Sponsor decision — 2026-11-01 (reference clearing services)

Evidence: sponsor answer in the project conversation, 2026-11-01 (open question 3).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 7. Reference clearing services for rulebook evidence | Five public CCPs seed the evidence for the give-up and clearing acceptance agent: Eurex Clearing, ICE Clear Europe, LCH (SwapClear service), CME Clearing and Euronext Clearing. | These become the first Clearing Service instances whose public rulebooks are cited for interposition mechanism and moment, give-up deadlines and cut-offs. Instances and rulebook facts belong to an evidence layer outside the ontology, not to the concept catalogue; each fact must cite the public rule and its version. | LD-C0051, LD-C0054, LD-C0065, LD-A0009, LD-A0017 |

## Sponsor decision — 2026-11-01 (regulatory regime priority)

Evidence: sponsor answer in the project conversation, 2026-11-01 (open question 5).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 8. Regulatory regime priority | Global scope. Priority 1: Europe (EU: EMIR including EMIR 3, MiFID II/MiFIR, CRR; and UK) and United States (CFTC and SEC). Priority 2: Asia-Pacific regimes, to be scoped. | Regime instances for the change-impact and onboarding agents are seeded in this order; US futures and cleared-swaps structures are no longer treated "in general terms" only. | LD-C0063, LD-C0067, LD-C0068 |

## Sponsor decisions — 2026-11-01 (consultations and default date)

Evidence: sponsor answers in the project conversation, 2026-11-01 (open questions 6 and 7).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 9. Consultations and sign-off | Consultations and draft rules are analysed as rule changes, with a mandatory status and a "not yet in force" flag. Readings flagged "interpretation required" are reviewed by Regulatory Affairs and business management first, with Legal and Compliance. Agent outputs are labelled "public-layer reading, not legal advice". | Rule Change carries a lifecycle status (consultation, adopted, in force, withdrawn); the reviewer roles are recorded as governance roles, not people. | LD-C0064, LD-R0053, LD-A0022 |
| 10. Default meaning of "today" and "current" | The clearing date of the relevant CCP, in that CCP's time zone, stated in every answer. | Date role "clearing date" is the default for operational questions; other date roles must be requested explicitly. Record time stays in the model for later audit needs. | LD-C0015, LD-C0066, LD-A0015, LD-A0023 |

## Sponsor decisions — 2026-11-01 (access models, format and governance)

Evidence: sponsor answers in the project conversation, 2026-11-01 (open questions 8 and 12).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 11. Access models and client clearing legal models | Model all access models and both client clearing legal models (principal-to-principal and agency) generically, in every regime, including agency treatment in Europe. The firm's current and target models are internal facts and are not recorded in this repository. | No regime is tied to a single legal model; the legal model is a qualifier of the client clearing arrangement, validated by Legal in the internal layer. | LD-C0056, LD-C0057, LD-C0059, LD-A0030 |
| 12. Format | Markdown stays canonical because business reviewers must read it. Machine-readable exports (JSON or YAML) are generated by tooling and never edited or reviewed by hand. French labels are optional; superseded the same day: French labels are removed (sponsor request). | README, architecture, template and repository structure updated. | All |
| 13. Governance | The sponsor arbitrates until reviewers are named. A governance model and reviewer list were requested. | [Governance model proposal](governance-model-proposal.md) submitted for decision. | All |

## Sponsor decision — 2026-11-01 (Ontology Lead)

Evidence: sponsor choice in the project conversation, 2026-11-01.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 14. Ontology Lead | The role previously called "semantic steward" is named **Ontology Lead**. The sponsor holds it during Phase 2, in addition to arbitration; the two should be separated once the board operates. | Governance documents renamed; the Ontology Lead prepares changes, review packs and releases but does not approve meanings. | All |

## Sponsor decision — 2026-11-01 (Revenue domain)

Evidence: sponsor answer in the project conversation, 2026-11-01 (open question 9).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 15. Revenue domain | Revenue is a governance domain with its own owner, who answers the revenue questions. Collateral revenue is a sub-domain owned by the Collateral Manager. | Open questions 9 and 10 are assigned to the Revenue owner (collateral income part of 9 to the Collateral Manager); question 11 to the Collateral Manager with Risk. Defaults stay proposals until they answer. | LD-C0031 to LD-C0042, LD-C0074, LD-A0001, LD-A0002, LD-A0014, LD-A0033 |

Apart from LD-A0010 (decision 5), these answers do not resolve any ambiguity entry, approve any definition, formula or cost perimeter, or change the deferral of Commission and Transaction.

## Sponsor decision — 2026-11-01 (level-2 domain review)

Evidence: sponsor answer in the project conversation, 2026-11-01 ("accept everything, merge and release"), on the points listed in [open questions](open-questions-for-owner.md) (level-2 section) and the level-2 supervision report.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 16. Meaning changes | The 13 proposed meaning changes are accepted as Draft: Party, Broker, Trading Venue, Allocation, Position, Commission, Variation Margin Requirement, Market Access Arrangement, Allocation Instruction, Rule Change, Cut-off, Regulatory Classification, CCP Account. | Definitions replaced in the catalogue; Commission keeps its resolution flag. Settlement Deadline, Firm Cut-off, Take-up Deadline and Standing Allocation Instruction no longer depend on a pending decision. | LD-C0001, LD-C0005, LD-C0009, LD-C0020, LD-C0026, LD-C0038, LD-C0045, LD-C0059, LD-C0060, LD-C0064, LD-C0065, LD-C0068, LD-C0069 |
| 17. Cut-off | A cut-off is set by a rule provision or by a term of an agreement; it is no longer a kind of Rule Provision. Only rule-set cut-offs follow the rule change lifecycle. | Specialisation removed; new relationship "set by". | LD-C0065, LD-C0063, LD-C0012 |
| 18. Third-party execution | Third-party execution also covers an executing broker that is a venue member but chooses not to use its own membership for that business (extends decision 3). | Third-Party Execution Arrangement and Third-party Executing Member widened. | LD-C0113, LD-C0130 |
| 19. Backlog triggers | Triggers waived: Identifier Scheme, Source Record, Activity Volume, Clearing Submission, Change Notice, Regulatory Obligation, Default Fund Contribution and Cash Collateral Interest are promoted now. | Concepts kept as Draft. | — |
| 20. Late and penalty charges | Fee Charge includes late and penalty charges arising from a missed cut-off or a settlement fail. | Fee Charge definition widened; no separate concept. | LD-C0031 |
| 21. OTC execution on venues | OTC derivatives executed on MTFs, OTFs and swap execution facilities are out of scope for the listed pilot and planned as a later extension of the execution domain. | Scope note on the execution page. | — |
| 22. Questions for the firm | Merged company questions are answered in joint sessions with the roles named. | Joint questions kept as written. | — |

## Sponsor decision — 2026-11-09 (missing concepts)

Evidence: sponsor answer in the project conversation, 2026-11-09, approving the proposal to add Open Trade Equity and the alias MED and to add other missing concepts of the same importance.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 23. Statement measures | "Margin excess or deficit" (MED) is an alias of Margin Excess or Shortfall; Open Trade Equity, Account Cash Balance, Account Equity and Position Valuation are added to the margin domain. | Concepts added as Draft with summaries, required context and links; firm questions added on how equity is built and which valuation clients see. | LD-C0166, LD-C0223, LD-C0224, LD-C0225, LD-C0230 |
| 24. Other missing concepts | Option Premium and Client Statement (post-trade), Trade Confirmation (execution) and Position Limit (regulation) are added. "Maintenance margin" stays a call trigger level in Margin Call Terms, as proposed for LD-A0027; a client funds requirement stays in the backlog. | Concepts added as Draft; alias rows for maintenance margin and monthly statement; backlog item and firm question on client funds. | LD-C0165, LD-C0226, LD-C0227, LD-C0228, LD-C0229 |

## Ontology Lead decision — 2026-11-26 (risk domain)

Evidence: Ontology Lead request in the project conversation, 2026-11-26 ("Full Risk Domain but clearly identify the 3 areas: risk we take with the client we clear, execution risk, CCP Risk side").

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 25. Risk domain | An eleventh domain, Risk, is opened with three areas kept apart: the risk we take on the clients we clear, execution risk, and CCP risk. | New domain page `risk` with 22 Draft concepts, four ambiguity entries (LD-A0036 to LD-A0039) and questions for our firm; existing limit, default and default-resource concepts keep their primary domain and are shown on the risk page. Owner and classification settled by decisions 26 and 27. | LD-C0231 to LD-C0252 |

This decision opens the domain; it approves none of its definitions, which stay Draft until the risk domain owner approves them.

## Ontology Lead decision — 2026-11-26 (risk domain owner and limits)

Evidence: Ontology Lead answer in the project conversation, 2026-11-26 ("Yes to both"), to open questions 26 and 27 as proposed.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 26. Risk domain owner | The risk domain is owned by a role in the risk function: the head of clearing risk or a delegate. Existing concepts on limits, defaults and default resources keep their primary domain and are shown on the risk page. | Owner role set in the review domains; no concept moves. | LD-C0231 to LD-C0252, LD-C0138, LD-C0119, LD-C0159, LD-C0154, LD-C0155, LD-C0172, LD-C0163 |
| 27. Clearing Limit | Clearing Limit is a kind of Risk Limit. | Specialisation kept; the Clearing Limit definition says so instead of "without a level-1 parent" (clarification). | LD-C0138, LD-C0232 |


## Ontology Lead decision — 2026-11-26 (risk domain peer review)

Evidence: Ontology Lead answer in the project conversation, 2026-11-26 ('apply everything'), on the decision list of the risk domain peer review. The Ontology Lead decided as arbiter while the domain owners are not named, and accepted the preconditions of clarification items 2 (registration as the boundary of Unaccepted Give-up Exposure), 5 (house margin only in the Default Waterfall) and 6 (a guarantee accepted as collateral is not Third-party Credit Support). Every recommended option was taken; the proposals the review dropped were not applied.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 28. Risk domain peer review | All recommendations of the review are applied: eight concepts retired into values of the concepts they belong to, sixteen meaning changes with the recommended option, one new concept, clarifications, aliases, relationship corrections and questions for our firm. | The risk domain keeps 15 active concepts (14 kept, 1 new) and 8 deprecated rows whose IDs stay. Relationship corrections and new rows LD-R0658 to LD-R0665; LD-R0641 now ends with Give-up Registration. | LD-C0231 to LD-C0253, LD-C0119, LD-C0125, LD-C0138, LD-C0154, LD-C0159, LD-C0172, LD-C0203, LD-C0229, LD-C0064, LD-C0056, LD-C0010, LD-C0046, LD-C0071, LD-C0162 |
| 28. Retirements | Stress Loss retired into Risk Exposure (measure basis value); Client Risk Rating into Client Credit Assessment (recorded outcome); Client Default Management into Client Default (step values); Pre-trade Limit into Risk Limit (kind value); Kill Switch Activation into the risk-expert skill and a contextual alias; Execution Error into cause values on Execution Correction and Error Position; CCP Dedicated Own Resources into Default Waterfall (layer value); Default Management Auction into Clearing Member Default (step value). | Rows and IDs kept, definitions marked Deprecated with the replacing concept; relationships moved where the move gives a true statement, otherwise kept with a note. | LD-C0235, LD-C0238, LD-C0240, LD-C0241, LD-C0242, LD-C0243, LD-C0249, LD-C0251 |
| 28. M1 Firm limit versus venue rule | Option A: a parameter a venue publishes for all participants is a Rule Provision; a limit set for one participant is a Risk Limit. | Risk Limit and Pre-trade Control Check reworded; value "control checked"; new row Pre-trade Control Check may apply Rule Provision. | LD-C0232, LD-C0119, LD-C0063 |
| 28. M2 Limits a CCP sets on its members | Option A: out of scope of Risk Limit. | One sentence added to Risk Limit. | LD-C0232 |
| 28. M3 Limit Breach | Option A: warnings are not breaches; active or passive is recorded; exceeding a Position Limit is not a Limit Breach. | Definition and action values replaced. | LD-C0234 |
| 28. M4 Client Clearing Exposure | Option A: stated before or after collateral as declared; member-to-client tier; indirect clients, omnibus accounts, prefunding and give-in covered. Decided now, before the answer to q03. | Definition replaced; the collateral methodology point is in the risk-expert skill. | LD-C0236 |
| 28. M5 Unallocated quantities | Option A: kept out of Unaccepted Give-up Exposure; no sibling concept. | Alias "unallocated risk" pending; firm question q24 informs a later review. | LD-C0245 |
| 28. M6 CCP Exposure | Option A: house and client accounts, house positions, amounts due, collateral not protected, default fund contribution in all cases, assessments, client trades where the member stays liable. | Definition replaced; new row CCP Exposure includes Collateral; LD-R0644 note corrected. | LD-C0246, LD-C0047, LD-C0172 |
| 28. M7 Default Fund Assessment | Option A: a commitment; only its call gives rise to a Settlement Obligation. | Definition replaced; specialisation to Settlement Obligation removed; new row gives rise to Settlement Obligation. | LD-C0250, LD-C0028 |
| 28. M8 Waterfall layer links | Option A: layers are linked by is_used_in instead of part_of. | LD-R0650, LD-R0651 and LD-R0652 corrected in place. | LD-C0248, LD-C0172, LD-C0250 |
| 28. M9 CCP Loss Allocation | Option A: the CCP or a resolution authority acts; non-default losses included. | Definition and values replaced; Regulatory Authority gains recovery and resolution powers and the value "resolution authority". | LD-C0252, LD-C0203 |
| 28. M10 Error Position holder | Option A: the executing broker or a third-party executing member responsible. | Definition replaced; LD-R0639 note corrected. | LD-C0244 |
| 28. M11 Client default and indirect clients | Option A: the steps after a client default include handling the indirect clients' positions and collateral (to verify). | Sentence added to Client Default. | LD-C0159 |
| 28. M12 Sponsored participant default | Option A: no change now; a candidate is added to the default ambiguity. | LD-A0039 extended. | LD-A0039 |
| 28. M13 Rule Change affects | Option A: the union of LD-R0053 is not widened; Default Waterfall is changed by Rule Change instead. | New row LD-R0660. | LD-C0064, LD-C0248 |
| 28. M14 Risk Exposure scope | Option A: no change. | — | LD-C0231 |
| 28. M15 Kill switch authorised parties | Not applicable: Kill Switch Activation is retired (L12). | Who may activate it is described in the risk-expert skill. | LD-C0242 |
| 28. M16 CCP default management process | Option A: no new concept; the steps are values of Clearing Member Default. | LD-R0654 and LD-R0362 corrected to follows. | LD-C0154, LD-C0155 |
| 28. N1 Client Risk Group | A new concept for the group of clients a risk function treats as one. | New concept, primary in risk and shown on parties-and-roles. | LD-C0253 |

These decisions approve no definition: every definition, including the new and changed ones, remains Draft until the domain owner approves it.

## Ontology Lead decision — 2026-11-26 (execution simplification)

Evidence: Ontology Lead approval in the project conversation, 2026-11-26 ("ok go"), of five changes proposed after an external review of the execution domain, under his principle that the ontology should maximise agent performance, not size.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 29. Execution simplification and knowledge layers | Prefer values on existing concepts to new concepts. Execution method, trading capacity and order state become values on Order and Execution. Transaction is retired, and the word stays ambiguous. Standing Allocation Instruction is merged into Allocation Instruction as its form "standing". Every concept gets a knowledge layer (0 Business Core, 1 Domain Core, 2 Specialist, 3 Reference), starting with the execution domain. | Value rows on LD-C0016, LD-C0017 and LD-C0060. LD-C0019 and LD-C0128 are deprecated in place. LD-R0269 moves to LD-C0060 and LD-R0270 is deprecated. A "Knowledge layers" section is added to the concept annotations. The generated pages show the layer, and say "added in review round" instead of "level". Execution method and trading capacity leave the execution backlog. | LD-C0016, LD-C0017, LD-C0019, LD-C0060, LD-C0128, LD-R0269, LD-R0270 |

This decision approves no definition: the values and layers stay Draft until the Listed Execution product owner confirms them. Merging Executed Trade (LD-C0126) into Trade is not decided; it waits for the clearing owner and the open question on the clearing tier.

## Ontology Lead decision — 2026-12-01 (risk domain external review)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("ok go for 1 to 4 & 6"), on the advice given about an external review of the risk domain. Item 5 of that advice (adding competency questions to the consuming hub) was not approved and is not applied.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 30. Funding requirement | New concept Funding Requirement: the cash or acceptable assets a legal entity must have by a deadline to meet its settlement obligations ahead of matching receipts, a liquidity need and not a loss. | New level-2 concept, primary in risk and shown on margin; relationships LD-R0666 (arises from Settlement Obligation) and LD-R0667 (distinct from Client Clearing Exposure). The funding item leaves the margin backlog and the liquidity item leaves the risk backlog and the risk-expert out-of-scope list. | LD-C0254, LD-C0028, LD-C0236 |
| 30. Funding out of Client Clearing Exposure | Meaning change: amounts the broker has paid or committed to the CCP for a client before receiving them count in Client Clearing Exposure only as amounts the client owes; the need to fund them meanwhile is a Funding Requirement. | LD-C0236 sentence replaced. | LD-C0236 |
| 30. Risk type and risk bearer | Risk Exposure states its risk type where relevant (credit, market, liquidity, operational, legal) and its risk bearer where it differs from the observing entity. | LD-C0231 definition, required context and values extended. | LD-C0231 |
| 30. Questions for our firm | Four questions added: aggregation across legal entities (q30), funding by CCP and currency (q31), stale data (q32), out of hours (q33). | Risk company questions and workbook. | — |
| 30. Regulatory references | EMIR 3 (Regulation (EU) 2024/2987), DORA (Regulation (EU) 2022/2554), CFTC Rules 1.11 and 1.74 and MiFIR Article 29 added as sources to verify. CFTC 1.74 and MiFIR Article 29 were already in the alignment of LD-C0053. | Alignment of LD-C0070 and LD-C0254; risk-expert skill sources. | LD-C0070, LD-C0254 |

This decision approves no definition: the new and changed definitions remain Draft until the risk domain owner approves them.

## Ontology Lead decision — 2026-12-01 (no backlog held for an agent need)

Evidence: Ontology Lead instruction in the project conversation, 2026-12-01 ("Change the principle: don't keep anything draft until an agent needs them. So accept everything now"), on item 3 of the level-2 decisions for the sponsor (waive or keep the backlog triggers).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 31. Promotion principle | A business concept found missing within the scope is added to the catalogue at once, as Draft, with its primary domain. Concepts are no longer held in a backlog until an agent task needs them. Preferring values on existing concepts to new concepts (decision 29), short definitions and knowledge layers still apply. | Modelling guidelines, review domains (new rule 5), maintenance guide, architecture and the generated domain pages reworded. The column "Not yet in the catalogue" now lists only items left outside the scope by a decision: OTC execution on MTFs, OTFs and swap execution facilities (decision 21). | — |
| 31. Concepts named in the sponsor question | Identifier Scheme, Source Record, Activity Volume, Clearing Submission, Change Notice, Regulatory Obligation and Cash Collateral Interest were already promoted by decision 19, and Clearing Limit was already in the catalogue; nothing further is held for them. | No change. | LD-C0093, LD-C0205, LD-C0186, LD-C0141, LD-C0197, LD-C0190, LD-C0171, LD-C0138 |
| 31. Backlog promoted | Every backlog item not yet covered becomes a Draft concept: Membership Category, Client Relationship Lifecycle, Introducing Broker (promoted from a value of Authorised Representative), Execution Quality Assessment, Market Conduct Alert, Regulatory Report, Portfolio Compression, Client Funds Requirement, Portability Assessment, Attributed Capital Cost, Cashflow Schedule, Service Incident, Risk Appetite Statement, Intraday Risk Monitoring, Wrong-way Risk, Prudential Capital Requirement, CCP Recovery and Resolution, Market Risk Measure, Unaccepted Clearing Submission Exposure, Default Fund, Position Limit Exceedance and Post-trade Control Check. | New concepts with primary domain, required context, summary, values, alignment to verify and knowledge layer; relationships LD-R0668 to LD-R0703. Clarifications: Unaccepted Give-up Exposure names the OTC counterpart; the alias "position limit breach" now resolves to Position Limit Exceedance. | LD-C0255 to LD-C0276, LD-C0078, LD-C0229, LD-C0245 |
| 31. Backlog items already covered | Removed from the backlog without a new concept: trading capacity, execution method, order parent and child (values and concepts of decision 29 and level 2); sponsored execution access versus sponsored clearing (Direct Electronic Access Arrangement and Sponsored Clearing Arrangement); CCP default management steps (decision 28); porting as a default step (Porting); margin components (Margin Requirement Component); rebate, discount and waiver (Fee Rebate, Fee Adjustment, Client Pricing Terms); unwind, termination and amendment (Trade Amendment); trade identifiers (Identifier Scheme); fact versus interpretation (Regulatory Interpretation); profitability after funding and shared costs (Contribution and Cost Perimeter). | Backlog entries removed. | LD-C0016, LD-C0017, LD-C0112, LD-C0115, LD-C0154, LD-C0155, LD-C0162, LD-C0182, LD-C0183, LD-C0222, LD-C0093, LD-C0201, LD-C0074, LD-C0189 |

This decision removes the agent-need trigger only. It approves no definition: every concept, including the 22 new ones, stays Draft until its domain owner approves it.

## Ontology Lead decision — 2026-12-01 (interim approval of all concepts)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("for now approve everything"), after being told that concepts stay Draft until their domain owner approves them and that the Ontology Lead could approve them as arbiter.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 32. Interim approval | As arbiter while the domain owners are not named, the Ontology Lead approves for now every active concept as it stands on 2026-12-01, with its annotations (aliases, required context, summaries, values, knowledge layers) and the relationships that exist on that date. Deprecated concepts are not approved. | New status "Approved (interim)" in the governance guide; an Approval status section in the concept annotations lists the approved range, and the generated pages show each concept's status. Domain owners may confirm a concept or reopen it with a meaning change; a concept added or changed later is Draft until approved. | LD-C0001 to LD-C0276 (except the ten deprecated), LD-R0001 to LD-R0703 |
| 32. Calls in decision 31 | OTC execution on MTFs, OTFs and swap execution facilities stays outside the scope (decision 21); prime-brokerage give-up is not added. | No change. | — |

This decision does not answer the open questions for the owner or the ambiguity register: their proposed answers stay proposals.

## Ontology Lead decision — 2026-12-01 (type of Rule Change)

Evidence: Ontology Lead instruction in the project conversation, 2026-12-01 ("check with all expert what it should be event or process. accordingly keep it as an event or change it to process"), after approving all level-2 definitions proposed to the sponsor. The eleven domain expert skills were asked: eight voted Process, including regulation and rule changes, the concept's primary domain (clearing give-up and acceptance, clearing services and accounts, fees revenue and contribution, instruments venues and calendars, margin and collateral, parties and roles, regulation and rule changes, service offering and market access); two voted Event (post-trade operations, risk); execution had no preference.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 33. Type of Rule Change | Rule Change is a Process, as the level-2 review proposed (M11): it is followed from proposal to application with a lifecycle status and several dated roles, and Consultation, Rule Change Approval and Change Impact Assessment are steps in it. The single dated moments (adoption, approval, entry into force, application) stay date roles or the Rule Change Approval event. The objection that the steps would be counted twice does not hold: they are parts of the process, not a second copy of it. | Type column changed from Event to Process; definition, relationships and values unchanged. The concept stays Approved (interim) under decision 32, since the Ontology Lead decided the change. | LD-C0064 |

## Ontology Lead decision — 2026-12-01 (ambiguity register)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("ok approve all 38"), on a review in which the eleven domain expert skills each gave a verdict on every open entry (Agree, Amend, Disagree or No view) and the differences were arbitrated under the ontology principles (minimum viable, concise, reuse existing concepts). No expert disagreed with the direction of any proposed answer; every entry needed an update because it predated decisions 28 to 33.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 34. Ambiguity register | The 38 open entries are decided with the arbitrated answers. Each answer names the candidate concepts for the ambiguous word and the context to ask for; it does not restate definitions. | Status "Decided 2026-12-01 (Ontology Lead; decision 34)"; answers rewritten; affected IDs updated (concepts added since the proposals cited, retired IDs removed or marked); register introduction updated. Parts named "Firm decision" or "Legal decision" stay open. | LD-A0001 to LD-A0009, LD-A0011 to LD-A0039 |
| 34. Corrections made by the review | Exchange fees: the collecting party is a Fee Collector, not the creditor link. Cleared: the novation moment is set by each service's rulebook. Product and OTC contract: the CFI code classifies, the UPI identifies. Novation: the guarantee belongs to the agency model, not to a regime. FCM: a Regulatory Authorisation. Eligible: in the US the clearing obligation applies to the class; "eligible collateral" added. Client clearing model: Segregation Election and the CCP account kind. Break: a technology incident is a Service Incident. Limit: a clearing limit decides automatic acceptance. | In the answers of the entries concerned. | LD-A0005, LD-A0009, LD-A0016, LD-A0017, LD-A0019, LD-A0029, LD-A0030, LD-A0034, LD-A0037 |

This decision approves no definition and changes none.

## Ontology Lead decision — 2026-12-01 (knowledge layers for all concepts)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("approve"), on the proposal in pull request #22 that gives a knowledge layer to the 205 active concepts that had none, under the principles of minimum viable ontology, progressive disclosure and selective loading.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 35. Knowledge layers for all concepts | Every active concept has a knowledge layer. Layer 0 holds 14 concepts: the five set for execution (Order, Execution, Trade, Allocation, Executing Broker) and Client, Clearing Member, Clearing Broker, Central Counterparty, Instrument, Trading Venue, Business Date, Position and Give-up / Take-up Process. In all, 14 concepts are in layer 0, 93 in layer 1, 130 in layer 2 and 29 in layer 3. | 205 rows added to the Knowledge layers section of the concept annotations; the generated pages of all eleven domains show each concept's layer. The layers stay open to each domain owner's confirmation. | LD-C0001 to LD-C0005, LD-C0007 to LD-C0015, LD-C0022 to LD-C0057, LD-C0059, LD-C0062 to LD-C0116, LD-C0131 to LD-C0227, LD-C0229 to LD-C0230 |

This decision approves no definition and changes none.

## Ontology Lead decision — 2026-12-01 (Commission)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("Commission: approved"), after the end-to-end review found that the resolution flags still called Commission deferred and Draft while decision 32 approved it.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 36. Commission | Commission is approved as a commercial label: the 2026-09-20 deferral (Phase 1 point 5) ends for Commission. The word "commission" stays blocked: it never resolves to one concept, because the label covers the client execution fee, the client clearing fee and the bundled execution and clearing fee. | LD-C0038 keeps its definition and status Approved (interim). The resolution flag and the ambiguous alias stay; their notes, LD-A0004 and the fees expert skill no longer call it deferred. Transaction (LD-C0019) stays deprecated (decision 29). | LD-C0038, LD-A0004 |

This decision changes no definition.

## Ontology Lead decision — 2026-12-01 (cross-check of all domains)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("Approve all as amended", on the question "Approve the cross-check proposals P01 to P24?"). Thirteen reviewers (the eleven domain expert skills, an ontology-engineering reviewer and a hub reviewer) cross-checked every domain in two rounds; no reviewer disagreed with any proposal, and the reviewers' amendments were folded into the proposals before approval. The stale-text fixes that changed no meaning were applied first, without a decision.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 37. Aliases (P01 to P03) | "Commission" no longer resolves to one concept through an alias; an alias with several candidates is typed ambiguous; duplicate and stale alias rows are removed or re-pointed. | Aliases section: about 30 rows retyped ambiguous with their candidates, rows merged or removed, two rows added ("contract, OTC contract"; "series"), intro rule added. LD-R0051 deprecated as a duplicate of LD-R0129. | LD-C0180, LD-C0033, LD-C0136, LD-C0091, LD-C0056, LD-C0057, LD-R0051, LD-R0129 |
| 37. Give-up and execution (P04 to P06, P15) | The give-up sequence read by the first pilot agent is in the right order. Take-up can be automatic within a clearing limit. Give-up Registration covers both kinds of give-up. A late give-up or reversal within the CCP's windows stays part of the give-up. An OTC trade can be executed bilaterally off venue. Block Trade, Exchange for Related Position and Strategy Leg Execution are kinds of Venue Execution. | Definitions of LD-C0136, LD-C0139, LD-C0017, LD-C0126, LD-C0122 to LD-C0124 and LD-A0026 changed; review-domains sequence rewritten; LD-R0029 and LD-R0257 deprecated; LD-R0704 added. | LD-C0136, LD-C0139, LD-C0017, LD-C0126, LD-C0120, LD-C0122, LD-C0123, LD-C0124, LD-A0026, LD-R0029, LD-R0257, LD-R0704 |
| 37. Risk (P07, P08) | Loss allocation tools are recovery tools; a resolution authority has its own tools and can act before recovery tools are used up. The defaulter's default fund contribution is used first and the others' later. A rejected venue-executed trade is void where the rules say so. Wrong-way Risk and Intraday Risk Monitoring are retired into values. | LD-C0271, LD-C0274, LD-C0172, LD-C0273 changed; LD-C0244 values and LD-C0234 summary corrected; LD-C0268 and LD-C0269 deprecated (values added to LD-C0231). | LD-C0271, LD-C0274, LD-C0172, LD-C0273, LD-C0244, LD-C0234, LD-C0231, LD-C0268, LD-C0269, LD-R0651, LD-R0690, LD-R0691, LD-R0693, LD-R0699 |
| 37. Post-trade, service offering and fees (P09 to P11) | A Service Incident may raise Operational Exceptions and is not one. An unmet margin call is not itself a default. Access Agreement no longer includes the NCM agreement. Access Onboarding can be done by a client. Blocked words removed from definitions; price alignment described one way; one list of cost categories. | Definitions of LD-C0266, LD-C0108, LD-C0256, LD-C0186, LD-C0224, LD-C0227, LD-C0228, LD-C0040 changed; LD-A0001, LD-A0033, LD-A0034 worded accordingly; values added for LD-C0052 and LD-C0059; LD-R0024 and LD-R0467 deprecated; LD-R0705 and LD-R0706 added. | LD-C0266, LD-C0222, LD-C0108, LD-C0109, LD-C0256, LD-C0052, LD-C0059, LD-C0186, LD-C0042, LD-C0224, LD-C0227, LD-C0228, LD-C0181, LD-C0074, LD-C0040, LD-A0001, LD-A0033, LD-A0034, LD-R0024, LD-R0076, LD-R0077, LD-R0110, LD-R0194, LD-R0202, LD-R0459, LD-R0467, LD-R0688, LD-R0705, LD-R0706 |
| 37. Relationships (P12 to P14) | Relationships point at the specific concept where it exists; notes that contradicted a definition are reworded; one row of each inverse pair is kept; misused or garbled labels are fixed; one spelling per label. | About 50 rows corrected, relabelled or deprecated in place (no ID removed or reused); LD-R0707 added; relationships intro states that each relationship is recorded in one direction. | LD-R0017, LD-R0038, LD-R0052, LD-R0060, LD-R0062, LD-R0100, LD-R0126, LD-R0148, LD-R0166, LD-R0223, LD-R0256, LD-R0291, LD-R0335, LD-R0340, LD-R0343, LD-R0347, LD-R0350, LD-R0352, LD-R0355, LD-R0398, LD-R0421, LD-R0535, LD-R0707 and the P14 rows listed in the change log |
| 37. Layers, corrections and concise definitions (P16 to P20) | Business Calendar, Offering Coverage Line, Management Reporting Basis and CCP-facing Trade move to layer 1. Small corrections (Key-Date Rule, CFI, EMIR clearing threshold, CCPs and regulators, values, summaries, LD-A0030). The longest definitions are shortened with no meaning change, detail moved to values, notes and alignment. "Also shown" lists adjusted. Regulatory references made more precise, all to verify. | Knowledge layers: 14 in layer 0, 97 in layer 1, 126 in layer 2, 27 in layer 3. | LD-C0066, LD-C0106, LD-C0188, LD-C0143, LD-C0098, LD-C0093, LD-C0089, LD-C0068, LD-C0203, LD-C0150, LD-C0153, LD-C0073, LD-C0047, LD-C0025, LD-C0209, LD-C0210, LD-A0030, LD-C0232, LD-C0131, LD-C0022, LD-C0229, LD-C0064, LD-C0246, LD-C0248 |
| 37. Generator and hub (P21, P22, P24) | Generated pages cite the right decision for 2026-11 meaning changes, show relationships with several endpoints on each endpoint's card and label decision-31 concepts. Hub concept lists and draft question tags follow the decided concepts (no expected answers written). | `tools/build_domain_views.py` changed; hub changes in the hub repository. | — |
| 37. No change (P23) | Default Fund is not a duplicate; Market Risk Measure, Risk Appetite Statement and Prudential Capital Requirement keep their place; CCP Interposition stays at layer 2; the Executed Trade merge into Trade stays undecided; whether a Market Access Arrangement is a kind of Agreement stays with Legal. | None. | — |

The changed concepts and the new relationships LD-R0704 to LD-R0707 are approved by this decision with the wording applied, and stay or become Approved (interim). LD-C0268 and LD-C0269 are deprecated and no longer approved.

## Ontology Lead decision — 2026-12-01 (external review of v0.3.1)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("approve all", on the nineteen proposals P1 to P19 drawn from an external review of v0.3.1 and checked by the execution, give-up, margin, fees, risk, post-trade, clearing services, regulation and parties expert skills). The fixes of that review that changed no meaning were applied without a decision.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 38. Trade lifecycle and exposure (P1 to P4) | A resubmission does not end an unaccepted clearing submission exposure. Under open offer no executed trade arises between the executing members. Whether an economic change or compression replaces a CCP-facing trade follows the clearing service's rules; a full termination has no successor. Agreement time and venue registration time of a negotiated trade are kept distinct. | Definitions of LD-C0273, LD-C0126, LD-C0143, LD-C0222, LD-C0017, LD-C0120 changed; LD-C0018 note, LD-C0120 context and LD-C0017 summary aligned; LD-R0696 and LD-R0263 (now to Execution) corrected. | LD-C0273, LD-C0126, LD-C0143, LD-C0222, LD-C0017, LD-C0120, LD-C0018, LD-R0696, LD-R0263 |
| 38. Valuation, margin and premium (P5 to P7) | For futures and futures-style options a position valuation is a contract value; a margin excess or shortfall and a margin call compare the requirement with recognised cover (collateral, or account equity where the agreement margins on it); futures-style option premium settlement at exercise, assignment or expiry follows the CCP's rules. | Definitions of LD-C0230, LD-C0166, LD-C0046, LD-C0226 changed; contexts, notes and summaries aligned. | LD-C0230, LD-C0166, LD-C0046, LD-C0226 |
| 38. Fees, aliases and scope (P8 to P12) | Venue and CCP fees are a cost category whether recharged or not, and the reporting basis presents the matching costs gross or net with the charges. "Unallocated risk" resolves to Risk Exposure (risk area execution). The boundary of decision 21 is kept; an Order may specify OTC economic terms instead of an instrument. Leg terms are required context of Cashflow Schedule only. "Round-turn rate" is ambiguous; "headroom" is the unused part of a limit. | Definitions of LD-C0040, LD-C0188, LD-C0016 changed; LD-C0189 values, LD-C0265 context and four alias rows changed. | LD-C0040, LD-C0188, LD-C0189, LD-C0016, LD-C0231, LD-C0265, LD-C0177, LD-C0180, LD-C0233 |
| 38. Task loading (P13) | Superseded the same day by decision 39: prerequisites are carried by the ontology's own knowledge layers. | See decision 39. | — |
| 38. Regulation (P14 to P19) | The client clearing legal model can be another model a CCP's rules define (trust-based, to verify). A counterparty regulatory status can attach to a fund and can rest on "not calculated". A reporting role is held on the object its report covers. Client funds requirements depend on client category and collateral legal form where the regime says so. The clearing obligation's context includes the booking branch and the territorial test. EMIR 3 active account references added, to verify. | Definitions of LD-C0056, LD-C0089, LD-C0204 changed; contexts of LD-C0144, LD-C0089, LD-C0204, LD-C0262, LD-C0191, LD-C0204 values, LD-C0190 alignment and the legal model vocabulary changed; LD-R0535 widened to Order and Position. | LD-C0056, LD-C0144, LD-C0089, LD-C0204, LD-C0262, LD-C0191, LD-C0190, LD-R0535 |

The changed concepts are approved by this decision with the wording applied and stay Approved (interim). No concept ID is added or retired.

## Ontology Lead decision — 2026-12-01 (knowledge layers of task prerequisites)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("Approve the 13 layer moves", on the question "Move these 13 concepts' knowledge layers in the ontology instead of the hub?"), after stating that layers must not be based on any external use-case list.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 39. Prerequisites in layer 1 | Concepts an agent needs to reason about a domain's main tasks are layer 1, even when their values are looked up: Clearing Limit, Take-up Deadline, Offering Eligibility Criterion, Access Requirement, Margin Call Terms, Executing Broker Brokerage Charge, Bundled Execution and Clearing Fee, Cost Perimeter. | Knowledge layers changed. | LD-C0138, LD-C0140, LD-C0107, LD-C0110, LD-C0165, LD-C0035, LD-C0180, LD-C0189 |
| 39. Reference meanings in layer 2 | Clearing Eligibility Schedule, Collateral Eligibility Schedule, Collateral Haircut, Settlement Deadline and Cashflow Schedule move from layer 3 to layer 2; their tables, dates and rates stay looked up. | Knowledge layers changed. | LD-C0101, LD-C0072, LD-C0167, LD-C0214, LD-C0265 |
| 39. Layer 3 rule | A concept whose meaning an agent needs to reason is never layer 3 only because its values are looked up; layer 3 is for concepts that are themselves reference data. | Rule added to the Knowledge layers section. Layers: 14 in layer 0, 105 in layer 1, 128 in layer 2, 17 in layer 3. | — |

## Ontology Lead decision — 2026-12-01 (external review follow-ups)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("approve", on the five follow-ups of the external reviewer's second pass, ontologie PR #28).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 40. Margin Call | A margin call is a demand to provide additional recognised cover or to make a margin-related cash settlement (for example variation margin settled to market) under the applicable agreement or CCP rules; cover committed to another requirement does not discharge it unless the rules permit its use or set-off. | Definition and summary of LD-C0046 changed; its note and the LD-C0166 context name the dependencies LD-C0165, LD-C0072 and LD-C0167. | LD-C0046, LD-C0166 |
| 40. Dependencies | Concepts named in a concept's required context are its dependencies: a task relying on the concept loads their short meaning and looks up their values as needed. | Rule added to the Knowledge layers section. | — |
| 40. Regulation | LCH SwapClear Trust Client Clearing is the example of a model where the member is principal at the CCP and no member-client trade arises. Counterparty regulatory status states the calculation measure and population (uncleared or aggregate positions) and the EMIR 3 transition. Delegated Regulation (EU) 2026/305 is cited as checked. | Contexts of LD-C0144 and LD-C0089, LD-C0190 alignment and the legal model vocabulary changed. | LD-C0144, LD-C0089, LD-C0190 |

The changed concepts are approved by this decision with the wording applied and stay Approved (interim).

## Ontology Lead decision — 2026-12-01 (second external review)

Evidence: Ontology Lead answer in the project conversation, 2026-12-01 ("approved", on findings 3, 11, 12 and 13 of the external review of e1ace3e, ontologie PR #30).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 41. Option premium | Trade price times quantity and multiplier is the premium of a premium-style option, paid on the settlement of the trade. For a futures-style option, the amount and timing of any premium settled on exercise, assignment or expiry follow the CCP's rules, separately from variation margin. | Definition, values and summary of LD-C0226 changed; LD-R0601 condition extended. | LD-C0226, LD-R0601 |
| 41. Order cancellation | A venue-facing order is cancelled when the venue confirms it. A client order the broker holds is cancelled by the broker's acknowledgement once its child orders are cancelled or reconciled; one cancelled child order does not cancel the parent. | Order state values of LD-C0016 changed. | LD-C0016 |
| 41. Pass-through charge | A pass-through charge covers a third-party charge the broker owes or pays on the client's behalf, and keeps the original debtor, the actual payer and the link to the charge. | Definition, context and summary of LD-C0179 changed. | LD-C0179 |
| 41. CCP loss allocation | Loss allocation happens at the stage specified by the applicable CCP rules or resolution regime; some tools, such as assessments, are part of the default waterfall. | Definition and summary of LD-C0252 changed; LD-R0657 is relabelled is_staged_relative_to (it was follows) and its condition states the stage per tool. | LD-C0252, LD-R0657 |

The changed concepts are approved by this decision with the wording applied and stay Approved (interim).

## Ontology Lead decision — 2026-12-02 (agent validation run)

Evidence: Ontology Lead answer in the project conversation, 2026-12-02 (option "All fixes, new Load with section", on the fixes proposed after the agent validation run of 2026-12-01: 104 synthetic questions answered by agents loading the ontology by its own rule, then graded).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 42. Load with | Dependencies an agent must load with a concept are listed explicitly in a new Load with section; required context keeps what the agent must ask for or state. When a word matches an ambiguous alias, the agent loads the short meaning of each candidate before asking. | New Load with section (25 rows) in the concept annotations; Knowledge layers rule, modelling guidelines, maintenance guide, AGENTS.md and the eleven expert skills point to it. | LD-C0011, LD-C0021, LD-C0022, LD-C0035, LD-C0036, LD-C0043, LD-C0046, LD-C0052, LD-C0055, LD-C0056, LD-C0059, LD-C0064, LD-C0065, LD-C0067, LD-C0079, LD-C0100, LD-C0102, LD-C0134, LD-C0140, LD-C0146, LD-C0147, LD-C0154, LD-C0160, LD-C0187, LD-C0190, LD-C0191, LD-C0207 |
| 42. Aliases | Aliases added: pending or unaccepted give-up, successful or failed give-up, give-up acceptance deadline, transaction fee, OTC, venue operator, client margin segregation, cover and covered, can clear, third-party member, evening, overnight and trading session. Corrected: the prime-brokerage give-up key no longer matches every listed give-up; break, lots and session are ambiguous; difference is scoped to reconciliation; DMA resolves by context. | Aliases section changed. | LD-C0245, LD-C0131, LD-C0140, LD-C0181, LD-C0068, LD-C0091, LD-C0011, LD-C0262, LD-C0106, LD-C0101, LD-C0191, LD-C0130, LD-C0102, LD-C0111, LD-C0207, LD-C0186, LD-C0061, LD-C0112 |
| 42. Skills | Give-up skill points to risk for Unaccepted Give-up Exposure; execution skill flags the senses of OTC for block trades and routes order counting for revenue by channel; margin skill no longer calls an unmet call an exception by itself; regulation skill sends client clearing model impacts to clearing services; service-offering skill names the access models available without membership. | Six skill sentences changed. | LD-C0245, LD-C0068, LD-C0210, LD-C0114, LD-C0115, LD-C0116 |
| 42. Wording | LD-A0010 aligned with the Give-up Line values (missing record is a knowledge state); LD-A0031 names the client risk group; LD-A0035 names the third-party executing member; LD-A0020 answers when a service kind is named; LD-A0039 covers the default of a receiving member on pending give-ups; LD-C0165 note on the US initial level. | Wording only; decided answers keep their meaning. | LD-C0131, LD-C0253, LD-C0130, LD-C0052, LD-C0154, LD-C0165 |
| 42. Second pass | Approved by the Ontology Lead on 2026-12-02 (answers "yes they should" on the fixes found by the re-test, and "fold them" on four consistency warnings from a separate synthetic test). Aliases: brokerage also points to brokerage paid (LD-A0003); can we clear; swap and prime broker give-up; exchange fee resolves to LD-C0036 before the ambiguous word exchange; give-up still pending. Load with rows added for Exercise, Position Limit, Third-party Executing Member and Give-up Registration, and extended for Give-up Agreement, Market Access Arrangement and Trading Session. Resolution flags read "blocked" and name each candidate; LD-A0031 names its concepts. Wording: the Initial Margin Requirement summary says margin required, not held; the Give-up Registration summary and layer note say a give-up is complete only when its full quantity is registered; the parties skill and the Client Regulatory Category summary keep the fund exception of LD-C0089; the service offering skill answers "covered" with an Offering Coverage Line and uses the access status values of the Values section. | Concept annotations (Aliases, Resolution flags, Plain-language summaries, Knowledge layers, Load with), ambiguity register, parties and service offering skills | LD-C0019, LD-C0038, LD-C0036, LD-C0044, LD-C0055, LD-C0059, LD-C0088, LD-C0102, LD-C0106, LD-C0130, LD-C0139, LD-C0217, LD-C0229, LD-A0003, LD-A0031 |

No definition changed meaning and no concept was added. The changed annotations are approved by this decision with the wording applied and stay Approved (interim).

## Ontology Lead decision — 2026-12-02 (robustness run)

Evidence: Ontology Lead answer in the project conversation, 2026-12-02 ("yes apply"), on the eight fixes found by the robustness run (18 regression questions, each original, reworded and with one fact changed; 54 synthetic answers graded).

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 43. Aliases | Add `required to clear, must clear, subject to clearing, mandatory clearing` (LD-C0191), `contract value` (LD-C0230), `registration message, CCP registration record` (LD-C0139); extend the `can clear` row with `execute and clear, trade and clear`. | Aliases | LD-C0191, LD-C0230, LD-C0139, LD-A0029 |
| 43. Load with | Clearing Obligation also loads Regulated Product Class; Give-up Registration also loads Give-up Line; new rows Counterparty Regulatory Status → Regulatory Classification and CCP-facing Trade → CCP Interposition. | Load with | LD-C0191, LD-C0192, LD-C0139, LD-C0131, LD-C0089, LD-C0068, LD-C0143, LD-C0054 |
| 43. Usage and skills | Usage note on Regulatory Obligation: with supplied facts the agent gives a conditional conclusion; the internal-layer rule covers where a firm's conclusion about a real party is kept. Skill pitfalls: regulation (do not refuse on complete facts), give-up ("first registered to the giving member" settles the kind), fees (a broker's report is a source record, not a CCP Report). | Usage notes; regulation, give-up and fees skills | LD-C0190, LD-C0133, LD-C0205, LD-C0206 |

No definition changed meaning and no concept was added.

## Ontology Lead decision — 2026-12-02 (margin parameter changes)

Evidence: Ontology Lead answer in the project conversation, 2026-12-02 (option "Decide on what changes, not the notice"), after a second review noted that CCPs also publish routine margin recalibrations by notice or advisory, so the channel does not separate a routine update from a rule change.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 44. Margin parameter changes | Whether a margin parameter change is a Rule Change depends on what changes, not on how it is announced. A routine recalibration under an unchanged method is a new version of the Margin Parameter Set, whatever the channel; a change to which parameters exist or how their values are set, or one needing supervisory validation, is a Rule Change. | Meaning change: definitions of LD-C0064 (list of specifications) and LD-C0160 (last sentence) reworded; margin skill aligned. Both stay Approved (interim) by this decision. | LD-C0064, LD-C0160 |


## Ontology Lead decision — 2026-12-03 (US initial and maintenance levels)

Evidence: a third review (ChatGPT) of the draft expected answers for the hub test questions, shared by the Ontology Lead on 2026-12-03, noted that calling US futures "initial" and "maintenance" two call-trigger levels is imprecise. Approved by the Ontology Lead's merge of the pull request that records this decision.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 45. US initial and maintenance levels | Under US futures margin terms, maintenance is the minimum ongoing level and the call trigger; initial is the opening requirement and the level a call restores after a maintenance breach. Maintenance is still not a separate requirement type (decision 34 unchanged). | Wording correction: the definition of Margin Call Terms names the level a call restores; usage notes on Initial Margin Requirement and Margin Call Terms, the maintenance margin alias, the plain-language summary, the margin skill and the ambiguity register (LD-A0027) no longer call initial a trigger level. | LD-C0044, LD-C0165 |

The kind and structure of no concept changed and no concept was added.

## Ontology Lead decision — 2026-12-03 (third validation run fixes)

Evidence: Ontology Lead answer in the project conversation, 2026-12-03 ("Yes" to applying the fixes), after a third run of the 104 synthetic validation questions against v0.3.11, in which the 29 hub questions were also graded against the owner-approved expected answers.

| Point | Decision | Consequence in the ontology | Affected IDs |
|---|---|---|---|
| 46. Third run fixes | Apply the graders' small fixes that the run supports: aliases, Load with rows, skill sentences, one ambiguity-register sentence, one example and one loading rule. For revenue by channel, the channel is read on the client order; child orders inherit it and are not counted as further client orders (Ontology Lead's answer on 2026-12-03, option "The client order"). | Aliases: "give-up successful/failed" added to the ambiguous successful give-up row; "sponsored access" becomes contextual to Direct Electronic Access Arrangement (sponsored clearing stays LD-C0115); "statement" resolves by issuer (Client Statement or Source Record); new rows for exchange trading hours, position break and revenue by client. Load with: Fee Collector with executing brokerage and exchange fees; CCP Account and CCP Report with Give-up Registration. Skills: execution (channel read on the client order for revenue by channel), give-up (interval before interposition, missing record is not "not registered", as-of reading, deadline change is a Rule Change with a Change Impact Assessment), clearing services (count trades per legal model; criteria reach accounts by kind and function), market access (own-trade access does not permit client clearing). LD-A0026: ask the direction of "the give-up business". Business Date example aligned with the Trading Session example. Agent operating manual: a longer alias wins over a shorter ambiguous one inside it. | LD-C0015, LD-C0036, LD-C0117, LD-C0069, LD-C0081, LD-C0112, LD-C0115, LD-C0126, LD-C0139, LD-C0185, LD-C0200, LD-C0205, LD-C0206, LD-C0207, LD-C0227 |

No definition changed meaning and no concept was added.
