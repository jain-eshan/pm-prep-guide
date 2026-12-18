---
id: b8-rca
title: Root cause analysis
section: learn
order: 10
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Take "metric X dropped by Y%", check the number is real, find where the drop is, test a few causes, and finish with a fix and a metric to watch.
prereqs: [b6-metrics]
group: question-types
question_type: rca
related: [b6-metrics, b7-experimentation, r4-metrics-and-formulas, agoda-upi-wallet-failures, amazon-apparel-orders-down-25, paytm-active-merchants, pocket-fm-coin-spend-dip]
tags: [rca, metrics, funnel, hypotheses, five-whys, metric-tree]
---

# Root cause analysis

An interviewer says "PhonePe transactions are down 12 percent in two weeks" and waits for you to speak. It's tempting to start listing reasons, and then you have fifteen of them and no way to choose. This page shows you what to ask first, how to get from there to a cause you can defend, and how to finish with a fix and a number to watch. Allow about 20 minutes, and come back for the practice prompts during the week.

::: try
**Test yourself first.** Active drivers on Uber in Hyderabad have been sliding for two months. That is all you know. Take 60 seconds, write the first five questions you would ask, in order, and next to each write the answer that would make you change direction.

The worked answer below uses this same prompt.
:::

## What the interviewer is testing

Root cause analysis (RCA) means finding out why something happened. In an interview the prompt is one line, "metric X fell by Y%", and the interviewer plays the analyst with the dashboard open, who answers only what you ask. I'd work the way a doctor does: check the reading is real, ask when it started, find where it hurts, and test the cheap and common causes first. Then name a cause, say how sure you are, and suggest a treatment. One handbook calls these among the hardest prompts in a product interview, because your answer has to end somewhere.[^1]

What gets scored:[^1][^2]
- **Starting with the number.** You pin down the metric and check the drop is real before you offer a theory.
- **Where before why.** You find out where, when and for whom it dropped.
- **Useful questions.** Each one rules out part of the problem.
- **Staying calm.** A run of "no" answers doesn't throw you, and you go deep on the first "yes".
- **An ending.** You give a cause, how confident you are, a fix, a way to prevent it and a metric to monitor.

## The approach

```diagram
type: flow
title: RCA order of work
steps:
  - Clarify | Say the metric back, get a yes
  - Real data | Definition, logging, dashboard
  - Shape | Sudden or gradual
  - Cut | Platform, city, cohort, hour
  - Outside | Industry-wide or just us
  - Inside | Releases, business changes, funnel
  - Split | Break the metric into parts
  - Hypotheses | Two or three, each with a test
  - Close | Cause, fix, prevention, monitor
```

The order runs from the cheapest check to the most expensive. You'll go round steps 3 to 7 more than once, because each answer changes what's cheapest to ask next.

### 1. Clarify the metric

Say the metric back with its unit, time window and denominator (what it is divided by), get a yes, and ask how big the drop is in absolute terms. Everything you work out later depends on this. In a Flipkart case, "notification open" meant a tap that lands on the destination page, because other teams own what comes after. In a Facebook groups case, "usage" had to become posts per group per user before anything could be diagnosed.[^3][^4][^5]

Also ask whether it's a volume, a rate or a quality measure, and whether something could be faking it, such as an AI agent that creates carts by itself. If two numbers disagree, say what you make of it. When checkout starts rise 10% and completions fall 15%, for example, suspect weak traffic or new friction.[^6]

::: say
"Let me repeat the metric so we share a definition: open rate is opens per 100 delivered, and it's down. By how many points, and since when?"
:::

### 2. Check the data is real

Ask whether the definition, tracking code, data pipeline or dashboard changed, and whether a second source, such as finance or payment partner reports, shows the same drop. It's the cheapest test you have, and if the data is wrong, everything you do after it is wasted.[^5][^7][^8][^9] One ISB course on software product management gives the example of a renamed event that cut "homepage visitors" from 1 million to 200,000 on paper.[^10] Kohavi, who ran experiments at Microsoft, Amazon and Airbnb, likes Twyman's law: a figure that looks surprising is usually wrong.[^11]

Sometimes the change is real and it's good news. In a Flipkart case, engagement per question-and-answer fell because a new search box meant people stopped scrolling, and conversion went up. The fix was to change the metric.[^12]

