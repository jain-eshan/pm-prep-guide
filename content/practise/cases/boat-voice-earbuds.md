---
id: boat-voice-earbuds
slug: boat-voice-earbuds
title: "Design a voice AI assistant built into boAt earbuds"
section: practise
group: cases
order: 14
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A boAt design case: add a voice AI assistant to budget earbuds for Indian buyers, from who uses it to what happens when it gets a request wrong."
prereqs: [b2-product-design, b14-ai, i21-devices-hardware-wearables]
related: [b2-product-design, b14-ai]
tags: [case, audio, wearables, voice, ai, hinglish, cost]
type: design
question_type: design
industry: i21-devices-hardware-wearables
companies: [boAt]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Design a voice AI assistant built into boAt earbuds

Every answer an artificial intelligence (AI) assistant gives costs money, and this one has to live inside a ₹1,200 product. You'll practise designing an AI feature that can pay for itself. It takes 30 minutes, plus about 10 to score. Answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "boAt is adding a built-in voice AI assistant to its earbuds. You are the PM. Design the product. boAt sells earbuds from about ₹1,200 to ₹2,500. You have 8 engineers, 2 designers and 1 data scientist, and six months to a pilot."

**Setting.** boAt, the Indian audio brand. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. To see what a value earbud earns per pair, read the [Devices, hardware and wearables brief](#i21-devices-hardware-wearables).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case.

| If they ask about | Tell them |
|---|---|
| The goal | Repeat purchase: 22% of buyers buy another boAt product within 2 years. Leadership wants 30% for buyers who get this feature |
| Market and language | India only. About 40% of buyers live outside the top eight cities, and many prefer a Hindi and English mix |
| The model | A third-party model called over an API (application programming interface), no in-house model |
| Cost | About ₹0.4 a query. No pair may run at a loss. A price rise of up to about ₹100 on the pair is acceptable |
| Expected use | A heavy user would make about 10 requests a day |
| What the earbuds do today | Touch controls, and a long press that calls the phone's own assistant |
| Who uses that assistant | Give only if asked: about 10% of owners use it even once a month |
| Hardware | Give only as the changed constraint. Until then: "Assume today's earbuds" |

**Follow-up questions, one at a time.**

1. In solutions: "Take one request, 'tell my mother I will be late'. What happens between the words leaving the user's mouth and the action, and what happens when it is wrong?"
2. After the build plan: "The chief financial officer says nobody paying for a budget pair will pay a monthly subscription on top. What now?"
3. In metrics, as a callback: "You heard that 40% of buyers live outside the top eight cities. Where is that in your numbers?"

**Change one constraint.**

- After the pick: "The hardware lead says the earbud gets no chip and no internet of its own this generation. It pairs to the phone only." A strong candidate shows the plan still works, points out the new risk (the phone app must stay alive in the background) and makes sure the user hears it when something fails.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

The sum comes first here: what does each AI query cost, against the price of the product? The interviewer also wants you to say exactly which job the AI does, and what stops a wrong output from reaching the user.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and plan | What does boAt want, where, and what does a query cost? | About a tenth |
| Cost check | What would heavy use cost per pair per year, against the price of the pair? | About a twentieth |
| Users and moment | In which situation are hands and phone both out of reach? | About a seventh |
| Problem | Why do owners ignore the assistant they already have? | About a tenth |
| Solutions and mechanism | Which ideas fit that moment, and what happens step by step for one request? | About a quarter |
| First build | What ships in the pilot, what is cut, and who builds what? | About a tenth |
| Metrics and stop number | What leading number predicts a second purchase, and when do I stop? | About a sixth |
| Close | If boAt's product head asked what the pilot is and what it costs per pair, what do I say in two sentences? | About a thirtieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| How open the assistant is | Ask anything, or a short list of fixed commands | The cost has a ceiling, and you can prove the habit in six months |
| Who and when | Gym, office, or commute | You can describe a daily moment, and you picked it on a criterion tied to repeat purchase |
| What the AI does | Open chat, or mapping speech to a fixed set of actions | It's the smallest AI job that solves the problem, and you can give a cost per request |
| How to pay for it | A subscription, a free unlimited assistant, or a small premium on the pair | You can give a cost per pair and cover it, with pricing tested later |

### 4. Numbers worth reaching for

- Cost per pair per year: cost per query x queries a day x 365. Compare it with the price of the pair.
- Model calls you can afford: the premium you can add to the pair, divided by cost per query, spread over a year.
- A cost guardrail: the yearly allowance per pair, divided by 12, as a monthly ceiling per active pair.

### 5. Where strong answers tend to land

Strong answers tend to do the cost sum before any idea and let it decide how open the assistant can be. They ask why owners ignore the assistant they already have, then settle on one daily moment and say why that one. They describe the single job the AI does and follow one request all the way through, including what happens when it mishears. They judge success on requests that worked first time, and they don't leave a low-priced product carrying an open-ended cost.

### 6. Traps

- Designing before the cost check: do the per-pair sum first, in round figures.
- "Add an assistant" when one exists: ask why owners do not use the phone's assistant today.
- An open chatbot: open use means open cost, so give the AI a fixed job.
- No plan for a wrong output: what's the costliest mistake, and what is checked before it can happen?
- Counting commands as success: retries inflate counts. Count first-attempt successes and report by language group.

### 7. Check yourself after you try it

- Did I ask the goal and the cost per query before ideas?
- Did I compare yearly query cost with the price of the pair?
- Did I pick one situation on criteria tied to repeat purchase?
- Did I name the exact AI job and what happens when it is wrong?
- Did my first build list what is cut and fit the team and six months?
- Did I set a monthly cost ceiling per pair and a number that tells me the pilot failed?
:::

## Score yourself

This is a product sense case with an AI feature. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric), and the last row with the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Voice AI makes boAt look modern" | Ties the feature to a second purchase and keeps every pair above water on query cost |
| User-centricity | "Young people who like gadgets" | One user in one daily moment, with the language they speak and why today's assistant fails them |
| Product taste | An assistant that can answer anything | A narrow job for the AI, a check before anything that can't be undone, and a clear list of what was dropped |
| Metrics | "Daily active users of the assistant" | A leading metric that retries cannot inflate, a stop number, results split by the groups that matter |
| Failure mode awareness | "The model will be accurate enough" | Lists the errors likely in this setting and the check that stops each one |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
