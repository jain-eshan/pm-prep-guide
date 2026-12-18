---
id: flipkart-minutes-kitchen-stocking
slug: flipkart-minutes-kitchen-stocking
title: "Use AI to make Flipkart Minutes the way a family keeps its kitchen stocked"
section: practise
group: cases
order: 28
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A quick commerce AI design case at Flipkart Minutes: turn a share of the monthly grocery budget into rupees, pick the household and the moment, and give the AI a job you can test."
prereqs: [b2-product-design, b14-ai, i04-quick-commerce-grocery]
related: [b2-product-design, b14-ai]
tags: [case, design, ai, quick-commerce, grocery, share-of-wallet]
type: design
question_type: design
industry: i04-quick-commerce-grocery
companies: [Flipkart]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Use AI to make Flipkart Minutes the way a family keeps its kitchen stocked

It's easy to say "AI" here and never say what it does. You'll practise turning one household's grocery budget into rupees before you design, and giving the AI a job you can test. It takes 30 minutes: read the prompt, close the page and answer out loud for 25, then work through the guide. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "You are a PM at Flipkart Minutes. In big Indian cities, families buy most kitchen groceries from a kirana, D-Mart or a monthly BigBasket order, and use quick commerce for urgent top-ups. Design an AI-powered product that makes Minutes the way a household keeps its kitchen stocked."

**Setting.** Flipkart Minutes, in an original case written for the guide. Take 30 minutes, the length of a typical campus case. If either is new to you, start with the [quick commerce brief](#i04-quick-commerce-grocery) and the [AI module](#b14-ai).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up.

| If they ask about | Tell them |
|---|---|
| The goal | Minutes becomes the first choice for kitchen groceries: a bigger share of a household's monthly grocery spend |
| Volumes | 1.1 million to 1.2 million orders a day, at an average order value of ₹430 |
| Household grocery spend | About ₹10,000 a month |
| Where that spend goes | Kirana 38%, modern trade such as D-Mart 24%, BigBasket 15%, other quick commerce 12%, Minutes 11% |
| Team and time | 6 months; 1 designer, 6 engineers, 1 data scientist, 1 ops partner; a normal build budget |
| Limits | No new discounts; consumer side only |
| AI already in the app | A gen AI shopping assistant used for voice search |
| Data they can use | Household order history, the dark store catalogue, product photos, search logs |
| Daily habits (give this only after they pick a user) | More than half of daily Minutes orders come from family households that order milk, vegetables and eggs every day |

**Follow-up questions, one at a time.**

1. If they skip past the biggest block: "Kirana holds 38%, the biggest share. Why not go after it?"
2. After they pick a user, release the daily habits fact and ask: "These families already know what they need every day. What does your product do for them?"
3. When they name the AI: "How does the model decide what to suggest and when, and how do you know it is right before launch?"

**Change one constraint.**

- Late in solutions: "Finance has cut the squad to three engineers and no data scientist. What ships?" A strong candidate ships a simple rule in place of the model and keeps the same pilot and metric. The rule becomes the baseline a model must beat later, and they say which households drop out.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

A share of wallet means little until it's in rupees, and the interviewer wants that done before you pick a user. The other half of the case is the AI's job: what it returns, how a wrong output is caught, and how you test it before launch.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Which number does leadership want moved, and what team, data and limits do I have? | About a tenth |
| Size the prize | How many rupees a month separate today's share from a share worth having? | About a tenth |
| Users | How do households stock their kitchen today, and where does the money sit? | About a sixth |
| Problem | What goes wrong across one household's whole month? | About a sixth |
| Solutions and the AI job | Which three ideas use different levers, and what exactly does the model do in my pick? | About a quarter |
| Metrics and test | What number is the goal written in rupees, and how long must a test run to see it? | About a sixth |
| Close | Which household, how many rupees a month, and what would make me switch the model off? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| How to segment | By app frequency, by age, or by how the kitchen gets stocked | The split shows where the money is, and which group you already have data on |
| Which spend to chase | More urgent top-ups, or the planned monthly staples | Your product can move it without a discount |
| Model or simple rule | Build a model from day one, or start with a rule | If you build a model, it must beat a plain rule on past orders before it ships |
| How long to test | Two or three weeks, or two buying cycles | You set the length by how often the item is bought, and randomised by household |

### 4. Numbers worth reaching for

- Minutes spend per household today: monthly grocery spend x Minutes share. Turn it into orders a month with the order value.
- The gap to your target: (target share minus today's share) x monthly spend, in rupees and in extra orders.
- Who has the rest: each rival's share x monthly spend, so you can tell which spend is merely large and which you could move.
- Test length: how often a planned staple is bought (the prompt's monthly order) x the number of cycles you want to see.

### 5. Where strong answers tend to land

Strong answers tend to size the gap in rupees before choosing anyone, then ask which part of the household's month a product could move without a discount. They start from households whose orders Minutes can already see, so the AI has data on day one. The AI's job stays narrow and easy to check, the household can correct it, and it has to beat a plain rule. They test over more than one buying cycle, because one month tells you very little about a monthly habit.

### 6. Traps

- Personas before the prize: size the gap in rupees first, or you can't tell a big group from one you could move.
- A problem that includes its own fix, such as "there is no list feature": write the pain first, then the fix.
- "We will fine-tune a model": say what it returns, the accuracy bar, the test set and what happens when it is wrong.
- A metric that rises on small top-ups: write the goal as spend per household, because orders per user will flatter you.
- A three-week test for a monthly habit: run at least two buying cycles.

### 7. Check yourself after you try it

- Did I turn the shares into rupees and a gap before I picked a user?
- Did I segment by how the kitchen gets stocked?
- Did my problem sentence leave the fix out?
- Could I say what the AI returns, how it is tested and what stops a wrong suggestion?
- Did I write the goal as rupees per household a month, starting from the share the kit gives today?
- When the squad was cut, did I keep the test and shrink the build?
:::

## Score yourself

This is a product sense case with an AI core. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric), and the last row with the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "We want more orders" | The goal in rupees per household, with the gap sized before any persona |
| User-centricity | "Daily shoppers who already buy online" | One household type, picked on where its money sits and what Minutes already knows about it |
| Product taste | Three AI features with the same weakness | Ideas on different levers (habit, trust, range), a pick on a stated criterion and a list of what's dropped for six months |
| Communication | Ends on "any questions for me?" | Closes on the household, the rupee gain and the model's main risk in a few lines |
| Failure mode awareness | "The model will learn over time" | Says how the AI goes wrong for a real household, how the household corrects it and the bar it must clear before launch |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
