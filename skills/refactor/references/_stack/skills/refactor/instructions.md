---
name: "refactor"
description: "Audit and refactor codebases and interacting component libraries. Plan code ownership, structure, duplication, legacy removal, and consistent implementation; migrate consumers in themed commits on refactor branches when requested."
version: "0.5.0"
created: "2026-11-15"
updated: "2026-12-15"
author:
  - "Josua Mittelstaedt"
references:
  - "Martin Fowler"
  - "React"
  - "GOV.UK Design System"
  - "TypeScript"
  - "npm"
type: "skill"
status: "experimental"
---

# Refactor

Turn inconsistent codebases into a coherent system through an evidence-backed audit, a dependency-ordered master plan, and verified incremental changes. Coordinate applications and shared libraries as one migration while preserving each repository's contracts.

## Scope

Use for comprehensive codebase cleanup, standardization, architectural consolidation, component-library alignment, duplication and obsolete-code removal, including scattered applications without a supplied design system or library. Understand existing design and content contracts only as needed to identify inconsistent implementations and preserve their intended behavior. Product/design-system improvement, UX assessment, copy-quality review, and localization improvement are outside this workflow. Do not trigger Design, Audit Design, Audit UX, Write, or Translate as cleanup stages; understanding existing behavior and meaning does not require running those workflows. Support audit-only, plan-only, and implementation requests. For a bounded feature or defect use [Build](../build/instructions.md). Refactor owns the audit and migration plan; Build owns implementation quality and review; [Ship](../ship/instructions.md) owns authorized Git delivery.

### Boundaries

An audit request authorizes investigation and reporting. Implement when the user requests implementation or complete cleanup; present the concrete master plan first and continue within that authorization. Resolve consequential unknowns before dependent changes. Preserve intended behavior and user-facing meaning by default. A cleanup request does not authorize redesign, UX improvements, copy rewriting, or new localization. Identify contract-changing proposals separately and resolve them before dependent edits; do not make them prerequisites when structural cleanup can proceed independently.

Honor applicable AGENTS.md files, architecture decisions, contracts, and user requirements. For conflicting requirements, quote the rules and paths, explain the practical consequences, and obtain a decision through Ask User Question. Also raise material conflicts between proposed engineering practices and established repository rules. Continue independent work while the affected action waits. After resolution, amend the authoritative Markdown instructions within the authorized repositories with the agreed rule. Preserve unrelated instructions. Never rewrite standards silently to justify a preferred implementation.

## Inputs

Use repository paths and relationships, requested mode, desired outcome, supported consumers and releases, constraints, design system, and delivery authorization. Recover these from context and accessible code. Require both sides before claiming a complete cross-repository audit; record unavailable packages, repositories, consumers, and runtimes as coverage gaps.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for the audit, master plan, decision records and migration notes.

### Coordination across domains

Keep one coordinator responsible for the combined audit, master plan, shared contracts, integration, verification, and delivery. For substantial implementation, default to about three domain agents when the dependency graph offers independently editable work. Choose boundaries from the actual codebase; a useful allocation is shared components and library APIs, application consumers and domain compositions, and repository tooling, structure, and legacy cleanup. These are examples, not fixed roles. Use fewer agents or sequential work when edits share files, contracts remain unsettled, or coordination would cost more than it saves. Respect host concurrency limits.

Before spawning implementation agents, settle shared API shapes, tokens, ownership, compatibility rules, and migration order in the master plan. Give each agent task IDs, exclusive writable paths, read-only dependencies, baseline SHA, applicable instructions, acceptance checks, and required return evidence. Explicitly assign shared files such as manifests, lockfiles, exports, and global styles to one owner. Agents must request scope transfers through the coordinator rather than editing another agent's files. Block dependent tasks until their prerequisite contracts and implementation are available; parallel work does not override migration order.

For UI consolidation, give domain agents the same established component contracts, token/style sources, approved exceptions, and consumer mappings. Assign shared tokens, typography, containers, and global styles to explicit code owners. Settle conflicting implementation authority before parallel edits so agents consolidate toward one existing contract rather than inventing competing designs.

Audit work may also use parallel read-only agents for architecture and package consumption, component families and implementation consistency, and legacy/tooling/conventions. Give them distinct questions and require locations, evidence, coverage limits, concrete consequences, and conflicting interpretations. The coordinator traces findings across domains, deduplicates them, investigates disagreement, and produces one master plan. Separate reports alone do not establish complete coverage.

Each implementation agent applies Build as a helper and returns its exact diff or commit range, checks and results, removed paths, contract changes, and remaining risks. Keep commit creation coordinated through Ship; agents must not independently push, merge, or release. In a shared checkout, serialize Git index and commit operations and stage only the owning task's paths. With isolated worktrees, agree integration order and rerun checks on the combined result. Update the ledger after each integrated wave.

