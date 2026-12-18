---
id: amazon-order-notifications
slug: amazon-order-notifications
title: "Redesign Amazon's order notifications to bring customers back"
section: practise
group: cases
order: 36
minutes: 45
level: case
status: draft
as_of: 2026-12-17
summary: "An Amazon improvement case: redesign the messages a customer gets between placing an order and receiving it, with engagement as the aim."
prereqs: [b3-product-improvement, b6-metrics, i03-ecommerce-marketplaces]
related: [b3-product-improvement, b6-metrics]
tags: [case, ecommerce, notifications, delivery, retention, experiment]
type: improvement
question_type: improvement
industry: i03-ecommerce-marketplaces
companies: [Amazon]
difficulty: 3
round_length: big-tech 45
source: original
answer_status: none
---

# Redesign Amazon's order notifications to bring customers back

After this case you can turn a fuzzy aim like engagement into a behaviour you design and test for, in 45 minutes plus about 10 to score. Answer out loud for 35 to 40 minutes before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "Amazon is redesigning its notifications for the order flow, from the moment you place an order to the moment it reaches your doorstep. The aim is engagement. How would you approach it?"

**Setting.** Amazon, the online marketplace. An original case written for this guide. Give yourself 45 minutes, the length of a typical big-tech product case. The [E-commerce and marketplaces brief](#i03-ecommerce-marketplaces) covers how orders move from seller to door.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case; none is Amazon data. The candidate picks the market.

| If they ask about | Tell them |
|---|---|
| Which notifications | Every way Amazon tells a customer about an order: push, text message (SMS), WhatsApp, email, the in-app status. Push is where they have the most room |
| What engagement means | Whether customers keep coming back to order, over the long run. Notifications are a means, not the goal |
| What exists today | Order confirmed, shipped, out for delivery, delivered, and a delay message when an order slips. A tracking page with the full timeline. Push where enabled, SMS or email otherwise. Every customer gets the same format for the same event |
| Data | Full scan data on Amazon's own delivery network. Thin on third-party couriers, a few scans per shipment. Customer-level cuts (order count, support contacts, app use) on request |
| Time and budget | 24 months. Budget is not a constraint, so platform work is allowed if it is sequenced |
| Baselines, for the group they pick | 14 delivery-status contacts (calls and chats asking where the order is) per 100 orders; 28% place another order within 90 days; 20,000 eligible orders a day |
| Late orders | About 10% of orders run late or at risk, and they produce 40% of the status contacts |

**Follow-up questions, one at a time.**

1. After the goal: "Isn't a notification redesign a small lever for repeat purchase? Notifications don't create demand."
2. After the pick: "Why not the customers who reorder by habit? They are most of your volume."
3. After an alert idea: "Your support lead says a warning that an order is late will make people call more, not less. What do you do?"

**Change one constraint.**

- After the pick: "Third-party couriers give you only 2 scans per shipment." A strong candidate stops claiming confidence on those routes, keeps only the messages the data can back and moves courier integration into a later phase.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you define engagement as customer behaviour, not message clicks, and design a notification that earns its place by removing doubt rather than adding pings.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and scope | Which channels, which market, and what does engagement mean here? | About a tenth |
| Goal | What behaviour do I want, and why does the wait after paying matter to it? | About a tenth |
| Users | Who needs something different from these messages, and whom do I pick? | About a seventh |
| Journey and problems | What does the wait feel like, day by day, and what is the real worry? | About a seventh |
| Solutions and first version | Which ideas answer that worry, how does the pick decide what to send, and what is cut? | About a fifth |
| Roadmap | How does a small first version grow over the time I have, with a gate at each step? | About a twentieth |
| Metrics and test | What moves only if the worry is fixed, and how do I size the test? | About a sixth |
| Close | If the head of delivery experience asked what ships first and how I would know it worked, what do I say in two sentences? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| What engagement means | Opens and clicks, or customers ordering again | Customer behaviour, with clicks kept as a diagnostic only |
| How to cut users | By spend or order frequency, or by what they need from the wait | Groups cut by what they need from the wait, with the pick made on a stated criterion |
| Where on the tracking or the date | Show where the parcel is, or say whether the date still holds | A view on what question the customer is really asking, checked against what the data can promise |
| More messages or fewer | Add updates at every step, or speak only when something changes | A rule for when a message earns its send, and a guardrail for the group you did not pick |

### 4. Numbers worth reaching for

- The ceiling for any fix aimed at late orders: contacts per 100 orders x the share that come from late orders. The test tells you how much of it you win.
- Test size per arm: from the baseline contact rate and the smallest drop worth acting on, then divide by eligible orders a day for the days needed.
- How long the test runs: enrolment, plus delivery time, plus the window in which contacts arrive.

### 5. Where strong answers tend to land

Strong answers tend to pin engagement to a behaviour before designing anything, then group customers by what they need from the wait rather than by spend. They settle on a group whose worry today's messages leave open, and say why. They check every proposed message against whether the data can back it, and test any prediction on past orders before a customer sees it. They read a fast metric first and a slow one from a longer holdout, and refuse to count opens as success.

### 6. Traps

- Clicks or open rate as success: a status message that needs no click may be the best one. Say clicks are a diagnostic.
- Designing for the biggest group by default: ask whom today's messages fail, and protect the rest with a guardrail.
- Reaching for a live location feed first: ask what the customer is actually worried about before choosing what to show.
- A warning that is wrong: false alarms spend trust. Say how you check the prediction before launch.
- Content added to lift opens: it turns a status message into marketing and invites opt-outs.

### 7. Check yourself after you try it

- Did I define engagement in the first minutes, as behaviour?
- Did I segment by need and pick one group on stated criteria?
- Did my problem sentence describe a worry, with no feature in it?
- Did I explain how the system decides an order is at risk?
- Did my roadmap have a gate between each phase?
- Did I derive a target and size the test from stated inputs?
- Did I name a guardrail for the customers I did not pick?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "More notifications mean more engagement" | Repeat orders and a channel customers keep open, plus the cost of status contacts |
| User-centricity | Segments by order value | Needs-based groups, and one customer described by the moment the wait goes wrong |
| Product taste | A trivia line in each message to lift opens | A clear rule for when to send, the logic behind it, a cut list and a roadmap with gates |
| Metrics | A 20% lift with no working | A fast metric and a slow one, each with a reason, a target worked out from stated inputs and a sized test |
| Communication | Long answers that defend the plan under every push | Short answers, and turns a pushback into something to test rather than defend |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::
