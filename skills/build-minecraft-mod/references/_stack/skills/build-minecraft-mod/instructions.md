---
name: build-minecraft-mod
description: "Build, extend, port or repair a Minecraft Java Edition mod. Coordinate Build Game and Minecraft texture generation, then verify the packaged JAR on the requested Minecraft version, loader and sides."
version: "0.2.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "The Fabric Documentation Team"
  - "NeoForged"
type: "skill"
status: "experimental"
---

# Build Minecraft Mod

Use [Build Game](../build-game/instructions.md) to deliver a playable mod for the target installation. Own the Minecraft constraints, texture handoff and packaged verification.

## Scope

Use for Java Edition mod implementation. For artwork alone use [Generate Minecraft Textures](../generate-minecraft-textures/instructions.md). Distinguish Bedrock add-ons, server plugins, standalone packs and modpack assembly before choosing a toolchain.

### Boundaries

Preserve existing worlds and profiles. Use disposable test instances and world copies. Keep publishing and changes to a live installation outside the build unless explicitly authorized.

## Inputs

Accept a concept, design, existing mod, source tree, pack manifest, target environment, dependencies, texture spec, style guides and reference assets. Carry all supplied context into the relevant handoffs. Resolve missing settings from project files and installed target metadata. Ask about conflicting targets or an unknown loader or game version before choosing incompatible APIs.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for build, installation and verification notes.

### 1. Pin the target

Read the [Minecraft mod development guide](../../guidelines/apps/minecraft/mod-development.md) before setup. Follow its support contract, loader, architecture, feature, porting and verification sections as applicable. Inspect the wrapper, build scripts, version catalogs, loader metadata and pack constraints. For each requested combination record exact Minecraft and loader versions, loader family, mappings, JDK, build plugins, required dependencies, mod ID, mod version and installation sides. Resolve ranges to concrete test installations and keep declared support separate. Check version-specific loader documentation when uncertain.

### 2. Obtain the Minecraft design and call Build Game once

Invoke [Design Minecraft Mod](../design-minecraft-mod/instructions.md) with the original request, pinned targets, supplied design, pack index and overrides, existing progression, art direction and relevant project evidence. For a repair or port, preserve settled play decisions and reconcile only the affected scope. Receive its single Markdown plan and open decisions before implementation.

Invoke Build Game with that completed design handoff, Design Minecraft Mod as its design owner, the original context, pinned targets, applicable guide sections, existing project conventions and steps 3–4 as acceptance criteria. Minecraft supplies the game runtime. Use the project's compatible loader toolchain and [Java guide](../../guidelines/coding/java.md). Use the supplied plan directly in Build Game. Return new gameplay questions to Design Minecraft Mod with the conflicting evidence. Resume implementation with the revised plan. Never start a second Design Game pass through Build Game. Schedule the texture handoff after resource identities are known and before packaging. Include packaged checks in its runtime review.

Trace each feature from registration through data, resources and player interaction. Check lifecycle, client-only classes, server authority, synchronization, persistence and optional integrations where relevant. Keep loader-specific bindings separate when targeting multiple loaders.

### 3. Generate and integrate content textures

Inventory every added or changed content ID and its visual states. For added content invoke Generate Minecraft Textures with the inventory and all texture needs, including companion files. Distinguish intentional reuse and nonvisual entries so no unnecessary artwork is invented. Skip generation for code-only changes with no content or texture work.

Pass the supplied style guides, examples, base pack, texture spec, existing pixel references, edition, version, namespace, model UVs, dimensions, animation and transparency requirements, state variants and destination source paths. Preserve explicit art direction. Let the generator obtain or repair its own spec. Read the [resource guide](../../guidelines/apps/minecraft/resource-packs.md) and integrate returned files into the mod's packaged resources. Check each model, state and renderer binding, case-sensitive paths and native-scale style against the supplied references. Return missing or inconsistent assets for correction.

### 4. Prove the distributable works

Run the project's wrapper, applicable data generation, tests and production build. Identify the installable artifact from the actual task output. Inspect its archive, expanded loader descriptor, IDs, dependency ranges, entry points, classes, data and assets. Reject stale, development or sources artifacts. Check that declared ranges admit the intended installation using the target loader's version semantics.

For each target install the exact JAR with declared dependencies into a clean matching profile. Compare its SHA-256 with the built artifact. Capture the loader log confirming the game, loader, versions and loaded mod. Exercise the requested behavior in a disposable world. Test client rendering, inventory and placed states, resource reload, reconnect and save/reload as applicable. Start a dedicated server for server-supported targets and connect a compatible client when relevant. For client-only mods check compatibility with a server lacking the mod where promised. Inspect logs for missing resources, registry errors and side violations.

Fix failures and repeat affected checks on the rebuilt JAR. A development launch alone leaves packaged behavior unverified. Report blocked launches, missing assets and untested combinations individually. Require successful feature checks as well as a matching launch before claiming a working mod.

Record one row per required installation side with the mod installed. Set constraints.targets.value to a map keyed by unique test ID, each containing exact nonempty strings minecraft, loader, loader_version, mod_id, mod_version and side. Use request provenance for supplied targets or skill_default for project-derived targets. In evidence.runs use the same keys with those six fields independently observed from launch logs and loaded metadata, plus built_sha256 and installed_sha256 from the two files. Normalize loader names consistently. Leave unknown observations absent. Include complete UTF-8 verification notes and link retained logs. The check compares supplied observations and hashes. Gameplay and style still require runtime inspection.

### 5. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/build-minecraft-mod/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Link the changed project and each installable JAR. Give build and installation instructions, dependencies, target versions and sides, content and texture coverage, test and review evidence, objective result and remaining gaps. Identify exactly which combinations worked.
