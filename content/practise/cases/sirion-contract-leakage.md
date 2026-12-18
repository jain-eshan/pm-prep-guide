---
id: sirion-contract-leakage
slug: sirion-contract-leakage
title: "Decide where AI works first on contracts that lose money after signing"
section: practise
group: cases
order: 2
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A business-to-business (B2B) AI case at Sirion: size where an infrastructure customer's signed contracts leak money, pick one place for AI, and design a narrow build that is checked before it acts."
prereqs: [b2-product-design, b14-ai, i11-b2b-saas-collaboration-crm]
related: [b2-product-design, b14-ai]
tags: [case, b2b, saas, ai, contracts, enterprise]
type: design
question_type: design
industry: i11-b2b-saas-collaboration-crm
companies: [Sirion]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Decide where AI works first on contracts that lose money after signing

In 30 minutes you practise sizing where a Sirion customer's signed contracts leak money, then designing a narrow AI build that is checked before it acts. Answer out loud before you read past the prompt. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "You are a PM at Sirion. A large Indian infrastructure company tells you its contracts lose money after they are signed. Where should AI work first, and what would you build?"

**Setting.** Company: Sirion. An original case written for this guide, shaped after a contract lifecycle question reported at Sirion.[^1] Give yourself 30 minutes, the length of a typical campus case. The [B2B SaaS (software as a service) brief](#i11-b2b-saas-collaboration-crm) covers how business software is sold and renewed.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| The customer | Builds roads, metro lines and power projects. About 8,000 live contracts, mostly with vendors and subcontractors |
| Evidence | An audit of 100 contracts found 15 with money left on the table after signing |
| Where it leaked | Of the 15: 8 price-escalation clauses not applied, 4 penalties never claimed, 3 renewal or notice windows missed |
| Value of a leak | About ₹20 lakh per leaking contract |
| Goal | The customer renews Sirion next year, and Sirion shows money recovered within two quarters |
| Team | One squad of about 8 engineers, 2 in machine learning (ML), 6 months |
| Finance rule | Nothing goes to a vendor without a person approving it |
| How they work today | Contracts are mostly scanned PDFs stored in Sirion. Amendments sit in email. Proposals are compared by hand in spreadsheets |

**Follow-up questions, one at a time.**

1. After the pick: "Why not fix it at drafting, so the leak never happens?"
2. Playing the customer's finance head: "Which of my people sees this, and when?"
3. "Say the system misreads an escalation clause and a claim goes to a vendor. What stops that before it leaves the building?"

**Change one constraint.**

- During the design: "The squad is cut to four engineers, with no ML specialists. What changes?" A strong candidate keeps the user and the safety checks, switches to a hosted model, shrinks the first launch, and does not swap the user for an easier one.
:::

## Answer guide


::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you size each place AI could work against the leak before you pick. Then whether you keep the AI's job narrow enough to check, with a person between a wrong output and a vendor.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does Sirion need from this customer, with what team, and is there evidence of where money goes? | About a tenth |
| Size | How big is the leak in rupees, and how does it split by cause? | About a tenth |
| Map and pick | Where in the contract's life could AI work, and what does each place recover in time? | About a fifth |
| User and moment | Who is there at the moment money is lost, and what can they not see? | About a sixth |
| Design | What is the AI's one job, what does plain code do, and who checks the output? | About a fifth |
| Evals and first version | What accuracy is needed, how do I test it before launch, and what is cut? | About a tenth |
| Metric and close | Which number moves with the problem, what is the target, and what stops it? | About a tenth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Before or after signing | Drafting and negotiation, or running signed contracts | The loss is after signing; pick the place that pays back inside two quarters |
| Which leak first | Escalation, penalties, renewal dates, or all at once | The bucket worth the most, at a moment where you can name the person who could stop it |
| What the AI does | Reads and decides, or only reads | A job narrow enough to test, with every output checked before it reaches a vendor |
| How you know it works | Trust the demo, or set a bar | A labelled test set and a pass mark set by what each error costs |

### 4. Numbers worth reaching for

- Total leak: live contracts x the audit's leak rate x value per leaking contract.
- Each bucket: the total x that cause's share of the audited leaks.
- First-version prize: contracts monitored x that cause's rate x value per leak, assuming the audit holds for them.
- Review cost: alerts a month x the time each takes a reviewer, which you assume and say, against what each claim recovers.

### 5. Where strong answers tend to land

Strong answers tend to turn the evidence into rupees by cause before naming any AI, and to pick by value and by who is present when the money goes. They give the model the narrowest job that still matters, and say what plain code and a person do around it. They set the accuracy bar by what each kind of error costs, and start small enough to prove recovery inside two quarters. They refuse to build for a stage of the contract's life where the loss does not happen.

### 6. Traps

- Solving before signing: drafting tools do not touch the live contracts that leak. Match the fix to where the loss is.
- No rupees per option: give each place one line of value against the goal.
- Letting the model do the sums: reading is the AI's job; formulas belong in code.
- "It will not hallucinate": show the source sentence, send doubtful cases to a reviewer and keep human approval.
- Target and stop as one number: success and pause need different thresholds.

### 7. Check yourself after you try it

- Did I ask for the goal, the team and the audit before mapping?
- Did I size the leak in rupees and split it by cause?
- Did I pick one place, with the reason and what I parked?
- Did I name one user at one moment of loss?
- Did I say what the AI does, what code does, and who approves?
- Did I give a test set and a pass mark before launch?
- Did my metric count money recovered for this customer, with a pause threshold separate from the target?
:::

## Score yourself

This is a design case with an AI build in it. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric), and the last row with the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "AI will save the customer money" | Ties the first build to Sirion's renewal and to money shown inside two quarters |
| User-centricity | "Legal teams" | One person named by role at the moment money is lost, and what they cannot see |
| Product taste | An end-to-end platform with a supplier portal | A first version inside a tool they already use, a short cut list, and a reason a simpler tool will not do |
| Communication | Answers the finance head with an opinion | Answers who and when in two sentences and ties the next step to the test set |
| Failure mode awareness | "The model will be accurate" | Names the costliest error and the checks that catch it before anything reaches a vendor |

::: sources
Built on:
- ISB Business Technology Club (BTC) Handbook 2026
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2026, p.106
