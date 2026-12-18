---
id: i18-wealth-insurance-crypto
title: "Wealth, insurance and crypto"
section: industries
order: 19
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-17
summary: "How brokers, insurers and crypto exchanges make money, why one rule change can move all of it, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i18-wealth-insurance-crypto
tags: [industry-playbook, wealth-insurance-and-crypto]
---

# Wealth, insurance and crypto

One candidate was asked how they'd destroy Zerodha if they had to. To answer that well you need to know where a broker's money comes from and which rule could take it away, and the same goes for an insurer or a crypto exchange. This brief takes about 15 minutes and covers all three: how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** there are three businesses in this brief. Wealth apps turn savings into holdings. Insurers sell a promise to pay if something goes wrong. Crypto exchanges let people trade tokens that no bank issues. In all three, ask which regulated or registered firm holds the money and carries the risk.
- **The money:** brokers earn a fee per order (brokerage) and interest on money they lend. Fund houses earn a fee on the assets they manage. Insurers earn what is left of premiums after claims and costs (the underwriting profit), plus investment income on the float (premium held before it is paid out). Exchanges earn trading fees and income on stablecoins (tokens pegged to a currency such as the dollar).
- **What's changing:** mostly the rules. SEBI (the markets regulator) has tightened futures and options, known as F&O: contracts whose value follows a share or an index. IRDAI (the insurance regulator) has a draft, not yet law, to cut what insurance sellers earn. Crypto in India has a tax but no law of its own.
- **Companies to know:** Zerodha, Groww, Policybazaar, Acko, Coinbase and CoinDCX. UPI is in the [payments and UPI](#i01-payments-upi) brief, lending and Navi in [banking and lending](#i17-banking-lending-cards), and hospitals and health claims in [healthcare](#i19-healthcare-pharma).

Whichever of the three you're asked about, I'd cover the same ground in my first minute. I'd say who holds the licence, and who pays and for what (each order, year or claim). Then I'd describe the worst day, which could be a crash, a claim or a hack, and name the rule that could move the business in one notification.

## How the money flows

Follow a SIP (systematic investment plan, a fixed sum invested every month) and you can see how little of the path the app controls:

```diagram
type: flow
title: Path of a ₹5,000 SIP order, from tap to units
steps:
  - Pick and mandate | The investor picks a fund and approves a repeat debit through UPI (India's instant bank payment system) or a bank mandate
  - Order sent | The app places the instalment with the fund house through an exchange platform or registrar (the firm that keeps the record of fund units)
  - Bank debit | ₹5,000 moves to the fund house's collection account
  - Cut-off | Money that arrives after the day's deadline gets the next business day's price
  - Units allotted | The registrar divides ₹5,000 by the NAV (the price of one unit) and credits the units
  - Fees run | The fund charges its yearly fee inside the NAV; a regular plan also pays the distributor
```

A regular plan is bought through a distributor who earns a yearly commission. A direct plan has none, so a direct-only app must earn some other way.

| Revenue line | Who pays | Example, with date |
|---|---|---|
| Brokerage | The trader, per order | Zerodha: ₹2,738 crore in FY26 (the year to March 2026), down 10.7%[^1] |
| Interest on client money and lending | The borrower, and the bank holding idle cash | Zerodha: ₹2,269 crore of interest income in FY26[^1] |
| Fund management fee | The investor, inside the fund | SBI Mutual Fund: ₹2,336 crore in April to September 2026, about 0.36% of assets a year (calculated)[^2] |
| Distributor commission on funds | The investor in a regular plan | Regular plans held 51.2% of mutual fund assets in September 2026[^3] |
| Underwriting margin and float | The policyholder | Acko General: claims took 66.3% of earned premium and running costs about 32.5%; ₹265.1 crore of investment income, FY26[^4] |
| Insurance marketplace revenue | The insurer | PB Fintech (Policybazaar): ₹2,177.7 crore of operating revenue on ₹9,385 crore of premium sold, July to September 2026 (revenue includes renewals and lending, so this is not a commission rate)[^5] |
| Trading fees and stablecoins | The trader and the stablecoin issuer | Coinbase: $1.22 billion revenue in July to September 2026, with $328 million from stablecoins in press coverage[^6] |

The pattern across all three is that **the licence holder keeps the money, and the line that pays best is often the one a rule can reprice.**

It helps to have one broker's numbers in your head. Using Groww's July to September 2026 figures, one active client brings about ₹4,598 of income a year and ₹2,164 of profit after tax, with 45% of income from F&O. That's a calculation from those figures, so don't present it as company accounts.[^7][^8]

## The players

NSE is the National Stock Exchange. An active client is one who has traded on it in the last 12 months.

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Groww](#i18-wealth-insurance-crypto-companies~groww) | Broker, mutual funds, lending | 1.37 crore active clients, Oct 2026[^9] | The first app for many new investors | Equity derivatives were 44.8% of income, Jul to Sep 2026[^10] |
| [Zerodha](#i18-wealth-insurance-crypto-companies~zerodha) | Flat-fee broker | 67.59 lakh active clients, Oct 2026[^9]; ₹4,283 crore profit, FY26[^1] | Trust and low cost | Brokerage income down 10.7% in FY26[^1] |
| [Angel One](#i18-wealth-insurance-crypto-companies~short-cards) | Discount broker, heavy in F&O | 69.98 lakh active clients, Oct 2026[^9] | 22.1% of retail equity derivatives turnover, Jul to Sep 2026[^11] | Exposed to every F&O rule |
| [Policybazaar](#i18-wealth-insurance-crypto-companies~policybazaar) (PB Fintech) | Insurance marketplace | ₹9,385 crore premium sold, Jul to Sep 2026[^5] | Comparison, renewals, claims help | The draft commission rules[^12] |
| [Acko](#i18-wealth-insurance-crypto-companies~acko) | Digital general insurer (motor, health) | ₹2,732 crore of premium written, FY26[^13] | Sells inside other companies' checkouts | Profit leaned on investment income[^4] |
| [LIC](#i18-wealth-insurance-crypto-companies~short-cards) | State life insurer | 59% of new life premium, Oct 2026 (calculated)[^14] | Agents and reach | Probably digital self-serve |
| [CoinDCX](#i18-wealth-insurance-crypto-companies~coindcx) | Indian crypto exchange, Coinbase-backed | Over 20.4 million users, Jul 2025 (company figure)[^15] | Rupee on-ramp and a global backer | Lost about $44 million in a Jul 2025 breach[^16] |
| [Coinbase](#i18-wealth-insurance-crypto-companies~coinbase) | US-listed exchange | $1.22 billion revenue, Jul to Sep 2026[^6] | Stablecoin and subscription income | Revenue down 35% year on year[^6] |

Full breakdowns: [Zerodha](#i18-wealth-insurance-crypto-companies~zerodha), [Groww](#i18-wealth-insurance-crypto-companies~groww), [Upstox](#i18-wealth-insurance-crypto-companies~upstox), [PolicyBazaar](#i18-wealth-insurance-crypto-companies~policybazaar), [Acko](#i18-wealth-insurance-crypto-companies~acko), [Digit Insurance](#i18-wealth-insurance-crypto-companies~digit-insurance), [Robinhood](#i18-wealth-insurance-crypto-companies~robinhood), [Coinbase](#i18-wealth-insurance-crypto-companies~coinbase) and [CoinDCX](#i18-wealth-insurance-crypto-companies~coindcx). [Short cards](#i18-wealth-insurance-crypto-companies~short-cards) for 9 more.

Groww had 29.3% of NSE active clients in October 2026, Angel One 15.0% and Zerodha 14.5%.[^17]

## What PMs here worry about

- **F&O losses and the rules that follow.** SEBI's study found 87.7% of individual F&O traders lost money in FY26, on average about ₹1.17 lakh.[^18] Individual traders fell from 98.1 lakh in FY25 to 78.6 lakh in FY26 after the curbs.[^19] So a broker that grows on this user is growing on money the regulator wants to shrink.
- **Commission caps.** IRDAI's paper of 23 September 2026 would take general insurers' spending limit on commission and running costs from 30% of premium to 20% over five years. It's still a draft, but PB Fintech shares fell 48% between the paper and 2 November.[^20][^12]
- **Accounts that do nothing.** In August 2026 India had about 23.8 crore demat accounts (where shares are held) but about 4.6 crore NSE active clients, a ratio of 19.3%.[^21]
- **Slow or rejected claims.** About 8% of health claims were rejected in FY25, and grievances on IRDAI's complaint portal rose 41% to 1.37 lakh.[^22] A cashless request (the insurer pays the hospital directly) must be decided in one hour, and discharge approved in three.[^23]
- **Security.** CoinDCX lost about $44 million in July 2025 and kept user funds whole.[^16] Even so, one breach can undo years of trust.
- **A price you don't control.** Crypto trading follows the market. Coinbase's revenue in July to September 2026 was down 35% year on year.[^6] India also takes 30% of crypto gains and deducts 1% tax at source (TDS) on transfers above a yearly limit, and about 73% of Indian volume had moved offshore by FY25.[^24]

## Metrics that matter

For a broker, the north star, the one number that shows users getting value, is **contribution across funded active clients**. That means how many people keep money in the account and still use it, times what each earns you after the cost to serve them. Watch the client count beside it, so you don't chase empty accounts.

```diagram
type: tree
title: Driver tree for a discount broker
tree: |
  Contribution across the client base
    Funded active clients
      New accounts funded and active within 30 days
      Dormant clients brought back
      Minus clients who leave
    Contribution per active client
      Orders per client times brokerage per order
      Margin trading (money lent to buy shares) and interest
      Mutual fund and other wealth income
      Minus cost to serve and support
```

If contribution falls while funded active clients hold steady, I'd check orders per client before acquisition, because a new F&O rule or a quiet market cuts trading first.

As guardrails, use outage minutes at market open, complaints and regulator notices, and the share of F&O clients who lose money.

The other two businesses need a different tree. An insurer watches persistency (policies still in force after 13 months), claim settlement time and the combined ratio (claims plus costs over premium; below 100% means underwriting makes a profit). An exchange watches trading volume times take rate (its cut of each trade), stablecoin balances and security incidents.

## Questions you will get

Seven of these were reported by candidates. Number eight is from a casebook, nine is from a handbook's practice list, and ten is one I've added. The rest are on the [questions page](#i18-wealth-insurance-crypto-questions), with sources and a way into each.

1. **"Your favourite product is Zerodha: if you had to destroy it, how would you do it?"** Reported at Games24x7, Product Manager round 1.[^25] Before you name an attack, say what "destroy" means (its profit, its clients or its standing) and where the money comes from.
2. **"An auto-insurance marketplace sees insurer prices rise 5% and its commission fall 10%. Find the causes and protect the bottom line."** Reported at Ethos, Product Manager round 2.[^26] Separate what the price rise does to conversion from what the commission cut does to revenue.
3. **"You are CEO of an insurer and claims surge suddenly. Do you continue the business?"** Reported at OLX, round 1.[^27] It depends on whether this is a one-off event, a pricing error or fraud. Find that out first.
4. **"Estimate how many insurance claims, and how much money, an insurer or the market pays in a year."** Reported at HiLabs, Product Manager round 1.[^28] Draw a tree and label every assumption. Premium collected gives you a number to check the answer against.
5. **"How would you launch Gemini Exchange in India, and is crypto viable in the long term?"** Reported at Gemini Intergalactic, Product Manager round 4.[^29] Start with tax and registration, then the product. The second half asks for your view, so give one.
6. **"Design an MVP for EMI payment on the Navi insurance app that must launch in 15 days."** Reported at Navi, Associate Product Manager round 2.[^30] An MVP is the smallest version that tests the idea, and EMI is payment in instalments. With 15 days, I'd cut the scope to one buyer and one screen.
7. **"Design a product for early retirement and financial freedom for young adults."** Reported at Acko, Product Manager 1 round 2.[^31] It's tempting to offer a whole shelf of products. Pick one saver and one habit.
8. **"Strategise to double the daily active users of Zerodha."** From the IIM Calcutta casebook.[^32] Daily use follows the market, so ask what would bring someone back on a quiet day.
9. **"Cross-sell insurance on Ola rides without hurting booking conversion. Where in the flow, and what is the stop rule?"** Protect the booking first, and name the number at which you'd pull the offer.[^33]
10. **"Improve a broking app so fewer retail traders blow up in F&O without killing the revenue line."** Say what harm you're cutting and how much revenue you'd accept losing to do it.

## Go deeper

- [Industry primer](#i18-wealth-insurance-crypto-primer): money flows, value chain, order and claim paths, market figures, rules, the last 24 months, India against global, model P&Ls and unit economics.
- [Companies](#i18-wealth-insurance-crypto-companies): a players table, full breakdowns of nine companies and short cards on others.
- [Questions and drills](#i18-wealth-insurance-crypto-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i18-wealth-insurance-crypto-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMC PM Casebook 2023-24
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 24 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 17 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [inc42.com](https://inc42.com/buzz/zerodhas-bland-fy26-net-profit-up-a-mere-1-at-₹4238-cr-top-line-at-fy25-level/)
[^2]: [theweek.in](https://theweek.in/wire-updates/business/2026/10/29/sbi-mutual-fund-s-aum-rises-10-pc-to-rs-13-1-lakh-cr-h1-operating-profit-up-11pc.html)
[^3]: [cafemutual.com](https://cafemutual.com/news/industry/39269-who-are-the-big-daddies-in-the-regular-plan-business)
[^4]: [inc42.com](https://inc42.com/buzz/ipo-bound-acko-turns-profitable-posts-₹43-6-cr-profit-in-fy26/)
[^5]: [inc42.com](https://inc42.com/buzz/pb-fintech-q2-pat-jumps-42-to-₹192-cr-revenue-increases-35/)
[^6]: [theblock.co](https://theblock.co/news/business/2026-10-30-coinbase-q3-net-income-jumps-432189)
[^7]: [resources.groww.in](https://resources.groww.in/web-assets/media-library/2026/10/Shareholders%E2%80%99%20Letter%20dated%20October%2014,%202026.pdf)
[^8]: [inc42.com](https://inc42.com/buzz/brokers-in-september-groww-strengthens-lead-angel-one-closes-in-on-zerodha/)
[^9]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/angel-one-overtakes-zerodha-clients-cmw53qjyt00222wobaygrh9pf)
[^10]: [inc42.com](https://inc42.com/buzz/groww-q2-profit-jumps-54-yoy-to-%e2%82%b9725-cr-revenue-rises-47/)
[^11]: [freepressjournal.in](https://freepressjournal.in/business/angel-one-net-profit-jumps-582-to-335-crore-in-q2-fy27-total-users-reach-4-crore)
[^12]: [inc42.com](https://inc42.com/buzz/pb-fintechs-shares-hit-fresh-low-of-₹928-1-down-48-since-irdais-proposed-insurance-overhaul/)
[^13]: [acko-cms.ackoassets.com](https://acko-cms.ackoassets.com/Annual_Report_2025_26_5a621e575b.pdf)
[^14]: [psuwatch.com](https://psuwatch.com/newsupdates/life-insurers-post-26-growth-in-new-business-premiums-to-rs-42914-cr-in-oct)
[^15]: [theblock.co](https://theblock.co/post/374683/coinbase-invests-coindcx)
[^16]: [outlookbusiness.com](https://outlookbusiness.com/corporate/coinbase-doubles-down-on-india-invests-in-coindcx-at-245-bn-valuation)
[^17]: [analyticsinsight.net](https://analyticsinsight.net/news/angel-one-beats-zerodha-to-become-india-s-no-2-broker-groww-adds-3-lakh-clients)
[^18]: [openthemagazine.com](https://openthemagazine.com/business/sebi-fo-loss-study-explained-why-9-in-10-retail-traders-lost-91685-crore-in-fy26)
[^19]: [outlookbusiness.com](https://outlookbusiness.com/markets/retail-investor-losses-in-fo-segment-fall-18-to-91685-cr-in-fy26)
[^20]: [policycircle.org](https://policycircle.org/industry/irdais-commission-caps-insurance/)
[^21]: [businesstoday.in](https://businesstoday.in/personal-finance/story/demat-accounts-are-growing-faster-than-active-investors-what-does-it-mean-for-brokerages-554079-2026-09-09)
[^22]: [newsbytesapp.com](https://newsbytesapp.com/news/business/1-in-12-health-insurance-claims-rejected-in-fy25-irdai/story)
[^23]: [businesstoday.in](https://businesstoday.in/personal-finance/insurance/story/health-insurance-irdai-sets-3-hour-time-limit-for-insurers-to-clear-cashless-claims-details-here-431354-2024-05-29)
[^24]: [businesstoday.in](https://businesstoday.in/crypto/story/bt-big-story-why-crypto-is-still-thriving-among-indian-investors-558385-2026-09-29)
[^25]: ISB BTC Handbook 2026, p.152
[^26]: ISB BTC Handbook 2026, p.78
[^27]: ISB BTC Handbook 2026, p.171
[^28]: ISB BTC Handbook 2026, p.153
[^29]: ISB BTC Handbook 2026, p.132
[^30]: ISB BTC Handbook 2026, p.170
[^31]: ISB BTC Handbook 2026, p.69
[^32]: IIMC PM Casebook 2023-24, p.98
[^33]: ISB BTC Handbook 2026, p.185
