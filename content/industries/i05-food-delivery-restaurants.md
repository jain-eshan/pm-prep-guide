---
id: i05-food-delivery-restaurants
title: "Food delivery and restaurants"
section: industries
order: 6
minutes: 15
level: playbook
status: spot-checked
as_of: 2026-11-04
summary: "How food delivery makes money from commission, fees and ads, what restaurants and riders are pushing back on, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i05-food-delivery-restaurants
tags: [industry-playbook, food-delivery]
---

# Food delivery and restaurants

Zomato asked one candidate how it could go from 60% of Delhi to 70%. To answer something like that you need to know what the customer, the restaurant and the rider each want, and which of them pays when you change something. Reading this takes about 15 minutes. It covers how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get, and the four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** get a hot meal to the door without cooking or travel, and sell a table and a deal to people going out. The platform connects a customer, a kitchen and a rider, and takes a cut.[^1]
- **The money:** commission, customer fees and ads. Both Indian leaders make money on food delivery now. In the September 2026 quarter Eternal's food delivery earned ₹627 crore of adjusted EBITDA (operating profit before some non-cash costs), 5.5% of net order value (orders after discounts and refunds). Swiggy earned ₹341 crore, 3.4% of gross order value (orders before them).[^2][^3] Net and gross are different bases, so I'd compare how each company is trending and leave the two percentages apart.
- **What's changing:** who pays for delivery. Restaurants object to commission of 16 to 30% plus ads and discounts, while Rapido's Ownly charges them nothing and charges the customer a flat fee. Riders are pushing back too, with new labour codes, state gig laws and strikes.
- **Companies to know:** Zomato (part of Eternal), Swiggy, DoorDash and Uber Eats. Ten-minute groceries are in the [quick commerce](#i04-quick-commerce-grocery) brief.

The first point I'd make in an interview is that the thing you're short of is the rider's time at the evening peak. Commission is still the biggest revenue line, but restaurants resist it, so there's more room to grow in platform fees and ads. For new demand, I'd point to cheap meals (Swiggy's Toing app and 99 Store), dining out (Eternal's District, Swiggy's Dineout) and smaller cities.

## How the money flows

An order goes through six steps, and the delays that cost the most are in the kitchen and the wait for a rider.

```diagram
type: flow
title: Path of a ₹400 dinner order
steps:
  - Customer opens the app | Only restaurants that deliver to that address are shown
  - Choose and pay | Menu, offers, platform fee and GST (goods and services tax) before payment
  - Restaurant cooks | A missed accept or long prep is the most common cause of delay
  - Rider assigned | Sometimes two orders are batched
  - Delivery | The last 1 to 5 km with live tracking
  - Rate or dispute | A refund may be deducted from the restaurant
```

| Revenue line | Who pays | What is reported |
|---|---|---|
| Commission | Restaurant | Headline 16 to 30%; the restaurant association cites 25 to 35%[^1] |
| Platform fee | Customer | Eternal's gross platform fees went from ₹213 crore to ₹428 crore in five quarters[^2] |
| Delivery charge | Customer | Flat to slightly down at Eternal, ₹210 crore in the September 2026 quarter[^2] |
| Advertising | Restaurant, brand | Swiggy credits ads for helping lift its take rate (the share of order value it keeps) to 26.1% in July to September 2026[^3] |
| Supplies to restaurants | Restaurant | Eternal's Hyperpure: ₹1,154 crore revenue at a 0.9% margin[^2] |
| Dine-out and events | Customer, restaurant | Eternal's District: ₹3,259 crore net order value, still loss-making[^2] |

If you want one line to remember, **the customer charge moved from "delivery" to a fixed platform fee, and ads are where the platforms push restaurants.**

