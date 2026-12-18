---
id: board-game-revenue-drop
slug: board-game-revenue-drop
title: "A board game app's revenue is down 20% in a month: find out why"
section: practise
group: cases
order: 40
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A mobile gaming root cause case: revenue from a casual multiplayer board game app in India falls about 20% in a month, and you find out why and decide what to do."
prereqs: [b8-rca, i16-gaming]
related: [b8-rca, b6-metrics]
tags: [case, rca, gaming, ads, revenue-tree, india]
type: rca
question_type: rca
industry: i16-gaming
companies: []
difficulty: 1
round_length: campus 30
source: casebook
answer_status: none
---

# A board game app's revenue is down 20% in a month: find out why

After this case you can take a revenue drop in a free-to-play game apart branch by branch and size the cause in rupees, in 30 minutes plus about 10 to score. Answer out loud before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "Revenue from a casual multiplayer board game app in India is down about 20% over the last month. Find out why and tell me what you would do."

**Setting.** A casual multiplayer board game app in India, the kind where four friends play Ludo on their phones from different cities. The prompt is a mobile gaming root cause question from the ISB (Indian School of Business) BTC Handbook, in our words.[^1] Give yourself 30 minutes, the length of a typical campus case. The [Gaming brief](#i16-gaming) gives you enough background.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, and ask for a reason with each request. Every number is invented for this case, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| What revenue means | Total revenue, from ads and in-app purchases |
| Is it real, and its shape | Finance and the ads dashboard agree, nothing changed in tracking. It slid over about 2 weeks and has been flat at the lower level since. The total is down 20% |
| The split | Ads are about two thirds (67%) of revenue and are down 30%. In-app purchases are flat |
| Outside factors | No rival launch, no festival effect. Similar across platforms and cities |
| Players | Daily players flat, sessions per player slightly up |
| Ad market | Price per ad impression flat, fill rate flat |
| Ads per player | Ads shown per daily player are down 30% |
| Ad settings | No configuration or frequency cap change |
| Releases | A release 4 weeks ago added a new way to play with friends, plus bug fixes that did not touch ads |
| The friends mode | About 40% of matches now happen there (four in ten). It shows no between-match ad |
| Ad formats | The between-match ad is about 75% of ad revenue; the rest is optional rewarded video |
| Classic mode | Ads per match flat |
| Revenue base | Not given at first: let them assume one and say it. If they ask twice, about ₹10 crore a month before the drop |

**Follow-up questions, one at a time.**

1. After the first split: "Before I give you more, what are your top two guesses?"
2. Once they land the cause: "Finance wants a number right now. Roughly how big is the loss, and where does it sit?"
3. When they propose an ad in friends mode: "How would the ad show up in a private room without ruining a game between friends?"

**Change one constraint.**

- After they pick a fix: "Product says friends mode is the best thing shipped this year. Retention is up and it is not going back." A strong candidate shows the plan never needed a rollback, keeps the mode free, and says what gives way first if the test shows friends are annoyed.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you draw the revenue tree before you guess, and turn each branch's change into its share of the total. Then whether your fix keeps the thing players like.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What revenue, is the drop real, and was it a cliff or a slide? | About a tenth |
| Draw the tree | Which branch carries the drop, and does its change explain the whole fall? | About a tenth |
| Commit to guesses | What are my top two causes, and why does the shape of the drop rank them? | About a tenth |
| Narrow | Is it fewer players, fewer ads per player or cheaper ads, and what would kill each cause? | About a fifth |
| Land and size | What is the cause in one sentence, and what is it worth per month? | About a sixth |
| Fix and test | Which option recovers the most without hurting what players love, and what makes me undo it? | About a fifth |
| Prevent and close | What check would have caught this in week one? | About a tenth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Bug or product change | Assume something broke, or a change in how the game is played | Using the shape of the drop to rank them before asking for more cuts |
| Volume or price | Ask for every cut at once, or pick the one that matters with a reason | Choosing the cut the timing of the drop points to, and saying why |
| Which fix | Roll the change back, charge for it, or add something lighter | A fix that recovers revenue without taking away what players came for |
| How hard to monetise | Win back the whole gap, or part of it | A target below full recovery, with retention as the number that overrides revenue |

### 4. Numbers worth reaching for

- Ads = daily players x matches per player x ads per match x price per ad.
- A branch's share of the total: the branch's share of revenue x its own percentage change.
- The cause's size: the share of play where the change applies x the share of ad revenue it removes.
- Money at stake: monthly revenue x the fall, and how it grows if the change spreads.

### 5. Where strong answers tend to land

Strong answers tend to split revenue into its sources and check which one carries the whole fall before they guess. They walk down that branch one factor at a time, players, then volume, then price, and stop where something moved. Then they ask what changed in how people play, and test the suspect against a part of the game that did not change. Their fix wins back part of the money while protecting whatever keeps players around, and they refuse to make a feature players like worse to close the gap.

### 6. Traps

- Guessing before the tree: split revenue first, or every hypothesis is a coin toss.
- Treating a branch's fall as the total's fall: convert the part's percentage into a share of the whole.
- One hypothesis and no kill check: say what result would rule each cause out, cheapest test first.
- No money figure: assume a base out loud and size the loss in rupees.
- Fixing revenue by making a feature players like worse: protect retention first and let revenue be the second check.

### 7. Check yourself after you try it

- Did I draw the revenue tree before asking for cuts?
- Did I tie the falling branch to the 20% headline in one sum?
- Did I commit to ranked guesses with a reason?
- Did each cause get a result that would kill it?
- Did I size the loss in rupees from a stated base?
- Did I say which player number would make me pull the fix, even if revenue recovered?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Asks about rivals, festivals and cities before splitting revenue | A tree first, the falling branch tied to the headline, then a check that could have killed the cause |
| Metric judgment | "Get revenue back up" | An outcome metric tied to the broken branch, with guardrails on what players value that override it |
| Execution | "Put ads before every match and monitor" | A test on a random share of players, a target with a date and a stop number |
| Communication | Never says what the loss is worth | States cause, size and fix in one line when finance asks |
| Curiosity | Stops at the first branch that moved | Keeps cutting until one slice holds the fall, and checks a slice that did not change |

::: sources
Built on:
- ISB BTC Handbook
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook, mobile gaming root cause prompt; page not yet confirmed
