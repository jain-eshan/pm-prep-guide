---
id: r5-glossary
title: Glossary
section: look-up
order: 6
minutes: 60
level: reference
status: researched-unchecked
as_of: 2026-10-11
summary: Look up any product, agile, design, data, growth, finance, tech, AI, health, fintech or interview term in one or two plain sentences, with a link to the framework card or book page where it goes deeper.
prereqs: []
group: shelf
tags: [glossary, terms, tech, ai, reference]
---

# Glossary

678 terms in ten themed lists, each in alphabetical order. Every entry gives the meaning in one or two plain sentences and, where it helps, the reason an interviewer cares.

How to use it:
- Read a list top to bottom once, then use it as a lookup. In a lightning round you need a ten-second definition, and this is where those come from.
- When an entry ends with "See" and a link, a full card exists on the shelf. The glossary gives the term; the card gives the steps, the examples and the traps.
- Technical and AI terms link to the Part R technical cards. Read the card once before an engineer-facing round.
- A chip after an entry shows where the idea comes from: a casebook page, a web page, a Lenny's Podcast timestamp or a class session. A chip that reads Synth means general knowledge written for this guide. A verify tag marks a fact to check against a current source before you quote it.

## Product basics

- **Alpha.** The first internal build that real people (staff, friendly users) try, expecting bugs and gaps. Interviewers ask where alpha sits between prototype and beta in your launch plan. <span class="badge synthesis">Guide's synthesis</span>
- **Assumption testing.** Checking the specific belief an idea depends on with a small, cheap test (a prototype, a sign-up page, a few interviews) instead of building the whole thing. Teresa Torres names five kinds of assumption: desirability, viability, feasibility, usability and ethical.[^1] See [Assumption testing](#r1-discovery-and-design-frameworks~assumption-testing).
- **Backlog.** The ordered list of work a team could do next: features, fixes and technical tasks, ranked by priority. A PM owns the order, and "how do you decide what goes to the top" is a standard question.[^2] See [Opportunity backlog and commitments](#r2-prioritisation-and-delivery-frameworks~opportunity-backlog-and-commitments).
- **Balanced roadmap buckets.** The ConceptBook's cheat sheet mixes eight kinds of work so a roadmap is not all features: delighters, direct requests, big bets, metric movers, sustenance, quick wins, tech backlog and qualified experiments.[^3] See [Balanced roadmap buckets](#r2-prioritisation-and-delivery-frameworks~balanced-roadmap-buckets).
- **Beta.** A pre-release version shown to a limited outside group (closed beta by invitation, open beta to anyone who signs up) to catch problems and measure fit before a full launch. State what you would measure in the beta and what result lets you go wide. <span class="badge synthesis">Guide's synthesis</span> See [Soft vs hard launch](#r2-prioritisation-and-delivery-frameworks~soft-vs-hard-launch).
- **Build, buy or partner.** The choice between making a capability yourself, purchasing it or licensing it, or teaming up with someone who has it. Interviewers use it to test cost, speed, control and strategic fit. <span class="badge synthesis">Guide's synthesis</span> See [Build, buy or partner](#r2-prioritisation-and-delivery-frameworks~build-buy-or-partner).
- **Business Model Canvas.** One page with nine blocks covering customers, offer, infrastructure and money. FMS says to read it starting from the customer and ending at the financial blocks.[^4] See [Business Model Canvas](#r1-discovery-and-design-frameworks~business-model-canvas).
- **Critical user journey (CUJ).** A Google term for the set of steps a user takes to finish one task, defined by their goal and who they are. It is part of the persona: picture one specific customer doing the task.[^5] See [Critical user journey](#r1-discovery-and-design-frameworks~critical-user-journey).
- **Customer, user and buyer.** The user touches the product, the customer pays for it, and the buyer decides to purchase. In B2B, healthcare and kids' products these are three different people, and a good answer names whom each design choice serves. <span class="badge synthesis">Guide's synthesis</span>
- **Delivery.** The work of building, testing and shipping what discovery decided on. Strong PMs run discovery and delivery in parallel, so the team never waits for the next idea. <span class="badge synthesis">Guide's synthesis</span>
- **Dependency.** Work that cannot finish until another team, vendor or ticket delivers something. Naming dependencies early, and who owns each one, is how you answer "how do you hit a date". <span class="badge synthesis">Guide's synthesis</span>
- **Deprecation.** Announcing that a feature, API or product will stop being supported on a stated date, usually with a migration path. The last stage of the product life cycle (decline) often ends in sunsetting, so be ready to describe how you would retire something without losing trust.[^6]
- **Differentiator, parity and table stakes.** A differentiator makes users choose you, parity matches what rivals already do, and table stakes are what users assume every product has. Sorting a feature list this way helps you cut scope and defend priorities. <span class="badge synthesis">Guide's synthesis</span> See [Kano](#r2-prioritisation-and-delivery-frameworks~kano).
- **Discovery.** The work of finding out which problems are worth solving and whether a solution will work, before committing engineers: interviews, data, prototypes, small tests. Contrast with delivery. Interviewers like candidates who say how much discovery a decision deserves. <span class="badge synthesis">Guide's synthesis</span> See [Discovery anti-patterns](#r1-discovery-and-design-frameworks~discovery-anti-patterns).
- **Dogfooding.** Your own team using the product daily before customers do. It catches rough edges and builds empathy, but it is biased: staff are not typical users, so pair it with outside testing. <span class="badge synthesis">Guide's synthesis</span>
- **Early adopters.** The first users who accept an unfinished product because they feel the problem sharply. Learning from them is not the same as proving mass-market fit.[^6] See [Crossing the chasm](#r3-strategy-growth-and-pricing-frameworks~crossing-the-chasm).
- **Feasibility, desirability and viability.** Three lenses on an idea: can we build it, do people want it, can the business sustain it. The BTC Handbook lists the scorecard among its prioritisation tools without detail, so the meanings here are the common ones.[^7] <span class="badge synthesis">Guide's synthesis</span> See [Feasibility desirability viability](#r1-discovery-and-design-frameworks~feasibility-desirability-viability).
- **Feature creep.** Scope that keeps growing with small "just one more" requests until the launch slips and the core value blurs. The fix is a written goal and a visible not-doing list. <span class="badge synthesis">Guide's synthesis</span>
- **Feature flag.** A switch in the code that turns a feature on or off, for everyone or for a chosen group, without a new release. It makes staged rollouts, A/B tests and instant rollbacks possible, so mention it in any launch answer. <span class="badge synthesis">Guide's synthesis</span> See [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout).
- **Feature team and product team.** Cagan's contrast: a feature team gets a ranked list of features and is judged on output; a product team gets a problem with a business outcome and works out the solution.[^8]
- **Four product risks.** The checklist Marty Cagan uses for any idea: value (will people choose it), usability (can they work it out), feasibility (can we build it) and business viability (does it work for sales, legal, finance and brand). Attack the biggest risks first, usually value and viability.[^9] See [Four product risks](#r1-discovery-and-design-frameworks~four-product-risks).
- **General availability (GA).** The point at which a product or feature is open to all eligible customers and fully supported. Used in contrast with alpha, beta and preview stages; know what quality bar and support promise GA carries. <span class="badge synthesis">Guide's synthesis</span>
- **High-integrity commitment.** A dated, deliverable-specific promise (a regulatory deadline, a partner launch) made only when truly needed and managed apart from outcome-based goals.[^10] See [Opportunity backlog and commitments](#r2-prioritisation-and-delivery-frameworks~opportunity-backlog-and-commitments).
- **Hiring-manager signals.** Ken Norton's classic list of what a PM hiring manager looks for: raw intelligence, technical background, product instincts, earned leadership, the ability to channel several viewpoints and a shipped product.[^11] See [Hiring manager signals](#r7-interview-answer-structures~hiring-manager-signals).
- **Hook model.** A habit loop of trigger (an outside or inside cue), action (the simplest move), variable reward (an unpredictable payoff) and investment (a small effort that loads the next trigger). Duolingo fits it: daily push, one lesson, streak animation, skill-tree progress.[^12] See [Hook model](#r1-discovery-and-design-frameworks~hook-model).
- **Hypothesis.** A specific, testable statement linking a change to an expected result and a reason, such as "if we cut the signup form to two fields, completion rises 10% because effort falls". Use this shape whenever you propose an experiment.[^13]
- **ICE.** A quick scoring method that multiplies Impact, Confidence and Ease to rank ideas. It suits early-stage ideas with little data.[^14] See [ICE](#r2-prioritisation-and-delivery-frameworks~ice).
- **Innovation pipeline.** FMS's four stages for a new product: customer discovery, customer validation (test with an MVP, aim for product-market fit), customer creation (willingness to pay, pricing, distribution) and company building (hiring, KPIs, support). It fits new products, not scaling an old one.[^15] See [Innovation pipeline](#r1-discovery-and-design-frameworks~innovation-pipeline).
- **Jobs to be done (JTBD).** A way of seeing a product as something hired to make progress in a situation, rather than as a set of features for a demographic. It stops you designing for "25 to 35 year olds" and starts you asking what the person is trying to get done.[^16][^17] See [JTBD](#r1-discovery-and-design-frameworks~jtbd).
- **KPI.** A key performance indicator: a metric chosen to track progress against a goal. All KPIs are metrics, but most metrics are not KPIs; saying which few you would watch shows judgement.[^18][^19] See [North Star](#r4-metrics-and-formulas~north-star).
- **Latent need.** A need the customer cannot yet put into words. The PM finds it by looking past what people say they want to what they are actually trying to get done.[^20] See [JTBD](#r1-discovery-and-design-frameworks~jtbd).
- **Launch.** Making a product or change available to its audience, including the messaging, support readiness and monitoring around it. A full launch answer covers audience, staging, success metrics, rollback and communication. <span class="badge synthesis">Guide's synthesis</span> See [Soft vs hard launch](#r2-prioritisation-and-delivery-frameworks~soft-vs-hard-launch).
- **Lean canvas.** A one-page plan for an early idea that lists the problem, customer segments, unique value proposition, solution, channels, revenue streams, cost structure, key metrics and unfair advantage. Faster to fill than a full business plan. <span class="badge synthesis">Guide's synthesis</span> See [Lean canvas](#r1-discovery-and-design-frameworks~lean-canvas).
- **LNO.** Doshi's task labels: Leverage (returns many times the effort you put in), Neutral (returns about what you put in) and Overhead (returns less than you put in). Give leverage work your best energy and do overhead work at minimum quality.[^21] See [LNO framework](#r2-prioritisation-and-delivery-frameworks~lno-framework).
- **Minimum lovable product (MLP).** The counter-view to the MVP: ship fewer things, but do each one well enough that users like it, because the bar depends on what they use today. Jiaona Zhang's line is five things done well beats fifteen done thinly.[^22] See [Minimum lovable product](#r1-discovery-and-design-frameworks~minimum-lovable-product).
- **Minimum viable product (MVP).** The smallest version that lets you collect real learning about customers with the least effort. It is not a buggy half-product; the question to answer is "what is the cheapest test of the riskiest assumption".[^23][^18] See [MVP types](#r1-discovery-and-design-frameworks~mvp-types).
- **Mission, strategy, roadmap and goals.** Ravi Mehta's product strategy stack separates five things people mix up: company mission, company strategy, product strategy, product roadmap and product goals. Define from the top down; debug from the bottom up.[^24] See [Product strategy stack](#r3-strategy-growth-and-pricing-frameworks~product-strategy-stack).
- **MoSCoW.** Labels each item Must, Should, Could or Won't have for a given release. Good for agreeing scope with stakeholders, weak for ranking a long backlog.[^25] See [MoSCoW](#r2-prioritisation-and-delivery-frameworks~moscow).
- **North star metric.** The single number that best captures the value users get from your product, such as nights booked for Airbnb or time spent listening for Spotify.[^18][^26] See [North Star](#r4-metrics-and-formulas~north-star).
- **Now, Next, Later.** A roadmap grouped by horizon instead of by date: what is under way, what is likely soon and what is a possibility. It signals priorities without promising delivery dates.[^27] See [Now-Next-Later](#r2-prioritisation-and-delivery-frameworks~now-next-later).
- **Objectives and key results (OKRs).** A goal-setting format: one inspiring objective with a few measurable key results that show whether you reached it. Be ready to write one for a product and to separate outcomes from tasks.[^19] See [OKRs](#r2-prioritisation-and-delivery-frameworks~okrs).
- **Opportunity backlog.** SVPG's replacement for the feature roadmap: a ranked list of opportunities, each stated as a problem, a target persona and a measurable outcome. The product backlog then becomes the output of discovery.[^28] See [Opportunity backlog and commitments](#r2-prioritisation-and-delivery-frameworks~opportunity-backlog-and-commitments).
- **Opportunity cost.** What you give up by choosing one option over the next best. Every prioritisation answer is really an opportunity cost answer: "building X means we do not build Y this quarter". Doshi says that when many things have positive ROI, ask what minimises opportunity cost instead.[^29] See [Opportunity cost vs ROI](#r2-prioritisation-and-delivery-frameworks~opportunity-cost-vs-roi).
- **Opportunity solution tree (OST).** Teresa Torres's diagram with a desired outcome at the root, customer opportunities below it, then solutions, then the assumption tests for each solution. It turns the open question "what should we build to move this outcome" into a structure you can discuss.[^30] See [Opportunity solution tree](#r1-discovery-and-design-frameworks~opportunity-solution-tree).
- **Outcome and output.** An output is what the team ships; an outcome is the change in user or business behaviour that results. Interviewers want success defined by outcomes. <span class="badge synthesis">Guide's synthesis</span> See [Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics).
- **Persona.** A fictional but research-based profile of a target user, with goals, behaviours and pain points. Three or four well-chosen personas help you prioritise; a long list of demographics does not.[^31][^32] See [Personas and segments](#r1-discovery-and-design-frameworks~personas-and-segments).
- **Pivot.** A deliberate change of direction in the product, market or model after the evidence says the current path will not work, while keeping what you learned. Have one pivot story ready, yours or a company's.[^33]
- **Playing to Win.** Roger Martin's five linked questions for a strategy: winning aspiration, where to play, how to win, which capabilities are needed and which management systems sustain them.[^34] See [Playing to Win](#r3-strategy-growth-and-pricing-frameworks~playing-to-win).
- **PM archetypes.** Peter Deng's types, developed at Uber: consumer PM (half designer), growth PM (half data scientist), business or GM PM (half MBA), platform PM and research or AI PM. Useful for saying which kind of PM you are.[^35] See [PM archetypes](#r7-interview-answer-structures~pm-archetypes).
- **PM career ladder.** One line of scope per level in the ConceptBook: a junior PM ships a given feature, a PM ships a product from a strategy, a senior PM forms the strategy from a problem, a lead PM finds the right problems in a space, a director grows people, a head of product builds the environment and a CPO makes it a place people want to work. Titles vary by company.[^36] See [PM career ladder](#r7-interview-answer-structures~pm-career-ladder).
- **PM competency model.** Ravi Mehta's twelve skills in four areas: product execution, customer insight, product strategy and influencing people. Nobody masters all twelve; good PMs lean on teammates for the gaps.[^37] See [PM competency model](#r7-interview-answer-structures~pm-competency-model).
- **Problem-solution fit.** The first validation gate, before product-market fit: customers confirm that the problem is real and painful, and that your solution relieves it. An enthusiastic yes to a prototype is the signal.[^38] See [Problem-solution fit](#r1-discovery-and-design-frameworks~problem-solution-fit).
- **Problem statement.** One or two sentences naming who has the problem, what it is and why it matters, specific enough to measure. A weak problem statement is the commonest reason a design answer drifts.[^18]
- **Product discovery anti-patterns.** Chris Jones's SVPG list of ways discovery goes wrong: confirmation-biased tests, treating the product as the prototype, discovery by part of the team only, one-dimensional discovery (only usability or only value), big-bang discovery and outsourced discovery.[^39] See [Discovery anti-patterns](#r1-discovery-and-design-frameworks~discovery-anti-patterns).
- **Product excellence (Google).** Google's PM principles: focused utility, simple design and crafted execution, measured with HEART for consumer products and SUPER for business products.[^5]
- **Product life cycle (PLC).** The stages a product passes through: introduction, growth, maturity and decline. FMS adds a development stage before them. The goal shifts from finding early fans, to scaling, to cutting cost and finding new uses, to either rejuvenating or harvesting and sunsetting.[^6][^40] See [Product life cycle](#r3-strategy-growth-and-pricing-frameworks~product-life-cycle).
- **Product manager, product owner and project manager.** A product manager decides what to build and why; a product owner (in Scrum) manages the backlog for one team; a project manager tracks time, cost and delivery. In many Indian companies one person does more than one of these, so clarify which scope the interviewer means. <span class="badge synthesis">Guide's synthesis</span> See [PM archetypes](#r7-interview-answer-structures~pm-archetypes).
- **Product-market fit (PMF).** The point where a product meets a real need so well that demand grows without constant pushing. The best-known test is Sean Ellis's survey: ask "how would you feel if you could no longer use this" and look for at least about 40 percent answering "very disappointed".[^18][^6][^41] See [Product-market fit](#r3-strategy-growth-and-pricing-frameworks~product-market-fit) and [PMF survey score](#r4-metrics-and-formulas~pmf-survey-score).
- **Product requirements document (PRD).** A written spec of the problem, goals, users, scope, requirements and success metrics for what is being built. It is the shared reference for engineering, design, QA and sales.[^42][^43] See [PRD](#r2-prioritisation-and-delivery-frameworks~prd).
- **Product strategy.** The set of choices about whom you serve, what you offer and how you win, which tells the team what not to build. It sits between vision (where) and roadmap (when). <span class="badge synthesis">Guide's synthesis</span> See [Vision strategy roadmap](#r3-strategy-growth-and-pricing-frameworks~vision-strategy-roadmap).
- **Product types a PM meets.** The ConceptBook names six: SaaS or B2B, mass consumer apps, additive features, early-stage products, IoT or ML products and marketplace platforms. Each stresses different skills. The text says seven but lists six.[^44] See [Product types a PM meets](#r7-interview-answer-structures~product-types-a-pm-meets).
- **RICE.** A prioritisation score: Reach times Impact times Confidence, divided by Effort. It needs data on reach, so it fits mature products.[^14] See [RICE](#r2-prioritisation-and-delivery-frameworks~rice).
- **Roadmap.** A visual plan of what the team intends to work on and why, often grouped into themes and horizons (current, near term, future) instead of fixed dates. A good one links each theme back to the goals it serves.[^45][^46] See [Roadmap](#r2-prioritisation-and-delivery-frameworks~roadmap).
- **Stakeholder.** Anyone who can affect or is affected by the product: engineering, design, sales, support, legal, finance, regulators, customers. Plan whom to inform, consult or get sign-off from. <span class="badge synthesis">Guide's synthesis</span> See [Stakeholder map](#r2-prioritisation-and-delivery-frameworks~stakeholder-map).
- **Technical debt.** The cost of shortcuts in code or design that make future change slower and riskier, like borrowing now and paying interest later. A PM trades it off against new features. <span class="badge synthesis">Guide's synthesis</span> See [Tech debt](#r2-prioritisation-and-delivery-frameworks~tech-debt).
- **Think It, Build It, Ship It, Tweak It.** Spotify's loop: research and validate the problem, build an MVP for a test group, release in phases and decide on a full rollout, then fix and keep lowering cost. The aim is to fail cheaply while protecting the experience at scale.[^47] See [Think It Build It Ship It Tweak It](#r2-prioritisation-and-delivery-frameworks~think-it-build-it-ship-it-tweak-it).
- **Three levels of product work.** Shreyas Doshi's impact, execution and optics: the results, the quality of delivery, and the work of making both visible. Optics is fine in moderation and unhealthy when an organisation rewards it as the goal.[^48] See [Three levels of product work](#r2-prioritisation-and-delivery-frameworks~three-levels-of-product-work).
- **Use case.** One concrete situation in which a specific user uses the product to reach a goal. Listing use cases before features keeps solutions anchored in need.[^42] See [Critical user journey](#r1-discovery-and-design-frameworks~critical-user-journey).
- **User story.** A one-line requirement from the user's side: "As a [user], I want [goal] so that [benefit]". It keeps the team focused on the why.[^49] See [User stories and acceptance criteria](#r2-prioritisation-and-delivery-frameworks~user-stories-and-acceptance-criteria).
- **Value proposition.** The promise of why a specific customer should choose this product over their alternatives, including doing nothing. Say it in one sentence with a user, a benefit and a rival. <span class="badge synthesis">Guide's synthesis</span> See [Value proposition canvas](#r1-discovery-and-design-frameworks~value-proposition-canvas).
- **Value Proposition Canvas.** A two-part canvas: the customer profile (jobs, pains, gains) on one side and the value map (products, pain relievers, gain creators) on the other. Fit means each item on the right answers an item on the left.[^50] See [Value proposition canvas](#r1-discovery-and-design-frameworks~value-proposition-canvas).
- **Vitamin and painkiller.** A vitamin is a nice-to-have nobody has to buy; a painkiller fixes an urgent problem. Building a vitamin tends to show up as high churn.[^51]
- **Working backwards.** Amazon's habit of writing the customer announcement (press release and FAQ) before building, so the team argues about the customer benefit while changes are still cheap.[^52] See [Working backwards](#r1-discovery-and-design-frameworks~working-backwards).

## Agile and delivery

- **Acceptance criteria.** The specific, testable conditions a story must meet to count as done, written so QA and the PM can both check them. Interviewers often ask you to write three for a feature on the spot.[^2] See [User stories and acceptance criteria](#r2-prioritisation-and-delivery-frameworks~user-stories-and-acceptance-criteria).
- **Agile.** A way of building software in small increments with continuous feedback, favouring working software and response to change over heavy plans and documents. Say it is a mindset, not a ceremony set.[^53][^54]
- **Agile manifesto principles.** The twelve principles behind agile, such as early and continuous delivery, welcoming late changes, daily business-developer contact and regular reflection. You rarely need all twelve; know three and the idea behind them.[^55]
- **Appetite.** In Shape Up, the time you are willing to spend on a problem, set before you design the solution, like a budget. Six weeks is a ceiling and some appetites are two weeks.[^56] See [Shape Up](#r2-prioritisation-and-delivery-frameworks~shape-up).
- **Backlog refinement.** A regular session where the PM and team clarify, split and estimate upcoming items so the next sprint is ready to plan. Also called grooming. <span class="badge synthesis">Guide's synthesis</span> See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Blocker.** Something that stops work from moving until it is resolved, such as a missing API access or an unanswered legal question. Raising blockers early and with a named owner is a strong signal in behavioural answers. <span class="badge synthesis">Guide's synthesis</span>
- **Build, measure, learn.** The lean startup loop: build the smallest thing, measure what users do, learn whether the idea holds, then repeat. <span class="badge synthesis">Guide's synthesis</span> See [MVP types](#r1-discovery-and-design-frameworks~mvp-types).
- **Burn-down chart.** A graph of work remaining in a sprint (or release) against time. A line that stays flat then drops sharply near the end warns of items closing late or scope being added. <span class="badge synthesis">Guide's synthesis</span> See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).
- **Burn-up chart.** A graph of work completed against the total scope line. It shows scope changes more clearly than a burn-down, because the scope line itself moves. <span class="badge synthesis">Guide's synthesis</span> See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).
- **Capacity.** How much work a team can take on in a sprint after leave, meetings and support work are removed. Plan to capacity, not to a wish. <span class="badge synthesis">Guide's synthesis</span> See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).
- **Circuit breaker.** The Shape Up rule that a project which has used its appetite does not automatically get more time. The original version cancels it; a gentler version stops new investment and sends it back to shaping.[^57] See [Shape Up](#r2-prioritisation-and-delivery-frameworks~shape-up).
- **Committed and aspirational OKRs.** A committed OKR is a promise: the team expects 1.0 and a miss gets a review. An aspirational OKR is a stretch that exceeds capacity on purpose, so an average near 0.7 is healthy. Mislabelling one as the other is the trap.[^58] See [Committed vs aspirational OKRs](#r2-prioritisation-and-delivery-frameworks~committed-vs-aspirational-okrs).
- **Continuous delivery.** Practice of keeping software always in a state that can be released, so shipping is a routine button press instead of an event. <span class="badge synthesis">Guide's synthesis</span> See [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout).
- **Cost of delay.** The value lost for each unit of time a piece of work is late. WSJF (weighted shortest job first) ranks work by cost of delay divided by job size, so small valuable jobs go first. <span class="badge synthesis">Guide's synthesis</span> See [Cost of delay and WSJF](#r2-prioritisation-and-delivery-frameworks~cost-of-delay-and-wsjf).
- **Cross-functional team.** A team that holds all the skills needed to ship a feature (product, design, engineering, QA, data) so it does not wait on other groups.[^54]
- **Cycle time.** The time from when work starts on an item to when it is done. It is the main flow measure in Kanban; shorter and steadier is better. <span class="badge synthesis">Guide's synthesis</span> See [Kanban](#r2-prioritisation-and-delivery-frameworks~kanban).
- **DACI.** A decision model with a Driver (runs the process), an Approver (makes the call), Contributors (give input) and Informed people. Use it when the question is who decides, not who does the work.[^59] See [RACI and DACI](#r2-prioritisation-and-delivery-frameworks~raci-and-daci).
- **Daily standup.** A short daily team meeting (about 15 minutes) to share progress, plans and blockers; Scrum calls it the daily scrum. If asked what a PM does in it, say listen for blockers and decisions needed.[^60] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Dark launch.** Shipping code to production with the feature switched off for users, so you can test it with real infrastructure and turn it on later with a flag. <span class="badge synthesis">Guide's synthesis</span> See [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout).
- **Definition of done (DoD).** A shared checklist that every item must pass before it counts as complete, for example coded, reviewed, tested, documented and deployed behind a flag. It prevents "done except testing". <span class="badge synthesis">Guide's synthesis</span> See [User stories and acceptance criteria](#r2-prioritisation-and-delivery-frameworks~user-stories-and-acceptance-criteria).
- **Definition of ready (DoR).** A checklist that an item must meet before a sprint can pick it up: clear story, acceptance criteria, designs, dependencies known. It keeps half-formed work out of the sprint. <span class="badge synthesis">Guide's synthesis</span> See [User stories and acceptance criteria](#r2-prioritisation-and-delivery-frameworks~user-stories-and-acceptance-criteria).
- **DevOps.** A way of working that joins development and operations so the same team builds, ships and runs the software, supported by automation. It is why modern teams release often. <span class="badge synthesis">Guide's synthesis</span>
- **DRICE.** "Detailed RICE": use a rough RICE to shortlist, then spend about 30 minutes per idea on a hypothesis, annualised revenue impact and an engineering estimate. Proposed by Darius Contractor and Alexey Komissarouk.[^61] See [DRICE](#r2-prioritisation-and-delivery-frameworks~drice).
- **Eisenhower matrix.** A two-by-two of urgent and important: do the urgent and important, schedule the important but not urgent, delegate the urgent but unimportant, drop the rest. <span class="badge synthesis">Guide's synthesis</span> See [Eisenhower matrix](#r2-prioritisation-and-delivery-frameworks~eisenhower-matrix).
- **Epic.** A large body of work that is too big for one sprint and is split into stories, such as "UPI autopay" containing set-up, mandate, reminders and failure handling. <span class="badge synthesis">Guide's synthesis</span> See [User stories and acceptance criteria](#r2-prioritisation-and-delivery-frameworks~user-stories-and-acceptance-criteria).
- **Extreme programming (XP).** An agile framework with strict engineering practices such as pair programming and test-driven development, used when requirements change fast.[^2][^55]
- **Gantt chart.** A bar chart of tasks against a calendar, showing start dates, durations and dependencies. XLRI lists it as a roadmap format; it suits fixed-scope, date-driven work better than discovery.[^14] See [Roadmap](#r2-prioritisation-and-delivery-frameworks~roadmap).
- **Hill chart.** A status picture from Shape Up. Work climbs uphill while you still figure out the approach and runs downhill once the path is known. The dot shows certainty, not percent done, so a stuck dot exposes risk early.[^62] See [Hill chart](#r2-prioritisation-and-delivery-frameworks~hill-chart).
- **Kanban.** A flow system where work items move across a board (to do, in progress, done) and limits on work in progress expose bottlenecks. It suits teams with shifting priorities, such as support or operations.[^60][^2] See [Kanban](#r2-prioritisation-and-delivery-frameworks~kanban).
- **Kano model.** Sorts features by how users react to having or lacking them: basic expectations (must-be), performance features, delighters, and features users do not care about. Noriaki Kano's survey asks a functional and a dysfunctional question about each feature.[^14][^63] See [Kano](#r2-prioritisation-and-delivery-frameworks~kano).
- **Key result.** A measurable outcome that shows whether an objective was reached, such as "raise D30 retention from 18 to 24 percent". A task list is not a key result.[^19] See [OKRs](#r2-prioritisation-and-delivery-frameworks~okrs).
- **Kill criteria.** Signals that mean stop or change course, agreed before launch, each with a named action (ask a question, escalate or kill). Sunk cost makes teams quit late, so the pre-commitment is the point.[^64] See [Kill criteria](#r2-prioritisation-and-delivery-frameworks~kill-criteria).
- **Lead time.** The time from a request being raised to it being delivered, including the waiting before work starts. Customers feel lead time; teams feel cycle time. <span class="badge synthesis">Guide's synthesis</span> See [Kanban](#r2-prioritisation-and-delivery-frameworks~kanban).
- **Opportunity scoring.** Survey users on how important an outcome is and how satisfied they are with it today; the biggest gaps between importance and satisfaction mark the best opportunities.[^65] See [Opportunity scoring](#r2-prioritisation-and-delivery-frameworks~opportunity-scoring).
- **Option evaluation on revenue, cost and risk.** IIMA's answer shape for a "which option" case: estimate the revenue, the cost and the risk of each choice, then recommend.[^66] See [Option evaluation on revenue cost risk](#r2-prioritisation-and-delivery-frameworks~option-evaluation-on-revenue-cost-risk).
- **Pareto principle.** The 80/20 rule of thumb: a small share of causes (often about a fifth) produces most of the effect. Use it to focus on the few features, customers or bugs that drive most of the result; the exact split varies. <span class="badge synthesis">Guide's synthesis</span> See [Pareto](#r2-prioritisation-and-delivery-frameworks~pareto).
- **Product owner.** The Scrum role that owns the backlog and sets its priority for the development team. In many companies the PM plays this role.[^60] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Quality assurance (QA).** The testing function that checks the product against requirements and finds defects before users do. Strong PMs involve QA in writing acceptance criteria, not after the build. <span class="badge synthesis">Guide's synthesis</span>
- **RACI.** A responsibility chart that names, for each task, who is Responsible (does it), Accountable (owns the outcome), Consulted (gives input) and Informed (told afterwards). Atlassian treats it as a task model, not a decision model.[^59] See [RACI and DACI](#r2-prioritisation-and-delivery-frameworks~raci-and-daci).
- **RAPID.** Bain's decision model: Recommend, Agree, Perform, Input, Decide. It wants one recommender and ideally one decider, and keeps Agree (a veto sign-off) for a few mandatory cases.[^67] See [RAPID](#r2-prioritisation-and-delivery-frameworks~rapid).
- **Regression.** A bug where something that used to work breaks after a new change. Regression testing re-checks old behaviour after each release. <span class="badge synthesis">Guide's synthesis</span>
- **Release train.** A fixed, regular schedule on which releases leave (for example every two weeks) so features board the next train when ready. It trades flexibility for predictability. <span class="badge synthesis">Guide's synthesis</span>
- **Retrospective.** A team meeting at the end of a sprint to discuss what went well, what did not and what to change. It is the continuous improvement habit in agile.[^53][^60] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Risk register.** A table with four columns: risk, probability, impact and mitigation. The Google answers in GPM end with one; typical mitigations are phased rollout, opt-in features and clear privacy communication.[^68] See [Risk register](#r2-prioritisation-and-delivery-frameworks~risk-register).
- **Sandbox.** A test environment that mimics production without touching real users or money. Payment and healthcare integrations rely on sandboxes for safe testing. <span class="badge synthesis">Guide's synthesis</span>
- **Scrum.** The most used agile framework: fixed-length sprints, three roles (product owner, development team, Scrum master) and events (planning, daily scrum, review, retrospective).[^60][^55] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Scrum master.** The person who facilitates the Scrum process and removes obstacles for the team. They do not manage the team's work.[^60] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **SDLC.** The software development life cycle: requirements, design, development, testing, deployment, maintenance. Waterfall runs the stages once in order; agile loops through them in small pieces.[^69]
- **Shape Up.** Basecamp's method: shape the work first, set an appetite (the most time you will spend, six weeks at most), give a small team the shaped problem and let them cut scope inside that box. If the work is not done at the end, the default is to stop, not to extend. Ryan Singer says you cannot just trim scope at week six and call it shipped.[^70] See [Shape Up](#r2-prioritisation-and-delivery-frameworks~shape-up).
- **Shaping.** The work done before a cycle starts: define the problem, sketch a solution rough enough to leave room for builders and spot risks and gaps. A pile of design files or a PRD is not a shape; the result should be a diagram that product, design and engineering all read the same way.[^71] See [Shape Up](#r2-prioritisation-and-delivery-frameworks~shape-up).
- **Smoke test.** A fast check after a deployment that the most important paths (login, search, pay) still work. <span class="badge synthesis">Guide's synthesis</span>
- **Soft launch and hard launch.** A soft launch releases quietly to a small or selected audience to learn; a hard launch is the full public release with marketing behind it. Many teams do the first before the second. <span class="badge synthesis">Guide's synthesis</span> See [Soft vs hard launch](#r2-prioritisation-and-delivery-frameworks~soft-vs-hard-launch).
- **Spike.** A time-boxed investigation to answer a technical or design question, such as whether an API can meet a latency need. Output is knowledge, not a shippable feature. <span class="badge synthesis">Guide's synthesis</span>
- **Sprint.** A fixed time box, usually one to four weeks, in which the team commits to and delivers a set of work.[^60] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Sprint goal.** A single sentence describing what the sprint is meant to achieve, which guides trade-offs when scope has to move. <span class="badge synthesis">Guide's synthesis</span> See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Sprint planning.** The meeting where the team picks what to build in the coming sprint and how. The PM brings the goal and ordered backlog; the team commits to what fits.[^60] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Sprint review.** A session at the end of a sprint where the team shows what was built to stakeholders and takes feedback.[^60] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **Story points.** A relative unit of effort for a story that blends work, complexity and risk, usually on a scale like 1, 2, 3, 5, 8, 13. Teams estimate by comparing items; do not convert points to hours or dates for a stakeholder.[^72] See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).
- **Theme-based roadmap.** A roadmap organised around goals or problems (for example "faster checkout") instead of a list of features with dates.[^14] See [Roadmap](#r2-prioritisation-and-delivery-frameworks~roadmap).
- **Timebox.** A fixed time allowance for an activity, with the scope bending to fit the time rather than the reverse.[^2] See [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum).
- **T-shirt sizing.** Rough effort estimates in S, M, L and XL, used early when numbers would be false precision. <span class="badge synthesis">Guide's synthesis</span> See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).
- **User acceptance testing (UAT).** A final test in which business users or the client confirm the product meets their needs before go-live. Common in enterprise and hospital deployments. <span class="badge synthesis">Guide's synthesis</span>
- **Value vs effort grid.** A two-by-two with value on one axis and effort on the other. Quick wins (high value, low effort) go first and money pits (low value, high effort) are dropped.[^73] See [Value vs effort grid](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid).
- **Velocity.** The story points a team completes per sprint, averaged over several sprints. It helps that team plan, and comparing velocity across teams is a classic trap. <span class="badge synthesis">Guide's synthesis</span> See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).
- **Waterfall.** A linear process where each phase (requirements, design, build, test, maintain) finishes before the next starts. It fits well-defined work, but late defects are costly.[^74][^75] See [Waterfall](#r2-prioritisation-and-delivery-frameworks~waterfall).
- **Weighted scoring.** Rate each option against several criteria, multiply each rating by the criterion's weight and add the results. Its weakness is that weights are opinions, so agree them before scoring.[^76] See [Weighted scoring](#r2-prioritisation-and-delivery-frameworks~weighted-scoring).
- **Work in progress (WIP) limit.** A cap on how many items can be in a given stage at once. It forces the team to finish work before starting more and makes bottlenecks obvious. <span class="badge synthesis">Guide's synthesis</span> See [Kanban](#r2-prioritisation-and-delivery-frameworks~kanban).

## Design and UX

- **5Es user journey.** A skeleton for walking through a journey in a design answer: Entice (what brings the user), Enter (first steps), Engage (the task they try), Exit (how they finish) and Extend (what follows). Do not force every stage into every question.[^77][^78] See [Five Es experience](#r1-discovery-and-design-frameworks~five-es-experience).
- **Accessibility.** Designing so people with disabilities (low vision, hearing loss, motor limits, colour blindness) can use the product, through contrast, text size, captions, screen reader support and keyboard or voice control. Naming it unprompted, for elderly users for example, scores well. <span class="badge synthesis">Guide's synthesis</span>
- **Affinity mapping (KJ method).** Write each raw research note on its own card, group the similar ones, then label each group to expose pain points and patterns. The KJ method is Jiro Kawakita's structured version.[^79] See [Ideation and KJ method](#r1-discovery-and-design-frameworks~ideation-and-kj-method).
- **Affordance.** A cue in a design that tells you how to use something, like a button that looks pressable. When users do not tap what you wanted them to, an affordance is usually missing. <span class="badge synthesis">Guide's synthesis</span>
- **Aha moment.** The first point at which a new user feels the product's value, such as a first successful ride or first message received. Finding it, then shortening the path to it, is the core of onboarding work. <span class="badge synthesis">Guide's synthesis</span> See [Activation](#r4-metrics-and-formulas~activation).
- **App critique.** A structured review of an existing app that looks at users, goals, strengths, problems and improvements.[^17] See [App critique scorecard](#r1-discovery-and-design-frameworks~app-critique-scorecard).
- **Brainwriting.** Each person writes ideas silently on paper, then passes the sheet on for others to build on. It stops loud voices from steering the room.[^80] See [Ideation and KJ method](#r1-discovery-and-design-frameworks~ideation-and-kj-method).
- **BUS framework.** Business, User, Solutions: a short alternative to CIRCLES that flexes for improve and strategy questions and sounds less recited.[^81] See [BUS framework](#r1-discovery-and-design-frameworks~bus-framework).
- **Call to action (CTA).** The button or link that asks the user to take the next step, like "Book consult". One clear primary CTA per screen is a common rule. <span class="badge synthesis">Guide's synthesis</span>
- **Card sorting.** A research method where users group labelled cards into categories, used to design menus and information architecture. <span class="badge synthesis">Guide's synthesis</span> See [User research methods](#r1-discovery-and-design-frameworks~user-research-methods).
- **Cognitive load.** The mental effort a screen demands. Fewer choices, plain words and clear grouping lower it, which matters most for first-time and low-literacy users. <span class="badge synthesis">Guide's synthesis</span>
- **Concierge MVP.** You deliver the service by hand to a few customers to learn what they value before you automate anything. <span class="badge synthesis">Guide's synthesis</span> See [MVP types](#r1-discovery-and-design-frameworks~mvp-types).
- **Consistency and standards.** The heuristic that the same word or pattern should mean the same thing everywhere, so users do not relearn. "Add to cart" and "add to basket" should not both appear.[^82] See [Usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics).
- **Crazy 8s.** A timed sketching drill: fold a sheet into eight panels and draw eight ideas in eight minutes, so you push past the first obvious one.[^80] See [Design sprint](#r1-discovery-and-design-frameworks~design-sprint).
- **Dark pattern.** A design that tricks users into doing something they did not intend, such as hidden unsubscribe options, fake urgency or pre-ticked add-ons. Interviewers like candidates who refuse to build them and offer an honest alternative. <span class="badge synthesis">Guide's synthesis</span>
- **Default effect.** People tend to keep whatever is pre-selected. Defaults are powerful and ethically loaded; set them for the user's benefit. <span class="badge synthesis">Guide's synthesis</span>
- **Design sprint.** A five-day structured process to go from problem to tested prototype with a small team. <span class="badge synthesis">Guide's synthesis</span> See [Design sprint](#r1-discovery-and-design-frameworks~design-sprint).
- **Design system.** A shared library of components, rules and guidelines (colours, type, spacing, buttons) that keeps a product consistent and speeds up design and build. <span class="badge synthesis">Guide's synthesis</span>
- **Design thinking.** A five-stage approach: empathise, define, ideate, prototype, test.[^83] See [Design thinking](#r1-discovery-and-design-frameworks~design-thinking).
- **Diverge and converge.** Ideation first widens with many unjudged ideas (brainstorming, brainwriting, SCAMPER, Crazy 8s), then narrows with dot voting, impact and effort matrices or feasibility, viability and desirability checks. It is the second diamond in plain words.[^80] See [Double Diamond](#r1-discovery-and-design-frameworks~double-diamond).
- **Dot voting.** Each person gets a few stickers or votes to place on the ideas they like best. It is a quick way to converge before you score the shortlist properly.[^80] See [Ideation and KJ method](#r1-discovery-and-design-frameworks~ideation-and-kj-method).
- **Double Diamond.** A model with two rounds of widening and narrowing: first to find the right problem, then to find the right solution. <span class="badge synthesis">Guide's synthesis</span> See [Double Diamond](#r1-discovery-and-design-frameworks~double-diamond).
- **Empathy map.** A one-page map of what a user says, thinks, does and feels, used to build a shared picture of them. <span class="badge synthesis">Guide's synthesis</span> See [Empathy map](#r1-discovery-and-design-frameworks~empathy-map).
- **Empty state.** What a screen shows when there is no content yet, such as a new user's empty order list. A good empty state explains and offers the next action instead of leaving blank space. <span class="badge synthesis">Guide's synthesis</span>
- **Error state.** What the user sees when something fails. Good error messages say what happened, why, and what to do next; "Payment failed" with no guidance is the classic weak example.[^82] See [Usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics).
- **Fake door test.** Show the button, page or ad for a feature that does not exist yet and count the clicks, to measure demand before building. Also called a smoke test in lean startup circles, which is a different thing from a QA smoke test. <span class="badge synthesis">Guide's synthesis</span> See [MVP types](#r1-discovery-and-design-frameworks~mvp-types).
- **First-time user experience (FTUE).** What a new user meets from first open to first value: sign-up, permissions, tutorial, first task. A clunky FTUE shows up as low activation.[^84][^85] See [Activation](#r4-metrics-and-formulas~activation).
- **Fitts's law.** The time to reach a target depends on its size and distance, so important buttons should be large and within thumb reach. <span class="badge synthesis">Guide's synthesis</span>
- **Fogg Behavior Model.** A behaviour happens when motivation, ability and a prompt arrive together. If a funnel step fails, ask which of the three is missing.[^86] See [Fogg behavior model](#r1-discovery-and-design-frameworks~fogg-behavior-model).
- **Forces of progress.** Four forces decide whether a customer switches: push of the current situation, pull of the new idea, anxiety about the new and habit of the present. Push plus pull must beat anxiety plus habit. Features rarely fix anxiety; guarantees, proof and onboarding do.[^87][^88] See [Forces of progress](#r1-discovery-and-design-frameworks~forces-of-progress).
- **Foundation Sprint.** Jake Knapp and John Zeratsky's short format that fixes the strategy (who, what, why you win) before a design sprint tests the idea.[^89] See [Foundation Sprint](#r1-discovery-and-design-frameworks~foundation-sprint).
- **Friction.** Anything that makes a user's path slower, harder or more confusing: extra fields, unclear copy, slow load. Reducing friction on the key path is the usual first lever for conversion. <span class="badge synthesis">Guide's synthesis</span> See [Fogg behavior model](#r1-discovery-and-design-frameworks~fogg-behavior-model).
- **Heuristic evaluation.** A usability review in which experts check a design against a list of rules of thumb, such as Nielsen's ten heuristics, instead of testing with users.[^82] See [Usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics) and [Heuristic evaluation and severity](#r1-discovery-and-design-frameworks~heuristic-evaluation-and-severity).
- **Heuristic severity rating.** A 0 to 4 score for each usability problem a heuristic review finds, so you fix the worst first. Three to five evaluators, working in two passes, usually find most problems.[^90][^91] See [Heuristic evaluation and severity](#r1-discovery-and-design-frameworks~heuristic-evaluation-and-severity).
- **Hick's law.** Decision time rises with the number of choices, so fewer visible options speed users up. <span class="badge synthesis">Guide's synthesis</span>
- **High-fidelity and low-fidelity.** Low-fidelity designs (sketches, grey boxes) test structure cheaply; high-fidelity designs (full visuals) test look and feel. Start low.[^80] See [Wireframe vs prototype](#r1-discovery-and-design-frameworks~wireframe-vs-prototype).
- **Information architecture.** How content and features are grouped, labelled and connected so users can find things. Menu design problems are often information architecture problems. <span class="badge synthesis">Guide's synthesis</span>
- **Loading state.** What a screen shows while it waits for data, such as a spinner or skeleton screen. It affects how fast the product feels, which can matter more than actual speed. <span class="badge synthesis">Guide's synthesis</span>
- **Mental model.** A user's belief about how a system works. Match it, or users will make errors; "match between system and real world" is one of Nielsen's heuristics.[^82] See [Usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics).
- **Microcopy.** The small pieces of text in an interface: button labels, hints, error messages. Words shape conversion more than most visuals do. <span class="badge synthesis">Guide's synthesis</span>
- **Mockup.** A static visual design of a screen, more polished than a wireframe but not clickable. <span class="badge synthesis">Guide's synthesis</span> See [Wireframe vs prototype](#r1-discovery-and-design-frameworks~wireframe-vs-prototype).
- **Mom Test.** Rob Fitzpatrick's rules for customer interviews: ask about their past behaviour and real problems, not whether they like your idea, because friendly people will lie to be kind.[^92] See [Mom Test interviewing](#r1-discovery-and-design-frameworks~mom-test-interviewing).
- **Nielsen's ten heuristics.** A well-known checklist for usability reviews: visibility of system status, match with the real world, user control, consistency, error prevention, recognition over recall, flexibility, minimalist design, error recovery, and help.[^82] See [Usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics).
- **Nudge.** A small design change that steers behaviour without removing choice, like a default or a reminder. Use it for the user's goal, not against it. <span class="badge synthesis">Guide's synthesis</span> See [Fogg behavior model](#r1-discovery-and-design-frameworks~fogg-behavior-model).
- **Onboarding.** The first-time flow that takes a new user from sign-up to their first real value. Distinguish it from activation: onboarding is the steps, activation is the moment value is delivered.[^93]
- **Pains and gains.** In the value proposition canvas, the pains are what frustrates the customer and the gains are what they hope for (functional, social, emotional or cost-saving). Fit means each one is answered by a pain reliever or gain creator.[^50] See [Pains and gains](#r1-discovery-and-design-frameworks~pains-and-gains).
- **Persona types.** Primary (the main target), secondary (a minor user with some extra needs), supplemental (needs met by combining others), customer (the buyer, who may not be the user), served (indirectly affected) and negative (explicitly not your user).[^80] See [Personas and segments](#r1-discovery-and-design-frameworks~personas-and-segments).
- **Progressive disclosure.** Showing only what is needed now and revealing more on demand, to keep screens simple. <span class="badge synthesis">Guide's synthesis</span>
- **Prototype.** A rough model you can try that lets you learn before building fully, from paper to clickable screens in a tool such as Figma or Adobe XD. Fidelity should match the question: low to test structure, high to test look and feel.[^94][^80] See [Wireframe vs prototype](#r1-discovery-and-design-frameworks~wireframe-vs-prototype).
- **Rams ten principles.** Dieter Rams's list of good design: innovative, useful, aesthetic, understandable, unobtrusive, honest, long-lasting, thorough to the last detail, environmentally friendly and as little design as possible. Lewis Lin suggests citing innovation, utility, ease of use and honesty in a critique.[^95] See [Rams design scorecard](#r1-discovery-and-design-frameworks~rams-design-scorecard).
- **Recognition over recall.** The heuristic that users should see options instead of remembering them, as in autocomplete and recent searches.[^82] See [Usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics).
- **Responsive design.** A layout that adapts to different screen sizes so one page works on phone, tablet and desktop. <span class="badge synthesis">Guide's synthesis</span>
- **Reversal method.** An idea-listing trick: flip the situation and ask what changes. If buyers cannot visit the dealership, the dealership goes to the buyers.[^96] See [CIRCLES](#r1-discovery-and-design-frameworks~circles).
- **SCAMPER.** A checklist of prompts for new ideas: Substitute, Combine, Adapt, Modify, Put to another use, Eliminate, Reverse. The ConceptBook lists it on its framework sheet.[^3] <span class="badge synthesis">Guide's synthesis</span> See [Ideation and KJ method](#r1-discovery-and-design-frameworks~ideation-and-kj-method).
- **Story-based interviewing.** Teresa Torres's method: ask the customer to tell a specific recent story ("walk me through the last time you...") instead of asking what they usually do or would do.[^97] See [User research methods](#r1-discovery-and-design-frameworks~user-research-methods).
- **Usability testing.** Watching real users try tasks on a product or prototype to find where they struggle. A handful of users often reveals the main problems.[^82] See [User research methods](#r1-discovery-and-design-frameworks~user-research-methods).
- **User flow.** The path a user takes through screens to complete a task, drawn as boxes and arrows. Drawing the flow is the fastest way to find where users drop. <span class="badge synthesis">Guide's synthesis</span> See [Critical user journey](#r1-discovery-and-design-frameworks~critical-user-journey).
- **User journey map.** A map of a user's steps, thoughts and emotions across a whole experience, including moments outside the app.[^98] See [User journey map](#r1-discovery-and-design-frameworks~user-journey-map).
- **User research methods.** The usual order in IIMA: secondary research first, then ethnography, focus groups, diary studies, cultural probes, surveys, interviews and expert consultations. Mix methods; no single one gives the full picture.[^79] See [User research methods](#r1-discovery-and-design-frameworks~user-research-methods).
- **User story map.** A map that lays out the customer journey left to right and slices releases across it, so you ship a thin, usable path first. John Cutler's plain version: build a slice across the journey, not a layer of one part.[^99] See [Story map](#r1-discovery-and-design-frameworks~story-map).
- **UX and UI.** UX (user experience) is the whole experience of getting a task done; UI (user interface) is the visible layer of screens and controls. A good UI can hide a poor UX, but not for long.[^100]
- **Wireframe.** A plain black and white layout sketch showing where elements sit, not how they look. Quick tools include Balsamiq and Figma. Compare with a prototype, which you can click.[^94] See [Wireframe vs prototype](#r1-discovery-and-design-frameworks~wireframe-vs-prototype).
- **Wizard of Oz test.** The product looks automated to the user, but a person does the work behind the screen. It tests whether the experience is wanted before the technology exists. <span class="badge synthesis">Guide's synthesis</span> See [MVP types](#r1-discovery-and-design-frameworks~mvp-types).
- **Zero UI.** Interfaces that work through voice, gesture, sensors or automation instead of screens. Expect it in smart speaker and wearable design questions.[^16]

## Data and analytics

- **Absolute and relative change.** Absolute change is the difference in points (conversion moved from 4% to 5%, up 1 point); relative change is the proportion (up 25%). Mixing them up is a common slip, so say both. <span class="badge synthesis">Guide's synthesis</span> See [A/B result readout](#r4-metrics-and-formulas~a-b-result-readout).
- **A/B test.** A controlled experiment that splits users at random into a control (A) and a variant (B) and compares one metric. Always name the hypothesis, the primary metric, a counter-metric and the sample size before you start.[^101][^45] See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Activation.** The first moment a new user gets real value, defined by an observable action that predicts retention, such as a first successful ride. Validate your definition against later retention.[^93] See [Activation](#r4-metrics-and-formulas~activation).
- **ARPPU and ARPDAU.** Average revenue per paying user, and per daily active user. Games and subscription apps use them to separate how many people pay from how much each pays. <span class="badge synthesis">Guide's synthesis</span> See [Revenue metrics](#r4-metrics-and-formulas~revenue-metrics).
- **ARPU.** Average revenue per user: revenue divided by users in a period. It shows monetisation depth, but watch whether the denominator is all users or paying users.[^102][^103] See [Revenue metrics](#r4-metrics-and-formulas~revenue-metrics).
- **Attribution.** Deciding which channel, campaign or touch gets credit for a conversion. Last-click, first-click and multi-touch models give different answers, so name the model when quoting channel results. <span class="badge synthesis">Guide's synthesis</span>
- **Average, median and percentile.** The average is pulled by extremes; the median is the middle value; a percentile (p95) is the value under which 95 percent of cases fall. Delivery times and app load times are better read with medians and p95 than averages. <span class="badge synthesis">Guide's synthesis</span>
- **Bookings, billings and revenue.** Bookings are contracts signed, billings are invoices sent, and revenue is what you recognise as the service is delivered. A SaaS company can have strong bookings and weak revenue this quarter. <span class="badge synthesis">Guide's synthesis</span> See [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Bounce rate.** The share of visits that view one page or screen and leave. High bounce may mean wrong traffic or a poor first view.[^104] See [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).
- **CAC.** Customer acquisition cost: marketing and sales spend in a period divided by new customers won in it. Compare it with lifetime value and with how fast it pays back.[^105][^104] See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **Cart abandonment rate.** The share of carts started that never become orders. A high rate usually traces to product-page quality, trust, checkout friction or weak recommendations.[^106] See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).
- **Churn.** The share of users or revenue lost in a period, the inverse of retention. Ask whether it is voluntary (chose to leave) or involuntary (payment failed).[^105][^104] See [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts) and [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Cohort.** A group of users who share a starting point, such as signup week, tracked together over time. Cohorts stop new users from hiding old users' decay.[^93] See [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts).
- **Compound monthly growth rate (CMGR).** The steady monthly growth rate that would take a metric from its starting value to its ending value over the months between: (end / start) raised to 1/months, minus one. It smooths lumpy months. <span class="badge synthesis">Guide's synthesis</span>
- **Confidence interval.** A range that the true value probably lies in, given the data. A wide interval means you do not know much yet, even if the average looks good. <span class="badge synthesis">Guide's synthesis</span> See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Control group.** The set of users who do not receive the change in an experiment, used as the baseline.[^101] See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Controllable input metric.** A number the team can move directly and that reliably drives the output you care about. At Amazon the count of detail pages added did not lift sales, so the input became the share of page views for items in stock and ready for fast shipping.[^107] See [Controllable input metrics](#r4-metrics-and-formulas~controllable-input-metrics) and [Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics).
- **Conversion rate.** The share of users at one step who complete the next: paying customers divided by trial users, or orders divided by sessions. Always state the numerator, denominator and window.[^104] See [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).
- **Correlation and causation.** Two measures moving together does not mean one causes the other. Only a randomised test, or very careful reasoning, supports a causal claim. <span class="badge synthesis">Guide's synthesis</span>
- **CUPED.** A way to run an experiment faster with the same traffic: use each user's behaviour before the test to remove noise from the comparison. It helps least for brand-new users who have no history.[^108] See [CUPED](#r4-metrics-and-formulas~cuped).
- **Current user retention rate (CURR).** The share of this period's existing active users who were active in the last period too. Duolingo's team treats it as the strongest lever on daily users, by their account.[^109] See [Growth accounting](#r3-strategy-growth-and-pricing-frameworks~growth-accounting).
- **Dashboard.** A screen of live metrics for monitoring. Dashboards disagree when definitions, windows or user filters differ, so the PM owns the metric definitions.[^110] See [CXO dashboard](#r4-metrics-and-formulas~cxo-dashboard).
- **DAU, WAU and MAU.** Daily, weekly and monthly active users: distinct users who did a qualifying action in that window. Define "active" by a meaningful action, not just opening the app.[^104] See [Engagement metrics](#r4-metrics-and-formulas~engagement-metrics).
- **Dimension.** An attribute used to slice a metric, such as city, device or acquisition channel. A metric is a number; a dimension says "by what". <span class="badge synthesis">Guide's synthesis</span>
- **Event.** A recorded user action, such as order_placed, with a time and a user ID. Event names are usually past tense and in object_action form; the PM owns the tracking spec.[^110]
- **False positive risk.** The chance that a "significant" result is actually false. It depends on how often your ideas truly work: when most do not, many significant results are flukes.[^111] See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Feature adoption rate.** The share of eligible users who use a feature at least once in a window, often split into first-time use and repeat use. <span class="badge synthesis">Guide's synthesis</span> See [Engagement metrics](#r4-metrics-and-formulas~engagement-metrics).
- **Fill rate.** The share of orders fulfilled without a stockout. Some teams count it per item and some per order, so say which.[^112] See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).
- **Five Whys.** Ask "why" about five times to move from a symptom to a root cause you can act on. Use it in teardowns and RCA, but check each answer with data.[^113][^114] See [Five Whys](#r4-metrics-and-formulas~five-whys).
- **Funnel.** A sequence of steps toward a goal with the share of users who reach each one. Read percent drop, absolute loss and stage together, and keep first-time and repeat users apart.[^93] See [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).
- **Goodhart's law.** When a measure becomes a target, people optimise the number and it stops measuring what you wanted. It is the reason every success metric needs a counter-metric.[^115] See [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics).
- **Growth accounting.** A split of change in active users into new plus resurrected minus churned users. It tells you whether a move in daily users came from acquisition, win-backs or leaks.[^116] See [Growth accounting](#r3-strategy-growth-and-pricing-frameworks~growth-accounting).
- **Guardrail metric.** A metric you watch to make sure a change does not damage something important, such as uninstalls while pushing notifications. Also called a counter-metric.[^117][^13] See [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics).
- **Hierarchy of engagement.** Sarah Tavel's three levels: the core action that shows a user got the utility, retention where use makes the product better over time, and self-perpetuation through network effects and loops.[^118] See [Hierarchy of engagement](#r3-strategy-growth-and-pricing-frameworks~hierarchy-of-engagement).
- **Holdout group.** A slice of users deliberately kept on the old experience for a long time to measure the cumulative effect of many changes or of a whole programme. <span class="badge synthesis">Guide's synthesis</span> See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Input and output metrics.** An output metric is the result you want (revenue); an input metric is a lever the team controls that drives it (listings added, delivery speed). Teams are measured on outputs but steer by inputs.[^107] See [Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics).
- **Instrumentation.** Adding tracking to a product so events and properties are captured. You can add an event next week; you cannot recover a property for last week.[^110]
- **Leading and lagging metrics.** A leading metric moves early and predicts results (week-one repeat rate); a lagging metric confirms results later (quarterly revenue). Teams steer by leading metrics and report lagging ones. <span class="badge synthesis">Guide's synthesis</span> See [Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics).
- **Lift.** The relative gain of the variant over control in an experiment, such as a 5 percent lift in conversion. State the baseline so people can see what it is 5 percent of. <span class="badge synthesis">Guide's synthesis</span> See [A/B result readout](#r4-metrics-and-formulas~a-b-result-readout).
- **LTV or CLV.** Customer lifetime value: the revenue or margin a customer brings over their whole relationship, often estimated as revenue per period divided by churn. Prefer a margin-based figure over revenue when you can.[^105][^104] See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **Metric tree.** A diagram that splits a top metric into its drivers (orders = users x frequency x conversion) so you can see where a change came from. It is the working tool of root cause questions. <span class="badge synthesis">Guide's synthesis</span> See [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).
- **Minimum detectable effect (MDE).** The smallest change an experiment is designed to reliably detect. Smaller effects need more users, so MDE, traffic and test duration are linked. <span class="badge synthesis">Guide's synthesis</span> See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Mix shift.** A change in the overall number caused by a change in the make-up of the group, not by any single segment changing. It is a common hidden cause in metric-drop questions.[^93] See [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).
- **N-day, unbounded and bracket retention.** N-day retention counts users active on exactly day N; unbounded retention counts users active on day N or any day after; bracket retention counts users active within a window such as days 8 to 14. Name which one you mean. <span class="badge synthesis">Guide's synthesis</span> See [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts).
- **Novelty effect.** A temporary lift or drop in a test because users react to something new, which fades. Run tests long enough to see past it. <span class="badge synthesis">Guide's synthesis</span> See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Overall evaluation criterion (OEC).** The one measure, or one weighted blend, that states what an experiment is trying to improve. It should be measurable inside the test and believed to drive long-term value. Revenue alone is the wrong answer.[^119] See [OEC and Twyman's law](#r4-metrics-and-formulas~oec-and-twyman-s-law).
- **Peeking.** Checking a live test's p-value repeatedly and stopping when it looks good. It inflates false positives, so fix the sample size or use a method built for sequential looks.[^120] See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Percent point and basis point.** A percentage point is a one-unit change in a percentage; a basis point is one hundredth of a percentage point. Finance and fintech interviewers use basis points for rates and margins.[^121] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Perfect order rate.** The share of orders delivered on time, complete and undamaged. IIMA lists the metric without a formula, so this one is the standard reading.[^122] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).
- **PMF survey score.** The share of surveyed users who say they would be "very disappointed" if they could no longer use the product. Sean Ellis saw companies below roughly 40 percent struggle to grow. Survey people who used the product at least twice recently, once each.[^41] See [PMF survey score](#r4-metrics-and-formulas~pmf-survey-score).
- **Power.** The probability that a test detects a real effect of the size you care about. Low power gives inconclusive tests. <span class="badge synthesis">Guide's synthesis</span> See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Primary metric.** The one measure that decides whether a test or launch succeeded, chosen before the test.[^13] See [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics).
- **Property.** Extra detail attached to an event, such as amount, city or payment method. Properties let you answer follow-up questions without new tracking.[^110]
- **Proxy metric.** A measurable stand-in for an outcome you cannot see quickly, such as day-14 retention for lifetime value. A good proxy is tied to the outcome by evidence, not just by hope. <span class="badge synthesis">Guide's synthesis</span> See [Proxy metrics](#r4-metrics-and-formulas~proxy-metrics).
- **p-value.** The probability of seeing a result at least as extreme as yours if there were truly no effect. A small p-value means the data would be surprising under "no effect"; it does not give the probability the variant is better. <span class="badge synthesis">Guide's synthesis</span> See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Retention.** The share of users who come back after a period, often shown as D1, D7 and D30 curves. A curve that flattens at a non-zero level suggests product-market fit.[^104][^110] See [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts).
- **Sample ratio mismatch (SRM).** The actual split of users between control and variant differs from the planned split by more than chance would allow. It points to a bug in assignment or logging, so check for it before reading any result and do not trust a test that has it.[^123] See [OEC and Twyman's law](#r4-metrics-and-formulas~oec-and-twyman-s-law).
- **Seasonality.** A recurring calendar swing in a metric (a festival week, month-end salary day) that has nothing to do with a product change. Compare with the same period last year before you call a drop real.[^124][^125] See [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).
- **Segmentation.** Cutting users into groups by behaviour, source or profile to find differences hidden in the average.[^93]
- **Sell-through rate.** The share of stock received that is sold in a period. Low sell-through means overbuying or poor demand; very high means stockouts. <span class="badge synthesis">Guide's synthesis</span> See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).
- **Simpson's paradox.** A trend that appears in every subgroup can reverse when the groups are combined, because the group sizes differ. Warn about it when an overall rate and its segment rates seem to disagree. <span class="badge synthesis">Guide's synthesis</span>
- **SQL.** Structured Query Language, used to ask questions of relational databases (select, filter, group, join). A PM does not need to write complex queries, but should read a simple one and know what a join does.[^126] See [Databases and SQL](#r6-technical-and-ai-fundamentals~databases-and-sql).
- **Statistical significance.** A result unlikely to be due to chance alone, usually judged at a pre-set threshold such as 5 percent. Significant does not mean important; check effect size too.[^13] See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Stickiness.** The ratio of daily to monthly active users (DAU divided by MAU), showing how often people who use the product come back.[^104] See [Engagement metrics](#r4-metrics-and-formulas~engagement-metrics).
- **Surrogate metric trap.** A feature-level metric that moves without moving the business: in a Microsoft Office test, clicks fell by almost two-thirds while revenue did not fall. Check that a proxy really predicts the outcome you care about.[^127] See [Proxy metrics](#r4-metrics-and-formulas~proxy-metrics).
- **Survivorship bias.** Drawing conclusions only from those who remain, ignoring those who dropped out. Looking only at retained users' behaviour overstates what drives retention. <span class="badge synthesis">Guide's synthesis</span>
- **Time to value (TTV).** How long a new user takes to reach the first moment of value. Shorter is better, and it is a core activation measure for developer tools.[^128] See [Activation](#r4-metrics-and-formulas~activation).
- **Twyman's law.** If a result looks too good to be true, it probably is. Investigate before you celebrate: a normal movement is under 1 percent, and a 10 percent jump deserves a hold and a bug hunt.[^129][^127] See [OEC and Twyman's law](#r4-metrics-and-formulas~oec-and-twyman-s-law).
- **Type I and type II errors.** A type I error is a false positive (you ship a change that did nothing); a type II is a false negative (you miss a real gain). Tests trade one for the other. <span class="badge synthesis">Guide's synthesis</span> See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).
- **Utilisation.** How much of the available capacity is used, such as dark-store orders per hour or the share of a driver's time spent carrying passengers. Expanding into thin areas dilutes it.[^130][^131] See [Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics).
- **Vanity and actionable metrics.** Vanity metrics (registered users, downloads, page views) look good but do not guide decisions; actionable ones (weekly actives doing the core action, D7 retention by signup week) change what you do.[^110] See [Vanity metric test](#r4-metrics-and-formulas~vanity-metric-test).
- **Vanity metric test.** John Cutler's idea: a vanity metric makes you feel good but does not help you decide or learn. Check it by asking whether the team knows why it is tracked, how it is calculated, what action each threshold triggers and whether it is shown with its guardrails.[^115] See [Vanity metric test](#r4-metrics-and-formulas~vanity-metric-test).
- **Variant.** The changed version in an experiment, compared with control.[^101] See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).

## Growth and marketing

- **Account-based marketing (ABM).** A B2B approach that treats a named list of target accounts as markets of one, with tailored outreach from marketing and sales together. It fits enterprise products with few, large buyers. <span class="badge synthesis">Guide's synthesis</span>
- **App store optimisation (ASO).** Improving a listing's title, keywords, icon, screenshots and ratings so more people find and install the app from search and browse. For app-first products it is the equivalent of SEO. <span class="badge synthesis">Guide's synthesis</span>
- **Atomic network.** The smallest group that keeps itself going: a few people for calls, five to ten for workplace chat, roughly 500 on a campus for dating. Win one, then copy it.[^132] See [Cold start and atomic network](#r3-strategy-growth-and-pricing-frameworks~cold-start-and-atomic-network).
- **B2B growth phases.** The ConceptBook splits B2B work into the first 10 customers, 10 to 100, and 100 plus, with a different share of long-term roadmap in each. The numbers come from an image page and are provisional.[^133] See [B2B growth phases](#r3-strategy-growth-and-pricing-frameworks~b2b-growth-phases).
- **Bottom-up adoption.** Individual users or small teams adopt a tool first, often on a free tier, and use spreads to a team and then a company purchase. Typical of developer tools.[^134] See [Product-led acquisition](#r3-strategy-growth-and-pricing-frameworks~product-led-acquisition).
- **Brand lift.** A survey comparison of people who saw a campaign with a matched group who did not, on awareness, recall and intent. The gap is the lift; a matched control is what makes it credible.[^135] See [Brand lift study](#r4-metrics-and-formulas~brand-lift-study).
- **CAC payback.** The months of gross margin from a customer needed to recover what it cost to acquire them: CAC divided by monthly gross margin per customer. Short paybacks let you spend faster.[^136] See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **Category design.** Christopher Lochhead's idea of creating a new category, not competing in an old one: reframe the problem so you are the only answer. Gojo sold "wash hands without a disgusting bar soap", not a soap feature list.[^137] See [Category design](#r3-strategy-growth-and-pricing-frameworks~category-design).
- **Channel.** A route to reach users, such as search, paid social, partnerships, referrals, creators, app stores or direct sales. Run one at a time and judge it on cost per activated user.[^136] See [GTM plan](#r3-strategy-growth-and-pricing-frameworks~gtm-plan).
- **Click-through rate (CTR).** Clicks divided by impressions for an ad, email or notification. A high CTR with poor conversion often means the promise did not match the landing page. <span class="badge synthesis">Guide's synthesis</span>
- **Cold start problem.** A product that is useless until enough people use it, so people do not come. Launch with subsidies, supply seeding or value for a single user, and expect cash burn until you reach critical mass.[^138][^132] See [Cold start and atomic network](#r3-strategy-growth-and-pricing-frameworks~cold-start-and-atomic-network).
- **Community-led growth.** Growth driven by a group of users who help each other, create content and bring in new members, as in developer forums or creator groups.[^136] See [GTM motions PLG and SLG](#r3-strategy-growth-and-pricing-frameworks~gtm-motions-plg-and-slg).
- **Cost per click, mille, action and install (CPC, CPM, CPA, CPI).** Standard ad prices: per click, per thousand impressions, per desired action and per app install. Judge channels by the cost of the action that matters, which is usually activation, not install.[^139]
- **Cross-sell and upsell.** Cross-sell offers a related product; upsell offers a higher tier of the same product. Both raise revenue per customer if the offer fits the need. <span class="badge synthesis">Guide's synthesis</span>
- **CSAT.** Customer satisfaction score: the share of customers rating an interaction as satisfied, usually from a one-to-five question right after a support contact or purchase.[^140]
- **Customer funnel.** The stages from awareness to consideration to purchase to loyalty. Marketing shapes the top; product shapes the middle and bottom.[^135] See [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).
- **Developer experience (DX).** How good a product is for developers to adopt and use: documentation, command-line tool, API, sandbox and community.[^141][^142]
- **Effective CPM (eCPM).** The revenue or cost per thousand impressions after converting any pricing model. From a cost-per-click buy: CPC x CTR x 1,000.[^139] <span class="badge synthesis">Guide's synthesis</span>
- **Flywheel.** A self-reinforcing cycle where each part feeds the next, such as more sellers, more choice, more buyers, more sellers. Different from a funnel, which only drains. <span class="badge synthesis">Guide's synthesis</span> See [Flywheel](#r3-strategy-growth-and-pricing-frameworks~flywheel).
- **Four Fits.** Brian Balfour's check that growth at scale needs four things to fit together: market with product, product with channel, channel with business model, and model with market. They interact, so revisit them as one set.[^143] See [Four Fits](#r3-strategy-growth-and-pricing-frameworks~four-fits).
- **Freemium.** A model with a free tier that attracts users and a paid tier with extra features or limits. The core design question is what is free versus paid.[^103] See [Freemium and tiers](#r3-strategy-growth-and-pricing-frameworks~freemium-and-tiers).
- **Free-to-paid conversion.** The share of free users or accounts that become paying within a set window. Trials usually convert better than permanent free tiers.[^144] See [Free-to-paid conversion](#r3-strategy-growth-and-pricing-frameworks~free-to-paid-conversion).
- **Go-to-market (GTM) strategy.** A plan for reaching a new customer group: whom you target, the message, the channels, pricing and targets.[^145] See [GTM plan](#r3-strategy-growth-and-pricing-frameworks~gtm-plan).
- **Growth hacking.** Rapid experiments across the funnel to find cheap ways to grow. Talk about the experiment discipline, not tricks. <span class="badge synthesis">Guide's synthesis</span>
- **Growth loop.** A cycle in which the output of one user's actions becomes the input that brings in the next user, for example a shared link that leads a new user to share again. It is part of the product, not marketing.[^136] See [Growth loops](#r3-strategy-growth-and-pricing-frameworks~growth-loops).
- **Happiness loop.** A loop that rewards good sellers and pushes out bad ones, through search ranking and reputation, so quality rises as the marketplace grows. Supplier churn can be healthy here.[^146] See [Happiness loops and tipping](#r3-strategy-growth-and-pricing-frameworks~happiness-loops-and-tipping).
- **Ideal customer profile (ICP).** A description of the customer who gets the most value from your product and gives you the most value back, used to focus sales and marketing.[^147] See [GTM plan](#r3-strategy-growth-and-pricing-frameworks~gtm-plan).
- **Inbound and outbound.** Inbound draws buyers through content, search and word of mouth; outbound reaches out directly through ads, calls and emails.[^148]
- **Incrementality.** The extra result caused by a campaign, offer or channel, beyond what would have happened anyway. A holdout group, kept from seeing the campaign, is the clean way to measure it.[^149] <span class="badge synthesis">Guide's synthesis</span> See [Referral economics](#r3-strategy-growth-and-pricing-frameworks~referral-economics).
- **Kindle and fire.** Casey Winters's split of growth work. Kindle is non-scalable hacks the founders do by hand to get the first users. Fire is the scalable engine (content, sales, viral loops, paid) that kindle exists to open up.[^150] See [Kindle and fire strategies](#r3-strategy-growth-and-pricing-frameworks~kindle-and-fire-strategies).
- **Land and expand.** Win a small first deal in one team, then grow usage and seats inside the same customer. It is the standard B2B product-led path. <span class="badge synthesis">Guide's synthesis</span> See [GTM motions PLG and SLG](#r3-strategy-growth-and-pricing-frameworks~gtm-motions-plg-and-slg).
- **Lead, MQL and SQL.** A lead is a possible customer; a marketing qualified lead (MQL) fits marketing's criteria; a sales qualified lead (SQL) is accepted by sales as worth pursuing. Do not confuse this SQL with the query language. <span class="badge synthesis">Guide's synthesis</span>
- **Lifecycle marketing.** Messages and offers timed to where a user is in their relationship with the product: new, active, at risk, lapsed. <span class="badge synthesis">Guide's synthesis</span>
- **Loyalty programme.** Rewards for repeat use, such as points or tiers. It works if rewards reinforce the behaviour you want and are funded by the extra margin they create. <span class="badge synthesis">Guide's synthesis</span>
- **Net promoter score (NPS).** Loyalty score from the question "how likely are you to recommend us": percentage of promoters (9 and 10) minus percentage of detractors (0 to 6). It is a lagging measure and says little about why.[^104]
- **Owned, earned and paid media.** Owned is your own channels (app, site, email); earned is attention you get from others (press, shares); paid is bought. Lean on owned and earned before paid.[^136]
- **Packaging.** How features and limits are grouped into tiers and add-ons. A good-better-best ladder with a target mix is the standard shape.[^151] See [Value metric and packaging](#r3-strategy-growth-and-pricing-frameworks~value-metric-and-packaging).
- **Performance marketing.** Paid marketing bought on measurable actions (clicks, installs, orders) and tuned using return data.[^139]
- **Positioning.** How you place the product in a customer's mind: for whom, against which alternative and for what unique value. A sharp position excludes most people.[^136] See [Positioning](#r3-strategy-growth-and-pricing-frameworks~positioning).
- **Product-led acquisition.** Using the product brings in new users, as when a PayPal payment pulls the recipient into the product. Different from PLG, which is about self-serve activation and monetisation.[^152] See [Product-led acquisition](#r3-strategy-growth-and-pricing-frameworks~product-led-acquisition).
- **Product-led growth (PLG).** A go-to-market in which the product itself wins, converts and expands users through free trials, self-serve and virality, with little or no sales team. Examples: Slack, Notion, Calendly.[^145][^153] See [GTM motions PLG and SLG](#r3-strategy-growth-and-pricing-frameworks~gtm-motions-plg-and-slg).
- **Product-led sales (PLS).** Usage converts into larger deals: the product owns the pipeline and sales steps in when an account shows buying signals. Elena Verna contrasts it with pure self-serve PLG, which in her view tops out at small deal sizes.[^154] See [GTM motions PLG and SLG](#r3-strategy-growth-and-pricing-frameworks~gtm-motions-plg-and-slg).
- **Product marketing.** The function that decides positioning, messaging and launch plans and arms sales with them. PMs work with it closely at every launch. <span class="badge synthesis">Guide's synthesis</span>
- **Proof of concept (POC) trial.** A guided trial an enterprise buyer runs before purchase, with success metrics agreed in advance, to test security, integration and value.[^84][^134] See [B2B growth phases](#r3-strategy-growth-and-pricing-frameworks~b2b-growth-phases).
- **REAN.** Reach, Engage, Activate, Nurture: a marketing funnel from awareness to relationship. Set a measurable target for each stage, such as visitors, deeper clicks, tracked actions and repeat orders.[^155]
- **Referral.** Existing users bringing in new ones, often rewarded on both sides. Track invites sent, joins from invites and the referred user's retention.[^156] See [Referral economics](#r3-strategy-growth-and-pricing-frameworks~referral-economics).
- **Referral economics.** A referral scheme works when the lifetime margin of a referred user beats the reward you pay. Check how many referred users would have come anyway; only the extra ones count.[^149] <span class="badge synthesis">Guide's synthesis</span> See [Referral economics](#r3-strategy-growth-and-pricing-frameworks~referral-economics).
- **Retail media.** Ads sold to brands inside a shopping or food app, such as sponsored listings and search ads. It lifts margin, but cluttered placements cut conversion.[^112][^157]
- **Retargeting.** Showing ads to people who visited but did not buy. Effective but can feel intrusive and has privacy limits. <span class="badge synthesis">Guide's synthesis</span>
- **Return on ad spend (ROAS).** Revenue attributed to ads divided by ad spend. A ROAS above 1 is not profit until margin is considered.[^139]
- **Sales-led growth (SLG).** Growth driven by sales teams that run demos, negotiate and close, suited to high-priced or complex products. Costs include trade shows, SDRs and a long sales cycle.[^147][^136] See [GTM motions PLG and SLG](#r3-strategy-growth-and-pricing-frameworks~gtm-motions-plg-and-slg).
- **Segmentation, targeting and positioning (STP).** A three-step marketing frame: divide the market, choose segments to serve, and decide how to position.[^14] See [STP](#r3-strategy-growth-and-pricing-frameworks~stp).
- **SEO and SEM.** Search engine optimisation earns unpaid search visibility through content and site quality; search engine marketing buys search ads. Rare, high-intent purchases lean on search.[^148][^136]
- **TAM, SAM and SOM.** Total addressable market (everyone who could buy), serviceable available market (the part you can reach with your model) and serviceable obtainable market (what you can realistically win). Interviewers ask for these in market entry and sizing answers.[^158] See [Market entry](#r3-strategy-growth-and-pricing-frameworks~market-entry).
- **Three Loops.** Lewis Lin's model of retention: a data loop (use makes the product smarter), a compulsion loop (cue, action, reward) and a viral loop (users bring users), each feeding the others. It is D&C's own model, not a standard one.[^159]
- **Tipping point (marketplace).** The saturation level at which a marketplace becomes self-sustaining. You cannot tip a market before supply is saturated enough for buyers to find what they want.[^160] See [Happiness loops and tipping](#r3-strategy-growth-and-pricing-frameworks~happiness-loops-and-tipping).
- **Trial and waitlist.** A trial gives temporary access to convert users; a waitlist manages demand and builds anticipation before launch. <span class="badge synthesis">Guide's synthesis</span> See [First 100 users](#r3-strategy-growth-and-pricing-frameworks~first-100-users).
- **Value metric.** What you charge for, such as seats, contacts, usage or transactions. Pick one that rises with the value a customer gets and is easy to measure.[^151] See [Value metric and packaging](#r3-strategy-growth-and-pricing-frameworks~value-metric-and-packaging).
- **Viral coefficient.** The average number of new users each user brings in: invites sent per user times the share of invites that convert. Above 1 means growth feeds itself, but very few products sustain that.[^156][^161] See [Growth loops](#r3-strategy-growth-and-pricing-frameworks~growth-loops).
- **Word of mouth.** Organic recommendation between people. It is hard to buy and shows up in referral share and in NPS. <span class="badge synthesis">Guide's synthesis</span> See [Growth loops](#r3-strategy-growth-and-pricing-frameworks~growth-loops).

## Business and finance

- **4BBs.** Anuj Rathi's four buckets of work: big bets, brilliant basics, bread and butter, and breaking bad (stopping things). Present strategy options that weight them differently.[^162] See [4BBs](#r3-strategy-growth-and-pricing-frameworks~4bbs).
- **Annual and monthly recurring revenue (ARR, MRR).** The yearly or monthly value of active subscriptions, excluding one-off fees. The headline figure for SaaS businesses. <span class="badge synthesis">Guide's synthesis</span> See [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Asset-light.** A model that does not own heavy physical assets (cars, stores, warehouses), as with a marketplace. It scales fast but has less control over quality.[^138]
- **Average order value (AOV).** Total order value divided by number of orders. It is one of the three levers behind GMV (users, conversion, AOV) and a lever in quick commerce unit economics.[^112] See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).
- **B2B, B2C and B2B2C.** Business to business sells to companies; business to consumer sells to individuals; business to business to consumer sells through a business that serves consumers (a lending API inside a shopping app). B2B has a buyer who is not the user and longer sales cycles.[^163]
- **BDM price elicitation.** A way to measure willingness to pay honestly: each person states their maximum price, a random price is drawn, and they buy only if their maximum is at or above it. It cuts cheap talk but is hard to explain.[^164] See [BDM price elicitation](#r3-strategy-growth-and-pricing-frameworks~bdm-price-elicitation).
- **Big S and little s strategy.** Big S is the CEO-level strategy over three to ten years; little s is the PM-owned strategy for one to two years. A good strategy names three to five focus areas, areas to avoid and the reasoning.[^165][^162] See [Strategy Blocks](#r3-strategy-growth-and-pricing-frameworks~strategy-blocks).
- **Break-even.** The volume or point at which revenue covers costs. Interviewers use it for "how many orders do we need" questions.[^166] See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **Burn rate.** The money a company loses per month (cash out minus cash in). Compare it with cash in the bank to get runway. <span class="badge synthesis">Guide's synthesis</span>
- **Cannibalisation.** When a new product or feature takes sales from your existing one. Check net gain, not the new product's sales alone. <span class="badge synthesis">Guide's synthesis</span>
- **Capex and opex.** Capital expenditure is a one-time spend on assets (servers, stores, vehicles); operating expenditure is the running cost. Cloud shifts spend from capex to opex. <span class="badge synthesis">Guide's synthesis</span>
- **Cloud kitchen.** A delivery-only kitchen with no dining room, often running several food brands from one site to cut rent and raise utilisation. <span class="badge synthesis">Guide's synthesis</span>
- **Commission model.** The platform takes a percentage of each transaction between two parties, as Swiggy, Uber and Airbnb do.[^103] See [Monetisation models](#r3-strategy-growth-and-pricing-frameworks~monetisation-models).
- **Competitive bottleneck.** One side of a platform is locked in by exclusivity or high switching costs, so the platform with privileged access can charge heavily, as an app store does with a 30 percent commission.[^167] See [Platform differentiation](#r3-strategy-growth-and-pricing-frameworks~platform-differentiation).
- **Competitor-based pricing.** Anchor on the average price of similar competitors, then go above or below depending on whether you want share or margin. It is reactive and risks me-too price wars.[^168][^169] See [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies).
- **Contribution margin.** Revenue per order minus the variable costs of serving it (delivery, packing, payment fees, discounts). Positive contribution is the usual bar before spending on fixed costs.[^163][^112] See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **Cost of goods sold (COGS).** The direct cost of producing what was sold: product cost, packaging, direct delivery. Revenue minus COGS is gross profit. <span class="badge synthesis">Guide's synthesis</span>
- **Cost-plus pricing.** Total cost times one plus a markup. It sets a floor, not a strategy, and IIMA says to avoid leaning on it in go-to-market answers.[^170][^169] See [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies).
- **Cost to serve.** The cost of delivering to a customer or order beyond the product itself, such as support, logistics and returns. Often what turns a good-looking margin negative. <span class="badge synthesis">Guide's synthesis</span> See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **D2C.** Direct to consumer: a brand sells straight to users through its own app or site, without retailers. <span class="badge synthesis">Guide's synthesis</span>
- **Dark store.** A small fulfilment point closed to the public, within roughly 1 to 3 km of dense demand, built to pick and pack online orders in minutes.[^171] See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).
- **Decoy pricing.** Add a third option so one of the others looks far better. It is common in tiered plans.[^172] See [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies).
- **Delight, hard to copy, margin (DHM).** Netflix's strategy filter, from Reed Hastings via Gibson Biddle: delight customers in hard-to-copy, margin-enhancing ways. Hard to copy comes from technology, personalisation, a flywheel or network, or switching costs in B2B.[^173][^174] See [DHM and GEM](#r3-strategy-growth-and-pricing-frameworks~dhm-and-gem).
- **Delta 4.** Kunal Shah's test of whether a new product will win: score the old way and the new way for efficiency, and look for a gap of at least four points. A gap that wide makes adoption irreversible, tolerates failure and gives users something to brag about.[^175][^176] See [Delta 4](#r3-strategy-growth-and-pricing-frameworks~delta-4).
- **Dynamic pricing.** Prices that move with demand and competitor prices, set by models. It suits online services priced at the moment of request.[^177] See [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies).
- **EBITDA.** Earnings before interest, tax, depreciation and amortisation: a rough measure of operating profit. Companies that report positive EBITDA while losing cash on real costs deserve a follow-up question. <span class="badge synthesis">Guide's synthesis</span>
- **Efficiency score and Rule of 40.** Bessemer's efficiency score adds free-cash-flow margin and ARR growth rate, used from about 25 million dollars of ARR. The Rule of 40 is the older cousin: growth rate plus profit margin should reach 40 percent.[^178] See [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Five Cs.** Company, Customers, Competitors, Collaborators and Context: a situation analysis that adds partners (telcos, device makers) to the classic 3Cs.[^179] See [Five Cs](#r3-strategy-growth-and-pricing-frameworks~five-cs).
- **Fixed and variable costs.** Fixed costs stay the same as volume changes (rent, core team); variable costs rise with each unit (delivery fee, payment charge). The mix decides how fast scale improves margins. <span class="badge synthesis">Guide's synthesis</span>
- **Funding stages.** Seed, Series A, B, C and later rounds are successive investment rounds. Interviewers listen for whether you know where a company is in its life when you suggest a bold strategy. <span class="badge synthesis">Guide's synthesis</span>
- **GEM and the SMT lockup.** Biddle's other two tools. GEM is a proxy metric for growth, engagement and monetisation, force-ranked by the executive team. The strategy, metric, tactic (SMT) lockup gives each strategy a proxy metric and the projects that would prove or disprove it.[^180] See [DHM and GEM](#r3-strategy-growth-and-pricing-frameworks~dhm-and-gem).
- **Gross and net revenue.** Gross revenue is the headline figure before deductions; net revenue is after discounts, returns and refunds. Be explicit about which one a metric uses. <span class="badge synthesis">Guide's synthesis</span>
- **Gross margin.** Revenue minus COGS, as a share of revenue. SaaS gross margins are generally high; commerce and logistics margins are thin. <span class="badge synthesis">Guide's synthesis</span>
- **Gross merchandise value (GMV).** The total value of goods or services sold through a platform, before returns and costs. It is not the platform's revenue; revenue is the take rate times GMV.[^122][^181] See [Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics).
- **Horizontal and vertical differentiation.** Horizontal means different tastes or identities (niche communities); vertical means an objectively better experience (lower search cost, more trust, faster delivery). Platforms win on vertical and cement with horizontal.[^182] See [Platform differentiation](#r3-strategy-growth-and-pricing-frameworks~platform-differentiation).
- **Income share agreement (ISA).** A payment model where a learner pays nothing upfront and gives a share of future income, so the provider is paid only if the learner succeeds. IIMA lists it in edtech.[^183]
- **Liquidity.** In a marketplace, the chance that a buyer finds what they want and a seller finds a buyer. Early marketplaces fail from too little liquidity, not too little traffic. <span class="badge synthesis">Guide's synthesis</span> See [Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics).
- **Margin and markup.** Margin is profit as a share of price; markup is profit as a share of cost. A 25 percent markup is a 20 percent margin. <span class="badge synthesis">Guide's synthesis</span>
- **Marketplace.** A platform that brings buyers and sellers together without owning the stock, earning a fee. Compare with a reseller, which buys and sells and keeps tighter control.[^138] See [Platform and marketplace strategy](#r3-strategy-growth-and-pricing-frameworks~platform-and-marketplace-strategy).
- **Moat.** A lasting advantage that protects profits from rivals: network effects, switching costs, scale, data, brand, regulation. A moat answer should say how it widens, not just that it exists.[^182] See [Seven Powers](#r3-strategy-growth-and-pricing-frameworks~seven-powers).
- **Monetisation.** The way a product earns money from its users or from others who value its users.[^103] See [Monetisation models](#r3-strategy-growth-and-pricing-frameworks~monetisation-models).
- **Multi-homing.** Users or sellers using several platforms at the same time. High multi-homing keeps platform pricing power low.[^167] See [Network effects](#r3-strategy-growth-and-pricing-frameworks~network-effects).
- **Negative churn.** Expansion revenue from retained customers (more seats, more usage, higher tiers) exceeds the revenue lost to churn, so the cohort grows with no new sales.[^184] See [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Net and gross churn.** Gross churn is revenue lost to cancellations and downgrades divided by starting revenue. Net churn subtracts upsell revenue first, which can hide real losses. Ask which one a number is.[^185] See [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Net revenue retention (NRR).** Recurring revenue from last year's customers today, including upsell and minus churn and downgrades. Above 100 percent means existing customers grow on their own.[^136] See [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Network effects.** The product becomes more valuable to each user as more users join. They can be same-side (a messaging app) or cross-side (more hosts attract more guests), and local or global.[^186] See [Network effects](#r3-strategy-growth-and-pricing-frameworks~network-effects).
- **Platform.** A product that lets others build on it or transact through it, creating value from the interactions. Platforms typically subsidise one side and charge the other.[^167] See [Platform and marketplace strategy](#r3-strategy-growth-and-pricing-frameworks~platform-and-marketplace-strategy).
- **Platform leakage.** Buyers and sellers taking a deal off the platform to avoid its fees. Counter it by making on-platform safer: payments, escrow or insurance, dispute resolution and guarantees.[^138] See [Platform and marketplace strategy](#r3-strategy-growth-and-pricing-frameworks~platform-and-marketplace-strategy).
- **Price change impact.** Estimate a price cut in two parts. Existing customers pay less (loss = price cut times the existing count). New customers join because of the cut, so add their revenue, subtract the extra cost to serve them and add margin on what else they buy. Then state the key assumption.[^187][^188] See [Price change impact](#r3-strategy-growth-and-pricing-frameworks~price-change-impact).
- **Price skimming.** Launch high to capture early adopters, then lower the price over time. It needs strong brand pull, and early buyers feel cheated if the price falls too fast.[^189] See [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies).
- **Profit and loss (P&L).** The statement of revenue, costs and profit over a period. You rarely build one, but you should be able to talk through a P&L line by line for a product. <span class="badge synthesis">Guide's synthesis</span>
- **Reseller.** Buys goods and sells them on, keeping inventory risk and margin. Gives control over quality but ties up capital.[^138]
- **Revenue model.** How the business earns revenue: transaction, subscription, freemium, advertising, commission, licensing, usage-based or bundling. It is part of, not the same as, the business model.[^103] See [Monetisation models](#r3-strategy-growth-and-pricing-frameworks~monetisation-models).
- **Runway.** How many months a company can operate before cash runs out: cash divided by monthly burn. <span class="badge synthesis">Guide's synthesis</span>
- **SaaS.** Software as a service: software delivered over the internet on a subscription instead of a one-time purchase. Core metrics are ARR, NRR, churn and CAC payback.[^190][^191] See [SaaS metrics](#r4-metrics-and-formulas~saas-metrics).
- **Scenario planning.** List the trends, build a handful of possible futures with rough probabilities and the implication of each, then set a vision and pillars that survive most of them.[^192] See [Scenario planning](#r3-strategy-growth-and-pricing-frameworks~scenario-planning).
- **Snap strategy.** Ed Biden's quick-start for a new area: on day one set the objective, a rough journey and two to four pillars; in week one add stakeholder feedback and a few interviews; by month one run 10 to 20 interviews and build a driver-tree impact model.[^193] See [Strategy Blocks](#r3-strategy-growth-and-pricing-frameworks~strategy-blocks).
- **Strategy kernel.** Richard Rumelt's core of a good strategy: a diagnosis of the challenge, a guiding policy and coherent actions. <span class="badge synthesis">Guide's synthesis</span> See [Strategy kernel](#r3-strategy-growth-and-pricing-frameworks~strategy-kernel).
- **Subscription.** Recurring payment for continued access. The business works only if value stays high enough to avoid churn.[^103] See [Monetisation models](#r3-strategy-growth-and-pricing-frameworks~monetisation-models).
- **Subsidy.** Spending to make usage cheaper than cost, such as discounts or free delivery, to grow quickly. Unit economics myopia, meaning subsidies with no path to profit, is a named pitfall.[^130] See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **Supply and demand side.** The two groups in a marketplace: supply (sellers, drivers, doctors) and demand (buyers, riders, patients). Say which side you would solve first and why.[^138] See [Platform and marketplace strategy](#r3-strategy-growth-and-pricing-frameworks~platform-and-marketplace-strategy).
- **SVOD, AVOD and TVOD.** Video on demand paid for by subscription, by advertising, or per transaction.[^194]
- **Switching costs.** What a user loses or spends by leaving: time, data, habits, relationships. They protect a platform, but raising them with dark patterns damages trust.[^182] See [Seven Powers](#r3-strategy-growth-and-pricing-frameworks~seven-powers).
- **Take rate.** The share of GMV or transaction value that a platform keeps as revenue. A high take rate invites disintermediation.[^138] See [Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics).
- **TOWS matrix.** Turns a SWOT into options by pairing items: strengths with opportunities (SO), weaknesses with opportunities (WO), strengths with threats (ST) and weaknesses with threats (WT). Shortlist three to five and give each an owner.[^195] See [TOWS matrix](#r3-strategy-growth-and-pricing-frameworks~tows-matrix).
- **Unit economics.** The revenue and cost of one unit (an order, a customer, a ride), used to judge whether the business gets stronger or weaker as it scales.[^112][^103] See [Unit economics](#r4-metrics-and-formulas~unit-economics).
- **Usage-based pricing.** Customers pay for what they consume, such as API calls, data used or tokens. It aligns price with value but makes revenue less predictable.[^103] See [Monetisation models](#r3-strategy-growth-and-pricing-frameworks~monetisation-models).
- **Valuation.** The estimated worth of a company, often expressed as a multiple of revenue. In interviews, it is rarely the point; the product logic behind growth is. <span class="badge synthesis">Guide's synthesis</span>
- **Value-based pricing.** Price set from the economic value the product delivers to a defined segment, for example the value gained plus a premium, or the cost of the next-best alternative plus a premium. The hardest to execute and the most defensible.[^196][^169] See [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies).
- **Value chain analysis.** Map the customer's process before and after your product, mark the steps you serve, and look at adjacent steps to add or drop. It helps predict what to build next.[^197] See [Value chain analysis](#r3-strategy-growth-and-pricing-frameworks~value-chain-analysis).
- **Willingness to pay (WTP).** The most a customer would pay, shaped by perceived value and urgency. Your price has to sit at or below it to win the sale.[^198] See [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies).
- **Working capital.** Money needed to run day-to-day operations, such as paying suppliers before customers pay you. Merchants in fintech often borrow for it.[^199]

## Tech and architecture

- **ACID.** The four guarantees of a reliable database transaction: atomic (all or nothing), consistent (rules always hold), isolated (concurrent actions do not interfere) and durable (saved results survive a crash). It is why payments sit on relational databases.[^126] See [Databases and SQL](#r6-technical-and-ai-fundamentals~databases-and-sql).
- **API.** Application programming interface: a defined way for one piece of software to ask another for data or an action, like a waiter carrying your order to the kitchen. Interviewers test whether you can explain it in two sentences to a non-engineer.[^200][^201] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **API versus SDK.** An API is the contract for calling a service over the network: flexible and language-neutral, but you write the integration. An SDK is a packaged library built on the API that speeds integration but ties you to supported platforms and adds app size.[^202] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **AR and VR.** Augmented reality overlays digital items on the real world through a camera or glasses; virtual reality replaces the view with a fully digital world. <span class="badge synthesis">Guide's synthesis</span>
- **Asynchronous and synchronous.** In a synchronous call the caller waits for the answer; in an asynchronous one it carries on and is told later. Slow or unreliable steps, such as sending emails or settling payments, are usually asynchronous. <span class="badge synthesis">Guide's synthesis</span> See [Message queues](#r6-technical-and-ai-fundamentals~message-queues).
- **Authentication and authorisation.** Authentication confirms who you are (password, OTP, fingerprint); authorisation decides what you may do once identified. Mixing them up is a common slip.[^200] See [Trust lens](#r6-technical-and-ai-fundamentals~trust-lens).
- **Availability and uptime.** The share of time a system is up and working when users need it, often quoted as a percentage such as 99.9 percent. Each extra nine is much harder and costlier.[^203] See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **Big Data.** Data too large, fast or varied for ordinary tools, described by the five Vs: volume, velocity, variety, veracity and value. Tools include Hadoop, Spark and Kafka.[^204]
- **Blockchain.** A shared ledger copied across many computers, with transactions grouped in blocks linked by hashes so past records are hard to change. Types differ by who may read and write (public, private, permissioned). Costs include energy use, poor user experience and regulatory uncertainty. Ask whether the use case truly needs decentralisation.[^205][^206][^207][^208] See [IoT and blockchain for PMs](#r6-technical-and-ai-fundamentals~iot-and-blockchain-for-pms).
- **Cache.** A fast temporary store for data that is read often, so the system avoids slower work each time. The trade-off is that cached data can be stale.[^126] See [Caching](#r6-technical-and-ai-fundamentals~caching).
- **Cache hit, miss and TTL.** A hit means the data was found in the cache; a miss means it had to be fetched from the slower source. TTL (time to live) is how long an entry stays valid, set to match how often the data changes. Caches live in the browser, at the CDN edge, in the application and in database buffers.[^209] See [Caching](#r6-technical-and-ai-fundamentals~caching).
- **Canary release.** Releasing a change to a small share of traffic first and watching metrics before widening. The technical sibling of a staged rollout. <span class="badge synthesis">Guide's synthesis</span> See [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout).
- **CAP theorem.** In a distributed data store, when the network splits you must give up either consistency or availability, because partitions cannot be ruled out at scale. Real systems choose per operation, so ask which operations need which guarantee.[^210][^211] See [CAP theorem](#r6-technical-and-ai-fundamentals~cap-theorem).
- **CDN.** Content delivery network: servers around the world that hold copies of static files (images, video, scripts) and serve them from the nearest location to cut latency.[^212] See [Caching](#r6-technical-and-ai-fundamentals~caching).
- **CI/CD.** Continuous integration and continuous delivery: automated steps that merge, test and ship code so releases are small and frequent.[^213][^134]
- **Cloud computing.** Renting computing resources (servers, storage, databases) over the internet from a provider like AWS, Azure or Google Cloud instead of owning data centres.[^214] See [Layered software product](#r6-technical-and-ai-fundamentals~layered-software-product).
- **Cookie versus cache.** A cookie is a small piece of data a site stores in your browser to remember you (login, basket). A cache stores copies of content to load it faster. Interviewers ask the pair often.[^215][^216] <span class="badge synthesis">Guide's synthesis</span> See [Caching](#r6-technical-and-ai-fundamentals~caching).
- **Database index.** A side structure that lets the database find rows without scanning the whole table, like a book index. It speeds lookups and joins but slows every insert and update, so drop unused ones.[^217] See [Databases and SQL](#r6-technical-and-ai-fundamentals~databases-and-sql).
- **Data pipeline.** An automated flow that collects data from sources, cleans it and moves it to where it is used, such as a warehouse or dashboard. Broken pipelines are a common cause of "the metric dropped".[^93]
- **Dead-letter queue.** A side queue where messages that keep failing are parked so people can inspect them, instead of blocking the main queue. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Message queues](#r6-technical-and-ai-fundamentals~message-queues).
- **Digital twin.** A virtual replica of a physical object, process or system, updated in real time from sensor data.[^218] See [IoT and blockchain for PMs](#r6-technical-and-ai-fundamentals~iot-and-blockchain-for-pms).
- **DORA metrics.** Four measures of software delivery: how often you deploy, how long a change takes to reach production, how often changes fail and how fast you recover. <span class="badge synthesis">Guide's synthesis</span>
- **Edge computing.** Processing data close to where it is created, like on a device or local gateway, to cut latency and bandwidth.[^219]
- **Encryption.** Scrambling data so only holders of a key can read it, in transit (HTTPS/TLS) and at rest (stored data). Say it when asked how you protect payment or health data.[^200] See [Trust lens](#r6-technical-and-ai-fundamentals~trust-lens).
- **Error budget.** The amount of failure a service may have in a period without breaking its reliability target. When it is used up, the team slows new releases to fix reliability.[^220] See [SLI SLO and error budget](#r4-metrics-and-formulas~sli-slo-and-error-budget).
- **Eventual consistency.** After a write, different copies of the data may disagree for a short time but converge if updates stop. DNS is the classic example. Strong consistency means every read after a write sees it.[^211] See [CAP theorem](#r6-technical-and-ai-fundamentals~cap-theorem).
- **Four golden signals.** Latency, traffic, errors and saturation: the four things to watch on any user-facing service. They are the numbers an SLO is usually built from.[^221] See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **GraphQL.** An API style where the client asks for exactly the fields it needs in one request, avoiding over-fetching or under-fetching that REST can cause.[^222] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **gRPC.** Google's framework for fast service-to-service calls over HTTP/2 using a compact binary format. Efficient, but harder for people to read than JSON.[^222]
- **High availability.** Designing with redundancy and failover so a single fault does not take the service down.[^203] See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **HTTP and status codes.** The request and response rules of the web. Status codes tell the outcome: 200 means success, 400 means the client made a mistake, 500 means the server failed.[^222] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **IaaS, PaaS and SaaS.** Three levels of cloud service. IaaS rents servers, storage and networking (most control, most work); PaaS gives a platform to build and deploy apps without running infrastructure; SaaS is finished software delivered over the internet.[^190][^223]
- **Idempotency.** An operation that gives the same result however many times it is repeated, so a retried request does not duplicate an effect. It is why a payment retried after a timeout should not charge twice. <span class="badge synthesis">Guide's synthesis</span> See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **Incident.** An unplanned event that degrades the service, such as an outage or data error. A PM's role is to communicate, decide on trade-offs and make sure a blameless post-mortem follows. <span class="badge synthesis">Guide's synthesis</span>
- **In-memory database.** Keeps data mainly in RAM for very fast reads. Used for caching and sessions (Redis, Memcached).[^126] See [Caching](#r6-technical-and-ai-fundamentals~caching).
- **Internet of Things (IoT).** Physical devices with sensors, software and connectivity that collect, exchange and act on data: sense, communicate, process (at the edge or in the cloud) and act. Four layers: device hardware, device software, communication, and data and analytics.[^224][^218][^225] See [IoT and blockchain for PMs](#r6-technical-and-ai-fundamentals~iot-and-blockchain-for-pms).
- **IP address, DNS and ports.** An IP address identifies a device on a network; DNS turns names into IP addresses like a phone book; ports identify services inside a device (80 for the web).[^203][^226]
- **Latency.** The time a system takes to respond to a single request. Users feel latency; engineers also quote p95, the time within which 95 percent of requests finish.[^203] See [Client-server and latency](#r6-technical-and-ai-fundamentals~client-server-and-latency).
- **Latency source ladder.** When a server is slow, check five places in turn: network, server, storage, application and database. For a database, consider a different backend, moving bulky files out of it, or an in-memory cache.[^227] See [Client-server and latency](#r6-technical-and-ai-fundamentals~client-server-and-latency).
- **Layered view of a product.** IIMA's nine layers, each with a question: experience, application logic, integration, data, async and real-time, delivery and runtime, reliability, security and access, edge and delivery. Use it as a checklist for "what could break".[^220] See [Layered software product](#r6-technical-and-ai-fundamentals~layered-software-product).
- **Load balancer.** A component that spreads incoming requests across several servers so none is overloaded.[^212] See [Client-server and latency](#r6-technical-and-ai-fundamentals~client-server-and-latency).
- **Low-code and no-code.** Building apps visually from ready-made blocks (forms, databases, automations) with little or no hand-written code. Faster and cheaper, with risks of lock-in, scale limits and ungoverned "shadow IT".[^228][^229]
- **Message queue.** A holding area where tasks wait until the next service is ready, so spikes do not crash the system. Examples: Kafka, RabbitMQ, SQS.[^200][^220] See [Message queues](#r6-technical-and-ai-fundamentals~message-queues).
- **Microservices.** An architecture of many small services, each doing one job (payments, search, delivery matching) and talking through APIs. Easier to scale and change in parts, harder to run and debug.[^200] See [Monolith vs microservices](#r6-technical-and-ai-fundamentals~monolith-vs-microservices).
- **Mobile native, hybrid, web and PWA.** A native app is built for one operating system and feels best; a hybrid app shares code across systems; a mobile web page runs in the browser with no install; a progressive web app (PWA) is a web page that behaves like an app, with offline use and home-screen install. Low-data markets in Bharat often favour light web or PWA first. <span class="badge synthesis">Guide's synthesis</span>
- **Monolith.** One large codebase and deployment that contains all functions. Simple to start, but changes affect everything and teams block each other as it grows. <span class="badge synthesis">Guide's synthesis</span> See [Monolith vs microservices](#r6-technical-and-ai-fundamentals~monolith-vs-microservices).
- **OAuth.** A standard that lets a user give one app limited access to their data in another without sharing the password, as in "Sign in with Google".[^220] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **Observability.** The ability to understand what a running system is doing from its logs, metrics and traces, so you can find a fault without guessing. <span class="badge synthesis">Guide's synthesis</span> See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **Offline-first.** Designing so the app works without a connection and syncs later. A strong answer in patchy-network contexts such as Tier 2 and 3 India. <span class="badge synthesis">Guide's synthesis</span>
- **Payment states.** A payment is initiated, then pending, then success or failed. A callback can arrive late or be lost, so systems reconcile with the bank. "Money debited, order not confirmed" is the signature failure. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **Percentile latency (p50, p95, p99).** The time within which that share of requests finish. An average of 100 ms can hide the 1 percent of requests that take five seconds. Use percentiles, not averages.[^221] See [Client-server and latency](#r6-technical-and-ai-fundamentals~client-server-and-latency).
- **PII.** Personally identifiable information: data that identifies a person, such as name, phone, Aadhaar number or health record. Handling it correctly is a PM responsibility. <span class="badge synthesis">Guide's synthesis</span> See [Trust lens](#r6-technical-and-ai-fundamentals~trust-lens).
- **Post-mortem.** A review after an incident that lays out what happened, why, and what changes will prevent it, without blaming individuals. <span class="badge synthesis">Guide's synthesis</span>
- **Public, private and hybrid cloud.** Public is shared infrastructure owned by a provider; private is exclusive to one organisation; hybrid mixes the two with workloads moving between them.[^230]
- **Publish and subscribe (pub/sub).** A message goes to a topic and every subscriber gets a copy, unlike a queue where each message goes to one consumer. AWS pairs SNS (topics) with SQS (queues).[^231] See [Message queues](#r6-technical-and-ai-fundamentals~message-queues).
- **Push notification.** A message sent to a user's device by the app. It can lift engagement but overuse drives uninstalls, so pair it with a guardrail metric.[^232]
- **Rate limiting.** Capping how many requests a client can make in a period, to prevent abuse and protect the service.[^200] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **Read replica.** A copy of the database that serves reads so the main one handles writes. It spreads load, though a replica can lag behind the main copy for a moment.[^233] See [Databases and SQL](#r6-technical-and-ai-fundamentals~databases-and-sql).
- **Redundancy and fault tolerance.** Redundancy is keeping spare parts so service continues when one fails; fault tolerance is how well the whole system copes with unexpected failures or attacks.[^203] See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **REST.** Representational State Transfer: a common pattern for web APIs using standard HTTP methods (GET, POST, PUT, DELETE) and usually JSON. Widely understood and easy to debug.[^222] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **Role-based access control (RBAC).** Permissions are given to roles (admin, agent, viewer) and people are assigned roles, so access is easy to audit. A standard enterprise ask. <span class="badge synthesis">Guide's synthesis</span>
- **Rollback.** Reverting to the previous version after a release goes wrong. Plan it before launch and say who decides.[^136] See [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout).
- **Scalability.** The ability to handle more load. Vertical scaling adds power to one machine; horizontal scaling adds more machines, which scales further and survives failures better.[^212] See [System design in four steps](#r6-technical-and-ai-fundamentals~system-design-in-four-steps).
- **SDK.** Software development kit: ready-made code and tools that help developers integrate with a service on a given platform.[^234] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **Serverless.** A model where the cloud provider runs your code on demand and you pay only for use, with no servers to manage.[^220]
- **Service level agreement, objective and indicator (SLA, SLO, SLI).** An SLI is a measured value (percentage of requests under 300 ms); an SLO is the internal target for it; an SLA is the promise to customers, often with penalties. Fintech APIs may promise very high uptime in an SLA.[^220][^235] See [SLI SLO and error budget](#r4-metrics-and-formulas~sli-slo-and-error-budget).
- **Sharding.** Splitting one large database across several machines, each holding a slice of the data (for example by user ID). It scales writes, at the price of harder queries across shards.[^233] See [Databases and SQL](#r6-technical-and-ai-fundamentals~databases-and-sql).
- **Single sign-on (SSO).** One login that gives access to several systems, a standard enterprise feature.[^236]
- **Smart contract.** A coded agreement stored on a blockchain that runs by itself when its conditions are met.[^205][^206][^207] See [IoT and blockchain for PMs](#r6-technical-and-ai-fundamentals~iot-and-blockchain-for-pms).
- **SOC 2.** An audit report on how a company handles customer data (security, availability, confidentiality). Enterprise buyers often ask for it before signing. <span class="badge synthesis">Guide's synthesis</span>
- **SQL and NoSQL databases.** Relational (SQL) databases store data in tables with strict structure and strong consistency; NoSQL databases (key-value, document, graph) trade some consistency for flexibility and scale. The choice affects cost, speed and user experience.[^126][^237] See [Databases and SQL](#r6-technical-and-ai-fundamentals~databases-and-sql).
- **Stateless.** The server treats each request on its own and keeps no memory of earlier ones, which makes it easy to add servers behind a load balancer.[^238] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **System design in four steps.** Scope the problem, sketch a high-level design, deep-dive on the hard part, then wrap up with bottlenecks, error cases and future scale. Write assumptions on the board.[^239] See [System design in four steps](#r6-technical-and-ai-fundamentals~system-design-in-four-steps).
- **TCP and UDP.** TCP guarantees complete, ordered delivery by resending lost packets (HTTP runs on it). UDP is faster with no delivery guarantee, which suits live calls and video.[^203]
- **Tech stack layers.** Frontend (for example Swift on iOS, Kotlin on Android), backend, database, APIs, and DevOps with infrastructure. The choice depends on platform, real-time need, expected traffic and future scale.[^240] See [Layered software product](#r6-technical-and-ai-fundamentals~layered-software-product).
- **Throughput.** How much work a system handles over time, such as requests per second. Latency is about one request, throughput about many.[^203] See [Client-server and latency](#r6-technical-and-ai-fundamentals~client-server-and-latency).
- **Timeout and retry.** A timeout is how long a caller waits before giving up; a retry is trying again. Retries without idempotency cause duplicates. <span class="badge synthesis">Guide's synthesis</span> See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **Trust lens.** IIMA's three trust questions a PM asks of any technical design: security, resilience and governance.[^241] See [Trust lens](#r6-technical-and-ai-fundamentals~trust-lens).
- **Vendor lock-in.** The cost and difficulty of leaving a provider or platform, whether a cloud, a low-code tool or a single AI model supplier.[^242][^229][^243]
- **Web3, NFT and metaverse.** Web3 is the idea of internet services built on blockchain, smart contracts and tokens instead of company servers. An NFT is a unique digital asset with proof of ownership. The metaverse is a shared virtual world mixing AR, VR and avatars.[^244][^245]
- **Webhook.** An event-based message one system sends to another when something happens (payment succeeded). An API is request-based: you ask; a webhook is the other way round: you are told.[^201] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).
- **WebSockets.** A two-way live connection between client and server, used for chat, live tracking and real-time updates.[^222] See [APIs and REST](#r6-technical-and-ai-fundamentals~apis-and-rest).

## AI and machine learning

- **Accuracy.** The share of all predictions that are correct. It misleads when classes are uneven: a model that says "no fraud" every time is 99 percent accurate if fraud is 1 percent of cases. <span class="badge synthesis">Guide's synthesis</span> See [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **Agency-control ladder.** Each decision handed to an agent gives up some control, so start with low-impact tasks and high human control and widen autonomy as evidence builds.[^246] See [Agency-control ladder](#r3-strategy-growth-and-pricing-frameworks~agency-control-ladder).
- **Agent.** An AI system that pursues a goal in a loop: plan, act with tools, observe, adjust. Tools can add knowledge, extend capability or take write actions, and write actions need oversight. Errors compound: 95 percent right per step is only about 60 percent right over ten steps.[^247][^248][^249] See [Agents and tool use](#r6-technical-and-ai-fundamentals~agents-and-tool-use) and [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist).
- **Agent types.** XLRI lists five: reactive, proactive, hybrid, utility-based and learning. Agentic AI adds autonomy, goal orientation, adaptability, reasoning and learning on top of an assistant that needs supervision.[^250][^248] See [Agents and tool use](#r6-technical-and-ai-fundamentals~agents-and-tool-use).
- **Bias and fairness.** Systematic unfair differences in a model's outputs across groups, usually inherited from training data. PMs set the fairness checks and owner.[^251] See [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist).
- **Bias and variance.** High bias means the model is too simple and misses patterns (poor on both train and test data). High variance means it is too sensitive to the training set (overfits). More complexity lowers bias and raises variance.[^252] See [Bias variance and overfitting](#r6-technical-and-ai-fundamentals~bias-variance-and-overfitting).
- **Chain-of-thought prompting.** Asking a model to reason step by step before it answers, which helps with multi-step decisions.[^253] See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting).
- **Classification and regression.** Two kinds of supervised learning: classification assigns a category (spam or not), regression predicts a number (delivery time).[^254] See [Supervised vs unsupervised learning](#r6-technical-and-ai-fundamentals~supervised-vs-unsupervised-learning).
- **Classification threshold.** The score above which a model says "positive". Raising it usually cuts false positives and adds false negatives, so set it by the cost of each kind of mistake.[^255] See [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **Compound error.** In a multi-step agent, per-step accuracy multiplies. A small failure rate at each step becomes a large failure rate across the whole task, so keep chains short and add checks.[^249] See [Agents and tool use](#r6-technical-and-ai-fundamentals~agents-and-tool-use).
- **Confusion matrix.** A table of true positives, false positives, true negatives and false negatives, from which accuracy, precision, recall and F1 are computed. Worked example: 5 TP, 6 TN, 3 FP and 2 FN give accuracy 0.688, precision 0.625, recall 0.714 and F1 0.667.[^255] See [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **Context window.** The amount of text, counted in tokens, a model can hold in view at once: the system prompt, every message, tool definitions and results, and its own reply. Think of it as working memory, not training data. More context is not always better, because recall can degrade as it fills ("context rot").[^256] See [Tokens, context window and temperature](#r6-technical-and-ai-fundamentals~tokens-context-window-and-temperature).
- **Continuous calibration.** After launch, keep looking for unexpected behaviour and turn each finding into a new eval, alongside continuous development of new capability.[^257] See [Agency-control ladder](#r3-strategy-growth-and-pricing-frameworks~agency-control-ladder).
- **Copilot.** AI built into an existing tool to assist the user in context, like code suggestions or document drafts. Measure it by time saved or load reduced.[^153] See [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist).
- **Cost per resolved task.** Total model and tooling cost divided by tasks the AI actually resolved. It is the honest unit cost of an AI feature, because a cheap call that fails still costs money. Cost of a call is input tokens times input price plus output tokens times output price.[^258] <span class="badge synthesis">Guide's synthesis</span> See [AI product metrics](#r4-metrics-and-formulas~ai-product-metrics).
- **Data flywheel.** A loop where usage produces data that improves the product, which attracts more usage. It is a moat only when the data is unique, improves the product quickly and stays valuable.[^259] See [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist) and [Flywheel](#r3-strategy-growth-and-pricing-frameworks~flywheel).
- **Data moat test.** A data flywheel is a moat only if the data is unique, improves the product quickly and stays valuable as rivals catch up.[^259] See [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist).
- **Deep learning.** Machine learning with many-layered neural networks that learn features on their own. Strong for images, speech and language, but needs large data and compute and is hard to explain (the black-box problem).[^260][^261][^262]
- **Distillation.** Training a smaller, cheaper model to copy the behaviour of a larger one, giving most of the quality at lower cost and latency. <span class="badge synthesis">Guide's synthesis</span> See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting).
- **Drift.** A model's performance falling over time because real-world data changes from what it was trained on. Detect it through monitoring and feed failed production queries back into your test set.[^259] See [AI product metrics](#r4-metrics-and-formulas~ai-product-metrics).
- **Embedding.** A list of numbers that represents the meaning of a word, sentence, image or product, so similar things sit near each other. Semantic search embeds the documents and the query and returns the nearest vectors.[^263][^264] See [Embeddings and vector search](#r6-technical-and-ai-fundamentals~embeddings-and-vector-search).
- **Error analysis.** The practical start of evals: read a hundred or so real traces, note what went wrong, cluster the notes into failure modes and count them. Stop when new traces stop showing new failure modes.[^265][^266] See [Error analysis and judge validation](#r3-strategy-growth-and-pricing-frameworks~error-analysis-and-judge-validation).
- **Eval coverage.** The share of real situations and failure modes that your test set represents. High scores on a narrow test set tell you little. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design).
- **Evals.** Tests that measure how well an AI feature does its job on realistic cases, graded against a threshold set before launch. Capability evals start with low pass rates; regression evals sit near 100 percent and catch backsliding. If you cannot write the eval, the requirement is not yet specified.[^259][^267] See [Eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design).
- **F1 score.** A single number that combines precision and recall (their harmonic mean). Useful when you care about both and classes are uneven.[^268] See [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **False positive and false negative.** A false positive is a wrong alarm (a good transaction flagged as fraud); a false negative is a miss (fraud let through). Which is costlier decides where you set the threshold.[^269] See [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **Fine-tuning.** Further training a pre-trained model on your own examples so it behaves in a specific way or domain. It changes the model's weights; editing a prompt does not. Careful: XLRI uses "fine-tuning" to mean iterating on a prompt, so check which one an interviewer means. Reach for the real thing only when prompting and retrieval fall short and you have the data and people.[^270][^259][^271] See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting) and [Build, prompt, RAG or fine-tune](#r3-strategy-growth-and-pricing-frameworks~build-prompt-rag-or-fine-tune).
- **Generative AI.** Models that produce new content (text, images, code, audio) in response to prompts. Compare with agentic AI, which pursues goals over several steps.[^247]
- **Grader, trace and harness.** In agent evals, a grader scores a result (code-based first, then a model, then humans only where needed), a trace is the full record of what the agent did, and the harness is the setup that runs the tasks and collects scores.[^267] See [Eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design).
- **Grounding.** Tying a model's answer to supplied, checkable sources (your documents, a database) so it says what the sources support. It is the aim; retrieval is one common way to get there.[^153] See [Hallucination and grounding](#r6-technical-and-ai-fundamentals~hallucination-and-grounding).
- **Guardrails.** Checks around a model that block or reshape unsafe, off-topic or wrong outputs, on the input side and the output side, with a plan for failure (retry, escalate to a person). They add latency. Sander Schulhoff argues they do not stop determined attackers, so limit risk with permissions too.[^259][^272][^273] See [Guardrails and prompt injection](#r3-strategy-growth-and-pricing-frameworks~guardrails-and-prompt-injection).
- **Hallucination.** A model stating false information with confidence. Mitigations: let it say "I don't know", ask for a supporting quote for each claim, restrict it to supplied documents, run the prompt several times and compare, and have it check its own draft. These reduce the problem; they do not remove it.[^274][^275] See [Hallucination and grounding](#r6-technical-and-ai-fundamentals~hallucination-and-grounding).
- **Human in the loop.** A design where a person reviews, approves or corrects AI output before it takes effect. Use it where the cost of error is high or checking is hard, such as clinical advice. Logging human edits is also a free source of evals.[^259] See [Human in the loop](#r3-strategy-growth-and-pricing-frameworks~human-in-the-loop).
- **Hybrid search and reranking.** Embeddings miss exact identifiers such as error codes, so combine them with keyword search, then rerank the top results. Anthropic reported that contextual chunk prefixes plus reranking cut retrieval misses from 5.7 to 1.9 percent in its test.[^276] See [RAG vs MCP](#r6-technical-and-ai-fundamentals~rag-vs-mcp).
- **Inference.** Using a trained model to produce an output for a new input. Inference cost and speed set the running cost per use, and IIMA lists high inference cost as a unit-economics trap.[^243] See [Tokens, context window and temperature](#r6-technical-and-ai-fundamentals~tokens-context-window-and-temperature).
- **Jailbreak and prompt injection.** A jailbreak tries to make a model drop its safety rules. Prompt injection hides instructions in content the model reads (a web page, an email) to change what it does. Mitigate with least privilege, human approval for high-risk actions and output checks in code.[^277] See [Guardrails and prompt injection](#r3-strategy-growth-and-pricing-frameworks~guardrails-and-prompt-injection).
- **Large language model (LLM).** A model trained on huge amounts of text to predict the next token, which lets it write, summarise, translate and reason in language.[^278] See [Tokens, context window and temperature](#r6-technical-and-ai-fundamentals~tokens-context-window-and-temperature).
- **LLM as judge.** Using one model to grade another model's outputs against a rubric, often run nightly like a regression test. Build one binary judge per failure mode and check it against human labels with a confusion matrix, not raw agreement.[^259][^279] See [Error analysis and judge validation](#r3-strategy-growth-and-pricing-frameworks~error-analysis-and-judge-validation).
- **Machine learning.** Systems that learn patterns from data to make predictions or decisions instead of following hand-written rules.[^278] See [Supervised vs unsupervised learning](#r6-technical-and-ai-fundamentals~supervised-vs-unsupervised-learning).
- **ML lifecycle.** XLRI's seven stages: problem definition, data collection, preparation, exploratory analysis, modelling, feature engineering and deployment. Data preparation is often the longest stage.[^280]
- **Model.** The learned system, a set of numbers (weights) that turns an input into an output. The product is the system around the model, not the model alone.[^259]
- **Model Context Protocol (MCP).** An open standard for connecting AI applications to data sources, tools and workflows; its docs compare it to a USB-C port for AI apps. Build one server and many clients can use it. RAG is for knowing, MCP is for acting.[^281][^282] See [RAG vs MCP](#r6-technical-and-ai-fundamentals~rag-vs-mcp).
- **Multimodal.** A model that handles more than one kind of input or output, such as text, images, audio and video together.[^283]
- **Overfitting.** A model that does well on training data and poorly on new data, because it memorised noise or is too complex. The tell is validation error rising while training error falls.[^284][^285] See [Bias variance and overfitting](#r6-technical-and-ai-fundamentals~bias-variance-and-overfitting).
- **PAIR and HAX.** Two design guides for human-AI products. Google's People + AI Guidebook (PAIR) asks "how might we solve this" before "can AI do it", and tests the idea with a human faking the AI. Microsoft's HAX has 18 interaction guidelines, from setting expectations to supporting correction.[^286][^287] See [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist).
- **Pass@k and pass^k.** Pass@k is the chance that at least one of k tries succeeds; pass^k is the chance that all k succeed. A product that must be reliable cares about pass^k.[^267] See [Eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design).
- **Precision.** Of the items the model flagged, the share that were correct: true positives divided by (true positives plus false positives). High precision means few wrong alarms. <span class="badge synthesis">Guide's synthesis</span> See [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **Prompt.** The instructions and context you give a model. Specificity, context and examples are the main levers.[^271] See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting).
- **Prompt engineering basics.** XLRI's three ideas are specificity, context and iterative refinement. Its checklist: clarity, context, examples, constraints, testing, and clarity over creativity.[^271][^288] See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting).
- **Prompt, exact and semantic cache.** A prompt cache reuses a shared prompt prefix, an exact cache reuses the answer to an identical request, and a semantic cache reuses the answer to a similar request, which is the least certain. Cache reads are billed at a fraction of normal input.[^272][^289] See [Caching](#r6-technical-and-ai-fundamentals~caching).
- **ReAct (reason and act).** The model alternates between reasoning and using a tool such as web search, so the final answer uses fresh information.[^253] See [Agents and tool use](#r6-technical-and-ai-fundamentals~agents-and-tool-use).
- **Recall.** Of all real positive cases, the share the model found: true positives divided by (true positives plus false negatives). High recall means few misses. <span class="badge synthesis">Guide's synthesis</span> See [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **Recommender system.** Suggests items a user may like: content-based (similar attributes to past likes), knowledge-based (asks for preferences) or collaborative filtering (behaviour of similar users).[^290] See [Supervised vs unsupervised learning](#r6-technical-and-ai-fundamentals~supervised-vs-unsupervised-learning).
- **Reinforcement learning.** Learning by trial and error with rewards and penalties, as in game agents; reinforcement learning from human feedback shapes chat models to be helpful.[^254] See [Supervised vs unsupervised learning](#r6-technical-and-ai-fundamentals~supervised-vs-unsupervised-learning).
- **Responsible AI.** XLRI's four parts: fairness, explainability, privacy and compliance. Answer with audit trails, user override and fairness metrics.[^16] See [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist).
- **Retrieval-augmented generation (RAG).** The system first retrieves relevant documents from a knowledge base, then lets the model answer from them, so answers are fresher and grounded without retraining. Say "retrieval-augmented generation"; "retrieval augmented grounding" used in class is not the standard name. Evaluate retrieval quality first.[^291][^153][^259][^292] See [RAG vs MCP](#r6-technical-and-ai-fundamentals~rag-vs-mcp).
- **Role prompting.** Telling the model to act in a role so tone and depth suit the audience, such as a PM writing for a CEO.[^253] See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting).
- **Semi-supervised learning.** Mixes a little labelled data with a lot of unlabelled data, useful when labels are expensive.[^293] See [Supervised vs unsupervised learning](#r6-technical-and-ai-fundamentals~supervised-vs-unsupervised-learning).
- **Small language model and reasoning model.** A small language model is a compact, cheaper model for narrow jobs such as ticket classification. A reasoning model is tuned for multi-step problem solving and usually costs more and answers slower.[^283]
- **Supervised learning.** Learning from labelled examples (features plus a known answer), as in spam filters and loan approval. Tasks are classification and regression.[^254][^278] See [Supervised vs unsupervised learning](#r6-technical-and-ai-fundamentals~supervised-vs-unsupervised-learning).
- **System prompt.** Standing instructions set by the builder that frame every conversation: the role, what is unacceptable, when to refuse and when to escalate.[^259] See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting).
- **Temperature.** A setting for randomness: low gives consistent answers (data extraction), high gives varied ones (brainstorming). Temperature 0 improves consistency but does not guarantee it. As of October 2026 some current models accept only the default value and use an effort setting instead, so say "where the model exposes it".[^294][^258][^295] See [Tokens, context window and temperature](#r6-technical-and-ai-fundamentals~tokens-context-window-and-temperature).
- **Token.** The unit a model reads and writes: a character, word fragment, word or punctuation mark. For English, about four characters or three-quarters of a word, so 100 tokens is roughly 75 words. Cost, speed and context limits are all counted in tokens, and reasoning tokens bill as output.[^263][^296] See [Tokens, context window and temperature](#r6-technical-and-ai-fundamentals~tokens-context-window-and-temperature).
- **Tool use and function calling.** You define a tool with a name, description and argument schema. The model decides whether to call it and returns a structured request; your code runs it and returns the result; the model continues. Tool definitions count as tokens.[^297][^298] See [Agents and tool use](#r6-technical-and-ai-fundamentals~agents-and-tool-use).
- **Top-K and top-P sampling.** Controls on randomness besides temperature. Top-K picks only among the K likeliest next words (K of 1 is the safest). Top-P picks from the smallest set of words whose probabilities add up to P.[^294] See [Tokens, context window and temperature](#r6-technical-and-ai-fundamentals~tokens-context-window-and-temperature).
- **Training, validation and test data.** Training data teaches the model; validation data tunes settings; test data, kept unseen, measures real performance.[^284] See [Bias variance and overfitting](#r6-technical-and-ai-fundamentals~bias-variance-and-overfitting).
- **Transformer.** The neural network design behind modern language models. Its attention mechanism lets it weigh the importance of different words in the input.[^263] See [Tokens, context window and temperature](#r6-technical-and-ai-fundamentals~tokens-context-window-and-temperature).
- **Unsupervised learning.** Finding patterns in unlabelled data: clustering (segments), association ("people who bought this also bought") and dimensionality reduction.[^254] See [Supervised vs unsupervised learning](#r6-technical-and-ai-fundamentals~supervised-vs-unsupervised-learning).
- **Vector database.** A database built to store embeddings and find the closest matches fast, commonly used in retrieval for RAG. <span class="badge synthesis">Guide's synthesis</span> See [Embeddings and vector search](#r6-technical-and-ai-fundamentals~embeddings-and-vector-search).
- **Workflow versus agent.** A workflow is a fixed, rule-based sequence set off by a trigger (an alert when an inbox passes 10,000 mails). An agent decides its own steps toward a goal, so it can handle open-ended cases. Start with the simpler one.[^299][^300] See [Agents and tool use](#r6-technical-and-ai-fundamentals~agents-and-tool-use).
- **Zero-shot, one-shot and few-shot prompting.** Zero-shot gives instructions only. One-shot and few-shot add one or several worked examples so the model copies the pattern, for example labelling feedback as bug, feature request or UX issue.[^253] See [Fine-tuning vs prompting](#r6-technical-and-ai-fundamentals~fine-tuning-vs-prompting).

## Healthcare and fintech

- **30-day readmission.** An unplanned return to a hospital within 30 days of discharge. The US Medicare programme defines it this way, so say that if you use it in an India answer. Shorter stays are not good if readmissions rise.[^301] See [Hospital KPIs](#r4-metrics-and-formulas~hospital-kpis).
- **Aadhaar and e-KYC.** Aadhaar is India's biometric-linked identity number; e-KYC uses it, with the user's consent, to verify identity digitally in minutes. Sub-two-minute KYC using India Stack APIs is a standard fintech design target.[^302]
- **ABDM.** Ayushman Bharat Digital Mission: India's national programme to build digital health infrastructure, with health IDs, registries of facilities and professionals, and consent-based sharing of records. Earlier called NDHM.[^303] <span class="badge unconfirmed">Unconfirmed</span>
- **ABHA.** Ayushman Bharat Health Account: a voluntary digital health ID under ABDM that links a person's records across providers. It is a 14-digit number. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **Account Aggregator (AA).** A framework in which regulated intermediaries move a user's financial data from one institution to another only with the user's consent. It is the base of open finance and better lending decisions.[^163]
- **Adherence.** How closely a patient follows a prescribed treatment, such as taking tablets on time. Persistence is how long they stay on it. A core outcome metric for chronic care products.[^304] See [Healthcare metrics](#r4-metrics-and-formulas~healthcare-metrics).
- **AML.** Anti-money laundering: checks and reporting rules that stop illegal funds moving through a financial product. Fintech products bake it in next to KYC.[^235]
- **Appointment no-show rate.** Booked appointments the patient did not attend, divided by booked appointments. IIMA lists it as a health-tech operations metric without a formula.[^304] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Healthcare metrics](#r4-metrics-and-formulas~healthcare-metrics).
- **Authorisation rate.** The share of payment attempts approved by the bank or network. IIMA gives a target above 95 percent. Interviewers ask what you would do when it falls.[^163] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Average length of stay (ALOS).** Total patient days divided by total admissions: 10,000 patient days over 2,000 admissions is 5 days. Tie it to readmission rate; shorter is not automatically better.[^305] See [Hospital KPIs](#r4-metrics-and-formulas~hospital-kpis).
- **Average revenue per occupied bed (ARPOB).** Hospital revenue divided by occupied bed days. The denominator varies by company (operating, available or occupied beds), so check the definition. Case mix and payer mix move it a lot, so it is not directly comparable across hospitals.[^305] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Hospital KPIs](#r4-metrics-and-formulas~hospital-kpis).
- **BNPL.** Buy now, pay later: short-term credit at checkout that is repaid later or in instalments. Big in Indian fintech in the early 2020s and later tightened by RBI rules <span class="badge unconfirmed">Unconfirmed</span>; look at risk and unit economics, not just conversion.[^306][^235]
- **Business decline and technical decline.** UPI failures split into business declines (the customer side: wrong PIN, wrong UPI ID, limit exceeded) and technical declines (the system side: bank, gateway or NPCI faults). Product teams can fix the first with design and the second only with partners and reliability work.[^307][^308] See [UPI decline types](#r4-metrics-and-formulas~upi-decline-types).
- **Caregiver-linked account.** A health app account that lets a family member help an older user manage care, a common design answer for elderly adoption.[^309]
- **Cashless claim.** A health insurance arrangement where the hospital bills the insurer directly and the patient pays little or nothing at discharge, subject to approval. <span class="badge synthesis">Guide's synthesis</span>
- **Chargeback.** A dispute in which a customer asks their bank to reverse a card payment. A high chargeback rate signals fraud or poor fulfilment.[^163] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Credit on UPI.** Credit offered through the UPI payment flow itself, such as small-ticket loans delivered instantly at the point of sale.[^163]
- **Diagnostic turnaround time.** The time from test order or sample collection to the report reaching the patient or doctor.[^304] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Healthcare metrics](#r4-metrics-and-formulas~healthcare-metrics).
- **Downtime from uptime.** Downtime per year = (1 minus availability) times 8,760 hours. 99.95 percent allows about 4.4 hours a year, 99.9 percent about 8.8 hours and 99.999 percent about 5 minutes.[^203] <span class="badge synthesis">Guide's synthesis</span> See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **DPDP Act.** India's Digital Personal Data Protection Act 2023, which sets rules for consent, purpose, storage and breach handling for personal data. Any health or finance product answer should mention consent and data minimisation.[^251] <span class="badge unconfirmed">Unconfirmed</span>
- **Electronic medical record (EMR) and electronic health record (EHR).** An EMR is the digital chart a single clinic or hospital keeps; an EHR is built to follow the patient across providers. Many Indian systems are silos, so interoperability is a common case theme.[^303][^309]
- **Embedded finance.** Financial services (payments, lending, insurance) built into non-financial apps so they feel invisible, such as lending delivered inside a software platform.[^163][^199]
- **EMI.** Equated monthly instalment: a fixed monthly payment that covers the principal and interest of a loan. No-cost EMI at checkout hides interest in price or merchant cost. <span class="badge synthesis">Guide's synthesis</span>
- **e-Prescription.** A prescription issued digitally by a registered practitioner. Rules on e-prescriptions and online medicine sales are tight, which shapes teleconsult and pharmacy products.[^303]
- **FHIR and HL7.** Standards for exchanging health data. HL7 is the standards body and an older messaging format; FHIR (Fast Healthcare Interoperability Resources) is the modern web-API style standard. Naming them shows you know integration is the hard part. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **Formulary.** A list of medicines an insurer, hospital or plan prefers or covers. It shapes what doctors prescribe and what patients can afford. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **Fraud and velocity checks.** Rules that flag odd behaviour, such as many attempts in a short time, plus models and manual review. Shallow, rule-only fraud defences are a named fintech pitfall.[^121] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Fraud loss in basis points.** Fraud losses divided by the total value processed, quoted in basis points (one hundredth of a percent). Fintech interviewers expect you to speak in bps because the numbers are small and the volumes huge.[^121] <span class="badge synthesis">Guide's synthesis</span> See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **HIPAA.** The US Health Insurance Portability and Accountability Act, which governs privacy and security of health information. Used as a reference point when a case involves a global health product.[^303]
- **Interoperability.** The ability of different systems (labs, wearables, hospital software, apps) to exchange and use each other's data. Fragmented records cause broken patient journeys.[^309]
- **IRDAI.** The Insurance Regulatory and Development Authority of India, which regulates insurers and intermediaries. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **KYC.** Know your customer: verifying a person's identity (and often address) before giving access to a financial service. Long KYC drives drop-off, so measure the onboarding drop-off rate.[^302][^163] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Merchant discount rate (MDR).** The fee a merchant pays to accept a digital payment, split among the bank, network and processor. Rules on MDR for UPI have changed over time, so check the current position before quoting.[^199] <span class="badge unconfirmed">Unconfirmed</span> See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Merchant time to go-live.** The days from a merchant signing up to its first live transaction. Long KYC, integration work and approvals stretch it, and it is a leading signal for payment gateway growth.[^199][^302] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **NBFC.** Non-banking financial company: a lender regulated by the RBI that can give loans but cannot hold demand deposits like a bank. Many lending apps partner with NBFCs.[^199]
- **Neobank.** A digital-only bank with a modern, simple banking experience and no branches.[^235]
- **Net interest margin (NIM).** The gap between interest earned on loans and interest paid on funds, as a share of assets. A key revenue lever in lending.[^199] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **NPCI.** National Payments Corporation of India: the body that runs retail payment systems such as UPI.[^235]
- **Occupancy rate.** The share of available beds that are in use. For a Tier 2 or 3 hospital, read it with ARPOB and ALOS: ARPOB can rise from pricier cases while access falls. <span class="badge synthesis">Guide's synthesis</span> See [Hospital KPIs](#r4-metrics-and-formulas~hospital-kpis).
- **ONDC.** Open Network for Digital Commerce: a government-backed open protocol that lets buyers and sellers on different apps transact with each other. It was mentioned in class as a possible channel for new products.[^136] <span class="badge unconfirmed">Unconfirmed</span>
- **Payment aggregator (PA) and payment gateway (PG).** A gateway is the technology layer that passes payment details between the customer, merchant and bank. An aggregator also collects funds on the merchant's behalf and settles them later, and is regulated by the RBI. Razorpay and PayU are common examples.[^235] <span class="badge unconfirmed">Unconfirmed</span>
- **PCI DSS.** The security standard for businesses that handle card data. A payment gateway builds it in with KYC and AML.[^235] <span class="badge unconfirmed">Unconfirmed</span>
- **PM-JAY.** The government health cover under Ayushman Bharat that pays for hospital care for eligible low-income families. Relevant to Tier 2 and 3 healthcare cases about who pays. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **Prescription-to-order conversion.** The share of consultations that turn into a medicine or test order on the same platform. The monetisation gap between consults and orders is a common healthtech case.[^309] See [Healthcare metrics](#r4-metrics-and-formulas~healthcare-metrics).
- **Proportion of days covered (PDC).** A measure of adherence: days the patient had medicine on hand divided by days in the measurement period. The Pharmacy Quality Alliance counts someone as adherent at 80 percent or more. Other programmes use other cut-offs, so name yours.[^310] See [Healthcare metrics](#r4-metrics-and-formulas~healthcare-metrics).
- **Regulatory sandbox.** A controlled setting in which a regulator lets firms test new financial products on limited users with relaxed rules. The RBI runs one for fintech. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **Remote patient monitoring.** Tracking a patient's health data (such as glucose or blood pressure) through connected devices, outside the clinic.[^311]
- **Settlement and reconciliation.** Settlement moves money from the payment to the merchant's account (often T+1 or T+2, meaning one or two working days later); reconciliation matches records across systems. Failures here are a classic fintech product problem.[^199][^121] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Super app.** One app that bundles many services, so a single user base feeds several businesses. Food-delivery apps opening grocery and commerce arms are the usual pattern.[^312][^122]
- **Telemedicine.** Giving medical advice or consultation remotely by video, audio or chat. India has formal telemedicine practice guidelines that define what can be prescribed.[^313] <span class="badge unconfirmed">Unconfirmed</span>
- **Tokenisation (cards).** Replacing real card numbers with a unique token so merchants do not store the card. A security and compliance feature visible in checkout flows.[^314] <span class="badge unconfirmed">Unconfirmed</span>
- **Total payment volume (TPV) or GTV.** The total value of transactions processed by a payments product. It is the top-line growth measure for payment companies.[^163] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Transaction success rate.** The share of payment attempts that finish successfully from the user's view. It is lower than authorisation rate, because it also counts user mistakes and app failures. Say which one you mean.[^163] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Underwriting.** Assessing the risk of lending to or insuring someone and deciding terms. Better data, such as consented cash flow, leads to better underwriting.[^163]
- **Unified health hub.** A single place that combines consults, fitness, chronic care and provider records on interoperable standards, as an answer to fragmented health data.[^309]
- **UPI.** Unified Payments Interface: a real-time system that lets people send money bank to bank through an app and a PIN. Built and run by NPCI; failure handling (money debited but payment failed) is a favourite interview scenario.[^235][^121] See [UPI decline types](#r4-metrics-and-formulas~upi-decline-types).
- **Wallet and PPI.** A prepaid payment instrument (PPI) stores value in an app for later spending, regulated by the RBI. Wallets were the main digital payment before UPI.[^306] <span class="badge unconfirmed">Unconfirmed</span>

## Interview jargon

- **AARM.** Acquisition, Activation, Retention, Monetisation: Lewis Lin's four-part frame for picking metrics for a product. Close to AARRR, with referral folded in.[^315] See [AARRR](#r4-metrics-and-formulas~aarrr).
- **AARRR.** Acquisition, Activation, Retention, Referral, Revenue: the "pirate metrics" funnel of the user life cycle. Pick one or two metrics per stage.[^156] See [AARRR](#r4-metrics-and-formulas~aarrr).
- **Bar raiser.** At some companies (Amazon is the best-known), an interviewer from outside the hiring team who holds the standard for the whole process and can veto. <span class="badge synthesis">Guide's synthesis</span>
- **Behavioural answer skeleton.** Context, your responsibility, your steps (stress cross-functional work), then outcomes and lessons, with numbers. "Tell me about yourself" should fit in two minutes.[^316][^317] See [Behavioural answers](#r7-interview-answer-structures~behavioural-answers).
- **Behavioural round.** Questions about your past actions (conflict, failure, influence, ambiguity) to judge how you work. Prepare five stories that each carry a result; use STAR, SOAR or CAR.[^318][^14][^319] See [Behavioural answers](#r7-interview-answer-structures~behavioural-answers).
- **Bottom-up estimation.** Estimating a total by building from small units, such as number of outlets times orders per outlet. Pair with a top-down check.[^320] See [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit) and [Estimation answer](#r7-interview-answer-structures~estimation-answer).
- **CAR.** Challenge, Actions, Results: a short story shape for behavioural answers that keeps the focus on what you did yourself. Some sources expand it as Context, Action, Result, so say the letters you mean.[^321] See [Behavioural answers](#r7-interview-answer-structures~behavioural-answers).
- **Case competition deck.** A short deck with a prototype (a clickable demo or video of the exact user journey), the feature's place on the screen marked, and time split between ideation and the deck rather than spent almost wholly on the solution.[^322][^323] See [Case competition deck](#r7-interview-answer-structures~case-competition-deck).
- **CIRCLES.** A seven-step frame for product design questions: Comprehend the situation, Identify the customer, Report their needs, Cut through prioritisation, List solutions, Evaluate trade-offs, Summarise a recommendation. Adjust it to the question rather than reciting it.[^324][^325] See [CIRCLES](#r1-discovery-and-design-frameworks~circles).
- **Clarify.** The first move in any case: ask questions that fix the goal, scope, user and constraints before answering. Ask a few focused questions, then restate and confirm.[^326] See [Opening game plan](#r7-interview-answer-structures~opening-game-plan).
- **Close the loop.** After diagnosing a problem, propose a fix, say how you would test it and how you would measure success.[^327] See [RCA answer](#r7-interview-answer-structures~rca-answer).
- **Counter-metric.** A metric that would worsen if you game the main one, such as uninstalls when pushing more notifications. Name one for every success metric.[^13][^110] See [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics).
- **CXO dashboard.** A question asking which metrics a senior executive should see. Bucket them MECE (revenue, engagement, retention, satisfaction), start from the executive's business context, pick one representative metric per bucket and keep it to five to seven.[^328] See [CXO dashboard](#r4-metrics-and-formulas~cxo-dashboard).
- **Design for density.** Choose where to open the next stores or zones by trading demand hotspots against cannibalisation, aiming for high orders per hour and short trips.[^130][^329] See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).
- **Design for failure.** Plan the fallback when things break: what the user sees and does when a UPI payment fails and how the error is communicated.[^121] See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).
- **DIGS.** Lewis Lin's story method: Dramatize the situation, Indicate the alternatives (about three, with a pro and a con each), Go through what you did, Summarize your impact with a number or an endorsement. Tell it like a conversation, not a script.[^330] See [Behavioural answers](#r7-interview-answer-structures~behavioural-answers).
- **Execution round.** Questions about running the product day to day: metrics, root cause, trade-offs, prioritisation and launch. Strong answers sound like someone who has shipped.[^315][^331] See [Execution and prioritisation answer](#r7-interview-answer-structures~execution-and-prioritisation-answer).
- **Favourite product.** A question asking you to pick a product you like and explain why, and often how you would improve it. Show a user, a job, a metric and a flaw.[^332] See [Favourite product answer](#r1-discovery-and-design-frameworks~favourite-product-answer).
- **Framework.** A reusable structure for thinking, like CIRCLES or RICE. Interviewers want the framework adapted to the question, not recited.[^325] See [Framework cheat-sheet map](#r7-interview-answer-structures~framework-cheat-sheet-map).
- **Framework cheat-sheet map.** The ConceptBook's one-page list of framework families: business and strategy (SWOT, Five Forces, BCG, Kano, Ansoff, RACI), engagement (HEART, AARRR, AIDA, REAN, 5E) and analysis and process (first principles, five whys, SCAMPER, design thinking, CIRCLES, Double Diamond, Shape Up). It comes from an image page.[^3] See [Framework cheat-sheet map](#r7-interview-answer-structures~framework-cheat-sheet-map).
- **GAME.** Goals, Actions, Metrics, Evaluate: a metrics frame that starts with the user's goal, picks observable actions, defines metrics with denominators and windows, and decides the response before looking at data.[^333][^110] See [GAME](#r4-metrics-and-formulas~game).
- **Game plan opener.** The first three to five minutes of a product answer: state your assumptions and the plan, so the interviewer can steer before you spend time. If they will not answer clarifying questions, state an assumption and invite correction.[^334][^335] See [Opening game plan](#r7-interview-answer-structures~opening-game-plan).
- **Guesstimate.** An estimation question, such as the number of ATMs in a city, answered by stating assumptions, structuring the problem and calculating with round numbers. Triangulate with a second method.[^336][^337] See [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit).
- **HEART.** Google's UX metrics frame: Happiness, Engagement, Adoption, Retention, Task success. Use it for a feature when the question is about experience quality.[^140] See [HEART](#r4-metrics-and-formulas~heart).
- **Hypothesis-driven.** Starting with a best guess about the cause or the answer and testing it, instead of collecting everything first. Used in root cause and strategy answers.[^327] See [RCA answer](#r7-interview-answer-structures~rca-answer).
- **Interviewer rubric.** What each round scores. Aced's analytical rubric uses eight dimensions on a five-point scale: data literacy, comfort with metrics, diagnosing problems, prioritising, executing a plan, communication, collaboration and curiosity.[^338] See [Interviewer rubrics by round](#r7-interview-answer-structures~interviewer-rubrics-by-round).
- **Interview homework.** A take-home case, typically 7 to 10 pages, scored on user insight, data, business sense, writing and structure. In a presentation round, how you run the discussion matters as much as the deck.[^339][^340] See [Interview homework and presentation](#r7-interview-answer-structures~interview-homework-and-presentation).
- **Lightning round.** A rapid run of short questions (define a term, sketch a flow, pick a metric), also called rapid fire, in which crisp answers matter more than depth. Practise ten-second definitions from this glossary.[^341]
- **MECE.** Mutually exclusive, collectively exhaustive: groupings that do not overlap and leave nothing out. Use it to split users, causes and options so your structure has no holes.[^342][^343]
- **Metric drop.** A question where a key number has fallen and you must find why. Check measurement first, then segment, then timeline and external events.[^93] See [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca) and [RCA answer](#r7-interview-answer-structures~rca-answer).
- **Metric menu by journey stage.** XLRI's seven stages with example metrics: awareness (impressions, CTR), acquisition (CAC, conversion), activation (time to value), engagement (DAU, MAU, stickiness), retention (churn, renewal), monetisation (MRR, ARPU, CLTV) and referral (virality coefficient).[^344][^345][^102][^346] See [Metric menu by journey stage](#r4-metrics-and-formulas~metric-menu-by-journey-stage).
- **Money flow.** The end-to-end path of a transaction from the user's action through settlement and reconciliation. Fintech candidates are expected to whiteboard it.[^121] See [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).
- **Moonshot.** The one bold idea you add to a list of solutions, such as a novel use of AI. XLRI says every answer should include one. IIMC uses the word differently, for a RICE item with confidence under 50 percent that you should not score as a normal bet.[^347][^348] See [Product sense scaffolds](#r7-interview-answer-structures~product-sense-scaffolds).
- **Obvious solution first.** In a design answer, state the most obvious solution before the clever ones. Interviewers want to see that you cover the key need, not only novel AI or AR ideas.[^349][^350] See [Product sense scaffolds](#r7-interview-answer-structures~product-sense-scaffolds).
- **Options table.** For a technical or "how would you reduce X" question, list ideas with pros, cons and mitigations before you recommend one.[^351][^352] See [Technical round answer](#r7-interview-answer-structures~technical-round-answer).
- **Pre-mortem.** Imagining the project has failed and working backwards to the reasons, to surface risks before launch. <span class="badge synthesis">Guide's synthesis</span> See [Pre-mortem](#r2-prioritisation-and-delivery-frameworks~pre-mortem).
- **Prioritisation question.** A question asking you to rank features, bugs or projects. State the goal, name criteria, score options and defend the cut line.[^14] See [RICE](#r2-prioritisation-and-delivery-frameworks~rice) and [Value vs effort grid](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid).
- **Product design question.** A prompt such as "design X for Y". Choose one user, one problem, a few solutions and a recommendation, as CIRCLES does.[^353] See [CIRCLES](#r1-discovery-and-design-frameworks~circles) and [Product sense scaffolds](#r7-interview-answer-structures~product-sense-scaffolds).
- **Product sense.** The ability to understand users, spot good problems and judge what a good product looks like. One breakdown: empathy, domain knowledge and creativity, each built by habit (talk to varied users, read widely, question the details of the apps you use). Interviewers test it through design, improvement and favourite-product questions.[^353][^354] See [Product sense](#r1-discovery-and-design-frameworks~product-sense).
- **Product sense scaffolds.** Two time-boxed alternatives to CIRCLES. Ben Erez runs five dimensions in order: communication, motivation, segmentation, problem identification and solution, about 35 working minutes of a 45-minute slot, and a pass in every dimension beats excellence in one. Aced uses six steps: clarify, strategy, user types, pain points, solutions and MVP.[^334][^355] See [Product sense scaffolds](#r7-interview-answer-structures~product-sense-scaffolds).
- **Product teardown method.** XLRI's steps: pick a goal from the AARRR menu ("how would you improve X for Y"), define users with pain points and goals, find problems with JTBD and five whys, prioritise by life cycle stage, ideate with analogies and first principles, rank solutions on impact against effort, then set metrics and close with a one-slide summary.[^356] See [Product teardown method](#r1-discovery-and-design-frameworks~product-teardown-method).
- **RCA.** Root cause analysis: a structured hunt for why a metric moved. Frame and validate the problem, isolate the blast radius, check internal changes, then external ones.[^124] See [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).
- **RCA scoping checklist.** Before diving into causes, scope the drop: which geography, which time pattern, how reliable the metric is, which platform and what changed recently. Then go external to internal, or the reverse, and say why.[^357][^358] See [RCA scoping checklist](#r4-metrics-and-formulas~rca-scoping-checklist).
- **Recap.** A one-line restatement of where you are, used before moving on or at the end of an answer, so the interviewer can follow your logic. <span class="badge synthesis">Guide's synthesis</span>
- **SOAR.** Situation, Obstacle, Action, Result: STAR with the task swapped for the obstacle, so you talk about the hurdles and how you cleared them.[^321] See [Behavioural answers](#r7-interview-answer-structures~behavioural-answers).
- **So what.** The test for every number or point in your answer: what does it mean for the decision? End with the implication, not the data. <span class="badge synthesis">Guide's synthesis</span>
- **STAR.** Situation, Task, Action, Result: the classic shape for a behavioural answer. Spend most of the time on action and result. Lewis Lin finds it mechanical and prefers DIGS.[^359][^360] See [Behavioural answers](#r7-interview-answer-structures~behavioural-answers).
- **Story bank.** A short list of real experiences, prepared in advance and tagged by theme (conflict, failure, influence, ambiguity), that you can reshape to fit "tell me about a time" questions. Lin's list of prompts is a starter.[^361] See [Story bank](#r7-interview-answer-structures~story-bank).
- **Strategy answer template.** Context, clarifying questions with working assumptions, data and personas, strengths and weaknesses of what exists, pillars with features, a phased roadmap, metrics by pillar, financial impact and a risk register. Treat the numbers as illustrative.[^68][^362] See [Strategy answer template](#r3-strategy-growth-and-pricing-frameworks~strategy-answer-template).
- **Strategy question.** A question about market entry, competition, growth or what a company should do next.[^363][^364] See [Market entry](#r3-strategy-growth-and-pricing-frameworks~market-entry) and [Five Forces](#r3-strategy-growth-and-pricing-frameworks~five-forces).
- **Structure.** The visible outline of your answer, often announced first ("I will look at users, then problems, then solutions"). Interviewers reward a clear structure that flexes when they push back.[^327] See [Opening game plan](#r7-interview-answer-structures~opening-game-plan).
- **Success metrics.** The numbers that show whether a launch worked. Define a primary metric, a few supporting ones and counter-metrics, and set thresholds in advance.[^13] See [Metrics and success answer](#r7-interview-answer-structures~metrics-and-success-answer).
- **Technical explanation pattern.** Three moves: clarify the scope of the question, explain step by step with a metaphor, then close with a one-line summary and invite follow-ups. Say so if you do not know.[^365] See [Technical round answer](#r7-interview-answer-structures~technical-round-answer).
- **Think aloud.** Speaking your reasoning as you go, with assumptions stated, so the interviewer can follow and steer.[^327] See [Opening game plan](#r7-interview-answer-structures~opening-game-plan).
- **Top-down estimation.** Estimating a total by starting from a large base (population) and narrowing with filters. Contrast with bottom-up.[^320] See [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit) and [Estimation answer](#r7-interview-answer-structures~estimation-answer).
- **Trade-off.** A choice in which gaining one thing costs another, such as speed versus quality. Say what you give up and why it is acceptable; D&C has a chapter on trade-off questions.[^331][^325] See [Execution and prioritisation answer](#r7-interview-answer-structures~execution-and-prioritisation-answer).
- **Triangulate.** Check your estimate with a second method or benchmark. If the two agree within a reasonable range, you are probably close.[^320] See [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit).
- **Vision answer rules.** Solve a real and big problem, be unique and memorable (tighter integration of two products is not), and give the vision and the path to it in equal measure.[^366] See [Vision answer rules](#r3-strategy-growth-and-pricing-frameworks~vision-answer-rules).
- **Waypointing.** Before each section of an answer, pause a minute or two to think, then tell the interviewer what you will do and check in. It makes your structure visible and lets them redirect you early.[^334] See [Opening game plan](#r7-interview-answer-structures~opening-game-plan).


## Check yourself

::: recall
Q: What is the difference between gross churn and net churn, and why does it matter when someone quotes a churn number?
A: Gross churn is revenue lost to cancellations and downgrades divided by starting revenue. Net churn subtracts upsell revenue first, so it can hide real losses. Always ask which one.[^185]
Q: A test shows a 12 percent jump in conversion from a small copy change. What does Twyman's law tell you to do?
A: Distrust it and look for a bug before celebrating. Movements are normally under 1 percent, so a 10 percent jump deserves a hold. Check sample ratio mismatch first.[^129]
Q: Name the four forces of progress and say when a customer switches.
A: Push of the situation, pull of the new idea, anxiety about the new and habit of the present. A customer switches only when push plus pull beat anxiety plus habit.[^87]
Q: Define SLI, SLO and SLA in one line each.
A: An SLI is a measured number such as latency. An SLO is the target for it. An SLA is the contract with consequences if you miss.[^367]
Q: What does the CAP idea say about a distributed database during a network split?
A: You must give up either consistency or availability, because partitions cannot be avoided at scale. Real systems choose per operation.[^210]
Q: Your model flags too many good payments as fraud. Which way do you move the classification threshold, and what do you pay for it?
A: Raise it. That cuts false positives and adds false negatives, so more fraud slips through. Set it by the cost of each mistake.[^255]
Q: What is the difference between a workflow and an agent?
A: A workflow follows a fixed sequence set off by a trigger. An agent picks its own steps toward a goal, so it handles open cases but compounds errors across steps.[^299]
Q: A UPI success rate falls. How do you split the failures, and who can fix each part?
A: Split business declines (customer side: wrong PIN, limit) from technical declines (bank, gateway or NPCI side). Design can reduce the first; the second needs partners and reliability work.[^307]
Q: An interviewer says "we fine-tune the model to get better answers". What do you clarify?
A: Whether they mean training the model on examples (changes its weights) or iterating on the prompt. XLRI uses the word for prompt iteration; most others mean training.[^271]
Q: What do the letters in CAR stand for, and why say them aloud?
A: Challenge, Actions, Results in the ConceptBook. Some sources read it as Context, Action, Result, so naming the letters avoids a mismatch.[^321]
:::

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- XLRI Prometheus PM Casebook 2025
- IIMB One Stop ConceptBook
- FMS ProdSoc Product Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- Google PM Strategy Q&A Series, Ashish Gayakwar
- IIMB Sigma PM Casebook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2024
- ISB BTC session notes: winning product case competitions 2026
- ISB Software Product Management course
Cited: 90 web sources, 39 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 25 items in this module
As of: 11 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::


[^1]: [producttalk.org](https://producttalk.org/five-types-of-assumptions)
[^2]: XLRI Prometheus PM Casebook 2025, p.25
[^3]: IIMB One Stop ConceptBook, p.87-88
[^4]: FMS ProdSoc Product Casebook 2025-26, p.48-49
[^5]: IIMB One Stop ConceptBook, p.79
[^6]: IIMA ProdMan PrepBook 2025-26, p.11
[^7]: ISB BTC Handbook 2024, p.18-19
[^8]: [svpg.com](https://svpg.com/product-vs-feature-teams)
[^9]: [svpg.com](https://svpg.com/four-big-risks)
[^10]: [svpg.com](https://svpg.com/the-alternative-to-roadmaps)
[^11]: [bringthedonuts.com](https://bringthedonuts.com/essays/productmanager.html)
[^12]: IIMA ProdMan PrepBook 2025-26, p.22-23
[^13]: IIMA ProdMan PrepBook 2025-26, p.48
[^14]: XLRI Prometheus PM Casebook 2025, p.223
[^15]: FMS ProdSoc Product Casebook 2025-26, p.16-17
[^16]: XLRI Prometheus PM Casebook 2025, p.213
[^17]: IIMB One Stop ConceptBook, p.46
[^18]: FMS ProdSoc Product Casebook 2025-26, p.45
[^19]: IIMA ProdMan PrepBook 2025-26, p.208
[^20]: IIMA ProdMan PrepBook 2025-26, p.8
[^21]: [Lenny's Podcast, Shreyas Doshi, 00:35:56](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^22]: [Lenny's Podcast, Jiaona Zhang, 00:19:56](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1196s)
[^23]: IIMA ProdMan PrepBook 2025-26, p.19
[^24]: [Lenny's Podcast, Ravi Mehta, 00:21:20](https://www.youtube.com/watch?v=tncs0m5pmQg&t=1280s)
[^25]: IIMA ProdMan PrepBook 2025-26, p.35
[^26]: IIMA ProdMan PrepBook 2025-26, p.45
[^27]: [prodpad.com](https://prodpad.com/blog/invented-now-next-later-roadmap)
[^28]: [svpg.com](https://svpg.com/the-opportunity-backlog)
[^29]: [Lenny's Podcast, Shreyas Doshi, 01:02:47](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^30]: [Lenny's Podcast, Teresa Torres, 00:06:06](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=366s)
[^31]: IIMA ProdMan PrepBook 2025-26, p.13
[^32]: FMS ProdSoc Product Casebook 2025-26, p.24
[^33]: ISB Software Product Management course, session 1
[^34]: [Lenny's Podcast, Roger Martin, 00:21:22](https://www.youtube.com/watch?v=y7SN4FK8noY&t=1282s)
[^35]: [Lenny's Podcast, Peter Deng](https://www.youtube.com/watch?v=8TpakBfsmcQ)
[^36]: IIMB One Stop ConceptBook, p.10
[^37]: [reforge.com](https://reforge.com/blog/product-manager-skills)
[^38]: FMS ProdSoc Product Casebook 2025-26, p.54-55
[^39]: [svpg.com](https://svpg.com/product-discovery-anti-patterns)
[^40]: FMS ProdSoc Product Casebook 2025-26, p.18-19
[^41]: [blog.superhuman.com](https://blog.superhuman.com/how-superhuman-built-an-engine-to-find-product-market-fit)
[^42]: IIMA ProdMan PrepBook 2025-26, p.17
[^43]: IIMB One Stop ConceptBook, p.70
[^44]: IIMB One Stop ConceptBook, p.9-10
[^45]: IIMB One Stop ConceptBook, p.67
[^46]: XLRI Prometheus PM Casebook 2025, p.8
[^47]: IIMB One Stop ConceptBook, p.80
[^48]: [Lenny's Podcast, Shreyas Doshi, 00:46:12](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^49]: IIMA ProdMan PrepBook 2025-26, p.15
[^50]: FMS ProdSoc Product Casebook 2025-26, p.50-51
[^51]: IIMA ProdMan PrepBook 2025-26, p.163
[^52]: IIMB One Stop ConceptBook, p.78
[^53]: IIMA ProdMan PrepBook 2025-26, p.54
[^54]: IIMB One Stop ConceptBook, p.64
[^55]: IIMB One Stop ConceptBook, p.65
[^56]: [Lenny's Podcast, Ryan Singer, 00:19:39](https://www.youtube.com/watch?v=GF-yUANql0c&t=1179s)
[^57]: [Lenny's Podcast, Ryan Singer, 00:30:43](https://www.youtube.com/watch?v=GF-yUANql0c&t=1843s)
[^58]: [whatmatters.com](https://whatmatters.com/resources/google-okr-playbook)
[^59]: [atlassian.com](https://atlassian.com/work-management/project-management/raci-chart)
[^60]: IIMA ProdMan PrepBook 2025-26, p.55
[^61]: [lennysnewsletter.com](https://lennysnewsletter.com/p/introducing-drice-a-modern-prioritization)
[^62]: [basecamp.com](https://basecamp.com/shapeup/3.4-chapter-13)
[^63]: [productplan.com](https://productplan.com/glossary/kano-model)
[^64]: [Lenny's Podcast, Annie Duke, 01:06:18](https://www.youtube.com/watch?v=svQMODvIGAE&t=3978s)
[^65]: [prodpad.com](https://prodpad.com/glossary/opportunity-scoring)
[^66]: IIMA ProdMan PrepBook 2025-26, p.285
[^67]: [bain.com](https://bain.com/insights/rapid-tool-to-clarify-decision-accountability)
[^68]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.2
[^69]: IIMA ProdMan PrepBook 2025-26, p.52
[^70]: [Lenny's Podcast, Ryan Singer, 00:29:51](https://www.youtube.com/watch?v=GF-yUANql0c&t=1791s)
[^71]: [Lenny's Podcast, Ryan Singer, 00:39:05](https://www.youtube.com/watch?v=GF-yUANql0c&t=2345s)
[^72]: [mountaingoatsoftware.com](https://mountaingoatsoftware.com/blog/what-are-story-points)
[^73]: IIMA ProdMan PrepBook 2025-26, p.29-30
[^74]: IIMA ProdMan PrepBook 2025-26, p.53
[^75]: XLRI Prometheus PM Casebook 2025, p.24
[^76]: [prodpad.com](https://prodpad.com/glossary/weighted-scoring)
[^77]: IIMB Sigma PM Casebook 2025-26, p.9
[^78]: IIMB Sigma PM Casebook 2025-26, p.118
[^79]: IIMA ProdMan PrepBook 2025-26, p.59-60
[^80]: IIMA ProdMan PrepBook 2025-26, p.61
[^81]: [igotanoffer.com](https://igotanoffer.com/en/advice/product-sense-interviews)
[^82]: IIMA ProdMan PrepBook 2025-26, p.62
[^83]: IIMA ProdMan PrepBook 2025-26, p.57
[^84]: IIMA ProdMan PrepBook 2025-26, p.161
[^85]: IIMA ProdMan PrepBook 2025-26, p.177
[^86]: [behaviormodel.org](https://behaviormodel.org)
[^87]: [Lenny's Podcast, Bob Moesta, 00:12:34](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=754s)
[^88]: [jobstobedone.org](https://jobstobedone.org/the-four-forces)
[^89]: [lennysnewsletter.com](https://lennysnewsletter.com/p/introducing-the-foundation-sprint)
[^90]: [nngroup.com](https://nngroup.com/articles/how-to-conduct-a-heuristic-evaluation)
[^91]: [nngroup.com](https://nngroup.com/articles/how-to-rate-the-severity-of-usability-problems)
[^92]: [mtlynch.io](https://mtlynch.io/book-reports/the-mom-test)
[^93]: ISB Software Product Management course, session 7
[^94]: IIMB One Stop ConceptBook, p.73-74
[^95]: Decode and Conquer, Lewis C. Lin, p.13
[^96]: XLRI Prometheus PM Casebook 2025, p.34
[^97]: [producttalk.org](https://producttalk.org/best-customer-interview-questions)
[^98]: XLRI Prometheus PM Casebook 2025, p.40
[^99]: [Lenny's Podcast, John Cutler, 01:34:58](https://www.youtube.com/watch?v=Y4PdUItyXUk&t=5698s)
[^100]: IIMA ProdMan PrepBook 2025-26, p.16
[^101]: IIMA ProdMan PrepBook 2025-26, p.49
[^102]: XLRI Prometheus PM Casebook 2025, p.80
[^103]: FMS ProdSoc Product Casebook 2025-26, p.44
[^104]: IIMB One Stop ConceptBook, p.37
[^105]: FMS ProdSoc Product Casebook 2025-26, p.46
[^106]: IIMA ProdMan PrepBook 2025-26, p.149-150
[^107]: [holistics.io](https://holistics.io/blog/how-amazon-uses-input-metrics)
[^108]: [microsoft.com](https://microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction)
[^109]: [Lenny's Podcast, Jackson Shuttleworth, 00:36:15](https://www.youtube.com/watch?v=_CCwoQZH5hI&t=2175s)
[^110]: ISB Software Product Management course, session 6
[^111]: [Lenny's Podcast, Ronny Kohavi, 01:03:27](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3807s)
[^112]: IIMA ProdMan PrepBook 2025-26, p.131
[^113]: Decode and Conquer, Lewis C. Lin, p.83
[^114]: IIMC PM Casebook 2023-24, p.18
[^115]: [amplitude.com](https://amplitude.com/blog/vanity-metrics)
[^116]: [Lenny's Podcast, Naomi Gleit, 00:28:48](https://www.youtube.com/watch?v=sTYuKgzZoL8&t=1728s)
[^117]: XLRI Prometheus PM Casebook 2025, p.75
[^118]: [Lenny's Podcast, Sarah Tavel, 00:05:45](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=345s)
[^119]: [Lenny's Podcast, Ronny Kohavi, 00:28:14](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1694s)
[^120]: [Lenny's Podcast, Ronny Kohavi, 00:53:28](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3208s)
[^121]: IIMA ProdMan PrepBook 2025-26, p.138
[^122]: IIMA ProdMan PrepBook 2025-26, p.149
[^123]: [Lenny's Podcast, Ronny Kohavi, 00:55:47](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3347s)
[^124]: IIMA ProdMan PrepBook 2025-26, p.215
[^125]: IIMA ProdMan PrepBook 2025-26, p.287
[^126]: IIMA ProdMan PrepBook 2025-26, p.123
[^127]: [exp-platform.com](https://exp-platform.com/Documents/2014%20experimentersRulesOfThumb.pdf)
[^128]: IIMA ProdMan PrepBook 2025-26, p.167
[^129]: [Lenny's Podcast, Ronny Kohavi, 01:00:51](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3651s)
[^130]: IIMA ProdMan PrepBook 2025-26, p.132
[^131]: IIMA ProdMan PrepBook 2025-26, p.157
[^132]: [foodondemand.com](https://foodondemand.com/01062022/andrew-chen-examines-the-cold-start-problem-for-platforms-like-uber-snackpass)
[^133]: IIMB One Stop ConceptBook, p.88
[^134]: IIMA ProdMan PrepBook 2025-26, p.166
[^135]: IIMA ProdMan PrepBook 2025-26, p.104
[^136]: ISB Software Product Management course, session 9
[^137]: [Lenny's Podcast, Christopher Lochhead, 00:18:54](https://www.youtube.com/watch?v=mS4B541m9xg&t=1134s)
[^138]: IIMA ProdMan PrepBook 2025-26, p.97
[^139]: XLRI Prometheus PM Casebook 2025, p.117
[^140]: IIMA ProdMan PrepBook 2025-26, p.41
[^141]: IIMA ProdMan PrepBook 2025-26, p.165
[^142]: IIMA ProdMan PrepBook 2025-26, p.168
[^143]: [brianbalfour.com](https://brianbalfour.com/four-fits-growth-framework)
[^144]: [lennysnewsletter.com](https://lennysnewsletter.com/p/what-is-a-good-free-to-paid-conversion)
[^145]: IIMB One Stop ConceptBook, p.68
[^146]: [Lenny's Podcast, Sarah Tavel, 01:07:53](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=4073s)
[^147]: IIMB One Stop ConceptBook, p.69
[^148]: XLRI Prometheus PM Casebook 2025, p.72
[^149]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.6
[^150]: [Lenny's Podcast, Casey Winters, 00:50:40](https://www.youtube.com/watch?v=QMFvz8utx-Q&t=3040s)
[^151]: [lennysnewsletter.com](https://lennysnewsletter.com/p/saas-pricing-strategy)
[^152]: [Lenny's Podcast, Julian Shapiro, 00:13:51](https://www.lennysnewsletter.com/p/building-a-product-led-acquisition)
[^153]: XLRI Prometheus PM Casebook 2025, p.212
[^154]: [Lenny's Podcast, Elena Verna 2.0, 00:09:15](https://www.youtube.com/watch?v=bxghtN-OlJQ&t=555s)
[^155]: IIMC PM Casebook 2023-24, p.19
[^156]: IIMA ProdMan PrepBook 2025-26, p.43
[^157]: IIMA ProdMan PrepBook 2025-26, p.145
[^158]: XLRI Prometheus PM Casebook 2025, p.219
[^159]: Decode and Conquer, Lewis C. Lin, p.130-131
[^160]: [Lenny's Podcast, Sarah Tavel, 01:10:53](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=4253s)
[^161]: FMS ProdSoc Product Casebook 2025-26, p.61
[^162]: [news.aakashg.com](https://news.aakashg.com/p/the-2025-product-strategy-playbook)
[^163]: IIMA ProdMan PrepBook 2025-26, p.137
[^164]: [lennysnewsletter.com](https://lennysnewsletter.com/p/the-ultimate-guide-to-willingness)
[^165]: [lennysnewsletter.com](https://lennysnewsletter.com/p/strategy-blocks-an-operators-guide)
[^166]: FMS ProdSoc Product Casebook 2025-26, p.14
[^167]: IIMA ProdMan PrepBook 2025-26, p.96
[^168]: IIMA ProdMan PrepBook 2025-26, p.202
[^169]: IIMA ProdMan PrepBook 2025-26, p.211
[^170]: IIMA ProdMan PrepBook 2025-26, p.203
[^171]: IIMA ProdMan PrepBook 2025-26, p.129
[^172]: IIMA ProdMan PrepBook 2025-26, p.213
[^173]: [Lenny's Podcast, Gibson Biddle, 00:08:42](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^174]: [Lenny's Podcast, Gibson Biddle, 00:15:03](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^175]: [Lenny's Podcast, Kunal Shah, 00:05:51](https://www.youtube.com/watch?v=EgBOVDzUUAA&t=351s)
[^176]: [Lenny's Podcast, Kunal Shah, 00:07:05](https://www.youtube.com/watch?v=EgBOVDzUUAA&t=425s)
[^177]: IIMA ProdMan PrepBook 2025-26, p.204
[^178]: [bvp.com](https://bvp.com/atlas/scaling-to-100-million)
[^179]: IIMA ProdMan PrepBook 2025-26, p.282
[^180]: [askgib.substack.com](https://askgib.substack.com/p/ask-gib-a-summary-of-my-product-strategy)
[^181]: ISB BTC Handbook 2024, p.79
[^182]: IIMA ProdMan PrepBook 2025-26, p.94
[^183]: IIMA ProdMan PrepBook 2025-26, p.176
[^184]: [forentrepreneurs.com](https://forentrepreneurs.com/saas-metrics-2)
[^185]: [a16z.com](https://a16z.com/16-startup-metrics)
[^186]: IIMA ProdMan PrepBook 2025-26, p.95
[^187]: Decode and Conquer, Lewis C. Lin, p.126-127
[^188]: IIMA ProdMan PrepBook 2025-26, p.280
[^189]: IIMA ProdMan PrepBook 2025-26, p.214
[^190]: IIMA ProdMan PrepBook 2025-26, p.79
[^191]: FMS ProdSoc Product Casebook 2025-26, p.33
[^192]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.8
[^193]: [news.aakashg.com](https://news.aakashg.com/p/strategy-in-1-day-week-month)
[^194]: IIMA ProdMan PrepBook 2025-26, p.152
[^195]: [umbrex.com](https://umbrex.com/?p=241321)
[^196]: IIMA ProdMan PrepBook 2025-26, p.201
[^197]: [tryexponent.com](https://tryexponent.com/blog/product-strategy-tools)
[^198]: IIMA ProdMan PrepBook 2025-26, p.212
[^199]: IIMA ProdMan PrepBook 2025-26, p.135
[^200]: IIMA ProdMan PrepBook 2025-26, p.122
[^201]: FMS ProdSoc Product Casebook 2025-26, p.30
[^202]: ISB BTC Handbook 2024, p.38
[^203]: IIMA ProdMan PrepBook 2025-26, p.125
[^204]: FMS ProdSoc Product Casebook 2025-26, p.35-36
[^205]: IIMA ProdMan PrepBook 2025-26, p.84
[^206]: IIMA ProdMan PrepBook 2025-26, p.86
[^207]: IIMA ProdMan PrepBook 2025-26, p.87
[^208]: FMS ProdSoc Product Casebook 2025-26, p.43
[^209]: [aws.amazon.com](https://aws.amazon.com/caching)
[^210]: [martin.kleppmann.com](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html)
[^211]: [allthingsdistributed.com](https://allthingsdistributed.com/2008/12/eventually_consistent.html)
[^212]: IIMA ProdMan PrepBook 2025-26, p.124
[^213]: XLRI Prometheus PM Casebook 2025, p.186
[^214]: IIMA ProdMan PrepBook 2025-26, p.78
[^215]: ISB BTC Handbook 2024, p.87
[^216]: FMS ProdSoc Product Casebook 2025-26, p.164
[^217]: [postgresql.org](https://postgresql.org/docs/current/indexes-intro.html)
[^218]: XLRI Prometheus PM Casebook 2025, p.23
[^219]: XLRI Prometheus PM Casebook 2025, p.26
[^220]: IIMA ProdMan PrepBook 2025-26, p.127
[^221]: [sre.google](https://sre.google/sre-book/monitoring-distributed-systems)
[^222]: IIMA ProdMan PrepBook 2025-26, p.126
[^223]: XLRI Prometheus PM Casebook 2025, p.18
[^224]: IIMA ProdMan PrepBook 2025-26, p.89-90
[^225]: FMS ProdSoc Product Casebook 2025-26, p.42
[^226]: FMS ProdSoc Product Casebook 2025-26, p.28
[^227]: Decode and Conquer, Lewis C. Lin, p.107-108
[^228]: IIMA ProdMan PrepBook 2025-26, p.117
[^229]: IIMA ProdMan PrepBook 2025-26, p.119
[^230]: IIMA ProdMan PrepBook 2025-26, p.81
[^231]: [aws.amazon.com](https://aws.amazon.com/message-queue)
[^232]: IIMA ProdMan PrepBook 2025-26, p.23
[^233]: [mentorcruise.com](https://mentorcruise.com/blog/systems-design-is-now-a-pm-interview-and-how-to-prepare-for-it-56e07)
[^234]: XLRI Prometheus PM Casebook 2025, p.151
[^235]: IIMA ProdMan PrepBook 2025-26, p.134
[^236]: IIMA ProdMan PrepBook 2025-26, p.160
[^237]: FMS ProdSoc Product Casebook 2025-26, p.36
[^238]: [aws.amazon.com](https://aws.amazon.com/what-is/restful-api)
[^239]: IIMB One Stop ConceptBook, p.75-77
[^240]: FMS ProdSoc Product Casebook 2025-26, p.29
[^241]: IIMA ProdMan PrepBook 2025-26, p.120-121
[^242]: IIMA ProdMan PrepBook 2025-26, p.80
[^243]: IIMA ProdMan PrepBook 2025-26, p.184
[^244]: XLRI Prometheus PM Casebook 2025, p.27
[^245]: XLRI Prometheus PM Casebook 2025, p.30
[^246]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:09:53](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=593s)
[^247]: IIMA ProdMan PrepBook 2025-26, p.113
[^248]: XLRI Prometheus PM Casebook 2025, p.15
[^249]: [huyenchip.com](https://huyenchip.com/2025/01/07/agents.html)
[^250]: XLRI Prometheus PM Casebook 2025, p.14
[^251]: IIMA ProdMan PrepBook 2025-26, p.183
[^252]: [ibm.com](https://ibm.com/think/topics/bias-variance-tradeoff)
[^253]: IIMA ProdMan PrepBook 2025-26, p.102
[^254]: IIMA ProdMan PrepBook 2025-26, p.65
[^255]: [developers.google.com](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)
[^256]: [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[^257]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:48:08](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=2888s)
[^258]: [huyenchip.com](https://huyenchip.com/2023/04/11/llm-engineering.html)
[^259]: ISB Software Product Management course, session 10
[^260]: IIMA ProdMan PrepBook 2025-26, p.64
[^261]: IIMA ProdMan PrepBook 2025-26, p.68
[^262]: IIMA ProdMan PrepBook 2025-26, p.70
[^263]: IIMA ProdMan PrepBook 2025-26, p.99
[^264]: [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/embeddings)
[^265]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:17:07](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1027s)
[^266]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:25:41](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1541s)
[^267]: [anthropic.com](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)
[^268]: IIMA ProdMan PrepBook 2025-26, p.182
[^269]: IIMA ProdMan PrepBook 2025-26, p.71
[^270]: IIMA ProdMan PrepBook 2025-26, p.181
[^271]: XLRI Prometheus PM Casebook 2025, p.16
[^272]: [huyenchip.com](https://huyenchip.com/2024/07/25/genai-platform.html)
[^273]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:29:48](https://www.youtube.com/watch?v=J9982NLmTXg&t=1788s)
[^274]: IIMA ProdMan PrepBook 2025-26, p.109
[^275]: [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
[^276]: [anthropic.com](https://anthropic.com/news/contextual-retrieval)
[^277]: [genai.owasp.org](https://genai.owasp.org/llmrisk/llm01-prompt-injection)
[^278]: FMS ProdSoc Product Casebook 2025-26, p.38
[^279]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:50:49](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3049s)
[^280]: XLRI Prometheus PM Casebook 2025, p.20
[^281]: IIMA ProdMan PrepBook 2025-26, p.110
[^282]: [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/getting-started/intro)
[^283]: IIMA ProdMan PrepBook 2025-26, p.101
[^284]: IIMA ProdMan PrepBook 2025-26, p.66
[^285]: [developers.google.com](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting)
[^286]: [pair.withgoogle.com](https://pair.withgoogle.com/chapter/user-needs)
[^287]: [microsoft.com](https://microsoft.com/en-us/haxtoolkit/ai-guidelines)
[^288]: XLRI Prometheus PM Casebook 2025, p.17
[^289]: [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)
[^290]: IIMA ProdMan PrepBook 2025-26, p.67
[^291]: IIMA ProdMan PrepBook 2025-26, p.108
[^292]: [eugeneyan.com](https://eugeneyan.com/writing/llm-patterns)
[^293]: [ibm.com](https://ibm.com/think/topics/supervised-vs-unsupervised-learning)
[^294]: IIMA ProdMan PrepBook 2025-26, p.100
[^295]: [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency)
[^296]: [help.openai.com](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
[^297]: IIMA ProdMan PrepBook 2025-26, p.111
[^298]: [platform.claude.com](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
[^299]: IIMA ProdMan PrepBook 2025-26, p.114
[^300]: [anthropic.com](https://anthropic.com/engineering/building-effective-agents)
[^301]: [cms.gov](https://cms.gov/medicare/quality-initiatives-patient-assessment-instruments/value-based-programs/hrrp/hospital-readmission-reduction-program)
[^302]: IIMA ProdMan PrepBook 2025-26, p.136
[^303]: IIMA ProdMan PrepBook 2025-26, p.169
[^304]: IIMA ProdMan PrepBook 2025-26, p.171
[^305]: [abhaysahukar.substack.com](https://abhaysahukar.substack.com/p/understanding-the-hospital-sector-3bb)
[^306]: IIMA ProdMan PrepBook 2025-26, p.133
[^307]: [business.phonepe.com](https://business.phonepe.com/articles/how-to-boost-your-transaction-success-rate-and-reduce-payment-failures)
[^308]: [d91labs.substack.com](https://d91labs.substack.com/p/why-upi-success-rate-matters)
[^309]: IIMA ProdMan PrepBook 2025-26, p.173
[^310]: [pqaalliance.org](https://pqaalliance.org/assets/docs/PQA_PDC-CMP-PH_Rationale.pdf)
[^311]: IIMA ProdMan PrepBook 2025-26, p.172
[^312]: IIMA ProdMan PrepBook 2025-26, p.130
[^313]: IIMA ProdMan PrepBook 2025-26, p.170
[^314]: XLRI Prometheus PM Casebook 2025, p.97
[^315]: Decode and Conquer, Lewis C. Lin, ch.10
[^316]: [aced.io](https://aced.io/blog/meta-behavioral-interviews)
[^317]: [news.aakashg.com](https://news.aakashg.com/p/conquer-behavioral-interviews-forever)
[^318]: ISB BTC Handbook 2024, p.30
[^319]: Decode and Conquer, Lewis C. Lin, ch.16
[^320]: IIMA ProdMan PrepBook 2025-26, p.187
[^321]: IIMB One Stop ConceptBook, p.61
[^322]: ISB BTC session notes: winning product case competitions 2026, p.6
[^323]: ISB BTC session notes: winning product case competitions 2026, p.8
[^324]: IIMA ProdMan PrepBook 2025-26, p.21
[^325]: IIMB One Stop ConceptBook, p.20
[^326]: IIMB One Stop ConceptBook, p.51
[^327]: IIMA ProdMan PrepBook 2025-26, p.216
[^328]: XLRI Prometheus PM Casebook 2025, p.220
[^329]: IIMA ProdMan PrepBook 2025-26, p.146
[^330]: Decode and Conquer, Lewis C. Lin, p.208-211
[^331]: Decode and Conquer, Lewis C. Lin, ch.11
[^332]: ISB BTC Handbook 2024, p.19
[^333]: ISB BTC Handbook 2024, p.22
[^334]: [lennysnewsletter.com](https://lennysnewsletter.com/p/the-definitive-guide-to-mastering)
[^335]: Decode and Conquer, Lewis C. Lin, p.23
[^336]: ISB BTC Handbook 2024, p.20
[^337]: IIMA ProdMan PrepBook 2025-26, p.186
[^338]: [aced.io](https://aced.io/courses/product-sense-case-studies-questions/analytical-rubric)
[^339]: [news.aakashg.com](https://news.aakashg.com/p/the-ultimate-guide-interview-homework-d6c)
[^340]: [news.aakashg.com](https://news.aakashg.com/p/presentation-pm)
[^341]: ISB BTC Handbook 2024, p.48
[^342]: IIMB One Stop ConceptBook, p.17
[^343]: IIMB One Stop ConceptBook, p.41
[^344]: XLRI Prometheus PM Casebook 2025, p.78
[^345]: XLRI Prometheus PM Casebook 2025, p.79
[^346]: XLRI Prometheus PM Casebook 2025, p.81
[^347]: XLRI Prometheus PM Casebook 2025, p.211
[^348]: IIMC PM Casebook 2023-24, p.11
[^349]: IIMA ProdMan PrepBook 2025-26, p.192
[^350]: IIMA ProdMan PrepBook 2025-26, p.195
[^351]: Decode and Conquer, Lewis C. Lin, p.100
[^352]: Decode and Conquer, Lewis C. Lin, p.104
[^353]: ISB BTC Handbook 2024, p.17
[^354]: [aced.io](https://aced.io/blog/product-sense)
[^355]: [aced.io](https://aced.io/blog/product-sense-interview)
[^356]: XLRI Prometheus PM Casebook 2025, p.90
[^357]: XLRI Prometheus PM Casebook 2025, p.50
[^358]: XLRI Prometheus PM Casebook 2025, p.217
[^359]: IIMB One Stop ConceptBook, p.60
[^360]: Decode and Conquer, Lewis C. Lin, p.208
[^361]: Decode and Conquer, Lewis C. Lin, p.204
[^362]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.4
[^363]: ISB BTC Handbook 2024, p.27
[^364]: Decode and Conquer, Lewis C. Lin, ch.12
[^365]: [igotanoffer.com](https://igotanoffer.com/blogs/product-manager/technical-interview-questions)
[^366]: Decode and Conquer, Lewis C. Lin, p.187
[^367]: [sre.google](https://sre.google/sre-book/service-level-objectives)
