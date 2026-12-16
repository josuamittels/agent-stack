---
name: "user-story"
description: "Create, refine, split, and map user stories into coherent releases with testable acceptance criteria and explicit learning goals."
version: "0.1.0"
created: "2026-12-10"
updated: "2026-12-10"
author:
  - "Josua Mittelstaedt"
references:
  - "roadmap.sh"
  - "Jeff Patton"
type: "reference"
status: "experimental"
---

# User stories and story mapping

Use a user story to describe a small, meaningful change in what a person can accomplish. Use a story map to understand the wider journey and choose coherent release slices. Together they connect daily delivery to user outcomes without requiring a complete specification before learning begins.

A story is a prompt for shared understanding, followed by enough confirmation to know whether the behavior works. The ticket supports the conversation. Its wording alone cannot establish that the need exists, the solution is useful, or the work is small enough.

## Choose the right artifact

| Situation | Useful artifact | Boundary |
| --- | --- | --- |
| An uncertain problem or demand | Research question or experiment. | Do not imply that delivery has been justified. |
| A large outcome or capability | Epic or [feature brief](pitch.md). | Split before asking a team to commit to detailed delivery. |
| A small user-visible capability | User story with acceptance criteria. | Preserve the outcome when splitting implementation work. |
| A sequence spanning several capabilities | Story map. | Organize around activities rather than architecture. |
| Infrastructure, maintenance, or a defect | Technical task or bug with purpose and verification. | Do not invent a fictional user to force a story sentence. |

Start from an observed problem, [job](jobs-to-be-done.md), or product outcome. Record the evidence and its limits. A stakeholder request is useful input, but it does not by itself validate demand.

## Create a story that supports discussion

Default to: "As a [specific role in a relevant situation], I want to [capability], so that [valuable outcome]." Use plain sentences instead when the formula obscures the need. Identify the actor precisely enough to expose permissions, context, and differing needs.

"As a user, I want a calendar button so that I can click it" names an interface control without explaining value. "As a customer whose plans have changed, I want to move my appointment to an available slot so that I can keep the booking without calling support" gives the team a meaningful problem to solve.

Use this adaptable structure:

```text
Title: Outcome or capability in ordinary language
Actor and situation:
Need and expected value:
Evidence, source date, and unresolved assumptions:
Scope and explicit exclusions:
Acceptance criteria, including relevant failure paths:
Dependencies and open questions, each with an owner:
Design or behavior references where needed:
Measurement or learning expected after release:
```

Keep the template proportionate. Reuse shared quality standards and linked context instead of copying them into every ticket. Link an agreed design when it affects behavior; distinguish required constraints from a proposed implementation that engineering and design can still change.

## Write acceptance criteria as observable behavior

Acceptance criteria define the conditions for accepting this story. They differ from a team's shared definition of done, which covers recurring quality expectations such as review, testing, and operational readiness. They also differ from the product outcome, which may require observation after release.

Use short rules or Given/When/Then scenarios. Choose the form that makes ambiguity easiest to notice. Cover the normal path and the failures that materially change behavior: missing data, permissions, invalid input, concurrency, unavailable dependencies, and recovery. Include accessibility, privacy, security, and performance requirements when this story introduces a relevant risk. Refer to established standards rather than inventing arbitrary thresholds.

For the fictional appointment story:

```text
Given a signed-in customer with a booking eligible for rescheduling,
when they confirm an available replacement slot,
then the booking moves once and the customer receives confirmation.

Given that another customer takes the selected slot before confirmation,
when the change is submitted,
then the original booking remains intact and available alternatives appear.

Given that confirmation is retried after a network interruption,
when the request is processed again,
then the customer has one resulting booking and can see its current state.
```

Clarify who may change a booking, which bookings are eligible, and when notifications are sent before implementation. "Fast," "intuitive," and "works correctly" are not testable criteria. Replace them with observable behavior or an agreed, measurable quality requirement.

Passing these criteria establishes that the agreed capability behaves as specified. It does not establish that customers prefer it or that calls decline. Measure those outcomes separately with a defined population and baseline.

## Refine with the people who will deliver and verify it

Bring product, design, engineering, and the relevant testing or operational perspective together. Walk through a realistic example, identify missing decisions, and estimate only after the scope is understood. Invite specialist input when the behavior affects a consequential constraint.

