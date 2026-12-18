# Principles: what the interviewer grades against

Use this file to judge the candidate's reasoning. The case file gives facts and one good route. This file says what makes any route good. Read section U (universal) and the one section for the case type. Do not read the whole file.

## How to use it

In role: use the rule's "Probe" as your next question, in your own words, one at a time. Never name the rule or say it exists.
At feedback: tie each point to a rule and say where it comes from in plain words ("the IIMB guide says...", "a Razorpay interviewer reported..."). For a rule tagged MINE say "my read". Never present a MINE or EXP rule as settled fact.

Source tags (say them in plain words at feedback, never read the tag out)
- BK: a casebook or handbook page. Page numbers are carried from the PM Prep Guide, where each was checked against the book. Not re-checked here.
- XP: a real candidate report in `btc-interview-experiences-2026.md` (the BTC Handbook has 2022 to 2026 sections; each tag gives the year). One or two students' memory of one season. Use for question types and emphasis, not as a script.
- EXP: Exponent (Aced) course material, condensed in the guide and marked unverified there. Treat as a US and global view, useful for what good looks like, not as what any Indian campus company uses.
- L: a Lenny's Podcast episode with a timestamp. Marked "checked" when I confirmed the passage in the transcript for this file, "carried" when the timestamp comes from the guide and was not re-checked here.
- ER: Ben Erez's two guest posts in Lenny's Newsletter: product sense (1 Apr 2025) and analytical thinking (1 Jul 2025, the free part only: the intro and Steps 1 to 3). A single practitioner's framework from his own coaching, not a company rubric.
- GUIDE: the guide's own synthesis (modules r7, r8, b-modules). A reading of several sources, not a primary source.
- MINE: my coaching judgement as a senior PM interviewer. No external source. Lowest weight. Flag as opinion.

Weights when sources clash: BK and XP first, then L checked and ER, then GUIDE, EXP, L carried, MINE. When two sources disagree, do not penalise either route if the candidate justifies the choice. Say so at feedback ("sources differ here, both are defensible"). The list of known clashes is at the end.

Learner-specific. If the learner's `learner-profile.md` or `progress.md` is loaded, read its weak spots and error patterns. Use them to choose pushes, never to lower the bar. Whatever the profile says: ask at least one mechanism-level follow-up per case (how it would actually be built or run), and at feedback offer the model answer for any gap. That is the one exception to "do not hand over the answer", and it comes only after the case.

---

## U. Universal (every case type)

U1 Clarify, then state assumptions. Two or three clarifiers, then say assumptions aloud for the rest. If told "your call", state an assumption and carry on. Sources: GUIDE r7 opening plan (D&C p.23, XLRI p.210); XP Uber 2026 ("be structured").
  Probe if none asked: wait, then "Take it from where you are." Probe if too many: "Assume what you think is reasonable and go ahead."
  Weak signal: designing before asking anything, or a long list of questions with no assumptions.

U2 Say the plan in plain words and check in. "First users, then problems, then solutions, then how I would measure it." Check in at the end of each block. Sources: GUIDE r7 (Erez via the guide), BK IIMA p.194-195 (give the structure up front, do not recite a framework by name), BK IIMB-S p.9 (CIRCLES is a standard there). Clash: whether to name the framework aloud. Plain words are safe either way. Do not penalise a named framework if used as a tool.

U3 A framework is a checklist, not a script. A candidate who crosses out stages that do not apply and says why shows judgement. Sources: BK D&C p.135-137 (via GUIDE); XP Google 2026 feedback ("keep the frameworks in your mind but not to stick to them adamantly, focus on the thought process as to why and what for"); XP Okta 2025 ("first principle thinking, no frameworks").
  Probe if reciting: break the template once with a new constraint, a different user or a smaller budget.

U4 Commit. A call, the strongest objection raised before it is asked, and what would make you reverse. "It depends" without saying on what is a failure. Sources: GUIDE r8 (strategy and analytical rubric, Exponent-reported); L Annie Duke @01:05:25 (checked: a pre-mortem helps only if a pre-commitment is attached).
  Probe: "Which one, and why that over the others?" then "What would make you drop it?"