::: say
"Before I theorise: has anything changed in how this is logged or reported, and does another source show the drop?"
:::

### 3. Read the shape

Ask if the drop was sudden or gradual, and whether it has happened before. Ask about the same week last year, and whether there's a festival, exam season, IPL (the Indian Premier League cricket season) or salary day in it. A sudden fall suggests a release, outage, partner failure or policy switch. A slow one suggests behaviour, a competitor or weaker new users. A regular wobble is seasonality.[^13] I'd treat the shape as a clue and nothing more, because a staged rollout also gives a slow decline, and a month-long problem can show up as a step on a dashboard.[^14][^15]

::: say
"Was it a cliff or a slope, and on what date did it start?"
:::

### 4. Cut the metric

Split it by platform, app version, city or pincode, new against returning users, paid against free, channel, device, language, time of day and product area. Say why you want each cut: "old app versions would point to a bug". A drop that's the same everywhere suggests something global, and a concentrated one tells you where to look. In a Duolingo case, three cuts turned "engagement is down" into "returning iOS users in the US", and after that the funnel step was obvious.[^16]

Propose the cuts yourself. A panel comment on a PhonePe answer warned that broad questions look like fishing.[^17] Watch for **mix shift** as well: a blended average can fall because the mix of users changed, even when every segment is flat.

::: say
"I'd like it split by app version and city. Flat on both, I suspect the measurement; concentrated in one, I have a place to dig."
:::

### 5. Check outside, quickly

Ask one question, "is this industry-wide or just us?", then run quickly through competitors, regulation, payment or telecom outages, app store policy, weather, events and bad press. Give it a minute.[^9][^7] One "yes" can explain the whole drop, as a free rival app did in a Prime Video case.[^14] Usually it won't, though. Of the two dozen or so solved transcripts behind this page, only two end on an outside cause. In a Zynga interview, a candidate who built a deep breakdown and raised outside causes late was told to stick to the metrics, because outside causes are usually not the answer.[^18]

::: say
"I'll run five quick outside checks, a minute at most, and then go inside."
:::

### 6. Go inside

Here's what I'd go through:

- **Releases and experiments** in the window: app versions, feature switches, server changes, A/B tests. In the Duolingo case the cause was a flagged change to the share of speaking exercises.[^16]
- **Deliberate business changes**: fees, prices, incentives, promotions, notification volume, policy. A lot of solved cases end here. The causes include a rain fee on quick delivery, wishlist items back in stock setting off a flood of notifications, and a sign-up credit whose users left when it ran out.[^19][^20][^21]
- **The funnel**, one metric per stage. If a feature "does not work", split it into input, process and output.[^22] Read the percentage drop next to the absolute loss, and keep first-time and repeat users apart.[^10]
- **Supply and demand**, if it's a marketplace.[^23]
- **Reviews and tickets** whose timing matches the drop.[^5]

If the question is vague, list the parts first. For "customers are not getting all their items", one candidate named dark stores (delivery-only warehouses), pickers and packers, riders, the app and the backend, and let the interviewer pick.[^24]

::: say
"Nothing outside stands out, so first: anything we shipped, then anything the business changed on purpose, then the funnel."
:::

### 7. Split the metric into parts

Write the metric as arithmetic and find the term that moved. Revenue is users times conversion times order value. ARPDAU (average revenue per daily active user) is daily revenue divided by daily active users. A Swiggy candidate split ARPDAU this way and found the leak in conversion. An Amazon candidate split smartphone sales into monthly users, the share buying a phone and order value, and found a broken exchange step on the product page.[^25][^26] Try to choose terms that belong to different teams, so that once you find the leak you know who owns it.

```diagram
type: tree
title: Orders on a quick commerce app fell. Where is the leak?
tree: |
  Orders per day in one city
    Active buyers
      New buyers
        Installs by channel
        First-order conversion
      Returning buyers
        Kept from last month
        Won back
    Orders per active buyer
      Sessions per buyer
      Session-to-order conversion
        Can I order? (store open, stock, slot, pincode)
        Browse to cart
        Cart to checkout (fees, minimum cart, coupons)
        Checkout to paid (payment success)
```

For each branch ask "up, flat or down?" and follow only what's down. In the rain fee case, the leak was between cart and checkout.[^19]

