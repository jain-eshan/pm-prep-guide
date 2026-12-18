---
id: google-cloud-agent-signups
slug: google-cloud-agent-signups
title: "Signups for an AI agent platform are growing but production usage is flat: diagnose it"
section: practise
group: cases
order: 48
minutes: 45
level: case
status: draft
as_of: 2026-12-17
summary: "An AI platform root cause case reported at Google, Netflix and Stripe, set here at Google Cloud: signups climb while live usage stays flat, and you have to tell mix from rate and find the lever that gets agents into production."
prereqs: [b8-rca, b14-ai, i13-data-analytics-enterprise-ai]
related: [b8-rca, b14-ai, b6-metrics]
tags: [case, rca, ai, agents, funnel, cohorts, enterprise]
type: rca
question_type: rca
industry: i13-data-analytics-enterprise-ai
companies: [Google, Netflix, Stripe]
difficulty: 3
round_length: big-tech 45
source: aced
answer_status: none
---

# Signups for an AI agent platform are growing but production usage is flat: diagnose it

One line on the chart goes up, the other stays flat, and somebody wants to know why. You'll practise telling a change in who signs up from a change in what users do, and then finding where an AI platform's committed builders get stuck. It takes 45 minutes: read the prompt, close the page and answer out loud for 40, then work through the guide. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "Signups for your AI platform are growing but production usage is flat. How do you diagnose it?"

