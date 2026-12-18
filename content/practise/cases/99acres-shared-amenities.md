---
id: 99acres-shared-amenities
slug: 99acres-shared-amenities
title: "Design a product for using and managing shared amenities in a housing society"
section: practise
group: cases
order: 11
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A design case reported at Flipkart, set at 99acres: a product that lets owners in a gated society book and use the gym, garden and clubhouse."
prereqs: [b2-product-design, i25-jobs-realestate-home-services]
related: [b2-product-design]
tags: [case, real-estate, community, booking, retention]
type: design
question_type: design
industry: i25-jobs-realestate-home-services
companies: [99acres, Flipkart]
difficulty: 1
round_length: campus 30
source: aced
answer_status: none
---

# Design a product for using and managing shared amenities in a housing society

You get a whole housing society and every shared space in it, which is far too much for one answer. You'll practise getting that down to one user and one busy hour. It takes 30 minutes, plus about 10 to score. Answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "You are a product manager at 99acres. Design a product that lets apartment owners access and manage the use of shared amenities in their complex, things like the gym, the garden and the book club."

**Setting.** Reported at Flipkart as a PM interview question.[^1] This version moves it to 99acres, Info Edge's property portal. Take 30 minutes, the length of a typical campus case. If you don't know how property portals earn, read the [Jobs, real estate and home services brief](#i25-jobs-realestate-home-services) first.

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case except the quarterly loss, which carries a footnote. The two committee rows test whether the candidate thinks of the committee, so give them only on a direct question.

| If they ask about | Tell them |
|---|---|
| New app or part of 99acres | A new module inside the 99acres app |
| The goal | "We meet owners when they buy or rent, then we lose them. We want them coming back after the deal, so we are where they go when they sell or rent out" |
| Money | Not in version one |
| Market and housing type | Gated societies in the big metros with 100 flats or more. Pick the city |
| Size of a society | About 300 flats |
| Team and time | One squad, 6 engineers, 6 months to a pilot |
| How it works today | Committee volunteers run bookings on WhatsApp groups and a paper register at the clubhouse |
| Existing apps | Many societies already use a society app for visitor entry and maintenance dues. No names, no numbers |
| Gym | Holds about 25 people at a time. Peak hours are 6 to 9 in the morning and 6 to 9 in the evening |
| No-shows | About 20% of peak gym bookings on the WhatsApp list are never used |
| Tenants | "Your call" |
| Who decides what the society uses (only if asked directly) | The managing committee. Nothing goes society-wide without them |
| The committee's biggest headache (only if asked directly) | Disputes: the clubhouse gets double-booked and people overstay gym slots |
| Research or data | "You have no data today. What do you think?" |
| Recent news (only if they ask about the market) | On 28 Oct 2026 Info Edge reported that 99acres' quarterly loss narrowed to about ₹1.6 crore.[^2] Do not mark anyone down for not knowing it |

**Follow-up questions, one at a time.**

1. In problems, while they are fluent: "Sorry, quick one. Whose problem is that, the resident's or the committee's?"
2. Right after their pick: "Walk me through what happens at the gym door at 7 am when it is full and someone walks in without a booking."
3. In metrics: "Earlier you said the goal was [their words]. How does this metric show that?"

**Change one constraint.**

- After they describe version one: "A few pilot committees say they will not ask residents to install one more app. What now?" A strong candidate no longer asks residents to install an app. They offer a link or a page, or work through the society app people already have, and they keep 99acres' login and the relationship with the owner.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

The interviewer wants to know whether you can explain why a property portal would build a society product at all. They're also watching for whether you notice that the person who feels the pain and the person who decides to adopt it are different people.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Why would 99acres build this, and what can I not do in version one? | About a tenth |
| Goal | What owner behaviour tells 99acres this worked? | About a fifteenth |
| Users | Who uses the amenities, who runs them, and whom do I pick? | About a sixth |
| Problems | What goes wrong at a real amenity on a real morning, and whose problem is it? | About a sixth |
| Solutions | Which ideas would change a crowded hour at an amenity, and which one do I build first? | About a quarter |
| Metrics and risks | What counts as a visit that happened, what target, and when do I stop? | About a sixth |
| Close | If the society secretary asked what I would pilot first, what do I say in two sentences? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Which user | Peak-hour working residents, the committee, retirees and parents, tenants | You've said why: frequent users if the goal is weekly return, or the committee if adoption is the blocker |
| Which amenity first | All of them, or one | Your reason is about when demand outruns supply, and you checked it against the numbers you asked for |
| Screen or enforcement | A booking screen, or a rule that works at the door | Your design says what happens to a walk-in, a no-show and an overstay |
| A new app or not | Ship a module and expect residents to install it, or meet them where they are | You've said what a resident must do before a first booking, and what 99acres keeps either way |

### 4. Numbers worth reaching for

- Peak supply: gym capacity x peak hours a day, against flats in the society.
- A weekly-use target: share of flats with at least one real visit a week, turned into residents per week and checked against that capacity.
- Peak spots lost to no-shows, and how long a booked spot is held before it goes to someone waiting.

### 5. Where strong answers tend to land

Strong answers tend to ask why 99acres would care about owners between deals before they pick anyone, and then settle on a user whose habit fits that goal. They place the pain at a particular hour of the day, and they check their design against the person who turns up without a booking. They find out who decides whether a society takes up a product before they design it. When they get to metrics, they leave out downloads and bookings that never became visits.

### 6. Traps

- A problem sentence with the fix inside it, like "there is no booking system": describe what happens to the person instead.
- A booking screen with no answer for the door: what happens to a walk-in when the gym is full?
- Designing only for residents: ask who decides whether the society takes it up before you design.
- Covering every amenity: the gym and the book club fail in different ways, so pick one and say why.
- Downloads or bookings created as the metric: count visits that happened, with a target and a stop number.

### 7. Check yourself after you try it

- Did I ask why 99acres wants this before I picked a user?
- Did I pick one user with a reason tied to the goal?
- Did I find out who decides whether the society adopts it?
- Did I say the problem in one sentence with no fix inside it?
- Could I explain what happens at the gym door when it is full?
- Did my metric count visits that happened, with a weekly number I would call success?
:::

## Score yourself

This is a product design case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Practise whatever scored lowest next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Residents will love it" with no link to 99acres | Ties the product to what 99acres gains between deals, and sizes the pilot to match |
| User-centricity | Lists four groups and designs for all of them | Describes one user by when and how often they use an amenity, and deals separately with who decides adoption |
| Product taste | Three booking screens with different colours | Ideas that differ in how they work, one pick, and an answer for the moment the plan breaks |
| Communication | Rebuilds the product when the constraint changes | Takes the change in two sentences: what stays, what moves and why |

::: sources
Built on:
- Aced question bank
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
:::

[^1]: Aced question 4399, [aced.io](https://www.aced.io/questions/4399)
[^2]: [Online Marketplaces, Info Edge Q2 FY27 results, 28 Oct 2026](https://www.onlinemarketplaces.com/articles/info-edge-q2-fy27-99acres-loss-narrows-to-inr-1-6-crore-as-revenue-rises-17/)
