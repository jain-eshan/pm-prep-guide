---
id: a1-pm-role-and-interviews
title: The PM role and how PM interviews work
section: learn
order: 1
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-18
edited: 2026-12-18
summary: What a product manager does, what Indian MBA campuses hire for, how product rounds run and get scored, and how to practise for them without collecting frameworks.
prereqs: []
group: foundations
related: [a2-toolkit, b15-behavioural, r7-interview-answer-structures, r8-interviewer-rubrics, case-spine, prep-loop]
tags: [pm-role, pm-types, hiring-india, interview-families, scorecard, placement-process, preparation]
---

# The PM role and how PM interviews work

If you're new to this, the hard part of a product manager (PM) interview is that nobody tells you what they're marking. You talk about an app for half an hour, get pushed once or twice, and walk out with no idea how it went. This page covers what a PM does all day, the kinds of question you'll get, how a round runs and gets scored, and how I'd plan your practice. It takes about 20 minutes to read.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud, without notes: "Tell me about an app you use every week, and one thing you would change." Then write three lines on what you think the interviewer noted about you. Keep them, because you'll score this answer with the table under Practise.
:::

## What the interviewer is testing

Nobody can watch you do a PM's job in 45 minutes, so the interviewer takes a sample of it. They give you a short, vague problem, listen to you think out loud, push once or twice, and take notes. The job itself is a loop: find a problem worth solving, decide what to build, get a team to build it, learn whether it worked. The interview is a small version of that loop, and I think your second answer, the one after the push, tells them the most. That's why I'd prepare by question type, with answers from memory and mock interviews, and spend less time collecting frameworks.

What gets scored:[^1][^2]
- **Framing.** Do you settle the goal, the user and the limits before you solve?
- **User insight.** Do your claims about people come from a real day, or from a stereotype?
- **Judgement.** Do you choose, give reasons and say what you're leaving out?
- **Numbers.** Can you use a metric (a number you track) to make a decision, and keep the arithmetic clean?
- **Communication and coachability.** Can they follow you, and does your answer change when they push?

## The job and the interview

### 1. What a PM does

```diagram
type: loop
title: The PM loop
steps:
  - Discover | Talk to users, read data, find a problem worth solving
  - Decide | Choose what to build and what to leave out, with reasons
  - Deliver | Work with engineering and design to get it built
  - Launch | Roll out, tell the right people, ready support
  - Learn | Read the metrics and feedback, then go round again
```

Casebooks describe the same arc as research, design, build and test, then release, and how much of it the PM owns depends on the firm.[^3] The duties they list are a roadmap (the plan of what comes when), prioritisation, launch and success metrics.[^4]

On an ordinary day, that might mean noticing that more searches end with nothing added to the cart, arguing about whether to test a "your usual" shelf or fix the ranking first, and writing a one-page note with the problem, users, test, metric and risk.

A PM has no formal authority over engineers or designers. Ken Norton, who led product teams at Google, says that is the point: you are a leader with nobody reporting to you.[^5] Kevin Yien calls product sense "a fancy way of saying you can make good decisions with insufficient data".[^6] Marty Cagan splits the work like this: engineers answer for feasibility (can it be built), and the PM for value and viability (will users want it, can the business carry it). On a team trusted to solve problems, he says, the PM is "a creator, not a facilitator".[^7]

Shreyas Doshi describes product work at three levels: impact (did the right thing happen for user and business), execution (did the team ship well) and optics (do others know).[^8] Interviews are mostly about impact, so most of your time should go on what to do and why.

::: say
"As I understand it, a PM's job is to decide what is worth building and why, then help a team ship it and check whether it worked. So I'll start with the goal and the user."
:::

### 2. Six kinds of PM

The same title covers someone tuning a checkout page and someone deciding what an API (the doorway other software uses to talk to yours) exposes. Casebooks list and group the types differently,[^9][^10] but these six cover most of what you'll see.

