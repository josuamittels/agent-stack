# Shape Product examples

Read the relevant example when choosing how much shaping a case needs. These are fictional instructional scenarios, not research findings, completed skill invocations, or test cases. The source labels refer only to the imagined materials specified within each scenario. Do not reuse their claims as evidence in a real brief.

## Premature feature request: a dashboard builder

### Starting request and available material

The request is, "Build a flexible dashboard builder so finance teams can see what matters."

Assume the following materials have been supplied for this fictional case:

- E1 is a support note describing finance staff exporting invoices and manually finding overdue accounts. It reports behavior in the named accounts but does not establish prevalence or quantify time spent.
- E2 is the existing product's documented capability to filter invoices by status and due date, subject to account permissions.
- E3 is a stakeholder note identifying reduced manual finance triage as a product objective. It does not approve any particular feature or assign delivery capacity.

The team has no supplied task observation, effort estimate, agreed success baseline, or approval for a dashboard platform. A stakeholder's preference for configurable widgets is recorded as a preference.

### Investigation and reframing

The best-supported initial problem is that finance staff need to identify accounts requiring follow-up in their working context. A missing dashboard is one explanation. Difficulty finding existing filters, unclear invoice status, or an unsuitable workflow remain competing explanations.

Inspect the existing filter flow before asking the user what the documentation already answers. If rendered access is available and finding overdue invoices is the bounded question, pass that task and artifact to Audit UX. Expect its scoped UX and accessibility findings, not proof that all finance users need the feature. Without artifact access, describe the proposed inspection and retain the uncertainty.

Ask for a concrete recent triage episode only if its answer changes the choice. Do not begin by asking the requester to specify widgets.

### Example brief excerpt

**Pitch and recommendation.** Reframe the dashboard request around finding overdue accounts. First investigate the discoverability and adequacy of the existing filter workflow. A dedicated overdue-invoice view is the narrower candidate if the current capability cannot serve the task. Do not commit to a configurable dashboard builder on the supplied evidence.

**Strategic fit and authority.** E3 supports the triage objective. Reduced staff effort and more timely follow-up are plausible business mechanisms, not measured benefits. Finance staff, account administrators, support, and the commercial sponsor may have different interests. Confirm the accountable product decision owner and investment boundary before treating the direction as a delivery commitment.

| Option | Reasoning and current disposition |
| --- | --- |
| Improve use of the existing filters | Most direct use of E2; investigate first. A help or process change may suffice, but that is not yet demonstrated. |
| Provide a dedicated overdue-invoice view | Narrow candidate if the task remains difficult. Assess usability and feasibility before commitment. |
| Build a configurable dashboard platform | Broader configuration, permissions, support, and maintenance implications without corresponding evidence of need. Defer. |
| Keep the current workflow unchanged | Preserves capacity but leaves the reported friction in E1 unresolved. Retain as the baseline. |

**Prioritization.** Use a qualitative comparison. Reach, expected impact, and effort are not established, so a RICE score would add false precision. If the existing filters fail the real task, or evidence reveals several materially different recurring jobs, the ranking may change.

**Conditional first delivery slice.** If the dedicated view is selected after investigation, a candidate essential story is: "As finance staff beginning follow-up, I want to identify overdue invoices I am authorized to view so that I can decide which accounts need attention."

Proposed acceptance criteria include the following behaviors, subject to confirming the existing domain rules:

- An invoice appears only when it meets the agreed overdue definition and the actor's access permissions.
- Staff can distinguish an empty result from a failed retrieval and recover without losing the relevant context.
- The core identification and follow-up path remains keyboard-operable and understandable without relying on color alone.

These are proposed delivery criteria. They do not prove reduced triage time. Essential scope covers identifying overdue invoices and reaching the existing follow-up action. Custom widgets, arbitrary chart building, and a cross-product analytics platform are excluded. Fewer configuration choices are an accepted limitation; correct eligibility, permissions, accessible operation, and dependable result states require care.

**Validation and next decision.** Observe intended finance staff using the current flow, inspect representative permission and failure states, and establish the task baseline before setting an outcome target. Retain support demand and incorrect inclusion as guardrails. Proposed participants and responsible roles require confirmation. Ask the accountable owner to choose an existing-capability improvement or fund shaping of the narrow view once the competing explanations are clearer. No implementation is authorized by this brief.

## Weakly evidenced opportunity: automatic project digests

### Starting request and evidence limits

The idea is, "We should add automatic project digests because competitors have them and everyone wants fewer status meetings."

In this fictional case, the only supplied materials are the requester's claim about competitors and an internal suggestion thread. There is no inspected current competitor source, observed customer workflow, validated segment, baseline meeting burden, adoption evidence, or established willingness to pay. The claim that "everyone" wants digests is unsupported. Absence of customer evidence does not establish that the opportunity is worthless.

### Example brief excerpt

**Pitch and recommendation.** Investigate whether a specific group struggles to prepare or obtain project updates before committing to an automated digest. The first investment should resolve the job and adoption question. Do not prioritize feature delivery merely to match a competitor.

**Problem framing.** A possible job is preparing enough context to make a project decision without assembling updates from several places. This is a hypothesis, not a user finding. Other explanations include unclear ownership, irrelevant meetings, untrusted project data, or permission to skip an existing meeting. Buyers seeking cost savings and operators responsible for update accuracy may value different outcomes.

