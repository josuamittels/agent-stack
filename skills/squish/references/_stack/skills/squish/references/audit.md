# Audit criteria and retention decisions

Read during the audit. Use evidence from the target and its actual loading path. Length is a signal to inspect, not a defect by itself.

## Inspect the target

| Criterion | Look for | Preserve or improve |
| --- | --- | --- |
| Contract and quality | Vague success criteria, contradictory rules, accidental scope changes, unsupported guarantees. | Outcomes, output requirements, acceptance criteria, and uncertainty that affect correctness. Flag a contradiction without silently choosing a new policy. |
| Unique instructional value | Repeated rules, motivational prose, generic competence reminders, explanations that never change a decision. | Non-obvious domain knowledge, operational constraints, and reasons needed to apply a rule correctly. |
| Requirement strength | Unclear actors, defaults written as absolutes, missing exceptions, conditions separated from actions. | Who acts, on what, when, with which permission, and how completion or failure is recognized. |
| Process value | Repeated approvals, handoffs, checklists, reports, and documentation that no decision or action uses. | A step that resolves uncertainty, coordinates a real dependency, verifies a material risk, or meets an external obligation. Simplify the rest rather than preserving ceremony. |
| Template and plan burden | Mandatory headings for absent concerns, repeated facts, speculative detail, and fixed depth regardless of risk. | Enough information for the reader's next decision and correct execution. Make conditional sections optional and leave reversible local choices to the implementer. |
| Discovery | Broad descriptions, overlapping capabilities, lengthy metadata loaded before selection, missing valid triggers. | A compact description that distinguishes the intended outcome from its nearest competing route. |
| Selective loading | Whole manuals loaded for one section, every provider or style read by default, unconditional helper chains, repeated reads. | Common prerequisites in the entry file. Load branch-specific material when the branch is known and before its first dependent action. |
| Dependency integrity | Hidden prerequisites, dangling links, cycles, instructions saying “see reference” without a condition or destination. | A retrievable path or anchor, an observable loading condition, and enough context to know why the resource is needed. |
| Ownership and duplication | Shared rules copied into callers, incompatible copies, backstory inside runtime instructions. | One maintained authority that callers can actually access. Preserve shared boilerplate required by project instructions. |
| Examples and exact material | Near-identical examples, long boilerplate, commands recreated in prose. | Examples that reveal a distinct failure, exact schemas or commands, and reusable deterministic mechanics. Do not replace a necessary example with “follow best practices.” |
| Runtime overhead | Huge tool results, repeated full documents, unnecessary handoffs, summaries that lose IDs or decisions. | Relevant fields, evidence locators, exact state, and access to omitted details when needed. Editing a skill cannot change a host's context behavior by declaration. |
| Readability | Noun piles, ambiguous fragments, unexplained shorthand, stripped articles, dense symbolic rules. | Natural English, stable terms, clear negation, complete commands, and connecting words that express dependency. |

Report actionable issues with location, evidence, effect, and a proposed fix. Add risk and verification detail when it changes the decision. Label estimates and unknowns. Do not infer irrelevance from low use, file age, or lack of recent invocations.

## Decide how much to keep

Ask what a capable reader or agent would decide or do differently because of the passage or process step. Keep detail that materially improves that action. Challenge steps whose only purpose is satisfying another redundant step. A precise instruction is useful when it prevents a plausible mistake, not merely because it specifies more.

| Decision | Use when |
| --- | --- |
| Keep | The passage carries a necessary outcome, constraint, fragile operation, prerequisite, meaningful exception, or example that prevents a plausible error. Rare but consequential rules qualify. |
| Condense | The same decision can be expressed more directly without changing conditions, strength, ownership, or uncertainty. |
| Merge | Several passages govern the same decision with equivalent scope. Retain distinct conditions and exceptions. |
| Move | Substantial detail applies only to an identifiable branch, and its retrieval mechanism works in the target host. |
| Remove | Evidence shows duplication, obsolescence, irrelevant detail, or process without a useful decision, coordination need, quality benefit, or external obligation. |
| Investigate | The passage's purpose, authority, caller impact, or behavior is uncertain. Preserve it until the uncertainty is resolved. |

Try direct editing and deduplication before introducing new files. A glossary, lookup, or decompression instruction can cost more than the words it replaces. Treat repeated placement at an independent decision point as potentially useful rather than automatically redundant.

Stop at the smallest clear process and instruction set supported by preservation evidence. If a requested budget cannot fit the necessary contract, report the conflict and offer conditional loading or a larger budget. Do not remove essential requirements to hit a number.
