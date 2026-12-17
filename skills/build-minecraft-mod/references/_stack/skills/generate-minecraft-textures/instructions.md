---
name: generate-minecraft-textures
description: "Create a Minecraft resource pack from an art brief, extend or modify an existing pack in its own style, or generate a single game-ready texture for a user or calling skill."
version: "1.2.0"
created: "2026-12-14"
updated: "2026-12-17"
author:
  - "Josua Mittelstaedt"
references:
  - "Mojang Studios"
  - "Microsoft"
type: "skill"
status: "stable"
---

# Generate Minecraft Textures

Produce the texture files and integration resources needed for a new pack, a scoped change to an existing pack, or a single asset. Read the [Minecraft resource-pack guide](../../guidelines/apps/minecraft/resource-packs.md) before choosing paths, art constraints or pack structure. Consult its sections for the edition, asset family and renderer involved throughout production.

## Inputs

Accept the request, any supplied texture spec, project files, visual examples and caller instructions. Carry forward known versions, scope, resolution, destination and art direction. For a loose texture, include the caller's canvas, resource identity and intended use.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for load order instructions and coverage reports.

### 1. Load the production plan

If no spec is supplied, automatically invoke [Create Minecraft Textures Spec](../create-minecraft-textures-spec/instructions.md) before generating any textures. Pass the original request and all available inputs. This applies to every edition and version, including vanilla Java 1.21.1, and to single textures requested by another skill. For a detailed single-texture brief, have the spec skill produce a one-job plan.

Reuse a supplied [texture specification](../create-minecraft-textures-spec/references/textures-spec.schema.json) if it matches the request and validates against the schema. If it is stale, incomplete or invalid, send it to the same skill for correction with the relevant inputs. Resume generation automatically using the returned `textures-spec.json`. Draw only resolved jobs. If the spec skill cannot resolve a target, report the missing evidence and leave that target blocked.

Send older plans through the spec skill to add version 2 composition records. Return any decorated face with a missing host, consumer binding or mask plan for correction. Preserve unrelated jobs during migration.

**New pack.** Translate the concept and examples into palette, contrast, light direction, shapes and material detail. Establish representative assets early in the supplied order and use them as visual references for related jobs.

**Extension or modification.** Compare actual pixels from the specified base-pack references at native scale. Identify material-specific differences in color ramps, outlines, detail density and highlights. Apply those traits while preserving the mod's recognizable forms and state differences.

**Single texture.** Use the supplied purpose, style and layout. Return only the requested image and required companions.

### Direct the artwork

For collections, significant extensions or iterative designs, follow [production and review](references/production.md). Record the visual rules, accepted examples, exclusions and individual design intent before scaling. For an original direction use [Design](../design/instructions.md) to explore distinct compositions. If the results converge on generic recolors, use [Mind Wandering](../mind-wandering/instructions.md) to explore tools, materials and mechanisms, then test the ideas on the actual grid. Preserve the accepted design for a technical fix. Keep a simple one-off's decisions inline.

### Compose interfaces and shared GUI components

For GUI jobs only, follow [GUI composition](references/gui.md) before drawing. Resolve each consumer's geometry and required states with the spec workflow. Freeze a separate review contract, assemble canonical components first and protect functional regions. Block only unresolved bindings. Rebuild and recheck all affected derivatives when their inputs change.

### 2. Make the textures

For pixel art jobs, read [Pixel Art](../../guidelines/aesthetics/pixel-art.md) before drawing. Match cluster size, contrast and material cues to the approved set. Use the relevant tile, item or animation checks during preview. Preserve the specification and resource-pack rules for masks, hosts and layout.

Process jobs in order, respecting dependencies, output paths, formats, dimensions, alpha, layout and companion instructions. Use the job's style references and the shared art direction. Skip inherited and excluded targets. Report blocked targets and send contradictions back for spec correction before drawing affected assets.

Use an available raster editor, image-generation tool or pixel drawing workflow appropriate to the brief. For a painted pack, preserve brush scale and edge treatment across adjacent surfaces. Export each finished texture at the contracted dimensions with the required transparency, tint masks, UV islands or animation frames. Inspect the exported image at native scale beside its reference. Tile repeating surfaces in both axes, preview mapped faces on their geometry, and compare state variants or animation loops as applicable. Correct seams, halos, orientation errors and lost silhouettes before continuing.

### Compose deposits and coatings

