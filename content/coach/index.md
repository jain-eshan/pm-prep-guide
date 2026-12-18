---
id: coach
title: Your AI coach
section: coach
order: 0
minutes: 10
level: reference
status: researched-unchecked
as_of: 2026-12-18
summary: Practise PM interviews out loud with Claude. See what a session looks like, what to type first, and how to set it up in a few minutes.
prereqs: []
tags: [coach, claude, skills, project, templates, setup]
---

# Your AI coach

You can read about PM interviews for weeks and still freeze in the first one. What helped me was answering out loud with someone pushing back, and most days that someone was Claude. So I've put my setup here for you to use. You answer a case aloud, Claude plays the interviewer, and at the end it scores you and tells you what to work on next. It's free, and it runs in your own Claude account.

## What a session looks like

A mock has four parts: you pick a case, Claude gets it ready, you talk it through in voice mode, and then you get your score. Here's a shortened example, using the [Cars24 case](#cars24-phone-scan-inspection) from this guide.

### 1. Pick the case, by typing

Claude asks two things before it starts: where the question should come from, and what type and length you want.

> **You:** case
>
> **Claude:** Two quick things. Source: the question bank, a question reported at a company, a casebook you have, or your own? Type and length: design, metrics, strategy or estimation, as a 10-minute quick rep, a 25 to 30 minute case or a 45-minute one?
>
> **You:** Question bank. Strategy, 30 minutes. Pick one for me.

If you already know what you want, say it all at once, like `quick rep metrics from the question bank`, and it skips the questions.

### 2. Claude gets it ready

It reads your past mocks, picks a case and sets up the facts it will hold back. Then it tells you where you stand.

> **Claude:** You've done six mocks so far, averaging 6 out of 10. This one is a strategy case, about 30 minutes. You can switch to voice mode in the Claude app if you want to practise speaking. Say "ready" when you are.

### 3. Switch to voice and do the case

Most of my mocks were in voice mode, because that's the closest it gets to a real interview. You can't edit an answer once you've said it. Open the same chat in the Claude app, turn on voice and say you're ready.

> **You:** I'm ready, let's start.
>
> **Claude:** Cars24 can now run its inspection from a phone scan plus AI, instead of an inspector on site. Should it?
>
> **You:** Give me a minute to think. Okay. What are we trying to do here: cut the cost of inspections, or buy more cars?
>
> **Claude:** Buy more cars a month, at a better margin.
>
> **You:** How many inspections do we do, and what does one cost?
>
> **Claude:** About one lakh a month, around ₹800 each.
>
> **You:** So that's ₹8 crore a month. If the scan replaces half the visits, we save about ₹4 crore. How accurate is it?
>
> **Claude:** We have no data on that yet. How would you find out?
>
> **You:** I'd run the scan on cars an inspector is also checking, and compare the two.
>
> **Claude:** Okay. Take a seller hiding a flood-damaged car. What does the scan miss?

It goes on like this until time is up. Claude answers only what you ask, pushes once on a point and moves on, and gives no hints. At the end it asks you to sum up in 30 seconds.

### 4. Get your score, then save it

> **Claude:** 6.5 out of 10. You asked for the goal before anything else, and you did the sums out loud. Keep both. Your weakest part was the decision: you went for the scan without naming any other option. Next time, say three options before you pick one.

The written version in the chat has more: a score for each of five skills, what you missed, and how a strong candidate would have answered the same case from start to finish. Read that last part properly. It also tells you when to try this type of case again.

Voice mode can't save files. So when you're done, go back to typing in the same chat and say `save this mock`. Your score and mistakes then go into your progress, and the next case is picked around them.

### A few things that help in voice

- Ask for a minute when you need one. Claude waits, like an interviewer would.
- It sometimes hears a word wrong. If its question sounds odd, repeat what you said.
- If it starts helping you too much, tell it to stay in the interview and save the feedback for the end.
- Say `move on` if it stays on one point too long, and `feedback` if you want to stop early.

## What to type first

