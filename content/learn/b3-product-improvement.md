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
summary: Take any "improve X" prompt, settle the goal first, find where the product loses people, offer fixes that differ in kind, and say what each one could break.
prereqs: [b2-product-design]
group: question-types
question_type: improvement
related: [b2-product-design, b4-prioritisation, b6-metrics, b8-rca, spotify-improve, razorpay-checkout-conversion]
tags: [improvement, engagement, retention, funnel, goals, cannibalisation, favourite-product]
---

# Improving an existing product

"How would you improve Zepto?" You already use the app, so it's tempting to start listing ideas before you know which problem you're fixing. This page shows you how to choose a goal and defend it, find where the product loses people, offer three fixes that differ in kind, and say what each would break. The same steps work for "raise retention of Y". That's about 20 minutes of reading, plus the prompts at the end.

::: try
**Test yourself first.** Someone asks, "How would you improve Zepto?" Give yourself 60 seconds and answer out loud. No features. Say only what you would decide or ask first, and where you would look for the problem. Write both down.

The worked answer below uses this prompt. Check whether the first thing you said was a feature or a question.
:::

## What the interviewer is testing

Think of a doctor with a patient in front of her. She doesn't start from what a perfect body looks like. She asks what hurts, since when, and what she must not break while treating it. An improvement question works the same way, because the product already has users, habits and revenue, and a careless change can damage something that was fine. Everyone in the room has used the product too, so it's easy to talk and hard to impress. Lewis Lin tells of a candidate asked to improve Windows 8 who rambled in buzzwords, then admitted she had never used it. He stopped her after 45 seconds.[^1]

What gets scored:[^2][^3]
- **Goal.** You ask what "improve" means, or choose a goal and defend it.
- **Diagnosis.** You find where in the journey the problem is before you brainstorm.
- **Size of idea.** Your fixes change why people come back or what they are worth.
- **Side effects.** You see what a fix takes away from somewhere else.
- **Measurement.** You give one headline number and one that warns you of damage.

## The approach

If you remember four things, make them these: fix the goal, find the leak, make a bet, check the side effects. The full version has seven moves.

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

It differs from designing something new mainly in what you start with.

| | Design a new product | Improve an existing one |
|---|---|---|
| Users | Imagined; you pick a group | Real; you group them by what they do |
| Start | Blank page | A working product you can damage |
| Goal | Often given | Several candidates; you choose |
| Main risk | Nobody wants it | You break what works |
| Best move | A well-chosen user | A well-chosen leak |

