---
id: udaan-kirana-order-frequency
slug: udaan-kirana-order-frequency
title: "Decide whether fewer, bigger kirana orders are good news"
section: practise
group: cases
order: 37
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A metrics case at Udaan: kirana stores order less often but buy more each time; decide whether that is good news, pick a metric that can tell, and test the cause."
prereqs: [b6-metrics, i23-retail-fmcg-supply-chain]
related: [b6-metrics]
tags: [case, b2b, kirana, metrics, retention, marketplace]
type: metrics
question_type: metrics
industry: i23-retail-fmcg-supply-chain
companies: [Udaan]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Decide whether fewer, bigger kirana orders are good news

Shops are ordering differently, and you'll be pushed to say whether that's good or bad. Before you do, you'll practise doing the sum, working out what would make it bad news, and picking a number that can tell the two apart. Give it 30 minutes, and answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "At Udaan, kirana retailers are ordering less often than a year ago, but each order is bigger. Is that good news or bad news, and how would you decide?"

**Setting.** Udaan, a business-to-business (B2B) marketplace where kiranas, India's neighbourhood grocery shops, order stock for delivery. This is an original case written for the guide, and every number in it is invented. Take 30 minutes, the length of a typical campus case. For how kiranas buy, read the [Retail, FMCG and supply chain brief](#i23-retail-fmcg-supply-chain).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up.

| If they ask about | Tell them |
|---|---|
| How Udaan earns | A margin of about 8% on each basket. It pays to pick, pack and deliver each order |
| Orders | About 6 a month per active retailer a year ago, about 4 now |
| Basket size | About ₹3,000 a year ago, about ₹4,500 now |
| Retailers | About 2 lakh active retailers, roughly flat on a year ago |
| Delivery changes | About a year ago the free-delivery minimum was raised to about double the old one. Cost to serve one order is about ₹150, the same as a year ago |
| Where the drop is | Sharper in smaller stores. Dense clusters look healthy |
| Discounts and category mix | Both flat |
| What Udaan wants | Profitable growth per retailer |

**Follow-up questions, one at a time.**

1. If they call it good news early: "What would have to be true for this to be bad news?"
2. After they pick a North Star: "How could that number rise while things get worse?"
3. Playing the finance head: "Order value is up 50% and delivery cost per rupee is down. Why are we debating this?"

**Change one constraint.**

- When they propose a test: "Operations says the fleet cannot take extra orders on peak days, so lowering the minimum is off the table." A strong candidate keeps the minimum, tests around it for small stores, and keeps the same question and guardrails.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

One simple sum shows what changed, and the interviewer wants to see you do it. Then they want you to hold your verdict until you've said what would make it bad news and how you would see it.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | How does Udaan earn on an order, and what changed on delivery? | About a tenth |
| Do the sum | What happened to spend per retailer, and what really moved? | About a tenth |
| Good or bad | What makes this good news, what makes it bad, and which split tells them apart? | About a sixth |
| Hypotheses | What are the likely causes, and what check confirms each or rules it out? | About a sixth |
| Metric | Which North Star separates the two outcomes, with what guardrails? | About a fifth |
| Target, stop and test | What level of my metric says the change is working, what drop in the stores most at risk says it is not, and how do I test the cause? | About a sixth |
| Close | Can I say whether it is good news, and what would change my mind, before the finance head cuts in? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| The verdict | Good news now, bad news now, or conditional | You gave the condition that would flip it |
| The North Star | Basket size, spend per retailer, orders, contribution | It tells a cheaper way to serve the same demand apart from quiet loss |
| How to split | Region, category, store size | You expected the drop to be steepest there, and asked for it as a hypothesis |
| Share of wallet | Ignore it, or find a proxy | You ran a sampled survey and used signals from your own data, with a sample size |

### 4. Numbers worth reaching for

- Spend per retailer: orders per retailer x basket size, then and now.
- Delivery cost: orders a month x cost to serve one order, set against spend to get cost per rupee.
- Contribution per retailer: margin on baskets minus cost to serve, per active retailer.
- Test size: retailers per arm and weeks needed to read retention as well as spend.

### 5. Where strong answers tend to land

Strong answers tend to do the spend sum before giving any opinion, and say plainly what it shows. They hold the verdict until they've said what would make it bad news and which split would reveal it. They pick a metric that can tell a cheaper way of serving the same demand apart from a quiet loss, and set a floor on whatever the bad-news case would hit first. When a lever is closed off, they keep the question and change the test.

### 6. Traps

- Calling it early: averages can hide stores buying less from you and more elsewhere, so set out the bad-news case first.
- A North Star that cannot move: check what the spend sum says before you choose it.
- Averages only: ask whether the drop is even, and split where you expect it to differ.
- A stop number with no anchor: tie it to the baseline and label any placeholder.
- No test of the cause: pick the change most likely to be behind it and test that against a holdout.

### 7. Check yourself after you try it

- Did I work out spend per retailer before judging?
- Did I say what would make this bad news?
- Did each hypothesis have a check that would confirm it and one that would rule it out?
- Did my North Star have a numerator, a denominator and a window?
- Did I say how the North Star could rise while things get worse?
- Did I set a floor on the stores most at risk, and a test of the cause against a holdout?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Practise whatever scored lowest next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Asks for every number Udaan has | A few questions, each with a reason, and one split asked for as a hypothesis |
| Metric judgment | "Order value is up, so it is good" | A metric that separates cheaper serving from quiet loss, a floor on the group most at risk, and how it could mislead |
| Execution | "Monitor retailer behaviour" | A test of the likeliest cause against a holdout, with a stop number tied to the baseline |
| Communication | Verdict first, reasons later | A conditional verdict with the condition said out loud |
| Curiosity | Accepts the average as proof | Asks what stores do between orders before trusting the average |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
