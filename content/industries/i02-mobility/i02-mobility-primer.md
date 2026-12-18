---
id: i02-mobility-primer
title: "Mobility and ride-hailing: industry primer"
section: industries
order: 3
minutes: 32
level: reference
status: researched-unchecked
as_of: 2026-11-01
summary: "The industry primer research behind the Mobility and ride-hailing brief."
group: industries
industry: i02-mobility
prereqs: [i02-mobility]
related: [i02-mobility-companies, i02-mobility-questions, i02-mobility-voices]
tags: [industry-playbook, mobility]
---

# Mobility and ride-hailing: industry primer

Part of the [Mobility and ride-hailing](#i02-mobility) brief.

Full breakdowns: [Uber](#i02-mobility-companies~uber), [Ola](#i02-mobility-companies~ola), [Rapido](#i02-mobility-companies~rapido), [Namma Yatri and ONDC mobility](#i02-mobility-companies~namma-yatri-and-ondc-mobility) and [Waymo](#i02-mobility-companies~waymo). [Short cards](#i02-mobility-companies~short-cards) for 12 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Before you read anything, spend six minutes writing answers to these. Do not look anything up. Wrong answers are useful, because they show what the primer needs to fix.

1. A rider opens the app and sees a 14 minute wait. List five causes, split into supply side and demand side, and say which one you would check first.
2. Uber charges a 25 percent commission on cabs in India. A rival offers drivers a flat Rs 25 a day. Under what conditions does the rival win, and when does it lose?
3. Cancellations by drivers jump 20 percent in one city in one week. Give a first-hour diagnosis plan with three cuts of the data.
4. Why would Uber partner with Waymo rather than build its own robotaxi? Give one argument for and one against.
5. Estimate ride-hailing trips per day in Bengaluru. State your assumptions out loud.
:::

## Industry primer

### What job the industry does

**The industry sells a vehicle that shows up fast, at a price you can predict, driven by someone you can trust.**

Ride-hailing sells one thing: a vehicle shows up fast, at a price you can predict, driven by someone you can trust. Everything else is detail.

For the rider the job is "get me from A to B without negotiating, waiting on the roadside or worrying about safety". In India, where autos and cabs have a long history of refusals and haggling, the job is even more specific: "stop saying no to me and do not overcharge". For the driver the job is "fill my hours with paid trips and keep most of the money". The driver is a customer too, which is why Ramesh Johari describes the platform as serving two customer groups[^1].

The job also spreads. Once a platform owns the habit of moving people, it adds parcels, food, buses, flights, car rentals and ads. Rapido now lists bike taxis, autos, cabs, parcel, flights and food delivery on one app[^2] (15 May 2026). Uber reports mobility and delivery under one membership. So a "mobility" question is often really a "what is the second product" question.

### How the money works

**A platform keeps a cut of each fare, a flat fee from the driver, or a membership from the rider, and the choice decides who carries the risk of an empty hour.**

The core economics are simple: gross booking minus driver pay minus incentives minus insurance, payments and support equals what the platform keeps. The variation is in how the platform takes its cut.

| Model | Who pays whom | Example and figure | Source |
|---|---|---|---|
| Percentage commission | Rider pays platform, platform pays driver net of a cut | A Delhi driver told Rest of World that Uber still charges 25% on cabs (Apr 2025); Uber has not published its cab commission |[^3] |
| Flat daily fee (SaaS) | Rider pays driver directly, driver pays platform a fixed fee | Uber autos in India: Rs 20 to 40 a day instead of 25 to 40% commission (Feb 2025) |[^4] |
| Subscription plan | Driver buys a 30 day plan | Ola cab drivers: Rs 67 a day plan (Jun 2025, reported via Mint) |[^5] |
| Platform fee on higher take | Platform keeps a large share, covers insurance and support | Lyft: revenue was 33.5% of gross bookings in Q2 2026 (derived from $1,843.5M over $5,504.2M) |[^6] |
| Lower regional take | Platform keeps a smaller share, SE Asia | Grab Mobility revenue was 14.9% of Mobility GMV in Q2 2026 (derived from $331M over $2,214M) |[^7] |
| Membership and ads | Rider pays a subscription; brands pay for placement | Uber ads run-rate above $2.5B, up about 50% (Q2 2026) |[^8] |

Driver pricing is the most visible lever, and the figure below shows how different the daily ask is.

<figure class="chart"><figcaption><b>What a driver pays the app per day, by product and plan (Rs)</b> <em>Rs a day</em><span class="cs"> Namma Yatri: Rs 25 a day for unlimited rides in most states (Rest of World, Aug 2025). Ola cabs: Rs 67 a day on a 30 day plan (Jun 2025). Uber cab Driver Pass: Rs 341 for 72 hours including 18% GST, a Delhi NCR pilot (Inc42, 13 Aug 2025); Rs 114 a day is a division.[^9][^5][^10]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="What a driver pays the app per day, by product and plan (Rs) (Rs a day)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">38</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">75</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">112</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">150</text><text class="ax" x="146" y="60.3" text-anchor="end">Namma Yatri auto</text><rect class="bar s1" x="152" y="29.5" width="81.3" height="52.2"/><text class="vl" x="237.3" y="59.3">25</text><text class="ax" x="146" y="137.0" text-anchor="end">Ola cab</text><rect class="bar s1" x="152" y="106.2" width="218.0" height="52.2"/><text class="vl" x="374.0" y="136.0">67</text><text class="ax" x="146" y="213.7" text-anchor="end">Uber cab pass</text><rect class="bar s1" x="152" y="182.8" width="370.9" height="52.2"/><text class="vl" x="526.9" y="212.7">114</text></svg><div class="cn">An auto, a cab and a cab pass are different products in different cities and months. Read it as the shape of the pricing ladder, not as a like-for-like price war.</div></figure>

Be careful comparing take rates. Uber's UK business-model change moved driver pay into contra-revenue, a roughly $1.1B revenue headwind in Q2 2026 and about 400 basis points on the Mobility revenue margin[^8]. A revenue to gross bookings ratio from Uber (7,363 over 28,988, or 25.4%) therefore does not match last year's. Use segment operating income over gross bookings instead: 2,215 over 28,988, or 7.6% (Q2 2026)[^11].

### Value chain

**Supply, onboarding and trust are the bottlenecks, not the rider app.**

Follow a single trip from the outside in.

1. **Vehicle supply.** Driver-owners, fleet owners who lease to drivers, or the platform's own fleet (BluSmart tried this). In India most supply is a driver who owns one vehicle. The fleet model needs capital, which is where BluSmart broke.
2. **Driver onboarding.** Documents, background checks, vehicle inspection, training. Slow onboarding limits growth. Fast onboarding creates safety risk.
3. **Platform.** Matching, pricing, maps, payments, trust and safety, support.
4. **Demand.** Riders, corporates (Uber for Business), partner apps (Uber in other apps, Lyft inside DoorDash and United) and, increasingly, subscribers.
5. **Enablers.** Maps and ETAs, UPI and cards, insurers, EV charging, telecom, regulators who issue permits.
6. **Adjacent revenue.** Delivery, parcel, ads, rentals, financial products.

The value-chain question that matters for a PM: which step is the bottleneck this month? For most markets it is steps 1 and 2. If drivers are leaving, no growth feature on the rider side helps.

### Path of one ride, and who is paid at each step

**A ride is six hand-offs, and a platform can lose money or trust at any of them.** Read the steps in order, then ask where your product lives.

```diagram
type: flow
title: Path of one auto or cab ride in India
steps:
  - Rider opens the app | Sees a price and an ETA. In Uber's auto flat-fee model the rider later pays the driver directly.
  - Request is matched | The system offers the trip to nearby drivers, and the driver sees fare and distance, or not, depending on the product.
  - Driver accepts and travels to pickup | Cancellations here are the biggest reliability leak, which is why states now fine them.
  - Ride happens | In-trip monitoring, SOS, and share-trip run in the background.
  - Rider pays | Cash or UPI goes straight to the driver in the fee model; the card or wallet route goes through the platform.
  - Platform settles | Commission is netted off, or the driver's daily pass already covered it, and ratings close the loop.
```

```diagram
type: compare
title: Who earns what under the two driver pricing models
left: Commission model
right: Subscription (SaaS) model
rows:
  - Platform earns a share of every fare, so it gains when fares rise | Platform earns a fixed fee a day, so it earns the same on one trip or twenty
  - Driver cost rises with trips, which feels like a tax on hard work | Driver cost is flat, so the first trips of the day pay the fee and the rest are kept
  - Platform can net out incentives, fines and tips in one settlement | Fare goes to the driver directly, so the platform cannot net anything
  - Strong lever to steer trips, since it can change the take by city or hour | Weak lever to steer trips, so it leans on ratings, bans and nudges
  - Tax treatment is established, with GST on commission income | Tax treatment is contested, with a Karnataka ruling asking Rapido to pay 5% GST
```

[inc42.com](https://inc42.com/buzz/exclusive-now-uber-pilots-zero-commission-model-for-cab-drivers)[^9]

Figure 1 shows how large the three big mobility books are in one quarter.

<figure class="chart"><figcaption><b>Mobility gross bookings in one quarter, Uber against Lyft and Grab ($ million)</b> <em>$ million</em><span class="cs"> Gross bookings (GMV for Grab) for the quarter to 30 Jun 2026. Uber is its Mobility segment; Lyft is total gross bookings; Grab is Mobility GMV. The definitions are close but not identical.[^11][^6][^7]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Mobility gross bookings in one quarter, Uber against Lyft and Grab ($ million) ($ million)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">7,500</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">15,000</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">22,500</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">30,000</text><text class="ax" x="146" y="60.3" text-anchor="end">Uber</text><rect class="bar s1" x="152" y="29.5" width="471.5" height="52.2"/><text class="vl" x="627.5" y="59.3">28,988</text><text class="ax" x="146" y="137.0" text-anchor="end">Lyft</text><rect class="bar s1" x="152" y="106.2" width="89.5" height="52.2"/><text class="vl" x="245.5" y="136.0">5,504</text><text class="ax" x="146" y="213.7" text-anchor="end">Grab</text><rect class="bar s1" x="152" y="182.8" width="36.0" height="52.2"/><text class="vl" x="192.0" y="212.7">2,214</text></svg><div class="cn">Uber's mobility book is about 5 times Lyft's and 13 times Grab's (calculated). Scale is local, so the global total hides how close the fights are city by city.</div></figure>

### Market structure and shares

**Scale is local: one global operator, a champion per region, and in India a split between Uber, Rapido and a shrinking Ola.**

| Market | Player and figure | As of | Source |
|---|---|---|---|
| Global | Uber: 3,867M trips in the quarter (all products), 208M monthly active consumers, Mobility gross bookings $28,988M (+22%) | Q2 2026, reported 5 Aug 2026 |[^11] |
| US | Lyft: 262.4M rides (+12%), 30.5M active riders (+17%) | Q2 2026, reported 6 Aug 2026 |[^6] |
| SE Asia | Grab: Mobility GMV $2,214M (+18%), 54M monthly transacting users across On-Demand | Q2 2026 |[^7] |
| China | Didi: core platform daily orders above 55M, GTV RMB 133.9B (+22.2%) | Q2 2026, reported 13 Aug 2026 |[^12] <span class="badge unconfirmed">Unconfirmed</span> |
| India cabs | Uber about 50% of cab hailing | Apr 2025 |[^3] |
| India 2W and 3W | Rapido 31%, Ola 26% | Apr 2025 |[^3] |
| India 4W | Ola share down to 20 to 25% from over 50% two years earlier | Dec 2025 |[^13] |
| India volume | Rapido about 2.5M rides a day; Uber about 800,000 trips a day on average over its 10 years in India (3 billion rides in total) | Apr 2025 |[^3] |
| India open network | Namma Yatri about 190,000 rides a day; Bharat Taxi about 10,000 a day <span class="badge unconfirmed">Unconfirmed</span> | Feb 2026 |[^14] |
| Robotaxi | Waymo: over 500,000 paid rides a week across 15 US metros | Oct 2026 |[^15] |

Two cautions. The India shares are 18 months old and the market has moved, so say "as of April 2025" in an interview. And the research could not confirm a current US share split between Uber and Lyft from an opened source <span class="badge unconfirmed">Unconfirmed</span>.

Structure by region: a winner-takes-most pattern in each city, a regional champion in each region (Grab in SE Asia, Didi in China, Bolt in Europe and Africa), and Uber as the one global operator. Hamilton Helmer's view is that Uber and Lyft have network effects but probably not strong network economies, and that Uber won through a war of attrition and a scale economy tied to specific cities[^16]. Read that as: scale is local, so every city is its own fight.

<figure class="chart"><figcaption><b>Rides a day in India, by app</b> <em>million rides a day</em><span class="cs"> Reported rides a day. Rapido and Uber are from Rest of World, April 2025 (Uber is its average over ten years in India); Namma Yatri and Bharat Taxi are from an Economic Times report of February 2026 that the research could not re-open.[^3][^14] <span class="badge unconfirmed">Unconfirmed</span></span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Rides a day in India, by app (million rides a day)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">0.62</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">1.25</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">1.88</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">2.50</text><text class="ax" x="146" y="50.8" text-anchor="end">Rapido</text><rect class="bar s1" x="152" y="26.6" width="488.0" height="38.8"/><text class="vl" x="644.0" y="49.8">2.50</text><text class="ax" x="146" y="108.2" text-anchor="end">Uber (avg)</text><rect class="bar s1" x="152" y="84.1" width="156.2" height="38.8"/><text class="vl" x="312.2" y="107.2">0.80</text><text class="ax" x="146" y="165.8" text-anchor="end">Namma Yatri</text><rect class="bar s1" x="152" y="141.6" width="37.1" height="38.8"/><text class="vl" x="193.1" y="164.8">0.19</text><text class="ax" x="146" y="223.2" text-anchor="end">Bharat Taxi</text><rect class="bar s1" x="152" y="199.1" width="2.0" height="38.8"/><text class="vl" x="158.0" y="222.2">0.01</text></svg><div class="cn">The dates differ and the open-network figures are unverified <span class="badge unconfirmed">Unconfirmed</span>. Use the chart for order of magnitude, not for share.</div></figure>

Full breakdowns: [Uber](#i02-mobility-companies~uber), [Ola](#i02-mobility-companies~ola), [Rapido](#i02-mobility-companies~rapido), [Namma Yatri and ONDC mobility](#i02-mobility-companies~namma-yatri-and-ondc-mobility) and [Waymo](#i02-mobility-companies~waymo). [Short cards](#i02-mobility-companies~short-cards) for 12 more.

### Rules and regulators

**Ride-hailing is licensed, so a rule change is a product change.** The detail is in the next section, Rules step by step.

Ride-hailing is licensed, so regulation is a product input.

- **Aggregator licences.** Some Ola state licences had expired with renewals pending (May 2026 report)[^17].
- **Autonomous vehicles.** In the US, state permits plus federal safety oversight. NHTSA granted Zoox an exemption on 30 Jul 2026, after which Zoox began paid rides in Las Vegas[^18] <span class="badge unconfirmed">Unconfirmed</span>.

### Rules step by step

**India has no single rulebook for ride-hailing: a central guideline sets the template, each state writes its own licence, and a separate set of labour laws now sits on top.** Read each rule as: what it says, who gains, who loses, and where it stands. Status is as reported on 31 Oct 2026, and several items rest on one news report, so they carry <span class="badge unconfirmed">Unconfirmed</span>.

#### 1. Central template: Motor Vehicle Aggregator Guidelines 2025

The Centre's guidelines allow surge up to 2x base fare, set an off-peak floor of 50% of base, give a driver with their own vehicle at least 80% of the fare, and cap the cancellation penalty at 10% of fare or Rs 100. They require driver health and term cover and passenger cover, and clause 23 lets states permit non-transport motorcycles as aggregator bike taxis[^19]. Riders gain a fairer cancellation rule; platforms gain a higher surge ceiling; drivers gain a floor on their share. States had three months from 2 Jul 2025 to adopt it. Guidelines are advice, not law, so adoption is uneven.

#### 2. Maharashtra Motor Vehicle Aggregator Rules 2026

Maharashtra went further on cancellations. A driver who cancels after accepting pays 10% of fare capped at Rs 100, rising to 50% of fare for cancellations on airport, railway station or hospital trips; a driver more than 10 minutes late adds Rs 100; a rider who cancels without reason pays 5% capped at Rs 100 to the driver[^20]. Aggregators must build an "essential rides" feature, take a state licence renewed every three years, send drivers through a five-day induction, and arrange a replacement ride within 30 minutes in a city or 60 minutes on an intercity trip over 100 km. Registration was due by 1 September (the report gives no year; 2026 is assumed) <span class="badge unconfirmed">Unconfirmed</span>. Riders on critical trips gain; drivers who game cancellations lose; platforms carry a compliance cost. This is the first rule in this research that makes a product feature mandatory.

#### 3. Bike taxis: a state-by-state fight

Bike taxis are legal only where a state says so, and the states disagree. Karnataka's High Court allowed bike taxis with permits on 23 Jan 2026 and the state appealed to the Supreme Court in April 2026[^21]. Delhi has no operating policy: in Aug 2023 the Supreme Court stayed a High Court order that had let Rapido and Uber run until a scheme was notified, and Uber said about 35,000 bike taxis were affected[^22]. That is three years old, so check the current Delhi position before quoting it <span class="badge unconfirmed">Unconfirmed</span>.

Maharashtra is the hardest line. Its Bike Taxi Rules 2025 allow only electric, yellow-painted two-wheelers. Aggregators got 30-day provisional licences in Jul 2025, did not comply, and had them revoked in March 2026. In October 2026 the state reportedly told aggregators to go fully electric within nine months (six for petrol fleets, three more for those with pending applications), rejected a 50:50 petrol and electric mix, and floated a 2% fare levy for a driver welfare fund[^23] <span class="badge unconfirmed">Unconfirmed</span>. In Pune the collector ordered Rapido to suspend bike taxis on 15 Oct 2026, an FIR followed on 16 Oct, and police wrote to Google and Apple asking them to remove the app; Rapido's licence application of 11 Aug is pending, and Rapido's side was not in the report[^24] <span class="badge unconfirmed">Unconfirmed</span>. Likely winners (an inference): electric two-wheeler makers and rental fleets such as Yulu. Likely losers: petrol-bike drivers, who must change vehicles or leave, and Rapido's Maharashtra growth.

#### 4. Labour laws: drivers as platform workers

The four labour codes came into force on 21 Nov 2025. The Code on Social Security lets the Centre ask aggregators to pay 1 to 2% of annual turnover, capped at 5% of what they pay workers, and gives registered gig workers a portable Aadhaar-linked account for health, accident and old-age schemes[^25]. The rate and the scheme detail depend on rules the research could not confirm as final <span class="badge unconfirmed">Unconfirmed</span>. Karnataka went first at state level: its Platform Based Gig Workers (Social Security and Welfare) Act 2025 led to a per-transaction welfare fee notified in Feb 2026, reported as 50 paise to Re 1 depending on category, paid quarterly, with benefit schemes still to be notified[^26] <span class="badge unconfirmed">Unconfirmed</span>. Telangana has an approved draft bill and Rajasthan is reported to be moving. Gain: drivers get a safety net. Loss: platforms get a new cost per ride, which pushes them to raise fares or cut incentives. For a PM, the cost shows up as a line in contribution per trip.

#### 5. Consumer protection and tax

In Sept 2026 the CCPA fined Rapido's operator Rs 10 lakh for dark patterns, including pre-ride tip prompts, a colour-steered price slider and advance payments framed as tips; Uber and Ola examination continues[^27]. On tax, a Karnataka advance ruling said Rapido must pay 5% GST on its subscription model, which Rapido is contesting; Ola earlier paid 5% GST on commission income[^10]. If subscriptions attract GST at the same rate as commission, the tax advantage of the fee model shrinks.

#### 6. App takedown as a regulatory tool

In May 2026 Maharashtra Cyber reportedly used Section 79(3)(b) of the IT Act for a takedown order covering Ola, Uber and Rapido, and in Oct 2026 Pune police asked app stores to remove Rapido[^24] <span class="badge unconfirmed">Unconfirmed</span>. Distribution through an app store is now a regulatory dependency, a point few PMs plan for.

### Feature and product stack

**Each feature below exists to fix one of three leaks: trust, supply or price fairness.** Numbers are the company's own unless marked, and dates are launch or report dates.

| Feature | Who and when | What it does | Limits and numbers | PM question |
|---|---|---|---|---|
| Auto and Moto flat-fee pricing | Uber, Feb 2025 | Driver pays Rs 20 to 40 a day, not a commission[^4] | Rider pays driver directly, so the platform sees less | What do you lose when you cannot see the fare? |
| Driver Pass for cabs | Uber, Aug 2025 pilot | 24 or 72 hour pass, 0% weekly commission; Rs 341 for 72 hours incl. GST[^10] | Delhi NCR only at the time of the report | Who tries it first, and how do you read retention? |
| Women Rider Preference | Uber, Nov 2024 | Women drivers match only with women riders, mainly at night | Over 21,000 trips enabled at launch[^28] | How do you keep wait time low when the supply pool halves? |
| Moto Women | Uber, 12 Dec 2024, Bengaluru | Women-only bike taxis with trip sharing and anonymised numbers | Over 300 women drivers at launch[^29] | How do you recruit women drivers safely at scale? |
| Audio recording and safety preferences | Uber, Nov 2024 | Encrypted trip audio; RideCheck, Share My Trip and recording can switch on for late-night trips | Audio is opened only for a safety report[^28] | When does a safety feature become surveillance? |
| SOS to police | Uber, 2024 | Shares live location and trip details with law enforcement | Live in Telangana; Maharashtra and Uttar Pradesh pending police approval at launch | Who owns the response time, the app or the police? |
| Intercity | Uber, reported Aug 2025 | Outstation cabs | 3,000 routes reported[^10] | How does supply work when the driver must return empty? |
| Multi-product app | Rapido, May 2026 | Bike taxi, auto, cab, parcel, flights, food on one app[^2] | One account, many jobs | Does a bike-taxi habit transfer to food? |
| Ownly | Rapido, Bengaluru | Zero-commission food ordering for restaurants[^30] | Bengaluru first | What replaces commission as revenue? |
| Subscription for drivers | Namma Yatri, from 2023 | Rs 25 a day unlimited, or Rs 3.5 a ride for first 10[^9] | About 190,000 rides a day in more than 15 cities | How does an open app grow without incentives? |
| Uber One | Uber, global | Membership across rides and delivery | Over 50M members, reported 8 May 2026[^31] | What benefit raises frequency, not just discounts? |
| Essential rides | Mandated by Maharashtra 2026 | Protects airport, hospital and rail trips from cancellation | Penalty 50% of fare for a driver cancel | How do you route a rare high-stakes trip? |

Not in the table: pooled and scheduled rides, which this page does not cover for this industry <span class="badge unconfirmed">Unconfirmed</span>.

### Safety and the user segments

**Safety is the first product for women riders, price is the first product for the commuter, and wait time is the first product for everyone.** The segments below say what each user needs, what the platform has built, and what is missing.

**Women riders.** Uber's own survey cited in its 2024 India impact report says 95% of women riders name safety as the top reason to use it and 84% see it as the safest way home[^28]. That is a company survey. The product answers so far are women-preference matching, women-only bike taxis, trip sharing, anonymised phone numbers and driver sensitisation sessions with an NGO. The book also proposes an opt-in night "trust mode" that pairs a woman rider with high-rated or female drivers[^32]. The unsolved piece is supply: you cannot match what you do not have, and women are a small share of drivers.

**Drivers as a segment.** Drivers want predictable earnings, not just a high take. They multi-home, so loyalty is thin; the book flags surge-zone cancellations when drivers shift to a rival with a better fare[^33]. New laws add social security and cancellation rules that touch them directly (see Rules step by step).

**Airport, rail and hospital riders.** The book's airport scenario is a classic demand-supply imbalance: demand rises, drivers avoid the pickup, wait grows. Its suggested levers are targeted incentives and pooled routing[^33]. Maharashtra's rule on higher penalties for cancelled airport, rail and hospital rides is a regulatory fix for the same leak.

**Corporate and business riders.** Uber says business-travel gross bookings rose over 40% in Q2 2026 and that premium business trips earn about 2x bookings and 4x contribution per trip versus UberX[^8]. The book notes corporate fleets lose 20 to 30% of seats to employee no-shows, which inflates cost per head[^33].

**Tier 2 and 3 and rural.** Rapido's co-founder says demand exists in smaller markets but supply is fragmented[^34]. Namma Yatri reports operations in more than 15 cities[^9]. Low density and thin supply make a flat fee attractive here, because incentives cannot buy density in a town of 200,000.

**Seniors, riders with disabilities and children.** The book asks for Uber designed for older riders and for blind riders[^35][^36], and for sizing a kids' ride-hailing market[^37]. The research did not find a launched India product for any of the three in the sources checked, so treat them as design space, not market facts <span class="badge unconfirmed">Unconfirmed</span>. Minors riding alone also raises a licence and liability question the research could not confirm.

**Feature-phone users and non-English readers.** Out of scope for this primer: the sources checked do not cover them, and the [payments and UPI](#i01-payments-upi) brief already covers UPI on feature phones.

### Technology stack

**Matching and pricing are optimisation problems; India adds cash, UPI and an open-network layer.**

Think in six layers: maps and routing, supply and demand forecasting, matching (dispatch), pricing, trust and safety (identity, in-trip monitoring, SOS), and payments. Matching is usually a batched optimisation, not "nearest driver wins": the system pools requests for a few seconds and assigns to minimise total wait. Pricing is a forecast plus an elasticity model, and Ramesh Johari notes that pricing leans heavily on data scientists at the large marketplaces[^38].

India adds two layers. First, UPI and cash: when riders pay drivers directly, the platform loses transaction data and the ability to enforce fares. Uber's move to let riders pay auto drivers in cash or UPI, and to stop showing a final fare, is a product choice with data costs[^4]. Second, the open network layer: ONDC and the Beckn protocol let different rider apps reach different driver apps, so a seller (driver) is not locked to one buyer app.

Autonomy adds a stack of its own: sensors, a driving model, remote assistance, fleet depots for charging and cleaning, and a safety case for regulators. The business then looks like an asset-heavy fleet operator, not a marketplace.

### Demand and supply dynamics and unit economics

**Liquidity is measured in minutes, and buying supply with incentives is the largest controllable cost.**

Liquidity is measured in minutes. Dan Hockenmaier points out that for Uber and Lyft, wait time is the classic liquidity measure, that it falls as you add supply, and that there is a click point around four or five minutes[^39]. His corollary is useful: only acquire supply as far as it improves wait time[^40]. Past that point, extra drivers just earn less per hour and leave.

The unit economics of a trip, in order: fare, then driver payout, then incentives, then payment fees, insurance and support, then contribution. Rapido's FY25 filing shows how big incentives get: Rs 500 crore of captain incentives against Rs 934 crore of operating revenue (FY25, reported Jan 2026)[^41]. Incentives were more than half of revenue. That is what buying supply looks like.

<figure class="chart"><figcaption><b>Rapido FY25: operating revenue against captain incentives (Rs crore)</b> <em>Rs crore</em><span class="cs"> Rapido's FY25 filing, reported Jan 2026: revenue from operations Rs 934 crore and about Rs 500 crore paid to drivers as incentives.[^41][^42]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Rapido FY25: operating revenue against captain incentives (Rs crore) (Rs crore)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">250</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">500</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">750</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">1,000</text><text class="ax" x="146" y="79.5" text-anchor="end">Operating revenue</text><rect class="bar s1" x="152" y="35.2" width="455.8" height="79.0"/><text class="vl" x="611.8" y="78.5">934</text><text class="ax" x="146" y="194.5" text-anchor="end">Captain incentives</text><rect class="bar s1" x="152" y="150.2" width="244.0" height="79.0"/><text class="vl" x="400.0" y="193.5">500</text></svg><div class="cn">Incentives equal about 54% of revenue (500 over 934, calculated). Buying supply is the biggest line after the cost of the trip itself.</div></figure>

Three levers move unit economics:

- **Density.** More requests per square kilometre cuts wait and deadhead miles. Uber says suburban and sparser markets are growing about 1.5x faster than dense ones, which is a density challenge in disguise (Q2 2026)[^8].
- **Utilisation.** Share of a driver's online time spent on a paid trip. Pooling a second product (delivery, parcels) raises it. Dan Hockenmaier also notes that commission per ride is only a couple of dollars, which limits how much a platform can lose to off-platform deals[^43].
- **Mix.** Premium and corporate trips earn more. Uber says premium business-travel trips generate about 2x gross bookings and 4x contribution profit per trip compared with UberX (Q2 2026)[^8].

Demand has hard shape too: commuter peaks, weather, events, airports. A good answer to any supply question names the peak first.

### The last 24 months

**Since 2025 the story is a change of driver pricing model, then state rules, then robots.**

- **Feb 2025.** Uber drops commission for autos in India for a flat daily fee of Rs 20 to 40[^4].
- **Mar 2025.** Sahkar Taxi, a cooperative, introduced by Union Minister Amit Shah[^3].
- **Apr 2025.** Uber reported to have cut cab fares about 40 percent in India per drivers; Rapido and Ola hold 31 and 26 percent of the 2W and 3W markets[^3].
- **Jun 2025.** Ola extends zero commission from autos to cabs[^5].
- **Jul 2025.** MVAG 2025 allows 2x surge and lets states permit bike taxis[^19].
- **Aug 2025.** Uber pilots a zero-commission Driver Pass for cabs in Delhi NCR, a 72 hour pass at Rs 341 including GST[^10].
- **21 Nov 2025.** The four labour codes come into force, including aggregator contributions for gig workers[^25].
- **Dec 2025.** S&P cuts Ola's operating company to CCC-[^13].
- **Jan 2026.** Karnataka HC lets bike taxis operate with permits (23 Jan)[^21].
- **Feb 2026.** Karnataka notifies its gig-worker welfare fee[^26] <span class="badge unconfirmed">Unconfirmed</span>.
- **Feb 2026.** Bharat Taxi launched after a two-month pilot; Waymo raises $16B at a $126B valuation[^14][^44].
- **Mar 2026.** Maharashtra revokes aggregators' provisional bike taxi licences[^23] <span class="badge unconfirmed">Unconfirmed</span>.
- **May 2026.** Rapido raises $240M at $3B; Ola begins an IPO process; Uber puts $330M into its India arm[^34][^17].
- **Aug 2026.** Zoox starts paid rides in Las Vegas (10 Aug); Wayve gets a London licence on Uber's network (5 Aug)[^18] <span class="badge unconfirmed">Unconfirmed</span>[^8].
- **Sept 2026.** CCPA fines Rapido for dark patterns (15 Sep)[^27].
- **Oct 2026.** Alphabet reports Waymo above 500,000 paid rides a week and a goal of 1M by year end (28 Oct)[^15].
- **Oct 2026.** Maharashtra reportedly orders an all-electric bike taxi fleet within nine months (7 Oct report); Pune suspends Rapido bike taxis (15 Oct) and police ask app stores to remove the app (reported 26 Oct)[^24] <span class="badge unconfirmed">Unconfirmed</span>.

### India versus global

**India is a low-fare, cash-and-UPI, multi-homing market regulated state by state.**

The headline difference is price per trip. Uber says a Black trip costs over 15x a Moto trip globally (Q2 2026)[^8]. India sits at the Moto end: bike taxis and autos with a low fare and a very low take. Auto-rickshaws are up to 25 percent of motorised trips in India, according to TechCrunch's Feb 2025 report[^4].

Five other differences:

- **Payment.** Cash and UPI are normal in India, so the platform often does not hold the money.
- **Supply identity.** Drivers multi-home across Uber, Ola, Rapido, Namma Yatri and sometimes a delivery app. Loyalty is thin.
- **Regulation.** Fare caps and state-by-state permits, not one national rule.
- **Open network.** ONDC and Namma Yatri are unusual. Few other countries have a public protocol for mobility. ONDC recorded 5.30M ride-hailing bookings in Dec 2024[^45].
- **Autonomy.** Not near-term for India. The book questions on driverless India are design thought experiments, not market questions[^46].

### Open fights and moats

**Four fights decide the next five years: subscription against commission, the rider's first tap, robot supply, and open networks.**

- **Subscription vs commission.** Zero commission wins driver sign-ups and loses the platform's alignment with trips. If the driver pays a flat fee, the platform earns the same whether the driver completes one trip or twenty, so it must find another way to push quality (ratings, bans, nudges).
- **Rider habit.** Who owns the rider's first tap? Uber is trying to own it through membership (over 50M Uber One members, reported 8 May 2026 after Q1 results)[^31]. Rapido owns it among two-wheeler riders.
- **Robot supply.** Waymo is a competitor and a supplier. Uber says it has about 120,000 AVs committed by partners and over $10B of capital to commit, and that its category share in Los Angeles, San Francisco and Phoenix is higher than a year ago (Q2 2026)[^8]. Waymo is on Uber only in Austin and Atlanta[^18] <span class="badge unconfirmed">Unconfirmed</span>.
- **State rules.** One product cannot launch the same way in Bengaluru, Pune and Delhi. Maharashtra wants electric bike taxis in nine months, Karnataka is in the Supreme Court, and Delhi has no scheme. The question is whether to build for the strictest state or to ship a different app per state.
- **Open network.** Does ONDC make rider apps a commodity? Not yet. Uber's ONDC pact had not been implemented as of April 2025[^3].

Moats ranked by strength: local density, brand and trust, driver tools and earnings certainty, payments and data, and regulatory licence. Network effects here are weaker than they look because drivers multi-home and riders compare apps.

### What PMs worry about

**Driver supply and cancellations come first, then safety, pricing fairness and regulatory risk.**

1. **Driver supply and churn.** First-week and first-month earnings guarantees fix bad first driver experiences, as Dan Hockenmaier notes[^47].
2. **Cancellations.** Driver and rider cancellations kill reliability and punish whoever is waiting.
3. **Safety and trust.** Women riders, night rides, in-trip monitoring.
4. **Pricing fairness.** Surge anger, fare disputes (the Brazil launch case in the book is about fare-review tickets[^48]).
5. **Regulatory risk.** Dark-pattern enforcement means every tip prompt and slider is a legal question.
6. **Leakage.** Rider and driver deal off-platform after the first match. Commission is small per trip, so leakage is limited when the platform adds value on repeat[^43].
7. **Unit economics under cash.** If the platform does not see payment, it cannot net out incentives or fines.

### Metrics with a driver tree

**Rides completed is the north star; wait time and cancellations are the levers.**

The north star for Uber is rides completed (IIMA PrepBook p.46[^49])[^49]. Write it as a tree:

- Rides completed
  - Requests (demand): active riders x requests per rider
    - Active riders: new + retained + resurrected
    - Requests per rider: habit, price, alternatives
  - Request-to-completed conversion (liquidity)
    - Supply availability: online drivers x utilisation
    - Match rate: ETA, distance, product eligibility
    - Non-cancellation: rider cancels, driver cancels, no-shows
  - Quality guardrails: rating, safety incidents, support contacts per 1,000 trips
  - Economics guardrails: take rate, incentive per trip, contribution per trip

For the supply side: online hours, share of hours with a trip, earnings per hour, earnings per trip, 30 day retention, cancellation rate. Whenever you pick a metric in an interview, name the one that could go wrong when you push it (rider conversion up, driver earnings down).

### Strategic questions

**Eight questions an interviewer can ask, each with an India angle.**

1. Should Uber keep a 25 percent commission on cabs in India while competitors go flat fee?
2. Is Rapido's real advantage the product, or cheap two-wheeler supply that will be copied?
3. Can an open network (ONDC, Namma Yatri) win in a metro, or only where incumbents under-serve?
4. If robotaxis reach 1M weekly rides, does Uber's demand-layer strategy work, or do robot owners go direct to riders?
5. How should a platform price a fare it cannot see (cash and UPI direct to driver)?
6. Does BluSmart's collapse prove that owning a fleet is a bad idea, or only that this governance was?
7. What is the right second product for a ride-hailing app that already has the rider's trust: parcel, food, rental, or finance?
8. How should an Indian platform respond to dark-pattern enforcement without losing conversion?

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. Keep 25% commission on cabs or go flat fee (strategy).**
- *Way in.* The interviewer wants to see a pricing model treated as a supply tool, not a fee. Stance: a hybrid, not a copy of the rival and not a defence of 25% everywhere.
- *Breaks down with.* Driver cost per day under each model (gross x take against a fixed fee). Who carries the risk of an empty hour. Adverse selection: a pass attracts high-volume drivers, so commission works as insurance for slow days and the platform's best drivers pay it the least.

**Q2. Is Rapido's edge the product or cheap two-wheeler supply (strategy).**
- *Way in.* This tests moat thinking. The test is whether a rival can buy it in a quarter. Stance: the edge is density, paid for by delivery work; the pricing is copied.
- *Breaks down with.* Wait time as the liquidity measure; utilisation = paid time over online time; copy test = price can be bought, density cannot.

**Q3. Can an open network win a metro or only where incumbents under-serve (strategy).**
- *Way in.* The variable is under-service, not city size. Stance: win segments first (autos, Tier 2 and 3), and play as the supply layer in the end.
- *Breaks down with.* Supply moat against demand moat. An open network owns driver goodwill and protocol neutrality, not riders, and a flat fee gives it no lever to improve driver behaviour.

**Q4. Robotaxis reach 1M weekly rides: demand layer or direct (strategy).**
- *Way in.* Tests supply-and-demand layer economics. Stance: both happen, split by supplier, like hotel chains and online travel agents.
- *Breaks down with.* AV economics = capital cost over utilisation; an idle robot burns money, and an aggregator's value is filling the idle hours.

**Q5. Price a fare you cannot see (strategy).**
- *Way in.* Two problems hide in one: the rider's price and the platform's revenue. Stance: make the fare a promise, and earn from a fee that does not depend on seeing it.
- *Breaks down with.* Observable against unobservable variables. Without the fare you cannot net out incentives or fines, and revenue no longer rises with GMV. Learn price sensitivity from quote-to-request and request-to-accept rates, which stay visible.

**Q6. Does BluSmart prove fleets are a bad idea or only this governance (strategy).**
- *Way in.* Separate product, capital structure and governance. Stance: governance failed, but a fleet leaves almost no room for error.
- *Breaks down with.* Owned-fleet economics = revenue per km x utilisation, less energy, depreciation and financing cost. Governance test: who owns the assets and who operates them.

**Q7. Best second product for a ride app: parcel, food, rental or finance (strategy).**
- *Way in.* Score each on the same criteria rather than picking a favourite. Stance: parcel for riders, finance for drivers, food only where drivers idle, rental last.
- *Breaks down with.* Adjacency scoring and the utilisation lift: second jobs matter because they fill a driver's idle time.

**Q8. Respond to dark-pattern enforcement without losing conversion (strategy).**
- *Way in.* Conversion from a dark pattern is borrowed, and you repay it in complaints, refunds and churn. Stance: measure completed rides and retention, and the trade-off mostly goes away.
- *Breaks down with.* Tap conversion against durable conversion (completed rides per app open, 30-day retention), with complaint and dispute rate as guardrails. The CCPA's 2023 guidelines list 13 named patterns <span class="badge unconfirmed">Unconfirmed</span>.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2026
Cited: 34 web sources, 7 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 22 items in this module
As of: 1 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [Lenny's Podcast, Ramesh Johari, 00:05:53](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=353s)
[^2]: [prosus.com](https://prosus.com/news-insights/2026/prosus-leads-us-dollers-240m-primary-funding-in-rapido-demonstrating-conviction-in-indias-digital-economy)
[^3]: [restofworld.org](https://restofworld.org/2025/uber-india-price-war)
[^4]: [techcrunch.com](https://techcrunch.com/2025/02/19/uber-ditches-commissions-in-favor-of-fees-for-auto-rickshaw-drivers-in-india)
[^5]: [outlookbusiness.com](https://outlookbusiness.com/start-up/news/ola-extends-zero-commission-model-to-cab-drivers-after-autos)
[^6]: [investor.lyft.com](https://investor.lyft.com/news-events-presentations/press-releases/detail/202/lyft-reports-strong-q2-2026-results)
[^7]: [grab.com](https://grab.com/sg/press/others/grab-reports-record-second-quarter-2026-results-raises-full-year-guidance-and-announces-750-million-share-repurchase-program)
[^8]: [s23.q4cdn.com](https://s23.q4cdn.com/407969754/files/doc_earnings/2026/q2/transcript/Uber-Q2-26-Prepared-Remarks.pdf)
[^9]: [restofworld.org](https://restofworld.org/2025/uber-ola-copy-india-zero-commission-ride-hailing-app)
[^10]: [inc42.com](https://inc42.com/buzz/exclusive-now-uber-pilots-zero-commission-model-for-cab-drivers)
[^11]: [investor.uber.com](https://investor.uber.com/news-events/news/press-release-details/2026/Uber-Announces-Results-for-Second-Quarter-2026/default.aspx)
[^12]: [finance.biggo.com](https://finance.biggo.com/news/806884eb-f12d-4346-8047-e6d1d30713a5)
[^13]: [spglobal.com](https://spglobal.com/ratings/en/regulatory/article/-/view/type/HTML/id/3492599)
[^14]: [m.economictimes.indiatimes.com](https://m.economictimes.indiatimes.com/industry/auto/auto-news/bharat-taxi-launch-cooperative-india-ride-hailing-cab-service-zero-surge-key-features/articleshow/127934445.cms)
[^15]: [theguardian.com](https://theguardian.com/technology/2026/oct/28/google-alphabet-q3-earnings-report)
[^16]: [Lenny's Podcast, Hamilton Helmer, 00:26:12](https://www.youtube.com/watch?v=hKq1_KPSqy0&t=1572s)
[^17]: [entrackr.com](https://entrackr.com/news-analysis/ola-consumer-begins-ipo-process-despite-revenue-decline-and-surge-in-losses-11812352)
[^18]: [thechargeport.com](https://thechargeport.com/robotaxi-tracker)
[^19]: [business-standard.com](https://business-standard.com/industry/news/motorbike-taxis-centre-nod-mvag-2025-rapido-uber-welcome-policy-shift-125070200499_1.html)
[^20]: [outlookbusiness.com](https://outlookbusiness.com/news/what-changes-for-ola-uber-rapido-under-maharashtras-new-ride-hailing-rules)
[^21]: [medianama.com](https://medianama.com/2026/04/223-karnataka-files-appeal-bike-taxi-ban-lift-supreme-court)
[^22]: [tribuneindia.com](https://tribuneindia.com/news/delhi/top-court-extends-deadline-on-bike-taxi-aggregator-policy-535173)
[^23]: [business-standard.com](https://business-standard.com/amp/india-news/maharashtra-gives-ola-uber-rapido-9-months-to-go-fully-electric-126100700534_1.html)
[^24]: [medianama.com](https://medianama.com/2026/10/223-pune-police-ask-google-apple-remove-rapido)
[^25]: [outlookbusiness.com](https://outlookbusiness.com/start-up/news/gig-workers-secured-under-new-labour-codes-as-aggregators-must-pay-2-of-turnover)
[^26]: [sarvada.ai](https://sarvada.ai/startups-new-economy-insurance/karnataka-gig-welfare-fee-aggregator-insurance-2026-india)
[^27]: [pib.gov.in](https://pib.gov.in/PressReleaseDetail.aspx?PRID=2310526)
[^28]: [uber.com](https://uber.com/en-IN/newsroom/uber-introduces-new-features-to-elevate-safety)
[^29]: [deccanherald.com](https://deccanherald.com/amp/story/india/karnataka/bengaluru/uber-launches-women-only-bike-taxis-in-bengaluru-3315762)
[^30]: [storyboard18.com](https://storyboard18.com/brand-marketing/rapido-rolls-out-ownly-across-bengaluru-with-zero-commission-model-for-restaurants-91261.htm)
[^31]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/uber-one-crosses-50-million-144305761.html)
[^32]: IIMA ProdMan PrepBook 2025-26, p.249
[^33]: IIMA ProdMan PrepBook 2025-26, p.158
[^34]: [techcrunch.com](https://techcrunch.com/2026/05/15/indian-uber-rival-rapido-raises-240m-at-3b-valuation)
[^35]: ISB BTC Handbook 2026, p.154
[^36]: ISB BTC Handbook 2026, p.125
[^37]: ISB BTC Handbook 2026, p.120
[^38]: [Lenny's Podcast, Ramesh Johari, 00:28:25](https://www.youtube.com/watch?v=BVzTfsUMaK8&t=1705s)
[^39]: [Lenny's Podcast, Dan Hockenmaier, 00:29:19](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1759s)
[^40]: [Lenny's Podcast, Dan Hockenmaier, 00:35:40](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=2140s)
[^41]: [entrackr.com](https://entrackr.com/fintrackr/rapido-joins-rs-1000-cr-income-club-in-fy25-delivery-biz-outpaces-ride-hailing-11014839)
[^42]: [medianama.com](https://medianama.com/2026/01/223-rapido-fy25-revenue-jumps-44-percent-loss-narrows)
[^43]: [Lenny's Podcast, Dan Hockenmaier, 00:57:27](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=3447s)
[^44]: [waymo.com](https://waymo.com/blog/2026/02/waymo-raises-usd16-billion-investment-round)
[^45]: [outlookbusiness.com](https://outlookbusiness.com/start-up/news/ola-uber-challenger-namma-yatri-tops-1-crore-users-amid-tier-23-expansion)
[^46]: ISB BTC Handbook 2026, p.144
[^47]: [Lenny's Podcast, Dan Hockenmaier, 00:22:27](https://www.youtube.com/watch?v=AlTQ6O2qooI&t=1347s)
[^48]: ISB BTC Handbook 2026, p.93
[^49]: IIMA ProdMan PrepBook 2025-26, p.46
