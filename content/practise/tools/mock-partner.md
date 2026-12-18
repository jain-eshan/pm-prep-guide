---
id: mock-partner
title: Run a mock for a friend
section: practise
order: 3
minutes: 15
level: reference
status: researched-unchecked
as_of: 2026-12-17
summary: For the friend who has agreed to play the interviewer. How to run a 30-minute product case from a kit, when to give out facts, how to score it, and what to say in a 5-minute debrief.
prereqs: [r8-interviewer-rubrics]
tags: [mock, interviewer-kit, practice, scoring, debrief]
group: tools
question_type: []
industry: []
related: [razorpay-checkout-conversion, r8-interviewer-rubrics, case-spine, prep-loop]
---

# Run a mock for a friend

So a friend has asked you to interview them, and you may be wondering if you know enough to do it. You don't need to be a PM. You need a case with an interviewer kit, a timer, and the patience to say less than you want to. Read this before your first mock, which takes about 15 minutes, and keep the score sheet and the debrief script open while you run it.

The most useful thing you can do is behave like a real interviewer. Hold a few facts, give one only when they ask for it and can say why, never hint, and move on when the clock says so. You'll want to help, because they're your friend. If you do, the mock will feel nice and they won't learn anything from it.

## What you need

- **A case with an interviewer kit.** Every worked case in Practise has one. If you only have a prompt, you can build a small kit in ten minutes (see the last section).
- **30 minutes**: 25 for the case, 5 for the debrief.
- **A timer and a recording.** A phone voice memo is enough. You score right after the case, and your friend replays the recording later to compare your scores with what they said.
- **The score sheet** below, printed or in a second window.

Read the kit by yourself, five minutes before you start. Your friend shouldn't see it.

## What is in a kit

| Part | What it tells you |
|---|---|
| Prompt | The exact words to read out. If it's one line, don't add to it |
| What the interviewer is testing | The one or two things this case is really about |
| Fact sheet | Five or six facts, in round numbers, that you give only when asked |
| Red herring | One of those facts. It looks relevant, but nothing changed there |
| Twist | One planned change you bring in midway, such as a cut budget |
| What strong looks like | The decisions that win the case, so you can score them |

Don't read the "what strong looks like" part aloud, and try not to let it shape your questions during the case. Once you know the answer, it's easy to start steering them towards it.

## The 30 minutes

| Minute | Stage | What you do |
|---|---|---|
| 0 to 1 | Open | Read the prompt once, word for word. Repeat it if asked, and add nothing |
| 1 to 4 | Clarify and plan | Answer what they ask from the fact sheet. Let them say their whole plan, then ask one question or none |
| 4 to 10 | Goal and users | Let them pick a goal and a user. If a pick has no reason, push once |
| 10 to 17 | Problem and options | Bring in the twist here, while they're fluent. Interrupt once |
| 17 to 22 | Pick and metrics | Ask once: "What number tells you it worked, and what number makes you undo it?" |
| 22 to 25 | Close | "Your head of product just walked in. Thirty seconds." Then stop |
| 25 to 30 | Debrief | Use the script below |

This works for design and improvement cases. In a root cause case, use minutes 4 to 22 differently: agree what the metric measures, break it into its parts, then let them test causes one at a time, and give a fact only when they've said what they think is going on. In an estimation case, those minutes go to the equation first, then each input with a reason, then a sanity check.

Say the time out loud now and then ("about ten minutes left"). Real interviewers do, and it teaches your friend to manage the clock.

## What to release, and when

Imagine you're an interviewer with a prompt and a few facts in your head. Before you give a fact, ask yourself if someone could say it from memory without opening a laptop. If they couldn't, don't give it.

**Give a fact only when they ask for it.** The one exception is the twist, which you bring in at the planned moment.

**Ask for a reason before you answer a data request.** If your friend says "Can I see the split by city?", ask "What would that tell you?" If the reason makes sense, answer.

**Answer one request at a time.** If they list four cuts, say "Pick the one that matters most and tell me why."

**Answer a guess straight away.** If they ask "Is it mostly Android users?", say yes, no or "roughly". Don't give them a table.

**If they ask for data twice in a row with no guess about the cause**, say "Before I give you more, what do you think is going on?"

**When the kit doesn't have the answer**, use one of these, and don't use the same one every time:
- "I don't have that in front of me. What would you expect to see, and why?"
- "Assume it is flat. Nothing unusual there."
- "Assume it is similar across the board."
- A loose line with no number: "a bit lower", "mostly evenings", "nobody has flagged anything".

Never make up the fact that decides the case. If a number is essential and missing, give one round figure, write it down, and stick to it for the rest of the case.

**An example.** The case (invented): weekly active users on Asha's diabetes coaching app fell about 15 percent last month. Your fact sheet says:
- the drop is about 15 percent, and it started in the second week.
- it is mostly users who joined through one insurer.
- that insurer changed its sign-in to a new app.
- Android and iOS fell the same (this is the red herring).

If your friend asks "Is it one platform?", you say "No, both fell about the same." If they ask "Can I see every cohort?", you say "What would that tell you?" Keep the insurer to yourself until they ask about where users come from.