If the metric has parts, as revenue and orders do, split it right after the one-minute outside sweep. If it's a single rate, such as login success, cut it and follow the funnel first.

::: say
"Orders are active buyers times orders per buyer. Which of the two moved?"
:::

### 8. Rank two or three hypotheses

A hypothesis is a cause you can test. For each one, say what would confirm it and what would rule it out, and start with the one that's both likely and cheap to check. I'd also ask who the worst-hit small group is and offer to talk to them, because the numbers tell you what happened and people tell you why.[^10]

::: say
"My two leading ideas are a fee change and a payment failure. The first shows in cart-to-checkout rate by basket size, the second in success rate by bank. I'll check the cheaper one first."
:::

### 9. Close

Say what caused it, how confident you are and what you haven't proven. Then give the immediate fix, the lasting fix, how you'd prevent it, and one metric to monitor with a guardrail (a number that must not get worse). Offer the fix whether or not you're asked.[^27] An inside cause often calls for a rollback, while an outside one needs escalation and a longer plan.[^13] I like Julie Zhuo's rule here: "diagnose with data and treat with design". Data shows you where the problem is, so offer the fix as product options with trade-offs.[^28] You can also conclude that no action is needed. If it was a logging error you fix the metric, and if it's known seasonality you note it.[^6]

::: say
"X caused the drop, because A and B point to it and C rules out the other idea. I'm fairly sure. Here's the fix, and I'd watch M with G as the guardrail."
:::

### When every answer is no, or one is yes

A BrowserStack candidate opened with four groups of causes, heard "no" each time, and still got through, because the structure was what was being judged.[^29] Keep a list the interviewer can see: "ruled out: release, outage, competitor; still open: pricing, user mix". Then come at it another way, with cuts or the metric tree, because nobody can answer those with a plain "no". If you run out, name your top two remaining ideas and the data you would pull. Don't invent a cause.

When you get a "yes" somewhere you didn't expect, stop widening. Restate the new problem, predict a second thing that must be true if this is the cause, and ask for it. Then ask how much of the drop it explains. Take the hints you're given, too. In a Zepto case the interviewer asked the candidate to picture a delivery address on a campus, which led to gate delays of about five minutes.[^30]

### When there is no metric

"Feature Z is not working" often arrives with angry reviews and no dashboard. Ask what it means, because users may not find it, it may fail, nobody may use it, or it may not deliver the result.[^1] In an Instagram case about shopping from Reels, every earlier step was healthy and only the last click was weak, so the diagnosis came down to that one step.[^31] Then turn it into something you can count: reproduce the failure, count tickets by version and device, and define stages (aware, tried, completed, repeated). Nicole Forsgren's advice when you have nothing to measure is to "talk to people, obviously. After that, I would do surveys".[^32]

**Five Whys** means asking why until you reach a cause you can act on.[^33][^34] Say reminders in a clinic app are not arriving. Why? The SMS provider rejects them. Why? The template text changed. Why? A copy edit shipped. Why? Copy edits skip the compliance check. Why? Nobody owns message templates. The fix is an owner and a check before release. Keep going until you reach a process, and don't stop at a person.

### When not to use this

