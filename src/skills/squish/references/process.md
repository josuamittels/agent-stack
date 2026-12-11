# Simplify templates and plans

Read when the target prescribes a document structure or process. Optimize the work it causes, not just its word count. A short template can still demand hours of unnecessary documentation.

## Retain what helps someone act

For each section, field, step, approval, or artifact, identify its user and purpose. Keep it when it enables a necessary decision, resolves consequential uncertainty, coordinates a dependency, prevents a plausible failure, or meets an external obligation. Explain its value concretely. "For completeness" and "the template requires it" do not establish value on their own.

Remove unused detail and repeated facts. Merge artifacts serving the same audience and decision. Reuse an existing approval or source rather than requiring it to be recreated. Make conditional material conditional at its source, so future runs omit it too. Preserve required approvals, machine interfaces, and controls for actual risks. When authority or consumer impact is unclear, flag the item rather than deleting it.

## Match precision to consequence

A bounded, reversible task with settled requirements usually needs a brief statement of the change, relevant constraints or dependencies, and a way to verify completion. These may fit in a few sentences. This is a sufficiency test, not a mandatory three-section template.

Add detail where ambiguity could cause costly rework or harm: public contracts, data migration, access control, irreversible actions, cross-team dependencies, or uncertain behavior. State exact values and order when correctness depends on them. Leave reversible local implementation choices to the implementer. Defer speculative detail until the decision is needed, with a clear trigger if follow-up matters.

Remove inapplicable headings instead of filling them with repeated "N/A" statements, unless an external review requires explicit coverage. Do not replace every removed table with a checklist or every removed report with another report. Keep useful detail together when splitting it would make the reader search.

## Example

For an illustrative change that renames an existing settings label without changing behavior, an architecture matrix, migration plan, rollout committee, and multiple approval stages add no demonstrated value. A sufficient plan could be:

> Change the settings label from "Alerts" to "Notifications" in the existing locale resources. Keep the keys and behavior unchanged. Check the affected screen in each supported locale for the correct text and clipping.

A change to notification permissions or delivery behavior needs its relevant contracts and failure cases. The short label plan is not a template for those changes.

## Check the result

Read the simplified artifact as the person who must use it. Can they identify the intended outcome, act without guessing a consequential fact, and recognize completion? If a necessary answer is missing, restore the smallest useful explanation. Compare required artifacts and steps as well as text. Claim saved reading or execution time only when measured; otherwise explain which work was removed and why it was unnecessary.
