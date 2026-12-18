---
id: b5-execution-toolkit
title: Execution toolkit
section: learn
order: 7
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-09
edited: 2026-12-18
answer_status: draft
summary: Answer "engineering says three months" with options, write a one-page spec, use Agile words correctly, and launch in stages with numbers that make you stop.
prereqs: [b4-prioritisation]
group: question-types
question_type: execution
related: [b4-prioritisation, b6-metrics, b7-experimentation, b10-gtm, r2-prioritisation-and-delivery-frameworks]
tags: [execution, prd, roadmap, agile, scrum, wireframes, working-backwards, launch, engineering]
---

# Execution toolkit

Leadership has picked a date, engineering says it'll take much longer, and the interviewer asks what you'd do. You shouldn't argue with the estimate, and you can't just promise the date, so you need a few options to offer. This page covers how to find them: what to write down, what to cut, how to launch and who to tell. It takes about 20 minutes to read.

::: try
**Test yourself first.** You are the PM (product manager) at a food delivery app. Leadership wants scheduled orders ("order tonight for tomorrow's 8 am breakfast") live for the festival season in seven weeks. Engineering says three months. Give yourself 60 seconds. Write the first three questions you would ask before you say anything about the date.

The worked answer below uses the same situation. Check whether your questions were about the number, or about the work that makes it up.
:::

## What the interviewer is testing

I think of execution as three jobs, done in order. You write down what you're building and why, short enough that people read it. You put the work in order and tell people what to expect, without promising what you can't know. Then you launch it safely and learn from it. Through all of this, the interviewer wants to see whether you can manage a date, a scope and a level of quality at the same time.[^1][^2]

What gets scored:
- **What you do with a fixed date.** You cut scope and keep quality.
- **Respect for engineering.** You ask what is inside an estimate and do not haggle over it.
- **Clear writing.** You can say what a requirements document holds and why.
- **A safe launch.** You launch in stages, with numbers that make you stop.
- **Plain use of Agile terms.** You use them correctly, briefly and only when they help.

## The approach

```diagram
type: flow
title: From a date to a launch
steps:
  - Date | Why this, and why now
  - Write | One page on what and why
  - Estimate | Open it into parts
  - Slice | Fix the time, cut the scope
  - Plan | Order, dates and build rhythm
  - Launch | Stages and stop rules
  - People | Trade-offs and one decider
```

### 1. Ask what fixes the date

Find out what the date is for. A festival won't move, but a date someone picked in a meeting might. The reason also tells you the goal, and the goal decides what is essential. If a project is already slipping, check that the team agrees on the goal. Shreyas Doshi says that in strong teams with good intentions, most execution problems are really "strategy problems or interpersonal problems or cultural problems".[^3]

::: say
"Before I talk about timelines, what is this date tied to, and what do we lose if we miss it?"
:::

### 2. Write down what and why

For most features, write a **PRD** (product requirements document). It makes you take decisions that are easy to put off in a meeting, and engineering, design, support and sales can all work from the same page.[^4][^5] Casebooks list a problem, goals, users and their stories, scope, requirements, designs and success metrics, read as one story.[^6][^7] Some firms want formal specifications and others run on whiteboard talks, so ask which.[^2] In an interview, one page is enough.

```text
ONE-PAGE PRD: Scheduled orders (illustrative)

1. Problem: who has it, how often, how we know.
2. Goal and metric: one primary, two guardrails (numbers that must not get worse).
3. Users: one persona, the top two scenarios as user stories.
4. Scope. In: the smallest set that meets the goal. Out, with reasons. Later.
5. Requirements: what it does, plus speed, reliability, privacy, languages,
   low-end phones. Acceptance criteria per story.
6. Design: flows, including empty, loading, error and offline states.
7. Risks and dependencies: top three, each with an owner and a fallback.
8. Rollout: stages, group sizes, stop rules, support readiness, who decides.
9. Open questions, with dates.
```

Don't skip the "out" list, because it shows you can manage scope. The error and offline states are worth the space too, since that's where users on weak networks get stuck.

