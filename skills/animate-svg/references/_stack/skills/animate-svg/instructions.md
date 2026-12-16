---
name: animate-svg
description: "Animate an existing SVG logo, symbol, icon, or illustration in a requested style. Use for seamless loops, one-shot reveals, and motion refinements to supplied SVG artwork."
version: "0.2.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "MDN contributors"
type: "skill"
status: "experimental"
---

# Animate SVG

Turn the supplied vector artwork into a playable SVG that expresses the requested feeling.

## Scope

Use this workflow for an existing SVG. Original illustration, logo redesign and page transitions fall outside its scope.

### Boundaries

Keep the source intact unless the user requests an in-place edit. Before rendering, read [SVG best practices](../../guidelines/coding/svg.md) and follow “Choose the delivery context” and “Inspect supplied artwork”.

## Inputs

Use the supplied file or complete SVG markup. Request the original if only a screenshot is available. Use any stated mood, playback mode, duration, destination, display size and brand constraints. Default to a restrained seamless loop for ambient artwork and a single settled finish for a reveal or confirmation. Assume standalone SVG image use when the destination is unknown.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

### 1. Find the movement in the artwork

Read [Motion Design](../../guidelines/aesthetics/motion.md), especially sections 7–9, 13–15 and 22–23, including “Animate SVG artwork”. Apply its timing, easing, choreography, accessibility and performance guidance throughout.

Use the baseline and dependency inventory from the SVG guide to identify what must stay recognizable, which parts can move independently and where each attaches.

### 2. Plan and implement the phrase

Translate the mood into a main action, travel, tempo, easing and any supporting response. Pick a characteristic gesture from the drawing. For example, a calm sprig can bend at the stem with the tips following slightly later. Keep the wordmark steady. Sketch the key poses and their times, including the return or final hold.

Implement the selected gesture using “Prepare motion” in [SVG best practices](../../guidelines/coding/svg.md). Apply its source conventions and the sections for the geometry, references, paint and effects you touch. Use Motion Design for the feel and pacing.

### 3. Review the exported file

Follow “Verify the result” in the SVG guide. Watch at least three cycles at normal speed and inspect the seam and reversals frame by frame. For one-shot motion, check the start, finish, hold and replay instead. Compare the gesture with the requested mood. Adjust the movement or simplify costly effects and replay after fixes. Report unavailable playback and performance checks explicitly.

Use `outputs.main` for the final SVG and `evidence.source_svg` for the original markup. Supply `constraints.viewBox` with the exact expected attribute string or null when absent. Derive it from the original by default or from the requested framing.

### 4. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/<skill-name>/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Return the animated SVG as `<stem>.animated.svg` or complete SVG markup. Use [Write](../write/instructions.md) in Technical style for brief playback notes. State the gesture, cycle or playback duration, repetition, reduced-motion behavior, tested context and remaining limitations. Include any static alternative or host control required for the chosen embedding.
