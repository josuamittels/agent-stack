---
name: "stakeholder-management"
description: "Identify affected people, establish product decision rights, plan engagement, and resolve stakeholder conflicts without losing user outcomes."
version: "0.1.0"
created: "2026-12-10"
updated: "2026-12-10"
author:
  - "Josua Mittelstaedt"
references:
  - "roadmap.sh"
  - "Ronald K. Mitchell"
  - "Bradley R. Agle"
  - "Donna J. Wood"
  - "Thomas Donaldson"
  - "Lee E. Preston"
type: "reference"
status: "experimental"
---

# Stakeholder management

Stakeholder management creates the relationships and decision conditions needed to deliver worthwhile product outcomes. Use it when joining a team, choosing strategy, making a consequential tradeoff, coordinating dependencies, or changing how a product affects people. A stakeholder is anyone who can affect the product or is affected by it, including people without purchasing power or organizational authority.

The working output is a stakeholder register, a proportionate engagement plan, and clear decision rights. The work succeeds when affected perspectives inform choices, dependencies have owners, and people understand a decision and its consequences. Universal agreement is rarely a useful completion condition.

## Start with the decision and its consequences

Define the outcome, proposed change, scope, decision deadline, and person accountable for the choice. Establish what is open to influence and what is already constrained. Consultation is misleading when participants are invited to shape a decision that has already been made.

Distinguish three questions throughout the work:

| Question | What it establishes | What it cannot establish |
| --- | --- | --- |
| Who can influence this decision? | Power, access, resource control, and dependencies. | Whether a request is justified. |
| Whose interests or rights are affected? | Legitimate claims, exposure to harm, and duties of care. | Whether someone can secure management attention. |
| Whose input improves the decision? | Experience, evidence, expertise, and implementation knowledge. | Formal authority to approve it. |

A large customer's request may deserve attention because of commercial dependence. It still needs evaluation against user needs, strategy, cost, and effects on other customers. A small affected group may deserve direct involvement even when it cannot block a launch.

## Identify people beyond the reporting structure

Begin with users, buyers, administrators, support, sales, marketing, design, engineering, operations, leadership, and relevant specialist functions. Include partners, suppliers, noncustomers, and people who bear consequences without using the product. For an internal product, include the teams whose work or incentives will change.

Ask each initial contact who else is affected, who controls a dependency, and whose perspective is missing. Separate buyer, operator, and beneficiary when their needs differ. A senior representative can explain a department's objectives but may not represent the people performing the work.

Create a register with the following fields. Keep factual information separate from your interpretation of relationships.

| Field | Useful content |
| --- | --- |
| Person or group and representative | Role, relationship to the product, and how to reach them. |
| Interests and desired outcomes | What they are trying to achieve and how they judge success. |
| Impact and legitimate claims | Benefits, burdens, rights, and exposure to failure. |
| Influence and dependencies | Formal authority, informal influence, resources, and approvals. |
| Urgency | Why attention is time-sensitive and what happens if delayed. |
| Evidence and uncertainty | Observed behavior, stated position, and assumptions to check. |
| Engagement and owner | Purpose, channel, cadence, next action, and responsible person. |
| Decision role | Driver, approver, contributor, or recipient of the outcome. |

Do not treat a group's position as permanent or uniform. Record material disagreement within a group. Use role-level records where named personal records add little value.

## Choose an engagement approach

Default to a simple influence-interest map for allocating communication effort. Use relative categories with a short rationale rather than unexplained numerical scores.

| Relationship | Default approach | Check before using it |
| --- | --- | --- |
| High influence, high interest | Collaborate early on framing, options, and tradeoffs. | Are they influencing a choice or expecting a veto? |
| High influence, lower interest | Provide concise decision briefs at meaningful checkpoints. | Which exceptions or risks require immediate contact? |
| Lower influence, high interest | Maintain an accessible feedback route and regular relevant updates. | Do they need direct participation because consequences are substantial? |
| Lower influence, lower interest | Offer a discoverable summary and monitor changes. | Is apparent disinterest caused by exclusion or poor access? |

Overlay legitimacy, urgency, and severity of impact before finalizing the plan. Power, legitimacy, and urgency describe different relationship attributes; none should be silently substituted for another. Use this overlay when the grid would otherwise overlook affected groups, urgent harms, or obligations. It is a reasoning aid, not a validated scoring formula or a ranking of people's worth.

For every consequential engagement, specify the purpose. Informing communicates a settled choice. Consulting gathers input before the decision. Collaborating develops options together. Delegating transfers a defined decision within boundaries. Name the real level of participation so people can judge whether involvement is useful.

## Establish decision rights before disagreement escalates

