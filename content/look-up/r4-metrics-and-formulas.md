---
id: r4-metrics-and-formulas
title: Metrics and formulas
section: look-up
order: 5
minutes: 150
level: reference
status: researched-unchecked
as_of: 2026-10-11
summary: One shelf of 44 cards covering every metric framework, core formula, sector metric set, experiment and diagnosis method, with how to read each one, how it lies, and where to open the source.
prereqs: []
group: shelf
tags: [metrics, formulas, experimentation, unit-economics, reference]
---

# Metrics and formulas

This shelf holds 44 cards in two groups: metric frameworks with the core formulas, and sector metrics with experiments, diagnosis and estimation. Each card says how to compute the metric, how to read it, how it can mislead, and what an interviewer expects you to say. Definitions differ across books and tools; where they do, the card shows the difference. Benchmarks are the source's claim, with the date where known.

| Group | Cards |
|---|---|
| Metric frameworks and core formulas | [AARRR](#r4-metrics-and-formulas~aarrr), [HEART](#r4-metrics-and-formulas~heart), [GAME](#r4-metrics-and-formulas~game), [North Star](#r4-metrics-and-formulas~north-star), [Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics), [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics), [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics), [Activation](#r4-metrics-and-formulas~activation), [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts), [Engagement metrics](#r4-metrics-and-formulas~engagement-metrics), [Revenue metrics](#r4-metrics-and-formulas~revenue-metrics), [Unit economics](#r4-metrics-and-formulas~unit-economics), [Metric tiers](#r4-metrics-and-formulas~metric-tiers), [Metric menu by journey stage](#r4-metrics-and-formulas~metric-menu-by-journey-stage), [REAN](#r4-metrics-and-formulas~rean), [Measurement vocabulary ladder](#r4-metrics-and-formulas~measurement-vocabulary-ladder), [Vanity metric test](#r4-metrics-and-formulas~vanity-metric-test), [Controllable input metrics](#r4-metrics-and-formulas~controllable-input-metrics), [Proxy metrics](#r4-metrics-and-formulas~proxy-metrics), [Retention hierarchy of needs](#r4-metrics-and-formulas~retention-hierarchy-of-needs), [Brand lift study](#r4-metrics-and-formulas~brand-lift-study), [PMF survey score](#r4-metrics-and-formulas~pmf-survey-score) |
| Sector metrics, experiments, diagnosis and estimation | [Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics), [SaaS metrics](#r4-metrics-and-formulas~saas-metrics), [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics), [Sector metric sheets](#r4-metrics-and-formulas~sector-metric-sheets), [UPI decline types](#r4-metrics-and-formulas~upi-decline-types), [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics), [Healthcare metrics](#r4-metrics-and-formulas~healthcare-metrics), [Hospital KPIs](#r4-metrics-and-formulas~hospital-kpis), [AI product metrics](#r4-metrics-and-formulas~ai-product-metrics), [SLI SLO and error budget](#r4-metrics-and-formulas~sli-slo-and-error-budget), [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics), [CUPED](#r4-metrics-and-formulas~cuped), [OEC and Twyman's law](#r4-metrics-and-formulas~oec-and-twyman-s-law), [A/B result readout](#r4-metrics-and-formulas~a-b-result-readout), [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca), [Five Whys](#r4-metrics-and-formulas~five-whys), [RCA scoping checklist](#r4-metrics-and-formulas~rca-scoping-checklist), [Problem analysis variables](#r4-metrics-and-formulas~problem-analysis-variables), [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit), [Estimation patterns](#r4-metrics-and-formulas~estimation-patterns), [Metric picks by product](#r4-metrics-and-formulas~metric-picks-by-product), [CXO dashboard](#r4-metrics-and-formulas~cxo-dashboard) |

## AARRR

**What it is.** A growth funnel with five stages: Acquisition, Activation, Retention, Referral, Revenue. Dave McClure, a venture investor, coined "pirate metrics" because the letters sound like a pirate's "arrr". Lean Analytics credits him and reads the stages as steps a user must pass for the company to get full value, which includes referrals and user-made content.[^1][^2] The rule behind it: one metric per stage, no vanity numbers.

**Use it when** you map the journey of a new product or find where a funnel leaks. **Skip it when** the question is about experience quality (use [HEART](#r4-metrics-and-formulas~heart)) or why a number fell (use [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca)).[^3][^4]

**How, step by step.**
1. Agree the goal first: adoption, engagement, retention or monetisation, as the handbook lists them.[^5]
2. Scope the funnel to the thing asked about. One sample answer runs all five stages on the advice section of a dating app, not the whole app.[^6]
3. Write one line per stage: the user action, then the metric, quantified with a period. Two or three metrics a stage at most.[^7][^8]
4. Find the weak stage by shape. High acquisition with low activation points at onboarding. High activation with low retention points at missing long-term value. Name one lever.[^9][^10]
5. Cross out the stages the feature cannot move and say why for each cut. A Gmail answer drops acquisition (penetration is already high) and revenue (the product is free).[^11][^12]
6. Close with a counter metric. IIMA treats AARRR as step three of five in a metrics answer.[^13]

**Formula or scale.** Sources disagree on the number of stages and their order.

| Source | Stages | Note |
|---|---|---|
| IIMB-CB, FMS, IIMA | Acquisition, Activation, Retention, Referral, Revenue | Referral before Revenue.[^14][^15] |
| D&C | Acquisition, Activation, Retention, Monetization (AARM) | No Referral stage; invites count as retention.[^16] |
| XLRI | Awareness, Acquisition, Activation, Engagement, Retention, Monetisation, Referral | A metric list under each.[^17] |
| Lean Analytics, Product Compass | Acquisition, Activation, Retention, Revenue, Referral | Revenue before Referral.[^8] |

**Mini example (illustrative, invented numbers).** A medicine-delivery app in a Tier 2 city, last month.

| Stage | Action | Number |
|---|---|---|
| Acquisition | Install | 40,000 installs at Rs 60 each |
| Activation | First order within 7 days | 14,000 (35%) |
| Retention | Second order within 30 days | 5,600 (40% of activated) |
| Referral | Sends an invite | 4% of activated |
| Revenue | Order value | Rs 420 average |

Activation looks healthy. Chronic-care users should refill monthly, so dig into retention first; refill reminders are the lever.

**What each source adds.**
- **D&C** defines acquisition as a lazy registration and activation as turning it into a full one. Retention is any repeat behaviour that helps the user or the business, picked from three loops (data, compulsion, viral). Lin calls a framework a mental checklist, not a script.[^18][^12]
- **IIMA** renames stages to fit the feature (awareness, engagement, conversion for a creator tool) and ties emphasis to the life cycle.[^19][^20]
- **IIMB-CB and FMS** give a metric menu per stage, such as the share of new users doing the key action in day one or week one for activation.[^14][^15]
- **Naomi Gleit** frames growth accounting: actives equal last period's actives plus new plus resurrected minus stale (churned) users.[^21]

**Where sources disagree.** Stage count, order, and where a metric sits: IIMB-CB files new users under retention, FMS files sign-ups under acquisition and DAU under retention. Say which stage you assign and why.[^22][^23]

**In the interview.** The interviewer checks that you choose stages instead of reciting them. It sits in the middle of a metrics answer for two to three minutes. Expect "which stage matters most". Answer by product stage: a new product lives in the first three letters, a mature one in retention and revenue.[^20]

**Traps.**
- Reciting all five letters. **Fix:** cross out two and say why.
- Counting installs as acquisition quality. **Fix:** audience quality beats volume, so pair cost per install with the activation rate.

::: say
"This is a new feature, so I will stay on activation and retention. Acquisition and monetisation are not touched, and I am leaving them out on purpose."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.43-44: one-page definition with a worked music-app set, book page
- Decode and Conquer, Lewis C. Lin, p.129-132: AARM definitions and the three loops, book pages
- IIMB Sigma PM Casebook 2025-26, p.114: a sample answer that justifies every stage it drops, casebook page
- XLRI Prometheus PM Casebook 2025, p.78-81: the seven-stage metric lists, casebook pages
- [productcompass.pm](https://productcompass.pm/p/aarrr-pirate-metrics): the cleanest stage-by-stage metric list with cautions (Pawel Huryn, 14 Feb 2025), article
- [Lenny's Podcast, Naomi Gleit, 00:28:48](https://www.youtube.com/watch?v=sTYuKgzZoL8&t=1728s): growth accounting at Facebook, podcast

## HEART

**What it is.** Google's frame for judging the quality of a user experience: Happiness, Engagement, Adoption, Retention, Task success. It comes from Kerry Rodden, Hilary Hutchinson and Xin Fu at Google (CHI 2010), who pair the five letters with a Goals, Signals, Metrics process.[^24][^25]

**Use it when** the question is whether an experience is good, or what to track after a launch. **Skip it when** the question is a growth funnel (use [AARRR](#r4-metrics-and-formulas~aarrr)) or a drop to explain.

**How, step by step.**
1. Goals. Use the five letters as prompts, keep to three goals, and test one with "what do we want a customer to tweet after using this". A feature goal can differ from the product goal.[^26][^25]
2. Signals. The behaviour or attitude that shows success or failure, plus its data source (logs, survey, expert rating). Failure signals such as abandoned tasks or undo are often easier to catch.[^25]
3. Metrics. Numerator, denominator, window. Use ratios or per-user averages because raw counts grow with the user base.[^27][^26]
4. Drop letters that do not fit. Three or four can be enough; the paper notes engagement may not suit an enterprise tool with mandatory use.[^27][^25]

**Formula or scale.** The paper's meaning of each letter, then a worked row (teleconsult booking flow, my example).

| Letter | Paper's meaning | Goal, signal, metric |
|---|---|---|
| Happiness | Attitude: satisfaction, ease, likelihood to recommend, by survey | Worth it; high rating after the call; share of ratings at 4 or 5 |
| Engagement | Depth of involvement, as frequency or intensity per period | Families come back; second consult; consults per active patient per quarter |
| Adoption | New users starting in a period | Try video; video consult in first 14 days; share of new patients completing one |
| Retention | Users from one period still active later | They stay; booking again within 90 days; 90-day rebooking rate |
| Task success | Efficiency, effectiveness, error rate | Booking works unaided; confirmation reached; completion rate, median time, errors |

**What each source adds.**
- **IIMA** reads it as a diagnosis: retention falling while happiness stays high means people like the app but do not need it often. Its B2B example counts retention in teams, so name your unit.[^28]
- **IIMB-S** shows task success overruling engagement: after a search box went into a Q&A section, engagement per Q&A fell while conversion rose, so the fix was engagement per Q&A viewed.[^29]
- **IIMB-CB** pairs HEART (consumer) with Google's SUPER for business products: serviceability and system health, user sentiment, productivity, engagement, revenue.[^30]
- **The paper** contrasts HEART with older PULSE metrics (page views, uptime, seven-day actives): rising page views can mean confusion. Filter bots from log metrics.[^25]
- **Aakash Gupta** prefers HEART for mature products and AARRR for new ones.[^4]

**Where sources disagree.** Which letter a metric belongs to. IIMB-S files customer lifetime value under Retention, D&C under monetisation; IIMA files DAU/MAU under Retention on p.41 and Engagement on p.178; XLRI fills Adoption and Retention with app-level counts for a feature. Fix one home per metric.[^31][^32][^33][^34][^35]

**In the interview.** Use it for "how would you know the redesign worked", two to three minutes. The IIMB-S answers list flat metrics under adoption, engagement, retention and satisfaction; the goal-signal-metric chain goes a step beyond. Expect "what does HEART miss". Answer: system health, so add one technical line such as latency or delivery failures.[^36][^37]

**Traps.**
- Happiness measured only by NPS. **Fix:** add a rating and a repeat behaviour.
- Engagement and Retention given the same metric. **Fix:** engagement is intensity within a period, retention is return across periods.
- Task success with no error or time measure. **Fix:** completion rate, time and errors together.

::: say
"I will use HEART on the booking flow. Task success is my primary, happiness my check, and I am skipping adoption because this is not a new feature."
:::

**Go deeper.**
- [static.googleusercontent.com](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36299.pdf): the CHI 2010 paper; read the HEART and Goals-Signals-Metrics sections, paper
- IIMB One Stop ConceptBook, p.35: goal, signal, metric template, casebook page
- IIMA ProdMan PrepBook 2025-26, p.41-42: two pages short enough to reread before an interview, book pages
- IIMB Sigma PM Casebook 2025-26, p.50: when a lower engagement number is a good sign, casebook page
- ISB BTC Handbook 2024, p.141: launch-metric prompts to practise (YouTube Shorts, Ola two-wheeler rides, Google Photos Memories), handbook page
- [Lenny's Podcast, Sarah Tavel, 00:04:48](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=288s): why headline DAU hides engagement quality, podcast

## GAME

**What it is.** BTC's spine for any "define metrics for X" question: Goals, Actions, Metrics, Evaluate. It starts from actions because only an action can be tracked.[^38] Aced adds a first step, Clarify.[^39]

**Use it when** you are asked to define or choose success metrics. **Skip it when** a metric already moved and you must find out why. GAME defines; it does not diagnose, so use the RCA tree.[^40]

**How, step by step.**
1. **Goal.** State your understanding of the product, the goal you infer and your assumptions, then confirm. Put the goal in the user's words.[^5]
2. **Action.** List the relevant user actions from a journey for one use case, without excess detail. A stranger watching the screen should see each one happen.[^5][^39]
3. **Metric.** Brainstorm five to ten, cut to one to three, say what you dropped. Give each a numerator, denominator and window, and say whether it is direct or a proxy. Name the population; if the metric misses it, rewrite the metric.[^39][^41]
4. **Evaluate.** Name the limits of your metrics and the trade-offs. The SWPM course adds a rule fixed before you look: "If [metric] is below [x] by [date], we [action]", with an owner.[^42][^43]

| Step | Example: first booking by a Tier 3 patient (invented) |
|---|---|
| Goal | Book a consult in under three minutes |
| Action | Taps Book, reaches the confirmation screen |
| Metric | Confirmations within 10 minutes of opening the flow / flow starts |
| Evaluate | Below 70% by month end, we cut a step. Owner: design lead. Limit: ignores patients who book by phone |

**What each source adds.**
- **IIMA** teaches a sibling routine: clarify goal, map the journey, list metrics per stage, shortlist three to four KPIs with one or two north stars, close with counter-metrics. Its transcripts restate the product and ask the interviewer to correct them.[^13][^44]
- **IIMA** also treats instrumentation as part of the answer, and offers a relative metric: share of users who act with the feature minus share who do the equivalent without it.[^45][^46]
- **IIMB-S** ends a design answer with a KPI step that is GAME in miniature: one north star, a few metrics per feature, and the metrics that may fall.[^47]
- **D&C** gives a tie-break when two metrics disagree: ask for the current objective and follow it.[^48]
- **SWPM** adds a tracking spec: event, fires when, properties, which metric it feeds.[^43]

**Where sources disagree.** "Evaluate" means limits (BTC-HB), trade-offs and guardrails (IGotAnOffer, Aakash) or a decision rule (class). They fit together; say all three.

**In the interview.** The interviewer checks a clear goal, a trackable action, a precise metric and honest limits, in about five minutes of a 20 to 25 minute round. Expect "what else besides the north star" and "what is your blind spot". Answer with the counter metric and the segment your metric ignores. A monetisation answer may be followed by "guardrail and kill metrics"; the handbook leaves kill undefined, so read it as the threshold at which you stop the feature.[^49][^39]

**Traps.**
- Listing actions you cannot track. **Fix:** each action needs an event you could instrument.
- "Engagement" or "active" left undefined, or a metric with no denominator. **Fix:** write numerator, denominator, window.
- Three north stars when asked for one. **Fix:** commit to one and demote the rest.

::: say
"The action is a confirmed booking. The metric is confirmations over flow starts within ten minutes. If it is under 70% at month end we cut a step."
:::

**Go deeper.**
- ISB BTC Handbook 2024, p.22-23: the GAME text itself, handbook pages
- IIMA ProdMan PrepBook 2025-26, p.210: the five-step routine on one page, book page
- IIMA ProdMan PrepBook 2025-26, p.277: relative and leakage metrics for a feature, book page
- ISB BTC Handbook 2024, p.92: launch metrics for a reactions feature (pilot, A/B, DAU/MAU as the one overall metric), handbook page
- [next.igotanoffer.com](https://next.igotanoffer.com/blogs/product-manager/product-metric-interview-questions): GAME for define questions plus the change-question method (Max Serrano, 12 Nov 2019), article
- [news.aakashg.com](https://news.aakashg.com/p/product-metrics-interview): grading rubric and five question types (paywalled, preview only), article

## North Star

**What it is.** One metric that captures the value users get and leads revenue. IIMA's test: it expresses user value, shows strategy and leads revenue. Amplitude adds that it sits above operational KPIs and is fed by three to five input metrics.[^50][^51][^52]

**Use it when** the question asks for one number for a product or a team needs one aim. **Skip it when** you only need metrics for a small feature: give feature metrics under the product's north star ([Metric tiers](#r4-metrics-and-formulas~metric-tiers)).

**How, step by step.**
1. Start from the most important goal right now; the objective dictates the metric.[^53][^13]
2. Find the value moment, then count that action, not a visit. XLRI swaps "swipes right" for matches made.[^54]
3. Pick the game: attention (time), transaction (purchases per active user) or productivity (tasks done or time saved).[^54][^43]
4. Run the tests: customer value, strategy, measurable and clear, an outcome rather than a lever. If it rose for a year and the business did not improve, it was the wrong one.[^55][^43][^52]
5. Break it into breadth, depth, frequency and hang three to five inputs under it ([Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics)).[^43]
6. Justify it in one sentence tied to the goal, then add a counter metric.[^56][^57]

**Formula or scale.** Picks differ by book and none is the answer; defend your choice, not the list. The IIMB-S appendix itself says its list may differ from what companies use.[^58]

| Company | Picks in the books |
|---|---|
| Uber | Weekly active riders (IIMB Sigma casebook p.117[^58]); rides per week (XLRI casebook p.77[^54]); rides completed (IIMA PrepBook p.46[^59]); ride bookings or distance (IIMC casebook p.17[^55]) |
| Instagram | DAU (IIMB Sigma casebook p.117[^58]); total minutes per week (IIMC casebook p.17[^55]) |
| Netflix | New subscribers (IIMC casebook p.17[^55]); weekly viewing hours, with subscribers called a bad pick (XLRI casebook p.77[^54]) |
| Duolingo | DAU who finish at least one lesson (IIMA PrepBook p.46[^59]) |
| Swiggy | Number of orders completed (IIMB Sigma casebook p.117[^58]) |
| Facebook | Monthly active users (IIMB Sigma casebook p.117[^58]), which counts presence, not delivered value |

**Mini example (illustrative).** A teleconsult app weighs three picks. Registered patients counts presence. Bookings include cancelled ones. Consults completed per monthly active patient counts delivered value and has levers under it (new patients, repeat rate, booking success). Revenue sits on the board deck as the business metric.

**What each source adds.**
- **IIMC** says a product has one north star plus complementary metrics, and the pick changes as the product matures.[^55]
- **XLRI** gives reasons bad picks fail: DAU ignores depth, monthly revenue can be promotion-driven, installs ignore retention.[^51]
- **SWPM** gives a case where time is the wrong game: a ledger app that auto-reconciles UPI payments cuts session time and raises retention, so count tasks done.[^43]
- **Itamar Gilad** separates the north star (value delivered) from the top business metric (value captured).[^60]
- **Tim Holley** kept gross merchandise sales in front at Etsy; every project had to say how it drove sales.[^61]
- **Archie Abrams** warns that optimising conversion at one step is a local optimisation that can hurt the step before.[^62]

**Where sources disagree.** One or several: IIMB Sigma casebook p.9[^47] says one per product, p.70 names two (one per feature); call the second a feature north star. Revenue or flywheel: Aakash notes no consensus between revenue picks (Amplitude, Notion, Figma) and flywheel drivers (Airbnb nights, Lyft rides). Erez rejects averages and ratios, though many published picks are ratios. "Moves directly": class notes carry both "movable this month" and "nobody moves it directly"; use the second, which is also Cutler's rule.[^47][^63][^64][^65][^43]


**Traps.**
- DAU, installs, registered users or monthly revenue as the pick. **Fix:** count the value action.[^51]
- Time as the pick for a productivity product. **Fix:** count tasks done.
- A pick that rests on surveys, such as satisfaction (one IIMB-S answer measures it with surveys, feedback and repeat purchase). **Fix:** lead with the behavioural part.[^66]

::: say
"My north star is consults completed per monthly active patient. Opening the app is not value. Revenue sits on the board deck as the business metric."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.45-46: the book's definition and examples, book pages
- IIMC PM Casebook 2023-24, p.17: criteria and example table, casebook page
- XLRI Prometheus PM Casebook 2025, p.75-77: three tiers, why common metrics fail, bad versus actual table, casebook pages
- IIMB Sigma PM Casebook 2025-26, p.117: the IIMB-S north star list with its own caveat, casebook page
- [amplitude.com](https://amplitude.com/blog/good-bad-north-star-metric): criteria, bad and good lists, selection steps (Julia Sholtz, 15 Aug 2024), article
- [news.aakashg.com](https://news.aakashg.com/p/do-you-really-need-a-north-star-metric): the one-metric-that-matters pairing and the revenue versus flywheel debate, article
- [Lenny's Podcast, Tim Holley, 00:09:29](https://www.youtube.com/watch?v=n4hRs2FsRug&t=569s): living with one north star, podcast

## Input and output metrics

**What it is.** An **output** metric is the result you care about and cannot move directly: orders, revenue, retention. An **input** metric is a lever a team can move this quarter that mechanically feeds the output. Outputs are lagging (easy to measure, hard to move), inputs are leading (they predict and are more actionable).[^53] Amazon calls inputs "controllable input metrics" and Amplitude calls them input drivers; it is one idea with three names.[^67][^52] The SWPM course put it as: inputs go in the stand-up, outputs in the board deck.[^43]

**Use it when** you break down a goal, or the interviewer asks "what would you track beside the north star". **Skip it when** the numbers are already fixed and you only diagnose a drop ([Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca)).

**How, step by step.**
1. State the output in one line. Check how the money comes in first if it is revenue: ads, in-app purchases and subscriptions have different trees.[^49]
2. Split it by exact arithmetic until a node has one owner. ISB candidates describe the levels as L1 to L4; one RCA split revenue into ARPU times users, then users into new and old.[^68][^69]
3. Add a second source of inputs: the user journey. List the stages (login, browse, order, delivery, post-delivery) and attach two or three metrics to each. Supply sides have journeys too.[^70][^71]
4. Keep three to five inputs that are controllable, early and owned. Test: can one team change it within a quarter.[^55][^52]
5. Say how you would check the link. Use correlation to find candidates, then an experiment to test cause.[^72]

```
Output: orders delivered per week
  = weekly active users x orders per active user
  = (new + returning actives) x orders per active user
Inputs, owned by:
  new + returning actives     | growth team
  open-to-order conversion    | product team
  in-stock rate, ETA          | operations
```

**Mini example (illustrative).** A quick-commerce app has 2,00,000 weekly actives ordering 2.5 times a week: 5,00,000 orders. Raising in-stock rate from 88% to 92% cuts "item unavailable" exits, a lever operations owns, so open-to-order conversion should rise. Orders is the output; in-stock rate is an input because one team can move it this quarter.

**What each source adds.**
- **IIMA** says do not pick a single metric; build a tree so each team sees how daily work feeds the north star. It writes a ready identity: total value = orders x average value; orders = visitors x share viewing x share buying.[^53][^73]
- **Amazon's story** (Working Backwards, ch. 6, as retold by Holistics): the first input was new detail pages added, but sales did not rise because much of the catalogue had little demand. Weekly reviews rewrote it as the share of detail page views where the product was in stock and ready for two-day shipping. Expect to rewrite your input.[^67]
- **Naomi Gleit** and **Jackson Shuttleworth** show real chains: "7 friends in 10 days" is a point on a retention curve; at Duolingo current user retention is the best lever on daily users.[^74][^75]

**Where sources disagree.** IIMA lists DAU as a leading input on p.40 and calls bare DAU a vanity metric on p.46; say "DAU doing the core action". How strict an input should be: Lauryn Isford prefers a strict one that few users reach, Gleit says any point on the curve works if the team rallies around it.[^53][^59][^76][^77]

**In the interview.** The interviewer checks that your tree is exact (arithmetic, not a brainstorm) and that you can name an owner. Spend two minutes. Expect "how do you know this input moves the output". Answer: correlation first, then a holdout or experiment.

**Traps.**
- Choosing inputs because they are easy to measure. **Fix:** test against the output and rewrite, as Amazon did.
- Too many inputs, so nobody owns any. **Fix:** three to five.
- Inputs that move together. **Fix:** pick the one with its own owner and lever.
- Retention as an A/B goal. It is an output with many causes. **Fix:** test a [proxy metric](#r4-metrics-and-formulas~proxy-metrics).[^78][^43]

::: say
"Orders are the output. The input I own is open-to-order conversion; it multiplies straight into the output and one team can change it this quarter."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.40: the five habits page with lagging and leading definitions, book page
- ISB BTC Handbook 2024, p.137: L1 to L4 breakdown with reviewer feedback, handbook page
- IIMB Sigma PM Casebook 2025-26, p.43: journey-stage metric grid, casebook page
- [holistics.io](https://holistics.io/blog/how-amazon-uses-input-metrics): the Amazon input metric story (Huy Nguyen, 24 Feb 2021), article
- [Lenny's Podcast, Hila Qu, 00:41:47](https://www.youtube.com/watch?v=7l1fIxk7SnA&t=2507s): finding inputs with data, podcast

## Guardrail and counter metrics

**What it is.** A **guardrail** is a health metric with a floor or ceiling you will not cross whatever else improves. A **counter metric** is the one most likely to fall when you push the primary up. Books blur the two; state what each protects.[^79][^53]

**Use it when** you name any primary metric or design a test. **Skip it when** nothing could break by pushing the number, which is rare; say so out loud instead.

**How, step by step.**
1. Name the primary metric.
2. Ask what breaks if you win it the cheap way: quantity against quality, speed against safety, short term against long term, one marketplace side against the other.
3. Pick the counter metric for that failure, then one or two guardrails (trust, cost, system health).
4. Attach a threshold and an action: "if on-time delivery drops one point for two weeks, we pause". XLRI writes thresholds as numbers such as churn above 5% or uptime below 99.9%.[^80]
5. Write the metrics that may fall into the answer and say whether the feature is still worth it.[^47]

| Primary | Counter or guardrail |
|---|---|
| Ad clicks | Session time, complaints, block rate (IIMA PrepBook p.48[^81]) |
| DAU | Uninstalls per 1,000 users (SWPM S6) |
| Orders | Contribution margin per order (SWPM S6) |
| Time in app | Share of sessions ending in a completed task (SWPM S6) |
| Revenue per user | Cart abandonment (XLRI casebook p.83[^82]) |
| Notifications sent | Opt-out rate, delivery failures, queue backlog, latency (IIMB Sigma casebook p.73[^37]) |

**What each source adds.**
- **XLRI** gives three reasons (prevent trade-off pitfalls, sustain business health, keep the user central) and three traits: complementary, proactive, cross-functional. In a teardown it calls them "do not disturb" metrics.[^79][^83]
- **IIMA** lists trust guardrails by sector: complaint rate, fraud or promo abuse, cold-chain breaches (quick commerce), safety incidents per million rides (ride-hailing).[^84][^85]
- **BTC-HB** shows that interviewers ask: "why this feature, counter metrics" in a case defence and "success, guardrail and kill metrics" in a game round. If stuck, say so and name the failure mode; a candidate got credit for that.[^86][^49][^87]
- **Ronny Kohavi** describes the Bing ads trade-off: more ads make more money short term, so his team mapped how ad load raises churn and time to find a result and built one evaluation metric from it.[^88][^89]
- **Archie Abrams** warns about pull-forward: a short-term lift often adds no value a year later, so keep long-term holdouts.[^90]
- **Nick Turley** measures sycophancy in every release after a regression, a guardrail for model behaviour.[^91]
- **Aakash Gupta** suggests one primary, two or three secondary and five to ten guardrails with thresholds fixed in advance, for example stop if app abandonment rises more than 2%.[^92]
- **Lukas Vermeer and Google SRE** add trust and health checks. A sample ratio mismatch (the traffic split differs from the design) is a data-quality alarm, and Google SRE's golden signals (latency, traffic, errors, saturation) cover system health.[^93][^94]

**Where sources disagree.** Count. Aakash says five to ten guardrails for a real test; casebook answers carry one or two. In an interview name one counter metric and one or two guardrails; in a real plan carry the longer list. IIMA uses "counter-metric" for both ideas.[^53]

**In the interview.** Counter metrics come last in the metrics answer and take 30 seconds. Expect "what could go wrong". Answer with the counter metric and its threshold.

**Traps.**
- A counter metric with no threshold. **Fix:** number, window and action.
- A guardrail that cannot move in the test window. **Fix:** pick a faster proxy.
- Goodhart's law: once a metric is a target it stops being good. Tobi Lutke: "Any metric that becomes a goal ceases to be a good metric." **Fix:** rotate and pair it.[^95]

::: say
"The metric most likely to fall is basket size, so it is my counter. On-time delivery is my guardrail, and a one-point drop for two weeks pauses the rollout."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.40: the original rule, book page
- XLRI Prometheus PM Casebook 2025, p.81-83: reasons, traits, examples and balanced pairs by industry, casebook pages
- ISB BTC Handbook 2024, p.91: handling a missing counter metric, handbook page
- IIMB Sigma PM Casebook 2025-26, p.73: guardrails for a notification system, casebook page
- [aakashg.com](https://aakashg.com/a-b-testing-best-practices): guardrail counts and stop rules (Aakash Gupta, 20 Nov 2025), article
- [assets.cambridge.org](https://assets.cambridge.org/97811087/24265/excerpt/9781108724265_excerpt.pdf): Bing revenue versus experience, book excerpt
- [Lenny's Podcast, Ronny Kohavi, 00:28:14](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1694s): building an overall evaluation criterion, podcast

## Funnel metrics

**What it is.** The share of people who move from one step of a journey to the next. It shows where people leave, not why.[^96]

**Use it when** a flow loses people (sign-up, checkout, onboarding). **Skip it when** the question is about repeat use; that is a cohort question ([Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts)).

**How, step by step.**
1. Build the funnel from the user journey and ask conversion at each node; the handbook says this most often leads to the answer.[^97]
2. Fix the unit, the window and the order of steps. Mixpanel counts a conversion inside a window (its example is seven days). State yours.[^98]
3. Read percent drop, absolute loss and stage together.[^96]
4. Segment: new versus repeat users, platform, acquisition source.
5. Form a hypothesis for the worst leak, then check with data or user talks. A funnel shows where to dig.[^96]

**Formula or scale.**
```
Step conversion    | users at step n+1 / users at step n        | %     | up
Overall conversion | users at last step / users at first step   | %     | up
Drop-off           | users at step n minus users at step n+1    | users | down
Time to convert    | median time from first step to last step   | min   | down
Trial conversion   | paying customers / trial users             | %     | up
```
Trial conversion and bounce rate (visitors who see one page and leave) are printed in IIMB-CB.[^99]

**Mini example (illustrative).** A diagnostics app, one day.

| Step | Users | Step conversion |
|---|---|---|
| Opened app | 10,000 | |
| Searched a test | 6,000 | 60% |
| Viewed test | 3,600 | 60% |
| Added to cart | 1,080 | 30% |
| Chose address and slot | 540 | 50% |
| Paid | 410 | 76% |

Overall conversion is 410 / 10,000 = 4.1%. The top step loses the most people (4,000) but mostly browsers. View-to-cart has the worst rate (30%) and the second-largest loss (2,520). Price, GST and a missing pay-later option would show up there. Baymard's reasons for abandonment give hypotheses: surprise costs, slow delivery, distrust, forced sign-up.[^100]

**What each source adds.**
- **XLRI** gives a shopping-funnel checklist for finding drops: channel, search, listing, cart, address, offers, payment mode, confirmation, delivery by pin code.[^101]
- **IIMB-S** attaches metrics to five journey stages (sign-up, browse, order, delivery, post-delivery).[^70]
- **IIMA** shows a marketing funnel with a tactic per stage (awareness, interest, decision, adoption) and warns of the "leaky bucket": all effort at sign-ups with no plan to activate.[^102][^103]
- **Archie Abrams** says to think in absolute people: an easier sign-up lowers the rate while CAC usually falls by more. And making your step convert better can make the previous step worse.[^62][^104]
- **Hila Qu** says learn both funnels: in product-led growth product usage leads, in sales-led pipeline stages lead.[^105]
- **SWPM** tells the PM to own the tracking spec; dashboards disagree because of unowned definitions, bots and silently broken events.[^43]

**Where sources disagree.** Benchmarks. The IIMB-S datasheet shows e-commerce conversion 2.5% and cart abandonment 70% (undated, India); Baymard averages 70.22% across 50 studies but does not say how abandonment was counted. Treat both as sanity checks, not norms.[^106][^100] <span class="badge unconfirmed">Unconfirmed</span>

**In the interview.** Use the funnel in diagnosis and in feature metrics, in two minutes. Expect "conversion fell, what do you do". Answer: check measurement, then segment, then find the step ([Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca)). A fix at one step needs a [counter metric](#r4-metrics-and-formulas~guardrail-and-counter-metrics), and the first step after sign-up is [Activation](#r4-metrics-and-formulas~activation).

**Traps.**
- Mixing first-time and repeat users, or Android and iOS. **Fix:** segment before reading.
- A window that cuts people off (starts Friday, buys Wednesday). **Fix:** use a conversion window.
- Buying traffic for a leaking funnel. **Fix:** fix the leak first.

::: say
"The worst leak is view to cart: 30% conversion and 2,520 people lost. I would look at price, GST and payment options there."
:::

**Go deeper.**
- ISB BTC Handbook 2024, p.24: the funnel step in an RCA, handbook page
- XLRI Prometheus PM Casebook 2025, p.51: shopping funnel checklist, casebook page
- IIMA ProdMan PrepBook 2025-26, p.205: marketing funnel tactics, book page
- [baymard.com](https://baymard.com/lists/cart-abandonment-rate): abandonment statistics and reasons (updated 22 Sep 2025), article
- [docs.mixpanel.com](https://docs.mixpanel.com/docs/reports/funnels/funnels-overview.md): funnels and conversion windows, tool docs
- [Lenny's Podcast, Archie Abrams, 00:29:05](https://www.youtube.com/watch?v=Vlph3dn4jnU&t=1745s): why conversion rate misleads, podcast

## Activation

**What it is.** The first moment a new user gets real value. Onboarding is sign-up and KYC; activation is the "aha" (Uber's example: the first successful ride).[^96][^3] Sources define it differently (see the table below).

**Use it when** a product loses people after sign-up. **Skip it when** the question is about long-term use.

**How, step by step.**
1. List about ten candidate high-value actions.
2. Correlate each with 90-day retention or conversion and compare with the average.[^107]
3. Run an experiment to check the cause. A prominent prompt that raises the action but not retention means it was only correlation.[^72][^108]
4. Set the event with a window and a denominator. Users who hit it should retain at least twice as well as users who do not.[^109]
5. Reduce time to value and add mini aha moments on the way.[^110]

**Formula or scale.**
```
Activation rate        | users hitting the event within N days / signups   | %      | up
Time to value          | median time from signup to the event              | hours  | down
Predictiveness         | retention of activated / retention of not         | x      | at least 2
Cost per activated user| acquisition spend / activated users               | Rs     | down
Onboarding drop-off    | users who start KYC and do not finish / starters  | %      | down
```
[lennysnewsletter.com](https://lennysnewsletter.com/p/what-is-a-good-activation-rate); IIMA ProdMan PrepBook 2025-26, p.137

| Source | What counts as activation |
|---|---|
| D&C | Turning a lazy registration into a full one (photo, finished profile)[^16] |
| IIMC | Sign-up[^111] |
| IIMA | Onboarding completion or a key feature used in session one[^3] |
| FMS, XLRI | A key action or milestone in the first day or week[^23][^112] |
| IIMB-S | Key activities by onboarded users; on a feature, engagement with its content[^57][^6] |
| Lenny and Timen survey | Milestone reached, over users who finished sign-up[^109] |

Use the stronger rule: the event that predicts retention. Sign-up is onboarding.

**Mini example (illustrative, invented numbers).** An investing app signs up 10,000 users. 2,000 fund the account and place a first order within 7 days: activation 20%. Their D90 retention is 55% against 12% for the other 8,000, so predictiveness is 4.6x. Cost per activated user at Rs 5,00,000 spend is Rs 250. A cashback on the first order would buy activation without habit.

**What each source adds.**
- **Lauryn Isford**: Airtable chose a high bar (real work built and weekly collaboration) because it correlated with retention. A strict event reached by 5 to 15% can beat a loose one at 40%. Airtable's onboarding work lifted activation about 20% (her claim).[^113][^114][^115]
- **Lenny and Yuriy Timen** (25 Oct 2022, 500+ self-reported responses): average 34%, median 25%; SaaS average 36%. Marketplaces run lowest because the milestone is a first transaction. Pitfalls: too early, too late, not predictive, not actionable, too complicated.[^109]
- **D&C**: moving the photo request into sign-up raised profile completeness but sign-up completion fell 13.21 percent.[^116]
- **Aakash Gupta** splits onboarding into Setup, Aha and Habit; "X in Y days" rules fit complex B2B products poorly.[^117]
- **SWPM**: a P2P transfer above Rs 100 within 72 hours gave 42% retention in a wallet example from class, which put acquisition quality with marketing and retention after activation with product.[^96]

**Where sources disagree.** Definition (table above), plus the bar. Isford wants a strict event; Naomi Gleit says any point on the curve works if the team rallies on it. Lenny's denominator is users who finished sign-up, not sign-ups.[^77]

**In the interview.** Defining activation is half of a retention answer ([Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts)). The event also works as a [proxy metric](#r4-metrics-and-formulas~proxy-metrics) for long-term retention. Give the event, the window and the proof it predicts retention, in 45 seconds. Expect "how do you know it causes retention". Answer: experiment.

**Traps.**
- The definition drifts until the number looks good. **Fix:** freeze it before you look.
- Activated users would have stayed anyway. **Fix:** test causation, not only correlation.
- Incentive-acquired users leave when the incentive ends. **Fix:** segment by feature usage and add touchpoints at first open.[^118]

::: say
"Activation here is a funded account and a first order within seven days. Those users retain at 55% against 12%, so the event predicts retention. I would test it with a first-order prompt."
:::

**Go deeper.**
- Decode and Conquer, Lewis C. Lin, p.130: activation versus lazy registration, book page
- XLRI Prometheus PM Casebook 2025, p.79: activation metrics with examples, casebook page
- FMS ProdSoc Product Casebook 2025-26, p.60: aha moment and key action, casebook page
- [lennysnewsletter.com](https://lennysnewsletter.com/p/what-is-a-good-activation-rate): benchmarks and five pitfalls (25 Oct 2022), article
- [mode.com](https://mode.com/blog/facebook-aha-moment-simpler-than-you-think): finding the aha event (Benn Stancil, 30 Jan 2015), article
- [Lenny's Podcast, Lauryn Isford, 00:25:23](https://www.youtube.com/watch?v=dLku0AiGPVA&t=1523s): defining activation at Airtable, podcast
- [Lenny's Podcast, Hila Qu, 00:41:47](https://www.youtube.com/watch?v=7l1fIxk7SnA&t=2507s): finding the aha with data, podcast

## Retention and cohorts

**What it is.** Whether users keep coming back, shown by grouping users by the week or month they joined and following each group.[^23]

**Use it when** you judge whether a product is a habit, or check if a change helped. **Skip it when** the base is tiny: a 2 to 3% shift on 5,000 users is noise, while on 10 million it is 200,000 to 300,000 people.[^96]

**How, step by step.**
1. Fix the cohort (the date of the first action), the active event (the core value action, not an app open) and a window that matches the usage cycle: daily for social, weekly or monthly for B2B, longer for seasonal products.[^119]
2. Build the table: fix each user's first action, pull later activity, convert the gap into days or weeks, bucket it, and order rows by cohort start.[^78]
3. Read rows for decay and columns to compare cohorts. Look for the curve flattening. A flat tail is a habitual core; a slide to zero means acquisition spend is rented. Newer cohorts should beat older ones.[^120][^119]
4. Cut by acquisition source so mix shift cannot fake a trend.[^96]

**Formula or scale.**
```
N-day retention (classic) | users active on exactly day N / users in cohort            | % | up
Unbounded retention       | users active on day N or any later day / users in cohort   | % | up
Bracket retention         | users active within days a to b / users in cohort          | % | up
Churn                     | users lost in period / users at start of period            | % | down
Customer lifetime         | 1 / churn, in the same time unit                           | periods | up
```
Naming: Amplitude calls the first N-day and the second unbounded; Olga Berezovsky calls them bounded and unbounded. Some people call the unbounded version "rolling", but "rolling 28 days" properly means a trailing window, a different thing.[^121][^78] Use N-day for daily-use products and unbounded for infrequent ones. One example had a game at 43% classic day-1 retention and 59% unbounded.[^122]

| Benchmark | Numbers | Caveat |
|---|---|---|
| Andrew Chen, Android apps, 2015 | Average D1 29%, D7 17%, D30 9.5%; top 10 apps 75%, 67%, 60% | Old data, use for shape only[^123] |
| Chen, 8 Sep 2025 | D1 near 10% is a product problem; near 40% workable; D30 near 50% rare | Illustrative; travel and medical need other yardsticks[^124] |
| Rachitsky and Winters, 9 Jun 2020, six-month user retention (good/great) | Consumer social 25/45%, consumer transactional 30/50%, consumer SaaS 40/70%, SMB SaaS 60/80%, enterprise 70/90% | Expert estimates from 20 practitioners, not industry data[^125] |

**Mini example (illustrative).**

| Cohort | Users | D1 | D7 | D30 |
|---|---|---|---|---|
| Week 1, organic | 1,000 | 40% | 22% | 15% |
| Week 2, paid push | 3,000 | 30% | 12% | 6% |

Blended D30 is (150 + 180) / 4,000 = 8.25%. The product did not worsen. The mix did. Report cohorts by source.

**What each source adds.**
- **IIMA** says to pick a window the product can produce (a grocery app asks whether the user returns within two weeks) and to compare year on year before reading a drop as real: a 15% fall is set against a usual 3 to 5% seasonal swing.[^126][^127]
- **D&C** looks at returns within 1, 7 and 30 days.[^128]
- **Sarah Tavel**: read cohorts of weekly users completing the core action, and look inside each cohort at activity level. Good retention means the core action makes the product better over time.[^129][^130]
- **Jackson Shuttleworth**: Duolingo's most effective lever on daily users is current user retention, users who are neither new nor resurrected returning the next day. As a ratio: returning existing users over existing users at the start of the period.[^75] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Where sources disagree.** IIMB-CB prints retention as period-2 users over period-1 users, which new joiners inflate, and prints churn as the flipped fraction, which gives a number above 1. Do not copy it; use the same cohort and 1 minus retention. XLRI turns 20% churn into a 5 year lifetime, true only if churn is yearly.  Chen's older essay treats a plateau as the sign of love while his 2025 piece stresses half-life decay.[^99][^131][^132]

**In the interview.** Define churn first, because interviewers press on what leaving means. Give window, event and cohort in 30 seconds. Expect "retention is flat, what do you do". Answer with the [retention hierarchy of needs](#r4-metrics-and-formulas~retention-hierarchy-of-needs).[^133]

**Traps.**
- Mix shift: a paid push retains worse and drags the blend. **Fix:** cohorts by source.
- Counting visits or app opens as active. **Fix:** a core action.
- Using retention as an A/B goal. **Fix:** use a [proxy metric](#r4-metrics-and-formulas~proxy-metrics).[^78]

::: say
"I will look at D30 retention by weekly cohort and by source. The blended number fell because the paid cohort is larger, not because the product got worse."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.37: the common metrics table (read it with the corrections above), casebook page
- XLRI Prometheus PM Casebook 2025, p.80: retention metrics and the lifetime formula, casebook page
- [amplitude.com](https://amplitude.com/guides/retention-analytics): N-day, unbounded and bracket retention, article
- [lennysnewsletter.com](https://lennysnewsletter.com/p/what-is-good-retention-issue-29): retention benchmarks by business type (9 Jun 2020), article
- [andrewchen.com](https://andrewchen.com/how-to-measure-if-users-love-your-product-using-cohorts-and-revisit-rates): reading cohorts and plateaus, article
- [Lenny's Podcast, Sarah Tavel, 00:28:00](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=1680s): reading a retention view, podcast

## Engagement metrics

**What it is.** How often and how deeply users use the product. It is a means. Engagement that does not connect to a value action is a vanity metric.

**Use it when** you judge how much people use a product or feature. **Skip it when** the product is a one-off purchase; use conversion and repeat purchase.

**How, step by step.**
1. Define "active" as a core action, not an app open. Aakash's examples: a completed ride for Uber, three or more posts viewed for Instagram.[^119]
2. Choose behaviours the feature should change, not page views: profile completeness, posts, invites.[^128]
3. Express as a ratio or per-user average, since totals rise with the user base.[^25]
4. Normalise by exposure when needed: after a search box shortened time in a Q&A section, engagement per Q&A viewed was the fair measure.[^29]
5. Pair with a value outcome and an opt-out signal.

**Formula or scale.**
```
DAU, WAU, MAU        | unique users with a qualifying action in the window | users | up
Stickiness           | DAU / MAU                                           | %     | up
Days active in month | stickiness x days in month, per MAU                 | days  | up
Engagement rate      | users interacting with a feature / total users      | %     | up
Per item viewed      | engagement actions / items viewed                   | ratio | up
Sessions per active  | sessions / active users                             | count | context
```
XLRI Prometheus PM Casebook 2025, p.79-80; IIMB Sigma PM Casebook 2025-26, p.50; [geteppo.com](https://geteppo.com/blog/dau-mau-ratio)

Stickiness bands from a vendor blog (Eppo, 9 May 2024; general guidance): under 10% needs work, 10 to 20% average, 20 to 40% regular return, above 50% exceptional and typical of social apps. B2B tools can be healthy at 10 to 20%; occasional-use apps may never need a high ratio.[^134]

**Mini example (illustrative).** A regional-language news app has 2,00,000 DAU and 8,00,000 MAU. Stickiness is 25%, so the typical monthly user visits about 7.5 days a month. A push alert lifts DAU to 2,40,000 but uninstalls per 1,000 users rise from 8 to 15. Stickiness went up while health went down.

**What each source adds.**
- **IIMB-CB** lists engagement KPIs as MAU, average session duration and actions per session.[^135]
- **XLRI** adds session duration, scroll depth and engagement rate.[^112]
- **IIMA** shows a qualified DAU (users who finish a lesson, Duolingo) as a metric that carries value, and an OTT set: watch time, completion rate, binge rate, plus buffering and startup time because technical quality gates engagement.[^59][^136]
- **a16z** suggests a power-user curve (histogram of days active in 7 or 30) as a finer read than DAU/MAU.[^137]
- **Sarah Tavel**: define the core action that shows the user understands the utility, such as friending (Facebook) or pinning (Pinterest).[^138]
- **Nick Turley**: time spent is not the goal for ChatGPT; retention is.[^139]

**Where sources disagree.** IIMA files DAU/MAU under Engagement (p.178) and under Retention (p.41); pick one home. IIMA PrepBook p.8[^140] writes the ratio as DAU over "daily monthly user", a typo, and IIMB ConceptBook p.37[^99] labels its weekly row MAU. Copy the formula, not the label.[^34][^33][^140][^99]

**In the interview.** FMS reports the probe "explain the difference between an active user and an engaged user". Answer: active is a qualifying action in the window, engaged is depth or frequency beyond it.[^133] Pair every engagement number with [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts) and test it with the [Vanity metric test](#r4-metrics-and-formulas~vanity-metric-test). It is the E in [HEART](#r4-metrics-and-formulas~heart).

**Traps.**
- DAU counts a bounced session, and notifications inflate it. **Fix:** require a qualifying action and watch uninstalls.
- Time spent rises when the app is slow. **Fix:** pair with task completion.
- A high ratio on a tiny base. **Fix:** report the base.

::: say
"I will define active as a completed lesson, not an app open. Stickiness is my engagement metric and uninstalls per 1,000 users is the counter."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.79: engagement list with formulas, casebook page
- IIMB Sigma PM Casebook 2025-26, p.50: per-item normalisation, casebook page
- IIMA ProdMan PrepBook 2025-26, p.153: OTT metric buckets, the richest engagement list in the book, book page
- [geteppo.com](https://geteppo.com/blog/dau-mau-ratio): DAU/MAU bands and caveats (Katie Petriella, 9 May 2024), article
- [Lenny's Podcast, Sarah Tavel, 00:05:45](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=345s): the core action as the unit of engagement, podcast

## Revenue metrics

**What it is.** How much money flows per user, per payer and per order. These are growth-stage numbers. For profit see [Unit economics](#r4-metrics-and-formulas~unit-economics).

**Use it when** you size monetisation or find why revenue moved. **Skip it when** the product has no revenue yet; use activation and retention.

**How, step by step.**
1. Split revenue by source first (ads, in-app purchases, subscriptions); each has its own tree.[^49]
2. Write the identity: revenue = DAU x conversion x AOV, or GMV = MAU x category conversion x AOV.[^141][^142]
3. Read ARPU, ARPPU and conversion together: ARPU = paying share x ARPPU.
4. Choose by model: ARPU, churn and conversion to paid for subscriptions; impressions and clicks for advertising.[^143]
5. Check the quality of the rupee: net of discounts and refunds, recurring or one-off.

**Formula or scale.**
```
ARPU               | revenue / all users in the period            | Rs | up
ARPPU              | revenue / paying users                       | Rs | up
ARPDAU             | daily revenue / DAU                          | Rs | up
AOV                | order revenue / number of orders             | Rs | up, with care
Conversion to paid | paying users / trial or free users           | %  | up
Take rate          | net revenue / GMV                            | %  | stable
Revenue growth     | (this period minus last) / last period       | %  | up
CMGR               | (latest month / first month)^(1/n) - 1       | %  | up
```
Decode and Conquer, Lewis C. Lin, p.136; XLRI Prometheus PM Casebook 2025, p.80; [a16z.com](https://a16z.com/16-startup-metrics)

**Mini example (illustrative).** A language app has 1,00,000 MAU and 4,000 payers at Rs 150 a month. Revenue Rs 6,00,000; ARPU Rs 6; ARPPU Rs 150; conversion 4%. A campaign adds 50,000 free users and ARPU drops to Rs 4 with nothing wrong. Blaming ARPU would be a mix error. For growth: GMV rising from Rs 10 lakh to Rs 16 lakh in 6 months is CMGR of about 8.1% a month, lower than the simple average of monthly rates.

**What each source adds.**
- **a16z** separates terms people blur: bookings are contract value, revenue is recognised as service is delivered, billings equal revenue plus the change in deferred revenue. ARR excludes one-off fees; multiplying one month's bookings by 12 inflates it. GMV is spend moving through a marketplace, not income. Cumulative charts always rise and small bases mislead.[^144]
- **Stripe** defines net revenue as income after refunds, processing fees, discounts and returns.[^145]
- **XLRI** adds MRR, net revenue churn (revenue lost to cancellations or downgrades) and expansion revenue.[^132][^146]
- **IIMA** lists revenue streams by sector as a checklist and ad metrics (CTR, cost per click, return on ad spend).[^147][^148][^149]
- **Elena Verna** says net dollar retention above 100% is what investors look at for subscriptions.[^150]
- **Rahul Vohra** gives a sanity check: 100 million dollars of ARR at 30 dollars a month needs about 300,000 subscribers (target ARR over monthly price x 12).[^151]

**Where sources disagree.** Take rate: a16z allows revenue to include ads or sponsorship, which changes what "take" means; the formula above uses net revenue.[^144]

**In the interview.** In a revenue RCA, ISB answers found the leak at conversion by splitting revenue into DAU x conversion x AOV. Show the split in a minute, then ask which factor moved. Prices and packaging sit in [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies); profit per order sits in [Unit economics](#r4-metrics-and-formulas~unit-economics); marketplaces have their own set in [Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics).[^141][^142]

**Traps.**
- ARPU falls when you add low-value free users and rises when you drop them. **Fix:** report ARPPU and conversion beside it.
- AOV rises when small orders are cut or baskets padded to reach free delivery. **Fix:** pair with order count.
- Revenue pulled by discounts. **Fix:** report net revenue and margin.

::: say
"ARPU fell because the campaign added free users. The 4,000 payers still pay Rs 150 each, so I would not fix ARPU."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.80-81: monetisation metric list, casebook pages
- IIMB One Stop ConceptBook, p.59: business KPI family, casebook page
- ISB BTC Handbook 2024, p.81: ARPDAU tree for a food-delivery RCA, handbook page
- [a16z.com](https://a16z.com/16-startup-metrics): one line per metric with its misleading use, article
- [stripe.com](https://stripe.com/ie/resources/more/14-key-marketplace-metrics): marketplace revenue definitions, article
- [Lenny's Podcast, Elena Verna 4.0, 00:12:22](https://www.youtube.com/watch?v=6qAB6aUMIeA&t=742s): retention plus expansion and NDR, podcast

## Unit economics

**What it is.** Whether one customer or one order makes money after the cost of winning and serving them. Skok's version of the question: does a customer yield more profit than they cost to win.[^152]

**Use it when** you judge if growth is worth buying, or price and incentive changes. **Skip it when** the product has no revenue model yet.

**How, step by step.**
1. Pick the unit: customer for subscriptions, order or trip for marketplaces.[^84][^85]
2. List variable costs for your sector (rider payouts, pick and pack, payment fees, discounts, support).[^147][^153]
3. Compute contribution per order, then CAC and LTV by segment, not blended.
4. Check payback (months to recover CAC) and the LTV to CAC ratio.
5. Test against retention, since growth is very sensitive to repeat rates.[^154]

**Formula or scale.**
```
CAC                 | acquisition spend (marketing + sales) / new customers, same period | Rs | down
LTV (simple)        | ARPU x gross margin % / churn per period                           | Rs | up
LTV:CAC             | LTV / CAC                                                          | x  | at least 3
CAC payback         | CAC / (monthly ARPU x gross margin %)                              | months | down
Contribution margin | revenue earned on the order minus all variable costs per order     | Rs | up
```

| Quantity | Versions in the sources |
|---|---|
| LTV | Revenue per user over churn, no margin (IIMB ConceptBook p.37[^99]); total revenue over the lifetime (XLRI casebook p.80[^132]); contribution margin per period times lifespan 1 / churn, the strictest (a16z)[^144] |
| CAC | Marketing only (IIMB ConceptBook p.37[^99]); marketing plus sales (FMS casebook p.46[^155], Stripe); blended versus paid, where blending hides costly channels (a16z) |
| Target | LTV above 3x CAC (FMS casebook p.46[^155]); about 7 to 8 for the best (Skok) |
| Payback | Under 12 to 18 months for SaaS (IIMA PrepBook p.162[^156]); best 5 to 7, 12 a guideline (Skok); under 12 SMB, 18 mid-market, 24 enterprise on margin-adjusted ARR (Bessemer)[^152][^157] |

**Mini example (illustrative).** CAC Rs 600. Monthly ARPU Rs 150, gross margin 40%, so Rs 60 margin a month. Payback is 600 / 60 = 10 months. At 5% monthly churn, LTV = 150 x 0.4 / 0.05 = Rs 1,200, LTV:CAC of 2. Payback looks fine; the ratio is below 3.

Per order (quick commerce, invented): basket Rs 600 with 22% platform margin is Rs 132; ads add Rs 6; delivery Rs 55, pick and pack Rs 18, discount Rs 30, payment Rs 9. Contribution = 132 + 6 - 55 - 18 - 30 - 9 = Rs 26.

**What each source adds.**
- **XLRI** measures customer profitability as LTV minus CAC, an absolute amount.[^146]
- **IIMA** warns of unit economics myopia (deep discounts), negative unit economics (LTV below CAC) and low-density scaling; it speaks in basis points on MDR or NIM for fintech.[^158][^159]
- **BTC-HB** sets break-even pay for a delivery agent: fixed monthly costs over deliveries plus variable cost per delivery.[^160]
- **Gibson Biddle**: a saved customer is worth lifetime value times a word-of-mouth multiple.[^161]
- **Dan Hockenmaier**: early marketplaces often lose money per order, so understand the components.[^162]
- **Kunal Shah**: ARPU follows per-capita income; copying Western monetisation across hundreds of millions of Indian users can fail.[^163]

**Where sources disagree.** LTV minus CAC (XLRI) against the LTV to CAC ratio (FMS, IIMA, Skok): both valid, say which. IIMA edtech flips it to CAC over LTV "below 1:3", the same test inverted. Payback: class notes say "LTV minus cost to serve"; the standard is CAC over monthly gross margin per customer. Use the standard one in interviews. Skok's worked payback divides by revenue while Bessemer divides by margin-adjusted ARR; name your basis.[^146][^155][^34][^164][^152][^157]

**In the interview.** Expect a contribution-per-order sum or "is this business viable". Show the arithmetic aloud, then name the lever that matters most. About three minutes. Retention drives LTV ([Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts)); a price change moves it too ([Price change impact](#r3-strategy-growth-and-pricing-frameworks~price-change-impact)); revenue lines are in [Revenue metrics](#r4-metrics-and-formulas~revenue-metrics).

**Traps.**
- LTV built on revenue overstates it. **Fix:** use margin, or contribution after variable costs when delivery and payment fees are large.
- Blended CAC hides expensive paid users. **Fix:** split paid and organic.
- A short payback is meaningless if customers leave first. **Fix:** check cohort retention.

::: say
"Payback is ten months, but LTV to CAC is only 2 at 5% monthly churn. I would work on retention before buying more traffic."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.44-46: revenue models, CAC, LTV and the 3x rule, casebook pages
- XLRI Prometheus PM Casebook 2025, p.80-81: CLTV and customer profitability, casebook pages
- IIMA ProdMan PrepBook 2025-26, p.162: SaaS targets, book page
- [a16z.com](https://a16z.com/16-startup-metrics): LTV and CAC with misuse cautions, article
- [forentrepreneurs.com](https://forentrepreneurs.com/saas-metrics-2): benchmarks and segmenting the ratio (David Skok), article
- [bvp.com](https://bvp.com/atlas/scaling-to-100-million): payback by ARR stage (Bessemer, 21 Sep 2021), report
- [Lenny's Podcast, Dan Hockenmaier, 00:28:54](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1734s): early unit economics in marketplaces, podcast

## Metric tiers

**What it is.** A way to sort metrics by job. XLRI opens its metrics chapter with three tiers: the North Star, success metrics written to be SMART (specific, measurable, attainable, relevant, time-bound), and guardrails that watch for unintended effects.[^165] A case answer in the ConceptBook stacks the same idea as a north star, then app metrics (the AARRR stages), then metrics for the feature you prioritised.[^166]

**Use it when** you must organise a long metric list into something an interviewer can follow. **Skip it when** the question is a pure formula or a one-number estimate.

**How, step by step.**
1. Tier 1: one [North Star](#r4-metrics-and-formulas~north-star) for the product. IIMB-S design answers name one for the overall objective.[^47]
2. Tier 2: success metrics for the goal on the table. Shortlist three to four and commit to one or two, with a reason.[^13]
3. Tier 3: [guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics) for what could fall.
4. Add stage metrics from [AARRR](#r4-metrics-and-formulas~aarrr), then one to three metrics for the feature itself.
5. Tag each metric input or output and give it an owner ([Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics)).

| Tier | Job | Teleconsult example (invented) |
|---|---|---|
| North Star | The value users get | Consults completed per monthly active patient |
| Success | The goal now, SMART | Raise first-booking completion from 62% to 75% by 31 March |
| Guardrail | What must not fall | Consult rating at 4 or 5 stays above 85% |

**What each source adds.**
- **GPM** lists metrics by pillar with a year-one target and a reason for the target, which is the SMART habit in practice.[^167]
- **Aakash Gupta** pairs one north star with a "one metric that matters" per team, chosen as the one it controls most directly; the north star decides which guardrails each team watches.[^64]
- **Erez** places guardrails last, after the north star and its critique.[^65]

**Where sources disagree.** IIMC allows one North Star plus complementary metrics; IIMB Sigma casebook p.70[^63] gives a separate north star per feature. Keep one product north star and call the others feature north stars.[^55][^63]

**In the interview.** Say the tiers in one breath, then fill them. It frames the whole metrics answer and takes under a minute.

**Traps.**
- Five north stars. **Fix:** one, then success metrics.
- Success metrics with no date or number. **Fix:** make them SMART.

::: say
"I will use three tiers: one north star for value, two success metrics for this quarter's goal, and guardrails for what must not fall."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.75: the three-tier view and the SMART requirement, casebook page
- IIMB One Stop ConceptBook, p.71: layering metrics in a case answer, casebook page
- Google PM Strategy Q&A Series, Ashish Gayakwar, q.1: metrics by pillar with targets (method only), book question
- [news.aakashg.com](https://news.aakashg.com/p/do-you-really-need-a-north-star-metric): north star plus one metric that matters per team, article

## Metric menu by journey stage

**What it is.** A pick list of metrics for each stage of the user journey. XLRI extends AARRR to seven stages and lists metrics under each.[^17] The order can vary by product; the metrics stay.

**Use it when** you need candidate metrics fast. **Skip it when** you have not agreed the goal; the menu is not a list to recite ([GAME](#r4-metrics-and-formulas~game)).

**How, step by step.**
1. Fix the objective: if it is engagement, the key metrics are time per user and users of the new feature.[^168]
2. Map the journey and attach two or three metrics to each stage. Swiggy-style grid: sign-up, browse, order, delivery, post-delivery.[^70]
3. Pick one or two from the menu per stage, quantified with a period.
4. Mark leading and lagging, and add a counter metric.

**Formula or scale.**

| Stage | Menu |
|---|---|
| Awareness | Impressions, click-through rate, total visits, traffic-source split |
| Acquisition | CAC, user growth rate, conversion rate |
| Activation | Time to value, first-time activation rate |
| Engagement | DAU, MAU, session duration, scroll depth, engagement rate, stickiness |
| Retention | Retention rate, renewal rate, churn, customer lifetime |
| Monetisation | MRR, ARPU, CLTV, revenue growth, net revenue churn, expansion revenue, customer profitability |
| Referral | Virality coefficient, referral rate, referral conversion rate |

XLRI Prometheus PM Casebook 2025, p.78-81: Virality coefficient is new users brought in per existing user; XLRI reads 1.2 as each user bringing 1.2 users. Split it as invites per user x invite conversion.[^146] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

One metric that matters by company stage (class notes): problem fit, confirming interviews; early product, week-1 repeat rate; product-market fit, the retention curve flattens; growth, activated users per rupee; scale, contribution margin per order.[^43]

**Mini example (illustrative).** A clinic-booking app, one metric per stage: awareness, clicks on the ad; acquisition, cost per install; activation, first booking within 7 days; engagement, bookings per active patient per quarter; retention, rebooking within 90 days; monetisation, take rate per booking; referral, invites per active patient.

**What each source adds.**
- **IIMB-CB** maps a journey to metrics: bounce rate under activation, new users and DAU under retention, CAC and ROI under revenue.[^22]
- **IIMA** gives a shorter menu per AARRR stage and ties emphasis to the life cycle.[^3][^20]
- **FMS** gives key metrics per stage and uses stage-to-stage ratios to find the bottleneck.[^15]
- **Aakash Gupta** splits onboarding into sign-up, setup, aha and habit, with metrics for each.[^117]

**Where sources disagree.** Stage placement. IIMB-CB files new users under retention; FMS files sign-ups under acquisition. IIMC counts sign-up as activation. State your placement.[^22][^23][^111]

**In the interview.** Use it for the "list metrics" step, one minute for the menu and three minutes to prioritise. Expect "which two matter most". Answer from the goal. The stages are those of [AARRR](#r4-metrics-and-formulas~aarrr); the sorting is [Metric tiers](#r4-metrics-and-formulas~metric-tiers).

**Traps.**
- Reading the whole menu. **Fix:** pick one or two per stage and say what you left out.
- Counts with no period. **Fix:** per day, per month.

::: say
"Per stage I will pick one metric: first booking within seven days for activation, rebooking within ninety days for retention."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.77-81: the seven-stage menus, casebook pages
- IIMB One Stop ConceptBook, p.38-39: journey to metric table, casebook pages
- IIMB Sigma PM Casebook 2025-26, p.43: a journey-stage metric grid, casebook page
- [news.aakashg.com](https://news.aakashg.com/p/how-to-measure-onboarding-advanced): stage-by-stage onboarding metrics, article

## REAN

**What it is.** A marketing-funnel framework in IIMC: Reach, Engage, Activate, Nurture. It plans and measures marketing across channels in four steps.[^169]

**Use it when** the question is a campaign, a content funnel or a web conversion plan. **Skip it when** you want product stages after sign-up; use [AARRR](#r4-metrics-and-formulas~aarrr).

**How, step by step.**
1. **Reach:** raise awareness online and offline (SEO, paid search).
2. **Engage:** multi-channel work that deepens interest (testimonials, case studies).
3. **Activate:** tracked calls to action that convert (cart sales, downloads), improved by A/B tests of headlines, buttons and images.
4. **Nurture:** keep the relationship through CRM and email, and collect data for repeat orders.
5. Set one measurable goal per step.[^169]

**Mini example (illustrative).** A Nykaa-style beauty site. Reach: 50% more organic visitors for "vitamin C serum" queries. Engage: 50% more click depth on guides. Activate: more carts from the guide pages. Nurture: replenishment emails at day 40. The 50% shape mirrors the book's own goals.

**What each source adds.**
- **IIMC** says REAN helps senior management test ideas (a splash page can be A/B tested), gives marketing a plan per phase, and gives tech teams a logical path for conversion work.[^169]

**Where sources disagree.** My mapping to AARRR, not a book's: Reach is Awareness and Acquisition, Engage is Engagement, Activate is Activation and conversion, Nurture is Retention and Referral. <span class="badge synthesis">Guide's synthesis</span>

**In the interview.** Rare. Use it only if the interviewer is from marketing or the case is a campaign. Name it in one line, then switch to metrics.

**Traps.**
- Using it for in-product behaviour. **Fix:** switch to AARRR.
- Goals without numbers. **Fix:** a target per step.

::: say
"For this campaign I will plan in four steps: reach, engage, activate, nurture, each with a number."
:::

**Go deeper.**
- IIMC PM Casebook 2023-24, p.19: the whole framework on one page, casebook page

## Measurement vocabulary ladder

**What it is.** Three words people mix up, from the widest to the narrowest. IIMA explains them with a taxi trip from Mumbai to Goa. **OKRs** are the trip goal (objective: reach Goa) and the key results (arrive before 8 PM, fuel under Rs 5,000). **KPIs** are the critical dials you watch to get there (fuel level, average speed). **Metrics** are everything readable off the car.[^170] FMS puts it in one line: all KPIs are metrics, not all metrics are KPIs.[^171]

**Use it when** you are asked to explain OKR, KPI and metric, or how your performance as a PM will be measured. **Skip it when** the question is a real goal-setting exercise; go to [OKRs](#r2-prioritisation-and-delivery-frameworks~okrs).

**How, step by step.**
1. Give the one-line difference with the taxi analogy.
2. As a PM, set ambitious OKRs, track your critical KPIs, and monitor a wider set of metrics for context.[^170]
3. Give an example from a product you know.
4. Add why metrics matter for a PM: objective decisions, diagnosing problems, alignment, storytelling.[^172]

**Mini example (illustrative).** Rapido-style: objective, become the default short commute in three cities. Key results: 20% more weekly riders by quarter end, pick-up under four minutes. KPIs: ride acceptance rate, cancellation rate. Metrics: app opens, searches, ETA error.

**What each source adds.**
- **IIMA** lists KPIs for a PM's own performance: monthly revenue, delivery on time, product quality, customer count, stickiness ratio, customer retention, satisfaction score.[^140]

**Where sources disagree.** None on the words. XLRI's three tiers use a different split (North Star, success, guardrail) for the same dials; see [Metric tiers](#r4-metrics-and-formulas~metric-tiers).[^165]

**In the interview.** A 30-second warm-up. Expect "give an example of a KPI that is not a key result". Answer: stickiness, a dial you watch with no end date.

**Traps.**
- Calling every number a KPI. **Fix:** a KPI is tied to a goal.
- A key result with no number or date. **Fix:** add both.

::: say
"The objective is where we are going, key results are how we know we arrived, KPIs are the dials we watch on the way, and metrics are everything else we can read."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.207-208: the taxi analogy page, book pages
- IIMA ProdMan PrepBook 2025-26, p.39-40: why metrics matter and the five habits, book pages
- FMS ProdSoc Product Casebook 2025-26, p.45: KPI versus metric in one line, casebook page

## Vanity metric test

**What it is.** A checklist to decide whether a metric deserves a place in your answer. John Cutler's definition: a vanity metric makes you feel good but does not help you do better work or make better decisions. He traces it to missing context (no comparison or ratio), unclear intent and no guidance for action.[^173]

**Use it when** you defend a metric you picked or attack one you were given. **Skip it when** you are asked to compute a number.

**How, step by step.** Ask five questions of the metric.
1. Does the team know why it is tracked?
2. Is it shown with related and guardrail metrics?
3. Can the calculation be inspected, and are comparisons like for like?
4. Does a threshold name the action to take, including when it falls?
5. Is there a working theory of what a change means?[^173]

Then run the class's four tests: comparative (against something), understandable, a rate or ratio, and changes behaviour.[^43]

| Vanity | Actionable |
|---|---|
| Registered users, downloads, page views | Weekly actives doing the core action, D7 retention by signup week, conversion by source[^43] |
| Total sign-ups since launch | Sign-ups per source with activation rate[^53] |
| DAU alone | DAU who complete a lesson[^59] |

**Mini example (illustrative).** A health app boasts "2 lakh registered users". Restate as "share of registrants who book a consult within 14 days, by source". Now it compares, it is a ratio and it tells marketing which channel to cut.

**What each source adds.**
- **XLRI** gives reasons: DAU ignores depth, monthly revenue can be promotion-driven, installs ignore retention, registered users ignore activity.[^51]
- **SWPM** warns that every metric is a proxy and proxies drift: a support chat that auto-closes after four idle minutes to hit "tickets closed" shows a target being gamed.[^43]
- **a16z** flags downloads as vanity; engagement and cohort retention matter more.[^144]
- **Cutler** allows nuance: a north star may not be immediately actionable but can be a long-term leading indicator, and exploratory metrics are fine if labelled.[^173]

**Where sources disagree.** IIMA calls bare DAU a vanity metric on p.46 yet lists it as a leading indicator on p.40. Qualify it by the core action.[^53][^59]

**In the interview.** Run the test on your own pick in 20 seconds. Expect "why is that not a vanity metric". Pair it with a [counter metric](#r4-metrics-and-formulas~guardrail-and-counter-metrics) and check the [North Star](#r4-metrics-and-formulas~north-star) against it.

**Traps.**
- Ratios on a tiny base. **Fix:** report the base.
- Calling something vanity without a better replacement. **Fix:** offer the actionable version.

::: say
"Registered users is vanity: no denominator and no action. I would track the share who book within fourteen days, by source."
:::

**Go deeper.**
- [amplitude.com](https://amplitude.com/blog/vanity-metrics): the ten-statement check (John Cutler, 30 Jun 2022), article
- XLRI Prometheus PM Casebook 2025, p.75-76: vanity versus actionable, casebook pages
- IIMA ProdMan PrepBook 2025-26, p.40: actionable versus vanity, book page

## Controllable input metrics

**What it is.** Amazon's habit of steering by the activities teams can change, not by the results they hope for. Output metrics (share price, revenue, NPS) cannot be controlled directly; inputs can. Leaders watch inputs because a falling output shows no action, while a weak input shows exactly what to fix.[^67]

**Use it when** you must choose or defend an input under a north star. **Skip it when** you lack an output to link it to.

**How, step by step.**
1. Start with the output and list the activities that could move it.
2. Pick the one a team controls most directly.
3. Watch whether the output moves. If it does not, rewrite the input.
4. Review the same inputs and outputs each week in a fixed format, same order, so trends stay comparable.[^67]

**Mini example (illustrative).** A grocery app wants more orders. First input: new products listed. Orders barely move, because most new items have no demand. Rewritten input: the share of searches where the item is in stock and deliverable in the promised time. This mirrors Amazon's rewrite from detail pages added to detail page views with the product in stock and fast to ship.[^67]

**What each source adds.**
- **Amplitude** says a north star is fed by three to five input drivers, and "If you can move your North Star directly, it's probably not a good North Star" (John Cutler).[^52]
- **Mixpanel** says build one pilot tree, then let each department build its own and standardise definitions.[^174]
- **SWPM**: inputs go in the stand-up, outputs in the board deck.[^43]

**In the interview.** "How would you choose an input metric" is answered by this story in 30 seconds. Link it to [OKRs](#r2-prioritisation-and-delivery-frameworks~okrs) when a team sets key results. See [Input and output metrics](#r4-metrics-and-formulas~input-and-output-metrics) for the tree.

**Traps.**
- An input that is easy to count but does not move the output. **Fix:** test and rewrite.
- No fixed review rhythm. **Fix:** same metrics weekly.

::: say
"My first input was items listed. Sales did not move, so I changed it to the share of searches where the item is in stock and on time."
:::

**Go deeper.**
- [holistics.io](https://holistics.io/blog/how-amazon-uses-input-metrics): the Amazon story (Huy Nguyen, 24 Feb 2021), article
- [mixpanel.com](https://mixpanel.com/blog/metric-trees-benefits-guide): trees and definitions (Kurby Chua, 4 Sep 2025), article

## Proxy metrics

**What it is.** A fast stand-in for a slow, high-level metric such as retention. Gibson Biddle writes it as the percentage of a group who take a minimum action within a set time.[^175] Every metric is in a sense a proxy for the thing you care about.[^43]

**Use it when** the true outcome takes months and you must test in days. **Skip it when** you can measure the real outcome fast.

**Formula or scale.**
```
Proxy = users in a defined group who take a minimum action within a set period / users in the group
```

**How, step by step.**
1. Name the slow metric (for example 90-day retention).
2. Find an early action that precedes it.
3. Write it as a share of a group in a window.
4. Test four things: it can move, it correlates with the slow metric, it reflects customer value, and it can pick a winner in an A/B test. Avoid averages, which hide variation.[^175]
5. Check predictiveness the way you would for activation: users who hit it should retain at least twice as well.[^109]

**Mini example (illustrative).** A pharmacy app tracks 90-day retention. Proxy: share of new users who reorder within 14 days. It moves inside a test window, tracks the long-term metric in cohorts, and reflects value (the medicine arrived and was needed again).

**What each source adds.**
- **Olga Berezovsky** says retention is an output affected by many factors and a poor primary goal for short A/B tests.[^78]
- **Archie Abrams** recommends long-term holdouts because a short-term lift often adds no value a year later.[^90]

**In the interview.** Use when asked how you would know in two weeks. Say the proxy, its link to the slow metric, and that you will re-check the link. See [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts), [Activation](#r4-metrics-and-formulas~activation) and the [Vanity metric test](#r4-metrics-and-formulas~vanity-metric-test).

**Traps.**
- A proxy that was never correlated. **Fix:** check cohorts first.
- Optimising the proxy until it separates from value (Goodhart). **Fix:** keep a long-term holdout.

::: say
"Ninety-day retention is too slow to test, so my proxy is the share of new users who reorder within fourteen days, checked against cohorts."
:::

**Go deeper.**
- [askgib.substack.com](https://askgib.substack.com/p/ask-gib-a-summary-of-my-product-strategy): how to write and test a proxy metric (Gibson Biddle, 5 Mar 2025), article
- [lennysnewsletter.com](https://lennysnewsletter.com/p/measuring-cohort-retention): why retention is a poor test target, article

## Retention hierarchy of needs

**What it is.** A four-layer way to answer "how would you improve retention", built bottom up (Aakash Gupta, 12 Sep 2024). Each layer needs the one below.[^119]

**Use it when** you must improve or diagnose retention. **Skip it when** the problem is acquisition.

**How, step by step.**
1. Core value delivery: do users reach first value? Time to value and first-value completion.
2. Engagement: do one-time users become regulars? DAU/MAU, session frequency.
3. Habit formation: does the curve flatten and do users adopt features?
4. Churn prevention: voluntary and involuntary churn.
5. Measure from your own logs: isolate cohorts, define active by the core action, match the window to the usage cycle, and track both account and user retention in B2B.[^119]

| Layer | Teleconsult example (invented) |
|---|---|
| Core value | First consult completed within 7 days of install |
| Engagement | Consults per active patient per quarter |
| Habit | Share of chronic-care patients rebooking on schedule |
| Churn prevention | Failed payments recovered; cancel reasons |

**What each source adds.**
- **Aakash Gupta** suggests charts: a cohort table, a retention curve (look for early cliffs and flattening) and a layer cake of stacked cohorts. His company examples are stated by him and unverified.[^119]
- **Sarah Tavel** adds that good retention means the core action makes the product better with use, so leaving costs more.[^130]

**In the interview.** Walk the layers upward; fix the lowest broken one first. See also [Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts), [Hierarchy of engagement](#r3-strategy-growth-and-pricing-frameworks~hierarchy-of-engagement) and [Activation](#r4-metrics-and-formulas~activation).

**Traps.**
- Adding notifications when first value is missing. **Fix:** start at layer one.
- Treating all churn alike. **Fix:** split voluntary and involuntary.

::: say
"Before I touch engagement, I want to know whether new users reach first value. If they do not, nothing above it will hold."
:::

**Go deeper.**
- [news.aakashg.com](https://news.aakashg.com/p/how-to-improve-retention): the hierarchy and cohort charts, article
- [Lenny's Podcast, Sarah Tavel, 00:12:10](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=730s): why the core action drives retention, podcast

## Brand lift study

**What it is.** A survey method that measures whether a campaign changed awareness, perception, intent or engagement, by comparing people who saw it with people who did not. IIMA likens it to a randomised trial.[^176]

**Use it when** you must prove the effect of a launch campaign. **Skip it when** you can count behaviour directly (installs, orders); a survey is slower.

**How, step by step.**
1. Decide what to measure (awareness, favourability, intent) and write the questions.
2. Split the audience into an exposed group and a control group; survey both before the campaign.
3. Run the campaign.
4. Survey both again with the same questions.
5. Compare the changes and compute the lift.[^177]

**Formula or scale.** The book's example calls it a 20-point lift when 20% of the control group knew the feature before and 40% of the exposed group knew it after. That compares different groups at different times. Net out the gap that existed before the campaign.[^177] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

```
Lift = (exposed share after - exposed share before) - (control share after - control share before)
```

**Mini example (illustrative).** Awareness of a new UPI autopay feature. Control: 20% before, 22% after. Exposed: 21% before, 40% after. Lift = (40 - 21) - (22 - 20) = 17 points. The naive 40 minus 20 reads 20 points and overstates it.

**What each source adds.**
- **IIMA** lists uses: prove return on spend, tune budget, guide future campaigns. Practice framings: a short-video launch (awareness and perception), an encryption feature (perception of safety, intent), a flexible-search tool (awareness, engagement).[^178][^179]
- **IIMA** also notes that awareness improves conversion at the top of the funnel and perception at the bottom.[^180]

**In the interview.** Used in launch and go-to-market questions. Say what you measure, how you form control, and the corrected lift in 60 seconds. Related: [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics) and the [GTM plan](#r3-strategy-growth-and-pricing-frameworks~gtm-plan).

**Traps.**
- Comparing exposed-after with control-before. **Fix:** difference in differences.
- Exposed and control groups that differ at baseline. **Fix:** match them or net out the gap.

::: say
"I will survey an exposed and a control group before and after, and report lift as the change in the exposed group minus the change in the control."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.104-107: four pages with three framings (YouTube Shorts, WhatsApp, Airbnb), book pages
- IIMA ProdMan PrepBook 2025-26, p.205: marketing funnel tactics, book page

## PMF survey score

**What it is.** A one-question survey that puts a number on product-market fit. Ask: "How would you feel if you could no longer use the product?" Answers: very disappointed, somewhat disappointed, not disappointed, or already stopped. The score is the share who say very disappointed. Sean Ellis proposed it; he saw companies below about 40% struggle on growth.[^181][^182][^171]

**Use it when** you need a quick read on must-have status, even on day one without analytics. **Skip it when** you have few real users; retention cohorts are a stronger proof. See [Product-market fit](#r3-strategy-growth-and-pricing-frameworks~product-market-fit).[^183][^184]

**How, step by step.**
1. Survey users who used the product at least twice in the past two weeks; ask each once. About 40 responses can be directional.[^182]
2. Follow up with the very disappointed group: an open question on the main benefit, then multiple choice among about four benefit statements, then why it matters.[^185]
3. Segment by persona and focus on those closest to very disappointed.
4. Split the somewhat disappointed into those who love the same main benefit and those who do not; ignore the second group.[^186]
5. Plan the roadmap half on deepening what supporters love and half on the objections of the somewhat disappointed.[^187]

**Formula or scale.**
```
PMF score = respondents answering very disappointed / all respondents who used the product recently
```
Superhuman's first score was 22%. After segmenting it rose to 33%, then to 58% in about three quarters.[^182]

**Mini example (illustrative).** A teleconsult app for Tier 2 families surveys 120 recent users: 38 very disappointed (32%), 52 somewhat (43%), 30 not (25%). Below 40, so growth spend waits. The 38 name "no travel to the city" as the main benefit. Half the next quarter goes to that benefit, half to the objections of the 52 who share it.

**What each source adds.**
- **Sean Ellis** says the 40% was not in his original work; it began as a filter to find feedback from people who cared. It is a shared target, not a firm line. In one story a 7% score rose to 40% in two weeks by setting expectations at sign-up and speeding time to value (his account).[^183][^188][^189]
- **Rahul Vohra** treats the score as a top metric reviewed weekly, monthly and quarterly, and warns that changing the survey method resets the baseline.[^182][^190]

**Where sources disagree.** Ellis calls 40% a focusing target; Vohra relays it as the line between struggling and fast-growing companies; FMS prints it as a popular test with no sample size.[^188][^191][^171]

**In the interview.** When asked "how do you know you have PMF", give this survey and a retention cohort ([Retention and cohorts](#r4-metrics-and-formulas~retention-and-cohorts)) in 45 seconds. Expect "what if you are at 30%". Answer: segment, find who loves it, and double down.

**Traps.**
- Surveying casual users. **Fix:** recent, repeat users only.
- Treating 40% as law. **Fix:** use it as a shared target and read the segments.
- Acting on the "not disappointed" group. **Fix:** ignore it.

::: say
"We are at thirty-two percent, so we do not scale spend yet. I would find who is very disappointed, what they love, and build more of that."
:::

**Go deeper.**
- [blog.superhuman.com](https://blog.superhuman.com/how-superhuman-built-an-engine-to-find-product-market-fit): the Superhuman engine (Rahul Vohra, 27 Nov 2018), article
- [Lenny's Podcast, Sean Ellis, 00:03:19](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=199s): the inventor on how to run the survey, podcast
- [Lenny's Podcast, Rahul Vohra, 00:54:55](https://www.youtube.com/watch?v=0igjSRZyX-w&t=3295s): the engine that raised the score, podcast
- FMS ProdSoc Product Casebook 2025-26, p.45: the 40% test as a definition, casebook page

## Marketplace metrics

**What it is.** The numbers that show whether both sides of a two-sided market get what they came for. The idea at the centre is liquidity: how reliably a buyer finds a supplier and a supplier finds a buyer. GMV, take rate and repeat are all read through it.

**Use it when.** The product matches two sides (rides, food, doctors, sellers: Rapido, Swiggy, Practo, Meesho). **Skip it when.** One company owns the stock and sets the price. Use [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics) instead.

**How, step by step.**
1. Name the two sides and the one transaction that makes both happy (a finished ride, a delivered order, a completed consult).
2. Pick a health metric per side. Demand: requests fulfilled, wait time, repeat. Supply: utilisation, earnings per hour, supplier churn.
3. Add the matching metric between them: match rate or fill rate, time to match, and the "zeros" (attempts that failed), since zeros show where supply is missing.
4. Add the money layer: GMV, take rate, contribution per transaction ([Unit economics](#r4-metrics-and-formulas~unit-economics)).
5. Read everything per zone and per city age. Network effects restart in each new city, so a national average hides thin zones.[^192][^137]
6. Close with a guardrail that protects the weaker side (supplier rating, driver satisfaction) and a leakage check.[^82][^83]

**Formula or scale.**
```
GMV                 | value of completed transactions                          | Rs  | up
Take rate           | net revenue / GMV                                        | %   | stable
Demand liquidity    | requests fulfilled within target time / requests         | %   | up
Fill rate (Lenny)   | sessions with a completed booking / sessions with intent | %   | up
Supply utilisation  | time carrying customers / time online                    | %   | up, to a ceiling
Acceptance rate     | requests accepted / requests offered                     | %   | up
Match time          | median time from request to match                        | sec | down
Repeat rate         | buyers with 2+ transactions in window / buyers           | %   | up
Concentration       | GMV from top X sellers / total GMV                       | %   | down
Leakage             | transactions moved off-platform / total                  | %   | down
Suppliers needed    | peak demand per hour / throughput per supplier per hour  | count |
```
Utilisation and acceptance are named but not defined in IIMA, so those two lines are my reading.[^85][^193][^137][^194] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Mini example (numbers invented).** A bike taxi app in a Tier 2 town gets 20,000 requests a day. 15,000 match within five minutes: demand liquidity 75%. 12,000 trips finish at Rs 150 average, so GMV is Rs 18 lakh. Net revenue is Rs 2.7 lakh, a 15% take rate. Riders are online 3,000 hours and carry passengers for 1,200: utilisation 40%.

**What each source adds.**
- **IIMA** lists ride-hailing metrics in buckets (growth, tech and ops, trust, unit economics) with safety incidents per million rides.[^85] For food it names prep time at p95 and warns about "prep-time blindness": great dispatch, slow kitchens.[^195][^196] For travel it adds search-to-book conversion and supplier retention.[^197][^198]
- **IIMA on platform economics** explains why the numbers behave: network effects are local, multi-homing caps mark-ups, and leakage is fought by making on-platform safer (payments, escrow, disputes).[^192][^199][^200]
- **IIMB-S** diagnoses a supply fall by first checking whether requests fell, then acceptance, idle time, pick-up distance and income.[^71]
- **a16z** (21 Feb 2020) adds market depth (supply a user sees at once; too much causes choice overload), concentration, and retention by geography, compared at the same city age.[^137]
- **Dan Hockenmaier** keeps four health metrics: GMV, unit economics, liquidity and share of wallet. He would take 10% more wallet over 10% more customers, because depth signals retention.[^201][^202][^203]
- **Sarah Tavel** says one million dollars of GMV in one city is stronger than the same spread thin, and that healthy supplier churn is ranking pushing out weak sellers.[^204][^205]
- **Ramesh Johari** frames the data job as three problems: find matches, make matches, learn from matches.[^206]

**Where sources disagree.** "Liquidity" is slippery. Lenny calls the word ambiguous and prefers fill rate; a16z has no single liquidity metric and uses match rate, depth and time to match. This guide's "demand liquidity" is a time-bounded match rate. "Fill rate" also differs: IIMA means orders delivered as ordered, Lenny means sessions with intent that convert. Say which you mean. Hockenmaier warns teams over-rotate on supply when demand wins; Tavel's tipping logic watches supply saturation first.[^207][^208]

**In the interview.** The grader checks that you treat both sides and read by zone. Spend two to three minutes. Expect: "GMV is up 30%, is the marketplace healthy?" Short answer: split by zone, check liquidity, repeat and supplier earnings, and strip subsidised or cancelled orders from GMV.

**Traps.**
- **GMV as health.** It counts subsidised and later-cancelled orders. Pair it with liquidity and contribution.
- **Take rate up.** It may mean suppliers are squeezed until they leave. Watch supplier churn beside it.
- **City average.** It hides thin zones and bad hours. Cut by zone and hour.
- **Utilisation near 100%.** Supply is saturated and waits are about to climb. Treat a ceiling as healthy, not a target.

::: say
"I would watch liquidity by zone first, then take rate against supplier earnings. If GMV rises but zones go thin, growth is borrowed."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.157: ride-hailing metric buckets (casebook page)
- IIMA ProdMan PrepBook 2025-26, p.94-97: platform economics in four pages (casebook pages)
- IIMB Sigma PM Casebook 2025-26, p.55; IIMB Sigma PM Casebook 2025-26, p.99: supply-side RCA and supply sizing (casebook pages)
- [a16z.com](https://a16z.com/13-metrics-for-marketplace-companies): the canonical list with cautions (article)
- [lennysnewsletter.com](https://lennysnewsletter.com/p/the-most-important-marketplace-metrics): fill rate and bookings, 29 Mar 2022 (article, paywalled after the bookings section, preview only)
- [Lenny's Podcast, Dan Hockenmaier, 00:28:36](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1716s): marketplace metrics walk-through (podcast)

## SaaS metrics

**What it is.** The numbers that show whether a subscription business keeps its customers, grows inside them and earns back what it spent to win them. Books define almost none of these, so the formulas below are standard usage and the targets are claims by the author named.

**Use it when.** Revenue is recurring and sold to teams or firms (clinic software, HR tools, dev tools). **Skip it when.** Revenue is one-off or ad-funded. Use [Revenue metrics](#r4-metrics-and-formulas~revenue-metrics) and [Unit economics](#r4-metrics-and-formulas~unit-economics).

**How, step by step.**
1. Ask the motion first: product-led or sales-led. It decides the funnel and the cost of winning a customer.[^209]
2. Separate the buyer (cares about ROI) from the user (cares about workflow). Track retention at both levels: the account keeps paying, and users inside it stay active.[^209][^119]
3. Size the base: MRR and ARR.
4. Read retention: logo churn, gross revenue retention (GRR), net revenue retention (NRR).
5. Read efficiency: LTV to CAC and CAC payback, with a full CAC (trade shows, sales reps, a 3 to 6 month cycle).[^164]
6. Close with activation and time to value, since expansion starts there. See [Activation](#r4-metrics-and-formulas~activation).

**Formula or scale.**
```
MRR, ARR       | monthly recurring revenue; ARR = MRR x 12                   | Rs   | up
NRR            | (start MRR + expansion - contraction - churn) / start MRR   | %    | above 100
GRR            | (start MRR - contraction - churn) / start MRR               | %    | up, max 100
Logo churn     | customers lost / customers at start                         | %    | down
Revenue churn  | MRR lost / starting MRR (a16z calls this gross churn)       | %    | down
Net churn      | (MRR lost - upsell MRR) / starting MRR; can go negative     | %    | down
LTV:CAC        | LTV / CAC                                                   | x    | above 3
CAC payback    | CAC / monthly gross margin per customer                     | months | 12 to 18
```
IIMA ProdMan PrepBook 2025-26, p.162; XLRI Prometheus PM Casebook 2025, p.80-81; [a16z.com](https://a16z.com/16-startup-metrics)

| Source | Segment | NRR yardstick | Note |
|---|---|---|---|
| IIMA | general SaaS | above 120% best in class; GRR above 90% | book claim[^156] |
| IIMA | dev tools | above 130% | book claim[^210] |
| Lenny and Winters, 9 Jun 2020 | bottom-up, SMB land-and-expand, enterprise | 100 good, 120 great; 90 and 110; 110 and 130 | twelve-month NRR[^125] |
| Bessemer, data to 1H21 | $1M to $10M ARR, then $10M to $100M+ | about 140%, then about 120% | gross retention 85 to 90%[^157] |
| SWPM course | any | about 120% makes a business viable |[^164] |

The gap is segment, not disagreement. Always name the segment before you quote a number.

**Mini example (numbers invented).** A clinic-software firm starts the quarter at Rs 40 lakh MRR. Expansion adds Rs 6 lakh, contraction takes Rs 1 lakh, churn takes Rs 3 lakh. NRR = (40 + 6 - 1 - 3) / 40 = 105%. GRR = (40 - 1 - 3) / 40 = 90%. The base grows, but one rupee in ten leaks.

**What each source adds.**
- **IIMA** says the most efficient growth comes from the existing base, so anchor on upsell and cross-sell. It lists pitfalls: a vitamin instead of a painkiller, no GTM fit, missing enterprise table stakes (SOC 2, SSO, audit logs, role-based access), weak onboarding.[^156][^209] For dev tools add weekly active teams, activation (first successful build) and time to value.[^210]
- **IIMA on pricing** names the risk of each model: per-user penalises adding colleagues, usage-based makes bills unpredictable, tiers can use a decoy.[^211]
- **XLRI** adds net revenue churn and expansion revenue as the two levers, and says a conversion push needs guardrails: churn after the first cycle, onboarding NPS, operating cost. Its example thresholds are churn above 5% and uptime below 99.9%.[^146][^80]
- **IIMB-CB** gives MRR, ARPU, trial conversion and churn as the basic KPIs, and Google's SUPER (system health, sentiment, productivity, engagement, revenue) for business products.[^135][^30]
- **David Skok** says monthly net revenue churn above 2% is serious, about a fifth of revenue a year (1 - 0.98^12 is 21.5%). Negative churn happens when expansion from kept customers beats losses.[^152]
- **a16z** warns that net churn blends upsell into losses and so hides the real loss. Report gross and net together.[^144]
- **Elena Verna** (2023 claim): self-serve revenue caps near $10k per account, while product-led sales turns usage into deals of about $15k to $100k and above. **Hila Qu**: product-qualified leads replace marketing-qualified ones.[^212][^213]
- **Patrick Campbell** says tactical churn (failed payments, cancel flows) can be 25 to 40% of churn, his claim. A good value metric cuts churn and lifts expansion.[^214][^215] See [Value metric and packaging](#r3-strategy-growth-and-pricing-frameworks~value-metric-and-packaging).

**In the interview.** The grader checks that you frame the answer in ARR, NRR, LTV to CAC and churn, and that you ask the motion first. Two minutes. Expect: "NRR is 110%, is that good?" Answer: depends on segment and size; check GRR and logo churn so a few large accounts are not hiding a leaking base.

**Traps.**
- **NRR as the whole story.** A few big expansions can hide heavy logo churn. Show GRR and logo churn beside it.
- **ARR with pilots in it.** One-off and pilot revenue is not recurring. Ask what counts.
- **Annual contracts.** They delay sight of churn by a year. Read renewals and usage, not only billing.
- **Payback copied from class.** The class used "LTV minus cost to serve". Use CAC over monthly gross margin per customer in interviews.[^164]

::: say
"For a B2B product I would lead with NRR and GRR together. NRR above 100 with GRR near 90 means the base grows but leaks, so I would fix activation before adding sales."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.162-163: metrics, trends and pitfalls on two pages (casebook pages)
- XLRI Prometheus PM Casebook 2025, p.80-82: revenue churn, expansion and conversion guardrails (casebook pages)
- [forentrepreneurs.com](https://forentrepreneurs.com/saas-metrics-2): David Skok on churn, negative churn and cash (article)
- [bvp.com](https://bvp.com/atlas/scaling-to-100-million): Bessemer benchmarks by stage, 21 Sep 2021 (report)
- [a16z.com](https://a16z.com/16-startup-metrics): gross versus net churn caution (article)
- [Lenny's Podcast, Elena Verna 4.0, 00:12:22](https://www.youtube.com/watch?v=6qAB6aUMIeA&t=742s): retention and expansion, net dollar retention above 100% as the investor lens (podcast)

## Fintech metrics

**What it is.** The numbers that show whether money moves reliably, safely and at scale. Payment success is the heartbeat. IIMA's sheet lists authorization rate (share of transactions successfully approved, target above 95%) and uptime above 99.95%. Both targets are the book's claims.[^216]

**Use it when.** The product moves, lends or stores money (PhonePe, Razorpay, Zerodha). **Skip it when.** Payments are a small step inside a shop. Use [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).

**How, step by step.**
1. Start with compliance and trust (RBI, SEBI, NPCI), and say you would accept a short-term metric hit to protect trust.[^159]
2. Whiteboard the money flow from user action to settlement and reconciliation. Failures hide at the joins.
3. Pick the success measure and say its definition: successful over initiated, or technical success excluding customer-caused declines. See [UPI decline types](#r4-metrics-and-formulas~upi-decline-types).
4. Split by payment mode, bank, device and failure cause.
5. Add the business layer: TPV or GTV, take rate or revenue unit (MDR, NIM, brokerage, API fees), chargeback and fraud rate.[^148]
6. Add the reliability layer: uptime and an error budget ([SLI SLO and error budget](#r4-metrics-and-formulas~sli-slo-and-error-budget)).
7. Add the front door: KYC drop-off and time to first transaction.

**Formula or scale.**
```
Payment success rate | successful / initiated transactions x 100               | %    | up
Technical success    | successful / (initiated minus business declines)        | %    | up
TPV or GTV           | total value of successful payments                      | Rs   | up
Take rate            | net revenue / TPV                                       | %    | stable
Chargeback rate      | disputed transactions / transactions                    | %    | down
KYC drop-off         | users who start KYC and do not finish / users starting  | %    | down
Downtime per year    | (1 - availability) x 8,760 hours                        | hours| down
```
Razorpay defines success rate as above and notes retries count as separate attempts, so it does not map straight onto revenue. It calls 95% or higher good.[^217] The technical success line is my restatement. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> Uptime arithmetic is mine: 99.95% allows about 4.4 hours a year, 99.9% about 8.8 hours, 99.999% about 5 minutes.[^218] <span class="badge synthesis">Guide's synthesis</span>

**Mini example (numbers invented).** A UPI app logs 1,00,000 attempts and 93,000 succeed: 93%. Of the 7,000 failures, 2,000 were the user's (wrong PIN, low balance). Technical success = 93,000 / 98,000 = 94.9%. Against a 95% target the definition decides whether the team passes.

**What each source adds.**
- **IIMA** adds merchant-side measures: time to integrate, settlement time (T+2 to T+1 is the named upgrade), dispute handling. It names the pitfalls: long KYC, compliance as an afterthought, shallow rule-only fraud detection instead of layers (models, velocity checks, manual review), negative unit economics.[^148][^219][^159] Authorization rate is the bank-approval step; success rate is the user-level result. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **XLRI** names a north star for a payments app: successful transactions per user per month, with success rate, CSAT and feature use under it.[^220] When failure rises, check each payment mode and any mode that was removed.[^101]
- **BTC-HB** shows failure rates as RCA answers: a game's revenue fall traced to app-store payment failures, and a login failure traced to OTPs not reaching other networks.[^49][^221] Razorpay candidates were told the company is very particular about metrics.[^222]
- **FMS** reports fintech asks (list KPIs for a new app, define engagement) and a blockchain set: throughput, gas fees, latency, wallet activation.[^133][^223]
- **Kunal Shah** argues low-ARPU, low-trust markets favour concentrated trust. **Dan Hockenmaier** calls credit against defaults a tension to manage, not a funnel.[^224][^225]
- **Scale, dated.** NPCI lists September 2026 at about 24,068 million UPI transactions worth about Rs 29,37,397 crore, 756 banks live. Average ticket is about Rs 1,220 (my division).[^226]

**Where sources disagree.** Targets: IIMA says authorization above 95%, Razorpay says 95%+ is good, a January 2026 newsletter cites 98% as the UPI benchmark.[^216][^227] Always say whether you exclude business declines.

**In the interview.** The grader checks trust, compliance and design for failure. Spend two minutes. Expect: "Payment success fell from 96% to 93%, what do you do?" Answer: confirm the definition, split by mode, bank and cause, separate business from technical declines, then check a release or a bank outage.

**Traps.**
- **Mixing user and bank failures.** They have different owners. Report both.
- **Pending counted as success or failure.** Decide and state it.
- **Blocking risky users.** Success rate rises while volume falls. Pair with TPV.
- **Quoting a benchmark with no definition.** 95 and 98 mean different things.

::: say
"I define success first: successful over initiated, and technical success with customer-caused declines removed. Then I cut by mode, bank and cause before I touch the product."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.137-138: metrics, trends, pitfalls and tips (casebook pages)
- IIMA ProdMan PrepBook 2025-26, p.135-136: canvas, pain points and the two payment journeys (casebook pages)
- XLRI Prometheus PM Casebook 2025, p.97: a payments teardown with a north star (casebook page)
- [razorpay.com](https://razorpay.com/blog/transaction-success-rate-what-it-is-and-why-it-matters): Razorpay, formula and failure causes, last modified 11 May 2026 (article)
- [npci.org.in](https://npci.org.in/product/upi/product-statistics): monthly UPI volume and value (data page)
- [Lenny's Podcast, Kunal Shah, 00:05:51](https://www.youtube.com/watch?v=EgBOVDzUUAA&t=351s): Delta 4 and when users never go back, see [Delta 4](#r3-strategy-growth-and-pricing-frameworks~delta-4) (podcast)

## Sector metric sheets

**What it is.** IIMA's "Know your sector" pages give twelve sectors the same template: growth and mix, ops and quality, unit economics, trust, investor lens, then pitfalls and interview tips. One table lets you open a sector and recite six to eight metrics fast.[^84][^195][^149][^136][^85]

**Use it when.** The interviewer names a sector (food delivery, OTT, edtech) and asks for metrics. **Skip it when.** You need depth. Open the sector card ([Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics), [SaaS metrics](#r4-metrics-and-formulas~saas-metrics), [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics) and so on).

**How, step by step.** Say the buckets in order, name the sector-specific metric, name the pitfall, state one trade-off.

| Sector (IIMA pages) | Sector-specific metrics | Pitfall to name |
|---|---|---|
| Quick commerce (129-132) | speed-promise accuracy, fill rate, orders per hour, cold-chain breach rate, retail-media share[^84] | scaling into low-density areas dilutes utilisation[^158] |
| Fintech (133-138) | authorization rate, onboarding drop-off, chargeback rate, uptime[^216] | long KYC, compliance as an afterthought, shallow fraud checks[^159] |
| Travel (139-142) | search-to-book, refund turnaround, commissions retained, fake-review detection[^197] | thin margins, supplier conflict[^198] |
| Food (143-146) | prep time p95, order accuracy, batching and utilisation, ad share[^195] | prep-time blindness, discount addiction[^196] |
| E-commerce (147-150) | perfect order rate, sell-through, ROAS, counterfeit complaints[^149] | listing-quality gaps, price blind spots[^228] |
| OTT (151-154) | watch time, completion, binge rate, buffering, video start time[^136] | content discovery gap, poor streaming quality[^229] |
| Ride-hailing (155-158) | match time, driver acceptance and utilisation, safety incidents per million rides[^85] | drivers switching apps, cancelling in surge zones[^230] |
| SaaS (159-163) | NRR, GRR, LTV to CAC, payback, activation[^156] | vitamin not painkiller, missing table stakes[^209] |
| Dev tools (164-168) | weekly active teams, stars and forks, first-build activation, time to value[^210] | poor developer experience, leaky-bucket funnel[^103] |
| Health (169-173) | no-show rate, diagnostic turnaround, consult completion, care-plan adherence[^231] | connectivity, privacy gaps, drop-off after first use[^232] |
| Edtech (174-178) | course completion, D1, D7, D30 retention, licensed seats activated, renewal[^34] | unsustainable CAC, ignoring pedagogy[^34] |
| AI (179-184) | groundedness, p95 latency, eval coverage, cost per resolved task[^233] | inference cost, shallow evals, demo versus production[^234] |

All targets in these sheets are the book's claims, undated.

**Mini example (invented).** A thirty-second ride-hailing recital: growth, gross booking value and active riders; ops, match time and acceptance; trust, safety incidents per million rides; unit economics, contribution per trip and driver earnings per hour; investor lens, GBV against adjusted EBITDA. Trade-off: shorter match time needs more idle drivers, which cuts driver earnings.

**Traps.**
- **Reciting without a trade-off.** Interviewers want balanced thinking. Close each recital with one tension.[^158]
- **Unowned sector words.** Know what "perfect order" means before you say it. See [Ecommerce and quick commerce metrics](#r4-metrics-and-formulas~ecommerce-and-quick-commerce-metrics).

::: say
"For food delivery I would watch on-time delivery and prep time at p95 for ops, contribution per order for economics, and complaint rate for trust. The risk is great dispatch with slow kitchens."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.129-184: the twelve sheets: quick commerce 129-132, fintech 133-138, travel 139-142, food 143-146, e-commerce 147-150, OTT 151-154, ride-hailing 155-158, SaaS 159-163, dev tools 164-168, health 169-173, edtech 174-178, AI 179-184 (casebook pages)

## UPI decline types

**What it is.** A failed UPI payment is either a business decline (BD), caused on the customer side, or a technical decline (TD), caused on the system side. The split tells you who can fix it. BD examples: wrong PIN, wrong UPI ID, limit exceeded, low balance, cancelling mid-payment. TD examples: bank or gateway downtime, network issues, maintenance.[^235]

**Use it when.** A payments interview asks about success rate, failures or checkout drop. **Skip it when.** The payment is not UPI. Use [Fintech metrics](#r4-metrics-and-formulas~fintech-metrics).

**How, step by step.**
1. Define success: successful over initiated, or technical success with BD removed. Say which.
2. Split failures into BD and TD. Then split TD by bank, app version and time.
3. For BD, fix the checkout: show limits before payment, auto-format inputs, let users retry or switch method without restarting.
4. For TD, add methods, retry on another route, schedule campaigns away from known bank maintenance, and tell users when a debit has failed and when the refund lands.[^235]
5. Check scale: at about 24 billion UPI transactions a month, 0.1% is about 24 million payments.[^226] <span class="badge synthesis">Guide's synthesis</span>

**Formula or scale.**
```
Success rate        | successful / initiated x 100                             | %
Technical success   | successful / (initiated minus business declines) x 100   | %
TD trend            | about 8 to 10% in 2016, about 0.7 to 0.8% in 2024 to 2025 | %
```
The second line is my restatement of the split. NPCI's own BD and TD statistics page returned an error when the research brief was written, so the official formula is unconfirmed. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> The trend figure is from NPCI's CEO on 19 Nov 2024, relayed by Inc42.[^236]

**Mini example (numbers invented).** A merchant checkout logs 1,00,000 UPI attempts: 95,300 succeed, 4,000 are BD (wrong PIN 2,000, limit exceeded 1,000, user cancelled 1,000), 700 are TD. Success rate 95.3%. Technical success = 95,300 / 96,000 = 99.3%. The merchant can lift the first number through checkout design and can do little about the 700 beyond routing and retry.

**What each source adds.**
- **Razorpay** (last modified 11 May 2026) attributes about 67.5% of failed payments to customer behaviour, including "took too long" (38.6%) and "cancelled" (17.5%), and about 27.7% to the payment ecosystem. These are Razorpay's own figures.[^217]
- **D91 Labs** (Jan 2026) repeats the 0.7 to 0.8% TD figure, cites 98% as a good UPI success benchmark, and argues that at UPI scale even under 1% means millions of failures a day.[^227]
- **IIMA** tells fintech candidates to design for failure: what happens when a UPI payment fails and how the error is shown.[^159] **XLRI** records a fix for payments stuck at some banks: a warning before payment, a payment animation and grievance information on the failure screen.[^237]

**Where sources disagree.** Razorpay counts "took too long" and "cancelled" as customer behaviour, which is wider than the BD list. IIMA's 95% and D91's 98% are different benchmarks. The tokenisation lift of about 2 points that PhonePe claims for repeat customers is not independently verified.

**Traps.**
- **One success rate for everything.** BD and TD have different owners.
- **Quoting 98%.** Say whose benchmark and which definition.

::: say
"I would split failures into business and technical declines. Business declines are a checkout problem, technical ones are a routing and bank problem, and I would not mix them in one number."
:::

**Go deeper.**
- [business.phonepe.com](https://business.phonepe.com/articles/how-to-boost-your-transaction-success-rate-and-reduce-payment-failures): BD, TD and levers, Mar 2026 (article)
- [razorpay.com](https://razorpay.com/blog/transaction-success-rate-what-it-is-and-why-it-matters): formula and failure causes (article)
- [inc42.com](https://inc42.com/?p=487067): NPCI CEO on technical declines, 20 Nov 2024 (news)
- [npci.org.in](https://npci.org.in/product/upi/product-statistics): monthly UPI statistics (data page)

## Ecommerce and quick commerce metrics

**What it is.** The numbers that show whether a shop converts visitors, delivers what it promised and earns something on each order. In India the two models share a vocabulary but differ in rhythm: e-commerce solves for selection and scale, quick commerce for speed and habit.[^238]

**Use it when.** You own or control stock and fulfilment (Flipkart, Nykaa, Blinkit, Zepto). **Skip it when.** You only match third parties. Use [Marketplace metrics](#r4-metrics-and-formulas~marketplace-metrics).

**How, step by step.**
1. Fix the unit: orders, items or GMV, per day or per user.
2. Walk the funnel: sessions, product view, cart, payment, order. See [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).
3. Read fulfilment: fill rate, on-time delivery, perfect order, cancellations, returns.
4. Read the economics: AOV, contribution margin per order, then orders per store per hour for quick commerce.
5. Read the trust layer: complaints, refunds, fraud and promo abuse.
6. Read retention: repeat within 30 days, orders per user by usage segment.

**Formula or scale.**
```
Conversion rate      | orders / sessions                                  | %  | up
Cart abandonment     | 1 - orders / carts created                         | %  | down
AOV                  | GMV / orders                                       | Rs | up, with care
Fill rate (order)    | orders delivered complete / orders placed          | %  | up
On-time delivery     | orders within promise / delivered                  | %  | up
Perfect order rate   | on time, complete and undamaged / orders placed    | %  | up
Contribution margin  | order margin + income - variable costs             | Rs | up
Orders per user      | sum over usage segments of (share x orders/month)  | orders | up
```
Fill rate can be counted per order or per item, so say which. Perfect order is named without a formula in IIMA, so that line is mine.[^84][^149][^239] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

| | E-commerce | Quick commerce |
|---|---|---|
| SKUs | 10,000 to 100,000+ | about 2,000 to 5,000 (IIMA says 4,000 to 8,000) |
| Speed | 1 to 3 days | under 20 minutes |
| AOV | about Rs 800 to 2,000 | about Rs 200 to 500 |
| Watch | conversion, abandonment, returns | delivery time, fill rate, frequency, SKU velocity |

FMS's figures and IIMA's norms are the books' own and undated.[^240][^241]

**Mini example (numbers invented).** A basket of Rs 600 at 20% gross margin gives Rs 120. Add Rs 20 delivery fee and Rs 8 ad income: Rs 148. Costs: rider 55, picking 18, packaging 6, payment 5, discount 24, wastage 9 = Rs 117. Contribution is Rs 31 an order, 5.2% of AOV. A Rs 10 rise in rider cost removes a third of it.

**What each source adds.**
- **IIMA** gives the sector sets: quick commerce adds retail-media share, speed-promise accuracy, cold-chain breach rate; e-commerce adds sell-through, perfect order, ad CTR, CPC and ROAS, counterfeit complaints.[^84][^149] Its pitfalls: scaling into low-density areas dilutes orders per hour, overpromised ETAs, a narrow assortment, cluttered ads.[^158][^228]
- **IIMB-S** lists ten metrics with an investor reason each for a food-delivery IPO answer (MAU, DAU to MAU, retention, orders, AOV, delivery time, NPS, churn, efficiency).[^242] It also warns to check post-delivery metrics early in a revenue RCA.[^70] Its datasheet lists conversion 2.5%, AOV Rs 1,500 and abandonment 70%, undated.[^106] <span class="badge unconfirmed">Unconfirmed</span>
- **XLRI** adds cut-lists for a cancellation diagnosis (age of issue, trend, rivals, product type, region, channel) and says to watch cart abandonment while optimising revenue per user.[^243][^101][^82]
- **FMS** has a grocery candidate who chose repeat monthly orders per household as the north star, with fill rate and out-of-stock cancellations beneath.[^244]
- **Baymard** puts documented cart abandonment near 70% across 50 studies and says 42% of US shoppers abandoned while only browsing. Reasons given: extra costs (40%), slow delivery (20%), distrust (19%), forced account creation (18%). Definitions vary, so do not quote 70% as a norm for an Indian quick-commerce app.[^100]
- **Reporting basis has moved.** An Outlook Business piece of 23 Jul 2026 compares Blinkit, Zepto and Instamart on orders, revenue, net order value (NOV) and adjusted EBITDA, and does not define NOV. Check each filing before using the term. Do not compute AOV from one basis and margin from another.[^245]
- **The Daily Brief** (Zerodha, undated, FY26 figures it attributes to disclosures) puts Zepto's gross margin near Rs 72 an order against about Rs 46 delivery pay and Rs 34 store cost. Treat as an order-of-magnitude anchor, not an audited fact.[^246]
- **Lenny's activation work**: at one e-commerce product, customers with two or more orders retained at about twice the rate of one-order customers.[^247] **Archie Abrams** warns that a short-term lift, such as more people becoming paying shoppers, often shows no extra GMV a year later.[^90]

**In the interview.** The grader checks that you protect margin while chasing growth. Two to three minutes. Expect: "Cart abandonment is 30% in beauty, why?" Answer: cut by step (product page, trust, checkout, recommendations) and by device, check extra costs at checkout first.[^228]

**Traps.**
- **AOV from padded baskets.** Free-delivery thresholds push it up. Pair with contribution margin.
- **Order-level fill rate.** It hides substitutions. Report per item as well.
- **On-time with a stretched promise.** Track promise accuracy and the promise itself.
- **Contribution without store fixed cost.** It flatters sparse stores. Add orders per store per day.

::: say
"I would watch contribution margin per order as the guardrail. The cheap way to grow quick commerce is discounting, so I want repeat per household rising with margin flat or better."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.40-41: the e-commerce versus quick-commerce table (casebook pages)
- IIMA ProdMan PrepBook 2025-26, p.131-132; IIMA ProdMan PrepBook 2025-26, p.149-150: sector sheets with pitfalls and prompts (casebook pages)
- IIMB Sigma PM Casebook 2025-26, p.113; IIMB Sigma PM Casebook 2025-26, p.102: ten investor metrics, orders by usage segment (casebook pages)
- [baymard.com](https://baymard.com/lists/cart-abandonment-rate): why carts are abandoned (article)
- [thedailybrief.zerodha.com](https://thedailybrief.zerodha.com/p/a-10-minute-parcel-comes-for-dalal): per-order costs in quick commerce (newsletter)

## Healthcare metrics

**What it is.** The numbers that show whether care is reached, followed and effective at a cost the model can bear. IIMA's health-tech sheet is the book list. Standard clinical definitions come from the web sources named below. Where I wrote the arithmetic myself it is marked.[^231]

**Use it when.** The product is a teleconsult, pharmacy, diagnostics, chronic-care or hospital-software business (Practo, Tata 1mg, Narayana Health). **Skip it when.** Health is only a theme in a general consumer app. Use [Engagement metrics](#r4-metrics-and-formulas~engagement-metrics). For hospitals use [Hospital KPIs](#r4-metrics-and-formulas~hospital-kpis).

**How, step by step.**
1. Name the stakeholder: patient, provider or hospital subscriber. The journeys differ.[^231]
2. Pick the access metric: consult completion, wait time, time to diagnosis.
3. Pick the adherence metric: medicine on hand, follow-up completed, care-plan adherence.
4. Pick the outcome or safety metric: readmission, clinical improvement, escalation.
5. Add the cost metric: cost per consult.
6. Pair every speed or cost metric with a safety or outcome one.

**Formula or scale.**
```
Medication adherence (PDC) | days with medicine on hand / days in the period      | %    | up, 80% is the usual cut
30-day readmission rate    | unplanned returns within 30 days / discharges         | %    | down
Time to diagnosis          | median days, first contact to confirmed diagnosis     | days | down
Appointment no-show rate   | booked appointments not attended / booked             | %    | down
Diagnostic turnaround time | time from test order or sample to report              | hours| down
Consult completion rate    | consults completed / consults booked                  | %    | up
Follow-up rate             | patients completing advised follow-up in window / advised | % | up
Cost per consult           | total cost of running consults / completed consults   | Rs   | down
```
IIMA names no-show, turnaround, completion and care-plan adherence without formulas.[^231] The Pharmacy Quality Alliance counts a patient as adherent at PDC of 80% or more, and its denominator is adults with at least two fills of the drug class on different dates, after exclusions.[^248] The days-covered over days-in-period arithmetic is mine. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> CMS counts an unplanned return to an acute hospital within 30 days of discharge, to the same or another hospital, and tracks six conditions; it is US Medicare context, so say so in an India answer.[^249]

**Mini example (numbers invented).** A Tier 3 teleconsult service books 5,000 consults. 3,900 start and 3,600 finish: completion is 72% of booked and 92.3% of started. Monthly cost Rs 9,00,000 gives Rs 250 per consult. Of 2,400 patients advised a follow-up, 1,200 return within 14 days: 50%. Cutting cost to Rs 200 with shorter calls would look good and may hide the follow-up miss.

**What each source adds.**
- **IIMA** groups metrics into growth (acquisition, churn, free to paid, CLV, CAC payback, ARPU), ops and engagement (MAU, session frequency, wait time, no-show, turnaround), functional performance and technical performance.[^231] It names four prompts: consult volume not converting into medicine orders, wellness users lost after month one, elderly adoption (simple UI, voice, caregiver accounts), and data fragmentation across apps.[^250] Pitfalls: connectivity, complex navigation, privacy and consent gaps, drop-off after first use.[^232] Revenue lines: consult commissions, diagnostics, chronic-care subscriptions, hospital SaaS, corporate packs.[^251]
- **SWPM S7** gives a diagnostics-app funnel (open, search test, view test, add to cart, address and slot, payment) with drop reasons: price comparison, fasting and slot limits, GST making the price feel higher, no pay-later for a Rs 12,000 test.[^96]
- **GPM** shows an older-shopper answer that uses NPS from seniors and adoption among seniors as headline measures.[^252]
- **FMS** lists wearables sending vitals to doctors as an IoT use case.[^253]
- **Marily Nika** says the accuracy bar for a launch is the PM's decision, set before shipping. It applies to any AI triage feature, where a clinical use sets a higher bar.[^254]

**Where sources disagree.** PDC cut: 80% is the PQA convention, other programmes differ, so name yours. The casebooks carry no outcome metrics, so everything clinical here rests on the web sources.

**In the interview.** The grader checks that you state the denominator and add a safety counter. Two minutes. Expect: "Consult volume is up but medicine orders are flat, why?" Answer: walk consult to prescription to order, check whether prescriptions are readable, priced and deliverable, and compare repeat patients with new.[^250]

**Traps.**
- **Wrong denominator.** Completion on booked and on started are different numbers. Say which.
- **Mean for time.** A few long cases skew it. Use the median.
- **Adherence from refills.** It misses medicine bought elsewhere. Add a survey sample.
- **Cost per consult falling.** Rushed consults do it. Pair with follow-up and escalation.

::: say
"I would track consult completion on booked consults, follow-up within 14 days, and clinical escalation. If cost per consult falls while follow-up falls, we are rushing care."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.171: metrics and stakeholder journeys (casebook page)
- IIMA ProdMan PrepBook 2025-26, p.172-173: pitfalls and four interview prompts (casebook pages)
- [pqaalliance.org](https://pqaalliance.org/assets/docs/PQA_PDC-CMP-PH_Rationale.pdf): PDC measure scope (report)
- [cms.gov](https://cms.gov/medicare/quality-initiatives-patient-assessment-instruments/value-based-programs/hrrp/hospital-readmission-reduction-program): readmission definition (official page)
- [Lenny's Podcast, Marily Nika, 00:18:08](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=1088s): deciding the accuracy bar (podcast)

## Hospital KPIs

**What it is.** The operating numbers hospitals run on. ARPOB is average revenue per occupied bed per day. ALOS is average length of stay. Occupancy is how full the beds are. They matter for healthcare and pharma general-management interviews.[^255]

**Use it when.** The prompt is about a hospital chain, a Tier 2 hospital product or a pharma-adjacent business. **Skip it when.** The product is a consumer health app. Use [Healthcare metrics](#r4-metrics-and-formulas~healthcare-metrics).

**How, step by step.**
1. Write the revenue identity: revenue = beds x occupancy x days x ARPOB (per occupied bed day). <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
2. Read ALOS with readmission rate. A shorter stay is not automatically better.
3. Read ARPOB with case mix and payer mix. Specialty and government-scheme share move it a lot.
4. Pair ARPOB with ALOS and occupancy: ARPOB can rise from higher-priced cases while access falls.

**Formula or scale.**
```
ALOS      | total patient days / total admissions                 | days   | context
ARPOB     | revenue / occupied bed days (check the company's own definition) | Rs per bed per day | up, with care
Occupancy | occupied bed days / available bed days                | %      | up, to a ceiling
```
ALOS is from the source: 10,000 patient days over 2,000 admissions is 5 days. The ARPOB denominator and occupancy are my definitions.[^255] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Mini example (numbers invented).** A 200-bed Tier 2 hospital at 70% occupancy and Rs 40,000 ARPOB: 140 occupied beds x Rs 40,000 = Rs 56 lakh a day, about Rs 16.8 crore in 30 days. If new ICU cases lift ARPOB to Rs 44,000 but occupancy falls to 62%, daily revenue is Rs 54.6 lakh, so the price mix gain did not pay for the lost access.

**What the source says.** One analyst write-up (Abhay Sahukar, 4 Mar 2025) gives typical Indian ALOS: daycare under 1 day, secondary care 3 to 5, tertiary 5 plus, and Narayana Health cardiac under 5 days against an industry 7 to 9. Its ARPOB example is Rs 10 crore over 90 days across 100 beds, about Rs 11,111 per bed per day, and it reports company values from about Rs 25,000 to Rs 92,000. Figures are company-reported and not directly comparable, and the page uses "operating" and "occupied" beds inconsistently.[^255]

**Traps.**
- **ARPOB as a goal.** It rises with price mix while access falls. Pair with occupancy and ALOS.
- **ALOS cut too hard.** Discharging early shows up as readmissions.

::: say
"I would read ARPOB with ALOS and occupancy. If ARPOB rises because the case mix shifts to expensive cases while occupancy falls, we are pricing out the patients we meant to serve."
:::

**Go deeper.**
- [abhaysahukar.substack.com](https://abhaysahukar.substack.com/p/understanding-the-hospital-sector-3bb): Indian hospital KPIs, 4 Mar 2025 (newsletter)
- IIMA ProdMan PrepBook 2025-26, p.170-171: health revenue lines and metrics (casebook pages)

## AI product metrics

**What it is.** The numbers that show whether a model feature is right often enough, fast enough and cheap enough, and whether people keep its output. Classic product metrics still apply. AI adds quality that varies by input, latency against quality, cost per request and drift when the model or the data changes.[^233][^256]

**Use it when.** A feature calls a model (summaries, search, triage, chat support). **Skip it when.** The feature is deterministic code. Use [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).

**How, step by step.**
1. Write the success criteria in the user's terms: specific, measurable, with a threshold. "F1 of at least 0.85 on a held-out set" beats "classify well".[^257]
2. Decide what each error costs. In a red-flag screen a miss costs more than a false alarm, so recall leads.[^258]
3. Set the launch bar before you ship. It is a product decision.[^254]
4. Build the eval from real failures: read real traces, name failure modes, count them, grade pass or fail. See [Eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design) and [Error analysis and judge validation](#r3-strategy-growth-and-pricing-frameworks~error-analysis-and-judge-validation).
5. Add the runtime layer: latency at p95, time to first token, cost per request.
6. Add the behaviour layer: acceptance, edits, retries, escalation, retention.
7. Re-run the eval on every model change and watch production by sampling.

**Formula or scale.**
```
Accuracy          | (TP + TN) / all                                  | %      | lies on skewed classes
Precision         | TP / (TP + FP)                                   | %      | up
Recall            | TP / (TP + FN)                                   | %      | up
F1                | 2TP / (2TP + FP + FN) = 2PR / (P + R)            | 0 to 1 | up
False positive rate | FP / (FP + TN)                                 | %      | down
Judge TPR, TNR    | judge agrees with human on passes, on fails      | %      | up
Latency P50, P95  | median and 95th percentile response time         | sec    | down
TTFT              | time until the first token arrives               | sec    | down
Cost per request  | input tokens x price + output tokens x price     | Rs     | down
Hallucination     | unsupported answers / audited answers            | %      | down
Acceptance rate   | suggestions kept / suggestions shown             | %      | up
Edit distance     | share of a draft the user changes                | %      | down
Escalation rate   | cases handed to a human / cases                  | %      | context
Eval pass rate    | cases passed / cases in the eval set             | %      | up
Failure-mode rate | traces with the failure / traces reviewed        | %      | down
Agent success     | p^n for n steps (95% a step gives about 60% in 10) | %    | up
pass@k, pass^k    | at least one of k succeeds; all k succeed       | %      | context
```
[developers.google.com](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall); [lennysnewsletter.com](https://lennysnewsletter.com/p/building-eval-systems-that-improve); [huyenchip.com](https://huyenchip.com/2025/01/07/agents.html); [anthropic.com](https://anthropic.com/engineering/demystifying-evals-for-ai-agents): Failure-mode rate is my restatement of the error-analysis count. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Mini example (numbers invented).** A TB screen in 1,000 camp attendees, 20 truly positive. The model flags 30 and 15 are right. Precision 50%, recall 75%, F1 0.6. Accuracy is 98%, and a model that flags nobody also scores 98%. Cost: at Rs 40 and Rs 250 per million input and output tokens, 1,400 in and 800 out cost Rs 0.056 + Rs 0.20 = Rs 0.26 a request. Real prices vary: Anthropic's page, fetched 11 Oct 2026, lists output at 5x input for every model shown, cached reads at a fraction, and a 50% batch discount.[^259]

**What each source adds.**
- **IIMA** groups AI metrics into model performance (groundedness or hallucination rate, p95 latency, accuracy, F1, eval coverage), engagement (task success, feature adoption) and business (cost per resolved task, API uptime, customer ROI). It defines none of them.[^233] It ties pitfalls to numbers: high inference cost makes every action loss-making, shallow evals give untrustworthy products, a demo can fail in production on latency or cost.[^234] I read eval coverage as the share of use cases and known failure modes with a test. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **BTC-HB** records a head of product asking about precision, recall and confidence. Expect it outside ML roles.[^86] **IIMB-S** lists AI feature KPIs: time saved per creation, adoption, ad impressions per user.[^63] **XLRI** adds user time saved, cognitive load and fairness with audit trails.[^260][^261]
- **SWPM S10** says a better benchmark model can break your product: human handover went from 18% to 42% after a model swap in his example, so re-run your eval on every model change. Success signals he lists: prompt edit distance, escalation, retry.[^262]
- **Nick Turley**: ChatGPT's team looks at retention and has no incentive for time spent, and after a sycophancy problem it measures that in every release.[^139][^91]
- **Hamel Husain and Shreya Shankar**: count failure modes from error analysis, grade pass or fail per mode, and sample production traces (their example is 1,000 a day). Validate a judge with TPR and TNR, not overall accuracy.[^263][^264][^265]
- **Chip Huyen**: measure eval coverage and confidence in where the app fails, not the number of evals.[^266]
- **Latency.** The Google SRE book shows a service averaging 100 ms can still have 1% of requests near 5 seconds, so use percentiles.[^94] Nielsen's limits set the target: about 0.1 s feels instant, 1 s keeps flow, 10 s is the edge of attention.[^267] Output length drives latency more than input length.[^268] TTFT makes a streamed answer feel quick.[^269]
- **Acceptance rate has evidence.** A 2022 GitHub study (four weeks, 2,047 survey responses matched to logs) found acceptance of shown completions predicted self-reported productivity better than the other usage measures tried. The authors say it suits coarse monitoring.[^270]
- **RAG** splits retrieval from generation: context precision, context recall, faithfulness, answer relevancy.[^271]
- **Aakash Gupta** (30 Jan 2026) scores an AI-metrics round as structure 15%, metric choice and rationale 25%, measurement and implementation 20%, trade-offs and risks 15%, AI-specific understanding 25%.[^256]

**Where sources disagree.** Scales: Anthropic's guide lists Likert and ordinal graders; Husain and Shankar want binary. Use binary for decisions, scales only with calibration. Hallucination as a number: Hamel's FAQ warns that generic scores give false confidence and prefers a concrete failing case, such as a made-up answer to an unanswerable question; Aakash lists it as a production metric. Track it, but define it by a failing case.[^272][^273]

**In the interview.** The grader checks that you cover offline evals, latency against quality, cost and drift, and that you anticipate gaming. Three to four minutes. Expect: "Acceptance is 85%, ship?" Answer: it may be rubber-stamping; check edits, retries and downstream task success.

**Traps.**
- **Accuracy on rare events.** A do-nothing model scores high. Use precision and recall.
- **Acceptance as quality.** People accept by habit. Pair with edits and outcomes.
- **Mean latency.** The slow tail is the experience. Report p95 and TTFT.
- **Benchmark win.** It can still raise your handover rate. Re-run your own eval.

::: say
"I would set the accuracy bar before launch, grade failures pass or fail on real traces, and track p95 latency and cost per resolved task so quality never wins alone."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.182; IIMA ProdMan PrepBook 2025-26, p.184: AI metric list and pitfalls (casebook pages)
- [developers.google.com](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall): the clearest confusion-matrix page (course page)
- [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md): success criteria and graders (docs)
- [lennysnewsletter.com](https://lennysnewsletter.com/p/building-eval-systems-that-improve): Husain and Shankar, 9 Sep 2025 (article, partly paywalled)
- [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:44:56](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=2696s): counting failure modes (podcast)
- [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:36:32](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=2192s): signals in production (podcast)

## SLI SLO and error budget

**What it is.** Three words for reliability promises. An SLI (service level indicator) is the measured number: latency, error rate, availability. An SLO (objective) is the target for it. An SLA (agreement) is a contract with consequences. If nothing formal happens when you miss it, it is really an SLO. The error budget is the failure you may have before the SLO is breached.[^274]

**Use it when.** Payments, platform or infra interviews ask how reliable something must be, or how much degradation you would accept for a launch. **Skip it when.** The question is about a feature metric. Use [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics).

**How, step by step.**
1. Start from the user need. A payer cares that a payment completes quickly.
2. Pick one SLI per need: success rate of technical failures, p95 latency. Use percentiles, not averages.
3. Set the SLO loose and tighten later. Avoid 100%.
4. Compute the budget: allowed failure = 1 minus the SLO. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
5. Govern speed with it: while budget remains, ship; when it burns, slow risky launches.
6. Watch the four golden signals: latency, traffic, errors, saturation.[^94]

**Formula or scale.** Downtime per year = (1 minus availability) x 8,760 hours. My arithmetic: 99.9% is about 8.8 hours, 99.95% about 4.4 hours, 99.99% about 53 minutes, 99.999% about 5 minutes. Per 30 days, 99.9% is about 43 minutes and 99.95% about 22 minutes. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Mini example (numbers invented).** A payments API promises 99.95% technical success over 30 days and handles 1 crore calls. The budget is 0.05% of 1 crore, or 5,000 failed calls. A bad release burns 3,000 on day 4. With 2,000 left for 26 days, the team pauses risky launches and fixes first. Failures caused by users do not count in the SLI. See [UPI decline types](#r4-metrics-and-formulas~upi-decline-types).

**What each source adds.**
- **Google SRE book**: keep a small standard set of indicators, begin loose, and the remaining budget guides release speed. A service averaging 100 ms can still have 1% of requests near 5 seconds, so percentiles matter.[^274][^94]
- **IIMA** says B2B payments promise 99.95% or better in SLAs with compliance and audit trails, and quotes five nines for availability.[^275][^218] **XLRI** uses uptime below 99.9% as an example guardrail threshold.[^80]

**Traps.**
- **Targeting 100%.** It stops all change and costs more than users notice.
- **Average latency.** The slow tail is the experience.
- **SLA with no consequence.** Call it an SLO.

::: say
"I would set the SLO from the user need, not from what we hit last month. The error budget decides whether we ship fast or fix first."
:::

**Go deeper.**
- [sre.google](https://sre.google/sre-book/service-level-objectives): SLI, SLO, SLA and error budget (book chapter)
- [sre.google](https://sre.google/sre-book/monitoring-distributed-systems): golden signals and percentiles (book chapter)
- IIMA ProdMan PrepBook 2025-26, p.134: payment SLA promises (casebook page)

## Experiment statistics

**What it is.** The rules for deciding whether a gap between control and variant is real and big enough to matter. A random split makes the two groups alike in everything except the change, so a difference can be blamed on the change. Statistics tells you how often chance alone would produce a gap that size.

**Use it when.** You can randomise users, traffic is large enough, and the change can be undone. **Skip it when.** The sample takes over a month, spillover cannot be avoided, the change is cheap and obvious, or the effect is plainly visible. See "When not to test" below.

**How, step by step.**
1. **Hypothesis.** Name the change, the metric, the size and the reason: "moving the pay button above the fold lifts checkout by 5% because fewer people scroll". Change one variable at a time.[^81][^276]
2. **Metrics.** One primary metric, chosen with the [OEC](#r4-metrics-and-formulas~oec-and-twyman-s-law) in mind, plus a counter metric and guardrails, all fixed before launch. See [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics).
3. **Assign.** Randomise on a stable user id, 50/50, and run an A/A test if the platform is new to you.
4. **Size it.** Take the baseline, the minimum detectable effect (MDE), alpha 5% and power 80%, and compute users per arm. Divide by eligible users per day and round up to full weeks (at least one, ideally two).
5. **Run without peeking.** Decide the stop rule in advance.
6. **Check validity before reading.** Sample ratio mismatch, bots, logging gaps. If any fails, the result is void.
7. **Read.** Effect size with its interval, then the primary metric, then guardrails, then segments as hypotheses only. See [A/B result readout](#r4-metrics-and-formulas~a-b-result-readout).
8. **Decide.** Ship, hold or iterate. Plan for three outcomes: win, loss, inconclusive. Then [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout) with a holdout.[^81]

**Formula or scale.**
```
Sample per arm (5% level, 80% power) | n = 16 p(1-p) / delta^2, delta = absolute lift       | users
Exact normal form                    | n = 2 (z_a/2 + z_b)^2 p(1-p) / delta^2, constant 15.7 | users
MDE for a given n                    | delta = 4 sqrt(p(1-p) / n)                              | points
95% interval for a gap               | diff +/- 1.96 x SE, SE = sqrt(p1(1-p1)/n1 + p2(1-p2)/n2)| points
Any false hit across k metrics       | 1 - 0.95^k; Bonferroni cut = 0.05 / k                   | %
SRM check                            | chi-squared on observed vs designed split, 1 df         | p-value
False positive risk                  | a x pi / (a x pi + (1 - b) x (1 - pi))                  | %
Heavy-tailed metric (Kohavi 2014)    | n about 355 x s^2 per variant when skewness s > 1       | users
```
The 16 rule is Evan Miller's, the per-arm size for about 80% power at the 5% level; the exact form is standard and mine. For p = 4% and delta = 0.4 points the rule gives 38,400 against about 37,700 exact.[^277][^278] <span class="badge synthesis">Guide's synthesis</span> For false positive risk, pi is the prior chance the change has no effect and b is the type II error.

| Term | Plain meaning |
|---|---|
| Null and alternative | Null: the change does nothing. Alternative: it moves the metric. |
| Alpha, type I | Chance of calling a false win when the null is true. Set at 5%. |
| Power, type II | Chance of catching a real effect of MDE size. Set at 80%. Halve the MDE and you need four times the users. |
| MDE | Smallest effect worth detecting. Set by business value, not by what traffic allows. |
| p-value | Chance of a gap this big or bigger if the change did nothing. Not the chance the feature works.[^279] |
| Interval | Range of effects the data fits. If it spans zero, you did not detect an effect. |
| Peeking | Stopping at the first green reading. Inflates false wins. |
| SRM | Observed split differs from the designed split. Fix assignment before reading anything. |
| Novelty, primacy | Early lift fades (novelty) or early dip recovers (primacy). Run full weeks and split new from returning users. |
| Seasonality | Day-of-week and festival cycles. Run whole weeks and avoid launch weeks like Diwali sales. |
| Multiple comparisons | Many metrics or variants raise the chance that one looks significant. Pick one primary and correct the rest. |
| Network effects | Treated users affect controls. Randomise by city or time block. |

**Peeking, with numbers.** Evan Miller's simulation at a 50% conversion rate, stopping at the first 5% significant reading while checking after every observation, gave a 26.1% false-positive rate. To keep a true 5% the threshold would have to be about 2.9% after one peek and 1.0% after ten.[^277] Kohavi, describing early Optimizely's live p-values, put the real error rate near 30% against the 5% people expected. That is a spoken round figure.[^280] Fixes: a fixed horizon, or a sequential design. Miller's rule: fix a success count N, stop when treatment successes minus control successes reach about 2 x sqrt(N).[^281]

**SRM, with arithmetic.** On 1,000,000 users planned 50/50, a 502,000 to 498,000 split gives chi-squared 16 on one degree of freedom, p about 0.00006, roughly 1 in 16,000. That is my arithmetic. Kohavi said a 50.2 to 49.8 split on a million users could be a one-in-half-a-million event, which does not reproduce at those numbers, so use the calculation, not the spoken figure. Bots are the most common cause, then pipeline errors, and about 8% of Microsoft experiments had SRM in a 2018 paper.[^282][^283][^284] <span class="badge synthesis">Guide's synthesis</span>

**False positive risk: what is and is not verified.** A p below 0.05 does not mean a 5% chance the win is false. It also depends on how often ideas work. Kohavi, Deng and Vermeer (KDD 2022, Table 2) give the formula above, assume 80% power, and plug in alpha 0.025 "because only statistically significant improvements are considered successful in two-tailed t-tests". Their table: success rate 33% gives 5.9%, 20% gives 11.1%, 15% gives 15.0%, 10% gives 22.0%, and Airbnb search at 8% gives 26.4%.[^285] I reproduced the 26.4%: 0.025 x 0.92 / (0.025 x 0.92 + 0.8 x 0.08) = 0.264. With alpha 0.05 the same inputs give about 42%, which is the textbook number the Lenny research brief computed, so the two figures do not conflict, they count different things. Kohavi gave 26% aloud on the podcast.[^286]
- **Verified:** the formula, the 26.4% and its assumptions, the table values above.
- **Not verified:** the success rates themselves are company-reported and unaudited. Kohavi says about two thirds of ideas fail at Microsoft, about 85% at Bing, 92% at Airbnb search, 80 to 90% at Booking and Google Ads (others' published numbers).[^287][^288] Albert Cheng reports 30 to 50% wins in his consumer-app work.[^289]
- **Not the same number:** Miller's 26.1% (peeking) and Kohavi's 26.4% (false positive risk) are unrelated.
- The paper adds that multiple variants, repeated iteration and flexible data processing raise the risk further, and that results near the threshold are riskier than results far below it.

**Mini example (numbers invented).** A pharmacy app tests checkout with 40,000 users per arm: 4.00% against 4.24%. The gap is 0.24 points, SE 0.14, interval -0.04 to +0.52: not significant. A 10% lift on a 4% baseline needs about 38,400 per arm, a 6% lift about 1,07,000. The test was too small, not proof of no effect. For scale, Kohavi's rough figure of 200,000 users to detect a 5% change on retail conversion fits a baseline near 6% by this rule if 200,000 is the total across both arms (my arithmetic).[^290] <span class="badge synthesis">Guide's synthesis</span>

**What each source adds.**
- **IIMA** supplies the PM routine: a hypothesis with change, metric, size and reason; a counter metric chosen first; three outcomes; one variable at a time; a sample-size calculator beforehand.[^81] Its own example on p.49 declares a 14% higher completion a win with no sample size or interval. Do not copy that shortcut.[^276]
- **IIMB-CB** defines A/B testing in words and notes Spotify validates problems with experiments and ships in phases.[^291][^292] **BTC-HB** shows pilots in the likeliest-to-adopt pool, then A/B in comparable pools, and A/B on a fix before rollout.[^293][^294][^221] **XLRI** and **IIMC** say to use A/B tests to quantify features and to test a senior's idea instead of arguing.[^295][^169]
- **Kohavi** says define an OEC, change one factor at a time, and be ready to fail 80% of the time on big bets. Large redesigns bundling many changes tend to fail.[^296][^297] If p falls between 0.01 and 0.05, rerun and combine with Fisher or Stouffer methods.[^298] Kohavi, Deng, Longbotham and Xu (2014): typical wins move key metrics 0.1 to 1% once diluted to overall impact; Microsoft's average success was about one in three.[^278]
- **Aakash Gupta** (20 Nov 2025): 95% confidence, size beforehand, at least one full week and ideally two, 50/50 on a stable id, an A/A test, no peeking for the first seven days, watch novelty for two to four weeks.[^92] **Aced** gives a five-step answer: hypothesis, methodology, metrics, impact, trade-offs.[^299]
- **Lauryn Isford**: use experiments for risk mitigation and ship without one when the effect is plainly visible. **Archie Abrams**: keep long-term holdouts and revisit past winners a year or two later.[^300][^301] **Marty Cagan**: match evidence to risk, with large live tests only for high-consequence decisions.[^302]

**Where sources disagree.** Effect size: Aakash plans MDEs of "often 1 to 5%", Kohavi's paper says typical wins are 0.1 to 1% overall. For a mature product plan on the smaller figure. Novelty: Kohavi's paper calls novelty and primacy uncommon and suggests about two weeks; Aakash says monitor two to four weeks. Sample rule: Miller's 16 assumes a well-behaved metric; for heavy-tailed revenue use the skewness rule or cap values. Peeking: Miller says never stop on interim significance; Aakash's seven-day no-peek is not a valid sequential design by itself.[^303][^92]

**When not to test.** Small company: if you cannot collect the sample in about a month, ship, compare before and after, and keep a rollback.[^304] Also skip when spillover cannot be avoided, the change is irreversible, or it is cheap and obvious. Ramesh Johari warns that cultures that test everything run tests too long because wins are rewarded.[^305]

**In the interview.** The grader checks that you can write a hypothesis, size a test, name the validity checks and make a call from a table. Three minutes. Expect: "The test shows p = 0.04, do we ship?" Answer: not yet; check SRM, guardrails and whether this is the only metric tested. If the prior win rate is low, p = 0.04 is weak evidence, so rerun or replicate.

**Traps.**
- **Reading p as the chance the feature works.** It is not. Use the interval and the prior.
- **Stopping at the first green.** Fix the horizon or use a sequential design.
- **Slicing until something is significant.** Treat segments as hypotheses and correct for k.
- **A 10% jump where 1% is normal.** Twyman's law: look for a bug before dinner. See [OEC and Twyman's law](#r4-metrics-and-formulas~oec-and-twyman-s-law).
- **Underpowered test called a loss.** A wide interval means "unknown", not "no effect".

::: say
"I would fix the hypothesis, the primary metric and the sample size up front, check sample ratio before I read anything, and treat a p of 0.04 as a reason to replicate, not to ship."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.47-50: hypothesis, outcomes and A/B basics (casebook pages)
- Decode and Conquer, Lewis C. Lin, p.133-137: win-lose rule and a results-table readout (book pages)
- [evanmiller.org](https://evanmiller.org/how-not-to-run-an-ab-test.html): Evan Miller on peeking and the 16 rule (article)
- [exp-platform.com](https://exp-platform.com/abtestingintuitionbusters): Kohavi, Deng and Vermeer on p-values and false positive risk, KDD 2022 (paper)
- [exp-platform.com](https://exp-platform.com/Documents/2014%20experimentersRulesOfThumb.pdf): effect sizes and Twyman, KDD 2014 (paper)
- [lukasvermeer.nl](https://lukasvermeer.nl/publications/papers/2019/07/25/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments.html): SRM taxonomy, 2019 (paper page)
- [Lenny's Podcast, Ronny Kohavi, 00:55:47](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3347s): SRM and peeking explained by Kohavi (podcast)
- [Lenny's Podcast, Ronny Kohavi, 01:02:30](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3750s): p-values and false positive risk (podcast)
- [aakashg.com](https://aakashg.com/a-b-testing-best-practices): PM-friendly checklist, 20 Nov 2025 (article)

## CUPED

**What it is.** A way to cut the noise in an experiment by using each user's behaviour before the test. The name stands for Controlled-experiment Using Pre-Existing Data. You model the outcome on a pre-experiment covariate, subtract the predicted part, and compare adjusted means. It reduces variance without trimming outliers or biasing the estimate.[^306]

**Use it when.** You want a faster test on the same traffic, and users have history (a spend per user metric). **Skip it when.** Most users are new, so there is no pre-period. See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).

**How, step by step.**
1. Pick a covariate that predicts the outcome, usually the same metric in a pre-period.
2. Fit the slope theta of outcome on covariate.
3. Adjust each user: Y minus theta x X.
4. Compare adjusted means between arms.
5. Read the traffic multiplier and cut the run time only in whole weeks.

**Formula or scale.**
```
Adjusted outcome   | Y_i - theta x X_i
Variance after     | Var x (1 - R^2), R^2 = how well the pre-period predicts the outcome
Traffic multiplier | 1 / (1 - R^2)
```
[microsoft.com](https://microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction)

**Mini example (numbers invented).** A test of a cart-page change on spend per user needs 60,000 users per arm without CUPED. If last month's spend explains 40% of the variation (R^2 = 0.4), variance drops to 60%, so the same power needs about 36,000 per arm, a multiplier of about 1.67. Microsoft's own simulation at R^2 = 0.4 gave a median of about 1.66, about 22% more power, and on some surfaces most metrics gained 1.05x or less.[^306]

**What each source adds.**
- **Statsig** uses the seven days before each user's own exposure. **Eppo** defaults to a 30-day lookback. Gains are smaller for new users, and not every metric type supports it.[^307][^308]
- If CUPED and plain estimates disagree, check traffic imbalance (invalidates both) or tainted pre-period data (invalidates CUPED only).[^308]

**Traps.**
- **Using post-exposure data as the covariate.** It biases the result. Use only the pre-period.
- **Expecting a big gain on new users.** Little prior data means little reduction.

::: say
"To run faster on the same traffic I would try CUPED with last month's spend as the covariate. If it explains 40% of the variance, I need about 40% fewer users."
:::

**Go deeper.**
- [microsoft.com](https://microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction): Microsoft ExP, 15 Nov 2022 (article)
- [docs.statsig.com](https://docs.statsig.com/stats-engine/variance_reduction): vendor implementation (docs)

## OEC and Twyman's law

**What it is.** Two guards on experiment judgment. The overall evaluation criterion (OEC) states what you are optimising, as one metric or a weighted mix that is measurable in the test and believed to drive long-term value. Twyman's law says any figure that looks interesting or different is usually wrong, so investigate before you celebrate.[^309][^310]

**Use it when.** You set up a test, or a result looks too good. **Skip it when.** A result is small and expected. See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics) and [North Star](#r4-metrics-and-formulas~north-star).

**How, step by step.**
1. Ask what you are really optimising. Revenue alone is the wrong answer, because more ads raise revenue and hurt the experience.[^311]
2. Define the OEC to predict lifetime value causally, with countervailing metrics such as retention and time to complete a task.[^312]
3. Fix it before the test and agree it across the team.
4. When a result is far outside the norm (a normal movement is under 1%, you see 10%), hold the celebration.[^310]
5. Check validity first: sample ratio, logging, bots, outliers, then replicate.

**Mini example (numbers invented).** A quick-commerce discount test lifts revenue per user 9% but 30-day repeat falls 4%. With an OEC of orders per user over 60 days net of discount cost, the test loses. Separately, a test showing 18% more orders in one day gets a bug hunt before any dinner.

**What each source adds.**
- **Kohavi on Lenny**: Bing mapped ad load to churn and time to success, then set an OEC that trades money against experience. Airbnb's example is predicted future rating. A one-sided email credit goal produced spam. Start where teams launch often and agree one OEC. About nine in ten Twyman-flagged results had a flaw.[^89][^313][^314][^315]
- **KDD 2014 paper** (Kohavi, Deng, Longbotham, Xu): in a Microsoft Office example clicks fell 64% but revenue did not, so feature-level clicks can mislead.[^278]
- **Kohavi, Tang, Xu** (book excerpt): Bing found revenue alone a poor criterion because more ads hurt sessions per user.[^309]

**Traps.**
- **OEC equals revenue.** Add the metric that stops the cheap win.
- **Local metric optimisation.** Clicks on a button can fall while the goal is fine. Judge on the OEC.

::: say
"I would not optimise revenue alone. I would pick an OEC that predicts lifetime value, and if a result is ten times a normal movement I would look for a bug first."
:::

**Go deeper.**
- [Lenny's Podcast, Ronny Kohavi, 00:28:14](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1694s): OEC explained (podcast)
- [Lenny's Podcast, Ronny Kohavi, 01:00:51](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3651s): Twyman's law (podcast)
- [exp-platform.com](https://exp-platform.com/Documents/2014%20experimentersRulesOfThumb.pdf): rules of thumb with examples (paper)

## A/B result readout

**What it is.** A repeatable script for "here are the test results, what do you see". You read the whole table, name the biggest mover, weigh the trade, check which rows clear the bar, and decide against the stated goal. Lewis Lin shows it on a signup-flow test.[^48][^116]

**Use it when.** An interviewer hands you a results table, or you read a real test. **Skip it when.** There is no table. See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).

**How, step by step.**
1. Check validity first: sample ratio, run length, who was included.
2. Read the unit. Is each lift relative or absolute?
3. Name the largest mover and its direction.
4. Weigh the trade-off between rows.
5. Mark which rows clear 0.05, and which of them your argument leans on.
6. Say what is missing (a long-term metric, an interval, a guardrail).
7. Decide against the goal the business has now, and say what would change your mind.[^48]

**Mini example (my table, numbers invented).** A savings app adds an "invite contacts" step to signup.

| Metric | Lift | p |
|---|---|---|
| Signup completion | -9.0% | 0.01 |
| Invites sent | +6.2% | 0.03 |
| Transactions per user | +3.1% | 0.04 |
| D1 retention | +1.5% | 0.09 |
| D7 retention | +0.8% | 0.31 |
| D30 retention | n/a | n/a |

Readout: signup completion fell 9%, the biggest and a significant mover. Invites and transactions rose, so those who stay are more active. But D1 and D7 retention do not clear 0.05, so "engaged users will stay" is not shown, and D30 is missing. If the quarter's goal is user growth, do not ship; if it is depth, extend the test to D30 and check segments.

**What each source adds.**
- **D&C** frames it as an online-business interview where you pick metrics, evaluate data and decide. In its table the retention rows have p of 0.07 and 0.20 and users posting sits at exactly 0.05, so the sample answer's claim that engagement will last is not yet supported, and a stronger answer would ask for 30-day retention.[^116] Lin's gloss that results "cannot be explained by anything other than the feature" overstates what a p-value says.[^316]
- **IIMA** lists three outcomes to plan for: success, failure, and inconclusive or interesting.[^81] **Aced** gives a five-step answer: hypothesis, methodology, metrics, impact, trade-offs not visible in the data.[^299]

**In the interview.** Two to three minutes. Expect: "Why is the p-value column there?" Answer: it is the chance of a gap this large if the change did nothing, so a small value says the gap is unlikely to be noise. It is not the chance the feature works.

**Traps.**
- **Leaning on rows that fail.** Check the metric your argument needs.
- **Ignoring the biggest mover.** A double-digit drop needs a decision, not a mention.
- **Skipping the goal.** The same table ships or not depending on the quarter's aim.

::: say
"The biggest move is signup completion, down nine percent and significant. Engagement is up, but retention does not clear the bar yet, so I would ask for day 30 before trading signups for depth."
:::

**Go deeper.**
- Decode and Conquer, Lewis C. Lin, p.136-137: the full results table and commentary (book pages)
- Decode and Conquer, Lewis C. Lin, p.133: the win-lose rule (book page)
- [aced.io](https://aced.io/courses/product-sense-case-studies-questions/ab-testing): five-step A/B answer (course page, premium)

## Metric trees and RCA

**What it is.** A metric tree writes a number as exact arithmetic and keeps splitting until each node belongs to one team. It does two jobs: it sizes a feature's impact, and when a metric drops it finds the leaking term. Root cause analysis (RCA) is the investigation wrapped around it: confirm the drop is real, narrow where it sits, rank causes, test them, then fix.[^53][^141][^317]

**Use it when.** A metric fell or rose and you must say why, or you must size an impact. **Skip it when.** The prompt is a one-line "how many" (use [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit)). If the cause is a process, add [Five Whys](#r4-metrics-and-formulas~five-whys).

**How, step by step.**
1. **Restate the metric** with unit, window and denominator. Ask how long, how sudden, how reliable the data is.[^318]
2. **Check measurement first.** Has the definition changed, does the event still fire, is a pipeline late? A renamed event once cut "homepage visitors" from 1 million to 200,000 on paper.[^317][^319][^96]
3. **Scope the blast radius** by time, geography, platform, segment and recent changes. Sudden points to a release, bug or outage; gradual points to the market. See [RCA scoping checklist](#r4-metrics-and-formulas~rca-scoping-checklist).[^320]
4. **Split the metric.** Composite with a clean identity: build the tree (revenue = users x conversion x order value; orders = traffic x conversion; GMV = buyers x frequency x AOV). Atomic (an open rate, a login success): cut by segment and walk the funnel.[^141]
5. **Sweep causes** in a MECE list: data issue, external (rivals, regulation, season, events), internal (release, pricing, ops, marketing), acquisition mix. State your order and why. Share the whole list before ranking it.
6. **Test each hypothesis** with the data that would confirm or kill it. Find the smallest, worst-hit group and talk to them.[^96][^321]
7. **Conclude.** Name the cause, the metric to watch, the fix and how you will verify it. Add mitigation: roll back or hotfix, tell affected users, add QA and an anomaly alert.[^322][^323]

**Mix or rate.** Before you hunt a cause, test whether segment rates changed or only their mix. A site converts Android at 2% and iOS at 4%. Overall conversion drops from 3.0% (50/50 traffic) to 2.6% (70% Android). Neither rate moved. The cause is a traffic mix shift, so the fix sits in acquisition, not checkout. Aggregate rate = sum of (segment share x segment rate). <span class="badge synthesis">Guide's synthesis</span>

**Mini example (numbers invented).** Orders on a Tier 2 grocery app fall 12% week on week. Revenue = active users x orders per user x AOV. Actives are flat, AOV is flat, orders per user fell. Cut by city: one pin-code cluster accounts for most of it, and a rider payout change went live there on Monday. Hypothesis: fewer riders accept orders in that cluster, so fill rate fell. Test: acceptance rate by cluster before and after. Fix: restore the payout, watch acceptance daily.

**What each source adds.**
- **BTC-HB** gives four steps: clarify, external, internal journey, conclude with recommendations even if not asked. Its external checklist: outage when the trend is not gradual, regulation, new entrants, social sentiment.[^42][^97] A winning answer named the sudden-or-gradual question and the platform cut at the start.[^68] A 40% dip in one phone category traced to the old-phone exchange step on the product page.[^142]
- **IIMB-CB** adds verify the metric, demographic affected, recent internal changes, journey as input, process, output, then drill with 5 Whys or a fishbone and prioritise fixes by impact and effort.[^317][^324]
- **IIMA** names the blast radius (period, geography, user segment), then internal journey, releases, offering changes and qualitative signals, then external. It lists five habits: think aloud without naming the framework, state assumptions, collaborate, tie to the product stage, end with a next step.[^325][^326] Its transcripts check tracking events and last year's seasonality.[^127][^322]
- **XLRI** scopes on geography, time, metric quality, platform and recent changes, and gives full internal and external lists.[^243][^319][^327] **IIMC** warns interviewer pushback often means you are fishing with broad questions instead of forming hypotheses.[^328][^329]
- **Aced** sizes the answer at 25 minutes and names four hypothesis sources: a bug, a product change with side effects, an operational change, an external event. Isolate by variables that correlate with the drop (one example: 90% of affected users on one phone model).[^330]
- **Lewis Lin's TROPIC** (5 Feb 2026): Time, Region, Other features, Platform, Industry, Cannibalisation, starting with the likeliest.[^331]
- **Interview Query** (7 Apr 2026): validate the data, scope, align the timeline with releases and events, trace upstream inputs, group and rank hypotheses. Mistakes it names: hypotheses before validating data, unstructured lists, stopping at the top-line metric.[^332]
- **Mixpanel** says a metric tree prevents the black-box effect: a EUR 2 voucher raised booking conversion while wiping out ride profit.[^174]
- **Lenny guests**: growth accounting splits a change in actives into new, resurrected and churned (Naomi Gleit); stacking assumptions makes a growth model fragile (Dan Hockenmaier); data shows where a problem is, design is the treatment (Julie Zhuo).[^21][^333][^334]

**Where sources disagree.** Order of attack. BTC Handbook 2024 p.23[^42], IIMB Sigma casebook p.41[^320] and XLRI casebook p.217[^319] put external factors first; IIMA PrepBook p.215[^325] and XLRI's own worked case on p.52 go internal first; BTC Handbook 2024 p.134[^69] says do the metric breakdown first and raise external causes late; Interview Query starts with data validity. Resolve by metric type and shape: composite means validate the data, then tree; atomic means data check, then external, then journey. A sudden, product-specific drop goes internal first; a gradual or market-wide drop goes external first. An interviewer on XLRI casebook p.150[^335] stopped a candidate who explored external causes while believing the cause was internal.[^69][^335]

**In the interview.** The grader checks that you verify before you hypothesise, split with logic and finish with a fix. Spend 15 to 25 minutes in a full round, 5 minutes in a screen. Expect: "You said it is a mix shift, how do you prove it?" Answer: hold segment rates at last month's values and recompute the aggregate with this month's mix; if it matches, mix explains it.

**Traps.**
- **Tree terms that overlap.** Shares double count. Use identities.
- **Stopping at a node nobody owns.** Keep splitting until one team can act.
- **Fishing.** Asking broad questions to extract the answer reads as no hypothesis. Offer one per question.
- **Hypotheses before data check.** A broken event looks like a business crash.
- **A fix with no verification.** Name the metric and the date you will re-read it.

::: say
"Revenue is users times conversion times order value. Users and order value are flat, so conversion is the leak. Before that I would check the event still fires, then cut conversion by platform and new versus returning."
:::

**Go deeper.**
- ISB BTC Handbook 2024, p.23-24: the four RCA steps (handbook pages)
- IIMB One Stop ConceptBook, p.51-52: the clarify-to-fix framework (casebook pages)
- IIMA ProdMan PrepBook 2025-26, p.215-216: the checklist and five habits (casebook pages)
- XLRI Prometheus PM Casebook 2025, p.50; XLRI Prometheus PM Casebook 2025, p.217: scoping axes and internal and external lists (casebook pages)
- ISB BTC Handbook 2024, p.134-137: a reviewer critique and an L1 to L4 answer that converted (handbook pages)
- [interviewquery.com](https://interviewquery.com/p/metrics-drop-data-science-interview): cleanest order of operations (article)
- [lewis-lin.com](https://lewis-lin.com/posts/tropic-product-metrics-framework): TROPIC checklist for a DAU drop (article)

## Five Whys

**What it is.** Ask "why" of each answer until you reach a cause someone can act on. Five is a guide, not a rule. It comes from Six Sigma and Lean.[^336]

**Use it when.** The cause sits in a process or a customer workflow, or you need opening questions in a design or RCA round. **Skip it when.** Causes are interconnected or data already shows the cut. Use [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).[^337]

**How, step by step.**
1. State the problem as a fact with a number.
2. Ask why. Answer from evidence, not belief.
3. Repeat on each answer until the answer is a decision or process that someone owns.
4. Read the chain backwards with "therefore" to check each link holds.
5. Branch when a why has two answers. In practice it is a small tree.
6. Verify the root with data, then fix the root and add a guard so it cannot recur.

**Mini example (invented).** Repeat orders in a Tier 2 city fell. Why? More deliveries ran late. Why? Riders rejected orders from the far cluster. Why? Payout per order did not cover the distance. Why? The city's payout table was copied from a metro. Why? No one owns a payout review by city tier. The root is ownership, not riders.

**What each source adds.**
- **D&C** (Lewis Lin) uses it for pains users never state: a production line stops every third Sunday, the whys run through cleaning and a cheap foil cover to an approval stuck in procurement. The cause is a process, not the machine. It suits processes and existing workflows.[^337]
- **IIMC** shows a falling MAU chain that ends at a feature released too early, and warns that over-reliance narrows the view and misses interconnected causes. Pair it with metrics. It also says to use it for the first clarifying questions.[^336]
- **IIMB-CB** pairs it with a fishbone in the top-down step of an RCA.[^324] **XLRI** uses it inside a teardown with JTBD.[^83]

**Traps.**
- **Stopping at a person.** "Engineer error" is not a root. Ask why the system allowed it.
- **One chain only.** Real incidents have several causes. Branch.
- **Answers from belief.** Each why needs a number or an artefact.

::: say
"I will ask why until we hit something a team can change. If a why has two answers, I will follow both and check each with data."
:::

**Go deeper.**
- IIMC PM Casebook 2023-24, p.18: the page with the example and its limit (casebook page)
- Decode and Conquer, Lewis C. Lin, p.83: Lin's table (book page)
- XLRI Prometheus PM Casebook 2025, p.90: use inside a teardown (casebook page)

## RCA scoping checklist

**What it is.** The clarifying questions to ask before you form any hypothesis. They shrink the problem by time, place, people and measurement, so your first hypothesis is aimed. XLRI gives the most complete list.[^243][^338][^319]

**Use it when.** A metric moved and the prompt is one line. **Skip it when.** The prompt is already scoped. Next step: [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).

**How, step by step.** Pick four or five that fit. Each question should rule something in or out.

| Axis | Ask | Rules in or out |
|---|---|---|
| Problem statement | What jumps out? What is the immediate impact? | Misread prompts |
| Width | All users or a segment? Which devices and OS? | Platform bugs |
| Speed | Overnight or gradual? Since when? | Release or outage (sudden), market (gradual) |
| Place | Which geography, region, channel? | Local events, partner issues |
| Time pattern | Time of day, day of week, season? | Seasonality, events such as an IPL final |
| Metric quality | Did the definition or tracking change? | Fake drops |
| Platform and changes | Any deployment, pricing or campaign change? | Internal cause |
| Competitors | Only us, or rivals too? Which product type or service line? | Industry-wide against company-specific |

XLRI Prometheus PM Casebook 2025, p.50; XLRI Prometheus PM Casebook 2025, p.217; IIMB One Stop ConceptBook, p.51

**Mini example (invented).** "Ride requests on a bike taxi app fell 15%." Ask: all cities or one? Hyderabad only. Overnight? Yes, Tuesday. Did the metric change? No. Any release? Yes, a new fare screen on Android. Four questions, one hypothesis: the Android fare screen.

**What each source adds.**
- **XLRI** scopes on geography, time, metric quality, platform and recent changes, and starter questions: how long, only this product or rivals too, which service line, product type, region, channel.[^243][^101]
- **IIMA** calls it the blast radius: time period (sudden or gradual, seasonality, start date), geography, user segment (new or existing, Android or iOS), after checking calculation and data pipelines.[^325]
- **BTC-HB** asks how long, whether the data is reliable and the cuts by geography and platform; also whether it is industry-wide or company-specific.[^42]
- **SWPM S7** orders it: measurement and instrumentation first, then segment, then external events on a timeline, then the smallest, worst-hit group.[^96]

**Traps.**
- **A question dump.** Ten questions with no purpose read as fishing. IIMC comments say interviewer pushback often signals this.[^328][^329] Say why you ask each.
- **Skipping metric quality.** A tracking bug looks like a crash.

::: say
"Before I guess, three questions: is it all users or a segment, did it start overnight or slide, and did the metric definition or tracking change?"
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.50: scoping axes and starter questions (casebook page)
- XLRI Prometheus PM Casebook 2025, p.217: the full internal and external lists (casebook page)
- XLRI Prometheus PM Casebook 2025, p.150: an interviewer stopping a candidate on RCA order (casebook page)

## Problem analysis variables

**What it is.** A cheat-sheet list of variable groups to scan when you analyse any product problem: market and ecosystem, partners, internal, competition, customers. It widens your scoping so you do not miss a whole group.[^339]

**Use it when.** A case is open-ended and you need to scope what matters. **Skip it when.** The prompt is already scoped. Pair with the [RCA scoping checklist](#r4-metrics-and-formulas~rca-scoping-checklist) and [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca).

**How, step by step.**
1. Market and ecosystem: market size (TAM, SAM, SOM), social and political factors, regulation and compliance.
2. Partners: what change they must make, and what happens at scale.
3. Competition: sustainable advantage, complexity, referenceability, differentiators.
4. Customers: buyer and user, customer value, trust and confidence, total cost of ownership, impact on their existing experience.
5. Internal: vision fit, short- and long-term goals, budget and ROI, stakeholders, go-to-market, data, integrations, KPIs for success.
6. Weigh the variables and pick the top few.

IIMB One Stop ConceptBook, p.87

**Mini example (invented).** A Tier 2 pharmacy chain asks about adding teleconsults. Market: rural reach and the telemedicine rules. Partners: doctors, who must change their schedules. Competition: Tata 1mg and Practo. Customers: patients who trust the local chemist. Internal: budget, data, integration with billing. The top two variables: customer trust and doctor supply.

**What the source adds.** The same cheat sheet gives a ten-step problem-solving flow: understand and review problems, identify top variables, weigh variables, assumptions and constraints, break down and prioritise, validate the solution, plan with timelines, right-size the MVP, define success metrics, iterate. It is read from an image page, so the wording above follows the printed layout.[^339]

**Traps.**
- **Reading the whole list aloud.** Name the groups, pick the top two or three.
- **Skipping partners.** Many Indian products depend on a partner who cannot change fast.

::: say
"Let me scan market, partners, competition, customers and internal factors, and pick the two that decide this."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.87: the cheat sheet page, with B2B growth phases and balanced roadmaps (casebook page)

## Estimation toolkit

**What it is.** A way to produce a defensible number with no data. The interviewer grades the structure and the assumptions, not the answer. BTC-HB ranks structured thinking, logic, comfort with numbers and communication as critical, assumptions and presence of mind as important, sanity checks and common sense as the rest.[^340][^341][^342]

**Use it when.** The prompt says "how many", "how much" or "size the market". **Skip it when.** Data exists. Ask for it. See [Estimation patterns](#r4-metrics-and-formulas~estimation-patterns) for reusable skeletons and the Estimation answer card in module r7 for delivery.

**How, step by step.**
1. **Clarify** word by word: what counts, which place, which period, which unit (people or households, per day or per year). Scoping is optional when the prompt is clear.[^343][^341][^327]
2. **Pick the route** and say it: top-down, bottom-up, or demand side versus supply side. Get the interviewer's nod before any maths. Offer a 30-second pause to think.[^344][^345]
3. **Write the equation** from the big picture down, with MECE factors.
4. **State each assumption with a reason**, in round numbers.[^346][^347]
5. **Compute one step at a time**, units beside each number, working on the board.[^348]
6. **Sense-check** against a second route or a known figure. Then spend one or two minutes critiquing your own estimate: the weakest guess and which way it errs.[^349][^350]
7. **Say the so-what.** A load estimate leads to a lite app for Tier 2 users on weak networks.[^351]

**Two routes, defined.** Top-down starts from a whole population and filters down (population, urban share, income, age, then adoption and price). Bottom-up takes one observed unit, a clinic, a store, a user, and scales it by the count of units. The words clash across sources: IGotAnOffer uses top-down for an issue tree from the target, Airtribe for market sizing. Define the word when you use it.[^342][^352][^353]

**Formula or scale.**
```
Top-down            | population x segment share x eligible share x adoption x frequency x price
Bottom-up           | units per outlet or user x number of outlets or users x price
Replacement + growth| market = demand to replace old + demand from growth
Weighted average    | sum over tiers of (tier share x tier average)
Capacity needed     | (peak demand per hour / throughput per unit per hour) x (1 + buffer)
Flow x dwell        | spaces needed = arrivals per hour x hours each stays
Queries per second  | users x actions per user per week / 604,800
Subscribers needed  | target ARR / (monthly price x 12)
Growth              | CAGR = (end / start)^(1/years) - 1; CMGR the same with months
Doubling time       | about 72 / growth rate in percent
```
XLRI Prometheus PM Casebook 2025, p.218; IIMB Sigma PM Casebook 2025-26, p.97; IIMC PM Casebook 2023-24, p.75; Decode and Conquer, Lewis C. Lin, p.115; [Lenny's Podcast, Rahul Vohra, 01:08:27](https://www.youtube.com/watch?v=0igjSRZyX-w&t=4107s); [a16z.com](https://a16z.com/16-startup-metrics): The 72 rule is general knowledge, not from a book. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

**Unit and arithmetic hygiene.**
- **Powers of ten.** 1 lakh = 10^5; 10 lakh = 1 million = 10^6; 1 crore = 10^7; 100 crore = 1 billion = 10^9. Write the exponent, then convert back at the end.[^341]
- **Units must cancel.** Write the unit beside every number and check what is left at the end. Households times persons per household gives people.
- **Count is not rate.** XLRI's WhatsApp example adds user counts by age group (150, 100, 50 and 12 million) and calls the 312 million total messages sent. It is users. A messages-per-user step is missing.[^354]
- **The label must match the multiplier.** XLRI's Google queries example says the active segment makes five searches a day, then multiplies by three. The 11.7 billion total follows the arithmetic, not the label.[^355]
- **Re-add every table.** XLRI's McDonald's example prints weekend peak revenue as 108,000 for 900 customers at Rs 180. That is 162,000. The corrected weekend total is 248,400 and the weekly average about Rs 1,73,800, not 1,58,400.[^356]
- **Formula against the last line.** In IIMA's server-load answer the stated formula includes a 50% share but the final line multiplies without it, so the result is about double. Also 1 Mbps is about 450 MB an hour (3,600 megabits over 8).[^357]
- **One anchor set per answer.** Pick one India population and urban share, say it, and keep it.
- **Round early, keep two digits.** Round assumptions, not results of multiplications.

| Source | India population | Urban share | Other anchors |
|---|---|---|---|
| IIMA | 1.4 billion | 40% | area 3.3 million sq km, 4 per household, age 0-20 40%, 60+ 10%, income low 50 / middle 30 / upper middle 15 / high 5[^358] |
| XLRI | 141 crore | n/a | area 3 million sq km, literacy 80%, life expectancy 70[^359] |
| IIMB-CB | 1,412,000,000 (2021 est.) | 30% | literacy 74%, mobile 120 crore, smartphone 75 crore, internet users 65 crore[^360] |
| FMS | 1.4 billion (2024) | 35% | used in a filter-funnel answer[^361] |
| IIMB-S datasheet | 1.4 billion | n/a | internet users 800 million at 55% penetration, smartphone 70%, undated[^106] |

The IIMB-S datasheet does not add up: 55% of 1.4 billion is 770 million, and its urban 400 million plus rural 450 million is 850 million, not 800. Pick one set, say it aloud, move on.

**Mini example (numbers invented).** Adults in India with a long-term condition. Top-down: 140 crore x 60% aged 21 and above = 84 crore adults. Assume 15% have a long-term condition: 12.6 crore (an assumption, not data). Bottom-up check: a town clinic sees 40 patients a day, 15 of them chronic; with 1 lakh such clinics that is 15 lakh chronic visits a day. To compare, convert the top-down figure: if each patient visits once a month, 12.6 crore patients give 42 lakh visits a day. The clinics cover about a third. Reconcile: many patients visit hospitals or pharmacies, or the clinic count is low. Say which you believe and why.

**What each source adds.**
- **BTC-HB** gives ten steps in three groups (define and confirm; build the equation; assumptions then plug in), and says break-even style estimates start from costs split fixed and variable.[^362][^160]
- **D&C** (Lewis Lin): confirm number or process, give a short overview first, multiply as you go, write the working, take a pause. When told the true value, name the likely cause of the gap and the fix. A candidate who overshot a store's revenue said he overestimated customers per hour and should have shaved 20 to 30 percent.[^344][^363] For durable goods with a two-year contract, about half of owners buy each year.[^364]
- **IIMA** lists seven tips: clarify, ask scope and definitions, look from supply and demand and take the more reliable side, use whole numbers, segment, keep neat working, triangulate.[^346] It prefers demand-side for a media estimate because capacity is not the limit.[^365]
- **XLRI** says segment by the cut that changes the answer most, and weight weekdays and weekends 5 and 2 in a time-slot estimate.[^341][^366] **IIMC** says discuss the approach first and keep a top-down figure ready if asked for the exact number.[^367][^368]
- **IIMB-S** adds its own habits: clarify scope (one city, Android only), segment by usage or city tier, add a 10% buffer for spares, and size for the peak hour.[^369][^239]
- **FMS** calls the filtered head count the TAM and head count times price the market size.[^370]
- **IGotAnOffer** (updated 4 Aug 2026) names the usual mistakes: calculating before the interviewer agrees the approach, silence, waiting to be judged, and unrounded assumptions.[^352]
- **Rahul Vohra** gives a sanity check: $100 million of ARR needs about 300,000 subscribers at $30 a month.[^151]

**Where sources disagree.** Urban share (30, 35, 40%), India's area (3.3 or 3 million sq km), and what TAM means (head count in FMS, revenue in most strategy usage). Say which you use. D&C's world and US figures are from 2013, so use its method, not its numbers.

**In the interview.** The grader checks structure, stated assumptions, comfort with numbers and a sanity check. Five to eight minutes. Expect: "Your answer is 3 times the real figure, why?" Answer: name the biggest assumption, say which way it errs and what you would change.

**Traps.**
- **Households with people.** Convert with persons per household.
- **A made-up number with no reason.** Give a reason or a benchmark.
- **Silent arithmetic.** Say each step so errors surface early.
- **Different anchors in one answer.** Keep one set.

::: say
"I will size this top-down from adults, filter to those with the condition, and check it bottom-up from clinic visits. If the two differ by more than 2x I will say which assumption I trust less."
:::

**Go deeper.**
- ISB BTC Handbook 2024, p.20-21: the grading rubric and ten steps (handbook pages)
- Decode and Conquer, Lewis C. Lin, p.109-119: definitions and five worked answers with commentary (book pages)
- IIMA ProdMan PrepBook 2025-26, p.186-188: tips and reference data (casebook pages)
- XLRI Prometheus PM Casebook 2025, p.54-55: scoping, segmentation and reference numbers (casebook pages)
- IIMB One Stop ConceptBook, p.40-44: process and a worked estimate (casebook pages)
- [igotanoffer.com](https://igotanoffer.com/blogs/product-manager/estimation-interview-questions): steps and mistakes (article)

## Estimation patterns

**What it is.** Reusable skeletons that cover most sizing questions. Pick the one that matches the prompt, fill it with round assumptions, then check units. FMS gives five, IIMA gives three segmentation shapes, and the other books add replacement and capacity.[^371][^372]

**Use it when.** You get a new "how many" and do not know where to start. **Skip it when.** The prompt needs a custom tree. See [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit) for method and unit hygiene.

**How, step by step.** Match the prompt to a row, write the shape, state each factor with a reason.

| Pattern | Shape | Use for |
|---|---|---|
| Filter funnel | population, urban or rural, affordability, age, gender, then x price[^370] | market size of a product |
| Packing | container volume x packing efficiency / item volume[^373] | how many fit in a space |
| Capacity per hour | units per hour x hours open[^374] | throughput, departures, consults |
| Market share | annual sales x share assumption[^375] | a brand's units |
| People per unit | people served / people per unit[^376] | ATMs, clinics |
| Usage tiers | heavy, medium, light shares x average per tier[^377][^378] | messages, orders |
| Penetration chain | population x smartphone share x app share x active share[^357] | users of an app |
| Grid | age band x gender x each filter, with a reason per drop[^379] | niche audiences |
| Replacement plus growth | demand to replace old + demand from growth[^327][^364] | durable goods |
| Peak capacity | (peak demand per hour / throughput per unit) x (1 + buffer)[^369] | drivers, doctors, servers |
| Flow x dwell | arrivals per hour x hours each stays[^368] | parking, beds, queues |

**Mini examples (all numbers invented).**
- **Filter funnel.** Home glucose meters: 140 crore x 70% adults = 98 crore; x 8% diabetic = 7.8 crore; x 20% who self-test = 1.6 crore; x Rs 1,200 = about Rs 1,900 crore.
- **Packing.** A van with 3 m^3 of cargo space, a 1.5-litre bottle with carton at 0.0015 m^3, 70% packing: 3 / 0.0015 x 0.7 = 1,400 bottles.
- **Usage tiers.** Heavy 50% send 60 chats a day, medium 30% send 30, light 20% send 5: 30 + 9 + 1 = 40 chats per user per day. Then multiply by users.
- **Replacement plus growth.** Smartphones in use 75 crore, replaced every 3 years: 25 crore a year, plus 3 crore from growth: 28 crore.
- **Peak capacity.** A Tier 2 hospital OPD sees 200 arrivals an hour at peak and each doctor sees 5 an hour: 200 / 5 = 40 doctors, plus a 10% buffer = 44.

**What each source adds.**
- **IIMA** says choose demand or supply side and take the simpler, more reliable one, and check in with the interviewer in the middle of a long computation.[^346][^378] CPM over 1,000 gives revenue per ad view.[^365]
- **XLRI** adds a time-slot method: capacity x occupancy x hours x average bill, weighting weekdays and weekends 5 and 2.[^356] Check its arithmetic before you borrow it (see the toolkit card).
- **D&C** works a capacity answer at the peak (demand against capacity) and a queries-per-second answer from weekly actions.[^380][^381]

**Traps.**
- **Filter on a filter without a reason.** Each cut needs a stated why.
- **TAM confusion.** FMS calls the head count the TAM and head count x price the market size. Say which you mean.[^370]

::: say
"This looks like a filter funnel: adults, then those with the condition, then those who would pay. I will state a reason for each filter and cross-check with a bottom-up from clinics."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.127-134: the five FMS pattern cases (casebook pages)
- IIMA ProdMan PrepBook 2025-26, p.219-225: usage-tier, penetration and grid cases (casebook pages)
- Decode and Conquer, Lewis C. Lin, p.113-119: five worked answers with commentary (book pages)

## Metric picks by product

**What it is.** A quick table of defensible north stars, inputs, guardrails and traps by product type, so you can pick fast and defend. The picks are my synthesis, anchored on the chips. Books and practitioners print other valid picks. <span class="badge synthesis">Guide's synthesis</span>

**Use it when.** An interviewer says "what metrics for X" or "what is the north star". **Skip it when.** You have not yet stated the goal. Goal first, then metric. See [North Star](#r4-metrics-and-formulas~north-star) and [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics).

**How, step by step.**
1. State the goal and the product stage. The IIMB-S Gmail answer chose engagement and retention as the goal and gave a reason for each goal it dropped.[^11]
2. Pick one north star that expresses user value and can rise for a year without hurting the business.
3. List two or three inputs a team can move.
4. Name one counter metric or guardrail.
5. Say the trap: how this pick could be gamed.
6. If the audience is investors (an IPO prompt), choose metrics with an investor reason each.[^242]

| Product | North star | Three inputs | Guardrail | Typical trap |
|---|---|---|---|---|
| Marketplace (rides, services) | Completed trips per week | Demand liquidity, supply hours, match time | Cancellation rate | GMV via subsidy |
| Fintech payments | Successful transactions per user per month | Payment success rate, activation, active users | Fraud and chargeback rate | Success rate that excludes user failures |
| Subscription video (OTT) | Weekly watch hours per subscriber | Activation in 24 hours, completion rate, renewal | Churn, buffering rate | Hours bought by autoplay |
| B2B SaaS | Weekly active teams doing the core task | Activation rate, seats added, NRR | Logo churn | NRR from a few large accounts |
| Quick commerce | Orders per weekly active user | Fill rate, on-time %, conversion | Contribution margin per order | AOV from padded baskets |
| Food delivery | On-time orders per active user | Prep time p95, batching, order accuracy | Complaints, food-safety issues | Discounts that hide negative contribution |
| Travel marketplace | Trips completed per month | Search-to-book conversion, refund turnaround | Cancellation, fraud, fake reviews | Bookings later refunded |
| Telehealth or pharmacy | Completed consults with follow-up done | Booking completion, consult completion, refill adherence | Clinical escalation, complaints | Completion counted on started, not booked |
| Edtech | Learners finishing a module per week | Activation, D7 retention, completion | Refund rate, NPS | Time on app, not learning |
| Dev tools | Weekly active teams running a core workflow | Activation (first build), time to value, seats added | NRR quality, support load | Stars and sign-ups |
| AI assistant | Cases resolved correctly | Eval pass rate, acceptance, p95 latency | Hallucination, safety misses | Accuracy on skewed classes |
| Social | Messages or posts per active user | Activation, days active in 30, D30 retention | Reports, uninstalls | DAU from notifications |

XLRI Prometheus PM Casebook 2025, p.77; XLRI Prometheus PM Casebook 2025, p.97; XLRI Prometheus PM Casebook 2025, p.106; IIMA ProdMan PrepBook 2025-26, p.46; IIMA ProdMan PrepBook 2025-26, p.141; IIMA ProdMan PrepBook 2025-26, p.145; IIMA ProdMan PrepBook 2025-26, p.153; IIMA ProdMan PrepBook 2025-26, p.157; IIMA ProdMan PrepBook 2025-26, p.162; IIMA ProdMan PrepBook 2025-26, p.167; IIMA ProdMan PrepBook 2025-26, p.171; IIMA ProdMan PrepBook 2025-26, p.178; IIMA ProdMan PrepBook 2025-26, p.182; FMS ProdSoc Product Casebook 2025-26, p.144

**Mini example (numbers invented).** A Tier 2 teleconsult app. North star: completed consults with a follow-up inside 14 days, per week. Inputs: booking completion (82%), consult completion (92% of started), refill on time (60%). Guardrail: clinical escalation rate and complaints. Trap: counting consults completed on started calls, which lets booking drop-off hide.

**What each source adds.**
- **XLRI** prints good picks: music app time spent listening, home-stay nights booked, ride app rides per week, storage app files saved, fitness tracker steps. It sets weaker picks beside the better ones.[^54] **IIMC** prints content apps time spent per user, dating matches per week, job portal shortlists created.[^55]
- **IIMB-CB** gives dashboard KPI families: customer, product quality, engagement, business, and says to derive metrics from the objective.[^382][^168]
- **IIMB-S** lists sample picks for a cooking app, a sports app and a pet-care app, and says its list is indicative.[^36][^57][^56][^58] **BTC-HB** names practice prompts: YouTube Shorts, two-wheeler rides on Ola, Memories on Google Photos.[^383]
- **IIMA** lists how a PM herself is judged: monthly revenue, on-time delivery, product quality, customer count growth, stickiness, retention, satisfaction. Use it for "how would your performance be measured".[^140]
- **Lenny guests** name company picks: Duolingo current user retention rate (streaks as the lever), Etsy gross merchandise sales, Facebook friends added within a window, Netflix monthly cancel rate, Superhuman the share who would be very disappointed.[^75][^61][^74][^384][^191]
- **Amplitude** (15 Aug 2024) cites Spotify time spent listening, Airbnb nights booked, Amazon purchases per month, Uber rides per week.[^52] **Aakash Gupta** gives active-user definitions: Uber completes a ride, Instagram views three or more posts, Affirm views a merchant or loan.[^119]
- **Lenny's newsletter** says many marketplaces use bookings (completed transactions per period) as the north star because it strips out price effects.[^193]

**Where sources disagree.** The same company gets different picks across books (see [North Star](#r4-metrics-and-formulas~north-star)). Defend the pick, do not memorise it. Test any pick with the [Vanity metric test](#r4-metrics-and-formulas~vanity-metric-test).

**In the interview.** The grader checks goal first, then one north star, inputs, a guardrail and a trap. Two to three minutes. Expect: "North star is up 15%, retention is flat, what now?" Answer: the star is probably driven by a non-durable input such as promotions; check cohort retention and cut the star by acquisition source.

**Traps.**
- **A metric with no user value.** Time on app for a productivity tool. Count tasks done.
- **No guardrail.** Every north star can be gamed. Name the cheap way to win and block it.
- **Copying a company pick.** Defend it for this product and stage.

::: say
"For a quick commerce app my north star is orders per weekly active user. I would keep contribution margin per order as the guardrail, because the cheap way to win is discounting."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.77: examples and weaker-versus-better pairs (casebook page)
- IIMB Sigma PM Casebook 2025-26, p.113-114: goal-first selection and investor-lens metrics (casebook pages)
- IIMB One Stop ConceptBook, p.58-59: KPI families and dashboard prompts (casebook pages)
- IIMA ProdMan PrepBook 2025-26, p.131; IIMA ProdMan PrepBook 2025-26, p.141; IIMA ProdMan PrepBook 2025-26, p.145; IIMA ProdMan PrepBook 2025-26, p.153; IIMA ProdMan PrepBook 2025-26, p.157: sector "Key PM Metrics" pages (casebook pages)
- [amplitude.com](https://amplitude.com/blog/good-bad-north-star-metric): company picks and anti-examples (article)
- [Lenny's Podcast, Jackson Shuttleworth, 00:36:15](https://www.youtube.com/watch?v=_CCwoQZH5hI&t=2175s): how Duolingo chose its metric (podcast)

## CXO dashboard

**What it is.** A one-screen set of five to seven metrics for an executive, chosen so one glance shows how the business is doing. Clarity beats clutter.[^385]

**Use it when.** The prompt says "design a dashboard for the CEO or CPO". **Skip it when.** The prompt asks for one metric. Use [Metric picks by product](#r4-metrics-and-formulas~metric-picks-by-product).

**How, step by step.**
1. Ask what the company sells and how it makes money, why the CXO looks at the dashboard and how often.[^386]
2. Bucket metrics MECE: revenue, engagement, retention, satisfaction. Keep the buckets that matter for this CXO.[^385]
3. Pick one representative metric per bucket.
4. Add a date-range control and trend lines. Daily for a fast subscription product.[^386]
5. Add thresholds that trigger an action, and a counter metric.
6. Stop at seven.

**Mini example (invented).** CEO of a Tier 2 teleconsult platform, viewed daily. Revenue: completed consults per day. Growth: new patients per day. Retention: follow-up within 14 days. Satisfaction: complaint rate. Cost: cost per consult. Safety: clinical escalation rate. Each tile shows a seven-day trend and a red line.

**What each source adds.**
- **BTC-HB** records a Grammarly CEO dashboard answer: top tile is new subscribers per day because revenue comes from subscriptions, then a subscriber time chart, sign-ups, average and cohort conversion.[^386]
- **IIMB-CB** groups dashboard KPIs into customer, product quality, engagement and business families, with prompts for an Uber health dashboard and a Flipkart cart page.[^382]
- **FMS** reports interviewers asking for the top five metrics of a marketplace CPO or a new fintech app.[^133] **IIMB-S** shows ten investor metrics, each with a reason.[^242]
- **Google SUPER** suits business products: system health, sentiment, productivity, engagement, revenue.[^30]

**Traps.**
- **Twenty tiles.** An executive reads none. Cap at seven.
- **No reason per metric.** Say why each tile earns its place.
- **All lagging metrics.** Add one input metric so the CXO can act.

::: say
"I would ask how the company makes money and how often the CXO looks. Then one metric per bucket: revenue, engagement, retention, satisfaction. Six tiles, each with a threshold."
:::

**Go deeper.**
- XLRI Prometheus PM Casebook 2025, p.220: the MECE bucket rule (casebook page)
- ISB BTC Handbook 2024, p.78: the Grammarly CEO dashboard answer (handbook page)
- IIMB One Stop ConceptBook, p.58-59: KPI families and prompts (casebook pages)

::: recall
Q: How many AARRR stages do the sources use, and where do they differ?
A: The casebooks use five (Referral before Revenue), D&C uses four (AARM, no Referral), XLRI uses seven (adds Awareness and Engagement), and Lean Analytics puts Revenue before Referral. Say which you use.[^16][^17][^14]
Q: Who created HEART and what process comes with it?
A: Kerry Rodden, Hilary Hutchinson and Xin Fu at Google (CHI 2010). Goals, then Signals with a data source, then Metrics; use three or four letters and normalise counts.[^25][^26]
Q: What are the four GAME steps and what does Evaluate cover?
A: Goals, Actions, Metrics, Evaluate. Evaluate names the limits and trade-offs of your metrics; class adds a decision rule fixed before you look.[^38][^43]
Q: Name the tests a north star must pass.
A: It reflects customer value and strategy, is measurable and clear, and is an outcome fed by three to five inputs, not a lever. If it rose for a year and the business did not improve, it was wrong.[^55][^52][^43]
Q: What is the difference between classic (N-day) and unbounded retention?
A: Classic counts users active on exactly day N; unbounded counts users active on day N or any later day. One game showed 43% classic against 59% unbounded on day 1.[^122]
Q: How do you check that an activation event is the right one?
A: Users who hit it should retain at least twice as well as users who do not, and an experiment that pushes users to it should raise retention, not only the event.[^109][^72]
Q: How do you compute CAC payback and the LTV to CAC ratio?
A: Payback is CAC over monthly gross margin per customer; the ratio is LTV over CAC, with 3 as the usual floor. XLRI instead uses LTV minus CAC as an absolute profit.[^155][^146][^156]
Q: Why is IIMA's brand lift example misleading and what is the fix?
A: It compares a control group before with an exposed group after. Lift is the exposed change minus the control change (difference in differences).[^177]
Q: What is the PMF survey score and what threshold is quoted?
A: The share of recent, repeat users who say they would be very disappointed without the product; about 40% is the shared target, not a firm line.[^188][^171]
Q: What is a proxy metric and how do you test one?
A: The share of a defined group taking a minimum action within a set period. It must be movable, correlate with the slow metric, reflect value and pick an A/B winner; avoid averages.[^175]
SOURCES (r4a)
Books relied on: IIMA (p.8, 11, 39-46, 104-107, 153, 162, 168, 178, 205, 207-210, 271-278, 287), IIMB-S (p.9, 21, 24, 27, 43, 50, 55, 70, 73, 85, 108, 113-119), IIMB-CB (p.35-39, 58-59, 71, 79), IIMC (p.15-17, 19), XLRI (p.41-42, 51, 53, 75-83, 90), FMS (p.44-46, 58-61, 164), BTC-HB (p.22-24, 60, 65, 69, 81, 91-92, 104, 134, 137-139, 141), D&C (p.126-137), Google PM Q&A q.1[^167], SWPM S6, S7 and S9. Pages spot-checked with tools/pg.py: IIMA 40, 43, 44, 46, 104 to 107, 205, 208, 210; IIMC 17, 19; XLRI 75, 77 to 81, 83; IIMB-CB 37, 71; IIMB-S 114, 117, 118; BTC-HB 22 to 24, 137, 138; FMS 45, 60; D&C 130, 133. The rest rely on the research briefs.
Web: Google CHI 2010 HEART paper and Google Research record, Amplitude (north star, vanity metrics, retention guide, N-day article), Lenny's Newsletter (activation benchmarks, cohort retention, good retention), Andrew Chen (three essays), Holistics (Amazon inputs), Mixpanel, Baymard, a16z (16 metrics, marketplace metrics), Stripe, David Skok, Bessemer, Product Compass, Lean Analytics ch.5 preview, Eppo, Superhuman (Vohra), Biddle on proxy metrics, Aakash Gupta (frameworks, retention, onboarding, north star, A/B practices, metrics interview preview), Aced, IGotAnOffer, MAD Interview, Mode (Stancil), Vermeer on SRM, Google SRE, Cambridge excerpt of Kohavi.
Lenny: Naomi Gleit, Jackson Shuttleworth, Lauryn Isford, Hila Qu, Sarah Tavel, Itamar Gilad, Tim Holley, Archie Abrams, Tobi Lutke, Ronny Kohavi, Nick Turley, Gibson Biddle, Dan Hockenmaier, Elena Verna 4.0, Rahul Vohra, Sean Ellis, Kunal Shah, Ben Williams. Timestamps are paragraph starts from the briefs; I re-read Abrams 28:23 and 29:05, Lutke 14:39, Shuttleworth 36:15, Gilad 26:34, Ellis 03:19 to 17:53, Vohra 55:30 to 59:04 and 01:08:27, Kohavi 28:53 and 29:13, Gleit 28:48, Hockenmaier 16:00 and 28:54, Verna 12:22, Isford 15:53 and 25:23, Tavel 04:48, 05:45, 12:10 and 28:00, Holley 09:29, Turley 57:25, Biddle 13:13 against the transcripts.
Synth and verify items left: virality coefficient as invites per user x invite conversion (Metric menu); current user retention rate as a ratio (Retention and cohorts); brand lift as difference in differences (Brand lift study); the AARRR mapping of REAN (REAN, Synth only); IIMB Sigma casebook p.119[^106] conversion and abandonment benchmarks are undated ( <span class="badge unconfirmed">Unconfirmed</span> in Funnel metrics). All worked numbers are invented and labelled illustrative.
Definition disagreements recorded in the cards:
- Activation: lazy to full registration (Decode and Conquer p.130[^16]), sign-up (IIMC casebook p.15[^111]), onboarding completion or key feature in session one (IIMA PrepBook p.43[^3]), key action or milestone (FMS casebook p.60[^23], XLRI casebook p.79[^112]), content engagement on a feature (IIMB Sigma casebook p.85[^6]), Lenny and Timen denominator is users who finished sign-up not sign-ups; SWPM S7 separates onboarding from activation and gives acquisition quality to marketing; Isford wants a strict event, Gleit says any point on the curve works.
- LTV minus CAC (XLRI casebook p.81[^146]) against LTV over CAC (FMS casebook p.46[^155], IIMA, Skok, Bessemer); IIMA PrepBook p.178[^34] inverts the ratio as CAC over LTV below 1:3; LTV on revenue (IIMB ConceptBook p.37[^99], XLRI casebook p.80[^132]), margin (card), contribution margin (a16z); CAC marketing only (IIMB-CB) against marketing plus sales (FMS, XLRI, Stripe); payback targets: IIMA under 12 to 18, Skok best 5 to 7, Bessemer 12, 18, 24 by segment; Skok divides by revenue, Bessemer by margin-adjusted ARR; class said payback is LTV minus cost to serve (SWPM S9).
- North Star picks: Uber (IIMB-S weekly active riders, XLRI rides per week, IIMA rides completed, IIMC bookings or distance); Instagram DAU against minutes per week; Netflix new subscribers (IIMC) against weekly viewing hours (XLRI); Facebook MAU is a weak example by the book's own logic; one product north star (IIMB Sigma casebook p.9[^47], IIMC) against one per feature (IIMB Sigma casebook p.70[^63]); revenue picks against flywheel picks (Aakash); ratios and averages (Erez rejects them); Holley one KPI in front against Abrams on step-level distortion; SWPM S6 says both "movable this month" and "nobody moves it directly".
- Stage models: AARRR order and count; where a metric sits (IIMB ConceptBook p.38-39[^22] against FMS casebook p.60[^23]); HEART letters (CLV, DAU/MAU, app-level counts); guardrail counts (Aakash 5 to 10 against casebooks 1 to 2); IIMA uses counter-metric for both counter and guardrail; PMF 40% as a focusing target (Ellis) against a line (Vohra); Chen plateau against half-life.
Defects fixed from the old r4 cards and briefs:
- HEART chip pointed to a mirror copy (sunzhida.github.io); now the Google CHI 2010 paper and the Google Research record.
- Retention: "classic versus rolling" was marked Synth verify; Amplitude and Berezovsky confirm N-day (bounded) versus unbounded, and "rolling" is a trailing window. Verify tag removed. The XLRI casebook p.102[^387] chip had no brief support and was dropped.
- Activation: the old line "D&C and IIMC treat activation as finishing signup, IIMA treats it as first use" was wrong for IIMA PrepBook p.43[^3] (onboarding completion counts there); replaced by a six-row table.
- Unit economics: the old line "XLRI and FMS say total revenue over the lifetime" was wrong for FMS (FMS casebook p.46[^155] gives CAC and the 3x rule, no LTV formula); CAC scope difference added; IIMA PrepBook p.178[^34] inverted notation added.
- IIMA arithmetic and notation errors not copied: brand lift 20-point example (p.106), CAC over LTV "below 1:3" (p.178), DAU over "daily monthly user" (p.8), DAU as leading input (p.40) and vanity (p.46). IIMB ConceptBook p.37[^99] labels and the flipped churn fraction flagged; XLRI casebook p.80[^132] lifetime unit flagged.
- Brief error: the Lenny brief states Archie Abrams said adding friction lowers conversion but cuts CAC more. The transcript (28:23 to 29:05) says making sign-up easier lowers the conversion rate but CAC falls by more. The old Funnel card was right and is kept.
- The Kohavi "driver metrics" naming in the web brief was Synth from memory; dropped. The 16 sample-size rule (Evan Miller, not Kohavi) belongs to r4b and is not used here.
- BTC Handbook 2024 p.137[^68] L1 to L4 answer is one candidate's, not a winning answer.
Merged or kept separate: Controllable input metrics overlaps Input and output metrics (kept separate, short, built on the Amazon story); Metric tiers overlaps North Star and GAME; Measurement vocabulary ladder is thin (IIMA PrepBook p.208[^170] and FMS casebook p.45[^171] only). No new headings needed. Not verified: McClure's original deck (SlideShare blocked), Aakash paywalled posts beyond previews, Aakash company examples.
Q: What is the per-arm sample size rule of thumb for a conversion test?
A: n = 16 x p(1-p) / delta^2 for about 80% power at the 5% level, with delta the absolute lift. For p = 4% and delta = 0.4 points that is about 38,400 per arm.[^277]
Q: What does peeking at a test do, with a number?
A: Stopping at the first 5% reading while checking after every observation gave Evan Miller a 26.1% false-positive rate. Fix the sample size first or use a sequential method.[^277]
Q: Which Kohavi figure is the false positive risk, and what is verified?
A: 26.4% for a feature with an 8% success rate, 80% power and alpha 0.025, from Table 2 of the KDD 2022 paper. The formula and table are verified; the company success rates are self-reported. It is not Miller's 26.1%.[^285]
Q: How do you check a sample ratio mismatch?
A: Run a chi-squared test of the observed split against the designed split. On 1,000,000 users planned 50/50, a 502,000 to 498,000 split gives p of about 0.00006 (my arithmetic). Fix assignment before reading any lift.[^388]
Q: What does CUPED buy you?
A: It cuts variance by a factor of (1 - R^2) using pre-period data. At R^2 = 0.4 that is about 1.67 times the effective traffic. It needs users with history.[^306]
Q: What is an OEC and when does Twyman's law apply?
A: The OEC is the one metric or weighted mix you optimise, built to predict long-term value, not revenue alone. Twyman's law says a figure that looks too good is usually a bug, so check validity before celebrating.[^311]
Q: Business decline or technical decline on UPI, and why split them?
A: A business decline is customer-caused (wrong PIN, low balance, limit). A technical decline is system-caused (bank or gateway downtime). They have different owners and fixes.[^235]
Q: What do you check first when a metric drops?
A: Measurement: has the definition changed, does the event still fire, is a pipeline late. Only then scope by time, geography and platform and build the metric tree.[^317]
Q: What went wrong in XLRI's WhatsApp estimate?
A: It adds user counts by age group (150, 100, 50, 12 million) and calls the 312 million total messages sent. That is users. A messages-per-user step is missing.[^354]
Q: Which IIMA page holds the healthcare metrics?
A: p.171 lists the growth, ops and engagement, functional and technical groups. The old p.158 cite was a ride-hailing page; the health section runs p.169-173.[^231]
SOURCES
Casebooks: IIMA (sector pages p.95, 134-138, 157-173, 187, 215-222, 296-299), IIMB-CB (p.40-44, 51-52, 58-59, 79, 87), IIMB-S (p.41, 99, 113), XLRI (p.50-64, 77-97, 148, 217-220), IIMC (p.18, 47-49), FMS (p.42, 112-128), BTC-HB (p.23-24, 78, 81, 134-137), D&C (p.83, 113-137), Google PM Q&A q.4[^252], SWPM S7 and S9. Web: Evan Miller on peeking; Kohavi et al. 2014 rules of thumb and KDD 2022 "A/B testing intuition busters"; Microsoft Research CUPED article; Statsig and Eppo docs; Google SRE book; a16z marketplace and 16 metrics; Lenny marketplace metrics; Razorpay, PhonePe Business, D91 Labs and NPCI statistics for payments; Baymard; Aced; Aakash Gupta; Lewis Lin TROPIC; Interview Query; Mixpanel; CMS HRRP and PQA for readmission and PDC; Abhay Sahukar hospital sector note. Lenny guests: Ronny Kohavi, Albert Cheng, Lauryn Isford, Archie Abrams, Marily Nika, Hamel Husain & Shreya Shankar, Naomi Gleit, Dan Hockenmaier, Julie Zhuo.
Synth with verify left: ARPOB denominator and occupancy identity, PDC arithmetic, the technical-success restatement, error-budget formula and downtime arithmetic, perfect-order rate, utilisation and acceptance definitions, the mix-versus-rate worked example, the tokens-ratio example. Not verified: NPCI's official BD and TD formula, the PhonePe tokenisation lift claim, Kohavi's spoken SRM odds.
Disagreements stated in cards: RCA order of attack (external first in BTC Handbook 2024 p.23[^42], IIMB Sigma casebook p.41[^320], XLRI casebook p.217[^319]; internal first in IIMA PrepBook p.215[^325]; data validity first in Interview Query); MDE planning (Aakash 1 to 5% against Kohavi's 0.1 to 1% typical wins); novelty window (about two weeks against two to four); fill rate (supply-side in IIMA and FMS, demand-side in Lenny); "liquidity" used two ways (Lenny against a16z); urban share (40, 30 and 35% across IIMA, IIMB-CB, FMS).
Defects fixed from the old cards: Healthcare cite IIMA PrepBook p.158[^230] replaced with p.169-173 and p.171; Kohavi 26% confusion between false positive risk (26.4%) and peeking (Miller 26.1%; Kohavi spoken about 30%) resolved with Table 2; the 16 rule moved from Synth to Evan Miller; SRM odds no longer pinned on Kohavi @00:55:47; guest name now "Hamel Husain & Shreya Shankar"; XLRI estimation errors flagged (p.57 label against arithmetic, p.60-62 users summed as messages, p.62-64 McDonald's weekend revenue should be 162,000 so the weekend total is 248,400 and the weekly average about 173,800, not 158,400); IIMA PrepBook p.221[^357] stated formula against last line (answer about double); IIMB Sigma casebook p.119[^106] datasheet inconsistency (770M against 800M); the brief's IIMB-CB "p.87-88" cheat sheet is printed p.87; fintech authorization rate and success rate no longer conflated.
:::

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMB One Stop ConceptBook
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMC PM Casebook 2023-24
- Google PM Strategy Q&A Series, Ashish Gayakwar
- ISB BTC Handbook 2024
- ISB Software Product Management course
Cited: 84 web sources, 89 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 19 items in this module
As of: 11 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::


[^1]: [oreilly.com](https://oreilly.com/library/view/lean-analytics/9781098168179/ch05.html)
[^2]: IIMB One Stop ConceptBook, p.35-36
[^3]: IIMA ProdMan PrepBook 2025-26, p.43
[^4]: [aakashg.com](https://aakashg.com/product-management-frameworks)
[^5]: ISB BTC Handbook 2024, p.22
[^6]: IIMB Sigma PM Casebook 2025-26, p.85
[^7]: IIMA ProdMan PrepBook 2025-26, p.278
[^8]: [productcompass.pm](https://productcompass.pm/p/aarrr-pirate-metrics)
[^9]: FMS ProdSoc Product Casebook 2025-26, p.61
[^10]: IIMA ProdMan PrepBook 2025-26, p.44
[^11]: IIMB Sigma PM Casebook 2025-26, p.114
[^12]: Decode and Conquer, Lewis C. Lin, p.135-137
[^13]: IIMA ProdMan PrepBook 2025-26, p.210
[^14]: IIMB One Stop ConceptBook, p.36
[^15]: FMS ProdSoc Product Casebook 2025-26, p.60-61
[^16]: Decode and Conquer, Lewis C. Lin, p.130
[^17]: XLRI Prometheus PM Casebook 2025, p.78-81
[^18]: Decode and Conquer, Lewis C. Lin, p.130-132
[^19]: IIMA ProdMan PrepBook 2025-26, p.271-272
[^20]: IIMA ProdMan PrepBook 2025-26, p.11
[^21]: [Lenny's Podcast, Naomi Gleit, 00:28:48](https://www.youtube.com/watch?v=sTYuKgzZoL8&t=1728s)
[^22]: IIMB One Stop ConceptBook, p.38-39
[^23]: FMS ProdSoc Product Casebook 2025-26, p.60
[^24]: [research.google](https://research.google/pubs/measuring-the-user-experience-on-a-large-scale-user-centered-metrics-for-web-applications)
[^25]: [static.googleusercontent.com](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/36299.pdf)
[^26]: IIMC PM Casebook 2023-24, p.16
[^27]: IIMB One Stop ConceptBook, p.35
[^28]: IIMA ProdMan PrepBook 2025-26, p.41-42
[^29]: IIMB Sigma PM Casebook 2025-26, p.50
[^30]: IIMB One Stop ConceptBook, p.79
[^31]: IIMB Sigma PM Casebook 2025-26, p.118
[^32]: Decode and Conquer, Lewis C. Lin, p.136
[^33]: IIMA ProdMan PrepBook 2025-26, p.41
[^34]: IIMA ProdMan PrepBook 2025-26, p.178
[^35]: XLRI Prometheus PM Casebook 2025, p.42
[^36]: IIMB Sigma PM Casebook 2025-26, p.21
[^37]: IIMB Sigma PM Casebook 2025-26, p.73
[^38]: ISB BTC Handbook 2024, p.22-23
[^39]: [aced.io](https://aced.io/courses/product-sense-case-studies-questions/how-to-answer-metrics-questions)
[^40]: [next.igotanoffer.com](https://next.igotanoffer.com/blogs/product-manager/product-metric-interview-questions)
[^41]: [bookdown.org](https://bookdown.org/madinterviewllc/Product-Data-Science-Interview-The-Bar-to-Get-Hired/metrics.html)
[^42]: ISB BTC Handbook 2024, p.23
[^43]: ISB Software Product Management course, session 6
[^44]: IIMA ProdMan PrepBook 2025-26, p.271
[^45]: IIMA ProdMan PrepBook 2025-26, p.272
[^46]: IIMA ProdMan PrepBook 2025-26, p.277
[^47]: IIMB Sigma PM Casebook 2025-26, p.9
[^48]: Decode and Conquer, Lewis C. Lin, p.133
[^49]: ISB BTC Handbook 2024, p.138
[^50]: IIMA ProdMan PrepBook 2025-26, p.45
[^51]: XLRI Prometheus PM Casebook 2025, p.76
[^52]: [amplitude.com](https://amplitude.com/blog/good-bad-north-star-metric)
[^53]: IIMA ProdMan PrepBook 2025-26, p.40
[^54]: XLRI Prometheus PM Casebook 2025, p.77
[^55]: IIMC PM Casebook 2023-24, p.17
[^56]: IIMB Sigma PM Casebook 2025-26, p.27
[^57]: IIMB Sigma PM Casebook 2025-26, p.24
[^58]: IIMB Sigma PM Casebook 2025-26, p.117
[^59]: IIMA ProdMan PrepBook 2025-26, p.46
[^60]: [Lenny's Podcast, Itamar Gilad, 00:26:34](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=1594s)
[^61]: [Lenny's Podcast, Tim Holley, 00:09:29](https://www.youtube.com/watch?v=n4hRs2FsRug&t=569s)
[^62]: [Lenny's Podcast, Archie Abrams, 00:28:23](https://www.youtube.com/watch?v=Vlph3dn4jnU&t=1703s)
[^63]: IIMB Sigma PM Casebook 2025-26, p.70
[^64]: [news.aakashg.com](https://news.aakashg.com/p/do-you-really-need-a-north-star-metric)
[^65]: [lennysnewsletter.com](https://lennysnewsletter.com/p/the-definitive-guide-to-mastering-f81)
[^66]: IIMB Sigma PM Casebook 2025-26, p.108
[^67]: [holistics.io](https://holistics.io/blog/how-amazon-uses-input-metrics)
[^68]: ISB BTC Handbook 2024, p.137
[^69]: ISB BTC Handbook 2024, p.134
[^70]: IIMB Sigma PM Casebook 2025-26, p.43
[^71]: IIMB Sigma PM Casebook 2025-26, p.55
[^72]: [Lenny's Podcast, Hila Qu, 00:43:49](https://www.youtube.com/watch?v=7l1fIxk7SnA&t=2629s)
[^73]: IIMA ProdMan PrepBook 2025-26, p.275
[^74]: [Lenny's Podcast, Naomi Gleit, 00:26:30](https://www.youtube.com/watch?v=sTYuKgzZoL8&t=1590s)
[^75]: [Lenny's Podcast, Jackson Shuttleworth, 00:36:15](https://www.youtube.com/watch?v=_CCwoQZH5hI&t=2175s)
[^76]: [Lenny's Podcast, Lauryn Isford, 00:26:38](https://www.youtube.com/watch?v=dLku0AiGPVA&t=1598s)
[^77]: [Lenny's Podcast, Naomi Gleit, 00:34:19](https://www.youtube.com/watch?v=sTYuKgzZoL8&t=2059s)
[^78]: [lennysnewsletter.com](https://lennysnewsletter.com/p/measuring-cohort-retention)
[^79]: XLRI Prometheus PM Casebook 2025, p.81-82
[^80]: XLRI Prometheus PM Casebook 2025, p.82
[^81]: IIMA ProdMan PrepBook 2025-26, p.48
[^82]: XLRI Prometheus PM Casebook 2025, p.83
[^83]: XLRI Prometheus PM Casebook 2025, p.90
[^84]: IIMA ProdMan PrepBook 2025-26, p.131
[^85]: IIMA ProdMan PrepBook 2025-26, p.157
[^86]: ISB BTC Handbook 2024, p.60
[^87]: ISB BTC Handbook 2024, p.91
[^88]: [Lenny's Podcast, Ronny Kohavi, 00:28:53](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1733s)
[^89]: [Lenny's Podcast, Ronny Kohavi, 00:29:13](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1753s)
[^90]: [Lenny's Podcast, Archie Abrams, 00:14:59](https://www.youtube.com/watch?v=Vlph3dn4jnU&t=899s)
[^91]: [Lenny's Podcast, Nick Turley, 00:57:25](https://www.youtube.com/watch?v=ixY2PvQJ0To&t=3445s)
[^92]: [aakashg.com](https://aakashg.com/a-b-testing-best-practices)
[^93]: [lukasvermeer.nl](https://lukasvermeer.nl/publications/papers/2019/07/25/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments.html)
[^94]: [sre.google](https://sre.google/sre-book/monitoring-distributed-systems)
[^95]: [Lenny's Podcast, Tobi Lutke, 00:14:39](https://www.youtube.com/watch?v=tq6vdDJQXvs&t=879s)
[^96]: ISB Software Product Management course, session 7
[^97]: ISB BTC Handbook 2024, p.24
[^98]: [docs.mixpanel.com](https://docs.mixpanel.com/docs/reports/funnels/funnels-overview.md)
[^99]: IIMB One Stop ConceptBook, p.37
[^100]: [baymard.com](https://baymard.com/lists/cart-abandonment-rate)
[^101]: XLRI Prometheus PM Casebook 2025, p.51
[^102]: IIMA ProdMan PrepBook 2025-26, p.205
[^103]: IIMA ProdMan PrepBook 2025-26, p.168
[^104]: [Lenny's Podcast, Archie Abrams, 00:29:05](https://www.youtube.com/watch?v=Vlph3dn4jnU&t=1745s)
[^105]: [Lenny's Podcast, Hila Qu, 00:25:12](https://www.youtube.com/watch?v=7l1fIxk7SnA&t=1512s)
[^106]: IIMB Sigma PM Casebook 2025-26, p.119
[^107]: [Lenny's Podcast, Hila Qu, 00:41:47](https://www.youtube.com/watch?v=7l1fIxk7SnA&t=2507s)
[^108]: [mode.com](https://mode.com/blog/facebook-aha-moment-simpler-than-you-think)
[^109]: [lennysnewsletter.com](https://lennysnewsletter.com/p/what-is-a-good-activation-rate)
[^110]: [Lenny's Podcast, Hila Qu, 00:22:07](https://www.youtube.com/watch?v=7l1fIxk7SnA&t=1327s)
[^111]: IIMC PM Casebook 2023-24, p.15
[^112]: XLRI Prometheus PM Casebook 2025, p.79
[^113]: [Lenny's Podcast, Lauryn Isford, 00:25:23](https://www.youtube.com/watch?v=dLku0AiGPVA&t=1523s)
[^114]: [Lenny's Podcast, Lauryn Isford, 00:25:58](https://www.youtube.com/watch?v=dLku0AiGPVA&t=1558s)
[^115]: [Lenny's Podcast, Lauryn Isford, 00:15:53](https://www.youtube.com/watch?v=dLku0AiGPVA&t=953s)
[^116]: Decode and Conquer, Lewis C. Lin, p.136-137
[^117]: [news.aakashg.com](https://news.aakashg.com/p/how-to-measure-onboarding-advanced)
[^118]: XLRI Prometheus PM Casebook 2025, p.53
[^119]: [news.aakashg.com](https://news.aakashg.com/p/how-to-improve-retention)
[^120]: [andrewchen.com](https://andrewchen.com/how-to-measure-if-users-love-your-product-using-cohorts-and-revisit-rates)
[^121]: [amplitude.com](https://amplitude.com/guides/retention-analytics)
[^122]: [amplitude.com](https://amplitude.com/blog/n-day-retention-for-mobile-games)
[^123]: [andrewchen.com](https://andrewchen.com/new-data-shows-why-losing-80-of-your-mobile-users-is-normal)
[^124]: [andrewchen.substack.com](https://andrewchen.substack.com/p/lessons-learned-from-staring-at-thousands)
[^125]: [lennysnewsletter.com](https://lennysnewsletter.com/p/what-is-good-retention-issue-29)
[^126]: IIMA ProdMan PrepBook 2025-26, p.276
[^127]: IIMA ProdMan PrepBook 2025-26, p.287
[^128]: Decode and Conquer, Lewis C. Lin, p.135
[^129]: [Lenny's Podcast, Sarah Tavel, 00:28:00](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=1680s)
[^130]: [Lenny's Podcast, Sarah Tavel, 00:12:10](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=730s)
[^131]: FMS ProdSoc Product Casebook 2025-26, p.58
[^132]: XLRI Prometheus PM Casebook 2025, p.80
[^133]: FMS ProdSoc Product Casebook 2025-26, p.164
[^134]: [geteppo.com](https://geteppo.com/blog/dau-mau-ratio)
[^135]: IIMB One Stop ConceptBook, p.59
[^136]: IIMA ProdMan PrepBook 2025-26, p.153
[^137]: [a16z.com](https://a16z.com/13-metrics-for-marketplace-companies)
[^138]: [Lenny's Podcast, Sarah Tavel, 00:05:45](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=345s)
[^139]: [Lenny's Podcast, Nick Turley, 00:26:39](https://www.youtube.com/watch?v=ixY2PvQJ0To&t=1599s)
[^140]: IIMA ProdMan PrepBook 2025-26, p.8
[^141]: ISB BTC Handbook 2024, p.81
[^142]: ISB BTC Handbook 2024, p.79
[^143]: FMS ProdSoc Product Casebook 2025-26, p.44
[^144]: [a16z.com](https://a16z.com/16-startup-metrics)
[^145]: [stripe.com](https://stripe.com/ie/resources/more/14-key-marketplace-metrics)
[^146]: XLRI Prometheus PM Casebook 2025, p.81
[^147]: IIMA ProdMan PrepBook 2025-26, p.130
[^148]: IIMA ProdMan PrepBook 2025-26, p.135
[^149]: IIMA ProdMan PrepBook 2025-26, p.149
[^150]: [Lenny's Podcast, Elena Verna 4.0, 00:12:22](https://www.youtube.com/watch?v=6qAB6aUMIeA&t=742s)
[^151]: [Lenny's Podcast, Rahul Vohra, 01:08:27](https://www.youtube.com/watch?v=0igjSRZyX-w&t=4107s)
[^152]: [forentrepreneurs.com](https://forentrepreneurs.com/saas-metrics-2)
[^153]: IIMA ProdMan PrepBook 2025-26, p.144
[^154]: [Lenny's Podcast, Dan Hockenmaier, 00:16:00](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=960s)
[^155]: FMS ProdSoc Product Casebook 2025-26, p.46
[^156]: IIMA ProdMan PrepBook 2025-26, p.162
[^157]: [bvp.com](https://bvp.com/atlas/scaling-to-100-million)
[^158]: IIMA ProdMan PrepBook 2025-26, p.132
[^159]: IIMA ProdMan PrepBook 2025-26, p.138
[^160]: ISB BTC Handbook 2024, p.65
[^161]: [Lenny's Podcast, Gibson Biddle, 00:13:13](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^162]: [Lenny's Podcast, Dan Hockenmaier, 00:28:54](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1734s)
[^163]: [Lenny's Podcast, Kunal Shah, 00:23:37](https://www.youtube.com/watch?v=EgBOVDzUUAA&t=1417s)
[^164]: ISB Software Product Management course, session 9
[^165]: XLRI Prometheus PM Casebook 2025, p.75
[^166]: IIMB One Stop ConceptBook, p.71
[^167]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.1
[^168]: IIMB One Stop ConceptBook, p.38
[^169]: IIMC PM Casebook 2023-24, p.19
[^170]: IIMA ProdMan PrepBook 2025-26, p.208
[^171]: FMS ProdSoc Product Casebook 2025-26, p.45
[^172]: IIMA ProdMan PrepBook 2025-26, p.39
[^173]: [amplitude.com](https://amplitude.com/blog/vanity-metrics)
[^174]: [mixpanel.com](https://mixpanel.com/blog/metric-trees-benefits-guide)
[^175]: [askgib.substack.com](https://askgib.substack.com/p/ask-gib-a-summary-of-my-product-strategy)
[^176]: IIMA ProdMan PrepBook 2025-26, p.104-105
[^177]: IIMA ProdMan PrepBook 2025-26, p.106
[^178]: IIMA ProdMan PrepBook 2025-26, p.105
[^179]: IIMA ProdMan PrepBook 2025-26, p.107
[^180]: IIMA ProdMan PrepBook 2025-26, p.104
[^181]: [Lenny's Podcast, Sean Ellis, 00:03:19](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=199s)
[^182]: [blog.superhuman.com](https://blog.superhuman.com/how-superhuman-built-an-engine-to-find-product-market-fit)
[^183]: [Lenny's Podcast, Sean Ellis, 00:07:01](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=421s)
[^184]: [Lenny's Podcast, Ben Williams, 00:19:43](https://www.youtube.com/watch?v=21sFTZzIfUk&t=1183s)
[^185]: [Lenny's Podcast, Sean Ellis, 00:14:59](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=899s)
[^186]: [Lenny's Podcast, Rahul Vohra, 00:56:43](https://www.youtube.com/watch?v=0igjSRZyX-w&t=3403s)
[^187]: [Lenny's Podcast, Rahul Vohra, 00:57:38](https://www.youtube.com/watch?v=0igjSRZyX-w&t=3458s)
[^188]: [Lenny's Podcast, Sean Ellis, 00:17:53](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=1073s)
[^189]: [Lenny's Podcast, Sean Ellis, 00:09:08](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=548s)
[^190]: [Lenny's Podcast, Rahul Vohra, 00:59:04](https://www.youtube.com/watch?v=0igjSRZyX-w&t=3544s)
[^191]: [Lenny's Podcast, Rahul Vohra, 00:55:30](https://www.youtube.com/watch?v=0igjSRZyX-w&t=3330s)
[^192]: IIMA ProdMan PrepBook 2025-26, p.95
[^193]: [lennysnewsletter.com](https://lennysnewsletter.com/p/the-most-important-marketplace-metrics)
[^194]: IIMB Sigma PM Casebook 2025-26, p.99
[^195]: IIMA ProdMan PrepBook 2025-26, p.145
[^196]: IIMA ProdMan PrepBook 2025-26, p.146
[^197]: IIMA ProdMan PrepBook 2025-26, p.141
[^198]: IIMA ProdMan PrepBook 2025-26, p.142
[^199]: IIMA ProdMan PrepBook 2025-26, p.96
[^200]: IIMA ProdMan PrepBook 2025-26, p.97
[^201]: [Lenny's Podcast, Dan Hockenmaier, 00:28:36](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1716s)
[^202]: [Lenny's Podcast, Dan Hockenmaier, 00:30:41](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1841s)
[^203]: [Lenny's Podcast, Dan Hockenmaier, 00:31:11](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1871s)
[^204]: [Lenny's Podcast, Sarah Tavel, 00:41:02](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=2462s)
[^205]: [Lenny's Podcast, Sarah Tavel, 01:07:53](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=4073s)
[^206]: [Lenny's Podcast, Ramesh Johari, 00:10:47](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=647s)
[^207]: [Lenny's Podcast, Dan Hockenmaier, 00:34:00](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=2040s)
[^208]: [Lenny's Podcast, Sarah Tavel, 01:10:53](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=4253s)
[^209]: IIMA ProdMan PrepBook 2025-26, p.163
[^210]: IIMA ProdMan PrepBook 2025-26, p.167
[^211]: IIMA ProdMan PrepBook 2025-26, p.213-214
[^212]: [Lenny's Podcast, Elena Verna 2.0, 00:08:34](https://www.youtube.com/watch?v=bxghtN-OlJQ&t=514s)
[^213]: [Lenny's Podcast, Hila Qu, 00:29:48](https://www.youtube.com/watch?v=7l1fIxk7SnA&t=1788s)
[^214]: [Lenny's Podcast, Patrick Campbell, 00:24:38](https://www.youtube.com/watch?v=FjLSCrSg5QY&t=1478s)
[^215]: [lennysnewsletter.com](https://lennysnewsletter.com/p/saas-pricing-strategy)
[^216]: IIMA ProdMan PrepBook 2025-26, p.137
[^217]: [razorpay.com](https://razorpay.com/blog/transaction-success-rate-what-it-is-and-why-it-matters)
[^218]: IIMA ProdMan PrepBook 2025-26, p.125
[^219]: IIMA ProdMan PrepBook 2025-26, p.136
[^220]: XLRI Prometheus PM Casebook 2025, p.97
[^221]: ISB BTC Handbook 2024, p.36
[^222]: ISB BTC Handbook 2024, p.111
[^223]: FMS ProdSoc Product Casebook 2025-26, p.43
[^224]: [Lenny's Podcast, Kunal Shah, 00:28:30](https://www.youtube.com/watch?v=EgBOVDzUUAA&t=1710s)
[^225]: [Lenny's Podcast, Dan Hockenmaier, 00:13:32](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=812s)
[^226]: [npci.org.in](https://npci.org.in/product/upi/product-statistics)
[^227]: [d91labs.substack.com](https://d91labs.substack.com/p/why-upi-success-rate-matters)
[^228]: IIMA ProdMan PrepBook 2025-26, p.150
[^229]: IIMA ProdMan PrepBook 2025-26, p.154
[^230]: IIMA ProdMan PrepBook 2025-26, p.158
[^231]: IIMA ProdMan PrepBook 2025-26, p.171
[^232]: IIMA ProdMan PrepBook 2025-26, p.172
[^233]: IIMA ProdMan PrepBook 2025-26, p.182
[^234]: IIMA ProdMan PrepBook 2025-26, p.184
[^235]: [business.phonepe.com](https://business.phonepe.com/articles/how-to-boost-your-transaction-success-rate-and-reduce-payment-failures)
[^236]: [inc42.com](https://inc42.com/?p=487067)
[^237]: XLRI Prometheus PM Casebook 2025, p.148
[^238]: FMS ProdSoc Product Casebook 2025-26, p.41
[^239]: IIMB Sigma PM Casebook 2025-26, p.102
[^240]: FMS ProdSoc Product Casebook 2025-26, p.40-41
[^241]: IIMA ProdMan PrepBook 2025-26, p.129
[^242]: IIMB Sigma PM Casebook 2025-26, p.113
[^243]: XLRI Prometheus PM Casebook 2025, p.50
[^244]: FMS ProdSoc Product Casebook 2025-26, p.144
[^245]: [outlookbusiness.com](https://outlookbusiness.com/corporate/blinkit-widens-quick-commerce-lead-matches-rivals-zepto-and-instamart-combined-in-scale)
[^246]: [thedailybrief.zerodha.com](https://thedailybrief.zerodha.com/p/a-10-minute-parcel-comes-for-dalal)
[^247]: [lennysnewsletter.com](https://lennysnewsletter.com/p/how-to-determine-your-activation)
[^248]: [pqaalliance.org](https://pqaalliance.org/assets/docs/PQA_PDC-CMP-PH_Rationale.pdf)
[^249]: [cms.gov](https://cms.gov/medicare/quality-initiatives-patient-assessment-instruments/value-based-programs/hrrp/hospital-readmission-reduction-program)
[^250]: IIMA ProdMan PrepBook 2025-26, p.173
[^251]: IIMA ProdMan PrepBook 2025-26, p.170
[^252]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.4
[^253]: FMS ProdSoc Product Casebook 2025-26, p.42
[^254]: [Lenny's Podcast, Marily Nika, 00:18:08](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=1088s)
[^255]: [abhaysahukar.substack.com](https://abhaysahukar.substack.com/p/understanding-the-hospital-sector-3bb)
[^256]: [news.aakashg.com](https://news.aakashg.com/p/ai-success-metrics-interview)
[^257]: [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md)
[^258]: IIMA ProdMan PrepBook 2025-26, p.71
[^259]: [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)
[^260]: XLRI Prometheus PM Casebook 2025, p.212
[^261]: XLRI Prometheus PM Casebook 2025, p.213
[^262]: ISB Software Product Management course, session 10
[^263]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:44:56](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=2696s)
[^264]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:52:16](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3136s)
[^265]: [lennysnewsletter.com](https://lennysnewsletter.com/p/building-eval-systems-that-improve)
[^266]: [Lenny's Podcast, Chip Huyen, 00:30:39](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=1839s)
[^267]: [nngroup.com](https://nngroup.com/articles/response-times-3-important-limits)
[^268]: [huyenchip.com](https://huyenchip.com/2023/04/11/llm-engineering.html)
[^269]: [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency)
[^270]: [cacm.acm.org](https://cacm.acm.org/research/measuring-github-copilots-impact-on-productivity)
[^271]: [docs.ragas.io](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics)
[^272]: [hamel.dev](https://hamel.dev/blog/posts/evals-faq)
[^273]: [news.aakashg.com](https://news.aakashg.com/p/ai-evals-explained-simply)
[^274]: [sre.google](https://sre.google/sre-book/service-level-objectives)
[^275]: IIMA ProdMan PrepBook 2025-26, p.134
[^276]: IIMA ProdMan PrepBook 2025-26, p.49
[^277]: [evanmiller.org](https://evanmiller.org/how-not-to-run-an-ab-test.html)
[^278]: [exp-platform.com](https://exp-platform.com/Documents/2014%20experimentersRulesOfThumb.pdf)
[^279]: [Lenny's Podcast, Ronny Kohavi, 01:02:30](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3750s)
[^280]: [Lenny's Podcast, Ronny Kohavi, 00:53:28](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3208s)
[^281]: [evanmiller.org](https://evanmiller.org/sequential-ab-testing.html)
[^282]: [Lenny's Podcast, Ronny Kohavi, 00:56:15](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3375s)
[^283]: [Lenny's Podcast, Ronny Kohavi, 00:57:06](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3426s)
[^284]: [Lenny's Podcast, Ronny Kohavi, 00:58:40](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3520s)
[^285]: [exp-platform.com](https://exp-platform.com/abtestingintuitionbusters)
[^286]: [Lenny's Podcast, Ronny Kohavi, 01:04:10](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3850s)
[^287]: [Lenny's Podcast, Ronny Kohavi, 00:13:31](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=811s)
[^288]: [Lenny's Podcast, Ronny Kohavi, 00:14:09](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=849s)
[^289]: [Lenny's Podcast, Albert Cheng, 00:13:34](https://www.youtube.com/watch?v=2BKmNmnEj9w&t=814s)
[^290]: [Lenny's Podcast, Ronny Kohavi, 00:27:05](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1625s)
[^291]: IIMB One Stop ConceptBook, p.67
[^292]: IIMB One Stop ConceptBook, p.80
[^293]: ISB BTC Handbook 2024, p.92
[^294]: ISB BTC Handbook 2024, p.82
[^295]: XLRI Prometheus PM Casebook 2025, p.155
[^296]: [Lenny's Podcast, Ronny Kohavi, 00:22:14](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1334s)
[^297]: [Lenny's Podcast, Ronny Kohavi, 00:36:47](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=2207s)
[^298]: [Lenny's Podcast, Ronny Kohavi, 01:04:54](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3894s)
[^299]: [aced.io](https://aced.io/courses/product-sense-case-studies-questions/ab-testing)
[^300]: [Lenny's Podcast, Lauryn Isford, 00:06:09](https://www.youtube.com/watch?v=dLku0AiGPVA&t=369s)
[^301]: [Lenny's Podcast, Archie Abrams, 00:13:47](https://www.youtube.com/watch?v=Vlph3dn4jnU&t=827s)
[^302]: [svpg.com](https://svpg.com/discovery-judgement)
[^303]: [exp-platform.com](https://exp-platform.com/rules-of-thumb)
[^304]: [Lenny's Podcast, Elena Verna, 01:07:52](https://www.youtube.com/watch?v=IHwS2By9UKM&t=4072s)
[^305]: [Lenny's Podcast, Ramesh Johari, 00:41:49](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=2509s)
[^306]: [microsoft.com](https://microsoft.com/en-us/research/articles/deep-dive-into-variance-reduction)
[^307]: [docs.statsig.com](https://docs.statsig.com/stats-engine/variance_reduction)
[^308]: [docs.geteppo.com](https://docs.geteppo.com/statistics/cuped)
[^309]: [assets.cambridge.org](https://assets.cambridge.org/97811087/24265/excerpt/9781108724265_excerpt.pdf)
[^310]: [Lenny's Podcast, Ronny Kohavi, 01:00:51](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3651s)
[^311]: [Lenny's Podcast, Ronny Kohavi, 00:28:14](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1694s)
[^312]: [Lenny's Podcast, Ronny Kohavi, 00:32:05](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1925s)
[^313]: [Lenny's Podcast, Ronny Kohavi, 00:31:19](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=1879s)
[^314]: [Lenny's Podcast, Ronny Kohavi, 00:33:49](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=2029s)
[^315]: [Lenny's Podcast, Ronny Kohavi, 01:08:34](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=4114s)
[^316]: Decode and Conquer, Lewis C. Lin, p.137
[^317]: IIMB One Stop ConceptBook, p.51
[^318]: ISB BTC Handbook 2024, p.23-24
[^319]: XLRI Prometheus PM Casebook 2025, p.217
[^320]: IIMB Sigma PM Casebook 2025-26, p.41
[^321]: FMS ProdSoc Product Casebook 2025-26, p.112-126
[^322]: IIMA ProdMan PrepBook 2025-26, p.296-297
[^323]: IIMA ProdMan PrepBook 2025-26, p.298-299
[^324]: IIMB One Stop ConceptBook, p.52
[^325]: IIMA ProdMan PrepBook 2025-26, p.215
[^326]: IIMA ProdMan PrepBook 2025-26, p.216
[^327]: XLRI Prometheus PM Casebook 2025, p.218
[^328]: IIMC PM Casebook 2023-24, p.47
[^329]: IIMC PM Casebook 2023-24, p.49
[^330]: [aced.io](https://aced.io/courses/execution/how-to-answer-root-cause-analysis-questions)
[^331]: [lewis-lin.com](https://lewis-lin.com/posts/tropic-product-metrics-framework)
[^332]: [interviewquery.com](https://interviewquery.com/p/metrics-drop-data-science-interview)
[^333]: [Lenny's Podcast, Dan Hockenmaier, 00:11:19](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=679s)
[^334]: [Lenny's Podcast, Julie Zhuo, 00:32:46](https://www.youtube.com/watch?v=c_w0LaFahxk&t=1966s)
[^335]: XLRI Prometheus PM Casebook 2025, p.150
[^336]: IIMC PM Casebook 2023-24, p.18
[^337]: Decode and Conquer, Lewis C. Lin, p.83
[^338]: XLRI Prometheus PM Casebook 2025, p.216
[^339]: IIMB One Stop ConceptBook, p.87
[^340]: ISB BTC Handbook 2024, p.20-21
[^341]: XLRI Prometheus PM Casebook 2025, p.54
[^342]: Decode and Conquer, Lewis C. Lin, ch.8
[^343]: IIMB One Stop ConceptBook, p.40
[^344]: Decode and Conquer, Lewis C. Lin, p.113
[^345]: Decode and Conquer, Lewis C. Lin, p.117
[^346]: IIMA ProdMan PrepBook 2025-26, p.187
[^347]: IIMB One Stop ConceptBook, p.40-44
[^348]: Decode and Conquer, Lewis C. Lin, p.118
[^349]: IIMB One Stop ConceptBook, p.44
[^350]: [aced.io](https://aced.io/courses/estimation/intro-estimation)
[^351]: IIMA ProdMan PrepBook 2025-26, p.222
[^352]: [igotanoffer.com](https://igotanoffer.com/blogs/product-manager/estimation-interview-questions)
[^353]: [airtribe.substack.com](https://airtribe.substack.com/p/tips-to-ace-guesstimates-in-pm-interviews)
[^354]: XLRI Prometheus PM Casebook 2025, p.60-62
[^355]: XLRI Prometheus PM Casebook 2025, p.57
[^356]: XLRI Prometheus PM Casebook 2025, p.62-64
[^357]: IIMA ProdMan PrepBook 2025-26, p.221
[^358]: IIMA ProdMan PrepBook 2025-26, p.188
[^359]: XLRI Prometheus PM Casebook 2025, p.55
[^360]: IIMB One Stop ConceptBook, p.45
[^361]: FMS ProdSoc Product Casebook 2025-26, p.127
[^362]: ISB BTC Handbook 2024, p.21
[^363]: Decode and Conquer, Lewis C. Lin, p.114
[^364]: Decode and Conquer, Lewis C. Lin, p.116
[^365]: IIMA ProdMan PrepBook 2025-26, p.220
[^366]: XLRI Prometheus PM Casebook 2025, p.64
[^367]: IIMC PM Casebook 2023-24, p.74
[^368]: IIMC PM Casebook 2023-24, p.75
[^369]: IIMB Sigma PM Casebook 2025-26, p.97-99
[^370]: FMS ProdSoc Product Casebook 2025-26, p.127-128
[^371]: FMS ProdSoc Product Casebook 2025-26, p.127-134
[^372]: IIMA ProdMan PrepBook 2025-26, p.219-225
[^373]: FMS ProdSoc Product Casebook 2025-26, p.130
[^374]: FMS ProdSoc Product Casebook 2025-26, p.134
[^375]: FMS ProdSoc Product Casebook 2025-26, p.132
[^376]: FMS ProdSoc Product Casebook 2025-26, p.133
[^377]: IIMA ProdMan PrepBook 2025-26, p.219
[^378]: IIMA ProdMan PrepBook 2025-26, p.223
[^379]: IIMA ProdMan PrepBook 2025-26, p.224-225
[^380]: Decode and Conquer, Lewis C. Lin, p.115
[^381]: Decode and Conquer, Lewis C. Lin, p.119
[^382]: IIMB One Stop ConceptBook, p.58-59
[^383]: ISB BTC Handbook 2024, p.141
[^384]: [Lenny's Podcast, Gibson Biddle, 00:12:01](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^385]: XLRI Prometheus PM Casebook 2025, p.220
[^386]: ISB BTC Handbook 2024, p.78
[^387]: XLRI Prometheus PM Casebook 2025, p.102
[^388]: [Lenny's Podcast, Ronny Kohavi, 00:55:47](https://www.youtube.com/watch?v=hEzpiDuYFoE&t=3347s)
