---
id: i12-dev-tools-cloud-security-primer
title: "Dev tools, cloud and security: industry primer"
section: industries
order: 13
minutes: 106
level: reference
status: researched-unchecked
as_of: 2026-11-11
summary: "The industry primer research behind the Dev tools, cloud and security brief."
group: industries
industry: i12-dev-tools-cloud-security
prereqs: [i12-dev-tools-cloud-security]
related: [i12-dev-tools-cloud-security-companies, i12-dev-tools-cloud-security-questions, i12-dev-tools-cloud-security-voices]
tags: [industry-playbook, developer-tools-and-cloud]
---

# Dev tools, cloud and security: industry primer

Part of the [Dev tools, cloud and security](#i12-dev-tools-cloud-security) brief.

Full breakdowns: [AWS](#i12-dev-tools-cloud-security-companies~aws), [Azure](#i12-dev-tools-cloud-security-companies~azure), [Google Cloud](#i12-dev-tools-cloud-security-companies~google-cloud), [GitHub and Copilot](#i12-dev-tools-cloud-security-companies~github-and-copilot), [Cursor](#i12-dev-tools-cloud-security-companies~cursor), [Postman](#i12-dev-tools-cloud-security-companies~postman), [BrowserStack](#i12-dev-tools-cloud-security-companies~browserstack), [Datadog](#i12-dev-tools-cloud-security-companies~datadog) and [Twilio](#i12-dev-tools-cloud-security-companies~twilio). [Short cards](#i12-dev-tools-cloud-security-companies~short-cards) for 11 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
Some numbers near the top of this page are marked Unconfirmed: no source has backed them yet.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read the module. Write where you got stuck.

**1. A 5,000-developer customer's coding-assistant bill doubled the month metering started. What do you change, and for whom?** Name the meter, the cap and the person who gets the alert. Check: the GitHub and Copilot card and Strategic questions: ways in.

**2. Your fintech's payments stopped for hours because one cloud region failed. What do you tell customers, and what do you build next?** Name the failure, the promise and the second path. Check: The last 24 months and the AWS card.

**3. Okta grows 11 percent while CrowdStrike grows 25 percent. Why, and what should Okta sell next?** Name the bundle that squeezes Okta and the new job it could own. Check: Short cards.

**4. Cursor pays model suppliers who also sell competing coding agents. What is your plan?** Name the dependency and the move that cuts it. Check: the Cursor card and Open fights and where moats are real or weak.

**5. Price an OTP product for Indian start-ups when carriers add fees and local SMS vendors undercut you.** Name the unit, the margin line and the compliance work. Check: the Twilio card and Model P&Ls.
:::

## Industry primer

### What job the industry does

**Cloud, developer tools and security are one stack that sells a single promise, which is that a company can run software without owning the machines, the build pipeline or the defences, and pays by use, by commitment or by seat.**

Start from the job. A company wants an app to be up at 3 a.m., a developer wants a change to reach customers by lunchtime, and a security lead wants to know that an attacker who gets in cannot do much. Cloud providers rent the computers and storage. Developer tools turn ideas into running code and keep that code healthy. Security products watch, block and prove. The three layers share customers, budgets and now the same AI engines, which is why one news cycle can mix a data-centre power deal, a coding-agent price change and a ransomware report.

Who pays differs by layer. The chief information officer and the finance team pay the hyperscalers (Amazon Web Services, Microsoft Azure, Google Cloud), usually under a multi-year commitment. Engineering managers and platform teams pay for developer tools, often per seat, and increasingly per unit of AI work. The chief information security officer pays for security, mostly as a subscription bundled into a platform. Individual developers use free tiers and then pull their employers into paying: GitHub counts more than 180 million developers and says nearly 80 percent of new ones try Copilot in their first week[^1] (data to Aug 2025, page updated Feb 2026).

The scale is now very large. Worldwide spending on cloud infrastructure services reached an estimated US$167.7 billion in the September 2026 quarter, up 55 percent a year earlier, with trailing twelve months near US$558 billion[^2] (Synergy Research, 30 Oct 2026). Synergy says AI-specific cloud services are about a third of that total[^2]. Security spending is a smaller pool: Gartner forecasts US$247.5 billion in 2026, up 13.6 percent[^3] (forecast of 24 Sep 2026, as relayed by a blog).

Four jobs matter for a product manager. **Rent capacity** (compute, storage, GPUs and TPUs, networks). **Build and ship** (code hosting, review, build, test, deploy, and now coding agents that write the change). **Run and observe** (monitoring, logs, incident response, cost control). **Protect and prove** (identity, endpoint, network and cloud security, plus the audits that let a bank or a ministry buy). A cloud outage, a leaked token and a surprise bill are three faces of the same failure: the customer trusted a layer they could not inspect.

India shows both halves. It is the second-largest developer base on GitHub, with 21.9 million developers and more than 5 million added in the year[^1] (2025 data). It is also a fast-growing buyer, with Gartner forecasting about US$17.5 billion of public cloud spending in 2026[^4] (1 Jun 2026).

What to carry into an interview: when someone names a product, say which of the four jobs it does, who signs the contract (CIO, engineering head, CISO, or the developer with a card), and what the meter is (a commitment, a seat, a token, a host or an event).

### How the money works

**Revenue is a mix of metered usage under big commitments, flat seats that are turning into metered AI credits, and security subscriptions, while the cost of the whole stack is now a capital race for chips, buildings and power.**

Dates are as of 10 Nov 2026 unless a row says otherwise. Prices are US dollars and change often.

| Revenue line | Who pays | Rate or size | As of | Source |
|---|---|---|---|---|
| Cloud usage (AWS) | Companies, on commitments | AWS net sales US$46.0 billion in a quarter, up 39 percent | 29 Oct 2026 |[^5] |
| Cloud usage (Azure) | Companies, on commitments | Azure US$33.2 billion in a quarter, up 48 percent | 28 Oct 2026 |[^6] |
| Cloud usage (Google) | Companies | Google Cloud US$30.7 billion, up 103 percent (includes Workspace) | 28 Oct 2026 |[^7] |
| Reserved and savings-plan discounts | Companies that commit | AWS Savings Plans up to 72 percent off on-demand; Azure reservations up to 72 percent on virtual machines | 2026 pages |[^8][^9] |
| Marketplace fee | Software vendors | AWS 3 percent on public SaaS, 3, 2 or 1.5 percent on private offers by deal size; Microsoft flat 3 percent | Jan 2024 and Jul 2026 |[^10][^11] |
| AI coding seat | Developers, teams | Copilot Pro US$10, Business US$19, Enterprise US$39 a month, with credits for usage from 1 Jun 2026 | 27 Apr 2026 |[^12] |
| Observability | Engineering teams | Datadog revenue US$1.20 billion in a quarter, up 35 percent; about 4,860 customers above US$100,000 | 4 Nov 2026 |[^13] |
| Edge and network | Companies, developers | Cloudflare revenue US$782.5 million, up 39 percent | 5 Nov 2026 |[^14] |
| Endpoint security | CISOs | CrowdStrike ending ARR US$5.84 billion, up 25 percent | 26 Aug 2026 |[^15] |
| Network and platform security | CISOs | Palo Alto next-generation security ARR US$9.10 billion, up 63 percent | 1 Sep 2026 |[^16] |

#### Consumption, committed spend and seat pricing

**The big clouds sell usage, but the contract is a promise to spend, and the discount is the price of that promise.**

A committed-spend deal (Microsoft calls it a Microsoft Azure Consumption Commitment, or MACC; AWS has an Enterprise Discount Program and Private Pricing Agreement; Google has committed use discounts) is a contract to spend a set sum over a set term for a lower rate. Microsoft's own page says eligible marketplace purchases count toward a MACC, and that 100 percent of the pretax amount of an "Azure benefit eligible" offer contributes[^17] (current page). That is why a software vendor wants a listing: the buyer spends a commitment it would otherwise risk leaving unused. One trade article notes that commitment crediting is often capped at about a fifth to a quarter of the total commitment, depending on the contract[^11] (17 Jul 2026), so check the cap.

Below the contract sit the workload-level commitments. Reserved capacity ties you to a size and region. Savings plans tie you to an hourly spend and are more flexible: AWS advertises up to 72 percent off on-demand[^8], and Azure's compute savings plan up to 65 percent against up to 72 percent for virtual machine reservations[^9]. Google offers spend-based commitments for one or three years and resource-based ones of up to six years on Compute Engine[^18]. These are best-case headline rates, not what a customer gets on every service.

Developer tools price on a different meter. The classic seat is flat. GitHub Copilot kept list prices (Pro US$10, Pro+ US$39, Business US$19, Enterprise US$39 a month) but moved on 1 Jun 2026 from premium requests to GitHub AI Credits, charged by tokens at each model's published rate; code completions stay included[^12]. GitHub's stated reason is that "a quick chat question and a multi-hour autonomous coding session can cost the user the same amount" under flat pricing[^12]. On the Microsoft call, management said credit consumption from agentic GitHub features more than doubled after usage billing began[^19] (28 Oct 2026).

Observability and security mostly price per host, per ingested volume or per event, and increasingly sell a flexible pool of credits across modules. The research did not open a current price page for these, so treat unit prices as unverified. The evidence of the credit model is in CrowdStrike's Falcon Flex, where accounts that adopted it hold more than US$2.29 billion of ARR, up 101 percent[^15] (26 Aug 2026).

::: idea
Pricing rule for any question here: seats are easy to sell and hard to defend once an agent does the work, while meters follow cost but give the buyer bill shock. The winning design is usually a seat with included credits, a budget cap the admin controls, and a clear overage rate.
:::

#### Margins, backlog and capex

**Cloud is highly profitable on the income statement, but the next two years are decided by how much cash goes into chips and buildings and how much of the backlog turns into revenue.**

AWS earned US$17.8 billion of operating income on US$46.0 billion of sales, about 38.7 percent (calculated from the release)[^5] (29 Oct 2026). Google Cloud earned US$11.1 billion at a 36.2 percent margin, up from 23.7 percent a year earlier[^20] (30 Oct 2026). Microsoft does not report Azure profit. Its Agents and Infra segment, which includes Azure, earned US$40.6 billion on US$76.8 billion, about 52.9 percent (calculated)[^6]. Microsoft Cloud gross margin fell to 66 percent from 68 percent, with about 65 percent guided next quarter[^21] (28 Oct 2026), a sign that AI capacity costs more to serve than the old mix.

Backlog is the promise of future revenue. Microsoft's commercial remaining performance obligation is US$677 billion, up 73 percent, with about 30 percent due within twelve months[^19] (28 Oct 2026). AWS says backlog is US$578 billion[^22] (29 Oct 2026, single secondary source), and Google Cloud's is US$561 billion with just over 55 percent expected to convert within 24 months[^20] (30 Oct 2026, single source). Added together the three are about US$1.8 trillion (calculated), but the definitions differ, and Microsoft does not say how much comes from OpenAI.

<figure class="chart"><figcaption><b>Contracted backlog at the three hyperscalers, Sep 2026</b> <em>US$ billion</em><span class="cs"> AWS backlog US$578 billion[^22]; Microsoft commercial remaining performance obligation US$677 billion[^6]; Google Cloud backlog US$561 billion[^20]. Microsoft's figure covers all commercial products, not Azure alone. As of 30 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Contracted backlog at the three hyperscalers, Sep 2026 (US$ billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">200</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">400</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">600</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">800</text><text class="ax" x="146" y="60.3" text-anchor="end">Microsoft</text><rect class="bar s1" x="152" y="29.5" width="413.0" height="52.2"/><text class="vl" x="569.0" y="59.3">677</text><text class="ax" x="146" y="137.0" text-anchor="end">AWS</text><rect class="bar s1" x="152" y="106.2" width="352.6" height="52.2"/><text class="vl" x="508.6" y="136.0">578</text><text class="ax" x="146" y="213.7" text-anchor="end">Google Cloud</text><rect class="bar s1" x="152" y="182.8" width="342.2" height="52.2"/><text class="vl" x="498.2" y="212.7">561</text></svg></figure>

The cash cost is the other side. Amazon expects about US$220 billion of cash capex in 2026 and its trailing twelve-month free cash flow was an outflow of US$42.4 billion[^5] (29 Oct 2026). Alphabet guides US$195 to 205 billion, spent US$51.4 billion in the quarter and had negative free cash flow of US$9.1 billion, and its shares fell about 12 percent the next day[^20] (30 Oct 2026). Microsoft guides about US$170 billion for calendar 2026, with about three-quarters of one quarter's spend going to short-lived assets such as chips[^19] (28 Oct 2026). Chips lose value in a few years, so depreciation will press margins as these assets enter service.

<figure class="chart"><figcaption><b>2026 capital spending guidance</b> <em>US$ billion</em><span class="cs"> Amazon about US$220 billion cash capex for 2026[^5]; Alphabet US$195 to 205 billion, midpoint shown[^20]; Microsoft about US$170 billion for calendar 2026, including finance leases[^19]. Definitions differ. As of 30 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="2026 capital spending guidance (US$ billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">62</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">125</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">188</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">250</text><text class="ax" x="146" y="60.3" text-anchor="end">Amazon</text><rect class="bar s1" x="152" y="29.5" width="429.4" height="52.2"/><text class="vl" x="585.4" y="59.3">220</text><text class="ax" x="146" y="137.0" text-anchor="end">Alphabet</text><rect class="bar s1" x="152" y="106.2" width="390.4" height="52.2"/><text class="vl" x="546.4" y="136.0">200</text><text class="ax" x="146" y="213.7" text-anchor="end">Microsoft</text><rect class="bar s1" x="152" y="182.8" width="331.8" height="52.2"/><text class="vl" x="487.8" y="212.7">170</text></svg></figure>

AI inference margin is the least visible number. Cloud and platform companies say demand exceeds supply: Microsoft said "Customer demand continues to exceed available supply"[^19] (28 Oct 2026, Microsoft management as quoted by Benzinga). For model labs that sell through these clouds, one report of Anthropic's filing says compute fell to 48 percent of revenue from 251 percent in Q1 2025, and calls inference margins positive[^23] (15 Aug 2026, updated 26 Oct 2026) <span class="badge unconfirmed">Unconfirmed</span>. For coding tools, the exposure is the other way: a flat seat plus an agent that runs for hours can cost more than it earns, which is the stated reason for GitHub's change.

Observability shows the software margin shape: Datadog's non-GAAP operating margin was 28 percent and GAAP 6 percent in the quarter[^13] (4 Nov 2026), the gap being stock pay and other items.

```diagram
type: flow
title: Who pays whom in the cloud and security stack
steps:
  - Customer commits | A company signs a spend commitment (MACC, EDP or committed use) and gets a discount for it.
  - Hyperscaler bills usage | AWS, Azure or Google Cloud meters compute, storage, GPUs and AI calls against that commitment.
  - Marketplace routes software | Software vendors sell through the cloud marketplace, keep most of the price, and the spend counts toward the buyer's commitment.
  - Partners and resellers take a slice | Resellers and integrators add services and keep a thin margin, which the marketplace fee squeezes.
  - Software vendors pay for compute | Developer tools, observability and security firms pay the clouds, and now model providers, for the capacity they resell.
  - Hyperscalers pay suppliers | Capex flows to chip makers, builders, power and land, which is where the US$590 billion of 2026 guidance goes (calculated).
```

### Value chain and who captures value

**Margin sits at the two ends of the chain, with the scarce chip and the scarce power, and in the middle with the three clouds, while tools and security earn it only by owning a workflow the customer cannot easily leave.**

| Layer | Who | Who pays | Where margin and power sit | Evidence |
|---|---|---|---|---|
| Chips and power | Nvidia, custom silicon (Google TPU, Amazon Trainium), utilities | Hyperscalers, neoclouds | Scarcity pricing while supply is short; custom chips let a cloud keep the margin | Google said nearly 100 customers use TPUs[^20]; Trainium and Graviton commitments each up more than 20 times[^22] (Oct 2026) |
| Data centres | Colocation firms, hyperscalers, Indian operators | Clouds, enterprises | Long leases; power access decides who can build | India about 1.6 GW in Jun 2026[^24] |
| Hyperscalers | AWS, Azure, Google Cloud | Enterprises, labs | The profit pool: segment margins of about 37 to 53 percent | AWS 38.7 percent (calculated), Google Cloud 36.2 percent[^5][^20] |
| Neoclouds and challengers | Oracle, CoreWeave, Crusoe, Nebius | Labs, AI firms | Fast growth on thin share; depends on a few big customers | Oracle about 4 percent and CoreWeave about 2 percent share in Q2 2026[^25] |
| Platforms and edge | Cloudflare, Vercel, Netlify | Developers, companies | Convenience and network position | Cloudflare revenue up 39 percent[^14] (5 Nov 2026) |
| Developer tools | GitHub, GitLab, Cursor, Postman, Datadog | Teams, firms | Workflow ownership; the model supplier now takes a cut | Datadog non-GAAP margin 28 percent[^13] (4 Nov 2026) |
| Security | CrowdStrike, Palo Alto, Wiz (Google), Okta | CISOs | Platform bundles beat point products | Palo Alto RPO US$21.2 billion, up 34 percent[^16] (1 Sep 2026) |
| Integrators and resellers | TCS, Infosys, resellers | Enterprises | Services margin, squeezed by marketplace fees | TCS is on the EU critical-provider list under DORA[^26] (19 Nov 2025) |
| End customers | Banks, retailers, start-ups, government | | They pay at every layer above | Gartner: security spending US$247.5 billion in 2026[^3] |

```diagram
type: flow
title: Where value is captured from silicon to customer
steps:
  - Chips and power | Scarce supply sets the price; custom chips shift some of it to the clouds.
  - Data centres | Buildings and grid links, where permits and power decide who can grow.
  - Hyperscalers | Three firms turn capacity into a service with segment margins near 37 to 53 percent.
  - Platforms and developer tools | Edge, code hosting, build and monitoring earn by owning the daily workflow.
  - Security | Identity, endpoint and cloud security sell trust, and bundle into platforms.
  - Integrators and resellers | Services firms assemble and run it for enterprises on thin margins.
  - End customers | Companies, governments and developers pay at every step.
```

Two shifts to watch. First, the clouds are now both landlord and competitor: Google closed its US$32 billion Wiz deal on 11 Mar 2026 after unconditional EU approval, while saying Wiz will keep serving AWS, Azure and Oracle Cloud[^27] (Mar 2026). Second, the model supplier is a hidden fourth party: a coding tool's gross margin depends on prices set by a lab that may also sell a rival product.

### Path of a code change from prompt to production

```diagram
type: flow
title: Path of a code change from prompt to production
steps:
  - Prompt and plan | A developer describes the change to an agent in the IDE or terminal, and the agent reads the repository and proposes a plan.
  - Generate and edit | The agent edits files and runs commands, spending tokens or credits on every step.
  - Local test and self-check | The agent runs unit tests and linters, and the developer reads the diff.
  - Pull request and review | The change opens as a pull request, and AI review plus a human reviewer check it.
  - CI, security scan and approval | Pipelines run tests, scan dependencies and secrets, and a policy gate decides if the change can merge.
  - Deploy and observe | The change ships behind a flag, and telemetry and error tracking watch for regressions.
```

Friction points sit at three joints. The first is cost: since 1 June 2026 Copilot bills by tokens at model API rates, so a long agent session can burn the included $10 of credits on a Pro plan.[^28] The second is review: agents produce more code than humans can read, so the pull request becomes the bottleneck, and AI review itself consumes Actions minutes. The third is trust: METR's 2025 trial found a 19% slowdown for experienced developers who believed they were faster.[^29]

### Path of a security incident from alert to postmortem

```diagram
type: flow
title: Path of a security incident from alert to postmortem
steps:
  - Detect and alert | An endpoint, identity or cloud sensor raises an alert, and a tool groups it with related signals.
  - Triage | An analyst or AI agent decides if the alert is real, how severe it is and who owns the affected system.
  - Contain | The team isolates the device, revokes tokens or blocks the network path to stop spread.
  - Report and notify | Legal and compliance start the clocks, including the CERT-In six hour report and the DPDP breach notice.
  - Eradicate and recover | The team removes the cause, patches, restores from clean backups and rotates secrets.
  - Postmortem | A blameless review records the timeline, root cause and fixes, and feeds new detections.
```

Friction is highest at triage and at reporting. Alert fatigue means real incidents sit in queues beside noise, which is why vendors sell AI investigation, such as Datadog's Bits AI and Scout model.[^30] In India the clocks start at once: CERT-In expects a report within six hours, and DPDP requires a detailed breach update to the Board within 72 hours once the main obligations apply.[^31] The July 2024 CrowdStrike outage showed that the security tool can be the incident.

### Market structure and shares

**Three firms hold roughly 61 percent of cloud infrastructure and are growing fast, but Amazon's share is slipping as Google and a ring of neoclouds gain, while dev tools and security are fragmented around a few platform leaders.**

| Market | Figure | Leaders and challengers | As of | Source |
|---|---|---|---|---|
| Cloud infrastructure, world | US$167.7 billion in a quarter, up 55 percent | Amazon 26, Microsoft 19, Google 16 percent | Q3 2026 |[^2][^32] |
| Cloud, prior quarter | US$143 billion, up 43 percent | Amazon 28, Microsoft 20, Google 15 percent | Q2 2026 |[^33] |
| Tier-two cloud | Oracle about 4 percent, CoreWeave about 2 percent | Crusoe, Nebius, Nscale | Q2 2026 |[^25] |
| Security spending | US$247.5 billion, up 13.6 percent | Cloud security US$16.6 billion | 2026 forecast |[^3] |
| Developers | More than 180 million on GitHub | India 21.9 million | 2025 data |[^1] |

Full breakdowns: [AWS](#i12-dev-tools-cloud-security-companies~aws), [Azure](#i12-dev-tools-cloud-security-companies~azure), [Google Cloud](#i12-dev-tools-cloud-security-companies~google-cloud), [GitHub and Copilot](#i12-dev-tools-cloud-security-companies~github-and-copilot), [Cursor](#i12-dev-tools-cloud-security-companies~cursor), [Postman](#i12-dev-tools-cloud-security-companies~postman), [BrowserStack](#i12-dev-tools-cloud-security-companies~browserstack), [Datadog](#i12-dev-tools-cloud-security-companies~datadog) and [Twilio](#i12-dev-tools-cloud-security-companies~twilio). [Short cards](#i12-dev-tools-cloud-security-companies~short-cards) for 11 more.

#### Cloud share and growth

Synergy counts enterprise spending on infrastructure services (IaaS, PaaS and hosted private cloud). The three shares move slowly, but the trend is clear. Amazon fell from 30 percent in Q4 2024 to 26 percent in Q3 2026. Google rose from 12 to 16 percent. Microsoft hovered at 19 to 21 percent. Add the three in Q3 2026 and you get 61 percent (calculated), so about 39 percent goes to everyone else, up from about 37 percent in Q3 2025 when the same three held 63 percent[^34] (20 Nov 2025). The Register's Q2 2026 text says the three hold 67 percent, which does not match its own shares that add to 63 (calculated)[^25], so this page uses the shares and not the total.

<figure class="chart"><figcaption><b>Cloud infrastructure share, selected quarters Q4 2024 to Q3 2026</b> <em>percent of worldwide spend</em><span class="cs"> Synergy Research shares for Amazon, Microsoft and Google; quarters are those the research could verify, so gaps are not drawn evenly. Q4 2024[^35]; Q3 2025[^36]; Q1 2026[^37]; Q2 2026[^33]; Q3 2026[^2]. As of 30 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Cloud infrastructure share, selected quarters Q4 2024 to Q3 2026 (percent of worldwide spend)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">8</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">15</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">22</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">30</text><text class="ax" x="52.0" y="264" text-anchor="middle">Q4 2024</text><text class="ax" x="204.5" y="264" text-anchor="middle">Q3 2025</text><text class="ax" x="357.0" y="264" text-anchor="middle">Q1 2026</text><text class="ax" x="509.5" y="264" text-anchor="middle">Q2 2026</text><text class="ax" x="662.0" y="264" text-anchor="middle">Q3 2026</text><polyline class="ln s1" fill="none" points="52.0,18.0 204.5,25.7 357.0,33.3 509.5,33.3 662.0,48.7"/><circle class="dot s1" cx="662.0" cy="48.7" r="3.5"/><text class="vl" x="656.0" y="40.7" text-anchor="end">26</text><polyline class="ln s2" fill="none" points="52.0,87.0 204.5,94.7 357.0,87.0 509.5,94.7 662.0,102.3"/><circle class="dot s2" cx="662.0" cy="102.3" r="3.5"/><text class="vl" x="656.0" y="94.3" text-anchor="end">19</text><polyline class="ln s3" fill="none" points="52.0,156.0 204.5,148.3 357.0,140.7 509.5,133.0 662.0,125.3"/><circle class="dot s3" cx="662.0" cy="125.3" r="3.5"/><text class="vl" x="656.0" y="117.3" text-anchor="end">16</text></svg><div class="lg"><span><i class="sw s1"></i>Amazon</span><span><i class="sw s2"></i>Microsoft</span><span><i class="sw s3"></i>Google</span></div></figure>

Synergy's reading of Amazon is "gradual erosion" through being outgrown, not lost customers: its share peaked in Q2 2022[^34] (Nov 2025). A reason Microsoft's share dipped in Q3 2026 while Azure grew 48 percent is not stated in the sources checked. One likely factor, an assumption, is that Synergy counts only infrastructure and platform services, so a fast-growing product mix elsewhere does not show up.

The company results tell a faster story. All three grew faster than a year earlier, and the order of growth is the reverse of the order of size.

<figure class="chart"><figcaption><b>Cloud segment revenue, quarter to 30 Sep 2026</b> <em>US$ billion</em><span class="cs"> AWS segment net sales[^5]; Azure[^6]; Google Cloud segment, which includes Workspace,[^7]. The three lines are not like for like. As of 29 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Cloud segment revenue, quarter to 30 Sep 2026 (US$ billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">12.5</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">37.5</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">50.0</text><text class="ax" x="153.7" y="264" text-anchor="middle">AWS</text><rect class="bar s1" x="82.5" y="36.4" width="140.8" height="211.6"/><text class="vl" x="152.9" y="32.4" text-anchor="middle">46.0</text><text class="ax" x="357.0" y="264" text-anchor="middle">Azure</text><rect class="bar s1" x="285.8" y="95.3" width="140.8" height="152.7"/><text class="vl" x="356.2" y="91.3" text-anchor="middle">33.2</text><text class="ax" x="560.3" y="264" text-anchor="middle">Google Cloud</text><rect class="bar s1" x="489.2" y="106.8" width="140.8" height="141.2"/><text class="vl" x="559.6" y="102.8" text-anchor="middle">30.7</text></svg></figure>

<figure class="chart"><figcaption><b>Year-on-year cloud growth, quarter to 30 Sep 2026</b> <em>percent</em><span class="cs"> AWS up 39 percent[^5]; Azure up 48 percent[^6]; Google Cloud up 103 percent[^7]. Google's base of US$15.2 billion a year earlier is the smallest of the three. As of 29 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Year-on-year cloud growth, quarter to 30 Sep 2026 (percent)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">38</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">75</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">112</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">150</text><text class="ax" x="153.7" y="264" text-anchor="middle">AWS</text><rect class="bar s1" x="82.5" y="188.2" width="140.8" height="59.8"/><text class="vl" x="152.9" y="184.2" text-anchor="middle">39</text><text class="ax" x="357.0" y="264" text-anchor="middle">Azure</text><rect class="bar s1" x="285.8" y="174.4" width="140.8" height="73.6"/><text class="vl" x="356.2" y="170.4" text-anchor="middle">48</text><text class="ax" x="560.3" y="264" text-anchor="middle">Google Cloud</text><rect class="bar s1" x="489.2" y="90.1" width="140.8" height="157.9"/><text class="vl" x="559.6" y="86.1" text-anchor="middle">103</text></svg></figure>

Do not compare the bars as like for like. Google Cloud's segment includes Workspace, so its growth overstates infrastructure momentum, and its base a year ago was US$15.2 billion[^20] (30 Oct 2026). Microsoft guided Azure growth of 49 to 50 percent in constant currency next quarter[^19] (28 Oct 2026). Amazon's chief executive projected AWS growth above 40 percent in both 2027 and 2028[^5] (29 Oct 2026). Each of these is a forecast by the seller.

The neoclouds are the share story to know. Synergy counts nine GPU-rental providers among the top 40 cloud providers and says AI cloud services grew 165 percent in Q2 2026[^25] (1 Aug 2026). One Synergy note of 2025 expects neocloud revenue to approach US$180 billion by 2030[^38] (Nov 2025), a forecast.

#### Dev tools, observability and security markets

A search turned up no independent share table for observability or AI coding tools, so the figures below are company-reported sizes, not shares.

| Company or segment | Latest figure | What it tells you | As of | Source |
|---|---|---|---|---|
| Datadog | Revenue US$1.20 billion, up 35 percent; full-year guide US$4.515 to 4.525 billion | Observability leader still growing above 30 percent | 4 Nov 2026 |[^13] |
| Cloudflare | Revenue US$782.5 million, up 39 percent; current RPO up 37 percent | Edge and network growing at its fastest in nearly four years | 5 Nov 2026 |[^14] |
| CrowdStrike | Ending ARR US$5.84 billion, up 25 percent; record net new ARR US$332.8 million | Endpoint leader reaccelerating | 26 Aug 2026 |[^15] |
| Palo Alto Networks | FY26 revenue US$11.48 billion; next-gen security ARR US$9.10 billion, up 63 percent | Platform bundling, helped by acquisitions | 1 Sep 2026 |[^16] |
| Cursor | More than US$4 billion annualised in early Jun 2026 (Forbes, via a stats page); bought by SpaceX for an implied US$60 billion on 14 Aug 2026 | AI coding tools reached scale in two years; model costs and ownership are in flux | Jun to Aug 2026 |[^39] <span class="badge unconfirmed">Unconfirmed</span> |
| GitHub | Agents open more than a third of all pull requests; agent-made pull requests up 6 times in six months | Coding agents are now a share of the workload | 28 Oct 2026 |[^19] |
| Cloud security | US$16.6 billion spend in 2026; securing AI about US$3 billion | A small but fast-moving slice of security | Sep 2026 forecast |[^3] |

Read the pattern. Security and observability vendors are growing 25 to 63 percent on subscription bases that are large (CrowdStrike and Palo Alto together are above US$14 billion of recurring revenue, calculated), which says buyers are consolidating onto platforms. AI coding is different: the revenue is huge and young, the buyer is the individual as much as the company, and the cost line is the model.

#### India's cloud and developer market

India is a buyer of cloud, a source of developers and a place the clouds want to build. Gartner expects end-user public cloud spending of about US$17.5 billion in 2026, up 28.1 percent from about US$13.7 billion, with IaaS up 40 percent to US$6.26 billion, PaaS up 25.4 percent to US$6.41 billion and SaaS up 18.9 percent to US$4.64 billion[^4] (1 Jun 2026). Gartner ties IaaS growth to demand for GPUs and AI-ready infrastructure, and says SaaS growth is moderate as firms trim licences.

On the supply side, JLL puts installed data-centre capacity at about 1.6 GW in June 2026 and expects about 6 GW by 2029, needing roughly US$110 billion[^24] (2 Sep 2026, single source, forecast). Microsoft, Google and Amazon have announced about US$70 billion of Indian investment, according to one report of the Budget debate[^40] (Feb 2026).

The people side is the lead. India has 21.9 million GitHub developers, up from 4.5 million in 2020 and ranked second, with GitHub projecting India as first by 2030[^1] (2025 data). The state also builds compute: the IndiaAI mission reports more than 38,000 GPUs on offer at about Rs 65 per GPU hour[^41] (30 Jun 2026). Who this helps in an interview: Razorpay and PhonePe are heavy cloud buyers whose choice of region, residency and vendor is shaped by the rules below, and Indian dev-tool firms such as BrowserStack and Postman sell into the 21.9 million developers. Company cards for those are in the sections that follow.

### Rules and regulators

**The rules that bind this stack in late 2026 are about who can leave a cloud, who must report an attack, where data and compute may sit, and which chips may travel, and most have a date inside the next 18 months.**

Status as of 10 Nov 2026. Items that the research could not confirm carry <span class="badge unconfirmed">Unconfirmed</span>.

| Regulator | Rule | Status | Date | Source |
|---|---|---|---|---|
| European Union | Data Act switching and egress rules | Switching charges banned from 12 Jan 2027; Omnibus changes proposed | Jul 2026 |[^42] |
| UK CMA | Cloud: voluntary commitments by AWS and Microsoft; SMS probe into Microsoft | Probe opened, decision due Feb 2027 | 31 Mar and 14 May 2026 |[^43] |
| US FTC | Microsoft cloud, licensing and AI probe | Ongoing, no findings reported | Feb 2026 |[^44] |
| EU ESAs | DORA oversight of 19 critical ICT providers | In force; first list published | 19 Nov 2025 |[^26] |
| EU Commission | NIS2 referrals of four states | Court action | 9 Jul 2026 |[^45] |
| EU | Cyber Resilience Act reporting | Live from 11 Sep 2026 | 11 Sep 2026 |[^46] |
| EU | AI Act with Omnibus delay | High-risk duties moved to Dec 2027 and Aug 2028 | 27 May 2026 |[^47] |
| US BIS | AI chip export licensing | Case-by-case for H200-class to China, with conditions | 13 to 15 Jan 2026 |[^48] |
| US SEC | Cyber incident disclosure, Form 8-K Item 1.05 | In force | Since Dec 2023 |[^49] |
| EU Commission | Cloud and AI Development Act (sovereignty tiers) | Proposal, trilogue ahead | 3 Jun 2026 |[^50] |
| India MeitY | DPDP Rules 2025 | Phased; next step 13 Nov 2026 | 13 Nov 2025 |[^51] |
| India CERT-In | 6-hour incident reporting; AI vulnerability guidelines | In force; new guidelines 10 Jun 2026 | 2022 and Jun 2026 |[^52] |
| India MeitY | Cloud Selection Framework, empanelment | 30 providers empanelled | Mar and Sep 2026 |[^53] |
| US FedRAMP | 20x and CR26 | Mandatory for all providers from 1 Jan 2027 | Jun to Aug 2026 |[^54] |

### The last 24 months

**Since late 2024 developer tools, cloud and security went from "sell seats and storage" to "sell tokens, tasks and trust", and each step produced either a record bill, a record outage or a record deal.** Chronological, oldest first. The company each move touches is in brackets. Items before Nov 2024 are context only. Where a figure rests on one secondary site it carries <span class="badge unconfirmed">Unconfirmed</span>.

- **29 Jul 2025 (Microsoft and GitHub, every AI coding vendor).** Stack Overflow's survey found 84% of respondents use or plan to use AI tools, up from 76%, while 46% distrust the accuracy of the output, up from 31%. India was the most trusting large country at 56%.[^55]
- **11 Aug 2025 (Microsoft, GitHub).** GitHub's CEO Thomas Dohmke said he would leave and GitHub moved into Microsoft's CoreAI group under Jay Parikh, ending its run as a separate unit. Copilot had about 20 million users then.[^56]
- **Sep to Oct 2025 (Cursor, Cognition, Vercel).** Cognition raised at about $10B in Sep 2025 after buying Windsurf.[^57] Vercel closed a $300M Series F at $9.3B.[^58] <span class="badge unconfirmed">Unconfirmed</span>
- **19 to 20 Oct 2025 (AWS, and every AWS-hosted customer including Razorpay-style fintechs).** A latent race condition in the DynamoDB DNS system left the us-east-1 endpoint with no IP addresses. The event ran from 11:48 PM PDT on 19 Oct to 2:20 PM on 20 Oct, about 14 hours 32 minutes, with separate impact windows for DynamoDB, load balancers and EC2 launches.[^59]
- **29 Oct 2025 (Microsoft Azure, M365, Entra).** An inadvertent configuration change in Azure Front Door's global control plane stopped nodes loading correctly. Impact began near 3:45 PM UTC and Microsoft confirmed mitigation at 12:05 AM UTC on 30 Oct, about 8 hours 20 minutes. Entra ID, the Azure portal and App Service were hit.[^60]
- **3 Nov 2025 (AWS, Microsoft).** OpenAI signed a $38B, seven-year deal to rent AWS capacity, days after revising its Microsoft terms so Microsoft lost the right of first refusal. OpenAI also reportedly has a $300B Oracle contract and a $250B Azure commitment.[^61]
- **Nov 2025 (Cursor).** Cursor raised $2.3B at a $29.3B valuation with Nvidia and Google as new investors, and crossed $1B annualised revenue.[^62]
- **14 Nov 2025 (every Indian builder, Razorpay and PhonePe included).** India issued the DPDP Rules. Core duties start at 18 months, so mid-2027.[^63]
- **18 Nov 2025 (Cloudflare, and Indian sites behind it).** A database permissions change at 11:05 UTC made a query return duplicate rows, which doubled the Bot Management feature file. The proxy had a 200-feature limit against roughly 60 in use, so it panicked. Main impact cleared at 14:30 UTC and all services at 17:06 UTC. Cloudflare said it was not an attack.[^64]
- **19 Nov 2025 (security platforms).** Palo Alto agreed to buy Chronosphere for $3.35B, an observability move into Datadog's territory.[^65] The same article links a $25B CyberArk deal; a search result headline says it closed, which the research did not open. <span class="badge unconfirmed">Unconfirmed</span>
- **1 to 4 Dec 2025 (AWS).** At re:Invent AWS launched Trainium3 UltraServers (up to 144 chips, claimed 4.4x the compute of Trainium2) and three "frontier agents": Kiro autonomous agent, Security Agent and DevOps Agent.[^66]
- **Feb 2026 (Cursor).** Cursor reached $2B annualised revenue, per press accounts.[^62]
- **24 Feb 2026 (GitHub, Cursor, every buyer).** METR said its follow-up trial gave a raw speedup of 18% for returning and 4% for new developers, but called the data unreliable because many developers refused to work without AI. Its 2025 trial had found a 19 to 20% slowdown.[^67]
- **2 Mar 2026 (Postman, an Indian-founded dev-tool firm).** Postman launched API Catalog, native Git workflows and an Agent Mode that takes context from MCP servers such as GitHub, Sentry and CloudWatch. It claims 40 million developers and 500,000 organisations.[^68]
- **11 Mar 2026 (Google Cloud).** Google completed its $32B Wiz acquisition, its largest ever.[^69]
- **Mar 2026 (AWS, Microsoft).** Under UK CMA pressure both announced lower egress fees and better interoperability; the switching window went from 60 to 180 days at Microsoft and from 90 to 180 days at AWS.[^70]
- **Mar to Apr 2026 (GitHub, npm, all CI users).** Backdoored versions of Trivy, Bitwarden CLI, Checkmarx and npm packages stole credentials and tokens from people who installed them.[^71]
- **Apr 2026 (AWS, Google Cloud).** AWS Interconnect with Google Cloud reached general availability, with an Azure version in preview by Aug 2026.[^70]
- **18 Apr 2026 (Cursor).** Cursor was reported raising at least $2B at about $50B, with Andreessen Horowitz and Thrive co-leading and over 1 million paying customers.[^62]
- **19 to 21 Apr 2026 (Vercel, GitHub, npm).** Vercel disclosed unauthorised access to internal systems, reportedly via a compromised third-party AI tool, and said with GitHub, Microsoft and npm that none of its npm packages were affected.[^58] <span class="badge unconfirmed">Unconfirmed</span>
- **27 Apr 2026 (Microsoft, GitHub Copilot).** GitHub said Copilot moves from premium requests to token-based credits from 1 Jun. Business stays $19 and Enterprise $39 per user per month; fallback to cheaper models is removed.[^72]
- **May 2026 (Instructure, a cloud SaaS vendor to schools).** ShinyHunters stole data on over 30 million students and staff, then defaced Canvas login pages during finals.[^71]
- **19 May 2026 (GitHub, npm).** Attackers published 639 versions of 323 npm packages in about an hour using stolen tokens and fake provenance signatures; OpenAI said it was exposed.[^73]
- **27 May 2026 (Cognition, Windsurf).** Cognition raised over $1B at $26B with ARR of $492M, up from $73M a year earlier.[^57]
- **31 May 2026 (OpenAI, Anthropic, GitHub).** OpenAI's Codex passed 5 million users; it had 4 million weekly developers on 21 Apr.[^74] Claude Code's run-rate was about $8B in May per a Sacra-based compilation.[^75] <span class="badge unconfirmed">Unconfirmed</span>
- **1 Jun 2026 (Cursor).** Cursor cut the Teams annual seat to $32 and added a $120 Premium tier with five times the usage.[^76]
- **16 Jul 2026 (AWS).** A CloudFront VPC Origins fault ran 3 hours 33 minutes (07:45 to 11:18 UTC) and hit Hugging Face, Coda and Canvas.[^77]
- **12 Aug 2026 (neoclouds, Microsoft, Google).** CoreWeave had a $104B backlog at 30 Jun 2026 and $2.58B quarterly revenue against $1.21B a year earlier, with a net loss near $626M.[^78]
- **18 Aug 2026 (Razorpay, AWS).** Razorpay launched Vulcan, a payments foundation model trained on AWS with Nvidia GPUs. It claims 8 to 10% better payment success on live traffic.[^79]
- **26 Aug 2026 (CrowdStrike, Okta).** CrowdStrike posted Q2 FY27 revenue of $1.47B, ending ARR $5.84B (up 25%) and record net new ARR of $332.8M.[^80] Okta revenue was $805M, up 11%.[^81]
- **1 Sep 2026 (Palo Alto, GitLab).** Palo Alto's Q4 FY26 revenue was $3.41B, up 34%, with next-generation security ARR of $9.10B, up 63%.[^16] GitLab's quarter to Jul 2026 had revenue of $286.3M, up 21%.[^82]
- **Sep 2026 (Anthropic, Cursor, GitHub).** One secondary page says Anthropic's run-rate passed $100B, citing New York Times reporting.[^83] <span class="badge unconfirmed">Unconfirmed</span>
- **22 Sep 2026 (Microsoft Azure, India).** Azure's fourth India region, Hyderabad (India South Central), went live with three availability zones; early customers include HDFC Bank and Bajaj Finserv, and Microsoft's India commitment is $20.5B.[^84]
- **16 Oct 2026 (Microsoft, AWS).** The CMA said both were making progress on egress and interoperability, with Microsoft's strategic market status decision due that day and a spring 2027 review.[^70]
- **28 Oct 2026 (Google Cloud).** Cloud revenue was $30.7B, operating margin 36.2%, backlog $561B, and 2026 capex guidance $195B to $205B.[^20]
- **28 Oct 2026 (Microsoft Azure, GitHub).** Azure grew over 48%, Microsoft Cloud was $63.9B and commercial RPO $677B.[^85] Copilot daily users grew nearly 50% in the quarter and Microsoft did not give a total paying count; GitHub Copilot Fusion was pitched at up to 77% lower cost.[^86] Another report puts Q1 capex at $45.2B. <span class="badge unconfirmed">Unconfirmed</span>
- **29 Oct 2026 (AWS, Twilio).** AWS revenue was $46B, up 39%, operating income $17.8B, and Amazon's 2026 capex is about $220B.[^87] Twilio's revenue was $1.56B, up 20% (16% organic).[^88]
- **30 Oct 2026 (the market).** Synergy put Q3 cloud infrastructure spend at $167.7B, up 55%, with AWS 26%, Microsoft 19% and Google 16%.[^2]
- **4 to 5 Nov 2026 (Datadog, Cloudflare).** Datadog's revenue was $1.20B, up 35%, with about 4,860 customers over $100k.[^89] Cloudflare's was $782.5M, up 39%, its best quarter.[^14]

<figure class="chart"><figcaption><b>Cloud revenue growth, quarter ended Sep 2026, percent year on year</b> <em>percent</em><span class="cs"> AWS 39% (reported 29 Oct 2026)[^87]. Azure over 48% (28 Oct 2026)[^85]. Google Cloud 103%, $30.7B against $15.2B (28 Oct 2026)[^20]. The Google figure rests on one secondary source <span class="badge unconfirmed">Unconfirmed</span>.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Cloud revenue growth, quarter ended Sep 2026, percent year on year (percent)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">38</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">75</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">112</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">150</text><text class="ax" x="153.7" y="264" text-anchor="middle">AWS</text><rect class="bar s1" x="82.5" y="188.2" width="140.8" height="59.8"/><text class="vl" x="152.9" y="184.2" text-anchor="middle">39</text><text class="ax" x="357.0" y="264" text-anchor="middle">Azure</text><rect class="bar s1" x="285.8" y="174.4" width="140.8" height="73.6"/><text class="vl" x="356.2" y="170.4" text-anchor="middle">48</text><text class="ax" x="560.3" y="264" text-anchor="middle">Google Cloud</text><rect class="bar s1" x="489.2" y="90.1" width="140.8" height="157.9"/><text class="vl" x="559.6" y="86.1" text-anchor="middle">103</text></svg></figure>

Next date to watch: a search result says Palo Alto reports fiscal Q1 2027 on 18 Nov 2026; the research saw the headline only. <span class="badge unconfirmed">Unconfirmed</span>

### India versus global

**India is the largest developer talent pool the platforms are racing toward, a fast-growing data-centre market and a regulatory test case, but Indian dev-tool firms still bill in dollars and sell mostly abroad.**

- **Developers.** GitHub counted over 21.9 million developers in India, second to the US, with 5.2 million added in a year (31% growth, 14% of new developers worldwide). It projects over 57.5 million by 2030.[^90] This is why every AI coding vendor needs a rupee price and a Hindi-and-English support path.
- **Trust.** In the Stack Overflow 2025 survey 56% of Indian respondents trusted AI output against 28% in the US.[^55] Indian developers are early, willing buyers, which is a reason to test pricing there.
- **Data-centre capacity.** About 1.4 GW operated, expected to roughly double by 2027 and maybe grow fivefold by 2030.[^91] CBRE put stock near 1.5 GW and sees above 2 GW in 2026; Mumbai and Chennai hold about 70%.[^92] Two sources, two vintages, same direction.
- **Hyperscaler commitments.** See the chart. Microsoft added its fourth region at Hyderabad in Sep 2026.[^84]

<figure class="chart"><figcaption><b>Announced hyperscaler commitments for India, USD billion</b> <em>USD billion</em><span class="cs"> Microsoft total commitment to India as of 22 Sep 2026[^84]. Google about $15B over 2026 to 2030 and Microsoft's earlier $17.5B tranche[^92]. AWS $16.4B (Rs 1,36,500 crore) planned by 2030, announced Sep 2023, so an older vintage[^93]. Different dates and scopes; compare with care.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Announced hyperscaler commitments for India, USD billion (USD billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">6.2</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">12.5</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">18.8</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">25.0</text><text class="ax" x="146" y="60.3" text-anchor="end">Microsoft</text><rect class="bar s1" x="152" y="29.5" width="400.2" height="52.2"/><text class="vl" x="556.2" y="59.3">20.5</text><text class="ax" x="146" y="137.0" text-anchor="end">AWS</text><rect class="bar s1" x="152" y="106.2" width="320.1" height="52.2"/><text class="vl" x="476.1" y="136.0">16.4</text><text class="ax" x="146" y="213.7" text-anchor="end">Google</text><rect class="bar s1" x="152" y="182.8" width="292.8" height="52.2"/><text class="vl" x="448.8" y="212.7">15.0</text></svg></figure>

- **Rules that shape the product.** CERT-In directions require incident reports within six hours and 180 days of logs.[^94] DPDP Rules: breach notice to the Board without delay and a detailed report within 72 hours; core duties at 18 months; Significant Data Fiduciaries may not move specified data abroad; penalties up to Rs 250 crore.[^63] MeitY empanelment gates government workloads; AWS Mumbai was empanelled in 2017 and Hyderabad in 2023.[^93]
- **Captive centres.** Nasscom and Zinnov counted 2,117 GCCs with revenue just under $100B in May 2026.[^95] The parent's tooling contract often decides the stack (assumption), so India PMs at Microsoft or Google sell to GCC platform teams.
- **Indian dev-tool firms.** Postman claims 40M developers[^68]. BrowserStack has over 50,000 paying customers and an estimated $230M 2025 revenue (Sacra estimate).[^96] <span class="badge unconfirmed">Unconfirmed</span> DevRev raised $100.8M at $1.15B in Aug 2024; its 2024 revenue near $100M is an estimate from a data aggregator.[^97] <span class="badge unconfirmed">Unconfirmed</span>
- **Own-versus-rent.** PhonePe reports Rs 33.73 billion invested in its own infrastructure since 2016, over a million compute cores, and server cost near Rs 0.06 per transaction, in its IPO filing as reported Feb 2026.[^98] Razorpay in contrast builds on AWS.[^79]

| Question | India | Global |
|---|---|---|
| Developer base | 21.9M on GitHub, 31% growth[^90] | US largest; India passes it by 2030 on GitHub's projection[^90] |
| AI tool trust | 56% trust AI output[^55] | US 28%, UK 23% (same source, Jul 2025) |
| Cloud share | Not published by Synergy for India (no source found) | AWS 26, Microsoft 19, Google 16[^2] |
| Incident reporting | 6 hours to CERT-In[^94] | SEC and NIS2 windows differ (no source opened) <span class="badge unconfirmed">Unconfirmed</span> |
| Price points in rupees | Cursor and Copilot bill in dollars; a search turned up no rupee list price (assumption) | Copilot Business $19, Enterprise $39[^72] |

### Open fights and where moats are real or weak

**Moats are real where switching means rewiring data, identity or compliance, and weak where the product is a thin layer on someone else's model.** Each fight below ends with a verdict.

1. **Hyperscaler versus neocloud.** AWS is growing 39%, Azure 48% and Google Cloud 103%[^20], while CoreWeave holds a $104B backlog but a $626M quarterly loss.[^78] Neoclouds win on GPU availability now; hyperscalers win on the surrounding data and identity. Verdict: neocloud moat weak, hyperscaler moat real.
2. **AI coding tools versus model providers.** Cursor ($2B ARR) pays Anthropic and OpenAI for much of its inference, yet built its own Composer model, which costs about a tenth per token of Claude Opus (calculated from $0.50 and $5.00 input prices).[^76] Claude Code's run-rate is reported near $8B.[^75] <span class="badge unconfirmed">Unconfirmed</span> Verdict: IDE wrapper moat weak unless it owns a model or workflow data.
3. **GitHub versus Cursor.** GitHub has distribution (Copilot had 50 million users in the quarter to 30 Jun 2026)[^164] and the repo graph; Cursor has product pull and over 1 million paying customers.[^62] Verdict: GitHub moat real in the repo and enterprise procurement, weak in the editor.
4. **Observability consolidation.** Datadog grows 35% on $1.20B a quarter[^89] while Palo Alto bought Chronosphere.[^65] Verdict: telemetry data gravity is a real moat; pure dashboards are weak.
5. **Security platformisation.** Palo Alto's next-gen ARR grew 63% to $9.10B[^16] and Google closed Wiz for $32B.[^69] Okta grows only 11% as identity gets bundled.[^81] Verdict: platform bundle moat real; point-product moat weakening.
6. **Open source versus closed.** Microsoft says open-source model revenue on Foundry grew tenfold.[^86] Supply-chain worms hit npm twice in 2026.[^73] Verdict: open code wins adoption but pushes trust costs onto platform owners.
7. **Multi-cloud lock-in.** Free switching and at-cost multi-cloud transfers are now in UK commitments, and AWS Interconnect to Google is generally available.[^70] Verdict: egress moat shrinking; data, identity and committed spend remain real.

**Moat scorecard.** The table compresses the seven fights into one view you can redraw on a whiteboard.

| Fight | Real moat | Weak moat | Evidence |
|---|---|---|---|
| Hyperscaler vs neocloud | Data, identity, committed spend | GPU rental alone | Backlog $561B at Google vs $104B at CoreWeave[^20][^78] |
| Coding tools vs models | Own model, workflow data | Editor wrapper | Cursor ARR $2B, Composer priced near a tenth of Opus (calculated)[^76] |
| GitHub vs Cursor | Repo graph, procurement | Autocomplete | 50M Copilot users, quarter to 30 Jun 2026[^164] |
| Observability | Telemetry gravity | Dashboards | Datadog +35%[^89] |
| Security platform | Bundle, shared data | Point tools | Okta +11% vs Palo Alto NGS ARR +63%[^81][^16] |
| Open vs closed | Distribution | Licence alone | Open-source model revenue on Foundry up 10x[^86] |
| Multi-cloud | Data and identity | Egress fees | CMA-tracked switching window 180 days[^70] |

**How to use it.** Pick the fight that matches the company in the room. At Microsoft talk fights 3 and 7; at Google Cloud talk 1 and 5; at BrowserStack or DevRev talk 2, because AI testing and support agents face the same model-provider dependence.

### What PMs in this industry worry about

**The recurring worry is that growth and trust pull against each other: every AI feature raises cost per user while every outage or leaked secret cuts the trust the contract depends on.**

- **Gross margin on agents.** Flat-fee coding plans broke when sessions became long agent runs; GitHub said usage-based billing "supports a sustainable business" and Cursor cut its seat price while adding a premium tier.[^72][^76]
- **Concentration risk.** One DNS race condition took us-east-1 down for over 14 hours and one config push took Front Door down for about 8.[^59][^60]
- **Capacity.** Microsoft's CFO was reported saying demand still exceeds supply in Oct 2026, and Microsoft guided Azure growth of 49 to 50% for the next quarter. <span class="badge unconfirmed">Unconfirmed</span> Power and GPUs set the release schedule.
- **Supply-chain compromise and secret leaks.** A single hour put 639 package versions in play.[^73]
- **Trust in generated code.** 46% of developers distrust AI accuracy.[^55] METR's evidence on speedup is mixed.[^67]
- **Bill shock and rate limits.** Admin spend alerts became a launch feature.[^76]
- **Regulation.** Egress and licensing scrutiny in the UK, with a Microsoft strategic market status decision due 16 Oct 2026 and a spring 2027 review.[^70] In India the 6-hour CERT-In clock and DPDP's 72-hour detailed report mean the incident path is a product surface.[^94][^63]
- **Third-party and AI-tool risk.** The Vercel incident was reported as entering through a connected AI tool, and Klue's 2026 breach started from a 2022 pilot credential that was never revoked.[^58] <span class="badge unconfirmed">Unconfirmed</span>[^71] Every integration you ship is an attack path someone will ask you to defend.
- **Alert fatigue and developer-experience debt.** More agents mean more pull requests, more alerts and more review load. No source checked measures this, so say it as a hypothesis (assumption) and ask what review time per pull request does after agents arrive.
- **Sovereignty.** Microsoft pitches sovereign public and private cloud in India and says its regions align with MeitY guidance and DPDP duties.[^84] The PM question is which workloads must stay in-country and what that costs in features that arrive late.

::: idea
Interview habit: when asked about any product here, name its cost curve before its feature list. Cloud, coding agents and security all have a cost that rises with use, so pricing and guardrails are never an afterthought.
:::

### Metrics that matter

**Each layer has one number that proves customers got value and one that proves they can still trust the product.**

```diagram
type: tree
title: Driver tree for AI coding tool revenue
tree: |
  Net revenue from AI coding
    Paying seats
      Activated developers
        Time to first accepted suggestion
      Seat expansion inside a team
    Usage per seat
      Agent tasks per week
      Tokens per task
    Price realised
      Plan mix
      Overage and credits
    Cost and trust guardrails
      Inference cost per task
      Accepted-code defect rate
      Incidents and secret leaks
```

| Layer | North star | Inputs | Guardrails |
|---|---|---|---|
| Cloud infra | Revenue-generating consumption (AWS $46B a quarter[^87]) | Capacity online, backlog conversion (Google backlog $561B[^20]), workload wins | Availability, bill-shock tickets, capex per revenue dollar |
| Dev tools | Weekly active developers completing tasks with the tool | Activation, accepted-suggestion rate, agent tasks per week, seats (Cursor 1M+ paying[^62]) | Inference cost per task, defect rate, rate-limit complaints |
| Security | Threats stopped per customer and net new ARR (CrowdStrike $332.8M[^80]) | Modules per customer, deployment coverage, time to detect | False-positive rate, own-product outage risk, alert fatigue |
| Observability | Customers over $100k (Datadog about 4,860[^89]) | Products per customer, ingest volume | Cost per GB, pricing complaints |

### Strategic questions the industry faces

1. Will neoclouds survive as standalone businesses once hyperscaler capacity catches up?
2. How should GitHub price Copilot when agent sessions cost more than the seat?
3. Can GitHub keep the developer's first click against Cursor and Claude Code?
4. How would you stop AI coding bill shock for a 5,000-developer customer?
5. Copilot paid-seat growth slowed after a billing change: what happened?
6. What is the north star for a cloud security platform after a big acquisition?
7. How many paid AI coding seats could India support?
8. Should PhonePe or Razorpay build their own data centres or rent hyperscaler capacity?

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. Neocloud survival (strategy).**
- *Way in.* The interviewer tests whether you see that neoclouds rent scarcity. A stance to test: they survive while capacity is short and shrink when it is not.
- *Breaks down with.* Backlog divided by capex needed, against hyperscaler backlogs of $561B (Google) and $677B (Microsoft).[^20][^85]

**Q2. Copilot pricing (pricing).**
- *Way in.* Value per task is rising but a flat seat hides cost. A stance to test: keep the seat and meter the agent.
- *Breaks down with.* Margin per seat equals seat price plus overage minus inference cost.

**Q3. GitHub versus Cursor (strategy).**
- *Way in.* Distribution against product pull. A stance to test: defend the repo and win the agent.
- *Breaks down with.* Share of pull requests opened by agents, by vendor.

**Q4. Bill-shock guardrail (design).**
- *Way in.* The user is the engineering manager who dreads a surprise invoice.
- *Breaks down with.* Spend per task equals tokens times model price.

**Q5. Seat growth slowdown (RCA).**
- *Way in.* Rule out measurement before blaming price.
- *Breaks down with.* Seats equal new activations minus churn minus downgrades.

**Q6. Security platform north star (metrics).**
- *Way in.* Customers pay for fewer incidents, not more alerts.
- *Breaks down with.* ARR equals customers times modules times price per module.

**Q7. India AI coding seats (estimation).**
- *Way in.* Size the paying base, not the whole developer count.
- *Breaks down with.* Developers times professional share times paid share times annual price.

**Q8. Build or rent infrastructure (strategy).**
- *Way in.* Predictable, high-volume work favours owning; spiky work favours renting.
- *Breaks down with.* Cost per transaction equals fixed cost over volume plus variable cost.

### Feature and product stack {fold}

**This is the working list: one line per product, with what it does, who launched it, a number where one exists, and the question a PM should be able to answer about it.** Numbers carry a chip; lines without a number are qualitative on purpose. Items marked <span class="badge unconfirmed">Unconfirmed</span> are unconfirmed.

#### Cloud infrastructure and AI platforms

- **EC2 (AWS).** Rentable virtual machines in many sizes and chip types. AWS's $46.0B quarter ran at a $184B annual rate.[^99] *PM question:* how do you stop a buyer fleeing to a cheaper chip family?
- **S3 (AWS).** Object storage that became the default data lake. *PM question:* how much of lock-in is egress price versus data gravity?
- **Lambda (AWS).** Event-driven functions with no servers to manage; at a $1B revenue run rate.[^87] *PM question:* what does a cold start cost in user-visible latency?
- **Trainium and Graviton (AWS).** Amazon's own AI and general chips, built to cut cost per workload. *PM question:* do customers rewrite code for a 20% saving (assumption)?
- **Bedrock AgentCore (AWS).** Runtime and identity plumbing for running agents on AWS. *PM question:* who owns an agent's credentials when it acts for a user?
- **AWS Continuum for code vulnerabilities (AWS).** Finds, validates and fixes code flaws; went generally available in late October 2026.[^100] *PM question:* does a hyperscaler security tool undercut the security vendors it hosts?
- **Azure AI Foundry (Microsoft).** Model catalogue, hosting and agent tooling inside Azure. Azure's commercial backlog sits at $677B, up 73%.[^101] *PM question:* how does Foundry avoid becoming a thin wrapper over one lab?
- **Azure Front Door (Microsoft).** Global entry point and CDN for web apps; its October 2025 failure took down customers at once (not checked against a source, <span class="badge unconfirmed">Unconfirmed</span>). *PM question:* which config changes need a staged rollout?
- **Maia and Cobalt (Microsoft).** Microsoft's AI accelerator and Arm CPU. *PM question:* when do first-party chips become the default for Copilot workloads?
- **GKE and Cloud Run (Google).** Managed Kubernetes and serverless containers. *PM question:* is Cloud Run the simpler on-ramp for startups than GKE?
- **TPU (Google).** Google's AI accelerator, sold as cloud capacity. Google Cloud backlog is $561B.[^102] *PM question:* can TPU access be a wedge against Nvidia scarcity?
- **Vertex AI (Google).** Build, tune and serve models on Google Cloud. *PM question:* what keeps a team on Vertex when it uses another lab's model?
- **Google Cloud London region.** The europe-west2 power fault lasted 6 hours 8 minutes.[^103] *PM question:* what is the status-page promise when a zone loses power?
- **Oracle OCI (Oracle).** Fourth by share at 4%.[^104] *PM question:* why do large AI labs rent from Oracle?
- **CoreWeave and Nebius (neoclouds).** GPU-only clouds sold on speed of capacity. Nebius announced a $3.5B Citi financing facility in the week of 9 November 2026 <span class="badge unconfirmed">Unconfirmed</span>. *PM question:* what happens to a neocloud when hyperscaler supply catches up?
- **Yotta, CtrlS, E2E Networks (India).** Indian data centres and GPU clouds that pitch residency and IndiaAI-linked compute. *PM question:* do Indian banks pick them for residency or for price?

#### AI coding and developer tools

- **GitHub Copilot (GitHub, Microsoft).** Completions, chat, agent mode and a coding agent inside GitHub. Over 4.7M paid subscribers in the quarter to December 2025, up 75%[^165]; 50M users in the quarter to June 2026.[^164] The two are six months apart, so do not divide one by the other. *PM question:* what would you need to know to measure paid conversion?
- **Copilot AI Credits (GitHub).** From 1 June 2026 Copilot bills by tokens at model API rates; Pro stays $10 a month with $10 of credits.[^28] *PM question:* how do you stop bill shock without capping the heaviest, most valuable users?
- **GitHub Actions (GitHub).** Built-in CI/CD; Copilot code review also uses Actions minutes.[^28] *PM question:* does AI review make CI the new cost centre?
- **GitHub Codespaces and Advanced Security (GitHub).** Cloud dev environments and code scanning, secrets detection and Dependabot. *PM question:* should security checks run on the AI agent's code by default?
- **VS Code (Microsoft).** The editor that Copilot, Cursor (a fork) and others build on. *PM question:* what stops forks from taking the default editor position?
- **Cursor (Anysphere).** AI-first editor; above $4B annualised revenue in early June 2026.[^107] Pro is $20 a month, Business $40 per user, Ultra $200.[^108] *PM question:* how does Cursor survive depending on model labs that also sell coding agents?
- **Cursor Composer (Anysphere).** Cursor's own model, listed at $0.50 input and $2.50 output per million tokens on the standard tier.[^108] *PM question:* when does an in-house model beat paying a lab's rate?
- **Claude Code (Anthropic).** Terminal and IDE coding agent; run-rate above $2.5B on 12 February 2026.[^109] *PM question:* what is Anthropic's moat when it sells both the model and the agent?
- **OpenAI Codex (OpenAI).** Coding agent across CLI, IDE and cloud; reported at 20M weekly users by mid-August 2026.[^110] *PM question:* does a bundle with ChatGPT beat a specialist's depth?
- **Windsurf (Cognition).** AI IDE; its team was split between Google and Cognition in 2025 (not checked against a source, <span class="badge unconfirmed">Unconfirmed</span>). *PM question:* what do you owe users when a vendor is acquired mid-contract?
- **Replit Agent (Replit).** Browser-based build-and-host agent for non-experts; valued at $9B after a $400M round.[^111] *PM question:* where do hobbyists churn when the app needs real engineering?
- **Lovable (Lovable).** Prompt-to-app builder at $400M ARR with 146 employees, about $2.7M per employee (calculated).[^111] *PM question:* what do you measure after the first demo, retention or shipped apps?
- **v0 (Vercel).** Prompt-to-UI generator that deploys to Vercel. *PM question:* is the product the code or the hosting that comes with it?
- **JetBrains AI Assistant and Junie (JetBrains).** AI help and a coding agent inside IntelliJ-family IDEs. *PM question:* how do you keep loyal IDE users from trying a fork?
- **GitLab Duo (GitLab).** AI across GitLab's single platform for source, CI and security. *PM question:* does one platform beat best-of-breed once agents choose tools?
- **Rovo Dev (Atlassian).** Atlassian's coding agent tied to Jira and Bitbucket; business model is on the [B2B SaaS](#i11-b2b-saas-collaboration-crm) brief. *PM question:* does ticket context make an agent better than a pure editor?
- **Gemini Code Assist and Jules (Google).** Google's IDE assistant and asynchronous coding agent. *PM question:* can Google win developers who do not use Google Cloud?
- **Amazon Q Developer and Kiro (AWS).** AWS coding assistant and spec-driven agentic IDE. *PM question:* is the tool a feeder for AWS usage or a standalone business?
- **Stack Overflow 2026 survey (reference).** 66% of respondents use coding assistants or agents at work and 17.2% use no AI tools.[^112] *PM question:* what is the product for the 17%?

#### API, testing and observability

- **Postman (Postman).** API client, collections, mocks, monitors and an AI agent mode; Bengaluru-founded. 83.2% of 5,700+ 2025 respondents follow some API-first approach.[^113] *PM question:* what keeps teams paying once the free tier covers a solo developer?
- **Postman MCP and agent-ready APIs (Postman).** Tooling to expose APIs to agents; 24.3% design APIs with agents in mind.[^113] *PM question:* who owns the quality of an API that an agent calls?
- **BrowserStack Live and Automate (BrowserStack).** Real browsers and devices in the cloud for manual and automated tests; Indian-founded. *PM question:* how does it price device minutes against a team that owns a small device lab?
- **BrowserStack AI test agents (BrowserStack).** Agents that write, run and heal tests. *PM question:* what failure rate on self-healing tests makes teams stop trusting them?
- **Percy (BrowserStack).** Visual regression testing. *PM question:* how do you cut false positives from harmless pixel drift?
- **Datadog APM and infrastructure monitoring (Datadog).** Metrics, traces and logs on one platform; 35% growth to $1.20B in Q3 2026.[^114] *PM question:* what does a customer do when its bill outgrows its cloud bill?
- **Datadog Bits AI and Scout (Datadog).** AI investigation of incidents, now on a credits-based price; Scout 1.0 is its first specialised model.[^30] *PM question:* do credits make AI cost predictable or just harder to explain?
- **Datadog LLM Observability (Datadog).** Traces and quality checks for AI applications. *PM question:* who reviews a hallucination alert at 3 a.m.?
- **Grafana stack (Grafana Labs).** Open-source dashboards, Loki, Tempo, Mimir and a managed cloud. *PM question:* how does an open core vendor monetise against Datadog's convenience?
- **OpenTelemetry (CNCF).** Vendor-neutral instrumentation standard. *PM question:* what does a vendor offer that a standard cannot?
- **Sentry (Sentry).** Error and performance monitoring built around developers; Seer is its AI debugger. *PM question:* how do you rank which of 10,000 errors matters?
- **New Relic and Dynatrace.** Full-stack observability incumbents that compete on price and AI root-cause. *PM question:* can incumbents match Datadog's product pace?
- **Chronosphere (Palo Alto Networks).** Cloud-native observability that Palo Alto agreed to buy.[^115] *PM question:* why does a security vendor want observability data?

#### Edge, frontend and CPaaS

- **Vercel (Vercel).** Git-push deploys, preview URLs and the Next.js framework. *PM question:* how do you keep margins when bandwidth is the cost?
- **Netlify and Fastly.** Frontend hosting and CDN competitors. *PM question:* what is left to differentiate after the CDN?
- **Cloudflare Workers and Workers AI (Cloudflare).** Edge compute and hosted inference. Q3 2026 revenue $782.5M, up 39%.[^116] *PM question:* does GPU mix explain gross margin falling to 71.2% from 74.0%?[^116]
- **Cloudflare pay-per-crawl.** Lets sites charge AI crawlers. *PM question:* who sets the price when only a few crawlers matter?
- **Cloudflare R2 and Zero Trust.** Object storage with no egress fee, and access control. *PM question:* is free egress a wedge or a margin leak?
- **Twilio Programmable Messaging and Voice (Twilio).** APIs for SMS, voice, WhatsApp and email. Q3 2026 revenue $1.56B, up 20% reported and 16% organic.[^117] *PM question:* what stops a big customer from going direct to carriers?
- **Twilio Verify (Twilio).** One-time passwords and fraud checks. *PM question:* how does it price against passkeys that need no SMS?
- **WhatsApp Business API (Meta, via partners).** Template-based business messaging that is replacing SMS for many flows. *PM question:* who owns the customer relationship?
- **RCS and India DLT rules.** RCS is richer messaging on Android; TRAI's DLT regime requires registered sender IDs and templates for commercial SMS (not checked against a source, <span class="badge unconfirmed">Unconfirmed</span>). *PM question:* how do you cut template-approval delay for a Razorpay-type sender?

#### Identity and security

- **Okta Workforce Identity (Okta).** Single sign-on and multifactor for staff. Evercore's partner survey ranked Okta's pipeline momentum strongest among vendors surveyed in late October 2026.[^100] *PM question:* what do you sell once Entra bundles identity free?
- **Auth0 (Okta).** Developer-first customer identity. *PM question:* how do you stop developers from building login themselves?
- **Microsoft Entra ID (Microsoft).** Identity bundled with Microsoft 365. *PM question:* does bundling hurt buyer trust in neutrality?
- **Passkeys (Apple, Google, Microsoft).** Phishing-resistant login that replaces passwords. *PM question:* what is the recovery path when a user loses a phone?
- **CrowdStrike Falcon (CrowdStrike).** Cloud-native endpoint protection. Q2 FY27 revenue $1.47B, up 26%; net new ARR a record $332.8M.[^15] *PM question:* how do you ship kernel-level updates safely after the July 2024 outage?
- **Falcon Flex (CrowdStrike).** Flexible credit-style licensing across modules; ARR above $2.29B, up 101%.[^15] *PM question:* what does a customer owe if it never uses the credits?
- **Prisma, Cortex and XSIAM (Palo Alto Networks).** Cloud, endpoint and SOC platform products. Fiscal Q1 2027 revenue is guided at $3.30B to $3.31B.[^118] *PM question:* does platformization help customers or only the vendor?
- **CyberArk (Palo Alto Networks).** Privileged-access and machine identity, bought in February 2026.[^118] *PM question:* who governs an AI agent's access to production?
- **Wiz (Google Cloud).** Agentless cloud posture; closed 11 March 2026.[^119] *PM question:* can Wiz stay neutral across AWS and Azure under Google ownership?
- **Zscaler Zero Trust Exchange (Zscaler).** Cloud proxy replacing the VPN; targets more than $8B ARR by fiscal 2031.[^120] *PM question:* what does an Indian bank do about latency to the nearest point of presence?
- **SentinelOne (SentinelOne).** Endpoint and AI-driven SOC. *PM question:* how does a challenger win against a platform bundle?
- **Snyk (Snyk).** Developer-first scanning of code, dependencies and containers. *PM question:* who fixes the finding, the developer or an agent?
- **Supply-chain defences (npm, GitHub, Sigstore).** Signing, provenance and trusted publishing against attacks like Shai-Hulud and XZ. *PM question:* how much friction will maintainers accept?
- **AI-found vulnerabilities (PHP Foundation, October 2026).** Critical PHP flaws found with AI help triggered a global patching scramble.[^100] *PM question:* how do you triage when finders outpace fixers?

### Who the platform serves {fold}

**Developer and security tools serve eleven different buyers, and most product failures come from building for one while selling to another.** The table gives the need and the typical failure for each. Evidence on use comes from the Stack Overflow 2026 survey: 66% of respondents use coding assistants or agents at work, 17.2% use no AI tools, and only 6.6% trust AI for important work decisions.[^112][^121]

| Segment | What they need | Where tools fail them |
|---|---|---|
| Professional developers | Speed, flow, trusted output, no context switching | Plausible but wrong code, rate limits mid-task, review burden |
| Students and learners | Explanations, free tiers, low cost | Tools that write the answer so nothing is learned |
| Kids and teens learning to code | Visual feedback, safe sandboxes, parental controls | Adult-grade complexity, data privacy gaps |
| Hobbyists and indie builders | Cheap hosting, quick start, one bill | Surprise overage bills, lock-in to a platform |
| Startups | Free credits, simple deploys, no ops team | Costs that jump at scale, thin support |
| Mid-market | Predictable bills, a few integrations, SSO | Per-seat plus usage pricing that is hard to forecast |
| Large enterprise and regulated (banks, healthcare) | Audit, residency, access control, vendor risk review | Slow procurement, tools that train on code, unclear data paths |
| Indian IT services and GCCs | Scale across thousands of engineers, client-approved tools | Client contracts that ban some AI tools, per-seat cost at volume |
| Platform, SRE and security teams | Fewer alerts, clear ownership, automation | Alert fatigue, dashboards nobody owns, tool sprawl |
| CIO, CISO and FinOps buyers | Control, consolidation, a bill they can predict | Committed spend that goes unused, shadow AI tools |
| Non-developers vibe coding | Describe an app, get a working app | Apps with no auth, no tests and no one who can fix them |

**Professional developers.** They adopt tools bottom-up and drop them fast. Among daily AI users, 30.9% spend four or more hours a day with AI, and 48% of all respondents trust AI only when they can verify it.[^122][^121] The product job is verification, not generation.

**Students, kids and teens.** Learners use AI code generation (52.7% of those learning to code) and documentation (58.9%) more than Stack Overflow (33.8%).[^112] For minors the DPDP Rules treat children's data as a main obligation from 13 May 2027, so any teen product needs verifiable parental consent by design.[^31]

**India angle.** India added more than 5.2 million GitHub developers in 2025, the largest single-country gain, and is on track to supply one in three new developers by 2030.[^123] That makes India a volume market for free and low-price tiers, and a harder one for per-seat enterprise pricing because GCC and services teams negotiate at scale and clients often dictate which tools are allowed.

**Non-developers.** Lovable reached $400M ARR with 146 staff and Replit was valued at $9B.[^111] The risk sits after the demo: a prompt-built app with no login hardening is a security incident waiting for an owner.

### Model P&Ls {fold}

**Cloud, developer tools and security make money in four different ways: hyperscalers rent capacity and earn about 39 cents of operating profit on each revenue dollar while spending more than all of it on capex, AI coding seats barely clear their model bill, usage platforms keep 49 to 80 cents after cost of revenue, and security platforms sell breadth.**

The four models below are representative, not any company's accounts. Models 1, 3 and 4 use the quarter ended 30 Sep 2026 (Palo Alto: quarter ended 31 Jul 2026) and are shown per $100 of revenue. Model 2 is one paid seat for one year, with list price from GitHub and every cost line an assumption. Figures are as of 10 Nov 2026. Rounding can make a column add to 99.9 or 100.1.

#### Model 1: Hyperscale cloud infrastructure and platform (proxy: AWS segment, cross-checked with Microsoft Intelligent Cloud and Azure and with Google Cloud; unit: $100 of cloud revenue)

**A hyperscaler turns $100 of revenue into about $39 of operating profit, but 20 of the $100 is already depreciation on servers bought earlier, and the capex now being spent is more than a full quarter of revenue, so the next few years of margin depend on how fast new capacity sells.**

Unit and base: $100 of AWS segment revenue, using Amazon's third quarter of 2026 (quarter ended 30 Sep 2026). AWS sales were $45,984M, segment operating expenses $28,211M and operating income $17,773M, a 38.7% margin[^124][^125]. The 10-Q puts AWS depreciation and amortisation at $9,230M, up from $5,648M a year earlier, and says technology infrastructure depreciation is allocated to segments by usage, with most going to AWS[^126]. Amazon does not split the other $18,981M of AWS costs (calculated), so those lines are assumptions that add up to the reported total. At an assumed Rs 90 a dollar, $100 of cloud revenue is Rs 9,000 (assumption on the exchange rate). Shares are percent of revenue; one-decimal rounding makes the cost lines add to 41.2 against 41.3 unrounded.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Cloud revenue** | **$100.0** | **100%** | Usage hours x price per hour x (1 - committed-spend discount); mix of compute, storage, database, AI | AWS segment sales $45,984M, up 39%[^124] |
| Depreciation and amortisation | $20.1 | 20.1% | Servers, chips and buildings bought earlier, written off over their useful lives; step cost that follows capex with a lag | $9,230M of $45,984M (calculated)[^126] |
| Power, rent and data-centre running costs | $11.0 | 11.0% | Megawatts used x price per megawatt-hour; leased sites; hardware repair; staff on site | assumption: share of the $18,981M of non-depreciation cost, not disclosed |
| Network and bandwidth | $5.0 | 5.0% | Fibre, subsea capacity, internet transit, internal traffic between regions | assumption: not disclosed |
| Support and partner costs | $7.0 | 7.0% | Support staff, marketplace and reseller fees, credits to partners | assumption: not disclosed |
| Research and development | $12.0 | 12.0% | Engineers building services, chips and models; fixed per release | assumption: not disclosed |
| Sales and marketing | $4.4 | 4.4% | Account managers, solution architects, events, startup credits | assumption: not disclosed |
| G&A and other | $1.8 | 1.8% | Corporate overhead allocated to the segment | assumption: balancing line |
| **Operating profit** | **$38.7** | **38.7%** | Revenue minus the seven cost lines above | $17,773M, 38.7%[^125] |

<figure class="chart"><figcaption><b>Hyperscale cloud: $100 of revenue to operating profit ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. AWS Q3 2026 (quarter ended 30 Sep 2026) revenue, depreciation and operating income, as of 10 Nov 2026; the split of the other costs is assumption. Anchors:[^124][^126]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Hyperscale cloud: $100 of revenue to operating profit ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.0</text><rect class="bar s1" x="61.5" y="18.0" width="48.8" height="236.0"/><text class="vl" x="85.9" y="14.0" text-anchor="middle">100.0</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Revenue</text><rect class="bar s2" x="129.3" y="18.0" width="48.8" height="47.4"/><text class="vl" x="153.7" y="14.0" text-anchor="middle">-20.1</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Depreciation</text><rect class="bar s2" x="197.0" y="65.4" width="48.8" height="26.0"/><text class="vl" x="221.4" y="61.4" text-anchor="middle">-11.0</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Power and facilities</text><rect class="bar s2" x="264.8" y="91.4" width="48.8" height="11.8"/><text class="vl" x="289.2" y="87.4" text-anchor="middle">-5.0</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Network</text><rect class="bar s2" x="332.6" y="103.2" width="48.8" height="16.5"/><text class="vl" x="357.0" y="99.2" text-anchor="middle">-7.0</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Support and partners</text><rect class="bar s2" x="400.4" y="119.7" width="48.8" height="28.3"/><text class="vl" x="424.8" y="115.7" text-anchor="middle">-12.0</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">R&amp;D</text><rect class="bar s2" x="468.2" y="148.0" width="48.8" height="10.4"/><text class="vl" x="492.6" y="144.0" text-anchor="middle">-4.4</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">Sales and marketing</text><rect class="bar s2" x="535.9" y="158.4" width="48.8" height="4.2"/><text class="vl" x="560.3" y="154.4" text-anchor="middle">-1.8</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">G&amp;A and other</text><rect class="bar s1" x="603.7" y="162.7" width="48.8" height="91.3"/><text class="vl" x="628.1" y="158.7" text-anchor="middle">38.7</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Operating profit</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Each subtotal ties to the filing: $20.1 plus $41.2 of other costs is $61.3 of cost, and $100.0 less $61.3 is $38.7 (calculated, checked with a script). On a customer spending $1M a year, the same shape gives about $387,000 of operating profit before tax (calculated).

Two peers show the same shape with different mixes. Google Cloud earned $11,121M on $30,709M in Q3 2026, a 36.2% operating margin, up from 23.7% a year earlier, and its revenue includes sales of TPU systems[^127][^128]. Microsoft reported Azure revenue of $33,165M and Microsoft Cloud gross margin of 66%, down on a year earlier because of the mix shift to Azure, with about 53% operating margin for Microsoft Cloud[^6][^129]. Microsoft's own segment lines were recast in September 2026, so use the company-wide cloud ratios, not the old Intelligent Cloud segment.

The spend behind the margin is the unusual part. AWS added $57,116M of property and equipment in the quarter, which is 124% of its revenue (calculated), and Amazon guided to about $220B of cash capex for 2026 against a backlog of about $578B[^126]. Alphabet spent $51.4B in the quarter and guides $195B to $205B for 2026, with a Cloud backlog of $561B[^128]. Microsoft spent $45.2B in Q1 FY27, about three quarters of it on short-lived assets such as CPUs and GPUs[^129].

**Cost and revenue functions.**
- Revenue = sum over customers of (units used x list price x (1 - discount)). Committed-spend discounts trade price for a multi-year backlog, which is why backlog ($578B at AWS, $561B at Google Cloud) matters as much as revenue.
- Depreciation per $100 = (capex in service / useful life) / revenue. It is a step cost: it rises when new capacity goes live and does not fall when usage dips. Depreciation was 17.1% of AWS revenue in Q3 2025 and 20.1% in Q3 2026 (calculated)[^126].
- Power cost per $100 = (megawatts per $100 of revenue) x price per megawatt-hour. It is variable with load but capped by the grid connection, so scarce power sets how much revenue a site can earn. Power, network and support are assumptions here; ask for them in a case.
- Operating margin = utilisation x price per unit of capacity minus cost per unit of capacity. A point of extra utilisation on a fixed base drops almost fully to profit, which is why idle racks are the main risk.

**Where it leaks.**
- Depreciation catch-up: capex ran at 124% of revenue while depreciation took 20% of revenue (calculated), so future depreciation will rise. The line hit is depreciation; shareholders feel it first, then customers through price.
- AI mix dilution: Microsoft Cloud gross margin fell to 66% on the Azure mix shift and is guided to about 65% next quarter[^129]. GPU-heavy revenue carries more hardware cost per dollar. The line hit is depreciation and power; the cloud buyer feels it as scarce capacity and higher AI prices.
- Capacity not yet earning: servers are bought and depreciated before the backlog turns into revenue, so a demand miss leaves stranded cost. The line hit is depreciation and facilities.
- Discount creep: large committed customers negotiate price down as they scale, so revenue per unit falls while cost per unit does not. The line hit is revenue; small customers pay list price and subsidise the discount.
- Concentration risk for customers: when a region fails, the customer bears the loss and the provider gives a service credit. Check the post-incident reports before quoting any outage cost.

**Probe in a case.**
- Depreciation line: ask for capex per quarter, useful life by asset class and the share of short-lived assets. If useful lives were extended, margin was lifted without any customer paying more.
- Revenue line: ask how much of revenue is committed-spend versus on-demand, and the weighted discount. The answer decides how safe the backlog is.
- Power line: ask for contracted megawatts, cost per megawatt-hour and the lead time to energise a site. In India, ask how a hyperscale region in Mumbai or Hyderabad is powered, and what data-localisation rules add (assumption that this is a likely follow-up).
- Gross-margin check: compare the AI revenue mix with the Microsoft Cloud 66% figure and ask whether the AI line earns the blended margin or less.
- Sales and marketing line: ask how much goes to startup credits and partner fees versus direct sales, and what share of new revenue comes from the top 100 accounts.
- Utilisation: ask what share of installed capacity is sold; a case answer that holds utilisation fixed is incomplete.

#### Model 2: AI coding assistant subscription (proxy: GitHub Copilot and Cursor; unit: one paid seat per year)

**An AI coding seat sells for about $19 a month, but the model bill for a heavy user can match the whole price, so the P&L turns on one line: how much of the seat's included usage is spent, at what cost per unit of work, and who pays for the free users on top.**

Unit and base: one paid seat for one year, in US dollars. This model uses GitHub Copilot Business at $19 a month, or $228 a year (calculated), because it is a public list price[^130]. At an assumed Rs 90 a dollar that is about Rs 20,500 a year, or Rs 1,710 a month (assumption on the exchange rate). No company reports a per-seat cost of serving, so every cost line is an assumption, tested against reported margins. Microsoft gave no Copilot seat count in October 2026 and said the company "did not disclose" an update, though GitHub had 4.7 million paid Copilot subscribers, up 75% on a year earlier, at the January 2026 report[^129][^131].

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Subscription revenue** | **$228** | **100%** | Paid seats x monthly price x 12; plan mix between Pro $10, Business $19, Pro+ $39, Enterprise $39 | Business $19 a month list[^130] |
| Model inference (chat and agents) | $85 | 37.3% | Credits used per seat x cost per credit; agent sessions burn far more tokens than chat | assumption: 45% of the $19 credit pool used at list price is about $103, less pooling and wholesale terms; credit rate is $0.01[^130] |
| Completions, indexing and hosting | $15 | 6.6% | Inline suggestions use small models and do not draw credits; code index, storage, serving | assumption; completions are unlimited and uncharged on every plan[^130] |
| Free-tier and student cost | $22 | 9.6% | Free users per paid seat x cost per free user; free plan is capped at 2,000 completions a month | assumption: 2 free or student users per paid seat at $11 a year each; cap from[^130] |
| Support and payment fees | $8 | 3.5% | Card fees, support staff, abuse and fraud handling | assumption |
| **Gross profit** | **$98** | **43.0%** | Revenue minus the four cost lines | assumption; Sacra says Cursor reached slight gross-margin profitability in April 2026[^132]; SaaStr puts inference-first companies at 50 to 60%[^133] |
| Research and development | $45 | 19.7% | Engineers, model post-training, evaluation, agent runtime | assumption |
| Sales and marketing | $40 | 17.5% | Free-to-paid conversion, developer relations, enterprise sales and partners | assumption |
| G&A | $10 | 4.4% | Finance, legal, trust and safety | assumption |
| **Operating profit** | **$3** | **1.3%** | Gross profit minus three lines | assumption; shows how thin the seat is |

<figure class="chart"><figcaption><b>AI coding assistant: one paid seat, one year ($ per seat)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Revenue is the Copilot Business list price ($19 a month); every cost line is assumption, tested against reported Cursor margins. As of 10 Nov 2026. Anchors:[^130][^132]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="AI coding assistant: one paid seat, one year ($ per seat) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">60</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">120</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">180</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">240</text><rect class="bar s1" x="60.5" y="29.8" width="43.9" height="224.2"/><text class="vl" x="82.5" y="25.8" text-anchor="middle">228</text><text class="ax" x="86.5" y="268" text-anchor="end" transform="rotate(-35 86.5 268)">Revenue</text><rect class="bar s2" x="121.5" y="29.8" width="43.9" height="83.6"/><text class="vl" x="143.5" y="25.8" text-anchor="middle">-85</text><text class="ax" x="147.5" y="268" text-anchor="end" transform="rotate(-35 147.5 268)">Model inference</text><rect class="bar s2" x="182.5" y="113.4" width="43.9" height="14.7"/><text class="vl" x="204.5" y="109.4" text-anchor="middle">-15</text><text class="ax" x="208.5" y="268" text-anchor="end" transform="rotate(-35 208.5 268)">Completions and hosting</text><rect class="bar s2" x="243.5" y="128.1" width="43.9" height="21.6"/><text class="vl" x="265.5" y="124.1" text-anchor="middle">-22</text><text class="ax" x="269.5" y="268" text-anchor="end" transform="rotate(-35 269.5 268)">Free-tier cost</text><rect class="bar s2" x="304.5" y="149.8" width="43.9" height="7.9"/><text class="vl" x="326.5" y="145.8" text-anchor="middle">-8</text><text class="ax" x="330.5" y="268" text-anchor="end" transform="rotate(-35 330.5 268)">Support and fees</text><rect class="bar s1" x="365.5" y="157.6" width="43.9" height="96.4"/><text class="vl" x="387.5" y="153.6" text-anchor="middle">98</text><text class="ax" x="391.5" y="268" text-anchor="end" transform="rotate(-35 391.5 268)">Gross profit</text><rect class="bar s2" x="426.5" y="157.6" width="43.9" height="44.2"/><text class="vl" x="448.5" y="153.6" text-anchor="middle">-45</text><text class="ax" x="452.5" y="268" text-anchor="end" transform="rotate(-35 452.5 268)">R&amp;D</text><rect class="bar s2" x="487.5" y="201.9" width="43.9" height="39.3"/><text class="vl" x="509.5" y="197.9" text-anchor="middle">-40</text><text class="ax" x="513.5" y="268" text-anchor="end" transform="rotate(-35 513.5 268)">Sales and marketing</text><rect class="bar s2" x="548.5" y="241.2" width="43.9" height="9.8"/><text class="vl" x="570.5" y="237.2" text-anchor="middle">-10</text><text class="ax" x="574.5" y="268" text-anchor="end" transform="rotate(-35 574.5 268)">G&amp;A</text><rect class="bar s1" x="609.5" y="251.1" width="43.9" height="2.9"/><text class="vl" x="631.5" y="247.1" text-anchor="middle">3</text><text class="ax" x="635.5" y="268" text-anchor="end" transform="rotate(-35 635.5 268)">Operating profit</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $228 less $130 of cost of revenue is $98 of gross profit, and $98 less $95 of operating cost is $3 (calculated, checked with a script; 98/228 is 42.98%, shown as 43.0).

How to read the cost lines. GitHub states why it changed billing on 1 Jun 2026: agentic use brings much higher compute and inference demand, and under the old premium-request model "a quick chat question and a multi-hour autonomous coding session" could cost the user the same[^12]. It now meters tokens at each model's listed API rate, and Pro's $10 includes $10 of monthly AI credits (same source). Microsoft said agent-generated pull requests rose 6x in six months, agents now open more than a third of pull requests on GitHub, and credit use from agent features more than doubled since the new billing began[^129]. Cursor shows the other side. Its newsletter-reported ARR passed $4B in early June 2026 (Sacra: $4B in May 2026), and Sacra says it reached slight gross-margin profitability in April 2026 thanks to its own Composer models and cheaper routing, with large enterprise accounts profitable and individual accounts still losing money[^132]. An earlier report said Cursor had negative gross margins in August 2025, with a subset of individual users creating huge compute bills paid to Anthropic[^134]. A second-hand claim of minus 23% gross margin for the quarter to January 2026 sits behind The Information's paywall <span class="badge unconfirmed">Unconfirmed</span>.

**Cost and revenue functions.**
- Revenue per seat = list price x 12 x (1 - discount) + overage credits bought. Plans are fixed price while cost is variable, so the mix of light and heavy users sets the margin.
- Inference cost per seat = credits used x cost per credit. If GitHub's cost equals list API rates (assumption), a Pro+ seat with the full 7,000-credit allotment costs $70 against $39 of revenue, 79% above price (calculated)[^130]. The docs list a flex allotment on top of the base 3,900 credits; check whether the flex part is guaranteed.
- Free-tier cost per paid seat = free users per paid seat x cost per free user. It behaves like marketing spend: it falls only if conversion rises, which is the SaaStr point that inference is the new sales and marketing cost[^133].
- Own-model lever: moving requests from a frontier API to your own model lowers cost per credit but adds fixed training and serving cost. It pays only above a minimum volume.

**Where it leaks.**
- Heavy-user subsidy: one agentic power user can spend more than the seat price, while light users pay the same. The line hit is model inference; light users in the same pool pay for it.
- Promo credits above price: Business and Enterprise got $30 and $70 of monthly credits for June to August 2026 against $19 and $39 prices, 158% and 179% of price (calculated)[^12]. The line hit is inference; it is a deliberate cost to move customers onto the new meter.
- Free tier and student plans: free and student users get chat and agent allowances at no revenue, and inline completions stay unmetered on every plan[^130]. The line hit is free-tier cost, felt by the paying base through price.
- Model-provider dependence: the supplier is also a competitor and sets the price. Cursor's early margin trouble was tied to Anthropic bills[^134]. The line hit is inference; the seller of seats has no say in the input price.
- Bill shock: a developer who finds credits gone mid-sprint churns or blames the tool. Neither the Pro-tier user nor the team lead sees cost per task before it runs.

**Probe in a case.**
- Inference line: ask for the distribution of credits used per seat. The mean hides a long tail; the top decile of users decides margin.
- Revenue line: ask the mix of Pro, Business, Pro+ and Max, and what share of revenue is overage. Rising overage means the allowance is too small or users are shifting to agents.
- Free-tier line: ask the free-to-paid conversion rate and cost per free user. A rule is to cap the free tier so cost per free user stays below the lifetime margin of a paid user times conversion.
- Gross profit: ask whether enterprise seats carry a better margin than individual seats (Sacra says so for Cursor), and price the team plan on that basis.
- Own-model decision: ask what share of requests could move to a cheaper in-house model without a drop in accepted suggestions, and the volume at which serving cost beats API cost.
- Sales and marketing line: ask how much of new revenue is product-led versus sales-led, and whether free credits are counted as acquisition cost.

#### Model 3: Usage-based developer platform, observability and communications APIs (proxy: Datadog for software-like margins, Twilio as the low-gross-margin contrast; unit: $100 of revenue)

**Both companies bill by the unit, but Datadog keeps 80 cents of each revenue dollar after cost of revenue and spends 74 cents on building and selling, while Twilio keeps 49 cents and spends 39: the same usage meter gives a software margin when you sell your own product and a resale margin when you re-bill someone else's network.**

Unit and base: $100 of revenue, shown for one quarter each. Model 3a is Datadog's third quarter of 2026 (quarter ended 30 Sep 2026): revenue of $1,197.1M, up 35%[^114]. Model 3b is Twilio's third quarter of 2026 (same quarter end): revenue of $1,559.5M, up 20% reported and 16% organic[^117]. These are two companies' ratios used as shapes, not one company's accounts. The per-account view needs an assumption: Datadog has about 33,500 customers, so a year of revenue at the Q3 run rate is about $143,000 per customer (calculated), but about 4,860 customers with $100,000 or more of ARR generate about 91% of ARR, so the average hides a long tail of small accounts[^135]. All shares are percent of revenue and are rounded to two decimals so that every subtotal ties.

**3a. Datadog: software margin on a usage meter.**

| Line | Per unit ($ per $100) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Revenue | $100.00 | 100% | Monthly subscription based on usage, measured per unit (hosts, log volume, traces and so on) x unit price x (1 - commit discount) | $1,197.1M; usage-based billing per 10-K[^114][^136] |
| Cost of revenue | $19.81 | 19.81% | Payments to third-party cloud providers for hosting the product, plus operations and support staff; variable with the telemetry customers send | $237.2M (calculated from the filing)[^114]; line description[^136] |
| **Gross profit** | **$80.19** | **80.19%** | Revenue minus cost of revenue | $959.9M, GAAP gross margin 80%[^114] |
| Research and development | $41.06 | 41.06% | Engineers building new products and AI models; fixed per release; stock pay is $146.4M of the $491.6M | $491.6M[^114] |
| Sales and marketing | $25.34 | 25.34% | Field and inside sales, marketing, partner fees; mostly headcount | $303.3M[^114] |
| General and administrative | $7.55 | 7.55% | Finance, legal, corporate | $90.3M[^114] |
| **Operating profit (GAAP)** | **$6.24** | **6.24%** | Gross profit minus the three lines above | $74.7M, 6%[^114] |
| Memo: stock-based pay (inside the lines above) | $19.81 | 19.81% | Equity awards to staff; non-cash | $237.2M[^114] |
| Memo: operating profit (non-GAAP) | $27.93 | 27.93% | GAAP operating profit plus stock pay, acquired-intangible amortisation, employer payroll tax on stock and deal costs | $334.3M, 28%[^114] |

<figure class="chart"><figcaption><b>Usage-based platform (Datadog proxy): $ per $100 of revenue</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Datadog Q3 2026 (quarter ended 30 Sep 2026) GAAP ratios applied to $100 of revenue, as of 10 Nov 2026. Anchor:[^114]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Usage-based platform (Datadog proxy): $ per $100 of revenue ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.00</text><rect class="bar s1" x="64.2" y="18.0" width="62.7" height="236.0"/><text class="vl" x="95.6" y="14.0" text-anchor="middle">100.00</text><text class="ax" x="95.6" y="270" text-anchor="middle">Revenue</text><rect class="bar s2" x="151.3" y="18.0" width="62.7" height="46.8"/><text class="vl" x="182.7" y="14.0" text-anchor="middle">-19.81</text><text class="ax" x="182.7" y="270" text-anchor="middle">Cost of</text><text class="ax" x="182.7" y="282" text-anchor="middle">revenue</text><rect class="bar s1" x="238.5" y="64.8" width="62.7" height="189.2"/><text class="vl" x="269.9" y="60.8" text-anchor="middle">80.19</text><text class="ax" x="269.9" y="270" text-anchor="middle">Gross profit</text><rect class="bar s2" x="325.6" y="64.8" width="62.7" height="96.9"/><text class="vl" x="357.0" y="60.8" text-anchor="middle">-41.06</text><text class="ax" x="357.0" y="270" text-anchor="middle">R&amp;D</text><rect class="bar s2" x="412.8" y="161.7" width="62.7" height="59.8"/><text class="vl" x="444.1" y="157.7" text-anchor="middle">-25.34</text><text class="ax" x="444.1" y="270" text-anchor="middle">Sales and</text><text class="ax" x="444.1" y="282" text-anchor="middle">marketing</text><rect class="bar s2" x="499.9" y="221.5" width="62.7" height="17.8"/><text class="vl" x="531.3" y="217.5" text-anchor="middle">-7.55</text><text class="ax" x="531.3" y="270" text-anchor="middle">G&amp;A</text><rect class="bar s1" x="587.1" y="239.3" width="62.7" height="14.7"/><text class="vl" x="618.4" y="235.3" text-anchor="middle">6.24</text><text class="ax" x="618.4" y="270" text-anchor="middle">GAAP operating</text><text class="ax" x="618.4" y="282" text-anchor="middle">profit</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Each subtotal equals the sum above it (checked with a script on the two-decimal figures; output in the check file). Two things in the table matter in an interview. First, stock pay at $19.81 per $100 is as large as the whole cost of revenue, which is why GAAP operating margin is 6% and non-GAAP is 28% (calculated from the same release). Second, the cost line that scales with usage, cloud hosting, is not split out of cost of revenue in the release, so you cannot say what share of the $19.81 is hosting; the 10-K shows $1.4B of non-cancelable purchase commitments that are mainly cloud hosting, a sign that this cost is committed ahead of revenue[^136]. Customer quality is the other anchor: trailing 12-month net revenue retention was in the low 120s percent, gross revenue retention in the mid to high 90s, and new customers supplied about 30% of year-on-year growth[^135].

**3b. Twilio: the same meter, with a carrier in the middle.**

| Line | Per unit ($ per $100) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Revenue | $100.00 | 100% | Messages, voice minutes and API calls x price; messaging and voice are recognised on usage, email and Segment on subscription | $1,559.5M[^117]; recognition basis[^137] |
| Cost of revenue | $51.23 | 51.23% | Carrier and network fees per message or minute, including U.S. carrier A2P fees passed to customers at cost, plus hosting and support | $799.0M (calculated from the filing)[^117] |
| **Gross profit** | **$48.77** | **48.77%** | Revenue minus cost of revenue | $760.5M, GAAP gross margin 49%[^117] |
| Research and development | $17.98 | 17.98% | Platform, messaging channels, AI voice and Segment engineering | $280.4M[^117] |
| Sales and marketing | $13.89 | 13.89% | Developer-led self-serve plus enterprise sales; low because developers adopt first | $216.6M[^117] |
| General and administrative | $7.37 | 7.37% | Finance, legal, corporate | $114.9M[^117] |
| **Operating profit (GAAP)** | **$9.53** | **9.53%** | Gross profit minus the three lines above | $148.6M, 10%[^117] |
| Memo: stock-based pay | $9.87 | 9.87% | Equity awards; non-cash | $153.9M[^117] |
| Memo: operating profit (non-GAAP) | $20.89 | 20.89% | GAAP profit plus stock pay, intangibles amortisation, payroll tax on stock and other items | $325.7M, 21%[^117] |
| Memo: incremental U.S. carrier pass-through fees | $3.40 | 3.40% | Carrier fees added in the quarter and billed on to customers | $53M, CFO on the call; ratio is calculated[^138] |

<figure class="chart"><figcaption><b>Usage-based communications API (Twilio proxy): $ per $100 of revenue</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Twilio Q3 2026 (quarter ended 30 Sep 2026) GAAP ratios applied to $100 of revenue, as of 10 Nov 2026. Anchor:[^117]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Usage-based communications API (Twilio proxy): $ per $100 of revenue ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.00</text><rect class="bar s1" x="64.2" y="18.0" width="62.7" height="236.0"/><text class="vl" x="95.6" y="14.0" text-anchor="middle">100.00</text><text class="ax" x="95.6" y="270" text-anchor="middle">Revenue</text><rect class="bar s2" x="151.3" y="18.0" width="62.7" height="120.9"/><text class="vl" x="182.7" y="14.0" text-anchor="middle">-51.23</text><text class="ax" x="182.7" y="270" text-anchor="middle">Cost of</text><text class="ax" x="182.7" y="282" text-anchor="middle">revenue</text><rect class="bar s1" x="238.5" y="138.9" width="62.7" height="115.1"/><text class="vl" x="269.9" y="134.9" text-anchor="middle">48.77</text><text class="ax" x="269.9" y="270" text-anchor="middle">Gross profit</text><rect class="bar s2" x="325.6" y="138.9" width="62.7" height="42.4"/><text class="vl" x="357.0" y="134.9" text-anchor="middle">-17.98</text><text class="ax" x="357.0" y="270" text-anchor="middle">R&amp;D</text><rect class="bar s2" x="412.8" y="181.3" width="62.7" height="32.8"/><text class="vl" x="444.1" y="177.3" text-anchor="middle">-13.89</text><text class="ax" x="444.1" y="270" text-anchor="middle">Sales and</text><text class="ax" x="444.1" y="282" text-anchor="middle">marketing</text><rect class="bar s2" x="499.9" y="214.1" width="62.7" height="17.4"/><text class="vl" x="531.3" y="210.1" text-anchor="middle">-7.37</text><text class="ax" x="531.3" y="270" text-anchor="middle">G&amp;A</text><rect class="bar s1" x="587.1" y="231.5" width="62.7" height="22.5"/><text class="vl" x="618.4" y="227.5" text-anchor="middle">9.53</text><text class="ax" x="618.4" y="270" text-anchor="middle">GAAP operating</text><text class="ax" x="618.4" y="282" text-anchor="middle">profit</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Each subtotal equals the sum above it (checked with a script). The pass-through line is the key to reading Twilio's margin. The CFO said non-GAAP gross margin was 49.2%, down 90 basis points year on year because of the $53M of incremental U.S. carrier fees, and would have been up 80 basis points without them[^138]. Twilio's definition says it passes U.S. A2P carrier fees to messaging customers at cost[^117], so those dollars raise revenue and cost of revenue together and add nothing to gross profit. Strip $53M from both sides and GAAP gross margin would be about 50.5% instead of 48.8% (calculated). Net expansion was 114% in the quarter[^138], and incremental carrier fees contributed about 7 points of messaging's 24% growth, so part of the headline growth carries no margin.

**Cost and revenue functions.**
- Datadog revenue = telemetry units measured x price per unit x (1 - commit discount). Growth has two parts: new customers (about 30% of growth) and existing customers using more (net retention in the low 120s)[^135]. A discount for a bigger commitment lowers price per unit and shows up as lower gross margin only if hosting cost per unit does not fall too.
- Datadog cost of revenue per $100 = hosting cost per unit of telemetry / price per unit x 100, plus support. It is variable with usage but committed in blocks ($1.4B of purchase commitments), so it behaves like a step cost: cheap when the commitment is full, painful when usage falls below it. Management links the stable 80% margin to platform penetration and engineering optimisation[^135].
- Twilio cost of revenue per message = carrier fee + hosting and support cost; price = that cost + markup. A carrier fee rise passed at cost lifts both revenue and cost, so gross profit dollars stay flat and gross margin percent falls. Only the markup is yours.
- Operating leverage: Datadog's operating expenses grew 23.8% while revenue grew 35.2%, which moved GAAP operating margin from -0.7% to 6.2% in a year (calculated from the release). R&D and G&A are fixed in the short run, so a 10% revenue shortfall at constant costs would erase about 10 points of operating margin (assumption: all opex fixed).

**Where it leaks.**
- **Customer concentration and early renewals** (revenue line; the vendor): Q4 guidance assumes Datadog's largest customer, unnamed, uses only its minimum commitment, and the call noted early renewals from AI labs at better pricing[^135]. The shares showed -13.84% on the day, though the article does not state the cause <span class="badge unconfirmed">Unconfirmed</span>.
- **Bill that grows with the thing you monitor** (revenue line; the customer's engineering and finance teams): usage is measured per unit, so a team that logs more or adds services gets a bigger bill without a new decision[^136]. Whether customers cap or sample their data to cut it is a probe, not a sourced fact.
- **AI features priced near inference cost** (cost of revenue; the vendor): Datadog moved Bits AI from per-investigation charges to AI credits and says it prices close to inference cost, so efficiency gains pass to customers[^135]. The AI line therefore adds revenue without much margin.
- **Pass-through revenue that earns nothing** (Twilio revenue and cost of revenue; the investor and the customer): $53M of incremental carrier fees in one quarter lowered gross margin and flattered growth[^138]. Twilio's own risk factor says passing a fee through still raises both revenue and cost, and that it may not be able to negotiate, absorb or pass fees in future[^137].
- **Stock pay hides the true cost of building** (R&D, S&M and G&A lines; shareholders): Datadog's stock pay is 19.81% of revenue and Twilio's 9.87%, so each company's non-GAAP margin is flattering by the same amounts (calculated).

**Probe in a case.**
- Datadog cost of revenue: ask for hosting cost per unit of telemetry by product (logs, metrics, traces) and how it moves with commit size. Which products are below the blended 80% margin?
- Datadog revenue: split growth into new logos, expansion and price. If net retention falls from the low 120s to 110, what happens to the S&M line needed to hold 35% growth?
- Datadog revenue and S&M: how much of revenue comes from the top accounts, and what is their contract floor? A case about "stabilising revenue" starts with the concentration number.
- Twilio cost of revenue: separate pass-through from markup. Report gross profit dollars and markup per message, not only gross margin percent.
- Twilio revenue: for India-bound messaging, ask how regulator-mandated sender registration (DLT) and carrier rates change cost per message <span class="badge unconfirmed">Unconfirmed</span>, and whether the markup survives when a local rival prices at cost plus a thin margin.
- Both, R&D line: if a coding agent cuts engineering cost per feature, does R&D fall (margin) or do you ship more (growth)? Which is the faster lever for a 41% line?

#### Model 4: Security platform subscription (proxy: CrowdStrike, cross-checked with Palo Alto Networks; unit: $100 of revenue, 95.2 of it subscription)

**A security platform sells like software and spends like a sales force: CrowdStrike keeps 75 cents of each revenue dollar, spends 35 cents of it on selling, 30 on research and 12 on administration, and so shows a GAAP loss of 2 cents while generating 26 cents of free cash flow, because 27 cents of the cost is stock pay and customers pay annual contracts up front.**

Unit and base: $100 of total revenue, not $100 of subscription revenue, because the filing reports services in the same line. Of the $100, $95.20 is subscription and $4.80 is professional services (calculated). Per-endpoint figures cannot be built, since neither company discloses endpoint counts, so the unit is revenue. The anchor is CrowdStrike's second quarter of fiscal 2027 (quarter ended 31 Jul 2026): revenue of $1,470.9M, up 26%, and ending ARR of $5.84B, up 25%[^139]. Palo Alto Networks' fourth quarter of fiscal 2026 (quarter ended 31 Jul 2026, revenue $3,410M) is the cross-check[^140]. Both are as of 10 Nov 2026; CrowdStrike's third quarter is not yet out.

| Line | Per unit ($ per $100) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Subscription revenue | $95.20 | 95.20% | Endpoints and workloads x modules per customer x price per module x (1 - discount); Falcon Flex pools spend across modules | $1,400.3M (calculated)[^139] |
| Professional services | $4.80 | 4.80% | Incident response and onboarding hours x rate | $70.6M[^139] |
| **Revenue** | **$100.00** | **100%** | Sum of the two lines | $1,470.9M[^139] |
| Cost of revenue | $25.43 | 25.43% | Cloud hosting of telemetry, threat-intelligence and support staff (subscription cost $310.7M, GAAP margin 78%), plus services staff (cost $63.3M against $70.6M revenue, margin 10%) | $374.0M; subscription margin[^139] |
| **Gross profit** | **$74.57** | **74.57%** | Revenue minus cost of revenue | $1,096.9M, total GAAP gross margin 75%[^139] |
| Research and development | $30.20 | 30.20% | Sensor, cloud and AI engineering; fixed per release; stock pay is $158.7M of $444.2M | $444.2M[^139] |
| Sales and marketing | $34.67 | 34.67% | Quota-carrying reps, channel partners, renewals team; the largest line below gross profit | $510.0M[^139] |
| General and administrative | $11.96 | 11.96% | Finance, legal, corporate; stock pay is $96.1M of $176.0M | $176.0M[^139] |
| **Operating result (GAAP)** | **-$2.26** | **-2.26%** | Gross profit minus the three lines above | loss of $33.2M[^139] |
| Memo: stock-based pay (inside the lines above) | $27.13 | 27.13% | Equity awards plus employer payroll tax; non-cash | $399.0M[^139] |
| Memo: operating profit (non-GAAP) | $25.27 | 25.27% | GAAP result plus stock pay and other adjustments | $371.6M, 25%[^139] |
| Memo: free cash flow | $25.66 | 25.66% | Operating cash flow less capex; annual billing in advance and non-cash stock pay lift it above profit | $377.4M, 26%[^15] |

<figure class="chart"><figcaption><b>Security platform (CrowdStrike proxy): $ per $100 of revenue</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. CrowdStrike Q2 FY27 (quarter ended 31 Jul 2026) GAAP ratios applied to $100 of revenue, as of 10 Nov 2026. Anchor:[^139]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Security platform (CrowdStrike proxy): $ per $100 of revenue ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-30.00</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">30.00</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">60.00</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">90.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.00</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s1" x="64.2" y="49.5" width="62.7" height="157.3"/><text class="vl" x="95.6" y="45.5" text-anchor="middle">100.00</text><text class="ax" x="95.6" y="270" text-anchor="middle">Revenue</text><rect class="bar s2" x="151.3" y="49.5" width="62.7" height="40.0"/><text class="vl" x="182.7" y="45.5" text-anchor="middle">-25.43</text><text class="ax" x="182.7" y="270" text-anchor="middle">Cost of</text><text class="ax" x="182.7" y="282" text-anchor="middle">revenue</text><rect class="bar s1" x="238.5" y="89.5" width="62.7" height="117.3"/><text class="vl" x="269.9" y="85.5" text-anchor="middle">74.57</text><text class="ax" x="269.9" y="270" text-anchor="middle">Gross profit</text><rect class="bar s2" x="325.6" y="89.5" width="62.7" height="47.5"/><text class="vl" x="357.0" y="85.5" text-anchor="middle">-30.20</text><text class="ax" x="357.0" y="270" text-anchor="middle">R&amp;D</text><rect class="bar s2" x="412.8" y="137.0" width="62.7" height="54.5"/><text class="vl" x="444.1" y="133.0" text-anchor="middle">-34.67</text><text class="ax" x="444.1" y="270" text-anchor="middle">Sales and</text><text class="ax" x="444.1" y="282" text-anchor="middle">marketing</text><rect class="bar s2" x="499.9" y="191.5" width="62.7" height="18.8"/><text class="vl" x="531.3" y="187.5" text-anchor="middle">-11.96</text><text class="ax" x="531.3" y="270" text-anchor="middle">G&amp;A</text><rect class="bar s1" x="587.1" y="206.8" width="62.7" height="3.6"/><text class="vl" x="618.4" y="202.8" text-anchor="middle">-2.26</text><text class="ax" x="618.4" y="270" text-anchor="middle">GAAP operating</text><text class="ax" x="618.4" y="282" text-anchor="middle">result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Each subtotal equals the sum above it (checked with a script, including the negative result). The quarter also carries a net recovery of $14.5M, about $0.99 per $100, tied to the July 19 incident and related matters[^15], so the GAAP result is about a point better than it would be without it (calculated, assumption that the recovery sits in operating costs). Platform consolidation is the revenue lever: 51% of subscription customers use six or more modules, 35% use seven or more and 26% use eight or more[^139]. Falcon Flex accounts hold more than $2.29B of ending ARR, up 101%, with an average ending ARR uplift of more than 40% when a customer converts from a standard subscription (CFO)[^141]. CrowdStrike did not give retention percentages in the release or call; it said both dollar-based gross and net retention improved from the prior quarter[^15].

**Cross-check: Palo Alto Networks, same unit.** Ratios are rounded from the filing's own dollars, so a column can differ from its subtotal by $0.01.

| Line | CrowdStrike Q2 FY27 | Palo Alto Q4 FY26 | Basis |
|---|---|---|---|
| Cost of revenue | $25.43 | $32.43 | $374.0M of $1,470.9M; $1,106M of $3,410M (calculated)[^139][^140] |
| Gross profit | $74.57 | $67.57 | Palo Alto: $2,304M; hardware product revenue is $738M, 21.6% of revenue (calculated)[^140] |
| Research and development | $30.20 | $22.84 | $444.2M; $779M |
| Sales and marketing | $34.67 | $33.05 | $510.0M; $1,127M |
| General and administrative | $11.96 | $6.63 | $176.0M; $226M |
| Operating result (GAAP) | -$2.26 | $5.04 | -$33.2M; $172M |
| Stock-based pay | $27.13 | $14.28 | $399.0M; $487M of share-based charges |
| Amortisation of acquired intangibles | not shown | $8.24 | $281M, mainly from recent deals (calculated) |
| Operating profit (non-GAAP) | $25.27 | $29.65 | $371.6M; $1,011M |
| Free cash flow | $25.66 | $37.80 | CrowdStrike FCF; Palo Alto adjusted FCF margin 37.8% |

Palo Alto's gross margin is lower because it still ships firewalls and runs services: its non-GAAP gross margin was 74.8%, down from 75.8%, which management attributed to faster-growing SaaS offerings that have not reached margin maturity[^142]. It reported next-generation security ARR of $9.10B, up 63%, with about 220 net new platformizations in the quarter, net retention above 120% among platformized customers and more than 65% of that ARR from platformized customers[^142]. Palo Alto's FY27 guide is a 29.5% non-GAAP operating margin and a 38.0% adjusted free cash flow margin[^140]. Rows without a chip of their own use the CrowdStrike and Palo Alto sources cited in the first rows of this table.

**Cost and revenue functions.**
- Revenue per customer = endpoints x modules attached x price per module x (1 - discount). Module count is the lever that does not need a new endpoint: with 51% of customers at six or more modules, the next module sells into an installed base at near-zero acquisition cost (assumption: expansion is cheaper than a new logo).
- Selling cost per dollar of new ARR = S&M / net new ARR. In the quarter S&M of $510.0M against record net new ARR of $332.8M is about $1.53 of S&M per $1 of net new ARR (calculated), crude because S&M also funds renewals and net new ARR is after churn[^139].
- Subscription gross margin = (price - hosting of telemetry per endpoint - threat-intelligence and support per endpoint) / price. GAAP margin was 78% and non-GAAP 81%[^139]. Hosting is variable with endpoints and data volume; threat intelligence is mostly fixed, so margin rises with scale.
- Free cash flow = operating profit (non-GAAP) + change in deferred revenue from annual up-front billing, less cash taxes and capex. Free cash flow of $25.66 against non-GAAP profit of $25.27 means cash and adjusted profit are close, while the GAAP result is $27.92 lower because stock pay is counted as a cost (calculated).

**Where it leaks.**
- **Outage credits, a one-time leak that has faded** (subscription revenue line; customers got extra modules or time, the vendor paid): the CFO said customer commitment packages cut subscription revenue by about $11M in Q1 FY26, with $10M to $15M a quarter expected in the rest of FY26, which is $0.86 to $1.28 per $100 of Q2 FY26 revenue (calculated); the packages were done in Q4 FY25 and the revenue impact faded in Q4 FY26[^143]. The $80M quoted to him was deal value, not revenue (same call). Incident costs were a net $35.7M in Q2 FY26 (about $3.05 per $100 of that quarter's revenue, calculated) and a net recovery in Q2 FY27[^15].
- **Selling cost** (sales and marketing line; the vendor's margin and the channel partner): 34.67 cents of each dollar goes to selling, and Palo Alto is at 33.05, so neither platform has found cheap distribution (calculated).
- **Stock pay turns a 25% profit into a loss** (all opex lines; shareholders through dilution): $27.13 per $100 at CrowdStrike and $14.28 at Palo Alto (calculated).
- **Services that barely earn** (professional services line; the vendor): a 10% services gross margin against 78% on subscription means each services hour sold to win a platform deal dilutes margin[^139].
- **Acquisition amortisation at Palo Alto** (operating profit line; investors): $8.24 per $100 sits between GAAP operating margin of 5% and non-GAAP of 30% (calculated).

**Probe in a case.**
- Subscription revenue: ask for modules per customer by cohort and the revenue uplift for each extra module. If the 8+ module cohort is 26%, what stops the other 74% and is it price, integration or trust after the outage?
- Subscription revenue (Flex): ask for the share of Flex credits unused at renewal. Pooled spend lifts ARR by 40% at conversion, but unused credits are the first thing a buyer negotiates away (assumption).
- Sales and marketing: compute S&M per dollar of net new ARR for new logos and for expansion separately. If expansion is cheaper, should reps be paid more for modules than for logos?
- Cost of revenue: ask for hosting cost per endpoint per month and how it moves with data retention. A new AI module that ingests more telemetry could lower subscription margin below 78%.
- Services line: should services be free, priced at cost or sold at a margin? Compare the 10% margin with the win rate it buys.
- Free cash flow versus GAAP result: if a CFO pushes to cut stock pay by a third, what does that do to GAAP operating margin (about 9 points better, calculated) and to attrition among engineers?

#### Side by side

**All four models are profitable on paper but for different reasons: infrastructure earns on scale and pays in capex, the coding seat is limited by inference cost, observability by R&D, and security by selling cost.**

| Model | Gross margin | Operating margin | Biggest cost | Capital intensity |
|---|---|---|---|---|
| 1. Hyperscale cloud (AWS proxy) | not reported by segment | 38.7% (calculated)[^124] | Depreciation, 20.1% of revenue, and capex at 124% of revenue (calculated) | Very high |
| 2. AI coding seat (Copilot Business) | about 43% (assumption) | about 1% (assumption) | Model inference, about 37% of price (assumption) | Low capex, high variable cost; list price $19 a month[^130] |
| 3a. Observability (Datadog) | 80.2% (calculated)[^114] | 6.2% GAAP (calculated) | R&D, 41.1% of revenue | Low |
| 3b. Communications API (Twilio) | 48.8% (calculated)[^117] | 9.5% GAAP (calculated) | Cost of revenue, carrier fees and network | Low |
| 4. Security platform (CrowdStrike) | 74.6% (calculated)[^139] | minus 2.3% GAAP (calculated) | Sales and marketing, 34.7% of revenue | Low |
| 4b. Network security (Palo Alto) | 67.6% (calculated)[^140] | 5.0% GAAP (calculated) | Cost of revenue and sales, 33.1% | Low |

The pattern: gross margin separates the models (49 to 80 percent for the software-like ones), but operating margin sits between minus 2 and 10 percent for all of them except the hyperscaler, because stock pay and R&D take the rest. The hyperscaler number hides the capital bill: depreciation is in the margin, but the cash for new capacity is not.

**Convergence.**
- Cloud providers and developer tools are merging: the same company sells the GPUs, the model, the coding agent and the repository, so Model 1 revenue now depends on Model 2 usage.
- Seats are giving way to metered credits in coding tools (GitHub moved to AI credits on 1 Jun 2026), which pushes Model 2 toward the usage pricing of Model 3.

### Demand and supply dynamics, unit economics {fold}

**Demand is outrunning supply across compute, AI coding and security, so the business questions are about who holds scarce capacity and who pays for it.**

#### Demand: cloud migration, AI workloads and developer adoption

**Contracted backlog shows that buyers have already committed to this demand for years.** At 30 September 2026 Microsoft's commercial RPO was $677B, up 73%, Google Cloud's backlog was $561B and Amazon's was $578B.[^101][^102][^144]

<figure class="chart"><figcaption><b>Contracted cloud backlog, 30 Sep 2026</b> <em>US$ billion</em><span class="cs"> Microsoft commercial RPO $677B, up 73%[^101]; Google Cloud backlog $561B[^102]; Amazon backlog $578B[^144]. Definitions differ: Microsoft's figure covers all commercial products, not Azure alone. As of 28 to 29 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Contracted cloud backlog, 30 Sep 2026 (US$ billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">200</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">400</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">600</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">800</text><text class="ax" x="153.7" y="264" text-anchor="middle">Microsoft commercial RPO</text><rect class="bar s1" x="82.5" y="53.4" width="140.8" height="194.6"/><text class="vl" x="152.9" y="49.4" text-anchor="middle">677</text><text class="ax" x="357.0" y="264" text-anchor="middle">Google Cloud backlog</text><rect class="bar s1" x="285.8" y="86.7" width="140.8" height="161.3"/><text class="vl" x="356.2" y="82.7" text-anchor="middle">561</text><text class="ax" x="560.3" y="264" text-anchor="middle">Amazon backlog</text><rect class="bar s1" x="489.2" y="81.8" width="140.8" height="166.2"/><text class="vl" x="559.6" y="77.8" text-anchor="middle">578</text></svg></figure>

Amazon's CEO said AWS can grow above 40% in each of 2027 and 2028.[^87] Developer growth feeds it: GitHub counted more than 180 million developers, 36 million of them new in 2025, and 43.2 million pull requests merged a month.[^123] In India, Amazon pledged over $35B by 2030, Microsoft $17.5B across 2026 to 2029, and Google $15B for a Visakhapatnam AI hub.[^145]

#### Supply: GPUs, power, data-centre build and capacity limits

**Supply is limited by chips, power and construction time, so capex has become the main strategic variable.** In July to September 2026 Amazon spent $75.9B, Alphabet about $51.4B <span class="badge unconfirmed">Unconfirmed</span> and Microsoft $45.2B.[^144][^146]

<figure class="chart"><figcaption><b>Quarterly capex, July to September 2026</b> <em>US$ billion</em><span class="cs"> Amazon $75.9B[^144]; Microsoft $45.2B including finance leases[^146]; Alphabet $51.4B <span class="badge unconfirmed">Unconfirmed</span> (Alphabet capex up 114% yoy[^147]). As of 29 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Quarterly capex, July to September 2026 (US$ billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">20.0</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">40.0</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">60.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">80.0</text><text class="ax" x="153.7" y="264" text-anchor="middle">Amazon</text><rect class="bar s1" x="82.5" y="29.8" width="140.8" height="218.2"/><text class="vl" x="152.9" y="25.8" text-anchor="middle">75.9</text><text class="ax" x="357.0" y="264" text-anchor="middle">Alphabet</text><rect class="bar s1" x="285.8" y="100.2" width="140.8" height="147.8"/><text class="vl" x="356.2" y="96.2" text-anchor="middle">51.4</text><text class="ax" x="560.3" y="264" text-anchor="middle">Microsoft</text><rect class="bar s1" x="489.2" y="118.0" width="140.8" height="130.0"/><text class="vl" x="559.6" y="114.0" text-anchor="middle">45.2</text></svg></figure>

Markets worry about return on that spend: Amazon's shares fell about 6% after hours on results despite AWS beating, and Amazon posted negative free cash flow of $42.4B in the quarter.[^148][^149] Microsoft changed how leases count, so its capex line is not comparable with earlier quarters; the lease change alone removes about $15B from 2026 capex (calculated from the source's numbers).[^146]

Export controls on AI chips and the Indian sovereign push (IndiaAI compute, MeitY cloud empanelment, Yotta, E2E, Jio) shape where capacity can sit. Power is the slowest input: the Azure West US 2 power and cooling failure lasted 22 hours, and the London Google fault came from backup generators that did not start.[^150][^103]

#### FinOps, bill shock and committed-spend discounts

**Cloud buyers trade flexibility for discount by committing spend, and the bill shock comes from usage that moves faster than the commitment.** The mechanics: a company promises a spend level over one to three years and receives a lower rate (discount level varies by deal, assumption). If AI workloads double usage, the company overshoots and pays list rates on the excess; if a project ends, it under-uses and pays for nothing. FinOps teams track unit cost per customer or per request, tag spend to owners and forecast weekly.

Vendors now sell the same trade in observability and security. Datadog said some large AI-native customers renewed early at better pricing, which created a short-term revenue headwind, and the stock fell about 14% on the day.[^30][^151] CrowdStrike's Falcon Flex works on a credit model, and Flex accounts carry $2.29B of ARR, up 101%.[^15]

Switching cost is a regulatory topic. The EU Data Act bans switching charges from 12 January 2027 and allows only cost-based egress for parallel use.[^152]

#### AI coding economics: inference cost against subscription price

**A flat subscription caps revenue per user, but agent usage has no cap on cost, so every AI coding product has to solve that gap.** GitHub stated that the premium request model was no longer sustainable because agentic sessions drive far higher inference cost, and moved to token-based credits.[^28] Plan prices stayed at Pro $10, Pro+ $39, Business $19 and Enterprise $39.[^28]

Cursor shows the economics from the other side. Sacra reports slight gross-margin profitability as of April 2026, with large enterprise accounts positive and individual accounts loss-making.[^108] Revenue mix is a point of dispute: Sacra puts enterprise at roughly 60% of revenue, while another summary of Forbes reporting says about 75% comes from business customers.[^108][^132]

A worked example, with assumptions. Say a heavy user on a $20 plan runs 40 agent sessions a month, each using 1.5M input tokens and 60,000 output tokens (assumption). At Cursor's listed Composer rates of $0.50 input and $2.50 output per million tokens, input costs $30 and output costs $6, so the user costs $36 against $20 of revenue (calculated).[^108] A lighter user at one quarter of that usage costs $9 and earns margin. The product answer is metering, budgets and routing easy tasks to cheaper models. Model-provider dependence is the second risk: a vendor that resells a lab's model competes with that lab's own agent, as Claude Code (above $2.5B run rate) and Codex (20M weekly users) show.[^109][^110]

<figure class="chart"><figcaption><b>AI coding tools, latest disclosed or reported annualised revenue</b> <em>US$ billion</em><span class="cs"> Cursor above $4B, reported by a person familiar[^107]; Claude Code above $2.5B, Anthropic disclosure, latest official figure[^109]; Lovable $400M[^111]. Dates differ, so compare shape and not rank. Run-rate definitions differ by company.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="AI coding tools, latest disclosed or reported annualised revenue (US$ billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">1.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">2.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">3.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">4.0</text><text class="ax" x="146" y="60.3" text-anchor="end">Cursor (Jun 2026)</text><rect class="bar s1" x="152" y="29.5" width="488.0" height="52.2"/><text class="vl" x="644.0" y="59.3">4.0</text><text class="ax" x="146" y="137.0" text-anchor="end">Claude Code (Feb 2026)</text><rect class="bar s1" x="152" y="106.2" width="305.0" height="52.2"/><text class="vl" x="461.0" y="136.0">2.5</text><text class="ax" x="146" y="213.7" text-anchor="end">Lovable (Mar 2026)</text><rect class="bar s1" x="152" y="182.8" width="48.8" height="52.2"/><text class="vl" x="204.8" y="212.7">0.4</text></svg></figure>

Cursor's reported sale to SpaceX for $60B (signed 16 June 2026) is a sign that scale in coding agents is being bought, not only built; the page's own account of closing is inconsistent, so treat the completion as <span class="badge unconfirmed">Unconfirmed</span>.[^108]

#### CAC, expansion and net retention for usage-based and seat-based tools

**Seat-based tools grow by adding people; usage-based tools grow by adding workloads, and the sales cost to do each differs.** Sales and marketing spend as a share of Q3 2026 revenue was about 25% at Datadog ($303.3M on $1,197M), about 43% at Cloudflare ($338.0M on $782.5M) and about 14% at Twilio ($216.6M on $1,560M) (calculated from the releases).[^114][^116][^117]

| Company | Q3 2026 revenue growth | Gross margin (GAAP) | Pricing logic |
|---|---|---|---|
| Datadog | 35%[^114] | 80% | Usage by product, large commitments |
| Cloudflare | 39%[^116] | 71.2% | Plans plus usage, large enterprise contracts |
| Twilio | 20% reported, 16% organic[^117] | 49% | Pure usage per message or minute |
| CrowdStrike (Q2 FY27) | 26%[^15] | not retrieved | Per endpoint, now Flex credits |

Gross margin tells you the business type: software-like at Datadog, infrastructure-like at Cloudflare and carrier-pass-through at Twilio, where messaging is 59% of revenue.[^117] Net retention is the metric that matters for usage tools, because a customer that grows usage lifts revenue with no new sales cost; the research could not retrieve a current net retention figure for these companies, so ask for it in the Datadog and Twilio cards rather than quote one. Expansion has a risk: when a few AI-native customers drive growth, early renewals and unpredictable ramps make revenue lumpy, as Datadog's Q3 reaction showed.[^30]

::: idea
Interview tip: when a company says it is usage-based, ask three things. What is the unit, who sets the budget, and what happens to the bill when a customer's own AI product succeeds?
:::

### The rules, step by step {ref}

**Read each rule as a product constraint: it changes what a cloud can charge, how fast you must report, where you may run a workload, or what a customer must be allowed to do when leaving.**

#### 1. EU Data Act: switching and egress

**What it says.** Cloud and data-processing providers must let customers switch provider or move data out, and charges for switching must end on 12 Jan 2027, after a period of reduced fees. The Digital Omnibus package, as compromised in Council, would let providers keep proportionate early-termination penalties on fixed-term contracts, give some customised services and small providers transitional exemptions for contracts signed before 12 Sep 2025, and give BEREC a coordinating role[^42] (15 Jul 2026). Infrastructure providers do not get those exemptions. **Who gains.** Mid-size European providers and customers planning a move. **Who loses.** Hyperscalers that earn from lock-in, and customers on fixed terms if penalties stay. **Status.** Applies since 12 Sep 2025; charge ban 12 Jan 2027; Omnibus changes still under negotiation. Open points: what counts as a data-processing service and what "functional equivalence" means.

#### 2. UK CMA: cloud and Microsoft licensing

**What it says.** On 31 Mar 2026 the CMA chose not to open a strategic-market-status investigation into cloud, and accepted voluntary commitments from AWS and Microsoft to lower egress fees for UK customers and ease switching and interoperability[^153] (31 Mar 2026). Licensing was left out. On 14 May 2026 it opened a nine-month probe into Microsoft's business software, covering productivity software, operating systems, databases and security software and AI integration, with a designation decision expected by Feb 2027[^43] (14 May 2026). **Who gains.** Rival clouds and UK buyers if licensing is reined in. **Who loses.** Microsoft's bundle and its Azure pull-through. **Status.** Probe open; this one affects Azure and Microsoft 365 directly.

#### 3. US FTC and DOJ: cloud, AI and security deals

**What it says.** The FTC is examining whether Microsoft makes it harder or pricier to run Windows, Office and other products on rival clouds, how it bundles AI, security and identity tools, and its OpenAI tie-up. It sent civil investigative demands to at least six rivals[^154] (14 Feb 2026)[^44] (13 Feb 2026). The Google-Wiz deal passed US review in Nov 2025 and closed 11 Mar 2026[^27]. **Who gains.** Rival clouds and security vendors. **Who loses.** Microsoft, if remedies follow. **Status.** Investigation ongoing; no findings reported. The research did not find a current Department of Justice cloud or AI case, so this page makes no claim on one <span class="badge unconfirmed">Unconfirmed</span>.

#### 4. EU DORA and NIS2

**What it says.** DORA lets the European supervisors examine the governance and resilience of designated critical ICT providers. The first list, of 19, includes AWS, Google Cloud, Microsoft, IBM, Orange and Tata Consultancy Services[^26] (19 Nov 2025). NIS2 sets security and reporting duties for essential and important entities. On 9 Jul 2026 the Commission referred Ireland, Spain, France and the Netherlands to the EU court for being more than 20 months late and asked for lump-sum and daily penalties[^45] (9 Jul 2026). **Who gains.** Banks and regulators, who get a lever over concentration risk. **Who loses.** Providers, which carry audits and exit-plan work. **Status.** DORA live; NIS2 transposition incomplete.

#### 5. EU Cyber Resilience Act, open-source licences and supply-chain attacks

**What it says.** From 11 Sep 2026, manufacturers must report actively exploited vulnerabilities and severe incidents through a single reporting platform, with an early warning in 24 hours, a notification in 72 hours and a final report later; full application follows on 11 Dec 2027 per one law-firm note[^46] (Sep 2026). The pressure is real: in May 2026 an automated campaign pushed 5,718 malicious commits to 5,561 GitHub repositories in about six hours[^155] (May 2026), and a poisoned Nx Console extension led to about 3,800 internal GitHub repositories being exfiltrated[^156] (22 May 2026). On licences, Elasticsearch, Redis, Sentry and MongoDB each moved away from permissive terms, and clouds funded forks such as OpenSearch and Valkey[^157] (May 2026). **Who gains.** Defenders and fork sponsors. **Who loses.** Small vendors with reporting duties and open-source maintainers. The research did not check how the Act treats open-source stewards <span class="badge unconfirmed">Unconfirmed</span>. The GitHub breach touches Microsoft directly.

#### 6. EU AI Act for code and general-purpose models

**What it says.** Obligations on general-purpose models have applied since 2 Aug 2025. The AI Omnibus, in force since 27 Jul 2026, moves stand-alone high-risk duties to 2 Dec 2027 and AI in regulated products to 2 Aug 2028, and gives the AI Office inspection and fining powers. Transparency duties (Article 50) generally apply from 2 Aug 2026, with a grace period to 2 Dec 2026 for older systems' machine-readable marking[^47] (27 May 2026). It was published in the Official Journal on 24 Jul 2026.[^166] **Who gains.** Vendors that wanted time. **Who loses.** Buyers expecting earlier safeguards. **Status.** Live for model providers; delayed for high-risk uses. Code assistants are mostly a general-purpose model use case, not a high-risk one.

#### 7. US export controls on AI chips and data-centre rules

**What it says.** A Bureau of Industry and Security rule released 13 Jan 2026 moved licence review for H200 and MI325X-class chips to China from a presumption of denial to case by case. Conditions include a cap that exports to China and Macau stay below 50 percent of US shipments, third-party testing, and customer checks. A 25 percent tariff on covered advanced chips not destined for the US supply chain took effect 15 Jan 2026, with exclusions for US data centres above 100 MW[^48] (16 Jan 2026). A bill to extend controls to cloud access (Remote Access Security Act) passed the House on 12 Jan 2026 but was not law when the research looked <span class="badge unconfirmed">Unconfirmed</span>. **Who gains.** Chip makers and US-based cloud capacity. **Who loses.** Chinese buyers and any cloud that rents GPUs abroad. **Status.** Rule in force; legislation pending.

#### 8. SEC cyber-incident disclosure, SOC 2, ISO and FedRAMP

**What it says.** US public companies must file an 8-K Item 1.05 within four business days of deciding that an incident is material, and describe cyber risk management annually[^49] (May 2026). A search turned up no confirmed SEC move to change it in 2026; trade groups wrote to the SEC in April 2026 on Regulation S-K reform and the research did not read the letters <span class="badge unconfirmed">Unconfirmed</span>. For vendors, buyers rely on audit reports instead of statute: SOC 2 and ISO 27001 are the common entry tickets for enterprise sales (general practice, no source opened). FedRAMP is the US government gate and is being rebuilt: the new 20x model's CR26 standard took effect 4 Jul 2026 for new applications and becomes mandatory for all providers on 1 Jan 2027, and new Rev5 applications stop on 11 Jun 2027[^54] (Aug 2026). **Who gains.** Fast-moving start-ups if 20x is quicker. **Who loses.** Slow vendors.

#### 9. US CLOUD Act and sovereign cloud demands

**What it says.** The CLOUD Act lets US authorities require US providers to hand over data held abroad, which is why European buyers ask for sovereign options. AWS launched its European Sovereign Cloud in Brandenburg in mid-Jan 2026 with a stated €7.8 billion backing and an EU-resident German entity, but it is a 100 percent Amazon subsidiary and, per one analysis, does not remove CLOUD Act exposure[^158] (Jan 2026). On 3 Jun 2026 the Commission proposed the Cloud and AI Development Act with four assurance levels for public-sector cloud, from EU-located data (level 1) to no third-country control (level 4), plus a data-centre permitting regime with a 12-month cap[^50] (Jun 2026). **Who gains.** European providers such as OVHcloud, STACKIT and Scaleway. **Who loses.** US clouds at the higher levels. **Status.** Proposal; contested.

#### 10. India DPDP Rules 2025 and cross-border data

**What it says.** The Rules were notified on 13 Nov 2025. The Data Protection Board took effect then, consent-manager rules apply from 13 Nov 2026, and most duties (notices, security safeguards, breach reporting, erasure) from 13 May 2027[^51] (updated 8 Sep 2026). Breach detail goes to the Board within 72 hours and access logs are kept for a year[^159]. Significant data fiduciaries face transfer limits that the government will notify. In Jan to Feb 2026 MeitY floated cutting the timeline to 12 months and applying those transfer limits at once, but a search turned up no final notification, so this is a proposal[^160] (13 Feb 2026) <span class="badge unconfirmed">Unconfirmed</span>. **Who gains.** Indian cloud and consent-tech vendors. **Who loses.** Any firm with sloppy data maps. **Status.** Phased; a Razorpay or PhonePe style fiduciary should plan to May 2027.

#### 11. CERT-In: 6-hour reporting and the AI vulnerability guidelines

**What it says.** The 2022 directions require the organisation that detects an incident to report within six hours. On 10 Jun 2026 CERT-In issued guidelines that add duties on technology providers, including cloud and managed-service firms in India or abroad, to report critical and high vulnerabilities, give a zero-day protocol, keep a software bill of materials and set patch deadlines by whether AI could exploit the flaw[^52] (23 Jul 2026). The DPDP breach rule runs in parallel with the six-hour clock[^159]. **Who gains.** Indian customers who get earlier warning. **Who loses.** Vendors without an incident desk in India. **Status.** In force.

#### 12. MeitY empanelment, IndiaAI compute and data-centre incentives

**What it says.** Government buyers purchase cloud from MeitY-empanelled providers: 30 by Sep 2026, with about 2,330 departments on the MeghRaj ecosystem. The March 2026 Cloud Selection Framework links the choice of cloud to data sensitivity[^53] (30 Oct 2026). A report of the new rules says top-secret and secret data may not go on any cloud, and category A data (examples include Aadhaar and UPI) must sit on government or MeitY-notified sovereign cloud[^161] (27 Mar 2026, single source). The Union Budget proposed a tax holiday to 2047 for foreign firms serving global customers from Indian data centres, with Indian customers served through an Indian reseller and a 15 percent cost-plus safe harbour for related data-centre operators[^40] (Feb 2026; details were to follow <span class="badge unconfirmed">Unconfirmed</span>). IndiaAI offers subsidised GPUs at about Rs 65 per hour[^41] (30 Jun 2026). **Who gains.** Indian operators and global clouds that host in India. **Who loses.** Public cloud sellers in the most sensitive government work. **Status.** Mixed: in force, proposed, and announced.

### Technology and infrastructure stack {ref}

**Every developer tool and security product sits on the same five layers, and the layer you can change as a PM decides how much of the product is really yours.** Read this section as a map: for any named product in an interview, say which layer it lives on, which layer it rents, and which layer can break it.

#### Compute, GPUs, custom silicon and power

**Compute is now a supply problem before it is a product problem, and the three clouds are growing at rates that only a supply-constrained market produces.** In the quarter to 30 September 2026, AWS grew 39% to $46.0B, Azure grew 48% to $33.2B and Google Cloud grew 103% to $30.7B.[^99][^146][^127] Synergy puts Q3 2026 share at AWS 26%, Azure 19%, Google 16% and Oracle 4%, in a market of about $168B for the quarter.[^104]

<figure class="chart"><figcaption><b>Q3 2026 cloud revenue and year-on-year growth, big three</b> <em>US$ billion</em><span class="cs"> Quarter to 30 Sep 2026. AWS $46.0B[^99]; Azure $33.2B (Microsoft's redefined Azure line)[^146]; Google Cloud $30.7B[^127]. As of 28 Oct 2026.</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Q3 2026 cloud revenue and year-on-year growth, big three (US$ billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">12.5</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">37.5</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">50.0</text><text class="ax" x="153.7" y="264" text-anchor="middle">AWS (39% yoy)</text><rect class="bar s1" x="82.5" y="36.4" width="140.8" height="211.6"/><text class="vl" x="152.9" y="32.4" text-anchor="middle">46.0</text><text class="ax" x="357.0" y="264" text-anchor="middle">Azure (48% yoy)</text><rect class="bar s1" x="285.8" y="95.3" width="140.8" height="152.7"/><text class="vl" x="356.2" y="91.3" text-anchor="middle">33.2</text><text class="ax" x="560.3" y="264" text-anchor="middle">Google Cloud (103% yoy)</text><rect class="bar s1" x="489.2" y="106.8" width="140.8" height="141.2"/><text class="vl" x="559.6" y="102.8" text-anchor="middle">30.7</text></svg></figure>

Three kinds of chip matter. Nvidia GPUs are the default for training and most inference. Google sells its own TPUs, and Alphabet's CEO described TPU demand as extraordinary on the Q3 call[^104]. Amazon (Trainium and Graviton) and Microsoft (Maia and Cobalt) build their own silicon to lower cost per token and reduce dependence on one supplier. Neoclouds such as CoreWeave and Nebius rent GPUs without the broader cloud menu, and Oracle OCI sits between them and the big three.

The spend behind this is large. Amazon spent $75.9B on capex in the quarter and guides about $220B for 2026.[^144] Alphabet guides $195B to $205B for 2026.[^147] Power and cooling are the other bottleneck: a power and cooling failure in Azure West US 2 on 29 and 30 May 2026 ran for 22 hours.[^150]

#### Storage, networking and the region/availability-zone model

**A region is a cluster of availability zones, and almost every cloud outage is a story about where a team put its single point of failure.** A region holds several zones, each with its own power, cooling and network. Customers who spread across zones survive a zone fault; customers who depend on one regional control plane do not. On 19 and 20 October 2026 a Google Cloud power fault in europe-west2 (London) ran for 6 hours 8 minutes after a generator controller misread voltage on an isolated feed.[^103]

Storage comes in three shapes: object (S3, Cloud Storage, Blob), block (disks attached to a virtual machine) and file. Object storage is cheap to hold and expensive to move out, which is why egress fees are a lock-in lever. The EU Data Act applied from 12 September 2025 and bans switching charges from 12 January 2027; providers may charge only cost-based fees for parallel multi-cloud use.[^152]

The network layer includes the CDN and DNS that sit in front of everything. Cloudflare's 20 February 2026 outage came from a change to 1.1.1.1 that altered the order of CNAME records in DNS responses and broke resolution for some clients.[^162]

#### Containers, serverless and platform layers

**Containers made workloads portable, serverless made them billable by the millisecond, and platform engineering is the layer that decides whether developers ever see either.** Kubernetes (EKS, AKS, GKE) is the common control plane. Serverless functions (Lambda, Cloud Run functions, Azure Functions) charge per invocation and time. AWS Lambda alone now runs at a $1B annual revenue rate.[^87]

Above these sit internal developer platforms (Backstage and its commercial forms, Atlassian Compass, Port) that give teams a paved road: a template, a pipeline, an owner and a runbook for each service. Frontend clouds (Vercel, Netlify, Cloudflare Workers) are the same idea for web teams: push to git, get a preview URL and a global deploy. The PM tension is control versus convenience. Big enterprises want policy and audit on the platform; startups want zero setup.

#### Developer workflow stack (IDE, source control, CI/CD, testing, observability)

**The workflow is a loop of write, review, build, test, deploy and observe, and each step has a different buyer and a different tool.** The loop below is what a feature touches.

| Step | Typical tools | Who buys |
|---|---|---|
| Write | VS Code, JetBrains IDEs, Cursor, Copilot, Claude Code | Developer, then engineering manager |
| Source control and review | GitHub, GitLab, Bitbucket | Engineering leadership, procurement |
| Build and deploy | GitHub Actions, GitLab CI, Jenkins, Vercel | Platform team |
| API design and test | Postman, Insomnia, contract tests | Developers, QA, platform |
| Cross-device test | BrowserStack, Sauce Labs, in-house device labs | QA lead, engineering manager |
| Observe and respond | Datadog, Grafana, Sentry, New Relic, PagerDuty | SRE, platform, CTO |

Developers care about OpenTelemetry because it lets them change the observability vendor without rewriting instrumentation. Datadog still grew 35% to $1.20B in Q3 2026, with about 4,860 customers above $100k ARR against about 4,060 a year earlier.[^114]

#### AI layer (model hosting, coding agents, MCP, evals)

**The AI layer has four parts: models, the cloud that hosts them, the agent that wraps them, and the protocol that lets the agent touch your tools.** Hyperscalers host third-party and first-party models (Bedrock, Azure Foundry, Vertex; the enterprise model platforms are covered in the [data and AI](#i13-data-analytics-enterprise-ai) brief, so this primer stays at the coding-tool layer). Coding agents (Copilot, Cursor, Claude Code, Codex) call those models and read, edit and run code. MCP, the Model Context Protocol, is the connector standard; in Postman's 2025 survey of more than 5,700 people, about two-thirds knew of MCP but only 10% used it regularly.[^113]

Evals are the quality gate. A team writes test prompts and scoring rules, runs them on every model or prompt change, and blocks the release if the score drops. The honest state of the evidence is mixed. METR's 2025 trial found experienced open-source developers were 19% slower with AI tools while believing they were faster, and a 2026 follow-up was abandoned because its data was too compromised to give reliable results.[^29]

#### Security stack (identity, endpoint, network, cloud posture, SOC)

**Security is sold in layers that vendors are now trying to merge into one platform.** Identity (Okta, Microsoft Entra, passkeys) decides who you are. Endpoint (CrowdStrike Falcon, SentinelOne, Microsoft Defender) watches devices. Network (Palo Alto firewalls, Zscaler, Cloudflare Zero Trust) controls traffic. Cloud posture (Wiz, Prisma Cloud) finds misconfigurations and exposed secrets. The security operations centre (SOC) collects alerts into one place, and SIEM and XDR products sit there.

The merge is real. Google closed its acquisition of Wiz on 11 March 2026 and kept the Wiz brand.[^119] Palo Alto bought CyberArk in February 2026, mostly with stock.[^163] CrowdStrike reached $5.84B ending ARR at 31 July 2026, up 25%, with Falcon Flex accounts above $2.29B of that.[^15]

#### What a PM can and cannot change

**A PM controls the experience, packaging and defaults; the model, the region and the physics of power belong to someone else.** Use this split in any answer.

| You can change | You can influence | You cannot change |
|---|---|---|
| Onboarding, defaults, in-product guardrails | Which model a feature calls, cost per task | GPU supply and delivery dates |
| Packaging, limits, pricing meters, budgets | Latency, through caching and routing | Region power and cooling |
| Alert grouping, noise controls, dashboards | Uptime targets, through design reviews | Upstream vendor outages |
| Permissions model, audit logs | Data residency options | Law (DPDP, CERT-In, Data Act) |

India adds constraints a global PM may forget. CERT-In requires cyber incidents to be reported within six hours, and the DPDP Rules notified on 13 November 2025 phase in the main obligations on 13 May 2027, with a detailed breach report due within 72 hours.[^31]


::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 164 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 35 items in this module
As of: 11 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [github.blog](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/)
[^2]: [techinsights.com](https://techinsights.com/node/61958)
[^3]: [softwarestrategiesblog.com](https://softwarestrategiesblog.com/2026/10/05/gartner-3q26-information-security-forecast-post-quantum-firewalls-2030/)
[^4]: [gartner.com](https://gartner.com/en/newsroom/press-releases/2026-06-01-gartner-forecasts-end-user-public-cloud-spending-in-india-to-surpass-17-billion-us-dollars-in-2026)
[^5]: [aboutamazon.com](https://aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report)
[^6]: [microsoft.com](https://microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)
[^7]: [9to5google.com](https://9to5google.com/2026/10/28/alphabet-q3-2)
[^8]: [aws.amazon.com](https://aws.amazon.com/savingsplans/)
[^9]: [azure.microsoft.com](https://azure.microsoft.com/en-us/pricing/reservations/)
[^10]: [aws.amazon.com](https://aws.amazon.com/about-aws/whats-new/2024/01/aws-marketplace-simplified-reduced-listing-fees)
[^11]: [cloudmagazin.com](https://cloudmagazin.com/en/2026/07/17/cloud-marketplace-when-partners-lose-out-on-margins/)
[^12]: [github.blog](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing/)
[^13]: [sec.gov](https://sec.gov/Archives/edgar/data/0001561550/000162828026069792/ex-991x20260930x8k.htm)
[^14]: [sec.gov](https://sec.gov/Archives/edgar/data/0001477333/000147733326000060/q326exhibit991.htm)
[^15]: [ir.crowdstrike.com](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-second-quarter-fiscal-year-2027-financial)
[^16]: [pulse2.com](https://pulse2.com/palo-alto-networks-q4-revenue-rises-34-to-3-41-billion-as-next-generation-security-arr-jumps-63-to-9-1-billion/)
[^17]: [learn.microsoft.com](https://learn.microsoft.com/marketplace/azure-consumption-commitment-benefit)
[^18]: [docs.cloud.google.com](https://docs.cloud.google.com/docs/cuds)
[^19]: [webull.com](https://webull.com/news/15828153888932864)
[^20]: [letsdatascience.com](https://letsdatascience.com/blog/google-cloud-doubled-alphabet-burned-9-billion-cash)
[^21]: [datastudios.org](https://datastudios.org/post/microsoft-q1-fy27-results-azure-48-percent-33-2-billion-capex-45-2-billion)
[^22]: [datastudios.org](https://datastudios.org/post/amazon-q3-2026-results-aws-39-percent-growth-46-billion-220-billion-capex)
[^23]: [fourweekmba.com](https://fourweekmba.com/anthropic-q2-2026-margin-inflection/)
[^24]: [ianslive.in](https://ianslive.in/indias-data-centre-capacity-expected-to-jump-to-6-gw-by-2029--20260902131252)
[^25]: [theregister.com](https://theregister.com/a/5281835)
[^26]: [fstech.co.uk](https://fstech.co.uk/fst/EU_Names_19_Critical_Tech_Providers_Under_DORA_Including_AWS_Google_And_Microsoft.php)
[^27]: [securityweek.com](https://securityweek.com/wiz-joins-google-cloud-as-landmark-acquisition-closes/)
[^28]: [github.blog](https://github.blog/news-insights/company-news/github-copilot-is-moving-to-usage-based-billing)
[^29]: [blog.robbowley.net](https://blog.robbowley.net/2026/04/04/metrs-developer-productivity-research-2026-update)
[^30]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/datadog-q3-2026-earnings-call-000536995)
[^31]: [azbpartners.com](https://azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect)
[^32]: [datacenterknowledge.com](https://datacenterknowledge.com/cloud/cloud-revenue-hits-168b-as-ai-capacity-expands)
[^33]: [srgresearch.com](https://srgresearch.com/articles/q2-cloud-market-passes-143-billion-highest-growth-rate-in-eight-years)
[^34]: [theregister.com](https://theregister.com/2025/11/20/aws_loses_market_share_azure_google/)
[^35]: [srgresearch.com](https://srgresearch.com/articles/cloud-market-jumped-to-330-billion-in-2024-genai-is-now-driving-half-of-the-growth)
[^36]: [srgresearch.com](https://srgresearch.com/articles/cloud-market-share-trends-big-three-together-hold-63-while-oracle-and-the-neoclouds-inch-higher)
[^37]: [rcrwireless.com](https://rcrwireless.com/20260602/telco-cloud/ai-cloud-synergy)
[^38]: [channeldive.com](https://channeldive.com/news/neocloud-ai-boom-nvidia-coreweave/806072/)
[^39]: [gradually.ai](https://gradually.ai/en/cursor-statistics/)
[^40]: [yourstory.com](https://yourstory.com/2026/02/union-budget-tax-holiday-global-cloud-data-centre-companies-google-amazon-microsoft)
[^41]: [business-standard.com](https://business-standard.com/technology/artificial-intelligence/india-ai-compute-race-subsidised-gpu-capability-gap-126062900734_1.html)
[^42]: [gtlaw.com](https://gtlaw.com/en/insights/2026/7/eu-digital-omnibus-package-proposes-amendments-to-data-act)
[^43]: [gov.uk](https://gov.uk/government/news/cma-launches-strategic-market-status-investigation-into-microsofts-business-software-ecosystem)
[^44]: [news.bloomberglaw.com](https://news.bloomberglaw.com/antitrust/ftc-ratchets-up-microsoft-probe-queries-rivals-on-cloud-ai)
[^45]: [therecord.media](https://therecord.media/eu-cyber-filing-ireland-spain-france-netherlands-nis2)
[^46]: [noerr.com](https://noerr.com/en/insights/cra-single-reporting-platform-launched-reporting-requirements-apply-with-immediate-effect)
[^47]: [gibsondunn.com](https://gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)
[^48]: [mayerbrown.com](https://mayerbrown.com/insights/publications/2026/01/administration-policies-on-advanced-ai-chips-codified)
[^49]: [beancount.io](https://beancount.io/blog/2026/05/14/sec-cybersecurity-disclosure-rule-item-105-form-8-k-public-companies-four-business-day-materiality-attorney-general-delay-regulation-sk-item-106-guide)
[^50]: [globalpolicywatch.com](https://globalpolicywatch.com/2026/06/the-eu-cloud-and-ai-development-act-in-depth)
[^51]: [ksandk.com](https://ksandk.com/data-protection-and-data-privacy/dpdp-act-rules-2026-compliance-deadline/)
[^52]: [ssrana.in](https://ssrana.in/articles/cert-ins-new-ai-vulnerability-guidelines-a-quick-reference-for-oems-tech-vendors-and-in-house-counsel/)
[^53]: [drishtiias.com](https://drishtiias.com/daily-updates/daily-news-analysis/cloud-ecosystem-in-india/print_manually)
[^54]: [secureframe.com](https://secureframe.com/blog/fedramp-20x-roadmap.md)
[^55]: [stackoverflow.co](https://stackoverflow.co/company/press/archive/stack-overflow-2025-developer-survey/)
[^56]: [windowscentral.com](https://windowscentral.com/microsoft/github-ceo-resigns-ending-independent-operations-as-platform-joins-microsofts-coreai-division)
[^57]: [siliconangle.com](https://siliconangle.com/2026/05/27/vibe-coding-startup-cognition-doubles-valuation-new-1b-round/)
[^58]: [blog.mean.ceo](https://blog.mean.ceo/vercel-news-november-2026/)
[^59]: [aws.amazon.com](https://aws.amazon.com/message/101925/)
[^60]: [thousandeyes.com](https://thousandeyes.com/blog/microsoft-azure-front-door-outage-analysis-october-29-2025)
[^61]: [siliconangle.com](https://siliconangle.com/2025/11/03/openai-inks-38b-ai-infrastructure-deal-aws/)
[^62]: [thenextweb.com](https://thenextweb.com/news/cursor-anysphere-2-billion-funding-50-billion-valuation-ai-coding)
[^63]: [india-briefing.com](https://india-briefing.com/news/dpdp-rules-2025-india-data-protection-law-compliance-40769.html)
[^64]: [blog.cloudflare.com](https://blog.cloudflare.com/18-november-2025-outage/)
[^65]: [constellationr.com](https://constellationr.com/insights/news/palo-alto-networks-acquires-chronosphere-335-billion-reports-strong-q1)
[^66]: [aboutamazon.com](https://aboutamazon.com/news/aws/aws-re-invent-2025-ai-news-updates)
[^67]: [metr.org](https://metr.org/blog/2026-02-24-uplift-update/)
[^68]: [businesswire.com](https://businesswire.com/news/home/20260302523854/en/Postman-Unveils-a-New-Era-for-AI-Native-API-Development)
[^69]: [clearygottlieb.com](https://clearygottlieb.com/news-and-insights/news-listing/google-completes-32-billion-acquisition-of-wiz)
[^70]: [assets.publishing.service.gov.uk](https://assets.publishing.service.gov.uk/media/6ad1cb60e5db84746b4796d1/Update_on_cloud_actions_-_covering_March_to_October_2026.pdf)
[^71]: [techcrunch.com](https://techcrunch.com/2026/09/15/the-worst-hacks-and-breaches-of-2026-so-far/)
[^72]: [thenewstack.io](https://thenewstack.io/github-copilot-usage-billing/)
[^73]: [techradar.com](https://techradar.com/pro/security/mini-shai-halud-hackers-publish-over-600-compromised-npm-packages-developers-warned-to-be-on-their-guard)
[^74]: [officechai.com](https://officechai.com/ai/openais-codex-reaches-5-million-users-resets-rate-limits-for-users/)
[^75]: [fourweekmba.com](https://fourweekmba.com/ai-claude-code-run-rate-agentic-layer/)
[^76]: [thenewstack.io](https://thenewstack.io/cursor-pricing-token-billing/)
[^77]: [blog.incidenthub.cloud](https://blog.incidenthub.cloud/aws-cloudfront-outage-jul-16-2026)
[^78]: [pulse2.com](https://pulse2.com/coreweave-revenue-backlog-reaches-104-billion-before-another-25-billion-of-new-commitments/)
[^79]: [press.aboutamazon.com](https://press.aboutamazon.com/aws-international/2026/8/razorpay-launches-vulcan-indias-first-ai-payments-foundation-model-fueled-by-nvidia-and-aws-re-architecting-payments-for-a-350-bn-e-comm-future-by-2030)
[^80]: [sec.gov](https://sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)
[^81]: [okta.com](https://okta.com/newsroom/press-releases/okta-announces-second-quarter-2027-financial-results/)
[^82]: [fool.com](https://fool.com/investing/2026/09/02/why-gitlab-stock-jumped-today/)
[^83]: [enterprisedna.co](https://enterprisedna.co/resources/news/anthropic-100-billion-revenue-run-rate-ipo-november-2026)
[^84]: [crnasia.com](https://crnasia.com/india/news/2026/microsoft-expands-sovereign-ai-infrastructure-in-india-with-hyderabad-cloud-region)
[^85]: [letsdatascience.com](https://letsdatascience.com/news/microsoft-reports-19-revenue-growth-and-48-azure-growth-in-q-bd5ee9a7)
[^86]: [thenextweb.com](https://thenextweb.com/news/copilot-daily-users-nadella-foundry-agent-365)
[^87]: [constellationr.com](https://constellationr.com/insights/news/aws-q3-revenue-growth-surges-39-capex-stings-amazons-cash-flow)
[^88]: [sec.gov](https://sec.gov/Archives/edgar/data/0001447669/000144766926000106/twloq326ex991.htm)
[^89]: [finviz.com](https://finviz.com/news/415232/datadog-announces-third-quarter-2026-financial-results)
[^90]: [business-standard.com](https://business-standard.com/amp/industry/news/github-india-57-million-developers-2030-ai-growth-125102801381_1.html)
[^91]: [business-standard.com](https://business-standard.com/industry/news/india-s-data-centre-capacity-to-double-by-2027-rise-5x-by-2030-macquarie-125102801409_1.html)
[^92]: [mitsloanme.com](https://mitsloanme.com/?p=10757)
[^93]: [outlookbusiness.com](https://outlookbusiness.com/economy-and-policy/meity-empanels-aws-asia-pacific-hyderabad-region-for-government-workloads)
[^94]: [darkreading.com](https://darkreading.com/cyberattacks-data-breaches/new-regulations-give-indian-orgs-6-hours-to-report-cyber-incidents)
[^95]: [yourstory.com](https://yourstory.com/enterprise-story/2026/05/gccs-number-touch-2117-in-india-revenue-just-short-of-100-billion)
[^96]: [sacra.com](https://sacra.com/c/browserstack/)
[^97]: [smartstartupscout.blogspot.com](https://smartstartupscout.blogspot.com/2026/05/the-developer-customer-gap-is-worth-115.html)
[^98]: [outlookbusiness.com](https://outlookbusiness.com/news/phonepe-bets-on-infrastructure-to-back-its-public-market-pitch)
[^99]: [s2.q4cdn.com](https://s2.q4cdn.com/299287126/files/doc_earnings/2026/q3/earnings-result/AMZN-Q3-2026-Earnings-Release.pdf)
[^100]: [tikr.com](https://tikr.com/blog/palo-alto-and-crowdstrike-jumped-6-and-okta-up-5-as-evercore-survey-flags-stronger-cyber-demand)
[^101]: [tickeron.com](https://tickeron.com/earnings/MSFT)
[^102]: [reuters.com](https://reuters.com/business/alphabets-google-cloud-unit-beats-quarterly-revenue-estimates-steady-ai-demand-2026-10-28)
[^103]: [controlplane.com](https://controlplane.com/blog/post/cloud-outage-tracker)
[^104]: [crn.com](https://crn.com/news/cloud/2026/cloud-market-share-q3-google-cloud-gains-as-aws-loses-ground-anthropic-and-spacex-crack-into-top-10)
[^107]: [dealroom.co](https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue)
[^108]: [sacra.com](https://sacra.com/c/cursor)
[^109]: [aibusinessweekly.net](https://aibusinessweekly.net/p/claude-code-statistics)
[^110]: [sentisight.ai](https://sentisight.ai/openai-vs-anthropic-sales-success)
[^111]: [unite.ai](https://unite.ai/replits-9b-valuation-proves-the-vibe-coding-gold-rush-is-real)
[^112]: [stackoverflow.co](https://stackoverflow.co/company/press/archive/stack-overflow-annual-developer-survey-ai-trust-conditional)
[^113]: [businesswire.com](https://businesswire.com/news/home/20251008162423/en/One-in-Four-Developers-Now-Design-APIs-for-AI-Agents-According-to-Postmans-2025-State-of-the-API-Report)
[^114]: [investors.datadoghq.com](https://investors.datadoghq.com/news-releases/news-release-details/datadog-announces-third-quarter-2026-financial-results)
[^115]: [leverageshares.com](https://leverageshares.com/us/insights/cybersecurity-stocks-ai-is-fueling-best-ever-earnings)
[^116]: [cloudflare.com](https://cloudflare.com/press/press-releases/2026/cloudflare-announces-third-quarter-2026-financial-results)
[^117]: [investors.twilio.com](https://investors.twilio.com/news-releases/news-release-details/twilio-announces-third-quarter-2026-results)
[^118]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/palo-alto-networks-crowdstrike-sink-235225172)
[^119]: [telecomtv.com](https://telecomtv.com/content/digital-platforms-services/google-completes-acquisition-of-wiz-55062)
[^120]: [perplexity.ai](https://perplexity.ai/finance/ZS)
[^121]: [survey.stackoverflow.co](https://survey.stackoverflow.co/2026)
[^122]: [survey.stackoverflow.co](https://survey.stackoverflow.co/2026/ai)
[^123]: [github.blog](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1)
[^124]: [ir.aboutamazon.com](https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Third-Quarter-Results/default.aspx)
[^125]: [sec.gov](https://sec.gov/Archives/edgar/data/1018724/000101872426000038/amzn-20260930xex991.htm)
[^126]: [stocktitan.net](https://stocktitan.net/sec-filings/AMZN/10-q-amazon-com-inc-quarterly-earnings-report-0886894d9c78.html)
[^127]: [s206.q4cdn.com](https://s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf)
[^128]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/alphabet-q3-earnings-call-highlights-050416594.html)
[^129]: [microsoft.com](https://microsoft.com/en-us/investor/events/fy-2027/earnings-fy-2027-q1)
[^130]: [docs.github.com](https://docs.github.com/en/copilot/get-started/plans)
[^131]: [techspot.com](https://techspot.com/news/111132-satya-nadella-argues-microsoft-ai-bet-paying-off.html)
[^132]: [aibusinessweekly.net](https://aibusinessweekly.net/p/cursor-ai-statistics)
[^133]: [saastr.com](https://saastr.com/inference-is-the-new-sales-marketing-spend/)
[^134]: [newcomer.co](https://newcomer.co/p/cursors-popularity-has-come-at-a)
[^135]: [sg.finance.yahoo.com](https://sg.finance.yahoo.com/news/datadog-inc-ddog-q3-2026-210636650.html)
[^136]: [sec.gov](https://sec.gov/Archives/edgar/data/1561550/000162828026008819/ddog-20251231.htm)
[^137]: [boardroomalpha.com](https://boardroomalpha.com/sec/twlo-10-k-2026-02-24-0001447669-26-000021)
[^138]: [finance.yahoo.com](https://finance.yahoo.com/quote/TWLO.VI/earnings/TWLO.VI-Q3-2026-earnings_call-726860.html)
[^139]: [ir.crowdstrike.com](https://ir.crowdstrike.com/node/17376/pdf)
[^140]: [paloaltonetworks.com](https://paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-fourth-quarter-and-fiscal-year-2026-financial-results)
[^141]: [webull.com](https://webull.com/news/15497781704532992)
[^142]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/panw-q4-earnings-beat-estimates-141200396.html)
[^143]: [fool.com](https://fool.com/earnings/call-transcripts/2025/06/03/crowdstrike-crwd-q1-2026-earnings-transcript/)
[^144]: [fierce-network.com](https://fierce-network.com/cloud/aws-revenue-grew-nearly-40-q3-it-wasnt-enough-investors)
[^145]: [ianslive.in](https://ianslive.in/amazon-microsoft-google-bet-big-on-india-with-massive-675-billion-investments--20251210143735)
[^146]: [stocktitan.net](https://stocktitan.net/articles/microsoft-q1-fiscal-2027-earnings-azure-growth-ai-spending)
[^147]: [nextgcomm.com](https://nextgcomm.com/financials-google-q3-earnings-results-2026-analysis)
[^148]: [forbes.com](https://forbes.com/sites/fionariley/2026/10/29/amazon-falls-short-of-overall-revenue-prediction-despite-aws-revenue-growth-nearing-40)
[^149]: [cnbc.com](https://cnbc.com/2026/10/29/amazon-amzn-q3-earnings-report-2026.html)
[^150]: [ideatives.com](https://ideatives.com/briefs/cloud-outages)
[^151]: [heygotrade.com](https://heygotrade.com/en/news/datadog-q3-2026-financial-results)
[^152]: [ecorpit.com](https://ecorpit.com/eu-data-act-cloud-switching-fees-ban-january-2027)
[^153]: [steptoe.com](https://steptoe.com/en/news-publications/stepahead-antitrust-and-competition-insights/uk-competition-and-markets-authority-accepts-voluntary-commitments-to-address-cloud-market-concerns.html)
[^154]: [pulse.bot](https://pulse.bot/enterprise/news/ftc-digs-deeper-into-microsofts-bundling-and-licensing-practices-72831c8d-660b-40d3-bff9-6a7654756d29)
[^155]: [engage.cloudsmith.com](https://engage.cloudsmith.com/5718-malicious-commits-in-6-hours-openai-hit.-an-attack-worm-gets-open-sourced-inside-your-may-recap)
[^156]: [thestack.technology](https://thestack.technology/how-github-and-grafana-were-hit-by-supply-chain-attacks/)
[^157]: [dev.to](https://dev.to/osalt/when-the-oss-is-alive-but-the-license-isnt-sentry-mongodb-elasticsearch-redis-may-2026-3ec6)
[^158]: [european.cloud](https://european.cloud/2026/01/aws-esc-launch/)
[^159]: [legal500.com](https://legal500.com/developments/?p=53484)
[^160]: [ssrana.in](https://ssrana.in/articles/meity-plans-to-cut-short-dpdp-compliance-timeline-and-notify-cross-border-restrictions-for-sdfs/)
[^161]: [dce.visionias.in](https://dce.visionias.in/upsc-daily-news-summary/article/2026-03-27/the-economic-times/security/desi-data-to-get-top-secret-a-b-sovereign-cover-under-new-cloud-rules)
[^162]: [blog.cloudflare.com](https://blog.cloudflare.com/tag/post-mortem)
[^163]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/palo-alto-networks-crowdstrike-sink-235225172.html)
[^164]: [microsoft.com](https://microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q4)
[^165]: [microsoft.com](https://microsoft.com/en-us/investor/events/fy-2026/earnings-fy-2026-q2)
[^166]: [lewissilkin.com](https://lewissilkin.com/en/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo)
