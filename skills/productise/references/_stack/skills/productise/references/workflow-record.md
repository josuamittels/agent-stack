# Productise stage and approval record

Read this when presenting or resuming a review packet and when assembling runtime-check evidence. Keep one compact record in the task context or an authorized working location. It supports continuity and mechanical checks, not authentication or a substitute for the visible approval question.

## Capture real progress

Retain the original request, current stage, linked child artifacts and versions, current packet revision, pending question, actual user response, known blockers, and next permitted action. Use these stages as needed: shaping, technical planning, preparing review, awaiting approval, building, blocked, stopped, and implemented.

Record an event only when its handoff return, packet presentation, user response, or Build action actually occurs. Record a Build start at the handoff boundary, after approval and before the first implementation action. Keep events in observed order. Do not reconstruct a convenient history, invent message references, or turn a recommendation into an approval. Preserve earlier versions needed to explain a change rather than overwriting them.

Freeze the complete product brief, technical specification, and review packet presented for a revision. Compute SHA-256 separately over each exact UTF-8 text. Preserve newlines and use a calculation tool, not a guessed digest. Bind approval to these three fingerprints. Matching hashes establish equal text, not user identity, authority, comprehension, consent, or implementation correctness.

If a material change is needed, invalidate the old approval for the changed work, revise through the owning stages, and present a new packet revision. Keep approved snapshots frozen. Routine implementation notes do not revise the approved scope and do not require a new packet. On resume, recover both the actual response and exact artifacts before treating approval as current. Missing evidence is a reason to stop the dependent action, not infer consent.

## Runtime-check evidence

For a terminal real invocation, follow the [Spawn Evals runner contract](../../spawn-evals/references/runner.md). Supply the normal record fields, complete UTF-8 artifacts through `output_files`, and `evidence.workflow` with:

- `complete`: `true` only when the event list covers the invocation's relevant coordination actions. If coverage is missing or uncertain, use `false` and describe the limit. The checker cannot independently verify this assertion.
- `outcome`: `stopped`, `blocked`, or `implemented`. An invocation still awaiting approval is pending rather than terminal.
- `events`: an ordered array of the events below. Output references are keys in the runner's loaded `outputs`, not filesystem paths. Every historical snapshot referenced by an event needs its full text supplied as an output. The keys are chosen by the invocation; no separate public document suite is required.

| Event `type` | Required fields and meaning |
| --- | --- |
| `shape_product` | `artifact`: returned brief output key. `disposition`: `proceed`, `discover`, `defer`, or `no_build`. A completed Shape Product handoff, including a reconciliation of a supplied brief, occurred. |
| `tech_spec` | `artifact`: returned specification output key. `product`: the preceding shaped brief output key it consumes. |
| `presented` | `revision`: unique packet revision. `product`, `spec`, `packet`: output keys for the exact current artifacts. `snapshot`: fingerprints as defined below. `presentation_ref`: actual chat message, tool response, or visible-artifact reference establishing that the packet was presented. |
| `approved` | `revision` and `snapshot`: the exact pending packet and fingerprints. `source`: `user`. `response_ref`: actual response reference. `response_excerpt`: relevant explicit approval wording, retained without rewriting. The coordinator establishes meaning and authority from the actual response; the checker only checks the recorded markers. |
| `declined` | `revision` and `response_ref`: the actual refusal or deferral of that packet. |
| `invalidated` | `revision` and `reason`: approval is no longer applicable to the changed work. |
| `build_started` | `revision` and `snapshot`: the approved packet used for the Build handoff. Record before implementation begins. |
| `build_completed` | `revision` and `artifact`: actual Build report output key for that handoff. A report can describe incomplete work; its existence alone does not establish implementation success. |

Each `snapshot` is an object containing exactly `product`, `spec`, and `packet`, each a lowercase 64-character SHA-256 digest. For a presented event, hashes correspond to the referenced outputs. An approval and Build start repeat that exact snapshot. Use a new revision for a revised presentation, and retain the prior artifacts for any earlier events.

An invalidation, refusal, newer shaping/specification return, or newer presentation clears the previous approval for future Build starts. A revision cannot be approved before it is presented. A Build report follows its matching start. For an `implemented` outcome, the latest presented revision must have a matching Build return; the coordinator still checks its actual result and completion evidence.

The package checks declared stage ordering and fingerprint-bound recorded approval. Absent or malformed evidence is unverified. Confirmed order or fingerprint violations fail. It does not determine whether all events were disclosed, the quoted response really grants consent, the executive summary is useful, the plan is sound, or Build succeeded. Those remain live workflow responsibilities. Do not run these checks on Create Skill's authoring result or invent an invocation to demonstrate a pass.