Require explicit coordinator authorization for further delegation and reuse agents when practical. For final independent review, use an agent that did not author the reviewed implementation; an implementer reviewing its own domain is self-review. Run review after implementation slots become available when necessary. If subagents are unavailable, perform the work sequentially and report the limitation. Never describe parallel audits, implementation, or independent review as completed unless they actually ran.

### 1. Establish authority, baseline, and coverage

Read instructions at each root and affected subtree. Record Git roots, branches, HEADs, worktree status, remotes, pinned languages and frameworks, manifests, lockfiles, generators, workspace relationships, release policies, and required checks. Preserve unrelated edits; never stash, reset, or commit them implicitly.

Load [TypeScript conventions](../../guidelines/coding/typescript.md) for TS/TSX and [Python conventions](../../guidelines/coding/python.md) for Python. For other languages use repository guidance and verified official version-appropriate documentation. Treat formatter and lint configuration as evidence of established practice. Record contradictions instead of choosing a convenient rule.

Use [Think Deeper](../think-deeper/instructions.md) to select professional audit methods and falsifiable checks. For substantial multi-phase work use [Show Me Your Work](../show-me-your-work/instructions.md) for evidence and decisions. Start [the audit and master-plan template](templates/audit-plan.md) in the repository's documentation convention or agreed working location. Keep private code out of public research queries.

Understand the application or project's purpose and operating model before proposing structure changes. Read its overview and domain terminology, identify primary users/roles and implemented flows, and trace representative routes or commands through components, state, services, data, and resources. Inspect the running product when available to connect source structure to actual behavior. Use this context to identify responsibility, equivalent contracts, legitimate domain differences, shared sources, and what the refactor must preserve. This reconnaissance establishes how the project works; it does not assess whether its design, UX, wording, or localization should improve.

Inventory packages, entrypoints, routes, domains, exports, components, tokens, styles, assets, tests, tooling, and generated sources. Mark inspected, sampled, excluded, and inaccessible areas. Investigate every in-scope component family and package boundary; disclose sampling limits on repetitive callers. Run available baseline checks and representative journeys. Separate existing failures from new regressions.

### 2. Trace architecture and consumption

Map actual dependencies and ownership across entrypoints, domain rules, state, transport, persistence, UI, and packages. Inspect imports and runtime registration. Find cycles, deep imports, duplicate schemas and state owners, framework leakage, catch-all utilities, needless layers, misplaced domain logic, and unstable public APIs. Explain concrete consequences; file size alone is not a defect.

For each app-library edge inspect development and production resolution, workspace links versus published artifacts, export maps, declarations, module formats, peer dependencies, duplicated framework runtimes, CSS side effects, token/theme delivery, assets, SSR/client boundaries, packaging, and release order. A development alias that masks a broken package export is a finding. Verify how consumers actually receive updates.

Propose consistent ownership, naming, imports, and layout from the established architecture. Keep cohesive features together and dependencies directed toward stable contracts. Do not prescribe a monorepo, framework, component library, atomic-design hierarchy, or extra layers solely for neatness. Justify shared infrastructure with actual consumers and maintenance benefits.

Audit naming conventions across files, directories, packages, exports, component props, types, functions, routes, configuration, and translation keys. Establish the authoritative convention for each concern from project rules and actual contracts. Identify accidental casing, terminology, abbreviations, aliases, and singular/plural drift while preserving meaningful domain and language differences. Treat externally consumed names, URLs, persisted identifiers, and configuration keys as compatibility contracts; a rename needs a consumer migration or an explicit transition policy.

For localized products, inventory locale files, namespaces, resource loaders, source locales, fallback chains, extraction/generation tools, and translation ownership across all connected products and libraries. Compare directory and file organization, nesting versus flat keys, key naming, namespace boundaries, and how shared and product-specific messages are owned. Audit missing and extra keys, duplicate JSON keys, conflicting copies, hardcoded user-facing strings, unused-key candidates, interpolation names and types, plural/select branches, rich-text placeholders, and framework-specific message syntax. Check parity against the framework's rules: locales can legitimately require different plural categories or grammar. Do not flatten namespaces, merge equal-looking messages, or impose identical language structure without establishing semantic equivalence and translator context. Preserve translated values, fallback behavior, and locale-specific formatting during structural changes. These checks concern resource integrity and organization, not whether wording is persuasive, sufficient, or natural; detailed content assessment belongs to the separately scoped audit skills.

### 3. Audit component ownership and implementation consistency

