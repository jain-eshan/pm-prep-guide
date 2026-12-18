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
summary: Take any "Design X for Y" prompt, pick one user with a reason, find a real problem in their day, compare options that differ in kind, and close in 20 seconds, even when the interviewer pulls you off your plan.
prereqs: [b1-product-sense]
group: question-types
question_type: design
related: [b3-product-improvement, b4-prioritisation, r1-discovery-and-design-frameworks]
tags: [circles, personas, segmentation, new-product, accessibility, hardware, design-x-for-y]
---

# Designing a new product

Sooner or later someone will ask you to design something for a person who isn't you: a fridge for blind people, a car for a deaf driver, an ATM in an airport. Features are the easiest thing to say, so most of us start there and then can't explain who they're for. This page shows you how to pick one user, find a problem in that person's day, compare a few different ideas and close in 20 seconds. It takes about 25 minutes to read, and the practice prompts at the end fill a week.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "Design a fridge for the blind." No features yet. Say three things: what you would ask first, which one group of users you would design for, and the one problem you would solve for them. Write the three lines down.

The worked answer below uses this exact prompt. It comes from a real Microsoft interview for a product manager (PM) role, and the candidate's first set of problems turned out to be wrong, so keep your three lines to compare.[^1]
:::

## What the interviewer is testing

The interviewer gives you a vague product and a group of people you probably don't belong to, and wants to see how you think when you don't know much. Lewis Lin, who created CIRCLES, names four ways it goes wrong: candidates freeze at the start, ramble while improvising, can't find an ending, or give a solution without saying for whom or why.[^2] I think all four have the same cause. People skip the slow part, where you settle the goal, one user and one problem.

The users are often people far from a typical candidate: blind or deaf users, the elderly, children.[^3] A framework will give you an order to work in, but it can't tell you what their day is like. You have to think that through yourself.

What gets scored:[^4][^2]
- **How you decide with little information.** You pick one user and can say why that user and not the others.
- **Whether you understand the person.** Your problems come from their day and hold up when the interviewer asks more about them.
- **Range.** Your options differ in kind, and you choose one with reasons.
- **Realism.** You bring up cost, safety and adoption risks before anyone asks.
- **How you take a push.** You rethink the answer and don't get defensive.

## The approach

There are seven moves, known by the letters CIRCLES. Use them to keep your place, and don't announce the letters. To an interviewer it sounds scripted, and they'll pull you out of it.[^5][^4]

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

You could ask what the thing is, who it is for, why they need it and how it works.[^2] For a "design X for Y" prompt, I'd add three more: is this a new product from a named company, is it physical or software, and does success mean adoption, revenue or social impact. You won't have time for all of them, so ask the two whose answers would change your plan. The goal matters later, when you have to give something up. For a kids' fridge from Samsung with no rival on the market, one candidate justified "adoption first" in a sentence.[^6] If the interviewer says "your call", pick one, say it, and ask them to correct you if they disagree.

::: say
"Quick scope check: is this a new product from us, and are we optimising for adoption or revenue? If you have no preference I'll assume adoption, since it's new."
:::

### 2. Pick one user

