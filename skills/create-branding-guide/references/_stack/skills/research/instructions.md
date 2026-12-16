---
name: "research"
description: "Produce source-grounded research reports and literature reviews through repeatable stages, journal-filtered discovery, academic writing, deterministic citations, and Markdown or PDF output."
version: "4.3.0"
created: "2026-10-26"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "Federico De Ponte"
  - "Pandoc"
  - "PRISMA"
  - "Cochrane"
  - "Joanna Briggs Institute"
  - "ALLEA"
  - "OpenAI"
type: "skill"
status: "stable"
---

# Research

Produce a source-grounded article through a question realm, source dossiers and iterative written arguments. Research owns framing, discovery coordination, cross-source synthesis, argument/article writing and acceptance. Research Literature owns scholarly discovery and runs as the librarian subagent. [Interrogate](../interrogate/instructions.md) owns reading, source-level appraisal and question-led evidence dossiers, and runs in source-specific sherlock subagents. Research applies Write locally while composing and polishing its own prose. Offline helpers manage traceability, snapshots, citations and conversion; they make no model or network calls.

## Scope

Support research-report and literature-review with Abstract, Introduction, Methods, Results, Discussion, Conclusion and References. Use the [workflow reference](references/workflow.md) for section purposes and handoffs. A named systematic or other formal review requires its own field-appropriate conduct and reporting standards; depth and an article template do not establish systematic coverage.

### Boundaries

Use only current Interrogate dossiers and their derived evidence records for substantive synthesis, argument drafts and the final report. Use verified source metadata for bibliography and identity. Return missing detail, disputed extraction or a new source question to Interrogate. The original source remains the authority for correction, and its access limitations remain visible in the dossier. Do not silently fill gaps from memory, snippets or a fresh unrecorded reading.

Preserve contrary evidence, source lineage, indirect attribution and uncertainty. Do not invent motives, events, methods, quotations, source locations, findings, search results or completed reviews. Keep journal rules in force for journal works on every discovery route. Useful non-academic sources receive appropriate identity and evidential appraisal; they are not represented as peer-reviewed or independently corroborated merely because they are published. Do not obtain credentials, install dependencies, contact people or publish outputs as automatic research fallbacks.

## Evaluation contract

Evaluate a completed real use only. Helper tests check mechanics, not research or writing quality. Standalone reports use the existing objective package at step 9. As a helper, return artifacts, provenance and limits to the owner without a nested evaluation. Honor and report explicit instructions to skip evaluation. Do not describe model critique as independent peer review or conversion checks as scientific validation.

## Inputs

Use the topic, main question, intended readers and use, scope, language, requested formats, research depth, constraints and supplied sources. Default to research-report, normal depth, a Markdown (.md) file and the bundled APA 7 citation style. Also support literature-review. Final deliverables are Markdown or PDF; produce both only when requested. Chat carries the delivery link and material limits. PDF uses the bundled academic template described in [export requirements](references/export.md), with A4 pages. A different final format is outside this skill’s output contract. A different citation style requires an explicit local CSL file.

Depth is quick, normal or deep. Map light to quick and thorough to deep; keep the canonical names in project records. Respect explicit word limits, source bounds, argument-refinement budgets, deadlines, fields, periods, places, populations and exclusions. Depth changes breadth and the number of argument refinements; evidence integrity and dossier fidelity apply at every depth.

| Depth | Argument development | Complete report words | Substantive cited sources |
| --- | --- | --- | --- |
| Quick / light | Initial written argument and one targeted refinement cycle when the critique identifies actionable gaps. No automatic citation expansion. | 1,600–2,800 | 8–12 |
| Normal | Initial written argument and up to two targeted refinement cycles. No automatic citation expansion. | 3,500–6,500 | 16–24 |
| Deep / thorough | Initial written argument and up to four targeted refinement cycles, plus the separate one-hop backward-reference round. | At least 8,000, no default maximum | 32–64 |

Use the upper word budget when explanations need it. Dossiers and argument drafts have no fixed word quota and are not part of the final report count. The complete-report count includes references under the existing objective contract. User-supplied bounds take precedence. Reduce breadth or state a material limit when evidence, access or an explicit length constraint prevents adequate development; do not pad text or cite weak sources to meet a range.

