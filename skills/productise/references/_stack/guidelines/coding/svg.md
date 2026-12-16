---
name: "svg-best-practices"
description: "Consult when writing, editing, generating, embedding, animating, optimizing or reviewing SVG. Covers source conventions, geometry, reusable artwork, accessibility, safe handling and delivery."
version: "0.1.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "World Wide Web Consortium"
  - "MDN contributors"
  - "SVGO"
  - "Lucide"
type: "reference"
status: "experimental"
---

# SVG best practices

Write the smallest readable drawing that preserves the intended appearance, meaning and behavior in its destination. Keep editable source separate from generated output. Follow the project's formatter, icon family and public component contracts where they exist. The formatting choices below are house defaults. XML syntax, coordinate systems and reference resolution also constrain how the file works.

## Find the relevant decision

- [Choose the delivery context](#choose-the-delivery-context) and [inspect supplied artwork](#inspect-supplied-artwork) before opening or modifying a file.
- [Format source](#format-source), [set the frame](#set-the-frame) and [construct geometry](#construct-geometry) for a new drawing.
- [Organize layers and transforms](#organize-layers-and-transforms), [manage references](#manage-references) and [control paint](#control-paint) for a reusable asset.
- [Build effects](#build-effects), [typeset text](#typeset-text) and [provide accessible meaning](#provide-accessible-meaning) for illustrations and diagrams.
- [Integrate with application code](#integrate-with-application-code) or [prepare motion](#prepare-motion) for dynamic use.
- [Optimize and export](#optimize-and-export), then [verify the result](#verify-the-result) in the actual renderer.

## Choose the delivery context

| Destination | Use it when | Design for |
| --- | --- | --- |
| External SVG in HTML `img` | A self-contained logo or illustration can be cached and reused | Set `alt` on the image. Keep required paint and styles in the file. Page CSS cannot select the internals. |
| Inline SVG | Theme, accessible relationships, events or individual parts need host access | Share the page's cascade and ID space. Scope styles and instance IDs. |
| CSS background or mask | The shape is decoration or a monochrome silhouette | Supply meaning in HTML. A CSS mask controls coverage while the host supplies color. |
| Symbol sprite and `use` | Many instances share stable geometry | Give each symbol a viewBox. Expose a small paint contract through inheritance. Test external sprites on the deployed origin. |
| Standalone document | Users open, print or download the graphic directly | Supply a namespace, dimensions, document title and self-contained dependencies. Treat it as a potentially active document. |
| PDF, design tool, email or native image pipeline | A specific importer consumes the asset | Test that importer. Choose a static pose, simplify unsupported effects and provide an appropriate fallback. |

An image context can disable scripts and external resource loads. Opening the same URL as a document can change those permissions. An iframe or object introduces a document boundary. Use one only when a separate document is intended. For a photograph, embed or deliver an appropriately sized raster image instead of tracing thousands of color patches.

## Inspect supplied artwork

1. Read the source as text first. For unknown input, use an XML parser with external entities, external DTDs and network resolution disabled. Bound file size, decompressed size, nesting, references, path complexity and render dimensions. Refuse inputs that exceed the processing budget.
2. Inventory scripts, event attributes, links, CSS imports and URLs, nested SVG, embedded images, fonts, foreign content and animated attribute changes. Do not execute code or fetch dependencies just to inspect them. If untrusted markup must enter a page, use a maintained SVG-aware allowlist sanitizer appropriate to that destination. Restrict resource schemes and origins after URL resolution. An optimizer, XML parser or regular expression alone cannot establish trust.
3. Render a safe baseline in isolation at the target size. Record the root dimensions, exact `viewBox` string or its absence, aspect-ratio policy, colors, accessible name, reading order, IDs, selectors, public anchors and existing motion. Trace references from consumers back to definitions. Record any missing dependency that changes the baseline.
4. Work on a copy. Preserve the exact source `viewBox`, including absence, unless new framing was requested. Keep proportions, intended paint, text, accessible meaning and integration hooks. Changing the frame to fix a clipped shadow can also shift every placement of a logo. First check the filter region and the drawing's internal margins.

If the source cannot be rendered safely, report what could be inspected. Offer a sanitized derivative or isolated raster preview when appropriate. Keep the original and disclose removed behavior or visible changes.

## Format source

Use UTF-8, LF line endings, two spaces per level and a final newline. Use lowercase kebab-case file names such as `delivery-van.svg`. Preserve the exact spelling of SVG names, including `viewBox`, `linearGradient`, `clipPath` and `preserveAspectRatio`. Use a single root, balanced tags, quoted attributes and XML escaping. Write `&amp;` for a literal ampersand in text. Omit the XML declaration for ordinary UTF-8 web assets and omit the doctype. Include `xmlns="http://www.w3.org/2000/svg"` on standalone roots.

- Use double quotes and a space before `/>` on empty graphical elements. Use paired tags for containers with children. Keep short elements on one line. When a tag becomes hard to scan, put one attribute per line and align the closing delimiter with the opening tag.
- Order root attributes by namespace, identity, frame and dimensions, accessibility, then shared styling. On shapes, put identity first, then geometry, transform, paint and effects. Attribute order does not set paint order. Keep the order of CSS declarations when fallbacks depend on it.
- Use unitless user coordinates, a decimal point, a leading zero for fractions and single spaces between numbers. Prefer `M 2 4 L 8 4` over compressed syntax in hand-edited paths. Keep precision where rounding affects alignment. Break long path strings at commands, never inside a number. Preserve meaningful whitespace in text.
- Put a short title and description first when needed, then definitions, then visible layers in paint order. Name structural parts by purpose, such as `compass-needle`. Avoid IDs on every primitive. Comment on a non-obvious constraint such as an optical offset or required export hook.
- Use presentation attributes for fixed local paint. Factor repeated values onto the nearest common group. Use scoped CSS for variants, states and animation. Preserve a clear owner for each property.

This complete asset has a 24-unit frame, a centered two-unit stroke and a clear aperture. It works as a standalone file. When used in an image element, supply the alternative on that element.

```svg
<svg
  xmlns="http://www.w3.org/2000/svg"
  viewBox="0 0 24 24"
  width="24"
  height="24"
  role="img"
  aria-labelledby="parcel-title"
  fill="none"
  stroke="#17324d"
  stroke-width="2"
  stroke-linejoin="round"
>
  <title id="parcel-title">Parcel</title>
  <path d="M 3 7 L 12 3 L 21 7 V 17 L 12 21 L 3 17 Z" />
  <path d="M 3 7 L 12 11 L 21 7 M 12 11 V 21" />
</svg>
```

## Set the frame

The viewport is the allocated rectangle. The viewBox maps a rectangle in drawing coordinates into it. Its four numbers are minimum x, minimum y, width and height. The last two are extents, not opposite corners. Use positive extents for visible artwork. Negative origins are valid. In the initial coordinate system, x increases rightward and y downward.

For a new asset, set a deliberate viewBox. Supply intrinsic width and height with the intended ratio for predictable layout. Let the host resize proportionally with a defined width and automatic height. For an inline icon that follows text, use a square viewBox and `width="1em" height="1em"`. For print, set physical output dimensions explicitly and confirm the exported page size.

| Mapping | Result for a 100 × 50 drawing in a 120 × 120 viewport |
| --- | --- |
| `xMidYMid meet` (default) | Scale by 1.2. The drawing occupies 120 × 60 with 30 units of space above and below. |
| `xMidYMid slice` | Scale by 2.4. The drawing occupies 240 × 120. Clip overflow to crop 60 on each side. |
| `none` | Scale x by 1.2 and y by 2.4. Circles become ellipses. Use only for intentionally stretchable artwork. |

Use `xMin` or `xMax` and the corresponding Y alignment when an edge must stay anchored. Check the host's own cropping and `object-fit` separately. A nested `svg` establishes another viewport. Use a group when only a local coordinate change is needed.

Percentage lengths depend on the property. Horizontal and vertical lengths often use viewport width and height respectively. Stroke width percentages use the normalized diagonal. Prefer explicit user units for accurate line work. Check bounds with strokes, joins, markers, filter spread and moving extremes included. A geometry bounding box alone can omit all of those.

## Construct geometry

Choose primitives that retain editing intent. Use a rectangle with `rx` for uniform corners, a circle or ellipse for a round form, a line for one segment, a polyline for an open chain and a polygon for a closed chain. Use a path for curves, compound contours or a continuous drawn stroke. Explicitly set `fill="none"` for open line work. A fill implicitly closes open subpaths.

### Read and edit paths

Uppercase commands use absolute coordinates. Lowercase commands use offsets from the current point. Prefer absolute coordinates for landmarks and relative ones for repeated local steps. An initial move establishes a subpath. Additional coordinate pairs after the move become lines.

| Command | Operands | Editing rule |
| --- | --- | --- |
| `M` | x y | Start a new contour without drawing a connector. |
| `L`, `H`, `V` | x y, x, or y | Use an axis command when alignment is intentional. |
| `C` | x1 y1 x2 y2 x y | The first and last control handles set the endpoint tangents. |
| `S` | x2 y2 x y | Reflect the previous cubic handle only after C or S. Otherwise the first handle falls on the current point. |
| `Q`, `T` | x1 y1 x y, or x y | Use one quadratic control point. T reflects it after Q or T. |
| `A` | rx ry rotation large-arc sweep x y | Specify radii, axis rotation in degrees, two flags and the endpoint. |
| `Z` | none | Close to the start with a join. An explicit line back can leave two stroke caps. |

For a smooth join, align incoming and outgoing handles across the anchor. Adjust their lengths to control curvature. Preserve corners deliberately. Remove redundant points only after checking the silhouette and later animation correspondence.

For an arc, the large-arc flag selects the longer solution when set to 1. Sweep 1 follows increasing angles, clockwise in the initial screen coordinates. A zero radius produces a line. Coincident endpoints omit the arc. Use a circle or two arcs for a full turn. This path traces a ring clockwise from the top.

```svg
<path
  d="M 12 2 A 10 10 0 1 1 12 22 A 10 10 0 1 1 12 2 Z"
  fill="none"
  stroke="currentColor"
  stroke-width="2"
/>
```

For holes in a single path, use `fill-rule="evenodd"` for alternating inside and outside regions, or wind the inner contour opposite the outer one under the default nonzero rule. For clipping, put `clip-rule` on the geometry inside the clip path. Test intersecting contours after Boolean operations.

### Draw for the final size

Match the family's grid, live area, corner vocabulary and visual weight. Center by eye after geometric alignment. A triangle may need a small offset. At a 1:1 mapping, a one-pixel centered stroke on a straight axis is sharp at a half-pixel center and a two-pixel stroke at an integer center. Recompute after scaling and device pixel ratio. Avoid global half-unit offsets or blanket `crispEdges` on curves. Inspect narrow gaps at actual size.

## Organize layers and transforms

Later siblings normally paint over earlier ones. Put backgrounds first, then primary forms, details and foreground labels. Keep reading order meaningful. Use groups for a shared transform, inherited paint, compositing boundary or separately controlled part. Delete a wrapper only after checking selectors, references, inherited properties and its coordinate system.

Keep geometry near a useful local origin. In `transform="translate(40 10) scale(2)"`, the point (3, 4) appears at (46, 18). Reversing the list gives (86, 28). When order matters to future edits, express it through nesting. This arm turns around its local origin while its mounting point stays fixed at (40, 10).

```svg
<g transform="translate(40 10)">
  <g transform="rotate(30)">
    <path d="M 0 0 H 20" stroke="currentColor" stroke-width="3" />
    <circle cx="20" cy="0" r="3" fill="currentColor" />
  </g>
</g>
```

SVG `rotate(angle cx cy)` can also name an explicit pivot. A CSS transform can override the transform presentation attribute on the same element. Use a separate wrapper for a second transform owner. For CSS percentages, choose the reference box deliberately. Use `transform-box: fill-box` for the geometry box or `view-box` for the SVG viewport basis.

Keep named transforms while authoring. To diagnose an imported `matrix(a b c d e f)`, compute x′ = ax + cy + e and y′ = bx + dy + f. A negative determinant reverses orientation. A zero determinant collapses a dimension and prevents inverse mapping. Flatten only if strokes, gradients, clipping, hit targets and animation remain equivalent.

## Manage references

Put reusable geometry and paint servers in `defs`. Use a `symbol` with its own viewBox when each placement needs a viewport. Use a referenced group for shared geometry in the current units. In new source, prefer `href`. Add legacy `xlink:href` only for a tested consumer that needs it, declare the XLink namespace on the XML root and keep both values consistent.

This complete asset draws one reusable shape twice. The second instance inherits a different color. Width and height size the symbol's viewport. They do not resize a referenced path in the same way.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 56 24" width="56" height="24">
  <title>Two completed tasks</title>
  <defs>
    <symbol id="tasks-check" viewBox="0 0 24 24">
      <path
        d="M 4 12 L 10 18 L 20 6"
        fill="none"
        stroke="currentColor"
        stroke-width="3"
        stroke-linecap="round"
        stroke-linejoin="round"
      />
    </symbol>
  </defs>
  <use href="#tasks-check" width="24" height="24" color="#125b45" />
  <use href="#tasks-check" x="32" width="24" height="24" color="#243b76" />
</svg>
```

Treat a reused subtree as a shared definition. Edits there affect every instance. Set inheritable properties on `use` and leave them open in the definition. Do not rely on page selectors reaching through the instance tree. For independent motion, wrap one placement or give that instance its own editable geometry.

### Keep the reference graph intact

Every ID must be unique in the containing document. Prefix resources by asset, then add a stable instance prefix when rendering repeated inline copies. A filename prefix alone fails when the same component mounts twice. Keep server and client IDs consistent during hydration.

When renaming, build an old-to-new map. Update definitions and consumers together with XML and CSS-aware tools. Check all of the following.

- Fragment links in `href` and legacy `xlink:href`, including sprites, text paths and motion paths.
- Paint, clips, masks, filters and markers in `url(#id)`, including quoted forms, inline styles and stylesheets.
- Space-separated ID lists in accessible relationships, CSS selectors, script hooks and timing references such as `intro.end`.
- References outside the file, such as a public `icons.svg#download` link. Keep published fragments stable.

Resolve every local fragment to exactly one target of the appropriate kind. Reject cycles in reuse and dependency chains. Keep external URLs distinct from local fragments. Never globally replace every hash token. A color can resemble an ID.

## Control paint

The initial fill is black and the initial stroke is none. Declare the intended paint at the closest shared level. Use `currentColor` for a themeable inline glyph, CSS custom properties with fallbacks for a small palette, and explicit approved colors for fixed brand artwork. A page's `color` does not automatically enter an external image. For broad interchange, provide concrete sRGB values.

Presentation attributes participate in the cascade with low specificity. When a color appears wrong, inspect computed styles on the painted element, inherited values, host selectors and inline declarations. A child's explicit fill wins over an inherited group fill. Avoid broad selectors such as `svg path` that also hit logos and charts.

- **Stroke geometry.** Strokes straddle the path. Butt caps end at the endpoint. Round and square caps extend by half the width. Use round joins for softened turns, bevel for a cut corner or miter for sharp corners with a suitable miter limit. Inspect acute angles for spikes.
- **Scaling.** Let strokes scale with the drawing unless consistent screen weight is a requirement. Apply `vector-effect="non-scaling-stroke"` to each relevant shape when zoom should preserve line width. Recheck clearances, markers and export support.
- **Dashes.** Specify alternating painted lengths and gaps. Odd-length lists repeat to form a pair of lists. Use `stroke-dashoffset` to align the pattern. Percentages use a viewport basis, so a percentage is unreliable for revealing a fraction of a path. Use calibrated unitless lengths for that purpose.
- **Opacity.** Group opacity composites the group first. Individual translucent shapes darken their overlaps. Choose deliberately. Use `fill-opacity` or `stroke-opacity` when only one paint layer should fade. A fully transparent painted element may still intercept input.
- **Markers.** Set a marker viewBox and align `refX` and `refY` with the attachment point. Use `orient="auto"` along the tangent. Choose `markerUnits="strokeWidth"` for proportional arrows or `userSpaceOnUse` for sizes in drawing units. Check both ends of a short line.

## Build effects

Choose the simplest effect that produces the required edge. A path can define a permanent hole. A clip reveals a hard silhouette. A mask varies coverage. A filter computes new pixels. Keep essential information legible if the effect is lost.

### Choose the coordinate system

| Resource | Region or placement | Content |
| --- | --- | --- |
| Gradient | `gradientUnits` defaults to `objectBoundingBox` | `gradientTransform` adjusts the gradient independently. |
| Pattern | `patternUnits` defaults to `objectBoundingBox` | `patternContentUnits` defaults to `userSpaceOnUse`. A pattern viewBox supplies its own mapping. |
| Clip | `clipPathUnits` defaults to `userSpaceOnUse` | Filled geometry defines the clip. Stroke width alone adds no clip area. |
| Mask | `maskUnits` defaults to `objectBoundingBox` | `maskContentUnits` defaults to `userSpaceOnUse`. |
| Filter | `filterUnits` defaults to `objectBoundingBox` | `primitiveUnits` defaults to `userSpaceOnUse`. |

Use bounding-box fractions for per-object effects. The unit square stretches with the target. A horizontal or vertical line can have a zero-area geometry box despite a visible stroke. Use user space in that case. Use a shared user coordinate system for continuous lighting across parts. Account for each target's local transform.

### Gradients and patterns

Specify stops in nondecreasing order. Repeat an offset for a hard boundary. For a fade, keep the color constant and change stop opacity to avoid unwanted dark edges. A radial gradient mapped to a wide bounding box becomes elliptical. Use user units for a circular highlight. For tiles, define the repeat rectangle separately from the artwork. Check seams at fractional scales.

This standalone example keeps a single gradient across two bars. The alpha mask fades both toward the right. The white mask color stays fixed. In alpha mode, opaque black would also reveal the artwork. In luminance mode, black conceals it.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 48" width="240" height="96">
  <title>Two bands fading to the right</title>
  <defs>
    <linearGradient id="bands-paint" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="120" y2="0">
      <stop offset="0" stop-color="#155e75" />
      <stop offset="1" stop-color="#5b21b6" />
    </linearGradient>
    <linearGradient id="bands-fade">
      <stop offset="0.5" stop-color="#fff" />
      <stop offset="1" stop-color="#fff" stop-opacity="0" />
    </linearGradient>
    <mask
      id="bands-mask"
      mask-type="alpha"
      maskUnits="userSpaceOnUse"
      maskContentUnits="userSpaceOnUse"
      x="0" y="0" width="120" height="48"
    >
      <rect width="120" height="48" fill="url(#bands-fade)" />
    </mask>
  </defs>
  <g fill="url(#bands-paint)" mask="url(#bands-mask)">
    <rect x="4" y="4" width="112" height="16" rx="8" />
    <rect x="4" y="28" width="112" height="16" rx="8" />
  </g>
</svg>
```

### Filter pipelines

Begin with `SourceGraphic` for color or `SourceAlpha` for a silhouette. Give intermediate results descriptive names and connect them with `in` and `in2`. Merge the shadow before the source when it belongs behind the original. The final primitive supplies the output. Check `color-interpolation-filters` if blends differ from the intended color space.

Set a region large enough for blur radius, offset and movement. For a Gaussian blur, start with roughly three standard deviations of padding per side plus the directional offset, then inspect the edge. Bound the region to avoid excessive offscreen surfaces. A larger filter region cannot override a parent clip. Prefer a simple painted duplicate for a hard shadow.

## Typeset text

Keep meaningful text as text for search, translation, selection and accessibility. Specify a fallback family, size, weight, anchor and baseline strategy. The y coordinate usually places a baseline. To center a label horizontally at x = 60, use `x="60" text-anchor="middle"`. Check ascenders and descenders in the actual font before centering vertically.

Use explicit `tspan` positions for portable multiline labels. Reset x for each line and set a deliberate `dy`. Source line breaks do not guarantee rendered line breaks. Avoid formatting whitespace inside text runs. For text on a curve, reference a path with `textPath`, check its direction and use `startOffset` with the appropriate anchor. Measure again after fonts load.

Set language and direction for multilingual content. Preserve shaping and reading order. Test longer translations, right-to-left labels, combining characters and fallback fonts. Do not force text into an undersized box by progressively compressing glyphs. Reflow or enlarge the label area.

Outline lettering only when the exact shape is essential and the destination cannot reproduce the font. Retain editable text in the master, verify font permissions and supply an accessible equivalent. Avoid embedding whole fonts for a few decorative glyphs.

## Provide accessible meaning

Decide what the surrounding experience already communicates. Give the user one clear name for each meaningful object or control.

| Situation | Implementation |
| --- | --- |
| Decorative image | Use `alt=""` on an image or `aria-hidden="true"` on noninteractive inline artwork. Keep it out of the tab order. |
| Informative external image | Write concise HTML alt text for the information or function. Do not rely on the internal title being exposed through the image. |
| Informative inline graphic | Use `role="img"` and an accessible name. Reference a unique title with `aria-labelledby`. Add a distinct description through `aria-describedby` when needed. |
| Icon-only control | Name a native HTML button or link by its action. Hide its decorative SVG from assistive technology. Keep focus and state on the control. |
| Chart or process | Provide the conclusion and an adjacent description, table or ordered steps that convey relevant values and relationships. |
| Interactive diagram | Expose individual controls with names, roles, state, keyboard operation and visible focus. Avoid flattening interactive descendants under one image role. |

Use shape, pattern, labels or position alongside color. Check contrast against the real background, including dark and forced-color modes. Avoid announcing every animation frame. Announce meaningful state changes through the surrounding interface. A tooltip alone is insufficient for a required instruction.

Here the button has one name. The icon follows the button color and never competes for focus.

```html
<button type="button" aria-label="Download invoice">
  <svg viewBox="0 0 24 24" width="1em" height="1em" aria-hidden="true">
    <path
      d="M 12 3 V 15 M 7 10 L 12 15 L 17 10 M 4 16 V 20 H 20 V 16"
      fill="none"
      stroke="currentColor"
      stroke-width="2"
      stroke-linecap="round"
      stroke-linejoin="round"
    />
  </svg>
</button>
```

## Integrate with application code

Generate elements with a namespace-aware API. Assign text through `textContent`. Validate finite numbers, dimensions and allowed paint values before serialization. Use locale-independent decimal points. Avoid string interpolation into raw markup, CSS or URL-bearing attributes when values are untrusted.

```js
function addPoint(svg, x, y) {
  if (![x, y].every(Number.isFinite)) throw new TypeError("Invalid point")
  const point = document.createElementNS("http://www.w3.org/2000/svg", "circle")
  point.setAttribute("cx", String(x))
  point.setAttribute("cy", String(y))
  point.setAttribute("r", "3")
  point.setAttribute("fill", "currentColor")
  svg.append(point)
  return point
}
```

For JSX, use the framework's SVG attribute mapping, for example `strokeWidth`, `strokeLinecap` and `className` in React. Keep `viewBox` casing and hyphenated ARIA attributes. Export real XML from a serializer or build step. JSX expressions and component properties are not valid standalone SVG syntax.

### Convert pointer coordinates correctly

A client position is in CSS pixels. To edit a path inside a transformed group, invert that group's screen transformation. Subtracting the outer rectangle misses letterboxing, rotation and nested transforms. This browser helper returns null if the element lacks a usable mapping.

```js
function localPoint(element, event) {
  const matrix = element.getScreenCTM()
  if (!matrix) return null
  const screen = new DOMPoint(event.clientX, event.clientY)
  const point = screen.matrixTransform(matrix.inverse())
  return Number.isFinite(point.x) && Number.isFinite(point.y) ? point : null
}
```

Keep hit areas usable at the actual display size. Use a larger transparent hit shape with explicit pointer behavior for thin lines. Set `pointer-events="none"` on purely visual overlays that obstruct controls. Support keyboard equivalents. Release pointer capture and remove listeners when interaction ends or the view unmounts.

Use geometry APIs for local measurements and client rectangles for viewport placement. Measure rendered, connected nodes after styles and fonts settle. Batch geometry reads before DOM writes. Recompute cached values after relevant changes to geometry, size or fonts.

## Prepare motion

Start with a recognizable static pose. Inventory existing CSS, scripts and native SVG animations before assigning a property to a new timeline. Map each part to its parent, attachment point and coordinate system. Keep definitions stable when only one instance should move. Check clips, filters, masks, gradients and text paths throughout the swept area.

Use CSS for simple transforms, opacity and dashes. Native SVG animation can target attributes and paths when supported. Use host code for application state, scrubbing or coordinated controls. In script-driven playback, derive progress from elapsed time, stop work when inactive and clean up scheduled frames. Avoid per-frame parsing, path measurement and layout reads. Profile before adding a compositing hint.

This complete asset draws a check once. The static path is already complete. The opt-in media query applies only when motion is allowed. Unitless dash values use the path's calibrated length. The animation finishes on the underlying pose, so removing the animation leaves the mark visible.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="48" height="48">
  <title>Complete</title>
  <style>
    @media (prefers-reduced-motion: no-preference) {
      .receipt-check {
        stroke-dasharray: 1 1;
        animation: receipt-draw 480ms ease-out both;
      }
      @keyframes receipt-draw {
        from { stroke-dashoffset: 1; }
        to { stroke-dashoffset: 0; }
      }
    }
  </style>
  <path
    class="receipt-check"
    d="M 4 12 L 10 18 L 20 6"
    pathLength="1"
    fill="none"
    stroke="#126445"
    stroke-width="3"
    stroke-linecap="round"
    stroke-linejoin="round"
  />
</svg>
```

If the source already uses calibrated distances or a decorative dash pattern, animate a separate reveal mask. Check cap dots and subpath restarts. For morphing, preserve command correspondence, contour order and winding through optimization. A compatible command count alone does not ensure a meaningful intermediate shape.

For SMIL, verify target resolution, start dependencies, interpolation support and final state. A CSS rule that removes CSS animations cannot disable SMIL. Supply a static alternative or select an appropriate layer in the host. For repeated motion, inspect the first paint, reversals and seam at normal speed and frame by frame. Check for lag under realistic load, including simultaneous instances. Preserve pause and replay controls when the host requires them.

## Optimize and export

1. **Keep the master.** Separate editable markup, editor project files and generated distribution assets. Record the tool version, settings and target dimensions. Generate from the master on each build to avoid cumulative rounding.
2. **Remove known waste.** Strip unused editor namespaces, empty layers, invisible export debris and redundant styles only after checking dependencies. Keep licenses, required attribution, public IDs, accessibility nodes and animation targets. Review hidden states, definitions, templates and script references before pruning.
3. **Configure the optimizer.** Pin the optimizer and review its active plugins. With SVGO, inspect ID cleanup, prefixing, group collapse, path merging, shape conversion, precision and viewBox removal. Disable transformations that invalidate the asset contract. A build-time prefix prevents collisions across files but cannot distinguish repeated inline copies of the same output.
4. **Choose precision by error.** At a scale of 100 screen pixels per user unit, rounding to one decimal can shift an individual coordinate by up to five pixels. Three decimals reduce that bound to 0.05 pixels. Repeated relative deltas, curves and transforms can compound errors. Check the largest supported display, small gaps and animation extremes.
5. **Compare before delivery.** Measure compressed transfer size, node count and render cost separately. A smaller file can still be slower to paint. Compare master and output at the same size, state, fonts and background. Review visible differences before accepting an optimization.

Serve standalone SVG as `image/svg+xml` with appropriate caching and content encoding. For CSS data URLs, encode reserved characters such as the hash in color values and respect the host's content policy. Prefer a separate cacheable file for repeated substantial assets. Verify relative links after bundling and deployment.

For raster export, specify final pixel dimensions and background intentionally. Inspect alpha edges on light and dark surfaces. For print and PDF, check physical dimensions, font substitution, transparency and rasterized effects. For a static renderer, export the intended pose explicitly. Do not depend on the instant at which a converter samples an animation.

## Verify the result

### Review the delivered artifact

- Parse standalone output as XML. Confirm one SVG root in the SVG namespace, valid numbers and complete path syntax. XML parsing cannot detect every invalid path, style or rendering error.
- Compare framing, aspect ratio, silhouette, colors, text and public hooks with the source or requested changes. Resolve IDs, fragments and external dependencies. Render repeated inline instances together.
- Test the actual embedding at small, intended and large sizes. Include different aspect ratios, zoom, contrasting backgrounds and relevant device pixel ratios. Check edge pixels, joins, markers and effects.
- Inspect the accessible name, description, focus behavior and interaction in the host. Test static and reduced-motion states, missing resources and required renderer fallbacks.
- Compare the final export with the editable version. Record the contexts actually checked, discrepancies and unavailable checks. Keep visual judgments separate from parser results.

### Diagnose common failures

| Symptom | First inspection | Repair |
| --- | --- | --- |
| Blank image in a page | Check response type, XML errors, dimensions and external dependencies. | Restore a valid frame and self-contained base paint. |
| A path ends early | Find the first invalid command, missing operand or nonfinite coordinate. | Fix the generator and parse the full path again. |
| Second copy uses the first gradient | Inspect duplicate IDs and computed paint URLs. | Namespace each instance and rewrite all consumers. |
| Stroke disappears under a gradient | Inspect the geometry box for a zero dimension. | Switch to explicit user-space coordinates. |
| Shadow ends in a straight line | Inspect filter region, primitive bounds, parent clips and viewport in sequence. | Expand only the limiting region or adjust internal spacing. |
| Part jumps when animation starts | Compare original transforms, computed CSS, reference box and initial keyframe. | Keep placement on a parent and animate a local wrapper. |
| Optimized file looks right but controls fail | Compare public selectors, accessible relationships and timing references. | Protect the affected names and structure in the optimizer. |
| Text shifts after load | Compare font availability, baseline, anchor and measurement time. | Wait for the intended font, provide compatible fallbacks and remeasure. |
