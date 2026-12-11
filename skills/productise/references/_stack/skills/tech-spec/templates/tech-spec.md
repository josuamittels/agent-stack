# Technical specification: <change name>

<!-- Adaptation instructions: Read the technical-specification guideline before filling this template. Keep the core outcome, bounded scope, observable requirements and edge behavior, technical approach, deliverables, dependencies, verification, and open decisions. Expand the affected design sections. Merge or remove irrelevant sections; explain an omission when it could conceal risk. Replace prompts with evidence, proposals, or explicit unknowns. Remove these instructions and unused rows before delivery. Use existing project IDs and formats. The implementation plan belongs in this document unless the project already has another authoritative plan. -->

## Document control

| Field | Value |
| --- | --- |
| Spec ID and revision | <Existing convention or proposed identifier> |
| State | <Draft / in review / accepted / superseded / implemented, with actual evidence> |
| Author, accountable owner, and team | <Known names, proposed roles, or unknown> |
| Reviewers and decision authority | <Roles, required decisions, actual review status> |
| Created / last updated | <Dates> |
| Technical readiness | <Ready for review / provisional, with affected blockers> |
| Repository baseline | <Repository and inspected revision, or unavailable / greenfield> |
| Linked inputs | <Pitch, shaped idea, design revision, epic, prior specs, related work> |
| Replaces / replaced by | <When applicable> |

## Summary and decision requested

<Explain the user or system problem, intended result, proposed approach, and decision needed. Make this understandable without reading the detailed design. Distinguish a proposal from an approved commitment.>

## Product context and shaped boundary

<Identify users and circumstances, current workflow, evidence of the problem, strategic relevance, and reason for acting now. Link the pitch and shaped scope rather than recreating the whole business case. Record conflicting input and what depends on its resolution.>

Investment appetite: <Known time, money, or capacity cap, its source, or unknown>

Essential first outcome: <Audience, supported environment, and complete core journey>

Constraints and deliberate compromises: <Binding decisions, no-gos, rabbit holes, and simplifications with their consequences>

### Goals and success after release

| Outcome or hypothesis | Measure and population | Baseline and source | Proposed target or learning criterion | Method, window, guardrails, and owner |
| --- | --- | --- | --- | --- |
| <User, business, or technical outcome> | <Definition and units> | <Known value or how to establish it> | <Basis or unresolved decision> | <How to observe and decide> |

### Scope and exclusions

In scope: <Capabilities, audiences, platforms, compatibility obligations, and required quality>

| Excluded or later work | Reason and disposition | Owner, follow-up, or revisit trigger |
| --- | --- | --- |
| <Plausibly expected adjacent capability> | <Deferred / rejected / owned elsewhere> | <Known pointer or explicit unknown> |

## Requirements and acceptance contract

<Use stable IDs and distinguish behavior from technical constraints. Mark provisional requirements and their unresolved decisions. Include refusal behavior when an excluded operation remains reachable.>

| ID | Requirement | Source and priority | Status or unresolved constraint |
| --- | --- | --- | --- |
| <R-01 or existing ID> | <Actor, condition, obligation, and observable result> | <Pitch, shaped decision, design, or technical constraint> | <Settled / proposed / blocked by Q-ID> |

| ID | Requirement IDs | Preconditions and trigger | Observable result | Verification method |
| --- | --- | --- | --- | --- |
| <AC-01> | <R-01> | <Given / when, or equivalent> | <Expected outcome, including relevant side effects> | <Test, inspection, or demonstration> |

### Edge cases and failure behavior

| Condition | Required behavior and state after failure | Requirement and acceptance IDs |
| --- | --- | --- |
| <Relevant absent, invalid, duplicate, stale, concurrent, unauthorized, interrupted, or partial work> | <Refusal, degradation, retry, recovery, or compensation> | <Traceable IDs> |

## Current system and evidence

<Describe existing responsibilities, interfaces, data, operating conditions, limitations, and prior attempts that affect this change. Separate what was inspected from documented intent and proposed behavior. For greenfield work, describe the verified external context and label internal structure as proposed.>

| Fact or constraint and evidence status | Source and locator | Revision or date | Limit or conflict and design consequence |
| --- | --- | --- | --- |
| <Observed / documented / reported / assumed> | <Inspected path, symbol, contract, record, or missing access> | <Known value> | <What this establishes and cannot establish> |

## Experience and design requirements

<For affected interfaces, link the authoritative frames and revision. Define actors, entry points, flow, completion, permissions, and recovery. Identify existing components and settled content. Keep unresolved design choices explicit rather than inventing a handoff.>

| State or transition | Visible behavior and content authority | Interaction, focus, and accessibility behavior | System contract or requirement |
| --- | --- | --- | --- |
| <Normal / loading / empty / validation / error / partial / denied / completed, as applicable> | <What people see and can do> | <Keyboard, announcements, cancellation, retry, undo, or persistence> | <ID or linked contract> |

