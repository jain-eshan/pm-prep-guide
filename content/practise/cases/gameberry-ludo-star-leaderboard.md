---
id: gameberry-ludo-star-leaderboard
slug: gameberry-ludo-star-leaderboard
title: "Build a leaderboard for Ludo STAR that grows revenue"
section: practise
group: cases
order: 1
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A design case at Gameberry Labs: turn a CEO's request for a leaderboard in Ludo STAR into a feature that moves revenue, and train tying every idea to the term of the revenue equation it moves."
prereqs: [b2-product-design, i16-gaming]
related: [b2-product-design]
tags: [case, gaming, casual-games, monetisation, ads, retention]
type: design
question_type: design
industry: i16-gaming
companies: [Gameberry Labs]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Build a leaderboard for Ludo STAR that grows revenue

After this case you can turn a vague "grow revenue" request into an equation, and design a feature that moves one named term of it. It takes 30 minutes: read the prompt, close the page and answer out loud for 25, then work through the guide. A friend playing the interviewer opens the kit; you do not.

## The prompt

> "You are the PM for Ludo STAR at Gameberry Labs. The CEO wants a leaderboard in the game, and wants it to grow revenue. How would you go about it?"

**Setting.** Company: Gameberry Labs. An original case written for this guide. Give yourself 30 minutes, the length of a typical campus case. The [Gaming brief](#i16-gaming) covers how free-to-play games earn.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case.

| If they ask about | Tell them |
|---|---|
| Ranking that exists today | A global leaderboard in a sub-tab. About 5% of daily players open it in a week. Clubs and tournaments exist too |
| How the game earns | Free to play. Ads are about 60% of revenue, in-app purchases about 40%. No real-money play and no cash prizes |
| Ads and purchases | Ads show between matches; rewarded videos give an in-game reward for watching. Purchases are cosmetic dice and boards, and in-game currency |
| Scale | About 3 million daily players; about 2% pay; day-30 retention about 8% |
| Revenue per daily player | About ₹1 a day. Ads about ₹0.60 (about 6 ad views at about ₹0.10 each); purchases about ₹0.40 (2% pay, about ₹20 a day per payer) |
| Team and time | Six engineers, one designer, one analyst, 8 weeks |
| A revenue target | The CEO gave none. Let them set one |
| Player types | No split available. Ask what they would expect, and why |
| Matches per player per day | Not to hand. The analyst can pull it |

**Follow-up questions, one at a time.**

1. After they pick an idea: "Ludo is mostly dice. Why would a rank feel fair to someone who loses three in a row?"
2. On the mechanism: "Walk me through one player's week. Where exactly does each ad view or purchase come from?"
3. On metrics: "How could matches per day go up while the game gets worse?"

**Change one constraint.**

- Fifteen minutes in: "Analytics says 70% of daily players only ever play random opponents. No friends, no club." A strong candidate says exactly what this changes: any idea built on friends or clubs drops to a side bet, the pick is reshaped around strangers, and they name a test that could still prove the pick wrong.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you turn "grow revenue" into an equation before you design, and whether your leaderboard names the screen, the moment and the source of every ad view or purchase it creates.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What ranking already exists, how many use it, and what is the target? | About a tenth |
| Goal as an equation | Which terms make up revenue per daily player, and which can a leaderboard move? | About a tenth |
| Users | Which group of players, split by why they play, has the most room to move that term? | About a sixth |
| Problem | In one player's session, what moment loses the next match? | About a sixth |
| Ideas and pick | Do my ideas move different terms of the equation, and which wins on a stated criterion? | About a fifth |
| Mechanism and scope | What does the player see each day, and what is cut from version one? | About a tenth |
| Metrics and close | What do I steer by, what is the holdout, and what makes me undo it? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Ads or purchases | Build for payers, or for more matches and ad views | Sizing both terms in one line each and building for the bigger one first |
| Which players | Competitive players, social players, or casual players killing time | A group large enough to matter, with headroom, whose behaviour moves the chosen term |
| Global or reachable | A bigger global list, friends ladders, or small groups that reset | A rank the player can actually climb this week, and a reason it beats the list few people open |
| Fairness in a dice game | Ignore luck, or design around it | Scoring and timing that average out luck, shown plainly on screen, and nothing that touches a roll |

### 4. Numbers worth reaching for

- Revenue per daily player = ad views per player x ad rate + share of players who pay x spend per payer.
- The lift from each lever: a change in matches per day x the ad share of revenue, against a change in payer share x the purchase share.
- New revenue only: extra ad views and purchases minus ones that simply moved from elsewhere in the game.
- The baseline for matches per player per day, fetched, not guessed.

### 5. Where strong answers tend to land

Strong answers tend to size both revenue terms in a line each before designing, and let that sum decide which player behaviour to move. They choose players on size and headroom rather than on who sounds most competitive, and they design a rank the player can climb soon, on a screen they already see. They keep money away from outcomes, treat luck as a design problem, and test against a holdout long enough to outlast novelty.

### 6. Traps

- Designing before the equation: write how revenue is made, then say which term your idea moves.
- Pitching what already exists: ask what ranking is there and how many use it before proposing one.
- Two leaderboards that differ only in layout: make each idea move a different term or a different player.
- Pay to win: any purchase near a ranking must not change a roll. Say so before you are asked.
- A metric with no stop: name the holdout, its length, and the retention drop that makes you undo it.

### 7. Check yourself after you try it

- Did I write revenue per daily player as an equation before my first idea?
- Did I size both levers in round numbers and pick the larger?
- Did I choose one player group on stated criteria and keep it when the flip came?
- Did I describe one player's week down to the screen and the source of each ad view?
- Did I address luck and pay to win without being pushed twice?
- Did I name the retention fall, measured against a holdout, that would make me switch the leaderboard off?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "A leaderboard will drive engagement and revenue" | Revenue split into ads and purchases, both sized, and the build aimed at the bigger term |
| User-centricity | "Competitive players love leaderboards" | One group chosen on size and headroom, and one moment in a session where the next match is lost |
| Product taste | Two leaderboards that differ in layout | Ideas that move different terms, one picked on a criterion, with what is cut from version one |
| Communication | Ideas and metrics in no order, the given numbers never used again | A plan said once, given figures reused, and a close in the same order as the plan |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::
