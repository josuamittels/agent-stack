# Measure the context that matters

Read for text and loading comparisons; reuse the method for the final comparison. Keep measurement proportional. Do not require telemetry or paid model calls for an ordinary static audit.

## Separate the quantities

| Quantity | Method and limit |
| --- | --- |
| Stored text | Count the entry file and all affected resources before and after. Include newly created files. Moving prose reduces entry size without necessarily reducing stored size. |
| Discovery overhead | Count the name and description exposed before selection when the host exposes them. Do not assume the entire body is always loaded. |
| Loaded context per route | List the entry, helpers, reference sections, and tool results read on the common and relevant conditional paths. Record repeated reads. Label a static load trace as estimated unless observed. |
| Whole-task usage | Use provider or host logs when available. Include all model calls, outputs, retries, summaries, and retrieval overhead. File tokens are only one component. |
| Cost and latency | Use observed usage, cache metrics, rates, and timing. Cached input still occupies context. A lower bill does not establish less ingestion or better quality. |
| Human and process effort | Compare required steps, approvals, artifacts, duplicated entry, and detail the reader must interpret or maintain. Count only what is required on the same task path. Describe removed work; do not infer saved minutes from fewer words or headings. |

Use the same tokenizer and version for comparisons. Prefer the deployed model's token counter or actual usage. An offline encoding counts text only, excluding undisclosed host wrappers and schemas. Do not convert words or characters into a claimed exact token count. Short synonyms, JSON, YAML, XML, Markdown, and other languages have no universal token advantage.

The optional local helper reads only named UTF-8 files and prints their SHA-256, bytes, Unicode characters, whitespace-delimited words, and totals:

```sh
python scripts/measure.py /absolute/path/to/SKILL.md
```

Resolve `scripts/measure.py` from the Squish skill directory. To count text tokens with an already available `tiktoken` installation and explicit compatible encoding, add `--encoding <encoding-name>`. The helper does not install dependencies, fetch tokenizer data, or choose a model mapping. If the encoding is unavailable locally, use the other measurements and report token counts as unavailable.

## Compare loading paths

For each relevant task class, list the loading condition and resources before and after. Check both a normal route and any branch whose detail moved. Confirm that a caller can select the right branch without first loading its full resource. A heading helps only if the reader retrieves that section selectively. A path-scoped loader requires actual host support.

For a static route estimate, add the measured text of each load event. Distinguish unique text loaded from repeated input across model calls. Do not sum overlapping excerpts twice unless the host actually sends both. Preserve enough source and section information to reproduce the estimate.

If task frequencies are known, estimate a weighted route cost with those frequencies and state their source. Otherwise show each route separately. Do not invent a usage distribution or universal savings percentage. Splitting may help the common case while increasing a rare branch's cost. Report that tradeoff.

For a positive nonzero baseline, percentage reduction is `100 × (before − after) / before`. A zero baseline has no defined percentage reduction. A negative result is an increase. Compare complete affected resources, not just the smaller entry file.

Caching, model routing, output limits, and binary or latent compression are different interventions. Mention them only when relevant evidence explains the target's overhead. Do not change runtime settings as part of a text optimization unless the user requested that work.
