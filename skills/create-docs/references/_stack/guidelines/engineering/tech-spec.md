---
name: "technical-specifications"
description: "Formulate, structure, review, and maintain software technical specifications and implementation plans grounded in product intent, design behavior, existing architecture, and delivery constraints."
version: "0.1.0"
created: "2026-12-11"
updated: "2026-12-11"
author:
  - "Josua Mittelstaedt"
references:
  - "Zara Cooper"
  - "Dániel Emőd Kovács"
  - "Notion"
  - "Spec Coding"
type: "reference"
status: "experimental"
---

# Technical specifications

A technical specification gives the people building, testing, reviewing, and operating a change a shared implementation contract. It connects a bounded product outcome to system behavior, technical decisions, verification, and delivery. A reader should be able to identify what changes, why the approach fits, how to implement it, and which decisions still prevent work.

Use this reference for software features, systems, integrations, infrastructure changes, and migrations. Adapt the depth to the change's risk, affected boundaries, reversibility, and coordination needs. A short change can have a short spec. A destructive migration needs a transition design even when the code change is small.

## Establish the document's responsibility

The product pitch explains the opportunity and proposed investment. A shaped idea bounds the solution, appetite, exclusions, and main risks. The technical spec translates that direction into implementable behavior within the actual system. Link those inputs and summarize only the context needed to assess the engineering choices.

An interaction or visual design owns detailed experience decisions. An architecture decision record preserves the rationale for one consequential choice. An API schema defines an interface precisely. Link these authoritative artifacts rather than maintaining competing copies. Keep essential behavior and cross-artifact dependencies understandable in the spec itself.

Record when inputs conflict. For example, a pitch may promise offline access while the shaped scope assumes a network connection. Do not silently drop one constraint. Identify the decision owner, affected requirements, and work that remains provisional.

Technical elaboration may reveal that the shaped scope cannot fit the appetite. Explain the constraint and propose a smaller coherent slice or a feasibility investigation. Preserve the difference between an investment cap, an effort estimate, and an approved deadline. A specification does not authorize implementation, spending, or release.

## Choose proportionate coverage

Every spec needs an identifiable change and owner, a problem and bounded outcome, scope and exclusions, observable requirements and edge behavior, an implementation approach, deliverables and dependencies, verification, and remaining decisions. These can be paragraphs in a small spec. Use the coverage map below to decide where more detail belongs.

| Area | Expand when | Required decision or evidence |
| --- | --- | --- |
| Current system | Existing behavior or constraints affect the change. | Inspected implementation, contracts, configuration, and relevant limitations. |
| Experience and design | People interact with changed behavior. | Journey, states, permissions, content, accessibility, and design authority. |
| Architecture and logic | Responsibilities, boundaries, or behavior change. | Components, control and data flow, invariants, and failure handling. |
| Interfaces and integrations | Callers, consumers, or external systems are affected. | Contract, compatibility, errors, limits, and ownership. |
| Data and migration | Storage, meaning, retention, or existing records change. | Schema, lifecycle, transition, reconciliation, and recovery. |
| Quality requirements | Timing, load, reliability, cost, or supported platforms constrain delivery. | Measurable targets with conditions and a verification method. |
| Security and privacy | Identity, permissions, trust boundaries, or sensitive data are involved. | Threats, controls, data handling, and necessary specialist review. |
| DevOps and operations | The change is deployed, hosted, or operated. | Environment and pipeline changes, configuration, telemetry, recovery, and support. |
| Release and adoption | Exposure, compatibility, or operational risk needs coordination. | Release sequence, health gates, abort conditions, and communication. |
| Implementation plan | Work spans steps, owners, or deliverables. | Dependency-ordered, independently verifiable tasks and milestones. |

Assess all areas before omitting one. Remove irrelevant prompts from the finished document. Record a short applicability explanation when omission could otherwise conceal a material risk. "No persistent data is introduced; the existing cache expiry applies" explains a decision better than an empty migration section. Missing information is an open question, not evidence that an area is irrelevant.

Keep large schemas, runbooks, and detailed designs in linked supporting files when they impair scanning. Identify their path, version or revision, owner, and relationship to the spec. The executive summary should remain usable without reading those files.

## Gather context before prescribing a solution

