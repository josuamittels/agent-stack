---
name: "research-workflow"
description: "Fixed document structures, phase completion requirements, and Research handoff ownership."
version: "3.0.0"
created: "2026-10-30"
updated: "2026-12-12"
author:
  - "Josua Mittelstaedt"
references:
  - "Federico De Ponte"
type: "reference"
status: "stable"
---

# Research workflow and handoffs

Read before starting or resuming a report. Research coordinates the question realm, discovery, dossiers, argument iterations and final article. Interrogate owns source reading and faithful source-level preparation. All model work runs in the caller's context; helpers never generate findings or contact a model.

## Fixed structures

The [structures template](../templates/structures.json) owns section IDs and order for both research-report and literature-review.

| Section | Purpose |
| --- | --- |
| Abstract | Compact standalone question, actual approach, principal answer, contribution and decisive limits. Finalize after the body. |
| Introduction | Develop Common Ground, Complication, Concern, Course of Action and Contribution, with the context and prior work the intended reader needs. |
| Methods | Describe actual question development, scholarly/web discovery, source qualification, Interrogate preparation, synthesis, refinements and limits. Reference Agent Stack and the actual stack/skill versions used. |
| Results | Present and synthesize dossier-grounded evidence in the sequence needed to answer the questions. A review includes an evidence overview, themes, convergences, disagreements and gaps here. |
| Discussion | Explain the contribution, contextual and competing explanations, implications, and source-level and report-level limitations. |
| Conclusion | Answer the opening question and state the supported change in understanding with its essential bounds. |
| References | Original consulted works cited through the deterministic citation processor. Preserve indirect attribution. |

Top-level headings retain these English labels in this revision; prose uses the configured report language. Topic-specific headings use level 3 or deeper. Follow the language guide's academic writing conventions and pass the five introduction functions and developed-paragraph target to Write in every language. A venue requiring another top-level structure needs an explicit contract change.

## Develop the realm of interest

Begin with the user's question and the knowledge its intended readers can reasonably bring. Invoke Mind Wandering to explore relevant perspectives, temporal and causal sequences, scale, institutions, material and social conditions, formative influences where relevant, affected voices, incentives, alternatives and counterfactual questions. These are exploratory lenses, not assumptions about what the evidence will show. Keep questions that help explain the main issue, rank their roles and explicitly defer or exclude tangents.

Save questions.json before discovery. Each active question needs a stable ID, text, relationship to the main question, descriptive/contextual/explanatory/comparative/critical role, core/supporting/exploratory priority, reason and scope status. Broadening should expose dependencies a narrow first query would miss. Revise the realm as dossiers and argument critiques reveal new questions; preserve IDs and the history captured in argument snapshots.

## Source discovery and preparation

Use Research Literature for scholarly discovery under its journal rules. Research evaluates whether non-academic sources could contribute direct evidence, needed context or a serious challenge. When useful, browse through available host web search and page-reading tools to original publishers, archives, official and institutional records, credible reporting and relevant community sources. There is no implemented Research Web skill to invoke; report the actual host-tool route. Never use general web search to bypass journal eligibility or scholarly identity verification.

Record every query and source's role, identity, date/version, authority for the particular question, method or evidential basis, interests, coverage and lineage. The shared gate retains scholarly identity checks for journal works and admits suitable non-journal publisher/archive records under its explicit primary-record path. Identity admission does not establish accuracy or usefulness. Interrogate supplies the source-level appraisal before synthesis.

Every included source receives its own Interrogate dossier and receipt for the active question set, including honest partial-access or no-relevant-material outcomes. Relevant context, examples, specifics, numbers and conditions belong in dossiers even when the final report uses only part of them. Preserve the actual material capture. Research reads the dossiers and metadata; it sends source corrections and additional reading needs back to Interrogate. The original source is the correction authority and the dossier is the canonical synthesis input.

Register versioned dossier directories in interrogations.json. Run the interrogations helper to validate receipts and derive appraisals.json from Markdown evidence items. Claims reference those derived findings. The cache is never a separate evidence authority or a place to invent or restyle source findings. Any mismatch or changed question/material/dossier requires re-interrogation or a regenerated cache before acceptance.

## Argument iterations

