---
name: record-evidence
description: "Map an existing website, web app or native app in Markdown. Use for page inventories, screen connections, visual structure, interactions and product purpose."
version: "0.4.0"
created: "2026-12-16"
updated: "2026-12-16"
author:
  - "Josua Mittelstaedt"
references:
  - "W3C"
  - "Google"
type: "skill"
status: "experimental"
---

# Record Evidence

Give a reader enough evidence to reconstruct how the current product works and why each page matters.

## Scope

Map an existing experience. Leave XML search indexes, proposed architectures, ratings and redesigns outside this workflow.

### Boundaries

Respect access and scope. Inspect safely with authorized accounts. Stop before purchases, messages, permission changes or data mutations unless specifically authorized. Record the visible control and mark the outcome untested. Remove secrets and personal data from routes, examples and evidence.

## Inputs

Require a product or evidence of its screens, such as a URL, local build, repository, recording or screenshots. Accept a scope, roles, tasks, version, prior map and output location. If nothing can be inspected, request the missing access or material.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

### 1. Inventory the experience

Run discovery and capture together. Before exploring, create `sources/inventory.json` beside `SITEMAP.md`. Track expected screenshots independently of the files you manage to save. Add each page and ordered flow step as soon as you discover it, with all required views pending. Update the inventory after each capture. Resume unfinished work from that list.

Use the caller’s scope or cover the whole accessible product. Reuse an existing map after checking version, role, platform and coverage. Preserve page IDs and refresh stale or missing evidence. Keep one map across nested workflows.

Inspect the running interface with available browser or app tools. Start at each entry point. Follow global, local and contextual navigation, menus, forms, tabs, dialogs, shortcuts and return paths. Compare discoveries with supplied routes, screen definitions, recordings and documentation. Queue each new destination until every in-scope path has a section or an explicit unresolved boundary. Report partial coverage and the remaining queue if exploration must stop.

Treat a distinct destination or independently meaningful task step as a page even without a URL change. Group repeated records under one parameterized page when only the data differs. List aliases and sampled instances. Keep transient states on their parent unless they introduce a separate task or navigation history. Split materially different role experiences. Give known but blocked pages their own limited sections.

Assign unique IDs such as P001, P002 and P1000. Save the discovered IDs as evidence before drafting. For each transition record source, trigger, conditions, result and destination. Check Back separately from parent navigation.

### 2. Capture and compare screens

Store all evidence there, including the inventory, screenshots, recordings, supplied images and supporting extracts. Copy only authorized, sanitized material. Leave originals untouched. Use unique, URL-safe filenames based on the page ID, view and state.

Take a screenshot of every accessible screen and every step of every in-scope flow at each required size. Capture the starting screen, then the visible result of each action before leaving it. Include menus, tabs, drawers, dialogs, wizard steps, validation, alternate branches, errors, recovery, cancellation and completion, even when the URL stays the same. Capture meaningful transient feedback while visible. Keep local states under their parent page. A route list, recording or written description cannot replace these images. For web pages, repeat discovery and capture at mobile, tablet and desktop sizes. Use requested sizes or default to 390 × 844, 768 × 1024 and 1440 × 900 CSS pixels respectively. Record actual dimensions, input mode and whether the device was emulated. For native apps capture each in-scope screen on its platform. Set the viewport before entering the flow. Replay from the same safe starting point at each size. Wait for stable content except for transient states. Save a distinct image file per step and view, for example `sources/P001-F01-S02-mobile.png`. Open it and check the actual screen, state, dimensions, legibility and privacy before marking it captured. Never resize a screenshot to represent another viewport. Reuse an existing image only after confirming the page, build, role, state and view match.

Keep role, data and starting state consistent. Repeat safe tasks across views and compare available actions, navigation paths, required steps, inputs, validation and outcomes. Add newly discovered destinations to the inventory. For each page describe what users can do differently and link the relevant captures or interaction records. For example, distinguish a filter behind an extra tap from a missing filter. Report “No functional differences observed” only for the tasks and views actually compared. Identify untested comparisons and why. Keep optional design notes separate.

### 3. Document each page

Apply [Write](../write/instructions.md) in Technical style. Fill [the Markdown template](templates/SITEMAP.md). Replace prompts and repeat the page block for every inventory ID. Use a level-two heading containing only the ID and link to it with a lowercase fragment as in the template. Include each page once in the index. Use those links throughout the map. Label external exits and unknown targets explicitly.

List each flow in action order, linking every step to its page. Start each image’s alt text or gap line with its page or step ID, a space and the view name. Embed each screenshot in its page section with descriptive alt text and a relative Markdown path under `sources/`. Link other evidence the same way. For each missing view, replace the image with “Unavailable” and a specific reason, including blocked access, unsafe capture or source-only inspection. Never synthesize missing views.

Record every visible control and discoverable interaction, including options inside menus, validation rules, disabled actions and non-navigation effects. Trace relevant loading, empty, populated, error, success and restricted states. Describe shared controls once and identify their scope in both directions.

Cite a screen, route and action sequence, recording timestamp, file location or supplied brief near each claim. Distinguish observed, source-defined, reported, inferred and unknown information. Static images establish appearance only. Code alone cannot verify rendering. Label strategic interpretations and explain their basis. A prominent button alone cannot establish business intent or user demand.

### 4. Reconcile the map

Compare the discovery queue, journey steps and actual files against the inventory, including states found at only one size. Revisit omissions and retry failed captures while safe. For a view-specific step, verify the alternative path at other sizes, capture its steps and explain where the original state is unavailable. Never bypass a safety stop. Report verified versus expected counts by view and list every outstanding ID, view and reason. Call coverage partial while any required capture or exploration remains unresolved, including when acting as a helper.

Match each outgoing transition to its destination’s ways in, including shared routes. Trace the main journeys in both directions, check loops, unreachable pages and dead ends, and explain discrepancies. Compare the index with the original inventory. Open every local evidence link from the saved report. Confirm the file is readable, sanitized and matches its page and view. Check for missing views and functional comparisons. Preserve genuine gaps. Pass the caller the map, relevant page IDs and limitations. Leave evaluation and product decisions to the caller.

### 5. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/record-evidence/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Save `SITEMAP.md` in the requested location or a fresh product-specific output folder. Deliver the report and its sibling `sources/` together. Save these fields in `sources/inventory.json`.

- `page_ids` lists all page IDs. `platforms` is `["web"]` for websites or a list of native platform names. Include both for mixed scope.
- `flows` maps each flow ID to an ordered array of steps. Each step has a unique `id` such as `F01-S02`, a parent `page` such as `P001` and an `action` describing the trigger and visible result. List branches separately. Use an empty object only for a static inventory with no flows and explain why in the report.
- `views` has an entry for every page ID and every step ID. Map each required view (mobile, tablet and desktop for web, platform names for native) to its relative image path or null for a documented gap.

If saving is unavailable, return Markdown inline and disclose missing files without broken links. For standalone checks supply the full document as `outputs.main` and the inventory as `evidence.page_ids`, `evidence.platforms`, `evidence.flows` and `evidence.views`. Supply the relative paths of verified files as `evidence.files`.
