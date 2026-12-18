---
id: porter-owner-driver
slug: porter-owner-driver
title: "Improve Porter for the driver who owns the truck"
section: practise
group: cases
order: 32
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A logistics improvement case at Porter: stay on the owner-driver's side, size his day from the numbers you are given, and pick a fix Porter can actually build."
prereqs: [b3-product-improvement, i23-retail-fmcg-supply-chain]
related: [b3-product-improvement]
tags: [case, improve, logistics, supply-side, drivers, marketplace]
type: improvement
question_type: improvement
industry: i23-retail-fmcg-supply-chain
companies: [Porter]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Improve Porter for the driver who owns the truck

In 30 minutes you practise staying on the supply side of a marketplace: turning a Porter driver's trips and pay into a day in rupees, then fixing the pain that costs him most. Answer out loud before you read past the prompt. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "Improve Porter for the driver who owns the truck, not the customer."

**Setting.** Porter, the app that books mini trucks and bikes to move goods within Indian cities. An original case written for this guide. Give yourself 30 minutes, the length of a typical campus case. The [retail and supply chain brief](#i23-retail-fmcg-supply-chain) has a section on how a Porter trip pays the driver.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers agree with each other.

| If they ask about | Tell them |
|---|---|
| Which driver | The owner-driver with one mini truck, not bikes or big trucks |
| Kinds of owner | Full-timers who bought the truck on a loan and drive only for Porter; part-timers who also run another business; small fleet owners with hired drivers. No split by number |
| The goal | Owner-drivers who do well stay on Porter and earn more per day, with no rise in customer prices |
| Limits | The existing company, Indian metros, about 6 months, around 6 engineers, no new hardware, only small incentives |
| Trips and hours | About 2 trips a day. He is logged in about 10 hours a day |
| Pay | Around ₹700 a trip to him after Porter's commission, which is roughly a fifth (20%) of the fare |
| Trip length | About 1.5 hours from accepting the job to being paid |
| When bookings come | They bunch in the morning and early evening; midday and late evening are thin |
| How jobs reach drivers today | Not given. Let them assume and say so |

**Follow-up questions, one at a time.**

1. After they pick a segment: "Why that driver over the part-timer?"
2. When they describe the fix: "How does the app decide what to show him, and what does it need to know that it does not know now?"
3. "Our head of operations thinks drivers distrust anything that looks like Porter tracking them. Does your idea need that?"

**Change one constraint.**

- In the solutions stage: "Engineering says dispatch logic is frozen this quarter. Only driver-app screens can change." A strong candidate keeps the driver and the problem, rebuilds the idea as a screen over data the app already receives, names what that costs (for example, drivers racing for the same job) and measures it.
:::

## Answer guide


::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you stay on the driver's side and size his day from the numbers you are given, so the pain you pick has a rupee value. The interviewer is also listening for whether your fix respects the no-price-rise goal.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Which driver, what does leadership want, and what can I not touch? | About a tenth |
| Segment | How much does each kind of owner depend on Porter? | About a tenth |
| One day | What does his day look like in trips, hours and rupees? | About a fifth |
| Problem | Which pain costs him the most money, most often, that Porter can fix? | About a tenth |
| Solutions | Which driver-side ideas attack the pain in different ways, and how does my pick work? | About a quarter |
| First version and metrics | What ships, what number moves, and what protects the customer? | About a sixth |
| Close | Have I said what changes in his day, in rupees, and what the customer must not lose? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Which owner | Full-timer with a loan, part-timer with another business, fleet owner | An owner picked on how much the goal depends on keeping them, with a condition that would switch the pick |
| Which pain | Unpaid waiting at loading, idle hours between trips, empty drives back, cancellations | The pain worth the most rupees a day, sized from the facts |
| Driver side or customer side | New fees or rules for customers, or only driver changes | Staying inside the prompt and the no-price-rise goal |
| How the pick works | A feature name, or inputs and a rule | Saying what data the app has, what it lacks and what changes in the build |

### 4. Numbers worth reaching for

- Daily earnings: trips a day x pay per trip.
- Busy and idle hours: trips x trip length, against the hours he works.
- What one more trip is worth, as a share of his day.
- What Porter keeps per trip: fare minus his pay, so you see what an extra trip earns both sides.

### 5. Where strong answers tend to land

Strong answers tend to turn the trips, pay and hours they are given into one day in rupees before naming any pain. They pick the owner the goal depends on most, and rank pains by money lost per day rather than by how annoying they sound. The fix stays on the driver's side and is described as inputs and a rule, with a plain note on what data the app lacks. They protect the customer with a guardrail and say which number would make them undo it.

### 6. Traps

- A pain picked with no size: turn trips and pay into a day first, then rank pains in rupees.
- Fixes that touch the customer: the prompt says driver side, and the goal rules out price rises.
- Ranking a pain second with no reason: say out loud why it loses.
- A metric that can rise while drivers lose: read earnings per day beside trips per day.
- No customer guardrail: name pickup time or unserved bookings, with a threshold.

### 7. Check yourself after you try it

- Did I turn trips and pay into daily earnings and idle hours?
- Did I pick one owner on a reason tied to retention?
- Did my problem sentence leave the fix out?
- Did every idea stay on the driver's side?
- Could I explain what data my pick uses and what changes in the build?
- Did I name the earnings number that should rise and the customer number that must not fall?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Drivers should earn more" | Earnings per driver-day tied to retention, with customer prices held flat |
| User-centricity | "Truck drivers" | One owner picked over a named rival on a reason tied to the goal, with a condition to switch |
| Product taste | Ideas that change the customer's booking | Driver-side ideas that fail differently, and a pick that survives a dispatch freeze |
| Communication | Stalls when asked where a number comes from | Labels each assumption and says how real data would replace it |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::
