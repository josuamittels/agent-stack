---
name: pixel-art
description: "Draw and critique pixel art for game sprites, items, animation, tiles, Minecraft textures and player skins. Use when choosing a grid, building clusters, shading materials or checking readability in play."
version: "0.1.0"
created: "2026-12-17"
updated: "2026-12-17"
author:
  - "Josua Mittelstaedt"
references:
  - "cure"
  - "SLYNYRD"
  - "Derek Yu"
  - "Mojang Studios"
  - "Godot Engine contributors"
  - "Microsoft"
type: "reference"
status: "experimental"
---

# Pixel Art

Start with what the player needs to see. A key must stand apart from the floor. A floor should hold together across a room. A skin should still look like the same character from behind. Give each asset a test like this before placing detail.

## Set the scale and the style

Inspect a representative scene at play size. Compare a focal object, a common surface and a background element. For an existing set, match the camera angle, visible top and side planes, pixels per world unit, outline width, shadow direction and relative contrast. Sample colors from original assets when available. Screenshots may include lighting and compression.

For a new set, draw those three assets together first. Choose the smallest grid that holds the distinguishing shapes at the intended distance. On a 16×16 tool, reserve space for the head, grip and a gap under the blade before budgeting a rivet. If the gap closes, enlarge it, turn the tool or exaggerate the blade. Increase resolution only if the set and delivery format allow it.

| Desired look | Repeat across the set | Watch for |
| --- | --- | --- |
| Graphic, readable action | Broad flat shapes, strong outer edges, short shadows | Heavy internal lines dividing small limbs |
| Soft, atmospheric terrain | Neighboring values, broken edges, large quiet areas | Props disappearing into terrain of equal brightness |
| Intricate, weathered surfaces | Distinct wear at joins and exposed edges, grouped marks | Every surface competing with the player |
| Restricted retro palette | Shared colors, patterned transitions, deliberate silhouettes | Dither obscuring small symbols or moving outlines |

Keep an enlarged editing view beside a native-size preview. Use a hard pixel pencil, exact fills and whole-cell selections. For a painted reference, redraw the main masses on the target grid. Treat an automatic reduction as a sketch. Remove blended fringes, merge accidental shades and rebuild lost gaps.

## Block in the read

1. Fill the silhouette in one color. Check facing, pose and weight. Separate a bent arm from the waist with negative space. If the pose needs overlap, give the nearer arm a clear value boundary.
2. Split light from shadow. Squint or preview in grayscale. A head, torso and held object should still separate where it matters. On flat terrain, judge the pattern of solid areas and gaps instead.
3. Add local color and one identifying feature. Try a wedge of red scarf on a dark traveler. Repeat a smaller red end on the back so the character survives a turn.
4. Add material cues last. Hide the detail layer. If the object becomes easier to recognize, restore only the marks that explain its shape, use or surface.

A cluster is a connected shape of one color. Read both the shape and the holes it leaves. Two masses touching only at a corner can look joined at one zoom and separated at another. Widen a structural join or open a clear gap. Keep a single pixel when it has a specific job, such as a pupil, a spark or the tip of a needle.

## Shape the edges

Count the consecutive pixels in each row before the edge steps down. A straight shallow slope can repeat two across, one down. A curve can shorten its runs as it steepens. In the example each hash is a filled pixel. Read the left edge from top to bottom.

```text
Uneven slope     Regular slope
......##         ......##
...#####         ....####
..######         ..######
########         ########
```

The left edge jumps three columns, then one, then two. Moving the second row's start one cell right restores the two-column rhythm. Keep an irregular step where it describes a chip or bend. For circles, inspect the transition between horizontal and vertical runs and compare opposite quadrants.

- **Jaggies** appear as unintended hooks or bumps. Adjust the run lengths before softening the edge.
- **Banding** occurs when neighboring strips repeatedly start and end on the same steps. Shorten a highlight, merge it into the lit plane or change the shadow shape. Preserve parallel edges that describe actual trim.
- **Outlines** help moving objects cross varied backgrounds. Try a dark colored contour with lighter breaks on lit edges. Keep interior divisions weaker. On tightly packed terrain, outlining each tile can turn the ground into a grid.
- **Manual anti-aliasing** can soften a long, high-contrast curve. Place a short intermediate-value cluster at the abrupt step inside the form. Compare at 1×. Remove it if the edge looks thicker or fuzzy. Avoid blending into an assumed background on transparent sprites. Test on light and dark fields.
- **Dithering** mixes two colors spatially. Try a small alternating patch between broad tones, then thin it toward either side. Keep it if the pattern suggests grain or blends at play size. Use a solid intermediate shade when the pattern crawls in motion or competes with the silhouette.

## Build color and light together

Start with a midtone, a shadow and a light for the main material. A ramp orders these colors by perceived brightness. Share a dark between related ramps to tie the set together. Merge swatches that look identical in context unless the engine uses their distinct indices or mask values.

For a warm lamp over blue slate, try shadow #293149, middle #506078 and light #92999B with a small amber reflection #F2BB68. Compare the slate against its neighbors. Reduce the light area if the stone reads as glossy. Under cold skylight, move the lit plane toward the sky color. Let the light and reflected surroundings determine hue shifts. A straight ramp works for a neutral graphic style.

Place the brightest light against the darkest nearby value where attention belongs. Check pickups against both the brightest sand and darkest foliage. When color communicates a state, change the shape too. An open latch and closed latch remain distinguishable without red and green.

