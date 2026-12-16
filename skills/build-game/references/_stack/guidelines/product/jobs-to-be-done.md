---
name: "jobs-to-be-done"
description: "Investigate the progress people seek in a situation, map jobs and switching forces, define desired outcomes, and translate evidence into product choices."
version: "0.1.0"
created: "2026-12-10"
updated: "2026-12-10"
author:
  - "Josua Mittelstaedt"
references:
  - "Clayton Christensen Institute"
  - "roadmap.sh"
type: "reference"
status: "experimental"
---

# Jobs to Be Done

Use Jobs to Be Done to understand the progress people seek in a particular situation and why they choose, keep, replace, or avoid a solution. It is useful when exploring demand, defining a product's competition, investigating adoption, and choosing needs to address.

A job describes progress independently of the current product. A task is an action taken along the way. A desired outcome states how someone judges successful progress. A feature is one possible means of helping. Keeping these distinctions clear prevents a research exercise from becoming a list of requested capabilities.

## Choose the question before the method

Two useful approaches emphasize different parts of the problem. A progress and switching inquiry reconstructs why a person moved from one way of working to another, including the forces that encouraged and inhibited change. A job and outcome inquiry decomposes what people are trying to accomplish and the criteria for doing it well.

Default to a qualitative progress inquiry when demand or switching is unclear. Add a job map and outcome analysis when workflow quality and underserved needs are the main questions. If using a formal branded outcome methodology, follow its actual procedure; an informal importance-satisfaction exercise should not be presented as that complete method.

Jobs complement other product tools. Personas can capture responsibilities, capabilities, access needs, and context that affect a job. Journey maps describe an experienced sequence, often around a particular service. [User stories](user-story.md) describe bounded delivery behavior. None is automatically a substitute for the others.

## Define the unit of inquiry

State the person or role, the circumstance, the progress being investigated, and the decision the research should inform. Include the relevant buyer, user, approver, and beneficiary if they differ. In a business product, procurement success and everyday task success may involve different jobs.

Choose a scope that the product can meaningfully influence. "Live a good life" is too broad for most product decisions. "Click the reschedule button" is tied to a solution. "Adapt an appointment to changed plans without losing reliable access to the service" is a useful candidate job for a booking product.

Do not assume everyone in one demographic group has the same job. Conversely, do not erase differences in disability, resources, authority, or access when those change the situation or feasible alternatives.

## Recruit around real episodes

Find people who recently encountered the situation, switched solutions, abandoned an attempt, or deliberately stayed with an existing approach. Include relevant noncustomers and unsuccessful adopters when the question concerns demand. Recruiting only enthusiastic existing users hides barriers and alternatives.

Use a small initial set of interviews to discover patterns, then add participants where consequential uncertainty or variation remains. Qualitative interviews do not estimate market prevalence or causal effects. If prevalence matters to the investment choice, plan an appropriately designed quantitative study after the concepts and questions are clear.

Obtain appropriate consent, protect identifying details, and follow the organization's research and retention rules. Separate verbatim observations from interpretation in the notes. Record recruitment criteria and missing perspectives so the team knows whom the findings may represent.

## Reconstruct the episode before asking for opinions

Begin with a specific recent incident. Ask the participant to walk through events and decisions in order, using artifacts or observations where available. Open questions about actual behavior are more useful than a hypothetical request to design the product.

Useful prompts include:

- What was happening when you first realized the existing approach was insufficient?
- What did you do first, and what happened next?
- Which options did you consider, including keeping the current approach?
- What made a new option appealing? What worried you about changing?
- Who else influenced the choice, paid for it, approved it, or had to use it?
- What time, money, effort, or risk did you accept?
- What told you the result was good enough? What remained unresolved?

Follow the sequence from the first trigger through search, consideration, commitment, first use, and later evaluation when those stages occurred. Do not force a tidy purchasing timeline onto an emergency, an imposed workplace system, or a decision the participant did not control.

Avoid "Would you use our automated scheduler?" before understanding the problem. It introduces a solution and invites speculation. If participants request a feature, ask for the event that made it necessary and what they did without it.

## Examine functional, emotional, and social progress

Functional progress concerns what someone needs to accomplish. Emotional progress concerns how they want to feel in the situation. Social progress concerns how they want to be perceived or relate to others. These dimensions can interact, but each needs evidence.

For example, a person may need to change an appointment, feel confident that the change succeeded, and avoid appearing unreliable to a colleague coordinating transport. Treat that as a hypothesis until an actual episode supports it. Do not infer embarrassment, anxiety, or status motives merely because they make a persuasive product story.

Map forces that explain adoption:

