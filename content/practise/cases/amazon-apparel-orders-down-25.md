---
id: amazon-apparel-orders-down-25
slug: amazon-apparel-orders-down-25
title: "Find why apparel orders fell 25% and fix it"
section: practise
group: cases
order: 43
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "An Amazon India root cause case: apparel orders drop a quarter in a month, and you find the cause and fix it."
prereqs: [b8-rca, i03-ecommerce-marketplaces]
related: [b8-rca]
tags: [case, ecommerce, apparel, rca, app-release, performance]
type: rca
question_type: rca
industry: i03-ecommerce-marketplaces
companies: [Amazon]
difficulty: 2
round_length: campus 30
source: casebook
answer_status: none
---

# Find why apparel orders fell 25% and fix it

Orders have dropped suddenly and the business is losing money every day you spend thinking about it. You'll practise narrowing the drop to one cause and acting on it the same day. It takes 30 minutes, plus about 10 to score. Answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Amazon's apparel orders in India are down 25%. Find the root cause, then tell me how you would fix it."

**Setting.** Amazon India. The prompt is adapted from a case in the FMS (Faculty of Management Studies, Delhi) casebook, where the drop is in apparel order fulfilment; the facts below are written for this guide.[^1] Take 30 minutes, the length of a typical campus case. If the shopping funnel is new to you, read the [E-commerce and marketplaces brief](#i03-ecommerce-marketplaces) first.

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up.

| If they ask about | Tell them |
|---|---|
| The metric and the size | Apparel orders a day, same definition as before: about 8 lakh down to about 6 lakh, the last 30 days against the month before |
| Scope | All of India, app and website both count |
| Anything external | No regulation change, no supply disruption, no major competitor move, nothing seasonal |
| Recent changes | A new app version shipped about a month ago. No pricing or promotion change |
| App against website | The app is down about 26%. The website is flat. The website is about 4% of apparel orders |
| Android against iOS | Android down about 30%, iOS down about 9%. App apparel orders split about 80% Android, 20% iOS |
| App version | About 12% of users are still on the old version and their orders are flat. The 88% on the new version are down about 30% |
| Funnel | Checkout, payment and post-order are fine. The loss is between the product page and add to cart |
| What the release changed on that page | It added an augmented reality (AR) try-on button and a preview area to apparel product pages |
| Users who use try-on against those who do not | About 6% of visitors use it, and they reach checkout at about 6%. The rest reach checkout at about 3.6%. Before the release, visitors reached checkout at about 5% |
| Page speed | Product page load went from about 1.8 seconds to about 4.6 seconds |
| What try-on does on its own | It starts by itself when the page opens, for every user, without a tap |
| Anything else | "I do not have that in front of me. What would you expect, and why?" |

**Follow-up questions, one at a time.**

1. When they name the release as the cause: "How sure are you, and what would prove you wrong?"
2. When they reach fixes: "A new build takes 2 weeks to reach users. Can you act sooner?" If they ask about a server switch, say yes, try-on has a server-side flag.
3. After they pick a fix: "The product head says try-on users convert better. Why touch it at all?"

**Change one constraint.**

- About 22 minutes in: "Assume try-on has no server flag after all." A strong candidate switches to a hotfix build with an update prompt and accepts that recovery will be slower. They still keep a holdout to confirm the cause, and they ask why a feature this heavy shipped without a kill switch.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Anyone can ask for ten ways to split the data. The interviewer is listening for what each split rules out, and for whether you stop a large daily loss before you start designing the perfect fix.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Same definition, from what to what, since when, and is anything external or seasonal? | About a tenth |
| Locate | Which platform, which users and which funnel step does the drop come from? | About a fifth |
| Name what changed | What shipped in that place, and how exactly could it hurt orders? | About a fifth |
| Confirm | Which check on data I already hold could prove me wrong? | About a tenth |
| Fix | What stops the loss today, and what rebuild follows? | About a fifth |
| Measure and prevent | What number says it worked, what makes me undo it, and how does this not happen again? | About a tenth |
| Close | If the apparel head walked in now, what is the cause and what changes today, in two sentences? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Open the release first, or cut first | Jump to the new feature, or locate the drop before looking inside it | You got to the cause by splitting the data, and you said what each split ruled out |
| Does the feature put people off, or cost everyone | Treat it as one theory, or split it in two | You have two branches with different data checks, and you noticed that users who choose a feature aren't a fair comparison |
| Which side effect ranks first | List them as a combination, or rank them | You ranked them with a tiebreaker, such as which one explains the gap between platforms |
| Order of the fix | Redesign the feature, or stop the loss first | Before any rebuild, something stops the loss today, can be undone, and gives you a way to confirm the cause |

### 4. Numbers worth reaching for

- Roll-ups: each slice's share of orders x its drop, summed, set against the headline.
- Checkout reach before and after: users of the feature x their rate, plus everyone else x theirs.
- The cost of waiting: orders lost a day x days until a fix reaches users.
- The stop number: a recovery large enough to see in a week against the holdout.

### 5. Where strong answers tend to land

Strong answers tend to find where the drop is before naming any cause, and they say out loud which part of the business didn't fall so they can use it as a control. Once they have a suspect, they ask how it could do the damage, and whether the comparison they're looking at is fair. They stop the daily loss with something they can undo, keep a small group back to confirm the cause, and leave the redesign for later, because a rebuild that takes weeks means orders leak the whole time.

### 6. Traps

- Saying "understood" after a result: say what it rules in or out.
- Reading feature users' higher conversion as proof the feature helps: they chose it, so they were already keen to buy.
- Two causes listed with no ranking: pick one and say what decides between them.
- Fixes that take weeks while the loss runs daily: stop the loss first, then rebuild.
- No prevention: what change to the release process would have caught this in days?

### 7. Check yourself after you try it

- Did I fix the metric, the size and the date before any theory?
- Did each cut end with what it ruled out?
- Did I check that my slices add up to the headline?
- Did I separate the feature's users from everyone else, and say why their numbers mislead?
- Did I rank the side effects with a reason?
- Did I act today with a holdout, then plan the rebuild?
- Did I say what recovery I expect in a week against the group held back, and one release rule that would have caught this?
:::

## Score yourself

This is a root cause case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Splits the data but says nothing about what each result showed | Uses whatever did not fall as a control, and each result changes the next question |
| Metric judgment | "Watch orders" | A headline metric, the drivers that explain it, and a guardrail on what the fix could hurt |
| Execution | "Redesign the whole page" | A step today that can be undone, with a group held back, and a stop number that reopens the diagnosis |
| Communication | Two causes offered as a combination | One cause in a sentence the user would recognise, with a ranked second |
| Curiosity | Accepts a gap between slices as a fact | Asks why one slice fell much harder than another, and uses the answer to rank causes |

::: sources
Built on:
- FMS ProdSoc Product Casebook 2025-26
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: FMS ProdSoc Product Casebook 2025-26, p.112
