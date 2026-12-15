---
name: "impact-scoring"
description: "Compare product opportunities and initiatives using importance, saturation, impact, reach, confidence, effort, dependencies, and explicit tradeoffs."
version: "0.1.0"
created: "2026-12-10"
updated: "2026-12-10"
author:
  - "Josua Mittelstaedt"
references:
  - "roadmap.sh"
  - "Sean McBride"
type: "reference"
status: "experimental"
---

# Impact scoring and prioritization

Use scoring to make investment assumptions visible and compare plausible choices against a shared outcome. A score summarizes judgment. It does not create evidence, decide strategy, or remove accountability for a tradeoff.

Separate opportunity selection from solution selection. Importance and current satisfaction help identify worthwhile problems. Impact, reach, confidence, and effort help compare interventions for those problems. A severe unmet need does not establish that a proposed feature will solve it.

## Frame the decision before choosing a framework

State the target population, outcome, decision horizon, available capacity, and comparable unit of work. For example: "Choose the next initiative to reduce avoidable rescheduling calls among existing customers over the next quarter." Use the same horizon and unit across candidates.

Apply hard constraints first. Required safeguards, critical reliability work, and binding commitments need an explicit treatment rather than a deliberately inflated score. Separate mandatory work from discretionary investment, validate why it is mandatory, and still compare ways to meet the requirement efficiently. Reserve capacity deliberately for maintenance, discovery, and strategic options when the product needs them.

Include credible alternatives: a smaller intervention, a process change, improving existing behavior, and doing nothing for now. Compare initiatives at similar levels of scope. An entire platform and a small button change cannot be fairly ranked without considering their different purposes and dependencies.

## Choose the smallest useful method

| Decision | Default method | Use a different method when |
| --- | --- | --- |
| Which needs warrant deeper discovery? | Importance versus current satisfaction or saturation. | The need is already established and a delivery choice is required. |
| Which ideas deserve initial attention? | Impact versus effort, with uncertainty noted. | Close or consequential choices need more explicit assumptions. |
| Which comparable initiatives offer value for effort? | Reach, impact, confidence, and effort, or RICE. | Benefits are too different to share meaningful scales. |
| Which delivery items are too large or uncertain? | Collaborative relative estimation and splitting. | A real investment decision requires value evidence. |
| Which time-sensitive option should happen first? | Compare the consequence of delay alongside effort. | The deadline is a preference without a demonstrated consequence. |

Avoid combining every framework into one weighted formula. Additional criteria can double-count the same benefit or hide a strategic choice inside arbitrary weights. Use separate views when they answer different questions.

## Assess importance and saturation

Write needs as outcomes people seek, independent of a proposed solution. Investigate how important each need is in a specific situation and how well current alternatives satisfy it. Here, saturation means the degree to which a need is already served. It does not mean market penetration, audience reach, or the number of competitors.

Include spreadsheets, manual work, services, workarounds, and doing nothing among the alternatives. Ask about actual behavior, consequences, and recent incidents before asking for ratings. Users can describe a task as important while rarely encountering it; frequency and consequence help interpret that answer.

| Importance | Current satisfaction | Implication |
| --- | --- | --- |
| High | Low | Investigate an underserved need and the reasons alternatives fail. |
| High | High | Improve only with a credible advantage or changing circumstance. |
| Low | Low | Check for a valuable niche or a hidden obligation before investing broadly. |
| Low | High | Additional sophistication may add little value; consider simplification. |

Use qualitative categories early. For a survey, define the population, questions, response anchors, recruitment, and respondent count. Compare importance and satisfaction within meaningful segments and preserve variation. An overall average can hide a small group with a consequential unmet need.

Do not treat the gap between two ordinal ratings as a measured financial opportunity. Opportunity formulas are optional aids when their scales and assumptions are understood; the default is to inspect the two dimensions separately and validate the shortlisted needs. Avoid inventing an additional saturation multiplier in RICE: satisfaction often already informs the impact estimate.

## Use impact versus effort for initial sorting

Define impact against one outcome and effort across the work needed to achieve it. Plot candidates using low, medium, and high categories anchored to examples. Annotate evidence strength and uncertainty. Invite engineering and design to estimate delivery work rather than letting the proposer set both value and cost alone.

High-impact, lower-effort work is a useful starting point. High-impact, higher-effort work may need a smaller slice or staged commitment. Lower-impact work should have an explicit maintenance, learning, or strategic rationale. Small work is not automatically worthwhile; many small changes can consume the capacity needed for a larger valuable outcome.

Use relative estimation to expose disagreement and split oversized work. If using silent placement into size buckets, set aside repeatedly moved items for discussion. Agreement on a bucket does not turn it into a calendar forecast. Translate estimates into delivery expectations using actual capacity, dependencies, and experience.

