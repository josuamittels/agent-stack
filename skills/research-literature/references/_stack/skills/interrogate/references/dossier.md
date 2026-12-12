---
name: "interrogate-dossier"
description: "Question-led dossier fields, stable item citations, material capture, revision and offline validation contracts."
version: "0.1.0"
created: "2026-12-12"
updated: "2026-12-12"
author:
  - "Josua Mittelstaedt"
references:
  - "World Wide Web Consortium"
  - "National Health and Medical Research Council"
type: "reference"
status: "experimental"
---

# Dossier contract

Read before creating or revising a dossier. dossier.md is the synthesis evidence text. record.json indexes its items and source-level appraisal. receipt.json binds both to the current questions and actual inspected material. A receipt proves consistency of saved records, not that extraction was accurate or complete.

## Inputs and initialization

Use Python 3.10+ and the standard-library helper. It performs no retrieval or model calls. Supply questions.json containing schema_version 1 and a questions array with unique question_id and text values. Research supplies its full question realm; standalone Interrogate prepares this file from the request. Questions marked deferred or out_of_scope need no coverage yet. Preserve their IDs when activating them later.

```sh
python "$AGENT_STACK_ROOT/skills/interrogate/scripts/interrogate.py" init --directory /absolute/dossier-v001 --source-id source-001 --title 'Verified source title' --source-url 'https://example.org/source' --questions /absolute/questions.json --material /absolute/inspected-source.pdf
```

The URL and title above are illustrative. Use the actual source values. Initialization refuses an existing directory. It copies no source text into a finding and leaves the index and dossier unfinished. For blocked access omit --material and record the actual attempt and unavailable content. For a captured web page, retain the inspected representation and headings; for a PDF retain the inspected file and distinguish printed/file pages; for audiovisual material retain a verified transcript or accessible capture with timestamps. The material path is private working provenance, not a report citation.

## Record fields

Complete schema_version 1 and status complete/limited/blocked. Preserve source_id, title, source_url, retrieval date, version_label, inspection full_text/excerpt/abstract/metadata and inspected_ranges. Material is either the initialized path/sha256 object or null for unavailable metadata-only inspection. Metadata-only records cannot contain evidence items. Limited access keeps the inaccessible range and inferential consequence explicit.

Items contain unique stable item_id values such as i001, nonempty original locator and attribution, kind observation/source_argument/context/method/limitation/interpretation/quotation, basis direct/indirect, and one or more active question_ids. Headings in dossier.md are exactly `### i001 {#i001}` for the corresponding ID. The body contains the actual paraphrase or permitted quotation, attribution, source citation and that exact locator. The seal helper derives body hashes instead of inventing source support. Internal synthesis references use `[[source_id#item_id]]`; the source_id identifies this dossier's actual consulted work. An indirectly reported document does not become an independently inspected source.

Coverage has exactly one entry per active question: question_id, status addressed/partial/not_addressed/not_relevant/unavailable, item_ids and reason. Addressed/partial entries link at least one retained item; linked items must themselves map to that question. Other outcomes do not attach unrelated items. Appraisal fields purpose, basis, scope, interests and independence are explanatory text. reliable_for and limitations are lists. Follow-up questions and corrections are lists of nonempty text. Keep the same appraisal and question-coverage meaning visible in the Markdown sections.

## Seal, validate and revise

```sh
python "$AGENT_STACK_ROOT/skills/interrogate/scripts/interrogate.py" seal --directory /absolute/dossier-v001 --questions /absolute/questions.json
python "$AGENT_STACK_ROOT/skills/interrogate/scripts/interrogate.py" validate --directory /absolute/dossier-v001 --questions /absolute/questions.json
```

Seal checks completed fields, current question coverage, stable headings, source citations/locators and actual material. It writes receipt.json with dossier/index/question/material hashes and the Interrogate version and instruction hash actually used. --replace deliberately reseals a not-yet-consumed working revision after correction. Preserve a revision once cited in an argument snapshot. Use a new directory, increment its revision name and retain a correction note for later expansion or repair. Reusing an old receipt after an input changes is invalid.

Questions changing does not make old evidence false, but coverage must be rechecked. Re-interrogate against the new question file and preserve useful old items while adding overlooked context. Metadata alone or inaccessible content supports an honest blocked dossier, not extracted facts. A source with no relevant information can have no items and explicit not_addressed/not_relevant coverage. Research can account for that source without citing it as evidence.
