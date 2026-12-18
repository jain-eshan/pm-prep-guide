---
id: legal-services-marketplace
slug: legal-services-marketplace
title: "Design a marketplace that connects people in India with lawyers"
section: practise
group: cases
order: 5
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A two-sided design case from the XLRI casebook: build a legal services marketplace for India from nothing, pick a side and a first client, and find a business model that holds up."
prereqs: [b2-product-design, i25-jobs-realestate-home-services]
related: [b2-product-design]
tags: [case, marketplace, two-sided, legal, trust, regulation]
type: design
question_type: design
industry: i25-jobs-realestate-home-services
companies: []
difficulty: 3
round_length: campus 30
source: casebook
answer_status: none
---

# Design a marketplace that connects people in India with lawyers

An empty marketplace is no use to anyone, so the first question is who you bring in first. You'll practise starting one from nothing: which side to win, which client to serve, and how the platform earns money. It takes 30 minutes. Read the prompt, close the page and answer out loud for 25 minutes before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Design a marketplace where people in India with an everyday legal problem, like a landlord dispute or a cheating retailer, can find a lawyer and get advice at a price they can predict."

**Setting.** A new legal-tech startup in India, and you are its PM. The prompt is adapted from case XL04 in the XLRI casebook.[^1] Take 30 minutes, the length of a typical campus case. For how services marketplaces earn, read the [Jobs, real estate and home services brief](#i25-jobs-realestate-home-services).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up. Only the two rules on lawyers are real, and they carry footnotes.

| If they ask about | Tell them |
|---|---|
| The company and its goal | A venture-funded startup. In 12 months, prove that clients pay for access to a lawyer and come back for a second matter. Repeat paid use, not downloads |
| Budget, team, time | ₹6 crore for 12 months, of which ₹1.5 crore is marketing. 8 engineers, 1 designer, 1 machine learning (ML) engineer, no lawyers on staff. First pilot live in 4 months |
| Research on clients | 400 adults in 3 metros with a legal issue in the last 2 years. 62% had never used a lawyer. 45% did nothing, mostly because the cost and the process were unknown |
| Issue mix | Tenancy 24%, consumer disputes 18%, family 14%, cheque bounce and money recovery 12%, property and builder 12%, criminal and theft 8%, other 12% |
| How clients found a lawyer | Friends and family 70%, search or listings 15%, walk-in at the court complex 8%, other 7%. Only 45% knew the fee before the first meeting; 55% did not |
| Lawyers | 30 interviewed. 24 would join for a steady flow of consults, 18 are wary of fixed prices, 12 asked whether joining breaks Bar Council rules. About 1 in 5 first consults becomes a paid matter today. Pains: slow client decisions, no-shows, chasing fees, scattered documents. Each will give up to 8 consult slots a week |
| Prices | First consults cost ₹500 to ₹2,000. The average fixed-price matter would be about ₹6,000. The planned triage consult is ₹499 for 20 minutes, of which ₹150 is the platform fee |
| Acquisition | A two-week ad test in one city cost about ₹400 per paying client |
| Concierge test, 6 weeks on WhatsApp | 200 people sent an issue, 140 were matched to a lawyer, 112 took a consult, 28 hired the lawyer for a paid matter. Median time to match: 11 hours. Median first lawyer response: 9 hours, and 30% of requests got no response in 24 hours |
| Rules for lawyers (only for a specific question on advertising, fees or certification) | Advocates may not advertise or solicit work, directly or indirectly.[^2] They may not take a fee that depends on the outcome of a case.[^3] Bar Council enrolment is how a lawyer is certified |
| Repeat use | No data yet |

**Follow-up questions, one at a time.**

1. After they pick a client: "Your goal is repeat paid use. How does a person with a one-off dispute fit that?"
2. In solutions: "Walk me through the moment a client describes the issue to the moment a lawyer is booked. What decides the match?"
3. In metrics, if they have not raised it: "After the first consult, the client and the lawyer swap numbers. What does that do to your numbers?"

**Change one constraint.**

- Once they have a pick: "Outside counsel says three things. Lawyers cannot be ranked by anything they pay for, we cannot show ratings of individual lawyers, and we cannot take a share that depends on how a case ends. What changes?" A strong candidate drops lead fees and paid placement, and moves revenue to flat fees the client pays. They rebuild trust on verification, a stated price and a response promise, and say that leakage is the new risk.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

The interviewer wants to see which side of the marketplace you win first, and why. They're also waiting to see if you notice that India's rules on how lawyers find clients change the business model before you choose a single feature.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does the company want in year one, and what am I not allowed to do? | About a tenth |
| Goal | What number says clients paid and came back? | About a twentieth |
| Users | Which client and which lawyer do I serve first, and on what criterion? | About a sixth |
| Problems | Where between "I have a problem" and "it is closed" does the client give up? | About a sixth |
| Solutions | Which ideas attack different reasons people give up, which one wins, and how does a match actually happen? | About a quarter |
| Metrics and risks | What is my one number, where is it today, and what must not get worse? | About a sixth |
| Close | What should the founders do in the first four weeks, and what would make them stop? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Which side first | Clients, because they are scarce, or lawyers, because an empty listing is worthless | You picked on what breaks the first paid consult, and said your plan for the other side |
| Which client | Everyone with a legal problem, or one kind of dispute | The issue is common, has a clear process and can be sold at a fixed price |
| How the platform earns | Lead fees or paid ranking from lawyers, a cut of the outcome, or fees the client pays | The model works within the rules on lawyer advertising and outcome fees, and you raised them before anyone asked |
| Leakage | Ignore it, or try to block contact | You've said how much leakage the model can bear, and what keeps each side coming back |

### 4. Numbers worth reaching for

- The funnel from request to paid matter: requests x match rate x consult rate x conversion to a matter. Find the step that loses the most people.
- What one paying client is worth: the platform fee per consult plus conversion x whatever flat fee you set on a matter (the kit gives the average matter price). Set it against what that client cost to acquire.
- Lawyers needed: consults a month divided by consults one lawyer can take a month, adjusted for how full you expect them to be.
- Year-one revenue against the budget: the marketing budget divided by the cost per paying client gives the clients you can buy, and their value gives the revenue.

### 5. Where strong answers tend to land

Strong answers tend to ask what stopped people from getting help before they choose a side, and they size the people who did nothing as well as those who hired someone. They check which ways of earning the rules allow before they design a screen. They judge year one by what it can prove, worked out from the sums, and don't promise revenue they can't back. They stay away from selling leads or placement to lawyers.

### 6. Traps

- A lawyer directory with ratings: it runs close to the advertising rule and does nothing for a client who can't name the problem, so ask what the rules allow before you design.
- Segments by age: a young tenant and an older tenant have the same problem, so split by issue type and by whether the person has used a lawyer before.
- "An algorithm matches them": say what goes in, what comes out and what decides who gets the request.
- Dropping the people who did nothing: size them before you leave them out.
- A revenue goal with no sum behind it: work out year-one revenue against the budget before you promise it.

### 7. Check yourself after you try it

- Did I ask what the company wants in year one before I picked a user?
- Did I pick one client type and one lawyer type, each with a criterion?
- Did I say the problem in one sentence with no feature inside it?
- Could I explain how a request becomes a booked consult, step by step?
- Did my business model work within the rules on lawyer advertising and fees?
- Did my metric measure clients who paid and came back, and did I say where its baseline comes from when the kit has none?
- Did I say what happens when client and lawyer take the matter offline?
:::

## Score yourself

This is a product design case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "We take a commission from lawyers on every lead" | A revenue model checked against the rules before it is proposed, and a year-one view built from the sums |
| User-centricity | Four personas by age, no pick | One client type and one lawyer type, each picked on a criterion said aloud and checked against the issue mix |
| Product taste | A directory, a chat and a review system: three versions of one idea | Ideas that differ in kind, one pick, a clear list of what's dropped and a matching rule you can explain |
| Communication | Rebuilds the whole product after counsel's three rules | Keeps the diagnosis, changes the revenue and trust design, and says what got dropped |

::: sources
Built on:
- XLRI Prometheus PM Casebook 2025
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: XLRI Prometheus PM Casebook 2025, p.43
[^2]: Bar Council of India Rule 36, summarised by [SCC Online](https://www.scconline.com/blog/?p=327018)
[^3]: Bar Council of India Rule 20, discussed in [Deccan Herald](https://www.deccanherald.com/opinion/an-unethical-practice-2038812)