Use the guide's [decorated-face rules](../../guidelines/apps/minecraft/resource-packs.md#deposits-and-partial-coatings) for ores, nodes, nylium sides, vegetation and any partial covering. Finish and review changed hosts first. Once a base is accepted, refresh its snapshots and rebuild all affected baked derivatives from that final export. Recheck related overlays. If the host changes again, invalidate the previous checks and previews.

Draw compatible foregrounds once per family on transparency at the target grid. Adapt the face layout to each binding. Save the independent mask as a black-and-white PNG matching the physical sheet, white for allowed artwork and black for exposed host. Keep shadows and highlights inside it. For baked faces, copy the exact host at matching coordinates in every frame and composite only the masked layer. For runtime overlays, export the deposit alone. Preserve the exposed perimeter even during crystal pulses.

### 3. Integrate and verify

For existing ZIPs, use the [archive procedure](references/production.md#preserve-archive-entries) before any replacement. For a new pack, build the target edition's folder or archive with its version-appropriate metadata at the root. For an add-on, deliver a higher-priority overlay containing the new or changed files and required declarations. Leave inherited resources in their source packs. For a requested direct edit, apply the scoped changes to the supplied working pack and preserve unrelated files. Follow the guide's distribution guidance before including third-party assets. For a loose asset, use the caller's destination and return its integration details directly.

Reopen the delivered files or archive. Decode the images, measure their actual dimensions and check exact path case. Parse changed metadata and verify each changed reference resolves in the declared stack. Where a matching client is available, activate the pack in order, reload, inspect affected objects or states, and check the resource log. Report the client version and observed results, or the specific runtime check still open.

For GUI jobs, run the [GUI checker](scripts/check_gui.py) as described in the GUI guide on the reopened delivery. Correct failures and repeat the applicable state previews. Supply independent planned binding IDs mapped to sorted required state names as `evidence.gui_targets` and the checker JSON as `evidence.gui_results`. Use two empty maps only for a scope without GUIs. Omit unavailable evidence and report the gap. Return these results on helper calls too.

Review every distinct composition against its source and closest accepted peer at native and representative display scales. Rework the weakest pieces before delivery. For substantial collections build the [offline gallery](scripts/build_gallery.py) following the production guide. Record actual review coverage by composition and state separately from file counts.

For decorated jobs, run [the surface checker](scripts/check_surfaces.py) with Python 3.10+ and Pillow, passing the spec file, reopened delivery root and separate review directory in that order. Extract archives to a clean root first. Place the independent masks and exact host snapshots at their planned review paths. Recheck their provenance against the effective pack or final host export. The checker compares decoded pixels and PNG metadata and writes native-grid previews. Correct failures and rerun. Missing evidence leaves the affected job unverified.

Inspect each binding's previews at native scale and on the mapped model with its actual tint, UV orientation and [connected variants](../../guidelines/apps/minecraft/resource-packs.md#ctm-cit-and-entity-extensions). Review all faces and hosts with plain neighbors on four sides and in a repeated 3×3 grid. Include the quietest and brightest frames and the loop transition. Confirm each overlay's host in the effective model. Compare any external animation controller against the source. Record reviewed bindings, frames and unresolved exceptions with the missing evidence. Return this evidence even on helper calls.

For standalone validation, record planned texture paths and full pixel dimensions as a map in `constraints.texture_sizes.value`. Use the source `request` for caller-specified sizes or `skill_default` when matching the resolved asset layout. Supply `evidence.exported_sizes` as a map from case-sensitive relative paths to decoded [width, height] pairs measured from the delivery. Inventory only the scoped textures. If measurement could not finish, omit the evidence field and report the gap. A completed scan can show that a planned texture is missing.

Supply `evidence.surface_targets` keyed by decorated job path with planned `frames` (physical sheet cells) and `bindings` (binding count). Supply the checker's JSON as `evidence.surface_results`. Use two empty maps for an entirely independent set. Omit unavailable measurements. A numerical pass covers the PNG tests only. Report open model, visual or runtime checks separately.

### 4. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/generate-minecraft-textures/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Return the installable pack, edited pack, overlay or individual texture. Include the paths or resource IDs, intended use, applicable versions and load order, scope covered, and remaining gaps. For a helper call, return the actual image, dimensions, required companion files and verification evidence to the owning skill. Keep working previews outside the runtime pack. Report technical export, archive integrity, layout and shared pixels, visual and artistic review, explicit user approvals and actual client testing separately. Identify unreviewed states and affected assets. A simulation cannot establish runtime compatibility.
