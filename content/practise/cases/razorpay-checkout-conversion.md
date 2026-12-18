---
id: razorpay-checkout-conversion
slug: razorpay-checkout-conversion
title: "Raise a checkout's conversion rate from 25%"
section: practise
group: cases
order: 35
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A payments improvement case reported at Razorpay: find where a merchant's checkout loses buyers, size each leak, pick one fix and prove it worked."
prereqs: [b3-product-improvement, b8-rca, i01-payments-upi]
related: [b3-product-improvement, b8-rca]
tags: [case, payments, conversion, funnel, success-rate, upi]
type: improvement
question_type: improvement
industry: i01-payments-upi
companies: [Razorpay]
difficulty: 2
round_length: campus 30
source: casebook
answer_status: none
---

# Raise a checkout's conversion rate from 25%

A single checkout percentage hides a lot, starting with what it's a percentage of. You'll practise turning it into a funnel, sizing every leak in orders, and fixing the one that wins the most. Give it 30 minutes, and answer out loud before you read past the prompt. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "One of our merchants, a mid-size online fashion brand, converts 25% of the people who reach checkout into paid orders. How would you raise that?"

**Setting.** Reported at Razorpay as a PM interview question.[^1] Take 30 minutes, the length of a typical campus case. The only payments background you need is in the [Payments and UPI brief](#i01-payments-upi).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up.

| If they ask about | Tell them |
|---|---|
| What 25% measures | Paid orders divided by visits to the checkout page, last month |
| Volumes | 400,000 checkout visits; 160,000 payment attempts (clicked Pay); 100,000 paid orders |
| Order value | Average ₹1,450; 70% of orders are under ₹2,000 |
| Payment methods | UPI (Unified Payments Interface) 96,000 attempts at 72% success; cards 40,000 at 55%; net banking 16,000 at 40%; wallets and pay later 8,000 at 31% |
| Why UPI fails | Of 26,880 failed UPI attempts: 13,440 abandon when switching to the UPI app, 8,064 are technical declines at two issuing banks, 5,376 are low balance or wrong PIN |
| Why people leave before paying | 108,000 of the 240,000 who leave saw a shipping fee added at checkout for orders under ₹999; 80% of visits are on mobile web |
| Customers | Repeat buyers are 30% of attempts and succeed 75% of the time |
| Recent changes | None on the merchant's side in the last month |

**Follow-up questions, one at a time.**

1. If they jump to payment methods: "UPI already takes most attempts. What else is going on?"
2. After they pick the shipping fee: "The brand says free shipping under ₹999 is off the table. Now what?"
3. When they propose a fix: "How will you know your fix caused the lift, not the end-of-season sale?"

**Change one constraint.**

- Ten minutes in: "Our routing team says the two banks' technical declines will be fixed next week anyway. Does your plan change?" A strong candidate doesn't argue. They drop that lever and re-rank the rest.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Payments knowledge helps less than you'd think here. The interviewer wants to see you turn one vague percentage into a funnel and size every leak before you fix any of them, so that your pick comes from the numbers.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What exactly does 25% divide, and over what period? | About a tenth |
| Build the funnel | What are the stages between landing on checkout and a paid order? | About a tenth |
| Size the leaks | How many buyers does each stage lose, in orders? | About a fifth |
| Diagnose the biggest leaks | Why does each big leak happen, split by method, bank and device? | About a fifth |
| Pick | Which fix wins the most orders that someone can ship this month? | About a sixth |
| Prove it | How would I know the fix caused the lift, and what must not get worse? | About a tenth |
| Close | Have I said which leak I fix first, the orders it wins and what waits? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| What 25% measures | Assume it is payment success, or ask | You asked, because one question settles it and the two readings point at different stages |
| Before or after the Pay button | Go straight to payment failures because it is a payments company, or size both stages | You sized both first, and the stage that loses more buyers got your time |
| Which lever first | A surprise fee, the app switch in UPI, or failing banks | It wins the most orders that one owner can fix soon, and you said what waits |
| How to prove it | Before and after, or a split test | You ran a split test with a guardrail, because sales and seasons move fashion orders on their own |

### 4. Numbers worth reaching for

- Buyers lost before paying: checkout visits minus payment attempts.
- Failed attempts by method: attempts on each method x (1 minus its success rate). Then split the biggest one by failure reason.
- Orders won by a fix: buyers it brings back x the success rate they will meet at the next stage.
- Conversion points gained: extra orders divided by checkout visits.

### 5. Where strong answers tend to land

Strong answers tend to size the loss on both sides of the Pay button before they talk about payments, and let the bigger number decide where the time goes. They split failures by method, then bank, then reason. They prefer what the merchant or Razorpay controls this month over what depends on someone else. When a favourite lever is taken away, they keep the diagnosis and change the fix. New payment methods wait, because the existing ones still fail.

### 6. Traps

- Adding payment methods first: more methods rarely help when the ones you have fail, so ask for success by method and bank first.
- Ignoring the page before the Pay button: size the drop before payment, then discuss payment success.
- One success rate for everything: UPI, cards and net banking fail for different reasons, so split by method, then bank, then failure type.
- A lift with no number: say how many orders each fix could win, as a range, with what you assumed.
- No guardrail: removing friction can raise fraud or refunds, so say which number must not get worse.

### 7. Check yourself after you try it

- Did I ask what 25% measures before anything else?
- Did I size the loss before and after the Pay button, in orders?
- Did I split payment success by method before blaming payments?
- Did my pick come with the orders it wins and who has to act?
- When a lever was taken away, did I keep the diagnosis and change the fix?
- Did I give the lift as a range of extra orders, and name the fraud or refund number that must not rise?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Starts fixing payments without asking what 25% measures | One clarifying question, a three-stage funnel, and each answer decides the next question |
| Metric judgment | "We'll watch conversion" | Conversion per checkout visit, split by stage, with a fraud or returns guardrail |
| Execution | "Roll out a fee change and monitor" | A split test, a lift range, and the number at which you would undo it |
| Communication | Lists six ideas in no order | Says the pick, why it beats the others and what waits, out loud |
| Curiosity | Accepts one success rate for every method | Asks why each method fails, and at which step |

::: sources
Built on:
- ISB Business Technology Club (BTC) Handbook 2026
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2026, p.109
