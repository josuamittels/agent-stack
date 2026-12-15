# {{mod}} developer reference

[Pack index](../README.md) · [Archives](../archives.md) · [Configuration](../config.md) · [Pack resolution](../pack-resolution.md)

## Identity and builds

| Mod ID | Version | SHA-256 | Archive chain | Game and loader | Side and status | Evidence |
| --- | --- | --- | --- | --- | --- | --- |

## Source access

<!-- Link verified source files beside implementation claims throughout this page. Identify original versus reconstructed symbols and gaps. -->
| Build and origin | Manifest and source links | Tool and mappings | Coverage or reason unavailable |
| --- | --- | --- | --- |

## Purpose and behavior

<!-- Explain the user-visible change, an end-to-end operation, preconditions, inputs, state transitions, formulas, units, timing, outputs, failure paths and differences from vanilla. -->

## Dependencies and development setup

<!-- Give verified repository and artifact coordinates, API versus implementation dependency, loader metadata, mappings, toolchain, version bounds, optional guards and license constraints from the artifact. -->

| Dependency or bridge | Game and loader target | Development coordinates and scope | Production descriptor and version range | Installed resolution | Missing-provider behavior |
| --- | --- | --- | --- | --- | --- |

## Architecture and lifecycle

<!-- Trace initialization, registries, callbacks, ticks, reloads and shutdown. Explain ownership, side, threading, ordering and cancellation. -->
| Phase | Entrypoint or symbol | Trigger | State read or written | Next call and evidence |
| --- | --- | --- | --- | --- |

## Vanilla changes and mod interactions

| Target and owner | Hook, mixin or access change | Condition and order | Original and effective behavior | Compatibility risk and evidence |
| --- | --- | --- | --- | --- |

## State and persistence

<!-- Describe components, inventories, capabilities, storage ownership, codecs, NBT or other schemas, defaults, validation, save boundaries, migration and removal effects. -->

## Networking and client behavior

<!-- Cover authority, packet IDs, direction, payload fields, protocol compatibility, validation, synchronization, menus, key bindings, rendering and dedicated-server restrictions. -->

## Registry catalog

<!-- Include every item, block, entity, effect, fluid, machine and other registered object, including conditional and foreign-namespace entries. -->
| Registry | Namespaced ID | Implementation | Properties and defaults | Acquisition, use and drops | Conditions and evidence |
| --- | --- | --- | --- | --- | --- |

## Tags and interoperability

<!-- Include tags the mod reads as well as tags it supplies. Trace nested membership, replacement, exclusions and interactions with other providers. -->
| Registry and tag ID | Contributors and effective members | Code or data consumer | Behavior with and without membership | Extension example and evidence |
| --- | --- | --- | --- | --- |

## Recipes, loot and progression

| Type and ID | Serializer or schema | Inputs, counts or members | Outputs, probabilities and costs | Unlocks and conditions | Effective definition and source |
| --- | --- | --- | --- | --- | --- |

## World generation

| Dimension, biome and ID | Feature, structure or modifier | Placement, height, rarity and exclusions | Generation stage and existing worlds | Conditions and source |
| --- | --- | --- | --- | --- |

## Assets and data files

<!-- Trace model inheritance and renderer lookups to texture paths. Include animation, atlas, sound, shader, language, UI and remaining data entries. Cite original archive entries and effective instance paths in place. Account for generated or missing resources. -->
| Resource ID and kind | Archive entry | Consumer and reference chain | Effective path or provider | Override and evidence |
| --- | --- | --- | --- | --- |

## Configuration

| File and key | Scope and side | Type, units and bounds | Default | Configured and effective | Consumer and effect | Apply phase |
| --- | --- | --- | --- | --- | --- | --- |

## Pack overrides

| Target | Shipped behavior | Ordered script, pack or config changes | Result by profile | Evidence and impact |
| --- | --- | --- | --- | --- |

## Integration options

<!-- Start from developer goals. Distinguish built-in support from a separate add-on. Identify when a data file suffices and when a script or compiled hook is necessary. -->
| Goal | Supported route | Required mod or bridge | File or entrypoint | Limitations and evidence |
| --- | --- | --- | --- | --- |

## Extension contracts

<!-- Distinguish public APIs, events, services, data packs, commands and scripting hooks from unstable internals. Include unsupported assumptions and alternatives. -->
| Extension point | Qualified signature or data schema | Registration phase, side and thread | Preconditions and return contract | Errors, stability and evidence |
| --- | --- | --- | --- | --- |

## Integration walkthrough

<!-- Show a minimal version-matched extension with file locations, imports, dependency guards, registration, example inputs and expected effects. For data-driven hooks give the exact resource path, required and optional fields, defaults, add or replacement semantics, reload steps and a way to undo the change. Label unexecuted examples. If no verified hook exists, explain the limit. -->

## Testing and troubleshooting

| Scenario and setup | Steps | Expected result | Observed result or pending check | Diagnostics and recovery |
| --- | --- | --- | --- | --- |

## Sources and gaps

<!-- Identify local descriptors, symbols, tool and mapping versions. Record online review status, conflicts, inaccessible evidence and unresolved behavior. -->
| Claim or catalog range | Local locator | External URL, revision and access date | Verification outcome and limitations |
| --- | --- | --- | --- |
