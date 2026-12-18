---
id: opentable-post-booking
slug: opentable-post-booking
title: "Improve the worst moment after a diner books on OpenTable"
section: practise
group: cases
order: 34
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "An OpenTable improvement case: define the time after a booking, decide which moment is worst and why, then fix it and measure it, training you to pick on a stated criterion."
prereqs: [b3-product-improvement, i05-food-delivery-restaurants]
related: [b3-product-improvement]
tags: [case, restaurants, reservations, no-shows, marketplace, two-sided]
type: improvement
question_type: improvement
industry: i05-food-delivery-restaurants
companies: [OpenTable, WeRize, DoorDash]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Improve the worst moment after a diner books on OpenTable

"Worst" is a vague word, and the prompt leaves you to decide what it means. You'll practise turning it into a rule you can defend, then improving the moment it picks for OpenTable diners and hosts. Give it 30 minutes, and answer out loud before you read past the prompt. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "How would you improve the worst post-booking experience for OpenTable?"

**Setting.** OpenTable, the restaurant booking app. Reported on Aced by candidates at WeRize and DoorDash.[^1] Take 30 minutes, the length of a typical campus case. For how restaurants think about tables and covers, read the [Food delivery and restaurants brief](#i05-food-delivery-restaurants).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case and the numbers agree with each other. Only the recent news row is real. The prompt hides three asks: define post-booking, decide what is worst and how, improve it. Probe each once.

| If they ask about | Tell them |
|---|---|
| The product and market | OpenTable, US, on iOS, Android and web |
| What counts as post-booking | Everything from a confirmed booking until the diner leaves the table. The restaurant's side counts too. They scope it |
| The goal | Hold it until asked. Then: booked seats that turn into seated diners first, diners booking again second |
| Who pays | Restaurants pay a subscription plus a small fee per seated diner. Diners book free |
| Team and time | One PM, one designer, four engineers, one analyst. First version in six months. No hardware, no extra budget |
| What happens to 100 bookings | 79 seated on time; 4 seated late; 7 cancel more than 24 hours ahead; 4 cancel inside 24 hours; 6 no-show. So 83 are seated. Restaurants refill 3 of the 10 late empties, so 7 tables are lost |
| Who books | Groups of 6 or more: 15% of bookings, about a third of seats, 12% no-show, average group of 8, about half change headcount in the last 48 hours, one organiser holds the booking and the card. Regulars: 25% of bookings, average party of 3, 3% no-show, most likely to complain about waiting. Occasional parties of 1 to 4: 60%, average party of 2.5, 6% no-show |
| Changing or cancelling | 18 of 100 bookings touch it; 40% of those end as a phone call, because the app cannot change party size |
| Fees | 5 of 100 bookings are charged a no-show fee; 25% of charged diners do not book again within 90 days, against 12.5% for everyone |
| Waiting at the host stand | 18 of the 83 seated diners wait more than 10 minutes past their time; they rebook about 15% less often |
| What diners complain about | Waiting at the host stand 34%; could not change the booking or surprised by a fee 22%; could not find the place or parking 15%; annoying reminders 9%; other 20% |
| Baselines, only in the metrics stage | Seat fill for groups of 6 or more 84%; diners who book again within 90 days 41%; a table released more than 3 hours ahead gets refilled 30% of the time, inside 3 hours 8% |
| The host | On a Friday night the host seats, answers the phone and handles walk-ins at once. Hosts will not adopt any step that adds seconds during service. A phone cancellation is updated by hand |
| Recent news (only if they ask about the market) | Reported on 14 January 2026: OpenTable began charging restaurants a 2% service fee on no-show charges and deposits, which restaurants can absorb or pass on to diners.[^2] Ask what it changes. Do not mark anyone down for not knowing it |

The tension is on purpose: waiting is the top complaint, while late changes lose the most seats and do the most damage to rebooking. Either pick can win. Judge how they decide.

**Follow-up questions, one at a time.**

1. If the problem sentence has the fix inside it: "Say the problem as one sentence, without a solution in it."
2. If they pick against the top complaint: "Your own data says waiting is the top complaint. Why not that one?"
3. After the pick: "On the day, a group drops from eight to five. What does the host see, and what happens to the three freed seats in the next ten minutes?"

**Change one constraint.**

- After the pick: "Engineering says there is no change to the host's system for six months. Only the diner app can change." A strong candidate keeps the problem, finds the cheapest version that still tests the idea on the diner side and says what it loses. If their pick never touched the host, use "Legal says no fee or deposit rule can change this year" instead.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

The interviewer checks whether you define "worst" before you pick it, and whether that definition has anything to do with how OpenTable earns money. The prompt also has three asks, and they'll notice if you only answer two.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and scope | What does post-booking cover, and who pays OpenTable for what? | About a tenth |
| Goal | Which one outcome matters here, and why that one? | About a twentieth |
| Users | Who is in the picture, and which group, split by behaviour, do I design for? | About a sixth |
| Journey and worst moment | What are the moments after booking, and by what rule is one the worst? | About a sixth |
| Solutions and first version | Which ideas fail for different reasons, which one ships first, and what is dropped? | About a quarter |
| Metrics and test | What number moves only if this moment gets better, and how do I test it fairly? | About a sixth |
| Close | Would the interviewer know which moment I picked, by what rule, and what it asks of the host? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Diner or restaurant | Design for the diner, for the host, or both | You picked one side with a reason, and checked that the other side isn't hurt |
| What "worst" means | The most common complaint, or how bad it is times how often, tied to seats | You said the rule before the pick, so the pick follows from it |
| Which moment | Waiting at the stand, late changes and cancels, or fee surprises | Your rule ranks it first, and you can say why the others rank lower |
| How to test | Randomise diners, or randomise restaurants | You randomised by restaurant if the change touches what the host sees |

### 4. Numbers worth reaching for

- Seats lost per 100 bookings: late cancels plus no-shows, minus the ones the restaurant refills.
- Weight of a segment: its share of bookings x its average party size x its no-show rate.
- Seats a fix wins back: empty seats in the target group x the share your fix prevents x adoption.
- A guardrail threshold: how many extra late cancels would eat the gain you expect.

### 5. Where strong answers tend to land

Strong answers tend to set a rule for "worst" that counts filled seats and rebooking, then let the rule choose the moment, and they defend the choice if the loudest complaint is a different one. They describe one kind of diner whose behaviour drives that moment, and design around what that diner actually does. They keep the host's Friday night free of new steps. They don't fix a fee by adding another fee, and they say what they would watch so that problems don't just move later in the evening.

### 6. Traps

- Picking the top complaint because it is on top: say your rule for "worst" first, then apply it.
- A problem sentence with the fix inside it: describe what goes wrong for the person, with no feature named.
- Adding work for the host: check every idea against a host who has no spare seconds.
- A metric that rises while diners suffer: blocking cancels lifts seated share and kills trust, so pair it with a guardrail.
- Randomising diners for a host-side change: the host sees both groups, so randomise by restaurant instead.

### 7. Check yourself after you try it

- Did I say what post-booking covers?
- Did I state how I judged "worst" before I picked?
- Did I pick one user group on a reason tied to the goal?
- Did my ideas fail for different reasons, so that dropping one still left a real choice?
- Did I explain what the host sees when my feature runs?
- Did my metric count seats or rebookings won back, with a guardrail that catches cancellations simply moving later?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Practise whatever scored lowest next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "OpenTable wants happy diners" | Ties the goal to how OpenTable gets paid, and says why that outcome comes first |
| User-centricity | Segments by age or city | Segments by behaviour and picks one group on a reason tied to the goal |
| Product taste | Three screens of one app idea | Ideas that fail for different reasons, a clear first version and what is dropped |
| Metrics | "We will track engagement" | A metric with a formula and baseline, a derived target and a guardrail with a reason |
| Communication | Defends the pick only after the second push | States the rule for "worst" before the pick and keeps the pick under pressure |

::: sources
Built on:
- Aced question 1969
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
:::

[^1]: Aced question 1969, [aced.io](https://www.aced.io/questions/1969)
[^2]: Philadelphia Inquirer, 14 January 2026, [OpenTable service fee on no-show penalties and deposits](https://www.inquirer.com/food/restaurants/opentable-service-fee-no-show-restaurant-reservation-20260114.html)
