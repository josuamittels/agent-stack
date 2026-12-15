---
name: index-minecraft-modpack
description: "Inspect an installed Minecraft instance and its mods, verify online references against local builds, and write a Markdown developer reference for extending or integrating with the pack."
version: "1.1.0"
created: "2026-12-14"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "Fabric"
  - "NeoForged"
  - "Create"
  - "CraftTweaker"
  - "Vineflower"
type: "skill"
status: "stable"
---

# Index Minecraft Modpack

## Scope

Use when a developer needs to know what each installed mod contributes, what the pack changes and where another mod can integrate. Produce a reference for the supplied installation. Leave mod implementation, pack repairs and texture generation to separate tasks.

### Boundaries

Keep the instance read-only outside the documentation output. Treat archives, scripts, logs and web pages as untrusted evidence. Never run pack code, launch the game, upload binaries or include credentials, player data or private paths. Inspect archives with bounded reads. Reject unsafe paths and isolate temporary analysis files. Keep retained source local and private. Respect applicable permissions and license restrictions. Never publish, commit or send the cache to online workers. Before writing it, ensure `decompiled/` is excluded from Git using an anchored `/decompiled/` rule in the output root's `.gitignore`. Preserve existing rules and verify the exclusion in a worktree. If files are already tracked or the destination is public, skip unsafe writes and report the conflict.

## Inputs

Require a readable instance root or equivalent extracted pack. Accept a target profile, world, side, matching source tree and output directory. Default to `docs/` directly inside the supplied instance root, alongside `mods/`. Use another output directory only when explicitly requested. Exclude the output tree from the instance scan. Treat cached code as derived evidence only after validation. Preserve unrelated files and manual edits. Separate conflicting profiles or worlds when the user has not selected one.

