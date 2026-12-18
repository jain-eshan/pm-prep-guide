---
id: b3-product-improvement
title: Improving an existing product
section: learn
order: 5
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-09
edited: 2026-12-18
answer_status: draft
summary: Take any "improve X" prompt, fix the goal first, find the biggest fixable leak in the journey, offer bets that differ in kind, and say what they break.
prereqs: [b2-product-design]
group: question-types
question_type: improvement
related: [b2-product-design, b4-prioritisation, b6-metrics, b8-rca, spotify-improve, razorpay-checkout-conversion]
tags: [improvement, engagement, retention, funnel, goals, cannibalisation, favourite-product]
---

# Improving an existing product

After this page you can take any "improve X" or "raise retention of Y" prompt, choose a goal and defend it, find where the product leaks, offer three fixes that differ in kind, and say what each would break. Reading takes about 20 minutes; the practice prompts at the end fill a week.

::: try
**Test yourself first.** Someone asks, "How would you improve Zepto?" Give yourself 60 seconds and answer out loud. No features. Say only what you would decide or ask first, and where you would look for the problem. Write both down.

The worked answer below returns to this prompt. Notice whether your first move was a feature or a question.
:::

## What the interviewer is testing

A doctor with a living patient does not ask what a perfect body looks like. She asks what hurts, since when, and what she must not break while treating it. An improvement question is the same: the product has users, habits and revenue, and a careless change can damage something that was fine. Everyone has used the product, which makes it easy to talk and hard to impress. Lewis Lin tells of a candidate asked to improve Windows 8 who rambled in buzzwords, then admitted she had never used it; he stopped her after 45 seconds.[^1]

What gets scored:[^2][^3]
- **Goal discipline.** You ask what "improve" means, or choose a goal and defend it.
- **Diagnosis.** You find where in the journey the problem sits before you brainstorm.
- **Size of idea.** Your fixes change why people come back or what they are worth.
- **Second-order thinking.** You see what a fix takes away from somewhere else.
- **Measurement.** One headline number and one that warns you of damage.

## The approach

Four ideas carry most answers: fix the goal, find the leak, make a bet, check the side effects. In full it is seven moves.

```diagram
type: flow
title: An improvement answer in seven moves
steps:
  - Product and engine | What it does, for whom, how it earns
  - Goal | Acquisition, activation, engagement, retention or money
  - Leak | Where the journey loses the most fixable value
  - Who and why | Which group of users, and why they leave
  - Bets | Fixes that differ in kind
  - Side effects | What each bet takes away
  - Metrics and close | Headline, guardrail, 20 seconds
```

The difference from designing something new is in what you start with.

| | Design a new product | Improve an existing one |
|---|---|---|
| Users | Imagined; you pick a group | Real; you group them by what they do |
| Start | Blank page | A working product you can damage |
| Goal | Often given | Several candidates; you choose |
| Main risk | Nobody wants it | You break what works |
| Best move | A well-chosen user | A well-chosen leak |

