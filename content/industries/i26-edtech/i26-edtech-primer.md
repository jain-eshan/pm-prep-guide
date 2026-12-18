---
id: i26-edtech-primer
title: "Edtech: industry primer"
section: industries
order: 27
minutes: 92
level: reference
status: researched-unchecked
as_of: 2026-11-25
summary: "The industry primer research behind the Edtech brief."
group: industries
industry: i26-edtech
prereqs: [i26-edtech]
related: [i26-edtech-companies, i26-edtech-questions, i26-edtech-voices]
tags: [industry-playbook, edtech]
---

# Edtech: industry primer

Part of the [Edtech](#i26-edtech) brief.

Full breakdowns: [PhysicsWallah](#i26-edtech-companies~physicswallah), [Byju's](#i26-edtech-companies~byju-s), [Unacademy](#i26-edtech-companies~unacademy), [Coursera](#i26-edtech-companies~coursera), [Udemy](#i26-edtech-companies~udemy), [upGrad](#i26-edtech-companies~upgrad), [Eruditus](#i26-edtech-companies~eruditus), [Duolingo](#i26-edtech-companies~duolingo) and [Khan Academy](#i26-edtech-companies~khan-academy). [Short cards](#i26-edtech-companies~short-cards) for 7 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read the module. Write where you got stuck. Each prompt names where to look.

**1. PW's offline centres lose money in one quarter and make it in the next. Is the hybrid model working?** Separate segment definitions before you judge. Where to look: Strategic question 1 and Question bank 20 and 21.

**2. Design a product to move a free YouTube viewer of a JEE lecture into a paid batch.** Start from the moment of highest intent, not the app install. Where to look: Question bank 19 and Strategic question 2.

**3. Duolingo's daily users grew 29% but bookings grew 12%. What is going on?** Cut free versus paid, then price and mix. Where to look: Strategic question 3 and Question bank 5 and 6.

**4. Chat tools now give students a free year of an AI plan. What does that do to a Rs 4,000-a-year test-prep app?** Name which job disappears (doubt solving) and which stays (accountability). Where to look: Strategic question 2 and Question bank 27.

**5. Estimate the paying online users of a test-prep app in India.** Build from exam takers and a conversion assumption, then check against PW's 5.34 million paid users. Where to look: Question bank 29 and 31.
:::

## Industry primer


### What job the industry does

**Edtech does three different jobs under one name: it sells a result (test prep and degrees), a skill (upskilling and languages) or a tool (software for tutors and schools), and each one has a different payer, a different refund risk and a different way to fail.**

The common thread is that the buyer rarely uses the product. A parent pays for a teenager's NEET batch, an employer pays for a Coursera licence, a lender funds a degree. That gap between payer and user is why edtech sales get aggressive and why regulators now write rules about ads and refunds.

| Segment | The job | Who pays | Examples | The meter a PM watches |
|---|---|---|---|---|
| Test prep (JEE, NEET, UPSC, GATE) | Get a rank | Parents, aspirants | PhysicsWallah, Allen, Aakash, Unacademy | Paid users, collection per user, batch completion, result claims |
| K-12 and schools | Support school marks, run the classroom | Parents, schools | Byju's, Vedantu, Google Classroom, Teachmint | Schools signed, daily teacher use |
| Higher-ed and executive education | Earn a credential | Learner, lender, employer | upGrad, Eruditus, Coursera degrees | Enrolment per lead, completion, refund rate |
| Upskilling and marketplaces | Learn a job skill | Learner, employer | Coursera, Udemy, Simplilearn | Paid subscribers, enterprise customers, renewal |
| Language and habit apps | Build a daily practice | Individual subscriber | Duolingo | DAU, paid subscribers, bookings |
| Tutor and creator tools | Run a teaching business | The teacher | Teachmint, Classplus, Graphy | Teachers live, GMV per teacher |
| AI tutors | Answer and explain on demand | Free, or a bundled plan | Gemini, ChatGPT, Khanmigo | Weekly learners, learning gain, cost per hour |

::: idea
Ask four things of any edtech product: who pays and who uses, what promise is made (a rank, a job, a score), what the refund and result claim rules are, and what a free AI tool now does for nothing. If the answer to the last one is "the same thing", the product is selling accountability, not content.
:::

### How the money works

**Edtech earns by cohort fee, subscription or revenue share, and the cost lines that decide profit are teacher pay, marketing and (for hybrids) rent, so PW's margin jump in one year came from marketing falling and online scaling, not from cheaper teachers.**

The table gives one proxy per model. Companies define EBITDA differently, so read each row alone.

| Revenue line | Who pays | Latest figure | Margin or cost signal | As of |
|---|---|---|---|---|
| PW online cohorts | Students, parents | Rs 693.52 crore, up 26.4%; 1.5 million unique paying online users; Rs 4,280 average collection per user | Marketing Rs 87.92 crore, 7.1% of revenue (calculated) | Jul to Sep 2026[^1] |
| PW offline centres | Students, parents | Rs 540.87 crore, up 9%; 370 centres versus 314 a year earlier | Offline pre-Ind AS EBITDA loss Rs 8 crore (source one); segment profit Rs 68 crore, 12.57% margin (source two, different definition) | Jul to Sep 2026[^1][^2] |
| PW whole company | Mixed | Revenue Rs 1,242.26 crore; employee cost Rs 522.38 crore, 42.1% of revenue (calculated) | Reported EBITDA 28.0% (source one), 28.14% (source two) | Jul to Sep 2026[^1][^2] |
| PW FY25 cost base | Mixed | Salaries Rs 1,426 crore, about 44% of total expenditure; marketing Rs 448 crore, 15.5% of revenue (calculated) | Burn Rs 243 crore | FY25[^3] |
| Coursera consumer (incl. degrees) | Individual learners | $175.8M; degrees $12.4M, down from $14.3M | Down 9% normalised | Jul to Sep 2026[^4] |
| Coursera enterprise | Employers, governments | $200.9M; 11,897 customers, down 4% | Up 2% normalised | Jul to Sep 2026[^4] |
| Duolingo subscriptions | Individual subscribers | Revenue $309.0M; 13.1M paid subscribers; bookings $316.1M | Adjusted EBITDA margin 25.5%, down from 29.5% | Jul to Sep 2026[^5] |
| upGrad (degrees, upskilling) | Learners, often with a loan | Gross revenue Rs 2,070 crore; net loss Rs 130 crore; Ind AS EBITDA Rs 123 crore | Loss narrowed 52% | FY26[^6] |

Three mechanics follow. First, a cohort fee is collected up front and delivered over a year, so refunds and cash timing matter as much as revenue. Second, in degree and executive programmes the university usually takes a large revenue share and the platform pays for counsellors and ads (the often-quoted 40 to 60 percent share is an assumption here, not a sourced figure). Third, in a consumer app the free tier is the marketing budget, so Duolingo's 8.6% paid-to-monthly-user ratio (13.1M over 153.1M, calculated) is its conversion rate.[^5]

The PW revenue line shows how fast the hybrid scaled; the quarter's margin gain came with marketing down 31.6% from the previous quarter.[^2]

<figure class="chart"><figcaption><b>PhysicsWallah revenue from operations, Rs crore</b> <em>Rs crore</em><span class="cs"> PW revenue from operations, years ending March. FY24 and FY25[^3]; FY26[^7]. As of May 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="PhysicsWallah revenue from operations, Rs crore (Rs crore)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">1,000</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">2,000</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">3,000</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">4,000</text><text class="ax" x="153.7" y="264" text-anchor="middle">FY24</text><rect class="bar s1" x="82.5" y="136.4" width="140.8" height="111.6"/><text class="vl" x="152.9" y="132.4" text-anchor="middle">1,941</text><text class="ax" x="357.0" y="264" text-anchor="middle">FY25</text><rect class="bar s1" x="285.8" y="82.0" width="140.8" height="166.0"/><text class="vl" x="356.2" y="78.0" text-anchor="middle">2,887</text><text class="ax" x="560.3" y="264" text-anchor="middle">FY26</text><rect class="bar s1" x="489.2" y="23.8" width="140.8" height="224.2"/><text class="vl" x="559.6" y="19.8" text-anchor="middle">3,900</text></svg></figure>

The FY26 figure also hides a mix shift: offline revenue grew 31% to Rs 1,774 crore while offline average revenue per student fell 9% to Rs 36,625 as more lower-priced centres opened, and offline enrolments rose to 467,500.[^7] Figures differ across outlets: Q2 FY27 PAT is Rs 142.29 crore in one report and Rs 143.63 crore in another, so quote "about Rs 143 crore, double last year".[^1][^2]

### Value chain and who captures value

**Value in edtech sits with whoever owns the learner's trust at the moment of purchase (a teacher brand, a university, a streak habit), while content and payment rails are close to commodities.**

```diagram
type: tree
title: Edtech value chain, from learner to payout
tree: |
  Learner and payer (student, parent, employer)
    Discovery
      YouTube and search (free lectures, Google and Meta ads)
      Counsellors and referrals
    Brand and promise
      Teacher brand (PW's Alakh Pandey style creators)
      University brand (degree partners)
      Habit brand (a streak, a daily lesson)
    Delivery
      Live and recorded batches, app
      Offline centres (rent, staff)
      AI tutor layer
    Payment and credit
      UPI, cards, EMI and education loans (Razorpay, PhonePe, lenders)
    Outcome proof
      Exams (NTA, UPSC), degrees (UGC rules), job placement
```

Who captures value, in one line each: a creator-teacher captures it when the audience is theirs and not rented from an app; a university captures it through its brand and a revenue share; a payment or loan partner captures a thin fee but also carries the refund and default risk; Google and Meta capture it through the ad auction that feeds the funnel. <span class="badge unconfirmed">Unconfirmed</span> The PM point is that platforms with no owned audience (the 2021 cohort that bought growth) were the ones that collapsed, and the one that listed (PW) started from a free YouTube audience.[^8]

### Path of a test-prep student from free YouTube to paid batch to offline centre at PhysicsWallah

**The funnel runs on free content first, a low-priced online batch second and a physical centre third, and every hop asks the family for more money and more trust.**

```diagram
type: flow
title: Path of a student from a free lecture to an offline centre
steps:
  - Watch free | A student finds a free chapter lecture on YouTube while searching for a JEE or NEET topic.
  - See the batch offer | The video and channel point to a paid online batch in the PW app at a low fee compared with a classroom course.
  - Pay and join | The family pays by UPI or EMI, the student joins live and recorded classes with test series and doubt support.
  - Hit a wall | Scores plateau or the student needs discipline and peers, which is where an offline centre is pitched.
  - Move to a centre | The student enrols at a Vidyapeeth or Pathshala centre, paying a much higher fee for classroom and mentoring.
  - Renew or leave | The family renews for the next year or exits, and refund and result claims are tested.
```

The numbers frame each hop. Online collections average Rs 4,280 per paying online user, while offline revenue per student was Rs 36,625 in FY26, roughly 8.6 times higher (calculated, different bases, indicative only).[^1][^7] PW had 5.34 million paid users in FY26 and 353 centres across India and the UAE, so the offline rung is where most revenue per head sits.[^7] The free-to-paid and online-to-offline conversion rates are not published, so do not quote one.

PM questions the path raises: where is intent highest (the night before a mock test), what causes drop-off at "hit a wall" (batch completion, not content), and what the AI doubt layer does to the online rung. PW says AI resolves 80% of student queries at Rs 17 per hour to serve, a number to quote as company-reported.[^1]

### Path of a language learner from free app to paid plan at Duolingo

**Duolingo converts a free habit into a paid plan by letting the learner feel the limit (a cap on free lessons) after the streak has made quitting expensive.**

```diagram
type: flow
title: Path of a learner from first lesson to paid plan
steps:
  - Install and place | The learner picks a language and a daily goal, and takes a short placement or starts from zero.
  - Finish a lesson | A short exercise ends with a reward, and the first streak day starts.
  - Return by prompt | A notification and the streak counter bring the learner back the next day.
  - Meet a limit | The free plan limits how much a learner can do in a session, and the paid plan removes the limit and ads.
  - Upgrade | The learner buys a subscription, often a family or annual plan, and may be offered a higher tier with AI practice.
  - Stay or lapse | A paid learner renews while the streak survives, and a lapsed one falls back to the free tier.
```

Duolingo had 64.9 million daily users, 153.1 million monthly users and 13.1 million paid subscribers in Q3 2026, so about 42% of monthly users come daily (calculated) and fewer than one in eleven pays.[^5] Daily users grew 29% while bookings grew 12%, so growth is in the free base. The company guides Q4 bookings of $382 million and full-year bookings of $1,296 million, with daily-user growth similar to Q3's.[^5] The limit-and-upgrade step is the product choice to defend: it trades free engagement for conversion and can cost both if set wrong. The limit's exact rules are not sourced here. <span class="badge unconfirmed">Unconfirmed</span>

### Market structure and shares

**There is no reliable market-share table for Indian edtech, so use scale and status per player: PW is the listed leader in test prep, upGrad is consolidating, Byju's is in insolvency, and globally Coursera and Duolingo are the two public scale players.**

Funding explains the structure. Equity funding fell from about $4.3 billion in 2021 to $265 million in 2023, and $214 million in the first eight months of 2026, with 36 rounds in that period.[^9]

<figure class="chart"><figcaption><b>India edtech equity funding, USD million (selected years)</b> <em>USD million</em><span class="cs"> Tracxn equity funding as reported by CXOtoday. 2022, 2024 and 2025 are not in the source and are left out. As of 3 Sep 2026[^9][^8]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="India edtech equity funding, USD million (selected years) (USD million)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">1,250</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">2,500</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">3,750</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">5,000</text><text class="ax" x="153.7" y="264" text-anchor="middle">2021</text><rect class="bar s1" x="82.5" y="50.2" width="140.8" height="197.8"/><text class="vl" x="152.9" y="46.2" text-anchor="middle">4,300</text><text class="ax" x="357.0" y="264" text-anchor="middle">2023</text><rect class="bar s1" x="285.8" y="235.8" width="140.8" height="12.2"/><text class="vl" x="356.2" y="231.8" text-anchor="middle">265</text><text class="ax" x="560.3" y="264" text-anchor="middle">2026 Jan-Aug</text><rect class="bar s1" x="489.2" y="238.2" width="140.8" height="9.8"/><text class="vl" x="559.6" y="234.2" text-anchor="middle">214</text></svg></figure>

Tracxn counts 94 acquisitions and 7 public listings since 2021, five of them between July and November 2025.[^9]

| Player | Scale marker | Status | As of |
|---|---|---|---|
| PhysicsWallah | FY26 revenue Rs 3,900 crore; Rs 132.50 a share on 5 Nov 2026 versus issue price Rs 109 | Listed 18 Nov 2025; issue Rs 3,480 crore (fresh Rs 3,100 crore, offer for sale Rs 380 crore) | 5 Nov 2026[^10][^11] |
| upGrad | FY26 gross revenue Rs 2,070 crore, net loss Rs 130 crore | Acquiring Unacademy in an all-stock deal valued about Rs 2,055 crore ($218M); CCI cleared 7 Jul 2026; closing not confirmed on the pages read <span class="badge unconfirmed">Unconfirmed</span> | Aug 2026[^12][^6] |
| Unacademy | Peak valuation $3.4 billion in 2021, now about 90% lower | Being absorbed by upGrad; Gaurav Munjal to continue to lead | Jul 2026[^12] |
| Byju's (Think and Learn) | GLAS Trust claim about Rs 11,433 crore, over 99% of creditor votes | In insolvency; NCLT paused the bidding invitation (Form G) to 31 Aug 2026; later outcome not confirmed <span class="badge unconfirmed">Unconfirmed</span> | Jul 2026[^13] |
| Coursera (with Udemy) | Q3 2026 revenue $376.7M; 1.687M paid subscribers; 310M+ learners | Combination completed 11 May 2026; 0.800 Coursera share per Udemy share; about 59% and 41% ownership | Jul to Sep 2026[^4][^14] |
| Duolingo | Q3 2026 revenue $309.0M, 64.9M DAU | Public, guiding $1,296M FY26 bookings | Jul to Sep 2026[^5] |
| Eruditus | FY24 revenue Rs 3,733 crore (reported) | Private; later results not checked <span class="badge unconfirmed">Unconfirmed</span> | FY24 <span class="badge unconfirmed">Unconfirmed</span> |

Do not compare these as shares. PW and upGrad report Indian rupees on Indian fiscal years; Coursera and Duolingo report dollars on calendar quarters; Coursera's reported growth is mostly the Udemy merger (up 94% reported, down about 3% normalised).[^4]

Full breakdowns: [PhysicsWallah](#i26-edtech-companies~physicswallah), [Byju's](#i26-edtech-companies~byju-s), [Unacademy](#i26-edtech-companies~unacademy), [Coursera](#i26-edtech-companies~coursera), [Udemy](#i26-edtech-companies~udemy), [upGrad](#i26-edtech-companies~upgrad), [Eruditus](#i26-edtech-companies~eruditus), [Duolingo](#i26-edtech-companies~duolingo) and [Khan Academy](#i26-edtech-companies~khan-academy). [Short cards](#i26-edtech-companies~short-cards) for 7 more.

### Rules and regulators

**Edtech is regulated by consumer law (ads, refunds), education law (coaching and degrees), data law (children) and the courts (student welfare), and most of what is binding today is guidance and state law, while the big structural rules (children's data, a single higher-education regulator) are still arriving.**

Status tags: LAW (notified or in force), DRAFT (proposed), GUIDANCE (advisory, enforced by states or courts), VERIFY (not confirmed).

| Rule | What it says | Who is hit | Status as of 24 Nov 2026 |
|---|---|---|---|
| Ministry of Education coaching guidelines, Jan 2024 | No enrolment below age 16; no rank or mark guarantees; pro-rata refund within 10 days when a student leaves; fees cannot rise mid-course; counselling; Rs 25,000 first penalty and Rs 1 lakh second[^15] | Offline and hybrid coaching (PW centres, Allen) | GUIDANCE: states must frame and enforce |
| CCPA action on coaching ads | Order of 23 Feb 2026 fined Vajirao and Reddy Institute Rs 15 lakh for misleading UPSC result ads; total Rs 1.24 crore on 29 institutes and 57 notices[^16] <span class="badge unconfirmed">Unconfirmed</span> | Any result-claim advertiser | LAW (Consumer Protection Act, 2019); the dedicated coaching-ad guidelines date to late 2024 <span class="badge unconfirmed">Unconfirmed</span> |
| Supreme Court, Sukdeb Saha v Andhra Pradesh, 25 Jul 2025 | Institutions of 100 or more students need a qualified counsellor; avoid batching by performance and public shaming; states to notify registration and grievance rules within two months; district monitoring committees[^17] | Coaching centres, batch design | Court directions, binding on states |
| State laws | Rajasthan Coaching Centres (Control and Regulation) Bill 2025 was introduced 19 Mar 2025 and sent to a select committee; its final status needs checking. Assam's cabinet approved a similar law on 9 Mar 2025[^18] | Centres in Kota and Assam | VERIFY for Rajasthan (a PRS page lists it as Act 16 of 2025, not opened) <span class="badge unconfirmed">Unconfirmed</span> |
| DPDP Rules 2025 | Notified Nov 2025; child-data rules (verifiable parental consent, Rule 10) apply 18 months after publication, so around May 2027 (calculated)[^19] | Every app with under-18 users | LAW, child rules not yet in force |
| Viksit Bharat Shiksha Adhishthan Bill 2025 | Replaces UGC, AICTE and NCTE with one regulator; introduced 15 Dec 2025; joint committee formed 10 Feb 2026 and broadly backed it in July 2026[^20] | Online degree providers, universities | DRAFT: passage after July 2026 not confirmed <span class="badge unconfirmed">Unconfirmed</span> |

PM implications by rule: a no-rank-guarantee rule changes landing-page copy and counsellor scripts; a pro-rata refund rule makes annual upfront pricing a liability line; the 18-month child-data clock means a minor-user product needs a consent flow and no tracking of children before roughly May 2027; and a single regulator would decide how online degrees are approved. Not researched in this part and worth a quick check before an interview: RBI digital-lending effects on education loans and no-cost EMI complaints, GST on coaching, and ASCI edtech ad rules. <span class="badge unconfirmed">Unconfirmed</span>

### The last 24 months

**Since late 2024 the story is consolidation and a public market reset: a listing, two big combinations, a regulator-led clean-up of ads and welfare, and free AI plans from the large platforms.**

- **15 Jul 2025, Google.** Announced a free one-year Google AI Pro plan for students aged 18 and over in India (register by 15 Sep 2025), with Gemini homework help, Deep Research and NotebookLM. It prices a general AI tutor at zero against paid doubt-solving.[^21]
- **3 Oct (year not stated, likely 2026), PW, relevant to Razorpay and lenders.** PW sold its FinZ Finance loan book for Rs 96 crore, which moves education credit off an edtech's books.[^1] <span class="badge unconfirmed">Unconfirmed</span>

Sector and company events, newest first.

- **4 Nov 2026.** PW Q2 FY27: revenue Rs 1,242 crore, up 18.2%, online Rs 693.52 crore up 26.4%, 370 centres. The stock traded at Rs 132.50 on 5 Nov after touching Rs 140.25.[^1][^11]
- **Q3 2026 (Jul to Sep).** Duolingo reported daily users up 29% to 64.9 million and guided Q4 bookings of $382 million; Coursera reported $376.7 million revenue with a guided Q4 of $358 to $366 million.[^5][^4]
- **3 Sep 2026.** Tracxn: 2026 funding $214 million in eight months.[^9]
- **18 Aug 2026.** upGrad FY26: gross revenue Rs 2,070 crore, loss narrowed 52% to Rs 130 crore.[^6]
- **7 Jul 2026.** CCI cleared upGrad's all-stock acquisition of Unacademy (term sheet signed March 2026).[^12]
- **Jul 2026.** NCLT Bengaluru stayed Byju's Form G bidding until 31 Aug 2026 on the founders' challenge to the GLAS claim.[^13]
- **11 May 2026.** Coursera completed its combination with Udemy (announced 17 Dec 2025), at 0.800 Coursera share per Udemy share, keeping the Coursera name and NYSE ticker COUR.[^14]
- **23 Feb 2026.** CCPA fined a UPSC coaching institute Rs 15 lakh and flagged repeat violation.[^16]
- **15 Dec 2025.** VBSA Bill introduced in the Lok Sabha.[^20]
- **18 Nov 2025.** PW listed on NSE and BSE at an issue price of Rs 109 and closed day one at Rs 155, up 42.4%.[^10]
- **Nov 2025.** DPDP Rules notified with an 18-month runway for child-data duties.[^19]
- **25 Jul 2025.** Supreme Court issued student mental-health guidelines that reach coaching centres.[^17]

### India versus global

**India's edtech is now a profitable, exam-led hybrid business with a small funding pool and a consolidating field, while the global leaders are subscription and AI-exposed businesses that are shrinking, merging or racing to add users.** Funding is the clearest split. India's equity raised fell from $4.3 billion in 2021 to $214 million in the first eight months of 2026, with funded rounds down from 368 to 36.[^8] Public markets replaced venture money: PhysicsWallah listed at Rs 145 on NSE against an issue price of Rs 109 on 18 Nov 2025.[^22]

| Measure | India | Global | Source |
|---|---|---|---|
| Leader model | PhysicsWallah: online 55.8% and offline 43.5% of Rs 1,242 crore operating revenue, Q2 FY27 | Duolingo: subscriptions about 87% of revenue; Coursera: enterprise $200.9M and consumer $175.8M, Q3 2026 |[^1][^23][^4] |
| Profit | PW profit after tax Rs 142.29 crore (11.5% margin) | Duolingo net income $27.2M, adjusted EBITDA margin 25.5%; Chegg adjusted EBITDA margin 12% on falling revenue | same PW source,[^5][^24] |
| Growth | PW online revenue +26.4%, offline +9% year on year | Duolingo daily users +29%; Chegg revenue -40%; Coursera revenue -3% normalised | sources above |
| Consolidation | upGrad bought Unacademy (completed 1 Sep 2026, a little over $200 million, against about $3.44 billion valued in 2021) <span class="badge unconfirmed">Unconfirmed</span> | Coursera completed its Udemy combination on 11 May 2026 |[^25][^26] |

Three differences matter for a PM. India's payer is a parent or an aspirant paying a lump sum for an exam outcome, so trust and refunds decide the sale; the global payer is an individual or employer on a subscription. Indian exams (NEET, JEE, UPSC) set the product calendar, and one delayed result moved PW's enrolments between quarters.[^1] And the AI substitute arrives free in India: Google reported JEE and NEET study tools and a free year of Google AI Plus for eligible students, redeemable until 31 Dec 2026.[^27] Google is the substitute and a platform; Microsoft competes through LinkedIn Learning against Coursera's enterprise arm.

<figure class="chart"><figcaption><b>India edtech funded rounds per year (count)</b> <em>rounds</em><span class="cs"> <b>Funded rounds fell about 90 percent from 2021 to the first eight months of 2026.</b> Tracxn count as reported; equity raised fell from $4.3 billion to $214 million over the same span. As of Aug 2026.[^8]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="India edtech funded rounds per year (count) (rounds)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">100</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">200</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">300</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">400</text><text class="ax" x="204.5" y="264" text-anchor="middle">2021</text><rect class="bar s1" x="97.8" y="36.4" width="212.0" height="211.6"/><text class="vl" x="203.8" y="32.4" text-anchor="middle">368</text><text class="ax" x="509.5" y="264" text-anchor="middle">2026 (to Aug)</text><rect class="bar s1" x="402.8" y="227.3" width="212.0" height="20.7"/><text class="vl" x="508.8" y="223.3" text-anchor="middle">36</text></svg></figure>

### Open fights and where moats are real or weak

**A moat in edtech is real where it is a trusted teacher brand or a licensed degree, and weak where it is content that an AI tutor can now produce for free.**

| Fight | Moat view | Evidence |
|---|---|---|
| Online test prep versus offline centres | Real for PW: both grow and online margin is higher; offline is near break-even on cash | Online segment margin 36.1%, offline 12.6% (company definition); offline pre-IndAS EBITDA loss Rs 8 crore[^2][^1] |
| Free AI tutors versus paid coaching | Weak for generic doubt solving; real for accountability, batches and mock exams | Google JEE and NEET tools in Search and Gemini[^27] |
| Homework help | Gone: a single-purpose answer product lost to a general chatbot | Chegg revenue $46.5M, down 40% year on year, legacy service winding down[^24] |
| Course marketplace after the merger | Mixed: scale is real, consumer demand is not | Consumer revenue down 9% normalised; enterprise net retention 93%[^4] |
| Gamified consumer app | Real: streaks and habit, plus now video calls | 64.9M daily users, 72.9% gross margin[^5] |
| Growth-at-all-costs players | Weak: Byju's still in insolvency resolution since July 2024; Unacademy sold at a fraction of its peak |[^8][^25] |
| Government free coaching | Unclear: a plan for free online competitive-exam coaching was reported in Aug 2026; the research did not open the primary notice <span class="badge unconfirmed">Unconfirmed</span> |[^8] |

The pattern: the moat holds when a human is accountable for the outcome (a teacher, a university, a streak the user will not break), and it fails when the product is information.

### What PMs in this industry worry about

**An edtech PM worries about outcomes and trust first, then about seasonality in the exam calendar, then about the AI substitute eating the free tier.**

- **Outcome claims.** The consumer regulator fined 28 coaching institutes a total of Rs 1,09,60,000 after 157 notices, for inflated success claims and hidden course details (as of 25 Dec 2025).[^28] <span class="badge unconfirmed">Unconfirmed</span> The PM question is how to show results without a claim that you cannot defend per student.
- **Children's data.** The Digital Personal Data Protection regime treats anyone under 18 as a child, requires verifiable parental consent and bars tracking and targeted ads aimed at children.[^29] Tracxn reports full compliance is due by May 2027.[^8] Business-to-institution products pass the duty to the school; direct-to-parent apps do not get that exemption.[^29]
- **Seasonality.** PW swung from an Rs 87 crore loss in Q1 FY27 to Rs 142 crore profit in Q2 because the NEET UG results moved to 16 July and enrolments landed in Q2.[^1] Never read one quarter alone.
- **AI cost versus price.** PW's AI tutor costs about Rs 17 per hour to serve, against average collection of Rs 4,280 per online user.[^1] Duolingo guided gross margin down 90 basis points to 72.0% in Q4 as AI features roll out.[^5]
- **Learning that does not stick.** In a trial of nearly 1,000 students, unrestricted GPT help lifted practice scores 48% but cut exam scores 17%; a hinting tutor lifted practice 127% with exam scores about equal to control.[^30] Product design, not model quality, decides which result you get.
- **Paid conversion versus users.** Duolingo's paid subscribers grew 14% while daily users grew 29%.[^23]

### Metrics that matter

**Edtech runs on one outcome metric, learner progress or exam result, and one money metric, revenue per paying learner, with refund rate and AI cost per learner as the guardrails.** The tree runs from revenue to the levers a PM can move.

```diagram
type: tree
title: Driver tree for an edtech product (test prep, app or marketplace)
tree: |
  North star: learners who reach their goal and renew or refer
    Revenue = paying learners x revenue per paying learner
      Paying learners
        Free to paid conversion (trial, demo class, free tier)
        Reactivation and renewal (cohort retention, streaks)
        Acquisition cost per paying learner (ads, referrals, counsellors)
      Revenue per paying learner
        Price and plan mix (batch, subscription, family plan)
        Upsell (test series, offline centre, degree)
    Learning engine
      Weekly active learning hours per learner
      Completion and mock-test scores
      Teacher or tutor hours per learner (supply)
    Cost
      Content and teacher payout, centre rent
      AI cost per learning hour
      Support and refunds
    Guardrails
      Refund and complaint rate
      Outcome claims that can be proved per student
      Children's data consent coverage
```

| Metric | What it tells you | Latest figure | Source |
|---|---|---|---|
| Unique transacting online users | Paying base for test prep | PW 1.5 million, +12.9% year on year (Q2 FY27) |[^1] |
| Collection per online user | Price and mix | PW Rs 4,280, +10.6% | same |
| Offline centres | Capex and rent exposure | PW 370 centres against 314 a year earlier; 25 to 30 more planned per year | same |
| Daily active users and DAU to MAU | Habit | Duolingo 64.9M DAU, 153.1M MAU: stickiness 42.4% (calculated) |[^5] |
| Paid share of monthly users | Conversion | Duolingo 13.1M paid over 153.1M MAU: 8.6% (calculated) | same |
| Paid subscribers and enterprise retention | Marketplace health | Coursera 1.687M paid subscribers (+30% reported); enterprise net retention 93% |[^4] |
| Gross margin after AI | Cost to serve | Duolingo 72.9% in Q3, guided 72.0% in Q4 |[^5] |
| Segment margin | Where profit sits | PW online 36.1%, offline 12.6% (company definition) |[^2] |

### Strategic questions the industry faces

1. PW is adding 25 to 30 offline centres a year while online grows faster. Should it keep building centres? (strategy; PhysicsWallah)
2. Google gives JEE and NEET study tools and a free year of AI Plus to students. How should a test-prep company respond? (strategy)
3. Duolingo's daily users grew 29% but paid subscribers only 14%. How would you close the gap? (metrics)
4. Coursera now owns Udemy, and its consumer revenue is falling on a normalised basis. What should the combined company do about the consumer business? (strategy; Microsoft's LinkedIn Learning is the rival)
5. PW's AI tutor costs about Rs 17 an hour. Estimate whether it can be offered to every paying online learner. (estimation)
6. PW lost Rs 87 crore in Q1 FY27 and made Rs 142 crore in Q2. How would you investigate whether the profit is real? (RCA)
7. Under India's data protection rules, a parent must consent for any learner under 18. Design the sign-up flow for a direct-to-student app. (design)
8. Chegg's revenue fell 40% year on year and it is exiting homework help. What would you build with a small team and about $44 million of cash? (strategy)

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. PW offline centres (strategy).**
- *Way in.* The test is whether you see offline as a trust and retention engine, not a legacy cost. Stance: keep building, but gate each centre on payback.
- *Breaks down with.* Centre payback = capex plus rent against contribution per seat, and the online upsell it creates.

**Q2. Free AI study tools from Google (strategy).**
- *Way in.* Generic doubt solving is now free, so the test is what a paid product still owns. Stance: sell accountability, not answers.
- *Breaks down with.* Value stack: content, doubt resolution, accountability, credentials. Only the last two resist substitution.

**Q3. Duolingo conversion gap (metrics).**
- *Way in.* Daily users are growing faster than payers, which is a monetisation question, not a demand one. Stance: raise conversion without harming the habit.
- *Breaks down with.* Paid share = daily users x paid conversion, split by market mix.

**Q4. Coursera consumer after Udemy (strategy).**
- *Way in.* The test is whether you will shrink, bundle or pivot a consumer line that is falling. Stance: protect margin and move buyers toward enterprise and skills credentials.
- *Breaks down with.* Revenue by consumer and enterprise, then net retention (93%) and paid subscribers.

**Q5. AI tutor cost at PW (estimation).**
- *Way in.* The test is arithmetic with a sanity check. Stance: full-time use does not fit the price, so cap it.
- *Breaks down with.* Cost per learner = hours per day x days x cost per hour. At 15 minutes a day: 75 hours, Rs 1,275, about 30% of collection (calculated).

**Q6. Q1 loss to Q2 profit (RCA).**
- *Way in.* Confirm the swing is timing, not a one-off. Stance: seasonality first, then cost, then accounting.
- *Breaks down with.* Profit = revenue by segment minus teacher, marketing and rent, with revenue recognised over the course, and cash collected up front.

**Q7. Sign-up for under 18s (design).**
- *Way in.* Consent must be real, and the flow must not lose most students. Stance: verify the parent, not the child.
- *Breaks down with.* Funnel: sign-up, parent contacted, parent verified, learner active.

**Q8. Chegg with a small team (strategy).**
- *Way in.* The test is picking a defensible niche after a collapse. Stance: build where AI is a feature, not the product.
- *Breaks down with.* Criteria: cost to reach a customer, size of market, AI substitution risk.

### Feature and product stack {fold}

**Every edtech product does one of five jobs: it sells a cohort of teaching time (test-prep batches, live and recorded), it sells practice and feedback (tests, doubts, AI tutors), it keeps a habit alive (streaks), it sells a credential (certificates and degrees), or it sells software to the people who teach (teacher and school tools); the PM question is always what makes the learner finish, because the payer is buying an outcome, not a video.**

Each line gives what the feature does, who launched it, limits and numbers with chips, and the PM question it raises. Where the research opened no source the line says so and carries no number. Data is as of 24 Nov 2026 unless a line gives its own date. Company claims are marked as claims. Public digital learning (DIKSHA, SWAYAM, PM eVidya) is the [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief, UPI and EMI rails are the [payments and UPI](#i01-payments-upi) brief, education loans are the [banking and lending](#i17-banking-lending-cards) brief, consumer AI products are the [consumer AI](#i10-consumer-ai) brief, YouTube is the [social and messaging](#i08-social-messaging-creator) brief, gamification mechanics are the [gaming](#i16-gaming) brief.

#### Test prep and school learning

| Feature | What it does and who | Limits and numbers | PM question |
|---|---|---|---|
| Test-prep batches (cohorts) | A fixed course for one exam (JEE, NEET, UPSC, SSC, banking, CUET) with a start date, a teacher and a price. PhysicsWallah, Allen, Aakash, Unacademy, Testbook, Adda247. | PhysicsWallah had 1.5 million unique transacting online users in Q2 FY27, up 12.9 percent, with average collection per user of Rs 4,280, up 10.6 percent.[^1] Batch fee tables by exam were not opened. <span class="badge unconfirmed">Unconfirmed</span> | A batch is a fixed-price promise. If a student drops in month three, who keeps the revenue and who refunds it? |
| Live classes | Scheduled video lessons with chat and polls. All test-prep players, plus Teachmint and Classplus for tutors. | The research opened no live-attendance or concurrency figure for any player. <span class="badge unconfirmed">Unconfirmed</span> | Live is expensive and recorded is cheap. What share of a batch must attend live for the cohort effect to be worth the cost? |
| Recorded lectures and YouTube | Free or cheap video as the top of the funnel. PhysicsWallah's YouTube channel. | 13.7 million YouTube subscribers for PhysicsWallah, per a 10 Nov 2025 article about the IPO.[^31] | Free videos build trust. What conversion from a free viewer to a paid batch is realistic, and how would you measure it without double counting? |
| Doubt solving | A student posts a question photo or text and gets a worked answer from a tutor or a model. Doubtnut (now Allen, not verified), Photomath, Brainly, Chegg, in-app PW tools. | PhysicsWallah says automated systems resolve 80 percent of student support queries (a company claim about support, not doubts).[^1] The research opened no doubt-solving volume figure. <span class="badge unconfirmed">Unconfirmed</span> | A doubt answered by a model is cheap. How do you stop it becoming homework copying, and how do you tell a good answer from a plausible one? |
| Test series and analytics | Mock exams in exam format with rank, percentile and weak-topic reports. Testbook, PW, Allen. | Testbook reported about 5 crore (50 million) student visits a year and contributed nearly 64 percent of Classplus consolidated FY24 revenue.[^32] NEET UG 2026 had 22,79,743 registrations and 19,99,895 appeared.[^33] | A rank report is the product. What do you do for the student who sees rank 90,000 of 100,000 and quits? |
| Offline and hybrid centres | A physical branch with classes, a test hall and a library, sold alongside the app. PhysicsWallah Vidyapeeth and Pathshala, Allen, Aakash. | PhysicsWallah had 370 offline centres in Q2 FY27 against 314 a year earlier, and offline revenue of Rs 540.87 crore, up 9 percent.[^1] The IPO earmarked Rs 460.1 crore for fit-outs and Rs 548.3 crore for lease payments.[^31] | Why would an online brand build rent-heavy centres? Is offline an acquisition channel, a trust signal or a higher-price product? |
| Parent apps and progress reports | A view for the payer: attendance, test scores, fee dues. School ERPs, Teachmint, test-prep apps. | The research opened no parent-app usage number. Parental consent for under-18 data is a legal duty under the DPDP Rules, see the rules section.[^34] | The parent pays and the child uses. Which metric belongs to whom, and what must the parent never see without the child knowing? |

#### Practice, AI and habit

| Feature | What it does and who | Limits and numbers | PM question |
|---|---|---|---|
| ChatGPT Study Mode | A mode that asks the student guiding questions and quizzes instead of giving the answer straight away. OpenAI, announced 29 Jul 2025. | Open to logged-in Free, Plus, Pro and Team users; Edu followed.[^35] | If the free tutor is one tap away, what does a Rs 4,280 coaching spend buy that it cannot? |
| ChatGPT Go free in India | A low-price ChatGPT tier given free for 12 months to users in India from 4 Nov 2025. OpenAI. | Normally under USD 5 a month; about 10 times more usage than the free tier. India is OpenAI's second-largest market.[^36] | A free year lands in November 2026. What happens to student habits when the price returns? The [consumer AI](#i10-consumer-ai) brief holds the product view. |
| Google AI Pro for students and Guided Learning | A free one-year AI Pro plan for students in India aged 18 and over, announced 15 Jul 2025 with sign-up by 15 Sep 2025, with Gemini 2.5 Pro, NotebookLM (5 times the limits) and 2 TB of storage. Google. | Google says about 2 million students in India have free access, India is the top country using Guided Learning and Gemini and NotebookLM work in 10 Indian languages (Google blog, 7 Nov 2025; company claims).[^21][^37] | Google gives away what edtech sells. Does it also take the student's data and habits, and who pays the model bill at renewal? Affects: Google. |
| Khanmigo | An AI tutor and teacher assistant inside Khan Academy. Khan Academy, with Microsoft. | Free to every US teacher via Microsoft's donated infrastructure, announced at Microsoft Build, May 2024; more than 20 teacher tasks; student access only through school or district programmes, and under-18 users need parental consent or a district deal.[^38] | A nonprofit tutor on a corporate model bill. What is the exit if the sponsor changes terms? Affects: Microsoft. |
| PW AI Tuto and AI support | A voice-based one-to-one AI tutor in development, with an estimated cost to serve of Rs 17 per hour; automated systems resolve 80 percent of support queries and write 92 percent of internal code (company claims). PhysicsWallah. | Estimated cost, not a launch price.[^1] | Rs 17 an hour is cheap against a human tutor but large against Rs 4,280 a year of collection. How many hours can a student use before the tutor loses money? See the AI cost worked example in the technology section. |
| Claude for Education and learning mode | A university tier and a tutoring-style mode from Anthropic. | The research saw only a search-result headline dated 2 Apr 2025 for the university tier, not an opened page. <span class="badge unconfirmed">Unconfirmed</span> | A tutor that withholds answers frustrates some students. How do you set the default? |
| Streaks and gamification | Daily streaks, leagues, avatar collections and notifications that pull a learner back. Duolingo. | Duolingo had 64.9 million daily active users and 13.1 million paid subscribers in Q3 2026, up 29 percent and 14 percent; its letter calls the Avatar Collections event one of its biggest experiment wins for lesson completion.[^5] Mechanics are the [gaming](#i16-gaming) brief. | A streak lifts opens and can lift anxiety. What guardrail stops you from selling worry? |
| Duolingo Video Call and Max | A spoken-practice character; Max, the top tier, is being sunset with existing users moved to a Super family plan at the same price (Q3 2026). Duolingo. | Unlimited Video Call is going to new Super subscribers, with all Super subscribers expected by year-end.[^5] | Why retire a premium tier? Is the feature a reason to upgrade or a reason to stay? |

#### Credentials, degrees and money

| Feature | What it does and who | Limits and numbers | PM question |
|---|---|---|---|
| Certificates | A shareable proof of completion. Coursera, Udemy, upGrad, Simplilearn, PW Skills. | The research opened no certificate-completion or employer-recognition number. <span class="badge unconfirmed">Unconfirmed</span> GST at 18 percent applies to online certification courses.[^39] | A certificate is cheap to issue and hard to trust. What makes an employer believe it? |
| Online and ODL degrees | A UGC-recognised degree delivered online, often with a platform running marketing, content and support for a university. upGrad, Coursera, Eruditus, Great Learning, NMIMS and Manipal online. | A UGC circular of 28 Jul 2026 lets HEIs already approved for a two-year PG in ODL or online mode offer a one-year PG in the same discipline to holders of a four-year honours degree.[^40] | Who owns the student, the university or the platform? What happens to a degree if approval lapses? |
| Marketplace courses | A catalogue of courses sold by single creators or universities with a revenue share. Udemy, Coursera. | Coursera and Udemy closed their combination around 11 May 2026 per search-result headlines the research did not open; the module's company cards hold the terms. <span class="badge unconfirmed">Unconfirmed</span> | A marketplace lives on supply quality. How do you keep a long tail from becoming a junk drawer? |
| Education EMI and loans | Monthly instalments through an NBFC or bank partner, sometimes advertised as no cost. Test-prep and degree sellers with lenders. | The research opened no 2026 edtech EMI volume or complaint count. The [banking and lending](#i17-banking-lending-cards) brief holds education loans. <span class="badge unconfirmed">Unconfirmed</span> | EMI lifts conversion and moves risk to the lender. What happens to the student's credit score if a course is cancelled? |
| Teacher and tutor tools | Software for classes, fee collection and apps under a tutor's own brand. Teachmint, Classplus, Graphy, Google Classroom, Khanmigo. | Teachmint FY25 operating revenue was Rs 74 crore, up 4.3 times, with a loss of Rs 46.6 crore, and revenue came mainly from smart classroom panel sales and related services.[^41] Classplus consolidated FY24 revenue was Rs 213 crore.[^32] | Tools sell to teachers who then compete with the platform. Where is the line between customer and competitor? |
| Fee and school payments | Fee collection by schools and colleges through UPI, cards and mandates. Razorpay, PhonePe, Paytm, Cashfree. | A Business Today article dated 15 Sep 2026 says education payments up to Rs 2,000 are free of MDR on UPI and larger ones follow a flat or capped structure; it names no regulation.[^42] <span class="badge unconfirmed">Unconfirmed</span> Affects: Razorpay, PhonePe. | If a fee payment earns the processor almost nothing, what else does the processor sell the school? |

### Who the platform serves {fold}

**Every segment hires edtech for a different job: a Class 11 student wants a rank, a parent wants proof the fee was worth it, a teacher wants a classroom that pays on time, a working professional wants a promotion, and a school wants fewer admin hours.**

Each line gives the job, the pain, what they use and a sourced number where a search turned up one. Where a search turned up none this page says so. A number for women and girls, rural and feature-phone users, seniors and disability access needs a UDISE, ASER, AISHE or NSSO source that the research did not open; those lines say so and do not guess.

- **Kids and teens (under 18).** Job: pass the board exam, get an exam rank, learn a language. Pain: pressure and screen time. Product: apps, batches, Duolingo, Khanmigo. A "child" under the DPDP Act is anyone under 18, and the Rules require verifiable consent from a parent before processing the data.[^29] The MoE guidelines bar coaching enrolment below 16.[^43]
- **Gen Z (18 to 24).** Job: homework, notes, exam prep, a cheap skill. Pain: cost. Product: free AI plans. Google says India has Gemini's largest global base of 18 to 24 year-olds (company claim).[^37]
- **Parents as payers.** Job: a safe, visible result. Pain: refunds, hard sell and false rank claims. Product: parent app, counsellor call, EMI. A Rs 50,000 coaching course carries Rs 9,000 of GST at 18 percent.[^39] The MoE guidelines require a pro-rata refund within 10 days.[^43]
- **Teachers as supply.** Job: income, reach, less admin. Pain: platform dependence and payout disputes. Product: Teachmint, Classplus, Graphy, creator-led batches. Teachmint's revenue is now mainly hardware and related services, and it discontinued the Teachmore course-selling offering.[^41] Teacher payout and gig status were not researched. <span class="badge unconfirmed">Unconfirmed</span>
- **Women and girls.** Job: safe access to study and skills. Pain: shared phones, lower device access. The research opened no gender split for any platform. <span class="badge unconfirmed">Unconfirmed</span> The Rajasthan Act requires a counselling system and a 24x7 call centre option, which matter most for students living away from home.[^44]
- **Tier 2 and 3 and Hindi-medium.** Job: coaching quality without a move to Kota. Pain: language, price, connectivity. Product: low-price online batches, Hindi content, hybrid centres. Gemini and NotebookLM work in 10 Indian languages (company claim).[^37] A sourced split of PW or Allen users by city tier was not found. <span class="badge unconfirmed">Unconfirmed</span>
- **Rural and feature-phone users.** Job: any lesson on a weak signal. Pain: bandwidth and device. The research opened no figure. <span class="badge unconfirmed">Unconfirmed</span> Public digital learning is the [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief.
- **College students.** Job: degree credit, placement skills, AI help. Product: Google AI Pro free plan for 18 and over, NotebookLM, Coursera for Campus. The Google offer reached about 2 million students in India (company claim).[^37]
- **Working professionals.** Job: a raise or a switch. Pain: time, cost, completion. Product: upGrad, Eruditus, Coursera, Scaler, Masai, online MBAs. GST at 18 percent applies to online certification and executive education.[^39]
- **Seniors and lifelong learners.** The research opened no source; treat as out of scope with a reason in the coverage map.
- **Disability access.** The DPDP Act calls for consent from a lawful guardian of a person with disability.[^29] Accessibility standards for learning apps were not researched. <span class="badge unconfirmed">Unconfirmed</span>
- **Schools and institutions (B2B2C).** Job: attendance, fees, classes, parent contact. Product: Teachmint's classroom panels, Google Classroom, Khanmigo for districts. Khanmigo student access runs only through school or district programmes.[^38] Educational institutions are exempt from some DPDP child-data duties when processing for teaching and safety, so a B2B platform shifts consent to the school; B2C platforms get no such exemption.[^29]
- **Enterprises (L&D).** Job: train staff at scale. Product: Coursera and Udemy business plans, LinkedIn Learning, upGrad Enterprise. No sourced enterprise figure was opened in this part; the Coursera and Udemy cards carry them. <span class="badge unconfirmed">Unconfirmed</span>

### Model P&Ls {fold}

**Four business models earn in edtech, and each fails at a different line; read the unit economics before judging growth.** The P&Ls below are representative, not any one company's accounts, and each says which line is sourced and which is assumption.

#### Test-prep hybrid (proxy: PhysicsWallah Q2 FY27; unit: Rs 100 of revenue)

**PhysicsWallah turns Rs 100 of revenue into Rs 22.19 of operating profit, but people (Rs 42.05 of salaries and share-based pay) and the centre network (Rs 9.10 of depreciation and Rs 2.09 of interest, mostly leases) take much of it, and Rs 7.44 of the Rs 16.83 that reaches profit before tax is treasury income, so the model earns on online batches and only breaks even on classrooms.**

Unit and base: Rs 100 of PhysicsWallah consolidated revenue from operations, Rs 1,242.26 crore for the quarter to 30 Sep 2026 (Q2 FY27)[^1][^45]. The company is the listed hybrid: online batches and an app, plus offline centres (370 at Q2 FY27, 167 of them Vidyapeeth)[^1][^46]. This page uses one recent quarter because the FY26 filings and the November 2025 RHP show the same shape on older, partly loss-making numbers. FY25 employee cost was Rs 1,426 crore on revenue of Rs 2,887 crore (49.4%, calculated) and marketing Rs 448 crore (15.5%, calculated)[^3], and the RHP showed employee cost at about 48.5% of FY25 revenue (calculated from the IPO note)[^47]. The IPO had a price band of Rs 103 to Rs 109 and was up to Rs 3,480 crore, of which Rs 3,100 crore fresh[^47]. Teacher pay is not a disclosed line: some faculty sit in salaries and some are consultants paid through other costs, so the salary line is the closest sourced proxy, not the teacher bill.

The reported "EBITDA" of Rs 348 crore (28.0%) is operating profit of Rs 276 crore plus other income of Rs 92 crore less the Rs 20 crore exceptional (calculated), so it includes treasury income; the pre-Ind AS cash EBITDA of Rs 233 crore (18.8%) is the cleaner measure of the coaching business[^1]. Expenses reconcile to the reported total of Rs 1,105.43 crore within Rs 0.13 crore, and subtotals are sums of rounded lines within 0.03 of exact scaling (checked in pnl1-check.txt).

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Revenue from operations** | **Rs 100.00** | **100.0%** | Online revenue (unique enrolments x average collection per enrolment, recognised over the course) plus offline revenue (enrolments x fee, recognised over the batch); online Rs 693.52 crore and offline Rs 540.87 crore a quarter | Rs 1,242.26 crore, up 18.2% on a year[^1][^45] |
| Salaries and wages (teachers on payroll and staff) | -Rs 38.80 | -38.8% | Headcount x pay. About 19,100 staff and about 7,100 faculty; a batch needs a teacher whatever its size, so cost per student falls as batch size rises | Rs 482 crore ex share-based pay, about 39% of revenue[^1][^46] |
| Share-based pay (non-cash) | -Rs 3.25 | -3.2% | ESOP grants amortised over vesting; a step cost set when options are granted | Rs 40 crore (employee total Rs 522.38 crore less Rs 482 crore)[^1][^48] |
| Marketing, advertisement and publicity | -Rs 7.08 | -7.1% | Gross adds x cost per add, plus brand spend; a choice at the margin, seasonal around NEET and JEE cycles | Rs 87.92 crore; H1 FY27 Rs 216 crore against Rs 202 crore[^1][^49] |
| Other operating costs | -Rs 28.68 | -28.7% | Centre running costs and rent outflows not capitalised, technology, content, direct costs, payment fees, faculty consultants (mix not disclosed) | Balancing figure (calculated): revenue less operating profit less the three lines above. Company shows other operational expenses of Rs 237.58 crore[^1] |
| **Operating profit (before other income)** | **Rs 22.19** | **22.2%** | Revenue less cash costs; the margin the core coaching business earns before depreciation and treasury income | Rs 275.70 crore (calculated); Sovrenn shows Rs 276 crore and 22.2%[^50] |
| Depreciation and amortisation | -Rs 9.10 | -9.1% | Leased centres (right-of-use assets), fit-outs, technology and acquired intangibles over their lives; a step cost that does not fall if a centre under-fills | Rs 113 crore[^50] |
| Interest | -Rs 2.09 | -2.1% | Probably mostly interest on lease liabilities under Ind AS 116 (an inference, breakdown not disclosed); rises with each new centre lease | Rs 26 crore[^50] <span class="badge unconfirmed">Unconfirmed</span> |
| Other income | +Rs 7.44 | +7.4% | Treasury yield on IPO and other cash balances; not coaching profit | Rs 92.4 crore[^48]; FY26 standalone other income Rs 251 crore[^51] |
| Exceptional item | -Rs 1.61 | -1.6% | One-off goodwill impairment, not part of the run-rate | Rs 20 crore goodwill impairment[^1] |
| **Profit before tax** | **Rs 16.83** | **16.8%** | Operating profit less D&A and interest, plus other income, less the exceptional | Rs 209.10 crore[^45] |
| Tax | -Rs 5.38 | -5.4% | Effective rate about 32% on PBT, high because some group losses carry no tax shield (an inference) | Rs 66.86 crore[^45] |
| Discontinued operations and associates | +Rs 0.11 | +0.1% | Small residual to reach reported profit | Rs 1.3 crore of discontinued profit[^48]; residual is calculated |
| **Profit after tax** | **Rs 11.56** | **11.6%** | Profit before tax less tax plus the residual | Rs 143.63 crore[^45]; the YourStory article gives Rs 142.29 crore, a difference of Rs 1.34 crore[^1] |

<figure class="chart"><figcaption><b>Test-prep hybrid: Rs 100 of revenue to profit after tax (Rs, PhysicsWallah Q2 FY27)</b> <em>Rs per Rs 100 of revenue</em><span class="cs"> Representative unit P&L, not company accounts. Rs 100 of PhysicsWallah consolidated revenue from operations, Q2 FY27 (quarter to 30 Sep 2026), as of 24 Nov 2026. Revenue, employee cost, marketing, depreciation, interest, other income, PBT, tax and PAT are reported; other operating costs are a balancing figure (calculated). Anchors:[^1][^50][^45]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Test-prep hybrid: Rs 100 of revenue to profit after tax (Rs, PhysicsWallah Q2 FY27) (Rs per Rs 100 of revenue)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.00</text><rect class="bar s1" x="58.1" y="18.0" width="31.4" height="236.0"/><text class="vl" x="73.8" y="14.0" text-anchor="middle">100.00</text><text class="ax" x="77.8" y="268" text-anchor="end" transform="rotate(-35 77.8 268)">Revenue</text><rect class="bar s2" x="101.7" y="18.0" width="31.4" height="91.6"/><text class="vl" x="117.4" y="14.0" text-anchor="middle">-38.80</text><text class="ax" x="121.4" y="268" text-anchor="end" transform="rotate(-35 121.4 268)">Salaries and wages</text><rect class="bar s2" x="145.2" y="109.6" width="31.4" height="7.7"/><text class="vl" x="160.9" y="105.6" text-anchor="middle">-3.25</text><text class="ax" x="164.9" y="268" text-anchor="end" transform="rotate(-35 164.9 268)">Share-based pay</text><rect class="bar s2" x="188.8" y="117.2" width="31.4" height="16.7"/><text class="vl" x="204.5" y="113.2" text-anchor="middle">-7.08</text><text class="ax" x="208.5" y="268" text-anchor="end" transform="rotate(-35 208.5 268)">Marketing</text><rect class="bar s2" x="232.4" y="133.9" width="31.4" height="67.7"/><text class="vl" x="248.1" y="129.9" text-anchor="middle">-28.68</text><text class="ax" x="252.1" y="268" text-anchor="end" transform="rotate(-35 252.1 268)">Other operating costs</text><rect class="bar s1" x="276.0" y="201.6" width="31.4" height="52.4"/><text class="vl" x="291.6" y="197.6" text-anchor="middle">22.19</text><text class="ax" x="295.6" y="268" text-anchor="end" transform="rotate(-35 295.6 268)">Operating profit</text><rect class="bar s2" x="319.5" y="201.6" width="31.4" height="21.5"/><text class="vl" x="335.2" y="197.6" text-anchor="middle">-9.10</text><text class="ax" x="339.2" y="268" text-anchor="end" transform="rotate(-35 339.2 268)">Depreciation and amortisation</text><rect class="bar s2" x="363.1" y="223.1" width="31.4" height="4.9"/><text class="vl" x="378.8" y="219.1" text-anchor="middle">-2.09</text><text class="ax" x="382.8" y="268" text-anchor="end" transform="rotate(-35 382.8 268)">Interest</text><rect class="bar s3" x="406.7" y="210.5" width="31.4" height="17.6"/><text class="vl" x="422.4" y="206.5" text-anchor="middle">7.44</text><text class="ax" x="426.4" y="268" text-anchor="end" transform="rotate(-35 426.4 268)">Other income</text><rect class="bar s2" x="450.2" y="210.5" width="31.4" height="3.8"/><text class="vl" x="465.9" y="206.5" text-anchor="middle">-1.61</text><text class="ax" x="469.9" y="268" text-anchor="end" transform="rotate(-35 469.9 268)">Exceptional item</text><rect class="bar s1" x="493.8" y="214.3" width="31.4" height="39.7"/><text class="vl" x="509.5" y="210.3" text-anchor="middle">16.83</text><text class="ax" x="513.5" y="268" text-anchor="end" transform="rotate(-35 513.5 268)">Profit before tax</text><rect class="bar s2" x="537.4" y="214.3" width="31.4" height="12.7"/><text class="vl" x="553.1" y="210.3" text-anchor="middle">-5.38</text><text class="ax" x="557.1" y="268" text-anchor="end" transform="rotate(-35 557.1 268)">Tax</text><rect class="bar s3" x="581.0" y="226.7" width="31.4" height="1.0"/><text class="vl" x="596.6" y="222.7" text-anchor="middle">0.11</text><text class="ax" x="600.6" y="268" text-anchor="end" transform="rotate(-35 600.6 268)">Discontinued ops and associates</text><rect class="bar s1" x="624.5" y="226.7" width="31.4" height="27.3"/><text class="vl" x="640.2" y="222.7" text-anchor="middle">11.56</text><text class="ax" x="644.2" y="268" text-anchor="end" transform="rotate(-35 644.2 268)">Profit after tax</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

**Student-year memo (different bases, read as direction).** One online enrolment brings in about Rs 4,280 of collections in Q2 FY27, on 1.5 million unique enrolments[^1][^49]. One offline student-year brought in about Rs 40,405 in FY25 (offline ARPU, up from Rs 34,467 in FY23)[^3]. The offline price is about 9.4 times the online price (calculated), and the cost to serve follows it: classroom, rent, local staff and a teacher per room.

**Segment contrast.** Offline revenue was Rs 1,031 crore in H1 FY27 with a pre-Ind AS EBITDA loss of Rs 108 crore (margin -10.5%, from -13%) and lease payments of Rs 131 crore, about 12.7% of offline revenue (calculated)[^46]. Online pre-Ind AS EBITDA was Rs 312 crore in the half[^46]. The group profit is therefore an online profit that pays for classroom expansion, and the CFO, Amit Sachdeva, called offline break-even an "aspiration" on the Q2 FY27 call[^49].

**Cost and revenue functions.**
- Online revenue = unique enrolments x average collection per enrolment, recognised over the batch. Q2 FY27 had 1.5 million unique enrolments (up 12.9%) at Rs 4,280, up 10.6% on one source and 9.2% on another[^1][^49]. Recognised online revenue (Rs 694 crore) is above one quarter of collections (1.5 million x Rs 4,280 = Rs 642 crore, calculated) because earlier batches are still being released <span class="badge unconfirmed">Unconfirmed</span>.
- Salary cost = faculty and staff headcount x pay, set per batch, not per student. Headcount fell from 19,567 to 19,104 between June and September while enrolments grew, and salary cost fell from about 41% to about 39% of revenue[^46]. In Kota, students per teacher rose from 73 to 105 between AY23-24 and AY26-27 to date[^52]. Online batch size is nearly free to raise; an offline room is a step cost.
- Centre cost = rent + fit-out depreciation + local staff + teacher share, mostly fixed once opened. Lease payments were Rs 131 crore offline in the half against Rs 13 crore online[^46]. Older centres turn profitable from year three and newer ones from year two, and a Pathshala becomes a Vidyapeeth at about 800 admissions[^52]. Scale helps only if a centre fills.
- Marketing = gross adds x cost per add. It is variable, and its share fell from 15.5% of revenue in FY25 to 7.1% in the quarter (calculated), though a year and a quarter are not like for like[^3][^1]. Technology spend was Rs 104 crore in H1 FY27 against Rs 70 crore, which the company links to AI products such as AI Tuto, estimated at Rs 17 an hour to serve[^49][^1].

**Where it leaks.**
- Offline operating line: the classroom business lost Rs 108 crore in the half, the 2025 cohort is loss-making in FY26 and the 2026 cohort is in launch mode, so each new centre costs profit for about two years[^46][^52]. The student pays the same fee wherever the centre sits; the investor funds the gap.
- Depreciation and interest lines: Rs 11.19 of every Rs 100 goes to depreciation and interest (calculated), largely lease accounting, and Ind AS profit hides the cash rent that pre-Ind AS EBITDA shows[^50]. The landlord is paid whether or not the centre fills; the group bears the gap.
- Other income line: Rs 7.44 of the Rs 16.83 of profit before tax is treasury income, so without it profit before tax would be about Rs 9.39 (calculated). When the cash is spent on centres and acquisitions, that cushion shrinks[^48].
- Revenue line, NEET volatility: management said it is "not very sure" how much of the NEET gap will be recovered in FY27[^49]. The group lost Rs 87 crore in Q1 FY27 and earned Rs 142 crore in Q2, so profit is seasonal and a weak NEET cycle hits the whole group[^1].
- Disclosure line: faculty cost, refunds and deferred revenue are not disclosed, so an analyst cannot tell how much of a fee reaches the teacher or how large refund risk is[^49].

**Probe in a case.**
- Revenue line: ask for enrolments and collection per enrolment by batch type (NEET, JEE, boards, foundation, skills) and by new versus returning students before touching price.
- Salaries line: ask what share of faculty is on payroll versus consultants and how pay is set (fixed, per class, per student), since that decides whether a teacher is fixed or variable cost.
- Offline line: ask the cohort curve (revenue and EBITDA by year of opening), mature centre margin and payback, then whether 25 to 30 new centres a year can be funded from online profit.
- Marketing line: ask cost per paid enrolment by channel and the share from YouTube and organic; a halved marketing share is safe only if enrolments hold.
- Depreciation and interest lines: ask for pre-Ind AS and Ind AS EBITDA side by side and the cash lease cost per centre.
- Other income line: ask what profit looks like with treasury yield removed and what the cash is earmarked for.


#### Consumer freemium subscription app (proxy: Duolingo Q3 2026; unit: US$100 of revenue, and one paid subscriber a year)

**Duolingo keeps US$72.86 of gross profit on each US$100 of revenue but spends US$34.87 on R&D, US$13.64 on sales and marketing and US$16.51 on G&A, leaving US$7.84 of operating income and US$3.68 more from interest on cash, so the model is won on gross margin (set by AI cost) and on how many of 64.9 million daily users become 13.1 million payers.**

Unit and base: US$100 of Duolingo revenue, US$309.007 million for the quarter to 30 Sep 2026[^5][^53]. The bracket on each line is the same share times revenue per average paid subscriber a year, US$95.82 (calculated here: US$309.007 million x 4 over 12.9 million average paid subscribers, the mean of 12.7 million at 30 Jun and 13.1 million at 30 Sep)[^53][^54]. On subscription alone, revenue is about US$83.72 and subscription bookings about US$86.33 per average paid subscriber a year (calculated). Key metrics: 64.9 million DAUs (up 29%), 153.1 million MAUs (up 13%), 13.1 million paid subscribers (up 14%), total bookings of US$316.1 million (up 12%) and subscription bookings of US$278.4 million (up 16%)[^5]. Paid subscribers are 8.6% of MAUs (calculated). The letter and the 10-Q agree on every line used; the research did not open the FY25 10-K, so everything here is one quarter. Subtotals are sums of rounded lines within 0.03 of exact scaling.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Revenue** | **US$100.00 (US$95.82 a paid sub a year)** | **100.0%** | Average paid subscribers x revenue per subscriber, plus ads on free users, the Duolingo English Test and in-app purchases. Subscription US$269.985M (87.4%), advertising US$20.820M, English Test US$9.854M, in-app US$6.880M, other US$1.468M | US$309.007M, up 18% on a year[^5][^53] |
| Cost of revenues | -US$27.14 (US$26.00) | -27.1% | Mostly third-party payment fees charged by distribution channels, plus hosting, third-party AI costs, support and amortised software; payment fees move with bookings, AI cost with use of AI features, hosting is semi-fixed | US$83.875M; amortised software US$2.9M[^5][^53] |
| **Gross profit** | **US$72.86 (US$69.81)** | **72.9%** | Revenue less cost of revenues; the lever management steers through the pace of AI feature rollout | US$225.132M, gross margin 72.9% against 72.5% a year earlier[^5][^53] |
| Research and development | -US$34.87 (US$33.41) | -34.9% | Engineers, designers and course creators; mostly fixed pay, so the share falls as revenue grows | US$107.748M[^5] |
| Sales and marketing | -US$13.64 (US$13.07) | -13.6% | Advertising (about two thirds) plus marketing staff; advertising is a choice, since most growth is organic and creator-led | US$42.156M, of which advertising about US$28.0M[^5][^53] |
| General and administrative | -US$16.51 (US$15.82) | -16.5% | Finance, legal, people and facilities; largely fixed | US$51.032M[^5] |
| **Operating income** | **US$7.84 (US$7.51)** | **7.8%** | Gross profit less the three operating lines; includes stock-based pay of about US$47.5M (15.4% of revenue, calculated) spread across lines | US$24.196M[^5][^53] |
| Interest and other, net | +US$3.68 (US$3.53) | +3.7% | Interest on a large cash balance less small other expense; not product profit | Interest income US$12.426M less other expense US$1.055M (calculated)[^5] |
| **Profit before tax** | **US$11.52 (US$11.04)** | **11.5%** | Operating income plus interest and other | US$35.567M[^5] |
| Tax | -US$2.72 (US$2.61) | -2.7% | Effective rate about 23.6% on PBT (calculated) | US$8.402M[^5] |
| **Net income** | **US$8.80 (US$8.43)** | **8.8%** | Profit before tax less tax | US$27.165M, diluted EPS US$0.54[^5][^53] |
| Memo: adjusted EBITDA | US$25.47 | 25.5% | Operating income plus stock-based pay, depreciation and other add-backs; the number the guidance is set on | US$78.704M[^5] |
| Memo: free cash flow | US$24.38 | 24.4% | Cash from operations less capex; above net income because bookings are collected ahead of revenue | US$75.340M; deferred revenue US$513.567M[^5][^53] |

<figure class="chart"><figcaption><b>Consumer freemium app: US$100 of revenue to net income (US$, Duolingo Q3 2026)</b> <em>US$ per US$100 of revenue</em><span class="cs"> Representative unit P&L, not company accounts. US$100 of Duolingo revenue, Q3 2026 (quarter to 30 Sep 2026), as of 24 Nov 2026. Every line to net income is reported; interest and other is interest income of US$12.4 million less other expense of US$1.1 million (calculated). Anchors:[^5][^53]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Consumer freemium app: US$100 of revenue to net income (US$, Duolingo Q3 2026) (US$ per US$100 of revenue)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.00</text><rect class="bar s1" x="59.8" y="18.0" width="39.9" height="236.0"/><text class="vl" x="79.7" y="14.0" text-anchor="middle">100.00</text><text class="ax" x="83.7" y="268" text-anchor="end" transform="rotate(-35 83.7 268)">Revenue</text><rect class="bar s2" x="115.2" y="18.0" width="39.9" height="64.1"/><text class="vl" x="135.2" y="14.0" text-anchor="middle">-27.14</text><text class="ax" x="139.2" y="268" text-anchor="end" transform="rotate(-35 139.2 268)">Cost of revenues</text><rect class="bar s1" x="170.7" y="82.1" width="39.9" height="171.9"/><text class="vl" x="190.6" y="78.1" text-anchor="middle">72.86</text><text class="ax" x="194.6" y="268" text-anchor="end" transform="rotate(-35 194.6 268)">Gross profit</text><rect class="bar s2" x="226.1" y="82.1" width="39.9" height="82.3"/><text class="vl" x="246.1" y="78.1" text-anchor="middle">-34.87</text><text class="ax" x="250.1" y="268" text-anchor="end" transform="rotate(-35 250.1 268)">Research and development</text><rect class="bar s2" x="281.6" y="164.3" width="39.9" height="32.2"/><text class="vl" x="301.5" y="160.3" text-anchor="middle">-13.64</text><text class="ax" x="305.5" y="268" text-anchor="end" transform="rotate(-35 305.5 268)">Sales and marketing</text><rect class="bar s2" x="337.0" y="196.5" width="39.9" height="39.0"/><text class="vl" x="357.0" y="192.5" text-anchor="middle">-16.51</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">General and administrative</text><rect class="bar s1" x="392.5" y="235.5" width="39.9" height="18.5"/><text class="vl" x="412.5" y="231.5" text-anchor="middle">7.84</text><text class="ax" x="416.5" y="268" text-anchor="end" transform="rotate(-35 416.5 268)">Operating income</text><rect class="bar s3" x="447.9" y="226.8" width="39.9" height="8.7"/><text class="vl" x="467.9" y="222.8" text-anchor="middle">3.68</text><text class="ax" x="471.9" y="268" text-anchor="end" transform="rotate(-35 471.9 268)">Interest and other, net</text><rect class="bar s1" x="503.4" y="226.8" width="39.9" height="27.2"/><text class="vl" x="523.4" y="222.8" text-anchor="middle">11.52</text><text class="ax" x="527.4" y="268" text-anchor="end" transform="rotate(-35 527.4 268)">Profit before tax</text><rect class="bar s2" x="558.9" y="226.8" width="39.9" height="6.4"/><text class="vl" x="578.8" y="222.8" text-anchor="middle">-2.72</text><text class="ax" x="582.8" y="268" text-anchor="end" transform="rotate(-35 582.8 268)">Tax</text><rect class="bar s1" x="614.3" y="233.2" width="39.9" height="20.8"/><text class="vl" x="634.3" y="229.2" text-anchor="middle">8.80</text><text class="ax" x="638.3" y="268" text-anchor="end" transform="rotate(-35 638.3 268)">Net income</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

**Guidance and context.** Management guides Q4 bookings of US$382 million, revenue of US$322 million and adjusted EBITDA margin of 26.1%, and full-year bookings of US$1,296 million (up 12%) and revenue of US$1,221 million (up 18%)[^5]. Q4 gross margin is guided to 72.0%, down 90 basis points, as AI-based features roll out[^5]. The company says it will put more focus on growing bookings "in ways that preserve the quality of our free experience"[^55].

**Cost and revenue functions.**
- Revenue = average paid subscribers x revenue per subscriber + ads on free users + English Test + in-app purchases. Subscription is 87.4% of revenue (calculated); advertising fell 1%, in-app purchases fell 38% and the English Test rose 2%[^5]. Revenue per subscriber moves with plan mix, regional pricing and discounts, and family members who do not pay are excluded from the subscriber count[^54].
- Cost of revenues = payment fees x bookings + hosting + AI cost per AI-feature use + support + amortisation. Gross margin was 72.9% against about 71.0% guided in the Q2 letter, which management credits to lower feature-based AI cost and hosting trends[^54][^5]. AI cost is variable by use, so it rises fastest on paying users who use AI features most (an inference).
- R&D and G&A are mostly fixed pay, so their share falls as revenue rises. R&D is US$107.7 million, the largest operating line at 34.9% of revenue[^5]. Stock-based pay of about US$47.5 million is 15.4% of revenue (calculated), and adjusted EBITDA of 25.5% is 17.6 points above operating margin[^5][^53].
- Sales and marketing = advertising + staff. Advertising was about US$28.0 million, 9.1% of revenue (calculated), because much acquisition is organic: over one billion organic social impressions a quarter, and about two thirds of social impressions in China, Indonesia and India from creator content[^53][^54]. Nine-month advertising rose US$21.7 million, so spend is stepping up[^53].

**Where it leaks.**
- Revenue line, monetisation lag: DAUs grew 29% but total bookings only 12%, so each added daily user is worth less than the last and most of the growth sits on the free side[^5].
- Revenue line, non-subscription: advertising fell 1% and in-app purchases fell 38%, so the free user is not monetised through ads and the subscriber carries the model[^5].
- Cost of revenues line: gross margin is guided down 90 basis points in Q4 as AI features roll out, so the paying user who gets more AI (video calls, tutoring) costs more to serve; the shareholder feels it first, the free learner feels it through feature limits[^5].
- Operating income line: only US$7.84 of each US$100 is operating income against stock-based pay of US$15.36 (calculated), and net income is helped by US$3.68 of interest on cash[^5].
- Free-quality line: management wants bookings growth without harming the free experience, which caps how hard it can push paywalls, limits or ads (read from the release)[^55].

**Probe in a case.**
- Revenue line: ask for free-to-paid conversion by cohort and country (8.6% of MAUs is the blended figure, calculated) and revenue per paid subscriber by tier; a family plan lifts bookings but not the subscriber count.
- Cost of revenues line: ask AI cost per paid subscriber per month by feature and the margin of the top tier against the base tier; the Q4 guide says AI is what moves gross margin.
- Sales and marketing line: ask the share of new learners who are organic, the payback on paid performance marketing and the role of streaks and notifications in retention, since advertising is only 9.1% of revenue.
- R&D line: ask what share builds new subjects (math, music, chess) versus the language core and when each should pay back; R&D is the largest operating cost.
- Stock-based pay line: ask for adjusted and unadjusted margins side by side, because a 17.6 point gap changes the profit story.
- Cash line: ask why free cash flow (24.4%) is far above net income (8.8%); the gap is bookings collected before revenue, interest and non-cash pay, so ask how much is timing.

#### Subscription and enterprise course marketplace (proxy: Coursera Q3 2026 with Udemy from 11 May 2026; unit: US$100 of revenue)

**A course marketplace sells content it does not employ: about US$26 of every US$100 goes to the people who made the content and US$34 to finding buyers, so profit depends on enterprise subscriptions (81% segment gross margin) outgrowing consumer sales (66%), and in the first full quarter after the Udemy merger the company still lost US$7.7 of operating profit on every US$100.**

Unit and base: US$100 of consolidated revenue in the quarter to 30 September 2026, a base of US$376.7M. Q3 is the first full quarter that includes Udemy, which closed into Coursera on 11 May 2026, so the proxy is the combined company[^4][^56]. Enterprise was US$200.9M (53.3% of revenue) and Consumer US$175.8M (46.7%), with Degrees of US$12.4M sitting inside Consumer (3.3%, calculated)[^4]. Representative per-unit numbers rescaled from a filing, not the company's accounts. Quarter-dollar amounts are in brackets.

| Line | Per unit (US$ per US$100) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Revenue** | **100.0** (US$376.7M) | **100.0%** | Enterprise customers x seats x price, plus consumer paid subscribers x plan price, plus one-time purchases and degrees | US$376.7M, up 94% as reported and down about 3% on a normalised basis[^4] |
| Content costs (derived) | -26.0 (US$97.8M) | 26.0% | Fees and revenue share paid to universities, companies and instructors; 18.7% of Enterprise revenue and 34.3% of Consumer revenue (calculated) | Segment gross profit is revenue less content costs; US$37.5M Enterprise plus US$60.3M Consumer (calculated)[^4] |
| Other cost of revenue | -15.6 (US$58.8M) | 15.6% | Amortisation of acquired intangibles (US$17.0M, 4.5% of revenue), stock pay, and assumed hosting, payment processing and support | Total cost of revenue US$156.6M less content costs (calculated); the unitemised part is assumption[^4] |
| **Gross profit** | **58.4** (US$220.1M) | **58.4%** | Revenue less all cost of revenue; non-GAAP margin 63.7% |[^56][^4] |
| Sales and marketing | -34.4 (US$129.5M) | 34.4% | Performance marketing, brand, and enterprise sales team; mostly variable with consumer growth, step cost for sales hires | US$129.5M, 34.4% GAAP[^4] |
| Research and development | -13.8 (US$52.1M) | 13.8% | Engineers, product and content tooling; fixed, so share falls as revenue grows |[^4] |
| General and administrative | -9.7 (US$36.6M) | 9.7% | Finance, legal, people, listed-company cost; mostly fixed |[^4] |
| Merger, integration and restructuring | -8.2 (US$30.8M) | 8.2% | One-off cost of joining two platforms; assumption: falls away as integration ends |[^4] |
| **Operating loss** | **-7.7** (US$-28.9M) | **-7.7%** | Gross profit less the four operating lines |[^56] |
| Memo: adjusted EBITDA and net loss | 16.3 and -6.8 | 16.3% and -6.8% | Adjusted EBITDA adds back stock pay, amortisation and merger cost; net loss US$25.6M | US$61.5M and US$(25.6)M[^56] |

<figure class="chart"><figcaption><b>Course marketplace: revenue to operating loss (US$ per US$100 of revenue, Coursera Q3 2026)</b> <em>US$</em><span class="cs"> Representative unit P&L, not company accounts: Coursera Q3 2026 (quarter to 30 Sep 2026, includes Udemy from 11 May 2026). Revenue, cost of revenue, gross profit, sales and marketing, R&D, G&A, merger and restructuring cost and operating loss are reported; the split of cost of revenue into content cost and other is calculated from segment gross profit. As of 24 Nov 2026. Anchors:[^4][^56]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Course marketplace: revenue to operating loss (US$ per US$100 of revenue, Coursera Q3 2026) (US$)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-30.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">30.0</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">60.0</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">90.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s1" x="61.5" y="49.5" width="48.8" height="157.3"/><text class="vl" x="85.9" y="45.5" text-anchor="middle">100.0</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Revenue</text><rect class="bar s2" x="129.3" y="49.5" width="48.8" height="40.9"/><text class="vl" x="153.7" y="45.5" text-anchor="middle">-26.0</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Content costs (derived)</text><rect class="bar s2" x="197.0" y="90.4" width="48.8" height="24.5"/><text class="vl" x="221.4" y="86.4" text-anchor="middle">-15.6</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Other cost of revenue</text><rect class="bar s1" x="264.8" y="114.9" width="48.8" height="91.9"/><text class="vl" x="289.2" y="110.9" text-anchor="middle">58.4</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Gross profit</text><rect class="bar s2" x="332.6" y="114.9" width="48.8" height="54.1"/><text class="vl" x="357.0" y="110.9" text-anchor="middle">-34.4</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Sales and marketing</text><rect class="bar s2" x="400.4" y="169.0" width="48.8" height="21.7"/><text class="vl" x="424.8" y="165.0" text-anchor="middle">-13.8</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">R&amp;D</text><rect class="bar s2" x="468.2" y="190.8" width="48.8" height="15.3"/><text class="vl" x="492.6" y="186.8" text-anchor="middle">-9.7</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">G&amp;A</text><rect class="bar s2" x="535.9" y="206.0" width="48.8" height="12.9"/><text class="vl" x="560.3" y="202.0" text-anchor="middle">-8.2</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">Merger and restructuring</text><rect class="bar s1" x="603.7" y="206.8" width="48.8" height="12.1"/><text class="vl" x="628.1" y="202.8" text-anchor="middle">-7.7</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Operating loss</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: US$100 less 26.0 and 15.6 leaves 58.4; less 34.4, 13.8, 9.7 and 8.2 leaves -7.7 (calculated, checked with a script, output in pnl2-check.txt). Two sources agree on revenue, gross margin, the three operating lines and the loss. The press release and the shareholder letter are the same company's numbers, so this is one primary source seen twice; the research did not open the 10-Q itself <span class="badge unconfirmed">Unconfirmed</span>.

**Udemy's revenue-share model.** A Udemy instructor-facing post sets the instructor share of subscription revenue to step down from 25% to 20% (January 2024), 17.5% (January 2025) and 15% (January 2026), and says a marketplace rate of 37% is not changing[^57]. The page does not say which side the 37% is, nor its date; Udemy's published instructor terms put 37% on the instructor for organic sales, which the research did not open <span class="badge unconfirmed">Unconfirmed</span>. The Coursera letter says Udemy gross profit improved on "changes to instructor economics" and a shift to subscriptions[^4].

**Cost and revenue functions.**
- Content cost = revenue x revenue-share rate by content type. Enterprise carries 18.7% and Consumer 34.3%, so moving one point of revenue from Consumer to Enterprise cuts blended content cost by about 0.16 points of revenue (calculated). On a subscription pool, cutting the instructor share from 25% to 15% frees US$10 on every US$100 of pool revenue if the pool is defined the same way (calculated)[^57].
- Sales and marketing = consumer acquisition cost x new subscribers + enterprise sales cost per account. Each point of revenue is about US$3.8M a quarter, (calculated).
- R&D and G&A are fixed in the short run: they were 13.8% and 9.7% of revenue, and a combined company with one platform should show them falling as a share if revenue holds (assumption).
- Mix = Enterprise share of revenue. Enterprise gross margin was 81.3% (up 1,170 bps) and Consumer 65.7% (up 450 bps)[^4].

**Where it leaks.**
- Consumer demand (revenue line; the company and the 1.687M paid subscribers): normalised Consumer revenue fell 9% and Enterprise rose 2%, so total fell 3%[^4]. Paid subscribers grew 30%, partly from geographic and pricing mix, which means cheaper plans in cheaper markets.
- Degrees (revenue line; partner universities and degree learners): Degrees revenue was US$12.4M against US$14.3M a year earlier, down 13% (calculated)[^4].
- Cash (below the P&L; shareholders): free cash flow was US$4.6M in the quarter, down 83%, and negative US$25.0M for nine months[^4].
- Instructor trust (content cost line; instructors): a cut in the instructor share lifts margin and risks the supply of courses that fills the catalogue. The company reports over 100,000 instructors and more than 5,000 new at Udemy in a year[^4].
- Merger cost (restructuring line; shareholders): US$30.8M in one quarter.

**Probe in a case.**
1. Ask for content cost by content type (university certificate, company course, instructor course, enterprise library); this is the 26.0% line and the mix inside it decides how much a rate cut saves.
2. Ask for consumer acquisition cost against subscriber lifetime value by market; the 34.4% sales line only works if cheaper-market subscribers renew.
3. Ask what share of the 11,897 enterprise customers renew and expand, and at what net revenue retention; this is the engine that moves mix toward the 81% margin segment[^4].
4. Ask which duplicated Coursera and Udemy costs (R&D, G&A, marketing) can go, and by when; this is the merger line and the 13.8% and 9.7% lines.
5. Ask whether a platform fee or an instructor-share cut changed instructor supply and course quality scores; this tests the content line against the catalogue.
6. Ask why Degrees fell and whether to keep it; at 3.3% of revenue it is small, and the answer is a focus choice.

#### Online degree and executive-education programme manager (proxy: upGrad FY25, with Eruditus FY24 as a cross-check; unit: Rs 100 of operating revenue)

**A programme manager sells a university's name and keeps the gap between what a learner pays and what finding and serving that learner costs: upGrad spent Rs 44.8 on people and Rs 19.3 on advertising for every Rs 100 of FY25 operating revenue, lost Rs 17.4 after all costs, and swung to a small operating profit in FY26, so the lines that decide the model are the cost of an enrolment and what the university keeps.**

Unit and base: Rs 100 of operating revenue in FY25 (year to 31 March 2025), a base of Rs 1,569.3 Cr[^58]. The base is revenue, not one learner enrolment, because none of the filings or reports checked give learner counts or fee per enrolment; the enrolment view is written as formulas below. Operating revenue plus other income of Rs 80.6 Cr is Rs 1,649.9 Cr, which matches the Rs 1,650 Cr Ind-AS income in a second report; the same report's Rs 1,943 Cr is gross revenue including taxes, a different base[^58][^59]. The reports do not say whether the figures are consolidated <span class="badge unconfirmed">Unconfirmed</span>. Representative per-unit numbers rescaled from a filing, not the company's accounts.

| Line | Per unit (Rs per Rs 100) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Operating revenue** | **100.0** (Rs 1,569.3 Cr) | **100.0%** | Learners enrolled x programme fee, recognised over the programme length; fees collected early sit as deferred revenue | Rs 1,569.3 Cr, up 6%[^58] |
| Employee cost | -44.8 (Rs 703.6 Cr) | 44.8% | Counsellors, learner-support staff, programme mentors, engineers; the split between sales and service is not reported (assumption: counsellors and support are the largest parts) | Rs 703.6 Cr, down 5%[^58] |
| Advertising and promotion | -19.3 (Rs 303.6 Cr) | 19.3% | Media spend x leads bought; paid search, social, affiliates and brand | Rs 303.6 Cr, down 11%[^58] |
| Miscellaneous expenses | -23.4 (Rs 367.5 Cr) | 23.4% | Reported as one line; not split by the report | Rs 367.5 Cr, down 19%[^58] |
| Other expenses (not split) | -36.3 (Rs 567.9 Cr) | 36.3% | Balancing line: assumed to hold depreciation, finance cost, content and faculty fees and any university share booked as a cost | Total expenses less the three lines above (calculated); contents are assumption |
| **Total expenses** | **-123.8** (Rs 1,942.6 Cr) | **123.8%** | Sum of the four cost lines | Rs 1,942.6 Cr, down 8%[^58] |
| **Loss before other income** | **-23.8** | **-23.8%** | Operating revenue less total expenses | Calculated from the lines above |
| Other income | +5.1 (Rs 80.6 Cr) | 5.1% | Interest on cash and treasury (assumption) | Rs 80.6 Cr[^58] |
| Exceptional gain, tax and balance | +1.3 | 1.3% | Exceptional gain of Rs 6.7 Cr (0.4%) and a small balancing figure | Rs 6.7 Cr gain[^58]; the rest is balancing (calculated) |
| **Net loss** | **-17.4** (Rs 273.7 Cr) | **-17.4%** | Loss before other income plus other income and the balance | Rs 273.7 Cr, down 51% from Rs 559.8 Cr[^58] |
| Memo: FY26 | EBITDA 7.1% and net loss 7.5% of total income | 7.1% and 7.5% | Total income Rs 1,732 Cr, Ind-AS EBITDA Rs 123 Cr, net loss Rs 130 Cr; collected but unrecognised revenue Rs 530 Cr |[^60]; ratios are calculated |
| Memo: Eruditus FY24 | Marketing 27.0, other operating 28.0, adjusted EBITDA -1.8 | 27.0%, 28.0%, -1.8% | Revenue Rs 3,733 Cr; marketing Rs 1,007 Cr; other operating Rs 1,045 Cr; adjusted EBITDA loss Rs 69 Cr; the remaining 46.9% is people, university share and other, not split (calculated) |[^61] |

<figure class="chart"><figcaption><b>Degree and executive programme manager: revenue to net loss (Rs per Rs 100 of operating revenue, upGrad FY25)</b> <em>Rs</em><span class="cs"> Representative unit P&L, not company accounts: upGrad FY25 (year to 31 March 2025), operating revenue Rs 1,569.3 Cr, employee, advertising, miscellaneous and total expenses, other income and net loss as reported by Inc42; the unitemised expense line is a balancing figure (calculated). As of 24 Nov 2026. Anchors:[^58][^59]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Degree and executive programme manager: revenue to net loss (Rs per Rs 100 of operating revenue, upGrad FY25) (Rs)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-40.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">40.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">80.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0" stroke-width="1.5"/><rect class="bar s1" x="61.5" y="47.5" width="48.8" height="147.5"/><text class="vl" x="85.9" y="43.5" text-anchor="middle">100.0</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Operating revenue</text><rect class="bar s2" x="129.3" y="47.5" width="48.8" height="66.1"/><text class="vl" x="153.7" y="43.5" text-anchor="middle">-44.8</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Employee cost</text><rect class="bar s2" x="197.0" y="113.6" width="48.8" height="28.5"/><text class="vl" x="221.4" y="109.6" text-anchor="middle">-19.3</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Advertising and promotion</text><rect class="bar s2" x="264.8" y="142.0" width="48.8" height="34.5"/><text class="vl" x="289.2" y="138.0" text-anchor="middle">-23.4</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Miscellaneous</text><rect class="bar s2" x="332.6" y="176.6" width="48.8" height="53.5"/><text class="vl" x="357.0" y="172.6" text-anchor="middle">-36.3</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Other expenses (not split)</text><rect class="bar s1" x="400.4" y="195.0" width="48.8" height="35.1"/><text class="vl" x="424.8" y="191.0" text-anchor="middle">-23.8</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">Loss before other income</text><rect class="bar s3" x="468.2" y="222.6" width="48.8" height="7.5"/><text class="vl" x="492.6" y="218.6" text-anchor="middle">5.1</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">Other income</text><rect class="bar s3" x="535.9" y="220.7" width="48.8" height="1.9"/><text class="vl" x="560.3" y="216.7" text-anchor="middle">1.3</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">Exceptional, tax, balance</text><rect class="bar s1" x="603.7" y="195.0" width="48.8" height="25.7"/><text class="vl" x="628.1" y="191.0" text-anchor="middle">-17.4</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Net loss</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: Rs 100 less 44.8, 19.3, 23.4 and 36.3 leaves -23.8; plus 5.1 and 1.3 leaves -17.4 (calculated, checked in pnl2-check.txt). Two reports agree on FY25 total income, EBITDA of Rs 15 Cr, loss of about Rs 274 Cr and the FY26 loss near Rs 130 Cr[^59][^60]. The research could not find Eruditus FY25 or FY26 accounts on the pages checked, so the Eruditus memo is FY24 <span class="badge unconfirmed">Unconfirmed</span>. The university revenue share is not disclosed by either company. US sources put the typical share taken by a programme manager at 60% of tuition (an analyst's 2019 estimate) and customer acquisition at 22% of tuition at 2U[^62]. Treat these as a US benchmark, not an Indian figure <span class="badge unconfirmed">Unconfirmed</span>.

**Cost and revenue functions.**
- Cost of an enrolment = (advertising per lead / lead-to-enrolment rate) + (counsellor cost per call x calls per enrolment). Advertising is variable; counsellor cost is a step cost that rises with each new team and falls as calls per enrolment fall. Each point of lead-to-enrolment conversion cuts the media part by the same percentage, so conversion is the biggest lever on the Rs 19.3 line (calculated).
- University share = agreed share x tuition recognised. Under a revenue-share contract the programme manager pays the up-front cost of design, marketing, recruitment and support and is repaid from tuition, which typically takes three to four years to exceed programme cost[^63]. Whether the share shows as a cost or is netted from revenue changes the shape of this table (assumption).
- Revenue is recognised over the programme, so cash comes first: Rs 530 Cr was collected but not yet recognised at the end of FY26[^60]. A fall in new enrolments reaches reported revenue a year or more later (assumption).
- Learner support = learners in term x support cost per learner a month. It steps up by cohort and falls per learner with automation; completion lowers refunds and protects the university brand (assumption).

**Where it leaks.**
- Acquisition cost (advertising and employee lines; the learner who is sold a programme): advertising plus employee cost is about 64 of every 100 rupees of revenue before any other cost (calculated from 44.8 and 19.3), which pushes sales calls and claims about jobs and salaries.
- Unseen cost (other and miscellaneous lines; the investor): Rs 935.4 Cr, or 59.6% of revenue, is in two lines the reports do not split (calculated from Rs 367.5 Cr and Rs 567.9 Cr), so the main driver of margin cannot be read from the account.
- Reported profit depends on the measure (EBITDA line; the investor): FY25 EBITDA of Rs 15 Cr coexisted with a Rs 274 Cr net loss because depreciation, finance cost and other items sit below EBITDA[^59].
- Degree demand (revenue line; learners and partner universities): Coursera's degree revenue fell 13% in Q3 2026[^4]. A degree programme manager relies on the same demand, so this is a warning, not proof for India (an inference).
- Acquisition costs (all lines; the investor): reports describe Internshala and Unacademy deals as closing, each adding cost to integrate[^60].

**Probe in a case.**
1. Ask for the blended cost of an enrolment (media plus counsellor) by programme and by channel, and the lead-to-enrolment rate; this is the advertising and employee lines.
2. Ask what the university keeps per programme and whether that share is fixed, tiered or has a minimum; this decides the gap left for every other line.
3. Ask for completion, drop-out and refund rates by cohort and what share of revenue is recognised after a refund window; this is the revenue line and the deferred balance.
4. Ask what share of learners pay by loan or EMI, and who bears the lender fee or interest subsidy; this sits in the other expenses line (assumption) and in the learner's trust.
5. Ask whether to cut the number of programmes or universities to lift quality, and what that does to the Rs 1,569.3 Cr base; this is a revenue-versus-focus trade-off.
6. Ask for the same P&L for executive education (higher fee, smaller cohort, B2B buyers) against the degree line; Eruditus-style programmes carry a heavier marketing share of 27.0%[^61].

#### Tutor and creator software (proxy: Classplus FY24 consolidated, with Teachmint FY25 as a hardware-led cross-check; unit: one creator or institute for a year, at an assumed Rs 40,000 of revenue)

**Tutor software looks like a subscription business but earns like a payments product with a large support team: Classplus lists plans of Rs 13,000 to Rs 50,000 a year plus a 15% commission on course fees, yet its consolidated FY24 accounts show Rs 1.77 of cost for every Rs 1 of operating revenue, with employees alone at Rs 0.95, so the unit lives on how much each creator sells through the app.**

Sourcing is thin and this page says so plainly. No company in this segment discloses revenue per creator or per institute. Graphy has no financials in the sources checked, only a count of over 500 active creators at the October 2021 Spayee deal[^64]. Teachmint's FY25 account is mostly hardware sales. The cost shares below come from Classplus consolidated FY24, which includes Testbook (about 64% of consolidated revenue, with core software at 34.6%), so the mix is not a pure software mix[^32]. Revenue per unit is an assumption: a mid-range plan of Rs 25,000 (inside the reported Rs 13,000 to 50,000 range) plus 15% commission on an assumed Rs 1,00,000 of course sales through the app. Per-unit rupees are those shares applied to Rs 40,000 and are not company figures. Representative per-unit numbers rescaled from a filing, not the company's accounts.

| Line | Per unit (Rs a year) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Subscription fee | 25,000 | 62.5% | Plan tier x creators on each tier | Assumption inside the Rs 13,000 to 50,000 range[^32] |
| Commission on course sales | 15,000 | 37.5% | 15% x course fees the creator sells through the app | Rate[^32]; Rs 1,00,000 sold is assumption |
| **Operating revenue** | **40,000** | **100.0%** | Subscription plus commission | Classplus consolidated FY24 Rs 212.6 Cr, up from Rs 102 Cr[^65] |
| Employee cost | -37,960 | 94.9% | Engineers, support, sales and creator success; step cost per team | Rs 201.7 Cr, 54% of total expenses[^65] |
| Other expenses | -32,720 | 81.8% | Advertising, legal, IT, depreciation and gateway fees; Rs 174.0 Cr, a derived figure | Total expenses Rs 375.7 Cr less employees (calculated)[^65] |
| **Loss before other income** | **-30,680** | **-76.7%** | Revenue less both cost lines | Calculated |
| Other income | +9,680 | 24.2% | Interest on cash raised; total income Rs 264 Cr less operating revenue (assumption on source of income) | Rs 51.4 Cr (calculated)[^65] |
| Tax and balance | +240 | 0.6% | Small balancing figure | Calculated |
| **Net loss** | **-20,760** | **-51.9%** | Reported loss Rs 110.4 Cr on Rs 212.6 Cr |[^65] |
| Memo: employee cost with stock pay | 18.1% of revenue in stock pay | 18.1% | Stock pay of Rs 38.5 Cr sits inside employee cost and is non-cash |[^65]; share is calculated |
| Memo: Teachmint FY25 | Cost Rs 2.00 per Rs 1 of revenue | 200% | Operating revenue Rs 74 Cr, total cost Rs 148 Cr, employee Rs 48 Cr, inventory 35.7% of cost |[^66]; ratios are calculated |

<figure class="chart"><figcaption><b>Tutor and creator software: revenue to net loss (Rs per Rs 100 of operating revenue, Classplus FY24 consolidated)</b> <em>Rs</em><span class="cs"> Representative unit P&L, not company accounts: Classplus consolidated FY24 (year to 31 March 2024, includes Testbook, so not a pure software mix). Operating revenue Rs 212.6 Cr, total expenses Rs 375.7 Cr, employee benefits Rs 201.7 Cr, total income Rs 264 Cr and loss Rs 110.4 Cr are reported by Entrackr; other expenses and the small balance are calculated. As of 24 Nov 2026. Anchors:[^65][^32]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Tutor and creator software: revenue to net loss (Rs per Rs 100 of operating revenue, Classplus FY24 consolidated) (Rs)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-100.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">-50.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">50.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0" stroke-width="1.5"/><rect class="bar s1" x="64.2" y="18.0" width="62.7" height="118.0"/><text class="vl" x="95.6" y="14.0" text-anchor="middle">100.0</text><text class="ax" x="95.6" y="270" text-anchor="middle">Operating</text><text class="ax" x="95.6" y="282" text-anchor="middle">revenue</text><rect class="bar s2" x="151.3" y="18.0" width="62.7" height="112.0"/><text class="vl" x="182.7" y="14.0" text-anchor="middle">-94.9</text><text class="ax" x="182.7" y="270" text-anchor="middle">Employee cost</text><rect class="bar s2" x="238.5" y="130.0" width="62.7" height="96.5"/><text class="vl" x="269.9" y="126.0" text-anchor="middle">-81.8</text><text class="ax" x="269.9" y="270" text-anchor="middle">Other expenses</text><rect class="bar s1" x="325.6" y="136.0" width="62.7" height="90.5"/><text class="vl" x="357.0" y="132.0" text-anchor="middle">-76.7</text><text class="ax" x="357.0" y="270" text-anchor="middle">Loss before</text><text class="ax" x="357.0" y="282" text-anchor="middle">other income</text><rect class="bar s3" x="412.8" y="197.9" width="62.7" height="28.6"/><text class="vl" x="444.1" y="193.9" text-anchor="middle">24.2</text><text class="ax" x="444.1" y="270" text-anchor="middle">Other income</text><rect class="bar s3" x="499.9" y="197.2" width="62.7" height="1.0"/><text class="vl" x="531.3" y="193.2" text-anchor="middle">0.6</text><text class="ax" x="531.3" y="270" text-anchor="middle">Tax and</text><text class="ax" x="531.3" y="282" text-anchor="middle">balance</text><rect class="bar s1" x="587.1" y="136.0" width="62.7" height="61.2"/><text class="vl" x="618.4" y="132.0" text-anchor="middle">-51.9</text><text class="ax" x="618.4" y="270" text-anchor="middle">Net loss</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: Rs 100 less 94.9 and 81.8 leaves -76.7; plus 24.2 and 0.6 leaves -51.9 (calculated, checked in pnl2-check.txt). Only the revenue range, the commission, and the four consolidated cost figures are sourced; the per-creator revenue is an assumption and the split between subscription and commission is an assumption. Inc42's own figures on Classplus differ slightly from Entrackr (its text gives total expenses of Rs 165.5 Cr against Rs 375.7 Cr, which looks like a different basis), so use the Entrackr set[^32][^65] <span class="badge unconfirmed">Unconfirmed</span>.

**Cost and revenue functions.**
- Revenue per creator = plan fee + commission rate x course sales through the app. The plan fee is fixed, but commission scales with how well the creator sells, so a one-point rise in app-led sales (Rs 1,000 on the assumed Rs 1,00,000) adds Rs 150, or 0.4% of unit revenue (calculated).
- Employee cost = people per creator account x cost per person. Employee cost took Rs 95 of every Rs 100 of revenue, so one extra support hire per few hundred creators is a step cost that decides margin (calculated).
- Gateway and other cost = payment-processing rate x course sales + fixed tools. At an assumed 2% of Rs 1,00,000 this is Rs 2,000, 5% of unit revenue (assumption).
- Customer acquisition: Graphy's affiliate programme pays up to 50% of the first payment, so a Rs 25,000 first-year plan can cost up to Rs 12,500 to win through that channel (calculated)[^64] <span class="badge unconfirmed">Unconfirmed</span>.

**Where it leaks.**
- Employee cost (employee line; the investor): 94.9% of revenue before any other cost, with 18.1% of revenue in stock pay[^65].
- Creators who sell little (commission line; the creator who pays a fee and gets no return): the fee is paid whether or not courses sell, so churn follows weak sales (assumption).
- Platform pull (revenue line; the software side): Inc42 reports the test-prep vertical is about 64% of consolidated revenue and core software 34.6%, so the software line alone is not carrying the business[^32].
- Hardware (inventory line; the institute): Teachmint's FY25 account shows inventory at 35.7% of cost and smart-classroom products as the sole revenue source[^66].
- Interest income (other income line; the investor): Rs 24.2 of every Rs 100 of revenue came from other income, which hides the operating gap and falls as cash is spent (calculated).

**Probe in a case.**
1. Ask for revenue per creator split into plan fee and commission, and its spread by tier; this is the revenue line.
2. Ask what share of creators sell nothing through the app in a quarter, and their renewal rate; this is the commission line.
3. Ask for people per 100 creators by function (support, sales, engineering) and the cost per ticket; this is the 94.9% employee line.
4. Ask whether to charge for payments, add a higher plan, or cut the lowest plan; this moves the revenue mix between fee and commission.
5. Ask what share of revenue is the app marketplace or test prep against pure software, since the two have different margins; this tests the Testbook mix.
6. Ask what a creator does after leaving (own app, a video platform or a competitor) and what share of sales stays with the app; this tests the moat behind the commission line.

#### Side by side

**The four models earn from different places: a test-prep hybrid from teacher-led batches, a freemium app from converting daily habit, a course marketplace from enterprise subscriptions, and a programme manager from the gap between fee and the cost of finding and serving each learner; margins run from a 22 percent operating profit at PW to losses at upGrad and Classplus, and the order follows how much of the cost base is people and acquisition.**

| Model | Margin | Biggest cost | Path to profit | Capital intensity |
|---|---|---|---|---|
| Test-prep hybrid (PW) | Operating profit Rs 22.19 per Rs 100 of Q2 FY27 revenue, with Rs 7.44 treasury income lifting PBT | People, Rs 42.05 per Rs 100 | Online batch scale, offline centres to break even | Medium: centres and leases |
| Freemium app (Duolingo) | Operating income US$7.84 per US$100 | R&D, US$34.87 | Free to paid conversion with AI cost under gross margin | Low |
| Course marketplace (Coursera) | Operating margin minus 7.7 percent in Q3 2026 | Marketing, about US$34 per US$100 and content share US$26 | Enterprise growing faster than consumer, synergy from the Udemy merger | Low |
| Programme manager (upGrad) | Net loss 17.4 percent of FY25 operating revenue | People Rs 44.8 and advertising Rs 19.3 per Rs 100 | Cost per enrolment and completion | Low |
| Tutor software (Classplus) | Rs 1.77 of cost per Rs 1 of operating revenue in FY24 | Employees Rs 0.95 per Rs 1 | Creator sales through the app, commission | Low |

Each row is built from the matching P&L above, with its sources. In line one, the models converge: PW adds offline and AI, Coursera adds degrees and enterprise, upGrad adds a test-prep brand through Unacademy. In line two, the question to ask in a case is who owns the learner's repeat purchase, because that is the line every model is trying to own.


### Demand and supply dynamics, unit economics {fold}

**Edtech demand is anchored by high-stakes exams that fix the calendar, so the money sits with the few brands that can produce a visible rank; supply is a scarce star teacher plus an expensive centre or a cheap video, and the margin is decided by how much of the student's time can be served without a human.**

Worked numbers marked assumption carry no chip. Arithmetic on reported totals is labelled "calculated". Data is as of 24 Nov 2026 unless a line gives its own date. Company cards, P&Ls and each player's own numbers live in the other sections of the module.

#### Demand and supply today

| Measure | Figure | As of | Source |
|---|---|---|---|
| NEET UG registrations | 22,79,743 registered, 19,99,895 appeared, 2,79,848 absent (66,751 in 2025), 11,21,185 qualified (12,36,531 in 2025). The reason for the 2026 re-exam is not given in the source. | July 2026 |[^33] |
| India edtech equity funding | USD 4.3 billion in 2021; USD 214 million in Jan to Aug 2026; funded rounds 368 down to 36; median round USD 1.1 million; USD 7.1 billion across about 1,050 rounds, 94 acquisitions and 7 listings since 2021 | 4 Sep 2026 |[^8] |
| PhysicsWallah quarter | Revenue Rs 1,242.26 crore (up 18.2 percent), EBITDA Rs 348 crore (28.0 percent margin), PAT Rs 142.29 crore | Q2 FY27 |[^1] |
| PhysicsWallah IPO | Rs 3,480 crore (fresh Rs 3,100 crore, offer for sale Rs 380 crore), price band Rs 103 to 109; FY25 net loss Rs 216 crore | Nov 2025 |[^31] |
| Duolingo scale | 64.9 million DAU, 153.1 million MAU, 13.1 million paid subscribers, bookings USD 316.1 million | Q3 2026 |[^5] |
| Foreign campuses | UGC letters of intent to 12 foreign universities; 4 more registered in GIFT City | 20 Aug 2025 |[^67] |

<figure class="chart"><figcaption><b>India edtech equity funding (USD million)</b> <em>USD million</em><span class="cs"> Tracxn data as reported 4 Sep 2026: funded rounds fell from 368 in 2021 to 36 so far in 2026; the 2026 figure covers eight months only, so the true drop on a like-for-like basis is smaller than the 95 percent headline. Source:[^8]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="India edtech equity funding (USD million) (USD million)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">1,250</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">2,500</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">3,750</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">5,000</text><text class="ax" x="204.5" y="264" text-anchor="middle">2021 (full year)</text><rect class="bar s1" x="97.8" y="50.2" width="212.0" height="197.8"/><text class="vl" x="203.8" y="46.2" text-anchor="middle">4,300</text><text class="ax" x="509.5" y="264" text-anchor="middle">Jan to Aug 2026</text><rect class="bar s1" x="402.8" y="238.2" width="212.0" height="9.8"/><text class="vl" x="508.8" y="234.2" text-anchor="middle">214</text></svg></figure>

The shape is a fixed exam calendar on the demand side and a two-speed supply side: capital has left, so the survivors are those with profit (PW) or a parent (upGrad took Unacademy in an all-stock deal cleared July 2026, per Tracxn; the upGrad and Unacademy cards hold the terms).[^8] Offline demand has been shaken by student-wellbeing rules and the Kota decline; the research opened no Kota student count, so this page gives none. <span class="badge unconfirmed">Unconfirmed</span> The re-exam and rising absentees in NEET 2026 show that exam trust itself moves demand.[^33]

#### Per quarter at PhysicsWallah: what one student and one centre earn

<figure class="chart"><figcaption><b>PhysicsWallah revenue from operations by channel, Q2 FY27 (Rs crore)</b> <em>Rs crore</em><span class="cs"> Quarter ended 30 Sep 2026, reported Nov 2026. Online is 55.8 percent and offline 43.5 percent of Rs 1,242.26 crore revenue from operations; offline centres 370 against 314 a year earlier. Source:[^1]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="PhysicsWallah revenue from operations by channel, Q2 FY27 (Rs crore) (Rs crore)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">200.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">400.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">600.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">800.0</text><text class="ax" x="146" y="79.5" text-anchor="end">Online</text><rect class="bar s1" x="152" y="35.2" width="423.0" height="79.0"/><text class="vl" x="579.0" y="78.5">693.5</text><text class="ax" x="146" y="194.5" text-anchor="end">Offline</text><rect class="bar s1" x="152" y="150.2" width="329.9" height="79.0"/><text class="vl" x="485.9" y="193.5">540.9</text></svg></figure>

| Line | Value | Basis |
|---|---|---|
| Online revenue | Rs 693.52 crore, 55.8 percent of operations revenue |[^1] |
| Offline revenue per centre per quarter | about Rs 1.46 crore | Rs 540.87 crore over 370 centres (calculated; some offline revenue is not from the 370 centres) |
| Online collection per user | Rs 4,280 (period not stated in the source) |[^1] |
| Check | 1.5 million users times Rs 4,280 is about Rs 642 crore against Rs 693.52 crore online revenue | Calculated; the gap of about 8 percent is plausible if collection and revenue are timed differently |

Online is the high-growth line (up 26.4 percent) and offline the slow, rent-heavy one (up 9 percent), so mix shift upwards helps margin only if retention holds.[^1]

#### Freemium app: Duolingo per subscriber

Paid subscribers are 13.1 million of 153.1 million MAU, about 8.6 percent (calculated). Subscription bookings of USD 278.4 million over 13.1 million subscribers is about USD 21 a subscriber a quarter, or about USD 7 a month (calculated).[^5] Adjusted EBITDA margin was 25.5 percent against 29.5 percent a year earlier, so growth costs margin even at scale. The main lever is DAU growth (up 29 percent) turning into paid at a stable rate.

#### Driver trees

```diagram
type: tree
title: Test-prep batch contribution per student
tree: |
  Contribution per student
    Revenue
      List price of batch
      Discount and scholarship test
      Refund and drop-out share
    Variable cost
      Teacher payout (fixed fee or revenue share)
      Doubt support and test checking
      Payment and EMI fees
      Marketing cost per paid student
    Fixed cost spread
      Studio and content
      Centre rent and fit-out (offline only)
```

```diagram
type: tree
title: Freemium learning app growth
tree: |
  Paid revenue
    Daily active users
      New users
      Retention of the day-30 cohort
      Notification and streak resurrection
    Free to paid rate
      Free-tier limits
      Price and plan mix
    Cost to serve
      Content
      AI inference per active hour
```

#### Interview use

- **If asked how PW makes money:** online batches at low price (collection of Rs 4,280 a user), offline centres for higher price, offline 43.5 percent of revenue, EBITDA margin 28.0 percent in Q2 FY27.[^1]
- **If asked why edtech funding fell:** USD 4.3 billion in 2021 to USD 214 million in eight months of 2026, funded rounds from 368 to 36, so say capital moved to fewer, larger bets.[^8]
- **If asked whether coaching can be replaced by AI:** use the cost line, Rs 17 an hour against Rs 4,280 collection, and say the exam rank, accountability and cohort are what a model does not supply yet.[^1]

### The rules, step by step {ref}

**Indian edtech rules sit in four layers: consumer advertising and refund rules (law), state coaching Acts (law, patchy), courts and ministry guidelines (binding or not depending on source) and data and finance rules (law, phased); the PM question is always which layer binds your product on the day you ship.**

Each rule below gives what it says, who gains, who loses, status and date, and whether it is law, draft or guidance. Status is as of 24 Nov 2026. Each figure comes from the source named on that line; where a primary page was not opened this page says so.

#### Ministry of Education guidelines for coaching centres (16 Jan 2024)

- **What it says.** Prior registration for every coaching centre and branch; no enrolment under 16 unless the student has finished secondary school; tutors with at least a graduate degree; at least 1 square metre per student; no more than 5 hours of coaching a day; a weekly off; a pro-rata refund within 10 days if a student leaves; no fee increase during a course; no misleading ads and no rank or marks guarantee; a counselling system as a condition of registration; no batching by performance; penalties of Rs 25,000 for a first offence and Rs 1,00,000 for a second, then cancellation.[^43]
- **Who gains.** Parents and students, through refunds and safety rules.
- **Who loses.** Large online-first coaching brands that enrol 14 and 15 year-olds in foundation batches, and small centres that cannot afford fit-out.
- **Status and date.** Issued 16 Jan 2024 by the Department of Higher Education. Guidelines, not an Act: states must adopt them through their own rules; the penalties and registration only bite where a state notifies.[^43] Whether the age limit covers online-only coaching was disputed by centres in coverage the research did not open. <span class="badge unconfirmed">Unconfirmed</span>

#### CCPA guidelines on misleading ads in the coaching sector (13 Nov 2024) and penalties

- **What it says.** No false claims on courses, faculty, fees, refund policy, selection rates or rankings; no guaranteed admission or marks; no false urgency such as "last seats"; a student's name, photo or testimonial may be used only with written consent obtained after the result; where a photo is used the ad must state the student's name, rank, course and whether the student paid; disclaimers must be as prominent as the claim; endorsers are accountable; centres of more than 50 students are covered; centres must join the National Consumer Helpline.[^68]
- **Who gains.** Aspirants who choose a coaching brand on rank claims.
- **Who loses.** Brands whose growth depended on topper-photo advertising.
- **Status and date.** Guidelines under the Consumer Protection Act 2019, notified 13 Nov 2024; the CCPA can penalise a contravention.[^68] Enforcement: by Dec 2024 the CCPA had issued 45 notices and imposed Rs 54,60,000 on 18 institutes.[^68] By late Dec 2025 the total was Rs 1,09,60,000 on 28 institutes after 157 notices, including Rs 11 lakh on Vision IAS for claiming 119-plus successful candidates when only 3 had enrolled in its course.[^28] <span class="badge unconfirmed">Unconfirmed</span> The Vision IAS enrolment detail comes from a headline the research saw in search; the fetched page confirms the Rs 11 lakh and the totals only. <span class="badge unconfirmed">Unconfirmed</span> a search turned up no CCPA order against PW, Unacademy or Allen. <span class="badge unconfirmed">Unconfirmed</span>

#### Rajasthan Coaching Centres (Control and Regulation) Act 2025

- **What it says.** Applies to centres teaching more than 100 students; a state Authority in Jaipur and a District Committee under each District Magistrate; registration valid three years; at least 1 square metre per student; tutors with at least a graduate degree; fees "fair and reasonable" with no numerical cap; fees payable in at least four equal instalments; pro-rata refund within 10 days and full refund if registration is cancelled; no fee rise mid-course; counselling system and immediate help for distressed students; no more than 5 hours a day; penalties of Rs 50,000 and then Rs 2,00,000, then cancellation; no misleading ads. The text sets no minimum age.[^44]
- **Who gains.** Students in Kota, Sikar and Jaipur; the state, which gets a registry.
- **Who loses.** Centres that rely on up-front annual fees and performance-based batching.
- **Status and date.** Law: Governor's assent 23 Sep 2025, gazetted 26 Sep 2025, in force on a date the government notifies. The research did not confirm that date or that rules are notified. <span class="badge unconfirmed">Unconfirmed</span>[^44] The summary came from a PRS copy that says it is not independently verified. The Bill was reported to be referred to a select committee after criticism and a state-level age limit was dropped, per search headlines the research did not open. <span class="badge unconfirmed">Unconfirmed</span>

#### Supreme Court guidelines on student mental health (25 Jul 2025)

- **What it says.** In Sukdeb Saha v State of Andhra Pradesh, a bench of Justices Vikram Nath and Sandeep Mehta issued 15 pan-India guidelines citing a legislative and regulatory vacuum: a uniform mental health policy reviewed yearly; at least one qualified counsellor, psychologist or social worker in institutions of 100 or more students; no grouping students by marks, no public shaming; safety measures in residential premises; confidential complaint systems; and a direction that states and Union Territories require registration, student protection norms and grievance redressal for private coaching centres.[^69]
- **Who gains.** Students in residential coaching, particularly in Kota and other hubs.
- **Who loses.** Centres that segregate batches by rank and run on weekly ranking tests.
- **Status and date.** Court directions, binding until Parliament or the competent authority legislates; states were to notify rules within two months as far as practicable, the Centre was to file a compliance affidavit within 90 days and the matter was listed for 27 Oct 2025. If neglect contributes to a student's self-harm the institution is treated as culpable.[^69] The research did not open the later compliance hearing or state rules. <span class="badge unconfirmed">Unconfirmed</span>

#### DPDP Act and Rules 2025 on children's data

- **What it says.** A child is anyone under 18; a platform must get verifiable consent from a parent or lawful guardian before processing a child's data, using existing reliable records or a token from an authorised entity such as DigiLocker; it must not process in a way that harms the child's well-being and must not track, monitor behaviour or target ads at children unless an exemption applies; educational institutions are exempt from these duties when processing for teaching and safety.[^29] Penalties for child-related breaches can reach Rs 200 crore, and Rs 250 crore for a security failure.[^34]
- **Who gains.** Parents and children.
- **Who loses.** B2C apps with one-tap OTP sign-up, ad-funded free tiers and unified analytics, and any platform that profiles under-18 learners for retargeting. B2B platforms acting for a school lose less, because consent shifts to the school.[^29]
- **Status and date.** Law: Rules notified 14 Nov 2025 with an 18-month phased compliance period, so full obligations land around 14 May 2027 (calculated).[^34] The exact date for the child-data rule inside the phases was not confirmed in the pages checked. <span class="badge unconfirmed">Unconfirmed</span> Link: the [consumer AI](#i10-consumer-ai) brief (consumer AI) and the [B2B SaaS](#i11-b2b-saas-collaboration-crm) brief (B2B SaaS).

#### UGC rules for online and ODL degrees

- **What it says.** Regulations of 2020 (as amended) let UGC-entitled HEIs offer online and ODL programmes only after UGC recognition applied for each year on the DEB portal; applying does not guarantee approval, and for 2025-26 the last date was 3 Apr 2025.[^70] Eligibility rests on NAAC and NIRF thresholds; the exact numbers and the franchise and partner rules were not confirmed in the sources used. <span class="badge unconfirmed">Unconfirmed</span> A 28 Jul 2026 UGC circular lets HEIs already approved for the two-year PG in ODL or online mode offer one-year PG programmes to holders of a four-year honours degree; MBA, MCA and PGDM entry stays with their own regulators.[^40]
- **Who gains.** Approved universities and the platforms that market their programmes: upGrad, Coursera partners, Eruditus, Great Learning.
- **Who loses.** Unapproved universities and any platform that sold a programme before approval; students bear the risk.
- **Status and date.** Regulations in force; yearly approvals; a one-year PG circular dated 28 Jul 2026 (it replaces one of 24 Jul 2026).[^40] A healthcare-programme restriction was reported in a headline the research did not open. <span class="badge unconfirmed">Unconfirmed</span>

#### Viksit Bharat Shiksha Adhishthan Bill 2025 (the HECI plan)

- **What it says.** One higher-education regulator to replace UGC, AICTE and NCTE, with three councils for regulation, standards and accreditation.[^71] The PRS page does not mention online education.
- **Who gains.** The Centre; institutions that want one approval point.
- **Who loses.** State universities, which opposition members say are sidelined, and the existing regulators.[^72]
- **Status and date.** Draft, not law. Introduced in the Lok Sabha 15 Dec 2025 and sent to a Joint Parliamentary Committee on 16 Dec 2025.[^71] The committee was constituted 10 Feb 2026; a 17 Jul 2026 report said it would broadly back the Bill with safeguards for states and for IITs and IIMs, with adoption expected on 20 Jul 2026.[^20] A 19 Jul 2026 report said the committee meeting set for 20 Jul was cancelled and the Bill remained pending.[^72] A search turned up no passage or tabling after that date. <span class="badge unconfirmed">Unconfirmed</span>

#### RBI digital lending and no-cost EMI

- **What it says.** The RBI issued the Reserve Bank of India (Digital Lending) Directions, 2025, as a unified code for digital lenders. The research saw the RBI notification page in search but did not open it, so this page gives no clause. <span class="badge unconfirmed">Unconfirmed</span> For edtech the practical points to check are disclosure of the key fact statement, direct disbursal to the borrower or the regulated entity, and a cooling-off period; these are expectations, not confirmed. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains / loses.** Students and parents who sign EMI loans at a counter; edtech sellers that relied on lender partners to close sales lose speed.
- **Status and date.** Directions in force from 2025, date not confirmed. "No-cost EMI" as an advertising term was not researched in a primary source. <span class="badge unconfirmed">Unconfirmed</span> Consumer complaints that loans started before course access are discussed on citizen-guide sites the research did not treat as primary. Link: the [banking and lending](#i17-banking-lending-cards) brief.

#### GST on coaching and education

- **What it says.** Private tuition centres, JEE and NEET coaching, edtech platforms and test-preparation programmes stay at 18 percent GST after the Sep 2025 reforms; a Rs 50,000 course carries Rs 9,000 of tax. School fees from pre-school to Class 12 and university degree programmes are outside the GST net, as are NSDC-recognised vocational courses; online certification and executive education are not exempt.[^39]
- **Who gains.** Schools and universities. **Who loses.** Coaching buyers and edtech sellers, who either pass on tax or absorb it.
- **Status and date.** Law; the article is dated 5 Sep 2025. A search turned up no later change. <span class="badge unconfirmed">Unconfirmed</span> Whether a recognised institution running coaching is taxed differently was not covered. <span class="badge unconfirmed">Unconfirmed</span>

#### Foreign campuses in India

- **What it says.** UGC (Setting Up and Operation of Campuses of Foreign Higher Educational Institutions in India) Regulations 2023 let approved foreign universities open campuses; GIFT City has a separate IFSCA regime from 2022.[^67]
- **Who gains.** Students who want a foreign degree at home; study-abroad edtech if it becomes the admissions channel.
- **Who loses.** Study-abroad counselling firms and some Indian private universities.
- **Status and date.** Law in force. As of 20 Aug 2025 UGC had issued letters of intent to 12 universities, including Southampton (operational in Gurugram), Liverpool and York, and four others were registered in GIFT City (Deakin, Wollongong, Queen's Belfast, Coventry).[^67] The list in the source repeats one name; confirm against the official list. <span class="badge unconfirmed">Unconfirmed</span>

#### US: 2U, OPMs and the Department of Education

- **What it says.** In Feb 2023 the Department of Education issued guidance GEN-23-03 on third-party servicers whose broad definition could cover companies that supply content, software and services to colleges; 2U sued on 4 Apr 2023 arguing the Department skipped rulemaking; the guidance was suspended in Apr 2023 and the Department said on 21 Oct 2024 it would formally rescind it by 18 Nov 2024.[^73]
- **Who gains.** OPMs and their university partners, because bundled revenue-share contracts were not banned.
- **Who loses.** Students, if pricing and recruiting practices stay unregulated.
- **Status and date.** Guidance rescinded; the Department could still try a rule through negotiated rulemaking, and the source says it was unclear whether it would.[^73] The 2U bankruptcy of 2024 and the sale of edX to Noodle came from background knowledge and search headlines, not an opened page. <span class="badge unconfirmed">Unconfirmed</span> The Educause page does not discuss bundled-services guidance by name. A November 2025 House committee letter to the Department appeared in search and was not read. <span class="badge unconfirmed">Unconfirmed</span>

#### China, July 2021 tutoring ban

- **What it says.** China banned for-profit tutoring in academic subjects for school-age children in July 2021 under the "double reduction" campaign; by the end of 2021 the number of curriculum-based tutoring organisations fell by more than 80 percent.[^74]
- **Who gains.** Families that wanted lower pressure and cost; the state.
- **Who loses.** Listed tutoring companies, tutors and investors.
- **Status and date.** Law and enforcement continue. In Jan 2026 a Beijing regulator fined a company 67.28 million yuan (about USD 9.7 million) for unlicensed academic classes run from 2023 to 2025; enforcement had loosened but unlicensed tutoring persists and licences are scarce.[^74] PM lesson: regulatory risk is binary for a product that sells to minors, so diversify to adult skills and non-academic subjects.

#### UPI charges on education payments (Sep 2026, reported)

- **What it says.** A 15 Sep 2026 article says educational payments up to Rs 2,000 are free of MDR on UPI and larger ones follow a flat or capped framework; it names no regulation and gives no effective date.[^42] <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains / loses.** Parents and schools gain; payment processors lose fee income. Affects: Razorpay and PhonePe. Link: the [payments and UPI](#i01-payments-upi) brief.
- **Status and date.** Reported guidance, not a primary rule.

#### Not researched in this part

ASCI edtech advertising rules, teacher gig status and labour law, Telegram piracy of course content, Karnataka and other state coaching rules, AI curriculum from Class 3 and CBSE AI policy, student visa policy, and the US Chegg v Google suit. Each is listed in the coverage map with the reason. <span class="badge unconfirmed">Unconfirmed</span>

### Technology and infrastructure stack {ref}

**An edtech stack has five layers: content and video delivery, the classroom and learning app, assessment and proctoring, an AI layer for tutoring and support, and payments; most of the cost sits in video bandwidth and, increasingly, in model inference.**

The research opened few engineering sources for edtech, so most lines below are standard industry practice and are marked as such with no number. Sourced numbers are the exception and carry chips.

#### Video delivery and low bandwidth

- **Delivery.** Recorded lessons are normally served as adaptive-bitrate streams through a CDN, with several qualities so a 2G or 3G phone can drop to audio and slides. This is standard practice; the research opened no PW or Unacademy engineering page. <span class="badge unconfirmed">Unconfirmed</span>
- **Live classes.** Live classes need a lower-latency path than recorded lessons and a chat and poll layer; the cost grows with concurrency. No sourced figure. <span class="badge unconfirmed">Unconfirmed</span>
- **Low-bandwidth and language.** Google says Gemini and NotebookLM work in 10 Indian languages (company claim), which matters for Hindi and other medium students.[^37] Offline downloads and lite apps are a product choice the research did not source. <span class="badge unconfirmed">Unconfirmed</span>

#### Proctoring and assessment integrity

- **Why it matters.** The NEET UG 2026 absentee count of 2,79,848 against 66,751 in 2025 and a re-exam show that exam trust drives demand.[^33] The research did not open the reason for the re-exam.
- **Online degree exams.** UGC rules cover proctored examination for online programmes; the research did not open the clause. <span class="badge unconfirmed">Unconfirmed</span> A platform that runs degree exams carries a biometric and CCTV data load that falls under DPDP.

#### AI tutor stack and cost per student

- **Components.** A large model, a retrieval layer on the board syllabus and past papers, a Socratic prompt that withholds answers, a voice front end for Indian languages and a safety layer for minors. OpenAI built Study Mode instructions with teachers and pedagogy experts.[^35]
- **Cost.** PhysicsWallah estimates the cost to serve its AI Tuto voice tutor at Rs 17 an hour (company estimate).[^1]
- **Worked example.** Assume a student uses the tutor 1 hour a day for 150 days: 150 hours times Rs 17 is Rs 2,550 (calculated, usage is an assumption). That is about 60 percent of the Rs 4,280 average collection per user, so heavy use eats most of the revenue unless the tutor is priced separately or capped.[^1] Against a human one-to-one tutor at an assumed Rs 500 an hour, the model is about 30 times cheaper per hour (assumption, calculated).
- **Free competition.** OpenAI gave ChatGPT Go free to users in India for 12 months from 4 Nov 2025, and Google gave students a year of AI Pro.[^36][^21] An edtech tutor must win on syllabus fit, accountability and rank outcomes, not on raw answers.
- **Support and code.** PW says automated systems handle 80 percent of support queries and 92 percent of internal code (company claims).[^1]

#### Payments and fees

- **Rails.** UPI, cards, net banking and EMI through lender partners; schools use fee-collection software tied to a payment gateway. Razorpay, PhonePe, Paytm and Cashfree list education payment pages; none was read. <span class="badge unconfirmed">Unconfirmed</span>
- **Pricing pressure.** A reported education MDR rule would cut processor income on small fee payments.[^42] <span class="badge unconfirmed">Unconfirmed</span>
- **Recurring payments.** Subscription apps use mandates and auto-debit; refund and cancellation duties arise under the coaching rules.[^43]


::: sources
Built on:
- XLRI Prometheus PM Casebook 2025
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 74 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 66 items in this module
As of: 25 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [yourstory.com](https://yourstory.com/2026/11/physicswallah-posts-rs-1242-cr-top-line-in-q2-net-profit-doubles)
[^2]: [compoundingai.in](https://compoundingai.in/market-news/pwl-q2-fy27-results-analysis)
[^3]: [entrackr.com](https://entrackr.com/fintrackr/physicswallah-spent-rs-1426-cr-on-salaries-in-fy25-offline-arpu-stood-at-rs-40405-10059672)
[^4]: [sec.gov](https://sec.gov/Archives/edgar/data/0001651562/000165156226000068/cour-20260930xshareholde.htm)
[^5]: [sec.gov](https://sec.gov/Archives/edgar/data/0001562088/000162828026069474/q3fy26duolingo9-30x26share.htm)
[^6]: [inc42.com](https://inc42.com/buzz/upgrads-gross-revenue-crosses-%E2%82%B92000-cr-in-fy26-loss-narrows-52-yoy-to-%E2%82%B9130-cr/)
[^7]: [yourstory.com](https://yourstory.com/2026/05/physicswallah-fy26-revenue-rises-rs-3900-cr-ai-offline-profitability-focus)
[^8]: [india.entrepreneur.com](https://india.entrepreneur.com/business-news/indias-edtech-sector-moves-from-funding-led-growth-to-model-led-consolidation-tracxn)
[^9]: [cxotoday.com](https://cxotoday.com/others/indias-edtech-pivot-funding-led-expansion-gives-way-to-model-led-consolidation/)
[^10]: [business-standard.com](https://business-standard.com/markets/ipo/physicswallah-stock-market-debut-listing-gain-125111800906_1.html)
[^11]: [univest.in](https://univest.in/blogs/physicswallah-q2-results-physicswallah-shares-jump-buy-sell-hold-5-november-2026)
[^12]: [inc42.com](https://inc42.com/buzz/cci-clears-upgrads-unacademy-acquisition/)
[^13]: [yourstory.com](https://yourstory.com/2026/07/nclt-stays-byjus-bidding-process-till-next-hearing)
[^14]: [businesswire.com](https://businesswire.com/news/home/20260511605128/en/)
[^15]: [news.careers360.com](https://news.careers360.com/no-student-below-16-rank-guarantee-performance-based-batches-public-results-norms-for-coaching-centres-moe)
[^16]: [news.careers360.com](https://news.careers360.com/ccpa-slaps-rs-15-lakh-fine-on-vajirao-reddy-institute-false-upsc-cse-result-claims-misleading-higher-penalty-repeat-violation)
[^17]: [verdictum.in](https://verdictum.in/court-updates/supreme-court/sukdeb-saha-v-the-state-of-andhra-pradesh-2025-insc-893-mental-health-policy-educational-institutions-1586163)
[^18]: [news.careers360.com](https://news.careers360.com/coaching-centre-assam-rajasthan-law-regulate-jee-main-neet-ug-cuet-exam-student-suicide-kota-sikar-fees-refund-counselling-faculty/amp)
[^19]: [storyboard18.com](https://storyboard18.com/amp/digital/breaking-govt-notifies-final-dpdp-rules-sets-staggered-rollout-with-key-obligations-for-data-fiduciaries-84201.htm)
[^20]: [organiser.org](https://organiser.org/2026/07/17/370243/bharat/jpc-set-to-back-viksit-bharat-shiksha-adhishthan-bill-recommends-safeguards-on-autonomy-and-federalism/)
[^21]: [blog.google](https://blog.google/intl/en-in/company-news/technology/students-in-india-just-got-a-gemini-upgrade/)
[^22]: [business-standard.com](https://business-standard.com/amp/markets/news/bumper-debut-physicswallah-lists-at-33-premium-beats-gmp-forecasts-125111800212_1.html)
[^23]: [indmoney.com](https://indmoney.com/blog/us-stocks/duolingo-stock-rally-q3-earnings-duol-stock)
[^24]: [globenewswire.com](https://globenewswire.com/news-release/2026/11/03/3394197/0/en/chegg-reports-third-quarter-2026-earnings.html)
[^25]: [kotakneo.com](https://kotakneo.com/news/sectors/upgrad-completes-200-million-acquisition-of-unacademy-after-valuation-reset/)
[^26]: [finanznachrichten.de](https://finanznachrichten.de/nachrichten-2026-05/68458395-coursera-inc-completes-combination-with-udemy-inc-to-build-the-world-s-most-comprehensive-skills-platform-004.htm)
[^27]: [inc42.com](https://inc42.com/?p=569539)
[^28]: [news.careers360.com](https://news.careers360.com/vision-ias-fined-rs-11-lakh-ccpa-for-misleading-upsc-cse-result-advertisement-ads-penalties-coaching-institutes-cross-rs-1-crore/amp)
[^29]: [livelaw.in](https://livelaw.in/articles/dpdp-child-data-rules-demand-edtech-platforms-555317)
[^30]: [knowledge.wharton.upenn.edu](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education)
[^31]: [business-standard.com](https://business-standard.com/markets/ipo/physicswallah-ipo-rapid-expansion-mixed-outlook-should-you-apply-125111000767_1.html)
[^32]: [inc42.com](https://inc42.com/?p=522521)
[^33]: [news.careers360.com](https://news.careers360.com/neet-ug-2026-result-highlights-absentees-surge-qualifiers-fall-cut-offs-rise-toppers-list)
[^34]: [static.pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf)
[^35]: [business-standard.com](https://business-standard.com/technology/tech-news/openai-introduces-study-mode-chatgpt-125072901816_1.html)
[^36]: [techcrunch.com](https://techcrunch.com/2025/10/27/openai-offers-free-chatgpt-go-for-one-year-to-all-users-in-india)
[^37]: [blog.google](https://blog.google/intl/en-in/company-news/technology/our-approach-to-ai-in-learning-and-how-students-in-india-are-embracing-the-future/)
[^38]: [blog.khanacademy.org](https://blog.khanacademy.org/?p=16370)
[^39]: [businesstoday.in](https://businesstoday.in/personal-finance/tax/story/gst-20-school-supplies-gets-cheaper-jeeneet-private-coaching-to-draw-18-rate-492781-2025-09-05)
[^40]: [scconline.com](https://scconline.com/blog/post/2026/08/17/ugc-one-year-pg-programmes-odl-online-nep-2020/)
[^41]: [indianstartuptimes.com](https://indianstartuptimes.com/startup-deep-dive/teachmint-deep-dive/)
[^42]: [businesstoday.in](https://businesstoday.in/personal-finance/news/story/are-school-college-fee-payments-exempt-from-standard-upi-mdr-heres-the-answer-555734-2026-09-15)
[^43]: [education.gov.in](https://education.gov.in/sites/upload_files/mhrd/files/document-reports/Guideliens_Coaching_Centres_en.pdf)
[^44]: [prsindia.org](https://prsindia.org/files/bills_acts/acts_states/rajasthan/2025/Act16of2025RJ.pdf)
[^45]: [kotakneo.com](https://kotakneo.com/financial-results/physicswallah-share-price-q2fy2026-27-results/)
[^46]: [openthemagazine.com](https://openthemagazine.com/business/physicswallahs-1031-crore-classroom-business-has-a-rent-problem)
[^47]: [hdfcsec.com](https://hdfcsec.com/hsl.docs/PhysicsWallah%20IPO%20Note-202511141239581364491.pdf)
[^48]: [inc42.com](https://inc42.com/buzz/physicswallah-returns-to-the-black-in-q2-posts-a-profit-of-%E2%82%B9143-6-cr/)
[^49]: [compoundingai.in](https://compoundingai.in/market-news/pwl-q2-fy27-earnings-call)
[^50]: [sovrenn.com](https://sovrenn.com/financial-results/physicswallah?view=consolidated)
[^51]: [nsearchives.nseindia.com](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_162412_27052026221230_iXBRL_WEB.html)
[^52]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/physicswallah-offline-fy27-break-even-ppt-cmwkqr8br000d2nmukpkd2hgj)
[^53]: [sec.gov](https://sec.gov/Archives/edgar/data/0001562088/000162828026069692/duol-20260930.htm)
[^54]: [sec.gov](https://sec.gov/Archives/edgar/data/0001562088/000162828026053299/q2fy26duolingo6-30x26share.htm)
[^55]: [finviz.com](https://finviz.com/news/414652/duolingo-reports-third-quarter-2026-results)
[^56]: [finviz.com](https://finviz.com/news/412166/coursera-reports-third-quarter-2026-financial-results)
[^57]: [teach.udemy.com](https://teach.udemy.com/enabling-investment-subscription-terms-update/)
[^58]: [inc42.com](https://inc42.com/?p=540943)
[^59]: [entrackr.com](https://entrackr.com/fintrackr/upgrad-turns-ebitda-positive-in-fy25-reports-rs-1943-cr-gross-revenue-10605459)
[^60]: [yourstory.com](https://yourstory.com/2026/08/upgrads-ebitda-jumps-8x-rs-123-cr-in-fy26-gross-revenue-crosses-rs-2000-cr)
[^61]: [entrackr.com](https://entrackr.com/fintrackr/eruditus-clocks-rs-3733-cr-revenue-in-fy24-narrows-losses-by-83-8918450)
[^62]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Online_program_manager)
[^63]: [allcampus.com](https://allcampus.com/?p=4333)
[^64]: [indianstartuptimes.com](https://indianstartuptimes.com/startup-deep-dive/graphy-deep-dive/)
[^65]: [entrackr.com](https://entrackr.com/2024/10/classplus-revenue-spikes-2x-to-rs-260-cr-in-fy24-cuts-losses-by-57)
[^66]: [entrackr.com](https://entrackr.com/fintrackr/teachmints-revenue-jumps-43x-in-fy25-10550884)
[^67]: [news.careers360.com](https://news.careers360.com/ugc-12-foreign-universities-approves-campuses-mumbai-highest-4-registered-gift-city-gujarat-gurugram-delhi-ncr-bengaluru-chennai/amp)
[^68]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2073013)
[^69]: [news.careers360.com](https://news.careers360.com/supreme-court-student-suicides-pan-india-15-guidelines-mental-health-neet-jee-upsc-kota-coaching-schools-colleges-cbi)
[^70]: [news.careers360.com](https://news.careers360.com/ugc-asks-universities-apply-for-approval-of-odl-online-courses-for-academic-year-2025-26/amp)
[^71]: [prsindia.org](https://prsindia.org/billtrack/the-viksit-bharat-shiksha-adhishthan-bill-2025)
[^72]: [theprint.in](https://theprint.in/politics/discussed-clause-by-clause-now-put-on-backburner-house-panel-defers-viksit-bharat-shiksha-bill-meet/2990601/)
[^73]: [er.educause.edu](https://er.educause.edu/articles/2024/11/ed-formally-rescinds-2023-guidance-letter-on-third-party-servicers)
[^74]: [thestar.com.my](https://thestar.com.my/aseanplus/aseanplus-news/2026/01/31/china-crushes-rumours-of-after-school-tutoring-comeback-with-huge-fine)
