---
id: b2-product-design
title: Designing a new product
section: learn
order: 4
minutes: 25
level: core
status: researched-unchecked
as_of: 2026-10-18
edited: 2026-12-17
answer_status: draft
summary: Take any "Design X for Y" prompt, pick one user with a reason, find their real problem, offer options that differ in kind, and close in 20 seconds, while bending the approach when the interviewer pulls you off it.
prereqs: [b1-product-sense]
group: question-types
question_type: design
related: [b3-product-improvement, b4-prioritisation, r1-discovery-and-design-frameworks]
tags: [circles, personas, segmentation, new-product, accessibility, hardware, design-x-for-y]
---

# Designing a new product

After this page you can take any "Design X for Y" prompt, choose one user with a reason, find a problem that comes from that person's day, offer options that differ in kind, and close in 20 seconds. Reading takes about 25 minutes; the practice prompts at the end fill a week.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "Design a fridge for the blind." No features yet. Say three things: what you would ask first, which one group of users you would design for, and the one problem you would solve for them. Write the three lines down.

The worked answer below comes back to this exact prompt. It is from a real Microsoft interview for a product manager (PM) role, in which the candidate's first set of problems turned out to be wrong, so keep your lines to compare.[^1]
:::

## What the interviewer is testing

A design question hands you a vague product and a group of people you probably do not belong to, then watches what you do with the gap. Under pressure, features pull hard. Lewis Lin, who created CIRCLES, names four ways that goes wrong: candidates freeze at the start, ramble while improvising, cannot find an ending, or give a solution without saying for whom or why.[^2] All four come from skipping the dull middle: the goal, one user, one problem.

Interviewers keep choosing people far from a typical candidate: blind or deaf users, the elderly, children.[^3] A framework gives you structure. The judgment about those people has to be yours.

What gets scored:[^4][^2]
- **Judgment under ambiguity.** You pick one user and can say why that user and not the others.
- **Empathy that survives follow-ups.** Your problems come from the person's day, not from a stereotype.
- **Range, then a decision.** Your options differ in kind, and you choose with reasons.
- **Realism.** You raise cost, safety and adoption risks before anyone asks.
- **Coachability.** When pushed, you rethink instead of defending.

## The approach

Seven moves, known by the letters CIRCLES. Do them in plain words and never announce the letters: interviewers hear a recited framework as scripted, and they will pull you out of it.[^5][^4]

```diagram
type: flow
title: Seven moves for any design prompt
steps:
  - Pin down the goal (C) | What the thing is, the constraints, what success means
  - Pick one user (I) | Slice the users, choose one group, say why
  - Find the needs (R) | That person's day, as short stories
  - Rank the needs (C) | By severity and frequency
  - List options (L) | Three that differ in kind
  - Choose (E) | Value, effort, risk, then a first version
  - Close (S) | The recommendation in 20 seconds
```

### 1. Pin down the goal

Questions worth asking: what the thing is, who it is for, why they need it, how it works.[^2] For a "design X for Y" prompt three more matter: is this a new product from a named company, is it physical or software, and does success mean adoption, revenue or social impact. Ask only the two whose answers would change your plan. The goal decides what you give up later. For a kids' fridge from Samsung with no rival on the market, one candidate justified "adoption first" in a sentence.[^6] If the interviewer says "your call", choose, say it, and invite correction.

::: say
"Quick scope check: is this a new product from us, and are we optimising for adoption or revenue? If you have no preference I'll assume adoption, since it's new."
:::

### 2. Pick one user

