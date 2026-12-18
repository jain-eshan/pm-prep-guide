---
id: r1-discovery-and-design-frameworks
title: Discovery and design frameworks
section: look-up
order: 2
minutes: 120
level: reference
status: researched-unchecked
as_of: 2026-10-11
summary: One shelf of 42 cards that teach you how to research users, frame the problem, test an idea, design and critique a product, and answer design, improve and favourite-product questions, with CIRCLES set out in full.
prereqs: []
group: shelf
tags: [frameworks, discovery, design, reference]
---

# Discovery and design frameworks

Read the shelf in order the first time, then jump by question. It runs in five groups: research and discovery (User research methods to Problem-solution fit), framing the idea (Working backwards to Innovation pipeline), the design process (Double Diamond to Fogg behavior model), critique (Usability heuristics to Product teardown method), and interview answers (Product sense to Favourite product answer). Every mini example is made up and every number in one is illustrative. A card that cites a book gives the printed page, so you can open the page and check it.

## Which framework for which question

| If the question sounds like | Start with | Then reach for |
|---|---|---|
| "Design X for Y" or "Build a product for..." | [CIRCLES](#r1-discovery-and-design-frameworks~circles), or [BUS framework](#r1-discovery-and-design-frameworks~bus-framework) when the prompt names a metric | [Personas and segments](#r1-discovery-and-design-frameworks~personas-and-segments), [User journey map](#r1-discovery-and-design-frameworks~user-journey-map), [MVP types](#r1-discovery-and-design-frameworks~mvp-types) |
| "How would you improve X?" | [Improve a product](#r1-discovery-and-design-frameworks~improve-a-product) | [Product teardown method](#r1-discovery-and-design-frameworks~product-teardown-method), [CIRCLES](#r1-discovery-and-design-frameworks~circles) |
| "Critique app X" or "What do you dislike about it?" | [App critique scorecard](#r1-discovery-and-design-frameworks~app-critique-scorecard) | [Usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics), [Rams design scorecard](#r1-discovery-and-design-frameworks~rams-design-scorecard) |
| "What is your favourite product?" | [Favourite product answer](#r1-discovery-and-design-frameworks~favourite-product-answer) | [Improve a product](#r1-discovery-and-design-frameworks~improve-a-product) |
| "How would you research or validate this?" | [User research methods](#r1-discovery-and-design-frameworks~user-research-methods) | [Mom Test interviewing](#r1-discovery-and-design-frameworks~mom-test-interviewing), [Assumption testing](#r1-discovery-and-design-frameworks~assumption-testing), [Four product risks](#r1-discovery-and-design-frameworks~four-product-risks) |
| "Why do users not switch, adopt or come back?" | [Forces of progress](#r1-discovery-and-design-frameworks~forces-of-progress) | [JTBD](#r1-discovery-and-design-frameworks~jtbd), [Hook model](#r1-discovery-and-design-frameworks~hook-model), [Fogg behavior model](#r1-discovery-and-design-frameworks~fogg-behavior-model) |
| "Is this idea a business?" | [Lean canvas](#r1-discovery-and-design-frameworks~lean-canvas) | [Business Model Canvas](#r1-discovery-and-design-frameworks~business-model-canvas), [Value proposition canvas](#r1-discovery-and-design-frameworks~value-proposition-canvas), [Feasibility desirability viability](#r1-discovery-and-design-frameworks~feasibility-desirability-viability) |
| "Should we build this big bet?" | [Working backwards](#r1-discovery-and-design-frameworks~working-backwards) | [Four product risks](#r1-discovery-and-design-frameworks~four-product-risks), [Foundation Sprint](#r1-discovery-and-design-frameworks~foundation-sprint) |
| "How does your team handle a fuzzy problem?" | [Double Diamond](#r1-discovery-and-design-frameworks~double-diamond) | [Design thinking](#r1-discovery-and-design-frameworks~design-thinking), [Design sprint](#r1-discovery-and-design-frameworks~design-sprint), [Opportunity solution tree](#r1-discovery-and-design-frameworks~opportunity-solution-tree) |
| "What would you build first?" | [MVP types](#r1-discovery-and-design-frameworks~mvp-types) | [Story map](#r1-discovery-and-design-frameworks~story-map), [Minimum lovable product](#r1-discovery-and-design-frameworks~minimum-lovable-product) |
| "What makes a good PM answer here?" | [Product sense](#r1-discovery-and-design-frameworks~product-sense) | [CIRCLES](#r1-discovery-and-design-frameworks~circles) |

## User research methods

**What it is.** The ways you learn what users do and why, before you design for them. Sort any method on two axes: attitudinal (what people say) against behavioural (what they do), and qualitative (why, and how to fix it) against quantitative (how many). Most questions need a mix, and teams over-use the one or two methods they already know.[^1][^2][^3]

**Use it when.** You are about to claim a pain point, or the interviewer asks how you would validate one. **Skip it when.** The prompt hands you the user and the problem. Name the research you would run in one line and move on.

**How, step by step.**
1. Write the question as a hypothesis: "This type of customer is most frustrated about [goal] because [why]."[^2]
2. Start with secondary research and competitor analysis to learn the context and the gaps, then go primary. IIMA lists ethnographic studies, focus groups, diary studies, cultural probes, surveys, interviews and expert consultations.[^3]
3. Match the method to the stage of work. Strategise with field studies, diary studies, interviews and surveys. Design with card sorting, tree testing and usability tests. Launch and assess with benchmarks, A/B tests and analytics.[^1]
4. Recruit people who match your segment, including people who dropped out. Talking only to survivors skews the picture.[^2]
5. Ask for stories, not opinions. The craft is in [Mom Test interviewing](#r1-discovery-and-design-frameworks~mom-test-interviewing).
6. Cluster the notes and name the needs. See [Ideation and KJ method](#r1-discovery-and-design-frameworks~ideation-and-kj-method).[^3]
7. Once a prototype exists, stop asking and start watching: observe use, listen, then add A/B tests or a heuristic review.[^4]

**Formula or scale.** How many people to talk to. These are rules of thumb, and the real stop rule is saturation: stop when answers repeat.

| Source | Number | Note |
|---|---|---|
| SWPM S2 | Plan 10, expect 6 to 8 good ones | Returns fade after 10 to 15[^2] |
| Aakash Gupta | 5 to 8 target users | About past behaviour[^5] |
| Bob Moesta | Forces repeat at 7 or 8; he runs 10 to 12 | Prefers two rounds of 12 to one of 24[^6] |
| Shaun Clowes | 7 to 14 | His own claim, not checked[^7] |
| Melissa Tan | 5 target users, think-aloud | Early onboarding usability, low traffic[^8] |

**Mini example.** A teleconsult app sees 4 in 10 patients skip the second visit (invented). Analytics tell you where the drop is, not why. You interview 10 patients in Nashik, and 7 interviews are usable. Five describe losing a day's wage to the follow-up. The need is "check progress without travelling", not "better reminders".

**What each source adds.**
- **Judd Antin** splits research by altitude. Macro covers market and strategy, micro covers usability and test reading, and the middle range is general "how do users feel" work tied to no decision. He says teams over-invest in the middle.[^9]
- **Marty Cagan** says evidence runs from a few users' opinions to significant live tests, and the expensive end is for high-risk, high-consequence calls only.[^10]
- **IIMA** separates explicit needs from latent ones. People state the first, and the PM's harder job is the unstated problem.[^11]
- **XLRI** shows behavioural data as its own method: funnel and journey tools show where users drop, review analysis shows pain in customers' own words. Run both and compare.[^12]
- **BTC-CC** says light primary research counts as evidence on a case-comp slide. A Google Form sent to friends or a few interviews shows you checked the ground.[^13]
- **IIMB-CB** gives Google's rule: observe users in their natural setting before you fix the problem, because intuition carries bias.[^14]

**Where sources disagree.** Sample size, as the table shows. Quote your own number and say you would stop when answers repeat.

**In the interview.** The interviewer is checking that you separate learning from solving. Name the method in one or two lines, right after you state a pain point (about 20 seconds). Expect "How many users would you talk to?" Answer: "Eight to ten per segment, and I stop when answers repeat."

**Traps.**
- Leading questions ("Did you take CAT or GMAT?" assumes two answers). **Fix:** ask open questions about the last time.[^2]
- Treating a survey as discovery. **Fix:** a survey confirms what you already thought to ask.
- Leaning on one favourite method. **Fix:** pair a what (analytics) with a why (interviews).[^15]

::: say
"Before I pick a feature, I'd talk to eight to ten patients and ask each to walk me through the last time they went for a follow-up."
:::

**Go deeper.**
- [nngroup.com](https://nngroup.com/articles/which-ux-research-methods): the best single map of methods and when to pick each, article
- IIMA ProdMan PrepBook 2025-26, p.59: the method list and the affinity step, casebook page
- XLRI Prometheus PM Casebook 2025, p.206: a hypothesis-to-concept chain that ends in an effort-impact matrix, casebook page
- [svpg.com](https://svpg.com/discovery-judgement): how much evidence each risk needs, essay
- [Lenny's Podcast, Judd Antin, 00:08:46](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=526s): which research is worth funding, podcast
- [nngroup.com](https://nngroup.com/articles/ux-research-cheat-sheet): stage-by-stage cheat sheet, article

## Mom Test interviewing

**What it is.** A set of rules that make a customer interview produce facts instead of compliments. The idea: people are polite, so a question that mentions your idea gets a kind lie, while a question about their own life gets the truth. The rules below come from a third-party book report and from practitioners, not from the book itself.[^16]

**Use it when.** You run discovery interviews or must describe how you would. **Skip it when.** You already have behavioural data that answers the question. Use the interview only to explain it.

**How, step by step.**
1. Keep two questions apart. The research question is what you want to learn. The interview question is what you actually ask. Teresa Torres sets the scope of the story to the outcome you own: a mobile team asks about the last time someone watched on the go.[^17]
2. Open low-stakes: "Walk me through a typical day."[^18]
3. Ask about one specific past event: "Tell me about the last time you..." Then ask what happened next, and why.[^19]
4. Talk about their life, not your idea. Talk less than they do.[^16]
5. Dig past surface reasons. Moesta says early answers are polite reasons, then comes a fantasy or nightmare layer, then what actually happened. Keep saying "tell me more, give me an example" until the person hits the edge of their language.[^20]
6. Close on commitment. Compliments, vague "maybes" and future promises are fluff. Look for time, reputation or money given, or a next step taken.[^16]

**Mini example.** You test a Rs 99 monthly refill reminder for diabetic parents (invented). Weak: "Would you use a reminder app?" Strong: "When did you last run out of tablets? What happened that day? What did you do about it?" The strong version surfaces a daughter in Pune who phones the pharmacy every month. Her cost is the call, not forgetting.

**What each source adds.**
- **Teresa Torres** says a good interview feels like a chat with a friend, not a 50-question protocol. Do not force a story on someone who has none.[^21][^17]
- **Bob Moesta** skips the discussion guide and uses pushes, pulls, anxieties and habits as the frame. He found that surveyed buyers said they wanted energy-efficient homes and then paid for finished basements. Segment on what people trade, not on what they wish.[^22][^23]
- **NN/g** adds a pilot interview, and warns that self-report is limited by forgetting and by the wish to look good. Pair interviews with observation or analytics.[^18]

**Where sources disagree.** When to stop. The Mom Test report says when meetings stop teaching you, often after 3 to 5. Moesta runs 10 to 12. Both are rules of thumb.[^16]

**In the interview.** You are showing you can tell evidence from politeness. Place it when you describe validation, about 30 seconds. Expect "What would you ask?" Answer with one past-event question and one commitment check.

**Traps.**
- Pitching your idea mid-interview. **Fix:** hold it back until the last five minutes, if at all.
- Treating "I would pay for that" as demand. **Fix:** ask what they paid last time, or ask them to commit time or money now.
- Turning the interview into a feature-request form. **Fix:** ask about the problem and the workaround.[^5]

::: say
"I won't ask whether they'd use it. I'll ask about the last time it went wrong and what they did about it."
:::

**Go deeper.**
- [Lenny's Podcast, Teresa Torres, 00:36:46](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=2206s): a live role-play of a story interview, podcast
- [producttalk.org](https://producttalk.org/best-customer-interview-questions): from research question to interview question, article
- [mtlynch.io](https://mtlynch.io/book-reports/the-mom-test): the rules in one page (third-party report), article
- [nngroup.com](https://nngroup.com/articles/user-interviews): guide, rapport and probing, article
- [Lenny's Podcast, Bob Moesta, 00:29:07](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=1747s): no discussion guide and how to dig, podcast

## Discovery anti-patterns

**What it is.** A list of the ways product discovery goes wrong, from SVPG. It gives you "common mistakes" language for any answer about how a good team learns.[^15]

**Use it when.** The interviewer asks how a team should validate an idea, or what you would do differently from last time. **Skip it when.** You are inside a timed design answer.

**How, step by step.**
1. Name the six patterns: confirmation-biased discovery, product-as-prototype, partial-team discovery, one-dimensional discovery, big-bang discovery and outsourced discovery.[^15]
2. Pair each with its fix, using SVPG's principles: keep an open mind, test value and viability risk, work cross-functionally, test the hypotheses most likely to fail, favour fast learning over reusable code, mix methods, keep a weekly rhythm.[^15]

| Anti-pattern | What it looks like | Fix |
|---|---|---|
| Confirmation-biased | Only tests what you already believe | Test the hypothesis most likely to fail |
| Product-as-prototype | Codes an early product and calls it an MVP, then gets attached to it | Use cheap prototypes, aim for learning speed[^15] |
| Partial-team | Only the PM does discovery | Bring design and engineering in |
| One-dimensional | One favourite technique. A/B tests show what, not why. Usability tests show can use, not will use or buy. Surveys drift into asking customers what to build | Mix methods, run a customer test every week[^15] |
| Big-bang | Months of research, then one launch | Weekly rhythm of small tests |
| Outsourced | Research done by someone far from the decision | Keep the decision-makers in the room |

The first, third, fifth and sixth rows are my reading of the pattern names against SVPG's principles. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Mini example.** A Razorpay-style team builds a payment-links beta in code, calls it an MVP, and then argues for a month against changing the checkout because "we already built it". Fix: a clickable fake shown to 8 merchants first.

**What each source adds.**
- **Marty Cagan** says feature teams think they do discovery but do design and some usability testing. Real discovery tests value and viability, so the team must own those risks.[^24]
- **Teresa Torres** says everything in the backlog is a bet, so do not freeze delivery until discovery ends. Keep betting and run discovery beside it.[^25]

**In the interview.** The interviewer is checking judgement about process. Use it as a closing line on validation (15 seconds). Expect "What would you do if the team resists?" Answer: show one cheap test result, not an argument.

**Traps.**
- Reciting all six. **Fix:** name the one that fits the story.
- Calling any waitlist an MVP. **Fix:** see [MVP types](#r1-discovery-and-design-frameworks~mvp-types).

::: say
"I'd avoid doing discovery with one technique. An A/B test tells me what happened, and I'd still need five conversations to learn why."
:::

**Go deeper.**
- [svpg.com](https://svpg.com/product-discovery-anti-patterns): the six patterns and the principles (Chris Jones, 4 Apr 2017), essay
- [svpg.com](https://svpg.com/product-discovery-series): index of SVPG's discovery pieces, index
- [svpg.com](https://svpg.com/discovery-vs-delivery): why discovery comes before a production build, essay
- [svpg.com](https://svpg.com/product-vs-feature-teams): what real discovery tests, essay

## Personas and segments

**What it is.** A segment is a group of users who share a trait you can slice a market by, such as profession, city or behaviour. A persona is one named, invented person who stands for a cluster of users with the same goal, built from research, with only the details that change design decisions.[^26][^27]

**Use it when.** Any design or improve question, after scoping. **Skip it when.** The interviewer names the user. Confirm the persona in one line and go to needs.

**How, step by step.**
1. Map the players around the product (the ecosystem), choose the one you design for, then cut that group on two axes that change the problem. Common cuts are demographic, geography, profession and psychographic.[^28][^29]
2. Check that the segments do not overlap and together cover the group (MECE).[^30]
3. Name each box by its defining trait. Prefer motivation-based segments to shallow demographics.
4. Pick one with a reason: market size and extent of unmet need, or a business reason such as revenue first. Rank on reach and how underserved the group is.[^31][^32]
5. Write the persona card: name with a tag line, behaviours, demographics, needs and goals. Draw it, since the interviewer may not know your group.[^33]
6. Stay with that persona when you reach pain points. Drifting to another segment is a common slip.[^34]

**Formula or scale.** How many personas to list.

| Source | List | Note |
|---|---|---|
| IIMA PrepBook p.13[^26] | 3 to 4 | Research-backed picture[^26] |
| IIMA PrepBook p.190[^35] | 2 to 3 | Relatable, with a name[^35] |
| IIMB Sigma casebook p.9[^36] | At least 3 | Demographics and psychographics[^36] |
| D&C | Build for one | The rule is about the final choice, not the list[^33] |

**Mini example.** A medicine-reminder app for people over 60. Axes: lives alone or with family, and uses a smartphone alone or needs help. You pick "lives alone, WhatsApp only". Persona: Savitri, 68, retired teacher in Nashik, five tablets a day, uses WhatsApp but not UPI. Goal: never miss the evening BP tablet without phoning her daughter.

**What each source adds.**
- **IIMA** names six persona types: primary, secondary, supplemental, customer (the buyer), served (indirectly affected) and negative (explicitly excluded). A negative persona is a clean way to say who you are not building for. It also lets you defend the roadmap with a persona: "Feature X matters because Persona A struggles with Y."[^37][^26]
- **XLRI** widens the list to stakeholders who are not users (engineering, sales, legal), and says to ask the interviewer which persona to focus on. In two-sided products, count the company as a user.[^38][^39]
- **D&C** shows a route to personas: name the verb the product serves, then ask who does that verb most urgently.[^40]
- **NN/g** says personas fail when they are made and never used, built in a silo, or have no defined goal. Scope must match the goal.[^41]
- **Gia Laudi and Intercom** drop the persona and define the customer by job and outcome. Two people can match on demographics and live very different lives.[^42][^43]
- **Shreyas Doshi** warns that generic axes such as SMB against enterprise are often useless. Tailor the axes to the product.[^44]

**Where sources disagree.** Persona count, as above. Whether to keep personas at all: Intercom says drop them, NN/g says keep them and fix how they are made.[^45] The safe move in an interview is a persona written by situation and motivation, which satisfies both.

**In the interview.** The interviewer is checking that your choice follows from your goal. An ISB interviewer pressed one candidate on why a segment was chosen and expected the reasoning to follow from the stated goal.[^46] Spend 3 to 5 minutes here (Erez gives segmentation 8 to 10 in a 45-minute slot). Expect "Why not the other group?" Answer with the goal, then size.

**Traps.**
- A persona written as a demographic ("urban male, 25"). **Fix:** write goal and situation.[^47]
- Serving every persona you listed. **Fix:** pick one and say why.
- Forgetting that the payer may differ from the user. **Fix:** name both.[^37]

::: say
"I'll cut this by living situation and phone comfort. That gives four groups. I'm choosing the one who lives alone and only uses WhatsApp, because she has no backup."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.61: the six persona types, casebook page
- Decode and Conquer, Lewis C. Lin, p.24: the persona card and why to choose one, book page
- IIMB One Stop ConceptBook, p.16-17: segmenting with a MECE check, casebook page
- [lennysnewsletter.com](https://lennysnewsletter.com/p/the-definitive-guide-to-mastering): segmentation inside a product sense answer, with worked examples, article
- [nngroup.com](https://nngroup.com/articles/why-personas-fail): why personas fail and how to fix it, article
- [nngroup.com](https://nngroup.com/articles/personas-jobs-be-done): how personas and jobs fit together, article

## Empathy map

**What it is.** A one-page grid for one user in one situation, with four quadrants: says, thinks, does, feels. The value is in the gaps between quadrants, above all between what people say and what they do. The grid came out of XPLANE: creative director Scott Matthews drew "big head" caricatures in the mid-2000s, and founder Dave Gray refined them into the Empathy Map, published in the 2010 book Gamestorming.[^48]

**Use it when.** You have a handful of interview notes and need to see what is missing before you write needs. **Skip it when.** You have no research at all. Every quadrant becomes a guess. In a live answer, say the contradiction in one sentence instead of drawing a grid.

**How, step by step.**
1. Choose one persona in one situation.
2. Fill "says" with verbatim quotes and "does" with behaviour you observed, not behaviour they described.[^49]
3. Fill "thinks" and "feels" by inference, and mark them as inferences. Write "feels" as an adjective plus a short reason.
4. Trace every note to evidence (an interview, a diary entry, a support ticket). If it traces to nothing, label it an assumption. An empty quadrant means you need more research.[^49]
5. Underline every place where says and does disagree, and turn each into a need.

**Mini example.** Aman, 24, first-time investor in Indore, sees his portfolio down 8 percent (invented). Says: "I'm in this for the long term." Does: opens the Zerodha app 15 times a day. Thinks: "Everyone else is making money." Feels: anxious, because the red number looks like a verdict. The need is calm reassurance at the moment of loss, not more charts.

**What each source adds.**
- **NN/g** says team members write notes alone first to avoid anchoring, then cluster, name clusters and discuss outliers. Date and version the map. An aggregate map of a segment can start a persona but does not replace one.[^49]
- **XPLANE** starts with who the audience is and what you want them to do, and adds hears and sees. It usually makes two or three maps, one per key role.[^48]
- **XLRI** writes each persona's need as a first-person statement, and asks you to attach the emotion at each touchpoint, which is the "feels" quadrant in sequence form.[^50][^51]
- **Teresa Torres** says fast answers to direct questions do not match behaviour, so fill "does" from a recalled story.[^52]

**Where sources disagree.** Quadrant count: NN/g uses four, XPLANE's version adds hears and sees and pains and gains. IIMB-CB lists the empathy map as a way to prioritise personas, which is a loose reading, because it deepens one user rather than ranking several.[^53]

**In the interview.** The interviewer is checking that you notice contradictions. Do not draw the grid. State the say-versus-do gap in one sentence (15 seconds), right before you name a need. Expect "How do you know?" Answer with the research you would run.

**Traps.**
- Generic words in the grid ("busy", "wants quality"). **Fix:** use a quote or an observed act.
- Treating feelings as facts. **Fix:** mark them as hypotheses.
- One map for a whole segment. **Fix:** one user, one situation.

::: say
"He says long term but checks fifteen times a day. So the need isn't more data, it's reassurance when the number is red."
:::

**Go deeper.**
- [nngroup.com](https://nngroup.com/articles/empathy-mapping): how to build one properly, article
- [xplane.com](https://xplane.com/the-empathy-map-a-human-centered-tool-for-understanding-how-your-audience-thinks): origin and the who-and-do framing, article
- XLRI Prometheus PM Casebook 2025, p.36: first-person need statements per persona, casebook page
- [nngroup.com](https://nngroup.com/articles/journey-mapping-101): the sequence-based companion, article

## User journey map

**What it is.** A timeline of what one persona does, thinks and feels from the first trigger to the aftermath, with the painful steps marked. It tells you where in the experience to dig. In an interview, build it, check it with the interviewer, and only then name pain points.[^54][^55]

**Use it when.** You need to find where friction lives in a design or improve question. **Skip it when.** The problem is already one screen or one step. Name that step and go.

**How, step by step.**
1. Drop your PM hat and put on the user's. Fix the intention first, because the journey differs for each intention.[^51]
2. Pick the stage frame. Before, during and after use is the plainest. [Five Es experience](#r1-discovery-and-design-frameworks~five-es-experience) is the ISB frame. Moesta's six phases (first thought, passive looking, active looking, deciding, first use, ongoing use) suit a purchase or switch.[^51][^36][^56]
3. List what the persona does in each stage, in small steps, including steps outside your product. Before use, note the trigger and the alternatives considered. After use, note what continues: notifications, invoice, support.[^51]
4. Add touchpoints and the emotion at each one, and draw the emotion line.[^55]
5. Circle the points of maximum friction and end with about three crisp problems. Rank them by impact, resources and complexity.[^57]
6. Check the journey with the interviewer before you go on.[^54]

**Mini example.** Booking a train ticket for parents on IRCTC. Trigger: a festival date. Search: easy. Passenger details: tedious, low mood. Payment: fails twice, lowest. Waitlist: anxious. After: no clear update on confirmation chances. You choose payment failure and waitlist anxiety.

**What each source adds.**
- **NN/g** lists the parts of a journey map: actor (one point of view per map), scenario and expectations, phases, actions, mindsets, emotion line, opportunities. Mindsets should be real quotes. Attach each opportunity to an owner and a metric, or the map changes nothing.[^55]
- **Ben Erez** wants a day-in-the-life journey for the chosen persona. A generic pre, during, post journey is a listed mistake.[^28]
- **XLRI** says to build one linear path with no branches when you diagnose a drop, find the step where it starts, and ask whether the layout there changed. Retell your recommendation as a journey at the end.[^58][^59]
- **Bill Carr** says map the whole experience, then ask how you would measure speed, quality and ease at each step. Those become input metrics.[^60]
- **IIMA** prints ready stage templates for patient, provider and chronic-care journeys, and for PLG, enterprise-buyer and edtech journeys. Use them to seed a journey.[^61][^62]
- **BTC-HB** shows what skipping it costs: a candidate who skipped the journey chose minor pain points and had to defend every feature.[^63]

**Where sources disagree.** XLRI offers before, during, after as the simplest frame. Erez calls a generic pre, during, post journey a weak move. Reconcile: use the three stages only to place the trigger, then fill each with the persona's own actions and emotions. IIMB-S wants the journey before problem selection, but D&C's CIRCLES has no journey step.[^64]

**In the interview.** The interviewer is checking that your pain points come from somewhere. Place it between persona and needs, about 3 minutes. Expect "Why that step?" Answer with the emotion low point and how often it happens.

**Traps.**
- Only in-app steps. **Fix:** start before the app opens.
- No emotions, so no peak to pick. **Fix:** mark each stage high or low.
- An average user. **Fix:** map your chosen persona only.

::: say
"Let me walk her through the trip from the moment the festival date is fixed. I'd like to check that I have the steps right before I pick the worst one."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.40: the before, during, after frame with touchpoints, casebook page
- IIMB Sigma PM Casebook 2025-26, p.8-9: journey-first design approach, casebook pages
- IIMA ProdMan PrepBook 2025-26, p.171: healthtech actor journeys, casebook page
- [nngroup.com](https://nngroup.com/articles/journey-mapping-101): components and purpose, article
- [producttalk.org](https://producttalk.org/opportunity-solution-trees): how an experience map becomes the opportunity space, article
- [Lenny's Podcast, Bob Moesta, 00:16:59](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=1019s): the six-phase buying timeline, podcast

## Five Es experience

**What it is.** The IIMB Sigma casebook's default frame for building a user journey: Entice, Enter, Engage, Exit, Extend.[^36]

**Use it when.** A design or improve question needs a journey and you want a skeleton fast. **Skip it when.** Stages do not fit the question. IIMB-S says not to force-fit all five.[^36]

**How, step by step.**
1. Entice: what event brings the user to the product?
2. Enter: what are the first few steps?
3. Engage: what task is the user trying to accomplish?
4. Exit: how does the user complete the task?
5. Extend: what follow-up actions occur afterwards?[^65]
6. Include steps that happen outside the product, since pain often sits there.[^36]
7. Use the journey to choose pain points, then attach metrics.[^36]

**Mini example.** Rapido bike taxi for a first-time rider in Indore. Entice: a rain shower and no autos. Enter: allow location, see fare. Engage: pick a pickup point, wait for the captain. Exit: ride, pay, rate. Extend: invoice, a coupon for the next ride. The pain is in Engage: the wait has no live status (invented).

**What each source adds.**
- **IIMB-S** says to show the journey before problem identification wherever you can, and an ISB interviewer may ask you to size your chosen segment right after.[^64]
- **XLRI** gives a three-stage version (before, during, after), which is the 5Es squeezed. See [User journey map](#r1-discovery-and-design-frameworks~user-journey-map).[^51]

**In the interview.** The interviewer is checking that you ground pains in a sequence. Say the five words in one breath, then spend your time on the stage where friction peaks (about 2 minutes). Expect "Which stage matters most?" Answer with the stage that drives your goal metric.

**Traps.**
- Force-fitting every stage. **Fix:** drop the ones that do not apply.
- Stopping at Exit. **Fix:** Extend is where retention is won.

::: say
"I'll walk her through enticed, entering, engaging, exiting and extending, and stop at the stage where she gets stuck."
:::

**Go deeper.**
- IIMB Sigma PM Casebook 2025-26, p.9: the approach page with the 5Es, casebook page
- IIMB Sigma PM Casebook 2025-26, p.118: one-page frameworks summary, casebook page

## Critical user journey

**What it is.** A Google term: the set of steps a user takes to finish one task, defined by the user's goal and identity. It forms part of the persona, because you picture a specific customer doing a specific task.[^14]

**Use it when.** The interviewer is from Google, or you need to choose which flow to measure. **Skip it when.** A whole-experience journey is what the question needs. Use [User journey map](#r1-discovery-and-design-frameworks~user-journey-map).

**How, step by step.**
1. Name the user and the goal: "A returning shopper wants to reorder weekly groceries."
2. List the steps from intent to done.
3. Tighten: remove steps, find the step users fail at.
4. Place a metric at each step.[^66][^60]

**Mini example.** Zepto: "A mother in Pune reorders last week's basket in under a minute." Steps: open app, tap "buy again", check the substitutes, pay. Metric per step: time to basket, substitution accept rate, payment success (invented targets).

**What each source adds.**
- **IIMB-CB** places CUJs inside Google's product excellence framework, next to "know your users", prioritisation, pitfalls, measurement and the principles of focused utility, simple design and crafted execution.[^14]
- **FMS** says a journey runs from the first touchpoint to long-term retention and records feelings and struggles, not just clicks.[^67]

**In the interview.** The interviewer is checking that you pick one task and measure it. About 1 minute. Expect "How would you measure it?" Answer: success rate, time to complete and drop-off per step.

**Traps.**
- Defining a CUJ as a feature. **Fix:** write goal plus identity.
- No metric per step. **Fix:** speed, quality and ease at each step.

::: say
"The critical journey is a returning shopper rebuying her weekly basket. I'd measure each step: time, errors and where she drops."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.79: the definition, casebook page
- IIMB One Stop ConceptBook, p.38-39: metrics derived from journey steps, casebook page
- [Lenny's Podcast, Bill Carr, 01:01:02](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=3662s): from journey steps to input metrics, podcast

## Story map

**What it is.** A way to lay out a product as a grid. Along the top, in the order the user does them, sit the big activities (the backbone). Under each hang the tasks and stories, from the essential down to the detail. A horizontal line across the grid is a release slice. Jeff Patton's idea, first described in his January 2005 article "How You Slice It".[^68]

**Use it when.** You must scope an MVP or a first release from a long feature list. **Skip it when.** You are deciding one small feature. A short list is enough.

**How, step by step.**
1. Write the user's activities left to right in the order they happen. Tasks are short verb phrases. Keep them at a similar goal level.[^69]
2. Under each activity, add sub-tasks, alternatives and exceptions (the "ribs"). Write stories as "As a [role], I want [goal] so that [benefit]".[^70]
3. Go a mile wide and an inch deep: cover the whole process first, then add depth.[^69]
4. Draw a line. The smallest set of tasks that lets the target user reach their goal is a viable release, the walking skeleton. Give each slice an outcome and a success metric.
5. Draw the next line for release two.

**Mini example.** A booking app for Tier 2 diagnostic labs. Backbone: find a lab, book a slot, give the sample, get the report, follow up. Release one: list by pincode, pick a slot, SMS report link. Release two: home pickup, family profiles. Release three: doctor sharing.

**What each source adds.**
- **Patton's concept paper** says the map is a conversation aid, not a flow chart, and should include what goes wrong and how things work today.[^69]
- **IIMA and XLRI** use flat versions in worked answers: use cases tagged P1, P2, P3, then solutions built for the P1 rows as the MVP, or a two-row MVP list against a "later" list.[^71][^72]
- **IIMB-CB** shows stories attached to roadmap cards that get more detailed as they near the present.[^73]
- **John Cutler** recommends Patton's book to new PMs because the idea is simple: lay out the journey, take a slice, build the slice.[^74]

**In the interview.** You use it spoken, not drawn: "I'll lay out what she does left to right, then cut the thinnest slice that still gets her to the goal." About 1 to 2 minutes at the MVP step. Expect "What goes in release two?" Answer with the next slice and why.

**Traps.**
- A backbone of features. **Fix:** use verbs the user would say.
- Slicing by layer (all screens, then all back end). **Fix:** slice so each release works end to end.
- Too many stories above the line. **Fix:** cut until one path remains.

::: say
"I'll lay out what she does from finding a lab to getting a report, then draw the thinnest line that still gets her a report."
:::

**Go deeper.**
- [jpattonassociates.com](https://jpattonassociates.com/wp-content/uploads/2015/03/story_mapping.pdf): the clearest short reference, PDF
- [jpattonassociates.com](https://jpattonassociates.com/user-story-mapping): Patton's presentation page, article
- IIMA ProdMan PrepBook 2025-26, p.255: P1 use cases as an MVP cut, casebook page
- [Lenny's Podcast, John Cutler, 01:34:58](https://www.youtube.com/watch?v=Y4PdUItyXUk&t=5698s): a short pitch for the method, podcast

## Pains and gains

**What it is.** The customer half of the value proposition canvas, used on its own to turn a persona into ranked needs. You list the customer's jobs, their pains (costs, risks, bad feelings) and their gains (outcomes they want).[^75][^76]

**Use it when.** You have a persona and need ranked needs. **Skip it when.** You have no persona yet. Pick the user first.

**How, step by step.**
1. Write the main job in the user's words. Jobs have functional, social and emotional sides.[^76]
2. List pains. Use buckets so the list is not empty: time, money, motivation, trust and safety.[^77]
3. List gains, and do not assume they mirror the pains. Meeting a baseline expectation is neither a pain nor a gain. Look for a continuum, such as time: 2 minutes is a gain, 5 neutral, 10 a pain.[^78]
4. Test each pain against the persona's real situation.[^79]
5. Rank. Erez uses severity and frequency, IIMB-CB uses depth (how acute) and breadth (how frequent), and Aced adds product strength and risk.[^28][^80][^77]
6. Carry only the top two or three forward. XLRI rates each pain High or Medium by impact on the segment and relevance to it, and keeps the High ones.[^81]

**Mini example.** A bike-taxi rider in a Tier 2 city. Job: reach the office by 9:30. Pains: autos refuse short fares, waiting time is unpredictable. Gain: a fixed fare shown before booking. Rank: the unpredictable wait is daily and costly, so it comes first.

**What each source adds.**
- **XLRI** gives a table: user type, "I am" (situation), "I want to" (goal), "I find" (the difficulty), one row per persona.[^82]
- **D&C** uses the Five Whys to surface pains users never state, by asking why of each answer until the cause is one someone can act on. See [Five Whys](#r4-metrics-and-formulas~five-whys).[^83]
- **BTC-HB** shows a live check. A candidate listed pains for a blind person living alone, and the interviewer pointed out that someone living alone stocks the fridge herself, so one pain was invalid. He rebuilt the list and was credited for it.[^79]
- **Moesta** adds two forces that hold back a switch, anxiety and habit. See [Forces of progress](#r1-discovery-and-design-frameworks~forces-of-progress).[^84]

**Where sources disagree.** Ranking criteria differ (severity and frequency, depth and breadth, or the two plus strength and risk). Use the first to find the pain and Aced's extra two to decide.

**In the interview.** The interviewer is checking that you rank, not list. About 2 minutes after the journey. Expect "Are these really different pains?" Answer by showing each hits a different moment.

**Traps.**
- A pain that is secretly a solution ("needs a chatbot"). **Fix:** rewrite as the moment that hurts.
- Three pains that are one pain in three costumes. **Fix:** tie each to a different step.[^77]
- Ignoring gains, then breaking what users like. **Fix:** name one thing the product must not change.

::: say
"Her top pain is not knowing if a ride will come. Her top gain is knowing the fare upfront. I'll fix the first and protect the second."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.43: persona and pain table feeding a solutions list, casebook page
- IIMB One Stop ConceptBook, p.22: depth and frequency prioritisation, casebook page
- [strategyzer.com](https://strategyzer.com/library/are-gains-the-opposite-of-pains): gains are not the opposite of pains, article
- ISB BTC Handbook 2024, p.90-91: pain points challenged and rebuilt live, handbook pages

## Value proposition canvas

**What it is.** A two-part canvas that checks whether an offer fits a customer. The circle is the customer profile: jobs, pains, gains. The square is the value map: products and services, pain relievers, gain creators. Fit is when the square answers the circle item by item. It zooms into two blocks of the [Business Model Canvas](#r1-discovery-and-design-frameworks~business-model-canvas), customer segments and value propositions.[^85]

**Use it when.** You must show that your feature or product answers a specific customer, or you need to position an offer. **Skip it when.** You have not chosen the customer. Work on one segment at a time. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**How, step by step.**
1. Fill the circle for one segment: jobs (functional, social, emotional), pains, gains. See [Pains and gains](#r1-discovery-and-design-frameworks~pains-and-gains).
2. Fill the square: list the products and services the offer rests on.
3. For each top pain, write a reliever. For each top gain, write a creator. Address the most significant items, not every item.[^86]
4. Check fit item by item.[^87]
5. Treat fit as a claim until customers confirm it. Test with a prototype, not an opinion poll.[^76]

**Mini example.** Meesho reseller (invented). Job: earn Rs 8,000 a month from home. Pain: afraid of returns eating the margin. Gain: a clear weekly payout. Reliever: return cost shown before she shares a product. Creator: a Friday payout summary on WhatsApp.

**What each source adds.**
- **FMS** says gains can be functional, social, emotional or cost savings, so list more than the obvious benefit.[^75]
- **Strategyzer** says emotional and social jobs often drive the purchase more than the functional task. Customer opinions about hypothetical solutions are unreliable.[^86]

**In the interview.** The interviewer is checking that your feature answers a named pain. Use the circle and square in one sentence each (30 seconds). Expect "How do you know it fits?" Answer: a prototype test with a threshold set first.

**Traps.**
- Stuffing the square with every feature. **Fix:** match the top two pains only.
- Calling fit proven. **Fix:** say it is a hypothesis you would test.

::: say
"Her pain is returns eating the margin. The reliever is showing the return cost before she shares the product, and I'd test whether that changes what she shares."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.50-51: the full canvas, casebook pages
- [strategyzer.com](https://strategyzer.com/library/the-value-proposition-canvas): the official canvas page, article
- [strategyzer.com](https://strategyzer.com/library/value-proposition-design-book-summary): book summary (May 2025), article

## JTBD

**What it is.** Jobs to be done: people hire a product to make progress in a particular situation. The question moves from "who is the user?" to "what progress are they trying to make, and what else could do it?"[^88] Customers hire a product for functional, social and emotional progress, and the true rival is whatever else does the job.[^89] In the class milkshake example, buyers said they were hungry, but the real job was getting through a long, dull commute.[^2]

**Use it when.** The stated need feels shallow, or you must find rivals outside your category. **Skip it when.** The user and need are given. Use it to sharpen the need, not to restart.

**How, step by step.**
1. Find the struggling moment: the point where the old way stopped working.[^90]
2. Rebuild the timeline of one recent purchase or switch. Ask about the past, not feature wishes.[^90]
3. Ask what they used last time and what they would do if the product did not exist. The answer is often a person, WhatsApp, a spreadsheet or doing nothing.[^91][^2]
4. Keep asking why until you reach the progress they wanted. Add the emotional and social side, not only the task.
5. Write the job story (below).
6. Check that the statement contains no solution. "Track steps" is a feature. "Feel I am keeping up with my doctor's advice" is a job.

**Formula or scale.** Two sentences to keep.

| Item | Form | Source |
|---|---|---|
| Job story | When [situation], I want to [motivation], so I can [expected outcome]. | Intercom, Paul Adams, 28 Jun 2016[^43] |
| Switch condition | Push + Pull > Anxiety + Habit | See [Forces of progress](#r1-discovery-and-design-frameworks~forces-of-progress) |

**Mini example.** Not "see a doctor online". It is: "When my father's BP reading is high at night and I am in another city, I want a doctor to look at it today, so I can stop worrying." Rivals: the family doctor's number, a cousin who is a nurse on WhatsApp, waiting till morning.

**What each source adds.**
- **Intercom** chose the job story over personas and user stories. Personas stress attributes, user stories describe functionality, and the team wanted situation, motivation and outcome.[^43]
- **XLRI** asks you to name the job behind a feature and rank roadmap items by the job each solves. In a teardown, pair it with five whys. In CIRCLES, list jobs, frustrations and aspirations together.[^88][^39][^59]
- **IIMC** links jobs to outcome-driven scoring, which judges what the customer is trying to achieve and not how the product should do it.[^92]
- **FMS** treats JTBD and user stories as the structured outputs of customer interviews in a new-product pipeline.[^93]
- **Brian Tolkin** puts the job inside the product review doc beside context, problem and risks. He says the work is cultural: keep asking "is that really the job?"[^94][^95]
- **Nielsen Norman Group** says jobs and personas complement each other. Jobs generalise across the base, personas keep who the users are.[^45]

**Where sources disagree.** There are several flavours. Christensen frames a job as progress in a circumstance. Intercom turns it into a three-part story that replaces personas. The Moesta and Spiek school centres on switching and the four forces. Aakash adds Outcome-Driven Innovation, which rates outcomes by importance and satisfaction.[^90] Critics: Sriram Krishnan says JTBD gives no answer when one user's job conflicts with another's. Aarthi Ramamurthy says it works for a v1 hypothesis and fails at v2 and v3.[^96][^97] Kayvon Beykpour says the failure is missing judgment, not the framework.[^98]

**In the interview.** The interviewer is checking that you look past the feature to the reason behind it. Give the job in one sentence, then the two rivals (30 seconds). Expect "Isn't that just a persona?" Answer: a persona says who, a job says what progress, in which moment.

**Traps.**
- A job so broad it fits everyone ("be healthy"). **Fix:** anchor it in a situation.
- A job that is a feature. **Fix:** ask what progress the feature serves.
- Skipping the alternative. **Fix:** name what they do today, including nothing.
- Interviewing about your product, not their decision.[^90]

::: say
"The job is not a consult. It is: when the reading is high at night and I am far away, get a professional to look today so I can stop worrying."
:::

**Go deeper.**
- [jobstobedone.org](https://jobstobedone.org/the-four-forces): the forces from the Moesta and Spiek site, article
- [intercom.com](https://intercom.com/blog/accidentally-invented-job-stories): origin of the job story, article
- [Lenny's Podcast, Bob Moesta, 00:11:42](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=702s): the forces diagram from the originator, podcast
- [Lenny's Podcast, Sriram and Aarthi, 01:09:47](https://www.youtube.com/watch?v=HsD5ycT_umw&t=4187s): the sharpest critique, a useful counter-argument, podcast
- [Lenny's Podcast, Brian Tolkin, 00:32:17](https://www.youtube.com/watch?v=sRukk520Fds&t=1937s): how a real company installs JTBD in its templates, podcast
- XLRI Prometheus PM Casebook 2025, p.213: glossary entry with the PM insight, casebook page
- IIMB One Stop ConceptBook, p.46-47: the job used to open an app critique, casebook pages

## Forces of progress

**What it is.** A model of why people switch, or do not. Four forces act on a switch. Push is pain with today's way. Pull is the appeal of the new option. Anxiety is worry about the new option. Habit is the pull of the familiar routine. A switch happens when push plus pull beats anxiety plus habit.[^99]

**Use it when.** A good product is not getting adopted, or churn follows a weak first week. **Skip it when.** You have no evidence about the user's current way. Without it, you only guess at the forces.

**How, step by step.**
1. Pick a person who switched or refused. Rebuild the story from the first thought to first use.[^56]
2. Mark each force as it appears in their words, not yours.
3. Write the four forces on a card. Note which side is heavier.
4. Spend effort on the weak side. If pull is already high, adding features does little. Cut anxiety and habit instead.[^84]
5. Test one change aimed at one force.

**Formula or scale.** Push + Pull > Anxiety + Habit.[^99]

**Mini example.** A Tier 2 retailer is offered a free billing app (invented). Push: paper ledgers lose money at month end. Pull: automatic GST bills. Anxiety: "if the phone breaks, I lose my records". Habit: the same notebook for 20 years. The fix is a data export to a printout and a month of running both side by side, not a new feature.

**What each source adds.**
- **Moesta** sold condos to downsizers who cancelled because they could not sort their belongings. He raised the price and bundled the move and storage, which removed anxiety.[^100]
- **Paul Adams** says Intercom still uses the four forces to understand why people switch.[^101]
- **jobstobedone.org** says teams underrate anxiety. Guarantees, social proof, easy trials and low-commitment switching reduce it.[^99]

**In the interview.** The interviewer is checking that you can explain a failed adoption without blaming the user. Use it for "why are users not switching?" or an onboarding drop. Say the four forces in 20 seconds and name the heaviest. Expect "How would you know?" Answer: five to ten switch interviews.

**Traps.**
- Counting only features that raise pull. **Fix:** list the anxiety first.
- Treating the model as a survey. **Fix:** it comes from stories of real switches.

::: say
"Pull is high, but the owner fears losing his records. I'd fix that anxiety with an export and a month of side-by-side use before adding anything."
:::

**Go deeper.**
- [jobstobedone.org](https://jobstobedone.org/the-four-forces): the model from its authors, article
- [Lenny's Podcast, Bob Moesta, 00:12:34](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=754s): the switch condition, explained by the originator, podcast
- [Lenny's Podcast, Paul Adams, 01:10:30](https://www.youtube.com/watch?v=R-Geamq9xc0&t=4230s): how a company still uses it, podcast

## Four product risks

**What it is.** Marty Cagan's checklist of what can sink a product. Value: will people buy or choose to use it. Usability: can they work out how to use it. Feasibility: can we build it with our time, skills and technology. Business viability: does it work for sales, legal, acquisition cost, monetisation and brand.[^102] IIMA puts the same idea as three questions: valuable to the business, usable by the user, feasible in technology.[^103]

**Use it when.** You are asked "would you build this?" or you must choose what to test first. **Skip it when.** The idea is already shipped and you are diagnosing a metric. Use [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca) instead.

**How, step by step.**
1. Write the idea in one line.
2. Ask the four questions in turn and note the weakest answer.
3. Pick the test that attacks the biggest risk (see [Assumption testing](#r1-discovery-and-design-frameworks~assumption-testing) and [MVP types](#r1-discovery-and-design-frameworks~mvp-types)).
4. Name who owns each risk. Cagan gives value and viability to the product manager, usability to the designer and feasibility to the lead engineer.[^102]

**Mini example.** A weekly diabetes check-in on WhatsApp for clinics (invented). Value: will patients reply every week. Usability: can a 60-year-old send a voice note. Feasibility: can we transcribe Marathi voice notes well enough. Viability: will a clinic pay Rs 40 per patient per month (illustrative). The weakest is value, so test it with a manual check-in for 30 patients before any build.

**What each source adds.**
- **Torres** extends the list to five assumption types, renames value to desirability and adds ethical.[^104]
- **Cagan** says feature teams think they do discovery but do design and some usability testing. Real discovery tests value and viability.[^24]
- **Shreyas Doshi** lists the four risks among his must-know frameworks.[^44]

**In the interview.** The interviewer is checking that you can name what you do not know. Close a product answer with "the biggest risk is value, so I'd test X first" (20 seconds).

**Traps.**
- Testing the risk that is easy to test. **Fix:** test the risk that is most likely to be wrong.
- Leaving out viability. **Fix:** ask who pays and what it costs to reach them.

::: say
"The biggest risk here is value, not feasibility. I'd run it by hand for 30 patients first."
:::

**Go deeper.**
- [svpg.com](https://svpg.com/four-big-risks): the original essay (4 Dec 2017), article
- [svpg.com](https://svpg.com/discovery-vs-delivery): why discovery comes before a production-quality build, article
- IIMA ProdMan PrepBook 2025-26, p.9: the three-question version, casebook page

## Assumption testing

**What it is.** Every idea rests on beliefs that must hold for it to work. Assumption testing lists them and checks the riskiest with small tests, instead of building the whole product.[^105] Torres sorts assumptions into five types: desirability, viability, feasibility, usability and ethical.[^104]

**Use it when.** You have a solution idea and must decide what to learn first. **Skip it when.** You do not yet know the problem. Go back to interviews.

**How, step by step.**
1. State the idea and walk its story: who does what, in what order.
2. List the beliefs behind each step, as specific, testable statements under each of the five types. One broad belief is not an assumption.[^104]
3. Rank them: how critical to the idea, and how weakly supported. Torres does not give a ranking method, so this reading is mine. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
4. Write the test as a hypothesis with a change, a metric, a size and a reason.[^106]
5. Run small tests across three ideas at once and compare. A team can run half a dozen to a dozen a week.[^107][^108]
6. Plan for three outcomes: success (roll out), failure (scrap and write down the lesson), inconclusive (the main metric is flat and a second one moves, so form a new hypothesis).[^106]

**Formula or scale.** Hypothesis sentence: "If we [change], [metric] will move [amount] because [reason]."[^106]

**Mini example.** Idea: voice search in a Hindi grocery app (illustrative). Desirability: "30 percent of orders start with the user already speaking to someone". Usability: "users can say a quantity and unit correctly". Feasibility: "recognition handles dialects at 90 percent". Test the first with a fake door button for a week.

**What each source adds.**
- **Eric Ries** lists leap-of-faith assumptions, picks a learning metric for each, then brainstorms and scores MVPs.[^109]
- **Itamar Gilad** ranks ideas by a confidence ladder from opinion to data to tests.[^110]
- **Torres** says a demand test, such as a landing page with a sign-up, is a weak but useful desirability signal.[^104]

**Where sources disagree.** Order of work. Torres ranks assumptions and tests the riskiest. Gilad ranks ideas by confidence first. Both aim to spend least to learn most.

**In the interview.** The interviewer is checking that you validate before you build. Name the riskiest assumption and a test, in one breath (20 seconds). Expect "What result would make you stop?" Give a number before you run the test.

**Traps.**
- Testing opinions ("would you use this?"). **Fix:** test behaviour.
- A test with no stop rule. **Fix:** set the threshold first.

::: say
"The belief I'm least sure of is that people will speak an order. I'd put a fake mic button live for a week and see if 5 percent tap it."
:::

**Go deeper.**
- [producttalk.org](https://producttalk.org/five-types-of-assumptions): how to surface assumptions, article
- [producttalk.org](https://producttalk.org/glossary-discovery-assumption-testing): assumption testing in brief, article
- [Lenny's Podcast, Teresa Torres, 00:44:37](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=2677s): weekly pace of tests, podcast
- IIMA ProdMan PrepBook 2025-26, p.48: hypothesis wording and the three outcomes, casebook page

## Opportunity solution tree

**What it is.** A tree that links one outcome to the customer needs that could move it, to the solutions for one chosen need, to the assumption tests under each solution. Teresa Torres created it. It gives structure to the open question "what do we build to move this outcome".[^111][^112]

**Use it when.** You need to choose what to explore and keep a record of why. **Skip it when.** The outcome is not set. Do not build one tree for a whole company.[^111]

**How, step by step.**
1. Set the outcome. Use a product outcome, a customer behaviour inside the product, not a broad business metric or a narrow traction number. Give each team its own.[^111]
2. Run three to four story-based interviews and draw an experience map from them.
3. Build the opportunity space from the map: needs, pains and desires, in a hierarchy.
4. Test each opportunity. Can it be addressed in more than one way? If only one way, it is a solution in disguise. Do not drop an opportunity because it feels hard.[^111]
5. Choose one target opportunity. Weigh size, market position, company fit and customer importance.
6. Brainstorm solutions for that target only. Take three to explore.
7. Break each into assumptions across the five types and test the riskiest. See [Assumption testing](#r1-discovery-and-design-frameworks~assumption-testing).
8. Decide: discard, refine one, or pick a new target. Update the tree after every three to four interviews.[^111]

**Mini example.** Grocery app (invented). Outcome: more households reorder staples each week without searching. Opportunities: "I forget what ran out until it is gone"; "loose items are hard to specify". Target: the first. Solutions: a reminder at the usual restock day; a one-tap list from the last bill; a Hindi voice list. Assumption under the second: "last bill matches this week's need for at least 6 of 10 items" (illustrative).

**What each source adds.**
- **Torres** says opportunities come from customer stories, so the tree is only as good as the interviews. A good one is specific, such as typing a password on a streaming remote, not "make it easier".[^19][^113]
- **Torres** also says everything in the backlog is a bet, so keep delivering while discovery runs alongside.[^25]
- **Product Talk** names a product trio (PM, designer, engineer) that talks to customers at least weekly.[^114]
- **IIMA** starts the top from the north star and drops ideas that do not fit it.[^115][^116]
- **XLRI** has no tree but an eight-step teardown with the same shape: goal, users, problems, solutions, metrics. High-effort items become experiments.[^39]

**Where sources disagree.** Torres says take three solutions, and more where risk or innovation is high. Gilad ranks ideas by evidence level first.[^110] A percentage retention target sits closer to a traction number, so frame the outcome as a behaviour.

**In the interview.** The interviewer is checking that you move from a goal to a reasoned shortlist. Draw one branch aloud: outcome, two opportunities, three solutions, one test (60 seconds). Expect "Why that opportunity?" Answer with size and importance.

**Traps.**
- Putting solutions in the opportunity layer. **Fix:** apply the more-than-one-way test.
- Picking all opportunities at once. **Fix:** one target at a time.
- Building the tree without interviews. **Fix:** no stories, no tree.

::: say
"My outcome is more households reordering each week. The target need is forgetting what ran out, and I'd test three ways to address it."
:::

**Go deeper.**
- [producttalk.org](https://producttalk.org/opportunity-solution-trees): the canonical page, article
- [Lenny's Podcast, Teresa Torres, 00:06:06](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=366s): why the tree exists, in her words, podcast
- [producttalk.org](https://producttalk.org/five-types-of-assumptions): how to list assumptions under each solution, article
- [producttalk.org](https://producttalk.org/best-customer-interview-questions): the interview input, article
- XLRI Prometheus PM Casebook 2025, p.90: the eight-step teardown that mirrors the tree, casebook page
- IIMA ProdMan PrepBook 2025-26, p.48: hypothesis wording for the test layer, casebook page

## Problem-solution fit

**What it is.** The first validation gate, before product-market fit. The problem side holds the pain, customer frustrations and existing alternatives with their shortcomings. The solution side holds features, pain relievers and the unique value. Fit means the second answers the first.[^117] It is reached by research, not building.[^118]

**Use it when.** You have an idea and need to know whether the problem is real before you invest. **Skip it when.** You already have users and retention data. Move to [Product-market fit](#r3-strategy-growth-and-pricing-frameworks~product-market-fit).

**How, step by step.**
1. Interview and survey the target customers.[^118]
2. Draw a journey map to find where the pain sits.
3. Write a validated problem statement.
4. Turn the answer into a hypothesis and test it with an MVP.
5. Show mockups to customers. An enthusiastic yes on a prototype is the signal of fit.[^119]

**Mini example.** A tele-ICU service for district hospitals (invented). Problem side: night shifts have no intensivist, and transfers to a city take hours. Solution side: video rounds at 2 am with a city specialist. Show a mock of the round to 10 medical superintendents. Fit is when most ask for a pilot date, not when they say "interesting".

**What each source adds.**
- **FMS** pairs this with the [Value proposition canvas](#r1-discovery-and-design-frameworks~value-proposition-canvas): pains and alternatives on one side, relievers and value on the other.[^117]
- **FMS** also places it inside the [Innovation pipeline](#r1-discovery-and-design-frameworks~innovation-pipeline), at customer discovery.[^93]

**In the interview.** The interviewer is checking that you do not leap from an idea to a launch. Say "I'd test problem-solution fit with 10 interviews and a mockup before any build" (15 seconds).

**Traps.**
- Counting polite interest as fit. **Fix:** ask for a commitment, such as a pilot date or a deposit.
- Skipping the existing alternative. **Fix:** name what they do today.

::: say
"Before I build anything, I'd show a mock of the 2 am round to ten superintendents and count how many ask for a pilot date."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.54-55: the research steps, casebook pages
- FMS ProdSoc Product Casebook 2025-26, p.16-17: where it sits in the pipeline, casebook pages

## Working backwards

**What it is.** Amazon's habit of writing the customer announcement before the build. You write a press release under one page and a FAQ of five pages or less, then judge the idea on what you wrote.[^120] It has been used since about 2004. Length is a forcing function.

**Use it when.** A big bet needs a clear customer and a clear reason to exist. **Skip it when.** The work is a small fix with an obvious customer. A short brief is enough.

**How, step by step.**
1. Write the heading: the product name and the target customer.
2. Add a subheading with the segment and the benefit, then a summary with the launch date.
3. Write the problem paragraph from the customer's view. This is the gate.[^121]
4. Write the solution paragraphs: why it beats today's alternative.
5. Add a spokesperson quote, a customer quote and how to get started.[^122]
6. Write the FAQ in two parts. External: price, how it works, support. Internal: market size, competitors, unit economics, upfront investment, dependencies, legal and technical risk, and the top reasons it could fail.[^122]
7. Review: read silently for 15 to 20 minutes, then about 40 minutes of discussion, with seniors speaking last.[^122]

**Formula or scale.** Press release under 1 page, FAQ 5 pages or less.[^120]

**Mini example.** Headline: "Rural clinics can now run a pathology test and get a doctor's reading within an hour." The problem paragraph names a farmer who loses two days to a test and a result. The scariest internal FAQ questions: who pays for the samples, and what happens when the courier is late.

**What each source adds.**
- **Ian McAllister** says a missing problem paragraph may mean there is no problem. Fake working backwards starts from an asset and retrofits a customer. The smell is talk of "ingredients in the pantry".[^123][^124]
- **Ian McAllister** gives three tests for an idea: is it big, should we be the ones doing it, is there a plan to succeed.[^125]
- **Bill Carr** says the first three paragraphs (summary, problem, solution) are the heart. The headline tests whether the idea is clear. Reviews are a funnel, not a tunnel.[^126][^127]
- **Jason Shah** gives writing rules: avoid "great", prefer numbers to adjectives, use the internal FAQ to surface the elephant in the room.[^128]
- **IIMA** has the nearest cousin: a one-sentence value statement and a PRD that opens with problem and persona.[^129][^130]

**Where sources disagree.** Whether the press release is needed. McAllister says the habit matters and a doc will do if it starts from the problem. Carr says skipping its parts costs you the main benefit.[^131][^132] Length: the Amazon excerpt says one page plus five, and a podcast summary says about six pages in all.[^133]

**In the interview.** The interviewer is checking that you start from the customer and invite objections. For "should we build X?" say the headline and the three scariest FAQ questions aloud (45 seconds). This is my framing, not an Amazon rule. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Traps.**
- Writing to win approval, not to find truth. **Fix:** write the FAQ to attack the idea.
- Ignoring that today's alternative already works. **Fix:** say why yours is better, faster or cheaper.
- A good product for the wrong problem. **Fix:** test the problem paragraph on real customers.

::: say
"The headline is: a farmer gets a test and a doctor's reading in one hour. The scariest question is who pays for the courier."
:::

**Go deeper.**
- [workingbackwards.com](https://workingbackwards.com/concepts/working-backwards-pr-faq-process): the fullest free write-up, article
- [aboutamazon.com](https://aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes): Amazon's own account, article
- [Lenny's Podcast, Ian McAllister, 00:47:11](https://www.youtube.com/watch?v=7gaPPrAd7nc&t=2831s): what fake working backwards looks like, podcast
- [Lenny's Podcast, Bill Carr, 00:45:09](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=2709s): the structure and why, from a book co-author, podcast
- [Lenny's Podcast, Jason Shah, 00:25:56](https://www.youtube.com/watch?v=nMsA5VeLoOM&t=1556s): a template walk-through and writing rules, podcast
- IIMA ProdMan PrepBook 2025-26, p.200: the one-sentence value statement, casebook page

## Lean canvas

**What it is.** A one-page plan for an early idea. Ash Maurya adapted the Business Model Canvas in 2010. He added four boxes (Problem, Solution, Key Metrics, Unfair Advantage) and removed four (Key Activities, Key Resources, Customer Relationships, Key Partners). The nine boxes: Problem, Customer Segments, Unique Value Proposition, Solution, Channels, Revenue Streams, Cost Structure, Key Metrics, Unfair Advantage.[^134] The aim is to capture what is most uncertain, so the page supports a learning conversation, not a pitch.

**Use it when.** The idea is new and you want to expose its riskiest assumption fast. **Skip it when.** The product is mature, or the question is about one feature. Use the [Business Model Canvas](#r1-discovery-and-design-frameworks~business-model-canvas) or nothing.

**How, step by step.**
1. Write Problem and Customer Segments together. Under Problem, list the top three and the existing alternatives (how people cope today). Under Segments, name the early adopters.[^135]
2. Write one sentence of Unique Value Proposition for that customer, with a high-level concept in "X for Y" form.
3. Add the thinnest Solution. Keep it small so you do not fall for the first idea.
4. Add Channels, then Revenue and Cost.
5. Add Key Metrics, then Unfair Advantage last. Leave it blank if honest.[^136]
6. Treat each box as a hypothesis, circle the weakest, usually Problem, Segments or Revenue, and test it cheaply this week.[^136]

**Mini example.** A rural lab-pickup service. Problem: tests need a 40 km trip. Segment: families in Satara villages. Value: "Test done at your door, report on WhatsApp." Channel: pharmacy shops. Revenue: Rs 100 pickup fee. Cost: collector wages. Metric: repeat bookings in 4 weeks. Weakest box: channels (all figures illustrative).

**What each source adds.**
- **Maurya** says Key Metrics matter because chasing the wrong number can be costly, and Unfair Advantage is often blank early.[^134]
- **Eric Ries** gives the process around it: list leap-of-faith assumptions, pick a learning metric for each, then brainstorm and score MVPs.[^109]
- **IIMA** teaches the Business Model Canvas on every sector page. Use its filled pages as practice canvases.[^137][^138]
- **XLRI** offers a one-page go-to-market overview (product, customer, company, competition, environment) as a stand-in for an early-stage answer.[^139]

**Where sources disagree.** Fill order. Aakash puts Solution after the value proposition. Maurya says do not start there and keep it small. The two fit if Solution stays minimal. Skip any "faster to market" statistic you meet in guides. It has no support.[^136] <span class="badge unconfirmed">Unconfirmed</span>

**In the interview.** The interviewer is checking that you find the weak point of a new idea. Name the weakest box and its cheapest test (30 seconds). Expect "What if channels fail?" Answer with the second-best channel and why you chose the first.

**Traps.**
- Writing every box as a feature wish. **Fix:** problem first.
- Filling "unfair advantage" with "great team". **Fix:** leave it blank.
- Never testing the circled box. **Fix:** set a test this week.
- Treating version one as fixed. **Fix:** call it Plan A.

::: say
"I'd put the idea on one page and find the weakest box. Here I think it is channels, so I'd test with pharmacy shops first."
:::

**Go deeper.**
- [leanspark.ai](https://leanspark.ai/learn/why-lean-canvas-versus-business-model-canvas): the creator on why, article
- [aakashg.com](https://aakashg.com/what-is-lean-canvas): a PM-oriented walkthrough with fill order, article
- [Lenny's Podcast, Eric Ries, 00:43:38](https://www.youtube.com/watch?v=xzebbzIntFc&t=2618s): the leap-of-faith process around the canvas, podcast
- IIMA ProdMan PrepBook 2025-26, p.170: a filled healthtech canvas to copy from, casebook page

## Business Model Canvas

**What it is.** A one-page tool with nine building blocks over four areas: customers, offer, infrastructure and financial viability. It forces you to look past the product to the business it sits in.[^140]

**Use it when.** The question moves from "what to build" to "how does this make money and who does what". **Skip it when.** The idea is brand new. The [Lean canvas](#r1-discovery-and-design-frameworks~lean-canvas) fits a hypothesis better.

**How, step by step.** FMS says to read it right to left, from the customer to the money.[^140]
1. Customer Segments: the groups you serve.
2. Value Propositions: the bundle that solves a specific segment's problem.
3. Channels: how you reach them and deliver the value.
4. Customer Relationships: self-service to personal help.
5. Revenue Streams: one-time sales, subscriptions, licences, advertising.
6. Key Resources: physical, intellectual, human, financial.
7. Key Activities: what must be done well.
8. Key Partnerships: suppliers and partners that cut risk.
9. Cost Structure: fixed and variable.[^141]

**Mini example.** Quick commerce (illustrative). Consumers get 15-minute delivery. Brands get shelf reach. Delivery partners get shift income. Cost is dominated by dark stores and last-mile pay. Two-sided products need one value proposition per side.[^137]

**What each source adds.**
- **IIMA** fills the canvas on every sector page and notes that software channels split into product-led and sales-led growth.[^142]
- **IIMA** shows that cost structure is dominated by two or three items per sector. Name them to show commercial sense.[^143]
- **FMS** says revenue model is one slice of the business model.[^144]
- **FMS** treats the [Value proposition canvas](#r1-discovery-and-design-frameworks~value-proposition-canvas) as a zoom into two blocks.[^75]

**In the interview.** The interviewer is checking commercial sense. Walk three blocks only: segment, value, revenue (40 seconds). Do not recite all nine.

**Traps.**
- Listing every block with equal weight. **Fix:** pick the two that drive this case.
- One value proposition for a two-sided market. **Fix:** write one per side.

::: say
"I'd start at the customer, then value, then how we earn. For this product, the cost to watch is the last mile."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.48-49: the nine blocks, casebook pages
- IIMA ProdMan PrepBook 2025-26, p.130: a two-sided canvas, casebook page
- IIMA ProdMan PrepBook 2025-26, p.170: healthtech business models side by side, casebook page

## Feasibility desirability viability

**What it is.** A three-lens check on an idea. Desirability: do users want it. Feasibility: can we build it. Viability: can the business sustain it. IIMA lists the check among the ways to narrow ideas.[^37] BTC-HB names it as one of the prioritisation options for the Cut step but gives no detail.[^145] The meaning of the three lenses here is my gloss. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Use it when.** You must cut a list of solutions and want a quick, defensible filter. **Skip it when.** You need a ranked order with numbers. Use [RICE](#r2-prioritisation-and-delivery-frameworks~rice) or [Weighted scoring](#r2-prioritisation-and-delivery-frameworks~weighted-scoring).

**How, step by step.**
1. State the criteria aloud and ask whether anything is missing.[^146]
2. Score each idea on the three lenses, qualitative first and numbers last.[^146]
3. Drop any idea that fails one lens outright. An undesirable idea does not get saved by being cheap.
4. Name the idea that passes all three.

**Mini example.** Three ideas for a clinic app (illustrative). Voice-note symptom intake: desirable, feasible, viable. Real-time dosage AI: desirable, hard to build safely, regulatory risk. Free teleconsult: desirable, feasible, no revenue. Pick the first.

**What each source adds.**
- **Torres** gives five assumption types that cover the same ground and add usability and ethics. See [Assumption testing](#r1-discovery-and-design-frameworks~assumption-testing).[^104]
- **Cagan's** four risks split viability into its own questions. See [Four product risks](#r1-discovery-and-design-frameworks~four-product-risks).

**In the interview.** The interviewer is checking that you filter before you rank. Say the three lenses for each idea in one line each (30 seconds).

**Traps.**
- Scoring only desirability. **Fix:** write the viability in rupees, even roughly.
- Averaging the lenses. **Fix:** one failed lens is a fail.

::: say
"I'll check each idea on three lenses: do users want it, can we build it, can the business sustain it. The second idea fails the second lens."
:::

**Go deeper.**
- Decode and Conquer, Lewis C. Lin, p.153-159: a criteria-first scorecard, book pages
- IIMA ProdMan PrepBook 2025-26, p.61: the converge toolbox, casebook page
- ISB BTC Handbook 2024, p.18-19: the Cut-step tool list, handbook pages

## Innovation pipeline

**What it is.** A four-stage sequence for a new product: customer discovery, customer validation, customer creation, company building. It places the MVP and product-market fit in order.[^93]

**Use it when.** You are asked where a new idea sits and what comes next. **Skip it when.** The product exists and is scaling. FMS says the pipeline fits new products and scaling needs a different approach.[^93]

**How, step by step.**
1. Customer discovery: open interviews built on empathy and active listening. Outputs are JTBD and user stories. It ends in an MVP.[^93]
2. Customer validation: test with the MVP, gather engagement and retention data, iterate or pivot cheaply. Aim for product-market fit.[^147]
3. Customer creation: test willingness to pay, refine pricing, find receptive segments, plan distribution.[^148]
4. Company building: hire, scale infrastructure, formalise support and sales, set KPIs or OKRs.[^148]

**Mini example.** A rural lab-pickup service (illustrative). Discovery: 15 interviews with village families. Validation: a hand-run pilot in 20 villages, with repeat bookings as the signal. Creation: test a Rs 100 fee. Company building: hire a collector lead.

**What each source adds.**
- **FMS** places [Problem-solution fit](#r1-discovery-and-design-frameworks~problem-solution-fit) at the discovery stage.[^118]
- **IIMB-CB** gives Spotify's four-step loop (Think It, Build It, Ship It, Tweak It) for the same early path. See [Think It Build It Ship It Tweak It](#r2-prioritisation-and-delivery-frameworks~think-it-build-it-ship-it-tweak-it).[^149]

**In the interview.** The interviewer is checking that you do not scale too early. Name the stage and the exit signal for it (20 seconds).

**Traps.**
- Pricing before validation. **Fix:** stage the work.
- Hiring a team before retention shows. **Fix:** hold at stage 2.

::: say
"We are in validation. The exit signal is repeat bookings, so I would not test pricing yet."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.16-17: the full pipeline, casebook pages
- IIMB One Stop ConceptBook, p.80: Spotify's loop, casebook page

## Double Diamond

**What it is.** A process picture from the UK Design Council: two diamonds, each opening to explore and closing to decide. The first diamond is designing the right thing, the second is designing the thing right. Phases: Discover (question the challenge, research needs), Define (make sense of findings, write a design brief), Develop (build, test and refine several solutions), Deliver (pick one working solution and prepare launch).[^150]

**Use it when.** An interviewer asks how you approach a fuzzy new problem, or you need to explain why research comes before ideas. **Skip it when.** You are in a timed design answer. Use [CIRCLES](#r1-discovery-and-design-frameworks~circles), which squeezes the same shape into minutes. This mapping is my reading. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**How, step by step.**
1. Discover: widen. Interviews, observation, data, competitors.
2. Define: narrow. Cluster, choose one problem, write the brief.
3. Develop: widen again. Many solutions, rough prototypes.
4. Deliver: narrow. Test, choose, build, launch.
5. Loop back if a test shows the problem was wrong. The model is not a straight line.[^151]

**Mini example.** Goal: fewer missed follow-ups at Tier 2 diabetes clinics (invented). Discover: 12 patient interviews and clinic records. Define: "Patients skip the second visit because travel costs a day's wage." Develop: phone check-in, nurse home visit, shared lab slot. Deliver: pilot the phone check-in in 3 clinics for 6 weeks.

**What each source adds.**
- **Design Council** says the model came from a 2003 question about how to describe the design process, and was shared publicly from 2004. Earlier diamond-shaped models date from the 1960s to 1990s. Its four principles: put people first, communicate visually and inclusively, collaborate and co-create, iterate.[^150][^151]
- **Paige Costello** describes Asana's version as three rounds of broad then narrow: which customer, which problem for that customer, which solution for that problem.[^152]
- **IIMA** has the second diamond in plain words: diverge with brainstorming and Crazy 8s, converge with dot-voting and impact-effort grids.[^37]
- **Shreyas Doshi** lists it as a diverge-converge model for ambiguous discovery whose shared vocabulary helps stakeholders align.[^44]

**Where sources disagree.** Dates: the Council says 2003 and 2004, and some write-ups say 2005 without a Council source. The second phase is named Define in the Council's account, while LogRocket calls it Design.[^153] Asana runs three rounds, not two diamonds. Say which one you use.

**In the interview.** The interviewer is checking that you do not leap to solutions. Give the one-sentence version: widen to understand, narrow to one problem sentence, widen for solutions, narrow to one to ship (20 seconds).

**Traps.**
- Skipping Define. **Fix:** write one problem sentence before ideating.
- Treating it as a straight line. **Fix:** expect to loop.
- Widening with no time box. **Fix:** set a limit per phase.

::: say
"I'd widen to understand the problem, narrow to one problem sentence, widen again for solutions, then narrow to one to ship."
:::

**Go deeper.**
- [designcouncil.org.uk](https://designcouncil.org.uk/our-resources/framework-for-innovation): the Framework for Innovation, article
- [designcouncil.org.uk](https://designcouncil.org.uk/our-resources/the-double-diamond/history-of-the-double-diamond): how the model came about, article
- [Lenny's Podcast, Paige Costello, 00:13:00](https://www.youtube.com/watch?v=N7S6nSmOsUI&t=780s): a company's operating version, podcast
- IIMA ProdMan PrepBook 2025-26, p.61: diverge and converge toolbox, casebook page

## Design thinking

**What it is.** A human-centred, iterative method with five stages: empathise, define, ideate, prototype, test. IIMA calls it EDIPT.[^154][^155] It is a loop, not a ladder: a test often sends you back to rewrite the problem.[^156]

**Use it when.** You must explain how a team goes from user insight to a tested idea. **Skip it when.** Time is under 30 minutes. Use [CIRCLES](#r1-discovery-and-design-frameworks~circles).

**How, step by step.**
1. Empathise: understand deeply the person you design for. Use secondary research, competitor gaps, interviews, diary studies and ethnography.[^3]
2. Define: cluster insights by affinity (see [Ideation and KJ method](#r1-discovery-and-design-frameworks~ideation-and-kj-method)), write personas and a problem statement.[^157]
3. Ideate: diverge, then converge.[^37]
4. Prototype: sketches, paper models or clickable wireframes. Show the main features, make several versions, go fast.[^37]
5. Test: watch real users, find the problem, ask for feedback, change. Add A/B tests and a heuristic review when they fit.[^4]

**Formula or scale.** Problem statement: "[Company]'s [measure] is [low] because users lack adequate tools to do [tasks] and meet [goal]."[^37]

**Mini example.** A lab chain finds 30 percent of booked home pickups are missed (illustrative). Empathise: ride along with 3 phlebotomists. Define: "Patients are not home at the slot, because the slot window is 4 hours." Ideate: 1-hour slots, live tracking, drop-in centres. Prototype: a paper tracking screen. Test: 8 patients.

**What each source adds.**
- **Stanford d.school** teaches five modes through a deck of method cards you can start from any card.[^158]
- **Nielsen Norman Group** adds a sixth phase, Implement, and calls it the most forgotten.[^159]
- **IDEO** describes four connected phases and says the work is not a fixed sequence.[^160]
- **Don Norman** calls design thinking a useful myth: good creative thinking that anyone can use.[^161]
- **Eric Ries** says Lean Startup was built to connect with design thinking, and fights between them are pointless.[^162]
- **FMS** treats design as one of three PM pillars with technology and business.[^163]

**Where sources disagree.** The number of phases: five (d.school, IIMA), six (NN/g), four (IDEO). Say "empathise, define, ideate, prototype, test, then ship and learn" to cover all three.

**In the interview.** The interviewer is checking that you start with users and end with evidence. Give the five stages in one line and name where you would loop (30 seconds).

**Traps.**
- Brainstorming before defining. **Fix:** write the problem first.
- Polishing the prototype. **Fix:** aim to learn, not impress.[^37]
- Stopping at the first test. **Fix:** loop.
- Following the steps mechanically.[^159]

::: say
"I'd prototype the cheapest version, put it in front of eight users, and let the result tell me whether the problem or the solution was wrong."
:::

**Go deeper.**
- [nngroup.com](https://nngroup.com/articles/design-thinking): Design Thinking 101, article
- [dschool.stanford.edu](https://dschool.stanford.edu/resources/design-thinking-bootleg): the method card deck, download
- [core77.com](https://core77.com/posts/16790/design-thinking-a-useful-myth-16790): the sceptical view, article
- IIMA ProdMan PrepBook 2025-26, p.58: one-page EDIPT summary, casebook page
- IIMB One Stop ConceptBook, p.71-72: the five steps and the loop, casebook pages

## Ideation and KJ method

**What it is.** Two moves in one. KJ (after Jiro Kawakita) turns messy notes into patterns: capture each observation, group similar ones, label each group.[^164] Ideation then widens to many solutions and narrows to a few.[^37]

**Use it when.** You have a pile of interview notes, or the interviewer asks "how would you generate and narrow ideas". **Skip it when.** You have two minutes. List three ideas and pick one.

**How, step by step.**
1. Capture: one observation per note.
2. Group similar notes, ideally with the whole team so stakeholders' problems get matched.[^3]
3. Label each group with a need.
4. Diverge with no judgement: brainstorming, brainwriting, SCAMPER, Crazy 8s.[^37]
5. Use a prompt tool to break habits (see the table).
6. Converge: dot-voting, impact-effort grids, or a feasibility, desirability and viability check.[^37]
7. Think big. Aim for at least one moonshot, and avoid me-too and plain integration ideas.[^165][^166]

**Formula or scale.** Prompt tools for the diverge step.

| Tool | What you do | Source |
|---|---|---|
| Reversal | Flip the situation. If buyers cannot visit the dealership, the dealership comes to them. |[^167][^168] |
| Attribute | Break the product into parts and vary each part. |[^168] |
| Why-method | Ask why the need exists, then solve the layer beneath. |[^168] |
| Analogy and first principles | Borrow from another field, or rebuild from basic facts. |[^39] |

**Mini example.** Twelve notes from pharmacy owners in Pune (invented). Groups: "stock-outs I only see when a customer asks", "suppliers call at odd hours", "paper bills pile up". Reversal on the first: the supplier checks stock, not the owner. Ideas: auto-reorder from a photo of the shelf, a supplier dashboard, a weekly stock call.

**What each source adds.**
- **D&C** says to bring at least three ideas, and to critique your own before the interviewer does.[^169]
- **XLRI** says to tag each idea with complexity and priority when time is short.[^170]
- **IIMA** calls the KJ pass the step that turns notes into problem statements.[^164]

**In the interview.** The interviewer is checking range and judgement. Offer three distinct ideas, one safe, one bold, one unusual, and say how you would cut (45 seconds).

**Traps.**
- Judging ideas while you generate them. **Fix:** separate the two passes.
- Three versions of the same idea. **Fix:** vary the need, not the wording.
- Only integrations. **Fix:** include one idea that changes the model.

::: say
"Let me flip it: instead of the owner checking stock, the supplier does. That gives me three ideas, and I'll cut them on effort and impact."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.59: the research-to-affinity step, casebook page
- IIMA ProdMan PrepBook 2025-26, p.60: the KJ capture-group-label picture, casebook page
- Decode and Conquer, Lewis C. Lin, p.27-30: three brainstorming tools and how many ideas to bring, book pages
- XLRI Prometheus PM Casebook 2025, p.34: the Reversal Method, casebook page

## Design sprint

**What it is.** A five-day process for answering a big question by designing, prototyping and testing with customers. Jake Knapp began running sprints at Google in 2010 and brought them to GV in 2012.[^171]

**Use it when.** The decision is high stakes, the team is cross-functional and you need real user feedback before months of work. **Skip it when.** The problem is small or already well defined, the scope is only a few days, or the right people cannot be in the room all week.[^172]

**How, step by step.** The GV day plan.[^171]
1. Monday: set a long-term goal, map the challenge, ask experts, pick a target.
2. Tuesday: remix existing ideas, then sketch alone.
3. Wednesday: critique, decide, build a storyboard.
4. Thursday: build a realistic "fake it" prototype in one day.
5. Friday: interview customers while the team watches, then decide next steps.

Silent individual sketching keeps loud voices from steering the room.[^5]

**Mini example.** An insurer wants to cut claim drop-offs (invented). Monday: map the claim journey and pick photo upload as the riskiest step. Thursday: a clickable fake. Friday: 5 policyholders, 3 get stuck at the upload instructions (illustrative). They rewrite that step before any build.

**What each source adds.**
- **Wikipedia** gives a team of 4 to 7 and one-on-one tests with 5 to 6 target users. GV's own page gives neither number.[^173] <span class="badge unconfirmed">Unconfirmed</span>
- **Jake Knapp and John Zeratsky** describe it as a scripted path from zero to a tested prototype in five days. It began when a stalled project at Google was rescued by one focused week that produced a prototype, not a perfect document.[^174][^175]
- **John Zeratsky** says it turns an abstract idea into something people can click, which saves a startup time before the money runs out.[^176]
- **IIMA** has the argument for it: get early versions to users and use prototypes before scaling.[^177]
- **SVPG** warns that one sprint does not replace a weekly discovery habit.[^15]

**Where sources disagree.** The name "design sprint" also covers a five-phase book by other authors (Understand, Diverge, Converge, Prototype, Test). Same idea, different labels.[^173] IIMC credits CIRCLES to Jake Knapp. That looks like a mix-up with the sprint. D&C names Lewis Lin. See [CIRCLES](#r1-discovery-and-design-frameworks~circles).[^178]

**In the interview.** The interviewer is checking that you know when a heavy process is worth it. Pitch it for a high-stakes, cross-functional call with a named decider, never for a small change (30 seconds).

**Traps.**
- Running it with no decision maker. **Fix:** name one.
- Testing a finished product instead of a fake. **Fix:** fake the surface.
- Using it as a substitute for weekly discovery. **Fix:** treat it as one burst.

::: say
"If the stakes are high, I'd run a one-week sprint: map, sketch, decide, build a fake, and test with five users on Friday."
:::

**Go deeper.**
- [gv.com](https://gv.com/sprint): the originator's day-by-day, article
- [Lenny's Podcast, Jake Knapp + John Zeratsky, 01:27:10](https://www.youtube.com/watch?v=cuce7zvOFHY&t=5230s): origin story and why a prototype beats a document, podcast
- [oreilly.com](https://oreilly.com/library/view/design-sprint/9781491923160/ch02.html): when to and not to sprint, book preview
- [aakashg.com](https://aakashg.com/product-discovery-techniques): sprints inside a wider toolkit, article

## Foundation Sprint

**What it is.** A shorter workshop by Jake Knapp and John Zeratsky that comes before design sprints. It runs two days with a team of five or fewer including the Decider, and ends in a Founding Hypothesis: the customer, the approach and the differentiation. Design sprints then test that hypothesis.[^179]

**Use it when.** A new team or product lacks a shared view of who it serves and why it wins. **Skip it when.** The strategy is settled. Go straight to a [Design sprint](#r1-discovery-and-design-frameworks~design-sprint).

**How, step by step.**
1. Day one morning: pick the customer, the problem, the advantage and the competitors.[^179]
2. Write answers silently, vote with dots, and let the Decider choose (Note-and-Vote).
3. Write the Founding Hypothesis in one sentence.
4. Test it with design sprints.

**Mini example.** A founder team for a school-fee fintech (invented). Customer: parents of private-school children in tier 2 towns. Hypothesis: for these parents, a monthly instalment plan, not a loan, will win against school-run cash counters.

**What each source adds.** Only the Lenny's Newsletter page is used here. Some detail on it sits behind a paywall, so treat the day-by-day as partly unchecked.[^179] <span class="badge unconfirmed">Unconfirmed</span>

**In the interview.** Mention it as a way to set strategy before building (15 seconds). Skip the mechanics unless asked.

**Traps.**
- Letting the loudest voice win. **Fix:** vote silently.
- No Decider. **Fix:** name one.

::: say
"Before building, I would fix the customer and our edge in a two-day workshop, then test that one-sentence hypothesis."
:::

**Go deeper.**
- [lennysnewsletter.com](https://lennysnewsletter.com/p/introducing-the-foundation-sprint): the introduction by its authors (partly paywalled), article

## MVP types

**What it is.** The version of a product that gives the most validated learning for the least effort. It is not a half-built product. Eric Ries says the name misleads: it is the most efficient way to test a hypothesis.[^180][^181] FMS adds that the aim is to learn, not to perfect.[^182]

**Use it when.** You are asked "what would you build first?" **Skip it when.** The risk is known and small. Just ship.

**How, step by step.**
1. Name the riskiest assumption. See [Assumption testing](#r1-discovery-and-design-frameworks~assumption-testing).
2. Choose the cheapest type that tests it (table below).
3. Fix a signal and a threshold before you start.[^183]
4. Size it. List the features, cut the list in half, then in half again. If it still feels hard, you have not said what you want to learn.[^184]
5. Pick content from the top use cases and list what waits for later.[^185][^72]
6. Run it, then build, change or drop.

**Formula or scale.** Types, cheapest first. Naming differs by source.

| Type | What you do | What it proves |
|---|---|---|
| Fake door or landing page | Show the offer with a sign-up button | Interest only, a weak signal[^104] |
| Smoke test | A page or video that tests demand | Interest, not behaviour[^183] |
| Sell before build | Take pre-orders | Willingness to commit[^183] |
| Concierge | Do the service by hand, openly | The service is wanted[^186] |
| Wizard of Oz | Look automated, with humans behind it | Demand and operations[^186] |
| Single feature | Ship only the core action | The core is valuable[^187] |

Itamar Gilad ranks a longer ladder, no-code tests first (fake door, smoke test, Wizard of Oz, concierge, usability test), then rough builds for early adopters, then fuller builds with dogfooding. His Gmail tabbed-inbox test used an HTML facade and no code.[^188]

**Mini example.** A rural lab-pickup idea. Concierge test: the founder collects samples by hand in 20 villages, booked over WhatsApp. Signal: 30 percent rebook within 4 weeks (illustrative).

**What each source adds.**
- **IIMA** says the MVP is the most misunderstood concept in PM. Instead of a full AI resume-review platform, ship "upload PDF, get a score".[^187]
- **IIMA** puts a heavy, high-impact feature in a later release and trust-critical cheap fixes in the MVP.[^189][^190]
- **XLRI** says to always propose the MVP first, then the iterations, and to shrink a high-effort idea into an experiment.[^59][^39]
- **Marty Cagan** calls the experiment an "MVP Test", so nobody mistakes it for a product.[^191]
- **Marily Nika** says for an AI idea, do not train a model first. Build a small prototype and fake what the model will do.[^192]
- **BTC-CC** says a clickable prototype and a short demo clip beat wired-up APIs in a case competition.[^13]

**Where sources disagree.** Is a smoke test or waitlist an MVP? Aakash says a waitlist is a proof of concept, not an MVP. Cagan would call it an MVP Test. Say "test" in an interview and skip the argument.[^193] Also, XLRI defines Must items as the MVP, but its worked MVP also includes Should items.[^72][^194]

**In the interview.** The interviewer is checking that you can cut scope and name the signal. Say the need, the smallest test and the pass mark (30 seconds). Expect "What if the signal is weak?" Answer: change the offer once, then stop.

**Traps.**
- An MVP with ten features. **Fix:** one core action.
- No signal fixed in advance. **Fix:** write the threshold first.
- Calling a sign-up page proof of demand. **Fix:** call it interest.
- Coding an early product and calling it an MVP. **Fix:** prefer a cheap prototype.[^15]

::: say
"The riskiest bet is whether villagers will book at all, so I'd run the pickups by hand for a month and watch repeat bookings."
:::

**Go deeper.**
- [startuplessonslearned.com](https://startuplessonslearned.com/2009/08/minimum-viable-product-guide.html): Ries's original definition, article
- [Lenny's Podcast, Itamar Gilad, 00:50:13](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3013s): a full ladder of tests that stand in for an MVP, podcast
- [svpg.com](https://svpg.com/minimum-viable-product): Cagan on the two meanings, article
- [news.aakashg.com](https://news.aakashg.com/p/mvp-the-most-misused-term-in-tech): worked examples and the misuse argument, article
- IIMA ProdMan PrepBook 2025-26, p.19: the casebook definition and example, casebook page
- XLRI Prometheus PM Casebook 2025, p.38: an MVP list and a later list in a worked answer, casebook page

## Minimum lovable product

**What it is.** The counter-view to the minimal MVP. In a crowded market, the bar is not "minimum viable" but "minimum lovable". The quality users expect depends on what they use today.[^195][^196]

**Use it when.** Users already have a decent alternative and a bare-bones product would lose to it. **Skip it when.** You replace a spreadsheet or a paper process. A smaller set can be lovable there.

**How, step by step.**
1. Ask what the user uses today and how good it is.
2. Pick the few jobs you will do well. Zhang prefers five areas done well over fifteen done minimally.[^197][^198]
3. Add delight ("pixie dust") in a few chosen places, since time and staffing limit scope.[^199]
4. Test with real users and check whether they would be unhappy to lose it.

**Mini example.** A UPI-based bill splitter for flatmates (illustrative). Existing payment apps split bills clumsily. Lovable cut: one screen, instant split, a nudge message in the flat group chat. Skip receipts, budgets and graphs.

**What each source adds.**
- **Ries** says early quality can be thrown away and the customer defines quality.[^200]
- **Zhang** says a barely viable product will not be loved in a crowded market.[^201]

**Where sources disagree.** Ries and Zhang depend on who the customer is and what they use today. See [MVP types](#r1-discovery-and-design-frameworks~mvp-types).

**In the interview.** The interviewer is checking that you match quality to the competition. Say what the user uses today and why your cut beats it (25 seconds).

**Traps.**
- Using "lovable" as a reason to build everything. **Fix:** cap it at a few jobs.
- Ignoring delight. **Fix:** pick two touches.

::: say
"Users already have a decent option, so a bare MVP loses. I'd do fewer things, but make the one core action delightful."
:::

**Go deeper.**
- [Lenny's Podcast, Jiaona Zhang, 00:17:10](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1030s): the lovable bar and when to apply it, podcast
- [Lenny's Podcast, Eric Ries, 00:28:22](https://www.youtube.com/watch?v=xzebbzIntFc&t=1702s): the MVP side of the argument, podcast

## Wireframe vs prototype

**What it is.** A wireframe is a low-fidelity blueprint of information, layout and direction. It is built simply so users test behaviour and not looks. A prototype is a working model with colour, animation and real content, at medium to high fidelity, used in usability tests.[^202][^203]

**Use it when.** The design flow asks for screens or you must show what the prototype day produces. **Skip it when.** The question is about strategy. Draw a box diagram and move on.

**How, step by step.**
1. Sketch the key screens on paper or in a tool. IIMB-CB names Balsamiq, Figma and Adobe XD.[^203]
2. Keep the wireframe grey: layout, labels, flow, no colour.
3. Turn the riskiest flow into a clickable prototype.
4. Make several versions to compare, and keep it fast.[^37]
5. Test with users and revise.

**Mini example.** Medicine reorder flow (illustrative). Wireframe: four grey boxes, "last order", "change quantity", "pay", "confirm". Prototype: the same flow in Figma with real medicine names, so five users can tap through.

**What each source adds.**
- **BTC-CC** says the winning team made a clickable prototype and embedded a walkthrough video in the deck. Skip wired APIs. Reviewers will not chat with a bot, so show sample questions or a clip.[^13]
- **Marily Nika** says for AI ideas, a small Figma prototype with a faked model tests the idea before training.[^192]

**In the interview.** The interviewer is checking that you match fidelity to the question. Offer a wireframe sketch in 60 seconds, and say what you would test next.

**Traps.**
- Colour and polish on a wireframe. **Fix:** keep it grey.
- A prototype with no test plan. **Fix:** write what you will watch for.

::: say
"I'll sketch this as a grey wireframe, four boxes, then build the one risky step as a clickable prototype for five users."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.73-74: definitions and tools, casebook pages
- ISB BTC session notes: winning product case competitions 2026, p.6: what winners built, notes page

## Hook model

**What it is.** Nir Eyal's loop for habit-forming products: trigger, action, variable reward, investment. Triggers are external at first (a notification), then internal (boredom, anxiety). The action should be as easy as possible. Unpredictable rewards create wanting. The investment (time, data, effort, social capital or money) improves the next pass.[^204] IIMA maps the loop on a language-learning app.[^205]

**Use it when.** An engagement or retention question, or "why do users come back or leave?" **Skip it when.** The product is rarely used or a habit would not help the user. A yearly renewal needs one well-timed reminder, not a streak.[^206]

**How, step by step.**
1. Check fit first with the Habit Zone: plot how often the behaviour happens against how rewarding it feels. Habits form where both are high enough, and a rare behaviour can still form one if the perceived value is high.[^207]
2. Name the internal trigger: the feeling that sends users in.
3. Make the action tiny. Raise ability before motivation, since motivation is costly.[^206] See [Fogg behavior model](#r1-discovery-and-design-frameworks~fogg-behavior-model).
4. Design a reward with variety, not the same every time.
5. Add an investment that stores value: history, followers, preferences.
6. Run the ethics test (below) before you ship.

**Formula or scale.** Eyal's Manipulation Matrix asks two questions: would you use it yourself, and does it materially improve users' lives.[^208]

| Use it yourself | Improves lives | Maker type |
|---|---|---|
| Yes | Yes | Facilitator |
| No | Yes | Peddler |
| Yes | No | Entertainer |
| No | No | Dealer |

**Mini example.** A medicine-adherence app. Trigger: an 8 pm alert plus the habit of dinner, and the anxiety of missing a tablet. Action: one tap on "taken". Reward: a short note from the daughter that varies by day. Investment: a month of stored history that the doctor can see. Fix the weakest link first.

**What each source adds.**
- **Eyal** says Hooked is about building habits for good: language, exercise, saving money, enterprise software. Most companies' real problem is that nobody cares.[^209]
- **Eyal** says internal triggers such as boredom or anxiety drive more behaviour than we credit.[^210]
- **FMS** pairs the Hook model with the Fogg model, and says to use them for engagement design, drop-off analysis and judging which features build habits.[^211]
- **BTC-HB** lists Hooked as good-to-read for conversation material. One gaming candidate used it to redesign a Ludo app for day-1 retention.[^212][^213]
- **IIMB-S** shows a casebook answer turning variable reward into a post-order scratch-card feature, which is how interviewers expect the model to become a feature.[^214]
- **XLRI** requires "engagement hooks" inside a favourite-app answer.[^215]

**Where sources disagree.** Ethics. Eyal puts true pathological addiction at about three to five percent of people, and says the techniques work but are not mind control. Critics he cites say technology is rewiring brains. The safe interview line is to name a habit the user would endorse.[^216]

**In the interview.** The interviewer is checking that you can turn a retention goal into a mechanism. Name the internal trigger, the one-tap action, the reward variety and the stored investment, then say whether the product sits in the habit zone (45 seconds). Expect "Isn't that manipulative?" Answer with the Manipulation Matrix.

**Traps.**
- Bolting streaks onto a low-frequency product. **Fix:** check frequency and benefit first.
- Rewards that are always identical. **Fix:** add variety.
- Optimising for compulsion, not benefit. **Fix:** ask whether the user is better off.

::: say
"The feeling that brings people back is worry about a missed tablet. I'd make the action one tap and store their history, so tomorrow's alert matters more."
:::

**Go deeper.**
- [nirandfar.com](https://nirandfar.com/how-to-manufacture-desire): the four steps in Eyal's words, article
- [techcrunch.com](https://techcrunch.com/?p=639197): the Habit Zone, article
- [techcrunch.com](https://techcrunch.com/?p=581552): the Manipulation Matrix, article
- [Lenny's Podcast, Nir Eyal, 01:10:08](https://www.youtube.com/watch?v=WSscIIY609c&t=4208s): what Hooked is for and is not, podcast
- IIMA ProdMan PrepBook 2025-26, p.22-23: a worked loop, casebook pages
- ISB BTC Handbook 2024, p.136: Hooked used in a gaming interview, handbook page

## Fogg behavior model

**What it is.** BJ Fogg's model says a behaviour happens when motivation, ability and a prompt come together at the same moment. If it does not happen, one of the three is missing. Shorthand: B = MAP.[^217] FMS names it with the Hook model as the two habit frameworks, with Instagram, Duolingo and Spotify as examples.[^211] The source page is thin, and I did not read the book.

**Use it when.** A funnel step drops and you must say why. **Skip it when.** You need the full habit loop. Use the [Hook model](#r1-discovery-and-design-frameworks~hook-model).

**How, step by step.**
1. Name the target behaviour: one action, not a goal.
2. Ask if there was a prompt. Did the user see a cue at that moment?
3. Ask about ability. Is it simple, quick and clear?
4. Ask about motivation. Does the user want the result right now?
5. Fix the weakest. Make the action easier before you try to raise motivation.[^206]

**Mini example.** Only 40 percent of users who get a reminder log their blood sugar (illustrative). Prompt: present. Ability: login takes four taps. Motivation: fine. Fix: open the logger straight from the notification.

**In the interview.** The interviewer is checking that you can diagnose before you build. Use it as a three-question filter for any drop (20 seconds).

**Traps.**
- Pouring effort into motivation (rewards, copy). **Fix:** shave steps first.
- Counting a notification as a prompt when it arrives at a bad time. **Fix:** check timing.

::: say
"The prompt is there and motivation looks fine. Ability is the gap: four taps to log. I'd open the logger from the notification."
:::

**Go deeper.**
- [behaviormodel.org](https://behaviormodel.org): the model's home page, thin
- FMS ProdSoc Product Casebook 2025-26, p.25: where it is used in cases, casebook page
- [nirandfar.com](https://nirandfar.com/how-to-manufacture-desire): how it feeds the Action step, article

## Usability heuristics

**What it is.** Ten rules of thumb from Jakob Nielsen for judging an interface. Nielsen developed them with Rolf Molich in 1990 and refined them in 1994 from an analysis of 249 usability problems. They are broad rules, not specific guidelines.[^218] IIMA lists them under the test step.[^4] The old card gave the author and date from memory. They are now sourced.

**Use it when.** You critique an app or review a flow before launch. **Skip it when.** You need to know whether users want the product. A heuristic review cannot tell you that.

| Heuristic | In plain words |
|---|---|
| Visibility of system status | Show what is happening (a loader, a tracker) |
| Match with the real world | Use words and icons people know |
| User control and freedom | An exit, undo and redo |
| Consistency and standards | Same word, same look, same behaviour |
| Error prevention | Make mistakes hard, confirm risky acts |
| Recognition over recall | Show options, do not make people remember |
| Flexibility and efficiency | Shortcuts for experts, simple for novices |
| Aesthetic and minimalist design | Show only what is relevant |
| Error recovery | Plain error messages that say what to do |
| Help and documentation | Short, task-based, searchable help |

IIMA ProdMan PrepBook 2025-26, p.62[^218]

**How, step by step.**
1. Walk one task end to end.
2. Note each break against a heuristic.
3. Rate the severity (see [Heuristic evaluation and severity](#r1-discovery-and-design-frameworks~heuristic-evaluation-and-severity)).
4. Pick the two or three that bite and say them aloud.

**Mini example.** A UPI payment fails and shows "Error 5003". That breaks error recovery (no next step) and status visibility (was money debited?). Severity high, as it hits money.

**What each source adds.**
- **NN/g** gives a plain example for each heuristic, which helps you speak naturally. Recognition over recall: it is easier to confirm a capital city than to name it.[^218]
- **Shreyas Doshi** says users like to feel smart, fear the unknown and avoid looking gullible. That explains why status and error prevention matter in payments.[^219]
- **Melissa Tan** says five target users doing a think-aloud session find most onboarding problems, and A/B tests fit poorly at low volume.[^8]
- **IIMC** puts four lenses (usefulness, efficiency, innovativeness, improvements) on top of heuristic checks.[^220]

**Where sources disagree.** The ten are not laws. A hamburger menu breaks recognition over recall but can be a fair trade on a small screen. A heuristic review cannot replace research with users.[^221]

**In the interview.** The interviewer is checking that your critique is tied to tasks. Name two heuristics with the screen that breaks them (30 seconds).

**Traps.**
- Listing all ten for every screen. **Fix:** pick the two or three that bite.
- Treating heuristics as taste. **Fix:** tie each to a task.

::: say
"The failure message breaks two heuristics: it does not say what to do next, and it does not tell me whether my money moved."
:::

**Go deeper.**
- [nngroup.com](https://nngroup.com/articles/ten-usability-heuristics): the ten, with examples, article
- [nngroup.com](https://nngroup.com/articles/how-to-conduct-a-heuristic-evaluation): run an evaluation, article
- IIMA ProdMan PrepBook 2025-26, p.62-63: the list in a design-thinking test step, casebook pages
- [Lenny's Podcast, Judd Antin, 00:35:58](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=2158s): a concrete fast usability win, podcast

## Heuristic evaluation and severity

**What it is.** A structured expert review. Several evaluators check an interface against the ten heuristics, then rate each problem so the team knows what to fix first.[^221]

**Use it when.** You must find usability problems fast and cheaply, or say which one to fix first. **Skip it when.** You can watch real users. Watching beats judging.

**How, step by step.** The NN/g procedure.[^221]
1. Use three to five evaluators, each working alone so they do not see each other's findings.
2. Narrow the scope by task, section, user group or device.
3. Allow about one to two hours.
4. First pass: learn the product. Second pass: note each violation with its heuristic and a recommendation.
5. Consolidate and discuss business and experience impact.
6. Rate severity after the evaluation, not while hunting for problems.

**Formula or scale.** Nielsen's severity scale, 1 Nov 1994. Inputs: frequency, impact (how hard to overcome), persistence (one-off or repeated), and market impact.[^222]

| Rating | Meaning |
|---|---|
| 0 | Not a problem |
| 1 | Cosmetic |
| 2 | Minor |
| 3 | Major |
| 4 | Catastrophe, fix before release |

One evaluator's rating is unreliable. The mean of about three is usually acceptable.

**Mini example.** A diagnostics app (invented). Three evaluators find "report download fails silently" and "icon labels in English only". Ratings 4, 4, 3 for the first, 2, 3, 2 for the second. Fix the first before release.

**What each source adds.**
- **NN/g** says a violation is not always a problem, and you should not break a heuristic on the bet that you are the exception without testing.
- **Judd Antin** says micro research such as usability is the high-return kind and can run in days.[^223]

**Where sources disagree.** The evaluation article describes no formal severity scale, while Nielsen's older article gives the 0 to 4 scale. Both are NN/g pages.

**In the interview.** The interviewer is checking that you rank problems, not list them. Give two problems with a rating and the reason each time (30 seconds).

**Traps.**
- One evaluator, one rating. **Fix:** average at least three.
- Rating while you search. **Fix:** rate after.

::: say
"Silent download failure is a four: it is frequent, it blocks the task and users cannot work around it. The label issue is a two."
:::

**Go deeper.**
- [nngroup.com](https://nngroup.com/articles/how-to-conduct-a-heuristic-evaluation): run an evaluation step by step, article
- [nngroup.com](https://nngroup.com/articles/how-to-rate-the-severity-of-usability-problems): the severity scale, article
- [nngroup.com](https://nngroup.com/articles/ux-research-cheat-sheet): where heuristic review sits among methods, article

## Rams design scorecard

**What it is.** Lewis Lin's suggested starting scorecard for a design critique: Dieter Rams's ten principles of good design. A good design is innovative, useful, aesthetic, understandable, unobtrusive, honest, long-lasting, thorough down to the last detail, environmentally friendly, and as little design as possible.[^224]

**Use it when.** You need criteria fast for "what makes this product well designed?" **Skip it when.** The prompt is about metrics or strategy.

**How, step by step.**
1. Fix the criteria before you judge. Cap them at three.[^224]
2. Lin says the four easiest to defend are innovation, utility, ease of use and honesty. Pick three.
3. For each, say whether the product meets it, with a specific screen or behaviour.
4. Contrast with a similar product.
5. Judge each criterion both ways: a pro and a con, for the user and for the company.[^225]

**Mini example.** A pharmacy delivery app (invented). Utility: finds the cheapest generic in two taps. Ease of use: re-order from a past prescription. Honesty: a pre-ticked "express delivery" box adds Rs 49, so it fails. Rival X shows delivery charges before the cart.

**What each source adds.**
- **D&C** shows three worked critiques with the author's comments. One favourite-product answer is praised for stating criteria and comparing with peers but marked down for choosing what everyone picks.[^226]
- **D&C** shows a page-by-page format: what you like, what you hate, what you would test. The book notes that the sample answer has little on layout, so add a layout idea.[^227]
- **D&C** adds that you should walk through how the feature works first, because many candidates overestimate their knowledge.[^228]

**In the interview.** The interviewer is checking that your judgement rests on named standards. State three criteria in ten seconds, then judge.

**Traps.**
- Reciting all ten. **Fix:** cap at three.
- All praise or all attack. **Fix:** both sides, with a rival.

::: say
"I'll judge it on three things: utility, ease of use and honesty. It passes the first two, and it fails honesty because of a pre-ticked paid option."
:::

**Go deeper.**
- Decode and Conquer, Lewis C. Lin, p.13: the list and how Lin tells you to use it, book page
- Decode and Conquer, Lewis C. Lin, p.15-20: three critique answers with comments, book pages
- Decode and Conquer, Lewis C. Lin, p.46-51: a page-by-page critique and its limits, book pages

## App critique scorecard

**What it is.** A way to judge an app against a few stated criteria instead of personal taste. D&C advises capping criteria at three, showing how the product meets or misses each, and backing it with specifics and comparisons.[^229]

**Use it when.** "Critique app X" or "what do you like or dislike about it?" **Skip it when.** You are asked to improve a goal. Use [Improve a product](#r1-discovery-and-design-frameworks~improve-a-product).

**How, step by step.**
1. State context and goal: why this app, what the user and business want, and what you can cover in the time.[^91]
2. Open with a short precursor: value proposition, business model and target audience.[^220]
3. Name the job and the personas, split by familiarity (new, intermediate, expert) and by ability (vision, hearing, motor, cognitive).[^230]
4. Walk the main flow aloud so you and the interviewer share the same facts.[^228]
5. Choose three criteria (see the table) and score each with one proof and one rival comparison.
6. Cover the aesthetic, functional and strategic layers, and tie the strategic one to company goals.[^231][^232]
7. Give two improvements with a metric, then summarise.

**Formula or scale.** Three sets of criteria.

| Source | Criteria |
|---|---|
| D&C | Any three, for example Rams: innovation, utility, ease of use, honesty[^224] |
| IIMC | Usefulness, efficiency, innovativeness, improvements[^220] |
| IIMB-CB | Aesthetic, functional, strategic layers[^230] |

A strong answer ties the three criteria to the job, cites a specific screen and a rival, and ranks strengths and gaps. A weak one says "good UI" and stays vague. Score depth (beyond looks) and the close (two fixes, one metric).[^233]

**Mini example.** UPI app. Criteria: usefulness, ease, trust. Ease: pay in three taps, rival needs five. Trust: "payment pending" gives no time estimate. Fixes: show a refund ETA, add a status page.

**What each source adds.**
- **IIMC** lists four mistakes: judging looks over function, being rigid about a pre-chosen app, praise without substance, and describing the UI without reasoning. It also says to judge against personas, not your own taste.[^220][^234]
- **Claire Vo** recommends outside-in teardowns: what is good, what is bad, how would I write the PRD, what would I measure, what are the error states.[^235]
- **Ken Norton**, as a hiring manager, wants a candidate who raises real concerns, teaches him something, and offers ideas that seem obvious afterwards. Refusing to critique is a weak signal.[^236]
- **Mika Reyes** advises criticising your own ideas too, then saying what you would improve with more time.[^237]

**Where sources disagree.** IIMC has four lenses and D&C caps criteria at three. Pick three of the four and name them. The IIMB-CB chapter heading also says five steps while its intro says six frameworks, and five are listed.[^91]

**In the interview.** The interviewer is checking depth and honesty. Give criteria, evidence, a rival and a fix (3 to 4 minutes). Expect "What would you measure?" Give the metric tied to the weakest criterion.

**Traps.**
- Judging looks over function. **Fix:** tie it to the job.
- Praise only. **Fix:** rank gaps too.
- Describing screens. **Fix:** give reasons.

::: say
"I'll judge it on usefulness, ease and trust. On trust, it fails: 'pending' with no time estimate. I'd add a refund ETA and track support calls."
:::

**Go deeper.**
- Decode and Conquer, Lewis C. Lin, p.15-20: three critique answers with comments, book pages
- IIMC PM Casebook 2023-24, p.54-57: the four-lens frame and a full critique, casebook pages
- IIMB One Stop ConceptBook, p.46-50: job-first critique chapter, casebook pages
- [Lenny's Podcast, Claire Vo, 01:12:45](https://www.youtube.com/watch?v=aXGo1o_baBo&t=4365s): how to run a teardown to train judgement, podcast
- [bringthedonuts.com](https://bringthedonuts.com/essays/productmanager.html): what a hiring manager listens for, essay

## Product teardown method

**What it is.** An eight-step method that joins goal, users, problems, solutions and metrics into one answer. XLRI sets it out for "How would you improve X for Y?".[^39] It is also how Claire Vo trains product judgement on products you do not own.[^235]

**Use it when.** The prompt is to improve, critique or redesign an existing product. **Skip it when.** The product is new. Use [CIRCLES](#r1-discovery-and-design-frameworks~circles).

**How, step by step.**[^39]
1. Understand the problem statement. Fix the goal from the AARRR menu (revenue, engagement, retention, growth). Template: "How would you improve [goal] for [product]?"
2. Find the users: stakeholders with pain points, goals, context and use cases. Airbnb has hosts, guests and the company.
3. Find the gaps with JTBD and five whys, and draw a user journey.
4. Prioritise problems that matter to users and match the goal. Pick the framework by lifecycle stage.
5. Brainstorm several solutions with analogies and first-principles thinking. State the trade-offs.
6. Prioritise by impact against effort. If effort is high, break it into experiments or an MVP.
7. Decide success metrics: the headline metric from the goal, an awareness metric (low means a discovery problem), an adoption metric (low means a usability problem), and do-not-disturb metrics.
8. Summarise in one slide: the solution, how you got there and why it is better.

**Mini example.** Improve retention for a meal-planning app in Tier 2 cities (illustrative). Users: home cooks and the family member who shops. Problem: ingredients on the plan are not stocked locally. Solution: swap suggestions from what the nearest kirana carries. Metrics: week-4 retention, plan completion, do-not-disturb on order cancellations.

**What each source adds.**
- **IIMC** explains Five Whys: ask why until the cause appears, noting that five is a guide and the method can narrow your view.[^238] See [Five Whys](#r4-metrics-and-formulas~five-whys).
- **Claire Vo** adds the habit: write the PRD you would have written and list the error states.[^235]

**In the interview.** The interviewer is checking that the answer reads end to end. Say the eight steps in a one-line outline, then go (15 seconds). Close with the one-slide summary.

**Traps.**
- Skipping the goal. **Fix:** fix the goal first.
- Solutions before ranked problems. **Fix:** rank problems.
- Metrics that only count success. **Fix:** add do-not-disturb metrics.

::: say
"My goal is week-4 retention. The top problem is plan items that local shops do not stock, so I'd offer swaps, and I'd watch order cancellations as a guardrail."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.90: the eight-step method, casebook page
- IIMC PM Casebook 2023-24, p.18: Five Whys with a worked chain, casebook page
- [Lenny's Podcast, Claire Vo, 01:12:45](https://www.youtube.com/watch?v=aXGo1o_baBo&t=4365s): outside-in teardowns, podcast

## Product sense

**What it is.** The skill behind every design, improve and favourite-product answer: judging who the user is, what they struggle with and what is worth building. It is a skill, not a framework. Aced breaks it into empathy, domain knowledge and creativity.[^239] Shreyas Doshi names five parts: empathy, simulation, strategic thinking, taste and creative execution. His post does not teach an interview structure.[^240]

**Use it when.** You prepare for any product round. The frameworks on this shelf are scaffolds for it. **Skip it when.** You are asked for a calculation or a metric formula. Answer-structures live in [Product sense scaffolds](#r7-interview-answer-structures~product-sense-scaffolds).

**How, step by step.** Habits that build it.
1. Empathy: talk to varied users and keep asking why.[^239]
2. Domain knowledge: read and listen on a routine, for example one industry per week.
3. Creativity: use more apps than your friends and question each detail. BTC-HB lists the same habit, using apps you would not normally use and asking why each feature exists, over three to five months.[^241]
4. Simulate: before you build, run the user's day in your head and say where it breaks.
5. Compare: for every product you use, write one thing you like, one you dislike and the metric you would watch. See [Product teardown method](#r1-discovery-and-design-frameworks~product-teardown-method).

**Mini example.** You use a utility-bill payment app daily (illustrative). You notice that the receipt is buried three taps deep. Your note: "Users pay for proof, not for the payment. A receipt on the success screen would cut support questions. I'd watch repeat receipt downloads."

**What each source adds.**
- **IIMB-CB** says interviewers test empathy directly, so show the user's feelings and context.[^232]
- **Judd Antin** warns: "You are nothing like the user." Test your picture of the user against real people.[^242]
- **Ravi Mehta** opens screening with "tell me about a product you love". He reads the answer as a window into what the person values.[^243][^244]
- **Doshi** also names three PM senses (execution, analytical, product) in an older thread.[^44]

**Where sources disagree.** Aced gives three parts and Doshi five. The parts overlap: Aced's creativity covers Doshi's taste and creative execution. Pick one list and rehearse it.

**In the interview.** The interviewer is checking whether you notice what others skip. Show it in small ways: name a specific user moment, a specific friction and a specific fix (20 seconds each).

**Traps.**
- Saying "I have good product sense". **Fix:** show it with one observation.
- Treating the user as yourself. **Fix:** name how they differ from you.

::: say
"Users pay for proof, not just for the payment. The receipt is three taps deep, so I'd put it on the success screen."
:::

**Go deeper.**
- [aced.io](https://aced.io/blog/product-sense): the three parts and practice habits, article
- [shreyasdoshi.substack.com](https://shreyasdoshi.substack.com/p/why-product-sense-is-the-only-product): what product sense is made of, article
- [Lenny's Podcast, Ravi Mehta, 01:17:34](https://www.youtube.com/watch?v=tncs0m5pmQg&t=4654s): why interviewers ask what you love, podcast
- ISB BTC Handbook 2024, p.6: the app-habit advice, handbook page

## CIRCLES

**What it is.** A seven-step memory aid for design questions, created by Lewis Lin and trademarked as the CIRCLES Method. Lin says candidates stumble in four places: starting, rambling, ending, and giving a solution with no context. The steps guard against all four, for apps, sites and physical products alike.[^245] The letters: Comprehend, Identify, Report needs, Cut through prioritisation, List solutions, Evaluate trade-offs, Summarise. FMS calls it a six-step framework although the letters make seven.[^246] It fits build-new and improve questions.[^54]

**Use it when.** "Design X for Y", "build a product for...", or an improve question where you must pick a user and a problem. **Skip it when.** The prompt is metrics, RCA, estimation or strategy. A Facebook-reactions question was posed as strategy, and the interviewer did not want a design answer.[^247][^248] Also skip steps the interviewer hands you. If they give the user, confirm in a line and start at needs. If they give the need too, start at List.[^249]

**How, step by step.**

*C, Comprehend.*
1. Ask only what is it, who is it for, why do they need it, how does it work. Lin calls these the "3W's and H" and trims the long list because interviewers run out of patience.[^250] IIMA says three to four questions.[^35]
2. Pull up the live product so you and the interviewer picture the same thing. If you have never used it, say so. Lin stopped a candidate 45 seconds in because she rambled, then learned she had never used Windows 8.[^251]
3. Fix a measurable goal and expect a push. One candidate offered a 10 percent rise in sessions in a year, and the interviewer asked for 30 percent in three months.[^252]
4. Add constraints (deadline, manpower), platform, and how the company earns.[^29][^36][^38]
5. If the interviewer will not answer, state an assumption and invite correction.[^253]

*I, Identify.*
6. List two to three personas, choose one and give the reason. Lin says all-in-one products are rarely good, so one segment makes a better product.[^35][^254]
7. Show the chosen persona on a 2x2 card. Include non-user stakeholders and ask which persona the interviewer prefers.[^33][^38] See [Personas and segments](#r1-discovery-and-design-frameworks~personas-and-segments).

*R, Report needs.*
8. Build a short journey for the chosen persona, mark where friction peaks, and end with three crisp problems. ISB's IIMB-S adds the journey with 5Es before problem selection.[^57][^255] See [User journey map](#r1-discovery-and-design-frameworks~user-journey-map).
9. Write each need as a story: As a (role), I want (goal), so that (benefit). Lin likes it because it is short, complete and states the need without the solution.[^256] List jobs, frustrations and aspirations together.[^59]

*C, Cut through prioritisation.*
10. Pick which needs to solve now and say how. The criteria differ by book (table below). Say yours aloud.

*L, List solutions.*
11. Bring at least three ideas that differ in kind. The best is often the second or third, and a spread stops you defending one.[^169]
12. Use a prompt tool (see [Ideation and KJ method](#r1-discovery-and-design-frameworks~ideation-and-kj-method)). Think big, avoid me-too and "integrate X with Y" ideas.[^257]
13. State the obvious idea first, the fancier ones after, and keep it specific. Skip technical detail.[^258]

*E, Evaluate trade-offs.*
14. State criteria if you like, then pros and cons per option. XLRI says the criteria are optional but make you look objective.[^167]
15. Critique your own ideas before the interviewer does. Reject your own cool idea when it is impractical: one D&C answer favoured RFID and then chose simple shelf labels for cost and ease.[^259][^260]

*S, Summarise.*
16. Add a short metrics line (see disagreements). FMS puts a success matrix with AARRR or HEART before the summary, and wants an MVP plus an advanced version, a moonshot and a gap analysis against any competitor.[^249]
17. Summarise in 20 to 30 seconds, in three beats: the feature you recommend, a recap of what it is and why it helps user and company, and why it beat the others.[^261][^167]

**Formula or scale.** The Cut step, source by source. Pick one and say it aloud.

| Source | Cut criteria | How scored |
|---|---|---|
| D&C | Revenue, customer satisfaction, ease | A to C grades per need, then an overall grade. Lin admits the scores are subjective, prefers an imperfect method to none, and says A/B testing is the true judge.[^262] |
| D&C, numeric | Revenue per point of effort | Revenue impact divided by story size. 500,000 over 8 gives 62,500, against 20,000 over 2 giving 10,000.[^263] |
| D&C, variant | Customer wow, reasonable alternative, difficulty | A need people already meet by other means ranks lower.[^264] |
| XLRI | Revenue, satisfaction, ease | Rank each need on all three and add the ranks. XLRI says only "add"; if rank 1 is best, the lowest sum wins (my reading).[^167] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> |
| IIMB-CB | Depth and frequency | How acute and how often; at most four solutions after.[^80] |
| IIMA | Impact, build resources, complexity | Argue why now.[^57] |
| Stream | Revenue, satisfaction, difficulty | Grades A to F averaged into a GPA. One source, treat as an option.[^265] |

Time boxes. No CIRCLES book gives per-step minutes. Two current structures for a design round give these guides. Pick one and rehearse it.

| Source | Time guide |
|---|---|
| Ben Erez | About 35 working minutes of a 45-minute slot: assumptions and plan 3 to 5, motivation 3 to 5, segmentation 8 to 10, problems 8 to 10, solutions 8 to 10[^28] |
| Aced | Core answer of 30 to 35 minutes: clarify 60 to 90 seconds, strategy about 2 minutes, then about 5 each for users, pain points, solutions and MVP[^77] |
| D&C | Summary 20 to 30 seconds[^261] |

**Mini example.** A worked skeleton on an invented prompt: "Design a feature to help families plan a festival trip on a train-booking app." The minute split is my own guess for a 30-minute answer: 3, 4, 5, 3, 7, 5, 3. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

| Step | What you say (all numbers illustrative) |
|---|---|
| C | "Is this for the existing app, and is the goal confirmed tickets or fewer failed bookings? I'll assume confirmed tickets per family in festival weeks, up 10 percent in six months." |
| I | "Three users: a shopkeeper in Lucknow booking for five relatives, a student booking alone, a grandmother travelling with grandchildren. I'll take the shopkeeper: group bookings fail most." |
| R | "His journey: pick dates, check seats, book, pay, wait for confirmation. Friction peaks at waitlist. Three problems: he cannot tell if the waitlist will clear; a group booking fails midway; he has no fallback." |
| C | "Ranked on depth and frequency, waitlist uncertainty comes first: every festival, every family." |
| L | "Three ideas: a confirmation-chance meter with alternate trains (obvious, cheap); split journeys across two trains (smarter); a group hold across all five passengers (bolder, needs backend). By reversal, the app watches seats and pings when one opens." |
| E | "On user value, effort and risk, the meter wins. Its risk is a wrong estimate that breaks trust, so I'd show a range." |
| S | "Metrics: confirmed tickets per festival family as the headline, meter views and alternate clicks as feature metrics, and revenue per ticket as the one that may fall. I recommend the meter because it fixes the top problem cheaply." |

**What each source adds.**
- **D&C** adds the persona card, the matrix, the three brainstorming tools, the three-idea rule and the summary recipe above. It also allows you to hold a solution in mind and steer toward it, provided you still explore users and needs.[^266]
- **IIMA** coaches two to three personas, three crisp problems and two to three solutions, and says to steer the interview without naming the framework.[^35][^258]
- **XLRI** says to ask how the company earns, name stakeholders, and close with a user-journey story, then an MVP plus future iterations.[^38][^59]
- **IIMC** uses "5 W's and H" in Comprehend and tells you to cite past decisions in Cut to show prioritisation skill.[^267]
- **IIMB-CB** lists the common mistakes: jumping to features, rambling, not asking questions. It also says not to propose marketing or partnerships unless asked.[^232][^268]
- **IIMB-S** adds the journey before problems and a KPI step at the end, and allows a reversed order that derives features from pain points first.[^255][^65]
- **BTC-HB** lists Cut-step tools: MoSCoW, RICE, impact-effort, Kano and a feasibility, desirability and viability scorecard. See [Feasibility desirability viability](#r1-discovery-and-design-frameworks~feasibility-desirability-viability).[^269]
- **LogRocket** names a "Lean Circle" of three stages (explore, define and prioritise, deliver) for tight time, and says the main weakness is judging ideas against assumed personas. Add a validation step: a pilot, an A/B test, a rollback trigger.[^153]

**Where sources disagree.**
- **Authorship.** D&C and FMS say Lewis Lin. IIMC says Jake Knapp. That looks like a mix-up with the design sprint. Use Lin.[^178]
- **Step names.** IIMA calls the first two steps "Comprehend the Situation" and "Identify the Customer" on one page and "Context" and "Identify User Personas" on another.[^270][^35]
- **Naming it aloud.** IIMA says do not spell out the framework.[^271] D&C says do not recite it, and warns that an opener reading all seven steps sounded scripted.[^272] IIMB-S uses the name freely. BTC-HB calls it the best place to start, then its feedback pages say put first principles above templates.[^273][^274]
- **The S step.** D&C and IIMB-CB make it optional. IIMA fills S with KPIs: one north-star metric, a few feature metrics and the metrics that might fall. XLRI uses a three-part close. IIMB-S's approach page has no summary step, though its appendix lists one.[^258][^80]
- **Metrics.** None in D&C. A last KPI step in IIMB-S. Folded into List in the IIMB-S appendix. A success matrix before the summary in FMS.[^65]
- **Journey.** Absent in D&C, present in IIMA and IIMB-S.
- **How many ideas.** At least three (D&C), two to three (IIMA), at most four (IIMB-CB).
- **Personas.** Two to three (IIMA). See the Personas card for other counts.

Reconcile this way. Name the structure aloud ("I'll clarify, pick a user, find the needs...") but not the acronym. Add a 30-second metrics line before the 20-second summary, so you satisfy both camps. Use before, during and after only to place the trigger. These are my choices, not a source's rule.

**In the interview.** The interviewer is checking structure and the thinking under it. Erez's rubric scores five dimensions, and each needs a solid mark: clear communication, product motivation, segmentation, problem identification and solution development. Strength in one does not offset weakness in another.[^28] Expect interviewer-led rounds. At ISB, one candidate hardly got to use the framework, another ran out of time, and several interviewers asked for the rationale at every step.[^275] Spend at least 40 percent of the answer in the problem space before solutions, and check assumptions before you move on.[^276] In a case competition, skip steps and go deep on one named target group.[^277] Expect "Why this user?" Answer with the goal, then size.

**Traps.**
- Reciting the seven steps at the start. **Fix:** say the plan in your own words.
- Jumping to solutions. **Fix:** do not offer a feature before the problem is ranked.
- Imagining the user. **Fix:** Judd Antin warns that you are not the user, so cite evidence or ask.[^242]
- Three numbered ideas that are not good. Structure helps only if the content under it is sound. **Fix:** differ in kind and weigh them.
- No metrics. **Fix:** the 30-second line.

::: say
"Let me clarify the goal, then pick one user and find where their journey hurts. I'll bring three ideas, weigh them, and close with the metrics I'd watch."
:::

**Go deeper.**
- Decode and Conquer, Lewis C. Lin, p.21-32: Lin's full method, from the four stumbling points to the summary recipe, book pages
- Decode and Conquer, Lewis C. Lin, p.34-36: a short, framework-light worked answer with the interviewer's comment, book pages
- Decode and Conquer, Lewis C. Lin, p.58-61: a mechanical use of the framework and why it scored badly, book pages
- IIMA ProdMan PrepBook 2025-26, p.190: the three IIMA step pages, with do's and don'ts on p.194 and p.195, casebook pages
- XLRI Prometheus PM Casebook 2025, p.33: the step table with the rank-sum cut and Reversal Method, casebook page
- IIMB Sigma PM Casebook 2025-26, p.8-9: the ISB variant with journey and KPIs, casebook pages
- ISB BTC Handbook 2024, p.45-46: real rounds where the full framework was not used, handbook pages
- [lennysnewsletter.com](https://lennysnewsletter.com/p/the-definitive-guide-to-mastering): the current rubric and timings, with worked answers, article

## BUS framework

**What it is.** A three-step alternative to CIRCLES: Business objectives, User problems, Solutions. It rates solutions 1 to 3 on user value and ease. IGotAnOffer teaches it for product sense questions.[^278]

**Use it when.** The prompt names a metric or business goal, or you have little time. **Skip it when.** The prompt is a user-first design question where the persona is the point. Use [CIRCLES](#r1-discovery-and-design-frameworks~circles).

**How, step by step.**
1. Business: state the goal and a metric that proves it.
2. User: pick a segment, list the problems, and choose the one tied to the goal.
3. Solutions: bring a few and rate each 1 to 3 on user value and on ease. Pick the highest total.
4. For an improve question, run the same steps. For a strategy question, drop the user step.[^278]

**Mini example.** Improve a food-delivery app for tier-2 cities (invented). Business: raise weekly orders per user. User: families who order once a month because they cannot trust delivery times. Solutions: live rider tracking (value 3, ease 2), a delivery-time promise with a credit (3, 1), a repeat-order shortcut (2, 3). Pick tracking and the shortcut.

**What each source adds.** Only IGotAnOffer is used, for the steps and the 1 to 3 rating.[^278] My view is that three plain words are easy to say naturally, so BUS sounds less recited than seven letters. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**In the interview.** The interviewer is checking that your idea serves a business goal. Say the three words and move (10 seconds).

**Traps.**
- Skipping the user step. **Fix:** tie each problem to a named segment.
- Scores without reasons. **Fix:** one line per rating.

::: say
"The goal is more weekly orders. The users who order rarely do not trust delivery times. So I'd rate tracking and a repeat-order shortcut highest."
:::

**Go deeper.**
- [igotanoffer.com](https://igotanoffer.com/en/advice/product-sense-interviews): BUS and the improve variant, article

## Improve a product

**What it is.** A diagnosis task: decide what better means, find where the product leaks, make a strategic fix, and check what it damages. FMS says the core case types are design, improvement and RCA, so spend practice time here.[^279] IIMA says new design and improve questions run on the same chain.[^54]

**Use it when.** "How would you improve X?" or "how would you grow X?" **Skip it when.** The prompt says build something new. Use [CIRCLES](#r1-discovery-and-design-frameworks~circles). If it is a falling metric, use [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).

**How, step by step.**
1. Define the product in one sentence. Use it first. If you do not know it, ask the interviewer to define it.[^280]
2. Ask what improvement means: acquisition, engagement, revenue, retention. Then platform, operating system and region. Commit to one goal with a reason.[^280] Put the metric in words the interviewer can check, for example what counts as an active user.[^281]
3. Clarify why the question is asked: negative feedback, falling repeat use, or a new need.[^282]
4. Pick a segment with a reason, split by engagement or behaviour, and stay inside it.[^34] Choose by unmet need and size.[^32]
5. Map the journey and rate each pain High or Medium by its impact on that segment. Take the High ones.[^81]
6. Bring about three solutions that differ in kind. Aim for strategic, not tactical. A crash-rate fix is too small.[^283] Avoid marketing, partnership or strategy changes unless asked.[^268] Avoid me-too ideas.[^166]
7. Judge each on impact and effort. Name the trade-offs and pair each risk with a mitigation.[^284][^285]
8. Give metrics, then close with the goal, the pains kept and the solutions in one short paragraph.[^284]

**Formula or scale.** The metric set for the fix.[^39]

| Metric | Question it answers | If it is low |
|---|---|---|
| Headline | Did the goal move? | The fix is not working |
| Awareness | Do people know the feature exists? | A discovery problem |
| Adoption | Do people use it often? | A usability problem |
| Do-not-disturb | What must not move? | The fix has a side effect |

IIMA suggests two to five KPIs, for example the share of users on the new path and the uplift from session to booking.[^285]

**Mini example.** Improve a bike-taxi app. Goal: week-4 retention. Leak: a first ride in a new city fails to match a driver. Bet: a guaranteed pickup window. Side effect: cost per ride rises. Do-not-disturb: contribution margin.

**What each source adds.**
- **IIMB-CB** gives a ten-step flow: scope, segment, target, personas and pain points, prioritise pains, solutions, prioritise features, wireframes and task flow, metrics, implementation. A worked answer ends by stating the trade-offs of the chosen solution.[^286][^287]
- **D&C** says to break "engagement" into named measures (sessions, session length, daily, weekly and monthly actives) before choosing one. On a mobile app, limit scope to one flow.[^252][^288]
- **BTC-HB** says ISB interviewers expect you to size segments, mention the 4Ps and give metrics, not only rank solutions.[^289]
- **Vijay** (Mixpanel) diagnosed first: collect churn reasons, group by category, sort by revenue at risk, and make the top ten the plan. Keep a balanced slate of bold bets, small gains and debt work.[^290][^291]
- **Ben Erez** treats improve as design with a known user base. Needs are not problems, and a feature list is not an answer.[^28]
- **Mika Reyes** suggests two practical ideas and one wild one, with the goal driving the criteria.[^237]

**Where sources disagree.** Start with the user or the business? CIRCLES starts with the user and need. BUS starts with the objective. A prompt that names a metric wants the objective first.[^278] Also, IIMB-CB says no marketing or partnership ideas unless asked, while XLRI lets a CIRCLES close add pricing and go-to-market.[^59]

**In the interview.** The interviewer is checking whether you find the real leak. Spend the first minutes on goal and segment (3 to 5 minutes). Expect "What would you not build?" Answer with the trade-off you rejected.

**Traps.**
- Brainstorming over the whole app. **Fix:** locate the leak in the journey.
- Bug-fix altitude. **Fix:** change why people return.
- No side effect named. **Fix:** name one and guard it with a metric.
- Not having used the product. **Fix:** use it before the interview.

::: say
"Before ideas, I'd ask what improve means. I'll assume retention and find where new riders drop, then guard margin as the cost."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.47: the eight-step improvement dialogue, casebook page
- IIMB One Stop ConceptBook, p.16-19: the ten-step flow, casebook pages
- IIMA ProdMan PrepBook 2025-26, p.301-304: two improve answers, read for flow only, casebook pages
- Decode and Conquer, Lewis C. Lin, p.43-46: a redesign that fixes goal, persona and use case before the mockup, book pages
- [Lenny's Podcast, Vijay, 00:08:52](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=532s): a diagnosis-to-roadmap story using churn data, podcast
- [lennysnewsletter.com](https://lennysnewsletter.com/p/the-definitive-guide-to-mastering): a full rubric with solved examples, article

## Favourite product answer

**What it is.** A prepared answer of one to two minutes on a product you like, which interviewers often turn into an improve question.[^292] It tests whether you can explain why a product wins and where it falls short. RocketBlocks says graders look at communication, product sense and excitement.[^293]

**Use it when.** "What is your favourite product or app?" Prepare one or two, including a hardware one.[^283] **Skip it when.** Never skip. Prepare it.

**How, step by step.**
1. Pick the product. Not too common and not too niche.[^294] Choose one you really use, not one to impress, and not the interviewer's own product.[^236]
2. Describe it in one or two lines, centred on the biggest user problem it solves.[^283]
3. Say why you like it in the user's terms: two or three features at most, and how it beats rivals. About a minute.[^283]
4. State three criteria and back them with evidence. D&C used useful, innovative and easy to use, and compared with peers instead of listing features.[^295]
5. Name the engagement hooks and one line of USP.[^215]
6. Be ready with a least-liked feature and two or three gaps, each with one prioritised fix and its reason.[^215]
7. For the improve follow-up, ask what to improve, then use the [Improve a product](#r1-discovery-and-design-frameworks~improve-a-product) flow, strategic and not tactical.[^283]

**Formula or scale.** XLRI's five blocks, and the four follow-ups to expect.[^215][^294]

| Block | Content |
|---|---|
| Why | A story of your own use |
| How you use it | Core features and engagement hooks |
| USP | One line |
| Advantages | Two or three over rivals |
| Gaps | Two or three, each with one prioritised fix and reasoning |

Follow-ups: why is it your favourite, your favourite feature, your least favourite feature, how would you improve it. The improve answer is not personal: current pain points, how each fix solves them, success metrics.[^294]

**Mini example.** About 105 seconds: 15 on product and problem, 60 on why, 30 on the gap and fix. Why: "It turned paying the vegetable vendor from hunting for change into two taps." Gap: failed payments give no refund time. Fix: a status page. Metric: support contacts per failed payment.

**What each source adds.**
- **BTC-HB** says one Paytm interviewer asked for a favourite product, then a second, then a third, and quizzed the third: two features liked, two disliked, one improvement. Keep a gaps list for more than one product. A gaming interviewer asked for a favourite and then to redesign it for day-1 retention.[^296][^213]
- **D&C** marks a mainstream pick as accurate but forgettable.[^297]
- **Aced** names three Ps: Passion, Perspective, Personality. Take 60 seconds to think, tie features to pain points and end with what you would add.[^298]
- **Ravi Mehta** asks "a product you love" first, on purpose, and reads the answer as a window into what you value.[^243]
- **Claire Vo** says to prepare it with teardown questions: what is good, what is bad, what would I measure, what are the error states. That makes the improve question easy.[^235]
- **Ken Norton** lists choosing the interviewer's own product and refusing to critique as weak signals.[^236]
- **RocketBlocks** structure: introduce, deep-dive on features, compare to alternatives, improvements with goal and measure and risk, recap.[^293]

**Where sources disagree.** Length. BTC-HB says one to two minutes. RocketBlocks gives no time. Keep the opener to two minutes and expect follow-ups.

**In the interview.** The interviewer is checking enthusiasm, depth and honesty. Aim for one named user problem, two or three features and one gap with a fix (1 to 2 minutes). Expect "And your least favourite thing about it?" Have it ready.

**Traps.**
- "It is easy to use" with nothing behind it. **Fix:** name the user problem.
- All praise. **Fix:** give a gap and a fix.
- Never having thought about rivals. **Fix:** name one and a trade-off.
- Picking what everyone picks. **Fix:** choose something you can talk about for ten minutes.

::: say
"My favourite is a UPI app. It solves the no-change problem at the vegetable stall, and three things make it work. My one gap is failed payments with no refund time."
:::

**Go deeper.**
- ISB BTC Handbook 2024, p.19-20: the handbook version of the answer, handbook pages
- XLRI Prometheus PM Casebook 2025, p.208: the four follow-up question types, casebook page
- XLRI Prometheus PM Casebook 2025, p.220: the five-block flow with the USP line, casebook page
- ISB BTC Handbook 2024, p.104: the three-product follow-up chain, handbook page
- Decode and Conquer, Lewis C. Lin, p.18-20: two sample answers with comments, book pages
- [rocketblocks.me](https://rocketblocks.me/blog/favorite-product.php): a structure with worked examples, article
- [Lenny's Podcast, Ravi Mehta, 01:17:34](https://www.youtube.com/watch?v=tncs0m5pmQg&t=4654s): why the question is asked, podcast

## Check yourself

::: recall
Q: What turns a customer interview from compliments into facts?
A: Ask about one specific past event ("tell me about the last time"), talk about their life and not your idea, and keep asking what happened next.[^19]
Q: What is the switch condition in the forces of progress?
A: Push plus pull must beat anxiety plus habit. Cut anxiety and habit instead of piling on features.[^99]
Q: Name Cagan's four product risks and who owns each.
A: Value and viability sit with the product manager, usability with the designer, feasibility with the lead engineer.[^102]
Q: What is the test for a true opportunity in an opportunity solution tree?
A: Can it be addressed in more than one way? If only one, it is a solution in disguise.[^111]
Q: Which MVP type fakes the back end behind a real front, and how does it differ from a concierge test?
A: Wizard of Oz. In a concierge test the user knows a human is doing the work.[^183]
Q: What are Lin's four stumbling points, and what do the CIRCLES letters stand for?
A: Starting, rambling, ending, and a solution with no context. Comprehend, Identify, Report needs, Cut, List, Evaluate, Summarise.[^245]
Q: Does CIRCLES have a metrics step?
A: Not in D&C. IIMA's Summarise step includes KPIs and the metrics that may fall, and IIMB-S adds a final KPI step. Add a short metrics line before the summary.[^258]
Q: The interviewer gives you the user. Which CIRCLES steps can you shorten?
A: Confirm the user in one line and go to needs. If the need is given too, start at List.[^249]
Q: How do you run a heuristic evaluation and rate what you find?
A: Three to five evaluators work alone, two passes, then rate each problem 0 to 4 and average about three ratings.[^222]
Q: What shape does a favourite product answer take?
A: One to two minutes: one user problem, two or three features against rivals, then a gap with one prioritised fix.[^283]
:::

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB One Stop ConceptBook
- IIMB Sigma PM Casebook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC session notes: winning product case competitions 2026
- ISB BTC Handbook 2024
- ISB Software Product Management course
Cited: 71 web sources, 70 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 12 items in this module
As of: 11 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::


[^1]: [nngroup.com](https://nngroup.com/articles/which-ux-research-methods)
[^2]: ISB Software Product Management course, session 2
[^3]: IIMA ProdMan PrepBook 2025-26, p.59
[^4]: IIMA ProdMan PrepBook 2025-26, p.62
[^5]: [aakashg.com](https://aakashg.com/product-discovery-techniques)
[^6]: [Lenny's Podcast, Bob Moesta, 00:29:07](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=1747s)
[^7]: [Lenny's Podcast, Shaun Clowes, 00:13:55](https://www.youtube.com/watch?v=yVS1gTAQYSU&t=835s)
[^8]: [Lenny's Podcast, Melissa Tan, 01:00:24](https://www.youtube.com/watch?v=DoEfXj1b_ko&t=3624s)
[^9]: [Lenny's Podcast, Judd Antin, 00:08:46](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=526s)
[^10]: [svpg.com](https://svpg.com/discovery-judgement)
[^11]: IIMA ProdMan PrepBook 2025-26, p.8
[^12]: XLRI Prometheus PM Casebook 2025, p.207
[^13]: ISB BTC session notes: winning product case competitions 2026, p.6
[^14]: IIMB One Stop ConceptBook, p.79
[^15]: [svpg.com](https://svpg.com/product-discovery-anti-patterns)
[^16]: [mtlynch.io](https://mtlynch.io/book-reports/the-mom-test)
[^17]: [producttalk.org](https://producttalk.org/best-customer-interview-questions)
[^18]: [nngroup.com](https://nngroup.com/articles/user-interviews)
[^19]: [Lenny's Podcast, Teresa Torres, 00:14:17](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=857s)
[^20]: [Lenny's Podcast, Bob Moesta, 00:37:55](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=2275s)
[^21]: [Lenny's Podcast, Teresa Torres, 00:36:06](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=2166s)
[^22]: [Lenny's Podcast, Bob Moesta, 00:30:18](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=1818s)
[^23]: [Lenny's Podcast, Bob Moesta, 00:17:25](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=1045s)
[^24]: [svpg.com](https://svpg.com/product-vs-feature-teams)
[^25]: [Lenny's Podcast, Teresa Torres, 00:24:33](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=1473s)
[^26]: IIMA ProdMan PrepBook 2025-26, p.13
[^27]: [nngroup.com](https://nngroup.com/articles/persona)
[^28]: [lennysnewsletter.com](https://lennysnewsletter.com/p/the-definitive-guide-to-mastering)
[^29]: ISB BTC Handbook 2024, p.18
[^30]: IIMB One Stop ConceptBook, p.16-17
[^31]: IIMB One Stop ConceptBook, p.21
[^32]: IIMA ProdMan PrepBook 2025-26, p.303
[^33]: Decode and Conquer, Lewis C. Lin, p.24
[^34]: IIMB One Stop ConceptBook, p.17
[^35]: IIMA ProdMan PrepBook 2025-26, p.190
[^36]: IIMB Sigma PM Casebook 2025-26, p.9
[^37]: IIMA ProdMan PrepBook 2025-26, p.61
[^38]: XLRI Prometheus PM Casebook 2025, p.215
[^39]: XLRI Prometheus PM Casebook 2025, p.90
[^40]: Decode and Conquer, Lewis C. Lin, p.67-68
[^41]: [nngroup.com](https://nngroup.com/articles/why-personas-fail)
[^42]: [Lenny's Podcast, Gia Laudi, 00:57:04](https://www.youtube.com/watch?v=0FgZ1VVxEBo&t=3424s)
[^43]: [intercom.com](https://intercom.com/blog/accidentally-invented-job-stories)
[^44]: [threadreaderapp.com](https://threadreaderapp.com/thread/1399061782560350208)
[^45]: [nngroup.com](https://nngroup.com/articles/personas-jobs-be-done)
[^46]: ISB BTC Handbook 2024, p.95
[^47]: FMS ProdSoc Product Casebook 2025-26, p.24
[^48]: [xplane.com](https://xplane.com/the-empathy-map-a-human-centered-tool-for-understanding-how-your-audience-thinks)
[^49]: [nngroup.com](https://nngroup.com/articles/empathy-mapping)
[^50]: XLRI Prometheus PM Casebook 2025, p.36
[^51]: XLRI Prometheus PM Casebook 2025, p.40
[^52]: [Lenny's Podcast, Teresa Torres, 00:14:43](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=883s)
[^53]: IIMB One Stop ConceptBook, p.70
[^54]: IIMA ProdMan PrepBook 2025-26, p.189
[^55]: [nngroup.com](https://nngroup.com/articles/journey-mapping-101)
[^56]: [Lenny's Podcast, Bob Moesta, 00:16:59](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=1019s)
[^57]: IIMA ProdMan PrepBook 2025-26, p.191
[^58]: XLRI Prometheus PM Casebook 2025, p.50
[^59]: XLRI Prometheus PM Casebook 2025, p.216
[^60]: [Lenny's Podcast, Bill Carr, 01:01:02](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=3662s)
[^61]: IIMA ProdMan PrepBook 2025-26, p.171
[^62]: IIMA ProdMan PrepBook 2025-26, p.161
[^63]: ISB BTC Handbook 2024, p.124
[^64]: IIMB Sigma PM Casebook 2025-26, p.8
[^65]: IIMB Sigma PM Casebook 2025-26, p.118
[^66]: IIMB One Stop ConceptBook, p.38-39
[^67]: FMS ProdSoc Product Casebook 2025-26, p.26
[^68]: [jpattonassociates.com](https://jpattonassociates.com/user-story-mapping)
[^69]: [jpattonassociates.com](https://jpattonassociates.com/wp-content/uploads/2015/03/story_mapping.pdf)
[^70]: IIMA ProdMan PrepBook 2025-26, p.15
[^71]: IIMA ProdMan PrepBook 2025-26, p.255
[^72]: XLRI Prometheus PM Casebook 2025, p.38
[^73]: IIMB One Stop ConceptBook, p.68
[^74]: [Lenny's Podcast, John Cutler, 01:34:58](https://www.youtube.com/watch?v=Y4PdUItyXUk&t=5698s)
[^75]: FMS ProdSoc Product Casebook 2025-26, p.50
[^76]: [strategyzer.com](https://strategyzer.com/library/the-value-proposition-canvas)
[^77]: [aced.io](https://aced.io/blog/product-sense-interview)
[^78]: [strategyzer.com](https://strategyzer.com/library/are-gains-the-opposite-of-pains)
[^79]: ISB BTC Handbook 2024, p.90-91
[^80]: IIMB One Stop ConceptBook, p.22
[^81]: XLRI Prometheus PM Casebook 2025, p.48
[^82]: XLRI Prometheus PM Casebook 2025, p.43
[^83]: Decode and Conquer, Lewis C. Lin, p.83
[^84]: [Lenny's Podcast, Bob Moesta, 00:12:34](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=754s)
[^85]: FMS ProdSoc Product Casebook 2025-26, p.50-51
[^86]: [strategyzer.com](https://strategyzer.com/library/value-proposition-design-book-summary)
[^87]: FMS ProdSoc Product Casebook 2025-26, p.51
[^88]: XLRI Prometheus PM Casebook 2025, p.213
[^89]: [echai.ventures](https://echai.ventures/startingup/jobs-to-be-done/what-does-jobs-to-be-done-actually-mean)
[^90]: [aakashg.com](https://aakashg.com/jobs-to-be-done)
[^91]: IIMB One Stop ConceptBook, p.46
[^92]: IIMC PM Casebook 2023-24, p.14
[^93]: FMS ProdSoc Product Casebook 2025-26, p.16
[^94]: [Lenny's Podcast, Brian Tolkin, 00:34:40](https://www.youtube.com/watch?v=sRukk520Fds&t=2080s)
[^95]: [Lenny's Podcast, Brian Tolkin, 00:37:43](https://www.youtube.com/watch?v=sRukk520Fds&t=2263s)
[^96]: [Lenny's Podcast, Sriram and Aarthi, 01:10:39](https://www.youtube.com/watch?v=HsD5ycT_umw&t=4239s)
[^97]: [Lenny's Podcast, Sriram and Aarthi, 01:13:07](https://www.youtube.com/watch?v=HsD5ycT_umw&t=4387s)
[^98]: [Lenny's Podcast, Kayvon Beykpour, 00:52:34](https://www.youtube.com/watch?v=MKDnDueTvKk&t=3154s)
[^99]: [jobstobedone.org](https://jobstobedone.org/the-four-forces)
[^100]: [Lenny's Podcast, Bob Moesta, 00:13:24](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=804s)
[^101]: [Lenny's Podcast, Paul Adams, 01:10:30](https://www.youtube.com/watch?v=R-Geamq9xc0&t=4230s)
[^102]: [svpg.com](https://svpg.com/four-big-risks)
[^103]: IIMA ProdMan PrepBook 2025-26, p.9
[^104]: [producttalk.org](https://producttalk.org/five-types-of-assumptions)
[^105]: [producttalk.org](https://producttalk.org/glossary-discovery-assumption-testing)
[^106]: IIMA ProdMan PrepBook 2025-26, p.48
[^107]: [Lenny's Podcast, Teresa Torres, 00:44:37](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=2677s)
[^108]: [Lenny's Podcast, Teresa Torres, 00:45:13](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=2713s)
[^109]: [Lenny's Podcast, Eric Ries, 00:43:38](https://www.youtube.com/watch?v=xzebbzIntFc&t=2618s)
[^110]: [Lenny's Podcast, Itamar Gilad, 00:51:14](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3074s)
[^111]: [producttalk.org](https://producttalk.org/opportunity-solution-trees)
[^112]: [Lenny's Podcast, Teresa Torres, 00:06:06](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=366s)
[^113]: [Lenny's Podcast, Teresa Torres, 00:16:27](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=987s)
[^114]: [producttalk.org](https://producttalk.org/continuous-discovery)
[^115]: IIMA ProdMan PrepBook 2025-26, p.25
[^116]: IIMA ProdMan PrepBook 2025-26, p.40
[^117]: FMS ProdSoc Product Casebook 2025-26, p.54
[^118]: FMS ProdSoc Product Casebook 2025-26, p.54-55
[^119]: FMS ProdSoc Product Casebook 2025-26, p.55
[^120]: [aboutamazon.com](https://aboutamazon.com/news/workplace/an-insider-look-at-amazons-culture-and-processes)
[^121]: [Lenny's Podcast, Ian McAllister, 00:41:52](https://www.youtube.com/watch?v=7gaPPrAd7nc&t=2512s)
[^122]: [workingbackwards.com](https://workingbackwards.com/concepts/working-backwards-pr-faq-process)
[^123]: [Lenny's Podcast, Ian McAllister, 00:47:11](https://www.youtube.com/watch?v=7gaPPrAd7nc&t=2831s)
[^124]: [Lenny's Podcast, Ian McAllister, 00:57:23](https://www.youtube.com/watch?v=7gaPPrAd7nc&t=3443s)
[^125]: [Lenny's Podcast, Ian McAllister, 00:55:22](https://www.youtube.com/watch?v=7gaPPrAd7nc&t=3322s)
[^126]: [Lenny's Podcast, Bill Carr, 00:45:09](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=2709s)
[^127]: [Lenny's Podcast, Bill Carr, 00:48:38](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=2918s)
[^128]: [Lenny's Podcast, Jason Shah, 00:24:07](https://www.youtube.com/watch?v=nMsA5VeLoOM&t=1447s)
[^129]: IIMA ProdMan PrepBook 2025-26, p.200
[^130]: IIMA ProdMan PrepBook 2025-26, p.18
[^131]: [Lenny's Podcast, Ian McAllister, 00:50:17](https://www.youtube.com/watch?v=7gaPPrAd7nc&t=3017s)
[^132]: [Lenny's Podcast, Bill Carr, 00:46:11](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=2771s)
[^133]: [productmasterynow.com](https://productmasterynow.com/?p=22239)
[^134]: [leanspark.ai](https://leanspark.ai/learn/why-lean-canvas-versus-business-model-canvas)
[^135]: [leanspark.ai](https://leanspark.ai/leancanvas)
[^136]: [aakashg.com](https://aakashg.com/what-is-lean-canvas)
[^137]: IIMA ProdMan PrepBook 2025-26, p.130
[^138]: IIMA ProdMan PrepBook 2025-26, p.170
[^139]: XLRI Prometheus PM Casebook 2025, p.219
[^140]: FMS ProdSoc Product Casebook 2025-26, p.48
[^141]: FMS ProdSoc Product Casebook 2025-26, p.49
[^142]: IIMA ProdMan PrepBook 2025-26, p.160
[^143]: IIMA ProdMan PrepBook 2025-26, p.181
[^144]: FMS ProdSoc Product Casebook 2025-26, p.44
[^145]: ISB BTC Handbook 2024, p.18-19
[^146]: Decode and Conquer, Lewis C. Lin, p.154-155
[^147]: FMS ProdSoc Product Casebook 2025-26, p.16-17
[^148]: FMS ProdSoc Product Casebook 2025-26, p.17
[^149]: IIMB One Stop ConceptBook, p.80
[^150]: [designcouncil.org.uk](https://designcouncil.org.uk/our-resources/the-double-diamond/history-of-the-double-diamond)
[^151]: [designcouncil.org.uk](https://designcouncil.org.uk/our-resources/framework-for-innovation)
[^152]: [Lenny's Podcast, Paige Costello, 00:13:00](https://www.youtube.com/watch?v=N7S6nSmOsUI&t=780s)
[^153]: [blog.logrocket.com](https://blog.logrocket.com/product-management/circles-method-pm-guide-talking-about-design)
[^154]: IIMA ProdMan PrepBook 2025-26, p.57-58
[^155]: IIMB One Stop ConceptBook, p.71-72
[^156]: IIMB One Stop ConceptBook, p.72
[^157]: IIMA ProdMan PrepBook 2025-26, p.59-61
[^158]: [dschool.stanford.edu](https://dschool.stanford.edu/resources/design-thinking-bootleg)
[^159]: [nngroup.com](https://nngroup.com/articles/design-thinking)
[^160]: [designthinking.ideo.com](https://designthinking.ideo.com/faq/isnt-design-thinking-a-set-step-by-step-process)
[^161]: [core77.com](https://core77.com/posts/16790/design-thinking-a-useful-myth-16790)
[^162]: [Lenny's Podcast, Eric Ries, 00:17:26](https://www.youtube.com/watch?v=xzebbzIntFc&t=1046s)
[^163]: FMS ProdSoc Product Casebook 2025-26, p.22
[^164]: IIMA ProdMan PrepBook 2025-26, p.60
[^165]: XLRI Prometheus PM Casebook 2025, p.211
[^166]: Decode and Conquer, Lewis C. Lin, p.29
[^167]: XLRI Prometheus PM Casebook 2025, p.34
[^168]: Decode and Conquer, Lewis C. Lin, p.27-28
[^169]: Decode and Conquer, Lewis C. Lin, p.29-30
[^170]: XLRI Prometheus PM Casebook 2025, p.37
[^171]: [gv.com](https://gv.com/sprint)
[^172]: [oreilly.com](https://oreilly.com/library/view/design-sprint/9781491923160/ch02.html)
[^173]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Design_sprint)
[^174]: [Lenny's Podcast, Jake Knapp + John Zeratsky, 01:27:10](https://www.youtube.com/watch?v=cuce7zvOFHY&t=5230s)
[^175]: [Lenny's Podcast, Jake Knapp + John Zeratsky, 01:27:59](https://www.youtube.com/watch?v=cuce7zvOFHY&t=5279s)
[^176]: [Lenny's Podcast, Jake Knapp + John Zeratsky, 01:29:07](https://www.youtube.com/watch?v=cuce7zvOFHY&t=5347s)
[^177]: IIMA ProdMan PrepBook 2025-26, p.10
[^178]: IIMC PM Casebook 2023-24, p.7
[^179]: [lennysnewsletter.com](https://lennysnewsletter.com/p/introducing-the-foundation-sprint)
[^180]: [startuplessonslearned.com](https://startuplessonslearned.com/2009/08/minimum-viable-product-guide.html)
[^181]: [Lenny's Podcast, Eric Ries, 00:28:22](https://www.youtube.com/watch?v=xzebbzIntFc&t=1702s)
[^182]: FMS ProdSoc Product Casebook 2025-26, p.45
[^183]: ISB Software Product Management course, session 4
[^184]: [Lenny's Podcast, Eric Ries, 00:43:02](https://www.youtube.com/watch?v=xzebbzIntFc&t=2582s)
[^185]: IIMA ProdMan PrepBook 2025-26, p.254
[^186]: [openclassrooms.com](https://openclassrooms.com/en/courses/4544561-learn-about-lean-startup/4703206-discover-the-4-types-of-minimum-viable-product)
[^187]: IIMA ProdMan PrepBook 2025-26, p.19
[^188]: [Lenny's Podcast, Itamar Gilad, 00:52:18](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3138s)
[^189]: IIMA ProdMan PrepBook 2025-26, p.256
[^190]: IIMA ProdMan PrepBook 2025-26, p.236
[^191]: [svpg.com](https://svpg.com/minimum-viable-product)
[^192]: [Lenny's Podcast, Marily Nika, 00:14:42](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=882s)
[^193]: [news.aakashg.com](https://news.aakashg.com/p/mvp-the-most-misused-term-in-tech)
[^194]: XLRI Prometheus PM Casebook 2025, p.222
[^195]: [Lenny's Podcast, Jiaona Zhang, 00:17:10](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1030s)
[^196]: [Lenny's Podcast, Jiaona Zhang, 00:17:40](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1060s)
[^197]: [Lenny's Podcast, Jiaona Zhang, 00:19:56](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1196s)
[^198]: [Lenny's Podcast, Jiaona Zhang, 00:20:45](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1245s)
[^199]: [Lenny's Podcast, Jiaona Zhang, 00:21:08](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1268s)
[^200]: [Lenny's Podcast, Eric Ries, 00:32:06](https://www.youtube.com/watch?v=xzebbzIntFc&t=1926s)
[^201]: [Lenny's Podcast, Jiaona Zhang, 00:18:05](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1085s)
[^202]: IIMB One Stop ConceptBook, p.73
[^203]: IIMB One Stop ConceptBook, p.74
[^204]: [nirandfar.com](https://nirandfar.com/how-to-manufacture-desire)
[^205]: IIMA ProdMan PrepBook 2025-26, p.22-23
[^206]: ISB Software Product Management course, session 5
[^207]: [techcrunch.com](https://techcrunch.com/?p=639197)
[^208]: [techcrunch.com](https://techcrunch.com/?p=581552)
[^209]: [Lenny's Podcast, Nir Eyal, 01:10:08](https://www.youtube.com/watch?v=WSscIIY609c&t=4208s)
[^210]: [Lenny's Podcast, Nir Eyal, 00:11:08](https://www.youtube.com/watch?v=WSscIIY609c&t=668s)
[^211]: FMS ProdSoc Product Casebook 2025-26, p.25
[^212]: ISB BTC Handbook 2024, p.8
[^213]: ISB BTC Handbook 2024, p.136
[^214]: IIMB Sigma PM Casebook 2025-26, p.87
[^215]: XLRI Prometheus PM Casebook 2025, p.220
[^216]: [Lenny's Podcast, Nir Eyal, 01:12:40](https://www.youtube.com/watch?v=WSscIIY609c&t=4360s)
[^217]: [behaviormodel.org](https://behaviormodel.org)
[^218]: [nngroup.com](https://nngroup.com/articles/ten-usability-heuristics)
[^219]: [threadreaderapp.com](https://threadreaderapp.com/thread/1349762784142114817)
[^220]: IIMC PM Casebook 2023-24, p.54
[^221]: [nngroup.com](https://nngroup.com/articles/how-to-conduct-a-heuristic-evaluation)
[^222]: [nngroup.com](https://nngroup.com/articles/how-to-rate-the-severity-of-usability-problems)
[^223]: [Lenny's Podcast, Judd Antin, 00:35:58](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=2158s)
[^224]: Decode and Conquer, Lewis C. Lin, p.13
[^225]: Decode and Conquer, Lewis C. Lin, p.17-18
[^226]: Decode and Conquer, Lewis C. Lin, p.15-20
[^227]: Decode and Conquer, Lewis C. Lin, p.46-51
[^228]: Decode and Conquer, Lewis C. Lin, p.18
[^229]: Decode and Conquer, Lewis C. Lin, ch.1
[^230]: IIMB One Stop ConceptBook, p.46-50
[^231]: IIMB One Stop ConceptBook, p.49
[^232]: IIMB One Stop ConceptBook, p.20
[^233]: IIMB One Stop ConceptBook, p.50
[^234]: IIMC PM Casebook 2023-24, p.55
[^235]: [Lenny's Podcast, Claire Vo, 01:12:45](https://www.youtube.com/watch?v=aXGo1o_baBo&t=4365s)
[^236]: [bringthedonuts.com](https://bringthedonuts.com/essays/productmanager.html)
[^237]: [mikareyes.com](https://mikareyes.com/blog/product-interview-tips)
[^238]: IIMC PM Casebook 2023-24, p.18
[^239]: [aced.io](https://aced.io/blog/product-sense)
[^240]: [shreyasdoshi.substack.com](https://shreyasdoshi.substack.com/p/why-product-sense-is-the-only-product)
[^241]: ISB BTC Handbook 2024, p.6
[^242]: [Lenny's Podcast, Judd Antin, 01:06:54](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=4014s)
[^243]: [Lenny's Podcast, Ravi Mehta, 01:17:34](https://www.youtube.com/watch?v=tncs0m5pmQg&t=4654s)
[^244]: [Lenny's Podcast, Ravi Mehta, 01:18:11](https://www.youtube.com/watch?v=tncs0m5pmQg&t=4691s)
[^245]: Decode and Conquer, Lewis C. Lin, p.21
[^246]: FMS ProdSoc Product Casebook 2025-26, p.56
[^247]: ISB BTC Handbook 2024, p.92
[^248]: ISB BTC Handbook 2024, p.26
[^249]: FMS ProdSoc Product Casebook 2025-26, p.57
[^250]: Decode and Conquer, Lewis C. Lin, p.22-23
[^251]: Decode and Conquer, Lewis C. Lin, p.22
[^252]: Decode and Conquer, Lewis C. Lin, p.59
[^253]: Decode and Conquer, Lewis C. Lin, p.23
[^254]: Decode and Conquer, Lewis C. Lin, p.23-24
[^255]: IIMB Sigma PM Casebook 2025-26, p.8-9
[^256]: Decode and Conquer, Lewis C. Lin, p.24-25
[^257]: Decode and Conquer, Lewis C. Lin, p.27-29
[^258]: IIMA ProdMan PrepBook 2025-26, p.192
[^259]: Decode and Conquer, Lewis C. Lin, p.30
[^260]: Decode and Conquer, Lewis C. Lin, p.57
[^261]: Decode and Conquer, Lewis C. Lin, p.30-31
[^262]: Decode and Conquer, Lewis C. Lin, p.25-27
[^263]: Decode and Conquer, Lewis C. Lin, p.27
[^264]: Decode and Conquer, Lewis C. Lin, p.54
[^265]: [getstream.com](https://getstream.com/blog/circles-method)
[^266]: Decode and Conquer, Lewis C. Lin, p.32
[^267]: IIMC PM Casebook 2023-24, p.8
[^268]: IIMB One Stop ConceptBook, p.18
[^269]: ISB BTC Handbook 2024, p.17-19
[^270]: IIMA ProdMan PrepBook 2025-26, p.21
[^271]: IIMA ProdMan PrepBook 2025-26, p.195
[^272]: Decode and Conquer, Lewis C. Lin, p.78
[^273]: ISB BTC Handbook 2024, p.17
[^274]: ISB BTC Handbook 2024, p.63
[^275]: ISB BTC Handbook 2024, p.45-46
[^276]: ISB BTC Handbook 2024, p.112
[^277]: ISB BTC session notes: winning product case competitions 2026, p.4
[^278]: [igotanoffer.com](https://igotanoffer.com/en/advice/product-sense-interviews)
[^279]: FMS ProdSoc Product Casebook 2025-26, p.14
[^280]: XLRI Prometheus PM Casebook 2025, p.47
[^281]: Decode and Conquer, Lewis C. Lin, p.43
[^282]: IIMA ProdMan PrepBook 2025-26, p.301
[^283]: ISB BTC Handbook 2024, p.20
[^284]: XLRI Prometheus PM Casebook 2025, p.49
[^285]: IIMA ProdMan PrepBook 2025-26, p.304
[^286]: IIMB One Stop ConceptBook, p.16-19
[^287]: IIMB One Stop ConceptBook, p.28
[^288]: Decode and Conquer, Lewis C. Lin, p.73-76
[^289]: ISB BTC Handbook 2024, p.75
[^290]: [Lenny's Podcast, Vijay, 00:08:52](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=532s)
[^291]: [Lenny's Podcast, Vijay, 00:25:55](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1555s)
[^292]: ISB BTC Handbook 2024, p.19-20
[^293]: [rocketblocks.me](https://rocketblocks.me/blog/favorite-product.php)
[^294]: XLRI Prometheus PM Casebook 2025, p.208
[^295]: Decode and Conquer, Lewis C. Lin, p.18-19
[^296]: ISB BTC Handbook 2024, p.104
[^297]: Decode and Conquer, Lewis C. Lin, p.19
[^298]: [aced.io](https://aced.io/courses/pm-intro/types-of-questions)
