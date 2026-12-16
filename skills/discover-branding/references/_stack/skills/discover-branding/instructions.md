---
name: discover-branding
description: "Co-create a new brand from scratch through founder dialogue, market research and contrasting visual and verbal directions. Choose a direction together and turn it into BRAND.md."
version: "0.3.0"
created: "2026-12-15"
updated: "2026-12-17"
author:
  - "Josua Mittelstaedt"
references:
  - "Jake Knapp"
  - "Martina Boshra"
  - "Eric Migicovsky"
  - "Pew Research Center"
  - "Pentagram"
type: "skill"
status: "experimental"
---

# Discover Branding

Help the user decide what their brand stands for, how customers should recognize it and how it should behave. Develop an identity the business can deliver and the user wants to stand behind.

## Scope

Use when the identity is open, including a new venture or a deliberate repositioning. Preserve any fixed elements. For an established identity that only needs documenting, go directly to [Create Branding Guide](../create-branding-guide/instructions.md).

Keep concepts separate from finished artwork, production files and name clearance. Do not recruit, contact people, distribute surveys, purchase research or publish without authorization.

## Inputs

Start with an idea, a customer problem or the user's motivation. A name, website and market report are optional. Inspect supplied materials, constraints and prior decisions first. Use the user's language. If starting with a blank slate, open with a story prompt from the workshop.

### Default Procedures

When task input is needed from the user, route the question through [ask-user-question](../ask-user-question/instructions.md) for preparation, delivery, and interpretation. First invoke [think-harder](../think-harder/instructions.md) when ambiguity, missing information, or competing interpretations may be resolved from context, relevant guidance, evidence, or a reasonable default. Skip Think Harder for direct permission or approval gates, explicitly requested interviews, and facts or preferences only the user can supply. Ask only about consequential unresolved items. Continue independent work and preserve approval requirements.

If any discipline is unavailable, perform it directly and report the fallback. Carry unresolved constraints forward and do not invent answers or pretend the dependency ran.

## Workflow

Use [Write](../write/instructions.md) in Technical style for the discovery report, positioning rationale and brand guidance. Preserve interview quotes.

### 1. Start a conversation

Read the [workshop template](templates/workshop.md). Use it throughout discovery. Explain the next decision in plain language. Ask one open question at a time by default and wait for the user's answer before building on it. Let the user tell their story before offering options. Avoid sending the whole questionnaire.

Find the occasion that prompted the work, who makes the final call, the first customer situation and what is fixed. Explore personal references, dislikes, ambition and constraints. For each important answer, reflect what it would change in the brand. Invite correction. If the user is unsure, offer contrasting concrete examples and ask what feels wrong or missing.

Keep track of decisions, reasons, new questions and unresolved disagreements. Route empirical questions to research, taste and commitments to the user, and creative uncertainties to experiments. Revisit earlier choices when new evidence changes their basis. On resumption, summarize the last decision and pick up the first material open question.

### 2. Establish what customers can tell us

Read supplied studies and original sources. Check audience, occasion, geography, date, method, alternatives, customer language, trust cues and competitor positioning. Reuse an adequate analysis or equivalent evidence. A detailed description of the founder's preferred customer alone cannot establish what buyers value.

When the market picture is missing or materially incomplete, invoke [Research Market](../research-market/instructions.md) with the customer problem, market, known constraints, sources and decisions at stake. Ask which needs, buying situations, substitutes, objections and competitor promises affect positioning. Retain its report for reference. Bring the findings that change identity decisions into the conversation.

For focused gaps or new questions, use [Research Web](../research-web/instructions.md) to inspect original sources, including relevant customer accounts, category studies and competitors' actual touchpoints. Reuse prior searches. Compare competitors' messages, prices, proof, visual conventions and behavior with what customers actually say or do. Cite URLs or file locators and dates. Distinguish public claims, anecdotes and measured behavior. Avoid inferring aesthetic preferences from demographics.

If access is limited, state what remains unknown, continue with explicit hypotheses and identify a test. Respect any restriction on external research. For primary research or a disputed customer assumption, adapt the [interview and survey template](templates/customer-research.md). Use real responses only. A prepared survey is a plan until fieldwork takes place.

### 3. Agree on a position

