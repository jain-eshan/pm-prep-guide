---
id: t5-lab-models
title: "Tech lab 5: Building and adapting models"
section: learn
order: 22
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Choose between prompting, retrieval, fine-tuning, a small model and buying one, and defend the choice with data, cost per task and a cut-off.
prereqs: [t2-lab-llm-rag, t3-lab-evals, b14-ai]
group: labs
tags: [fine-tuning, prompting, rag, pretraining, distillation, training-data, serving-cost, inference, precision-recall, threshold, drift, build-vs-buy, health-tech]
related: [t2-lab-llm-rag, t3-lab-evals, t6-lab-data-ml, b14-ai, prep-loop, naukri-ai-resume-evaluation, paints-challenger-ai-first, sirion-contract-leakage, cars24-phone-scan-inspection]
---

# Tech lab 5: Building and adapting models

After this page you can answer "let's fine-tune our own model" with a test, a cost per task and a condition that would change your mind. Reading takes about 20 minutes. Every number in the examples is illustrative unless a footnote gives its source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "A claims desk at an insurer reads about 200,000 hospital discharge summaries (the note a hospital writes when a patient leaves) a month. The team wants a model that tags each with a procedure category and flags the ones a senior reviewer should see. The chief technology officer (CTO) says: let's fine-tune our own model. What do you say?" Write three lines: what you would ask first, what you would try before fine-tuning, and what number would make you say yes.

The worked answer below comes back to this exact question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

There are several ways to get a model that does your job. You can ask a general model well (**prompting**), give it the facts it lacks (**retrieval**, or RAG, which fetches your documents before it answers), train it further on your examples (**fine-tuning**), train a small model of your own on labelled data, or buy a ready one. Think of hiring: brief a contractor, hand them the client's files, send them on a course in your house style, train a junior from scratch, or buy a service. A PM chooses by naming the job, measuring the cheap options first and comparing cost per finished task[^1][^2].

What gets scored:
- Whether you find what is failing before you choose a tool.
- Whether you go cheapest first and let a measured gap justify each step.
- Whether you can say what data a step needs, who labels it and what you hold back for testing.
- Whether you can estimate the running cost and see when hosting your own pays.
- Whether your metric and cut-off come from what each mistake costs.
- Whether you plan for the model changing under you.

## The approach

### 1. Name the job

Is it writing text, sorting into a fixed list (**classification**), pulling out fields, ranking or predicting a number? Tagging into 40 categories is classification. A three-line summary is generation. A rule such as "any summary that mentions ICU (intensive care) gets flagged" is neither, so check whether a rule or lookup solves it first. You are also choosing which stage to touch. Labs **pretrain** a model (teach it language from a huge pile of text) and **post-train** it to follow instructions, partly by learning which of two answers people prefer[^3]. You choose a pretrained model, adapt it and run it. <span class="badge unconfirmed">Unconfirmed</span>

Say: "Two jobs here, tagging and flagging, and they may want different tools."

### 2. Find the gap, then go cheapest first

Prompt first, with a test set of 20 or more questions with known answers. Then label each failure[^4]. A **knowledge gap** means the model lacked a fact, so retrieve it. A **behaviour gap** means it had the facts and still answered in the wrong way, so fine-tuning becomes reasonable. Exponent splits made-up answers the same way: a fact missing from training cannot be prompted away, while confused context can be fixed by better prompt design[^5]. <span class="badge unconfirmed">Unconfirmed</span>

| Option | Fixes | Needs | Main risk |
|---|---|---|---|
| Prompt with examples | Format, tone, rules | A test set | Brittle across inputs |
| RAG | Missing or changing facts | Documents and search | The wrong passage is fetched |
| Fine-tune | Style or a narrow task | About 50 or more good examples to start[^4] | Side effects, redone when the base model moves |
| Small model or classic machine learning (a classifier trained on your rows) | Cost and speed on a narrow job | Hundreds to thousands of labelled rows[^6] | Needs retraining as inputs change |
| Buy | Speed to market | A vendor and budget | Lock-in |

The label counts for small models are rough rules that depend on the task. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> A common default is to use a general model, ground it in your data, fine-tune only if you have the people and data, and never train your own[^7]. Fine-tuning earns its place when you hold data a general model lacks and a test that proves the gain[^2]. **Distillation**, training a small model on a large model's outputs, can cut cost, but check the provider's terms first[^8].

