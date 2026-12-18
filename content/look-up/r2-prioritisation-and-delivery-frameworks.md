---
id: r2-prioritisation-and-delivery-frameworks
title: Prioritisation and delivery frameworks
section: look-up
order: 3
minutes: 150
level: reference
status: researched-unchecked
as_of: 2026-10-11
summary: One shelf of 41 cards that tells you how to score, rank, own, plan, build and release work, with the scales each book uses, a worked mini example, and the usual way each method gets gamed.
prereqs: []
group: shelf
tags: [frameworks, prioritisation, agile, delivery, okrs, roadmap, rollout, reference]
---

# Prioritisation and delivery frameworks

This is the reference shelf for choosing what to build, who decides, how the team works and how the work reaches users. Each card stands alone: what the method is, when to use it, the steps, one small example with numbers, where the books and practitioners differ, and the usual traps. The B4 and B5 modules show these tools inside full interview answers. Come here for the method itself, the scale a book uses, or a line to say out loud.

The cards run in six groups: prioritisation scoring (grid, RICE, DRICE, ICE, confidence meter, MoSCoW, Kano, weighted scoring, opportunity scoring, cost of delay); time and effort tools (Eisenhower, Pareto, LNO, opportunity cost, three levels of work); goals and ownership (OKRs, RACI, DACI, RAPID, stakeholder map); delivery methods (Waterfall, Scrum, Kanban, Shape Up, hill charts, Spotify's loop); documents and rollout (stories, PRD, roadmaps, staged rollout, soft launch); and risk and decisions (pre-mortem, kill criteria, risk register, build or buy, option scoring, tech debt).

All example numbers are invented for practice, in Indian app settings. Where two books disagree, the card says so, and a short table shows the scales side by side.

## Which method for which situation

| Situation | Reach for | Card |
|---|---|---|
| 6 to 12 ideas, no data, need an answer in minutes | Value vs effort grid | [Value vs effort grid](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid) |
| Mature product, usage data, many candidate features | RICE, then DRICE on the shortlist | [RICE](#r2-prioritisation-and-delivery-frameworks~rice), [DRICE](#r2-prioritisation-and-delivery-frameworks~drice) |
| Early product or 20 growth experiments, no reach data | ICE with an evidence-based confidence | [ICE](#r2-prioritisation-and-delivery-frameworks~ice), [Confidence meter and GIST](#r2-prioritisation-and-delivery-frameworks~confidence-meter-and-gist) |
| Fixed release date, scope must flex | MoSCoW | [MoSCoW](#r2-prioritisation-and-delivery-frameworks~moscow) |
| "Will users love this or just expect it?" | Kano | [Kano](#r2-prioritisation-and-delivery-frameworks~kano) |
| Several criteria, a group must agree on weights | Weighted scoring | [Weighted scoring](#r2-prioritisation-and-delivery-frameworks~weighted-scoring) |
| You can survey users on the outcomes they want | Opportunity scoring | [Opportunity scoring](#r2-prioritisation-and-delivery-frameworks~opportunity-scoring) |
| A festival, regulation or rival launch sets the clock | Cost of delay and WSJF | [Cost of delay and WSJF](#r2-prioritisation-and-delivery-frameworks~cost-of-delay-and-wsjf) |
| Your own overfull week | Eisenhower, LNO | [Eisenhower matrix](#r2-prioritisation-and-delivery-frameworks~eisenhower-matrix), [LNO framework](#r2-prioritisation-and-delivery-frameworks~lno-framework) |
| A long list of complaints or causes | Pareto | [Pareto](#r2-prioritisation-and-delivery-frameworks~pareto) |
| "Why not just pick the highest ROI?" | Opportunity cost | [Opportunity cost vs ROI](#r2-prioritisation-and-delivery-frameworks~opportunity-cost-vs-roi) |
| Quarterly direction for a team | OKRs | [OKRs](#r2-prioritisation-and-delivery-frameworks~okrs), [Committed vs aspirational OKRs](#r2-prioritisation-and-delivery-frameworks~committed-vs-aspirational-okrs) |
| Nobody knows who decides | DACI, RAPID, RACI | [RACI and DACI](#r2-prioritisation-and-delivery-frameworks~raci-and-daci), [RAPID](#r2-prioritisation-and-delivery-frameworks~rapid) |
| Many parties, some can block you | Stakeholder map | [Stakeholder map](#r2-prioritisation-and-delivery-frameworks~stakeholder-map) |
| Stable, regulated scope | Waterfall | [Waterfall](#r2-prioritisation-and-delivery-frameworks~waterfall) |
| Clear goal, discovery-led path, steady cadence | Scrum | [Scrum](#r2-prioritisation-and-delivery-frameworks~scrum) |
| A stream of fixes and shifting priorities | Kanban | [Kanban](#r2-prioritisation-and-delivery-frameworks~kanban) |
| A bet with a fixed time budget and open scope | Shape Up | [Shape Up](#r2-prioritisation-and-delivery-frameworks~shape-up) |
| Handing work to engineers | User stories, PRD | [User stories and acceptance criteria](#r2-prioritisation-and-delivery-frameworks~user-stories-and-acceptance-criteria), [PRD](#r2-prioritisation-and-delivery-frameworks~prd) |
| Showing order without promising dates | Now-Next-Later | [Roadmap](#r2-prioritisation-and-delivery-frameworks~roadmap), [Now-Next-Later](#r2-prioritisation-and-delivery-frameworks~now-next-later) |
| Releasing without betting the user base | Staged rollout, soft launch | [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout), [Soft vs hard launch](#r2-prioritisation-and-delivery-frameworks~soft-vs-hard-launch) |
| Before a launch you cannot easily undo | Pre-mortem, kill criteria, risk register | [Pre-mortem](#r2-prioritisation-and-delivery-frameworks~pre-mortem), [Kill criteria](#r2-prioritisation-and-delivery-frameworks~kill-criteria), [Risk register](#r2-prioritisation-and-delivery-frameworks~risk-register) |
| "Should we build this ourselves?" | Build, buy or partner | [Build, buy or partner](#r2-prioritisation-and-delivery-frameworks~build-buy-or-partner), [Option evaluation on revenue cost risk](#r2-prioritisation-and-delivery-frameworks~option-evaluation-on-revenue-cost-risk) |
| Releases keep slowing down | Tech debt | [Tech debt](#r2-prioritisation-and-delivery-frameworks~tech-debt) |

## Value vs effort grid

**What it is.** A two-by-two with value on one axis and effort on the other. You place each option in a box and read the box as a verdict. Also called the impact-effort matrix, and "EI matrix" in XLRI. The IIMB ConceptBook calls it a simplified RICE, and IIMA recommends it for early-stage or small-team decisions where there are no numbers.[^1][^2][^3]

**Use it when.** You have 6 to 12 items and no data. **Skip it when.** A legal or contractual date decides the order.

**How, step by step.**
1. Anchor to the goal metric first. IIMA's habit around any framework: tie it to the north star, pool all inputs in one place, choose the method to fit stage and data, share the logic, revisit about every quarter.[^4]
2. Define the axes. Value can bundle user value, business value and strategic fit; effort can bundle build effort, resource cost including opportunity cost, and risk.[^5][^2] IIMC says to combine customer benefit with direct business impact and put numbers on both.[^6][^7]
3. Score each axis High, Medium, Low, or 1 to 5. Engineering sizes effort. A small H/M/L table is accepted in a timed answer.[^8][^9]
4. Plot and read the boxes (table below). Act in order and say what you drop.

| Box | FMS and Aakash name | Atlassian, order of action |
|---|---|---|
| High value, low effort | Quick win | Do first |
| High value, high effort | Big bet (Aakash: major project) | Do second |
| Low value, low effort | Fill-in | Do last, wait until value grows |
| Low value, high effort | Time sink | Avoid |

IIMA calls the big bet a major project and the time sink "avoid". The logic is identical.[^10][^11][^12][^13]

**Mini example (illustrative).** A lab-test booking app, goal "completed bookings", a score of 3 or more counts as high.

| Item | Value | Effort | Box |
|---|---|---|---|
| Auto-fill saved address | 4 | 1 | Quick win |
| Reminder before fasting tests | 4 | 2 | Quick win |
| Pay-later at checkout | 5 | 4 | Big bet |
| Doctor chat inside the app | 2 | 5 | Time sink |
| Profile photo upload | 1 | 1 | Fill-in |

Build the first two this month, phase pay-later, skip chat. Effort came from engineering, value from the PM and data analyst.

**What each source adds.**
- **IIMC.** A high-value, high-effort item is decided by ROI and long-term strategic fit, not by default. Low-low items are downtime work. Use the grid as a sanity check against team enthusiasm.[^6][^7]
- **Decode and Conquer.** Add a "reasonable alternatives" check to the value axis: a need people already meet well ranks lower. Lin also turns the grid into one number, revenue per point of effort.[^14][^15]
- **ISB handbook.** High, medium, low is enough in an ISB room; a candidate ranked three hardware ideas that way. An interviewer at a payments company wanted reward against effort, with RICE named.[^16][^17]
- **IIMB casebook.** Value versus effort on a 1 to 10 scale, with RICE or ICE as substitutes when you have more data.[^18][^19]
- **Shreyas Doshi.** A real strategy removes most of the debate. After he built one for Stripe Connect, planning took three days while peers took four to six weeks.[^20]
- **Aakash Gupta.** A sibling grid plots impact against confidence (big bets, research and experiment, quick wins, discard). He also checks the mix above the line: about 70 percent low-risk work, 20 percent risky bets, 10 percent polish, his heuristic.[^13][^21]

**Where sources disagree.** Box names and scale (Decode and Conquer grades A to C, the IIMB casebook uses 1 to 10, ISB's handbook candidates use H/M/L). All are accepted. Say your scale aloud.

**In the interview.** The interviewer is checking that you pick a goal before a method. Place it right after you list solutions, 60 to 90 seconds. Expect: "Your effort estimates are guesses." Answer: say who sized them, give a range, and test the cheapest big assumption first.[^22]

**Traps.**
- **Gaming.** The sponsor scores their own idea value 5 and effort 1, so everything lands in "quick win". **Fix:** engineering scores effort, someone other than the sponsor scores value.
- **Value means three things.** **Fix:** state the goal metric before plotting.
- **Quick wins crowd out upside.** **Fix:** reserve a slot for a big bet. The class put it as career advice: ship an early quick win for credibility, place big bets for the promotion.[^23]

::: say
"Two of these are quick wins, so they ship this month. Pay-later is the big bet and I would phase it. In-app chat is a time sink for our goal, so it is out this quarter."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.29-30: the grid with value and effort defined; casebook page.
- IIMC PM Casebook 2023-24, p.9-10: what each box means and when to use the grid; casebook page.
- IIMB One Stop ConceptBook, p.27: an H/M/L table inside a worked answer; casebook page.
- [atlassian.com](https://atlassian.com/agile/product-management/prioritization-framework): the grid beside RICE, Kano, MoSCoW and cost of delay, with how to choose; article.
- [aakashg.com](https://aakashg.com/product-prioritization-frameworks): ten frameworks, pitfalls and a two-stage hybrid (Dec 2025); article.
- [Lenny's Podcast, Shreyas Doshi Live, 00:17:18](https://www.youtube.com/watch?v=atS060bNpE0&t=1038s): why strategy makes prioritisation easier; podcast.

## RICE

**What it is.** A score that ranks ideas by how many people they touch, how much each is moved, how sure you are, and what they cost to build. Sean McBride at Intercom published it on 5 Jan 2018 to compare ideas on one scale and weaken the pull of pet projects. The score is total impact per unit of time worked.[^24][^25]

**Use it when.** The product is mature, you have usage data, and there are more candidates than capacity. **Skip it when.** You have no reach data (use [ICE](#r2-prioritisation-and-delivery-frameworks~ice)) or a date decides.

**How, step by step.**
1. Fix the goal metric. Define Reach as people or events per period and say the period (customer transactions, trial sign-ups, engagement events). Keep unit and period the same for every item.[^25]
2. Score Impact per person reached. Express it in goal units when you can, for example users converted to a second product, not an abstract 1 to 3.[^26] XLRI reads impact two ways: new conversions, or customer delight.[^27]
3. Score Confidence in your Reach and Impact. Below 50 percent is a moonshot to revisit.[^25]
4. Score Effort for the whole team, usually in person-months across product, design and engineering.
5. Divide, sort, then stress test: halve one confidence and see if the top item flips. Treat the result as a guide. Intercom itself says a lower score can go first when there are dependencies or a feature is needed to win certain customers.[^24]

**Formula.** (Reach x Impact x Confidence) / Effort.

**Scales differ by book.** Pick one and say it aloud.

| Source | Reach | Impact | Confidence | Effort |
|---|---|---|---|---|
| Intercom (web) | people or events per period | 3 massive, 2 high, 1 medium, 0.5 low, 0.25 minimal | 100, 80, 50 percent; under 50 is a moonshot | person-months, whole numbers, 0.5 for under a month |
| IIMA[^28] | per period | 3, 2, 1, 0.5; elsewhere H/M/L or 1 to 5 per letter[^29][^30] | 100, 80, 50 percent | person-months |
| IIMC[^25][^31] | per period | Intercom tiers | 100 down to 50 percent | person-months; one case rescales R, C, E to 1 to 5 |
| IIMB ConceptBook[^32] | head count | 1 to 5 dots | 75 or 50 percent | 1 to 5 dots |
| FMS[^10][^33] | formula only, no scale | case tables score all four on raw 1 to 10 | 1 to 10 score | 1 to 10 score |
| IIMB casebook[^34][^35] | H/M/L in answers | user need or delight | feasibility and deadlines (a different meaning) | man-hours or person-months |
| XLRI[^36][^37] | per period | H/M/L or 1 to 10; cheat sheet 1 to 3 | 0 to 100 percent | person-days or weeks |
| ISB product management course S7 | gut buckets | gut buckets | gut percent | person-hours |

**Mini example (illustrative).** A quick-commerce app. Reach is users per month, effort is person-months.

| Idea | Reach | Impact | Conf. | Effort | Score |
|---|---|---|---|---|---|
| Saved-basket reorder | 40,000 | 2 | 80% | 2 | 32,000 |
| Live rider map | 60,000 | 0.5 | 100% | 2 | 15,000 |
| Substitution preview | 25,000 | 3 | 50% | 3 | 12,500 |
| Regional-language search | 18,000 | 1 | 80% | 1.5 | 9,600 |
| Referral rewards revamp | 30,000 | 1 | 50% | 4 | 3,750 |

**What each source adds.**
- **IIMA.** Run RICE after the use cases are cut to P1, not on every idea. In interviews, tabulate H/M/L under each letter with a priority column and read off an ordered MVP list. One worked line: reach 50,000, impact 2, confidence 80 percent, effort 3 gives about 26,700.[^38][^29][^39]
- **XLRI.** Ideate with CIRCLES and a persona-pain table first, then score. Pick RICE when ranking about three roadmap features on a mature product.[^27][^36][^40]
- **IIMB casebook.** Sample answers score RICE with t-shirt sizes and say so, so a full numeric table is not required.[^35][^41]
- **Vijay (Mixpanel).** RICE pushed high-reach, high-impact bets to the bottom because their confidence and effort were murky. Their fix: ignore C and E for a while, put engineers and designers on the idea for about a week, then re-add them.[^42][^43]
- **Jiaona Zhang.** A filled-in RICE sheet is not a roadmap. Bring themes and a story about why these levers matter.[^44]
- **Aakash Gupta.** Add a strategic-fit multiplier column, and ask an AI assistant to play a sceptical senior PM against your inputs. In a Now-Next-Later roadmap he uses RICE only to rank the 3 to 5 vetted items in Next.[^45][^46]

**Where sources disagree.** Reach as its own term (Intercom, Vijay, LeMay) versus folded into Impact (Sean Ellis, Itamar Gilad).[^47][^48] Confidence means certainty about your numbers in Intercom and feasibility in the IIMB casebook. Two printed answers do not reproduce: FMS casebook p.109[^49] shows 81 for inputs 6, 6, 9, 2 where the formula gives 162 (81 needs effort 4), and the fourth ConceptBook row (46, 2, 50 percent, 3) works out to about 15, not the printed 23, as read from the image.[^49][^1] Recompute before you copy a printed table.

**In the interview.** The interviewer checks that you define the goal, state a scale and notice dependencies. Place it after you list 4 to 6 solutions, 2 minutes. Expect: "Would you always follow the score?" Answer: no, I re-check outliers and move an item for a dependency or a promise, and say why.[^17][^22]

**Traps.**
- **Gaming.** The referral owner says effort is 2 and confidence is 100 percent. The score jumps from 3,750 to 15,000 and ties the rider map, and nothing about the feature changed. **Fix:** someone neutral sets confidence from evidence. The class line was "Confidence is where politics hides."[^23]
- **Reach and Impact mixed up.** Reach counts people, impact is the move per person.[^1]
- **Big uncertain bets sink.** **Fix:** run a cheap test, then re-score.
- **Unit drift.** One idea in person-weeks, another in person-months. **Fix:** one unit, written on the table.

::: say
"I scored on reach per month and person-months of effort. Reorder wins. The referral revamp only climbs if someone argues down its effort, so I would ask who sized it."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.26-27: definition, scales and a two-idea example; casebook pages.
- IIMB Sigma PM Casebook 2025-26, p.26: a RICE table built live inside an answer; casebook page.
- XLRI Prometheus PM Casebook 2025, p.43-45: definitions, H/M/L scoring and the final list; casebook pages.
- [intercom.com](https://intercom.com/blog/rice-simple-prioritization-for-product-managers): the originator, short; article.
- [Lenny's Podcast, Vijay, 00:25:17](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1517s): the cleanest account of RICE failing on big bets; podcast.
- [Lenny's Podcast, Matt LeMay, 01:02:26](https://www.youtube.com/watch?v=ts9ZvlkeWGs&t=3746s): scoring impact against the goal, with a team example; podcast.

## DRICE

**What it is.** "Detailed RICE", a second pass for the shortlist. Darius Contractor and Alexey Komissarouk published it in Lenny's Newsletter on 7 Nov 2023. Use rough T-shirt RICE to shortlist, then spend about 30 minutes per idea on a written hypothesis, an annualised revenue impact and an engineering estimate. Their version of the formula uses percentages and weeks of effort. The post is paywalled after the impact-estimate heading, so this is only an outline.[^50]

**Use it when.** Three to five ideas survive the first pass and the choice is expensive. **Skip it when.** You are still sorting 30 ideas, or the call is cheap to reverse.

**How, step by step.**
1. Run [RICE](#r2-prioritisation-and-delivery-frameworks~rice) with T-shirt sizes and keep the top few.
2. For each, write the hypothesis in one line: who changes what, by how much.
3. Convert the impact into an annual rupee figure and show the arithmetic.
4. Get a real estimate from the engineer who would build it.
5. Re-rank and keep the write-up as the paper trail.

**Mini example (illustrative).** Saved-basket reorder from the RICE card. Hypothesis: the reorder button lifts week-4 repeat orders from 38 percent to 41 percent among 40,000 monthly users. That is 1,200 more repeaters a month. At a Rs 450 basket, that is Rs 5.4 lakh a month, about Rs 64.8 lakh a year. Engineering says 8 weeks. Now the idea carries a number and an owner, not a gut score.

**What each source adds.**
- **Lenny Rachitsky.** In the Sean Ellis episode he names a detailed RICE variant that costs about 30 minutes per idea.[^51]
- **Authors' claim.** They report that teams using DRICE moved their key metric about twice as much as teams with simpler processes. This is their claim, not independent evidence.[^50]

**Traps.**
- **False precision.** A rupee figure built on a guessed lift is still a guess. **Fix:** show the assumption next to the number.
- **Doing it for everything.** **Fix:** only the shortlist gets the 30 minutes.

::: say
"I would shortlist with a quick RICE, then write a one-page estimate for the top three: hypothesis, annual revenue and an engineer's sizing, before I commit a squad."
:::

**Go deeper.**
- [lennysnewsletter.com](https://lennysnewsletter.com/p/introducing-drice-a-modern-prioritization): the high-fidelity follow-up (paywalled after the opening); article.
- [Lenny's Podcast, Sean Ellis, 01:27:36](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=5256s): why the originator of ICE thinks reach belongs inside impact; podcast.

## ICE

**What it is.** A quick score with three inputs: Impact, Confidence and Ease. It is RICE without Reach, built for fast ranking of many ideas, often growth experiments. Sean Ellis created it to run a high-tempo testing programme, where ideas arrive from across the company and you need a transparent way to say why one did not win.[^52][^53]

**Use it when.** The product is early, reach data is missing, or you must sort 20 experiments fast. **Skip it when.** Ideas differ in how many people they touch.

**How, step by step.**
1. Agree what low, mid and high mean for each factor before scoring. Score independently, then talk through big gaps, because the first number spoken aloud anchors the room.[^54]
2. Score Impact against the goal metric, Confidence in that impact, and Ease of building, each 1 to 10, where 10 is easiest.[^53]
3. Combine the three (table below) and sort.
4. In Ellis's programme, write each idea as an experiment with a hypothesis and target lever, then shortlist three to five tests a week from the top scores. Acquisition tests can run in parallel, retention and activation tests usually one at a time.[^55]
5. Test first any item that scored high on impact but low on confidence.

**Scale and combination.** Books agree on 1 to 10. They disagree on how to combine.

| Source | Scale | Combined by |
|---|---|---|
| IIMA[^56] | 1 to 10, ease 10 is easiest | multiply |
| IIMC[^53][^57] | 1 to 10 | multiply |
| XLRI[^58] | 1 to 10 | multiply |
| FMS[^10] | not stated | multiply, "good enough" quick estimate |
| IIMB ConceptBook[^59][^60] | 1 to 10 | text says average, its own example multiplies (7 x 1 x 5 = 35; 7 x 2 x 8 = 112; 5 x 5 x 3 = 75, as read from the image) |
| Web guides[^61][^54] | 1 to 10 | one multiplies (maximum 1,000), one averages |

The choice changes rankings. An idea scoring 10, 10, 1 gets 100 multiplied and 7.0 averaged. An idea scoring 5, 5, 5 gets 125 and 5.0. Multiplying punishes one weak input, averaging lets a strong one cover it. Ellis's own talk does not say which he used. Pick multiplication and say so.

**Mini example (illustrative).** A payments app, five growth experiments, multiplied.

| Experiment | I | C | E | Score |
|---|---|---|---|---|
| WhatsApp nudge to finish KYC | 8 | 7 | 9 | 504 |
| Pre-filled UPI ID suggestions | 6 | 8 | 8 | 384 |
| Cashback banner redesign | 5 | 5 | 9 | 225 |
| Credit line upsell | 9 | 4 | 3 | 108 |
| Referral leaderboard | 7 | 3 | 4 | 84 |

**What each source adds.**
- **IIMA.** Its use case is fast backlog grooming without reach data, and it warns that ICE can favour a feature that deeply affects a few users. Worked check: dark mode (8, 9, 7) scores 504, custom themes (5, 7, 5) scores 175.[^56]
- **IIMC.** Speed and simplicity are the strengths. Risks are subjectivity and a pull toward low-hanging fruit. With several concurrent objectives, agree one definition per scale with other teams.[^57]
- **XLRI.** Use ICE in hackathons, early MVPs and lean teams. Pick by stage: RICE for mature products with data, ICE for early ideas, MoSCoW to align cross-functional teams, Kano for long-term differentiation.[^58][^40]
- **Itamar Gilad.** Impact is the hardest term, and evidence should lower it: if you showed twelve customers and one liked it, do not score high. See [Confidence meter and GIST](#r2-prioritisation-and-delivery-frameworks~confidence-meter-and-gist).[^62][^63]
- **Aakash Gupta.** RICE suits comparing unlike initiatives across a big backlog. His ten-framework page does not cover ICE, so the split of ICE for experiment backlogs with unclear audience sizes is general practice, not his.[^13]

**Where sources disagree.** Multiply or average (table above). Ease or Effort: Ellis and Gilad say Ease, most people say Effort. Do not mix Ease and Effort in one table, since a high Ease is good and a high Effort is bad.[^10]

**In the interview.** The interviewer checks that you choose a method that fits the data you have. Say "ICE, because I have no reach numbers yet", 90 seconds. Expect: "What is the weakness?" Answer: it ignores reach, so a change on a low-traffic page can outrank one on a busy page.[^54]

**Traps.**
- **Gaming.** People award themselves an 8 on gut feel. **Fix:** name the evidence behind any confidence above 5.
- **Easy items win.** IIMC warns of the low-hanging-fruit bias.[^57] **Fix:** run the top easy item and the top high-impact item side by side.
- **Ease means three things** (time, cost or complexity). **Fix:** define it once.

::: say
"I used ICE because we have no reach data. The KYC nudge wins, but its confidence is 7 on a gut call, so I would run it as a two-week test first."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.37: one page with a worked example; casebook page.
- IIMC PM Casebook 2023-24, p.12-13: components, strengths and limits; casebook pages.
- IIMB One Stop ConceptBook, p.32-33: the text-versus-example mismatch to know about; casebook pages.
- [saastr.com](https://saastr.com/sean-ellis-founder-ceo-of-growthhackers-building-a-company-wide-growth-culture-video-transcript): Ellis on the backlog, ICE and weekly test selection (transcript, 1 Dec 2016); talk.
- [growthmethod.com](https://growthmethod.com/ice-framework): scoring rules and pitfalls, averaging version (updated Jun 2026); article.
- [Lenny's Podcast, Sean Ellis, 01:28:21](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=5301s): why ICE exists, from its inventor; podcast.

## Confidence meter and GIST

**What it is.** Itamar Gilad's way of making the C in [ICE](#r2-prioritisation-and-delivery-frameworks~ice) and [RICE](#r2-prioritisation-and-delivery-frameworks~rice) honest, plus the planning model that uses it. The confidence meter scores the strength of your evidence from 0 to 10. GIST stands for Goals, Ideas, Steps, Tasks.[^64][^65]

**Use it when.** Confidence scores in your table are mostly gut. **Skip it when.** The change is low risk and cheap to undo, such as the order of settings. Gilad says launch without a test there and know when to stop testing.[^66]

**How, step by step.**
1. Score the evidence, not your belief. Your own conviction counts about 0.01. A polished pitch deck or six-pager is still very low. A company theme such as AI adds almost nothing. Together they reach about 0.1.[^67][^68]
2. Climb the ladder. Next come reviews by colleagues, estimates and plans, then anecdotal data and competitor copying, then market data from surveys and competitive analysis. Only real tests give medium and high confidence.[^68][^69]
3. Tie spend to confidence: cheap tests first, bigger investment as evidence grows.[^66]
4. In GIST, goals sit in a metrics tree that separates the North Star (value delivered, such as documents created) from the top business KPI (value captured, such as revenue).[^70][^71]
5. Each quarter, copy the team's key results onto the board, pick ideas with ICE, and run steps from cheap to expensive. Let the team pick the ideas. Replace release roadmaps with outcome roadmaps.[^72][^73]

**Mini example (illustrative).** A health app's idea: a WhatsApp reminder before fasting tests.

| Evidence so far | Rung | Confidence reading |
|---|---|---|
| PM thinks it is obvious | own conviction | about 0.1 together with a deck |
| Ops lead and designer agree | colleague review | low |
| Five patient calls say they forget | anecdotal data | low to medium |
| Two-week test on 5 percent of bookings cuts missed fasts | real test | medium to high |

The ICE row for this idea changes from "C = 8, felt" to "C = 3, on anecdote" to "C = 7, tested". The idea does not change. The honesty does.

**What each source adds.**
- **Matt LeMay.** Warns that a team multiplied impact, certainty and effort and wanted "the right method"; the fix was defining impact in goal units.[^74]
- **Sean Ellis.** Expects AI to model the probability of experiment outcomes and inform or replace ICE one day.[^75]

**In the interview.** The interviewer checks that you do not take your own confidence at face value. One sentence suffices: "My confidence here is based on five calls, so I would test before committing." Follow-up: "How do you raise confidence cheaply?" Answer: fake door, concierge test or a short live test.

**Traps.**
- **Treating the meter as arithmetic.** It is a conversation prompt. **Fix:** write the evidence in the cell.
- **Never testing low-risk items.** Wasted time. **Fix:** match the test to the risk.

::: say
"I would not score confidence on opinion. We have five user calls, which is low to medium evidence, so I would run a two-week test before a full build."
:::

**Go deeper.**
- [Lenny's Podcast, Itamar Gilad, 00:38:22](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2302s): the evidence scale from its author; podcast.
- [Lenny's Podcast, Itamar Gilad, 00:21:36](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=1296s): GIST: goals, ideas, steps, tasks; podcast.
- [Lenny's Podcast, Itamar Gilad, 00:58:48](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3528s): OKRs plugged into an evidence-based board; podcast.

## MoSCoW

**What it is.** Four buckets for what goes into a release: Must, Should, Could and Won't (this time). IIMA frames it as a scope tool for a release or MVP, not a backlog sorter. Dai Clegg, working at Oracle, is credited with it, and the DSDM handbook carries the full account.[^76][^53][^77]

**Use it when.** The date is fixed and scope must flex, or you need a shared language with stakeholders. **Skip it when.** You need a strict rank inside a long backlog.

**How, step by step.**
1. Fix the release date and team capacity first. Work in a level: a requirement can be a Must for the project, a Should for an early increment and a Could for one timebox. Ask "a Must for which release?"[^78]
2. List requirements. Test each Must: if it is missing on launch day, do we still launch? IIMA's rule: one missing Must means the launch fails.[^76] The DSDM owners are stricter: ask what happens if it is not met. If the answer is "cancel the project", it is a Must. If any workaround exists, even a manual one, it is not.[^78]
3. Sort the rest into Should (painful to leave out) and Could (only if time allows).
4. Write the Won't list with a reason each. Won't means not now, not never.[^59][^58]
5. Check capacity. The DSDM guideline: keep Must effort at or below about 60 percent of the total and Could around 20 percent as contingency, with Won'ts left out of the maths. Going over 60 is risky unless estimates are reliable, the approach is well understood, the team is performing and external risk is low.[^78]

**Scales.** Four labels only. IIMC writes "Will-not-have"; IIMA, FMS, DSDM and Aakash write "Won't have (this time)".[^53][^79]

**Mini example (illustrative).** A clinic-booking MVP, 12 person-weeks of capacity.

| Requirement | Bucket | Person-weeks |
|---|---|---|
| Slot picker | Must | 3 |
| UPI payment | Must | 3 |
| SMS confirmation | Must | 1 |
| Reschedule | Should | 2 |
| Doctor ratings | Could | 2 |
| Video consult | Won't | 8 |

Musts total 7 of 12 (58 percent), inside the 60 percent line. Could is 2 of 12 (about 17 percent), close to the 20 percent contingency. Add Should and the load is 9, leaving 3 for slippage. Ratings enter only if Musts finish early.

**What each source adds.**
- **IIMA.** A conference-app MVP: agenda and speaker info Must, in-app Q&A Should, AR navigation Could, a VR tour Won't this year. It works well in Agile release planning and manages stakeholder expectations.[^80][^76]
- **IIMB ConceptBook.** Login is a Must, reset password a Should, single sign-on a Could. The scope view draws in-scope and out-of-scope lines for the timeframe.[^60][^59]
- **IIMC.** Limits: uncertainty about whether Won't items ever get built, and subjectivity in assigning buckets.[^53]
- **ProductPlan.** No objective way to rank inside a bucket. Pair it with a scoring method and agree resource shares per bucket before scoring.[^77]
- **DSDM owners.** If everything looks like a Must, decompose the requirements. Padding estimates to guarantee all three buckets creates false certainty.[^78]

**Where sources disagree.** XLRI says Musts are non-negotiable for the MVP, yet its own MVP list includes Should items, so tags blend priority with fit to scope.[^58][^81] No source gives a date for the origin; leave the year out.

**In the interview.** An ISB hospital-app round asked "prioritise features: what framework would you use", so have a one-line answer ready.[^82][^83] Place MoSCoW when a date is fixed, 60 seconds. Expect: "How do you stop everything becoming a Must?" Answer: cap Musts at capacity and make each sponsor say what leaves.

**Traps.**
- **Gaming.** Every stakeholder lobbies their item into Must until Musts exceed capacity. **Fix:** cap Musts and make each sponsor name what leaves.
- **No Won't list.** Scope creeps back. **Fix:** write it, with reasons, and share it.
- **Used to rank inside a bucket.** **Fix:** pair it with [RICE](#r2-prioritisation-and-delivery-frameworks~rice) or the [Value vs effort grid](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid).

::: say
"Three Musts take 7 of our 12 weeks, under the 60 percent line. Reschedule is a Should. Video is a Won't this release, and I would write down why so it does not creep back."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.35-36: definition, the Must test and a conference-app split; casebook pages.
- IIMB One Stop ConceptBook, p.32: Must, Should, Could with a login example; casebook page.
- XLRI Prometheus PM Casebook 2025, p.222: table with a short student-app example; casebook page.
- [agilebusiness.org](https://agilebusiness.org/dsdm-project-framework/moscow-prioririsation.html): the DSDM owners on tests, levels and the 60/20 guideline; article.
- [productplan.com](https://productplan.com/glossary/moscow-prioritization): origin, drawbacks and what to pair it with; glossary page.

## Kano

**What it is.** A way to classify features by how they move satisfaction, not by how much they are worth. Dr Noriaki Kano described it in 1984, per ProductPlan. IIMA's purpose line: shift the question from "what should we build" to "how will this feature change satisfaction".[^84][^85]

**Use it when.** Someone says "users will love this" and you want to know if it is a delighter or a basic they already assume. **Skip it when.** You need a ranked list with a cut-off, or a sprint backlog. XLRI files Kano under long-term vision and differentiation.[^40]

**Categories.** The books name the same ideas differently.

| Idea | IIMA, FMS, the IIMB ConceptBook | IIMC | XLRI | Survey tools |
|---|---|---|---|---|
| Missing causes anger, present earns no praise | Basic or Must-be; the IIMB ConceptBook: Expected | Basic or Threshold | Must-have | Must-be |
| More is better, in proportion | Performance; the IIMB ConceptBook: Normal | Performance | Performance | One-dimensional |
| Unexpected, absence hurts nobody | Delighter; FMS: Attractive; the IIMB ConceptBook: Exciting | Excitement | Delighter | Attractive |
| No effect | Indifferent | Indifferent | Indifferent | Indifferent |
| Fifth and sixth | none | Dissatisfaction | Reverse (more annoys, such as too many push notifications) | Reverse, Questionable |

IIMA ProdMan PrepBook 2025-26, p.32; FMS ProdSoc Product Casebook 2025-26, p.62-63; IIMB One Stop ConceptBook, p.31-32; IIMC PM Casebook 2023-24, p.10; XLRI Prometheus PM Casebook 2025, p.221; [kanosurveys.com](https://kanosurveys.com/glossary)

**How, step by step.**
1. The team lists and categorises 5 to 8 candidate features by discussion. Then validate with users through surveys and interviews.[^7]
2. For each feature ask two questions: how do you feel if it is present (functional) and if it is absent (dysfunctional). One vendor doc offers five answers: I like it, I expect it, I am neutral, I can tolerate it, I dislike it. Look the pair up in an evaluation table to get the category.[^86][^87]
3. Take the most common category per feature (discrete), or convert answers to scores and average (continuous). A high share of "Questionable" answers means the wording or attention is the problem.[^86]
4. Meet the must-haves first, add performance features to match rivals, then add a delighter.[^58]

**Formula.** Better = (A + O) / (A + O + M + I), from 0 to +1. Worse = minus (O + M) / (A + O + M + I), from -1 to 0. A, O, M, I are respondent counts for Attractive, One-dimensional, Must-be, Indifferent. Near +1 on Better signals delight potential, near -1 on Worse a non-negotiable basic. One vendor doc is the only fetched source for these, so check a standard Kano text before you quote them.[^87]

**Mini example (illustrative).** 100 users of a telemedicine app in Tier 2 towns.

| Feature | Basic | Performance | Delighter | Indifferent |
|---|---|---|---|---|
| Hindi interface | 55 | 20 | 10 | 15 |
| Faster doctor join | 15 | 60 | 15 | 10 |
| Prescription on WhatsApp | 10 | 15 | 60 | 15 |
| Doctor ratings | 10 | 15 | 15 | 60 |

Hindi is a must-be: Better = (10 + 20) / 100 = 0.30, Worse = -(20 + 55) / 100 = -0.75. Fix it before polishing anything. Prescription on WhatsApp is the delighter: Better 0.75, Worse -0.25. Ratings are indifferent for these users, so skip them.

**What each source adds.**
- **IIMA.** Hotel examples: a clean bed is a must-have, faster Wi-Fi is performance, a free welcome gift is a delighter. It keeps satisfaction in view as well as business metrics.[^85][^88]
- **IIMB ConceptBook.** The chart runs from Frustrated to Delighted against implementation from None to Best. Its PRD guide warns against force-fitting Kano or MoSCoW.[^89][^90]
- **Paul Adams (Intercom).** A plain two-force version: differentiation attracts, table stakes are the entry ticket. Use it to audit a roadmap. Intercom over-invested in differentiation until customers could not buy for lack of a basic report.[^91][^92]
- **Jared Spool and the University of Edinburgh web team.** Delight decays: yesterday's delighter becomes tomorrow's must-have.[^93][^94]
- **Gibson Biddle.** His DHM strategy (delight customers in hard-to-copy, margin-enhancing ways) asks you to pick how to delight, then whether rivals can copy it. The link to Kano delighters is my reading, not his.[^95]

**Where sources disagree.** Category count and names (table). Terry Grapentine's critique is the honest caveat: in one banking study a feature was "attractive" 59 percent of the time under present/not-present wording and 22 percent under high/low performance wording. He argues for conjoint or qualitative work.[^96]

**In the interview.** The interviewer checks that you separate "expected" from "exciting". Use it when asked how to choose between a basic fix and a shiny feature, 60 seconds. Expect: "How would you know a feature is a delighter?" Answer: ask users the present and absent questions, or look at what they ask for unprompted versus complain about when it breaks.

**Traps.**
- **Gaming.** Leading wording ("wouldn't you love...") or asking only your keenest users turns indifferent features into delighters. **Fix:** neutral wording and a sample that includes non-users.
- **Categories decay.** **Fix:** re-survey yearly.[^97][^25]
- **No cost view.** Kano ignores effort. **Fix:** feed the categories into the [Value vs effort grid](#r2-prioritisation-and-delivery-frameworks~value-vs-effort-grid).

::: say
"Hindi is a basic for this audience, so nobody will thank us for it but everyone will notice it missing. WhatsApp prescriptions are the delighter I would add after that."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.32-34: categories, examples and decay; casebook pages.
- IIMC PM Casebook 2023-24, p.10-11: types, process and criticisms; casebook pages.
- XLRI Prometheus PM Casebook 2025, p.221: five-row table with examples; casebook page.
- [kanosurveys.com](https://kanosurveys.com/glossary): every category, discrete versus continuous analysis, coefficients; glossary.
- [blogs.ed.ac.uk](https://blogs.ed.ac.uk/website-communications/kano-model-features-value): a team applying Kano to a real roadmap (Dec 2016); article.
- [quirks.com](https://quirks.com/articles/why-the-kano-model-wears-no-clothes): the strongest published critique; article.
- [Lenny's Podcast, Paul Adams, 00:54:54](https://www.youtube.com/watch?v=R-Geamq9xc0&t=3294s): differentiation versus table stakes; podcast.

## Weighted scoring

**What it is.** You choose criteria, give each a weight that sums to 100 percent, score every option on every criterion, multiply and add. IIMC describes it as a weighted scorecard and notes the Six Sigma prioritisation matrix as a variant. Also called a decision matrix.[^57]

**Use it when.** Several criteria matter and a group must agree on them. **Skip it when.** One criterion dominates, or you cannot defend the weights.

**How, step by step.**
1. List options without ranking them.
2. State the criteria and ask the interviewer if anything is missing before you score. Do the qualitative criteria first and the numeric estimate last.[^98][^99]
3. Assign weights that sum to 100 percent, tied to the company goal. State them before scoring. IIMC's example criteria: cost, risk, time, quality, ROI, with ROI 30 and cost and effort 20 each.[^57][^100]
4. Score each option 1 to 5 (or 1 to 10) per criterion.
5. Multiply score by weight, sum per option. Optionally set a cut-off below which options drop.[^101]
6. Flip test: change one weight and see if the winner holds.

**Formula.** Weighted score = sum of (weight x score). Check that weights sum to 100.

**Mini example (illustrative).** A pharmacy app. Weights: revenue 40, retention 30, ease 30.

| Option | Rev | Ret | Ease | Score |
|---|---|---|---|---|
| Refill reminders | 3 | 5 | 4 | 3.9 |
| Loyalty points | 3 | 3 | 5 | 3.6 |
| Lab test add-on | 5 | 2 | 2 | 3.2 |
| Generic-substitute tips | 2 | 4 | 3 | 2.9 |
| Pharmacist chat | 2 | 4 | 2 | 2.6 |

Shift weights to revenue 60, retention 10, ease 30 and the lab add-on wins with 3.8, ahead of loyalty (3.6) and reminders (3.5).

**What each source adds.**
- **Decode and Conquer.** Lin's table has stories as rows and revenue, customer satisfaction and ease as columns, each graded. The grades are subjective and still better than none, because they force you to say what matters. The real arbiter is an A/B test.[^102]
- **GPM.** The Google acquisition answer weights six criteria at 30, 25, 15, 10, 10 and 10 percent (they sum to 100, top weight strategic fit). Totals came out close (8.3, 8.3, 8.25, 7.75) and the tie was broken by judgment, not more decimals.[^100]
- **IIMA.** A light variant: rate each option High, Medium or Low on revenue impact, cost impact and business risk with a one-line evaluation. See [Option evaluation on revenue cost risk](#r2-prioritisation-and-delivery-frameworks~option-evaluation-on-revenue-cost-risk).[^103][^104]
- **XLRI.** Two alternatives that need no weights: add each option's ranks across criteria (every criterion counts equally), or tier features into P1, P2, P3.[^105][^106]
- **FMS.** A weighted average is acceptable inside CIRCLES prioritisation.[^107]
- **Gibson Biddle.** The weights are an alignment problem. Two executives ranked growth, engagement and monetisation in opposite orders, and the team had to agree the order before talking about features.[^108][^109]
- **Aakash Gupta.** Five to seven criteria with weights totalling 100 percent, scored on one scale such as 1 to 5.[^13]

**Where sources disagree.** Number of criteria: this shelf says 3 to 5, Aakash 5 to 7, ProdPad leaves it open. Scale 1 to 5 or 1 to 10, both fine if consistent.

**In the interview.** The interviewer checks that you ask before you score. Write three criteria on the board and confirm them, 2 minutes. Expect: "What if I weigh revenue higher?" Answer: show the flip test.[^98]

**Traps.**
- **Gaming.** The weights are the real decision, so whoever sets them chooses the winner. **Fix:** agree weights before scoring any option, and show the flip test.
- **Criteria overlap.** Revenue and retention double-count. **Fix:** keep criteria independent.
- **False precision.** Fixed weights stale as the market moves. **Fix:** revisit weights each quarter.[^101]

::: say
"Before scoring I would confirm the criteria and weights with you. Reminders win under these weights, and the lab add-on only wins if revenue carries 60 percent."
:::

**Go deeper.**
- IIMC PM Casebook 2023-24, p.13: four steps with the weighted matrix; casebook page.
- Decode and Conquer, Lewis C. Lin, p.25-27: the prioritisation table and how Lin defends it; book pages.
- Decode and Conquer, Lewis C. Lin, p.154-159: criteria-first scorecard in an assortment decision; book pages.
- Google PM Strategy Q&A Series, Ashish Gayakwar, q.7: a six-criterion weighted scorecard; worked example.
- [prodpad.com](https://prodpad.com/glossary/weighted-scoring): steps, formula and pitfalls on one page; glossary.
- [Lenny's Podcast, Gibson Biddle, 00:44:15](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product): weights as a leadership alignment problem; podcast.

## Opportunity scoring

**What it is.** A survey method from Tony Ulwick's outcome-driven innovation. Customers rate how important an outcome is and how satisfied they are with it today. Outcomes that matter and are poorly served score highest. It judges what customers are trying to achieve, not how they think the product should do it.[^110][^111]

**Use it when.** You can survey 30 or more users and have a list of outcomes. **Skip it when.** You cannot reach users, or the product has none yet.

**How, step by step.**
1. Write outcomes in the customer's words as metrics they use to judge success. Verb, object, context. Never a feature.[^111][^112]
2. Survey importance and satisfaction with the same questions every time.[^113]
3. Average each per outcome, then compute the score.
4. Read the quadrants. High importance with low satisfaction is the gap to close. Low importance with high satisfaction is over-served, a candidate for cost reduction. High-high is table stakes, low-low is irrelevant.[^112][^111]

**Formula.** Opportunity = Importance + max(Importance minus Satisfaction, 0). IIMC says this gives importance double weight, so a well-served but unimportant outcome stays low.[^110] Strategyn's market-opportunity page uses the floor. Its "quantify" page and Aakash write it without the floor, so a satisfied outcome subtracts. Say which you use.[^114][^115]

| Source | Scale |
|---|---|
| Strategyn | top-two-box percentages: share rating the outcome very or extremely important (or satisfied); example 81 percent important, 30 percent satisfied. Sample of 180 to 3,000 respondents. |
| ProdPad, Productboard | 1 to 10 averages. Check: 7 and 4 gives 10; 9 and 4 gives 14. |
| Productboard bands (vendor, not Ulwick) | 15 and above major; 12 to 14 significant; 9 to 11 moderate; below 9 low |

[strategyn.com](https://strategyn.com/quantify-your-customers-unmet-needs); [strategyn.com](https://strategyn.com/outcome-driven-innovation-process); [prodpad.com](https://prodpad.com/glossary/opportunity-scoring); [productboard.com](https://productboard.com/product-management-prompts-library/opportunity-scoring-framework)

**Mini example (illustrative).** Users of a bill-pay app.

| Outcome | Importance | Satisfaction | Score |
|---|---|---|---|
| Know my bill is paid before the due date | 9 | 4 | 14 |
| Get reminders in my language | 7 | 3 | 11 |
| Pay with one tap | 8 | 8 | 8 |
| Download proof for tax filing | 6 | 5 | 7 |
| Earn rewards | 4 | 6 | 4 |

Rewards: importance minus satisfaction is negative, so the floor of zero applies and the score is 4.

**What each source adds.**
- **IIMC.** Outside product the same idea is called gap analysis. Ordinary gap analysis weights importance and satisfaction equally.[^110]
- **IIMB ConceptBook and IIMA.** Neither teaches it. The nearest idea is ranking pain points by depth and frequency, or by impact, build resources and complexity.[^116][^117]
- **Vijay (Mixpanel).** A data-first cousin: customer-reported gaps ranked by revenue at risk (churn reasons grouped and sorted by ARR), then the top ten built into the roadmap.[^118]
- **ProdPad.** Pitfalls: bias and thin data, a pull toward incremental changes, and the time cost of surveys.[^113]

**Where sources disagree.** Floor or no floor, and 1 to 10 averages versus percentages. A PM-tool guide asks for 30 or more users to validate top scores, Strategyn for hundreds. State the sample you would realistically get.

**In the interview.** Rarely asked by name. Use it as the way to say "I would rank the unmet needs by importance and how badly they are served today", 45 seconds. Expect: "What if users say everything is important?" Answer: compare stated importance with behaviour data.

**Traps.**
- **Gaming.** Stated importance is inflated and respondents rate what they think you want. **Fix:** frame as "when you do X, how important is Y", and compare with behaviour data.
- **Existing users only.** People who left or never joined are missing. **Fix:** include them.
- **Outcomes written as solutions.** **Fix:** rewrite each as what the customer is trying to get done.

::: say
"The biggest gap is knowing a bill was paid before it is due. Importance 9, satisfaction 4. That outranks one-tap pay, which is important but already good."
:::

**Go deeper.**
- IIMC PM Casebook 2023-24, p.14: the whole method on one page; casebook page.
- [strategyn.com](https://strategyn.com/outcome-driven-innovation/market-opportunity): the originator's definition; article.
- [strategyn.com](https://strategyn.com/quantify-your-customers-unmet-needs): how importance and satisfaction are measured and read; article.
- [prodpad.com](https://prodpad.com/glossary/opportunity-scoring): a PM-friendly run guide with pitfalls; glossary.
- [Lenny's Podcast, Vijay, 00:08:52](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=532s): ranking customer gaps by revenue at risk; podcast.

## Cost of delay and WSJF

**What it is.** Cost of delay is what you lose for every week a piece of work ships later. WSJF, weighted shortest job first, divides that by how long the job takes, so valuable short jobs go first. SAFe defines WSJF as relative cost of delay over relative job duration and credits Don Reinertsen with the line that if you quantify only one thing, quantify cost of delay.[^119] The IIMB ConceptBook's only hook is that a Must is the most time-sensitive item.[^60]

**Use it when.** Time itself matters: a festival, a regulation, a competitor launch. **Skip it when.** You cannot estimate loss in money or a stand-in for it.

**How, step by step.**
1. For each job, estimate the loss per week of delay in rupees. Quantify outcomes, not outputs, and estimate your share of the outcome.[^120]
2. Estimate duration in weeks. Rough T-shirt sizes are fine.
3. Divide. Sort high to low.
4. Mark hard deadlines separately. For a fixed date the cost is near zero until the latest start date, which is the deadline minus lead time.[^121]
5. Sequence by dependency first, then WSJF. Ignoring queue time and starting many projects at once are the costliest ways to sequence.[^120]

**Formula.** WSJF = cost of delay / job duration. SAFe builds cost of delay from three relative scores: user and business value, time criticality, and risk reduction or opportunity enablement. Its sizing steps sit behind a login, so any "Fibonacci points" detail is outside what I checked.[^119] Atlassian's one-liner is ROI per unit time divided by implementation time.[^12]

**Urgency profiles.** Black Swan Farming names four: short life-cycle with a peak hurt by delay (fashion); long life-cycle with a peak hurt by delay (first-mover and network effects); long life-cycle with the peak unaffected (internal automation, easiest to compute); and an external deadline.[^121]

**Mini example (illustrative).** Cost of delay in Rs lakh per week.

| Job | Cost of delay | Weeks | WSJF |
|---|---|---|---|
| Fix refund bug | 5 | 1 | 5.0 |
| Festival offer engine | 12 | 4 | 3.0 |
| KYC rule change | 8 | 6 | 1.3 |
| Loyalty revamp | 3 | 5 | 0.6 |
| Analytics dashboard | 1 | 3 | 0.3 |

The small refund fix goes first even though the festival engine loses more per week. The KYC rule has a regulator date in week 10 and takes 6 weeks, so its latest start is week 4, whatever its score.

**What each source adds.**
- **Charles Lambdin.** Cost of delay is the change in lifecycle profit if work ships late. Pitfalls: running at full utilisation, treating delivery as value, waiting for exact numbers when ranges will do.[^120]
- **Gaurav Misra.** The same idea from the other side: each piece of debt costs 1 to 2 percent of daily time. See [Tech debt](#r2-prioritisation-and-delivery-frameworks~tech-debt).[^122]
- **IIMA and XLRI.** Neither teaches it. IIMA says revisit priorities about every quarter, and XLRI starts prioritisation from goal and constraints, including timeline.[^4][^40]

**Where sources disagree.** SAFe builds the numerator from three relative scores, Lambdin and Black Swan Farming work in money per week, Atlassian frames it as ROI over time. None of the fetched pages uses the label "CD3", so skip it.

**In the interview.** Rare by name. Use it when a date matters: "I would rank by loss per week of delay divided by weeks of work, with dated items handled separately", 60 seconds. Expect: "What if you cannot put a number on delay?" Answer: use ranges or a proxy such as orders lost per day.

**Traps.**
- **Gaming.** Every sponsor calls their job urgent and invents a large number. **Fix:** make finance or data own the estimate, and use ranges.
- **Linear assumption.** A missed deadline costs a cliff. **Fix:** model the cliff for dated items.
- **Ignoring dependencies.** **Fix:** sequence by dependency, then WSJF.

::: say
"The refund bug loses Rs 5 lakh a week and takes one week, so it goes first. The festival engine is bigger, but per week of work it ranks second."
:::

**Go deeper.**
- [framework.scaledagile.com](https://framework.scaledagile.com/wsjf): SAFe's definition and the Reinertsen principle; article.
- [blackswanfarming.com](https://blackswanfarming.com/urgency-profiles): four urgency profiles with worked numbers; article.
- [thelaterallens.substack.com](https://thelaterallens.substack.com/p/what-is-cost-of-delay): cost of delay in plain language, with a sequencing example; article.
- [blackswanfarming.com](https://blackswanfarming.com/workshop-quantifying-the-cost-of-delay): how to estimate it in a pair exercise; workshop page.

## Eisenhower matrix

**What it is.** A two-by-two on urgency and importance for your own time: do now, schedule, delegate, drop. In a 1954 speech Dwight Eisenhower quoted a university president on urgent things not being important and important things never urgent. Stephen Covey turned it into the four-quadrant tool. The source for this is a secondary retelling, not the speech.[^123] The IIMB ConceptBook lists it with the prioritisation frameworks, and FMS mentions an urgency-versus-importance matrix for ranking customer needs.[^124][^125]

**Use it when.** Your week is overfull and you need to protect deep work. **Skip it when.** You are ranking features for a roadmap, where value and effort fit better.

**How, step by step.**
1. Track a few days of tasks first, then list everything on your plate.
2. Mark each item urgent (a dated consequence this week) and important (moves your goal). Sort by your own goals, not other people's urgency.
3. Urgent and important: act now. Important only: schedule it, this is Covey's quadrant of quality (planning, skills, relationships). Urgent only: delegate or limit. Neither: eliminate.
4. Protect a daily block for the important-not-urgent box.[^123]

**Mini example (illustrative).** A PM's Monday.

| Task | Urgent | Important | Action |
|---|---|---|---|
| Fix wrong price shown to 2,000 users | Yes | Yes | Do now (2 h) |
| Write Q3 retention hypothesis | No | Yes | Book Wednesday (4 h) |
| Reply to vendor pricing email | Yes | No | Delegate to ops (0.5 h) |
| Reformat last week's deck | No | No | Drop |
| Agree sprint scope with engineering | Yes | Yes | Do today (1 h) |

**What each source adds.**
- **Doist.** The mere-urgency effect: people take tasks with deadlines even when worth less, busier people more so. Other pitfalls: Q1 overload, habitual Q4, blurry categories.[^123]
- **Shreyas Doshi.** A better partner for a PM's week is [LNO framework](#r2-prioritisation-and-delivery-frameworks~lno-framework), which sorts by return on effort and treats urgency as a trap. Use Eisenhower to triage the day, LNO to choose what deserves excellence.[^126]
- **Kevin Weil and Shreyas Doshi (Live).** Both quote "plans are useless, planning is helpful", attributed to Eisenhower with some doubt.[^127][^128]

**Traps.**
- **Gaming.** Everything gets marked urgent and important, usually by the loudest requester. **Fix:** define urgent as a dated consequence within the week.
- **Urgency addiction.** The important-not-urgent box never gets time. **Fix:** put it in the calendar first.
- **Wrong tool for the backlog.** **Fix:** use [RICE](#r2-prioritisation-and-delivery-frameworks~rice) for features.

::: say
"I split my week by urgency and importance. The pricing bug is today, the retention hypothesis gets a protected block on Wednesday, and I hand the vendor reply to ops."
:::

**Go deeper.**
- [doist.com](https://doist.com/blog/eisenhower-matrix): origin, quadrants and behavioural pitfalls; article.
- [news.aakashg.com](https://news.aakashg.com/p/lno-framework-for-product-managers): the PM version of time triage, naming Eisenhower as a related model; article.
- FMS ProdSoc Product Casebook 2025-26, p.56: where an urgency-importance matrix appears in CIRCLES; casebook page.

## Pareto

**What it is.** The idea that a small share of causes produces most of the effect, often put as 80/20. Use it to find the few problems that explain most complaints, defects or drop-off. J. M. Juran admitted in a 1974 paper that he attached Pareto's name to the pattern as shorthand, since Pareto studied unequal wealth, not defects. So "80/20" is a convenient label and the cut can be 70 or 90.[^129]

**Use it when.** You face a long list of issues and need the vital few, such as support tickets or crash causes. **Skip it when.** The data is thin, or severity varies wildly (one rare issue may matter most).

**How, step by step.**
1. Choose categories, the measure (frequency, quantity, cost or time) and the period. Say all three aloud, since the result depends on them.[^130]
2. Count by category and sort high to low, grouping small ones as "other".
3. Compute the cumulative share: top k categories divided by the total.
4. Cut near 80 percent and work on those first. Then use RCA to find why.

**Mini example (illustrative).** 1,000 support tickets at a food delivery app in a month.

| Cause | Tickets | Cumulative |
|---|---|---|
| Refund delayed | 410 | 41% |
| Wrong item | 230 | 64% |
| Rider late | 140 | 78% |
| App crash | 90 | 87% |
| Coupon failed | 70 | 94% |
| Other | 60 | 100% |

Three causes explain 78 percent. Weight by cost: if a refund ticket costs Rs 40 to handle and a crash ticket costs Rs 600 in lost orders, refunds are 410 x 40 = Rs 16,400 and crashes 90 x 600 = Rs 54,000. The count says refunds, the rupees say crashes. ASQ names weighted Pareto charts as the fix.[^130]

**What each source adds.**
- **IIMA.** Before hunting a cause, isolate the blast radius by time, geography and user segment (new versus existing, Android versus iOS). The cut that concentrates the problem is the Pareto step.[^131]
- **IIMB ConceptBook and XLRI.** The nearest ideas: an RCA drill with 5 Whys or a fishbone, and cutting pain points to the few High-impact ones.[^132][^133]
- **Melissa Tan.** Acquisition channels follow a Pareto pattern: usually one or two bring about 80 percent of sign-ups.[^134]
- **Vijay (Mixpanel).** Churn reasons sorted by ARR gave a short list that explained most lost revenue.[^118]

**Traps.**
- **Gaming.** Categories are drawn so one bucket looks large and the pitch lands. **Fix:** fix the taxonomy before counting.
- **Counting is not cost.** **Fix:** weight by rupees, minutes or lost users.
- **Not always 80/20.** **Fix:** read the actual curve.

::: say
"Three causes explain 78 percent of tickets. I would start with refund delays, then weight by cost to be sure the biggest count is also the biggest loss."
:::

**Go deeper.**
- [asq.org](https://asq.org/quality-resources/pareto): construction, uses and weighted variants; article.
- [juran.com](https://juran.com/wp-content/uploads/2021/03/The-Non-Pareto-Principle-1974.pdf): the originator's correction (1974); paper.
- IIMA ProdMan PrepBook 2025-26, p.215: the RCA frame with the blast-radius cut; casebook page.
- [Lenny's Podcast, Melissa Tan, 00:59:50](https://www.youtube.com/watch?v=DoEfXj1b_ko&t=3590s): Pareto applied to channel mix; podcast.

## LNO framework

**What it is.** Shreyas Doshi's split of your tasks by return on effort. Leverage (L) tasks return 10x or 100x the effort. Neutral (N) tasks return about what you put in. Overhead (O) tasks return less.[^126]

**Use it when.** You are asked how you spend your own time, or you feel busy and unsure why nothing moves. **Skip it when.** You are ranking features for the roadmap.

**How, step by step.**
1. List your tasks for the week. Tag each L, N or O. The same activity changes class by context: filing a bug or sending meeting notes can be any of the three.[^135]
2. Give L tasks your best energy and perfectionism. Aakash and Courtland Halbrook put the targets as an A+ on L, roughly C+ or B- on N, and minimum quality on O.[^136]
3. Pay for it with less time on N and O, not longer hours. His overhead example is polishing an expense report.[^137]
4. Architect O away over time: automate, delegate or standardise.
5. Be honest about L. PMs usually know their L tasks, and they are the ones they avoid because the stakes feel high.[^138]

**Mini example (illustrative).** A PM at a payments app.

| Task | Class | Target quality |
|---|---|---|
| Strategy and PRD for autopay mandates | L | A+ |
| Weekly sprint grooming | N | good enough |
| Reformatting the status deck | O | minimum, then template it |
| Ticket conversion from meeting notes | O | minimum, ask a bot or coordinator |

**What each source adds.**
- **Aakash Gupta.** Leverage work runs from vision and strategy first, then scoping and backlog, with detailed execution last. Pitfalls: perfectionism on neutral work, peer pressure to over-invest in overhead, burnout from too much overhead.[^136]
- **Snigdha Gupta (secondary summary).** A second Doshi lens plots work by leverage and replaceability: high leverage that only you can do gets 70 percent or more of your time.[^139]

**Where sources disagree.** Eisenhower sorts by urgency and importance, LNO by return on effort. They answer different questions. See [Eisenhower matrix](#r2-prioritisation-and-delivery-frameworks~eisenhower-matrix).

**In the interview.** Asked "how do you prioritise your own time", give the three classes with one real example each, 45 seconds. Expect: "Does that mean you skip neutral work?" Answer: no, I do it fast and well enough, and I stop polishing it.

**Traps.**
- **Treating all three alike.** Most ambitious people do. **Fix:** assign quality targets by class.
- **Calling everything L.** **Fix:** ask which task would change the quarter if done superbly.

::: say
"The autopay strategy doc is my leverage work, so it gets my best hours. Sprint grooming is neutral and the status deck is overhead, so I template it."
:::

**Go deeper.**
- [Lenny's Podcast, Shreyas Doshi, 00:35:56](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi): LNO from the person who named it; podcast.
- [news.aakashg.com](https://news.aakashg.com/p/lno-framework-for-product-managers): the PM-focused write-up, free to read (1 Feb 2022); article.
- [lennysnewsletter.com](https://lennysnewsletter.com/p/shreyas-doshi-live): Lenny and Friends Summit session linking LNO and the three levels (show notes only); podcast page.

## Opportunity cost vs ROI

**What it is.** Shreyas Doshi's argument for people in senior, high-impact roles: stop doing work that merely has positive ROI, and minimise opportunity cost. Opportunity cost is the value of the best option minus the value of the option you chose.[^140]

**Use it when.** You have many positive-ROI items and a few ambiguous big ones. **Skip it when.** You are in a junior role with defined tasks.

**How, step by step.**
1. Recognise the pull. Hundreds of tasks in a PM role show positive ROI, since value created exceeds the value of your time.[^141]
2. See why ROI misleads. ROI is value created minus the cost of your time, divided by the cost of your time. Time sits in the denominator, so you drift to short tasks and fill the plate with quick wins.[^142]
3. Ask "is this the best use of my time", not "is this a good use".[^143]
4. Do not try to quantify opportunity cost. Give teams permission to chase the big ambiguous bets, and set a rough time split when planning.[^144]

**Mini example (illustrative).** A Tier 2 telehealth team has five sure features with small to medium impact, each clearly positive ROI, and two ambiguous ideas: partner-clinic booking and an offline mode. All five sure items are justified on ROI. Doshi's point is that one ambiguous item might change the trajectory but needs more work to flesh out, so the team keeps ignoring it.[^145] A guided split fixes it: for example 60 percent incrementals, 30 percent one or two big initiatives, 10 percent stability.[^146]

**What each source adds.**
- **Satyajit Rout (secondary).** Paraphrasing the original tweet: ROI favours visible, easy wins that feel like progress. Watch for "what you see is all there is" bias, where you compare only the options in front of you.[^147]
- **Vijay (Mixpanel).** Balanced slates that keep innovative work alongside incremental and debt work.[^43]

**Where sources disagree.** Doshi favours a high bar and big opportunities. Vijay wants a balanced slate that includes small and debt work. See [Balanced roadmap buckets](#r2-prioritisation-and-delivery-frameworks~balanced-roadmap-buckets).

**In the interview.** When asked "why not just take the highest ROI", say it and name the bias, 45 seconds. Expect: "How would you protect big bets?" Answer: reserve a share of capacity for them up front.

**Traps.**
- **Quick-win drift.** The plate fills with small wins. **Fix:** reserve a share for big bets.
- **Trying to put a number on it.** **Fix:** use it as a prompt, not a column.

::: say
"Each of these five is positive ROI. The question is whether it is the best use of the quarter, and I think the offline mode is the one we keep skipping."
:::

**Go deeper.**
- [Lenny's Podcast, Shreyas Doshi, 01:02:47](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi): the full argument from the source; podcast.
- [satyajitrout.substack.com](https://satyajitrout.substack.com/p/the-less-common-way-to-decide-looking): short explainer of the tweet; article (secondary).
- [lennysnewsletter.com](https://lennysnewsletter.com/p/episode-3-shreyas-doshi): show notes listing opportunity cost and ROI among the takeaways; podcast page.

## Three levels of product work

**What it is.** Shreyas Doshi's three levels of any product job: impact (the value created), execution (getting things done) and optics (making the impact and the execution visible).[^148][^149]

**Use it when.** A review goes badly although every point was reasonable, or you prepare for a leadership conversation. **Skip it when.** You need a ranking method.

**How, step by step.**
1. Before a review, name the level the other person thinks at. A CEO asks about customer impact while a PM defends execution trade-offs, and the review fails even if the trade-offs are sound.[^148][^150]
2. Frame your points at that level. Executives think mostly at impact, so state execution metrics as impact.[^139]
3. Do enough optics. A status update is necessary. It becomes toxic when the organisation rewards optics as the goal.[^151][^152]
4. When something looks like an execution problem, check whether it is really strategy, interpersonal or culture.[^153]

**Mini example (illustrative).** A PM reports to the head of a ride app: "We shipped scheduled rides in six weeks with zero P0 bugs." That is execution. At impact level: "Scheduled rides now account for 6 percent of airport trips and those riders cancel 40 percent less." The head of product hears impact, and the optics step is a one-line update to the weekly note.

**What each source adds.**
- **Doshi.** Conflicts are often two people at different levels, not a disagreement on facts. Which level an organisation rewards shapes how the whole organisation functions.[^154]
- **Stakeholder angle.** Add this question to the [Stakeholder map](#r2-prioritisation-and-delivery-frameworks~stakeholder-map): at which level does each person reason?

**In the interview.** Useful in behavioural answers on influence: "I realised the VP cared about impact and I was explaining execution, so I changed the first sentence." Place it in a conflict story, 30 seconds.

**Traps.**
- **Mistaking optics for impact.** **Fix:** say what changed for users first.
- **Ignoring optics entirely.** **Fix:** send a short regular update.

::: say
"I was defending execution to someone who cared about impact. I restated the outcome first, and the review turned into a decision."
:::

**Go deeper.**
- [Lenny's Podcast, Shreyas Doshi, 00:46:12](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi): the three levels explained with examples; podcast.
- [yourtechdiary.substack.com](https://yourtechdiary.substack.com/p/what-product-leaders-eventually-learn): summary of a Doshi session (8 May 2025; secondary); article.

## OKRs

**What it is.** Objectives and Key Results: a goal in words (the objective) paired with a few measurable results that show you got there. Andy Grove built it at Intel from Peter Drucker's Management by Objectives, moved it to quarterly cycles and separated it from pay. John Doerr presented it to Google's founders in 1999.[^155] IIMA explains it with a drive from Mumbai to Goa: arrive before 8 PM, keep fuel under Rs 5,000, earn a 5-star passenger rating. So a key result can be experience quality as well as time or cost.[^156]

**Use it when.** A team needs a shared quarterly direction. FMS lists OKRs among the tools a company adds as it scales.[^157] **Skip it when.** The team is three people with one clear goal, or there is no strategy yet (see Wodtke below).

**How to write one.**
1. Objective: qualitative, inspiring, finishable in a quarter. Not a number.
2. Key results: outcomes with a baseline and a target, so anyone can say whether it was hit. A key result is a metric that moves if you succeed. A project is one way to move it.[^158]
3. Test each KR with three questions: what will change if it works, which numbers will move, and can we change the tactic if the number stalls? If you cannot change the tactic, it is a project.[^158]
4. Keep OKRs off pay and set targets you have roughly a 50 percent chance of hitting.[^159]
5. Grade at quarter end, 0.0 to 1.0. See [Committed vs aspirational OKRs](#r2-prioritisation-and-delivery-frameworks~committed-vs-aspirational-okrs) for what a good grade means.

**Counts differ by source.**

| Source | Objectives | Key results |
|---|---|---|
| Google re:Work | 3 to 5 per team | about 3 each |
| OKR site (Doerr) | one | 3 to 5 |
| Aakash, Product Compass | one per team per quarter | 2 or 3 |
| Itamar Gilad | 1 or 2 | at most 4 |

[rework.withgoogle.com](https://rework.withgoogle.com/en/guides/set-goals-with-okrs); [whatmatters.com](https://whatmatters.com/resources/google-okr-playbook); [aakashg.com](https://aakashg.com/okr-vs-kpi); [Lenny's Podcast, Itamar Gilad, 00:58:48](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3528s)

**Formula.** KR grade = (actual minus start) / (target minus start), capped at 1.0.

**Mini example (illustrative).** Objective: make the first medicine order effortless for Tier 2 users.

| Key result | Start | Target | Actual | Grade |
|---|---|---|---|---|
| First-order completion | 42% | 55% | 52% | 0.77 |
| Median minutes to first order | 6 | 4 | 4.5 | 0.75 |
| Refund contacts per 100 orders | 9 | 6 | 6.5 | 0.83 |

Average grade 0.78.

**What each source adds.**
- **IIMA.** OKRs are the ambitious goals, KPIs are the few critical dials you must watch, metrics are the wider set that gives context. The PM sets OKRs, tracks KPIs and monitors metrics.[^156]
- **IIMB ConceptBook and XLRI.** A roadmap passes the litmus test if anyone can scan it and see what, why and how it ties to the OKRs. XLRI files OKRs, theme-based and Gantt charts as the three roadmap frameworks, and wants SMART success metrics.[^160][^40][^161]
- **Christina Wodtke.** OKRs are a vitamin, not medicine: they need strategy, empowered teams and psychological safety first. Three KRs that triangulate: a hard number, a squishier quality measure and something with a dollar sign. Weekly check-in: confidence per KR, what you did, what is next, what blocks you.[^162][^163][^164]
- **Matt LeMay.** The cascade trap: stacking goals by level means team goals do not add up. Pick a goal one step from the company number, such as single-product users converted to multi-product.[^165][^166]
- **Marty Cagan.** He has stopped recommending OKRs to most companies. They were designed for firms that already run empowered product teams. Failure causes: feature teams that keep roadmaps and dates, split objectives, and absent leadership.[^167]
- **Shreyas Doshi.** Many "execution" problems are missing strategy. Teams craft OKRs without priorities and then argue over minutiae.[^168]
- **ISB handbook.** In a travel-company design round the interviewer asked why the candidate chose a particular goal after framing "objectives and OKRs". Know why you picked the goal as well as its wording.[^169]

**Where sources disagree.** Counts (table). Grading target: re:Work 0.6 to 0.7, the playbook 1.0 for committed and about 0.7 for aspirational, Wodtke and Product Compass talk of roughly 50 percent confidence. Cagan treats OKRs as outcome objectives that replace feature roadmaps and warns that layering them on an output roadmap changes nothing.[^170]

**In the interview.** The interviewer checks that your key results are outcomes. Place OKRs when asked "how would you set goals for this team", 60 to 90 seconds. Expect: "Is shipping Hindi onboarding a key result?" Answer: no, it is a task. The result is more first orders from Hindi users.

**Traps.**
- **Output as KR.** "Ship Hindi onboarding" is a task. **Fix:** ask "so what changes for users?" and measure that. This is the commonest failure.
- **Cascading the boss's KR down as your objective.** **Fix:** anchor one step from the company number.
- **Gaming.** Sandbagged targets, or KRs tied to bonuses so teams hide misses. **Fix:** keep OKRs off pay.
- **Too many metrics.** Five or more tangle a team; Aakash advises one north star plus a few guardrails and a nod to Goodhart's law.[^171]

::: say
"My key results are outcomes, not launches. The objective is an effortless first order, and I would measure completion, time to order and refund contacts."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.208: the OKR, KPI and metric hierarchy; casebook page.
- [cwodtke.medium.com](https://cwodtke.medium.com/why-key-results-need-to-be-results-7a223e6752b6): the best single page on outcome versus output KRs; article.
- [rework.withgoogle.com](https://rework.withgoogle.com/en/guides/set-goals-with-okrs): step-by-step rollout and grading; guide.
- [cwodtke.medium.com](https://cwodtke.medium.com/you-cant-handle-okrs-5465cf161e81): when not to use OKRs; article.
- [svpg.com](https://svpg.com/the-alternative-to-roadmaps): Cagan on outcome objectives replacing feature roadmaps, with an example; essay.
- [aakashg.com](https://aakashg.com/okr-vs-kpi): OKR versus KPI and how a red KPI triggers an OKR (21 Jan 2026); article.
- [Lenny's Podcast, Christina Wodtke, 00:20:49](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=1249s): writing objectives and KRs, spotting task-KRs; podcast.
- [Lenny's Podcast, Matt LeMay, 00:45:24](https://www.youtube.com/watch?v=ts9ZvlkeWGs&t=2724s): why cascades fail and how to anchor a team goal; podcast.

## Committed vs aspirational OKRs

**What it is.** Google's two kinds of OKR, which settle the "is 0.7 good" question. A committed OKR is something the team agrees to deliver; the expected grade is 1.0, and a miss gets a post-mortem to improve planning. An aspirational OKR exceeds capacity by design; the expected average is about 0.7 and unfinished work carries forward. Mislabelling one as the other is a named trap.[^172]

**Use it when.** You grade OKRs or explain a 0.6 in an interview. **Skip it when.** The team has no OKR process.

**How, step by step.**
1. Label each OKR when you write it, committed or aspirational, so nobody reads a 0.7 as failure or a 1.0 as success.
2. Cross-team projects appear as commitments in each contributor's OKRs. Scoring 1.0 on all key results should guarantee the objective.[^172]
3. Grade at the end of the quarter. Always scoring 1.0 on aspirational work suggests sandbagging. re:Work puts the sweet spot at 0.6 to 0.7 and says OKRs are public and not a performance review.[^173]

**Mini example (illustrative).** A ride-hailing team.

| OKR | Kind | Result | Reading |
|---|---|---|---|
| Checkout p95 under 4 seconds on 4G before the festival sale | Committed | 3.8 s, grade 1.0 | on plan |
| Raise first-ride completion from 61% to 75% | Aspirational | 70%, grade (70 - 61) / (75 - 61) = 0.64 | healthy stretch |
| Checkout p95 under 4 seconds | Committed | 5.0 s, grade 0.4 | miss, needs a post-mortem |

**Where sources disagree.** Christina Wodtke targets about 70 percent as a good result on a stretch goal, though some teams use 0.8. Lane Shackleton, raised by Lenny in that episode, says this only works where missing goals is affordable, as at Google. Wodtke replies that goals that feel uncomfortable but not doomed motivate.[^174][^175][^176]

**Traps.**
- **A committed OKR scored 0.7 and called fine.** **Fix:** committed means 1.0 or an explanation.
- **Every OKR aspirational.** Nothing is dependable. **Fix:** commit the dated, cross-team items.

::: say
"That 0.64 is on an aspirational OKR, so it is a healthy stretch. The checkout target was committed, and a 0.4 there needs a post-mortem."
:::

**Go deeper.**
- [whatmatters.com](https://whatmatters.com/resources/google-okr-playbook): Google's committed versus aspirational scoring; article.
- [rework.withgoogle.com](https://rework.withgoogle.com/en/guides/set-goals-with-okrs): grading and pitfalls; guide.
- [Lenny's Podcast, Christina Wodtke, 00:54:07](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=3247s): the 70 percent debate; podcast.

## RACI and DACI

**What it is.** Two ways to make roles clear. RACI is a task chart: Responsible does the work (a task can have several), Accountable owns the outcome and should not delegate it (one person per task), Consulted gives two-way input, Informed is told. DACI is a decision play: Driver runs the process, Approver makes the call (exactly one), Contributors advise with a voice and no vote, Informed are told afterwards.[^177][^178]

**Use it when.** A cross-team launch keeps stalling on "who decides". **Skip it when.** A small team already knows its roles.

**How, step by step.**
1. Start with DACI to settle who decides, then use RACI to map who does which task.[^177]
2. For a DACI, open a shared document titled with the question. Assign roles. List options with pros, cons and costs. Gather feedback. The Approver decides. Assign owners to open actions. Publish the outcome and the rationale. Run it with 3 to 6 people, about 15 minutes of prep and 60 in the room.[^178]
3. For a RACI, list tasks down the side and people across the top. Mark R, A, C, I. Exactly one A per row. Check for gaps and overlaps afterwards. Too many Rs confuse, too many Cs produce conflicting opinions, too few Is signals poor upward communication.[^177]
4. Walk through each row in a short meeting and get each person to confirm their letters.

**Mini example (illustrative).** An autopay mandate launch.

| Task | PM | Eng lead | Design | Legal | Support |
|---|---|---|---|---|---|
| Define scope | A/R | C | C | C | I |
| Build mandate flow | C | A/R | C | I | I |
| Approve consent text | C | I | C | A | I |
| Train support agents | C | I | I | I | A/R |

Every row has one A. The decision on consent wording belongs to legal.

**What each source adds.**
- **Melissa Tan.** In her DACI, the A is Accountable, the final decision maker, and the confusing role. The decider should be whoever has the most context or is ultimately responsible. Without roles, teams step on each other and nobody knows who decides. Her "flying formation" adds operating cadences to the doc.[^179][^180][^181]
- **Atlassian.** RACI says who is involved but not how the work is done, and it does not track a changing project, so pair it with stand-ups and retros.[^177]
- **Ravi Mehta.** A hiring process with a moderator who circulates feedback and a designated decider is DACI-shaped.[^182]
- **Class (S7).** The human side: bring engineers the problem, involve designers before requirements freeze, tell sales and support early, and bring legal and finance a reason for yes because they default to no.[^23]
- **IIMB ConceptBook and IIMA.** Neither teaches it. The PRD is the document that keeps customer, engineering, design and sales inputs aligned, and IIMA stresses adapting your message to each function.[^90][^183]

**Where sources disagree.** DACI's A is Approver in Atlassian's play and Accountable in Tan's usage. Say which you mean. RACI allows several Rs but one A.

**In the interview.** Use it in stakeholder and conflict questions: "I put one name against each decision", 45 seconds. Expect: "What if the approver and the driver disagree?" Answer: the Approver decides, the Driver records the rationale.

**Traps.**
- **Gaming.** Two As, or an A who sits in the "Consulted" column so nobody can be blamed. **Fix:** exactly one A, named.
- **Everyone consulted.** Decisions slow to a crawl. **Fix:** cap C at two or three per row.
- **Chart without conversation.** **Fix:** walk through each row in ten minutes.

::: say
"I would put one name against each decision. I own scope, engineering owns the build, legal owns the consent text, and I keep consulted to two people a row."
:::

**Go deeper.**
- [atlassian.com](https://atlassian.com/team-playbook/plays/daci): the DACI play with steps and group size; playbook page.
- [atlassian.com](https://atlassian.com/work-management/project-management/raci-chart): RACI build steps, limits and the RAPID, DACI and RACI comparison; guide.
- [Lenny's Podcast, Melissa Tan, 00:54:02](https://www.youtube.com/watch?v=DoEfXj1b_ko&t=3242s): a working DACI and cadence doc from a growth team; podcast.

## RAPID

**What it is.** Bain's decision-role tool: Recommend, Agree, Perform, Input, Decide. One Recommender builds the proposal. Agree is a mandatory sign-off, such as legal, used sparingly. Input brings expertise. One Decider, ideally a single person, makes the call. Perform executes, and is assigned early. Use it for high-value or high-frequency decisions, not every decision.[^184]

**Use it when.** Decisions stall because several groups each hold a veto. **Skip it when.** The decision is small or reversible.

**How, step by step.**
1. Name the decision and the Decider.
2. Name the Recommender, who gathers Input and drafts the proposal.
3. List who has an Agree right, and keep that list short.
4. Name who will Perform, and bring them in early so the plan is workable.
5. Record the call and who was heard.

**How the three models compare.**

| Model | Question it answers | Roles |
|---|---|---|
| RACI | who does which task | Responsible, Accountable, Consulted, Informed |
| DACI | who decides this one thing | Driver, Approver, Contributors, Informed |
| RAPID | who recommends, who may veto, who decides | Recommend, Agree, Perform, Input, Decide |

[atlassian.com](https://atlassian.com/work-management/project-management/raci-chart); [bain.com](https://bain.com/insights/rapid-tool-to-clarify-decision-accountability)

**Mini example (illustrative).** Raising the pay-later limit for new users at a lab-test app. Recommend: PM. Agree: risk and legal, who can block. Input: finance, support, collections. Decide: head of product. Perform: engineering and operations. The PM's one-page recommendation goes to the Decider with the Agree sign-offs already in hand.

**Where sources disagree.** Atlassian places RAPID and DACI as decision models and RACI as a task model. RAPID splits Recommend from Decide, DACI merges the process owner and facilitator into the Driver.

**Traps.**
- **Too many Agrees.** Every group asks for a veto. **Fix:** Agree only where the law or the contract requires it.
- **No named Decider.** **Fix:** ask "who decides" in the first meeting.

::: say
"I recommend, risk and legal must agree, finance and support give input, the head of product decides, and engineering performs. I would get the two sign-offs before the decision meeting."
:::

**Go deeper.**
- [bain.com](https://bain.com/insights/rapid-tool-to-clarify-decision-accountability): the originator's roles and how decisions stall; article.
- [atlassian.com](https://atlassian.com/work-management/project-management/raci-chart): RAPID next to DACI and RACI; guide.

## Stakeholder map

**What it is.** A power and interest grid. You place each stakeholder by how much power they have over your project and how much they care, then choose a way of working with them. The grid is Mendelow's, 1991; related grids use influence and interest or power and impact. The list usually exceeds the time you have, so rank and focus on those who matter now.[^185]

**Use it when.** Many parties, including some who can block you, and limited time to manage them. **Skip it when.** The team and sponsors are few and known.

**How, step by step.**
1. List the departments you deal with daily, weekly, monthly and quarterly, and name people in each. Name every party in the system and ask the interviewer if the list is complete.[^186][^187]
2. Score power and interest 1 to 5. Include internal parties with vetoes, such as engineering, sales, marketing and legal.[^188]
3. Learn their goals and how they are measured, because they act on what they are measured on.
4. High power, high interest: manage closely. High power, low interest: keep satisfied. Low power, high interest: keep informed. Low, low: monitor.
5. Write one line on what each wants and fears. Re-do it when the project changes stage.

**Mini example (illustrative).** An in-app e-KYC change at a payments app.

| Stakeholder | Power | Interest | Measured on | Approach |
|---|---|---|---|---|
| Compliance head | 5 | 5 | audit findings | Manage closely, weekly review |
| CFO | 5 | 2 | cost per verified user | Keep satisfied, one-page update |
| Support lead | 2 | 5 | tickets per 1,000 users | Keep informed, early heads-up |
| Sales head | 3 | 3 | new merchant sign-ups | Keep informed |
| Design lead | 2 | 4 | task completion | Involve early, before requirements freeze |

**What each source adds.**
- **Aakash Gupta.** Put senior leaders such as the CEO and head of product into the ideation stage so they are less likely to disrupt later. Bring external stakeholders (sales, marketing, compliance, support) in at the end, willing to loop back.[^21]
- **Shreyas Doshi.** Add a third question: at which level does this person reason, impact, execution or optics? See [Three levels of product work](#r2-prioritisation-and-delivery-frameworks~three-levels-of-product-work).[^148]
- **Vikrama Dhiman.** Raise hard issues without being hard to work with, and push back in a way that adds value, not obstruction.[^189][^190]
- **Gibson Biddle.** Misalignment among leaders can look like a process problem. Two executives ranked growth, engagement and monetisation in opposite orders; the fix was a forced agreement.[^108]
- **ISB handbook and Decode and Conquer.** Role-play with an engineer: do not try to talk them into your work. Give legitimate reasons, ask clarifying questions, look for why the task sits with them. A client who wants an expensive feature for little value tests whether you build it or convince them otherwise. Lin's sample: asked for three days, pulled revenue data, gave his boss a heads-up, found the VP's real concern was ad quality and proposed a policy fix.[^191][^192][^193]
- **Class (S7).** Bring the problem rather than the solution, brief sales and support before launch, and bring legal and finance a reason for yes.[^23]

**Where sources disagree.** Quadrant actions. The version above is the common Mendelow convention: high power with low interest is "keep satisfied", low power with high interest is "keep informed". CareerFoundry swaps them and uses new names (Players, Context setters, Subjects, Crowd). So a second source may sound reversed to you. Learn this version and say the action aloud when you place someone.[^186]

**In the interview.** The interviewer checks that you see people, not boxes. Use it in conflict and launch questions, 60 seconds. Expect: "The CEO wants a feature that costs a lot for little value." Answer: pick one metric, show whether the build moves it, offer an alternative.[^194]

**Traps.**
- **Gaming.** The map becomes a tool for managing up only. **Fix:** include users, support and ops.
- **Static map.** Interest rises just before launch. **Fix:** refresh it each phase.
- **Power as title.** A senior engineer can block a launch. **Fix:** map real influence.
- **Saying yes to everyone.** Commit to every request from low-power parties and the roadmap is gone. **Fix:** have a framework to say no with.[^186]

::: say
"Compliance is high power and high interest, so they get a weekly review. The CFO gets a one-page update, and support gets an early heads-up before launch."
:::

**Go deeper.**
- [careerfoundry.com](https://careerfoundry.com/en/blog/product-management/stakeholder-management): a PM-specific flow and pitfalls; article.
- [en.wikipedia.org](https://en.wikipedia.org/wiki/Stakeholder_analysis): the grid's origin and other models; reference.
- ISB BTC Handbook 2024, p.123: engineer role-play and the tip that goes with it; handbook page.
- Decode and Conquer, Lewis C. Lin, p.213-214: an influence story with data and reframing; book pages.
- [Lenny's Podcast, Vikrama Dhiman, 00:20:36](https://www.youtube.com/watch?v=ImSvm11GR0Y&t=1236s): influence and pushback habits for PMs; podcast.

## Waterfall

**What it is.** A linear way to build in which each phase finishes before the next begins: requirements, design, implementation, testing, then deployment and maintenance. IIMA says it suits small, well-defined projects with little change expected.[^195][^196] Lifecycle stages run requirement analysis, design, development, testing, deployment, maintenance; the PM decides when a feature is ready to move on.[^197]

**Use it when.** Scope is bounded and stable, or regulation demands full documentation. The class example was seat maps plus entry scanning for a stadium.[^23] **Skip it when.** You are still learning what users want.

**How, step by step.**
1. Freeze requirements and sign them off. Locking them early stops developers guessing mid-build.[^197]
2. Design, then build to the design.
3. Test the whole thing.
4. Deploy and maintain.

Risk sits at the end: defects show up in testing, when rework is costly. FMS lists clear milestones, a fit with stable requirements and thorough documentation as benefits, and rigidity, late issues and a product only at the end as challenges.[^195][^196]

**Mini example (illustrative).** A health-record export feature that must pass a compliance audit.

| Phase | Weeks |
|---|---|
| Requirements | 3 |
| Design | 3 |
| Build | 8 |
| Testing | 3 |
| Deploy | 1 |

18 weeks in all. If testing in week 14 shows a wrong requirement, design and build (11 weeks) are redone. That is the cost Agile tries to avoid, and it is acceptable here because the requirements are fixed by regulation.

**What each source adds.**
- **IIMA.** A ten-row comparison with Agile: flow, flexibility, delivery (one release versus frequent small ones), customer involvement (start and end versus continuous), risk (late versus incremental), testing (after build versus in each sprint), documentation.[^198]
- **IIMB ConceptBook.** Waterfall is one discipline finishing and throwing work over the wall, against cross-functional agile teams.[^199]
- **XLRI.** No overlap between phases, and a bug found at testing can derail the design. Agile principles worth quoting: early and continuous delivery, welcoming change late, working software as the measure.[^200]
- **Melissa Perri.** Agile started because teams building for years and shipping in a big bang carried large risk and got no customer feedback until the end.[^201]
- **Wikipedia on the history.** Benington described phased development in 1956 without the word waterfall. Royce's 1970 paper is where the diagram comes from, but he presented the sequential model as risky because testing comes last, and proposed five extra steps to cut risk. The earliest known use of the name may be 1976. I could not fetch Royce's paper itself.[^202]

**Where sources disagree.** Casebooks present waterfall as a method, while its best-known origin paper presented it as a flawed starting point. Safe line: the model is classically attributed to Royce's diagram. Say "Royce warned about it" only if you can name the five fixes.

**In the interview.** The interviewer wants to hear that you choose a method by uncertainty. Place it in a "how would you run this project" answer, 30 seconds. Expect: "Is waterfall dead?" Answer: no, regulated and fixed-scope work still fits it. Old claims such as "fixing a problem early is 50 to 200 times cheaper" are industry lore, not a law.[^202]

**Traps.**
- **Gaming.** Sign-offs happen without reading, so blame has a paper trail but quality does not improve. **Fix:** review prototypes as well as documents.
- **Waterfall with sprint labels.** Two-week "sprints" that are really design, build and test in a row. **Fix:** ship something usable each cycle or call it waterfall.
- **Fixed scope and fixed date.** Quality gets cut at the end. **Fix:** vary one of the two.

::: say
"The requirements here come from the regulator and will not change, so a waterfall plan is fine. I would still show a prototype in week 4 to catch misreadings early."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.52-53: lifecycle, PM role and limits; casebook pages.
- IIMA ProdMan PrepBook 2025-26, p.56: Waterfall versus Agile table; casebook page.
- FMS ProdSoc Product Casebook 2025-26, p.20-21: Agile versus Waterfall side by side; casebook pages.
- [en.wikipedia.org](https://en.wikipedia.org/wiki/Waterfall_model): history, phases and criticism; reference.
- [Lenny's Podcast, Melissa Perri, 00:11:31](https://www.youtube.com/watch?v=wbi9chsAHp4&t=691s): a short history of agile and Scrum from the product side; podcast.

## Scrum

**What it is.** The most used Agile framework. The 2020 Scrum Guide defines it as a lightweight framework for adaptive solutions to complex problems, built on three pillars (transparency, inspection, adaptation) and five values (commitment, focus, openness, respect, courage).[^203][^204] A team works in fixed-length sprints, delivering a usable increment each time.[^205][^206]

**Use it when.** The goal is clear but the path is discovery-led. The class example was Meesho cutting drop-off for Tier 2 and 3 users.[^23] **Skip it when.** Work is ongoing support or scope is fixed ([Kanban](#r2-prioritisation-and-delivery-frameworks~kanban) or [Waterfall](#r2-prioritisation-and-delivery-frameworks~waterfall) fits better).

**The parts.**
- **Accountabilities.** Developers own the sprint plan and the Definition of Done. The Product Owner is one person, not a committee, who maximises value and orders the Product Backlog. The Scrum Master ensures Scrum is understood, removes impediments and keeps events inside their timeboxes.[^203]
- **Events and maximum timeboxes for a one-month sprint.** Sprint (one month or less), Sprint Planning (8 hours), Daily Scrum (15 minutes), Sprint Review (4 hours), Retrospective (3 hours). Shorter sprints get shorter events.[^203]
- **Artifacts and commitments.** Product Backlog with the Product Goal, Sprint Backlog with the Sprint Goal, Increment with the Definition of Done.[^203]
- **Sprint length.** IIMA says 1 to 4 weeks. The Guide says one month or less. Two weeks is typical.[^206]

**How, step by step.**
1. The product owner orders the backlog by goal.
2. In planning, the team pulls stories until capacity is full and writes a sprint goal.
3. Daily check-in. At the end, review what shipped, then run a retrospective.
4. Capacity for the next sprint comes from recent velocity. See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).

**Mini example (illustrative).** Last three sprints delivered 30, 34 and 32 points, so planning capacity is 32. Ordered backlog: A 8, B 5, C 13, D 3, E 5, F 8. Pull A, B, C, D = 29. E would reach 34, so it waits. The sprint goal covers A to D.

**What each source adds.**
- **IIMB ConceptBook.** Scrum is lightweight and its required practice is the sprint. Four stated benefits: better quality, coping with change, better estimates with less time spent estimating, and tighter control of schedule. The 12 agile principles are an interview fallback.[^205][^207]
- **IIMA.** Agile values: working software over comprehensive documentation, responding to change over following a fixed plan. Testing runs inside each sprint.[^208][^198]
- **FMS.** Agile gives incremental progress and rapid adaptation, but needs constant stakeholder engagement that may not be possible.[^209]
- **Melissa Perri.** Two-week sprints, a backlog written by the product owner, the team commits to a slice, the Scrum Master coaches. Team size seven plus or minus two. The product-owner role came from Scrum, not from product management, and the usual two-day training teaches backlog and stand-ups but not experimentation. "Agile" is not "Scrum". If the meetings do not serve you, apply inspect and adapt and drop them.[^210][^211][^212][^213][^214]
- **Marty Cagan.** A clue for a feature team: it is handed a roadmap of output with dates, an empowered product team is handed problems. Sprints can sit inside either, so ask which a team has.[^215]
- **ISB handbook.** Reported ISB questions: fitting last-minute important items into a sprint, scrum master responsibilities, and Jira and Agile terms.[^216][^217][^82]

**Where sources disagree.** Sprint length wording (IIMA 1 to 4 weeks, the Guide one month or less). The IIMB ConceptBook says its project-execution chapters are advanced and optional, and most summer interviews will not ask them.[^199]

**In the interview.** The interviewer checks that you know the rhythm and can say where a PM fits. 60 seconds. Expect: "A last-minute important item arrives mid-sprint." Answer: protect the sprint goal, swap the item for equal-sized work, or move the goal with the team's agreement, and tell stakeholders the trade.

**Traps.**
- **Gaming.** Velocity is used as a target, so points inflate and 13-point stories appear. **Fix:** use velocity to plan only, never to compare teams.
- **Mini-waterfall.** Design in sprint 1, build in sprint 2. **Fix:** every sprint ships a thin vertical slice.
- **Retrospectives skipped.** **Fix:** end every sprint with one change to try.

::: say
"Our velocity averages 32 points, so I would commit the top four stories at 29 and hold the fifth. The sprint goal is the reorder flow working end to end."
:::

**Go deeper.**
- [scrumguides.org](https://scrumguides.org/scrum-guide.html): the 2020 Scrum Guide, short enough to read in one sitting; guide.
- IIMA ProdMan PrepBook 2025-26, p.54-55: Agile values, principles, roles and events; casebook pages.
- IIMB One Stop ConceptBook, p.65-66: principles and benefits; casebook pages.
- [Lenny's Podcast, Melissa Perri, 00:14:11](https://www.youtube.com/watch?v=wbi9chsAHp4&t=851s): Scrum in her own words, with the role confusion; podcast.
- [Lenny's Podcast, Marty Cagan, 00:21:01](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1261s): feature teams versus product teams; podcast.

## Story points and velocity

**What it is.** Story points are a unit of relative effort for a backlog item, covering the amount of work, its complexity and its risk, and everything in the Definition of Done such as tests. Only ratios matter. Many teams use a modified Fibonacci scale: 1, 2, 3, 5, 8, 13. Velocity is the points a team finishes per sprint.[^218]

**Use it when.** A Scrum team plans a sprint. **Skip it when.** You run flow-based work, where cycle time ([Kanban](#r2-prioritisation-and-delivery-frameworks~kanban)) is the better measure. The Scrum Guide itself does not mention points, so they are a team convention, not a Scrum rule.[^203]

**How, step by step.**
1. Pick a reference story the whole team understands and call it a 3 or 5.
2. Size other stories against it, by discussion. The conversation exposes hidden assumptions.[^218]
3. Do not convert a point into hours.
4. Average the last three or so sprints to get velocity, and plan the next sprint to that number.
5. Split anything too big to finish in a sprint. Teams set their own ceiling, often 8 or 13.

**Mini example (illustrative).** A Rapido-style rides team, sprints of two weeks.

| Story | Points |
|---|---|
| Show fare before booking | 3 |
| Scheduled ride booking | 8 |
| Cancel with reason | 2 |
| Airport pickup point selection | 5 |

Past velocity 26, 30, 28, so plan to 28. These four stories total 18, leaving 10 for the next items in order.

**Where sources disagree.** Size ceiling. Bill Wake allows stories of a few person-days to a few person-weeks, Aakash says one sprint and ideally a few days. Pick a team rule and say it.

**Traps.**
- **Gaming.** Points inflate once velocity becomes a target. **Fix:** plan with velocity, never grade teams on it.
- **Points as hours.** **Fix:** keep estimates relative.
- **Comparing teams.** A 5 on one team is not a 5 on another. **Fix:** compare outcomes instead.

::: say
"We average 28 points a sprint, so I would commit about 28 and keep the ordered backlog behind it. I would not read velocity as speed."
:::

**Go deeper.**
- [mountaingoatsoftware.com](https://mountaingoatsoftware.com/blog/what-are-story-points): what points measure and how they get abused (updated 28 Jun 2023); article.
- IIMB One Stop ConceptBook, p.66: better estimates with less time estimating, as a Scrum benefit; casebook page.

## Kanban

**What it is.** A board that shows work moving through columns such as To do, In progress and Done, to spot bottlenecks and handle shifting priorities.[^206][^204] The Kanban Guide (v2025.5, May 2025) defines Kanban as a strategy for optimising the flow of value, built on three practices: define and visualise the workflow, actively manage items in progress, and improve the workflow.[^219]

**Use it when.** Priorities change often and work arrives continuously: support, bug fixing, a checkout funnel. **Skip it when.** You need a sprint goal and a hard date.

**How, step by step.**
1. Draw columns for your real stages (To do, In progress, Review, Done), with clear entry and exit rules.
2. Set a work-in-progress (WIP) limit on each active column.
3. Pull a new card only when a slot opens, so work starts only with capacity.
4. Track the four flow metrics: WIP, throughput (items finished per time), work item age (time since start, to today) and cycle time (start to finish).[^219]
5. Set a service level expectation from historical cycle time, and fix the column where cards wait.

**Formula.** Average cycle time = WIP / throughput (Little's law).

**Mini example (illustrative).** A support-tooling team holds 6 cards in progress and finishes 12 a week. Cycle time is 6 / 12 = 0.5 weeks. Cut WIP to 4 and, at the same throughput, cycle time falls to 0.33 weeks, so each fix reaches users faster.

**What each source adds.**
- **IIMA.** Ideal where priorities shift often. The board tracks progress, exposes bottlenecks and adapts to changing requirements.[^206]
- **Atlassian.** Mistakes: too many columns, no WIP limits, tasks sitting unreviewed, a static board, no entry and exit rules. Cumulative flow diagrams and control charts reveal stalls. Scrum uses sprints and velocity, Kanban uses continuous flow, Scrumban mixes them.[^220]
- **Melissa Perri.** Kanban is among the original agile frameworks, next to XP, and has no product owner role.[^221][^213]
- **Class (S7).** The session described Kanban as a time-boxed commitment with a stop-loss for improving one funnel. That differs from the textbook; use the textbook version in interviews and keep this as colour.[^23]

**Where sources disagree.** Atlassian treats Kanban as a board with optional WIP limits. The Kanban Guide treats active WIP control as a required practice.

**In the interview.** Saying "work item age" shows you watch in-flight items as well as finished ones. Expect: "How do you know a Kanban board is working?" Answer: falling cycle time and a stable throughput.

**Traps.**
- **Gaming.** Cards are moved to Done before they are finished, or blockers are hidden to look fast. **Fix:** write a done definition and show blocked cards in red.
- **Ignored WIP limits.** Without limits it is only a to-do list. **Fix:** stop starting, start finishing.
- **Used for fixed-date launches.** **Fix:** switch to sprints.

::: say
"This is a stream of support fixes, so I would use a Kanban board with a WIP limit of 4. Our cycle time is half a week now and the limit should cut it further."
:::

**Go deeper.**
- [kanbanguides.org](https://kanbanguides.org/english): the current guide, with flow metrics; guide.
- [atlassian.com](https://atlassian.com/agile/kanban): board, cards, WIP, pitfalls and Scrumban; article.
- IIMA ProdMan PrepBook 2025-26, p.55: Scrum and Kanban side by side; casebook page.

## Shape Up

**What it is.** A method from Basecamp that fixes time and leaves scope open. Ryan Singer's book is free online. You set an appetite, the most time you will spend, and shape the work to fit. An estimate starts from a design and gives a number. An appetite starts from how much time the idea deserves and asks for a design that fits.[^222][^223]

**Use it when.** The problem is clear, the solution is under discovery, and you do not want to spend forever on it. The class example was Urban Company letting customers repeat a past service.[^23] **Skip it when.** Work is a steady stream of tickets.

**How, step by step.**
1. Narrow the request. Do not take it at face value: find what is going wrong and when the workflow breaks. Reply noncommittally to new ideas and do not add them to a backlog.[^223]
2. Write a pitch with five ingredients: the problem (ideally one concrete story), the appetite, the solution (fat-marker sketches, not pixel detail), the rabbit holes, and the no-gos. A problem without a solution is not ready to bet on, and a solution without a problem cannot be judged.[^224]
3. Post pitches for asynchronous comments. At the betting table, leaders choose which pitches get the next cycle. Decisions are final, and only one cycle is bet at a time.[^225][^226]
4. A small team owns the work for the whole six-week cycle and decides how to build. Small batch is one to two weeks, big batch fills the cycle.
5. Circuit breaker. If a project is not done at the end of the cycle it stops by default and is not extended. After each cycle comes a two-week cool-down with no scheduled work, and the betting table meets in that window.[^225]
6. Track progress with [hill charts](#r2-prioritisation-and-delivery-frameworks~hill-chart).

**Mini example (illustrative).** Three squads, one six-week cycle: 18 squad-weeks. Pitches: repeat service (6), new-city onboarding (6), reschedule flow (2), invoice PDF (2), loyalty revamp (6). Bet on repeat service, onboarding, reschedule and invoice = 16, leaving 2 spare. Loyalty waits and is not kept on a backlog.

**What each source adds.**
- **Ryan Singer.** Appetite works like a budget, like choosing a car or a flat. Six weeks is a maximum, not a target; some appetites are two weeks.[^227][^228]
- **Ryan Singer, on the end of a cycle.** You cannot simply cut scope at week six and call it shipped, because that undoes the agreement. The original circuit breaker cancels the project. A gentler version stops reinvesting and sends it back to shaping to find what was fuzzy.[^229][^230]
- **Ryan Singer, on shaping.** Shaping is not a pile of Figma files or a PRD; those blow out on first contact with engineering. A good shape is a drawing that engineers, product and design all understand. At kickoff the builders split the work into about nine chunks. Six weeks is 30 working days, so about three to four days per box (Singer says four; 30 divided by 9 is 3.3). If a box is too big, scope is too big.[^231][^232]
- **Vijay.** Make time the input rather than the output. Explore what you would do with four or eight weeks around a six-week appetite, and run Shape Up fully, since a half-done milestone model is not the same.[^233][^234]
- **Basecamp team (2019).** Mistakes: designing in isolation, splitting front end and back end, huge "2.0" scopes, ignoring rabbit holes, working in the wrong order, grab-bag to-do lists.[^235]
- **Marty Cagan.** Commit to outcomes, not outputs: a feature counts only if it moves its key result.[^236]
- **IIMB ConceptBook.** Shape Up appears only as a name on the cheat sheet of process frameworks.[^124]

**Where sources disagree.** Basecamp wants six weeks for everything, Vijay prefers picking a plausible appetite and checking its neighbours, and Singer himself calls six weeks a maximum. Scope can flex while the team builds to fit the appetite, but Singer is clear that a project unfinished at the deadline is not extended or declared shipped.

**In the interview.** The interviewer checks that you can trade scope against time. 45 seconds. Expect: "What do you do at week five if you are behind?" Answer: cut scope inside the shaped boundary, tell the sponsor, and if it still will not fit, stop and re-shape rather than extend.

**Traps.**
- **Gaming.** Pitches are sized to look small. **Fix:** let the building team review the appetite.
- **Appetite as deadline pressure.** **Fix:** cut scope openly and tell the sponsor.
- **Copying the rituals.** **Fix:** keep the fixed time and open scope idea first.

::: say
"I would give repeat booking a six-week appetite. If it is not close at week four, I cut the scope to the repeat button and keep the date. If that still does not fit, we stop and re-shape."
:::

**Go deeper.**
- [basecamp.com](https://basecamp.com/shapeup): the free book; book.
- [basecamp.com](https://basecamp.com/shapeup/1.5-chapter-06): the five parts of a pitch; book chapter.
- [basecamp.com](https://basecamp.com/shapeup/2.2-chapter-08): the betting table and circuit breaker; book chapter.
- [37signals.com](https://37signals.com/podcast/shape-up-roundtable): the team on what goes wrong (23 Jul 2019); podcast page.
- [Lenny's Podcast, Ryan Singer, 00:19:39](https://www.youtube.com/watch?v=GF-yUANql0c&t=1179s): appetite and shaping from the author; podcast.
- [Lenny's Podcast, Ryan Singer, 01:05:52](https://www.youtube.com/watch?v=GF-yUANql0c&t=3952s): the nine-box kickoff exercise; podcast.

## Hill chart

**What it is.** Shape Up's status picture. Each scope sits on a hill. Uphill means you are still working out the approach. Downhill means you are executing a known path. The dot's position shows certainty, not percent done.[^237]

**Use it when.** You must report progress without a misleading percent complete. **Skip it when.** The work is routine and every task is known.

**How, step by step.**
1. Break the project into scopes, meaningful slices of work.
2. Place each dot on the hill at the weekly check-in.
3. A dot that does not move signals risk without anyone confessing. Split the stuck scope.
4. Push the riskiest scopes uphill first, so unknowns surface early. Build to validate the approach.[^237]

**Mini example (illustrative).** An autopay mandate project at a payments app, week 3.

| Scope | Position | Reading |
|---|---|---|
| Consent screen | downhill, near the bottom | known work, nearly done |
| Bank callback handling | uphill, same spot for two weeks | risk, split it or pair with a bank partner |
| Retry logic | not started | queue |

"Bank callback" is the thing to discuss in the status meeting.

**What each source adds.**
- **Basecamp team.** The roundtable also covers shared status vocabulary.[^235]

**In the interview.** Asked "how do you report progress without percent complete", describe the hill in two sentences, 30 seconds.

**Traps.**
- **Reading it as percent done.** **Fix:** explain that it shows certainty.
- **Hiding stuck dots.** **Fix:** review any dot that did not move in a week.

::: say
"I report where each scope sits on the hill. The bank callback has not moved in two weeks, so that is where I would put the next conversation."
:::

**Go deeper.**
- [basecamp.com](https://basecamp.com/shapeup/3.4-chapter-13): the chapter; book chapter.
- [37signals.com](https://37signals.com/podcast/shape-up-roundtable): the team on shared status vocabulary; podcast page.

## Think It Build It Ship It Tweak It

**What it is.** Spotify's delivery loop for product bets, in four stages. Think It: research, find key problems, and validate through experiments to estimate the chance of success. Build It: ship an MVP of necessary features to a test group and iterate. Ship It: release in phases to limited users, decide on full rollout from feedback, and redesign if it falls short. Tweak It: fix bugs, make small changes, and keep lowering cost. The rationale is to fail fast and cheap while protecting the experience at scale.[^238]

**Use it when.** An interviewer asks how you take an idea from concept to scale. **Skip it when.** The change is tiny and reversible.

**How, step by step.**
1. Think: write the problem and the success metric, test cheaply, and decide whether to build.
2. Build: build the smallest set of necessary features for a test group. See [MVP types](#r1-discovery-and-design-frameworks~mvp-types).
3. Ship: widen in steps with guardrails. See [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout).
4. Tweak: after full release, fix and tune, and decide what to stop.

**Mini example (illustrative).** A scheduled-rides feature at an Indian ride app. Think: five rider calls and a fake-door button show interest in airport pickups. Build: a basic scheduler for 2 percent of riders in one city. Ship: 10 percent, then 50 percent, then all, holding at each step. Tweak: cancel-with-reason, fare lock, and a kill decision if repeat use stays low.

**What each source adds.**
- **Annie Duke.** Add [Kill criteria](#r2-prioritisation-and-delivery-frameworks~kill-criteria) to the Think stage so the loop has a stop.[^239]

**In the interview.** Use it as a frame for a launch question, 60 seconds. Expect: "What would make you stop after Build?" Answer: the kill criteria you set at Think.

**Traps.**
- **Skipping Think.** **Fix:** write the success metric before you build.
- **Never reaching Tweak.** **Fix:** schedule the clean-up.

::: say
"I would think it through with five rider calls, build a small version for one city, ship it in steps with guardrails, and tweak after. I would write the stop signal before the build."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.80: the full page on the Spotify loop; casebook page.
- IIMB One Stop ConceptBook, p.67: an A/B definition used in the Ship step; casebook page.

## User stories and acceptance criteria

**What it is.** A user story says in one line who wants what and why: "As a [role], I want [goal] so that [benefit]." Acceptance criteria are the checks that decide whether the story is done. Lin says the format spread because it is concise, complete and casual: it names the user, the need and the benefit and says nothing about the solution.[^240] IIMA adds three reasons PMs use it: it keeps requirements user-focused, it gives developers context, and it lets you slice work into smaller deliverables.[^241]

**Use it when.** You hand work to engineering in small pieces, or a CIRCLES answer reaches the step where you report needs. **Skip it when.** A paragraph in the ticket would do, or the work is purely technical. Put that in a task or tech-debt ticket, not a fake story.[^242]

**How, step by step.**
1. Name a specific persona. "First-time shopper from a Tier 2 town" beats "user".[^242]
2. Write the sentence with a "so that" that would change a decision. IIMA's interview stories do this: a rider who wants to see prices before booking so that they can decide if the app is best.[^243]
3. Add acceptance criteria in Given, When, Then form. Given is the pre-condition, When is the behaviour, Then is the change you expect. Join extra clauses with "and".[^244]
4. Cover edge cases in the criteria: out of stock, empty search, no network.[^242]
5. Check it against INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. If you can write the test, you understand the story.[^245]
6. Split it if it cannot finish in a sprint. Slice vertically through all layers so every slice carries user value. If it is too vague to estimate, run a time-boxed spike first.[^245]

**Formula or scale.** Story: As a [role], I want [goal] so that [benefit]. Criterion: Given [state], when [action], then [result]. Size rule I would state in an interview: a story fits inside one sprint, and a few days is better. See [Story points and velocity](#r2-prioritisation-and-delivery-frameworks~story-points-and-velocity).

**Mini example (illustrative).** As a patient in a Tier 2 town, I want a WhatsApp reminder the evening before my appointment, so that I do not miss it.
- Given an appointment tomorrow at 10:00, when it is 18:00 today, then the patient gets a WhatsApp message.
- The message arrives within 5 minutes of 18:00, in the language the patient chose.
- Given the patient replies "cancel", then the slot is released within 1 minute.

This is three stories, not one. Slice it: send the reminder, choose a language, reply to cancel. Each ships and can be tested alone.

**What each source adds.**
- **Decode and Conquer, the IIMB casebook, the IIMB ConceptBook.** The same template. Lin treats writing stories as the Report-needs step in CIRCLES, then ranks them for the chosen persona.[^246][^240][^34][^116]
- **IIMA.** A worked chain: a story about scanning receipts leads to an OCR upload feature. Its nearest thing to acceptance criteria is the requirements list in the dark-mode PRD: a toggle, a persisted setting, accessible contrast.[^241][^247]
- **XLRI.** In agile practice the story carries acceptance criteria and an expected time to completion, and the PRD a PM writes lists stories, metrics, acceptance criteria and business impact.[^204][^248]
- **IIMB ConceptBook.** Stories attach to roadmap themes and gain detail as the card nears the current column.[^249]
- **ISB handbook.** In hardware and healthcare design rounds, interviewers also asked for functional and non-functional requirements such as availability, resilience and scalability.[^250]
- **Mike Cohn.** The template is a thinking aid, not a rule. A story has three Cs, card, conversation and confirmation, credited to Ron Jeffries, and acceptance criteria are the confirmation.[^251]
- **Melissa Perri.** A bank product owner spent most of her time writing stories to keep developers busy while someone else talked to customers. Stories are a means; the job is the problem.[^252]

**Where sources disagree.** Size. Wake allows a few person-days up to a few person-weeks, Aakash says one sprint and ideally a few days, and the old rule of thumb was a point cut-off. Pick one, say it, and apply it.[^245][^242]

**In the interview.** Expect "write the user story and acceptance criteria for this feature" after a design answer, 60 to 90 seconds. Give one story, three criteria with numbers, and one edge case. A follow-up may be "how do you know it is done?" Point at the criteria.

**Traps.**
- **Solution in the story.** "I want a dropdown" prescribes the answer. **Fix:** state the goal and let design choose the control.
- **Vague criteria.** "Works well" passes anything. **Fix:** each criterion needs a number or an observable state.
- **Epic dressed as a story.** Missing "so that" is the usual tell. **Fix:** split until one sentence and three criteria cover it.
- **Split by layer.** A backend story and a UI story, nothing usable until both finish. **Fix:** slice by user value.
- **Resume line.** Perri says not to list "wrote user stories"; say which problem you led.[^253]

::: say
"The story is a reminder the evening before. Done means the message goes out at 18:00 within 5 minutes, in the patient's language, and a cancel reply frees the slot in a minute."
:::

**Go deeper.**
- [xp123.com](https://xp123.com/invest-in-good-stories-and-smart-tasks): the original INVEST article; article.
- [martinfowler.com](https://martinfowler.com/bliki/GivenWhenThen.html): three-line explanation with an example; article.
- [mountaingoatsoftware.com](https://mountaingoatsoftware.com/agile/user-stories): format, three Cs, splitting; article.
- Decode and Conquer, Lewis C. Lin, p.24-25: the template and two examples; book pages.
- [Lenny's Podcast, Melissa Perri, 00:28:10](https://www.youtube.com/watch?v=wbi9chsAHp4&t=1690s): how story-writing swallowed a product role; podcast.

## PRD

**What it is.** A Product Requirements Document: the shared reference that says what you are building, for whom, why, and how you will know it worked. IIMA gives four reasons PMs rely on it: engineering can build without back-and-forth, it is the single source of truth for stakeholders, it turns goals into work plans, and it limits scope creep by fixing priorities and constraints early.[^247] Atlassian's version is a description of goals, features, behaviour and success criteria that the product owner leads and writes with developers and designers.[^254]

**Use it when.** A feature needs several teams aligned, or an interviewer asks you to "walk me through your PRD". **Skip it when.** A small change fits in a ticket. XLRI notes that some firms want formal specs and others run on whiteboard talks.[^255]

**How, step by step.** Follow the IIMB ConceptBook order, each section connecting to the next so it reads as one story.[^256]
1. Problem definition, with assumptions stated early.
2. Market and opportunity, then user research.
3. Persona and use cases, then prioritise the use cases.
4. Proposed solutions, functional and non-functional, then prioritise them.
5. UX design, then the roadmap.
6. Metrics: a north star with reasoning, app-level metrics (AARRR is acceptable), and metrics for the chosen feature.
7. Add what Atlassian adds: open questions and a "what we are not doing" list.[^254]

Write requirements you can test. "Checkout should be fast" is a wish. "P95 under four seconds on 4G" is a requirement.[^23]

**Mini example (illustrative).** One page for WhatsApp appointment reminders, the shape IIMA's dark-mode example uses: problem, persona and story, scope in and out, requirements, one success metric.[^247]

| Section | Entry |
|---|---|
| Problem | 24% of booked slots end as no-shows |
| Goal | No-shows from 24% to 16% in a quarter |
| Guardrail | Opt-outs below 3% |
| In scope | One reminder, Hindi and English, WhatsApp |
| Out of scope | Voice calls, other languages |
| Risk | Message delivery fails on old phones |
| Rollout | 10% of clinics for two weeks |

**What each source adds.**
- **IIMB ConceptBook.** Do not force-fit Kano or MoSCoW into the prioritisation sections; use impact and effort or whatever suits the solution.[^90]
- **IIMA.** Requirements cover functional and non-functional needs and every use case, with wireframes and technical constraints.[^257]
- **XLRI.** An internship account lists user stories, metrics, acceptance criteria and business impact, and notes PRDs can cover hardware features.[^248]
- **GPM.** Strategy write-ups add financial impact, a risk register, a partnerships table and a success narrative.[^258]
- **ISB handbook.** At one ISB placement the head of product walked a candidate through his PRD for over 30 minutes. Most of the time went on metrics and why that north star.[^259]
- **Kevin Yien.** The PM draws the perimeter of the problem space and engineers and designers fill it. Show something concrete rather than asking people what they think.[^260][^261]
- **Claire Vo.** Her template adds out of scope, a UX walkthrough and a narrative that pitches the product, which she says PMs miss.[^262]
- **Aakash.** A modern PRD shows proof of work, ties the problem to real data, lists risks and dependencies, and uses metrics the PM controls. It is shorter than the old kind and reads more like an argument.[^263]

**Where sources disagree.** Casebooks and Atlassian treat the PRD as the central alignment document. Cagan says it goes wrong when it replaces discovery, because it gives false certainty and people stop questioning it. He would write the detailed document after discovery as a communication aid.[^264] Singer says a long requirements list often falls apart when engineers meet it and prefers a shaped drawing.[^231] In an interview, say "a PRD after the discovery evidence, one page, with kill conditions".

**In the interview.** Expect a deck or doc walk-through, or "how would you specify this for engineering?" Spend most of your time on metrics and trade-offs. Follow-ups seen in ISB's handbook: price the feature, give a project plan, name the lifecycle phases.[^265]

**Traps.**
- **Written to justify.** The PRD follows the decision and uses a flattering metric. **Fix:** write the success metric and kill condition before building.
- **A novel.** Nobody reads it. **Fix:** one page, with detail linked.
- **No non-goals.** **Fix:** list what you will not do and why.
- **Over-specifying.** Atlassian lists heavy sign-off and stale requirements as the common failures. **Fix:** keep it at the level of shared understanding and let it change.[^254]

::: say
"The PRD fits on one page. Goal: no-shows from 24 to 16 percent. Guardrail: opt-outs below 3 percent. Out of scope: voice calls. I would write the kill condition before we build."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.70-71: the full PRD outline; casebook pages.
- IIMA ProdMan PrepBook 2025-26, p.17-18: sections, benefits and the dark-mode example; casebook pages.
- [atlassian.com](https://atlassian.com/agile/product-management/requirements): a practical section list and tips; article.
- [svpg.com](https://svpg.com/discovery-vs-documentation): when documentation helps and when it hurts; essay.
- [Lenny's Podcast, Claire Vo, 00:58:00](https://www.youtube.com/watch?v=aXGo1o_baBo&t=3480s): what a good template contains; podcast.

## Roadmap

**What it is.** A picture of order and intent. The IIMB ConceptBook says anyone should be able to read what you are doing, why, and how it ties to the OKRs. XLRI calls it a long-term plan of what, roughly when, and by whom, and files OKR-based, theme-based and Gantt roadmaps as the three to name.[^160][^255][^40] Driving it is a daily PM duty.[^266]

**Use it when.** Teams and leadership need to see the sequence and the reasons. **Skip it when.** You have no goal yet. A roadmap sits under strategy and above goals, and Mehta says to define top down and debug bottom up.[^267]

**How, step by step.**
1. Start from the goal and its themes, not from a feature list. Defend an item with a persona: this matters because Persona A struggles with Y.[^268]
2. Choose the form: date-based for fixed external dates, theme-based or [Now-Next-Later](#r2-prioritisation-and-delivery-frameworks~now-next-later) when the future is uncertain.
3. Put committed work in the near column, discovery next, ideas last. Mix the kinds of work with [Balanced roadmap buckets](#r2-prioritisation-and-delivery-frameworks~balanced-roadmap-buckets).
4. Mark real external dates and treat them as [commitments](#r2-prioritisation-and-delivery-frameworks~opportunity-backlog-and-commitments).
5. Leave slack for bugs and surprises, and revisit about every quarter.[^4]

**Formula or scale.** In a roadmap answer from the IIMB casebook, the horizons are 3, 6 and 18 months: immediate enhancements, then business metrics and objectives, then business-model levers. If a question may need success metrics, ask, and offer a mix of positive and negative ones.[^269]

**Mini example (illustrative).** A lab-test app has 24 squad-weeks this quarter.

| Column | Items | Weeks |
|---|---|---|
| Now | Appointment reminders, pay-later, slot accuracy | 3 + 6 + 4 = 13 |
| Next | Regional-language reports, family accounts | discovery only |
| Later | Corporate health packages | none |

Only the state health-ID listing gets a date, because the state sets it. The other 11 weeks hold bugs, tech debt and one experiment.

**What each source adds.**
- **IIMB ConceptBook.** Cards in the theme version gain detail as they move toward current.[^270]
- **IIMA.** Split fixes into what ships after a test and what goes to the longer roadmap. Roll out the winner to 100 percent and park the rest.[^271]
- **Janna Bastow.** Her Gantt roadmaps never landed on time because dates on everything are a guess; the further out you plan, the more you make up. Real dates still go on, with buffer and an earlier soft launch.[^272][^273][^274]
- **Marty Cagan.** A feature team gets a roadmap of output with dates. An empowered team gets problems and is judged on whether they are solved: time to money, not time to market.[^215][^275]
- **Itamar Gilad.** Use outcome roadmaps, such as "by October reduce churn", because a release date kills learning.[^73]
- **Jiaona Zhang.** A roadmap is a story with themes, not a spreadsheet of scored projects.[^44]
- **Kevin Weil.** At a fast AI company, quarterly roadmaps are not shipped as written. The value is a pause to review, learn and check dependencies.[^127]
- **Aakash.** Spreadsheets are the most common real form. The free preview points to the same pitfalls: ignoring design and research capacity, dates that become promises, and a build trap.[^276]

**Where sources disagree.** Cagan treats a feature roadmap as the core problem; Aakash calls feature roadmaps acceptable as communication tools. Bastow and Gilad drop dates; Cagan allows high-integrity commitments.[^236][^276] Say which role you give the roadmap.

**In the interview.** Expect "build a roadmap for X at 3, 6 and 18 months" and "the CEO wants a date, what do you say?" Practise the first on IIMB Sigma casebook p.86-88[^277]. For the second, redirect to why and what, offer a place in the next discovery round, and give a date only for items with a real external deadline.[^46]

**Traps.**
- **Wish list.** Sales fills it with deal promises. **Fix:** commit only the near column and label the rest direction.
- **Features as items.** **Fix:** write each item as a problem, the outcome wanted and how success is measured.[^278]
- **Unlinked to goals.** **Fix:** tie each theme to a key result.

::: say
"I would show now, next and later by theme. Only the health-ID listing has a date, because the state sets it. Everything beyond this quarter is direction, not a promise."
:::

**Go deeper.**
- IIMB Sigma PM Casebook 2025-26, p.88: the 3, 6 and 18 month horizon answer; casebook page.
- IIMB One Stop ConceptBook, p.67-68: the theme-based roadmap; casebook pages.
- [svpg.com](https://svpg.com/the-alternative-to-roadmaps): Cagan on outcomes and commitments; essay.
- [Lenny's Podcast, Janna Bastow, 00:23:05](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1385s): why timeline roadmaps fail and what replaced them; podcast.
- [Lenny's Podcast, Itamar Gilad, 01:02:54](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3774s): outcome roadmaps; podcast.

## Now-Next-Later

**What it is.** A roadmap grouped by horizon instead of by date. Janna Bastow drew it after dated Jira and release-planner roadmaps grew long, unreadable and full of slipping dates. The first version, in 2012, was titled Current, Near Term, Future, and she wanted a stakeholder to grasp it in about ten seconds.[^279]

**Use it when.** Priorities are clear but delivery dates are not, or timeline roadmaps keep turning into arguments about dates. **Skip it when.** An external date drives the work. Use a dated item for that one.

**How, step by step.**
1. Start from strategy and frame each item as a problem, linked to an OKR.[^280]
2. Now: validated work in progress, the highest confidence. Only this column is committed.
3. Next: bigger bets from Later cut into smaller problems and tested through customer conversations and experiments. It is not a priority queue. Rank 3 to 5 items with [RICE](#r2-prioritisation-and-delivery-frameworks~rice).[^280][^46]
4. Later: strategic problem areas not yet shaped, low confidence by design.
5. Refresh Now continuously, Next every 2 to 4 weeks, and Later each quarter.[^46]

**Mini example (illustrative).** A diagnostics app, as problems rather than features.

| Now | Next | Later |
|---|---|---|
| First-time users abandon at sample-collection slot choice | Families cannot manage reports for parents | Employers want health packages for staff |
| Report delay complaints | Hindi reports for Tier 2 users | Insurance claims for home tests |

**What each source adds.**
- **IIMB ConceptBook.** The theme version has current, near-term and future columns, with no dates.[^270]
- **Teresa Torres.** The format is often filled with features and still read as a promise. She suggests Now as solutions in progress, Next as opportunities from discovery, and Later as outcomes.[^281]
- **Cagan.** The roadmap shows direction and OKRs carry commitment.[^280][^236]

**Where sources disagree.** Torres and Bastow disagree on what fills the columns: solutions, opportunities and outcomes versus problems of rising certainty. Aakash's estimate is that only 10 to 20 percent of teams use this format, against 50 to 60 percent on spreadsheets.[^276]

**In the interview.** Offer it when asked "how would you structure a roadmap without dates". For "when will it ship", redirect to why and what.

**Traps.**
- **False precision.** Relabelling Later as "second half of the year" brings dates back. **Fix:** keep Later undated.
- **Features in columns.** **Fix:** write problems.
- **A crowded Now.** It signals weak prioritisation. **Fix:** cap Now at what the team can finish.[^280]

::: say
"Now is validated work we are doing, Next is problems we are testing, Later is areas we have not shaped. Only Now is a commitment."
:::

**Go deeper.**
- [prodpad.com](https://prodpad.com/blog/invented-now-next-later-roadmap): the inventor on why; article.
- [producttalk.org](https://producttalk.org/product-roadmaps): a refinement of the columns; article.
- [aakashg.com](https://aakashg.com/now-next-later-roadmap): a build guide with a date-question script; article.

## Balanced roadmap buckets

**What it is.** A cheat-sheet list of eight kinds of work that keeps a roadmap from becoming all features: delighters, direct requests, big bets, metric movers, sustenance, quick wins, tech backlog and qualified experiments.[^124] The page was read from an image and gives names only. The one-line meanings below are my reading, so check them against the page.

**Use it when.** A roadmap draft leans one way, or an interviewer asks what you would put on a roadmap. **Skip it when.** You have one clear goal and a team of three.

**How, step by step.**
1. List candidate work and tag each item with one bucket.
2. Count the weeks per bucket and look for an empty or swollen one.
3. Protect a floor for sustenance and the tech backlog, which are the two buckets that lose first. See [Tech debt](#r2-prioritisation-and-delivery-frameworks~tech-debt).
4. Cap big bets so one failure does not eat the quarter.

**Mini example (illustrative).** 24 squad-weeks for a lab-test app.

| Bucket | My reading | Weeks |
|---|---|---|
| Delighters | Small touches users do not expect | 2 |
| Direct requests | Asked for by customers or sales | 3 |
| Big bets | Large, uncertain, high upside | 6 |
| Metric movers | Aimed at a named key result | 5 |
| Sustenance | Keeping what exists healthy | 3 |
| Quick wins | Small effort, visible gain | 2 |
| Tech backlog | Engineering-chosen platform work | 2 |
| Qualified experiments | Tests with a hypothesis and a stop rule | 1 |

The split is a prompt, not a prescription.

**What each source adds.**
- **IIMB ConceptBook.** The same page ties B2B growth to phases: first 10 customers, 10 to 100, and 100 plus, with the long-term share of the roadmap rising from 10 to 30 percent, to 30 to 60, to 60 to 100. Read from the image, so treat the numbers as approximate.[^282]
- **Paul Adams.** A second audit: how much of the roadmap is differentiation and how much is table stakes, judged from the customer's side.[^91][^283]

**In the interview.** Use it as a quick check when you present a roadmap: "I have mixed the work so it is not all features." About 20 seconds.

**Traps.**
- **Equal buckets.** Filling each to match a template. **Fix:** let the goal set the mix.
- **Big bets with no experiments.** **Fix:** put a qualified experiment ahead of each bet.

::: say
"I would balance the quarter: a few metric movers, one big bet with an experiment ahead of it, and protected time for sustenance and tech debt."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.87-88: the cheat sheet; casebook page (image).
- [Lenny's Podcast, Paul Adams, 00:57:26](https://www.youtube.com/watch?v=R-Geamq9xc0&t=3446s): auditing a roadmap for differentiation; podcast.

## Opportunity backlog and commitments

**What it is.** Two ideas from SVPG that replace the feature roadmap. The opportunity backlog is a prioritised list of opportunities, each framed by a problem, a target persona and a measurable outcome. The product backlog becomes the output of discovery. The proposal came from Jeff Patton in 2012, and Cagan argues at least half of roadmap items are not worth doing once discovery runs.[^284] A high-integrity commitment is a dated, deliverable-specific promise made only where a date or deliverable is truly required, such as a regulatory deadline or a partner launch.[^236]

**Use it when.** Teams are empowered to solve problems and leaders keep asking for feature dates. **Skip it when.** The team is a delivery team working to a fixed spec, where a plain plan fits better.

**How, step by step.**
1. Write each opportunity as problem, persona and outcome.
2. Rank by expected impact on the team's objective, using [RICE](#r2-prioritisation-and-delivery-frameworks~rice) or [ICE](#r2-prioritisation-and-delivery-frameworks~ice).
3. Run discovery on the top few. Only then do items enter the product backlog.
4. Keep commitments separate. Add one only when a date or deliverable is truly required, and say what you must find out first.
5. Self-check once a year: count how many of last year's roadmap items met their business objective.[^236]

**Mini example (illustrative).** A health-records app.

| Opportunity | Persona | Outcome |
|---|---|---|
| Parents cannot find a child's old report | Parent in a Tier 2 town | Report retrieval within 3 taps for 80% of searches |
| Clinics re-key patient data | Clinic receptionist | Registration time from 4 to 2 minutes |

Commitment: the state health-ID listing on the date the state fixes. Everything else is a ranked opportunity.

**What each source adds.**
- **Cagan.** Judging feasibility without engineers is a frequent cause of efforts taking far longer than expected, so check feasibility before you promise a date.[^285]
- **Itamar Gilad.** Outcome roadmaps in the same spirit: the commitment is the outcome, not the release.[^73]

**In the interview.** Use it when asked how you handle stakeholders who want dates. Name the one real commitment and offer the backlog for the rest.

**Traps.**
- **Opportunities that are features in disguise.** **Fix:** make each state a problem and an outcome.
- **Commitments that multiply.** **Fix:** each needs a named external reason.

::: say
"Most items are ranked opportunities with a problem and an outcome. I promise a date only for the health-ID listing, and only after engineering has confirmed feasibility."
:::

**Go deeper.**
- [svpg.com](https://svpg.com/the-opportunity-backlog): the original proposal; essay.
- [svpg.com](https://svpg.com/the-alternative-to-roadmaps): Cagan's alternative and the commitments rule; essay.

## Staged rollout

**What it is.** Releasing to a small group first, widening in steps, and keeping a way to stop. The class put it as: a launch is a supervised blast radius, not a date. Stages run from internal use and a closed alpha of 10 to 20 people through a waitlist and open beta to full launch.[^286] Spotify's Ship It step works this way: a limited set first, feedback to decide a full rollout, redesign if it falls short.[^238]

**Use it when.** Payments, orders, health data or a large user base are involved. **Skip it when.** The blast radius is tiny: the class said to ship quietly to 5,000 weekly users.[^286]

**How, step by step.**
1. Write a launch assessment: what ships, to whom, what breaks if wrong, who needs to know, the first 48 hours.[^286]
2. Set guardrails and the stop number before launch.
3. Release the build to a slice with no user traffic, then to selected users such as employees, a random sample or a profiled group.[^287]
4. Compare the slice with a concurrent control, not with yesterday, so weekday and weekend traffic do not confound it. Break results out by population, because aggregates hide a bad canary.[^288]
5. Hold, decide, widen. Rollback means routing users back to the old version.

**Formula or scale.** Compare canary error rate to control error rate, not to a past day. Apple's phased release is fixed: day 1 to 7 reaches 1, 2, 5, 10, 20, 50 and 100 percent of auto-update users, and you can pause for up to 30 days.[^289] Google Play percentages are set and raised by hand, only for updates.[^290]

**Mini example (illustrative, generic ramp).** A payments app with 2 million monthly users.

| Stage | Share | Users | Hold |
|---|---|---|---|
| Canary | 1% | 20,000 | 48 h |
| Ramp 1 | 5% | 100,000 | 48 h |
| Ramp 2 | 25% | 500,000 | 72 h |
| Full | 100% | 2 million | monitor |

Guardrails: payment success within 0.5 points of the 97.0% baseline, crash-free sessions at least 99.5%, support contacts no more than 1.2 times baseline. Breach one and the kill switch goes off.

**What each source adds.**
- **IIMA.** A/B outcomes decide the step: success means roll out to 100 percent, failure means scrap and record the lesson, inconclusive means form a new hypothesis. Set a counter-metric and the sample size beforehand.[^291][^292] On mobile, a non-forced update leaves older app versions talking to a backend that may no longer support them; check that rollback is possible, and ship a hot-fix when it is not.[^293][^294]
- **IIMB ConceptBook.** An A/B test splits users into two groups and rolls out the winner. FMS's foreword promises an A/B section the book lacks.[^160][^295]
- **BTC.** The winning Flipkart deck had a phased rollout slide with limited capacity first. The interview version: pilot in the pools likeliest to adopt, A/B in comparable pools, read the metrics, widen.[^296][^297]
- **Pete Hodgson.** A kill switch is a long-lived ops toggle, like a manually operated circuit breaker. Stale toggles pile up and need expiry dates.[^298]
- **Matt MacInnis.** A forgotten temporary flag left a new install on a blank screen.[^299]
- **Itamar Gilad.** Early rungs before rollout are alpha programmes and "fish food", use inside your own team. If an idea is low risk, launch without a test.[^300][^66]

**Where sources disagree.** The ramps differ: Apple fixes it in days, Google sets percentages by hand, and the table above is generic. For a mobile app a store halt stops new installs of that version but does not pull it from devices that already updated. Only a server-side kill switch or a hotfix can.[^290] This is my synthesis of the store page and Hodgson's definition.

**In the interview.** Expect "how would you roll this out?" Give stages, guardrails with numbers, the stop rule and who is told. 60 to 90 seconds.

**Traps.**
- **A friendly canary.** Staff or one easy city makes it look perfect. **Fix:** sample the real mix of devices and cities. Facebook's first canary is employees only, with all flags on.[^287]
- **Calendar ramps.** **Fix:** ramp on data, not date.
- **Cohort leak.** Anyone can download a phased iOS update manually. **Fix:** do not treat a store ramp as a clean experiment.
- **No owner for the kill switch.** **Fix:** name who flips it.

::: say
"I would release to 1 percent, hold 48 hours, and widen only if payment success stays within half a point of baseline. The kill switch turns it off in minutes, and one person owns it."
:::

**Go deeper.**
- [sre.google](https://sre.google/workbook/canarying-releases): how canary results are judged; book chapter.
- [martinfowler.com](https://martinfowler.com/articles/feature-toggles.html): toggle types, kill switches and toggle debt; article.
- IIMA ProdMan PrepBook 2025-26, p.48: test design and the three outcomes; casebook page.
- ISB BTC Handbook 2024, p.92: pilot then A/B in an interview answer; handbook page.

## Soft vs hard launch

**What it is.** A soft launch puts the product in front of a limited audience without fanfare to learn. A hard launch is the full public release with marketing behind it. Janna Bastow's rule: let engineering ship when ready, and start marketing launch steps once it is live, so marketing is not tied to a date engineering cannot promise.[^301][^302] Eric Ries says a product launch need not be a marketing launch.[^303]

**Use it when.** Engineering dates are uncertain, or you need real usage before spending on marketing. **Skip it when.** A fixed date, such as a festival or a regulation, forces one big moment. Even then, plan an earlier soft launch and extra buffer.[^304]

**How, step by step.**
1. Decide who sees the soft launch: invite-only, a beta or a few cities.
2. Ship when engineering is ready and note the real date.
3. Start marketing steps from that date, and keep the team busy selling what already shipped.
4. Choose the hard-launch trigger: a retention or quality number, not a calendar day.

**Mini example (illustrative).** A home-test booking feature. Soft launch in Pune and Jaipur to 5% of users, no announcement. After 3 weeks, repeat booking within 30 days is 28% against a 25% bar and refunds are 2%. Marketing then runs a campaign nationwide.

**What each source adds.**
- **IIMA and IIMC.** Interview answers use it as the rollout choice: a soft launch in a few high-density zones of Bangalore or Delhi, or a soft launch in a few major cities as the pre-launch phase before a nationwide event.[^305][^306]
- **IIMA.** Phase the work: pre-launch for awareness at lowest cost, launch, then post-launch for retention and fewer drop-outs.[^307]
- **XLRI.** Launch questions ask whether growth is invite-controlled or a big announcement, and whether to ship a limited version. Name the models: invite-only, beta, public launch, influencer-driven, stealth. Plan both branches after launch, what you do if it works and if it does not.[^308][^309][^310]
- **Aced.** Private beta to a small high-fit group, a limited launch to test positioning and channel, then a broad launch. Track activation, D7 or D30 retention at each stage.[^311]

**In the interview.** "Would you roll this out all at once?" is a common follow-up. Say no, name the soft-launch cities or segment, the number that triggers the hard launch, and what you do if it misses.

**Traps.**
- **Marketing on engineering's date.** **Fix:** tie spend to live status.
- **A soft launch with no exit number.** **Fix:** write the hard-launch trigger first.
- **Soft launch in the easy market.** **Fix:** include a Tier 2 city as well as metros.

::: say
"I would soft launch in two cities with no announcement, and go wide when repeat booking passes 25 percent. Marketing starts from the live date."
:::

**Go deeper.**
- [Lenny's Podcast, Janna Bastow, 00:28:59](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1739s): soft and hard launch in practice; podcast.
- XLRI Prometheus PM Casebook 2025, p.71: launch design questions; casebook page.
- IIMA ProdMan PrepBook 2025-26, p.206: pre, launch and post phases; casebook page.

## Pre-mortem

**What it is.** Before launch, you assume the project has already failed and write down why. Gary Klein's September 2007 HBR article sets the idea: let knowledgeable people voice reservations at the start, while the plan can still change.[^312] Shreyas Doshi says he learned it from that Klein article.[^313] The class called it a brilliant exercise: write the ways the release might fail, then remove or reduce them.[^23]

**Use it when.** Before a launch or commitment that is expensive to undo, a few weeks before release, or at a big product review. **Skip it when.** The change is small and reversible.

**How, step by step.** Klein's own steps, from his Psychology Today post.[^314]
1. Run it at kickoff, after the team knows the plan (Klein), or a few weeks before release (Doshi). It takes about 20 to 30 minutes.
2. Say the plan has failed completely.
3. Give each person two minutes to write reasons alone.
4. Go round the room. Each person gives a top reason first and a different one on later turns, starting with the team leader. The output is a list of showstoppers.
5. Rate each on likelihood, impact and ease of prevention, then assign actions.

Product-team version: invite data science, legal, finance, privacy and support too, as well as PM, design and engineering. Sort concerns into tigers, paper tigers and elephants. Tag each tiger Launch-blocking, Fast-follow or Track.[^315]

**Formula or scale.** Risk score = likelihood x impact, each 1 to 5. Klein's refinement adds ease of prevention as a third rating.

**Mini example (illustrative).** Pay-later for lab tests.

| Failure reason | L | I | Score | Mitigation |
|---|---|---|---|---|
| Defaults above 6% | 3 | 5 | 15 | Cap limit at Rs 5,000 for new users |
| Partner lab slots mismatch | 4 | 3 | 12 | Daily slot sync check |
| Promo abuse ring | 2 | 5 | 10 | One offer per phone and device |
| Support untrained | 4 | 2 | 8 | Script and training before launch |
| GST shown wrongly | 2 | 4 | 8 | Finance review of checkout copy |

**What each source adds.**
- **Klein, evidence.** A 2010 study by Veinott, Klein and Wiggins with 178 students found the pre-mortem cut overconfidence more than simple critiques or pros-and-cons lists.[^314]
- **Shreyas Doshi.** The genius is the opening prompt, which makes it safe to say what people feared. A tiger is a real threat, a paper tiger looks scary but is not, an elephant is the problem nobody names. Each person picks the scariest tiger someone else raised, which works as a vote, and the leader prioritises.[^316][^317][^318][^319][^320]
- **Annie Duke.** A pre-mortem on its own rarely changes the plan. Use it to extract [Kill criteria](#r2-prioritisation-and-delivery-frameworks~kill-criteria).[^321]
- **Brian Tolkin.** Opendoor keeps a pre-mortem section in its standard product review template.[^322]
- **IIMB ConceptBook and GPM.** The Pitfalls principle: know what could fail, plan edge cases and weigh trade-offs. Output goes to a [Risk register](#r2-prioritisation-and-delivery-frameworks~risk-register).[^323][^324]
- **IIMA.** Four risk buckets to prompt failure stories: external factors (scan with PESTEL), use risks, product risks, and switching or exit costs. Fintech compliance left late and weak health-data consent are sector prompts.[^307][^325][^326]
- **ISB session on case competitions and Decode and Conquer.** Okta winners asked why the company was not already doing the idea and had a teammate play devil's advocate. Lin says to rank risks with a stated criterion, because a pick with no basis looks arbitrary.[^327][^328]

**Where sources disagree.** Klein gives two minutes of silent writing and starts the round with the leader. The product-team version randomises the first speaker so seniors do not dominate. Doshi ranks by team vote, the table above by score. Use his labels to collect and the table to rank.[^315]

**In the interview.** Offer it when asked "what could go wrong" or "how would you de-risk this launch". Give the three likeliest failure stories with numbers and the tripwire for each, 60 seconds.

**Traps.**
- **Seniors speak first.** **Fix:** write silently, then reveal.
- **Generic risks.** "Delays" and "bugs" tell you nothing. **Fix:** make each reason a specific story.
- **A list without owners.** **Fix:** every top item gets a name and a tripwire.
- **Fixing everything in the room.** **Fix:** assign owners and follow up afterwards.[^315]

::: say
"If this fails, the likeliest reason is defaults above 6 percent. I would cap new-user limits at Rs 5,000 and watch repayment weekly, and I would agree the stop number before launch."
:::

**Go deeper.**
- [psychologytoday.com](https://psychologytoday.com/ie/blog/seeing-what-others-dont/202101/the-pre-mortem-method): Klein's steps and rationale; article.
- [productcompass.pm](https://productcompass.pm/p/how-to-run-pre-mortem-template): the product-team adaptation with a template; newsletter.
- [Lenny's Podcast, Shreyas Doshi, 00:27:14](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi): tigers, paper tigers, elephants; podcast.
- [Lenny's Podcast, Annie Duke, 01:05:25](https://www.youtube.com/watch?v=svQMODvIGAE&t=3925s): turning it into kill criteria; podcast.

## Kill criteria

**What it is.** Signals that tell you to pivot or stop, agreed before launch, each with a pre-agreed action. Sunk cost makes teams quit late, so the commitment made in advance is the point.[^239]

**Use it when.** After a [Pre-mortem](#r2-prioritisation-and-delivery-frameworks~pre-mortem), before any bet that will take months or real money. **Skip it when.** The work is cheap and reversible, and you can simply watch it.

**How, step by step.**
1. Take the top failure stories from the pre-mortem.
2. Turn each into an early signal you can observe: a number, a behaviour or a missing event.
3. Give each signal a threshold, a date and a named action: ask a question, escalate or kill.[^329]
4. Write them down and share them before launch.
5. At each review, read the signal first and the story second.

**Mini example (illustrative).** Pay-later for lab tests.

| Signal | Threshold | Date | Action | Owner |
|---|---|---|---|---|
| Defaults on first cohort | above 6% | week 6 | Ask: is it fraud or affordability? | Risk lead |
| Defaults on second cohort | above 6% | week 10 | Escalate: cut limits | PM |
| Defaults, either cohort | above 9% | any | Kill: pause new loans | Head of product |
| Repeat use | below 15% | week 12 | Escalate: stop investing | PM |

**What each source adds.**
- **Annie Duke.** Her sales example: a deal went wrong on early signals, written for a rival, only price talk, no decision maker in the room. Each signal got an action, such as ask directly or kill.[^330][^331]
- **Think It Build It Ship It Tweak It.** Add the criteria at the Think stage so the loop has a stop. See [Think It Build It Ship It Tweak It](#r2-prioritisation-and-delivery-frameworks~think-it-build-it-ship-it-tweak-it).
- **Itamar Gilad.** Know when to stop testing: low-risk ideas need no test, and investment should follow confidence.[^66]

**In the interview.** When asked "how will you know it is failing", give two signals and what you do at each. About 45 seconds.

**Traps.**
- **Criteria set after the data.** **Fix:** write them before launch.
- **No action attached.** A threshold with no action gets argued away. **Fix:** name ask, escalate or kill.
- **Moving the goalposts.** **Fix:** changing a threshold needs a written reason and a second person.

::: say
"If defaults on the first cohort pass 6 percent by week 6, we ask why. If they pass 9 percent at any point, we pause new loans."
:::

**Go deeper.**
- [Lenny's Podcast, Annie Duke, 01:05:25](https://www.youtube.com/watch?v=svQMODvIGAE&t=3925s): how to turn a pre-mortem into kill criteria; podcast.

## Risk register

**What it is.** A table that lists each risk with its probability, impact and mitigation. Every Google answer in GPM ends with this four-column table.[^258]

**Use it when.** You close a strategy or launch answer, or a document needs a risk section. **Skip it when.** One risk dominates, so name it and its fix directly.

**How, step by step.**
1. List risks, drawing on the [Pre-mortem](#r2-prioritisation-and-delivery-frameworks~pre-mortem) stories and the IIMA buckets: external factors, use risks, product risks, switching costs.[^307]
2. Rate probability and impact, high, medium, low or 1 to 5.
3. Write a mitigation for each. Typical ones in GPM are a phased rollout, opt-in features, clear privacy communication, and partnering with an experienced party.[^332][^100]
4. Add two columns of my own: an owner and a tripwire number.
5. Rank by a stated criterion, such as probability times impact. A pick with no basis looks arbitrary.[^328]

**Mini example (illustrative).** A health-records feature.

| Risk | Probability | Impact | Mitigation |
|---|---|---|---|
| Patients do not grant consent | M | H | Consent shown in plain language and tracked per record |
| Clinic staff do not enter data | H | M | Pilot in 10 clinics, one trained champion each |
| Report format breaks on old phones | M | M | Test on the 5 most common devices |

Privacy-sensitive features list consent in the mitigation column.[^333]

**What each source adds.**
- **IIMB ConceptBook.** Close a design answer with the trade-offs of the chosen solution.[^334]
- **GPM.** A strategy write-up may add financial impact and a partnerships table next to the register.[^258]

**In the interview.** End a long answer with three risks and a mitigation each. About 30 seconds.

**Traps.**
- **A long list.** **Fix:** keep the top five.
- **Mitigations that are wishes.** **Fix:** each one is an action with an owner.

::: say
"Three risks. Consent: I track it per record. Staff entry: I pilot with a champion in ten clinics. Old phones: I test the five most common devices."
:::

**Go deeper.**
- Google PM Strategy Q&A Series, Ashish Gayakwar, q.2: a register at the end of a strategy answer; worked example.
- Google PM Strategy Q&A Series, Ashish Gayakwar, q.7: acquisition risks; worked example.

## Build, buy or partner

**What it is.** A choice about how to get a capability: write it yourself, license it, or work with another company, often on revenue share. Decode and Conquer ends a LinkedIn answer by saying the PM team can choose build, buy or partner for each product improvement, with partnering with a developer platform as one example.[^335]

**Use it when.** A team asks "should we build this?". **Skip it when.** It is your core differentiator, which you build.

**How, step by step.** AKF Partners gives a strict test. Build only if all four answers are yes: the component creates strategic differentiation, your company is the best place to build it, there are few competing products, and building is cheaper across the full lifecycle including maintenance. Any "no" means seriously consider buying. Revisit later.[^336]
1. Ask if it is core (customers choose you for it) or context (necessary but common).
2. Compare time to market, three-year cost, control, switching cost and data ownership.
3. Add risks: lock-in, regulation, privacy, and who owns the customer.
4. Choose, and write down the volume or event at which you would revisit. Aakash's triggers: the feature becomes strategic, the vendor roadmap diverges, or scale makes building cheaper.[^337]

**Formula or scale.** Three-year cost = setup or build cost + annual run cost x 3. For revenue share, annual cost = share x annual fees.

**Mini example (illustrative).** Video consultation for a clinic app.

| Option | Time | Three-year cost at Rs 3 crore fees a year | At Rs 10 crore |
|---|---|---|---|
| Build | 8 months | 1.8 + 0.4 x 3 = Rs 3.0 crore | Rs 3.0 crore |
| Buy (API) | 2 months | 0.2 + 0.6 x 3 = Rs 2.0 crore | Rs 2.0 crore |
| Partner (15% of fees) | 1 month | 0.15 x 3 x 3 = Rs 1.35 crore | 0.15 x 10 x 3 = Rs 4.5 crore |

Partner beats buy until fees reach about Rs 4.4 crore a year (2.0 divided by 0.45). Comparing run cost alone would put the switch at Rs 4 crore, which ignores the setup fee. Build beats buy only after about 8 years at these numbers (the Rs 1.6 crore upfront gap divided by Rs 0.2 crore a year saved). Build only if video becomes core.

**What each source adds.**
- **Decode and Conquer.** A taxi incumbent compared partnering with the rival app, building its own app, or launching an SMS service. It scored them on tech competence risk, who owns the customer, and reach, then proposed partner first and build later.[^338]
- **GPM and the IIMB ConceptBook.** List pros and cons of entering, then stage the decision as enter, partner first. An acquisition is compared on a weighted scorecard. Joint venture and M&A are the "how" options in market entry.[^339][^100][^340]
- **IIMA.** A buy ladder: IaaS gives control and responsibility, PaaS gives developer speed, SaaS is ready-made. Low-code brings speed and cost gains with lock-in, scale ceilings and shadow-IT risk. For vendor dependence, building a data centre means high capital and a risk the demand cools.[^341][^342][^104]
- **Austin Hay.** Ask "build and buy". A firm wanted to build an A/B testing tool, and a financial model showed buying it cheaply and using builders on products around it earned more.[^343][^344]
- **Marily Nika.** Packaged datasets give you everyone's quality. Collect your own when quality is the edge.[^345]
- **Marty Cagan.** A partner route must survive business-viability tests: go-to-market fit, partner contracts, compliance, and affordable acquisition and monetisation.[^346]
- **Aakash.** Build what creates your moat, buy the rest. He lists total cost of ownership with opportunity cost, and warns about underestimating maintenance and lock-in with no switching plan. Treat his figures as heuristics.[^337]

**Where sources disagree.** AKF requires four yes answers to build; Aakash weighs a moat checklist and team capacity. Neither treats partner as a separate third option. I define partner as a revenue share or co-delivery where you share data and customers, and the answer should state who owns the customer relationship. Earlier versions of this card said the books do not cover the choice; Decode and Conquer does, in a small way.

**In the interview.** Expect "should we build this ourselves?" Say core or context first, then the three-year cost, then the trigger to revisit. 60 seconds.

**Traps.**
- **Not invented here.** **Fix:** ask what you lose if the vendor fails.
- **Quotes that omit integration.** Aakash's list includes 2 to 4 sprints of integration effort. **Fix:** ask for a full quote and cost the run phase.[^337]
- **No review point.** **Fix:** write the volume that flips the choice.
- **Treating a cool feature as a moat.** **Fix:** use the AKF four questions.

::: say
"Video is context for us, not our edge. I would buy now, because over three years it costs two crore against three to build. I would revisit partner or build if fees pass about four and a half crore a year."
:::

**Go deeper.**
- Decode and Conquer, Lewis C. Lin, p.170-171: a three-route comparison; book pages.
- [akfpartners.com](https://akfpartners.com/growth-blog/build-v.-buy): a short, strict build test; article.
- [aakashg.com](https://aakashg.com/build-vs-buy): a PM-oriented guide with pitfalls; article.
- [Lenny's Podcast, Austin Hay, 01:07:52](https://www.youtube.com/watch?v=B79p85DHLkU&t=4072s) "build and buy" as a consensus device; podcast.

## Option evaluation on revenue cost risk

**What it is.** IIMA's answer shape for a "which option" case. List the options, rate each on revenue, cost and risk as high, medium or low, and recommend. In the vendor-negotiation case, revenue is a proxy for pricing success, cost a proxy for costing success, and risk a sanity check on whether the option makes sense for the business.[^103]

**Use it when.** A case offers several routes and you need a quick, visible comparison. **Skip it when.** You have data to compute, or many criteria that need weights. Use [Weighted scoring](#r2-prioritisation-and-delivery-frameworks~weighted-scoring) then.

**How, step by step.**
1. Split the problem into its forces. IIMA used two: server costing and product pricing.[^103]
2. List the options under each and drop the one already failing. IIMA excluded the current costing model.
3. Rate each option high, medium or low on revenue impact, cost impact and business risk, with a one-line reason.
4. Recommend one to do now and one to explore as a strategic step.

**Mini example, from IIMA.** A GPU cloud vendor demands overage charges after a demand surge. IIMA scored six options. Revenue is high-is-good; cost and risk are high-is-bad.

| Option | Revenue | Cost | Risk |
|---|---|---|---|
| 1. Build own data centre | L | H | H |
| 2. Add a second vendor | M | L | M |
| 3. Renegotiate with existing vendor | H | M | M |
| 4. Revise subscription pricing, new customers only | M | H | L |
| 5. Usage-based tiers for new subscribers | M | H | L |
| 6. Usage-based tiers for all users | H | L | H |

IIMA ProdMan PrepBook 2025-26, p.285: IIMA recommended option 5 immediately, because it is the least disruptive to customers and improves future revenue without excessive risk, and option 2 as a strategic step for bargaining power. The ratings are as I read them from the page.

**What each source adds.**
- **IIMA.** The table's column is worth copying: a short evaluation sentence beside every row.[^104]
- **Weighted scoring cards.** The same idea with numbers and weights, which the books also use. See [Weighted scoring](#r2-prioritisation-and-delivery-frameworks~weighted-scoring).[^57]

**In the interview.** Say the three criteria first, then table, then "do this now, explore that next". About 90 seconds.

**Traps.**
- **Mixed directions.** High revenue is good but high cost and high risk are bad. **Fix:** label each column and say which way is good.
- **Letters with no reasons.** **Fix:** one sentence per row.
- **Ties.** Options 4 and 5 score the same here. **Fix:** break the tie on a stated factor such as customer disruption.

::: say
"I would rate each option on revenue, cost and risk. Option 5 is the least disruptive and lifts future revenue, so I do it now. A second vendor is the strategic step."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.284-285: the full vendor-negotiation case with the options table; casebook pages.
- IIMC PM Casebook 2023-24, p.13: the four-step weighted matrix; casebook page.

## Tech debt

**What it is.** The future cost of shortcuts in code or architecture. Martin Fowler credits Ward Cunningham with the metaphor, first described in a 1992 OOPSLA report. Interest is the extra effort each feature costs; principal is the cost of fixing the problem. His example: a feature takes six days instead of four, and the fix costs five.[^347] IIMA lists it as a SaaS pitfall: adding features at the cost of platform stability gives a slow, buggy product.[^348]

**Use it when.** Releases slow down, incidents repeat, or engineers say a day's change takes a week. **Skip it when.** The code will be thrown away, or sits in a rarely changed corner. You pay interest only where you change code, so stable crufty code can be left alone.[^347]

**How, step by step.**
1. Ask engineering to list debt items with the symptom users or the team feel.
2. Convert interest into days or rupees: extra release time, incident hours, support load.
3. Estimate the fix in days.
4. Compute payback and rank next to features with the same tool, [RICE](#r2-prioritisation-and-delivery-frameworks~rice) or [Cost of delay and WSJF](#r2-prioritisation-and-delivery-frameworks~cost-of-delay-and-wsjf).
5. Track it in the same backlog as features. A separate debt backlog never competes fairly.[^349]
6. Pay down gradually where you work, and apply near-zero tolerance in high-change areas.[^347]

**Formula or scale.** Payback in months = fix cost in days / interest days saved per month. Fowler's rule in my arithmetic: gain from fixing first = features queued x interest per feature minus principal. On his numbers (2 days of interest, 5 of principal) one feature does not justify the fix and the fix pays from the third.

**Mini example (illustrative).** A payments module makes each release take 5 days instead of 1: 4 extra days across 24 releases is 96 engineering days a year. Add 3 incidents a quarter at 4 hours, about 6 more days. The fix costs 40 days. Payback is 40 / 102 of a year, about 4.7 months.

**What each source adds.**
- **Fowler, quadrant.** Debt differs by intent: prudent and deliberate (a knowing shortcut for a release), reckless and deliberate (quick and dirty, no plan), reckless and inadvertent (the team does not know better), prudent and inadvertent (you learn the better design only after building).[^350]
- **Aakash.** Three types: deliberate for speed, accidental from changing technology, and rot from piling on features. Prioritise "just enough": acute or systemic, blocks other work, hurts morale. Let developers estimate.[^349]
- **IIMA.** Interest shows in engineering-health dashboards, such as build times and deployment frequency. SLOs and error budgets put a number on reliability that you can trade against features.[^351][^352][^353]
- **IIMB ConceptBook.** The balanced roadmap has a tech backlog and a sustenance bucket so upkeep has a protected share. See [Balanced roadmap buckets](#r2-prioritisation-and-delivery-frameworks~balanced-roadmap-buckets).[^124]
- **Marty Cagan.** A common strategy failure is committing teams beyond 100 percent of capacity, counting maintenance and debt, leaving no room for the chosen outcome. Ask engineers about debt before promising dates.[^354][^285]
- **Gaurav Misra.** For a start-up, debt is a mortgage on a future engineer and how you outrun bigger firms. Each piece costs roughly one or two percent of daily time, and with too much you spend 80 to 90 percent of capacity on interest.[^355][^122]
- **Ryan Singer.** Engineering orgs can drift into refactoring all day; leaders must at some point choose to build what moves the needle.[^356]

**Where sources disagree.** How much capacity to give it. Misra's team dedicates a whole quarter to infrastructure and debt. Aakash gives no standard percentage, and reports that Google teams spend about a month a year on scalability and debt, which is my arithmetic for about 8 percent. No source supports a fixed 20 percent reserve, so I dropped it.[^357][^349]

**In the interview.** Expect "how do you prioritise tech debt against features?" Say: give each item a symptom and a number, rank it with the same tool as features, and ask engineering for sizes.

**Traps.**
- **Everything is debt, or none of it is.** **Fix:** require a symptom and a number for each item.
- **Invisible on a 2x2.** Debt looks like low value. **Fix:** score its interest, not its glamour.
- **Big-bang rewrites.** **Fix:** pay down in slices that ship.
- **Debt in every meeting.** It turns into a slogan. **Fix:** bring the number.[^349]

::: say
"The slow release costs us about 100 engineering days a year, and the fix is 40 days. It pays back in under five months, so I would put it in this quarter beside the feature work."
:::

**Go deeper.**
- [martinfowler.com](https://martinfowler.com/bliki/TechnicalDebt.html): the best short explanation of interest and principal; article.
- [martinfowler.com](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html): four kinds of debt; article.
- [news.aakashg.com](https://news.aakashg.com/p/tech-debt): a PM playbook with a business-case example; newsletter.
- [Lenny's Podcast, Gaurav Misra, 00:20:48](https://www.youtube.com/watch?v=PDobJV8wh1g&t=1248s): when debt is smart; podcast.

## Check yourself

::: recall
Q: Why does the goal come before you pick a prioritisation framework?
A: The same list ranks differently under different goals, and a score with no goal behind it is arithmetic without meaning. State the metric and what you are setting aside first.[^22]
Q: Write the RICE formula and name two scale differences between books.
A: (Reach x Impact x Confidence) / Effort. IIMA uses impact 3, 2, 1, 0.5 while IIMC goes down to 0.25, and effort is person-months in IIMA and IIMC but days or weeks in XLRI. See [RICE](#r2-prioritisation-and-delivery-frameworks~rice).[^28][^25]
Q: A sponsor lowers effort from 4 to 2 and raises confidence from 50 to 100 percent. What happens to a RICE score?
A: It rises fourfold with no change to the feature. Have a neutral person set confidence from evidence and engineering size effort. See [Confidence meter and GIST](#r2-prioritisation-and-delivery-frameworks~confidence-meter-and-gist).[^67]
Q: How do ICE multiplied and ICE averaged differ?
A: IIMA, IIMC and XLRI multiply, and the IIMB ConceptBook's text says average while its worked example multiplies. A 10, 10, 1 idea scores 100 multiplied against 125 for 5, 5, 5, but 7 against 5 averaged. See [ICE](#r2-prioritisation-and-delivery-frameworks~ice).[^358]
Q: When does MoSCoW break, and how do you fix it?
A: When every request becomes a Must. The DSDM guideline keeps Must effort at about 60 percent of capacity; write a Won't list and make each sponsor say what leaves. See [MoSCoW](#r2-prioritisation-and-delivery-frameworks~moscow).[^78]
Q: A job costs Rs 6 lakh a week of delay and takes 2 weeks. Another costs Rs 10 lakh a week and takes 5. Which first by WSJF?
A: 6 / 2 = 3.0 against 10 / 5 = 2.0, so the first. Check hard deadlines, which can override. See [Cost of delay and WSJF](#r2-prioritisation-and-delivery-frameworks~cost-of-delay-and-wsjf).[^120]
Q: What is the commonest OKR failure?
A: An output written as a key result, such as "ship Hindi onboarding". Ask what changes for users and measure that.[^158]
Q: What does a Shape Up pitch contain?
A: Five ingredients: the problem, the appetite, the solution, the rabbit holes and the no-gos. See [Shape Up](#r2-prioritisation-and-delivery-frameworks~shape-up).[^224]
Q: Your PRD is questioned in an interview. What do you spend time on?
A: Metrics and the north star you chose and why, then trade-offs. See [PRD](#r2-prioritisation-and-delivery-frameworks~prd).[^259]
Q: You launch autopay to 2 million users. What is your rollout plan?
A: Launch assessment, guardrails with stop numbers, a 1 percent canary held 48 hours, ramp on data not dates, a kill switch with a named owner. See [Staged rollout](#r2-prioritisation-and-delivery-frameworks~staged-rollout).[^286]
Q: What turns a pre-mortem into a decision tool?
A: Kill criteria: signals agreed in advance, each with a named action. See [Kill criteria](#r2-prioritisation-and-delivery-frameworks~kill-criteria).[^239]
Q: Video costs Rs 1.8 crore to build plus 0.4 crore a year, or Rs 0.2 crore to buy plus 0.6 crore a year. Which over three years?
A: Build 3.0 crore, buy 2.0 crore, so buy. Build would win only after about 8 years. See [Build, buy or partner](#r2-prioritisation-and-delivery-frameworks~build-buy-or-partner).[^335]
:::

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMB One Stop ConceptBook
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMC PM Casebook 2023-24
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- Google PM Strategy Q&A Series, Ashish Gayakwar
- ISB BTC Handbook 2024
- ISB BTC session notes: winning product case competitions 2026
- ISB Software Product Management course
Cited: 96 web sources, 122 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 11 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMB One Stop ConceptBook, p.30
[^2]: IIMA ProdMan PrepBook 2025-26, p.30
[^3]: XLRI Prometheus PM Casebook 2025, p.206
[^4]: IIMA ProdMan PrepBook 2025-26, p.25
[^5]: IIMA ProdMan PrepBook 2025-26, p.24
[^6]: IIMC PM Casebook 2023-24, p.9
[^7]: IIMC PM Casebook 2023-24, p.10
[^8]: IIMB One Stop ConceptBook, p.27
[^9]: XLRI Prometheus PM Casebook 2025, p.49
[^10]: FMS ProdSoc Product Casebook 2025-26, p.62
[^11]: IIMA ProdMan PrepBook 2025-26, p.29
[^12]: [atlassian.com](https://atlassian.com/agile/product-management/prioritization-framework)
[^13]: [aakashg.com](https://aakashg.com/product-prioritization-frameworks)
[^14]: Decode and Conquer, Lewis C. Lin, p.54
[^15]: Decode and Conquer, Lewis C. Lin, p.27
[^16]: ISB BTC Handbook 2024, p.90
[^17]: ISB BTC Handbook 2024, p.105
[^18]: IIMB Sigma PM Casebook 2025-26, p.31
[^19]: IIMB Sigma PM Casebook 2025-26, p.33
[^20]: [Lenny's Podcast, Shreyas Doshi Live, 00:14:44](https://www.youtube.com/watch?v=atS060bNpE0&t=884s)
[^21]: [news.aakashg.com](https://news.aakashg.com/p/how-to-prioritize-a-roadmap)
[^22]: [igotanoffer.com](https://igotanoffer.com/blogs/product-manager/prioritization-and-trade-off-interview-questions)
[^23]: ISB Software Product Management course, session 7
[^24]: [intercom.com](https://intercom.com/blog/rice-simple-prioritization-for-product-managers)
[^25]: IIMC PM Casebook 2023-24, p.11
[^26]: [Lenny's Podcast, Matt LeMay, 01:06:11](https://www.youtube.com/watch?v=ts9ZvlkeWGs&t=3971s)
[^27]: XLRI Prometheus PM Casebook 2025, p.43
[^28]: IIMA ProdMan PrepBook 2025-26, p.26
[^29]: IIMA ProdMan PrepBook 2025-26, p.254
[^30]: IIMA ProdMan PrepBook 2025-26, p.258
[^31]: IIMC PM Casebook 2023-24, p.94
[^32]: IIMB One Stop ConceptBook, p.29-30
[^33]: FMS ProdSoc Product Casebook 2025-26, p.74
[^34]: IIMB Sigma PM Casebook 2025-26, p.118
[^35]: IIMB Sigma PM Casebook 2025-26, p.83
[^36]: XLRI Prometheus PM Casebook 2025, p.44
[^37]: XLRI Prometheus PM Casebook 2025, p.221
[^38]: IIMA ProdMan PrepBook 2025-26, p.255
[^39]: IIMA ProdMan PrepBook 2025-26, p.27
[^40]: XLRI Prometheus PM Casebook 2025, p.223
[^41]: IIMB Sigma PM Casebook 2025-26, p.26
[^42]: [Lenny's Podcast, Vijay, 00:25:17](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1517s)
[^43]: [Lenny's Podcast, Vijay, 00:25:55](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1555s)
[^44]: [Lenny's Podcast, Jiaona Zhang, 00:22:46](https://www.youtube.com/watch?v=gLFZNzeylCc&t=1366s)
[^45]: [aakashg.com](https://aakashg.com/product-management-frameworks)
[^46]: [aakashg.com](https://aakashg.com/now-next-later-roadmap)
[^47]: [Lenny's Podcast, Sean Ellis, 01:27:36](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=5256s)
[^48]: [Lenny's Podcast, Itamar Gilad, 00:36:47](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2207s)
[^49]: FMS ProdSoc Product Casebook 2025-26, p.109
[^50]: [lennysnewsletter.com](https://lennysnewsletter.com/p/introducing-drice-a-modern-prioritization)
[^51]: [Lenny's Podcast, Sean Ellis, 01:29:06](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=5346s)
[^52]: [Lenny's Podcast, Sean Ellis, 01:28:21](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=5301s)
[^53]: IIMC PM Casebook 2023-24, p.12
[^54]: [growthmethod.com](https://growthmethod.com/ice-framework)
[^55]: [saastr.com](https://saastr.com/sean-ellis-founder-ceo-of-growthhackers-building-a-company-wide-growth-culture-video-transcript)
[^56]: IIMA ProdMan PrepBook 2025-26, p.37
[^57]: IIMC PM Casebook 2023-24, p.13
[^58]: XLRI Prometheus PM Casebook 2025, p.222
[^59]: IIMB One Stop ConceptBook, p.33
[^60]: IIMB One Stop ConceptBook, p.32
[^61]: [koji.so](https://koji.so/docs/ice-prioritization-framework)
[^62]: [Lenny's Podcast, Itamar Gilad, 00:36:12](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2172s)
[^63]: [Lenny's Podcast, Itamar Gilad, 00:37:28](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2248s)
[^64]: [Lenny's Podcast, Itamar Gilad, 00:38:22](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2302s)
[^65]: [Lenny's Podcast, Itamar Gilad, 00:21:36](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=1296s)
[^66]: [Lenny's Podcast, Itamar Gilad, 00:42:45](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2565s)
[^67]: [Lenny's Podcast, Itamar Gilad, 00:38:47](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2327s)
[^68]: [Lenny's Podcast, Itamar Gilad, 00:40:04](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2404s)
[^69]: [Lenny's Podcast, Itamar Gilad, 00:41:07](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2467s)
[^70]: [Lenny's Podcast, Itamar Gilad, 00:26:34](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=1594s)
[^71]: [Lenny's Podcast, Itamar Gilad, 00:29:02](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=1742s)
[^72]: [Lenny's Podcast, Itamar Gilad, 00:58:48](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3528s)
[^73]: [Lenny's Podcast, Itamar Gilad, 01:02:54](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3774s)
[^74]: [Lenny's Podcast, Matt LeMay, 01:03:13](https://www.youtube.com/watch?v=ts9ZvlkeWGs&t=3793s)
[^75]: [Lenny's Podcast, Sean Ellis, 01:29:45](https://www.youtube.com/watch?v=VjJ6xcv7e8s&t=5385s)
[^76]: IIMA ProdMan PrepBook 2025-26, p.35
[^77]: [productplan.com](https://productplan.com/glossary/moscow-prioritization)
[^78]: [agilebusiness.org](https://agilebusiness.org/dsdm-project-framework/moscow-prioririsation.html)
[^79]: FMS ProdSoc Product Casebook 2025-26, p.63
[^80]: IIMA ProdMan PrepBook 2025-26, p.36
[^81]: XLRI Prometheus PM Casebook 2025, p.38
[^82]: ISB BTC Handbook 2024, p.109
[^83]: ISB BTC Handbook 2024, p.18
[^84]: [productplan.com](https://productplan.com/glossary/kano-model)
[^85]: IIMA ProdMan PrepBook 2025-26, p.32
[^86]: [kanosurveys.com](https://kanosurveys.com/glossary)
[^87]: [metricgate.com](https://metricgate.com/docs/kano-model-feature-categorization)
[^88]: IIMA ProdMan PrepBook 2025-26, p.34
[^89]: IIMB One Stop ConceptBook, p.31
[^90]: IIMB One Stop ConceptBook, p.70
[^91]: [Lenny's Podcast, Paul Adams, 00:55:03](https://www.youtube.com/watch?v=R-Geamq9xc0&t=3303s)
[^92]: [Lenny's Podcast, Paul Adams, 00:56:44](https://www.youtube.com/watch?v=R-Geamq9xc0&t=3404s)
[^93]: [archive.uie.com](https://archive.uie.com/brainsparks/2012/10/17/uietips_kano_model_tool)
[^94]: [blogs.ed.ac.uk](https://blogs.ed.ac.uk/website-communications/kano-model-features-value)
[^95]: [askgib.substack.com](https://askgib.substack.com/p/ask-gib-a-summary-of-my-product-strategy)
[^96]: [quirks.com](https://quirks.com/articles/why-the-kano-model-wears-no-clothes)
[^97]: IIMA ProdMan PrepBook 2025-26, p.33
[^98]: Decode and Conquer, Lewis C. Lin, p.154-155
[^99]: Decode and Conquer, Lewis C. Lin, p.155-159
[^100]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.7
[^101]: [prodpad.com](https://prodpad.com/glossary/weighted-scoring)
[^102]: Decode and Conquer, Lewis C. Lin, p.25-27
[^103]: IIMA ProdMan PrepBook 2025-26, p.284
[^104]: IIMA ProdMan PrepBook 2025-26, p.285
[^105]: XLRI Prometheus PM Casebook 2025, p.34
[^106]: XLRI Prometheus PM Casebook 2025, p.88
[^107]: FMS ProdSoc Product Casebook 2025-26, p.57
[^108]: [Lenny's Podcast, Gibson Biddle, 00:44:15](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^109]: [Lenny's Podcast, Gibson Biddle, 00:45:19](https://www.lennysnewsletter.com/p/gibson-biddle-on-the-the-dhm-product)
[^110]: IIMC PM Casebook 2023-24, p.14
[^111]: [strategyn.com](https://strategyn.com/outcome-driven-innovation-process)
[^112]: [productboard.com](https://productboard.com/product-management-prompts-library/opportunity-scoring-framework)
[^113]: [prodpad.com](https://prodpad.com/glossary/opportunity-scoring)
[^114]: [strategyn.com](https://strategyn.com/outcome-driven-innovation/market-opportunity)
[^115]: [strategyn.com](https://strategyn.com/quantify-your-customers-unmet-needs)
[^116]: IIMB One Stop ConceptBook, p.22
[^117]: IIMA ProdMan PrepBook 2025-26, p.191
[^118]: [Lenny's Podcast, Vijay, 00:08:52](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=532s)
[^119]: [framework.scaledagile.com](https://framework.scaledagile.com/wsjf)
[^120]: [thelaterallens.substack.com](https://thelaterallens.substack.com/p/what-is-cost-of-delay)
[^121]: [blackswanfarming.com](https://blackswanfarming.com/urgency-profiles)
[^122]: [Lenny's Podcast, Gaurav Misra, 00:22:50](https://www.youtube.com/watch?v=PDobJV8wh1g&t=1370s)
[^123]: [doist.com](https://doist.com/blog/eisenhower-matrix)
[^124]: IIMB One Stop ConceptBook, p.87-88
[^125]: FMS ProdSoc Product Casebook 2025-26, p.56
[^126]: [Lenny's Podcast, Shreyas Doshi, 00:35:56](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^127]: [Lenny's Podcast, Kevin Weil, 00:26:53](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1613s)
[^128]: [Lenny's Podcast, Shreyas Doshi Live, 00:13:52](https://www.youtube.com/watch?v=atS060bNpE0&t=832s)
[^129]: [juran.com](https://juran.com/wp-content/uploads/2021/03/The-Non-Pareto-Principle-1974.pdf)
[^130]: [asq.org](https://asq.org/quality-resources/pareto)
[^131]: IIMA ProdMan PrepBook 2025-26, p.215
[^132]: IIMB One Stop ConceptBook, p.51-52
[^133]: XLRI Prometheus PM Casebook 2025, p.48
[^134]: [Lenny's Podcast, Melissa Tan, 00:59:50](https://www.youtube.com/watch?v=DoEfXj1b_ko&t=3590s)
[^135]: [Lenny's Podcast, Shreyas Doshi, 00:37:47](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^136]: [news.aakashg.com](https://news.aakashg.com/p/lno-framework-for-product-managers)
[^137]: [Lenny's Podcast, Shreyas Doshi, 00:36:47](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^138]: [Lenny's Podcast, Shreyas Doshi, 00:38:43](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^139]: [yourtechdiary.substack.com](https://yourtechdiary.substack.com/p/what-product-leaders-eventually-learn)
[^140]: [Lenny's Podcast, Shreyas Doshi, 01:04:36](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^141]: [Lenny's Podcast, Shreyas Doshi, 01:02:47](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^142]: [Lenny's Podcast, Shreyas Doshi, 01:03:48](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^143]: [Lenny's Podcast, Shreyas Doshi, 01:05:27](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^144]: [Lenny's Podcast, Shreyas Doshi, 01:08:51](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^145]: [Lenny's Podcast, Shreyas Doshi, 01:06:18](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^146]: [Lenny's Podcast, Shreyas Doshi, 01:09:45](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^147]: [satyajitrout.substack.com](https://satyajitrout.substack.com/p/the-less-common-way-to-decide-looking)
[^148]: [Lenny's Podcast, Shreyas Doshi, 00:46:12](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^149]: [Lenny's Podcast, Shreyas Doshi, 00:50:06](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^150]: [Lenny's Podcast, Shreyas Doshi, 00:47:58](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^151]: [Lenny's Podcast, Shreyas Doshi, 00:50:57](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^152]: [Lenny's Podcast, Shreyas Doshi, 00:51:22](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^153]: [Lenny's Podcast, Shreyas Doshi, 00:54:49](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^154]: [Lenny's Podcast, Shreyas Doshi, 00:48:46](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^155]: [whatmatters.com](https://whatmatters.com/faqs/okr-meaning-definition-example)
[^156]: IIMA ProdMan PrepBook 2025-26, p.208
[^157]: FMS ProdSoc Product Casebook 2025-26, p.17
[^158]: [cwodtke.medium.com](https://cwodtke.medium.com/why-key-results-need-to-be-results-7a223e6752b6)
[^159]: [productcompass.pm](https://productcompass.pm/p/okrs-101-advanced-techniques)
[^160]: IIMB One Stop ConceptBook, p.67
[^161]: XLRI Prometheus PM Casebook 2025, p.75
[^162]: [Lenny's Podcast, Christina Wodtke, 00:05:29](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=329s)
[^163]: [Lenny's Podcast, Christina Wodtke, 00:20:49](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=1249s)
[^164]: [Lenny's Podcast, Christina Wodtke, 00:47:51](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=2871s)
[^165]: [Lenny's Podcast, Matt LeMay, 00:45:24](https://www.youtube.com/watch?v=ts9ZvlkeWGs&t=2724s)
[^166]: [Lenny's Podcast, Matt LeMay, 00:47:26](https://www.youtube.com/watch?v=ts9ZvlkeWGs&t=2846s)
[^167]: [svpg.com](https://svpg.com/team-objectives-overview)
[^168]: [Lenny's Podcast, Shreyas Doshi, 00:57:19](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^169]: ISB BTC Handbook 2024, p.95
[^170]: [svpg.com](https://svpg.com/outcomes-are-hard)
[^171]: [news.aakashg.com](https://news.aakashg.com/p/how-to-measure-onboarding-advanced)
[^172]: [whatmatters.com](https://whatmatters.com/resources/google-okr-playbook)
[^173]: [rework.withgoogle.com](https://rework.withgoogle.com/en/guides/set-goals-with-okrs)
[^174]: [Lenny's Podcast, Christina Wodtke, 00:54:07](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=3247s)
[^175]: [Lenny's Podcast, Christina Wodtke, 00:54:29](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=3269s)
[^176]: [Lenny's Podcast, Christina Wodtke, 00:55:08](https://www.youtube.com/watch?v=kvkL18Ue0dE&t=3308s)
[^177]: [atlassian.com](https://atlassian.com/work-management/project-management/raci-chart)
[^178]: [atlassian.com](https://atlassian.com/team-playbook/plays/daci)
[^179]: [Lenny's Podcast, Melissa Tan, 00:54:36](https://www.youtube.com/watch?v=DoEfXj1b_ko&t=3276s)
[^180]: [Lenny's Podcast, Melissa Tan, 00:55:08](https://www.youtube.com/watch?v=DoEfXj1b_ko&t=3308s)
[^181]: [Lenny's Podcast, Melissa Tan, 00:55:33](https://www.youtube.com/watch?v=DoEfXj1b_ko&t=3333s)
[^182]: [ravi-mehta.com](https://ravi-mehta.com/how-to-hire-product-managers)
[^183]: IIMA ProdMan PrepBook 2025-26, p.8
[^184]: [bain.com](https://bain.com/insights/rapid-tool-to-clarify-decision-accountability)
[^185]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Stakeholder_analysis)
[^186]: [careerfoundry.com](https://careerfoundry.com/en/blog/product-management/stakeholder-management)
[^187]: XLRI Prometheus PM Casebook 2025, p.35
[^188]: XLRI Prometheus PM Casebook 2025, p.215
[^189]: [Lenny's Podcast, Vikrama Dhiman, 00:20:36](https://www.youtube.com/watch?v=ImSvm11GR0Y&t=1236s)
[^190]: [Lenny's Podcast, Vikrama Dhiman, 00:24:31](https://www.youtube.com/watch?v=ImSvm11GR0Y&t=1471s)
[^191]: ISB BTC Handbook 2024, p.123
[^192]: ISB BTC Handbook 2024, p.45
[^193]: Decode and Conquer, Lewis C. Lin, p.213-214
[^194]: ISB BTC Handbook 2024, p.37
[^195]: IIMA ProdMan PrepBook 2025-26, p.53
[^196]: FMS ProdSoc Product Casebook 2025-26, p.21
[^197]: IIMA ProdMan PrepBook 2025-26, p.52
[^198]: IIMA ProdMan PrepBook 2025-26, p.56
[^199]: IIMB One Stop ConceptBook, p.64
[^200]: XLRI Prometheus PM Casebook 2025, p.24
[^201]: [Lenny's Podcast, Melissa Perri, 00:14:48](https://www.youtube.com/watch?v=wbi9chsAHp4&t=888s)
[^202]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Waterfall_model)
[^203]: [scrumguides.org](https://scrumguides.org/scrum-guide.html)
[^204]: XLRI Prometheus PM Casebook 2025, p.25
[^205]: IIMB One Stop ConceptBook, p.65
[^206]: IIMA ProdMan PrepBook 2025-26, p.55
[^207]: IIMB One Stop ConceptBook, p.66
[^208]: IIMA ProdMan PrepBook 2025-26, p.54
[^209]: FMS ProdSoc Product Casebook 2025-26, p.20
[^210]: [Lenny's Podcast, Melissa Perri, 00:14:11](https://www.youtube.com/watch?v=wbi9chsAHp4&t=851s)
[^211]: [Lenny's Podcast, Melissa Perri, 00:15:57](https://www.youtube.com/watch?v=wbi9chsAHp4&t=957s)
[^212]: [Lenny's Podcast, Melissa Perri, 00:18:29](https://www.youtube.com/watch?v=wbi9chsAHp4&t=1109s)
[^213]: [Lenny's Podcast, Melissa Perri, 00:21:10](https://www.youtube.com/watch?v=wbi9chsAHp4&t=1270s)
[^214]: [Lenny's Podcast, Melissa Perri, 00:24:28](https://www.youtube.com/watch?v=wbi9chsAHp4&t=1468s)
[^215]: [Lenny's Podcast, Marty Cagan, 00:21:01](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1261s)
[^216]: ISB BTC Handbook 2024, p.42
[^217]: ISB BTC Handbook 2024, p.57
[^218]: [mountaingoatsoftware.com](https://mountaingoatsoftware.com/blog/what-are-story-points)
[^219]: [kanbanguides.org](https://kanbanguides.org/english)
[^220]: [atlassian.com](https://atlassian.com/agile/kanban)
[^221]: [Lenny's Podcast, Melissa Perri, 00:12:18](https://www.youtube.com/watch?v=wbi9chsAHp4&t=738s)
[^222]: [basecamp.com](https://basecamp.com/shapeup)
[^223]: [basecamp.com](https://basecamp.com/shapeup/1.2-chapter-03)
[^224]: [basecamp.com](https://basecamp.com/shapeup/1.5-chapter-06)
[^225]: [basecamp.com](https://basecamp.com/shapeup/2.2-chapter-08)
[^226]: [basecamp.com](https://basecamp.com/shapeup/2.1-chapter-07)
[^227]: [Lenny's Podcast, Ryan Singer, 00:19:39](https://www.youtube.com/watch?v=GF-yUANql0c&t=1179s)
[^228]: [Lenny's Podcast, Ryan Singer, 00:27:18](https://www.youtube.com/watch?v=GF-yUANql0c&t=1638s)
[^229]: [Lenny's Podcast, Ryan Singer, 00:29:51](https://www.youtube.com/watch?v=GF-yUANql0c&t=1791s)
[^230]: [Lenny's Podcast, Ryan Singer, 00:30:43](https://www.youtube.com/watch?v=GF-yUANql0c&t=1843s)
[^231]: [Lenny's Podcast, Ryan Singer, 00:39:05](https://www.youtube.com/watch?v=GF-yUANql0c&t=2345s)
[^232]: [Lenny's Podcast, Ryan Singer, 01:05:52](https://www.youtube.com/watch?v=GF-yUANql0c&t=3952s)
[^233]: [Lenny's Podcast, Vijay, 00:26:52](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1612s)
[^234]: [Lenny's Podcast, Vijay, 00:27:31](https://www.youtube.com/watch?v=t-2oXtZrlEc&t=1651s)
[^235]: [37signals.com](https://37signals.com/podcast/shape-up-roundtable)
[^236]: [svpg.com](https://svpg.com/the-alternative-to-roadmaps)
[^237]: [basecamp.com](https://basecamp.com/shapeup/3.4-chapter-13)
[^238]: IIMB One Stop ConceptBook, p.80
[^239]: [Lenny's Podcast, Annie Duke, 01:06:18](https://www.youtube.com/watch?v=svQMODvIGAE&t=3978s)
[^240]: Decode and Conquer, Lewis C. Lin, p.25
[^241]: IIMA ProdMan PrepBook 2025-26, p.15
[^242]: [aakashg.com](https://aakashg.com/write-user-stories)
[^243]: IIMA ProdMan PrepBook 2025-26, p.194
[^244]: [martinfowler.com](https://martinfowler.com/bliki/GivenWhenThen.html)
[^245]: [xp123.com](https://xp123.com/invest-in-good-stories-and-smart-tasks)
[^246]: Decode and Conquer, Lewis C. Lin, p.24
[^247]: IIMA ProdMan PrepBook 2025-26, p.18
[^248]: XLRI Prometheus PM Casebook 2025, p.207
[^249]: IIMB One Stop ConceptBook, p.68
[^250]: ISB BTC Handbook 2024, p.109-110
[^251]: [mountaingoatsoftware.com](https://mountaingoatsoftware.com/agile/user-stories)
[^252]: [Lenny's Podcast, Melissa Perri, 00:28:53](https://www.youtube.com/watch?v=wbi9chsAHp4&t=1733s)
[^253]: [Lenny's Podcast, Melissa Perri, 01:04:38](https://www.youtube.com/watch?v=wbi9chsAHp4&t=3878s)
[^254]: [atlassian.com](https://atlassian.com/agile/product-management/requirements)
[^255]: XLRI Prometheus PM Casebook 2025, p.8
[^256]: IIMB One Stop ConceptBook, p.70-71
[^257]: IIMA ProdMan PrepBook 2025-26, p.17
[^258]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.2
[^259]: ISB BTC Handbook 2024, p.53
[^260]: [Lenny's Podcast, Kevin Yien, 00:21:03](https://www.youtube.com/watch?v=xOTO98MXG9o&t=1263s)
[^261]: [Lenny's Podcast, Kevin Yien, 00:20:31](https://www.youtube.com/watch?v=xOTO98MXG9o&t=1231s)
[^262]: [Lenny's Podcast, Claire Vo, 00:58:00](https://www.youtube.com/watch?v=aXGo1o_baBo&t=3480s)
[^263]: [news.aakashg.com](https://news.aakashg.com/p/product-requirements-documents-prds)
[^264]: [svpg.com](https://svpg.com/discovery-vs-documentation)
[^265]: ISB BTC Handbook 2024, p.74
[^266]: XLRI Prometheus PM Casebook 2025, p.6
[^267]: [Lenny's Podcast, Ravi Mehta, 00:21:20](https://www.youtube.com/watch?v=tncs0m5pmQg&t=1280s)
[^268]: IIMA ProdMan PrepBook 2025-26, p.13
[^269]: IIMB Sigma PM Casebook 2025-26, p.88
[^270]: IIMB One Stop ConceptBook, p.67-68
[^271]: IIMA ProdMan PrepBook 2025-26, p.289
[^272]: [Lenny's Podcast, Janna Bastow, 00:23:05](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1385s)
[^273]: [Lenny's Podcast, Janna Bastow, 00:25:08](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1508s)
[^274]: [Lenny's Podcast, Janna Bastow, 00:31:29](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1889s)
[^275]: [Lenny's Podcast, Marty Cagan, 00:21:57](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1317s)
[^276]: [news.aakashg.com](https://news.aakashg.com/p/roadmaps-advanced-techniques)
[^277]: IIMB Sigma PM Casebook 2025-26, p.86-88
[^278]: [Lenny's Podcast, Janna Bastow, 00:41:15](https://www.youtube.com/watch?v=W3cvqPCGcck&t=2475s)
[^279]: [prodpad.com](https://prodpad.com/blog/invented-now-next-later-roadmap)
[^280]: [prodpad.com](https://prodpad.com/blog/now-next-later-roadmap)
[^281]: [producttalk.org](https://producttalk.org/product-roadmaps)
[^282]: IIMB One Stop ConceptBook, p.88
[^283]: [Lenny's Podcast, Paul Adams, 00:57:26](https://www.youtube.com/watch?v=R-Geamq9xc0&t=3446s)
[^284]: [svpg.com](https://svpg.com/the-opportunity-backlog)
[^285]: [svpg.com](https://svpg.com/discovery-judgement)
[^286]: ISB Software Product Management course, session 9
[^287]: [martinfowler.com](https://martinfowler.com/bliki/CanaryRelease.html)
[^288]: [sre.google](https://sre.google/workbook/canarying-releases)
[^289]: [developer.apple.com](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases)
[^290]: [support.google.com](https://support.google.com/googleplay/android-developer/answer/6346149)
[^291]: IIMA ProdMan PrepBook 2025-26, p.48
[^292]: IIMA ProdMan PrepBook 2025-26, p.49
[^293]: IIMA ProdMan PrepBook 2025-26, p.299
[^294]: IIMA ProdMan PrepBook 2025-26, p.296
[^295]: FMS ProdSoc Product Casebook 2025-26, p.3
[^296]: ISB BTC session notes: winning product case competitions 2026, p.5
[^297]: ISB BTC Handbook 2024, p.92
[^298]: [martinfowler.com](https://martinfowler.com/articles/feature-toggles.html)
[^299]: [Lenny's Podcast, Matt MacInnis, 00:31:48](https://www.youtube.com/watch?v=O_W76LR77Vw&t=1908s)
[^300]: [Lenny's Podcast, Itamar Gilad, 00:53:21](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=3201s)
[^301]: [Lenny's Podcast, Janna Bastow, 00:28:59](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1739s)
[^302]: [Lenny's Podcast, Janna Bastow, 00:29:23](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1763s)
[^303]: [Lenny's Podcast, Eric Ries, 00:30:44](https://www.youtube.com/watch?v=xzebbzIntFc&t=1844s)
[^304]: [Lenny's Podcast, Janna Bastow, 00:31:50](https://www.youtube.com/watch?v=W3cvqPCGcck&t=1910s)
[^305]: IIMA ProdMan PrepBook 2025-26, p.250
[^306]: IIMC PM Casebook 2023-24, p.77
[^307]: IIMA ProdMan PrepBook 2025-26, p.206
[^308]: XLRI Prometheus PM Casebook 2025, p.71
[^309]: XLRI Prometheus PM Casebook 2025, p.219
[^310]: XLRI Prometheus PM Casebook 2025, p.72
[^311]: [aced.io](https://aced.io/courses/product-strategy/how-to-answer-go-to-market-questions)
[^312]: [hbr.org](https://hbr.org/2007/09/performing-a-project-premortem)
[^313]: [Lenny's Podcast, Shreyas Doshi, 00:23:58](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^314]: [psychologytoday.com](https://psychologytoday.com/ie/blog/seeing-what-others-dont/202101/the-pre-mortem-method)
[^315]: [productcompass.pm](https://productcompass.pm/p/how-to-run-pre-mortem-template)
[^316]: [Lenny's Podcast, Shreyas Doshi, 00:24:50](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^317]: [Lenny's Podcast, Shreyas Doshi, 00:27:14](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^318]: [Lenny's Podcast, Shreyas Doshi, 00:27:51](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^319]: [Lenny's Podcast, Shreyas Doshi, 00:28:28](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^320]: [Lenny's Podcast, Shreyas Doshi, 00:31:11](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi)
[^321]: [Lenny's Podcast, Annie Duke, 01:05:25](https://www.youtube.com/watch?v=svQMODvIGAE&t=3925s)
[^322]: [Lenny's Podcast, Brian Tolkin, 00:35:55](https://www.youtube.com/watch?v=sRukk520Fds&t=2155s)
[^323]: IIMB One Stop ConceptBook, p.79
[^324]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.8
[^325]: IIMA ProdMan PrepBook 2025-26, p.138
[^326]: IIMA ProdMan PrepBook 2025-26, p.172
[^327]: ISB BTC session notes: winning product case competitions 2026, p.8
[^328]: Decode and Conquer, Lewis C. Lin, p.161-162
[^329]: [Lenny's Podcast, Annie Duke, 01:08:59](https://www.youtube.com/watch?v=svQMODvIGAE&t=4139s)
[^330]: [Lenny's Podcast, Annie Duke, 01:07:22](https://www.youtube.com/watch?v=svQMODvIGAE&t=4042s)
[^331]: [Lenny's Podcast, Annie Duke, 01:08:12](https://www.youtube.com/watch?v=svQMODvIGAE&t=4092s)
[^332]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.4
[^333]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.5
[^334]: IIMB One Stop ConceptBook, p.28
[^335]: Decode and Conquer, Lewis C. Lin, p.177
[^336]: [akfpartners.com](https://akfpartners.com/growth-blog/build-v.-buy)
[^337]: [aakashg.com](https://aakashg.com/build-vs-buy)
[^338]: Decode and Conquer, Lewis C. Lin, p.170-171
[^339]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.10
[^340]: IIMB One Stop ConceptBook, p.83
[^341]: IIMA ProdMan PrepBook 2025-26, p.79
[^342]: IIMA ProdMan PrepBook 2025-26, p.119
[^343]: [Lenny's Podcast, Austin Hay, 01:07:52](https://www.youtube.com/watch?v=B79p85DHLkU&t=4072s)
[^344]: [Lenny's Podcast, Austin Hay, 01:08:59](https://www.youtube.com/watch?v=B79p85DHLkU&t=4139s)
[^345]: [Lenny's Podcast, Marily Nika, 00:17:17](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=1037s)
[^346]: [svpg.com](https://svpg.com/four-big-risks)
[^347]: [martinfowler.com](https://martinfowler.com/bliki/TechnicalDebt.html)
[^348]: IIMA ProdMan PrepBook 2025-26, p.163
[^349]: [news.aakashg.com](https://news.aakashg.com/p/tech-debt)
[^350]: [martinfowler.com](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html)
[^351]: IIMA ProdMan PrepBook 2025-26, p.165
[^352]: IIMA ProdMan PrepBook 2025-26, p.127
[^353]: IIMA ProdMan PrepBook 2025-26, p.121
[^354]: [svpg.com](https://svpg.com/product-strategy-overview)
[^355]: [Lenny's Podcast, Gaurav Misra, 00:20:48](https://www.youtube.com/watch?v=PDobJV8wh1g&t=1248s)
[^356]: [Lenny's Podcast, Ryan Singer, 01:22:56](https://www.youtube.com/watch?v=GF-yUANql0c&t=4976s)
[^357]: [Lenny's Podcast, Gaurav Misra, 00:20:22](https://www.youtube.com/watch?v=PDobJV8wh1g&t=1222s)
[^358]: IIMB One Stop ConceptBook, p.32-33
