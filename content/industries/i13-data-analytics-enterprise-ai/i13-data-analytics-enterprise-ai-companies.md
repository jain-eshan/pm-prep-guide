---
id: i13-data-analytics-enterprise-ai-companies
title: "Data, analytics and enterprise AI: companies"
section: industries
order: 14
minutes: 32
level: reference
status: researched-unchecked
as_of: 2026-11-12
summary: "The companies research behind the Data, analytics and enterprise AI brief."
group: industries
industry: i13-data-analytics-enterprise-ai
prereqs: [i13-data-analytics-enterprise-ai]
related: [i13-data-analytics-enterprise-ai-primer, i13-data-analytics-enterprise-ai-questions, i13-data-analytics-enterprise-ai-voices]
tags: [industry-playbook, data-and-enterprise-ai]
---

# Data, analytics and enterprise AI: companies

Part of the [Data, analytics and enterprise AI](#i13-data-analytics-enterprise-ai) brief.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Players at a glance {ref}

Figures are the latest found as of 11 Nov 2026. Snowflake's Q3 FY27 results are due in late November, so its row uses Q2 FY27 from 2 Sep 2026.

| Player | Position | Model | Edge | Weakness | Latest move |
|---|---|---|---|---|---|
| Azure and Foundry (Microsoft) | Cloud door for OpenAI models; Azure up 48%[^1] | tokens, reserved throughput | 120,000+ Foundry customers[^2] | Foundry India rollout still pending | 21 Sep 2026: Hyderabad region live[^3] |
| AWS Bedrock (Amazon) | Multi-model door, fastest multibillion service in AWS history | tokens, throughput | Token volume up nearly 17x[^4] | Depends on others' models | 29 Oct 2026: OpenAI models added; Claude in-India inference 29 Sep[^5] |
| Google Cloud, Vertex, Looker | Gemini plus data and BI | tokens, subscriptions | Cloud revenue $30.7B, up 103%[^6] | API share 9%, from 21%[^7] | 28 Oct 2026: Q3 results, Gemini 4 |
| Power BI and Tableau | Two of six 2026 Gartner BI Leaders | per user, bundles | Power BI a Leader 18 years[^8] | AI trust untested | 44,000 paid Fabric customers[^2] |
| ThoughtSpot | Conversational BI Leader | per seat and consumption | 35+ customers over $1M ARR (company)[^9] | No ARR or funding found | 1 Jul 2026: Gartner Leader, Spotter agents |
| Fractal | Indian listed AI services firm | project and licence fees | Q2 profit up 139%[^10] | Shares about 21% under issue price (calculated) | 4 Nov 2026: Q2 FY27 results |
| Sarvam | Indian sovereign AI model maker | API, enterprise contracts | HCLTech-led $300M round[^11] | No revenue disclosed | 15 Jun 2026: Series B at $1.5B |
| OpenAI | Largest consumer-plus-API lab | tokens, seats | About $50B run rate[^12] | Share 31% of API spend[^7] | Reported new round near $1.25T[^13] <span class="badge unconfirmed">Unconfirmed</span> |
| Anthropic | Enterprise API leader | tokens, seats | 55% of API spend (Menlo link above) | Outages in March and Oct 2026[^14] | 28 May 2026: $65B at $965B[^15] |
| Snowflake | Warehouse turned AI data cloud | consumption | Net retention 126%[^16] | Bill shock, Databricks pressure | 2 Sep 2026: product revenue $1.49B, up 37% |
| Databricks | Lakehouse and AI platform | consumption | Over $7B run rate, up 80%+[^17] | Private, valuation near 27x run rate (calculated) | 13 Aug 2026: $5B at $190B |
| Palantir | Ontology and AI platform for operations | contracts, bootcamps | Revenue $2.31B, up 96%[^18] | US commercial contract value up only 11%[^19] | 2 Nov 2026: Q3 results |
| Glean | Work search and agents | seats plus usage | About $300M ARR[^20] | Competes with Copilot ([B2B SaaS](#i11-b2b-saas-collaboration-crm)) | 2026: $7.2B valuation (same source) |
| Amplitude | Product analytics | subscription | ARR $431M, up 24%[^21] | Still GAAP loss | 4 Nov 2026: Q3 results |
| Mixpanel | Product analytics | usage-based plans | No 2026 figure found <span class="badge unconfirmed">Unconfirmed</span> | Not checked | Not checked |
| dbt and Fivetran | Data pipeline merger | subscriptions, open source | 100,000+ data teams[^22] | No ARR disclosed | 1 Jun 2026: merger complete |
| Hugging Face | Open model hub | cloud, subscriptions | About $150M run rate[^23] | Under a chip vendor if deal closes | 2 Sep 2026: Nvidia deal agreed, reported |
| Scale AI | Data labelling | per project | $29B valuation, 2025[^24] | Lost lab customers after Meta stake | Jun 2025: Meta stake, no newer move found |

## Product breakdowns

### Snowflake

**Snowflake sells a data warehouse billed by the second of compute used, so its revenue rises with its customers' AI and data activity and its reputation rises or falls with their bills and their security habits.**

**Thesis.** Companies need one governed place for their data, and Snowflake rents it as a service on AWS, Azure and Google Cloud. It now pitches itself as the base layer for AI agents that read that data. Growth is re-accelerating, but the open-format fight with Databricks is making storage a lower-margin commodity.

**Numbers.** Latest quarter is FQ2 FY27 (ended 31 Jul 2026, reported 2 Sep 2026, not August). FQ3 results are due in late Nov and are not out.

| Metric | Figure | As of | Source |
|---|---|---|---|
| Product revenue | $1.49B, up 37% year on year | FQ2 FY27 |[^16][^25] |
| Net revenue retention | 126% | 31 Jul 2026 |[^16] |
| Remaining performance obligations | $9.00B, up 30% | 31 Jul 2026 |[^16][^25] |
| Customers over $1M (trailing 12 months) | 828, up 27% | 31 Jul 2026 |[^16] |
| FY27 product revenue guide | $6.07B, up 36%, raised from $5.84B | 2 Sep 2026 |[^16] |
| Non-GAAP product gross margin | 74.7% | FQ2 FY27 |[^25] |

**How it makes money.** Customers buy credits for compute and pay separately for storage and data transfer. Product revenue is recognised on consumption, not on contract length, and customers may exceed or roll over capacity[^26]. Editions (Standard, Enterprise, Business Critical) carry different credit prices, and prepaid capacity earns a discount[^27]. Management lists AI credit pricing and Iceberg tables as pricing choices that can move consumption[^16].

**Users and jobs.** Data engineers load and transform data. Analysts query it. Data scientists and app builders now add AI functions. CFOs and CIOs buy and then argue about the bill. India: Indian GCCs and banks are plausible buyers <span class="badge unconfirmed">Unconfirmed</span>; the Snowflake sources checked do not describe an India business.

**Core loop and flows.**

```diagram
type: flow
title: How a Snowflake account grows
steps:
  - Land | A team loads one workload, such as a finance warehouse, and pays for credits.
  - Share | Other teams query the same governed data, so consumption spreads.
  - Add AI | Teams call Cortex functions or coding agents on the same data.
  - Commit | The customer signs a larger prepaid capacity for a discount.
  - Overrun | Usage exceeds plan, a bill surprise lands, and finance asks for controls.
  - Expand | Controls ship, trust returns, and the next workload moves in.
```

**Moat.** Real: data gravity, since moving petabytes and rewriting pipelines is slow, and a governance layer customers audit. Real: 828 large accounts with 126% retention. Weak: the compute engine itself, because Databricks reports its warehouse product above $1.5B run-rate and growing over 100%[^17]. Weak: open formats like Iceberg let data leave.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 2 Sep 2026: FQ2 results; CoCo passed 9,100 accounts and CoWork reached 5,800 (names not defined in the release <span class="badge unconfirmed">Unconfirmed</span>), and Cortex AI Gateway added through the Natoma deal[^16].
- 2 Jun 2026: ThoughtSpot integrated with Snowflake Cortex AI and Semantic Views[^28].
- 8 Jan 2026: agreed to buy Observe, an observability company built on Snowflake, reportedly near $1B; closing not confirmed in what the research opened[^29][^30].
- Jun 2025: Crunchy Data (Postgres) deal, about $250M, and Openflow data integration on Apache NiFi[^31][^32].
:::

**Where it leaks.** Bill shock: consumption is variable at the customer's discretion, so a runaway query or a new AI feature raises spend without a contract change. Trust: in 2024 attackers used credentials stolen by infostealer malware on accounts without multi-factor authentication, and Mandiant notified about 165 potentially exposed organisations; Snowflake's own environment was not breached[^33]. Victims included Ticketmaster and AT&T[^31]. Smaller teams hit by an unplanned bill and security teams who inherit shared credentials are hurt most.

::: depth title="Bets to watch (optional)"
**Bets to watch.** AI agents on governed data, Postgres for apps, observability from Observe, Iceberg interoperability.
:::

**Metric tree.** North star: product revenue, with net revenue retention (126%) as the health check. Inputs: credits consumed per account, number of active workloads, AI accounts. Guardrails: bill-shock tickets, security incidents, product gross margin.

**Interview hooks.**
1. Improve: a spend guard that forecasts a query's credits before it runs and offers a team cap (bill shock leak). Metric: bill-shock tickets and renewal rate. Risk: caps cut consumption revenue.
2. Design: default multi-factor authentication and network policy at account creation (2024 breach leak). Metric: share of accounts with MFA. Risk: onboarding friction for small teams.
3. Metrics: how do you prove the AI layer earns its credits? Accounts using AI weekly over total, with cost per answered question as guardrail (bill shock leak).
4. Strategy: should Snowflake fully open its storage to Iceberg? Stance: yes. Lock-in by format is already gone, so compete on governance and price per query, and accept lower storage margin to protect compute.

### Databricks

**Databricks started as the company behind Spark, and it is now a $7B run-rate data and AI platform that is private, growing over 80%, and pulling warehouse spend away from Snowflake.**

**Thesis.** Companies want data engineering, warehouse, machine learning and AI agents on one platform built on open formats. Databricks sells all of it as one consumption bill. It is pushing from the data lake into databases (Lakebase) and business-user tools (Genie).

**Numbers.** Private company; figures are company claims from its own releases.

| Metric | Figure | As of | Source |
|---|---|---|---|
| Revenue run-rate | over $7B, growing over 80% | Q2 2026 (13 Aug 2026) |[^17] |
| Lakehouse (warehouse) run-rate | over $1.5B, growing over 100% | Aug 2026 |[^17] |
| Lakebase run-rate | over $100M | Aug 2026 |[^17] |
| Customers over $1M and over $10M run-rate | 1,000 and 100 | Aug 2026 |[^17] |
| Funding and valuation | $5B at $190B, led by Coatue | 13 Aug 2026 |[^17][^34] |
| Net retention | above 140% | Q4 2025 (9 Feb 2026) |[^35] |
| Valuation over run-rate | about 27 times (calculated) | Aug 2026 |[^17] |

**How it makes money.** Customers pay for compute units consumed by jobs, SQL warehouses, model serving and agents, so revenue follows usage. Positive adjusted free cash flow is reported over the last 12 months[^17]. Exact unit prices vary by cloud and tier; not confirmed here.

**Users and jobs.** Data engineers build pipelines. Data scientists train models. Analysts and business users ask questions in Genie. App teams use Lakebase for agent state. India: it announced over $250M for India over three years, a Bengaluru R&D office with over 100 engineers, and listed HDFC Bank, Swiggy, Zepto, Freshworks and TVS Motors as users (Apr 2025)[^36].

**Core loop and flows.**

```diagram
type: flow
title: From raw data to an agent on Databricks
steps:
  - Ingest | Lakeflow pulls data from apps and databases into open tables.
  - Govern | Unity Catalog sets who can see which table, column and model.
  - Ask | Genie lets a business user query the data in plain language.
  - Build | Agent Bricks and Lakebase hold the agent and its live state.
  - Meter | Every query and agent call is billed as compute used.
  - Expand | A proven workload brings the next team onto the platform.
```

**Moat.** Real: Spark and Delta lineage, Unity Catalog as the shared permission layer, and engineers who like the notebooks. Real: breadth, since one bill replaces several tools. Weak: the warehouse feature gap versus Snowflake is closing both ways, and Microsoft Fabric and Google BigQuery bundle cheaply with their clouds.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 24 Sep 2026: bought Row Zero, a live spreadsheet for humans and agents, to give Genie a spreadsheet view[^37].
- 13 Aug 2026: $5B round at $190B; CEO said an IPO is planned but markets would be a distraction, and in June said it was "a terrible year to go public"; no S-1 seen as of 21 Oct 2026[^34].
- 9 Feb 2026: $5.4B run-rate, about $5B equity at $134B plus $2B debt capacity[^35].
- 3 Feb 2026: Lakebase generally available on AWS, beta on Azure[^38]. The Neon deal behind it was reportedly $1B[^39] <span class="badge unconfirmed">Unconfirmed</span>.
:::

**Where it leaks.** Pricing is hard to forecast, since cost depends on cluster choice and idle time, and finance teams complain about it (general pattern, not measured here). Genie and text-to-SQL can return a wrong number with a confident tone when metric definitions are loose. Mid-size firms without platform engineers struggle to set it up and are hurt most. Microsoft invested in the round[^35].

::: depth title="Bets to watch (optional)"
**Bets to watch.** Lakebase against managed Postgres, Genie for business users, Agent Bricks, IPO timing.
:::

**Metric tree.** North star: revenue run-rate. Inputs: customers over $1M, AI product run-rate ($1.4B in Feb 2026[^35]), Genie weekly users. Guardrails: cost per query, answer accuracy, free cash flow.

**Interview hooks.**
1. Improve: a pre-run cost estimate and idle-cluster shutdown default (pricing leak). Metric: tickets about surprise spend. Risk: lower consumption.
2. Design: Genie shows the metric definition and its source table beside every number (wrong-number leak). Metric: share of answers accepted without edit. Risk: slower answers.
3. Metrics: how do you measure Genie adoption? Weekly business users who get a trusted answer, with correction rate as guardrail.
4. Strategy: IPO in 2027 or stay private? Stance: wait. Growth above 80% funds itself, so listing adds disclosure and quarter pressure with no capital need.

### ThoughtSpot

**ThoughtSpot lets business users ask data questions in plain language, and it now sells AI agents on top, but its revenue is private and its fate depends on who owns the data platform underneath.**

**Thesis.** Dashboards need analysts. ThoughtSpot started in 2012 with search-style analytics so anyone could ask a question, and now sells Spotter, an agent that answers, explains and acts. It sits on top of Snowflake, Databricks and Google data rather than owning storage, which makes it both neutral and exposed.

**Numbers.** Revenue and ARR are not disclosed; a search turned up no company figure.

| Metric | Figure | As of | Source |
|---|---|---|---|
| Revenue | undisclosed; third-party guess of $250M to $500M <span class="badge unconfirmed">Unconfirmed</span> | Oct 2026 |[^40] |
| Funding raised | about $664M per one data site <span class="badge unconfirmed">Unconfirmed</span> | Oct 2026 |[^40] |
| Last priced round | Series F, $100M, valuation $4.2B | listed by Wikipedia, year unclear <span class="badge unconfirmed">Unconfirmed</span> |[^41] |
| Reach | 40% of the Fortune 25 | 28 Oct 2025 |[^42] |
| Spotter use | over 52% of customers active | 28 Oct 2025 |[^42] |
| Pro plan | $50 per user per month, 25 Spotter queries per user | Nov 2026 |[^43] |

**How it makes money.** Subscription by user: Essentials from $25 per user per month, Pro from $50 with 25 Spotter queries per user per month, or Pro on usage from $0.10 per credit; Enterprise is custom, and Embedded is flexible for software vendors[^43]. It says it does not meter LLM tokens, and the page does not explain what a credit buys[^43].

**Users and jobs.** Business users ask questions without SQL. Analysts model data and set definitions. Product teams embed it in their own apps (Navan serves over 1,000 customers this way)[^42]. CEO is Ketan Karkhanis since Sep 2024[^41]. India: the Bangalore engineering centre was announced in 2018 with plans for over 100 staff[^44]; current size is not confirmed. Its HQ is in the US.

**Core loop and flows.**

```diagram
type: flow
title: A question through Spotter
steps:
  - Connect | The company links its warehouse, such as Snowflake or Databricks.
  - Model | An analyst defines metrics and joins once, in Spotter Semantics.
  - Ask | A business user types a question in plain language.
  - Answer | Spotter returns a chart, an explanation and the logic used.
  - Share | The answer goes to a team through AgentSpot or an embedded app.
  - Act | An agent triggers a follow-up, and usage counts against queries or credits.
```

**Moat.** Real: a mature semantic and search layer and large-enterprise references. Weak: the model itself, since Power BI, Tableau, Looker and Databricks Genie all offer natural-language querying, and the warehouse owners can bundle it. Weak: the 2026 Gartner leader placement helps sales but does not lock customers in[^28].

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 22 Oct 2026: AgentSpot, moving AI from one-person chat to shared multi-user use[^28].
- 1 Jul 2026: named a Leader in Gartner's 2026 Magic Quadrant for Analytics and BI[^28].
- 2 Jun 2026: governed AI through Snowflake Cortex AI and Semantic Views[^28].
- 18 Mar 2026: Spotter for Industries (healthcare, retail, financial services and others), with bring-your-own LLM and zero data retention[^45].
:::

**Where it leaks.** Trust in answers: the March 2026 launch of Spotter Semantics was framed as adding trust and context, which suggests wrong or ambiguous answers were a barrier (an inference)[^28]. Cost surprise: a 25-query cap per user pushes heavy users to credits whose unit is unclear[^43]. Buyer and user split: the data team buys, the business user must adopt, and one reported candidate called the product "boring" because it only serves businesses[^46]. Business users on thin data teams are hurt most.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Agents for industries, shared AgentSpot, embedded analytics, Snowflake and Google partnerships.
:::

**Metric tree.** North star: weekly active business users who got an answer they trusted. Inputs: questions per user, share of customers using Spotter, embedded customer count. Guardrails: answer correction rate, credits per answer, gross retention.

**Interview hooks.** Reported candidates describe design (including hardware for restaurants), guesstimates and strategy, with repeated stress on B2B versus B2C[^47]. Pre-interview case: AI inside MakeMyTrip[^48].
1. Improve: show the metric definition and a confidence flag on every Spotter answer (trust leak). Metric: correction rate. Risk: clutter. Ties to the reported "why B2B" round[^49].
2. Design: a query-budget meter with forecast before the 25-query cap (cost leak). Metric: upgrade rate and complaints. Risk: caps suppress habit.
3. Design: a daycare engagement product exposed buyer versus user questions, since ThoughtSpot is B2B[^48]. Practise naming buyer, user and who pays first (buyer and user leak).
4. Strategy: a reported question asked for monetisation of a smart table in a five-star restaurant[^50]. Stance on ThoughtSpot: stay neutral across warehouses. Lose neutrality and Snowflake and Databricks customers leave; keep it and the semantic layer is the product.

### Mixpanel and Amplitude

**Mixpanel and Amplitude both turn clickstream events into funnels and retention charts, and both now sell AI agents that read those charts for you, but one is public and visibly squeezed on margin while the other is private and still carrying a vendor-breach scar.**

**Thesis.** Product teams want to know which step loses users and which feature keeps them. Event analytics answers that by counting every tracked action. The category is mature, so growth now depends on selling AI analysis, session replay and agent analytics on top of the same event meter. BTC-HB26 lists Amplitude under "Analytics" in its sector list of companies that reported interviews, next to ThoughtSpot[^51].

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Amplitude ARR | $431M, up 24% from $347M | 30 Sep 2026 |[^21] |
| Amplitude Q3 revenue | $110.6M, up 25% | Q3 2026 |[^21] |
| Amplitude non-GAAP gross margin | 69.6%, down from 75.9% | Q3 2026 |[^52] |
| Amplitude $100k+ customers | 855, up 31% | Q3 2026 |[^52] |
| Amplitude net retention | 103% reported, 105% pro forma | Q3 2026 |[^52] |
| Mixpanel last disclosed valuation | $1.05B, after a $200M Series C | 16 Nov 2021 (stale) |[^53] |

The 10-Q summary shows trailing net retention of 104%, so the figure depends on the definition[^54]. PostHog, a rival, was valued at $1.4B in Sep 2025[^55].

**Side by side.**

| | Mixpanel | Amplitude |
|---|---|---|
| Status | Private | Public (AMPL) |
| Free tier | 1M events a month | 2M events a month |
| Paid meter | Events; 1.5M events is $100 a month billed yearly | Events, with monthly tracked users shown on Plus; Growth is custom |
| Replay | 10K sessions free | 10K sessions free |
| Source |[^56] |[^57] |

**How it makes money.** Event volume is the meter, so a busy consumer app pays more than a quiet B2B tool. Mixpanel's 20M-event tier costs $1,635 a month on annual billing, about $0.09 per 1,000 events (calculated)[^56]. Amplitude's Wave, due the week after its call, is pitched as a 50% to 100% uplift on existing contracts, which management framed as aspiration[^52].

**Users and jobs.** Growth PMs find onboarding drop-offs, analysts want self-serve cuts, engineers need a clean tracking plan, and CTOs want privacy review and a lower bill.

**Core loop and flows.**

```diagram
type: flow
title: Path of an event through product analytics
steps:
  - Instrument | An SDK sends named events and user properties from the app.
  - Govern | A tracking plan and consent rules decide what is allowed in.
  - Explore | The PM builds funnels, cohorts and retention charts.
  - Explain | An AI agent or session replay shows why users dropped.
  - Act | The team ships an experiment or a targeted message.
  - Measure | New events confirm the change and the meter grows.
```

**Moat.** Real: years of saved charts, cohorts and dashboards that teams will not rebuild, and a shared metric vocabulary. Weak: the event meter itself. PostHog bundles analytics, replay and flags and is open source, and warehouse-native tools query data the customer already owns.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 4 Nov 2026: Amplitude beat its own guidance and raised the year; AI costs pushed cost of revenue from $23.1M to $36.3M[^52].
- 27 Nov 2025: OpenAI disclosed that a Mixpanel breach exposed API user names, emails and coarse location, and said it removed Mixpanel from production[^58].
- 13 Nov 2025: India notified the DPDP Rules; consent-manager rules apply from 13 Nov 2026 and the main duties from 13 May 2027[^59].
:::

**Where it leaks.** Trust. Mixpanel said smishing of employees led to the breach, and an analytics vendor held developer identity data its customer never expected to leak[^60]. Margin: Amplitude's AI products cost more to run than the old charts[^52]. Bill shock hits Indian consumer apps, where event counts are high and revenue per user is low.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Agent analytics (measuring AI features, GA since Aug 2026), AI that answers why, replay, warehouse connectors, DPDP-ready consent.
:::

**Metric tree.** North star: net retention, with expansion from AI add-ons. Inputs: events under management, share of customers on replay or agent products, queries per active user. Guardrails: gross margin, consent opt-out rate, breach and downtime tickets.

**Interview hooks.**
1. Improve: a spend meter that forecasts events by source and lets a PM mute noisy ones. Grounded in the bill-shock leak. Metric: overage tickets and retention. Risk: lower usage revenue.
2. Design: a privacy gate in the tracking plan that blocks personal fields by default and logs consent. Grounded in the Mixpanel breach leak and DPDP dates. Metric: share of events with a consent flag. Risk: slower instrumentation.
3. Metrics: how do you prove Amplitude's AI agent is worth its cost? Grounded in the margin leak. Accepted answers over shown, gross margin per agent session as guardrail.
4. Strategy: should Amplitude go warehouse-native, as PostHog and others pull data in place? Stance: yes for large accounts, keep hosted storage for small teams. The leak is retention near 103%, so it must defend the base before the warehouse vendors do.

### Palantir

**Palantir turned government trust into a commercial AI engine, and its Q3 2026 print shows the engine now bigger than the base, at a price the market keeps arguing about.**

**Thesis.** Large organisations hold data in dozens of systems and cannot act on it. Palantir builds an ontology, a map of real objects such as patients, parts and orders, on top of that data, then lets software and AI agents change the real operation. It sells the result through short bootcamps rather than long pilots.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Revenue | $2.31B, up 96% year on year | Q3 2026 (2 Nov) |[^61] |
| US commercial revenue | $984M, up 148%; US government $953M, up 96% | Q3 2026 |[^61] |
| Net dollar retention | 165% | Q3 2026 |[^61] |
| Adjusted operating margin | 62%; Rule of 40 score 158% | Q3 2026 |[^61] |
| FY2026 revenue guide | $8.530B to $8.534B, up 91% | 2 Nov 2026 |[^62] |
| New contract value | $2.918B, up 6%; US commercial $1.463B, up 11% | Q3 2026 |[^62] |
| Market cap | $421.5B at $175.40, over 100x forward earnings | 3 Nov 2026 close |[^63] |

At about 46 times annualised Q3 sales (calculated from $421.5B and $2.3B a quarter), a miss on growth hurts.

**How it makes money.** Software licences and platform fees from Foundry for operations and AIP for AI agents, plus Gotham-style deployments in defence and intelligence. Contracts are large and expand: 212 deals of $1M or more closed in Q3[^61]. US commercial customers passed 600, from under 20 a few years ago[^63].

**Users and jobs.** A plant manager reallocates inventory. A hospital planner clears a bed backlog. A commander sees assets on one map. A CIO needs AI that respects access rules.

**Core loop and flows.**

```diagram
type: flow
title: Path from bootcamp to enterprise platform
steps:
  - Bootcamp | A customer team builds one use case on its own data in days.
  - Ontology | Data from many systems is mapped to real-world objects.
  - Agent | AIP agents read the ontology and propose or take actions.
  - Write-back | Approved actions update the source systems.
  - Expand | The next team reuses the ontology, so each use case is cheaper.
```

**Moat.** Real: the ontology and write-back are hard to rip out, security clearances and government trust, and forward-deployed engineers who learn the customer's operation. Weak: model access, which every rival rents, and a sales motion that needs scarce engineers.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 2 Nov 2026: Q3 results, US commercial passed US government for the first time; management credited Sovereign AI, post-training open-weight models inside AIP[^62].
- 16 Jul 2026: NHS England said a review of the Federated Data Platform would finish by autumn; 170 of 214 trusts had signed, 139 live[^64].
- 12 May 2026: reports said NHS England would give approved contractors a broader admin role on identifiable data[^65].
- 5 Feb 2026: Cognizant partnered on Foundry and AIP for its TriZetto healthcare business[^66].

**India angle.** A search turned up no sourced direct Palantir government contract in India. Exposure runs through services partners such as Cognizant, whose release does not say where delivery happens. India's DPDP duties start 13 May 2027, so any health data platform here needs consent design first[^59].
:::

**Where it leaks.** New contract value grew only 6% against 96% revenue growth, so the pipeline lags the print[^62]. Public trust: the UK contract is £330M over up to seven years, a break clause on 15 Feb 2027 was recommended, and the NHS discharge claim was questioned[^64]. In the US, a Fortune report in Jan 2026 described an ICE tool called ELITE drawing on Medicaid data; Palantir did not comment[^67].

::: depth title="Bets to watch (optional)"
**Bets to watch.** AIP agents with write-back, Sovereign AI for allies, healthcare and manufacturing, and services partners that lift reach.
:::

**Metric tree.** North star: net dollar retention. Inputs: bootcamp-to-contract conversion, use cases per customer, US commercial customers. Guardrails: new contract value growth, government share, customer trust scores.

**Interview hooks.**
1. Design: a patient-facing access log for a hospital data platform. Grounded in the NHS admin-role leak. Metric: complaints and opt-out rate. Risk: slows clinician workflows.
2. Improve: a bootcamp-to-production tracker that flags use cases stuck after day 30. Grounded in the 6% contract-value growth leak. Metric: conversion to paid expansion. Risk: pushes engineers to easy wins.
3. Metrics: what proves an ontology is worth paying for? Grounded in 165% retention against weak bookings. Reuse rate of objects across use cases, with time to second use case as guardrail.
4. Strategy: should Palantir cut US government work to calm commercial buyers? Stance: no, but wall off data and publish use limits. The ELITE leak shows trust costs are real; government still funds the clearance moat.

### Glean

**Glean grew to about $300M in run-rate revenue by selling permission-aware work search before Microsoft, Google and OpenAI arrived, and now has to prove it is more than a layer the big suites can copy.**

**Thesis.** Company knowledge sits in Slack, Drive, Jira, Salesforce and a hundred other tools. An AI answer is only useful if it finds the right document and respects who may see it. Glean indexes those tools, builds a graph of people and content, and serves search, an assistant and agents. Its pitch in 2026 is cost: connect your AI to Glean and it uses fewer tokens.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Annual recurring revenue | $300M, three times $100M reached 15 months earlier | 28 May 2026 |[^68] |
| Last confirmed valuation | $7.2B on a $150M Series F | June 2025 |[^69][^68] |
| Connectors | more than 275 | Feb to Aug 2026 |[^70] |
| Vendor benchmark: cost per query | $0.58 for Glean against $2.98 for Claude Cowork (vendor claim) | 26 Aug 2026 |[^70] |
| Sacra ARR estimate | $208M at end 2025 | 2026 |[^71] |

The research could not confirm a 2026 funding round. One deal site lists a $768M round on 29 Aug 2026, but another tracker shows $768.2M as total raised across six rounds, so treat it as a mislabel <span class="badge unconfirmed">Unconfirmed</span>[^72]. TechCrunch also warns the $300M is partly an annualised run rate, since consumption revenue does not strictly recur.

**How it makes money.** Two models: pure consumption, or a hybrid of a fixed monthly fee for active users plus usage fees for model consumption[^68]. Third-party estimates put seats near $50 to $75 a month with minimums around 100 seats <span class="badge unconfirmed">Unconfirmed</span>[^73]. Rivals list Microsoft 365 Copilot at $30 a user a month and Gemini Enterprise from $21[^74].

**Users and jobs.** An employee finds the latest policy or contract. A support rep drafts a reply from past tickets. A CIO wants one governed AI layer. Swiggy's CTO is cited as saving nearly two hours per employee per day, a customer claim[^75].

**Core loop and flows.**

```diagram
type: flow
title: Path of a work question through Glean
steps:
  - Connect | Connectors index apps and carry each source's permissions.
  - Graph | Glean links people, documents and activity into a context graph.
  - Ask | An employee asks the assistant, or an agent runs a task.
  - Filter | Results are cut to what that user may already see.
  - Act | The assistant or agent writes, updates or files in connected apps.
  - Govern | Admins scan for oversharing and review agent actions.
```

**Moat.** Real: connector breadth, the permission model enforced across search, assistant and agents, and the context graph. Weak: the chat layer, since models are getting more interchangeable, and a rival that owns the suite can bundle. Rival models and suites include Microsoft Copilot, Gemini Enterprise and ChatGPT Enterprise, and TechCrunch lists Google, Microsoft, OpenAI, Anthropic, Salesforce and Atlassian as entrants.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 26 Aug 2026: Glean Tau, a desktop workspace, announced at Glean:GO and marked coming soon[^70].
- 28 May 2026: $300M ARR and token-cost savings became the lead pitch[^68].
- 17 Feb 2026: new assistant with voice, canvas and more than 100 actions, native and through MCP[^75].
- Gemini Enterprise can call Glean through MCP and A2A, which makes a rival also a channel[^76].
:::

**Where it leaks.** Oversharing. Permission-aware search shows exactly what messy source permissions allow, so a mislabelled folder becomes an answer. Glean sells scanning for data shared beyond its scope, which admits the problem[^77]. Cost and trust in vendor benchmarks: its $0.58 against $2.98 claim is its own test. A top-line that mixes run rate and ARR makes growth harder to audit. Small Indian firms without a suite lock-in feel the seat floor most.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Agents with sandboxes, Tau, model routing, and acting as the context layer inside rival assistants.
:::

**Metric tree.** North star: weekly active users completing a task. Inputs: connectors live per customer, queries per active day (about six per active day on Assistant, per Glean[^75]), agents in production. Guardrails: oversharing incidents, cost per query, answer accuracy.

**Interview hooks.**
1. Improve: an oversharing preview that tells a folder owner who could surface a file before it is indexed. Grounded in the oversharing leak. Metric: sensitive-file exposures per 1,000 queries. Risk: slower onboarding.
2. Design: a cost meter in the assistant showing tokens and rupees per answer. Grounded in the token-cost pitch and consumption pricing. Metric: cost per accepted answer. Risk: users avoid hard questions.
3. Metrics: how do you prove agents beat search? Grounded in the unaudited ARR leak. Tasks completed per agent run, with rollback rate as guardrail.
4. Strategy: should Glean be neutral infrastructure for Copilot and Gemini or compete head on? Stance: neutral context layer first, since Gemini already calls it. The leak is that suites can bundle the chat layer.

### Enterprise LLM platforms (OpenAI, Anthropic, Bedrock, Azure OpenAI)

**Enterprise buyers rent models through four doors, the lab's own API, Amazon, Microsoft and Google, and the fight is now about who owns the invoice, the data boundary and the agent.**

**Thesis.** A model alone is not a product for a bank or a GCC. The buyer needs a contract, a data boundary, an indemnity and a bill finance can forecast. Labs sell direct for margin and speed. Clouds resell the same models to keep the workload, the security review and the committed spend. Consumer apps are the [consumer AI](#i10-consumer-ai) brief and Copilot for Microsoft 365 is the [B2B SaaS](#i11-b2b-saas-collaboration-crm) brief, so this card covers the platform layer only.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Enterprise AI deployment spend | $176.8B, up 5.4x | Sep 2026 |[^7] |
| Enterprise LLM API share | Anthropic 55%, OpenAI 31%, Google 9% | Sep 2026 |[^7] |
| Anthropic run rate and valuation | over $65B (press-reported); $965B after a $65B round | end Jul and May 2026 |[^15] |
| OpenAI run rate and valuation | about $50B (company figure per press, Sacra agrees); $852B closed round | Sep 2026 and 31 Mar 2026 |[^12][^78] |
| AWS revenue, Bedrock | $46.0B, up 39%; Bedrock tokens up nearly 17x | Q3 2026 |[^4] |
| Azure, Foundry | Azure up 48%; over 120,000 Foundry customers | Q1 FY27 |[^2] |
| Google Cloud | $30.7B, up 103%; first-party models at about 32B tokens a minute | Q3 2026 |[^6][^79] |

Anthropic's valuation is about 15 times its July run rate (calculated). OpenAI's run rate is disputed: a $70B year-end target is reported, and the FT is said to put current revenue about $20B below it <span class="badge unconfirmed">Unconfirmed</span>. Anthropic and OpenAI together now take 86% of API spend[^7].

**How it makes money.** Tokens are the meter, input and output priced per million. Menlo lists Claude Opus 5.5 at $4 input and $20 output, and GPT-6 Astra at $10 and $60[^7]. Azure lists Astra at $10 and $50, Sol at $2 and $10, and Luna at $0.10 and $0.50, with data-zone rates about 10% above global[^80]. The two Astra output prices disagree, so quote both with their dates. Seats are the second meter: OpenAI lists business seats at $20 to $25 standard and $100 to $125 premium, and reports over 50% of revenue from enterprise[^78].

#### Platform comparison

| | OpenAI | Anthropic | AWS Bedrock | Azure and Foundry | Vertex (brief) |
|---|---|---|---|---|---|
| Models | GPT-6 Astra, Sol, Luna | Opus 5, Sonnet 5, Haiku 4.5 | Claude, OpenAI GPT-6 Astra and Sol, open models | OpenAI models, 28 global regions for GPT-6[^80] | Gemini 4[^79] |
| Meter | tokens, seats, usage-based agents | tokens, seats | tokens, throughput commitments | tokens, Provisioned Throughput | tokens |
| Residency, India | not confirmed in sources read <span class="badge unconfirmed">Unconfirmed</span> | India in-country only via Bedrock so far <span class="badge unconfirmed">Unconfirmed</span> | Mumbai and Hyderabad geographic inference, 29 Sep 2026[^5] | Hyderabad region live 21 Sep 2026, Foundry "in the coming months"[^3] | not checked <span class="badge unconfirmed">Unconfirmed</span> |
| Retention, indemnity | no training on API data by default; Copyright Shield[^81] | no training by default; indemnity negotiable on enterprise terms (same source) | Bedrock stores no inputs or outputs by default (Bedrock post above) | no-training default (terms source) | indemnity for some generative features (terms source) |
| Agents, MCP | Codex, agent apps | Claude Code; MCP originated here | AgentCore, a managed agent service[^82] | Foundry production agents | Gemini agentic features |

OpenAI models now sit on Bedrock and Azure at once, so the model is no longer the lock-in; the cloud contract is[^4].

**Users and jobs.** Developers call APIs. CIOs want one vendor review and one invoice. Risk teams want data kept in region. Indian banks and insurers ask for in-country inference, DPDP alignment and RBI-friendly logs. Reported interview rounds ask how to pick a model, and BTC-HB26 says not to choose from a leaderboard alone[^83].

**Core loop and flows.**

```diagram
type: flow
title: Path of an enterprise LLM request
steps:
  - Choose | A team picks a model by task, cost and risk, not by leaderboard.
  - Route | A gateway sends the call to a lab API or a cloud such as Bedrock or Foundry.
  - Ground | Retrieval adds company data under the caller's permissions.
  - Act | The model calls tools, often through MCP, and an agent runs for minutes or hours.
  - Evaluate | Evals, human checks and cost per task decide if it ships.
  - Renew | Spend grows with agent work, and finance asks for caps.
```

**Moat.** Real: frontier capability, which Menlo says drives share more than price[^7]. Real: cloud distribution, committed spend and compliance paperwork. Weak: model switching, since one API change moves a workload, and open models hold 19% of tokens at 4% of spend (same source).

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 3 Nov 2026: Menlo reports Anthropic at 55% of API spend and Google falling to 9% (affects Google Vertex and Gemini).
- 29 Oct 2026: Amazon says Fortune 500 Bedrock spend rose nearly 7x and OpenAI models were added to Bedrock (affects Amazon)[^4].
- 22 Sep 2026: GPT-6 Astra, Sol and Luna reach Foundry in US and EU data zones, with no India zone stated (affects Microsoft)[^80].
- May 2026: Microsoft and OpenAI cap revenue-share payments at $38B through 2030, with Microsoft resale rights to 2032[^78].
:::

**Where it leaks.** Bill shock: enterprises spent 4.7x their 2025 level against a 1.9x plan[^7]. Reliability: Claude had multi-hour outages in March 2026, and on 7 Oct 2026 a faulty spend-limit check paused paying organisations across five products[^84][^14]. Deprecation: OpenAI ended API access to chatgpt-4o-latest on 16 Feb 2026 after about three months notice[^85]. Pilot failure: MIT's 5% success figure was shortened to "95% fail", while McKinsey finds 44% scaled across the enterprise and 6% high performers[^86]. Regulated teams are hurt most by hallucination, and a search turned up no sourced incident for this card.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Agents that run for hours, cheaper small models, India in-country inference, and one gateway across clouds.
:::

**Metric tree.** North star: cost per completed task at target quality. Inputs: share of calls routed to small models, cache hit rate, eval pass rate. Guardrails: p95 latency, outage minutes, share of spend above budget.

**Interview hooks.**
1. Amazon, improve Bedrock: a per-team budget with a stop-loss alert, from the 4.7x versus 1.9x gap. Metric: share of accounts within plan. Risk: caps break live agents.
2. Microsoft, India Foundry: ship GPT-6 in the Hyderabad region for banks. Metric: blocked deals closed. Risk: scarce capacity.
3. Google, Vertex: share fell 21% to 9%. Win the middle tier with Flash plus agent tooling. Metric: API spend share. Risk: margin.
4. Strategy: should Microsoft rely on one lab? Stance: no. Capped revenue share and resale rights to 2032 let it host several models. A reported round asked for an Azure pipeline design, so know the stack[^87].

### Short cards

**Scale AI.** A data labelling and evaluation vendor that supplies the human-checked data used to train and test models, and sells to governments as well. It earns per project and per labelled task. Meta paid $14.3B in June 2025 for a 49% non-voting stake at a $29B valuation, and Sacra estimates about $2B of 2025 revenue[^24] (Sacra, 2025 figures; a search turned up no 2026 revenue). Leak: Google reportedly cut ties after the deal and OpenAI and Microsoft pulled back, and about 200 staff (14%) were cut in July 2025 (same source). It matters to Microsoft and Google because a lab that is neutral to all buyers is now owned in part by a rival, which pushes them toward Surge, Mercor and in-house labelling.

**Fractal.** An Indian analytics and AI services firm that builds data products for large clients. It earns project fees, platform licences and consulting. It listed on 16 Feb 2026 at an issue price of ₹900, opened flat, and the issue was subscribed 2.81x[^88]. Q2 FY27 net profit rose 139% to ₹79.2 crore on revenue of ₹956.5 crore, and the shares closed at ₹713.3 on 4 Nov 2026[^10], about 21% below the issue price (calculated). Leak: services margins and a price below the IPO level. It matters to Microsoft and Google as a partner that fills the gap between a model and a working bank or insurer deployment.

**Tableau and Power BI.** Two business intelligence tools, Tableau from Salesforce and Power BI from Microsoft, sold per user and bundled into larger contracts. Gartner's 2026 Magic Quadrant named Microsoft, Salesforce, Google (Looker), Qlik, ThoughtSpot and AWS (QuickSight) as Leaders, with Power BI a Leader for 18 straight years[^8] (8 Sep 2026, a rival vendor's summary). Microsoft reported 44,000 paid Fabric customers, up over 50%[^2]. Leak: the quadrant does not test whether AI shows inspectable SQL or admits missing data (same Querio source). It matters to Microsoft, Salesforce and Google, and to ThoughtSpot, which is attacking from the conversational side.

**dbt.** The open tool analysts use to write and test data transformations in the warehouse. It earns cloud subscriptions on top of open source. Fivetran and dbt Labs completed their all-stock merger on 1 Jun 2026, and the group cites over 100,000 data teams[^22]. dbt Core 2.0 (alpha) open-sources the Fusion engine under Apache 2.0, though the page states no pricing commitments and no combined ARR (same source). Leak: community worry about lock-in and price after the merger (an inference, no source). It matters to Snowflake, Databricks and Microsoft Fabric, which all want to own the transformation layer.

**Hugging Face.** The hub where developers share and host open models and datasets. It earns from cloud services, storage and enterprise subscriptions. It hosts over 4 million models for over 500,000 organisations, on about $150M of annualised revenue[^23] (summer 2026). Nvidia agreed to buy it for about $12.9B as reported, with closing expected in the first half of 2027 (same source), roughly 86 times revenue. Leak: a neutral hub will sit under a chip vendor, and approval is pending. It matters to Microsoft, Google and AWS, whose model catalogues carry its open models (assumption).

**Sarvam.** An Indian full-stack AI company selling its own models, voice agents, document reading and sovereign deployments. It earns API usage and enterprise contracts. It announced a $300M Series B at a $1.5B valuation on 15 Jun 2026, with HCLTech putting in $150M[^11]. Its models include Sarvam 105B and a 30B that runs on consumer hardware (same source). Leak: the page gives no revenue and does not mention the IndiaAI Mission, so its link to state-funded compute is not confirmed here. It matters to Microsoft and Amazon because Indian banks and government may prefer a local model to a foreign one hosted in-region.


::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 80 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 14 items in this module
As of: 12 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [microsoft.com](https://microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)
[^2]: [seekingalpha.com](https://seekingalpha.com/news/4659820-microsoft-outlines-q2-revenue-96b-97_1b-and-azure-growth-49-percentminus-50-percent-as-capex)
[^3]: [india.entrepreneur.com](https://india.entrepreneur.com/business-news/microsoft-designates-india-south-central-as-strategic-hub-for-asia-and-global-south)
[^4]: [aboutamazon.com](https://aboutamazon.com/news/company-news/aws-growth-ai-demand-q3-2026-earnings)
[^5]: [aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-expands-claude-model-availability-to-india-cross-region-inference/)
[^6]: [sec.gov](https://sec.gov/Archives/edgar/data/1652044/000165204426000080/googexhibit991q32026.htm)
[^7]: [menlovc.com](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai/)
[^8]: [querio.ai](https://querio.ai/articles/gartner-magic-quadrant-analytics-and-bi-2026-analysis)
[^9]: [thoughtspot.com](https://thoughtspot.com/jp/press-releases/thoughtspot-named-a-leader-in-the-2026-gartner-magic-quadrant-for-analytics-and-bi-platforms)
[^10]: [inc42.com](https://inc42.com/buzz/fractal-q2-profit-zooms-139-yoy-to-%E2%82%B979-cr-revenue-at-%E2%82%B9957-cr/)
[^11]: [sarvam.ai](https://sarvam.ai/announcing-series-b)
[^12]: [qz.com](https://qz.com/openai-annualized-revenue-70-billion-projection-2026-100926)
[^13]: [aibusinessweekly.net](https://aibusinessweekly.net/p/openai-statistics)
[^14]: [mixed-news.com](https://mixed-news.com/en/anthropic-spend-limit-incorrectly-paused-organisations-october-7/)
[^15]: [reuters.com](https://reuters.com/technology/anthropic-revenue-run-rate-tops-65-billion-source-says-2026-08-17/)
[^16]: [sec.gov](https://sec.gov/Archives/edgar/data/1640147/000164014726000033/fy2027q2earnings.htm)
[^17]: [databricks.com](https://databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales)
[^18]: [cnbc.com](https://cnbc.com/2026/11/02/palantir-pltr-earnings-q3-2026.html)
[^19]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/article/palantir-beats-q3-estimates-raises-full-year-revenue-outlook-as-us-commercial-sales-top-us-government-revenue-for-the-first-time-234245540.html)
[^20]: [valueaddvc.com](https://valueaddvc.com/blog/glean-valuation-revenue-2026-300m-arr-enterprise-ai-search)
[^21]: [amplitude.com](https://amplitude.com/press/third-quarter-2026-financial-results)
[^22]: [getdbt.com](https://getdbt.com/blog/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents)
[^23]: [thenextweb.com](https://thenextweb.com/news/hugging-face-nvidia-acquisition-thomas-wolf-interview)
[^24]: [sacra.com](https://sacra.com/research/scale-ai)
[^25]: [pulse2.com](https://pulse2.com/snowflake-q2-fiscal-2027-revenue-rises-35-to-1-55-billion-as-product-revenue-guidance-is-raised)
[^26]: [investors.snowflake.com](https://investors.snowflake.com/financials/quarterly-results/default.aspx)
[^27]: [snowflake.com](https://snowflake.com/en/pricing-options)
[^28]: [thoughtspot.com](https://thoughtspot.com/press)
[^29]: [techcrunch.com](https://techcrunch.com/2026/01/08/snowflake-announces-its-intent-to-buy-observability-platform-observe)
[^30]: [snowflake.com](https://snowflake.com/en/news/press-releases/snowflake-announces-intent-to-acquire-observe-to-deliver-ai-powered-observability-at-enterprise-scale)
[^31]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Snowflake_Inc)
[^32]: [snowflake.com](https://snowflake.com/en/blog/snowflake-postgres-enterprise-ai-database)
[^33]: [cloud.google.com](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion)
[^34]: [smartasset.com](https://smartasset.com/investing/databricks-ipo-date-timeline-valuation-and-investment-options)
[^35]: [databricks.com](https://databricks.com/company/newsroom/press-releases/databricks-grows-65-yoy-surpasses-5-4-billion-revenue-run-rate)
[^36]: [ibef.org](https://ibef.org/news/databricks-announces-strategic-investment-of-rs-2-133-crore-us-250-million-in-india-over-three-years)
[^37]: [databricks.com](https://databricks.com/company/newsroom/press-releases/databricks-acquires-row-zero-bringing-live-governed-spreadsheets)
[^38]: [databricks.com](https://databricks.com/blog/databricks-lakebase-generally-available)
[^39]: [tsginvest.com](https://tsginvest.com/databricks)
[^40]: [leadiq.com](https://leadiq.com/c/thoughtspot/5a1d86022400002400606680)
[^41]: [en.wikipedia.org](https://en.wikipedia.org/wiki/ThoughtSpot)
[^42]: [finance.yahoo.com](https://finance.yahoo.com/news/thoughtspot-doubles-user-adoption-surging-130000221.html)
[^43]: [thoughtspot.com](https://thoughtspot.com/pricing)
[^44]: [thoughtspot.com](https://thoughtspot.com/press-releases/thoughtspot-expands-india-engineering-center-build-ai-and-ml-platform)
[^45]: [thoughtspot.com](https://thoughtspot.com/press-releases/thoughtspot-launches-spotter-for-industries-purpose-built-agents-transform-complex-industry-content-into-trusted-actionable-insights)
[^46]: ISB BTC Handbook 2026, p.112
[^47]: ISB BTC Handbook 2026, p.143
[^48]: ISB BTC Handbook 2026, p.110
[^49]: ISB BTC Handbook 2026, p.111
[^50]: ISB BTC Handbook 2026, p.144
[^51]: ISB BTC Handbook 2026, p.15
[^52]: [finviz.com](https://finviz.com/news/416473/amplitude-accelerates-to-25-growth-and-raises-guidance-again-but-ai-costs-keep-squeezing-gross-margin)
[^53]: [futurumgroup.com](https://futurumgroup.com/news/product-analytics-leader-mixpanel-secures-200-million-growth-investment-to-help-more-teams-build-winning-digital-products/)
[^54]: [stocktitan.net](https://stocktitan.net/sec-filings/AMPL/10-q-amplitude-inc-quarterly-earnings-report-d1659e340ea8.html)
[^55]: [india.entrepreneur.com](https://india.entrepreneur.com/news-and-trends/posthog-becomes-unicorn-with-usd-75-mn-funding-led-by-peak/497732)
[^56]: [mixpanel.com](https://mixpanel.com/pricing)
[^57]: [amplitude.com](https://amplitude.com/pricing)
[^58]: [trendingtopics.eu](https://trendingtopics.eu/openai-cuts-ties-with-mixpanel)
[^59]: [azbpartners.com](https://azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)
[^60]: [siliconangle.com](https://siliconangle.com/2025/11/27/mixpanel-breach-compromises-openai-api-users-account-data)
[^61]: [investors.palantir.com](https://investors.palantir.com/files/Palantir%20-%20Q3%202026%20Business%20Update.pdf)
[^62]: [futurumgroup.com](https://futurumgroup.com/insights/palantir-q3-fy-2026-earnings-us-commercial-revenue-overtakes-us-government/)
[^63]: [fool.com](https://fool.com/investing/2026/11/04/palantir-just-did-this-for-the-first-time-ever-is-the-stock-a-buy/)
[^64]: [dhinsights.org](https://dhinsights.org/news/nhs-weighs-exit-from-330m-palantir-data-contract)
[^65]: [thenextweb.com](https://thenextweb.com/news/palantir-nhs-england-patient-data-access)
[^66]: [news.cognizant.com](https://news.cognizant.com/2026-02-05-Cognizant-partners-with-Palantir-to-Accelerate-AI-Driven-Modernization-in-Healthcare-and-Enterprise-Operations)
[^67]: [fortune.com](https://fortune.com/2026/01/26/ice-allegedly-uses-palantir-tool-tracking-medicaid-data)
[^68]: [techcrunch.com](https://techcrunch.com/2026/05/28/gleans-top-line-crosses-300m-as-ai-budget-cutting-becomes-its-major-selling-point/)
[^69]: [glean.com](https://glean.com/blog/glean-series-f-announcement)
[^70]: [glean.com](https://glean.com/press/glean-takes-on-enterprise-ais-biggest-bottlenecks-context-gaps-rising-costs-and-ai-sprawl)
[^71]: [sacra.com](https://sacra.com/c/glean/)
[^72]: [getlatka.com](https://getlatka.com/companies/glean.com)
[^73]: [gosearch.ai](https://gosearch.ai/blog/glean-agents/)
[^74]: [coworker.ai](https://coworker.ai/blog/glean-alternatives)
[^75]: [glean.com](https://glean.com/press/gleans-latest-ai-assistant-moves-every-employee-from-insight-to-execution)
[^76]: [docs.glean.com](https://docs.glean.com/administration/platform/mcp/host-guides/gemini-enterprise-mcp)
[^77]: [glean.com](https://glean.com/blog/data-gov-product-blog/)
[^78]: [sacra.com](https://sacra.com/c/openai/)
[^79]: [blog.google](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/)
[^80]: [azure.microsoft.com](https://azure.microsoft.com/en-us/blog/gpt-6-astra-sol-and-luna-for-production-agents-in-microsoft-foundry/)
[^81]: [terms.law](https://terms.law/FAQ/ai-tools/ai-platform-terms-comparison-faq.html)
[^82]: [s2.q4cdn.com](https://s2.q4cdn.com/299287126/files/doc_earnings/2026/q3/earnings-result/AMZN-Q3-2026-Earnings-Release.pdf)
[^83]: ISB BTC Handbook 2026, p.50
[^84]: [runtime.news](https://runtime.news/anthropic-is-still-struggling-with-claude-reliability/)
[^85]: [venturebeat.com](https://venturebeat.com/ai/openai-is-ending-api-access-to-fan-favorite-gpt-4o-model-in-february-2026)
[^86]: [techtarget.com](https://techtarget.com/it-strategy/opinion/Enterprise-AI-got-better-but-the-ROI-didnt)
[^87]: ISB BTC Handbook 2026, p.126
[^88]: [5paisa.com](https://5paisa.com/news/fractal-analytics-ipo-listing)