For a bounded product decision, default to one driver who assembles evidence and moves the work forward, one accountable approver, named contributors, and people who need the result. A product manager need not be the approver for every decision. Use existing organizational roles where they are clear rather than adding a second competing scheme.

Record the decision scope, authority, required consultation, specialist signoffs, deadline, and escalation route. Separate product prioritization from specialist approval: for example, a security constraint may restrict release without transferring every product choice to security. Where multiple approvals are mandatory, define each one's scope and a single owner for resolving conflicts.

Agree how late input is handled. New evidence of material harm, infeasibility, or a broken assumption can reopen a decision. A repeated preference without new information normally enters the next review. Do not treat silence as consent unless that convention was explicitly established and the people involved could reasonably respond.

## Turn requests into interests and options

When someone asks for a feature, clarify the underlying outcome, affected population, evidence, deadline, and consequence of doing nothing. Ask what makes the proposed solution necessary. Capture commitments already made to customers, but verify their terms before treating them as obligations.

For a conflict:

1. State the competing outcomes in language both sides recognize.
2. Separate disputed facts, uncertainty, preferences, and constraints.
3. Agree the decision criteria, including user value, business effect, effort, and relevant harms.
4. Compare credible options, including a smaller intervention, a trial, and deferral.
5. Identify what evidence could change the choice and whether obtaining it is worth the delay.
6. Ask the accountable person to decide, then record the rationale, consequences, dissent, and review trigger.

Use [Impact scoring](impact-scoring.md) when comparable investment choices need structured comparison. A score supports the discussion; it cannot settle a dispute about whose needs matter or who has authority.

Escalate when authority is unclear, a dependency owner cannot commit, or the consequences exceed the team's mandate. Bring the decision, options, recommendation, unresolved disagreement, and latest useful decision date. Escalating a personal complaint without a concrete choice rarely resolves the underlying problem.

## Communicate around decisions and changes

Use a shared decision record for durable context. Use asynchronous updates for routine progress, demonstrations for behavior that people need to experience, and direct discussion for unresolved ambiguity or conflict. Let the consequence and pace of change determine cadence. A weekly meeting without a decision, useful feedback, or coordination need should be shortened, replaced, or removed.

A useful update states the outcome being pursued, what changed, evidence learned, the decision or help needed, owner, and next checkpoint. Adapt emphasis to the audience while keeping facts consistent. Distinguish an exploration, a forecast, an approved commitment, and an available capability.

Before a consequential forum, give affected contributors enough context and time to raise problems. This preparation should surface disagreement rather than manufacture an appearance of consensus. Afterward, close the loop with contributors whose input was rejected and explain why.

## Worked example: a booking product

This fictional example concerns a proposal to let customers reschedule appointments without calling a service desk. The product goal is to reduce avoidable calls while keeping appointment availability accurate.

| Stakeholder | Interest or constraint | Engagement and decision role |
| --- | --- | --- |
| Service desk agents | Fewer repetitive calls; no extra cleanup after failed changes. | Observe current work, review recovery flows, and contribute to pilot criteria. |
| Customers needing assisted access | Complete a change even when digital self-service is unsuitable. | Direct research and an accessible assisted route despite limited organizational influence. |
| Operations lead | Capacity rules and reliable appointment allocation. | Contribute constraints and own operational readiness. |
| Engineering lead | Atomic booking changes and dependency reliability. | Contribute feasibility evidence and own the technical dependency. |
| Product lead | Outcome, investment, and scope. | Approve the bounded pilot after consulting the named contributors. |

Sales wants an immediate launch for a prospect. Operations fears duplicate bookings. The team separates the launch preference from the allocation constraint, then proposes a pilot for one appointment type with monitoring and an assisted fallback. The decision record names the pilot owner, allocation checks, rollout conditions, and evidence that would stop expansion. A prospect's deadline influences the timing discussion without replacing the safety and feasibility checks.

## Maintain the relationships and protect sensitive information

Review the register at strategy changes, team changes, dependency failures, and before major commitments. Check whether people actually receive useful information and can affect decisions at the promised stage. Repeated surprises, unanswered concerns, late vetoes, and decisions reopened without new evidence are signals to repair the engagement plan.

Keep speculative assessments of influence, incentives, or conflict in a restricted working space. Share decision rights, agreed responsibilities, and factual summaries more broadly. Avoid gossip, personality labels, and unnecessary personal data. Apply the organization's retention and access rules rather than turning a stakeholder map into a permanent personnel dossier.

## Completion check

Before a consequential decision, confirm that affected groups are represented, the authority is explicit, key dependencies have owners, and material disagreement is visible. After the decision, confirm that people know the outcome, rationale, next action, and reopening conditions. Judge the process by decision quality and follow-through, alongside participant feedback; attendance and update volume are weak substitutes.
