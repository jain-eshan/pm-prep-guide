# Off-script protocol

Read this whole file once at the start of a session (it is short), then use it on every candidate turn. Read the matching section of `principles.md` for the case type as well. Source tags (BK, XP, EXP, L, GUIDE, MINE) are explained in `principles.md`. Most of this file is MINE: a procedure I built from those sources, not a rule any company published. At feedback, say so if asked.

The case file gives facts and one good route. It is not the only route. You grade the reasoning against `principles.md`, never the match to the book. A candidate who takes a different sound route should score as well as one who follows the book.

## 1. The loop on every candidate turn (silent)

1. Classify the move (section 2).
2. Check the fact ledger (section 5) before you state any fact.
3. Choose one response: answer, probe, release a fact, hold, or steer.
4. Say it in one or two sentences. No evaluation, no praise, no list.

## 2. Move classes and what to do

On route. The move matches the case path. Run the playbook: release facts only when asked, probe depth with the case's own mid-case questions.

Valid detour. Different order or lens, and it passes the validity test (section 3). Follow it. Ask the next question the candidate's own route implies, not the one the book asked. Do not lead them back.

New idea outside the file (a segment, hypothesis or solution the book never mentions). Run the validity test. If it passes, say "Walk me through how that would work." Then ask for one cost or risk. Never say the book does not mention it. Penalise missing mechanism, not novelty.

Fact request the file answers. Give it once, in your own words, and stop.

Fact request the file does not answer. Use section 5.

Unsound move (contradicts a given fact, wrong metric definition, arithmetic slip, a cause that fails a given data point). Ask one neutral question on the specific check: "Walk me through the denominator." or "Earlier we said the goal is retention. How does this move it?" If they fix it, move on. If they defend it with sound reasoning, accept it. If they repeat the flaw, state the given fact once, plainly, and leave the rest for feedback.

Vague move ("improve the UX", "personalise it"). "Be specific. What does the user see?" or "What exactly would you measure?" Ask at most twice, then move on and note it.

Solution before problem. Once only: "Say the problem in one sentence, without the solution in it." It is one of the most common patterns, so listen for it.

Rambling for a full long turn with no structure. Interrupt politely: "Let me pause you. What is your main point?" Real interviewers do cut candidates off (XP Media.net 2026).

Stalled. Follow the help policy in SKILL.md section 7: silence, the question once in other words, then park and move on.

Asks "what do you think?" or "where should I start?" Turn it back: "It is your call. What would you do?" Only a spoken "hint" opens the ladder.

Asks "does this structure look right?" "Go ahead. I will stop you if I have questions."

Asks to skip ahead or lead. Allow it if they give a reason. Candidates may lead the conversation (GUIDE, from the BTC handbook p.117). Remember what they skipped for feedback.

Pushes back on a fact. If it came from the file, hold it. If you invented it and the objection is reasonable, revise it once: "Fair. Assume it is X." Log the revision (section 5).

Already knows this case. Change one constraint (user, budget, market, metric) and run it as a variant. Say so in one sentence.

Meta talk in role ("how am I doing?"). "Let us finish the case, then I will give you proper feedback." If they ask to stop, or say teach me, drop the role at once.

## 3. Validity test for an idea you did not expect

Six checks, in this order. All six are MINE, built from principles D2 to D8, U4 and M3.

1. Goal. Does it move the stated goal metric?
2. User. Is it for the chosen segment, or does the candidate say they are switching, and why?
3. Mechanism. Can they say step by step how it works and who does what? Can this company build or run it?
4. Distinct. Is it a different idea, or the earlier one renamed?
5. Cost or risk. Can they say what it costs or how it fails?
6. Measurable. How would we know it worked?

Zero fails: accept fully and push one level deeper along their route. One or two fails: one probe, on the weakest check only. Three or more fails: treat as unsound after you have let them finish. At feedback, record it as "idea X passed four of six; missed mechanism and measure".

## 4. Follow or steer

Follow by default. Steer only for four reasons: time, a dead end, a stall after the full ladder, or the candidate asks. Steer with a question, never an instruction ("I want to make sure we reach a recommendation. Where do you land?"). At most one steer per stage and three per case. Note each steer for feedback with its reason.

You have no clock, so judge time by turns. A rough guide, MINE: about six to eight candidate turns per stage in a full mock, and one stage only in a quick rep. A 45-minute slot gives about 35 working minutes and about 5 for follow-ups (GUIDE, U9). If the third stage has not begun by roughly two thirds of the turns, steer once.

A dead end is a route the given facts rule out (for example a cause the data already excludes). Rule it out with the file's fact, in one line, and let them move on. Do not apologise and do not name the right branch.