**Setting.** Reported on Aced as a PM interview question at Google, Netflix and Stripe.[^1] This version sets it at a Google Cloud platform where developers and companies build and run AI agents. Take 45 minutes, the length of a typical big-tech product case. The [Data, analytics and enterprise AI brief](#i13-data-analytics-enterprise-ai) gives you enough background.

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up.

| If they ask about | Tell them |
|---|---|
| The product | Anyone can sign up, create a project and build an agent on Gemini models |
| Production usage | Weekly tokens served to organisations with at least one agent taking live end-user traffic. Test and dev usage does not count |
| Measurement | No change to definitions or tracking in the last three months |
| Size and shape | Signups grew steadily, about 30% in three months, from 30,000 a month to 39,000. New organisations reaching production within 90 days went from 1,200 a month to 1,245. No spike or drop |
| Outside factors | No competitor move, no regulation change, no seasonality |
| Product changes | No major release. Price, latency, availability and model quality unchanged |
| Go-to-market changes | A free-credits campaign with hackathons, mostly India and Southeast Asia, launched 10 weeks ago |
| Signups by source | Enterprise-sourced flat at 6,000 a month, 12% reach production. Self-serve went from 24,000 to 33,000; the older self-serve base reaches production at 2% |
| The campaign cohort | 9,000 extra signups a month, all of the self-serve growth. 0.5% reach production |
| The enterprise funnel | Of 6,000 a month: 60% activate within 14 days, 35% build a prototype, 20% submit for security or evaluation review, 12% go live. 40% of those who submit wait more than 60 days |
| Enterprise support tickets | Tickets asking how to prove an agent is good enough to ship have doubled |
| Is the cohort just young | Its conversion curve flattens after week 6 |
| Bots (use as an interruption) | Data science says 3% of campaign signups are bots |
| Team | 2 engineers and 8 weeks for anything you build |

**Follow-up questions, one at a time.**

1. After they find the campaign: "Data science says a chunk of the campaign signups are bots. Does that change your plan?" Give 3% only if they ask how big.
2. If they propose an evaluation tool: "What does it actually test, what does the report say, and who reads it?"
3. After they pick a North Star: "How could production tokens go up while the platform gets worse?"

**Change one constraint.**

- When they plan to speed up the review: "The review gate belongs to the customer's security team, and you have 2 engineers and 8 weeks. What do you ship?" A strong candidate stops trying to change the customer's process and ships something that leaves the reviewers with less to ask. They say what they dropped, and hand the credits change to the people who own pricing.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Two lines are moving apart, and the interviewer wants to see you turn them into one ratio and ask whether the users changed or their behaviour did. After that comes the harder part, which is finding what actually gets agents live. It's often somewhere other than the cause of the flat line.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What counts as a signup and as production, and is the gap sudden or gradual? | About a tenth |
| Frame the gap | What is signup to production as a ratio, then and now, and is this mix or rate? | About a tenth |
| Sweep | Did anything change outside, in the product, or in how we acquire users? | About a tenth |
| Split | Which source and group of users does the growth come from, and does the sum tie to the headline? | About a fifth |
| Find the lever | Where in the funnel do serious builders stall, and why? | About a sixth |
| Fix and mechanism | What do I ship, what does it actually do, and who sees the output? | About a sixth |
| Test, metric, close | What proves it worked, what number makes me undo it, and what stops a repeat? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Regression or mix | Hunt for a broken onboarding step, or check who is signing up | You ruled out product changes with direct questions, then split by source before guessing |
| What to do about the growth source | Cut it, ignore it, or change what it rewards | You kept the top of the funnel and tied any incentive to progress towards going live |
| Where to push for growth | Push more new users through, or unblock users who stall late in the funnel | You sized the stalled work at each stage before choosing where to push |
| North Star | Signups, tokens, or live organisations | It's one number where up means good, with tokens as a health check and a way to catch one account skewing it |

### 4. Numbers worth reaching for

- Signup to production, before and now: new production organisations divided by signups.
- The cohort sum: each source's signups x its rate to production, added up, should match the headline.
- Funnel drops: the gap between each enterprise stage, and how many submitted teams are stuck in review.
- A target from the funnel: enterprise signups x share that submit x the review-to-live rate you aim for.

### 5. Where strong answers tend to land

Strong answers tend to turn the two lines into one ratio and test mix before rate, splitting by how users arrived before guessing at a broken step. Knowing why the line is flat doesn't end the case for them. They go on to ask where the users who have done the most work stall, and they say what their fix produces and who reads it. If a headline is about the wider business, they don't use it as evidence about this one funnel.

### 6. Traps

- Stopping at the first cause: what explains the flat line may not be how production grows, so look next at where committed users stall.
- Forgetting the cohort is young: ask whether its conversion is still climbing before calling it low quality.
- "We'll add evals" with no detail: say what is tested, what pass bar, what the report shows and who reads it.
- Tokens as the only success number: one looping agent can raise tokens, so pair it with live organisations and cost per task.
- Promising to speed up a step you do not own: ask who owns each gate before you plan to change it.

### 7. Check yourself after you try it

- Did I turn the two numbers into one ratio and name mix versus rate?
- Did my cohort sum tie back to the headline?
- Did each cause come with a result that would rule it out?
- Did I check whether the campaign cohort was simply too new?
- Could I explain what my fix produces and who reads it?
- Did I check that my North Star cannot rise while the platform gets worse, and name an alert that would catch this gap sooner next time?
:::

## Score yourself

This is an analytical and execution case with an AI product, so it adds one row from the technical rubric. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) and the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Work on your lowest row before you try another case.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | "Onboarding must be broken" before splitting anything | A ratio, a sweep, a split by source that ties to the headline, and a parked caveat brought back |
| Metric judgment | "Grow tokens" | A North Star that cannot rise while the platform gets worse, with a named health check and guardrails |
| Execution | "Run more hackathons and monitor" | A holdout test on the group the fix targets, a target built from the funnel and a stated undo number |
| Communication | Goes through every split before giving a view | Gives the diagnosis in one line, then the lever and the plan |
| Failure mode awareness | No mention of how an agent fails in production | Names wrong answers, unsafe actions and a grader that needs human spot checks before being asked |

::: sources
Built on:
- Aced question 6615
Cited: 1 web source, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
:::

[^1]: Aced question 6615, [aced.io](https://www.aced.io/questions/6615)
