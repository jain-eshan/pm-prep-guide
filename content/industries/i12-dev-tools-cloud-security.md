---
id: i12-dev-tools-cloud-security
title: "Dev tools, cloud and security"
section: industries
order: 13
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-11
summary: "How cloud, developer tools and security make money, why AI is moving prices from seats to usage, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i12-dev-tools-cloud-security
tags: [industry-playbook, developer-tools-and-cloud]
---

# Dev tools, cloud and security

In cloud, developer tools and security, the person using the product often isn't the one who signs for it. You'll get questions from both sides: why IT admins can't find an integration, and whether a coding assistant should charge by the seat when its AI costs more than the seat. It takes about 15 minutes to read this brief, which covers how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** let a company run software without owning the machines, the build pipeline or the defences. Cloud rents computers and storage, developer tools turn ideas into running code, and security products watch and block.
- **The money:** companies commit to cloud spend for a discount, developers and teams pay per seat (per user), and more of it is metered by use. AWS (Amazon Web Services) sold $46.0 billion in the July to September 2026 quarter at a 38.7% operating margin (calculated).[^1]
- **What's changing:** it isn't settled who gets paid for AI work. It could be the cloud that hosts the model, the tool that writes the code, or the lab that makes the model.
- **Companies to know:** BrowserStack and Postman from India's developer tools; AWS, Microsoft Azure and Google Cloud; GitHub Copilot, Cursor and Datadog. Related briefs: [B2B SaaS](#i11-b2b-saas-collaboration-crm) (software sold to businesses), [data and enterprise AI](#i13-data-analytics-enterprise-ai), [ad tech](#i15-adtech-martech) and [payments and UPI](#i01-payments-upi), where Razorpay and PhonePe are cloud buyers.

Before I talked about any feature, I'd name the meter, which is the unit the customer pays by. It may be a spend commitment, a seat, a token (a chunk of text a model reads or writes), a host (one monitored server) or an event. After that I'd say who signs, because a chief information officer (CIO), an engineering head, a chief information security officer (CISO) and a developer with a card all buy differently.

## How the money flows

