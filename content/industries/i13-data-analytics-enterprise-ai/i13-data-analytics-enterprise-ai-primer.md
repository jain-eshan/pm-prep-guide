---
id: i13-data-analytics-enterprise-ai-primer
title: "Data, analytics and enterprise AI: industry primer"
section: industries
order: 14
minutes: 80
level: reference
status: researched-unchecked
as_of: 2026-11-12
summary: "The industry primer research behind the Data, analytics and enterprise AI brief."
group: industries
industry: i13-data-analytics-enterprise-ai
prereqs: [i13-data-analytics-enterprise-ai]
related: [i13-data-analytics-enterprise-ai-companies, i13-data-analytics-enterprise-ai-questions, i13-data-analytics-enterprise-ai-voices]
tags: [industry-playbook, data-and-enterprise-ai]
---

# Data, analytics and enterprise AI: industry primer

Part of the [Data, analytics and enterprise AI](#i13-data-analytics-enterprise-ai) brief.

Full breakdowns: [Snowflake](#i13-data-analytics-enterprise-ai-companies~snowflake), [Databricks](#i13-data-analytics-enterprise-ai-companies~databricks), [ThoughtSpot](#i13-data-analytics-enterprise-ai-companies~thoughtspot), [Mixpanel and Amplitude](#i13-data-analytics-enterprise-ai-companies~mixpanel-and-amplitude), [Palantir](#i13-data-analytics-enterprise-ai-companies~palantir), [Glean](#i13-data-analytics-enterprise-ai-companies~glean) and [Enterprise LLM platforms](#i13-data-analytics-enterprise-ai-companies~enterprise-llm-platforms-openai-anthropic-bedroc). [Short cards](#i13-data-analytics-enterprise-ai-companies~short-cards) for 6 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read the module. Write where you got stuck.

**1. A retail group's data platform bill doubled the month its team switched on AI functions. What do you change, and for whom?** Name the meter, the cap and the person who gets the alert. Check: the Snowflake card, the first model P&L and Q7 in Strategic questions: ways in.

**2. A conversational analytics tool tells a category head that on-time delivery was 91%, and her ERP report says 86%. What went wrong and what do you ship?** Name the definition problem, the trust signal and who owns the metric. Check: the ThoughtSpot card and Q4.

**3. A product analytics vendor grows 24% a year, yet net retention is 103% and gross margin fell six points. Diagnose it and say what it should sell next.** Name the cost of AI features and the pricing meter. Check: the Mixpanel and Amplitude card and the second model P&L.

**4. A Pune bank wants models on Bedrock, Azure Foundry or a lab's own API, with data staying in India. Which door do you pick and what do you require?** Name residency, indemnity, a second model route and cost per task. Check: the Enterprise LLM platforms card and its comparison table.

**5. A global capability centre in Hyderabad has 40 agent pilots and none in production. Why, and what is your first move as PM?** Name the stall points and the metric that proves value. Check: Path of an enterprise AI agent from pilot to production, the Palantir card and What PMs in this industry worry about.
:::

## Industry primer

### What job the industry does

**The industry turns a company's scattered records into decisions, and now into actions taken by software agents, and it bills mostly by usage rather than by seat.**

Think of four layers that answer four questions. Data platforms (Snowflake, Databricks, BigQuery, Redshift, Microsoft Fabric) answer "where does the data live and who can query it". Analytics tools (Power BI, Tableau, ThoughtSpot, Looker, Mixpanel, Amplitude) answer "what happened and why". Enterprise search and agents (Glean, Microsoft Copilot, Gemini Enterprise, Palantir AIP) answer "find it and do the next step for me". Model platforms and services (OpenAI, Anthropic, Google, Bedrock, Azure Foundry, Fractal-type firms) answer "give me the intelligence, and help me wire it in".

#### Who pays and who uses

The buyer and the user are rarely the same person. A CIO, CDO or CFO signs the platform contract, a data engineer builds on it, an analyst or business user queries it, and since 2025 an agent increasingly calls it on a human's behalf. In product analytics the buyer is often a head of product or growth, and the user is a PM, designer or marketer. For model APIs the buyer is an engineering lead and the user is a developer or an automated pipeline.

Menlo Ventures estimates enterprise AI deployment spend at $177 billion by September 2026, up from $33 billion a year earlier.[^1] Menlo also finds adoption among enterprises rose only from 55 to 65 percent while spend per enterprise nearly quintupled, which means existing buyers are spending far more rather than many new buyers arriving.[^1]

#### The jobs, in plain words

- **Store and govern.** Keep one trusted copy of orders, payments, claims or clickstream, with access rules and lineage. Buyers: CDOs, security and compliance teams.
- **Compute.** Run SQL, Spark and machine learning at the right size, then switch it off. Buyers: data engineering heads, increasingly finance (FinOps).
- **Explain.** Turn tables into a number a leader trusts. Buyers: business unit heads and CFOs.
- **Experiment and understand behaviour.** Funnels, retention and A/B tests inside a product. Buyers: product and growth leads.
- **Find and act.** Search across email, tickets and docs, then draft, file or approve. Buyers: IT and line-of-business heads.
- **Supply intelligence.** Rent a model by the token or run an open one yourself. Buyers: engineering leads and platform teams.
- **Integrate and run.** Consulting, implementation and managed services. Buyers: CIOs, and in India the global capability centres (GCCs) of foreign firms.

::: idea
The common thread for any interview answer: this is a stack where the cheap-to-switch layers (BI front ends, model APIs) sit on top of the sticky layers (where data lives, what the metric definitions are). Ask which layer a product owns before you judge its moat.
:::

### How the money works

**Most revenue here is metered (compute credits, tokens, events) and only a minority is sold per seat, so growth is lumpy, margins are squeezed by AI inference, and bills overshoot budgets.**

The table gives the main revenue lines and the best-sourced number for each. Hyperscaler lines are the cloud's cut of the same workloads. The [developer tools](#i12-dev-tools-cloud-security) brief covers AWS, Azure and Google Cloud as clouds.

| Revenue line | Who pays | Meter and rough take or margin | As of | Chip |
|---|---|---|---|---|
| Warehouse and lakehouse compute and storage (Snowflake) | Data and analytics teams, finance signs | Consumption credits. Product revenue $1.49B in the quarter, net revenue retention 126%, non-GAAP product gross margin 74.7% (down from 76.4%) | Quarter to 31 Jul 2026 |[^2][^3] |
| Lakehouse, AI and database consumption (Databricks) | Data engineering and ML teams | Consumption. Company-stated run-rate above $7B, up more than 80 percent; warehouse product above $1.5B; Lakebase above $100M | Aug 2026 |[^4] |
| Platform plus bootcamp-led deals (Palantir) | Governments and large enterprises | Contract value, expanding accounts. Revenue $2.31B in the quarter, net dollar retention 165%, GAAP gross margin about 83 percent | Quarter to 30 Sep 2026 |[^5][^6] |
| Product analytics subscription (Amplitude) | Product and growth teams | Annual contract by events and seats. ARR $431M; non-GAAP gross margin 69.6% against 75.9% a year earlier | Sep 2026 |[^7] |
| Enterprise search seat plus usage (Glean) | IT and line-of-business heads | Reported ARR $300M (TechCrunch via a secondary outlet); public estimates near $50 per user per month before usage fees | May 2026 |[^8] |
| Model API tokens (labs) | Developers, product teams | Per million tokens. Opus-class $4 in and $20 out; GPT-6 Astra $10 and $60; average open-source token $0.13 | Sep 2026 |[^1] |
| Managed model access (Bedrock, Foundry) | Same developers, billed via the cloud | Cloud bill plus provisioned capacity. Fortune 500 Bedrock spend up nearly 7 times, token volume up nearly 17 times | Q3 2026 |[^9] |
| Analytics services (Fractal) | Enterprises and GCCs | Time and materials plus platform fees. FY25 revenue Rs 2,816.2 crore; listed 16 Feb 2026 at Rs 900 | FY25 |[^10] |

#### Four pricing meters, compared

Consumption pricing charges for compute actually used. It wins when workloads grow and loses when a finance team cannot forecast the bill. Seat pricing charges per named user, which is predictable but breaks when one agent does the work of ten humans. Token pricing charges for model input and output and has fallen fast at the low end: Menlo reports frontier labs cut small-model prices by 80 percent or more.[^1] Outcome pricing (pay per resolved ticket or per decision) is the hardest to sell because both sides must agree what counts as a result. Glean's own mix shows the drift, with a per-user base tier and consumption units layered on top.[^11]

#### Benchmarks and bill shock

Net revenue retention above 120 percent is strong for infrastructure software. Snowflake sits at 126 percent and Palantir at 165 percent.[^2][^5] Gross margin tells you who is paying for inference. Snowflake guided product gross margin down to about 74 percent for the year because AI workloads carry lower margin, and Amplitude lost more than six points of non-GAAP gross margin in a year (calculated).[^3][^7]

Bill shock is measurable. Menlo's survey found average enterprise AI spend reached 4.7 times the 2025 level against a planned 1.9 times, while the median reached 2.2 times against 1.8 times planned.[^1] The gap between mean and median says a small group of heavy agent users drives overruns. For a PM the lesson is a design one: ship spend caps, per-team budgets and cost previews before you ship autonomy.

Per-unit economics for each model sit in the next section (Model P&Ls).

### Value chain and who captures value

**Value pools where data gravity or the system of record sits (storage, governance, the metric definition), while open formats and hyperscalers squeeze the layers that only compute or display.**

```diagram
type: tree
title: Data and AI value chain, source to decision
tree: |
  Sources and apps (ERP, CRM, payments, app events, documents)
    Ingestion and streaming (Fivetran, Airbyte, Confluent, cloud-native pipes)
    Storage and table formats (S3, ADLS, GCS, Apache Iceberg, Delta)
      Compute and warehouses (Snowflake, Databricks, BigQuery, Redshift, Fabric, ClickHouse)
        Semantic layer and governance (dbt, Unity Catalog, Polaris, Alation, Collibra)
          BI and analytics (Power BI, Tableau, Looker, ThoughtSpot, Mixpanel, Amplitude)
          AI models and agents (OpenAI, Anthropic, Gemini, Llama, Glean, Palantir AIP)
            Services (Fractal, Tredence, Accenture, forward-deployed engineers)
```

| Layer | Who captures margin | Squeeze |
|---|---|---|
| Ingestion | Pipeline vendors, thin | Cloud providers bundle zero-ETL links; open source (Airbyte) |
| Storage and formats | Hyperscalers (object storage) | Open table formats make storage a commodity and move the fight to the catalogue |
| Compute | Snowflake, Databricks, hyperscaler warehouses | Each hyperscaler sells its own warehouse and pushes price down |
| Semantic layer and governance | Whoever owns the catalogue and metric definitions | Standards (Iceberg, open catalogues) lower lock-in but raise the value of the catalogue |
| BI | Microsoft (bundled with Microsoft 365 and Fabric) | Free or cheap tiers; text-to-SQL chat lowers the value of dashboards |
| Models and agents | Frontier labs, then app vendors | Open models at 4 percent of spend but 19 percent of tokens |
| Services | Large integrators and AI-led services firms | Agents erode junior billable hours; forward-deployed engineering moves in-house |

#### Where open source and hyperscalers squeeze

Open table formats let one copy of data serve several engines, so a customer can move compute without moving data. That is why Snowflake and Databricks both court Iceberg and why each built a catalogue (Polaris, Unity). Hyperscalers squeeze from below: the three clouds booked roughly $110 billion in one quarter (AWS $46.0B, Azure $33.2B, Google Cloud $30.7B; calculated) and sell their own warehouses, models and BI next to the independents.[^9][^12][^13]

Open source also squeezes models. Chinese open-weight families took 89 percent of open-source model spend in Menlo's data, yet open source as a whole is only 4 percent of spend.[^1] The squeeze is real on price and volume and weak on revenue, because buyers still pay for the frontier.

Databricks and Snowflake still win by owning workflow. Menlo found incumbents hold 88 percent of data science application spend, so the data platforms are the "system of record" that AI apps must fit inside.[^1]

### Path of an enterprise AI agent from pilot to production

**Agents die between the demo and the audit, so each step needs an owner who says no.**

```diagram
type: flow
title: Path of an enterprise AI agent from pilot to production
steps:
  - Pick a job | One workflow with a named owner and a baseline cost, for example resolving a claims query or answering a sales question.
  - Prove on real data | The team connects the agent to live tables through the catalog, with a golden set of questions and known answers.
  - Fix identity and access | The agent gets its own identity and least-privilege access, so it cannot read what the user cannot.
  - Set cost and quality gates | Budget caps, model routing, trace logging and an accuracy bar decide what may go live.
  - Pilot with humans in the loop | A small group uses it, a reviewer checks outputs, and every wrong answer lands in the eval set.
  - Run in production | Monitoring tracks cost per task, accuracy and escalation rate, and a rollback path exists.
```

The numbers explain why the middle steps matter. An MIT NANDA report (dated July 2025: more than 300 public AI initiatives reviewed, 52 organisations interviewed and 153 senior leaders surveyed) said 95 percent of generative AI pilots show little or no measurable profit and loss impact.[^14] Treat that as a headline with thin method detail: success was defined by profit and loss effect, and this account of it is secondhand. A different survey, Menlo Ventures' (495 US enterprise AI decision-makers, Nov 2025), found 47 percent of enterprise AI deals reach production against 25 percent for traditional software.[^15] The two numbers measure different things (profit impact versus deal reaching production), so quote both and name the definition. Menlo also says 76 percent of AI use cases were bought rather than built in 2025, against 53 percent in 2024.[^15]

Identity is the newest gate. Microsoft's Agent 365, generally available since Build in June 2026, gives each agent its own persistent identity and spans AWS, Google and Azure.[^16] Palantir shows the other path: sell through a platform where data, permissions and workflow already sit, and net dollar retention reached 165 percent in Q3 2026, with 212 deals of at least $1 million closed.[^17]

### Path of a metric from event to dashboard

**A metric is a chain of five handoffs, and the number goes wrong at the handoff where nobody owns the definition.**

```diagram
type: flow
title: Path of a metric from event to dashboard
steps:
  - Event fires | An app or server sends "order placed" with properties, and a missing or renamed field here breaks everything below.
  - Ingest and land | The event reaches the warehouse or product analytics store, where late, duplicate or blocked events (consent, ad blockers) distort counts.
  - Transform | Pipelines join, deduplicate and filter, and a changed join key or timezone shifts totals silently.
  - Define in the semantic layer | One agreed formula turns rows into "repeat order rate", and drift appears when teams define it twice.
  - Dashboard or agent answer | A chart or chat answer shows the number, and a stale cache or a text-to-SQL guess gives a different figure.
```

Four failure types come up in interviews. **Measurement:** tracking changed after a release, so the metric fell without behaviour changing. **Definition drift:** growth and finance both own "active customer" and report different counts. **Freshness:** a dashboard built on a failed nightly job still looks confident. **AI guessing:** a chat tool writes SQL against raw tables without the semantic layer, which is the Spider 2.0 gap again.[^18] A clean RCA answer rules out measurement and definition before it looks for a business cause. For minors' data, add a fifth: consent withdrawal removes events retroactively, so historic numbers can move.

### Market structure and shares

**Two independents (Databricks and Snowflake) and three hyperscalers split data platforms, Microsoft dominates BI by install base, and two labs hold 86 percent of enterprise model API spend.**

Most players do not disclose comparable figures, so read the table as a set of different measures, not a league table.

| Segment | Figure | Measure | As of | Chip |
|---|---|---|---|---|
| Databricks | Above $7B run-rate, above 80 percent growth, valued at $190B (about 27 times run-rate; calculated) | Company-stated run-rate | Aug 2026 |[^4] |
| Snowflake | $1.49B product revenue, 37 percent growth; full-year product growth guide 36 percent | Reported quarter | Jul 2026 |[^2] |
| Microsoft Fabric | More than 40,000 paid customers, up more than 60 percent; revenue not disclosed | Customer count | Jul 2026 |[^19] |
| BigQuery, Redshift | No standalone revenue disclosed by Google or AWS | Not disclosed | Nov 2026 |[^20] |
| BI | Power BI 27.1 percent, Tableau 18.3 percent, Looker 4.6 percent of tracked companies | Install base, vendor estimate, undated | 2026 |[^21] |
| Product analytics | Amplitude ARR $431M, over 5,100 paying customers; Mixpanel and PostHog revenue unverified | Company ARR | Sep 2026 |[^7] |
| Enterprise search | Glean about $300M ARR, valued at $7.2B | Reported ARR, last round 2025 | May 2026 |[^8] |
| Palantir | $2.31B quarterly revenue, up 96 percent; US commercial $984M passed US government $953M | Reported quarter | Sep 2026 |[^6] |
| Enterprise LLM API | Anthropic 55, OpenAI 31, Google 9 percent of spend | Menlo estimate | Sep 2026 |[^1] |
| Enterprise AI spend | $176.8B deployment, $102.5B model development | Menlo estimate | Sep 2026 |[^1] |
| Lab run-rates | Anthropic above $65B (end Jul 2026), OpenAI above $40B; may not be like-for-like | Bloomberg via trade press | Jul 2026 |[^22] |

The install-base numbers for BI count companies using a tool, not dollars, and 6sense does not date its page, so treat Power BI's lead as direction and not as share of revenue. The 2025 and 2026 Menlo totals also differ by definition: the 2025 report said $37 billion and the 2026 report restates 2025 as $33 billion after moving data-labelling vendors out of deployment.[^23][^1]

Full breakdowns: [Snowflake](#i13-data-analytics-enterprise-ai-companies~snowflake), [Databricks](#i13-data-analytics-enterprise-ai-companies~databricks), [ThoughtSpot](#i13-data-analytics-enterprise-ai-companies~thoughtspot), [Mixpanel and Amplitude](#i13-data-analytics-enterprise-ai-companies~mixpanel-and-amplitude), [Palantir](#i13-data-analytics-enterprise-ai-companies~palantir), [Glean](#i13-data-analytics-enterprise-ai-companies~glean) and [Enterprise LLM platforms](#i13-data-analytics-enterprise-ai-companies~enterprise-llm-platforms-openai-anthropic-bedroc). [Short cards](#i13-data-analytics-enterprise-ai-companies~short-cards) for 6 more.

#### Chart: size of the players

<figure class="chart"><figcaption><b>Annualised revenue run-rates, latest disclosed period (USD billion)</b> <em>USD billion</em><span class="cs"> Run-rates are not like-for-like: Databricks is company-stated run-rate, Palantir and Snowflake are calculated (latest quarter revenue x 4), Amplitude and Glean are ARR; Glean rests on one reported source. As of Aug to Nov 2026.[^24][^4][^2][^7][^8]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Annualised revenue run-rates, latest disclosed period (USD billion) (USD billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">2.50</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">5.00</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">7.50</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">10.00</text><text class="ax" x="146" y="45.0" text-anchor="end">Palantir (Q3 2026 x4)</text><rect class="bar s1" x="152" y="24.9" width="451.4" height="30.7"/><text class="vl" x="607.4" y="44.0">9.25</text><text class="ax" x="146" y="91.0" text-anchor="end">Databricks (Aug 2026)</text><rect class="bar s1" x="152" y="70.9" width="341.6" height="30.7"/><text class="vl" x="497.6" y="90.0">7.00</text><text class="ax" x="146" y="137.0" text-anchor="end">Snowflake product (FQ2 FY27 x4)</text><rect class="bar s1" x="152" y="116.9" width="291.3" height="30.7"/><text class="vl" x="447.3" y="136.0">5.97</text><text class="ax" x="146" y="183.0" text-anchor="end">Amplitude ARR (Sep 2026)</text><rect class="bar s1" x="152" y="162.9" width="21.0" height="30.7"/><text class="vl" x="177.0" y="182.0">0.43</text><text class="ax" x="146" y="229.0" text-anchor="end">Glean ARR (reported May 2026)</text><rect class="bar s1" x="152" y="208.9" width="14.6" height="30.7"/><text class="vl" x="170.6" y="228.0">0.30</text></svg></figure>

#### Chart: Snowflake is accelerating

<figure class="chart"><figcaption><b>Snowflake product revenue per quarter (USD billion)</b> <em>USD billion</em><span class="cs"> Quarters end 31 Jul 2025 to 31 Jul 2026. Growth was 37 percent in the latest quarter, the third straight quarter of acceleration. As of 2 Sep 2026.[^25][^2]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Snowflake product revenue per quarter (USD billion) (USD billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">0.38</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">0.75</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">1.12</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1.50</text><text class="ax" x="113.0" y="264" text-anchor="middle">FQ2 FY26</text><rect class="bar s1" x="70.3" y="80.9" width="83.9" height="167.1"/><text class="vl" x="112.2" y="76.9" text-anchor="middle">1.09</text><text class="ax" x="235.0" y="264" text-anchor="middle">FQ3 FY26</text><rect class="bar s1" x="192.3" y="70.4" width="83.9" height="177.6"/><text class="vl" x="234.2" y="66.4" text-anchor="middle">1.16</text><text class="ax" x="357.0" y="264" text-anchor="middle">FQ4 FY26</text><rect class="bar s1" x="314.3" y="59.9" width="83.9" height="188.1"/><text class="vl" x="356.2" y="55.9" text-anchor="middle">1.23</text><text class="ax" x="479.0" y="264" text-anchor="middle">FQ1 FY27</text><rect class="bar s1" x="436.3" y="43.5" width="83.9" height="204.5"/><text class="vl" x="478.2" y="39.5" text-anchor="middle">1.33</text><text class="ax" x="601.0" y="264" text-anchor="middle">FQ2 FY27</text><rect class="bar s1" x="558.3" y="19.2" width="83.9" height="228.8"/><text class="vl" x="600.2" y="15.2" text-anchor="middle">1.49</text></svg></figure>

#### Chart: who wins enterprise model spend

<figure class="chart"><figcaption><b>Enterprise LLM API share of spend, Menlo Ventures estimates (percent)</b> <em>percent</em><span class="cs"> Menlo's 2024 point is stated only for Anthropic (24 percent), so the line skips 2024. Menlo is an Anthropic investor and a US survey of about 400 buyers; treat shares as one estimate. Published 3 Nov 2026 (2026 values) and Dec 2025 (2023 and 2025 values).[^1][^23]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Enterprise LLM API share of spend, Menlo Ventures estimates (percent) (percent)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">15</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">30</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">45</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">60</text><text class="ax" x="52.0" y="264" text-anchor="middle">2023</text><text class="ax" x="357.0" y="264" text-anchor="middle">2025</text><text class="ax" x="662.0" y="264" text-anchor="middle">2026</text><polyline class="ln s1" fill="none" points="52.0,202.0 357.0,94.7 662.0,37.2"/><circle class="dot s1" cx="662.0" cy="37.2" r="3.5"/><text class="vl" x="656.0" y="29.2" text-anchor="end">55</text><polyline class="ln s2" fill="none" points="52.0,56.3 357.0,144.5 662.0,129.2"/><circle class="dot s2" cx="662.0" cy="129.2" r="3.5"/><text class="vl" x="656.0" y="121.2" text-anchor="end">31</text><polyline class="ln s3" fill="none" points="52.0,221.2 357.0,167.5 662.0,213.5"/><circle class="dot s3" cx="662.0" cy="213.5" r="3.5"/><text class="vl" x="656.0" y="205.5" text-anchor="end">9</text></svg><div class="lg"><span><i class="sw s1"></i>Anthropic</span><span><i class="sw s2"></i>OpenAI</span><span><i class="sw s3"></i>Google</span></div></figure>

Read the share chart with care. Menlo is an investor in Anthropic and surveys about 400 US buyers.[^1] Google's drop from 21 to 9 percent, in Menlo's account, reflects spend skewing to cheaper Flash models, not lost usage. Cloud earnings point the other way for Google overall: Google Cloud revenue grew 103 percent to $30.7B with a $561B backlog.[^13] The two views fit together if Google wins volume and the labs win premium per-token spend.

Moves this quarter: Microsoft Azure grew 48 percent and Microsoft Cloud reached $63.9B (Fabric, Power BI, Foundry, Azure OpenAI).[^12] AWS grew 39 percent with Bedrock cited as a driver, and Google Cloud's growth doubled the prior pace.[^9][^26]

### Rules and regulators

**Five rule sets move the product roadmap: India's privacy law and its phased rules, the EU AI Act (now delayed for high-risk uses), a US fight between federal preemption and state laws, copyright settlements for training data, and cross-border and sovereignty limits.**

| Rule | What it does for this industry | Status and date |
|---|---|---|
| India DPDP Act and Rules 2025 | Consent, notice, breach reporting in 72 hours, verifiable parental consent for children, no tracking of children, one-year log retention | Notified 13 Nov 2025; consent managers from 13 Nov 2026; main duties 13 May 2027[^27] |
| RBI FREE-AI report | 26 recommendations for AI in finance, including board-approved AI policy, red teaming for high-risk AI and incident reporting | Report released Aug 2025, a framework and not a binding rule[^28][^29] |
| SEBI AI/ML | Consultation proposes model governance, testing and disclosure; regulated entities stay responsible for AI outputs | Consultation 20 Jun 2025[^29] |
| CERT-In directions | Report incidents within 6 hours; keep logs 180 days inside India | Issued 28 Apr 2022[^30] |
| EU GDPR and ePrivacy | Cookie consent and analytics need valid consent; CNIL fined Google 325 million euros on 1 Sep 2025 | In force; fines continue[^31] |
| EU-US Data Privacy Framework | Lets EU data flow to certified US firms | Upheld 3 Sep 2025; appeal to the Court of Justice lodged 31 Oct 2025, undecided as of Dec 2025[^32] |
| Export controls | US licences for advanced chips eased to case-by-case in Jan 2026 with a 25 percent tariff on some imports | Effective 15 Jan 2026[^33] |

India context for these: RBI's 2018 rule that payment data be stored only in India still shapes Razorpay and PhonePe data stacks <span class="badge unconfirmed">Unconfirmed</span>, and the DPDP Rules let the government restrict transfers by significant data fiduciaries.[^27] The IndiaAI Mission was approved with Rs 10,371.92 crore in March 2024 and later reported 38,000 GPUs online, which is the sovereign compute that Sarvam and Indian GCCs draw on.[^34][^35] One report says a US order in June 2026 forced a US lab to block foreign-national access to two of its models, which is the clearest case of why sovereign options matter to India.[^34] <span class="badge unconfirmed">Unconfirmed</span>

Sovereign cloud pressure shows up in contracts: buyers ask for in-region processing, zero data retention and indemnity. Specific launch dates for hyperscaler sovereign regions were not confirmed in this research, so none are stated here.

### The last 24 months

**The big moves since late 2024 are money flowing to Databricks and the model vendors, consolidation of the old data stack, two breaches that came through credentials and connected apps, and a Microsoft Azure that is growing faster than anyone else's.** Newest first.

- **Nov 2026, Palantir (the [payments and UPI](#i01-payments-upi) brief3 card).** Q3 revenue was $2.31 billion, up 96%, and US commercial revenue ($984M) passed US government ($953M) for the first time.[^6][^36] It is the proof point every "AI on your data" pitch is compared to.
- **13 Nov 2026, India DPDP Rules: consent-manager provisions take effect.** Rule 4 starts a year after notification; most other duties start 13 May 2027.[^37] Affects Razorpay, PhonePe, Flipkart, Tata 1mg and Cars24, who all hold consumer data and sit near consent flows (calculated here: this is days away, not months).
- **28 Oct 2026, Microsoft FY27 Q1.** Azure grew 48% to $33.2B, Fabric passed 44,000 paying customers (up more than 50%), and Foundry revenue more than tripled.[^38] **Affects Microsoft directly** (Fabric, Power BI, Azure OpenAI, Foundry). Secondary article; confirm against the Microsoft 10-Q before quoting. <span class="badge unconfirmed">Unconfirmed</span>
- **28 Oct 2026, Google Cloud Q3.** One article reports Cloud revenue of $30.7B, up 103%, with a $561B backlog.[^39] <span class="badge unconfirmed">Unconfirmed</span> **Affects Google** (BigQuery, Vertex, Gemini). The growth rate looks very high; check the Alphabet release before using it.
- **29 Oct 2026, Amazon Q3.** AWS revenue was $46B, up 39%; 2026 company capex is guided near $220B.[^40] **Affects Amazon** (Bedrock, Redshift).
- **Sep 2026, Snowflake FQ2 FY27 (quarter to 31 Jul).** Product revenue $1.49B, up 37%, net revenue retention 126%, full-year product guide raised to $6.07B.[^2] FQ3 FY27 is due late Nov, so these are the latest numbers.
- **Sep 2026, Anthropic.** One report puts its annualised revenue above $100B and an IPO targeted for November at about $2 trillion.[^41] <span class="badge unconfirmed">Unconfirmed</span> Single secondary source; the company has not confirmed it here.
- **Aug 2026, Databricks.** $5B raised at a $190B valuation, run-rate above $7B, growth above 80%, Lakebase above $100M run-rate.[^4] **IPO status: none filed.** The CEO has called 2026 a bad year to list and said 2027 is the earliest.[^42]
- **Jun 2026, Sarvam.** $234M Series B at $1.5B, led by HCLTech.[^43] <span class="badge unconfirmed">Unconfirmed</span>
- **1 Jun 2026, Fivetran and dbt Labs complete their merger.**[^44] Changes who owns the transformation layer your Flipkart or Razorpay analysts use.
- **May 2026, EU deal to delay AI Act high-risk rules** from August 2026 to December 2027 (standalone systems) and August 2027 to August 2028 (embedded in products). It entered into force on 27 Jul 2026.[^45]
- **Feb 2026, Fractal IPO.** Priced at ₹900 a share.[^46] Also Snowflake's roughly $600M Observe deal, reported single-source.[^47] <span class="badge unconfirmed">Unconfirmed</span>
- **Dec 2025.** Databricks Series L at $134B on a $4.8B run-rate; Menlo's report put 2025 enterprise gen AI spend at $37B.[^48][^15]
- **18 Nov 2025, Salesforce completes Informatica.**[^49]
- **Aug 2025, Salesloft Drift.** Stolen OAuth tokens let an attacker pull data from Salesforce instances; Google reported over 700 organisations affected via a secondary count.[^50][^51]
- **Jun 2025, Meta takes 49% of Scale AI** for a reported $14.3B at about $29B valuation; Google, its largest customer, planned to leave.[^52][^53]
- **Apr to Jun 2024, Snowflake customer breaches.** About 165 organisations were notified; the accounts lacked MFA and Snowflake's platform itself was not breached.[^54]

<figure class="chart"><figcaption><b>Databricks revenue run-rate at each funding announcement</b> <em>USD billion</em><span class="cs"> Databricks revenue run-rate, USD billion, as announced by the company on 16 Dec 2025, 9 Feb 2026 and 13 Aug 2026 (valuations $134B, $134B, $190B). Run-rate is annualised, not recognised revenue.[^48][^55][^4]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Databricks revenue run-rate at each funding announcement (USD billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">2.0</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">4.0</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">6.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">8.0</text><text class="ax" x="153.7" y="264" text-anchor="middle">Dec 2025</text><rect class="bar s1" x="82.5" y="110.0" width="140.8" height="138.0"/><text class="vl" x="152.9" y="106.0" text-anchor="middle">4.8</text><text class="ax" x="357.0" y="264" text-anchor="middle">Feb 2026</text><rect class="bar s1" x="285.8" y="92.8" width="140.8" height="155.2"/><text class="vl" x="356.2" y="88.8" text-anchor="middle">5.4</text><text class="ax" x="560.3" y="264" text-anchor="middle">Aug 2026</text><rect class="bar s1" x="489.2" y="46.8" width="140.8" height="201.2"/><text class="vl" x="559.6" y="42.8" text-anchor="middle">7.0</text></svg></figure>

<figure class="chart"><figcaption><b>Snowflake quarterly product revenue, Q2 FY26 to Q2 FY27</b> <em>USD billion</em><span class="cs"> Snowflake product revenue by quarter, USD billion. As of quarter ended 31 Jul 2026 (reported 2 Sep 2026); Q3 FY27 not yet reported.[^25][^2]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Snowflake quarterly product revenue, Q2 FY26 to Q2 FY27 (USD billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">0.38</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">0.75</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">1.12</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1.50</text><text class="ax" x="113.0" y="264" text-anchor="middle">Q2 FY26 (Jul 2025)</text><rect class="bar s1" x="70.3" y="80.9" width="83.9" height="167.1"/><text class="vl" x="112.2" y="76.9" text-anchor="middle">1.09</text><text class="ax" x="235.0" y="264" text-anchor="middle">Q3 FY26</text><rect class="bar s1" x="192.3" y="70.1" width="83.9" height="177.9"/><text class="vl" x="234.2" y="66.1" text-anchor="middle">1.16</text><text class="ax" x="357.0" y="264" text-anchor="middle">Q4 FY26</text><rect class="bar s1" x="314.3" y="59.4" width="83.9" height="188.6"/><text class="vl" x="356.2" y="55.4" text-anchor="middle">1.23</text><text class="ax" x="479.0" y="264" text-anchor="middle">Q1 FY27</text><rect class="bar s1" x="436.3" y="44.1" width="83.9" height="203.9"/><text class="vl" x="478.2" y="40.1" text-anchor="middle">1.33</text><text class="ax" x="601.0" y="264" text-anchor="middle">Q2 FY27 (Jul 2026)</text><rect class="bar s1" x="558.3" y="19.5" width="83.9" height="228.5"/><text class="vl" x="600.2" y="15.5" text-anchor="middle">1.49</text></svg></figure>



### India versus global

**India is a buyer and talent market first, a model-builder second, and DPDP is about to turn data handling into a product requirement.** The global story is platforms and frontier models. The Indian story is who runs them and for whom.

- **GCCs are the big Indian buyers.** Nasscom and Zinnov count 2,117 centres, $98.4B FY26 revenue and 2.36M staff; more than 1,200 have embedded AI and ML.[^56] A GCC buys Snowflake, Databricks and Fabric for its parent and for itself, so enterprise sales to India is often a global deal signed elsewhere.
- **Fractal listed and slid.** It priced at ₹900 and closed ₹728.40 on 23 Oct 2026, about 19% below issue (calculated).[^57] Fractal is also one of twelve IndiaAI foundation-model teams, with ₹137.91 crore of compute support.[^58] The market has not paid a premium for services-heavy analytics.
- **IndiaAI Mission** has a ₹10,372 crore outlay, over 38,000 GPUs onboarded and twelve model teams; Sarvam's support is ₹246.72 crore.[^58] Sarvam sells speech, translation and agents across 22 languages.[^59] <span class="badge unconfirmed">Unconfirmed</span>
- **CleverTap and MoEngage are the Indian engagement and CDP vendors.** MoEngage raised $180M in Dec 2025, about 45% of revenue from India and Southeast Asia, with an IPO "in a couple of years".[^60] CDPs are the [ad tech](#i15-adtech-martech) brief.
- **DPDP.** Notified 13 Nov 2025; consent managers from 13 Nov 2026; notice, consent, security, breach and cross-border rules from 13 May 2027; Significant Data Fiduciaries get an Indian DPO, an independent auditor and possible localisation of named data categories.[^37] Data residency becomes a feature request on every platform sold here.
- **Services-heavy analytics.** Fractal, Mu Sigma, Tredence, LatentView and Sigmoid sell people plus platform. The unit economics differ from software: revenue per head, not gross margin per query. The research did not source their current numbers.

### Open fights and where moats are real or weak

**Moats are real where switching costs are physical (data gravity, governance, workflows) and weak where the product is a thin layer over someone else's model.**

<figure class="chart"><figcaption><b>Palantir quarterly revenue, Q3 2025 vs Q3 2026</b> <em>USD billion</em><span class="cs"> Palantir total revenue for the quarter ended 30 Sep, USD billion, reported 2 Nov 2026 (up 96% year on year).[^6][^36]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Palantir quarterly revenue, Q3 2025 vs Q3 2026 (USD billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">0.62</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">1.25</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">1.88</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">2.50</text><text class="ax" x="204.5" y="264" text-anchor="middle">Q3 2025</text><rect class="bar s1" x="97.8" y="139.4" width="212.0" height="108.6"/><text class="vl" x="203.8" y="135.4" text-anchor="middle">1.18</text><text class="ax" x="509.5" y="264" text-anchor="middle">Q3 2026</text><rect class="bar s1" x="402.8" y="35.5" width="212.0" height="212.5"/><text class="vl" x="508.8" y="31.5" text-anchor="middle">2.31</text></svg></figure>

| Fight | Who is fighting | Real moat | Weak moat |
|---|---|---|---|
| Lakehouse vs warehouse | Databricks vs Snowflake | Governance catalog, ecosystem, sales motion | The storage format itself, now shared |
| Open table formats | Iceberg and Delta, Fabric OneLake | Catalog control | File layout |
| Bundling | Fabric vs Snowflake | Seat base, one bill | Feature depth |
| Model vendors go up-stack | Anthropic, OpenAI vs app vendors | Distribution, trust, evals | Wrappers |
| Semantic layer | BI vendors, warehouses, dbt | Metric definitions embedded in finance | A proprietary YAML |
| Enterprise search | Glean vs Copilot, Gemini | Connectors, permissions | Chat UI |
| Data labelling | Scale, Surge, Mercor | Expert networks | Commodity crowd labour |

- **Lakehouse vs warehouse is now a scale race.** Databricks says its warehousing product passed $1.5B run-rate, growing over 100%.[^4] Snowflake's FY27 product guide is $6.07B.[^2] Both are buying Postgres (Lakebase from the Neon deal, Snowflake via Crunchy Data), so the fight is moving to the operational database.[^61]
- **Bundling.** Microsoft and Snowflake ship OneLake interoperability that converts Iceberg metadata to Delta, so one copy serves both.[^62] That helps Snowflake on paper and Fabric in the budget meeting.
- **Model vendors going up-stack.** Menlo estimated 2025 enterprise LLM API share at Anthropic 40%, OpenAI 27%, Google 21%, by production usage, not contract value.[^15] It also found 76% of AI use cases are bought, not built.[^15] Agent products from the model vendors compete with the apps built on their APIs.
- **Enterprise search.** Glean reached $300M ARR (May 2026), up from $100M about 15 months earlier, at its last $7.2B valuation from June 2025.[^63] Its rivals own the identity and the inbox.
- **Data labelling.** The Meta deal made Scale non-neutral and customers moved. Surge was reported above $1B revenue in 2024.[^53] Reported, not audited.

### What PMs in this industry worry about

**The recurring worries are trust in the numbers, the size of the bill, and getting a pilot into production.**

- **Wrong answers with confidence.** Text-to-SQL and conversational BI fail when metric definitions drift. A wrong revenue number in a board deck costs more than a slow dashboard.
- **Bill shock.** Consumption pricing means a runaway query or an agent loop is a finance event. Snowflake itself says revenue depends on variable customer consumption.[^2]
- **Pilots that stall.** The MIT NANDA preliminary report said 95% of organisations saw no measurable return; it reviewed 300-plus initiatives, 52 interviews and 153 survey responses, was self-reported, and the authors call it a finding from a sample.[^64] The research did not find a counter-study.
- **Breaches through connections.** Both Snowflake 2024 and Drift 2025 were credential or token problems, not product exploits. Agents widen this: every connector is a token.
- **Regulation timing.** EU high-risk dates moved; India's are fixed.[^45]
- **Lock-in versus openness.** Customers want open formats and also want one vendor to be accountable.

### Metrics that matter

**Revenue metrics tell you if the platform is winning; adoption and trust metrics tell you why.** Public anchors: Snowflake net revenue retention 126% and 828 customers above $1M (Jul 2026)[^2]; Databricks net retention above 140% and 700-plus customers above $1M run-rate (Dec 2025)[^48]; Palantir US commercial revenue growth 148% (Q3 2026).[^6]

```diagram
type: tree
title: Driver tree for a data platform
tree: |
  Net revenue retention of consumption
    Workloads in production
      New workloads onboarded per quarter
      Share of pilots that reach production
    Cost per workload
      Compute efficiency (credits per query)
      Storage and egress mix
    Governed data coverage
      Tables with owner and lineage
      Share of queries through the catalog
    Guardrails
      Bill-shock tickets per 1,000 accounts
      Security incidents from customer config
      Query error and wrong-answer reports
```

```diagram
type: tree
title: Driver tree for an enterprise AI product
tree: |
  Tasks completed correctly per active user per week
    Adoption
      Weekly active users over licensed seats
      Share of users with a connected data source
    Quality
      Accuracy on a fixed eval set
      Escalation to human rate
    Cost
      Cost per completed task
      Share of calls routed to cheaper models
    Guardrails
      Permission-leak incidents
      Hallucination reports in regulated use
      Gross margin after inference cost
```

### Strategic questions the industry faces

1. Does the lakehouse versus warehouse split still matter once both read open formats?
2. Does Microsoft bundling Fabric squeeze Snowflake and Databricks?
3. Do model vendors moving into agents and apps take budget from application vendors?
4. Who should own the semantic layer: the BI tool, the warehouse, or a neutral layer?
5. Can a standalone enterprise search company survive Copilot and Gemini Enterprise?
6. How should an Indian analytics or AI vendor compete with global platforms as DPDP bites?
7. How should consumption AI be priced so customers do not get bill shock?
8. Is independent data labelling a business after Meta bought half of Scale?

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. Lakehouse versus warehouse (strategy).**
- *Way in.* The interviewer tests whether you see that the technical wall is gone and the fight is about the catalog and workloads. Stance: it still matters, but as a go-to-market fight.
- *Breaks down with.* Options x criteria: cost, governance, skills, lock-in.

**Q2. Fabric bundling (strategy).**
- *Way in.* Tests whether you separate distribution from product depth. Stance: bundling wins the mid-market, not the heavy workloads.
- *Breaks down with.* Customer size tiers vs fit.

**Q3. Model vendors up-stack (strategy).**
- *Way in.* Tests platform-versus-partner risk. Stance: they take the horizontal agent, not the regulated vertical.
- *Breaks down with.* Wedge vs layer: where the vendor has no distribution.

**Q4. Semantic layer (strategy).**
- *Way in.* Tests whether you tie metric definitions to trust. Stance: neutral layer wins long term, the warehouse wins short term.
- *Breaks down with.* Consumers x definition owner.

**Q5. Enterprise search (strategy).**
- *Way in.* Tests incumbents versus specialists. Stance: Glean survives as a neutral layer for multi-suite companies.
- *Breaks down with.* Suite loyalty vs tool sprawl.

**Q6. Indian vendor versus global platforms (GTM).**
- *Way in.* Tests wedge thinking. Stance: win on language, residency and price where global vendors are thin.
- *Breaks down with.* Wedge, supply, demand, expand, measure.

**Q7. Pricing consumption AI (pricing).**
- *Way in.* Tests value versus cost. Stance: cap and forecast beat discounts.
- *Breaks down with.* Value per task minus cost per task, then a price band.

**Q8. Data labelling (strategy).**
- *Way in.* Tests neutrality. Stance: yes, but only for experts and evaluations.
- *Breaks down with.* Customer mix by lab.

### Feature and product stack {fold}

**Every vendor now sells the same four things (chat over data, agents, open table support, a governance plane), so a PM answer wins by naming the limit and the question behind each feature.**

Dates are launch or announcement dates; "preview" means not generally available. Vendor claims are marked as such.

- **Snowflake Intelligence** (Snowflake, GA 4 Nov 2025): enterprise agent that answers business questions over Snowflake data, running on partner models including Anthropic. Limits: vendor says up to 3x faster text-to-SQL, no independent test. PM question: who owns wrong answers when two users get different numbers?[^65]
- **Cortex AISQL and Cortex Code** (Snowflake, Nov 2025): AI functions inside SQL pipelines and an assistant in the UI. Limit: AI functions are metered like compute. PM question: how do you show a user the cost of a query before they press run?
- **Openflow** (Snowflake, enhanced Nov 2025): managed ingestion, with near-real-time Oracle change capture. PM question: do you win the pipeline, which is where lock-in starts?[^65]
- **Snowflake Postgres and Observe** (after Crunchy Data; Observe deal signed 8 Jan 2026, price not disclosed): a warehouse company moving into operational databases and observability. PM question: does a warehouse brand stretch to OLTP?[^66]
- **Genie One, Genie Ontology** (Databricks, DAIS 2026): an AI coworker on web and mobile, grounded in an ontology learned from 50+ connected apps. Generally available. PM question: who curates the ontology when it drifts?[^67]
- **Agent Bricks** (Databricks, expanded 16 Jun 2026): build, deploy and govern production agents; 100K+ agents built per the same summary. PM question: how many of those run daily?[^67]
- **Lakebase** (Databricks, GA in 2026): serverless Postgres for agent apps; passed $100M run-rate by 13 Aug 2026. PM question: will transaction workloads follow analytics workloads into a lakehouse vendor?[^4]
- **Unity Catalog and Unity AI Gateway** (Databricks): catalog with a Semantics layer, plus budgets, model routing and spend caps across AI vendors. Some policy features are in beta. PM question: is the catalog a product or the reason to stay?[^67]
- **BigQuery Conversational Analytics and Data Agents** (Google, GA, 22 Apr 2026): natural-language querying, plus Data Science and Data Engineering agents, a remote MCP server and managed Iceberg tables, all GA; BigQuery AI reaches 170+ foundation models. Fluid scaling claims up to 34 percent savings. PM question: do cheaper queries cut Google's revenue or win share?[^68]
- **Looker agents** (Google, Apr 2026): Conversational Analytics embedding is GA; Dashboard Agents, Agentic Workflows and a managed MCP server are preview. Can be published into Gemini Enterprise. PM question: does BI live inside the chat tool or beside it?[^69]
- **Fabric IQ, Foundry IQ and Agent 365** (Microsoft, Build, 2 to 3 Jun 2026): IQ layers for business data, knowledge and Microsoft 365 work are GA; Agent 365 governs agents across AWS, Google and Azure; Foundry Agent Service is GA. PM question: can one vendor police rivals' agents?[^16]
- **Power BI Copilot** (Microsoft): the research read no dated 2026 source, so this page gives no limits or numbers <span class="badge unconfirmed">Unconfirmed</span>. PM question: does a Copilot seat on top of a Power BI seat make sense to a CFO?
- **Tableau Next** (Salesforce, Tableau Conference, May 2026): MCP servers GA, Auto Knowledge Graph GA in July, Agentic Analytics Command Center in preview. Salesforce claims 95 percent accuracy for agent outputs (vendor claim). PM question: how do you audit that claim?[^70]
- **ThoughtSpot Spotter and Spotter agents** (ThoughtSpot: Spotter Nov 2024; SpotterViz, SpotterModel, SpotterCode announced 10 Dec 2025, GA early 2026): builds dashboards and semantic models from prompts; the company says "100% of our platform is agentic." No customer count was published in that article. PM question: with BI chat now a feature of every platform, what stays independent?[^71]
- **Amplitude AI agents** (Amplitude, 17 Feb 2026): a Global Agent plus Dashboard Monitoring, Session Replay, Web Experimentation and AI Feedback agents, and MCP into Claude, ChatGPT and Cursor; 4,500+ customers. PM question: if agents read the dashboard, who is the user?[^72]
- **Mixpanel AI and PostHog**: No dated 2026 launch was verified for either <span class="badge unconfirmed">Unconfirmed</span>. PM question: does warehouse-native analytics beat a hosted event store?
- **Palantir AIP** (Palantir): Q3 2026 revenue $2.313 billion, up 96 percent; US commercial up 148 percent to $984 million. Futurum credits post-training open-weight models on customer data ("Sovereign AI") for the jump. Bookings lagged: total contract value $2.918 billion, up 6 percent. PM question: is revenue growth outrunning bookings a warning?[^17][^36]
- **Glean agents** (Glean): $200 million ARR by Dec 2025, up from $100 million nine months earlier; last valued at $7.2 billion; contracts run one to three years. A later $300 million ARR figure appears in headlines but the research did not open it <span class="badge unconfirmed">Unconfirmed</span>. PM question: do Microsoft and Google bundle this away?[^73]
- **Amazon Bedrock AgentCore** (AWS, GA 13 Oct 2025): runtime with eight-hour windows, memory, gateway for MCP tools, identity, observability; nine regions including Mumbai; pay by consumption. PM question: Indian banks need data to stay in India, so which parts run in Mumbai?[^74]
- **Azure Foundry** (Microsoft): Foundry Agent Service GA at Build 2026; Claude Opus 4.8 and GPT-5.5 in the model router. A third-party summary of Microsoft's call reports 120,000 Foundry customers and revenue more than tripled <span class="badge unconfirmed">Unconfirmed</span>. PM question: does a router make models interchangeable and squeeze the labs?[^16][^38]
- **Google Vertex and Gemini Enterprise**: BigQuery's conversational agents can publish into Gemini Enterprise (preview). The research read no standalone Vertex or Gemini Enterprise numbers <span class="badge unconfirmed">Unconfirmed</span>. PM question: who owns the employee's front door, Gemini or Slack?[^68]
- **OpenAI enterprise API** (OpenAI): four GPT-6 family tiers priced from $0.10 to $10 per million input tokens, batch at half price, data residency at plus 10 percent, Scale Tier and reserved capacity through sales. PM question: do reserved-capacity deals lock customers or lock OpenAI into capacity risk?[^75]
- **Anthropic enterprise API** (Anthropic): Claude tiers from $0.10 to $8 per million input tokens, batch half price, US-only inference at 1.1x, cache reads at 5 to 10 percent of input price, managed agent sessions at $0.08 per session-hour. PM question: do you price tokens or finished tasks?[^76]

### Who the platform serves {fold}

**One platform has at least ten customers inside the same account, and each one fails the product in a different way.**

| Segment | Needs | Where it fails |
| --- | --- | --- |
| Data engineers | Reliable pipelines, cost control, open formats | Alert noise, bill surprises, schema drift |
| Analysts | Fast answers, trusted definitions | Metric definitions differ between dashboards; AI chat gives a second answer |
| Business users | Plain-language answers without SQL | Wrong number with confident tone; no way to check |
| Executives | One trusted number before a meeting | Stale dashboard, or two versions of revenue |
| Developers | APIs, SDKs, predictable cost | Rate limits, model changes, token bills in agent loops |
| CDOs and CIOs | Governance, audit, lock-in control | Shadow data, agent identity gaps, vendor sprawl |
| Kids and teens | Safe use of learning and gaming apps | Analytics tools collect events by default |
| Seniors | Simple, reassuring interfaces | Chat answers they cannot verify |
| Rural and Tier 2 and 3 users | Low bandwidth, local language, voice | Models weak in regional languages; data caps |
| SMBs | Cheap, quick, no data team | Usage bills hit before value does; skip platform for spreadsheets |
| Large enterprises | Security, SSO, regional hosting | Slow procurement, pilot sprawl |
| Government | Sovereign hosting, audit trail | Empanelment and residency delay launches |

**Minors and analytics under DPDP.** The Digital Personal Data Protection Rules were notified on 13 Nov 2025. Consent manager rules start 13 Nov 2026 (two days from today), and the core duties on fiduciaries start 13 May 2027. A child is anyone under 18, and a fiduciary needs verifiable consent from a parent or guardian before processing a child's data. Tracking or monitoring children is restricted, with exceptions such as child safety. Clinical and educational establishments get some exemptions, and it is unclear whether ed-tech firms count as educational institutions.[^77] For a product analytics tool this has a plain consequence: an event stream from a learning app for a 14-year-old is personal data about a child, so the customer must gate collection behind parental consent and the vendor must support deletion and field-level masking. Session replay and behavioural cohorts are the features at risk.

**Seniors, rural and Tier 2 and 3.** Data products reach these users through someone else's app: a bank, a health provider, a government service. The platform's job is to make the answer short, in the user's language, and checkable. Models are weaker in regional languages, and India is funding that gap: the IndiaAI Mission reports 38,000 GPUs onboarded, and replaced direct subsidies with a voucher model for access.[^78] (The subsidised hourly rate was not stated in the source checked.)

**GCCs and IT services.** India hosts 2,117 global capability centres with about 2.36 million staff and $98.4 billion revenue in FY26, according to a Nasscom and Zinnov study; over 1,200 have added AI and machine learning work.[^56] These centres are the buyers who actually build on Snowflake, Databricks and Fabric for parent companies, and the staff who run proofs of concept. They want enterprise features (private networking, audit logs), partner training and India regions. IT services firms resell and implement, which means a platform that is hard to deploy loses to one with a large partner bench.

**Enterprise versus government versus SMB.** Enterprises buy through committed-spend contracts and negotiate discounts. Government buys through empanelled routes and wants hosting in the country. SMBs rarely buy a warehouse; they use a spreadsheet, a BI tool with a built-in store, or a product analytics tool on a free tier. The PM trap is building for the CDO (the buyer) and forgetting the analyst (the daily user) and the business user (the one who stops trusting the numbers).

### Model P&Ls {fold}

**Data and enterprise AI make money in four different ways: consumption platforms keep about 70 cents of each dollar as gross profit but spend more than that on engineers and sellers, analytics subscriptions are limited by selling cost, a model lab keeps over 85 cents at gross level and then pays for training, and a platform with deployed engineers keeps 47 cents of GAAP operating profit.**

The four models below are representative, not any company's accounts. Models 1 and 2 are per $100 of revenue in the latest quarter filed (Snowflake, quarter ended 31 Jul 2026; Amplitude, Q3 2026). Model 3 uses Anthropic's nine months to 30 Sep 2026 from its S-1/A as the closest public view of a model lab; Model 4 uses Palantir's quarter ended 30 Sep 2026. Figures are as of 11 Nov 2026. Rounding can make a column add to 99.9 or 100.1.

#### Consumption data platform (proxy: Snowflake, cross-checked with Databricks; unit: $100 of product revenue)

**A consumption data platform keeps about 71 cents of each product dollar after paying the cloud provider and its own support staff, then spends more than that on engineers and sellers, so it loses money on a GAAP basis and earns about 16 cents only after stock pay is added back.**

Unit and base: $100 of Snowflake product revenue in FQ2 FY27 (quarter ended 31 Jul 2026), the latest quarter filed; FQ3 results are due in late November and were not out on 11 Nov 2026. Product revenue was $1,491.9M, up 37%, and total revenue was $1,546.8M, with the $54.9M difference being professional services[^2][^79]. Every figure below is GAAP unless it says non-GAAP, and shares are percent of product revenue, so they differ from the company's own percent-of-total-revenue figures (for example, non-GAAP operating margin is 15.3% of total revenue and 15.9 per $100 of product revenue, calculated). Rounding can make a column add to 99.9 or 100.1.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Product revenue** | **$100.0** | **100%** | Credits used x price per credit, plus terabytes stored x price per terabyte; customers pre-buy a capacity contract and draw it down | $1,491.9M, up 37%[^2] |
| Cloud provider compute and storage cost | -$21.8 | 21.8% | Virtual machine hours and object storage bought from AWS, Azure and Google Cloud, including GPUs for AI; falls per credit as engines get faster and as cloud discounts are negotiated | 75% of cost of product revenue (calculated from $434.4M)[^80][^79] |
| Other cost of product revenue | -$7.3 | 7.3% | Support staff, site reliability engineers, stock comp in cost of revenue, amortisation of acquired technology | $434.4M less the cloud share (calculated)[^79] |
| Professional services, net loss | -$1.4 | 1.4% | Services revenue of $54.9M less services cost of $75.7M; priced to land customers, not to earn | $54.9M and $75.7M[^79] |
| **Gross profit** | **$69.5** | **69.5%** | Revenue less the three cost lines; product gross margin alone is 70.9% GAAP and 74.7% non-GAAP | $1,036.7M of gross profit[^79][^2] |
| Research and development | -$38.0 | 38.0% | Engineers building the engine, Cortex AI and acquired products; fixed per release, so it falls as a share only when revenue grows faster | $567.5M[^79] |
| Sales and marketing | -$41.0 | 41.0% | Account executives, sales engineers, partner fees; cost of landing is paid first, expansion revenue arrives later | $611.6M[^79] |
| General and administrative | -$8.1 | 8.1% | Finance, legal, security, corporate overhead | $120.6M[^79] |
| **GAAP operating result** | **-$17.6** | **-17.6%** | Gross profit less the three operating lines | loss of $263.0M[^79] |
| Add back: stock comp and other non-cash | +$33.5 | 33.5% | Stock-based charges of $456.4M (30.6 per $100) plus acquired-intangible amortisation of $42.2M (2.8 per $100) and small items | $456.4M and $42.2M[^79] |
| **Non-GAAP operating profit** | **$15.9** | **15.9%** | GAAP result plus the add-back | $237.0M[^79] |
| Free cash flow (non-GAAP) | $5.6 | 5.6% | Operating cash flow less capex; held down in the quarter because deferred revenue fell by $278.6M as prepaid contracts were drawn down | $83.8M, 5.4% of total revenue[^79] |

<figure class="chart"><figcaption><b>Consumption data platform: $100 of product revenue to operating profit ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Snowflake FQ2 FY27 (quarter ended 31 Jul 2026), GAAP, per $100 of product revenue, as of 11 Nov 2026; the cloud provider split uses the 75% share of cost of product revenue reported in a 10-Q summary. Anchors:[^79][^2][^80]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Consumption data platform: $100 of product revenue to operating profit ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-30.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">30.0</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">60.0</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">90.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s1" x="59.8" y="49.5" width="39.9" height="157.3"/><text class="vl" x="79.7" y="45.5" text-anchor="middle">100.0</text><text class="ax" x="83.7" y="268" text-anchor="end" transform="rotate(-35 83.7 268)">Product revenue</text><rect class="bar s2" x="115.2" y="49.5" width="39.9" height="34.3"/><text class="vl" x="135.2" y="45.5" text-anchor="middle">-21.8</text><text class="ax" x="139.2" y="268" text-anchor="end" transform="rotate(-35 139.2 268)">Cloud provider cost</text><rect class="bar s2" x="170.7" y="83.8" width="39.9" height="11.5"/><text class="vl" x="190.6" y="79.8" text-anchor="middle">-7.3</text><text class="ax" x="194.6" y="268" text-anchor="end" transform="rotate(-35 194.6 268)">Other product cost</text><rect class="bar s2" x="226.1" y="95.3" width="39.9" height="2.2"/><text class="vl" x="246.1" y="91.3" text-anchor="middle">-1.4</text><text class="ax" x="250.1" y="268" text-anchor="end" transform="rotate(-35 250.1 268)">Services net loss</text><rect class="bar s1" x="281.6" y="97.5" width="39.9" height="109.3"/><text class="vl" x="301.5" y="93.5" text-anchor="middle">69.5</text><text class="ax" x="305.5" y="268" text-anchor="end" transform="rotate(-35 305.5 268)">Gross profit</text><rect class="bar s2" x="337.0" y="97.5" width="39.9" height="59.8"/><text class="vl" x="357.0" y="93.5" text-anchor="middle">-38.0</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">R&amp;D</text><rect class="bar s2" x="392.5" y="157.2" width="39.9" height="64.5"/><text class="vl" x="412.5" y="153.2" text-anchor="middle">-41.0</text><text class="ax" x="416.5" y="268" text-anchor="end" transform="rotate(-35 416.5 268)">Sales and marketing</text><rect class="bar s2" x="447.9" y="221.7" width="39.9" height="12.7"/><text class="vl" x="467.9" y="217.7" text-anchor="middle">-8.1</text><text class="ax" x="471.9" y="268" text-anchor="end" transform="rotate(-35 471.9 268)">G&amp;A</text><rect class="bar s1" x="503.4" y="206.8" width="39.9" height="27.7"/><text class="vl" x="523.4" y="202.8" text-anchor="middle">-17.6</text><text class="ax" x="527.4" y="268" text-anchor="end" transform="rotate(-35 527.4 268)">GAAP operating result</text><rect class="bar s3" x="558.9" y="181.8" width="39.9" height="52.7"/><text class="vl" x="578.8" y="177.8" text-anchor="middle">33.5</text><text class="ax" x="582.8" y="268" text-anchor="end" transform="rotate(-35 582.8 268)">Add back stock comp and other</text><rect class="bar s1" x="614.3" y="181.8" width="39.9" height="25.0"/><text class="vl" x="634.3" y="177.8" text-anchor="middle">15.9</text><text class="ax" x="638.3" y="268" text-anchor="end" transform="rotate(-35 638.3 268)">Non-GAAP operating profit</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $100.0 less $21.8, $7.3 and $1.4 is $69.5 of gross profit; $69.5 less $87.1 of operating cost is a GAAP loss of $17.6; adding back $33.5 gives $15.9 (calculated, checked with a script). The customer holds a revenue-retention view of the same business: net revenue retention was 126%, so a cohort that paid $100 a year earlier now pays $126, and 828 customers spend more than $1M a year, up 27%[^2]. Those 828 customers produce 68% of product revenue, which means the P&L above is mostly the P&L of its largest accounts[^80].

**What $100 of a customer's bill splits into.** Snowflake does not disclose the split of revenue between compute, storage and data transfer, and it says customers use "compute, storage, and/or data transfer resources" in varying mixes[^81]. Snowflake's own cost guide shows an illustrative account at $2 a credit and $23 a terabyte: 4,464 credits is $8,928 of compute and 65 TB is $1,495 of storage, so $100 of that bill is $85.7 of compute and $14.3 of storage (calculated)[^82]. This is a documentation example, not an average. On Snowflake's side, about $21.8 of every $100 it bills goes on to the hyperscaler that runs the machines (the table above), so the customer is paying a cloud provider twice in effect: once inside the Snowflake bill and once for any storage, egress and pipelines it runs in its own cloud account (assumption: no filing gives the second amount).

**Databricks cross-check.** Databricks is private and publishes no gross margin, so use it for shape, not for lines. It said it passed a $7B revenue run-rate in its July quarter, growing more than 80%, with positive adjusted free cash flow over the last 12 months, more than 1,000 customers above $1M and more than 100 above $10M[^4]. SaaStr reports net retention last disclosed above 140% and quotes CEO Ali Ghodsi on CNBC saying margins are shrinking because "The agents are generating way more queries"[^83]. Snowflake's own CFO linked the lower 74% product margin guide to AI workloads that carry less margin today[^80]. Both platforms are therefore taking the same trade: agent traffic raises revenue and cloud cost together.

**Cost and revenue functions.**
- Revenue = (credits used x price per credit) + (terabytes stored x price per terabyte). A prepaid capacity contract fixes the commitment; consumption beyond it is billed at the same rates, so revenue follows customer workload, not seats.
- Cloud cost per $100 = (cloud cost per credit / price per credit) x 100. It is variable and moves with the cloud contract: Snowflake warns its margins depend on prices negotiated with providers and that it pays a shortfall if it misses minimum commitments[^81].
- Sales and marketing is a step cost paid up front: it buys a land, and net revenue retention of 126% is what pays it back. A point of retention is worth more than a point of new logos once the base is large.
- Gross margin = revenue mix x margin by product. A higher AI share lowers it until inference becomes cheaper per unit; the company links its 74% guide to that mix.

**Where it leaks.**
- Bill shock: a warehouse left running or a query that scans too much burns credits with no warning, and the customer finance team sees it after the month ends. The line hit is product revenue (the customer will cut usage or negotiate), and the person hurt is the data engineer who owns the account.
- Cloud cost on AI workloads: third-party cloud cost rose by $113.6M inside cost of product revenue in the quarter, partly for GPUs and inference[^80]. The line hit is cloud provider cost; shareholders feel it as a lower margin guide.
- Stock pay: $30.6 of every $100 is stock-based charges, so the 15.9 non-GAAP profit is a 17.6 loss on a GAAP basis. The line hit is operating cost; existing shareholders are diluted.
- Services run at a loss: $1.4 per $100 net, rising if implementations grow. The line hit is professional services; the buyer gets help below cost.
- Concentration: 828 accounts supply 68% of revenue, so one large customer moving workloads to a rival engine or to open table formats on its own storage hits the revenue line hard.

**Probe in a case.**
- Cloud cost line: ask what share of cost of revenue is third-party cloud, how much is committed versus on-demand, and cost per credit by region. In India, ask whether Mumbai or Hyderabad capacity costs more and whether data-residency rules force duplicate regions (assumption that this is a likely follow-up).
- Revenue line: ask how much revenue is capacity contract versus on-demand, and how much of the contract goes unused. Unused contract is the first sign of a renewal downsell.
- Net revenue retention (126%): ask for it by cohort and by size band, and whether it is driven by existing workloads growing or by new AI products being added.
- Sales and marketing line: at 41.0 per $100, ask what payback period the 126% retention implies, and what a cut in new-logo spend would do to growth.
- Gross margin: ask for product gross margin by workload (classic SQL, data engineering, AI inference). A case answer that assumes one blended margin is incomplete.
- Stock comp: ask for GAAP and non-GAAP side by side before agreeing the business is profitable.

#### Analytics and BI seat subscription (proxy: Amplitude, cross-checked with Power BI Pro, ThoughtSpot and Mixpanel list prices; unit: $100 of subscription revenue)

**An analytics subscription keeps 67 cents of each dollar after hosting and support, but selling it costs 44 cents and building it another 30, so the business loses 22 cents on a GAAP basis and earns about 5 cents only after stock pay is added back; the sales line, not the cloud bill, is where margin is lost.**

Unit and base: $100 of Amplitude revenue in Q3 2026 (quarter ended 30 Sep 2026), the latest 10-Q. Revenue was $110.6M, up 25%, and annual recurring revenue was $431M, up 24%[^7]. Amplitude's revenue is almost entirely subscription, so revenue and subscription revenue are used as one line (assumption: the release reports a single revenue line). Amplitude sells by event volume and plan, not by seat, and does not report seats. The seat-year view uses Power BI Pro, a public per-user list price of $14 a month, or $168 a year (calculated)[^84], and the P&L is scaled to it below. Rounding can make a column add to 99.9 or 100.1.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Subscription revenue** | **$100.0** | **100%** | Paying accounts x average contract value; plan tier, event volume and add-ons such as session replay, experiment and AI agents | $110.6M, up 25%; ARR $431M[^7] |
| Cost of revenue | -$32.8 | 32.8% | Cloud hosting of event data, customer support and success staff, stock comp and acquired-technology amortisation; the company does not split it | $36.3M, gross margin 67.2% against 73.9% a year earlier[^7][^85] |
| **Gross profit** | **$67.2** | **67.2%** | Revenue less cost of revenue; non-GAAP gross margin is 69.6% | $74.4M[^7] |
| Research and development | -$30.3 | 30.3% | Engineers on analytics, experimentation and AI agents; largely fixed per release | $33.5M[^7] |
| Sales and marketing | -$43.6 | 43.6% | Sales reps, marketing, commissions, customer success tied to renewals; the largest cost after the product itself | $48.3M[^7] |
| General and administrative | -$15.6 | 15.6% | Finance, legal, security, compliance, public-company cost | $17.2M[^7] |
| **GAAP operating result** | **-$22.3** | **-22.3%** | Gross profit less three operating lines | loss of $24.6M[^7] |
| Add back: stock comp and other non-cash | +$27.4 | 27.4% | Stock-based compensation and payroll tax of $28.8M, acquired-intangible amortisation $1.2M, software impairment $0.3M | $28.8M, $1.2M, $0.3M[^7] |
| **Non-GAAP operating profit** | **$5.1** | **5.1%** | GAAP result plus the add-back | $5.7M, 5.1% margin[^7] |
| Free cash flow | $5.2 | 5.2% | Operating cash flow less capex and capitalised software; helped by annual prepayment in deferred revenue | $5.8M, 5.2% margin[^7] |

<figure class="chart"><figcaption><b>Analytics seat subscription: $100 of revenue to operating result ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Amplitude Q3 2026 (quarter ended 30 Sep 2026), per $100 of revenue, as of 11 Nov 2026. Anchors:[^7][^85]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Analytics seat subscription: $100 of revenue to operating result ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-40.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">40.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">80.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0" stroke-width="1.5"/><rect class="bar s1" x="61.5" y="47.5" width="48.8" height="147.5"/><text class="vl" x="85.9" y="43.5" text-anchor="middle">100.0</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Revenue</text><rect class="bar s2" x="129.3" y="47.5" width="48.8" height="48.4"/><text class="vl" x="153.7" y="43.5" text-anchor="middle">-32.8</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Cost of revenue</text><rect class="bar s1" x="197.0" y="95.9" width="48.8" height="99.1"/><text class="vl" x="221.4" y="91.9" text-anchor="middle">67.2</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Gross profit</text><rect class="bar s2" x="264.8" y="95.9" width="48.8" height="44.7"/><text class="vl" x="289.2" y="91.9" text-anchor="middle">-30.3</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">R&amp;D</text><rect class="bar s2" x="332.6" y="140.6" width="48.8" height="64.3"/><text class="vl" x="357.0" y="136.6" text-anchor="middle">-43.6</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Sales and marketing</text><rect class="bar s2" x="400.4" y="204.9" width="48.8" height="23.0"/><text class="vl" x="424.8" y="200.9" text-anchor="middle">-15.6</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">G&amp;A</text><rect class="bar s1" x="468.2" y="195.0" width="48.8" height="32.9"/><text class="vl" x="492.6" y="191.0" text-anchor="middle">-22.3</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">GAAP operating result</text><rect class="bar s3" x="535.9" y="187.5" width="48.8" height="40.4"/><text class="vl" x="560.3" y="183.5" text-anchor="middle">27.4</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">Add back stock comp and other</text><rect class="bar s1" x="603.7" y="187.5" width="48.8" height="7.5"/><text class="vl" x="628.1" y="183.5" text-anchor="middle">5.1</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Non-GAAP operating profit</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $100.0 less $32.8 is $67.2 of gross profit; $67.2 less $89.5 of operating cost is a GAAP loss of $22.3; adding back $27.4 gives $5.1 (calculated, checked with a script). Dollar-based net retention was 103% at quarter end and 104% on a trailing 12-month basis, so a cohort grows only 3 to 4 percent a year before new logos[^7]. There were 855 customers above $100,000 of ARR, up 31% from 653 a year earlier[^85].

**List-price cross-checks.** Seat pricing sets the ceiling a BI buyer expects. Power BI Pro is $14 per user a month paid yearly and Premium Per User is $24[^84]. ThoughtSpot lists Essentials from $25 per user a month and Pro from $50 per user a month, both billed annually, plus a usage option from $0.10 a credit[^86]. Mixpanel is free to 1M events a month and sells by event volume; its annual table shows 1.5M events for $100 a month[^87]. Per user a year that is $168 for Power BI Pro, $300 for ThoughtSpot Essentials and $600 for ThoughtSpot Pro (calculated). Applied to a $168 seat, Amplitude's shape would spend about $55 on cost of revenue and $73 on sales and marketing (calculated). Power BI avoids most of that sales cost because Microsoft sells it inside a bundle with Microsoft 365 and Fabric (assumption on the mechanism), which is why a standalone vendor cannot match the list price.

**Cost and revenue functions.**
- Revenue = paying accounts x contract value. Contract value rises with plan tier and event volume, so revenue follows data volume and add-ons, not headcount of viewers; that is why retention sits near 103%.
- Cost of revenue per $100 = (hosting cost per billion events x events stored and queried + support cost) / revenue. Hosting is variable with data volume; support is semi-fixed. The 6.7-point gross-margin drop in a year shows cost grew faster than price, and the filing does not say why.
- Sales and marketing = (new ARR + expansion ARR) x cost to acquire a dollar of ARR. It is a step cost: spend comes before revenue, so the 43.6 per $100 falls only if renewals and expansion grow faster than new selling.
- Operating margin = gross margin minus the three operating shares. At 67.2 gross margin, 30.3 R&D and 15.6 G&A are mostly fixed, so scale helps; at 103% retention it comes mainly from reducing the sales share.

**Where it leaks.**
- Weak expansion: 103% net retention against 126% at a consumption platform means growth depends on new logos, and new logos are the expensive part. The line hit is sales and marketing; the seller and the finance team feel it.
- Gross margin slide: from 73.9% to 67.2% in a year, while the company does not say whether hosting, AI features or acquisitions caused it[^85]. The line hit is cost of revenue; investors feel it first.
- Stock pay: $26.0 of every $100 is stock comp, so the 5.1 non-GAAP profit is a 22.3 loss before the add-back. The line hit is every cost line; shareholders are diluted.
- Priced on events, valued per user: a team adds tracking and the event bill jumps before more people use it. The line hit is revenue; the product manager at the customer feels it.
- Price pressure from free and bundled tools: Power BI and free tiers cap what a standalone analytics tool can charge. The line hit is revenue per account; small accounts churn first.

**Probe in a case.**
- Net retention (103%): ask for it split into churn, downsell and expansion, and for gross dollar retention, before accepting a growth plan that relies on upsell.
- Sales and marketing line: at 43.6 per $100, ask for CAC payback and what share of new ARR comes from self-serve versus sales-led accounts. Self-serve at a lower sales cost would change the P&L most.
- Cost of revenue: ask how much of the 32.8 is cloud hosting versus support, and how it moves per billion events. This decides whether AI features are margin-positive.
- Pricing: ask whether to move from event volume to seats or to credits, and what each does to revenue per account and to the customer's bill surprise.
- Competitors: ask what a warehouse-native tool that reads data already in the customer's warehouse would do to hosting cost and to lock-in (assumption: no sourced figure).
- Stock comp: ask for GAAP and non-GAAP margins side by side; 26.0 per $100 is too large to ignore.

#### Enterprise LLM API (tokens)

**A frontier model lab sells tokens at a gross margin above 85% on its own filing basis, yet reports an operating loss, because the model that earns the revenue is paid for in the research line: in nine months to September 2026 Anthropic spent 56.6 cents of compute for every revenue dollar, and most of it was not serving customers.**

Unit and base: $100 of API revenue. No lab reports API alone, so the proxy is Anthropic's whole company in its S-1/A for the nine months ended 30 Sep 2026 (filed 2 Nov 2026), where consumption-based revenue (API and cloud marketplaces) was $26,306M of $33,242M, about 79% (calculated)[^88]. Cost of revenue was $4,812M, research and development $19,240M, sales and marketing $6,619M, general and administrative $3,831M and the operating loss $1,260M; compute and infrastructure across all functions was $18,808M[^88] <span class="badge unconfirmed">Unconfirmed</span>. The functional split (Note 8) was read through an extraction tool and the four lines add to the by-type total of $34,502M, but open Note 8 before quoting a single function. Revenue is gross GAAP revenue, including marketplace sales booked at full price, and channel partner fees sit in sales and marketing[^89]. Only the compute splits are assumptions. At an assumed Rs 90 a dollar, $100 is Rs 9,000 (assumption on the exchange rate).

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **API revenue** | **$100.0** | **100%** | Tokens served x price per million tokens x (1 - discount); tier mix of flagship, mid and small models; marketplace sales booked gross | $33,242M, 44% through cloud marketplaces[^88] |
| Inference compute | $13.5 | 13.5% | Tokens x GPU-seconds per token x cost per GPU-second; batch, caching and utilisation cut it | assumption: about $4,500M of the $4,812M cost of revenue, which the S-1 says is substantially all compute[^89] |
| Serving, support and overhead | $1.0 | 1.0% | Customer-facing staff and allocated overhead in cost of revenue | assumption: balancing line to the reported cost of revenue, 14.5% (calculated)[^88] |
| **Gross profit** | **$85.5** | **85.5%** | Revenue minus cost of revenue, with training excluded | (33,242 - 4,812) / 33,242 (calculated); H1 inference was about 15% of revenue per a third-party read[^89] |
| Training compute (in R&D) | $37.6 | 37.6% | Frontier run cost = GPUs x weeks x price; a step cost paid before the model earns anything | assumption: $18,808M total compute less $4,500M inference less about $1,808M for free users and internal use |
| Other R&D | $20.3 | 20.3% | Researchers, data and evaluation work, share-based pay | $19,240M R&D less the training assumption[^88] |
| Sales and marketing | $19.9 | 19.9% | Sales staff, free-user compute, cloud channel partner fees on gross-booked sales | $6,619M (calculated)[^88] |
| G&A | $11.5 | 11.5% | Finance, legal, trust and safety, corporate cost | $3,831M (calculated)[^88] |
| **Operating result** | **-$3.8** | **-3.8%** | Gross profit minus the four lines above | $(1,260)M operating loss[^88] |

<figure class="chart"><figcaption><b>Enterprise LLM API: $100 of revenue to operating result ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Anthropic S-1/A nine months to 30 Sep 2026 (filed 2 Nov 2026) for revenue, cost of revenue, S&M, G&A and operating loss; the compute splits are assumption. As of 11 Nov 2026. Anchors:[^88][^89]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Enterprise LLM API: $100 of revenue to operating result ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-30.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">30.0</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">60.0</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">90.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s1" x="61.5" y="49.5" width="48.8" height="157.3"/><text class="vl" x="85.9" y="45.5" text-anchor="middle">100.0</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">API revenue</text><rect class="bar s2" x="129.3" y="49.5" width="48.8" height="21.2"/><text class="vl" x="153.7" y="45.5" text-anchor="middle">-13.5</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Inference compute</text><rect class="bar s2" x="197.0" y="70.7" width="48.8" height="1.6"/><text class="vl" x="221.4" y="66.7" text-anchor="middle">-1.0</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Serving and support</text><rect class="bar s1" x="264.8" y="72.3" width="48.8" height="134.5"/><text class="vl" x="289.2" y="68.3" text-anchor="middle">85.5</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Gross profit</text><rect class="bar s2" x="332.6" y="72.3" width="48.8" height="59.2"/><text class="vl" x="357.0" y="68.3" text-anchor="middle">-37.6</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Training compute</text><rect class="bar s2" x="400.4" y="131.4" width="48.8" height="31.9"/><text class="vl" x="424.8" y="127.4" text-anchor="middle">-20.3</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">Other R&amp;D</text><rect class="bar s2" x="468.2" y="163.4" width="48.8" height="31.3"/><text class="vl" x="492.6" y="159.4" text-anchor="middle">-19.9</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">Sales and marketing</text><rect class="bar s2" x="535.9" y="194.7" width="48.8" height="18.1"/><text class="vl" x="560.3" y="190.7" text-anchor="middle">-11.5</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">G&amp;A</text><rect class="bar s1" x="603.7" y="206.8" width="48.8" height="6.0"/><text class="vl" x="628.1" y="202.8" text-anchor="middle">-3.8</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Operating result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $14.5 of cost of revenue leaves $85.5 of gross profit, and $85.5 less $89.3 of operating cost is -$3.8 (calculated, checked with a script). The company also reports adjusted operating income of $4,081M, a 12.3% margin (calculated), after adding back share-based pay of $3,255M and other items[^88] <span class="badge unconfirmed">Unconfirmed</span>.

Check against OpenAI, which has no filing. Press reports of leaked documents say OpenAI's gross margin was about 33% in 2025 against an internal plan of 46%, with about $8.4B of inference cost, and that it expects about $14.1B of inference in 2026; treat all of it as reported and <span class="badge unconfirmed">Unconfirmed</span>[^90]. A separate report in December 2025 said OpenAI's compute margin, the revenue left after serving paying users, reached 70% in October 2025 from 52% at the end of 2024; OpenAI did not release the figures[^91]. Definitions differ, so these are not the same measure as Anthropic's 85.5%.

Token prices on the providers' pages, per million tokens, as read on 11 Nov 2026 (confirm on the page before quoting):

| Tier | Anthropic input / output | OpenAI input / output |
|---|---|---|
| Flagship | Opus 5.5 $4 / $20[^92] | gpt-6-astra $10 / $50[^93] |
| Mid | Sonnet 5.5 $2 / $10[^92] | gpt-6.1-sol $2 / $10[^93] |
| Small | Haiku 5.5 $0.10 / $0.50[^92] | gpt-6-luna $0.10 / $0.50[^93] |

The Anthropic page also lists a higher tier at $8 / $40 and a 50% batch discount; the OpenAI page appears to show batch at half of standard, which the page does not state outright[^92][^93]. At an assumed 3 input tokens to 1 output token, the mid tier sells at a blended $4.00 a million (calculated), so $100 of revenue is about 25M tokens, and a 13.5% inference line is about $0.54 of compute per million tokens (calculated, assumption on the mix).

Resale cross-check: an AWS startups article says Bedrock, Claude Platform on AWS and the direct Anthropic API share identical per-token base prices, and that regional and multi-region Bedrock endpoints carry a 10% premium over global endpoints for guaranteed data routing[^94]. So the cloud's margin is not a price markup on Claude; it comes from the channel fee Anthropic pays, which a blog estimated at about $2.8B in H1 2026 from the S-1, and from the compute and data-residency uplift[^89] <span class="badge unconfirmed">Unconfirmed</span>. The research did not check Azure OpenAI list prices against OpenAI's, so treat the Azure leg as open.

**Cost and revenue functions.**
- Revenue = tokens served x blended price per million tokens x (1 - discount), plus seats. Price per tier has fallen in steps, so revenue growth is volume growth minus price decline.
- Inference cost per $100 = (GPU-seconds per million tokens x cost per GPU-second) / price per million tokens x 100. It is variable, falls with batching, caching and utilisation, and rises when customers move to longer reasoning outputs.
- Training compute is a step cost: a frontier run is paid in full before one token sells, then amortised across the model's life. Reported revenue per dollar of total compute rose from 0.40x in Q1 2025 to 2.08x in Q2 2026[^89].
- Operating margin = gross margin - training share - people and go-to-market share. A fixed training budget on a fast-growing revenue base is why the margin can swing 30 points in a few quarters.

**Where it leaks.**
- Training is the biggest line: about 38 cents of each dollar on an assumption, and the model it buys can be overtaken by a cheaper rival within months. The line hit is training compute; investors carry it.
- Price cuts on a fixed model: a mid-tier price cut halves revenue per token unless volume doubles. The line hit is revenue; developers gain, the lab loses unless cost per token falls as fast.
- Channel fees on gross-booked marketplace sales: 44% of revenue comes through cloud marketplaces, and the fees sit in sales and marketing[^88]. The line hit is sales and marketing; the lab pays a toll to the cloud that also resells a rival.
- Free and internal use compute: it sits outside cost of revenue, so gross margin looks better than a fully loaded one. The line hit is sales and marketing and R&D.
- Concentration: a few large coding and agent customers drive volume, so one repricing changes the whole inference line. Who feels it: the customer, through rate limits.

**Probe in a case.**
- Gross profit line: ask whether training is in cost of revenue. Moving $37.6 of training into cost of revenue turns 85.5% into about 48% (calculated).
- Inference compute: ask for GPU-seconds per million tokens and utilisation by tier; a case answer on price without cost per token is incomplete.
- API revenue: ask for the share on committed contracts versus pay as you go, and the discount at the top 20 accounts.
- Sales and marketing: ask how much is channel fees versus free-user compute, and what happens to it if Bedrock or Azure steers buyers to another model.
- Training compute: ask what one frontier run costs, how long the model earns before it is replaced, and the payback in months.
- India: ask whether Indian buyers need in-country processing; the regional endpoint premium of 10% hits revenue per unit[^94].

#### Platform plus forward-deployed engineering

**Palantir keeps about 47 cents of GAAP operating profit from each revenue dollar and 62 cents on its adjusted measure, because software is sold on top of a small team of engineers placed inside the customer; the cost is paid in share-based pay and a bootcamp-led sales motion, not in a big services bill.**

Unit and base: $100 of Palantir revenue, quarter ended 30 Sep 2026, reported 2 Nov 2026. Revenue was $2,313.4M; cost of revenue $383.3M; sales and marketing $396.7M; research and development $219.7M; general and administrative $228.8M; GAAP income from operations $1,084.8M, a 47% margin; share-based pay was $318.9M[^95]. Total commercial revenue was $1,168M and total government revenue $1,146M, so the split is 50.5% to 49.5% (calculated)[^36]. Palantir reports adjusted gross margin of 85% and net dollar retention of 165%[^17]. The split of cost of revenue below is an assumption.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Commercial revenue** | **$50.5** | **50.5%** | Platform subscription and usage x customers x expansion; US commercial $984M, up 148% | $1,168M (calculated)[^36] |
| **Government revenue** | **$49.5** | **49.5%** | Multi-year defence and civil contracts, renewals, option exercises | $1,146M (calculated)[^36] |
| **Total revenue** | **$100.0** | **100%** | Sum of the two segments | $2,313.4M, up 96%[^95] |
| Hosting and third-party | $6.0 | 6.0% | Cloud hosting, licensed components and data costs per deployment | assumption: part of the $383.3M cost of revenue |
| Deployment staff and share-based pay | $10.6 | 10.6% | Forward-deployed engineers x loaded cost per engineer; staff stay on a customer until it runs alone | assumption: balance of cost of revenue, 16.6% in total[^95] |
| **Gross profit** | **$83.4** | **83.4%** | Revenue minus cost of revenue | $1,930.1M (calculated); adjusted gross margin 85%[^17] |
| Sales and marketing | $17.1 | 17.1% | Bootcamps, account teams, partners, government capture | $396.7M (calculated)[^95] |
| Research and development | $9.5 | 9.5% | Platform engineers building Foundry, AIP and Apollo | $219.7M (calculated)[^95] |
| G&A | $9.9 | 9.9% | Corporate, legal, compliance, government security staff | $228.8M (calculated)[^95] |
| **Operating income** | **$46.9** | **46.9%** | Gross profit minus three lines | $1,084.8M, 47% margin[^95] |

<figure class="chart"><figcaption><b>Platform plus forward-deployed engineering: $100 of revenue to operating income ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Palantir Q3 2026 (quarter ended 30 Sep 2026, reported 2 Nov 2026) GAAP revenue, cost of revenue and operating expenses; the split of cost of revenue is assumption. As of 11 Nov 2026. Anchors:[^95][^36]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Platform plus forward-deployed engineering: $100 of revenue to operating income ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.0</text><rect class="bar s3" x="60.5" y="134.8" width="43.9" height="119.2"/><text class="vl" x="82.5" y="130.8" text-anchor="middle">50.5</text><text class="ax" x="86.5" y="268" text-anchor="end" transform="rotate(-35 86.5 268)">Commercial revenue</text><rect class="bar s3" x="121.5" y="18.0" width="43.9" height="116.8"/><text class="vl" x="143.5" y="14.0" text-anchor="middle">49.5</text><text class="ax" x="147.5" y="268" text-anchor="end" transform="rotate(-35 147.5 268)">Government revenue</text><rect class="bar s1" x="182.5" y="18.0" width="43.9" height="236.0"/><text class="vl" x="204.5" y="14.0" text-anchor="middle">100.0</text><text class="ax" x="208.5" y="268" text-anchor="end" transform="rotate(-35 208.5 268)">Revenue</text><rect class="bar s2" x="243.5" y="18.0" width="43.9" height="14.2"/><text class="vl" x="265.5" y="14.0" text-anchor="middle">-6.0</text><text class="ax" x="269.5" y="268" text-anchor="end" transform="rotate(-35 269.5 268)">Hosting and third-party</text><rect class="bar s2" x="304.5" y="32.2" width="43.9" height="25.0"/><text class="vl" x="326.5" y="28.2" text-anchor="middle">-10.6</text><text class="ax" x="330.5" y="268" text-anchor="end" transform="rotate(-35 330.5 268)">Deployment staff and SBC</text><rect class="bar s1" x="365.5" y="57.2" width="43.9" height="196.8"/><text class="vl" x="387.5" y="53.2" text-anchor="middle">83.4</text><text class="ax" x="391.5" y="268" text-anchor="end" transform="rotate(-35 391.5 268)">Gross profit</text><rect class="bar s2" x="426.5" y="57.2" width="43.9" height="40.4"/><text class="vl" x="448.5" y="53.2" text-anchor="middle">-17.1</text><text class="ax" x="452.5" y="268" text-anchor="end" transform="rotate(-35 452.5 268)">Sales and marketing</text><rect class="bar s2" x="487.5" y="97.5" width="43.9" height="22.4"/><text class="vl" x="509.5" y="93.5" text-anchor="middle">-9.5</text><text class="ax" x="513.5" y="268" text-anchor="end" transform="rotate(-35 513.5 268)">R&amp;D</text><rect class="bar s2" x="548.5" y="120.0" width="43.9" height="23.4"/><text class="vl" x="570.5" y="116.0" text-anchor="middle">-9.9</text><text class="ax" x="574.5" y="268" text-anchor="end" transform="rotate(-35 574.5 268)">G&amp;A</text><rect class="bar s1" x="609.5" y="143.3" width="43.9" height="110.7"/><text class="vl" x="631.5" y="139.3" text-anchor="middle">46.9</text><text class="ax" x="635.5" y="268" text-anchor="end" transform="rotate(-35 635.5 268)">Operating income</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $6.0 plus $10.6 is $16.6 of cost of revenue, $100.0 less $16.6 is $83.4, and $83.4 less $36.5 of operating cost is $46.9 (calculated, checked with a script). Memo, not in the sum: share-based pay of $318.9M is 13.8% of revenue (calculated) and sits inside the lines above; adding it back, with related payroll tax, takes the 47% GAAP margin to the 62% adjusted margin, which is how Palantir gets a Rule of 40 score of 158% (96% growth plus 62% margin)[^95][^17].

The segments earn differently. A third-party read of the filing puts segment contribution margin, before share-based pay, R&D and G&A, at 77% for commercial and 70% for government, and notes that bookings (total contract value up 6%) grew far slower than revenue (up 96%)[^96] <span class="badge unconfirmed">Unconfirmed</span>. International commercial revenue was $184M, up 1% from the prior quarter, so India and the rest of the world are small for now[^96] <span class="badge unconfirmed">Unconfirmed</span>.

Cross-check with IT-services analytics firms, which sell people, not software. Genpact's Q3 2026 gross margin was 38.0% and adjusted operating margin 17.8% (cost of revenue $62.0 per $100, calculated)[^97]. Fractal Analytics reported a Q2 FY27 gross margin of 44.0%, down from 46.2% a year earlier, with adjusted EBITDA margin of 16.2% on revenue of about Rs 957 crore[^98][^99] <span class="badge unconfirmed">Unconfirmed</span>. The gap to Palantir's 83% is about 40 points of gross margin, and it is the whole thesis: Palantir deploys engineers to land a platform; services firms bill the engineers.

**Cost and revenue functions.**
- Revenue = customers x average contract value x net dollar retention. Retention of 165% means the average customer spent 65% more than a year earlier[^17].
- Deployment cost per $100 = (forward-deployed engineers x loaded cost per engineer) / revenue. It is semi-fixed per customer in the first months, then falls as the customer runs the platform alone; each new product that lands in an old customer needs fewer engineers.
- Sales and marketing per $100 = bootcamp and account cost / new revenue. Bootcamps are a variable acquisition cost that converts a pilot into a contract in days, not quarters; this is assumption on how it works, tested in the probes.
- Operating margin = gross margin - S&M - R&D - G&A. Opex grows slower than revenue, so growth of 96% against opex of 36.5% of revenue is what produces a 47% margin.

**Where it leaks.**
- Share-based pay: 13.8% of revenue (calculated) means the adjusted 62% overstates what owners keep. The line hit is every cost line; existing shareholders feel it through dilution.
- Government concentration: 49.5% of revenue comes from government (calculated), with contract timing, option exercises and politics outside Palantir's control. The line hit is revenue.
- Bookings lag revenue: total contract value up 6% against revenue up 96% means future growth rests on expansion inside current customers[^96] <span class="badge unconfirmed">Unconfirmed</span>. The line hit is commercial revenue.
- Hidden services cost: if engineers stay on site for years, cost of revenue rises toward the 38% services gross margin. The line hit is deployment staff; the customer feels dependence, not a bill.
- International and Indian buyers: only $184M of commercial revenue is outside the US per a third-party read, and data-residency and procurement rules slow it[^96] <span class="badge unconfirmed">Unconfirmed</span>.

**Probe in a case.**
- Deployment staff line: ask for engineers per customer by month since signing, and the month the customer first runs without them. Without this, 83% gross margin cannot be tested.
- Commercial revenue: ask how much of the 165% retention comes from new use cases versus price; a platform that only reprices has a ceiling.
- Government revenue: ask for contract duration, share on options and the renewal calendar for the top five contracts.
- Sales and marketing: ask what a bootcamp costs, how many convert, and the revenue per converted customer in year one.
- Share-based pay memo: ask for the 47% versus 62% bridge and whether the case should be argued on GAAP.
- Gross margin: compare 83% with Genpact's 38.0% and Fractal's 44.0% and ask which parts of the Palantir model an Indian analytics firm could copy and which need a product.

#### Side by side

**The four models differ most in what the biggest cost line is: cloud bills and sales for the consumption platform, selling for the subscription, training for the lab, and almost nothing but pay for the platform with deployed engineers.**

| Model | Gross margin | Operating margin (GAAP) | Biggest cost below gross profit | Capital intensity |
|---|---|---|---|---|
| 1. Consumption data platform (Snowflake) | 69.5% (calculated)[^79] | minus 17.6% (calculated) | Sales and marketing, 41.0% | Low capex, cloud cost is variable |
| 2. Analytics subscription (Amplitude) | 67.2% (calculated) | minus 22.3% (calculated) | Sales and marketing, 43.6% | Low |
| 3. Enterprise LLM API (Anthropic proxy) | 85.5% excluding training (calculated)[^88] | minus 3.8% on the filing | R&D, with training compute inside it | Very high, paid through compute commitments |
| 4. Platform plus deployed engineers (Palantir) | 83.4% (calculated)[^95] | 46.9% | Sales and marketing, 17.1% | Low |

The pattern: gross margin looks alike for all four, between 67 and 86 percent, and operating margin does not. It depends on whether the company has to pay for selling (models 1 and 2), for building the model (model 3), or has already moved into profit by shrinking the sales cycle through bootcamps (model 4).

**Convergence.**
- Model labs are moving toward Model 4: Anthropic and OpenAI now place engineers inside customers, and Palantir now sells model access, so each side is copying the other's motion.
- Data platforms are adding Model 3 lines (Cortex and Mosaic-style model calls billed in credits), which moves part of Model 1 revenue onto token pricing and its lower margin.

### Demand and supply dynamics, unit economics {fold}

**Demand is exploding because AI work is metered, supply is limited by chips and power, and the price per token keeps falling while the number of tokens per task keeps rising.**

**Demand.** Consumption vendors report accelerating growth. Snowflake's Q2 FY27 (quarter ended 31 Jul 2026, reported 2 Sep 2026) had product revenue of $1.49 billion, up 37 percent, net revenue retention of 126 percent, and 828 customers above $1 million of trailing product revenue, up 27 percent. The full-year product revenue guide rose to $6.07 billion, up 36 percent.[^2] Snowflake's Q3 FY27 results are due in late November and are not out yet. Databricks passed a $7 billion run-rate growing over 80 percent in its Q2, raised $5 billion at a $190 billion valuation (13 Aug 2026), and has 1,000 customers at over $1 million run-rate.[^4] Run-rate and recognised revenue differ: Snowflake's annualised Q2 product revenue is about $5.97 billion (calculated here: 1.4919 times 4), so Databricks is now larger on its own metric. Do not compare them without saying so.

<figure class="chart"><figcaption><b>Snowflake product revenue by quarter</b> <em>USD billion</em><span class="cs"> Product revenue in US dollars billion, fiscal quarters ended July 2025 to July 2026 (Q2 FY26 to Q2 FY27).[^25][^2]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Snowflake product revenue by quarter (USD billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">0.38</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">0.75</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">1.12</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1.50</text><text class="ax" x="113.0" y="264" text-anchor="middle">Q2 FY26</text><rect class="bar s1" x="70.3" y="80.9" width="83.9" height="167.1"/><text class="vl" x="112.2" y="76.9" text-anchor="middle">1.09</text><text class="ax" x="235.0" y="264" text-anchor="middle">Q3 FY26</text><rect class="bar s1" x="192.3" y="70.1" width="83.9" height="177.9"/><text class="vl" x="234.2" y="66.1" text-anchor="middle">1.16</text><text class="ax" x="357.0" y="264" text-anchor="middle">Q4 FY26</text><rect class="bar s1" x="314.3" y="59.4" width="83.9" height="188.6"/><text class="vl" x="356.2" y="55.4" text-anchor="middle">1.23</text><text class="ax" x="479.0" y="264" text-anchor="middle">Q1 FY27</text><rect class="bar s1" x="436.3" y="44.1" width="83.9" height="203.9"/><text class="vl" x="478.2" y="40.1" text-anchor="middle">1.33</text><text class="ax" x="601.0" y="264" text-anchor="middle">Q2 FY27</text><rect class="bar s1" x="558.3" y="19.5" width="83.9" height="228.5"/><text class="vl" x="600.2" y="15.5" text-anchor="middle">1.49</text></svg><div class="cn">Consumption revenue: it moves with customer usage, not contract length. Q2 FY27 was up 37 percent on Q2 FY26.</div></figure>

**Clouds as demand proof.** Microsoft's quarter to 30 Sep 2026 had Azure at $33.2 billion, up 48 percent, and commercial remaining performance obligation up 73 percent to $677 billion.[^12] Google Cloud revenue was $30.71 billion versus $15.16 billion a year earlier, up 103 percent.[^26] A third-party summary of Microsoft's call puts quarterly capex at $45.2 billion and Fabric at over 44,000 paying customers <span class="badge unconfirmed">Unconfirmed</span>.[^38] The enterprise LLM market: Menlo estimates $37 billion of enterprise generative AI spend in 2025 (up from $11.5 billion), of which $12.5 billion was model APIs; share of API spend was Anthropic 40 percent, OpenAI 27 percent, Google 21 percent (estimates, Menlo is a venture firm).[^15]

**Token price decline.** The same Opus tier input price went from $15 per million tokens (Opus 4 and 4.1) to $5 (Opus 4.5) and $4 (Opus 5.5), a 73 percent cut (calculated). Within one vendor, the gap between top and bottom tier is large: GPT-6 Astra at $10 against GPT-6 Luna at $0.10 is 100 times, and Claude Opus 5.5 at $4 against Haiku 5.5 at $0.10 is 40 times (calculated).[^76][^75] <figure class="chart"><figcaption><b>Claude Opus-tier input price per million tokens, by model version</b> <em>USD per million input tokens</em><span class="cs"> Standard API input price in US dollars per million tokens, as listed on the vendor price page, accessed 11 Nov 2026.[^76]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Claude Opus-tier input price per million tokens, by model version (USD per million input tokens)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">4</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">8</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">11</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">15</text><text class="ax" x="102.8" y="264" text-anchor="middle">Opus 4</text><rect class="bar s1" x="67.2" y="18.0" width="69.7" height="230.0"/><text class="vl" x="102.1" y="14.0" text-anchor="middle">15</text><text class="ax" x="204.5" y="264" text-anchor="middle">Opus 4.1</text><rect class="bar s1" x="168.9" y="18.0" width="69.7" height="230.0"/><text class="vl" x="203.8" y="14.0" text-anchor="middle">15</text><text class="ax" x="306.2" y="264" text-anchor="middle">Opus 4.5</text><rect class="bar s1" x="270.6" y="171.3" width="69.7" height="76.7"/><text class="vl" x="305.4" y="167.3" text-anchor="middle">5</text><text class="ax" x="407.8" y="264" text-anchor="middle">Opus 4.8</text><rect class="bar s1" x="372.2" y="171.3" width="69.7" height="76.7"/><text class="vl" x="407.1" y="167.3" text-anchor="middle">5</text><text class="ax" x="509.5" y="264" text-anchor="middle">Opus 5</text><rect class="bar s1" x="473.9" y="171.3" width="69.7" height="76.7"/><text class="vl" x="508.8" y="167.3" text-anchor="middle">5</text><text class="ax" x="611.2" y="264" text-anchor="middle">Opus 5.5</text><rect class="bar s1" x="575.6" y="186.7" width="69.7" height="61.3"/><text class="vl" x="610.4" y="182.7" text-anchor="middle">4</text></svg><div class="cn">Same tier, four-fold cut from the first to the latest version. Tokenizer change from 4.7 adds about 30 percent more tokens per text, so the per-task cut is smaller.</div></figure>
<figure class="chart"><figcaption><b>Input price per million tokens, current flagship to small tiers</b> <em>USD per million input tokens</em><span class="cs"> Standard processing, prompts under the long-context threshold, 11 Nov 2026. Claude from the Anthropic price page, GPT from the OpenAI business pricing page.[^76][^75]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Input price per million tokens, current flagship to small tiers (USD per million input tokens)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">2.50</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">5.00</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">7.50</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">10.00</text><text class="ax" x="146" y="36.4" text-anchor="end">GPT-6 Astra</text><rect class="bar s1" x="152" y="22.3" width="488.0" height="18.6"/><text class="vl" x="644.0" y="35.4">10.00</text><text class="ax" x="146" y="65.1" text-anchor="end">Claude Fable 5.2</text><rect class="bar s1" x="152" y="51.1" width="390.4" height="18.6"/><text class="vl" x="546.4" y="64.1">8.00</text><text class="ax" x="146" y="93.9" text-anchor="end">Claude Opus 5.5</text><rect class="bar s1" x="152" y="79.8" width="195.2" height="18.6"/><text class="vl" x="351.2" y="92.9">4.00</text><text class="ax" x="146" y="122.6" text-anchor="end">GPT-6.1 Sol</text><rect class="bar s1" x="152" y="108.6" width="97.6" height="18.6"/><text class="vl" x="253.6" y="121.6">2.00</text><text class="ax" x="146" y="151.4" text-anchor="end">Claude Sonnet 5.5</text><rect class="bar s1" x="152" y="137.3" width="97.6" height="18.6"/><text class="vl" x="253.6" y="150.4">2.00</text><text class="ax" x="146" y="180.1" text-anchor="end">GPT-6.1 Terra</text><rect class="bar s1" x="152" y="166.1" width="48.8" height="18.6"/><text class="vl" x="204.8" y="179.1">1.00</text><text class="ax" x="146" y="208.9" text-anchor="end">Claude Haiku 5.5</text><rect class="bar s1" x="152" y="194.8" width="4.9" height="18.6"/><text class="vl" x="160.9" y="207.9">0.10</text><text class="ax" x="146" y="237.6" text-anchor="end">GPT-6 Luna</text><rect class="bar s1" x="152" y="223.6" width="4.9" height="18.6"/><text class="vl" x="160.9" y="236.6">0.10</text></svg><div class="cn">A hundred-fold gap between top and bottom tier inside one vendor is why model routing exists.</div></figure>

The offset: newer Claude tokenizers (4.7 onward) produce about 30 percent more tokens for the same text, and agents loop, so spend per task can rise while price per token falls.

**Worked unit cost (assumptions, not sourced).** Assume an analytics agent query uses 20,000 input and 2,000 output tokens on Claude Sonnet 5.5 ($2 input, $10 output per million). Cost is 0.02 times $2 plus 0.002 times $10, which is $0.04 plus $0.02, or $0.06 per query (calculated from assumed token counts). If caching serves 15,000 of the input tokens at the $0.10 cache-read price, input cost falls to about $0.011 and the query to about $0.031.[^76] Sanity check against the vendor's own worked example: a one-hour Opus 5.5 agent session with 50,000 input and 15,000 output tokens costs $0.58 including $0.08 of runtime.[^76] Two hundred analysts asking 20 such queries a day is 4,000 queries, about $240 a day at $0.06 (calculated), which is cheap against salary but not against a free dashboard. That is why governance, routing and caps matter.

**Gross margin pressure.** Snowflake's non-GAAP product gross margin was 74.7 percent in Q2 FY27, against about 76.4 percent a year earlier (calculated from the same release), and guidance for the full year is 74.0 percent.[^2] Heavier AI workloads and acquisitions plausibly explain part of the slide, but the release does not say so, so treat the cause as a hypothesis. Its professional services line runs at a negative non-GAAP margin (minus 8 percent), which is the cost of helping customers adopt.

**Retention and expansion.** Snowflake NRR is 126 percent; the definition counts a customer who stops using the platform as zero revenue in year two, so it is a strict measure. Palantir's net dollar retention is 165 percent.[^17] Both are land-and-expand engines: a pilot opens, usage spreads to adjacent teams, and consumption grows without a new contract. The risk is the same lever in reverse: customers can cut consumption without cancelling.

**Concentration and cost of sales.** Palantir's government revenue was $1.146 billion of $2.313 billion total, about 50 percent (calculated from Futurum's segment figures), so one buyer group still carries half the business, though US commercial now exceeds US government.[^36] Sales cycles for platforms run through committed-spend negotiations; AI applications bought by teams move faster, as Menlo found product-led growth at 27 percent of AI application spend against 7 percent in traditional software.[^15] A search turned up no sourced CAC figure for any of these companies, so do not quote one.

**Say it in one breath.** Demand grows because usage is metered and agents run all day. Supply is bounded by chips and power. Price per token falls, tokens per task rise, so margin depends on routing, caching and fixed-price tiers. The winners own the permissions and meaning of the customer's data.

### The rules, step by step {ref}

**Five rules matter most for a PM answer, and each one changes who gains and who loses.**

#### Rule 1. India's DPDP Act and Rules

- **What it says.** Processing needs consent and notice; breaches are reported within 72 hours; a child's data needs verifiable parental consent; behavioural tracking of children is generally barred, with a safety exception for location.[^27] Penalty ceilings in one tracker run from Rs 250 crore for weak security safeguards to Rs 50 crore for other breaches.[^100] <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Consent managers (registration due by 13 Nov 2026), privacy tooling and first-party data holders such as large apps with direct consent flows. Account Aggregator-style consented data becomes more valuable.
- **Who loses.** Analytics and ad-tech set-ups that rely on passive tracking, and edtech or gaming products with young users, which must build parental consent flows.
- **Status.** Main duties apply 13 May 2027 per one tracker (1 Nov 2026), which says no amendment has moved the date; MeitY floated cutting 18 months to 12 for significant data fiduciaries in early 2026, and the April 2026 summary describes it only as a proposal.[^100][^101] A Supreme Court challenge by news publishers is listed for 17 Nov 2026 <span class="badge unconfirmed">Unconfirmed</span>.

#### Rule 2. EU AI Act and the Digital Omnibus

- **What it says.** Risk-tiered duties. The Omnibus moved Annex III stand-alone high-risk systems (for example hiring tools) from 2 Aug 2026 to 2 Dec 2027, and Annex I product-embedded systems to 2 Aug 2028.[^102]
- **Who gains.** Vendors of HR, credit and health analytics get about 16 months of extra time (calculated), and EU model users are not forced to rebuild yet.
- **Who loses.** Compliance-first vendors who priced in an early deadline, and any firm that treated the delay as cancellation.
- **Status.** Council adopted on 29 June 2026; in force 27 July 2026. Article 50 transparency applies from 2 Aug 2026, with 2 Dec 2026 for older systems' watermarking, and general-purpose model duties stay on schedule.[^103][^102]

#### Rule 3. US federal preemption versus state AI laws

- **What it says.** A December 2025 executive order set up a Justice Department task force to challenge state AI laws, a Commerce list of "onerous" laws, and funding conditions.[^104]
- **Who gains.** Model labs and multi-state SaaS vendors that want one national standard.
- **Who loses.** States and buyers who wanted local audit and disclosure rules; compliance vendors selling state-by-state tooling.
- **Status.** Ropes and Gray (Mar 2026) reports no federal preemption statute enacted. Colorado's legislature voted on 12 May 2026 to replace its 2024 AI Act with a narrower automated-decision law expected from 1 Jan 2027 once signed; signature not confirmed.[^105] <span class="badge unconfirmed">Unconfirmed</span>

#### Rule 4. Copyright and training data

- **What it says.** In Bartz v Anthropic a federal judge gave final approval on 20 Jul 2026 to a $1.5 billion settlement over pirated books, about $3,000 for each of 482,460 works, with outputs and future conduct excluded.[^106]
- **Who gains.** Authors and publishers, plus licensors and data-labelling vendors that sell licensed or expert data (Menlo puts training data and services at $15.3B).[^1]
- **Who loses.** Providers with unclean training sets; later entrants face a higher cost of data.
- **Status.** Settled for that class and period only. Other suits, including the New York Times case against OpenAI, were not checked <span class="badge unconfirmed">Unconfirmed</span>.

#### Rule 5. Cross-border data and chip export limits

- **What it says.** The January 2026 US rule moved H200-class chip licences to case-by-case review and added a 25 percent tariff on some chip imports not bound for the US supply chain.[^33] The EU-US Data Privacy Framework still stands after the General Court ruling of 3 Sep 2025, with the appeal pending.[^32]
- **Who gains.** Chip makers with licences; regional clouds and sovereign-AI vendors (IndiaAI-backed builders such as Sarvam).
- **Who loses.** Cloud and colocation providers carrying certification and know-your-customer load, and buyers dependent on one US model.
- **Status.** Effective 15 Jan 2026; congressional bills to tighten review were pending at the time of the source <span class="badge unconfirmed">Unconfirmed</span>.

### Technology and infrastructure stack {ref}

**A business question travels through six layers, and the money sits in the two that cannot be copied quickly: governed data with its meaning attached, and the chips that run the model.**

Start from the bottom. Data lands from apps, events and databases through ingestion tools (Fivetran, Airbyte, Snowflake Openflow, Databricks Lakeflow, Confluent for streams). It sits in object storage (S3, Azure Blob, Google Cloud Storage) as files in columnar formats, mostly Parquet. A table format (Apache Iceberg, Delta Lake) adds the transaction log that makes those files behave like tables, so two engines can read the same copy. The catalog (Unity Catalog, Snowflake Horizon with Apache Polaris, AWS Glue, Google Knowledge Catalog) is the registry that says who owns which table and who may read it.

Above storage sit the engines. A warehouse (Snowflake, BigQuery, Redshift) bundles storage, compute and governance in one product and is priced by use. A lakehouse (Databricks, Microsoft Fabric over OneLake) keeps data in open files you own and lets several engines query it. The line is blurring: Snowflake now speaks Iceberg and Polaris REST, and BigQuery shipped managed Iceberg tables as generally available on 22 Apr 2026.[^65][^68] Databricks reports its warehouse product (Lakehouse) passed a $1.5 billion run-rate growing over 100 percent a year (13 Aug 2026), which is the proof that the open-file camp now takes warehouse spend.[^4]

Next is meaning. A semantic layer (LookML, Power BI semantic models, dbt metrics, Unity Catalog Semantics, ThoughtSpot Spotter Semantics, BigQuery Graph) stores what "active user" or "churn" means, once. Agents that write SQL against raw tables guess; agents that read a semantic layer look the definition up. Tableau says its community built 33 million semantic models, which tells you where the incumbents think the moat is.[^70] Vector stores (Pinecone, pgvector inside Postgres, Lakebase Search, BigQuery hybrid search) handle unstructured text. They are turning into a feature of the database, not a separate company.

The agent layer is a loop: a model reads the question, picks tools (a SQL tool, a search tool, an API through MCP), runs them, checks the result and answers. MCP, the connector standard Anthropic donated to the Linux Foundation's Agentic AI Foundation on 9 Dec 2025, then counted more than 10,000 public servers and 97 million monthly SDK downloads.[^107] A2A (agent to agent) covers agents that call other agents; AWS AgentCore Runtime added A2A support at general availability on 13 Oct 2025.[^74] Text-to-SQL is the hard part. The Spider 2.0 benchmark of 632 real enterprise tasks had a best code agent at 21.3 percent when published (o1-preview, v2 of the paper, Mar 2025), against 91.2 percent on the older, simpler Spider 1.0.[^18] Newer models score higher, and the research did not verify current leaderboard figures <span class="badge unconfirmed">Unconfirmed</span>, but the gap between school-style and warehouse-style questions is the reason vendors sell semantic layers.

The bottom of the stack is serving and silicon. Models run on GPUs inside hyperscaler clouds or on a lab's own cloud. Alphabet says its first-party model APIs now process nearly 32 billion tokens per minute, four times the year before.[^26] Evals sit across everything: golden question sets, answer checks against known SQL results, cost per task, and trace logging (Snowflake cites an Agent GPA method that it says catches up to 95 percent of errors on standard datasets, a vendor claim).[^65]

```diagram
type: flow
title: Path of a business question from data to answer
steps:
  - Question | A sales head types "why did repeat orders fall in Pune last week" into a chat box.
  - Identity and policy | The agent signs in as the user, so row and column rules from the catalog apply before any query runs.
  - Context lookup | The agent reads the semantic layer and catalog for the definition of repeat order and the right tables.
  - Plan and query | The model writes SQL or calls a tool, the engine runs it on open tables, and errors loop back for a retry.
  - Check | Guardrails compare the result with known totals and flag empty or implausible output.
  - Answer and trace | The user gets a number with the query shown, and the run is logged for evals and cost.
```

#### Commodity versus scarce

| Layer | Status | Why |
| --- | --- | --- |
| Object storage, Parquet | Commodity | Priced near cost by three clouds |
| Table formats (Iceberg, Delta) | Commodity, standardising | Open specs; the fight moved to the catalog |
| SQL engines | Converging | Every vendor claims price-performance wins; switching cost is in governance and tooling |
| Ingestion connectors | Commoditising | Many vendors; value shifts to change data capture and freshness |
| Catalog and semantic layer | Scarce | Holds access rules and business meaning; hardest to migrate |
| Frontier model access | Scarce, but price falling | See the token price charts below |
| GPUs and power | Scarce | Alphabet raised its 2026 capex guide to $195B to $205B (single source)[^108] |
| Trusted data and distribution | Scarce | Whoever already holds the customer's data and permissions |

The PM reading: if you build a data product, do not compete on storage or generic SQL. Compete on trusted context, workflow placement and cost control.


::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 106 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 29 items in this module
As of: 12 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [menlovc.com](https://menlovc.com/perspective/2026-the-state-of-enterprise-ai)
[^2]: [sec.gov](https://sec.gov/Archives/edgar/data/1640147/000164014726000033/fy2027q2earnings.htm)
[^3]: [saastr.com](https://saastr.com/5-interesting-learnings-from-snowflake-at-6-billion-in-revenue-37-growth-and-accelerating-126-nrr-and-a-gross-margin-guided-down-to-pay-for-ai)
[^4]: [databricks.com](https://databricks.com/company/newsroom/press-releases/databricks-grows-80-yoy-surpasses-7b-revenue-run-rate-scales)
[^5]: [futurumgroup.com](https://futurumgroup.com/insights/palantir-q3-fy-2026-earnings-us-commercial-revenue-overtakes-us-government)
[^6]: [cnbc.com](https://cnbc.com/2026/11/02/palantir-pltr-earnings-q3-2026.html)
[^7]: [amplitude.com](https://amplitude.com/press/third-quarter-2026-financial-results)
[^8]: [startupfortune.com](https://startupfortune.com/glean-hits-300-million-arr-by-selling-ai-budget-cuts)
[^9]: [sec.gov](https://sec.gov/Archives/edgar/data/0001018724/000101872426000038/amzn-20260930xex991.htm)
[^10]: [5paisa.com](https://5paisa.com/news/fractal-analytics-ipo-listing)
[^11]: [futurumgroup.com](https://futurumgroup.com/?p=88444)
[^12]: [microsoft.com](https://microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)
[^13]: [thenextweb.com](https://thenextweb.com/news/google-cloud-revenue-doubles-q3-2026)
[^14]: [virtualizationreview.com](https://virtualizationreview.com/articles/2025/08/19/mit-report-finds-most-ai-business-investments-fail-reveals-genai-divide.aspx)
[^15]: [menlovc.com](https://menlovc.com/perspective/2025-the-state-of-generative-AI-in-the-enterprise/)
[^16]: [futurumgroup.com](https://futurumgroup.com/insights/microsoft-build-2026-the-platform-integration-plane-and-developer-surface/)
[^17]: [investors.palantir.com](https://investors.palantir.com/files/Palantir%20-%20Q3%202026%20Business%20Update.pdf)
[^18]: [arxiv.org](https://arxiv.org/abs/2411.07763)
[^19]: [microsoft.com](https://microsoft.com/en-us/investor/earnings/FY-2026-Q4/Document/DownloadDocument/33/TranscriptFY26Q4.docx)
[^20]: [s206.q4cdn.com](https://s206.q4cdn.com/479360582/files/doc_events/2026/Sep/08/Thomas-Kurian-Goldman-Sachs-Communacopia-09-08-26.pdf)
[^21]: [6sense.com](https://6sense.com/tech/business-intelligence-bi)
[^22]: [channelinsider.com](https://channelinsider.com/news-and-trends/news-anthropic-revenue-run-rate-outpaces-openai)
[^23]: [menlovc.com](https://menlovc.com/perspective/2025-the-state-of-generative-ai-in-the-enterprise)
[^24]: [investors.palantir.com](https://investors.palantir.com/news-details/2026/Palantir-Reports-Q3-2026-U-S--Comm-Revenue-Growth-of-148-YY-and-Revenue-Growth-of-96-YY-Raises-FY-2026-Revenue-Guidance-to-91-YY-Growth-and-U-S--Comm-Revenue-Guidance-to-143-YY-Crushing-Consensus-Expectations)
[^25]: [s26.q4cdn.com](https://s26.q4cdn.com/463892824/files/content_files/Q2-FY2027-Investor-Presentation_vFF.pdf)
[^26]: [9to5google.com](https://9to5google.com/2026/10/28/alphabet-q3-2)
[^27]: [barandbench.com](https://barandbench.com/view-point/meity-notifies-final-digital-personal-data-protection-rules-2025)
[^28]: [kpmg.com](https://kpmg.com/in/en/insights/2025/08/rbi-free-ai-committee-report-on-framework-for-responsible-and-ethical-enablement-of-artificial-intelligence.html)
[^29]: [legal500.com](https://legal500.com/intelligence/india/technology/balancing-innovation-and-risk-how-india's-financial-regulators-are-approaching-artificial-intelligence)
[^30]: [mondaq.com](https://mondaq.com/india/it-and-internet/1270332/6-hours-to-report-cyber-incidents-to-cert-in)
[^31]: [cnil.fr](https://cnil.fr/en/cookies-and-advertisements-inserted-between-emails-google-fined-325-million-euros-cnil)
[^32]: [wilmerhale.com](https://wilmerhale.com/en/insights/blogs/wilmerhale-privacy-and-cybersecurity-law/20251201-european-court-of-justice-to-review-challenge-to-eu-us-data-privacy-framework)
[^33]: [mayerbrown.com](https://mayerbrown.com/insights/publications/2026/01/administration-policies-on-advanced-ai-chips-codified)
[^34]: [techrepublic.com](https://techrepublic.com/article/news-sovereign-ai-stack-apac-india)
[^35]: [cxodigitalpulse.com](https://cxodigitalpulse.com/?p=40761)
[^36]: [futurumgroup.com](https://futurumgroup.com/insights/palantir-q3-fy-2026-earnings-us-commercial-revenue-overtakes-us-government/)
[^37]: [hlc.com](https://hlc.com/en/publications/indias-digital-personal-data-protection-act-2023-brought-into-force-)
[^38]: [datastudios.org](https://datastudios.org/post/microsoft-q1-fy27-results-azure-48-percent-33-2-billion-capex-45-2-billion)
[^39]: [neoteo.com](https://neoteo.com/en/alphabets-q3-2026-results-search-and-cloud-grow-free-cash-flow-is-negative)
[^40]: [constellationr.com](https://constellationr.com/insights/news/aws-q3-revenue-growth-surges-39-capex-stings-amazons-cash-flow)
[^41]: [enterprisedna.co](https://enterprisedna.co/resources/news/anthropic-100-billion-revenue-run-rate-ipo-november-2026)
[^42]: [morningstar.com](https://morningstar.com/stocks/ahead-an-ipo-math-behind-databricks-190-billion-valuation-doesnt-add-up)
[^43]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Sarvam_AI)
[^44]: [fivetran.com](https://fivetran.com/press/fivetran-dbt-labs-complete-merger-to-create-the-data-infrastructure-for-trusted-ai-agents)
[^45]: [lewissilkin.com](https://lewissilkin.com/en/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo)
[^46]: [reuters.com](https://reuters.com/world/india/indias-fractal-analytics-sets-ipo-price-band-857-900-rupees-2026-02-04/)
[^47]: [pulse.bot](https://pulse.bot/ai/deals/snowflake-completes-600m-acquisition-of-observe-853b6ee0-7863-46b3-a391-4b4d89cd52e3)
[^48]: [databricks.com](https://databricks.com/company/newsroom/press-releases/databricks-surpasses-4-8b-revenue-run-rate-growing-55-year-over-year)
[^49]: [informatica.com](https://informatica.com/about-us/news/news-releases/2025/11/20251118-salesforce-completes-acquisition-of-informatica.html)
[^50]: [cloud.google.com](https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift)
[^51]: [appomni.com](https://appomni.com/blog/drift-breach-salesforce-unc6395-saas-prevention)
[^52]: [turingpost.com](https://turingpost.com/p/scaleai)
[^53]: [acquiry.com](https://acquiry.com/research/expert-data-boom-ai-training/)
[^54]: [cloud.google.com](https://cloud.google.com/blog/topics/threat-intelligence/unc5537-snowflake-data-theft-extortion)
[^55]: [databricks.com](https://databricks.com/company/newsroom/press-releases/databricks-grows-65-yoy-surpasses-5-4-billion-revenue-run-rate)
[^56]: [yourstory.com](https://yourstory.com/enterprise-story/2026/05/gccs-number-touch-2117-in-india-revenue-just-short-of-100-billion)
[^57]: [chittorgarh.com](https://chittorgarh.com/ipo/fractal-analytics-ipo/2569/)
[^58]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2227612)
[^59]: [sarvam.ai](https://sarvam.ai)
[^60]: [techcrunch.com](https://techcrunch.com/2025/12/16/weeks-after-raising-100m-investors-pump-another-180m-into-hot-indian-startup-moengage)
[^61]: [businesswire.com](https://businesswire.com/news/home/20250602455530/en/Snowflake-Acquires-Crunchy-Data-to-Bring-Enterprise-Ready-Postgres-Offering-to-the-AI-Data-Cloud)
[^62]: [microsoft.com](https://microsoft.com/en-us/microsoft-fabric/blog/?p=2676)
[^63]: [aiweekly.co](https://aiweekly.co/alerts/glean-triples-to-300m-arr-on-token-cost-pitch)
[^64]: [virtualizationreview.com](https://virtualizationreview.com/articles/2025/08/19/mit-report-finds-most-ai-business-investments-fail-reveals-genai-divide.aspx)
[^65]: [techzine.eu](https://techzine.eu/news/analytics/136031/snowflake-expands-platform-for-ai-agents-and-intelligence)
[^66]: [snowflake.com](https://snowflake.com/en/news/press-releases/snowflake-announces-intent-to-acquire-observe-to-deliver-ai-powered-observability-at-enterprise-scale)
[^67]: [addepto.com](https://addepto.com/blog/databricks-data-ai-summit-2026-new-features-explained/)
[^68]: [cloud.google.com](https://cloud.google.com/blog/products/data-analytics/unveiling-new-bigquery-capabilities-for-the-agentic-era)
[^69]: [cloud.google.com](https://cloud.google.com/blog/products/business-intelligence/looker-updates-for-agentic-bi-at-next26)
[^70]: [futurumgroup.com](https://futurumgroup.com/insights/tableau-dismantles-the-bi-dashboard-with-a-graph-powered-leap-into-headless-agentic-analytics/)
[^71]: [techtarget.com](https://techtarget.com/data-technologies/news/366636078/ThoughtSpot-automates-full-platform-with-new-Spotter-agents)
[^72]: [investors.amplitude.com](https://investors.amplitude.com/news-releases/news-release-details/amplitude-introduces-agentic-ai-analytics-next-era-product)
[^73]: [fortune.com](https://fortune.com/2025/12/08/exclusive-glean-hits-200-million-arr-up-from-100-million-nine-months-back/)
[^74]: [aws.amazon.com](https://aws.amazon.com/about-aws/whats-new/2025/10/amazon-bedrock-agentcore-available)
[^75]: [openai.com](https://openai.com/api/pricing)
[^76]: [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)
[^77]: [legal500.com](https://legal500.com/intelligence/india/privacy/digital-personal-data-protection-rules-2025-highlights)
[^78]: [yourstory.com](https://yourstory.com/2025/09/india-ai-38000-gpus-voucher-model)
[^79]: [investors.snowflake.com](https://investors.snowflake.com/financials/quarterly-results/default.aspx)
[^80]: [sec-api.io](https://sec-api.io/insights/snowflake-snow-stock-after-the-3-75bn-convertible-notes-q2-fy2027-product-revenue-rpo-insider-sales-and-scenarios-to-fy2030)
[^81]: [boardroomalpha.com](https://boardroomalpha.com/sec/snow-10-k-2026-03-20-0001640147-26-000008)
[^82]: [docs.snowflake.com](https://docs.snowflake.com/en/user-guide/cost-understanding-overall)
[^83]: [saastr.com](https://saastr.com/databricks-just-crossed-7b-arr-growing-80-a-30-point-acceleration-a-190b-valuation-and-the-margin-bill-for-agents/)
[^84]: [microsoft.com](https://microsoft.com/en-us/microsoft-fabric/features/power-bi/pricing)
[^85]: [stocktitan.net](https://stocktitan.net/sec-filings/AMPL/10-q-amplitude-inc-quarterly-earnings-report-d1659e340ea8.html)
[^86]: [thoughtspot.com](https://thoughtspot.com/pricing)
[^87]: [mixpanel.com](https://mixpanel.com/pricing/)
[^88]: [sec.gov](https://sec.gov/Archives/edgar/data/2130357/000162828026068676/anthropicpbc-sx1ax1.htm)
[^89]: [thesaascfo.com](https://thesaascfo.com/anthropic-revenue-per-dollar-of-compute/)
[^90]: [safeguard.sh](https://safeguard.sh/resources/blog/openai-gross-margin-and-inference-spend-what-has-been-reported)
[^91]: [fortune.com](https://fortune.com/2025/12/21/openai-compute-margins-revenue-chatgpt-earnings-sam-altman/)
[^92]: [claude.com](https://claude.com/pricing)
[^93]: [developers.openai.com](https://developers.openai.com/api/docs/pricing)
[^94]: [startups.aws.com](https://startups.aws.com/learn/build-ai-agents-that-scale-how-startups-should-choose-between-bedrock-claude-platform-and-direct-api)
[^95]: [sec.gov](https://sec.gov/Archives/edgar/data/1321655/000132165526000045/a2026q3ex991pressrelease.htm)
[^96]: [mlq.ai](https://mlq.ai/research/palantir-q3-2026-revenue-up-96-to-2-31b-u-s-commercial-passes-u-s-government-fy2/)
[^97]: [sec.gov](https://sec.gov/Archives/edgar/data/0001398659/000139865926000017/genpactltdexhibit991q326.htm)
[^98]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/fractal-q2-profit-margin-expansion-ppt-cmw2b5wz500572mtk63dqyviv)
[^99]: [arthneeti.com](https://arthneeti.com/insights/fractal-analytics-ltd-q2-fy27-earnings)
[^100]: [ecorpit.com](https://ecorpit.com/dpdp-rules-13-may-2027-compliance-checklist)
[^101]: [legal500.com](https://legal500.com/intelligence/india/privacy/meity-plans-to-cut-short-dpdp-compliance-timeline-and-notify-cross-border-restrictions-for-sdfs)
[^102]: [lewissilkin.com](https://lewissilkin.com/en/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo)
[^103]: [iubenda.com](https://iubenda.com/blog/ai-omnibus-adopted-august-2-obligations-july-2026)
[^104]: [ropesgray.com](https://ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation)
[^105]: [mondaq.com](https://mondaq.com/unitedstates/new-technology/1790418/what-to-know-about-colorados-repeal-and-replacement-of-its-landmark-ai-act)
[^106]: [pearlcohen.com](https://pearlcohen.com/federal-court-approves-1-5-billion-anthropic-copyright-settlement-largest-in-history)
[^107]: [anthropic.com](https://anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation)
[^108]: [aiweekly.co](https://aiweekly.co/alerts/alphabet-posts-1276b-q3-with-google-cloud-up-103-to-307b-as-2027-capex-set-to)
