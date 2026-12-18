---
id: i07-google-ecosystem
title: "Google ecosystem"
section: industries
order: 8
minutes: 15
level: playbook
status: spot-checked
as_of: 2026-11-06
summary: "How Google's products fit together, where the money comes from, what AI answers put at risk, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i07-google-ecosystem
tags: [industry-playbook, google]
---

# Google ecosystem

A Google question is usually about one product. Gmail's daily users dipped, or Maps needs a parking feature. The better answers also say what that product does for the rest of Google, because most of these products are free and something else pays for them. In about 15 minutes this brief covers Search, YouTube, Maps, Gmail, Android, Chrome and Gemini: how the money moves, which products feed which, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** answer what people look for, then charge advertisers to reach them.[^1]
- **Three layers:** Search, YouTube and the ad network earn the money. Android, Chrome and Play put Google in front of users by default. Gmail, Photos, Maps and Workspace hold the habit and the data. Gemini runs across all three.
- **The money:** in the quarter to September 2026 Alphabet, Google's parent, had revenue of $127.6 billion, and Google advertising was $82.0 billion of it, about 64%.[^1]
- **What's changing:** AI answers may not pay as well as classic search. Alphabet says query growth is the fastest in five years,[^2] but AI Mode (its chat-style search) earns differently from classic results, and ads inside it are being expanded.[^2][^3]
- **Products to know:** Search, YouTube, Maps, Android, Chrome, Gmail and Workspace. Payments through Google Pay are in the [payments and UPI](#i01-payments-upi) brief, AI assistants in the [consumer AI](#i10-consumer-ai) brief and ads in the [ad tech](#i15-adtech-martech) brief.

Here's what I'd want to get across quickly: every free product feeds Google either distribution or data, so find out which one yours feeds. If the question is about India, I'd add that Google is close to infrastructure there (about 95% of mobile web traffic on Android, about 98% of search),[^4][^5] so the fights are about price, language and regulation more than share.

## How the money flows

You can see the whole model in one ad click. The advertiser pays Google, Google pays about a fifth to whoever delivered the user, and the rest funds everything else.

```diagram
type: flow
title: Money flow of one Google ad click
steps:
  - Advertiser bids | A bid and a budget for a keyword or a goal
  - Auction runs | Ads are ranked on bid and quality in a fraction of a second
  - User clicks | The advertiser is billed only on the click
  - Partner paid | If the search came from a default, such as Safari, part goes to the partner
  - Creator or publisher paid | On YouTube and the ad network
  - Google keeps the margin | Data centres, engineers and the free products
```

| Revenue line, quarter to 30 Sep 2026 | Who pays | Size |
|---|---|---|
| Search and other ads | Advertisers, mainly per click | $63.35 billion, up 12%[^1][^6] |
| YouTube ads | Advertisers; creators get 55% of long-form ad revenue | $11.21 billion[^1][^7] |
| Cloud | Enterprises and developers | $30.71 billion, up 103%[^1] |
| Subscriptions, platforms and devices | Consumers, app developers, hardware buyers | $14.29 billion[^1] |
| Network ads | Advertisers, with publishers paid a share | $7.46 billion, roughly flat for a year[^1] |
| Paid to partners for traffic (a cost) | Google | $16.37 billion, 20% of ad revenue[^1] |

**The free products bring the queries and the data, and ads turn them into money.**

A court ruling and a price change both affect how that money can move. A US ruling of 2 September 2025 did not ban default payments, but barred exclusive deals and capped default agreements at one year. Both sides appealed in early 2026.[^8][^9] Then in March 2026 Google announced lower Play store fees, 20% on new installs and 10% on subscriptions. They reach the US, UK and European Economic Area by 30 June 2026, and the rest of the world, which likely includes India, by 30 September 2027.[^10]

## The players

In this brief the players are Google's own products, each with its rival.

| Product | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Search](#i07-google-ecosystem-companies~google-search) | Ads per click, now inside AI answers | 98% of India search page views, Oct 2026[^5] | Index, distribution, ad stack | An AI answer can end the visit without a click |
| [YouTube](#i07-google-ecosystem-companies~youtube) | Ads plus Music and Premium | Over 150 million subscribers including trials, Oct 2026[^6] | Creators, recommendations, TV habit | Instagram Reels competes for time; creators post everywhere |
| [Android](#i07-google-ecosystem-companies~android) | Free phone software; Play fees and default deals | About 95% of Indian mobile web traffic, Oct 2026[^4] | Distribution | Antitrust cases |
| [Chrome](#i07-google-ecosystem-companies~chrome) | Free browser that feeds Search and Gemini | About 3 billion users, late 2025[^11] | Default and account sync | AI browsers could move the starting point |
| [Maps](#i07-google-ecosystem-companies~google-maps) | Free map plus business listings and ads | Over 2 billion monthly users, late 2024[^12] | Places data, live traffic, contributors | Base maps can be copied; Apple controls iPhone defaults |
| [Gmail and Workspace](#i07-google-ecosystem-companies~gmail-and-workspace) | Seats, storage and Gemini upsell | Over 3 billion Gmail users, Jun 2026[^13] | Free base and bundle | Microsoft owns enterprise habits |
| Gemini | Free tier and paid plans | 1 billion app users, Oct 2026[^6] | Reach through Google's surfaces | ChatGPT reported over 900 million weekly users in Feb 2026; Gemini's figure is monthly, so do not compare them[^14] |

Full breakdowns: [Google Search](#i07-google-ecosystem-companies~google-search), [YouTube](#i07-google-ecosystem-companies~youtube), [Google Maps](#i07-google-ecosystem-companies~google-maps), [Gmail and Workspace](#i07-google-ecosystem-companies~gmail-and-workspace), [Google Photos](#i07-google-ecosystem-companies~google-photos), [Android](#i07-google-ecosystem-companies~android), [Chrome](#i07-google-ecosystem-companies~chrome), [Google Meet](#i07-google-ecosystem-companies~google-meet), [Google Lens](#i07-google-ecosystem-companies~google-lens) and [Assistant and Home](#i07-google-ecosystem-companies~assistant-and-home). [Short cards](#i07-google-ecosystem-companies~short-cards) for 9 more.

In UPI, India's instant bank payment system, Google Pay trails PhonePe: 32.23% of payments against 45.57% in September 2026.[^15]

## What PMs here worry about

- **Cannibalisation.** Every AI answer may replace an ad click, and Alphabet says AI Mode affects monetisation.[^2]
- **Compliance on the roadmap.** Choice screens, publisher opt-outs, data sharing and age checks take up sprints. India's AI-label and three-hour takedown rules took effect on 20 February 2026.[^16]
- **Trust and children.** India's data protection rules, notified in November 2025, need a parent's verified consent for children, which touches YouTube, Family Link and Gemini.[^17]
- **Publishers leaving.** The UK competition authority required an opt-out for publishers in June 2026. If many of them take it, AI answers get thinner.[^18]
- **Cost to serve.** Alphabet spent $51.4 billion on capital equipment in one quarter and guided to $195 to 205 billion for 2026.[^1][^19]
- **Language.** A feature can ship in English first and miss Indian languages, as Gmail's AI summaries did.[^13]

## Metrics that matter

For a Google consumer product the north star, the one number that shows users getting value, is usually **successful tasks per user**, with revenue beside it as a guardrail. The ones below are my suggestions. They aren't metrics Google discloses.

```diagram
type: tree
title: Driver tree for Google's consumer products
tree: |
  Healthy consumer products
    Reach
      Monthly active users
      New users in India and smaller towns
    Depth
      Tasks completed per user per week
      Share of tasks started by voice, camera or screen
    Money
      Ad revenue per active user
      Paid subscribers
    Trust
      Scam installs blocked, teen and parent complaints
    Cost
      Compute cost per AI answer
```

For single products, I'd use successful searches per user for Search, satisfied watch time per viewer for YouTube, trips navigated successfully for Maps, and mail read or sent per active user for Gmail. If tasks per user rise while ad revenue per user falls, AI answers may be replacing clicks, so split by query type.

## Questions you will get

Most of these were reported by candidates. The YouTube watch time and Maps arrival time questions are from casebooks, the YouTube Premium Lite one is from a handbook, and I've added the last for practice. The [questions page](#i07-google-ecosystem-questions) has all 38, with sources and a way into each.

1. **"Gmail daily active users dipped 5%. Find the cause."** Reported at Google, round 2.[^20] Check the metric and the logging, then split by platform, country and app version.
2. **"YouTube watch time fell 10% this week."** From a casebook.[^21] Watch time is viewers times sessions times minutes, so find which one moved.
3. **"What is YouTube's North Star, and how do its recommendations differ from Netflix?"** Reported at HCL Software, round 1.[^22] YouTube serves creators and advertisers as well as viewers, so I'd want a metric that holds for all three.
4. **"Design a parking feature in Google Maps."** Reported in a round 1.[^23] Pick the driver and the moment, and say where the parking data would come from.
5. **"Maps adoption is low among senior citizens. Raise it."** Reported at Razorpay, round 1.[^24] What's stopping them could be trust, reading the screen or typing, and each needs a different fix. Find out which.
6. **"Maps shows a shorter arrival time than the trip takes."** From a casebook.[^25] Break the estimate into route, traffic, stops and parking.
7. **"Give Gmail a one-year roadmap."** Reported at PhonePe, round 1.[^26] I'd pick one user and one goal before listing any features.
8. **"Should Google build a Netflix competitor?"** Reported at Razorpay, round 2.[^27] Start with what YouTube already covers. After that it's about the cost of content and whether Google would have a moat.
9. **"Price YouTube Premium Lite in India, with a student plan."** A handbook practice prompt.[^28] Work out what each plan removes, who would trade down, and what ad revenue you give up.
10. **"Google is merging AI Overviews, AI Mode and classic Search. What do you ship and measure?"** Before you name a feature, name the guardrail on ad clicks and publisher traffic.

## Go deeper

- [Industry primer](#i07-google-ecosystem-primer): the money in full, market shares, the rules, the last 24 months, India against global, open fights and a worked revenue-per-query sum.
- [Companies](#i07-google-ecosystem-companies): a products table and a breakdown of each product.
- [Questions and drills](#i07-google-ecosystem-questions): all 38 questions with sources, a way into each, and timed drills.
- [Voices and operators](#i07-google-ecosystem-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMB Sigma PM Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 19 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 6 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [s206.q4cdn.com](https://s206.q4cdn.com/479360582/files/doc_financials/2026/q3/2026q3-alphabet-earnings-release.pdf)
[^2]: [mdm.co](https://mdm.co/alphabet-q3-2026-earnings-ai-modes-monetization-penalty)
[^3]: [singjupost.com](https://singjupost.com/alphabet-googl-q3-2026-earnings-call-transcript/)
[^4]: [gs.statcounter.com](https://gs.statcounter.com/os-market-share/mobile/india)
[^5]: [gs.statcounter.com](https://gs.statcounter.com/search-engine-market-share/all/india)
[^6]: [blog.google](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/)
[^7]: [blog.youtube](https://blog.youtube/creator-and-artist-stories/youtube-partner-program-explained/)
[^8]: [iclarified.com](https://iclarified.com/98343/judge-preserves-apples-multibillion-dollar-google-search-deal-in-antitrust-ruling)
[^9]: [sec.gov](https://sec.gov/Archives/edgar/data/1652044/000165204426000018/goog-20251231.htm)
[^10]: [android-developers.googleblog.com](https://android-developers.googleblog.com/2026/03/a-new-era-for-choice-and-openness.html)
[^11]: [tech.yahoo.com](https://tech.yahoo.com/ai/articles/openai-launches-browser-compete-google-170334034.html)
[^12]: [searchengineworld.com](https://searchengineworld.com/google-maps-the-latest-to-pass-2-billion-monthly-users-gets-gemini)
[^13]: [eweek.com](https://eweek.com/news/google-gmail-ai-summaries-global-rollout)
[^14]: [roic.ai](https://roic.ai/news/openais-chatgpt-surpasses-900-million-weekly-users-50-million-paying-subscribers-02-27-2026)
[^15]: [productgrowth.in](https://productgrowth.in/insights/fintech/phonepe-google-pay-upi-share-september-2026/)
[^16]: [hlc.com](https://hlc.com/en/publications/india-introduces-mandatory-labelling-for-ai-and-3hour-takedown-for-illegal-content)
[^17]: [livelaw.in](https://livelaw.in/amp/top-stories/digital-personal-data-protection-rules-2025-notified-309928)
[^18]: [gov.uk](https://gov.uk/government/news/cma-secures-fairer-deal-for-publishers-and-improves-google-search-services-in-uk)
[^19]: [aiweekly.co](https://aiweekly.co/alerts/alphabet-posts-1276b-q3-with-google-cloud-up-103-to-307b-as-2027-capex-set-to)
[^20]: ISB BTC Handbook 2026, p.167
[^21]: IIMA ProdMan PrepBook 2025-26, p.291
[^22]: ISB BTC Handbook 2026, p.132
[^23]: ISB BTC Handbook 2026, p.74
[^24]: ISB BTC Handbook 2026, p.109
[^25]: IIMB Sigma PM Casebook 2025-26, p.44
[^26]: ISB BTC Handbook 2026, p.172
[^27]: ISB BTC Handbook 2026, p.141
[^28]: ISB BTC Handbook 2025, p.110
