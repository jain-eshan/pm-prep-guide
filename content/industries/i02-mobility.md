---
id: i02-mobility
title: "Mobility and ride-hailing"
section: industries
order: 3
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-01
summary: "Why wait time and driver supply decide ride-hailing, how Uber, Ola, Rapido, Namma Yatri and Waymo compete, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i02-mobility
tags: [industry-playbook, mobility]
---

# Mobility and ride-hailing

Ride-hailing interviews tend to hand you something that has broken: rides are down, cancellations are up, or there are 500 customers and 100 drivers at an airport. You can't answer any of those well until you know where the drivers come from and who pays them. This brief takes about 15 minutes. It covers how the money moves, who the players are, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** get a vehicle to you fast, at a price you can predict, driven by someone you can trust. The driver is a customer too, so you're serving two groups.[^1]
- **The money:** a rider pays for the trip, and the platform keeps a cut as a commission, a flat fee from the driver or a membership from the rider. Uber's mobility (rides) business made operating income (profit from running the business, before interest and tax) equal to 7.6% of gross bookings (everything riders paid) in April to June 2026.[^2]
- **What's changing:** India is moving from commission to driver subscriptions, a fixed fee for a day or a month,[^3][^4] and the apps are fighting over who owns the rider's habit. Rules are set state by state, and Maharashtra's are the strictest. Globally, the open question is robotaxis, cars that drive themselves.
- **Companies to know:** Uber, Rapido, Ola and Namma Yatri. Drivers share a two-wheeler pool with [food delivery](#i05-food-delivery-restaurants) and [quick commerce](#i04-quick-commerce-grocery). Cash and UPI (India's instant bank transfer system) are covered in [payments](#i01-payments-upi).

My one-minute version would start with the wait. Riders are buying a short wait more than anything else, and what you're usually short of is drivers. So I'd add drivers only as far as they cut the wait.[^5]

## How the money flows

One ride has six steps, and the platform can lose money or the rider's trust at any of them.

```diagram
type: flow
title: Path of one auto or cab ride in India
steps:
  - Rider opens the app | Sees a price and an estimated arrival time
  - Request is matched | Nearby drivers get the offer
  - Driver accepts and drives to pickup | Cancellations here are the biggest reliability leak
  - Ride happens | Safety tools such as trip sharing run in the background
  - Rider pays | Straight to the driver under a flat fee, or through the platform
  - Platform settles | Takes its commission, or has already collected the driver's pass
```

| Revenue line | Who pays | What has been reported |
|---|---|---|
| Commission (a share of each fare) | Comes out of the fare | A Delhi driver said Uber still charged 25% on cabs, April 2025. Uber has not published its cab rate[^6] |
| Flat daily fee | Driver | Uber autos in India: ₹20 to ₹40 a day instead of 25% to 40% commission, February 2025[^3] |
| Subscription plan | Driver | Ola cabs: ₹67 a day on a 30-day plan, June 2025[^4] |
| Membership | Rider | Uber One: over 50 million members, May 2026[^7] |
| Ads | Brands | Uber: above $2.5 billion a year at the April to June 2026 pace[^8] |
| Delivery | Customers and merchants | Rapido: ₹340 crore in FY25 (the year to March 2025)[^9] |

**The pricing model decides who pays for an empty hour.** I'd keep that line ready, because it explains most of the argument about subscriptions. Under commission, the platform earns less when trips dry up. Under a flat fee, it earns the same on one trip or twenty, so the driver carries the risk, and the platform has less control over which trips drivers take.

The largest cost you control is often incentives, the extra money paid to drivers to get or keep them. Rapido paid its captains (its word for drivers) about ₹500 crore in FY25 against ₹934 crore of revenue from operations (income from the business itself), which works out to about 54%.[^9][^10] Its subscription income was ₹275 crore that year, nearly level with commission at ₹277 crore, which fell 23.5%.[^9]

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Uber](#i02-mobility-companies~uber) | Global marketplace; commission and flat fees | $28,988 million mobility gross bookings, up 22%, April to June 2026[^2]; about half of India's cab hailing, April 2025[^6] | Scale, membership, ads | Price pressure and driver anger in India |
| [Rapido](#i02-mobility-companies~rapido) | Bike taxis, autos, cabs and delivery | About 2.5 million rides a day, April 2025[^6] | Cheap two-wheeler supply | Heavy incentives; bike taxi rules; a consumer protection fine |
| [Ola](#i02-mobility-companies~ola) | India cabs on driver subscription | FY25 revenue ₹1,170.9 crore, down about 42% (reported May 2026)[^11] | Known brand | Lost share and cash; S&P rated it CCC-, a high default risk, December 2025[^12] |
| [Namma Yatri](#i02-mobility-companies~namma-yatri-and-ondc-mobility) | Open network app, flat driver fee | About 190,000 rides a day, February 2026[^13] | No commission, driver goodwill | Thin demand; mostly Bengaluru[^14] |
| Bharat Taxi | Driver cooperative, no commission, no surge (peak pricing) | About 10,000 rides a day, February 2026[^13] | Driver-owned, political backing | Very small demand |
| [BluSmart](#i02-mobility-companies~short-cards) | Electric cabs from an owned fleet | In April 2025 the markets regulator, SEBI, alleged founders diverted ₹262 crore of vehicle loans[^15] | Was known for reliability | Governance and capital |
| [Waymo](#i02-mobility-companies~waymo) | Robotaxi | Over 500,000 paid rides a week in 15 US metros, October 2026[^16] | Safety record and a head start | Needs a lot of capital, city by city |

Full breakdowns: [Uber](#i02-mobility-companies~uber), [Ola](#i02-mobility-companies~ola), [Rapido](#i02-mobility-companies~rapido), [Namma Yatri and ONDC mobility](#i02-mobility-companies~namma-yatri-and-ondc-mobility) and [Waymo](#i02-mobility-companies~waymo). [Short cards](#i02-mobility-companies~short-cards) for 12 more.

In India, Ola held 20% to 25% of four-wheelers in December 2025, down from over 50% two years earlier.[^12] In April 2025, Rapido held 31% and Ola 26% of two and three-wheelers.[^6] The market has moved since, so say the month when you quote them.

## What PMs here worry about

- **Driver supply.** Drivers multi-home, meaning they run several apps at once, so they aren't very loyal to any of them. Earnings guarantees in the first week and month are one way to fix a bad start.[^17]
- **Cancellations.** Maharashtra's 2026 rules fine a driver 10% of the fare, capped at ₹100, for cancelling after accepting, and 50% for airport, railway station and hospital trips.[^18]
- **Safety.** In Uber's own survey, published in 2024, 95% of women riders named safety as the top reason to use it. Its women-only matching enabled over 21,000 trips at launch in November 2024, but it also shrinks the pool of drivers who can take a request.[^19]
- **A fair price.** In September 2026 the consumer protection authority fined Rapido's operator ₹10 lakh for dark patterns (screens that push you into a choice), including tip prompts before the ride.[^20]
- **State rules.** You can't launch one product the same way everywhere. Karnataka's High Court allowed bike taxis with permits in January 2026 and the state appealed.[^21] Maharashtra revoked provisional bike taxi licences in March 2026.[^22]
- **The fare you can't see.** When the rider pays the driver directly, the platform can't take incentives or fines out of the payment. It has to steer drivers with ratings, bans and nudges.

The [primer](#i02-mobility-primer) goes through the rules one by one, including labour law and tax.

## Metrics that matter

The north star, the one number that shows users getting value, is **rides completed**.[^23]

```diagram
type: tree
title: Driver tree for rides completed
tree: |
  Rides completed
    Requests (demand)
      Active riders
        New, retained and returned after a break
      Requests per active rider
        Habit, price and other options
    Share of requests that end in a ride
      Drivers available
        Drivers online and the share of their time on a paid trip
      Requests matched
        Arrival time, distance and which vehicles qualify
      Matched rides not cancelled
        Rider cancels, driver cancels and no-shows
```

If rides fall while requests hold, the problem is in the lower half of the tree. I'd check wait time by zone and hour, then which side is cancelling, before touching the rider app. For Uber and Lyft, the wait that matters is around four or five minutes, where the marketplace operator Dan Hockenmaier says things click.[^24]

Guardrails: driver earnings per hour, safety incidents, support contacts per 1,000 trips, take rate (the share of the booking the platform keeps), incentive per trip and contribution per trip (what a trip leaves after its own costs). Be careful comparing take rates, because an accounting change can move reported revenue with no change in rides, as Uber's UK change did in 2026.[^8]

## Questions you will get

All ten below were reported by candidates in handbooks and casebooks. The [questions page](#i02-mobility-questions) has 42, with sources and a way into each. RCA, which you'll see there, means root cause analysis: find why a number moved.

1. **"Uber rides are down 20 percent."** Reported at Amadeus.[^25] Walk from the request to the completed ride and find the step that broke. Then split internal causes from external ones.
2. **"Cancellations are up 20 percent."** Reported from a Microsoft round.[^26] Find out which side is cancelling before anything else.
3. **"Rapido cancellations are down 20 percent."** Reported at HiLabs.[^27] This sounds like good news, but fewer requests can look like an improvement, so check requests and completed rides.
4. **"The ratio of confirmed to requested rides has dropped."** Reported at HiLabs.[^28] I'd check driver supply first, then matching, and the product after that.
5. **"500 customers and 100 drivers at an airport. How do you assign them?"** Reported at Media.net.[^29] Match in batches to cut the total wait, and cap how long any one rider waits.
6. **"Demand surges for a World Cup final in a week and engineering has no time. What do you do?"** Reported at Uber, for a PM role.[^30] You know when the peak is coming and you can't write new code, so use operations and settings.
7. **"Uber versus BluSmart."** Reported at Razorpay.[^31] One owns its cars and the other runs a marketplace of other people's. Compare the two on capital, use of each car, margin and governance.
8. **"Should Uber enter kids ride-hailing? Size the market."** Reported at HiLabs.[^27] Size it step by step, but say early that trust and liability will decide it.
9. **"Launch in a new city and get the first 1,000 drivers."** Reported at Uber.[^32] Start with supply and follow a driver from lead to document check, first trip and week-four retention. Wait time tells you whether it's working.
10. **"Estimate Uber rides a day in Hyderabad."** Reported in an interview, per the ISB handbook.[^33] Go from population to who can use it, how many do and how often, then check against a known figure.

## Go deeper

- [Industry primer](#i02-mobility-primer): the money flow in full, the value chain, market figures, the rules step by step, safety and user segments, the last 24 months, India against global and unit economics.
- [Companies](#i02-mobility-companies): a players table, full breakdowns of Uber, Ola, Rapido, Namma Yatri and Waymo, and short cards on the others.
- [Questions and drills](#i02-mobility-questions): the full question list with a way into each, and timed drills.
- [Voices and operators](#i02-mobility-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2026
Cited: 19 web sources, 4 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 1 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [Lenny's Podcast, Ramesh Johari, 00:05:53](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=353s)
[^2]: [investor.uber.com](https://investor.uber.com/news-events/news/press-release-details/2026/Uber-Announces-Results-for-Second-Quarter-2026/default.aspx)
[^3]: [techcrunch.com](https://techcrunch.com/2025/02/19/uber-ditches-commissions-in-favor-of-fees-for-auto-rickshaw-drivers-in-india)
[^4]: [outlookbusiness.com](https://outlookbusiness.com/start-up/news/ola-extends-zero-commission-model-to-cab-drivers-after-autos)
[^5]: [Lenny's Podcast, Dan Hockenmaier, 00:35:40](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=2140s)
[^6]: [restofworld.org](https://restofworld.org/2025/uber-india-price-war)
[^7]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/uber-one-crosses-50-million-144305761.html)
[^8]: [s23.q4cdn.com](https://s23.q4cdn.com/407969754/files/doc_earnings/2026/q2/transcript/Uber-Q2-26-Prepared-Remarks.pdf)
[^9]: [entrackr.com](https://entrackr.com/fintrackr/rapido-joins-rs-1000-cr-income-club-in-fy25-delivery-biz-outpaces-ride-hailing-11014839)
[^10]: [medianama.com](https://medianama.com/2026/01/223-rapido-fy25-revenue-jumps-44-percent-loss-narrows)
[^11]: [entrackr.com](https://entrackr.com/news-analysis/ola-consumer-begins-ipo-process-despite-revenue-decline-and-surge-in-losses-11812352)
[^12]: [spglobal.com](https://spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3492599)
[^13]: [m.economictimes.indiatimes.com](https://m.economictimes.indiatimes.com/industry/auto/auto-news/bharat-taxi-launch-cooperative-india-ride-hailing-cab-service-zero-surge-key-features/articleshow/127934445.cms)
[^14]: [angelone.in](https://angelone.in/news/market-updates/namma-yatri-s-milestone-100-million-rides-power-1-600-crore-for-drivers)
[^15]: [downtoearth.org.in](https://downtoearth.org.in/air/what-blusmart-got-wrongand-right)
[^16]: [theguardian.com](https://theguardian.com/technology/2026/oct/28/google-alphabet-q3-earnings-report)
[^17]: [Lenny's Podcast, Dan Hockenmaier, 00:22:27](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1347s)
[^18]: [outlookbusiness.com](https://outlookbusiness.com/news/what-changes-for-ola-uber-rapido-under-maharashtras-new-ride-hailing-rules)
[^19]: [uber.com](https://uber.com/en-IN/newsroom/uber-introduces-new-features-to-elevate-safety)
[^20]: [pib.gov.in](https://pib.gov.in/PressReleaseDetail.aspx?PRID=2310526)
[^21]: [medianama.com](https://medianama.com/2026/04/223-karnataka-files-appeal-bike-taxi-ban-lift-supreme-court)
[^22]: [business-standard.com](https://business-standard.com/amp/india-news/maharashtra-gives-ola-uber-rapido-9-months-to-go-fully-electric-126100700534_1.html)
[^23]: IIMA ProdMan PrepBook 2025-26, p.46
[^24]: [Lenny's Podcast, Dan Hockenmaier, 00:29:19](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1759s)
[^25]: ISB BTC Handbook 2026, p.123
[^26]: ISB BTC Handbook 2026, p.100
[^27]: ISB BTC Handbook 2026, p.120
[^28]: ISB BTC Handbook 2026, p.121
[^29]: ISB BTC Handbook 2026, p.86
[^30]: ISB BTC Handbook 2026, p.74
[^31]: ISB BTC Handbook 2026, p.141
[^32]: XLRI Prometheus PM Casebook 2025, p.183
[^33]: ISB BTC Handbook 2026, p.137
