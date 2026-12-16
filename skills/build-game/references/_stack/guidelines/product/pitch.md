---
name: "product-pitch"
description: "Prepare product pitches and feature briefs that expose the problem, proposed investment, alternatives, evidence, scope, risks, and decision required."
version: "0.1.0"
created: "2026-12-10"
updated: "2026-12-10"
author:
  - "Josua Mittelstaedt"
references:
  - "Basecamp"
  - "roadmap.sh"
type: "reference"
status: "experimental"
---

# Product pitches and feature briefs

A product pitch helps an audience make a specific choice about a product investment. A feature brief provides the shared context needed to examine and develop a bounded capability. Use them to obtain a decision, expose uncertainty, and coordinate work across functions.

Default to a concise written brief before producing presentation slides. Writing makes gaps and assumptions easier to inspect. Use a demonstration, sketch, or short deck when the audience needs to experience behavior or compare a spatial flow. Keep the decision and supporting evidence available after the presentation.

## Match the artifact to the decision

| Artifact | Main purpose | Required emphasis |
| --- | --- | --- |
| Short product pitch | Establish relevance and earn a concrete next step. | Audience, important problem, credible benefit, and ask. |
| Product investment proposal | Decide whether and how to invest in a product or major direction. | Target group, alternatives, business mechanism, distribution, capabilities, risks, and staged investment. |
| Feature brief | Align a team and stakeholders around a bounded opportunity and approach. | User situation, outcome, scope, solution outline, dependencies, and validation. |
| Delivery specification | Resolve detailed behavior needed for implementation. | Acceptance criteria, interactions, data, and relevant quality requirements. |

An internal funding pitch and a customer sales pitch make different requests. The first must make opportunity cost and uncertainty visible. The second should explain truthful value for the buyer's situation and ask for an appropriate next step. Do not imply that a concept, prototype, or forecast is an available capability.

## Begin with the audience and the ask

Identify who decides, what they can authorize, what they already know, and what they need to compare. State the decision in the first paragraph: research funding, permission for a pilot, a delivery investment, or a customer commitment. Name the requested capacity, owner, and decision horizon.

"We want feedback on rescheduling" is ambiguous. "Approve a two-week investigation by one product manager, one designer, and an engineer contributing two days, before deciding whether to fund a pilot" gives the audience a bounded choice. Treat that example as an investment cap, not an estimate of all work needed to solve the problem.

For a substantial new product, connect the ask to the [vision](vision.md), the initial segment, how the product reaches that segment, and why the organization can sustain the offering. For a feature, use existing strategy as context rather than restating the full company narrative.

## Establish the problem with evidence

Describe a real situation, the actor's goal, the current alternative, the obstacle, and its consequence. A concrete example can make the problem intelligible, but distinguish that example from evidence of prevalence.

For each material evidence claim, include the source, date, population, and limitation in the working brief. Separate observations, interpretation, and assumptions. "Five recent interview participants described calling twice to confirm a change" supports a problem hypothesis in that recruited group. It does not establish how many customers have the same problem or what a feature will earn.

Explain why the problem matters now. Describe an actual change in circumstances or a consequence of delay; avoid urgency created solely by presentation language. If demand is uncertain, pitch the investigation needed to resolve it before proposing full delivery.

## Compare credible options

Describe the proposed approach at enough resolution for the audience to understand the behavior and feasibility. Show a short flow or sketch when words would conceal a consequential interaction. Preserve implementation flexibility unless a real constraint requires a particular design.

Include the status quo and the strongest relevant alternative. A process improvement or narrower capability may meet the need at lower cost. Explain why the proposed approach is preferable and what evidence would favor the alternative. Use [Impact scoring](impact-scoring.md) for a structured comparison when the initiatives share meaningful units.

State the investment appetite: the amount of time, money, or capacity the organization is willing to spend for this opportunity. Separately record the team's effort estimate and its uncertainty. If the estimate exceeds the appetite, narrow the scope, seek more capacity, or decline the bet. Renaming an estimate as an appetite does not make the work fit.

## Make scope, risks, and outcomes inspectable

Define the smallest coherent result, the initial audience, explicit exclusions, and necessary dependencies. Describe expected benefits through a mechanism that can fail: the capability changes behavior, which improves a user outcome, which may contribute to an organizational outcome.

