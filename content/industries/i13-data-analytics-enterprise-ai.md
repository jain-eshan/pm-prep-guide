---
id: i13-data-analytics-enterprise-ai
title: "Data, analytics and enterprise AI"
section: industries
order: 14
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-12
summary: "How data and AI companies charge by usage, why trust in answers and bill shock decide deals, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i13-data-analytics-enterprise-ai
tags: [industry-playbook, data-and-enterprise-ai]
---

# Data, analytics and enterprise AI

Imagine two dashboards at the same company showing different sales for the same day. People stop trusting the data after something like that, and it gets harder when an AI tool gives the wrong number and sounds sure of it. If you're talking to a data platform, analytics or enterprise AI company, expect questions about that, and about how to price and roll out AI for businesses. You'll need about 15 minutes for this brief. It covers how the money moves, who pays, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** turn a company's scattered records into decisions, and now into actions taken by agents (software that takes steps on its own). Data platforms store and query the data, analytics tools explain it, search and agent products find things and act on them, and model makers rent out the AI underneath. The buyer is usually a chief information, data or finance officer, or a head of product. The user is an engineer, an analyst, a business user or an agent.
- **The money:** most of it is metered, billed by how much you use. Snowflake, a data warehouse company, had $1.49B of product revenue in the quarter to 31 July 2026, up 37%.[^1] That leaves out its next quarter, due in late November 2026. Databricks, its closest rival, says it passed a $7B run-rate (recent revenue stretched to a full year) by August 2026.[^2]
- **What's changing:** everyone wants to earn from AI work, but running it cuts margins and the bills surprise buyers. Enterprise AI spend reached 4.7 times the 2025 level on average, against a plan of 1.9 times, in a survey by the investment firm Menlo Ventures.[^3]
- **Companies to know:** Snowflake, Databricks, ThoughtSpot, Amplitude, Palantir, Glean and the model platforms. Cloud providers are in the [developer tools](#i12-dev-tools-cloud-security) brief, chat apps for the public in [consumer AI](#i10-consumer-ai), office suites in [B2B SaaS](#i11-b2b-saas-collaboration-crm) and customer data tools in [ad tech](#i15-adtech-martech).

What I'd want an interviewer to hear is that customers find it hard to leave the place where their data and metric definitions live, while dashboards and model connections are easier to swap. I'd also say that with metered pricing you need spend caps and cost previews before you give an agent freedom, and that one wrong number in front of a leader loses trust.

## How the money flows

An account billed by usage starts small and grows as the customer puts more work on it, and the bill grows the same way.

```diagram
type: flow
title: How a usage-billed data account grows
steps:
  - Land | One team loads one job, such as finance reporting, and pays for credits, the unit of computing time
  - Share | Other teams query the same data, so use spreads
  - Add AI | Teams run AI functions and agents on the same data
  - Commit | The customer prepays for more capacity at a discount
  - Overrun | Use runs past the plan and finance asks for controls
  - Expand | Controls ship, trust returns and the next job moves in
```

| Revenue line | Who pays | What the sources show |
|---|---|---|
| Compute and storage credits | Data teams; finance signs | Snowflake: $1.49B product revenue, quarter to 31 Jul 2026[^1] |
| Usage on a combined data and AI platform | Data and machine learning teams | Databricks: run-rate above $7B, company figure, Aug 2026[^2] |
| Tokens (chunks of text a model reads or writes) | Developers and product teams | Claude Opus 5.5 at $4 per million tokens in and $20 out, Sep 2026[^3] |
| Events (tracked user actions) | Product and growth teams | Amplitude: $431M ARR (annual recurring revenue), 30 Sep 2026[^4] |
| Seats (named users) | Business departments | ThoughtSpot Pro: from $50 per user per month with 25 AI queries each, Nov 2026[^5] |
| Large platform contracts | Governments and big firms | Palantir: $2.31B revenue, July to September 2026[^6] |
| Services | Enterprises | Fractal, an Indian AI services firm: ₹956.5 crore revenue, July to September 2026[^7] |

**The meter that grows the vendor's revenue is the same one that shocks the customer's finance team.** Keep that in mind for any pricing question here.

A warehouse bill is mainly credits used times the price per credit, plus storage.[^8] Gross margin (what is left after the direct cost of serving) looks healthy, but selling and building are expensive. Out of each $100 of product revenue, Snowflake keeps about $69.50 as gross profit and still loses money under standard US accounting (calculated).[^8] AI adds cost: Snowflake guided its product gross margin, on its own adjusted measure, down to about 74% for the year.[^9]

India is mainly a buyer and a source of talent here. It has 2,117 global capability centres (GCCs, the offices foreign firms run in India for their own work), and more than 1,200 have embedded AI and machine learning.[^10] A GCC often buys these platforms for its parent company, so an Indian user may be working under a contract signed abroad.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Snowflake](#i13-data-analytics-enterprise-ai-companies~snowflake) | Data warehouse billed by use | $1.49B product revenue, quarter to Jul 2026[^1] | 828 customers above $1M a year and 126% net revenue retention[^1] | Surprise bills, and open data formats that make leaving easier |
| [Databricks](#i13-data-analytics-enterprise-ai-companies~databricks) | One usage bill for data, AI and databases (private) | Run-rate above $7B, Aug 2026[^2] | One permission system across data and AI | Cost is hard to forecast |
| [ThoughtSpot](#i13-data-analytics-enterprise-ai-companies~thoughtspot) | Ask data questions in plain language | Revenue not disclosed; used by 40% of the 25 largest US companies (the Fortune 25), Oct 2025[^11] | Mature layer of metric definitions | Power BI, Looker and Databricks also answer plain-language questions |
| [Amplitude](#i13-data-analytics-enterprise-ai-companies~mixpanel-and-amplitude) | Product analytics: where users drop off (rival Mixpanel is private) | $431M ARR, Sep 2026[^4] | Saved charts and habits teams will not rebuild | AI cost is cutting margin[^12] |
| [Palantir](#i13-data-analytics-enterprise-ai-companies~palantir) | Platform that connects data to real operations | $2.31B revenue, quarter to Sep 2026, up 96%[^6] | Hard to remove once it runs daily work | New contract value up only 6%, far behind revenue[^13] |
| [Glean](#i13-data-analytics-enterprise-ai-companies~glean) | Search and agents across work apps | About $300M ARR, May 2026, partly usage stretched to a year[^14] | Shows each user only what they may already see | Office suites can bundle the same thing |
| [Model platforms](#i13-data-analytics-enterprise-ai-companies~enterprise-llm-platforms-openai-anthropic-bedrock-azure-openai) | Rent AI models by the token, direct or through Amazon, Microsoft or Google | Share of business spend on model access: Anthropic 55%, OpenAI 31%, Google 9%, Sep 2026 (Menlo estimate)[^3] | Model quality and existing cloud contracts | Switching models is often a small code change |

Full breakdowns: [Snowflake](#i13-data-analytics-enterprise-ai-companies~snowflake), [Databricks](#i13-data-analytics-enterprise-ai-companies~databricks), [ThoughtSpot](#i13-data-analytics-enterprise-ai-companies~thoughtspot), [Mixpanel and Amplitude](#i13-data-analytics-enterprise-ai-companies~mixpanel-and-amplitude), [Palantir](#i13-data-analytics-enterprise-ai-companies~palantir), [Glean](#i13-data-analytics-enterprise-ai-companies~glean) and [Enterprise LLM platforms](#i13-data-analytics-enterprise-ai-companies~enterprise-llm-platforms-openai-anthropic-bedroc). [Short cards](#i13-data-analytics-enterprise-ai-companies~short-cards) for 6 more.

Menlo is an investor in Anthropic, so say "Menlo's estimate" when you quote that share. The [short cards](#i13-data-analytics-enterprise-ai-companies~short-cards) cover Scale AI, Fractal, Tableau and Power BI, dbt, Hugging Face and Sarvam, an Indian model maker.

## What PMs here worry about

- **Wrong answers said with confidence.** A chat tool that writes database queries can use the wrong definition of a metric. In an invented practice case, it says on-time delivery was 91% while the company's own system says 86%, and the planner stops asking.
- **Bill shock.** The average business spent 4.7 times its 2025 level on AI against a 1.9 times plan, while the middle (median) business spent 2.2 times against 1.8 times.[^3] That gap suggests a few heavy agent users drive the overrun.
- **Pilots that stall.** A preliminary report from NANDA, a research project at MIT, said 95% of organisations saw no measurable return, though from a self-reported sample.[^15] Menlo found 47% of AI deals reach production against 25% for ordinary software.[^16] The two measure different things, so say which one you mean when you quote it.
- **Breaches through logins.** In 2024, attackers used stolen passwords on Snowflake customer accounts without a second login check, and about 165 organisations were notified as potentially exposed. Snowflake's own systems were not breached.[^17]
- **AI cost against price.** Amplitude's adjusted gross margin fell from 75.9% in the September 2025 quarter to 69.6% in the September 2026 quarter.[^12]
- **India's privacy law.** Under the Digital Personal Data Protection (DPDP) Rules, provisions for consent managers (registered services that handle a person's consent) apply from 13 November 2026 and the main duties from 13 May 2027.[^18] That means building consent, breach reporting and data handling into the product.

## Metrics that matter

For an enterprise AI product, the north star, the one number that shows users getting value, is **tasks completed correctly per active user per week**.

```diagram
type: tree
title: Driver tree for an enterprise AI product
tree: |
  Tasks completed correctly per active user per week
    Adoption
      Weekly active users over paid seats
      Share of users with a data source connected
    Quality
      Accuracy on a fixed test set of questions with known answers
      Share of tasks handed to a human
    Cost
      Cost per completed task
      Share of requests sent to cheaper models
```

If weekly users rise but correct tasks per user stay flat, I'd check whether new users have a data source connected and whether test-set accuracy dropped before building anything new.

Guardrails: data shown to someone without permission, wrong-answer reports, surprise-bill tickets and gross margin after model costs.

For the business as a whole, look at net revenue retention: what last year's customers pay this year as a share of what they paid then. Snowflake reports 126% (July 2026)[^1] and Palantir 165% (September 2026 quarter).[^6] Above 100% means existing customers are spending more.

## Questions you will get

Six of these were reported by candidates, for the roles shown. Three are handbook practice prompts, and I've added the one about two dashboards. The [questions page](#i13-data-analytics-enterprise-ai-questions) has them all, with sources and a way into each.

1. **"Design a dashboard for the Swiggy CEO."** Reported at Media.net, Product Manager, round 1.[^19] Start with the decisions the CEO makes. The north star, inputs and guardrails should follow from those.
2. **"Fewer first-time users are coming back to Swiggy; find the cause."** Reported at Navi, Associate Manager Analytics, round 2.[^20] Rule out a tracking or definition change, then compare groups of users by when they joined.
3. **"Design a dashboard for Walmart store managers to monitor the store, with AI features."** Reported at Microsoft, Product Manager, round 4.[^21] I'd take one manager and one moment in the day, and decide what action AI should propose then.
4. **"What is your favourite data product, what is a data product, and is Flipkart one?"** Reported at Mastercard, Product Manager, round 3.[^22] Set a short test before you answer: who owns it, who uses it and what quality it promises.
5. **"Design a product to engage children, and say who the buyer is and who the user is."** Reported at ThoughtSpot, Product Manager, round 1.[^23] They've given you the hint, so map the buyer, the user and the payer before any feature.
6. **"A US trading analytics company wants to enter India. Decide what to sell, design it and plan the go-to-market."** Reported for a Product Manager role, round 3, probably at Razorpay going by where it appears in the handbook.[^24] Choose a local customer and job before you reuse the US product.
7. **"Most pilot customers of an enterprise AI product have not moved to full deployment. Diagnose it and plan the fix."** A handbook practice prompt.[^25] Sort what's blocking them into owner, data, accuracy, cost and security.
8. **"Your AI agent now does the work a seat used to do, so per-seat pricing punishes your own success. How do you reprice?"** A handbook practice prompt.[^26] Head count no longer tracks your cost or what the customer values, so find what does.
9. **"An AI copilot shows a rising suggestion-acceptance rate. How do you tell value from compliance with a mandate?"** A handbook practice prompt.[^27] Check whether people keep the output they accepted, and whether their outcomes differ from those of people without the tool.
10. **"Two dashboards at a company like Flipkart show different sales value for the same day."** Compare definitions, data freshness and sources before you suspect the business.

## Go deeper

- [Industry primer](#i13-data-analytics-enterprise-ai-primer): the value chain, how an agent gets from pilot to production, market figures, the rules, the last 24 months, India against global and four model P&Ls.
- [Companies](#i13-data-analytics-enterprise-ai-companies): a players table, full breakdowns of the main companies and short cards on the others.
- [Questions and drills](#i13-data-analytics-enterprise-ai-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i13-data-analytics-enterprise-ai-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 18 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 12 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [sec.gov](https://sec.gov/Archives/edgar/data/1640147/000164014726000033/fy2027q2earnings.htm)
[^2]: [databricks.com](https://databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales)
[^3]: [menlovc.com](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
[^4]: [amplitude.com](https://amplitude.com/press/third-quarter-2026-financial-results)
[^5]: [thoughtspot.com](https://thoughtspot.com/pricing)
[^6]: [investors.palantir.com](https://investors.palantir.com/files/Palantir%20-%20Q3%202026%20Business%20Update.pdf)
[^7]: [inc42.com](https://inc42.com/buzz/fractal-q2-profit-zooms-139-yoy-to-%E2%82%B979-cr-revenue-at-%E2%82%B9957-cr/)
[^8]: [investors.snowflake.com](https://investors.snowflake.com/financials/quarterly-results/default.aspx)
[^9]: [saastr.com](https://saastr.com/5-interesting-learnings-from-snowflake-at-6-billion-in-revenue-37-growth-and-accelerating-126-nrr-and-a-gross-margin-guided-down-to-pay-for-ai)
[^10]: [yourstory.com](https://yourstory.com/enterprise-story/2026/05/gccs-number-touch-2117-in-india-revenue-just-short-of-100-billion)
[^11]: [finance.yahoo.com](https://finance.yahoo.com/news/thoughtspot-doubles-user-adoption-surging-130000221.html)
[^12]: [finviz.com](https://finviz.com/news/416473/amplitude-accelerates-to-25-growth-and-raises-guidance-again-but-ai-costs-keep-squeezing-gross-margin)
[^13]: [futurumgroup.com](https://futurumgroup.com/insights/palantir-q3-fy-2026-earnings-us-commercial-revenue-overtakes-us-government/)
[^14]: [techcrunch.com](https://techcrunch.com/2026/05/28/gleans-top-line-crosses-300m-as-ai-budget-cutting-becomes-its-major-selling-point/)
[^15]: [virtualizationreview.com](https://virtualizationreview.com/articles/2025/08/19/mit-report-finds-most-ai-business-investments-fail-reveals-genai-divide.aspx)
[^16]: [menlovc.com](https://menlovc.com/perspective/2025-the-state-of-generative-AI-in-the-enterprise/)
[^17]: [cloud.google.com](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion)
[^18]: [azbpartners.com](https://azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)
[^19]: ISB BTC Handbook 2026, p.87
[^20]: ISB BTC Handbook 2026, p.138
[^21]: ISB BTC Handbook 2026, p.101
[^22]: ISB BTC Handbook 2026, p.118
[^23]: ISB BTC Handbook 2026, p.110
[^24]: ISB BTC Handbook 2026, p.109
[^25]: ISB BTC Handbook 2026, p.180
[^26]: ISB BTC Handbook 2026, p.186
[^27]: ISB BTC Handbook 2026, p.182
