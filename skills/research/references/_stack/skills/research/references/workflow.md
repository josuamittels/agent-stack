---
name: "research-workflow"
description: "Fixed document structures, phase completion requirements, and Research handoff ownership."
version: "3.2.0"
created: "2026-10-30"
updated: "2026-12-13"
author:
  - "Josua Mittelstaedt"
references:
  - "Federico De Ponte"
  - "OpenAI"
type: "reference"
status: "stable"
---

# Research workflow and handoffs

Read before starting or resuming a report. Research coordinates the question realm, discovery, dossiers, argument iterations and final article. Interrogate owns source reading and faithful source-level preparation. Research keeps synthesis and writing in its own context and delegates source preparation through the worker contract below. Offline helpers never spawn agents, generate findings or contact a model.

## Ownership

| Owner | Defines | Research handoff or use |
| --- | --- | --- |
| Research | Main question and scope, selected question realm, cross-source claims, argument refinement, argument/article composition and polishing, report section/evidence contracts, Methods provenance and final acceptance. | Delegates source preparation, accepts specialist artifacts, and writes the report in the main context. |
| Mind Wandering | Creative exploration and return methods. | Receives the bounded question and returns candidate questions; Research selects and prioritizes them. |
| Research Literature and its references | Scholarly discovery, provider operations, bibliographic identity, journal selection, backward-reference expansion and qualification receipts. | Runs in the librarian worker for assigned discovery passes; returns complete records and receipts on disk. Host web discovery remains a separately assigned Research procedure. |
| Interrogate and its dossier contract | Reading one source, relevant extraction, source-level appraisal, original locators, coverage and source-dossier revisions. | Runs as sherlock for one assigned source/revision, returning a sealed dossier. Research routes corrections and expanded questions back to this role. |
| Write | Selecting and applying language/style guidance to the supplied writing contract. | Applied by Research in the main context to its own drafting and revision; no separate writer agent. |
| Shared Academic Writing guide and language additions | The shared guide owns academic framing, storytelling, explanatory development, introduction functions and revision. Language guides own language-specific expression. | Consulted through Write and used to review the resulting article; no parallel prose standard in Research. |
| Spawn Evals | Objective package setup, invocation and result semantics. | Receives the completed Research invocation; target checks consume specialist-owned mechanics without redefining their policy. |

A caller states required inputs, outputs and acceptance conditions. It links to the owner's procedure and returns corrections there. A shared record or adapter does not transfer method ownership. The tables below describe Research's artifact and orchestration contract, not replacement procedures for its helpers.

## Delegate source preparation

Use the host's internal subagent tools for these two roles when supported. **The librarian** executes Research Literature for a bounded discovery pass; **sherlock** executes Interrogate for one source and dossier revision. These are Research-owned role names, not renamed skills, new route destinations or installed agent profiles. Retain the canonical skill identifiers in records. Research itself develops questions, assesses cross-source claims, writes and critiques arguments, drafts sections, revises the article and accepts the final outputs. Apply Write, Mind Wandering and Think Deeper locally where the workflow calls for them; do not create a writer agent.

### Prepare a focused request

Fill the [delegation request template](../templates/delegation-request.md) under `delegations/<task-id>/request.md`. Save byte-preserved input snapshots there and record their hashes. Include the exact instruction path from the loaded Research package's dependency closure, project and output paths, question snapshot, assignment, settled constraints, source/pass IDs, and relevant access or credential-choice decisions. Keep secrets in the established provider configuration; do not paste them into prompts. Do not pass unrelated chat history, other sources' text or the whole manuscript.

For the librarian, include depth, unchanged journal rules and overrides, supplied works/authors with request IDs, source targets, per-question evidence needs, current pool/graph/receipt paths and the exact initial-only, final qualification, deep expansion or supplement_NNN assignment. Research decides whether non-academic discovery is useful. If assigning that work to the same agent, include it as a separate bounded Research host-web task with the applicable instructions from this workflow. It does not broaden Research Literature's scholarly discovery scope or permit bypassing its provider/journal rules.

For sherlock, include one stable source ID, verified identity, accessible location or captured material, the whole active question snapshot, relevant gaps, language and intended role, and one exclusive versioned directory under interrogations/. Preserve the richness required by Interrogate; context saving must not remove useful evidence or qualifications from the dossier.

### Dispatch and isolate writes

Start the worker with a fresh context. On hosts exposing fork_turns, select none. Pass the request path and a short execution instruction rather than forking the full conversation or loading the worker's detailed procedures into the parent. Use librarian as the task label for the librarian, and sherlock with a unique source/task suffix for concurrent source jobs; record the actual host identifier returned. Keep the host's model defaults unless the user or applicable instructions choose otherwise. Do not invent a dispatch command or imply that an alias registers a native integration.

Use one active librarian writer for each discovery pass. Assign the exact discovery inventory, graph, gate and search-receipt destinations it may update, preserving earlier pass records under the specialist contract. Prefer the final agreed paths for path-bound gate artifacts; moving them requires deliberate requalification at the new paths. Research does not edit those assigned outputs concurrently or consume incomplete returns.