<Record supported devices, responsive behavior, accessibility expectations and checks, localization, time zones, regional formats, and offline behavior where relevant. Identify the bounded Design decision needed for any blocked work.>

## Proposed architecture and logic

<Explain the solution end to end. Separate existing components from changes and additions. Identify responsibilities, boundaries, data ownership, external effects, invariants, business rules, state transitions, and failure handling. Leave reversible local code choices flexible.>

| Component or boundary | Existing behavior | Proposed change and responsibility | Affected callers and dependencies |
| --- | --- | --- | --- |
| <Known name or explicitly proposed component> | <Inspected behavior or unavailable> | <What changes and why> | <Consumers and contracts> |

<Add the diagram that clarifies the consequential boundary, sequence, lifecycle, or data relationship. Explain it in text. Keep names consistent across diagrams, contracts, requirements, and tasks. Use pseudocode only for logic that prose leaves ambiguous.>

### Decisions and credible alternatives

| Decision | Recommended approach and evidence | Strongest alternative and tradeoffs | Revisit condition and decision status |
| --- | --- | --- | --- |
| <Consequential choice> | <Fit to constraints and project practice> | <Why selected or rejected; costs and operating burden> | <What would change the decision> |

## Interfaces and integrations

<For each affected API, event, CLI, library, or file format, identify owner, producer, consumer, and authoritative schema. State exact operations and data shapes, types, units, validation, errors, authentication, and authorization. Add synthetic request/response or input/output examples, labeled current or proposed.>

<Specify applicable pagination, ordering, limits, timeout and retry ownership, idempotency, concurrency, acknowledgement and completion, duplicate delivery, cancellation, and reconciliation. Record old-client and mixed-version compatibility, deprecation, consumer coordination, and contract verification.>

| External dependency | Required capability and contract | Availability and evidence | Owner or proposed role | Prerequisite, lead time, cost, or fallback |
| --- | --- | --- | --- | --- |
| <Vendor, team, platform, or other system> | <What must exist> | <Verified / proposed / unavailable> | <Known / proposed / unknown> | <Limits and what blocks> |

## Data model, lifecycle, and migration

<Define affected entities, identifiers, fields and types, ownership, relationships, invariants, validation, access patterns, indexing, consistency, and conflict resolution. Link the authoritative schema. Identify sensitive fields and derived data.>

<Explain creation, update, retention, deletion, export, backup, restoration, and tenant boundaries where affected. State authoritative policies and unresolved data decisions.>

### Transition of existing data

| Phase | Change and compatible versions | Preconditions and verification gate | Retry, interruption, or recovery behavior | Owner and irreversible boundary |
| --- | --- | --- | --- | --- |
| <Expand / new writes / backfill / cutover / cleanup, as applicable> | <Schema, application, and data changes in sequence> | <Reconciliation of successful, rejected, failed, and pending records> | <Batching, checkpoints, restoration, or roll-forward> | <Known or proposed role; point of no return> |

<Explain invalid records, concurrent writes, resource limits, mixed deployments, reconciliation beyond counts when needed, backup verification, data-loss limits, and when old structures can be removed. Omit migration detail only when there is no affected existing data.>

## Quality requirements and limits

| Requirement ID and dimension | Target, units, and workload | Baseline or target basis | Measurement method and environment | Limit or unresolved decision |
| --- | --- | --- | --- | --- |
| <Relevant performance, load, reliability, durability, freshness, resource, platform, or cost requirement> | <Supported condition and threshold, not an invented number> | <Evidence or explicit proposal> | <How to verify> | <Saturation, degradation, or blocker> |

<Describe reliability mechanisms, recovery objectives, scaling limits, caching semantics, and offline synchronization only when relevant. Distinguish measured capacity from an estimate.>

## Security, privacy, and compliance constraints

<Identify trust boundaries, actors and permissions, misuse, sensitive data flows, and established policy obligations. Separate verified policy from unresolved specialist review.>

| Threat or data risk | Control and enforcement point | Verification | Owner or required decision |
| --- | --- | --- | --- |
| <Concrete risk for an affected operation> | <Identity, authorization, isolation, validation, redaction, secrets, or other relevant control> | <Check proving the control> | <Known / proposed / unknown> |

<Record collection, transfer, storage, logging, analytics, retention, deletion, residency, and consent where applicable. Use synthetic examples. Specify audit requirements and dependency controls where needed.>

## DevOps, infrastructure, and operation

### Environments, configuration, and delivery pipeline

<Describe affected local/test/staging/production environments, infrastructure-as-code, provisioning, configuration and secret references, permissions, networking, build artifacts, promotion, CI/CD gates, mixed-version deployment, and reproducibility. Identify prerequisite access and lead time. Mark commands as verified existing or proposed tooling.>

