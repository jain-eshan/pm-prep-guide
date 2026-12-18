---
id: ixigo-train-bookings-vs-irctc
slug: ixigo-train-bookings-vs-irctc
title: "Find why train bookings grew slower than IRCTC's this festive season"
section: practise
group: cases
order: 45
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "An ixigo root cause case: train bookings lag IRCTC's own growth over the festive season, and you trace the gap to one step, size it and fix it inside what ixigo controls."
prereqs: [b8-rca, i20-travel-hospitality]
related: [b8-rca]
tags: [case, travel, trains, rca, funnel, festive]
type: rca
question_type: rca
industry: i20-travel-hospitality
companies: [ixigo, IRCTC]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Find why train bookings grew slower than IRCTC's this festive season

IRCTC's own volumes grew much faster than ixigo's bookings did. Why? You'll practise splitting a growth gap into demand and conversion, finding the one step that opened it, and sizing it against the headline. IRCTC (Indian Railway Catering and Tourism Corporation) runs India's rail ticketing; ixigo sells through it. It takes 30 minutes: read the prompt, close the page and answer out loud for 25, then work through the guide. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Train bookings on ixigo grew far slower than IRCTC's own volumes this festive season. Find out why."

**Setting.** ixigo, the travel app that books train tickets through IRCTC. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. The [Travel and hospitality brief](#i20-travel-hospitality) explains how online agents sell rail tickets.

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number and rule here is invented for this case, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| The metric | Confirmed bookings on both sides, same definition and window as last year |
| The growth numbers | ixigo up about 8%, IRCTC up about 20%, over the 6-week festive window against last year |
| Sudden or gradual | A step. The gap opened when booking started for the first festival dates in early September |
| Visits and searches on ixigo's train pages | Up about 15% |
| A cut by how far ahead people book | The gap sits on bookings made on opening day, 60 days ahead, for festival dates. Later and non-festive bookings grow in line with IRCTC |
| What changed around then | IRCTC now needs an Aadhaar-verified account for opening-day bookings, on every platform. ixigo rebuilt its IRCTC login step in August |
| Seat supply on opening day | Flat against last year |
| Verified and unverified users (give only if they name the data and the split they want) | About 33% of opening-day users are unverified, mostly on Android. They are sent to IRCTC's page inside an in-app browser to verify. About 90% of them do not complete a booking |
| Opening day's share of festive volume | About 40% |
| Anything else | "Assume it is flat, nothing unusual there." |

**Follow-up questions, one at a time.**

1. When they name a likely cause: "Say it is tomorrow morning. Which table, which split?"
2. Once they land on the handoff: "Could those users simply be booking on IRCTC instead of giving up?"
3. When they propose a fix: "What number tells you it worked, and what number makes you roll it back?"

**Change one constraint.**

- About 20 minutes in: "The festival season is over. The next peak is year-end, in five weeks. Engineering has two weeks and no app release." A strong candidate drops everything that needs a release and keeps what works from the server. They move the effort to before the next opening dates and change the metric to match.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Before you guess anything, do you split the gap into demand and conversion? The interviewer is looking for that first, and then for a check next to each cause that could prove it wrong.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Are both numbers measured the same way, and did the gap open on a date or drift? | About a tenth |
| Split the metric | Did fewer people arrive, or did fewer of them book? | About a tenth |
| Find the slice | Which slice of bookings explains the gap: when booked, which users, which platform? | About a fifth |
| Hypotheses | What changed in that slice, and what would confirm each cause or rule it out? | About a fifth |
| Land and size | Does my cause explain the whole gap in round figures? | About a tenth |
| Act | What do I fix now inside ixigo's control, and how do I prove it worked? | About a fifth |
| Close | Could I tell ixigo's head of trains the cause, how much of the gap it explains, and what ships before the next peak? | About a tenth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Where to start | The market, a competitor or a regulation first, or a split of the metric | You split bookings into visits and conversion, so one answer closes the demand question |
| What to blame for an outside change | The change itself, or how ixigo's own flow handles it | You compared how ixigo and IRCTC each did under the same change before blaming it |
| How many causes to carry | One favourite, or a ranked few | You carried two or three, and for each you said what would confirm it and what would rule it out |
| When the fix happens | After users drop off, or before the moment that matters | It's timed before the next opening date, because seats go fast once booking opens |

### 4. Numbers worth reaching for

- The gap in points: IRCTC growth minus ixigo growth.
- Conversion change: bookings growth set against visits growth.
- Share of the gap explained: opening day's share of volume x share of opening-day users affected x share of them lost.
- The prize of a fix: the same chain, with the share lost before and after the fix.

### 5. Where strong answers tend to land

Strong answers tend to settle the demand question with one split before listing causes, and then split bookings along whatever matches the date the gap opened. When an outside change turns up, they compare how ixigo and IRCTC did under it before blaming it. Once a cause is sized against the whole gap, they fix what ixigo controls, and time it before the next peak, because users who have already left won't see it. They leave out work, such as tracking or attribution, that doesn't touch the step where people drop.

### 6. Traps

- Listing outside causes first: split the metric and let the numbers close the outside branch.
- One hypothesis carried to the end: have two or three, and say what would rule each one out.
- Blaming an outside change: first check whether IRCTC grew under it.
- Help that arrives after people give up: on high-demand days, ask how fast seats go and time the help to match.
- A stop number that only says it failed: make it a rollback trigger with a unit and a window.

### 7. Check yourself after you try it

- Did I check the definition and ask whether the gap was a step or a drift?
- Did I split bookings into visits and conversion before listing causes?
- Did each hypothesis have a check that would confirm it and one that would rule it out?
- Did I name the table and the split I would pull tomorrow?
- Did my sized cause add up to the headline gap?
- Did my fix touch the step that loses users, and did I name the fall in bookings that would roll it back?
- When the constraint changed, did I keep only what ships without a release?
:::

## Score yourself

This is a root cause case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Asks about regulation, rivals and flights in turn, with no split | Separates visits from conversion, splits along the date the gap opened, and each answer decides the next question |
| Metric judgment | "Bookings should go back up" | A metric on the step that broke, with a baseline, a target and an error-rate guardrail |
| Execution | "Fix the login and monitor" | What ships now and what ships next release, a holdout, and the number that triggers a rollback |
| Communication | Carries a hunch for ten minutes without saying how sure | States the cause in one line, a confidence level and what would change it |
| Curiosity | Accepts an outside change as the cause | Asks why IRCTC grew under the same conditions |

::: sources
Built on:
- An original prompt with invented case data
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