The CIRCLES steps from [designing a new product](#b2-product-design) still apply, but the middle changes, because data has mostly found the customer for you.[^4]

### 1. Product and engine

In one breath: what it does, who it serves, how it earns and why people return. "Zepto is a quick-commerce app: a nearby store packs a handful of items and delivers in minutes. It earns from margin and fees, and it depends on people reordering often." If you do not know the product, say so and ask.[^3] Better still, open it before the interview and note what it already does. One candidate asked to improve Kindle was stopped for proposing free samples, which already existed.[^5]

### 2. Fix the goal

The same idea can be good for one goal and bad for another. A YouTube skip button helps the viewer and threatens ad revenue, which is why one candidate proposed testing it on a small group first.[^6] Five goals cover most prompts:[^7][^2]

| Goal | The question it answers | Typical metric |
|---|---|---|
| Acquisition | Are enough new people finding us? | Sign-ups, cost per new user |
| Activation | Do new users reach the first moment of value? | First order or first completed session |
| Engagement | How deeply do active users use it? | Orders or minutes per user |
| Retention | Do they come back? | Repeat rate, share still active after 30 days |
| Monetisation | Does use turn into money? | Revenue per user, share who pay |

[Metrics and formulas](#r4-metrics-and-formulas~retention-and-cohorts) has the definitions. If the interviewer says "your call", choose with reasons: where the product is in its life,[^8] which number is holding the company back, and what you are giving up. A Swiggy candidate picked retention and revenue because acquisition "doesn't seem to be a problem anymore".[^9] A Paytm candidate picked experience, on the grounds that with a large base, keeping people is the prize.[^10] Casey Winters adds a reason to favour retention: paid acquisition tends to get worse as you scale, because you reach the best prospects first.[^11]

::: say
"What does improve mean here: more new users, deeper use, people staying longer, or more revenue? If it's open, I'll pick retention, and I'm setting acquisition aside."
:::

Skip the question when the prompt hands you the goal, such as "increase conversion for 20 to 30 year olds".[^12] If a number has fallen, that is [root cause analysis](#b8-rca), not improvement.

### 3. Find the leak

Draw the journey for your goal, with stages before, during and after use.[^13] Another walk is the five Es: entice, enter, engage, exit, extend.[^14] Put a number on each step, asking for it or saying "assume", and name which real figure would change your mind. Then pick the step on three tests: how many users it loses, how much the product can change it (a delay caused by traffic is less fixable than a confusing basket), and how closely it ties to the goal.

Group users by behaviour, since for an existing product you can see it. A Headspace answer split users into skeptics, rookies and die-hards, and chose rookies because there are many of them and their unmet need is large.[^15] Die-hards already get the benefit, and skeptics rarely open the app.

### 4. Ask why they leave

Write the reasons before the solutions, and say how you would check each: exit surveys, recordings of sessions, searches that return nothing. Ask "why" repeatedly on the drop.[^16] Bob Moesta's point is that a struggling moment creates demand,[^17] so a leak is usually a moment where the product did not get the job done. Call them hypotheses.

For habit products, one course on software product management at ISB adds Nir Eyal's Hook Model: a trigger, an action, a variable reward and something the user puts in (followers, saved items) that makes the next visit likelier. To get an action, make it easier before you try to make people want it more, because motivation is expensive. And check whether the habit helps the user: a once-a-year insurance renewal needs one well-timed reminder, not a streak.[^18]

### 5. Make bets, not patches

A patch removes an annoyance: fewer crashes, a new button colour. ISB's own handbook tells candidates not to offer these.[^19] A bet changes why someone returns. The test this guide uses: would it appear in the CEO's quarterly letter or only in an engineer's changelog? Mention hygiene in one line and move on. Generate bets from three levers so they differ:

- **Remove friction** at the leaking step: fewer taps, a better default.
- **Add a reason to return**: a reminder, a reward, something saved.[^7]
- **Change the offer**: price, bundle, membership.

Rank what survives on [value against effort](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid), and filter by reach. Gibson Biddle, on product strategy at Netflix, removes "two percenters": features only a sliver of customers use add complexity and cannot move retention.[^20]

### 6. Check what each bet breaks

1. **Cannibalisation**, meaning it takes money from something you already sell. A cheaper plan can eat the dearer one unless it brings in a different customer.[^21]
2. **A number you trade away.** When one rises and another falls, follow the company's current goal.[^7]
3. **The other side of a marketplace.** A free-sample idea for Swiggy needed riders to carry samples, so it needed extra rider pay.[^22]
4. **Gaming.** A Kindle reading leaderboard may reward skimming; the candidate proposed flagging reading speeds far outside normal.[^23]
5. **Fatigue.** Nudges wear out, so watch how many people switch them off.[^24]
6. **Safety against ease.** A banking approval that defaults to "allow" after 30 minutes balances fraud against convenience.[^25]

Then imagine the bet shipped and failed, and say why.[^26]

### 7. Measure and close

One headline number tied to the goal, and at least one [guardrail](#r4-metrics-and-formulas~guardrail-and-counter-metrics), a number that must not get worse. Pair each metric with the cost it can hide: daily users with uninstalls, orders with margin per order, time in app with completed tasks.[^27] Watch for a headline that moves for the wrong reason: pages read per Kindle user can fall because newer, slower readers joined.[^23] Close with the bet, why it helps the user and the company, and why it beat the others.[^1]

**Scale it to the time you have.** In 20 seconds: goal, leak, bet. In two minutes: add who and why. In six to eight: all seven. For a long written answer, define the fuzzy word first, then diagnose, group ideas into three or four themes, put them in order, measure and name the risks.[^12][^24] Never start a long version without the goal.

## Worked answer

Prompt: "How would you improve Zepto?" The goal choice borrows from a Swiggy transcript[^9] and the grouping of users from the Headspace answer.[^15] The numbers are invented to show a shape; in an interview you would ask for the real ones. Written with AI and not yet reviewed.

```diagram
type: funnel
title: A new customer's first two months (illustrative numbers)
stages:
  - Signed up | 100 | Assumed
  - Placed first order | 60 | Mostly offer-led
  - Second order within 14 days | 24 | The big drop
  - Ordering weekly by day 60 | 12 | The habit
```

::: example title="Worked answer: Improve Zepto"
**Product.** "Zepto is quick commerce: a nearby store packs a few items and delivers in minutes. People use it for urgent top-ups, it earns from margin and fees, and it only works if people reorder."

**Goal.** "What do you mean by improve? My call? Then retention. New users are already being bought with offers, and paid acquisition tends to worsen as it scales.[^11] The open question is whether they become weekly customers. I'm setting aside acquisition and order value, and I'll watch margin. I'd define retention as the share of new customers who order a second time within 14 days and still order weekly at day 60."

::: why
A goal, a reason, and what is set aside. The last part makes the choice sound deliberate.
:::

**Leak.** "Over sign-up, first order, second order and habit, I'd expect the biggest drop between the first and second order. I'd ask for the real funnel. It's also a step the product can move, unlike traffic."

**Who.** "I'll split new customers by behaviour: tasters who order once, top-up users who order small baskets every few days, and weekly planners. I'll take tasters. They're the largest group and haven't found a reason to return."

**Why.** "My guesses: the first basket was incomplete or had substitutes; fees felt high on a small basket; nothing reminds them when milk runs out, so the corner shop wins by habit; and the first order was for a discount, so there was never a need. I'd check with exit surveys, searches with no result and whether substitutes are accepted. The missing reminder and the discount look most likely."

**Bets.** "One: a 'your usual' basket with a reminder. After two orders the app drafts the next one from staples and nudges before they'd run out. Two: a fee waiver on a second order within seven days, first-timers only. Three: a daily milk subscription, so ordering becomes routine. Crash and search fixes are hygiene, not the bet."

**Side effects.** "The waiver pays some people who'd have returned anyway, and teaches them to wait for discounts. The subscription could eat per-order fees from frequent users. 'Your usual' only works if enough tasters buy repeat staples; if few do, it's a two percenter."

**The interviewer pushes.** "Isn't free delivery just paying people to come back? How would you know it works?"

**The correction.** "Fair, and it changes my ranking. I'd lead with the reminder, which is cheap per order and builds a habit of its own. The waiver becomes a short test against a holdout, a random group that doesn't get it, judged on the third order as well as the second, because discount-led users often drop again there. The subscription waits."

::: why
Concede the risk, re-rank, name a test. Defending the first ranking would have thrown away the hint.
:::

**Close.** "I'd build a reminder around each new customer's staples first, because it gives a reason to return at low cost, and test a narrow second-order waiver against a holdout. Headline: second order within 14 days. Guardrails: margin per order, notification opt-outs, cancellations and delivery time."
:::

Compare with your 60 seconds. Was your first move a feature, or a question?

## Weak vs strong

| Weak | Strong |
|---|---|
| Starts with a feature list | Starts with what improve means |
| Never says why this goal | Picks one and says what it gives up |
| Brainstorms across the whole app | Draws the journey and finds the leak |
| Fixes crashes and colours | Changes why people return |
| One idea, defended | Three levers, one led with |
| Talks only about upside | Names what breaks, and a guardrail |
| Ends with a feature recap | Ends with bet, reason, number |

## Mistakes to avoid

::: trap
**Listing features before the goal.** The same idea can help sign-ups and hurt revenue. **Fix:** ask what improve means, or choose a goal with a reason.
:::

::: trap
**Offering patches.** "Reduce the crash rate" and "refresh the design" are what the handbook says not to say.[^19] **Fix:** the bet must change why people return or what they are worth.
:::

::: trap
**Treating all users alike.** A fix for loyal users does little for people who tried once. **Fix:** group by behaviour and name the group you are fixing.
:::

::: trap
**Proposing what already exists.** The Kindle candidate was stopped for this.[^5] **Fix:** use the app and list its features first.
:::

::: trap
**Presenting invented data as fact.** Made-up funnel numbers invite a challenge you cannot win. **Fix:** ask for them, or say "assume".
:::

::: trap
**A metric that can mislead.** Pages read can fall because the user base got newer.[^23] **Fix:** pair the headline with a guardrail and say what could move for the wrong reason.
:::

## When the question changes

- **Favourite product first.** Many interviews open with "what is your favourite product" and then ask how you would improve it.[^2] Prepare one or two, and one hardware product.[^2] The follow-up is a small version of this page: ask the goal,[^19] name the leak, give one bet and its metric. Your least favourite feature is not automatically the biggest leak.[^28] Candidates report being asked about LudoKing at a gaming company and about Canva, one prepared and one answered from their own use,[^29] so pick products from the sectors you are interviewing in.
- **Marketplaces.** Swiggy has restaurants, customers and riders; say which side you are fixing.[^9] In ride hailing, say rider or driver before you list ideas.
- **B2B (business to business).** The goal may be getting an account using it, or expanding within it, and the buyer is not the user. <span class="badge synthesis">Guide's synthesis</span>
- **Hardware.** Fixes arrive as software updates or the next version, and returns and warranty claims become metrics. <span class="badge synthesis">Guide's synthesis</span>
- **AI features.** Asked to add AI to Instagram, one candidate grouped users by followers and age, mapped a posting journey and looked for friction in creating a post.[^30] Say what the AI does that a rule cannot, and what happens when it is wrong.
- **Health and smaller Indian cities (Tier 2 and 3).** For a health app, time spent is a poor target; whether people follow through on treatment is closer to the point. Check the cheapest phone, the local language, a patchy network and whether a family member or shopkeeper helps.[^31] <span class="badge synthesis">Guide's synthesis</span>

## Practise

**Time box.** Eight to ten minutes live: a minute on product and goal, two on journey and leak, one on why users leave, two on bets, one on side effects, one on metrics, then the close. That split is this guide's suggestion. <span class="badge synthesis">Guide's synthesis</span>

**Score yourself.** Run one product on a timer and score each row from 1 to 5. Any row at 2 is tomorrow's drill.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Goal | "Improve it" accepted, features in minute one. | "If it's open I'll take retention, and I'm setting acquisition aside." |
| Leak | Brainstorms across the whole app. | Draws the journey, puts assumed numbers on it, picks a step on three tests. |
| Bets | Crash fixes, or one idea defended. | Three levers, filtered by reach, one led with. |
| Side effects and metrics | "Engagement will go up." | Names what breaks, a headline number and a guardrail. |

**Prompts, easy to hard.**
1. **Improve LinkedIn to raise engagement.** Trains settling what improve means and choosing a user group. (XLRI Prometheus PM Casebook 2025, p.47-49)
2. **Improve Spotify.** Trains picking one kind of listener. ([Aced question](https://www.aced.io/questions/218))
3. **Improve Ola for more engagement.** Trains choosing a side of a two-sided app. (IIMB Sigma PM Casebook 2025-26, p.89)
4. **Improve Kindle.** Trains knowing what already exists, and gaming risk. (IIMB Sigma PM Casebook 2025-26, p.90-91)
5. **Improve Swiggy.** Trains choosing a goal and a side of the marketplace. (IIMB Sigma PM Casebook 2025-26, p.86-88)
6. **Raise engagement on Headspace.** Trains grouping users by behaviour. (IIMB One Stop ConceptBook, p.23-25)
7. **Change a mobile banking app to prevent fraud.** Trains a given goal, with safety set against ease. (IIMB Sigma PM Casebook 2025-26, p.66-67)
8. **Redesign Ludo to double the number of players who return the next day.** Asked in a gaming-company interview; trains retention. (ISB BTC Handbook 2024, p.136)
9. **You built YouTube's skip button. Defend it.** Trains two metrics pulling apart. (ISB BTC Handbook 2024, p.81-82)
10. **Improve YouTube conversion for 20 to 30 year olds.** Trains defining a fuzzy word before answering. (Google PM Strategy Q&A Series, Ashish Gayakwar, q.1)

Expect these follow-ups: why this goal, how do you know that step is the leak, what does your bet break, and what would you ship first.

## Check yourself

::: recall
Q: Why fix the goal before listing ideas?
A: The same idea can help one goal and hurt another, as a skip button helps viewers and risks ad revenue.
Q: How do you choose where to work in a journey?
A: By how many users the step loses, how much the product can change it, and its link to the goal.
Q: Why group users by behaviour and not only by age?
A: For an existing product you can see behaviour, and it predicts need better.
Q: What separates a bet from a patch?
A: A bet changes why people return or what they are worth.
Q: What is a two percenter?
A: A feature only a sliver of users will touch. It adds complexity and cannot move retention.
Q: Name three things a bet can break.
A: Money from something you already sell, a number you trade away, and cost pushed to the other side of a marketplace.
Q: The interviewer says your incentive only pays people to return. What do you do?
A: Concede it, lead with a cheaper fix, and test the incentive against a holdout beyond the second order.
:::

## Go deeper

- Decode and Conquer, Lewis C. Lin, ch.2: the PowerPoint and Chrome answers, to hear an improvement answer end to end.
- Decode and Conquer, Lewis C. Lin, ch.10: metrics and the three product loops; read it before picking a headline number.
- [Lenny's Podcast, Gibson Biddle](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product), from 00:23:45: the two percenter test for a bet's reach.
- [Lenny's Podcast, Casey Winters](https://www.youtube.com/watch?v=QMFvz8utx-Q&t=4175s), from 01:09:35: why paid acquisition gets worse as it grows, a reason to pick retention.
- [Improve a product](#r1-discovery-and-design-frameworks~improve-a-product): this page as a one-screen card.
- XLRI Prometheus PM Casebook 2025, p.208 and p.220: choosing a favourite product and answering the improvement follow-up.
- IIMB Sigma PM Casebook 2025-26, p.65-95: a full set of improvement cases for more reps.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMB One Stop ConceptBook
- Google PM Strategy Q&A Series, Ashish Gayakwar
- ISB BTC Handbook 2024
- ISB Software Product Management course
Cited: 0 web sources, 4 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 9 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: Decode and Conquer, Lewis C. Lin, ch.2
[^2]: ISB BTC Handbook 2024, p.19
[^3]: XLRI Prometheus PM Casebook 2025, p.47
[^4]: IIMB Sigma PM Casebook 2025-26, p.8
[^5]: IIMB Sigma PM Casebook 2025-26, p.90
[^6]: ISB BTC Handbook 2024, p.81-82
[^7]: Decode and Conquer, Lewis C. Lin, ch.10
[^8]: IIMA ProdMan PrepBook 2025-26, p.11
[^9]: IIMB Sigma PM Casebook 2025-26, p.86
[^10]: FMS ProdSoc Product Casebook 2025-26, p.93
[^11]: [Lenny's Podcast, Casey Winters, 01:09:35](https://www.youtube.com/watch?v=QMFvz8utx-Q&t=4175s)
[^12]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.1
[^13]: XLRI Prometheus PM Casebook 2025, p.40
[^14]: IIMB Sigma PM Casebook 2025-26, p.9
[^15]: IIMB One Stop ConceptBook, p.24
[^16]: Decode and Conquer, Lewis C. Lin, ch.6
[^17]: [Lenny's Podcast, Bob Moesta, 00:07:44](https://www.youtube.com/watch?v=xQV7HVyAJjc&t=464s)
[^18]: ISB Software Product Management course, session 5
[^19]: ISB BTC Handbook 2024, p.20
[^20]: [Lenny's Podcast, Gibson Biddle, 00:23:45](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^21]: [Lenny's Podcast, Gibson Biddle, 00:31:06](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^22]: IIMB Sigma PM Casebook 2025-26, p.87
[^23]: IIMB Sigma PM Casebook 2025-26, p.91
[^24]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.11
[^25]: IIMB Sigma PM Casebook 2025-26, p.66
[^26]: [Lenny's Podcast, Shreyas Doshi, 00:24:50](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^27]: ISB Software Product Management course, session 6
[^28]: XLRI Prometheus PM Casebook 2025, p.208
[^29]: ISB BTC Handbook 2024, p.115, p.136
[^30]: IIMB Sigma PM Casebook 2025-26, p.69
[^31]: FMS ProdSoc Product Casebook 2025-26, p.111