## Make RICE inputs comparable

Use `score = (reach × impact × confidence) / effort` for comparable initiatives. Freeze definitions before scoring, record source dates and owners, and retain the original inputs alongside the result.

| Factor | Operational definition | Common error |
| --- | --- | --- |
| Reach | Distinct eligible people, accounts, or events expected to encounter the intervention within the agreed horizon. Choose one unit. | Mixing transactions and people, or counting the entire customer base. |
| Impact | Expected improvement per reached unit on the chosen outcome. Use a shared relative scale or a defensible estimate in real units. | Using total benefit and multiplying it by reach again. |
| Confidence | A transparent discount reflecting support for the estimates. | Treating enthusiasm, seniority, or a nominal percentage as a calibrated probability. |
| Effort | Total relevant work, including product, design, engineering, validation, rollout, and necessary operating preparation. | Counting only coding or confusing elapsed time with person-time. |

For a conventional relative impact scale, use 0.25, 0.5, 1, 2, and 3, with descriptions tied to the same outcome. Calibrate examples with the team before assigning candidates. These values express a heuristic ratio, so the resulting score is a comparison index rather than a precise measure of value.

For confidence, a practical starting scale is 0.5 for limited support, 0.8 for moderate support, and 1.0 for strong support. Document which reach, impact, and effort assumptions remain weak. These labels do not imply that the estimate is true with the stated probability, and 1.0 does not mean certainty. Ideas below the team's minimum evidence level should enter discovery rather than receive an invented precise score.

Use one effort unit, such as person-weeks, across the comparison. A zero denominator is invalid. If work is too small to estimate reliably, apply a documented minimum bucket consistently. Record recurring costs and specialist bottlenecks separately when a single effort total would conceal them.

## Worked comparison and sensitivity

All values below are illustrative. The population is eligible customer accounts in one quarter, impact uses the same relative scale, and effort is person-weeks.

| Candidate | Reach | Impact | Confidence | Effort | RICE score |
| --- | ---: | ---: | ---: | ---: | ---: |
| Clearer change instructions | 1,000 | 0.5 | 0.8 | 2 | 200 |
| Self-service rescheduling | 600 | 2 | 0.8 | 6 | 160 |
| Reminder preference controls | 800 | 0.5 | 0.5 | 4 | 50 |

The first candidate ranks highest under these assumptions. It is not therefore the best choice under every plausible estimate. If the per-account impact of self-service is 3 rather than 2, its score becomes 240. If its effort is 8 rather than 6 person-weeks, its original score falls to 120.

Ask which input could reverse the decision. Here, test whether clearer instructions resolve the underlying difficulty and whether customers can actually complete a reschedule. Prefer a small experiment when uncertainty is consequential and inexpensive to reduce. Do not spend weeks refining a score if a short observation or prototype test would answer the disputed assumption.

When comparing combined initiatives, account for overlap. Adding instructions and self-service may not produce the sum of their standalone benefits. Shared users, cannibalization, prerequisites, and changed behavior can reduce or increase the joint effect. RICE alone does not optimize a constrained portfolio.

## Move from ranking to an investment choice

Review strategic fit, dependencies, bottleneck capacity, accessibility and other relevant harms, ongoing cost, reversibility, and the consequence of delay. Keep those judgments visible rather than silently changing inputs until the preferred initiative wins.

If an enabling initiative unlocks several benefits, compare the bundle or allocate the shared effort explicitly. Do not credit each dependent initiative with the entire enabling benefit while omitting its cost. Sequence necessary prerequisites even if their standalone score is low.

Use a cost-of-delay discussion when timing changes value materially: describe what is lost, by when, for whom, and how the estimate was made. A revenue deadline, contractual obligation, and an internal preference require different evidence. Avoid forcing incompatible financial and social effects into one universal score.

The decision owner records the chosen option, alternatives, assumptions, sensitivity, exceptions to rank order, capacity allocation, and review trigger. A lower-ranked choice is legitimate when its rationale is explicit and open to challenge.

## Revisit estimates through observed outcomes

Before delivery, define the baseline, target behavior, observation window, and guardrails. After release, compare actual reach, effort, and outcome movement with estimates. Distinguish implementation failure, adoption failure, and a weak value hypothesis. An observed before-and-after change alone does not prove that the initiative caused it.

Update calibration using what was learned. Do not retrospectively rewrite the initial score to make the decision look inevitable. Rescore when evidence, scope, strategy, costs, or dependencies materially change; a fixed recurring ceremony is optional.

## Completion check

A usable comparison has one decision frame, comparable units, sourced assumptions, a clear treatment of uncertainty, checked arithmetic, and visible constraints. A usable decision names an owner and explains why the selected investment deserves capacity now. Stop scoring when further precision is unlikely to change the next action.
