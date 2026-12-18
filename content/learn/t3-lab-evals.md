---
id: t3-lab-evals
title: "Tech lab 3: AI evals"
section: learn
order: 20
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: How to answer "how do you know this AI feature is good enough to ship?", with a test set, a way to grade it, a launch bar and a sample size you can defend.
prereqs: [t2-lab-llm-rag, b6-metrics]
group: labs
tags: [evals, golden-set, error-analysis, llm-as-judge, precision-recall, kappa, regression, offline-online, thresholds, sample-size, health-tech]
related: [t2-lab-llm-rag, t4-lab-agents, b14-ai, b7-experimentation, prep-loop, naukri-ai-resume-evaluation, snap-patient-history-agent, google-cloud-agent-signups]
---

# Tech lab 3: AI evals

"How would you know it works?" is the question I'd most expect after you describe an AI feature, and "we'd check accuracy" isn't much of an answer. This page gets you to a better one: a test set, a way to grade each output, a launch bar, and a sample big enough to back it up. It takes about 20 minutes to read. The numbers in the examples are made up unless a footnote gives a source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "The lab-report reader from [lab 2](#t2-lab-llm-rag), which turns a member's medical report into a plain summary, is live for 50,000 members. A vice president asks: how do we know it works? Give me one number." Write three lines: why one number is a trap, what you would measure instead, and what result would make you pull the feature.

The worked answer below uses this question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

An **eval** is a test for a feature whose output changes with the input and with the model. Ordinary software gives the same answer to the same input, but an AI feature gives a spread of answers. So the test is a set of real cases, a way to grade each answer and a bar fixed before you look[^1][^2], a bit like a school exam where the marking scheme is written before anyone sits it.

A card-issuing bank's chatbot shows why you need one. A customer asked about a charge made thirty minutes earlier and it replied with last month's statement, fluent and wrong. The ISB course on software product management used this case to say that if you can't write the eval, you haven't specified the requirement[^3].

They're listening for whether you:
- start from the cost of the worst error, before you name any metric.
- take the test set from real cases and report it in slices (by language, by photo or PDF).
- pick the cheapest grader that catches each failure, and know how to check a model that grades.
- set the launch bar and sample size before running, and can say what the sample doesn't prove.
- keep the eval running, both before every change and on live traffic.

## The approach

### 1. Say what a miss costs

Name the task, who is affected and the costliest wrong output. For the report reader, a wrong haemoglobin, HbA1c (average blood sugar over about three months) or creatinine (a kidney test) value can mislead a member about their health. A clumsy sentence costs far less. Engineers can measure what's easy to measure, but they need you to tell them which miss hurts[^4].

You could say: "First I'd rank the errors by harm, because that decides where the bar is highest."

### 2. Build the set from real cases

A **golden set** is a fixed set of real inputs with the right answer written beside each by someone who knows the domain. Start with about 100. If you have no users yet, include an easy case it must pass and one you expect it to fail, then fill the middle[^5]. Add the awkward ones on purpose: a skewed phone photo, an unfamiliar lab, a report in Hindi, a unit written two ways.

Keep these apart from the examples in your prompt, or it becomes an open-book test. A public **benchmark** won't replace your set, because it compares models in general and says little about your inputs[^3][^6].

You could say: "I'd take a hundred real reports, labelled once with a clinician, with phone photos in the mix."

### 3. Read before you measure

Run the set and read the outputs yourself. Write a note on every problem, group the notes into **failure modes** (named, countable ways it goes wrong) and count them. This is called error analysis[^2]. You can stop when new outputs stop showing new kinds of problem[^7]. I wouldn't hand this step to a model, because it lacks the context an expert has and will often say an output is fine[^8].

You could say: "I'd read the outputs first. The failure list tells me what to measure."

### 4. Pick the cheapest grader that catches each failure

A **grader** turns one output into a pass or a fail. It can be a code check, a second model acting as judge, or a person[^9]. Use the cheaper one whenever it is reliable.

| Failure | Grader |
|---|---|
| Impossible value, unit mix-up, missing field | Code check on every output |
| Value copied wrongly from the page | Match against the golden set |
| Explanation reassures about an out-of-range result | Model judge with a yes or no rule, checked against people[^10] |
| Safety wording | Human review of a sample |

I'd use pass or fail and avoid a 1 to 5 score. Hamel Husain calls a scale a "weasel way of not making a decision"[^11], though Anthropic's guide accepts calibrated scales for tone[^9].

Before you trust a judge, check two rates. The **true positive rate** is the share of real failures it flags. The **true negative rate** is the share of good outputs it passes. Plain agreement misleads when failures are rare[^10][^5]. **Cohen's kappa**, agreement after removing what luck would give, is a useful second number[^12].

You could say: "Code for hard rules, a judge I've checked for language, and people where a miss hurts someone."

### 5. Match the metric to the job

The right metric depends on what the feature does:
- **Pulling fields off a page.** Report **precision** (of the values shown, the share right) and **recall** (of the values on the page, the share found). Add the error rate on critical fields, and the share of reports with no wrong critical value.
- **Sorting cases into classes.** Report precision and recall per class, and never accuracy on a rare event.
- **Answering from documents.** Check retrieval first (did the right passage appear), then whether the answer stayed inside it, then whether it says "not found" when it should[^13].

A **slice** is part of the set reported on its own. I'd always ask for slices, because one overall number can hide a weak one.

You could say: "I'd report a field number, a critical-field number and a report number, because they answer different questions."

### 6. Set the bar, then check the sample can prove it

The **launch bar** is the number you must reach in each slice. You set it as a product decision, and you write it down before the run[^14]. For the reader: at most 1 percent of reports with a wrong critical value, and no slice above 2 percent.

Then ask what your set size can show. A rate measured on a sample has a likely range around it, the 95 percent interval. If you see zero failures in n cases, the true rate could still be about 3/n (the rule of three). Halving the range needs four times the cases.

Here's what that does to a real-looking result. 6 bad reports in 300 is 2.0 percent, with a range of about 0.9 to 4.3 percent (the Wilson method, which holds up for rates near zero). Zero in 300 still allows about 1.0 to 1.3 percent. To pin a rate near 0.5 percent to within half a point takes about 765 reports.

You could say: "A hundred cases will show me where it breaks, but it won't prove a one percent bar."

### 7. Run it before launch, before every change and after

**Offline** is the first run on the golden set. The **gate** is a **regression suite**, a set that used to pass and is re-run after every prompt, retrieval or model change to catch anything that got worse[^15]. **Online** means reading a sample of live outputs every week, counting failure modes by slice and adding failed cases back to the set[^16].

You need the online part because new labs and silent model updates make a good score decay, which is called drift. A model that wins a benchmark can still break your product, too. In the ISB course's example, hand-overs to a human rose from 18 to 42 percent after a swap[^3].

An **A/B test** shows two versions to different users and compares what they do. It can reward a wrong answer that people click, so use it alongside the eval and don't let it replace one.

You could say: "Every model change goes through the same suite, slice by slice."

### 8. Turn the number into a decision

The score tells you what kind of product you can ship: one that only suggests, one that drafts for a person to check, one that acts on its own, or nothing yet. Kevin Weil calls evals a quiz for the model and ties the pass rate to what you can responsibly build[^4]. Name the **reversal condition** as well, which is the metric, the threshold and the time window that would make you pause. Exponent's PM course adds that you should say what you give up between speed, cost and quality[^17].

You could say: "I'd ship it as a draft, and pause if critical-field errors pass 1 percent in any week."

```diagram
type: loop
title: The eval loop for one AI feature
steps:
  - Rank errors | What a miss costs and who is hurt
  - Build set | Real cases, in slices, labelled once
  - Read outputs | Notes, failure modes, counts
  - Grade | Code check, checked judge, human sample
  - Set bar | Per slice, before the run
  - Gate | Re-run on every change
  - Watch live | Sample real use and feed failures back
```

**When you don't need all this.** For a throwaway prototype, read twenty outputs and decide. Save the full loop for a feature real users rely on.

## Worked answer

I made up every number here to show the arithmetic.

::: example title="Worked answer: how would you evaluate a lab-report reader?"
**Interviewer:** An insurer's app lets members upload any lab's report and get a plain-language summary. It is live. How would you evaluate it?

**Candidate:** "First I'd rank the errors. The worst is a wrong value on a critical test, shown with a calm explanation. A missed value comes next, since the member sees 'not found' and can ask. A clumsy sentence matters least."

::: why
Because the answer starts with harm, the interviewer already knows where the effort will go.
:::

"I'd build a golden set of 300 real reports with member details removed, labelled by a clinician. At forty fields each, that's 12,000 cases, with 12 of the fields marked critical. I'd include phone photos, unfamiliar labs and two languages, and report each slice. I'm setting my bar now: at most 1 percent of reports with a wrong critical value, and no slice above 2 percent. Code checks values and units, and people judge safety wording."

"Say the run gives 11,880 fields right, 60 wrong values and 60 misses. Precision is 99.5 percent and recall 99 percent. Both look fine, but they hide the problem. 0.995 to the power 40 is about 0.82, so if errors are independent roughly 1 report in 5 shows something wrong. Say 6 of those wrong values are critical ones, in 6 different reports. That's 2.0 percent of reports, so it fails my bar."

::: why
The candidate turns a field number into a report number before anyone asks for it.
:::

"Before guessing at a fix I'd read the 6. Suppose 4 come from phone photos, and fields are 99.7 percent right on PDFs and 96.1 on photos. I'd add a check for impossible values and units, ask for a retake when a photo is blurry, and re-run the same 300. Say critical errors fall to 1 in 300, about 0.3 percent."

**The interviewer pushes.** "You set a bar of 1 percent and you're at 0.3. So it passes?"

"No. I should have checked that 300 reports could prove that bar before I chose the number. One in 300 has a likely range of about 0.1 to 1.9 percent, which runs past 1. I need on the order of 750 reports. So I'd change the plan and grow the set. Until then I'd limit the feature, with each value shown beside the lab's own range and photo-read values marked 'check this against your report'."

::: why
That correction changes both the launch decision and the size of the set.
:::

"For the written explanation, code can't check language. I'd read 100 and label them. Say 12 really do reassure about an out-of-range value. A yes or no judge catches 9 and wrongly flags 4 of the other 88. It agrees with me 93 percent of the time, but a judge that passed everything would score 88. Its catch rate is 9 of 12, 75 percent, with a range of about 47 to 91, so I'd label more failures before trusting it."

"Every prompt or model change re-runs the set. A cheaper model ships only if critical fields and the photo slice stay within the bar. After launch I'd check 100 live outputs a week against the uploaded reports. A hundred is too few to measure a 1 percent rate, so I'd treat it as an alarm: two reports with a wrong critical value in one week and I roll back."
:::

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| Opening | "I would measure accuracy." | "I'd rank errors by harm and test hardest for the worst one." |
| Test set | "Some sample reports." | "Real reports, labelled once by an expert, sliced by photo and PDF." |
| Number | "99 percent accurate." | Gives field, critical-field and report figures, each with its sample size. |
| Judge | "A model can grade it." | "A yes or no judge per failure, checked on how many real failures it catches." |
| After launch | "We'll monitor feedback." | "We check a weekly sample, add failures back to the set, and have a pause rule with a number." |

## Mistakes to avoid

::: trap
**One accuracy number.** It can hide both the weak slice and the field that does the damage. **Fix:** report per critical field, per report and per slice.
:::

::: trap
**Grading with the examples you tuned on.** Your score will look better than it is. **Fix:** keep prompt examples out of the set and hold back a portion you never look at while tuning.
:::

::: trap
**An unchecked judge.** When a model grades a model, it can be wrong in the same direction every time. **Fix:** compare with human labels and report both catch rate and false alarms.
:::

::: trap
**A bar chosen after the run.** Once you've seen the score, it's very easy to talk yourself into a threshold it passes. **Fix:** write the bar, slices and reversal condition first.
:::

::: trap
**A frozen set.** A set built from last quarter's labs stops looking like what people upload now. **Fix:** add live failures and new labs on a schedule.
:::

## When the question changes

- **Healthcare and health data.** Keep a person in the loop for safety wording. Consent and data rules cover the golden set too, so use de-identified or made-up reports.
- **Chatbots and support.** Your set is real user messages. Success means the task got resolved, with hand-over rate and repeat contact as guardrails[^3].
- **Fraud or triage sorting.** Here the cost of each error type matters most, and you have to add rare cases to the set on purpose. See [precision and recall](#r6-technical-and-ai-fundamentals~precision-recall-and-f1).
- **Agents (models that take steps with tools).** Errors compound, so at 95 percent per step you get about 60 percent over ten[^18]. Grade the whole task and the steps, as in [lab 4](#t4-lab-agents).
- **B2B (selling to businesses).** Customers ask for eval results in security and buying reviews, so keep a clear sliced report ready.

## Practise

**Time box.** Take six to eight minutes, and end with a decision.

**Run one yourself (three evenings).** If you claim AI evals on your CV, an interviewer can ask for the data, the metric and the decision it changed, so I'd do one properly. Collect 60 to 100 reports you may use, names removed or made up, with at least ten phone photos, and write the right value for ten fields in a spreadsheet. Run them through any model, mark each field right, wrong or missed, and count. Precision is right / (right + wrong) and recall is right / all fields. Read the errors, change one thing and run the same set again. On the CV, claim only what you counted, with the sample size.

**Score yourself** from 1 to 5 on each row.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Cost of error | "I would track accuracy." | "A wrong critical value is the worst miss, so it gets the highest bar." |
| Test set | "Some examples." | "Real reports, labelled by an expert, with photo and language slices." |
| Graders | "AI grades it." | "Code for rules, a checked judge for language, people for safety." |
| Numbers and decision | "99 percent, ship it." | "Here's what the sample can prove, how I'd ship it, and what would make me pause." |

**Prompts, easy to hard.**
1. **Explain precision, recall and confidence to a head of product.** Trains plain words. (ISB BTC Handbook 2024, p.60)
2. **In a screening model, which costs more, a false alarm or a miss?** Trains ranking errors. (IIMA ProdMan PrepBook 2025-26, p.71)
3. **How would you define success metrics for an AI-oriented feature or product?** Trains separating quality from use. ([Aced question](https://www.aced.io/questions/5848/success-metrics-for-ai-oriented-feature))
4. **Which groups of AI metrics would you put first, and why?** Trains model, engagement and business metrics. (IIMA ProdMan PrepBook 2025-26, p.182)
5. **An AI feature reports time saved, adoption and impressions. What is missing?** Trains spotting the absent quality measure. (IIMB Sigma PM Casebook 2025-26, p.70)
6. **How would you evaluate a resume screener?** Trains group fairness and the cost of a missed candidate. (This guide)
7. **A support bot is right 85 percent of the time on your set. Is that good enough?** Trains asking what the misses cost. (This guide)
8. **A missed fraud claim costs Rs 40,000 and a false alarm Rs 600 of review. Set the cut-off and say what you report.** Trains cost-based thresholds. (This guide)
9. **A cheaper model passes your regression suite overall but fails the photo slice. Decide.** Trains holding a slice bar. (This guide)
10. **You own an internal AI platform that other teams build agents on. What is your strategy, and what one metric would you own?** Trains evals at platform level. ([Aced question](https://www.aced.io/questions/6611/internal-ai-platform-strategy-metrics))

## Check yourself

::: recall
Q: What is an eval, and how does it differ from a normal software test?
A: An eval is a set of real cases, a way to grade each output and a bar fixed in advance. An AI feature gives a spread of outputs, so the result is a rate with a range, where a normal test just passes or fails.
Q: Why is "99 percent accurate" not enough?
A: It doesn't tell you which fields, slices or reports are wrong. At forty fields and 99.5 percent, about 82 percent of reports have no wrong value.
Q: A judge agrees with you 93 percent of the time. Why might you distrust it?
A: If only 12 of 100 outputs fail, passing everything scores 88. Check the catch rate and false alarms.
Q: Zero wrong critical values in 300 reports. What can you claim?
A: That the true rate is below about 1 percent, and only just.
Q: When do you re-run the regression suite?
A: After every prompt, retrieval or model change.
Q: Your A/B test shows more engagement. Is the summary accurate?
A: You don't know. The test shows behaviour, so grade correctness separately.
Q: What would make you pull the feature?
A: A condition set in advance, such as critical-field errors above 1 percent in any weekly sample.
:::

## Go deeper

- IIMA ProdMan PrepBook 2025-26, p.182-184: groups of AI metrics and the pitfalls list, including shallow evals.
- [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:17:07](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1027s): error analysis, step by step.
- [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:56:28](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3388s): how to check a judge and why agreement misleads.
- [hamel.dev](https://hamel.dev/blog/posts/evals-faq): practical answers on set size and judges.
- [anthropic.com](https://anthropic.com/engineering/demystifying-evals-for-ai-agents): clear words for graders and regression evals.
- [eugeneyan.com](https://eugeneyan.com/writing/product-evals): a recipe with sample sizes and kappa, if you want the statistics behind step 6.
- Cards on [eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design) and [error analysis and judge checks](#r3-strategy-growth-and-pricing-frameworks~error-analysis-and-judge-validation).

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 6 web sources, 8 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.182-184
[^2]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:17:07](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1027s)
[^3]: ISB Software Product Management course, session 10
[^4]: [Lenny's Podcast, Kevin Weil, 00:18:16](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1096s)
[^5]: [hamel.dev](https://hamel.dev/blog/posts/evals-faq)
[^6]: IIMA ProdMan PrepBook 2025-26, p.184
[^7]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:29:39](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1779s)
[^8]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:24:04](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1444s)
[^9]: [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
[^10]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:56:28](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3388s)
[^11]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:52:16](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3136s)
[^12]: [eugeneyan.com](https://eugeneyan.com/writing/product-evals)
[^13]: [docs.ragas.io](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics)
[^14]: [Lenny's Podcast, Marily Nika, 00:18:08](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=1088s)
[^15]: [anthropic.com](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)
[^16]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:33:47](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=2027s)
[^17]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^18]: [huyenchip.com](https://huyenchip.com/2025/01/07/agents.html)