```diagram
type: funnel
title: Climb only when the cheaper step fails the test set
steps:
  - Rule or lookup | Solves it? Stop here.
  - Prompt plus examples | Passes the test set? Ship.
  - Add retrieval | Failures are missing facts
  - Fine-tune or small model | Failures are behaviour, and you have labelled data
  - Train or buy a specialised model | High steady volume and a stable task
```

Say: "I would prompt first on a test set, and climb only for a failure I can name."

### 3. Count the data before you promise

Ask whether you have the data, whether it is labelled, who labels it and whether you may use it. Past summaries exist, but their tags may be messy and they hold health data. Plan one clinician's labels with a written guide, a second person checking a sample, and removal of personal details. Split the rows three ways: train on one, tune on another and keep a third untouched as the **test set**[^4]. Otherwise you cannot tell learning from memorising (**overfitting**). Watch for **leakage**, information in training that will not exist when the model is used, such as a final billing code. Chip Huyen puts better data and prompts ahead of the newest technique[^9].

Say: "How many clean labelled summaries do we really have, and who is allowed to see them?"

### 4. Work out the cost per task

A **token** is a small chunk of text, and you pay per million, in and out[^10]. **Cost per task** is that plus retrieval, review and engineering time, divided by tasks done[^10]. <span class="badge unconfirmed">Unconfirmed</span> Output tokens cost several times input tokens, repeated input that is **cached** (stored and reused) costs a fraction, and jobs run in batches can be discounted. Prices change, so check the current page[^11].

Assume 1,800 tokens in and 150 out, Rs 25 per million in and Rs 125 per million out, with 1,200 of the input cached at a tenth of the price. Input is 600 full tokens plus 120 for the cached ones, so Rs 0.018. Output is about Rs 0.019. That is about Rs 0.04 a task, or Rs 7,400 for 200,000 (Rs 12,800 without caching). Hosting your own means a server paid for busy or idle, plus an engineer: assume Rs 330,000 a month. It breaks even near 9 million tasks a month.

Say: "Cost per finished task for both, and the volume where they cross."

### 5. Set the metric and cut-off from what each mistake costs

For the flag, a missed case costs far more than a false alarm. Assume a miss costs Rs 40,000 and a false alarm Rs 600 of reviewer time. Then flag when the chance it needs review is above 600 / (40,000 + 600), about 1.5 percent. Report **precision** (of those flagged, the share that needed it) and **recall** (of those that needed it, the share flagged) at that cut-off, not accuracy[^12].

The cut-off needs a model that gives a score you have checked: of cases scored near 1.5 percent, about that share should really need review. A prompted model usually answers yes or no, so there you compare prompts by total error cost. <span class="badge synthesis">Guide's synthesis</span>

Say: "A miss costs about 67 times a false alarm, so I lean towards flagging."

### 6. Plan for the model to change

Inputs drift (a new hospital template), and providers update or retire models. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span> Keep the test set as a gate, version the prompt and the model, run a new version in **shadow mode** (it answers, nobody sees it) before switching, and keep a way back. A model that wins a public benchmark can still break your product[^7].

Say: "Every model change passes the same test before a reviewer sees it."

### 7. Decide, and say what would change your mind

Commit to the cheapest option that passes. Name the evidence that would make you climb and the one that would make you reverse. IIMA's list of AI pitfalls is a good check: cost per request against revenue, tests that match real use, **lock-in** (depending on one provider) and a demo that fails at scale[^13].

Say: "Prompt now, and here is the number that would make me train something."

**When not to do any of this.** If a rule or lookup solves it, or a vendor already sells it at a price you accept, stop there. <span class="badge synthesis">Guide's synthesis</span>

## Worked answer

This answer was written with AI and has not yet been reviewed. Its numbers are invented to show the arithmetic.

::: example title="Worked answer: should we fine-tune our own model?"
**Interviewer:** A claims desk at an insurer reads about 200,000 hospital discharge summaries a month. The team wants each tagged with a procedure category and the risky ones flagged for a senior reviewer. The CTO says: let's fine-tune our own model. What do you say?

**Candidate:** "These are two jobs: tagging into about 40 categories, and a flag where a miss is expensive. What is failing today? If people read everything by hand, no model is failing yet. So I would start with a prompt and a few examples on 100 summaries, personal details removed and labelled by a clinician, and measure tag accuracy, recall and precision. That takes days. A hundred summaries hold few risky cases, so I would add more of those before trusting recall."

::: why
It splits the job and tries the cheapest thing on a test set that any later option will also need.
:::

"Say tags are 82 percent right and most misses are rare procedures written in local abbreviations. That is a knowledge gap, so I would retrieve the hospital's abbreviation list. A fine-tune would be for a behaviour gap, such as tags in the wrong format."