Show a short comparison of what the user wants, what customers appear to need, what alternatives already offer and what this business can prove. Highlight a tension and the evidence that could overturn your recommendation. When founder taste conflicts with market evidence, show the cost of each choice and propose a way to preserve the underlying intent.

Draft a positioning sentence and a concrete reason to believe it. Agree on the priority audience, alternative, promise, limits and distinguishing behavior. Ask what the user would change or sacrifice. Resolve consequential objections before developing directions. Reuse decisions already made. A delegated choice remains labeled as such.

### 4. Explore genuinely different directions

Invoke [Mind Wandering](../mind-wandering/instructions.md) with the position, user references, customer evidence and fixed constraints. Explore a familiar category signal, a contrasting point of view and an analogy outside the industry. Translate each promising idea into behavior, language and form. Drop directions that differ only in decoration or depend on an unsupported promise.

Develop two or three directions by default with the workshop's comparison prompts. Use equally detailed applications for the same first impression and difficult customer moment. Include actual copy and concrete visual choices. Where useful and available, show original rough studies or attributed references. Identify what each reference contributes. Avoid presenting third-party assets as the new identity.

Show the applications before explaining your preference. Ask what the user noticed, which choice feels like them and where it could fail. Then compare the options against the agreed criteria and recommend one with reasons. Give the user room to reject all of them. Explore a new question, revise or recombine and show the result again when feedback changes the idea.

### 5. Settle the identity

Stress-test the leading direction on a different touchpoint. Try removing the logo, changing the emotional context or putting it beside a close competitor. Check whether the promise still comes through and what would be hard to deliver. Distinguish your critique from customer feedback.

Read back the proposed decision in the user's language. Include the direction name, exact positioning sentence, visual and verbal commitments, risks and unresolved details. Ask the user to select, amend or reject it unless already settled or explicitly delegated. Never interpret silence as agreement. If a decision is pending, return the options and next question. Resume after the answer. If the user requests an interim guide, mark it provisional.

### 6. Formalize the result

Write DISCOVERY.md using the shareable brief in the workshop template. Include only material suitable for the guide. Keep private notes and identifiable survey responses out. Record whether the direction is user-selected, delegated or provisional. Preserve the final direction name and positioning sentence as separate, plain-text lines.

Invoke [Create Branding Guide](../create-branding-guide/instructions.md) as a helper with DISCOVERY.md as the established identity source, the intended applications, supporting evidence, authorized assets, constraints and destination. Request BRAND.md and voice-profile.md alongside the brief. Ask it to cite the brief in Sources, carry the direction name into Design brief and reproduce the positioning sentence in Positioning and audiences, each on its own plain-text line. Preserve decision status. New specifications remain proposals unless adopted. Missing logos stay identified as missing.

Review the returned guide and voice profile against the decision and the examples. Resolve transcription errors and broken asset links. Return consequential creative changes to the user. If the helper is unavailable, preserve the brief and report the unfinished handoff.

For completed handoffs, supply output_files.brief and output_files.main for DISCOVERY.md and BRAND.md. Set evidence.direction and evidence.positioning to the two exact lines from the settled decision before writing the files.

### 7. Validate implementation

When invoked as a helper, return to the owning workflow without separate evaluation. For a skill with meaningful, deterministic, task-specific checks, invoke [Spawn Evals](../spawn-evals/instructions.md) once with a structured invocation record containing the original request, resolved constraints and their source, complete UTF-8 outputs, and machine-readable evidence. Its objective package in `src/evals/discover-branding/` defines only those checks. Report PASS, FAIL, or NOT PASSED — UNVERIFIED with the failing or unavailable verification steps. Do not use model judges, sub-agents, qualitative assessments, weighted scores, or synthetic scenarios. If no package exists for an objectively checkable skill, report NOT PASSED — UNVERIFIED; do not create one during an ordinary skill invocation. If no meaningful objective check is possible for this skill, omit this entire validation section and all Spawn Evals references from the skill.

## Output

Link directly to DISCOVERY.md, BRAND.md, voice-profile.md, any accompanying sources/ folder and any market report produced. Summarize the choice, why it fits, what remains untested and the next observation that could change it. Make clear which decisions came from the user and which were delegated.
