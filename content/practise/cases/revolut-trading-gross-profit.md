---
id: revolut-trading-gross-profit
slug: revolut-trading-gross-profit
title: "Find out why Revolut's stock trading product lost gross profit"
section: practise
group: cases
order: 41
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A root cause case reported at Revolut: gross profit on in-app stock trading dropped over the last month, and you have to find the cause, size it and fix it without hurting growth."
prereqs: [b8-rca, i18-wealth-insurance-crypto]
related: [b8-rca]
tags: [case, rca, trading, unit-economics, cohorts, promotions]
type: rca
question_type: rca
industry: i18-wealth-insurance-crypto
companies: [Revolut]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Find out why Revolut's stock trading product lost gross profit

In 30 minutes you practise breaking a profit drop into the cost lines and users behind it, then fixing it without stalling growth. Answer out loud before you read past the prompt. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "You're the PM for our stock trading product. With gross profit dropping significantly over the last month, what would you do?"

**Setting.** Reported at Revolut as a PM interview question.[^1] Give yourself 30 minutes, the length of a typical campus case. You need no trading background beyond the [Wealth, insurance and crypto brief](#i18-wealth-insurance-crypto).

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers add up with each other. Give money only as an index where last month's trading revenue is 100.

| If they ask about | Tell them |
|---|---|
| What gross profit means | Trading revenue minus direct costs (broker and clearing fees, market data, promo costs including free shares). Subscription fees sit in another profit and loss account |
| Size and window | Last calendar month against the one before. Gross profit fell from 60 to 48 |
| Measurement | No change. Finance and the product dashboards agree |
| Revenue | 100 to 101. Commission 80 to 81, currency conversion flat at 20 |
| Costs | 40 to 53. Broker and clearing 25 to 30, free-share promo 5 to 13, market data and other flat at 10 |
| Volume | Trades 100 to 120, active traders 100 to 109 |
| Per trade | Revenue per trade 1.00 to 0.84. Broker cost per trade flat at 0.25. Share of trades that pay commission 60% to 52% |
| Outside factors | Markets as active as usual, no regulation or competitor fee change, nothing seasonal |
| Cuts by country, platform, asset, plan | Flat, within the normal range |
| Launches or campaigns (only if asked) | Growth ran a sign-up campaign about five weeks ago: a free share on first deposit plus 10 extra free trades in the first month |
| New users against existing users | Existing: 100 traders, 100 trades, revenue 100, broker cost 25, promo 5, all flat. Joined in the last five weeks: 9 traders, 20 trades, revenue 1, broker cost 5, promo 8 |
| The new users' trades | About 90% fall inside the free allowance. Their average order is well under half the size of an existing user's |
| Fees and commission | The partner broker charges the same fee per order, whatever the order size. Commission is a percentage of order value, charged only above the free allowance |
| Is the cohort any good | 55% traded in the last 7 days, about a quarter have placed at least one order as large as an existing user's average, 1% upgraded to a paid plan |
| Team and goal | Two engineers and a designer. You control the app, not the Growth budget. The company wants trading profitable first, base growth second, this quarter |
| Recent news (only if they ask about the market) | Revolut closed a secondary share sale at a $115 billion valuation on 4 November 2026.[^2] It raises the cost of waiting but does not change the cause. Never mark anyone down for not knowing it |

**Follow-up questions, one at a time.**

1. After they list causes: "What result would make you drop your leading hypothesis?"
2. After they find the cohort: "The broker sends one monthly invoice. How would you know which trades lose money, and for which users?"
3. When they propose a fix: "How will you know it worked, in one number, and what number makes you undo it?"

**Change one constraint.**

- Late in the case: "Growth and the CEO say the campaign stays exactly as it is. You cannot touch it." A strong candidate keeps the diagnosis, moves to the levers they still own (order economics, a controlled comparison of reward terms on part of new sign-ups) and shows Growth the cohort's profit and loss.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you break gross profit into revenue and cost lines and keep cutting until one cut explains the whole gap. Then whether your fix protects the growth the company still wants.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What goes into gross profit here, and over which two periods? | About a tenth |
| Is it real | Did measurement change, and is anything outside the product moving? | About a tenth |
| Draw the tree | Which line moved: revenue, the per-order cost or the promo cost? | About a sixth |
| Rank causes | Which causes fit volume up and margin down, and what would kill each? | About a sixth |
| Confirm and size | Which cut explains the whole gap, and what does one trade earn and cost? | About a sixth |
| Fix and test | Which lever covers most of the loss soonest, and how do I prove it worked? | About a fifth |
| Close | Which line of the profit bridge does my fix move, and how soon? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Where to look first | Revenue, because "profit down" sounds like fewer customers, or the cost lines | Asking which side moved before guessing; the split points the search |
| How to cut the users | Country, platform and asset, or when people joined | A cut that matches a recent change; flat cuts are evidence too, say so |
| What to fix | Switch off whatever drove the change, raise prices for everyone, or change the economics of the trades that lose money | A lever that removes the loss without touching users who did nothing different |
| How to judge the users behind the loss | Write them off, or ask whether some of them become valuable | Checking retention and larger orders before calling the spend a waste |

### 4. Numbers worth reaching for

- The bridge: last month's gross profit, plus the revenue change, minus each cost line's change, equals this month's.
- Each group's profit, once you find the cut: its revenue minus its broker cost minus its promo cost. Compare it with the total change.
- Per trade: revenue per trade against cost per order, for each group.

### 5. Where strong answers tend to land

Strong answers tend to check early whether volume and profit moved the same way, and when they part, they treat it as a question of mix rather than demand. They look for a cut that matches a recent change, then check that the users outside it explain none of the gap. Their fixes tend to sit on more than one lever, one quick and one built, and they keep growth running while changing its economics. They refuse to penalise users who did nothing different.

### 6. Traps

- Reading "profit down" as "revenue down": ask which side moved before naming a cause.
- Three flat cuts and no new idea: flat cuts mean the cause is not there, so switch to a cut that matches something that changed recently.
- Ignoring a cost line once you hear it: every line that moved needs a cause, so come back to it when you rank causes.
- Switching off the cause outright: size what the company loses and look for a lever that keeps the growth.
- A minimum order or new fee for all users: if only some users changed, a blanket fix punishes the rest.

### 7. Check yourself after you try it

- Did I define gross profit and the comparison window before any cause?
- Did I bridge the change line by line in round numbers?
- Did every hypothesis come with a result that would kill it?
- Did one cut explain the whole gap, and did I check the rest were flat?
- Did I work out what one trade earns against what it costs, for the users behind the loss?
- Did I name the profit number my fix should move and the growth number it must not hurt?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Guesses quiet markets, then asks for "all the data" | A profit tree, ranked causes with a kill check each, and a cut that changes direction |
| Metric judgment | "Watch gross profit" | One profit number for the users behind the loss, guarded by a growth number and by the users who did not change |
| Execution | "Stop the campaign and monitor" | Tests the fix against a control group, can see profit per order, and states the number that undoes it |
| Communication | Reads out every cut in the order they came | States the cause, the size and the fix first, then the evidence |
| Curiosity | Accepts every cost line as given | Asks what each order costs to run, and whether the users behind the loss could become valuable |

::: sources
Built on:
- Aced question 4159
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::

[^1]: Aced question 4159, [aced.io](https://www.aced.io/questions/4159)
[^2]: Dealroom, [Revolut closes its share sale at a $115B valuation](https://dealroom.co/news/169826-revolut-closes-its-share-sale-at-a-115b-valuation-europes-most-valuable/)
