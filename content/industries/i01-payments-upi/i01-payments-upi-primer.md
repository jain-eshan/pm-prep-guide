---
id: i01-payments-upi-primer
title: "Payments and UPI: industry primer"
section: industries
order: 2
minutes: 47
level: reference
status: researched-unchecked
as_of: 2026-10-31
summary: "The industry primer research behind the Payments and UPI brief."
group: industries
industry: i01-payments-upi
prereqs: [i01-payments-upi]
related: [i01-payments-upi-companies, i01-payments-upi-questions, i01-payments-upi-voices]
tags: [industry-playbook, payments-and-fintech, upi, npci, payment-aggregators]
---

# Payments and UPI: industry primer

Part of the [Payments and UPI](#i01-payments-upi) brief.

Full breakdowns: [PhonePe](#i01-payments-upi-companies~phonepe), [Google Pay](#i01-payments-upi-companies~google-pay), [Paytm](#i01-payments-upi-companies~paytm), [Razorpay](#i01-payments-upi-companies~razorpay), [CRED](#i01-payments-upi-companies~cred), [UPI and the NPCI rails](#i01-payments-upi-companies~upi-and-the-npci-rails), [UPI Circle](#i01-payments-upi-companies~upi-circle), [Stripe](#i01-payments-upi-companies~stripe), [Navi](#i01-payments-upi-companies~navi) and [Amazon Pay India](#i01-payments-upi-companies~amazon-pay-india). [Short cards](#i01-payments-upi-companies~short-cards) for 24 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Close this page. Ten minutes, aloud or on paper, no looking up.

1. A customer pays ₹500 at a chai stall by UPI. Name every party that touches the money or the message, in order, and say who earns what today.
2. UPI is free for users and (until now) merchants. List four ways PhonePe or Google Pay still makes money, and say which one you think is the biggest.
3. Why is a payment gateway a different business from a UPI app? Who is the customer for each?
4. A payment shows "debited, not credited". Whose problem is it, what does the user see, and what should the product do in the first ten seconds?
5. NPCI wants no app above 30% of volume. Pick the app you would want to run and the app you would not, and say what you would do in the next 60 days in each case.

Then compare with the primer. The worked answers return in the question bank.
:::

## Industry primer

### What job the industry does

A payment moves a promise of value from a payer to a payee and tells both sides it happened. Three things make that hard: the money has to move between institutions that do not trust each other, the answer has to arrive in seconds, and a mistake (a double debit, a wrong recipient, a scam) lands on a person who may not be able to afford it.

India solved the first two problems with a public rail. UPI, the Unified Payments Interface, lets any bank account pay any other through any app, with the banks settling among themselves behind the scenes. The rail is owned and run by NPCI, the National Payments Corporation of India, which is owned by banks and supervised by the RBI. About 756 banks were live on UPI in September 2026, and the rail handled roughly 802 million payments on an average day.[^1][^2] The government factsheet puts UPI at about 49% of global real-time payment volume in 2024 and live in 11 foreign countries.[^3]

The job splits into four layers, and each has a different customer. The **rail** (NPCI, card networks) serves banks. The **consumer app** (PhonePe, Google Pay, Paytm, CRED) serves people. The **acquiring and gateway layer** (Razorpay, Juspay, Cashfree, Pine Labs, PayU) serves merchants who need to accept payments online and in stores. The **bank** holds the account and carries the legal duty to the customer. Most interview confusion comes from mixing the layers up.

<figure class="chart"><figcaption><b>UPI payments a month, Oct 2022 to Sep 2026</b> <em>billion payments</em><span class="cs"> Monthly UPI payments in billions. Apr 2024 to Sep 2026 are exact NPCI figures; earlier months are rounded from a compilation of NPCI data. Latest month Sep 2026, NPCI release of 1 Oct 2026.[^1][^4]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="UPI payments a month, Oct 2022 to Sep 2026 (billion payments)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">6.2</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">12.5</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">18.8</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">25.0</text><text class="ax" x="52.0" y="264" text-anchor="middle">Oct 22</text><text class="ax" x="129.9" y="264" text-anchor="middle">Apr 23</text><text class="ax" x="207.7" y="264" text-anchor="middle">Oct 23</text><text class="ax" x="285.6" y="264" text-anchor="middle">Apr 24</text><text class="ax" x="363.5" y="264" text-anchor="middle">Oct 24</text><text class="ax" x="441.4" y="264" text-anchor="middle">Apr 25</text><text class="ax" x="519.2" y="264" text-anchor="middle">Oct 25</text><text class="ax" x="597.1" y="264" text-anchor="middle">Apr 26</text><text class="ax" x="662.0" y="264" text-anchor="middle">Sep 26</text><polyline class="ln s1" fill="none" points="52.0,180.7 65.0,180.7 78.0,176.0 90.9,174.0 103.9,178.7 116.9,168.1 129.9,166.1 142.9,161.3 155.8,162.1 168.8,156.4 181.8,150.6 194.8,150.8 207.7,143.0 220.7,144.6 233.7,137.4 246.7,135.8 259.7,136.7 272.6,124.4 285.6,125.6 298.6,118.8 311.6,120.2 324.6,115.2 337.5,110.4 350.5,109.6 363.5,95.5 376.5,105.6 389.4,94.1 402.4,91.6 415.4,99.8 428.4,79.6 441.4,83.4 454.3,76.1 467.3,78.7 480.3,68.9 493.3,63.9 506.3,67.4 519.2,57.6 532.2,59.7 545.2,49.0 558.2,48.4 571.1,60.4 584.1,39.7 597.1,42.4 610.1,34.6 623.1,39.0 636.0,30.3 649.0,22.5 662.0,26.6"/><circle class="dot s1" cx="662.0" cy="26.6" r="3.5"/><text class="vl" x="656.0" y="18.6" text-anchor="end">24.1</text></svg><div class="cn">Payments dip in February and in 30-day months and have set a new high most Marches. September 2026 is the highest month in the series.</div></figure>

<figure class="chart"><figcaption><b>UPI value moved a month, Oct 2022 to Sep 2026</b> <em>lakh crore rupees</em><span class="cs"> Monthly UPI value in lakh crore rupees (money moved, not spend). Latest month Sep 2026.[^1][^4]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="UPI value moved a month, Oct 2022 to Sep 2026 (lakh crore rupees)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">7.5</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">15.0</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">22.5</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">30.0</text><text class="ax" x="52.0" y="264" text-anchor="middle">Oct 22</text><text class="ax" x="129.9" y="264" text-anchor="middle">Apr 23</text><text class="ax" x="207.7" y="264" text-anchor="middle">Oct 23</text><text class="ax" x="285.6" y="264" text-anchor="middle">Apr 24</text><text class="ax" x="363.5" y="264" text-anchor="middle">Oct 24</text><text class="ax" x="441.4" y="264" text-anchor="middle">Apr 25</text><text class="ax" x="519.2" y="264" text-anchor="middle">Oct 25</text><text class="ax" x="597.1" y="264" text-anchor="middle">Apr 26</text><text class="ax" x="662.0" y="264" text-anchor="middle">Sep 26</text><polyline class="ln s1" fill="none" points="52.0,155.1 65.0,156.7 78.0,149.7 90.9,148.4 103.9,153.2 116.9,139.9 129.9,140.1 142.9,133.8 155.8,134.9 168.8,130.4 181.8,127.1 194.8,126.9 207.7,116.4 220.7,114.6 233.7,108.2 246.7,106.9 259.7,107.9 272.6,96.4 285.6,97.4 298.6,91.2 311.6,94.1 324.6,89.8 337.5,90.0 350.5,89.8 363.5,67.8 376.5,82.8 389.4,69.8 402.4,68.0 415.4,79.6 428.4,58.1 441.4,64.4 454.3,55.3 467.3,63.7 480.3,55.7 493.3,57.5 506.3,57.1 519.2,38.9 532.2,46.2 545.2,33.6 558.2,30.8 571.1,42.2 584.1,21.6 597.1,25.4 610.1,18.8 623.1,26.3 636.0,18.9 649.0,19.4 662.0,22.8"/><circle class="dot s1" cx="662.0" cy="22.8" r="3.5"/><text class="vl" x="656.0" y="14.8" text-anchor="end">29.4</text></svg><div class="cn">Value grew more slowly than volume, so the average payment got smaller: about Rs 1,650 in Oct 2022 and about Rs 1,220 in Sep 2026 (calculated).</div></figure>

### How the money works

| Revenue line | Who pays | Rough take rate or margin | Note and date |
|---|---|---|---|
| UPI P2P and small P2M | Nobody (zero MDR) | 0% | Zero MDR on UPI for about six years, with a government incentive to banks and apps of roughly ₹2,000 crore a year.[^5] |
| UPI MDR on larger merchant payments | Merchant | 0.4% above ₹2,000, capped at ₹300; flat ₹5 for railways, telecom, insurance, fuel; 0.02% for capital markets | Announced 15 Sep 2026, deferred, date pending.[^6] |
| Card acceptance and gateway fees | Merchant | Gateway commissions were 75% of Cashfree's FY25 operating revenue (₹481 crore of ₹640 crore) | FY25.[^7] |
| Payment processing margin (apps) | Merchant, net of bank costs | Paytm: above 4 basis points on payments GMV | Q2 FY27, Sep 2026 quarter.[^8] |
| Device rentals (soundbox, POS) | Merchant | Paytm had 1.64 crore subscription merchants including devices (end of Q2 FY27, up 19% on the year) | Q2 FY27.[^8] |
| Financial-services distribution | Lender, insurer, fund house | Paytm earned ₹912 crore from it against ₹1,434 crore from payments in Q2 FY27 | The cross-subsidy model.[^8] |
| Credit-linked payments | Merchant and borrower | Card interchange, interest and fees (not quantified here) | Co-branded cards and credit on UPI are the new push.[^9] |

**Fee status, as of 30 Oct 2026.** The 0.4% fee is announced but not in force. It was due 15 Oct, deferred on 13 Oct to "immediately post Diwali" (8 Nov), with no notified date. Until then every UPI line above earns nothing from the merchant. Merchants cannot pass it on to customers, and P2P stays free.[^10][^5]

The structural point: **the payment is the loss leader and the user list is the asset.** PhonePe's FY26 operating revenue was ₹7,920 crore, while ₹1,907 crore of cost was payment processing charges and ₹956 crore went to advertising and promotion.[^11] The books make the same point: consumer payments feed cross-sell, and B2B players sell APIs and merchant tools.[^12]

```diagram
type: flow
title: Path of a ₹150 chai payment
steps:
  - Payer's app | PhonePe, Google Pay or Paytm reads the shop QR and asks for the UPI PIN
  - Payer's bank | Checks the PIN and the balance, then debits ₹150
  - NPCI switch | Routes the request between the two banks and earns a small switching fee
  - Payee's bank | Credits the shop account, usually within seconds
  - Confirmation | The soundbox says received and the payer sees success
```

### Value chain and who captures value

```diagram
type: flow
title: One UPI merchant payment, left to right
steps:
  - Customer app | PhonePe, Google Pay, Paytm, shows the QR, takes the UPI PIN
  - Payer bank | Checks balance, debits the account
  - NPCI UPI switch | Routes and clears the message between banks
  - Acquirer or aggregator | Razorpay, Cashfree, Pine Labs, the merchant's side
  - Payee bank | Credits the merchant account
  - Settlement | Banks net out through RBI; both apps show the result
```

When the 0.4% fee starts, the Economic Times BFSI desk reports the split as 40% to the customer's issuing bank, 30% to the merchant's acquiring bank, 20% to the UPI app and 10% to the bank that supports the app.[^13] On a ₹10,000 payment that is ₹40 of MDR: ₹16, ₹12, ₹8 and ₹4. Payment aggregators have no fixed share and are negotiating for 50-80% of the acquirer's 30%.[^13]

| Layer | Who captures value today | Why |
|---|---|---|
| Rail | NPCI (not-for-profit), banks via fees on other products | Public infrastructure, thin margin by design |
| Consumer app | The top two, indirectly | Reach lets them sell loans, insurance, wealth and ads; the MDR adds a direct line |
| Acquirer and gateway | Players with merchant relationships and software | Settlement, reconciliation, risk, credit to merchants |
| Banks | Issuing banks get the largest MDR slice (40%) | They hold the account and the liability |

### Market structure and shares

| Measure | Figure | Source and date |
|---|---|---|
| UPI volume, Sep 2026 | 24.07 billion payments, ₹29.37 lakh crore | NPCI, Sep 2026.[^1] |
| Growth over Sep 2025 | Volume +23%, value +18% | 1 Oct 2026.[^2] |
| App share of volume, Oct 2026 | PhonePe 45.34% (45.57% in Sep), Google Pay 32.09% (32.23%), Paytm 7.96% (8.12%); Navi 5.04% (4.76%), first time above 5%; top three still above 85% | NPCI data via Inc42, Nov 2026. Navi UPI value Rs 62,492 crore against CRED Rs 62,102 crore.[^14] Second source, read 28 Nov 2026: MediaNama has PhonePe 11.48 billion (45.3%), Google Pay 8.12 billion (32.1%), top two 77.4% (77.8% in Sep, 81.9% in Oct 2025), Navi 1.27 billion (+11.9%), Paytm 2.02 billion.[^15] |
| App share of volume, Sep 2026 | PhonePe 45.57%, Google Pay 32.23%, Paytm 8.1%; top two 77.8% (81.9% a year earlier) | NPCI app-wise data via MediaNama, 24 Oct 2026, as relayed by productgrowth.in; shares are of 23.93 billion payments through listed apps. One relay, not opened at the original <span class="badge unconfirmed">Unconfirmed</span>.[^16] |
| App share of volume, Aug 2026 | PhonePe 45.6%, Google Pay 32.3%, Paytm 8.0% | Revised Aug figures; the first Aug release had 45.9, 32.3, 8.1.[^17] |
| App share of value, Aug 2026 | PhonePe 47.8%, Google Pay 33.8%, Paytm 6.9% | Same.[^17] |
| Next tier, Aug 2026 | Navi 1.08 billion payments (about 4.4%), super.money 0.42 billion |[^18][^19] |
| Top two combined | About 78% of volume (Aug 2026); first fell below 80% in May 2026 |[^18][^20] |

Sources disagree by a few tenths of a point depending on release and rounding, so quote a range and the month. September 2026 app-wise data came out on 24 Oct (MediaNama, via productgrowth.in): PhonePe 45.57%, Google Pay 32.23%, Paytm 8.1% of the 23.93 billion payments through listed apps, with Navi at 1.14 billion and super.money at 405.1 million.[^21] The table keeps August for the value split and the next tier, the last month cross-checked against two outlets, and adds September volume shares from the single relay above <span class="badge unconfirmed">Unconfirmed</span>. Re-checked 1 Nov 2026: September total 24.07 billion payments and ₹29.37 lakh crore, +23% on the year, reported by several outlets.

<figure class="chart"><figcaption><b>Share of UPI payments by app, Aug 2026</b> <em>percent of payments</em><span class="cs"> Share of UPI payment count, August 2026. The top three use revised NPCI figures; Navi, super.money, BHIM, FamApp and Amazon Pay come from a seven-app table.[^17][^19]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Share of UPI payments by app, Aug 2026 (percent of payments)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">12.5</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">25.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">37.5</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">50.0</text><text class="ax" x="146" y="36.4" text-anchor="end">PhonePe</text><rect class="bar s1" x="152" y="22.3" width="445.4" height="18.6"/><text class="vl" x="601.4" y="35.4">45.6</text><text class="ax" x="146" y="65.1" text-anchor="end">Google Pay</text><rect class="bar s1" x="152" y="51.1" width="314.9" height="18.6"/><text class="vl" x="470.9" y="64.1">32.3</text><text class="ax" x="146" y="93.9" text-anchor="end">Paytm</text><rect class="bar s1" x="152" y="79.8" width="78.4" height="18.6"/><text class="vl" x="234.4" y="92.9">8.0</text><text class="ax" x="146" y="122.6" text-anchor="end">Navi</text><rect class="bar s1" x="152" y="108.6" width="42.9" height="18.6"/><text class="vl" x="198.9" y="121.6">4.4</text><text class="ax" x="146" y="151.4" text-anchor="end">super.money</text><rect class="bar s1" x="152" y="137.3" width="16.6" height="18.6"/><text class="vl" x="172.6" y="150.4">1.7</text><text class="ax" x="146" y="180.1" text-anchor="end">BHIM</text><rect class="bar s1" x="152" y="166.1" width="10.2" height="18.6"/><text class="vl" x="166.2" y="179.1">1.0</text><text class="ax" x="146" y="208.9" text-anchor="end">FamApp</text><rect class="bar s1" x="152" y="194.8" width="8.8" height="18.6"/><text class="vl" x="164.8" y="207.9">0.9</text><text class="ax" x="146" y="237.6" text-anchor="end">Amazon Pay</text><rect class="bar s1" x="152" y="223.6" width="3.8" height="18.6"/><text class="vl" x="159.8" y="236.6">0.4</text></svg><div class="cn">PhonePe and Google Pay together hold about 78% of payments (summed here).</div></figure>

Full breakdowns: [PhonePe](#i01-payments-upi-companies~phonepe), [Google Pay](#i01-payments-upi-companies~google-pay), [Paytm](#i01-payments-upi-companies~paytm), [Razorpay](#i01-payments-upi-companies~razorpay), [CRED](#i01-payments-upi-companies~cred), [UPI and the NPCI rails](#i01-payments-upi-companies~upi-and-the-npci-rails), [UPI Circle](#i01-payments-upi-companies~upi-circle), [Stripe](#i01-payments-upi-companies~stripe), [Navi](#i01-payments-upi-companies~navi) and [Amazon Pay India](#i01-payments-upi-companies~amazon-pay-india). [Short cards](#i01-payments-upi-companies~short-cards) for 24 more.

### Rules and regulators

**Who does what.** The RBI regulates payment systems and licenses banks, wallets and payment aggregators. NPCI operates UPI, RuPay and other rails under RBI oversight and issues the technical rules. The Department of Financial Services in the Finance Ministry issued the 2026 MDR framework. SEBI matters for IPOs and for UPI payments to brokers and funds.

**What changed in the last 24 months.**
- **Biometric payments.** On-device fingerprint or face unlock can replace the UPI PIN. The government factsheet dates it to 2025, and NPCI's consolidated circular of 18 Sep 2026 contains the biometric rules (explicit consent, key rotation within a year, inactive after 90 days).[^3][^22]
- **Credit on UPI.** Pre-sanctioned credit lines and RuPay credit cards can fund UPI payments. The MDR framework explicitly does not cover them.[^6]
- **Payment aggregators.** RBI's Master Direction on Payment Aggregators (15 Sep 2025) requires a non-bank aggregator to hold net worth of ₹15 crore when it applies and ₹25 crore by the end of the third financial year after authorisation. Aggregators that handle only in-person payments had to apply by 31 Dec 2025 or wind up by 28 Feb 2026.[^23]
- **UPI Lite and UPI Circle.** UPI Lite (an on-device wallet for small payments) was raised to a ₹5,000 balance and ₹1,000 per payment in 2024; UPI Circle lets a primary user authorise others on their account.[^3]
- **The merchant fee (pending).** 0.4% on person-to-merchant payments above ₹2,000, capped at ₹300 for payments of ₹75,000 and above. Small merchants who receive up to ₹1 lakh a month on QR (the P2PM category) stay at zero. About 96% of merchant transactions are unaffected, according to the Finance Ministry. Merchants may not pass it on. 5% of collections go to a fund for Tier 3 to Tier 6 centres.[^6][^24]

**Update, 2 Dec 2026.** NPCI's November data (released 1 Dec): 24.72 billion transactions worth Rs 31.13 lakh crore, up 21% in volume and 18% in value on November 2025 (20.47 billion, Rs 26.32 lakh crore). Both are below October's 25.47 billion and Rs 31.53 lakh crore only because November has 30 days; per day it was 824 million against about 822 million, a record, and Rs 1,03,764 crore a day. Average ticket about Rs 1,259 (about Rs 1,286 a year ago).[^25][^26] Same Business Today piece says the MDR still has no new date and the cap deadline has been deferred before; it quotes September app shares (PhonePe 45.6%, Google Pay 32.2%, Paytm 8.1%) and says NPCI had not released October or November app data, which conflicts with the October figures above from MediaNama and Business Standard, so quote the shares as "about 45 and 32". No NPCI circular on the 31 Dec cap or the fee date found in searches to 2 Dec. Interview line: "UPI is about 824 million payments a day, the average payment is shrinking to about Rs 1,260, and the fee and the cap are both still open."

**Update, 1 Dec 2026.** Business Standard (30 Nov, sources unnamed) reports NPCI is likely to push the 31 Dec 2026 deadline for the 30% app cap back a third time, because the MDR has not returned; one source says the extension would be shorter than the earlier two-year ones. The cap was announced in Nov 2020, first due end 2022, extended in Dec 2022 and Dec 2024. Same piece puts Oct 2026 shares at PhonePe 45.1% (47.7% a year earlier) and Google Pay 31.9% (37.4%), combined 77%, against 85.1% two years ago. NPCI has not confirmed the extension.[^27] Safe interview line: "the cap is due 31 Dec, a third deferral is reported but not confirmed." Note the base differs by source (MediaNama 45.3 and 32.1 vs Business Standard 45.1 and 31.9), so quote "about 45 and 32".

**Update, 30 Nov 2026.** Re-checked. No notified start date for the 0.4% fee found in searches to 30 Nov; the NPCI statement of 13 Oct still reads "at a date to be notified separately".[^28] The Oct 2026 app shares match the MediaNama read of NPCI data (PhonePe 45.3%, Google Pay 32.1%, top two 77.4%, 81.9% a year earlier), and the 30% cap deadline still reads 31 Dec 2026, tested on a rolling three-month share of overall UPI volume, so one month above 30% is not a breach.[^15] Interview line: "deferred, no date, and the cap bites on 31 Dec."

**Update, 29 Nov 2026.** ET BFSI (27 Nov) reports that NPCI had still not notified a new date for the 0.4% fee (cap Rs 300) after deferring it on 13 Oct from the original 15 Oct.[^29] So the safe line is: deferred on 13 Oct, no date as of 27 Nov.

**Update, 28 Nov 2026.** As of the latest report found (Business Today, 10 Nov), NPCI had still not notified a start date. Financial Express, citing sources, said it could slip to January 2027; NPCI has confirmed neither.[^30] Say "not notified; Nov 9 or Jan 1 are both rumours". The 30% cap is tested on overall UPI volume over a rolling three months, not one month, so Oct shares of 45% and 32% do not by themselves show a breach.[^15]

**What is pending.** The fee start date ("immediately post Diwali", which falls on 8 Nov 2026) is not notified; a public interest petition against the fee is in the Supreme Court; the 30% market-share cap is due 31 Dec 2026 after being deferred twice.[^31][^32][^33]

### The merchant fee debate (MDR), step by step

**The old rule.** Zero MDR on UPI and RuPay debit began on 1 Jan 2020, when Section 10A of the Payment and Settlement Systems Act, 2007 barred charges on the modes listed under Section 269SU of the Income-tax Act.[^34] The state paid banks and apps an incentive instead: ₹1,389 crore (FY22), ₹2,210 crore (FY23), ₹3,631 crore (FY24), about ₹1,046 crore (FY25, to 30 Nov 2025).[^35] FY26 was budgeted at ₹437 crore and revised to ₹2,196 crore; FY27 is ₹2,000 crore.[^36] Industry puts the real cost near ₹10,000 crore a year.[^37]

**Dated steps, 2025 and 2026.**
- Mar 2025: the Payments Council of India asks the PMO for 0.3% on large UPI merchants. 11 Jun 2025: the Finance Ministry calls MDR reports "false and misleading."[^38]
- Mar 2026: the parliamentary finance panel backs reviving MDR.[^39]
- 8 Aug 2026: the Ministry says MDR would be limited and consumers stay free.[^40] The amending Act got assent on 17 Aug <span class="badge unconfirmed">Unconfirmed</span>.[^34]
- 15 Sep 2026: the framework is announced for 15 Oct.[^41] 16 Sep: a PIL is filed; the Supreme Court refuses a stay.[^42]
- 13 Oct 2026: NPCI's steering committee defers it.[^43]

**What 0.4% covers.** UPI P2M payments above ₹2,000 pay 0.4%, capped at ₹300 from ₹75,000. Railways, telecom, insurance, fuel and farm inputs pay a flat ₹5; capital markets pay 0.02%. Exempt: all P2P, P2M up to ₹2,000, micro-merchants receiving up to ₹1 lakh a month by QR, Autopay mandates, and credit-linked UPI.[^6] The Ministry says 96% of P2M payments are unaffected and gives no method.[^41]

**Who pays whom.** The merchant pays its acquiring bank; the customer pays nothing; pass-through and app platform fees are banned. 5% of collections fund small-merchant onboarding. The PIB release gives no split. A 40/30/20/10 split reported by the Economic Times (cited earlier in this module) conflicts with an Inc42 worked example whose parts do not add up, so treat the split as unconfirmed.[^44]

**Is there a bill?** Yes. The Taxation and Other Laws (Amendment) Bill, 2026 amended Section 10A so the Centre can notify which modes stay free.[^45] The Probe reports the rate is in no gazette; it sits in the PIB release and NPCI papers, set by an NPCI-chaired committee (a single source for the notification, S.O. 5067(E)).[^46] <span class="badge unconfirmed">Unconfirmed</span>

```diagram
type: flow
title: Who pays whom if the 0.4% fee starts (payment above ₹2,000)
steps:
  - Customer | Pays the shop price and nothing extra. Passing the fee on is banned.
  - Merchant | Pays 0.4% (capped at ₹300) to its acquiring bank. Small QR merchants up to ₹1 lakh a month stay at zero.
  - Acquiring bank or gateway | Collects the fee and passes a share on
  - Issuer bank, app and NPCI | Share the rest. The split is not public <span class="badge unconfirmed">Unconfirmed</span>
```

**Deferral and the cap.** The 13 Oct notice gives no date; coverage says "after Diwali," 8 Nov.[^31] The 30% cap per app is due 31 Dec 2026, set on 31 Dec 2024.[^47] No official word on another delay; RBI's Rabi Sankar called it hard to implement, and one analyst expects an extension.[^48]

**Positions.** PhonePe's CEO says payments need revenue.[^49] Paytm's CFO sees up to ₹700 crore a year.[^31] Google Pay: no statement found. Mobile retailers expect ₹500 crore a year in cost.[^50] Banks: only a call for time to prepare systems.[^43]

**Scenarios.**

| Outcome | PhonePe and Google Pay | Paytm | Merchants | Banks |
|---|---|---|---|---|
| Fee starts | Largest revenue pool, plus cap risk | Up to ₹700 crore a year | Large ticket sellers pay; small ones watch the ₹2,000 line | Issuers take the biggest slice |
| Deferred again | Cap and fee both stay uncertain | Plan intact, no uplift | Relief, but the risk lingers | Subsidy stays the only income |
| Scrapped | Back to distribution income | Same | Fully free | Lobby for a bigger incentive |

**Likely questions.**
1. Is the 0.4% fair? Stance: yes for large tickets, with a cost study; no if it hits ₹2,100 grocery bills.
2. Will merchants go back to cash? Stance: only where margins are thin; cards cost more.
3. Who gains most? Stance: banks and the two leading apps; the cap decides the apps' share.
4. Defer or scrap? Stance: defer with a date, so systems and prices can adjust.
5. How would you price as a gateway? Stance: bundle the fee with settlement and credit.
6. Should the fee start before the cap? Stance: no; a fee on a 78% duopoly entrenches it.

<figure class="chart"><figcaption><b>Government incentive paid for zero-fee UPI, Rs crore</b> <em>Rs crore</em><span class="cs"> Incentive for RuPay debit and low-value BHIM-UPI merchant payments. FY25 is about Rs 1,046 crore as of 30 Nov 2025.[^35]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Government incentive paid for zero-fee UPI, Rs crore (Rs crore)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">1,000</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">2,000</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">3,000</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">4,000</text><text class="ax" x="128.2" y="264" text-anchor="middle">FY22</text><rect class="bar s1" x="74.9" y="168.1" width="105.2" height="79.9"/><text class="vl" x="127.5" y="164.1" text-anchor="middle">1,389</text><text class="ax" x="280.8" y="264" text-anchor="middle">FY23</text><rect class="bar s1" x="227.4" y="120.9" width="105.2" height="127.1"/><text class="vl" x="280.0" y="116.9" text-anchor="middle">2,210</text><text class="ax" x="433.2" y="264" text-anchor="middle">FY24</text><rect class="bar s1" x="379.9" y="39.2" width="105.2" height="208.8"/><text class="vl" x="432.5" y="35.2" text-anchor="middle">3,631</text><text class="ax" x="585.8" y="264" text-anchor="middle">FY25 (to Nov)</text><rect class="bar s1" x="532.4" y="187.9" width="105.2" height="60.1"/><text class="vl" x="585.0" y="183.9" text-anchor="middle">1,046</text></svg><div class="cn">Budget outlays for FY26 (437, revised to 2,196) and FY27 (2,000) come from secondary reports and are left off. Industry says the real cost is nearer Rs 10,000 crore a year.</div></figure>

<figure class="chart"><figcaption><b>UPI cost against recovery, FY24 (Rs crore)</b> <em>Rs crore</em><span class="cs"> Cost incurred by payment processors against fees and subsidy received, FY24, rebuilt from numbers in a Ken chart that cites the RBI Payment Systems Report 2024. Cost is calculated at 0.75% of transaction value.[^51]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="UPI cost against recovery, FY24 (Rs crore) (Rs crore)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">7,500</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">15,000</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">22,500</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">30,000</text><text class="ax" x="146" y="50.8" text-anchor="end">Total cost</text><rect class="bar s1" x="152" y="26.6" width="441.8" height="38.8"/><text class="vl" x="597.8" y="49.8">27,160</text><text class="ax" x="146" y="108.2" text-anchor="end">Fees received</text><rect class="bar s1" x="152" y="84.1" width="338.0" height="38.8"/><text class="vl" x="494.0" y="107.2">20,781</text><text class="ax" x="146" y="165.8" text-anchor="end">Subsidy</text><rect class="bar s1" x="152" y="141.6" width="59.9" height="38.8"/><text class="vl" x="215.9" y="164.8">3,681</text><text class="ax" x="146" y="223.2" text-anchor="end">Gap</text><rect class="bar s1" x="152" y="199.1" width="43.9" height="38.8"/><text class="vl" x="199.9" y="222.2">2,698</text></svg><div class="cn">Cost split: peer-to-peer 12,641; merchant payments above Rs 2,000 10,160; up to Rs 2,000 3,082; small merchants 1,277. The Ken author's estimate, not an RBI total.</div></figure>

<figure class="chart"><figcaption><b>Lowest merchant fee on instant payments abroad, percent</b> <em>percent of payment</em><span class="cs"> Lowest P2M merchant fee on instant-payment networks (Blik Poland, Pix Brazil, Swish Sweden, Twint Switzerland, PayNow Singapore), from a Ken chart citing central banks and industry papers (Apr 2025). India's figure is the 0.4% rate announced on 15 Sep 2026.[^51][^41]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Lowest merchant fee on instant payments abroad, percent (percent of payment)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">0.38</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">0.75</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">1.12</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">1.50</text><text class="ax" x="146" y="41.2" text-anchor="end">Blik (PL)</text><rect class="bar s1" x="152" y="23.8" width="45.5" height="25.3"/><text class="vl" x="201.5" y="40.2">0.14</text><text class="ax" x="146" y="79.5" text-anchor="end">Pix (BR)</text><rect class="bar s1" x="152" y="62.1" width="71.6" height="25.3"/><text class="vl" x="227.6" y="78.5">0.22</text><text class="ax" x="146" y="117.8" text-anchor="end">India, new</text><rect class="bar s1" x="152" y="100.4" width="130.1" height="25.3"/><text class="vl" x="286.1" y="116.8">0.40</text><text class="ax" x="146" y="156.2" text-anchor="end">Swish (SE)</text><rect class="bar s1" x="152" y="138.8" width="162.7" height="25.3"/><text class="vl" x="318.7" y="155.2">0.50</text><text class="ax" x="146" y="194.5" text-anchor="end">Twint (CH)</text><rect class="bar s1" x="152" y="177.1" width="422.9" height="25.3"/><text class="vl" x="578.9" y="193.5">1.30</text><text class="ax" x="146" y="232.8" text-anchor="end">PayNow (SG)</text><rect class="bar s1" x="152" y="215.4" width="422.9" height="25.3"/><text class="vl" x="578.9" y="231.8">1.30</text></svg><div class="cn">FedNow (USA) charges a flat $0.05, so it is not on this scale. Reuters puts Alipay, PayNow and Pix at 0.6 to 1.5% in Sep 2026, a different cut.</div></figure>

### Credit on UPI and the card rails

**Two products share one name.** A RuPay credit card on UPI is an ordinary card, linked to a UPI app, that settles on the RuPay network. A credit line on UPI is a pre-sanctioned bank loan limit that the user draws on through UPI. NPCI's circular treats them separately: the card is allowed for P2M, EMI, Autopay, Reserve Pay and biometric payments, but not P2P, card-to-card or cash withdrawal; the line comes as interest-free (CLIF) or interest-bearing (CLIB).[^22]

**RuPay credit on UPI: scale.** NPCI enabled it in 2022, and RuPay is the only network allowed to process credit card payments through UPI.[^52] By March 2026, 23 banks were live, including HDFC, ICICI, Axis, Kotak, SBI Cards and AU Small Finance Bank, and Google Pay, PhonePe, Paytm and BHIM supported it.[^53] From April to October 2024 it carried over 750 million payments worth ₹63,825.8 crore, about 91% above the year before.[^54][^55] a search turned up no FY26 volume series. <span class="badge unconfirmed">Unconfirmed</span>

**Merchant economics.** The card is the one UPI product where the merchant already pays. Reports say 0% at or below ₹2,000 and about 2% above, roughly 1.5% to the issuer and 0.5% to the network and acquirer; this comes from one source.[^56] <span class="badge unconfirmed">Unconfirmed</span> TechCrunch confirms only that merchants are charged above ₹2,000.[^52] The new 0.4% fee does not apply, because credit-linked UPI sits outside it.[^6]

**Credit lines: slow.** Credit lines on UPI opened to commercial banks in Sep 2023 and to small finance banks on 6 Dec 2024; ten banks were offering them by then. Volume was about ₹100 to 200 crore of roughly ₹10,000 crore a month of UPI credit, the rest being RuPay cards.[^57] The reason is incentives: the line pays no interchange and is small-ticket unsecured lending, while the card gives banks fees and customers rewards.[^58]

**Versus Visa, Mastercard and RuPay as a card.** On a Visa or Mastercard credit card the issuer, network and acquirer share an interchange that Counterpoint puts at 2.3 to 2.5%.[^58] Since 1 Oct 2022 merchants and aggregators may not store card numbers; only issuers and networks may, and each token is tied to the card, the requesting app and the device.[^59] A RuPay card on UPI changes the checkout: the user scans a QR and enters a UPI PIN, so the merchant never handles a card number, and Visa and Mastercard are not in the flow. That is the threat to them, and why they have worked with fintechs to put cards on UPI-style terminals.[^52]

**The apps.** Google Pay launched Flex with Axis Bank on 17 Dec 2025, a digital RuPay card used in the UPI flow.[^9] Paytm is relaunching Postpaid and targets ₹9,000 crore of quarterly disbursals within one to two years.[^31] Navi (4.4% of UPI volume) and super.money (1.7%) sit on the same rail.[^19] The research could not open a source on the credit terms or volumes of CRED, Slice, Navi or super.money, so do not quote numbers for them. <span class="badge unconfirmed">Unconfirmed</span> The structure is clear: bank apps hold the card and the loss, third-party apps hold the screen and take a commission or a fee.

**The interchange fight.** Banks want to be paid for credit risk, and the 0.4% fee does not cover credit. So the open question is whether NPCI cuts the card's roughly 2% to win merchants or lets banks keep it to win issuers. An inference: a credit line will keep asking for its own interchange until it gets one.

### Technology and infrastructure stack

Think in five pieces. **Identity and device binding:** the app binds to a SIM and device, so a stolen phone alone is not enough. **Authentication:** the UPI PIN (or now biometrics) is checked by the payer's bank, never the app. **Switch:** NPCI's central system routes requests, with each bank's core system on the other end; when a bank's system is slow, success rates drop for that bank's customers only. **Acquiring stack:** gateways add checkout pages, tokenised card storage, retries, routing across banks and reconciliation files. **Risk and fraud:** device signals, velocity checks, mule account detection. The books list gateway reliability, integration speed and compliance by design as the core B2B product problems.[^60]

The interview vocabulary: **success rate** (share of attempts that complete), **technical decline** versus **business decline** (bank system error versus insufficient balance or wrong PIN), **idempotency** (a retry must not double-charge), **webhook** (the gateway telling the merchant the result), **reconciliation** (matching your records to the bank's), **settlement** (when the merchant is actually paid), **chargeback** (a card dispute).

### Feature and product stack (every UPI surface)

Read this as a map of the rail, not a list of apps. Each row is something NPCI or the RBI defined once, which every app can then ship. As-of dates sit next to each number. A cell marked <span class="badge unconfirmed">Unconfirmed</span> had one source or no clean primary source.

| Feature | What it does | Launch and who | Limits and numbers | Adoption (as of) | PM question it raises |
|---|---|---|---|---|---|
| Pay by ID, QR, intent and collect | Payer pushes money to a UPI ID or scans a static or dynamic QR. Intent opens the payer's app from a merchant checkout. Collect is a merchant-initiated request the payer approves. | UPI went live on 11 Apr 2016, run by NPCI under RBI oversight.[^61] | P2P collect was switched off from 1 Oct 2025 (NPCI circular of 29 Jul 2025); the old cap was ₹2,000 a request.[^62] | 24.07 billion payments in Sep 2026. P2M is about 63% of volume and 30% of value (calculated from the Sep 2026 rows).[^63] 86% of P2M payments in FY26 were under ₹500.[^61] | If most merchant payments are tiny, which entry point (QR, intent, soundbox) decides who wins the merchant? |
| Core limits | Caps that protect banks and users. | NPCI circulars; categories raised on 15 Sep 2025. | P2P ₹1 lakh a day. Verified-merchant P2M up to ₹5 lakh a payment and ₹10 lakh a day in listed categories; credit card bills ₹5 lakh a payment and ₹6 lakh a day.[^64] | Not applicable | Does a higher ceiling bring in new use cases (tax, education) or just new fraud exposure? |
| UPI Autopay, one-time mandates, IPO mandates | Recurring debit on a mandate the user sets up once; a one-time mandate blocks funds; the IPO mandate blocks funds for a share application. | Autopay launch date not confirmed <span class="badge unconfirmed">Unconfirmed</span>. SEBI allowed UPI up to ₹5 lakh in public issues opening on or after 1 May 2022.[^65] | Without a fresh PIN, ₹15,000 a debit, or ₹1 lakh for categories such as brokers and insurance; validity up to 30 years.[^22][^66] | Jul 2025: over 50 million new mandates and 808 million executions, against 26 million and 392 million in Jul 2024. About 20 million revocations a month, per unnamed sources.[^66] Autopay was 53% of recurring payments in Jan 2025, up from 33%.[^67] | Most failed debits are low balance. Do you fix it with a reminder, a smart retry date, or a small reserve? |
| UPI Lite and Lite X | An on-device wallet for payments under ₹1,000 with no PIN. Lite X adds offline payment by NFC. | Lite is older; limits raised in 2024.[^68] Lite X launch date not found <span class="badge unconfirmed">Unconfirmed</span>. | Lite: ₹5,000 balance, ₹1,000 a payment, ₹10,000 a day.[^69] Lite X: ₹500 a payment, ₹2,000 offline balance, ₹4,000 a day, reconnect within 4 days, Android only.[^70][^71] | No published user or volume number found <span class="badge unconfirmed">Unconfirmed</span>. | Lite moves small payments off the bank's core system, so is it a success-rate feature or a cost feature? |
| UPI123Pay, feature phone, missed call, Hello UPI | Payments from feature phones by app, missed call, IVR or sound. Hello UPI adds voice commands in app and on a call. | UPI123Pay launched by the RBI on 8 Mar 2022; the RBI said about 40 crore feature phone users could benefit.[^72] Hello UPI launched 6 Sep 2023 at Global Fintech Fest.[^73] | Hello UPI on-call: ₹1,000 a payment, 5 payments in 24 hours. 123Pay limit not confirmed <span class="badge unconfirmed">Unconfirmed</span>. | No published adoption number found <span class="badge unconfirmed">Unconfirmed</span>. | This is an inclusion feature with near-zero revenue. Who pays for the IVR and language support? |
| UPI Circle (full and partial delegation) | A primary user lets up to five secondary users spend from the primary's account. Full: the secondary pays alone within limits. Partial: the primary approves every payment. | Introduced by NPCI in 2024; BHIM added full delegation on 25 Nov 2025.[^74][^75] | ₹15,000 a month, ₹5,000 a payment; 24-hour cooling period at ₹5,000. See the card below. | No adoption number published. | Who is the customer, the parent or the teen? |
| Credit on UPI (RuPay credit cards and credit lines) | A RuPay credit card or a pre-sanctioned credit line funds a UPI payment. | RuPay credit on UPI enabled in 2022; 23 banks live in Mar 2026.[^53] | P2M only for the card; no P2P, no cash withdrawal. Credit lines come as interest-free (CLIF) or interest-bearing (CLIB).[^22] Merchant fee about 2% above ₹2,000 <span class="badge unconfirmed">Unconfirmed</span>. | Apr to Oct 2024: over 750 million payments worth ₹63,825.8 crore, up about 91%.[^54][^55] | Whoever owns the credit relationship owns the margin. Is the app a distributor or a lender? |
| Biometric authentication | Fingerprint or face unlock replaces the UPI PIN. | Introduced at Global Fintech Fest 2025.[^76] | Needs explicit consent; key rotation within a year; goes inactive after 90 days unused; switched off on a PIN reset.[^22] | Over 6.29 billion biometric payments as of 31 Aug 2026.[^76] | Fewer PIN fails raise success rate, but is a device-level credential safe when the phone is shared? |
| Tap and Pay, NFC, wearables | Tap an unlocked NFC phone on an NFC POS terminal; the terminal's internet completes the payment. | Announced by the RBI Governor at Global Fintech Fest, 10 Sep 2026.[^77] | No PIN up to ₹5,000, PIN on the POS above that; works with RuPay credit on UPI. Wearables: not mentioned in the sources checked <span class="badge unconfirmed">Unconfirmed</span>. | Just launched; no number. | Does tap-to-pay at the POS reopen the card terminal to UPI, and who owns that terminal? |
| UPI international | Indian users pay at foreign merchants by QR; foreign visitors pay in India; UPI-PayNow carries person-to-person remittance. | Run by NPCI International. Live in 11 countries by Aug 2026, with Cambodia and Greece added in June 2026 and the Maldives on 30 Jul 2026.[^68] | UPI-PayNow: ₹60,000 (about SGD 1,000) a day, person to person only (2023 terms).[^78] The payer's app shows the foreign amount in rupees; the sources do not say who sets the FX rate <span class="badge unconfirmed">Unconfirmed</span>. | UPI is about 49% of global real-time payment volume (2024).[^61] No cross-border volume number found <span class="badge unconfirmed">Unconfirmed</span>. | Is the prize the tourist payment or the remittance corridor? |
| Bharat Connect (BBPS) | One interoperable bill-payment network with billers, apps and banks as operating units. | NPCI Bharat BillPay Ltd; renamed Bharat Connect at Global Fintech Fest 2024.[^79] | Cross-border bill pay for NRIs went live in Sep 2022. | 305 crore bills worth ₹14.8 lakh crore in CY2025, up from 56 crore in CY2021; 22.6 thousand billers (Dec 2025).[^80] | Bills are the stickiest payment habit. Can an app own the reminder and the autopay behind it? |
| e-rupee (CBDC) | A digital form of cash that is a direct RBI liability. UPI moves bank deposits; the e-rupee is the central bank's own money, with optional offline and programmable use. | Wholesale pilot 1 Nov 2022, retail pilot 1 Dec 2022.[^81] | No interest. Programmable pilots for food subsidy in Gujarat, Puducherry and Chandigarh.[^82] | ₹771.7 crore in circulation on 31 Mar 2026, down 24% from ₹1,016.5 crore.[^82] | What can a CBDC do that UPI cannot, besides programmable money and offline use? |
| Account Aggregator (AA) | A consent layer that lets a person share bank, tax or fund data with a lender or app. It is a data rail, not a payment rail. | Live since Sep 2021; Sahamati marked its fifth foundation day on 2 Sep 2026.[^83] | Consent-based, time-bound. | Over 500 million consents (2 Sep 2026). AA-enabled lending was ₹3.82 lakh crore across 3.68 crore loans in FY26.[^83][^84] | Lenders read a bank statement in seconds instead of weeks. Does a payments app with UPI data beat the bank on underwriting? |
| FASTag and NCMC | FASTag is an RFID toll tag linked to an account. NCMC is a RuPay tap card for transit and retail. | FASTag annual pass began 15 Aug 2025. NCMC launch date not confirmed <span class="badge unconfirmed">Unconfirmed</span>. | Annual pass ₹3,075 for 2026-27, one year or 200 crossings.[^85] | FASTag issued: 11.87 crore (Dec 2025).[^80] Over 77 lakh annual passes by Jun 2026; FASTag covers over 98% of National Highway toll collection.[^85] No NCMC number found <span class="badge unconfirmed">Unconfirmed</span>. | Transit is a closed loop on someone else's rail. Is it a payments product or a mobility product? |
| UPI Help, complaints and chargebacks | In-app dispute, bank escalation, the RBI Ombudsman, and now MyUPI as a cross-app view. | MyUPI (UPI Help 2.0) launched at Global Fintech Fest, Sep 2026, on NPCI's small language model FiMI.[^76] | Failed-payment refunds within T+1 (P2P) or T+5 (P2M), or ₹100 a day compensation; unresolved after 30 days goes to the RBI Integrated Ombudsman.[^86] | No official complaint-rate series found <span class="badge unconfirmed">Unconfirmed</span>. | The dispute flow is where trust is won. What is the first screen after "debited, not credited"? |
| Fraud, mule accounts and the Digital Payments Intelligence Platform (DPIP) | A shared risk layer across banks. The Smart Registry lets banks check accounts against common data; phase 2 would score each payment in real time. | DPIP Smart Registry went live on 1 Sep 2026 with 8 banks, run by the Indian Digital Payments Intelligence Corporation.[^87] | About 25 more banks within two months and the top 15 aggregators by end-January; data shared is salted and hashed. | UPI fraud: ₹1,087 crore in FY24, ₹981 crore in FY25, ₹805 crore in Apr to Nov FY26.[^88] | Where does the app's risk engine end and the shared one begin? |
| Delays and cooling-off rules | Friction by design at the riskiest moments. | After a PIN set or reset, Android allows ₹5,000 for the first payment and ₹5,000 over the first 24 hours; iOS ₹5,000 a day for 5 days.[^89] | RBI proposal (Apr 2026): a 1-hour provisional debit on transfers above ₹10,000 and trusted-person approval above ₹50,000 for vulnerable users; comments closed 8 May 2026.[^90] Final status not confirmed <span class="badge unconfirmed">Unconfirmed</span>. There is no general new-payee delay in force. | Not applicable | How much friction can you add before honest users leave? |

**What this stack means for a PM.** Almost every row is rails-level: NPCI or the RBI defines it once and every app can ship it, so it is a commodity within weeks. Autopay, Lite, QR, biometric, tap-to-pay, bill pay and the complaint layer are all in that group. Nothing here makes one app better than another for long; it only raises the floor.

The differentiating layer is app-level and sits on top of the rails. It is credit on UPI (who underwrites and who carries the loss), UPI Circle as a family product, merchant tools around the soundbox and settlement, the quality of the failure and dispute flow, and the risk engine that decides which payments to slow down. DPIP and MyUPI start to pull part of that into the rail, so check each year which parts of your edge have moved down a layer.

Two tests help in an interview. First, ask whether the feature changes who is on the rail (Circle, 123Pay, Hello UPI, Lite X) or only how often people use it (Autopay, biometric). Second, ask who bears the cost if it fails. Features that move cost to the bank (credit lines) behave differently from features that move it to the app (rewards, support). Name the layer before you propose the feature.

<figure class="chart"><figcaption><b>UPI fraud losses reported to Parliament, Rs crore</b> <em>Rs crore</em><span class="cs"> Amount involved in UPI fraud by financial year, from secondary reports of a Lok Sabha reply of 15 Dec 2025. FY26 covers April to November only.[^88]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="UPI fraud losses reported to Parliament, Rs crore (Rs crore)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">375</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">750</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">1,125</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1,500</text><text class="ax" x="113.0" y="264" text-anchor="middle">FY22</text><rect class="bar s1" x="70.3" y="210.9" width="83.9" height="37.1"/><text class="vl" x="112.2" y="206.9" text-anchor="middle">242</text><text class="ax" x="235.0" y="264" text-anchor="middle">FY23</text><rect class="bar s1" x="192.3" y="160.1" width="83.9" height="87.9"/><text class="vl" x="234.2" y="156.1" text-anchor="middle">573</text><text class="ax" x="357.0" y="264" text-anchor="middle">FY24</text><rect class="bar s1" x="314.3" y="81.3" width="83.9" height="166.7"/><text class="vl" x="356.2" y="77.3" text-anchor="middle">1,087</text><text class="ax" x="479.0" y="264" text-anchor="middle">FY25</text><rect class="bar s1" x="436.3" y="97.6" width="83.9" height="150.4"/><text class="vl" x="478.2" y="93.6" text-anchor="middle">981</text><text class="ax" x="601.0" y="264" text-anchor="middle">FY26 (Apr-Nov)</text><rect class="bar s1" x="558.3" y="124.6" width="83.9" height="123.4"/><text class="vl" x="600.2" y="120.6" text-anchor="middle">805</text></svg><div class="cn">The series is secondary, from reports of a Lok Sabha reply, and the FY23 case count is missing.</div></figure>

### Demand and supply dynamics, unit economics

Demand is habit plus acceptance. People pay by UPI because the merchant accepts it; merchants accept it because customers carry it. With acceptance close to universal in cities, growth now comes from Tier 3 and below, credit-funded payments, cross-border use and categories like bills and travel. Supply is the set of banks, apps and acquirers, and capacity in the switch; peak days (festive sales, the 1st of the month) strain bank systems.

**One UPI app on a ₹500 payment (illustrative, not company data).** Revenue today is zero, so the cost per payment (bank and cloud charges, fraud, support) is a pure loss, offset by reward spend that buys a habit. The fee changes the shape: on a ₹10,000 payment the app's slice is ₹8, but below ₹2,000 and at small merchants it is still zero. So the fee pays most on high-ticket merchant payments (travel, electronics, education, large retail) and almost nothing on the chai stall.

**A gateway on a ₹2,000 card payment (illustrative).** At 2% the gateway takes ₹40, pays the bank and network roughly ₹30, and keeps about ₹10 before fraud, support and engineering. That is why gateways push payouts, credit and subscriptions, and why zero-MDR UPI was close to a pure cost for them. Paytm's payment margin of about 4 basis points shows how thin it is.[^8]

### Family, teen, kids and Gen Z payments

**The problem.** UPI sits on a bank account, and a minor's account is the bank's call. ASER 2023 surveyed 34,745 rural youth aged 14 to 18: close to 90% had a smartphone at home, but among smartphone users only 19.8% of girls owned one, against 43.7% of boys.[^91] The question is how a parent keeps control without sharing a PIN.

**What the rules allow.**
- **Bank accounts.** RBI's circular of 21 Apr 2025 (RBI/2025-26/26) lets a minor of any age hold a savings or term deposit account through a guardian, and a minor aged 10 or above operate one alone. Banks set age and amount limits, decide on debit cards and internet banking, bar overdrafts, and had to align by 1 Jul 2025.[^92]
- **UPI Circle.** NPCI launched it on 28 Aug 2024. One primary user can delegate to up to 5 secondary users. Full delegation allows ₹15,000 a month and ₹5,000 a payment. Partial delegation needs the primary's PIN each time.[^93] On 25 Nov 2025 BHIM added full delegation valid for up to five years, with no bank-linked UPI ID needed by the delegate.[^94]
- **Prepaid wallets.** Under RBI's PPI Master Direction (27 Aug 2021) a minimum-detail wallet holds at most ₹10,000, and only full-KYC wallets may pay through the issuer's UPI handle. The text checked does not mention minors.[^95] RBI issued a draft 2026 PPI direction on 22 Apr 2026 with comments due 22 May; a search turned up no final version.[^96] <span class="badge unconfirmed">Unconfirmed</span>
- a search turned up no NPCI circular that sets a minimum age for a UPI ID <span class="badge unconfirmed">Unconfirmed</span>.

**Product approaches.**
1. **Delegation, no account.** Google Pay promoted Pocket Money on UPI Circle from 18 Apr 2026, fronted by a 15-year-old cricketer.[^97] It has a full mode and an approve-each-payment mode, with KYC at setup.[^98] Paytm launched Pocket Money on 18 May 2026: ₹500 in the first 30 minutes, ₹5,000 in the first 24 hours, ₹5,000 a payment, ₹15,000 a month, a mandatory device lock, no international payments or cash withdrawal.[^99] PhonePe launched UPI Circle on 15 Apr 2025 without teen branding, and a search turned up no PhonePe teen product <span class="badge unconfirmed">Unconfirmed</span>.[^100] Amazon Pay reportedly added a Circle in Oct 2025 (one source).[^101]
2. **Teen-first apps.** FamApp is open to ages 11 and up.[^102] Junio sells a RuPay prepaid card with parent allowances and won in-principle RBI PPI approval in Nov 2025 for a UPI-linked wallet.[^103]
3. **Bank-led.** SBI's Pehla Kadam (any age) and Pehli Udaan (10 and above) cap card use at ₹5,000 and mobile banking at ₹2,000 a day.[^104] Kotak's Junior debit card caps ATM and merchant use at ₹5,000 each a day.[^105] Neither page mentions UPI.

**What shut or pivoted, and why.** Akudo (Sep 2023) and Muvin (Feb 2024) closed, both attributed to an RBI order that forbade UPI in co-branding arrangements.[^106][^107] FamPay lost its issuing bank IDFC First in Feb 2023, rebuilt on Tri O Tech's PPI licence, lost about 400,000 users (roughly 30%) in the move, laid off 68 people in 2023 and now calls itself a "spending account for everyone".[^108] The pattern: each ran on a rail it did not own, a sponsor bank or a co-brand arrangement that one decision could end. Fi fits it: it served over 3.5 million youth customers until Federal Bank ended the partnership in Mar 2026.[^109]

**Business model and unit economics.** Teen payments are small, and UPI earns the app nothing. NPCI's 1.1% PPI interchange applies only to merchant payments above ₹2,000 (circular of 24 Mar 2023), so a teen paying ₹75 at a time earns almost none (an inference); whether the rate still holds is unverified <span class="badge unconfirmed">Unconfirmed</span>.[^110] Teen apps earn from fees: FamX Ultra ₹699, ATM withdrawals ₹29, video KYC ₹99, gaming codes (FY25 list).[^111] FamApp reportedly made FY25 revenue of ₹90 to 100 crore and a pre-tax profit of ₹10 to 12 crore, which it had not confirmed.[^111] Junio charges up to ₹100 for video KYC and pays cashback of up to 1.5%.[^112] For Google Pay and Paytm, Pocket Money earns nothing directly. Forrester notes that the bank funds and holds every transaction, and argues the prize is becoming the household default.[^113] The payoff arrives when the teen turns 18 and enters the merchant fee pool.

**Safety and trust.**
- **KYC.** Google Pay's full delegation asks for the relationship and a government ID number, which the bank verifies.[^114]
- **Mule recruitment.** In Kerala's Operation Cy-Hunt (Nov 2025) police made 263 arrests, and students had been told the money came from gaming platforms.[^115]
- **Gaming spend.** The Online Gaming Act (Aug 2025) bars banks, wallets and UPI from handling real-money game deposits.[^116]
- **Data.** The DPDP Rules (13 Nov 2025) start most duties by May 2027.[^117]
- **Grooming.** A search turned up no payments-specific data <span class="badge unconfirmed">Unconfirmed</span>. Design for it: no chat, no unknown P2P.

**Gen Z behaviour.** These numbers cover adults up to 30, not teens. In super.money's own-user sample, 76% of payments were below ₹2,000 (Dec 2025).[^118] TransUnion CIBIL counts anyone 30 or younger as Gen Z; they were 50% of new-to-card consumers in Mar 2026, up from 43% in Mar 2022.[^119] Under-30s were 59% of new investors in FY27 to Jun 2026 and 37.9% of 132.5 million registered investors.[^120]

| Product | Who | KYC | Money path | Earns | Status, 30 Oct 2026 |
|---|---|---|---|---|---|
| Google Pay Pocket Money | Teens, no age stated | Bank checks ID | Parent's account via Circle | Nothing direct | Live Apr 2026[^97] |
| Paytm Pocket Money | Teens, no age stated | Documents, unspecified | Parent's account, ₹15,000 a month | Nothing direct | Live 18 May 2026[^99] |
| PhonePe UPI Circle | Family, not teen-branded | Not stated | Parent's account | Nothing direct | Live Apr 2025[^100] |
| BHIM full delegation | Any delegate | Aadhaar or documents | Parent's account, 5-year validity | Nothing | Live Nov 2025[^94] |
| FamApp | 11 and up | Video KYC ₹99 | Prepaid wallet, card, UPI | Fees, subscription | Live; 0.9% of UPI in Aug 2026[^19] |
| Junio | Kids and teens | Video KYC up to ₹100 | RuPay prepaid card | Fees | UPI wallet awaits final RBI nod |
| SBI Pehli Udaan, Kotak Junior | 10 and up; under 18 | Birth proof, parent KYC | Own account, debit card | Deposits | Live |

**Interview questions.**
1. **Design a payments app for 13-year-olds.** Build on UPI Circle, not a bank account. Lead with parent controls, let limits grow with good behaviour, and measure verified identities, not installs.
2. **How would you make UPI Circle grow?** Sell it to the household, not the teen: pocket money, elders, staff, placed where the parent already pays. Raise the caps only after you see which use cases fill them.
3. **Should PhonePe launch a teen product?** Yes, as a mode inside UPI Circle, not a new app. Google Pay and Paytm have moved, and the build cost is small against losing the next cohort.
4. **Pocket Money earns nothing. Why fund it?** It buys a verified identity and a habit before the user is bankable. Track retention into adulthood, because payback is fee share and cross-sell at 18.
5. **FamApp sees three giants enter. What do you do?** Do not fight on payment. Own what delegation cannot offer: a balance, saving, earning tasks, a path to adult KYC.
6. **You are a bank PM under the age-10 rule. What do you build?** A Circle-based youth offer that links spend to saving. Forrester says to measure identity creation, not feature activation.

### The last 24 months in dated bullets

- **Late 2024:** NPCI pushes the 30% market-share cap deadline to 31 Dec 2026, its second deferral.[^33] <span class="badge unconfirmed">Unconfirmed</span> (month not confirmed)
- **2025:** On-device biometric authentication and Aadhaar face authentication for UPI PIN setup arrive.[^3]
- **31 Dec 2025:** RBI deadline for payment aggregators that handle only in-person payments to apply for authorisation; those that missed it had to wind up by 28 Feb 2026.[^23]
- **17 Dec 2025:** Google launches Flex by Google Pay, a RuPay credit card on UPI with Axis Bank.[^9]
- **Jan 2026:** PhonePe files an updated draft prospectus for an offer-for-sale-only IPO, and SEBI approves it on 20 Jan.[^121][^122]
- **24 Feb 2026:** Stripe reports $1.9 trillion of 2025 volume and a $159 billion tender valuation.[^123]
- **16 Mar 2026:** PhonePe pauses its IPO citing geopolitical tensions and volatility in global capital markets.[^124][^121]
- **24 Apr 2026:** RBI cancels the banking licence of Paytm Payments Bank under section 22(4) of the Banking Regulation Act; the Delhi High Court orders it wound up on 8 Jul 2026.[^125]
- **12-15 Jun 2026:** Razorpay confidentially files its draft prospectus, aiming to raise ₹5,000-6,000 crore.[^126]
- **22 Jun 2026:** Meta invests about $900 million in CRED at a $4.5 billion post-money valuation; Kunal Shah becomes global head of WhatsApp.[^127]
- **26 Jul 2026:** PhonePe's FY26 numbers: revenue ₹7,920 crore, consolidated net loss ₹2,792 crore.[^11]
- **15 Sep 2026:** Government announces the 0.4% UPI merchant fee, to start 15 Oct.[^6]
- **30 Sep 2026:** Apple Pay launches in India with Axis Bank Visa and Mastercard cards, without UPI or RuPay.[^18]
- **7-8 Oct 2026:** RBI removes Paytm Payments Bank from the scheduled banks list; Paytm stock falls up to 10% intraday on 8 Oct.[^33]
- **13 Oct 2026:** NPCI's steering committee defers the fee to "immediately post Diwali", after trader bodies asked for a delay.[^128]
- **26 Oct 2026:** Paytm reports Q2 FY27 profit after tax of ₹225 crore on revenue of ₹2,648 crore.[^8]

### India versus global

India built a public, interoperable rail first and let private apps compete on it. The US and Europe grew card networks (Visa, Mastercard) and private wallets (PayPal, Apple Pay) with fees baked in; Brazil's Pix and Singapore's PayNow resemble UPI, and Reuters puts the fees on Alipay, PayNow and Pix at 0.6% to 1.5%, which is the benchmark the 0.4% UPI fee gets compared with.[^32] The global payments layer is led by Stripe ($1.9 trillion of volume in 2025) and Adyen, Checkout.com and PayPal's Braintree below it.[^123][^129] In India, the card is a smaller story than in the US: UPI is the default for everyday spending, and cards matter for credit, online international use and high-ticket purchases. That is why credit on UPI is the contested bridge.

### Open fights and where moats are real or weak

- **Concentration versus competition.** Two apps hold about 78% of volume. The cap is meant to limit that, but it has been deferred twice, and the fee income may deepen the lead.[^32] Moat: real for reach and trust, weak for product, since an app can be swapped in one tap.
- **Who pays for the rail.** Merchants will pay; users are promised free. Critics note that the legal payer and the economic payer differ, because merchants can change prices.[^130]
- **Gateway versus app.** The aggregators are lobbying to become direct UPI acquirers so they keep more of the 30% acquiring slice.[^13] Moat for gateways: switching costs from integration and reconciliation, weak on price.
- **Credit on payments.** Whoever owns the "pay now, credit behind it" flow owns the high-margin part. Moat: balance sheet partners and underwriting data, real but regulated.
- **Cards and wallets returning.** Apple Pay's entry is cards only today.[^18]

### What PMs in this industry worry about

Success rate and its tail (what happens in the 2% that fail), pending states (the "debited, not credited" window and how fast it resolves), fraud and scams (social engineering on UPI collect requests, mule accounts), merchant onboarding drop-off, device and network quality in Tier 3 and below, and compliance changes that land on short notice (the fee, the cap, aggregator rules). The books add feature bloat in a simple payments app and designing the failure flow before the success flow.[^131]

### Metrics that matter, with a driver tree

| Level | Metric | Why |
|---|---|---|
| North star (app) | Monthly transacting users, or payments per active user | Habit is the asset |
| North star (gateway) | Successful payment volume, and success rate | The merchant's outcome |
| Inputs | Activation rate, payment success rate, repeat rate, merchant acceptance, attach rate of loans and insurance | The levers |
| Guardrails | Fraud loss rate, complaint rate, pending-state duration, cost per payment | Protect trust and margin |
| Rail health | Uptime, technical decline rate by bank, peak transactions per second | Where RCA starts |

The books give typical benchmarks: authorisation rate above 95%, uptime of 99.95%, LTV to CAC above 3.[^132] Treat them as interview anchors, not facts about any company.

```diagram
type: tree
title: Why did UPI payments completed fall?
tree: |
  Payments completed
    Attempts started
      Traffic and mix (festival, season, outage elsewhere)
      Entry points (QR, number, third-party app checkout)
    Success rate
      Technical declines (bank down, switch slow, app crash)
      Business declines (balance, wrong PIN, limits)
      User abandon (PIN screen, pending states, offer failure)
    Measurement
      Logging or dashboard bug
      Definition change (count vs value, one app vs all)
```

### Strategic questions the industry faces

1. If you run an app with 45% share and the 30% cap bites, do you stop onboarding or change what you sell?
2. Does the 0.4% fee push merchants back to cash or to cards, and who loses first?
3. Should a gateway become a bank-licensed acquirer or stay software?
4. Is credit on UPI a distribution business or a risk business, and who should own the loss?
5. What does a messaging app (WhatsApp) need to win payments that it does not have after eight years?
6. How should a gateway price when the rail it rides is free but its services are not?
7. Can a card network or Apple win share in India without UPI?
8. How would you grow payments in Tier 3 when the per-payment revenue is near zero?

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. The 30% cap bites: stop onboarding or change what you sell?**
- *Way in.* A cap on volume share does not cap revenue. Ask what each extra user earns, then protect the high-value ones.
- *Breaks down with.* Revenue per user is payments (near zero) plus distribution. Rank cohorts by distribution revenue per user.

**Q2. Does the 0.4% fee push merchants to cash or to cards, and who loses first?**
- *Way in.* Fee-sensitive means thin margin and a big ticket. The fee only touches payments above ₹2,000.
- *Breaks down with.* Merchant choice is margin versus fee versus customer habit. The switching cost to cards is higher than 0.4%.

**Q3. Should a gateway become a bank-licensed acquirer or stay software?**
- *Way in.* A licence buys control of money flow and costs capital and compliance. Software is lighter and wins on developer experience.
- *Breaks down with.* Compare take rate per rupee, capital per rupee, and time to launch.

**Q4. Is credit on UPI distribution or risk, and who owns the loss?**
- *Way in.* Two different products: a bank credit line (bank's loan) and a RuPay card. The app's role differs.
- *Breaks down with.* Loss ownership is a pricing question: who sees better data and who can collect.

**Q5. What does WhatsApp need to win payments after eight years?**
- *Way in.* Reach is not the gap. The gap is the money habit and a business model.
- *Breaks down with.* Habit loop: trigger in chat, trust in bank PIN, reward. Missing: a repeated merchant use case.

**Q6. How should a gateway price when the rail is free but services are not?**
- *Way in.* Charge for outcomes the merchant values: success rate, settlement speed, reconciliation, fraud cover.
- *Breaks down with.* Value-based pricing by merchant size: small merchants pay by subscription, large by basis points on added success.

**Q7. Can a card network or Apple win share in India without UPI?**
- *Way in.* Cards are optional for most Indians, and UPI is free. Win where UPI is weak.
- *Breaks down with.* Segment by high ticket, foreign, and credit-driven spend, where UPI rewards and limits bind.

**Q8. How do you grow payments in Tier 3 when per-payment revenue is near zero?**
- *Way in.* Do not grow payments; grow what rides on them, at low cost to serve.
- *Breaks down with.* Unit economics: acquisition cost per agent, active users per agent, and revenue per active user.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- IIMC PM Casebook 2023-24
- XLRI Prometheus PM Casebook 2025
- FMS ProdSoc Product Casebook 2025-26
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 127 web sources, 0 podcast moments, 1 subscriber article (all in the footnotes)
Unconfirmed: 28 items in this module
As of: 31 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [npci.org.in](https://npci.org.in/product/upi/product-statistics)
[^2]: [newindianexpress.com](https://newindianexpress.com/business/2026/Oct/01/upi-transaction-volume-value-falls-by-15-to-rs-2937-lakh-crore-in-september-ahead-of-mdr)
[^3]: [pib.gov.in](https://pib.gov.in/FactsheetDetails.aspx?id=150962)
[^4]: [data.indiadispatch.com](https://data.indiadispatch.com/payments/upi-transactions)
[^5]: [newindianexpress.com](https://newindianexpress.com/business/2026/Sep/15/upi-mdr-what-changes-for-merchants-consumers-and-payments-above-rs-2000-from-october-15)
[^6]: [financialservices.gov.in](https://financialservices.gov.in/sites/default/files/2026-09/FAQs---Merchant-Discount-Rate--MDR--on-Select-UPI--P2M--Transactions_0.pdf)
[^7]: [entrackr.com](https://entrackr.com/fintrackr/cashfree-posts-rs-640-cr-revenue-in-fy25-losses-rise-14-10533753)
[^8]: [paytm.com](https://paytm.com/document/ir/financial-results/Earning-Release_Q2-FY-2027_INR_Paytm.pdf)
[^9]: [blog.google](https://blog.google/intl/en-in/products/explore-communicate/flex-by-google-pay-reimagining-everyday-credit-for-india/)
[^10]: [thehindu.com](https://thehindu.com/business/upi-mdr-on-select-merchant-transactions-shall-be-implemented-post-diwali/article71578558.ece)
[^11]: [entrackr.com](https://entrackr.com/fintrackr/decoding-phonepe-fy26-the-rs-364-cr-loss-behind-the-rs-2792-cr-headline-12199210)
[^12]: IIMA ProdMan PrepBook 2025-26, p.134
[^13]: [bfsi.economictimes.indiatimes.com](https://bfsi.economictimes.indiatimes.com/articles/upi-mdr-how-the-new-0-4-fee-will-flow-across-banks-and-fintechs/134683686)
[^14]: [inc42.com](https://inc42.com/buzz/navi-crosses-5-upi-market-share-as-phonepe-google-pay-slip-in-october/)
[^15]: [medianama.com](https://medianama.com/2026/11/223-phonepe-google-pay-upi-share-october-2026/)
[^16]: [productgrowth.in](https://productgrowth.in/insights/fintech/phonepe-google-pay-upi-share-september-2026/)
[^17]: [entrackr.com](https://entrackr.com/news/upi-transaction-volume-stays-above-24-bn-despite-18-m-o-m-dip-in-september-12611636)
[^18]: [medianama.com](https://medianama.com/2026/09/223-apple-pay-india-upi-licence/)
[^19]: [inc42.com](https://inc42.com/buzz/upi-in-august-navis-market-share-climbs-to-4-4-phonepe-google-pay-slip/)
[^20]: [moneycontrol.com](https://moneycontrol.com/technology/phonepe-google-pay-combined-market-share-falls-below-80-for-the-first-time-article-13951849.html)
[^21]: [productgrowth.in](https://productgrowth.in/numbers/upi-app-market-share-india/)
[^22]: [avantiscdnprodstorage.blob.core.windows.net](https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/59640/NPCI-issued-the-UPI-Consolidated-Circular-Version-1-0-SEP182026.pdf)
[^23]: [rbi.org.in](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896)
[^24]: [economictimes.indiatimes.com](https://economictimes.indiatimes.com/news/economy/policy/upi-charges-from-october-15-faqs-on-who-will-pay-0-4-mdr-and-what-consumers-small-vendors-large-merchants-need-to-know/articleshow/134266293.cms)
[^25]: [zeebiz.com](https://zeebiz.com/india/news-upi-transactions-november-2026-24-72-billion-transactions-406248)
[^26]: [businesstoday.in](https://businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01)
[^27]: [business-standard.com](https://business-standard.com/industry/banking/mdr-delay-clouds-decision-on-dec-31-deadline-for-upi-market-share-cap-126113001181_1.html)
[^28]: [livemint.com](https://livemint.com/money/upi-transactions-above-2-000-0-4-mdr-deferred-until-after-diwali-says-npci-11791878899700.html)
[^29]: [bfsi.economictimes.indiatimes.com](https://bfsi.economictimes.indiatimes.com/amp/articles/bfsi-stocks-this-week-bank-nifty-falls-2-47-insurance-distributors-rally-on-irdai-review-panel/136225837)
[^30]: [businesstoday.in](https://businesstoday.in/latest/economy/story/upi-payments-above-rs2000-to-attract-0-4-mdr-after-diwali-who-pays-who-is-exempt-and-when-charges-begin-566737-2026-11-10)
[^31]: [medianama.com](https://medianama.com/2026/10/223-upi-mdr-windfall-paytm/)
[^32]: [reuters.com](https://reuters.com/world/india/big-get-bigger-indias-upi-fee-shift-entrench-dominant-incumbents-2026-09-22/)
[^33]: [upstox.com](https://upstox.com/news/market-news/stocks/paytm-shares-decline-10-goldman-sachs-analysts-flag-upi-cap-deadline-as-material-event/article-201510/)
[^34]: [terra-insight.com](https://terra-insight.com/insights/upi-zero-mdr-regime-section-269su-pss-act-india/)
[^35]: [financialservices.gov.in](https://financialservices.gov.in/sites/default/files/2026-05/DFS-ANNUAL-REPORT-ENGLISH-2025-26.pdf)
[^36]: [folo.one](https://folo.one/deep-dives/upi-mdr-reimpose-amendment-bill-2026)
[^37]: [policycircle.org](https://policycircle.org/opinion/upi-mdr-lapsed-subsidy/)
[^38]: [tribuneindia.com](https://tribuneindia.com/news/business/finance-ministry-dismisses-speculation-of-mdr-of-upi-transactions-says-claims-false-baseless)
[^39]: [startupfeed.in](https://startupfeed.in/parliamentary-panel-recommends-mdr-on-upi-what-it-means-for-phonepe-paytm-google-pay-and-indias-fintech-ecosystem/)
[^40]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2296594&reg=48&lang=1)
[^41]: [pib.gov.in](https://pib.gov.in/PressReleseDetailm.aspx?PRID=2310586&amp=&lang=1&amp=&reg=3)
[^42]: [barandbench.com](https://barandbench.com/news/litigation/supreme-court-refuses-to-stay-centres-decision-to-levy-mdr-on-merchant-upi-transactions-over-2000)
[^43]: [thefederal.com](https://thefederal.com/category/business/upi-mdr-charges-deferred-until-after-diwali-259449)
[^44]: [inc42.com](https://inc42.com/features/mdr-on-upi-is-here-but-who-foots-the-bill/)
[^45]: [medianama.com](https://medianama.com/2026/08/223-upi-mdr-charges-users-finance-ministry/)
[^46]: [theprobe.in](https://theprobe.in/governance/upi-mdr-charge-no-gazette-12544678)
[^47]: [techcrunch.com](https://techcrunch.com/2024/12/31/india-again-delays-rules-to-break-phonepe-google-pay-duopoly)
[^48]: [startupfeed.in](https://startupfeed.in/upi-30-percent-cap-deadline-phonepe-google-pay-2026/)
[^49]: [business-standard.com](https://business-standard.com/specials/bs-events/phonepe-sameer-nigam-upi-mdr-payment-charges-foreign-capital-sustainability-126102701588_1.html)
[^50]: [outlookmoney.com](https://outlookmoney.com/banking/no-upi-day-on-october-2-mobile-retailers-to-protest-over-mdr-charges)
[^51]: [the-ken.com](https://the-ken.com/story/upi-can-be-forever-or-free-not-both/) (subscriber article)
[^52]: [techcrunch.com](https://techcrunch.com/2025/01/09/india-rupay-upi-payment-push-is-cutting-out-visa-and-mastercard/)
[^53]: [cardtrail.in](https://cardtrail.in/news/rupay-credit-card-upi-expansion-2026/)
[^54]: [ibef.org](https://ibef.org/news/16-of-card-spends-happen-on-rupay-half-of-it-on-credit-via-upi-national-payments-corporation-of-india-npci)
[^55]: [easemoney.in](https://easemoney.in/news/rupay-credit-card-upi-transactions-fy25-growth/)
[^56]: [terra-insight.com](https://terra-insight.com/insights/rupay-credit-card-on-upi-2-percent-surcharge-india/)
[^57]: [business-standard.com](https://business-standard.com/amp/finance/news/rbi-allows-small-finance-banks-to-offer-pre-sanctioned-credit-line-on-upi-124120600474_1.html)
[^58]: [outlookbusiness.com](https://outlookbusiness.com/news/credit-cannibalism)
[^59]: [ujjivansfb.bank.in](https://ujjivansfb.bank.in/banking-blogs/personal-finance/rbi-card-tokenisation-rules)
[^60]: IIMA ProdMan PrepBook 2025-26, p.133
[^61]: [pib.gov.in](https://pib.gov.in/PressReleaseIframePage.aspx?PRID=2257087&reg=48&lang=2)
[^62]: [theweek.in](https://theweek.in/wire-updates/business/2025/08/14/dcm65-biz-npci-collect.html)
[^63]: [dataful.in](https://dataful.in/datasets/431/)
[^64]: [newsonair.gov.in](https://newsonair.gov.in/npci-raises-upi-person-to-merchant-transaction-limit-to-%E2%82%B95-lakh)
[^65]: [business-standard.com](https://business-standard.com/amp/article/markets/retail-investors-can-use-upi-for-up-to-rs-5-lakh-payment-in-public-issues-122040500871_1.html)
[^66]: [business-standard.com](https://business-standard.com/amp/finance/news/upi-autopay-revocations-hit-20-mn-monthly-over-low-customer-balances-125090700500_1.html)
[^67]: [equentis.com](https://equentis.com/blog/?p=52612)
[^68]: [static.pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc2026824968201.pdf)
[^69]: [tech2.com](https://tech2.com/technology/explained-what-is-upi-lite-how-it-works-and-which-apps-support-it-text-ws-l-10058720.html)
[^70]: [ujjivansfb.bank.in](https://ujjivansfb.bank.in/banking-blogs/banking-services/upi-lite-litex-vs-regular-upi-guide)
[^71]: [npci.org.in](https://npci.org.in/what-we-do/upi-lite/upi-lite-x/product-overview)
[^72]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=53385)
[^73]: [taxguru.in](https://taxguru.in/rbi/hello-upi-npci-voice-assisted-upi-experience.html)
[^74]: [fonearena.com](https://fonearena.com/blog/433784/npci-upi-circle-secondary-users.html)
[^75]: [business-standard.com](https://business-standard.com/finance/news/upi-circle-delegated-payments-bhim-new-users-lalitha-nataraj-125112500479_1.html)
[^76]: [outlookmoney.com](https://outlookmoney.com/banking/upi-adds-tap-and-pay-ai-based-myupi-features)
[^77]: [indianweb2.com](https://indianweb2.com/2026/09/rbi-governor-unveils-new-upi.html)
[^78]: [natlawreview.com](https://natlawreview.com/article/cross-border-unified-payments-interface-upi-transactions-connecting-india-world)
[^79]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Bharat_Connect)
[^80]: [rbi.org.in](https://rbi.org.in/Scripts/PublicationsView.aspx?id=23813)
[^81]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Digital_rupee)
[^82]: [businessupturn.com](https://businessupturn.com/sectors/banking/digital-rupee-in-circulation-falls-24-to-rs-771-7-crore-even-as-rbi-expands-cbdc-pilots)
[^83]: [sahamati.org.in](https://sahamati.org.in/media-article/account-aggregator-crosses-500-million-consents-as-india-marks-5th-aa-foundation-day/)
[^84]: [english.khabarpatri.com](https://english.khabarpatri.com/2026/10/16/crif-sahamati-account-aggregator-lending-fy26/)
[^85]: [nbmcw.com](https://nbmcw.com/news/roads-highways/over-77-lakh-fastag-annual-passes-issued-nhai-expands-barrier-free-tolling.html)
[^86]: [business.phonepe.com](https://business.phonepe.com/articles/upi-transaction-failed-but-money-deducted-complete-resolution-guide)
[^87]: [medianama.com](https://medianama.com/2026/09/223-dpip-smart-registry-fraud-prevention/)
[^88]: [madhyamamonline.com](https://madhyamamonline.com/amp/india/upi-linked-frauds-amount-to-rs-805-crore-far-fy26-govt-1477281)
[^89]: [sbi.bank.in](https://sbi.bank.in/web/yono/blog/understand-upi-transaction-limits-cooling-period-and-payment-tips)
[^90]: [businesstoday.in](https://businesstoday.in/technology/news/story/rbi-suggests-cooling-off-period-for-upi-bank-transfers-what-it-means-for-you-525178-2026-04-10)
[^91]: [asercentre.org](https://asercentre.org/wp-content/uploads/2022/12/ASER-2023_Main-findings-1.pdf)
[^92]: [rbi.org.in](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12835)
[^93]: [npci.org.in](https://npci.org.in/PDF/npci/press-releases/2024/NPCI-Press-Release-RBI-Governor-Launches-Key-Digital-Payment-Initiatives-at-Global-Fintech-Festival-2024.pdf)
[^94]: [outlookmoney.com](https://outlookmoney.com/banking/bhim-rolls-out-delegated-upi-payments-with-spending-caps-and-long-validity)
[^95]: [rbi.org.in](https://rbi.org.in/scripts/bs_viewmasdirections.aspx?id=12156)
[^96]: [khaitanco.com](https://khaitanco.com/sites/default/files/2026-05/ERGO_RBI_PPI_12May2026.pdf)
[^97]: [medianews4u.com](https://medianews4u.com/google-pay-launches-pocket-money-campaign-with-tbwa-lintas-to-drive-financial-independence-among-teenagers/)
[^98]: [outlookbusiness.com](https://outlookbusiness.com/ampstories/news/google-pay-launches-pocket-money-via-upi-circle-check-features-limits-setup-guide)
[^99]: [nsearchives.nseindia.com](https://nsearchives.nseindia.com/corporate/PAYTM_18052026090030_SECoveringPressRelease.pdf)
[^100]: [phonepe.com](https://phonepe.com/press/phonepe-goes-live-with-upi-circle)
[^101]: [zacks.com](https://zacks.com/stock/news/2764657/amazons-fintech-play-with-upi-circle-can-the-technology-deliver)
[^102]: [famapp.in](https://famapp.in)
[^103]: [entrackr.com](https://entrackr.com/snippets/junio-receives-rbi-approval-to-issue-prepaid-payment-instruments-10628174)
[^104]: [sbi.bank.in](https://sbi.bank.in/web/personal-banking/accounts/saving-account/savings-account-for-minors)
[^105]: [kotak.bank.in](https://kotak.bank.in/en/personal-banking/cards/debit-cards/junior-debit-card.html)
[^106]: [glenbrook.com](https://glenbrook.com/payments_news/y-combinator-backed-akudo-to-shut-down-operations/)
[^107]: [inc42.com](https://inc42.com/?p=441191)
[^108]: [yourstory.com](https://yourstory.com/2024/05/fampay-has-distanced-itself-from-its-teen-focussed-roots)
[^109]: [techcrunch.com](https://techcrunch.com/2026/03/11/india-neobank-fi-winds-down-banking-services-on-its-platform)
[^110]: [india.entrepreneur.com](https://india.entrepreneur.com/news-and-trends/fee-of-up-to-11-on-merchant-transactions-above-inr-2000/448699)
[^111]: [entrackr.com](https://entrackr.com/exclusive/exclusive-famapps-turnaround-with-profitability-new-round-and-co-founder-exit-9366444)
[^112]: [junio.in](https://junio.in)
[^113]: [forrester.com](https://forrester.com/blogs/how-google-pay-is-using-upi-circle-to-reach-young-bank-customers-in-india/)
[^114]: [support.google.com](https://support.google.com/pay/india/answer/15128460)
[^115]: [thehitavada.com](https://thehitavada.com/Encyc/2025/11/3/police-sting-reveals-cybercrimes-newest-recruits-in-kerala.html)
[^116]: [entrackr.com](https://entrackr.com/news/govt-kills-real-money-gaming-with-gaming-bill-in-lok-sabha-9680680)
[^117]: [lkslaw.com](https://lkslaw.com/insights/articles/digital-personal-data-protection-rules-2025-incremental-tweaks-and-the-way-ahead)
[^118]: [outlookmoney.com](https://outlookmoney.com/personal-finance/gen-z-leads-high-frequency-small-value-digital-payments-says-report)
[^119]: [outlookbusiness.com](https://outlookbusiness.com/industry/credit-cards-bnpl-unsecured-loans-how-gen-z-is-rewriting-indias-borrowing-habit)
[^120]: [outlookmoney.com](https://outlookmoney.com/amp/story/invest/gen-z-leads-the-charge-as-indias-investor-base-hits-1325-million)
[^121]: [inc42.com](https://inc42.com/features/indian-startup-ipo-tracker-2026/)
[^122]: [moneycontrol.com](https://moneycontrol.com/technology/upi-mdr-will-push-us-closer-to-ipo-filing-may-list-this-financial-year-phonepe-ceo-sameer-nigam-article-14031155.html)
[^123]: [stripe.com](https://stripe.com/newsroom/news/stripe-2025-update)
[^124]: [sg.finance.yahoo.com](https://sg.finance.yahoo.com/news/walmart-backed-phonepes-india-pauses-082412503.html)
[^125]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=62621)
[^126]: [economictimes.indiatimes.com](https://economictimes.indiatimes.com/markets/ipos/fpos/razorpay-files-ipo-papers-confidentially/articleshow/131732357.cms)
[^127]: [inc42.com](https://inc42.com/buzz/kunal-shah-leaves-cred-for-top-role-at-whatsapp/)
[^128]: [economictimes.indiatimes.com](https://economictimes.indiatimes.com/tech/technology/upi-mdr-rollout-deferred-beyond-diwali/articleshow/134911967.cms)
[^129]: [fxcintel.com](https://fxcintel.com/research/analysis/stripe-annual-letter-2025)
[^130]: [frontline.thehindu.com](https://frontline.thehindu.com/economy/upi-mdr-merchant-transaction-fee-costs-impact-consumers/article71491046.ece)
[^131]: IIMA ProdMan PrepBook 2025-26, p.138
[^132]: IIMA ProdMan PrepBook 2025-26, p.137
