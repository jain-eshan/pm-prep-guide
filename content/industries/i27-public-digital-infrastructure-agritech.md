---
id: i27-public-digital-infrastructure-agritech
title: "Public digital infrastructure and agritech"
section: industries
order: 28
minutes: 15
level: playbook
status: researched-unchecked
as_of: 2026-11-26
summary: "How India's public digital rails and farm platforms make money, why sign-ups don't always turn into use, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i27-public-digital-infrastructure-agritech
tags: [industry-playbook, govtech-public-rails-and-agritech]
---

# Public digital infrastructure and agritech

Airtel has asked candidates to design a KYC (know your customer, an identity check) product without facial biometrics, to launch one in a new market, and to say how they'd measure it. Questions like these assume you know what India's public systems do and what they charge. This brief covers that for identity checks, tolls, open commerce and government marketplaces, and for agritech (technology businesses that serve farming). In about 15 minutes you'll see how the money moves, who earns what, what PMs here worry about, and the questions you're likely to get. The four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** this brief has two linked halves. A public rail is a system the state builds so that any approved app can use it: Aadhaar (the national identity number), DigiLocker (a document wallet), FASTag (the toll tag), ONDC (an open network where one app can buy from sellers on another) and GeM (the government's buying marketplace). Agritech sells seeds, advice and market access to farmers, the least digitised users of those rails.
- **The money:** rails charge close to nothing by design. A successful Aadhaar eKYC (an online identity check) costs a bank or fintech ₹3.60.[^1] Agritech trades in large volumes at thin margins: DeHaat had ₹3,010 crore of revenue in FY25 (the year to March 2025), and ₹2,708 crore went on buying produce and inputs.[^2]
- **What's changing:** the rails have the sign-ups and now need the use. ONDC passed 500 million cumulative transactions in July 2026 but ran at about nine million a month in June.[^3] UPI (India's instant payment rail) did 25.47 billion in October 2026.[^4] The FASTag annual pass crossed 1 crore holders,[^5] and consent managers (registered firms that manage your data permissions) started on 13 November 2026 under the DPDP Act, India's data protection law.[^6]
- **Companies to know:** Aadhaar, DigiLocker, FASTag, ONDC, GeM, DeHaat, AgroStar and Ninjacart. Related briefs: [payments and UPI](#i01-payments-upi), [banking and lending](#i17-banking-lending-cards), [healthcare](#i19-healthcare-pharma) and [retail and FMCG](#i23-retail-fmcg-supply-chain) (fast-moving consumer goods).

My short take on public rails is that they do well when people are forced or paid to use them, and stall when people must change a habit for something the old option already gives. So the opening for a product is in the layer on top, meaning onboarding, consent, credit and logistics. If the question is about agritech, I'd ask where the margin is and who carries the credit and the unsold stock.

## How the money flows

A FASTag toll shows how a rail pays several parties in small slices. The issuer bank gave you the tag, the acquirer bank works for the toll plaza, and NETC is the national system that connects the two.

```diagram
type: flow
title: Path of a ₹150 toll on FASTag
steps:
  - Approach the lane | A reader scans the tag on the windscreen
  - Look up the tag | The plaza's acquirer bank checks it through NETC and finds your issuer bank
  - Debit | The issuer bank takes the toll from your prepaid balance or annual pass, and the barrier opens
  - Settle | NETC moves the money to the acquirer bank, which pays the toll operator
  - Share the fee | A small interchange fee on the toll goes to the issuing side
  - Handle exceptions | A low balance or a missed read becomes a dispute or an e-notice
```

On a ₹150 toll, an interchange fee of 1% is ₹1.50. That uses the rate set in 2022, which may have changed since.[^7] With the annual pass the sum is different: ₹3,075 for 200 crossings is about ₹15 a crossing, and NHAI (the national highways authority) pays toll operators for the gap.[^8][^9]

| Revenue line | Who pays | Rate or size, with date |
|---|---|---|
| Identity check fee | Banks and fintechs pay UIDAI, the Aadhaar authority | ₹3.60 per successful eKYC; ₹0.60 per yes or no check or failed eKYC, from 1 November 2025[^1] |
| Toll interchange | Comes out of the toll value, to the issuer bank | Set at 1% from April 2022, down from 1.5%[^7] |
| Marketplace charge | GeM sellers | 0.30%, orders up to ₹10 lakh free, capped at ₹3 lakh; 97% of orders pay nothing, as of August 2026[^10] |
| Open network fees | Sellers and buyer apps on ONDC | Each app sets its own; the network fee is small[^11] |
| Farm input margin | Farmers | AgroStar kept about 31% over materials cost on product sales in FY25 (calculated)[^12] |
| Farm produce trading | Buyers of produce | DeHaat's blended spread was near 10% in FY25 (calculated); output was about 80% of revenue[^2] |

**The rail earns very little, so the money is in what gets built on top of it.** A lender, for example, pays ₹3.60 and saves a paper identity check. A farm platform earns at sowing on inputs and again at harvest on produce, and carries the credit risk in between.

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [Aadhaar](#i27-public-digital-infrastructure-agritech-companies~aadhaar) (UIDAI) | State identity registry, fee per check | About 134 crore live holders, Mar 2026[^13] | Reach and low price | Failed fingerprints and faces; privacy limits |
| [DigiLocker](#i27-public-digital-infrastructure-agritech-companies~digilocker) | State document wallet, free to users | 72.43 crore users, Aug 2026[^14] | Verified documents that firms can pull | Documents are issued far more than they are accessed[^15] |
| [FASTag](#i27-public-digital-infrastructure-agritech-companies~fastag) (NHAI) | Toll rail run with banks | 6.23 crore active users, mid 2026;[^16] 1 crore annual passes, Sep 2026[^5] | Near-universal on highways | Payment failures at barrier-free plazas[^17] |
| [ONDC](#i27-public-digital-infrastructure-agritech-companies~ondc) | Non-profit open network | About nine million transactions a month, Jun 2026[^3] | Any app can reach any seller | Retail orders fell after incentives were cut[^18] |
| [GeM](#i27-public-digital-infrastructure-agritech-companies~gem-government-e-marketplace) | Government marketplace, seller fee | ₹5.03 lakh crore of orders in FY26, down 7.4%[^19] | The state is the buyer | Fees keep being cut |
| [DeHaat](#i27-public-digital-infrastructure-agritech-companies~dehaat) | Farm inputs and produce trading through village centres | ₹3,010 crore revenue, FY25[^2] | The farmer relationship | Operating loss of about ₹207 crore in FY25[^20] |
| [AgroStar](#i27-public-digital-infrastructure-agritech-companies~agrostar) | Farm inputs with advice, app and outlets | ₹853 crore revenue, FY25[^12] | Advice that leads to a sale; higher input margin | Lost ₹143.5 crore that year; transport costs are high[^12] |
| [Ninjacart](#i27-public-digital-infrastructure-agritech-companies~ninjacart) | Fresh produce from farm to business buyers | ₹1,634 crore revenue, FY25[^21] | Speed and fulfilment for fresh produce | Lost ₹256 crore that year[^21] |

Full breakdowns: [Aadhaar](#i27-public-digital-infrastructure-agritech-companies~aadhaar), [DigiLocker](#i27-public-digital-infrastructure-agritech-companies~digilocker), [CoWIN](#i27-public-digital-infrastructure-agritech-companies~cowin), [ABDM and ABHA](#i27-public-digital-infrastructure-agritech-companies~abdm-and-abha), [ONDC](#i27-public-digital-infrastructure-agritech-companies~ondc), [FASTag](#i27-public-digital-infrastructure-agritech-companies~fastag), [DigiYatra](#i27-public-digital-infrastructure-agritech-companies~digiyatra), [GeM](#i27-public-digital-infrastructure-agritech-companies~gem-government-e-marketplace), [DeHaat](#i27-public-digital-infrastructure-agritech-companies~dehaat), [AgroStar](#i27-public-digital-infrastructure-agritech-companies~agrostar), [Ninjacart](#i27-public-digital-infrastructure-agritech-companies~ninjacart), [WayCool](#i27-public-digital-infrastructure-agritech-companies~waycool) and [Agritech short cards](#i27-public-digital-infrastructure-agritech-companies~agritech-short-cards). [Short cards](#i27-public-digital-infrastructure-agritech-companies~short-cards-identity-health-and-finance-rails) for 4 more.

The [companies page](#i27-public-digital-infrastructure-agritech-companies) has all of these in one place. DeHaat's revenue for FY26 (the year to March 2026) was reported at ₹2,715 crore, down about 10%.[^22]

## What PMs here worry about

- **Trust.** In June 2023, reports of a data leak from CoWIN (the Covid vaccine booking system) spread fast. The health ministry called the reports of a breach baseless and asked CERT-In (the national cyber security agency) to investigate.[^23]
- **Capacity and failure.** Aadhaar handled about 10 crore identity checks a day in September 2026 and was planning for 25 to 30 crore.[^24] At that volume, some PM is dealing with failed checks every day.
- **The state changes the price.** GeM cut its fee from 0.50% to 0.30%.[^10] When the toll interchange fee was cut in 2022, banks said it would reduce their NETC income by 31%.[^7]
- **Sign-ups without use.** ABHA (the national health ID) had over 93 crore accounts and 104 crore linked records on 6 July 2026, which is about 1.1 records each.[^25]
- **Working capital.** This is the cash tied up between paying for stock and getting paid. In FY25 DeHaat held ₹78 crore of cash against ₹1,149 crore of current assets, and its sales follow crop seasons.[^2]
- **Who gets left out.** Women were 26% of registered farmers and tenant farmers barely appeared, so a loan product built only on the farmer ID would miss many of them.[^26]

## Metrics that matter

I'd set the north star, the one number that shows users getting value, as **successful repeat use by the people the rail was built for**, such as people who complete a payment or an identity check and come back. For a farm platform, pair repeat input purchases per season with margin per farmer.

```diagram
type: tree
title: Driver tree for a public rail and a farm platform
tree: |
  Successful repeat use by the intended user
    Reach
      Registered users
      Active users in a month
    Success
      First-attempt check or payment success
      Time to complete
    Depth
      Transactions per active user
      Repeat input purchase per season (farm platform)
    Trust
      Complaints and disputes
      Consent withdrawals
    Money (farm platform)
      Input and output margin after logistics
      Credit repaid at harvest
      Working-capital days
```

ABHA is a good one to practise on. If IDs keep rising while repeat use stays flat, the rail already has the reach. I'd look at depth (records per ID), then at whether linking and opening a record works at the clinic, before spending on more sign-ups.

Guard against failed checks, double charges and e-notices, complaints, data incidents and, for farm platforms, overdue credit. I'd treat registrations and downloads as vanity counts unless they turn into repeat use.

## Questions you will get

All of these come from interviews candidates reported or prep book write-ups, except the last, which is from a handbook's practice list. For the full list, with sources and a way into each, go to the [questions page](#i27-public-digital-infrastructure-agritech-questions).

1. **"Design a KYC product that uses no facial biometrics."** Reported at Airtel, Product Manager, round 1.[^27] Think about who fingerprints and faces fail. Then find which existing document or check covers them, and what new fraud risk it opens.
2. **"Launch a KYC product in a new market (Malaysia was named), and improve Airtel's own KYC."** Reported at Airtel, Product Manager, round 2.[^27] Read the new market's rules and verifiers before copying India's. For Airtel's own flow, find the step where people drop off.
3. **"Define metrics for KYC success. Is an API or an SDK the better way to ship it?"** Reported at Airtel, Product Manager, round 3.[^27] An API is a connection a partner builds on; an SDK is a ready-made code kit. I'd set the funnel first, then decide by what each partner can build and control.
4. **"Aim for a KYC under two minutes for a payments app, using India's public rails."** A worked example in the IIM Ahmedabad prep book, company not named.[^28] Pick one user and list every step with its time. Then go after the slowest.
5. **"BHIM Pay has a stagnant market share. How does it expand?"** Reported at BCGX, Product Associate, round 1.[^29] BHIM is the payment app tied to the rail owner. Ask whether share means users or value, then why each segment picks another app.
6. **"Estimate a toll plaza's revenue."** Reported at Media.net, APM, round 1.[^30] Multiply vehicles a day by the toll for each type, then adjust for annual pass holders.
7. **"How would you remove the need for patients to carry files between hospitals?"** Reported at Providence, round 2.[^31] Follow one patient, find where each record is created, and link it there with consent.
8. **"Agri-tech supply chain questions."** Reported at Absolute, Senior Product Manager, round 2, without the exact prompt.[^32] I'd map the path from farm to buyer, and mark where produce is wasted and cash gets stuck.
9. **"What are the money problems in rural and urban India, first for farmers and then wider? Design a finance app."** Reported in an interview write-up in the FMS casebook.[^33] Choose one user and one season, then track money in, money out and who they trust.
10. **"Paytm UPI payment completion fell 10% over three days, mostly for one bank's customers."** Check the measurement, then split by bank, app version and failure code. One bank's customers failing points to the bank's side first.[^34]

## Go deeper

- [Industry primer](#i27-public-digital-infrastructure-agritech-primer): each rail and farm model in full, market figures, the rules, the last 24 months, India against global, model profit and loss statements and unit economics.
- [Companies](#i27-public-digital-infrastructure-agritech-companies): a players table, product breakdowns and short cards.
- [Questions and drills](#i27-public-digital-infrastructure-agritech-questions): the full question list with sources, a way into each, and timed drills.
- [Voices and operators](#i27-public-digital-infrastructure-agritech-voices): what founders and builders have said in public, with links.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 26 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 26 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [uidai.gov.in](https://uidai.gov.in/images/Circular_15_of_2025_08122025revised_Pricing_wef_Nov_2025.pdf)
[^2]: [entrackr.com](https://entrackr.com/fintrackr/dehaat-cuts-losses-by-15-to-rs-207-cr-in-fy25-10504383)
[^3]: [cross-border-magazine.com](https://cross-border-magazine.com/ondc-500-million-transactions-india/)
[^4]: [india.entrepreneur.com](https://india.entrepreneur.com/business-news/upi-hits-record-25-47-bn-transactions-in-october-daily-value-crosses-inr-1-l-cr)
[^5]: [businesstoday.in](https://businesstoday.in/india/story/fastag-annual-pass-crosses-1-crore-mark-over-1150-toll-plazas-covered-558389-2026-09-28)
[^6]: [inc42.com](https://inc42.com/buzz/dpdp-act-implementation-meity-opens-consent-manager-registration-portal/)
[^7]: [constructionworld.in](https://constructionworld.in/transport-infrastructure/highways-and-roads-infrastructure/banks-appeal-against-lowering-of-fees-to-run-fastag-services/35830)
[^8]: [nhai.gov.in](https://nhai.gov.in/nhai/sites/default/files/2026-03/NHAI_Press_Release-EN_15-03-2026.pdf)
[^9]: [angelone.in](https://angelone.in/news/economy/fastag-annual-passes-nhai-to-reimburse-toll-operators-for-revenue-shortfall)
[^10]: [tribuneindia.com](https://tribuneindia.com/news/business/gem-completes-10-years-crosses-rs-20-lakh-crore-in-cumulative-gmv/)
[^11]: [business-standard.com](https://business-standard.com/companies/news/ondc-ecommerce-failure-struggles-india-125050501101_1.html)
[^12]: [entrackr.com](https://entrackr.com/fintrackr/agrostar-crosses-rs-850-cr-revenue-in-fy25-cuts-losses-11171664)
[^13]: [uidai.gov.in](https://uidai.gov.in/images/Aadhaar_is_the_worlds_largest_biometric_identity_system_with_approximately_134_crore_live_Aadhaar_holders.pdf)
[^14]: [freepressjournal.in](https://freepressjournal.in/business/digilocker-crosses-7243-crore-users-umang-records-1166-crore-registrations-govt-informs-rajya-sabha)
[^15]: [gktoday.in](https://gktoday.in/digilocker-crosses-72-crore-users-umang-reaches-11-crore)
[^16]: [businesstoday.in](https://businesstoday.in/india/story/indias-toll-revolution-6-23-crore-fastag-users-77-lakh-annual-passes-and-no-stop-tolling-push-546431-2026-07-31)
[^17]: [autocarpro.in](https://autocarpro.in/news/barrier-free-tolling-gathers-pace-6-plazas-process-11-cr-vehicles-in-first-3-months-134152)
[^18]: [outlookbusiness.com](https://outlookbusiness.com/news/ondc-appoints-vibhor-jain-as-acting-ceo-following-thampy-koshys-exit)
[^19]: [zeebiz.com](https://zeebiz.com/economy-infra/news-major-changes-likely-in-government-e-marketplace-portal-500000-crore-gmv-recorded-in-fy26-10-things-to-know-393212)
[^20]: [inc42.com](https://inc42.com/features/inside-dehaats-inr-3000-cr-scale-and-its-long-road-to-profitability)
[^21]: [freepressjournal.in](https://freepressjournal.in/business/ninjacart-battles-256-crore-loss-eyes-2026-27-profit-breakthrough)
[^22]: [lapaasvoice.com](https://lapaasvoice.com/dehaat-reports-%E2%82%B92715-crore-revenue-in-fy26-as-agritech-startup-focuses-on-sustainable-growth/)
[^23]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=1931691)
[^24]: [newsonair.gov.in](https://newsonair.gov.in/uidai-launches-new-software-to-simplify-aadhaar-authentication/)
[^25]: [newsonair.gov.in](https://newsonair.gov.in/over-104-crore-health-records-linked-to-over-93-crore-abha-accounts-says-govt/)
[^26]: [egov.eletsonline.com](https://egov.eletsonline.com/2026/10/farmer-id-11-crore-agristack-digital-agriculture-mission-target-ahead-of-schedule/)
[^27]: ISB BTC Handbook 2026, p.125
[^28]: IIMA ProdMan PrepBook 2025-26, p.136
[^29]: ISB BTC Handbook 2026, p.71
[^30]: ISB BTC Handbook 2026, p.135
[^31]: ISB BTC Handbook 2026, p.172
[^32]: ISB BTC Handbook 2026, p.147
[^33]: FMS ProdSoc Product Casebook 2025-26, p.163
[^34]: ISB BTC Handbook 2026, p.183
