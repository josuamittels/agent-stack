---
name: "gamification-and-game-design"
description: "Reference for designing games and gamified applications: player motivation, mechanics and dynamics, meaningful choices, onboarding, progression, rewards, economies, narrative, social play, balancing, accessibility, and playtesting."
version: "0.1.0"
created: "2026-12-10"
updated: "2026-12-10"
author:
  - "Josua Mittelstaedt"
references:
  - "Robin Hunicke"
  - "Marc LeBlanc"
  - "Robert Zubek"
  - "Yu-kai Chou"
  - "Richard M. Ryan"
  - "C. Scott Rigby"
  - "Andrew Przybylski"
  - "Ian Schreiber"
  - "Dan Felder"
  - "Andrew Dowell"
  - "Giulia Palma"
  - "Edward L. Deci"
  - "Richard Koestner"
  - "Machinations"
  - "inkle"
  - "Game Accessibility Guidelines"
  - "Duolingo"
  - "Riot Games"
type: "reference"
status: "experimental"
---

# Gamification and game design

A compelling game gives people something worth doing, a way to understand their actions, and reasons to care about what happens. Its rules, presentation, challenges, rewards, and fiction work together to produce an experience. Gamification applies selected game elements to an activity whose purpose extends beyond play. In both cases, the design succeeds through what people experience and choose to do.

Use this reference to make and explain design decisions for interactive games, playful tools, learning experiences, and gamified applications. It covers the systems behind play as well as their expression through content and interfaces. Its defaults are starting hypotheses to test with the intended players. They do not establish that a design is fun, fair, effective, or suitable for every audience.

## Use this reference

For a new concept, begin with sections 1–5, build the smallest playable loop, then consult the systems it needs. For a gamified application, also read sections 2, 8, 15, and 17 before choosing engagement mechanics. For an existing game, use section 19 to identify a failure, then inspect the responsible system. Section 20 gives connected examples; section 21 defines a design handoff.

This reference owns play experience and game system decisions. Use the existing [interaction](../aesthetics/interaction.md), [motion](../aesthetics/motion.md), [sound](../aesthetics/sound.md), [haptics](../aesthetics/haptics.md), and [accessibility](../aesthetics/accessibility.md) references for their detailed presentation requirements. Engine architecture, production code, platform compliance, and specialist domain advice remain outside this guide. A game about learning, health, work, or money also needs standards for the underlying activity.

Numerical values and fictional games below are illustrative design proposals. Replace them with explicit project assumptions, then tune them from observed play. No duration, drop rate, progression curve, or retention threshold is a universal optimum.

## Contents

