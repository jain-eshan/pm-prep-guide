---
id: i14-hr-tech-vertical-saas-primer
title: "HR tech and vertical SaaS: industry primer"
section: industries
order: 15
minutes: 87
level: reference
status: researched-unchecked
as_of: 2026-11-13
summary: "The industry primer research behind the HR tech and vertical SaaS brief."
group: industries
industry: i14-hr-tech-vertical-saas
prereqs: [i14-hr-tech-vertical-saas]
related: [i14-hr-tech-vertical-saas-companies, i14-hr-tech-vertical-saas-questions, i14-hr-tech-vertical-saas-voices]
tags: [industry-playbook, hr-tech-and-vertical-saas]
---

# HR tech and vertical SaaS: industry primer

Part of the [HR tech and vertical SaaS](#i14-hr-tech-vertical-saas) brief.

Full breakdowns: [Workday](#i14-hr-tech-vertical-saas-companies~workday), [Darwinbox](#i14-hr-tech-vertical-saas-companies~darwinbox), [Keka](#i14-hr-tech-vertical-saas-companies~keka), [ServiceNow](#i14-hr-tech-vertical-saas-companies~servicenow), [SAP](#i14-hr-tech-vertical-saas-companies~sap), [Oracle](#i14-hr-tech-vertical-saas-companies~oracle), [Toast](#i14-hr-tech-vertical-saas-companies~toast), [Veeva](#i14-hr-tech-vertical-saas-companies~veeva) and [Khatabook and Vyapar](#i14-hr-tech-vertical-saas-companies~khatabook-and-vyapar). [Short cards](#i14-hr-tech-vertical-saas-companies~short-cards) for 8 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read the module. Write where you got stuck.

**1. Employees at a 600-person Pune company say take-home fell after the November 2025 payroll update. Is it a bug or a rule, and what do you ship?** Name the check you run first, the rule that explains most cases and the payslip view that ends the tickets. Check: the Keka card, India Labour Codes in the rules, and Q4.

**2. Design a hiring and pay product inside an HR suite for a warehouse worker who moves between gig apps and has no email.** Name the identity, the first payout and who has to fund social security. Check: the Darwinbox card (hook 1, reported at BTC Handbook 2026 p.74[^1]) and Q3.

**3. Workday's agent revenue is growing, yet its seat-based growth is slowing. How do you price agents so a CHRO can forecast the bill?** Name the meter, the cap and what you will not publish. Check: the Workday card and Q2.

**4. Khatabook and Vyapar have millions of users and still lose money. You are the PM at Razorpay with a POS for kirana and restaurants: where does your revenue come from?** Name software, payments, credit and the one rule that limits payments. Check: the Khatabook and Vyapar card, the Toast card and Q5.

**5. A pharma commercial head in Hyderabad runs Veeva CRM on Salesforce and is told support ends in December 2029. Do you move, wait or buy Salesforce's life-sciences cloud, and what do you ask Veeva for?** Name migration cost, the data fight with IQVIA and the proof you need. Check: the Veeva card and Q8.
:::

## Industry primer

### What job the industry does

**HR tech and vertical SaaS do one job: they become the system of record for one function or one profession, then add payments and workflow on top, which is why they sit on one day.**

HR tech is a function-vertical. The employee record, the pay run, the leave balance and the performance cycle live in one system (Workday, SAP SuccessFactors, Oracle Fusion HCM, Darwinbox, Keka, Rippling, Gusto, ADP). Vertical SaaS is a profession-vertical. A restaurant runs on Toast, a pharma sales and trials team on Veeva, a contractor on Procore, a kirana or small trader on Vyapar or Khatabook. In both cases the software starts as a record, then captures the money that flows through that record: payroll funds, card payments, loans, benefits.

The buyer and the user differ. A CHRO, CFO or CIO signs the HCM contract; payroll admins, managers and employees use it; in India an HR head at a global capability centre (GCC) often decides. A restaurant owner signs for Toast, while servers and kitchen staff live in it all day. A pharma commercial head buys Veeva CRM, and a rep logs the calls.

::: idea
The shared pattern is record, then payments, then workflow, then AI agents. Ask four questions of any product here: what record does it own, what money flows through it, which workflow does it control, and what does an agent change about the seat count.
:::

| Layer | HR tech example | Vertical SaaS example | What it earns |
|---|---|---|---|
| System of record | Employee master, org chart | Menu, tables, trial data, ledger | Subscription |
| Money movement | Payroll, tax filing, benefits | Card processing, working-capital loans | Take rate, float |
| Workflow | Hiring, leave, service requests | Orders, field visits, submittals | Modules and usage |
| Agents | Recruiting and service agents | Menu, labour and marketing agents | Credits, outcome fees |

### How the money works

**Subscription pays for the record, but the best margin pool in both halves is the money that moves through it: payroll float at ADP, card take rate at Toast.**

| Revenue line | Who pays | Meter and size | As of | Chip |
|---|---|---|---|---|
| HCM suite subscription (Workday) | CHRO, CFO | Per employee, annual contract. Subscription revenue $2.471B, up 13.9 percent; 12-month backlog $9.034B | Qtr to 31 Jul 2026 |[^2] |
| SMB HR and payroll (Rippling) | Founder, ops lead | Estimated base about $35 a month plus about $8 per employee per month for payroll; no public rate card | Oct 2026 |[^3] |
| Indian HRMS (greytHR, Keka) | HR head, founder | Base fee plus per head: greytHR Rs 2,495 base and Rs 45 a head above 50; Keka about Rs 9,999 a month for up to 100 employees | May 2026 |[^4] |
| Payroll float (ADP) | Client funds, not billed | Interest on funds held for clients $329.3M in the quarter, 6.0 percent of $5,490.7M revenue (calculated); average balance $36.9B at 3.6 percent | Qtr to 30 Sep 2026 |[^5] |
| Payments take rate (Toast) | Restaurant, via card fees | Fintech revenue $1,619M on $61.8B GPV, about 2.6 cents per dollar; fintech gross profit $380M, about 0.6 cent (calculated) | Qtr to 30 Sep 2026 |[^6] |
| Vertical SaaS subscription (Veeva) | Pharma commercial and R&D | Subscription $766.8M, up 16 percent; non-GAAP subscription gross margin 86.6 percent | Qtr to 31 Jul 2026 |[^7] |
| AI agents (Workday) | CHRO, via credits | Flex Credits, metered per completed action; AI above $100M of new ACV, over 25 percent of the quarter | Aug 2026 |[^8][^9] |
| AI agents (Veeva Aspen CRM) | Small pharma, tech firms | $50 per user per month with overage | Aug 2026 |[^10] |

Indian MSME apps show the weak end. Vyapar earned Rs 69 crore operating revenue in FY25, about 90 percent from software licences, against a Rs 63 crore loss and cash down 93 percent to Rs 6 crore.[^11] OkCredit earned Rs 23.3 crore with a Rs 23.2 crore loss.[^12] Without a payments take rate, a bookkeeping app depends on low-priced licences, and UPI zero-MDR limits what payments can add (see the rules sections).

#### Four meters compared

| Meter | Example | Wins when | Breaks when |
|---|---|---|---|
| Per employee per month | Workday, Rippling, greytHR | Headcount grows, buyer wants a fixed bill | Layoffs shrink the base; agents replace seats |
| Take rate on payments | Toast, Razorpay POS | Sales volume grows | Zero-MDR, interchange cuts, merchant switches PSP |
| Float yield | ADP, Paycom | Rates stay high and balances grow | Rates fall; ADP's client funds yield was 3.6 percent[^5] |
| Credits or outcome | Workday Flex Credits, Veeva Falcon (pricing still being set) | Agents do paid work | Buyers cannot forecast; bill shock |

The tension for a PM: the old meter (seats) is predictable, and the new meter (credits) tracks value but frightens finance teams. Workday says 5,500 customers use at least one of its agents, but some are on free credits, so paid adoption is untested.[^8]

### Value chain and who captures value

**Value pools at the record and at the money, while implementation partners and payment processors take the toll in between.**

```diagram
type: tree
title: HR tech and vertical SaaS stack, from data to cash
tree: |
  Source data (HRIS entries, time clocks, bank accounts, POS taps, trial sites)
    System of record (Workday, SuccessFactors, Oracle HCM, Darwinbox, Keka, Toast, Veeva Vault)
      Workflow and modules (recruiting, learning, service desk, kitchen display, CRM)
        Money rails (payroll banks, tax filing, PF and ESI, acquirers, card networks, UPI)
          AI agents (Sana, Joule, Now Assist, Toast IQ, Falcon)
            Services (implementation partners, GCC HR ops, payroll bureaus)
```

| Layer | Who captures margin | Squeeze |
|---|---|---|
| Record | Suites and verticals: Veeva 86.6 percent non-GAAP[^7] | Point tools bundled into suites (Rippling, Oracle) |
| Money rails | Banks and card networks first, then the platform | Toast passes about 2.0 cents of each dollar to others (calculated) |
| Agents | Whoever owns the data the agent acts on | Model cost; SAP cloud gross margin slipped to 74.3 percent non-IFRS[^13] |
| Services | Integrators | Oracle says AI cut some go-lives from months to weeks[^14] |

```diagram
type: flow
title: Where one payroll rupee goes (India, illustrative)
steps:
  - Employer funds payroll | Company transfers net pay plus statutory dues to the payroll account.
  - Platform computes | Payroll software applies wages, PF, ESI, professional tax and TDS rules.
  - Employee paid | Net salary credits the employee's bank account on the pay date.
  - Statutory deposits | PF to EPFO, ESI, TDS to the tax department, by the monthly due dates.
  - Platform keeps its fee | Per head subscription, plus any payments or earned-wage attach.
```

```diagram
type: flow
title: Where one restaurant card dollar goes (US, Toast Q3 2026, calculated)
steps:
  - Diner taps the card | $1.00 of sales processed on the Toast terminal.
  - Network and issuer fees | About 2.0 cents leaves as cost of fintech revenue.
  - Toast revenue | About 2.6 cents arrives as fintech revenue.
  - Toast gross profit | About 0.6 cent remains after processing costs.
  - Restaurant receives | The rest of the dollar settles to the restaurant, minus fees.
```

The restaurant figures come from fintech revenue of $1,619M, cost of fintech revenue of $1,239M and GPV of $61.8B.[^6] The payroll flow is a process map, not a measured split, so it carries no numbers.

### Market structure and shares

**Workday leads global HCM with under a tenth of a fragmented market; the suite fight (Workday, SAP, Oracle, ServiceNow) is growing at 10 to 26 percent while vertical leaders grow at 16 to 24 percent.**

| Player | Latest figure | As of | Chip |
|---|---|---|---|
| Workday | Total revenue $2.649B, up 12.8 percent; over 11,500 customers | Qtr to 31 Jul 2026 |[^2][^8] |
| SAP | Cloud revenue EUR 6,668M, up 26 percent; current cloud backlog EUR 24.1B | Qtr to 30 Sep 2026 |[^13] |
| Oracle | Cloud applications $4.2B, up 10 percent; Fusion up 14 percent | Qtr to 31 Aug 2026 |[^15][^14] |
| ServiceNow | Subscription $3,988M, up 21 percent; GAAP subscription gross margin 73.5 percent | Qtr to 30 Sep 2026 |[^16] |
| ADP | Revenue $5.5B, up 6 percent; US pays per control up 2 percent | Qtr to 30 Sep 2026 |[^5] |
| Rippling | ARR over $1B, up 78 percent (Sacra estimate, unaudited) | Mar 2026 |[^3] |
| Gusto | Over $1B trailing revenue; valued near $9.3B | May 2026 |[^17] |
| Toast | ARR $2.5B, up 24 percent; about 8,500 net new locations in the quarter | 30 Sep 2026 |[^6] |
| Veeva | Total revenue $928.0M, up 18 percent; Vault CRM won at Lilly and Biogen | Qtr to 31 Jul 2026 |[^7][^10] |
| Darwinbox | Revenue Rs 533.9 crore in FY25 against Rs 334 crore for FY24 <span class="badge unconfirmed">Unconfirmed</span> (earlier reports put FY24 at about Rs 392 crore); over 1,016 enterprise customers | FY25 |[^18] |
| Keka | Revenue Rs 133.9 crore in FY25, up 54.5 percent | FY25 |[^19] |

Oracle's total cloud jumped 62 percent only because infrastructure grew 121 percent, so its applications line is the slow one here.[^15] SAP's quarter also had a one-off catch-up from customers returning from financial distress, so its 26 percent flatters the trend.[^13]

Full breakdowns: [Workday](#i14-hr-tech-vertical-saas-companies~workday), [Darwinbox](#i14-hr-tech-vertical-saas-companies~darwinbox), [Keka](#i14-hr-tech-vertical-saas-companies~keka), [ServiceNow](#i14-hr-tech-vertical-saas-companies~servicenow), [SAP](#i14-hr-tech-vertical-saas-companies~sap), [Oracle](#i14-hr-tech-vertical-saas-companies~oracle), [Toast](#i14-hr-tech-vertical-saas-companies~toast), [Veeva](#i14-hr-tech-vertical-saas-companies~veeva) and [Khatabook and Vyapar](#i14-hr-tech-vertical-saas-companies~khatabook-and-vyapar). [Short cards](#i14-hr-tech-vertical-saas-companies~short-cards) for 8 more.

#### Chart: growth by company
<figure class="chart"><figcaption><b>Latest quarter growth in the main recurring line, year on year (percent)</b> <em>percent</em><span class="cs"> Different lines, so read as direction: Workday subscription revenue, SAP cloud revenue, ServiceNow subscription revenue, Oracle cloud applications revenue, Toast ARR, Veeva subscription revenue. Workday quarter to 31 Jul 2026, Veeva to 31 Jul 2026, Oracle to 31 Aug 2026, SAP, ServiceNow and Toast to 30 Sep 2026.[^2][^13][^16]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Latest quarter growth in the main recurring line, year on year (percent) (percent)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">7.5</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">15.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">22.5</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">30.0</text><text class="ax" x="146" y="41.2" text-anchor="end">SAP cloud</text><rect class="bar s1" x="152" y="23.8" width="422.9" height="25.3"/><text class="vl" x="578.9" y="40.2">26.0</text><text class="ax" x="146" y="79.5" text-anchor="end">Toast ARR</text><rect class="bar s1" x="152" y="62.1" width="390.4" height="25.3"/><text class="vl" x="546.4" y="78.5">24.0</text><text class="ax" x="146" y="117.8" text-anchor="end">ServiceNow subscription</text><rect class="bar s1" x="152" y="100.4" width="341.6" height="25.3"/><text class="vl" x="497.6" y="116.8">21.0</text><text class="ax" x="146" y="156.2" text-anchor="end">Veeva subscription</text><rect class="bar s1" x="152" y="138.8" width="260.3" height="25.3"/><text class="vl" x="416.3" y="155.2">16.0</text><text class="ax" x="146" y="194.5" text-anchor="end">Workday subscription</text><rect class="bar s1" x="152" y="177.1" width="226.1" height="25.3"/><text class="vl" x="382.1" y="193.5">13.9</text><text class="ax" x="146" y="232.8" text-anchor="end">Oracle cloud apps</text><rect class="bar s1" x="152" y="215.4" width="162.7" height="25.3"/><text class="vl" x="318.7" y="231.8">10.0</text></svg></figure>

#### Chart: size of global HCM
<figure class="chart"><figcaption><b>Global HCM software market size (USD billion)</b> <em>USD billion</em><span class="cs"> Apps Run The World vendor-revenue tracker: 2022 to 2024 actuals and a 2029 forecast at 6.7 percent a year. Workday led 2024 with 9.8 percent share and the top ten together held 45.6 percent, so the rest of the market is long-tail. As of the 2024 data set.[^20]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Global HCM software market size (USD billion) (USD billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">50.0</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">75.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.0</text><text class="ax" x="128.2" y="264" text-anchor="middle">2022</text><rect class="bar s1" x="74.9" y="141.1" width="105.2" height="106.9"/><text class="vl" x="127.5" y="137.1" text-anchor="middle">46.5</text><text class="ax" x="280.8" y="264" text-anchor="middle">2023</text><rect class="bar s1" x="227.4" y="127.0" width="105.2" height="121.0"/><text class="vl" x="280.0" y="123.0" text-anchor="middle">52.6</text><text class="ax" x="433.2" y="264" text-anchor="middle">2024</text><rect class="bar s1" x="379.9" y="113.0" width="105.2" height="135.0"/><text class="vl" x="432.5" y="109.0" text-anchor="middle">58.7</text><text class="ax" x="585.8" y="264" text-anchor="middle">2029 forecast</text><rect class="bar s1" x="532.4" y="61.5" width="105.2" height="186.5"/><text class="vl" x="585.0" y="57.5" text-anchor="middle">81.1</text></svg></figure>

#### Chart: Toast volume
<figure class="chart"><figcaption><b>Toast gross payment volume per quarter (USD billion)</b> <em>USD billion</em><span class="cs"> Quarters ended 31 Mar and 30 Sep. Q3 2026 GPV grew 20 percent and Q1 2026 grew 22 percent. Restaurant sales are seasonal, so compare Q1 with Q1 and Q3 with Q3. As of 30 Sep 2026.[^6][^21]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Toast gross payment volume per quarter (USD billion) (USD billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">20.0</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">40.0</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">60.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">80.0</text><text class="ax" x="128.2" y="264" text-anchor="middle">Q1 2025</text><rect class="bar s1" x="74.9" y="126.7" width="105.2" height="121.3"/><text class="vl" x="127.5" y="122.7" text-anchor="middle">42.2</text><text class="ax" x="280.8" y="264" text-anchor="middle">Q3 2025</text><rect class="bar s1" x="227.4" y="99.9" width="105.2" height="148.1"/><text class="vl" x="280.0" y="95.9" text-anchor="middle">51.5</text><text class="ax" x="433.2" y="264" text-anchor="middle">Q1 2026</text><rect class="bar s1" x="379.9" y="100.5" width="105.2" height="147.5"/><text class="vl" x="432.5" y="96.5" text-anchor="middle">51.3</text><text class="ax" x="585.8" y="264" text-anchor="middle">Q3 2026</text><rect class="bar s1" x="532.4" y="70.3" width="105.2" height="177.7"/><text class="vl" x="585.0" y="66.3" text-anchor="middle">61.8</text></svg></figure>

#### Chart: India HR and MSME apps
<figure class="chart"><figcaption><b>Indian HR-tech and MSME-app revenue, latest filed year (Rs crore)</b> <em>Rs crore</em><span class="cs"> Darwinbox FY25 total revenue, Keka FY25, Vyapar FY25 operating revenue, OkCredit FY25 operating revenue, Khatabook FY24 (the latest year found, so one year older). Darwinbox and Keka are HR; the rest are bookkeeping and billing apps. Reported from RoC filings by trade press, not audited by this guide. As of Nov 2026.[^18][^19][^11][^12][^22]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Indian HR-tech and MSME-app revenue, latest filed year (Rs crore) (Rs crore)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">150.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">300.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">450.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">600.0</text><text class="ax" x="146" y="45.0" text-anchor="end">Darwinbox FY25</text><rect class="bar s1" x="152" y="24.9" width="434.2" height="30.7"/><text class="vl" x="590.2" y="44.0">533.9</text><text class="ax" x="146" y="91.0" text-anchor="end">Keka FY25</text><rect class="bar s1" x="152" y="70.9" width="108.9" height="30.7"/><text class="vl" x="264.9" y="90.0">133.9</text><text class="ax" x="146" y="137.0" text-anchor="end">Khatabook FY24</text><rect class="bar s1" x="152" y="116.9" width="83.5" height="30.7"/><text class="vl" x="239.5" y="136.0">102.7</text><text class="ax" x="146" y="183.0" text-anchor="end">Vyapar FY25</text><rect class="bar s1" x="152" y="162.9" width="56.1" height="30.7"/><text class="vl" x="212.1" y="182.0">69.0</text><text class="ax" x="146" y="229.0" text-anchor="end">OkCredit FY25</text><rect class="bar s1" x="152" y="208.9" width="19.0" height="30.7"/><text class="vl" x="175.0" y="228.0">23.3</text></svg></figure>

Read the India chart with care: Darwinbox is four times Keka, and the bookkeeping apps are small and loss-making. Darwinbox says overseas revenue grew 83 percent and international markets gave 63 percent of new sales.[^18] Khatabook's FY24 loss of Rs 116.24 crore on Rs 102.70 crore revenue shows the monetisation gap.[^22]

### Rules and regulators

**HR tech lives under payroll law, privacy law and AI hiring law; vertical SaaS adds payments and sector data rules.**

| Area | Rule | What changed or is pending | Chip |
|---|---|---|---|
| India labour | Four Labour Codes | In force 21 Nov 2025; central rules final 8 May 2026; states still issuing procedure, Maharashtra at draft |[^23] |
| India PF | EPF Scheme 2026 | Notified 29 Jun 2026; wage ceiling stays Rs 15,000, contributions above it voluntary; withdrawal categories cut from 13 to 3 |[^24] |
| India tax | Income-tax Act 2025 | Effective 1 Apr 2026; Form 16 becomes Form 130, Section 192 becomes 392 |[^25] |
| India privacy | DPDP Rules | Notified 13 Nov 2025; consent managers about 13 Nov 2026; main duties about 13 May 2027 |[^26] |
| India invoicing | GST e-invoicing | Mandatory above Rs 5 crore turnover; 30-day upload limit for Rs 10 crore and above |[^27] |
| US hiring AI | Mobley v. Workday | Applicant age-bias disparate-impact claim allowed on 6 Mar 2026; amended complaint filed 27 Mar 2026 |[^28] |
| US state AI | Illinois, Colorado, NYC, California | Illinois HB 3773 effective 1 Jan 2026; Colorado replacement law from 1 Jan 2027, enforcement stayed; NYC LL144 has had no public enforcement; California rules since 1 Oct 2025 |[^29] |
| EU AI | AI Act and Omnibus | Employment high-risk duties moved from 2 Aug 2026 to 2 Dec 2027; Omnibus in force 27 Jul 2026 |[^30] |
| EU pay | Pay Transparency Directive | Deadline 7 Jun 2026; only Slovakia, Malta and Italy met it, per one law firm count |[^31] |
| Payments India | UPI MDR, RBI PA Directions | 0.4 percent MDR on merchant payments above Rs 2,000; zero up to Rs 2,000; PA Master Direction dated 15 Sep 2025 |[^32][^33] |
| Payments US | Card settlement | Interchange cut 10 bps for five years, preliminary approval about 10 Jun 2026, final approval pending |[^34] |

State paid-leave programmes and PCI DSS version dates also bind US payroll and payment vendors, but this guide has not confirmed current dates for them. <span class="badge unconfirmed">Unconfirmed</span> Life sciences adds health and personal-data law for Veeva: US HIPAA, EU GDPR and India's DPDP all apply to patient and professional data held in its clouds, and the exact duties differ by customer role. <span class="badge unconfirmed">Unconfirmed</span>

For a PM, three rules set the roadmap: payroll rule changes are a release train that cannot slip, AI hiring rules demand audit logs and human review in recruiting agents, and payments rules decide whether a payments attach is worth building at all.

### The rules, step by step {ref}

**Each live or pending rule below changes who gains and who loses, so a feature answer should name the rule it depends on.**

#### India Labour Codes

- **What it says.** Wages are redefined so that excluded allowances above half of total remuneration are added back to wages.[^35] Fixed-term staff become gratuity eligible after one year of the contract.[^35]
- **Who gains.** Payroll vendors with a rules engine and migration tooling, and workers, whose gratuity and PF base rises.
- **Who loses.** Employers with low basic pay structures, and small HR tools that cannot restructure CTC templates.
- **Status.** Substantive law from 21 Nov 2025, central rules notified 8 May 2026, state rules pending.[^23]
- **Product impact.** Salary-structure simulators, retroactive arrears calculations and a template engine per state.

#### Gig and platform worker social security

- **What it says.** Aggregators contribute about 1 to 2 percent of annual turnover, capped at 5 percent of payouts to workers; workers aged 16 and above register and get an Aadhaar-linked UAN.[^36]
- **Who gains.** Workers, and registries or benefit-ledger vendors. **Who loses.** Platform margins at Swiggy, Zomato, Uber and Urban Company.
- **Status.** Reported 21 Nov 2025; contribution mechanics and state rules need checking. <span class="badge unconfirmed">Unconfirmed</span>
- **Product impact.** Gig-worker onboarding, UAN capture and payout-linked contribution ledgers, relevant to Darwinbox's gig-platform questions.

#### EPF Scheme 2026

- **What it says.** Rates stay 12 percent each; mandatory contributions stay on wages up to Rs 15,000, voluntary above; withdrawal categories drop to three with a 25 percent minimum balance.[^24]
- **Who gains.** Employees seeking simpler withdrawals; payroll tools with ECR automation. **Who loses.** Employers hoping to cap contributions on higher wages, now optional.
- **Status.** Notified 29 Jun 2026; late return penalty Rs 500 a day up to admin charges.[^24]
- **Product impact.** UAN, Aadhaar and PAN checks at onboarding; filing within 15 days of month-end.

#### Income-tax Act 2025

- **What it says.** Replaces the 1961 Act from 1 Apr 2026; TDS on salary moves to Section 392; Form 130 replaces Form 16, Form 138 replaces 24Q, Form 124 replaces 12BB.[^25]
- **Who gains.** Payroll software that updates fast. **Who loses.** Spreadsheet payroll and slow-updating vendors.
- **Status.** Live; Form 130 due to employees by 15 June.[^25]
- **Product impact.** New declaration flow (Form 122 captures regime choice), HRA rule change for four more metros, rent above Rs 1 lakh with landlord PAN.

#### DPDP Rules and employee data

- **What it says.** Consent and notice, breach reports to individuals and the Board, and a detailed report within 72 hours; no GDPR-style legitimate interests basis.[^26]
- **Who gains.** Consent managers and privacy tooling. **Who loses.** HR tools that keep data indefinitely. Penalty ceilings reach Rs 250 crore for weak security safeguards.[^26]
- **Status.** Main duties about 13 May 2027; no penalty can be imposed before then. The source is a vendor blog, so verify against the Gazette. <span class="badge unconfirmed">Unconfirmed</span>
- **Product impact.** Retention clocks, erasure on exit, processor deletion and breach runbooks.

#### GST e-invoicing and e-way bills

- **What it says.** B2B invoices above the Rs 5 crore turnover line need an IRN; from Rs 10 crore turnover, upload within 30 days.[^27]
- **Who gains.** Billing apps with IRP integration (Vyapar, Tally, Zoho Books). **Who loses.** Paper-based small traders who cross the line.
- **Status.** In force. **Product impact.** Built-in IRN generation and e-way bill pairing drive paid upgrades for MSME apps.

#### UPI MDR and payment aggregator rules

- **What it says.** MDR of 0.4 percent on merchant payments above Rs 2,000, capped at Rs 300; zero up to Rs 2,000 and for small merchants below Rs 1 lakh a month on QR.[^32]
- **Who gains.** Banks, PSPs and larger merchants' acquirers. **Who loses.** Mid-size merchants and anyone who priced on free UPI.
- **Status.** Notified 14 Sep 2026, NPCI circular 15 Sep; effective date reported as 15 Oct, to confirm. <span class="badge unconfirmed">Unconfirmed</span> RBI's PA Master Direction (15 Sep 2025) sets net worth of Rs 15 crore at application and Rs 25 crore by year three.[^33]
- **Product impact.** First credible payments revenue for Petpooja, Vyapar and Razorpay POS style attach, if the MDR split reaches them.

#### Mobley v. Workday

- **What it says.** A nationwide collective on age discrimination in applicant screening; on 6 Mar 2026 the court held applicants can bring disparate-impact claims under the ADEA.[^28]
- **Who gains.** Plaintiffs and audit tooling vendors. **Who loses.** Vendors whose screening models cannot be explained.
- **Status.** Pending; no later ruling found after 30 Mar 2026.[^28]
- **Product impact.** Bias audits, candidate-level explanations, employment-gap fields reviewed, human sign-off on rejections.

#### US state and city AI hiring laws

- **What it says.** Illinois bars discriminatory AI in employment and requires notice, effective 1 Jan 2026; NYC LL144 has been in effect since 2023 with penalties of $500 to $1,500; California's rules extend liability to agents and require four-year records.[^29]
- **Who gains.** Compliance vendors. **Who loses.** Multi-state recruiters, who face a patchwork.
- **Status.** Colorado's replacement runs from 1 Jan 2027 with enforcement stayed in a court case; federal preemption is only an executive order so far.[^29]
- **Product impact.** Jurisdiction-aware notices, audit log exports, a switch to turn off automated scoring per state.

#### EU AI Act employment systems and the Omnibus

- **What it says.** Hiring and worker-management AI is high-risk; the Omnibus moved those duties to 2 Dec 2027.[^30] It also allows special-category data for bias detection under safeguards.[^37]
- **Who gains.** Vendors with 16 more months. **Who loses.** Firms that built to the August 2026 date.
- **Status.** In force 27 Jul 2026; Article 50 transparency from 2 Aug 2026.[^30]
- **Product impact.** Risk files, human oversight screens and a registration step for recruiting agents.

#### EU Pay Transparency Directive

- **What it says.** Employers run equal pay assessments, publish gender pay gap reports and give workers pay information.[^31]
- **Who gains.** Compensation-benchmarking tools. **Who loses.** Employers with unstructured job grades.
- **Status.** Deadline 7 Jun 2026; three states had enacted full laws by 8 Jun 2026, Denmark and the Netherlands signalled 2027, Germany had no draft.[^31]
- **Product impact.** Job architecture, pay-band publishing in job posts and gap dashboards per country.

#### US card settlement and PCI

- **What it says.** A proposed settlement cuts interchange 10 bps for five years, ends all-or-nothing card acceptance and widens surcharging.[^34]
- **Who gains.** Merchants, modestly, and processors that pass through savings. **Who loses.** Issuers, and Toast-style platforms if pass-through margins compress.
- **Status.** Preliminary approval about 10 Jun 2026; objectors say it offers little relief, and implementation could slip to 2029.[^34]
- **Product impact.** Card-category routing and surcharge settings in POS; PCI scope reduction stays a standing requirement. <span class="badge unconfirmed">Unconfirmed</span>

### Path of a payroll month for one employee

**Payroll is a chain of six hand-offs and the employee only sees the last one, so every upstream error arrives as "the app got my salary wrong".**

```diagram
type: flow
title: Path of a payroll month for one employee in India
steps:
  - Hire and set up | HR records the joiner with PAN, bank account and UAN and fixes a salary structure that says which components count as wages.
  - Lock the month's inputs | Attendance, leave, overtime, joiners, leavers and reimbursements are frozen at a cut-off date.
  - Compute gross to net | The engine applies PF, ESI where eligible, state professional tax and TDS on projected annual tax, in a fixed order.
  - Approve and pay | The payroll admin and finance review changes against last month, the bank file goes out, and the payslip is issued.
  - Deposit statutory dues | TDS goes in by the 7th and PF with its ECR return by the 15th of the next month.
  - File returns and certificates | Quarterly TDS returns and the annual salary certificate close the year, and any correction reopens an old month.
```

The rules behind the steps changed this year. The four Labour Codes came into force on 21 Nov 2025 and the central rules followed on 8 May 2026.[^38] PF is 12 percent each for employee and employer against a Rs 15,000 monthly wage ceiling, reaffirmed on 29 May 2026.[^38] ESI is 3.25 percent employer and 0.75 percent employee and applies to firms of 10 or more people, varying by state.[^39] From 1 Apr 2026, TDS on salary sits under section 392 of the Income-tax Act 2025 (it was section 192), Form 130 replaces Form 16 and Form 138 replaces Form 24Q.[^25] Deposit dates did not move: TDS by the 7th, PF by the 15th, Form 130 to employees by 15 June.[^25][^39]

For a PM at RazorpayX Payroll, Keka or Darwinbox the product is not the arithmetic. It is keeping this chain correct while the rules shift under it, and showing the employee and the admin why a number moved. A payroll product earns trust by being boring in step 3 and explicit in steps 4 to 6.

**The three places it breaks.**
- *Rule change meets an old salary structure.* The "50 percent rule" is a cap on what you may exclude from wages, not a floor under basic pay. Fixed-term staff now earn gratuity after one year, and whether back-to-back contract renewals add up is not settled in the ministry's FAQs. How the new wage definition interacts with the PF ceiling is also unresolved.[^38] The product need is effective-dated rule versions and a what-if report before a month is run.
- *Late or dirty inputs.* Professional tax and ESI vary by state, so a company with staff in five states runs five rule sets.[^39] A joiner entered after the cut-off, or a leaver without full and final settlement, shows up as a supplementary run.
- *Hand-off to a government portal.* PF and tax data leave the product and land in systems the vendor does not control. EPFO has over seven crore subscribers and raised the auto-settlement limit on claims from Rs 1 lakh to Rs 5 lakh, but UPI and ATM withdrawals had no launch date as of June 2026.[^40] In an inference, a mismatched name or UAN in step 1 resurfaces weeks later as a rejected claim, long after the admin has moved on.

### Path of a restaurant order through a POS and payments stack

**A POS vendor earns twice on the same order: a monthly fee for the software and a slice of the card payment, and the second is the bigger prize and the harder one to keep.**

```diagram
type: flow
title: Path of a restaurant order through a Toast-style POS and payments stack
steps:
  - Take the order | A server enters it on a handheld, or the guest uses QR, a kiosk or an online link, with modifiers and course timing.
  - Fire to the kitchen | The order routes to the kitchen display or a station printer, and the ticket clock starts.
  - Take payment | The guest taps or inserts a card at the table, adds a tip, and the terminal sends it to the processor.
  - Authorise and settle | The card network approves and the restaurant is paid out to its bank account, less the processor's fees.
  - Close the shift | Sales, tax, tips and labour hours post to the back office, and tips flow to payroll.
  - Report and finance | Daily sales feed reports and cash-flow checks, and a capital advance, where taken, is repaid out of card sales.
```

Toast's third quarter of 2026 shows the stack at scale: about 189,000 locations, gross payment volume of $61.8 billion up 20 percent, and annualised recurring revenue of $2.503 billion, of which payments is $1.224 billion and subscription $1.279 billion.[^41] Payments is therefore about 49 percent of ARR (calculated). Toast reports a payments take rate of 50 basis points and a total take rate of 104.[^42] Steps 5 and 6 are where the AI features sit: Toast IQ Team (scheduling and staffing) claims 41 percent fewer overtime hours per employee, a vendor figure from the call.[^42] Step 6 carries the risk: Toast booked $35 million of bad debt and credit-related expense in the quarter.[^42]

#### The Petpooja variant

```diagram
type: compare
title: Toast stack versus Petpooja stack at the same table
left: Toast (US, payments owned)
right: Petpooja (India, payments open)
rows:
  - Orders come from the floor, handhelds and online | Orders also arrive from Zomato and Swiggy through integrations
  - Toast processes the card and keeps the spread | Payments are processor-agnostic, so the restaurant picks its gateway
  - Software, hardware and payments bill together | GST billing, inventory and staff management sit in the software fee
  - Capital is repaid from card sales | No lending line named in the sources checked
```

Petpooja serves more than 100,000 clients across India, the UAE and South Africa, and roughly a quarter of online orders on Zomato and Swiggy run through it, per a Sep 2025 funding report.[^43] It raised Rs 137 crore in a Series C led by Dharana Capital, at a post-money value of about Rs 910 crore.[^44] Its FY24 revenue is Rs 77.2 crore in one source and Rs 76 crore in another.[^44][^43] FY25 was not yet filed when the round was reported[^43]; Inc42 later lists FY25 revenue of Rs 102.3 crore.[^112] <span class="badge unconfirmed">Unconfirmed</span>

**The three places it breaks.** First, the order path depends on the aggregator: a menu or price mismatch between Petpooja and Zomato produces a wrong bill, and the restaurant blames the POS. Second, payments leak: where the processor is the restaurant's choice, the POS earns software fees but not the spread that Toast reports at 50 basis points. Third, the credit step: a lender that is repaid from sales is exposed to the restaurant's closure, which is why the Toast bad-debt line matters.

### Feature and product stack {fold}

**Every HR suite sells the same thirteen modules and every vertical vendor sells software plus payments plus credit, so a good answer names the limit of one feature and the question behind it.**

Dates are announcement or report dates. Where the research read no dated source for a vendor, this page says so.

#### HR and payroll features

- **HCM core** (record of the worker, org, jobs and pay). Workday: subscription revenue $2.471 billion, up 13.9 percent, 12-month backlog $9.034 billion, gross retention 97 percent (quarter to 31 Jul 2026).[^2][^45] Darwinbox: 900-plus enterprise customers, nearly 3 million end users, 130 countries, FY24 revenue reported at Rs 392 crore, up 58 percent[^46][^47] <span class="badge unconfirmed">Unconfirmed</span>; the company's FY25 release gives Rs 334 crore for FY24.[^18] Limit: long implementations and data migration. PM question: who owns the worker record when five apps write to it?
- **Payroll.** ADP's FY26 client-funds interest was $1.35 billion and its FY27 guide is $1.54 to $1.56 billion; US pays per control is guided flat to up 1 percent.[^48] Paycom's Q3 2026 revenue was $543.8 million, up 10.2 percent.[^49] Gusto passed $1 billion in trailing revenue in Feb 2026 with over 500,000 customers.[^50] Limit: a payroll error is a legal event. PM question: should a bug in a tax table be a refund, a credit or a call?
- **Time and attendance.** Under the new codes overtime is payable at twice the normal rate beyond eight hours a day or 48 a week, with a caveat on how the daily trigger applies to shift workers.[^38] Limit: biometric and geo-fenced attendance for blue-collar staff is dirty data. PM question: who corrects a missed punch, the worker, the supervisor or the system?
- **Recruiting and ATS.** Workday agreed to buy Paradox on 21 Aug 2025; Chipotle said it cut time-to-hire from 12 days to 4 using the Olivia assistant (a customer claim in the vendor's release).[^51] Limit: screening models carry bias risk, see the Mobley case below. PM question: what is the human override on an AI rejection?
- **Onboarding.** EPFO lets members activate a UAN with facial authentication through the UMANG app.[^40] Limit: Aadhaar, PAN and bank name mismatches stall the joiner. PM question: can onboarding finish before day one?
- **Performance.** Lattice, Culture Amp and the suites all sell reviews and goals. The research read no dated 2026 source for a number here <span class="badge unconfirmed">Unconfirmed</span>. PM question: does an AI-written review make the process better or only faster?
- **Learning.** Workday's Sana: monthly active users up almost 190 percent year on year and 78 percent of published courses created with AI (Q2 FY27 call).[^45] Limit: course completion is not skill. PM question: what is the metric after completion?
- **Engagement and surveys.** No dated 2026 number read <span class="badge unconfirmed">Unconfirmed</span>. The structural issue is that the app is used by employees who did not choose it. PM question: what pulls an employee in once a month besides payslips?
- **Benefits and wellness.** Rippling and Gusto bundle benefits and PEO; the Rippling PEO is described as the highest-margin line but with co-employment liability.[^3] Limit: insurer and broker dependence. PM question: do you build the benefit or only the front door?
- **EOR and global payroll.** Deel: about $1.5 billion annualised revenue in June 2026 (Sacra estimate), EOR list price $599 per employee a month, contractors $49 a month, valuation $17.3 billion (Oct 2025).[^52] The same page gives 25,000 and 37,000 customers in two places, so quote neither. Rippling's EOR is estimated at $499 to $599, an article estimate.[^3] Limit: local-entity liability. PM question: when does an EOR customer graduate to its own entity and leave?
- **Workforce analytics.** Workday pairs Sana with Workday Data Cloud as the data layer.[^53] PM question: whose definition of attrition wins when HR, finance and the vendor disagree?
- **HR service delivery.** ServiceNow completed its Moveworks deal on 15 Dec 2025; Moveworks has 5.5 million employee users and about 250 customers shared with ServiceNow.[^54] ServiceNow says its own agents resolve 90 percent of its internal IT requests (a vendor claim about its own operations).[^54] PM question: does an HR question belong in the HR system or the chat tool?
- **AI agents.** Workday adds consumption-based Flex Credits on top of per-person licensing; no rates were published in the source checked.[^55] ServiceNow targets $1.7 billion of AI annual contract value in 2026.[^56] SAP says Joule Work makes transformation cases more attractive.[^57] PM question: if one agent does the work of ten seats, what do you charge for?

#### Vertical features

- **POS.** Toast: about 189,000 locations after 8,500 net adds in Q3 2026.[^41] Petpooja: 100,000-plus clients.[^43] PM question: what stops a restaurant from switching POS and keeping its processor?
- **KDS (kitchen display).** The research read no dated number for Toast or Petpooja <span class="badge unconfirmed">Unconfirmed</span>. It matters because the display is where order timing data is born. PM question: does ticket time feed the menu, the staffing or only the manager's report?
- **Online ordering.** About a quarter of online orders on Zomato and Swiggy run through Petpooja.[^43] PM question: if the aggregator pushes its own POS, does the restaurant's tool lose its inbound orders?
- **Capital.** Toast's non-payments fintech (led by Capital) earned $69 million of gross profit in Q3 2026, 11 basis points of GPV, and Toast began buying performance loans onto its balance sheet.[^42] PM question: what loss rate would make Capital a drag?
- **Payroll for restaurants.** Toast IQ Team ties scheduling to payroll; Petpooja lists payroll and staff management.[^42][^44] PM question: do tips and shift swaps break the payroll run?
- **CRM for pharma.** Veeva: more than 180 Vault CRM customers live and 12 top-20 biopharma commitments (quarter to 31 Jul 2026).[^58] Support for Veeva CRM on Salesforce ends in Dec 2029, brought forward from Sept 2030 in March 2026.[^59][^113] PM question: does a rep's call report improve when an agent drafts it?
- **Vault (content, safety, quality).** Veeva Safety passed 100 customers and Quality added over 30 new customers in the quarter; total customers above 1,500.[^58] PM question: is the moat the product or the validated-system paperwork?
- **Construction project management.** Procore: Q3 2026 revenue $402.3 million, up 19 percent, 2,968 customers above $100,000 ARR, gross retention 95 percent.[^60] PM question: who is the user, the site foreman or the finance head?
- **Bookkeeping.** Vyapar: FY25 revenue Rs 69 crore, net loss Rs 63 crore.[^11] OkCredit: FY25 operating revenue Rs 23.3 crore, loss Rs 23.2 crore.[^61] PM question: what will a kirana owner pay for, given the free tier?
- **E-invoicing.** Required for firms with annual turnover above Rs 5 crore; firms at Rs 10 crore and above must report within 30 days of invoice date since 1 Apr 2025; failure carries a penalty of Rs 10,000 or the tax, whichever is higher.[^27] PM question: do you sell compliance as a feature or a reason to switch?
- **Credit.** ONDC reports over six lakh sellers and over 1.2 crore orders a month, with no credit figure in the source checked; the date of the report is unclear <span class="badge unconfirmed">Unconfirmed</span>.[^62] PM question: is cash-flow-based lending on sales data better than a bureau score for a kirana?

### Who the platform serves {fold}

**An HR or vertical platform has a buyer who signs, a user who lives in it and a third party who is affected, and the three rarely want the same thing.**

#### HR platforms

| Segment | Needs | Where it fails |
| --- | --- | --- |
| Enterprise HR (CHRO, HRIS owner) | One record, audit trail, global rules | Long implementation, change fatigue |
| Mid-market | Payroll plus HR in one tool, fast to start | Outgrows the tool, or the tool outgrows its support |
| SMB founder | Pay people and stay compliant | Churn when the founder hires an accountant |
| GCC head | Parent-company policy plus Indian law | Two rule sets in one workflow |
| Gig and blue-collar workers | Fast onboarding, same-day pay, simple language | Feature-phone and low-literacy gaps, attendance disputes |
| Women in the workforce | Flexible hours, safe commute, maternity rules | Product assumes full-time, desk-based work |
| Managers | Approve leave, hire, review in minutes | Approval queues they ignore |
| Employees as end users | Payslip, leave, tax proof, a clear answer | Open the app only at tax-proof time |
| Freshers and seniors | Guided first-job set-up; clear exit and pension steps | Jargon, UAN and PAN mismatches |

**Gig and blue-collar workers.** The Code on Social Security brings platform workers into social security. Aggregators contribute 1 to 2 percent of annual turnover, capped at 5 percent of payments to gig workers, a worker needs 90 days with one aggregator or 120 across several, and aggregators had to upload existing workers to the Shram Suvidha portal by 21 Jun 2026, but the operative rate and start date still await notification.[^63] That creates a new product job: a registry, a contribution ledger and a worker-facing benefits view. Darwinbox's reported gig-platform design question (BTC Handbook 2026 pp.74, 76, 104[^64]) sits exactly here.[^1]

**Women in the workforce.** In Sep 2026 the all-India female labour force participation rate (15 and above) was 34.6 percent, urban 25.9 percent, against 55.5 percent for all persons.[^65] Product implication: returnee programmes, flexible shifts and maternity-benefit tracking are not niche, they are the part of the market that is least served.

**GCCs.** The numbers live in the [data and AI](#i13-data-analytics-enterprise-ai) brief, and are not repeated here. The HR point is that a global capability centre runs a global HCM (Workday, SAP, Oracle) for policy and a local payroll for Indian law, so the integration between the two is the product.

**Kids and teens: out of scope.** HR and vertical-business platforms serve employers and adults. Minors enter only as apprentices or interns, and the product risk is the same as in the [data and AI](#i13-data-analytics-enterprise-ai) brief: Indian data law requires verifiable parental consent for a child's data, so a vendor should not design features for under-18 workers without legal advice <span class="badge unconfirmed">Unconfirmed</span>.

#### Vertical platforms

| Segment | Needs | Where it fails |
| --- | --- | --- |
| Restaurant owners | Faster tables, fewer errors, cash flow | Hardware and fee lock-in, aggregator dependence |
| Servers and kitchen staff | Quick order entry, fair tips, stable shifts | Slow screens in peak hours, tip disputes |
| Pharma reps and medical affairs | Short call notes, compliant content | Systems built for compliance, not for the rep |
| Construction contractors | Drawings, RFIs, payment status | Field staff on poor connectivity |
| Kirana owners | Simple khata, GST billing, credit | Free substitutes, low willingness to pay |
| Accountants and CAs | Bulk filing, e-invoice integration | Re-keying data from the owner's phone |

**Kirana owners and accountants.** Vyapar spent Rs 141 crore against Rs 69 crore of revenue in FY25, about Rs 2.04 per rupee earned (calculated), and its cash fell 93 percent to Rs 6 crore.[^11] Khatabook reported Rs 102.7 crore of revenue in FY24 (headline read only).[^66] <span class="badge unconfirmed">Unconfirmed</span> The accountant is the quiet buyer: e-invoicing and the 30-day reporting rule make the CA a channel, not only a user.

### Demand and supply dynamics, unit economics {fold}

**HR software earns per employee and per payroll rupee, vertical software earns per payment, and both now face a question about what they charge for when AI does the work.**

<figure class="chart"><figcaption><b>Latest-quarter revenue growth, selected HR and vertical vendors</b> <em>percent, year on year</em><span class="cs"> Year-on-year growth in each vendor's latest reported quarter. Metrics differ by vendor, so compare direction, not rank. Paycom revenue 3Q26.[^49] Toast ARR 3Q26.[^41] ServiceNow subscription 3Q26 and Procore revenue 3Q26.[^56][^60] SAP cloud 3Q26 and Veeva total revenue 2Q FY27.[^57][^58] Workday subscription 2Q FY27.[^2]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Latest-quarter revenue growth, selected HR and vertical vendors (percent, year on year)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">7.5</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">15.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">22.5</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">30.0</text><text class="ax" x="146" y="38.4" text-anchor="end">SAP cloud revenue</text><rect class="bar s1" x="152" y="22.9" width="422.9" height="21.5"/><text class="vl" x="578.9" y="37.4">26.0</text><text class="ax" x="146" y="71.3" text-anchor="end">Toast ARR</text><rect class="bar s1" x="152" y="55.8" width="390.4" height="21.5"/><text class="vl" x="546.4" y="70.3">24.0</text><text class="ax" x="146" y="104.1" text-anchor="end">ServiceNow subscription</text><rect class="bar s1" x="152" y="88.6" width="341.6" height="21.5"/><text class="vl" x="497.6" y="103.1">21.0</text><text class="ax" x="146" y="137.0" text-anchor="end">Procore revenue</text><rect class="bar s1" x="152" y="121.5" width="309.1" height="21.5"/><text class="vl" x="465.1" y="136.0">19.0</text><text class="ax" x="146" y="169.9" text-anchor="end">Veeva total revenue</text><rect class="bar s1" x="152" y="154.4" width="292.8" height="21.5"/><text class="vl" x="448.8" y="168.9">18.0</text><text class="ax" x="146" y="202.7" text-anchor="end">Workday subscription</text><rect class="bar s1" x="152" y="187.2" width="226.1" height="21.5"/><text class="vl" x="382.1" y="201.7">13.9</text><text class="ax" x="146" y="235.6" text-anchor="end">Paycom revenue</text><rect class="bar s1" x="152" y="220.1" width="165.9" height="21.5"/><text class="vl" x="321.9" y="234.6">10.2</text></svg><div class="cn">The slowest growers (Paycom, Workday) are the ones priced per employee on payroll or headcount. That is a pattern, not proof of cause.</div></figure>

#### HCM suite economics

Workday is the cleanest read of an enterprise suite. In the quarter to 31 Jul 2026, subscription revenue was $2.471 billion, up 13.9 percent, gross retention 97 percent, and net expansion from existing customers delivered about 60 percent of subscription growth.[^2][^45] Management's FY28 growth target is about 11 percent, in line with its second-half FY27 rate.[^45] Retention and expansion are strong; new-logo growth carries the remaining 40 percent (calculated).

<figure class="chart"><figcaption><b>Retention disclosed by HR and vertical vendors</b> <em>percent</em><span class="cs"> Workday gross revenue retention Q2 FY27 (quarter to 31 Jul 2026); Procore gross revenue retention Q3 2026; ADP Employer Services client revenue retention FY26 (year to 30 Jun 2026). Three different definitions, so read each as a floor on how sticky the product is, not a like-for-like ranking.[^45][^60][^48]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Retention disclosed by HR and vertical vendors (percent)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">25.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">50.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">75.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">100.0</text><text class="ax" x="146" y="60.3" text-anchor="end">Workday gross retention</text><rect class="bar s1" x="152" y="29.5" width="473.4" height="52.2"/><text class="vl" x="629.4" y="59.3">97.0</text><text class="ax" x="146" y="137.0" text-anchor="end">Procore gross retention</text><rect class="bar s1" x="152" y="106.2" width="463.6" height="52.2"/><text class="vl" x="619.6" y="136.0">95.0</text><text class="ax" x="146" y="213.7" text-anchor="end">ADP Employer Services retention</text><rect class="bar s1" x="152" y="182.8" width="449.4" height="52.2"/><text class="vl" x="605.4" y="212.7">92.1</text></svg><div class="cn">ADP guides FY27 retention down 10 to 30 basis points from 92.1 percent.</div></figure>

**Seat compression.** Workday's revenue depends on per-employee licences. In Nov 2025 its CEO said the company focuses "not on just seats, but actually revenue per seat".[^67] The pressure shows elsewhere: ADP guides US pays per control flat to up 1 percent for FY27, and Employer Services retention down 10 to 30 basis points from 92.1 percent.[^48] Paycom's revenue is growing 10.2 percent.[^49] The hedge is consumption pricing: Workday's Flex Credits sit on top of per-person licences.[^55] A search turned up no sourced figure for what share of Workday revenue is now consumption-based.

**Float economics.** ADP earned $1.35 billion of client-funds interest in FY26 at an average yield of 3.4 percent, which implies an average balance near $39.7 billion (calculated).[^48] A one-point yield move is therefore worth about $0.4 billion a year (calculated), against FY27 revenue growth guided at 5 to 6 percent. The business has two engines, fees and float, and the second depends on interest rates, not on product.

**Attach and expansion.** Neither CAC nor payback is disclosed by Workday, ADP, Paycom or Gusto in the sources checked, so this page gives none. Rippling's per-employee prices are third-party estimates: about $35 a month base, about $8 a month for payroll, and a 100-person HR plus payroll bill of roughly $4,000 a month in one article's example, though the same article elsewhere says "a few thousand".[^3] Treat as order of magnitude. Rippling's ARR is estimated at over $1 billion in Mar 2026 and customers at 30,000-plus in Aug 2026.[^3]

#### Payments take rate economics

<figure class="chart"><figcaption><b>Toast take rate by line, Q3 2026</b> <em>basis points of GPV</em><span class="cs"> Basis points of gross payment volume, quarter ended 30 Sep 2026, as summarised from the earnings call (automated transcript, so check against the filing).[^42] GPV of $61.8 billion is in the release.[^41]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Toast take rate by line, Q3 2026 (basis points of GPV)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">38</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">75</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">112</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">150</text><text class="ax" x="146" y="50.8" text-anchor="end">Payments take rate</text><rect class="bar s1" x="152" y="26.6" width="162.7" height="38.8"/><text class="vl" x="318.7" y="49.8">50</text><text class="ax" x="146" y="108.2" text-anchor="end">Non-payments fintech (mostly Capital)</text><rect class="bar s1" x="152" y="84.1" width="35.8" height="38.8"/><text class="vl" x="191.8" y="107.2">11</text><text class="ax" x="146" y="165.8" text-anchor="end">Fintech net take rate</text><rect class="bar s1" x="152" y="141.6" width="198.5" height="38.8"/><text class="vl" x="354.5" y="164.8">61</text><text class="ax" x="146" y="223.2" text-anchor="end">Total take rate</text><rect class="bar s1" x="152" y="199.1" width="338.3" height="38.8"/><text class="vl" x="494.3" y="222.2">104</text></svg><div class="cn">Fintech net is payments plus non-payments (50 + 11 = 61, calculated). Total take rate also includes subscription gross profit.</div></figure>

Toast's gross fintech revenue was $1,619 million on $61.8 billion of GPV, a gross take of 2.62 percent, while its fintech gross profit was $380 million, about 0.61 percent (calculated).[^41] The gap is the card network and bank cost that passes through. Per location, GPV is about $327,000 a quarter (calculated here: $61.8 billion over 189,000 locations), which at 61 basis points of net fintech take is about $2,000 a quarter, plus about $1,300 of subscription gross profit (calculated from $250 million over 189,000). Management targets new TAM payback of 20 months or less.[^42] Toast also faces an FTC suit on how negotiated B2B contracts are cancelled.[^42]

**India is a different equation.** UPI handled 241.62 billion transactions worth nearly Rs 314 lakh crore in FY26, and the merchant discount rate was zero from Jan 2020 through that year; an Aug 2026 report said the Centre was discussing MDR for large merchants, and reports dated 15 Sep 2026 say a 0.4 percent MDR on merchant payments above Rs 2,000 (capped at Rs 300, QR merchants up to Rs 1 lakh a month exempt) applies from 15 Oct 2026 <span class="badge unconfirmed">Unconfirmed</span>.[^68][^69] The government's incentive is Rs 2,000 crore in FY27 against Rs 2,196 crore in FY26, and the Payments Council of India says the industry needs about Rs 10,000 crore a year.[^68] So an Indian POS vendor could not copy Toast's 50 basis points on UPI until now, and whether any of the new fee reaches a software vendor is unconfirmed. It has to earn from software, cards and credit, which is why Vyapar and Khatabook struggled and why Petpooja sells processor-agnostic software.

**Vertical retention.** Procore's gross retention was 95 percent in Q3 2026 and revenue growth included 2 points from the DroneDeploy acquisition.[^60] Veeva's total revenue grew 18 percent with subscription up 16 percent.[^58] Both show vertical software holding customers, which is the case for vertical over horizontal, but note that retention is a floor on quality and not proof of expansion.

**Implementation and churn by segment.** A search turned up no sourced implementation-cost figure. As an assumption, an enterprise HCM rollout costs a multiple of first-year licence fees and takes quarters, and a small-business payroll tool goes live in days. SMB churn is the lever: ADP's 92.1 percent retention is the nearest sourced number for a mixed small and mid-market base.[^48]

**Say it in one breath.** HR suites earn on employees and payroll, and AI threatens the headcount base. Vertical vendors earn on payments and credit, and Indian zero-MDR (until the Oct 2026 change) forced them to find another engine.

### Technology and infrastructure stack {ref}

**An HR or vertical platform is a system of record with rules attached, so the hard parts are effective-dating, permissions and the connectors to government and payment systems.**

**HCM data model.** The core objects are the worker, position, job, organisation, location, compensation and time, each effective-dated so a change can be dated and a past month recomputed. This is a general description from domain knowledge, not from a vendor source. Product consequence: retroactive changes (a raise back-dated two months) are the normal case, not the edge case.

**Payroll engines and rules.** An engine calculates in a fixed order: gross components, statutory deductions, tax, net. Rules are data (rates, ceilings, state tables) with effective dates, so a rule change is a configuration release and not a code release. India's rules changed on 21 Nov 2025 (codes), 8 May 2026 (central rules) and 1 Apr 2026 (tax Act), so the vendor needs three release trains.[^38][^25]

**Integrations and APIs.** Payroll connects outward to banks (payout files), to EPFO and the tax department (returns), and inward to attendance and ERP. Embedded payroll is a product line: Gusto and others sell payroll as an API to other software. The research read no dated 2026 number for it <span class="badge unconfirmed">Unconfirmed</span>.

**Identity and SSO.** Enterprise HR tools sit behind single sign-on and SCIM provisioning so a leaver loses access in minutes. The same record drives Moveworks and ServiceNow-style agents, which act on behalf of an employee and so need the employee's permissions, not a shared key.[^54]

**POS hardware and payment orchestration.** A restaurant stack has handhelds, terminals, printers and kitchen displays. Toast's hardware and professional services gross profit was minus $85 million in Q3 2026, so hardware is a subsidy to win locations.[^41] Orchestration means routing a card to one or several processors; Petpooja's processor-agnostic design is the open version.[^44]

**Veeva Vault and data model.** Vault CRM uses `__v` standard fields and `__c` custom fields, Vault objects instead of Salesforce settings, security groups with object and field permissions, and Java SDK extensions instead of Apex and Visualforce.[^59] The practical point for a PM: a customer cannot port Salesforce customisations, so a migration is a re-build, and that is why only some biopharmas have moved. Veeva's Vault CRM went live at 180-plus customers.[^58]

**ONDC, UPI and GSTN APIs.** The India public rails are open protocols: UPI for payments, GSTN's invoice registration portal for e-invoicing (an invoice gets an IRN and is rejected if dated more than 30 days back for firms of Rs 10 crore and above), and ONDC for open commerce.[^27][^62] A vertical app that integrates these wins the compliance moment, but the rails are public, so they are not a moat.

**AI and agent layer.** Agents read the record and act through APIs: Workday agents plus acquired ones from Paradox, HiredScore and Evisort, per the Q2 call.[^45] Hiring agents sit under law: in Mobley v. Workday the court held on 6 Mar 2026 that applicants can bring disparate-impact age claims, and a nationwide collective had been preliminarily certified in 2025.[^70] The EU AI Act's high-risk employment rules moved from 2 Aug 2026 to 2 Dec 2027 under the Omnibus, in force 27 Jul 2026.[^30]

**Security and data residency.** Employee data is sensitive personal data: salaries, bank accounts, health and disciplinary records. Indian vendors keep it in Indian regions; global suites offer in-country hosting on request. India's DPDP rules treat the employer as a fiduciary and set consent and breach duties, with the core duties phased in to 2027 <span class="badge unconfirmed">Unconfirmed</span>. For an agent, the hard rule is that it may read only what its user may read.

### The last 24 months

**Three forces shaped the last two years: HR and workflow suites bought AI front doors, AI pressure showed up in layoffs and in seat-based pricing, and Indian payroll rules changed under every HR product sold in India.** Newest first. Each item says which company it touches.

- **13 Nov 2026, India DPDP consent-manager rule starts.** Rule 4 begins one year after the 13 Nov 2025 notification; the main duties (notice, consent, breach reporting, children's data) start 13 May 2027.[^72] Affects Razorpay (RazorpayX Payroll holds employee salary and bank data), Darwinbox, Keka and every Indian employer system. Employee data becomes a consent and breach product requirement.
- **3 Nov 2026, Toast Q3.** ARR $2.50B, up 24%; 189,000 locations after about 8,500 net adds; GPV $61.8B, up 20%; full-year guidance raised for the third time in the year (secondary summary).[^73] Payments are 49% of ARR (calculated), the template Razorpay POS, PhonePe for Business and Petpooja chase.
- **28 Oct 2026, ServiceNow Q3.** Subscription revenue $3,988M, up 21%; cRPO $13.65B, up 20.5%; 680 customers above $5M ACV.[^74] The $7.75B Armis deal is reported as closed early (Q1 2026 call)[^75] <span class="badge unconfirmed">Unconfirmed</span>. Moveworks closed 15 Dec 2025 at roughly $2.8B to $2.85B.[^76] Affects Microsoft: Moveworks plus ServiceNow is the main rival to Copilot as the employee front door.
- **21 Oct 2026, SAP Q3.** Cloud revenue EUR 6.67B, up 26%; current cloud backlog EUR 24.1B, up 28%; SAP announced a deal for TechWolf (AI work intelligence) and showed Joule Work.[^57] The release does not mention SuccessFactors, so HCM is not where SAP is selling the story. Affects Microsoft Dynamics 365 and Google Cloud as the ERP channel.
- **13 Oct 2026, Workday Rising.** Sana became the Workday home screen; Agent Harness, Data Cloud and custom agents are available; Payroll, Accounting and Deployment autopilots reach early adopters in early 2027. Agents sell on Flex Credits (1 credit to retrieve information, 5 to complete a task) with no published dollar price.[^77] Sana self-service now runs inside Microsoft Copilot, Teams, Gemini Enterprise and Slack, so it affects both Microsoft and Google.
- **29 Sep 2026, Workday cuts about 500 jobs** (about 2.5% of 20,896 staff at 31 Jul), mostly Product and Technology, and does not tie them to AI.[^78] It follows the Feb 2025 cut of about 1,750 (8.5%).[^79]
- **16 Sep 2026, Darwinbox adds Ontario Teachers' money.** A second investment from Teachers' (about $40M by deal reporting, not disclosed by the company <span class="badge unconfirmed">Unconfirmed</span>), after a first $40M in Aug 2025 and the $140M KKR and Partners Group round of Mar 2025 at over $1B; 1,400 customers, about 4.5M employees; Cortex AI-native HCM launched in Aug.[^80][^81]
- **27 Aug 2026, Workday FQ2 FY27.** Subscription revenue $2.471B, up 14%; 12-month backlog $9.03B, up 14.2%; gross retention 97%; FY28 subscription growth targeted near 11%, a slowdown.[^45][^2]
- **26 Aug 2026, Veeva FQ2 FY27.** Revenue $928.0M, up 18%; more than 180 Vault CRM customers live, twelve of the top 20 biopharmas committed; Veeva AI agents expanded.[^58]
- **10 Aug 2026, Keka plans 100 AI engineers** and a Bengaluru hub, and says ARR is on track for 10 times its 2022 Series A level. No new round announced.[^82]
- **10 Sep 2026, Oracle FQ1 FY27.** Revenue $19.3B, up 30%, but Cloud Applications only $4.2B, up 10%; RPO $664B.[^83] The growth is infrastructure, not HR or ERP apps.
- **22 Jun 2026, Mobley v. Workday.** The court largely denied the motion to dismiss: California claims and a disability claim proceed to discovery; an Asian American claim was dismissed.[^84] The age collective was approved in May 2025.[^85]
- **7 May 2026, EU provisional deal** moves employment AI high-risk rules from Aug 2026 to Dec 2027; formal adoption not confirmed here.[^86] <span class="badge unconfirmed">Unconfirmed</span>
- **20 Mar 2026, Rippling v. Deel.** An Irish court removed three Deel executives as defendants; the claims against Deel Inc stay.[^87]
- **9 Feb 2026, Workday CEO change.** Carl Eschenbach left; co-founder Aneel Bhusri returned, saying AI is a bigger transformation than SaaS.[^88]
- **Jan 2026, Eightfold class action** alleges it scored applicants as an unlicensed consumer reporting agency.[^85] It reaches every AI sourcing tool, including LinkedIn Talent.
- **21 Nov 2025, Labour Codes in force.** Allowances are capped at 50% of pay, gratuity for fixed-term staff drops to one year, aggregators fund gig social security.[^89] Affects RazorpayX Payroll, Darwinbox, Keka, greytHR.
- **15 Dec 2025 and 4 Nov 2025, Moveworks and Sana close.**[^90] Paradox closed 1 Oct 2025 (frontline hiring agent).[^91]
- **18 Aug 2025, Veeva and IQVIA settle** all claims from 2017 and announce a partnership.[^92]
- **Oct 2025, Vyapar and OkCredit FY25.** Vyapar revenue Rs 69 crore, loss Rs 63 crore, cash down 93% to Rs 6 crore.[^11] OkCredit revenue Rs 23.3 crore, loss Rs 23.2 crore.[^61] Affects PhonePe, Paytm, Razorpay: the ledger apps still do not convert users into a paying base.

<figure class="chart"><figcaption><b>Latest-quarter growth, HR and vertical software leaders</b> <em>percent year on year</em><span class="cs"> Year-on-year growth in the latest reported quarter, percent. Workday subscription revenue FQ2 FY27 (quarter to 31 Jul 2026), ServiceNow subscription Q3 2026, SAP cloud revenue Q3 2026, Oracle Cloud Applications FQ1 FY27 (quarter to 31 Aug 2026), Veeva total revenue FQ2 FY27, Toast ARR Q3 2026. Different metrics, so compare direction, not level. As of 12 Nov 2026.[^2][^74][^57]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Latest-quarter growth, HR and vertical software leaders (percent year on year)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">8</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">15</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">22</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">30</text><text class="ax" x="146" y="41.2" text-anchor="end">SAP cloud</text><rect class="bar s1" x="152" y="23.8" width="422.9" height="25.3"/><text class="vl" x="578.9" y="40.2">26</text><text class="ax" x="146" y="79.5" text-anchor="end">Toast ARR</text><rect class="bar s1" x="152" y="62.1" width="390.4" height="25.3"/><text class="vl" x="546.4" y="78.5">24</text><text class="ax" x="146" y="117.8" text-anchor="end">ServiceNow subs</text><rect class="bar s1" x="152" y="100.4" width="341.6" height="25.3"/><text class="vl" x="497.6" y="116.8">21</text><text class="ax" x="146" y="156.2" text-anchor="end">Veeva total</text><rect class="bar s1" x="152" y="138.8" width="292.8" height="25.3"/><text class="vl" x="448.8" y="155.2">18</text><text class="ax" x="146" y="194.5" text-anchor="end">Workday subs</text><rect class="bar s1" x="152" y="177.1" width="227.7" height="25.3"/><text class="vl" x="383.7" y="193.5">14</text><text class="ax" x="146" y="232.8" text-anchor="end">Oracle Cloud Apps</text><rect class="bar s1" x="152" y="215.4" width="162.7" height="25.3"/><text class="vl" x="318.7" y="231.8">10</text></svg></figure>

Gaps: a search turned up no dated 2026 news for Razorpay Payroll, Khatabook's current accounts (one Inc42 page shows FY25 revenue of Rs 1.4 crore against Rs 113.8 crore, which looks like a data fault)[^93] <span class="badge unconfirmed">Unconfirmed</span>, Zoho People or Petpooja's IPO status. Treat these as gaps.

### India versus global

**India is a compliance-and-SMB market where the payroll rule is the product; the US is a suite-and-payments market where float and attach decide the margin.**

- **Rules write the roadmap.** The 50% wage rule moved a Rs 50,000 CTC example from Rs 15,000 to Rs 25,000 basic, lifting employee PF from Rs 1,800 to Rs 3,000 and cutting take-home by about Rs 1,200.[^89] A US vendor does not meet this on the same day across states.
- **Buyers are GCCs and mid-market.** India has 2,117 GCCs, $98.4B revenue and 2.36M staff (FY26).[^94] A GCC runs its parent's Workday or SAP stack plus a local payroll; Darwinbox and Keka sell the local layer.
- **Local suites are winning at home.** Darwinbox: 1,400 customers, 4.5M employees.[^80] Workday has over 11,000 organisations globally.[^91]
- **Gig and blue-collar are statutory in India.** Aggregators contribute 1 to 2% of turnover, capped at 5% of payouts.[^89] Global HR suites treat gig labour as contractors, outside the system of record.
- **Merchant software earns little from software.** Vyapar earned Rs 69 crore of revenue while employee costs alone were Rs 102 crore, 72% of expenses.[^11] Toast earns 49% of ARR from payments. The gap is the UPI problem: free rails leave no take rate to attach (qualitative; payments rails are the [payments and UPI](#i01-payments-upi) brief).
- **Privacy is the next India rule.** Main DPDP duties start 13 May 2027.[^72]

### Open fights and where moats are real or weak

**Moats are real where the product is the legal record of a person, an order or a drug rep's call, and weak where the product is a screen on top of someone else's data.**

| Fight | Real moat | Weak moat | Evidence |
|---|---|---|---|
| System of record | Payroll, benefits, tax filings, Vault CRM data | Standalone recruiting or engagement apps | Workday gross retention 97%[^45]; twelve top 20 biopharmas on Vault CRM[^58] |
| Payments attach | Toast: payments 49% of ARR (calculated) | Khatabook, Vyapar, OkCredit | Toast ARR $2.50B[^73]; Vyapar loss Rs 63 crore on Rs 69 crore revenue[^11] |
| Agents versus seats | Usage tied to a finished task (Flex Credits) | Per-seat pricing of assistants | Workday targets FY28 growth near 11%[^45]; ServiceNow management says active seats are rising[^95] |
| Suite versus best of breed | SAP cloud ERP suite up 29%[^57] | Point tools sold to HR alone | Workday bought Paradox and Sana to close gaps |
| Data network | Veeva reference data after the IQVIA settlement[^92] | Candidate-scoring models, which carry legal risk | Mobley and Eightfold suits[^85] |

The sharpest tension is agents versus seats: if an agent does the work of five HR staff, a per-employee fee still works for HCM (it counts employees, not HR users), but IT service desks and CRM seats shrink. That is why HCM vendors fear it less than ServiceNow or Salesforce do. Treat this as an inference, not a sourced claim.

### What PMs in this industry worry about

**The worries are wrong pay, wrong decisions, thin adoption and a rival who owns the front door.**

- **Payroll accuracy.** One wrong take-home number is a trust failure; after the Labour Codes every Indian payroll product ran restructured CTCs. A fix must be explainable line by line.
- **Bias liability.** A vendor can be treated as the employer's agent in screening.[^85] PMs need audit logs, human review and opt-outs.
- **Employee-app engagement.** HR is used a few times a month; the front door (Sana, Moveworks, Copilot) is trying to fix that.
- **Implementation drag.** Big suites take months, and services are not profitable: ServiceNow's professional services line lost $39M of gross profit in Q3 2026.[^74]
- **Take-rate backlash.** Merchants notice when a POS vendor holds their processing.
- **Platform dependence.** Restaurant tech lives next to Zomato and Swiggy; a POS that cannot take their orders loses.

### Metrics that matter

**For HR tech the health measure is retention of employees under contract; for vertical SaaS with payments it is processed volume per location.** Anchors: Workday gross retention 97% and 12-month backlog $9.03B[^45]; Toast 189,000 locations and GPV $61.8B, with GPV per location roughly down 1% (the source's own maths)[^73]; SAP current cloud backlog EUR 24.1B[^57].

<figure class="chart"><figcaption><b>Toast ARR split, Q3 2026</b> <em>USD million</em><span class="cs"> Toast annualised recurring revenue by source, USD million, as of the quarter ended 30 Sep 2026 (reported 3 Nov 2026). Payment processing is 49% of the $2.50B total (calculated). Secondary summary of the release.[^73]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Toast ARR split, Q3 2026 (USD million)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">375</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">750</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">1,125</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1,500</text><text class="ax" x="204.5" y="264" text-anchor="middle">Subscription ARR</text><rect class="bar s1" x="97.8" y="51.9" width="212.0" height="196.1"/><text class="vl" x="203.8" y="47.9" text-anchor="middle">1,279</text><text class="ax" x="509.5" y="264" text-anchor="middle">Payment processing ARR</text><rect class="bar s1" x="402.8" y="60.3" width="212.0" height="187.7"/><text class="vl" x="508.8" y="56.3" text-anchor="middle">1,224</text></svg></figure>

```diagram
type: tree
title: Driver tree for an HR tech suite
tree: |
  Net revenue retention of subscription
    Employees on platform
      New customers and headcount at existing customers
      Churn from layoffs and mergers
    Modules per customer
      Payroll attach rate
      Benefits, learning, hiring attach
    Price per employee per month
      Tier mix
      AI credits consumed
    Guardrails
      Payroll error rate per 1,000 payslips
      Days to go live
      Bias and audit complaints
```

```diagram
type: tree
title: Driver tree for vertical SaaS with payments
tree: |
  Gross profit per location
    Software ARPU
      Modules adopted per location
      Price per location
    Payments gross profit
      Gross payment volume per location
      Share of volume processed in-house (attach)
      Net take rate
    Capital and other fintech
      Loans per location
      Loss rate
    Guardrails
      Location churn
      Uptime during peak hours
      Complaints about fees or holds
```

### Strategic questions the industry faces

1. Workday bought Paradox and Sana. Does it become a platform or does it become a collection of acquired tools (strategy)?
2. How should Workday price AI agents when its own seat growth is slowing (pricing)?
3. Design a hiring and pay product for India's blue-collar and gig workers (design)?
4. Employees complain take-home fell after a payroll update in November 2025. What happened (RCA)?
5. Khatabook and Vyapar have millions of users but weak revenue. How do you monetise them (GTM)?
6. A court says an AI screening vendor can be treated as the employer's agent. What does the product team change (strategy)?
7. What is the north-star metric for an AI HR assistant at Keka or Darwinbox (metrics)?
8. Veeva's CRM left Salesforce. Is Vault CRM a real moat, and what does Salesforce do (strategy)?

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. Workday as platform or collection of acquired tools (strategy).**
- *Way in.* The test is whether the buys are integrated into one record and one front door. Stance: platform, if Sana is the single entry and Paradox writes straight into the HCM record.
- *Breaks down with.* Integration depth: shared identity, shared data, shared billing. Retention is the proof that customers stay.

**Q2. Pricing AI agents as seats slow (pricing).**
- *Way in.* Value, cost, rival, test. Stance: price the finished task, with a guard against bill shock.
- *Breaks down with.* Price per completed task against the cost of a human doing it.

**Q3. Hiring and pay product for blue-collar and gig workers in India (design).**
- *Way in.* The user is a worker with a phone, no email, and irregular pay. Stance: one phone-number identity that carries ID, attendance, pay and social-security proof.
- *Breaks down with.* Jobs to be done: find work, get paid, prove history.

**Q4. Take-home fell after payroll update (RCA).**
- *Way in.* Rule out error, then explain the rule. Stance: most cases are the 50% rule, not a bug.
- *Breaks down with.* Net pay = gross minus PF minus tax minus other deductions; trace each line.

**Q5. Monetising Khatabook and Vyapar (GTM).**
- *Way in.* Their users are shops, not payers. Stance: attach billing, GST and collections to a payments or credit take, not charge for software.
- *Breaks down with.* Revenue per shop = software fee + volume x take rate + loan x spread.

**Q6. AI screening vendor treated as employer's agent (strategy).**
- *Way in.* Liability moves to the vendor. Stance: treat screening as a regulated decision, not a feature.
- *Breaks down with.* Disparate impact check by age, gender, disability proxy such as gaps.

**Q7. North star for an AI HR assistant (metrics).**
- *Way in.* Usage is cheap to inflate. Stance: count resolved requests, not chats.
- *Breaks down with.* Driver tree: adoption x resolution rate x requests per employee.

**Q8. Is Vault CRM a real moat; what does Salesforce do (strategy).**
- *Way in.* A moat is switching cost plus data. Stance: real, but narrower than before the IQVIA settlement.
- *Breaks down with.* Switching cost = data migration + compliance validation + rep retraining.

### Model P&Ls {fold}

**Four representative unit P&Ls show where each model makes money: seats and services at an HCM suite, payments at a restaurant platform, near-monopoly subscription at Veeva, and credit commissions at an Indian ledger app.** They are representative, built from one quarter or one year of filings or reports, not company accounts.

#### Enterprise HCM suite, seat subscription plus payroll attach (proxy: Workday, cross-checked with Paycom, Paylocity and Dayforce; unit: $100 of subscription revenue)

**An enterprise HR suite keeps about 81 cents of each subscription dollar after hosting and its money-losing services arm, then spends 68 cents on engineers, sellers and overhead, so it earns about 13 cents on a GAAP basis and 33 cents only after stock pay and other non-cash items are added back; the margin is made in the cost of delivery, and lost in R&D and sales.**

Unit and base: $100 of Workday subscription services revenue in FQ2 FY27 (quarter ended 31 Jul 2026), the latest quarter filed; FQ3 is due in late November and was not out on 12 Nov 2026. Subscription revenue was $2,471M and total revenue $2,649M, up 12.8%[^96][^2]. The unit is $100 of subscription revenue because Workday does not report revenue per employee or a payroll revenue line. A per-employee view follows the table. Dayforce cannot be a cross-check: Thoma Bravo completed its $12.3B purchase on 4 Feb 2026, so it no longer files[^97]. Figures are GAAP unless marked non-GAAP, and the column is rounded so each subtotal adds.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Subscription revenue** | **$100.0** | **100%** | Workers under contract x price per worker per module, plus add-on modules and AI agent credits; contracts run several years and renew yearly in tranches | $2,471M[^96][^2] |
| Cost of subscription services | -$17.7 | 17.7% | Public cloud and data centre hosting, support staff, stock comp and amortisation in cost of revenue; falls as a share when customers are added to an existing tenant | $436M, 17.6 before rounding (calculated)[^96] |
| Professional services, net loss | -$1.5 | 1.5% | Implementation consultants cost $216M against $178M of services revenue; priced to win the deployment, not to earn | $178M and $216M[^96] |
| **Gross profit** | **$80.8** | **80.8%** | Revenue less the two cost lines; 75.4% of total revenue (calculated from $1,997M) | derived from the release[^96] |
| Research and development | -$30.2 | 30.2% | Engineers on HCM, finance, planning, Illuminate agents and acquired Sana, Paradox and HiredScore; largely fixed per release | $747M[^96] |
| Sales and marketing | -$28.6 | 28.6% | Enterprise sales cycles, solution consultants, partner fees; mostly paid to land and expand, not to renew | $706M[^96] |
| General and administrative | -$9.3 | 9.3% | Finance, legal, security, corporate overhead | $231M[^96] |
| **GAAP operating income** | **$12.7** | **12.7%** | Gross profit less the three operating lines; 11.8% of total revenue | $313M[^96][^2] |
| Add back: stock comp and other | +$20.6 | 20.6% | Stock comp of $462M (18.7 per $100), amortisation of acquired intangibles $34M, payroll tax on stock $13M, acquisition costs $2M | $511M in total (calculated)[^96] |
| **Non-GAAP operating profit** | **$33.3** | **33.3%** | GAAP result plus the add-back; the company reports 31.1% of total revenue | $824M[^96][^2] |

<figure class="chart"><figcaption><b>Enterprise HCM suite: $100 of subscription revenue to operating profit ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Workday FQ2 FY27 (quarter ended 31 Jul 2026), GAAP, per $100 of subscription revenue, as of 12 Nov 2026; professional services shown as net of its own revenue, and figures are rounded so the bars add. Anchors:[^96][^2]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Enterprise HCM suite: $100 of subscription revenue to operating profit ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.0</text><rect class="bar s1" x="60.5" y="18.0" width="43.9" height="236.0"/><text class="vl" x="82.5" y="14.0" text-anchor="middle">100.0</text><text class="ax" x="86.5" y="268" text-anchor="end" transform="rotate(-35 86.5 268)">Subscription revenue</text><rect class="bar s2" x="121.5" y="18.0" width="43.9" height="41.8"/><text class="vl" x="143.5" y="14.0" text-anchor="middle">-17.7</text><text class="ax" x="147.5" y="268" text-anchor="end" transform="rotate(-35 147.5 268)">Cost of subscription</text><rect class="bar s2" x="182.5" y="59.8" width="43.9" height="3.5"/><text class="vl" x="204.5" y="55.8" text-anchor="middle">-1.5</text><text class="ax" x="208.5" y="268" text-anchor="end" transform="rotate(-35 208.5 268)">Services net loss</text><rect class="bar s1" x="243.5" y="63.3" width="43.9" height="190.7"/><text class="vl" x="265.5" y="59.3" text-anchor="middle">80.8</text><text class="ax" x="269.5" y="268" text-anchor="end" transform="rotate(-35 269.5 268)">Gross profit</text><rect class="bar s2" x="304.5" y="63.3" width="43.9" height="71.3"/><text class="vl" x="326.5" y="59.3" text-anchor="middle">-30.2</text><text class="ax" x="330.5" y="268" text-anchor="end" transform="rotate(-35 330.5 268)">R&amp;D</text><rect class="bar s2" x="365.5" y="134.6" width="43.9" height="67.5"/><text class="vl" x="387.5" y="130.6" text-anchor="middle">-28.6</text><text class="ax" x="391.5" y="268" text-anchor="end" transform="rotate(-35 391.5 268)">Sales and marketing</text><rect class="bar s2" x="426.5" y="202.1" width="43.9" height="21.9"/><text class="vl" x="448.5" y="198.1" text-anchor="middle">-9.3</text><text class="ax" x="452.5" y="268" text-anchor="end" transform="rotate(-35 452.5 268)">G&amp;A</text><rect class="bar s1" x="487.5" y="224.0" width="43.9" height="30.0"/><text class="vl" x="509.5" y="220.0" text-anchor="middle">12.7</text><text class="ax" x="513.5" y="268" text-anchor="end" transform="rotate(-35 513.5 268)">GAAP operating income</text><rect class="bar s3" x="548.5" y="175.4" width="43.9" height="48.6"/><text class="vl" x="570.5" y="171.4" text-anchor="middle">20.6</text><text class="ax" x="574.5" y="268" text-anchor="end" transform="rotate(-35 574.5 268)">Add back stock comp and other</text><rect class="bar s1" x="609.5" y="175.4" width="43.9" height="78.6"/><text class="vl" x="631.5" y="171.4" text-anchor="middle">33.3</text><text class="ax" x="635.5" y="268" text-anchor="end" transform="rotate(-35 635.5 268)">Non-GAAP operating profit</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $100.0 less $17.7 and $1.5 is $80.8; $80.8 less $68.1 of operating cost is $12.7; adding $20.6 gives $33.3 (calculated, checked with a script). Free cash flow was $460M, 18.6 per $100 of subscription revenue, after $60M of capex[^96].

**Per employee view.** Workday says it has more than 75 million users under contract[^98]. Annualised FQ2 subscription revenue of $9,884M over 75M users is about $132 per user a year (calculated; it mixes a July revenue run-rate with a January user count, and assumes a user is a paid employee). On that base the cost of subscription is about $23, sales and marketing $38, R&D $40 and GAAP operating income $17 per employee-year (calculated). Average subscription revenue is about $0.86M per customer a year across more than 11,500 customers (calculated)[^96].

**Where payroll attach shows up.** Workday reports no payroll revenue, no payroll attach rate and no float income. The 10-K names payroll partners (ADP, Remote and Strada) next to Workday GO Global Payroll, so part of payroll is resold or handed to partners[^98]. The two payroll-first companies show what a payroll-heavy mix does to the P&L, as a percent of total revenue:

| Line | Workday FQ2 FY27 | Paylocity FQ1 FY27 | Paycom Q3 2026 |
|---|---|---|---|
| Gross margin | 75.4% | 67.3% | not computed |
| Sales and marketing | 26.7% | 22.4% | 19.9% |
| R&D | 28.2% | 13.1% | 7.1% |
| GAAP operating margin | 11.8% | 18.2% | 36.0% |
| Interest on client funds | none reported | 6.0% | 4.5% |

All cells are calculated from[^96][^99][^100], quarters ended 31 Jul, 30 Sep and 30 Sep 2026. Paylocity's interest on client funds was $27.2M, about 17% of its $159.5M adjusted EBITDA, and fell 7.2% from a year earlier[^99]. Paycom's was $24.5M, about 9% of its $268.1M adjusted EBITDA[^100]. Paycom's R&D line fell from $74.1M to $38.5M in a year, and the research have not confirmed why <span class="badge unconfirmed">Unconfirmed</span>[^100]. The read for a payroll attach: it lowers gross margin because payroll needs implementation, support and payment handling, and it adds float income that a pure HCM seller does not earn.

**Cost and revenue functions.**
- Subscription revenue = workers under contract x price per worker per year x modules bought. It is a seat model with a fixed price per period, so a customer that cuts headcount owes less at renewal. Workday's chief commercial officer said on the call that he sees no compression on the core product[^101].
- Cost of subscription per $100 = hosting and support cost / subscription revenue. It is mostly variable with tenants and volume, but it falls as a share because one tenant serves many more workers than it costs to add them (assumption: no filing splits the line).
- Sales and marketing is a step cost paid to land and expand. Gross revenue retention was 97% and net expansion drove about 60% of subscription revenue growth, so most of the spend buys expansion, not renewal[^101].
- AI agents add a second price: seats plus consumption credits. The CEO said Workday is moving toward a hybrid of subscription and consumption, and just over 200 customers had signed for credits against more than 5,500 using at least one organic agent[^101][^96]. Credits add inference cost that rises with use (assumption on cost behaviour).

**Where it leaks.**
- Services run at a loss: $216M of cost against $178M of revenue, so every large go-live is subsidised. The line hit is professional services; the buyer is helped below cost and the partner channel carries the rest.
- Stock pay: $18.7 of every $100 is stock comp, and it is the main gap between 12.7 GAAP and 33.3 non-GAAP. The line hit is the add-back; existing shareholders are diluted.
- R&D at 30.2 per $100, with 217 of the $462M stock comp inside it (47%)[^96]. Engineering talent is the largest cost, and AI roadmap spend is probably most of the growth (assumption).
- Seat exposure: Workday's 10-K names headcount reductions as a factor in renewal rates[^98]. The line hit is subscription revenue; the HR leader who bought per employee feels the contract shrink as layoffs hit.
- Agent monetisation lag: Sana Lighthouse is free for the first year, and a self-service agent promotion carries no credit charge until late August or September[^101]. The line hit is revenue; the cost of running agents already sits in cost of subscription.

**Probe in a case.**
- Subscription revenue: ask for revenue by module (core HCM, payroll, talent, planning, finance) and the price per worker per month by customer size. Without that, seat compression cannot be sized.
- Net revenue retention: Workday gives gross retention (97%) and net expansion as a share of growth, but no net retention rate. Ask for it by cohort and for how much of expansion is new modules versus more workers.
- Cost of subscription: ask what share is public cloud and how AI agent inference changes it. A flat 17.7 per $100 may hide higher AI cost offset by scale.
- Services line: ask what share of go-lives go through partners, and whether a 1.5 loss per $100 is worth the lower churn it buys.
- Sales and marketing at 28.6: ask for payback on new logos against expansion, and what a mid-market product such as Workday GO should cost to sell.
- Payroll attach: ask whether payroll is built, resold or partnered, because the answer decides whether float and payments income can exist at all. In India, ask how the four Labour Codes and PF and ESI changes raise or lower the build cost of local payroll (assumption that this is a likely follow-up).

#### Restaurant POS with embedded payments and capital (proxy: Toast; unit: $100 of gross payment volume, with a per-location view below)

**A restaurant platform keeps about 88 cents of each $100 of card volume as gross profit and 27 cents as operating income, but 82 percent of its revenue is fintech revenue (mostly payments) that carries 77 percent cost; the profit is a 50 basis point payments spread plus a 79 percent margin software line, and the hardware that gets restaurants onto it loses money.**

Unit and base: $100 of Toast gross payment volume (GPV) in Q3 2026 (quarter ended 30 Sep 2026), the latest quarter filed. GPV was $61.8B, up 20%, with about 189,000 locations, up 21%[^102][^103]. Per $100 of GPV, revenue was $3.21, shown below in cents (320.6 cents). Shares are percent of total revenue of $1,981M. Both revenue lines are shown: subscription ($317M) and financial technology solutions ($1,619M, mostly payments and Toast Capital), plus a small hardware and services line. Figures are GAAP and rounded so each subtotal adds.

| Line | Per unit (cents per $100 GPV) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Subscription revenue** | **51.3** | **16.0%** | Locations x software price per location; ARPU is rising in the mid single digits a year | $317M, ARR up 28%[^102][^42] |
| **Fintech revenue** | **262.0** | **81.7%** | GPV x gross take rate (2.62% in the quarter); includes payments, Toast Capital fees and other fintech | $1,619M (calculated from GPV)[^102] |
| Hardware and services revenue | 7.3 | 2.3% | Terminals, handhelds, kiosks and installation sold to new locations | $45M[^102] |
| **Total revenue** | **320.6** | **100%** | Sum of the three lines | $1,981M[^102][^103] |
| Fintech cost of revenue | -200.5 | 62.5% | Mostly card network, processor and bank costs that rise with GPV (assumption: the filing says it rises with GPV and does not itemise; loan losses and funding may also sit here) | $1,239M[^104] |
| Subscription cost of revenue | -10.8 | 3.4% | Hosting, support and customer success for the software | $67M[^102] |
| Hardware, services and amortisation cost | -21.4 | 6.7% | Device cost and installation labour, up 29% in a year while revenue was flat | $130M and $2M[^102][^104] |
| **Gross profit** | **87.9** | **27.4%** | Subscription $250M, fintech $380M and hardware and services a loss of $85M | $543M[^102] |
| Sales and marketing | -27.7 | 8.6% | Field sales for new locations and enterprise accounts | $171M[^102] |
| Research and development | -16.7 | 5.2% | Engineers on POS, payments, Toast IQ and capital products | $103M[^102] |
| General and administrative | -15.8 | 5.0% | Finance, legal, risk, corporate overhead | $98M[^102] |
| Restructuring | -1.0 | 0.3% | One-off charge in the quarter | $6M[^102] |
| **GAAP operating income** | **26.7** | **8.3%** | Gross profit less the four operating lines | $165M[^102][^103] |

<figure class="chart"><figcaption><b>Restaurant POS with payments: $100 of gross payment volume to operating income (cents per $100)</b> <em>cents</em><span class="cs"> Representative unit P&L, not company accounts. Toast Q3 2026 (quarter ended 30 Sep 2026), GAAP, cents per $100 of gross payment volume ($61.8B), as of 12 Nov 2026; figures are rounded so the bars add. Anchors:[^102][^103]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Restaurant POS with payments: $100 of gross payment volume to operating income (cents per $100) (cents)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">100.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">200.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">300.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">400.0</text><rect class="bar s1" x="58.6" y="223.7" width="33.8" height="30.3"/><text class="vl" x="75.5" y="219.7" text-anchor="middle">51.3</text><text class="ax" x="79.5" y="268" text-anchor="end" transform="rotate(-35 79.5 268)">Subscription revenue</text><rect class="bar s3" x="105.5" y="69.2" width="33.8" height="154.6"/><text class="vl" x="122.4" y="65.2" text-anchor="middle">262.0</text><text class="ax" x="126.4" y="268" text-anchor="end" transform="rotate(-35 126.4 268)">Fintech revenue</text><rect class="bar s3" x="152.4" y="64.8" width="33.8" height="4.3"/><text class="vl" x="169.3" y="60.8" text-anchor="middle">7.3</text><text class="ax" x="173.3" y="268" text-anchor="end" transform="rotate(-35 173.3 268)">Hardware and services revenue</text><rect class="bar s1" x="199.3" y="64.8" width="33.8" height="189.2"/><text class="vl" x="216.2" y="60.8" text-anchor="middle">320.6</text><text class="ax" x="220.2" y="268" text-anchor="end" transform="rotate(-35 220.2 268)">Total revenue</text><rect class="bar s2" x="246.3" y="64.8" width="33.8" height="118.3"/><text class="vl" x="263.2" y="60.8" text-anchor="middle">-200.5</text><text class="ax" x="267.2" y="268" text-anchor="end" transform="rotate(-35 267.2 268)">Fintech cost</text><rect class="bar s2" x="293.2" y="183.1" width="33.8" height="6.4"/><text class="vl" x="310.1" y="179.1" text-anchor="middle">-10.8</text><text class="ax" x="314.1" y="268" text-anchor="end" transform="rotate(-35 314.1 268)">Subscription cost</text><rect class="bar s2" x="340.1" y="189.5" width="33.8" height="12.6"/><text class="vl" x="357.0" y="185.5" text-anchor="middle">-21.4</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Hardware, services, amortisation cost</text><rect class="bar s1" x="387.0" y="202.1" width="33.8" height="51.9"/><text class="vl" x="403.9" y="198.1" text-anchor="middle">87.9</text><text class="ax" x="407.9" y="268" text-anchor="end" transform="rotate(-35 407.9 268)">Gross profit</text><rect class="bar s2" x="434.0" y="202.1" width="33.8" height="16.3"/><text class="vl" x="450.8" y="198.1" text-anchor="middle">-27.7</text><text class="ax" x="454.8" y="268" text-anchor="end" transform="rotate(-35 454.8 268)">Sales and marketing</text><rect class="bar s2" x="480.9" y="218.5" width="33.8" height="9.9"/><text class="vl" x="497.8" y="214.5" text-anchor="middle">-16.7</text><text class="ax" x="501.8" y="268" text-anchor="end" transform="rotate(-35 501.8 268)">R&amp;D</text><rect class="bar s2" x="527.8" y="228.3" width="33.8" height="9.3"/><text class="vl" x="544.7" y="224.3" text-anchor="middle">-15.8</text><text class="ax" x="548.7" y="268" text-anchor="end" transform="rotate(-35 548.7 268)">G&amp;A</text><rect class="bar s2" x="574.7" y="237.7" width="33.8" height="1.0"/><text class="vl" x="591.6" y="233.7" text-anchor="middle">-1.0</text><text class="ax" x="595.6" y="268" text-anchor="end" transform="rotate(-35 595.6 268)">Restructuring</text><rect class="bar s1" x="621.6" y="238.2" width="33.8" height="15.8"/><text class="vl" x="638.5" y="234.2" text-anchor="middle">26.7</text><text class="ax" x="642.5" y="268" text-anchor="end" transform="rotate(-35 642.5 268)">Operating income</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: 51.3 + 262.0 + 7.3 = 320.6 cents of revenue; less 200.5, 10.8 and 21.4 is 87.9 of gross profit; less 61.2 of operating cost is 26.7 (calculated, checked with a script). The quarter before, Toast earned $152M of operating income on $60.7B of GPV, about 25.0 cents per $100, so Q3 is a step up[^105]. Adjusted EBITDA was $240M and free cash flow $181M in Q3[^102]. Toast says it will end 2026 at about a 36% EBITDA margin (the call does not state the base) and expects "very modest margin progression" in 2027 (CFO, Q3 call)[^42].

**Two ways to read the take rate.** Toast's own "total take rate" is recurring gross profit over GPV, 104 basis points in Q3, of which payments is 50, non-payments fintech (led by Toast Capital) 11, and the rest subscription[^42]. Calculated on the release matches: non-GAAP subscription and fintech gross profit of $642M over $61.8B is 104 basis points[^102]. Payments gross profit of $311M is 49% of the $630M GAAP subscription and fintech gross profit, subscription $250M is 40% and non-payments fintech $69M is 11% (calculated)[^102]. So software is 16% of revenue but 40% of the profit that matters, and fintech is 82% of revenue but payments is 49% of it.

**Per location view.** Annualising Q3 and using about 184,500 average locations (the mean of about 180,000 at the end of Q2 and 189,000 at the end of Q3) gives, per location a year: GPV $1.34M, revenue about $42,900, subscription $6,900, fintech $35,100, gross profit $11,800 and operating income $3,600 (calculated)[^105][^102]. Toast says revenue is seasonally stronger in Q2 and Q3, so annualising Q3 overstates a full year[^104]. The CFO said GPV per location trends have been stable[^42].

**Cost and revenue functions.**
- Fintech revenue = GPV x gross take rate; fintech cost = GPV x pass-through rate. The 2.62% gross and 2.00% cost (calculated) leave a payments spread near 50 basis points, set mostly by card networks and processors, not by Toast. Scale helps the spread only through negotiation (assumption).
- Subscription revenue = locations x software ARPU. Cost is 21% of revenue, so incremental locations carry a 79% gross margin (calculated here: $250M over $317M).
- Hardware and services loss = net new locations x subsidised device cost. It is a step cost paid at signing. The quarter's $85M gross loss over about 8,500 net new locations is up to about $10,000 each (calculated, an upper bound because gross additions are higher and the line includes services and replacements)[^102][^42].
- Capital: Toast Capital gross profit sits in non-payments fintech ($69M); the company retained loans of $70M on its balance sheet at 30 Sep 2026, with $54M of credit loss expense in nine months[^104].

**Where it leaks.**
- Pass-through cost: 62.5% of revenue goes to payment costs. Any card-fee reform, processor repricing or pricing concession hits the fintech line directly, and the restaurant owner sees it as a higher effective rate.
- Hardware: cost rose 29% to $130M while revenue was $45M, so the line lost $85M. It hits gross profit and is the price of landing a location[^102].
- Regulatory and pricing risk: the FTC and several states and cities filed a complaint against Toast on 29 Oct 2026, and the company says it cannot yet estimate a loss[^104]. What practices are challenged the research have not confirmed <span class="badge unconfirmed">Unconfirmed</span>. The fintech and subscription lines are exposed if pricing or contract terms change.
- Slower payments growth: GPV grew 20% in Q3 against 22% in Q2, and payments ARR grew 21% against 23%[^102][^105]. Software ARR is growing faster (28%) than payments, so growth leans on price and attach.
- Credit: the loss liability on loans Toast services for its bank partner rose to $60M from $46M at the year start[^104]. The line hit is non-payments fintech; the restaurant owner who defaults loses access to capital.

**Probe in a case.**
- Fintech cost line: ask for cost per $ of GPV by card type, debit versus credit, and what share is interchange versus processor margin. This sizes the true payments spread.
- Subscription line: ask for ARPU by plan and by restaurant size. Toast says share gains come from restaurants above $2.5M in sales, which carry larger deals[^42].
- Hardware line: ask for payback. If gross profit per location is about $13,700 a year (subscription plus fintech, calculated) and device loss is a fraction of that, the subsidy pays back in months; ask for the real churn curve before agreeing.
- Capital line: ask for originations, loss rate and funding cost, because holding loans on balance sheet changes risk and capital needs, and the company says it keeps all the economics[^42].
- Take rate: ask whether the next point of growth should come from price, more attach (payroll, capital, online ordering) or more locations, and what each does to the 104 basis points.
- India: for a Petpooja-type product, ask how UPI QR payments, which carry no merchant fee under current rules <span class="badge unconfirmed">Unconfirmed</span>, change the fintech line, and whether subscription, lending and delivery-platform integration must carry the P&L instead.

#### Life-sciences vertical suite (proxy: Veeva; unit: $100 of subscription revenue)

**Veeva keeps 29.6 cents of every revenue dollar as GAAP operating income because subscription gross margin is 86% and sales and marketing is only 13.7% of revenue; the drags are a services arm earning a 21.6% gross margin and a research line at 24% of revenue.**

Unit and base: $100 of subscription revenue, with the professional services that ride on it carried as a second revenue line, so total revenue is $121.0 per unit and every share below is of that $121.0. Source is Veeva's GAAP statements for the three months ended 31 July 2026 (fiscal Q2 FY27, released 26 August 2026): subscription $766.8M, services and other $161.2M, total $928.0M, operating income $275.0M[^106][^7]. Veeva is the proxy, not the model: a representative suite will differ in size and mix. These figures come from the release, not the 10-Q, so open the 10-Q before quoting a note-level figure <span class="badge unconfirmed">Unconfirmed</span>. Each reported line is divided by subscription revenue (calculated); lines are rounded to 0.1, so gross profit can differ from the lines above it by 0.1.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Subscription revenue** | **$100.0** | **82.6%** | Customers x products per customer x price; annual renewals plus new modules | $766.8M, up 16% on a year earlier[^106] |
| of which Commercial (Vault CRM, data, content) | $45.3 | 37.4% | Field-force size at pharma x modules; assumption: priced per user | $347.4M[^106] |
| of which R&D and Quality (clinical, regulatory, safety, quality) | $54.7 | 45.2% | Trials, submissions and quality systems a customer moves onto the platform, one application at a time | $419.4M[^106] |
| Professional services and other | $21.0 | 17.4% | Implementation hours x rate; high in a new rollout year, lower on renewal | $161.2M[^106] |
| **Total revenue** | **$121.0** | **100%** | Subscription plus services | $928.0M, up 18%[^106] |
| Cost of subscription | $13.8 | 11.4% | Hosting, support and customer success; mostly fixed, so it falls as a share when revenue grows | $105.7M, 86.2% GAAP subscription gross margin[^106] |
| Cost of services | $16.5 | 13.6% | Consultants x utilisation; variable with every project | $126.3M, 21.6% services gross margin[^106] |
| **Gross profit** | **$90.8** | **75.0%** | Revenue less both cost lines | $696.0M, 75.0%[^106] |
| Research and development | $29.1 | 24.0% | Engineers on a wide product set and the new agent platform; a step cost per product | $222.9M, up 16%[^106] |
| Sales and marketing | $16.5 | 13.7% | Account managers selling to more than 1,500 customers[^106]; assumption: little paid acquisition because the buyer base is small and named | $126.7M[^106] |
| G&A | $9.3 | 7.7% | Finance, legal and corporate cost; a year ago it held $30.6M of litigation settlement charges | $71.3M[^106] |
| **Operating income** | **$35.9** | **29.6%** | Gross profit less the three operating lines | $275.0M, 29.6% GAAP margin[^106] |

<figure class="chart"><figcaption><b>Life-sciences vertical suite: $100 of subscription revenue to operating income ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts: Veeva GAAP, three months ended 31 Jul 2026, scaled to $100 of subscription revenue (services carried as a second revenue line). All eight reported lines are from the release; the scaling is calculated. As of 12 Nov 2026. Anchors:[^106][^7]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Life-sciences vertical suite: $100 of subscription revenue to operating income ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">40.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">80.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">120.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">160.0</text><rect class="bar s1" x="61.5" y="106.5" width="48.8" height="147.5"/><text class="vl" x="85.9" y="102.5" text-anchor="middle">100.0</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Subscription</text><rect class="bar s3" x="129.3" y="75.5" width="48.8" height="31.0"/><text class="vl" x="153.7" y="71.5" text-anchor="middle">21.0</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Services</text><rect class="bar s2" x="197.0" y="75.5" width="48.8" height="20.4"/><text class="vl" x="221.4" y="71.5" text-anchor="middle">-13.8</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Cost of subscription</text><rect class="bar s2" x="264.8" y="95.9" width="48.8" height="24.3"/><text class="vl" x="289.2" y="91.9" text-anchor="middle">-16.5</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Cost of services</text><rect class="bar s1" x="332.6" y="120.1" width="48.8" height="133.9"/><text class="vl" x="357.0" y="116.1" text-anchor="middle">90.8</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Gross profit</text><rect class="bar s2" x="400.4" y="120.1" width="48.8" height="42.9"/><text class="vl" x="424.8" y="116.1" text-anchor="middle">-29.1</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">R&amp;D</text><rect class="bar s2" x="468.2" y="163.0" width="48.8" height="24.3"/><text class="vl" x="492.6" y="159.0" text-anchor="middle">-16.5</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">Sales and marketing</text><rect class="bar s2" x="535.9" y="187.3" width="48.8" height="13.7"/><text class="vl" x="560.3" y="183.3" text-anchor="middle">-9.3</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">G&amp;A</text><rect class="bar s1" x="603.7" y="201.0" width="48.8" height="53.0"/><text class="vl" x="628.1" y="197.0" text-anchor="middle">35.9</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Operating income</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie within rounding: $121.0 of revenue less $30.3 of cost of revenue leaves $90.7 against the reported $90.8, and $90.8 less $54.9 of operating cost leaves $35.9 (calculated, checked with a script). Three items sit outside this table. Share-based pay is $136.8M, or $17.8 per unit and 14.7% of revenue, which is why the non-GAAP operating margin is 44.8% against 29.6% GAAP[^106]. Other income was $74.5M, about $9.7 per unit, on $7.2B of cash and short-term investments (calculated); it is 27% of operating income and sits below it[^106]. Last, the year-ago G&A held a litigation charge worth 3.9 points of margin, so about 3.9 of the 4.8-point rise in GAAP margin (24.8% to 29.6%) is the charge dropping out (calculated)[^106]. For fiscal 2027 Veeva guides total revenue of $3,682M to $3,687M and non-GAAP operating income of about $1,640M, which is about 44.5% (calculated)[^106].

**Cost and revenue functions.**
- Subscription revenue = customers x applications per customer x price per application. Growth comes from new applications inside a customer more than new logos: Vault CRM had more than 180 customers live and 12 top-20 biopharma commitments at the August 2026 release[^106].
- Services cost = hours x cost per hour, so it is variable and its margin is 21.6%: each services dollar costs 78 cents (calculated). Services are a way to land the subscription, not a profit pool.
- Operating margin = subscription share x 86% + services share x 22% - R&D share - S&M share - G&A share. Operating costs were 45.4% of revenue against 50.4% a year earlier (calculated), mostly through G&A; R&D grew 16% against revenue growth of 18%[^106].
- R&D is a step cost per product: a new application (the release names an agentic platform for clinical, regulatory and safety work) is paid for years before it earns.

**Where it leaks.**
- Services margin: 17.4% of revenue earns 21.6% gross margin, so a rollout-heavy year drags the blend. The line hit is cost of services; the customer waits on consultant capacity.
- Share-based pay: 14.7 points of revenue, the gap between a 44.8% and a 29.6% margin. The line hit is every function; shareholders pay through dilution.
- Interest income: 27% of operating income comes from the cash pile (calculated), so profit quality falls if rates fall. The line hit is other income, below operating income.
- Industry funding: the release lists funding and policy changes in life sciences among its risks[^106]. Biotech budget cuts hit new modules first. The line hit is subscription revenue.
- Agents versus seats (an inference, assumption): if agents do work that users did, a per-user price shrinks unless Veeva prices the agent. The line hit is subscription revenue; reps and reviewers feel it as fewer seats.

**Probe in a case.**
- Subscription line: ask for net revenue retention by product and what share of growth is a new application inside an existing customer; a vertical monopoly grows by attach, not by logos.
- Cost of services: ask for the services-to-subscription ratio by customer age and the partner share. Services are 17.4% of revenue at a 21.6% margin, so even doubling that margin adds only about 4 points to the blend (calculated); the real prize in partners is faster go-lives.
- R&D line: ask which products are past breakeven and which are still funded by the CRM; a product with five early adopters is a bet, not a business.
- Operating margin: ask for the GAAP to non-GAAP bridge and argue the case on GAAP, since share-based pay is 14.7 points.
- Concentration: ask the revenue share of the top 20 biopharmas and the renewal calendar; five top-20 customers live on Vault CRM means most of the switch is still ahead[^106].

#### Indian MSME bookkeeping and billing app (proxy: Khatabook, Vyapar, OkCredit; unit: one active merchant a year in rupees)

**An Indian bookkeeping app earned about Rs 205 a year from each active merchant on Khatabook's FY24 accounts and spent about Rs 460, because the ledger is free, a UPI payment carries no merchant fee, and the only revenue left is what the app can sell on top to a user who pays nothing to stay.**

Unit and base: one active merchant for one year, in rupees. All Indian figures are from reported filings through press (Entrackr, YourStory, Inc42), for financial years ending 31 March, and the per-merchant numbers are estimates. The anchor is Khatabook Technologies' FY24 accounts: operating revenue Rs 102.7 Cr, total expenses Rs 230.08 Cr (employee benefits Rs 117.12 Cr, other expenses Rs 106.44 Cr including contractor and payment gateway charges) and a net loss of Rs 116.24 Cr[^107]. Inc42 shows FY24 revenue of Rs 113.8 Cr and a loss of Rs 116.2 Cr[^93]; the Rs 11.1 Cr gap is probably other income (calculated) <span class="badge unconfirmed">Unconfirmed</span>. The same Inc42 page shows FY25 standalone revenue of Rs 1.4 Cr, and one deep-dive says that is likely a different entity, so a search turned up no FY25 consolidated figure and used FY24[^108] <span class="badge unconfirmed">Unconfirmed</span>. Active merchants: assumption of 5 million; Khatabook said in 2021 it had over 10 million monthly active users, but that counts users, not merchants, and is five years old[^108]. Halve or double the count and the rupee lines move; the shares do not. The revenue mix is not disclosed in anything the research opened, so the split is assumption.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Operating revenue** | **Rs 205** | **100%** | Active merchants x revenue per active merchant | Rs 102.7 Cr over an assumed 5M merchants[^107] |
| Credit, insurance and other fintech commissions | Rs 143 | 70% | Merchants referred x conversion x loan or policy size x commission rate; paid by the lender or insurer | assumption: 70% of revenue, mix not disclosed |
| Subscription or paid plan | Rs 41 | 20% | Paying share x plan price; Vyapar's equivalent is a desktop licence, 90% of its revenue | assumption: 20% here; Vyapar 90%[^11] |
| Ads and partner promotions | Rs 21 | 10% | Impressions x price per thousand; consumer brands reaching kirana owners | assumption: 10% of revenue |
| Payments take rate (UPI) | Rs 0 | 0% | Payment volume x take rate; UPI and RuPay debit carry no merchant discount rate | zero MDR in the FY24 base year (a 0.4 percent fee above Rs 2,000 is reported from 15 Oct 2026, after this P&L's year)[^109]; assumption: the app earns nothing on collections |
| Employee benefits | Rs 234 | 114% | Headcount x cost per head: engineers, sales and collections staff; mostly fixed | Rs 117.12 Cr over 5M merchants; down 17% on a year earlier[^107] |
| Tech, cloud and data | Rs 40 | 20% | Cloud and messaging cost per active merchant; variable but small | assumption: part of the Rs 213 of other expenses |
| Contractors, field sales and support | Rs 70 | 34% | Contract agents x cost per agent; scales with loans and calls handled | assumption: part of other expenses; contractor charges are named in[^107] |
| Marketing | Rs 55 | 27% | Installs x cost per install, plus reactivation | assumption: about 12% of expenses; OkCredit spent 9.4% of its FY24 expenses on advertising (calculated)[^12] |
| Payment gateway, lender partners and admin | Rs 48 | 23% | Gateway fees on any collected payments, partner costs, rent and corporate cost | assumption: the rest of other expenses, Rs 213 in all (calculated) |
| Depreciation, finance cost and other | Rs 13 | 6% | Small fixed lines | Rs 230.08 Cr total less the two named lines is Rs 6.52 Cr (calculated)[^107] |
| **Operating result** | **-Rs 255** | **-124%** | Operating revenue less all cost lines (Rs 460) | (calculated) from the anchors above |
| Other income | Rs 22 | 11% | Interest on the cash raised; shrinks as cash is spent | Rs 11.1 Cr (calculated) <span class="badge unconfirmed">Unconfirmed</span> |
| **Net result** | **-Rs 233** | **-114%** | Operating result plus other income | Rs 116.24 Cr loss over 5M merchants, Rs 232 (calculated)[^107] |

<figure class="chart"><figcaption><b>Indian MSME bookkeeping app: one active merchant a year, revenue to net result (Rs)</b> <em>Rs</em><span class="cs"> Representative unit P&L, not company accounts. Khatabook Technologies FY24 (year to 31 Mar 2024) totals from reported filings divided by an assumed 5 million active merchants; the revenue mix and the split of other expenses are assumptions. As of 12 Nov 2026. Anchors:[^107][^93][^11]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Indian MSME bookkeeping app: one active merchant a year, revenue to net result (Rs) (Rs)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-300</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">-150</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">150</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">300</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0" stroke-width="1.5"/><rect class="bar s1" x="58.6" y="79.8" width="33.8" height="56.2"/><text class="vl" x="75.5" y="75.8" text-anchor="middle">143</text><text class="ax" x="79.5" y="268" text-anchor="end" transform="rotate(-35 79.5 268)">Fintech commissions</text><rect class="bar s3" x="105.5" y="63.6" width="33.8" height="16.1"/><text class="vl" x="122.4" y="59.6" text-anchor="middle">41</text><text class="ax" x="126.4" y="268" text-anchor="end" transform="rotate(-35 126.4 268)">Subscription</text><rect class="bar s3" x="152.4" y="55.4" width="33.8" height="8.3"/><text class="vl" x="169.3" y="51.4" text-anchor="middle">21</text><text class="ax" x="173.3" y="268" text-anchor="end" transform="rotate(-35 173.3 268)">Ads</text><rect class="bar s1" x="199.3" y="55.4" width="33.8" height="80.6"/><text class="vl" x="216.2" y="51.4" text-anchor="middle">205</text><text class="ax" x="220.2" y="268" text-anchor="end" transform="rotate(-35 220.2 268)">Operating revenue</text><rect class="bar s2" x="246.3" y="55.4" width="33.8" height="92.0"/><text class="vl" x="263.2" y="51.4" text-anchor="middle">-234</text><text class="ax" x="267.2" y="268" text-anchor="end" transform="rotate(-35 267.2 268)">Employees</text><rect class="bar s2" x="293.2" y="147.4" width="33.8" height="15.7"/><text class="vl" x="310.1" y="143.4" text-anchor="middle">-40</text><text class="ax" x="314.1" y="268" text-anchor="end" transform="rotate(-35 314.1 268)">Tech and cloud</text><rect class="bar s2" x="340.1" y="163.1" width="33.8" height="27.5"/><text class="vl" x="357.0" y="159.1" text-anchor="middle">-70</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Contractors and support</text><rect class="bar s2" x="387.0" y="190.7" width="33.8" height="21.6"/><text class="vl" x="403.9" y="186.7" text-anchor="middle">-55</text><text class="ax" x="407.9" y="268" text-anchor="end" transform="rotate(-35 407.9 268)">Marketing</text><rect class="bar s2" x="434.0" y="212.3" width="33.8" height="18.9"/><text class="vl" x="450.8" y="208.3" text-anchor="middle">-48</text><text class="ax" x="454.8" y="268" text-anchor="end" transform="rotate(-35 454.8 268)">Partner and admin</text><rect class="bar s2" x="480.9" y="231.2" width="33.8" height="5.1"/><text class="vl" x="497.8" y="227.2" text-anchor="middle">-13</text><text class="ax" x="501.8" y="268" text-anchor="end" transform="rotate(-35 501.8 268)">Depreciation, finance</text><rect class="bar s1" x="527.8" y="136.0" width="33.8" height="100.3"/><text class="vl" x="544.7" y="132.0" text-anchor="middle">-255</text><text class="ax" x="548.7" y="268" text-anchor="end" transform="rotate(-35 548.7 268)">Operating result</text><rect class="bar s3" x="574.7" y="227.6" width="33.8" height="8.7"/><text class="vl" x="591.6" y="223.6" text-anchor="middle">22</text><text class="ax" x="595.6" y="268" text-anchor="end" transform="rotate(-35 595.6 268)">Other income</text><rect class="bar s1" x="621.6" y="136.0" width="33.8" height="91.6"/><text class="vl" x="638.5" y="132.0" text-anchor="middle">-233</text><text class="ax" x="642.5" y="268" text-anchor="end" transform="rotate(-35 642.5 268)">Net result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: Rs 143 + 41 + 21 is Rs 205 of revenue, the six cost lines add to Rs 460 and Rs 205 less Rs 460 is -Rs 255 (calculated, checked with a script; the net result is Rs 232.5 before rounding). Three cross-checks show the shape is not one company's quirk. Employee cost is about half of expenses at Khatabook (50.9%) and OkCredit (51.5%) and 72% at Vyapar (calculated)[^11][^12]. OkCredit's FY25 figures were operating revenue Rs 23.3 Cr, expenses Rs 48.5 Cr, employee benefits Rs 25.0 Cr, support service fees Rs 4.9 Cr and advertising Rs 0.83 Cr, down from Rs 4.8 Cr, for a loss of Rs 23.2 Cr; another report puts its revenue at Rs 25.3 Cr, so the sources differ[^12][^110]. Vyapar's FY25 was operating revenue Rs 69 Cr, expenses Rs 141 Cr, a loss of Rs 63 Cr and cash down 93% to Rs 6 Cr[^11]. Its desktop Gold plan is listed at Rs 3,399 a year, so 90% of Rs 69 Cr is roughly 183,000 licence-years (calculated, ignoring multi-year plans and discounts)[^111]. That is a paid product sold to a small base, the opposite of a free ledger sold to millions.

**Cost and revenue functions.**
- Revenue per merchant = (share taking credit x loan size x commission rate) + (paying share x plan price) + ads per merchant. Conversion to a loan is the lever; a free ledger earns nothing from the merchant who never borrows.
- Employee cost per merchant = headcount x cost per head / active merchants. It is fixed in the short run. At Rs 460 of cost, revenue per merchant must rise 2.2x, or the merchant base double with the cost base held, which still leaves cost at Rs 230 against Rs 205 of revenue (calculated).
- Payments take rate = merchant discount rate share x payment volume. With zero MDR, as in FY24, the line is near zero at any volume (reports say a 0.4 percent fee above Rs 2,000 starts 15 Oct 2026 and flows to banks and apps first <span class="badge unconfirmed">Unconfirmed</span>), so growing UPI volume adds cost (support, reconciliation) and no revenue. A proposal from the Payments Council of India would allow 30 basis points on merchants above Rs 20 lakh of turnover, which would not touch most kirana accounts[^109].
- Collections and support contractors are variable with loans and calls; cloud is variable and small; marketing is discretionary and can be cut fast, as OkCredit did by 83% in FY25[^12].

**Where it leaks.**
- Revenue per merchant of Rs 205 against cost of Rs 460: the whole gap is a funding line. The line hit is operating revenue; the investor and the founder carry it.
- Zero MDR in FY24: payment volume earned nothing, and the government's Rs 2,000 crore of incentives for 2026-27 goes to the payment chain, not the ledger app (assumption on who receives it)[^109]. The line hit is payments take rate; the merchant gets a free QR and sees no reason to pay.
- Paid-product concentration: Vyapar's 90% from licences means growth needs new buyers each year, and its cash fell to Rs 6 Cr[^11]. The line hit is subscription revenue and cash.
- Wage-heavy cost base: employee benefits were 72% of Vyapar's expenses and about half at the other two (calculated). The line hit is employees; Khatabook cut employee cost 17% in FY24 and still spent Rs 117 Cr[^107].
- Reported revenue swings: Inc42 shows Khatabook's standalone revenue falling from Rs 113.8 Cr in FY24 to Rs 1.4 Cr in FY25, which more likely reflects an entity change than a collapse[^93] <span class="badge unconfirmed">Unconfirmed</span>. Anyone reading filings has to check which entity carries the revenue.

**Probe in a case.**
- Operating revenue: ask how an active merchant is defined (opened the app in 30 days, or recorded a transaction) and the revenue per merchant by cohort age.
- Fintech commissions: ask who pays (lender or insurer), who bears default, and how much of the line survives a tightening of digital-lending rules (assumption that such rules apply).
- Subscription: ask the paying share and renewal rate, and test a price near Vyapar's Rs 3,399 licence against a Rs 205 average (calculated here: one licence equals 17 merchants' average revenue).
- Payments take rate: ask whether the app earns any revenue share from a payments partner; at 30 bp on a Rs 30 lakh merchant the fee pool is Rs 9,000 a year, before the partner's cut (calculated from the council's proposal)[^109].
- Employee line: ask for headcount per 100,000 active merchants and which functions could move to contractors.
- Net result: ask the cash runway at the current loss; Vyapar's cash fell 93% in a year[^11].

#### Side by side

**The four models earn money in four different places: the HCM suite on seats and payroll attach, Toast on payments, Veeva on a near-monopoly subscription, and the Indian MSME app on credit commissions because payments pay it nothing.**

| Model | Take rate or gross margin | Biggest cost | Path to profit | Capital intensity |
|---|---|---|---|---|
| HCM suite (proxy: Workday) | 80.8% gross margin on subscription revenue, 75.4% on total revenue (calculated)[^96] | R&D at $30.2 and sales and marketing at $28.6 per $100 of subscription revenue (see the HCM P&L) | GAAP operating margin 11.8% of total revenue, 33.3 per $100 non-GAAP; lever comes as renewals outgrow new-logo selling | Low: software, with implementations partly loss-making services |
| Restaurant POS plus payments (proxy: Toast) | Gross profit 27.4% of revenue; fintech is 82% of revenue because payments are booked gross (see the Toast P&L)[^102] | Fintech cost of revenue, 62.5% of revenue, rising with GPV[^102] | GAAP operating margin 8.3% in Q3 2026; grow GPV per location and attach software and capital[^102] | Medium: hardware, working capital and any loans it funds |
| Life-sciences vertical suite (proxy: Veeva) | 86.2% subscription gross margin, 75.0% on total revenue[^106] | R&D at 24.0% of revenue, then sales and marketing at 13.7% (calculated) | Already there: 29.6% GAAP operating margin; the question is how long it lasts as agents arrive[^106] | Low: property and equipment of $79.5M against $9.06B of assets (calculated)[^106] |
| Indian MSME bookkeeping app (proxy: Khatabook, Vyapar, OkCredit) | Take rate near zero on payments because of zero MDR in FY24 (a 0.4 percent fee above Rs 2,000 is reported from 15 Oct 2026 <span class="badge unconfirmed">Unconfirmed</span>)[^109]; revenue per active merchant about Rs 205 on an assumed base | Employees: 50.9% of Khatabook's expenses, 72% at Vyapar (calculated)[^11] | Not reached: Khatabook lost Rs 116.24 Cr in FY24 and Vyapar Rs 63 Cr in FY25[^107] | Low capex, high cash burn: Vyapar's cash fell 93% to Rs 6 Cr[^11] |

**How the models are converging.**
- Software-first vendors keep adding money movement: the HCM suites add payroll payments and benefits, Toast adds capital, and the Indian ledger apps lean on credit distribution because the payment itself is free; each move shifts revenue from price per seat to a share of money flowing through.
- Money-first players add software and data, and the deepest vertical suites add agents on top: Veeva describes an agentic platform for clinical, regulatory and safety work[^106]. In a case, ask in each model which line is bought by the customer on purpose (subscription) and which is taken from a flow the customer would run anyway (take rate, commission), because the second kind is the one regulation, such as zero MDR, can remove.


::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
Cited: 110 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 32 items in this module
As of: 13 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2026, p.74
[^2]: [investor.workday.com](https://investor.workday.com/news-and-events/press-releases/news-details/2026/Workday-Announces-Fiscal-2027-Second-Quarter-Financial-Results/default.aspx)
[^3]: [valueaddvc.com](https://valueaddvc.com/blog/how-does-rippling-make-money-pepm-pricing-peo-margins-and-the-business-model-breakdown)
[^4]: [hrone.cloud](https://hrone.cloud/?p=52997)
[^5]: [s205.q4cdn.com](https://s205.q4cdn.com/887941133/files/content_files/ADP-1Q27-Earnings-Release.pdf)
[^6]: [investors.toasttab.com](https://investors.toasttab.com/financials/quarterly-results/default.aspx)
[^7]: [ir.veeva.com](https://ir.veeva.com/news/news-details/2026/Veeva-Announces-Fiscal-2027-Second-Quarter-Results/default.aspx)
[^8]: [subscriptioninsider.com](https://subscriptioninsider.com/blog/workday-says-ai-now-drives-more-than-25-of-new-contract-value)
[^9]: [blog.workday.com](https://blog.workday.com/en-us/posts/2026/07/usage-based-ai-pricing.html)
[^10]: [finance.yahoo.com](https://finance.yahoo.com/healthcare/articles/veeva-systems-inc-veev-q2-050123914.html)
[^11]: [entrackr.com](https://entrackr.com/fintrackr/vyapar-posts-rs-63-cr-loss-in-fy25-cash-reserve-fades-93-10819211)
[^12]: [inc42.com](https://inc42.com/buzz/tiger-global-backed-okcredit-narrows-fy25-loss-by-34-to-inr-23-cr)
[^13]: [sap.com](https://sap.com/investors/en/financial-documents-and-events/recent-results.html)
[^14]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/oracle-corp-orcl-q1-2027-090101356.html)
[^15]: [oracle.com](https://oracle.com/news/announcement/q1fy27-earnings-release-2026-09-10/)
[^16]: [newsroom.servicenow.com](https://newsroom.servicenow.com/press-releases/details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
[^17]: [techcrunch.com](https://techcrunch.com/2026/05/07/gusto-hits-1b-revenue-a-figure-that-brings-it-closer-to-public-markets)
[^18]: [entrackr.com](https://entrackr.com/news/darwinboxs-revenue-rises-to-rs-534-cr-in-fy25-narrows-adjusted-losses-10572733)
[^19]: [inc42.com](https://inc42.com/company/keka-hr/financials/)
[^20]: [appsruntheworld.com](https://appsruntheworld.com/top-10-hcm-software-vendors-and-market-forecast/)
[^21]: [sec.gov](https://sec.gov/Archives/edgar/data/1650164/000165016426000113/tost-20260331xexhibit991.htm)
[^22]: [lapaasvoice.com](https://lapaasvoice.com/startup/khatabook/financials/)
[^23]: [topsourceworldwide.com](https://topsourceworldwide.com/insights/india-labour-code-compliance-checklist-six-months-in/)
[^24]: [zoho.com](https://zoho.com/in/payroll/academy/taxes-and-compliance/epf-scheme-2026-guide.html)
[^25]: [zoho.com](https://zoho.com/in/payroll/academy/taxes-and-compliance/new-income-tax-act-2025.html)
[^26]: [ecorpit.com](https://ecorpit.com/dpdp-rules-13-may-2027-compliance-checklist)
[^27]: [tallysolutions.com](https://tallysolutions.com/business-guides/what-changed-in-e-invoicing-compliance-in-2026/)
[^28]: [hrdive.com](https://hrdive.com/news/workday-plaintiffs-submit-amended-complaint-reupping-physical-disability-and-state-law-bias-claims/814227/)
[^29]: [gibsondunn.com](https://gibsondunn.com/artificial-intelligence-in-employment-newsletter-october-2026/)
[^30]: [lewissilkin.com](https://lewissilkin.com/en/insights/2026/07/27/the-digital-omnibus-on-ai-enters-into-force-today-102nedo)
[^31]: [littler.com](https://littler.com/news-analysis/asap/did-member-states-meet-deadline-status-implementation-eu-pay-transparency)
[^32]: [businesstoday.in](https://businesstoday.in/personal-finance/story/upi-payments-to-remain-free-for-p2p-transactions-0-4-mdr-applicable-only-on-merchant-payments-above-rs2000-555715-2026-09-15)
[^33]: [indiacorplaw.in](https://indiacorplaw.in/2025/10/09/decoding-rbis-overhaul-of-the-payment-aggregator-directions/)
[^34]: [americanbanker.com](https://americanbanker.com/payments/news/judge-approves-card-network-fee-settlement-with-merchants)
[^35]: [ksandk.com](https://ksandk.com/labour-employment/50-wage-rule-labour-codes-salary-pf-gratuity/)
[^36]: [outlookbusiness.com](https://outlookbusiness.com/news/gig-workers-secured-under-new-labour-codes-as-aggregators-must-pay-2-of-turnover)
[^37]: [fisherphillips.com](https://fisherphillips.com/en/insights/insights/eu-overhauls-ai-act-just-before-key-deadline)
[^38]: [kredily.com](https://kredily.com/new-labour-codes/)
[^39]: [greythr.com](https://greythr.com/guides/hr-statutory-compliance-checklist-in-india/)
[^40]: [onmanorama.com](https://onmanorama.com/news/business/2026/06/10/epfo-3-0-explained-upi-withdrawals-atm-access-and-simplified-pf-claims-live.html)
[^41]: [ca.finance.yahoo.com](https://ca.finance.yahoo.com/news/toast-announces-third-quarter-2026-210500825.html)
[^42]: [webull.com](https://webull.com/news/15862269284293632)
[^43]: [restaurantindia.in](https://restaurantindia.in/news/restaurant-india-news-petpooja-raises-rs-137-crore-to-boost-ai-and-product-expansion-in)
[^44]: [startuptalky.com](https://startuptalky.com/untitled-65/)
[^45]: [fortune.com](https://fortune.com/company/workday/earnings/q2-2027/)
[^46]: [yourstory.com](https://yourstory.com/2025/03/darwinbox-raises-140-m-in-funding-co-led-by-partners-group-and-kkr)
[^47]: [hrkatha.com](https://hrkatha.com/funding/indian-hr-tech-startup-raises-140mn-in-funding/)
[^48]: [marketbeat.com](https://marketbeat.com/instant-alerts/automatic-data-processing-q4-earnings-call-highlights-2026-07-29/)
[^49]: [finviz.com](https://finviz.com/news/416401/paycoms-margin-surge-powers-a-166-beat-and-second-straight-raise-but-revenue-growth-isnt-speeding-up)
[^50]: [fortune.com](https://fortune.com/2026/05/07/exclusive-gusto-crosses-1-billion-12-month-trailing-revenue/)
[^51]: [newsroom.workday.com](https://newsroom.workday.com/2025-08-21-Workday-Signs-Definitive-Agreement-to-Acquire-Paradox%2C-the-AI-Company-Redefining-the-Frontline-Candidate-Experience)
[^52]: [sacra.com](https://sacra.com/research/deel)
[^53]: [constellationr.com](https://constellationr.com/insights/news/workday-spends-11-billion-sana-aims-be-front-door-work)
[^54]: [nasdaq.com](https://nasdaq.com/press-release/servicenow-completes-acquisition-moveworks-2025-12-15)
[^55]: [futurumgroup.com](https://futurumgroup.com/insights/will-workdays-agentic-power-up-with-external-service-orchestration-build-more-pan-enterprise-credibility/)
[^56]: [finviz.com](https://finviz.com/news/410638/servicenow-reports-third-quarter-2026-financial-results)
[^57]: [sec.gov](https://sec.gov/Archives/edgar/data/0001000184/000110465926118617/tm2628113d1_ex99-1.htm)
[^58]: [veeva.com](https://veeva.com/resources/veeva-announces-fiscal-2027-second-quarter-results/)
[^59]: [intuitionlabs.ai](https://intuitionlabs.ai/articles/veeva-vault-crm-migration-guide)
[^60]: [finviz.com](https://finviz.com/news/414777/procore-announces-third-quarter-2026-financial-results)
[^61]: [inc42.com](https://inc42.com/buzz/tiger-global-backed-okcredit-narrows-fy25-loss-by-34-to-inr-23-cr/)
[^62]: [siasat.com](https://siasat.com/ondc-onboards-over-6-lakh-sellers-enables-1-2-crore-orders-per-month-3090094)
[^63]: [impriindia.com](https://impriindia.com/?p=75715)
[^64]: ISB BTC Handbook 2026, pp.74, 76, 104
[^65]: [currentaffairs.adda247.com](https://currentaffairs.adda247.com/plfs-september-2026-urban-female-labour-force-participation-reaches-highest-level-since-october-2025/)
[^66]: [cwv.yourstory.com](https://cwv.yourstory.com/2024/11/ms-dhoni-backed-khatabook-clocks-rs-1027-cr-revenue-cuts-losses-7-in-fy24)
[^67]: [theregister.com](https://theregister.com/2025/11/26/workday_cross_selling/)
[^68]: [businesstoday.in](https://businesstoday.in/latest/economy/story/indias-free-upi-era-may-be-nearing-its-end-for-big-businesses-547369-2026-08-05)
[^69]: [inc42.com](https://inc42.com/features/mdr-on-upi-is-here-but-who-foots-the-bill)
[^70]: [hrdive.com](https://hrdive.com/news/workday-partial-loss-judge-refuses-claims-dismissal/814227/)
[^72]: [hlc.com](https://hlc.com/en/publications/indias-digital-personal-data-protection-act-2023-brought-into-force-)
[^73]: [finsee.ai](https://finsee.ai/earnings/tost/2026/q3/en)
[^74]: [sec.gov](https://sec.gov/Archives/edgar/data/1373715/000137371526000092/erq3fy26.htm)
[^75]: [tikr.com](https://tikr.com/blog/servicenow-wants-to-be-no-1-in-security-heres-what-its-7-75-billion-armis-bet-must-show-on-october-28)
[^76]: [cxtoday.com](https://cxtoday.com/crm/servicenow-moveworks-acquisition)
[^77]: [beri.net](https://beri.net/article/workday-rising-2026-recap-ga-vs-early-adopter-autopilots-sana-agent-harness-flex-credits)
[^78]: [peoplematters.in](https://peoplematters.in/news/strategic-hr/workday-cuts-500-jobs-as-restructuring-targets-product-and-technology-teams-52468)
[^79]: [getcoai.com](https://getcoai.com/news/workday-cuts-1750-workers-in-shift-toward-ai-technology)
[^80]: [cxodigitalpulse.com](https://cxodigitalpulse.com/?p=62173)
[^81]: [gulfnews.com](https://gulfnews.com/amp/story/business%2Fmarkets%2Fsoftware-unicorn-darwinbox-wins-funding-from-kkr-partners-group-1.500053603)
[^82]: [deccanchronicle.com](https://deccanchronicle.com/business/in-other-news/keka-to-hire-100-ai-engineers-expands-bengaluru-operations-with-new-office-1978081)
[^83]: [oracle.com](https://oracle.com/tw/news/announcement/q1fy27-earnings-release-2026-09-10/)
[^84]: [legal500.com](https://legal500.com/intelligence/united-states/employment-and-hr/recent-developments-in-mobley-v-workday-california-court-allows-key-ai-hiring-bias-claims-to-move-forward)
[^85]: [shrm.org](https://shrm.org/topics-tools/news/technology/workday-ai-lawsuit-wake-up-call-hr)
[^86]: [techinsights.linklaters.com](https://techinsights.linklaters.com/post/102ms10/omnibus-agreement-how-the-eu-ai-act-changes)
[^87]: [irishtimes.com](https://irishtimes.com/business/2026/03/20/deel-executives-can-be-removed-as-defendants-in-espionage-case-brought-by-rival-rippling)
[^88]: [techcrunch.com](https://techcrunch.com/2026/02/09/workday-ceo-eschenbach-departs-with-co-founder-aneel-bhusri-returning-as-ceo/)
[^89]: [greythr.com](https://greythr.com/blog/labour-codes-2025/)
[^90]: [newsroom.workday.com](https://newsroom.workday.com/2025-11-04-Workday-Completes-Acquisition-of-Sana)
[^91]: [newsroom.workday.com](https://newsroom.workday.com/2025-10-01-Workday-Completes-Acquisition-of-Paradox)
[^92]: [news.bloomberglaw.com](https://news.bloomberglaw.com/antitrust/health-tech-rivals-iqvia-veeva-end-dispute-after-striking-deal)
[^93]: [inc42.com](https://inc42.com/company/khatabook/financials/)
[^94]: [yourstory.com](https://yourstory.com/enterprise-story/2026/05/gccs-number-touch-2117-in-india-revenue-just-short-of-100-billion)
[^95]: [fortune.com](https://fortune.com/company/servicenow/earnings/q2-2026/)
[^96]: [newsroom.workday.com](https://newsroom.workday.com/2026-08-27-Workday-Announces-Fiscal-2027-Second-Quarter-Financial-Results)
[^97]: [thomabravo.com](https://thomabravo.com/press-releases/thoma-bravo-completes-acquisition-of-dayforce)
[^98]: [boardroomalpha.com](https://boardroomalpha.com/sec/wday-10-k-2026-03-06-0001327811-26-000014)
[^99]: [finviz.com](https://finviz.com/news/417708/paylocity-announces-first-quarter-fiscal-2027-financial-results)
[^100]: [sec.gov](https://sec.gov/Archives/edgar/data/0001590955/000119312526447248/payc-ex99_1.htm)
[^101]: [webull.com](https://webull.com/news/15497663744238592)
[^102]: [sec.gov](https://sec.gov/Archives/edgar/data/0001650164/000165016426000214/tost-20260930xexhibit991.htm)
[^103]: [finviz.com](https://finviz.com/news/414791/toast-announces-third-quarter-2026-financial-results)
[^104]: [sec.gov](https://sec.gov/Archives/edgar/data/0001650164/000165016426000216/tost-20260930.htm)
[^105]: [businesswire.com](https://businesswire.com/news/home/20260804267340/en/)
[^106]: [s206.q4cdn.com](https://s206.q4cdn.com/200001835/files/doc_financials/2027/q2/VEEV-Q2-27-Earnings-Release.pdf)
[^107]: [yourstory.com](https://yourstory.com/2024/11/ms-dhoni-backed-khatabook-clocks-rs-1027-cr-revenue-cuts-losses-7-in-fy24)
[^108]: [indianstartuptimes.com](https://indianstartuptimes.com/?p=24718)
[^109]: [yourstory.com](https://yourstory.com/2026/02/government-allocates-rs-2000-cr-upi-rupay-incentives-budget-2026)
[^110]: [indianstartuptimes.com](https://indianstartuptimes.com/?p=24720)
[^111]: [capterra.com](https://capterra.com/p/180579/Vyapar/pricing/)
[^112]: [inc42.com](https://inc42.com/company/petpooja/financials/)
[^113]: [fool.com](https://fool.com/earnings/call-transcripts/2026/08/31/veeva-veev-q2-2027-earnings-call-transcript/)
