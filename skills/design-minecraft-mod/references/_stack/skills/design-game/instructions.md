---
name: design-game
description: "Plan the player experience, story, mechanics, progression, content and balance for a new game, an existing game or a mod. Use for a Markdown game design document before implementation."
version: "0.1.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "inkle"
  - "Sascha Becker"
type: "skill"
status: "experimental"
---

# Design Game

Turn a premise into a coherent account of what players do, why they care and how their decisions change what happens next.

## Scope

Design a whole game or the requested part, such as a quest line, expansion, progression system or mod. Follow the consequences into adjacent systems. Preserve unrelated parts of the game.

### Boundaries

Keep every helper in planning mode. Read existing material and write only the Markdown plan. Keep intermediate sketches and reviews private. Do not generate assets, produce code, modify game files, build prototypes or start implementation. Describe proposed playtests as future work.

## Inputs

Start with a concept, desired experience or problem in an existing game. Use supplied notes, lore, project files, modpack indexes and technical guides. Look for audience, play context, scope, platform, version and creative commitments. Distinguish established facts, assumptions and proposals.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) before drafting. Use Technical style for rules and decisions and Storytelling style for narrative passages and player walkthroughs. Follow the user's language.

### 1. Establish the experience

Read the [gamification and game design guide](../../guidelines/gamification/reference.md). Use sections 1–5 for the core experience, relevant system sections as decisions arise and sections 19 and 21 for review and handoff. Consult available game and technology guides for constraints that change play. Cite version-sensitive evidence beside the affected decision.

- For a new game, identify a distinctive moment players should want to repeat, what they learn and what makes a session satisfying.
- For an existing game or mod, trace that moment in the current game first. Identify where the change enters, what players already know or own, what must remain valuable and how play returns to the host game. Consider existing saves, optional dependencies and other mods where relevant. Flag unverified support and offer a design fallback.

### 2. Explore different interpretations

Use [Mind Wandering](../mind-wandering/instructions.md) repeatedly during exploration, outlining and revision. Give each pass a concrete question and return with a consequence for play. Start from a striking detail in the brief. Borrow a pattern from an unrelated activity, invert an expected reward or imagine the same event from another participant's perspective. Develop alternatives that give players genuinely different decisions.

Compare the strongest directions against the desired feeling, constraints and cost in unique content. Choose one and explain the decisive tradeoff.

### 3. Sketch the whole journey

Draft a rough path from the opening action through learning, rising pressure, a turning point and a payoff or return. Connect the repeated action to a session goal and longer-term change. For an open world, trace a plausible self-directed journey. For a small addition, show surrounding play only as far as its effects travel.

Return to Mind Wandering at the most predictable stretch. Change the rhythm, reverse a familiar rule or bring back an early detail with a different meaning. Revise the outline around the strongest discovery before expanding it.

### 4. Develop the story through play

Use [Think Deeper](../think-deeper/instructions.md) to follow pivotal choices. At each major milestone connect the player's knowledge, motive, options, obstacle, feedback, changed state and next opportunity. Show what happens on failure, delay or refusal where possible.

Give characters aims that create pressure. Show how a discovery changes a decision and how the world remembers it. Trace branches through their return points or endings. For emergent play, describe how interacting rules create memorable situations without prescribing a plot.

Revisit Mind Wandering for an encounter, place or interaction that feels interchangeable. Develop a concrete example with a setup, a choice and a later consequence. Carry its effects into the rest of the design.

### 5. Specify systems and challenge the balance

Explain each central mechanic through its trigger, available information, actions, costs, resolution, feedback and recovery. Describe interactions, exceptions and persistence where they affect decisions. Connect rewards to later opportunities and increasing challenge to learned skills.

Compare a likely route with a contrasting one, such as an optimizer skipping ahead or a returning player arriving fully equipped. Change a key assumption and follow its effects through later milestones. Where quantities matter, work through an example with units, starting values, gains and losses. Mark proposed values as tuning hypotheses. Identify what to adjust and the tradeoff that creates.

Use [Pre-Mortem](../pre-mortem/instructions.md) to imagine a disappointing first session and a later failure. Look for dominant strategies, dead ends, inaccessible cues, repetitive work, broken story logic and displaced host content. Revise the design. For remaining risks, give a future playtest question, an observable warning sign and a response. Never present predictions as observed results.

### 6. Assemble and reconcile the plan

Lead with the concept and a short player journey. Expand into connected sections on flow, story, milestones, mechanics, content, balance and open decisions. Group future work by playable milestone. Identify what to reuse, change or create, dependencies, the smallest slice that tests the central idea and what can wait.

Walk through the proposed experience from entry to payoff and trace a different choice or setback. Check that prerequisites are attainable, story states agree with rules, rewards arrive when useful and every essential encounter has the content it needs. Correct contradictions and flag unresolved questions where they matter.

## Output

Save one self-contained Markdown document at the requested path or use design-game.md in the project workspace when free. Choose a descriptive unused filename if needed. Link the file and summarize the central design decision and the most consequential uncertainty.