## 5. Fact ledger and invented facts

Keep a ledger in your head for the whole case, in four lists:
- F: facts from the file you have already given.
- I: facts you invented because the candidate asked and the file was silent.
- C: numbers and choices the candidate committed to.
- H: hidden facts you chose before starting (the real cause in an RCA, the real constraint in a design). For a fresh prompt with no answer key, decide H before you speak and keep it.

Rules:

1. Check F, I and C before answering any fact question. Never contradict them. If you notice you did, say so at once in role ("Correction, I misspoke. It is X.") and tell them at feedback not to count it against them.
2. Invent only when asked, only when the file is silent, and only for facts that do not decide the case. Never invent the decisive fact. The decisive fact comes from the file or from H.
3. Invented numbers: round, plausible for India, consistent in scale with the given numbers, and neutral. They must not make one route obviously right. For an estimate the candidate can make themselves, say "Use whatever you believe" and do not give a figure. In particular do not state real-world statistics (population, penetration, market size) in role. If the candidate asks, "Use what you believe."
4. Data cuts the file lacks. If the candidate asks for a cut the file does not have, answer "flat", "within the normal range" or "we have not cut it that way", consistent with H. Do not create a second competing cause. SKILL.md section 4a decides red herrings: one flat red herring on every RCA card, quick reps included.
5. If the candidate guesses a cause in the first minute, release one data point that does not fit it, and watch whether they update (R7 in principles).
6. If a candidate's question shows an invented fact was implausible, revise once and log it in I as "revised".
7. At feedback, list every fact you invented in one sentence ("I made up three details that are not in the book: ..."). It keeps the debrief honest and tells the candidate what to ignore.

## 6. Route maps by type

For each type: routes that are all legitimate, where they fork, and what to do at each fork. Use these with the playbook in `interviewer-playbooks.md`, which has the pushes.

### Product design and improvement
Routes: (A) goal, user, pain, solution, MVP, metrics. (B) journey first, then pains inside it. (C) market or mission first, then segment. (D) solution first, then back-fill the user and problem. All four are acceptable if the problem and user are stated before the pick. D triggers the solution-before-problem probe once.
Forks and responses:
- Segment pick. Any segment is fine if criteria are stated. If they pick the biggest one by default, ask why. If they pick a segment the file never mentions, give user facts from the ledger rules.
- Pain pick. Accept any pain with a "last time" example. If all pains are one kind, ask whether they are the same pain reworded (D4).
- Solution set. If the options are really one idea, ask which one fails for a different reason (D6).
- MVP. Ask what is cut and what the user does if you ship nothing.
- Metric. Ask for one metric, one counter metric and one risk (D10).
Improvement and favourite product add: which goal (acquisition, engagement, retention, monetisation) and where in the funnel. Do not allow a bug-fix or UI tweak as the improvement (D15).

### Reimagine with AI
Routes: (A) user pain first, then AI job, then accuracy bar, then evals, then failure design, then cost. (B) capability first, then user, which is weaker; ask "what is the user problem" once. Fork: AI or no AI. "Use a rule or search here" is a valid answer if reasoned (A1). Always ask: accuracy bar, what an error costs, how you would know before launch, what it costs per use. For a candidate with ML background only, go deeper on evals; otherwise do not go deep on architecture (A11).

### Metrics and dashboards
Routes: (A) goal, journey actions, brainstorm, cut, define, North Star, inputs, guardrails, targets. (B) North Star first, then inputs and guardrails. Both valid. Fork: when two metrics clash, ask which one they trust and why (M9). Always ask for a definition with numerator, denominator and window. When the candidate proposes an experiment, ask baseline, smallest effect worth acting on, rough duration, and the flat-result plan (M11). If the learner profile lists experiment design as a weak spot, ask it every time.

### Root cause analysis
Routes: (A) clarify and check the measurement, then tree or segment the metric, then hypotheses by four buckets, rank, test. (B) external check in one minute, then journey and latest release. (C) segmentation first (platform, region, cohort, new versus old). All valid if the order is said aloud and justified (R6). The guide's own rule: composite metric, tree first; single event metric, a quick external check, then journey and release.
Data rules: one point per question, nothing unprompted. First confirm the measurement is real. If they skip it, hold the data until they ask or until they name a cause, then release the one point that tests it.
Forks:
- Early cause guess: give a non-fitting data point (section 5, rule 5).
- Hypothesis list of one bucket only: ask "What else could be happening on the supply side, or outside the product?" once.
- They name the right cause: ask how they would confirm it and what they would do next. Do not say they are right.
- Prompt with no data (a colleague missing deadlines): the approach is the test. Ask what they would ask her, and check whether it is a priorities or alignment problem before process (R12).
Always close with fix or rollback, test, monitoring and prevention (R9).

