---
name: build-game
description: "Build, extend or repair a playable game or mod from a concept, design document, assets or existing project. Use for game implementation, engine selection, gameplay tests and runtime verification."
version: "0.2.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "Godot Engine"
  - "Unity Technologies"
  - "Microsoft"
  - "gamedev-skills"
type: "skill"
status: "experimental"
---

# Build Game

Deliver a playable game or a working change to one. Start from the context available and follow a player decision through the rules, feedback and next choice.

## Scope

Use for a new game, prototype, playable feature, mod or gameplay repair. For a design document alone use [Design Game](../design-game/instructions.md). For ordinary software, including rewards in a productivity app, use [Build](../build/instructions.md).

### Boundaries

Preserve the requested scope, existing saves, unrelated work and project constraints. Use original, supplied or licensed assets and record attribution obligations. Keep tests local or in authorized test environments. Separate packaging for local play from publishing, operating services or spending money. Follow Build’s authorization boundaries.

## Inputs

Accept a premise, reference, design, prototype, repository, assets or reproduction steps in any combination. Recover the target platform, input devices, player goals, existing engine and version, delivery format and definition of done from context. A premise alone is enough to start. State reversible assumptions. Ask only when an unresolved choice materially changes the experience, compatibility, cost or scope.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for engineering plans and run instructions. Apply Build’s engineering workflow once across the steps below. Keep its inspection, coding, testing, runtime and independent review requirements. Build Game coordinates the work and supplies the game-specific decisions. Pass completed findings forward.

### 1. Inspect the project and establish the design

Follow Build step 1 before editing. Inspect project instructions, manifests, scene and asset pipelines, existing controls, save formats and launch targets. Run the existing game when possible. For a defect, capture the failing sequence and expected outcome.

When a coordinating skill supplies a completed design handoff and identifies its design owner, use that plan directly. Check it against the inspected project and send only gaps or contradictions back through the caller to that owner. Do not invoke Design Game separately or generate a second plan.

Otherwise invoke [Design Game](../design-game/instructions.md) with the original request, supplied design, established behavior, technical constraints and open decisions. For a concept, obtain the player journey, rules, feedback, content, progression, failure and recovery paths and playable milestones. For an existing design or narrow repair, ask it to reconcile only the affected decisions and preserve settled ones. Reuse its Markdown plan across iterations. Return contradictions with concrete evidence to Design Game.

For either path, use Build’s interface design handoff only for remaining presentation or interaction decisions.

Trace a normal playthrough and an alternate choice or setback. Map each requested outcome to observable behavior and a planned check. Identify the smallest playable slice that tests the riskiest assumption and list what remains after it.

### 2. Choose the stack and plan the implementation

Apply Build steps 2 and 3. Read the [game design guidance](../../guidelines/gamification/reference.md) for affected systems and the applicable coding guides before writing code. Use [TypeScript](../../guidelines/coding/typescript.md), [Python](../../guidelines/coding/python.md), [Java](../../guidelines/coding/java.md) or [SQL](../../guidelines/coding/sql.md) where applicable. Follow project conventions and version-matched official engine documentation for other languages and APIs. Load Build’s relevant accessibility, interaction, motion, audio and visual guidance for player-facing changes.

Keep a compatible existing stack. For a new project or a demonstrated mismatch, compare viable engines, frameworks or platform APIs against the actual game. Weigh 2D or 3D rendering, simulation, asset import, input, accessibility, target exports, licensing, team familiarity, test support and deployment limits. Choose the simplest fit. Record the choice, decisive trade-off and what would warrant revisiting it. Prove uncertain capabilities with a small runnable check before committing to a content pipeline.

Plan versions, dependencies, setup, development launch, test commands, asset processing and target build. Identify ownership of game state, player actions, simulation, presentation, levels and persistence. Trace one input through those boundaries. Use engine conventions and keep rules independently testable where practical. Define lifecycle transitions and which state resets or survives each one. For online play specify authority, synchronization, disconnect recovery and test infrastructure. Avoid introducing services for local play.

Set checks by risk before implementation. Cover rule boundaries with focused tests, scene and asset wiring with integration checks and the critical journey in the actual runtime. Choose relevant performance targets from device constraints and existing baselines. Keep the plan proportionate to the change.

### 3. Build the first playable slice and complete the scope

Follow Build step 4, including its comment-free code and cleanup rules. Connect entry, input, a meaningful choice, visible or audible feedback, a consequence and the next action. Use representative assets to test scale, readability and timing. Exercise this path before multiplying levels or content.

For real-time play use the engine’s timing model. Keep collision-sensitive simulation on the appropriate physics step and time-based presentation independent of frame rate. Handle pauses, lost focus and long frames without replaying stale input. For turn-based play gate actions by phase and prevent duplicate resolution. Control random seeds and time in tests where useful.

Play the slice, compare it with the plan and repair the weakest interaction. Complete the remaining requested milestones. Replace temporary assets as required, remove obsolete paths and verify content references in the target build. Stop at the slice only when it satisfies the request.

### 4. Verify play and obtain independent review

Follow Build steps 5 and 6. Run project checks and exercise the real game with its intended controls. Choose additional checks from the affected risks.

| Risk | Evidence to collect |
| --- | --- |
| Rules and progression | Reproduce an edge case, verify legal and illegal actions, attainable goals and reward or resource invariants. |
| Timing and input | Compare movement and collision across frame rates. Check focus changes, held controls, pause and restart. |
| Save or session state | Reload after meaningful progress, check compatibility and exercise interrupted or invalid state recovery on disposable copies. |
| Presentation and access | Inspect actual gameplay and menus at target sizes. Check legibility, control prompts, focus, feedback alternatives and applicable accessibility settings. |
| Performance and export | Profile a representative busy scene on the target where available. Check frame times, memory or load times as relevant. Launch the packaged result outside the editor when an export is requested. |
| Multiplayer | Use separate test clients to check conflicting actions, latency, disconnects and rejoining against authoritative state. |

Verify a fresh start through a meaningful outcome and a return to play. For a fix, repeat the original trigger and adjacent paths. Record the build, controls, sequence, seed when relevant and observed result. Compare runtime state with rendered feedback. Keep human playtest observations separate from automated evidence. Avoid inferring enjoyment or balance from passing checks.

Give the independent reviewer the design, diff, test results and runtime evidence. Resolve supported findings and repeat affected checks. Report unavailable review, devices, exports or playtesting precisely.

## Output

Return the playable result or changed project, launch and test commands, controls, objective and restart instructions. Link the design and relevant evidence. Summarize consequential stack decisions, changes, verified journeys, review outcome, remaining placeholders and gaps. Distinguish tested platforms from intended targets and unverified behavior from completed work.