The CIRCLES steps from [designing a new product](#b2-product-design) still apply, but the middle changes, because data has mostly found the customer for you.[^4]

### 1. Product and engine

Say in one breath what it does, who it serves, how it earns and why people return. For example: "Zepto is a quick-commerce app: a nearby store packs a handful of items and delivers in minutes. It earns from margin and fees, and it depends on people reordering often." If you do not know the product, say so and ask.[^3] I'd open it before the interview and note what it already does. One candidate asked to improve Kindle was stopped for proposing free samples, which already existed.[^5]

### 2. Fix the goal

The same idea can be good for one goal and bad for another. A YouTube skip button helps the viewer and threatens ad revenue, which is why one candidate proposed testing it on a small group first.[^6] Most prompts come down to one of five goals:[^7][^2]

| Goal | The question it answers | Typical metric |
|---|---|---|
| Acquisition | Are enough new people finding us? | Sign-ups, cost per new user |
| Activation | Do new users reach the first moment of value? | First order or first completed session |
| Engagement | How deeply do active users use it? | Orders or minutes per user |
| Retention | Do they come back? | Repeat rate, share still active after 30 days |
| Monetisation | Does use turn into money? | Revenue per user, share who pay |

[Metrics and formulas](#r4-metrics-and-formulas~retention-and-cohorts) has the definitions. If the interviewer says "your call", choose, and give your reasons: where the product is in its life,[^8] which number is holding the company back, and what you are giving up. A Swiggy candidate picked retention and revenue because acquisition "doesn't seem to be a problem anymore".[^9] A Paytm candidate picked experience, because with a base that large, keeping people matters most.[^10] If you're torn, Casey Winters gives a reason to favour retention: paid acquisition tends to get worse as you scale, because you reach the best prospects first.[^11]

::: say
"What does improve mean here: more new users, deeper use, people staying longer, or more revenue? If it's open, I'll pick retention, and I'm setting acquisition aside."
:::

You can skip the question when the prompt gives you the goal, such as "increase conversion for 20 to 30 year olds".[^12] If a number has fallen, you're in a different question, so go to [root cause analysis](#b8-rca).

### 3. Find the leak

Draw the journey for your goal, with stages before, during and after use,[^13] or use the five Es: entice, enter, engage, exit, extend.[^14] Put a number on each step, either by asking for it or by saying "assume", and say which real figure would change your mind. Then pick a step. I'd look at how many users it loses, how much the product can change it (a delay caused by traffic is less fixable than a confusing basket), and how closely it ties to the goal.

Group users by behaviour, since for an existing product you can see it. A Headspace answer split users into skeptics, rookies and die-hards, and chose rookies because there are many of them and they still need a lot.[^15] Die-hards already get the benefit, and skeptics rarely open the app.

### 4. Ask why they leave

Write down the reasons before the solutions, and say how you would check each one: exit surveys, recordings of sessions, searches that return nothing. Keep asking "why" about the drop.[^16] Bob Moesta's point is that a struggling moment creates demand,[^17] so a leak is usually a moment where the product did not get the job done. Call these hypotheses, because you haven't checked any of them yet.

For habit products, one course on software product management at ISB adds Nir Eyal's Hook Model: a trigger, an action, a variable reward and something the user puts in (followers, saved items) that makes the next visit likelier. To get an action, make it easier before you try to make people want it more, because motivation is expensive. Check that the habit helps the user, too. Someone who renews insurance once a year needs one well-timed reminder, and a streak would be silly.[^18]

### 5. Make bets, not patches

A patch removes an annoyance, like fewer crashes or a new button colour. ISB's own handbook tells candidates not to offer these.[^19] A bet changes why someone returns. To tell them apart, I'd ask whether it would appear in the CEO's quarterly letter or only in an engineer's changelog. Give the patches one line and move on. To make sure your bets differ, take them from three places:

- **Remove friction** at the leaking step: fewer taps, a better default.
- **Add a reason to return**: a reminder, a reward, something saved.[^7]
- **Change the offer**: price, bundle, membership.

Rank them on [value against effort](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid), and drop anything that reaches too few people. Gibson Biddle, on product strategy at Netflix, removes "two percenters": features only a sliver of customers use add complexity and cannot move retention.[^20]

Be careful with features you've borrowed from another app. Jorge Mazal tells how Duolingo copied a moves counter from a puzzle game and retention didn't change, because a lesson has no strategy in it for a counter to matter to. He now asks why a feature would work in his product before he copies it.[^32]

### 6. Check what each bet breaks

1. **Cannibalisation**, meaning it takes money from something you already sell. A cheaper plan can eat the dearer one unless it brings in a different customer.[^21]
2. **A number you trade away.** When one rises and another falls, follow the company's current goal.[^7]
3. **The other side of a marketplace.** A free-sample idea for Swiggy needed riders to carry samples, so it needed extra rider pay.[^22]
4. **Gaming.** If Kindle had a reading leaderboard, people might skim to climb it, so the candidate who suggested one also proposed flagging reading speeds far outside normal.[^23]
5. **Fatigue.** Nudges wear out, so watch how many people switch them off.[^24]
6. **Safety against ease.** Take a banking approval that defaults to "allow" after 30 minutes. It's a compromise between fraud and convenience.[^25]

Then imagine you shipped the bet and it failed, and say why.[^26]

### 7. Measure and close

Pick one headline number tied to the goal, and at least one [guardrail](#r4-metrics-and-formulas~guardrail-and-counter-metrics), a number that must not get worse. I'd pair each metric with the cost it can hide: daily users with uninstalls, orders with margin per order, time in app with completed tasks.[^27] The headline can also move for the wrong reason. Pages read per Kindle user, for instance, can fall because newer, slower readers joined.[^23] Close with the bet, why it helps the user and the company, and why it beat the others.[^1]

**Scale it to the time you have.** In 20 seconds, give the goal, leak and bet. With two minutes, add who and why. With six to eight, do all seven. For a long written answer, define the fuzzy word first, then diagnose, group ideas into three or four themes, put them in order, measure and name the risks.[^12][^24] However long you have, start with the goal.

## Worked answer

Prompt: "How would you improve Zepto?" The goal choice borrows from a Swiggy transcript[^9] and the grouping of users from the Headspace answer.[^15] I've invented the numbers to show the shape. In an interview you would ask for the real ones.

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
There's a goal, a reason, and what is set aside. Saying what you're leaving out shows that you chose on purpose.
:::

**Leak.** "Over sign-up, first order, second order and habit, I'd expect the biggest drop between the first and second order. I'd ask for the real funnel. It's also a step the product can move, unlike traffic."

**Who.** "I'll split new customers by behaviour: tasters who order once, top-up users who order small baskets every few days, and weekly planners. I'll take tasters. They're the largest group and haven't found a reason to return."

**Why.** "My guesses: the first basket was incomplete or had substitutes; fees felt high on a small basket; nothing reminds them when milk runs out, so the corner shop wins by habit; and the first order was for a discount, so there was never a need. I'd check with exit surveys, searches with no result and whether substitutes are accepted. The missing reminder and the discount look most likely."

**Bets.** "One: a 'your usual' basket with a reminder. After two orders the app drafts the next one from staples and nudges before they'd run out. Two: a fee waiver on a second order within seven days, first-timers only. Three: a daily milk subscription, so ordering becomes routine. Crash and search fixes are hygiene, not the bet."

**Side effects.** "The waiver pays some people who'd have returned anyway, and teaches them to wait for discounts. The subscription could eat per-order fees from frequent users. 'Your usual' only works if enough tasters buy repeat staples; if few do, it's a two percenter."

**The interviewer pushes.** "Isn't free delivery just paying people to come back? How would you know it works?"

**The correction.** "Fair, and it changes my ranking. I'd lead with the reminder, which is cheap per order and builds a habit of its own. The waiver becomes a short test against a holdout, a random group that doesn't get it, judged on the third order as well as the second, because discount-led users often drop again there. The subscription waits."

::: why
Concede the risk, re-rank, and name a test. The interviewer was giving a hint here, and defending the first ranking would have wasted it.
:::

**Close.** "I'd build a reminder around each new customer's staples first, because it gives a reason to return at low cost, and test a narrow second-order waiver against a holdout. Headline: second order within 14 days. Guardrails: margin per order, notification opt-outs, cancellations and delivery time."
:::

Now go back to your 60 seconds. Did you start with a feature or a question?

## Weak vs strong

| Weak | Strong |
|---|---|
| Starts with a feature list | Starts with what improve means |
| Never says why this goal | Picks one and says what it gives up |
| Brainstorms across the whole app | Draws the journey and finds the leak |
| Fixes crashes and colours | Changes why people return |
| Has one idea and defends it | Has three that differ, and leads with one |
| Talks only about upside | Says what could break, and adds a guardrail |
| Ends by repeating the features | Ends with the bet, the reason and the number |

## Mistakes to avoid

::: trap
**Listing features before the goal.** The same idea can help sign-ups and hurt revenue, so nobody can tell yet if yours is good. **Fix:** ask what improve means, or choose a goal with a reason.
:::

::: trap
**Offering patches.** "Reduce the crash rate" and "refresh the design" are what the handbook says not to say.[^19] **Fix:** pick something that changes why people return or what they are worth.
:::

::: trap
**Treating all users alike.** A fix for loyal users does little for people who tried once. **Fix:** group by behaviour and say which group you're fixing it for.
:::

::: trap
**Proposing what already exists.** The Kindle candidate was stopped for this.[^5] **Fix:** use the app and list its features first.
:::

::: trap
**Presenting invented data as fact.** If you make up funnel numbers, the interviewer can challenge them and you can't win. **Fix:** ask for them, or say "assume".
:::

::: trap
**A metric that can mislead.** Pages read can fall because the user base got newer.[^23] **Fix:** add a guardrail next to the headline, and say what could move it for the wrong reason.
:::

## When the question changes

- **Favourite product first.** Many interviews open with "what is your favourite product" and then ask how you would improve it.[^2] Prepare one or two, and one hardware product.[^2] The follow-up is a small version of this page: ask the goal,[^19] name the leak, give one bet and its metric. Your least favourite feature is not automatically the biggest leak.[^28] Candidates report being asked about LudoKing at a gaming company and about Canva, one prepared and one answered from their own use,[^29] so I'd pick products from the sectors you're interviewing in.
- **Marketplaces.** Swiggy has restaurants, customers and riders, so say which side you are fixing.[^9] In ride hailing, say rider or driver before you list ideas.
- **B2B (business to business).** The goal may be getting an account to start using it, or to use more of it, and the buyer is not the user.
- **Hardware.** Fixes arrive as software updates or in the next version, and you'd track returns and warranty claims as well.
- **AI features.** Asked to add AI to Instagram, one candidate grouped users by followers and age, mapped a posting journey and looked for friction in creating a post.[^30] Say what the AI does that a rule cannot, and what happens when it is wrong.
- **Health and smaller Indian cities (Tier 2 and 3).** For a health app I wouldn't target time spent. Whether people follow through on treatment is closer to the point. Check the cheapest phone, the local language, a patchy network and whether a family member or shopkeeper helps.[^31]

## Practise

**Time box.** Keep a live answer to eight to ten minutes. I'd spend a minute on product and goal, two on journey and leak, one on why users leave, two on bets, one on side effects, one on metrics, and then close.

**Score yourself.** Run one product on a timer and score each row from 1 to 5. If a row is at 2, practise that tomorrow.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Goal | "Improve it" accepted, features in minute one. | "If it's open I'll take retention, and I'm setting acquisition aside." |
| Leak | Brainstorms across the whole app. | Draws the journey, puts assumed numbers on it, and picks one step with reasons. |
| Bets | Crash fixes, or one idea defended. | Three that differ in kind, filtered by reach, with one in the lead. |
| Side effects and metrics | "Engagement will go up." | Says what breaks, and gives a headline number and a guardrail. |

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

Expect follow-ups such as why this goal, how you know that step is the leak, what your bet breaks, and what you'd ship first.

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
- Decode and Conquer, Lewis C. Lin, ch.10: metrics and the three product loops. I'd read it before picking a headline number.
- [Lenny's Podcast, Gibson Biddle](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product), from 00:23:45: the two percenter test for a bet's reach.
- [Lenny's Podcast, Casey Winters](https://www.youtube.com/watch?v=QMFvz8utx-Q&t=4175s), from 01:09:35: why paid acquisition gets worse as it grows, which is a good reason to pick retention.
- [Improve a product](#r1-discovery-and-design-frameworks~improve-a-product): this page as a one-screen card.
- XLRI Prometheus PM Casebook 2025, p.208 and p.220: choosing a favourite product and answering the improvement follow-up.
- IIMB Sigma PM Casebook 2025-26, p.65-95: a full set of improvement cases if you want more practice.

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
Cited: 1 web source, 4 podcast moments, 0 subscriber articles (all in the footnotes)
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
[^32]: [How Duolingo reignited user growth, by Jorge Mazal, Lenny's Newsletter, 2023](https://www.lennysnewsletter.com/p/how-duolingo-reignited-user-growth)
