---
id: paytm-active-merchants
slug: paytm-active-merchants
title: "Paytm's active QR and soundbox merchants fell from 70% to 66%: find out why and fix it"
section: practise
group: cases
order: 47
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A merchant payments root cause case set at Paytm: the share of active QR and soundbox merchants slips, and you have to find which merchants moved, why, and a fix Paytm can afford."
prereqs: [b8-rca, i01-payments-upi]
related: [b8-rca, b7-experimentation]
tags: [case, rca, payments, upi, merchants, unit-economics]
type: rca
question_type: rca
industry: i01-payments-upi
companies: [Paytm]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Paytm's active QR and soundbox merchants fell from 70% to 66%: find out why and fix it

An average can fall because one group moved and everyone else stayed still. You'll practise splitting a falling merchant rate into the groups behind it, then pricing a fix against what Paytm earns on each payment. Give it 30 minutes, and answer out loud before you read past the prompt. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Paytm's share of QR and soundbox merchants who are active in a month fell from 70% to 66% since the start of October. The CEO wants to know why and what we should do. Where would you start?"

**Setting.** Paytm, merchant payments: shopkeepers who take payments on a printed QR (quick response) code or a soundbox that reads each payment aloud. This is an original case written for the guide. Take 30 minutes, the length of a typical campus case. The only payments background you need is in the [Payments and UPI brief](#i01-payments-upi).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number, date and rule here is invented for this case, the fee included, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| What active means | At least one payment received in the month, out of registered QR and soundbox merchants |
| Measurement | No change in the definition or tracking |
| Base | Registered merchants flat at about 5 crore |
| Season | Diwali fell in the window and lifted payment volumes in both merchant groups |
| Product and devices | No soundbox hardware change, no app release, device returns low and flat |
| Rules and regulators | From 15 October a 0.4% fee applies to UPI (Unified Payments Interface) payments above ₹2,000 made to merchants. It was announced on 16 September |
| By bill size | Small-ticket merchants (average bill ₹150: tea stalls, kirana, vegetables) are 80% of the base, active 72% before and 71% now. High-ticket merchants (average bill ₹3,500: electronics, clinics, jewellery, fuel) are 20%, active 62% before and 44% now |
| Timing | The slide began in the first week of October and steepened after 15 October |
| Competitors | Nothing notable, the usual offers |
| Bill splitting | Payments under ₹2,000 at high-ticket merchants rose only slightly |
| Who keeps the fee | Paytm keeps about a quarter of it, about 0.1%. The rest goes to banks and the network. On a ₹4,000 bill the fee is ₹16 and Paytm keeps ₹4 |
| Team | One designer, 6 engineers and one data scientist for 2 months |

**Follow-up questions, one at a time.**

1. After they suspect the fee: "How would you be surest it is the fee, and what result would rule it out?"
2. When they propose a fix: "A customer pays ₹4,000. What does the system do, and what does the merchant see?"
3. After they set a guardrail on cost: "What if merchants need the full 0.4% back before they change behaviour?"

**Change one constraint.**

- Once they have a fix with an incentive: "Finance says there is no incentive budget this quarter." A strong candidate drops the money lever and keeps what costs nothing (faster settlement, showing merchants what each payment nets). They start slower levers for next quarter, and state the smaller effect that still makes the pilot worth running.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

There's a tempting outside cause in this case, and the interviewer wants to see how you treat it. Do you split the rate into groups and find the one that moved, and check the timing before you blame anything? They also want a fix that costs less than Paytm earns from the payments it saves.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does active mean, did tracking change, and did the base move? | About a tenth |
| Plan the split | Which merchant groups make up the rate, so I can tell mix from a real drop? | About a twentieth |
| Sweep | Festival, product, devices, rules, competitors: which could move this ratio? | About a sixth |
| Find the group | Which merchants lost activity, and does the group sum tie to the headline? | About a sixth |
| Test the cause | Does the timing fit, and what result would rule the cause out? | About a sixth |
| Fix with economics | Who keeps the money involved, and what can Paytm afford to give back? | About a fifth |
| Test, metric, close | What rate do I move, by how much, and what makes me stop? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Season or not | Blame the festival, or check whether a festival can lower this ratio | Before blaming it, you asked whether a festival could lower this ratio at all, given what active means |
| How to split merchants | City, category, device, or bill size | You chose the split because a suspected cause predicts which merchants it would hit |
| How to win merchants back | Pay merchants back in cash, add rewards, or make each payment worth more to them | You checked its cost per payment against what Paytm earns on that payment |
| How to test | One city launch, or matched areas with a holdout | The groups are far enough apart that merchants who talk to each other don't spoil the test |

### 4. Numbers worth reaching for

- The rate as a sum: each group's share of the base x its active rate, before and now.
- Each group's contribution to the fall: its share x the change in its active rate.
- The economics of one payment at the merchants who moved: the bill, anything deducted from it, and the part Paytm keeps.
- A pilot target tied to the headline: the change in the moving group's rate x its share of the base.

### 5. Where strong answers tend to land

Strong answers tend to split the rate into merchant groups before settling on any cause, and they choose the split that a suspected cause would predict. They line up the date of every recent change against the start of the slide, and say which result would rule their cause out. Before designing a fix they ask who keeps the money involved, and they size the fix per payment, so it never hands back more than a payment earns. They also guard against merchants gaming any reward.

### 6. Traps

- Listing causes before splitting the rate: put the group split in your plan, before any hypothesis.
- Calling a fall in active rate a fall in volume: say the unit every time.
- Assuming any money in the chain is Paytm's revenue: ask who keeps it before you design a fix around it.
- A reward a merchant can farm by paying themselves: check who paid, and cap it per merchant.
- A target with no link to the CEO's number: show how the pilot moves the overall rate.

### 7. Check yourself after you try it

- Did I define active and check the base before any cause?
- Did I split the rate by group and tie the sum to 70 and 66?
- Did I test the cause with timing and say what would rule it out?
- Did I ask who keeps the money involved before proposing a fix?
- Could I explain what happens to one large payment, step by step?
- Did my pilot's target show how much of the lost four points it wins back, and what result would make me stop?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Starts with competitors and festivals and never splits the base | Splits the rate into groups that sum back to the headline, and rules out rival causes with one result each |
| Metric judgment | "Payment volume will recover" | Targets the rate of the group that moved, shows how it lifts the overall rate, and guards both cost and gaming |
| Execution | "Refund the fee to everyone" | Runs a capped pilot against a holdout and states the results that would stop it |
| Communication | Mixes up rates, volumes and points | Says the unit with every number and opens the close with the fix |
| Curiosity | Assumes every rupee involved is Paytm's income | Asks who keeps the money at stake and how merchants behave today |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 17 Dec 2026
:::
