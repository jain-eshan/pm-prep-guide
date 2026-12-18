---
id: i03-ecommerce-marketplaces
title: "E-commerce and marketplaces"
section: industries
order: 4
minutes: 15
level: playbook
status: spot-checked
as_of: 2026-11-02
summary: "How online marketplaces make money, why returns and cash on delivery decide the unit economics, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i03-ecommerce-marketplaces
tags: [industry-playbook, e-commerce-and-marketplaces]
---

# E-commerce and marketplaces

"Flipkart electronics sales fell 30% in a month. What do you do?" An associate PM candidate was asked that, and it's typical of e-commerce interviews, where something has gone wrong between the search box and the doorstep and you have to find it. This brief takes about 15 minutes and covers how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** let people who have never met trade with each other. The buyer wants the right item, at the right price, delivered when promised, with an easy way out. The seller wants demand without building a shopfront. The platform sells reach and takes a fee, an ad budget or a margin.[^1]
- **Three business types:** a marketplace lists other people's goods and takes a cut (Meesho, Amazon's third-party business), an inventory model buys and sells its own stock (Amazon's own store, Croma), and an enabler gives merchants tools and leaves them the customer (Shopify). Most large players mix at least two.[^1]
- **The money:** the profit is in seller fees, ads and memberships. In the September 2026 quarter Amazon's own online stores grew 2%, seller services 9% and ads 11%.[^2]
- **What's changing:** companies are competing on price (Meesho, Shopsy), on speed (Amazon Now, Flipkart Minutes) and on trust. New Indian consumer rules start on 1 January 2027,[^3] and AI shopping assistants are a new front door.
- **Companies to know:** Amazon, Flipkart, Meesho, Shopify and Walmart. Fashion and beauty marketplaces are in the [fashion and beauty](#i06-fashion-beauty-d2c) brief.

Asked to sum this industry up, I'd say returns and cash on delivery decide unit economics more than discounts do. Ads bring in the profit, but every extra sponsored slot costs some trust. And since Meesho charges sellers no commission, anyone who suggests copying it has to say what replaces that money.

## How the money flows

An order goes through six steps, and returns and cash on delivery make the last two the most expensive.

```diagram
type: flow
title: Path of a ₹1,000 order to a Tier 3 town
steps:
  - Buyer searches | Sees organic and sponsored results
  - Buyer picks how to pay | UPI, card, EMI or cash on delivery, and the choice already predicts the chance of a return
  - Seller packs | A promise date is set, and a wrong one becomes a complaint
  - Parcel moves | Sort centre, line-haul and local hub carry it to the door
  - Buyer keeps or returns | Every return pays shipping twice
  - Money settles | The platform deducts fees, shipping and ad spend, then pays the seller
```

| Revenue line | Who pays | Example |
|---|---|---|
| Seller fees: commission, fulfilment, shipping | Seller | Amazon's third-party seller services: $46.5B, up 9% in the quarter to 30 Sep 2026[^2] |
| Advertising | Brands and sellers | Amazon ads $19.6B in the same quarter,[^2] Walmart global ads up 38% in the quarter to 31 Jul 2026[^4] |
| Memberships | Buyer | Amazon subscriptions $14.0B[^2] |
| Product margin on own stock | Buyer | Amazon online stores $68.5B, the slowest line[^2] |
| Payments and merchant software | Merchant | Shopify Payments handled $78.1B, 68% of the goods sold on Shopify, in Q2 2026[^5] |

**Goods bring the buyers, and fees and ads make the money.** Look at the table again with that in mind: Amazon's own stores are the biggest line and also the slowest.

In India there are two ways to charge a seller. A commission marketplace takes a referral fee plus fulfilment, shipping and ad fees, so it earns more when prices rise. Meesho and Shopsy take no commission and earn from logistics and ads, so they want volume and cheap parcels. Meesho's marketplace revenue was about 32% of its net merchandise value (the value of orders after returns and cancellations) in the quarter from July to September 2026. That's a ratio worked out from its reported figures, so don't quote it as a commission rate.[^6] Amazon India answered by removing referral fees on eligible items under ₹1,000 from 16 March 2026.[^7]

Here's an invented example of a cash-on-delivery fashion order. The platform earns ₹200 per ₹1,000 and spends ₹135 on shipping, payment handling, packing, discount and support. At a 30% return rate and ₹120 per round trip, returns cost ₹36 and leave ₹29. At 40% they leave ₹17. These aren't any company's numbers, but they show why platforms pay to push buyers to prepaid.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Amazon](#i03-ecommerce-marketplaces-companies~amazon) | Marketplace, own store, Prime, ads | Net sales $201.9B, Q3 2026[^2] | Logistics, Prime, the ad auction | Its own store is the slowest line; late to quick commerce in India |
| [Flipkart](#i03-ecommerce-marketplaces-companies~flipkart) | Marketplace plus wholesale, Myntra, Minutes, Shopsy; Walmart-owned | ₹1.45 lakh crore revenue and ₹8,468 crore loss, FY26 (the year to March 2026)[^8] | Supply depth, festive sales, Walmart's capital | Losses, and a listing reported deferred[^9] |
| [Meesho](#i03-ecommerce-marketplaces-companies~meesho) | Zero-commission marketplace, its Valmo logistics network, ads | 819 million orders and a ₹132 crore loss in the quarter to Sep 2026[^6][^10] | Lowest cost to serve in Tier 3 and beyond | Low basket, thin loyalty, ads still small |
| [Shopify](#i03-ecommerce-marketplaces-companies~shopify) | Subscriptions plus payments; the merchant owns the customer | $115.6B of goods sold, Q2 2026[^5] | Tools, checkout, app ecosystem | Merchants still need traffic from Google, Meta and AI assistants |
| [Walmart](#i03-ecommerce-marketplaces-companies~walmart) | Stores, marketplace, ads, membership; owns Flipkart | E-commerce above $150B, year to Jan 2026[^11] | Stores for pickup and delivery, ads | Thin retail margin |
| [JioMart](#i03-ecommerce-marketplaces-companies~short-cards) | Reliance Retail's grocery and store-delivery layer | Over 3,100 stores in 1,200-plus cities, Jun 2026[^12] | Stores and Jio's customer base | Reliance Retail profit down as digital spend rose[^13] |
| [Tata Neu](#i03-ecommerce-marketplaces-companies~short-cards) | Loyalty app across Tata brands | Tata Digital lost ₹4,974 crore in FY26[^14] | BigBasket, Croma, 1mg and a shared reward coin | Still refocusing |

Full breakdowns: [Amazon](#i03-ecommerce-marketplaces-companies~amazon), [Flipkart](#i03-ecommerce-marketplaces-companies~flipkart), [Meesho](#i03-ecommerce-marketplaces-companies~meesho), [Shopify](#i03-ecommerce-marketplaces-companies~shopify) and [Walmart](#i03-ecommerce-marketplaces-companies~walmart). [Short cards](#i03-ecommerce-marketplaces-companies~short-cards) for 11 more.

Who leads in India depends on what you count. Bernstein put Flipkart at 48% of Indian e-commerce for FY23,[^15] which is old enough that you should say the year. In an interview I'd say Flipkart leads on overall volume, Meesho on orders and users, and Amazon on premium buyers and Prime.

## What PMs here worry about

- **Returns and fraud.** Bringing parcels back eats the margin on fashion. One vendor report, which doesn't explain its method, puts return rates at 25 to 40% on cash on delivery against 12 to 18% prepaid.[^16] Candidates also report being asked how to cut fake products and fake reviews.[^17][^18]
- **Search and catalogue quality.** Wrong categories and broken variants cut conversion without showing up in any one dashboard.[^19]
- **Delivery promise and cost.** Buyers hold you to the date shown at checkout, and a late parcel costs more trust than a slow date shown honestly. Then there's cost. Meesho reportedly cut its cost per delivery from ₹66 to ₹52 over three years.[^20] Its contribution margin was 6.0% of net merchandise value in the September 2026 quarter, so a rupee per parcel matters.[^6]
- **Seller health and ad load.** More sponsored slots lift revenue and can lower purchase intent.[^19] Sellers can also leave quietly: one of the practice questions below has Meesho's supplier retention falling while sign-ups grow.[^21]
- **The 2027 rules.** From 1 January 2027 platforms must show the lowest price of the past 30 days, label sponsored results, disclose the main ranking parameters and show who the seller is.[^3] A product team has to build all of that. The [primer](#i03-ecommerce-marketplaces-primer) goes through each rule.

## Metrics that matter

The north star, the one number that shows users getting value, is **successful orders per active buyer per month**.[^22]

```diagram
type: tree
title: Driver tree for a marketplace
tree: |
  Contribution from successful orders
    Successful orders
      Active buyers
        New buyers (acquisition cost, first-order conversion)
        Returning buyers (frequency, reactivation)
      Orders per buyer
        Selection, price, delivery promise, trust
      Order success rate
        Cancellations, failed deliveries, returns
    Contribution per order
      Take (commission, fees, ads)
      Minus logistics, payment, discount, support
      Minus return and fraud cost
```

For guardrails, I'd watch return rate, cancellation rate, how often the delivery date is met, seller retention at six months, share of sponsored results, and complaints per 1,000 orders. Pair goods value with repeat buyers, because not all of it is equally good.[^23]

When orders fall, check the calendar first, since a festival sale that moves between quarters can look like a drop. Then walk the tree: fewer active buyers, fewer orders each, or more orders failing.

## Questions you will get

Candidates reported seven of these. The supplier retention and referral fee questions come from a handbook's practice bank, and I've added the last one for practice. The [questions page](#i03-ecommerce-marketplaces-questions) has all 41, with sources and a way into each.

1. **"Orders on an e-commerce app have fallen sharply. Find the cause."** Reported in a round 1, and also the handbook's own Flipkart sample.[^24] Settle the definition and the dates, check the sale calendar and tracking, then split the funnel by city tier and new against returning buyers.
2. **"Flipkart electronics sales fell 30% in a month. What do you do?"** Reported in an associate PM round 1.[^25] Phones are a large share of the category, so I'd look at launches and EMI changes before the app.
3. **"Users add to cart but do not check out. Fix it."** Reported in a round 4 on metrics and root cause.[^26] Split by payment method and by the point where they leave, such as a late delivery date or a fee shown only at the end.
4. **"Cut fake products on an e-commerce platform."** Reported; company and round not stated.[^17] Follow one item from supplier to delivery partner to customer, and put a check where the swap can happen.
5. **"Flipkart launches an app for Tier 2 and 3 towns and first-time buyers. Map the journey."** Reported in a round 1, listed under Meesho.[^27] A first order is about trust, so I'd design the return and the payment choice before the home page.
6. **"Should Amazon enter the goods-delivery business?"** Reported in a round 2 on strategy.[^28] Would outside parcels make Amazon's own network cheaper per delivery, and who would it then compete with? Answer those two and you have most of the case.
7. **"Meesho supplier retention has fallen for three quarters while sign-ups grow."** From the practice bank.[^21] Cut by sign-up cohort, then see whether sellers stop getting orders or stop making money.
8. **"Raise seller referral fees by two points in a large category without losing listings."** Also from the practice bank.[^29] Find which sellers can list elsewhere cheaply, and give them something measurable back.
9. **"Should Amazon Ring launch in India?"** Reported in a round 1 on go-to-market.[^30] Pick the buyer and the problem, then size home security spend before you talk about channels.
10. **"Should a value marketplace add quick commerce?"** Ask what the buyer comes to you for. I'd protect price unless one city shows that speed lifts baskets enough to pay for a dark store.

## Go deeper

- [Industry primer](#i03-ecommerce-marketplaces-primer): unit economics for four business models, the value chain, market shares, the 2027 rules step by step, the feature stack, buyers and sellers, the last 24 months, India against global, and the strategic questions.
- [Companies](#i03-ecommerce-marketplaces-companies): a players table, full breakdowns of Amazon, Flipkart, Meesho, Shopify and Walmart, and short cards for eleven more.
- [Questions and drills](#i03-ecommerce-marketplaces-questions): all 41 questions with sources, a way into each, and timed drills.
- [Voices and operators](#i03-ecommerce-marketplaces-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- IIMC PM Casebook 2023-24
- FMS ProdSoc Product Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
Cited: 15 web sources, 1 podcast moment, 1 subscriber article (all in the footnotes)
As of: 2 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.147
[^2]: [sec.gov](https://sec.gov/Archives/edgar/data/0001018724/000101872426000038/amzn-20260930xex991.htm)
[^3]: [india-briefing.com](https://india-briefing.com/news/india-ecommerce-amendment-rules-2026-key-changes-47308.html)
[^4]: [mms.businesswire.com](https://mms.businesswire.com/media/20260819458603/en/2879243/1/Earnings_Release_FY27_Q2.pdf)
[^5]: [ecomcrew.com](https://ecomcrew.com/shopify-q2-2026-earnings)
[^6]: [nsearchives.nseindia.com](https://nsearchives.nseindia.com/corporate/MEESHO_28102026171517_MLshareholdersletter28102026.pdf)
[^7]: [aboutamazon.in](https://aboutamazon.in/news/small-business/amazon-seller-fee-reduction-zero-referral-march-2026)
[^8]: [inc42.com](https://inc42.com/buzz/flipkart-group-fy26-revenue-nears-%e2%82%b91-5-lakh-cr-loss-narrows-to-%e2%82%b98468-cr)
[^9]: [moneycontrol.com](https://moneycontrol.com/news/business/startup/walmart-owned-flipkart-to-defer-ipo-prioritise-profitability-this-financial-year-13920125.html)
[^10]: [inc42.com](https://inc42.com/buzz/meesho-q2-loss-narrows-68-yoy-to-₹132-cr-revenue-jumps-34-yoy)
[^11]: [digitalcommerce360.com](https://digitalcommerce360.com/2026/02/23/walmart-online-sales-ecommerce-ai-q4-fy26)
[^12]: [businesstoday.in](https://businesstoday.in/amp/latest/corporate/story/reliance-agm-2026-reliance-retail-revenue-tops-rs3-7-lakh-crore-store-count-hits-20000-538098-2026-06-19)
[^13]: [retail-insight-network.com](https://retail-insight-network.com/news/reliance-retail-revenue-q1-fy27-revenue)
[^14]: [inc42.com](https://inc42.com/buzz/tata-digital-posts-nearly-%e2%82%b95000-cr-loss-in-fy26-as-bigbasket-bleeds)
[^15]: [outlookbusiness.com](https://outlookbusiness.com/news/flipkart-leads-e-comm-mkt-with-48-share-meesho-fastest-growing-platform-bernstein)
[^16]: [base.com](https://base.com/en-IN/blog/cod-return-rates-by-product-category-in-india-2026-report)
[^17]: ISB BTC Handbook 2026, p.102
[^18]: ISB BTC Handbook 2026, p.156
[^19]: IIMA ProdMan PrepBook 2025-26, p.150
[^20]: [the-ken.com](https://the-ken.com/newsletters/two-by-two/meesho-has-come-a-long-way-how-much-farther-can-it-go) (subscriber article)
[^21]: ISB BTC Handbook 2026, p.184
[^22]: IIMB Sigma PM Casebook 2025-26, p.117
[^23]: [Lenny's Podcast, Sarah Tavel, 00:40:32](https://www.youtube.com/watch?v=H9g4pzcz6Tk&t=2432s)
[^24]: ISB BTC Handbook 2026, p.57
[^25]: ISB BTC Handbook 2026, p.171
[^26]: ISB BTC Handbook 2026, p.127
[^27]: ISB BTC Handbook 2026, p.168
[^28]: ISB BTC Handbook 2026, p.109
[^29]: ISB BTC Handbook 2026, p.186
[^30]: ISB BTC Handbook 2026, p.158
