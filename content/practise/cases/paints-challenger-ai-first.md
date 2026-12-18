---
id: paints-challenger-ai-first
slug: paints-challenger-ai-first
title: "Tell a paints challenger where AI should go first"
section: practise
group: cases
order: 55
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "An AI strategy case at a challenger paints brand in India: size each place AI could work against the CEO's goal, pick one, and say what the AI does and what happens when it is wrong."
prereqs: [b9-strategy, b14-ai, i23-retail-fmcg-supply-chain]
related: [b9-strategy, b14-ai]
tags: [case, ai, paints, dealers, retail, market-share]
type: strategy
question_type: strategy
industry: i23-retail-fmcg-supply-chain
companies: []
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Tell a paints challenger where AI should go first

In 30 minutes you practise sizing every place AI could go against the CEO's goal, then picking one and saying what happens when the AI gets it wrong. Answer out loud before you read past the prompt. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "The CEO of an Indian paints company, a challenger brand, asks you where AI should go first in her business. What do you tell her?"

**Setting.** Company: a fictional challenger paints brand in India, where a repaint usually involves three people: the homeowner who pays, the painter who advises and the dealer who mixes and sells the paint. An original case written for this guide. Give yourself 30 minutes, the length of a typical campus case. The [Retail, FMCG (fast-moving consumer goods) and supply chain brief](#i23-retail-fmcg-supply-chain) covers how dealer channels work.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers add up with each other.

| If they ask about | Tell them |
|---|---|
| Her goal | Gain 2 points of market share in two years. No extra dealer margin, because rivals already pay more |
| Team and time | One squad of 8 engineers, 2 of them in machine learning (ML). 6 months to get something live |
| How it sells | Almost entirely through about 8,000 dealers. The top 1,500 give about 70% of volume |
| Painters | About 40,000 registered. A painter's word decides the brand in about 6 of 10 sales (60%) |
| Known loss | About 1 in 10 sales (10%) is missed because the dealer lacks the right shade or base. It is the only loss anyone has measured |
| Not tracked | Which painter sent which sale. Dealers order mostly by phone and WhatsApp |
| Market share today | Not on your sheet. Ask them to assume a number and say it |

**Follow-up questions, one at a time.**

1. If they go straight to a painter app or a room visualiser: "What do you know about the size of that problem?"
2. "What does AI add over a simple rule, and what happens when it is wrong in front of the person using it?"
3. "Your pick covers only part of her goal. Why go there first?"

**Change one constraint.**

- Around the design: "The squad is now four engineers, and the two ML hires are gone for six months. What changes?" A strong candidate ships the simplest version that still tests the idea, says what stays and what is cut, and does not ask for more time.
:::

## Answer guide


::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you size each place AI could go against the CEO's goal before you pick. Then whether you know what the AI does that a plain rule cannot, and what it costs when it is wrong.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | What is her goal, what can I build with, and where is the brand known to lose sales? | About a tenth |
| Map | Where from factory to wall could AI work, in places that fail for different reasons? | About a tenth |
| Size against the goal | How much of the share goal could each place deliver, with my assumptions said aloud? | About a fifth |
| Pick | Which place is measured, shippable with this team, and sets up the next build? | About a tenth |
| What the AI does | What is its one job, what is the plain baseline, and how does it fit how people work today? | About a fifth |
| Failure and safety | What does a wrong output cost, who catches it, and how do I test before launch? | About a sixth |
| Metric and close | Which number, chained to share, says it worked, and which number stops it? | About a sixth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Where to start | The homeowner, the painter, the dealer shelf, the factory | A place you can size from what you know, checked against the goal, that this team can ship in six months |
| Model or rule | Build a model, or ship a rule first | A rule as the baseline and a bar the model must beat, agreed before launch |
| How it reaches people | A new app, or the channel they already use | No new habit for a busy user; the design follows how that person works today |
| Honesty about size | Claim the whole goal, or say what share this covers | Saying what the pick does not deliver and what comes next |

### 4. Numbers worth reaching for

- Sales won back: share of sales missed x share of the miss you can fix x share of volume your coverage reaches.
- Share points: extra sales as a share of today's sales x today's market share, which you assume and say.
- The painter route: how much painter-led sales would have to grow to close the whole goal on its own.

### 5. Where strong answers tend to land

Strong answers tend to ask what loss has actually been measured before they get excited about any use of AI, and they prefer an option they can size over one they can only describe. They size every option against the share goal and admit when no single place delivers all of it. They keep the AI's job narrow, with a plain rule as the baseline and a person able to overrule it, and they limit what a wrong output can cost. They fit the product to how its user works today instead of asking for a new habit.

### 6. Traps

- Picking the flashiest idea: a visualiser may be fun, but ask what loss it fixes and how big it is.
- No size per option: one line each against the goal, with the assumed share said aloud.
- Calling everything AI: say what a rule would do and the bar a model has to beat.
- Ignoring wrong outputs: name what each kind of error costs and who catches it.
- Mixing percent and percentage points: 2 points of share is not 2% more sales.

### 7. Check yourself after you try it

- Did I ask for the goal, the team and any measured loss before mapping?
- Did I size each option against the share goal?
- Did I say what my pick does not deliver?
- Did I name a plain baseline and the bar the AI must beat?
- Did I say what happens when the AI is wrong, and who catches it?
- Could I show, step by step, how my first metric adds up to points of share, and what result would stop the rollout?
:::

## Score yourself

This is a strategy case with an AI build in it. Score each row from 1 to 5 using the [strategy rubric](#r8-interviewer-rubrics~strategy-rubric), and the last row with the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business model fluency | "AI will help the brand grow" | Ties the pick to share points and to the rule against extra dealer margin |
| Decision quality | Picks the visualiser because it is new | Picks on a stated criterion, answers the strongest rival option, and says what moves the next build forward |
| Structural clarity | Ideas, then a metric unrelated to the pick | Map, size, pick, design, metric, each built on the last |
| Genuine point of view | A list of AI uses any company could have | An answer that only fits a challenger selling through dealers and painters |
| Failure mode awareness | "The model will be accurate" | Names each way the AI can be wrong, what each costs the person using it, and what contains the damage |

::: sources
Built on:
- An original case written for this guide
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::
