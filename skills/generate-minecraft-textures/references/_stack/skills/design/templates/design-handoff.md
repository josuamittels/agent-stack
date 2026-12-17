# Design handoff: [task]

Use only sections relevant to the task. Replace prompts with decisions and evidence; remove unused scaffolding. A small change can be an amendment to an existing handoff.

## Outcome and scope

- Users, situation, primary job, and success condition.
- Requested behavior, fixed constraints, affected surfaces, and exclusions.
- Facts and assumptions, their sources, and material unknowns.

## Project evidence

- Relevant routes, feature behavior, permissions, and data constraints, with paths.
- Existing rendered views inspected and their states; source-only inferences and evidence gaps.
- Component APIs/variants, token definitions, assets, and conventions that constrain the plan.
- Research and brand inputs, including limits.

## Selected direction

- Desired experience expressed through hierarchy, density, rhythm, typography, colour, surfaces, and interaction emphasis.
- Applicable aesthetics sections and consequential decisions they informed.
- What carries forward from the current system; justified exceptions and affected consumers.
- Material alternatives considered, selection reason, and tradeoffs.
- Suggested mechanisms changed to better serve the intended outcome; explicit requirements awaiting a decision remain unchanged.

## Play systems, when applicable

For games and gamified applications, use the gamification reference's implementation contract for the affected systems. Omit this section for other tasks or link the current play contract for an unchanged system.

- Player promise, core loop, intended dynamics, and useful outcome beyond engagement when applicable.
- Operative rules, state transitions, action costs, timing, resolution, failure, quitting, and return.
- Relevant reward eligibility, progression, economy, randomness, narrative, and social decisions; mark inapplicable systems.
- Settled rules, tunable values with units, existing contracts to preserve, and unresolved hypotheses.
- Prototype/playtest questions, balance risks, and acceptance checks; separate implementation evidence from claims requiring players.

## Journey and layout

- Entry, actions, navigation, success, exit/back, and recovery sequence.
- Link or embed the layout representation with grouping, order, scale, and action emphasis.
- Specify relevant narrow/wide arrangements, resizing rules, and content extremes.

## Component and visual decisions

| Region or control | Existing path/export and variant, or proposed addition | Tokens/values and composition rules | Behavior or shared-consumer implications |
| --- | --- | --- | --- |

Identify actual definitions; distinguish proposed identifiers. Include asset treatment, typography roles, widths, alignment, spacing, themes, and authored motion where relevant.

## Interface copy

| Location and state | Exact visible copy | Accessible name or supporting explanation when different | Language/source constraints |
| --- | --- | --- | --- |

Include labels, actions, hints, validation, errors, empty states, confirmations, and feedback where needed. Explain why optional depth is disclosed elsewhere.

## Interaction and state contract

| Screen/control and initial state | Trigger and resulting state | Feedback, focus, persistence, and recovery | Evidence or implementation dependency |
| --- | --- | --- | --- |

Cover applicable loading, empty, partial, invalid, error, disabled, denied, success, and destructive states. State material inapplicability. Specify keyboard/input, dismissal, back, retry, and cancellation behavior where relevant.

## Adaptation and content

Define ordering, stacking, wrapping, overflow, navigation/action placement, supported input, text expansion, themes, and localization. Record representative content ranges and the layout response.

## Critique and failure prevention

- Material proposal findings and resulting revisions.
- Any actual audit artifacts, reviewed scope, and evidence limits.
- Pre-mortem horizon, failure path, basis, warning sign, and design response or verification check.

## Acceptance and handoff status

| User task or design requirement | Concrete acceptance check | Owner and evidence needed | Status or gap |
| --- | --- | --- | --- |

Separate source/planning checks from Build's rendered and behavioral checks and later user validation. Name unresolved blockers and their effect; distinguish assumptions and bounded implementation choices. State readiness and the receiving implementation owner.
