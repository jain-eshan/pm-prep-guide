---
id: how-it-was-built
title: How this guide was built
section: about
order: 2
minutes: 10
level: reference
status: researched-unchecked
as_of: 2026-12-17
summary: The system behind the guide (one module shape, sourced numbers, automatic checks, two Claude skills, spaced review), what worked, what did not, and four lessons.
prereqs: []
tags: [about, method, claude, research, sources]
group: about
question_type: []
industry: []
related: [credits, reading-the-labels, prep-loop, case-spine, mock-partner]
---

# How this guide was built

I built this guide for my own PM interview prep, with Claude doing most of the research, drafting and code. It grew to about 1.5 million words: 24 Learn modules and labs, 8 Look up shelves and 27 industry playbooks. This page explains the system that keeps that much text usable and honest, and what I would do differently.

## The system

### One shape for every module

Every Learn page follows the same order: a one-line promise, Test yourself first, What the interviewer is testing, The approach, Worked answer, Weak vs strong, Mistakes to avoid, When the question changes, Practise, Check yourself and Go deeper. The order is the [Prep Loop](#prep-loop), on one page. You try before you read, find the gap, learn that piece and test yourself on it. Because every module has the same shape, you always know where the score table or the practice prompts are.

### A shelf instead of repetition

Frameworks, formulas and terms live once, as cards in Look up, and modules link to them. RICE is explained on its [card](#r2-prioritisation-and-delivery-frameworks~rice), not in six modules with six slightly different versions. Each card has the same labels: what it is, when to use it, the steps, a mini example, what each source adds, where sources disagree, and how it shows up in an interview.

### A source on every claim

Every non-obvious claim carries a source. Web pages, podcast moments and articles become numbered footnotes with links. Casebook and handbook pages are cited as plain text with the page number. Anything the guide could not confirm gets an Unconfirmed badge ([how to read the labels](#reading-the-labels)), and anything that is the guide's own reasoning gets a Guide's synthesis badge. Each module also carries a status (researched and unchecked, spot-checked, or checked), and nothing is marked checked until a person has checked its numbers. The full list of sources is on [Credits](#credits).

### How the industry playbooks were researched

Each playbook followed the same protocol, in this order:
1. **What already exists.** The guide's own sector notes, course notes and the reported questions in the campus books.
2. **Primary sources for numbers.** Company filings, annual reports and prospectuses, investor letters, regulator releases (RBI, NPCI, SEBI, IRDAI, TRAI, MeitY) and engineering blogs. Latest first, with the date of each figure.
3. **The business press**, preferring the article that cites the primary document.
4. **Founder and operator voices** from podcasts and talks, with timestamps.
5. **A cross-check.** Any figure likely to be quoted in an interview needs a second source or a primary one. Where two sources disagree, the page shows both, with their dates.

Two rules sat on top. Only cite a page that was actually opened and read. And if something that matters could not be confirmed, say so plainly instead of guessing.

### Automatic checks

Scripts run before anything is committed. One checks the writing rules (no dashes, no emoji, no banned filler words), that every link points to a real module or card, and that every casebook page cited exists in that book. Another checks every podcast citation against a public transcript, guest name and timestamp. A third scans for private material that must never be published. A page does not ship until all three pass.

### Two Claude skills

The guide comes with two skills you can install in Claude. The **study buddy** runs the Prep Loop with you: it asks you to try cold, teaches the piece you missed, quizzes you and schedules your reviews. The **case interviewer** runs a mock like a real interviewer: it holds a few facts, gives them only when you ask with a reason, asks each point at most twice before moving on, gives no hints, and scores you after on five dimensions. The [mock partner guide](#mock-partner) teaches a friend to do the same.

### Spaced review

After each page, put reviews on day 2, day 7 and day 21 in your own calendar or tracker. The guide does not schedule them for you, so the plan bends to your week.

## What worked

- **Trying cold first.** Answering a question before reading the module was uncomfortable every time, and it was the single habit that made the reading stick.
- **Turning repeated mistakes into rules.** The [case spine](#case-spine), five moves for any product case (the goal, where users or money leak, one user, one pick, one number), came from my own list of repeated mistakes, and the habit of bringing a number came from my most repeated miss. A short rule I could say under pressure beat a long framework I had to remember, as long as I treated it as a default and not a law.
- **Sources and checks from day one.** Because every number had a source and a date, a wrong number could be traced and fixed in minutes. The checks caught broken links and impossible page numbers before anyone saw them.
- **An interviewer that behaves like a person.** The mock skill got much better once it was limited to a few facts held in its head, one push per point, and moving on when the clock said so.

## What did not

- **Confident answers that were wrong.** Claude is good at structure, breadth and first drafts. It is weaker at what wins interviews: judgment, how a business really works, and numbers that agree with each other. A worked answer can read well and still be wrong, which is worse than no answer for someone who cannot tell the difference. I ended up using its answers as a reference, never as the answer.
- **Numbers that did not tie.** Early playbooks compared figures on different bases as if they were one number, got some mechanics wrong (how a delivery rider is paid, for example), and carried facts that had since changed. The cross-check rule, a date on every figure and the status on every module came out of this.
- **Pages too long to finish.** The first industry primers were thorough and exhausting. The research stayed complete, but each page was split into a short core read of 25 to 35 minutes, with the rest folded away as a second pass or reference.
- **A mock interviewer that was too helpful.** Early AI mocks probed deeper than a real interviewer would, repeated the same question, and leaked hints. The realism rules in the interviewer skill, and in the mock partner guide, came from this.

## Four things I learned

**Practise with a friend.** It always worked better than practising alone, because a person across the table recreates the room: the pauses, the pushback, the nerves. Use the [mock partner guide](#mock-partner) so they know what to do.

**In a root cause question, start from the number.** What helped me most was finding the metric or number the problem moves, breaking it into its parts, and then going through the levers one by one to find where the issue sits.

**Go wide on industries.** The industry primers helped. So did solving questions from industries I was not interviewing for. Each one widened the patterns I could reach for.

**Read your interviewer.** I do not believe "no number, no answer" holds in every room. Some interviewers and cases are number-heavy, and some are not. Some want a framework and a clear structure. Others want no framework at all, only to see whether you find the real problem. Every interviewer brings a different quirk. Working out what this one wants, during the interview, matters as much as the answer.

::: sources
Built on: the checks in scripts/ and the guide's own writing rules
Cited: 0 web sources, 0 podcast moments, 0 subscriber articles
Unconfirmed: 0 items
As of: 2026-12-17
:::
