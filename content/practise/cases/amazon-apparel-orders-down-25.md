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

After this case you can cut a sudden order drop down to one cause and act on it the same day, in 30 minutes plus about 10 to score. Answer out loud before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "Amazon's apparel orders in India are down 25%. Find the root cause, then tell me how you would fix it."

**Setting.** Amazon India. The prompt is adapted from a case in the FMS (Faculty of Management Studies, Delhi) casebook, where the drop is in apparel order fulfilment; the facts below are written for this guide.[^1] Give yourself 30 minutes, the length of a typical campus case. The [E-commerce and marketplaces brief](#i03-ecommerce-marketplaces) covers the shopping funnel.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers add up with each other.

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

- About 22 minutes in: "Assume try-on has no server flag after all." A strong candidate switches to a hotfix build with an update prompt, accepts a slower recovery, still keeps a holdout to confirm the cause, and asks why a feature this heavy shipped without a kill switch.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether each cut you make ends with what it rules out, and whether you stop a large daily loss before you design the perfect fix.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Same definition, from what to what, since when, and is anything external or seasonal? | About a tenth |
| Locate | Which platform, which users and which funnel step hold the drop? | About a fifth |
| Name what changed | What shipped in that place, and through which mechanism could it hurt? | About a fifth |
| Confirm | Which check on data I already hold could prove me wrong? | About a tenth |
| Fix | What stops the loss today, and what rebuild follows? | About a fifth |
| Measure and prevent | What number says it worked, what makes me undo it, and how does this not happen again? | About a tenth |
| Close | If the apparel head walked in now, what is the cause and what changes today, in two sentences? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Open the release first, or cut first | Jump to the new feature, or locate the drop before looking inside it | Cuts that earn the cause, each said with what it rules out |
| Does the feature put people off, or cost everyone | Treat it as one theory, or split it in two | Two branches with different data checks, and noticing that users who choose a feature are not a fair comparison |
| Which side effect ranks first | List them as a combination, or rank them | A ranking with a tiebreaker, such as which one explains the gap between platforms |
| Order of the fix | Redesign the feature, or stop the loss first | Something that stops the loss today and can be undone, with a way to confirm the cause, before any rebuild |

### 4. Numbers worth reaching for

- Roll-ups: each slice's share of orders x its drop, summed, set against the headline.
- Checkout reach before and after: users of the feature x their rate, plus everyone else x theirs.
- The cost of waiting: orders lost a day x days until a fix reaches users.
- The stop number: a recovery large enough to see in a week against the holdout.

### 5. Where strong answers tend to land

Strong answers tend to locate the drop before naming any cause, and use whatever part of the business did not fall as a control, said out loud. Once a suspect appears they look for the mechanism, and they ask whether a comparison is fair before trusting it. They stop the daily loss with something reversible, keep a small group back to confirm the cause, and leave redesign for later. They refuse to spend weeks rebuilding while orders leak.

### 6. Traps

- Saying "understood" after a cut: say what the result rules in or out.
- Reading feature users' higher conversion as proof the feature helps: they chose it, so they were already keen.
- Two causes listed with no ranking: pick one and say what decides between them.
- Fixes that take weeks while the loss runs daily: stop the bleed first, then rebuild.
- No prevention: name the release process change that would have caught this in days.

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

This is a root cause case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Cuts the data but says nothing about what each cut showed | Uses whatever did not fall as a control, and each result changes the next ask |
| Metric judgment | "Watch orders" | A headline metric, the drivers that explain it, and a guardrail on what the fix could hurt |
| Execution | "Redesign the whole page" | A reversible step today with a group held back, and a stop number that reopens the diagnosis |
| Communication | Two causes offered as a combination | One cause in a sentence the user would recognise, with a ranked second |
| Curiosity | Accepts a gap between slices as a fact | Asks why one slice fell much harder than another, and uses the answer to rank causes |

::: sources
Built on:
- FMS ProdSoc Product Casebook 2025-26
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: FMS ProdSoc Product Casebook 2025-26, p.112
