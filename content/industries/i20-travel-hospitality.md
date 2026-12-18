---
id: i20-travel-hospitality
title: "Travel and hospitality"
section: industries
order: 21
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-19
summary: "How travel apps, airlines, IRCTC and hotels make money, why flights earn little and hotels earn more, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i20-travel-hospitality
tags: [industry-playbook, travel]
---

# Travel and hospitality

Suppose you're asked to plan MakeMyTrip's next year. A plan that's all about flights would be a weak one, because a travel app keeps a much smaller share of a flight booking than of a hotel booking. This brief takes about 15 minutes, and it's what I'd read before an interview at a travel app, airline, rail or hotel company. It covers how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** turn a trip someone wants into a seat, a berth or a room. All three expire, because an unsold seat or night is gone at departure. Airlines, Indian Railways and hotels own the stock. Online travel agencies (OTAs, apps that sell many suppliers in one place) and stay marketplaces sell it for a fee.
- **The money:** hotels pay far more than flights. MakeMyTrip keeps about 18% on hotels and packages and about 7% on air (calculated).[^1] In July to September 2026, Booking kept 18.0% of gross bookings (total value booked) as revenue, Airbnb 17.6% and Expedia 14.5%, against MakeMyTrip's 8.6% across all lines.[^1] Each company defines these a little differently.[^2][^3][^4] MakeMyTrip's adjusted operating profit (profit before some accounting items) was only 1.7% of US$ 2,724.7 million gross bookings.[^1]
- **What's changing:** airlines want you to book direct and buy extras, apps want to own the traveller, and AI assistants want to come between you and both of them. IndiGo, with 65.4% of domestic passengers in September 2026, spent Rs 107.7 for every Rs 100 of income in July to September 2026, Rs 41.0 of it on fuel.[^5][^6]
- **Companies to know:** MakeMyTrip, ixigo, IRCTC, IndiGo, OYO, Airbnb and Booking.com. UPI and gateways are in the [payments](#i01-payments-upi) brief, cabs and buses in the [mobility](#i02-mobility) brief, and travel insurance in the [wealth and insurance](#i18-wealth-insurance-crypto) brief.

My one-minute version would be that supply is fixed and expires, so whoever controls demand and price near departure wins. An OTA earns little on flights and more on hotels and add-ons. If rail comes up, I'd mention that IRCTC (the Indian Railway Catering and Tourism Corporation, the state's rail ticket seller) has not raised its booking fee since 2019, so it looks to payments, catering and Rail Neer, its bottled water, for growth.[^7]

## How the money flows

When you book a flight, the app is checking a live price against the airline's system. The booking breaks if the price, the payment or the record changes while the traveller is still halfway through.

```diagram
type: flow
title: Path of a flight booking on an Indian OTA
steps:
  - Search and compare | The OTA pulls fares from airline systems and ranks them
  - Fare and add-ons | Seat, bag and meal options, with nothing pre-ticked
  - Passenger details | Names must match the ID, and the total shows taxes and fees
  - Payment | UPI or card, and the OTA bears the gateway cost
  - Ticketing | The airline returns a PNR (booking reference), or the fare has changed and it fails
  - Check-in | Boarding pass from the airline, with refunds through the OTA if the flight changes
```

| Revenue line | Who pays | What the numbers show |
| Revenue line | Who pays | Size, with date |
| Air ticket margin | Airline and traveller | MakeMyTrip: US$ 108.6 million, about 6.6% of air bookings (calculated), in July to September 2026[^8][^1] |
| Hotel and package margin | Hotel and traveller | MakeMyTrip: US$ 116.8 million in the same quarter, on bookings up 19.7% at constant exchange rates[^8][^1] |
| Marketplace commission and fees | Hotel, host or guest | Booking kept about 18.0% of bookings (calculated, before a US$ 900 million charge tied to the US Federal Trade Commission), Expedia 14.5%[^2][^3] |
| Airline ancillaries (paid extras such as seats and bags) | Traveller | IndiGo: about Rs 590 a passenger in July to September 2026, up from Rs 525.[^9] Ancillary revenue in filings divided by passengers gives about Rs 902, so definitions differ[^10] |
| Rail convenience fee | Rail traveller | Rs 15 non-AC and Rs 30 AC, lower by UPI, plus tax. Rs 954 crore in FY25, the year to March 2025[^7][^11] |
| Advertising | Hotel, airline, brand | Booking: US$ 332 million in advertising and other revenue, July to September 2026[^2] |
| Float (money held before suppliers are paid) | Traveller pays early | Airbnb held US$ 7,420 million for customers at 30 September 2026[^12] |

