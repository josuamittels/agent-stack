# Compose interfaces and shared GUI components

## Resolve the consumer

For every distinct binding record the player action, inputs, outputs, process, feedback, failure states, physical reference, identity and available space. Trace actual consumer code, draw calls, UVs and pack precedence. Record source sheet rectangles separately from screen destinations. Confirm scale, clipping, hitboxes, separate sprites, text, animation cells, conditional panels, scroll rows and stretch rules. Pixel inference is provisional. Return unresolved geometry to the spec workflow with the affected paths. Keep the review contract beside the version 2 plan, outside its schema.

Keep inventories and storage quiet. Prioritize prices and warnings in trades, state contrast in HUDs and controls, orientation in maps and text hierarchy in books or settings. Let a workstation explain its operation through a distinctive mechanism. Keep tools and ingredients away from clickable targets.

## Freeze construction

Build and review components once. Assign **exact** decoded pixels to shared grids, corners or controls, **structural** dimensions and construction to adaptable slots, **stylistic** light and craft to related machines and **independent** illustrations to distinct operations. Record IDs, source hashes and dependent bindings.

Separate the fixed nine-column grid and hotbar from panel fill, margins, separator and outer frame. Anchor slots to the actual consumer. Extend neutral material to both real edges even when the panel exceeds 176 pixels. Follow stepped silhouettes row by row. Omit workstation dividers on standalone inventories. Test narrow, wide, repeated and expanded forms. For nine-slice layouts preserve corners and explicitly repeat or stretch each edge and center according to the renderer.

Plan layers in draw order. Separate silhouette, frame, inventory, work surface, functional slots and paths, decorative art, state sprites and runtime content. Keep active art off the idle base. Freeze independent expectations before compositing. Never use the final export to generate its own reference masks.

## Contract and checker

Run `python3 scripts/check_gui.py review/gui.json reopened-root review/previews > review/results.json` from the skill directory with Python 3.10+ and Pillow 10.1+. Use a fresh preview directory. Keys identify unique resource, consumer and layout combinations. Use a separate binding for each physical sheet and variant. The following minimal example measures an 8×8 idle control. Expand the required list from the consumer before building previews.

```json
{
  "mod:control/idle": {
    "path":"assets/mod/textures/gui/control.png", "size":[8,8],
    "source":"effective.png", "geometry":"approved-shape.png",
    "editable":"edit.png", "protected":"protected.png", "functional":"expected-controls.png",
    "decorative":"safe.png", "art":"decoration.png", "base":"construction.png",
    "components":[{"rect":[0,0,8,1],"reference":"top-edge.png"}],
    "metadata":{}, "required":["idle"],
    "states":{"idle":{"size":[8,8],"layers":[{"rect":[0,0,8,8],"dest":[0,0,8,8]}]}}
  }
}
```

- Delivery paths and metadata keys resolve from the reopened root. Other files resolve beside the contract. Use physical PNG sizes and integer [x,y,width,height] rectangles from the upper left. Use full-sheet opaque black/white masks with white selecting pixels. For new assets document the blank starting sheet.
- Preserve source RGBA outside editable space, including unused atlas cells. Geometry supplies expected alpha. Classify every alpha change as required redesign or permitted exception and provide an independent `alpha_changes` mask when needed. Unexpected changes fail. Unresolved geometry remains unverified.
- Protected pixels compare with the frozen functional sheet. Include slots, text beds, progress paths, controls and warnings. Safe decoration must lie inside editable space and outside protection. Supply transparent art and the underlying construction. Their RGBA source-over composite must equal the export. Keep hidden RGB consistent.
- For each exact component supply a cropped reference and optional crop-sized binary `mask`. Cover both margins, complete neutral inventory, grid, border, corners, separators and expected absence of extra dividers. Construct independent expected fills at each actual width. Include physical frame rectangles and parsed companion JSON in `metadata` keyed by delivery path. Verify frame order and source declarations separately.
- Each state draws ordered layers. A layer reads the current sheet, another delivery `path`, or a review `fixture` for items or labels. Use `stretch:true` only for confirmed scaling. List repeated blits explicitly. For functional alignment and variable sizes supply state-level `expected` and `mask` for assembled pixel checks, including active progress and repeated seams. Without them the checker only assembles that view and checks bounds. Output folders and PNGs use zero-based sorted binding and state indices respectively.
- Check every planned binding and state against independent consumer evidence. A failed binding has an error record. Correct it and rerun. Missing inputs leave coverage open. The checker cannot discover an omitted binding, confirm actual click targets, infer a winning provider or judge artwork.

## Inspect in context

Label evidence as raw export, static assembly, simulated state or in-game capture. Inspect empty and populated views, idle and running, selected, hover, disabled, warning, error, maximum content and longest supported labels where applicable. Use real bright and dark items, glints, damaged tools, counts and recipes. Check for missing strips, interrupted materials, doubled edges, clipping, false affordances and interference with text. Compare at native size and representative GUI scales.

In a matching client verify reload logs and the winning provider, small/default/large scales, ordinary and longer translations, open and closed recipe book, empty/full inventories, active progress, invalid recipes, missing resources, expanded rows and recipe viewer integration where present. Record the version, load order, exact coverage and gaps. Preserve fixtures and captures separately. Rerun dependent checks and regenerate previews and gallery entries after any component change.