Write each requirement as a [user story with acceptance criteria](#r2-prioritisation-and-delivery-frameworks~user-stories-and-acceptance-criteria): one user, one need, and checks that have a number or a state you can observe.[^8] "Checkout should be fast" is a wish. "P95 under four seconds on 4G", meaning 95 percent of attempts finish that fast, is a requirement.[^9]

If the prompt is "write the requirements for X", I'd say it in this order: the problem and who has it, the goal with one guardrail, what's in and out, three to five testable requirements, and the riskiest open question. Then give one story.

::: say
"As a customer planning festival sweets, I want to pick tomorrow's slot so the order arrives with my guests. Done means: the order shows pending until the restaurant confirms; if it neither confirms nor declines in 30 minutes, we cancel and start the refund within 5 minutes."
:::

For a bigger bet, write the announcement first. Amazon calls this a **PR/FAQ**: a press release written as if the product had launched, then answers to the hard questions. Bill Carr, co-author of the book Working Backwards, says it is closer to a statement of the customer's problem and your solution than to a real release.[^10] It helps you decide what to build. Even the date you put on it tells you something about size, because next month suggests something simple and a year out suggests something complex.[^11] See [working backwards](#r1-discovery-and-design-frameworks~working-backwards).

Then design and engineering take over. A **wireframe** is a rough blueprint of what information goes where. A **prototype** is a clickable model you can test with users.[^12] I'd invite engineers to the design review, since they spot the expensive parts early.

### 3. Open the estimate

An estimate is a sum of parts. Ask what is inside it, which part is uncertain and what would make it half. Look for [tech debt](#r2-prioritisation-and-delivery-frameworks~tech-debt), old shortcuts that make a small change slow, and put a price on it. Ask whether a piece such as notifications or payment holds can be [bought or partnered](#r2-prioritisation-and-delivery-frameworks~build-buy-or-partner) instead of built.

Take engineers the problem, and leave the solution open. Gokul Rajaram describes founders who tell engineers what to build and ship feature after feature without solving anything. His example is arguing for an iPhone app when the real problem is moving use from twice to five times a week.[^13] Marty Cagan draws the same line between teams handed a list of features and teams given problems to solve.[^14]

::: say
"Can you walk me through what's inside the three months? I want to know which part carries the risk."
:::

### 4. Fix the time, cut the scope

Ryan Singer's [Shape Up](#r2-prioritisation-and-delivery-frameworks~shape-up) method starts with an **appetite**: the most time you are willing to spend on something.[^15] If you fall behind, you cut scope and keep the date.[^16] So look for the thin slice, the smallest version that still does the job for one group of users. Teresa Torres says testing assumptions and delivering are the same work,[^17] so when an estimate is long, offer a one-week test of the riskiest assumption inside it. If someone suggests a later date, use [cost of delay](#r2-prioritisation-and-delivery-frameworks~cost-of-delay-and-wsjf) to work out what each week would cost.

::: say
"I'll treat seven weeks as fixed and ask what version fits, then tell you what it leaves out."
:::

### 5. Put it in order

A [roadmap](#r2-prioritisation-and-delivery-frameworks~roadmap) shows order and intent. Anyone should be able to scan it and say what you are doing, why, and which [OKRs](#r2-prioritisation-and-delivery-frameworks~okrs) (the team's measurable targets) it serves.[^18] A dated roadmap helps when there's a real date. For work you haven't explored, use **now, next, later**: three columns, with more detail as items get near "now".[^19] Janna Bastow, who created the format, saw that teams were missing dated roadmaps anyway and that a timeline turns every item into a promise: "the further out you plan, the more you're making it up".[^20] She treats a roadmap as a draft of your strategy to test.[^21]

For the build itself, **Agile** means delivering in small pieces with constant feedback, while **waterfall** passes work from one stage to the next.[^22][^23][^24] Which one fits depends on the work. One ISB course on software product management suggests waterfall when scope is bounded, [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum) when the goal is clear and the path is not, [Kanban](#r2-prioritisation-and-delivery-frameworks~kanban) for ongoing work such as a checkout funnel, and Shape Up for fixed time and open scope. A four to five week project with five people needs no method at all.[^9]

I'd learn Scrum first, because it's the most used Agile framework.[^25] It has a product owner who sets priorities (often the PM in Indian product companies), developers, and a scrum master who facilitates.[^26]

| Term | Plain meaning | Say it like this |
|---|---|---|
| Product backlog | Ordered list of work still to do | "I order it by the goal, whoever asked last." |
| Sprint | Fixed cycle of a month or less[^26][^27] | "We plan in two-week sprints and review what shipped." |
| Sprint events | Planning, daily scrum, review, retrospective[^26] | "The retrospective is where we fix how we work." |
| Definition of done | Shared quality bar for finished work[^27] | "Done includes tests, monitoring and a support note." |
| Story points | Relative size, not hours; the 2020 Scrum Guide never mentions them[^27] | "Points tell us relative size. I won't convert them to days." |
| Kanban | Board of to do, doing and done, for shifting priorities[^26] | "For support-heavy work I'd use a board over sprints." |

The course also calls Kanban time-boxed with a stop-loss. Textbook Kanban is continuous flow, so I'd use that version in interviews.[^9]

When you're asked "when", answer with a date,[^28] and say what it depends on.

::: say
"Week seven, if restaurant onboarding takes under two weeks."
:::

### 6. Launch in stages

Before a launch you need approvals (legal, privacy, payments), a support team that is ready, and a way back.[^2] Use a [staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout): a small group first, a hold at each step, and a switch that turns the feature off. The course calls a launch a staged blast radius: internal users, a closed test with 10 to 20 people, a waitlist, an open beta, then everyone. At each step, ask how much damage it can do and how easily you can undo it.[^29]

Have a live dashboard with alerts, support scripts, a named decision-maker and **stop rules**, the numbers at which you pause, before anyone gets the feature. Run a [pre-mortem](#r2-prioritisation-and-delivery-frameworks~pre-mortem): write down three specific ways the launch could fail, each with an owner and a warning number. Spotify's version of this stage releases to a limited set of users and decides from their response whether to go wider.[^30] A launch does not by itself bring in users,[^29] so for that see [go-to-market](#b10-gtm).

::: say
"I'll start with staff, then a small group in one city. If confirmations drop below the line we set, we pause."
:::

### 7. Keep people with you

You can also get this as a question of its own: "Sales wants an export feature by the 15th and engineering says no." One ISB handbook lists the difficult stakeholder among the standard behavioural questions, and one candidate reported heavy follow-ups on it.[^31][^32] Here's how I'd answer it:

1. **See who's involved.** A [stakeholder map](#r2-prioritisation-and-delivery-frameworks~stakeholder-map) shows who can block you and who only cares.
2. **Say each side's goal in one line.** Neither is wrong about its own.
3. **Find the goal they share,** usually the company's metric for the quarter.
4. **Put the trade on one page:** what it costs, what it pushes out, two or three options and your pick.
5. **Name who decides,** using [RACI or DACI](#r2-prioritisation-and-delivery-frameworks~raci-and-daci) (charts of who decides and who is consulted), then write up the outcome and follow up on your date.

Involve designers before requirements freeze. Tell sales and support early, because your decisions change their targets and queues. Legal and finance tend to start at no, so bring them a reason to say yes.[^9]

::: say
"Sales needs this renewal and engineering needs a stable release. I'd hand-run an export for this customer by the 15th and build the feature next sprint. I'll tell the customer today what they get."
:::

### When not to use the heavy tools

You don't need the full PRD for a small change you can reverse, because a paragraph in the ticket will do. Skip the PR/FAQ when the decision is already made, and leave out sprint words when the question is about the business. If you use a heavy process for small work, it looks like you can't judge how big things are.

## Worked answer

Prompt: "You are a PM at a food delivery app. Leadership wants scheduled orders live for the festival season in about seven weeks. Engineering says three months. What do you do?" It builds on the scheduled-delivery idea in a Swiggy case,[^33] with invented numbers.

::: example title="Worked answer: Engineering says three months"
**Goal.** "First, why scheduled orders, and why this date? I'll assume we want pre-booked festival orders from existing customers, such as families ordering sweets a day or two ahead. I'd measure scheduled orders delivered on time, with cancellations and refund cost as guardrails."

::: why
The reason for the date gives you the goal, and asking for it shows whether the date is really fixed.
:::

**Probe the estimate.** "I'd ask engineering what is inside the three months. My guess at the parts: restaurants accepting a future slot, assigning a delivery partner at the right time, taking or holding payment, changes and cancellations, refunds, notifications, tools for our operations team, and testing. Which carry the risk, and what would you cut if forced?"

::: why
When you ask for the parts, you stop arguing about a number and start talking about the design.
:::

**Thin slice.** "Seven weeks is my appetite. Version one: 20 restaurants that already sell sweets and bakery items and want pre-orders, in three cities, day-level slots, prepaid, free cancellation up to 24 hours before. Restaurants confirm on the tablet they use today. No recurring orders, no group orders, no custom times. Delivery partners are assigned by the existing dispatch system, 45 minutes before the slot."

**Announcement.** "Before building I'd write one paragraph: 'Order your festival sweets today, delivered tomorrow.' Then the hard questions. What if the restaurant doesn't confirm, or no partner is free, and who pays the refund? If I can't answer, the slice is wrong."

**Plan.** "Week one: a one-page PRD, flows and a prototype tried with five customers and five restaurant owners. Weeks two to five: two two-week sprints, where done includes monitoring and a support runbook. I'd cut scope before I cut testing, monitoring or the way to roll back."

**Launch.** "Week six: staff, then 5 percent of users in one city. Week seven: all three cities if the numbers hold. Stop rules, set now: pause scheduling for a restaurant if it confirms under 90 percent of orders or under 90 percent arrive on time. And I'd tell leadership today that version one is narrow."

::: why
If you set stop rules early, you don't have to decide under pressure, and leadership hears about the limits now.
:::

**The interviewer pushes.** "Engineering says even your thin slice needs ten weeks."

**The correction.** "Then there is a real gap and I'd bring options. One: move the date three weeks and keep the full build. Two: keep the date and run confirmation by hand. Customers pick a slot, the app only collects the request, and our operations team confirms with the 10 top restaurants by phone and WhatsApp. That costs people, not engineers. Three: keep the date with a waitlist of a few hundred loyal customers and 5 restaurants. I'd ask which part makes it ten weeks. If it's the confirmation flow, I'd recommend option two and build the automation straight after. If it's something else, option two doesn't save the date, and I'd move it. Adding engineers is a tempting fourth option, but I wouldn't promise it works, because new people slow a late project at first."

::: why
The recommendation depends on a fact the candidate asks for. Running a step by hand shows whether there's demand before the system exists, much like the WhatsApp week on the [prioritisation](#b4-prioritisation) page.
:::

**Close.** "So, if confirmation is the slow part: the festival date holds, with a narrow first version partly run by hand. I'd write the plan down, name three risks (restaurant confirmation, partner supply, refunds) and review weekly. If a stop rule trips, we fix before widening."
:::

Now go back to your 60 seconds. Did you ask what's inside the three months?

## Weak vs strong

| Weak | Strong |
|---|---|
| Argues with the estimate | Asks what is inside it |
| Promises the date | Offers options and picks one |
| Cuts testing to fit | Cuts scope and keeps quality |
| Writes a long document | Writes one page with an "out" list |
| Launches to everyone | Launches in stages, with stop rules |
| Recites Agile terms | Uses a term only when it helps |
| Says "we built it" | Says what you decided and why |

## Mistakes to avoid

::: trap
**Haggling over the number.** If you press for a smaller estimate, you lose trust and get a worse number. **Fix:** ask for the breakdown and what would reduce it.
:::

::: trap
**Cutting quality to keep the date.** If you skip tests or monitoring, the launch can fail in public. **Fix:** cut scope and say what's excluded.
:::

::: trap
**A PRD like a novel.** Nobody reads it, so nobody ends up agreeing on anything. **Fix:** one page, with an "out" list and open questions.
:::

::: trap
**Hiding behind jargon.** If you drop in "velocity" (work finished per sprint) or "epic" (a very large story) without needing to, it sounds like you're covering a gap. **Fix:** say it in plain words.
:::

::: trap
**Launching to everyone at once.** Everyone gets it on day one and nothing can stop it. **Fix:** stage by group or city and set stop rules first.
:::

::: trap
**Dates for unknown work.** If you put dates on things you haven't explored, you'll break promises. **Fix:** now, next, later, with dates only where something outside sets one.
:::

## When the question changes

- **"Walk me through something you shipped."** Give the goal, your role, two decisions with what you rejected, one thing that went wrong, and a result with a number.
- **"Two deadlines clash" or "an emergency lands".** Name the goal and the cost of each delay, then say what moves and who needs to know. A casebook marks project execution as less likely in summer interviews and worth knowing for final placements.[^1]
- **B2B (business to business).** Customers see your roadmap, so I'd call it direction. Contracts can force dates, which makes scope cuts matter more.
- **Marketplaces.** Both sides must be ready. A 10-minute food delivery question turns on kitchens having meals ready in time, which no app code solves.[^34]
- **Hardware.** You can't patch a part once it has shipped, so testing and supplier lead times matter more. One model answer on a smart refrigerator uses phases measured in years.[^35]
- **AI features.** You won't know the quality until you test outputs on real cases. Add that test to "done" and release to a small group with human review.
- **Healthcare and Tier 2 and 3 India.** You can't launch without privacy and compliance approvals. Pilot with a few clinics, train their staff, and have a support line in the local language.

## Practise

**Time box.** Take seven minutes for a tight-deadline answer. I'd spend one on the constraint, two on options and the cut, two on plan and quality, one on launch and stop rules, and one on who hears what today. A spec or stakeholder answer needs about three.

**Score yourself.** Record one and score each row from 1 to 5. If a row is below 3, practise that next.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| The constraint | Argues with the date, or jumps to a plan. | Asks why the date and what the estimate contains. |
| Options | One plan, promised. | Two or three options, a pick, and what would change it. |
| Quality | Drops testing to fit. | Cuts scope, says what is left out and what that costs. |
| Launch and people | Ends at "we ship". | Stop rules set in advance, and a named person told today. |

**Prompts, easy to hard.**
1. **What goes into a PRD? Outline one from memory.** Trains the sections. (IIMB One Stop ConceptBook, p.70-71)
2. **Explain waterfall and Agile to someone who has never shipped software.** Trains plain vocabulary. (IIMA ProdMan PrepBook 2025-26, p.52-56)
3. **Two release deadlines clash and an emergency lands. What moves?** Trains sequencing; asked at Airtel. (ISB BTC Handbook 2024, p.41)
4. **Release new Facebook reactions to a huge user base.** Trains piloting before a wide release. (ISB BTC Handbook 2024, p.92)
5. **Move an edtech platform's users to a native app.** Trains phases that win over stakeholders. (ISB BTC Handbook 2024, p.93)
6. **Plan the launch of 10-minute food delivery at Zomato.** Trains a supply-side constraint. (ISB BTC Handbook 2024, p.25-26)
7. **Plan a rollout and say what could go wrong.** Trains risk; asked for a technical program manager role at Contlo. (ISB BTC Handbook 2024, p.57)
8. **Launch Amazon Pharmacy in Delhi NCR.** Trains supply, logistics and pricing together. (FMS ProdSoc Product Casebook 2025-26, p.135)
9. **Draw an 18-month roadmap for Swiggy.** Trains a 3, 6 and 18 month order. (IIMB Sigma PM Casebook 2025-26, p.86-88)
10. **Plan a 36-month roadmap for a smart refrigerator.** Trains phasing hardware. (Google PM Strategy Q&A Series, Ashish Gayakwar, q.5)

## Check yourself

::: recall
Q: What are the three jobs of execution?
A: Write down what and why, put the work in order and tell people what to expect, then launch safely and learn.
Q: Which part of a one-page PRD shows you can manage scope?
A: The list of what is out, with reasons.
Q: How does a PR/FAQ differ from a PRD?
A: A PR/FAQ comes first and helps decide whether to build. A PRD says how, once you have decided.
Q: When do you use now, next, later?
A: When work is uncertain or far off. Use dates only where something outside sets one.
Q: What is the definition of done?
A: The shared quality bar a piece of work must meet.
Q: The date is fixed at seven weeks and engineering says three months. What do you do?
A: Ask what is inside the estimate, find a thin slice, cut scope before quality, and bring options with a pick.
Q: Monitoring is not ready two days before launch. What do you do?
A: Move the launch or shrink the group. Without monitoring you cannot see harm.
:::

## Go deeper

- IIMB One Stop ConceptBook, p.70-74: PRD sections, then wireframes against prototypes, to check your page against a longer list.
- IIMA ProdMan PrepBook 2025-26, p.15-18: user stories and a filled-in PRD, including a dark mode example to compare with yours.
- IIMB One Stop ConceptBook, p.64-68: Agile principles and the theme-based roadmap, for the words interviewers use.
- XLRI Prometheus PM Casebook 2025, p.207: an intern's account of writing PRDs with hardware features at Ola Electric.
- [Lenny's Podcast, Bill Carr](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=2709s), from 00:45:09: how a PR/FAQ is written and what it is not.
- [Lenny's Podcast, Ryan Singer](https://www.youtube.com/watch?v=GF-yUANql0c&t=1179s), from 00:19:39: appetite, explained by the person who named it.
- [Lenny's Podcast, Janna Bastow](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1508s), from 00:25:08: why she prefers now, next, later to a dated roadmap.
- [scrumguides.org](https://scrumguides.org/scrum-guide.html): the Scrum Guide, the source for sprint length, backlog and definition of done.

::: sources
Built on:
- IIMB One Stop ConceptBook
- XLRI Prometheus PM Casebook 2025
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- Google PM Strategy Q&A Series, Ashish Gayakwar
- ISB BTC Handbook 2024
- ISB Software Product Management course
Cited: 1 web source, 11 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 9 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMB One Stop ConceptBook, p.64
[^2]: XLRI Prometheus PM Casebook 2025, p.8
[^3]: [Lenny's Podcast, Shreyas Doshi, 00:54:49](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^4]: IIMA ProdMan PrepBook 2025-26, p.17-18
[^5]: IIMB One Stop ConceptBook, p.70-71
[^6]: IIMA ProdMan PrepBook 2025-26, p.17
[^7]: IIMB One Stop ConceptBook, p.70
[^8]: IIMA ProdMan PrepBook 2025-26, p.15
[^9]: ISB Software Product Management course, session 7
[^10]: [Lenny's Podcast, Bill Carr, 00:45:09](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=2709s)
[^11]: [Lenny's Podcast, Bill Carr, 00:46:11](https://www.youtube.com/watch?v=S9WHQa_AJQo&t=2771s)
[^12]: IIMB One Stop ConceptBook, p.73-74
[^13]: [Lenny's Podcast, Gokul Rajaram, 00:22:04](https://www.lennysnewsletter.com/p/gokul-rajaram-on-designing-your-product)
[^14]: [Lenny's Podcast, Marty Cagan, 00:21:01](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1261s)
[^15]: [Lenny's Podcast, Ryan Singer, 00:19:39](https://www.youtube.com/watch?v=GF-yUANql0c&t=1179s)
[^16]: [Lenny's Podcast, Ryan Singer, 00:29:32](https://www.youtube.com/watch?v=GF-yUANql0c&t=1772s)
[^17]: [Lenny's Podcast, Teresa Torres, 00:23:58](https://www.youtube.com/watch?v=9RFaz9ZBXpk&t=1438s)
[^18]: IIMB One Stop ConceptBook, p.67
[^19]: IIMB One Stop ConceptBook, p.67-68
[^20]: [Lenny's Podcast, Janna Bastow, 00:25:08](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1508s)
[^21]: [Lenny's Podcast, Janna Bastow, 00:42:45](https://www.youtube.com/watch?v=W3cvqPCGcck&t=2565s)
[^22]: IIMA ProdMan PrepBook 2025-26, p.52-56
[^23]: IIMB One Stop ConceptBook, p.64-65
[^24]: FMS ProdSoc Product Casebook 2025-26, p.20
[^25]: IIMB One Stop ConceptBook, p.65
[^26]: IIMA ProdMan PrepBook 2025-26, p.55
[^27]: [scrumguides.org](https://scrumguides.org/scrum-guide.html)
[^28]: [Lenny's Podcast, Ian McAllister, 00:16:36](https://www.youtube.com/watch?v=7gaPPrAd7nc&t=996s)
[^29]: ISB Software Product Management course, session 9
[^30]: IIMB One Stop ConceptBook, p.80
[^31]: ISB BTC Handbook 2024, p.30
[^32]: ISB BTC Handbook 2024, p.121
[^33]: IIMB Sigma PM Casebook 2025-26, p.86-88
[^34]: ISB BTC Handbook 2024, p.25-26
[^35]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.5
