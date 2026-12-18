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
summary: How to choose between prompting, retrieval, fine-tuning, a small model and buying one, and how to back the choice with data, cost per task and a cut-off.
prereqs: [t2-lab-llm-rag, t3-lab-evals, b14-ai]
group: labs
tags: [fine-tuning, prompting, rag, pretraining, distillation, training-data, serving-cost, inference, precision-recall, threshold, drift, build-vs-buy, health-tech]
related: [t2-lab-llm-rag, t3-lab-evals, t6-lab-data-ml, b14-ai, prep-loop, naukri-ai-resume-evaluation, paints-challenger-ai-first, sirion-contract-leakage, cars24-phone-scan-inspection]
---

# Tech lab 5: Building and adapting models

"Let's fine-tune our own model" sounds ambitious, and it's hard to push back on if you don't know what the alternatives are. I think you can answer it well with three numbers: how often the cheaper option fails, what each finished task costs, and what result would change your mind. This page shows where those come from, and takes about 20 minutes to read. As in the other labs, numbers in the examples are made up unless a footnote gives a source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "A claims desk at an insurer reads about 200,000 hospital discharge summaries (the note a hospital writes when a patient leaves) a month. The team wants a model that tags each with a procedure category and flags the ones a senior reviewer should see. The chief technology officer (CTO) says: let's fine-tune our own model. What do you say?" Write three lines: what you would ask first, what you would try before fine-tuning, and what number would make you say yes.

The worked answer below uses this exact question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

There are several ways to get a model that does your job. You can ask a general model well (**prompting**), give it the facts it lacks (**retrieval**, or RAG, which fetches your documents before it answers), train it further on your examples (**fine-tuning**), train a small model of your own on labelled data, or buy a ready one. It's a lot like hiring: you can brief a contractor, hand them the client's files, send them on a course in your house style, train a junior from scratch, or buy a service. To choose, name the job, measure the cheap options first and compare cost per finished task[^1][^2].

They're listening for whether you:
- find out what is failing before you choose a tool.
- go cheapest first, and move up only when you've measured a gap.
- can say what data a step needs, who labels it and what you hold back for testing.
- can estimate the running cost and see when hosting your own pays.
- take your metric and cut-off from what each mistake costs.
- plan for the model changing under you.

## The approach

### 1. Name the job

Is it writing text, sorting into a fixed list (**classification**), pulling out fields, ranking or predicting a number? Tagging into 40 categories is classification. A three-line summary is generation. A rule such as "any summary that mentions ICU (intensive care) gets flagged" is neither, so check whether a rule or lookup solves it first.

It also helps to know which stage you'd be touching. Labs **pretrain** a model (teach it language from a huge pile of text) and **post-train** it to follow instructions, partly by learning which of two answers people prefer[^3]. You come in after that: you choose a pretrained model, adapt it and run it.

You could say: "There are two jobs here, tagging and flagging, and they may want different tools."

### 2. Find the gap, then go cheapest first

Prompt first, with a test set of 20 or more questions with known answers. Then label each failure[^4]. If the model lacked a fact, that's a **knowledge gap**, so retrieve it. If it had the facts and still answered in the wrong way, that's a **behaviour gap**, and fine-tuning becomes reasonable. Exponent splits made-up answers the same way: a fact missing from training can't be prompted away, while confused context can be fixed by better prompt design[^5].

| Option | Fixes | Needs | Main risk |
|---|---|---|---|
| Prompt with examples | Format, tone, rules | A test set | Brittle across inputs |
| RAG | Missing or changing facts | Documents and search | The wrong passage is fetched |
| Fine-tune | Style or a narrow task | About 50 or more good examples to start[^4] | Side effects, redone when the base model moves |
| Small model or classic machine learning (a classifier trained on your rows) | Cost and speed on a narrow job | Hundreds to thousands of labelled rows[^6] | Needs retraining as inputs change |
| Buy | Speed to market | A vendor and budget | Lock-in |

Treat the label counts for small models as rough, because they depend on the task. A common default is to use a general model, ground it in your data, fine-tune only if you have the people and data, and never train your own[^7]. Fine-tuning is worth it when you hold data a general model lacks and have a test that proves the gain[^2]. **Distillation**, training a small model on a large model's outputs, can cut cost, but check the provider's terms first[^8].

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

You could say: "I'd prompt first on a test set, and climb only for a failure I can name."

### 3. Count the data before you promise

Ask whether you have the data, whether it's labelled, who labels it and whether you may use it. In this case past summaries exist, but their tags may be messy and they hold health data. I'd plan for one clinician's labels with a written guide, a second person checking a sample, and removal of personal details.

Split the rows three ways: train on one, tune on another and keep a third untouched as the **test set**[^4]. Otherwise you can't tell learning from memorising (**overfitting**). Watch for **leakage** too, which is information in training that won't exist when the model is used, such as a final billing code. All of this is dull work, but Chip Huyen puts better data and prompts ahead of the newest technique[^9].