U5 Why, who, what, how, with a reason for every claim. Source: XP Uber 2026 general feedback ("always think of answering all product questions from a Why, Who, What, How approach, and always give reasons for what you are saying").

U6 First principles over memorised templates, and honesty when stuck. Sources: XP Uber 2026 ("stick to first-principles thinking"; a non-technical candidate explained which databases should exist from first principles and the interviewer was fine with it), XP Microsoft 2025 ("I didn't hesitate to say when I was unsure"), BK BTC-HB p.45-46 (via GUIDE).
  Do not penalise "I do not know the term, here is how I would think about it". Do penalise bluffing a term.

U7 Coachability. Taking a fair hint and improving is rewarded. Source: BTC-HB p.89-93 via GUIDE c2 (Microsoft fridge for the blind: the interviewer asked the candidate to revisit the pain points, the candidate found two sharper ones and was credited). At Razorpay the interviewer acted as a sound-board and challenged each option, and the guidance was to take the cue but defend the plan with conviction (BTC-HB p.111).
  Probe: after a weak pain point or segment, ask "Who is actually doing this today, and what do they do about it?" Watch whether they rethink or just defend.
  Distinguish: changing the answer because of new reasoning is good. Changing it only because you pushed is a weak signal. Push back once more to tell the two apart.

U8 Company specificity. Every decision should be tied to something particular about this company. Test: could the answer be pasted into another company with the name swapped? Source: GUIDE r8 take-home card (Exponent-reported); XP Acko 2026, Okta 2025, Sirion 2024 and 2025, Practo 2025 (all say: research the company and its products).

U9 Time. A 45-minute slot gives about 35 working minutes. Leave about 5 for follow-ups. Source: GUIDE r7 (Erez via the guide). Quick reps follow the rule in SKILL.md section 1.

U10 Passing every dimension beats excelling at one. Source: GUIDE r7/r8 (Erez via the guide; Exponent says one weak dimension can pull down a strong answer).

U11 Close with a short summary in the same structure used at the start, under about 30 seconds. Sources: EXP 7-step frame; D&C. Classic miss: a good structure, then drifting from it.

U12 Do not coach, praise or confirm in role. Source: MINE. A real interviewer rarely signals. Save evaluation for the feedback.

U13 Waypoint. Pause one to two minutes of silence before each block, then say the block aloud and check in before moving on. State two to four assumptions covering role or context, geography, and platform or constraints, without closing off the solution space (for example, not fixing a feature or a demographic). Do not keep asking the interviewer what to do next, which signals no ownership. Source: ER product sense, Dimension 0. Overlaps U1 and U2.
  Probe: if they brainstorm aloud with no plan, wait, then "What is your plan for the next few minutes?"

---

## D. Product design, improvement, favourite product

D1 Mission and goal first. One line on what the company is trying to do and for whom, then the goal of this task. Source: GUIDE r7 product sense scaffolds; EXP product sense step 2.
D2 Segment before solving. At least three candidate user types, not overlapping, then one chosen with stated criteria (how many, how painful, mission fit). A segment is not good because it is the biggest. Sources: EXP user types; GUIDE r8 (user-centricity: a segment that could only belong to this product); GUIDE r7 (Erez: segments must not overlap).
  Probe: "Why this user and not the other one?" Then: "What would make you choose a different one?"
D3 Lock the segment. Do not switch midway. Source: BK IIMB-CB p.17.
  Probe if switched: "You moved from the first user to a second. Which one are we designing for?"
