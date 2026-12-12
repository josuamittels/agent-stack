---
name: "research-workflow"
description: "Fixed document structures, phase completion requirements, and Research handoff ownership."
version: "2.0.0"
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

Read before starting or resuming a report. The skill owns orchestration; [artifact contracts](artifacts.md) own record fields. All phases run in the caller's context. Scripts never author findings or make model calls.

## Fixed structures

The machine-readable [structures template](../templates/structures.json) fixes section IDs, purposes and headings. `init` copies these into the outline and creates ordered files. Depth changes content and word budgets, not the document type or section inventory.

Both `research-report` and `literature-review` use these article sections in order:

| Section | Purpose |
| --- | --- |
| Abstract | Compact standalone account of the question, approach, principal answer, contribution and decisive limits. Finalize after the body. |
| Introduction | Build from relevant context and prior understanding to the unresolved problem, question and intended contribution. |
| Methods | Describe this report's actual discovery, supplementary searches, selection, appraisal and synthesis. |
| Results | Present inspected evidence and synthesis in the order required by the question. A review includes an evidence overview, themes, convergences, disagreements and gaps here. |
| Discussion | Explain the contribution, contextual and competing explanations, implications, and study-level and report-level limitations. |
| Conclusion | Answer the opening question with its essential bounds and the change in understanding established by the body. |
| References | Generated cited works. |

Use the configured report language in prose. Required top-level headings remain the template's stable English labels for this revision; this is an explicit structural limitation, not a translation of the user's content. Use level 3 or deeper for topic-specific subsections, evidence overviews, disagreements and limitations within the appropriate section. A venue requiring a different top-level structure is outside these templates; report the mismatch rather than silently changing the contract.

## Phase requirements

| Phase | Inputs | Completion and return on failure |
| --- | --- | --- |
| Brief | Request, scope, selected type/depth and constraints | Brief fields complete, provenance explicit, method and outside check planned. Unresolved user-owned scope choices return through Ask User Question. |
| Discovery | Brief and Research Literature's criteria | For deep depth, freeze initial sources, retrieve reference lists, rank overlaps, screen one backward hop and record additions/limits in citation-candidates.json. Other depths do no automatic expansion. Final Literature qualification gate is handoff-ready, including after one top-up if still short. Raw records, generated qualified list and exclusions remain separate. Actual source records and search receipt retained, with one searched and explained outcome per optional `brief.source_requests` entry. Eligible requested papers enter appraisal; exclusions, unresolved author identities and access gaps stay explicit. Inadequate evidence returns to discovery or a bounded-limit report. |
| Evidence | Retrieved sources and accessible texts | Appraisals carry inspection basis and locators; claims point to actual findings and counterevidence. Unsupported claims return to appraisal/discovery or are removed. |
| Outline | Claims, appraisals, argument plan, fixed template | The argument connects reader questions and necessary context to evidence and the contribution; consequential gaps have a search or a justified limit. Every section has a purpose, assigned sources/claims, word budget and context. Citation keys have been generated before prose uses them. |
| Draft | Brief, section outline, evidence excerpts and keys | Write returns the assigned section with its heading intact. New source needs return to Research, never to invented citations. |
| Assembly | Manifest and complete section files | Script creates draft.md in manifest order. Structural failures return to section drafting. |
| Review | Current canonical draft, claims and source locators | Both review templates describe actual checks and issues. Critical/major issues require repair; at most two substantive repair passes. |
| Polish | Canonical draft, review findings, protected evidence | Write improves prose; Research rechecks material changes and refreshes Abstract/title. Review hashes must describe the latest draft. |
| Compile | Settled draft, source inventory, local style | Citation keys resolve; generated bibliography contains cited works. Script outputs are hash-linked to input revisions. |
| Export | Compiled report and requested formats | Converter receipts plus actual files. Word/PDF require rendered page inspection. Missing tools/content-loss errors block that format, not honest delivery of available requested outputs. |

Run the CLI's phase validator at these boundaries. A successful validation confirms required artifact relationships, not that research or review judgments are true. Do not manufacture a completed check to satisfy a validator.

## Argument development and supplementary searches