## How to push without helping

**Try twice, then move on.** If an answer misses the question, ask it once more in other words. After that, say "Let's come back to that" and move on. Don't ask a third time. Note it down for the debrief.

**Move on when the stage is done or the clock says so.** "Okay, let's assume that and move on" is a normal thing for an interviewer to say. Real interviewers don't stay on one point for five minutes, and your friend gets less practice if you do.

**Build each question from their last answer.** Use their own word or number: "You said evenings. Why evenings?" It's harder to bluff through than a generic question.

**Don't turn it into a maths test.** Accept round figures, and don't ask how they got a number they've already given. Say "Check that number" at most once in the case, and only if the slip would flip their conclusion.

**Put them under pressure twice at most**, and not back to back: one interruption while they're fluent, and the twist. Some twists that work well are "You now have half the engineers", "A competitor launched this yesterday" and "The CEO doesn't like your pick. Convince her."

**If they're stuck**, stay quiet for a few seconds, even though it feels awkward. Then ask the question once in other words, and after that move on.

## What you never do during the case

Think about your sentence before you say it. If it contains the user group they missed, the metric, the cause or the structure, you're about to give them the answer. Turn it into a neutral question ("How would that actually work?", "What would you measure?", "Who else is affected?") or let it go.

- Don't hint. If they ask "Am I on the right track?", say "You tell me."
- Don't praise or summarise. "Okay" and "Go on" are enough.
- Don't coach. Save it all for the debrief.
- Don't contradict a fact you already gave. If you slip, correct it at once and mention it in the debrief.

## How to score

Score right after the case, before the two of you talk. There are five dimensions, each from 1 to 5, on the same scale as the [rubric](#r8-interviewer-rubrics~how-to-score-yourself): 1 is Strong No Hire, 2 No Hire, 3 a solid Hire, 4 a strong Hire, 5 Strong Hire. Before each score, write down one thing they said that earned it.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Structure | Recites a framework in order, and gets lost after the interruption | Says the plan once, adapts it to the case, and is back on track within a sentence after the twist |
| User insight | "Young professionals", with a missing feature as the pain | One group in one moment, a pain they feel, and why this group over the others |
| Judgement | Lists three things with no pick, or picks with no reason | Picks without being asked, gives a criterion each time, and says what they would drop |
| Numbers | No baseline, no target, or a number with no unit | Today's number, a target and a stop number, all in round figures that make sense |
| Communication | Asks permission at every step, and rambles past the clock | Answers first, says when they're moving to the next stage, and closes cleanly in 30 seconds |

Add the five for a total out of 25. I'd pay more attention to the lowest dimension than to the total, because that's what they should practise next.

**Be fair.**
- Score only what the case reached. If you never asked about metrics, write "not reached" and don't give it a 1.
- They may take a different route from the kit. If it holds together, it's fine, so don't mark down a sound answer because the kit had another one.
- Ignore arithmetic slips that leave the conclusion standing.
- If you told them something during the case, don't score them on it.

## The 5-minute debrief

Five minutes goes quickly, so keep to this order and you won't leave anything out.

1. **Ask them first (30 seconds).** "How confident were you, from 1 to 5? What would you redo?"
2. **The score (30 seconds).** Tell them the total and the weakest dimension, and say it plainly.
3. **Two things to keep (1 minute).** Give the exact moment for each: "When I cut the budget, you dropped the second idea in one sentence and said why. Keep that."
4. **One thing to change (1 minute).** Make it something they can practise: "You never gave a stop number. Next time, say the target and the stop number before I ask."
5. **The [case spine](#case-spine) check (1 minute).** Did they say the goal (what we are trying to move), the leak (where users or money are lost, and how much), the user (one group in one moment), the pick (one option, with what they dropped) and the number (the metric and the stop number)? Tell them which ones were missing.
6. **What you got wrong as interviewer (30 seconds).** Own up to any hint you gave, any fact you made up, and any point you pushed three times.
7. **Book the next one (30 seconds).** Pick a different case of the same type, in two days.

Then hand over the kit's "what strong looks like" so they can read it on their own. I wouldn't walk them through it, because they learn more from comparing it with their recording.

## No kit? Build one in ten minutes

1. Write the prompt in one sentence.
2. Decide the answer in two lines: what a strong candidate would pick and why.
3. Write five facts in round numbers: the size of the problem, when it started or how often it happens, who it affects most, one thing that changed, and one red herring that looks relevant but didn't change.
4. Write one twist.
5. Compare the facts with each other. If a share and a total don't add up, fix them now, because facts that don't agree will ruin the case.

## Then swap

Run one case each way if you can. When you're the interviewer, you hear what interviewers hear. You notice how fast you lose interest in a list with no pick, and how much one number in the first minute helps.

::: sources
Built on: the guide's own case interviewer skill (pm-case-interviewer) and the [interviewer rubrics](#r8-interviewer-rubrics), which rest on Exponent's PM course (now Aced)
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
As of: 2026-12-17
:::
