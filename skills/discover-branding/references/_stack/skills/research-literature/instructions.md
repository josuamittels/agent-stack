---
name: "research-literature"
description: "Search journal-filtered scholarly databases, cross-reference work identities and citation links, and return source-linked records, abstracts, and a caller-ready search receipt."
version: "1.3.0"
created: "2026-10-25"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "OpenAlex"
  - "Federico De Ponte"
  - "Crossref"
  - "Allen Institute for AI"
  - "National Library of Medicine"
  - "arXiv"
  - "Google Scholar"
  - "Clarivate"
  - "DORA"
type: "discipline"
status: "stable"
---

# Research Literature

## Scope

Use this discipline to find academic works across suitable scholarly databases for a research topic, question, or set of search terms. Use OpenAlex, Crossref, Semantic Scholar, and relevant field-specific databases according to their coverage and journal-filtering support. Attempt the core providers independently so one provider's outage does not end discovery. Prefer open APIs. Use sources without usable journal restrictions for verification only while the journal filter is active, except exact-record retrieval for the deep-only overlapping-reference exception below.

This discipline returns bibliographic records, abstracts, search details, verification notes, and links to available full text. When used by another workflow, it supplies a traceable source pool for that caller to read and appraise. It does not read and appraise full papers, synthesize findings, assess study quality, or draft a literature review.

### Boundaries

Search eligible scholarly providers for records and abstracts, and cross-reference bibliographic identities across databases. Never use a general web search engine or general web-search results to discover, supplement, or replace scholarly database results. If a provider API is unavailable, try only that provider's own search website when it can enforce the active journal restrictions; otherwise record that discovery route as unavailable and continue through every other applicable eligible database. Return available full-text links without reading or evaluating whole papers. Do not infer missing metadata, peer-review status, journal reliability, or research conclusions. Do not treat journal classes, impact metrics, citation counts, or search ranking as substitutes for evaluating an individual study.

When called by Research, source records feed Interrogate before they can support synthesis. Research owns that handoff and returns revised question sets or gaps for further discovery. Research Literature still returns bibliographic discovery records in standalone use; it does not claim full-text extraction or write dossiers merely because a work was found.

## Inputs

Use the caller's broad question realm and per-question evidence needs to diversify focused searches. Preserve descriptive, contextual, explanatory and competing questions rather than searching only the proposed answer.

Use the supplied topic or question and any stated inclusion and exclusion criteria. Accept optional filters for authors, journals, publication dates or years, work types, fields, language, open access, citation count, and result size. Preserve explicit query terms and constraints.

When called by another workflow, carry forward its research purpose, focus or context, required subtopics, seed references, requested result size, and output contract. Use these to plan discovery rather than asking the user to repeat settled choices. Treat supplied references as leads, not independently verified records or automatic exceptions to the inclusion criteria. Record each required reference as retrieved and eligible, excluded with a reason, or unresolved. Reconcile that outcome again after the final gate; a retrieved requested work that fails verification does not count as qualified. Do not invent bibliographic fields to turn a supplied title or URL into a confirmed source.

Accept a caller-supplied or direct `depth` of `quick`, `normal`, or `deep`; use `normal` when unspecified. Only deep runs perform the backward-reference expansion in step 6. Depth does not alter the initial journal-selection rule. When Research coordinates staged discovery, honor its requested initial-only handoff first using the pool-phase qualification gate; return verified working records marked continue_collection, without spending the count-based retry. Run the final gate only after the caller supplies the combined planned pool, and perform the secondary pass first when deep. A secondary-only handoff preserves the existing query/seed receipts and runs step 6 without a new topic search. Direct requests and callers without a staged instruction complete both rounds when deep.