Run independent sherlock jobs in parallel within actual host capacity, queuing the rest. Each writes only its own dossier revision, material capture and task result. Research alone updates brief.json, questions.json, interrogations.json, derived caches, claims, argument/section files, reviews, methods provenance and export records. Workers do not write those shared coordination files, spawn further workers, or draft the report. Never run two writers against the same source revision or discovery receipt. Wait for the required returns before advancing the dependent phase; continue only independent work while a worker runs.

### Collect and accept returns

Each worker writes a compact result.md with status, task/phase/source IDs, actual skill version and instruction hash, input snapshot hashes, absolute output/receipt paths, consequential limits, failures and follow-up questions. Its final message contains status and that manifest path. Full provider records, search histories, source captures, dossier text and locators stay in their specialist artifacts. A short chat reply does not replace those artifacts.

Check the returned files, source IDs, actual skill provenance and specialist receipts against the assignment and current question set. Register accepted dossiers and derive caches through the existing helpers. Read the actual relevant dossier items, their surrounding context and contrary evidence when developing a claim; never synthesize from worker chat summaries alone. Load dossiers by question or report section rather than dumping all raw sources and provider logs into the main context. Retain the full question-coverage indexes and unresolved gaps so selective loading cannot hide a consequential omission.

Consumed snapshots and dossier revisions remain immutable. If questions, scope or material change while work is in flight, preserve the old return and request the required expansion or correction against a new snapshot/revision before accepting it as current. Send discovery gaps back to the librarian and source-reading gaps to sherlock through the same bounded protocol at every refinement round.

### Capabilities, decisions and provenance

Check that the host provides internal subagent dispatch, the needed tools, shared files or supported artifact transfer, and access within the task's permissions. If a worker cannot use a needed tool or source, it returns the exact blocker and any completed artifacts. Research handles user-owned questions once through the normal clarification procedure and sends the settled decision back; workers do not infer consent or independently interview the user. Parallel agents and names do not grant credentials or permission.

When delegation or file transfer is unavailable, state that limitation and execute the same specialist procedure serially in the main context with the same artifacts; record the inline fallback and its lost context isolation. Do not describe this as a subagent run. Keep source-access limits explicit instead of replacing unavailable reading with metadata guesses.

Keep request/result manifests and actual agent IDs under delegations/. Record the canonical Research Literature/Interrogate versions actually used in methods-provenance.json through the existing mechanisms, and record Write when Research applies it locally. Role labels do not become skill names or substitute for versions. Methods explains actual delegated discovery/source preparation and parent-authored synthesis/writing, including a fallback when used. Separate agents do not establish independent peer review or scientific validity. The [official subagent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents) is supporting host guidance; actual available tools determine execution.

## Fixed structures

The [structures template](../templates/structures.json) owns section IDs and order for both research-report and literature-review.

| Section | Purpose |
| --- | --- |
| Abstract | Compact standalone question, actual approach, principal answer, contribution and decisive limits. Finalize after the body. |
| Introduction | Establish the article's bounded question, context and contribution; Write applies the language guide's introduction conventions. |
| Methods | Describe actual question development, scholarly/web discovery, source qualification, Interrogate preparation, synthesis, refinements and limits. Reference Agent Stack and the actual stack/skill versions used. |
| Results | Present and synthesize dossier-grounded evidence in the sequence needed to answer the questions. A review includes an evidence overview, themes, convergences, disagreements and gaps here. |
| Discussion | Explain the contribution, contextual and competing explanations, implications, and source-level and report-level limitations. |
| Conclusion | Answer the opening question and state the supported change in understanding with its essential bounds. |
| References | Original works represented by accepted source dossiers and cited through the deterministic citation processor. Preserve indirect attribution. |

Top-level headings retain these English labels in this revision; prose uses the configured report language. Topic-specific headings use level 3 or deeper. Apply Write locally to load and use the relevant academic language guidance for the report language. A venue requiring another top-level structure needs an explicit contract change.

## Develop the realm of interest

Begin with the user's question and the knowledge its intended readers can reasonably bring. Request candidate questions from Mind Wandering using the bounded question, context and fixed scope. For research relevance, consider what the main answer needs about antecedents and consequences, mechanisms, social/material/institutional context, formative influences, affected voices and competing explanations where applicable. These are evidence needs for Research to select, not an alternative creative procedure or assumed findings. Keep questions that help explain the main issue, rank their roles and explicitly defer or exclude tangents.

Save questions.json before discovery. Each active question needs a stable ID, text, relationship to the main question, descriptive/contextual/explanatory/comparative/critical role, core/supporting/exploratory priority, reason and scope status. Broadening should expose dependencies a narrow first query would miss. Revise the realm as dossiers and argument critiques reveal new questions; preserve IDs and the history captured in argument snapshots.

## Source discovery and preparation