The quickest way to split users is to cross two axes, which gives you four groups. Useful axes are age or role, city size, how often they meet the problem, how able they are (impairment, comfort with technology), who pays versus who uses (parents buy the kids' fridge, children open it), and the job they are trying to get done.[^7][^6]

Then choose one. I'd start with the group that has the worst time today and the fewest ways around it, and check that the problem comes up often and that the company can reach these people. A car-for-the-deaf candidate dropped young bachelors (little money) and the elderly (family drives them) and kept middle-aged professionals.[^8] An Ola-for-schoolkids candidate chose middle-income families, since richer ones already have cars and school buses.[^9]

Now turn the group into a person. A persona is a cluster of people with the same goal, so age and city alone won't give you one, and giving yours a single goal makes the ranking easier later.[^10] Name the trait your solution depends on ("Meera, fully blind, lives alone") so you don't drift away from it when you get to ideas.[^11]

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

Fully blind people who live alone are the smaller group here, but they need this most and have the fewest workarounds, so I'd take them. One airport-ATM answer served all five of its personas on the grounds that their needs did not clash, and the write-up records no pushback.[^12] I wouldn't copy it. When you serve everyone, you end up with a list of features and no reason to prefer one over another.

::: say
"I'll cut this by how much vision someone has and whether they have help at home. That gives four groups. I'm choosing the fully blind person who lives alone, because she has the fewest workarounds."
:::

### 3. Find the needs in that person's day

Walk through one ordinary day, or one journey, with whatever they use today. You can split it into before, during and after use,[^13] or use the five Es (entice, enter, engage, exit and extend) and drop any stage that doesn't fit.[^14] At each stage, ask what the person gains and what annoys or hurts them. Note what already works too, because a new product must not break it.[^15]

It's easy to make up needs at this point, and two things help. Describe a moment when the person is stuck, because Bob Moesta's point is that demand starts with a struggling moment.[^16] And check that you haven't written a solution. Teresa Torres finds that most people write their opportunities as solutions, and her test is "What are you solving for who?"[^17]

Write each need as a short story: as a ___, I want ___, so that ___. If you can't finish the "so that" with something concrete, you've probably written a feature.[^2][^11] If a pain sounds shallow, ask why, up to five times.[^18] Stop at about three problems.[^19] Exponent's course adds a split I find useful: a pain point is what someone feels, and a problem statement is why it happens. Fix one problem statement and tie every later idea to it.[^20]

Weak: "wants it to be easy to use." Strong: "wants to know the milk has turned before she pours it, so that she does not get ill or throw away good milk."

### 4. Rank the needs

Score each need on severity (how bad it is when it happens) and frequency (how often it happens). Keep one or two, and say what you're leaving out. One business-school casebook answer scored a blind ATM user's needs 1 to 5 on both and kept the top three.[^21] People often mix this up with ranking solutions, which comes two steps later and uses a different yardstick:

| What you rank | Rank by | Because |
|---|---|---|
| Needs | Severity times frequency | You have time for one good idea, and this decides which problem gets it |
| Solutions | Value against effort: high, medium or low | This decides what gets built first |

### 5. List options that differ in kind

A lot of answers offer three versions of the same app. Even Decode and Conquer's sample answer offers a toolbar, a website and a reporting service, which carry the same information in three wrappers.[^22] To avoid it, ask who does the work in each idea, and take one idea from at least three of these rows:

| Type | Who does the work | Fridge for a blind person living alone |
|---|---|---|
| Assist | The user, with a better tool | Tactile containers, fixed shelf zones |
| Automate | The product | Shelves that weigh food and sense spoilage, then speak an alert |
| Delegate | A person or a service | A neighbourhood shop that stocks and labels to a fixed layout |
| Redesign upstream | Nobody: the need goes away | Packaging a phone can read aloud, so any fridge works |

Exponent's course gets to the same place with lenses: software (detect, automate, organise, recommend), physical, service, network and environment.[^20] Either way, check that your ideas cost different amounts, depend on different things and fail in different ways. Give the obvious one first, then the bolder ones.[^23] If you have a spare minute, describe the moonshot: what you would build if a key constraint vanished, and which constraint.[^20]

### 6. Choose, and say what could go wrong

Score the options on value against effort, and give each one honest pro and one honest con. Then choose a first version that tests the assumption you're least sure of. I'd stick to high, medium and low. One business-school casebook answer scored 16 against 9 on inputs the candidate had to invent, and once you do that the interviewer can question every cell.[^24] Some features won't win you anything because people expect them. Braille on a bank machine is one.[^25][^26]

Before you move on, run a pre-mortem: imagine the product shipped and failed, and say why it failed. Shreyas Doshi learned it from Gary Klein's Harvard Business Review article and explains how he runs one.[^27]

Your first version can take several shapes, and each tells you something different. Doing the service by hand (a concierge) shows whether people want it. Faking the back end shows whether there's demand and whether you could run it. Building one feature alone shows whether the core action is worth something. The [first-version types card](#r1-discovery-and-design-frameworks~mvp-types) has all of them.[^28]

::: say
"Tactile labels are cheap and certain, but they only fix finding things. Spoilage shelves fix the safety risk, but they add sensors that can fail. I'd start with the shelves and add the stocking service later."
:::

### 7. Close in 20 seconds

Say what you recommend, why it helps the user and the company, and why it beats the alternatives.[^2][^29] Then add the one metric you would watch, and one that might get worse because of your idea, so the interviewer can see you know what it costs.[^14][^23]

::: say
"I'd build shelves that weigh and sense spoilage, for blind people who live alone. It gives them independence on the one thing they can't check by touch, and gives us a clear first product. I chose it over tactile labels because labels solve finding, and spoilage is the risk. I'd watch the share of alerts that turn out correct, and guard against false alarms."
:::

**When not to use the seven moves.** If the interviewer hands you the user and the problem, skip to options.[^30] If the question is about an existing product, use [Improving a product](#b3-product-improvement) instead. If you only have ten minutes, say the goal, the user and the problem in one breath and spend the time on options.

## Worked answer

Prompt: "How would you design a fridge for the blind?" This is retold from a Microsoft PM interview, reported in a candidate write-up; the candidate got the offer.[^1] The moves are the candidate's.

::: example title="Worked answer: Fridge for the blind"
**Scope.** "Is this a new physical fridge from us, and is success adoption or revenue? I'll assume a new fridge and adoption."

**Users.** "I'll cut by how much a person can see, and whether they have help at home. Four groups. I'll take the fully blind person who lives alone, because the case for independence is strongest there."

::: why
Two axes give four groups quickly, and the pick comes with a reason. This is the candidate's own opening move.[^1]
:::

**First pass at problems.** "She cannot tell what is inside, finds it hard to locate things, and finds it hard to stock the fridge."

**First pass at ideas.** "Tactile markers, an AI voice guide, and shelves with weight sensors. On value against effort, weight sensors make the best first version, with the AI guide later."

**The interviewer pushes.** "Please reconsider these problems. Think about the user's side."

::: why
When you hear this, don't throw everything out and guess again. One of your assumptions is wrong and you're being asked to find which one. It's fine to go quiet for a bit while you think.
:::

**The correction.** "If she lives alone, she stocks the fridge herself. She already knows roughly what is in there and where. So two of my problems do not hold. What happens without her doing anything? Food goes off. A sighted person sees that. She cannot, and a missed one makes her ill. So the real problems are: she cannot check the contents quickly, and she cannot tell what has gone bad."

::: why
The first set of problems took "blind means cannot see" and applied it to every step. The second set came from her routine.[^1] I'd look for things that change without her doing anything, such as spoilage, expiry and leftovers. If you remember one thing from this case, make it this.
:::

**New ideas, same filter.** "Recipe suggestions from what is inside, or sensors that detect spoilage. Sensors win on value against effort."

**Metrics, with honesty about hardware.** "I haven't worked on hardware, so I'll reason from first principles. Compare spoiled items caught with sensors against people checking by smell and touch. Compare alerts raised with items actually thrown away; if far fewer are thrown away than flagged, the sensor is oversensitive. I'd want a counter-metric too, and I'm still looking for a good one."

::: why
Being candid worked here. The interviewer liked the honesty and the willingness to revisit the problems.[^31] For the counter-metric, I'd offer the share of alerts she mutes, since she'll switch off a sensor that keeps crying wolf.
:::

**Close.** "So: spoilage-sensing shelves for blind people who live alone. They solve the one risk she cannot check by touch. I'd judge them by the share of alerts that prove correct, and watch how many she mutes."

**What I'd add.** The reported answer leaves out what each unit costs, and what happens if a sensor fails silently, since a missed spoilage is worse than a false alarm. I'd also bring in an idea from a different row of the table, such as the shop that stocks and labels to a fixed layout, to show some range.
:::

Now go back to your three lines from the start. Did your problems come from her day, or from the word "blind"?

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
**Starting with features.** If you haven't said who it's for or why, the interviewer can argue with every idea. **Fix:** say the user and the problem before the first feature.
:::

::: trap
**Building the persona from a stereotype.** "Blind" became "cannot see anything, so every step is hard", which is how the Microsoft candidate's first problems failed. Judd Antin's warning to PMs is that you are nothing like the user.[^32] **Fix:** walk through the real day, ask what they already do about the problem, and treat your list as a guess to be tested.
:::

::: trap
**Serving everyone.** The airport-ATM answer prioritised all its personas and ended up as a feature list.[^12] **Fix:** pick one and say who you're leaving out.
:::

::: trap
**Reciting the framework.** If you announce all seven letters at the start you'll sound scripted, and Decode and Conquer says interviewers read it as inexperience.[^5] **Fix:** do the moves in plain words: "goal first, then who, then what hurts".
:::

::: trap
**Defending when challenged.** When an interviewer pushes, they're usually telling you an assumption is wrong. The fridge candidate got the offer after redoing the problems.[^31] **Fix:** say which assumption was wrong, out loud, and redo that step.
:::

::: trap
**Ignoring cost, safety and failure.** The airport-ATM answer named cost and maintenance only when asked.[^33] **Fix:** say one line on each before anyone asks.
:::

## When the question changes

**Blind, deaf and elderly users.** You'll see these prompts a lot: Uber for blind people, a fire-safety product for blind people at home, an alarm clock for the blind and elderly, a washing machine, an amusement park.[^34] Here's what I'd keep in mind:
1. Don't treat the group as one. Ask about degree (partial or full, from birth or later) or state your assumption. The car-for-the-deaf candidate asked whether partial hearing loss counted and got "completely deaf" back.[^8][^35] For older people, 65 to 75 and 75 plus are different users.[^36]
2. Look for the moments where the usual design relies on the missing sense. For a deaf driver, that's the lock beep, car horns and spoken directions.[^8]
3. Move the information to another sense, and check that one isn't already busy. A deaf driver looking at a phone for directions has too much to watch, so the answer put directions on the windshield and turned horns into a vibration plus a dashboard light.[^37]
4. Think about independence, privacy and dignity. A blind ATM user should not need a stranger to read the PIN screen.[^21]
5. For elders, separate the buyer from the user. A senior's camera depends on grown children paying for it,[^38] and elders who live apart from their children are the ones who struggle online.[^39] Keep technology optional.[^36]

**Hardware.** Every feature adds cost to every unit, and repairs need a service network. You can't split-test a shipped sensor the way you would a button. The device also stays in a home for years, so say how updates arrive. In the Google fridge answer, Google supplies the brain and an appliance maker the body.[^40]

**Smaller Indian cities (Tier 2 and 3).** Start from the constraints. A Tier 2 teaching prompt came with patchy internet, a small budget and mixed digital literacy, and the strong answer used offline content in local languages and WhatsApp-style peer groups.[^41] Plan for shared low-end phones, voice and local-language input, and cash on delivery for elders.[^42] Expect people to get help from family or a local shop, since many won't do it all themselves.

**B2B and AI.** For business-to-business (B2B) products, name the buyer, the user and the person who signs off. One answer about software sold to schools listed teachers, students, parents and school leadership before choosing teachers.[^43] For an AI feature, say where AI does better than a simple rule and what happens when it's wrong.

**A live prototype.** Exponent's course says some teams at Meta, Google (Gemini) and Microsoft (AI) now ask for a rough prototype built with an AI tool in 10 to 15 minutes, and you have to defend your prompts.[^20] I'd practise one timed build while talking through it: user, problem, two screens, one failure state.

**When the interviewer pulls you off the moves.** This will happen, and it's fine. Keep five things in your head (the goal, the one user, the problem, the options, the pick and its risk) and treat the rest as a conversation.
- They jump to solutions. The spice-rack interviewer lost patience with personas and asked for more automation.[^44] Give two or three ideas, say which need each serves, and offer to go back.
- They tell you to drop frameworks. A Paytm interviewer asked only for target customers, today's journey and the pain points.[^30] Give them those three.
- They move around. An interviewer at BCG X, the technology unit of Boston Consulting Group, jumped around to probe features, prioritisation and analytics.[^45] Answer what's asked, then say where you are.
- You followed the steps and still missed the point. A smart-table candidate never mapped the whole restaurant visit, picked small pain points, and had to defend every feature.[^46] Check each step against the goal.

## Practise

**Time box.** Keep a live answer to about ten minutes. I'd spend a minute each on the goal and the user, about two each on the needs, the ranking, the options and the trade-offs, and 30 seconds on the close.

**Score yourself.** Run one prompt on a timer, record it on your phone, and score each row from 1 to 5 from the playback. If a row is at 2, practise that tomorrow.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| User choice | "I'll design for everyone, mainly the visually impaired." | "Four groups, cut by sight and help at home. I take the fully blind person who lives alone, since she has the fewest workarounds." |
| Problem depth | "She can't see, so everything is hard." | A moment in her day, what it leads to, and three problems ranked by severity and frequency. |
| Options | Three versions of one app. | Three options from different rows (assist, automate, delegate), each tied to the chosen problem. |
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
A: Pick one persona in a sentence with a reason, give two or three options from different rows of the table, and offer to go back for the rest.
:::

## Go deeper

- [Lenny's Podcast, Teresa Torres](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=428s), from 00:07:08: what goes wrong when you write needs as solutions.
- [Lenny's Podcast, Judd Antin](https://www.youtube.com/watch?v=L6RKi9ZvkT4&t=4014s), from 01:06:54: why you are not the user. I'd listen to it before any accessibility prompt.
- [Lenny's Podcast, Bob Moesta](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=464s), from 00:07:44: where demand comes from. It helps when you're phrasing needs.
- Decode and Conquer, Lewis C. Lin, ch.2: the CIRCLES chapter itself, with a full sample answer. Read it after the worked answer here and compare the options.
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