"On cost, assume one call does both jobs, with 1,800 tokens in and 150 out, Rs 25 and Rs 125 per million, and 1,200 input tokens cached. The model costs about Rs 7,400 a month. Retrieval adds input I have not counted, but even doubling the input keeps it far below the assumed Rs 330,000 for hosting our own. Reviewer time is the real bill: at an assumed Rs 600 each, just 1,000 false alarms is Rs 6 lakh. For the flag, assume a miss costs Rs 40,000, which against Rs 600 means I would flag anything above about 1.5 percent."

**The interviewer pushes.** "You want to flag above 1.5 percent, and you are launching with a prompt. Where does the prompt get a percentage from?"

"It does not, not one I can trust. I mixed up the rule I want with the tool I have. At launch I would word the prompt to flag when in doubt, then score each version on the labelled set as misses times Rs 40,000 plus false alarms times Rs 600, and ship the version with the lowest total. A true 1.5 percent cut-off waits for a classifier that gives a score, checked against real outcomes."

::: why
The correction changes how the launch version is judged and gives a new reason to build the classifier.
:::

"My decision: ship prompt plus retrieval into the reviewer queue, keep a person on every flag and gate each change on the test set. If tag accuracy stays under 90 percent after retrieval and we hold 1,000 clean labels, I would train a small classifier before fine-tuning a large model, since it is cheaper to run and easier to explain. I would say yes to a fine-tune only if that classifier also stays under 90 percent. If the labels prove too inconsistent, I drop that. I would look at hosting our own if volume neared 9 million or a privacy rule kept the data inside."
:::

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| Opening | "Fine-tuning will make it accurate." | "Which job, and what is failing?" |
| Order | Jumps to the biggest option. | Cheapest first, each step earned by a measured gap. |
| Data | "We have lots." | Clean labels, who made them, the split and consent. |
| Cost | "Our own model is cheaper per token." | Cost per task and the volume where the options cross. |
| Metric | "Accuracy." | Recall and precision, weighted by the cost of each mistake. |
| Close | "Try it and see." | Ship this, climb if X, reverse if Y. |

## Mistakes to avoid

::: trap
**Fine-tuning to add knowledge.** It still gets facts wrong and needs retraining to update. **Fix:** retrieve facts and fine-tune behaviour.
:::

::: trap
**Choosing on price per token.** A cheap model that needs retries and heavy review costs more. **Fix:** compare cost per correct, finished task.
:::

::: trap
**Training and testing on the same rows.** The score looks excellent and real use disappoints. **Fix:** set the test rows aside first and remove near copies.
:::

::: trap
**Leakage.** A field that exists only after the outcome predicts the outcome. **Fix:** check that each input exists when the model is used.
:::

::: trap
**Hosting your own for pride.** Server and engineer cost the same when idle. **Fix:** work out the break-even volume.
:::

## When the question changes

