---
name: "product-vision"
description: "Define and test a product vision through target groups, needs, product boundaries, business goals, and explicit strategic choices."
version: "0.1.0"
created: "2026-12-10"
updated: "2026-12-10"
author:
  - "Josua Mittelstaedt"
references:
  - "Roman Pichler"
  - "roadmap.sh"
type: "reference"
status: "experimental"
---

# Product vision

A product vision describes a worthwhile future the product helps create for a defined group of people. Use it when framing a new product, aligning teams, reconsidering a product's purpose, or deciding whether a substantial opportunity belongs in its scope.

A useful vision changes choices. It helps people explain which needs deserve attention, which alternatives the product must outperform, and which attractive ideas the team will decline. Pair the vision with a concise strategy and evidence about its assumptions. An inspiring sentence alone cannot do all of that work.

## Distinguish purpose from plans

| Artifact | Question it answers | Expected stability |
| --- | --- | --- |
| Vision | What better future are we helping create, and for whom? | Durable while the purpose remains relevant. |
| Mission | What enduring contribution does this product or team make? | Relatively stable; terminology varies by organization. |
| Strategy | Which people, needs, advantages, and economic choices will we pursue? | Revisable as evidence and conditions change. |
| Goals | Which observable outcomes matter in the next period? | Bound to a defined horizon and baseline. |
| Roadmap | Which outcomes and initiatives are we exploring or pursuing, in what broad sequence? | Updated as knowledge and constraints change. |
| Backlog | Which candidate work items may support those choices? | Frequently refined, reordered, and pruned. |

Use the organization's established vocabulary if these labels differ. Make the decision role of each artifact explicit. Do not equate the mission with a tactical task list or present a feature roadmap as the vision.

## Prepare the evidence and decision context

Identify the product boundary, current business direction, accountable owner, and intended planning horizon. Gather customer research, usage patterns, commercial constraints, alternatives, relevant capabilities, and previous strategic decisions. For a new product, mark evidence gaps rather than treating a workshop as validation.

Include product, design, engineering, and the functions that understand distribution, operations, customers, and economics. Bring direct user evidence into the discussion. Use [Stakeholder management](stakeholder-management.md) to decide who contributes and who resolves conflicting choices. Workshop attendance should not determine whose needs matter.

## Build a vision board around five decisions

Use a compact board with vision, target group, needs, product, and business goals. Keep each area brief enough to expose contradictions. Add an evidence and assumptions register beside it instead of filling the board with caveats and research transcripts.

### Vision: the future worth pursuing

Describe a meaningful improvement in people's lives or work. Use ordinary language that a person outside the team can understand. Avoid ranking claims such as "be the leading platform" unless the human and business purpose is clear elsewhere.

Default to one or two sentences. A useful starting construction is: "Enable [group in a situation] to [valuable progress], so that [broader benefit]." Rewrite it if the formula produces vague language. "Enable service customers to manage changing plans without losing access to care" is more useful than "revolutionize scheduling with an innovative ecosystem."

The vision may extend beyond the next release, but it should remain connected to a plausible product contribution. Do not promise outcomes the product cannot meaningfully influence.

### Target group: who comes first

Define the primary group by situation, behavior, responsibilities, or constraints that change the product decision. Include geography, organization size, or demographics only when they materially affect needs, access, economics, or delivery.

Separate users, buyers, administrators, and beneficiaries. Choose a primary initial segment when serving everyone would hide incompatible needs. State adjacent groups that might come later and groups outside the current strategy. These boundaries constrain investment; they do not justify ignoring people affected by the product.

For a multi-sided product, describe each side and the exchange of value between them. Explain which side must participate first, what each contributes, and what imbalance could prevent the product from working.

### Needs: progress and unresolved problems

Name a small set of important needs that explain why the group would change its behavior. Describe present alternatives and why they are inadequate in the relevant situation. Distinguish evidence from assumptions about demand.

Use [Jobs to Be Done](jobs-to-be-done.md) to frame progress and [Impact scoring](impact-scoring.md) to compare importance with current satisfaction. "Customers need a dashboard" proposes a solution. "Customers need to know whether a change succeeded before they rearrange their day" gives the team a problem with several possible solutions.

Capture functional, emotional, and social needs where they alter design or adoption. Avoid adding emotional language without evidence from people's experiences.

### Product: the contribution and its boundaries

Describe the product category, central capabilities, and the distinctive way it addresses the selected needs. Keep enough detail to test whether the idea is plausible while allowing the solution to evolve. A vision board should not become an exhaustive feature specification.

