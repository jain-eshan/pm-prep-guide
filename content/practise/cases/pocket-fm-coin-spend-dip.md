---
id: pocket-fm-coin-spend-dip
slug: pocket-fm-coin-spend-dip
title: "Find why coins spent per paying listener fell a tenth"
section: practise
group: cases
order: 44
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A Pocket FM root cause case: coin spend per paying listener steps down a tenth, and you have to find where the dip sits, what caused it and whether it cost the business money."
prereqs: [b8-rca, i09-streaming-music-entertainment]
related: [b8-rca]
tags: [case, audio, monetisation, rca, subscriptions, metrics]
type: rca
question_type: rca
industry: i09-streaming-music-entertainment
companies: [Pocket FM]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Find why coins spent per paying listener fell a tenth

Coin spend has dipped, and your first instinct will be to find out why. Before that, you'll practise questioning the metric itself, and asking whether a dip in coins is a loss for Pocket FM at all. Give it 30 minutes, and answer out loud before you read past the prompt. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "You are the PM at Pocket FM. Coins spent per paying listener are down about a tenth over the last three weeks. What is going on?"

**Setting.** Pocket FM, the audio series app where listeners buy coins to open episodes. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. For how audio apps earn, read the [Streaming, music and entertainment brief](#i09-streaming-music-entertainment).

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it, and give a gated fact only when they say why they want it. Every number here is invented for this case, and they add up.

| If they ask about | Tell them |
|---|---|
| What the metric means | Coins spent on episodes in a week, divided by listeners who spent any coins that week. Pass revenue is tracked separately |
| The size and shape | Down about 10%. It stepped down in one week about 3 weeks ago and has been flat since |
| Real or a logging problem | Payment success and episodes per payer look normal. No release bug |
| Paying listeners, episodes per payer, price per episode | All flat or unchanged. No change to free episodes or ads either |
| Content, competitors, season | Nothing unusual |
| Platform, new against old payers | Similar across the board. Newer payers look flat |
| Language (only with a reason) | Mostly Hindi, which is most of the base. Nothing odd against the rest |
| Spend tier (only with a reason, such as "spend is usually skewed") | Casual payers are flat. The dip sits in the top spenders |
| The heavy group (after the tier cut) | About 20% of payers and about 50% of coin spend. Their coin spend fell about 20%. They are heavy listeners of long series who used to buy the biggest coin packs |
| What changed in the last three weeks, with no theory | "I do not have the release list in front of me. What would you expect to have shipped?" |
| Any change to pricing, packaging, a pass or a bundle | Yes. The weekly pass was pushed to a much wider audience, with a home-screen banner, about 3 weeks ago |
| Heavy payers who took the pass (after the pass is named) | About 20% of them, and most of those almost stopped buying coins |
| Total revenue per payer including the pass (only with a reason) | Down about 3%. The pass wins back about two thirds (67%) of the coin dip |
| Pass price, how many saw the banner, retention | "I do not have that in front of me." |
| The goal | Keep paying listeners happy and grow revenue per payer |

**Follow-up questions, one at a time.**

1. While they are listing causes: "Stop. Your top two guesses, and what would make you drop each?"
2. Once they name the pass: "How would you tell a heavy payer who switched to the pass from one who left?"
3. If they propose rolling the pass back: "Revenue per payer including the pass is the number that matters here. Walk me through why rolling back is right."

**Change one constraint.**

- About 22 minutes in: "The chief financial officer (CFO) says only total revenue per payer matters. The growth lead wants the pass pushed even harder. You get one change before Friday. Which, and why?" A strong candidate picks one change with a stated criterion, usually settling which number both sides are arguing from. Then they say what data would change their mind.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

A metric can fall without the business losing anything. The interviewer is checking whether you question the number before you hunt for a cause, and whether you find out what the fall means for Pocket FM before you act on it.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and measure | What exactly is counted, is anything left out, and was it a step or a drift? | About a tenth |
| Split and bucket | Which parts multiply into the metric, and which buckets of cause come first, given the shape? | About a sixth |
| Narrow | Which tier, language or platform does the dip come from, and what changed for them? | About a quarter |
| Conclude and size | Does my cause, in round figures, explain the whole headline? | About a sixth |
| Is it a loss | What happened to total revenue per payer? | About a tenth |
| Act | What do I do tomorrow and this quarter, with a target and a stop number? | About a sixth |
| Close | Do I say whether the business lost money, how sure I am, and what I change first? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Which split first | Language, platform, new users, or spend tier | You can justify it before you see it, and say what each result would tell you |
| What kind of cause | A bug, churn, a price change, content, or a change in how people pay | It fits a one-week step, flat payers and flat listening together |
| Loss or shift | Treat the drop as lost money, or check total revenue first | You checked revenue, including every way of paying, before calling it a problem |
| What to do about the change | Roll it back, push it harder, or measure and test | You decided on the net number, with a test of price or exposure and a trigger to pull back |

### 4. Numbers worth reaching for

- The metric split: coins per payer = episodes bought per payer x coins per episode.
- The dip from one group: the group's share of coin spend x how far its spend fell.
- The net effect: the coin dip x the share of it not won back elsewhere.
- Switched against left: the same users before and after, on coins and on any other way they pay.

### 5. Where strong answers tend to land

Strong answers tend to read the shape of the dip first, because a one-week step with flat payers and flat listening rules out whole families of cause before you split anything. They ask for each split with a reason, and they check the newest changes before older ones. Before calling it a problem, they ask what the business earned in total, across every way of paying. They decide on the net number, and they test a change before reversing it on the strength of one metric.

### 6. Traps

- Treating the metric as the business: ask whether any revenue sits outside it.
- Asking for data with no reason: say what each split would tell you.
- A cause you can't rule out: say which result would make you drop it.
- Reversing a change on the coin number alone: size the net effect first.
- A target with no unit or window: say how much, measured how, by when.

### 7. Check yourself after you try it

- Did I ask how the metric is defined and what it leaves out?
- Did I split the metric before listing causes?
- Did I give a reason for every split I asked for?
- Did my sizing explain the whole headline in round figures?
- Did I check total revenue before calling it a loss?
- Did my target and stop number use a number the CFO would accept, with units and a window?
:::

## Score yourself

This is a root cause case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Asks for four splits at once with no reason | Splits the metric, asks for each split with a reason, and lets each answer change direction |
| Metric judgment | Takes coins per payer as the business number | Asks what the metric leaves out and moves to the number the business actually banks |
| Execution | Reverses the latest change on one metric | Tests the change on price or reach against a holdout, and says which drop triggers a pull-back |
| Communication | Lists every bucket with no order | Says the plan once, then the cause in one line and how sure they are |
| Curiosity | Stops at the group where the dip shows up | Asks why those listeners changed behaviour, and how to tell a move from a loss |

::: sources
Built on:
- An original prompt with invented case data
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
