---
id: galleria-central-mall-parking
slug: galleria-central-mall-parking
title: "Design a parking app for a busy mall"
section: practise
group: cases
order: 6
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A mall in Hyderabad wants a parking app: read the capacity numbers before you design, then pick one visitor, one moment and a fix the mall can actually run."
prereqs: [b2-product-design, i02-mobility]
related: [b2-product-design]
tags: [case, design, parking, mall, capacity, operations]
type: design
question_type: design
industry: i02-mobility
companies: [BrowserStack]
difficulty: 2
round_length: campus 30
source: casebook
answer_status: none
---

# Design a parking app for a busy mall

After this case you can design for a problem where supply is fixed: read the capacity numbers first, then find what an app can still change. It takes 30 minutes: read the prompt, close the page and answer out loud for 25, then work through the guide. A friend playing the interviewer opens the kit; you do not.

## The prompt

> "You are a product manager at a large mall in Hyderabad. Design a parking app for the mall."

**Setting.** Reported at BrowserStack as a PM interview question.[^1] The mall in the kit, Galleria Central, and all its numbers are case data. Give yourself 30 minutes, the length of a typical campus case. The [product design module](#b2-product-design) covers the method.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers agree with each other.

| If they ask about | Tell them |
|---|---|
| The mall | Galleria Central, near HITEC City: about 1.2 million sq ft, 250 stores, a 9-screen multiplex, a food court and a hypermarket |
| Visitors | About 45,000 on a weekday and about 95,000 on a weekend day |
| How visitors arrive | 60% in their own car or two-wheeler, 30% by cab or auto, 10% by metro |
| Parking supply | 3 basement levels; 2,400 car bays and 1,800 two-wheeler bays |
| Hours and stays | Open 12 hours a day, 10 am to 10 pm. A car stays about 2.5 hours on average |
| Cars among own vehicles | About 50% of own-vehicle arrivals come by car, the rest on two-wheelers; about 2.5 people a car |
| Occupancy | 50% to 60% on weekdays; 99% to 100% on weekends |
| How parking runs today | A third-party vendor with about 40 staff; 4 entries and 4 exits with boom barriers and paper tickets; no bay sensors, no FASTag |
| The goal | Leadership wants the same people to keep coming back to the mall |
| Constraints | 4 months; developers are not the limit; no heavy new hardware in the parking lot; the vendor can be kept or replaced |
| Data on users or the vendor | None. "Assume the usual mall parking problems." |

**Follow-up questions, one at a time.**

1. After they pick a problem: "Why does this need an app? A guard at each gate can wave cars to a level."
2. When they describe the fix: "How does the app know where space is, and how does a driver find it with no signal in the basement?"
3. After they give a target: "You said you have no baseline. How do you get one before you launch?"

**Change one constraint.**

- In the solutions stage: "Mall operations say no reserved bays. Tenants worry that walk-in shoppers get turned away on Saturdays." A strong candidate keeps the goal, turns a guarantee into something lighter (a priority lane or a level assignment), lowers the target out loud and offers walk-in numbers from a pilot as the way to reopen the decision.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you read the capacity numbers before you design, and notice that when the lot is full an app cannot add a bay. The interviewer is listening for one visitor, one moment and a fix that works without new hardware or a signal underground.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does the mall want, how does parking run today, and what can I not change? | About a tenth |
| Read the numbers | Is this an every-day problem or a peak problem, and what can an app change when supply is fixed? | About a tenth |
| Users | Who parks, when, for how long, and with what already booked? | About a sixth |
| Problem | Where between the road and the store, and back, is the most time lost, and for whom? | About a fifth |
| Solutions and pick | Which three fixes act on different causes, and which fits four months with no new hardware? | About a quarter |
| Metrics and risks | What number shows the problem shrank, and what must not get worse for walk-ins? | About a sixth |
| Close | Can I tell the mall's leadership which visitor I picked, what changes for them on their next visit, and the number I would watch? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Which lever | Show free bays, cut search time, cut the time a bay sits blocked, or move demand to quieter hours | A lever that still works at the occupancy the kit gives for the busiest day |
| Which part of the visit | Getting in, finding the car later, or paying at the exit | The part where the most cars lose the most time, judged at the busiest hour |
| Where the data comes from | New sensors and cameras, or what the gates and the vendor's staff already record | Data you can have in four months without heavy hardware, with a check for when counts drift |
| Keep or replace the vendor | Replace people with technology, or keep the staff | Saying what the 40 staff do on day one under either choice |

### 4. Numbers worth reaching for

- Car visits the lot can take in a day: car bays x opening hours / average stay.
- Cars that want to come on a weekend: weekend visitors x share in their own vehicle x share of those in cars / people per car.
- Time lost per car at peak: gate queue + search + walk, each one an assumption you label and plan to measure.
- What a priority system costs walk-ins: the bays it holds x the hours they sit empty, using a no-show share you state as an assumption.

### 5. Where strong answers tend to land

Strong answers tend to read occupancy by day before any design, and ask what an app can still change when the mall cannot add bays. They settle on one visitor for whom a slow parking trip costs something beyond time, and on one stretch of the visit. They work out where the app's data comes from without new hardware or signal underground. They say up front what walk-in drivers must not lose, and they refuse to build around sensors the brief rules out.

### 6. Traps

- A free-bay finder before reading occupancy: if the lot fills, a freed bay goes in minutes. Check the numbers, then say what your app changes.
- Live data in the basement: ask whether there is signal underground, and design for the answer.
- Moving between problems on the interviewer's cues: pick once, on stated reasons, and hold the pick.
- Occupancy as the success metric: check whether it can still rise on the days you care about before you pick it.
- Forgetting walk-ins: any booking or priority squeezes them. Name a walk-in guardrail with a number.

### 7. Check yourself after you try it

- Did I say what full weekend occupancy means for what an app can do?
- Did I pick one visitor on a reason tied to repeat visits?
- Did my problem sentence leave the fix out?
- Did my ideas work on different causes of lost time, not three ways to show free bays?
- Did I explain how a driver knows where to go with no signal underground?
- Did I say how to get a baseline before launch, given the mall has none, and what walk-in number would make me pull back?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Better parking means people come back" | Ties repeat visits to one bad moment, with the capacity numbers read before any design |
| User-centricity | "Mall visitors who drive" | One visitor and one moment, picked on share and on what a bad visit costs them |
| Product taste | Two navigation ideas that fail the same way | Ideas on different levers, one picked on a stated reason and cut to a four-month first version |
| Communication | Changes the problem each time the interviewer pushes | Holds the pick, concedes what the push gets right, and changes the design, not the goal |

::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2026, p.128 and p.129