Cross two axes and you have four groups in ten seconds. Useful axes: age or role, city size, how often they meet the problem, how able they are (impairment, comfort with technology), who pays versus who uses (parents buy the kids' fridge, children open it), and the job they are trying to get done.[^7][^6]

Choose one group with three tests: how sharp the unmet need is, how often it recurs, and whether the company can reach and serve these people. A car-for-the-deaf candidate dropped young bachelors (little money) and the elderly (family drives them) and kept middle-aged professionals.[^8] An Ola-for-schoolkids candidate chose middle-income families, since richer ones already have cars and school buses.[^9]

A persona is a cluster of people with the same goal, not a demographic, and one persona with one goal keeps the later ranking clean.[^10] Name it by the trait your solution depends on ("Meera, fully blind, lives alone") so the story and the solution stay tied.[^11]

```diagram
type: matrix
title: Picking one group for the fridge prompt (illustrative scores)
x: How many people have it
y: How sharp the need is
quadrants: [Small but sharp, Big and sharp, Ignore for now, Big but mild]
items:
  - Fully blind, living alone | 0.35 | 0.9
  - Fully blind, with support | 0.5 | 0.45
  - Partially blind, living alone | 0.75 | 0.55
  - Partially blind, with support | 0.85 | 0.2
```

Fully blind people who live alone are the smaller group, but their need is the sharpest and they have the fewest workarounds, so take them. One airport-ATM answer served all five of its personas on the grounds that their needs did not clash, and the write-up records no pushback.[^12] Read that as a warning. Serve everyone and the answer turns into a feature list with no point of view.

::: say
"I'll cut this by how much vision someone has and whether they have help at home. That gives four groups. I'm choosing the fully blind person who lives alone, because she has the fewest workarounds."
:::

### 3. Find the needs in that person's day

Walk through one ordinary day, or one journey, with whatever they use today. Before, during and after use is one way to walk it.[^13] Another is the five Es: entice, enter, engage, exit and extend; drop any stage that does not fit.[^14] At each stage ask what the person gains and what hurts, and keep what already works, because a new product must not break it.[^15]

Two habits separate real needs from imagined ones. First, describe the struggling moment rather than a trait of the person: Bob Moesta's point is that demand starts with a struggling moment.[^16] Second, keep solutions out of the need. Teresa Torres finds that most people write their opportunities as solutions, and her test is "What are you solving for who?"[^17]

Write each need as a short story: as a ___, I want ___, so that ___. If you cannot finish the "so that" with something concrete, you wrote a feature dressed as a need.[^2][^11] When a pain sounds shallow, ask why, up to five times.[^18] Stop at about three sharp problems.[^19] Exponent's course adds a useful split: a pain point is what someone feels, a problem statement is why it happens. Fix one problem statement and tie every later idea to it.[^20]

Weak: "wants it to be easy to use." Strong: "wants to know the milk has turned before she pours it, so that she does not get ill or throw away good milk."

### 4. Rank the needs

Score each need on severity (how bad it is when it happens) and frequency (how often it happens), keep one or two, and say what you leave. One business-school casebook answer scored a blind ATM user's needs 1 to 5 on both and kept the top three.[^21] Ranking needs is a different job from ranking solutions, which comes two steps later.

| What you rank | Rank by | Because |
|---|---|---|
| Needs | Severity times frequency | You are choosing which problem deserves your one idea |
| Solutions | Value against effort: high, medium or low | You are choosing what to build first |

### 5. List options that differ in kind

A frequent weakness is three versions of one app. Even Decode and Conquer's sample answer offers a toolbar, a website and a reporting service, which carry the same information in three wrappers.[^22] The fix is to ask who does the work, and force one idea from at least three rungs:

| Rung | Who does the work | Fridge for a blind person living alone |
|---|---|---|
| Assist | The user, with a better tool | Tactile containers, fixed shelf zones |
| Automate | The product | Shelves that weigh food and sense spoilage, then speak an alert |
| Delegate | A person or a service | A neighbourhood shop that stocks and labels to a fixed layout |
| Redesign upstream | Nobody: the need goes away | Packaging a phone can read aloud, so any fridge works |

Exponent's course names the same idea as lenses: software (detect, automate, organise, recommend), physical, service, network and environment.[^20] Check that your ideas really differ: different cost, different dependencies, different ways to fail. Give the obvious one first, then the bolder ones.[^23] If you have a spare minute, describe the moonshot: what you would build if a key constraint vanished, and which constraint.[^20]

### 6. Choose, and say what could go wrong

Score the options on value against effort, give each one honest pro and one honest con, and choose a first version that tests your riskiest assumption. Use high, medium and low unless you can defend a number: one business-school casebook answer scored 16 against 9 on inputs the candidate had to invent, which invites a challenge to every cell.[^24] Some features are table stakes: Braille on a bank machine is the price of entry.[^25][^26] Then run a pre-mortem: imagine the product shipped and failed, and say why it failed. Shreyas Doshi learned it from Gary Klein's Harvard Business Review article and explains how he runs one.[^27]

The first version can take several shapes, and each proves something different: a concierge done by hand proves the service is wanted, a faked back end proves demand and operations, one feature alone proves the core action is worth something. Pick the shape that tests your riskiest assumption; the [first-version types card](#r1-discovery-and-design-frameworks~mvp-types) has all of them.[^28]

::: say
"Tactile labels are cheap and certain, but they only fix finding things. Spoilage shelves fix the safety risk, but they add sensors that can fail. I'd start with the shelves and add the stocking service later."
:::

### 7. Close in 20 seconds

Three beats: what you recommend, why it helps the user and the company, and why it beats the alternatives.[^2][^29] Add the one metric you would watch, and one that might get worse because of your idea, so the trade is out in the open.[^14][^23]

::: say
"I'd build shelves that weigh and sense spoilage, for blind people who live alone. It gives them independence on the one thing they can't check by touch, and gives us a clear first product. I chose it over tactile labels because labels solve finding, and spoilage is the risk. I'd watch the share of alerts that turn out correct, and guard against false alarms."
:::

**When not to use the seven moves.** If the interviewer hands you the user and the problem, skip to options.[^30] If the question is about an existing product, use [Improving a product](#b3-product-improvement) instead. With ten minutes, say the goal, the user and the problem in one breath and spend the time on options.

## Worked answer

Prompt: "How would you design a fridge for the blind?" This is retold from a Microsoft PM interview, reported in a candidate write-up; the candidate got the offer.[^1] The moves are the candidate's. The wording and the notes are this guide's, written with AI and not yet reviewed.

::: example title="Worked answer: Fridge for the blind"
**Scope.** "Is this a new physical fridge from us, and is success adoption or revenue? I'll assume a new fridge and adoption."

**Users.** "I'll cut by how much a person can see, and whether they have help at home. Four groups. I'll take the fully blind person who lives alone, because the case for independence is strongest there."

::: why
Two axes give four groups fast, and the pick has a reason. This is the candidate's own opening move.[^1]
:::

**First pass at problems.** "She cannot tell what is inside, finds it hard to locate things, and finds it hard to stock the fridge."

**First pass at ideas.** "Tactile markers, an AI voice guide, and shelves with weight sensors. On value against effort, weight sensors make the best first version, with the AI guide later."

**The interviewer pushes.** "Please reconsider these problems. Think about the user's side."

::: why
This is not "you are wrong, guess again". It means one of your assumptions is cracked, and you are being asked to find which one. Silence while you think is fine.
:::

**The correction.** "If she lives alone, she stocks the fridge herself. She already knows roughly what is in there and where. So two of my problems do not hold. What happens without her doing anything? Food goes off. A sighted person sees that. She cannot, and a missed one makes her ill. So the real problems are: she cannot check the contents quickly, and she cannot tell what has gone bad."

::: why
The first set came from "blind means cannot see", applied to every step. The second came from her routine. Look for needs created by change she did not cause: spoilage, expiry, leftovers. This is the teaching moment of the case.[^1] <span class="badge synthesis">Guide's synthesis</span>
:::

**New ideas, same filter.** "Recipe suggestions from what is inside, or sensors that detect spoilage. Sensors win on value against effort."

**Metrics, with honesty about hardware.** "I haven't worked on hardware, so I'll reason from first principles. Compare spoiled items caught with sensors against people checking by smell and touch. Compare alerts raised with items actually thrown away; if far fewer are thrown away than flagged, the sensor is oversensitive. I'd want a counter-metric too, and I'm still looking for a good one."

::: why
The candid answer worked: the interviewer liked the honesty and the willingness to revisit the problems.[^31] A counter-metric to offer: the share of alerts she mutes, since a sensor that cries wolf gets switched off.
:::

**Close.** "So: spoilage-sensing shelves for blind people who live alone. They solve the one risk she cannot check by touch. I'd judge them by the share of alerts that prove correct, and watch how many she mutes."

**What to add.** The reported answer leaves out two things worth saying: what each unit costs, and what happens if a sensor fails silently, since a missed spoilage is worse than a false alarm. A second idea from a different rung, such as the shop that stocks and labels to a fixed layout, would also show range. <span class="badge synthesis">Guide's synthesis</span>
:::

Now compare with your three lines from the start. Did your problems come from her day, or from the word "blind"?

## Weak vs strong

| Weak | Strong |
|---|---|
| Recites eight questions | Asks two that change the plan |
| Lists five personas and serves all | Four groups, one pick, one reason |
| "Easy to use" | A moment, a risk, a consequence |
| Ranks features by gut | Ranks needs, then solutions |
| Three versions of one app | Assist, automate, delegate |
| Defends the first idea | Names its flaw, picks a first version |
| Re-reads the whole answer | Recommendation, why, why it beats the others |

## Mistakes to avoid

::: trap
**Starting with features.** The interviewer cannot tell for whom or why, so every idea is arguable. **Fix:** say the user and the problem before the first feature.
:::

::: trap
**Building the persona from a stereotype.** "Blind" became "cannot see anything, so every step is hard", which is how the Microsoft candidate's first problems failed. Judd Antin's warning to PMs: you are nothing like the user.[^32] **Fix:** walk the real day, ask what they already do about it, and treat your list as a hypothesis.
:::

::: trap
**Serving everyone.** The airport-ATM answer prioritised all its personas and ended as a feature list.[^12] **Fix:** pick one and name what you leave out.
:::

::: trap
**Reciting the framework.** Announcing all seven letters at the start sounds scripted, and Decode and Conquer says interviewers read it as inexperience.[^5] **Fix:** do the moves in plain words: "goal first, then who, then what hurts".
:::

::: trap
**Defending when challenged.** A push is a hint that an assumption broke; arguing throws the hint away. The fridge candidate got the offer after redoing the problems.[^31] **Fix:** say which assumption broke, out loud, and redo that step.
:::

::: trap
**Ignoring cost, safety and failure.** The airport-ATM answer named cost and maintenance only when asked.[^33] **Fix:** add one line on each before you are asked.
:::

## When the question changes

**Blind, deaf and elderly users.** These prompts come up again and again: Uber for blind people, a fire-safety product for blind people at home, an alarm clock for the blind and elderly, a washing machine, an amusement park.[^34] Five habits:
1. Never treat the group as one. Ask about degree (partial or full, from birth or later) or state your assumption. The car-for-the-deaf candidate asked whether partial hearing loss counted and got "completely deaf" back.[^8][^35] For older people, 65 to 75 and 75 plus are different users.[^36]
2. Find the moments the default design assumes the missing sense. For a deaf driver: the lock beep, car horns, spoken directions.[^8]
3. Move the information to another channel, and check the new channel is free. Looking at a phone for directions overloads the eyes, so the answer put directions on the windshield and turned horns into a vibration plus a dashboard light.[^37]
4. Protect independence, privacy and dignity. A blind ATM user should not need a stranger to read the PIN screen.[^21]
5. For elders, split buyer from user. A senior's camera depends on grown children paying for it,[^38] and elders who live apart from their children are the ones who struggle online.[^39] Keep technology optional.[^36]

**Hardware.** Each feature adds cost to every unit, repairs need a service network, a shipped sensor cannot be split-tested like a button, and the device stays in a home for years, so say how updates arrive. <span class="badge synthesis">Guide's synthesis</span> The Google fridge answer has Google supply the brain and an appliance maker the body.[^40]

**Smaller Indian cities (Tier 2 and 3).** Treat the constraints as the brief. A Tier 2 teaching prompt came with patchy internet, a small budget and mixed digital literacy, and the strong answer used offline content in local languages and WhatsApp-style peer groups.[^41] Plan for shared low-end phones, voice and local-language input, cash on delivery for elders,[^42] and help from family or a local shop rather than self-serve.

**B2B and AI.** For business-to-business (B2B) products, name the buyer, the user and the person who signs off. One answer about software sold to schools listed teachers, students, parents and school leadership before choosing teachers.[^43] For an AI feature, say where AI beats a simple rule and what happens when it is wrong. <span class="badge synthesis">Guide's synthesis</span>

**A live prototype.** Exponent's course says some teams at Meta, Google (Gemini) and Microsoft (AI) now ask for a rough prototype built with an AI tool in 10 to 15 minutes, with your prompts defended.[^20] <span class="badge unconfirmed">Unconfirmed</span> Practise one timed build with narration: user, problem, two screens, one failure state.

**When the interviewer pulls you off the moves.** Keep five things in your head (the goal, the one user, the problem, the options, the pick and its risk) and treat the rest as conversation.
- They jump to solutions: the spice-rack interviewer lost patience with personas and asked for more automation.[^44] Give two or three ideas, say which need each serves, and offer to go back.
- They tell you to drop frameworks: a Paytm interviewer asked only for target customers, today's journey and the pain points.[^30] Drop to those three.
- They roam across steps: an interviewer at BCG X, the technology unit of Boston Consulting Group, jumped around to probe features, prioritisation and analytics.[^45] Answer what is asked, then say where you are.
- You followed the steps and missed the point: a smart-table candidate never mapped the whole restaurant visit, picked small pain points, and had to defend every feature.[^46] Check each step against the goal.

## Practise

**Time box.** About ten minutes live: a minute each on the goal and the user, about two each on the needs, the ranking, the options and the trade-offs, and 30 seconds to close. That split is this guide's suggestion. <span class="badge synthesis">Guide's synthesis</span>

**Score yourself.** Run one prompt on a timer, record it on your phone, and score each row from 1 to 5 from the playback. Any row at 2 is tomorrow's drill.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| User choice | "I'll design for everyone, mainly the visually impaired." | "Four groups, cut by sight and help at home. I take the fully blind person who lives alone, since she has the fewest workarounds." |
| Problem depth | "She can't see, so everything is hard." | A moment in her day with a consequence, and three problems ranked by severity and frequency. |
| Options | Three versions of one app. | Three options from different rungs (assist, automate, delegate), each tied to the chosen problem. |
| Trade-offs and close | "These are all good," then the answer trails off. | A pro and a con per option, cost and failure named, a first version picked, and a 20-second close with the metric and the risk. |

**Prompts, easy to hard.**
1. **Design a karate class app for parents.** Trains picking one persona and cutting scope. (IIMB Sigma PM Casebook 2025-26, p.11)
2. **Design a credit platform for teenagers.** Trains payer versus user, and misuse risk. (IIMB Sigma PM Casebook 2025-26, p.12)
3. **Redesign a garage door opener.** Trains finding needs in small daily annoyances. (Decode and Conquer, Lewis C. Lin, p.79-81)
4. **Design parking features for Google Maps.** Asked at Meta and Google. ([Aced question](https://www.aced.io/questions/3023))
5. **Design Uber for kids.** The parent pays, the child rides, and safety comes first. (IIMB Sigma PM Casebook 2025-26, p.13-14)
6. **Design a refrigerator for kids.** New hardware with a stated adoption goal. (IIMB Sigma PM Casebook 2025-26, p.15-16)
7. **Design an e-commerce app for the elderly.** Buyer versus user, low comfort with technology. (IIMB Sigma PM Casebook 2025-26, p.38-39)
8. **Design an ATM for an airport.** One setting, many users, cost and delay. (IIMB Sigma PM Casebook 2025-26, p.31-32)
9. **Design a car for the deaf.** Moving information to another channel. (IIMB Sigma PM Casebook 2025-26, p.36-37)
10. **As a PM at Microsoft, design a B2B customer-support product.** Buyer, user and approver are three different people. ([Aced question](https://www.aced.io/questions/4550))

More prompts of this type are in the [question bank](/pm-prep/practise/questions), filtered to design. To invent your own, cross a product with an unusual user: a gym app for people over 60, a bill-splitting app for hostel roommates.

## Check yourself

::: recall
Q: Why choose one user group instead of serving everyone?
A: A product for everyone is usually mediocre for all of them, and one persona lets your needs and your solution connect. Name what you leave out.
Q: What goes in the "so that" part of a user story, and why?
A: The concrete reason the person wants it. If you cannot fill it, you wrote a solution instead of a need.
Q: What do you rank at the "rank the needs" step, and with what?
A: Needs, by severity and frequency. Solutions are ranked later, by value against effort.
Q: Why did the Microsoft candidate's first problems fail?
A: They came from the word "blind", not from a person who lives alone, stocks her own fridge and already knows what is in it.
Q: A deaf driver cannot hear horns. What do you check before putting the alert on the dashboard screen?
A: That the new channel is not already overloaded; staring at a screen while driving is a safety problem of its own.
Q: The interviewer says "reconsider your problems." What do you do?
A: Treat it as information: find the assumption that broke, say it aloud, and redo that step.
Q: The interviewer cuts you off after five personas and says "just solve it." What now?
A: Pick one persona in a sentence with a reason, give two or three options from different rungs, and offer to go back for the rest.
:::

## Go deeper

- [Lenny's Podcast, Teresa Torres](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=428s), from 00:07:08: why needs written as solutions mislead you.
- [Lenny's Podcast, Judd Antin](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=4014s), from 01:06:54: why you are not the user. Listen before any accessibility prompt.
- [Lenny's Podcast, Bob Moesta](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=464s), from 00:07:44: the struggling moment behind demand. Use it to phrase needs.
- Decode and Conquer, Lewis C. Lin, ch.2: the CIRCLES chapter itself, with a full sample answer. Read it after the worked answer and compare the option sets.
- [Discovery and design frameworks](#r1-discovery-and-design-frameworks): personas, jobs to be done, journeys and first-version types as one-page cards. [Prioritisation](#b4-prioritisation) covers ranking the options you generate.
- IIMA ProdMan PrepBook 2025-26, p.189-195: one spread per step plus do's and don'ts, if you have the book.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMB Sigma PM Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- FMS ProdSoc Product Casebook 2025-26
- IIMC PM Casebook 2023-24
- Google PM Strategy Q&A Series, Ashish Gayakwar
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 0 web sources, 5 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 1 item in this module
As of: 18 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2024, p.90
[^2]: Decode and Conquer, Lewis C. Lin, ch.2
[^3]: ISB BTC Handbook 2024, p.39, p.69, p.85, p.110
[^4]: ISB BTC Handbook 2024, p.17
[^5]: Decode and Conquer, Lewis C. Lin, ch.5
[^6]: IIMB Sigma PM Casebook 2025-26, p.15
[^7]: ISB BTC Handbook 2024, p.18
[^8]: IIMB Sigma PM Casebook 2025-26, p.36
[^9]: IIMA ProdMan PrepBook 2025-26, p.235
[^10]: ISB Software Product Management course, session 1
[^11]: IIMA ProdMan PrepBook 2025-26, p.194
[^12]: IIMB Sigma PM Casebook 2025-26, p.31
[^13]: XLRI Prometheus PM Casebook 2025, p.40
[^14]: IIMB Sigma PM Casebook 2025-26, p.9
[^15]: ISB Software Product Management course, session 2
[^16]: [Lenny's Podcast, Bob Moesta, 00:07:44](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=464s)
[^17]: [Lenny's Podcast, Teresa Torres, 00:16:53](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=1013s)
[^18]: Decode and Conquer, Lewis C. Lin, ch.6
[^19]: IIMA ProdMan PrepBook 2025-26, p.191
[^20]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^21]: FMS ProdSoc Product Casebook 2025-26, p.76
[^22]: Decode and Conquer, Lewis C. Lin, ch.3
[^23]: IIMA ProdMan PrepBook 2025-26, p.192
[^24]: IIMC PM Casebook 2023-24, p.94
[^25]: IIMC PM Casebook 2023-24, p.10
[^26]: XLRI Prometheus PM Casebook 2025, p.221
[^27]: [Lenny's Podcast, Shreyas Doshi, 00:23:58](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^28]: ISB Software Product Management course, session 4
[^29]: ISB BTC Handbook 2024, p.19
[^30]: ISB BTC Handbook 2024, p.105
[^31]: ISB BTC Handbook 2024, p.91
[^32]: [Lenny's Podcast, Judd Antin, 01:06:54](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=4014s)
[^33]: IIMB Sigma PM Casebook 2025-26, p.32
[^34]: ISB BTC Handbook 2024, p.39, p.46, p.69, p.85, p.98, p.105, p.110, p.127
[^35]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.2
[^36]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.4
[^37]: IIMB Sigma PM Casebook 2025-26, p.37
[^38]: XLRI Prometheus PM Casebook 2025, p.191
[^39]: IIMB Sigma PM Casebook 2025-26, p.38
[^40]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.5
[^41]: FMS ProdSoc Product Casebook 2025-26, p.111
[^42]: IIMB Sigma PM Casebook 2025-26, p.38-39
[^43]: ISB BTC Handbook 2024, p.120
[^44]: ISB BTC Handbook 2024, p.85
[^45]: ISB BTC Handbook 2024, p.46
[^46]: ISB BTC Handbook 2024, p.124
