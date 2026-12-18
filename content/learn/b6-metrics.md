---
id: b6-metrics
title: Product metrics and success metrics
section: learn
order: 8
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Pick a north star, break it into the numbers that drive it, add guardrails, read a funnel or retention curve, and defend your choices when the interviewer pushes back.
prereqs: [a2-toolkit]
group: question-types
question_type: metrics
related: [b7-experimentation, b8-rca, r4-metrics-and-formulas, swiggy-dispute-photo-evidence, udaan-kirana-order-frequency, jeevansathi-renewals-down]
tags: [metrics, north-star, heart, aarrr, aarm, game, dashboards, retention, guardrails, funnel]
---

# Product metrics and success metrics

When someone asks "how would you measure success for X", it's tempting to list every metric you know and hope one of them is right. I'd choose one north star and say why, then add the few numbers that drive it and the ones that must not fall. This page covers how to do that, and what to say when the interviewer pushes. That's about 20 minutes of reading, plus the prompts at the end.

::: try
**Test yourself first.** You are the product manager for a quick-commerce app (think Zepto or Blinkit). The team ships a "Reorder your last basket" button on the home screen. Take 60 seconds and write one main metric, three numbers that drive it, two things that must not get worse, and the result that would make you roll the button back.

The worked answer below uses this exact feature, so keep your note.
:::

## What the interviewer is testing

A product reports thousands of numbers and you can watch only a few. If you choose them well, the team agrees on what winning looks like, spots trouble early and can choose between options without arguing from taste.[^1] Revenue on its own arrives too late, because it confirms what already happened. Orders per user this week predicts next month, and you can still change it.[^2]

What gets scored:[^3][^4]
- **Goal before metrics.** You ask what the launch is for. A weak answer lists fifteen numbers.
- **One commitment.** You pick a single main metric and say why it is not daily users or revenue.
- **What could go wrong.** You name a number that protects the user before you are asked.
- **Drivers.** You break a number down until one team could act on each part.
- **Careful reading.** You check the denominator, the segments and the noise before you conclude anything.

## The approach

You'll need four words:
- **North star:** the one metric for the core value users get. A good one expresses user value, reflects strategy and leads revenue. Airbnb counts nights booked. Duolingo counts daily users who finish a lesson, because someone who opens the app and leaves has got nothing.[^5]
- **Input metrics:** the three to five numbers that drive the north star. These are the ones your team can change.
- **Guardrail:** a health number with a floor or ceiling you will not cross, such as payment success or on-time delivery.[^6]
- **Counter-metric:** the number most likely to get worse when you push the main one up. Push ad clicks, watch time spent and complaints.[^2]

People use the last two loosely. I wouldn't argue about the word in the room. Just say what each one protects.

### 1. Fix the goal

Ask whether the launch is about acquiring, engaging or earning, and for whom. That decides the metric.[^3][^4] The product's stage helps too. A new product depends on adoption and early retention, a growing one on acquisition and engagement, a mature one on retention and money, and a declining one on churn.[^7] Name goals for each side, meaning suppliers, consumers and the company.

::: say
"Before I pick metrics: is this launch about new users, deeper use, or revenue?"
:::

### 2. Walk the user's actions

List what a user does from discovery to repeat use, and put a number on each action. The handbook from ISB's Business Technology Club calls its version GAME (goals, actions, metrics, evaluation), and it starts from actions because only actions can be tracked.[^4] I'd use AARRR (acquisition, activation, retention, referral, revenue) as a checklist here. If sign-ups are high and activation is low, look at onboarding. If activation is high and retention is low, people aren't finding lasting value in the product.[^8][^9] Keep to the parts the feature can move.

### 3. Pick the north star

You want one countable action that delivers value and trends with revenue, because it settles arguments when two ideas conflict. Test it with "so what": if it rose 10 percent, would that clearly mean the product is working? Daily users up 10 percent could be a campaign or a rival's outage. Orders completed per active user up 10 percent is a clear story.[^7]

Don't mix up what the user gets and what the company earns. Itamar Gilad, who writes on evidence-led product work, draws two trees: a north star for value created (messages sent, for WhatsApp) and a top business number for value captured, such as revenue.[^10] It also helps to know which game you are in: attention (time), transaction (purchases per active user) or productivity (tasks done). A bookkeeping app that saves you time should count tasks done, because a better feature can shorten sessions and still raise retention.[^11]