Inspect the pitch, shaped brief, designs, prior decisions, and relevant project instructions. For an existing codebase, inspect affected modules, callers, schemas, tests, dependency versions, build configuration, CI, deployment configuration, and operational documentation as needed. Follow the actual paths and behavior before choosing a replacement architecture.

Keep a concise evidence inventory. Record source locations and revision or retrieval date for facts that constrain the design. Distinguish observed implementation, documented intent, reported behavior, assumptions, and proposals. If code and documentation disagree, describe the difference and its effect on the plan.

For a greenfield system, identify the available team capabilities, target environment, integration contracts, expected usage, and operating constraints. Mark repository layout and tooling as proposed. When a repository or production data is inaccessible, name the gap and limit affected decisions. Do not invent current modules, exact commands, traffic figures, incident history, or team standards.

Use project conventions by default. A new runtime, service, database, queue, or vendor needs a requirement it satisfies, evidence of fit, and an account of implementation and operating burden. Verify changing platform behavior against current primary documentation when the design depends on it. Keep secrets and confidential production data out of research queries and examples.

## Organize for different readers

Lead with the user or system problem, the proposed result, the recommended approach, and the decision requested. Then progress through requirements, current context, design, delivery, and unresolved matters. Provide a contents list for a long document. Use descriptive headings, a glossary for unfamiliar domain terms, and stable links to supporting artifacts.

Record the following document controls:

- Title and stable identifier, if the project uses one.
- Author, accountable owner or proposed role, team, and relevant reviewers.
- Created and updated dates, document revision, and inspected repository revision where available.
- State, such as draft, in review, accepted, superseded, or implemented, following project conventions.
- Pitch, shaped scope, design, issue or epic, prior specs, and replacement links.

Document state and engineering readiness answer different questions. A draft can be technically detailed without approval. An accepted spec can later acquire a new blocker. Record actual decisions and approvals with their source and date. Leave unknown owners and pending reviews explicit. Never infer approval from a filled template or a successful structural check.

## Formulate requirements that settle behavior

Give each in-scope requirement a stable identifier, source, priority, and observable statement. Reuse existing identifiers where possible. Separate product behavior, technical constraints, and operating quality so each can be verified appropriately. Keep identifiers stable as wording changes. Mark removed or deferred requirements with their disposition when other artifacts reference them.

Use one obligation per statement. Define the actor, triggering condition, action, result, and relevant boundary. Reserve "must" for binding requirements, "default to" for a preferred choice with exceptions, and "may" for an option. Avoid an unexplained "should" in an acceptance contract. Define any formal requirements terminology the project actually adopts rather than implying standards compliance.

Replace vague adjectives with conditions. "The report is fast" leaves the workload and threshold unknown. An illustrative requirement is: "For accounts with at most 5,000 rows, the report API returns within 800 ms at p95 under the agreed 20-request-per-second test load." Those numbers are example values, not defaults. Record the baseline, target basis, measurement location, and environment. If the threshold is unknown, name the decision or measurement needed instead of inventing one.

Describe acceptance as a precondition, trigger, and observable outcome. Given/When/Then is useful when it clarifies a scenario, but a precise equivalent is acceptable. Keep user acceptance distinct from internal design invariants. A UI result can be checked externally, while a data migration may also require record reconciliation.

For each changed capability, examine relevant boundary conditions: absent, empty, malformed, duplicate, stale, oversized, concurrent, unauthorized, interrupted, and partially successful work. State the actual behavior for those that matter. Include prevention or refusal behavior when callers can attempt an excluded operation. Do not add rejection criteria for unrelated features that have no entry point in this change.

Separate acceptance before release from product success after release. "An authorized user can complete the export" is delivery evidence. "Fewer users need support to export" is an outcome hypothesis requiring a baseline, population, observation window, and measurement method. Neither proves the other.

## Define scope and preserve shaping decisions

State the first audience, supported platforms or versions, complete core journey, essential capabilities, and boundaries. Carry forward appetite, no-gos, known traps, and deliberate simplifications from the shaped idea. Explain a simplification's user and operational consequences. Reducing scope does not justify leaving necessary permission, recovery, or trust behavior undefined.

Distinguish deferred work from rejected choices and work owned elsewhere. Record the reason and a known follow-up reference, owner, or revisit trigger where useful. A possible future extension is not a delivery commitment. If an exclusion becomes necessary to satisfy a binding requirement, surface the conflict and revise the proposed scope explicitly.

