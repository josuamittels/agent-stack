---
name: "minecraft-resource-packs"
description: "Use when designing, creating, extending, integrating, reviewing, or porting Minecraft resource packs. Explains resource resolution, asset dependencies, formats, models, textures, sound, typography, UI, art direction, and edition-specific compatibility."
version: "0.2.0"
created: "2026-12-11"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "Mojang Studios"
  - "NeoForged"
  - "FabricMC"
  - "BDcraft"
  - "Mizuno"
  - "Blockbench"
  - "sp614x"
  - "shaderLABS"
  - "Iris Shaders"
  - "mcfonts"
type: "reference"
status: "experimental"
---

# Minecraft Resource Packs

This reference supplies the technical and artistic knowledge needed to define a resource pack, understand an existing pack, extend its coverage, and reason about compatibility. A future skill owns asset production, task sequencing, tool operation, and delivery. The conventions here describe resource contracts and the decisions those activities depend on.

Java Edition is the primary context. [Bedrock resource packs](#bedrock-resource-packs) use different manifests, catalogs, model formats, and renderer capabilities. Shared visual intent does not make the editions' files interchangeable. The [Minecraft mod-development reference](mod-development.md) covers game code, loaders, registries, and the mod side of resource integration.

Version examples were checked on 2026-12-11. They are anchored examples, not permanent declarations of the newest release or third-party support. An exact release's assets and technical notes take precedence over a generic schema or a tutorial for another version.

## Contents

- [Edition, scope, and support contract](#edition-scope-and-support-contract)
- [Resource identity and pack resolution](#resource-identity-and-pack-resolution)
- [Java pack structure and metadata](#java-pack-structure-and-metadata)
- [Asset inventory and dependency graphs](#asset-inventory-and-dependency-graphs)
- [Image formats, resolution, and memory](#image-formats-resolution-and-memory)
- [Art direction and stylistic consistency](#art-direction-and-stylistic-consistency)
- [Material families and texture relationships](#material-families-and-texture-relationships)
- [Blockstates, geometry, and UV mapping](#blockstates-geometry-and-uv-mapping)
- [Item definitions and models](#item-definitions-and-models)
- [Animation and temporal variation](#animation-and-temporal-variation)
- [Entities, equipment, particles, and environments](#entities-equipment-particles-and-environments)
- [Sounds and music](#sounds-and-music)
- [Fonts, glyphs, and translations](#fonts-glyphs-and-translations)
- [UI and interface styling](#ui-and-interface-styling)
- [Optional client features and material maps](#optional-client-features-and-material-maps)
- [Bedrock resource packs](#bedrock-resource-packs)
- [Extending packs and supporting mods](#extending-packs-and-supporting-mods)
- [Version migration and compatibility](#version-migration-and-compatibility)
- [Technical validity and diagnosis](#technical-validity-and-diagnosis)
- [Artifact identity, permissions, and distribution](#artifact-identity-permissions-and-distribution)
- [Technical lookup locations](#technical-lookup-locations)

## Edition, scope, and support contract

A Java resource pack supplies client resources. It can replace an existing block's appearance, define resources that another system selects, and supply sounds or text. It cannot by itself register a new block, change a recipe, give a decorative model collision, or define arbitrary game behavior. Data packs, server commands/plugins, and mods can supply consumers for resources; their own compatibility contracts remain separate.

A texture pack is often a resource pack whose scope is mainly images. Modern resource packs can also include geometry, animation metadata, sounds, fonts, translations, and GUI resources. A shader pack is a separate renderer program package. A modpack is a collection of mods and configuration, potentially with resource packs included.

A support contract contains the following information:

| Dimension | Required meaning |
| --- | --- |
| Edition and exact game release | Java or Bedrock; patch release and snapshot status matter |
| Resource format | Java pack format, including minor version where applicable; Bedrock schemas and minimum engine version |
| Content scope | Complete visual replacement, selected materials, UI-only, mod patch, additive content, or another explicit subset |
| Art system | Pixel or painted/vector-derived treatment, palette, texel density, geometry budget, material language |
| Resolution artifacts | Separate x16/x32/x64/x128 releases or a declared mixed-resolution system |
| Pack stack | Base pack, add-ons, order, and resources deliberately inherited |
| Client profile | Vanilla, exact loader/mod versions, optional feature implementations, shader/material standard |
| Integration profile | Required mod IDs/versions, server-provided item components, data-pack resources, or Bedrock behavior pack |
| Coverage | Target asset baseline, completed categories, intentional fallbacks, remaining gaps |
| Runtime constraints | Platforms, graphics settings, memory/atlas budget, languages, GUI scales |

Use a vanilla-compatible base as the default. Put optional renderer-dependent changes in separately identifiable add-ons when practical. An add-on that is unusable without a particular client feature is allowed, but that requirement belongs in its support contract. A loader name alone does not establish support for CTM, custom entities, or PBR.

JSON is the main declaration language. PNG and Ogg Vorbis are runtime asset formats, not programming languages. Java is needed only if a companion Java mod is part of the solution; that work follows the mod-development reference and the [Java guidelines](../../coding/java.md). GLSL belongs to shader development; Bedrock animation/render expressions can use Molang. Separate GLSL and Molang language guidelines are currently missing; a future skill requiring those languages must obtain their versioned language specifications rather than assume this resource reference supplies them.

## Resource identity and pack resolution

### Namespaces and paths

A Java resource identifier is normally `namespace:path`. Use explicit namespaces in authored references. Namespace and resource-path characters are restricted: lowercase ASCII letters, digits, underscore, hyphen, and period; paths can also contain `/`. Spaces and uppercase names are not portable resource identities. Use forward slashes and exact case even on a case-insensitive development filesystem.

The resource type determines how an identifier becomes a filename:

| Context | Identifier | Resource file |
| --- | --- | --- |
| Blockstate | `minecraft:oak_log` | `assets/minecraft/blockstates/oak_log.json` |
| Geometry model | `example:block/carved_stone` | `assets/example/models/block/carved_stone.json` |
| Model texture | `example:block/carved_stone` | `assets/example/textures/block/carved_stone.png` |
| Client item definition, 1.21.4+ | `example:carved_stone` | `assets/example/items/carved_stone.json` |
| Font | `example:icons` | `assets/example/font/icons.json` |
| Sound-file reference | `example:ui/chime` | `assets/example/sounds/ui/chime.ogg` |
| Language | Locale `en_us` | `assets/example/lang/en_us.json` |

These IDs are distinct even when their text is identical. A font bitmap provider's `file` field includes `.png` and resolves under `textures/`; a model texture reference normally omits both `textures/` and `.png`. A special item renderer can define yet another relative prefix. Apply the consuming field's contract rather than a global rule to remove all extensions.

To replace vanilla resources, the path must be in the `minecraft` namespace. To replace mod resources, it must match the mod's actual namespace and path. New private supporting resources should use the pack's own namespace. A custom namespace avoids accidental collisions but does not cause the engine to discover otherwise unreferenced content.

### Priority and merging

In Java's selected pack list, a higher pack generally takes priority over a lower pack for the same resource. Built-in resources supply the baseline. Server packs and mod-provided resources also participate; their exact placement must be observed in the target client. ZIP names and download dates do not determine precedence.

Most same-path files are replaced as whole resources. A higher model JSON with one texture field does not automatically merge the remaining fields from a lower same-path model. Explicit model `parent` inheritance is a different mechanism.

Some systems intentionally collect resources across packs:

- Language entries combine by translation key, with higher-priority definitions winning conflicts.
- Sound-event definitions combine their sound lists unless `replace` changes that behavior.
- Font definitions collect providers; glyph lookup depends on provider order and applicable filters.
- Atlas definitions collect sprite sources; later sources and filters can affect previous results.

These are consumer-specific algorithms, not general JSON deep merging. Pack metadata filters and atlas filters can also make lower resources unavailable. A file can therefore exist in the installation and still not be part of the effective resource set.

A model in one pack can resolve its texture from another pack. Consequently, stack compatibility is a graph of references and overrides, not a folder-level isolation boundary. Replacing a shared vanilla texture changes every effective model that references it, including models inherited from lower packs.

### Dependencies and fallback

Java has no universal base-pack dependency declaration that downloads or enables another resource pack. A base-dependent add-on needs an explicit base version and stack order. Metadata overlays are conditional directories inside a pack; they are not external dependency managers.

Missing a replacement often reveals a valid vanilla fallback. That is different from a missing texture reference, which can produce a checkerboard, an absent model, or a load warning. Missing sound files can be silent; missing glyphs can show a replacement character. Visible output alone does not establish complete coverage.

For an intentional fallback, name the provider and reason. Examples: vanilla accessibility icons retained, original mod GUI intentionally inherited, or a high-resolution pack leaving map icons at native size. Do not copy every baseline resource merely to make the pack appear self-contained.

## Java pack structure and metadata

A Java folder pack or ZIP has `pack.mcmeta` at its root. A ZIP containing `MyPack/pack.mcmeta` instead of root-level `pack.mcmeta` is a common invalid package layout. `pack.png` is an optional PNG icon; a square 128×128 image is a practical default, not the block-texture resolution rule.

A representative layout is:

```text
pack.mcmeta
pack.png
assets/
  minecraft/
    blockstates/
    items/
    models/block/
    models/item/
    textures/block/
    textures/item/
    textures/entity/
    textures/gui/sprites/
    textures/font/
    textures/particle/
    textures/colormap/
    font/
    lang/
    particles/
    equipment/
    atlases/
    sounds/
    sounds.json
  example/
    models/block/
    textures/block/
    font/
```

This is a category map, not a required set of empty directories. Exact subdirectories depend on release and content. Historical pack layouts differ. A resource pack's `assets/` is distinct from a data pack's `data/`; renaming one into the other does not change resource ownership.

A minimal Java retexture can contain only valid target-version `pack.mcmeta` and `assets/minecraft/textures/block/stone.png`. With that pack selected above the baseline, existing stone models resolve the replacement image. Their geometry and other resources remain inherited. No new blockstate, item definition, Java class, or texture catalog is needed for this same-path replacement. This example replaces a shared texture; it does not make the ore images use that stone automatically.

### Format declarations

Pack format is an engine compatibility number, not the pack author's release version. For Java 1.21.4, resource format 46 uses this minimal `pack.mcmeta`:

```json
{
  "pack": {
    "pack_format": 46,
    "description": "Example resources for Java 1.21.4"
  }
}
```

Java 1.21.9 introduced the modern minimum/maximum format declarations and major/minor format versions. A narrowly scoped Java 26.4 example, resource format 104.0, is:

```json
{
  "pack": {
    "description": "Example resources for Java 26.4",
    "min_format": [104, 0],
    "max_format": [104, 0]
  }
}
```

These are alternatives for their stated targets. They are not two blocks to combine indiscriminately. In the modern schema, an integer minimum means minor zero; an integer maximum includes every minor of that major. An explicit two-integer maximum makes a narrower claim.

Legacy support affects allowed fields: support for resource formats below 65 requires the legacy declarations described by the applicable release notes. `supported_formats` is not allowed in a purely modern range. A declared range does not convert resources or prove that every release in it works.

### Version overlays and filters

An overlay is a directory whose resources are selected for a format range. For a modern-only pack with a `v104/assets/` directory, the metadata can include:

```json
{
  "pack": {
    "description": "Example with a version-specific overlay",
    "min_format": [104, 0],
    "max_format": [104, 0]
  },
  "overlays": {
    "entries": [
      {
        "directory": "v104",
        "min_format": [104, 0],
        "max_format": [104, 0]
      }
    ]
  }
}
```

Root resources remain the base; active overlays can replace their paths. Overlap and entry ordering matter. Older overlay metadata uses `formats`; do not apply that field to a modern-only declaration. For substantially different item, model, or GUI systems, separate release artifacts can be clearer than deeply overlapping overlays.

The optional `filter` metadata section blocks matching lower-pack resources using namespace/path patterns. It removes fallback availability and can affect resources outside the intended edit if its patterns are broad. Model a filter as an explicit negative dependency, with its supported syntax tied to the target release. It is not a substitute for tracking obsolete files in the authored pack.

## Asset inventory and dependency graphs

### The baseline is version-specific

There is no permanent number of textures that makes a pack complete. Establish the baseline from the exact game client resources, asset index, enabled built-in packs, installed mods, and the declared feature scope. Some Java resources live in the client archive, while separately downloaded resources such as sounds can be stored in a content-addressed asset store with logical names supplied by an index. A server archive alone is not the client art baseline.

Distinguish a registry identifier from a resource identifier. Several blocks can share one texture. A single block can use several models, textures, sprites, and renderers. Some resources are selected directly by code rather than referenced in another JSON file. A static reference walker cannot discover every consumer without knowledge of that renderer.

For an existing pack, the inventory needs both its files and its declared lower providers. For a new pack, it needs the target baseline and intended replacements. Neither a directory listing nor an automated filename difference alone captures completeness.

### Two dependency graphs

The **runtime graph** records relationships the engine resolves: blockstate → model → parent → texture variable → texture; item component → client item definition → geometry or special renderer; event → sound file; font → provider → glyph sheet; atlas → generated sprite.

The **authoring graph** records relationships in editable art: stone base → stone-hosted ores; dirt base → grass-side soil → path/farmland variants; palette → wood set → furniture patch. These relationships might not exist at runtime. Changing the source stone layer requires exporting the ore composites again even when each runtime texture is a separate file.

An asset can have both graphs. A plank texture might be referenced directly by stairs and fences while also serving as the painted base for a separate door image. A material-family edit has to account for both forms of impact.

### Coverage record

Keep machine-readable inventory data outside the runtime pack unless a recognized consumer uses it. Its format can be JSON, YAML, or a table; consistency matters more than a particular tool. A useful record includes:

| Field | Meaning |
| --- | --- |
| Logical key and resource type | Namespace, path, and consumer system; a filename alone is insufficient |
| Target profile | Edition, release, format, enabled mods/extensions, resolution artifact |
| Baseline provider | Game, mod, base pack, or optional add-on and exact version |
| Effective provider | Which selected resource wins; why it wins |
| Runtime dependencies and consumers | Parents, textures, item definitions, renderer hooks, atlases, sound events |
| Authoring family and source | Editable source document, common base, palette, export relationship |
| Pixel/geometry contract | Dimensions, frame size/count, alpha mode, UV layout, intended density |
| State | Supplied, inherited intentionally, required but absent, planned, blocked, obsolete, or unknown |
| Reachability | Active, shadowed, conditionally active, or unreferenced within the known consumer model |
| Evidence | Baseline inspected, schema checked, runtime observed, or unverified |
| Provenance | Original author, license, permitted distribution, attribution, source revision |

Example family accounting:

| Resource | Runtime relationship | Authoring relationship | Honest coverage state |
| --- | --- | --- | --- |
| `minecraft:block/stone` texture | Many cube models refer to it | Stone family master | Supplied |
| `minecraft:block/iron_ore` texture | Separate image selected by ore model | Stone master plus iron clusters | Required but absent if the ore family is in scope |
| `minecraft:block/dirt` texture | Used by dirt and some bottom faces | Soil master | Supplied |
| Grass side base and overlay | Layered model faces and tint | Soil plus grass-edge mask | Planned until both selected resources are accounted for |
| Mod's machine front | Installed mod model selects it | Metal palette plus interface language | Unknown until the mod's actual assets are inspected |

A gap can be a missing file, an unresolved reference, a missing state, an unsupported renderer, a missing language glyph, or an unfinished style family. Record those separately. A texture that exists but never wins stack resolution is not delivered coverage. A deliberately inherited vanilla texture is resolved coverage, but not newly authored coverage.

Completeness claims should state their denominator: for example, all targeted building-block families in Java release X at x32, with entities and GUI inherited. Full replacement requires an accounted disposition for every baseline category, including UI states, particles, equipment, sounds, fonts, and new release assets. Unknown resources remain unknown rather than being silently counted as complete.

## Image formats, resolution, and memory

### Runtime and source formats

Use PNG for Java textures. Export conventional 8-bit RGB or RGBA; RGBA is required when alpha carries transparency or packed material data. Preserve exact channel values in data maps. JPEG loses crisp edges and alpha; GIF/WebP/SVG are not drop-in Java texture formats. Renaming a file extension does not convert its encoding.

Editable pixel documents, layered painting files, SVG/vector masters, `.bbmodel` projects, and lossless audio masters are source artifacts. The runtime pack contains their supported exports. Preserve layers, palette identity, UV templates, and export dimensions so additions can match existing assets. A vector master can produce PNG tiers, but Minecraft does not render that SVG directly.

Use a documented color-management/export profile for color art. Avoid accidental display-profile transformations, indexed-palette surprises, or premultiplied-alpha halos. Packed normal/specular maps are numeric data and must not receive an artistic color conversion. Transparent pixels can contain RGB values that affect filtered edges; matching surrounding edge color is safer than an unrelated black or white matte.

### What x16, x32, x64, and x128 mean

The common resolution label describes the texture dimensions for a typical full block face. It does not mean every PNG has those dimensions. A chest sheet, banner, panorama face, GUI background, or animation strip follows its own layout.

For a square RGBA8 block tile without mipmaps:

| Tier | Tile dimensions | Pixels | Approximate decoded bytes | Relative to x16 |
| --- | --- | ---: | ---: | ---: |
| x16 | 16×16 | 256 | 1 KiB | 1× |
| x32 | 32×32 | 1,024 | 4 KiB | 4× |
| x64 | 64×64 | 4,096 | 16 KiB | 16× |
| x128 | 128×128 | 16,384 | 64 KiB | 64× |
| x256 | 256×256 | 65,536 | 256 KiB | 256× |
| x512 | 512×512 | 262,144 | 1 MiB | 1,024× |

These are arithmetic payload sizes, not exact GPU allocations or ZIP sizes. A complete mip chain adds roughly one third for sufficiently large textures. Atlas padding, allocation, animation frames, renderer storage, PBR layers, and duplicate resources add further costs. A compressed ZIP size is not a VRAM estimate.

Powers of two and integer scaling are useful defaults for block tiles and inherited layouts. They are not a universal rule that every GUI sprite must be padded into a square. Preserve the consumer's expected dimensions and aspect ratio. Arbitrary atlas sizes and mixed source dimensions need validation against the actual sprite loader and renderer.

Higher-resolution textures work in modern vanilla Java without an HD-texture mod. Optional client features may still require mods. A high-resolution pack can exceed hardware-dependent atlas or memory limits, especially with many mods. There is no single safe maximum resolution for every GPU and pack.

### Pixel density and sampling

A conventional block face spans 16 model/UV units. At x16, one unit corresponds to one source pixel; at x64 it corresponds to four. Increasing PNG dimensions does not require changing `[0, 0, 16, 16]` UVs to `[0, 0, 64, 64]`. Entity models and custom renderers can use different UV conventions; their template is authoritative.

Nearest-neighbor enlargement preserves pixel clusters. It does not create new designed detail. Downsampling a painted or vector source needs tier-specific cleanup of silhouettes, outlines, gaps, and text. An outline that survives at x128 can disappear or become too heavy at x16. Treat resolution tiers as related outputs with their own legibility checks, not interchangeable automatic resizes.

Mipmaps reduce distant texture detail. High-frequency noise, one-pixel transparency gaps, and thin diagonal details can disappear or shimmer. Testability depends on the selected mip level and graphics settings. Newer Java versions expose additional mipmap strategy metadata; its availability and behavior must be tied to the target release, not copied into an older pack.

## Art direction and stylistic consistency

A style contract should be concrete enough to judge an added asset without comparing it to a single screenshot. Define palette ramps, contrast range, edge treatment, cluster size, apparent light direction, material motifs, saturation, geometry density, and intended viewing distance. Record any deliberate exceptions such as smoother font rendering or native-resolution map icons.

Three useful directions have different technical consequences:

| Direction | Visual priorities | Technical implications |
| --- | --- | --- |
| Vanilla-compatible pixel art | Strong silhouettes, restrained clusters, familiar material identities | Consistent pixel density; modest geometry; strong fallback compatibility |
| Soft, decorative pixel art | Controlled warm/cool ramps, softened contrast, coordinated foliage and interiors | Family-wide palette changes; careful biome tinting; decorative item/model catalog if used |
| Comic or vector-derived HD art | Bold contour language, simplified large shapes, clean shading planes | Outline widths redesigned per tier; coherent 3D models, creatures, font, and UI |

These are design choices, not permissions to copy a named pack's artwork. A reference image can demonstrate a principle while the resulting art remains original. Screenshots can also contain shaders, add-ons, custom furniture, lighting mods, or edited presentation; they do not prove which features the base pack supplies.

### Texture craft

For pixel art, use deliberate pixel clusters and controlled transitions. Isolated noisy pixels tend to flicker at distance. Avoid mixing a single large pixel with fractional or differently scaled pixels unless the style explicitly requires it. Model UV stretching can create this inconsistency even when the PNG itself is tidy.

Material identity should survive changes in biome color and lighting. Stone, iron, wool, glass, water, and wood need distinct edge behavior and pattern language. Do not rely only on hue to distinguish ores, potion contents, or UI status. Preserve recognizable shapes and luminance differences for color-vision variation.

World textures must tile in their intended directions. A single texture preview does not reveal obvious repeated symbols across a wall. Strong dark borders create a grid; oversized isolated highlights repeat as spots. Directional grain belongs on appropriate axes. End grain and side grain should meet deliberately rather than being interchangeable rotated copies.

Baked shading should cooperate with the renderer. Heavy painted directional light can look inconsistent after random model rotation, on ceilings, or under dynamic shader lighting. PBR materials usually need restrained baked highlights. Pixel-art stylization can use painted shading intentionally, with a documented material convention.

### Variants and recognition

Variants need a common density, edge continuity, palette, and overall value range. Use meaningful variation in clusters or wear rather than global hue shifts that make one material look like several unrelated blocks. Weight rare motifs so distinctive knots or cracks do not dominate large surfaces.

Mirroring can reverse readable markings, handed forms, or directional shading. Rotation is inappropriate for arrows, words, machinery ports, and many plank patterns. Keep variants' semantic information stable. A new numbered PNG does not become a random variant until a blockstate, item selector, atlas source, or optional extension selects it.

An existing pack's style can be described through a small representative set: common stone and ore, soil/grass, planks/logs, leaves/flowers, a tool, an entity, an inventory, and text. Matching only one item is insufficient for a material-family extension. A deliberate style change belongs to the pack's stated scope rather than being hidden in one addition.

## Material families and texture relationships

### Stone and ores

In a conventional Java pack, `stone.png` and an ore's PNG are separate runtime images. Iron ore is not automatically composited over the current stone texture. A new stone texture therefore does not update ore backgrounds. The same issue applies to deepslate-hosted ores and nether-hosted resources.

Maintain editable host material and mineral layers or masks. Each exported ore composite should preserve the host's grain, scale, palette, contrast, and tile boundaries while using mineral clusters with a recognizable signature. Mineral clusters may cover or displace the host; avoid an accidental bright halo that makes the ore look pasted onto a different rock.

Stone, deepslate, netherrack, tuff, granite, and other hosts remain separate families. Related names do not prove image sharing. Polished, brick, cracked, mossy, chiseled, pillar, stair, slab, and wall forms can reuse runtime textures or use separate art. Their actual model references decide which.

For custom layered ore geometry, separate faces can share a host texture and a mineral overlay, but this changes the model and can introduce coplanar flicker, extra faces, and culling problems. It is an alternative representation with its own performance and appearance contract, not an automatic benefit of PNG transparency.

### Deposits and partial coatings

A decorated face has two inputs. The **host** supplies the exposed surface at its original coordinates. The **foreground** supplies the deposit, growth or coating, including any contact shadow and highlight. Matching the host palette alone can shift a vein, crack or grain at the boundary. Keep an independent foreground mask for each frame. Define it from the artwork before compositing. A difference image derived from the finished export would conceal accidental changes to the host.

Read the effective model first. Trace the face through its parent, texture variables, atlas, pack overlays and applicable connected-texture rules in the active profile. A particle slot or adjacent face can suggest a material without establishing the visible host. For a baked ore with no explicit host, reconcile the original face with ore tags and world-generation replacement targets. A tag that admits several rocks cannot identify the precise image by itself. Record conflicts and unresolved alternatives.

| Representation | Authoring and runtime contract | Export invariant |
| --- | --- | --- |
| Baked face | Composite the transparent artwork over the verified final host on the same pixel grid. Preserve every exposed edge and keep the host stationary across deposit frames. | The face is opaque. Every unmasked pixel equals the corresponding host pixel in all channels. |
| Runtime overlay | The model supplies the host separately for each applicable face and state. Export only the transparent foreground. | Every unmasked pixel has zero alpha. Each consuming face still binds its intended host. |

Treat each host, UV orientation and connected tile as a separate binding. Reuse a foreground when its shape and layout fit. One baked sprite cannot represent incompatible backgrounds at the same coordinates. Resolve the selection rule or flag that conflict. A changed host invalidates baked descendants even when the game never links their files. Recheck overlays against the new host too.

For example, the Java 1.21.1 crimson nylium model selects netherrack on the bottom, a separate side image and a full top. Apply the partial-coating check to exposed netherrack on the side. The bottom remains a direct reference. For a grass side overlay, the model supplies the grass side base beneath the tinted growth. Apply the same distinction to moss, vegetation, snow edges and mineral nodes.

### Dirt, grass, snow, and ground covers

A grass block typically combines different top, bottom, side-base, and side-overlay resources. The bottom can reference dirt directly, while soil already painted into the side image is a separate authoring dependency. The green portion can be tinted by the game's biome-color system. Copying one finished green texture onto every face breaks those roles.

For a conventional Java 1.21.4 grass family, the relevant images under `assets/minecraft/textures/block/` include:

| Image | Role and dependency |
| --- | --- |
| `dirt.png` | Shared soil image, including a grass block's bottom through the model |
| `grass_block_top.png` | Top-face detail that receives the configured grass tint |
| `grass_block_side.png` | Side base with its own painted soil; its pixels are not dynamically copied from `dirt.png` |
| `grass_block_side_overlay.png` | Transparent grass-edge layer selected and tinted by the corresponding model |
| `grass_block_snow.png` | Separate snowy-side artwork selected for the snowy state |

The model determines the actual combination. A pack that changes that model can change these relationships, so a filename checklist alone is insufficient.

Inspect the selected model's face references and `tintindex` values. A useful division is neutral grass detail for tintable faces, soil in an untinted base, and an alpha-cutout edge overlay where the model expects one. Dark green paint multiplied by biome tint can become too dark; bright precolored art can shift unexpectedly. Tinting affects RGB values rather than choosing an entirely new PNG.

Snowy grass states can select different side models/textures. Snow layers, full snow blocks, podzol, mycelium, dirt paths, coarse dirt, rooted dirt, and dry/moist farmland are related ground materials but not interchangeable resources. Side height, top material, and bottom references must agree with their geometry.

Grass and foliage colormaps are lookup resources, not tiled world textures. Preserve the exact layout required by the target game. Biome exceptions, special vegetation, water, redstone, and some entities use separate color logic; editing a grass colormap does not recolor every green object or every biome effect.

### Wood and constructed families

Logs separate bark from end grain. Axis-dependent blockstate rotations place the ends correctly. Wood blocks, stripped logs, stripped wood, planks, doors, trapdoors, signs, hanging signs, boats, and chests are not all generated from one plank PNG.

Stairs, slabs, fences, and fence gates often reuse plank textures through models. A plank edit can therefore update them immediately. Door sheets, item icons, entity sheets, and special-renderer resources can still require separate exports. Consistent board width, grain scale, species hue, and metal fixtures bind these outputs together.

End-grain circles should stay within the intended log edge, with a compatible border on the side texture. Horizontal logs expose UV orientation problems that vertical-only previews hide. Stripped bark should reveal a coherent species identity without making every side indistinguishable from planks.

### Plants, leaves, and alpha

Crossed-plane plants depend on alpha silhouettes and often on biome tinting. Tall plants can have separate upper and lower halves; potted plants, growth stages, hanging forms, fruiting forms, and item icons add independent consumers. Growth stages should be distinguishable without creating false silhouettes at tile edges.

Leaf textures need intentional holes and readable masses in the supported graphics modes. Additional leaf geometry can improve silhouette but increases faces and overdraw. Keep leaves, logs, saplings, leaf particles, and biome tint expectations in the same family record. A leaf PNG replacement cannot by itself enable a custom random entity or leaf-fall system.

### Fluids, glass, and technical blocks

Water and lava can use separate still and flowing sprites, animation, tinting, overlays, and hardcoded fluid geometry. Flowing sprite layouts can differ from still tiles. Alpha and shader behavior affect the result. A normal block-model JSON does not redefine fluid simulation or its meshing.

Glass must account for pane geometry, edges, internal faces, transparency, and any optional connected-texture layer. A seamless single cube texture is not enough to establish seamless panes. Ice, slime, honey, stained glass, and transparent decorative blocks can have different render behavior.

Machines and redstone-related blocks expose orientation, on/off states, top/bottom/side separation, indicator levels, and moving parts. Keep meaningful connections and state indicators legible. Block-breaking overlays, fire layers, portal surfaces, and powered states are easy omissions because they are not ordinary inventory tiles.

## Blockstates, geometry, and UV mapping

### Selection chain

A placed Java block has a registered block ID and state properties. Its blockstate resource selects models. Model geometry selects texture variables, which resolve to sprites. The resource pack can replace the selected resources but does not invent new legal state properties for an existing block.

A blockstate's `variants` maps property combinations to model applications. An array gives weighted alternatives for the same matched state. `multipart` composes applications whose conditions match, useful for connected arms such as fences. Multipart rules are additive; overlapping conditions can render several parts at once. They are not ordered alternatives like an `if/else` chain.

A conventional Java 1.21.4 blockstate for a hypothetical registered `example:carved_stone` could be:

```json
{
  "variants": {
    "": [
      {"model": "example:block/carved_stone_a", "weight": 3},
      {"model": "example:block/carved_stone_b", "y": 90, "uvlock": true, "weight": 1}
    ]
  }
}
```

Both referenced models must exist or resolve through lower providers. This example does not register that block. Replacing an existing block's blockstate must preserve coverage of its actual legal states. Weighted choices are selected for rendering, not evidence that the game creates a new persistent block subtype.

Model application rotations orient a model. `uvlock` adjusts UV orientation when that model is rotated; it does not automatically fix an incorrectly painted axis or change game-state logic. Connection behavior still comes from legal states and their selected geometry.

A conventional Java 1.21.4 oak-fence multipart definition illustrates the difference between state selection and compositing:

```json
{
  "multipart": [
    {"apply": {"model": "minecraft:block/oak_fence_post"}},
    {"when": {"north": "true"}, "apply": {"model": "minecraft:block/oak_fence_side", "uvlock": true}},
    {"when": {"east": "true"}, "apply": {"model": "minecraft:block/oak_fence_side", "y": 90, "uvlock": true}},
    {"when": {"south": "true"}, "apply": {"model": "minecraft:block/oak_fence_side", "y": 180, "uvlock": true}},
    {"when": {"west": "true"}, "apply": {"model": "minecraft:block/oak_fence_side", "y": 270, "uvlock": true}}
  ]
}
```

The post is always present. Several arms can render together. The game supplies the directional connection properties; the pack describes their appearance. Existing fence geometry can share a plank texture while the conditional assembly remains unchanged.

### Model inheritance and texture variables

A geometry file can inherit a parent and supply texture variables. For example, the following model at `assets/example/models/block/carved_stone_a.json` uses a standard full cube:

```json
{
  "parent": "minecraft:block/cube_all",
  "textures": {
    "all": "example:block/carved_stone_a"
  }
}
```

Its texture resolves to `assets/example/textures/block/carved_stone_a.png`. The parent supplies elements and face mappings. A second model can use a different image with the same parent. A child texture variable can refer to another variable, such as `"particle": "#all"`. These references must terminate in valid resources; cycles or unresolved names cannot produce a valid sprite.

Inheritance does not mean every array/object is merged recursively. Providing child `elements` replaces the inherited element collection. A child at the same path as its parent creates a cycle rather than inheriting the lower pack's same-path model. A compatibility patch that needs the lower geometry should use a separate, valid parent resource where permissions and maintenance allow.

Modern Java still accepts inline sprite IDs in model texture maps. Java 26.1 added an object form with `sprite` and optional `force_translucent`. That object form is not portable to 1.21.4. Extensions such as `loader`, root transforms, or mod-specific face data require their actual loader implementation; they are not generic vanilla fields.

### Elements, faces, and density

Conventional Java block/item geometry consists of cuboid `elements`, with `from` and `to` coordinates in sixteenths of a block. `[0,0,0]` to `[16,16,16]` is a full block. A face names a texture variable with `#`, can provide a UV rectangle, can rotate the UVs, and can request tinting or face culling.

A Java 1.21.4 partial-height geometry example is:

```json
{
  "textures": {
    "surface": "example:block/carved_stone_a",
    "particle": "#surface"
  },
  "elements": [
    {
      "from": [0, 0, 0],
      "to": [16, 8, 16],
      "faces": {
        "down": {"uv": [0, 0, 16, 16], "texture": "#surface", "cullface": "down"},
        "up": {"uv": [0, 0, 16, 16], "texture": "#surface"},
        "north": {"uv": [0, 8, 16, 16], "texture": "#surface", "cullface": "north"},
        "south": {"uv": [0, 8, 16, 16], "texture": "#surface", "cullface": "south"},
        "west": {"uv": [0, 8, 16, 16], "texture": "#surface", "cullface": "west"},
        "east": {"uv": [0, 8, 16, 16], "texture": "#surface", "cullface": "east"}
      }
    }
  ]
}
```

This supplies visual half-height geometry. It does not make the selected block's collision or selection shape half-height. Its interior top has no `cullface`, because a block above must not automatically remove that recessed visible surface. Boundary faces require culling behavior appropriate to the target block and neighboring shapes.

Use geometry for silhouette and meaningful depth; use textures for small material detail. Many tiny cuboids increase model processing, face counts, and world-rendering cost. Internal faces, overlapping coplanar faces, unnecessary back faces, and deep transparent layers waste work or cause flicker. A resource pack cannot make every custom structure performant merely by shrinking its PNGs.

UVs should preserve consistent texel density across differently sized faces. A half-height side often needs half of a tile rather than a whole tile squashed into half the height. UV mirroring is legitimate when intended; it is a defect when it reverses text, asymmetrical fittings, or material direction.

Element-rotation restrictions changed across releases. Java 1.21.4 has the older single-axis contract with angles of -45, -22.5, 0, 22.5, or 45 degrees. Its rotation object identifies the axis, angle, origin, and optional rescaling behavior. Later versions expand rotation support, including multiple axes in 1.21.11. Do not reject a modern model using an old validator or export a new unrestricted model to an old target. Exporter project mode must match Java block/item geometry, not a Bedrock entity or generic mesh format.

### Lighting, transparency, and limits

`ambientocclusion`, face orientation, tint, model shading, and engine lighting all affect perceived color. The `particle` texture supplies block-dust/breaking appearance and can remain accidentally vanilla after geometry replacement.

Render-layer behavior is version-sensitive. In older Java versions, a PNG's partial alpha does not by itself make every block translucent. Java 26.1 introduced sprite-content-based solid/cutout/translucent selection for block models. Java 26.3 removed element `shade` in favor of `shade_direction_override`. Compatibility guidance must reflect these changes rather than prescribe one global alpha workaround.

Vanilla block/item models do not provide arbitrary skeletal entity geometry, imported OBJ/glTF meshes, collision changes, animated bones, or newly emitted gameplay light. Some blocks retain hardcoded block-entity rendering in addition to normal models. Replacing their blockstate cannot remove every hardcoded visual part. Renderer-specific resources and optional client extensions have their own contracts.

## Item definitions and models

### Definition versus geometry

For Java 1.21.4 and later, an item's selected `minecraft:item_model` component points to a client item definition in `assets/<namespace>/items/<path>.json`. That definition chooses rendering behavior. Geometry still lives under `models/`. An image in `textures/item/` is not sufficient unless something references it.

A minimal definition at `assets/example/items/chisel.json` is:

```json
{
  "model": {
    "type": "minecraft:model",
    "model": "example:item/chisel"
  }
}
```

A compatible flat handheld geometry file at `assets/example/models/item/chisel.json` is:

```json
{
  "parent": "minecraft:item/handheld",
  "textures": {
    "layer0": "example:item/chisel"
  }
}
```

The image is `assets/example/textures/item/chisel.png`. `item/generated` is the usual base for flat sprites without tool-style transforms; `item/handheld` supplies different display behavior. Opaque pixels can generate edge geometry, so unintended semi-transparent fringes affect silhouette and thickness.

The definition becomes visible only when an item actually selects `example:chisel`. That consumer can be a companion mod or version-appropriate server/data configuration. The pack itself does not register a new chisel item.

### Selection and tint

Modern item definitions can select or combine models using types such as `model`, `condition`, `select`, `range_dispatch`, `composite`, and `special`. Their property names and schemas are versioned. Use cases include use animation, bow pull, compass/clock values, durability, item components, and display context. The correct representation depends on the target's supported properties.

Legacy `overrides` arrays in old item geometry are not the current selection system. A pre-1.21.4 tutorial about numeric `custom_model_data` predicates is insufficient for a modern pack. Components and custom-model-data structures also changed after the initial transition; the consuming server or mod must emit the same representation the pack expects.

Tint sources supply color to model faces/layers with corresponding tint indices. A potion bottle can have untinted glass plus tinted contents; dyeable equipment and foliage have other sources. Changing a sprite's hue is not equivalent to changing its tint source. Preserve layering and intended multiply-color behavior when extending tinted items.

Block items can reference a block model directly. Special items such as shields, banners, heads, beds, and tridents can use dedicated renderer types; their held, inventory, worn, placed, and thrown appearances need separate accounting. A successful inventory render does not prove that a thrown trident or equipped armor uses the same geometry.

### Display transforms and decorative content

Display transforms cover GUI, ground, fixed/item-frame, first-person, third-person, and other version-supported contexts. Changes in translation, rotation, scale, `gui_light`, and later item transformations affect these contexts differently. A huge decorative item can clip in hands or obscure other players even when it looks correct in an item frame.

Decorative item packs often expose variants through names or components and present them in frames or displays. This is a selection protocol, not a new block registry. The technical contract needs the base item, selector, accepted value/name, model, texture, display orientation, scale, and client requirement. Name-based CIT is an optional feature; its catalog cannot be assumed to work in vanilla merely because the files are called a resource pack.

## Animation and temporal variation

A standard animated block/item sprite is a PNG containing frames and an adjacent `.png.mcmeta`. The filename must be exact: `water.png.mcmeta`, not `water.mcmeta` or `water.png.mcmeta.txt`. GIF playback is not the animation mechanism.

For four 32×32 frames stacked vertically in `assets/example/textures/block/pulse.png`, the PNG is 32×128. This companion metadata explicitly defines its frame size and timing:

```json
{
  "animation": {
    "width": 32,
    "height": 32,
    "frametime": 4,
    "interpolate": false,
    "frames": [0, 1, {"index": 2, "time": 8}, 3]
  }
}
```

Frame indices are zero-based. Durations use game ticks; at nominal 20 ticks per second this sequence lasts 20 ticks. Do not confuse `frametime` with display refresh rate or an FPS value. Explicit dimensions must divide the sheet according to the supported frame layout, and every selected index must exist.

Interpolation blends frame images; it does not move geometry or create artist-designed in-between motion. It suits some fluid/color transitions but can blur discrete markings. The loop seam must be intentional. Frame count, frame dimensions, alpha silhouette, and color changes all affect memory and visual stability.

Atlas-based animation support does not mean every standalone entity or screen texture accepts the same animation metadata. GUI atlas sprites support animation in modern versions, while arbitrary animated entity sheets generally need a supported renderer or extension. Clock/compass and use-state item selection are also different from time-cycling PNG animation.

Random blockstate variants vary static selection; animation varies a selected resource over time. CTM/repeat patterns vary with adjacency or position. Treat these as separate axes in the inventory. Animated PBR maps need aligned frame layouts and synchronization supported by the selected shader/client implementation.

## Entities, equipment, particles, and environments

| Category | Resources and relationships to account for |
| --- | --- |
| Living entities | Base skin, UV layout, age/biome/profession variants, overlays, eyes/emission, saddles, collars, damage or special states |
| Players | Skin handling and server/player profiles differ from ordinary replaceable mob sheets; do not assume one pack PNG overrides all players |
| Block entities | Chests, beds, signs, banners, pots, shulker boxes, conduits, moving parts, and special renderer sheets |
| Equipment | Inventory item, equipped layer, inner/outer geometry where applicable, dye, trim, overlay, emissive extension, animal equipment |
| Particles | Particle definition, sprite list, generated atlas entries, and game-controlled spawn/motion |
| Environment | Sun, moon phases, clouds, rain/snow, underwater overlays, portals, panorama faces, dimension-specific resources supported by that client |
| Other surfaces | Paintings, maps and map icons, banners/patterns, enchanted glint, breaking overlays, status-effect icons, decorative atlases |

An entity texture is usually an unfolded UV sheet. Scaling its dimensions uniformly can increase detail while retaining UV layout. Repainting the head region does not change a mob's head geometry. Different species and renderers use different layouts; a single block-tile template cannot be applied to all of them.

Mirrored limbs and shared UV regions can make asymmetrical markings impossible with the existing geometry. Separate outer layers or dedicated overlays can have different alpha behavior. Invisible pixels do not necessarily remove hitboxes, shadows, or renderer features.

Equipment is separate from the held item's model. Modern Java releases use equipment-definition resources with layers selected for humanoid or other supported equipment types. Java 1.21.4 moved equipment definitions out of `models/equipment` into `equipment`. Armor trims can involve atlas palette permutations rather than one hand-painted file per combination. Keep material color, dye overlay, trim palette, and equipped image coordinates aligned.

Java particle JSON normally supplies sprite references to a registered particle type. Replacing the list does not define arbitrary new motion or spawn rules. Some particles use item/block sprites or renderer-owned resources instead of a dedicated PNG. Resource inventory must include those consumers without inventing a one-PNG-per-particle rule.

Atlases can use directory, single-sprite, filtered, unstitching, or palette-permutation sources depending on release. A runtime sprite can therefore exist without a same-named authored PNG. Conversely, a new PNG outside the selected atlas sources can remain unreachable. Avoid copying a full vanilla atlas definition into a patch when only a narrowly scoped addition is required.

Panoramas are coordinated views with edge/orientation continuity, not six arbitrary square images. Map colors, biome fog, sky behavior, weather mechanics, and gameplay light levels can be engine/data controlled. A texture-only pack must not promise control that belongs to a renderer, data pack, or mod. Core shader overrides are an unsupported internal interface and can break with engine changes.

## Sounds and music

Java sound files belong under `assets/<namespace>/sounds/` and use Ogg Vorbis encoding with `.ogg` filenames. Ogg is a container; an Opus file renamed `.ogg`, MP3, or WAV is not a valid substitute for the expected decoder contract. Keep lossless source masters outside the runtime pack.

A file reference maps to an event through `assets/<namespace>/sounds.json`. Event IDs in that file omit the namespace because the containing directory establishes it. File references should include their namespace and omit `sounds/` and `.ogg`.

Example `assets/example/sounds.json`:

```json
{
  "ui.chime": {
    "replace": true,
    "subtitle": "subtitles.example.ui_chime",
    "sounds": [
      {
        "name": "example:ui/chime_a",
        "volume": 0.8,
        "pitch": 1.0,
        "weight": 3
      },
      {
        "name": "example:ui/chime_b",
        "volume": 0.8,
        "pitch": 1.0,
        "weight": 1
      }
    ]
  }
}
```

This defines weighted choices, not two simultaneous layers. It requires `sounds/ui/chime_a.ogg`, `sounds/ui/chime_b.ogg`, and a translation for the subtitle key. It also requires a consumer that plays `example:ui.chime`; the resource declaration alone does not choose when the game plays it.

For replacing an existing event, use its exact namespace/event key. Without `replace: true`, lower-priority sound choices can remain in the merged event and play intermittently. Replacing a same-path `.ogg` changes that file for all events referencing it. Referencing another sound event is supported by event-type sound entries, with different resolution from file entries; cycles are invalid dependencies.

Use mono for positional effects that need attenuation and direction. Stereo is suitable for non-positional music or ambience when intended. Long tracks can use `stream` to avoid loading the entire decoded track as a short effect. `preload`, attenuation distance, weight, pitch, and volume have distinct meanings; none replaces a correct consumer sound category or playback trigger.

Maintain consistent perceived loudness, headroom, noise floor, and transient strength across families. Do not normalize every short effect to a harsh maximum peak. Long silence at the start affects responsiveness; loop seams and audible clicks need deliberate treatment. Respect music/sound sliders and subtitle meaning. A pack cannot fix a missing playback trigger through louder audio.

Music, discs, ambient loops, footsteps, breaking sounds, entity voices, and UI feedback have different triggers and reuse patterns. A resource replacement can affect several contexts. Added music selection or a new disc can require game data or code; that integration belongs to its owning system.

## Fonts, glyphs, and translations

### Font resources and providers

Java font definitions live under `assets/<namespace>/font/` and contain a `providers` list. A text component can select a namespaced font. The normal game font has its own existing provider chain; replacing its coverage indiscriminately can remove non-Latin text or symbols.

| Provider | Technical role |
| --- | --- |
| `bitmap` | Maps a rectangular PNG glyph grid to Unicode code points |
| `ttf` | Rasterizes a TrueType font with configured size, shifts, and sampling |
| `space` | Supplies explicit advances without visible glyph images |
| `reference` | Includes another font resource, subject to that version's filtering semantics |
| `unihex` | Supplies glyph data from the supported Unifont HEX archive format |

Provider availability and optional fields are version-sensitive. Historical `legacy_unicode` examples are not current universal guidance. Provider lookup order determines which eligible glyph wins; inherited and higher-pack providers can combine. Never infer that replacing one font JSON necessarily erases every lower glyph.

A small custom icon font at `assets/example/font/icons.json` can be:

```json
{
  "providers": [
    {
      "type": "bitmap",
      "file": "example:font/icons.png",
      "height": 8,
      "ascent": 7,
      "chars": ["\ue000\ue001"]
    }
  ]
}
```

For two 8×8 cells in one row, the source sheet is `assets/example/textures/font/icons.png`, 16×8 pixels. The two Unicode private-use code points select those cells when the text uses `example:icons`. The icon sheet being present does not cause ordinary text to select this font.

`height` controls rendered glyph scale; `ascent` controls placement relative to the baseline. They are not both raw sheet dimensions. Grid rows need consistent cell counts and dimensions; supplementary code points must be handled as Unicode characters rather than arbitrary UTF-16 halves. Empty cells and transparent margins influence glyph interpretation and spacing.

Private-use characters are not globally unclaimed across servers and packs. Keep an allocation table with font ID, code point, meaning, advance, image, and owner. A dedicated font namespace reduces conflicts. Font-image UI tricks still depend on text placement and consumer behavior; they do not create native buttons or accessible semantic controls.

TTF configuration needs readable rasterization at actual GUI scales, sensible advances, baseline alignment, and permitted font embedding. Oversampling and large glyph coverage can increase loading and memory costs. Bold, italic, shadow, obfuscated text, high-contrast settings, and fallback languages can expose different results from a plain alphabet preview.

### Localization and accessibility

Language resources under `lang/<locale>.json` map keys to strings. Preserve format placeholders and their positional meaning, escaping, and Unicode content. Arbitrary HTML is not the styling system. Changes to translation text do not modify every hardcoded string or every renderer-owned label.

A language entry and its glyph coverage are separate dependencies. A translated string is unfinished if its characters are absent from the effective font. Keep fallback for accented letters, non-Latin scripts, symbols, and user-generated names. Subtitles must retain understandable sound meaning, not decorative labels.

Text color can multiply bitmap glyph color, changing multicolored icons. Baseline, advance, wrapping width, and shadow can also change the result. Preserve legible numeric values, warnings, item counts, key prompts, and enchantment/status text. Some recent releases protect selected language keys from pack replacement; check the target's technical notes before promising arbitrary menu renaming.

## UI and interface styling

Java interface resources include standalone screens, container backgrounds, atlas sprites, icons, overlays, and font-rendered content. Modern releases split many older sheets into individual GUI sprites under `textures/gui/sprites/`. A texture at an old path can remain unused while the screen renders newer sprites correctly from fallback.

The consumer defines screen layout, clickable regions, slot positions, progress values, and scaling calls. Repainting a slot or moving it inside a PNG does not move the actual inventory slot. A pack can restyle supported visuals; adding an interactive control or reflowing every screen generally needs code or a platform-specific UI system.

### Logical size and nine-slicing

Image resolution and on-screen GUI size are separate. A 40×40 PNG can represent a logical 20×20 sprite at double density. GUI scale, operating-system scaling, window size, and text scale affect presentation independently of the pack's x32 or x64 block tier.

Modern Java GUI sprites can define stretch, tile, or nine-slice behavior in the sprite's `.png.mcmeta`. A logical 20×20 panel with a three-unit border can use:

```json
{
  "gui": {
    "scaling": {
      "type": "nine_slice",
      "width": 20,
      "height": 20,
      "border": {"left": 3, "top": 3, "right": 3, "bottom": 3}
    }
  }
}
```

The width, height, and borders describe the sprite's logical scaling contract. All borders must leave a valid interior. Corners retain their intended size while edges and center tile according to the schema. `stretch` scales the whole sprite; `tile` repeats a logical tile. Later fields such as `stretch_inner` must be checked against the selected release.

A nine-slice image should have repeatable edge/center patterns, corners that meet those edges, and border contrast that survives every supported size. Merely exporting a higher-resolution PNG does not correct a wrong logical border. Background images drawn by fixed screen code may have an entirely different size/UV contract.

### State coverage

A coherent interface family includes normal, hovered, keyboard-focused, pressed/selected, disabled, and warning/error states wherever the game uses distinct resources. Inventory slots, recipe-book indicators, progress bars, scrollbars, tabs, checkboxes, tooltips, toast panels, boss bars, HUD icons, crosshair, hotbar, and accessibility resources each need accounting.

Do not make inactive controls indistinguishable from active controls. Maintain contrast against the actual screen background, including translucent backgrounds over bright and dark worlds. Preserve hit-target recognition, keyboard-focus cues, heart/armor/food distinction, selected-slot visibility, and item-count legibility. Pack-specific ornaments must not hide warnings or critical state.

Progress bars often expose partial UV regions or separate foreground sprites. Their empty/full endpoints and intermediate widths matter. Crosshairs can use renderer blending that changes apparent color; a white PNG preview is not an authoritative in-game result. Panoramas and loading/menu branding should follow the same style contract without confusing official branding or altering unsupported layout assumptions.

## Optional client features and material maps

### Feature requirements

A resource pack can include extension files that vanilla ignores. Those files do not install the implementation. Record feature support at the implementation, version, loader, game-release, and configuration level.

| Feature | Additional contract |
| --- | --- |
| Connected textures and transitions | CTM implementation, matching rules, tile arrangement, connection semantics, priority |
| Name/component-selected custom items | CIT or equivalent implementation and its exact matching grammar |
| Random entities | Variant rules, entity/biome/name conditions, supported renderer coverage |
| Custom entity geometry/animation | CEM or equivalent implementation, model/bone names, expression support, dependencies |
| Emissive textures | Implementation-specific suffix/metadata and supported resource categories |
| Custom sky, lightmaps, conditional GUI | Feature-specific renderer and supported paths/properties |
| PBR | Shader loader, shader pack, material encoding/version, supported channels |

Alternative implementations are not automatically drop-in replacements for every feature. For example, a connected-texture implementation can support block emissive textures while not providing custom entity geometry. A renderer supporting CEM can require a separate entity-texture component. An archived implementation should not be assumed to support the current game release.

### CTM, CIT, and entity extensions

Connected textures choose tiles based on adjacency or other matching rules. Full eight-neighbor CTM commonly uses 47 tiles; compact CTM uses five; overlay transitions and repeat/random methods use their own layouts. Tile numbering encodes cases, so generating 47 unrelated images does not produce a valid connection set. Inner corners, exposed edges, isolated blocks, and transitions need the correct mapping.

Connection can mean the same block, same state, or same texture. Those are different tests. Model-face orientation, allowed faces, biome restrictions, tile weights, and rule ordering can change matching. CTM is not the same as vanilla fence multipart geometry, and a connected texture does not alter collisions or block-state connections.

CIT can match item properties and replace item textures/models, with rules often stored under an implementation's `optifine/cit` compatibility path. Version changes in item components and matching syntax are material. State the actual trigger rather than assuming any renamed item receives a model. A named decorative catalog needs a mapping from every public selector to an existing supported item and resource set.

CEM resources can replace renderer-specific entity parts and animations through a mod. Bone/part names, expression variables, texture dimensions, and format support belong to that implementation. A generic `.bbmodel` export is not a loadable CEM artifact. Vanilla entity-sheet replacements remain a useful fallback where the enhanced geometry is optional.

Emissive appearance means a surface can look bright independently of normal shading. It does not necessarily illuminate neighbors, alter gameplay light, prevent mob spawning, or supply dynamic light. Distinguish those outcomes in the feature contract.

### Java shader materials

A material pack supplies color and supplemental data; a shader pack interprets them. Conventional Java shader material files often use `_n` and `_s` suffixes, but their channels have meaning only under the selected encoding. LabPBR and older conventions are not interchangeable. Do not export generic roughness/metallic maps into arbitrary channels and call the result compatible.

For LabPBR 1.3, the key channel contract is:

| Image | Channel meaning |
| --- | --- |
| `_n` | Red/green encode DirectX-oriented normal X/Y; blue stores material occlusion; alpha stores height |
| `_s` | Red stores perceptual smoothness; green encodes reflectance or metal categories; blue encodes porosity/subsurface ranges; alpha encodes emission |

This is a compact orientation guide, not a replacement for the exact numeric encoding. Some channels use reserved ranges and discontinuities; alpha 255 in the specular map is not simply maximum emission. Retain the specification's exact transforms and reserved values. Shader support for height/POM, scattering, occlusion, emission, and predefined metals can vary even when the pack recognizes LabPBR.

Data maps need matched dimensions, UV correspondence, meaningful defaults, correct normal orientation, and synchronized animations where supported. Downsampling normals requires appropriate vector handling; a simple color blur can change their meaning. Height/POM describes apparent relief within a surface; it does not supply true block geometry or collision. Maintain a usable color-only result when shader features are declared optional.

Core shader overrides inside a Java resource pack are distinct from supported shader-loader packs. Treat them as target-specific internal modifications with a high migration cost. GLSL language knowledge and renderer interface knowledge are additional requirements; neither is implied by resource JSON competence.

## Bedrock resource packs

Bedrock requires its own technical profile. Java paths such as `models/block`, `blockstates`, `items/<id>.json`, and `pack.mcmeta` do not become Bedrock resources by being zipped as `.mcpack`.

### Manifest and package identity

A common Bedrock resource pack uses `manifest.json` at the package root, a header UUID, a different resource-module UUID, version arrays, and a minimum engine version. For an ordinary format-version-2 manifest:

```json
{
  "format_version": 2,
  "header": {
    "name": "Example resources",
    "description": "An independently authored resource pack",
    "uuid": "3e15e9d8-6fd5-49c7-b076-4092934a4379",
    "version": [1, 0, 0],
    "min_engine_version": [1, 21, 0]
  },
  "modules": [
    {
      "type": "resources",
      "uuid": "08b1064c-9bbf-4b9d-9f48-516334315b25",
      "version": [1, 0, 0]
    }
  ]
}
```

The UUIDs are example identities, not reusable production IDs. A new independent pack needs distinct IDs; an update normally retains its pack identity and increments its version. The minimum engine version is a compatibility declaration, not a request that the engine auto-convert old content. Use a newer manifest schema only when the target supports it.

UUID/version dependencies can connect resource and behavior packs. Which pack declares a dependency depends on the integration. A resource-only retexture can exist without a behavior pack; new behaviors, registrations, and scripting have separate ownership. Platform import, world activation, global resources, and pack-stack rules must match the actual deployment environment.

A `.mcpack` is an importable packaged pack with its manifest at the correct root. `.mcaddon` can bundle related packs. The extension alone does not validate content. Marketplace publication has separate account, content, and platform requirements from local pack import.

### Resource categories and dependency chains

| Category | Typical Bedrock contract |
| --- | --- |
| Block textures | `textures/blocks/`, texture names in `textures/terrain_texture.json`, applicable `blocks.json` or behavior-block material references |
| Item textures | `textures/items/`, names/catalog entries in `textures/item_texture.json`, selected by item definitions |
| Animated atlas textures | `textures/flipbook_textures.json` plus the appropriate texture atlas/sprite reference |
| Entities | Client entity definitions, `models/entity/`, textures, render controllers, animations, and animation controllers |
| Sounds | Sound files, sound definitions, and entity/block/music selection catalogs |
| Text | `texts/` locale files and language declarations; not Java's `lang/*.json` contract |
| UI | Bedrock UI definitions and textures, with platform/input-specific dependencies |
| Materials | `.texture_set.json` resources and renderer capability declarations where supported |

Bedrock resource resolution can operate by identifier, file path, or mergeable catalog entry. Two differently named entity files with the same identifier can conflict. Copying a whole vanilla catalog into an add-on can override unrelated content; a focused entry-level extension is usually more compatible where the catalog supports it.

A simple terrain catalog illustrating a texture-name-to-image mapping is:

```json
{
  "resource_pack_name": "example_resources",
  "texture_name": "atlas.terrain",
  "texture_data": {
    "example_carved_stone": {
      "textures": "textures/blocks/example_carved_stone"
    }
  }
}
```

This maps a texture name; it does not itself register or attach a block. The consuming block/material definition must select `example_carved_stone`. Bedrock built-in naming can differ from Java's even for the same visible block. Use the exact release's sample pack instead of mechanically translating filenames.

Entity geometry can use bones and animation systems absent from vanilla Java block models. Material/render-controller selection controls texture use and alpha behavior. Molang expressions can select animations, textures, or other values within supported systems; they are not JavaScript. Arbitrary Java blockstate JSON is not a substitute for these contracts.

### Bedrock PBR and platform behavior

Bedrock texture sets declare color plus supported material layers through `minecraft:texture_set`. Normal and height map inputs are alternative surface representations where the schema requires it. MER packs metalness, emission, and roughness into red, green, and blue; MERS adds subsurface data in the supported fourth channel. This packing is different from Java LabPBR.

Vibrant Visuals packs use the supported `pbr` capability and an appropriate engine minimum; the inspected documentation requires at least 1.21.120 for that capability. RTX/raytraced support is a distinct graphics/platform claim. Texture-set schemas, item height-map limitations, atmosphere, lighting, water, and color-grading resources must follow the selected engine/graphics mode's definitions.

A color-only fallback still needs usable albedo and alpha. Additional channels are numeric material data and should not be treated as decorative images. A pack that imports successfully can still render differently on touch, controller, desktop, classic graphics, Vibrant Visuals, and ray-tracing configurations. Record which profiles are actually supported.

## Extending packs and supporting mods

An extension has two compatibility targets: the game/client profile and the base pack's visual/resource interface. The base's selected resolution, names, model parents, texture variables, fonts, item selectors, and atlas behavior can be dependencies even if its download has the same public title across versions.

A small higher-priority patch is generally easier to maintain than a full copied base pack. It should contain the resources required by its declared change and the dependencies it owns. More copied vanilla or base resources increase conflict surface and can conceal future upstream fixes. This preference does not override licensing or an engine's need for a complete replacement resource.

For each modification, distinguish these technical cases:

| Case | Consequence |
| --- | --- |
| Replace an image at the same effective path | Existing references keep working; all consumers of that image change |
| Replace a model's texture assignments | Geometry can remain inherited; parent and texture-variable dependencies remain |
| Replace a full model or blockstate | Legal states, transforms, tint, particle texture, culling, and lower-pack customizations need accounting |
| Add an unreferenced image/model | No visible change until a supported consumer selects it |
| Add mod resources | Only relevant when the installed mod/version provides the matching consumers |
| Add an extension feature | Requires its implementation and a declared fallback or required profile |
| Replace family source art | Separate exported composites must be regenerated to retain consistency |

A mod patch uses the installed mod's actual namespaces and assets. Similar block names across mods do not imply shared resource IDs. Loader-specific custom models, renderer code, texture stitching, conditional resources, or generated assets can change what a patch may override. The mod's source/resources or documented renderer contract establishes this boundary.

Generated assets also need provenance: whether a resource came from the pack's authored exports, the mod's build, or the renderer at load time. Do not edit a mod archive in place to deliver a normal resource patch. Companion code changes belong to mod development and its language conventions.

Mixed resolution can be intentional: native UI icons with x64 blocks, a separate high-resolution font, or a mod patch limited by its entity UV sheet. Explain exceptions by category. Accidental x16 fallbacks inside a claimed complete x128 world set should remain visible inventory gaps rather than being excused as performance choices after the fact.

## Version migration and compatibility

The author's pack version, Minecraft release, Java resource format, Bedrock schema version, base-pack version, and optional feature implementation version are separate values. Keep a compatibility matrix instead of using a filename such as `latest.zip` as the entire specification.

Important Java boundaries include:

| Milestone | Resource consequence |
| --- | --- |
| 1.20-era font changes | `unihex` and `reference` providers replace older assumptions about Unicode coverage |
| 1.20.2 GUI changes | Many sheet resources become individual sprites; GUI scaling metadata and atlas animation matter |
| 1.21.4, resource format 46 | Client item definitions select geometry; old `overrides` are replaced; equipment and several GUI paths change |
| 1.21.9 | Major/minor formats and modern min/max metadata replace the earlier declaration model, with legacy-range exceptions |
| 26.1 | Block sprite alpha can select render passes; texture material objects and additional item transformations become available |
| 26.3 | Element shading metadata changes; renderer internals and core shader interfaces also change |
| 26.4, resource format 104.0 | Additional assets and protected language keys illustrate why metadata-only updates are insufficient |

This table highlights migrations; it is not an exhaustive pack-format registry. Intermediate patch releases and snapshots can still change relevant contracts. Changing only `pack.mcmeta` suppresses a warning at most; it does not rename missing assets or translate an item selector schema.

The technical comparison between releases needs to account for added/removed/renamed paths, changed JSON schemas, default model parents, new legal states, special renderers, texture layouts, GUI states, equipment layers, sound events, language/glyph requirements, and atlas-generation changes. Compare the effective baseline as well as changelog entries: some naming and layout details are clearest in the actual assets.

Use overlays where a common base plus a small version-specific resource set is clear and testable. Use separate artifacts when several incompatible systems diverge. Declare only ranges for which the schema and runtime behavior are understood. A base pack's compatibility statement does not automatically cover a third-party add-on.

## Technical validity and diagnosis

This section defines evidence of correctness. It does not prescribe a production workflow or claim that a reference document has executed a pack in Minecraft.

### Static validity

A technically coherent pack has valid root metadata, strict JSON where required, recognized file encodings, exact case-sensitive resource paths, and no unintended duplicate ZIP entries. Unsupported comments/trailing commas and hidden `.txt` extensions are common defects. Authoring manifests or design notes should not masquerade as engine-consumed JSON.

Reference checks need parent/texture-variable cycle detection, unresolved IDs, legal blockstate coverage, selected item-definition branches, required special-renderer resources, atlas reachability, and extension rule dependencies. A whole-file schema check cannot prove semantic reachability or cross-pack resolution.

Images need meaningful dimensions, frame divisibility, correct alpha, consistent UV layouts, and expected data-map channels. Audio needs a decodable codec, channel count, reasonable duration, and existing event references. Fonts need supported providers, valid grid dimensions, coherent metrics, glyph allocation, and translation coverage. Every external dependency needs a named provider and supported revision.

### Runtime evidence

A runtime compatibility claim concerns the exact pack stack and client profile. Useful evidence includes successful reload without relevant resource warnings and correct rendering of each affected state/context. No static JSON parser can establish this by itself.

Representative contexts include block neighbors and orientations; dry/wet or powered states; biome tint differences; distant mipmaps; fast/fancy graphics where supported; inventory/held/dropped/placed/worn item forms; entity variants; animated resources; sound/subtitle playback; font fallback; GUI scale, aspect ratio, language, and input focus states. Optional renderer features require both the enhanced profile and any advertised fallback profile.

The resource reload log can identify missing models, unresolved variables, invalid providers, atlas stitching failures, bad animation frames, and sound loading failures. A debug atlas dump, where available for that release, helps distinguish incorrect image art from incorrect atlas selection. Editor previews cannot emulate every game renderer, tint handler, or stack merge.

### Failure signatures

| Observed problem | Likely technical causes to distinguish |
| --- | --- |
| Pack does not appear | Wrong ZIP root, unreadable metadata, hidden filename extension, wrong edition |
| Correct art never appears | Wrong namespace/path, higher override, unselected model, removed path, missing consumer |
| Checkerboard or invisible model | Missing sprite/model, unresolved variable, parent cycle, invalid geometry or atlas source |
| Ore background clashes with stone | Separate baked ore composite was not updated from the host family |
| Grass looks too dark or wrong color | Precolored image multiplied by tint, wrong face tint index, wrong colormap/profile |
| Faces disappear beside neighbors | Incorrect `cullface`, game occlusion assumptions, unsupported geometry/culling combination |
| Transparent block stays solid or looks wrong | Version/render-layer contract, alpha encoding, forced translucency, shader difference |
| Animation shows a strip or wrong frame | Missing `.png.mcmeta`, incorrect frame size/index, unsupported texture consumer |
| Sound sometimes remains vanilla | Merged event choices without intended replacement, shared file references, stack precedence |
| Positional sound has no distance effect | Stereo audio or incorrect playback/event configuration |
| Text becomes squares or clips | Missing glyph/provider, removed fallback, metrics/advance mismatch, code-point conflict |
| UI borders distort | Wrong logical nine-slice size/border, wrong target sprite, fixed-layout background assumptions |
| High-resolution pack fails to load | Atlas dimensions, memory budget, too many frames/maps, invalid image; not necessarily ZIP size |
| Optional art works only in screenshots | Undeclared shader/mod/add-on, different graphics profile, or incompatible extension version |

Coverage is complete only to its declared scope and evidence level. A static-only review can establish many resource contracts, but it must not be reported as a successful runtime test.

## Artifact identity, permissions, and distribution

Use explicit artifact names and metadata for game range, pack release, resolution, and optional profile. The pack author's release version should change when delivered resources or compatibility behavior change. Record which base-pack versions a patch targets and which resources are intentionally inherited.

A public runtime artifact should contain the required exports, metadata, icon, license/attribution, and user-facing compatibility information. Editable sources can be a separate deliverable with their own license. Exclude machine-specific paths, editor caches, research copies, credentials, and unrelated base-game or third-party assets. Reproducible export relationships help maintain future additions without redistributing every source file.

Creator-owned packs, fonts, sound recordings, models, and shader materials have independent licenses. Download access, payment, personal editing permission, and screenshot/video permission do not automatically grant permission to redistribute altered packs, extracted art, mod patches, or source masters. A patch can still contain protected modified art even when it is small. Keep permissions specific to the asset and intended distribution.

Do not ship entire vanilla client archives or claim official affiliation. Names, previews, and descriptions should represent the supported scope honestly. Technical support for a format does not itself settle rights to its content. Platform submission and current Minecraft usage terms need their own release-time verification.

For Java server-provided packs, hosting and the server's resource-pack configuration are separate from the pack's internal resource structure. A download must return the actual supported ZIP, not an HTML landing page. The advertised digest, including SHA-1 where the server contract uses it, must match the exact bytes delivered. Multi-pack server protocols, required-pack settings, size limits, cache behavior, and URLs are version-specific. A server-sent pack cannot install a missing client mod or bypass a client's unsupported renderer.

CurseForge and similar distribution catalogs classify resource packs separately from mods and modpacks. File-level game versions, resolution/profile, dependency descriptions, changelog, and installation order must agree with the artifact. A project's public description is not proof that every historical file supports the current release. Publishing, uploading, and account operations belong to the future delivery workflow rather than this technical reference.

## Technical lookup locations

Use the selected release's technical notes and assets for exact paths and schemas. These are operational entry points, not substitutes for the contracts above:

| Need | Location |
| --- | --- |
| Game-release technical changes | [Minecraft release news](https://www.minecraft.net/en-us/articles); the target release article's resource-pack section and the intervening snapshots |
| Anchored modern pack changes | [Java 1.21.9](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-9), [Java 26.1](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-1), [Java 26.3](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-3), [Java 26.4](https://www.minecraft.net/en-us/article/minecraft-java-edition-26-4) |
| Item-definition transition | [Java 1.21.4 technical notes](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-4) |
| Current game-resource baseline | Installed target client's resources, version metadata and asset index; corresponding mod resources for mod patches |
| Java resource mechanics in a modded context | [Versioned NeoForge resource documentation](https://docs.neoforged.net/docs/resources/client/models/), with vanilla and extension fields distinguished; [Fabric sound resources](https://docs.fabricmc.net/develop/sounds/custom) |
| Modeling/export contracts | [Blockbench formats](https://www.blockbench.net/wiki/blockbench/formats/) and [Minecraft style conventions](https://www.blockbench.net/wiki/guides/minecraft-style-guide/) |
| Optional feature file grammar | [OptiFine maintained format documents](https://github.com/sp614x/optifine/tree/master/OptiFineDoc/doc); the actual alternative implementation's documentation and release support |
| Java shader material encoding | [LabPBR specification](https://shaderlabs.org/wiki/LabPBR_Material_Standard), [implementation requirements](https://shaderlabs.org/wiki/LabPBR_Implementation_Requirements), and [Iris material conventions](https://shaders.properties/current/how-to/pbr_standards/) |
| Bedrock schemas and vanilla resource examples | [Creator documentation](https://learn.microsoft.com/en-us/minecraft/creator/), [official sample packs](https://github.com/Mojang/bedrock-samples), and [Bedrock schemas](https://github.com/Mojang/bedrock-schemas); select a matching release rather than assuming the default branch matches |
| Bedrock materials | [Texture-set reference](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/texturesetsreference/texturesetsconcepts/texturesetsintroduction) and [Vibrant Visuals pack contract](https://learn.microsoft.com/en-us/minecraft/creator/documents/vibrantvisuals/vvresourcepacks) |
| Broad terminology and navigation | [Minecraft Wiki](https://minecraft.wiki/); reconcile community examples with primary release evidence and the target assets |
| Content-use conditions | [Minecraft usage guidelines](https://www.minecraft.net/en-us/usage-guidelines), [EULA](https://www.minecraft.net/en-us/eula), and each asset creator's current terms |

For extension features, the implementation's actual parser and versioned examples can resolve gaps in prose documentation. For vanilla behavior not fully documented, inspect the target game's resources and relevant implementation through an appropriate development environment. Mark uncertain or unobserved behavior explicitly; do not silently substitute a tutorial from another release.
