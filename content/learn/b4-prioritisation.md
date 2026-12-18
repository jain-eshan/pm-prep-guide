---
id: b4-prioritisation
title: Prioritisation
section: learn
order: 6
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-09
edited: 2026-12-18
answer_status: draft
summary: Set the goal first, score or sort with the data you have, say what you'd cut, and re-plan when the interviewer changes a constraint.
prereqs: [a2-toolkit, b2-product-design]
group: question-types
question_type: prioritisation
related: [r2-prioritisation-and-delivery-frameworks, b3-product-improvement, b5-execution-toolkit, b6-metrics]
tags: [prioritisation, rice, ice, moscow, kano, value-effort, cost-of-delay, trade-offs, stakeholders, saying-no]
---

# Prioritisation

It's easy to answer "which feature first" by naming a framework and filling in scores, and then find you can't explain the order when the interviewer changes one number. This page shows you how to set a goal, pick a ranking method that suits the data you have, say what you're cutting, and re-plan when the constraints change. It also covers "what would you drop". Allow about 20 minutes, and come back for the practice prompts during the week.

::: try
**Test yourself first.** A clinic-appointment app for Tier 2 and Tier 3 towns has eight feature ideas and two engineers for one quarter. Your manager says, "Pick the first three." Give yourself 60 seconds. Before you name any feature, write down two things: the one question you would ask, and, in one sentence, how you would decide. Do not use the name of any framework.

The worked answer below uses the same app. Check whether the first thing you wrote was a score or a goal.
:::

## What the interviewer is testing

Prioritisation is choosing what to do first when you can't do everything, and you can't choose well without a goal. A scoring tool won't decide for you. I think its main use is that it writes your reasons down, so other people can argue with them. Without a shared method the loudest voice tends to win.[^1][^2]

What gets scored:[^3][^2][^4]
- **Goal first.** You ask what winning means this quarter, or pick a goal and defend it, before you score anything.
- **Method.** You choose a tool that suits the data you have and can say why you left the others.
- **Honest numbers.** You call a guess a guess, and you know which input would change the ranking.
- **Cuts.** You say what you are not doing and what that costs.
- **Re-planning.** When a constraint changes, you rework the plan out loud.

## The approach

```diagram
type: flow
title: Prioritising in seven moves
steps:
  - Goal | What winning means this quarter
  - Options | A clean list, all the same size
  - Criteria | The few things that decide
  - Method | Score, sort or classify, matched to your data
  - Stress test | Change one input, see what flips
  - Decision | Order, cuts and what moves when
  - Defence | Push-back, and saying no
```

### 1. Fix the goal

Ask what the company is trying to move this quarter. If the interviewer says "your call", choose one metric and say what you are setting aside. You need this first because the same list ranks differently under different goals.

When two options each win on something, pick the one that fits the company's current strategic goal, and ask the interviewer what that goal is.[^5][^6] If the company runs [OKRs](#r2-prioritisation-and-delivery-frameworks~okrs) (objectives and key results, the few measurable targets a team commits to), ask which key result your team owns.[^7]

Gibson Biddle, who has led product at Netflix and Chegg, has a chief executive and a finance head put growth, engagement and monetisation in order before anyone argues about features.[^8] Matt LeMay adds that you "can't really prioritize effectively" without a clear and specific sense of what impact means.[^9] So state impact in the unit of the goal, such as users converted.

::: say
"Before I rank anything, what is the team measured on this quarter? If it's open, I'll pick completed visits, because a booking that ends in a no-show helps nobody."
:::

### 2. Make the options comparable

List candidates of roughly the same size and time frame. If you put a button change and a platform rebuild on one list and score them together, you get nonsense that looks precise.