## Specify experience and presentation behavior

For interface changes, identify actors, entry points, navigation, completion, and recovery. Link exact design frames or the relevant design revision. Map the change to existing components and interaction conventions. Settle behavior that affects implementation: validation timing, progress, persistence, cancellation, retry, undo, focus movement, and feedback after actions.

Describe normal, loading, empty, error, partial, permission-denied, and completed states where applicable. Explain what happens when the page refreshes, the connection disappears, another user changes the record, or the user returns later. Define exact copy when meaning or a contract depends on it. Otherwise link the content authority and name unresolved content needs.

Record applicable accessibility expectations and how they will be checked, including keyboard behavior, focus, names, error association, announcements, and motion where affected. Cover responsive layout, supported devices, localization, time zones, regional formats, and right-to-left behavior when relevant. Do not claim accessibility conformance without appropriate evidence.

Reuse a settled design handoff. If visual or interaction decisions remain consequential, request a bounded design result or mark the affected work provisional. The engineering spec must not quietly substitute an invented experience for unresolved product intent.

## Explain architecture and technical decisions

Describe the existing and proposed system separately. Identify the changed components, their responsibilities, boundaries, data ownership, and affected consumers. Show the end-to-end flow for the primary scenario and important failure paths. Define business rules, invariants, state transitions, and side effects at the points where they constrain implementation.

Choose diagrams by the question: a component diagram for responsibility boundaries, a sequence diagram for interactions over time, a state model for lifecycle rules, or a data model for relationships. Include a text explanation and distinguish existing, changed, and proposed elements. Keep identifiers consistent with contracts and tasks. A diagram that repeats a simple sentence is optional.

For each consequential choice, state the constraint it satisfies, credible alternatives, tradeoffs, evidence, and condition for revisiting it. Consider reuse or a smaller change before introducing a new abstraction. Compare total delivery and operating cost, team capability, compatibility, failure behavior, and reversibility where material. Do not pad the document with alternatives that cannot plausibly meet the requirement.

Settle decisions needed for safe independent work. Leave local function decomposition and other reversible implementation choices flexible unless they affect a shared contract or quality constraint. Use pseudocode to clarify difficult logic, not to simulate a complete implementation.

## Define interfaces and external dependencies

For each changed API, event, CLI, library, file format, or integration, identify its owner, producers, consumers, and authoritative contract. State operation names, request and response shapes, types, required and nullable fields, validation, units, dates and time zones, and error behavior. Include representative valid and invalid examples using synthetic data. Label examples as current or proposed.

Specify authentication and authorization, pagination, ordering, limits, timeouts, retries, idempotency, duplicate delivery, and concurrency semantics when callers depend on them. State which effects can repeat safely and which cannot. For asynchronous work, define acknowledgement, completion, status, cancellation, redelivery, poison-message handling, and reconciliation as needed.

Explain compatibility with old clients and mixed deployments. Identify versioning, deprecation, consumer coordination, and contract tests where required. For vendors, record verified capabilities, quotas, sandbox access, availability assumptions, procurement or provisioning lead time, data handling, cost model, and exit constraints that can change the decision. Proposed services are dependencies to obtain, not resources already available.

## Design data lifecycle and transitions

Name entities, ownership boundaries, identifiers, relationships, constraints, validation, access patterns, and consistency guarantees. Record storage types and units that affect meaning. Identify authoritative and derived values, indexing needs, expected volume with its evidence, and conflict resolution. Avoid a full database tutorial when one field changes.

Describe data creation, reading, update, deletion, retention, export, backup, and restoration where affected. Include tenant isolation and handling of sensitive fields. Distinguish deleting active data from removing it from backups or external systems. State policy constraints from authoritative project sources rather than inventing retention periods or legal requirements.

For migration or backfill, specify preconditions, coexistence of versions, expansion, new writes, backfill, read cutover, reconciliation, and eventual cleanup in the applicable order. Define batch limits, retry safety, checkpointing, interrupted-run recovery, handling of invalid records, and load controls where needed. State how successful, excluded, failed, and pending records are accounted for. Choose reconciliation appropriate to the transformation, rather than relying on row counts alone.

