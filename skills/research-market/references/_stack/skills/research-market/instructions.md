---
name: "research-market"
description: "Build or refresh a comprehensive Markdown market study for strategy, covering demand, size, competitors, entry economics, scenarios and underserved segments."
version: "0.4.0"
created: "2026-12-15"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "K-Dense AI"
  - "Anthropic"
  - "Government Office for Science"
  - "Harvard Business School"
  - "U.S. Small Business Administration"
type: "skill"
status: "experimental"
---

# Research Market

Create a single reference that lets a future strategy team reconstruct what was known, why it mattered and what would change the conclusions.

## Scope

Use for industry studies, segment assessments, competitive landscapes and market entry or expansion research. For a general evidence review use the Research skill. Keep ownership of market synthesis here. A single company lookup or a request for one statistic rarely needs this workflow.

### Boundaries

Research public and authorized private material. Obtain separate authorization before contacting people, purchasing data or publishing. Never imply desk research represents interviews or a representative sample. State which decisions remain unsupported.

## Inputs

Require a market, segment or customer problem. Use supplied geography, time horizon, decision, company capabilities, constraints, prior research and audience. Infer a defensible perimeter where possible. If no company is specified, compare plausible entrant types and state their assumed assets. Default to the latest comparable period, a five-year history and a five-year outlook. Extend for long investment cycles. Explain departures.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

### 1. Frame the decision

Open the [report template](templates/market-report.md) as a working outline. Turn the brief into questions whose answers could change a decision. For each, record the initial hypothesis, competing explanation, discriminating observation and evidence needed. Include the case for staying out. Test the perimeter against what buyers actually switched to after price, quality or availability shocks. Separate adjacent pools and show how a wider definition changes the answer.

#### Explore related markets before searching

Invoke [Mind Wandering](../mind-wandering/instructions.md) with the user's market description, buying situation, decision and fixed constraints. Keep the original question as the return point. Explore what buyers did before this category existed, where the same budget could go, which complements or suppliers control adoption, and which firms could enter from another industry. Look further afield for markets that have already faced a similar technology shift, policy change or distribution bottleneck.

Turn promising connections into searches. For each, name the related market, the mechanism linking it to the decision, terminology used there, a concrete query and evidence that could rule the link out. Prioritize leads that could change the competitor list, demand estimate, barriers or opportunity ranking. For example, a study of office lunch delivery could search workplace catering tenders for canteen contracts and meal allowance policies for competing uses of employer budgets.

### 2. Build the evidence base

Invoke [Research Web](../research-web/instructions.md) for discovery, original page retrieval and verification. Group related questions for one web goblin and pass the initial Mind Wandering leads, prior findings and remaining gaps. Reuse its follow-up searches across rounds. If unavailable, use ordinary web search and open original pages, documents and datasets directly. Report the fallback. If live access fails, use accessible evidence, identify stale or missing coverage and mark the report provisional.

Run the selected searches alongside the core market queries. If results keep pointing to the same vendors, leave demand unexplained or reveal an unexpected buyer alternative, return to Mind Wandering with that evidence. Stop expanding when new leads repeat or no longer affect the decision. Verify transferability before using an analogy. Count adjacent sales only when evidence supports a revised boundary and reconcile overlaps.

Search in relevant local languages, historical names, industry codes and buyer terminology. Work across these sources and pursue citations upstream.

- Start with national statistics, customs, regulators, tenders, registries, standards and industry associations for denominators and constraints.
- Inspect filings, investor calls, product documentation, archived prices, distributor lists, hiring, patents and customer wins for supply and strategy. Verify signals of intent against actual delivery.
- Seek buyer surveys, procurement outcomes, usage, churn, reviews and community accounts for behavior. Record selection bias, missing voices and sample design.
- Seek free sector and outlook reports from McKinsey and peers, specialist institutes, universities, the UN and relevant agencies, OECD, World Bank and regional bodies. Trace assumptions to data and check sponsor incentives. Use scholarship for disputed mechanisms and causal claims.

For material studies or complex datasets use [Interrogate](../interrogate/instructions.md) to extract methods, locators, findings and limits. Track original data families so syndicated figures count once. Cross-check pivotal claims independently. Investigate disagreement by scope, date, method and incentives. Preserve credible dissent and show how each reading changes the decision. Never cite snippets as findings.

### 3. Reconstruct the market from both sides

Use [Jobs to Be Done](../../guidelines/product/jobs-to-be-done.md) to segment by occasion and constraint. Match buying roles and budgets to real alternatives. Estimate demand from eligible units, penetration, usage and realized price. Independently reconstruct supply from shipments, capacity, transactions or scoped revenues. Normalize periods, exchange rates, inflation, channels and gross versus net values. Reconcile residuals before choosing a range. Where inputs fail, show bounds or the missing variable.

Build a competitor register from independent lists, then search each segment and region for local providers, private firms, substitutes, entrants, failures and acquisitions. Follow customer shortlists and peer references. Resolve aliases, ownership and double counting. Research every identified in-scope player individually using the profile in the template. Work in batches without dropping the tail. Mark unknown fields and attempted sources. Repeat discovery until independent passes yield no material additions or a documented constraint intervenes. Report coverage against an independent denominator where possible. Keep unfinished profiles visible and label partial work.

### 4. Explain value capture and change

Use the value chain and Porter’s Five Forces to explain bargaining power, entry costs and margin migration. Test each force against observed prices, switching, investment or exits. Use PESTLE to scan for external change. Follow important drivers through adoption constraints, buyer behavior, costs, competitor reactions and second-order effects. Compare published scenarios on common assumptions before developing distinct internally consistent futures.

Invoke [Think Deeper](../think-deeper/instructions.md) on the most consequential uncertainties. Ask what else explains the pattern, who benefits if the consensus fails and which observation would reverse the ranking. Search again for counterexamples, failed analogues and evidence outside the dominant industry narrative. Recompute affected estimates. Stress-test every shortlisted move including waiting against each future. Use [Pre-Mortem](../pre-mortem/instructions.md) on the leading move and integrate failure mechanisms, warning signs and mitigations.

### 5. Assemble and challenge the reference

Use [Write](../write/instructions.md) locally in Article style with plain language. Read parts III–V of the [academic guide](../../guidelines/languages/academia.md) for narrative structure, developed explanations and evidence placement. Open each chapter with the question at stake. Explain the surprise or tension, weigh evidence and rival accounts, then show what follows for the decision. Write the executive synthesis last.

Trace each recommendation back to a buyer, competitor response, calculation and source. Recalculate headline numbers, reconcile totals across chapters and check that every cited source supports the precise claim. Follow unresolved high-impact questions back through discovery. On refresh, preserve prior vintages, compare forecasts with outcomes and propagate revisions through dependent conclusions.

Supply the complete report as output_files.main and the unique register IDs as evidence.player_ids. For a genuinely empty register supply an empty list and evidence.empty_reason explaining the search outcome.

### 6. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/<skill-name>/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Return one navigable Markdown report with its evidence, calculations, competitor profiles and update instructions embedded. Link the file and summarize the decision, strongest contrary evidence, coverage gaps, fallbacks and verification status. Distinguish mechanical coverage checks from judgments about completeness or truth.
