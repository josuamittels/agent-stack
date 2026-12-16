---
name: design-minecraft-mod
description: "Design a Minecraft Java Edition mod or feature for vanilla play or an existing modpack. Give Design Game the target game, progression, integration and balance context and return its Markdown game design document."
version: "0.1.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "KubeJS"
  - "NeoForged"
type: "skill"
status: "experimental"
---

# Design Minecraft Mod

Ground [Design Game](../design-game/instructions.md) in the Minecraft experience players already have. Explain how the mod changes their choices and what remains worth doing afterward.

## Scope

Use for planning a Java Edition mod, a new feature, a balance change or an adaptation to a specific pack. When called during a build, return the plan to the caller for implementation.

### Boundaries

Keep the work read-only apart from the single design document. Use existing pack evidence. Do not launch the game, change the instance, generate assets, create a separate pack index or implement the mod. Describe proposed playtests as future work.

## Inputs

Start with a concept, player problem, existing design or change request. Use supplied Minecraft and loader versions, mod sources, modpack index, instance files, configuration, scripts, quest chains, world settings, style guides and multiplayer constraints when available. A premise alone is enough. Separate confirmed behavior, assumptions and proposed changes. Ask only when an unknown materially changes the design.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for rules and balance and Storytelling style for player walkthroughs. Follow the user's language.

### 1. Establish the baseline

Read the [Minecraft mod development guide](../../guidelines/apps/minecraft/mod-development.md) for the relevant game structure, content, integrations and constraints. Trace the player's current route from discovery to payoff. Identify the mode, progression stage, available resources, dimensions, existing alternatives and reasons to return. For an existing feature, preserve settled behavior outside the change.

If a pack is supplied, use its index to find affected systems. Check relevant local recipes, tags, loot, quests, scripts, configs and overrides against the targeted builds. Distinguish installed content from what players can actually obtain. Cite decisive files and version-sensitive evidence. Flag unresolved load order or runtime behavior. Without pack evidence, use a stated vanilla baseline and keep optional integrations hypothetical.

### 2. Prepare the Minecraft decisions

Map the change onto familiar actions and feedback. Connect relevant blocks, items, creatures, structures, interfaces or world events to discovery, prerequisites, first use, mastery and recovery. Identify which mod or pack system owns each interaction. Consider existing worlds, multiplayer sharing and missing optional mods where they affect play.

Compare the proposed route with the closest existing alternative at the same progression stage. Account for acquisition effort, ongoing costs, output, risk and utility as appropriate. For production chains, compare equivalent units over time including byproducts, automation and parallel machines. Trace a shortcut through alternate recipes, trading, loot or other mods. Look for duplication loops, skipped gates and obsolete rewards. For non-economic features compare decisions, convenience and lost challenge. Mark tuning estimates and state which playtest observation would change them.

### 3. Host Design Game

Invoke Design Game once with the original request, supplied material, baseline, affected systems, balance comparisons, constraints, open questions and requested output path. Have it apply its full design process at the requested scope. Weave the Minecraft evidence into the player journey, mechanics, progression, content, balance and playable milestones. For a supplied plan or repair, reconcile only affected decisions. Keep a small change small.

Review the returned plan against the intended installation. Trace one normal path and one setback or bypass. Resolve contradictions in the same document. If a builder returns new evidence, revise the affected decisions with Design Game and preserve the rest.

## Output

Return Design Game's single self-contained Markdown document at the requested path, defaulting to design-game.md in the project workspace when free. Choose a descriptive unused filename if needed. Link it and summarize the central design decision and the most consequential uncertainty. When invoked by a builder, pass this same plan and its open decisions back to the caller.
