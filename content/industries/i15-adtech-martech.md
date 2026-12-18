---
id: i15-adtech-martech
title: "Ad tech and martech"
section: industries
order: 16
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-14
summary: "How ads and customer messaging make money, who keeps it, why advertiser trust and consent rules matter, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i15-adtech-martech
tags: [industry-playbook, ad-tech-and-martech]
---

# Ad tech and martech

At an ad platform, an ad tech firm or a marketing software company, you may be asked to rank search ads, explain a drop in clicks or redesign YouTube's Skip button. Each time you have to weigh the person seeing the ad against the advertiser and the platform, and that's much easier once you know how the money moves. This brief takes about 15 minutes and covers who pays, who keeps it, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** turn a person's attention or intent into a sale you can measure. Ad tech is the machinery that buys and sells attention so a brand can reach strangers. Martech (marketing technology) messages people a brand already knows, by push, email, SMS and WhatsApp. The buyer is a marketer or a founder. The person who sees the ad never chose it, which is why measurement and consent matter so much here.
- **The money:** Alphabet, Meta and Amazon take about 59.7% of global ad spend outside China, $659.6 billion, in the October 2026 view of WARC, an ad forecaster.[^1][^2] WPP Media, another forecaster, put the same three at 57.6% in June, so say whose number you're using.[^3] India's ad market was ₹1,55,105 crore in 2025, 60% of it digital.[^4]
- **What's changing:** when an AI writes the answer, it's no longer clear who owns the buying decision. Google is moving ads into AI Mode (its chat-style search), and ChatGPT now shows ads in India.[^5][^6] Software suites are also buying message tools: Salesforce agreed in October 2026 to buy Braze for about $5.66 billion.[^7]
- **Companies to know:** Google Ads, Meta Ads, Amazon Ads, The Trade Desk, Media.net, AppsFlyer, MoEngage and CleverTap. Related briefs: [e-commerce](#i03-ecommerce-marketplaces), [Google ecosystem](#i07-google-ecosystem), [social and messaging](#i08-social-messaging-creator) and [B2B SaaS](#i11-b2b-saas-collaboration-crm).

If I had one minute on this industry, I'd say the strongest companies either own intent, like Google Search, or the whole path to purchase, like Amazon. Then I'd say that automation only sells if the advertiser can see what it did, and that I'd treat consent and the cost of a message as product decisions.

## How the money flows

If you advertise on Google, Meta or Amazon, you pay one seller. On the open web (news sites and apps outside those three) the money passes through several hands. A DSP (demand-side platform) buys for advertisers, and an exchange or SSP (supply-side platform) sells for publishers.

```diagram
type: flow
title: Path of an ad rupee on the open web
steps:
  - Advertiser | A brand or app maker sets a goal and a budget
  - Agency | Plans and buys for larger brands, for a fee
  - DSP | Bids for each ad slot, for a share of the spend
  - Checks | Audience data, viewability and fraud checks add their own fees
  - Exchange or SSP | Runs the auction and takes its cut
  - Publisher | The site, app or connected TV channel gets what remains
```

| Revenue line | Who pays | Size or price, with date |
|---|---|---|
| Search ads, per click by auction | Advertisers | Google Search and other: $63.35 billion, July to September 2026[^8] |
| Social ads, per impression (one showing of an ad) | Advertisers | Meta: $63.06 billion, same quarter[^9] |
| Retail media (ads inside a shop's own app) | Sellers and brands | Amazon advertising: $19.64 billion, same quarter[^10] |
| Buying fee | Advertisers | The Trade Desk, a DSP: about 21.6% of $13.4 billion of spend, 2025[^11] |
| Exchange fee | Publishers | Google's exchange, AdX: 20% per open-web display sale, in the court record[^12] |
| Marketing software subscription | Brands | Braze: $227.2 million, quarter to July 2026[^13] |
| WhatsApp messages in India, per message | Brands | Marketing ₹0.8631, utility (order updates and the like) about ₹0.115, from January 2026[^14] |

**Whoever owns the auction or the message channel keeps most of the money.** That's the line I'd carry into the interview.

For a platform, ad revenue is the number of impressions times the price of each, so ask which of the two moved before you explain any change in revenue. In the September 2026 quarter Meta's impressions rose 10% and its price per ad 14%, which multiplies to about 25% (calculated), close to the 26% growth it reported.[^15]

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Google Ads](#i15-adtech-martech-companies~google-ads) | Auction ads on Search, YouTube and partner sites | $82.01 billion of ad revenue, Jul to Sep 2026[^8][^16] | Owns the query, which states what the person wants | AI Mode earns less per query[^17] |
| [Meta Ads](#i15-adtech-martech-companies~meta-ads) | Auction ads on Facebook, Instagram and WhatsApp | $63.06 billion, same quarter[^18] | Price per ad up 14% | Impressions up 10%, its slowest in five quarters[^18] |
| [Amazon Ads](#i15-adtech-martech-companies~amazon-ads) | Sponsored listings, its own DSP, video ads | $19.64 billion, same quarter[^10] | Sees what people buy | A US lawsuit over how it priced ads[^19] |
| [The Trade Desk](#i15-adtech-martech-companies~the-trade-desk) | Independent buying platform, fee on spend | $736 million revenue, same quarter[^20] | Sells no ad space of its own | Revenue down 0.5%; Amazon's buying tool is far cheaper[^20][^21] |
| Flipkart Ads | Sponsored products and display inside a marketplace | Ads grew 31% in FY26, the year to March 2026[^22] | Purchase data and shelf position in India | The group still lost ₹8,468 crore that year[^22] |
| [AppsFlyer](#i15-adtech-martech-companies~appsflyer) | Mobile measurement: says which ad caused an install | Over $500 million of yearly recurring revenue, January 2026[^23] | Treated as a neutral referee | Google, Meta and Unity bought stakes in June 2026, on stated terms of no special access[^24] |
| [MoEngage](#i15-adtech-martech-companies~moengage) | Indian-founded customer messaging software | More than 1,350 brands, November 2025[^25] | $280 million raised in late 2025[^26] | WhatsApp and SMS send costs set a floor under its price |
| [CleverTap](#i15-adtech-martech-companies~clevertap) | Indian-founded messaging and analytics software | ₹523.1 crore revenue in FY25, with a profit[^27] | Profitable, with its own database for user history | A bigger rival: Braze under Salesforce |

Full breakdowns: [Google Ads](#i15-adtech-martech-companies~google-ads), [Meta Ads](#i15-adtech-martech-companies~meta-ads), [Amazon Ads](#i15-adtech-martech-companies~amazon-ads), [The Trade Desk](#i15-adtech-martech-companies~the-trade-desk), [Media.net](#i15-adtech-martech-companies~media-net), [AppsFlyer](#i15-adtech-martech-companies~appsflyer), [MoEngage](#i15-adtech-martech-companies~moengage), [CleverTap](#i15-adtech-martech-companies~clevertap), [Braze](#i15-adtech-martech-companies~braze) and [Klaviyo](#i15-adtech-martech-companies~klaviyo). [Short cards](#i15-adtech-martech-companies~short-cards) for 9 more.

Media.net, an Indian-founded network that matches ads to page content, shows up often in reported interviews. The current revenue figure you'll see for it is a database estimate.[^28] See its [card](#i15-adtech-martech-companies~media-net) and the [short cards](#i15-adtech-martech-companies~short-cards).

## What PMs here worry about

- **Trust in the auction.** The US Federal Trade Commission (FTC) alleges that Amazon charged advertisers their full bid on 79.1% of clicks in 2024, up from 4% in late 2020. Amazon denies it.[^19] If I ran an ad product, I'd want every advertiser to be able to read why they paid what they paid.
- **Automation advertisers can't see into.** Google's AI Max widens which searches an ad shows on, and advertisers report specific queries landing on generic pages.[^5] So reports, exclusions and an off switch belong on the roadmap as features.
- **Ads inside AI answers.** ChatGPT ads went live in India in August 2026 for free and lower-priced users. They're labelled, and kept away from health topics and under-18s.[^6] The risk is that people trust the answer less.
- **Consent and children.** India's DPDP Rules (Digital Personal Data Protection) bar tracking and targeted ads for under-18s, and the core duties start on 13 May 2027.[^29][^30] Old audience lists without proof of consent are already a risk.
- **The message bill.** Each extra WhatsApp marketing message costs about ₹0.86 and may make someone opt out,[^14] so sending more can cost more than it earns.
- **Waste on the open web.** In the ANA (a US advertiser body) benchmark for early 2026, only 43.3% of programmatic (machine-bought) spend met its bar of fraud-free, viewable, measurable ads on real sites.[^31]

## Metrics that matter

For an ad platform the user is the advertiser, so the north star, the one number that shows users getting value, is **extra conversions per rupee of ad spend**. A conversion is the action the advertiser wanted, such as a sale. "Extra" means it wouldn't have happened without the ad, which you learn by testing against a group that saw none.

```diagram
type: tree
title: Driver tree for an ad platform
tree: |
  Extra conversions per rupee of ad spend
    Advertiser return
      Conversion rate of ad clicks
      Tested lift over a no-ad group
      Small advertisers still active after 30 days
    Platform revenue
      Impressions (users, sessions, ads per session)
      Price per ad (advertisers competing for each slot)
    Inputs
      Consented data and conversion signals
      Share of spend on automated campaigns
```

Say revenue rises while extra conversions per rupee fall. I'd look at price per ad and at signal quality first, because advertisers are paying more for the same result and will cut budgets later.

The guardrails are ad hide rate, fake traffic and fraud, complaints about pricing and suspensions, and how long users stay. For messaging software the north star changes to net revenue retention (what last year's customers pay now against then). Braze reported 110% for the quarter to July 2026.[^13] There you'd guard opt-outs, spam complaints and rejected WhatsApp templates.

## Questions you will get

Candidates reported the first seven, the eighth is from a casebook, and the last two are from a handbook's practice list. The [questions page](#i15-adtech-martech-questions) has them all, with sources and a way into each.

1. **"How would you rank search ads for Google Search?"** Reported at Media.net, Product Manager round 2.[^32] The bid alone can't set the order. You have to balance the searcher, the advertiser and Google.
2. **"What is the biggest threat to ads now that AI is in the picture?"** Reported at Media.net, Product Manager round 1.[^33] List the threats, then pick one by its size, its speed and who is exposed. Finish with what would change your mind.
3. **"Redesign the Skip Ad button on YouTube."** Reported at Media.net, Associate Product Manager round 3.[^34] The viewer, the advertiser and YouTube all want something different from that button, so I'd say what each one wants before drawing anything.
4. **"A fintech plans an ads platform. Pick the first brand segment and give a two-year scale-up plan."** Reported at Navi, GTM (go-to-market) round 1.[^35] Start with one narrow segment, then build out supply, demand and measurement. Say out loud that you're assuming the app has the traffic.
5. **"Estimate the ad revenue of Facebook in India."** Reported at Epifi, Product Manager round 1.[^36] I'd size it twice, from users upward and from the ad market downward, and compare the two.
6. **"How much should a travel site bid per click for Delhi to Mumbai flights on Google Ads?"** Reported by a candidate, though the casebook doesn't name the company.[^37] Work out what a click is worth to the site, because that caps the bid.
7. **"Segment Nykaa's audience and lift engagement for a sale day such as Pink Friday."** Reported at Nykaa, Retention Marketing rounds 1 and 2.[^38] Go through segment, trigger, channel and offer, and hold back a group so you can tell whether it worked.
8. **"The open rate of a shopping app's push notifications fell. Find the cause."** From the IIM Bangalore casebook.[^39] Check that the notifications were delivered before you blame behaviour.
9. **"Google Ads click-through rate rose 25% in one category. Quality or a bug?"** A jump that sudden is a bug until conversions say otherwise, so look at clicks and impressions separately.[^40]
10. **"Search relevance and ad revenue pull against each other on one results page. Set the metrics."** Put both on one shared scoreboard, with a floor that quality can't drop below.[^41]

## Go deeper

- [Industry primer](#i15-adtech-martech-primer): the value chain, the path of an ad and of a message, market figures, the rules step by step, India against global and model P&Ls.
- [Companies](#i15-adtech-martech-companies): a players table, full breakdowns of ten products and short cards on the others.
- [Questions and drills](#i15-adtech-martech-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i15-adtech-martech-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 31 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 14 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [ppc.land](https://ppc.land/warc-forecasts-social-media-ad-spend-gains-21-3-to-394-6bn-in-2026/)
[^2]: [warc.com](https://warc.com/press/press-releases/25-12-11_global-ad-market-prospects-upgraded-to-8-but-growth-concentrated-in-big-tech-platforms)
[^3]: [wppmedia.com](https://wppmedia.com/news/report-this-year-next-year-midyear-2026)
[^4]: [exchange4media.com](https://exchange4media.com/advertising-news/pmar-2026-indias-rs-155-lakh-crore-ad-market-is-already-60-digital-152117.html)
[^5]: [ppc.land](https://ppc.land/google-marketing-live-2026-every-announcement-that-actually-matters)
[^6]: [freepressjournal.in](https://freepressjournal.in/tech/openai-expands-chatgpt-ads-to-india-free-and-go-users-to-see-sponsored-content-from-50-brands)
[^7]: [ppc.land](https://ppc.land/salesforce-agrees-to-buy-braze-for-5-66bn-in-cash/)
[^8]: [ppc.land](https://ppc.land/google-search-sales-gain-just-79m-on-q2-as-query-growth-hits-5-year-high/)
[^9]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/)
[^10]: [ppc.land](https://ppc.land/amazon-ad-revenue-growth-drops-to-11-after-prime-day-moves-to-june/)
[^11]: [adexchanger.com](https://adexchanger.com/marketers/the-trade-desk-faces-headwinds-as-investors-reconsider-the-thesis-of-objective-indie-ad-tech/)
[^12]: [ag.ny.gov](https://ag.ny.gov/sites/default/files/court-filings/united-states-of-america-et-al-v-google-llc-memorandum-opinion-2025.pdf)
[^13]: [businesswire.com](https://businesswire.com/news/home/20260908586699/en/Braze-Reports-Strong-Fiscal-Second-Quarter-2027-Results)
[^14]: [routemobile.com](https://routemobile.com/?p=24920)
[^15]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx)
[^16]: [jamessharp.co.uk](https://jamessharp.co.uk/market-news/alphabet-announces-third-quarter-2026-results/)
[^17]: [s206.q4cdn.com](https://s206.q4cdn.com/479360582/files/doc_events/2026/Oct/28/2026_Q3_Earnings_Transcript.pdf)
[^18]: [ppc.land](https://ppc.land/meta-takes-9-89bn-teen-settlement-charge-as-ad-revenue-gains-26/)
[^19]: [ppc.land](https://ppc.land/amazon-charged-advertisers-their-full-bid-79-of-the-time-ftc-says)
[^20]: [investors.thetradedesk.com](https://investors.thetradedesk.com/news-and-events/news/news-details/2026/The-Trade-Desk-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
[^21]: [adexchanger.com](https://adexchanger.com/platforms/omnicom-allegedly-pivoted-a-chunk-of-its-q3-spend-from-the-trade-desk-to-amazon/)
[^22]: [exchange4media.com](https://exchange4media.com/marketing-news/flipkart-ads-grows-31-in-fy26-as-group-revenue-rises-18-in-q2-fy27-159199.html)
[^23]: [pocketgamer.biz](https://pocketgamer.biz/appsflyer-surpasses-500m-in-arr-as-firm-reportedly-nears-sale)
[^24]: [axios.com](https://axios.com/2026/06/22/appsflyer-billion-moloco-google-meta-unity)
[^25]: [moengage.com](https://moengage.com/in-the-news/moengage-gets-100m-to-scale-marketing-ai-agents-and-accelerate-expansion-in-north-america)
[^26]: [entrackr.com](https://entrackr.com/news/moengage-raises-additional-180-mn-in-series-f-completes-15-mn-liquidity-event-10917122)
[^27]: [inc42.com](https://inc42.com/company/clevertap/financials)
[^28]: [theatdb.com](https://theatdb.com/companies/media-net)
[^29]: [socialsamosa.com](https://socialsamosa.com/experts-speak/dpdp-to-push-a-major-reset-for-ad-targeting-and-personalisation-10785467)
[^30]: [ssrana.in](https://ssrana.in/articles/meity-notifies-final-digital-personal-data-protection-rules-2025/)
[^31]: [ana.net](https://ana.net/content/show/id/pr-2026-05-programmatic)
[^32]: ISB BTC Handbook 2026, p.135
[^33]: ISB BTC Handbook 2026, p.87
[^34]: ISB BTC Handbook 2026, p.155
[^35]: ISB BTC Handbook 2026, p.89
[^36]: ISB BTC Handbook 2026, p.165
[^37]: XLRI Prometheus PM Casebook 2025, p.146
[^38]: ISB BTC Handbook 2026, p.138
[^39]: IIMB Sigma PM Casebook 2025-26, p.51
[^40]: ISB BTC Handbook 2026, p.184
[^41]: ISB BTC Handbook 2026, p.182