| Kind | What you improve | How the interview tilts |
|---|---|---|
| Consumer | Adoption and return visits from people who choose freely | Design and improve questions, favourite product, metrics |
| B2B (business to business) | Value for the buyer and the user, who differ; long sales cycles | Buyer against user, onboarding, pricing, integrations |
| Platform | Other teams or developers as users; APIs, reliability | Technical depth, trade-offs, strategy |
| Growth | Sign-up to payment steps, referrals, revenue per user | Metrics, experiments, root cause questions |
| AI and machine learning | Model quality, cost and failure inside a user's task | What happens when the model is wrong |
| Hardware | Unit cost, supply, firmware (the device's built-in software), repair | Constraints, safety, cost, phased launch |

Be careful with practice material here. One candidate from the Indian School of Business (ISB) warned that most of it centres on end-user [personas](#r1-discovery-and-design-frameworks~personas-and-segments), and a B2B interview does not run that way.[^11] I'd also look past the title to what the team owns. Cagan separates the PM who is given problems to solve from the "product owner", who keeps a backlog (the queue of work) for delivery,[^12] and ISB's handbook of interview accounts lists both labels.[^13][^14]

### 3. What Indian MBA hiring looks like

Campuses hire for associate product manager (APM) and PM roles, and sometimes for product owner, technical programme manager and nearby roles.[^15] The levels differ in how much you're given: a junior PM ships a given feature, a PM ships a product to a given strategy, and a senior PM forms the strategy.[^16]

Before any interview, recruiters mainly look at technical background and work experience, though Microsoft is named as seeking broader profiles.[^17] One college's casebook says almost every PM intern has some technical background, so a non-technical candidate must prepare harder.[^18] About 70% of PM hiring processes carry a case study, either a 7 to 8 slide deck or a 1,500 to 2,000 word document, and it's often the first thing discussed.[^19] Winning a company's case competition can also earn you a pre-placement interview, which you get before the campus hiring season.[^20]

Each of these comes from a single candidate, so use them to get a feel for a company. Yours may run differently.

| Company | What the accounts show |
|---|---|
| Microsoft | Heavy on design, metrics probed every round; one process added a written product spec[^21][^22] |
| Razorpay | Design, a guesstimate (an estimate from assumptions) with strategy, an operations question; metrics first[^23] |
| Amazon | A simulation test, a friendly round on a teleconsultation app, then a fast "stress" round framed on its principles[^24] |
| Google | Leadership scenarios, metrics for a ratings product, a design question, an app you dislike, pricing and vision[^25] |
| Uber | An Excel test, then city launch, driver earnings and performance measures (for an operations internship)[^26] |
| Flipkart, Swiggy | No round-by-round account of a PM process; Flipkart appears as a case competition route, Swiggy as a question subject[^20][^27] |

The handbook covers the class of 2024, so ask recent candidates what the format is now.

::: india
In the handbook's accounts, the firms hiring PMs are in fintech, e-commerce, advertising technology, business software and healthcare data. One healthcare data firm said it preferred hands-on technology and healthcare experience.[^28]
:::

### 4. The five question families

Everyone groups the questions differently. ISB's handbook has nine sections,[^29] and one casebook lists design, improvement, root cause, guesstimates and metrics.[^18] I've used five families here.

| Family | Typical prompts | What it tests | Pages |
|---|---|---|---|
| Product sense and design | Design X for Y; [improve Z](#r1-discovery-and-design-frameworks~improve-a-product); [favourite app](#r1-discovery-and-design-frameworks~favourite-product-answer) | Choosing one user, creativity with a decision | [Product sense](#b1-product-sense), [design](#b2-product-design), [improvement](#b3-product-improvement) |
| Execution and metrics | Success metrics; a metric fell; what to build first; experiments | Diagnosis, prioritisation | [Prioritisation](#b4-prioritisation) to [root cause analysis](#b8-rca) |
| Strategy and go-to-market | Enter a market; launch; price; size | Business reasoning, competition | [Strategy](#b9-strategy) to [estimation](#b12-estimation) |
| Technical | How an API or recommender works; AI features | Fluency to work with engineers | [Technical](#b13-tech), [AI](#b14-ai) |
| Behavioural | Why product; a disagreement; your CV | Ownership, conflict, self-awareness | [Behavioural](#b15-behavioural) |

One round often covers several of these. A Microsoft round moved from resume to favourite product to feature ideas in 35 to 40 minutes.[^30] Exponent's PM course counts six round types (strategy, product sense, analytical and execution, leadership and drive, technical, take-home). It says AI questions now turn up inside every one of them, and reports that top global companies have largely dropped estimation.[^31]

### 5. How rounds run

```diagram
type: flow
title: A typical product process on campus
steps:
  - Pre-placement talk | Hear what the team owns
  - CV shortlist | Technical background, work experience, case results
  - Case deck or test | A deck, document, spec or Excel test
  - Round 1 | Deck defence or product round; often the longest
  - Round 2 | Design, metrics, strategy, a guesstimate
  - Product leader | Judgement, fit, why this company
  - HR and offer | Values, goals, negotiation
```

One casebook describes the early steps as company presentations, a CV call and a shortlist.[^1] If you submit a deck, expect it to follow you: in many ISB accounts it's discussed at length in round 1 and used again for metrics questions in round 2.[^32][^33] One healthcare data process had four rounds: case presentation, a mixed round, a vice president on goals and "why healthcare", then human resources (HR) on values.[^34] Lengths vary a lot. One process was a single 20 minutes,[^35] Microsoft ran 35, then 70-plus, then 35,[^36] and an advertising technology firm had rounds of 1.5 hours.[^37]

The handbook disagrees with itself about behavioural questions. It says the behavioural round usually comes last and few companies run a separate one,[^38] yet its accounts show resume and behavioural questions early, and one candidate had them in every round.[^13][^28] I'd have your stories ready from the first minute. Erika Gemzer, who has coached more than 200 job seekers in tech, says most first rounds are behavioural, because the company is only deciding whether to spend more interviews on you.[^74]

Off-campus hiring works differently, and session 10 of ISB's Software Product Management course described it from the employer's side. There's a recruiter screen (some firms use an AI audio or video bot), then a hiring manager round with the team, then a cross-functional bar raiser (an outside interviewer who guards the standard) at large tech firms, and then a debrief where interviewers meet and decide. Its example of the bar: the hire must be better than half the team, and some firms ask for the top 20%. The session called campus hiring "matchmaking on steroids", so this shape fits off-campus and lateral hiring (moving job to job) more than campus slots.[^39]

If an account of the firm you're meeting contradicts this pattern, believe the account, then ask someone who went through it this year.

### 6. How a round gets scored

Companies don't publish their scorecards, so we have to piece it together. One casebook names four skills every company wants: problem solving, user-centricity, communication and technological insight.[^1] Ebi Atawodi, who has held product roles at YouTube, Netflix and Uber, names product sense, leadership, execution and technical ability.[^40] Exponent's course scores each round on five dimensions on a four-point scale.[^31] If you want to do this on your own answers, use [How to score yourself](#r8-interviewer-rubrics~how-to-score-yourself).

Annie Duke explains why interviewers use a sheet at all: hiring improves when "I know a good one when I see one" gives way to an explicit rubric, with gut feel used only afterwards.[^41]

Go back to the app question you tried. "My favourite app is Zepto, it is fast, I would add discounts to get more users" sounds fluent, but there's no user in it, no choice and no number. Here's what would raise the score.
- Pick one user with a reason in your opening, such as repeat buyers, who drive most orders.
- If a claim comes from your own use, call it a hypothesis and say which log or number would check it.
- Offer three changes that differ in kind, then pick one and say what it costs.
- Give one success metric and one guardrail (a number that must not get worse) before they ask.
- When they push ("what if advertising revenue matters more than speed?"), say which assumption broke, change the design, and state the result that would make you drop it. Duke's advice is to decide that in advance.[^42]

ISB's course has a good example of reciting a framework against having an insight. Asked to improve Swiggy reorder, the recital walks through personas and a backlog. The insight starts by noticing that reordering and everything else in the app compete for the same visit. So it looks at how recently and how often someone ordered, and proposes a home screen widget for staples such as milk and bread, with a way to measure it.[^39] On AI, the same session says you get nothing for naming the tools. Show a workflow you built, what it changed, how you check its output and when you rejected what it told you.[^39]

### 7. Practise so it sticks

Every Learn page here runs on [the Prep Loop](#prep-loop): you try cold, find the gap, learn that piece, say it, recall it, mock it and review it.

**Learn by question type.** Interviewers can tell when you recite a framework, and casebooks and handbooks from three colleges warn against naming one.[^2][^43][^44]

**Answer before you re-read.** If you try first and check afterwards, you'll remember more than if you read the page again. Roediger and Karpicke showed this in 2006.[^45]

**Mock out loud.** Jules Walter, a product leader at YouTube, asks people how many mock interviews they have done, often hears "zero", and advises dozens.[^46] I'd aim for two a week, rising to three or four near interviews, with some time to reflect after each.[^47] For intensive weeks only, one casebook proposes groups of three at about two cases a day,[^48] and session 10 of ISB's course suggests about ten interviews in a week.[^39] Doshi sorts tasks into high-return (10 or 100 times the effort), neutral and overhead.[^49] I'd put a recorded mock in the first group and re-reading notes in the second.

If you don't have a partner, record your answer, play it back and ask yourself the follow-ups: why that user, what breaks, what number would stop you. Under [Coach](/pm-prep/coach), the AI case interviewer runs product cases and the study buddy runs resume and story mocks.

**Know your own CV and stories.** ISB's handbook says you can be grilled on one line of your CV for around half an hour. Write the starting point beside each percentage, so "10%" becomes "10% (20L to 22L)", where L means lakh. Turn duties into wins, and don't call the CV final until five or six alumni have reviewed it.[^50] Prepare three stories you can reuse for "why product", conflict, failure and impact.

You'll also need to cover resume and HR questions, guesstimates, technical questions with recent tech news, company products and, at some firms, coding.[^51]

| Months before interviews | What ISB's handbook says to do |
|---|---|
| 3 to 5 | Meet alumni, try apps from different sectors and ask why each feature exists, listen to PM podcasts, enter case competitions[^52] |
| 2 to 3 | Keep entering competitions, build a first resume from past ones, collect alumni reviews[^53] |
| 0 to 1.5 | Form a case group, give each question type a slot, pair up and practise[^53] |

### 8. In the room

| Do | Don't |
|---|---|
| Restate the problem and ask clarifying questions | Assume without checking |
| Fix the goal, then a structure; summarise after each step | Jump to the obvious answer |
| State the trade-off and what is feasible | Name the framework or force jargon |
| Pause or ask for a minute | Get defensive when challenged |
| Back claims with data and offer one bold idea | Finish with no question for them |

The table comes from one casebook's lists.[^54] The same casebook has six steps that make a good opening routine: restate the problem, classify it, build a structure that starts with the goal, work through it while checking in, recommend on feasibility, impact and cost, then summarise.[^55] If six is too many to remember under pressure, [the case spine](#case-spine) is my shorter version.

## Weak vs strong

| Weak preparation | Strong preparation |
|---|---|
| Collects frameworks and memorises steps | Learns by question type, then adapts |
| Practises silently, alone | Mocks aloud and scores on a sheet |
| Prepares "why product" in the abstract | Prepares three real stories and reuses them |
| Hears a push as a verdict | Hears a push as a clue about which assumption broke |

## Mistakes to avoid

::: trap
**Solving before understanding.** One candidate lost a payments firm's final round by jumping to solutions without checking assumptions. The advice from that process was to spend at least 40% of the round on the problem, which means everything before your first solution, opening included.[^56] **Fix:** say the goal, the user and one assumption before your first idea.
:::

::: trap
**Reciting a framework.** Experienced interviewers spot it and use follow-ups to pull you off it.[^2] **Fix:** say the moves in plain words. "Who am I solving for" is better than the name of a step.
:::

::: trap
**Not knowing your own CV.** One Microsoft candidate was told "each and every word can be picked and asked".[^57] **Fix:** for each line, prepare what you did, why you, a number and one thing you would redo.
:::

::: trap
**A generic "why product" and "why us".** Accounts say your interest in the company has to show,[^58][^59] and one candidate advised a different self-introduction for each company.[^60] **Fix:** bring one specific thing about their product, one from your own history and one you'd want to build.
:::

::: trap
**Hearing the push as a verdict.** A stress-test chapter shows a candidate who turns defensive, gets stuck, and recovers only by clarifying and proposing a better framing.[^61] **Fix:** ask yourself which assumption broke, say it aloud and rebuild from that step.
:::

::: trap
**Reading without speaking.** You can know all of this and still fail if you've never said an answer aloud. Norton also warns that interviews now feel like exam coaching, and the question of whether someone can do the job gets lost.[^62] **Fix:** book mocks before you read any more.
:::

## When the question changes

- **Your level.** An APM is judged on reasoning about a given feature, a PM on owning a product, a senior PM on creating strategy.[^16] Exponent's course puts it as scope: feature, then product area, then team roadmap, then organisation, where strategy is about 60% of the work.[^31] Session 10 of ISB's course warns that entry-level roles are at risk as ticket triage, data pulls and backlog grooming get automated, so I'd have a view ready on that.[^39]
- **B2B.** Separate the buyer from the user early, and cover onboarding, integrations and procurement. One account of a ThoughtSpot process says it stressed strategy and how B2B differs from consumer products,[^63] and a B2B deck should name users and buyers separately.[^33]
- **Marketplace.** There are two sides, and each needs something. Supply and demand matter more than technical depth.[^16]
- **AI products.** You'll be asked what happens when the model is wrong, how you would test it, and where a plain rule beats a model.[^64][^65] Cagan expects AI to speed a reckoning for PMs who only pass on features or run delivery,[^66] while Julie Zhuo says a team with fewer PMs still needs the product skill.[^67]
- **Growth and hardware.** Growth means sign-up steps, experiments and root cause questions.[^68] With hardware, every answer also has to deal with unit cost, repair, safety and phased launch.[^69]
- **Healthcare and smaller cities.** One candidate was asked to design a teleconsultation app across before, during and after the consultation.[^70] A worked case on teaching in smaller Indian cities covers each stakeholder and patchy internet.[^71]
- **What the interviewer cares about.** Accounts from Microsoft go deep on design, and Razorpay's put metrics first.[^72][^73] I'd prepare both and open with whichever one they care about more.

## Practise

**Time box.** Plan on a 30-minute round unless you're told otherwise. The accounts run from about 20 minutes to 90.[^35][^37] Get your opening (goal, user, one assumption, your plan) done in under 90 seconds and your close in under 30 seconds.

**Score yourself.** Record an answer, then score each row from 1 to 5. If a row is at 2, practise that tomorrow.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Framing | "Zepto is great, I would add discounts." | Goal, user and one assumption in the opening, said aloud. |
| User insight | "Users want it to be easy." | One person at one moment, and what it costs them. |
| Judgement and numbers | One idea, ten metrics or none. | Three different options, one pick, its cost, one metric and one guardrail. |
| Communication and coachability | Rambles, then defends when pushed. | Signposts, closes in under 30 seconds, says which assumption broke and rebuilds. |

**Prompts, easy to hard.**
1. **Tell me about an app you use every week, and one thing you would change.** Trains picking a user. (XLRI Prometheus PM Casebook 2025, p.208; ISB BTC Handbook 2024, p.19)
2. **What product that you led are you most proud of, and why?** Trains ownership. ([Aced question](https://www.aced.io/questions/215))
3. **Why do you think we should not hire you?** Trains candour. ([Aced question](https://www.aced.io/questions/4629))
4. **How would you improve the Swiggy reorder flow?** Trains insight over recital. (ISB Software Product Management course, session 10)
5. **Design a fridge for the blind.** Trains choosing one persona. Asked at Microsoft. (ISB BTC Handbook 2024, p.90-91)
6. **Design Uber for blind people.** Trains a tight opening. (ISB BTC Handbook 2024, p.36-39)
7. **Design a teleconsultation app across before, during and after the consultation.** Trains a full journey. (XLRI Prometheus PM Casebook 2025, p.127-128)
8. **Describe the most technically complex project you have worked on and why it was complex.** Trains plain technical talk. ([Aced question](https://www.aced.io/questions/1518))
9. **What should Swiggy do to enter a new space?** Trains strategy with a choice. (ISB Software Product Management course, session 10)
10. **How would you improve teaching in smaller Indian cities?** Trains stakeholders and constraints. (FMS ProdSoc Product Casebook 2025-26, p.110-112)

## Check yourself

::: recall
Q: What is the PM loop?
A: Discover a problem, decide what to build and drop, deliver with engineering and design, launch, then learn and go round again.
Q: What does Cagan say the PM answers for, and what does the engineer answer for?
A: The PM for value and viability, the engineer for feasibility.
Q: Name the five question families.
A: Product sense and design, execution and metrics, strategy and go-to-market, technical, behavioural.
Q: Do behavioural questions only come in the last round?
A: No. ISB's handbook says they usually do, but its own accounts show them early and, for some firms, in every round.
Q: The interviewer says "think about that again". What do you do?
A: Find the assumption that broke, say it aloud, redo that step and keep the parts that still hold.
Q: You have a stack of casebooks and one week. How do you start?
A: One question type, one cold attempt, one aloud case scored on the table, then mocks. Reading comes after trying.
:::

## Go deeper

- XLRI Prometheus PM Casebook 2025, p.209-211: the full list of do's and don'ts, and the six steps.
- IIMB One Stop ConceptBook, p.11-13: building a PM profile and a topic checklist, if you have no technical background.
- ISB BTC Handbook 2024, p.6-7: the month by month placement calendar.
- ISB BTC Handbook 2024, p.32-139: company by company accounts of real rounds.
- [Lenny's Podcast, Marty Cagan, 00:24:58](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1498s): why the PM answers for value and viability.
- [Lenny's Podcast, Shreyas Doshi, 00:35:56](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi): high-return, neutral and overhead tasks. It helps when you're deciding what to prepare first.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- XLRI Prometheus PM Casebook 2025
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMB One Stop ConceptBook
- ISB BTC Handbook 2024
- ISB BTC session notes: winning product case competitions 2026
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 2 web sources, 11 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 18 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: XLRI Prometheus PM Casebook 2025, p.6
[^2]: ISB BTC Handbook 2024, p.17
[^3]: XLRI Prometheus PM Casebook 2025, p.8
[^4]: IIMA ProdMan PrepBook 2025-26, p.8
[^5]: [Lenny's Podcast, Ken Norton, 00:45:18](https://www.lennysnewsletter.com/p/how-to-unlock-your-product-leadership)
[^6]: [Lenny's Podcast, Kevin Yien, 00:00:13](https://www.youtube.com/watch?v=xOTO98MXG9o&t=13s)
[^7]: [Lenny's Podcast, Marty Cagan, 00:24:58](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1498s)
[^8]: [Lenny's Podcast, Shreyas Doshi, 00:46:12](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^9]: XLRI Prometheus PM Casebook 2025, p.9-11
[^10]: IIMB One Stop ConceptBook, p.8-10
[^11]: ISB BTC Handbook 2024, p.46
[^12]: [Lenny's Podcast, Marty Cagan, 00:27:50](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1670s)
[^13]: ISB BTC Handbook 2024, p.49
[^14]: ISB BTC Handbook 2024, p.58
[^15]: ISB BTC Handbook 2024, p.32-139
[^16]: IIMB One Stop ConceptBook, p.10
[^17]: FMS ProdSoc Product Casebook 2025-26, p.11
[^18]: XLRI Prometheus PM Casebook 2025, p.7
[^19]: ISB BTC Handbook 2024, p.13
[^20]: ISB BTC session notes: winning product case competitions 2026
[^21]: ISB BTC Handbook 2024, p.89-96
[^22]: XLRI Prometheus PM Casebook 2025, p.170-172
[^23]: ISB BTC Handbook 2024, p.110-112
[^24]: XLRI Prometheus PM Casebook 2025, p.127-130
[^25]: XLRI Prometheus PM Casebook 2025, p.135-137
[^26]: XLRI Prometheus PM Casebook 2025, p.183-185
[^27]: ISB BTC Handbook 2024, p.110
[^28]: ISB BTC Handbook 2024, p.71
[^29]: ISB BTC Handbook 2024, p.17-30
[^30]: ISB BTC Handbook 2024, p.94
[^31]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^32]: ISB BTC Handbook 2024, p.51-52
[^33]: ISB BTC Handbook 2024, p.72
[^34]: ISB BTC Handbook 2024, p.72-75
[^35]: ISB BTC Handbook 2024, p.108
[^36]: ISB BTC Handbook 2024, p.94-96
[^37]: ISB BTC Handbook 2024, p.83-85
[^38]: ISB BTC Handbook 2024, p.30
[^39]: ISB Software Product Management course, session 10
[^40]: [Lenny's Podcast, Ebi Atawodi, 00:36:49](https://www.youtube.com/watch?v=tBPTwUmaxDs&t=2209s)
[^41]: [Lenny's Podcast, Annie Duke, 00:22:04](https://www.youtube.com/watch?v=svQMODvIGAE&t=1324s)
[^42]: [Lenny's Podcast, Annie Duke, 00:00:28](https://www.youtube.com/watch?v=svQMODvIGAE&t=28s)
[^43]: XLRI Prometheus PM Casebook 2025, p.210
[^44]: IIMA ProdMan PrepBook 2025-26, p.189
[^45]: [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/16507066)
[^46]: [Lenny's Podcast, Jules Walter, 00:15:28](https://www.youtube.com/watch?v=zn2JNbZwf00&t=928s)
[^47]: FMS ProdSoc Product Casebook 2025-26, p.14
[^48]: IIMB One Stop ConceptBook, p.12
[^49]: [Lenny's Podcast, Shreyas Doshi, 00:35:56](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^50]: ISB BTC Handbook 2024, p.12
[^51]: IIMB One Stop ConceptBook, p.13
[^52]: ISB BTC Handbook 2024, p.6
[^53]: ISB BTC Handbook 2024, p.7
[^54]: XLRI Prometheus PM Casebook 2025, p.209-211
[^55]: XLRI Prometheus PM Casebook 2025, p.211
[^56]: ISB BTC Handbook 2024, p.111-112
[^57]: ISB BTC Handbook 2024, p.96
[^58]: ISB BTC Handbook 2024, p.37-38
[^59]: XLRI Prometheus PM Casebook 2025, p.182-183
[^60]: ISB BTC Handbook 2024, p.125
[^61]: Decode and Conquer, Lewis C. Lin, ch.15
[^62]: [Lenny's Podcast, Ken Norton, 01:06:31](https://www.lennysnewsletter.com/p/how-to-unlock-your-product-leadership)
[^63]: ISB BTC Handbook 2024, p.124
[^64]: XLRI Prometheus PM Casebook 2025, p.10
[^65]: XLRI Prometheus PM Casebook 2025, p.212
[^66]: [Lenny's Podcast, Marty Cagan, 00:29:27](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1767s)
[^67]: [Lenny's Podcast, Julie Zhuo, 00:19:30](https://www.youtube.com/watch?v=c_w0LaFahxk&t=1170s)
[^68]: XLRI Prometheus PM Casebook 2025, p.9
[^69]: XLRI Prometheus PM Casebook 2025, p.207
[^70]: XLRI Prometheus PM Casebook 2025, p.127-128
[^71]: FMS ProdSoc Product Casebook 2025-26, p.110-112
[^72]: ISB BTC Handbook 2024, p.93
[^73]: ISB BTC Handbook 2024, p.111
[^74]: [How to pass any first-round interview, by Erika Gemzer, Lenny's Newsletter, 2023](https://www.lennysnewsletter.com/p/how-to-pass-any-first-round-interview)