### Telemetry and operating cost

| Operational question | Signal and definition | Instrumentation, dimensions, and privacy limits | Baseline, threshold, and window | Responder or owner |
| --- | --- | --- | --- | --- |
| <What must operators detect?> | <Log / metric / trace / audit event> | <Location, volume and cardinality control, redaction> | <Evidence-based value or decision needed> | <Known / proposed / unknown> |

<Record ongoing cost drivers, workload assumptions, verified pricing references when used, budget limits, and unknowns. Link runbooks, escalation, support guidance, maintenance, and handover requirements.>

## Verification plan

| Check and linked requirement or acceptance IDs | Preconditions, data, and environment | Action or command | Expected evidence | Existing / planned / blocked and owner |
| --- | --- | --- | --- | --- |
| <Behavior, regression invariant, contract, failure, migration, accessibility, or load check> | <Reproducible setup> | <Verified command or proposed check> | <Concrete result and location> | <Status, role, and missing prerequisite> |

<Use risk-based depth. Identify external/manual verification, synthetic data needs, and unavailable checks. Keep release acceptance separate from post-release outcome measurement.>

## Implementation plan and milestones

<Start with a coherent slice or bounded feasibility task when that resolves a material uncertainty. Order tasks by prerequisites. Specify parallel work only when shared contracts and resources allow it. Add no application changes during specification authoring.>

| Task ID | Requirement IDs or enabling purpose | Deliverable and known or proposed entry points | Depends on task IDs | External prerequisites and blockers | Verification and completion evidence | Owner or role and status |
| --- | --- | --- | --- | --- | --- | --- |
| <T-01> | <R-IDs, or specific enabling reason> | <Concrete result and affected files/components> | <IDs, or none> | <Dependency, access, or Q-ID> | <Acceptance IDs, check, and expected result> | <Known / proposed / unknown; ready / provisional> |

| Milestone | Included tasks and dependency gate | Demonstrable result | Estimate and basis, if available | Decision or acceptance owner |
| --- | --- | --- | --- | --- |
| <Thin slice, risk retired, or release gate> | <Task IDs and prerequisites> | <Observable evidence> | <Range and assumptions, distinct from appetite and deadline> | <Known or proposed role> |

<Identify the critical prerequisites, integration checkpoints, feasible parallel groups, shared-file or contract coordination, and mismatch with appetite. Keep later opportunities outside this version's committed plan.>

## Release, adoption, and recovery

<Separate artifact deployment, data migration, enabling behavior, and adoption. Use a direct release when proportionate; otherwise specify stages below. Record communication, documentation, support, training, or partner coordination needed, without sending messages.>

| Stage or cohort | Entry conditions | Signals and observation window | Expansion or completion gate | Abort condition, action, and owner |
| --- | --- | --- | --- | --- |
| <Applicable exposure stage> | <Code/data/consumer readiness> | <Defined evidence> | <Supported criterion> | <Containment, rollback, or roll-forward> |

### Recovery procedure and limits

<State trigger, decision authority, ordered actions, compatible code and data versions, external side effects, restore or roll-forward procedure, loss limits, point of no return, and verification of recovered behavior. Identify scripts that must be built and tested. A flag flip alone does not undo earlier writes or external actions.>

Stabilization and cleanup: <Owner and exit conditions for temporary flags, compatibility paths, resources, documentation, and final handover>

## Risks, assumptions, dependencies, and open decisions

| ID and kind | Item, basis, and consequence | Affected requirements or tasks | Mitigation or evidence needed | Decision owner and resolution gate | Status |
| --- | --- | --- | --- | --- | --- |
| <Q-ID / risk / assumption / dependency> | <Specific uncertainty, not a generic concern> | <IDs and what is provisional> | <Concrete response or validation> | <Known / proposed / unknown; before which work or release> | <Open / resolved with source / accepted risk> |

<Record material disagreements and dispositions. An unknown prerequisite stays open. Distinguish a pending decision from an optional implementation preference.>

## Review and decision history

| Date and revision | Reviewer or decision owner | Feedback or decision and rationale | Affected sections or tasks | Evidence and status |
| --- | --- | --- | --- | --- |
| <Known value> | <Actual participant or proposed review role> | <What changed or remains pending> | <Links or IDs> | <Actual review / pending / approval source> |

<Summarize actual technical readiness, approval status, blocking work, and next decision. Update linked contracts and the plan when decisions change. Never record a recommended review as one already performed.>

## Supporting material

Glossary: <Unfamiliar terms and precise meanings>

Related work and references: <Authoritative product, design, architecture, contract, issue, policy, and operating documents with revision or date where known>

Acknowledgments: <People who actually contributed, when useful>