Read [component decisions](references/component-decisions.md) to choose code boundaries, shared APIs, variants, and composition. Inventory implementations, aliases, wrappers, primitives, app-local copies, styles, tokens, and page compositions with their purposes, consumers, semantics, state ownership, and established contracts. Compare source, stories, tests, documented standards, and rendered states where needed to establish what the code actually does. Similar names or JSX alone do not prove equivalent contracts.

Identify different implementations of the same established pattern: copied inputs, separate spacing/typography values for one role, competing containers, repeated page sections, parallel helper APIs, or local overrides that bypass a shared component. Trace the cause and intended authority through project instructions, library contracts, actual consumers, relevant history, migration notes, and approved decisions. Recent changes can show an active migration but do not automatically supersede mature code. Understand the apparent direction enough to distinguish intentional alternatives from accidental drift; record uncertainty rather than treating aesthetic preference or age as deletion evidence.

Classify differences as duplication to consolidate, an implementation inconsistent with an established contract, a justified variant/composition/domain wrapper, a distinct contract, or a temporary adapter. Record the canonical source and why it owns the contract. Map every old API/import/style/default/state to a preserved destination and its consumer migration. Reuse established tokens and components; do not invent a better design, rewrite copy, or collapse genuinely different behavior under a shared visual shell.

Classify implementations as canonical, contextual alternatives, transitions, experiments, obsolete, or unresolved using supersession and consumer evidence. Map each superseded component, composition, token, stylesheet, and override to its replacement and removal task. Migrate supported consumers and states before deletion. Preserve justified alternatives with explicit ownership. Where no formal library exists, consolidate recurring implementations at the smallest justified shared boundary in the existing repository; documenting discovered ownership does not require creating a design system or a new package.

If conflicting patterns leave a consequential contract undecidable, use Think Harder and the shared clarification procedure to settle the intended source of truth. Continue independent cleanup. Report any optional UX, design, language, or localization concern separately without launching a specialist audit or turning it into a cleanup dependency. Existing approved decisions or supplied audit findings can establish preservation/migration targets; Refactor consumes that evidence without repeating the assessment or coordinating a new improvement workflow.

### 4. Audit legacy, artifacts, and comments

Investigate dead exports, dependencies, assets, flags, routes, stale configuration, duplicate tooling, backups, abandoned tests, and accidentally committed generated artifacts. Static unused-code reports supply candidates. Before deletion inspect dynamic imports, reflection, registries, template/CSS references, generators, CLIs, external consumers, deployment scripts, and retention obligations.

Maintain a removal ledger with item, evidence of obsolescence, consumers checked, replacement, wave, verification, and recovery. Preserve deployed migration history, required records, vendor sources, and source-of-truth relationships. Regenerate outputs through their owner. Empty text search alone cannot justify deleting public APIs or resources.

Require comment-free handwritten code throughout the agreed cleanup scope: production, tests, scripts, markup, styles, examples, and comment-capable configuration. Inventory explanatory comments, docstrings, TODOs, suppressions, regions, and disabled code. Encode intent through names, types, structure, validation, and meaningful tests; move necessary rationale to external documentation. Fix suppressed diagnostics at their cause. Never substitute inert strings. Preserve required legal notices and executable or machine-interpreted metadata; raise conflicts that prevent compliance. Use language-aware tooling plus manual inspection and report unsupported languages and excluded sources.

### 5. Produce the master plan

Produce a durable audit and plan using the template. Include current and target ownership maps, evidence-linked findings, component decisions, explicit removals, conflicts, and coverage limits. Each finding needs severity, location, concrete consequence, evidence, and confidence. Distinguish defects, hypotheses, and deliberate tradeoffs; avoid invented quality scores and unsupported universal rules.

For UI and localized code, record the existing authoritative component/resource contracts, code owners, preserved exceptions, affected routes/locales, and consumer migration matrix. Pair each implementation inconsistency with evidence, its established target, and regression checks. Link any supplied approved decisions to their source; do not turn a cleanup plan into a product or copy improvement backlog. Unresolved optional improvements do not block otherwise safe structural work.

Assign stable task IDs and dependencies. Each task names repositories and paths, destination API or structure, migration steps and callers, compatibility policy, acceptance checks, rollback, and themed commit. Prioritize broken contracts and verification prerequisites before consolidation, consumer migration, removal, and enforcement. Separate mechanical moves and formatting from semantic changes when independently viable. Keep each committed wave usable.

Maintain an explicit rename and reference ledger for changed names, paths, string keys, namespaces, and public contracts. Map every old identifier to its replacement, affected locales and products, direct and indirect consumers, migration task, compatibility/removal condition, and verification. Trace references through code, templates, dynamic key construction, route builders, tests, stories, documentation, examples, fixtures, configuration, extraction manifests, and translation-platform mappings when accessible. Resolve dynamic references through framework-aware analysis and runtime evidence; a global text replacement is insufficient. Mark inaccessible products or external consumers as unresolved coverage rather than claiming all mentions are fixed.

