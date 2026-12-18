---
id: i04-quick-commerce-grocery
title: "Quick commerce and grocery"
section: industries
order: 5
minutes: 15
level: playbook
status: spot-checked
as_of: 2026-11-03
summary: "How 10-minute delivery makes money, why orders per store decide it, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i04-quick-commerce-grocery
tags: [industry-playbook, quick-commerce]
---

# Quick commerce and grocery

One candidate was told that Instamart orders in Mumbai had been down for two weeks, and was asked to find the cause and fix it. It's hard to answer that from the app alone, because most of what goes wrong in quick commerce happens in a small warehouse the customer never sees. Give this brief about 15 minutes. You'll get how the money moves, who earns what, what PMs here worry about, and the questions you're likely to face. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** sell to the person who needs something now and doesn't want to go out. They're paying for a promise of time. The shelf is a dark store, a small warehouse customers cannot enter, 1 to 3 km from dense demand with 4,000 to 8,000 items.[^1]
- **The money:** goods margin or commission, ads and brand fees, plus small customer fees that mostly cover the rider. One leader makes a thin profit. In the September 2026 quarter Blinkit earned ₹184 crore of adjusted EBITDA (operating profit before some non-cash costs) on ₹20,940 crore of net order value (orders after discounts), while Instamart lost ₹895 crore.[^2][^3]
- **What's changing:** companies are racing to add stores and to own their stock. Blinkit already owns its inventory, Swiggy plans to move Instamart over by mid Q3 FY27 (the quarter from October to December 2026), and Flipkart and Amazon are adding stores fast.
- **Companies to know:** Blinkit, Swiggy Instamart, Zepto and BigBasket. Food delivery is in the [food delivery](#i05-food-delivery-restaurants) brief.

With a minute to explain quick commerce, I'd talk about orders per store per day, because that decides whether a store covers its costs. The profit comes from ads and a better product mix, and the delivery fee does little. I also wouldn't propose "faster" by default any more, because speed claims now carry legal and safety limits.

## How the money flows

One order goes through six steps in a few minutes, and the delays that matter are mostly inside the store.

```diagram
type: flow
title: Path of a ₹500 order at a dark store
steps:
  - Customer opens the app | Only what the nearest store has in stock is shown
  - Basket | Search, banners and sponsored slots decide what gets added
  - Payment | Mostly UPI; a fee revealed only here is what regulators call a dark pattern
  - Picker | The system sends a path through the shelves
  - Rider | Assigned, picks up and rides the last 1 to 3 km, paid per order
  - Customer | Receives, or raises a refund for a missing or damaged item
```

| Revenue line | Who pays | What filings show |
|---|---|---|
| Margin on goods (inventory model) | Customer | Blinkit now buys and sells, so its reported revenue counts the full goods value[^4] |
| Commission (marketplace model) | Seller or brand | Swiggy says moving Instamart to inventory adds about 0.8 percentage points of contribution margin[^5] |
| Advertising | Brands | Zepto: ₹1,635.73 crore in FY26, 7.2% of operating revenue[^6] |
| Warehousing, packaging, last mile | Brands | Zepto: ₹2,779.84 crore in FY26[^6] |
| Platform fees and subscriptions | Customer | Zepto: ₹564.17 crore of platform services and ₹28.31 crore of subscriptions in FY26[^6] |

**Groceries bring the order, and ads and mix make the profit.** The hard cost is delivery. Zepto's delivery and handling cost was ₹45.74 per order in FY26 (the year to March 2026) against ₹45.80 a year earlier, even as orders roughly doubled.[^6] It falls only if each rider does more orders an hour.

You can work out break-even in one line. With fixed cost F per store per day and contribution c per order (what an order leaves after its own costs), a store breaks even at F divided by c orders. Ads and mix raise c, and density raises orders. No company discloses store-level rent or payback, so say your assumptions out loud in a case.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Blinkit](#i04-quick-commerce-grocery-companies~blinkit) (Eternal) | Owns inventory | 2,751 stores, Sep 2026; net order value ₹20,940 crore in the quarter[^2] | Store density, ad income, habit | The free-delivery line and the speed claim are easy to attack |
| [Swiggy Instamart](#i04-quick-commerce-grocery-companies~swiggy-instamart) | Marketplace, moving to inventory | 1,240 stores; ₹895 crore loss, minus 9.7% of order value before discounts, Jul to Sep 2026[^3] | Swiggy's app reach and riders | Fewer stores, and an unfinished inventory shift |
| [Zepto](#i04-quick-commerce-grocery-companies~zepto) | Dark-store specialist | 1,139 stores, Mar 2026; ₹1,248 crore adjusted loss in Jan to Mar 2026[^7] | Most orders per store of the three | Cost per order barely moved; listing paused[^8] |
| [BigBasket](#i04-quick-commerce-grocery-companies~bigbasket) | Scheduled grocer adding speed | Over 700 stores; consumer arm lost ₹3,073 crore in FY26[^9] | Trust and range in fresh and staples | Slower than the specialists, less capital than the giants |
| [Flipkart Minutes](#i04-quick-commerce-grocery-companies~short-cards) | Marketplace giant adding speed | Over 1,000 stores, Jun 2026[^10] | Already holds the customer; deep pockets | Late, and behind on density |
| [Amazon Now](#i04-quick-commerce-grocery-companies~short-cards) | Same | Over 500 stores, Jun 2026[^10] | Prime base and capital | Fewest stores of the group |

Full breakdowns: [Blinkit](#i04-quick-commerce-grocery-companies~blinkit), [Swiggy Instamart](#i04-quick-commerce-grocery-companies~swiggy-instamart), [Zepto](#i04-quick-commerce-grocery-companies~zepto) and [BigBasket](#i04-quick-commerce-grocery-companies~bigbasket). [Short cards](#i04-quick-commerce-grocery-companies~short-cards) for 9 more.

Blinkit leads on nearly every operating measure, though Zepto has the most orders per store. If you split FY26 orders among the three specialists, Blinkit has about 47%, Zepto 33% and Instamart 21%. That's a calculation from company figures and not a market share study, so describe it that way.[^11]

## What PMs here worry about

- **The promise.** When an order is late, look at the rider and the store before the app. In January 2026 the labour ministry pressed companies to drop the "10-minute" claim.[^12]
- **The shelf.** A stock-out loses the sale and teaches the customer to open a rival. Stock also goes to waste: Blinkit lost about 1.8% of net order value to expiry, damage and loss in the June 2026 quarter.[^13]
- **The fee.** People stop trusting an app that shows a fee late, and Zepto was fined ₹7 lakh for dark patterns in December 2025.[^14] A month earlier it had removed handling and surge fees.[^15]
- **The rider.** Zepto averaged about 222,000 delivery partners a month in FY26, and attrition among its operating staff was 73.2%.[^6][^7] Rider welfare is now written into law and policy.
- **The margin.** Ads pay well, though they can push the basket down. Distributors have also told the competition regulator that a tea pack costing a retailer ₹657 sold for ₹461 on Instamart.[^16]
- **Rules on five fronts.** Labour, food safety, consumer protection, competition and foreign investment rules can each change a product decision. The [primer](#i04-quick-commerce-grocery-primer) goes through them.

## Metrics that matter

The north star, the one number that shows the business working, is **orders per store per day**, paired with contribution per order.

```diagram
type: tree
title: Driver tree for a dark-store network
tree: |
  Contribution per day across the network
    Orders per store per day
      Active customers per catchment
        New customers (acquisition cost, first order)
        Repeat customers (frequency, reactivation)
      Orders per customer per month
        Range, availability, price, delivery promise
      Order success rate
        Stock-outs, cancellations, late orders
    Contribution per order
      Goods margin or commission
      Ad income and brand fees
      Customer fees
      Minus rider, picker, packaging, shrink and discount
```

Guardrails: late-order rate, on-shelf availability, shrink as a share of net order value, complaints per 1,000 orders, rider attrition and the share of sponsored slots. If orders rise on discounts, I'd look at repeat rate at full price and contribution per order before calling it growth. If orders rise and contribution falls, check discounts and rider cost first.

## Questions you will get

Three of these were reported by candidates: the Mumbai one, the Zepto cart one and the Instamart estimate. I've added the last one for practice, and the others come from casebooks and handbooks. The [questions page](#i04-quick-commerce-grocery-questions) has them all, with sources and a way into each.

1. **"Instamart orders in Mumbai are down for two weeks. Find the cause and fix it."** Reported at Gameberry, round 1.[^17] Check which stores and which hours. Then go through stock, riders, weather and a rival's offer before you get to the app.
2. **"Zepto cart additions declined. Give hypotheses and size the revenue lost."** Reported in a round 1.[^18] Split by category, store and new against repeat users. An empty shelf shows up here as a missing add.
3. **"Zepto delivery time breaches are rising in Bengaluru."** From a casebook.[^19] Time each step from order to door, including the last hundred metres at a gate.
4. **"Instamart orders jumped 30% in a week with no campaign."** From a handbook's practice list.[^20] I'd rule out a tracking change first, then look for a rival's outage, weather or a festival.
5. **"Basket value fell 8% while order frequency rose 15%. Is it a problem?"** From the same list.[^20] Smaller baskets still pay a rider each time, so compare contribution per customer per month.
6. **"Instamart wants to add a delivery fee to a free service."** Another practice prompt.[^21] Work out who orders small baskets, what they'd do at a threshold, and whether the fee beats the orders you lose.
7. **"Launch Stories on the Blinkit app."** A handbook sample question.[^22] A shopper in a hurry may not want to browse, so say what job Stories would do before you design it.
8. **"Which segment should Swiggy push among food, Instamart and Genie?"** From a casebook.[^23] Pick the yardstick, such as frequency or margin, before you pick the segment.
9. **"How many orders does Instamart get a day?"** Reported in an interview, per the XLRI casebook.[^24] Take households in the cities served, the share who order and how often, then check the answer against orders per store.
10. **"Should Instamart move to owning its inventory?"** You gain margin and control, and you take on working capital and spoilage. Say which one you'd check first.

## Go deeper

- [Industry primer](#i04-quick-commerce-grocery-primer): the money flow in full, the value chain, market figures, the rules step by step, the last 24 months, India against global, model P&Ls and unit economics.
- [Companies](#i04-quick-commerce-grocery-companies): a players table, full breakdowns of Blinkit, Instamart, Zepto and BigBasket, and short cards on the others.
- [Questions and drills](#i04-quick-commerce-grocery-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i04-quick-commerce-grocery-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- FMS ProdSoc Product Casebook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 15 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 3 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.129
[^2]: [kotakneo.com](https://kotakneo.com/news/stocks/eternal-q2-results-profit-rises-revenue-growth-blinkit-adds-stores/)
[^3]: [swiggy.com](https://swiggy.com/corporate/wp-content/uploads/2026/10/Press-release_Q2FY2027.pdf)
[^4]: [openthemagazine.com](https://openthemagazine.com/business/blinkit-wants-your-whole-shopping-list-can-its-economics-keep-up)
[^5]: [inc42.com](https://inc42.com/buzz/swiggy-to-begin-instamart-inventory-model-transition-eyes-pivot-within-three-quarters)
[^6]: [inc42.com](https://inc42.com/features/zepto-revenue-engine-outrun-quick-commerce-costs)
[^7]: [outlookbusiness.com](https://outlookbusiness.com/corporate/inside-zeptos-updated-drhp-ipo-size-investor-selloff-risks-and-growth-plans)
[^8]: [inc42.com](https://inc42.com/buzz/zepto-to-now-re-attempt-ipo-by-may-2027-report)
[^9]: [indianretailer.com](https://indianretailer.com/news/bigbasket-revenue-reaches-rs-8223-cr-fy26-losses-widen)
[^10]: [techcrunch.com](https://techcrunch.com/2026/06/23/walmart-backed-flipkart-expands-quick-commerce-push-as-amazon-ramps-up-in-india)
[^11]: [outlookbusiness.com](https://outlookbusiness.com/amp/story/corporate/blinkit-widens-quick-commerce-lead-matches-rivals-zepto-and-instamart-combined-in-scale)
[^12]: [techcrunch.com](https://techcrunch.com/2026/01/13/india-reportedly-tells-quick-commerce-firms-to-drop-10-minute-delivery-promise)
[^13]: [in.apparelresources.com](https://in.apparelresources.com/business-news/retail/blinkit-loses-rs-308-cr-inventory-earns-rs-102-cr-profit)
[^14]: [medianama.com](https://medianama.com/2025/12/223-zepto-fined-7-lakh-dark-patterns-ahead-ipo)
[^15]: [businesstoday.in](https://businesstoday.in/amp/tech-today/news/story/zepto-halves-free-delivery-threshold-and-scraps-surge-charges-in-major-pricing-overhaul-500675-2025-11-03)
[^16]: [deccanherald.com](https://deccanherald.com/amp/story/business%2Fcompanies%2Fzomato-swiggy-zepto-face-antitrust-case-over-alleged-deep-discounting-3435149)
[^17]: ISB BTC Handbook 2026, p.79
[^18]: ISB BTC Handbook 2026, p.89
[^19]: IIMB Sigma PM Casebook 2025-26, p.56
[^20]: ISB BTC Handbook 2026, p.183
[^21]: ISB BTC Handbook 2026, p.185
[^22]: ISB BTC Handbook 2026, p.59
[^23]: IIMB Sigma PM Casebook 2025-26, p.86
[^24]: XLRI Prometheus PM Casebook 2025, p.142