1. [Define the experience](#1-define-the-experience)
2. [Understand motivation](#2-understand-motivation)
3. [Connect mechanics, dynamics, and experience](#3-connect-mechanics-dynamics-and-experience)
4. [Build the loops](#4-build-the-loops)
5. [Design choices, rules, and information](#5-design-choices-rules-and-information)
6. [Shape challenge, learning, and failure](#6-shape-challenge-learning-and-failure)
7. [Teach through onboarding](#7-teach-through-onboarding)
8. [Design rewards and recognition](#8-design-rewards-and-recognition)
9. [Build progression and mastery](#9-build-progression-and-mastery)
10. [Model economies and resource flows](#10-model-economies-and-resource-flows)
11. [Use randomness deliberately](#11-use-randomness-deliberately)
12. [Create storylines and quests](#12-create-storylines-and-quests)
13. [Compose levels, encounters, and content](#13-compose-levels-encounters-and-content)
14. [Integrate components into one game](#14-integrate-components-into-one-game)
15. [Design social play](#15-design-social-play)
16. [Balance systems and the metagame](#16-balance-systems-and-the-metagame)
17. [Protect agency and access](#17-protect-agency-and-access)
18. [Prototype, playtest, and measure](#18-prototype-playtest-and-measure)
19. [Diagnose weak play](#19-diagnose-weak-play)
20. [Work through complete designs](#20-work-through-complete-designs)
21. [Specify a design for implementation](#21-specify-a-design-for-implementation)

## 1. Define the experience

### Choose what kind of experience you are making

| Form | Main promise | Design implication |
| --- | --- | --- |
| Entertainment game | Playing is valuable in itself | Judge decisions, expression, discovery, sensation, relationships, and emotional payoff during play. |
| Gamified application | Playful structure supports a useful activity | Keep the underlying task usable and measure its outcome separately from engagement. |
| Learning or serious game | Play develops knowledge, judgment, or capability | Make the target skill necessary during play and test transfer outside the game. |
| Sandbox or playful tool | People explore, construct, or express themselves | Support legible possibilities and self-directed goals; formal victory can be unnecessary. |
| Loyalty or promotional activity | A clear exchange offers a benefit | State the exchange plainly. A prize draw or discount alone supplies little evidence of enjoyable play. |

Combine forms when the relationship is explicit. A language game may provide entertainment and learning, but those goals can conflict. State which goal wins when an optimization helps one and harms the other.

### Write an experience brief

Define the player, context, available time, device or setting, intended feeling, central activity, and reason to return. Include skill, access, social preferences, and interruptions where they affect the design. Distinguish observed player needs from assumptions.

Write a concrete promise: “During a ten-minute expedition, players feel resourceful by combining familiar tools to solve unfamiliar obstacles.” Then name a few design pillars that constrain choices: “tools interact,” “danger is readable,” and “retreat preserves discoveries.” A pillar must help reject a plausible feature. “Fun,” “immersive,” and “engaging” provide too little direction on their own.

Define success in terms the experience can demonstrate. For the expedition, look for players adapting a tool after noticing a new obstacle, understanding a failed attempt, and wanting to try another route. For a budgeting app, success might be completing a useful plan and understanding a tradeoff. Extra taps do not establish either outcome.

### Choose the source of enjoyment

Possible sources include physical sensation, skillful execution, discovery, strategic thought, dramatic uncertainty, humor, care, creativity, social connection, collection, and calm repetition. Choose a coherent combination and explain how they support each other. A quiet arranging game may need freedom and pleasing feedback more than difficulty. A competitive duel may need tension, counterplay, and reliable execution.

Study comparable experiences at the level of behavior: what the player notices, predicts, attempts, and learns. Borrow a design principle and rework it for this context. Reproducing another game's currencies, characters, wording, or progression without its supporting conditions rarely reproduces its appeal.

## 2. Understand motivation

### Support voluntary participation

Use autonomy, competence, and relatedness as questions about the experience. Can players pursue a personally meaningful approach? Can they understand and improve what they do? Can they feel connected when connection matters? These needs are useful design lenses, not a guarantee of enjoyment or a requirement to add multiplayer.

Intrinsic motivation concerns enjoyment of the activity itself. Extrinsic motivation concerns a separable outcome, such as a prize, qualification, or approval. People can also value an activity because it serves a goal they endorse. A reward does not become intrinsic merely because it appears inside a game. Ask what the player values and how the design supports that value.

### Use the eight-drive lens to generate hypotheses

This practical taxonomy broadens the reasons a person might act. It is not an exhaustive psychological model, a brain map, or a score that proves a design works.

| Motivational lens | Possible expression | Question before adoption |
| --- | --- | --- |
| Meaning and purpose | Restore a place, contribute to a cause | Does the action produce a credible contribution? |
| Development and accomplishment | Master a move, complete a challenge | Does progress represent something the player understands? |
| Creativity and feedback | Combine tools, compose a solution | Can experimentation reveal useful differences? |
| Ownership and possession | Shape a collection or home | Can people care for it without being punished for absence? |
| Social connection and influence | Cooperate, mentor, compete | Can players choose the relationship and its visibility? |
| Scarcity and impatience | Limited resources within a round | Does the limit create a decision or merely delay access? |
| Curiosity and unpredictability | Explore a mystery, discover combinations | Is uncertainty interesting and fairly bounded? |
| Loss avoidance | Protect a fragile expedition | Are stakes informed, proportionate, and confined to voluntary play? |

Prioritize the motives that fit the brief. Adding every drive creates conflicting demands. A calm app can use creativity and progress without scarcity. A suspense game can use uncertainty and potential loss because those are part of its agreed experience.

### Avoid fixed player stereotypes

Treat achievement, exploration, expression, care, competition, and social play as preferences that can change by session and context. Let players reveal preferences through choices and feedback. Do not assign an irreversible personality class from a short quiz or demographic assumption.

Offer compatible routes where the content budget supports them. An optional challenge can serve mastery while a construction mode serves expression. Avoid advertising several play styles when only one receives viable progression.

### Notice when incentives change the activity

Rewards can help explain progress, invite an unfamiliar activity, or acknowledge skill. Expected, controlling rewards can also shift attention toward compliance and away from an already interesting task. Their effects depend on the reward, task, audience, and surrounding feedback. Neither “all rewards work” nor “all rewards destroy motivation” is a usable rule.

When rewards become the only reason to act, examine the activity before increasing payouts. Ask whether players would still value the result without the badge, and whether they stop immediately when the incentive disappears. In a product, reducing unnecessary effort can serve users better than gamifying that effort.

## 3. Connect mechanics, dynamics, and experience

A **mechanic** is an operative rule, action, or state transition. A **dynamic** is a pattern that emerges as people use those rules over time. **Experience** concerns what that play feels and means to the player. The mechanics–dynamics–aesthetics lens uses “aesthetics” for felt responses, including challenge or fellowship, rather than visual style alone.

Design in both directions. Start with an intended feeling, propose behavior that could produce it, then define rules that encourage that behavior. During playtests, observe what the rules actually produce and revise the chain.

For example, “trust under pressure” might require teammates to exchange incomplete information. Separate views and a limited communication channel can support that dynamic. If one player can see everything and issue all instructions, the resulting dynamic may instead be obedience. Increasing cooperative reward points will not repair the information structure.

For each major mechanic, record the intended behavior, likely alternative behavior, desired experience, and observation that would distinguish them. Treat each connection as a hypothesis. A designer can implement a rule directly; the resulting emotion requires evidence from play.

## 4. Build the loops

A core loop is a recurring sequence of perception, intention, action, consequence, and feedback. Describe it with player verbs and state changes. “Engage, earn, retain” conceals the play.

> Inspect the wind → choose a sail angle → launch across a gap → land or recover → read the changed position → choose the next crossing.

The consequence creates the next situation. A reward screen that returns to the same unchanged task can create repetition without development.

### Connect timescales

| Timescale | Design responsibility | Example |
| --- | --- | --- |
| Moment | Make actions understandable and satisfying | Aim, release, see the trajectory, land. |
| Encounter or activity | Create a complete problem and response | Cross an island using a limited set of tools. |
| Session | Establish purpose, development, and closure | Choose a route, complete an expedition, bank discoveries. |
| Across sessions | Offer new possibilities or sustained meaning | Unlock a new tool family and revisit an older route differently. |

Timescales depend on the game. A turn-based narrative may have no rapid action loop. An arcade game may work with little persistent progression. Do not add a metagame merely because other games have one. Here, a **metagame** means the broader strategies, preparation, knowledge, and social practices surrounding individual rounds or encounters.

### Trace feedback loops

A reinforcing loop amplifies a change: success grants resources, resources improve capability, and capability makes further success easier. A balancing loop opposes a change: a growing lead creates an additional cost or an opportunity for opponents to respond. These are sometimes called positive and negative feedback. Those labels describe direction, not whether the experience is good or bad.

Draw the causal cycle and mark each relationship. A reward after an action is not automatically a reinforcing system loop; its effect must feed back into a relevant state or behavior. Identify where the cycle starts, its delay, what limits it, and how a player can intervene.

Reinforcing loops can make growth exhilarating or let an early lead decide the whole match. Balancing loops can preserve tension or make good play feel pointless. Choose their strength according to the promise. A comeback should create an achievable opportunity to play well while preserving the significance of an earned lead.

For example, defeating an opponent can grant power that helps win the next encounter. A capped gain limits compounding; a visible bounty can reward an opponent for taking a difficult counterplay opportunity. Test whether the leader can respond and whether a disadvantaged player can realistically claim the opportunity. Avoid granting automatic equalization solely because someone is behind.

### Make feedback carry information

Feedback should communicate what was accepted, what changed, and what the player can do next. Separate input acknowledgement, rule resolution, and reward presentation. When a turn has several effects, show their order or provide a reviewable event history.

Tune responsiveness before adding spectacle. Specify control latency goals, targeting rules, movement acceleration, collision tolerance, anticipation, impact, and recovery where they matter. Input buffering or a small jump grace window can make intentions easier to express; they also alter execution difficulty. Test them against the intended skill.

Use animation, sound, and haptics to distinguish events and express their weight. Keep essential information available without any one channel. Celebrations should scale with significance and remain skippable when they recur. A reward animation must not hide an unresolved threat or block repeated actions unnecessarily.

### Include stopping and returning

Give sessions a recognizable completion point, preserve progress, and offer a concise return summary. State what survives quitting, failing, disconnecting, or closing a device. In an asynchronous product, permit the useful activity without first clearing several reward claims.

A return invitation should expose a worthwhile possibility: a new route, a question left open, or a self-chosen goal. Do not rely on making departure costly.

## 5. Design choices, rules, and information

### Create decisions that change what follows

A meaningful choice has relevant alternatives, understandable stakes, and consequences that matter in this context. Meaning may come from strategy, expression, relationships, or interpretation. It does not require every option to change a global ending.

Useful tensions include speed versus safety, specialization versus flexibility, immediate gain versus future options, certainty versus potential, and personal gain versus a shared objective. Show enough information for players to form a reasoned intention. Concealing every consequence turns a choice into guessing; revealing everything can remove the intended deduction or suspense.

For a tool choice, specify what each option enables, costs, risks, and leaves unresolved. If one option is at least as good in every relevant situation and better in some, it dominates the other. Remove the redundant option or give it a genuine contextual role. Aesthetic customization can remain intentionally equivalent because expression supplies its value.

### Select mechanics by the dynamic they can produce

Use this repertoire to generate candidates, then select only what serves the promise. A mechanic earns its complexity through the decisions, expression, or sensation it enables.

| Mechanic family | Dynamics it can support | Design choice and common failure |
| --- | --- | --- |
| Movement, aiming, and timing | Embodied skill, rhythm, pursuit | Set readable space and response windows; extra precision can become an access barrier. |
| Resource allocation and action budgets | Prioritization, sacrifice, planning | Make opportunity costs visible; excessive bookkeeping can bury the decision. |
| Drafting and loadouts | Adaptation, specialization, anticipation | Give options contextual roles and preview relevant constraints; avoid irreversible novice traps. |
| Deck or engine building | Synergy, sequencing, growth | Make combinations interact without letting one loop erase all opposition. |
| Spatial arrangement and construction | Expression, optimization, discovery | Support iteration and understandable constraints; cosmetic variation alone adds little systemic depth. |
| Deduction and information gathering | Hypothesis testing, uncertainty management | Supply fair evidence and ways to revise a belief; hidden arbitrary rules cause guessing. |
| Exploration and collection | Curiosity, orientation, ownership | Make discoveries differ in meaning or use; empty checklists create travel without discovery. |
| Negotiation, trade, and bluffing | Trust, inference, coordination | Define information and enforcement; account for collusion, exclusion, and communication needs. |
| Push-your-luck and extraction | Escalating tension, commitment | Expose stakes and exit opportunities; unavoidable late loss weakens agency. |
| Automation and idle growth | Planning, anticipation, system improvement | Let players change the system meaningfully; frequent mandatory claims can become maintenance. |
| Conversation and relationship choices | Interpretation, identity, emotional commitment | Honor the expressed intent and remember relevant choices; false promises weaken agency. |

For an idle system, define offline accumulation, caps, time authority, claim behavior, and whether waiting itself is the intended experience. For a deck system, define draw, discard, reshuffle, acquisition, removal, and encounter length together. These details determine whether an apparent synergy can actually be used.

### Match information to the intended skill

Use perfect information for planning when players should compare visible consequences. Use hidden information for inference, bluffing, or discovery when players have ways to manage uncertainty. Separate intentionally hidden information from unclear presentation.

Define the rule boundary. A readable enemy wind-up teaches timing; an unexplained hitbox teaches distrust. A mystery can conceal who acted while still making interaction rules dependable. Signal irreversible choices before commitment unless a clearly established genre convention makes surprise part of the promise.

### Specify complete rule behavior

A mechanic specification needs:

- Preconditions, available actions, costs, targets, and cancellation behavior.
- Resolution order, timing, priority, stacking, and rounding.
- State changes, caps, win or completion conditions, and failure conditions.
- Feedback, exceptions, and the next legal actions.

For “spend one charge to freeze water,” decide whether a charge is consumed on an invalid target, how long the ice remains, whether creatures can stand on it, and what happens when it melts. These choices determine strategies and fairness.

Keep rules consistent where possible. Add an exception when it produces a worthwhile experience and can be taught. Each exception consumes learning and testing effort.

## 6. Shape challenge, learning, and failure

### Choose what players are practicing

Challenge can involve execution, perception, planning, inference, memory, coordination, creativity, or emotional judgment. Separate the intended challenge from accidental barriers such as tiny targets, unreadable text, awkward navigation, or unclear instructions.

Describe difficulty through adjustable dimensions: information load, time pressure, precision, resource scarcity, opponent sophistication, number of interacting rules, and cost of failure. Change the dimension that matches the desired experience. More enemy health usually changes duration before it changes the quality of a decision.

A useful challenge allows a player to form a plan, receive interpretable feedback, and attempt an improvement. Very easy play can support rest, expression, or confidence. Very hard optional challenges can support mastery. Matching challenge to skill is a lens for pacing, not a requirement to hold every player in a constant “flow” state.

### Build a learning sequence

Introduce a concept in a clear setting, let the player use it, vary the situation, then combine it with an established concept. Later, ask the player to recognize when it applies without a prompt. Leave recovery or consolidation between demanding additions.

Example: teach a shield against one slow projectile; require a shield plus repositioning; add an enemy that rewards a different response; finally combine both enemies with enough room to read them. Avoid simultaneously introducing unfamiliar controls, a new enemy, and an unforgiving timer unless managing that uncertainty is already a learned skill.

### Make failure useful

Choose failure costs deliberately. Options include immediate retry, partial progress, changed circumstances, lost resources, a longer recovery, or a full run reset. Match the cost to the session promise and the player's ability to understand and influence the outcome.

A failed attempt should answer at least one useful question: what happened, why, or what could change next time. Preserve a clear route to another attempt. Avoid requiring a long solved sequence before retrying the lesson that actually caused the failure.

Permadeath and severe stakes can fit an explicitly chosen mode. Establish their scope before commitment and distinguish them from loss caused by a crash or unclear rule. A gamified learning app should not erase demonstrated knowledge because a person missed a day.

### Provide appropriate assistance

Offer independent controls for timing, input precision, hints, enemy strength, and reading support when feasible. A single “easy” switch can change aspects players did not need changed. Use layered hints: restate the objective, point to a relevant relationship, suggest an action, then offer a solution or skip.

If difficulty adapts, define its signals, adjustment limits, and effect on scores or matchmaking. Avoid silently negating successful play by strengthening every opponent immediately. For ranked competition, use explicit shared rules and separate assistance policies where assistance changes competitive outcomes.

## 7. Teach through onboarding

Default to a short playable introduction that demonstrates the central promise. Teach an action near the moment it becomes useful, show its result, then let the player repeat it without guidance. Delay systems that do not support the first meaningful activity.

A practical opening sequence is: establish a purpose, invite one action, reveal its consequence, introduce a small choice, then close a complete loop. Use prompts or constrained practice where direct play would otherwise be confusing or unsafe. Do not mistake uninterrupted interaction for successful learning.

Keep account creation, invitations, purchases, and notification requests out of the first loop unless they are essential to it. Request them when their benefit is clear. Provide a fast route for experienced players and a way to replay help.

Early wins should reflect something the player did and teach a relevant relationship. If an introductory opponent is forgiving, let it remain a credible practice setting. An unavoidable victory followed by a sudden difficulty wall teaches poor expectations.

Verify onboarding with a new player who receives no explanation from the designer. Observe their first independent action, interpretation of feedback, and ability to continue after prompts disappear. Tutorial completion alone can mean that the player followed arrows.

## 8. Design rewards and recognition

### Choose the function before the reward

| Function | Suitable reward | Main risk |
| --- | --- | --- |
| Explain improvement | Specific feedback, a skill demonstration | A score can imply mastery it does not measure. |
| Enable a new decision | A tool, route, recipe, or role | A new option can trivialize earlier systems. |
| Acknowledge an accomplishment | A visible milestone or earned title | Recognition can become noisy or socially coercive. |
| Support expression | A cosmetic, room element, or creative material | Desirable expression can become needlessly scarce. |
| Resolve curiosity or story | New information, a scene, a changed place | A reward may interrupt rather than enrich play. |
| Support a useful activity | Clear progress toward the user's chosen goal | The proxy can reward quantity at the expense of quality. |

Use the smallest reward system that serves the experience. A satisfying result can be its own payoff. A puzzle may need the revealed solution and a new problem, with no currency at all.

### Define a reward contract

For each reward, state the qualifying action, quality requirement, amount or content, frequency, claim behavior, visibility, persistence, duplicate handling, and exceptional cases. State whether it buys power, access, expression, or recognition. Explain why this action deserves that reward.

Make routine rewards predictable enough for planning. Use occasional surprises for variety when their absence does not block essential progress. Increase the relevance or expressive possibilities of rewards before increasing their size. Larger numbers alone can make older rewards feel worthless.

### Choose a reward schedule that serves its function

A fixed-ratio schedule grants a reward after a known number of qualifying actions. It supports planning but can turn play into counting. An interval condition depends on elapsed time: state whether time alone grants the reward or whether a later action claims it. It can suit a simulation but can also create obligations to check a clock.

Variable schedules vary qualifying counts or time. They can provide surprise, but obscure expected effort and create long unlucky sequences. Use them only when uncertainty serves the agreed experience. Define their distribution, limits, and alternatives in section 11. Do not select a variable schedule because it is assumed to be more addictive or universally motivating.

Separate functional feedback from earned rewards. Every accepted action needs an understandable result; not every action needs a prize. For a mastery milestone, use a known performance criterion. For optional decorative discoveries, bounded surprise can fit. If a scheduled reward encourages action at an unhealthy or inconvenient time, change the schedule rather than increasing reminder pressure.

### Separate points with different meanings

**Score** evaluates a run under known rules. **Experience points** track an accumulation toward progression. **Currency** is spent. **Rank** compares competitive performance. **Mastery** claims capability. Keep these meanings distinct even when the interface uses similar visual treatment.

Do not let repeated trivial tasks establish a mastery claim. For example, practice can earn participation progress, while a new application of the skill qualifies a mastery milestone. Make this distinction visible rather than hiding a second scoring system.

### Give badges an understandable claim

An achievement should name what was accomplished, how it was earned, and whether it is repeatable. Recognize varied worthwhile behavior without turning every action into a notification. Optional unusual achievements can inspire exploration, but avoid forcing players to sabotage teammates or grind uninteresting repetition.

Collections need a reason to inspect, arrange, use, or understand their contents. Define duplicates, completion visibility, storage, and whether completion is realistically attainable. A collection advertised as completable should have a bounded acquisition path.

### Design cadence and streaks around the activity

Use recurring goals when regular practice benefits the user or fits voluntary play. Let the person choose an appropriate cadence where possible. A weekly target can suit an activity better than consecutive days.

State the qualifying action, day boundary, travel behavior, offline credit, correction policy, and pause or recovery rules. Preserve lifetime progress when a current sequence ends. Welcome a returning person with a useful next action. Do not shame them or threaten unrelated possessions.

Separate showing up from the quality goal. A low threshold may support resumption while a separate goal encourages depth. Test both outcomes: easier streak maintenance can increase participation while reducing completion of a harder daily target.

## 9. Build progression and mastery

### Decide what grows

Progression can grow player knowledge, execution skill, strategic understanding, available options, character power, narrative understanding, relationships, or expressive ownership. Identify which kind each system serves. Numerical advancement can disguise a lack of new play if it changes neither decisions nor understanding.

| Structure | Use when | Watch for |
| --- | --- | --- |
| Linear sequence | Concepts depend strongly on prior learning | Players cannot bypass repetition they have already mastered. |
| Branching paths | Players can pursue coherent specialties | A branch becomes a trap with no recovery. |
| Open exploration | Discovery and self-direction carry the experience | The next plausible goal is hard to find. |
| Run-based reset | Recombining constraints supports replay | Persistent bonuses make early runs deliberately unpleasant. |
| Broad collection | Expression and experimentation matter | Completion requires excessive repetition or uncontrolled chance. |

Default to new capabilities and combinations before prolonged statistical inflation. **Vertical progression** increases power; **horizontal progression** expands approaches. Use vertical growth when becoming stronger is part of the promise, and check its effect on old content and shared competition. Use horizontal growth when alternative tools preserve interesting choices.

### Set the shape of the curve

Specify incremental cost, cumulative cost, reward rate, and expected time separately. A rising cost does not imply slower progression if earnings rise faster.

Illustrative curve: the cost to advance from level `n` to `n + 1` is `100 + 50(n − 1)` XP. The first four advances cost 100, 150, 200, and 250 XP, for 700 XP in total. At a constant 25 XP per completed challenge, these advances require 4, 6, 8, and 10 challenges. Time depends on challenge duration and failed attempts.

A linear incremental cost already creates a quadratic cumulative requirement. An exponential cost grows faster still. Use an exponential curve only with a reason, an explicit earnings model, and a plan for later pacing. Avoid choosing a familiar formula before deciding the intended experience.

### Build gates that serve a purpose

Gate content to establish prerequisites, create anticipation, preserve coherence, or support a chosen challenge. Tell players what opens the gate and why. Replace arbitrary repetition with evidence of readiness when readiness is the real requirement.

Skill trees need distinct roles, understandable dependencies, viable early choices, and a way to recover from an uninformed allocation. A tree with one mandatory path and many weak alternatives adds administration without meaningful specialization. Preview consequences and default to affordable experimentation unless irreversible commitment is an explicit part of the game.

### Plan the end and the return

Define a satisfying ending or completion state before building an endless progression. Optional mastery, creative play, alternate routes, and new combinations can continue after completion. Let completion remain valid.

For returning players, summarize changed systems, suggest a manageable goal, and provide appropriate catch-up without erasing others' accomplishments. A seasonal reset should specify what resets and what remains before players invest. Avoid resets whose main effect is making the same solved work compulsory again.

## 10. Model economies and resource flows

A game economy describes how resources are created, held, transformed, exchanged, and removed. Resources can include money, crafting materials, health, information, available actions, or time. Model each resource that affects important decisions, even if it is never called a currency.

### Map the flows

Record each source, storage pool, conversion, transfer, and sink. A sink removes a resource; a transfer changes its owner. Trading currency between players does not remove that currency from the economy. Distinguish a stock, measured at a moment, from a rate, measured per unit of time or activity.

For each resource, define its purpose, earn and spend conditions, caps, ownership, tradability, expiry, failure losses, and relation to paid purchases. Add a second currency only when it serves a distinct purpose that players can understand. Multiple currencies can conceal prices and make basic decisions unnecessarily difficult.

For a nonnegative resource without debt:

```text
next balance = current balance + created + received − spent − removed
```

This accounting identity describes balances, not whether the economy is enjoyable. Enforce the nonnegative balance and any cap through explicit transaction rules. Specify transaction order and count overflow as removal when reconciling totals. Validate affordability before accepting a spend; silently clamping a negative result would conceal an invalid purchase. A crafting recipe must consume its inputs and grant its output as one resolved action.

### Reconcile a small example

Suppose a completed expedition grants 30 coins and a tool costs 120. With no starting coins, spending, or failure, four expeditions fund the tool. If each attempt costs 5 coins and succeeds with probability 0.75, expected net gain per attempt is `0.75 × 30 − 5 = 17.5` coins, provided failures grant nothing. Dividing price by this rate suggests about 6.86 attempts as a rough planning ratio, not the exact expected first-purchase time. Starting balances, overshoot, and inability to pay an entry cost change the result.

That example also exposes a deadlock: a zero-balance newcomer cannot pay the entry cost. Provide a free entry, a sufficient starting reserve, or remove the fee. Arithmetic that works on average can still leave individual players unable to continue.

### Keep choices viable over time

Estimate time to the next worthwhile purchase for new, typical, highly active, unlucky, and returning players. Model sources and sinks over the period players actually experience. A growing balance is acceptable when accumulation is part of the promise; it becomes a problem when prices, trade, or rewards lose their intended meaning.

Watch for resource generators that buy more generators, trade cycles with guaranteed profit, free conversion loops, hoarding, scarcity spikes, and compounding bonuses. Trace the entire cycle, including time, inventory, and transaction fees. Check additive and multiplicative stacking separately.

Default to a closed, nontradable economy for an early prototype unless trading is central. Player markets add price discovery, speculation, fraud, coordination, and operational work. They need a reason beyond making the economy appear sophisticated.

### Design for dependable persistence

Define how the game handles duplicate submissions, interrupted claims, offline progress, clock changes, concurrent sessions, and restored saves. A repeated reward request must not grant an unintended second payout. State which system decides competitive or purchased balances.

Changing a price or removing an exploit can affect prior investment. Plan migrations and compensation around a clearly stated policy. Avoid silently devaluing earned possessions to create demand for a new purchase.

## 11. Use randomness deliberately

Randomness can create variety, surprise, adaptation, and uncertain outcomes. Identify its job before choosing a distribution.

**Input randomness** reveals a situation before the player decides, such as a drawn hand. **Output randomness** resolves an action after commitment, such as an attack roll. The former often supports adaptation; the latter can support suspense but needs understandable stakes and appropriate variance. Neither is universally better.

Distinguish random generation from hidden information and another player's unknown decision. They create different reasoning problems even when all feel uncertain.

### Specify the distribution and its consequences

Define outcomes, probabilities, independence or dependence, sampling with or without replacement, duplicate behavior, and whether the system remembers previous outcomes. “Random” is insufficient for implementation or balance.

For a defined reward distribution, expected value is `Σ(probability × value)`. A reward worth 10 with probability 0.8 and 50 with probability 0.2 has expected value 18. This says little about how a player values either item or experiences a dry spell.

With a fixed independent 10% success chance, the chance of no success in 20 attempts is `0.9^20`, about 12.2%. “One in ten” does not guarantee success within ten attempts. Show the tail as well as the average when it affects access or fairness.

Use a shuffled bag, duplicate protection, a guaranteed purchase path, or a disclosed pity rule when long unlucky sequences would undermine the promise. State exactly when a guarantee applies and when its counter resets. Recalculate the resulting distribution; it is no longer a sequence of independent rolls.

### Preserve actionable agency

Let players manage risk through preparation, positioning, alternatives, or informed commitment. A high-variance result can be enjoyable when failure creates a new interesting situation. It becomes harder to justify when it erases lengthy effort with no meaningful response.

Test generation for impossible states, missing required resources, repeated layouts, inaccessible exits, and unwanted difficulty spikes. Use reproducible seeds for diagnosis, while checking varied seeds for breadth. A valid generated level can still feel repetitive or lack a coherent arc.

Keep chance rewards separate from essential non-game services. Default to direct, clearly priced purchases over paid random acquisition. A game that intentionally includes gambling-like mechanics needs additional audience, platform, and jurisdiction review; this reference does not establish those requirements.

## 12. Create storylines and quests

### Make the player's actions express the story

Define the role, desire, obstacle, stakes, setting rules, and theme. Then identify the verbs through which the player experiences them. A story about care needs meaningful opportunities to notice and care. A restoration story undermines itself if its most efficient loop is destroying a place repeatedly for resources.

Choose a narrative structure that fits the activity. A linear story supports deliberate pacing. A branching story supports consequential commitments. A network of locations or episodes supports exploration. An emergent story arises from rules interacting with player decisions. Most games mix these; specify which events are authored and which the system produces.

### Build an arc with playable change

A useful arc establishes a situation, introduces a disruption, develops attempts and consequences, tests a commitment, then resolves or transforms the situation. Decide what the player does at each turning point. A long exposition scene cannot carry the whole burden of explaining why repeated actions matter.

Reveal the world through constraints, objects, behavior, environmental change, and optional detail as well as dialogue. Give the player enough context to act before asking them to absorb extensive lore. Keep a journal or recap for people returning after a break.

Characters need desires, limits, and a changing relationship to the player. A companion can notice how a problem was solved or react to a decision. Repeating praise after every trivial action weakens both the character and the feedback.

### Design choices and consequences

Choice labels should communicate intent and relevant known stakes. If a button says “Ask for help,” its default consequence should not be an unannounced threat. Surprise can reveal an unexpected response without misrepresenting the player's action.

A branch can later rejoin while preserving meaning through remembered decisions, changed relationships, resources, or interpretation. Track a small set of explicit state variables rather than writing every possible combination as a separate scene. Distinguish cosmetic acknowledgement from a mechanical consequence and do not promise one as the other.

Define state entry conditions, available choices, transitions, effects, and exit conditions. Check mutually exclusive states, unreachable scenes, contradictory dialogue, lost required items, and endings that ignore a central decision. Allow intentional ambiguity in meaning while keeping mechanical state reliable.

### Give quests a design function

A quest should teach, test, reveal, connect, express, or transform something. Define its starting context, player intention, actions, obstacles, meaningful variation, outcome, and world response. Specify prerequisites, progress tracking, fail or abandon behavior, and recovery.

Instead of “collect ten mushrooms,” create a decision: a medicine maker needs a scarce plant that also shelters a creature. Players can gather sparingly, find an alternative, or change the habitat. The quest earns its extra complexity only if these actions are supported, legible, and consequential. A straightforward gathering task can still fit a calm game when gathering itself is satisfying.

Vary verbs and situations rather than merely changing required counts. Let some quests conclude cleanly. Endless errands without changed circumstances make the world feel unresponsive.

### Control narrative cost

Each permanent branch multiplies writing, localization, presentation, and verification work. Use conditional details, reusable encounters, and deliberate convergence where they preserve the intended agency. Budget endings and failure paths before promising broad freedom.

Generated text needs a state contract, content boundaries, consistency checks, and authored fallbacks. Do not let unconstrained generation decide canonical rewards, required clues, or irreversible progression without validated rules.

## 13. Compose levels, encounters, and content

### Make space and sequence carry decisions

A level can be a physical space, puzzle board, dialogue encounter, lesson, or sequence of tasks. Give it a purpose within the wider experience. Identify its opening situation, new idea or combination, meaningful pressure, possible approaches, and exit or resolution.

In spatial play, use landmarks, sightlines, routes, cover, distance, chokepoints, and safe areas to make opportunities readable. Optional paths should offer a reason to diverge and a way to understand return. Check navigation and camera behavior alongside the geometry. A path is not a meaningful option if players cannot perceive it.

In a puzzle, list the knowledge required, evidence available, permitted operations, intended insight, and recovery from an incorrect attempt. Verify that success requires the intended understanding rather than brute-force guessing or a hidden convention. If only one solution is accepted, avoid presenting equally plausible alternatives as valid.

### Create a rhythm

Alternate introduction, exploration, pressure, release, and payoff according to the promise. Constant escalation can exhaust; constant reward can flatten significance. Place rest where players can absorb a change, appreciate a result, or choose the next commitment.

For a combat encounter, specify enemy roles, their interactions, terrain, resource conditions, and information cues. A durable blocker, a vulnerable ranged threat, and a route choice can produce more interesting priorities than three enemies with different health totals. Give opponents readable commitments and opportunities for response. A challenging AI need not be omniscient.

### Build variety with a content matrix

Cross a few meaningful dimensions: objective, environment, tool, opponent, constraint, and narrative context. Select combinations that create different decisions. Do not generate every combination automatically. Some combinations duplicate each other; others produce impossible or tedious play.

Estimate content consumption against production capacity. If a session consumes five unique puzzles, a daily release cadence creates a different burden from a reusable construction system. Replay should vary decisions, interpretations, or expression rather than merely reshuffle decorative elements.

## 14. Integrate components into one game

Treat prebuilt mechanics, modules, expansions, and modifications as parts of a shared experience. A component's quality in isolation does not establish its fit. Begin with the game's pillars and a dependency map, then decide what each component contributes.

For each component, identify its entry point, unique role, outputs, costs, prerequisites, learning burden, and interaction with the rest of the system. Keep it when it creates a worthwhile possibility, supports a central verb, or supplies a necessary function. Remove, merge, or revise it when it duplicates a role without adding a meaningful choice.

### Inspect interactions before expanding the catalog

Trace shared resources and conversions across component boundaries. Check whether a new source bypasses an existing progression gate, a new recipe invalidates an exploration route, or a new movement ability skips the teaching sequence. These effects often matter more than the component's individual statistics.

Example: exploration grants crystals used to unlock a bridge. A new farming module also produces crystals with little risk. Farming can now replace the intended expedition. Decide whether that alternative fits the promise. If it does, integrate and teach both routes. If it does not, change the output, requirement, or gate rather than merely making farming slower until it feels tedious.

Prefer consistent interactions and a few reusable resources over many isolated exceptions. Preserve distinct identities when they create meaningful strategies. Standardization that makes every tool function alike can remove the reason to choose.

### Change one coherent system at a time

State the behavior a change should produce and the interactions it might disturb. Prototype a connected slice, including earning, spending, challenge, feedback, and recovery. Verify progression reachability and resource loops before adding more content.

Maintain a list of intentionally allowed shortcuts and emergent strategies. An unexpected solution can express creativity. Close it when it destroys the intended experience, violates a declared rule, or makes other play irrelevant; preserve it when it creates worthwhile agency within the promise.

## 15. Design social play

Choose the relationship first: parallel presence, cooperation, mentorship, trade, friendly competition, or ranked opposition. Each needs different information, incentives, and operational support. Social features require enough active participants; define a useful experience for a small population or provide an appropriate solo alternative.

### Cooperation

Give players interdependent contributions while preserving individual agency. Distribute information, timing, resources, or capabilities so that one expert cannot efficiently make every decision for everyone. Avoid permanent roles that leave a participant waiting with little influence.

Shared rewards need transparent eligibility and contribution rules. Credit support, coordination, and enabling actions where they matter. A shared goal can tolerate varied participation without displaying a public blame list. Decide what happens when someone leaves, disconnects, joins late, or contributes nothing.

### Competition

Use competition when comparison serves the experience and players can make an informed choice to participate. Define fair starting conditions, skill matching, ties, disconnects, forfeits, and cheating responses. Different modes may need separate rankings when their rules or assistance differ.

A leaderboard based on total accumulated activity primarily measures opportunity and time. Use personal bests, friends, comparable cohorts, or time-bounded events when global lifetime ranking would discourage most participants. State the scoring window and tie rules. Do not compare unlike activities as though their raw point totals meant the same thing.

Interpret rank as competitive performance under a system, not a measure of a person's worth. Provide private progress for players who do not want public comparison.

### Social safety and visibility

Default to consent for invitations, public achievements, and personal activity sharing. Offer understandable controls for contact, visibility, mute, block, and reporting where relevant. Plan moderation capacity before launching open communication or user-generated content.

Consider collusion, griefing, harassment, alternate accounts, trading abuse, and forced cooperation in the design. An incentive that makes obstructing a teammate profitable is a system problem as well as a moderation problem. Avoid obligating friends to respond repeatedly so that one person can retain progress.

## 16. Balance systems and the metagame

Balance means that the system supports its intended experience across relevant situations and players. It can involve viable strategies, readable challenge, fair competition, satisfying progression, and proportionate effort. Numerical equality alone does not establish it.

### Define the balance target

State what should remain viable, what advantages are intentional, which skill levels matter, and what forms of frustration would break the promise. A single-player power fantasy, a gentle puzzle, and a ranked duel need different targets. Temporary overpowered combinations can serve a run-based game while damaging persistent competition.

Choose a baseline unit, action, or encounter. Estimate the relative value of alternatives under explicit conditions. Use damage, time, range, action cost, flexibility, reliability, information, and opportunity cost where relevant. A cost curve gives a starting comparison, not a universal formula.

### Check thresholds and context

Suppose attacks deal 9 damage and targets have 20 health. Three hits are required. Increasing damage to 10 reduces this to two hits. Increasing it from 10 to 11 leaves the hit count unchanged against that target. A small numerical adjustment can therefore have a large or negligible effect depending on thresholds.

Compare actual engagements: range, target access, overkill, cooldowns, movement, interruption, and support effects can reverse a simple damage-per-second ranking. Check early and late progression, novice and expert execution, common and unusual environments, and combinations with other components.

### Find dominant and degenerative strategies

A dominant strategy is best regardless of the relevant opposition or situation. A degenerative strategy undermines the intended play, such as repetitive stalling that is safer and more profitable than engaging. Not every popular strategy is dominant, and not every unpopular strategy is weak.

Test common strategies, deliberate counterstrategies, extreme builds, resource denial, infinite loops, and doing nothing. Examine whether a counter is discoverable, affordable, timely, and usable without surrendering the rest of the game. A theoretical counter available only after the outcome is decided provides little practical counterplay.

A cycle of strengths and weaknesses can support adaptation, but it does not automatically make a healthy game. If matchups decide results before play starts, add flexible responses, draft information, in-match adaptation, or a different matchmaking structure.

### Interpret data in context

Read usage, win rate, matchup spread, first-move advantage, completion, frustration, and player explanation together. Segment by skill, progression, map, mode, party composition, and rules version where these affect interpretation.

An aggregate 50% win rate can conceal polarized matchups. A 70% result from a small expert group can reflect selection. Mirror matches push aggregate results toward 50% regardless of how oppressive the option is. Do not infer balance from a single headline number.

Use uncertainty intervals and adequate observations for the question. Repeated matches by the same players are not fully independent. A build's performance can change as players learn counters, so distinguish initial confusion from a persistent structural advantage. Observe whether playing with and against the strategy remains enjoyable.

### Run a controlled tuning cycle

1. Describe the problematic behavior and intended replacement.
2. Identify the mechanism producing it and evidence that could disagree.
3. Change the smallest coherent set of parameters or rules.
4. Predict effects on related strategies, progression, and player investment.
5. Test ordinary and adversarial play under the same rules version.
6. Review experience and data, then retain, revise, or revert the change.

Keep tuning values separate from the explanation of their purpose. Record the hypothesis, changed values, test context, and result. Avoid changing several unrelated systems at once and then attributing improvement to one of them.

Choose buffs, nerfs, redesigns, or clearer communication according to the cause. Buffing everything can inflate power and trivialize content. Nerfing a favorite option without preserving its role can remove an enjoyable identity. Sometimes the problem is unclear counterplay or excessive control rather than damage.

### Maintain a healthy metagame

A healthy metagame offers room to discover, adapt, and express preferences without requiring constant rework of earned progress. Additions should create relationships with existing options. Check whether new content replaces old content, makes it newly useful, or demands an unsustainable escalation.

For a live game, define patch cadence, evidence windows, urgent exploit handling, player communication, and rollback capability. Explain the player-facing reason for material changes. Do not rotate balance simply to force purchases or destroy a settled strategy whenever players master it.

## 17. Protect agency and access

### Make engagement compatible with stopping

People should understand why they are acting, what they may gain or lose, and how to leave. Within voluntary play, scarcity, danger, suspense, and difficult tradeoffs can be expressive tools. Outside that agreed boundary, they can become pressure.

Default to meaningful session endings, saved progress, optional reminders, and return paths that preserve dignity. Do not fabricate urgency, conceal costs, punish absence with unrelated loss, or create a problem whose intended solution is paying to remove it. Limited events need truthful deadlines and clear expectations about future availability.

For children or other vulnerable audiences, choose a conservative design for spending, chance, public comparison, contact, and notifications. Obtain the applicable specialist review before deploying regulated or age-sensitive features. Do not use engagement metrics as evidence that the experience is healthy.

### Make monetization compatible with the promise

Specify the business model before it silently shapes difficulty. Clear direct purchases, expansions, or subscriptions can support the experience when their scope is understandable. Cosmetics can still create social pressure; assess presentation and audience rather than assuming they are harmless.

Show meaningful real cost, what is received, restrictions, and purchase confirmation. Avoid intentionally confusing currency conversions. Do not sell a competitive advantage while presenting the contest as an equal test of skill. Ads and purchase prompts should respect activity boundaries and avoid interrupting a consequential decision.

If a paid item changes a core system, include owners and nonowners in the balance model. A design should remain a coherent experience for the people the product promises to serve at each supported purchase level.

### Design access into the rules

Identify motor, sensory, cognitive, language, and social access needs before locking the core mechanic. Essential state should have redundant signals; controls should be configurable where practical; important text and objectives should remain reviewable. Let people control reading pace, repeated inputs, background movement, and audio channels when those are not the intended challenge.

Separate access support from penalties and stigma. A larger text setting should not reduce rewards. When assistance changes a ranked test of skill, define an appropriate mode or comparison policy while keeping ordinary access settings available.

Provide save, pause, or safe interruption where the game permits it. For synchronous competition where pausing would harm other players, communicate session demands, provide reconnect rules, and offer a shorter or asynchronous alternative where feasible.

Test with relevant access needs and actual devices. A settings checklist cannot establish usable play. Follow the detailed shared accessibility reference for interface criteria and verify the game-specific barriers through play.

## 18. Prototype, playtest, and measure

### Match the prototype to the uncertainty

| Uncertainty | Useful prototype | What it cannot establish alone |
| --- | --- | --- |
| Are the decisions interesting? | Paper rules, cards, a simple simulation | Real control feel or final pacing. |
| Does the action feel good? | A runnable control and feedback slice | Long-term progression or content variety. |
| Does the economy remain viable? | Spreadsheet or resource-flow model | Whether earning and spending are enjoyable. |
| Do story choices feel meaningful? | Playable branching text with state | Final acting, audiovisual impact, or broad audience appeal. |
| Can new players learn independently? | An uncoached first-use prototype | Long-term mastery or retention. |
| Does the complete activity work? | A representative vertical slice | Sustainable content production or a live economy at scale. |

A **vertical slice** is a small, connected sample of the intended experience. Include enough presentation and feedback to test the question fairly. Plain placeholders can obscure an emotion that depends on sound or atmosphere; expensive polish can conceal a weak interaction temporarily.

Test the most uncertain central promise before building a large content catalog. Define what would justify continuing, revising, simplifying, or stopping. Keep these decisions proportional to the evidence.

### Observe play before explaining

Recruit people who resemble the intended audience in relevant ways. Include newcomers, experienced players, returners, and people with relevant access needs as the design matures. Friends and team members can find problems but often know too much to test learning honestly.

Give a neutral setup, observe behavior, and avoid rescuing the player immediately. Think-aloud can reveal interpretation, but it can also alter pacing and concentration. Use silent play and retrospective questions when uninterrupted performance matters.

Ask about concrete moments: “What did you expect there?”, “What changed your plan?”, and “What would you try next?” Record observed actions separately from the player's explanation and the designer's hypothesis. Repeated play can reveal whether apparent novelty develops into mastery or collapses into routine.

Bots and optimization scripts can find exploits or reconcile resource flows. They cannot establish enjoyment, social meaning, or the acceptability of pressure. A self-review can identify risks; it does not replace independent players.

### Measure the intended benefit

Choose measures for experience, task outcome, and harm or friction. For an entertainment game, pair behavioral observations with reports of enjoyment, fairness, agency, and desire to continue. For a learning product, measure retention and transfer of the target skill outside the rewarded activity. For a utility, task quality and time saved may matter more than session length.

Retention, completion, and time played are signals to interpret. Low completion can mean confusion, excessive length, or a satisfying self-chosen stopping point. High time played can mean delight, grinding, or inability to finish. Use qualitative evidence to distinguish these explanations.

Instrument events with enough context: rules version, activity, relevant starting state, choice, result, retries, and assistance where necessary and consented. Avoid collecting private information merely because it is available. Define denominators and missing-data behavior before comparing rates.

### Evaluate changes without fooling yourself

For a controlled experiment, define the hypothesis, primary outcome, guardrails, assignment unit, duration, and decision rule before launch. Use an appropriate sample-size calculation for the expected effect and variability. Account for network effects when players interact across conditions. Avoid repeatedly peeking and stopping at a favorable result without a valid sequential method.

Separate acquisition cohorts, exposure, and calendar changes. Returning players differ from people who already left. A vendor case study, historical comparison, or before-and-after chart does not by itself establish causality for a mechanic.

For small projects, a controlled experiment may be impractical. Use repeated observed play, consistent scenarios, and explicit uncertainty. Do not invent statistical confidence from a small convenience sample. Fix a demonstrated usability barrier without waiting for a large experiment when the mechanism is clear.

## 19. Diagnose weak play

Treat symptoms as starting points. Several causes can produce the same metric or complaint.

| Symptom | Plausible cause | First investigation | Candidate change |
| --- | --- | --- | --- |
| Players ask what to do next | Weak goal or feedback | Watch the first independent action | Make an immediate intention and consequence visible. |
| Players follow prompts but cannot continue | Tutorial dependency | Remove guidance in a safe situation | Require independent use before adding another concept. |
| More rewards stop helping | Repetition or weak activity | Observe play with routine reward screens removed | Improve decisions, feedback, or variety. |
| Players repeat the easiest task | Reward efficiency dominates the real goal | Compare reward per effort and outcome quality | Align incentives and recognize new application of skill. |
| Every build converges | Dominance or expensive experimentation | Test contextual alternatives and respec costs | Restore roles and lower the cost of trying them. |
| Players lose without understanding why | Poor information or hidden resolution | Replay the decisive state and event order | Clarify cues, timing, or consequences. |
| A balanced option feels oppressive | Low agency or repetitive denial | Observe the opponent's available responses | Add usable counterplay or reduce control duration. |
| The economy stalls | Missing source, deadlock, or excessive cost | Trace the next required purchase from actual balances | Restore a viable path before changing all prices. |
| The economy floods | Compounding source or weak demand | Reconcile flows by player cohort | Adjust the responsible cycle and preserve investment. |
| Story feels detached | Actions contradict stakes | Compare rewarded verbs with the narrative promise | Make consequences visible in the world and relationships. |
| Content is consumed too quickly | Variation changes appearances only | Compare decisions across activities | Build reusable interactions or shorten the promised scope. |
| New players cannot join the social game | Population, power, or knowledge gap | Observe an unaided newcomer entering a group | Add onboarding, suitable matching, or bounded catch-up. |
| Returning players feel punished | Missed rewards or accumulated obligations | Observe the first return session | Preserve progress and offer one manageable next action. |
| Retention rises while satisfaction falls | Pressure or low-quality activity | Pair cohort data with interviews and outcome measures | Remove the pressure and retest the underlying benefit. |

Before adding a mechanic, consider removing friction, clarifying a rule, changing feedback, or deleting a conflicting system. More systems increase the number of interactions that need design and verification.

## 20. Work through complete designs

These examples connect decisions across systems. They are proposals for prototyping, not evidence of tested effectiveness.

### A. A calm language practice garden

**Promise:** adults with irregular schedules practice useful phrases and see a garden reflect their growing capability. The central benefit is language practice; the garden supplies expression and visible continuity.

**Loop:** encounter a short situation, attempt a phrase, receive specific correction, apply it in a changed situation, then choose a garden detail. Feedback acknowledges what worked before explaining a correction. The useful learning activity remains available without visiting the garden.

**Progression:** a chosen practice session earns one seed. Repeating the same session does not generate additional seeds, but remains available for study. Seeds buy cosmetics, with a directly selectable starter assortment. Demonstrating a phrase in a new situation adds a dated mastery entry; a later review can update that entry. Seed accumulation never claims mastery.

**Cadence:** the player can choose three practice days per week. There is no loss of plants or previous learning after an absence. Offline sessions sync once and extend the record using the documented local-day policy. Conflicting completion timestamps are reconciled without issuing a second seed.

**Economy:** one completed session creates one seed, and a small cosmetic costs three seeds. No seed cost blocks practice. After all launch cosmetics are owned, practice remains useful and the app explains that the collection is complete. Ongoing content is a separate production commitment, not an assumed infinite reward supply.

**Narrative:** each area presents a small social situation, such as greeting a neighbor or finding a lost parcel. The phrase helps resolve it. The world acknowledges the outcome without implying that a virtual act is a real charitable contribution.

**Failure and access:** mistakes generate feedback and another example. Text, audio, and supported input alternatives expose the same learning goal where feasible. Timing is optional unless timed recall is the deliberately selected exercise.

**Main risk:** people rush lessons to earn decorations. Test whether changed-context answers and later recall improve, inspect rushing, and ask whether the garden supports or distracts from practice. If cosmetic earning displaces learning, revise eligibility or reduce its prominence before adding more prizes.

**First prototype:** a single situation, a changed-context follow-up, one correction path, a seed grant, and three decorative choices. Observe independent use and return after a break. Do not infer long-term learning from one successful session.

### B. A strategic expedition game

**Promise:** a player feels resourceful by choosing tools and adapting a short route. A run contains several encounters and ends at camp, where discoveries persist. Failure ends the current run but preserves discovered map information.

**Starting rules:** choose two of three tools. A rope bypasses a gap, a lantern reveals clues, and a shield blocks a telegraphed hazard. Each begins with two charges. Encounter previews reveal the main obstacle category but leave an optional discovery uncertain. The first route demonstrates each category before requiring a two-tool loadout.

**Choices:** the player weighs a safer short route against a longer route with more discoveries. Using a lantern can reveal an alternative to spending a rope charge. Tool effects change the next state; a flat “use best tool” prompt would remove the intended reasoning.

**Feedback and failure:** before committing a charge, show its known effect and remaining supply. An invalid target consumes nothing. A clear warning precedes an irreversible route choice. If all viable routes are blocked, offer retreat with map discoveries preserved rather than leaving the player in a softlock.

**Rewards:** discoveries reveal locations and unlock alternate starting tools. Early rewards expand approaches rather than increasing every statistic. Optional run-specific combinations can be unusually powerful if acquiring and using them remains interesting.

**Economy:** completing a run grants 30 coins; a new tool costs 120. Entry is free. Coins buy access to alternatives, while the two-tool limit preserves opportunity cost. A new tool must have a role in the encounter matrix before it enters the shop.

**Integration problem:** a proposed crafting station converts common wood into unlimited rope charges. That would erase gap decisions. Options include limiting crafting to camp, making the new rope a different resource, or redesigning gaps so unlimited rope creates a new kind of choice. Choose according to the resourcefulness pillar and test the connected route.

**Balance hypothesis:** the lantern is less popular because its benefit is hard to anticipate, rather than because its charge count is too low. First improve previews and include a demonstrable lantern interaction. Compare tool choice and explanations before raising its power.

**First prototype:** a small route graph, the three tools, one discovery, camp banking, retreat, and repeatable run seeds. Test every starting loadout for a viable path, then observe whether players adapt rather than follow a fixed script.

### C. A small competitive tactics game

**Promise:** players win short duels through prediction, positioning, and response. Armored units can withstand direct pressure, mobile units can reach vulnerable positions, and ranged units can control open space. Roles create contextual advantages rather than guaranteed victories.

**Core rules:** both players see the board, unit roles, and turn resources. Each turn allows two actions. An attack's target, range, damage, and consequences are previewed before confirmation. No permanent purchase changes ranked combat statistics.

**Counterplay:** armor can be outmaneuvered, mobility can be constrained by control of space, and ranged units can be pressured through cover or approach timing. Verify that each response is available before the decisive turn. A role triangle on paper is insufficient.

**Progression:** competitive rank follows match performance under versioned rules. Cosmetic achievements recognize varied play without rewarding losses, stalling, or farming weak opponents. Practice mode permits experimentation without rank stakes.

**Balance investigation:** a ranged unit has 50% overall wins but wins most open-map matchups and loses most closed-map matchups. Check skill and first-turn effects, mirror matches, map frequency, and available responses. Test terrain or range changes alongside damage changes. Prefer the adjustment that preserves its role while restoring decisions for both sides.

**First prototype:** one open map, one map with cover, mirrored starting positions, swap of first player, three roles, and match replay. Observe novice and experienced pairs separately. A small prototype can reveal a repeated failure; it cannot establish population-wide balance.

## 21. Specify a design for implementation

A design handoff should explain the experience and define enough behavior to build and challenge it. Scale its detail to the project. A small game can use a few focused pages; a complex live system needs linked specifications and tuning data.

Include the following when relevant:

- **Experience brief:** audience, context, purpose, central promise, pillars, constraints, assumptions, and success evidence.
- **Playable loop:** player verbs, states, actions, resolution, feedback, session closure, and return behavior.
- **Mechanics:** prerequisites, costs, targets, timing, ordering, stacking, rounding, cancellation, failure, and recovery.
- **Progression and rewards:** eligibility, meaning, unlocks, curves, persistence, duplicate handling, endings, and catch-up.
- **Economy:** sources, pools, conversions, transfers, sinks, units, starting state, limits, paid relationships, and cohort scenarios.
- **Chance:** outcome tables, dependencies, guarantees, seeds, tails, and fallback paths.
- **Narrative and content:** story state, quest transitions, world responses, encounter matrix, content budget, and localization implications.
- **Social systems:** participation, matching, scoring, visibility, moderation, disconnects, abuse cases, and low-population behavior.
- **Presentation and access:** information hierarchy, controls, feedback channels, assists, interruption, and applicable shared standards.
- **Validation plan:** prototype question, observed scenarios, measurements, guardrails, known risks, and decisions awaiting evidence.

Separate settled rules from tunable values and unresolved hypotheses. Use units and explicit starting states in examples. Include a normal path, failed attempt, abandonment, return, and relevant exploit or boundary case. State which results were observed and which remain predicted.

Before handing off, check that the core promise appears in actual actions; that rewards reinforce worthwhile play; that progression remains reachable; that uncertainty has defined bounds; that decisions and consequences are legible; and that stopping or returning preserves the agreed experience. For every substantial system, identify its contribution, cost, failure mode, and first useful test.

A coherent specification is ready to prototype. Claims about fun, learning, fairness, or long-term engagement remain open until appropriate players and evidence can test them.