**Air brings the traveller, and hotels and add-ons make the margin.** Keep that in mind whenever a case gives you one blended number for a travel app.

What costs the most is getting a booking and then serving it. At MakeMyTrip, the margin from all segments was about 10.8% of bookings in July to September 2026. Marketing and customer discounts took 5.4%, and adjusted operating profit was 1.7% (calculated from company figures). Its air income follows the number of tickets while payment cost follows the fare, so dearer tickets squeeze each rupee of air margin.[^8]

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [MakeMyTrip](#i20-travel-hospitality-companies~makemytrip) | OTA with Goibibo and redBus | US$ 2,724.7 million gross bookings, July to September 2026[^1] | About 40,000 international hotels contracted directly[^13] | Airlines sell direct; low margin on flights |
| [ixigo](#i20-travel-hospitality-companies~ixigo) | Train-first OTA adding hotels | Rs 5,304.5 crore gross transaction value (total value sold), July to September 2026[^14] | Large train audience and habit | IRCTC sells the same ticket and sets the rules |
| [Cleartrip](#i20-travel-hospitality-companies~cleartrip) | OTA, 80% Flipkart and 20% Adani | Rs 198.3 crore operating revenue, FY26 (year to March 2026)[^15] | Flipkart as parent | Rs 897.5 crore of cashbacks and discounts; Rs 804.7 crore net loss[^15] |
| [IRCTC](#i20-travel-hospitality-companies~irctc) | State rail ticketing and catering | A record 20,06,353 tickets on 7 September 2026[^16] | Monopoly on rail e-ticketing | Flat fee; ticketing revenue up only 1.01% in July to September 2026[^17] |
| [OYO](#i20-travel-hospitality-companies~oyo) (PRISM) | Budget hotels and homes | 24,303 hotels and 1.25 lakh homes, December 2025[^18] | 67.6% of stays booked direct[^18] | A Rs 168.88 crore competition fine, under appeal[^19] |
| [IndiGo](#i20-travel-hospitality-companies~indigo) | Low-cost airline | 65.4% of domestic passengers, September 2026[^20] | Network and frequency | Rs 1,879 crore net loss, July to September 2026[^6] |
| [Airbnb](#i20-travel-hospitality-companies~airbnb) | Home-sharing marketplace | 155.0 million nights and seats booked, July to September 2026[^4] | Home supply; India-origin nights up over 60%[^4] | Local rules and housing-society bans |
| [Booking.com](#i20-travel-hospitality-companies~booking-com) | Global hotel OTA | US$ 54.5 billion gross bookings, July to September 2026[^2] | Scale in hotels and repeat direct users | The traveller's first click is often Google |

Full breakdowns: [MakeMyTrip](#i20-travel-hospitality-companies~makemytrip), [IRCTC](#i20-travel-hospitality-companies~irctc), [Airbnb](#i20-travel-hospitality-companies~airbnb), [Booking.com](#i20-travel-hospitality-companies~booking-com), [OYO](#i20-travel-hospitality-companies~oyo), [IndiGo](#i20-travel-hospitality-companies~indigo), [Ixigo](#i20-travel-hospitality-companies~ixigo), [Cleartrip](#i20-travel-hospitality-companies~cleartrip) and [Expedia](#i20-travel-hospitality-companies~expedia). [Short cards](#i20-travel-hospitality-companies~short-cards) for 9 more.

## What PMs here worry about

- **The broken trip.** IndiGo cancelled about 4,500 flights over roughly ten days in December 2025 and was fined Rs 22.2 crore.[^21][^22] Travellers who booked through an OTA often call the OTA first. Since 26 March 2026, the DGCA (India's aviation regulator) says the airline owns that refund and has 14 working days.[^23]
- **Sudden cost rises.** IndiGo's fuel bill rose 67.2% in July to September 2026, and its CEO said fares had recovered only about 60% of the rise.[^24] If that reaches the traveller as a surcharge late in the booking, it hurts checkout.
- **Slow demand.** Domestic passengers grew only 1.4% in FY26.[^25] MakeMyTrip said industry domestic departures fell 7% in July to September 2026 while fares rose 25% to 30%.[^8]
- **Bots and fair access.** Tatkal (last-minute rail booking) is a race for a fixed number of berths. IRCTC says it deactivated about 3.04 crore user IDs and cut malicious traffic by 55% to 65%.[^16] The trade-off is that each identity check also costs some bookings.
- **Who owns the search.** Google lets users in the US book hotels inside its AI Mode, and the hotel or OTA still takes responsibility for the sale.[^26] If that spreads, I think an app has to be worth keeping for what it does after booking, through changes, support and loyalty.
- **Conduct rules.** The Competition Commission of India (CCI) ordered a probe into IndiGo in February 2026.[^27] In 2022 it fined MakeMyTrip-Goibibo Rs 223.48 crore, partly over parity clauses that stop hotels pricing lower elsewhere, and the company appealed.[^19]

The [primer](#i20-travel-hospitality-primer) covers the rules and their status.

## Metrics that matter

The north star is the one number that shows users getting value. For an OTA, I'd use **adjusted margin per month from travellers who also booked in the previous 12 months**. Adjusted margin is roughly what the OTA keeps from a booking, and a repeat booking suggests the first trip worked.

```diagram
type: tree
title: Driver tree for an online travel agency
tree: |
  Adjusted margin per month from repeat travellers
    Bookings
      Visitors and search-to-book rate
      Share of bookings with a non-air item
    Margin per booking
      Hotel, bus and add-on margin against air
      Payment and support cost per ticket
    Repeat
      Share of travellers booking a second trip
```

Suppose bookings rise and margin falls. Open the middle branch first, and check whether air grew faster than hotels or dearer fares pushed payment cost up.

Good guardrails here are refund time, failed-payment and price-change drop-off, unresolved cases and complaints per 1,000 bookings.

Airlines and hotels need other trees. An airline watches revenue per available seat km against cost per available seat km (one seat flown one km), and load factor, the share of seats filled. IndiGo's was 80.3% in July to September 2026.[^24] A hotel watches RevPAR (revenue per available room), which is the average daily room rate times occupancy. At Lemon Tree, an Indian hotel chain, it was Rs 6,751 times 76.1%, about Rs 5,137, in the same quarter.[^28]

## Questions you will get

The first eight are questions candidates reported. The hotel commission one is from a casebook, and I've added the ixigo one for practice, so its numbers are invented. See the [questions page](#i20-travel-hospitality-questions) for all of them, with sources and a way into each.

1. **"If you were the CEO of MakeMyTrip, what would your strategy be for next year?"** Reported in round 1 for PM-2 (a product manager grade), company not shown.[^29] Fix the goal first, such as profitable growth. Then pick two bets and say what could go wrong with each.
2. **"How would you raise weekly active users for IRCTC?"** Reported at Incedo, PM round 3.[^30] People open IRCTC when they have a trip. Define an active user, then look for a reason to open it between trips.
3. **"Bookings on Booking.com have dropped. Do the root-cause analysis."** Reported at Navi, product round 2.[^31] Check the data, then cut by market, device, supply and price before looking outside.
4. **"Design a loyalty programme for a hotel chain to improve retention."** Reported at Razorpay, PM round 1.[^32] Business and leisure guests want different things, so split them. Cost each reward against the direct bookings it brings in.
5. **"How would you track the performance of the Airbnb app?"** Reported at Navi, PM round 2.[^31] Start from the company's mission, because the candidate who skipped it was marked wrong. Then pick one main measure (such as nights booked) and one for stay quality.
6. **"Estimate Airbnb's annual revenue."** Reported at Media.net, PM round 1.[^33] Multiply nights booked by the nightly price and by the take rate (the share of booking value kept).
7. **"Design a travel product for Facebook."** Reported at Inmobi, PM round 2.[^30] What Facebook has is your friends' data, so I'd pick one traveller and one stage of the trip where that helps.
8. **"Integrate AI into MakeMyTrip."** Reported at ThoughtSpot, PM, as a pre-interview case.[^34] Choose a job where AI beats a search form, and say where it must not guess.
9. **"A hotel chain wants to pay OTAs less commission. How do you keep it as a supplier?"** List what the chain gets for the commission, and which parts it could buy on their own.[^35]
10. **"ixigo flight bookings fell 10% in two weeks while search traffic held."** Since search held, split the funnel after it, then check tracking, fares, payments and supply.

## Go deeper

- [Industry primer](#i20-travel-hospitality-primer): the money flow in full, the value chain, market shares, rules, the last 24 months, India against global, model profit and loss statements.
- [Companies](#i20-travel-hospitality-companies): a players table, full breakdowns of nine companies and short cards on others.
- [Questions and drills](#i20-travel-hospitality-questions): the full question list with sources, a way into each, and drills.
- [Voices and operators](#i20-travel-hospitality-voices): what people who run travel businesses have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 28 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 19 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [stocktitan.net](https://stocktitan.net/sec-filings/MMYT/6-k-make-my-trip-ltd-current-report-foreign-issuer-10ea420a397d.html)
[^2]: [s25.q4cdn.com](https://s25.q4cdn.com/383369491/files/content_files/BKNG-Q3-2026-Earnings-Release.pdf)
[^3]: [sec.gov](https://sec.gov/Archives/edgar/data/0001324424/000132442426000059/earningsrelease-q32026.htm)
[^4]: [sec.gov](https://sec.gov/Archives/edgar/data/0001559720/000119312526449727/d437988dex991.htm)
[^5]: [hotelierbuzz.com](https://hotelierbuzz.com/india-domestic-air-traffic-september-2026-indigo-market-share/)
[^6]: [businessupturn.com](https://businessupturn.com/business/interglobe-aviation-reports-detailed-financial-results-for-q2-fy27/)
[^7]: [medianama.com](https://medianama.com/2025/02/223-irctc-ticketing-revenue-growth-q3-financial-performance/)
[^8]: [fool.com](https://fool.com/earnings/call-transcripts/2026/10/26/makemytrip-mmyt-q2-2027-earnings-call-transcript/)
[^9]: [skift.com](https://skift.com/2026/10/29/indigos-willie-walsh-wants-more-revenue-from-every-passenger/)
[^10]: [travel.economictimes.indiatimes.com](https://travel.economictimes.indiatimes.com/news/research-and-statistics/figures/indigos-q2-net-loss-narrows-to-1879-crore-fuel-costs-surge-67-to-nearly-10000-crore/135401702)
[^11]: [punekarnews.in](https://punekarnews.in/irctc-website-revamp-announced-after-rti-exposes-rs-2619-crore-convenience-fee-earnings/)
[^12]: [sec.gov](https://sec.gov/Archives/edgar/data/0001559720/000155972026000032/abnb-20260930.htm)
[^13]: [tradingkey.com](https://tradingkey.com/news/transcripts/262240188-tradingkey)
[^14]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/ixigo-q2fy27-hotels-07f5514d-4e91-4200-8c6c-09fdcb0990f5)
[^15]: [medianama.com](https://medianama.com/2026/10/223-cleartrip-cashbacks-net-revenue/)
[^16]: [businesstoday.in](https://businesstoday.in/india/story/how-irctc-pulled-a-record-2-million-train-ticket-booking-on-a-single-day-554997-2026-09-11)
[^17]: [indianmasterminds.com](https://indianmasterminds.com/news/irctc-q2-fy27-results-net-profit-revenue-growth-rail-neer-loss-249975/)
[^18]: [inc42.com](https://inc42.com/buzz/oyo-parent-prism-files-updated-drhp-for-%E2%82%B96650-cr-ipo/)
[^19]: [tribuneindia.com](https://tribuneindia.com/news/business/rs-392-cr-penalty-on-makemytrip-oyo-443031/amp)
[^20]: [indianaviationnews.net](https://indianaviationnews.net/home/2026/10/domestic-air-passenger-traffic-falls-6-49-in-september-spicejet-records-highest-cancellation-rate.html)
[^21]: [en.wikipedia.org](https://en.wikipedia.org/wiki/2025_IndiGo_scheduling_crisis)
[^22]: [newsonair.gov.in](https://newsonair.gov.in/dgca-imposes-over-rs-22-crore-fine-on-indigo-airlines-following-large-scale-delays-cancellations-of-flights-last-month/)
[^23]: [scconline.com](https://scconline.com/blog/post/2026/02/27/dgca-new-airline-ticket-refund-rules-2026/)
[^24]: [travelmarketnews.com](https://travelmarketnews.com/indigo-q2-fy27-loss-walsh-fuel-october-2026)
[^25]: [indianaviationnews.net](https://indianaviationnews.net/home/2026/04/indias-domestic-air-passenger-traffic-grows-1-4-pc-to-1677-4-lakh-in-fy26-report.html)
[^26]: [skift.com](https://skift.com/2026/08/27/googles-agentic-hotel-booking-tool-comes-to-ai-mode/)
[^27]: [barandbench.com](https://barandbench.com/amp/story/news/litigation/cci-orders-probe-into-indigo-over-flight-cancellations-fare-surge)
[^28]: [investing.com](https://investing.com/news/company-news/lemon-tree-hotels-q2-fy27-slides-record-quarter-drives-90-profit-surge-93CH-5018608)
[^29]: ISB BTC Handbook 2026, p.93
[^30]: ISB BTC Handbook 2026, p.84
[^31]: ISB BTC Handbook 2026, p.137
[^32]: ISB BTC Handbook 2026, p.90
[^33]: ISB BTC Handbook 2026, p.87
[^34]: ISB BTC Handbook 2025, p.41
[^35]: IIMA ProdMan PrepBook 2025-26, p.142