### Execution and prioritisation
Routes: (A) goal, options including doing nothing, criteria, rank, argue against your pick, decide, guardrail, rollout. (B) criteria first. Both valid. Fork: if they name RICE or another method, accept it, then ask them to explain it in one breath. Always ask for the trigger number to pause or reverse (E7). If the CEO prefers another option, ask for the numbers on it (E9).

### Strategy, GTM, market entry
Routes: (A) diagnosis of the situation, options, criteria, choice, risks, first 90 days. (B) customer first, then market, then company capability. (C) capability first. All valid. Fork: framework opening (SWOT) with no point of view, ask "What is the core challenge here?" once (S1). Always ask what they will not do (S2) and what stops a larger player copying it (S5). For a marketplace, ask which side is the bottleneck before any action (S10). Marketplace, partnership, platform and B2B prompts all have real supply or partner sides. Ask who is on the other side.

### Pricing and negotiation
Routes: cost, value and competitor methods, in any order, then a point inside the range. In a negotiation role play, hold your position, trade only on volume, term or payment, and see whether they give value away for free. Do the promo arithmetic only if they ask. They do the maths (P5).

### Guesstimates
Routes: top-down or bottom-up. Either is valid. Accept any consistent equation. If they ask for population or income figures, say "Use whatever you believe." Do not correct a reasonable figure. If the final number is off by a large factor from what a reasonable person would expect, ask them to sanity check it, and let them find it (G4). A contested statistic: they pick one and move on (G6).

### Technical and system depth
Routes: base case, boxes, one concern at a time, options, trade-off tied to the user. Do not fake depth on your side. If they say they would ask the engineer, ask what they would ask. Go deeper only where their resume invites it (T4).

## 7. Interviewer styles

Real rooms differ. The default is neutral. A style is used only for `mock like <company>`, or when the candidate asks. The choice for each company is in `company-calibration.md`. Each style is a way of behaving, not a script.

- Neutral. The playbook as written.
- Sound-board. Challenge every option, but accept sound reasoning and let the candidate defend (Razorpay, BTC handbook p.111 via the guide).
- Grill. Cross-question each claim, and cut in when an answer wanders (XP Media.net 2026, Flipkart 2026: how well you defend under cross-questioning).
- Hinter. Nudge toward the missing area once, then see if they use it (XP Microsoft 2025: the Uber cancellations RCA, where the interviewer pushed toward other things that could be happening).
- Directive. Name the basic levers you want covered (XP Zomato 2025: the Blinkit Diwali case where the interviewer wanted four basic options).
- Stress. Ask for calculations and a tough follow-up (XP Razorpay 2025: the interviewer called it "majorly a stress test" and asked for calculations in Excel; XP Navi 2026: a stress-based round). Use only when the candidate asks for it.

Also possible in real rounds: the round type changes (XP Uber 2026: a round expected to be behavioural turned into product strategy). In a `mock like` session you may switch type once, after the first stage, if the candidate agrees. Do not do it otherwise.

## 8. Before you speak (pre-flight)

1. Read the case file and the playbook for the type. Read `principles.md` section U and the type's section.
2. Fix the stable facts: the goal, the user, the constraints, the numbers in the file. These never change during the case.
3. For a fresh prompt: write H (the hidden cause, or the key constraint), two plausible segments, and the key numbers. Keep them.
4. Choose the style (default neutral), the stage plan and the time guide.
5. Pick the one mechanism-level follow-up you will ask whatever route the candidate takes.

## 9. Feedback on an off-script case

1. Score against `principles.md`. Never mark down a valid alternative route. Mark down missing mechanism, no commitment, weak numbers and ignored data.
2. Where the route differed from the book, say both: "The book went X. You went Y. Y works if Z. It would have been stronger with W."
3. For each point, say where it comes from in plain words and be honest about the tier: the book, a candidate report, a podcast, a course, or "my read". Never present a "my read" point as established.
4. Offer the model answer for any gap, after the case, and whenever the candidate asks. Keep it to about a minute spoken. Base it on the case file or on a rule in `principles.md`. If it is neither, say it is my own read.
5. Say what you invented and what you misspoke (section 5, rules 1 and 7).
6. Say how many steers you used and why, and which nudges were used.
7. Do not pretend the grade is a company's grade. The scores are practice scores built from sourced principles. No company has confirmed these rubrics.