Identify destructive steps, required decisions before them, and the point after which rollback cannot restore the original state. A code rollback does not reverse data mutations or external side effects. Specify restoration or roll-forward, data loss limits, compatible application versions, and the check that proves recovery worked.

## Set quality, security, and privacy constraints

Define the quality dimensions that can change the design: latency, throughput, concurrency, availability, durability, freshness, resource use, supported environments, and cost. Give units, workload, measurement method, and a justified target or explicit unknown. Distinguish a measured capacity from an untested estimate. Describe saturation and degradation behavior before proposing scaling machinery.

For reliability, locate timeouts, retry ownership, retry bounds, overload behavior, partial failure, and recovery responsibility. For caching, define validity, expiry, invalidation, stale reads, and consistency with authorization. For offline operation, define synchronization, conflict handling, and limits. Include these mechanisms only when the change needs them.

Identify trust boundaries and plausible misuse, then tie controls to affected data or operations. Specify identity, permission checks, least privilege, secret handling, input validation, sensitive output handling, audit events, and isolation where relevant. Include dependency and supply-chain considerations when introducing executable dependencies. Avoid using "secure" as a substitute for an explicit control and verification plan.

Map personal or confidential data through collection, transfer, storage, logs, analytics, and deletion. State minimization, redaction, consent, residency, and access constraints when established by the project. Separate known policy from questions needing security, privacy, or legal review. Do not reproduce production secrets, identifiers, or complete sensitive request bodies in examples or telemetry plans.

## Plan DevOps, operations, and support

Describe changes to development, test, staging, and production environments as applicable. Identify infrastructure, configuration, secret references, permissions, networking, build artifacts, and deployment ownership. Follow existing infrastructure-as-code and CI/CD practices. State new provisioning requirements and lead times rather than assuming infrastructure appears during implementation.

Specify build, test, security, migration, and deployment gates appropriate to the change. Explain artifact promotion, configuration differences, compatibility during mixed versions, and reproducibility where relevant. Include local setup or test commands only after checking their existence and prerequisites. Label commands for tools not yet built as proposed work.

Choose telemetry from questions operators must answer. For each necessary signal, record its definition, instrument location, dimensions, privacy limits, threshold or baseline needed, observation window, and responder. Control high-cardinality labels and logging volume. Distinguish diagnostic logs, health metrics, traces, audit records, and product events.

Identify expected operating cost drivers and meaningful limits. Include storage growth, traffic, vendor requests, support effort, and ongoing ownership where material. Use a documented pricing input and workload assumption for estimates. Keep unknown cost visible rather than inventing precision.

Describe runbook additions, incident escalation, support guidance, maintenance, and handover. Record a known owner or a proposed role. A spec author is not automatically the production on-call owner.

## Define verification and success evidence

Map every in-scope requirement to acceptance evidence. Use the lowest-cost method that proves the relevant behavior: inspection, unit, integration, contract, end-to-end, manual, accessibility, migration, performance, or failure testing. Add depth for costly or irreversible failure. Avoid coverage percentages and a test at every layer unless they answer a specific risk.

For each check, state the requirement, preconditions, data, environment, action, expected result, and evidence location. Separate tests that exist from tests to create and checks that cannot yet run. Include regression invariants and incompatible or failure cases. Keep test data synthetic or appropriately protected.

For product success, record the measure, denominator, population, baseline, target or learning question, observation period, guardrails, and decision owner. State how missing baselines will be obtained. A proposed target is not an observed result. A deployed feature, passing build, or structurally complete spec does not establish user benefit.

## Build a dependency-aware implementation plan

Decompose the solution into deliverables with observable completion. Lead with a thin end-to-end slice when it reduces uncertainty or enables early verification. Place a bounded feasibility task first when a consequential assumption is untested. Give that task a question, evidence to produce, and a continue, change, or stop decision.

For each task, name the intended result, linked requirements or enabling purpose, affected components or proposed entry points, prerequisites, owner or role, verification, and completion evidence. Identify provisional work and the decision that blocks it. An implementation task that merely says "add tests" or "set up backend" needs a concrete result and scope.

Order tasks by actual prerequisites. Record parallel opportunities only when inputs and shared contracts permit independent work. Account for shared files, schema ownership, integration checkpoints, infrastructure lead time, and external dependencies. Avoid cycles. Distinguish task dependencies from external conditions so a vendor dependency is not mistaken for an internal task identifier.