Journal selection is lenient, default or strict, independently of depth; use default when unspecified. Explain that broader or narrower selection can be requested, then proceed. [Research Literature](../research-literature/instructions.md#journal-selection) owns thresholds and overrides. Preserve explicit numeric, category, exception or filter-disabled requests with provenance. The filter governs journal articles/reviews, including journal material found through a web search; it does not exclude suitable books, archives, official records, journalism or situated testimony from consideration.

Preserve supplied papers, citations, URLs, source files and authors as stable brief.source_requests entries with verbatim inputs. Research Literature resolves scholarly works/authors; Research resolves non-academic source inputs through their actual publishers, archives or custodians. Account for each input as eligible, excluded, unresolved or no eligible work, with actual attempts and reasons. A supplied work is a lead, not an eligibility override. Send every included source through Interrogate, explain eligible requested works not used in the report, and keep excluded or inaccessible leads separate from inspected evidence.

Apply [Write](../write/instructions.md) in the main Research context with the report language, audience, field, academic article purpose and citation contract. Research writes and revises the prose itself using that discipline’s language/reference selection; do not delegate article writing to another agent. Use the ownership table in [workflow and handoffs](references/workflow.md#ownership) when preparing calls.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Read [worker delegation](references/workflow.md#delegate-source-preparation) before discovery. It defines fresh-context librarian/sherlock calls, file ownership, compact returns and capability fallback. Read [artifact contracts](references/artifacts.md) before completing records and [CLI operations](references/cli.md) before running helpers. Use a new task-local project unless deliberately resuming compatible records. Keep working files separate from the requested final outputs.

### 1. Develop the question realm and research brief

Initialize the project and complete the bounded main question, scope, reader knowledge, field, actual method, depth, constraints and planned outside check. Use [Think Deeper](../think-deeper/instructions.md) to select evidence and methods suited to the question; use a formal question framework only where it fits.

Invoke [Mind Wandering](../mind-wandering/instructions.md) with the bounded question, known context, fixed scope and the need for a broad question realm. It owns the exploration method. Use its returned possibilities to select the research questions under [the question-realm contract](references/workflow.md#develop-the-realm-of-interest). Research owns relevance, priority and scope decisions.

Complete questions.json with stable IDs, question text, relationships, role, priority, why each matters and active/deferred/out-of-scope status. Record the broadening moves and selection rationale. The realm should uncover what a convincing explanation would need, not prescribe a favored conclusion. Initialize argument-plan.json from the reader's starting knowledge and provisional question sequence. Record actual skill uses and versions through record-method; init records Research itself. Run validate --phase brief.

### 2. Discover scholarly and useful non-academic sources

Delegate Research Literature to **the librarian** with a focused request file containing the active question snapshot, per-question evidence needs, depth, supplied works/authors, source targets and unchanged journal rules. Request its initial-only working handoff first. Retain the full raw inventory and search receipt. Bibliographic metadata and abstracts guide discovery; they do not prove full-text inspection or supply unstated findings.

For each active question, decide whether non-academic sources could add necessary context, primary evidence, chronology, institutional information, lived experience or useful challenge. Where beneficial, assign the librarian a separate bounded [Research Web](../research-web/instructions.md) task to perform inline to find original publishers, archives, official documents, institutional collections, credible reporting and relevant community sources. Pass the existing question realm and unresolved gaps. If unavailable, use host search and page-reading tools and record the fallback. Record queries, dates, source roles, exclusions and access failures. Retain the actual publisher/archive record and provisional evidential role for qualification. Send content-level authority, evidential basis, interests and coverage questions to Interrogate with the source; discovery screening does not replace its appraisal.

Combine planned non-academic candidates with the scholarly pool. Use the [qualification gate](../research-literature/references/qualification-gate.md), including its non-journal publisher/archive identity path, without routing journal works around scholarly verification. Screen for relevance to the question realm and preserve exclusions. A non-academic source can support context or testimony without establishing a universal causal claim.

For deep depth, return the combined working pool to the librarian, applying Research Literature’s [secondary-discovery procedure](../research-literature/references/secondary-discovery.md). Request final qualification of the combined pool under [the gate contract](../research-literature/references/qualification-gate.md), and follow its returned action. Research stores the returned pool, graph and receipts and checks their compatibility with the brief. Source targets do not establish explanatory completeness. Run validate --phase discovery.

### 3. Interrogate every included source

Delegate [Interrogate](../interrogate/instructions.md) to **sherlock** separately for every gate-qualified source. Pass its identity, accessible location or material, immutable whole-active-question snapshot, known gaps, output language, intended role and an exclusive versioned directory under interrogations/. Run independent source jobs in parallel within host capacity and queue the rest. Expect the completed dossier, index and receipt defined by [its contract](../interrogate/references/dossier.md), plus limitations and follow-up questions. Interrogate owns reading, extraction, appraisal, fidelity checking and dossier revisions. Research accepts that return or requests a correction through Interrogate; it does not repeat those procedures.

Register each dossier in interrogations.json and run interrogations --replace. This derives appraisals.json from sealed Markdown items and appraisal indexes. Do not hand-author new evidence into that cache. Build claims.json only from those findings, linking supporting and contrary items and preserving the strength and ownership of each proposition. Return unsupported claims to Interrogate or discovery, qualify them, or remove them. Record the Interrogate versions actually used; the sync helper imports their receipt provenance. Run validate --phase evidence.

### 4. Write, critique and refine the argument

Read and follow [argument iterations](references/workflow.md#argument-iterations), which owns the round sequence, critique decisions, gap routing and stopping rules. Write the argument and its critique in the main Research context, applying Write locally to the current dossiers and argument-stage purpose. Request further librarian discovery or sherlock interrogation when the critique requires it. Preserve each round through record-argument. Accept a current final argument within the brief's refinement budget, then run validate --phase argument.

### 5. Plan and draft the developed article

Use the accepted argument, source dossiers, claim ledger and reader context to complete outline.json and refine argument-plan.json. Assign section purposes, source/claim IDs, word budgets and neighboring context without changing the seven top-level sections. Generate citation keys with citations --prepare from verified source metadata before report drafting.

Draft each section in the main Research context using the final written argument, relevant current dossier items and their locators, question realm, reader knowledge, terminology, evidence limits, citation map, section purpose and word budget. Apply Write locally; its academic/language references remain the prose standard. Preserve traceability to dossier items in the working claim map while using original-source Pandoc citations in the report. The internal argument citation notation does not appear in the final article.

Apply Write’s academic language guidance while composing the developed article, then review the prose against that guidance. Keep the report's evidence, argument, section and citation contracts intact. The writing conventions are defined by the guide rather than repeated here.

Methods describes the actual question development, discovery routes, source qualification, Interrogate preparation, synthesis, refinements and access limits. Include the public Agent Stack reference and the actual stack and skill versions recorded in methods-provenance.json. Use methods-note for the version text and integrate the concrete uses into the explanation. Record only skills actually used; unavailable web-skill or tool versions must not be invented. This methodology reference is separate from the substantive source-count target.

Write only the numbered section files until assembly. New evidence needs return to step 4 and require a refreshed accepted argument and dossier/claim chain before acceptance. Draft the Abstract provisionally and finalize it against the completed body. Run validate --phase outline before assembly.

### 6. Assemble and challenge the report

Run assemble to create canonical draft.md from the prescribed sections. After assembly, edit draft.md only. Reassembly with --replace deliberately replaces later canonical edits.

Perform the separate argument and citation reviews. Check the answer against the final argument, the applicable academic writing guidance, question setup, explanatory completeness, counterevidence, source fidelity through the dossiers, cross-section consistency, citations, numbers, quotations, locators and bibliography. Request original-source rechecks through Interrogate, preserve a new dossier revision and refresh dependent caches, arguments and reviews when it changes evidence. Record actual checks and corrections. Do not call this independent peer review.

Allow at most two substantive manuscript repair passes after argument development. Resolve critical/major issues or deliver an honest blocked/provisional result with remaining limits. This repair cap does not replace the earlier depth-based argument iteration budget.

### 7. Polish for the reader while preserving evidence

Polish canonical draft.md in the main Research context, applying Write locally with the accepted argument, relevant current dossier items, review findings, academic guidance, terminology and protected claims, numbers and citations. Research writes the revision and decides whether a changed proposition requires renewed evidence or argument acceptance.

Refresh the Abstract, Introduction's contribution and title against the finished body. Check materially rewritten claims against the dossier; route source discrepancies through Interrogate. Complete both review records against the current draft and all current pipeline hashes, record the outside check's observed result and run validate --phase review.

### 8. Compile citations and export

Run citations --replace to compile report.md and the cited-source inventory with Pandoc citeproc. Unknown or missing keys block compilation. Bibliographic consistency does not establish claim support. Changes to source metadata, dossiers, questions, argument snapshots or manuscript invalidate affected reviews and outputs.

Read [export requirements](references/export.md). Deliver compiled report.md as the default Markdown file, keeping any local image assets alongside it; use export --format md when relocating it. For requested PDF, use the bundled A4 styling template and the documented Markdown-to-temporary-Word-to-host-bundled-LibreOffice route. Supply only current project cover details and omit unknown optional fields. Accept formatting from the configured template and successful mechanical export checks. Produce the PDF without opening a viewer, rendering page images or performing visual layout review. Preserve supported assets, equations, tables, references and evidence limits, then run validate --phase final. Deliver only requested outputs and material limitations; retain working artifacts for repeatability.

### 9. Validate implementation

Source-preparation workers are not graders. The restrictions below govern evaluation; do not delegate evaluation or treat worker agreement as independent validation.

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/research/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

The private invocation record must use schema version 1, set skill to research, provide a unique non-empty invocation_id, include the original non-empty request, and map the saved report path under output_files.report. Its top-level structure is:

```json
{
  "schema_version": 1,
  "skill": "research",
  "invocation_id": "unique-id",
  "request": "the original user request",
  "constraints": {},
  "output_files": {"report": "/absolute/path/to/project/report.md"},
  "evidence": {"sources": []}
}
```

When invoked as a helper, return the report and its structured source inventory to the owning workflow without a separate check. Otherwise save the complete report as UTF-8 and create a private invocation record for Spawn Evals. Include the original request and these resolved constraints, each as `{"value": ..., "source": "request"|"skill_default"}`:

- `word_count_min` and `word_count_max`, using the selected depth's defaults unless the request supplies a bound. The checker counts whitespace-delimited words across the complete report, including citations and references. For deep depth, the default word maximum is `null` because the documented range says “or more.”
- `source_count_min` and `source_count_max`, using the selected depth's defaults unless the request supplies a bound. The checker counts `evidence.sources` entries; include one entry per substantive cited source.
- `journal_preset`, `journal_article_influence_min`, `journal_influence_percentile_min`, `journal_combination`, `journal_filter_disabled`, `journal_category`, and `journal_exceptions`. Copy the resolved values and provenance from the Literature contract under [its authoritative selection policy](../research-literature/references/journal-selection.md#selection-policy). Do not reconstruct thresholds or override rules in the Research invocation record.

Each `evidence.sources` record must include `source_id`, `publication_type`, and `title`. Use `publication_type: "journal_article"` or `"review"` for journal works; include `journal_title`, an `issns` list (empty when unavailable), and `article_url` for these items. Give other substantive source types an explicit non-empty publication type. Keep search and inspection notes available as evidence. Use only entries from cited-sources.json for this inventory. The citation consistency check compares these IDs with the current citation receipt, manuscript citation keys and compiled report hash. The article/pipeline check validates dossier-derived appraisals, preserved argument iterations, their current question/evidence inputs, and the Methods version reference; it does not judge meaning or writing quality. Neither citation bookkeeping nor journal and link checks judge findings, writing or research quality.

The literature-gate check validates the current discovered pool, rendered source list and bounded retry history through `evidence.project_dir`. It counts qualifying discoveries separately from cited report sources. The citation-expansion check reads brief.json, sources.json, retrieved-sources.json and qualified-expansion.json through the same directory; the original citation-candidates.json remains bound into the gate receipt. Preserve discovery annotations on cited records. Keep the frozen full initial pool and edge evidence even when some initial works are not cited; the cited-only inventory cannot establish overlap counts. Automatic overlap exceptions stay separate from request-sourced `journal_exceptions`.

Also include `requested_formats` as a resolved constraint with its provenance. Under `evidence`, include `project_dir` as the absolute project directory and `exports` as the entries from exports.json. Keep binary exports out of output_files, which accepts UTF-8 text only. The citation checker reads current draft.md, sources.json, bibliography.json, citation-receipt.json and report.md from that project. The requested-format checker compares the compiled report hash with conversion receipts and checks PDF signatures, A4 page geometry and template/cover/font input hashes. Missing dependencies or evidence remain unverified.

Run the prepared objective package through the Research wrapper:

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/complete.py" --record /private/tmp/research-invocation.json
```

The configured package may check report length and source count against the resolved bounds, compare cited journal identities and scores with the selected preset, and test article-link reachability. A reachable link does not establish the identity or findings of the linked article. Use the wrapper's structured result as the evaluation record: distinguish a completed check, an unverified check, a top-level invocation error, and a missing package. A checker exception is not evidence that the package is missing. Network-blocked link checks should remain unverified; do not call links broken when the environment could not reach them. If no package exists, report NOT PASSED — UNVERIFIED and still deliver the completed report with that status; do not create a package during the invocation.

Do not evaluate nested Write output separately. Include the concise objective result with the report. Never describe the mechanical checks as proof that research findings are correct.


## Output

Return the compiled article in the requested format, with actual citations, the Methods reference to Agent Stack and used skill versions, substantive findings and limitations, chosen depth/journal rules and objective-check status. Preserve the question realm, per-source dossiers, derived evidence cache, written argument drafts, critiques, snapshots and receipts as working artifacts. As a helper, return their paths and unresolved limits to the owner without nested evaluation. Do not expose private chain-of-thought or present dossier preparation and mechanical checks as proof of truth.
