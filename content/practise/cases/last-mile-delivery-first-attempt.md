---
id: last-mile-delivery-first-attempt
slug: last-mile-delivery-first-attempt
title: "Design a product to improve last-mile delivery"
section: practise
group: cases
order: 13
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A design case at an Indian logistics startup: decide whose delivery experience to improve, find why first attempts fail, and design a fix that ships in three months."
prereqs: [b2-product-design, i03-ecommerce-marketplaces]
related: [b2-product-design]
tags: [case, logistics, last-mile, delivery, design]
type: design
question_type: design
industry: i03-ecommerce-marketplaces
companies: []
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Design a product to improve last-mile delivery

"Improve last-mile delivery" could mean the seller, the rider or the person waiting at home. You'll practise turning it into one user, one cause of failed deliveries and one fix that ships in three months. It takes 30 minutes. Read the prompt, close the page and answer out loud for 25 minutes before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "You are a product manager at a logistics startup in India. Design a product to improve last-mile delivery."

**Setting.** Company: a fictional Indian logistics startup. Last mile is the leg from the local hub to the door, where every missed parcel means a second trip or a return to the seller. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. For the economics of a parcel network, read the [E-commerce and marketplaces brief](#i03-ecommerce-marketplaces).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up.

| If they ask about | Tell them |
|---|---|
| Who delivers | Our own employees, on our own vehicles |
| Sellers and cities | All kinds of sellers, shipping across India. Focus on metros and Tier 2 cities |
| Whose experience | The person receiving the parcel |
| Time and budget | 3 months to launch. Budget is fine |
| First-attempt success | About 85% of parcels are delivered on the first attempt |
| Why first attempts fail | About two thirds (67%) of failures are on the receiver's side: not home, unreachable, wrong pin code |
| Cost of a second attempt | About the same as the first trip |
| Anything else | "I do not have that. What would you expect?" |

**Follow-up questions, one at a time.**

1. After they pick a segment: "Why not start with gated buildings, if guards are the real blocker?"
2. "Isn't this the seller's problem? They should capture better numbers and addresses at checkout."
3. "Walk me through how it works, from 'out for delivery' to the doorstep."

**Change one constraint.**

- During solutions: "Rider app changes are frozen for the next two months. What do you do?" A strong candidate moves the logic off the rider app, for example messages sent from the back end and route sheets at each hub, and keeps the pilot date.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Whose experience are you improving? The interviewer wants that settled before any idea. After that they check whether your segment, your problem and your fix all follow from the same cause of failure.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Who delivers, for which sellers, and whose experience am I improving? | About a tenth |
| Goal and baseline | Which number captures a better receiving experience, and where is it today? | About a tenth |
| Users | Which receivers differ in whether someone can take the parcel at the door? | About a sixth |
| Problem | Along the receiving journey, which pain happens most and causes the failures? | About a sixth |
| Solutions | Which ideas act on different causes of a failed attempt, which one wins, and what is in version one? | About a quarter |
| Metrics and risks | What number says it worked, what must not get worse, and what stops it? | About a sixth |
| Close | What would I tell the head of operations to pilot on Monday, and what would make me pull it? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Whose experience | The seller who books, or the person receiving | You settled it with one question, and you know it changes every later step |
| How to segment | Age, income, city, or whether anyone can accept the parcel | You split on one behaviour that ties to why deliveries fail |
| Which fix | A message to the receiver, live tracking, lockers or pickup points | It acts on the cause and ships in three months on what exists |
| Who owns the problem | Push it to sellers' checkout, or fix it at delivery | You fix what you control, and say what you don't |

### 4. Numbers worth reaching for

- Receiver-side failures: share failing on the first attempt x share of those on the receiver's side.
- Lift from a fix: receiver-side failures x share of them your fix prevents, in points of first-attempt success.
- Cost saved: failed first attempts avoided x one extra trip each, since the kit prices a second attempt at the cost of the first.

### 5. Where strong answers tend to land

Strong answers tend to ask early whose experience matters, and they anchor on a number the receiver feels and the business pays for. They group receivers by the cause of failure the kit gives, because who those people are won't explain a missed parcel, and they say why the group they leave out can wait. Their fix runs on systems that exist today, with a fallback for when it doesn't reach the receiver. They protect rider productivity as carefully as they chase the lift.

### 6. Traps

- Solving for the seller by default: ask whose experience matters before you pick a user.
- Segments by demographics: split by whether someone can take the parcel, because that ties to failure.
- Three versions of one idea: a live map, an alert and a status page all tell the receiver the same thing. Spread ideas across the receiver, the rider and the place of handover.
- A fix that informs but changes nothing: tracking says the rider is coming but makes nobody available.
- No guardrail: name what must not get worse, such as stops per rider or cost per delivery.

### 7. Check yourself after you try it

- Did I ask whose experience to improve before naming a user?
- Did I set a baseline number for the goal?
- Did my segment, problem and fix trace to the same cause?
- Were my ideas more than three ways of showing a delivery status?
- Did I explain how the fix works step by step, with a fallback?
- Did I say how much rider productivity I would give up for the lift, and the point at which I would pull the fix?
:::

## Score yourself

This is a product design case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Practise whatever scored lowest next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Customers will be happier" | Ties the receiver's experience to the cost of a second trip and a return to the seller |
| User-centricity | "Working professionals", with no reason | A receiver group defined by a behaviour tied to failed attempts, with the reason it comes first |
| Product taste | Three tracking features | Ideas aimed at different causes of failure, one picked, with a clear line on what version one leaves out |
| Communication | Re-argues the pick under every push | Keeps the pick on the stated criterion and changes the build when the app is frozen |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