A strategy prompt such as "people are moving away from Word, what do you do?" has no metric to locate.[^35] "How would you measure success?" is a [metrics](#b6-metrics) question.

## Worked answer

The prompt is the one you tried: active drivers on a ride app have been falling for two months. The facts follow a casebook case. The wording and commentary are mine, and so is the added data check.[^36]

::: example title="Worked answer: Uber drivers in Hyderabad"
**You:** By active driver, do you mean registered, or online and taking rides?
**Interviewer:** Online and available for at least two hours a day.
**You:** How big is the fall, and was it sudden or gradual?
**Interviewer:** I won't give a figure. Treat it as large enough to act on. It's gradual.
**You:** Is it only Hyderabad, and the same on every phone and operating system?
**Interviewer:** Hyderabad only, on all of them.
**You:** Has the way we count active drivers, or the dashboard, changed?
**Interviewer:** No.
**You:** Has anything outside changed, such as a competitor paying drivers more, a new regulation or a local event?
**Interviewer:** Nothing you need to chase. Stay inside the company.

::: why
A few questions got you a definition, a shape and two cuts, showed the drop is real and set outside causes aside.
:::

**You:** It's gradual and one city, and we don't ship city-specific apps, so I'll park release bugs unless you say otherwise.
**Interviewer:** Correct.
**You:** Are ride requests in Hyderabad flat, or falling too?
**Interviewer:** Flat. Only drivers fell.

::: why
Riders are fine and drivers are leaving, so you can drop every rider-side cause.
:::

**You:** Then I'll walk the driver's journey up to getting paid. How do login, acceptance rate, idle time, pick-up distance and trip time look?
**Interviewer:** All fine. What else could it be?
**You:** Nothing in the driving got worse, so perhaps the reward did. Is average monthly income per driver down?
**Interviewer:** Yes.
**You:** Are trips per driver stable?
**Interviewer:** Yes.
**You:** Then each trip pays less. Tips or fare?
**Interviewer:** Tips are the same. The fare paid to drivers fell.
**You:** Did a pay rule change in Hyderabad?
**Interviewer:** Yes. A safety bonus for driving from 10 pm to 6 am was removed when the city was reclassified as safe.

::: why
Candidates often freeze here, because every stage they checked came back clean. The driver's journey ends in payment, so following the money led to the cause.
:::

**You:** If that's the cause, the loss should be sharp at night and mild in the day. Is it?
**Interviewer:** Yes. It's severe late at night, and other hours are unchanged.
**You:** Then my fix is to restore the night bonus across Hyderabad.
**Interviewer:** You're reading the night pattern as pay. Drivers could be avoiding nights because they feel unsafe.

**You:** You're right that the night pattern fits both. I'd ask drivers who left, in a short exit survey, which it was, and check whether the fall began after the bonus ended. I'd also change the fix: rather than restore it everywhere at once, I'd restore the full bonus in some zones and compare active drivers with the rest. If those zones recover, it was pay. If not, I'd look at night safety: how drivers report trouble and where.

::: why
The pushback showed that the evidence couldn't tell two causes apart, so the fix became a test.
:::

**You:** My current view: removing the night bonus cut night earnings and drivers drifted away over weeks. I'm moderately sure until the zone test reads. If it holds, I'd tie the bonus to a graded city risk score instead of a safe or unsafe switch, pay it after a set number of night trips, and test passing part of the cost to riders through night pricing. To prevent a repeat, model any incentive change by driver group and roll it out zone by zone. I'd monitor active drivers per night hour, with pick-up time and rider cancellations as guardrails.
:::

Now compare these with the five questions you wrote down at the start.

## Weak vs strong

| Weak | Strong |
|---|---|
| "I'll use the external and internal framework" | Restates the metric and asks a question that rules out half the causes |
| Lists fifteen reasons | Names two or three, each with a test |
| Hears "no" and guesses | Lists what is ruled out and tries another way in |
| Stops at the first "yes" | Predicts a second effect and checks it |
| Ends on "improve the user experience" | Ends on cause, confidence, fix and a metric |

## Mistakes to avoid

::: trap
**Reciting the framework.** You read out a list and don't react to the answers. **Fix:** say "first I'd clarify the metric" and let each answer change your next question.[^2]
:::

::: trap
**Skipping the data check.** You can build a whole theory on a logging fault. **Fix:** ask about it in the first minute.[^5]
:::

::: trap
**Asking the interviewer to do the cutting.** "Which segment is affected?" sounds like fishing. **Fix:** say which cut you want and why, then ask for the number.[^17]
:::

::: trap
**Taking the first "yes" as proof.** A cause can be believable without being confirmed. **Fix:** predict a pattern it must produce and ask for it.[^37]
:::

::: trap
**Reading a rate without its count.** Archie Abrams of Shopify points out that making sign-up harder makes the next rate look better. **Fix:** ask for the count entering each stage as well as the rate.[^38]
:::

::: trap
**Five minutes on outside causes, or none.** Both lose marks. **Fix:** ask the one question, do a quick sweep and move on.[^18]
:::

## When the question changes

The product type changes what you ask first and how you split.

| Product | Ask first | Split as | Suspects |
|---|---|---|---|
| Marketplace | Did demand, supply or matching move? | Demand × fulfilment rate | Incentive or fee change, suppliers leaving, matching change[^36] |
| Subscription | New paid users, active ones or cancellations? | Trials × share who pay, minus churn (cancellations) | Price change, billing failure, free rival[^39][^40] |
| Ad-supported | Views, watch time or ad money? | Sessions × ad slots × share filled × price | Ranking change, creator supply, ad load, season[^41] |
| Fintech | Attempted or successful payments? By which bank? | Attempts × success rate | Bank downtime, one channel bug, rules, a rival's cashback[^17] |
| B2B (business to business) | Accounts, seats or usage? | Accounts × seats × price | A breaking change, one large account leaving |
| Game | Players, retention or revenue? | Players × share who pay × spend per payer | Store payment failures, event calendar, balance change[^42][^43] |

- **Hardware.** Cut by firmware version, manufacturing batch and telecom carrier. A staged firmware rollout looks like a slow decline.
- **AI features.** A model or prompt update, slower responses or a cost cap can each look like "users like it less". Ask for a quality measure beside usage. See the [evals lab](#t3-lab-evals).
- **Health and Tier 2 and 3 India.** Ask about patchy networks, cheap Android phones (one Spotify case ended on app size crashing them), payment downtime and local languages.[^44] In a pharmacy or telehealth app, fewer bookings can mean a shortage of slots as often as a fall in demand.

## Practise

**Time box.** Give yourself three minutes aloud to show your plan. In a live round, expect 15 to 25 minutes with the interviewer answering.

**Score yourself.** Score each row from 1 to 5. If a row is below 3, practise that next.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Definition and data | Starts guessing causes. | Unit, window, denominator, then "is it real?". |
| Cuts | "Maybe users are leaving." | Names each cut and why, and goes where the drop concentrates. |
| Split and hypotheses | A list of ideas. | An arithmetic split, the leaking term, two causes with tests. |
| Close | "It could be many things." | Cause, confidence, fix, prevention and a metric. |

**Prompts, easy to hard.**
1. **PhonePe transactions are down 12 percent in two weeks. Why?** Trains a single clean cause. (IIMC PM Casebook 2023-24, p.47)
2. **BookMyShow bookings fell 70 percent over a weekend. Why?** Trains shape and a timeline of events. (IIMC PM Casebook 2023-24, p.42)
3. **Zomato's daily transacting users are down 10 percent. Find the cause.** Trains cutting by city and user group. (FMS ProdSoc Product Casebook 2025-26, p.119-120)
4. **Instagram photo uploads are down on mobile only. Why?** Trains platform and version cuts. (XLRI Prometheus PM Casebook 2025, p.150)
5. **Swiggy revenue is down 10 percent. Why?** Trains choosing between orders and order value early. (IIMB Sigma PM Casebook 2025-26, p.43)
6. **Login is failing on the Airtel app. What happened?** Trains a technical funnel. (ISB BTC Handbook 2024, p.36)
7. **Duolingo engagement is down 15 percent. Diagnose it and test your fix.** Trains cuts, then an experiment. (IIMA ProdMan PrepBook 2025-26, p.287)
8. **Facebook Jobs listings are up 20% and employer response time to applicants is down 20%. What do you do?** Trains a two-sided funnel. ([Aced question](https://www.aced.io/questions/4367))
9. **Amazon smartphone sales are down 40 percent. Find out why.** Trains splitting sales into parts. (ISB BTC Handbook 2024, p.79)
10. **Revenue on a favourite Zynga game is down 20 percent in a week.** Trains going deep in the metrics before looking outside. (ISB BTC Handbook 2024, p.134)

## Check yourself

::: recall
Q: In what order do you start, and why?
A: Clarify, check the data, read the shape, cut, check outside, go inside, split, rank causes, close. Cheapest checks come first.
Q: A drop is flat across platform, city and user group. What does that suggest?
A: Something global, such as a definition change, a pipeline fault or a large outside event.
Q: Why is "sudden means a release bug" only a guess?
A: A staged rollout gives a slow decline, and a slow problem can show as a step on a dashboard.
Q: When do you split the metric first?
A: When it has arithmetic parts, such as revenue or orders. For a single rate, cut and follow the funnel.
Q: The interviewer says "no" to everything. What do you do?
A: Say what is ruled out, switch to cuts or the metric tree, and name your top two ideas with tests.
Q: A conversion rate changed. What else do you check?
A: The counts entering each stage and the mix of users.
Q: Reminders "are not working" and there is no dashboard. What do you do?
A: Define "not working", reproduce it, count tickets by version and device, build stages and run Five Whys.
:::

## Go deeper

- ISB BTC Handbook 2024, p.23-24: the four steps as ISB recruiters teach them, to compare with the nine here.
- IIMA ProdMan PrepBook 2025-26, p.215: framing the problem and validating data, including how far the damage spreads.
- XLRI Prometheus PM Casebook 2025, p.216: a one-page sheet to read the night before.
- Decode and Conquer, Lewis C. Lin, ch.7: a slow server answered by ruling out one layer at a time.
- [Lenny's Podcast, Ronny Kohavi](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3651s), from 01:00:51: why an extreme number is more likely a bug than a miracle.
- [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca) and [RCA scoping checklist](#r4-metrics-and-formulas~rca-scoping-checklist): the split and the opening questions on one card each.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMB One Stop ConceptBook
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- FMS ProdSoc Product Casebook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 0 web sources, 4 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMB One Stop ConceptBook, p.51
[^2]: IIMA ProdMan PrepBook 2025-26, p.216
[^3]: IIMB Sigma PM Casebook 2025-26, p.51
[^4]: IIMB One Stop ConceptBook, p.55
[^5]: IIMA ProdMan PrepBook 2025-26, p.215
[^6]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^7]: XLRI Prometheus PM Casebook 2025, p.217
[^8]: FMS ProdSoc Product Casebook 2025-26, p.120
[^9]: ISB BTC Handbook 2024, p.23
[^10]: ISB Software Product Management course, session 7
[^11]: [Lenny's Podcast, Ronny Kohavi, 01:00:51](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3651s)
[^12]: IIMB Sigma PM Casebook 2025-26, p.50
[^13]: IIMB Sigma PM Casebook 2025-26, p.41
[^14]: IIMB Sigma PM Casebook 2025-26, p.47
[^15]: IIMB Sigma PM Casebook 2025-26, p.56
[^16]: IIMA ProdMan PrepBook 2025-26, p.288
[^17]: IIMC PM Casebook 2023-24, p.47
[^18]: ISB BTC Handbook 2024, p.134
[^19]: IIMB Sigma PM Casebook 2025-26, p.42
[^20]: IIMB Sigma PM Casebook 2025-26, p.52
[^21]: XLRI Prometheus PM Casebook 2025, p.53
[^22]: IIMB One Stop ConceptBook, p.52
[^23]: ISB BTC Handbook 2024, p.96
[^24]: ISB BTC Handbook 2024, p.123
[^25]: ISB BTC Handbook 2024, p.81
[^26]: ISB BTC Handbook 2024, p.79
[^27]: ISB BTC Handbook 2024, p.24
[^28]: [Lenny's Podcast, Julie Zhuo, 00:32:46](https://www.youtube.com/watch?v=c_w0LaFahxk&t=1966s)
[^29]: ISB BTC Handbook 2024, p.52
[^30]: IIMB Sigma PM Casebook 2025-26, p.57
[^31]: IIMA ProdMan PrepBook 2025-26, p.290
[^32]: [Lenny's Podcast, Nicole Forsgren, 00:53:10](https://www.youtube.com/watch?v=SWcDfPVTizQ&t=3190s)
[^33]: Decode and Conquer, Lewis C. Lin, ch.6
[^34]: IIMC PM Casebook 2023-24, p.18
[^35]: IIMB Sigma PM Casebook 2025-26, p.53
[^36]: IIMB Sigma PM Casebook 2025-26, p.54
[^37]: IIMB Sigma PM Casebook 2025-26, p.55
[^38]: [Lenny's Podcast, Archie Abrams, 00:28:04](https://www.youtube.com/watch?v=Vlph3dn4jnU&t=1684s)
[^39]: IIMB One Stop ConceptBook, p.53
[^40]: IIMC PM Casebook 2023-24, p.44
[^41]: IIMA ProdMan PrepBook 2025-26, p.291
[^42]: ISB BTC Handbook 2024, p.137
[^43]: ISB BTC Handbook 2024, p.138
[^44]: IIMC PM Casebook 2023-24, p.52
