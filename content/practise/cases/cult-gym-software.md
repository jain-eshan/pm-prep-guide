---
id: cult-gym-software
slug: cult-gym-software
title: "Turn Cult's internal gym software into a product for outside gyms"
section: practise
group: cases
order: 27
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A design and go-to-market case set at Cult: turn software built for Cult's own centres into a product that outside gyms will buy."
prereqs: [b2-product-design, b10-gtm, i19-healthcare-pharma]
related: [b2-product-design, b10-gtm]
tags: [case, design, b2b, saas, fitness, gtm, pricing]
type: design
question_type: design
industry: i19-healthcare-pharma
companies: [Cult, Darwinbox]
difficulty: 3
round_length: campus 30
source: casebook
answer_status: none
---

# Turn Cult's internal gym software into a product for outside gyms

After this case you can turn an internal tool into a product another business will pay for, from the first customer to the price, in 30 minutes plus about 10 to score. Answer out loud before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "You are a PM at Cult. Cult built software to run its own centres. Build a gym management product from it, end to end, and sell it to gyms outside Cult."

**Setting.** Set at Cult; reported as a PM interview question at Darwinbox.[^1] Give yourself 30 minutes, the length of a typical campus case. The [Healthcare brief](#i19-healthcare-pharma) covers Cult.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. The case facts below are invented and are not a description of Cult's real tools; only the recent news row is real. After about three clarifiers, say "Assume what you think is reasonable and go ahead."

| If they ask about | Tell them |
|---|---|
| What the internal software does | Memberships, class and slot booking, trainer scheduling, check-in and attendance, payments and renewals, and a trainer app |
| Who uses it | Cult's own centres and its franchise partners. Nobody outside the Cult network |
| Can it serve a second customer | No. It was built for Cult's centres only |
| What "end to end" means | "Your call. Scope it and tell me what you left out" |
| The goal | "Pick the one you think is right." If pressed twice: a new revenue line that also keeps gyms and members close to Cult |
| Team and time | 5 people, one quarter to a first version. India first |
| The customers | Independent gyms and small chains. A typical one: 300 to 800 members, one to three locations, owner run, 2 people at the front desk |
| Membership fee | About ₹2,000 a month |
| What gyms use today | Mostly spreadsheets, a paper register or a cheap tool. Global and Indian gym software exists |
| What they will pay | "Owners pay for something that brings in or saves real money, not for something that only organises" |
| Conflict and data | Some outside gyms compete with Cult centres nearby. A gym's member data belongs to that gym |
| Recent news (only if they ask about the market) | Cult's draft initial public offering (IPO) filing, reported on 7 Jul 2026, gave 708 centres at 31 March 2026,[^2] of which 288 were franchise and 202 marketplace gyms.[^3] Do not mark anyone down for not knowing it |

**Follow-up questions, one at a time.**

1. On the solution: "You can ship only one module. Which, and why?"
2. On the pick: "Global products already do this and many gyms use free tools. Why would an owner pay Cult?"
3. On go-to-market: "An outside gym two kilometres from one of our centres just signed up. How do you handle that?"

**Change one constraint.**

- In the solution stage: "Engineering says the internal software cannot serve a second customer without redoing how it stores data. Does your pick survive?" A strong candidate treats the rebuild as the cost of entry, shrinks the first version to fit five people and a quarter, and may start with gyms already in the Cult network while the rebuild lands.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you see that turning an internal tool into a product is mostly the work of setup, configuration and support, and whether you pick one kind of gym and price against money the owner can see.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and scope | What does the tool do today, who uses it, and what does "end to end" leave out? | About a tenth |
| Goal and customer | What does Cult want, and which kind of outside gym do I start with? | About a sixth |
| Problems | What goes wrong in that owner's month, and which pain costs most? | About a sixth |
| Solution and scope | Which ideas fix that pain, which one first, and what I reuse versus rebuild? | About a quarter |
| Go to market and price | Who are the first customers, how do I reach them, and what do I charge? | About a sixth |
| Metrics, risks, close | What says it worked, what stops it, and what do I tell Cult's business head in two sentences? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Ship as is, or rebuild | Sell the internal stack, or productise a small core | Saying what a second customer needs that Cult's own centres never did |
| Which gym first | Single owner-run gyms, class studios, small chains, or Cult's own partners | A criterion tied to the goal and to what Cult has that a software company does not |
| What to charge | Copy global gym software prices, or price against the gym's own money | A price checked against what the gym collects in fees each month |
| Channel conflict | Ignore it, or set a rule | A stated rule for gyms near Cult centres and for using their members' data |

### 4. Numbers worth reaching for

- A gym's monthly fee income: members x monthly fee. Your price as a share of it.
- Money the product recovers: members whose renewal slips each month x the fee.
- Team capacity: five people x one quarter, set against what the first version needs to rebuild.

### 5. Where strong answers tend to land

Strong answers tend to ask what the internal tool was built for before promising it to anyone else, and say what a second customer needs that Cult never did. They pick one kind of gym on a criterion tied to what Cult has that a software company does not. They walk a new gym through its first day, and they price against money the owner can see. They set a rule for gyms that compete with Cult before anyone asks, and refuse to ship the whole internal stack.

### 6. Traps

- Assuming the tool can be sold as is: ask who uses it and what a second customer needs.
- Treating the member as the customer: the buyer is the gym owner.
- Listing every feature: name the module an owner would miss first, and cut the rest.
- Forgetting day one: say how a gym imports its members and takes its first payment.
- A North Star of signups: count gyms that pay and keep using it.

### 7. Check yourself after you try it

- Did I ask what the internal tool does and who uses it before designing?
- Did I scope "end to end" and say what was out?
- Did I pick one kind of gym on a criterion tied to Cult's edge?
- Did I say what I reuse and what I rebuild?
- Did I check my price against the gym's fee income?
- Did I handle gyms near Cult centres and whose member data it is?
:::

## Score yourself

This is a product sense case with a go-to-market half. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Sell software for a new revenue stream" | A goal for Cult, a price set against the gym's own money, and a rule for channel conflict |
| User-centricity | "Small, medium and large gyms" | Gyms cut by how they run today, one picked on a criterion, owner and member kept apart |
| Product taste | The internal tool's full feature list | Ideas that differ in how they work, a first version sized to the team and the quarter, and sharp cuts |
| Prototyping | "The owner logs in and sets it up" | Day one step by step: import, plans, payment collection, messy data handled |
| Communication | Changes the customer midway without saying so | Signposts each stage, holds the pick when the constraint changes, and closes with the answer first |

::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2026, p.74
[^2]: Cult's draft IPO filing, [businesstoday.in](https://www.businesstoday.in/amp/markets/ipo-corner/story/cultfit-files-drhp-with-sebi-for-to-launch-its-ipo-check-details-541506-2026-07-07)
[^3]: Cult's network mix, [businessindia.co](https://businessindia.co/magazine/corporate-report/cultfit-expands-beyond-traditional-workouts)
