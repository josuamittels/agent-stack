---
name: "journal-selection"
description: "Authoritative journal-selection policy, preset and override rules, CSV calibration and provenance limits."
version: "1.1.0"
created: "2026-10-26"
updated: "2026-12-12"
author:
  - "Josua Mittelstaedt"
references:
  - "Clarivate"
  - "Elsevier"
  - "DORA"
type: "reference"
status: "stable"
---

# Journal selection

Read before selecting or applying journal rules. This reference owns cutoffs, overrides, matching and scope. The discipline owns when to load and apply this policy. The executable mirror is literature_policy.py; consumers import it rather than defining their own presets. Rationale evidence was checked on 2026-10-26.

## Selection policy

Accept **lenient**, **default**, or **strict** journal selection, independently of research depth. Use **default** when unspecified. Interpret "more lenient" as lenient and "stricter" as strict when no explicit preset or numeric cutoffs were supplied. Announce the selection and cutoffs, and proceed without asking the user to choose again.

| Selection | Minimum `article_influence` | Minimum `influence_percentile` |
| --- | --- | --- |
| Lenient | 1.0 | 60 |
| Default | 2.5 | 80 |
| Strict | 5.0 | 90 |

Accept a journal when `article_influence >= minimum OR influence_percentile >= minimum`. Boundaries are inclusive. Honor explicit numeric cutoffs or a request to disable the filter as overrides, rather than additional presets. If only one numeric cutoff is supplied, use only that metric unless the user also requests a preset for the other. Preserve the user's explicit combination rule if it differs from OR.

The CSV does not specify the metric year or percentile calculation. Use its supplied percentile values without recomputing them or labeling them as JIF, CiteScore, or field-normalized percentiles.

Parse finite, nonnegative Article Influence scores and percentiles in 0–100. Compare without rounding. Zero is valid. Missing or invalid values fail only their own branch, so one available score can qualify a journal. If neither branch passes, exclude the journal from the eligible set. Record unknown scores or unmatched journals separately from measured below-threshold exclusions.

Match normalized print or electronic ISSNs first, ignoring hyphens and case, then confirm titles. Use title matching only when usable ISSNs are unavailable, and report ambiguous matches. Preserve category rows. For an explicit category restriction, test only matching category rows. Otherwise any qualifying category row suffices. Retain the qualifying row and metric branch in the search log rather than averaging or silently collapsing scores.

Apply this filter to journal articles and reviews. Search requested preprints, conference papers, books, and other source types separately and label them. Use the publishing journal to judge a journal article's eligibility, even when an accessible copy is hosted in a repository. An OA hosting location does not override the journal filter. Automatic citation-overlap exceptions are defined only by [secondary discovery](secondary-discovery.md); record its required supporting graph evidence. All other scope and inclusion criteria still apply.

## Why use these cutoffs?

The presets above are user-defined selection thresholds, rather than externally validated quality standards. Article Influence is a different metric from Journal Impact Factor. An Article Influence cutoff of 5.0 does not mean Impact Factor at least 5.

Clarivate defines Article Influence with an article-level mean of 1.00 across its network. This gives context for the absolute cutoffs. It does not mean that the unweighted mean of journal scores is 1.0. See [Clarivate's Journal Profile, Other Metrics](https://journalcitationreports.zendesk.com/hc/en-gb/articles/28351430970001-Journal-Profile).

The percentile bounds express upper-40%, upper-20%, and upper-10% selection bands on the supplied percentile scale. Scopus offers quartile filters and a top-10% filter, which provides precedent for percentile-based venue selection. Its CiteScore percentiles do not establish the meaning or provenance of this CSV's `influence_percentile`. See [Scopus Sources filtering](https://www.elsevier.support/scopus/answer/how-do-i-use-the-scopus-sources-feature).

OR admits journals through either supplied metric. This preserves journals that meet the percentile threshold despite a lower absolute score, and journals with a qualifying absolute score despite a lower or unavailable percentile. It does not guarantee that the retained set is exactly a named percentile band. Higher cutoffs on both metrics make the three eligible sets nested.

Journal influence describes a venue. It does not validate an individual paper's methods or conclusions. Interrogate appraises individual sources before Research uses them for synthesis. See the [DORA Declaration](https://sfdora.org/read/).

## Calibration against the supplied CSV

The [CSV](journals.csv) contains 30,991 category rows, 21,996 distinct combinations of print ISSN, electronic ISSN, and journal title, and 21,995 distinct titles. Using any qualifying category row and the inclusive OR rule above gives:

| Selection | Eligible journal identities | Share of all identities |
| --- | ---: | ---: |
| Lenient | 7,309 | 33.2% |
| Default | 3,241 | 14.7% |
| Strict | 1,536 | 7.0% |

These counts describe the supplied snapshot without a category restriction. They are not counts of matched OpenAlex sources, relevant works, or individual studies retained. ISSN normalization and identity resolution can also affect live search counts.

Article Influence is missing in 1,298 rows. Percentile is missing in 13 rows. Thirteen journal identities have neither score. Available values range from 0 to 80.147 for Article Influence and 0 to 99.9 for percentile. Article Influence is constant within each inspected journal identity. Percentile varies across categories for two identities, ACCESS-Access to science business innovation in the digital economy and ACS Environmental Au. Preserve category rows and treat zero as a valid value.

To reproduce the counts from the repository root with an available Python interpreter:

```python
import csv
import math
from collections import defaultdict

groups = defaultdict(list)
with open("src/skills/research-literature/references/journals.csv",
          encoding="utf-8-sig", newline="") as source:
    for row in csv.DictReader(source):
        groups[row["issn_print"], row["issn_online"], row["journal"]].append(row)

def passes(raw, cutoff, maximum=math.inf):
    try:
        value = float(raw)
    except (TypeError, ValueError):
        return False
    return math.isfinite(value) and 0 <= value <= maximum and value >= cutoff

for name, absolute, percentile in [
    ("lenient", 1.0, 60), ("default", 2.5, 80), ("strict", 5.0, 90)
]:
    count = sum(any(passes(row["article_influence"], absolute)
                    or passes(row["influence_percentile"], percentile, 100)
                    for row in rows) for rows in groups.values())
    print(name, count, f"{count / len(groups):.1%}")
```

## Snapshot and interpretation limits

The CSV has no explicit metric year or percentile derivation. Do not describe its scores as current-year rankings, substitute another percentile metric, or infer exact field normalization. `inception` describes journal inception, not the metric year. Use the supplied values as the agreed selection policy, and disclose their provenance limits.

Coverage favors venues represented in the CSV and successfully matched to OpenAlex. Missing scores or matches establish unknown eligibility rather than low quality. Record these exclusions separately and honor explicit numeric overrides or requests to disable filtering. Broader coverage requires an explicit selection change rather than silent relaxation after sparse results.