- **Healthcare and health data.** Consent comes before modelling, and data may have to stay inside your own systems, which can push you to a small hosted model even when a vendor is cheaper. Keep a clinician on labels and a person on high-risk flags.
- **Indian languages and Tier 2 and 3.** Public models are weaker on some Indian languages and mixed scripts. Test that slice first; it may justify a fine-tune, with fluent people labelling.
- **Fintech and fraud.** Bad cases are rare and costly, so the cut-off and review queue matter more than the model family. Keep rules for known patterns[^14]. See [lab 6](#t6-lab-data-ml).
- **Startups with no data.** Do not train. Marily Nika's advice for an early idea is to fake the model in a prototype and test demand first[^15].
- **On a device with no network.** Size and power decide, so a small model is the option. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

## Practise

**Time box.** Six to eight minutes, ending in a decision.

**Build it (two evenings).** Write 100 made-up discharge-style notes with a yes or no flag each, decided by a rule you can state, about a fifth of them yes. Hold back 30. Run those through any model with your rule as the prompt, once with no examples and once with three. Count caught, missed and false alarms, and work out cost per 1,000 notes. If you can code, add a small word-count classifier as a third option. You can then claim a comparison, and you must say that 100 made-up notes prove nothing about real claims. <span class="badge synthesis">Guide's synthesis</span>

**Score yourself** from 1 to 5 on each row.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Diagnosis | "Fine-tuning will help." | "I read the failures: missing facts or wrong behaviour." |
| Data | "We have a lot." | "Clean labels, who made them, the split, consent." |
| Cost | "Hosting our own is cheaper." | "Cost per task, break-even volume, review time." |
| Decision | "Accuracy first, then see." | "A cut-off from error costs, a trigger to climb and one to reverse." |

**Prompts, easy to hard.**
1. **Explain supervised learning to a colleague in one paragraph.** Trains plain words. (XLRI Prometheus PM Casebook 2025, p.20)
2. **In an AI screen, which costs more, a false alarm or a miss?** Trains ranking errors. (IIMA ProdMan PrepBook 2025-26, p.71)
3. **What do you try first for an AI feature, and what risks do you raise?** Trains the order of options. (IIMA ProdMan PrepBook 2025-26, p.180-181, p.184)
4. **How would you handle hallucinations in a generative AI model deployed to users?** Trains diagnosis. ([Aced question](https://www.aced.io/questions/5611/handle-hallucinations-deployed-ai-model))
5. **How would you adapt a generative AI model to perform well in a specific domain?** Trains the choice of lever. ([Aced question](https://www.aced.io/questions/5608/adapt-gen-ai-model-for-domain))
6. **Build or buy a transcription feature?** Trains cost per task and a switch trigger. (This guide)
7. **A miss costs Rs 90,000 and a false alarm Rs 1,500. Set the cut-off and explain it to a reviewer.** Trains threshold arithmetic. (This guide)
8. **Your provider retires your model in 60 days. Plan the move.** Trains testing, shadow mode and a way back. (This guide)
9. **A model that predicts hospital readmission scores 97 percent. Which inputs would you check?** Trains leakage. (This guide)
10. **Design an inference batching system for one GPU (the chip that runs models) that handles up to 100 inputs a batch while users wait.** Trains serving trade-offs. ([Aced question](https://www.aced.io/questions/5780/inference-batching-system))

## Check yourself

::: recall
Q: What are the five options, cheapest first?
A: Rule or lookup, prompt, prompt plus retrieval, fine-tune or small model, train or buy a specialised one.
Q: Knowledge gap or behaviour gap?
A: A missing fact is knowledge, so retrieve. Facts present but answered wrongly is behaviour, so prompt harder or fine-tune.
Q: Before agreeing to a fine-tune, what do you ask?
A: What fails, on which test set, how many clean labels exist, who may use them and what score would justify it.
Q: Why not compare price per million tokens?
A: The cost that matters is per correct, finished task, with retries and review.
Q: A miss costs Rs 40,000 and a false alarm Rs 600. Where is the cut-off?
A: 600 / 40,600, about 1.5 percent, provided the model gives a score you have checked.
Q: What is leakage?
A: An input that will not exist at prediction time, such as a final billing code.
Q: When does hosting your own win?
A: When steady volume makes the fixed server and engineer cost lower than paying per task.
:::

## Go deeper

- IIMA ProdMan PrepBook 2025-26, p.180-184: the options and pitfalls of AI products, before step 2.
- [developers.openai.com](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy): context against behaviour, and when to fine-tune.
- [eugeneyan.com](https://eugeneyan.com/writing/llm-patterns): patterns for adapting and testing language model systems.
- [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing): how input, output, cached and batch prices relate. Check it fresh.
- [Lenny's Podcast, Kevin Weil, 00:23:58](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1438s): the case for tuning on your own data with your own tests.
- [Lenny's Podcast, Marily Nika, 00:14:42](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=882s): faking the model before training one.
- Cards on [build, prompt, RAG or fine-tune](#r3-strategy-growth-and-pricing-frameworks~build-prompt-rag-or-fine-tune) and [bias, variance and overfitting](#r6-technical-and-ai-fundamentals~bias-variance-and-overfitting).

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 5 web sources, 4 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 6 items in this module
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.180-184
[^2]: [Lenny's Podcast, Kevin Weil, 00:23:58](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1438s)
[^3]: [Lenny's Podcast, Chip Huyen, 00:16:53](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=1013s)
[^4]: [developers.openai.com](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
[^5]: [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
[^6]: XLRI Prometheus PM Casebook 2025, p.20
[^7]: ISB Software Product Management course, session 10
[^8]: [eugeneyan.com](https://eugeneyan.com/writing/llm-patterns)
[^9]: [Lenny's Podcast, Chip Huyen, 00:04:40](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=280s)
[^10]: [help.openai.com](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
[^11]: [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)
[^12]: [developers.google.com](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)
[^13]: IIMA ProdMan PrepBook 2025-26, p.184
[^14]: IIMA ProdMan PrepBook 2025-26, p.71
[^15]: [Lenny's Podcast, Marily Nika, 00:14:42](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=882s)
