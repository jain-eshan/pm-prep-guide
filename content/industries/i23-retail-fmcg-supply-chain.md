---
id: i23-retail-fmcg-supply-chain
title: "Retail, FMCG and supply chain"
section: industries
order: 24
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-22
summary: "How goods move from factory to shelf to door, who earns the margin, why stock and failed deliveries decide profit, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i23-retail-fmcg-supply-chain
tags: [industry-playbook, retail-fmcg-and-logistics]
---

# Retail, FMCG and supply chain

A grocery service is getting more complaints about missing items, and you have to find the cause. That one was asked at Tesco, and you can only answer it if you can picture every pair of hands the goods pass through. This brief covers who pays at each step, who holds the stock, what PMs here worry about, and the questions you're likely to get at a consumer goods, retail, parcel or supply chain company. It takes about 15 minutes, and the five longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** move goods from a factory or farm to a person's hands at a price and speed that person will pay. As a PM you'll work on getting the pack onto a shelf, getting the order to a door, or getting the cash back. FMCG (fast-moving consumer goods, such as soap and biscuits) is the goods side. A kirana is a neighbourhood grocery shop.
- **The money:** margins are richer at the brand and the shipping line, and thin in the middle. Hindustan Unilever (HUL) earned a 22.6% EBITDA margin (operating profit before interest, tax and asset write-downs, as a share of sales) in July to September 2026. The grocery chain DMart earned 7.3% on its stores.[^1][^2]
- **What's changing:** the market was weak in April to June, though the largest maker grew strongly the next quarter. The research firm NIQ put India's FMCG market in April to June 2026 at value up 0.8% and volume down 2.0%, and HUL then grew volume 7% in July to September.[^3][^1] Quick commerce (delivery in minutes) is now 85% of online FMCG, and a distributors' federation has complained about it to the Competition Commission of India (CCI).[^3][^4]
- **Companies to know:** HUL, DMart, Reliance Retail and Delhivery. Dark stores are in the [quick commerce](#i04-quick-commerce-grocery) brief, online marketplaces in [e-commerce](#i03-ecommerce-marketplaces), cash on delivery and UPI in [payments](#i01-payments-upi), and farm supply in [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech).

If someone asked me to explain this industry quickly, I'd follow one pack. I'd say who pays at each step, who holds the stock and for how long, and who bears the cost when a delivery fails. I'd finish with the rule or tax that can change the price overnight.

## How the money flows

A small pack passes through several hands before a shopper buys it, and each of them takes a cut. Most of them give credit, so their money is stuck in stock.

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

| Revenue line | Who pays | Size, with date |
|---|---|---|
| Brand margin | Shopper, through the trade | HUL EBITDA margin 22.6%, down 140 basis points (1.4 percentage points), July to September 2026[^1] |
| Distributor spread | Built into the pack price | 3 to 5% margin while giving 30 to 60 days of credit[^5] |
| Store margin | Shopper | DMart standalone EBITDA margin 7.3% against 7.6% a year earlier[^2] |
| Parcel fee | Seller or online platform | Delhivery earns about ₹60 a shipment (calculated), July to September 2026[^6] |
| Sea freight | Importer or exporter | Maersk EBITDA $4.7 billion, about 26% of revenue (calculated), July to September 2026[^7] |
| Membership fee | Shopper, at a warehouse club | Costco collected $1.85 billion in the 16 weeks to 30 August 2026[^8] |

Parcels have a problem of their own. Many Indian orders are cash on delivery (COD), where the shopper pays at the door and can refuse. A parcel that goes back to the seller is called return to origin (RTO). In Meesho's IPO filing, COD shipments failed on 24.15% of attempts against 3.61% for prepaid ones, April to September 2025.[^9] By one software vendor's estimate, a failed round trip costs ₹120 to 140, against ₹60 to 70 earned per shipment.[^9]

Put together, **margins here are thin in most of the chain, so scale, money stuck in stock and failure rates decide who profits.**

If you need a worked example in a case, take a ₹100 MRP (the printed maximum price) pack with 5% GST (goods and services tax). The price before tax is ₹95.24. After an assumed 12% shop margin and a 4% distributor margin, the brand books about ₹80 (calculated).[^5]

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

- **Growth against margin.** HUL grew volume 7% and price about 8% in July to September 2026, yet its EBITDA margin fell 140 basis points.[^1][^17] Price rises covered the extra rupee cost but not the margin percentage, so I'd want a pricing tool here to show margin per pack.
- **The cost of each parcel.** Meesho's delivery cost per order fell from ₹55.6 to ₹46.3 between FY23 and FY25.[^18] Routing and address features are judged by what they do to that number.
- **Shops against quick commerce.** Shops and distributors say quick commerce undercuts them. The CCI began a preliminary inquiry in June 2025 and has made no finding.[^4]
- **Weak stores.** Reliance Retail opened 303 stores and still ended July to September 2026 with 222 fewer.[^12] Choosing sites and stock can matter more than app features.
- **Riders under new rules.** A gig worker qualifies for social security after 90 days with one platform or 120 across several in the previous year.[^19] Platforms pay 1 to 2% of turnover into the fund, within a cap.[^20] So sign-up, day counting and payout screens all have to change.
- **A rule that reprices the shelf.** GST cuts from 22 September 2025 moved soap, shampoo and toothpaste to 5%.[^21] A brand then has to decide whether to cut the price, add grams or keep the saving.

## Metrics that matter

Each business counts something different. A brand watches gross profit per pack after trade discounts, and a store watches sales per square foot a year. For a parcel network, I'd use this as the north star, the one number that shows users getting value: **contribution from shipments delivered on the promised date** (contribution is what a shipment leaves after its own costs).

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

Delhivery is a good company to try this tree on. Its revenue per express parcel fell 7.9% to about ₹60.3 (calculated) while its transport margin (parcels and part-load freight together) rose from 4.1% to 6.3%, July to September 2026 against a year earlier.[^6][^22] When revenue per parcel falls and the margin improves, look at the cost branch, such as fuller trucks. I'd check the parcel mix before claiming it, though.

Watch late deliveries, RTO rate, damage and loss claims, rider earnings and churn, and the share of volume from the three biggest shippers as guardrails.

## Questions you will get

One to seven were reported by candidates. Eight is from a casebook, nine is from a handbook's practice list, and I've added ten. The [questions page](#i23-retail-fmcg-supply-chain-questions) has them all, with a way into each.

1. **"A rapid grocery service sees more complaints of 'not getting all the items I ordered'. Find the cause."** Reported at Tesco, Associate PM, round 1.[^23] It's easy to blame the rider. Go store by store first, and follow the order from shelf record to picking, packing and substitution.
2. **"There is an issue with a store's inventory movement. Find the likely causes and the metrics to improve."** Reported at Walmart, Associate PM, round 1.[^24] Ask whether stock is stuck or running out, since the fixes are opposite.
3. **"PS5 sales on the Walmart app fell after Christmas. Why?"** Reported at Walmart, round 2.[^25] Compare with the same weeks last year before you go looking for a bug.
4. **"Ship packages on a fixed budget, with three delivery options of different reliability. Make the most reliable one fit."** Reported at Target, Product Manager, round 2.[^26] I'd compare the options on cost per parcel delivered on time, then find the savings elsewhere in the chain.
5. **"One city gets four delivery stores of 2,000 sq ft (60 to 80 minute delivery), another sixteen of 500 sq ft (10 to 15 minutes). Which model?"** Reported at Myntra, PM.[^27] The total space is the same in both, so you're trading range against speed. The answer can differ by category.
6. **"Design a dashboard for Walmart managers to monitor the store."** Reported at Microsoft, round 4.[^28] Name the decisions a manager makes every day, and show only what would change one of them.
7. **"Below what order value should a delivery charge apply?"** Reported at Myntra, PM, round 3.[^29] Set the cost per order against how many people abandon at each threshold, then test it.
8. **"Cut distribution cost by 20% for a group of Unilever countries and improve servicing."** From the XLRI casebook's transcript of a Unilever interview.[^30] Split the cost into trucks, warehouses and handling, and state your assumptions aloud.
9. **"A logistics company wants business customers to see shipment disruptions sooner. Design the product."** The user is a planner, and a short list of parcels to act on will help them more than a map.[^31]
10. **"GST on soap fell from 18% to 5%. Cut the price, add grams or hold the pack price?"** Start with what the buyer notices at ₹5 and ₹10 price points.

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
