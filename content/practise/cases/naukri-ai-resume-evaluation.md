---
id: naukri-ai-resume-evaluation
slug: naukri-ai-resume-evaluation
title: "Design an AI system that evaluates resumes for recruiters"
section: practise
group: cases
order: 18
minutes: 30
level: case
status: draft
as_of: 2026-12-17
summary: "An AI design case set at Naukri: decide what the AI should judge, show how one resume becomes a result a recruiter can trust, and protect the jobseekers it judges."
prereqs: [b2-product-design, b14-ai, i25-jobs-realestate-home-services]
related: [b2-product-design, b14-ai]
tags: [case, ai, hiring, marketplace, fairness, evals]
type: design
question_type: design
industry: i25-jobs-realestate-home-services
companies: [Naukri]
difficulty: 2
round_length: campus 30
source: original
answer_status: none
---

# Design an AI system that evaluates resumes for recruiters

In 30 minutes you practise designing an AI that judges people who never see it: what it checks, how a recruiter can trust its output, and what it must never do on its own. Read the prompt, close the page and answer out loud for 25 minutes before you read on. If a friend plays the interviewer, they open the kit and you do not.

## The prompt

> "You're a PM at Naukri. Design an AI system that evaluates resumes for recruiters."

**Setting.** An original case written for this guide, set at Naukri. A close cousin of it is on Aced.[^1] Give yourself 30 minutes, the length of a typical campus case. The [Jobs, real estate and home services brief](#i25-jobs-realestate-home-services) and the [AI module](#b14-ai) give you the background.

## Interviewer kit

::: kit
Release a fact only when the candidate asks for it, or for something close to it. Every number is invented for this case, and the numbers add up with each other. The news row is real and carries a footnote.

| If they ask about | Tell them |
|---|---|
| Who pays | Recruiters, through job posting and database access plans |
| The goal | Recruiter renewals. Recruiters say they drown in applications and the quality is poor |
| Volume | About 500 applications in the first week for a mid-level tech posting. Recruiters open about 1 in 5, so about 100 |
| What exists today | A resume parser and keyword filters |
| Market, team, time | India. About 6 months. About 8 engineers, 2 of them in machine learning (ML) |
| Data | Years of recruiter actions on applications: views, shortlists, rejects, and some hires reported back |
| Model cost | About ₹2 for a large model to read one full resume. Smaller models cost a fraction of that |
| Price of a posting | A few thousand rupees |
| Which recruiter, which roles | "Your call" |
| Accuracy, legal rules, anything else | "What would you expect, and why?" |
| Recent news (only if they ask about the market) | In April 2026 Naukri introduced AI REX, which it says learns from each recruiter's shortlist and reject decisions.[^2] If they raise it, ask: "What does that change for you?" Listen for the risk that learning from clicks copies recruiter bias. Never mark anyone down for not knowing the news |

**Follow-up questions, one at a time.**

1. In problems, while they are fluent: "Hold on. Which of those actually costs the recruiter a hire?"
2. After their pick: "Walk me through one resume, from arrival to the score the recruiter sees. How does it avoid crediting a skill the resume does not have?"
3. In metrics: "How does your number go up while recruiters end up hiring worse?"

**Change one constraint.**

- In solutions: "Sales says recruiters want it to auto-reject the bottom 60 percent. Do you do it?" A strong candidate holds a position with a reason: a wrongly rejected candidate is silent and cannot be recovered, and jobseekers are the other side of the marketplace. They offer a middle path that still saves the recruiter time, and say what evidence would change their mind.
:::

## Answer guide


::: guide
::: banner
Draft. Written with AI and not yet reviewed by a person. It shows the shape of a good answer, not an answer to recite.
:::

### 1. What this case is really testing

Whether you state the problem as what today's keyword filter gets wrong, so that the AI's job, its mechanism and its error bar follow from it. And whether you protect the jobseeker, who is judged by the system but never uses it.

### 2. The shape of a good answer

| Stage | The question to ask yourself | Share of time |
|---|---|---|
| Clarify | Who pays, what does Naukri want, and what do recruiters use today? | About a tenth |
| Goal | What one outcome for the payer, and what am I protecting on the other side? | About a twentieth |
| Users | Which recruiter, cut by how they hire, matters most to the goal? | About a seventh |
| Problems | What goes wrong between 500 applications and a shortlist, and which pain costs a hire? | About a seventh |
| Solution and the AI | Is AI needed here, what exactly does it do, and how does one resume become a score? | About a third |
| Metrics, evals and risks | How do I test it before launch, what moves after, and what makes me pause it? | About a sixth |
| Close | What do I tell Naukri's sales team they can promise recruiters, and what they cannot? | About a twentieth |

### 3. The forks that decide it

| Fork | What people choose | What makes a choice defensible |
|---|---|---|
| Which recruiter | In-house teams, staffing consultants, small business owners | A recruiter whose renewal moves most with a better shortlist, picked on that criterion |
| What the AI outputs | A score out of 100, a ranking, or a checklist with proof per requirement | An output the recruiter can check against the resume, honest about what it could not find |
| Who rejects | The AI, above a cut-off, or always the recruiter | A rule on who owns a reject, argued from what a wrong reject costs and who bears it |
| What the AI learns from | Past shortlists and rejects as truth, or a labelled set built for the job | A source of truth whose bias is named, with results checked by group |

### 4. Numbers worth reaching for

- Resumes never read: applications per posting x (1 minus the share recruiters open).
- Cost per posting: resumes x model cost per resume. If it is too high, a cheap model screens everyone and a costly one reads only the top of the pile. Compare the result with what a posting sells for.
- Eval set: postings x applications labelled per posting, with a pass bar on how many of the recruiter's real picks land near the top.
- A fairness gap: the difference in pass rates between groups, with a ceiling you set before launch.

### 5. Where strong answers tend to land

Strong answers tend to choose the recruiter by how much a better shortlist moves renewal, and they ask which failure costs a hire before designing anything. They give the AI one narrow job whose output a recruiter can check against the resume. They settle who owns a reject before sales asks, and they name the bias in whatever the model learns from. They stay away from a single score nobody can explain.

### 6. Traps

- A problem sentence that restates the prompt: "too many resumes" leads to a generic score. Say what the current filter gets wrong.
- A match score with no proof: recruiters will either ignore it or trust it blindly. Show the evidence behind each judgement.
- Treating past shortlists as ground truth: they carry old bias. Say how you label fairly and how you check by group.
- Caving on auto-reject: say what a wrong reject costs and who pays for it, then offer what sales actually needs.
- Time saved as the North Star (the one number the team steers by): it can rise while the wrong people are shortlisted faster. Tie the metric to shortlists that reach an interview or an offer.

### 7. Check yourself after you try it

- Did I ask who pays and what Naukri wants before picking a recruiter?
- Did I pick one recruiter type with a criterion tied to renewals?
- Did my problem sentence name what the keyword filter gets wrong?
- Could I walk one resume from arrival to the recruiter's screen, including how a made-up skill is caught?
- Did I name both errors and say which costs more?
- Did I give a pre-launch test with a pass bar and a fairness check?
- Could my metric rise while recruiters hire worse people, and did I say how I would catch it?
:::

## Score yourself

This is an AI product design case. Score each row from 1 to 5 using the [product sense rubric](#r8-interviewer-rubrics~product-sense-rubric), plus one row from the [technical and AI rubric](#r8-interviewer-rubrics~technical-and-ai-rubric) (1 is Strong No Hire, 5 is Strong Hire). Your case score out of 10 is your average row score times two. Your lowest row is the next thing to drill.

| Dimension | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Business acumen | Lists four metrics for Naukri and picks none | One goal tied to who pays, the jobseeker side named as something to protect, cost checked against the posting price |
| User-centricity | Picks the biggest recruiter group by headcount | A recruiter cut by how they hire, picked on renewal impact, with the runner-up rejected for a reason |
| Product taste | A match score out of 100 | An output a recruiter can check in seconds, a rule for weak matches that loses nobody silently, and a clear cut list |
| Failure mode awareness | "The model is accurate enough" | Raises silent wrong rejects, invented skills and inherited bias unprompted, each with a check |
| Communication | Agrees to auto-reject when pushed | Holds the position with two reasons, offers a middle path, says what would change it |

::: sources
Built on:
- An original prompt, close to Aced question 6592
Cited: 2 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 17 Dec 2026
:::

[^1]: Aced question 6592, [aced.io](https://www.aced.io/questions/6592/design-ai-evaluation-system-resumes)
[^2]: [Naukri blog, introducing AI REX](https://www.naukri.com/blog/introducing-ai-rex-naukris-agentic-ai-talent-sourcing-platform/)