Explain the alternative users would otherwise choose, the advantage the product intends to provide, and what makes that advantage credible. Advantage may come from reduced coordination, trusted distribution, specialized workflows, lower total cost, or another relevant mechanism. A technology label alone does not explain value.

State non-goals and necessary constraints. If the vision spans several products, describe each one's contribution and the shared experience. Avoid implying that a single product can own every part of the user's life or workflow.

### Business goals: why the organization can sustain it

Connect user value to an organizational result: revenue, retention, cost reduction, risk reduction, mission delivery, or another legitimate objective. Explain the mechanism. "Customers avoid calls, reducing service effort per completed change" is a hypothesis that can be examined; "improve engagement and revenue" leaves the causal link unclear.

Define a few near-term outcome measures with a baseline, target or directional expectation, population, owner, and review horizon. Pair growth or efficiency measures with guardrails against predictable harm. For example, reduced call volume is undesirable if customers abandon essential changes because help is unavailable.

For public or nonprofit products, use mission and resource sustainability goals rather than inventing a revenue model. An internal product still needs a credible account of adoption, operating cost, and the organizational benefit.

## Work through a complete example

The following board is fictional and illustrative. Its assumptions require validation.

| Area | Proposed choice |
| --- | --- |
| Vision | Customers can adapt appointments to changing plans while keeping reliable access to the service. |
| Target group | Existing customers changing routine appointments; service desk agents support exceptions. Start with one service location and appointment type. |
| Needs | Find an alternative, understand eligibility, retain the original booking if a change fails, and know the result. Current phone coordination is inconvenient outside desk hours. |
| Product | A booking-management service connected to real availability, with clear eligibility and assisted recovery. Initially excludes complex multi-appointment plans. |
| Business goals | Reduce avoidable coordination effort and improve completed changes. In a bounded pilot, measure successful changes per eligible attempt, support contacts per change, and duplicate-booking incidents. Establish baselines before setting targets. |

This board supports a choice: prioritize reliable change confirmation over a broad discovery marketplace. It also exposes a tension: efficiency must not remove necessary assistance. The strategy needs an explicit assisted path and a way to observe failed attempts.

## Test coherence before communicating certainty

Read across the board as a chain: this group has these needs; this product offers a credible improvement; adoption can create this organizational benefit. Check each link separately.

Use these challenges:

- Would the target group recognize the problem in its own experience?
- Does the proposed advantage matter enough to overcome switching costs, habit, and risk?
- Could an existing alternative satisfy the need with a small improvement?
- Can the organization deliver, distribute, support, and sustain the product?
- Do the business goals reward the user outcome or encourage behavior that undermines it?
- Which attractive request would this strategy reject, and why?

Identify the assumptions whose failure would change the strategy. Prioritize checks by consequence, uncertainty, and cost of learning. Interviews can examine situations and alternatives. A prototype can examine usability. A real behavioral trial can examine adoption or willingness to commit. A business model assessment can examine whether benefits plausibly exceed the full cost. No single method validates the entire board.

## Turn the board into decisions

Translate the chosen needs into opportunities and outcome goals. Explore alternative interventions before committing to features. Use [Pitch](pitch.md) to make an investment proposal and [User stories](user-story.md) to shape delivery once the choice is sufficiently understood.

For each significant initiative, explain which need it serves and how it contributes to an outcome. A worthwhile exception, such as a critical reliability repair, should have an explicit rationale. Do not invent a weak vision connection for every maintenance task.

Store the board with its owner, version, assumptions, and review trigger. Communicate both the direction and the choices it excludes. Test understanding by asking teams to apply it to a plausible tradeoff. Repetition of the slogan is a weaker signal than consistent independent decisions.

## Review without turning the vision into a moving target

Review strategy at meaningful planning points and when evidence challenges the target group, need, advantage, or business mechanism. Change goals and plans as learning requires. Change the vision when the underlying purpose is no longer worthwhile or credible, rather than whenever a quarterly target is missed.

Preserve the previous version and explain what changed, why, and which commitments are affected. If teams continue pursuing incompatible directions, resolve the underlying choices and authority before rewriting the vision sentence again.

## Completion check

The vision is usable when the target group, needs, product contribution, and business rationale form a coherent account; the largest assumptions are visible; and real choices follow from it. Leave unvalidated elements labeled as hypotheses. A completed board is an alignment artifact, not proof of product-market fit.
