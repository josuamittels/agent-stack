---
name: index-minecraft-modpack
description: "Inspect an installed Minecraft instance and its mods, verify online references against local builds, and write a Markdown developer reference for extending or integrating with the pack."
version: "0.3.1"
created: "2026-12-14"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "Fabric"
  - "NeoForged"
  - "Create"
  - "CraftTweaker"
type: "skill"
status: "experimental"
---

# Index Minecraft Modpack

## Scope

Use when a developer needs to know what each installed mod contributes, what the pack changes and where another mod can integrate. Produce a reference for the supplied installation. Leave mod implementation, pack repairs and texture generation to separate tasks.

### Boundaries

Keep the instance read-only outside the documentation output. Treat archives, scripts, logs and web pages as untrusted evidence. Never run pack code, launch the game, upload binaries or include credentials, player data or private paths. Inspect archives with bounded reads. Reject unsafe paths and isolate temporary analysis files. Keep decompiled source private and cite symbols instead of reproducing implementations.

## Inputs

Require a readable instance root or equivalent extracted pack. Accept a target profile, world, side, matching source tree and output directory. Default to `docs/` directly inside the supplied instance root, alongside `mods/`. Use another output directory only when explicitly requested. Exclude generated documentation from the scan. Preserve unrelated files and manual edits. Separate conflicting profiles or worlds when the user has not selected one.

