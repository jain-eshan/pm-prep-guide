---
id: i17-banking-lending-cards
title: "Banking, lending and cards"
section: industries
order: 18
minutes: 15
level: playbook
status: spot-checked
as_of: 2026-11-16
summary: "How banks, card issuers and lenders make money, why bad loans and rules matter so much, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i17-banking-lending-cards
tags: [industry-playbook, banking-and-lending]
---

# Banking, lending and cards

If you're interviewing at a bank, a card issuer or a lending app, I'd prepare for one question above the others: defaults are rising, so what do you look at first? You can't answer it without knowing how a loan earns and loses money, which is where this brief starts. It takes about 15 minutes and also covers who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** hold money people aren't using, lend it to people who need it now, move payments, and carry the risk that some borrowers never repay. As a PM you work on four moments: opening an account (including KYC, the identity check), getting a limit or loan, paying, and getting help or a reminder when money is late.
- **The money:** interest, card fees and interchange (the merchant-paid fee on a card payment that goes to the card's bank). Banks in India held ₹232.54 lakh crore of loans against ₹284.37 lakh crore of deposits on 15 Oct 2026. Loans were growing 17.94% a year and deposits 16.60%.[^1] HDFC Bank earned ₹19,510 crore of profit in July to September 2026, while the lending app Navi lost ₹466 crore in FY26 (the year to March 2026).[^2][^3]
- **What's changing:** banks are competing for deposits, because that's the money they lend. The Reserve Bank of India (RBI, the regulator) raised its repo rate, the rate at which it lends to banks, to 5.50% on 7 Oct 2026, so money costs more.[^4]
- **Companies to know:** HDFC Bank, ICICI Bank, State Bank of India (SBI), Bajaj Finance and Navi. Related briefs: [payments and UPI](#i01-payments-upi), [wealth and insurance](#i18-wealth-insurance-crypto) and [public digital infrastructure](#i27-public-digital-infrastructure-agritech).

For any lending product, I'd use my one minute to say who holds the licence and actually lends the money, what one bad loan costs, and which rule could switch the product off.

## How the money flows

A digital loan is a chain of checks that can finish in minutes. Two terms come up in it. An NBFC, a non-banking financial company, is a lender without a full bank licence. An EMI is the fixed monthly instalment.

```diagram
type: flow
title: Path of a ₹50,000 personal loan from tap to repayment
steps:
  - Tap and consent | The user applies and agrees to share data
  - Identity check | The bank or NBFC verifies who the user is, often by Aadhaar or video
  - Data check | The lender reads the score from a credit bureau (which keeps repayment records), income and bank data to price the risk
  - Offer | A Key Fact Statement shows the amount, yearly cost, fees and a window to cancel
  - Sign | The user e-signs and sets up auto-debit
  - Disbursal | Money goes straight to the borrower's bank account, never through the app's account
  - Repay | EMIs go to the lender, and late dues move to reminders and recovery
```

| Revenue line | Who pays | Example, with date |
|---|---|---|
| Net interest income (interest earned minus interest paid) | Borrowers, net of depositors | HDFC Bank: ₹34,619 crore, July to September 2026[^2] |
| Card interest and fees | Cardholders who carry a balance or pay fees | SBI Card: an average card brings in ₹9,292 a year and leaves ₹1,362 after tax (calculated from one quarter, September 2026)[^5][^6] |
| Interchange | Merchant, through its bank | Chime, a US app bank: $444.4 million, 61.9% of revenue (calculated), July to September 2026[^7] |
| UPI and RuPay (India's card network) debit | No merchant fee | Zero since 1 Jan 2020[^8] |
| Selling loans and other financial products for others | The lender pays the app | Paytm's financial services distribution revenue was ₹912 crore, up 49%, July to September 2026[^9] |

**The gap between what you charge for money and what you pay for it (the spread) brings the income, and credit cost decides whether you keep it.** Credit cost is what a lender sets aside for loans that won't come back. Profit on a loan book is roughly loans × (yield minus cost of funds, credit cost and running cost), where yield is the interest and fees you earn. I'd learn that line well enough to write it down without thinking.

A made-up example shows why the yearly cost matters. Borrow ₹50,000 at 24% a year for 12 months and the EMI is about ₹4,728. Take off a 2% processing fee and its tax, and you receive ₹48,820. On the money you actually received, the real rate is about 28.7% a year (calculated).

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [HDFC Bank](#i17-banking-lending-cards-companies~hdfc-bank) | Private bank: deposits, loans, cards | 27.09 million cards, Aug 2026[^10] | Largest card base, deep deposits | Margin on assets down from 3.26% to 3.16%[^11] |
| [ICICI Bank](#i17-banking-lending-cards-companies~icici-bank) | Private bank with the iMobile app | ₹14,843 crore profit, Jul to Sep 2026[^12] | An app open to other banks' customers | Margin fell from 4.36% to 4.18% in one quarter, to Sep 2026[^12] |
| [SBI](#i17-banking-lending-cards-companies~sbi-yono) (YONO app) | Largest public bank | 53 crore customers, Jul 2026[^13] | Reach, branches that help people onboard | Outages: maintenance on 1 Apr 2026 disrupted UPI and YONO[^14] |
| [Bajaj Finance](#i17-banking-lending-cards-companies~bajaj-finserv) | NBFC, EMI at the shop counter | ₹5,84,624 crore loan book, Sep 2026[^15] | 128.85 million customers and an EMI store network | RBI halted two of its EMI products from Nov 2023 to May 2024[^16] |
| [Navi](#i17-banking-lending-cards-companies~navi) | UPI app turned lender | ₹13,138 crore loan book, FY26[^3] | Payment users to lend to | Personal loans are 92% of loans; still loss-making[^3] |
| [Slice](#i17-banking-lending-cards-companies~slice) | Small finance bank (a bank focused on small borrowers) | ₹5,765 crore deposits, Apr to Jun 2026[^17] | Its own bank licence | 4.36% of loans are bad[^17] |
| SBI Card | Card issuer | 22.96 million cards, Aug 2026[^10] | Second-largest card base | Borrows at 6.6%, against about 4.4% for HDFC Bank[^6][^18] |
| [Chime](#i17-banking-lending-cards-companies~chime) | US app bank on partner banks | 10.9 million active members, Sep 2026[^19] | Becomes the member's main account | Rents its licence; agreed to buy a bank, pending approval[^7] |

Full breakdowns: [HDFC Bank](#i17-banking-lending-cards-companies~hdfc-bank), [ICICI Bank](#i17-banking-lending-cards-companies~icici-bank), [SBI YONO](#i17-banking-lending-cards-companies~sbi-yono), [Kotak Mahindra Bank](#i17-banking-lending-cards-companies~kotak-mahindra-bank-kotak811), [Slice](#i17-banking-lending-cards-companies~slice), [Navi](#i17-banking-lending-cards-companies~navi), [KreditBee](#i17-banking-lending-cards-companies~kreditbee), [Bajaj Finserv](#i17-banking-lending-cards-companies~bajaj-finserv), [Jupiter](#i17-banking-lending-cards-companies~jupiter), [Chime](#i17-banking-lending-cards-companies~chime), [Revolut](#i17-banking-lending-cards-companies~revolut), [Nubank](#i17-banking-lending-cards-companies~nubank) and [Capital One](#i17-banking-lending-cards-companies~capital-one). [Short cards](#i17-banking-lending-cards-companies~short-cards) for 10 more.

NIM, net interest margin, is net interest income as a share of the assets that earn it. Indian banks all feel pressure on it from deposits, because money in current and savings accounts is cheap and fixed deposits cost more.

## What PMs here worry about

- **A stop order.** Kotak lost online sign-ups and new credit cards from April 2024 to February 2025. Navi Finserv, Navi's lending company, could not sanction loans from 21 Oct to 2 Dec 2024.[^20][^21] That's why I'd treat pricing, consent screens and disclosures as product features.
- **The margin.** Kotak's NIM fell from 4.54% to 4.31% in the year to September 2026.[^22] The bank blamed foreign-currency deposits from Indians living abroad.
- **Bad loans that show up late.** Unsecured retail loans (no collateral) had 1.7% gross bad loans against 0.7% for secured ones in March 2026.[^23] Unsecured loans were 70.5% of fintech lenders' books.[^24]
- **Depending on one product.** Navi's personal loans are 92% of its assets under management (AUM, the loans it manages), and a rating agency flagged the risk.[^3]
- **Downtime.** RBI curbed HDFC Bank's digital launches and new cards after repeated outages in 2020, and lifted the last curbs in March 2022.[^25]
- **Losing the partner bank.** Fi, an app bank, had over 3.5 million customers when it stopped banking in March 2026 as its Federal Bank tie ended.[^26]

## Metrics that matter

The north star, the one number that shows users getting value, is **monthly active borrowers repaying on time**, paired with profit after credit cost. I wouldn't count a loan as a success on the day it's paid out, because you don't yet know if it will come back.

```diagram
type: tree
title: Driver tree for a digital lender
tree: |
  Profit after credit cost
    Loans outstanding (AUM)
      Applications and approval rate
      Loan size and disbursals per borrower
      Repeat borrowers
    Yield minus cost of funds
      Interest rate and processing fee
      What the lender pays to borrow
    Minus credit cost
      Missed first payment
      Loans 30, 60 and 90 days late
      Collections and recovery
    Minus running cost
      Sourcing, support and technology
```

When disbursals rise but profit after credit cost falls, check missed first payments and 30-day lateness for each month's new borrowers (a vintage) before you blame the cost of funds.

For guardrails, use complaint rate, recovery-agent conduct, Key Fact Statement and cancellation-window compliance, fraud losses and the share of one loan type in the book. A card issuer uses a similar tree with active cards, spend per card, the share who revolve (pay less than the full bill and pay interest) and lateness.

## Questions you will get

The first eight were reported by candidates. Number nine is from a handbook's practice list and I've added number ten. You'll find them all on the [questions page](#i17-banking-lending-cards-questions), with sources.

1. **"The postpaid (buy now, pay later) conversion rate has gone down. What are the possible reasons?"** Reported at Paytm, Product Manager round 2.[^27] Find the funnel step that fell (offered, KYC, limit, first use), then check releases, lender rules and merchants.
2. **"You are PM at Navi: launch the company's credit card."** Reported at Navi, Product Manager round 2.[^28] Navi already has several groups of users, so I'd pick one and check whether card fees cover the rewards and the losses.
3. **"Design an MVP for EMI payment on the Navi insurance app that must launch in 15 days."** Reported at Navi, Associate Product Manager round 2.[^28] An MVP is the smallest test of an idea. Pick one way of paying, then measure who takes it and who repays.
4. **"Design a personal loans product for a fintech company and differentiate it."** Reported at BCGx, Product Manager round 4.[^29] A lower rate is the obvious answer and I'd avoid it. Choose an under-served borrower, then compete on underwriting (deciding who to lend to) or on the experience.
5. **"Defaults are rising in a banking app. What factors would you consider?"** Reported at Razorpay, Product Strategy round 3.[^30] Say how you're measuring lateness. Cut it by vintage, product and channel, and only then look at the economy.
6. **"A bank wants lower service cost and better customer service. How do you approach it?"** Reported at BCGx, Product Manager rounds.[^31] Find out why people complain and fix that at the source before you propose a chatbot.
7. **"Design a product for ICICI Bank that serves NRIs, and launch it."** Reported at BCG-X, Product Manager round 1.[^32] NRIs (Indians living abroad) are several segments with different needs, so pick one job, such as supporting parents.
8. **"How would you judge a card applicant's credit worthiness, and set the limit?"** Reported at American Express, round 1.[^33] These are two decisions. Decide whether to lend at all, then how much, using income and risk.
9. **"Flipkart BNPL adoption grows 20% a month. What do you watch so you are not building a default problem?"** BNPL is buy now, pay later. Track lateness by vintage, because losses show up months after the growth does.[^34]
10. **"Estimate India's monthly credit card spend and check it."** Multiply cards by the share in use and by spend per card, then compare with about ₹2 lakh crore reported for September 2026.[^35]

## Go deeper

- [Industry primer](#i17-banking-lending-cards-primer): the money flow in full, model profit and loss statements, market shares, the rules step by step, the last 24 months and India against global.
- [Companies](#i17-banking-lending-cards-companies): players tables, full breakdowns of thirteen banks, lenders and app banks, and short cards on the others.
- [Questions and drills](#i17-banking-lending-cards-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i17-banking-lending-cards-voices): what people who run banks, lenders, cards and app banks have said in public.

::: sources
Built on:
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- IIMC PM Casebook 2023-24
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 27 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 16 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [theweek.in](https://theweek.in/wire-updates/business/2026/10/30/bank-credit-grows-17-94-pc-outpaces-deposit-growth-rbi-data.html)
[^2]: [hellobanker.in](https://hellobanker.in/hdfc-bank-q2-results-fy27-net-profit-rises-4-7-to-₹19510-crore-npa-ratio-improves-to-1-11/)
[^3]: [inc42.com](https://inc42.com/buzz/ipo-bound-navis-fy26-loss-more-than-triples-to-₹466-cr/)
[^4]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63839)
[^5]: [sbicard.com](https://sbicard.com/sbi-card-en/assets/docs/pdf/who-we-are/notices/SEFilingOutcomeofBoardMeeting23oct2026.pdf)
[^6]: [sbicard.com](https://sbicard.com/sbi-card-en/assets/docs/pdf/who-we-are/notices/Investor-Presentation.pdf)
[^7]: [sec.gov](https://sec.gov/Archives/edgar/data/0001795586/000179558626000056/chym-20260930.htm)
[^8]: [en.wikipedia.org](https://en.wikipedia.org/wiki/RuPay)
[^9]: [devdiscourse.com](https://devdiscourse.com/article/business/3997726-paytm-q2-fy27-profit-rises-over-10-fold-to-225-crore-revenue-grows-28-to-2648-crore)
[^10]: [angelone.in](https://angelone.in/news/economy/credit-card-spending-declines-by-2-8-to-2-02-trillion-in-august-2026)
[^11]: [hellobanker.in](https://hellobanker.in/hdfc-bank-q2-results-fy27-net-profit-rises-4-7-to-%E2%82%B919510-crore-npa-ratio-improves-to-1-11/)
[^12]: [businesstoday.in](https://businesstoday.in/markets/stocks/story/icici-bank-q2-results-net-profit-jumps-20-to-rs-14843-crore-nim-contracts-562250-2026-10-17)
[^13]: [ffnews.com](https://ffnews.com/news/sbi-unveils-ai-powered-yono-ji-and-mobile-trade-finance-suite-on-71st-bank-day)
[^14]: [telanganatoday.com](https://telanganatoday.com/upi-services-disrupted-across-india-amid-sbi-maintenance)
[^15]: [kotakneo.com](https://kotakneo.com/news/stocks/bajaj-finance-share-price-and-q2-fy-27-results/)
[^16]: [businesstoday.in](https://businesstoday.in/amp/latest/corporate/story/rbi-lifts-restrictions-on-bajaj-finances-ecom-insta-emi-card-with-immediate-effect-428050-2024-05-02)
[^17]: [inc42.com](https://inc42.com/buzz/slice-swings-to-₹51-cr-profit-in-q1-total-income-rises-39-yoy/)
[^18]: [hdfc.bank.in](https://hdfc.bank.in/content/dam/hdfcbankpws/in/en/pdf/about-us/financial-results/2026-2027/quarter-2/HDFCB-Transcript-Oct17-2026-vF.pdf)
[^19]: [sec.gov](https://sec.gov/Archives/edgar/data/0001795586/000179558626000052/ex991q326.htm)
[^20]: [rbi.org.in](https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=59737)
[^21]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=59226)
[^22]: [psuconnect.in](https://psuconnect.in/financial/kotak-mahindra-bank-q2fy27-results-standalone-pat-rises-29-to-4212-crore)
[^23]: [policycircle.org](https://policycircle.org/economy/rbi-financial-stability-report-loans/amp/)
[^24]: [kotakneo.com](https://kotakneo.com/news/regulations/rbi-financial-stability-report-bank-npas-below-2-percent-fy28/)
[^25]: [business-standard.com](https://business-standard.com/amp/article/finance/rbi-lifts-all-restrictions-on-hdfc-bank-s-new-digital-launches-122031200548_1.html)
[^26]: [techcrunch.com](https://techcrunch.com/2026/03/11/india-neobank-fi-winds-down-banking-services-on-its-platform)
[^27]: ISB BTC Handbook 2026, p.90
[^28]: ISB BTC Handbook 2026, p.170
[^29]: ISB BTC Handbook 2026, p.104
[^30]: ISB BTC Handbook 2026, p.158
[^31]: ISB BTC Handbook 2026, p.103
[^32]: ISB BTC Handbook 2026, p.149
[^33]: FMS ProdSoc Product Casebook 2025-26, p.170
[^34]: ISB BTC Handbook 2026, p.181
[^35]: [lapaasvoice.com](https://lapaasvoice.com/credit-card-spending-falls-5-9-in-september-first-decline-since-february-2021/)
