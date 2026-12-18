---
id: i16-gaming
title: "Gaming"
section: industries
order: 17
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-15
summary: "How games make money, what India's real-money ban and lower store fees changed, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i16-gaming
tags: [industry-playbook, gaming]
---

# Gaming

"Revenue from your favourite game fell 20 percent. Find the cause." Candidates have been asked a version of that at Zynga, and it's hard to answer if you don't know who in a game pays and how much the app store takes. This brief takes about 15 minutes. It covers both, along with what PMs here worry about and the other questions you're likely to get at a gaming company or app store. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** games sell time and status. A game is a loop a player wants to repeat: act, get a reward, see some progress and come back tomorrow.
- **The money:** in free-to-play (the game costs nothing, extras cost money) a minority of players pay for items and passes, and the rest may watch ads. Console and PC sell games and subscriptions. Creator platforms such as Roblox share spend with the people who build the games. Newzoo, a research firm, forecasts $213.9B of games revenue worldwide in 2026, 57% of it on mobile.[^1]
- **What's changing:** India banned real-money games (paid entry for cash prizes) under the Promotion and Regulation of Online Gaming Act 2025, called the Act below, and the challenge is in the Supreme Court.[^2][^3] App store fees are being cut and fought over.[^4][^5] Worries about child safety are turning into age checks and lawsuits.[^6][^7]
- **Companies to know:** Dream11, Nazara, Ludo King, BGMI (Battlegrounds Mobile India, Krafton's India game), Free Fire and Roblox. Related briefs: [ad tech](#i15-adtech-martech), [payments and UPI](#i01-payments-upi), [streaming](#i09-streaming-music-entertainment) and [devices](#i21-devices-hardware-wearables).

Asked to sum up gaming in a minute, I'd start with the store, because its fee decides how much of each sale the studio keeps. Then I'd say that safety work now moves growth numbers, and that a PM here has to plan for regulation the way they'd plan for any other input to the product.

## How the money flows

Take a Rs 99 pack bought inside a mobile game in India. The app store collects the money before the studio sees any of it:

```diagram
type: flow
title: Path of a Rs 99 in-app purchase in India
steps:
  - Player taps the offer | A starter pack or pass at a rupee price point, shown at a moment of need
  - Store checkout | Google Play or the App Store takes over and acts as the seller of record
  - Payment | Card, UPI or another method the store supports
  - Tax and fee | GST on the digital service, then the store's fee
  - Item granted | The store confirms the purchase and the game hands over the item
  - Studio is paid | It receives what is left after tax and fee
```

Here's the arithmetic, with assumptions I've made up for the example. If the Rs 99 includes 18% GST (goods and services tax), the pre-tax amount is Rs 83.90. A 15% store fee leaves the studio Rs 71.31 and a 30% fee leaves Rs 58.73. If you use this in an interview, say what you're assuming: that the India price includes GST, and that tax comes off before the fee.

| Revenue line | Who pays | Size or rate, with date |
|---|---|---|
| In-app purchases | The few players who buy | Garena, Free Fire's owner: 10.2% of quarterly active users paid, about $1.33 of bookings (cash sold to players) per user, quarter to Sep 2026[^8] |
| Rewarded video ads (watch for a bonus) | Advertisers | India eCPM (earnings per thousand ad views) of $2.43 in 2025[^9] |
| Premium games and repeat spend | Players | Take-Two, owner of Zynga and Grand Theft Auto: 81% of net bookings (sales in the period) was recurrent consumer spending, quarter to Sep 2026[^10] |
| Creator platform | Players pay Roblox; Roblox pays creators | Payouts of $403M, 24% of bookings, quarter to Sep 2026[^6] |
| Subscriptions | Players | Xbox content and services fell 2% on lower Game Pass revenue, quarter to Sep 2026[^11] |

The fee depends on the store. Valve's Steam, the main PC game store, kept 24% on average of other publishers' sales in 2025.[^12] Epic charges 12%, and nothing on the first $1M per app per year.[^13] Outside the US, UK and EEA (the European Economic Area), which includes India, Google Play's rate has been 15% on the first $1M of a developer's yearly revenue and 30% above it, with a new, lower structure due worldwide by September 2027.[^14][^4] In the US, developers can link out to a web checkout with no Apple commission after an April 2026 ruling, and the Supreme Court there has agreed to hear Apple's appeal.[^5][^15]

Most of this brief comes back to one fact: **a few players pay, and the store takes its cut before the studio sees anything.**

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Dream11](#i16-gaming-companies~dream11) (Dream Sports) | Was paid fantasy sports contests; now free play, ads and creator watch-alongs | 250M+ users, a company claim, Dec 2025[^16] | Sports data, cash, the FanCode streaming business | Lost about 95% of group revenue to the Act[^17] |
| [Ludo King](#i16-gaming-companies~ludo-king) (Gametion) | Free, with ads and small packs | 1 billion+ Google Play downloads, Sep 2026[^18] | A game everyone already knows | Under $0.01 revenue per Android download, Apr 2024[^19] |
| [Nazara](#i16-gaming-companies~nazara) | Listed Indian group: kids' apps, PC and console, esports, ads | Rs 803 crore revenue, Jul to Sep 2026[^20] | Spread across many businesses | Wrote down a Rs 9.1 billion stake in a real-money business[^21] |
| [Krafton](#i16-gaming-companies~krafton-bgmi) (BGMI) | Free-to-play with passes and cosmetics; esports (competitive play) | Over 260M downloads, Nov 2026[^22] | A global brand, PUBG, and an India subsidiary | A government order removed BGMI from stores in 2022 |
| [Garena](#i16-gaming-companies~garena) (Sea) | Free Fire, free with in-game sales | 671.7M quarterly active users, Sep 2026[^8] | Runs on cheap phones | Leans on one ageing game |
| [Roblox](#i16-gaming-companies~roblox) | Creator platform selling its own currency, Robux | 138M daily users, Jul to Sep 2026[^23] | Creators build the games | Daily users down 9% and bookings down 12% on a year earlier[^6] |
| [Steam](#i16-gaming-companies~steam-and-valve) (Valve) | PC game store taking a cut of sales | Peak of 43.5M people online at once, 11 Oct 2026[^24] | Players' libraries and friends are there | Publishes no revenue; its own hardware is priced high |
| [Zynga](#i16-gaming-companies~short-cards) (Take-Two) | Mobile titles such as FarmVille and Words With Friends | $707.6M mobile net bookings, Jul to Sep 2026[^10] | A portfolio of long-running casual games | Down from $818.1M a year earlier[^10] |

Full breakdowns: [Dream11](#i16-gaming-companies~dream11), [MPL](#i16-gaming-companies~mpl), [Games24x7](#i16-gaming-companies~games24x7), [Ludo King](#i16-gaming-companies~ludo-king), [Roblox](#i16-gaming-companies~roblox), [Steam and Valve](#i16-gaming-companies~steam-and-valve), [Epic Games](#i16-gaming-companies~epic-games), [Krafton](#i16-gaming-companies~krafton-bgmi), [Garena](#i16-gaming-companies~garena) and [Nazara](#i16-gaming-companies~nazara). [Short cards](#i16-gaming-companies~short-cards) for 8 more.

The [companies page](#i16-gaming-companies) also has a table that puts the players next to each other.

## What PMs here worry about

- **A rule that switches revenue off.** Dream11 lost about 95% of its revenue when India ended paid contests.[^17] I'd want a plan for what happens to each revenue line if a rule changes.
- **One hit carrying the year.** Take-Two's net bookings fell 18% in the quarter to September 2026, while its full-year guide of $8.0B to $8.2B leaned on the launch of Grand Theft Auto VI, dated 19 November 2026.[^10]
- **Safety against growth.** Roblox's daily users fell 9% on the year as age checks spread, and it booked $49M of settlement expense in one quarter.[^6] In April 2026 it settled with three US states for $35.8M.[^7]
- **How little each player in India spends.** ARPPU (average revenue per paying user) was $3 in casual games against $15 in mid-core games, the deeper, more demanding kind.[^9] Casual games reach more people, and mid-core games earn more from each one who pays.
- **The store's share.** A web shop can raise what you keep, but then payment, tax and fraud become your work.[^4][^5]
- **Cheap phones.** Krafton announced BGMI Air, about 1GB to download, for budget phones, with 14 million pre-registrations and a launch date of 10 December 2026.[^22]

## Metrics that matter

For a free-to-play game, I'd make the north star, the one number that shows users getting value, **monthly paying players**. It only rises if people stay and find something worth buying.

```diagram
type: tree
title: Driver tree for a free-to-play mobile game
tree: |
  Monthly paying players
    Active players
      Installs, paid and organic, and cost per install
      Day 1, Day 7 and Day 30 retention
      Sessions per day and session length
    Share who pay
      First purchase within 7 days
      Offer fit (starter pack, season pass, rupee price points)
      Payment success rate (UPI, cards, carrier billing)
```

Money is paying players times what each spends, plus ad views times eCPM, minus the store's cut. If paying players fall while installs hold, look at Day 7 retention first. If retention is flat, check whether the offer changed or payments started failing.

Keep an eye on chat reports and bans, spend and playtime by under-18s, refunds and complaints, and crashes on low-end phones, because those are the guardrails. For a creator platform, watch bookings per daily user and what creators are paid.

## Questions you will get

All but the last of these were reported by candidates, and I've added number ten for practice. The full list is on the [questions page](#i16-gaming-questions), with sources and a way into each.

1. **"Revenue of your favourite game, or Zynga's Harry Potter app, fell 20 percent. Find the cause."** Reported at Zynga, Product Manager round 1.[^25] Split revenue into players, the share who pay and what they spend. Rule out tracking and release faults before you look at anything else, inside the game or outside it.
2. **"Ludo retention fell 10 percent after a feature launch. Why?"** Reported at WinZo, Product, Strategy and Growth rounds 1 and 2.[^26] Compare players who got the feature with those who didn't, then walk through the game from lobby to match end.
3. **"Downloads of the app file from the company website fell sharply. What could be the reason?"** Reported at Head Digital Works, Senior Product Manager round 3.[^27] There are five steps here: visit, click, download start, download finish, install. Find the one that broke.
4. **"Create a metric that correlates strongly with revenue for the game Poker."** Reported at Zynga, Associate Product Manager round 2.[^28] I'd pick something that happens before a chip purchase and that a team can change.
5. **"Improve PUBG to increase retention."** Reported at Zynga, Associate Product Manager round 2.[^28] Choose one kind of player, then look at match quality, squad ties and season rewards for them.
6. **"Take Ludo King: pain points, fixes, success metrics, then double its revenue in a year."** Reported at Zynga, Product Manager 1 round 2.[^26] Fix one moment first. After that, grow revenue from ads and packs without hurting retention.
7. **"Build an influencer program for Dream11."** Reported at Dream11, Manager Product round 1.[^29] The app now leans on creators, so cover who creates, who watches and what rules apply.
8. **"Create a subscription plan for a game: the benefits and the price."** Reported at Zynga, Associate Product Manager round 3.[^28] Work out what the same player already brings in from ads and small packs, because the subscription has to beat that.
9. **"What do you make of the new GST and rules for online gaming?"** Reported at WinZo, round 3, a founder call.[^30] State the rule with its date and its effect on revenue and users. Then say what you'd do about it.
10. **"Price a premium PC game on Steam for Indian buyers."** Start from what the buyer can pay, then check what your price does to other regions.

## Go deeper

- [Industry primer](#i16-gaming-primer): the money flow in full, market figures, the rules step by step, the last 24 months, India against global, model P&Ls.
- [Companies](#i16-gaming-companies): a players table, full breakdowns and short cards.
- [Questions and drills](#i16-gaming-questions): the question bank with sources, ways in, and timed drills.
- [Voices and operators](#i16-gaming-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- XLRI Prometheus PM Casebook 2025
- FMS ProdSoc Product Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 24 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 15 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [medianews4u.com](https://medianews4u.com/global-games-market-to-reach-213-9-billion-as-player-base-hits-3-7-billion-newzoo-report/)
[^2]: [scobserver.in](https://scobserver.in/cases/challenge-to-the-promotion-and-regulation-of-online-gaming-act-2025/)
[^3]: [agbrief.com](https://agbrief.com/news/india/06/08/2026/supreme-court-advances-challenge-to-indias-online-gaming-law/)
[^4]: [macrumors.com](https://macrumors.com/2026/06/24/google-play-store-fee-change/)
[^5]: [pulse.bot](https://pulse.bot/gaming/news/apple-loses-bid-to-pause-app-store-fee-changes-as-case-heads-to-supreme-court-698ba611-4a1e-41e6-9661-cf2ad6e26d10/)
[^6]: [sec.gov](https://sec.gov/Archives/edgar/data/0001315098/000162828026068235/ex991-q32026earningsshar.htm)
[^7]: [amp.claimsjournal.com](https://amp.claimsjournal.com/news/national/2026/04/22/337051.htm)
[^8]: [finviz.com](https://finviz.com/news/419799/sea-limited-reports-third-quarter-2026-results)
[^9]: [respawn.outlookindia.com](https://respawn.outlookindia.com/gaming/gaming-news/lumikai-india-gaming-market-1-5-billion-rmg-ban-2025)
[^10]: [sec.gov](https://sec.gov/Archives/edgar/data/0000946581/000162828026072175/ttwo2q27earningsrelease.htm)
[^11]: [shacknews.com](https://shacknews.com/article/151182/microsoft-msft-xbox-hardware-revenue-q1-fy27)
[^12]: [gamesmarket.global](https://gamesmarket.global/average-cut-for-all-non-valve-games-sold-on-steam-in-2025-was-24/)
[^13]: [pcgamer.com](https://pcgamer.com/gaming-industry/following-its-huge-win-over-apple-epic-says-it-will-take-even-less-money-from-developers-who-use-its-store)
[^14]: [support.google.com](https://support.google.com/googleplay/android-developer/answer/112622)
[^15]: [gvwire.com](https://gvwire.com/2026/06/30/supreme-court-to-hear-apple-appeal-of-contempt-in-epic-games-lawsuit/)
[^16]: [dreamsports.group](https://dreamsports.group/newsroom/dream11-pivots-from-gaming-to-a-sports-entertainment-platform/)
[^17]: [deccanherald.com](https://deccanherald.com/business/online-gaming-law-led-to-loss-of-95-of-group-revenue-scaling-other-portfolio-cos-now-dream-sports-3699380)
[^18]: [play.google.com](https://play.google.com/store/apps/details?id=com.ludo.king&hl=en_IN)
[^19]: [gamemakers.com](https://gamemakers.com/p/ludo-king-indias-king-of-downloads)
[^20]: [pocketgamer.biz](https://pocketgamer.biz/games-drive-nazara-to-record-843m-in-q2-fy27-revenue/)
[^21]: [pocketgamer.biz](https://pocketgamer.biz/nazaras-annual-revenue-rises-13-to-190m-despite-indias-gaming-act-and-94m-impairment/)
[^22]: [aninews.in](https://aninews.in/news/business/krafton-india-confirms-december-10-launch-for-bgmi-air-after-14-million-pre-registrations20261105134211/)
[^23]: [s27.q4cdn.com](https://s27.q4cdn.com/984876518/files/content_files/Roblox-Q3-2026-Earnings-Conference-Call-Transcript_.pdf)
[^24]: [xenospectrum.com](https://xenospectrum.com/en/steam-concurrent-record-game-discovery/)
[^25]: ISB BTC Handbook 2026, p.146
[^26]: ISB BTC Handbook 2026, p.116
[^27]: ISB BTC Handbook 2026, p.153
[^28]: ISB BTC Handbook 2026, p.161
[^29]: ISB BTC Handbook 2026, p.164
[^30]: ISB BTC Handbook 2026, p.145
