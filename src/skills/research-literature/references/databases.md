---
name: "databases"
description: "Provider selection, journal-restricted search procedures, and bibliographic cross-referencing for Research Literature."
version: "1.0.1"
created: "2026-10-30"
updated: "2026-12-12"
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
type: "reference"
status: "stable"
---

# Literature databases and cross-reference routes

Read this guide before selecting providers. It defines which request to run and which focused reference to load. Read only the reference for a provider actually used. Those references contain routine syntax, filters, pagination, response fields and identity/citation lookups. Consult their official documentation only for missing behavior, request errors or observed changes. Last checked 2026-10-30.

## Attempt all applicable scholarly providers

Attempt OpenAlex, Crossref, and Semantic Scholar independently for every topic-discovery run, using a journal-restricted query in each provider that supports it. Do not stop when one provider fails, returns zero matches, or the combined pool appears sufficient. Add PubMed for biomedical topics and relevant field-specific databases when their venue controls can enforce the active journal rule. Record each attempt, including a successful zero-result response, separately from a failed or blocked request. A provider outage is not evidence of no results and does not excuse skipping the remaining providers.

When a provider API is unavailable, use only that provider's own website if visible controls preserve the journal restriction. If the provider website cannot enforce the restriction, mark its discovery route unavailable and continue with the other eligible providers. Never use a general web search engine or its results as a fallback for scholarly discovery. If every applicable scholarly route is unavailable, return incomplete discovery with the exact provider failures; do not present an empty pool as evidence that no literature exists.

## Prepare the journal restrictions

Build the eligible journal set from `journals.csv` under [the selection policy](journal-selection.md#selection-policy). Retain qualifying rows and normalize print/electronic ISSNs for matching. API journal restrictions select that eligible set; they do not calculate Article Influence or percentile thresholds.

For every initial topic discovery request, restrict the query to eligible journals before retrieving topic matches. Recheck the returned publishing journal against the CSV. If a route cannot express or preserve the restriction, use that route for verification only. A known-work lookup may verify identifiers or metadata without a journal restriction, but its unrelated hits cannot enter the source pool. For a known backward-reference target, apply the [secondary-discovery exception contract](secondary-discovery.md) before choosing exact-record retrieval as an admission route. It does not permit unfiltered topic discovery.

## Run the appropriate provider procedure

Use the focused API procedure linked below first for each selected API-backed provider. Encode query parameters through the client and classify the actual HTTP/API response. Use the documented website fallback only if the API is unavailable or lacks the needed operation. Keep each provider's role, executed query, journal restriction, retrieval mode, matched/inspected counts and access limits in the receipt. The examples in the provider references are illustrative, not preselected eligible journals or default topics.

| Provider | Required procedure | Role decision |
| --- | --- | --- |
| OpenAlex | [OpenAlex operations](openalex-docs.md) | Resolve selected journals, then use its supported restricted topic route; otherwise verification only. |
| Crossref | [Crossref operations](crossref-docs.md) | Use eligible journal restrictions for discovery and DOI lookup for identity. |
| Semantic Scholar | [Semantic Scholar operations](semantic-scholar-docs.md) | Use supported venue restrictions; exact records and references serve verification/expansion. |
| PubMed | [PubMed operations](pubmed-docs.md) | Add for biomedical questions with the selected journal scope. |
| arXiv | [arXiv operations](arxiv-docs.md) | Verification/version lookup while the journal rule is active; broader discovery needs explicit scope. |
| Google Scholar | [Scholar browser operations](google-scholar-search.md) | Supplementary scholarly-index discovery only when its visible publication control preserves the selected journals. |

## Handle access and retrieval outcomes

Honor a caller's explicit provider restrictions. Explain any provider that is inapplicable or cannot be used, and record the actual attempt and outcome for each applicable provider.

Use authorized existing credentials or an OpenAlex key supplied through [OpenAlex credential setup](openalex-docs.md#credential-setup-and-access-outcomes). Do not create accounts, obtain other keys, install clients, purchase access or bypass restrictions. On 400, apply the selected reference's parameter correction. On 429 or transient failures, follow its bounded backoff. A successful response with zero results differs from an access failure. Record failed, blocked, rate-limited, and authentication-required routes without calling them empty searches. Never use general web search to replace a scholarly provider or supplement its results.

Preserve provider-native identifiers, dates, names, types and abstracts beside normalized fields. Keep query IDs and field provenance. Do not carry query syntax, journal IDs, filters or page controls between providers. Missing required metadata remains unresolved, not assumed to pass. Preserve the existing caller inventory and search-receipt contract.

## Match and cross-reference records

Normalize DOI URL prefixes, the `doi:` prefix and case for comparison, while retaining the original value. Preserve meaningful identifier punctuation. Match exact DOI or confirmed crosswalks between native identifiers first. A title search supplies candidates, not an identity guarantee. For DOI-less records compare normalized title, authors, date, venue and version. Resolve material differences against a publisher or repository record. Keep unresolved candidates separate instead of forcing a merge.

A matching DOI still needs a title and available author/version sanity check. Token overlap alone can incorrectly match short or generic titles. Keep conflicting source values with their URLs and retrieval dates, and document the chosen canonical field's provenance. Do not overwrite conflicts with a majority vote. Prefer primary publication metadata for the version of record when it resolves a discrepancy. Retain distinct preprint and journal versions with an explicit relationship when supported.

For identity confirmation, look up retained candidates in another appropriate database. Use exact DOI lookups across Crossref, OpenAlex and Semantic Scholar where available. For a PMID or arXiv-only work, use a documented external-ID lookup or a carefully matched title search in another relevant database. Absence from Crossref alone is not evidence that a DOI is invalid or that a work does not exist.

The default confirmation floor is two distinct scholarly databases holding matching records. Count the retrieved finder once and a second matching database once, regardless of API/website routes or repeated queries. Record the original finder separately from additional lookups. The same record copied to a web snippet does not add a database. OpenAlex and Semantic Scholar can ingest Crossref metadata, so cross-index agreement is not fully independent evidence or study replication.

Use these record statuses:

| Status | Meaning |
| --- | --- |
| `multi_source_confirmed` | At least two distinct scholarly databases returned identity-consistent records. |
| `single_source` | One database establishes the record in the inspected results. Additional checks found no match or remain incomplete, as separately recorded. |
| `identity_conflict` | Returned identifiers or metadata materially disagree and the work/version cannot yet be reconciled. |
| `unconfirmed` | A supplied or web-discovered lead has no confirmed scholarly record yet. |
| `not_checked` | Cross-database confirmation was not attempted. Explain the limit. |

Keep `found_by`, `confirming_sources`, `additional_confirmations`, `checked_sources`, `failed_sources`, `not_found_sources`, conflicts and check timestamps. `checked_sources` contains successful responses, including explicit no-match responses. Failed requests belong in `failed_sources`, not in absence counts. Mark whether planned checks are complete. Retain single-source works in the raw ledger with their limits. Before final handoff, the [qualification gate](qualification-gate.md) requires a matching second database or primary publication record; an unchecked single record stays unresolved and does not count. A database plus publisher confirmation can pass while retaining single_source as its database-confirmation state. Record shortfalls and follow the one-top-up rule.

## Follow citations within the search scope

For citation discovery, load [secondary discovery](secondary-discovery.md) and follow its depth, seed, overlap, hop and edge-evidence rules. Provider references supply retrieval syntax; the secondary-discovery contract decides which graph contributions can qualify. Return the resulting graph and coverage limits to qualification. Citation links establish neither endorsement nor claim support.
