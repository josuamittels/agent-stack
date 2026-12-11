---
name: "productise"
description: "Coordinate an idea through Shape Product and Tech Spec, present an executive decision summary and final implementation plan, obtain explicit user approval, then use Build to implement and verify the approved scope."
version: "0.1.0"
created: "2026-12-11"
updated: "2026-12-11"
author:
  - "Josua Mittelstaedt"
references:
  - "Addy Osmani"
  - "Affaan Mustafa"
  - "LangChain"
type: "skill"
status: "experimental"
---

# Productise

Coordinate a product outcome from initial idea to verified implementation. Invoke Shape Product first, then Tech Spec, present the most impactful decisions and final implementation plan, ask the user to approve that concrete plan, and invoke Build only after approval. Keep evidence, scope, decisions, and verification connected across the handoffs.

## Scope

Use when the user wants holistic product shaping, technical planning, and implementation as one coordinated workflow. An idea, feature request, business case, or loosely defined problem is a valid starting point. Productise owns the sequence and approval boundary. Its child skills own product judgment, technical specification, and engineering execution.

Use [Shape Product](../shape-product/instructions.md) alone for product direction and a brief, [Tech Spec](../tech-spec/instructions.md) alone for technical planning, or [Build](../build/instructions.md) directly for an already settled implementation request. Creating or editing Productise's own instructions does not start this runtime workflow.

### Boundaries

Before the explicit pre-Build approval, perform only authorized inspection, research, planning, and preparation of review artifacts. Do not edit application code, scaffold a product, run code-producing spikes, execute migrations, provision services, or call Build to discover or prepare the plan. A proposed prototype or experiment is implementation work when it creates a working system and remains behind the gate.

A request to productise authorizes preparation of the concrete proposal, not automatic implementation. Product-direction agreement, approval of an earlier specification, silence, a timeout, or the coordinator's recommendation does not approve the final plan. Keep external publication, spending, communication, destructive actions, and deployment within their own established authorization boundaries. Build approval alone does not authorize shipping, and this workflow does not automatically invoke Ship.

Preserve unrelated work and accepted constraints. Do not fabricate research, estimates, reviews, approvals, successful checks, or child-skill execution. Do not turn a discovery, deferral, or no-build recommendation into a mandatory backlog merely to complete the sequence.

## Inputs

Require an identifiable product idea or desired outcome. Recover the target product or repository, audience, existing artifacts, constraints, authority, and permissions from the conversation and accessible sources. Use the children's input contracts to resolve missing facts rather than conducting a second generic interview.

Before each handoff, read its current substantive instructions. Use the host's supported skill mechanism when available, otherwise read and apply the linked local workflow in context. A substantive draft is usable when available. If a required child or resource is unavailable, name the exact dependency, finish independent preparation, and stop the dependent transition. Do not silently substitute a generic plan or claim that a child ran.

Use [templates/approval-packet.md](templates/approval-packet.md) to assemble the user-facing decision checkpoint. Read [references/workflow-record.md](references/workflow-record.md) when recording stage progress, presenting the packet, resuming, or constructing runtime-check evidence. It defines a compact stage record and frozen artifact identity, not another product specification.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Keep one working chain of linked product brief, technical specification, final review packet, approval, and Build result. Reuse child artifacts and decisions rather than generating duplicate competing plans. Scale their depth to the outcome while preserving the explicit sequence and approval checkpoint.

### 1. Establish the coordination context

Identify the requested outcome, relevant project instructions, existing work, current stage, and available planning artifacts. Distinguish user-owned facts from facts available in product or technical sources. Pass those sources and settled answers to the children so they can avoid repeating questions.

On a new invocation, begin with Shape Product even when a prior brief is supplied. Ask it to reuse and reconcile valid evidence and decisions rather than rediscover everything. On a continuation, recover the actual stage record, child returns, presented packet, and user response before choosing the next permitted action. A new turn does not invalidate a still-current approval; missing or changed approval evidence prevents resuming implementation.

Keep planning records in the task context or an authorized working location, outside public artifacts unless publication was requested. Preserve frozen approved versions. If the host cannot retain the necessary context, explain that limit and recover the actual artifacts and decision before proceeding.

### 2. Invoke Shape Product

Pass the original idea or request, intended outcome, existing brief if any, relevant research and analytics, known user and stakeholder context, repository references, constraints, capacity, and current authorization. Ask for its evidence-backed product direction and coherent product brief, including scope, exclusions, essential stories where justified, success measures, risks, and the next decision.

Integrate its findings and preserve the distinction between facts, assumptions, proposals, and unresolved questions. Record the returned brief and disposition. If it recommends further discovery, deferral, an existing non-product approach, or no build, explain that outcome and stop before Tech Spec and Build unless a subsequently supported direction justifies continuing. Do not weaken Shape Product's judgment to force implementation.

For a buildable direction, carry the selected problem, target group, job, business rationale, first scope, acceptance expectations, quality needs, dependencies, and evidence limits into Tech Spec. Product framing remains owned by Shape Product.

### 3. Invoke Tech Spec

Pass the exact shaped brief and its source/version, relevant repository access and project instructions, current architecture or contracts, settled designs, constraints, available capacity, and the intended Build handoff. Authorize only necessary planning within the requested outcome. Expect a technical specification with a dependency-ordered implementation plan, traceable requirements and acceptance checks, operating implications, and explicit blockers.

Let Tech Spec resolve necessary design input within its planning contract. Reuse existing complete design decisions. Settle consequential experience, permission, failure/recovery, architecture, data, compatibility, security, and operational choices before asking the user to approve implementation. Do not invoke Build early to obtain them. If a necessary design or technical decision cannot be settled, name the affected work and obtain the missing input rather than disguising a provisional plan as final.

