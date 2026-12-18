---
id: whatsapp-elderly-upi-scams
slug: whatsapp-elderly-upi-scams
title: "Design a WhatsApp feature that protects older users from payment scams"
section: practise
group: cases
order: 15
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A product design case set at WhatsApp: protect users aged 60 plus from UPI scams that start in chat, without breaking encryption, by acting at the moment the scam begins."
prereqs: [b2-product-design, i08-social-messaging-creator]
related: [b2-product-design]
tags: [case, design, messaging, safety, fraud, upi, elderly, on-device-ai]
type: design
question_type: design
industry: i08-social-messaging-creator
companies: [WhatsApp]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Design a WhatsApp feature that protects older users from payment scams

In 30 minutes, practise finding the one moment a messaging app can still stop a scam before the money moves, and designing for it without reading anyone's messages. Answer out loud before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "Design a feature inside WhatsApp to protect elderly Indian users from UPI and digital payment scams."

**Setting.** WhatsApp, in India. UPI (Unified Payments Interface) is India's bank-to-bank payment network, used through apps such as PhonePe and Google Pay. Picture an older user whose son set up her payment app and who opens WhatsApp mostly for the family group and calls. An original case written for this guide. Give yourself 30 minutes, the length of a typical campus case. The [Social, messaging and creator brief](#i08-social-messaging-creator) covers WhatsApp.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case. Each number has a reason to be asked for; if they ask with none, say "What would that tell you?"

| If they ask about | Tell them |
|---|---|
| The goal | Cut fraud cases where WhatsApp is the channel, whichever payment app moves the money |
| Who counts as elderly | Aged 60 plus |
| How WhatsApp knows a user's age | It does not. There is no age on file; the user count below is an estimate |
| Limits | End-to-end encryption stays as it is. Ship in 6 months. No team limit |
| How many older users | About 5 crore monthly users aged 60 plus |
| How many complaints | About 2 lakh fraud complaints a year touch WhatsApp; about a third come from users aged 60 plus |
| Which scams | About half are impersonation: a fake family member, officer or bank. Assume the rest splits between fake payees and investment or job lures |
| How fast the money moves | Usually within 30 minutes of the first message |
| Where the payment happens | About 70% of payments leave through another UPI app |
| What WhatsApp knows without reading messages (only if they ask) | Whether the sender is in the user's contacts, how recently the number registered, how many strangers it messages a day, how often it has been blocked or reported, and whether the message carries a link or a payment code |
| Genuine strangers (only if they ask about false alarms) | About 99% of first messages from numbers not in a user's contacts are genuine: delivery agents, shops and small businesses. About 40% of those first messages get a reply today |

**Follow-up questions, one at a time.**

1. After they pick a moment: "Why not fix it at the payment step, where the money leaves?"
2. On the mechanism: "How does your feature decide to act without reading the user's messages on a server?"
3. After the North Star: "How could complaints fall while the product gets worse?"

**Change one constraint.**

- In the solutions stage: "Legal says even on-device reading of message text is out." A strong candidate keeps the same moment, rebuilds the trigger on signals WhatsApp already holds without content, says what catch rate that gives up, and moves the next feature up the plan.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you find the one moment WhatsApp can still act before money moves, and design for it inside the limits of encryption and a payment that happens in another app.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does WhatsApp want, who is elderly, and what can I not touch? | About a tenth |
| Goal and size | What is the baseline rate of complaints, per user, before any idea? | About a tenth |
| Users | How does a scam reach a 60-plus user, and which path do I pick? | About a sixth |
| Problem | Step by step, what happens from first message to lost money, and where does it break? | About a sixth |
| Solutions | Which idea reaches the user inside the window the money moves in, and ships in six months? | About a fifth |
| Mechanism | How does it decide to act, and where does the user's data stay? | About a tenth |
| Metrics, risks, close | Which complaint rate falls, and how many genuine strangers am I willing to flag? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| How to segment | By age, income or job, or by how the scam reaches the user | A cut the fix can attach to, so the pick leads straight to a design |
| Where to act | At payment, at first contact, or after the loss | A moment WhatsApp owns and that comes before the money moves |
| Who the feature runs for | Only users known to be 60 plus, or everyone with a stronger version on opt-in | An honest answer to how WhatsApp knows a user's age |
| How it decides | Server-side reading, on-device checks, or signals only | A trigger that keeps the encryption promise, with the catch rate it gives up said aloud |

### 4. Numbers worth reaching for

- Baseline: complaints a year x the share from 60-plus users, divided by 60-plus users in lakh.
- Size of the slice: the baseline x the share of complaints your scam path covers.
- Time budget: how fast the money moves, against when your feature reaches the user.
- False alarms: first messages from strangers x the share that are genuine x the share your trigger would flag.

### 5. Where strong answers tend to land

Strong answers tend to split scams by how they reach the user and pick a path on stated criteria. They walk one older user's journey and test each possible moment against how fast the money moves and which app it leaves through, then act at a moment WhatsApp controls. They keep message content away from servers and name the cost of doing so. They set a baseline before any idea and put a number on harm to genuine strangers.

### 6. Traps

- Personas on mixed axes: split on how the scam reaches the user, so each group points to a fix.
- Fixing the payment step: most money leaves through other apps. Act where WhatsApp owns the screen.
- A model with no mechanism: say what it looks at, what it returns and where the data stays.
- Ignoring the six-month limit: ship the simple version first and name what comes next.
- No guardrail: a warning on every stranger hurts small businesses. Put a number on false flags.

### 7. Check yourself after you try it

- Did I set a baseline rate before my first idea?
- Did I segment by how the scam reaches the user and pick on stated criteria?
- Did I walk one older user's journey and pick a moment before the money moves?
- Did I check each idea against the six-month limit before I picked?
- Did I explain how the feature decides without breaking encryption?
- Did I say how far complaints per user should fall, and how many genuine strangers I would accept flagging?
:::

## Score yourself

This is a product sense case with an AI part. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) and, for the last row, the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Add a fraud button" | Sets a baseline rate before any idea, and a goal WhatsApp can own inside the encryption promise |
| User-centricity | A 55-year-old shop owner, picked without a reason | Splits users by how the scam reaches them, picks one path on stated criteria, and walks one user to the moment they lose the thread |
| Product taste | A biometric check on every payment | Ideas judged on what could sink each, one pick that ships in six months, and a cut list |
| Communication | Accepts the six-month limit and then plans for a year | Repeats the limits back, holds the pick under the legal flip and ends on the complaint rate it should move |
| Failure mode awareness | "The AI will detect scams" | Names false flags and changed scam wording before being asked, with a threshold and a fix for each |

::: sources
Built on:
- An original prompt with invented case data
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::
