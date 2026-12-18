---
id: jiohotstar-tadka-ai-feature
slug: jiohotstar-tadka-ai-feature
title: "Design an AI feature for JioHotstar's micro-drama section"
section: practise
group: cases
order: 17
minutes: 45
level: case
status: draft
as_of: 2026-12-17
summary: "An open AI design case set at JioHotstar: turn 'design an AI feature' into one viewer, one measured gap and one feature, and show how the AI is kept honest."
prereqs: [b2-product-design, b14-ai, i09-streaming-music-entertainment]
related: [b2-product-design, b14-ai]
tags: [case, ai, streaming, retention, language, content]
type: design
question_type: design
industry: i09-streaming-music-entertainment
companies: [JioHotstar]
difficulty: 3
round_length: big-tech 45
source: original
answer_status: none
---

# Design an AI feature for JioHotstar's micro-drama section

"Design an AI feature" is so open that it's tempting to name something clever in the first minute. You'll practise narrowing it to one viewer and one feature you can defend, with a plan for when the AI gets it wrong. It takes 45 minutes. Read the prompt, close the page and answer out loud for 40 minutes before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "The head of Tadka wants one AI idea for the planning meeting. You are a PM at JioHotstar. Design an AI feature for Tadka, our vertical micro-drama section."

**Setting.** This is an original case written for the guide, set at JioHotstar and adapted from Aced question 3691.[^1] Tadka launched inside the JioHotstar app in April 2026.[^2] Take 45 minutes, the length of a typical big-tech product case. The [Streaming, music and entertainment brief](#i09-streaming-music-entertainment) and the [AI module](#b14-ai) give you the background.

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. Everything in this table is invented for this case, including Tadka's format and its studio deals, except the news row. Viewer numbers are an index per 100 first-time viewers, not real Tadka figures, and they add up with each other.

| If they ask about | Tell them |
|---|---|
| What Tadka is | Vertical micro-dramas inside the JioHotstar app. Episodes run 30 to 60 seconds, series run 40 to 60 episodes. Free with ads |
| The goal | Get first-time viewers to finish a series and come back within a week. A flood of first-timers arrive and most never return |
| Team, time, limits | Two squads, about 12 engineers, one quarter to a first version. No new rights spend, no pricing change |
| Content rules | About 50 studio partners own their episodes and must approve any change. No cloning of actors' voices or faces |
| The funnel today | Of 100 first-time viewers: 100 start episode 1, 55 reach episode 3, 25 reach episode 10, 12 finish a series, 25 return within 7 days |
| Language (only if they ask about language or who drops off) | 7 in 10 titles are Hindi. 50 of 100 new viewers watch in their first language and finish at 16 per 100. The other 50 watch in another language and finish at 8 per 100 |
| Where people drop (only on a direct question) | Viewers watching outside their first language drop most between episodes 3 and 8. Viewers who come back after 3 or more days are lost more often |
| Data | Watch logs per episode, language setting, device, drop-off points. Studio scripts exist for 8 of the top 10 series |
| AI quality (only if asked) | In early tests, about 5 in 100 viewers rated an AI dub as bad |
| After a finish | About 3 in 4 viewers who finish one series start a second |
| Testing | A/B tests are fine with a 10% holdout; results can be read in six weeks. Notification opt-outs rise sharply above 2 nudges a week |
| Revenue or ad rates | "Not relevant to this decision. Assume ads continue as today" |
| Cost of the AI work per title | "Not known. Estimate it roughly and show me how you keep it in check" |
| Recent news (only if they ask about the market) | JioStar was reported on 14 July 2026 to be betting on AI-made shows.[^3] If they raise it, ask: "Some viewers are wary of AI content. What does that do to your plan?" Never mark anyone down for not knowing the news |

**Follow-up questions, one at a time.**

1. In problems, while they are fluent: "The head of Tadka says people come to scroll, not to follow a story. Why would they finish anything?"
2. After their pick: "Between the viewer's tap and the AI output reaching the screen, what happens, and what does it do when the output is wrong?"
3. In metrics: "Your number can rise if people just sit through a worse version. How does it not?"

**Change one constraint.**

- In solutions: "Legal says any AI change to an episode, audio or text, needs studio approval per title, and only 8 titles are approved at launch. What changes?" A strong candidate starts with those titles and keeps the test design. They have a fallback for titles without approval, and use early results to win more approvals.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Asking for the funnel is what turns this brief into one viewer, one measured gap and one feature, and the interviewer is waiting to see if you ask. They also want you to treat the AI as a system that needs a quality bar, a fallback and a human in charge.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What does Tadka want, what can I not change, and what data do we have? | About a tenth |
| Goal | Which one outcome am I designing for, finishing or returning? | About a fifteenth |
| Users | Who watches, by motivation, and who can be helped to finish? | About a sixth |
| Problems | Where in a viewer's first week does the story break, and why? | About a sixth |
| Solutions and the AI checks | Three ideas on different levers; the pick, how it works, how bad output is stopped | About a quarter |
| Metrics and risks | What number moves, from where to where, and what makes me stop? | About an eighth |
| Close | What does the head of Tadka take into the planning meeting, and what gets tested first? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| Which viewer | The biggest group, all viewers, or a group named by why they watch | You grouped viewers by why they watch, and chose this group because the funnel shows a gap a product could close |
| Which pain | Boredom, forgetting the story, not understanding the dialogue, distrust of the content | You asked for the funnel, and a gap of a known size backs the pain |
| Which AI job | Generate new episodes, recap the story, translate or dub, give studios tools | The job is narrow, fixes the pain you picked, and studios can approve it |
| How to keep it honest | "The model is good", or a bar, a test, a fallback and a flag | You set a pass bar before launch, a fallback when output is missing or flagged, and a label viewers can see |

### 4. Numbers worth reaching for

- The funnel by episode, then split by any group the data allows. The gap between groups is the size of the prize.
- What closing the gap is worth: viewers in the weaker group x (rate of the stronger group minus their own rate), added back to total finishers.
- A stop number: the smallest lift worth the squads' quarter, and the share of bad-output flags at which you pull back.
- Cost per title: a rough estimate of preparing one series with AI and a human check, against the extra finishers it could bring. The kit has no figure, so state your assumption.

### 5. Where strong answers tend to land

Strong answers tend to ask who drops off, and where, before choosing a feature, and they let the size of a gap pick the viewer. They give the AI one narrow job that studios can approve title by title, with a plain fallback when the output fails. Viewers can see that AI was used and can switch it off easily. They stay away from generating new content and from adding more notifications.

### 6. Traps

- Picking a feature before the funnel: ask where viewers drop and who drops, then pick.
- Segments by age: a 22-year-old scroller and a 22-year-old story-seeker want different things, so split by why they watch.
- "The AI handles it": say what the job is, what the bar is, what a wrong output costs and what the viewer sees instead.
- A metric that a worse product can raise: pair your finish metric with a guardrail on bad-output flags or on finishes in the original version.
- Forgetting the studios: they approve every change, so say how you'll win them over before the interviewer's changed constraint makes you.

### 7. Check yourself after you try it

- Did I ask for the goal and the funnel before I named a feature?
- Did I pick one viewer by motivation, with a criterion tied to finishing?
- Did I say the problem in one sentence with no feature or "AI" in it?
- Did I give three ideas on different levers and pick one with a reason?
- Did I cover the AI job, the bar, the fallback, the pre-launch test and who approves?
- Did my finish metric come with a check that catches viewers sitting through a worse version?
- When approvals shrank to a few titles, did I narrow the launch instead of changing the idea?
:::

## Score yourself

This is an AI product design case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric), plus one row from the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Whatever scored lowest is what to practise next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| User-centricity | "Young Indians who like short videos" | A viewer picked by motivation, a concrete moment where that viewer leaves, and the funnel gap that proves it |
| Product taste | Three AI ideas that all fail on quality | Ideas on different levers, one pick tied to the measured gap, and a firm list of what's dropped from version one |
| Business acumen | Ignores studios, cost and the quarter | Gates the feature to the titles that matter most, handles studio approval and keeps cost in check |
| Failure mode awareness | "We will use a good model" | A pass bar, a fallback, a viewer flag and a pre-launch test, raised before the interviewer asks |
| Communication | Loses the goal when approvals shrink | Narrows the launch, keeps the metric and the stop number, and ends on what gets tested first |

::: sources
Built on:
- Aced question 3691 (adapted)
Cited: 3 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
:::

[^1]: Aced question 3691, [aced.io](https://www.aced.io/questions/3691)
[^2]: [Latestly, 3 April 2026](https://www.latestly.com/quickly/technology/jiohotstar-tadka-micro-drama-feature-launched-amid-ipl-surge-7378483.html)
[^3]: [Startup Fortune, 14 July 2026](https://startupfortune.com/jiostar-is-turning-ai-made-shows-into-a-real-streaming-bet/)
