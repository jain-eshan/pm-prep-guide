---
id: b1-product-sense
title: Product sense and app critique
section: learn
order: 3
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-18
edited: 2026-12-18
answer_status: draft
summary: Answer "which product do you love" and "critique this app" with a view of your own, one flaw and one change you can defend when they push.
prereqs: [a2-toolkit]
group: question-types
question_type: product-sense
related: [b2-product-design, b3-product-improvement, b6-metrics, r1-discovery-and-design-frameworks, spotify-improve]
tags: [product-sense, favourite-product, app-critique, teardown, journey, ux-principles, taste]
---

# Product sense and app critique

"Which product do you love?" sounds like the easy question, and it's where a lot of people end up describing screens. This page helps you get to a view you can defend: what problem the user had, one decision you admire, one flaw, one change and the number you would watch. The same approach works for "critique this app". It takes about 20 minutes to read. I'd also do the daily teardown at the end, because that's how your view gets better.

::: try
**Test yourself first.** Open the UPI app you use most. Set a 60-second timer and say out loud, no notes: who it is really built for, the one problem it removes, what it does when a payment fails, and one change you would make plus what could go wrong with it. Write your four lines down.

The worked answer below uses a payments app too. If you couldn't say what happens when a payment fails, you've probably used the app a hundred times without noticing.
:::

## What the interviewer is testing

The interviewer has about twenty minutes and can't watch you build a product for three years. So they give you something you already know, and see what you notice. Do you see only a screen, or also the person who was stuck and what the company wanted in return? "Which product do you love", "critique this app" and "tear down X" all test this. Ravi Mehta, who worked at Tinder, Facebook and Tripadvisor, calls the first one his favourite interview question and says it can run from five minutes to an hour.[^1] The handbook from ISB's Business Technology Club calls it one of the most common, often followed by "how would you improve it",[^2] and candidates report being asked for three likes, three dislikes and three improvements.[^3]

What gets scored:[^4][^5][^2]
- **The problem behind the feature.** You can say what was bothering someone before the feature existed.
- **A position.** You take a side and give a reason. Weak answers list pros and cons.
- **Evidence from use.** You mention things you tried, saw, or compared with a rival.
- **The business link.** You connect the feature to a goal and a number.
- **Balance.** You can criticise without sneering and praise without gushing.

## The approach

There are five moves. Keep them to yourself when you answer. They're there so you don't spend six minutes describing screens.

```diagram
type: flow
title: Reading a product in five moves
steps:
  - Frame | What it is, who uses it, for what job
  - Walk | Stage by stage, find where user and company pull apart
  - Judge | Three principles, tested on the product
  - Decide | One praise, one flaw, one change, one metric
  - Close | Twenty seconds, then stop
```

### 1. Frame the product and the job

