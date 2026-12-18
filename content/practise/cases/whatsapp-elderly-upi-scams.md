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

WhatsApp can't read its users' messages, which makes this harder than it first looks. You're practising how to find the one moment a messaging app can still stop a scam before the money moves, and how to design for it. Give it 30 minutes and answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Design a feature inside WhatsApp to protect elderly Indian users from UPI and digital payment scams."

**Setting.** WhatsApp, in India. UPI (Unified Payments Interface) is India's bank-to-bank payment network, used through apps such as PhonePe and Google Pay. Picture an older user whose son set up her payment app and who opens WhatsApp mostly for the family group and calls. This is an original case written for the guide, and 30 minutes is the length of a typical campus case. If you want to read up on WhatsApp first, use the [Social, messaging and creator brief](#i08-social-messaging-creator).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. If they ask for a number without saying why, say "What would that tell you?" Every number here is invented for this case.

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

- While they're on solutions: "Legal says even on-device reading of message text is out." A strong candidate keeps the same moment and rebuilds the trigger on signals WhatsApp already holds without content. They say how many scams they'll now miss, and move the next feature up the plan.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

The money leaves through another app and the messages are encrypted, so WhatsApp has very little room to act. The interviewer wants to see whether you can find the one moment where it still can, before the money moves.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does WhatsApp want, who counts as elderly, and what can I not touch? | About a tenth |
| Goal and size | How many complaints are there per user today, before any idea of mine? | About a tenth |
| Users | How does a scam reach a 60-plus user, and which of those routes do I pick? | About a sixth |
| Problem | What happens, step by step, from the first message to the lost money, and where could it be stopped? | About a sixth |
| Solutions | Which idea reaches the user before the money moves, and can ship in six months? | About a fifth |
| Mechanism | How does it decide to act, and where does the user's data stay? | About a tenth |
| Metrics, risks, close | Which complaint rate should fall, and how many genuine strangers am I willing to flag by mistake? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| How to segment | By age, income or job, or by how the scam reaches the user | The split tells you what to build, so your pick leads straight to a design |
| Where to act | At payment, at first contact, or after the loss | WhatsApp controls that moment, and it comes before the money moves |
| Who the feature runs for | Only users known to be 60 plus, or everyone with a stronger version on opt-in | You've dealt with how WhatsApp would know a user's age |
| How it decides | Server-side reading, on-device checks, or signals only | It keeps the encryption promise, and you've said out loud how many scams it will miss |

### 4. Numbers worth reaching for

- Baseline: complaints a year x the share from 60-plus users, divided by 60-plus users in lakh.
- Size of the slice: the baseline x the share of complaints your scam path covers.
- Time you have: how fast the money moves, against when your feature reaches the user.
- False alarms: first messages from strangers x the share that are genuine x the share your trigger would flag.

### 5. Where strong answers tend to land

Strong answers tend to split scams by how they reach the user, and pick one route for stated reasons. They follow one older user from the first message onwards. At each step they ask how fast the money moves and which app it leaves through, and they act at a moment WhatsApp controls. They keep message content off the servers and say what that costs them. They also set a baseline before any idea, and put a number on how many genuine strangers would be flagged by mistake.

### 6. Traps

- Personas that mix age, job and income: split by how the scam reaches the user, so each group points to a fix.
- Fixing the payment step: most of the money leaves through other apps, so act on a screen WhatsApp owns.
- "AI will detect it", with nothing behind it: say what the model looks at, what it returns and where the data stays.
- Forgetting the six-month limit: ship the simple version first and say what comes next.
- No guardrail: a warning on every stranger hurts small businesses. Put a number on how many false flags you'd accept.

### 7. Check yourself after you try it

- Did I set a baseline rate before my first idea?
- Did I segment by how the scam reaches the user and pick on stated criteria?
- Did I walk one older user's journey and pick a moment before the money moves?
- Did I check each idea against the six-month limit before I picked?
- Did I explain how the feature decides without breaking encryption?
- Did I say how far complaints per user should fall, and how many genuine strangers I would accept flagging?
:::

## Score yourself

This is a product sense case with an AI part. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) and, for the last row, the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Add a fraud button" | Sets a baseline rate before any idea, and a goal WhatsApp can own inside the encryption promise |
| User-centricity | A 55-year-old shop owner, picked without a reason | Splits users by how the scam reaches them, picks one route for stated reasons, and follows one user to the moment they get fooled |
| Product taste | A biometric check on every payment | Says what could go wrong with each idea, picks one that ships in six months, and names what was cut |
| Communication | Accepts the six-month limit and then plans for a year | Repeats the limits back, keeps the pick when legal changes the rules, and ends on the complaint rate it should move |
| Failure mode awareness | "The AI will detect scams" | Names false flags and changed scam wording before being asked, with a threshold and a fix for each |

::: sources
Built on:
- An original prompt with invented case data
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
