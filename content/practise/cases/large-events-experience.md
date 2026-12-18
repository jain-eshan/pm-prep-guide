---
id: large-events-experience
slug: large-events-experience
title: "Design a better experience for attending large events, then build and test it"
section: practise
group: cases
order: 3
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "A design case reported at JP Morgan and Uber: pick a goal, a user and one moment at a large event, then show the experience, how it works and how you would test it, keeping one thread from goal to metric."
prereqs: [b2-product-design, b7-experimentation, i09-streaming-music-entertainment]
related: [b2-product-design, b7-experimentation]
tags: [case, live-events, concerts, ticketing, queues, experiment]
type: design
question_type: design
industry: i09-streaming-music-entertainment
companies: [JP Morgan, Uber]
difficulty: 2
round_length: campus 30
source: aced
answer_status: none
---

# Design a better experience for attending large events, then build and test it

In 30 minutes you practise carrying one idea for a 24,000-person event all the way through: who it is for, how it works, what the attendee sees and how you would test it. Read the prompt, close the page and answer out loud for 25 minutes before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "Design a better experience for attending large events. How would you implement and test it? What would the user experience look like?"

**Setting.** No company is named in the prompt; the kit sets it at a ticketing and live events app in India. Reported on Aced by candidates at JP Morgan and Uber.[^1] Give yourself 30 minutes, the length of a typical campus case. The [Streaming, music and entertainment brief](#i09-streaming-music-entertainment) covers live events and ticketing.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case and the numbers agree with each other. Only the survey in the news row is real. The prompt has four asks: design it, implement it, test it, show the experience. Probe each once.

| If they ask about | Tell them |
|---|---|
| Whose product | A ticketing and live events app in India. It sells the ticket but does not run gates, staff or food |
| Which events | Concerts and sports with 20,000 or more people |
| The goal | Hold it until asked. Then: people who come back for another event, and fewer complaints |
| Team and time | One PM, 6 engineers, one designer, one analyst. 6 months. No hardware. Pilots at 2 venues |
| One typical show | 24,000 attendees; 40% of them (9,600) must swap a ticket for a wristband at the venue; 10 exchange counters, each serving 6 people a minute, so 60 a minute in all |
| When people arrive | 70% of those who need a wristband (6,720) arrive in the last 60 minutes before doors |
| Data | Ticket, gate and section for every buyer; doors and start times. The 2 pilot venues can share gate scan logs from their last 5 events |
| Repeat attendance | 28% of attendees buy another event within 6 months |
| The venue's view | They welcome anything that spreads arrivals, but will not change gates or staffing for a pilot |
| Recent news (only if they ask about the market) | A BookMyShow Live survey reported in October 2026 found that 66% of surveyed concert-goers named the whole crowd singing together as their strongest moment.[^2] If they raise it, ask what it changes. A good response protects that moment from anything that pulls people into their screens. Never mark anyone down for not knowing the news |

**Follow-up questions, one at a time.**

1. In problems: "Walk me through the 40 minutes before doors for this person."
2. After the pick: "Only one idea ships. Which, and how would it actually work: what does the app know, from where, and what happens when it is wrong?"
3. After the test plan: "The result is flat after two events. What do you do?"

**Change one constraint.**

- After the pick: "The venue will not let you touch anything on site: no signs, no counters, no staff." A strong candidate keeps the pick, moves everything into what the attendee carries on their phone, and says what that loses.
:::

## Answer guide

::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether one thread holds from goal to user to problem to metric, and whether you can say how your pick works and how a test would prove it. The weakest of the four asks sets the score.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify and plan | Whose product, which events, what does leadership want, what can I touch? | About a tenth |
| Goal | Which business outcome do I chase, and which becomes a guardrail? | About a fifteenth |
| Users | Which group carries the pain and the next purchase? | About a tenth |
| Problems | What is one person's day, and which moment can we act on before it happens? | About a seventh |
| Solutions and pick | Which ideas use different levers, which one ships, what is cut? | About a sixth |
| Experience and mechanism | What does one person see, moment by moment, and what does the system need to know? | About a fifth |
| Metrics and test | What number measures the moment, what is the unit of the test, and when do I stop? | About a sixth |
| Close | Did I answer all four asks, and which one would I defend first if pushed? | About a thirtieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Which goal | Repeat attendance, spend at the event, or crowd safety | A goal the app can move after the sale, with safety kept as a guardrail |
| Which moment | Getting in, finding friends, or getting home | A moment a sum from the kit shows is painful, that the app can reach with data it already holds |
| What lever | A venue tool, a social map, or a plan on the attendee's phone | One that does not need the venue to change anything |
| The unit of the test | Randomise people, or randomise gates or events | Gates or events, because one person's choice shortens the queue for everyone behind them |

### 4. Numbers worth reaching for

- Counter capacity: counters x people served per minute.
- Peak arrival rate: people who need the counter x the share arriving in the last hour, divided by 60.
- Queue at the peak: (arrival rate minus capacity) x minutes of peak, and the wait that creates.
- Take-up you need: the arrivals you must move out of the peak, divided by the people who see your feature.

### 5. Where strong answers tend to land

Strong answers tend to pick the user by who carries the day's work and the next purchase, and the moment by a sum on the kit's numbers rather than by what is most fun to design. They check what the app already knows before anyone reaches the venue. They justify the idea with arithmetic rather than a feeling and plan for weak signal on site. They refuse anything that pulls the crowd onto phones during the show itself.

### 6. Traps

- Running every idea through build and test: take only your pick through the last three asks.
- A metric that does not measure your moment: if the problem is entry, measure entry, and read repeat attendance later.
- A threshold with no source: derive the target from your own sum, or say what you would measure first.
- Randomising people for a queue problem: the control group stands in the same queue. Randomise gates or events.
- Forgetting the network: a phone feature at a 24,000-person gate needs to work offline.

### 7. Check yourself after you try it

- Did I pick one goal, one user and one moment before ideas?
- Did my problem sentence have no fix inside it?
- Did I walk one person through the experience, moment by moment?
- Did I say what the system knows, where from, and what breaks?
- Did I show a sum that explains why the idea could work?
- Would my test still give a clean answer when the control group stands in the same queue?
:::

## Score yourself

This is a product sense case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | "Make events more fun" | A goal the app can move after the sale, a guardrail named, and why an app that sells tickets can act here at all |
| User-centricity | "Young people who like concerts" | One user named by the job they carry on the day, with the 40 minutes before doors described |
| Product taste | A friend map, a food app and an augmented reality show | Ideas on different levers, one pick that needs nothing from the venue, a cut list and a moment-by-moment walk |
| Metrics and test | "Measure satisfaction, run an A/B test" | A metric that measures the picked moment, a target derived from a sum, a test unit that suits a shared queue, and a stop rule |
| Communication | Covers three of the four asks | Answers all four asks on one thread and closes answer first |

::: sources
Built on:
- Aced question bank
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::

[^1]: Aced question 217, [aced.io](https://www.aced.io/questions/217)
[^2]: Curly Tales, October 2026, [report on the BookMyShow Live concert survey](https://curlytales.com/india/trending/of-indians-attend-live-concerts-to-feel-emotionally-healed-reveals-bms-report/)