| Force | Question | Product implication to investigate |
| --- | --- | --- |
| Pressure from the current situation | What makes the existing approach inadequate now? | Whether the problem is consequential enough to prompt action. |
| Attraction of a new approach | What improvement makes an alternative appealing? | Which promise matters and whether it is credible. |
| Anxiety about change | What might be lost or go wrong? | Trust, reversibility, migration, and recovery needs. |
| Habit and existing commitments | What makes staying easier or more acceptable? | Training, coordination, integration, and switching costs. |

The forces are explanatory prompts, not quantities to add into a psychological score. A positive reaction to a feature does not establish that its benefit overcomes the effort or risk of switching.

## Write job statements at a useful level

For a situation-driven statement, use: "When [circumstance], I want to [progress], so that [meaningful outcome]." For a stable functional job, a verb-object construction with context may be clearer. Use the form that preserves what was learned without forcing different ideas into one sentence.

| Weak statement | Stronger candidate | Why it is more useful |
| --- | --- | --- |
| I need a booking app. | When plans change, I want to rearrange my appointment while retaining a valid booking. | Leaves room for several solutions. |
| Send me a reminder notification. | Before I travel, I want to know the current appointment time so I can plan the journey. | Describes progress rather than a channel. |
| Make scheduling effortless. | Reduce the coordination required to agree a replacement time with the people involved. | Names a tractable outcome while leaving measurement to be defined. |

Attach the statement to evidence, relevant situations, current alternatives, and unresolved questions. It is a synthesis, not a quotation unless the participant actually used those words. Preserve materially different jobs instead of combining them into an abstract statement that fits everyone.

## Map the job and desired outcomes

Break the job into meaningful steps from recognizing the need to confirming completion. Map what the person needs to accomplish rather than reproducing the current interface. Include preparation, coordination, exceptions, and monitoring when they affect success.

For each step, identify desired outcomes with a direction, measure, and context. "Reduce the time needed to find an eligible replacement slot" is more useful than "make search better." A desired outcome is not automatically a committed product target; establish the baseline and feasibility before setting one.

This fictional example illustrates the distinction:

| Job step | Desired outcome | Evidence or measure to establish |
| --- | --- | --- |
| Recognize a conflict | Identify whether a change is needed before the change deadline. | Missed deadlines and how people discover conflicts. |
| Find an alternative | Reduce time spent finding a feasible replacement. | Search time and coordination steps in real episodes. |
| Check eligibility | Know which changes are permitted before committing effort. | Ineligible attempts and misunderstood rules. |
| Make the change | Preserve a valid appointment if the replacement cannot be secured. | Failed changes, lost bookings, and recovery behavior. |
| Confirm completion | Know the current booking and what others need to be told. | Confirmation uncertainty and repeated support contacts. |

Distinguish a job map from a story map. The job map describes the work and success criteria independently of the product. A story map organizes product support and release slices around a journey.

## Compare patterns without manufacturing prevalence

Group episodes by common triggers, constraints, desired progress, alternatives, and switching barriers. Keep contradictory cases visible. Distinguish recurring observations from a plausible interpretation and an untested hypothesis.

Use an evidence table with participant or episode IDs, situation, observed behavior, candidate job, alternative, outcome, and confidence limits. Report counts within the recruited sample where helpful, but do not describe them as population shares. A pattern appearing several times can justify further inquiry without proving a large market exists.

Evaluate importance and current satisfaction within relevant groups using [Impact scoring](impact-scoring.md). Check whether low satisfaction reflects a fixable limitation, a tradeoff people accept, or a constraint the product cannot address. A job can be important and already well served.

## Turn findings into product choices

For each shortlisted need, generate several solution approaches, including improvements to existing workflows and ways to reduce adoption barriers. Connect each approach to the specific outcome it is expected to improve. Consider the total experience: reliable recovery or assisted service may matter more than a novel interface.

Test desirability, usability, feasibility, and organizational sustainability with methods suited to each question. Observation and interviews reveal context. Prototypes examine comprehension and interaction. Behavioral pilots examine whether people adopt and complete the job under real constraints. Commercial commitments can examine willingness to pay when designed honestly. None of these alone demonstrates all dimensions of product viability.

Translate selected opportunities into [vision and strategy](vision.md), a [pitch or feature brief](pitch.md), and later [user stories](user-story.md). Preserve a traceable chain from episode evidence to job, desired outcome, hypothesis, intervention, and observed result.

## Completion check

The work is decision-ready when the team can explain who seeks what progress, in which situation, with which current alternatives and barriers; distinguish evidence from synthesis; and name the next decision and unresolved assumption. Revisit the job framing when adoption contradicts expectations or circumstances change. A polished job statement is a starting point for judgment, not a validated explanation of every customer's behavior.
