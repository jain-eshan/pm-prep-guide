---
id: spotify-improve
slug: spotify-improve
title: "Improve Spotify"
section: practise
group: cases
order: 33
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A Spotify improvement case with a wide-open prompt: choose one business goal before you design, cut users by what they do, and judge your idea on the number Spotify earns from."
prereqs: [b3-product-improvement, i09-streaming-music-entertainment]
related: [b3-product-improvement]
tags: [case, music, streaming, subscription, retention, churn]
type: improvement
question_type: improvement
industry: i09-streaming-music-entertainment
companies: [Spotify, IBM, DoorDash, LinkedIn]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Improve Spotify

"Improve Spotify" invites you to talk about your own playlists. You'll practise turning it into one goal the business cares about, and then letting the data you ask for choose your user. Give it 30 minutes, and answer out loud before you read on. If a friend is playing the interviewer, only they should open the kit.

## The prompt

> "How would you improve Spotify?"

**Setting.** Spotify, the music streaming app. Reported on Aced by candidates at IBM, DoorDash, Spotify and LinkedIn.[^1] Take 30 minutes, the length of a typical campus case. For how subscription music makes money, read the [Streaming, music and entertainment brief](#i09-streaming-music-entertainment).

## Interviewer kit

::: kit
You're the interviewer. Give a fact only when the candidate asks for it, or for something close to it. The Premium base and revenue per subscriber are real.[^2] Every other number is invented for this case and they agree with each other. The case is Premium retention in disguise: the cancellation pool shows up only if they ask what leadership wants and cut users by behaviour.

| If they ask about | Tell them |
|---|---|
| Scope | Spotify today. They are the PM for the consumer app, Premium side, on iOS and Android. Market is their choice |
| The goal | Hold it until asked. Then: more Premium subscribers still paying twelve months from now. Not new sign-ups, not new content deals |
| Team, time, budget | One PM, six engineers, one designer, one data scientist. Four months to a first version. No new licensing deals; added cost under 10 euro cents per user per month |
| Size | 306M Premium subscribers paying about 4.95 euro a month each |
| Users, only if they cut by behaviour | Habit listeners (same playlists, rarely search): 45% of Premium, 14% cancel within a year, 38% of all cancellations. Explorers (search weekly, new playlists): 25%, 6%, 9%. Low-use payers (fewer than 4 listening days a month): 30%, 29%, 53%. If they cut by age or country: "We have behaviour cuts, not that one" |
| Why people cancel (survey of cancellers) | Habit listeners: not using it or forgot 12%, price 44%, switched or bundled 36%, other 8%. Explorers: 8%, 40%, 42%, 10%. Low-use payers: 48%, 25%, 17%, 10% |
| What happens before low-use payers cancel | 70% had at least three weeks of no listening before cancelling; the median gap was 5 weeks. They cancel at the next bill after the gap |
| Why they went quiet | "We do not know for sure. Most of their listening sat in one routine, mainly a commute or a workout" |
| How to reach them | 38% of low-use payers have push on, against 71% of other Premium users. Email open rate 9%. 18% are on Family or Duo, where someone else pays |
| Pause or downgrade | There is no pause option today. A cancelled subscriber can come back any time |
| The silent group, metrics stage only | About 2.5M Premium subscribers a month reach 14 days of silence; 62% of them renew at their next bill. 1.2% of people who get a marketing push turn push off |
| Testing | Standard A/B tests, holdout up to 5%. Renewal reads after one full billing cycle, up to 31 days after exposure |
| Anything tried before | Say only "A team sent a plain push last year," and keep the result for push 3 |
| Recent news (only if they ask about the market) | On 22 Oct 2026, in its Q3 update, Spotify launched Taste Profile for US Premium users: an editable view of how Spotify reads your taste.[^2] Never mark anyone down for not knowing it |

**Follow-up questions, one at a time.**

1. If the problem sentence carries its fix ("people forget, so we need reminders"): "Say that problem again without the fix in it."
2. In solutions: "A subscriber has been silent for two weeks. What happens in your product, step by step, and what does it need to know?"
3. In metrics: "A team sent a plain 'we miss you' push to silent subscribers last year, 20,000 per arm. Listening within 30 days rose from 22% to 31%. Renewal at the next bill fell from 62.0% to 61.0%. How is yours different?" If asked for the split: among those who came back, renewal was 87% without the push and 88% with it; among those who did not, 54.9% and 48.9%.

**Change one constraint.**

- After the pick, if they have not asked how to reach silent subscribers: "Only 38% of that group has push on, and email opens are 9%. Does your plan change?" If they already planned for reach, use "The squad drops from six engineers to three. What do you cut?" A strong candidate changes the plan itself, and gives a reason.
:::

## Answer guide

::: guide
::: banner
Try the case before you read this. It's the shape of a good answer, to compare yours with. Please don't memorise it.
:::

### 1. What this case is really testing

Your idea will be judged by what it does to paying subscribers, so more listening on its own won't impress anyone. The interviewer is checking whether you turn an open prompt into one business goal before you design, and then let the data you ask for pick the user.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and plan | Which part of Spotify, and what does leadership want? | About a tenth |
| Goal | What one outcome am I optimising, and what am I not? | About a fifteenth |
| Users | Which group, split by behaviour, accounts for most of that outcome? | About a sixth |
| Problems | What does one person's month look like before they leave? | About a sixth |
| Solutions and first version | Which ideas use different levers, which wins, and how does it run on day one? | About a quarter |
| Metrics and risks | What number counts paying renewals, and how could it rise while things get worse? | About a sixth |
| Close | If I stopped here, would they know which subscribers I chose, what I built for them and what number I would watch? | About a fifteenth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice hold up |
|---|---|---|
| The goal | Engagement, listening hours, new subscribers or retention | You chose one goal tied to how Spotify earns, after asking what leadership wants |
| Which users | The biggest group, the most active, or the group that cancels most | You picked on share of cancellations and how fixable the cause is, with reach in mind |
| What to build | A reminder, something new to play, or a pause or cheaper plan | It goes after the cause the user data showed, and you can trace its effect to renewals |
| What counts as success | Listening, opens, or renewals | The number counts paying subscribers, with activity as an input |

### 4. Numbers worth reaching for

- Who cancels: each group's share of the base x its churn, then each group's share of all cancellations.
- What a fix is worth: subscribers in the group x points of churn removed x yearly revenue per subscriber.
- Who you can actually reach: group size x share with push on, plus the share reachable some other way.
- How long a test needs: one full billing cycle after exposure, whatever the sample size says.

### 5. Where strong answers tend to land

Strong answers tend to ask what leadership wants before choosing a goal, then split subscribers by what they do and let each group's share of cancellations decide the pick. They look at one person's month before they leave and read the cause from that, because a survey line alone can mislead. They check whether they can reach the group before designing for it. They read success on paying subscribers, split by who came back, and distrust any number that can rise while renewals fall.

### 6. Traps

- Listening hours as the goal: they can rise while renewals fall, so tie the metric to paying subscribers.
- Splitting users by age or country: split by what people do inside Spotify.
- A generic nudge as the fix: say what yours does that a plain "we miss you" message would not.
- Ignoring reach: the people you want most often have push off, so plan a second channel or an in-app moment.
- A four-week test on renewals: renewal reads only after a full billing cycle.

### 7. Check yourself after you try it

- Did I ask what leadership wants before picking a goal?
- Did I split users by behaviour and pick on a stated criterion?
- Did I state the problem with no fix inside it?
- Did each idea pull a different lever, so one failing would not sink the others?
- Did I explain what my product does for one silent subscriber on day one?
- Did my success number count paying subscribers, read after a full billing cycle, against today's rate?
- When I heard about the earlier push, did I explain why mine is different?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Practise whatever scored lowest next.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Spotify wants more engagement" | Asks what leadership wants, then picks one goal tied to how Spotify earns and says what it will not optimise |
| User-centricity | "Students and young professionals" | Picks a behaviour group on its share of cancellations, and describes one person's month before they leave |
| Product taste | A reminder, a better reminder and a discount | Ideas on different levers, the pick tied to the cause the data showed, a clear first version |
| Metrics | "Daily active users and time spent" | A success number that counts paying subscribers in the target group, split by who returned, with a guardrail against annoying people |
| Communication | Changes the pick when the earlier push is mentioned | Uses the pilot result to improve the design, and closes with the answer first |

::: sources
Built on:
- Aced question bank
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Dec 2026
:::

[^1]: Aced question 218, [aced.io](https://www.aced.io/questions/218)
[^2]: Spotify Q3 2026 update, SEC Form 6-K Exhibit 99.1, [sec.gov](https://www.sec.gov/Archives/edgar/data/0001639920/000114036126040435/ef20084028_ex99-1.htm)
