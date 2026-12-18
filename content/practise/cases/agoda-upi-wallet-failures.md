---
id: agoda-upi-wallet-failures
slug: agoda-upi-wallet-failures
title: "Find out why UPI and wallet payments are failing more, and fix it"
section: practise
group: cases
order: 42
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A payments root cause case reported at Agoda: more UPI and wallet payments are failing in India, and you have to find out why and fix it."
prereqs: [b8-rca, i01-payments-upi, i20-travel-hospitality]
related: [b8-rca, b7-experimentation]
tags: [case, rca, payments, upi, wallets, success-rate, travel]
type: rca
question_type: rca
industry: i01-payments-upi
companies: [Agoda]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Find out why UPI and wallet payments are failing more, and fix it

After this case you can take a falling payment success rate apart, method by method, until one mechanism is left, in 30 minutes plus about 10 to score. UPI is the Unified Payments Interface, India's bank-to-bank payment rail. Answer out loud before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "You're the PM for Agoda. Due to increasing failure rates in newer payment methods like wallets and UPI, how would you investigate the cause and what steps would you take to address it?"

**Setting.** Reported at Agoda as a PM interview question.[^1] Give yourself 30 minutes, the length of a typical campus case. You need no payments background beyond the [Payments and UPI brief](#i01-payments-upi).

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| Market and metric | India, mostly mobile. Success means successful payments over payment attempts |
| Size and shape | Overall success went from 91% to 87% over about five weeks, gradually |
| Measurement | No change in definition or logging. Finance and the product dashboard agree |
| Outside factors | No NPCI (National Payments Corporation of India) or bank rule change, no outage, no competitor move. Peak travel season starts in about three weeks |
| What changed inside | App releases did not touch payments. A UPI-first promo with small cashback launched about seven weeks ago. About five weeks ago, 60% of UPI and wallet traffic moved to a second payment gateway to save cost. Cards stayed on the old gateway |
| By method (share of attempts, then success, before and now) | Cards 60% to 48%, success 94% both times. UPI 20% to 32%, success 85% to 78%. Wallets 8% to 10%, success 88% to 82%. Net banking 12% to 10%, success 90% both times |
| UPI by platform | Android 85% to 74%, iOS 86% to 85%, mobile web 84% to 80%. Android is 50% of UPI attempts, web 30%, iOS 20% |
| By gateway, now | UPI 70% on the new gateway, 88% on the old. Wallets 77% on the new, 90% on the old |
| How traffic was assigned | By percentage, not by user type or bank. Android on the old gateway is fine, about 88%. Promo users succeed about as often as others on the same gateway |
| Failure reasons on UPI | 70% of failures are timeouts or no confirmation, up from 25%. Bank declines and low balance are flat. Tickets saying "money debited, booking not confirmed" are up about three times |
| How the new gateway works (only if asked about the flow) | It waits 90 seconds for confirmation, then marks the payment failed and never checks again. Android often kills the app while the user approves in their UPI app. The old gateway keeps checking and holds the booking as pending |
| After a failure | 60% retry on another method and succeed, 15% retry the same method and succeed, 25% abandon |
| Constraints | The gateway saves about ₹4 per transaction. The contract means you cannot switch it off for two weeks, and at least 30% of UPI and wallet volume must stay on it. How you split that by platform is yours. The gateway's own fix is four to six weeks away |
| Old gateway capacity | It can take the extra volume |

**Follow-up questions, one at a time.**

1. After they name the gateway: "What result would make you drop that as the cause?"
2. Once they have the cause: "Walk me from tapping Pay with UPI to the failed screen. Where can the money leave the account while the booking fails?"
3. When they propose a fix: "How will you know it worked, and what number makes you undo it?"

**Change one constraint.**

- After they suggest a rollback: "Procurement says the contract blocks switching the gateway off for two weeks, and 30% of the volume must stay on it." A strong candidate keeps the diagnosis, moves the worst platform back first, keeps the healthiest one on the new gateway to meet the floor, and adds a fix on Agoda's side that does not depend on the gateway.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you can split a falling success rate into a change in mix and a change in rate, then follow the rate down to one mechanism. Then whether your fix works inside the limits you are given and looks after the people already stuck.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What is success divided by, how big is the fall, and did it drop or drift? | About a tenth |
| Is it real, what changed | Did measurement change, and what shipped or moved in the payment stack? | About a sixth |
| Mix or rate | How much of the fall is more attempts on weaker methods, and how much is methods getting worse? | About a sixth |
| Narrow it | Which platform, gateway and failure reason carry the rate fall? | About a sixth |
| Mechanism | Where exactly in the flow do money and booking come apart? | About a tenth |
| Fix inside the constraints | What can I change this week without breaking the contract, and what removes the failure for good? | About a fifth |
| Prove it and close | What number says it worked, what makes me undo it, and what stops a repeat? | About a tenth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Promo or gateway | Blame the newest promo because UPI grew, or blame the gateway because it is newest | Using the timing and a mix and rate split to say what each one explains |
| Platform or route | Call it an Android bug, or a gateway problem | A check of the same platform on both routes, which separates the two |
| How to fix | Full rollback, wait for the vendor, route by platform, or build a pending state | A fast, reversible move now plus a fix you own, both inside the contract |
| Who you serve first | The metric, or the guests whose money was taken without a booking | Naming a remedy for stuck bookings before anyone asks |

### 4. Numbers worth reaching for

- Mix effect: the change in each method's share x its old success rate, summed. Rate effect: each method's new share x the change in its success rate.
- A route check: share on the new gateway x its success + share on the old x its success should land near the method's success rate.
- Bookings lost: extra failures per 100 attempts x the share who abandon after a failure.
- The contract floor: which platforms' shares add up to the minimum that must stay on the new gateway, and what that does to the cost saving.

### 5. Where strong answers tend to land

Strong answers tend to size how much of the fall comes from users moving to weaker methods before they blame any change. They test each recent change against the cut that would clear it, and drop a suspect when the cut says so. They follow a failing payment step by step until they can say where the money and the booking part ways. Their fix pairs something quick and reversible that fits the stated limits with something Agoda owns. They refuse to leave the fix to a third party's timeline.

### 6. Traps

- Calling the cause before a killing check: say what result would clear your suspect, then go and get it.
- One success rate for all methods: split by method first, then platform, then gateway, then failure reason.
- Treating a fall in share as a fall in quality: separate mix from rate in one quick sum.
- Moving all traffic at once: roll out in steps and check the old gateway can take the load.
- Forgetting the guests already charged: reconcile them and confirm or refund before the tickets arrive.

### 7. Check yourself after you try it

- Did I define success and ask whether the fall was sudden or gradual?
- Did I split the fall into mix and rate with a rough sum?
- Did I check one platform on both routes before blaming the platform or the route?
- Could I explain, step by step, where money leaves and the booking fails?
- Did my fix respect the contract floor and say what it costs?
- Did I name the payment number I would watch daily after the fix, and the level that makes me reverse it?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | "Probably an NPCI issue" and a list of ten cuts | Timing, a mix and rate split, then platform, route and failure code, each ask changing direction |
| Metric judgment | "Watch the success rate" | Success by method and platform, plus stuck-payment tickets and booking conversion as guardrails |
| Execution | "Move everything back to the old gateway" | A fast, reversible step inside the stated limits, a check that it can hold, a stop rule and a lasting fix Agoda owns |
| Communication | Explains the gateway before saying what is wrong | Opens with the cause and its share of the fall, then the fix and the risk |
| Curiosity | Accepts a failure code as the answer | Keeps asking what happens next in the flow until the failure has a mechanism, not a label |

::: sources
Built on:
- Aced question 3995
Cited: 1 web source, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::

[^1]: Aced question 3995, [aced.io](https://www.aced.io/questions/3995)