::: say
"My north star is orders delivered per weekly active user. Opening the app isn't value; getting the order is."
:::

### 4. Build the tree

A metric tree breaks a number into its parts. The top levels are exact arithmetic (revenue equals orders times order value), and the lower ones are the things that drive each part. Stop when one team can change a node. You can use the same tree for [root cause analysis](#b8-rca). One candidate broke a 20 percent revenue drop at a game company down four levels before looking at causes.[^12]

```diagram
type: tree
title: Revenue tree for a quick-commerce app
tree: |
  Daily order value
    Orders delivered per day
      Users who open the app
        New users (from new installs)
        Repeat users
        Lapsed users brought back
      Open-to-order conversion
        Items in stock at the nearest store
        Search finds the item
        Delivery time shown
        Payment success
    Average order value
      Items per order
      Price per item (category mix, discounts)
```

Quick-commerce teams read a cost tree beside this one: what the company keeps from each order, minus delivery and store costs. They need it because demand alone can't tell them whether growth is profitable.

### 5. Add guardrails and a counter-metric

Give each one a threshold. One course on software product management at ISB has some common pairs: daily users with uninstalls, orders with margin, time in app with sessions that end in a finished task, support tickets closed with repeat contacts. Its example of a gamed target is a support chat that closes itself after four idle minutes to raise "tickets closed".[^11]

People start gaming a metric once it becomes a target. Tobi Lutke puts it as "Any metric that becomes a goal ceases to be a good metric."[^13] At Amazon, an email team credited for purchases after its emails sent more and more of them. Once the cost of unsubscribes was counted, over half the campaigns turned out negative.[^14] Lauryn Isford's example is simpler. You smooth the onboarding flow and revenue falls 10 percent, and without a guardrail you'd miss it.[^15]

### 6. Say how you will read it

Say whether the metric is leading or lagging, the time window, the segments, and the result that would stop the launch. I'd write the rule before looking at any data: "if this is below x by this date, we do y."[^11]

| Metric | Formula | Watch out for |
|---|---|---|
| Conversion | did the action / had the chance to | Define who had the chance |
| Retention | cohort users still active / cohort size | A cohort is everyone who joined in the same period; never count newer joiners |
| Churn | users lost / users at the start | It is 1 minus retention |
| Stickiness | daily users / monthly users | 0.4 means a typical user shows up on about 12 days of 30 |
| Lifetime value (LTV) | revenue per user x margin / churn | Without margin you overstate it |

The formulas and more of them are in [metrics and formulas](#r4-metrics-and-formulas). Be careful with one casebook, which prints churn as users in the first period divided by users in the second. That's retention turned upside down, and churn is 1 minus retention.[^16]

**Reading a retention curve.** Look first for the steepest drop, which is usually the first session. Then see whether the line flattens into a group of habitual users or slides to zero, and whether each newer group is above the last.

```diagram
type: funnel
title: A healthy retention curve (made-up numbers)
stages:
  - 'Day 0 | 100% | Everyone who joined in one week'
  - 'Day 1 | 40% | The first session decides this'
  - 'Day 7 | 24% | Still falling, more slowly'
  - 'Day 30 | 19% | Flattening'
  - 'Day 90 | 18% | A core of habitual users'
```

A curve that reads 100, 25, 9, 3, 1 never flattens, so every rupee spent on acquisition buys users who leave. When you define activation (the first moment a new user gets real value, such as a first completed ride), pick the event that predicts retention.

Lenny Rachitsky's rule of thumb is that people who reach that event should stay at twice the rate of people who don't, or better.[^30] Isford argues that a stricter definition, one that only 5 to 15 percent of new users reach, often predicts retention better than an easy one.[^17]

For funnels, read the percentage drop, the number of people lost and the stage together, and don't mix new and repeat users. A funnel shows you where to dig, and you still have to find out why.[^18] Size matters as well. A shift of 2 to 3 percent means something at 10 million users and is noise at 5,000.[^18]

**When not to lead with a framework.** HEART (happiness, engagement, adoption, retention, task success) judges whether an experience is good, and Lewis Lin's AARM (acquisition, activation, retention, monetisation) suits content and social products, where you can see retention in what people do.[^19][^20] I'd say the categories in plain words, and use the letters only to check I haven't missed one.

## Worked answer

The thresholds here are only examples.

::: example title="Worked answer: Success metrics for a Reorder button"
**Interviewer:** You are launching a "Reorder last basket" button on the home screen of a quick-commerce app. Define success metrics.

**Candidate:** First, the goal. New users, deeper use, or revenue?

::: why
The goal decides the metric, and asking gives you time to think.
:::

**Interviewer:** Repeat usage. Our users order about once a week and we want more.

**Candidate:** Then the action I care about is a repeat order that arrives on time. The path is: open the app, see the card, tap, check the basket because stock and price may have changed, pay, receive, come back. My north star is orders delivered per weekly active user. I wouldn't count taps on the button or daily users, because someone can do both and never get an order.

::: why
It counts what the user wants, and it moves before revenue does.
:::

The drivers this button can move: the share of eligible repeat users who use it within 14 days, how many who tap go on to pay, and the time from opening the app to ordering. If ordering is quicker and fewer people give up on the way, orders per weekly user rise.

Guardrails: on-time delivery, because extra repeat volume can strain a local store, and complaints or refunds on reordered baskets, because a stale basket with a missing item is a bad experience. My counter-metric is average order value: repeating the same basket may shrink what people discover and add.

::: why
The candidate names the counter-metric before the interviewer finds it, which is the habit being scored.
:::

**Interviewer:** The test shows orders per user up 6 percent but order value down 8. What now?

**Candidate:** Then my north star alone would have fooled me. Revenue per user is orders times value, and 1.06 times 0.92 is 0.975, so about 2.5 percent lower. Orders per user is still right for user value, but revenue per active user should sit beside it, and I should have put it there at the start. I'd also ask whether the extra orders are new or orders that would have happened anyway by the slower route. A holdout, a random group without the button, answers that.

::: why
Admit the gap, fix the set of metrics, then ask whether the lift is real.
:::

On the product side I'd add a row under the card, "add something new this week", to bring discovery back. With operations I'd fix a stop rule now: if on-time delivery drops more than one point, or revenue per active user is down more than 2 percent with confidence after two full weeks, we pause and redesign.

::: why
If you set the rule in advance, you can't explain away a bad result later.
:::
:::

Now go back to your note. Did your main metric count a tap or an order? Would anything on your list have caught a smaller basket?

## Weak vs strong

| Weak | Strong |
|---|---|
| Lists daily users, revenue, downloads and a satisfaction score | Names the goal, then one north star |
| North star is daily users or installs | North star counts a valuable action |
| Only good news | Has a guardrail, a counter-metric and a stop rule |
| Says "engagement" | Gives the numerator, denominator and window |
| Reports the average | Splits new from returning, and by city and platform |
| Ends at the list | Says which decision each number helps with |

## Mistakes to avoid

::: trap
**A vanity north star.** Installs, total sign-ups and raw daily users look good and change no decision.[^2][^21] **Fix:** count an action the user gets value from. A useful metric is comparable over time, easy to understand, usually a ratio, and changes what you do.[^11]
:::

::: trap
**An undefined ratio.** In a Flipkart case about the questions-and-answers section, engagement per question fell after a search feature launched because people stopped scrolling. The sensible fix was to measure engagement per question viewed.[^22] **Fix:** say the numerator, denominator and window.
:::

::: trap
**Trading trust for a number.** If you send more notifications, opens go up and then uninstalls do. More ads lift revenue and hurt the experience, which Bing showed by experiment.[^23] **Fix:** add a guardrail with a floor, such as opt-outs or successful sessions.
:::

::: trap
**Numbers that move together.** At Diwali, orders, users and sessions all rise and you cannot tell which caused which. A slow screen can even raise time spent. **Fix:** pick metrics that would fail in different ways, and use a control group when you need cause.
:::

::: trap
**Trusting the overall average.** Say route A handles 900 UPI payments at 90 percent success and 100 card payments at 60, while route B handles 100 UPI at 95 and 900 card at 65. B is better at both, yet A looks better overall (87 against 68 percent) because B got the hard traffic. This is called Simpson's paradox. **Fix:** split by whatever sets the difficulty before you compare.
:::

::: trap
**Forgetting how the number is collected.** Dashboards disagree because nobody owns the definition, windows differ, bots and staff are counted, or an event broke and nobody noticed. **Fix:** name the events and properties you need at launch. "You can add an event next week, never a property to last week."[^11]
:::

## When the question changes

- **A dashboard for a chief executive.** Candidates have been asked to design one for Uber and for Strava.[^24][^25] Say who reads it and how often, and the three to five decisions it must support. Then choose four to six tiles: the north star, its biggest drivers and one trust number. Add the cuts below it, alert thresholds and what you left off. For Uber that could be completed trips, rider wait time and driver hours, margin per trip, and cancellations and safety incidents.
- **Two-sided and quick commerce.** After orders, watch liquidity: how often someone can do what they came to do. Dan Hockenmaier, who has worked on marketplaces, puts it right after total order value. For Uber that's wait time, and for commerce it's search failure or conversion.[^26] For Zepto, I'd watch stock and delivery time.
- **B2B (business to business).** The users are teams, so measure accounts. Elena Verna describes a product-qualified account as usage added up across a company, team or workspace.[^27] One casebook offers a set called SUPER (system health, sentiment, productivity, engagement, revenue) for business products.[^28]
- **Payments (PhonePe, Razorpay).** Start with the payment success rate. Split it by method, bank and cause, and say whether failures the user caused count. Expect a lot of questions here, because Razorpay candidates report being told the company cares a great deal about metrics.[^29]
- **AI features.** Clicks and time can mislead you. Add output quality (tasks completed, made-up answers), trust (overrides, repeat queries), speed and cost per request.[^7] See the [evals lab](#t3-lab-evals).
- **Healthcare in smaller Indian towns.** Count outcomes, such as consultations completed and follow-ups kept. For guardrails, use safety escalations and success on weak networks. In a diagnostics funnel, people drop over price comparison, fasting and slot availability, tax that makes the price look higher, and no pay-later option for a costly test.[^18]

## Practise

**Time box.** Take ninety seconds for the first answer, then practise a two-minute defence for when the interviewer asks "why not daily users?". One course reports the round as 20 to 25 minutes on the main question and 5 to 10 of follow-ups: a metric fell, two metrics conflict, or the ship decision.[^7]

**Score yourself.** Record an answer and score each row from 1 to 5.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Goal first | "The metrics are users, retention, revenue." | "Is this about acquiring, engaging or earning, and for whom?" |
| North star | Five that matter equally | One countable action that passes "so what", and why not daily users |
| Drivers and guardrails | "Also watch quality." | A tree one team per node could act on, and "on-time delivery must not fall below 90 percent" |
| Reading data | "Conversion went up, so it worked." | Denominator, segment, window and mix checked first |

When they push, restate the goal and say what the metric captures and what it misses. Then add a counter-metric, and say what evidence would change your mind.[^7]

**Prompts, easy to hard.**
1. **What metrics would you set for Gmail?** Trains a north star for a mature utility. (IIMB Sigma PM Casebook 2025-26, p.114-115)
2. **How would you measure success for Facebook Events?** Trains walking the user's actions. ([Aced question](https://www.aced.io/questions/94))
3. **How would you determine success for Instagram Reels?** Trains defending one north star. ([Aced question](https://www.aced.io/questions/1358))
4. **Pick five metrics for Ola Bike at launch.** Trains a new category. (XLRI Prometheus PM Casebook 2025, p.147)
5. **Instagram Stories may stay up longer. What would you examine?** Trains a trade-off before a ship decision. ([Aced question](https://www.aced.io/questions/812))
6. **Which company-level metrics matter for Swiggy before a share market listing?** Trains giving a reason for each. (IIMB Sigma PM Casebook 2025-26, p.113)
7. **Design the chief executive's dashboard for Instamart.** Trains choosing the top tiles. (XLRI Prometheus PM Casebook 2025, p.145)
8. **Design the chief executive's dashboard for Strava.** Trains building down from the north star. (ISB BTC Handbook 2024, p.83)
9. **PhonePe loses 30 percent of users after three months. Is that a problem, and what do you measure?** Trains reading churn before reacting. (XLRI Prometheus PM Casebook 2025, p.148)
10. **Set metrics for a teleconsultation app in small towns, and name the result that would make you stop.** Trains outcomes and safety. (This guide)

## Check yourself

::: recall
Q: Why are daily users a weak north star for most products?
A: They count anyone who shows up, even people who got nothing from it. Count an action that gives the user value.
Q: What is the difference between a guardrail and a counter-metric?
A: A guardrail has a floor or ceiling you will not cross. A counter-metric is the one most likely to get worse when you push the main one. Say what each protects.
Q: Churn is 5 percent a month, revenue per user Rs 200, margin 40 percent. Lifetime and lifetime value?
A: 20 months, and 200 x 0.4 / 0.05 = Rs 1,600.
Q: A retention curve reads 100, 30, 12, 5, 2. What do you conclude?
A: It never flattens, so there's no core of habitual users. Fix the first week before buying more users.
Q: Orders per user rise 6 percent and order value falls 8. What happened to revenue per user?
A: 1.06 x 0.92 = 0.975, about 2.5 percent lower.
Q: What is the "so what" test?
A: If the metric rose 10 percent, it should clearly mean the product is working.
:::

## Go deeper

- Decode and Conquer, Lewis C. Lin, ch.10: AARM, three product loops and a worked test of a photo step at sign-up.
- IIMA ProdMan PrepBook 2025-26, p.39-46: the north star test with the Airbnb and Duolingo examples, and vanity against useful metrics.
- [Lenny's Podcast, Itamar Gilad](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=1594s), from 00:26:34: the two metric trees.
- [Lenny's Podcast, Dan Hockenmaier](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1759s), from 00:29:19: I'd listen to this before any question on a two-sided product.
- [Lenny's Podcast, Lauryn Isford](https://www.youtube.com/watch?v=dLku0AiGPVA&t=3015s), from 00:50:15: activation and guardrails.
- [Metrics and formulas](#r4-metrics-and-formulas): every formula in one place. Next, [experimentation](#b7-experimentation) turns a metric into a test.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB One Stop ConceptBook
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 2 web sources, 9 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.39
[^2]: IIMA ProdMan PrepBook 2025-26, p.40
[^3]: IIMA ProdMan PrepBook 2025-26, p.210
[^4]: ISB BTC Handbook 2024, p.22-23
[^5]: IIMA ProdMan PrepBook 2025-26, p.45-46
[^6]: XLRI Prometheus PM Casebook 2025, p.81-82
[^7]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^8]: FMS ProdSoc Product Casebook 2025-26, p.60-62
[^9]: IIMA ProdMan PrepBook 2025-26, p.43-44
[^10]: [Lenny's Podcast, Itamar Gilad, 00:26:34](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=1594s)
[^11]: ISB Software Product Management course, session 6
[^12]: ISB BTC Handbook 2024, p.134-137
[^13]: [Lenny's Podcast, Tobi Lutke, 00:14:39](https://www.youtube.com/watch?v=tq6vdDJQXvs&t=879s)
[^14]: [Lenny's Podcast, Ronny Kohavi, 00:33:49](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=2029s)
[^15]: [Lenny's Podcast, Lauryn Isford, 00:50:15](https://www.youtube.com/watch?v=dLku0AiGPVA&t=3015s)
[^16]: IIMB One Stop ConceptBook, p.37
[^17]: [Lenny's Podcast, Lauryn Isford, 00:25:58](https://www.youtube.com/watch?v=dLku0AiGPVA&t=1558s)
[^18]: ISB Software Product Management course, session 7
[^19]: [sunzhida.github.io](https://sunzhida.github.io/reading_note/10.pdf)
[^20]: Decode and Conquer, Lewis C. Lin, ch.10
[^21]: XLRI Prometheus PM Casebook 2025, p.76-77
[^22]: IIMB Sigma PM Casebook 2025-26, p.49-50
[^23]: [Lenny's Podcast, Ronny Kohavi, 00:07:22](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=442s)
[^24]: ISB BTC Handbook 2024, p.83
[^25]: ISB BTC Handbook 2024, p.87
[^26]: [Lenny's Podcast, Dan Hockenmaier, 00:28:36](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1716s)
[^27]: [Lenny's Podcast, Elena Verna 2.0, 00:28:59](https://www.youtube.com/watch?v=bxghtN-OlJQ&t=1739s)
[^28]: IIMB One Stop ConceptBook, p.79
[^29]: ISB BTC Handbook 2024, p.111
[^30]: [What is a good activation rate, by Lenny Rachitsky, Lenny's Newsletter, 2022](https://www.lennysnewsletter.com/p/what-is-a-good-activation-rate)