**Business rationale.** Better decision preparation could reduce coordination effort or support retention. Neither effect is established. Distribution inside existing workflows and responsibility for correcting inaccurate summaries would affect adoption and ongoing cost. Urgency remains unproven.

**Options and first investment.** Compare an existing status view, an agreed manual update format, a process change to meetings, and an automated digest. Discovery is recommended before selecting among them. Current primary-source competitor research is useful only if it can clarify a genuine alternative or change the investment choice. Confirming that a feature exists would still leave the user need unresolved.

**Discovery boundary.** Propose reviewing accessible meeting and project-workflow evidence, then examining recent episodes with people who prepare and consume updates. Determine the information needed for an actual decision, where current approaches fail, and the consequences of inaccuracy. Compare the workarounds people already use. Ask the decision owner to agree the investigation's capacity boundary before commissioning interviews or a trial. Timing and effort remain unknown rather than being presented as a fixed research commitment.

**Scope and compromises.** There is no delivery scope or implementation backlog yet, so essential feature stories are premature. The first scope is a bounded inquiry into one context and user group. Generating summaries, adding channels, and building a reusable AI platform are excluded. Focusing on one context limits generalization; it must not erase permission, confidentiality, accessibility, or correction needs if a later trial is proposed.

**Validation and next decision.** Evidence of recurring decision-preparation difficulty, failed alternatives, and willingness to change behavior would support further shaping. Evidence that existing information is sufficient, meetings serve another important function, or inaccurate digests increase verification work would weaken the idea. Establish baselines and meaningful outcome criteria after confirming the job. Interview enthusiasm alone would not demonstrate adoption or commercial viability.

The next decision is whether the evidence justifies a small workflow trial, a different intervention, or no further investment. The product decision owner and research owner are unknown. Mark them as such and request confirmation when their authority or capacity is needed. A complex proposal may warrant Think Deeper for its evidence method. A full UX audit is not appropriate without a relevant artifact and task.

## Defer or avoid building: bidirectional partner synchronization

### Starting request and decisive constraints

The request is, "Build real-time bidirectional synchronization with our partner so operations never reconciles records manually."

For this fictional case, assume three inspected materials:

- E1 is the partner's current API contract, which supports the relevant read operations but does not provide authorized writes.
- E2 is an operations workflow showing that existing import and reconciliation capabilities complete the present job, although operators report some manual effort. Its frequency and cost have not been measured.
- E3 is the ownership record showing no agreed owner for conflict resolution or continuing integration support.

The business case does not establish that eliminating manual reconciliation would outweigh development and operating costs. Real-time operation and bidirectional changes are proposed means, not proven requirements. Missing write capability is a verified feasibility constraint for the proposed approach; it is not merely low confidence that can be discounted in a score.

### Example brief excerpt

**Pitch and recommendation.** Defer bidirectional synchronization and use the existing controlled reconciliation approach for the current need. There is no product build scope now. Reopen the option when the partner supports authorized writes, a reliable source-of-truth and conflict policy is agreed, an operating owner is identified, and measured burden or risk justifies investment.

**Problem and business value.** Operations needs consistent records across the handoff so it can complete the service reliably. Less manual work might be valuable, but the stated goal of "never reconciling" hides ongoing exceptions, conflict handling, and maintenance. Automation without ownership could shift work into less visible failures. The commercial sponsor's preference for a strategic integration does not resolve those constraints.

| Option | Current disposition |
| --- | --- |
| Real-time bidirectional integration | Defer. It depends on missing authorized capability and unresolved ownership. Do not score it as ready to deliver. |
| Narrow one-way use of existing imports | Prefer for the current workflow if its controls and limitations remain adequate. E2 establishes that the documented job can be completed, not that every exception is harmless. |
| Improve the operating process | Consider clarifying responsibilities and recording reconciliation burden using existing tools. This is an operating proposal, not an instruction to change live records. |
| Do nothing further | Viable if existing controls remain adequate and the measured burden does not justify attention. Revisit if failures or costs materially change. |

**Boundaries and compromises.** Exclude new synchronization, unauthorized writes, and a speculative integration backlog. Continue only the existing authorized workflow within its established permissions. Operators accept the current delay and manual work while its cost is assessed. Duplicate handling, source-of-truth rules, failure recovery, and access controls still require care; deferral does not waive them.

**Risks and verification.** The current workaround may hide significant failure or burden. Review its exceptions and measure the work before claiming that it is inexpensive or safe enough. For a consequential operating decision, use Pre-Mortem with the actual review horizon and owner once known. Seek specialist input on unresolved integration behavior rather than inferring it from a product request.

**Success and revisit conditions.** For the existing approach, inspect whether authorized operators can finish reconciliation and recognize unresolved conflicts under the established operating rules. Business savings, acceptable delay, and error targets remain unset pending baselines and an accountable decision. A supplied contractual requirement, harmful recurring failure, materially greater burden, or newly available partner capability could change the choice.

**Next decision.** Ask the accountable owner to accept or revise the interim operating approach and define responsibility for reviewing the burden. Do not present an approval as obtained. There are no feature stories because delivery is not recommended. The brief ends at that decision, without starting integration work or changing the partner system.
