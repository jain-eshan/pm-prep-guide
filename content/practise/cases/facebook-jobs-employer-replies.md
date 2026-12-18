---
id: facebook-jobs-employer-replies
slug: facebook-jobs-employer-replies
title: "Job listings are up 20% but employers answer fewer applicants: find out why"
section: practise
group: cases
order: 46
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A marketplace root cause case reported at Meta: Facebook Jobs grows its listings while employer replies fall, and you have to read a ratio, find which side of the market changed and fix it without losing good supply."
prereqs: [b8-rca, i25-jobs-realestate-home-services]
related: [b8-rca, b6-metrics]
tags: [case, rca, marketplace, two-sided, jobs, ratio-metrics]
type: rca
question_type: rca
industry: i25-jobs-realestate-home-services
companies: [Meta]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Job listings are up 20% but employers answer fewer applicants: find out why

When a ratio falls, most of us look at the top number and forget the bottom one. Here you'll read both, and work out which side of a jobs marketplace moved. It takes 30 minutes: read the prompt, close the page and answer out loud for 25, then work through the guide. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "You've just launched Facebook Jobs, a marketplace for employees and employers. Job listings are up 20%, but employer response time for applicants is down 20%. How would you approach this?"

**Setting.** Reported at Meta as a PM interview question.[^1] Take 30 minutes, the length of a typical campus case. The [Jobs, real estate and home services brief](#i25-jobs-realestate-home-services) gives you enough background.

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Every number here is invented for this case, and they add up. In this case Jobs lives as a tab in Marketplace plus Pages and Groups, in the US, and an application reaches the employer as a Messenger message.

| If they ask about | Tell them |
|---|---|
| What "response" means | The share of applications that get any employer message back within 3 days. It went from 50% to 40% over 6 weeks, gradually |
| Listings | About 100,000 active a week, now 120,000 |
| Applications | 1.0 million a week, now 1.25 million. Replies are flat at about 500,000 |
| Goal | Both sides coming back weekly. Hires matter most, but you cannot see them |
| Measurement | Definition and logging unchanged, no outage, no release touched the reply path |
| Outside factors | Nothing external, a normal hiring period |
| Employers who posted before the launch push | 100,000 listings, 1.0 million applications, 49% reply |
| Employers who joined in the 6 weeks | 20,000 listings, 250,000 applications, 4% reply |
| Who the new employers are | Mostly staffing agencies and multi-location chains, posting in batches through Business Suite: warehouse, delivery and cleaning roles, pay shown, listings left open |
| Other cuts | Geography, platform and applicant mix flat. Applications per applicant 3.1 to 3.3 |
| What an employer sees (only if asked about the journey) | The application lands in Messenger, in message requests unless already connected. One push, no reminder. No applicant inbox, no still-hiring check, no expiry |
| Survey of new employers | Most leave roles open and do not check Messenger. Many did not know applicants were waiting |
| Team | One PM, six engineers, one quarter, no extra budget |

**Follow-up questions, one at a time.**

1. If they read "response time down" as faster replies: "Check what the metric measures."
2. After they find the new employers: "Walk me through what a small employer sees on her phone when an application arrives, and what happens if she ignores it."
3. After they pick a North Star: "How could that number rise while the marketplace gets worse?"

**Change one constraint.**

- When they propose ranking or closing listings: "Policy says you cannot delist or throttle an employer's listing without 30 days' notice." A strong candidate keeps the plan and sees that ranking down counts as throttling too. They ship the changes that need no notice first, and start the notice clock now.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

The interviewer wants to see you read a ratio as a top and a bottom, and notice which one moved. Then can you tell who caused the problem from what is broken for everyone, and fix it without punishing the employers who do reply?

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What exactly is "response", over what window, and since when? | About a tenth |
| Read the ratio | Did replies fall, or did applications grow while replies stayed put? | About a tenth |
| Goal | What does a healthy Jobs marketplace look like, and is a listing count value or just supply? | About a twentieth |
| Rank causes | Mix, applicant surge, product friction or outside shift: what confirms each, and what rules it out? | About a fifth |
| Confirm and explain | Which group of employers explains the drop, who are they, and what do they see in the product? | About a fifth |
| Fix | What makes waiting applicants visible, and what makes ignoring them cost something? | About a fifth |
| Test, metric, close | What one number, what guardrails, and what makes me roll back? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Is listing growth good news | Count it as traction, or ask what the listings produce | You tied supply to the goal before trusting the 20% |
| Mix or rate | Assume every employer got slower, or split employers into groups | Your split matches what changed in the period and adds back up to the headline |
| Who the fix touches | Everyone, or the cohort that caused the drop | You know which employers still reply before any change reaches them |
| How hard to push | Bans and caps, or visibility first and penalties after notice | You start with changes that don't punish anyone, so you learn whether employers simply didn't know |

### 4. Numbers worth reaching for

- Replies: applications x reply share, before and now. Compare the two.
- The cohort sum: each cohort's applications x its reply share, added, over total applications.
- Applications per listing for the older employers, to test the "too many applicants" story.
- A target: what the new cohort's reply share has to become for the overall share to reach your goal.

### 5. Where strong answers tend to land

Strong answers tend to split the ratio into applications and replies before naming any cause, and then split employers by the change that came with the 20% growth. Once one group explains the drop, they ask who those employers are and go through what one of them sees when an application arrives. They separate what triggered the fall from the product gap that let it happen. They try changes that inform employers before changes that punish them, and they check who any fix hits before they let it shrink supply.

### 6. Traps

- Reading "response time down" as good news: pin the definition before any cause.
- Treating the 20% listing growth as traction: ask what each listing produces for applicants.
- Hypotheses you can't rule out: say what result would clear each cause, then find one split that tests several.
- A cap or ban for everyone: check which employers still reply before a blanket fix hits them.
- Metrics that drift: if you defined reply share, keep it through the test and the close.

### 7. Check yourself after you try it

- Did I define the metric and both parts of the ratio first?
- Did I ask what the marketplace is trying to achieve?
- Did each cause come with a check that would confirm it and one that would rule it out?
- Did my cohort sum tie to the headline?
- Could I describe what an employer sees, step by step, after my fix?
- Did I name the reply share I would aim for, and the fall in responsive listings that would make me roll back?
:::

## Score yourself

This is an analytical and execution case. Score each row from 1 to 5 using the [analytical and execution rubric](#r8-interviewer-rubrics~analytical-and-execution-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Practise whatever scored lowest next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Investigation | Lists ten causes and asks for every possible split | A ratio read in one line, ranked causes, and one split by employer group that settles two of them |
| Metric judgment | "Faster response time" one minute, reply share the next | One reply-share definition held throughout, with guardrails on responsive supply and applicant return |
| Execution | "Delist employers who do not reply" | Orders fixes from easy to undo to punitive, works inside the notice rule, tests at the employer level and gives a rollback number |
| Communication | Explains every cut before saying what is wrong | Gives the cause, its size and the first fix in one line when asked |
| Curiosity | Stops at "new employers reply less" | Asks who they are, how they post and what they see when an application arrives |

::: sources
Built on:
- Aced question 4367
Cited: 1 web source, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
:::

[^1]: Aced question 4367, [aced.io](https://www.aced.io/questions/4367)
