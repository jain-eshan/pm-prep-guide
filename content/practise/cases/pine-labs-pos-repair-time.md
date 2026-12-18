---
id: pine-labs-pos-repair-time
slug: pine-labs-pos-repair-time
title: "Cut the time it takes to get a merchant's card machine working again"
section: practise
group: cases
order: 30
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A payments improvement case set at Pine Labs: find where the time goes between a dead card machine and a working one, then design the fix that removes the longest wait."
prereqs: [b3-product-improvement, b8-rca, i01-payments-upi]
related: [b3-product-improvement, b8-rca]
tags: [case, improve, payments, pos, merchant-support, field-ops]
type: improvement
question_type: improvement
industry: i01-payments-upi
companies: [Pine Labs]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Cut the time it takes to get a merchant's card machine working again

When a shop's card machine dies, the owner starts losing sales while a ticket waits somewhere. You'll practise finding where the time goes between a dead machine and a working one, and designing against the longest wait. Give it 30 minutes, and answer out loud before you read past the prompt. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Merchants say it takes too long to get their POS machine connection fixed. How would you bring the turnaround time down?"

**Setting.** Pine Labs, which runs point-of-sale (POS) machines for shops across India, taking cards and UPI (Unified Payments Interface) payments. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. For merchant payments, read the [Payments and UPI brief](#i01-payments-upi).

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, and only with a reason. Every number is invented for this case and is not Pine Labs data; only the line on today's support channels is real. Anything not here: "I do not have that in front of me. What would you expect?"

| If they ask about | Tell them |
|---|---|
| What "connection" and "turnaround" mean | The time from the merchant's first complaint to a machine that takes a payment again |
| Which merchants | Mostly small and mid retail: kirana, pharmacy, restaurants, with a long tail in Tier 2 and 3 towns |
| Which machines | Most merchants use the SIM variant; WiFi models are a minority |
| Turnaround today | About 2 days from complaint to a working machine, with a tail of 5 days or more outside metros |
| Where the time sits | About 60% of elapsed time is waiting for a field visit |
| What needs a visit | About 50% of cases could be fixed remotely, about 33% truly need a visit, and the other 17% are SIM or hardware swaps |
| Repeat visits | About 20% of cases need a second visit |
| Volume and cost | About 30,000 fault cases a month. A field visit costs Pine Labs about ₹600 |
| What downtime costs | The merchant falls back to cash or a UPI QR, so some sales leak and some customers leave |
| Support today | A WhatsApp bot, email, chat and phone, plus the Pine Labs One app for self-service[^1] |

**Follow-up questions, one at a time.**

1. Before any solution: "Where do you think most of the time goes, and how would you check?"
2. After they pick: "Pine Labs already has a WhatsApp bot and an app. What is different in yours?"
3. On metrics: "Time to close falls by half, but the machines are still failing. How is that possible?"

**Change one constraint.**

- In the solutions stage: "Engineering has two people for six weeks. What is the smallest version?" A strong candidate keeps the part that decides early which cases need a visit, and drops channels, regions and error types until it fits.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Can you split the delay into stages and find the longest wait before you design anything? The interviewer wants a fix that follows from your own diagnosis.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | When does the clock start and stop, and which machines and merchants? | About a tenth |
| Goal and merchant | What am I improving, and which merchant do I build for first? | About a tenth |
| Where the time goes | What are the steps from a dead machine to a working one, and which is longest? | About a fifth |
| Problem | Can I say why it takes this long in one sentence with no fix in it? | About a tenth |
| Solutions | Which ideas attack the longest wait in different ways, and which goes in the first version? | About a fifth |
| Mechanism | When a merchant reports a fault, what does the system know and do in the next minute? | About a tenth |
| Metrics and risks | What number proves machines work again sooner, and what tells me faults are just coming back? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| What the clock measures | Ticket closed, or the first successful payment | Your stop point proves the machine works, which a closed ticket doesn't |
| Which merchant first | Chains, high-footfall shops, or single-machine shops in small towns | This group waits longest and can't fix it alone, and you gave that as your reason |
| Where to cut time | Faster visits, or fewer visits | You went for the stage that takes most of the time, and sized it before you picked |
| What is new | A nicer front door, or what sits behind it | You said plainly how it differs from the bot and app that exist today |

### 4. Numbers worth reaching for

- Waiting time you can remove: the share of elapsed time a stage takes x the share of cases that did not need that stage.
- Visits and money saved: cases a month x share fixable remotely, plus repeat visits avoided, x the cost of a visit.
- Your North Star: median and slow-tail time from complaint to first successful payment, before and after.

### 5. Where strong answers tend to land

Strong answers tend to follow the journey from a dead machine to a working one and size each wait before picking a fix, then go after the stage that takes most of the time. They ask whether every case needs the same path. They check their idea against the bot and app merchants already have, and say what is new behind them. They stop the clock only when a payment goes through. They pick a first merchant by how long that merchant waits and what they lose while down, and they don't just add more people.

### 6. Traps

- A solution in the first minute: go through the journey and find the longest wait first.
- Every fault treated the same: separate what can be fixed remotely from what needs a visit.
- Ignoring what exists: say how yours differs from the current bot and app.
- A metric that closes tickets: measure time to a working machine, with repeat faults as a guardrail.
- Forgetting the offline machine: how does the merchant report a fault when the machine has no network?

### 7. Check yourself after you try it

- Did I define when the clock starts and stops?
- Did I pick one merchant on a stated reason?
- Did I map the steps and find the longest wait before any idea?
- Did my problem sentence leave the fix out?
- Did my pick follow from where the time goes, or from the channel I liked first?
- Did my metric stop the clock at a working machine, and catch faults that come back?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Faster support makes merchants happy" | Ties the goal to sales the merchant loses while down and to field cost per case |
| User-centricity | "Small merchants" | One merchant described by what they cannot do while the machine is down, and why they wait longest |
| Product taste | An in-app flow and a phone bot, chosen in minute one | Ideas that attack the delay in different ways, a pick that follows from where the time goes, and clear choices about what to drop |
| Prototyping | "The bot will figure it out" | The next minute after a report, step by step, including the machine that is offline |
| Communication | Defends the first idea for the whole case | Updates when a fact does not fit, and ends on the number that would make them undo the fix |

::: sources
Built on:
- An original prompt with invented case data
Cited: 1 web source, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
:::

[^1]: Pine Labs support channels, [pinelabs.com](https://www.pinelabs.com/products/pos-card-machine)
