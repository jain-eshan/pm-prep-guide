---
id: supertails-first-90-days-puppy
slug: supertails-first-90-days-puppy
title: "Design the first 90 days for a Tier 2 puppy parent"
section: practise
group: cases
order: 22
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A Supertails design case: keep first-time puppy owners in a Tier 2 city buying through their first 90 days, holding one chain from goal to user to problem to metric."
prereqs: [b2-product-design, i03-ecommerce-marketplaces]
related: [b2-product-design]
tags: [case, pets, tier-2, retention, onboarding, whatsapp]
type: design
question_type: design
industry: i03-ecommerce-marketplaces
companies: [Supertails]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Design the first 90 days for a Tier 2 puppy parent

Goal, user, problem, metric: it's easy to get each one right and still have them point in different directions. You'll practise keeping them connected while designing for a new puppy owner far from the big cities. Give it 30 minutes, and answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "You are a PM at Supertails. Design a product for a first-time pet parent in a Tier 2 city, for their first 90 days with a puppy."

**Setting.** Supertails, the online pet-care store. A Tier 2 city is a mid-sized Indian city a step below the big metros. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. For repeat orders and order economics, read the [E-commerce and marketplaces brief](#i03-ecommerce-marketplaces).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case.

| If they ask about | Tell them |
|---|---|
| What Supertails has in Tier 2 today | An online store for food, medicines and supplies, delivered by courier in 2 to 3 days. Pet relationship managers on chat, and teleconsults. No clinic in Tier 2 |
| The goal | Win first-time owners early and keep them, still buying or consulting at day 180 |
| The baseline | About 60% of new Tier 2 customers are first-time owners. About 30% of those place a second order within 60 days |
| How you spot a first-time owner | There is no clean flag. Assume you can infer it from the first order and the pet profile |
| Constraints | One pilot city, three months to a pilot, 8 engineers, 1 designer, 1 analyst. No new clinics |
| The pilot city | About 10 to 15 lakh people. Supertails already delivers there by courier |
| Volume | About 150 first-time puppy orders a month in the pilot city |
| Money | An average order is about ₹1,200 and earns about 20% contribution |
| What a kept owner is worth (only if they ask) | A first-time owner who stays places about 5 more orders over the next six months |
| Unit costs (only if they ask) | A chat message to an owner costs under ₹1. Ten minutes of a vet's time costs about ₹100. Anything added to a parcel costs about ₹20 |
| When the 90 days start | When the puppy comes home |
| Scope | Pricing, big campaigns and partnerships are out unless the candidate raises one with a reason |
| Anything else | "I do not have that in front of me. What would you expect, and why?" |

**Follow-up questions, one at a time.**

1. When they pick a user: "Tier 2 families are large. Isn't someone always at home with the puppy?"
2. When they name the problem: "Isn't that just an education problem? People lack information."
3. After they pick a solution: "Walk me through day 40 for one puppy. Who decides what the owner sees, and what happens when her own vet says something different?"

**Change one constraint.**

- About 20 minutes in: "Engineering drops from 8 to 4, and no vet partner can start for three months." A strong candidate keeps the one thing the pilot must prove and drops every feature that doesn't test it. They also say what moves to version two.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

The interviewer follows your goal through to the user, the problem, the pick and the metric, and notices when one of them stops matching the others. They also want a design that reaches an owner in a smaller city through something she already has.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does Supertails want at day 180, and what is today's baseline? | About a tenth |
| Goal as a number | Which share am I moving, and what earlier read stands in for day 180? | About a tenth |
| Ecosystem and user | Who advises the owner in the first weeks, and which owner do I design for? | About a fifth |
| Journey and problem | What happens week by week, and which pain is frequent, serious and fixable without a clinic? | About a fifth |
| Ideas and pick | Which idea reaches this owner at the painful moment, and what criterion did I judge them on? | About a fifth |
| First version | What ships in one city in three months, and what is left out? | About a tenth |
| Metric, test and close | Does my main number count owners still active at day 180, and what early read stops the pilot? | About a tenth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Who to design for | Any first-time owner, the one who follows the local shop, the household where someone else bought the dog, the one who just ordered online | You split by how the owner decides and whom they trust, picked on reach and fit with the goal, and said what would change the pick |
| What the problem is | Loneliness while away, choosing a food, a lack of information, no trusted next step | It's tied to a moment in the first weeks, it recurs, it touches the puppy's health, and Supertails can fix it without a clinic |
| Which surface | A new app, a community, a sitter service, something that rides on the order | The owner will see it in week one, and you've said why it works in a smaller city |
| Which metric | Messages sent, weekly users, new users, repeat orders | Your North Star is the goal written as a number, with a shorter window checked against day 180 |

### 4. Numbers worth reaching for

- Owners still active at day 180 = first-time owners enrolled x share still buying or consulting. Say which term you move.
- Value of the lift: extra repeat owners x orders each over the next months x contribution per order.
- Cost per enrolled owner: every piece of the design (messages, vet time, anything shipped) added up, and kept well under that value.
- Test length: owners needed per arm, divided by monthly first-time orders, plus the window each owner needs to mature.

### 5. Where strong answers tend to land

Strong answers tend to map who else advises a new owner before choosing one, and they settle on an owner Supertails can already reach, saying why. They place the problem at one moment in the first weeks, because a general lack of knowledge gives you nothing to design for. They look for something the owner already uses before building anything new, and they leave medical calls with vets. A forum or a discount isn't their main answer.

### 6. Traps

- Segmenting by age or income: it rarely changes what you build, so split by how the owner decides and whom they trust.
- Calling it an education problem: information is everywhere, so say what the owner lacks at one specific moment.
- Picking a community for network effects: check it solves the problem you picked, and that it works with few owners per neighbourhood.
- A North Star that isn't the goal: messages or weekly users can rise while owners leave, so use the goal itself, written as a number.
- A cost guardrail with no economics: work out what a retained owner is worth before you set the limit.

### 7. Check yourself after you try it

- Did I ask for the baseline and how a first-time owner is spotted?
- Did I write the goal as one number with a target before picking a user?
- Did I map who else advises the owner before choosing her?
- Was my problem a moment in her first weeks, with no solution inside it?
- Did my pick solve that problem, and did I say how it reaches her?
- Did my main number count owners still buying or consulting at day 180, with an earlier read I would stop on?
- When the team was halved, did I keep the core test and drop the rest?
:::

## Score yourself

This is a product design case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "We want more engagement", with no baseline | The goal as a number from today's baseline, and a cost per owner kept under what a retained owner earns |
| User-centricity | "First-time owners in Tier 2" | One owner segment picked on reach and trust, with the signal that would change the pick |
| Product taste | A community or an app with no link to the problem | A pick tied to the moment of pain, a stated way it reaches the owner in week one, and a reason for each idea rejected |
| Communication | Goal, problem and metric drift apart | Says out loud how each step follows from the last, and closes on the number it opened with |

::: sources
Built on:
- An original prompt with invented case data
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
