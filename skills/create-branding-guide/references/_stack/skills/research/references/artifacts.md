---
name: "research-artifacts"
description: "Required project artifacts, JSON record fields, provenance, and completion states for repeatable Research runs."
version: "4.2.0"
created: "2026-10-30"
updated: "2026-12-13"
author:
  - "Josua Mittelstaedt"
references:
  - "Federico De Ponte"
  - "Pandoc"
type: "reference"
status: "stable"
---

# Research artifact contracts

Read before completing records. Templates and helpers define schema version 1 for the current Research contract. Earlier projects need explicit migration. Missing data remains null or an empty list; pending scaffolds are not completed research. Use [Interrogate's dossier contract](../../interrogate/references/dossier.md) for source evidence and [the Literature gate](../../research-literature/references/qualification-gate.md) for identity and discovery receipts.

## Project records

| Artifact | Required content |
| --- | --- |
| `delegations/<task-id>/request.md` / `result.md` and input snapshots | Research-owned task assignment, exact instruction path, frozen input hashes, writable destinations, actual worker/fallback status, artifact paths, limits and follow-up questions under the [worker contract](workflow.md#delegate-source-preparation). Keep these working records outside final deliverables; existing domain receipts remain authoritative. |
| brief.json | Original request, topic, bounded question, scope, audience, language, field, canonical depth, formats, style, terminology, actual method, planned/observed outside check, assumptions, source_requests and resolved constraints with provenance. |
| questions.json | Main question, realm_of_interest, breadth_review with actual moves and selection_rationale, and questions with stable question_id, text, parent_id, role, priority, why_needed and active/deferred/out_of_scope status. At least one active core question. Parent links cannot cycle. |
| retrieved-sources.json / literature-contract.json | Original raw candidates, requested-input/search receipts, criteria, journal rules, depth/targets and actual search-pass history. Preserve rejected and inaccessible leads. |
| source-gate.json / sources.json / sources.md | Current gate receipt and its exact generated qualified pool/readable list. Scholarly and primary-record identity bases remain distinguishable. |
| citation-candidates.json | Deep-only frozen initial citation graph and candidate dispositions; untouched pending scaffold at other depths. Preserve initial anchors and one-hop scope. |
| interrogations.json | Schema, status and entries with source_id and project-relative directory for the current versioned dossier of every included source. Exactly one current entry per source. |
| interrogations/.../dossier.md, record.json, receipt.json | Canonical evidence text, locator/question/appraisal index and sealed Interrogate receipt. Keep actual material captures and older consumed revisions. |
| appraisals.json | Derived cache produced by interrogations. It binds sources/questions and dossier snapshots; each finding uses its dossier item ID, exact Markdown body, original locator, kind, attribution, direct/indirect basis and question IDs. Do not hand-author it. |
| claims.json | Supported/qualified propositions linked through source_id/finding_id to dossier-derived findings; supporting and contrary evidence plus necessary qualifications. |
| iterations.json | Preserved ordered argument rounds with argument/critique paths and hashes, question/evidence snapshot paths and hashes, actual search_passes, decision/rationale and current final_argument. |
| arguments/NN.md / NN-review.json | Fully written economical argument with [[source_id#item_id]] citations, and its actual critique. Keep each version. |
| arguments/NN-questions.json / NN-evidence.json | Immutable full question snapshot and list of dossier identities, paths, item IDs, receipt/content hashes and Interrogate provenance used by that round. |
| methods-provenance.json | Public source_url, actual stack_version and actual used skills with name, version, instruction_sha256 and nonempty uses. Init records Research; record-method adds actual uses, including local Write guidance; dossier sync imports Interrogate receipt versions. Worker aliases stay in delegation records, not in place of canonical skill names. |
| argument-plan.json / outline.json | Reader knowledge, necessary context, main question, provisional contribution, ordered explanatory steps/gaps, and fixed article sections with purpose, sources/claims, inclusive word budget and neighboring context. These complement the written argument. |
| argument-review.json / citation-review.json | Actual report reviews, draft and complete input hashes, checks, issues and manuscript-repair count. These are separate from argument-round critiques. |
| exports.json | Conversion receipts, input/output/asset hashes, backend, PDF template/cover/font input hashes and mechanical PDF inspection results. |

## Constraints and defaults

Each constraint is exactly {value, source}, with source request or skill_default. Explicit request bounds override defaults. Use Research's [depth defaults](../instructions.md#inputs) for report words and the caller's resolved cited-source bounds; discovery targets come from the Literature contract. References count toward the report word bound. Working dossiers and argument drafts do not. Journal fields retain Research Literature's authoritative thresholds and explicit override policy. requested_formats agrees with brief.formats. Both contain only md or pdf; the default is md. PDF cover details are optional current-project values supplied through --pdf-metadata, never inherited from a reference document.

Depth is quick/normal/deep in records. The CLI accepts light as quick and thorough as deep. Argument refinement opportunities are one/two/four respectively, following the initial draft. These are maximum useful cycles, not a requirement to perform an empty search. The initial count-shortfall top-up remains separate. brief.constraints.argument_refinements records the one/two/four default or an explicit nonnegative request override, each with provenance.

## Dossier-derived findings and claims

Every source in the qualified pool needs a current dossier, even when it yields no useful item and will not be cited. An honest metadata-only or unavailable dossier supplies no extracted findings. Full-text, excerpt and abstract inspection retain their actual limits. A claim requires a unique claim_id, text, supported/qualified status, supports and contradicts arrays of {source_id, finding_id}, and a qualification when needed. Findings identify actual dossier items and original locators. A script checks these links; it cannot judge whether evidence supports the proposition.

Changing a dossier or question set makes the appraisal cache stale. Re-interrogate as needed, register the current version and regenerate the cache. Consumed dossier directories are preserved for earlier argument snapshots. New questions need coverage rechecking, not assumed applicability of the old summary.

## Argument rounds and critiques

Each critique has schema_version 1, complete status, checks for question_coverage, explanatory_chain, counterevidence, dossier_fidelity and reader_context, each checked with concrete evidence, plus gaps, decision and rationale. A gap names a known active question_id, the question, evidence_needed, route literature/web/interrogate/none, disposition search/reinterrogate/answered/limited/out_of_scope and reason. For a newly discovered subquestion, retain the current parent question_id and add a distinct proposed_question_id. Record the critique and its current snapshots first, then add the proposed question to the next realm revision.

Record the critique of draft N before updating the question realm or evidence for draft N+1. record-argument preserves the actual draft, critique and their current inputs. A refine decision leaves the ledger pending. Accept requires no unresolved material gap; bounded allows explicitly limited gaps. Both final states reject outstanding search/reinterrogate work. To extend a previously accepted history after a new consequential gap, deliberately set the ledger pending and clear final_argument while preserving prior rounds. Stay within the remaining depth budget or obtain an explicit scope/depth change.

## Argument plan and report reviews

Argument-plan steps retain unique step_id, question, why_here, adds and known claim_ids. Gaps retain unique gap_id, affected step_id, question, why_needed, evidence_needed, actual search_passes, outcome and answered/limited/out_of_scope status before article drafting. The written argument carries the developed reasoning; this plan maps its organization and remaining boundaries.

Report argument checks cover question_answered, claim_strength, counterevidence, cross_section_consistency, reader_progression, explanatory_completeness and outside_check. Citation checks cover source_identity, claim_support, quotations_and_numbers, locators and bibliography. Each completed check records concrete evidence or a justified non-applicability. Issues require passage, severity, problem, status and actual correction when resolved. Open critical/major issues block final acceptance. The two substantive repair-pass cap applies to the manuscript, not to the earlier argument-development cycles.

Review inputs include brief, questions, source records/gate/graph, current dossiers, derived appraisals, claims, argument plan, iterations, outline and methods provenance. Current argument validation checks preserved historical snapshots and latest-input freshness. Do not edit hashes to manufacture a completed review.

## Source and bibliography metadata

Preserve unique source_id, title, explicit publication_type, actual retrieval provenance, provider IDs, version/date, access status and conflicting fields. Journal works retain journal_title, issns and article_url. Preserve full author names as literal strings or verified CSL name objects; never guess family/given boundaries. Optional DOI, year, volume, issue, pages, publisher and richer CSL fields remain missing when unavailable. Citation keys are generated from source IDs, not typed or guessed.

The generated bibliography includes actual cited works only. Cite indirectly reported material with its consulted-source chain; a dossier's internal original-document mention does not establish independent inspection. The Methods hyperlink and actual Agent Stack versions are methodology provenance, separate from substantive-source counts.

## Deep citation and gate records

Research consumes the graph and qualification records under [Research Literature's secondary-discovery contract](../../research-literature/references/secondary-discovery.md) and [gate contract](../../research-literature/references/qualification-gate.md). Those references own seed eligibility, ranking, identity resolution, exemptions, pass limits and receipt fields. Research's adapters validate and store those outputs without defining a second discovery policy.

Retain source-gate.initial.json and gate-input.initial.json, the corresponding top_up files if used, and every source-gate.supplement_NNN.json / gate-input.supplement_NNN.json pair. Source search_pass is initial, top_up or the actual supplement_NNN; secondary discovery remains a separate deep graph annotation. Current receipts bind raw inventory, contract, graph, qualified pool and readable list. An honest shortfall after the one count top-up is a coverage limit, not permission to fabricate or cite unqualified evidence.
