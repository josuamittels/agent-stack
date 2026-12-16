# Objective invocation evidence

Read only when preparing the final standalone fix invocation for Spawn Evals. Audit-only work ends before implementation validation. Keep snapshots and records in working storage outside auto-loaded skill directories.

Use the runner's standard record with `skill: squish`, the original request, resolved constraints with provenance, and complete UTF-8 `output_files`. Include every revised or new instruction resource, not just the entry file. A deleted resource uses an empty after-snapshot. An added resource has an empty before-text. Keep the human report separate from these resource outputs.

Supply this structured `evidence`:

- `resources`: a non-empty list of objects. Each has a unique `output_key` naming a complete loaded output, `path` identifying its source destination, `before_text`, and `reported`.
- `reported`: an object on each resource with `before` and `after` counts for `bytes`, `characters`, and `words`, plus `character_reduction_percent`. Counts apply to the runner-loaded text, which normalizes line endings. Bytes use UTF-8, characters use Unicode code points, and words use Python's whitespace splitting. Keep raw on-disk byte counts from the helper separate when source line endings differ. The percentage is null for a zero baseline; otherwise round it to two decimal places.
- `protected_literals`: a list of objects with non-empty exact `text`, `before_keys`, and `after_keys`. Keys identify resource output keys. Include commands, code blocks, identifiers, numerical limits, and other spans identified as exact in the preservation contract. List a changed literal only if it still requires exact preservation; document specifically authorized changes separately in the human report. An empty list explicitly declares no protected literals were identified.

The count checker independently recounts each supplied resource's before-text and final output. It checks all three reported units and the character-reduction arithmetic, including increases and zero baselines. It does not validate token counts, host load traces, or an omitted file inventory.

The literal checker confirms that each declared span occurs exactly in at least one designated before-resource and one designated after-resource. This supports moved content without requiring identical file placement. Missing source evidence is unverified; an absent final literal is a failure. This check does not establish that all important text was declared, that a surviving rule remains reachable, or that its meaning survives its surroundings.

Report these limits alongside the qualitative preservation review and any observed behavior comparison. A mechanical pass is not a quality verdict.