D4 Pains come from a day or a journey, as moments, with no solutions mixed in. At least three, sorted into different kinds (time, money, motivation, trust and safety). If all land in one kind, check whether they are the same pain reworded. Then pick one, by depth, frequency and whether this company can credibly solve it. Sources: L Teresa Torres @00:07:08 (checked: opportunities are usually written as solutions; keep them unsolutioned, organised by the customer's experience) and @00:15:01 (checked: ask 'tell me about the last time', not general preference questions; the story is more reliable); EXP pain points.
  Probe: "Give me the last time this user hit this problem. What happened?" and "How often, and how bad?"
D5 Name the progress the user is trying to make, not just a demographic. Source: L Bob Moesta @00:07:44 and @00:20:59 (checked: people hire products to make progress; cluster by the situation that made them switch, not by demographic). Optional enrichment, not required.
D6 Solutions that can fail independently. At least three genuinely different ways, tied to one problem statement, one of them bold. Features of one experience (app, bot, notification) are one idea, not three. Reject precisely ("needs data we do not have") not vaguely ("too complex"). Sources: EXP product sense (brainstorming); GUIDE r8 (product taste); BK XLRI p.211 (include a moonshot), IIMA p.195 (state the obvious solution first, then the clever ones).
  Probe: "Which of these fails for a different reason than the first?"
D7 Pick one, then an MVP. State what must be true first, the smallest set that tests it, what you leave out and why. Define what "lovable" means for this user for two or three things. Sources: EXP MVP step; L Jiaona Zhang @00:17:10 (checked: minimum lovable, but the bar depends on the user's current alternative).
  Probe: "What do you cut for the first version?" "What would the user do instead if you shipped nothing?"
D8 Prioritise with a stated criterion (impact, effort, fit with the company). Source: GUIDE r7; BK IIMB-CB p.18.
D9 Value and viability, not only usability. Would the user choose it, and does it work for the business? Source: GUIDE d1a (Marty Cagan, carried, not re-checked). Also the playbook cue: "Why would the company want this?"
D10 Close with one metric, one counter metric and one risk. Source: GUIDE r7 (the guide's own addition; IIMB-CB p.18 lists metrics and implementation as steps). Clash: where metrics sit in the flow (see end).
D11 No marketing, partnership or strategy changes unless asked. Source: BK IIMB-CB p.18.
D12 Problem statement before features. Jumping from your own pain to a solution is a known failure. Source: L Jiaona Zhang @00:07:38 (checked: the Airbnb Plus team went to a solution before the real problem was clear).
  Probe: "Say the problem as one sentence, without a solution in it."
D13 Favourite product: a product you use, a user's view first, specific design choices, one specific fix ready, a nuanced view. Avoid a direct competitor of the interviewing company. Sources: EXP favourite product; GUIDE r7 hiring signals (Norton: naming the interviewer's own product is weak). XP Uber 2026 ("what is your 3rd favourite product?"), XP Microsoft 2025 ("3 products from the last year, not WhatsApp").
  Probe: "Give me your least favourite one." "Give me a hardware product." (existing playbook)
D14 Accessibility and hardware prompts (a recurring genre): re-check who the user really is before designing. Sources: BTC-HB p.89-93 via GUIDE (Microsoft fridge for the blind); XP 2024 reports of 'Uber for blind people', 'washing machine for blind people', 'e-commerce app for blind people' (Razorpay) and 'spice rack for blind people'; XP 2025 'alarm clock for blind'.
D15 For a strategic improvement, not a bug fix or UI tweak. Source: MINE plus the existing improvement playbook.
D16 Ecosystem before segment. List the parties around the product (end users, supply side, partners, internal teams, competitors), choose one group with a reason tied to the mission, and check in before going on. Then split that group into about three segments by motivation, behaviour and context, not by demographics alone, and score them on reach and how underserved they are. Segments must be mutually exclusive: they need different solutions, so one person cannot fit two. Then name one specific persona. Source: ER product sense, Step 2. Add to D2.
  Probe: "Who else is in this picture besides the user? Why this group?" and "Can one person be in two of those segments?"
D17 Need versus problem. A need is a desire. A problem is an obstacle. Build a day-in-the-life journey for the persona, not a generic before-during-after, find a pain at each stage with its context and emotional cost, then take about three problems and pick one by severity (how bad when it occurs) and frequency (how often), tied back to the mission. Source: ER product sense, Step 3. Adds to D4. Interviewer cue from the article: "Are there any other problems you might consider?" means more breadth; a question on your prioritisation is an opening to explain your reasoning.
D18 What lifts a solution answer. A different mechanism per idea, impact against effort with a stated reason, a concrete v1 that shows feasibility and how users find it inside existing experiences, a risk with a mitigation, then (elevation) defensibility, ecosystem integration or network effects, and how the user's life changes as the product matures. Source: ER product sense, Step 4. Adds to D6 and D7.
  Probe: "How does this plug into what the company already has? What does version two look like?"
D19 Product motivation first, in under five minutes: what the product is, which deeper human need it serves, where it sits in the company's strategy and against competitors, then a mission statement specific enough to guide choices and broad enough to allow ideas. Vague missions ("help users be productive") and feature descriptions with no why are the named pitfalls. Source: ER product sense, Step 1. Adds to D1.

---

## A. Reimagine with AI and AI features

A1 Start from the user problem, not the technology. Say when AI is not needed. Source: L Marily Nika @00:13:19 (checked: shiny object trap; find the pain point first). A reasoned "do not build this yet" or "use a rule" is a good outcome.
A2 Name the exact AI job: classify, extract, summarise, generate, recommend, answer, act. And why AI beats a rule or search here. Source: existing playbook; GUIDE r7 AI card.
A3 State how accurate it must be and what an error costs. A product built around 60 percent right looks different from one built around 99.5 percent. The PM sets the launch bar. Sources: L Kevin Weil @00:16:19 (checked: 60, 95 and 99.5 percent right give very different products); L Marily Nika @00:17:17 (checked: it is the PM's responsibility to decide whether 70 or 80 percent accurate is good enough).
  Probe: "What error rate can you accept, and what happens when it is wrong?"
A4 Evals before build: examples of good and bad, a pass threshold, and who grades. If you cannot write the eval, the requirement is not clear. Prefer binary checks per failure mode over one blended score. Sources: L Hamel Husain and Shreya Shankar @00:29:39 and @00:25:41 (checked: read real traces, write a note on the first thing that went wrong, one domain expert does the notes); L Kevin Weil @00:19:23 (checked: an eval is a quiz for the model).
  Probe: "How would you know it works before launch? What is in the test set?"
A5 Metrics in three layers: model quality, user outcome, business cost (including cost per completed task). Accuracy alone is not enough. Source: GUIDE r7 AI card; BK IIMA p.182, p.184 (carried).
A6 Design for failure. Show the work, make undo easy, keep a human for high stakes, say what the worst wrong answer is and its cost. Source: GUIDE r7; BK XLRI p.212-213.
A7 Prototype with the AI faked to test demand before training anything. Source: L Marily Nika @00:14:42 (checked).
A8 Cost per use and how it is gated. Free tiers cost compute. Source: GUIDE r7 AI card (Vikas Kansal, preview only).
A9 Re-run evals when the model changes. Source: GUIDE r7 (SWPM S10).
A10 For a prototype or production close: what to instrument, AI risks, evaluation, guardrails and compliance, phased rollout and rollback. Source: EXP vibe coding lesson.
A11 Do not go deep on architecture unless the candidate's background invites it. Source: existing playbook.
Strong follow-ups: "What does this cost per user per month?" "Which model, and how would you decide?" "What would you do without AI?"

---

## M. Metrics, dashboards, experiments

M1 Goal first, in one sentence in the user's words and then the company's. Sources: GUIDE r7 (GAME); BTC-HB (via playbook).
M2 Actions from a user journey, including the other side of a marketplace. Source: GUIDE r7.
M3 Brainstorm five to ten metrics, cut to one to three, say what was dropped, define each by numerator, denominator and window. "Engagement" is not a metric until active is defined. Source: GUIDE r7 (Aced).
  Probe: "Define active. What is the denominator?"
M4 One North Star, with a test: does it rise only when users get value? Not three North Stars. Avoid a ratio alone as the North Star. Sources: BK IIMB-S p.27; GUIDE r7 (Erez, paywalled after four steps).
M5 Inputs, then guardrail and counter metrics in pairs, naming how the primary could be gamed. Sources: GUIDE r7 (SWPM S6); XP Darwinbox 2025 (asked to name one daily metric for Teams, then asked for 2-3 risks of it, such as people sharing memes instead of working, and how to modify the metric); L Ronny Kohavi @00:29:13 (checked: Bing built one overall evaluation criterion from several metrics, ad load against churn and time to a successful result).
  Probe: "If this metric went up and the product got worse, how would that happen?"
M6 Count people as well as rates. The easiest way to lift a stage's rate is to make the step before it harder. Add the absolute count and a downstream value metric. Source: L Archie Abrams @00:28:04 and @00:29:05 (checked).
M7 Define "activated" as a behaviour that predicts retention, and state the bar. A strict definition tracks retention better. Source: L Lauryn Isford @00:24:37 and @00:25:58 (checked).
M8 Targets and what happens if missed: "If X is below Y by date Z, we do W." Source: GUIDE r7 (SWPM S6). Write the reversal trigger as a number before the interviewer asks (GUIDE r8, Exponent-reported).
M9 Metric conflict is the common modern follow-up: two metrics move in opposite directions, or users click and then leave. Handle contradictory data and say which you trust and why. Sources: EXP market shift 2; BK D&C p.133 (via GUIDE: when two metrics clash, follow the stated objective).
  Probe: "Engagement is up but revenue is down. What do you do?"
M10 A surprising lift is probably wrong first. Check the traffic split, logging and outliers, then replicate. About 8 percent of Microsoft experiments had a sample ratio mismatch (L Ronny Kohavi @00:57:29, checked). Most ideas fail: about two thirds at Microsoft, about 85 percent at Bing (@00:13:31, checked). Big redesigns fail often, so ship in steps and test along the way (@00:36:47, checked). Source: L Ronny Kohavi.
M11 Experiment mechanics. When the candidate proposes a test, ask for baseline, the smallest effect worth detecting, sample size, duration, and what they do if it is flat. Source: MINE for the mechanics (standard experimentation practice). Flag at feedback as "my read".
  Probe: "What is the baseline? How big a change would you act on? How long do you run it?"
M12 Say when you would ship without a test: a clearly customer-positive change large enough to see in top-line numbers. Source: L Lauryn Isford @00:10:35 (carried).
M13 No vanity metrics (downloads, page views alone). Source: existing playbook.
M14 Ecosystem value first. List the players, say what is in it for each and the few actions each must take to get it (leave out nice-to-have actions), keep about three to five primary metrics per player, then set one North Star across the players. Source: ER analytical thinking, Steps 2 and 3. This is the same article the guide previewed; the visible part matches the guide's summary.
M15 Precision. A metric should be defined well enough for a data scientist to query it, with a time frame taken from real user behaviour (daily, weekly, monthly). The North Star carries a time frame and should keep growing as the product succeeds. Avoid averages and ratios as the North Star, since they can rise while the ecosystem shrinks. Source: ER analytical thinking, Step 3. Adds to M3 and M4.
M16 Critique your own North Star. Name one or two ways it could rise while the ecosystem gets worse, then set a guardrail for each. Source: ER analytical thinking, Step 3 (example: weekly streaming hours with a guardrail against a passive platform). Adds to M5.
M17 Altitude shift from the product or company metric to a team goal, to show you can link strategy to execution. Source: ER analytical thinking, Step 4. Only the one-line intent was readable (paywall), so the method, probes and mistakes are not known. Use it as a prompt ("Now give me a goal for one team"), not a scored rule.
Dashboard variant: ask who reads it, how often, and what decision each number changes. For a CEO dashboard, list functions first then narrow (XLRI Uber CEO dashboard case, BK XLRI).

---

## R. Root cause analysis

R1 Clarify the metric: how defined, how big, how sudden, since when. Source: GUIDE r7; BK IIMB-CB p.51.
R2 Check the measurement before hunting causes. A renamed event once cut a visitor count on paper from 1M to 200K. Sources: GUIDE r7 (SWPM S7; IIMB-CB p.51). Treat the figure as illustrative.
R3 Scope the drop: sudden or gradual, seasonality, region, platform, segment, new or old users. Source: GUIDE r7 (Lin's TROPIC).
R4 Show the full hypothesis list in four buckets before ranking: a bug, a product change, an operational change, an external event. Source: GUIDE r7 (Aced).
R5 Rank by likelihood and cost to test, and say what data would confirm each. Source: GUIDE r7.
R6 Order of attack is the candidate's decision, said aloud. Books disagree (internal first, external first, metric breakdown first). The guide's own rule: for a composite metric such as revenue, draw the tree first; for a single event metric, check external causes in one minute, then the journey and the latest release. Accept any order that is justified. Source: GUIDE r7 (IIMA p.215 vs p.287, XLRI p.217, BTC-HB p.134).
R7 Do not name a cause in the first minute and defend it. When data contradicts a hypothesis, say so and re-triage aloud. Sources: GUIDE r7 (Aced); GUIDE r8 (investigation skills).
  Interviewer move: if they guess early, give a data point that does not fit and watch whether they update.
R8 Ask valid questions, not questions generated by a framework. Source: XP Uber 2026 ("in RCA, only ask valid questions, and not based on a framework").
R9 Do not stop at the cause. Name the fix or rollback, a test, and how to monitor, and prevention. Source: GUIDE r7; existing playbook.
R10 Quantify the impact when asked ("what is the revenue loss?"). Source: XP Navi 2026.
R11 A sudden product-only drop: check the last release before the weather. Source: GUIDE r7 traps.
R12 Non-data "RCA" prompts exist (a colleague missing deadlines; Acko 2026). With no data the test is the approach. Check for a missing strategy or alignment problem before blaming process. Sources: XP Acko 2026; my read: stuck delivery is often a priority or alignment problem, not a process problem (MINE).
R13 Interviewer realism: data comes one point at a time and only when asked. Some interviewers grill hard and may stop you mid-RCA (XP Media.net 2026), others prompt toward missing causes (XP Microsoft 2025: the interviewer hinted that drivers were negotiating with riders directly).

---

## E. Execution and prioritisation

E1 Restate the decision and the goal. Ask which metric the company cares about this quarter. Source: GUIDE r7; BK D&C p.133.
E2 Options include doing nothing or doing less. Source: GUIDE r7.
E3 Criteria that fit the goal (impact, effort, risk, strategic fit), and why these. Source: GUIDE r7.
E4 A method explainable in one breath; name it only if asked. Source: BK BTC-HB p.105, p.109 (an interviewer asked for the framework by name; another wanted low-hanging fruit ranked by reward against effort).
E5 Argue against your own pick. "What is the best thing we are not doing?" Sources: BK D&C p.145-148 (via GUIDE); L Shreyas Doshi @00:35:56 (checked: L, N and O tasks) and @01:02:47 (checked: opportunity cost).
E6 Decide, name the cost of the choice, set a guardrail, say how to ship safely: a small rollout with rollback ready. Source: GUIDE r7.
E7 A real execution plan names who gets it first and why, the rollout order, guardrail thresholds fixed in advance, and the exact trigger to pause or reverse. "Roll out in phases and monitor quality" is not a plan. Source: GUIDE r8 (analytical rubric, Exponent-reported).
  Probe: "What number makes you pause? What do you do then?"
E8 Pre-mortem with a kill criterion and an action attached. Source: L Annie Duke @01:05:25 (checked); L Shreyas Doshi @00:27:14 and @00:27:51 (checked: each person names tigers, paper tigers and elephants).
E9 "What if the CEO wants option C?" A good answer shows the numbers for C against the goal and proposes a small test if data is thin. Source: GUIDE r7 (in the interview).

---

## S. Strategy, GTM, market entry

S1 Name the core challenge and a first instinct before any framework. Opening with SWOT is a trap. Sources: L Richard Rumelt @00:08:31 (checked: strategy starts with a diagnosis); GUIDE r7 (Aakash Gupta, preview only).
S2 A policy, not a list. Say what you will do and what you will not. Source: L Richard Rumelt @00:10:28 (checked: 17 priorities is a wish list, a priority is what comes first).
  Probe: "What are you not doing?"
S3 Goal as numbers or an equation (users times frequency times price) so the levers are visible. Source: GUIDE r7 (Aced).
S4 At least three options, decided on stated criteria (scale, impact, cost, risk, likelihood), with a signal that would change your mind and a recap in three lines with a first 90 days. Source: GUIDE r7.
S5 A moat has a benefit and a barrier. Name the power, both halves, and what would break it. Branding is not a moat for a young company. Source: L Hamilton Helmer @00:12:17 and @00:16:25 (checked).
  Probe: "What stops a larger player copying this?"
S6 Call it a hypothesis and name the cheap test. Three tests for a feature: delightful, hard to copy, margin enhancing. Source: L Gibson Biddle @00:09:28 and @00:17:54 (checked).
S7 Competitor response. Plan for a copy inside a quarter and pick the option where the advantage is not copyable. A Google loop meets every idea with "they can do that for free" (EXP, Google). Source: GUIDE r7; EXP.
S8 A real point of view. Test: could five other candidates give this exact answer? Source: GUIDE r8 (Exponent-reported).
S9 GTM: first segment with a reason, positioning in one sentence, specific channels (exact places and moments, not "social media"), the supply side for a marketplace, pricing and incentives briefly, a phased launch with success criteria and a kill rule. Sources: existing playbook; GUIDE r7 (Aced four-step GTM; SWPM S9).
  Probe: "Budget for one channel. Which?" "How do you get the first 1,000 users?" "What would make you stop the launch?"
S10 Marketplace diagnosis before action: which side is the bottleneck. Source: XP Zomato 2025 (customers, restaurants or delivery fleet short at a pincode: how do you prioritise).
S11 Do not mix strategy with design: decide the market before adding features. Source: GUIDE r7 traps.
S12 Partnership or launch questions: is the tie-up good for both firms, how it works, pre, during and post launch, then the revenue model. Source: BK BTC-HB p.42 (via GUIDE).

---

## P. Pricing and negotiation

P1 Goal first (share or profit), market state, segment and willingness to pay. Source: existing playbook.
P2 At least two methods to get a range (cost plus for the floor, value based, competitor based), then a justified point inside the range. Source: existing playbook (IIMA pricing cases, BK).
P3 Tiers and packaging, cannibalisation, who loses at this price. Source: existing playbook.
P4 Test the price without annoying existing users. Source: existing playbook.
P5 Promo arithmetic. Know how to find the cross-over between a percentage with a cap and another. Reported example: 25 percent off up to Rs 50 versus 15 percent off up to Rs 100; the first wins below about Rs 333 of fare. The cross-over was re-derived in the guide. Source: BK XLRI p.185 (via GUIDE c2).
P6 Negotiation role play: hold position, trade on volume, term and payment, and see whether value is given away free. Source: existing playbook (IIMA Vendor Price Negotiation).

---

## G. Guesstimates

G1 Clarify scope: place, time, product, what counts. Then say top-down or bottom-up. Source: GUIDE r7 estimation card (IIMB-CB p.40-44, D&C p.109-110).
G2 Write the equation first, then estimate each term with a stated reason. Round numbers. Source: GUIDE r7 (D&C p.117-118).
G3 Narrate and write each step. Silent mental maths is a miss. One giant guess with no breakdown is a miss. Source: GUIDE r7.
G4 Sanity check against something known, and say why the answer could be wrong and which assumption moves it most. Source: GUIDE r7 (Aced estimation).
G5 An absurd assumption shows poor judgement. Source: BK D&C p.109 (via GUIDE).
G6 Pick one figure for contested statistics and move on. India's urban share is 30 percent in one book, 35 in another and 40 in a third. Source: GUIDE r7 (IIMB-CB p.45, FMS p.127, IIMA p.188). Do not argue the figure.
G7 Priority. Estimation is reported as largely dropped at top global companies (EXP) but Indian rooms still ask it: Media.net 2026 (Airbnb's annual revenue), Navi 2026 (3D printing marketplace TAM), ThoughtSpot 2025 (Tata Nexon EVs sold in 2023), HiLabs 2025 (Swiggy orders in Hyderabad in a day). Source: XP; EXP.
G8 You do the maths gate: the candidate computes every step. If wrong, ask them to walk it again. Source: existing playbook.

---

## T. Technical and system depth

T1 A PM is tested on thinking with engineers and explaining hard ideas simply, not as an engineer. Source: GUIDE r7 technical card (D&C p.99). Plain language is the test: L Marily Nika @00:45:57 (checked: explain a database to a three-year-old).
T2 Restate, ask who uses it and at what scale. Work a base case (one user, one request). Draw boxes. Add one concern at a time (scale, speed, reliability, cost). Offer options with pros and cons before recommending. Tie each trade-off to the user effect. Say which part you would hand to an engineer. Source: GUIDE r7 (D&C p.93, p.100).
T3 Do not fake depth. "I would ask the engineer" plus what you would ask is acceptable. Source: GUIDE r7 traps; XP Uber 2026 (first-principles database design accepted from a non-technical candidate).
T4 Depth follows the resume. A resume that shows developer work draws database and caching questions. Source: BK BTC-HB p.83-84 (via GUIDE). Ask technical depth only where the candidate's own background invites it (existing playbook).

---

## B. Behavioural and resume (not owned by this skill)

If a resume or story question comes up inside a case, ask one, note it as out of scope for scoring, and point to the study buddy (`card N`, `mock resume`). What interviewers probe: the decision, the trade-off considered, what you would do differently, the exact metric and how you knew you were right (EXP market shift 4). Resume claims will be cross-examined: XP Microsoft, DevRev and Ola reports, XP Okta 2025.

---

## Known clashes between sources (say so at feedback, do not pick a side for the candidate)

- Name the framework aloud or not: IIMA and XLRI say no, IIMB-S standardises CIRCLES. Plain words are safe.
- RCA order of attack: internal first, external first, or metric breakdown first. Justify and say it aloud.
- Where metrics sit in a design answer: absent in base CIRCLES, inside Summarise in IIMA, a separate step in IIMB-CB.
- Time boxes for product sense differ by source (Erez 35 working minutes; Aced 35 to 45).
- Who owns product strategy: Cagan says leaders set it, others treat a PM-level strategy as normal. In an interview, answer as the person asked to propose one.
- Roadmaps: Cagan argues feature roadmaps are the problem; others defend roadmaps as communication. A safe answer says what to ship and what to test.
- Estimation priority: low at top global companies (EXP), still asked in Indian rooms (XP).
- Statistics in books are dated or inconsistent (urban share, literacy). The guide's own fact-check noted the IIMB-CB literacy figures are old. Never state a book statistic as current fact.

## Evidence limits to keep in mind

- XP reports are from the BTC Handbook (2022 to 2026 sections), one or two students each. No loop is reported for Flipkart, Swiggy, Zomato (2026 lists question fragments only), PhonePe, Zepto, Meesho or Cred beyond a few lines.
- EXP is course material, marked unverified in the guide. It describes US and global hiring loops.
- Paywalled articles in the guide are preview only. Do not rely on their detail.
- No company has confirmed any rubric here.