Say in one line what the product is, who it serves and the [job they hire it for](#r1-discovery-and-design-frameworks~jtbd). Then ask yourself what they would do if the app did not exist, and whether that is better or worse.[^6] A course on software product management at ISB explains this with ChatGPT. People needed help editing and summarising long before it existed, and they paid editors or asked friends. The need stayed the same and only the way of meeting it changed, so name the old need first.[^7] If the prompt is open, pick a goal such as growth, engagement, retention or revenue.[^6][^8]

::: say
"Splitwise settles shared expenses in a group. The job is making sure nobody feels cheated after the trip. Without it people use a notes app, a calculator and arguments."
:::

### 2. Walk the journey, stage by stage

Most of your view will come from this step, so I'd give it the most time. Break the experience into stages (a [user journey map](#r1-discovery-and-design-frameworks~user-journey-map) in your head) and ask four things at each: what is the user's problem, which feature answers it, what the business is after, and what number would show it working. Here's my pass at a food-delivery app. The entries are plausible ones, and they aren't claims about what Swiggy does.

| Stage | User problem | Feature | Business goal | Metric |
|---|---|---|---|---|
| Discovery | "I am hungry and have no idea what I want" | Personalised rows, reorder tile | More orders per user | Sessions reaching add-to-cart |
| Search | "I know the craving, the dish has three names" | Dish-level search, typo tolerance | Convert high intent | Search-to-add, searches with no result |
| Menu | "Which dish is good, and what will it cost me" | Photos, bestseller tags, veg filter | Lift menu-to-cart | Menu-to-cart rate |
| Cart | "I am counting rupees and the fees surprise me" | Fee breakdown, coupons, "add a drink" | Higher order value | Order value, carts abandoned |
| Payment | "Will it fail, will I pay twice" | Saved UPI, retry | Fewer lost orders | Payment success rate |
| After order | "Where is my food, who fixes a wrong order" | Live tracking, one-tap refund | Repeat orders | 30-day repeat, support contacts per order |

I'd talk about the row where the user and the company want different things. In the cart, "add a drink" raises order value but adds clutter for someone who already feels the bill is high. That gives you something to say, and it's also the place for a [counter-metric](#r4-metrics-and-formulas~guardrail-and-counter-metrics), such as drinks removed from the cart.

To find the problem behind any one feature, ask what users did before it, who was annoyed enough to ask for it, and what breaks if you remove it. Take the "Simplify debts" setting in Splitwise. A feature list says it "reduces transactions". The complaint behind it tells you more: after a trip, six people owe each other small sums in a tangle and nobody wants to do the maths. The setting changes no one's total, it only cuts the number of payments.[^9] In the milkshake study, buyers said they were hungry, but the job was getting through a long, boring commute. So ask "what did you use last time", which gets you further than asking what people want.[^10]

### 3. Judge against three principles

Pick three that fit this product and say what they are before you use them. Lewis Lin's advice is to reveal your criteria, cap them at three, show how the product meets or misses each, and back it with evidence and a contrast with a similar product.[^5] His sample answer judges LinkedIn endorsements as innovative, useful and honest, three picks from the designer Dieter Rams's ten principles, and he says the four safest to cite are innovation, utility, ease of use and honesty.[^5] The [app critique scorecard](#r1-discovery-and-design-frameworks~app-critique-scorecard) shows what a weak and a strong use of each looks like.

For screens and flows, I'd use [usability heuristics](#r1-discovery-and-design-frameworks~usability-heuristics) (rules of thumb for whether an interface is easy to use), because you can test them.[^11] Each of these takes a minute on your phone.

| Principle | A check you can run |
|---|---|
| You can see what is happening | Go offline mid-payment. Does it say whether money moved? |
| It speaks your language | Would your parents understand the labels? |
| You stay in control | Can you undo a wrong tap? |
| Errors help you recover | Type a wrong amount. What does it say you should do next? |

Start from the job and work forward, and leave visuals until you've shown whether the app does its job.[^12] Colours and icons are easy to see, but they don't tell you much.

**When not to use a set of principles.** If the question is narrow ("improve the checkout page"), go straight to the decision on that page. New products belong to [designing a new product](#b2-product-design), and "revenue is down" to [root cause analysis](#b8-rca).

### 4. Decide: praise, flaw, change, metric

Give one decision you admire and why it's right for this user. Then one flaw, and one change with the cost it creates and the number you would watch. If you only praise, it sounds as if you assume whatever shipped is right. If you only find flaws, you come across as a tough grader, and Shreyas Doshi's point is that calling everything bad takes no taste. Taste is spotting what is really good before the results are in.[^13]

Then argue the team's side. What would they say if you called the flaw a mistake? If they'd have a good reply, you've found a trade-off your change has to respect. If they wouldn't, you've found a gap. Take a side in both cases. I'd also name what already works and must be kept, because people over-report pains, and a fix that breaks a gain is a bad fix.[^10]

::: say
"I'd keep the dish-level search, because it matches how people crave food. The weak spot is the fee surprise in the cart. I'd show the full price from the menu, which may lower menu-to-cart at first, and I'd watch completed orders, not just carts."
:::

### 5. Close in twenty seconds

Say what you recommend, why it helps the user and the company, and why you chose it over the alternatives. Then stop.[^2]

**The long form.** If the prompt is "tear down X and improve it", you'll need more than the five moves. One casebook from XLRI, a business school, runs it as eight steps: fix the goal, list the stakeholders and their pains, find gaps along the journey, rank the problems, brainstorm with trade-offs, rank the ideas by impact against effort, pick metrics, and summarise on one slide.[^8] I'd borrow its metric step for any answer. It has an awareness number (low means people have not found the feature), an adoption number (low means they cannot use it) and a number you must not disturb. For that longer prompt, use [improving a product](#b3-product-improvement).

## Worked answer

Prompt: "Critique Google Pay for me. You have about eight minutes." The angle comes from an XLRI teardown of Google Pay, which lists failed or stuck payments, no feedback and low trust in resolution as consumer pains, and shop owners who need instant confirmation.[^14] The app may behave differently today, so try it on your own phone.

::: example title="Worked answer: Critique Google Pay"
**Frame.** "Google Pay is a front end for UPI, India's instant bank payment system, for paying people and shops. The job is to move money in seconds and know it worked. The alternatives are cash and other UPI apps such as PhonePe and Paytm.[^14] I'll take the person paying, not the merchant."

::: why
Saying which side you're taking stops you from touring the whole app. Merchants are a different user with different problems.[^15]
:::

**Walk.** "Link a bank account, find a payee by QR code, contact or number, enter the amount and PIN, see a result, then history or help. Sign-up is light, running on a phone number and bank linking.[^15] The stage I care about is the result screen and what follows a failure."

**Why that stage.** "The user's problem is 'did my money go'. The company wants to be the default app, since sending money to a person is free and the revenue sits in recharges, bill payments and promotions.[^14] Trust at the moment of failure decides whether the user opens a rival next time."

**Judge, praise, flaw.** "I'll test three things: can I see what is happening, can I recover from an error, and is it honest with me. The core flow is short, which fits the product's strength, simplicity.[^14] But when a payment fails or hangs, the user has to guess whether money left and when it comes back. The bank decides most of that. The app decides what the user is told."

**Change and metric.** "A plain-language status that says what is known, what is not, and when to check again, plus one button to share a receipt with the shop. The risk is over-promising: if it says 'back by tomorrow' and it is not, trust falls further, so it should state only what the payment network confirms. I'd watch the payment failure rate, repeat attempts within five minutes of a failure, which signal a risk of paying twice, and the share of statuses later corrected."

**The interviewer pushes.** "Failed payments are mostly a bank problem. Why is this a product answer?"

::: why
The interviewer wants to see whether you defend or rethink. Split the problem into what the product controls and what it doesn't.
:::

**The correction.** "Fair. I can't fix a bank outage, so I shouldn't judge this change on the failure rate. What the product owns is the user being unsure after a failure. I'll drop that metric and watch double attempts and support contacts."

**Close.** "I'd make the result screen say what is known, when to check and what to do, because a failed payment is where trust is lost. I'd guard against over-promising by showing only confirmed facts."

::: why
The answer stays on one stage, connects it to the company's goal, and drops a metric when the interviewer shows it doesn't fit.
:::
:::

Now go back to your four lines. Did you say what happens when a payment fails? If you didn't, you've only looked at the app when things go right.

## Weak vs strong

Here are two answers to "Tell me about a product you love". Pick a product you really use, because the follow-up questions last longer than a minute.

**Weak.** "My favourite product is Instagram. It has a great interface and I use it every day. Reels are very engaging and the algorithm is good. I would improve it by adding more features and making it faster."

**Strong.** "I love Splitwise. It takes the awkwardness out of money between friends after a trip: who paid, who owes whom, and nobody wanting to be the one who asks. What I like is Simplify debts. It changes nobody's total and only cuts the number of payments, so it removes a chore instead of adding a feature.[^9] What I don't like is that a settlement can be marked done by one side, so a group can argue over whether money moved.[^16] I'd add a one-tap confirm from the receiver, at the cost of one extra step, and watch how often settled balances get reopened."

| Weak | Strong |
|---|---|
| Picks what everyone picks | Picks one they use and can defend |
| "Great UI, very engaging" | Says in one sentence what problem the user had |
| Lists features | Names one design decision and why it's right |
| No flaw, or a cosmetic one | A real flaw, with the reason it might exist |
| "Add more features" | One change, what it costs, one number |
| Talks for several minutes | Talks for one to two minutes, then waits for the questions |

## Mistakes to avoid

::: trap
**Giving a tour.** You describe the home screen, then the tabs, then the profile. Interviewers want your reasoning, and one business-school casebook lists long interface description as a common mistake.[^4] **Fix:** say what it is in one sentence, then why it works or doesn't.
:::

::: trap
**Starting with looks.** None of it matters if the app fails its core job.[^4][^12] **Fix:** start from the job and the journey, and mention visuals only when they cause a problem for the user.
:::

::: trap
**All praise or all demolition.** If you only praise, it sounds as if you can't judge,[^12] and only criticising is just as easy to do. **Fix:** one decision you admire, one flaw, one change with its cost.
:::

::: trap
**A favourite product you can't defend.** Interviewers ask a lot about the product you pick, and some want a second and third favourite.[^17][^18] **Fix:** pick one you use weekly and have torn down at least three times. Avoid products too simple to discuss for ten minutes, and direct rivals of the company interviewing you.[^19] Have one more ready that isn't software.
:::

::: trap
**A tiny improvement.** "Reduce the crash rate" only shows you can spot a bug. The handbook's advice is to be strategic, not tactical.[^20] **Fix:** pick a change that solves a real user problem and name the number it moves.
:::

::: trap
**Critiquing for yourself.** "I find this confusing" is one person's view. Relate it to the people who use the product.[^9] **Fix:** say who is confused and why. Your own reaction is a good place to start, but it doesn't prove anything.
:::

## When the question changes

**Healthcare in smaller Indian cities (a Practo or Tata 1mg teardown).** The method is the same, but the constraints change which stage you talk about. One patient journey runs: identify the need, find a doctor, book, pay, consult, get medicines, follow up, review.[^21] As you go through it, check these.
- **Language and reading.** Many users read little English. Literacy at age 7 and above was 77.5 percent in rural India and 88.9 percent urban in 2023-24, 80.9 percent overall.[^22] Ask whether the app works by voice and icons, and whether language is the first screen.
- **Trust.** People want to know "is this doctor real and is this medicine genuine".[^23] Look for registration numbers, the fee up front and a prescription a local chemist will accept.
- **Connectivity.** Video calls drop and flows confuse, especially for older patients,[^24] so a consultation needs a phone call to fall back on.
- **Who holds the phone.** A son in Bengaluru may pay for a parent who taps nothing, so you have two users. Casebook advice includes voice support and accounts linked to a caregiver.[^25]

I'd pick the stage from prescription to medicine. The patient wants the right tablets safely and cheaply, the company wants the order, and it only works for both if trust is high. One casebook prompt is exactly this: Practo consultations do not turn into medicine orders.[^25] Count complaints about substituted medicines beside your conversion number.

**Marketplaces and B2B (business to business).** Critique both sides. For Zomato that means pains for diners and for restaurants.[^26] Say whose side you take and what it costs the other. Sometimes one product has two kinds of user, such as a shopper who buys a pen in two minutes and another who browses for twenty. Serve the main one first, and then the next without making it worse for the first.[^10]

**Hardware, or a favourite that is not software.** One candidate picked a bicycle tool and was asked what they liked, how they would improve it and what it cost.[^27] Be ready to talk about materials, durability, price and repair.

**AI features.** I'd critique the failure: what happens when it's wrong, and can the user tell?[^23]

## Practise

**Time box.** Take one to two minutes for a favourite product before the follow-ups,[^2] five to eight for an assigned app, and 20 seconds to close in both. In that time you'd frame the job in one line, find the stage where the user and the company want different things, and give one praise, one flaw and one change with its number.

**Score yourself.** Record an answer on an app you have not prepared, then score each row from 1 to 5 from the playback.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| The job | "It is a payments app lots of people use." | "The job is moving money in seconds and knowing it worked. The alternative is cash." |
| Evidence from use | "Great interface, very engaging." | "I went offline mid-payment and it did not say whether money moved." |
| View | A tour of screens, or praise only | Finds where the user's need clashes with the company's goal, and takes a side |
| Change and close | "Add more features", then trails off | One change, its cost, a metric, a counter-metric, a 20-second close |

**A 20-minute daily teardown.** Kevin Yien describes product sense as deciding well on thin data, built by making many decisions and writing down why.[^28] Stewart Butterfield says taste can be practised, and that small things, such as who tilts an umbrella on a narrow pavement, are worth noticing.[^29] So I'd do one app a day. Use it for 5 minutes on a real task, name the problem in 3, fill in the grid for one stage in 6, write your view in 4, and spend 2 comparing with a rival. Spend the first minute as a brand-new user, who Scott Belsky says is lazy, vain and selfish.[^30] Jules Walter, the first PM on Slack's growth team, also suggests watching other people use a product two to four times a month, and asking at each new screen what they're thinking and how it makes them feel.[^31] Move between payments, food delivery, travel, health and hardware.

**Prompts, easy to hard.**
1. **Tell me about a product you love and use often.** Trains stating your criteria up front. (Decode and Conquer, Lewis C. Lin, ch.1)
2. **Name a product that is designed poorly.** Trains naming a flaw with specifics. (Decode and Conquer, Lewis C. Lin, ch.1)
3. **Critique LinkedIn endorsements.** Trains three criteria with evidence. (Decode and Conquer, Lewis C. Lin, ch.1)
4. **Critique Splitwise.** Trains finding the complaint behind a feature. (IIMC PMTech Casebook 2023-24, p.55-56)
5. **Critique the Zomato app.** Trains two-sided users. (IIMC PMTech Casebook 2023-24, p.65)
6. **What are your top three favourite apps, and how would you improve one?** Trains breadth, then depth. ([Aced question](https://www.aced.io/questions/1876))
7. **Critique and improve Spotify.** Trains picking one kind of listener. (IIMB Sigma PM Casebook 2025-26, p.80-81)
8. **Tell me about a favourite product that is not software.** Trains cost and durability; asked at Walmart. (XLRI Prometheus PM Casebook 2025, p.201)
9. **Improve your favourite product with AI.** Trains judging the failure case. ([Aced question](https://www.aced.io/questions/7414/improve-favorite-product-with-ai))
10. **Practo consultations are not turning into medicine orders. Walk the journey and say where it breaks.** Trains finding the clash between user and company. (IIMA ProdMan PrepBook 2025-26, p.173)

Expect follow-ups such as why it's your favourite, what would make you stop using it, who it isn't for, and how you'd know your change worked.

## Check yourself

::: recall
Q: What are the five moves in reading a product?
A: Frame the product and job, walk the journey, judge against three principles, decide (praise, flaw, change, metric), and close in twenty seconds.
Q: What four questions do you ask at each journey stage?
A: The user's problem, the feature that answers it, the business goal, and the metric that shows it working.
Q: Where does a point of view usually live?
A: At the stage where the user and the company want different things, such as an upsell in a cart where the bill already feels high.
Q: How do you find the problem behind a feature?
A: Ask what users did before it, who wanted it, and what breaks if it is removed.
Q: "Failed payments are a bank problem, not a product problem." What do you do?
A: Agree, split what the bank controls from what the product controls (what the user is told and can do), and change the metric to match.
Q: You are asked for a non-software favourite and have nothing ready.
A: Pick an object you use often: the problem it solves, two things you like, one you would change, and what it costs.
Q: In a Practo-style app for smaller towns, which stage do you critique and why?
A: Prescription to medicine. The patient's need and the company's goal meet only if trust is high.
:::

## Go deeper

- Decode and Conquer, Lewis C. Lin, ch.1: Rams's ten principles and three sample answers, to see criteria stated up front.
- [Lenny's Podcast, Ravi Mehta](https://www.youtube.com/watch?v=tncs0m5pmQg&t=4654s), from 01:17:34: why he asks for a product you love and how the follow-ups run.
- [Lenny's Podcast, Scott Belsky](https://www.youtube.com/watch?v=HCKosdV1J-8&t=560s), from 00:09:20: the first 30 seconds as a new user, for your opening minute.
- [Lenny's Podcast, Kevin Yien](https://www.youtube.com/watch?v=xOTO98MXG9o&t=2183s), from 00:36:23: making many decisions and writing down why, which is the idea behind the daily teardown.
- [Discovery and design frameworks](#r1-discovery-and-design-frameworks): jobs to be done, journey maps and the critique scorecard as one-page cards.
- XLRI Prometheus PM Casebook 2025, p.91-125: teardowns of Uber, Google Pay, Zomato, Netflix and others. I'd write your own before reading theirs.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMC PMTech Casebook 2023-24
- IIMB One Stop ConceptBook
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 3 web sources, 5 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 18 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [Lenny's Podcast, Ravi Mehta, 01:17:34](https://www.youtube.com/watch?v=tncs0m5pmQg&t=4654s)
[^2]: ISB BTC Handbook 2024, p.19
[^3]: ISB BTC Handbook 2024, p.107
[^4]: IIMC PM Casebook 2023-24, p.54
[^5]: Decode and Conquer, Lewis C. Lin, ch.1
[^6]: IIMB One Stop ConceptBook, p.46
[^7]: ISB Software Product Management course, session 1
[^8]: XLRI Prometheus PM Casebook 2025, p.90
[^9]: IIMC PM Casebook 2023-24, p.55
[^10]: ISB Software Product Management course, session 2
[^11]: IIMA ProdMan PrepBook 2025-26, p.62
[^12]: IIMB One Stop ConceptBook, p.50
[^13]: [Lenny's Podcast, Shreyas Doshi, 00:32:59](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^14]: XLRI Prometheus PM Casebook 2025, p.95
[^15]: XLRI Prometheus PM Casebook 2025, p.96
[^16]: IIMC PM Casebook 2023-24, p.56
[^17]: ISB BTC Handbook 2024, p.94
[^18]: ISB BTC Handbook 2024, p.104
[^19]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^20]: ISB BTC Handbook 2024, p.20
[^21]: IIMA ProdMan PrepBook 2025-26, p.171
[^22]: PLFS 2023-24: overall rate from [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2109862); rural and urban rates as reported by [tribuneindia.com](https://www.tribuneindia.com/news/premium/indias-literacy-scorecard-marked-by-persistent-inequalities)
[^23]: IIMA ProdMan PrepBook 2025-26, p.120
[^24]: IIMA ProdMan PrepBook 2025-26, p.172
[^25]: IIMA ProdMan PrepBook 2025-26, p.173
[^26]: XLRI Prometheus PM Casebook 2025, p.98
[^27]: XLRI Prometheus PM Casebook 2025, p.201
[^28]: [Lenny's Podcast, Kevin Yien, 00:36:23](https://www.youtube.com/watch?v=xOTO98MXG9o&t=2183s)
[^29]: [Lenny's Podcast, Stewart Butterfield, 00:15:49](https://www.youtube.com/watch?v=kLe-zy5r0Mk&t=949s)
[^30]: [Lenny's Podcast, Scott Belsky, 00:09:20](https://www.youtube.com/watch?v=HCKosdV1J-8&t=560s)
[^31]: [How to develop product sense, by Jules Walter, Lenny's Newsletter, 2022](https://www.lennysnewsletter.com/p/product-sense)