1. Write a connected, concrete argument from the current dossiers. Develop the answer, premises, context, relationships, competing accounts and qualifications in prose. Cite evidence with [[source_id#item_id]]. A heading list or collection of claims is not a written argument. Keep this stage economical; the final article later develops explanations for its reader.
2. Critique the actual draft for question coverage, explanatory chain, counterevidence, dossier fidelity and reader context. Record the passage or missing link, the question it raises, why it affects the answer, and which evidence could address it. Preserve contrary findings. An unasked rebuttal, unexplained relationship or generic caveat can reveal a missing question or premise.
3. For an actionable gap, search through Research Literature, host web tools or both, or ask Interrogate to revisit an existing source. When a critique proposes a genuinely new question, attach it to the existing parent question_id with a proposed_question_id. Record this round before adding the proposal to the next realm revision. Group related gaps into a focused supplementary pass. Keep the original depth, journal rules, inclusion criteria, raw candidates and frozen deep citation graph. Run the gate with sequential supplement_001, supplement_002 pass records as described in [supplementary qualification](../../research-literature/references/qualification-gate.md#question-driven-supplementary-searches).
4. Interrogate new sources and expand older dossiers for the revised question realm. Preserve consumed revisions, source locations and useful existing item IDs. Regenerate the appraisal cache and claims. Write the next argument from those current inputs, then critique it again. Each record-argument call preserves the prose, actual critique, full question snapshot and dossier receipt/hash snapshot. Keep earlier drafts rather than overwriting them.
5. Quick/light allows one refinement after the initial argument, normal up to two, deep/thorough up to four. These are maximum useful refinement opportunities, not quotas. Stop sooner for no actionable gap, no useful new evidence, inaccessible material or a stated effort/deadline boundary. Do not generate nominal questions or empty searches to fill a cycle. Record what remained unresolved and how it bounds the answer. Deep's separate one-hop citation expansion never restarts from supplementary sources.
6. Accept the final argument when the critique finds its premises adequately supported within scope. Use bounded acceptance when material limits remain. Record concrete limitations instead of silently turning an unknown into an answer. Before drafting the report, validate the current accepted argument, its question snapshot and dossier versions. If report drafting reveals a consequential new gap, deliberately reopen the iteration ledger, preserve earlier acceptances and continue within the remaining depth budget.

The one source-count top-up, deep citation expansion, argument refinement and two permitted manuscript-repair passes serve different purposes. Preserve each history. Reaching a numerical target does not close an explanatory gap. Dossier receipts and completed critique fields cannot establish that an argument is convincing.

## Write handoff and development

For the working argument, supply the question realm, current dossier items, claims, necessary context and the economical argument-draft purpose. For the report, also supply the accepted written argument, reader knowledge, prior section context, section purpose and budget, source/citation map, unresolved limits and the requested academic development.

The final report uses space to teach the subject and make reasoning assessable. Its Introduction performs the five functions with developed paragraphs rather than a two-paragraph announcement. Across the body, use the academic guide's default target of at least six sentences and at most 200 words per paragraph, with a clear key sentence first and relevant development afterward. Abstracts and genuinely constrained formats use the guide's exceptions. Preserve useful explanation, supported examples, specifics and narrative connections; remove repetition and empty claims. These prose standards belong in the language guide, not numerical quality scores.

Methods describes the report's own work separately from procedures in included studies. Reference the public Agent Stack repository and the actual stack/skill versions from methods-provenance.json. Record only skills actually used. Do not invent a version for an unavailable skill or web tool. The helper's methods-note supplies exact version text; the writer explains the actual uses. This software reference does not count as a substantive evidence source.

## Phase acceptance and recovery

| Phase | Acceptance condition |
| --- | --- |
| Brief | Bounded brief, reader context, method and planned outside check; broad question realm with explicit priorities; actual Research provenance. |
| Discovery | Raw candidates and outcomes retained; current handoff-ready gate; supplied inputs accounted for; frozen graph complete or honestly limited in deep mode. |
| Evidence | Every included source has a current sealed dossier; appraisals derive exactly from those items; claims have supporting/contrary finding links. |
| Argument | Preserved written argument rounds and actual critiques; current final acceptance; question/dossier snapshots and citations consistent within the depth budget. |
| Outline | Seven-section contract, source/claim assignments, section context and word budgets, current argument plan and citation keys. |
| Draft | Prescribed section headings, developed manuscript and Methods reference to the actual stack and skill versions. |
| Review | Actual argument and citation reviews on current manuscript/pipeline hashes; critical/major issues resolved or an explicit blocked/provisional result. |
| Final | Current compiled citations and cited inventory, requested exports with receipts and actual Word/PDF page inspection. |

Before assembly, numbered section files own prose; afterward draft.md is canonical. Reassembly with --replace deliberately replaces later edits. Preserve earlier dossier and argument revisions once consumed. Updating evidence, questions, appraisals, argument history or method provenance invalidates dependent review hashes and requires fresh acceptance, compilation and exports. Keep mechanical and semantic limits distinct.
