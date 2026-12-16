---
name: "research-cli"
description: "Offline CLI inputs, outputs, dependency checks, replacement rules, and phase validation commands for Research."
version: "4.1.0"
created: "2026-10-30"
updated: "2026-12-13"
author:
  - "Josua Mittelstaedt"
references:
  - "Pandoc"
type: "reference"
status: "stable"
---

# Research CLI operations

Read before running research.py. Use Python 3.10+ and the standard library. Pandoc with citeproc is additionally required for citation parsing/compilation and export. Helpers make no retrieval or model calls. Do not install unavailable dependencies automatically. Commands below run from the repository root and use illustrative task-local paths.

## Initialize and frame

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" init --project /private/tmp/research-project --topic 'Question to research' --request 'Original request' --depth normal
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" doctor --formats md
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" record-method --project /private/tmp/research-project --skill mind-wandering --use 'Question realm development'
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" validate --project /private/tmp/research-project --phase brief
```

Complete the brief and question realm before validation. Only record a skill after actually using it. Init records Research itself. Depth accepts quick/normal/deep, plus light and thorough aliases. Journal selection is a separate lenient/default/strict choice. Omit --formats and --journal-preset when those are skill defaults so provenance remains correct. Repeat --source or --author to preserve original supplied inputs. Metadata is never retrieval.

## Discover and prepare dossiers

Use the [worker contract](workflow.md#delegate-source-preparation) to dispatch the librarian and source-specific sherlock jobs through actual host tools. These Python helpers never spawn agents. Research applies Write locally and owns its manuscript. Collect actual scholarly and useful non-academic candidates through the owning workflow, preserve raw records and qualify them with [the Literature gate](../../research-literature/references/qualification-gate.md). Use Research Literature's gate/secondary-discovery contracts for staged actions and pass accounting. Research's rank-references command is a project adapter to its offline ranker.

Invoke [Interrogate](../../interrogate/instructions.md) for every included source and follow its [dossier commands](../../interrogate/references/dossier.md). Register current versioned directories in interrogations.json, then derive the cache:

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" interrogations --project /private/tmp/research-project --replace
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" validate --project /private/tmp/research-project --phase evidence
```

The cache is generated only from current sealed dossier items. Complete claims.json with links to those items before evidence validation. The sync helper imports actual Interrogate versions from their receipts. Preserve consumed dossier revisions rather than editing them underneath older argument snapshots.

## Record written arguments and critiques

