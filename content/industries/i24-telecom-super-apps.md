---
id: i24-telecom-super-apps
title: "Telecom and super apps"
section: industries
order: 25
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-23
summary: "How telecom and super apps make money, why revenue per user and churn matter most, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i24-telecom-super-apps
tags: [industry-playbook, telecom-and-super-apps]
---

# Telecom and super apps

If you learn only two numbers before a telecom interview, I'd make them revenue per user and churn, because most questions about recharges, tariffs and bundles come back to one or the other. This brief gives you both for the Indian operators. It then covers how super apps earn, what PMs here worry about, and the questions you're likely to get, including how you'd diagnose a login failure on the Airtel app. It takes about 15 minutes, and the five longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** an operator sells a working connection at a price a household pays again and again. A super app is one app that holds a daily habit, such as chat or rides, and sells payments and credit on top. India had 1,367.93 million telephone subscribers at the end of September 2026.[^1]
- **The money:** operators earn subscribers times ARPU (average revenue per user per month). In July to September 2026 that was Rs 271 at Airtel's India mobile business, Rs 218.8 at Jio and a blended Rs 178 at Vi.[^2][^3][^4] Jio's telecom company kept about Rs 56 of every Rs 100 as EBITDA (operating profit before interest, tax and the wear-and-tear charges on assets), a calculated figure.[^5]
- **What's changing:** Jio Platforms listed on 28 October 2026, and analysts expect a tariff rise of 15 to 20% toward the end of 2026, which no operator has announced.[^6][^7] Vi is working through old government dues, and Starlink's satellite broadband still waits for spectrum (rights to radio bands) and security clearance.[^8][^9]
- **Companies to know:** Jio, Airtel, Vi and BSNL in India; WeChat, Grab and Tata Neu as super apps. Recharge payments are in the [payments and UPI](#i01-payments-upi) brief, chat and caller ID apps in [social and messaging](#i08-social-messaging-creator), and AI bundles in [consumer AI](#i10-consumer-ai).

Here's how I'd use a minute on telecom. The network costs about the same with one more user on it, so revenue per user and churn (the share who leave each month) decide the result. A free bundle wins downloads more easily than it wins paying users. And a rule on identity or spam can change the product overnight, so I'd say which one I'm watching.

## How the money flows

A recharge is a payment, and then the operator has to switch the plan on. The failures that hurt most come in that second half, when the money has gone and the plan hasn't started.

```diagram
type: flow
title: Path of a Rs 299 prepaid recharge
steps:
  - Pick the plan | In the operator's app or a UPI app; validity and bundled perks shape the choice
  - Pay by UPI | The bank debits Rs 299
  - Operator confirms | Checks the number and that the offer is still valid
  - Plan is booked | Data, validity, calls and SMS are written against the SIM
  - Network applies it | Metering starts, with 5G only where the plan allows it
  - User sees proof | SMS and in-app balance, or a refund or retry if activation failed
```

| Revenue line | Who pays | Size, July to September 2026 unless said |
|---|---|---|
| Mobile plans | Prepaid and postpaid (monthly bill) users | Jio ARPU Rs 218.8, a blended figure that includes home broadband; Airtel India mobile Rs 271[^3][^2] |
| Home broadband, by fibre or FWA (fixed wireless access, a 5G radio link to the home) | Households | Airtel Homes: 15.37 million customers, ARPU Rs 509, down 4.6% in a year[^2] |
| Business services | Firms and government | Airtel Business: Rs 5,878 crore revenue, up 11.4%[^2] |
| Tower rent | Operators | Indus Towers: 1.63 tenants per tower, though reports differ on which year's quarter this is[^10] |
| Super app fees and credit | Merchants, riders, borrowers | Grab: $561 million delivery revenue on $4.5 billion of order value, about 12.5% (calculated); lending and banking had their first positive segment EBITDA, $12 million[^11] |

**The network is built first and paid for later, so a higher ARPU from the users you already have is worth more than a thin new one.** Jio shows how much more. A Rs 10 rise on 542.4 million subscribers is about Rs 6,509 crore a year before anyone leaves (calculated).[^12] The government still takes its share: licence and spectrum fees took about Rs 9 of every Rs 100 at Jio.[^5]

For a super app the sum is different. You multiply users by products per user, and then by the take rate (the cut it keeps) on each sale. Rides and food bring the habit on thin margins, and lending moves both the profit and the risk.

## The players

Shares below are of mobile subscribers in TRAI (Telecom Regulatory Authority of India) data for 30 September 2026, which includes machine-to-machine SIMs such as those in meters and cars.[^1]

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Jio](#i24-telecom-super-apps-companies~jio) | Mobile, home broadband, digital services | 39.32% share; 542.4 million customers by its own count, Sep 2026[^1][^13] | Scale, 300 million 5G users[^13] | ARPU below Airtel's |
| [Airtel](#i24-telecom-super-apps-companies~airtel) | Mobile, homes, business, Africa | 38.02% share; 377.22 million India mobile customers, Sep 2026[^1][^2] | Highest ARPU of the three private operators | Churn rose to 2.9% a month[^2] |
| [Vi](#i24-telecom-super-apps-companies~vi) (Vodafone Idea) | Mobile | 194.4 million subscribers, Sep 2026; Rs 5,975 crore quarterly loss[^4] | A large base and government backing | Fewer subscribers than a year earlier[^4] |
| [BSNL](#i24-telecom-super-apps-companies~bsnl) | State-owned mobile and fixed lines | About 94 million subscribers, about 51.3 million active, Sep 2026[^14] | Rural reach, with 4G on about 100,000 sites[^14] | Rs 1,532 crore quarterly loss[^14] |
| [WeChat](#i24-telecom-super-apps-companies~wechat) (Tencent) | Chat with payments, ads and apps inside it | 1.45 billion monthly users with Weixin, its China version, Sep 2026 quarter[^15] | The habit is people's own contacts | User growth was 2%[^15] |
| [Grab](#i24-telecom-super-apps-companies~grab-and-gojek) (Southeast Asia) | Rides, delivery, ads, lending | 57 million monthly transacting users, Sep 2026 quarter[^11] | Credit sold to people already in the app | Loan book up 200% to $2.7 billion, so more credit risk[^11] |
| [Tata Neu](#i24-telecom-super-apps-companies~tata-neu) | Loyalty and payments across Tata brands | Parent Tata Digital: Rs 35,990 crore revenue and Rs 4,974 crore loss, FY26 (the year to March 2026)[^16] | Tata brands to draw from | Neu's own users and profit are not disclosed |
| [Starlink](#i24-telecom-super-apps-companies~starlink) | Satellite broadband | More than 12 million customers worldwide, Jun 2026[^17] | Reaches places towers do not | Not yet live in India[^9] |

Full breakdowns: [Jio](#i24-telecom-super-apps-companies~jio), [Airtel](#i24-telecom-super-apps-companies~airtel), [Vi](#i24-telecom-super-apps-companies~vi), [BSNL](#i24-telecom-super-apps-companies~bsnl), [WeChat](#i24-telecom-super-apps-companies~wechat), [Grab and Gojek](#i24-telecom-super-apps-companies~grab-and-gojek), [Tata Neu](#i24-telecom-super-apps-companies~tata-neu), [Starlink](#i24-telecom-super-apps-companies~starlink), [Verizon](#i24-telecom-super-apps-companies~verizon), [AT&T](#i24-telecom-super-apps-companies~at-t) and [T-Mobile](#i24-telecom-super-apps-companies~t-mobile). [Short cards](#i24-telecom-super-apps-companies~short-cards) for 13 more.

The [companies page](#i24-telecom-super-apps-companies) also covers Verizon, AT&T and T-Mobile in the US.

## What PMs here worry about

- **Churn after a price change.** Airtel's monthly churn went from 2.6% to 2.9% in a quarter, against Jio's 1.6% (the two may count it differently).[^2][^18] In September 2026 there were 16.77 million requests to port, which means moving a number to another operator.[^19]
- **Reported users who aren't active.** Only 54.46% of BSNL SIMs showed as active on the network, against 98 to 99% at Jio and Airtel, in September 2026.[^1] Whenever you're given a telecom number, ask which base it uses.
- **Rules that break flows.** From 1 January 2027, a messaging account must stop working if its registered SIM is removed or deactivated (SIM binding).[^20] CNAP, the operator showing a caller's verified name, was ordered on by default from 1 November 2026.[^21]
- **What the network costs.** Capex is money spent on the network. Vi spent Rs 3,946 crore on it against Rs 11,884 crore of revenue in July to September 2026, about 33% (calculated), and still lost money.[^4]
- **Bundles that don't stick.** Airtel gave a free year of Perplexity, an AI search app, and sign-ups closed in January 2026. Perplexity's monthly users in India were about 14 million in July 2026, down from a 22 million peak in October 2025, on Sensor Tower estimates.[^22]
- **Old dues.** AGR (adjusted gross revenue) is the base on which the government takes its share. Vi's dues on it were frozen in December 2025 and set at Rs 64,046 crore in April 2026.[^8]

## Metrics that matter

The north star, the one number that shows users getting value, is **monthly revenue from active subscribers**, meaning active subscribers times ARPU. Always read it with churn beside it.

```diagram
type: tree
title: Driver tree for a mobile and broadband operator
tree: |
  Monthly revenue from active subscribers
    Active subscribers
      New SIMs and home connections
      Churn and port-out
      Active share of the reported base
    ARPU
      Plan price and validity
      Prepaid to postpaid mix
      Data used per user
      Add-ons (streaming, AI, device, payments)
```

Take a case where churn rises after plans are repriced. Split the exits by plan tier, circle (telecom service area) and active status, and you'll learn whether you lost paying users or SIMs that were already idle.

The guardrails to name are call drops and data speed, complaints, failed recharges and capex as a share of revenue. For a super app, add losses on loans, and swap the branches for monthly transacting users, products per user and take rate.

## Questions you will get

Candidates reported the first eight, five of them at Airtel. I've added the last two for practice. The [questions page](#i24-telecom-super-apps-questions) has them all, with sources and a way into each.

1. **"You cannot log in to the Airtel app. Diagnose."** Reported at Airtel, Product Manager round 1.[^23] Follow the login from number entry to the one-time password (OTP) to the session, and cut by the user's mobile network.
2. **"Persuade me not to build this product."** Reported at Airtel, Product Manager round 2.[^23] I'd pick one metric, such as customer lifetime value, and build the whole case against the product on it.
3. **"Design a KYC product with no facial biometrics."** Reported at Airtel, Product Manager round 1.[^24] KYC (know your customer) is the identity check. List the fraud risks before you choose what will replace the face.
4. **"How do you measure the success of KYC, and is an API better than an SDK?"** Reported at Airtel, Product Manager round 3.[^24] Count verified users who stay active. For the second half, ask who integrates, because an API is a service your code calls and an SDK is a code kit you place inside an app.
5. **"Launch a partnership between Airtel and a real-money game."** Reported at Airtel, Product Manager round 1.[^25] Open with the law, since a 2025 Act bans real-money online games, then say what you'd do instead.[^26]
6. **"Pick a Jio product, compare it with rivals and market it to more users."** Reported at Jio, Product Manager round 2.[^27] Choose one you've used, and compare price, reach and experience for one segment.
7. **"Monthly active users fell across Grab food, mart and rides. Why?"** Reported at Grab, product analytics round 2.[^28] Confirm the direction and the definition, since the handbook writes it as "40% MAU in November". Then look at what the three services share.
8. **"Which super apps do you know, and how would you design a next-generation OTT app inside one?"** Reported at Tata Digital, Product Management rounds 2 and 3.[^29] OTT means video or other content delivered over the internet. For each app you name, say what the habit is, how people pay and what it cross-sells.
9. **"Airtel's monthly churn rose from 2.6% to 2.9%. Find the cause."** Rule out a change in how SIMs are counted, then cut by cohort.
10. **"A 15 to 20% tariff rise is expected. Design the plan ladder and rollout."** Some users will port out if you push them, so decide who those are before you set any price.

## Go deeper

- [Industry primer](#i24-telecom-super-apps-primer): the money flow in full, the value chain, market figures, the rules step by step, the last 24 months, India against global, model P&Ls and unit economics.
- [Model P&Ls](#i24-telecom-super-apps-pnl): unit economics for each business model.
- [Companies](#i24-telecom-super-apps-companies): a players table, full breakdowns of the operators, super apps and Starlink, and short cards on the others.
- [Questions and drills](#i24-telecom-super-apps-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i24-telecom-super-apps-voices): dated statements from operators and executives, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 23 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 23 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [trai.gov.in](https://trai.gov.in/sites/default/files/2026-10/PR_No140of2026.pdf)
[^2]: [telecomlead.com](https://telecomlead.com/4g-lte/bharti-airtel-q2-fy2027-revenue-rises-17-to-%E2%82%B960878-crore-arpu-hits-%E2%82%B9271-subscribers-reach-692-6-million-128569)
[^3]: [freepressjournal.in](https://freepressjournal.in/business/jio-platforms-reports-137-pat-surge-to-8387-crore-in-q2-fy27-crosses-300-million-5g-users)
[^4]: [kotakneo.com](https://kotakneo.com/news/stocks/vodafone-idea-q2-fy27-results-put-share-price-in-focus/)
[^5]: [telecomlead.com](https://telecomlead.com/5g/reliance-jio-q2-fy27-revenue-rises-10-8-to-%E2%82%B935307-crore-net-profit-jumps-10-8-to-%E2%82%B97722-crore-as-network-investments-continue-128469)
[^6]: [inc42.com](https://inc42.com/buzz/jio-platforms-lists-at-21-36-premium-after-indias-largest-ipo/)
[^7]: [indiantelevision.com](https://indiantelevision.com/mam/airtel-jio-vi-quietly-raise-tariffs-with-tweaks-ahead-of-major-hike/)
[^8]: [businesstoday.in](https://businesstoday.in/latest/corporate/story/rs23649-crore-relief-dot-trims-vodafone-ideas-agr-dues-allows-staggered-payment-till-fy41-528338-2026-04-30)
[^9]: [deccanchronicle.com](https://deccanchronicle.com/amp/nation/starlink-ready-for-early-2027-india-rollout-awaits-spectrum-and-security-clearances-1993985)
[^10]: [telecom.economictimes.indiatimes.com](https://telecom.economictimes.indiatimes.com/news/industry/indus-towers-q2-net-profit-slips-2-5-to-1793-crore/135249062)
[^11]: [grab.com](https://grab.com/sg/press/others/grab-reports-third-quarter-2026-results-raises-full-year-guidance/)
[^12]: [ril.com](https://ril.com/sites/default/files/2026-10/30102026_Media%20Release_RIL_Q2_FY2026-27_Financial_and_Operational_Performance.pdf)
[^13]: [psuconnect.in](https://psuconnect.in/financial/jio-platforms-q2-revenue-47485-cr-11-3-pat-8-387-cr)
[^14]: [lapaasvoice.com](https://lapaasvoice.com/bsnls-consolidated-net-loss-widens-to-%E2%82%B91532-crore-in-q2-fy27-as-4g-costs-rise/)
[^15]: [thestandard.com.hk](https://thestandard.com.hk/finance/article/348892/Tencent-Q3-adjusted-profit-down-57pc)
[^16]: [inc42.com](https://inc42.com/buzz/tata-digital-posts-nearly-%e2%82%b95000-cr-loss-in-fy26-as-bigbasket-bleeds/)
[^17]: [stocktwits.com](https://stocktwits.com/news-articles/markets/equity/spacex-starlink-12-million-customers-160-countries-growth/cZ0FbZzRezg)
[^18]: [lapaasvoice.com](https://lapaasvoice.com/jio-platforms-posts-13-7-profit-growth-in-first-results-since-blockbuster-ipo-debut/)
[^19]: [telecomlead.com](https://telecomlead.com/?p=128405)
[^20]: [business-standard.com](https://business-standard.com/industry/news/sim-binding-rules-whatsapp-telegram-to-require-active-sim-from-jan-2027-126102300121_1.html)
[^21]: [inc42.com](https://inc42.com/buzz/centre-directs-telcos-to-display-caller-names-from-november-1/)
[^22]: [techcrunch.com](https://techcrunch.com/2026/08/18/perplexitys-free-ai-offer-left-it-with-millions-more-users-in-india/)
[^23]: ISB BTC Handbook 2026, p.124
[^24]: ISB BTC Handbook 2026, p.125
[^25]: ISB BTC Handbook 2026, p.126
[^26]: [businesstoday.in](https://businesstoday.in/latest/corporate/story/online-gaming-bill-2025-gets-president-droupadi-murmus-assent-real-money-games-banned-490760-2025-08-22)
[^27]: ISB BTC Handbook 2026, p.154
[^28]: ISB BTC Handbook 2026, p.117
[^29]: ISB BTC Handbook 2026, p.159