It looks different from the restaurant's side. An illustrative ₹450 bill earns about ₹54 at the table and ₹17 through an app, because commission, GST on it and paid visibility take about a third. (These are assumptions built on published ratios, not any restaurant's accounts.) Delivery pays when it fills idle kitchen hours: in a slack hour, when rent and staff are already paid, the same order leaves about ₹125.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Zomato](#i05-food-delivery-restaurants-companies~zomato-eternal) (Eternal) | Commission, fees, ads; Hyperpure and District | ₹11,445 crore net order value and 28.0 million monthly customers, Jul to Sep 2026[^2] | Order habit and restaurant catalogue | Commission fights; dine-out still losing |
| [Swiggy](#i05-food-delivery-restaurants-companies~swiggy) | Same, plus Toing, Dineout | ₹10,054 crore gross order value and 19.8 million monthly users, Jul to Sep 2026[^3] | Cheap-meal brands bring new users | Thinner margin than Eternal |
| [Rapido Ownly](#i05-food-delivery-restaurants-companies~short-cards) | No commission, flat customer fee | Claims close to 10% of Bengaluru, about 50,000 orders a day, Aug 2026[^4] | Restaurants prefer the price | No method given for the share; needs riders and volume |
| [Magicpin](#i05-food-delivery-restaurants-companies~short-cards) | Orders on ONDC, the government-backed open network | About 150,000 daily food and logistics orders, company figure, Oct 2024[^5] | Restaurant base in Delhi and Bengaluru | An old, self-reported number |
| [DoorDash](#i05-food-delivery-restaurants-companies~doordash) | US leader with memberships | Net revenue margin 13.6% of order value, Q3 2026[^6] | Membership habit and acquisitions | Labour settlements and rules |
| [Uber Eats](#i05-food-delivery-restaurants-companies~uber-eats) | Rides and delivery in one app | Members are over 70% of delivery bookings[^7] | Cross-selling | DoorDash leads in the US |

Full breakdowns: [Zomato](#i05-food-delivery-restaurants-companies~zomato-eternal), [Swiggy](#i05-food-delivery-restaurants-companies~swiggy), [DoorDash](#i05-food-delivery-restaurants-companies~doordash) and [Uber Eats](#i05-food-delivery-restaurants-companies~uber-eats). [Short cards](#i05-food-delivery-restaurants-companies~short-cards) for 11 more.

Be careful with market share here, because there's no current independent figure for India. The last one is a brokerage note putting Zomato at 58% and Swiggy at 42% for April to June 2024, and the outlet that reported it had not seen the note.[^8]

## What PMs here worry about

- **A restaurant leaving or boycotting.** People open the app for the choice of restaurants. Bengaluru associations threatened a boycott from 15 August 2026 and asked for no automatic refund deductions and no ads without written consent.[^9]
- **Riders at the peak.** Delivery is the highest variable cost. Strikes on 25 and 31 December 2025 pushed peak payouts up.[^10] Eternal reports 736,000 average monthly delivery partners in the September 2026 quarter, though that may not be food only.[^2]
- **Fee backlash.** Zomato's platform fee rose to ₹14.90 before GST in March 2026.[^11] Showing a fee late is also a consumer-protection risk.
- **Rules that change the sums overnight.** There's 18% GST on delivery services from September 2025,[^12] and then labour codes, state gig laws and food-safety display rules.
- **Cheap orders.** A ₹99 meal still needs a rider. Swiggy says short-distance orders (Bolt and 99 Store) are over 25% of its food volume.[^3]
- **Own channels.** Domino's and McDonald's push their own apps to avoid commission, and Domino's has 17.1 million monthly active app users.[^13]

## Metrics that matter

The north star, the one number that shows users getting value, is **orders completed on time per active customer**.

```diagram
type: tree
title: Driver tree for a food delivery platform
tree: |
  Contribution per day in a city
    Orders per day
      Active customers
        New customers (acquisition cost, first order)
        Repeat customers (frequency, reactivation)
      Orders per customer per month
        Selection, price, offers, delivery time
      Order success rate
        Kitchen accept and cancel rate, rider availability, late orders
    Contribution per order
      Commission and fees
      Ad income
      Minus rider cost, discount, refunds, payment cost
```

Guardrails: complaints per 1,000 orders, restaurant churn, rider earnings per hour, refund rate and late-order rate. Contribution per order is what is left after variable costs: 10.3% of net order value at Eternal and 7.7% of gross order value at Swiggy in the September 2026 quarter.[^2][^3] If orders rise and contribution falls, I'd look at rider cost and discounts first.

## Questions you will get

Where a company is named, a candidate reported the question from there. The higher prices, home services and 10-minute ones come from handbooks. The [questions page](#i05-food-delivery-restaurants-questions) has them all, with sources and a way into each.

1. **"Zomato holds 60% of Delhi. How do you reach 70%?"** Reported at Zomato, round 1.[^14] Find which pincodes and occasions you're losing, then fix selection or price there.
2. **"Zomato revenue is down 20%. Find the cause."** Reported at Zynga, round 1.[^15] Revenue is orders times basket times take rate, so start by finding which of the three moved.
3. **"Swiggy's satisfaction score fell from 4.7 to 4."** Reported at Flipkart, round 1.[^16] I'd check the survey itself before anything else, then split by late, wrong and refund complaints.
4. **"Restaurants list higher prices on the app than in the shop."** A handbook prompt.[^17] Before you police it, ask what commission the higher price is covering.
5. **"Improve delivery efficiency for Swiggy."** Reported at Razorpay, round 3.[^18] Break a rider's hour into waiting, riding and idle, and go after the biggest block.
6. **"Add a way to order from several restaurants at once."** Reported at Dream11, round 1.[^19] Who wants this, and what happens when one kitchen is late? I'd answer both before drawing a screen.
7. **"The Swiggy CEO asks you to grow the business 50%."** Reported at WinZo, round 1.[^20] Agree what you're growing and by when, then size new users, frequency and basket.
8. **"Should Swiggy expand into home services?"** A handbook practice prompt.[^21] Say what riders and the app give you that a specialist doesn't have.
9. **"What is the break-even pay for a Swiggy delivery agent?"** Reported at eGovernment Foundations, round 1.[^22] Build it up from orders per hour and contribution per order.
10. **"Launch 10-minute food delivery on Zomato."** A handbook example.[^23] The labour ministry told quick commerce firms to drop the 10-minute claim in January 2026, so ask what time you can keep.

## Go deeper

- [Industry primer](#i05-food-delivery-restaurants-primer): the money in detail, the value chain, market figures, the rules, the last 24 months, India against global, the feature stack and unit economics for four business models.
- [Companies](#i05-food-delivery-restaurants-companies): full breakdowns of Zomato, Swiggy, DoorDash and Uber Eats, and short cards on the rest.
- [Questions and drills](#i05-food-delivery-restaurants-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i05-food-delivery-restaurants-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 13 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 4 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [lapaasvoice.com](https://lapaasvoice.com/india-food-delivery-war-commission-squeeze)
[^2]: [b.zmtcdn.com](https://b.zmtcdn.com/investor-relations/Eternal_Limited_Shareholders_Letter_Q2FY27_Results.pdf)
[^3]: [swiggy.com](https://swiggy.com/corporate/wp-content/uploads/2026/10/Q2-FY2027-Shareholder-letter.pdf)
[^4]: [officechai.com](https://officechai.com/startups/rapidos-ownly-now-has-a-10-share-in-bengalurus-food-delivery-market-report)
[^5]: [outlookbusiness.com](https://outlookbusiness.com/economy-and-policy/magicpin-records-15-times-growth-on-ondc-receives-15-lakh-orders-per-day)
[^6]: [ppc.land](https://ppc.land/doordash-net-income-gains-91-to-466m-in-a-record-quarter)
[^7]: [s23.q4cdn.com](https://s23.q4cdn.com/407969754/files/doc_earnings/2026/q2/transcript/Uber-Q2-26-Prepared-Remarks.pdf)
[^8]: [inc42.com](https://inc42.com/?p=487118)
[^9]: [businesstoday.in](https://businesstoday.in/india/story/bengaluru-restaurants-to-boycott-swiggy-zomato-from-august-15-heres-why-545884-2026-07-29)
[^10]: [outlookbusiness.com](https://outlookbusiness.com/news/zomato-swiggy-offer-increased-payout-to-gig-workers-amid-strike-call-by-unions-on-new-years-eve)
[^11]: [entrepreneurloop.com](https://entrepreneurloop.com/zomato-hikes-platform-fee-19-percent-rs-14-9-per-order)
[^12]: [inc42.com](https://inc42.com/buzz/zomato-swiggy-deliveries-to-get-costlier-with-new-18-gst)
[^13]: [medianama.com](https://medianama.com/2026/06/223-jubilant-foodworks-q4fy26-genai-chatbot-delivery-growth)
[^14]: ISB BTC Handbook 2026, p.106
[^15]: ISB BTC Handbook 2026, p.115
[^16]: ISB BTC Handbook 2026, p.79
[^17]: ISB BTC Handbook 2026, p.23
[^18]: ISB BTC Handbook 2026, p.141
[^19]: ISB BTC Handbook 2026, p.165
[^20]: ISB BTC Handbook 2026, p.161
[^21]: ISB BTC Handbook 2025, p.109
[^22]: ISB BTC Handbook 2026, p.131
[^23]: ISB BTC Handbook 2026, p.59