A cloud bill often starts as a promise. The customer signs to spend a set sum over a set term, gets a lower rate, and then uses it up. Microsoft calls this a Microsoft Azure Consumption Commitment (MACC). Eligible software bought on its marketplace (the cloud's own app store for business software) counts toward it, so software vendors want to be listed there.[^2]

```diagram
type: flow
title: Who pays whom in cloud and security
steps:
  - Customer commits | Signs a spend commitment and gets a discount for it
  - Cloud bills usage | Compute, storage, AI chips and model calls are metered against the commitment
  - Marketplace routes software | Vendors sell through the cloud, pay a fee, and the spend counts for the buyer
  - Tool and security firms pay for capacity | They pay the clouds, and now model makers, to run their products
  - Clouds pay suppliers | Money goes into chips, buildings and power
```

| Revenue line | Who pays | What the record shows |
|---|---|---|
| Cloud usage | Companies, often on commitments | Quarter to September 2026: AWS $46.0 billion, up 39%; Azure $33.2 billion, up 48%; Google Cloud $30.7 billion, up 103% and including its Workspace office apps[^1][^3][^4] |
| AI coding seats | Developers and teams | GitHub Copilot: Pro $10, Business $19, Enterprise $39 a month, with usage credits since 1 June 2026[^5] |
| Observability (tools that show what running software is doing) | Engineering teams | Datadog: $1.20 billion in the quarter to September 2026, up 35%[^6] |
| Security subscriptions | CISOs | CrowdStrike: $5.84 billion of annual recurring revenue (ARR, the yearly value of running subscriptions), up 25%, reported August 2026[^7] |
| Marketplace fee | Software vendors | AWS takes 3% on public software listings, and 3%, 2% or 1.5% on private deals by size (January 2024); Microsoft takes a flat 3% (July 2026)[^8][^9] |

**A flat seat is easy to sell, but an AI agent (software that carries out a task on its own) can run for hours and cost more than the seat earns.** Charging by use keeps price in line with cost, though it can give the buyer a surprise bill.

In a case, I'd write margin per seat as seat price plus overage (extra usage billed) minus inference cost (the cost of running the model). As an invented example, a $19 seat that costs $25 to serve loses $6 a month. A good design is often a seat with included credits, a budget cap the admin controls and a clear overage rate.

The cash goes into capex (spending on long-lived things such as chips and buildings). In late October 2026 Amazon expected about $220 billion for 2026, and Alphabet, Google's parent, guided $195 to 205 billion.[^1][^10] Microsoft trimmed its 2026 outlook to about $170 billion from $175 billion.[^11][^12]

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [BrowserStack](#i12-dev-tools-cloud-security-companies~browserstack) | Rents real browsers and phones for testing, priced by parallel sessions | Over 50,000 teams, January 2026[^13] | 30,000+ real devices and browsers, July 2026[^14] | AI testing may move inside coding tools |
| [Postman](#i12-dev-tools-cloud-security-companies~postman) | Per-seat tiers for building and testing APIs (the doors through which programs talk) | Claims 40 million developers, March 2026[^15] | Large developer base | Its free tier overlaps free rivals such as Bruno |
| [AWS](#i12-dev-tools-cloud-security-companies~aws) | Cloud, paid by use and commitment | $46.0 billion in the quarter to September 2026[^1] | Breadth of services, scale, own chips | Many customers depend on us-east-1, one cluster of its data centres in the US |
| [Azure](#i12-dev-tools-cloud-security-companies~azure) | Cloud plus enterprise agreements | $33.2 billion in the quarter to September 2026[^3] | Sells beside Microsoft 365 and GitHub | Short of capacity |
| [Google Cloud](#i12-dev-tools-cloud-security-companies~google-cloud) | Cloud, AI chips and office apps | $30.7 billion; signed, unbilled spend (backlog) of $561 billion, quarter to September 2026[^10] | Gemini models, its own AI chips (TPUs), data tools | Narrower enterprise sales reach; backlog converts over years |
| [GitHub Copilot](#i12-dev-tools-cloud-security-companies~github-and-copilot) | Seat plus usage credits | Over 4.7 million paid subscribers, December 2025[^16] | GitHub already holds the code and the review step | Agent use costs more to serve than flat plans allow |
| [Cursor](#i12-dev-tools-cloud-security-companies~cursor) | AI code editor, seat plus usage; bought by SpaceX in August 2026[^17] | $2 billion annualised revenue, February 2026[^18]; above $4 billion by early June, a press estimate[^19] | Fast product loop, developer pull | Buys models from Anthropic and OpenAI, who sell rival agents |
| [Datadog](#i12-dev-tools-cloud-security-companies~datadog) | Priced by host, log and event | About 4,860 customers paying over $100,000 a year, September 2026[^6] | Error records, request tracking and security in one place | Bill shock |
| [Okta](#i12-dev-tools-cloud-security-companies~short-cards) | Sign-in and access control for companies, priced per user | $805 million revenue, quarter to 31 July 2026[^20] | Works across clouds | Microsoft bundles a rival, Entra, into Microsoft 365 |

Full breakdowns: [AWS](#i12-dev-tools-cloud-security-companies~aws), [Azure](#i12-dev-tools-cloud-security-companies~azure), [Google Cloud](#i12-dev-tools-cloud-security-companies~google-cloud), [GitHub and Copilot](#i12-dev-tools-cloud-security-companies~github-and-copilot), [Cursor](#i12-dev-tools-cloud-security-companies~cursor), [Postman](#i12-dev-tools-cloud-security-companies~postman), [BrowserStack](#i12-dev-tools-cloud-security-companies~browserstack), [Datadog](#i12-dev-tools-cloud-security-companies~datadog) and [Twilio](#i12-dev-tools-cloud-security-companies~twilio). [Short cards](#i12-dev-tools-cloud-security-companies~short-cards) for 11 more.

In the July to September 2026 quarter, world spending on cloud infrastructure was about $167.7 billion, and Amazon held 26%, Microsoft 19% and Google 16%, per Synergy Research.[^21][^22]

## What PMs here worry about

- **Cost per user.** GitHub moved Copilot to credits billed by tokens on 1 June 2026.[^23] Cursor cut its yearly Teams seat price and added a $120 premium tier with five times the usage.[^24] In July 2026 Cursor also launched a ₹649 a month plan for India, without the OpenAI and Anthropic top models.[^25]
- **One failure, many customers.** A fault in AWS's address system (DNS) took its us-east-1 region down for about 14 and a half hours on 19 to 20 October 2025.[^26] Nine days later a bad configuration change hit Azure for about 8 hours.[^27]
- **Stolen keys and poisoned code.** On 19 May 2026 attackers used stolen tokens (here, login keys) to publish 639 bad versions of 323 npm packages (shared JavaScript code) in about an hour.[^28] Every integration you ship gives an attacker another way in.
- **Trust in generated code.** In a July 2025 survey 46% of developers distrusted the accuracy of AI output; in India 56% trusted it.[^29] A 2025 trial by METR, a research group, found experienced developers 19% slower with AI, and its 2026 follow-up pointed to a speed-up, but METR called that data unreliable.[^30]
- **The clock after a breach.** CERT-In, India's cyber incident agency, expects a report within six hours.[^31] The Digital Personal Data Protection (DPDP) Rules add a detailed report within 72 hours, with core duties due about mid-2027 as notified.[^32]
- **Switching rules.** The EU Data Act bans charges for switching cloud from 12 January 2027.[^33] After that, what keeps a customer is more about data, identity and committed spend.

## Metrics that matter

For a developer tool, I'd use **weekly active developers who complete a task with the tool** as the north star, the one number that shows users getting value.

```diagram
type: tree
title: Driver tree for an AI coding tool
tree: |
  Weekly developers who complete a task
    Activated developers
      Seats switched on
      Time to first accepted suggestion
    Tasks per developer
      Agent tasks per week
      Share of suggestions accepted
    Work that survives
      Defect rate in accepted code
      Review time on each pull request (a change sent for review)
```

If accepted suggestions rise but releases don't, go down the "work that survives" branch and check whether defects and review queues have grown.

Guardrails: inference cost per task, incidents and leaked secrets, rate-limit complaints (users blocked by usage caps) and surprise-bill tickets. For cloud, watch availability and how much backlog turns into revenue. For security, watch false alarms, time to detect and outages your own product causes.

## Questions you will get

The first seven were reported by candidates, the next two come from a handbook's practice list, and the pricing one at the end is mine, for practice. The [questions page](#i12-dev-tools-cloud-security-questions) has them all, with sources and a way into each.

1. **"IT admins cannot discover integrations on the Okta Integration Network, so usage is low. Fix it."** Reported at Okta, Product Manager, round 1.[^34] You've been told it's discovery, but check. Walk through search, browse, trust, install and first use, and find the step that breaks.
2. **"IT admins drown in suspicious-login notifications. Design the fix, then verify and rank it."** Reported at Okta, Product Manager, round 3.[^35] Ask how many alerts there are and how many matter. You'll also need a number that proves you didn't hide a real attack.
3. **"Microsoft makes multi-factor sign-in (MFA) mandatory on Office 365. How can an identity vendor use that?"** Reported at Okta, Product Manager, round 1.[^36] Find what the mandate leaves uncovered, such as a company's other apps.
4. **"A new API vulnerability appears in the middle of a big sale. What do you do?"** Reported at Okta, Product Manager, round 2 (engineering manager).[^34] Find out whether it's being exploited and what is exposed, and contain it. Then decide with the business owner whether to keep selling.
5. **"Improve the market share of Microsoft Authenticator."** Reported at Microsoft, Product Manager, round 1, a live 45-minute case.[^37] I'd settle which share we mean, such as company users, then pick one pain.
6. **"Google Chrome ships a Jira plug-in like yours. Should BrowserStack chase it?"** Reported at BrowserStack, Associate Product Manager, round 1.[^38] Start from the company's vision, and ask whether Chrome has built a feature or a platform.
7. **"Pitch a BrowserStack product to a client, then keep an existing customer from switching."** Reported at BrowserStack, Senior Associate Product Strategy, round 2.[^39] Tie the pitch to whatever hurts when the client ships a release. For the second half, name the warning signs of churn.
8. **"Errors from customer integrations on your API tripled overnight while your uptime is flat."** From the practice list.[^40] Split errors by customer, version and error type. The fault may be somewhere your dashboard doesn't look.
9. **"You add an AI feature with real, variable cost. Bundle it or price it separately?"** From the practice list.[^41] Estimate the cost per task and how use spreads across accounts before you take a side.
10. **"Agent sessions cost more than the seat. How should a coding assistant price them?"** I'd price the thing that drives the cost, and give the admin a cap.

## Go deeper

- [Industry primer](#i12-dev-tools-cloud-security-primer): the money flow in full, the value chain, market shares, India against global, the rules, the last 24 months and model unit profit and loss.
- [Companies](#i12-dev-tools-cloud-security-companies): a players table, full breakdowns of nine products and short cards on the others.
- [Questions and drills](#i12-dev-tools-cloud-security-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i12-dev-tools-cloud-security-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 33 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 11 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [aboutamazon.com](https://aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report)
[^2]: [learn.microsoft.com](https://learn.microsoft.com/marketplace/azure-consumption-commitment-benefit)
[^3]: [microsoft.com](https://microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)
[^4]: [9to5google.com](https://9to5google.com/2026/10/28/alphabet-q3-2)
[^5]: [github.blog](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/)
[^6]: [sec.gov](https://sec.gov/Archives/edgar/data/0001561550/000162828026069792/ex-991x20260930x8k.htm)
[^7]: [ir.crowdstrike.com](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-second-quarter-fiscal-year-2027-financial)
[^8]: [aws.amazon.com](https://aws.amazon.com/about-aws/whats-new/2024/01/aws-marketplace-simplified-reduced-listing-fees)
[^9]: [cloudmagazin.com](https://cloudmagazin.com/en/2026/07/17/cloud-marketplace-when-partners-lose-out-on-margins/)
[^10]: [letsdatascience.com](https://letsdatascience.com/blog/google-cloud-doubled-alphabet-burned-9-billion-cash)
[^11]: [businessinsider.com](https://businessinsider.com/microsoft-trims-ai-spending-plans-to-170b-as-azure-revenue-surges-2026-10)
[^12]: [fool.com](https://fool.com/earnings/call-transcripts/2026/10/29/microsoft-msft-q1-2027-earnings-call-transcript/)
[^13]: [browserstack.com](https://browserstack.com/press/browserstack-announces-125-million-esop-and-share-buyback-program-creating-wealth-for-over-500-employees)
[^14]: [browserstack.com](https://browserstack.com/press/browserstack-launches-test-companion-agentic-ai-that-brings-complete-test-automation-into-the-ide)
[^15]: [businesswire.com](https://businesswire.com/news/home/20260302523854/en/Postman-Unveils-a-New-Era-for-AI-Native-API-Development)
[^16]: [microsoft.com](https://microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2)
[^17]: [thenextweb.com](https://thenextweb.com/news/spacex-cursor-acquisition-completed-gpu-fleet)
[^18]: [thenextweb.com](https://thenextweb.com/news/cursor-anysphere-2-billion-funding-50-billion-valuation-ai-coding)
[^19]: [dealroom.co](https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue)
[^20]: [sec.gov](https://sec.gov/Archives/edgar/data/0001660134/000166013426000068/okta-7312026_ex991.htm)
[^21]: [techinsights.com](https://techinsights.com/node/61958)
[^22]: [datacenterknowledge.com](https://datacenterknowledge.com/cloud/cloud-revenue-hits-168b-as-ai-capacity-expands)
[^23]: [thenewstack.io](https://thenewstack.io/github-copilot-usage-billing/)
[^24]: [thenewstack.io](https://thenewstack.io/cursor-pricing-token-billing/)
[^25]: [techcrunch.com](https://techcrunch.com/2026/07/27/cursor-makes-its-biggest-india-push-yet-ahead-of-spacex-acquisition-with-localized-pricing)
[^26]: [aws.amazon.com](https://aws.amazon.com/message/101925/)
[^27]: [thousandeyes.com](https://thousandeyes.com/blog/microsoft-azure-front-door-outage-analysis-october-29-2025)
[^28]: [techradar.com](https://techradar.com/pro/security/mini-shai-halud-hackers-publish-over-600-compromised-npm-packages-developers-warned-to-be-on-their-guard)
[^29]: [stackoverflow.co](https://stackoverflow.co/company/press/archive/stack-overflow-2025-developer-survey/)
[^30]: [metr.org](https://metr.org/blog/2026-02-24-uplift-update/)
[^31]: [darkreading.com](https://darkreading.com/cyberattacks-data-breaches/new-regulations-give-indian-orgs-6-hours-to-report-cyber-incidents)
[^32]: [india-briefing.com](https://india-briefing.com/news/dpdp-rules-2025-india-data-protection-law-compliance-40769.html)
[^33]: [gtlaw.com](https://gtlaw.com/en/insights/2026/7/eu-digital-omnibus-package-proposes-amendments-to-data-act)
[^34]: ISB BTC Handbook 2026, p.90
[^35]: ISB BTC Handbook 2026, p.97
[^36]: ISB BTC Handbook 2026, p.98
[^37]: ISB BTC Handbook 2026, p.100
[^38]: ISB BTC Handbook 2026, p.122
[^39]: ISB BTC Handbook 2026, p.73
[^40]: ISB BTC Handbook 2026, p.183
[^41]: ISB BTC Handbook 2026, p.185