Write arguments/01.md and its actual arguments/01-review.json using the owned templates. Evidence citations use [[source_id#item_id]]. A report citation key belongs to the later manuscript, not to this internal item notation. Record the argument while its question realm and dossier inputs are still current, before conducting the next round's searches or expanding questions.

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" record-argument --project /private/tmp/research-project --argument arguments/01.md --critique arguments/01-review.json
```

A refine decision leaves iterations.json pending. Conduct the recorded gap searches, qualify and interrogate additions, refresh earlier dossier coverage, regenerate appraisals/claims, then write the next argument and critique. Pass --search-pass supplement_001 when recording a draft informed by that actual pass. The helper preserves full question and dossier snapshots. Quick/light permits at most one refinement, normal two, deep/thorough four after the initial draft. No-actionable-gap and access/effort limits can stop earlier. The final critique accepts or bounds the argument.

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" validate --project /private/tmp/research-project --phase argument
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" citations --project /private/tmp/research-project --prepare
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" validate --project /private/tmp/research-project --phase outline
```

Fill the outline and argument plan from the accepted written argument. A later consequential gap can deliberately reopen iterations.json by setting status pending and final_argument null while preserving all previous rounds. Refresh the final argument and inputs before returning to article acceptance. An exhausted depth budget needs an explicit depth/scope change, not a hidden extra round.

## Methods provenance, assembly and export

Use record-method for each actual skill use, including locally applied Write and librarian-executed Research Literature. Record research-literature and interrogate by their canonical names; retain worker labels and actual IDs in delegation manifests. It reads the actual instruction version and hash. Never enumerate packaged dependencies as if they ran. The helper renders the public Agent Stack reference and recorded versions:

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" record-method --project /private/tmp/research-project --skill write --use 'Article drafting and academic prose development'
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" methods-note --project /private/tmp/research-project
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" assemble --project /private/tmp/research-project
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" validate --project /private/tmp/research-project --phase draft
```

Integrate the version text into Methods with an explanation of what each skill did. Describe actual web searches without inventing a Browse Web skill/version. After assembly draft.md is canonical. Reassembly --replace deliberately replaces later edits.

Perform the actual report reviews and polish, run draft validation again for current draft/input hashes, complete both review records and compile:

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" validate --project /private/tmp/research-project --phase review
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" citations --project /private/tmp/research-project --replace
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" validate --project /private/tmp/research-project --phase final
```

Final validation also requires all requested exports. See [export requirements](export.md). PDF uses an explicit host-resolved bundled LibreOffice executable with the bundled A4 template and mechanical export checks. Research accepts template-based formatting without opening or rendering the generated PDF. Missing dependencies remain unavailable, never silently replaced. Pandoc paths can use --pandoc. Citation styles use the bundled apa/apa7 or an explicit local CSL file.

## Commands and failure behavior

Init refuses a nonempty existing project. --resume preserves matching topic/type and required artifacts; it does not migrate old records. record-argument refuses overwritten history/snapshots and checks the depth budget, current dossier citations and actual critique fields. interrogations deliberately replaces the generated appraisal cache with --replace. Citation/export replacement stays explicit. Export cannot overwrite its input.

All operations print JSON with schema_version, status and outputs or an error. Exit 0 means the mechanical operation succeeded, 1 means invalid input/stale evidence/failed conversion and 2 means an unavailable dependency. --help is conventional CLI help. A receipt is not a research-quality verdict.

Pandoc citation keys are generated from source IDs. Use those exact keys in supported claims, including checked original locators. Unknown keys and [@MISSING] block compilation. Unresolved-source markers are working-draft signals, not final citations. Portable exports preserve supported Markdown content and local assets; unsupported raw markup fails explicitly.

## Explicit migration

Research 4.2 accepts PDFs through the configured template and mechanical checks. Existing visual_review and visual_review_evidence receipt fields are historical annotations and no longer gate delivery; preserve them when retaining an older receipt. New exports omit those fields. Current manuscript, output, asset, template, cover and font hashes remain required.

Research 4.x supports only md and pdf and defaults new projects to md. For a 3.x project with chat, latex or docx in brief.formats, preserve the old records, deliberately choose md or pdf, update both brief.formats and its requested_formats constraint with the actual request/default provenance, and refresh argument/review snapshots affected by the brief change. Do not silently relabel an explicitly requested legacy format as a new request. PDF exports need current template-bearing receipts and mechanical checks. The previous --reference-doc styling override is replaced by the bundled A4 template and optional --pdf-metadata cover fields.

For a Research 2.x or earlier project, create a new project rather than resetting its records. Preserve the old brief, source/search evidence and manuscript as provenance. Complete the broad questions.json, interrogate every included source into versioned dossiers, derive the appraisal cache and remap claims to item IDs. Write and critique actual argument drafts, record their snapshots, create methods provenance from actual used versions, and redistribute article prose into the seven section files. Requalify moved source records against the new paths, regenerate citation keys, assemble, review and export. Old report or search receipts do not certify new locations, dossiers or arguments.

Source and word default changes affect new runs; preserve explicit request overrides. Do not silently relabel old light/default/thorough records: deliberately map light to quick, default to normal, thorough to deep and reconcile skill-default bounds when migrating. Dossier material or question changes require current coverage, fresh argument acceptance and downstream review/export receipts.
