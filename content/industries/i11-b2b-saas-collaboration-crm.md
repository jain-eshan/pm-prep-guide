---
id: i11-b2b-saas-collaboration-crm
title: "B2B SaaS: collaboration, CRM and productivity"
section: industries
order: 12
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-10
summary: "How workplace software earns from seats, usage and outcomes, why AI agents threaten the seat, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i11-b2b-saas-collaboration-crm
tags: [industry-playbook, b2b-saas]
---

# B2B SaaS: collaboration, CRM and productivity

Workplace software has mostly been sold by the seat, so if you're talking to Zoho, Freshworks, Microsoft, Salesforce or Atlassian, be ready for what happens to that price when an AI agent does the work of several people. You may also get a usage number that doesn't match the sales number, or a renewal at risk. This 15-minute brief covers how the money moves, what's changing, what PMs here worry about and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** B2B SaaS (software that businesses rent over the internet) gives teams a shared place to work and a record of every customer. The second is called CRM (customer relationship management). Since 2025 it also sells AI agents, software that does tasks on its own. The products come in three layers: suites that bundle mail, documents and chat (Microsoft 365, Google Workspace), systems of record that hold data that is painful to move (Salesforce, Zoho, Atlassian's Jira), and point tools that do one job well (Slack, Zoom, Figma).
- **The money:** mostly a fee per seat (one user's licence) per month, with AI add-ons and metered agents on top. Microsoft earned $92.3 billion in the July to September 2026 quarter, up 19%, while paid Microsoft 365 business seats grew only 5%.[^1][^2]
- **What's changing:** if an agent does the work of several people, the customer may buy fewer seats. So vendors are testing usage and outcome prices while trying not to give up seat revenue.
- **Companies to know:** Zoho, Freshworks, Microsoft 365, Salesforce, Atlassian and Figma. Google Workspace is in the [Google ecosystem](#i07-google-ecosystem) brief. Nearby: [consumer AI](#i10-consumer-ai), [developer tools](#i12-dev-tools-cloud-security) and [data and enterprise AI](#i13-data-analytics-enterprise-ai).

For any product here, I'd first say which of the three layers it belongs to, who pays (IT, a team head or a user with a card) and whether it charges per seat, per use or per result. Then I'd bring up admins and security reviews, because every large rollout has to get past them.

## How the money flows

A lot of this software gets into a company from the bottom. One person signs up free, a team starts paying, and only then does the company buy.

```diagram
type: flow
title: From free trial to a 500-seat deal
steps:
  - Free sign-up | A designer or sales rep starts with a work email and invites two colleagues
  - Habit | The team runs weekly work in the tool and hits a paid limit
  - Team plan | A manager pays by card for 10 to 25 seats
  - Security review | IT asks for single sign-on, audit logs and where data is stored
  - Procurement | Legal and finance agree a discount, a term and a renewal price cap
  - Expand | The account adds seats or AI add-ons at renewal
```

Deals usually get stuck at the security review. A team plan without single sign-on (one company login for every app) stalls there, so many vendors build a business tier that adds it. One 2026 benchmark puts the median conversion from free to paid at 8%, and near 30% when a trial needs a card.[^3]

| Revenue line | Who pays | Example, list price or size |
|---|---|---|
| Suite seat | Company, through IT | Microsoft 365 E3, a large-company plan, is reported at $39 per user a month from 1 Jul 2026[^4] |
| AI add-on seat | Company | Microsoft Copilot, its AI assistant, had 30 million paid seats in Jul 2026, the last figure given[^1] |
| Metered agent | Company | Salesforce's Agentforce is about $0.10 per standard action, as quoted on a rival's pricing page[^5] |
| Outcome price | Company | Intercom's Fin support agent charges $0.99 per resolved conversation[^6] |
| Data platform | Company | Salesforce Data 360 had $2.4 billion of annual recurring revenue on 26 Aug 2026, including an acquired product, Informatica[^7] |
| Self-hosted licence | Large companies | Atlassian's Data Center, run on the customer's own servers, brought $391 million in the Jul to Sep 2026 quarter[^8] |

ARR (annual recurring revenue) is the yearly value of the subscriptions running now.

**With a seat the customer pays for access, with credits for what they use, and with outcome pricing only when it works.** Each step moves more risk from the buyer to the vendor. A seat is easy to budget and hard to link to value. An outcome price is the reverse, and it starts a fight over what "resolved" means.

The costs look different from a consumer app's. Software is cheap to copy, so gross margin (revenue left after the direct cost of serving it) is high, but AI pulls it down because every answer costs computing power.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Zoho](#i11-b2b-saas-collaboration-crm-companies~short-cards) | Chennai suite of many apps, private, no outside investors | ₹12,313 crore operating revenue, year to Mar 2025[^9] | Price, privacy stance, India market | Rising AI and server costs[^10] |
| [Freshworks](#i11-b2b-saas-collaboration-crm-companies~short-cards) | Chennai-born, US-listed support and IT service desk, seats plus AI usage | $245.4 million revenue, up 14%, Jul to Sep 2026[^11] | Mid-size firms, strong IT service growth | Customer support ARR grew only 4%[^11] |
| [Microsoft 365](#i11-b2b-saas-collaboration-crm-companies~microsoft-365-teams-outlook-excel-copilot) | Suite seat plus Copilot | Over 450 million paid business seats, Jan 2026[^12] | Installed base, one contract, one admin console | Seat growth slowed to 5%[^1] |
| [Salesforce](#i11-b2b-saas-collaboration-crm-companies~salesforce) (owns [Slack](#i11-b2b-saas-collaboration-crm-companies~slack)) | CRM seats, plus usage credits for agents | $11.3 billion revenue in the quarter to Jul 2026[^13]; 20% of CRM revenue in 2025[^14] | Holds the customer record and years of workflows | Acquired parts joined by bridges; share down from 23.8% in 2021 |
| [Atlassian](#i11-b2b-saas-collaboration-crm-companies~atlassian) | Jira and Confluence, moving customers to cloud | $1,772 million revenue, up 24%, Jul to Sep 2026[^15] | Work history inside tickets is hard to move | Its forecast points to slower growth[^8] |
| [Figma](#i11-b2b-saas-collaboration-crm-companies~figma) | Design canvas, seats plus AI credits | $391.4 million revenue, up 43%, Jul to Sep 2026[^16] | Teams design together in one shared file | 12% adjusted operating margin, heavy stock pay[^16] |
| [Zoom](#i11-b2b-saas-collaboration-crm-companies~zoom) | Meetings and phone, seats and online plans | $1,277 million revenue, up 4.9%, quarter to Jul 2026[^17] | Reliable video, plenty of cash | Free Teams and Meet; online churn 2.9% a month[^17] |

Full breakdowns: [Microsoft 365](#i11-b2b-saas-collaboration-crm-companies~microsoft-365-teams-outlook-excel-copilot), [Slack](#i11-b2b-saas-collaboration-crm-companies~slack), [Zoom](#i11-b2b-saas-collaboration-crm-companies~zoom), [Notion](#i11-b2b-saas-collaboration-crm-companies~notion), [Salesforce](#i11-b2b-saas-collaboration-crm-companies~salesforce), [Atlassian](#i11-b2b-saas-collaboration-crm-companies~atlassian), [Canva](#i11-b2b-saas-collaboration-crm-companies~canva), [Figma](#i11-b2b-saas-collaboration-crm-companies~figma) and [Adobe](#i11-b2b-saas-collaboration-crm-companies~adobe). [Short cards](#i11-b2b-saas-collaboration-crm-companies~short-cards) for 13 more, including Zoho, Freshworks, DevRev, HubSpot and Intercom.

Indian SaaS earns most of its money abroad, and many tools used by India teams are probably chosen in a global parent company's contract. Small Indian firms churn more and pay less than large ones. One benchmark claims micro-business retention of 75 to 85%, though it doesn't point to a primary source.[^18]

## What PMs here worry about

- **Fewer seats.** If one agent does five people's work, five seats can become one. HubSpot, a CRM for smaller firms, reported in Nov 2026 that customers were staying but spending less on upgrades.[^19]
- **Bought but unused.** Seats that nobody opens are called shelfware, and they get cut at renewal. Microsoft gave no new Copilot seat count in Oct 2026, so people outside the company are asking how many are used.[^20]
- **AI cost and bills.** HubSpot customers asked for predictable AI costs, and the company cut agent prices.[^21] Zoom's adjusted gross margin slipped to 79.1% as AI use rose.[^22]
- **Bundling.** A suite can add a good-enough copy of your tool at no extra charge. The EU made Microsoft sell its suites without Teams too, in a binding commitment from Sep 2025.[^23]
- **Integrations that leak.** In Aug 2025 attackers used stolen access tokens from a connected app to read Salesforce customer data.[^24] If you ship an integration, you're responsible for what it can touch.
- **Data rules.** India's Digital Personal Data Protection (DPDP) rules phase in up to May 2027,[^25] and Europe has its own privacy and AI laws. These affect where data is stored and what a regulated buyer, such as a bank, can switch on.

The [primer](#i11-b2b-saas-collaboration-crm-primer) goes through the rules and the last 24 months.

## Metrics that matter

The north star, the one number that shows users getting value, is **paid seats that stay active**, read next to revenue per seat.

```diagram
type: tree
title: Driver tree from active seats to recurring revenue
tree: |
  Annual recurring revenue
    Paid seats that stay active
      New accounts that reach a first team habit in 14 days
      Active seats per account, week 12 against week 1
      Seats paid for but unused in 30 days
    Revenue per seat
      Share of accounts paying for AI
      Plan mix and price
    Revenue kept from last year's customers
      Upgrades and added seats
      Downgrades and lost accounts
    Margin after AI computing cost
```

Say seats sold are up but weekly use is flat. Go to the first branch and check whether new accounts ever formed a habit, because the unused seats will show up as downgrades at renewal.

To check the money, use net revenue retention (NRR): this year's revenue from last year's customers divided by last year's. Below 100%, the base shrinks before new sales. Figma reported 131% for Jul to Sep 2026.[^26] Zoom's larger-company figure was 99% in the quarter to Jul 2026.[^17] HubSpot's 101% hides the fact that customers are buying smaller upgrades, so I'd also ask how much revenue is kept before upgrades.[^19]

Guardrails: gross margin after AI cost, payback time on sales cost, satisfaction of IT admins, security incidents, support tickets per 1,000 seats and the share of unused seats.

## Questions you will get

Four of these were reported by candidates, and I've said where. I've added the last one for practice, and the other five come from a handbook's practice list. The [questions page](#i11-b2b-saas-collaboration-crm-questions) has them all, with sources and a way into each.

1. **"You are the PM of Teams. Which one metric do you track every day, and how do you fix its blind spots?"** Reported from a PM2 round 3; it's listed under Darwinbox, though the question names Teams.[^27] Say what job Teams does, pick the metric, then say where it can mislead you.
2. **"Your AI agent does the work a seat used to do. What replaces per-seat pricing?"** From the practice list.[^28] I'd charge for a result the buyer already counts, and keep a platform fee so the bill stays predictable.
3. **"Microsoft mandates multi-factor login across Office 365. How can an identity vendor use that?"** Reported at Okta, Product Manager, round 1.[^29] The mandate covers Microsoft's apps. Ask who secures all the others.
4. **"Should BrowserStack chase or ignore a Chrome-built Jira plug-in?"** Reported at BrowserStack, round 1.[^30] Your options are to compete, partner or ignore it. Score each on cost and on what you do that a platform owner won't.
5. **"Weekly active seats at your largest account fell 20% in two weeks with no release. Renewal is in 60 days."** From the practice list.[^31] Check that the drop is real, then split it into licensed, activated and weekly use.
6. **"Seats sold are up 20% but weekly use is flat. Which number is lying?"** From the practice list.[^32] Go step by step from seats sold to assigned to activated to active.
7. **"You launch an AI feature to enterprise customers who fear sharing sensitive data. Build the go-to-market plan."** From the practice list.[^33] Show customers exactly where their data stops, and prove it with one willing segment first.
8. **"Freshworks self-serve signups are up 30%. What tells you these accounts will churn?"** From the practice list.[^34] Compare this group with earlier ones at 30 and 90 days on real use.
9. **"What is B2B SaaS, which metrics judge it, and why B2B over a consumer product?"** Reported from a B2B SaaS round 2, and at Salesforce, round 1.[^35][^36] Explain that the buyer and the user are different people, then take the path from trial to renewal, with one number for each.
10. **"Size the yearly revenue pool for a CRM sold to Indian small businesses."** Start from the number of businesses, narrow to those likely to pay, and say that each input is an assumption.

## Go deeper

- [Industry primer](#i11-b2b-saas-collaboration-crm-primer): the money flow in full, value chain, market shares, rules, the last 24 months, India against global and model P&Ls (profit and loss statements).
- [Companies](#i11-b2b-saas-collaboration-crm-companies): a players table, full breakdowns of nine products and short cards on the rest.
- [Questions and drills](#i11-b2b-saas-collaboration-crm-questions): the full question bank with sources, a way into each, and timed drills.
- [Voices and operators](#i11-b2b-saas-collaboration-crm-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
Cited: 26 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 10 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [licenseq.com](https://licenseq.com/microsoft-fy27-q1-results-explained/)
[^2]: [microsoft.com](https://microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1)
[^3]: [digitalapplied.com](https://digitalapplied.com/blog/saas-marketing-statistics-2026-data-points-trends)
[^4]: [microsoft.com](https://microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates)
[^5]: [intercom.com](https://intercom.com/learning-center/ai-customer-service-agent-pricing-comparison)
[^6]: [fin.ai](https://fin.ai/learn/ai-agent-pricing-comparison)
[^7]: [s205.q4cdn.com](https://s205.q4cdn.com/626266368/files/doc_financials/2027/q2/CRM-Q2-FY27-Quarterly-Investor-Deck.pdf)
[^8]: [mlq.ai](https://mlq.ai/news/atlassian-q1-revenue-rises-24-to-177-billion-shares-slide-as-it-guides-subscription-arr-growth-to-185/)
[^9]: [entrackr.com](https://entrackr.com/fintrackr/zoho-reports-rs-12313-cr-revenue-and-rs-3191-cr-profit-in-fy25-11701761)
[^10]: [fortuneindia.com](https://fortuneindia.com/technology/zoho-wont-offer-pay-hikes-this-year-sridhar-vembu-flags-rising-ai-costs-seeks-to-avoid-mass-layoffs/164439)
[^11]: [ir.freshworks.com](https://ir.freshworks.com/news/news-details/2026/Freshworks-Reports-Record-Third-Quarter-2026-Results/default.aspx)
[^12]: [office365itpros.com](https://office365itpros.com/2026/01/30/microsoft-fy26-q2-results)
[^13]: [investor.salesforce.com](https://investor.salesforce.com/news/news-details/2026/Salesforce-Delivers-Record-Second-Quarter-Fiscal-2027-Results/default.aspx)
[^14]: [salesforce.com](https://salesforce.com/news/stories/idc-crm-market-share-ranking-2026/)
[^15]: [businesswire.com](https://businesswire.com/news/home/20261105890344/en/Atlassian-Announces-First-Quarter-Fiscal-Year-2027-Results)
[^16]: [investor.figma.com](https://investor.figma.com/news-events/news/news-details/2026/Figma-Announces-Third-Quarter-2026-Financial-Results/default.aspx)
[^17]: [investors.zoom.us](https://investors.zoom.us/node/14596/pdf)
[^18]: [firstunicornstartup.com](https://firstunicornstartup.com/learn/sectors/indian-saas-benchmarks-2026)
[^19]: [tradingkey.com](https://tradingkey.com/news/transcripts/262277357-)
[^20]: [uctoday.com](https://uctoday.com/microsoft-q1-copilot-usage-jumps-seat-count-goes-missing)
[^21]: [investing.com](https://investing.com/news/transcripts/earnings-call-transcript-hubspot-beats-q2-2026-eps-shares-sink-21-after-hours-93CH-4839534)
[^22]: [tradingview.com](https://tradingview.com/news/marketbeat:8c18edf91094b:0-zoom-communications-q2-earnings-call-highlights/)
[^23]: [loyensloeff.com](https://loyensloeff.com/insights/news--events/news/microsofts-commitments-on-its-teams-platform-accepted-by-european-commission/)
[^24]: [cloud.google.com](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift)
[^25]: [dlapiperdataprotection.com](https://dlapiperdataprotection.com/?t=law&c=IN)
[^26]: [marketchameleon.com](https://marketchameleon.com/articles/b/2026/11/5/fig-q3-2026-results-raised-guidance-131-net-dollar-retention)
[^27]: ISB BTC Handbook 2026, p.105
[^28]: ISB BTC Handbook 2026, p.186
[^29]: ISB BTC Handbook 2026, p.98
[^30]: ISB BTC Handbook 2026, p.122
[^31]: ISB BTC Handbook 2026, p.183
[^32]: ISB BTC Handbook 2026, p.184
[^33]: ISB BTC Handbook 2026, p.180
[^34]: ISB BTC Handbook 2026, p.182
[^35]: ISB BTC Handbook 2026, p.73
[^36]: ISB BTC Handbook 2026, p.113
