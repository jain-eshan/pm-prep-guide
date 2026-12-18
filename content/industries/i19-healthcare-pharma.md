---
id: i19-healthcare-pharma
title: "Healthcare and pharma"
section: industries
order: 20
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-18
summary: "How health care money moves in India, why prescriptions and repeat orders matter so much to pharmacy apps, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i19-healthcare-pharma
tags: [industry-playbook, healthtech-and-pharma]
---

# Healthcare and pharma

In a healthcare case, the person using the product often isn't the one paying for it, and I think that's what makes these cases hard. So before any interview at a healthtech, e-pharmacy, hospital, diagnostics or pharma company, get clear on who pays and how each business earns. This brief takes about 15 minutes and covers that, what PMs here worry about, and the questions you're likely to get, from obesity products to rising support tickets at Tata 1mg. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** get a person from a symptom or a refill to a safe result. The person who uses the product is often not the one who pays, because a family member, a government scheme or an insurer does.
- **The money:** in 2022-23 government paid 43.7% of India's health spending, households paid 43.4% out of pocket (straight from their own money) and private insurance paid 9.2%.[^1] Apps still struggle: Tata 1mg lost ₹287 crore on ₹2,936 crore of revenue in FY26 (the year to March 2026).[^2]
- **What's changing:** quick commerce apps deliver medicines in about 10 minutes, and chemists object to how prescriptions are checked.[^3] Obesity drugs have also gone mass market since the patent on semaglutide (the medicine in Ozempic) ended in India in March 2026.[^4]
- **Companies to know:** Tata 1mg, PharmEasy, Apollo 24/7, Practo, Eli Lilly. Insurance is in the [wealth and insurance](#i18-wealth-insurance-crypto) brief, health assistants in [consumer AI](#i10-consumer-ai), trackers in [devices and wearables](#i21-devices-hardware-wearables), and public health systems in [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech).

With a minute to talk about a health product, I'd name who is licensed to do the medical act and who pays for it. I'd spend the rest on safety: what happens on the worst day (wrong drug, missed diagnosis, leaked record), and which rule could change the business.

## How the money flows

A medicine refill looks like one tap, but behind it is a chain of licence checks. The app usually owns the first and last steps, and a registered pharmacist owns the middle:

```diagram
type: flow
title: Path of a chronic-medicine order
steps:
  - Upload prescription | A photo or a digital copy from the doctor
  - Pharmacist verifies | A registered pharmacist checks it, and whether each drug needs one
  - Cart and price | Printed maximum retail price (MRP), discount and any allowed substitute
  - Fulfil | A licensed store or warehouse picks the order and checks batch and expiry
  - Deliver and collect | A rider or courier delivers and payment is taken
  - Refill and record | The next refill is scheduled and the prescription is stored
```

| Revenue line | Who pays | Size, with date |
|---|---|---|
| Hospital beds and procedures | Patient, insurer or government scheme | Apollo's hospitals earned ₹3,900 crore at a 24% EBITDA margin (operating profit as a share of revenue, before interest, tax and depreciation) in July to September 2026[^5] |
| Medicines | Patient | Pharmacies took ₹1,62,511 crore, 21.19% of current health spending, in 2022-23[^1] |
| Lab tests | Patient | Dr Lal PathLabs: ₹874 crore revenue at a 32.1% EBITDA margin, July to September 2026[^6] |
| Online consults and orders | Patient | Apollo 24/7: about 16,400 consultations and 57,400 medicine orders a day, July to September 2026[^7] |
| Patented drugs | Insurer, government or patient | Eli Lilly: $24.4 billion revenue, up 39%, July to September 2026[^8] |
| Fitness subscriptions | Member | Cult.fit: subscriptions were ₹1,104 crore of ₹1,720 crore revenue in FY26[^9] |

If it helps to hold the whole industry in one line, here's mine: **a hospital earns from filled beds, a lab from tests on a fixed base, a drug maker from a patent or brand, and a pharmacy app from a thin spread that delivery and discounts can wipe out.**

To see how thin, take one online pharmacy order. These numbers are assumptions for practice, so don't quote them as company accounts. A ₹600 order after discount leaves about ₹144 of gross profit (sales less the cost of the goods). Delivery, marketing, technology, support and leakage take about ₹159, a loss of ₹15.[^10][^11] You can improve it with more own-brand and generic medicines (cheaper unbranded equivalents), bigger baskets and repeat refills.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Tata 1mg](#i19-healthcare-pharma-companies~tata-1mg) | Medicines, lab tests, consults | ₹2,936 crore revenue, FY26[^2] | Tata backing; plans 500-plus stores[^12] | Net loss ₹287 crore[^13] |
| [PharmEasy](#i19-healthcare-pharma-companies~pharmeasy) | Medicine app, wholesale and the Thyrocare lab chain | Parent's operating revenue ₹6,618.5 crore, FY26[^14] | Owns 51.02% of Thyrocare[^15] | Parent lost ₹520 crore in FY26[^14] |
| [Apollo 24/7](#i19-healthcare-pharma-companies~apollo-24-7) | Hospital-backed consults, medicines and tests | Core order value ₹570.8 crore, July to September 2026[^7] | Tied to 7,662 Apollo pharmacy stores[^7] | Still an operating loss once staff share options are counted[^7] |
| [Practo](#i19-healthcare-pharma-companies~practo) | Doctor booking, consults and clinic software | ₹234 crore revenue, FY25 (year to March 2025)[^16] | Doctor supply and clinic software | Consumer loyalty is thin |
| [Dr Lal PathLabs](#i19-healthcare-pharma-companies~short-cards) | Own labs and collection points | ₹874 crore revenue, July to September 2026[^6] | 32.1% EBITDA margin[^6] | Probably depends on doctor referrals |
| [Max Healthcare](#i19-healthcare-pharma-companies~short-cards) | Premium hospital network, strong in North India | ₹3,219 crore revenue, July to September 2026[^17] | 77% of beds occupied[^18] | Booking across many branches is a design problem |
| [Cult.fit](#i19-healthcare-pharma-companies~cult-fit) | Gyms, classes, app and products | ₹1,720 crore operating revenue, FY26[^9] | Membership habit | Net loss ₹252 crore[^9] |
| [Eli Lilly](#i19-healthcare-pharma-companies~eli-lilly) | Patented drugs, including Mounjaro for diabetes and weight | $24.4 billion revenue, July to September 2026[^8] | Leads in obesity drugs | Faces cheaper semaglutide generics in India[^4] |

Full breakdowns: [Practo](#i19-healthcare-pharma-companies~practo), [Tata 1mg](#i19-healthcare-pharma-companies~tata-1mg), [PharmEasy](#i19-healthcare-pharma-companies~pharmeasy), [Apollo 24/7](#i19-healthcare-pharma-companies~apollo-24-7), [ABDM and Eka Care](#i19-healthcare-pharma-companies~abdm-and-eka-care), [Cult.fit](#i19-healthcare-pharma-companies~cult-fit), [HealthifyMe](#i19-healthcare-pharma-companies~healthifyme), [Innovaccer](#i19-healthcare-pharma-companies~innovaccer), [Teladoc](#i19-healthcare-pharma-companies~teladoc), [Hims and Hers](#i19-healthcare-pharma-companies~hims-and-hers), [Epic Systems](#i19-healthcare-pharma-companies~epic-systems), [Pfizer](#i19-healthcare-pharma-companies~pfizer), [Novartis](#i19-healthcare-pharma-companies~novartis), [Cipla](#i19-healthcare-pharma-companies~cipla), [Sun Pharma](#i19-healthcare-pharma-companies~sun-pharma) and [Eli Lilly](#i19-healthcare-pharma-companies~eli-lilly). [Short cards](#i19-healthcare-pharma-companies~short-cards) for 11 more.

The [companies page](#i19-healthcare-pharma-companies) covers pharmacy, health record, fitness, US software and drug companies.

## What PMs here worry about

- **A wrong or unchecked prescription.** Quick commerce apps have offered a "doctor on call" prescription in about 30 seconds, which chemists call a rubber stamp.[^3] Since June 2026, cough syrups also need a prescription.[^19]
- **A rule that was never written.** India has no final e-pharmacy rules, because the 2018 draft never became law.[^20] Chemists held a nationwide shutdown on 20 May 2026.[^21] I'd plan as if a court order could change online sale at any time.
- **Price and margin.** In September 2026 a Supreme Court judge cited a cancer drug priced to retailers at about ₹2,700 with a printed price of about ₹27,000.[^22] A judge's question isn't law, but discounts come out of exactly that gap.
- **Health data.** The main duties under India's data protection (DPDP) rules, including consent and penalties, start on 13 May 2027.[^23]
- **Small orders.** In the pharmacy example above, a ₹250 order pays the same ₹50 of delivery and loses about ₹30 before other costs.[^11]
- **AI advice.** OpenAI says over 230 million people ask health questions on ChatGPT each week, and says its health product does not diagnose or treat.[^24] If you're designing one of these, decide where it hands off to a human.

## Metrics that matter

For an e-pharmacy, I'd make the north star, the one number that shows users getting value, **repeat orders delivered correctly and on time**. Pair it with contribution profit per order (what an order leaves after its own costs), because counting orders alone rewards discounting.

```diagram
type: tree
title: Driver tree for an e-pharmacy
tree: |
  Repeat orders delivered correctly and on time
    Customers who order again
      New customers (acquisition cost, first order)
      Share on long-term medicines (refill reminders)
    Orders per customer per month
      Stock availability
      Delivery time
    Correct delivery
      Valid prescription checks
      Wrong-item and returns rate
    Contribution profit per order
      Basket value and generic or own-brand mix
      Minus discount, delivery, packing and support
```

If orders rise while contribution per order falls, check discounts and the share of small baskets before blaming the delivery team. The guardrails are orders with a valid prescription, wrong-drug and fake-medicine complaints, and stock-outs on the top 500 medicines.

Other businesses need other trees. Online consults would track completed consults that solve the problem, hospitals would track profit per occupied bed-day, and a drug launch would track patients still on therapy at month 12. The [primer](#i19-healthcare-pharma-primer) draws each.

## Questions you will get

Seven of these come from candidates, the next two from casebooks, and I've added the last one for practice. The [questions page](#i19-healthcare-pharma-questions) has the full list with a way into each.

1. **"Build a health product for people with obesity, with a daily tracker, food photos, community and dietician links."** Reported at Eli Lilly, PM round 1.[^25] I'd pick one user and one behaviour to change. Then handle the postpartum and disability cases, because the brief raised them.
2. **"Let a user search a department in a hospital app and book a doctor by distance and availability."** Reported at HiLabs, PM round 2.[^26] Model branches, doctors and time slots first, then work out what stops two people booking the same slot.
3. **"How would you stop patients carrying paper files between hospitals?"** Reported at Providence, programme manager round 2.[^27] Check what India's public health record system already links, then find where the hospital fails to connect.
4. **"Design a meditation app for someone who feels anxious."** Reported at Darwinbox, PM2 round 1.[^28] Choose one group and name what causes its anxiety. You'll also need a plan for handing severe cases to someone qualified.
5. **"Work out the break-even time and customer acquisition cost for a calling centre."** Reported at Practo CEO's Office, round 2.[^29] Split fixed from variable cost, then find what one agent contributes a month.
6. **"Why Practo, and why healthcare?"** Reported at Practo CEO's Office, round 4.[^29] Start with a personal link if you have one, then talk about one Practo product you've used and where it loses people.
7. **"Guesstimate the number of healthcare providers."** Reported at HiLabs, PM round 2.[^30] "Provider" could mean several things, so define it, then size doctors, facilities, labs and chemists separately.
8. **"Tata 1mg support tickets about placing orders are rising. Why?"** From the IIM Calcutta casebook.[^31] Find what changed that week in the checkout, payment and release before you look outside.
9. **"Many people consult on Practo but few then order medicines there. Fix it."** From the IIM Ahmedabad prep book.[^32] Follow the prescription from the end of the consult and find the step where it leaves the app.
10. **"Set the north star and guardrails for an e-pharmacy."** Decide what a good order is before you count orders.

## Go deeper

- [Industry primer](#i19-healthcare-pharma-primer): the money flow in full, market figures, the rules step by step, the last 24 months, India against the US and model P&Ls (profit and loss statements).
- [Companies](#i19-healthcare-pharma-companies): a players table, full breakdowns and short cards.
- [Questions and drills](#i19-healthcare-pharma-questions): the full question list with sources and timed drills.
- [Voices and operators](#i19-healthcare-pharma-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 24 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 18 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [theprint.in](https://theprint.in/health/as-govt-cut-health-spends-post-covid-indians-paid-more-out-of-pocket-in-2022-23-reversing-10-yr-trend/2943692/)
[^2]: [pulse.d2cinsider.com](https://pulse.d2cinsider.com/tata-1mg-revenue-climbs-23-to-%E2%82%B92936-crore-in-fy26-continues-path-towards-profitability/)
[^3]: [telanganatoday.com](https://telanganatoday.com/10-minutes-delivery-and-30-second-rx-quick-commerce-platforms-deliver-medicines-triggering-prescription-on-demand-debate)
[^4]: [businesstoday.in](https://businesstoday.in/industry/pharma/story/eli-lillys-mounjaro-faces-pressure-as-semaglutide-generics-gain-ground-in-india-524831-2026-04-09)
[^5]: [kotakneo.com](https://kotakneo.com/news/stocks/apollo-hospitals-q2-fy27-results-shares-in-focus/)
[^6]: [kotakneo.com](https://kotakneo.com/news/stocks/dr-lal-pathlabs-reports-q2-revenue-growth-of-19-percent-and-profit-growth-of-27-percent-with-dividend-declared)
[^7]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/apollo-247-cash-positive-q2-ppt-cmw3fjiog00cc2mph268e8cfw)
[^8]: [sec.gov](https://sec.gov/Archives/edgar/data/0000059478/000005947826000104/q326lillysalesandearningsp.htm)
[^9]: [pulse.d2cinsider.com](https://pulse.d2cinsider.com/cult-fit-achieves-ebitda-profitabilityreports-%e2%82%b91720-crore-revenue-in-fy26-ahead-of-ipo/)
[^10]: [investing.com](https://investing.com/news/company-news/medplus-q2-fy2027-slides-21-revenue-growth-amid-margin-pressure-93CH-4978814)
[^11]: [medianama.com](https://medianama.com/2026/10/223-pharmeasy-fy26-high-margin-businesses/)
[^12]: [yourstory.com](https://yourstory.com/2026/05/tata-1mg-turns-ebitda-positive-across-core-businesses)
[^13]: [lapaasvoice.com](https://lapaasvoice.com/tata-1mg-revenue-nears-%e2%82%b93000-crore-in-fy26-loss-down-to-%e2%82%b9287-crore/)
[^14]: [inc42.com](https://inc42.com/buzz/pharmeasy-parent-api-holdings-fy26-loss-declines-67-yoy-to-₹520-cr/)
[^15]: [kotakneo.com](https://kotakneo.com/news/ipos/pharmeasy-ipo-plans-return-as-parent-api-holdings-becomes-debt-free/)
[^16]: [entrackr.com](https://entrackr.com/exclusive/exclusive-practo-eyes-global-markets-after-6-profitable-quarters-pilots-underway-in-us-9624045)
[^17]: [theweek.in](https://theweek.in/wire-updates/business/2026/10/30/max-healthcare-q2-network-pat-up-10-pc-at-rs-448-cr-rise-in-bed-occupancy-drives-revenues.amp.html)
[^18]: [alphastreet.com](https://alphastreet.com/india/max-healthcare-institute-ltd-maxhealth-q2-2027-earnings-call-transcript/)
[^19]: [scconline.com](https://scconline.com/blog/post/2026/06/17/health-ministry-makes-prescription-mandatory-for-cough-syrups/)
[^20]: [medicaldialogues.in](https://medicaldialogues.in/news/industry/pharma/online-sale-of-medicines-delhi-hc-grants-last-opportunity-4-month-deadline-to-centre-to-frame-policy-126004)
[^21]: [businesstoday.in](https://businesstoday.in/industry/pharma/story/chemists-protest-online-medicine-sales-seek-tighter-regulation-of-e-pharmacies-532550-2026-05-20)
[^22]: [business-standard.com](https://business-standard.com/india-news/sc-flags-a-costly-dose-of-markups-asks-for-16-cap-on-essential-meds-126092901143_1.html)
[^23]: [azbpartners.com](https://azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)
[^24]: [businesstoday.in](https://businesstoday.in/technology/story/openai-and-anthropic-double-down-on-healthcare-as-ai-race-moves-into-medicine-510650-2026-01-13)
[^25]: ISB BTC Handbook 2026, p.76
[^26]: ISB BTC Handbook 2026, p.83
[^27]: ISB BTC Handbook 2026, p.172
[^28]: ISB BTC Handbook 2026, p.104
[^29]: ISB BTC Handbook 2026, p.108
[^30]: ISB BTC Handbook 2026, p.133
[^31]: IIMC PM Casebook 2023-24, p.98
[^32]: IIMA ProdMan PrepBook 2025-26, p.173