Use this procedure after initial appraisal and again when drafting or review exposes a missing explanatory link. It applies at every depth. Targeted searches answer questions needed for the argument; the deep-only backward-reference round remains a separate discovery method.

1. Update argument-plan.json from inspected evidence. Record the reader's prior knowledge, essential context, main question and provisional contribution. Order steps by what the reader needs to understand next. Each step states its question, why it follows, assigned claim IDs, and the understanding it adds. Separate documented findings, contextual conditions and explanatory inferences.
2. Record consequential gaps in `gaps`: the question, affected step, why the answer matters, evidence needed, and search status. Look for an unsupported premise, an unexplained decision or relationship, a missing comparison, and an alternative that could change the conclusion. Include contextual questions when they explain conditions, incentives, institutions, social formation or prevailing ideas. Keep their role and scale explicit.
3. Search answerable gaps within scope. Pass scholarly questions to Research Literature with the unchanged eligibility rules, criteria and depth, the precise gap, existing source IDs and the evidence that would distinguish accounts. Retrieve suitable primary, official, book or grey sources separately when relevant. Search for evidence that could weaken the proposed account. Reuse inspected sources where they already answer a gap. Do not prescribe a preferred finding.
4. After the initial final gate is handoff-ready, record each new targeted query round as `supplement_001`, then `supplement_002`, in literature-contract.json's `search_passes`. Include its `question` and concrete reason. Append raw candidates to retrieved-sources.json with that `search_pass` and `discovery_level: initial`. Use `verify_sources.py --attempt supplement --replace`, with the existing expansion file for deep runs. Preserve initial/top-up receipts, earlier passes and candidates. The gate retains an immutable snapshot for each supplement. Read [the gate procedure](../../research-literature/references/qualification-gate.md#question-driven-supplementary-searches) before running it.
5. Appraise qualified additions, register supporting and contrary findings, and revise claims and the argument plan. Contextual evidence needs its own support; an environment alone does not establish a particular actor's motives or a case-specific cause. A supplemental source receives no overlap exception, becomes no new citation seed, and opens no further backward-reference hop. Update the search account in Methods, regenerate citation keys, and rerun affected phase validations and reviews. After assembly, make manuscript changes in draft.md.
6. Reassess the argument after each round. Normally use up to two focused supplementary rounds, grouping related gaps; use fewer when the evidence already answers them. A further round needs a specific newly consequential gap and room within the task's effort or deadline. Stop when gaps are answered, a documented search yields no useful new evidence, access blocks investigation, or the effort boundary is reached. Keep all outcomes, including contrary and zero-result searches. A broad new question is outside scope. Narrow or qualify the conclusion when a necessary link remains unresolved, and state that link's consequence in Discussion.

Supplementary searches do not reset the one automatic top-up for the initial source-count shortfall. Do not create a nominal new gap to retry an exhausted count search. Reaching a numerical target does not close explanatory gaps, and an unresolved question does not justify limitless searching or speculative narrative. The plan and recorded reviews are qualitative work; validators check their fields and provenance, not whether the argument is convincing.

## Write handoff

Supply the original question, document type, language, audience, field, citation style and depth. For each section additionally supply its fixed heading/purpose, word budget, source and claim assignments, inspected evidence with locators and limitations, citation-key map, terminology, neighboring context and unresolved restrictions. Write selects and applies the language reference, including Academic style for English. Supply the argument plan, reader's starting knowledge, the question each passage answers, established premises and intended next step. It returns prose, not new study facts or a separately evaluated artifact.

For polish, supply the whole canonical draft and review findings. Treat citation keys, attribution, numbers, quotations and claim qualifications as protected evidence. After changes, Research checks support and refreshes review records against the new draft hash. English prose rules remain authoritative in the English guideline instead of being duplicated here.

## Editing and recovery

The initialized numbered section files own prose until assembly. After assembly, edit draft.md only. Reassembly with `--replace` intentionally replaces canonical edits; do it only when returning to section drafting. `init --resume` never resets records. Generated output replacement is explicit. Recompile citations after draft/source changes and regenerate dependent exports. Keep the artifact receipts so a resumed run can identify stale work.

If two repair passes leave a material blocker, preserve the draft and open issue, and report blocked/provisional status. Do not extend the loop indefinitely, silently reduce standards, or call a script's success independent peer review.
