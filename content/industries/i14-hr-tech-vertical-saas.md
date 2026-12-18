---
id: i14-hr-tech-vertical-saas
title: "HR tech and vertical SaaS"
section: industries
order: 15
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-13
summary: "How HR and industry software earns from the record and the money flowing through it, who the players are, what PMs worry about, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i14-hr-tech-vertical-saas
tags: [industry-playbook, hr-tech-and-vertical-saas]
---

# HR tech and vertical SaaS

If you're asked to design something at Darwinbox, Keka or ADP, sort out who's who first. The HR or finance head buys the software, a payroll admin works in it, and the employee mostly cares that the salary is right. It's a good first step for software built for one trade too, such as restaurant billing. This brief takes about 15 minutes and goes through how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** become the system of record, the one trusted copy of the data, for one function or one profession. HR tech (software for human resources) keeps the employee, the salary and the leave balance. Vertical SaaS (subscription software built for one trade) runs a restaurant, a drug company's sales team or a small shop.
- **The money:** a subscription for the record, then a cut or interest on the money that flows through it. ADP, a payroll company, earns interest on salary money it holds. Toast, a restaurant software company, takes a slice of each card payment.[^1][^2]
- **What's changing:** AI agents (software that completes a task on its own) are putting pressure on per-seat pricing (a fee for each person counted). In India, people are also asking whether a billing or ledger app can earn from payments at all.
- **Companies to know:** Workday, Darwinbox, Keka, ADP, Toast, Veeva, Petpooja and Vyapar. Related briefs: [payments and UPI](#i01-payments-upi), [B2B SaaS](#i11-b2b-saas-collaboration-crm), [data and AI](#i13-data-analytics-enterprise-ai) and [healthcare](#i19-healthcare-pharma).

When an interviewer asks what the moat is (what stops customers leaving), I'd say it's the legal record plus the money moving through it. If the conversation turns to AI, I'd price an agent on a finished task, with a cap and a cost preview. For AI in hiring, I'd log the reason for each decision and keep a human sign-off.

## How the money flows

One month of payroll in India shows the record and the money together. The person who signs often isn't the one who uses it: an HR head or finance head buys, and payroll admins and employees use it day to day.

```diagram
type: flow
title: An Indian payroll month (illustrative)
steps:
  - Employer funds payroll | Net pay plus statutory dues go to the payroll account
  - Software computes | Wage rules, provident fund, state insurance and tax deducted at source
  - Employee is paid | Net salary reaches the bank account on pay day
  - Statutory deposits | Provident fund, state insurance and tax go to government bodies by monthly due dates
  - Software is paid separately | Per head subscription, plus any payments or early-wage add-on
```

| Revenue line | Who pays | What filings and price lists show |
|---|---|---|
| HR suite subscription, per employee | Large employers | Workday: $2.471 billion, up 13.9%, quarter to 31 Jul 2026[^3] |
| Indian HR software, base fee plus per head | HR head or founder | greytHR ₹2,495 base and ₹45 a head above 50; Keka about ₹9,999 a month for up to 100 employees, May 2026[^4] |
| Float (interest on client money held) | Not billed to the client | ADP: $329.3 million, 6.0% of revenue (calculated), quarter to 30 Sep 2026[^1] |
| Card payments take rate (share of each sale kept) | Restaurant | Toast: about 2.6 cents of revenue and 0.6 cent of gross profit per dollar processed, quarter to 30 Sep 2026 (calculated)[^2] |
| AI credits | Employer | Workday: 1 credit to retrieve information, 5 to complete a task, no public dollar price[^5] |

**The record keeps the customer, and the money flowing through it is a second income that software fees alone do not give.**

That second income has its own risk. ADP earned $1.35 billion of interest on client money in FY26 (its year to June 2026), and a one-point move in yield is worth about $0.4 billion a year (calculated).[^6] It goes up and down with interest rates, whatever the product team does.

In India it's harder to earn this way. UPI (the instant bank payment system) carried no merchant fee for years. A 0.4% fee on merchant payments above ₹2,000 was due to start on 15 Oct 2026 but has been deferred, and it isn't clear whether any of it would reach a software company.[^7][^8] So billing apps here have had to earn from software, cards and lending.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Workday](#i14-hr-tech-vertical-saas-companies~workday) | Large-company HR and finance suite, per employee | Revenue $2.649 billion, quarter to 31 Jul 2026[^3] | The record is painful to move | Fewer staff at customers means fewer seats |
| ADP | Payroll fees plus float | Revenue $5.5 billion, quarter to 30 Sep 2026[^1] | Interest on a very large pool of client money[^1] | Float income falls when rates fall |
| [Darwinbox](#i14-hr-tech-vertical-saas-companies~darwinbox) | India-born HR suite for large employers | ₹533.9 crore revenue in FY25 (year to March 2025)[^9]; 1,400+ enterprises, Aug 2026[^10] | Indian and Gulf payroll and compliance built in | Losses, and a costly US push |
| [Keka](#i14-hr-tech-vertical-saas-companies~keka) | HR and payroll for growing Indian firms | ₹133.9 crore revenue, FY25[^11] | Statutory coverage a company will not risk moving | Net loss about ₹71.8 crore in FY25[^11] |
| [Toast](#i14-hr-tech-vertical-saas-companies~toast) | Restaurant billing software, payments and loans | $2.5 billion annual recurring revenue (a year of repeat income at today's rate), about 189,000 locations, 30 Sep 2026[^12] | Software and payments share one data set | Booked $35 million of bad debt and credit cost in the quarter[^13] |
| [Petpooja](#i14-hr-tech-vertical-saas-companies~short-cards) | Indian restaurant software; restaurant picks who processes its payments | Over 1 lakh clients, Sep 2025[^14] | Says about 25% of Zomato and Swiggy online orders run through it[^14] | Leans on two food apps, and earns no cut of those payments |
| [Veeva](#i14-hr-tech-vertical-saas-companies~veeva) | Drug industry software, subscription | Revenue $928.0 million, quarter to 31 Jul 2026[^15] | Systems that regulators have inspected | Rivals compete for large accounts as it moves its sales software to its own platform |
| [Vyapar](#i14-hr-tech-vertical-saas-companies~khatabook-and-vyapar) | Free core billing app, paid upgrades | ₹69 crore revenue against a ₹63 crore loss, FY25[^16] | Years of merchant records | Easy to copy, and payment apps already own the QR code |

Full breakdowns: [Workday](#i14-hr-tech-vertical-saas-companies~workday), [Darwinbox](#i14-hr-tech-vertical-saas-companies~darwinbox), [Keka](#i14-hr-tech-vertical-saas-companies~keka), [ServiceNow](#i14-hr-tech-vertical-saas-companies~servicenow), [SAP](#i14-hr-tech-vertical-saas-companies~sap), [Oracle](#i14-hr-tech-vertical-saas-companies~oracle), [Toast](#i14-hr-tech-vertical-saas-companies~toast), [Veeva](#i14-hr-tech-vertical-saas-companies~veeva) and [Khatabook and Vyapar](#i14-hr-tech-vertical-saas-companies~khatabook-and-vyapar). [Short cards](#i14-hr-tech-vertical-saas-companies~short-cards) cover 8 more, including Zoho People, Rippling, Gusto and OkCredit.

## What PMs here worry about

- **Wrong pay.** Employees stop trusting the product after one wrong take-home figure. India's four Labour Codes, in force since 21 Nov 2025, cap allowances at 50% of pay. In greytHR's example of a ₹50,000 monthly cost to company (the employer's total spend on one employee), basic pay rose from ₹15,000 to ₹25,000 and, with provident fund charged on the full basic, take-home fell by about ₹1,200. An employer that caps it at the ₹15,000 wage ceiling would get a different result, and how the two rules interact is still unresolved.[^17][^18]
- **Bias in hiring tools.** In Mobley v. Workday, a US court on 22 Jun 2026 let claims over AI screening, including a disability claim and California claims, proceed to discovery (the evidence stage).[^19] A vendor can be treated as the employer's agent in screening,[^20] so you need audit logs, human review and an opt-out.
- **Seats shrinking.** Workday charges per employee, so layoffs, or agents doing people's work, can shrink what it bills. It targets about 11% subscription growth for its year to January 2028, down from about 14% now.[^21] It sells agents on credits, 1 to retrieve information and 5 to complete a task, with no published dollar price,[^5] so a finance team can't easily forecast the bill.
- **Slow rollout.** Big suites take months to set up. ServiceNow, which sells workflow software into HR and IT, spent $39 million more on delivering set-up and consulting work than it charged for it in the quarter to 30 Sep 2026.[^22]
- **Depending on someone else's platform.** If a menu or price doesn't match between Petpooja and Zomato, the bill is wrong, and the restaurant blames the billing software.
- **Making small merchants pay.** Vyapar's staff costs alone were ₹102 crore against ₹69 crore of revenue in FY25.[^16]

## Metrics that matter

For a payroll product, I'd make the north star, the one number that shows users getting value, **employees paid through the product each month**.

```diagram
type: tree
title: Driver tree for a payroll and HR product
tree: |
  Employees paid through the product each month
    Customers running payroll
      New customers and days to go live
      Churn from switching, closures and mergers
    Employees per customer
      Hiring and layoffs at customers
      Share of the customer's staff on the product
    Payroll runs completed on time
      Inputs locked by the cut-off date
      Rule changes shipped before the run
```

Suppose customer count rises but employees paid falls. Small new customers can't be the whole story, since they add to the total. Group customers by the month they joined and find which older group is shrinking or leaving. For billing software with payments, the matching number is payment volume processed per location.

Guardrails: payroll errors per 1,000 payslips, support response time, net revenue retention (what last year's customers pay this year, after upgrades and exits) and complaints about bias or audits.

## Questions you will get

Candidates reported the first eight. The one about shrinking seats comes from a handbook's practice list, and I've added the last for practice. The [questions page](#i14-hr-tech-vertical-saas-questions) has them all, with sources and a way into each.

1. **"Design a platform for gig workers."** Reported at Darwinbox, Product Manager 1, round 1.[^23] Separate buyer, user and payer, then follow one worker to the first payout.
2. **"Design an AI screening tool for resumes."** Reported at Darwinbox, Product Manager 1, round 1.[^23] The recruiter uses it but the candidate carries the risk, so I'd plan for reasons, an appeal and a human decision.
3. **"You own 10 cabs listed on Uber; which metrics go on your dashboard?"** Reported at Darwinbox, Product Manager 2, round 1.[^24] Start from profit per cab, then add the inputs that move it.
4. **"Your upgraded product adds 7 modules and costs 50 percent more. Justify it to existing clients and take it to market."** Reported in the Darwinbox section, Product Marketing Manager, round 3.[^25] Before you talk about price, split clients by the modules they use.
5. **"A payroll provider partners with Visa to launch a card. Good or bad move?"** Reported at ADP, Business Analyst 3, round 1, 2024.[^26] Say which card you're assuming, then test it against fee income and float.
6. **"What is the future of HR tech?"** Reported at ADP, Product Manager, round 2, 2023.[^27] Take a view that covers agents, pricing and rules, and say what would change your mind.
7. **"Design touch-screen devices for each table of a restaurant chain."** Reported at ThoughtSpot, Product Manager, round 1.[^28] I'd walk through the whole visit, from arrival to payment, before drawing a screen.
8. **"Defend one solution from your case submission, and tell the CEO why you want to be a PM."** Reported at Keka, Product Manager, rounds 1 and 2.[^29] Pick one solution, give its number and say what you cut.
9. **"Seats per account in your small-business tier have shrunk about 2 percent a quarter for six quarters while customer count is up."** From the practice list.[^30] New small customers pull the average down even when nobody is leaving, so separate them from old ones cutting seats.
10. **"Design an AI agent that answers leave and payroll questions for 40,000 employees."** Sort tasks by risk and by whether they can be undone, then say where a human has to stay.

## Go deeper

- [Industry primer](#i14-hr-tech-vertical-saas-primer): the money flow in full, the value chain, market figures, the rules, the last 24 months, India against global, model P&Ls (profit and loss statements) and unit economics.
- [Companies](#i14-hr-tech-vertical-saas-companies): a players table, product breakdowns and short cards.
- [Questions and drills](#i14-hr-tech-vertical-saas-questions): the full question list with sources and a way into each.
- [Voices and operators](#i14-hr-tech-vertical-saas-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
Cited: 22 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 13 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [s205.q4cdn.com](https://s205.q4cdn.com/887941133/files/content_files/ADP-1Q27-Earnings-Release.pdf)
[^2]: [investors.toasttab.com](https://investors.toasttab.com/financials/quarterly-results/default.aspx)
[^3]: [investor.workday.com](https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Second-Quarter-Financial-Results/default.aspx)
[^4]: [hrone.cloud](https://hrone.cloud/?p=52997)
[^5]: [beri.net](https://beri.net/article/workday-rising-2026-recap-ga-vs-early-adopter-autopilots-sana-agent-harness-flex-credits)
[^6]: [marketbeat.com](https://marketbeat.com/instant-alerts/automatic-data-processing-q4-earnings-call-highlights-2026-07-29/)
[^7]: [businesstoday.in](https://businesstoday.in/latest/economy/story/indias-free-upi-era-may-be-nearing-its-end-for-big-businesses-547369-2026-08-05)
[^8]: [inc42.com](https://inc42.com/features/mdr-on-upi-is-here-but-who-foots-the-bill)
[^9]: [entrackr.com](https://entrackr.com/news/darwinboxs-revenue-rises-to-rs-534-cr-in-fy25-narrows-adjusted-losses-10572733)
[^10]: [newsroom.darwinbox.com](https://newsroom.darwinbox.com/darwinbox-launches-cortex-ai-native-hcm-platform)
[^11]: [inc42.com](https://inc42.com/company/keka-hr/financials/)
[^12]: [ca.finance.yahoo.com](https://ca.finance.yahoo.com/news/toast-announces-third-quarter-2026-210500825.html)
[^13]: [webull.com](https://webull.com/news/15862269284293632)
[^14]: [restaurantindia.in](https://restaurantindia.in/news/restaurant-india-news-petpooja-raises-rs-137-crore-to-boost-ai-and-product-expansion-in)
[^15]: [ir.veeva.com](https://ir.veeva.com/news/news-details/2026/Veeva-Announces-Fiscal-2027-Second-Quarter-Results/default.aspx)
[^16]: [entrackr.com](https://entrackr.com/fintrackr/vyapar-posts-rs-63-cr-loss-in-fy25-cash-reserve-fades-93-10819211)
[^17]: [greythr.com](https://greythr.com/blog/labour-codes-2025/)
[^18]: [kredily.com](https://kredily.com/new-labour-codes/)
[^19]: [legal500.com](https://legal500.com/intelligence/united-states/employment-and-hr/recent-developments-in-mobley-v-workday-california-court-allows-key-ai-hiring-bias-claims-to-move-forward)
[^20]: [shrm.org](https://shrm.org/topics-tools/news/technology/workday-ai-lawsuit-wake-up-call-hr)
[^21]: [fortune.com](https://fortune.com/company/workday/earnings/q2-2027/)
[^22]: [sec.gov](https://sec.gov/Archives/edgar/data/1373715/000137371526000092/erq3fy26.htm)
[^23]: ISB BTC Handbook 2026, p.74
[^24]: ISB BTC Handbook 2026, p.104
[^25]: ISB BTC Handbook 2026, p.75
[^26]: ISB BTC Handbook 2026, p.123
[^27]: ISB BTC Handbook 2026, p.148
[^28]: ISB BTC Handbook 2026, p.143
[^29]: ISB BTC Handbook 2026, p.155
[^30]: ISB BTC Handbook 2026, p.184
