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

"Engagement" is one of those goals everyone nods at and nobody defines. Here you'll turn it into a behaviour you can design for and test. The case takes 45 minutes, plus about 10 to score, so answer out loud for 35 to 40 minutes before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Amazon is redesigning its notifications for the order flow, from the moment you place an order to the moment it reaches your doorstep. The aim is engagement. How would you approach it?"

**Setting.** Amazon, the online marketplace. This is an original case written for the guide. Take 45 minutes, the length of a typical big-tech product case. For how orders move from seller to door, read the [E-commerce and marketplaces brief](#i03-ecommerce-marketplaces).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case; none is Amazon data. The candidate picks the market.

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

- After the pick: "Third-party couriers give you only 2 scans per shipment." A strong candidate admits they can't be confident on those routes. They keep only the messages the data can back and move courier integration into a later phase.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

People can tap a message a lot and still not buy again. The interviewer wants to see whether you define engagement by what customers do, and whether your notification takes away a doubt instead of adding one more ping.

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

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| What engagement means | Opens and clicks, or customers ordering again | You picked something customers do, and kept clicks only as a diagnostic |
| How to split users | By spend or order frequency, or by what they need from the wait | You grouped them by what they need from the wait, and picked one on a stated criterion |
| Where on the tracking or the date | Show where the parcel is, or say whether the date still holds | You have a view on what the customer is really asking, and you checked it against what the data can promise |
| More messages or fewer | Add updates at every step, or speak only when something changes | You have a rule for when a message is worth sending, and a guardrail for the group you didn't pick |

### 4. Numbers worth reaching for

- The ceiling for any fix aimed at late orders: contacts per 100 orders x the share that come from late orders. The test tells you how much of it you win.
- Test size per arm: start from the baseline contact rate and the smallest drop worth acting on, then divide by eligible orders a day to get the days needed.
- How long the test runs: enrolment, plus delivery time, plus the window in which contacts arrive.

### 5. Where strong answers tend to land

Strong answers tend to tie engagement to a behaviour before designing anything, and then group customers by what they need from the wait, because spend won't tell you that. They settle on a group whose worry today's messages leave open, and say why. Every message they propose is checked against what the data can back, and any prediction is tested on past orders before a customer sees it. They read a fast metric first and a slower one from a longer holdout, and they don't count opens as success.

### 6. Traps

- Clicks or open rate as success: the best status message may need no click at all, so treat clicks as a diagnostic.
- Designing for the biggest group by default: ask whom today's messages fail, and protect everyone else with a guardrail.
- Reaching for a live location feed first: ask what the customer is actually worried about before choosing what to show.
- A warning that turns out wrong: people stop trusting false alarms, so say how you check the prediction before launch.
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

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "More notifications mean more engagement" | Repeat orders and a channel customers keep open, plus the cost of status contacts |
| User-centricity | Segments by order value | Needs-based groups, and one customer described by the moment the wait goes wrong |
| Product taste | A trivia line in each message to lift opens | A clear rule for when to send, the logic behind it, a list of what was dropped and a roadmap with gates |
| Metrics | A 20% lift with no working | A fast metric and a slow one, each with a reason, a target worked out from stated inputs and a sized test |
| Communication | Long answers that defend the plan under every push | Short answers, and a pushback becomes something to test |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
