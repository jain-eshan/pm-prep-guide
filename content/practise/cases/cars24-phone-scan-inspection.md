---
id: cars24-phone-scan-inspection
slug: cars24-phone-scan-inspection
title: "Should a phone scan with AI replace the on-site car inspection?"
section: practise
group: cases
order: 52
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A Cars24 strategy case: decide whether a seller's phone scan read by AI should replace the inspector at the door."
prereqs: [b9-strategy, b14-ai, i22-auto-ev-energy]
related: [b9-strategy, b14-ai]
tags: [case, used-cars, ai, strategy, unit-economics, risk]
type: strategy
question_type: strategy
industry: i22-auto-ev-energy
companies: [Cars24]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Should a phone scan with AI replace the on-site car inspection?

Should an artificial intelligence (AI) model take over a job people do today? You'll practise answering it with the saving and the cost of its mistakes, both in rupees. Set aside 30 minutes, plus about 10 to score, and answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Cars24 can now run its inspection from a phone scan plus AI instead of an inspector on site. Should it?"

**Setting.** Cars24, which buys used cars from sellers and resells them. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. The [Auto, electric vehicles and energy brief](#i22-auto-ev-energy) covers the used-car business, and [AI product management](#b14-ai) covers how to judge a model's errors.

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case.

| If they ask about | Tell them |
|---|---|
| The goal | Buy more cars a month at a better margin over the next 12 months, with the current team and a modest budget |
| How the scan works | The seller films the car. The AI reads visible damage, tyres, interior and the odometer. It cannot run the engine scanner or the paint thickness gauge |
| Inspection volume and cost | About 1 lakh visits a month, about ₹800 each |
| How many visits end in a purchase | About 40% of inspected cars are bought |
| Visits that never happen | About 30% of booked visits are no-shows |
| What a wrong quote costs | About ₹15,000 a car when the quote is wrong at the doorstep, in a price cut or a lost deal |
| A typical car | About ₹5 lakh |
| How accurate the scan is | "We have no data on that yet. How would you find out?" |
| Anything else | "I do not have that in front of me. What would you expect, and why?" |

**Follow-up questions, one at a time.**

1. After they pick: "Why not let the scan replace the inspector completely, if the AI gets good?"
2. On the mechanism: "Take a seller hiding a flood-damaged car. What does the scan see, and what does it miss?"
3. On the seller: "Sellers hate a surprise price cut at the door. How do you stop the scan making that worse?"

**Change one constraint.**

- About 20 minutes in: "The regional head says the inspector at the door is the brand. Sellers trust the person. What changes?" A strong candidate keeps the decision but changes what the visit is for. They hold inspector numbers steady while data comes in, and say which seller-trust number would make them pause.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Being wrong costs money here, and the interviewer wants to see you size that next to the saving before you choose. They'll also ask what exactly the AI sees, what it misses, and what checks a number before it reaches a seller.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does leadership want, what can the scan not see, and what does one wrong quote cost? | About a tenth |
| Size the prize | What do inspections cost today, and how much of it goes on cars we never buy? | About a tenth |
| Options | What are three or four ways to use the scan, and how does each one fail? | About a fifth |
| Pick with a break-even | Which option wins on my criterion, and at what error rate would that change? | About a sixth |
| Mechanism and risks | What does the model return, and what is checked before a price reaches the seller? | About a sixth |
| Metrics and first 90 days | What is the North Star, which guardrails, and what test with what pass bar? | About a sixth |
| Close | If Cars24's founder asked for yes or no in the corridor, what is my answer and the one number behind it? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Replace, add or keep | Scan only, scan first with a human check, AI to speed up the inspector, or nothing | You compared them in rupees a month, against one stated criterion |
| How much error to accept | Trust the model, or set a bar first | You worked out a break-even error rate from the saving and the cost of one wrong quote |
| What a rejection means | The scan turns risky cars away, or routes them to a person | You tested the choice against the goal the interviewer gave |
| How to move toward more automation | Switch at once, or earn it | Each step produces the evidence the next one needs, and has a bar to pass |

### 4. Numbers worth reaching for

- Inspection spend: visits a month x cost a visit, and per car bought.
- Spend on cars never bought: visits that do not convert x cost a visit.
- Break-even for full replacement: spend saved divided by the cost of one wrong quote, as a share of cars bought.
- Saving from a partial option: visits it avoids x cost a visit.

### 5. Where strong answers tend to land

Strong answers tend to size where today's inspection money goes before they choose, and ask how much of it buys nothing. They compare options that put the scan in different places, against one criterion they've said out loud. They work out the error rate at which their pick stops paying, and they keep a person wherever the model can't see and a wrong price is expensive. Full automation waits until the data supports it, and they check that no option quietly reduces the number of cars bought.

### 6. Traps

- "The AI will detect it": say what the model sees, what it misses and what checks it.
- Picking before sizing: work out the waste and the break-even first.
- Arguing for one option as a preference: compare options that put the scan in different places, against one criterion.
- A stop number from nowhere: derive it from the break-even you sized.
- Mixing lakh and crore: write the unit every time you say a number.

### 7. Check yourself after you try it

- Did I ask what a wrong quote costs before choosing?
- Did I size today's spend and the share wasted, in rupees?
- Did I compare at least three options against one criterion?
- Did I work out the error rate at which full replacement breaks even?
- Did I say what the scan misses and what checks it?
- Did my stop number come from the break-even I sized?
- When the constraint changed, did I say what moved and what held?
:::

## Score yourself

This is a strategy case with an AI product inside it. Score each row from 1 to 5 using the [strategy rubric](#r8-interviewer-rubrics~strategy-rubric), and the last row with the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business model fluency | "AI saves inspector cost" | Ties the choice to cars bought and margin, and finds where today's spend buys nothing |
| Decision quality | Picks a hybrid as a preference | A sized pick, the strongest objection answered, and the error rate that would flip it |
| Structural clarity | Jumps from the goal to one design | Goal, options, sizes, pick, mechanism, metrics, each step feeding the next |
| Genuine point of view | "Run a pilot and see" | A stated view on what the scan should and should not decide, with the reason |
| Failure mode awareness | "The model will improve" | Says what the model cannot see and what happens when it is unsure, and sets an evaluation bar before launch |

::: sources
Built on:
- An original prompt with invented case data
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