Specify a baseline, outcome measure, observation window, and guardrails before requesting delivery approval. Label forecasts as forecasts. When values are unavailable, explain how the first stage will establish them. Downloads, impressions, or feature availability can describe activity without establishing value.

List the risks that could change the decision: weak demand, switching friction, infeasibility, operating burden, unavailable dependencies, or harmful side effects. Include the evidence needed to retire each risk, an owner, and a stop or review condition. Mention likely implementation traps and areas deliberately excluded so the team does not discover an uncontrolled expansion after approval.

## Use a reusable feature brief

Default to one to three pages for a bounded feature, with linked supporting evidence. Expand only when the decision requires more detail. A short brief with hidden assumptions is less useful than a slightly longer one that supports scrutiny.

```text
Title, owner, date, version, and status:
Decision requested, accountable approver, and latest useful decision date:
Strategic connection and target group:
User situation, problem, current alternative, and consequences:
Evidence, its limitations, and critical assumptions:
Desired user outcome and business mechanism:
Options considered, including the status quo:
Proposed approach and smallest coherent scope:
Non-goals and constraints:
Investment appetite, effort range, and opportunity cost:
Dependencies, operating needs, and responsible owners:
Risks, validation plan, and stop conditions:
Baseline, success measures, guardrails, and review window:
Decision, rationale, conditions, and next checkpoint:
```

Prepare the first version with product, design, engineering, and the relevant business perspective. Ask contributors to challenge different assumptions, rather than taking turns expanding their preferred scope. Keep material disagreement visible for the decision owner.

## Worked feature pitch

The following is a fictional example. Counts, capacity, and time limits are illustrative proposal details, not reported research results.

**Ask.** Approve a bounded investigation of customer self-service rescheduling. Cap the work at two weeks of product and design effort, with two days of engineering input. Decide on a pilot only after reviewing the findings.

**Problem.** Customers whose plans change currently contact the service desk. The team has several reported cases of repeated calls, but has not established prevalence or whether customers can complete a change independently.

**Approach and alternatives.** Examine an end-to-end change flow for one appointment type. Compare it with clearer existing instructions and improved desk routing. A prototype must show availability, eligibility, confirmation, and recovery when the chosen slot disappears.

**Why it might work.** If customers can complete an eligible change without assistance, some coordination calls may become unnecessary. This depends on reliable availability and understandable rules. The investigation should test those assumptions, not promise a support-cost reduction.

**Boundaries.** Exclude cancellations, group bookings, and multi-appointment plans. Retain the current assisted route. Engineering checks the allocation dependency before anyone commits to production scope.

**Decision after discovery.** Review observed task completion and failure behavior with intended users, the eligible population and support baseline, and a feasibility assessment. Propose a pilot only if the need remains material and the critical failures have a credible resolution. Stop or reframe if existing instructions solve the problem or the dependency cannot support reliable changes.

This pitch asks for learning capacity and defines the later decision. A delivery pitch would additionally need a delivery effort range, rollout owner, operational controls, and agreed pilot outcome thresholds.

## Present for a decision

Provide a pre-read when the decision is consequential. In the meeting, establish the ask, show the problem and evidence, explain the approach and alternatives, and focus discussion on unresolved choices. Adapt the emphasis to the audience without changing the facts. Commercial stakeholders may need economic assumptions; engineering may need feasibility and dependencies; neither perspective replaces the others.

Separate clarifying questions from objections to evidence, scope, risk, or strategic fit. Record what would resolve each consequential objection. If new information invalidates the recommendation, revise it. Do not use presentation polish to cover an unresolved product question.

End with an explicit disposition: approved, approved with conditions, deferred pending named evidence, or declined. Name the decision owner, capacity authorized, conditions, next action, and review point. "Everyone seemed positive" is not an approval record.

## Keep the brief useful after approval

Update the current brief when scope, assumptions, outcomes, or dependencies materially change. Preserve the approved version and decision history so later readers can distinguish the initial commitment from subsequent learning. Link [user stories and the story map](user-story.md) for delivery detail rather than duplicating them in the pitch.

Reopen the investment when it no longer fits the appetite or its value hypothesis weakens. At the agreed review point, compare the result with the intended outcome and decide whether to continue, change, or stop. Shipping a feature does not automatically justify the next stage.

## Completion check

The audience should be able to identify the problem, evidence limits, proposed investment, strongest alternative, scope, principal risk, expected outcome, and exact decision required. If they cannot, improve the brief before adding more slides.
