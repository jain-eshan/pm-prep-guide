---
id: t6-lab-data-ml
title: "Tech lab 6: Data, recommenders, fraud, queues and privacy"
section: learn
order: 23
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-12-17
answer_status: draft
summary: How to answer a fraud, recommender or capacity question as a PM. Find out where the truth comes from, set the cut-off from what each mistake costs, work out how many people the system needs, and use only the data users agreed to.
prereqs: [t5-lab-models, b6-metrics]
tags: [data, recommender, cold-start, fraud, rules-vs-models, precision, recall, threshold, queues, capacity, littles-law, privacy, dpdp, health-data]
group: labs
question_type: technical
industry: []
related: [t3-lab-evals, t5-lab-models, b6-metrics, b13-tech, i01-payments-upi, r6-technical-and-ai-fundamentals, prep-loop]
---

# Tech lab 6: Data, recommenders, fraud, queues and privacy

If someone tells you a merchant has a fraud problem, or asks you to design a recommender, "we would train a model" is the answer most people reach for, and it leaves out everything the PM has to decide. The interviewer wants to hear where you'd set the cut-off, how many people you'd need and what you'd tell users about their data. This page goes through all three in about 20 minutes. The numbers in the examples are made up unless a footnote gives a source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "One of our merchants is experiencing increased fraud. How would you address this issue?" This was reported at DoorDash, TikTok and Stripe on Aced, last in June 2026.[^1] Answer it as a PM at an Indian payment gateway whose merchant is a D2C electronics store. Write three lines: your first question, rules or a model, and the one number you would set before you switch anything on.

The worked answer below uses this exact question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

A fraud check, a recommender and a support queue look like different questions, but I think of them as the same machine. Each one guesses about every item (this order, this dish, this ticket), acts on the guess, and pays for being wrong in both directions. Engineers can build the part that scores. They need the PM to say what a wrong guess costs, how many wrong guesses the team can absorb, and what users were told about their data.

