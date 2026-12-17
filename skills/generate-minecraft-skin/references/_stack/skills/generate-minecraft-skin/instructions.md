---
name: generate-minecraft-skin
description: "Turn an idea, character description, picture or existing skin into an importable Minecraft player skin PNG for a specific edition, model and layer choice."
version: "0.4.0"
created: "2026-12-15"
updated: "2026-12-17"
author:
  - "Josua Mittelstaedt"
references:
  - "Mojang Studios"
  - "Minecraft Wiki"
  - "MC Toolkit"
type: "skill"
status: "experimental"
---

# Generate Minecraft Skin

## Scope

Create a player skin and an inline three-angle 3D preview for the user to judge. For resource-pack assets use `generate-minecraft-textures`.

### Boundaries

A second layer adds raised pixels on fixed boxes. A skin cannot add geometry, animation or an account cape. Never upload the reference or change an account as part of generation.

## Inputs

Use the supplied idea or inspect the reference at full size. Carry forward edition, release, device, model, layer preference, resolution, cape request and destination. Recover a missing attachment or ask for a description if it was the only input.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for import instructions and verification notes.

### 1. Choose the import target

Default to current Java, classic arms, 64×64, layered, without a cape. Keep an existing skin's known target. Treat “flat” or “no 3D” as base only. For both variants export distinct files and flatten visible details into the flat base. Resolve conflicts before drawing. Never silently discard requested asymmetry, resolution or layers.

| Target | Canvas and restrictions |
| --- | --- |
| Java releases 1.0–1.7.x | 64×32 classic. The game mirrors right limbs. Only the head has an outer layer. Use binary alpha. |
| Java 1.8.x | 64×64 classic or slim. Independent limbs and all outer regions. Use binary alpha. |
| Java 1.9+ | Same layout. Partial overlay alpha is available. |
| Current Bedrock on devices with custom PNG import | Use 64×64 or requested 128×128 at double scale. Use 64×32 only for explicitly requested legacy classic layout. Prefer binary alpha. |

Check [skin history](https://minecraft.wiki/w/Skin) and [import instructions](https://www.minecraft.net/en-us/article/what-is-minecraft-skin) for unusual versions or platforms. Verify snapshots, historical Bedrock, console restrictions and custom loaders individually. Report unsupported or unverified targets explicitly. Offer a compatible fallback and get agreement if it changes a requirement.

### 2. Translate the concept

Read [Pixel Art](../../guidelines/aesthetics/pixel-art.md) before drawing. Apply its cluster and color guidance to the reference, then use its Minecraft skin section to check the face, sleeve width and raised details on the chosen model.

Identify the defining silhouette, palette and recognizable details. Assign each to a face before drawing. For example, wrap a scarf around the torso sides and continue its tails down the back. Infer unseen surfaces from adjacent materials. Preserve intentional asymmetry from the wearer's perspective. Keep essential features visible with overlays disabled. Reserve raised pixels for details such as bangs, cuffs and hems.

Use a pixel editor or a local script with Pillow. Draw each face at final resolution on transparent RGBA. Avoid resampling the reference into a template. Coordinates start at the upper left and increase right and down. Multiply every coordinate and dimension by two for HD.

| Box | Width × height × depth | Base origin | Outer origin |
| --- | --- | --- | --- |
| Head | 8×8×8 | 0,0 | 32,0 |
| Torso | 8×12×4 | 16,16 | 16,32 |
| Right leg | 4×12×4 | 0,16 | 0,32 |
| Right arm | 4×12×4 | 40,16 | 40,32 |
| Left leg | 4×12×4 | 16,48 | 0,48 |
| Left arm | 4×12×4 | 32,48 | 48,48 |

For slim arms change width to 3 on both layers. Omit boxes outside the legacy canvas. From each origin, skip depth columns then paint top and bottom side by side, each width × depth. Below that strip, start at the origin's x and paint right, front, left and back at full height with widths depth, width, depth and width. Fill all base faces at alpha 255. Leave padding and unused overlays at alpha zero. A layered variant needs visible outer pixels.

For a cape motif on clothing, paint the jacket or torso back and explain its fixed position. For separate [cape art](https://mctoolkit.net/cape-maker), confirm the intended renderer. Use a separate transparent 64×32 PNG with a 10×16×1 box at 0,0 for the standard cape-only template. Paint both panels and edges, leaving other regions clear. Verify other templates separately. State that equipping a vanilla cape depends on account access.

### 3. Inspect the export

Save a single-frame 8-bit RGBA PNG. For every exported skin, run the [3D renderer](scripts/render_preview.py) on that exact file. Use Python 3.10+ and Pillow 10.1+ with FreeType. From the repository root, adapt the paths, model (classic or slim) and layer choice (layered or flat) in this command.

```sh
python "$AGENT_STACK_ROOT/skills/generate-minecraft-skin/scripts/render_preview.py" skin.png skin-preview.png --model classic --layers layered
```

Keep each preview separate from the import file. Inspect the straight-on base, front three-quarter and rear three-quarter panels. The last two show the final skin with the requested layers. Flat skins stay flat in all three views. Check the seams, wrists, mirrored legacy limbs and visible raised details. Inspect hidden faces on the atlas. After any edit, regenerate the preview from the final PNG. If rendering fails, repair the dependency or input and retry. Report any remaining gap and keep the preview requirement open.

For each skin, prepare a UTF-8 JSON output named `atlas` in output_files with keys `skin`, `preview` and, only for separate art, `cape`. Store the complete base64 of each final PNG as its value. Run the checker in the same Python environment as the renderer. Record constraints with source for `edition` (java or bedrock), `version` (current or Java release number), `width` (64 or 128), `model` (classic or slim), `layered`, `legacy` and `cape` (booleans for the last three). Set legacy for the short layout and cape only for separate standard art. Use unsupported version strings verbatim for unverified targets.

### 4. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/generate-minecraft-skin/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Always show each three-panel preview inline next to its import PNG link, including when returning work to a caller. On text-only hosts attach or link the comparison image. Link any requested cape art separately. State target, dimensions, model to select, layers, assumptions and verification limits. Give the relevant import steps. Leave likeness, style and aesthetic acceptance to the user.
