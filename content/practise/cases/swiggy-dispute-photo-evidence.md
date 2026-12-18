---
id: swiggy-dispute-photo-evidence
slug: swiggy-dispute-photo-evidence
title: "Measure and launch photo evidence for food order complaints"
section: practise
group: cases
order: 38
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A metrics and launch case set at Swiggy: measure a feature where a complaint photo becomes proof for charging a refund back to the restaurant, and launch it as a test that protects every side of the marketplace."
prereqs: [b6-metrics, b7-experimentation, i05-food-delivery-restaurants]
related: [b6-metrics, b7-experimentation]
tags: [case, food-delivery, refunds, marketplace, metrics, experiment]
type: metrics
question_type: metrics
industry: i05-food-delivery-restaurants
companies: [Swiggy, Uber]
difficulty: 3
round_length: campus 30
source: casebook
answer_status: none
---

# Measure and launch photo evidence for food order complaints

A refund feature touches the customer, the restaurant and the support agent, and any of them can lose while your number improves. You'll practise choosing that one number, guarding it on every side, and launching it as a test you could stop. Give it 30 minutes, and answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Swiggy is about to launch a feature. When a customer complains about a food order, say a missing or wrong item, they upload a photo as evidence. If Swiggy refunds them, the photo goes to the restaurant as proof when Swiggy charges the refund back. How would you measure whether this works, and how would you launch it?"

**Setting.** Company: Swiggy. This was reported as a PM interview question at Uber, and here it's set at Swiggy.[^1] Take 30 minutes, the length of a typical campus case. For how refunds and restaurant payouts work, read the [Food delivery brief](#i05-food-delivery-restaurants).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case except the news row, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| Complaint types covered | Missing item, wrong item, spilled or damaged, and quality. Not late delivery |
| Goal | Bring the refund bill down without hurting genuine customers or good restaurants |
| Volume | About 2 million food orders a day. Accept their own assumption if it is close |
| Complaints | About 3% of orders get a complaint; about 70% of complaints are refunded |
| Refund size | About ₹150 on average |
| Recovery today | Swiggy recovers about 20% of refund value from restaurants |
| Claims not genuine | The operations team thinks about 20%, but nobody knows. How many a photo step would put off is unknown too; accept a stated assumption |
| Testing (only if they ask) | Customer-level A/B tests are standard. Repeat orders are read over 30 days |
| What the restaurant sees | The photo in its partner app. It can accept or contest within 48 hours; a support agent decides contested cases |
| Photo-step drop-off (only during push 3) | Up a fair bit, spread evenly across light and heavy claimers. Too early to read repeat orders |
| Recent news (only if they ask about the market) | Around 17 Oct 2026, Swiggy was reported to have launched ordering from up to five restaurants in one payment.[^2][^3] |

**Follow-up questions, one at a time.**

1. Playing finance: "Finance wants recovery to go from 20% to 50% this quarter. Why not make that the goal?"
2. "How does a photo actually decide a case? What stops an old photo, or one off the internet?"
3. "Two weeks into the pilot, complaints in the test group are down about 15%, and refunds with them. Good news?"

**Change one constraint.**

- During the launch plan: "The restaurant operations head says the top 500 restaurants will fight any chargeback based on a customer's photo. What changes?" A strong candidate keeps the test, and starts those restaurants on evidence without chargebacks for a short spell. They agree with the restaurants what a good photo shows, and say what this costs in recovery and in reading the early weeks.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Any good North Star here can also fall for a bad reason, so the interviewer wants to see you pick one and then guard against that on every side of the marketplace. They also want the launch to be a test, with a holdout and a rule to stop.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Which complaints are in scope, what does leadership want, and how big is the problem? | About a tenth |
| Size the baseline | What does Swiggy absorb in refunds today, after recovery? | About a tenth |
| Goal and players | Whose behaviour changes: customer, restaurant, delivery partner, support agent? | About a tenth |
| Metrics | What is the one North Star, what feeds it, and what guards each side? | About a fifth |
| Target and stop | What fall in refund cost calls it a win, and which customer or restaurant number makes me pull it back? | About a tenth |
| Launch | Which complaint types first, which cities, what holdout, how long? | About a fifth |
| Mechanism and early read | How does a photo count as proof, and how do I read a surprising early result? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| The North Star | Photo uploads, recovery rate, complaints, net refund cost | The number is tied to the goal, and you paired it with guardrails because it can fall for bad reasons |
| Pressure on recovery | Make recovery the goal, or keep it an input | You said how a recovery target could be hit by charging restaurants unfairly |
| Launch scope | All complaint types at once, or where a photo proves most | You start where the evidence is strongest, and hold back cases that may be the delivery leg's fault |
| An early drop in complaints | Celebrate it, or test it | You had two hypotheses, deterrence and friction, each with a check that tells them apart |

### 4. Numbers worth reaching for

- Refund cost a day: orders x complaint rate x refund rate x average refund.
- What Swiggy absorbs: refund cost x (1 minus recovery rate), turned into a rate per thousand orders.
- The levers: the gain from higher recovery, plus claims not genuine x the share a photo deters x average refund.
- Test length: set it by the slowest guardrail's window, because volume won't be what holds you back.

### 5. Where strong answers tend to land

Strong answers tend to size what Swiggy absorbs before choosing a metric, then pick a cost number and say straight away how it could improve while customers or restaurants lose. They guard each side of the marketplace separately, and are wary of making any one input the goal. Their launch starts where a photo proves most and runs as a customer-level test against a holdout. Faced with an early drop, they offer more than one reading, and the check that tells them apart, before claiming anything.

### 6. Traps

- A metric that improves for bad reasons: pair it with guardrails for customers and restaurants.
- Thinking about one side only: cover the restaurant, the delivery partner and the support agent as well as the customer.
- Launching everywhere: start with the complaint types where a photo is strong proof, against a holdout.
- Trusting an early lift: check the split and the photo-step drop-off before you scale.
- Target and stop as one number: success and reversal need different thresholds.

### 7. Check yourself after you try it

- Did I size the absorbed refund cost before picking a metric?
- Did my North Star have a numerator, a denominator and a window?
- Did I name a guardrail for each side of the marketplace?
- Did I say how far refund cost must fall, and which customer or restaurant number would make me pull the feature?
- Did my launch have a holdout, a length and a reason for its scope?
- Did I split the early drop into two hypotheses with a check for each?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Ten questions before any plan | Three asks that decide scope, goal and size, then a sized baseline |
| Metric judgment | "Photo uploads per complaint" | One number tied to the goal with a clear denominator and window, a guardrail per side, and how it can mislead |
| Execution | "Roll out city by city and monitor" | A customer-level test with a holdout, a length tied to the slowest metric, and a stop rule |
| Communication | Asks the interviewer which part to cover next | States the plan once and owns each step |
| Curiosity | Takes the early drop as success | Treats the early drop as more than one hypothesis and says which split would tell them apart |

::: sources
Built on:
- ISB Business Technology Club (BTC) Handbook 2026
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2026, p.94
[^2]: [telanganatoday.com](https://telanganatoday.com/swiggy-launches-multi-restaurant-ordering-for-up-to-five-eateries)
[^3]: [restaurantindia.in](https://www.restaurantindia.in/news/swiggy-introduces-multi-restaurant-ordering-feature.n17481)