Resolve discovery targets under [the qualification contract](references/qualification-gate.md#targets-and-attempts), preserving any explicit caller/request bounds. The contract owns default counts and count-shortfall handling; depth and journal selection remain separate choices.

Accept optional specific citations, source papers (identifiers, URLs, titles or full references), and authors from the user or caller. Preserve each original input under a stable request ID, with kind `work` or `author`; do not omit a supplied entry because the general topic search found enough sources. Without these inputs, follow the usual discovery process.

For each supplied work, use exact identifier lookup first when available; otherwise search the title/full citation using the provider procedures and compare title, authors, year and venue. Unfiltered exact-record lookup is verification, not permission for unfiltered topic discovery. Include a resolved eligible work in the source pool even if the general query did not retrieve it. For each supplied author, resolve identity using ORCID, affiliation or known works where available; run a targeted author search combined with the question and active journal criteria. Keep namesake ambiguity explicit. Author suggestions add searches; apply an author-only restriction only when explicitly requested. Continue broader topic discovery and search for contrary evidence.

Account for every supplied input in `search_receipt.requested_inputs`, including in direct answers. Each outcome carries `request_id`, `status` (`eligible`, `excluded`, `unresolved`, or `no_eligible_works`), actual `searches` (provider and lookup/query text or an explicit blocked-attempt explanation), matched included `source_ids`, and a concrete `reason`. Retain original inputs alongside the receipt or in the caller's brief. Excluded/unresolved records can be returned separately without entering the eligible inventory. Report access limits and uncertain identity; never invent a successful lookup. Supplied papers and authors do not waive journal, topic or other inclusion rules. Explain any conflict and carry the outcome to the caller instead of silently dropping the request or broadening the filter.

Before selecting providers, read [database routes and cross-referencing](references/databases.md) for discovery eligibility and concrete provider procedures. Before using a provider, load its focused API or browser reference linked there for search syntax, journal restrictions, filters, paging, record fields, and identity/citation lookups. Use those local instructions for routine requests. Consult their official fallback documentation when a needed behavior is missing, a request errors, or observed behavior appears to have changed.

Use the [journal CSV](references/journals.csv) to select eligible journals. Its fields are `journal`, `issn_print`, `issn_online`, `category`, `area`, `inception`, `article_influence`, and `influence_percentile`. A journal may have multiple category rows. Treat these supplied metrics as venue-selection criteria, not proof of reliability or article quality.

### Journal selection

Before resolving selection, read [journal selection](references/journal-selection.md#selection-policy). It owns presets, numeric/category/disabled overrides, matching, eligibility, exception scope and interpretation limits. Announce the resolved selection and proceed; preserve its values and request/default provenance in the search contract. Do not define another threshold table in a caller.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Absolute style for short relevance notes. Use Academic for literature reviews and scholarly synthesis. Preserve source abstracts and citations.

### 1. Frame the search

Identify the main concepts, population or setting, and outcome or relationship in the topic where applicable. Build a short concept list with relevant synonyms, spelling variants, and closely related terms. Prepare a few focused searches that cover those terms. Do not force a clinical or other field-specific framework onto a topic that does not fit it.

When Research returns a consequential contextual or explanatory gap after initial discovery, conduct a focused supplementary search under the same rules. Preserve earlier searches and raw candidates. Search for evidence that could support or weaken the proposed explanation, and return inspected metadata/abstracts, query outcomes and remaining limits. Follow [question-driven supplementary qualification](references/qualification-gate.md#question-driven-supplementary-searches) with the caller's sequential supplement_NNN pass ID. This is separate from the single source-count top-up and does not start another citation hop or add frozen seeds. A gap search has no new source-count quota; use the existing combined discovery target.

Choose search angles that serve the question, such as foundations, current work, methods, applications, or limitations. For an interdisciplinary question, cover the relevant domains with distinct queries. Resolve seed references in an appropriate scholarly database and use their verified terminology to refine queries. Seek reviews, foundational work, recent studies, or alternative perspectives when relevant and permitted by the criteria. Do not impose quotas, default date windows, language restrictions, or citation thresholds to create that range. Do not use a general web search engine to find candidate works, even if all scholarly providers are unavailable; report discovery as incomplete instead.

Keep the user's exact search string when supplied. Record the selected journal preset or override, query text, and filters used for every request. Use separate queries for distinct concepts when one long Boolean query would become difficult to inspect or exceed the selected provider's request limits.

### 2. Select providers and resolve filters

Read [database routes](references/databases.md) before choosing retrieval modes. It owns applicable-provider coverage and discovery-versus-verification eligibility. Prepare the journal set under the selection policy, attempt applicable routes under that guide, and retain actual outcomes. Use the focused provider reference for each executed request.

#### Configure the optional OpenAlex key

Before the first OpenAlex request, read [credential setup and access outcomes](references/openalex-docs.md#credential-setup-and-access-outcomes) and perform its configuration lookup. If no key or prior task choice exists, invoke Ask User Question to offer saving a supplied key locally or continuing keyless; explain the guide's access limits. Wait for the choice before OpenAlex retrieval while continuing independent provider work. Reuse an explicit choice throughout this task and never infer it from silence. If a key is supplied for storage, follow the provider guide's secure-storage procedure. If interaction is unavailable or authentication needs a new choice, return that pending decision to the caller.

### 3. Search and retrieve records

Execute the planned searches using the selected provider references. Preserve the active restrictions in every discovery request and retain actual returned records; the database guide owns provider-specific restrictions and record interpretation.

Retrieve provider IDs, DOI and other external IDs, title, complete available authors, publication dates, venue and ISSNs, type, abstract, citation count and access locations when available. Keep provider, query identifier, retrieval date, record URL and field provenance. Do not require a work to exist in OpenAlex to include it. Distinguish databases used for discovery from databases used only for confirmation, and label website versus API retrieval per provider.

For each provider, follow its focused reference for query syntax, restriction batching, paging, returned fields, abstract handling and access links. Consult official fallback documentation when behavior is missing, errors or has changed; do not restate provider operations here.

Review yield against planned questions, refine searches within the existing criteria when useful, and record the stopping reason and uncovered needs. Return missing abstracts honestly rather than generating substitute summaries.

### 4. Screen and deduplicate

Screen titles and available abstracts against the caller's question/evidence needs and criteria. Record the inspected basis and an inclusion/exclusion reason; metadata relevance screening does not establish a source's findings or quality. Keep rejected and unresolved records in the raw ledger. Deduplicate under [record matching](references/databases.md#match-and-cross-reference-records), preserving meaningful version distinctions and field provenance.

### 5. Cross-reference and verify source records

Apply [the database guide's identity and status rules](references/databases.md#match-and-cross-reference-records), using the selected providers' lookup procedures. Return unresolved material conflicts for caller review rather than merging them. Preserve the observations required by [the qualification contract](references/qualification-gate.md#per-source-qualification-evidence). This verifies bibliographic identity, not full-text findings. Retain the actual abstract/access-link provenance and do not imply full-paper inspection.

### 6. Run the deep backward-reference round

When the selected depth calls for citation expansion, read and execute [secondary discovery](references/secondary-discovery.md). It owns frozen anchors, the permitted hop, overlap ranking/exemptions, graph evidence and limits. Use Literature's ranker or the caller's adapter to it. Return additions for Interrogate preparation and Research synthesis when called by Research; do not appraise sources or initiate another hop here.

### 7. Qualify the final list before handoff

Read and execute [the qualification-gate contract and CLI](references/qualification-gate.md). It owns source admission, list/receipt schemas, staged handoff states, count-shortfall top-up and supplemental-pass accounting. Follow the returned action, retain its generated artifacts without a prose pass that changes source entries, and return a final list only when the receipt is handoff-ready. For an explicitly staged call, return the requested working handoff to the caller instead.

### 8. Return the search results

Present the matching works with a DOI or native database record link, title, authors, year, journal, work type, abstract when available, and open-access link when available. Include relevant journal fields from the CSV only when they help interpret a requested filter or the result list. For deep results, show discovery level (`initial` or `secondary`) and the number of distinct initial works citing each addition. Explain that secondary level describes discovery, not study design. Include second-round coverage and its journal exception in the receipt. Name the actual databases searched and their roles. Do not imply that any one index, or the combined search, covers all relevant literature.

Alongside the results, report the search date, exact query strings, filters, total matched count, number returned or inspected, and any unresolved filters or truncation. Separate preprints and other work types where that distinction matters. Do not turn the list into a claim about what the literature collectively concludes.

Include the selected preset or override and numeric combination rule, CSV path and snapshot limitation, category rule, eligible and resolved journal counts, actual query batches, and retrieval mode per provider, distinguishing `API` from `website`. For retrieved records, distinguish inspected and included works, measured below-threshold exclusions, unknown journal matches or scores, and unresolved source IDs. Report counts actually observed in the chosen retrieval mode; mark counts unavailable when the website does not expose them. Do not sum overlapping batch totals as unique works or imply that source-filtered queries enumerated excluded works.

### 9. Pass the source pool to the caller

For a direct request, return the readable results and receipt in the conversation unless another format was requested. When used as a helper, also return a structured inventory in the caller's requested schema. If none was supplied, use a JSON object with `search_receipt`, `included_works`, `uncertain_works`, `unresolved_references`, `cross_references`, and, for deep runs, `citation_expansion` with the frozen initial pool, ranked candidates and coverage limits. Do not require fixed filenames or create a separate paper-writing pipeline.

Keep provider-derived bibliographic fields distinct from screening and verification annotations. Each inventory entry carries a stable local work key and all available provider IDs, DOI or other external IDs when available, bibliographic fields and links, abstract or explicit missing value, discovery-query identifiers, relevance basis, journal-selection evidence, cross-database confirmation status and supporting records, and verification notes. Use `null` for unavailable values and explain consequential missing data. Preserve all available authors and the abstract rather than shortening them silently for the handoff.

Before returning, validate the current gate receipt and reconcile its generated readable list and structured inventory by stable identifiers, qualified unique counts, titles, and years. Preserve the filtered inventory, excluded/unresolved ledger, search contract, both attempt receipts when applicable, and input snapshots for repeatability. Rebuild inconsistent bibliographic fields from retrieved records rather than editing them to match generated prose. Report any intentionally omitted records or truncated fields. Preserve the full inventory in the caller's authorized artifact location when one is supplied, and return its path with a concise summary.

Return the original question and constraints, source inventory, cross-reference edges, provider roles and outcomes, search and journal-selection receipt, seed-reference outcomes, unresolved identity or access checks, coverage limits, and suggested next searches. Distinguish completed retrieval, successful zero-result retrieval, and partial or blocked discovery. State what the pool is ready for and what remains: the caller coordinates source access and the next stages. In the Research complex, Interrogate owns reading, extraction and source-level appraisal; Research owns cross-source claim assessment, synthesis and scope decisions. Resume the owning workflow without invoking later research or writing stages independently.

## Output

Return a concise, source-linked list of relevant academic works with abstracts where available and DOI, provider-record, and open-access links. Include the exact searches, journal-selection receipt, observed result counts, retrieval mode, record-verification basis, and screening or truncation notes. For a caller, include the reconciled structured inventory and remaining verification or coverage gaps. Name only databases actually searched, distinguish discovery from verification-only lookups, and report unavailable providers. Include cross-database confirmation states and citation/version relationships without treating them as claim verification. If all eligible discovery routes were unavailable, report incomplete discovery rather than an empty literature.