Group tasks into milestones that produce a demonstrable capability, retire a risk, or pass a transition gate. Record estimates as ranges with basis, assumptions, and uncertainty when useful. Add calendar dates only with a real scheduling basis. If the plan exceeds appetite, expose the mismatch and propose scope or sequencing changes. Do not promise delivery by compressing necessary verification or recovery work.

## Specify release, exposure, and recovery

Separate deploying artifacts, migrating data, enabling behavior, and completing adoption. Choose direct or staged exposure according to risk and project practice. A staged release needs a cohort, entry criteria, observation window, health signals, expansion gate, abort condition, and responsible role. Thresholds require a basis. Do not copy illustrative percentages or introduce feature-flag infrastructure for a trivial change without reason.

Identify user, support, partner, and operator communication, documentation, training, and compatibility notices where needed. Describe the plan without sending messages or scheduling work. Name temporary flags, compatibility paths, resources, and metrics to remove after stabilization, with an owner and exit condition.

Make recovery executable as a plan: trigger, decision authority, action sequence, data and external-effect implications, expected duration or unknown, and verification of restored behavior. State which steps are proposed scripts to build. If rollback is unsafe, describe containment and roll-forward and mark the required readiness decision. Release should not depend on the author being available to explain an undocumented action.

## Review decisions and keep the spec current

Keep risks, assumptions, dependencies, and questions distinct. A risk is a possible failure with an impact and response. An assumption is an unverified condition the plan relies on. A dependency is something required from another task, system, or owner. A question is an unresolved decision. Link related entries rather than repeating contradictory versions.

Give each material open item an owner or proposed role, affected requirement or task, evidence needed, resolution point, and disposition. Tie a deadline to a meaningful gate when calendar dates are unknown. A local naming preference can remain flexible. Unknown authorization, compatibility, destructive data behavior, or release recovery can block affected work.

Review from three perspectives: product intent and scope, experience behavior, and engineering feasibility and operation. Include security, data, infrastructure, support, or consumer owners when their responsibilities change. Record feedback and actual dispositions. A solo consistency pass is useful, but it does not establish stakeholder agreement or independent approval.

Before describing work as ready, check that the design, contracts, state behavior, requirements, tasks, and verification agree. Every in-scope requirement needs acceptance coverage and implementation responsibility. Every implementation task needs a requirement or a justified enabling purpose. Confirm dependencies can be satisfied and material blockers are visible. Structural checks can find broken references and cycles, but cannot prove completeness, feasibility, safety, or correct product interpretation.

Use the project's approval process. Until approval evidence exists, deliver a proposed spec with clear readiness limits. When decisions change during implementation, update the contract, affected tasks, tests, diagrams, and decision record together. Preserve meaningful rationale, acknowledge contributors who actually helped, link related work, and mark superseded material so later readers can find the current authority.

## Worked example

The following is an illustrative fragment for a reservation change. Its behavior and identifiers are examples, not evidence of a real product.

| Item | Specification fragment |
| --- | --- |
| Requirement R-01 | A customer can move their own reservation to an available slot before the cancellation deadline. |
| Acceptance AC-01 | Given an eligible reservation and available slot, when its customer confirms the move, the reservation keeps its identifier and appears in the new slot. |
| Acceptance AC-02 | Given another customer claims the slot first, when the move is submitted, the original reservation remains and the customer receives an availability error with a way to choose again. |
| Technical decision | Validate ownership and eligibility on the server. Commit the slot claim and reservation change atomically using the project's supported transaction mechanism. |
| Open item Q-01 | Product owner must confirm deadline rules and time zone before eligibility logic is ready. R-01 and the eligibility task remain provisional. |
| Delivery task T-01 | Define the move contract and fixtures for AC-01 and AC-02. Link the proposed schema and the existing contract-test entry point if inspected. |
| Delivery task T-02 | Implement the atomic move after T-01, with conflict and authorization checks. Verify that a losing concurrent request preserves the original reservation. |
| Release note | Disabling the new entry point stops further moves. Completed moves remain valid; reversing them requires an explicit customer and data policy rather than an automatic code rollback. |

The example connects intent, failure behavior, a technical invariant, a decision dependency, and observable delivery. Add operational detail only where the actual reservation system requires it.