Reconcile conflicts between the specification and product brief. Return a product-value or scope conflict to Shape Product, and a technical feasibility or contract conflict to Tech Spec. Carry resulting changes through both artifacts. A complete technical document does not establish approval or product demand.

Continue to review when a coherent implementation scope can be proposed responsibly. Nonblocking unknowns need a bounded resolution step and a gate before affected work. A blocker that prevents a responsible final plan must be resolved or excluded explicitly before asking for Build approval.

### 4. Present the executive summary and final implementation plan

Apply [Write](../write/instructions.md) in technical style to assemble one review packet from the template. Lead with the proposed user and business outcome, the recommendation, and the most impactful decisions. Prioritize consequences for value, usability, scope, cost or capacity, feasibility, trust, operations, reversibility, and timing. Explain important alternatives rejected, accepted compromises, and remaining risks. Label unsupported estimates and proposed values rather than inventing precision.

Follow the executive summary with the actual final implementation plan, not just a link or a promise to produce it after approval. Preserve Tech Spec's task and requirement IDs, dependency order, coherent slices, known or proposed entry points, prerequisites, verification checkpoints, applicable rollout/recovery work, and completion conditions. State essential scope, later opportunities, explicit exclusions, and any gate before dependent tasks. Include the relevant final Design contract by reference when one exists.

Keep the packet and specification consistent. Assign the packet a stable revision and link the exact product brief and specification it summarizes. Freeze their complete texts and record their fingerprints as described in the workflow record. Present enough detail in the conversation or accessible review artifact for the user to assess the decisions and work. A hidden file or inaccessible link does not satisfy this checkpoint.

### 5. Ask for approval and wait

After presenting both sections, use [Ask User Question](../ask-user-question/instructions.md) to ask whether the user approves implementing the identified packet revision. Explain that this checkpoint is required by Productise's pre-Build approval rule. Offer approval, requested changes, or deferral where the host supports those choices. Do not send this direct approval gate through Think Harder or guess the user's answer.

Wait for an explicit, unambiguous user response. With a prose question, end the turn after the question. With an asynchronous tool, only independent read-only work may continue while it is pending. Do not call Build or perform implementation in the meantime. In unattended use, return the packet as awaiting approval.

Bind a clear approval to the actual presented revision and frozen brief/specification/packet. Record the response reference and relevant wording. A bare "yes" suffices only when it clearly answers the one pending implementation approval. If the user changes scope in the same response, revise and present the affected packet before treating that different plan as approved. Do not infer consent from enthusiasm or approval of product direction alone.

On requested changes, return to the owning planning stage, update dependent artifacts, present the revised executive summary and final plan, and ask again for that revision. On deferral or refusal, retain the work and stop. Reuse a still-current approval across continuations and routine work within its scope; do not ask again for each task.

### 6. Invoke Build within the approved scope

Before the first implementation action, recheck the actual approval and frozen artifact identities against the presented packet. If the artifact, approval, or scope cannot be reconciled, stop and repair the review state. A structural check or matching fingerprint cannot itself authenticate user consent.

Pass Build the original outcome, approved product brief and technical specification, final implementation sequence, acceptance and verification requirements, relevant Design decisions, repository state, approval reference, exact boundaries, and unresolved but bounded prerequisites. Expect implemented behavior, actual checks, runtime evidence where applicable, independent engineering-review status, and remaining gaps. Build owns execution and its existing helper contracts; Productise does not replace them with a separate generic audit or duplicate task plan.

Tell Build to return before a material departure from the approved product, architecture, interfaces, data handling, quality, operating cost, dependencies, or scope. Route the issue to the owning planning stage, update the executive decisions and final plan, invalidate approval for the changed work, and reopen the same checkpoint. Routine technical choices that preserve approved behavior, risk, and boundaries do not need fresh approval. Keep unaffected authorized work moving only when it is safe and independent.

Record actual progress, blockers, and the Build return. If the product no longer deserves implementation, stop and explain the evidence rather than escalating commitment to finish the original idea.

### 7. Reconcile delivery with the approved outcome

Compare the delivered behavior and Build evidence with the approved first scope, requirements, and completion conditions. Preserve Build's required tests, runtime inspection, cleanup, and independent-review limits. Resolve supported in-scope gaps through Build. Do not report implementation complete merely because planning or approval is complete.

Return the implemented result, material decisions, actual verification, accepted deviations, remaining risks, and relevant product-outcome validation still needed. Distinguish shipped behavior from a local implementation and both from a proposal. Do not automatically publish, deploy, merge, or release after Build. Respect separately established delivery authorization when it is part of the task.

### 8. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/<skill-name>/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

The package is `src/evals/productise/`. Use [the workflow-record contract](references/workflow-record.md) to supply completed stage evidence and exact snapshot texts through the runner's output files. It checks declared handoff ordering and recorded approval-to-snapshot binding only. It does not authenticate consent, establish completeness of a supplied event history, grade the plan, or verify software correctness. Apply it when the invocation terminates with implementation, a blocker, or a shaped stop. An unanswered approval checkpoint is pending work, not a completed invocation to grade.

## Output

Before approval, return the executive decision summary and complete final implementation plan with the identified revision, scope, exclusions, risks, source artifacts, and explicit approval question. State awaiting approval and stop before Build.

After approval and Build, return implemented behavior and verification evidence against the approved plan, with unresolved gaps and delivery status. For a shaped no-build outcome or a blocking dependency, return the recommendation, retained artifacts, and precise next decision instead of implying that the full sequence ran.
