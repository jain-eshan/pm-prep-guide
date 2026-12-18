---
id: airbnb-physical-product
slug: airbnb-physical-product
title: "Design a physical product for Airbnb"
section: practise
group: cases
order: 7
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "An Airbnb design case reported at Google: design a branded object people can hold, and decide who it is for and what it fixes."
prereqs: [b2-product-design, i20-travel-hospitality]
related: [b2-product-design]
tags: [case, travel, hosts, hardware, physical-product, marketplace]
type: design
question_type: design
industry: i20-travel-hospitality
companies: [Airbnb, Google]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Design a physical product for Airbnb

After this case you can design a product that has to be built, shipped and repaired, not only coded, in 30 minutes plus about 10 to score. Answer out loud before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "Design a physical product for Airbnb."

**Setting.** Airbnb, the home-stay marketplace. Reported on Aced by candidates at Google.[^1] Give yourself 30 minutes, the length of a typical campus case. The [Travel and hospitality brief](#i20-travel-hospitality) covers how stays are booked and run.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it with a reason. The nights booked and the cancellation rate are real.[^2] Every other number is invented for this case. Most candidates jump to a smart lock; a strong one first asks who the product is for and what an object can do that the app cannot.

| If they ask about | Tell them |
|---|---|
| Role and scope | They are the PM. The product carries the Airbnb brand and ships to hosts or guests, their choice. Airbnb has never shipped its own hardware |
| The goal | Stays that end well, for the guest and for the host. They pick how to measure it |
| Constraints | 12 months, 8 people plus a contract manufacturer, a budget of a few million dollars, 1 or 2 launch markets of their choice |
| Scale | About 155M nights and seats booked in the latest quarter, roughly 1.7M a day |
| Problems at a stay | About 10% of stays have an arrival or access problem. A solo host spends about 2 hours turning a home over between stays |
| Host earnings | A typical one-home host earns about $100 a night, and a stay lasts about 3 nights |
| Check-in ratings | "I do not have that in front of me. Assume most stays rate check-in well." No figure |
| Anything else | "What would you expect, and why?" or "Pick the one you think matters most" |
| Recent news (only if they ask about the market) | On 6 Nov 2026 Airbnb's cancellation rate for Q3 2026 was reported at about 19%, up from about 16% a year earlier.[^2] Do not mark anyone down for not knowing it |

**Follow-up questions, one at a time.**

1. In problems, while they are fluent: "Hold on. Why would a host pay for this?"
2. After the pick: "Which of the problems on your list does that fix?"
3. In solutions: "Walk me through how this gets from the factory to the host's door, what it does when nobody has internet, and who pays if it breaks."

**Change one constraint.**

- After the pick: "The chief financial officer says Airbnb will not subsidise any hardware. The host or the guest pays the full price, or it does not ship." A strong candidate changes the price or the build and keeps the user, rather than defending the same plan.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you pick a user and a problem before you pick a gadget, and whether you treat hardware as hardware: made, certified, shipped, powered, returned.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and plan | Has Airbnb shipped hardware, who is it for, and what is the goal? | About a tenth |
| Goal | What does "stays that end well" mean in a way a metric can catch? | About a fifteenth |
| Users | Host or guest, and which kind of host? | About a seventh |
| Problems | Along the stay, where does the handoff between host, guest and home break? | About a sixth |
| Solutions and first version | Which objects would fix that moment, and what does version one leave out? | About a quarter |
| Metrics and risks | What number matches my goal, what makes me pause, and what could hurt a guest? | About a sixth |
| Close | If Airbnb's head of hosting asked what ships first and to whom, what do I say in two sentences? | About a thirtieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Who it is for | Guests, hosts with many listings, or the host with one home | A user picked on a stated criterion, with a pain an object fixes better than the app |
| Which moment | Arrival, the stay itself, or turnover after check-out | A moment that happens on every stay and that you can name the failure of |
| How deep to go | Replace the door lock, add something beside it, or add a camera or sensor | A stated view on what the user must install or get permission for, and what a guest would accept |
| Who pays | Airbnb subsidises it, the host buys it, or the guest pays | A price the user would accept, with the payback they would see |

### 4. Numbers worth reaching for

- Stays a day with the problem you chose: nights booked a day x the share of stays with that problem.
- Host payback: unit price divided by what the host gains per stay, from hours saved or nights earned.
- A stop number: returns as a share of units shipped, and support contacts per stay against the stays without the product.

### 5. Where strong answers tend to land

Strong answers tend to pick a user on a stated criterion rather than the biggest group, and they walk one stay from booking to check-out to find the handoff that fails often enough to matter. They test each idea against what hardware demands: setup, power, the internet dropping and returns. They refuse to put anything in a home that a guest would not want watching them, and they do not claim the object fixes problems it never touches.

### 6. Traps

- Jumping to a smart lock: ask what exists and who it is for first.
- Designing for "travellers": pick one group with a stated reason.
- Treating hardware like an app: cover certification, shipping, batteries, offline failure and returns.
- A metric that does not match the goal: units sold is not "stays that end well".
- Starting over when a constraint changes: say what survives and change only what must.

### 7. Check yourself after you try it

- Did I ask what Airbnb has already shipped before ideas?
- Did I pick one user on a criterion tied to the goal?
- Did my problem sentence leave the fix out?
- Did my ideas differ in how they work, not only in features?
- Did I answer how it is made, how it works offline and who pays when it breaks?
- Did my main metric count stays that ended well rather than units sold?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "A branded gadget builds loyalty" | Ties the product to hosts staying on the platform and taking more bookings, and says who pays |
| User-centricity | "Travellers who want convenience" | One user picked on a stated criterion, with the exact moment the problem bites |
| Product taste | A smart lock, a smarter lock and a lock with a camera | Ideas that work in different ways, a pick defended on what the user must do to set it up, a short cut list |
| Execution | "Engineering will figure out the hardware" | Factory, certification, offline behaviour, warranty and returns, in order |
| Communication | Re-argues the pick when the constraint changes | Adjusts to the new constraint without starting over, and closes answer first |

::: sources
Built on:
- Aced question bank
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::

[^1]: Aced question 4009, [aced.io](https://www.aced.io/questions/4009)
[^2]: RentalScaleUp, 6 November 2026, [Airbnb Q3 2026 earnings](https://www.rentalscaleup.com/airbnb-q3-2026-earnings/)
