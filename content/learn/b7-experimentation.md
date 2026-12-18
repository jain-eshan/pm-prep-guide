---
id: b7-experimentation
title: Experimentation and A/B testing
section: learn
order: 9
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Design an A/B test from hypothesis to rollout, decide what to do with a mixed result, and say when you wouldn't run a test at all.
prereqs: [b6-metrics]
group: question-types
question_type: experimentation
related: [b6-metrics, b8-rca, b5-execution-toolkit, r4-metrics-and-formulas, t3-lab-evals]
tags: [ab-testing, experiments, hypothesis, sample-size, guardrails, rollout, decisions]
---

# Experimentation and A/B testing

"We'll A/B test it" is an easy thing to say, and the interviewer will usually ask how. Or they'll give you a mixed result and ask if you'd ship. This page helps you answer both out loud, with the sizing and the checks behind your answer. It takes about 20 minutes to read, and the practice prompts at the end fill a week.

::: try
**Test yourself first.** You ran a two-week A/B test of a redesigned home feed on a food delivery app. Time spent in the app is up 2%. Revenue per user is down 1%. Your manager asks, "So, do we ship?" Take 60 seconds and write the first three questions you would ask before answering.

The worked answer below uses this exact result, so keep your note.
:::

## What the interviewer is testing

An A/B test shows two versions to two groups of users chosen at random, and answers one narrow question: did this change cause that number to move? The rest of the method is there to make sure you can believe the answer. We need tests because people in meeting rooms are poor at picking winners. Ronny Kohavi, who ran experimentation at Bing, describes a small change to how ad titles were shown that was left in the backlog for months.[^1] When an engineer finally tested it, revenue rose about 12%, worth around $100 million.[^2] The reverse is more common: he reports that about two thirds of ideas at Microsoft failed to improve their target metric, around 85% at Bing and 92% at Airbnb.[^3]

What gets scored:[^4][^5]
- **A hypothesis with a reason.** "Let's test the button" doesn't have one.
- **The setup, stated first.** You say what you randomise, the main metric, and the guardrails (numbers that must not get worse).
- **Doubt about a "significant" result.** It can be wrong, or not worth shipping.
- **Knowing when not to test,** and what to do instead.
- **Staying calm on a mixed result.** You ask what the business wants most.

## The approach

```diagram
type: flow
title: An experiment from idea to decision
steps:
  - Hypothesis | Change, metric, size, because
  - Unit | Who or what you randomise
  - Metrics | One primary, a few guardrails
  - Size | Baseline, smallest effect, duration
  - Validity | Was the test sound
  - Read | A range and a practical size
  - Decide | Ramp, holdout, write it down
```

### 1. Write the hypothesis

Give four parts: the change, the metric, the expected size and the reason. "If we change the homepage button from blue to orange, click-through rises 10%, because the new colour has higher contrast." Compare that with "Changing the button will improve clicks", which has no size and no reason, so nothing can prove it wrong.[^6] The reason also tells you what else should move, and where to look if it doesn't.

::: say
"My hypothesis is that showing the cart total earlier raises checkout completion by 3%, because fewer people are surprised at the last step."
:::

### 2. Choose what you randomise

Usually it's the user, so one person sees one version for the whole test. If you randomise page views, the same person flips between versions and muddies both groups. Some changes need a bigger unit, such as a city, a store, a group of drivers or a company account. Get this right, because the unit decides whether your two groups are independent.

::: say
"I'll randomise by user ID, and each user stays in one group for the whole test."
:::

### 3. Fix the metrics

Pick one **primary metric** that decides success, and a few guardrails such as complaints, payment success or page speed. The IIM Ahmedabad book calls a guardrail a counter-metric: if you test a change to raise ad clicks, watch session length and block rate.[^6] Kohavi wants one agreed overall measure, and warns about rooms that can't agree which direction is good. His example is a support site that chose time on site, where half the room read more time as good and half as bad.[^7]

