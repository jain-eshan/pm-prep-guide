---
id: i01-payments-upi
title: "Payments and UPI"
section: industries
order: 2
minutes: 15
level: playbook
status: spot-checked
as_of: 2026-12-02
edited: 2026-12-17
summary: "How India's payment network, apps and gateways make money, why the UPI merchant fee and the 30 percent cap matter, who the players are, and the questions you're likely to get."
prereqs: []
group: industries
industry: i01-payments-upi
related: [i17-banking-lending-cards, i18-wealth-insurance-crypto, i27-public-digital-infrastructure-agritech, razorpay-checkout-conversion]
tags: [industry-playbook, payments-and-fintech, upi, npci, payment-aggregators]
---

# Payments and UPI

If you're interviewing at a payments company, or you get a case that touches UPI (Unified Payments Interface), India's instant bank-to-bank payment system, expect to be asked how these apps make money when UPI is free. This brief takes about 15 minutes and covers how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** move money between two people or businesses, safely and in seconds. In India that mostly means UPI, a payment network run by NPCI (the National Payments Corporation of India) that costs the payer nothing. Consumers use it through apps such as PhonePe, Google Pay and Paytm. Merchants use gateways such as Razorpay, Juspay, Cashfree and Pine Labs.
- **The scale:** 24.72 billion UPI payments worth ₹31.13 lakh crore in November 2026,[^1] a record 824 million a day.[^2]
- **The money:** the law has barred fees on UPI payments since 2020,[^3] so apps earn from what they sell around the payment, which is loans, insurance, devices and ads. Gateways earn fees on cards and online checkout.
- **What's changing:** a 0.4% fee on merchant payments above ₹2,000 was announced on 15 Sep 2026, deferred on 13 Oct, and had no new date at the end of November.[^4] A cap of 30% on any one app's share is due on 31 Dec 2026, and there are reports it may be deferred a third time.[^5]
- **Companies to know:** PhonePe, Google Pay, Paytm, Razorpay, CRED and NPCI itself.

If I had one minute on this industry in an interview, I'd say that apps earn nothing per UPI payment, so they compete on trust, success rate and what they can sell on top. I'd add that the fee would change which merchants are worth serving, and that a gateway does well when its merchants never have to think about payments.

## How the money flows

Take a ₹150 chai payment. It passes through four parties and ends with a confirmation, and today none of them charges the shop:

```diagram
type: flow
title: Path of a ₹150 chai payment
steps:
  - Payer's app | PhonePe, Google Pay or Paytm reads the shop's QR code and asks for the UPI PIN
  - Payer's bank | Checks the PIN and the balance, then takes out ₹150
  - NPCI | Passes the request from the payer's bank to the shop's bank
  - Shop's bank | Credits the shop's account, usually within seconds
  - Confirmation | The shop's speaker box says "received" and the payer sees success
```

Nobody earns on the payment itself. Since 1 Jan 2020 the law has barred charges on UPI,[^3] and the government pays banks and apps an incentive instead: ₹3,631 crore in FY24 (the financial year to March 2024),[^6] and ₹2,000 crore budgeted for FY27.[^7] Companies make their money on the things around it:

| Revenue line | Who pays | Example |
|---|---|---|
| Lending, insurance and wealth products | Lenders, insurers, fund houses | Paytm earned ₹912 crore from them against ₹1,434 crore from payment services in the September 2026 quarter[^8] |
| Devices (speaker boxes, card machines) | Merchants, as a subscription | Paytm had 1.64 crore merchants on paid subscriptions, devices included, in the same quarter[^8] |
| Gateway fees on cards and online checkout | Merchants | Gateway commissions were ₹481 crore of Cashfree's ₹640 crore FY25 revenue[^9] |
| The new UPI fee, called the MDR (merchant discount rate): a charge the shop pays on each payment | Merchants paid above ₹2,000 | 0.4%, capped at ₹300; a flat ₹5 for railways, telecom, insurance, fuel and farm inputs. Not yet in force[^10] |

**The payment brings in the users, and the money comes from selling them other things.** If you remember one line from this brief, I'd pick that one. PhonePe earned ₹7,920 crore of operating revenue in FY26 while spending ₹1,907 crore on payment processing and ₹956 crore on advertising and promotion.[^11]

You may be asked who gets the new fee if it starts. ET BFSI, the Economic Times' banking and finance desk, reports 40% to the customer's bank, 30% to the shop's bank, 20% to the UPI app and 10% to the bank behind the app, though NPCI hasn't confirmed it. On a ₹10,000 payment that is ₹40, split ₹16, ₹12, ₹8 and ₹4. Gateways have no fixed share and are negotiating for part of the shop's bank's slice.[^12]