Across repositories specify compatible producer-consumer versions, release order, adapters and removal conditions, lockfile updates, and recovery if only one side ships. Use incremental abstraction where it enables a supported transition. Record retained exceptions with owners and removal triggers.

Use [Pre-Mortem](../pre-mortem/instructions.md) against completion of this migration. Probe unknown consumers, false component equivalence, changed focus or state behavior, destructive deletion, production resolution, rule conflicts, and partial delivery. Amend checks and sequence accordingly. Present the audit and concrete plan before edits; ask only about unresolved consequential choices or genuinely missing authorization.

### 6. Implement on refactor branches

Before code edits create a dedicated branch in every affected Git repository, normally `codex/refactor-<topic>` in Codex, following host and project naming rules. Record bases and branch names. Use isolated worktrees when existing edits require isolation. Resolve policy conflicts with the requested branch workflow through the conflict procedure before proceeding.

Invoke [Build](../build/instructions.md) as a helper for each coherent wave. Pass task IDs, resolved decisions, affected consumers, authoritative rules, baseline failures, target boundaries, the preservation baseline, acceptance checks, comment-removal scope, and compatibility constraints. Identify structural changes with no new interface/content decisions so Build preserves the existing contracts without initiating redesign. Expect code, verification evidence, and review findings; integrate and update the master plan before continuing. Build returns without separate objective evaluation.

When changing a name or resource structure, migrate every affected in-scope product and its references in the same coherent wave or the planned compatible sequence. Update translation lookups and resources for all supported locales, imports, exports, loaders, extraction configuration, generated outputs through their generators, tests, stories, examples, and documentation together. Preserve string meaning and placeholder contracts. Assign shared translation catalogs and naming maps to one agent owner. Retain old references only for documented supported compatibility or historical records that must remain accurate; identify them in the ledger rather than silently leaving stale mentions.

Use [Ship](../ship/instructions.md) for themed commits on the refactor branches. Pass the commit-only delivery boundary, repository rules, exact task scope, related branches, and check results. Group by coherent outcome and explain the affected contract. Link related cross-repository SHAs in the ledger. The implementation request authorizes these commits; pushing, merging, releases, and deployment follow explicit user and repository authority. Preserve the branch route unless resolved project instructions override it.

### 7. Verify the integrated result

Run applicable project checks and Build's risk-based checks on the final dependency graph. Add characterization tests before risky changes to untested behavior, compatibility tests for migrations, and regression tests for defects. Avoid tests that mirror implementation. Exercise consumers using the built or packed library artifact, including declarations, exports, styles, themes, and runtime identity.

Exercise affected journeys in the actual runtime. For UI consolidation inspect relevant wide/narrow layouts, keyboard focus, semantics, loading/error/empty/disabled states, controlled/uncontrolled behavior, forms, persistence, SSR/hydration, and variant interactions. Select from actual risk and state which combinations ran; representative coverage does not establish all combinations.

Verify that consolidated code still implements the established contracts across affected consumers and that obsolete implementations and overrides are removed. Reuse relevant acceptance criteria from supplied approved decisions without triggering specialist re-audits. Cleanup relies on Build's runtime/regression checks and independent implementation review against the preservation baseline.

Repeat duplicate, obsolete-reference, import-boundary, and language-aware comment checks. Reconcile each task and removal as complete, justified retention, user-agreed deferral, or blocked. Obtain Build's independent review over the integrated diff and both sides of package boundaries. Resolve substantiated findings and rerun affected checks. Report unavailable evidence.

For translation changes, run the project's resource parser, duplicate-key and schema checks, message compiler or extractor, and locale/key/placeholder checks where available. Exercise changed lookups and interpolation in the actual products, including supported plural/select cases, fallback and missing-key behavior, lazy-loaded namespaces, and representative long-text and RTL layouts when supported and affected. Search every affected repository for old names and paths, inspect remaining matches, and reconcile them against the rename ledger. Verify dynamic callers and built artifacts separately. Completion requires that each affected product and locale is migrated and verified, or explicitly reported as blocked or user-agreed deferred; clean search output alone does not prove reference completeness.

### 8. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/refactor/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

Read [verification evidence](references/verification.md) when assembling the record. This package checks migration task references and dependency order only; engineering judgment and software correctness require the checks above.

## Output

Return the audit, master plan, component decisions, removal ledger, resolved rule changes, coverage, verification evidence, and remaining gaps. For implementation include branches, bases and resulting SHAs, themed commits, release ordering, rollback, and review status. State the objective result with its limits. Link durable artifacts. Claim completion only for the inspected and verified scope, with no silently skipped tasks or unresolved blocking findings.