Check that the story has a useful outcome, negotiable implementation, plausible size, understandable dependencies, and observable acceptance. Independence is a useful design goal, but real dependencies should be visible rather than hidden to satisfy a checklist.

Record unresolved questions with an owner and the point by which an answer is needed. A question that can change feasibility or invalidate the outcome blocks a delivery commitment. A minor visual detail may remain open if the team has a clear way to decide it. Use a timeboxed investigation when a consequential unknown cannot be resolved through discussion; name the evidence it must produce.

## Split by usable behavior

Prefer vertical slices that deliver a complete behavior across the necessary interface, logic, and data. Split by a simpler business rule, a narrower user group, one supported channel, one input type, or a coherent stage of a workflow. Preserve necessary failure handling in each released slice.

For appointment changes, a first slice might support one appointment type within the existing eligibility rules. Later slices can support additional types or assisted changes. Splitting into "database," "API," and "screen" can help organize technical tasks, but those pieces alone do not form independently usable user stories.

Check every split against the original outcome. If one piece cannot be used or meaningfully validated, it may be a task within the story. If the proposed first slice removes a safeguard required for correctness, narrow the population or capability instead.

## Build the story map

Gather people who understand user behavior and delivery constraints. Bring research, observed workflows, current product behavior, and the intended outcome. A map built only from the backlog tends to preserve existing assumptions.

1. Name the user, situation, and goal. Separate materially different journeys rather than blending every role into one path.
2. Arrange high-level activities horizontally in the order the user experiences them. Include entry, completion, and important work outside the product.
3. Add concrete tasks under each activity. Clarify terminology on the board: activities are the backbone, tasks describe what people do, and stories provide candidate slices of product support.
4. Add alternatives, exceptions, and missing evidence under the relevant tasks. Show loops and branches with notes or separate maps when a simple sequence would mislead.
5. Place candidate stories below the tasks. Use vertical order to express relative priority within an activity; annotate dependencies separately.
6. Draw horizontal release boundaries that support a coherent journey. State what the release enables, for whom, and what it will teach.

The horizontal axis represents a journey, not a delivery calendar. A story placed toward the right can still be required in the first release. Vertical placement is local prioritization, not proof that all cards at the same height have equal value.

## Slice a release around an outcome

This fictional map shows a deliberately narrow first release:

| Release | Find the booking | Choose a change | Confirm the change | Know what happened |
| --- | --- | --- | --- | --- |
| First usable slice | Open one eligible booking. | Select an available slot for one appointment type. | Apply the change without losing the original on failure. | See the resulting booking and receive confirmation. |
| Later expansion | Find bookings across accounts. | Support more appointment types. | Add authorized assisted changes. | Offer channel preferences and richer history. |

The first slice spans the journey. It is not complete merely because one column is polished. State the assisted fallback and any operating limits explicitly.

A minimum viable product is the smallest coherent offering that can test a material product assumption with the intended audience. A technical prototype, an internal demonstration, and a production release have different completion conditions. Do not give them the same label without specifying which one is intended.

Select stories for a sprint or work cycle around its goal, dependencies, and capacity. The map shows product context and release intent; it does not require delivering cards in visual order. Revisit the map after research, observed use, or a scope change. Archive obsolete stories instead of letting the map become a permanent inventory of every suggestion.

## Common failures and corrections

| Failure | Correction |
| --- | --- |
| The outcome restates the feature. | Ask what becomes easier, safer, faster, or newly possible. |
| Acceptance criteria dictate every implementation detail. | Preserve real constraints and leave room for the team to solve the problem. |
| The map is a component diagram. | Retell the journey from the actor's entry to completion. |
| The first release stops midway through the journey. | Reduce breadth while retaining an end-to-end usable path. |
| Every story must be fully specified far in advance. | Refine near-term work deeply and retain flexibility farther out. |
| Delivery success is mistaken for product success. | Track behavior and outcomes after the capability is available. |

## Completion check

A story is ready for commitment when the team understands the actor, value, scope, critical behavior, dependencies, and remaining uncertainty well enough to act responsibly. A release slice is ready when its journey is coherent, its required safeguards and support exist, and its learning or outcome measure is defined. After release, reconcile observed behavior with the original need before expanding the map.