They're listening for whether you:
- ask where the truth comes from and when it arrives. Card fraud is often confirmed weeks later, when a chargeback comes in.
- start with rules when you have no labels, and say what would make you move to a model.
- set the cut-off from the cost of a miss against the cost of a false alarm, and report precision and recall at it (accuracy won't help here).
- size the human work the system creates: reviewers, wait time, how busy they are.
- collect only the data the feature needs and can say what the user was told.

## The approach

**1. Size it, and find where the truth comes from.** Ask how big the problem is and how you know a case was bad. For fraud, the truth arrives late and only for cases someone checked. For a recommender, a click arrives in seconds, but what you care about (did they come back) takes weeks. If the truth is slow, pick a faster stand-in metric and check it against the slow one. You could ask: "Before I pick a fix: how many cases, and how long until we know which ones were bad?"

**2. Rules first if you have no labels.** A label is a past case with a known answer. A rule is a line anyone can read: "hold orders over Rs 50,000 from accounts less than a day old". You can ship rules in days, you can explain them to the merchant or customer you inconvenience, and you don't need any history. The catch is that they're brittle, because fraudsters learn them and route around them.

| | Rules | Model |
|---|---|---|
| Needs to start | Nothing but a pattern you have seen | Hundreds of confirmed cases |
| Explaining a hold | Anyone can read the rule | Needs reason codes |
| Catches | One known pattern per rule | Many weak signals combined |
| Breaks when | Fraudsters learn the rule | Behaviour drifts; it needs retraining |
| Best for | Launch, hard limits, legal rules | Scale, subtle patterns, ranking |

I'd go with rules first and have people review what the rules catch, because those review decisions become the labels a model learns from. You could say: "Three rules and a review queue now. At a few hundred confirmed cases, I'd test a model against the rules on last month's data."

**3. Set the cut-off from what each mistake costs.** You can be wrong in two ways. A miss costs the fraud loss. A false alarm costs review time, and a blocked genuine customer who may not come back. If a miss costs Rs 2,000 and a review costs Rs 100, it pays to review anything more than 100 / (2,000 + 100), about 5 percent likely to be fraud. That's the cost-weighted threshold from [t5](#t5-lab-models).

Then report **precision** (of what you flagged, the share that was really fraud) and **recall** (of all the fraud, the share you flagged) at that cut-off. Never quote accuracy on a rare event: if 1 order in 100 is fraud, a check that flags nothing is 99 percent accurate. The formulas are on the [precision and recall card](#r6-technical-and-ai-fundamentals~precision-recall-and-f1). You could say: "A miss costs about twenty times a review, so I'd review anything above roughly 5 percent and accept that most reviews will be genuine."

**4. Use three bands.** Let most orders through, and block only what breaks a hard rule. For the ones in the middle, send them to a person, or add a bit of friction so you don't have to decide: a one-time password, a call from the merchant, a short cooling period. Friction is cheaper than a reviewer and kinder than a block. You could say: "Pass, check, block, and the middle band gets an OTP before it gets a human."

**5. Size the queue the system creates.** Every flag is someone's work. You need to know how many items arrive a day, how many one person clears a day, and how busy you'll let them get. After that, two rules of thumb are usually enough.

- **Little's law.** Items waiting = items arriving per day × days each item spends in the system. If 100 flags arrive a day and each takes 2 days to clear, there are about 200 in the queue.
- **Waits climb sharply near full.** In the simplest queue model, the wait before service is about utilisation / (1 − utilisation) times one task's length.

```diagram
type: funnel
title: Average wait in a simple queue, in multiples of one review's length
stages:
  - 50 percent busy | 1x | Comfortable
  - 80 percent busy | 4x | Where most teams plan
  - 90 percent busy | 9x | Monday backlogs
  - 95 percent busy | 19x | The backlog never clears
```

Real queues differ, but the shape holds, which is why teams plan for people to be 70 to 80 percent busy and leave some slack below 100. You could say: "If every one of 110 flags a day goes to a person, at 40 reviews per person per day three reviewers would be over 90 percent busy. I'd staff four, send part of the band to an OTP first, or raise the cut-off."

**6. For a recommender, use two stages and name two problems.** First pull a few hundred candidates cheaply (popular nearby, similar to what you liked, what people like you bought). Then rank them with a model that predicts the action you want, and re-rank for rules: in stock, not shown five times already, some variety.

Interviewers will ask about two problems, so bring them up yourself. **Cold start** means a new user has no history, so start from location and one onboarding question. **Feedback loops** happen because the system learns only from what it showed, so popular items get more popular, and you should keep a small share of slots for new items. Clicks come in fast, but I'd judge it on the slow outcome (repeat orders, sessions completed, 4-week retention). You could say: "Candidates, ranking, rules. Cold start from city and one question. Judged on 4-week repeat rate, with irrelevant-suggestion complaints as the guardrail."

Here's a sketch for a food delivery home screen (made up, so don't quote it as how Swiggy or Zomato build theirs). The candidates are the 300 restaurants that deliver to your pin code within 40 minutes, and the ranker orders them by the chance you order in this session. The rules drop anything closed or out of stock, cap one cuisine at three slots and keep two slots for new restaurants. A first-time user in Indore gets the most-ordered places in their pin code at that hour, plus one question ("veg only?"). Success is the share of new users who order again within four weeks, whatever the taps on the row say.

**7. Collect less, say why, keep a trail.** You should know the basics of India's Digital Personal Data Protection Act, 2023 and its Rules, notified on 14 November 2025. The Act's principles include purpose limitation, data minimisation and storage limitation. The Rules:
- give an eighteen-month phase-in.
- require a separate, plain consent notice that states the specific purpose.
- require the company to tell affected users without delay after a breach.
- give people the right to access, correct and erase their data, with requests answered within ninety days.

A child's data needs verifiable consent from a parent, except for essential services such as healthcare and education. Penalties go up to Rs 250 crore for failing to keep reasonable security safeguards.[^2]

For you as the PM, this turns into product work: one purpose per consent line, only the fields the feature needs, a deletion flow that works, and a log of who opened which record. The phase-in is still running, so look up the dates before you quote one. You could say: "Reviewers see the order, the device and the pin code, and nothing else about the customer's history. Every record they open is logged."

**When not to build any of this.** If the problem is small, one rule and a weekly check will do better than a system. Twenty bad orders a month need an audit, and building a model or a review team for them would be a waste. So size it before you design anything.

## Worked answer

This is the question from the top of the page, answered as a PM at an Indian payment gateway. I made up the numbers.

**Clarify.** "Which merchant, what changed, and how do we know it's fraud? Is it stolen cards, accounts taken over, or customers disputing real orders? Who pays when we miss one?"

Assume it's a D2C electronics store with about 40,000 card orders a month at Rs 2,000 each. Disputed orders rose from about 3 in 1,000 to 12 in 1,000 over two months. Most are stolen cards on new accounts. The merchant loses the order value plus a dispute fee, and disputes arrive three to six weeks after the order.

::: why
Each of these questions changes the design, because it tells you the type of fraud, the size, and how late the truth arrives.
:::

**Size it.** "12 in 1,000 of 40,000 is about 480 bad orders a month, close to Rs 10 lakh. That's worth a focused fix, but I wouldn't start a six-month model project before we know the pattern."

**Find the pattern.** "Before any rule, I'd cut the last two months of disputed orders by account age, order value, delivery pin code and device. If most come from accounts under a day old buying phones over Rs 15,000, that's the first rule."

::: why
The candidate says what they expect to find, then makes one cut to test it. The interviewer is watching whether you ask for data with a reason.
:::

**Rules and bands.** "I'd start with three rules: new account plus high value, many cards tried on one device within an hour, and a delivery address shared by accounts with past disputes. The middle band gets an OTP and a callback from the merchant. Only the shared-address rule with a past confirmed dispute blocks outright."

**The cut-off.** "A missed fraud order costs about Rs 2,000 plus the fee. A review costs about Rs 100. So reviewing anything over roughly 5 percent likely to be fraud pays. Rules don't give a probability, and disputes take up to six weeks, so I'd judge each rule early on its OTP and call outcomes, and again on orders at least six weeks old. I'd drop any rule where fewer than 5 in 100 flags turn out to be fraud."

**The interviewer pushes.** "Your rules flag 2,400 orders a month and only 240 are fraud. Ninety percent of the people you stopped were genuine. Isn't that terrible?"

"Precision is 10 percent and recall is 50 percent: we catch half the fraud, and nine in ten checks are genuine buyers. It still pays. 240 caught orders save about Rs 5 lakh, and even if all 2,400 checks went to a person they'd cost about Rs 2.4 lakh. Most clear on OTP, so the real cost is lower. What worries me is the genuine buyer who drops at the OTP. So my guardrail is the share of genuine flagged orders that still complete. If that falls below 80 percent, the rule costs more in lost sales than it saves."

::: why
Low precision sounded like a failing grade, and the answer explains what it buys in recall. Then it names who pays for the false alarms, and turns that into a guardrail with a number.
:::

**Size the queue.** "2,400 flags a month is about 110 a working day. Most clear on OTP. Say a third need the merchant's call, about 35 a day. At 10 minutes a call and 7 working hours, one person clears about 40 a day, so one person would be close to 90 percent busy. Two people keep the wait under a day."

**When to move to a model.** "After three months, review gives us several hundred confirmed fraud orders and thousands of confirmed genuine ones. Then I'd test a model against the rules on last month's orders, and switch only if it catches at least a quarter more fraud at the same number of checks. The shared-address block stays a rule."

**Privacy.** "The person calling sees the order, the device and the pin code. They don't see the customer's other purchases. Every record opened is logged, and we delete dispute data once the dispute window is over."

**Close.** "Three rules, an OTP band and two people on calls. Success is disputed orders down from 12 to about 6 in 1,000 within two months, lower once a model is in, with at least 80 percent of genuine flagged buyers completing. If completion drops below that for two weeks, I'd pull the weakest rule."

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| First move | "We would train an ML model on past orders." | "What kind of fraud, how many orders, and when do disputes arrive?" |
| Metric | "98 percent accuracy." | "Precision and recall at a cut-off set from a Rs 2,000 miss and a Rs 100 review." |
| Action | Block everything flagged. | Lets most pass, checks some with an OTP or a call, and blocks only on the hard rule. |
| People | Not mentioned. | "35 calls a day, 40 per person, so two people." |
| Recommender | "Use collaborative filtering." | "Candidates, ranking, rules. Cold start from city, and I'd judge it on repeat rate." |
| Data | "We use all the data we have." | "Only the fields the check needs, the purpose in the consent notice, and every view logged." |

## Mistakes to avoid

::: trap
**Quoting accuracy on a rare event.** When 1 in 100 cases is bad, you'd score 99 percent by doing nothing. **Fix:** give the base rate, then precision and recall at a stated cut-off.
:::

::: trap
**A model with no labels.** You have nothing to train on yet, and the first version has to be explainable to the people it stops. **Fix:** start with rules plus review, and say how many confirmed cases you need before you test a model.
:::

::: trap
**Forgetting the truth arrives late.** If disputes come in weeks later, last week looks clean because nobody knows yet. **Fix:** say when labels arrive, and judge the system on cases old enough to have them.
:::

::: trap
**A cut-off nobody can staff.** If your flag rate needs five reviewers and you have two, genuine customers wait for days. **Fix:** work out arrivals, clears per person and how busy they will be before you commit to a cut-off.
:::

::: trap
**Judging a recommender on clicks.** Clicks reward bait and keep showing the same popular items. **Fix:** use a slower outcome metric plus a guardrail.
:::

::: trap
**Leaving privacy to legal.** Interviewers expect the PM to design the consent line, the fields shown and the deletion flow. **Fix:** say what the feature needs, what the user is told and who can see it.
:::

## When the question changes

- **Payments and lending.** Decisions happen in milliseconds and the loss is the full amount, so rules and scores run before the money moves, and friction does much of the work. See the [payments brief](#i01-payments-upi).
- **Marketplaces and delivery.** Here the queue is made of riders or kitchens. It's the same sum: orders per hour, deliveries per rider per hour, and how busy you let the fleet get. Staff for the peaks, such as rain or Friday dinner, because the average will mislead you.
- **Content and social.** Recommenders and abuse detection share data. A feed tuned only for watch time can raise reports and blocks, so make those your guardrails.
- **Healthcare and insurance.** A wrong hold can delay someone's care or a small clinic's cash, so false alarms cost more than in retail. Take Asha, a PM at a health-tech startup that sells diabetes coaching through insurers. If clinics claimed sessions that never happened, her reviewers would need session dates and counts, and shouldn't see diagnoses or glucose readings. A person should decide any denial, whatever the score says.
- **Tier 2 and 3 India.** Data is thinner and phones are often shared, so one device can carry a whole family's behaviour. I'd lean on location and popularity, and I wouldn't treat a shared phone or a cash-heavy pattern as suspicious on its own.
- **Small B2B products.** Volumes are low enough that rules and a weekly report beat any model, and it's fine to say so.

## Practise

**Time box.** Take six to eight minutes live. I'd spend one on size and truth, one on rules or model, two on the cut-off and bands, one on the queue, and one on privacy and the close.

**Score yourself.** Run one prompt on a timer and score each row from 1 to 5. If a row is at 2, practise that tomorrow.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Truth and size | "We have lots of data." | "About 480 bad orders a month. Disputes arrive in three to six weeks, so I'd judge on older orders." |
| Approach | "Train a model." | "Rules and review now, and a model once we have a few hundred confirmed cases." |
| Cut-off and metric | "High accuracy." | "Review above about 5 percent. Here's precision and recall at that point, and here's the base rate." |
| People and privacy | Neither mentioned. | "Two people at 35 calls a day. Reviewers see three fields, and every view is logged." |

**Prompts, easy to hard.**
1. **Explain precision, recall and confidence to a head of product.** Trains saying the trade in plain words. (ISB BTC Handbook 2024, p.60)
2. **In a screening product, which costs more: a false alarm or a miss?** Trains setting a cut-off from costs. (IIMA ProdMan PrepBook 2025-26, p.71)
3. **A support team misses its four-hour reply promise every Monday. Fix it.** Trains arrivals, clears per person and utilisation. (This guide)
4. **Zepto's delivery times are rising. Find out why.** Trains capacity as a root cause. (IIMB Sigma PM Casebook 2025-26, p.56-57)
5. **Design a mobile banking feature that prevents fraud without hurting convenience.** Trains friction bands. (IIMB Sigma PM Casebook 2025-26, p.66-67)
6. **Design a book recommendation platform.** Trains two stages and cold start. (IIMA ProdMan PrepBook 2025-26, p.255-256)
7. **Design a recommendation system for Amazon and say how you would measure it.** Trains the slow outcome metric. ([Aced question](https://www.aced.io/questions/4845))
8. **How would you detect a fraudulent transaction in a geography where users mostly spend online?** Trains finding signals and setting a cut-off. Asked at Visa. ([Aced question](https://www.aced.io/questions/6019))
9. **Design a system to track review abuse on Amazon.** Trains rules versus models against people who adapt. Asked at DoorDash and Amazon. ([Aced question](https://www.aced.io/questions/4988))
10. **Asha's insurer funds three reviewers and her rules need five. Decide, and sell it.** Trains giving up recall on purpose. (This guide)

## Check yourself

::: recall
Q: 1 order in 100 is fraud and your check flags nothing. What is its accuracy, and why does it matter?
A: 99 percent. Accuracy hides rare events, so give the base rate, then precision and recall at a cut-off.
Q: A miss costs Rs 2,000 and a review costs Rs 100. Above what chance of fraud should you review?
A: 100 / (2,000 + 100), about 5 percent.
Q: Your rules flag 2,400 orders, 240 are fraud, and there were 480 fraud orders in all. Precision and recall?
A: Precision 240 / 2,400 = 10 percent. Recall 240 / 480 = 50 percent.
Q: Why start with rules rather than a model?
A: You have no labels yet, rules ship fast and can be explained, and reviewing what they flag creates the labels a model needs.
Q: State Little's law and use it once.
A: Items waiting = arrivals per day × days in the system. 100 a day that each take 2 days means about 200 waiting.
Q: Why plan reviewers at 80 percent busy, not 100?
A: Waits climb sharply as people get close to full. In the simple model it's about 4 times one task's length at 80 percent, and 19 times at 95.
Q: Name the stages of a recommender and the two problems you will be asked about.
A: The stages are candidates, ranking, and re-ranking with rules. The problems are cold start and feedback loops.
Q: Your fraud check's precision doubled this week. Why might you not believe it yet?
A: Recent cases haven't had time to be disputed or reviewed, so you don't know yet which ones were bad.
:::

## Go deeper

- [PIB backgrounder on the DPDP Rules, 2025](https://pib.gov.in/PressReleasePage.aspx?PRID=2190655): the plain-language summary behind step 7. I'd read it before any fintech or health interview.
- [Precision recall and F1](#r6-technical-and-ai-fundamentals~precision-recall-and-f1) and lab [t3](#t3-lab-evals): how to evaluate any classifier, including a fraud check.
- Lab [t5](#t5-lab-models): the cost-weighted threshold and when to build your own model.
- [Message queues](#r6-technical-and-ai-fundamentals~message-queues): how systems hold work they can't do yet, for the engineering side of step 5.
- [How would you improve YouTube's recommendation algorithm?](https://www.aced.io/questions/5452): a reported question, asked at Google and Meta. Try step 6 on it.
- IIMB Sigma PM Casebook 2025-26, p.66-67: the banking fraud case. Read it after step 4.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2024
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 2026-12-17
:::

[^1]: [aced.io](https://www.aced.io/questions/1022) ACED #1022, reported at DoorDash, TikTok and Stripe, last asked June 2026
[^2]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2190655) PRID 2190655, "DPDP Rules, 2025 Notified", posted 17 Nov 2025