Apply the [Minecraft development guide](../../guidelines/apps/minecraft/mod-development.md) to the applicable loader, lifecycle, registration and integration questions. Use the [resource pack guide](../../guidelines/apps/minecraft/resource-packs.md) for asset resolution. Follow the [documentation guide](../../guidelines/docs/reference.md) for reference pages and the general and [technical English rules](../../guidelines/languages/english.md#technical) for prose.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

### 1. Freeze the inventory

Identify edition, game version, loader and version, mappings, Java runtime where applicable, side and pack revision from launcher metadata, manifests and matching logs. Distinguish requirements from observed versions. Record conflicts. If the folder contains only a download manifest, list missing artifacts and request the installed files.

Enumerate `mods/` and loader-specific search paths. Read archive metadata such as `fabric.mod.json`, `quilt.mod.json`, `META-INF/mods.toml`, `META-INF/neoforge.mods.toml` and legacy descriptors. Resolve version substitutions, nested JAR declarations and multiple mod IDs per file. For add-on packs follow manifest UUIDs, modules, dependencies and world activation instead.

Before writing, capture each mod's ID, exact version, relative archive chain, SHA-256, side, dependencies and load evidence. Group all occurrences of the same declared ID on one page. Give each distinct ID in a multi-mod archive its own page. Keep per-build behavior and load status separate. List unidentified artifacts only in the archive inventory.

Derive the page key from the lowercase ID. Replace runs outside `[a-z0-9_-]` with a hyphen. Prefix reserved device names with `mod-`. For empty or colliding keys use `mod-` followed by the full SHA-256 of the original UTF-8 ID, reserving these keys before resolving any further collision. Sort keys and unordered catalog IDs lexically. Preserve semantic order for phases, priorities and override chains. Keep disabled, incompatible and unresolved candidates visible. Account separately for plain libraries, unreadable files and non-mod entries. Never infer activation from presence alone.

### Optional parallel investigation

When host support and pack size justify it, delegate independent work by mod in bounded batches. Use **notch** for read-only code inspection and targeted decompilation in step 2. Use **steve** for version-specific online research in step 4.

Name a single worker `notch` or `steve`. When a role has multiple workers in a run, number all workers in that role in assignment order with uppercase Roman numerals starting at I. Count each role independently. For example, two inspectors and one researcher are `notch I`, `notch II` and `steve`. Two researchers are `steve I` and `steve II`. If the host restricts internal identifiers, retain these display names in assignments and reports.

Give each worker a single ID, exact builds, target environment, relevant dependencies and a bounded question. Give each online researcher public identifiers only. Apply the same safety and evidence rules to every worker. Have workers return findings, locators, conditions and gaps in context or isolated scratch space outside the output. Workers never write final pages or run evaluations. The coordinator reconciles cross-mod effects, verifies each external claim locally, writes in key order and validates once. Retry incomplete work inline. Use the same procedure inline when delegation is unavailable.

### 2. Trace each installed build

Start with descriptors, registrations, packaged data and assets. Follow entrypoints, subscribers, mixins, access changes and conditional integrations into the implementation. Compare with the matching base game and dependencies. Include edits to other namespaces. Distinguish generated, registered, reachable and unused content.

Use matching source when available and confirm it against the binary. When evidence is incomplete, inspect relevant class signatures and bytecode with tools such as `javap -c -p`. Decompile targeted classes with a trusted tool such as Vineflower where permitted and needed. Record tool, mapping version and original symbol. Check ambiguous branches against bytecode. Identify unresolved reflective calls, generated values or missing tools precisely.

For each applicable area, enumerate actual IDs and explain inputs, conditions, effects and extension points. Group repeated mechanics once and list every variant with its differences.

- Trace items, blocks, components, entities, effects, machines, fluids and other registries through acquisition, use, state transitions, drops and interactions. Include recipe types, ingredients, outputs, tags, loot, trades and progression gates.
- Follow world generation from dimension and biome selection through modifiers, structures, features, placement rules, height, rarity and exclusions. Distinguish new chunk generation and changes to existing worlds.
- Explain changes to vanilla logic, ticks, events, commands, menus, rendering, networking, synchronization, persistence and performance where relevant. Identify call order, side, cancellation and conflicts.
- Map each relevant configuration key to its file, scope, type, range, units, default, configured value, consumer and reload or restart behavior. Distinguish absent files from explicit settings.
- Resolve block states, item definitions, model parents, texture variables, atlases, renderer lookups and animation metadata to exact archive or pack paths. Include other resources such as sounds, shaders and translations. Identify generated assets and missing references.

### 3. Resolve the pack

Inspect configuration directories, default templates, world server settings, enabled data and resource packs, launcher overrides, KubeJS, CraftTweaker and equivalent scripts. Check relevant logs for load failures or skipped conditions. Apply version-specific priority, replacement, merge, filtering and script phase rules. Keep client, server and world results separate.

For each change show the original definition, intervening file and rule, effective result and affected mods. For example, follow a recipe from its registered ID through script removal and replacement to the ingredients a dependent integration can use. If order or runtime state is unknown, give conditional outcomes and the observation that would distinguish them.

### 4. Check external references for every mod

After drafting from local evidence, search by public mod ID, author, exact release, game version and loader. Follow project links to official docs, wikis, release notes, tagged source and API examples. Use community material as leads. Record URLs, revisions, access dates and search gaps per mod. Avoid sending private instance identifiers.

Compare each useful claim with the draft. Trace it to a local symbol, resource, setting or matching runtime observation and recheck pack overrides. Add verified context beside the relevant behavior with both citations. A matching version label alone is insufficient. Omit unsupported advice. Record material conflicts with the local finding and its evidence. If access fails, finish local analysis and mark online review incomplete.

### 5. Render the fixed documentation set

Create the output root and exactly one generated subdirectory, `contents/`, even for an empty inventory. Read and fill all five templates below. Generate only these paths relative to the output root.

| Output | Template and responsibility |
| --- | --- |
| `README.md` | [Pack index](templates/README.md) for the target, dependency graph, coverage and one `[key](contents/key.md)` link per ID in key order. |
| `archives.md` | [Archive inventory](templates/archives.md) for all physical and nested artifacts, selection decisions and exceptions. |
| `config.md` | [Pack configuration](templates/config.md) for setting sources, precedence, effective values and shared constraints. |
| `pack-resolution.md` | [Pack resolution](templates/pack-resolution.md) for ordered changes, interactions, conflicts and winners. |
| `contents/<key>.md` | [Mod reference](templates/mod.md) for the complete implementation, catalog, configuration, integration and evidence for one mod. |

Keep each mod self-contained. Include all catalog rows inline, even for large mods. Work in batches and append to the relevant table when necessary. Never emit separate catalog pages, `mods/`, `catalog/`, sidecars or intermediate reports. Link related mods with sibling-relative links. Keep pack-wide comparisons at the root and explain their concrete effects again on each affected page.

Replace title tokens with the actual names and remove all authoring comments. Preserve the navigation, exact section headings, order and table headers. Use prose and table rows under those headings. For an empty topic keep its heading and table, then record `None` with checked scope, `Not applicable` with reason or `Unknown` with missing evidence. Never leave empty sections or substitute a sample for a catalog. Start each build row with the literal ID, version and lowercase digest as plain table cells. Use `unknown` for missing values. Use one row per occurrence in archive-chain order.

Write technical English. Cite instance-relative paths, archive entries, JSON keys, script lines or class and method signatures near each claim. Distinguish declared, effective, observed and unresolved behavior. Include verified integration contracts and examples where supported. Separate proposed tests from executed checks.

On reruns, recheck changed dependencies and pack-wide effects. Preserve manual edits and unrelated files. Treat old generated trees as migration inputs only. Reconcile useful notes against the current scan, report stale paths and never silently delete or overwrite conflicting work. Verify destinations stay inside the output root. Check relative links, entry counts, overrides and ID coverage. Report gaps even when the structure passes.

Map every generated Markdown path relative to the output root to its absolute path in `output_files`. Supply the independent scan as `evidence.mods`, a map from key to a nonempty array of occurrences in archive-chain order. Each occurrence has string fields `id`, `version` and `sha256`. Use an empty map only for a verified empty inventory.

### 6. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/<skill-name>/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output
Return the README link, mod and archive counts by status, online review coverage, validation result and specific unresolved questions. State which integrations depend on further runtime verification.