Then add the options people leave out: doing nothing, a test first, [buying or partnering](#r2-prioritisation-and-delivery-frameworks~build-buy-or-partner), and [tech debt](#r2-prioritisation-and-delivery-frameworks~tech-debt), meaning old shortcuts in the code that now slow the team. To put a price on debt, use its symptom, such as days lost in each release. Vijay Iyengar's teams at Mixpanel aim for a deliberate mix of bold bets, small improvements and debt work.[^10]

::: say
"I'll treat each of these as something we could ship this quarter, and add one option: test the riskiest idea by hand first."
:::

### 3. Choose the criteria

Ask what would show that an option moves the goal. I'd keep to three criteria: impact, effort (sized by engineering) and confidence in your evidence. Add a fourth only when the case needs it, such as risk for payments or patient safety.

Decode and Conquer uses revenue, user satisfaction and ease of building, and defends a rough process over none because it forces you to say what matters.[^4] Say your criteria aloud and ask whether anything is missing. 

::: say
"I'll judge these on three things: movement in completed visits, effort, and how sure I am. Is there anything you'd add?"
:::

### 4. Match the method to your data

Pick the tool by what you don't know yet.[^11][^12][^13]

| Your situation | Reach for | Say this risk aloud |
|---|---|---|
| Six to twelve options, no numbers, two minutes | [Value vs effort grid](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid) | "Value" can mean several things, so tie it to the goal |
| Mature product, usage data in hand | [RICE](#r2-prioritisation-and-delivery-frameworks~rice): Reach × Impact × Confidence ÷ Effort | Big uncertain bets sink |
| Early product, many small experiments, no reach data | [ICE](#r2-prioritisation-and-delivery-frameworks~ice): Impact, Confidence, Ease | Inflated confidence, and easy items win |
| Date fixed, scope can flex | [MoSCoW](#r2-prioritisation-and-delivery-frameworks~moscow): Must, Should, Could, Won't | Everything becomes a Must |
| Someone says "users will love it" | [Kano](#r2-prioritisation-and-delivery-frameworks~kano): basic, performance, delighter or indifferent | Today's delighter is tomorrow's basic |
| Several criteria and a group that must agree | [Weighted scoring](#r2-prioritisation-and-delivery-frameworks~weighted-scoring) | The weights are the real decision |
| You can survey users on the results they want | [Opportunity scoring](#r2-prioritisation-and-delivery-frameworks~opportunity-scoring) | Stated importance runs high |
| A date or a running loss decides | [Cost of delay](#r2-prioritisation-and-delivery-frameworks~cost-of-delay-and-wsjf), what each month of waiting loses you | The estimate is invented, so give a range |

If you don't have many numbers, I'd go through the list twice. Sketch the grid to cut it to three to five, then score those on what you have. Say in one clause why you skipped a tool: "I skipped Kano because I'm not surveying anyone." Darius Contractor and Alexey Komissarouk do something similar at work. They rate every idea small, medium or large first, then spend about 30 minutes each on the few that look best, and that half hour often changes the order.[^38]

```diagram
type: matrix
title: Value vs effort for the clinic app (illustrative)
x: Effort to build
y: Value for completed visits
quadrants: [Quick wins, Big bets, Fill-ins, Time sinks]
items:
  - Reminders | 0.15 | 0.9
  - UPI booking token | 0.35 | 0.7
  - WhatsApp booking | 0.6 | 0.8
  - Video consultation | 0.9 | 0.55
  - Ratings | 0.15 | 0.2
  - Lab test booking | 0.7 | 0.3
```

Here's what I'd remember about each of the common ones:

- **Grid.** Books name the boxes differently, and "value" may mean user, business or strategic value, so say which.[^14][^15]
- **RICE.** Reach counts people touched in a period and Impact is how much each one moves. Mixing them up is the commonest error.[^16] Scales differ between books, so state yours and your unit of effort.[^17][^18] An ISB course warns that whoever wants a feature guesses effort low and reach high, and that "Confidence is where politics hides".[^19]
- **ICE.** Sean Ellis built it so people could submit ideas and learn why one was not chosen.[^20][^21] Some books multiply the scores and others average them.[^22][^23] Watch the confidence score. Itamar Gilad notes people give themselves 8 out of 10 on gut feeling, and his confidence meter gives opinion little credit.[^24]
- **MoSCoW.** Use it to set the scope of one release. It's a poor way to sort everything waiting to be built.[^25]
- **Kano.** It asks what kind of value a feature gives. A delighter pleases because nobody expected it, a basic is noticed only when missing, and delighters turn into basics.[^26]

Weighted and opportunity scoring both need work before you start, because you have to agree the weights or run the survey before you can score.[^27]

### 5. Stress test the ranking

Change one input and see what happens to the order. Halve a confidence, double an effort, or swap the goal. If the top item stays on top, say so. If it doesn't, say how you would learn the real number. Five customer calls or a small test can check a doubtful number.

I'd watch for two problems here. One is that RICE buries big ideas whose confidence and effort are unclear. Iyengar's fix is to "ignore the C and E for a little longer than it's comfortable", try the idea with engineers and designers for a week, then score again.[^10] The other is that quick wins crowd out everything else. Shreyas Doshi compares two ways of deciding. Return on investment favours whatever takes little time. Opportunity cost asks whether this is the best use of your time, and may pick one unclear bet over five sure ones.[^28]

::: say
"This one scored low because I'm unsure of it, and its value could still be high. Here's the cheap test I'd run before dropping it."
:::

### 6. Decide, then put it in order

Tell them what goes first, what is next, what you are not doing, and what would change your mind. Choose a set of items that fits the capacity, and leave some slack.

The most important item isn't always the one that happens first, so you need a ranking and then an order of work. I'd order it like this:

1. Anything with a fixed outside date, scheduled backwards from the date.
2. Dependencies: if the third item needs the fifth, the fifth moves up.
3. A cheap test for a doubtful bet, early enough to change the plan.
4. One quick win. The ISB course puts it bluntly: a PM with no release for months is first on the list when cuts come.[^19]
5. The big bet, in phases.

Show it in now, next and later columns, and put dates only on the items that have one. One casebook's Swiggy answer ends this way, at 3, 6 and 18 months.[^29] Jiaona Zhang adds that a spreadsheet of impact and effort is not a [roadmap](#r2-prioritisation-and-delivery-frameworks~roadmap), because people need themes and a reason for the work.[^30]

Before you commit to a big bet, say how it could fail. You can do a [pre-mortem](#r2-prioritisation-and-delivery-frameworks~pre-mortem) aloud in thirty seconds: "If this misses, the likeliest reason is that clinics ignore it, so I'd watch weekly use."

### 7. Defend it, and say no

Interviewers push on the method, the numbers and the cut. If they ask about the method, say what data you have and which tool you would use with different data. If they question a number, admit it's the input you trust least and give the test. If they ask "why not all of them", show the capacity and what one more item would push out.

Sooner or later someone asks "Why is my feature not on the list?" Start with the goal behind their request, and show them what moves down if theirs moves up. Then offer a smaller step, a later date or a test, and say what evidence would change your mind. The IIM Ahmedabad book says openness builds trust "even when you have to say no".[^6]

It helps to know who you're talking to. A [stakeholder map](#r2-prioritisation-and-delivery-frameworks~stakeholder-map) shows who has power and interest. When the fight is about who decides, suggest a [RACI or DACI](#r2-prioritisation-and-delivery-frameworks~raci-and-daci) chart of roles. For sales requests, Jason Lemkin suggests giving the head of sales a fixed quarterly budget to spend as they choose.[^31]

::: say
"Video consultation is a strong idea, and I see why you want it. Our goal this quarter is completed visits. Video helps a small group, about 3,000 bookings a month, and costs six person-months, or six months of one engineer's time, which is the whole quarter. Let's have three doctors try phone calls next month and see whether patients want it. If they do, it moves up."
:::

### When not to use a framework

I'd skip scoring when one option clearly wins, when a choice is cheap to reverse and a test is faster than a spreadsheet, or when the argument is about strategy, which no formula can settle.[^32] A payment bug on Android gets fixed whatever it scores.[^19] When every input is a guess, draw the grid, name the winner and move on.[^33]

## Worked answer

Prompt: "You are the PM of an appointment app used by clinics in Tier 2 and 3 towns. You have two engineers for one quarter, about 6 person-months. Here are eight ideas. What do you build first?" The shape follows a casebook answer that scores ideas on RICE and picks three.[^34] I've invented the numbers, and in an interview you would ask for real ones.

::: example title="Worked answer: Which features first for a clinic-appointment app"
**Goal.** "What is the team measured on this quarter? My call? Then I'll aim for completed visits, meaning appointments where the patient actually meets the doctor. A no-show leaves a slot empty, and clinics leave when slots sit empty. I'm setting aside new clinics and revenue per booking, and I'll watch cancellations and what patients pay."

::: why
The goal comes with a reason, and saying what's set aside shows it was a choice.
:::

**Options and method.** "I have booking logs, so I can estimate reach, and I'll use RICE. These are my assumptions until the data team checks them. Reach is the bookings a month each idea touches, on a base of about 20,000. Impact runs from 3, for a very large effect, to 0.25, for a tiny one. Effort is person-months."

| Idea | Reach | Impact | Confidence | Effort | RICE |
|---|---|---|---|---|---|
| Reminders (WhatsApp, SMS or an automated call) | 20,000 | 2 | 80% | 1 | 32,000 |
| Small refundable booking deposit, paid by UPI | 20,000 | 2 | 50% | 2 | 10,000 |
| Regional language screens | 12,000 | 1 | 80% | 2 | 4,800 |
| WhatsApp booking, no app install | 8,000 | 3 | 50% | 3 | 4,000 |
| Clinic queue dashboard | 15,000 | 1 | 80% | 3 | 4,000 |
| Doctor ratings and reviews | 20,000 | 0.25 | 80% | 1 | 4,000 |
| Video consultation | 3,000 | 3 | 50% | 6 | 750 |
| Lab test booking | 4,000 | 1 | 50% | 4 | 500 |

**Reading the table.** "Reminders win by a distance: cheap, wide and aimed straight at no-shows. The row I don't trust is WhatsApp booking. It could matter a lot to people who won't install an app, but nobody has tested it and the messaging integration is heavy. So for one week, receptionists take WhatsApp messages and key the bookings in by hand. If that works, I'd build a lighter version with the receptionist still confirming. Effort would fall to 1.5 and confidence rise to 80 percent, which scores 12,800 and puts it second."

::: why
The candidate scores honestly, and then doesn't let the formula bury an idea that could change the product.[^10]
:::

**What the table misses.** "My data only counts people who got into the app. Someone who can't read English may never have got in. For her, regional screens are a basic in Kano terms, something she'd only notice if it were missing, and the WhatsApp week reaches her without building screens. Also, a deposit may keep out the poorest patients, so I'd trial it in one town and watch the share of first-time patients."

**First plan.** "Reminders at 1, the lighter WhatsApp version at 1.5 and the deposit trial at 2 make 4.5 of 6 person-months. I keep 1.5 spare for the unexpected. Not this quarter: video, lab booking, ratings, regional screens and the queue dashboard."

**The interviewer pushes.** "Your 1.5 spare won't cover this. One engineer moves to a payments fix for the whole quarter. And a state health programme will list clinics only if your app supports a national health ID, about two person-months of work."

**The correction.** "Then the plan changes, though the scores don't. I have 3 person-months. Missing the programme means missing the clinics it brings, so the ID is a Must at 2, and reminders take the last 1. The deposit trial and the WhatsApp build move to next quarter. The manual WhatsApp week still runs, because it needs no engineering. On order: what is the programme's date? If it's at the end of the quarter, reminders go first. If 25% of the 20,000 monthly bookings are no-shows, that is 5,000 empty slots a month, and winning back one in five is about 1,000 visits for every month they are live. If the date is closer, the ID goes first. I now have no slack, and I'd tell the clinics team that."

::: why
The candidate didn't defend the first list. The capacity changed and a date appeared, so the plan and the order changed too.
:::

**Close.** "This quarter: the health ID and reminders, plus a week of WhatsApp by hand. Next quarter, if patients who book that way turn up, build the lighter version and trial the deposit. Not now: video, lab booking, ratings, regional screens, the queue dashboard. I'd reopen this if reminders win back far fewer than one no-show in five, or if the programme date moves."
:::

Now go back to your 60 seconds. Did you ask about the goal? Did you say what you would drop?

## Weak vs strong

| Weak | Strong |
|---|---|
| Starts with "I'll use RICE" | Starts with the quarter's goal |
| Scores with made-up precision | Labels guesses and shows what would flip the order |
| Reads a column from top to bottom | Fits a set into the capacity and checks dependencies |
| Keeps every option alive | Says what is cut and offers a cheaper version |
| Defends the first list | Re-plans when a constraint changes |

## Mistakes to avoid

::: trap
**Fake precision.** A score like 4,812 implies accuracy that guesses cannot support. **Fix:** round it, label your assumptions and show which input would flip the order.
:::

::: trap
**Framework before goal.** If you open with a tool's name, it sounds like you're filling in a template. **Fix:** say the goal and what you are setting aside, then pick the tool.
:::

::: trap
**Believing the top of the list.** Big uncertain ideas sink, and quick wins take all the time you have. **Fix:** find the high-value rows that scored low on confidence or effort, and look for a cheaper test.
:::

::: trap
**Everything is a Must.** Stakeholders will argue every item into the top MoSCoW bucket. **Fix:** cap Musts at capacity and write the Won't list.[^25]
:::

::: trap
**Defending the first answer.** If a new constraint arrives and you repeat your list, you sound rigid. **Fix:** say what changed (budget, deadline or goal) and re-plan aloud.
:::

::: trap
**A bare yes or a bare no.** A plain yes wrecks the plan, and a plain no annoys someone you'll need later. **Fix:** show what the request pushes out and offer a smaller step.
:::

## When the question changes

- **"Which feature first?"** In two to four minutes, give the goal, three to five options, one method, a stress test and the order of work.
- **"What would you cut?"** Rank by how little each item serves the goal, check what depends on it, and trim scope before quality. I'd also name one thing you won't cut, such as safety or a legal requirement.
- **Trade-off questions.** Decode and Conquer asks you to argue one side on whether Amazon should show display ads, then the other, without getting defensive.[^35] Give each side an argument with a metric, then say which you back and what would make you change your mind. Take a booking deposit: it cuts no-shows but may keep out the poorest patients, so try one town.
- **B2B (business to business).** Requests arrive attached to sales deals and the buyer is not the user. Budgets and a visible roadmap help.[^31]
- **Marketplaces.** Score the effect on each side.
- **AI features.** You won't know the effort until you've tested how good the model's output is, so question confidence hardest.[^24]
- **Healthcare and Tier 2 and 3 India.** Safety and legal rules are Musts whatever they score. Count the people your data can't see, and expect cheap phones and patchy networks to raise effort.
- **Early or mature product.** ICE suits early ideas and RICE a mature product with data.[^36] For very early ideas the ISB course does something simpler, and rates each 1 to 5 on whether it solves the top problem.[^37]

## Practise

**Time box.** Take eight minutes live. I'd spend one on the goal and a clarifying question, two on options and criteria, two on scoring or the grid with guesses labelled, one on the stress test, and two on your picks, cuts and the risk you will watch.

**Score yourself.** Record one prompt and score each row from 1 to 5. If a row is below 3, practise that next.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Goal and criteria | "I'll use RICE." No goal, no criteria. | "The goal is completed visits, so I score impact on that, effort and confidence." |
| Honest scoring | A score to the last digit with no source for any input. | Rounded numbers, guesses labelled, and the one input that would flip the order. |
| Picks and cuts | A ranked column read aloud; the rest is "low priority". | Each pick tied to the goal, a named cut list, what each cut costs. |
| Change of constraint | Repeats the first list. | Says what changed, re-plans aloud, and says what would reopen the decision. |

**Prompts, easy to hard.**
1. **You can build an oven or an oven mitt. Which, and why?** Trains choosing on stated criteria. (Decode and Conquer, Lewis C. Lin, p.151)
2. **Should Amazon show display ads? Argue one side, then the other.** Trains trade-offs. (Decode and Conquer, Lewis C. Lin, p.146)
3. **Scope the first release of a conference app.** Trains sorting into Must, Should, Could and Won't. (IIMA ProdMan PrepBook 2025-26, p.35-36)
4. **Pick one change to raise engagement on Headspace.** Trains weighing impact against effort. (IIMB One Stop ConceptBook, p.25)
5. **Five AI features for remote workers. Which one or two ship?** Trains RICE scoring. (IIMB Sigma PM Casebook 2025-26, p.17-18)
6. **Prioritise features for Uber for Kids.** Trains putting safety ahead of the score. (IIMB Sigma PM Casebook 2025-26, p.13-14)
7. **Rank features for a marketplace of lawyers and clients.** Trains scoring a two-sided product. (XLRI Prometheus PM Casebook 2025, p.43-46)
8. **Releases clash, key metrics are low and an emergency lands. What goes first?** Trains sequencing under pressure; asked at Airtel. (ISB BTC Handbook 2024, p.41)
9. **Prioritise improvements for Swiggy over 18 months.** Trains RICE plus a 3, 6 and 18 month sequence. (IIMB Sigma PM Casebook 2025-26, p.86-88)

## Check yourself

::: recall
Q: Why does the goal come before the framework?
A: The same list ranks differently under different goals, so a score with no goal behind it means nothing.
Q: Write the RICE formula and say how Reach differs from Impact.
A: Reach × Impact × Confidence ÷ Effort. Reach is how many people are touched in a period. Impact is how much each one moves.
Q: Your best idea scores low only because confidence is 50 percent. What do you do?
A: Find a cheaper way to test it, such as a manual version, then score again.
Q: When does cost of delay beat a RICE score?
A: When time matters in itself: a legal date, a festival, a competitor's launch.
Q: Capacity halves and a fixed-date must-have appears. How do you re-plan?
A: Say what changed, fit the dated item first, fill what is left with the next best, move the rest out, and keep any test that needs no engineering.
Q: The sales head wants a feature for a deal. What do you say?
A: Name the goal behind it, show what it pushes out, offer a smaller step or a date, and give the evidence that would change your mind.
:::

## Go deeper

- IIMC PM Casebook 2023-24, p.9-14: seven tools side by side. It's useful for comparing weighted and opportunity scoring with the rest.
- Decode and Conquer, Lewis C. Lin, p.145-162: trade-off and tie-break questions, to practise arguing both sides.
- [Lenny's Podcast, Vijay Iyengar](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1555s), from 00:25:55: why RICE buries good ideas, and the one-week test.
- [intercom.com](https://intercom.com/blog/rice-simple-prioritization-for-product-managers): the original RICE post, for Intercom's scales.
- [The R2 cards](#r2-prioritisation-and-delivery-frameworks): steps, scales and traps for every tool here.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMA ProdMan PrepBook 2025-26
- IIMB One Stop ConceptBook
- FMS ProdSoc Product Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMC PM Casebook 2023-24
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2024
- ISB Software Product Management course
Cited: 1 web source, 9 podcast moments, 1 subscriber article (all in the footnotes)
As of: 9 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.27
[^2]: IIMB One Stop ConceptBook, p.29
[^3]: IIMA ProdMan PrepBook 2025-26, p.24-25
[^4]: Decode and Conquer, Lewis C. Lin, ch.2
[^5]: Decode and Conquer, Lewis C. Lin, ch.10
[^6]: IIMA ProdMan PrepBook 2025-26, p.25
[^7]: FMS ProdSoc Product Casebook 2025-26, p.17
[^8]: [Lenny's Podcast, Gibson Biddle, 00:44:15](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^9]: [Lenny's Podcast, Matt LeMay, 01:02:26](https://www.youtube.com/watch?v=ts9ZvlkeWGs&t=3746s)
[^10]: [Lenny's Podcast, Vijay Iyengar, 00:25:55](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1555s)
[^11]: XLRI Prometheus PM Casebook 2025, p.221-223
[^12]: IIMA ProdMan PrepBook 2025-26, p.24-37
[^13]: IIMB One Stop ConceptBook, p.29-33
[^14]: IIMA ProdMan PrepBook 2025-26, p.29-30
[^15]: FMS ProdSoc Product Casebook 2025-26, p.62
[^16]: IIMB One Stop ConceptBook, p.30
[^17]: IIMA ProdMan PrepBook 2025-26, p.26
[^18]: XLRI Prometheus PM Casebook 2025, p.44
[^19]: ISB Software Product Management course, session 7
[^20]: [Lenny's Podcast, Sean Ellis, 01:27:36](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=5256s)
[^21]: IIMC PM Casebook 2023-24, p.12
[^22]: IIMA ProdMan PrepBook 2025-26, p.37
[^23]: IIMB One Stop ConceptBook, p.33
[^24]: [Lenny's Podcast, Itamar Gilad, 00:37:28](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2248s)
[^25]: IIMA ProdMan PrepBook 2025-26, p.35
[^26]: IIMA ProdMan PrepBook 2025-26, p.33
[^27]: IIMC PM Casebook 2023-24, p.13-14
[^28]: [Lenny's Podcast, Shreyas Doshi, 01:04:36](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^29]: IIMB Sigma PM Casebook 2025-26, p.86-88
[^30]: [Lenny's Podcast, Jiaona Zhang, 00:22:46](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1366s)
[^31]: [Lenny's Podcast, Jason Lemkin, 01:13:46](https://www.youtube.com/watch?v=eMe_FWldQF0&t=4426s)
[^32]: [Lenny's Podcast, Ravi Mehta, 00:19:16](https://www.youtube.com/watch?v=tncs0m5pmQg&t=1156s)
[^33]: FMS ProdSoc Product Casebook 2025-26, p.56-57
[^34]: IIMB Sigma PM Casebook 2025-26, p.17-18
[^35]: Decode and Conquer, Lewis C. Lin, ch.11
[^36]: XLRI Prometheus PM Casebook 2025, p.223
[^37]: ISB Software Product Management course, session 3
[^38]: [Introducing DRICE, by Darius Contractor and Alexey Komissarouk, Lenny's Newsletter, 2023](https://www.lennysnewsletter.com/p/introducing-drice-a-modern-prioritization) (subscriber article)
