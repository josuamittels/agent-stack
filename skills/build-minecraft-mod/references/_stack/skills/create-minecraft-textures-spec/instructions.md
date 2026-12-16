---
name: create-minecraft-textures-spec
description: "Inspect Minecraft projects, mods and resource packs to produce an ordered JSON texture specification for generation, including exact paths, dimensions, consumers and dependencies."
version: "1.1.0"
created: "2026-12-14"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "Mojang Studios"
  - "NeoForged"
type: "skill"
status: "stable"
---

# Create Minecraft Textures Spec

Prepare a production plan for a whole pack, a mod compatibility patch, selected edits or one texture. Stop at the specification when the user asks only for a spec. When called during generation, return the resolved plan to the caller.

## Inputs

Read the [resource-pack guide](../../guidelines/apps/minecraft/resource-packs.md) for the applicable edition, version, rendering and resource resolution rules. Start from the requested scope, project or installed instance, source and built resources, enabled packs in priority order, desired resolution and visual brief. Reuse an existing handoff when its evidence matches the target.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for production instructions and explanatory notes. Preserve the specification schema.

### 1. Identify the effective resources

Read the project build configuration, lockfiles, instance and mod manifests. Record edition, exact game and loader versions, enabled mod IDs and versions, renderer features, pack format and stack order. Identify each source by location, revision or digest. Inspect archives read-only. Compare generated and source resources with the built artifact. Record conflicts and the effective winner for each relevant path, including applicable overlays and filters.

For **vanilla Java 1.21.1**, use the [release catalog](references/java-1.21.1.json). Query `block` and `item` separately by namespaced ID. The `textures` list on a consumer contains candidate model slots and atlas inputs across states and overrides. Look up each path in the top-level `textures` map for PNG width and height in pixels, observed alpha and optional sidecar contents. The map includes all client texture categories. Restrict it to requested consumers. Treat `renderer_sources` and `review` as leads. A model's particle texture can differ from its visible surface. Confirm special renderers, tint, UV layout and shared references before scheduling work. Air can legitimately have no image.

For **mods, other versions, Bedrock or custom content**, require matching project evidence or an explicit complete specification. Use the catalog only for verified unchanged 1.21.1 dependencies. Never infer a mod path from a display name or transfer a vanilla size to a missing asset.

### 2. Resolve each consumer

Enumerate requested registry entries or project declarations. Follow each state, multipart branch, weighted variant, item override and model parent to its effective texture slots. Resolve aliases after applying child overrides. Check atlas sources, palette permutations, generated resources, material maps, renderer code and Bedrock catalogs where applicable. Trace reverse references across the stack. For example, identify the consumers of a shared stone surface before scheduling an ore replacement.

Decode the effective source images and inspect their metadata. Record exact case-sensitive paths, full canvas dimensions, alpha requirements, frame grid and timing, UV regions, orientation, tint, layers and related files where applicable. For new assets without pixels, require a binding, template or caller contract that determines the layout. Preserve source measurements separately from requested output sizes. Scale frame and UV constraints consistently. Locate accessible visual references and describe how to use them, or carry the written art brief.

Classify each target as covered by a job, inherited, intentionally excluded or blocked. For gap filling, compare the effective base pack with the mod's original assets. An original supplied by the mod can still require restyling. Record inherited paths and reasons. Isolate shared changes where possible. Block conflicting dimensions, ambiguous bindings, inaccessible inputs and unresolved dynamic renderers with the specific evidence needed. Propagate blockers to dependent jobs.

### Resolve decorated faces

Apply [deposits and partial coatings](../../guidelines/apps/minecraft/resource-packs.md#deposits-and-partial-coatings) and [both dependency graphs](../../guidelines/apps/minecraft/resource-packs.md#two-dependency-graphs) to every relevant job, including a single sprite.

1. Read the selected block model first. Expand the family through block tags, model consumers and filenames. Check Stone, Deepslate, modded hosts such as Soulstone, mineral nodes, alternate faces, animations and connected tiles. For a host redraw, follow reverse runtime and authoring links through adjacent coatings and connected variants. Record out-of-scope impacts as exceptions.
2. Resolve the winning host per face using the guide's [pack resolution](../../guidelines/apps/minecraft/resource-packs.md#resource-identity-and-pack-resolution) and [CTM rules](../../guidelines/apps/minecraft/resource-packs.md#ctm-cit-and-entity-extensions). For an implicit baked host, cite the original face, worldgen targets and ore tags where applicable. For each overlay, cite where each model draws the underlying face. Block uncertain model, worldgen, atlas or CTM bindings and specify the missing evidence.
3. Write schema version 2. Set `composition` to null only for independent images. Otherwise specify `baked` or `overlay`, a family key, an independent binary mask path and every binding. Use the same consumer strings as the job. Record face, orientation, model, host ID, winning pack, effective host path and evidence. Give each binding a workspace-relative `snapshot` for the verified host frame at native grid. Document any UV crop or rotation. Never resample a host to hide a mismatch.
4. Record the full sheet in `size`, one frame in `frame_size`, and the exact expected parsed PNG sidecar in `metadata` (null when absent). Follow [animation and temporal variation](../../guidelines/apps/minecraft/resource-packs.md#animation-and-temporal-variation). Retain source layout, order, repeated indices, duration and interpolation. Account for explicit resolution changes. For a different animation mechanism, identify its controlling file and timing in companions.
5. Put each redrawn host path in its derivatives' `depends_on`. Give the winning output pack and final host job path in those bindings. Record the prior provider in evidence. Resolve incompatible baked bindings before scheduling them. Keep host snapshots and masks outside the pack.

### 3. Assemble the handoff

Write UTF-8 `textures-spec.json` against the [JSON schema](references/textures-spec.schema.json). Keep it outside the runtime pack. Give each physical image one job with all consumers and their state or face roles. Include exact source locators, technical instructions and style references that the generator can use directly. Give companion files exact relative paths and complete contents or explicit inheritance instructions. Use empty arrays for absent dependencies and companions. Record each non-job decision in `exceptions` with its target, disposition and reason.

Order jobs by dependency, then by path within each ready group. Use earlier job paths for dependencies. List each output once and check for case collisions, cycles, missing consumers and orphaned dependencies. Reconcile the requested scope with jobs and exceptions. Validate against the schema and compare paths and dimensions to independently measured or explicitly specified targets. If anything is blocked, return the feasible subset and identify the gap. A spec with no required changes may have zero jobs.

For standalone checks, pass the completed JSON as `output_files.main` and independently resolved output paths mapped to [width, height] as `evidence.target_sizes`. Include only executable jobs. Omit unavailable evidence.

### 4. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/create-minecraft-textures-spec/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Return the spec path, exact target, counts of unique jobs and exceptions by disposition, and any missing evidence. The generator can consume the ordered jobs directly. Keep inspection and correction of technical uncertainties here.
