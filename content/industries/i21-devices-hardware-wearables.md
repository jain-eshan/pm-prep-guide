---
id: i21-devices-hardware-wearables
title: "Devices, hardware and wearables"
section: industries
order: 22
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-20
summary: "How phones, watches, rings and smart speakers make money, why memory chip costs changed 2026, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i21-devices-hardware-wearables
tags: [industry-playbook, devices]
---

# Devices, hardware and wearables

Once a phone or a watch has shipped, you can't change the parts in it. That's the biggest difference between a device interview and an app interview, whether you're asked to price a smart speaker, design a fridge for the blind or explain a jump in returns. In about 15 minutes this brief takes you through how the money moves, what PMs here worry about, and the questions you're likely to get at a phone, wearable or smart-home company. The five longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** sell a box with sensors and a screen once, then keep the owner. The phone is the hub. The watch, ring and earbuds collect heart rate, sleep and movement. Speakers and e-readers are often sold close to cost to build a shopping or subscription habit.
- **The money:** it depends on who owns the platform (the operating system, store and services). Apple's gross margin (the share of sales left after the cost of making and delivering) was 47.9% across the company in the September 2026 quarter, about 1 point of it from tariff refunds.[^1][^2] Xiaomi's smartphone gross margin was 8.5% in April to June 2026.[^3]
- **What's changing:** the price of memory chips. They became the biggest swing in the bill of materials (the cost of all the parts), so phones got dearer and fewer sold. India's shipments fell 20% to 26% in July to September 2026, depending on the research firm.[^4][^5]
- **Companies to know:** Apple, Samsung, Google Pixel, Amazon (Echo and Kindle), Garmin and Oura, with boAt in India. Related briefs: [payments and UPI](#i01-payments-upi), [e-commerce](#i03-ecommerce-marketplaces), [Google](#i07-google-ecosystem), [consumer AI](#i10-consumer-ai), [healthcare](#i19-healthcare-pharma), [retail](#i23-retail-fmcg-supply-chain) and [telecom](#i24-telecom-super-apps).

In a one-minute answer, I'd explain that a hardware PM works with a fixed parts cost and years of software updates, so a feature has to make sense against both. I'd also say that the box is how you win the customer, and that what they attach to it often pays more.

## How the money flows

Buying a phone in India is a decision about price and credit, often made with a shop and a shopping app open at once. Look at where EMI (equated monthly instalment, paying in monthly parts) comes in:

```diagram
type: flow
title: Path of a ₹25,000 smartphone purchase in India
steps:
  - Trigger and budget | The old phone fails or a festival sale nears, and the buyer fixes a price band
  - Shortlist | Reviews, a relative and an online listing narrow it to two to four phones
  - Compare | Online sale price against the nearby store and the old phone's exchange value
  - Finance | A no-cost EMI or card offer is approved or declined
  - Set up | Apps and chats move over, permissions and defaults are set
  - First week | Heat, battery and camera decide whether it is kept or returned
  - Later | Accessories, subscriptions, a repair or a trade-in
```

| Revenue line | Who pays | Size, with date |
|---|---|---|
| Premium phones | Buyer, via EMI or exchange | Apple's iPhone revenue was US$ 57.58 billion, up 17%, in the September 2026 quarter[^1] |
| Mass Android phones | Price-sensitive buyer | Xiaomi shipped 31.2 million phones in April to June 2026, down 26.5%[^3] |
| Services | Users and app developers | Apple Services: US$ 31.57 billion, up 10%, same quarter[^1] |
| Niche premium hardware | Athletes and outdoor users | Garmin: 63.3% gross margin in July to September 2026[^6] |
| Membership | Wearer, monthly or yearly | Oura: 89% gross margin on membership, about 20% of revenue, nine months to June 2026[^7][^8] |
| Home devices | Buyer pays little; shopping and subscriptions earn later | Amazon reports no unit or profit line for Echo or Kindle[^9] |
| Memory chips | Phone and server makers | Samsung's chip division earned KRW (Korean won) 106.5 trillion of operating profit in July to September 2026[^10] |

Three parts to remember: **the box gets you in, what attaches to it pays you back, and memory now decides what the box costs.**

In any device case, I'd write out the profit per unit: price after discount, minus parts, channel margin, returns and warranty, plus what the owner buys later. No company discloses all of these for one phone or watch, so say what you're assuming.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Apple](#i21-devices-hardware-wearables-companies~apple) | Premium hardware plus services | 14 million iPhones shipped in India in 2025, 10% of units and 29% of value[^11] | Owners find it hard to leave; services margin | Buys memory from others; December 2026 quarter margin guided down to 45% to 46%[^1] |
| [Samsung](#i21-devices-hardware-wearables-companies~samsung) | Phones and wearables, plus memory chips | First in India with 17% of units, July to September 2026[^4] | Range, finance offers, a memory arm next door | Phone and network division lost KRW 0.6 trillion in that quarter[^10] |
| [Google Pixel](#i21-devices-hardware-wearables-companies~google-pixel) | Phones and watches that show off Android and Gemini, Google's AI | India shipments up over 50% from a small base, July to September 2026[^4] | Gets Google's AI features first | 3% of the US market, January to March 2026[^12] |
| [Amazon](#i21-devices-hardware-wearables-companies~amazon-alexa-echo-and-kindle) | Hardware near cost, then shopping and Prime | Over 600 million Alexa devices sold since launch (February 2025), not all still in use[^13] | Store, Prime and the Alexa+ assistant | Device profit is not disclosed[^9] |
| [Garmin](#i21-devices-hardware-wearables-companies~garmin) | Premium watches, no subscription needed | US$ 1.99 billion revenue and 30.8% operating margin, July to September 2026[^14] | Battery, accuracy and trust | Fitness growth slowed from 42% to 25% to 16% across three quarters of 2026[^15] |
| [Oura](#i21-devices-hardware-wearables-companies~oura) | Smart ring plus paid membership | 5 million paid members, June 2026[^7] | Over 94% of ring activations convert to paid[^8] | Pulled its share listing in September 2026[^16] |
| boAt | Low-price earbuds and watches in India | 29.2% of India's 24.7 million wearables, April to June 2026[^17] | Price and reach | A price war: average selling price was US$ 21[^17] |
| [Meta](#i21-devices-hardware-wearables-companies~meta-ray-ban-and-quest) | Smart glasses with EssilorLuxottica (Ray-Ban's owner), and Quest headsets | Over 7 million glasses sold in 2025[^18] | Early lead in glasses | The hardware research unit, Reality Labs, lost US$ 4.13 billion in July to September 2026[^19] |

Full breakdowns: [Apple](#i21-devices-hardware-wearables-companies~apple), [Samsung](#i21-devices-hardware-wearables-companies~samsung), [Google Pixel](#i21-devices-hardware-wearables-companies~google-pixel), [OnePlus](#i21-devices-hardware-wearables-companies~oneplus), [Nothing](#i21-devices-hardware-wearables-companies~nothing), [Amazon Alexa, Echo and Kindle](#i21-devices-hardware-wearables-companies~amazon-alexa-echo-and-kindle), [Oura](#i21-devices-hardware-wearables-companies~oura), [Whoop](#i21-devices-hardware-wearables-companies~whoop), [Garmin](#i21-devices-hardware-wearables-companies~garmin) and [Meta Ray-Ban and Quest](#i21-devices-hardware-wearables-companies~meta-ray-ban-and-quest). [Short cards](#i21-devices-hardware-wearables-companies~short-cards) for 7 more.

More on [OnePlus](#i21-devices-hardware-wearables-companies~oneplus), [Nothing](#i21-devices-hardware-wearables-companies~nothing) and [Whoop](#i21-devices-hardware-wearables-companies~whoop), plus [short cards](#i21-devices-hardware-wearables-companies~short-cards) on 7 more.

## What PMs here worry about

- **Parts cost after the plan is fixed.** Counterpoint, a research firm, found memory was 43% of the parts cost of a phone selling to retailers below US$ 200, early in 2026.[^20] Apple priced the iPhone 18 Pro US$ 100 higher.[^21] A PM can change the price, the memory size or which features get cut.
- **Credit and waiting buyers.** Only 60% to 70% of logged EMI loan applications were approved around Diwali 2026, and offline phone volumes fell nearly 40% in the week before Dhanteras as buyers waited for offers.[^22]
- **A fix that hurts.** In July 2025 Google pushed a mandatory over-the-air update (software sent to the phone) that cut battery capacity and charging speed on some Pixel 6a phones because of overheating risk. It offered a free battery replacement.[^23]
- **Stock that looks like sales.** Shipments count phones sent to shops, whether or not anyone bought them. Watch sell-through (bought by real people) and weeks of unsold stock.
- **Health claims.** Apple's high blood pressure alert catches 41.2% of cases and correctly clears 92.3% of people without it, in a study of about 1,860 people.[^24] A wellness tip and a medical claim fall under different rules, so the PM has to care about the wording.
- **Health data.** Under India's Digital Personal Data Protection (DPDP) Act, the main duties start on 13 May 2027.[^25]

## Metrics that matter

The north star, the one number that shows users getting value, is **active devices**, meaning devices switched on and still in use. Pair it with gross profit per active device, which shows whether that use pays.

```diagram
type: tree
title: Driver tree for a device business
tree: |
  Gross profit from active devices
    Active devices
      New activations (sell-through, not shipments)
        Price band, stock and EMI approval
      Still in use at 30, 90 and 365 days
        Setup and data move, battery, heat, a useful first insight
      Replacement cycle
        Trade-in, refurbished phones, software support
    Gross profit per active device
      Price after discounts and channel margin
      Parts cost, mostly memory
      Returns and warranty
      Accessories, services and subscriptions
```

Sometimes activations rise after a sale but devices in use at day 90 don't. Before you touch the launch price, check the first week (data move, battery, heat) and who bought on discount. For a ring or band with a membership, watch paid members and churn (the share who cancel).

Your guardrails are crash and overheating reports per 1,000 units, returns by reason, weeks of unsold stock, and how many older devices still get updates.

## Questions you will get

Six of these were reported by candidates, the next two are from a casebook, and the last two I've added for practice. The [questions page](#i21-devices-hardware-wearables-questions) has 35, with sources and a way into each. APM means associate product manager.

1. **"Design Alexa for housewives."** Reported in an APM round 2, which the handbook files under BrowserStack.[^26] "Housewives" is a label, so replace it with one real person and one busy hour of her day. Then offer a bold idea.
2. **"Name your favourite physical product, an Apple Watch, and carry its features to the IRCTC app."** Reported at Games24x7, PM-2 round 1.[^27] You can't carry over the hardware. Take the job each feature does, such as a glanceable alert, and find where it would help on IRCTC.
3. **"Design a fridge for the blind."** Reported at Microsoft, PM round 1.[^28] Go through finding food, identifying it and checking it's fresh. If you don't know something about the hardware, say so plainly.
4. **"Samsung wants to earn from pre-loaded apps on its phones. How do you approach it?"** Reported at Darwinbox, PM2 round 2.[^29] I'd first decide whether to do it at all, with user trust as the limit. Then choose the price bands, the apps and the revenue split.
5. **"A fitness app sends notifications to drive adoption. When would they fail or backfire?"** Reported at Darwinbox, PM2 round 2.[^30] Split by time, place, activity and device. Don't miss the case where a watch and a phone buzz together.
6. **"Estimate how many iPhones there are in Chennai."** Reported in an APM round 1, which the handbook files under Media.net.[^31] Ask whether they mean owned or sold in a year, then check your number against Apple's India total.
7. **"How would you price Apple Home, a smart speaker?"** A speaker is a way to sell the household other products, so weigh parts cost, rival prices and what the household buys later.[^32]
8. **"How would you improve Kindle?"** "Improve" could mean more reading, more users or more book sales, so ask which one first.[^33]
9. **"Returns on a new Indian smartwatch doubled in a quarter. Find the cause."** Measure returns over units sold by the week they shipped, then sort by reason.
10. **"Memory prices are up about 350%. Should a phone maker raise price, cut specs or absorb it?"** The figure is IDC's, year on year.[^34] Answer separately for each price band, since the cheapest buyers leave first.

## Go deeper

- [Industry primer](#i21-devices-hardware-wearables-primer): the money flow in full, the value chain, market shares, the rules, the last 24 months, India against global and model unit costs.
- [Model P&Ls](#i21-devices-hardware-wearables-pnl): unit economics for each business model.
- [Companies](#i21-devices-hardware-wearables-companies): the players table, full breakdowns of ten companies and short cards on seven more.
- [Questions and drills](#i21-devices-hardware-wearables-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i21-devices-hardware-wearables-voices): what hardware leaders have said in public, with links.

::: sources
Built on:
- IIMC PM Casebook 2023-24
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 26 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 20 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [thenextweb.com](https://thenextweb.com/news/apple-earnings-q4-2026-memory-costs-margins)
[^2]: [apple.com](https://apple.com/newsroom/2026/11/apple-reports-fourth-quarter-results)
[^3]: [kaohooninternational.com](https://kaohooninternational.com/markets/588894)
[^4]: [counterpointresearch.com](https://counterpointresearch.com/en/insights/india-smartphone-market-slumps-20-yoy-in-q3-sub-inr-20000-shipments-nearly-halve)
[^5]: [fonearena.com](https://fonearena.com/blog/495330/india-smartphone-shipments-q3-2026.html)
[^6]: [finviz.com](https://finviz.com/news/409803/garmin-announces-third-quarter-2026-results)
[^7]: [the5krunner.com](https://the5krunner.com/2026/09/04/oura-ipo-s1-revenue/)
[^8]: [valueaddvc.com](https://valueaddvc.com/blog/oura-ipo-2026-16b-valuation-1-4b-revenue-and-the-nasdaq-listing-explained)
[^9]: [jamessharp.co.uk](https://jamessharp.co.uk/market-news/amazon-q3-2026-results/)
[^10]: [news.samsung.com](https://news.samsung.com/global/samsung-electronics-announces-third-quarter-2026-results)
[^11]: [idc.com](https://idc.com/resource-center/press-releases/india-smartphone-market-2025-2026/)
[^12]: [parameter.io](https://parameter.io/pixel-11-price-jump-google-adds-100-to-entire-lineup-despite-small-market-share/)
[^13]: [axis-intelligence.com](https://axis-intelligence.com/amazon-alexa-statistics/)
[^14]: [sec.gov](https://sec.gov/Archives/edgar/data/0001121788/000119312526435066/grmn-ex99_1.htm)
[^15]: [the5krunner.com](https://the5krunner.com/2026/10/28/garmin-q3-2026-earnings/)
[^16]: [techcrunch.com](https://techcrunch.com/2026/09/29/oura-shelves-its-2-2b-ipo-citing-uncertainty-in-the-market/)
[^17]: [idc.com](https://idc.com/resource-center/press-releases/india-wearable-shipments-decline-q2-2026/)
[^18]: [uploadvr.com](https://uploadvr.com/meta-essilorluxottica-sold-7-million-smart-glasses-in-2025/)
[^19]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/)
[^20]: [counterpointresearch.com](https://counterpointresearch.com/en/insights/Memory-Price-Surge-Triggers-Shifts-in-Smartphone-BOM-Structure)
[^21]: [interaksyon.philstar.com](https://interaksyon.philstar.com/hobbies-interests/2026/09/10/318972/factbox-foldable-iphone-pricier-18-pro-unveiled-in-apples-first-event-under-ternus/)
[^22]: [inc42.com](https://inc42.com/buzz/retail-smartphone-sales-tanked-20-in-2026-diwali-season-aimra/)
[^23]: [support.google.com](https://support.google.com/pixelphone/answer/16340779)
[^24]: [fiercebiotech.com](https://fiercebiotech.com/medtech/following-apple-watchs-hypertension-clearance-fda-warns-public-against-using-unauthorized)
[^25]: [mondaq.com](https://mondaq.com/dpdp-act-and-rules-2025-the-2026-compliance-milestones-businesses-cant-afford-to-miss/1830402)
[^26]: ISB BTC Handbook 2026, p.129
[^27]: ISB BTC Handbook 2026, p.131
[^28]: ISB BTC Handbook 2026, p.136
[^29]: ISB BTC Handbook 2026, p.105
[^30]: ISB BTC Handbook 2026, p.104
[^31]: ISB BTC Handbook 2026, p.135
[^32]: IIMB Sigma PM Casebook 2025-26, p.63
[^33]: IIMB Sigma PM Casebook 2025-26, p.90
[^34]: [idc.com](https://idc.com/resource-center/press-releases/smartphone-shipments-decline-3q26/)
