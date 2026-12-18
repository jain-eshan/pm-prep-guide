---
id: gmail-improve
slug: gmail-improve
title: "Improve Gmail"
section: practise
group: cases
order: 31
minutes: 45
level: case
status: draft
as_of: 2026-12-17
summary: "A Gmail improvement case with no facts handed over: choose a goal, a user and one problem in a product everyone uses, then defend a pick against what Google already ships."
prereqs: [b3-product-improvement, i07-google-ecosystem]
related: [b3-product-improvement]
tags: [case, email, google, productivity, ai-features, open-prompt]
type: improvement
question_type: improvement
industry: i07-google-ecosystem
companies: [Google, Stripe, Meta, Monday]
difficulty: 3
round_length: big-tech 45
source: aced
answer_status: none
---

# Improve Gmail

After this case you can narrow the widest prompt there is to one goal, one user and one problem, and defend a pick against what Gmail already ships. It takes 45 minutes: read the prompt, close the page and answer out loud for 35 to 40, then work through the guide. A friend playing the interviewer opens the kit; you do not.

## The prompt

> "How would you improve Gmail?"

**Setting.** Gmail, Google's email product. Reported on Aced by candidates at Google, Stripe, Meta and Monday.[^1] Give yourself 45 minutes, the length of a typical big-tech product case. The [Google ecosystem brief](#i07-google-ecosystem) covers how Google's products feed each other.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. This case has no numbers: if they ask for a real statistic, say "Use whatever you believe." The facts below are invented for this case, except the news item, which is real. Play a calm interviewer who asks "why" after most claims.

| If they ask about | Tell them |
|---|---|
| Who they are and the team | The PM for Gmail. One designer, about ten engineers, and a Gemini team they can partner with but do not control |
| Timeline | Version one in six to nine months. Think two to three years for the vision |
| Product and platform | Consumer Gmail, mobile and web, global. They may pick a region if they say why |
| Workspace and business users | Out of scope unless they argue why they matter for their goal |
| The goal | "You tell me which goal matters most for Gmail, and defend it." Never pick it for them |
| What Gmail already has | Tabs, labels, search, snooze, suggested replies, thread summaries and help me write. Nothing beyond that |
| A separate app | Allowed, but they must justify not building it inside Gmail |
| What people receive | Most mail in an average inbox is machine sent: bills, receipts, promotions, notifications. Person to person mail is the minority but gets the most attention. Many people keep large unread counts. No figures |
| Research on their chosen segment | Give once, only if asked: people in that group worry less about the volume and more about missing something that matters inside it |
| Risks | Anything that reads message content falls under privacy rules, and the Gemini team has limited capacity |
| A cut you have no data for | "Flat" or "we have not cut it that way." Do not create a second cause |
| Recent news (only if they ask about the market) | From 19 October 2026, Google has been reported rolling out an AI Inbox view in Gmail: a separate page of suggested to-dos and topics to catch up on, paid plans only, US only and English only for now.[^2] <span class="badge unconfirmed">Unconfirmed</span> Never mark anyone down for not knowing it |

**Follow-up questions, one at a time.**

1. After the mission: "What is Gmail for, in one sentence, and why that goal over the others?"
2. In solutions, if they used the machine sent mail fact earlier: "You told me most mail is machine sent. Where does your pick touch that mail?"
3. After the North Star: "How would this number go up while the problem you picked gets worse?"

**Change one constraint.**

- After the pick: "The Gemini team cannot give you any capacity for the next two quarters." A strong candidate re-scopes to a version that needs no new model work and keeps the same problem. If their pick used no AI, use "Legal says nothing may read message bodies for this user group" instead.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you can turn the widest possible prompt into one goal, one user and one problem, then defend a pick that Google is not already shipping.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and plan | Which user, platform and constraints change what I build? | About a tenth |
| Mission and goal | What is Gmail for, and which one goal do I chase here? | About a tenth |
| Users | Who sends and receives, and which behaviour-based group hurts most? | About a fifth |
| Problems | What does a day in this person's inbox look like, and where does it bite? | About a fifth |
| Solutions | Which ideas work in different ways, which wins, and how does it work behind the screen? | About a quarter |
| Metrics and risks | What number mirrors the problem, and what must not get worse? | About a seventh |
| Close | Can I say what Gmail ships first, for whom, and what changes in the inbox they open tomorrow? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| The goal | Engagement, retention, acquisition or monetisation | One goal tied to Gmail's position, with a reason the others lose |
| How to cut users | By age or job, or by how they handle their inbox | Behaviour cuts that do not overlap, so the pick changes what you build |
| AI or not | Lead with a Gemini feature, or start from data Gmail already has | The cheapest mechanism that solves the problem, with a plan for when it is wrong |
| Where to stand against what ships | Ignore it, copy it, or build where it does not reach | A clear view of what exists and a gap your user falls into |

### 4. Numbers worth reaching for

- Size of your segment: Gmail users x the share who behave like your group. Say it as an assumption.
- A late-discovery rate: mail that needed action, first opened after it was due, divided by all mail that needed action.
- A guardrail: wrong items shown, divided by items shown, with the error rate your user would forgive.

### 5. Where strong answers tend to land

Strong answers tend to commit to one goal, then group people by how they handle their inbox and ask what that group is afraid of losing before naming any feature. They tend to choose a first version that is cheap to build and safe on privacy, and leave the hardest cases for later. They say how the feature behaves when it is wrong and where it sits next to what Gmail already ships. They steer clear of a metric like time in app, which can rise when the product gets worse.

### 6. Traps

- Proposing something Gmail already has: check search, tabs, summaries and suggested replies before you pitch.
- Carrying two goals forward: pick one and say what you are not optimising for.
- "The AI will handle it": say what the system reads, what it returns and what is checked before the user sees it.
- Opens or replies as the North Star: a good summary can lower opens. Mirror the problem instead.
- Forgetting a fact you were given: if the interviewer told you something, use it or say why not.

### 7. Check yourself after you try it

- Did I state a one-line mission and one goal with a reason?
- Did my segments not overlap, and did I pick one on a criterion?
- Did I say the problem in one sentence with no fix inside it?
- Did my ideas differ in how they work, not only in name (a smart filter, a smart inbox, a smart label)?
- Did I explain the mechanism, including what happens when it is wrong?
- Did my North Star measure the problem I picked, with a cap on wrong items shown?
- Did I say how my idea sits next to what Gmail already ships?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Gmail should increase engagement" | A goal tied to Google's position, and a view on why now given what Gmail ships |
| User-centricity | "Professionals, students and seniors" | Behaviour-based groups, one pick, and a pain that feels found rather than assumed |
| Product taste | A smart filter, a smart inbox and a smart label | Ideas that differ in how they work, rejected for precise reasons, and one first version |
| Metrics | Opens, time in app or replies sent | A metric that mirrors the problem, a baseline source, a guardrail with a threshold |
| Communication | Lists ideas and asks if this is right | Signposts each stage, holds the pick under the flip, closes answer first |

::: sources
Built on:
- Aced question bank
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 1 item in this module
As of: 17 Dec 2026
:::

[^1]: Aced question 1413, [aced.io](https://www.aced.io/questions/1413)
[^2]: Drag blog, 19 October 2026, [summary of Google's AI Inbox announcement](https://www.dragapp.com/blog/gmail-ai-inbox/). A third-party summary; the original Google pages were not checked.
