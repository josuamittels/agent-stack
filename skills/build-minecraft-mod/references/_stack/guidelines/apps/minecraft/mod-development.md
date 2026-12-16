---
name: "minecraft-mod-development"
description: "Use when planning, implementing, integrating, testing, porting, or publishing Minecraft Java Edition mods. Establishes shared architecture and version-aware conventions for Fabric, NeoForge, Forge, and related toolchains."
version: "0.2.1"
created: "2026-12-11"
updated: "2026-12-11"
author:
  - "Josua Mittelstaedt"
references:
  - "Mojang Studios"
  - "FabricMC"
  - "NeoForged"
  - "MinecraftForge"
  - "CurseForge"
  - "QuiltMC"
  - "Architectury"
  - "SpongePowered"
type: "reference"
status: "experimental"
---

# Minecraft Mod Development

Use this reference to design a mod's architecture, select its supported environments, connect features to Minecraft's systems, and deliver tested artifacts. It supplies the common foundation for loader-specific development skills. Exact classes, signatures, dependencies, and build plugins come from the selected game version's documentation and source.

The reference was researched on 2026-12-11. Version milestones below are dated examples, not a declaration of the latest supported release. Recheck upstream support when starting a project or changing its compatibility claims.

## Contents

- [Choose the extension model](#choose-the-extension-model)
- [Define the support contract](#define-the-support-contract)
- [Choose a loader and toolchain](#choose-a-loader-and-toolchain)
- [Understand the game architecture](#understand-the-game-architecture)
- [Create and structure the project](#create-and-structure-the-project)
- [Register content and respect lifecycle](#register-content-and-respect-lifecycle)
- [Connect resources and data](#connect-resources-and-data)
- [Choose state ownership and persistence](#choose-state-ownership-and-persistence)
- [Connect clients and servers](#connect-clients-and-servers)
- [Build complete features](#build-complete-features)
- [Integrate with other mods](#integrate-with-other-mods)
- [Share code across loaders](#share-code-across-loaders)
- [Verify behavior and diagnose failures](#verify-behavior-and-diagnose-failures)
- [Port between Minecraft versions](#port-between-minecraft-versions)
- [Version and publish releases](#version-and-publish-releases)
- [Find authoritative implementation details](#find-authoritative-implementation-details)
- [Hand off to a development skill](#hand-off-to-a-development-skill)

## Choose the extension model

Establish the edition and deployment environment before selecting tools. Java Edition and Bedrock Edition have different engines and extension systems. A Java mod JAR does not become a Bedrock add-on by changing its metadata.

| Need | Extension model | Main boundary |
| --- | --- | --- |
| Add Java gameplay code, content types, rendering, or engine hooks | Java Edition loader mod | Requires a compatible loader and, for many features, matching client and server installations. |
| Change supported Java recipes, loot, functions, advancements, or data-driven world generation | Data pack | Uses the target game's existing data systems; cannot supply arbitrary Java classes. |
| Change Java textures, models, translations, or sounds | Resource pack | Controls presentation; does not establish authoritative gameplay rules. |
| Add server administration or gameplay through Paper/Bukkit APIs | Server plugin | Runs against that server platform; does not by itself install new client code. |
| Extend Bedrock behavior, resources, or supported scripting | Bedrock add-on | Uses Bedrock manifests, packs, and APIs; requires separate implementation guidance. |
| Distribute a configured set of mods | Modpack | Selects compatible existing artifacts and configuration; is not a loader or a new mod API. |

Default to the least invasive model that meets the feature. A configurable loot change may need only a data pack. A machine with custom simulation and UI usually needs a mod, with bundled data and assets.

This reference focuses on Java Edition mods. It does not define Bedrock scripting, server-plugin APIs, shader development, or hybrid server support. Treat hybrid plugin/mod servers and cross-loader bridges as additional compatibility targets requiring explicit testing. Vanilla Realms does not provide an arbitrary Java loader-mod server deployment path.

## Define the support contract

Treat compatibility as a tuple, not a single Minecraft version. Record the following in the project README or technical specification before implementing loader APIs:

| Field | Record |
| --- | --- |
| Product and identity | Feature scope, stable mod ID, Java package, artifact name, source repository, license. |
| Game | Edition, exact release or snapshot ID, and each separately tested additional release. |
| Loader | Loader family, build/version, minimum accepted runtime, and relevant API library versions. |
| Toolchain | JDK running Gradle, compilation target, game runtime Java, Gradle wrapper, build plugin. |
| Names | Mappings and revision where required; unobfuscated toolchain where applicable. |
| Environment | Client-only, server-only, or both; whether an unmodded peer can connect. |
| Dependencies | Required, optional, bundled, development-only, and incompatible mods, with tested ranges. |
| Compatibility | Save schema, network protocol, external API, resource/data formats, upgrade and removal policy. |
| Verification | Build commands, client/server runs, automated tests, integration matrix, published-artifact checks. |

An illustrative target might be Java Edition 1.21.1 on Fabric with Java 21 and a pinned Loader, Fabric API, Loom, and mapping revision. This defines one target; it does not establish compatibility with every 1.21 release. Fill in actual dependency coordinates from the target template before building.

Default to one game release and one loader for the first working feature. Add targets when the intended players, modpack, or required dependency justifies their maintenance cost. For an existing modpack, inspect its exact game and loader versions before choosing a development baseline.

### Keep game versions separate from mod versions

Minecraft release numbers do not promise Java API or binary compatibility. A patch-looking game update can change packet formats, resource schemas, registration, or rendering. Starting in 2026, release identifiers also use year-based numbering such as `26.1`; do not assume every valid version begins with `1.`.

Keep these milestones in mind when reading older examples:

| Boundary | Consequence for development |
| --- | --- |
| 1.20.5 | Java 21 requirement and item-stack data components make older arbitrary item-NBT examples unsuitable without adaptation. |
| 1.21 | Several data-pack paths change from plural to singular, including `recipes` to `recipe` and `loot_tables` to `loot_table`. |
| 1.21.4 | Item model definitions introduce `assets/<namespace>/items/`; copying only an older `models/item` arrangement can leave an item unresolved. |
| NeoForge 21.9 line | The transfer API redesign changes item, fluid, and energy handler contracts. Inspect the migration guide before copying older `IItemHandler` or `IEnergyStorage` implementations. |
| 26.1 | Unobfuscated Java game artifacts and Java 25 change tooling assumptions. Fabric moves away from its old remapping setup and maintained Yarn mappings for this line. |
| Fabric on 26.4 | Some Fabric registration helpers are removed in favor of vanilla APIs. Read that release's porting notes even when the previous game's code still looks familiar. |

These are migration triggers, not a complete compatibility table. Check every intervening release and hotfix that affects the feature. Do not copy one loader's build-plugin transition into another loader's project.

## Choose a loader and toolchain

A loader discovers and initializes mods. A mod API supplies reusable extension points. A build plugin prepares game dependencies, development runs, and distributable artifacts. These are separate components with separate versions.

| Platform | Main components | Choose when | Compatibility rule |
| --- | --- | --- | --- |
| Fabric | Fabric Loader, usually Fabric API, Fabric Loom | Required mods or APIs target Fabric, or a small platform layer fits the feature. | Fabric API is a separate dependency. A Fabric build is not a Forge or NeoForge build. |
| NeoForge | NeoForge APIs and loader, target-supported ModDevGradle or NeoGradle setup | The target pack or integrations use NeoForge and its extension systems. | Treat it as its own target. Shared history with Forge does not guarantee shared artifacts or APIs. |
| Forge | Forge APIs and loader, ForgeGradle, target MDK | The required game line or dependency ecosystem uses Forge. | Start from the Forge MDK for that release, not a NeoForge template with renamed packages. |
| Quilt | Quilt Loader, Quilt metadata/tooling and available API compatibility layers | The project explicitly requires Quilt or must support an established Quilt environment. | Check the actual release and API availability. Fabric compatibility is conditional and is not reciprocal Quilt-mod support on Fabric. |

Do not rank loaders by a universal performance claim. Measure the actual mod set and workload. For a required library, inspect its Files page and source releases for the desired game/loader combination before committing to that platform.

Quilt's loader, QSL, and Fabric API compatibility work have distinct availability histories. Do not choose dependencies from an old tutorial without checking their current releases. The same principle applies to legacy Forge lines, specialized loaders, and compatibility bridges.

### Understand names and mappings

Mappings associate names used by developers with names in game binaries. Older toolchains can involve Mojang mappings, Yarn names, intermediary names, and additional parameter documentation. A class called `Level` in one naming scheme may appear as `World` in another. Matching a name does not prove a matching signature or lifecycle.

Record the naming scheme when copying an example or reading a crash. Translate the complete type and method descriptor using the target tooling, then check its behavior in source. Mapping migration can rename source symbols; it cannot repair changed semantics.

For obfuscated targets, let the selected build tool perform the required remapping or reobfuscation. For unobfuscated targets, follow the newer target template rather than adding an old remap task. In particular, do not request absent 26.1 obfuscation maps or assume an older Fabric `remapJar` workflow applies to all later releases.

Readable game binaries do not make Minecraft open source or remove its distribution terms.

## Understand the game architecture

Minecraft's authoritative simulation runs on the logical server. The logical client receives state, collects input, and renders presentation. Singleplayer includes an integrated logical server inside the client process; it still has side and synchronization boundaries.

| Concept | Responsibility | Mod development implication |
| --- | --- | --- |
| Physical client | Application with rendering and client classes | Can host both logical sides in singleplayer. |
| Dedicated server | Server application without client rendering classes | Common startup must succeed without client classes installed. |
| Game server | Coordinates worlds, players, commands, and lifecycle | Bind server-scoped data and cleanup to its lifetime. |
| Level/world and dimension | Simulation and storage for a world space | Resolve objects in the correct dimension; do not assume the Overworld. |
| Chunk and section | Spatial partitions for storage, loading, and simulation | A position can be unloaded. Lookups and world generation can trigger expensive work. |
| Tick | Simulation step, normally targeting 20 server ticks per second | A 50 ms tick budget covers the whole server; avoid per-object unbounded scans. |
| Registry | Associates an identifier with a content type | Registered types differ from individual placed or carried instances. |
| Resource/data manager | Loads client assets and server data | Reloadable definitions have a different lifetime from startup registrations. |
| Network connection | Transfers permitted state and actions | Persisted fields do not automatically become synchronized fields. |

### Distinguish types, instances, and definitions

An `Item` describes a registered item type. An `ItemStack` represents a count and per-stack state. A `Block` describes a block type. A block state represents a finite combination of properties, such as facing and lit status. A block entity carries additional per-position state, such as an inventory. An entity is a runtime object such as a mob or projectile; it has an entity type, identity, lifetime, and tracking behavior.

Keep per-instance state out of shared registered item or block objects. Do not store a player's charge count in an `Item` field: every stack can share that item instance. Do not turn a large inventory or arbitrary progress counter into block-state properties: property combinations multiply the state space.

Use a registered code type when behavior needs Java. Use reloadable definitions for content the game can already express as data. A custom recipe typically needs a registered serializer/type and data files for its actual recipe definitions. World generation similarly combines code-level types, registry references, and data definitions.

### Observe ownership and lifetime

Read or mutate world state on the owning game thread unless the specific API provides another supported model. Background work can process immutable snapshots or perform bounded I/O, then schedule validated results onto the appropriate game thread. Do not retain live world objects across shutdown, disconnection, or reload.

Avoid global mutable maps keyed only by entity IDs or coordinates. IDs can be reused; coordinates need a dimension; server sessions and worlds have separate lifetimes. Prefer the game's or loader's lifecycle-aware storage and clear temporary caches when their owner ends.

Apply the Java guide's [concurrency and performance](../../coding/java.md#concurrency-and-performance) rules to asynchronous work and shared state. Virtual threads or a newer executor do not permit off-thread world mutation; Minecraft's ownership and lifecycle rules still apply.

## Create and structure the project

Know enough Java to work with interfaces, generics, records where available, lambdas, exceptions, collections, and concurrency boundaries. Apply the [Java guidelines](../../coding/java.md) when writing Java production code, tests, datagen providers, and integration adapters. Learn Gradle's project, dependency, source-set, and task model. Kotlin is an option when the target ecosystem supplies its language adapter and runtime; it adds a dependency and does not remove Java interoperation requirements.

### Apply language and format guidelines by file

Apply the Java guidelines to Java mod code. The other entries below cover the build scripts, metadata, data, and optional Kotlin implementation or bundled functions used directly by the mod. They identify missing domain guidance without adding unrelated tooling languages.

| Language or format | When needed | Existing guidance or gap |
| --- | --- | --- |
| Java | Default mod implementation, datagen, tests, and Java API adapters | Apply the [Java guidelines](../../coding/java.md), then the target Minecraft and loader contracts. |
| JSON | Commonly used for recipes, models, tags, translations, and Fabric/Quilt metadata | A dedicated JSON guideline is currently missing. Follow the exact target schema, existing file style, datagen conventions, and loader/game validation. |
| Groovy or Kotlin DSL | Gradle build/settings files: `.gradle` or `.gradle.kts` | Dedicated Groovy, Kotlin, and Gradle guidelines are currently missing. Keep the template's DSL and use the [Gradle documentation](https://docs.gradle.org/current/userguide/gradle_basics.html) for the wrapper's version, plus the matching plugin documentation. Kotlin DSL does not require the mod itself to use Kotlin. |
| TOML | Forge/NeoForge mod metadata and configuration that uses TOML | A dedicated TOML guideline is currently missing. Follow the selected loader's metadata schema and the configuration library's contract. |
| Java properties | `gradle.properties` and other `.properties` files used by the build | A dedicated properties-format guideline is currently missing. Preserve the template's keys, value syntax, encoding expectations, and expansion behavior. |
| Kotlin | Optional JVM implementation language where the target supports its adapter/runtime | A dedicated Kotlin guideline is currently missing. Use Kotlin's own conventions and [Java interoperation documentation](https://kotlinlang.org/docs/java-interop.html); Java style rules are not a Kotlin substitute. |
| Minecraft commands and `.mcfunction` | Bundled data-pack functions, command-driven content, or relevant test fixtures | A dedicated command/function guideline is currently missing. Verify syntax, execution context, permissions, and behavior against the exact Java game release. |

The gap inventory reflects the stack on 2026-12-11. Recheck available coding references when a consuming skill runs. Create a missing guide through the guideline-authoring workflow when repeated use warrants a reusable standard; until then, record the project convention and authoritative target documentation. Do not link a nonexistent local guide or silently treat another language's syntax rules as applicable.

Use the Java guide for naming, formatting, types, nullability, ownership, errors, concurrency, and ordinary tests. Let Minecraft/loader requirements govern registration, framework-created objects, callbacks, source sets, and game-thread access. Its Java 17 examples are illustrative, not the mod's JDK requirement. Preserve required loader signatures and lifecycle semantics when applying general design defaults.

### Establish a working baseline

1. Generate a project from the chosen loader's official generator or version-matched MDK. Record the template revision. Use a matching branch when the example repository's default has advanced.
2. Set the mod ID, Java package, Maven group, display name, license, and artifact name. Remove example entrypoints, assets, and mixins that are not needed.
3. Configure the Gradle JVM, Java toolchain, and run JVM deliberately. The Java bundled with a game launcher need not be the Java used by the terminal or IDE.
4. Import the project as Gradle and generate or attach game sources using that plugin's supported tasks. Browse the target game's implementation in the IDE.
5. Launch an unchanged development client, then a dedicated server. Review and accept the EULA before running a server. Keep development worlds separate from personal saves.
6. Build a distributable and load it in a clean loader installation. Only then add the first feature.

Run the following from the generated project's root on macOS/Linux. Use `gradlew.bat` on Windows. The commands inspect the actual project; they do not install a toolchain:

```sh
java -version
./gradlew --version
./gradlew tasks --all
./gradlew build
```

Expected results: the JVM versions match the support contract, task discovery succeeds, and the build produces the selected platform's artifact. `runClient` and `runServer` are common development tasks; datagen, source generation, GameTest, production-run, and subproject task names depend on the plugin and target. Discover them rather than assuming `runData` and `runDatagen` are interchangeable.

Apply the Java guide's [version and build contract](../../coding/java.md#version-and-build-contract) when reconciling compilation, test, and runtime JDKs. Keep Gradle DSL changes within the chosen plugin's supported configuration; changing the mod's Java source does not require migrating its build scripts to another language.

### Organize by feature and platform boundary

Use a lowercase, stable mod ID. A lowercase ID with optional underscores, such as `copperworks` or `copper_works`, avoids differences in allowed ID syntax between loaders. Use a reverse-domain Java package you control. Keep the mod ID independent of the display name.

Illustrative single-loader layout; retain the selected template's build filenames and configured source sets:

```text
copperworks/
  build.gradle
  settings.gradle
  gradle.properties
  gradlew
  gradlew.bat
  gradle/wrapper/
  LICENSE
  README.md
  src/main/java/org/example/copperworks/
    Copperworks.java
    registry/
    machine/
    item/
    network/
    data/
    compat/
  src/main/resources/
    assets/copperworks/
    data/copperworks/
  src/client/java/org/example/copperworks/client/
  src/test/java/org/example/copperworks/
```

`src/client/java` is appropriate when the toolchain configures a split client source set. A directory name alone does not isolate classes or include them in a build. On other templates, keep client classes in a dedicated package and load them exclusively through supported physical-client entrypoints or events.

Keep the entrypoint small: coordinate registration and setup, then delegate to focused feature classes. Group an interaction's behavior and state together instead of creating one large event-handler class. Expose a deliberate public API only when another mod needs one; keep implementation packages internal by convention.

Use the Java guide's [packages and dependencies](../../coding/java.md#packages-and-dependencies) and [formatting, names, and imports](../../coding/java.md#formatting-names-and-imports) for Java organization. Retain the loader's required entrypoint construction and configured client/datagen source sets rather than forcing an ordinary application layout onto them.

Commit the wrapper, build configuration, source, resource inputs, license, and required generated resource outputs according to repository policy. Ignore build output, Gradle caches, run directories, worlds, IDE-local files, and credentials. Use the wrapper rather than a developer's unpinned global Gradle.

### Declare metadata and dependencies in their proper layers

| Layer | Purpose | Example |
| --- | --- | --- |
| Gradle dependency | Makes classes/resources available during compilation or development runs | Loader/API artifact, optional integration API, test-only dependency. |
| Loader metadata | Controls runtime discovery, entrypoints, environment, and dependency checks | Fabric `fabric.mod.json`; Forge `META-INF/mods.toml`; NeoForge `META-INF/neoforge.mods.toml` on relevant modern targets; Quilt `quilt.mod.json`. |
| Distribution metadata | Helps launchers select and install compatible files | CurseForge game/loader tags and project/file relations. |

These layers must agree. A compile-only dependency is absent at runtime unless separately provided. A Gradle dependency does not necessarily create a runtime loader requirement. A CurseForge required relation does not replace a loader dependency declaration.

Use exact metadata schemas from the version-matched template. Older NeoForge versions and language-loader version ranges can differ from current examples. Do not confuse a language loader's version with the Minecraft or NeoForge version. Inspect the built JAR to ensure resource expansion replaced version placeholders correctly.

Pin development dependencies and build plugins. Use bounded runtime version ranges justified by API compatibility and testing. Express each range in the loader's own syntax; Fabric predicates and Maven-style ranges are different languages. Make the game and Java requirements explicit where supported.

## Register content and respect lifecycle

Register each type once with a stable namespaced ID such as `copperworks:crusher`. Registry identity is part of the save, data, and integration contract. Do not derive it from a translated label or change it to tidy up code.

### Use the platform's registration model

Fabric commonly uses vanilla registry registration in a common initializer and Fabric API callbacks for extension points. Forge and NeoForge supply deferred registration and registration events tied to the mod event bus. Consult the selected API before dereferencing deferred handles or registering dynamic content.

Distinguish mod-loading events from gameplay events. In Forge-like APIs, subscribing to the wrong bus can compile and never run. Some setup stages are parallel; use the documented work queue where a stage requires main-thread work. Do not assume the ordering of two unrelated mods' initializers.

An entrypoint called common runs on a physical client too. Registering server gameplay behavior there does not make every callback server-only. Apply logical-side checks in the behavior itself.

### Separate startup from reload

Startup registries usually establish code-backed types before gameplay. Data-driven registries and server data can be loaded with a world or reloaded. Use registry keys and lookup contexts appropriate to that phase. Do not register arbitrary blocks during `/reload` or cache reloadable recipe objects permanently.

For every initializer, listener, or callback, identify:

- Who invokes it, on which bus, physical side, logical side, and thread.
- Which registries and resources exist at that time.
- Whether it runs once, per server/world, per player, per reload, or per tick.
- How temporary state is invalidated and registrations avoid accidental duplication.

### Prefer supported extension points

Choose in this order where the target supports the required behavior: existing data, tags/configuration, public API/event, a narrow accessor or access adjustment, then a targeted transformation. A mixin changes classes during loading; it creates a stronger dependency on upstream implementation than a public event.

For each mixin, record the missing extension point, exact target method descriptor, injection location, expected match count, side, and supported versions. Prefer the smallest behavioral change. Avoid overwriting whole methods or redirecting a call when a composable hook can meet the need. Test with other mods touching that path.

Use only transformation libraries bundled or deliberately declared for the target. Access wideners, class tweakers, access transformers, and mixin configuration are toolchain-specific. Do not copy their file formats or registration mechanisms across loaders. Do not suppress a failed injection unless the feature is intentionally optional and its absence is observable and tested.

## Connect resources and data

Client resources live under `assets/<namespace>/`. Server data lives under `data/<namespace>/`. A bundled mod can supply both. Keep paths lowercase and case-correct; a case-insensitive development filesystem can hide errors that fail on another machine.

| Content | Typical location or mechanism | Verify |
| --- | --- | --- |
| Textures, translations, sounds | `assets/<modid>/textures`, `lang`, and `sounds.json` | Correct names, texture dimensions, sound events, translation keys and formatting. |
| Block appearance | `blockstates` and referenced `models` under assets | Every reachable property combination resolves to a model. |
| Item appearance | Target-specific model and item-definition files | Held, inventory, dropped, and any special rendering paths. |
| Recipes, loot, advancements, tags | Target-specific directories under data | Schema, IDs, optional references, reload behavior, and actual gameplay results. |
| World generation | Data-driven registry entries and supported loader hooks | Reference resolution, placement behavior, new chunks, and existing-world policy. |

Use data generation for repeated models, recipes, loot tables, tags, and translations when supported. Declare generated directories as build resources and run generation in CI or check committed output for drift. Do not hand-edit a generated file and expect the next generation run to preserve it. Detect duplicate paths between handwritten and generated resources.

### Prefer tags for shared meaning

A tag groups compatible registry entries by meaning, such as an ingredient category. Use the convention namespace and tag spelling adopted by the exact target ecosystem. `c:` and historical `forge:` conventions are not interchangeable promises across every version.

For an illustrative Java 1.21.1 item tag, create `data/copperworks/tags/item/crushable.json`:

```json
{
  "replace": false,
  "values": [
    "minecraft:copper_ingot"
  ]
}
```

The identifier is `copperworks:crushable` in the item-tag registry. A recipe or runtime predicate must explicitly use that tag; creating the file alone changes no crafting behavior. For older game versions, check the tag-directory naming convention. Do not add a missing optional mod's item as an unconditional required reference.

Use additive definitions where possible. Replacing another namespace's recipe, tag, or loot table is an intentional override with load-order and compatibility consequences. Prefer supported loot modification and conditional-resource mechanisms over replacing an entire shared file. Test data packs that customize the same feature.

### Treat reload as a state transition

Validate data with the target game's serializers/codecs and runtime reload. Define whether missing optional data disables one integration or makes the world unable to load. Rebuild recipe and tag-derived caches after reload; do not keep stale holders from an earlier registry context.

Resource reload updates presentation assets; data-pack reload updates supported server data. Neither reload is a general replacement for restarting after Java code or registry changes. Set pack-format metadata from the target template or changelog; do not guess a number from the game version.

### Extend recipes and world generation at the right level

Use a vanilla recipe type when it expresses the transformation. A custom workstation can require a custom recipe type, serializer/codec, recipe input, and runtime processing owner. Check the target's recipe and network serialization APIs. Registering a serializer does not run a recipe; machine logic must find a matching definition and apply it safely.

Keep concrete ingredients, processing times, and results in reloadable data when the feature supports pack customization. Use recipe identifiers in diagnostics. Handle removed recipes, empty tags, insufficient resources, and full outputs explicitly. A recipe-viewer integration should display the same definitions used by processing, rather than a second hardcoded recipe list.

For world generation, distinguish a feature's algorithm, configured parameters, placement rules, biome attachment, and registry context. Structures add their own templates, pools, sets, placement, and processor relationships where applicable. Use the supported biome modification mechanism for the platform and version. Validate all referenced IDs and test placement in new chunks; an entry in a registry does not establish that generation selects it.

### Keep rendering separate from simulation

Default to data-driven models and existing rendering paths before adding custom renderers. Register custom entity, block-entity, item, HUD, or screen rendering only in the physical-client setup supported by the target. A server should transmit the state needed to render, not execute drawing code.

Read the exact version's render extraction/submission model, buffers, resource lifetime, and thread rules. Do not retain frame-local objects indefinitely or modify gameplay state while drawing. Interpolate presentation when needed without making the client authoritative. Prefer the game's rendering abstractions over raw backend calls; backend and shader assumptions can break across game releases or rendering replacement mods.

Test resource reload, missing fallback assets, GUI scale, translated text, and relevant graphics settings. For input, use supported key mapping APIs and respect screen/context handling rather than consuming every key event globally. Keep visual-only settings client-local.

## Choose state ownership and persistence

Choose storage by who owns the data and how long it should survive. Saving, copying, synchronization, and capability exposure are separate design decisions.

| State | Preferred owner/mechanism | Questions to settle |
| --- | --- | --- |
| Facing, lit status, other small finite block properties | Block state | How many combinations exist, and when do neighbors or clients need updates? |
| Inventory, machine progress, local storage | Block entity | How is it saved, marked dirty, synchronized, and handled when broken or unloaded? |
| Charge or custom value belonging to an item stack | Data components on applicable modern targets; target-supported stack storage on older lines | How do copying, crafting, splitting, merging, death, and drops preserve or reset it? |
| Additional player/entity/chunk state | Target-supported attachments or capability-backed storage | Does it persist, sync, clone on death, and reset on conversion or logout? |
| World/dimension progress | Saved-data system or target-supported level attachment | Is it per dimension or server-wide? When is it saved and migrated? |
| Presentation cache or animation interpolation | Client-local transient state | When is it discarded and rebuilt from authoritative state? |
| User preferences or server policy | Configuration with explicit scope | Which side owns the value, and does changing it require reload or restart? |

### Distinguish capability access from stored state

A capability exposes what an object can do through an interface. It does not automatically define serialization or networking. Forge's capability mechanisms and newer NeoForge capabilities/attachments have different contracts. Do not mechanically port Forge `LazyOptional` patterns into a NeoForge API that uses another lookup and invalidation model.

Use a capability or transfer adapter to let other mods interact with inventory, fluid, or energy storage. Use the appropriate state mechanism to store the actual values. On Fabric, inspect the target's transfer API and the external energy library's contract; there is no universal vanilla energy interface shared by all loaders.

### Define persistence explicitly

Named Binary Tag (NBT) is a structured binary storage format. A codec describes how a value is serialized and decoded; a network/stream codec handles a wire representation. Newer target versions also change save/load APIs. Use the exact target signature and registry-aware context rather than copying old `saveAdditional` or `load` examples verbatim.

Specify defaults for missing fields, bounds for malformed values, schema versions for custom long-lived data, and an upgrade path from older saves. Mark owners dirty after supported mutations so changes reach disk. Persistence is not established by having a serializer that nobody invokes.

For player state, decide death, respawn, dimension travel, and entity-conversion behavior separately. For block items carrying state, decide how placement, breaking, loot, and creative cloning transfer it. Reject duplicate ownership that can save or drop the same inventory twice.

Back up representative worlds before migration. Registry renames and removed content need supported remapping or an explicit migration/removal policy. Do not promise that vanilla's data fixing automatically migrates every custom field. Downgrade support requires its own design and tests; a backup is the normal recovery path when it is unsupported.

### Scope configuration

Separate client presentation preferences, global server policy, and per-world gameplay settings. The authoritative server decides gameplay values; synchronize only the values the client needs. An identical config filename on two machines does not imply matching values.

Validate ranges and cross-field constraints. State which changes apply immediately, after data reload, after reconnect, or after restart. Fabric projects may require a separate config library or their own implementation; do not assume Forge-like configuration events exist on every loader.

## Connect clients and servers

Keep rendering, screens, keybindings, and client-only integrations behind physical-client initialization. A runtime `isClientSide` branch inside a class with client-only field types can be too late to prevent dedicated-server classloading errors. Split classes and entrypoints so the server never needs to resolve those types.

Keep inventory changes, damage, resource consumption, progression, and permission checks on the logical server. Client prediction may improve responsiveness, but the server validates and reconciles the result. Singleplayer success is insufficient evidence of this boundary.

### Design packets as a protocol

For each custom payload, define its identifier, direction, phase, schema, size limits, recipient selection, and compatibility behavior. Register its codecs and handlers at the target platform's required stage. Configuration/login and play networking are distinct phases; do not send world-dependent play data before the world exists.

Use existing entity tracking or menu synchronization when it expresses the requirement. Add a custom payload for information those systems do not carry. Send initial state on join or tracking start, then changes to the players who need them. Persisting a field, updating it on the server, or declaring a capability does not automatically synchronize it.

For a client request to change a machine mode, the payload should request an operation such as “set mode to crushing.” The server resolves the sender, dimension, loaded block entity, allowed mode, interaction distance, active menu, and permissions before changing state. Do not accept client-supplied inventory contents, output counts, arbitrary commands, or a trusted player UUID.

Bound string lengths, collection counts, numeric values, request frequency, and lookup cost. Reject stale or malformed actions safely. Avoid forcing chunk loads merely because a remote packet named a position. Handle disconnects and absent objects without mutating unrelated state.

Check the documented handler thread for the exact API. Schedule world mutation onto the owning thread when needed; do not add redundant scheduling based on an outdated assumption that every packet handler runs on a network thread.

### Define installation requirements

Declare whether the mod must exist on both peers. A server-only mod can use vanilla-compatible behavior and packets; custom registered client-visible content usually needs a matching client mod. A client-only visual or UI mod should tolerate a server without it if that is its stated contract. Check channel availability before using optional networking and define a graceful fallback.

Test required-mod absence and incompatible protocol versions. A useful error should identify what must change. Do not bypass connection checks merely to make the client join if gameplay would then deserialize incompatible state.

## Build complete features

Implement a small complete path before duplicating content. Registration alone does not make a playable feature, and a visible texture does not establish correct server behavior.

### Example: an inventory-based crusher

Use `copperworks:crusher` as an illustrative identity across code and data. Its implementation crosses the following systems:

| Part | Responsibility | Observable acceptance condition |
| --- | --- | --- |
| Registry entries | Block, block item, block entity type, menu type, recipe type/serializer where needed | Each ID resolves on startup with no duplicate registration. |
| Data and assets | Recipe definitions, loot, mining/tool tags, blockstate/model, texture, translation | The block is obtainable, displays correctly, and drops according to the stated rules. |
| Server simulation | Validate recipe input and output capacity; consume resources and advance work | Two players cannot duplicate inputs or obtain output without paying the cost. |
| Persistence | Save inventory, progress, mode, and any custom schema | Restart and chunk unload preserve the intended state. |
| Menu and screen | Server-backed slots/progress; client presentation | Inventory actions and progress agree for two connected clients; closing or breaking the block invalidates access. |
| Automation | Sided inventory/transfer interface | Insertion, extraction, simulation/transactions, and capacity rules behave consistently. |
| Optional integration | Recipe-viewer category or external transport adapter | The base mod works without the external mod; the integration works when installed. |
| Performance | Bound recipe checks and ticking work | Many idle machines do not scan the full recipe set or broadcast every tick. |

An illustrative execution path is:

```text
player input -> server interaction -> menu validity checks
            -> validated inventory change -> machine processing
            -> persisted state + permitted synchronization
            -> client screen/model reflects authoritative state

recipe/data reload -> rebuild lookup cache -> next valid processing step
external pipe -> sided adapter -> same inventory rules and dirty marking
```

Keep inventory rules in one owner used by the menu, machine logic, and automation adapter. Do not implement three inconsistent definitions of valid input. Revalidate output space before committing a recipe and define what happens if a recipe disappears during reload.

### Other feature intersections

| Feature | Connections to design before coding |
| --- | --- |
| Charged tool | Item type; per-stack component; server validation and consumption; tooltip/model; copy and crafting behavior; synchronization. |
| Custom mob/projectile | Entity type; attributes and server behavior; spawning; persistence and tracking; client renderer/model; loot; optional spawn item. |
| Ore or structure | Blocks/items; loot/tool tags; configured and placed generation or structure data; biome/dimension integration; existing-chunk policy. |
| Player stamina | State attachment/storage; server rules; death/respawn policy; sync on join and changes; client HUD; config and optional integration. |
| Command | Dispatcher registration; permission level; bounded world operations; feedback; dedicated-server and command-source behavior. |

For world generation, adding a feature usually affects newly generated areas. Do not promise existing chunks are rewritten. Retrogen is a separate operation requiring bounded work, persistence, duplicate prevention, backup, and recovery design.

## Integrate with other mods

Treat every integration as a contract with a versioned external owner. Prefer public APIs, agreed tags, recipe/data hooks, and capabilities or transfer interfaces. Avoid reaching into another mod's private fields or patching its implementation unless no supported option exists and the maintenance risk is accepted.

### Declare the relationship

| Relationship | Implementation rule | Test |
| --- | --- | --- |
| Required | Declare runtime dependency and tested version range; fail clearly when unavailable | Minimum supported version and missing dependency. |
| Optional | Isolate the adapter and load only after mod/version detection | Dependency absent, present, and unsupported version. |
| Embedded | Bundle only through the supported dependency mechanism and permitted license | Clean instance without a separately installed copy; duplicate-library behavior. |
| Incompatible | Explain the concrete conflict and constrain affected versions accurately | Reproduce the conflict and verify any repaired combination. |
| Development-only | Keep test helpers and convenience mods out of release requirements | Published JAR and clean installation. |

An optional mod check cannot protect classes already resolved through static fields, superclasses, method descriptors, or unconditional registration. Keep external API types in isolated classes or a separate module. Use the integration's documented discovery mechanism where available, including client-only plugin registration for recipe viewers.

### Preserve transaction and resource semantics

For inventory, fluid, and energy bridges, define units, capacity, direction, access permissions, partial transfers, and failure behavior. Honor simulation or transaction contracts: a simulated extraction must not consume resources, and an aborted transaction must not leak a mutation. Do not pretend energy APIs with different units or semantics are interchangeable.

Invalidate capability/lookup caches when the provider changes according to the target API. Do not retain a stale handler after removal, chunk unload, or mode change. Access neighboring handlers only when their world/chunk is available. Test an automation transfer through the same save and synchronization behavior as manual input.

### Limit collision risks

Use your namespace for owned content. Use established shared tags for semantic compatibility. Avoid unconditional whole-file replacements and global changes to unrelated gameplay. Define event cancellation and return values intentionally; a callback that consumes an interaction can prevent another mod from receiving it.

Test the smallest meaningful integration set first, then the intended modpack. When isolating a conflict, preserve required dependency groups rather than removing half of the JARs indiscriminately. Treat cross-loader bridges and rendering replacement mods as explicit additional targets rather than guaranteed support.

Choose integration libraries by target availability and the intended players' environment. Recipe viewers, inventory/energy transports, configuration screens, scripting systems, and rendering replacements expose different APIs and side requirements. Inspect each maintainer's versioned API examples, Maven coordinates, release artifacts, and license. A library's presence on CurseForge is not proof that its source API or every loader variant is available for the chosen game release.

## Share code across loaders

Default to a shared repository with separate platform artifacts when multiple loaders are required. Separate pure logic, shared game behavior, platform bindings, and client presentation. Share code only where the semantics actually match.

```text
copperworks/
  common/       shared logic, suitable game types, shared assets/data
  fabric/       Fabric entrypoints, metadata, events, networking, adapters
  neoforge/     NeoForge entrypoints, metadata, events, networking, adapters
  forge/        optional, only for an explicitly supported Forge target
```

Each platform must compile and package the common content it needs without duplicate initialization or missing resources. Common code is still tied to its Minecraft version and naming scheme unless it is pure Java. It is not automatically portable across every game release.

Choose one approach deliberately:

| Approach | Benefit | Cost and condition |
| --- | --- | --- |
| Independent loader projects | Direct access to each API; simple local reasoning | Repeated behavior can drift. Useful for substantially different game/API generations. |
| Shared source plus project-owned adapters | Controls dependencies and keeps platform behavior explicit | The project maintains event, registration, networking, and transfer abstractions. |
| Architectury toolchain/API where supported | Supplies established shared abstractions | Adds toolchain and, when used, runtime API dependencies; coverage and versions must match all targets. |

Architectury API, its Gradle tooling, and a multi-loader project layout are related choices, not synonyms. A shared-source template need not require the Architectury runtime API. Select the template branch for the chosen game line; default branches can move ahead.

Define narrow platform operations such as “register this recipe-viewer adapter” or “send this validated state to tracking players.” Do not create a universal abstraction over every loader API before the first feature needs it. Keep different resource, networking, and lifecycle semantics visible in the platform implementations.

Build and run each artifact separately. Do not publish a common-only or development JAR as the playable mod. A JAR containing both metadata files is not proof of cross-loader compatibility. Default to one runtime artifact per supported game/loader tuple unless a deliberately designed universal artifact passes all targets.

## Verify behavior and diagnose failures

Test the promised behavior in the environment where players run it. Development launches, a successful Java compile, and an approved hosting file each establish different facts.

Use the Java guide's [tests and enforcement](../../coding/java.md#tests-and-enforcement) for pure Java behavior and configured build checks. Add the target-specific game, side, persistence, and packaged-artifact checks below; an ordinary unit-test runner does not replace them.

### Build a risk-based verification matrix

| Environment/check | Minimum purpose |
| --- | --- |
| Clean build using wrapper and declared JDK | Resolve pinned dependencies and produce the correct artifact. |
| Unit tests for pure logic/codecs/migrations | Check meaningful calculations, invalid inputs, and stored-data transitions without requiring a full client. |
| Target-supported GameTests | Exercise world interactions, block behavior, crafting, placement, or other relevant simulation paths. |
| Development client and integrated server | Verify interaction, assets, UI, and ordinary play. |
| Dedicated server with remote client | Catch client classloading, authority, tracking, and connection failures. |
| Two clients where state is shared | Expose duplication, stale menus, late tracking, and missing sync. |
| Save/reload/restart and representative upgrade | Verify persistence, stable IDs, migration, and recovery assumptions. |
| Optional dependencies absent and present | Prove absence is safe and adapters actually execute. |
| Clean installation using packaged JAR | Catch missing generated resources, bundled dependencies, metadata, and production naming issues. |

For UI-only mods, server-side GameTests may be irrelevant; still test the promised unmodded-server connection. For world generation, use deterministic test seeds and inspect placement in multiple relevant biomes/dimensions. For storage, exercise full inventories, invalid items, shift-click, death, chunk unload, and restart where applicable.

Build CI as separate jobs for each supported tuple. Keep ordinary verification separate from credentialed publishing. Run data generation before checking generated-resource drift. Archive test reports, relevant logs, artifact hashes, and the source revision. Do not publish from an untrusted pull request with upload tokens available.

### Inspect the packaged artifact

Use the JDK's archive tool, with the actual output path from the build:

```sh
jar tf build/libs/actual-artifact-name.jar
```

Check loader metadata, expanded version, classes, namespace resources, generated data, mixin configuration, access files, and licensed nested dependencies. Ensure test mods, secrets, worlds, and development helpers are absent. A `-sources`, `-dev`, or common module output is generally not the runtime artifact; use the template's documented distribution output.

### Diagnose from evidence

Collect the exact support tuple, full relevant log/crash report, reproduction steps, and minimal mod list. Inspect the first causal exception and initialization phase, not only the last stack frame. Review logs before sharing for tokens, addresses, local paths, and chat data.

| Symptom | First investigation |
| --- | --- |
| Unsupported class-file version or incompatible Gradle variant | Compare shell, IDE Gradle, toolchain, plugin, and game JVM versions. |
| Missing method/class after copying a snippet | Check game release, mappings, dependency version, and physical side. |
| Crash only on dedicated server | Trace eager references to client classes and client integrations. |
| Content exists but is missing textures, recipes, or drops | Check namespace/path case, versioned schema, generated-resource inclusion, and reload errors. |
| Duplicate or absent registry entry | Check initializer reachability, event bus, registration timing, and duplicate common setup. |
| Works in IDE, fails as installed JAR | Check distribution task, remapping model, metadata expansion, resources, and runtime dependencies. |
| State resets or clients disagree | Separate dirty marking, persistence, respawn copying, initial sync, and incremental sync. |
| Mixin fails | Check target descriptor, mappings, upstream implementation, match count, and competing transformations. |
| CurseForge file does not appear in the intended profile | Check moderation/publication state, release channel, game/loader tags, and required relations. |

Measure performance against a baseline with the same world, hardware, JVM, and mod set. Distinguish client frame time from server tick time and memory/GC behavior. Profile tick handlers, entity counts, chunk work, and network volume before optimizing. Prefer event-driven work and bounded caches over scanning all worlds or inventories each tick.

## Port between Minecraft versions

Treat a port as a migration across game behavior, tooling, data, and integrations. A dependency-number edit is only the first step.

1. Preserve a working release branch/tag and representative backed-up saves. Establish the new exact support tuple and whether the target is stable or a snapshot.
2. Read every relevant intervening Mojang technical changelog, then loader release/porting notes, build-plugin changes, and required library changes. Record concrete affected systems.
3. Compare a clean target template with the existing build. Update Gradle/JDK/plugins together as required; build an empty target baseline if the old setup cannot initialize.
4. Migrate mappings separately from behavior where practical. Review automated results, especially mixin descriptors, reflection, access files, and method references.
5. Repair registration, event lifecycle, networking, save/load, rendering, and external API bindings against target source. Revisit behavior when a method's role changes despite a similar name.
6. Regenerate resources/data with the target schema. Check item models, tags, recipes, pack metadata, registry definitions, and world generation.
7. Test new worlds and upgrades from the previous supported mod release. Verify missing/renamed IDs, custom data, death/respawn, reconnect, reload, and optional integrations.
8. Rebuild every platform artifact and run its acceptance matrix. Publish only tested compatibility labels with specific migration and downgrade guidance.

Keep an operational migration table with affected subsystem, old behavior, target behavior, authoritative versioned location, code/data changes, and verification result. A changelog's absence of a Java API note is not proof that an internal method stayed compatible.

For broad support, maintain release branches per materially different game API line and backport selected fixes. Share pure logic or compatible resources where useful. Do not accumulate scattered version checks or reflection to claim unlimited compatibility. Define which branches receive fixes and when support ends.

## Version and publish releases

Track the mod's release version separately from its game target and loader. Default to a documented semantic-version policy for the mod's public API and supported behavior, with explicit notices for save or protocol breaks. Loader-specific comparison rules still apply. A patch release is not permission to change registry identities or invalidate worlds silently.

An illustrative artifact name is `copperworks-1.4.0+mc1.21.1-fabric.jar`. The filename makes a target visible; the internal metadata and hosting labels establish machine-readable requirements. Do not rely on SemVer build metadata alone when a loader ignores it during ordering. Ensure the complete version scheme compares as intended in every supported loader.

Use a reproducible release record: source commit/tag, exact dependency/toolchain tuple, artifact filename/hash, supported sides, test results, mod version, network/save compatibility, and hosting project/file IDs. Keep upload credentials in a secret store and out of Gradle properties committed to Git.

### Understand CurseForge's layers

CurseForge hosts projects and files and provides discovery, app installation, dependency relations, moderation, and author tooling. It does not turn an uploaded mod into a loader-independent artifact. A project's numeric ID, a file's numeric ID, its slug, and the mod ID inside the JAR are different identifiers.

Keep the following release decisions separate:

- Project identity, category, description, license, and support links.
- File bytes, game/loader compatibility labels, changelog, and relations.
- File release channel: alpha, beta, or release.
- Review, approval, publication, and actual app visibility.

### Prepare and upload a mod

1. Create or reuse the correct Minecraft mod project in the author console. Supply an accurate English description, license, icon, support/source links, and installation requirements. Show real in-game results for visual features.
2. Build the runtime JAR from the recorded revision. Test those exact bytes in a clean instance with the required dependencies. Keep source archives and modpack/server ZIPs distinct from the main mod file.
3. Select only the verified game versions and loaders for that file. Do not tag Forge and NeoForge together from assumed ancestry or copy compatibility from a previous file automatically.
4. Add required, optional, embedded, or incompatible relations that match the artifact. Review project-level defaults: a Fabric dependency must not leak into a NeoForge file through reused defaults.
5. Choose the appropriate alpha/beta/release channel and write the file changelog. Include new requirements, resolved issues, integration changes, save risks, and required upgrade steps where relevant.
6. Submit the file and inspect its returned status. Record its file ID. Resolve moderation feedback on the existing submission rather than repeatedly recreating the project or uploading the same file.
7. After publication, inspect the public file details and install it through an actual matching profile. Verify selection, dependency resolution, launch, and the primary feature. Approval alone is not proof of installation behavior.

Channel affects distribution. As checked for this reference, new projects need an approved beta or release for normal CurseForge App syncing; alpha-only projects have different visibility. Recheck the file-type policy when diagnosing availability. Do not label unfinished work as release merely to change discoverability.

### Automate publishing deliberately

Use the current documented author upload API or a maintained publishing plugin whose version supports the target service. The author upload API and public catalog REST API have different authentication and operations. Do not assume a catalog API key authorizes uploading.

Resolve supported game/loader identifiers from current service metadata rather than copying numeric IDs from examples. Prefer token headers over query strings, and keep tokens out of logs. Build and verify the artifact before the credentialed upload stage.

Treat an upload receipt as submission evidence. Record the project ID, returned file ID, artifact hash, channel, tags, and subsequent status. On a timeout, check whether the intended file already exists before retrying. Do not automate duplicate releases or silently replace a failed artifact under an existing version label. Where supported, staged/manual release can separate approval from public availability.

### Distinguish mods from modpacks

A CurseForge modpack uses the platform's exported ZIP layout, including `manifest.json` and `overrides`. The manifest references hosted mod project/file IDs; overrides carry permitted configuration and other pack files. Follow the submission export process rather than assembling a directory of downloaded JARs or hand-editing the generated manifest.

Hosted file permissions and approval status constrain inclusion. Non-hosted mods need the platform's applicable approval and redistribution permissions. Match loader labels, attach a server pack to its relevant pack file when required, and exclude client-only mods from the server runtime. An export that imports locally can still fail public submission policy.

### Preserve licensing and player trust

Read the current Minecraft EULA, usage guidelines, hosting terms, and each dependency/asset license before distribution or monetization. Publish the original mod and permitted dependencies; do not bundle the game or imply official endorsement. Publicly readable source is not automatically licensed for reuse or redistribution.

Keep the source license, embedded library notices, asset permissions, and hosting license selection consistent. Explain external connections, downloads, or telemetry if the mod uses them. Do not put hidden downloaders or publication credentials in a mod JAR. Keep showcase images faithful to the actual product and follow current hosting disclosure rules where applicable.

## Find authoritative implementation details

Use this lookup map to answer implementation questions. Select the game version before following a code example. Root documentation links are navigation entrypoints and may open a newer default than the project supports.

| Question | Where to look | What to capture |
| --- | --- | --- |
| What changed in vanilla? | [Minecraft release/update navigation](https://www.minecraft.net/en-us/updates), then the exact Java release or snapshot article | Technical Changes, data/resource pack changes, commands, components, protocol, known issues and fixes. |
| Why do newer release IDs differ? | [Minecraft version numbering](https://www.minecraft.net/en-us/article/minecraft-new-version-numbering-system) | Exact edition and release identifier; do not equate Java and Bedrock cadence. |
| Does this target use obfuscation maps? | [Java obfuscation transition](https://www.minecraft.net/en-us/article/removing-obfuscation-in-java-edition), target artifacts, and loader porting notes | Naming model, toolchain transition, and license limits. |
| How do I create a Fabric project? | [Fabric template generator](https://fabricmc.net/develop/template/), [development documentation](https://docs.fabricmc.net/develop/), [release blog](https://fabricmc.net/blog/) | Target, Loader/API/Loom versions, JDK, entrypoints, tasks, source sets. |
| How do I create a NeoForge project? | [NeoForge generator](https://neoforged.net/mod-generator/), [versioned documentation](https://docs.neoforged.net/docs/gettingstarted/), [project news](https://neoforged.net/news/) | Correct release selector, Gradle plugin, lifecycle, registration, payloads, capabilities/attachments. |
| How do I create a Forge project? | [Forge downloads and MDKs](https://files.minecraftforge.net/), [Forge documentation](https://docs.minecraftforge.net/) | Exact Minecraft line, MDK, ForgeGradle, side separation, events, capabilities. |
| Is Quilt supported for my target? | [Quilt development wiki](https://wiki.quiltmc.org/), [Quilt project](https://quiltmc.org/), [incompatible mods](https://quiltmc.org/en/usage/incompatible-mods/) | Actual Loader/API releases and compatibility exceptions. |
| Can I share platform code? | [Architectury documentation](https://docs.architectury.dev/), [shared-source template](https://github.com/jaredlll08/MultiLoader-Template) | Supported game branch, build plugins, runtime dependencies, common/platform boundaries. |
| How does a transformation work? | [Mixin documentation](https://github.com/SpongePowered/Mixin/wiki), loader access-adjustment documentation, target game source | Method descriptor, loading environment, match expectations, production behavior. |
| How do I test game behavior? | [Fabric automated testing](https://docs.fabricmc.net/develop/automatic-testing), [NeoForge GameTests](https://docs.neoforged.net/docs/misc/gametest/), Forge's target GameTest docs | Test registration, source sets, runtime, task and report location for the target. |
| How does hosting select and review files? | [Project creation](https://support.curseforge.com/support/solutions/articles/9000197241-creating-and-submitting-a-project), [file types and relations](https://support.curseforge.com/support/solutions/articles/9000197242-file-types-and-additional-fields), [moderation policy](https://support.curseforge.com/support/solutions/articles/9000197279) | Compatibility labels, relation defaults, channels, review state, applicable policy. |
| How do I upload programmatically? | [CurseForge author upload API](https://support.curseforge.com/support/solutions/articles/9000197321), distinct from [catalog REST API](https://docs.curseforge.com/rest-api/) | Authentication type, version identifiers, metadata, returned file ID and publication status. |
| How do I distribute a modpack? | [CurseForge submission export](https://support.curseforge.com/support/solutions/articles/9000197908-exporting-a-modpack-for-curseforge-project-submission) | Required ZIP layout, generated manifest, approved dependencies and server files. |
| What may I redistribute? | [Minecraft EULA](https://www.minecraft.net/en-us/eula), [usage guidelines](https://www.minecraft.net/en-us/usage-guidelines), dependency and hosting terms | Applicable permissions and notices for code, assets, branding and distribution. |

### Investigate a version-specific question

Start with an exact query: “How are custom stack components persisted in Fabric on Java 1.21.1?” includes a system, loader, edition, and release. “Minecraft NBT tutorial” does not.

Read the versioned documentation, its linked example source, and the target game/loader implementation. Use release tags or commits for external API questions. Loader documentation is authoritative for that loader, not an official Mojang API guarantee. CurseForge is authoritative for its publishing workflow, not vanilla class behavior.

The [Minecraft Wiki](https://minecraft.wiki/) is a community reference for mechanics, formats, and version history, not an official Mojang wiki. Use it to find terminology and release links, then verify implementation-sensitive claims in official changelogs and target artifacts. Older Fabric wiki tutorials and third-party videos can also describe different versions; check date, mappings, and target before using them.

When a documentation page and code disagree, record the discrepancy and inspect the shipped target artifact. Do not quietly follow whichever snippet compiles. Preserve an implementation note with URL or repository path, exact version/revision, access date, relevant behavior, and remaining uncertainty.

## Hand off to a development skill

A loader-specific skill should consume this reference as shared domain context, then specialize its build, metadata, lifecycle, API calls, and tests for the actual target. It should not copy a frozen list of latest dependencies into its permanent workflow.

Before implementation, provide the support contract, feature scope, authoritative target resources, identities, dependency relationships, state/network contracts, and acceptance conditions. Resolve missing target facts before generating imports or Gradle coordinates.

Load the [Java guidelines](../../coding/java.md) for Java work. Consult [the language and format matrix](#apply-language-and-format-guidelines-by-file) only for files the mod actually uses. Where a needed guide is missing, record the external/project conventions used. Do not claim that a missing guideline was applied.

Before calling a mod complete, require:

- A documented target tuple and reproducible build from the recorded revision.
- Correct registry/data identities, resources, lifecycle, and declared runtime dependencies.
- Server authority, side isolation, persistence, synchronization, and migration behavior appropriate to the feature.
- A tested integration matrix, including optional dependencies absent where promised.
- Verification of the actual distributable in the declared client/server environment.
- Accurate release metadata and, when publishing is requested, observed public installation results.

Report which targets and environments were exercised. Keep builds, runtime tests, integration tests, and publication checks distinct. If a target was not available, mark it unverified and limit compatibility claims accordingly.
