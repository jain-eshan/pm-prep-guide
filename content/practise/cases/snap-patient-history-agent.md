---
id: snap-patient-history-agent
slug: snap-patient-history-agent
title: "Design an AI agent that summarises a patient's medical history"
section: practise
group: cases
order: 16
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "An AI design case reported at Snap, set in an Indian hospital network: design a system that summarises a patient's records for a doctor, with the checks that keep it safe."
prereqs: [b2-product-design, b14-ai, i19-healthcare-pharma]
related: [b2-product-design, b14-ai]
tags: [case, ai, agents, healthcare, evals, trust]
type: design
question_type: design
industry: i19-healthcare-pharma
companies: [Snap]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Design an AI agent that summarises a patient's medical history

In 30 minutes you practise designing an AI system for doctors with a bounded job, a check before anything reaches them and a clear line on what it must never do. Answer out loud before you read past the prompt. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "The chief medical officer of our hospital network asked me this morning: design a system for a healthcare agent that summarises a patient's medical history."

**Setting.** Reported at Snap as a PM interview question.[^1] This version places it in a private hospital network in India. Give yourself 30 minutes, the length of a typical campus case. The [Healthcare and pharma brief](#i19-healthcare-pharma) and the [AI module](#b14-ai) give you the background.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| The company | A private hospital network in India, 24 hospitals across 8 cities, Tier 1 and Tier 2 |
| What the network wants | Less time spent reviewing records before a consult, with no rise in clinical errors or privacy incidents |
| Who the user is | "That is for you to decide. Leadership's first ask is for the doctors" |
| Doctor load | About 40 patients a day per outpatient doctor, in 7-minute slots. About 60% are returning patients |
| Review time today | About 3 to 4 minutes per returning patient, from a small internal time study |
| The records | An electronic medical record (EMR) system in most hospitals. Outside reports arrive as scanned PDFs, photos, handwritten prescriptions and WhatsApp files; about 30% of documents are scans or photos. Mostly English, with some regional-language handwriting |
| National health ID | About 4 in 10 patients have one linked |
| Training data | The network's own records and patient uploads. No labelled training set |
| Error data | None. No audit exists. "How would you find out?" |
| Team and time | 6 engineers, 1 machine learning (ML) engineer, 1 designer, 2 part-time clinical advisors. 6 months to a pilot in 2 hospitals |
| Budget | "Reasonable. Show me what you would spend it on" |
| Cost (only if asked) | A returning patient's file runs about 20 pages. Reading a page costs about ₹0.50 and writing a summary about ₹2. A doctor's time is worth about ₹40 a minute to the network |
| Cloud or on-premise | "Your call." Hold the flip below until solutions |

**Follow-up questions, one at a time.**

1. While they describe the solution: "Hold on. The doctor has seven minutes and forty patients. Why would she trust this?"
2. Once they pick: "A doctor opens a returning patient. Walk me through what happens until the summary shows. What does the model return, and what is checked before she sees it?"
3. In metrics: "How does that number go up while the product gets worse?"

**Change one constraint.**

- In the solution stage: "Legal says patient documents cannot leave our premises. No external model API (application programming interface). What changes?" A strong candidate keeps the pipeline, moves the model inside the network or the region, reruns the evals before switching and names the accuracy it may lose. A weak one says the vendor is compliant, so nothing changes.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you can design an AI system with a bounded job, a check before anything reaches the doctor and a clear line on what it must never do. And whether you weigh the different ways a medical summary can be wrong by what each costs a patient.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Who is this for, what does the network want, and does the agent only read or also act? | About a tenth |
| Goal | What one outcome tells the network this worked? | About a twentieth |
| Users | Which doctor, at which moment, loses the most time to records? | About a sixth |
| Problems | What happens in the minute before the doctor opens the file, and what can go wrong there? | About a sixth |
| The system | What goes in, what does the model return, what is checked, and what does the doctor see? | About a third |
| Metrics and risks | What is my one number, and what audit tells me it is safe? | About a sixth |
| Close | Would the chief medical officer know what the doctor sees, what is checked and what stops the pilot? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Which moment | Emergency, ward handoff, referral, the patient, or a returning outpatient visit | A moment with high volume and a clear time loss, where a wrong summary can still be checked |
| How open the AI is | An "ask the chart anything" chat, or a fixed summary format | A bounded output you can test against a labelled set, said with what you give up |
| What the model returns | A paragraph of prose, or typed facts with a source for each | Output a program can check before the doctor sees it, with conflicts shown instead of resolved |
| How you prove it is safe | A disclaimer, a demo on a few charts, or a sized eval and a live audit | A test set labelled by clinicians, a pass bar on critical items, and a stop rule once live |

### 4. Numbers worth reaching for

- Review time a doctor spends a day: patients a day x share returning x minutes per review. Compare it with total consult time.
- A target with a reason: how long it takes to read a summary and check one or two sources, against today's review time.
- Eval size: how many charts with zero misses you need before you can claim a low miss rate. Zero misses in N charts bounds the true rate at roughly 3 divided by N.
- Cost per summary: pages per patient x cost to read a page, plus the cost to write the summary, set against the value of the doctor minutes saved.

### 5. Where strong answers tend to land

Strong answers tend to pick one doctor at one moment where time is lost and a wrong summary can still be caught, and they keep the AI's job narrow enough to test. They rank the ways a summary can be wrong by the harm each does to a patient, and put a check in front of the worst. They say what the doctor sees when the system is unsure, and keep a fallback that needs no AI. They refuse to let a disclaimer stand in for a safety plan.

### 6. Traps

- Guarding only against invented text: list every way a summary can be wrong and say which one costs a patient most.
- Assuming clean digital records: a third of documents are scans or photos. Say what happens to a page the system cannot read.
- "We use RAG (retrieval-augmented generation) and an LLM (large language model)": say what each step returns and what is checked, in order.
- A North Star of adoption or satisfaction: it can rise while errors rise. Pair a speed metric with a clinician audit.
- A threshold with no derivation: say where the number comes from, or use a stop rule tied to a specific miss.

### 7. Check yourself after you try it

- Did I ask what the network wants and who the user is before designing?
- Did I say why this needs AI, rather than a plain timeline of records?
- Did I name the worst error, and say why it beats the others?
- Could I walk through what the model returns and what is checked before the doctor sees it?
- Did I say what the agent must never do?
- Did I size the test set, and say what result in the pilot would stop it?
- When the external API was ruled out, did I keep the design and change only the hosting?
:::

## Score yourself

This is an AI product design case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric), plus one row from the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| User-centricity | "Doctors are busy, so summaries help them" | One doctor, one moment, a problem sentence with no fix inside, and the volume that makes it worth solving |
| Product taste | One model call that summarises everything | Options that fail for different reasons, a bounded pick, a fallback and a cut list |
| Business acumen | Never mentions cost or the network's goal | Ties the design to review time and safety, with a rough cost per summary set against minutes saved |
| Failure mode awareness | Adds a disclaimer and "a human reviews it" | Names the errors that would hurt a patient most before being asked, each with a check |
| Communication | Restarts the design when the API is ruled out | Keeps the design steady when a constraint changes, and says what the change costs |

::: sources
Built on:
- Aced question 5674
Cited: 1 web source, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::

[^1]: Aced question 5674, [aced.io](https://www.aced.io/questions/5674/design-ai-healthcare-agent)
