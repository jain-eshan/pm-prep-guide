---
id: i23-retail-fmcg-supply-chain
title: "Retail, FMCG and supply chain"
section: industries
order: 24
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-22
summary: "How goods move from factory to shelf to door, where the margin sits, why stock and failed deliveries decide profit, and the questions you will get."
prereqs: [i00-playbook-system]
group: industries
industry: i23-retail-fmcg-supply-chain
tags: [industry-playbook, retail-fmcg-and-logistics]
---

# Retail, FMCG and supply chain

Read this before any interview at a consumer goods, retail, parcel or supply chain company, or any case about missing stock, failed deliveries or store margins. In 15 minutes you will know who pays at each step, who holds the stock, what PMs here worry about, and the questions you are likely to get. Five depth pages, linked at the end, hold the full research.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## The industry in one screen

- **The job:** move goods from a factory or farm to a person's hands at a price and speed that person will pay. You will work on one of three loops: get the pack onto a shelf, get the order to a door, or get the cash back. FMCG (fast-moving consumer goods, such as soap and biscuits) is the goods side. A kirana is a neighbourhood grocery shop.
- **The money:** margins are richer at the brand and the shipping line, and thin in the middle. Hindustan Unilever (HUL) earned a 22.6% EBITDA margin (operating profit before interest, tax and asset write-downs, as a share of sales) in July to September 2026. The grocery chain DMart earned 7.3% on its stores.[^1][^2]
- **The fight now:** the market was weak in April to June, though the largest maker grew strongly the next quarter. The research firm NIQ put India's FMCG market in April to June 2026 at value up 0.8% and volume down 2.0%. HUL grew volume 7% in July to September; market data for that quarter was not found.[^3][^1] Quick commerce (delivery in minutes) is now 85% of online FMCG, and a distributors' federation has complained about it to the Competition Commission of India (CCI).[^3][^4]
- **Say in an interview:** ask who pays at each step, who holds the stock and for how long, who bears a failure, and which rule or tax can change the price overnight.
- **Anchors:** HUL, DMart, Reliance Retail and Delhivery. Dark stores are in the [quick commerce](#i04-quick-commerce-grocery) brief, online marketplaces in [e-commerce](#i03-ecommerce-marketplaces), cash on delivery and UPI in [payments](#i01-payments-upi), and farm supply in [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech).

## How the money flows

A small pack passes through several paid hands before a shopper buys it. Most of them give credit, so their money is stuck in stock.

```diagram
type: flow
title: Path of a pack from factory to shopper
steps:
  - Brand | Sets the pack size, price point and trade scheme (the discount offered to sellers)
  - Depot and super stockist | Stores stock for a region and splits truckloads into smaller lots
  - Distributor | Buys, gives shops 30 to 60 days of credit and runs delivery vans
  - Kirana or dark store | A kirana sells to walk-in shoppers; a dark store is a small warehouse for online orders
  - Shopper | Pays at the counter or in the app
  - Data | Sales numbers set the next price, pack and scheme
```

| Revenue line | Who pays | What filings and reports show |
|---|---|---|
| Brand margin | Shopper, through the trade | HUL EBITDA margin 22.6%, down 140 basis points (1.4 percentage points), July to September 2026[^1] |
| Distributor spread | Built into the pack price | 3 to 5% margin while giving 30 to 60 days of credit[^5] |
| Store margin | Shopper | DMart standalone EBITDA margin 7.3% against 7.6% a year earlier[^2] |
| Parcel fee | Seller or online platform | Delhivery earns about ₹60 a shipment (calculated), July to September 2026[^6] |
| Sea freight | Importer or exporter | Maersk EBITDA $4.7 billion, about 26% of revenue (calculated), July to September 2026[^7] |
| Membership fee | Shopper, at a warehouse club | Costco collected $1.85 billion in the 16 weeks to 30 August 2026[^8] |

The parcel chain has its own trap. Many Indian orders are cash on delivery (COD): the shopper pays at the door and can refuse. A parcel that goes back to the seller is called return to origin (RTO). In Meesho's IPO filing, COD shipments failed on 24.15% of attempts against 3.61% for prepaid ones, April to September 2025.[^9] One software vendor estimates a failed round trip costs ₹120 to 140, against ₹60 to 70 earned per shipment. Treat that as an estimate, not a filing.[^9]

The one sentence to remember: **margins here are thin in most of the chain, so scale, money stuck in stock and failure rates decide who profits.**

A worked line for a case: take a ₹100 MRP (the printed maximum price) pack with 5% GST (goods and services tax). The price before tax is ₹95.24. After an assumed 12% shop margin and a 4% distributor margin, the brand books about ₹80 (calculated).[^5]

## The players

FY26 is the year to March 2026. July to September 2026 is the second quarter of FY27.

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [HUL](#i23-retail-fmcg-supply-chain-companies~hindustan-unilever) | Brand, sells through distributors and platforms | ₹18,071 crore turnover, Jul to Sep 2026[^1] | Brands, and reach to over 9 million outlets (FY26)[^10] | Margin squeezed by input costs |
| [DMart](#i23-retail-fmcg-supply-chain-companies~dmart-avenue-supermarts) | Owns its stores, low prices every day | 518 stores, Sep 2026[^2] | Owned land and fast payment to suppliers[^11] | Margin slipping; its online arm has pulled back |
| [Reliance Retail](#i23-retail-fmcg-supply-chain-companies~reliance-retail) | Stores, JioMart online and sales to other businesses | 19,947 stores, Sep 2026[^12] | Store network and own brands | Profit down 24.5% to ₹2,619 crore in the quarter[^12] |
| [Delhivery](#i23-retail-fmcg-supply-chain-companies~delhivery) | Parcel and freight network | 325 million parcels, Jul to Sep 2026[^13] | Dense network of sort centres and trucks | Big customers can build their own network |
| [Shadowfax](#i23-retail-fmcg-supply-chain-companies~shadowfax) | Parcel and local delivery using gig riders | 27.1 crore orders, Jul to Sep 2026[^14] | Fast growth | Adjusted EBITDA margin of 5% (profit before some listed costs)[^14] |
| Ekart (Flipkart) | Flipkart's own delivery arm, now open to other brands | ₹13,194 crore revenue, FY26[^15] | Loss cut 98% to ₹26 crore | Revenue down 4.2%; 69% comes from Flipkart[^15] |
| [Porter](#i23-retail-fmcg-supply-chain-companies~porter) | Marketplace for city trucks and two-wheelers | ₹6,650 crore revenue, FY26[^16] | Driver supply | 3.11% EBITDA margin; rivals are entering two-wheeler parcels[^16] |

Full breakdowns: [Hindustan Unilever](#i23-retail-fmcg-supply-chain-companies~hindustan-unilever), [ITC](#i23-retail-fmcg-supply-chain-companies~itc), [Nestle India](#i23-retail-fmcg-supply-chain-companies~nestle-india), [P&G](#i23-retail-fmcg-supply-chain-companies~p-g), [Reliance Retail](#i23-retail-fmcg-supply-chain-companies~reliance-retail), [DMart](#i23-retail-fmcg-supply-chain-companies~dmart-avenue-supermarts), [Costco](#i23-retail-fmcg-supply-chain-companies~costco), [Delhivery](#i23-retail-fmcg-supply-chain-companies~delhivery), [Shiprocket](#i23-retail-fmcg-supply-chain-companies~shiprocket), [Shadowfax](#i23-retail-fmcg-supply-chain-companies~shadowfax), [FedEx](#i23-retail-fmcg-supply-chain-companies~fedex), [Porter](#i23-retail-fmcg-supply-chain-companies~porter), [Maersk and Flexport](#i23-retail-fmcg-supply-chain-companies~maersk-and-flexport) and [Ninjacart](#i23-retail-fmcg-supply-chain-companies~ninjacart). [Short cards](#i23-retail-fmcg-supply-chain-companies~short-cards) for 11 more.

## What PMs here worry about

- **Growth against margin.** HUL grew volume 7% and price about 8% in July to September 2026, yet its EBITDA margin fell 140 basis points.[^1][^17] Price rises covered the extra rupee cost but not the margin percentage, so a pricing tool has to show margin per pack.
- **The cost of each parcel.** Meesho's delivery cost per order fell from ₹55.6 to ₹46.3 between FY23 and FY25.[^18] Routing and address features are judged against that rupee number.
- **Channel conflict.** Shops and distributors say quick commerce undercuts them. The CCI began a preliminary inquiry in June 2025. It has made no finding.[^4] <span class="badge unconfirmed">Unconfirmed</span> No report of a formal investigation was found.
- **Weak stores.** Reliance Retail opened 303 stores and still ended July to September 2026 with 222 fewer.[^12] Choosing sites and stock can matter more than app features.
- **Riders under new rules.** A gig worker qualifies for social security after 90 days with one platform or 120 across several in the previous year.[^19] Platforms pay 1 to 2% of turnover into the fund, within a cap.[^20] Sign-up, day counting and payout screens change.
- **A rule that reprices the shelf.** GST cuts from 22 September 2025 moved soap, shampoo and toothpaste to 5%.[^21] A brand must then choose: cut the price, add grams or keep the saving.

## Metrics that matter

Each model counts something different. A brand watches gross profit per pack after trade discounts, and a store watches sales per square foot a year. For a parcel network, use this north star, the one number that shows users getting value: **contribution from shipments delivered on the promised date** (contribution is what a shipment leaves after its own costs).

```diagram
type: tree
title: Driver tree for a parcel network
tree: |
  Contribution from shipments delivered on promise
    Shipments delivered on promise
      Orders from shippers (the businesses sending parcels)
      First-attempt delivery rate
      On-time rate against the promised date
    Revenue per shipment
      Weight and distance mix
      Cash on delivery fee and added services
    Cost per shipment
      Line haul (trucks between cities, how full they are)
      Sort centre cost per parcel
      Rider cost per hour divided by deliveries per hour
      Return to origin trips
```

Using the tree: Delhivery's revenue per express parcel fell 7.9% to about ₹60.3 (calculated) while its transport margin (parcels and part-load freight together) rose from 4.1% to 6.3%, July to September 2026 against a year earlier.[^6][^22] Cheaper revenue with a better margin points you to the cost branch, such as fuller trucks, though you would check the parcel mix before claiming it.

Guardrails: late deliveries, RTO rate, damage and loss claims, rider earnings and churn, and the share of volume from the three biggest shippers.

## Questions you will get

The [questions page](#i23-retail-fmcg-supply-chain-questions) has them all, with a way into each. Practice marks a prompt from a handbook's list or this guide, not a reported interview.

1. **"A rapid grocery service sees more complaints of 'not getting all the items I ordered'. Find the cause."** Reported: Tesco, Associate PM, round 1.[^23] Way in: walk the order from shelf record to picking, packing and substitution, store by store, before blaming the rider.
2. **"There is an issue with a store's inventory movement. Find the likely causes and the metrics to improve."** Reported: Walmart, Associate PM, round 1.[^24] Way in: ask first whether stock is stuck or running out, since the fixes are opposite.
3. **"PS5 sales on the Walmart app fell after Christmas. Why?"** Reported: Walmart, round 2.[^25] Way in: compare with the same weeks last year before hunting for a bug.
4. **"Ship packages on a fixed budget, with three delivery options of different reliability. Make the most reliable one fit."** Reported: Target, Product Manager, round 2.[^26] Way in: compare cost per parcel delivered on time, then find savings elsewhere in the chain.
5. **"One city gets four delivery stores of 2,000 sq ft (60 to 80 minute delivery), another sixteen of 500 sq ft (10 to 15 minutes). Which model?"** Reported: Myntra, PM.[^27] Way in: total space is equal, so the trade is range against speed, by category.
6. **"Design a dashboard for Walmart managers to monitor the store."** Reported: Microsoft, round 4.[^28] Way in: name the manager's daily decisions, then show only what changes one.
7. **"Below what order value should a delivery charge apply?"** Reported: Myntra, PM, round 3.[^29] Way in: set cost per order against what people abandon at each threshold, then test.
8. **"Cut distribution cost by 20% for a group of Unilever countries and improve servicing."** Casebook transcript of a Unilever interview.[^30] Way in: split the cost into trucks, warehouses and handling, and state your assumptions aloud.
9. **"A logistics company wants business customers to see shipment disruptions sooner. Design the product."** Handbook practice list.[^31] Way in: the user is a planner who needs a short list of parcels to act on, more than a map.
10. **"GST on soap fell from 18% to 5%. Cut the price, add grams or hold the pack price?"** This guide's practice prompt. Way in: start with what the buyer notices at ₹5 and ₹10 price points.

## Go deeper

- [Industry primer](#i23-retail-fmcg-supply-chain-primer): how each model earns, both supply chains step by step, market shares, rules, the last 24 months, model P&Ls and driver trees.
- [Model P&Ls](#i23-retail-fmcg-supply-chain-pnl): unit economics for each business model.
- [Companies](#i23-retail-fmcg-supply-chain-companies): players tables, full breakdowns from HUL to Ninjacart and short cards on the rest.
- [Questions and drills](#i23-retail-fmcg-supply-chain-questions): the question bank with sources, a way into each, reported interview outlines and timed drills.
- [Voices and operators](#i23-retail-fmcg-supply-chain-voices): what chief executives in this industry have said, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 22 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 1 item in this module
As of: 22 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [hul.co.in](https://hul.co.in/news/press-releases/2026/results-for-the-quarter-ended-30th-september-2026/)
[^2]: [goodreturns.in](https://goodreturns.in/news/dmart-q2fy27-results-revenue-jumps-18-4-yoy-net-profit-rises-7-6-to-rs-804-crore-margins-slip-1540585.html)
[^3]: [nielseniq.com](https://nielseniq.com/wp-content/uploads/sites/4/2026/08/NIQ-India-FMCG-Quarterly-Snapshot_Q226-AMJ26.pdf)
[^4]: [business-standard.com](https://business-standard.com/companies/start-ups/cci-conducts-preliminary-probe-into-plaints-against-3-qcom-companies-125061700983_1.html)
[^5]: [kotakneo.com](https://kotakneo.com/investing-guide/insights/fmcg-distributor-disruption-quick-commerce/)
[^6]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/delhivery-transport-margin-q2fy27-ppt-cmvv9c2pq00fl2klzi0sdxqdn)
[^7]: [fruitnet.com](https://fruitnet.com/eurofruit/maersk-reports-strong-q3-growth-driven-by-ocean-segment/273259.article)
[^8]: [247wallst.com](https://247wallst.com/cards/costco-q4-2026-earnings-cost-01m3akd6z57rtsq2hhaynthvrh)
[^9]: [clickpost.ai](https://clickpost.ai/blog/cash-on-delivery-statistics-india)
[^10]: [hul-performance-highlights.hul.co.in](https://hul-performance-highlights.hul.co.in/performance-highlights-fy-2025-2026/stakeholders/customers/)
[^11]: [kotakneo.com](https://kotakneo.com/investing-guide/articles/dmart-500th-store-retail-model/)
[^12]: [devdiscourse.com](https://devdiscourse.com/article/business/3999685-reliance-retail-q2-fy27-revenue-rises-64-to-rs-91716-crore-profit-at-rs-2619-crore)
[^13]: [freepressjournal.in](https://freepressjournal.in/business/delhivery-reports-3066-crore-q2fy27-revenue-ebitda-triples-to-205-crore-pat-at-41-crore)
[^14]: [kotakneo.com](https://kotakneo.com/news/stocks/shadowfax-technologies-shares-react-after-q2-fy27-2027-results/)
[^15]: [inc42.com](https://inc42.com/buzz/ekart-fy26-loss-narrows-by-98-to-%e2%82%b926-cr-despite-a-fall-in-top-line/)
[^16]: [entrackr.com](https://entrackr.com/fintrackr/porters-posts-rs-6650-cr-revenue-in-fy26-profits-jump-4x-12252565)
[^17]: [hdfcsec.com](https://hdfcsec.com/hsl.docs//Hindustan%20Unilever%20-%20Q2FY27%20-%20HSIE-202610290811440204332.pdf)
[^18]: [whalesbook.com](https://whalesbook.com/news/English/transportation/Meesho-Reduces-In-House-Logistics-Use-to-Cut-Costs-Boost-Profit/69fb67d0d27867b982d733d6)
[^19]: [prsindia.org](https://prsindia.org/billtrack/the-social-security-central-rules-2026)
[^20]: [yourstory.com](https://yourstory.com/2025/11/new-labour-codes-aggregators-pay-1-2-turnover-gig-workers-welfare)
[^21]: [static.pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/sep/doc202594628401.pdf)
[^22]: [ng.investing.com](https://ng.investing.com/news/stock-market-news/delhivery-q2-fy27-slides-record-revenue-margins-expand-despite-miss-93CH-2773153)
[^23]: ISB BTC Handbook 2026, p.143
[^24]: ISB BTC Handbook 2026, p.145
[^25]: ISB BTC Handbook 2026, p.160
[^26]: ISB BTC Handbook 2026, p.142
[^27]: ISB BTC Handbook 2026, p.88
[^28]: ISB BTC Handbook 2026, p.101
[^29]: ISB BTC Handbook 2026, p.169
[^30]: XLRI Prometheus PM Casebook 2025, p.186
[^31]: ISB BTC Handbook 2026, p.178