| Where you are | Type this | What happens |
|---|---|---|
| You don't know where to begin | `start` | It asks about your dates and weak spots, runs a short self-test and plans your weeks |
| You have ten minutes | `quick rep metrics` | One short case, after a quick question or two. Swap in `design`, `rca` or `strategy` |
| You want the real thing | `case` | A 25 to 30 minute mock, scored at the end |
| Your interview is in two days | `company sprint Razorpay` | A 48-hour plan for that company |
| You're worried about your resume | `mock resume` | 25 minutes of questions on your own resume |
| You studied something last week | `review due` | Only the questions you're due to answer again |

## Try it in a few minutes

You don't need the full setup to see if you like it. Start with only the interviewer:

1. Download [pm-case-interviewer.zip](/pm-prep/downloads/skills/pm-case-interviewer.zip). Don't unzip it.
2. Add it to Claude. The clicks are in [step 2 below](#coach~2-add-the-two-skills).
3. Open a new chat and type `quick rep design`. When it asks where the question should come from, say "question bank".
4. When it says the case is ready, switch to voice mode and say "ready".

If it helps, come back and set up the study buddy too. That's the one that remembers where you left off.

## The full setup

This takes about 15 minutes, and you only do it once. After that Claude keeps track of everything for you. There are two skills (small packs of instructions you add to Claude) and a pack with the guide itself.

| Download | What it does for you |
|---|---|
| [pm-prep-buddy.zip](/pm-prep/downloads/skills/pm-prep-buddy.zip) | The study buddy. It takes you through each page, plans your weeks and brings back what you're forgetting |
| [pm-case-interviewer.zip](/pm-prep/downloads/skills/pm-case-interviewer.zip) | The interviewer. It runs the mocks, using what candidates reported from PM interviews at Indian companies |
| [core-pack.zip](/pm-prep/downloads/core-pack.zip) | The Learn and Look up pages, so Claude teaches from this guide |

The skills are free to use for your own prep. The interviewer skill carries candidates' interview reports from the ISB Business Technology Club's 2026 handbook. Other casebooks and handbooks are cited by name and page, and aren't included. To practise a casebook case, load your own copy into the chat. If you need a copy, ask through the [contact section](/#contact).

### 1. Put the guide in a folder

Download the core pack and unzip it. You get a folder called `pm-prep-core-pack`. Move it somewhere you'll keep it, like Documents. Claude reads the guide from here, and it saves your progress here too.

### 2. Add the two skills

1. In Claude, open Settings, then Capabilities, and turn on "Code execution and file creation". In the newer layout it's called "Create and edit files".
2. In the sidebar, click Plugins, then Add, then Upload plugin, and choose `pm-prep-buddy.zip`. Don't unzip it first. Do the same with `pm-case-interviewer.zip`.
3. If your sidebar says Customize instead, go to Customize, then Skills, click the plus button, then Create skill, then Upload a skill.

### 3. Make a Project from the folder

You need the [Claude desktop app](https://claude.com/download) for this, on a paid plan.

1. Open Projects, click the plus button, choose "Use an existing folder" and pick `pm-prep-core-pack`.
2. Give it a name. I'd keep it simple, like "PM prep".
3. Open `project-instructions.md` from the folder, copy everything below the line, and paste it into the Project's instructions.
4. Click Create.

If you already have a Project for this, open it and add the folder under Context.

### 4. Type `start`

Open a chat in the Project and type `start`. If Claude asks to make changes in the folder, allow it. It asks you a few questions once: your background, your interview dates, how many hours you have, the companies you want, and which question types worry you. Then it helps you pick a path and plans your weeks. Be honest about the weak types, since it plans around them.

### Your progress saves itself

You don't have to copy or save anything. After each stage of a session, Claude updates its own files in the folder: your plan, what you've covered, the mistakes that keep coming up and a short log. The next chat reads those files first, so it picks up where you stopped, even weeks later.

Claude can only reach the folder while the desktop app is open on your computer. You can still do a mock on your phone, or in voice mode. Next time you're at your laptop, open that chat and type `save this mock`.

## If you don't have the desktop app or a paid plan

The skills also work on the Free plan and in the browser. Make a normal Project, paste in the same instructions, and upload the pages you need this week from the `learn/` and `look-up/` folders. On the Free plan the whole pack is too big, so swap pages as you go. If a file is refused, change its ending from `.md` to `.txt`.

The Project's memory carries some of your progress from one chat to the next. Without a folder, Claude can't keep the full record for you. So at the end of a session, type `export progress` and add what it prints to the Project's files.

## If you use Claude Code

1. Unzip both skills into `~/.claude/skills/`.
2. In `pm-prep-core-pack`, rename `project-instructions.md` to `CLAUDE.md`.
3. Open Claude Code in that folder and type `start`. Your progress saves there by itself too. If a skill doesn't show up, run `/reload-skills`.

## Everything you can type

If you only remember one of these, remember `start`.

| Type this | What happens |
|---|---|
| `start` | Your next best step: reviews due, then this week's module |
| `start b2` | The Prep Loop on one module: cold attempt, gap, teach, recall |
| `drill me` | Mixed recall from everything you have studied |
| `review due` | Only what is due today |
| `card 1` | Practise story card 1 from your resume |
| `company sprint Razorpay` | The 48-hour routine before an interview |
| `case`, `quick rep metrics`, `mock like Uber` | A mock with the case interviewer |
| `save this mock` | Saves the score and mistakes, after a voice mock |
| `mock resume` | A 25-minute interview on your own resume |
| `where am I` | Your progress and what to do next |
| `shorter` | Shorter replies when you are short on time |
| `export progress` | Your whole record in one block, if you want to move it somewhere else |

## The templates

The buddy zip carries the blank templates in its `templates/` folder. It sets them up for you in the first session.

| Template | What it holds |
|---|---|
| `learner-profile.md` | Your background, goals, time, how you learn best |
| `plan.md` | Your path with dates, this week, tasks, target companies |
| `progress.md` | Your path, pages done, recall cards due, practice reps, error log, mock log, story cards |
| `session-log.md` | One short entry per session |
| `resume-to-questions.md` | Story cards: each resume line turned into the questions it invites, with one filled example |
| `story-bank.md` | Your best spoken version of each story, in your words |
| `company-sprint.md` | The 48 hours before an interview: company map, money model, the interview loop as reported, case shapes, numbers, resume grill, a final-two-hours sheet |
| `gd-round.md` | A one-topic prep sheet for a group discussion |

## Good to know

- The coach goes by what's in its files. If something there is wrong or out of date, tell it and it'll fix it.
- Mock scores are for practice. They're built from published interview advice, and no company has confirmed them. I'd watch whether the same weakness keeps coming up and worry less about the number.
- Reported questions and interview loops come from candidates' own reports, one season each. They'll give you the shape of an interview, but yours may go differently.
- Claude will sometimes be wrong. If an answer doesn't sound right to you, argue with it.
- Found something wrong in the guide? [Tell me](/#contact).

::: sources
Built on: Anthropic's help centre and documentation: Using skills in Claude (support.claude.com/en/articles/12512180), How to create custom skills (support.claude.com/en/articles/12512198), What are skills (support.claude.com/en/articles/12512176), Upload files to Claude (support.claude.com/en/articles/8241126), What are projects (support.claude.com/en/articles/9517075), Organize your tasks with projects in Claude Cowork (support.claude.com/en/articles/14116274), Claude Cowork and chat are one Claude (support.claude.com/en/articles/16761823), How can I create and manage projects (support.claude.com/en/articles/9519177), Chat search and memory (support.claude.com/en/articles/11817273), Agent Skills overview and best practices (platform.claude.com/docs/en/agents-and-tools/agent-skills), Claude Code skills (code.claude.com/docs/en/skills)
Cited: 11 Anthropic pages, listed above
As of: 2026-12-18
:::