Use Research Literature for scholarly discovery under its journal rules. Research evaluates whether non-academic sources could contribute direct evidence, needed context or a serious challenge. When useful, browse through available host web search and page-reading tools to original publishers, archives, official and institutional records, credible reporting and relevant community sources. There is no implemented Research Web skill to invoke; report the actual host-tool route. Never use general web search to bypass journal eligibility or scholarly identity verification.

Record every discovery query and candidate's provisional role, identity and date/version. Include unresolved content-level questions in the Interrogate handoff. The shared gate retains scholarly identity checks for journal works and admits suitable non-journal publisher/archive records under its explicit primary-record path. Identity admission does not establish accuracy or usefulness. Interrogate supplies the source-level appraisal before synthesis.

Every included source receives its own Interrogate dossier and receipt for the active question set, including honest partial-access or no-relevant-material outcomes. Relevant context, examples, specifics, numbers and conditions belong in dossiers even when the final report uses only part of them. Preserve the actual material capture. Research reads the dossiers and metadata; it sends source corrections and additional reading needs back to Interrogate. The original source is the correction authority and the dossier is the canonical synthesis input.

Register versioned dossier directories in interrogations.json. Run the interrogations helper to validate receipts and derive appraisals.json from Markdown evidence items. Claims reference those derived findings. The cache is never a separate evidence authority or a place to invent or restyle source findings. Any mismatch or changed question/material/dossier requires re-interrogation or a regenerated cache before acceptance.

## Argument iterations

1. Write a connected, concrete argument from the current dossiers. Develop the answer, premises, context, relationships, competing accounts and qualifications in prose. Cite evidence with [[source_id#item_id]]. A heading list or collection of claims is not a written argument. Keep this stage economical; the final article later develops explanations for its reader.
2. Critique the actual draft for question coverage, explanatory chain, counterevidence, dossier fidelity and reader context. Record the passage or missing link, the question it raises, why it affects the answer, and which evidence could address it. Preserve contrary findings. An unasked rebuttal, unexplained relationship or generic caveat can reveal a missing question or premise.
3. For an actionable gap, assign a bounded librarian discovery pass through Research Literature, the Research host-web route or both, or ask sherlock to revisit an existing source through Interrogate. When a critique proposes a genuinely new question, attach it to the existing parent question_id with a proposed_question_id. Record this round before adding the proposal to the next realm revision. Group related gaps into a focused supplementary pass. Keep the original depth, journal rules, inclusion criteria, raw candidates and frozen deep citation graph. Run the gate with sequential supplement_001, supplement_002 pass records as described in [supplementary qualification](../../research-literature/references/qualification-gate.md#question-driven-supplementary-searches).
4. Interrogate new sources and expand older dossiers for the revised question realm. Preserve consumed revisions, source locations and useful existing item IDs. Regenerate the appraisal cache and claims. Write the next argument from those current inputs, then critique it again. Each record-argument call preserves the prose, actual critique, full question snapshot and dossier receipt/hash snapshot. Keep earlier drafts rather than overwriting them.
5. Quick/light allows one refinement after the initial argument, normal up to two, deep/thorough up to four. These are maximum useful refinement opportunities, not quotas. Stop sooner for no actionable gap, no useful new evidence, inaccessible material or a stated effort/deadline boundary. Do not generate nominal questions or empty searches to fill a cycle. Record what remained unresolved and how it bounds the answer. Deep's separate one-hop citation expansion never restarts from supplementary sources.
6. Accept the final argument when the critique finds its premises adequately supported within scope. Use bounded acceptance when material limits remain. Record concrete limitations instead of silently turning an unknown into an answer. Before drafting the report, validate the current accepted argument, its question snapshot and dossier versions. If report drafting reveals a consequential new gap, deliberately reopen the iteration ledger, preserve earlier acceptances and continue within the remaining depth budget.

The one source-count top-up, deep citation expansion, argument refinement and two permitted manuscript-repair passes serve different purposes. Preserve each history. Reaching a numerical target does not close an explanatory gap. Dossier receipts and completed critique fields cannot establish that an argument is convincing.

## Research writing and local guidance

For the working argument, use the question realm, current dossier items, claims, necessary context and the economical argument-draft purpose. For the report, also use the accepted written argument, reader knowledge, prior section context, section purpose and budget, source/citation map, unresolved limits and the requested academic development.

Research composes and polishes the article itself, applying Write and the selected academic/language guidance in the main context. Review the prose against the report's question, evidence and section contracts and the applicable guide. Repair prose directly; route missing evidence to the librarian or sherlock before refreshing the accepted argument.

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
| Final | Current compiled citations and cited inventory, requested exports with current receipts and mechanical PDF checks; layout is accepted from the bundled template. |

Before assembly, numbered section files own prose; afterward draft.md is canonical. Reassembly with --replace deliberately replaces later edits. Preserve earlier dossier and argument revisions once consumed. Updating evidence, questions, appraisals, argument history or method provenance invalidates dependent review hashes and requires fresh acceptance, compilation and exports. Keep mechanical and semantic limits distinct.