You could ask: "How many clean labelled summaries do we really have, and who is allowed to see them?"

### 4. Work out the cost per task

A **token** is a small chunk of text, and you pay per million, in and out[^10]. **Cost per task** is that plus retrieval, review and engineering time, divided by tasks done[^10]. Output tokens cost several times input tokens, repeated input that is **cached** (stored and reused) costs a fraction, and jobs run in batches can be discounted. Prices change often, so look at the provider's page before you quote one[^11].

Here's the sum for the claims desk. Assume 1,800 tokens in and 150 out, Rs 25 per million in and Rs 125 per million out, with 1,200 of the input cached at a tenth of the price. Input is 600 full tokens plus 120 for the cached ones, so Rs 0.018. Output is about Rs 0.019. That's about Rs 0.04 a task, or Rs 7,400 for 200,000 (Rs 12,800 without caching).

Hosting your own means paying for a server whether it's busy or idle, plus an engineer. Assume Rs 330,000 a month, and it breaks even near 9 million tasks a month.

You could say: "I'd compare cost per finished task for both, and find the volume where they cross."

### 5. Set the metric and cut-off from what each mistake costs

For the flag, a missed case costs far more than a false alarm. Assume a miss costs Rs 40,000 and a false alarm Rs 600 of reviewer time. Then flag when the chance it needs review is above 600 / (40,000 + 600), about 1.5 percent. At that cut-off, report **precision** (of those flagged, the share that needed it) and **recall** (of those that needed it, the share flagged), and leave accuracy out[^12].

A cut-off like this only works if the model gives a score you have checked: of cases scored near 1.5 percent, about that share should really need review. A prompted model usually answers yes or no, so there you compare prompts by total error cost.

You could say: "A miss costs about 67 times a false alarm, so I'd lean towards flagging."

### 6. Plan for the model to change

Your inputs will drift (a new hospital template), and providers update or retire models. Keep the test set as a gate, and version the prompt and the model. Run a new version in **shadow mode** (it answers, nobody sees it) before switching, and keep a way back. A model that wins a public benchmark can still break your product[^7].

You could say: "Every model change passes the same test before a reviewer sees it."

### 7. Decide, and say what would change your mind

Commit to the cheapest option that passes. Then say what evidence would make you climb, and what would make you reverse. I'd run through IIMA's list of AI pitfalls before finishing: cost per request against revenue, tests that match real use, **lock-in** (depending on one provider) and a demo that fails at scale[^13].

You could say: "Prompt now, and here's the number that would make me train something."

**When not to do any of this.** If a rule or lookup solves it, or a vendor already sells it at a price you accept, stop there.

## Worked answer

I made up the numbers to show the arithmetic.

::: example title="Worked answer: should we fine-tune our own model?"
**Interviewer:** A claims desk at an insurer reads about 200,000 hospital discharge summaries a month. The team wants each tagged with a procedure category and the risky ones flagged for a senior reviewer. The CTO says: let's fine-tune our own model. What do you say?

**Candidate:** "These are two jobs: tagging into about 40 categories, and a flag where a miss is expensive. What's failing today? If people read everything by hand, no model is failing yet. So I'd start with a prompt and a few examples on 100 summaries, personal details removed and labelled by a clinician, and measure tag accuracy, recall and precision. That takes days. A hundred summaries hold few risky cases, so I'd add more of those before trusting recall."

::: why
The candidate splits the job, and tries the cheapest thing on a test set that any later option will need anyway.
:::

"Say tags are 82 percent right and most misses are rare procedures written in local abbreviations. That's a knowledge gap, so I'd retrieve the hospital's abbreviation list. I'd fine-tune for a behaviour gap, such as tags in the wrong format."

"On cost, assume one call does both jobs, with 1,800 tokens in and 150 out, Rs 25 and Rs 125 per million, and 1,200 input tokens cached. The model costs about Rs 7,400 a month. Retrieval adds input I haven't counted, but even doubling the input keeps it far below the assumed Rs 330,000 for hosting our own. Reviewer time is the real bill: at an assumed Rs 600 each, just 1,000 false alarms is Rs 6 lakh. For the flag, assume a miss costs Rs 40,000, which against Rs 600 means I'd flag anything above about 1.5 percent."

**The interviewer pushes.** "You want to flag above 1.5 percent, and you're launching with a prompt. Where does the prompt get a percentage from?"

"It doesn't, or at least not one I can trust. I mixed up the rule I want with the tool I have. At launch I'd word the prompt to flag when in doubt, then score each version on the labelled set as misses times Rs 40,000 plus false alarms times Rs 600, and ship the version with the lowest total. A true 1.5 percent cut-off waits for a classifier that gives a score, checked against real outcomes."

::: why
That correction changes how the launch version is judged, and gives a new reason to build the classifier.
:::