Choose a light direction for sprites. With light above left, group the lower and right planes into shadow and put contact darks under overlaps. An evenly bright center surrounded by progressively darker rings makes flat objects look inflated. Break the rings by drawing the actual planes. For rotating blocks in a lit world, keep baked shadows local to recesses and lips unless the pack deliberately paints directional light.

| Material | Shape of the marks | Repair a misleading read |
| --- | --- | --- |
| Stone | Broad angular facets with short broken cracks | Merge scattered dots into planes if it reads as gravel |
| Wood | Long tapered grain following the cut, arcs on end grain | Interrupt straight stripes around a knot |
| Metal | Abrupt dark-to-light changes, narrow reflections along bevels | Broaden a reflected band if it reads as white scratches |
| Cloth | Broad folds radiating from a seam or pinch | Soften bright edges if the sleeve looks armored |
| Leaves | Overlapping lobes, dark pockets and occasional gaps | Group leaf tips if the crown looks like confetti |
| Glass | Partial rim, paired reflection and visible background | Remove opaque center shading if it reads as metal |

## Draw tiles and Minecraft blocks

Work on a field of copies. For a repeating 16×16 stone tile, block in a few unequal planes. Shift the image cyclically by eight pixels in both axes so the four corners meet in the center. Redraw any accidental cross or broken facet, shift back and inspect a 3×3 repeat. Continue shapes across the boundary. Duplicating the outer rows can double a line's thickness.

Step back until individual chips disappear. A repeating dark diamond or diagonal stripe can survive perfect seams. Lower its contrast or split the shape across a boundary and change its spacing in variants. Moving the same conspicuous mark to an edge alone preserves its frequency. Keep compatible boundary shapes across interchangeable variants. Test mixed pairs, inner and outer corners, narrow paths and isolated tiles where the game uses them.

For Minecraft, compare the top, side and bottom on a mapped cube next to plain neighbors. Follow the actual face rotations. Carry a grass lip around the upper sides and vary the hanging clumps without forming a heavy horizontal stripe across a hillside. Check long walls and receding floors under game lighting, biome tint and distance filtering. A large flat preview cannot show all three effects.

For ore in stone, preserve the approved host. Group the deposit into unequal veins with a clear direction and a few exposed facets. Keep host gaps between them. Check that the ore reads at mining distance and that the brightest fleck does not become a regular beacon across a wall. Follow the pack's mask, alpha, frame and model rules. Change the deposit within its permitted area if the host must remain identical.

## Design Minecraft skins on the model

Use the target layout. At standard 64×64 scale the front of the head has only 8×8 pixels. Block in the hairline, face opening and eyes first. A one-row brow shift can change the expression more than a new shade. Compare two versions on the head before spending cells on freckles.

- Build identity into the base with a distinctive hair mass, collar and back motif. Use the raised layer for depth at bangs, hood rims, cuffs or coat hems. Toggle it off and check the face and outfit again.
- Plan bands around the box. On a four-pixel-wide sleeve, a centered two-pixel clasp can leave one pixel on each side. On a three-pixel slim sleeve, use a one-pixel clasp or offset it deliberately. Redraw the side transition and check the inner arm.
- Inspect the wearer's left and right independently. Turn the model to check the crown, shoulders, underarms, soles and back. Move the limbs if possible. Avoid a design that needs an arm to stay pressed against the torso to complete a symbol.
- Keep neighboring garment panels related in value. Use local darks under a collar or belt. Outlining every UV island creates seams on the body. A UV island is a patch of the flat image mapped onto the model.

## Stage sprites, items and motion

Anchor related sprites at the same ground point. Align horizons and visible top planes. Compare a held tool with its inventory icon. The icon can exaggerate its head to read in a slot, while the held version needs a stable grip and clearance from the face. Test against the slot border and any quantity label.

Draw the key poses before adding transitions. For a walk, place opposite foot contacts, then passing poses with the free leg under the body. Check planted feet against world motion. Move the hips and shoulders before adding coat or hair follow-through. For a strike, separate anticipation, contact and recovery by silhouette and vary the holds so contact feels decisive.

Flip between frames at a fixed pivot. Onion-skin adjacent frames to find wandering features. For motion smaller than one cell, shift the balance of light between adjacent pixels while keeping the contour fixed. Drop the effect if it reads as flicker. Play the loop at the intended speed, including the last-to-first transition. A duplicated endpoint adds an extra hold.

For animated surfaces, keep stationary rock or frame edges fixed while the moving material changes. Compare the darkest and brightest frames beside static neighbors. Check the repeat during playback for synchronized flashes.

## Verify the delivered pixels

Reopen the exported file. Check canvas and frame dimensions, pivot or trim offsets, palette indices where required, transparency and unintended background colors. Use lossless PNG where supported. Keep enlarged previews separate from import assets.

For crisp 2D previews use nearest-neighbor sampling and integer enlargement. Fractional scaling can give equal source pixels unequal widths. Inspect the actual camera in motion. If vertical lines pulse during a pan, check camera alignment and scaling before repainting. On perspective surfaces, inspect reduced texture levels and atlas borders for shimmer or color bleed. Test a suspect tile in isolation to distinguish a painted seam from sampling its neighbor.

Finish by placing the asset beside its closest peers without labels. Can the player identify the object, direction or state quickly? Does the eye go to the intended feature? Check the smallest expected view, difficult backgrounds and moving or repeated uses. Record which views were inspected and which still need a game client.