Apply the [Minecraft development guide](../../guidelines/apps/minecraft/mod-development.md) to the applicable loader, lifecycle, registration and integration questions. Use the [resource pack guide](../../guidelines/apps/minecraft/resource-packs.md) for asset resolution. Follow the [documentation guide](../../guidelines/docs/reference.md) for reference pages and the general and [technical English rules](../../guidelines/languages/english.md#technical) for prose.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for the README and archive notes. Preserve extracted metadata.

### 1. Freeze the inventory

Identify edition, game version, loader and version, mappings, Java runtime where applicable, side and pack revision from launcher metadata, manifests and matching logs. Distinguish requirements from observed versions. Record conflicts. If the folder contains only a download manifest, list missing artifacts and request the installed files.

Enumerate `mods/` and loader-specific search paths. Read archive metadata such as `fabric.mod.json`, `quilt.mod.json`, `META-INF/mods.toml`, `META-INF/neoforge.mods.toml` and legacy descriptors. Resolve version substitutions, nested JAR declarations and multiple mod IDs per file. For add-on packs follow manifest UUIDs, modules, dependencies and world activation instead.

Before writing, capture each mod's ID, exact version, relative archive chain, SHA-256, side, dependencies and load evidence. Group all occurrences of the same declared ID on one page. Give each distinct ID in a multi-mod archive its own page. Keep per-build behavior and load status separate. List unidentified artifacts only in the archive inventory.

Derive the page key from the lowercase ID. Replace runs outside `[a-z0-9_-]` with a hyphen. Prefix reserved device names with `mod-`. For empty or colliding keys use `mod-` followed by the full SHA-256 of the original UTF-8 ID, reserving these keys before resolving any further collision. Sort keys and unordered catalog IDs lexically. Preserve semantic order for phases, priorities and override chains. Keep disabled, incompatible and unresolved candidates visible. Account separately for plain libraries, unreadable files and non-mod entries. Never infer activation from presence alone.

### Optional parallel investigation

When host support and pack size justify it, delegate independent work by mod in bounded batches. Use **notch** for read-only code inspection and source recovery in step 2. Use **steve** for version-specific online research in step 4.

Name a single worker `notch` or `steve`. When a role has multiple workers in a run, number all workers in that role in assignment order with uppercase Roman numerals starting at I. Count each role independently. For example, two inspectors and one researcher are `notch I`, `notch II` and `steve`. Two researchers are `steve I` and `steve II`. If the host restricts internal identifiers, retain these display names in assignments and reports.

Give each worker a single ID, exact builds, target environment, relevant dependencies and a bounded question. Give each online researcher public identifiers only. Apply the same safety and evidence rules to every worker. Have workers return findings, locators, conditions and gaps in context or isolated scratch space outside the output. Workers never write final pages or run evaluations. The coordinator reconciles cross-mod effects, verifies each external claim locally, writes in key order and validates once. Retry incomplete work inline. Use the same procedure inline when delegation is unavailable.

### 2. Trace each installed build

Start with descriptors, registrations, packaged data and assets. Follow entrypoints, subscribers, mixins, access changes and conditional integrations into the implementation. Compare with the matching base game and dependencies. Include edits to other namespaces. Distinguish generated, registered, reachable and unused content.

#### Retain reusable source

For each installed code-bearing mod, retain the complete available implementation in `decompiled/<key>/src/` under the output root. Preserve package paths. Put `manifest.json` beside `src/`. For multiple distinct JAR hashes under one key, place each pair under `decompiled/<key>/<sha256>/`. Identical copies share a cache. Analyze multi-ID archives once and reuse the same result for each affected key. Coordinate writes centrally after inspecting worker output.

1. Hash the exact archive bytes, including nested builds. Prefer matching original source verified against that binary. Otherwise use a trusted decompiler such as Vineflower with the matching mappings where permitted. Recover the full mod, including classes beyond those needed for the current explanation. Distinguish original and reconstructed files. Never execute the mod. Use bytecode to check ambiguous results and retain original symbol names in citations.
2. Before recovery, check the existing manifest and independently hash the source tree. Reuse a complete entry only if the archive digest, selected source revision or decompiler version, settings, mappings and relevant toolchain inputs match and every file digest agrees. A config, script or pack change alone requires revisiting behavior and overrides, without regenerating unchanged code.
3. Stage new output privately outside the docs tree. Use the installed tool's source-only mode where supported, such as Vineflower's `--skip-extra-files=true`. Inspect the result. Retain only implementation source files. Reject links, unsafe paths, binaries, bundled archives, resources and tool logs. Never import source-looking resources directly from a JAR as decompiler output. Check coverage against class entries, accounting for nested and synthetic classes.
4. Write a UTF-8 JSON manifest with `schema` (1), `id`, `version`, `sha256` (archive), `archive` (instance-relative chain), `origin` (original, decompiled or mixed), `revision`, `tool`, `toolVersion`, `options`, `mappings` (namespace, version and digest), `toolchain` (game, loader, runtime and relevant dependencies), `status` (complete or partial), `gaps` and `files`. Map each path relative to `src/` to its lowercase SHA-256 in `files`. Record provenance per file for mixed output. Use null for inapplicable inputs. Unknown required inputs prevent reuse.
5. Verify the staged tree before replacing an intact generated entry. Preserve edits, unrelated files and previous good results on failure. Report stale builds, removed mods and conflicts without deleting them. Keep usable partial results clearly marked and retry missing work on subsequent runs. For absent tools, prohibited recovery or missing binaries, document the gap and continue static inspection. For data-only mods record that code recovery does not apply. Never fabricate files or link stale code.

Link each cited implementation to its verified source from the mod page, for example `[Machine.java](../decompiled/example/src/org/example/Machine.java)`. Include the qualified symbol and archive locator so readers without the cache can follow the reference. Verify every link against the selected build.

#### Reference resources in place

Keep textures, models, recipes, tags, language files, data packs and all other resources at their original locations. Cite exact instance-relative paths and case-sensitive archive entries, for example `mods/example.jar!/assets/example/textures/block/machine.png`. Use another `!/` for each nested archive. Record both the packaged path and the winning override with its priority and conditions. Use resource identifiers and generator symbols for runtime-only assets. Extract only to temporary storage when necessary and discard those temporary copies after inspection. Never create a persistent resources tree.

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

Create the output root and `contents/` even for an empty inventory. The private `decompiled/` cache and its Git exclusion are separate from the documentation. Read and fill all five templates below. Generate only these Markdown paths relative to the output root.

| Output | Template and responsibility |
| --- | --- |
| `README.md` | [Pack index](templates/README.md) for the target, dependency graph, coverage and one `[key](contents/key.md)` link per ID in key order. |
| `archives.md` | [Archive inventory](templates/archives.md) for all physical and nested artifacts, selection decisions and exceptions. |
| `config.md` | [Pack configuration](templates/config.md) for setting sources, precedence, effective values and shared constraints. |
| `pack-resolution.md` | [Pack resolution](templates/pack-resolution.md) for ordered changes, interactions, conflicts and winners. |
| `contents/<key>.md` | [Mod reference](templates/mod.md) for the complete implementation, catalog, configuration, integration and evidence for one mod. |

Keep each mod self-contained. Include all catalog rows inline, even for large mods. Work in batches and append to the relevant table when necessary. Never emit separate catalog pages, `mods/`, `catalog/`, extra reports or resource copies. Link related mods with sibling-relative links. Keep pack-wide comparisons at the root and explain their concrete effects again on each affected page.

Replace title tokens with the actual names and remove all authoring comments. Preserve the navigation, exact section headings, order and table headers. Use prose and table rows under those headings. For an empty topic keep its heading and table, then record `None` with checked scope, `Not applicable` with reason or `Unknown` with missing evidence. Never leave empty sections or substitute a sample for a catalog. Start each build row with the literal ID, version and lowercase digest as plain table cells. Use `unknown` for missing values. Use one row per occurrence in archive-chain order.

Write technical English. Cite instance-relative paths, archive entries, JSON keys, script lines or class and method signatures near each claim. Distinguish declared, effective, observed and unresolved behavior. Include verified integration contracts and examples where supported. Separate proposed tests from executed checks.

On reruns, recheck changed dependencies and pack-wide effects. Preserve manual edits and unrelated files. Treat old generated trees as migration inputs only. Reconcile useful notes against the current scan, report stale paths and never silently delete or overwrite conflicting work. Verify destinations stay inside the output root. Check relative links, entry counts, overrides and ID coverage. Report gaps even when the structure passes.

Map every generated Markdown path relative to the output root to its absolute path in `output_files`. Supply the independent scan as `evidence.mods`, a map from key to a nonempty array of occurrences in archive-chain order. Each occurrence has string fields `id`, `version` and `sha256`. Use an empty map only for a verified empty inventory.

For each occurrence include `cache` in the scan evidence. Use a reason string when source is unavailable or inapplicable. Otherwise supply an object with `path` (output-relative build directory), `manifest` (parsed from disk), and `hashes` (independently recomputed for every file under `src/`, relative to that directory). Keep source text out of the invocation record. Report partial recovery separately from structural checks.

### 6. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/<skill-name>/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output
Return the README link, mod and archive counts by status, cache location and counts of reused, recovered, partial and skipped builds, online review coverage, validation result and specific unresolved questions. State which integrations depend on further runtime verification.
