---
id: navi-silent-borrowers-first-missed-emi
slug: navi-silent-borrowers-first-missed-emi
title: "Reach Navi borrowers who miss their first EMI and stop answering"
section: practise
group: cases
order: 26
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A lending design case at Navi: design what to do about personal-loan borrowers who miss their first EMI and go silent, and train segmenting by motive and making it cheaper for a user to respond."
prereqs: [b2-product-design, i17-banking-lending-cards]
related: [b2-product-design]
tags: [case, lending, collections, personal-loans, self-serve, regulation]
type: design
question_type: design
industry: i17-banking-lending-cards
companies: [Navi]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Reach Navi borrowers who miss their first EMI and stop answering

A borrower misses their first EMI (equated monthly instalment, the fixed monthly loan repayment) and stops answering. Most people start by deciding what to send them. In this case you'll ask why they went silent first, and design from there. It takes 30 minutes. Read the prompt, close the page and answer out loud for 25 minutes before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "At Navi, some personal-loan borrowers miss their very first EMI and then stop answering our calls. Design what we should do."

**Setting.** Company: Navi. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. For how digital lenders work, read the [Banking, lending and cards brief](#i17-banking-lending-cards).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case.

| If they ask about | Tell them |
|---|---|
| The goal | Get them back on track and recover the money at low cost, with no harassment and no regulatory risk. Keep them as customers if possible. Leadership does not trade risk for speed |
| What happens today | The autopay mandate retries, then generic SMS and WhatsApp reminders, AI voice calls, human callers, and field agents later. There is no self-serve option in the app |
| Constraints | One squad, one quarter. The Reserve Bank of India's (RBI) fair practice rules on recovery apply. Loan terms cannot change broadly |
| Volume | About 1.4 lakh new loans a month. About 3% miss the first EMI. Two thirds of those pay within a week anyway. About half of the rest stop answering calls |
| Loan and EMI | Average loan about ₹1.4 lakh; EMI about ₹7,000 |
| What reached borrowers say | Most say money is short this month and they expected an angry call. About 20% look like the loan was never meant to be repaid |
| Are they still on Navi | About 50% of the silent group made UPI (Unified Payments Interface) payments in the Navi app that same week |
| Recovery today | No clean figure. Ask them to assume a baseline and say it out loud |

**Follow-up questions, one at a time.**

1. Early: "Another team here got good results with a WhatsApp reminder bot for customers who were too busy to answer. Why not reuse it here?"
2. After the pick: "Our collections head wants a field visit from day 5 for everyone who is silent. Your view?"
3. On metrics: "How does your metric go up while borrowers end up worse off?"

**Change one constraint.**

- Fifteen minutes in: "Correction from the data team: almost none of the silent group open the Navi app that week." A strong candidate keeps the diagnosis, which is that responding feels too costly. They move the same private choices to the channel the borrower still reads, and don't fall back on more calls.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Do you ask why borrowers go silent, and does your design follow from the answer? Adding more pressure is the obvious move, so the interviewer is watching for something better, with regulation and fraud dealt with inside it.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Is success the money, the borrower back on track, or both, and what are my limits? | About a tenth |
| Size | How many borrowers a month go silent, and how much money do they owe? | About a tenth |
| Why they go silent | What different reasons could be behind the same silence? | About a fifth |
| Problem | What does responding feel like from the borrower's side? | About a tenth |
| Solutions and pick | Which ideas differ in kind, and which one fits what reached borrowers told us? | About a quarter |
| Metrics | What do I steer by, what is the holdout, and what makes me undo it? | About a sixth |
| Launch and close | What ships first this quarter, and what goes to the risk team? | About a tenth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Copy a past fix or diagnose | Reuse a reminder bot, or ask why this group is silent | You checked whether this group has the same motive as the group the old fix worked for |
| How to segment | By income, job or age, or by the reason for silence | You asked what reached borrowers say, and your split changes what you would build |
| More pressure or easier response | More calls and early visits, or private ways to respond | You argued from why borrowers are silent, with a separate path for borrowers who look like fraud |
| How to prove it | Before and after, or a holdout | You randomised each month's silent group, and watched later EMIs too |

### 4. Numbers worth reaching for

- The silent group: new loans x share who miss the first EMI x share still unpaid after a week x share who stop answering.
- Money at risk: silent borrowers x average loan.
- Reachable without a call: the silent group x the share still active in the app.
- What a target means: extra borrowers back on track x average loan, per monthly group.

### 5. Where strong answers tend to land

Strong answers tend to ask what reached borrowers say before they design, and they split the silent group by reason, because who borrowers are doesn't explain why they went quiet. They check where borrowers still spend time before they choose a channel, and they treat what responding costs the borrower as something to design. They keep a separate path for likely fraud, and they prove the effect with a holdout that also watches the next EMIs.

### 6. Traps

- Copying a past win: ask whether the users share the same motive before you reuse anything.
- Calling more often: ask what a collections call feels like from the borrower's side before you add more.
- Reading app activity as willingness to pay: a small UPI payment is not the same as finding a full EMI.
- Blocking a borrower's payments to force contact: it breaks trust and pushes them out of the app.
- Ignoring later EMIs: a part payment can just move the miss to the next month, so watch the next two.

### 7. Check yourself after you try it

- Did I turn the goal into one metric before designing?
- Did I size the silent group and the money with it, in round numbers?
- Did I segment by the reason for silence and pick one group on stated criteria?
- Did my design change what responding costs the borrower, or only how often we chase?
- Did I handle the field-visit push by finding where it is right?
- Did my test hold back part of each month's silent group, and did I watch their next two EMIs?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Recovery is important for any lender" | Sizes the money at risk, weighs cost per rupee recovered and keeps regulation in view |
| User-centricity | Segments borrowers by income and job | Segments in a way that changes the design, and describes the moment of the call from the borrower's side |
| Product taste | More reminders on more channels | Ideas that differ in kind, a pick that fits one squad and one quarter, and one thing it will never do |
| Communication | Accepts the reminder-bot idea without question | Questions the reminder bot before reusing it, says the plan once, and closes on what ships this quarter |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
