---
id: coach
title: Your AI coach
section: coach
order: 0
minutes: 15
level: reference
status: researched-unchecked
as_of: 2026-12-17
summary: Install the study buddy and the case interviewer in Claude, set up a Project or a folder with the core pack, and keep your progress in your own files.
prereqs: []
tags: [coach, claude, skills, project, templates, setup]
---

# Your AI coach

Two Claude skills turn the guide into a coach. The study buddy runs the Prep Loop with you and remembers where you are. The case interviewer runs mock interviews that push back and scores them honestly. Setup takes about 15 minutes, once.

## What you get

| Download | What it is | What you do with it |
|---|---|---|
| [pm-prep-buddy.zip](/pm-prep/downloads/skills/pm-prep-buddy.zip) | The study buddy skill, with the blank templates inside | Install it in Claude |
| [pm-case-interviewer.zip](/pm-prep/downloads/skills/pm-case-interviewer.zip) | The case interviewer skill, with its rubric, its pushes and candidate reports from Indian companies' PM interviews | Install it in Claude |
| [core-pack.zip](/pm-prep/downloads/core-pack.zip) | The Learn modules, the Look up shelf and the Project instructions | Add it to a Claude Project or a folder |

The skills are free to use for your own prep. The interviewer skill carries candidates' interview reports from the ISB Business Technology Club's 2026 handbook. Other casebooks and handbooks are cited by name and page, not included. To practise a casebook case, load your own copy into the chat. If you need a copy, ask through the [contact section](/#contact).

## Pick where you will work

| | Claude app (web or desktop) | Claude Code |
|---|---|---|
| Best for | Most people. Voice mocks on your phone | People who already use Claude Code |
| Your progress lives in | A Claude Project. You paste each session's updates into its files | A folder on your computer. Claude writes the files itself |
| Effort after setup | About a minute at the end of each session | None |

## Option A: the Claude app

### 1. Turn on code execution

Skills need it. In Claude, open Settings, then Capabilities, and switch on "Code execution and file creation". In the newer Settings layout it is called "Create and edit files". On a Team or Enterprise plan, an owner turns on code execution and skills for the organisation first.

### 2. Upload the two skills

Download both skill zips. Do not unzip them: Claude wants the zip, with the skill folder inside it.

- In the sidebar, click Plugins, then Add, then Upload plugin, and choose `pm-prep-buddy.zip`. It appears under Your plugins. Repeat for `pm-case-interviewer.zip`.
- If your sidebar shows Customize instead of Plugins: Customize, then Skills, then the plus button, then Create skill, then Upload a skill.
- Check that both are switched on in your skills list.

Skills you upload are private to you unless you share them. Anthropic's help pages list skills on the Free plan as well as paid plans, while its developer docs list custom skill uploads on paid plans only. If the upload option is missing on a Free account, that is why.

### 3. Create a Project

1. Create a new Project, for example "PM prep".
2. Unzip the core pack on your computer. In the Project, click "Set project instructions". Open `project-instructions.md` from the core pack, copy everything below its line, paste it in, and save.
3. Add the files from the core pack's `learn/` and `look-up/` folders to the Project's files. Claude's help page lists TXT among accepted file types and does not name Markdown. If a file is refused, change its ending from `.md` to `.txt` and upload it again. The content is the same.
4. On the Free plan, everything in a Project has to fit in what Claude can read at once, and the whole core pack is too big for that. Add only the modules for your current week and swap them as you go. Paid plans hold up to ten times more, which is enough for the whole pack.

### 4. Start

Open a chat inside the Project and type `start`. The buddy asks you a few questions once (background, dates, hours, target companies, strongest and weakest question types), helps you pick a path, and sets up your files.

### How your progress is saved

Claude cannot edit a Project's files from inside a chat. So at each checkpoint and at the end of each session the buddy prints a block headed `EXPORT` with each changed file in full and the line to add to your session log, and says which file is which. Replace those files in the Project. The first time, it prints your starting files: add them as new files. If a chat stops before the end, paste the last EXPORT block it printed at the start of your next chat. Projects also have their own memory, which helps, but your files are the record the coach trusts.

## Option B: Claude Code

1. Unzip both skills into your personal skills folder, `~/.claude/skills/`, so you get `~/.claude/skills/pm-prep-buddy/SKILL.md` and `~/.claude/skills/pm-case-interviewer/SKILL.md`. To keep them to one folder instead, put them in that folder's `.claude/skills/`.
2. Unzip the core pack. It makes a folder called `pm-prep-core-pack`: that is your prep folder. Inside it, rename `project-instructions.md` to `CLAUDE.md`.
3. Open Claude Code in `pm-prep-core-pack` and type `start`. Claude picks up new skills without a restart. If one does not show, run `/reload-skills`. You can also call a skill directly with `/pm-prep-buddy` or `/pm-case-interviewer`.

Claude writes your progress files straight into the folder, so there is nothing to paste.

## What to type

| Type this | What happens |
|---|---|
| `start` | Your next best step: reviews due, then this week's module |
| `start b2` | The Prep Loop on one module: cold attempt, gap, teach, recall |
| `drill me` | Mixed recall from everything you have studied |
| `review due` | Only what is due today |
| `card 1` | Practise story card 1 from your resume |
| `company sprint Razorpay` | The 48-hour routine before an interview |
| `case`, `quick rep metrics`, `mock like Uber` | A mock with the case interviewer |
| `where am I` | Your progress and what to do next |
| `shorter` | Shorter replies when you are short on time |
| `export progress` | Your whole record in one block, to move to another account |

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

- The coach is only as current as your files. Read its EXPORT block before you paste it.
- Mock scores are practice scores built from sourced principles. No company has confirmed them.
- Reported questions and interview loops come from candidates' own reports, one season each. Use them for the shape of an interview, not as a script.
- Found something wrong? Use the corrections link on the About page.

::: sources
Built on: Anthropic's help centre and documentation, read on 17 Dec 2026: Using skills in Claude (support.claude.com/en/articles/12512180), How to create custom skills (support.claude.com/en/articles/12512198), What are skills (support.claude.com/en/articles/12512176), Upload files to Claude (support.claude.com/en/articles/8241126), What are projects (support.claude.com/en/articles/9517075), How can I create and manage projects (support.claude.com/en/articles/9519177), Chat search and memory (support.claude.com/en/articles/11817273), Agent Skills overview and best practices (platform.claude.com/docs/en/agents-and-tools/agent-skills), Claude Code skills (code.claude.com/docs/en/skills)
Cited: 9 Anthropic pages, listed above
Unconfirmed: 1 item on this page. Whether the Free plan can upload custom skills: Anthropic's help centre and developer docs disagree
As of: 2026-12-17
:::