## The players

UPI shares are for October 2026, from NPCI data.[^13]

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [PhonePe](#i01-payments-upi-companies~phonepe) | UPI app plus insurance, loans, wealth and devices | 45.3% of UPI payments | Reach, success rate, merchant base | ₹2,792 crore reported loss in FY26, about ₹364 crore once non-cash stock costs and a write-down are removed;[^11] its stock-market listing (IPO) paused in March 2026[^14] |
| [Google Pay](#i01-payments-upi-companies~google-pay) | UPI app plus credit, including the Flex card launched in Dec 2025[^15] | 32.1% | Android reach, the Google brand | Lost about five points of share in a year, from 37.4% in October 2025[^5] |
| [Paytm](#i01-payments-upi-companies~paytm) | Payments, devices, financial products | 7.96%; ₹225 crore profit in the Sep 2026 quarter[^8] | Merchant devices, financial products | Trust: its payments bank was removed from the list of scheduled banks on 7 Oct 2026[^16] |
| [Navi](#i01-payments-upi-companies~navi) | UPI app plus lending | 5.04%, its first month above 5% | Fast growth with new users | Earns little per payment so far |
| [Razorpay](#i01-payments-upi-companies~razorpay) | Online gateway, payouts, banking, credit | FY25 revenue ₹3,783 crore, up 65%;[^17] IPO papers filed confidentially on 12 Jun 2026[^18] | Developer tools, small-business base | Slipped into a loss in FY25[^19] |
| [Juspay](#i01-payments-upi-companies~short-cards) | Software that sends each payment to the route most likely to succeed | FY25 profit ₹62.3 crore[^20] | Success-rate engineering for big merchants | Sells only to businesses |
| [Pine Labs](#i01-payments-upi-companies~short-cards) | In-store card machines, checkout, lending | Listed; turned profitable in the Jan to Mar 2026 quarter[^21] | Large brands, devices | Shoppers moving from cards to UPI at the counter |
| [CRED](#i01-payments-upi-companies~cred) | Credit-card bill payments and rewards | Meta took a stake at a $4.5 billion valuation on 22 Jun 2026 | Affluent members with high credit scores | Founder Kunal Shah left that month for a top role at WhatsApp[^22] |
| [NPCI](#i01-payments-upi-companies~upi-and-the-npci-rails) | Runs UPI itself | 24.72 billion payments in Nov 2026 | Every bank and app is on it | An outage hits every bank and app at once |

Full breakdowns: [PhonePe](#i01-payments-upi-companies~phonepe), [Google Pay](#i01-payments-upi-companies~google-pay), [Paytm](#i01-payments-upi-companies~paytm), [Razorpay](#i01-payments-upi-companies~razorpay), [CRED](#i01-payments-upi-companies~cred), [UPI and the NPCI rails](#i01-payments-upi-companies~upi-and-the-npci-rails), [UPI Circle](#i01-payments-upi-companies~upi-circle), [Stripe](#i01-payments-upi-companies~stripe), [Navi](#i01-payments-upi-companies~navi) and [Amazon Pay India](#i01-payments-upi-companies~amazon-pay-india). [Short cards](#i01-payments-upi-companies~short-cards) for 24 more.

The top two apps hold about 77% of UPI payments, against 85% two years ago.[^5] The cap is meant to spread that further, though Reuters reports the fee income may help the leaders instead.[^23] Any of these apps can be replaced in one tap, so I'd put the leaders' hold down to trust and habit more than features.

## What PMs here worry about

- **Failed payments.** The IIM Ahmedabad (IIMA) prep book puts a healthy success rate above 95%.[^24] At about 25 billion payments a month, one point of success rate is some 250 million payments. That's why PMs watch failures by bank and by app version every day.
- **"Debited, not credited".** The money has left one account and hasn't reached the other, and the user has no idea where it went. This is where people stop trusting an app. The PM has to decide what to show in the first ten seconds and what refund time to promise.
- **Fraud and scams.** The common ones are fake payment requests (a scammer sends a request to pay, and the victim approves it thinking they will receive money), screen-sharing scams, and mule accounts (bank accounts rented out to move stolen money). Every new feature, such as UPI Lite or credit on UPI, also gives scammers something new to try.
- **Merchants.** Paytm alone has 1.64 crore merchants on paid device subscriptions.[^8] Each one needs onboarding that works, a speaker box that stays online, and settlement a small shop can follow.
- **Rules that keep changing.** The fee came with a month's notice and was deferred two days before it started.[^25] The cap, first announced in Nov 2020, has been pushed back twice.[^5] So teams build features they can switch on and off when the rules change.
- **Clutter.** A payments app that also sells loans, gold and insurance gets crowded fast. The IIMA prep book's advice is to design the failure flow before the success flow.[^26]

## Metrics that matter

| For | North star: the one number that shows users getting value | Inputs to watch | Guardrails |
|---|---|---|---|
| A UPI app | Monthly paying users, or payments per active user | New users who make a first payment, success rate, repeat rate, share of users who also take a loan or insurance | Fraud losses, complaints, time stuck in pending |
| A gateway | Value of successful payments | Success rate by bank and by method, merchants who go live, uptime | Cost per payment, chargebacks (payments reversed after a customer dispute) |

If you need a number to compare against in an interview, the IIMA prep book gives three: a success rate above 95%, uptime of 99.95%, and lifetime value above three times the cost of acquiring a user.[^24] They're one book's rules of thumb, so say that when you use them.

When you're asked why a payments number fell, I'd walk down this tree from the top:

```diagram
type: tree
title: Why did UPI payments completed fall?
tree: |
  Payments completed
    Attempts started
      Traffic and mix (festival, season, an outage elsewhere)
      Entry points (QR, phone number, checkout inside another app)
    Success rate
      Technical failures (bank down, NPCI slow, app crash)
      Business failures (low balance, wrong PIN, limits)
      User gives up (PIN screen, pending states, a failed offer)
    Measurement
      Logging or dashboard bug
      Definition change (count or value, one app or all)
```

## Questions you will get

The first five were reported by candidates, the next two come from casebooks, and I've added the last three for practice. The [questions page](#i01-payments-upi-questions) has all 53, with sources and a way into each.

1. **"As the WhatsApp PM, how would you grow WhatsApp Pay's share?"** Reported at Acko.[^27] WhatsApp already has the reach. What it lacks is the habit and a reason for merchants to use it, so I'd start with sellers who already take orders in chat.
2. **"Raise a checkout's conversion rate from 25%."** Reported at Razorpay.[^28] Before you fix anything, find out how many people drop off before the Pay button and how many after it. [Run it as a case](#razorpay-checkout-conversion).
3. **"Write a concept note on cross-border payments."** Reported at Razorpay, as a take-home task before the interview.[^28] Pick one corridor and one user, such as freelancers paid from abroad, and say how the money moves and who earns.
4. **"With $1 million and 12 months, launch an offline payment device for small merchants."** Reported at Pine Labs.[^29] I'd sell a subscription and let the device come with it. Spend time on the field agents too, because they decide whether it spreads.
5. **"Postpaid payments conversion has fallen. Diagnose it."** Reported at Paytm.[^30] Split it by step (eligibility, approval, first use) and look for a recent change at the lending partner.
6. **"PhonePe transactions fell 12%, with third-party apps involved."** From the IIM Calcutta casebook.[^31] Ask what "third-party apps" means here, since it could be apps that use PhonePe's payment service or rival UPI apps. Then use the tree above: attempts or success rate first, then measurement.
7. **"30% of PhonePe users churn after three months."** From the XLRI casebook.[^32] Define churn first. Then cut by how users arrived and what they first paid for.
8. **"The 0.4% fee starts next week and you run Google Pay. What do you do in the first 60 days?"** Find the merchants whose typical payment is above ₹2,000, then watch for payments being split to dodge the fee.
9. **"Reported UPI fraud losses rose 20% in a quarter while volume was flat."** Split by fraud type (fake requests, mule accounts, account takeover) before you suggest any fix.
10. **"Should a UPI app lend from its own balance sheet or distribute bank credit?"** Distribution is quick and needs little capital. Lending earns more, but you carry the losses. Pick one and say what would change your mind.

## Go deeper

- [Industry primer](#i01-payments-upi-primer): the full money flow, the MDR debate step by step, credit on UPI, the technology stack, teen and family payments, the last 24 months in dated bullets, and how to approach the big strategy questions.
- [Companies](#i01-payments-upi-companies): 21 players in one table, then full breakdowns of PhonePe, Google Pay, Paytm, Razorpay, CRED, the NPCI rails, UPI Circle, Stripe, Navi and Amazon Pay.
- [Questions and drills](#i01-payments-upi-questions): all 53 questions with sources, a way into each, and timed drills.
- [Voices and operators](#i01-payments-upi-voices): what founders and operators have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- IIMC PM Casebook 2023-24
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
Cited: 24 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 2 Dec 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [zeebiz.com](https://zeebiz.com/india/news-upi-transactions-november-2026-24-72-billion-transactions-406248)
[^2]: [businesstoday.in](https://businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01)
[^3]: [terra-insight.com](https://terra-insight.com/insights/upi-zero-mdr-regime-section-269su-pss-act-india/)
[^4]: [bfsi.economictimes.indiatimes.com](https://bfsi.economictimes.indiatimes.com/amp/articles/bfsi-stocks-this-week-bank-nifty-falls-2-47-insurance-distributors-rally-on-irdai-review-panel/136225837)
[^5]: [business-standard.com](https://business-standard.com/industry/banking/mdr-delay-clouds-decision-on-dec-31-deadline-for-upi-market-share-cap-126113001181_1.html)
[^6]: [financialservices.gov.in](https://financialservices.gov.in/sites/default/files/2026-05/DFS-ANNUAL-REPORT-ENGLISH-2025-26.pdf)
[^7]: [folo.one](https://folo.one/deep-dives/upi-mdr-reimpose-amendment-bill-2026)
[^8]: [paytm.com](https://paytm.com/document/ir/financial-results/Earning-Release_Q2-FY-2027_INR_Paytm.pdf)
[^9]: [entrackr.com](https://entrackr.com/fintrackr/cashfree-posts-rs-640-cr-revenue-in-fy25-losses-rise-14-10533753)
[^10]: [financialservices.gov.in](https://financialservices.gov.in/sites/default/files/2026-09/FAQs---Merchant-Discount-Rate--MDR--on-Select-UPI--P2M--Transactions_0.pdf)
[^11]: [entrackr.com](https://entrackr.com/fintrackr/decoding-phonepe-fy26-the-rs-364-cr-loss-behind-the-rs-2792-cr-headline-12199210)
[^12]: [bfsi.economictimes.indiatimes.com](https://bfsi.economictimes.indiatimes.com/articles/upi-mdr-how-the-new-0-4-fee-will-flow-across-banks-and-fintechs/134683686)
[^13]: [inc42.com](https://inc42.com/buzz/navi-crosses-5-upi-market-share-as-phonepe-google-pay-slip-in-october/)
[^14]: [inc42.com](https://inc42.com/features/indian-startup-ipo-tracker-2026/)
[^15]: [blog.google](https://blog.google/intl/en-in/products/explore-communicate/flex-by-google-pay-reimagining-everyday-credit-for-india/)
[^16]: [upstox.com](https://upstox.com/news/market-news/stocks/paytm-shares-decline-10-goldman-sachs-analysts-flag-upi-cap-deadline-as-material-event/article-201510/)
[^17]: [entrackr.com](https://entrackr.com/fintrackr/razorpay-revenue-soars-65-in-fy25-gross-profit-crosses-rs-1200-cr-10567344)
[^18]: [inc42.com](https://inc42.com/buzz/razorpay-files-confidential-ipo-papers-to-raise-600-mn/)
[^19]: [inc42.com](https://inc42.com/buzz/razorpay-slips-into-red-in-fy25-revenue-zooms-65-yoy/)
[^20]: [inc42.com](https://inc42.com/buzz/juspay-turns-profitable-in-fy25-posts-inr-62-cr-net-profit/)
[^21]: [economictimes.indiatimes.com](https://economictimes.indiatimes.com/markets/stocks/earnings/pine-labs-q4-results-co-turns-black-logs-rs-59-crore-profit-on-17-revenue-jump/articleshow/131309690.cms)
[^22]: [inc42.com](https://inc42.com/buzz/kunal-shah-leaves-cred-for-top-role-at-whatsapp/)
[^23]: [reuters.com](https://reuters.com/world/india/big-get-bigger-indias-upi-fee-shift-entrench-dominant-incumbents-2026-09-22/)
[^24]: IIMA ProdMan PrepBook 2025-26, p.137
[^25]: [livemint.com](https://livemint.com/money/upi-transactions-above-2-000-0-4-mdr-deferred-until-after-diwali-says-npci-11791878899700.html)
[^26]: IIMA ProdMan PrepBook 2025-26, p.138
[^27]: ISB BTC Handbook 2026, p.69
[^28]: ISB BTC Handbook 2026, p.109
[^29]: ISB BTC Handbook 2026, p.140
[^30]: ISB BTC Handbook 2026, p.90
[^31]: IIMC PM Casebook 2023-24, p.47
[^32]: XLRI Prometheus PM Casebook 2025, p.148