"So I'd ship prompt plus retrieval into the reviewer queue, keep a person on every flag and gate each change on the test set. If tag accuracy stays under 90 percent after retrieval and we hold 1,000 clean labels, I'd train a small classifier before fine-tuning a large model, since it's cheaper to run and easier to explain. I'd say yes to a fine-tune only if that classifier also stays under 90 percent. If the labels prove too inconsistent, I'd drop that. I'd look at hosting our own if volume neared 9 million or a privacy rule kept the data inside."
:::

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| Opening | "Fine-tuning will make it accurate." | "Which job, and what is failing?" |
| Order | Jumps to the biggest option. | Goes cheapest first, and moves up only for a measured gap. |
| Data | "We have lots." | Says how many clean labels there are, who made them, the split and the consent. |
| Cost | "Our own model is cheaper per token." | Compares cost per task and finds the volume where the options cross. |
| Metric | "Accuracy." | Recall and precision, weighted by the cost of each mistake. |
| Close | "Try it and see." | "Ship this, climb if X happens, reverse if Y does." |

## Mistakes to avoid

::: trap
**Fine-tuning to add knowledge.** It still gets facts wrong, and you have to retrain it to update them. **Fix:** retrieve facts and fine-tune behaviour.
:::

::: trap
**Choosing on price per token.** A cheap model that needs retries and heavy review can cost you more in the end. **Fix:** compare cost per correct, finished task.
:::

::: trap
**Training and testing on the same rows.** The score looks excellent, and then real use disappoints. **Fix:** set the test rows aside first and remove near copies.
:::

::: trap
**Leakage.** If a field exists only after the outcome, of course it predicts the outcome. **Fix:** check that each input exists when the model is used.
:::

::: trap
**Hosting your own for pride.** You pay for the server and the engineer even when they're idle. **Fix:** work out the break-even volume.
:::

## When the question changes

- **Healthcare and health data.** Sort out consent before you model anything. Data may have to stay inside your own systems, which can push you to a small hosted model even when a vendor is cheaper. Keep a clinician on labels and a person on high-risk flags.
- **Indian languages and Tier 2 and 3.** Public models are weaker on some Indian languages and mixed scripts. Test that slice first. It may justify a fine-tune, with fluent people labelling.
- **Fintech and fraud.** Bad cases are rare and costly, so the cut-off and review queue matter more than the model family. Keep rules for known patterns[^14]. See [lab 6](#t6-lab-data-ml).
- **Startups with no data.** Don't train yet. Marily Nika's advice for an early idea is to fake the model in a prototype and test demand first[^15].
- **On a device with no network.** You're limited by size and power, so you'll need a small model.

## Practise

**Time box.** Take six to eight minutes, and end with a decision.

**Compare two prompts yourself (two evenings).** Write 100 made-up discharge-style notes with a yes or no flag each, decided by a rule you can state, about a fifth of them yes. Hold back 30. Run those through any model with your rule as the prompt, once with no examples and once with three. Count caught, missed and false alarms, and work out cost per 1,000 notes. If you can code, add a small word-count classifier as a third option. You can then say you've run a comparison, as long as you also say that 100 made-up notes prove nothing about real claims.

**Score yourself** from 1 to 5 on each row.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Diagnosis | "Fine-tuning will help." | "I read the failures to see if it was missing facts or behaving wrongly." |
| Data | "We have a lot." | "Here's how many clean labels we have, who made them, how I'd split them and what consent covers." |
| Cost | "Hosting our own is cheaper." | "Here's the cost per task with review time, and the volume where hosting breaks even." |
| Decision | "Accuracy first, then see." | "The cut-off comes from what errors cost, and I've got one trigger to climb and one to reverse." |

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
A: If a fact is missing, it's a knowledge gap, so retrieve it. If the facts were there and it still answered wrongly, it's behaviour, so prompt harder or fine-tune.
Q: Before agreeing to a fine-tune, what do you ask?
A: What fails, on which test set, how many clean labels exist, who may use them, and what score would justify it.
Q: Why not compare price per million tokens?
A: Because what you pay for is each correct, finished task, and that includes retries and review.
Q: A miss costs Rs 40,000 and a false alarm Rs 600. Where is the cut-off?
A: 600 / 40,600, about 1.5 percent, provided the model gives a score you have checked.
Q: What is leakage?
A: An input that will not exist at prediction time, such as a final billing code.
Q: When does hosting your own win?
A: When steady volume makes the fixed server and engineer cost lower than paying per task.
:::

## Go deeper

- IIMA ProdMan PrepBook 2025-26, p.180-184: the options and pitfalls of AI products. I'd read it before step 2.
- [developers.openai.com](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy): context against behaviour, and when to fine-tune.
- [eugeneyan.com](https://eugeneyan.com/writing/llm-patterns): patterns for adapting and testing language model systems.
- [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing): how input, output, cached and batch prices relate.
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