Choose the pairs before the test. One ISB course on software product management pairs daily active users with uninstalls, orders with margin per order, and tickets closed with repeat contacts.[^8] It warns that people game targets. A support chat that closes itself after 4 idle minutes "closes" more tickets and helps nobody. An Exponent course adds a middle tier of early signs that the main metric is moving for the right reason. It also advises against star ratings as a primary metric, since few people rate and ratings measure opinion.[^9] [Metrics](#b6-metrics) covers how to choose.

::: say
"Primary metric is completed orders per user. Guardrails are complaints and payment success, and either one falling stops us."
:::

### 4. Size the test

The **minimum detectable effect (MDE)** is the smallest change you want to be able to see. **Power**, usually 80%, is the chance the test catches an effect of that size if it is real. Smaller effects need far more users, so if you halve the MDE you need about four times as many.

Say 5% of visitors complete checkout today. With the standard two-group formula, at a 5% significance level and 80% power:

| Lift to detect (relative) | New rate | Users per group | Total |
|---|---|---|---|
| 10% | 5.5% | about 31,000 | about 62,000 |
| 5% | 5.25% | about 122,000 | about 244,000 |
| 2% | 5.1% | about 753,000 | about 1.5 million |

At 8,000 eligible users a day, 62,000 takes about 8 days, and I'd still run two full weeks to cover weekdays and weekends. Kohavi's rule of thumb is similar: seeing a 5% change on a retail site takes around 200,000 users, so a startup should hunt for 5 to 10% effects.[^10][^11] Check the window too, because someone who arrives on Friday and buys on Wednesday must fall inside it.[^12]

If you don't have much traffic, Elena Verna has a plain rule: "if we cannot collect the sample size in the month, we shouldn't test it, period."[^13] Ship it, compare before with after, and keep a way to roll back.

::: say
"At a 5% baseline, seeing a 5% relative lift needs about 122,000 users per group. Do we have that in a few weeks?"
:::

For a rough guide to exposure, the Exponent course suggests 1 to 5% of eligible users for a global consumer app and 20 to 50% or more for a regional one, over 2 to 3 weeks.[^9] I'd start from those numbers and then do the arithmetic for your own product.

### 5. Check the test was sound

Do this before you read the result. Here's what can go wrong.

- **New tooling.** Run an A/A test on it first: two identical groups, which should look the same.[^14]
- **Peeking.** If you stop the moment the numbers turn green, you'll get more false wins. Kohavi says watching in real time can push a 5% error rate to about 30%.[^15]
- **Sample ratio mismatch (SRM).** You planned 50/50 and got something else. On a million users, 502,000 against 498,000 looks fine, yet the chance of that gap by luck is below 1 in 10,000. It means assignment, logging or bots are broken. Kohavi's team found this in about 8% of Microsoft experiments.[^16][^17]
- **Too many metrics.** With 20 independent metrics at 5%, the chance that at least one looks significant by luck is about 64%. That's why you name the primary first.
- **Novelty.** People poke at new things, so early lifts fade. Others resist a change and then adapt. Run until the curve flattens.
- **Spillover.** If treated users affect the control group, say by taking the same drivers, randomise by city or time block.[^18]
- **Too good to be true.** Normal experiments move a metric by under 1%, Kohavi says, so a 10% jump should make you "hold the celebratory dinner" and look for a bug.[^19]
- **Logging.** Tag each user's group from day one. The course's warning is "You can add an event next week, never a property to last week."[^8]

::: say
"Before I read anything: was the split what we planned, and did it run its full length?"
:::

### 6. Read a range and a practical size

A **p-value** is the chance of seeing a gap this large if the change did nothing. **Statistical significance** means that chance is small. Neither tells you whether the effect is worth having. For that, read the **interval**, the range of effect sizes the data allows, and ask whether the change would still pay for itself at the low end. A test on 3,000 users can show +8% with an interval from -4% to +20%.

Netflix tested next-day DVD delivery because customers said they wanted it. Gibson Biddle says retention rose by a tiny, measurable amount worth about $1 million, while the extra stock would have cost about $5 million.[^20]

A p below 0.05 also does not mean a 95% chance the effect is real. When most ideas fail, false wins pile up. Kohavi says that in Airbnb search, where about 8% of ideas worked, such a result had a 26% chance of being false. So ask for a stricter threshold when a claim is surprising, and rerun big wins.[^21]

If you find something interesting in one segment, save it for the next test. A lift found only among iPhone users in Pune, after a flat result, is a guess to check.

::: say
"The lift is real but small. At the low end of the range it wouldn't pay for the running cost, so I'd hold."
:::

### 7. Decide, ramp and write it down

Once you have a clean result, I'd ask two questions: did the primary metric move, and are the guardrails healthy?

```diagram
type: matrix
title: Reading a clean result (positions are illustrative)
x: Primary metric effect (hurts to helps)
y: Guardrail health (breached to healthy)
quadrants: ['Safe but no win: iterate or drop', 'Ship and ramp', 'Kill', 'Trade-off: decide with the strategy']
items:
  - Bing ad title change | 0.92 | 0.85
  - More ads on result pages | 0.85 | 0.2
  - Netflix next-day DVD | 0.55 | 0.25
  - LinkedIn photo at signup | 0.68 | 0.3
```

Interviewers mostly ask about the trade-off corner, where the metric went up and a guardrail got hurt. Choose in line with the company's current objective, and ask what it is. If it needs profit this quarter, protect revenue. If it wants engagement, take engagement.[^22]

Don't launch to everyone as soon as you win. Ramp in stages, such as 1%, 5%, 25%, 50% and 100%, checking guardrails at each. Keep a **holdout**, say 1 to 5% of users who never get the feature, for weeks or months, because two weeks cannot show long-run retention. Write the stop rule before you look: "If [metric] is below [x] by [date], we [action]."[^8] Then record the hypothesis, the result and what you now believe, even when the test loses.[^6]

Sometimes two experienced people could look at this data and disagree. If so, say it, and give the best case for each side. Weigh which mistake is costlier and easier to undo, then commit, and say what would make you reverse.[^9]

::: say
"I'll ramp with a holdout, and if the guardrail is below its line after two weeks, we roll back."
:::

### When not to test

Check four things first. Can you reach the sample in about a month? Can users be split without affecting each other? Can you undo the change cheaply? Is the decision big enough to be worth the cost? If any answer is "no", you could do a before-and-after comparison, a test by city or time block, a careful staged rollout, or simply ship behind a switch. Ramesh Johari, who believes in experiments, still says you "can't experiment your way out of everything", because teams that test everything drift to small ideas.[^23]

## Worked answer

This is the prompt you tried: a redesigned food delivery home feed, two weeks, time in app up 2%, revenue per user down 1%.

::: example title="Worked answer: Engagement +2%, revenue -1%. Ship?"
**Interviewer:** Do we ship?

**Candidate:** Not yet. First, can I trust the result? Was the split what we planned, and did the test run its planned length?

::: why
If the split is broken or someone peeked, none of the later numbers mean anything.
:::

**Interviewer:** The split is clean and it ran two full weeks.

**Candidate:** Then two definitions. Is time in app per active user, and is revenue per active user, per ordering user or per user who saw the feed? And time can rise because the feed is engaging, or because it's harder to find what you want.

**Interviewer:** Time per active user. Revenue per user exposed.

**Candidate:** Revenue per exposed user is the share who order, times orders per ordering user, times order value. If the share who order is down, the feed distracts people from ordering and I'd worry. If only order value is down, that's easier to fix. I'd also check orders per session.

::: why
Once you split the number, a mixed result becomes something you can check.
:::

**Candidate:** Is the revenue drop distinguishable from zero? A 1% fall with a range of -3% to +1% would not be proof of harm.

**Interviewer:** The range is -2.4% to +0.4%.

**Candidate:** It leans negative and is not settled. What is the company optimising for this quarter? If it's growth, and engagement leads retention, I'd run the test longer and pay a small, uncertain revenue cost for habit. Under a profit target, I'd rework the layout first.

**Interviewer:** Growth. But you're treating 2% more time as habit, and you said yourself it could be people struggling to find things.

**Candidate:** Fair. So I can't count the time as a win yet. Before extending on that basis, I'd compare time to first order and orders per session between the groups. If people take longer to order or order less per session, the extra time is friction: I'd stop and fix the feed, growth phase or not. If ordering is as quick as before and they browse more, I keep the test at its current split for two more weeks to narrow the revenue range, watching order completion and complaints. I stop if the whole range sits below -1.5% after four weeks, or if the share who order falls. If we ramp, I keep a holdout to check that the extra engagement does bring people back.

::: why
The interviewer's challenge changed the plan. There's a new check before the extension, and a result that would end the test.
:::
:::

Now go back to your three questions. Did one ask whether the result could be trusted?

## Weak vs strong

| Weak | Strong |
|---|---|
| "We'll A/B test it and see what wins" | States a hypothesis with a reason and an expected size |
| Randomises "traffic" | Says what the unit is and why |
| Watches whatever turns green | Picks one primary metric and guardrails first |
| Reads only the p-value | Reads the range, and asks if the effect is big enough to matter |
| Ships to everyone on a win | Ramps in stages with a holdout |

## Mistakes to avoid

::: trap
**Calling the test early.** It crosses p below 0.05 on day four and you stop. **Fix:** set the duration from the sample before launch and run full weeks.[^15]
:::

::: trap
**Reading past a broken split.** You see 50.4% against 49.6% on a large test and carry on. **Fix:** test the ratio first, and debug before you read metrics.[^16]
:::

::: trap
**Fishing across segments.** If you cut the data enough ways, something will look like a win. **Fix:** name the segments before the test and treat late finds as new hypotheses.
:::

::: trap
**Calling a flat result a failure.** A flat test can be fine if you wanted the change for simplicity or cost. **Fix:** say what you learned and what you'll do next. Johari argues that teams should count learning as a win.[^24]
:::

::: trap
**Testing everything.** A typo fix does not need a month, and you shouldn't split patients' care at random. **Fix:** run the four checks, and use a pilot or interviews for changes you cannot undo.[^23]
:::

## When the question changes

- **Marketplaces and delivery apps.** Buyers and suppliers share a limited pool, so if you split by user, one group affects the other. Randomise by city, zone or time slice (a "switchback" flips the same area between versions), and measure both sides.[^18]
- **B2B (business to business).** Colleagues talk, so randomise by company account. You won't have many, so expect long tests, larger effects or staged rollouts with interviews.
- **Thin traffic, Tier 2 and 3 India.** Compare before with after and keep a rollback, knowing that anything else that changed gets credited to you.[^13] Where you can, compare similar towns or clinics.
- **Healthcare.** Never randomise care that could harm. Test what's around it, such as reminder timing or booking flow, with safety escalation as a hard guardrail and clinicians reviewing.
- **AI features.** A test tells you how people behave, but it can't tell you whether the answers are right. Check quality on a fixed set first, then test live with cost per request and response time as guardrails. The ISB course gives an example where a model that won a public benchmark raised handovers to a human from 18 to 42 percent.[^25] See the [evals lab](#t3-lab-evals).

## Practise

**Time box.** Take two minutes out loud for "how would you test this?" and cover the hypothesis, unit, metrics, sample and duration, validity checks and decision. Then try one twist, such as a mixed result or "we only have 3,000 users".

**Score yourself.** Score each row from 1 to 5. If a row is below 3, practise that next.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Hypothesis | "We'll test the new design." | A change, a metric, a size and a reason. |
| Unit and size | "Split the traffic for two weeks." | "By user; 5% baseline, 5% relative lift, about 122,000 per group." |
| Validity | "Wait for green." | Checks the split, fixes the duration, names the primary metric first. |
| Decision | "Ship the winner." | "Commit, ramp with a holdout, and here's what would make me reverse it." |

**Prompts, easy to hard.**
1. **A team claims a Buy Now button in the cart gave a 14 percent lift. What would you check and add?** Trains critique. (IIMA ProdMan PrepBook 2025-26, p.49)
2. **A photo step at LinkedIn signup cuts completion by 13 percent and raises engagement. Ship it?** Trains a trade-off. (Decode and Conquer, Lewis C. Lin, ch.10)
3. **Design an A/B test for Duolingo's "Can't speak now" option.** Trains primary and secondary metrics. (IIMA ProdMan PrepBook 2025-26, p.287-289)
4. **You built a YouTube skip button. How do you test it, given ad revenue?** Trains two metrics pulling apart. (ISB BTC Handbook 2024, p.81-82)
5. **Flipkart's Q&A feature raises conversion while engagement falls. What do you track?** Trains choosing the primary metric. (IIMB Sigma PM Casebook 2025-26, p.49-50)
6. **Netflix is adding bank payments (ACH) in the United States. What test decides whether everyone gets them?** Trains test design. ([Aced question](https://www.aced.io/questions/2848))
7. **Critique a three-month incentive pilot for Uber's cancellation protection.** Trains spotting weak designs. (XLRI Prometheus PM Casebook 2025, p.156-157)
8. **A quick commerce app with 20,000 daily orders shows the delivery fee on the first screen. Test it.** Trains unit, metrics and duration. (This guide's prompt)
9. **A teleconsult app with 2,000 weekly users in Tier 3 towns adds a follow-up reminder. What do you run?** Trains when not to randomise. (This guide's prompt)
10. **Test a driver incentive at Rapido.** Trains spillover: why splitting users fails, and what replaces it. (This guide's prompt)

## Check yourself

::: recall
Q: What are the four parts of a hypothesis?
A: The change, the metric it should move, the expected size and the reason.
Q: The baseline is 5%. How does the sample change if you want to detect a 5% relative lift rather than 10%?
A: About four times larger per group, roughly 122,000 against 31,000.
Q: Why is p = 0.03 not a 97% chance the feature works?
A: It is the chance of data this extreme if there were no effect. It ignores how often ideas fail in general.
Q: You planned 50/50 and see 50.4/49.6 on 2 million users. What do you do?
A: Run a sample ratio test. A gap that size is suspicious, so find the bug before reading metrics.
Q: A product has 1,500 weekly users and a new onboarding. What do you do?
A: A test would take months. Ship behind a switch, compare before with after, talk to five to ten users and keep a rollback.
Q: Engagement is up and revenue is down. What comes first?
A: Check validity and definitions, split revenue into its parts, read the range, then ask what the company wants most this quarter.
:::

## Go deeper

- IIMA ProdMan PrepBook 2025-26, p.47-49: the testing method, templates and the Buy Now example, to practise step 1.
- Decode and Conquer, Lewis C. Lin, ch.10: making a decision from a test result, with the LinkedIn photo question.
- [Lenny's Podcast, Ronny Kohavi](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3651s), from 01:00:51: why surprising results are usually bugs, and how often ideas fail.
- [Lenny's Podcast, Elena Verna](https://www.youtube.com/watch?v=IHwS2By9UKM&t=4072s), from 01:07:52: what to do when you lack the traffic.
- [Lenny's Podcast, Ramesh Johari](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=2449s), from 00:40:49: marketplace experiments and the limits of testing.
- [exp-platform.com](https://exp-platform.com/abtestingintuitionbusters): Microsoft's "A/B testing intuition busters" paper, on how results can mislead you.
- [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics) and [A/B result readout](#r4-metrics-and-formulas~a-b-result-readout): the maths and a readout layout.
- [CUPED](#r4-metrics-and-formulas~cuped): a way to cut noise so a smaller product can still test.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 1 web source, 18 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [Lenny's Podcast, Ronny Kohavi, 00:05:37](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=337s)
[^2]: [Lenny's Podcast, Ronny Kohavi, 00:07:01](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=421s)
[^3]: [Lenny's Podcast, Ronny Kohavi, 00:13:31](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=811s)
[^4]: IIMA ProdMan PrepBook 2025-26, p.47-49
[^5]: [Lenny's Podcast, Ronny Kohavi, 00:00:00](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=0s)
[^6]: IIMA ProdMan PrepBook 2025-26, p.48
[^7]: [Lenny's Podcast, Ronny Kohavi, 01:09:47](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=4187s)
[^8]: ISB Software Product Management course, session 6
[^9]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^10]: [Lenny's Podcast, Ronny Kohavi, 00:27:05](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1625s)
[^11]: [Lenny's Podcast, Ronny Kohavi, 00:27:25](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1645s)
[^12]: ISB Software Product Management course, session 7
[^13]: [Lenny's Podcast, Elena Verna, 01:07:52](https://www.youtube.com/watch?v=IHwS2By9UKM&t=4072s)
[^14]: [Lenny's Podcast, Ronny Kohavi, 00:54:40](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3280s)
[^15]: [Lenny's Podcast, Ronny Kohavi, 00:53:28](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3208s)
[^16]: [Lenny's Podcast, Ronny Kohavi, 00:55:47](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3347s)
[^17]: [Lenny's Podcast, Ronny Kohavi, 00:57:06](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3426s)
[^18]: [Lenny's Podcast, Ramesh Johari, 00:00:00](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=0s)
[^19]: [Lenny's Podcast, Ronny Kohavi, 01:00:51](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3651s)
[^20]: [Lenny's Podcast, Gibson Biddle](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^21]: [Lenny's Podcast, Ronny Kohavi, 01:04:10](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3850s)
[^22]: Decode and Conquer, Lewis C. Lin, ch.10
[^23]: [Lenny's Podcast, Ramesh Johari, 00:40:49](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=2449s)
[^24]: [Lenny's Podcast, Ramesh Johari, 00:45:05](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=2705s)
[^25]: ISB Software Product Management course, session 10
