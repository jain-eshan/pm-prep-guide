---
id: i27-public-digital-infrastructure-agritech-companies
title: "Public digital infrastructure and agritech: companies"
section: industries
order: 28
minutes: 54
level: reference
status: researched-unchecked
as_of: 2026-11-26
summary: "The companies research behind the Public digital infrastructure and agritech brief."
group: industries
industry: i27-public-digital-infrastructure-agritech
prereqs: [i27-public-digital-infrastructure-agritech]
related: [i27-public-digital-infrastructure-agritech-primer, i27-public-digital-infrastructure-agritech-questions, i27-public-digital-infrastructure-agritech-voices]
tags: [industry-playbook, govtech-public-rails-and-agritech]
---

# Public digital infrastructure and agritech: companies

Part of the [Public digital infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Players at a glance {ref}

**Fifteen players sit in three groups (eight public rails, three open-commerce and procurement rails, four agritech companies).** The sharpest recent facts: Aadhaar face authentication grew about 135 percent in a year, the FASTag annual pass crossed 1 crore in 13 months, ONDC logged 218 million transactions in FY26 but only about 9 million in June 2026, GeM GMV fell 7.4 percent in FY26, and DeHaat revenue fell about 9.8 percent in FY26.

### Public rails

| Player | Position | Model | Edge | Weakness | Latest move |
|-|-|-|-|-|-|
| Aadhaar (UIDAI) | The identity rail under KYC for Razorpay, PhonePe, Paytm and Navi (assumption on each) | State registry, fee per check | 134 crore live holders[^1] | Biometric failure, privacy limits | 9 Sep 2026 face auth SDK; eKYC fee Rs 3.60 from 1 Nov 2025[^2] |
| Account Aggregator (Sahamati) | Consent-based data sharing for lenders such as Navi | Licensed AAs on a common standard | 197 crore consents raised[^3] | Only about 25 percent of consents fulfilled (calculated) | June 2026 edition: 17 AAs, 1,076 data users |
| UPI | Payment layer for toll, ONDC and DBT | NPCI rail, the [payments and UPI](#i01-payments-upi) brief | The [payments and UPI](#i01-payments-upi) brief holds figures | The [payments and UPI](#i01-payments-upi) brief | Link to the [payments and UPI](#i01-payments-upi) brief |
| DigiLocker and UMANG | Document wallet and service app | Government platform | 72.43 crore users[^4] | About 1 access per user | 12 Aug 2026 Rajya Sabha reply |
| FASTag and annual pass (NHAI, IHMCL) | Highway toll rail | Prepaid tag; pass Rs 3,075 | 1 crore passes[^5] | Revenue risk to road operators | 28 Sep 2026: over 1 crore passes; KYV dropped 1 Feb 2026 |
| DigiYatra | Face boarding at airports | Foundation with airport operators | 10 crore journeys[^6] | Consent and data-storage doubts | 30 May 2026: 27 more airports by 2027 |
| ABDM (ABHA, CoWIN) | Health ID and records | NHA platform | 93 crore ABHA[^7] | About 1.1 records per ID (calculated) | 6 Jul 2026 figures |
| Jan Dhan, Aarogya Setu, Samagra | Short cards | Not opened | Not opened | Not opened <span class="badge unconfirmed">Unconfirmed</span> | Not opened |

### Open commerce and procurement

| Player | Position | Model | Edge | Weakness | Latest move |
|-|-|-|-|-|-|
| ONDC | Open commerce network that Flipkart, Swiggy, Zomato and Paytm are measured against | Non-profit protocol; seller and buyer apps | 218 million FY26 transactions[^8] | About 9 million a month in June 2026[^9] | Jul 2026: 500 million cumulative; DigiDukaan Mar 2026 |
| GeM | Government marketplace | Seller transaction fee | Rs 5.03 lakh crore FY26; 68 percent of orders to MSEs[^10] | GMV down 7.4 percent | Fee cut effective 9 Aug (year to confirm)[^11] |
| e-NAM | Online mandi trading | Central scheme with state mandis | 1,656 mandis[^12] | About Rs 48,000 crore a year (calculated) | Apr 2026: 10-year milestone |

### Agritech

| Player | Position | Model | Edge | Weakness | Latest move |
|-|-|-|-|-|-|
| Ninjacart | Fresh-produce fulfilment, now to quick commerce | B2B supply chain | Core fulfilment grew over 100 percent (company claim)[^13] | FY25 loss Rs 256 crore | Dec 2025: FY25 results; profit target FY27 |
| DeHaat | Input plus output marketplace | Hub-and-spoke | FY26 revenue Rs 2,715 crore[^14] | Revenue down about 9.8 percent; FY25 profit came from a non-cash gain | Nov 2026 coverage of FY26 numbers |
| AgroStar | Input e-commerce with advice | Product sales 97 percent | FY25 revenue Rs 853 crore[^15] | EBITDA margin minus 7.15 percent | Mar 2026 FY25 report; $30 million raise |
| WayCool | Fresh produce and staples | B2B supply chain | About $307 million raised[^16] | No current figures opened <span class="badge unconfirmed">Unconfirmed</span> | Not opened |

## Product breakdowns

### Aadhaar

**Aadhaar ran about 244 crore authentications in October 2026, 74.62 crore of them eKYC and 30.48 crore face checks, so the live product questions are who pays per check, who fails at the edge, and how to verify without anyone holding the number.**

**Thesis.** Aadhaar is the identity rail: a 12-digit number tied to biometrics that lets a bank, telco or government scheme confirm a person in seconds. UIDAI reported about 134 crore live Aadhaar holders and more than 17,000 crore authentications in total, with over 3,100 DBT schemes using it, in answers given to Parliament in March 2026[^17]. The growth now comes from face authentication and eKYC, not from new enrolments.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Live Aadhaar holders | about 134 crore | 18 Mar 2026 |[^18] |
| Cumulative authentications | more than 17,000 crore | 27 Mar 2026 |[^17] |
| Monthly authentications | 231 crore (+8.47% on Nov 2024) | Nov 2025 |[^19] |
| Monthly authentications | about 244 crore (channel sum, unit unlabelled on the dashboard) | Oct 2026 |[^20] |
| Face authentication | 28.29 crore in Nov 2025 against 12.04 crore a year earlier | Nov 2025 |[^19] |
| Face authentication | 30.48 crore, 12.5% of the channel sum; over 500 crore since 2021 | Oct and Sep 2026 |[^20][^21] |
| eKYC | 47.19 crore in Nov 2025; 74.62 crore in Oct 2026 | Nov 2025, Oct 2026 |[^19][^20] |
| eKYC agencies (KUAs) | 418 KUAs and 31 KSAs | dashboard, 2026 |[^22] |
| Face auth entities | nearly 200 | 9 Sep 2026 |[^21] |

The two October 2026 figures come from a MediaNama read of the UIDAI dashboard, which says the total is 24.1% above October 2025. PIB gave 219.51 crore for October 2025, which implies about 11% (calculated), so treat the growth rate as unsettled <span class="badge unconfirmed">Unconfirmed</span>.

**How it makes money.** The state funds the core and requesters pay per use. From 1 Nov 2025 a successful eKYC costs Rs 3.60 (up from Rs 3.40), a failed one Rs 0.60 and a yes/no match Rs 0.60, revised every 24 months by CPI[^23]. If every October eKYC paid Rs 3.60, the ceiling is about Rs 269 crore a month (calculated); real revenue is lower because telecom rates and government use differ (assumption). An Aug 2025 amendment also lets UIDAI charge for status checks on deactivated numbers[^24].

**Users and jobs.** A resident wants to prove who they are without paper. A bank, NBFC or telco wants low-cost KYC it can defend to the regulator. A ministry wants to pay the right person in a DBT scheme. A hotel or employer wants a quick check without photocopying a card.

**Core loop and flows.**

```diagram
type: flow
title: Path of an Aadhaar eKYC at a fintech app
steps:
  - Consent | The user agrees to share identity data with the app.
  - Request | The app, as a KUA, sends the Aadhaar number or a virtual ID to UIDAI.
  - Factor | The user gives an OTP, a fingerprint or a face scan.
  - Match | UIDAI checks the factor against its record and returns name, photo and address.
  - Account | The app opens the account and stores the response under RBI rules.
  - Fee | UIDAI bills the app for the successful check.
```

**Moat.** Real: every Aadhaar-linked bank account, SIM and scheme is already tied to the number, so no rival can match the coverage[^17]. Real: a legal basis and a regulator that accepts it for KYC. Weak: biometrics fail for worn fingerprints and bad networks, and private actors now prefer DigiLocker or offline verification to avoid holding the number.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 10 Aug 2025: face authentication hit 200 crore transactions, double the 100 crore of Jan 2025[^25].
- 1 Nov 2025: eKYC fee raised to Rs 3.60[^23]. Touches Navi, PhonePe, Paytm and Razorpay KYC cost.
- 7 Dec 2025: UIDAI approved mandatory registration for entities that verify Aadhaar offline, such as hotels; not yet notified at the time[^26].
- Jan 2026: a new Aadhaar app with offline QR verification replaced mAadhaar <span class="badge unconfirmed">Unconfirmed</span>; downloads passed 4 crore by July 2026[^27].
- 9 Sep 2026: face authentication SDK and sandbox launched at Global Fintech Fest, removing the separate FaceRD app[^21].
:::

**Where it leaks.** Face and eKYC volume is rising while the downside lands on the weakest users. The UIDAI answer to Parliament lists biometric or demographic mismatch as causes of failure but gives no failure rate[^17], so nobody outside can size who is turned away. AePS, which runs on fingerprints, still did 10.09 crore financial transactions in October 2026, 98.2% of them cash withdrawals[^20], which is where cloned fingerprints and agent fraud hurt. Photocopied cards in hotels and shops remain the common privacy leak.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Offline QR verification that never calls the server. Face authentication inside every bank app through the SDK. Whether the DPDP Rules phase-in changes how KUAs store Aadhaar data. The 2027 fee review is not due until late 2027 (calculated from the 24-month rule).
:::

**Metric tree.** North star: successful authentications per month that end a real service (account opened, benefit paid). Inputs: success rate by factor, face share of total, KUA count, offline-verification share. Guardrails: false rejection of genuine users, fraud complaints per crore transactions, share of KUAs storing the number.

**Interview hooks.**
1. Design a KYC product that uses no facial biometrics (reported, BTC Handbook 2026 p.125[^28])[^28]. Leak: fingerprints fail for manual workers. Idea: OTP to the linked phone plus DigiLocker documents plus a one-time bank penny-drop. Metric: completion rate and fraud per 10,000 accounts. Risk: SIM swap.
2. Leak: hotels photocopy cards. Idea: a scan-the-QR check-in that shows only name, age band and photo. Metric: share of checks without a stored copy. Risk: small hotels lack smartphones.
3. Leak: failed biometrics are invisible. Idea: a public per-factor failure dashboard and a fallback to face for the elderly. Metric: first-attempt success by factor. Risk: face fails on poor lighting.
4. Strategy: should private fintechs keep using Aadhaar eKYC at Rs 3.60 or move to DigiLocker and offline XML? Stance: keep eKYC where speed matters, since the fee is small against a Rs 100 or more cost per acquired account (assumption), but build DigiLocker as the default for lower risk. Reverse if the 2027 fee review jumps.

### DigiLocker

**DigiLocker had 72.43 crore registered users at 31 Jul 2026, so the product is now a document rail that banks and employers use to skip uploads, and its weak spot is how much of it is used again after the first sign-up.**

**Thesis.** DigiLocker is the government's document wallet: issuers push signed documents (Aadhaar, PAN, driving licence, marksheet) into a user's account, and a requester pulls them with consent. It launched on 1 Jul 2015 and gained legal footing under Rule 9A of the 2016 IT rules, which treats documents fetched from the issuer as originals; self-uploaded scans are not[^29].

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Registered users | 72.43 crore | 31 Jul 2026 |[^30] |
| Registered users | 71.66 crore; +17.90 crore in the last year | 29 Jul 2026 |[^31] |
| Documents issued | 936.03 crore; +26.74 crore in the last year | 29 Jul 2026 |[^31] |
| Issuers onboarded | 2,822 | 29 Jul 2026 |[^31] |
| Document types and services | 5,437 (661 Central, 4,776 State) | 31 Jul 2026 |[^30] |
| Document access transactions | about 72.86 crore over three years | 31 Jul 2026 |[^30] |
| Earlier reading | more than 990 crore documents, 57 crore users | Aug 2025 |[^29] |

The sources disagree: 990 crore documents in Aug 2025 against 936 crore in Jul 2026. Likely different counting rules; use the 2026 PIB figure and say so <span class="badge unconfirmed">Unconfirmed</span>. Access transactions of 72.86 crore against 936 crore documents issued is about 8% (calculated), the cleanest sign that documents are issued far more than they are used.

**How it makes money.** It does not earn from users. The state funds it; the NeGD case study does not say how[^29]. Requesters such as banks reach it through API partners, and the partner charges per verification (for example Cashfree and Didit sell DigiLocker verification) <span class="badge unconfirmed">Unconfirmed</span>. Whether NeGD charges requesters directly is not confirmed <span class="badge unconfirmed">Unconfirmed</span>. Issuers bear the cost of pushing documents.

**Users and jobs.** A citizen wants a licence or marksheet without carrying paper. A bank or NBFC wants a verified address and ID without a branch visit. An employer or university wants to verify a degree. A state wants fewer certificate queues.

**Core loop and flows.**

```diagram
type: flow
title: Path of a document from issuer to requester
steps:
  - Issue | A department such as CBSE or a transport office pushes a signed document to the user's account.
  - Sign in | The user logs in with a mobile number and Aadhaar OTP.
  - Share | An app such as a bank asks for a document and the user consents.
  - Fetch | DigiLocker pulls the document straight from the issuer record.
  - Verify | The requester accepts it without a physical check.
  - Reuse | The same document serves the next requester.
```

**Moat.** Real: legal parity with paper and 2,822 issuers that would have to be re-signed by any rival[^31]. Real: RBI and SEBI accept it for KYC[^29]. Weak: no fee income, no control over issuer data quality, and wallets from banks or the Aadhaar app can sit in front of it.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 29 Jul 2026: PIB reported 71.66 crore users and 2,822 issuers[^31].
- 13 Aug 2026: 72.43 crore users at 31 Jul, with 4,776 State document types[^30].
- 2025: about 15.2 crore academic documents issued; DigiLocker is the academic depository[^29].
- Touches Navi, PhonePe, Paytm and Razorpay onboarding; also lenders such as Flipkart Pay Later partners (assumption).
:::

**Where it leaks.** Issuance is not use. Frontline staff sometimes reject valid DigiLocker documents, rural repeat use is low, and verifiers use granular consent unevenly, per the NeGD case study[^29]. Formats differ across issuers (PDF, XML, HTML), so a bank still needs fallbacks. A user whose issuer has not onboarded gets no document, and self-uploaded scans carry no legal weight.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Issuers sending documents automatically at the moment of issue. Banks defaulting to DigiLocker over uploads. The Aadhaar app absorbing document sharing. Consent logs tied to the DPDP Rules.
:::

**Metric tree.** North star: verified document pulls per month that finish a requester's task. Inputs: issuers live, documents per user, requester count, pull-to-issue ratio. Guardrails: consent-denial rate, rejected-by-staff complaints, issuer API uptime.

**Interview hooks.**
1. Eliminate the need for patients to carry files between hospitals (reported, BTC Handbook 2026 p.172[^32])[^32]. Leak: issued documents sit unused. Idea: push every lab and discharge report into DigiLocker and ABHA together. Metric: share of repeat visits where no paper is shown. Risk: hospitals lack digital records.
2. Leak: staff reject valid documents. Idea: a one-line verified badge and a QR check page for frontline staff. Metric: rejection rate. Risk: low-network sites.
3. Leak: pull-to-issue is about 8% (calculated). Idea: ask-once onboarding that fetches ID, address and income documents in one consent. Metric: documents reused per user per year. Risk: consent fatigue.
4. Strategy: should DigiLocker charge requesters? Stance: charge a small per-pull fee to large private requesters, free for citizens and government, since reliability needs funding. Skip it if adoption stalls.

### CoWIN

**CoWIN booked a vaccine slot, a certificate and a stock dashboard for more than 95 crore registrants, then had a data-leak scare in June 2023, and its lasting product is the immunisation record now moving to U-WIN.**

**Thesis.** CoWIN was the cloud platform for India's Covid vaccination drive: registration, slot booking, vaccinator logins, stock and a QR-verified certificate. UNDP says it recorded over 1.6 billion doses across 20.5 million sessions at over 470,000 centres, 73% in rural areas[^33]. A 2026 explainer puts doses at over 220 crore[^34]; the two figures disagree and both are shown <span class="badge unconfirmed">Unconfirmed</span>.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Registered | over 950 million | UNDP page, 2026 |[^33] |
| Doses | over 1.6 billion (UNDP); over 220 crore (explainer) | 2026 |[^33][^34] |
| Sessions and centres | 20.5 million sessions, over 470,000 centres | 2026 |[^33] |
| Frontline staff trained | over 1.2 million | 2026 |[^33] |
| Project contributions | $83.47M over the UNDP project, peak $14.05M in 2021 | to 2026 |[^33] |
| Successor U-WIN | over 15.8 crore registered beneficiaries | early 2026 |[^34] |

**How it makes money.** It did not. It was free to citizens and funded by the health ministry, GAVI, UNDP and several state governments[^33]. The value was operational: stock visibility, wastage tracking and fraud-proof certificates. Private hospitals earned from paid doses; the platform earned nothing per use.

**Users and jobs.** A citizen wants a slot and a certificate that travel and employers accept. A vaccinator wants a clean list and an easy record. A district officer wants live stock and coverage.

**Core loop and flows.**

```diagram
type: flow
title: Path of a CoWIN vaccination
steps:
  - Register | A citizen registers online or at a centre with an ID and mobile OTP.
  - Book | The citizen picks a session and slot.
  - Vaccinate | A logged-in vaccinator checks the record and gives the dose.
  - Record | The dose is entered and stock is deducted.
  - Certificate | A QR-verified certificate is issued, and sent to DigiLocker.
```

**Moat.** Real: the registry of about 95 crore people and the QR certificate that foreign borders accepted[^33]. Weak: it was a campaign tool, so use fell when the campaign ended; its value now depends on U-WIN and ABHA taking over.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 12 Jun 2023: the health ministry called reports of a Telegram bot that served CoWIN records by mobile or Aadhaar number baseless, and asked CERT-In to review; CERT-In's first report said the bot's database did not directly access CoWIN APIs[^35].
- Late 2024 to 2025: U-WIN launched for routine immunisation of pregnant women and children aged 0 to 6, replacing paper mother-child cards[^34].
- 2026: UNDP lists CoWIN offered to countries including Bangladesh, Indonesia, Vietnam and Guyana[^33].
:::

**Where it leaks.** The 2023 episode is the trust failure to know. The ministry said the platform needs OTP and keeps only year of birth for adults, yet it also admitted one API shared with third parties such as ICMR accepted a mobile or Aadhaar number, limited to whitelisted apps[^35]. No count of affected people was given there. The lesson for a PM: a public rail's weakest point is the third-party API, and a flat denial costs more trust than a clear review. Digitally excluded citizens also depended on assisted channels.

::: depth title="Bets to watch (optional)"
**Bets to watch.** U-WIN adoption among states. Linking vaccine records to ABHA. Exporting the platform as a global good. A DPDP-compliant API audit.
:::

**Metric tree.** North star: doses recorded per session with a valid certificate. Inputs: registrations, slot fill rate, vaccinator logins, stock-out days. Guardrails: duplicate records, unauthorised data access attempts, certificate error rate.

**Interview hooks.**
1. A government app has a data scare; design the response. Leak: the 2023 denial. Idea: a user-visible access log showing who looked up your record. Metric: share of users opening the log. Risk: log fatigue.
2. Leak: campaign tools fade. Idea: turn the immunisation record into a lifetime child-health timeline with SMS due alerts. Metric: on-time second-dose rate. Risk: SMS fatigue.
3. Leak: assisted channels carried excluded users. Idea: a vaccinator-side voice entry in local languages. Metric: records entered per hour. Risk: noisy sites.
4. Strategy: should India sell or give CoWIN abroad? Stance: give it as a free public good with paid integration support, since goodwill and standards matter more than licence fees. Stop if the 2023 trust issue repeats.

### ABDM and ABHA

Public-rail view. The full view is in the [healthcare](#i19-healthcare-pharma) brief.

**ABDM issued 93.95 crore ABHA numbers by July 2026 but linked only about 105 crore health records to them, roughly one record per account, so the rail has coverage but little use; the full healthcare view sits in the [healthcare](#i19-healthcare-pharma) brief.**

**Thesis.** The Ayushman Bharat Digital Mission gives each person a 14-digit ABHA number, each clinic a registry entry, and a consent layer so records move between providers. It is the health rail beside Aadhaar and UPI. The Cabinet approved a Rs 1,600 crore five-year outlay in 2021 <span class="badge unconfirmed">Unconfirmed</span>; ABDM launched in September 2021[^36].

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| ABHA numbers | more than 93.95 crore | 13 Jul 2026 |[^37] |
| Health records linked | over 105 crore (104 crore on 6 Jul) | 13 Jul 2026 |[^37][^36] |
| Facilities registered | more than 5.33 lakh; 2.72 lakh use ABDM-enabled software | 13 Jul 2026 |[^37] |
| Professionals onboarded | nearly 9.85 lakh | 13 Jul 2026 |[^37] |
| Scan and Register tokens | 23.21 crore (PIB); nearly 24 crore (Organiser) | 18 Jun, 13 Jul 2026 |[^36][^37] |
| Incentives paid (DHIS) | hospitals Rs 107+ crore; solution companies Rs 26+ crore; labs and pharmacies Rs 2.95 crore | 18 Jun 2026 |[^36] |
| Records per ABHA | about 1.1 (calculated) | Jul 2026 |[^37] |
| Facilities using ABDM software | about 51% of registered (calculated) | Jul 2026 |[^37] |

**How it makes money.** It is state funded and pays others to join. The Digital Health Incentive Scheme pays hospitals, labs and software vendors for each ABDM-linked transaction; the three groups above had been paid over Rs 136 crore combined by 18 Jun 2026 (calculated)[^36]. Users pay nothing. Private health apps earn from their own services on the rail.

**Users and jobs.** A patient wants one record that follows them. A hospital wants less registration time: Scan and Share cut waits from about an hour to 2 to 5 minutes in an IIHMR study cited by PIB[^36]. A health app, insurer or lab wants consented data.

**Core loop and flows.**

```diagram
type: flow
title: Path of a patient record on ABDM
steps:
  - Create | The patient makes an ABHA number with Aadhaar OTP or a mobile number.
  - Register | The patient scans a hospital QR and the hospital gets a token.
  - Treat | The doctor writes the visit into ABDM-enabled software.
  - Link | The hospital links the record to the ABHA number.
  - Consent | The patient approves another provider to view it through a consent manager.
  - Reuse | A second hospital or the Aarogya Setu 2.0 app shows the history.
```

**Moat.** Real: a number that 93.95 crore people hold and a public consent layer that private apps cannot replicate alone. Weak: the value to a clinic is mostly the incentive, so use may stop when payments do (assumption). Healthcare wallets from insurers, 1mg or Tata Health can hold the same data without ABDM.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- Feb 2026: the SAHI and BODH tools launched at the India AI Impact Summit[^36].
- 22 and 30 May 2026: milestones of over 100 crore records linked and 90 crore ABHA numbers, per All India Radio reports <span class="badge unconfirmed">Unconfirmed</span>.
- 29 Jun to 1 Jul 2026: Aarogya Setu 2.0 relaunched as the ABDM personal health record app; sources give 29 Jun and 1 Jul[^36][^38].
- Jul 2026: the Mission Steering Group shifted focus to adoption, AI analytics and state coordination[^37].
:::

**Where it leaks.** Numbers are created faster than records. 93.95 crore ABHA against 105 crore records is about 1.1 each (calculated), and registration drives may create numbers without a need (assumption). One pharmacy took about two hours to register[^36]. No consent-manager adoption count has been published in the sources checked <span class="badge unconfirmed">Unconfirmed</span>. Patients without smartphones depend on the clinic to create and consent for them, which weakens the consent.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Whether DHIS payments end and use survives. Aarogya Setu 2.0 user numbers. Insurer claims on ABDM. Alignment with the DPDP consent-manager rules, which start after the 12 to 18 month phase-in from Nov 2025[^39].
:::

**Metric tree.** North star: consented record fetches per month that a clinician actually opens. Inputs: ABHA created, records linked per ABHA, facilities live, consents granted. Guardrails: unauthorised access complaints, consent revocation rate, records with wrong patient match.

**Interview hooks.**
1. How would you remove the need for patients to carry files between hospitals (reported, BTC Handbook 2026 p.172[^32])[^32]? Leak: 1.1 records per ABHA. Idea: auto-link every lab report at source. Metric: share of reports linked. Risk: lab software gaps.
2. Leak: the incentive drives use. Idea: shift the incentive to records that a second provider opens. Metric: cross-provider opens per record. Risk: gaming.
3. Leak: weak consent for people without phones. Idea: a family or ASHA proxy consent with a later patient confirm. Metric: revocation rate. Risk: misuse.
4. Strategy: should private apps build on ABDM or run their own record store? Stance: build on ABDM for portability and keep a cache for speed, since patients will switch providers. Reconsider if consent latency stays high.

### ONDC

**ONDC passed 500 million cumulative transactions in July 2026, but it still earns almost nothing itself and its best traction is in rides and logistics, not the shopping it was built for, so the product question is who pays to keep an open network alive once subsidies end.**

**Thesis.** ONDC is a government-backed protocol, not an app: any buyer app can reach any seller app, so a seller lists once and sells everywhere. The bet is that open rails cut the 25 to 30% marketplace commission to 8 to 10%[^40]. The test in 2026 is whether volume holds without incentives.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Cumulative transactions | 500M | Jul 2026 |[^9] |
| Transactions in the year | 218M | FY26 |[^8] |
| Monthly transactions | about 9M a month | Jun 2026 |[^9] |
| Sellers; retail merchants | about 500,000; 200,000+ | Jun and Jul 2026 |[^9] |
| Retail orders, peak to trough | 6.54M (Oct 2024) to 4.34M (Apr 2025) | Apr 2025 |[^41] |
| Revenue and net loss | Rs 33.41 crore; loss Rs 147.13 crore | FY25 |[^40] |
| Public transport journeys | 370,000+ a day | Jun 2026 |[^9] |
| MSME TEAM support approved | Rs 277 crore (Rs 2.77 billion), FY25 to FY27 | Jul 2026 |[^9] |

The two volume rows disagree: 218M in FY26 is about 18M a month (calculated), against about 9M a month in June 2026. The second may count a narrower set of orders <span class="badge unconfirmed">Unconfirmed</span>.

**How it makes money.** The network is funded by government and founding shareholders, and per-participant incentives fell from Rs 3 crore at the July 2024 peak to Rs 30 lakh in December 2024[^42]. Infrastructure fees planned for December 2024 were postponed with no date, and fees are being introduced only in financial services[^40]. Per use, the seller pays the buyer app a commission; ONDC takes little.

**Users and jobs.** A kirana owner wants online demand without a 30% cut. A buyer app wants supply without owning sellers. A driver wants a fixed daily fee instead of a commission.

**Core loop and flows.**

```diagram
type: flow
title: Path of one order on ONDC
steps:
  - Search | The shopper opens a buyer app such as Paytm or Magicpin.
  - Discover | The app queries the network and gets catalogues from many seller apps.
  - Order | The shopper picks a seller and pays.
  - Fulfil | A logistics provider on the network picks up the order.
  - Settle | The buyer app, seller app and seller split the payment.
  - Issue | Returns and complaints travel back across apps, where they often stall.
```

**Moat.** Weak at the consumer layer: no shopper loyalty belongs to ONDC, and buyer apps cut discounts once incentives shrank[^42]. Real at the rail layer: it is hard to copy a neutral protocol with state backing and 500,000 sellers.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 7 Apr 2026: Vibhor Jain made permanent CEO after Thampy Koshy left in April 2025[^40].
- Feb 2026: Bharat Taxi, a driver cooperative on the network, launched; about 7 lakh drivers signed up in five months but rides are few[^43]. Touches Uber and Rapido.
- 8 Mar 2026: DigiDukaan launched for kirana stores, with 10,000+ stores online[^8]. Touches Flipkart and quick commerce.
- Jul 2026: 500M cumulative transactions[^9].
- Q3 2026 news: no verified item found <span class="badge unconfirmed">Unconfirmed</span>.
:::

**Where it leaks.** Retail volume fell after incentives dropped: 6.54M orders in Oct 2024 to 4.34M in Apr 2025[^41]. PhonePe's Pincode left because low commissions could not fund discounts[^42]. Bharat Taxi drivers report 2 to 3 ride requests a day against about 15 on Uber[^43]. Returns and grievances across apps hurt the buyer most.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Financial services fees (loans Rs 218 crore in the first year)[^8]. Logistics: the FIFO model is 25% of logistics orders[^8]. Quick commerce on ONDC is unproven. Paytm, Magicpin, Swiggy and Meesho roles beyond the 2023 buyer-app launch are not confirmed in opened sources <span class="badge unconfirmed">Unconfirmed</span>.
:::

**Metric tree.** North star: completed orders per month on non-subsidised terms. Inputs: active buyer apps, seller catalogue completeness, delivery success rate, repeat shoppers per buyer app. Guardrails: complaint rate across apps, seller payout delay, incentive spend per order.

**Interview hooks.**
1. Shoppers do not repeat on ONDC apps. Leak: discounts faded with no other reason to return. Idea: a shared cross-app loyalty wallet. Metric: repeat rate at day 30. Risk: apps will not share data.
2. Returns across apps stall. Idea: one cross-app ticket ID that follows the order. Metric: median days to resolve. Risk: seller apps resist being measured.
3. Sellers list but get few orders. Idea: nudge sellers with catalogue gaps and show demand by pincode. Metric: orders per active seller. Risk: it helps only the biggest seller apps.
4. Strategy: should ONDC charge a fee now? Stance: yes, a small flat fee above a threshold, since Rs 147 crore of loss on Rs 33 crore of revenue (calculated) cannot continue. Hold it back for categories that are still below a critical volume.

### FASTag

**FASTag collected Rs 82,900 crore of toll in FY26 across 4.45 billion transactions, and the next fight is whether barrier-free tolling can collect as reliably, because about 10% of vehicles at the new plazas fail to pay on the spot.**

**Thesis.** FASTag is an RFID tag on the windscreen linked to a prepaid or bank account, read at toll plazas on national highways. It is a public rail run by IHMCL (NHAI's arm) over NPCI's NETC system, with private banks as issuers[^44]. The 2026 shift is from stop-and-scan to pass-and-barrier-free.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Toll collection | Rs 82,900.16 crore, +14% on Rs 72,930.83 crore | FY26 |[^45] |
| FASTag transactions | about 4.45 billion, +5.7% | FY26 |[^45] |
| Active FASTag users | 6.23 crore | Jun 2026 |[^46] |
| Annual passes sold | 77 lakh; then 1 crore+ | Jun 2026; 28 Sep 2026 |[^5] |
| Annual pass | Rs 3,075, one year or 200 crossings, about 1,150 plazas | Sep 2026 |[^5] |
| Barrier-free plazas | 6 live, 11 of 17 awarded, 104 more in bidding | 1 Aug 2026 |[^47] |
| Barrier-free revenue | Rs 147 crore on 1.1 crore vehicles, May to Jul 2026 | Jul 2026 |[^47] |
| Average toll per transaction | about Rs 186 (calculated) | FY26 |[^45] |

A Lok Sabha reply of 30 Jul 2026 said 5 barrier-free plazas were operational; the 1 Aug trade report says 6. Use 5 to 6.

**How it makes money.** The road user pays the toll; the money goes to NHAI and concessionaires. Issuer banks earn from tag issuance and a share of transaction fees (assumption, not confirmed in opened sources <span class="badge unconfirmed">Unconfirmed</span>). Public funding built the plazas and the NETC rail. The annual pass moves cars from per-trip to a fixed Rs 3,075 fee, so pass holders pay about Rs 15 a crossing at the 200-crossing cap (calculated).

**Users and jobs.** A private car owner wants no stop and no surprise charge. A truck fleet wants fast crossing and clean reconciliation. NHAI wants collection with no leakage.

**Core loop and flows.**

```diagram
type: flow
title: Path of a car through a FASTag toll
steps:
  - Issue | A bank issues a tag after VAHAN checks the vehicle.
  - Load | The owner tops up the linked account or buys an annual pass.
  - Read | The plaza reader scans the tag as the car approaches.
  - Debit | NETC debits the account or counts one pass crossing.
  - Open | The barrier lifts, or in barrier-free lanes no barrier exists.
  - Notice | If payment fails, an e-notice gives 72 hours before the toll doubles.
```

**Moat.** Real: an NPCI and IHMCL rail with 6.23 crore tags is a state standard. Weak at the issuer layer: banks compete on tag service, and Paytm Payments Bank lost its slot in 2024[^44].

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 29 Feb 2024: RBI barred Paytm Payments Bank from taking top-ups, and IHMCL listed 32 authorised issuers without it[^44]. Hit Paytm.
- 15 Aug 2025: annual pass launched for private cars[^5].
- 1 Feb 2026: KYV ended for new car tags; VAHAN validation before activation is mandatory, and existing tags face KYV only after a complaint[^48].
- 1 May 2026: Choryasi in Gujarat became the first barrier-free plaza[^47].
- 30 Jul 2026: government said no final decision on satellite (GNSS) tolling[^46].
:::

**Where it leaks.** About 10% of vehicles at barrier-free plazas fail payment, with 10.5 lakh e-notices so far[^47]. Drivers with a wrong or blacklisted tag get stuck at a lane, which hurts the commuter. Number plate misreads, tampered tags and downtime are listed risks (same source).

::: depth title="Bets to watch (optional)"
**Bets to watch.** 104 more barrier-free plazas, which would replace only 10 to 11% of the 1,150+ barrier plazas[^47]. A satellite option, still undecided. Annual pass for commercial vehicles is not announced <span class="badge unconfirmed">Unconfirmed</span>.
:::

**Metric tree.** North star: share of toll value collected without a manual stop. Inputs: tag read success, pass share of car crossings (about 33% of electronic car transactions)[^46], e-notice recovery rate. Guardrails: false debits, grievance rate, revenue leakage.

**Interview hooks.**
1. Estimate a toll plaza's revenue (reported, BTC Handbook 2026 p.135[^49])[^49]. Sanity check: Rs 82,900 crore over about 1,150 plazas is about Rs 72 crore a plaza a year (calculated, rough because not all toll comes from those plazas).
2. Leak: 10% payment failure at free-flow plazas. Idea: a pre-arrival low balance alert by SMS. Metric: failure rate. Risk: alert fatigue.
3. Leak: wrong blacklisting strands drivers. Idea: a one-tap dispute at the lane with a 10 minute fix. Metric: time to clear a flag.
4. Strategy: go satellite or camera-based? Stance: cameras first, since 6 plazas already work and GNSS has no decision. Revisit if e-notice recovery stays low.

### DigiYatra

**DigiYatra has enabled over 10 crore face-based airport entries on 2.4 crore app downloads, but the body that runs it is a private not-for-profit outside the Right to Information Act and is in court with its own software builder over passenger data.**

**Thesis.** DigiYatra lets a passenger enrol once with an ID and a selfie, then walk through airport gates by face. The product is fast, free and optional, and it works because airports, not airlines, own the cameras. The weak point is trust: who holds the data, and who answers to the public.

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| App downloads | 2.4 crore (24M) | 30 May 2026 |[^50] |
| Journeys enabled | 10 crore+ | 30 May 2026 |[^50] |
| Airports live; planned | 38 now implied, 27 more to reach 65 by 2027 | May 2026 |[^50] |
| Entry time | 15 seconds cut to 5 seconds | May 2026 |[^50] |
| Earlier reading | 19M downloads, 77M journeys, 24 airports, 30% adoption | 4 Dec 2025 |[^51] |
| Adoption target | 80% by 2028 | Dec 2025 |[^51] |
| Alleged diversion in dispute | Rs 36.53 crore | late 2023 claim |[^52] |
| Data deletion promise | 24 hours after departure; other travel data up to 30 days | policy |[^52] |

Downloads are not active users; the Dec 2025 article calls 19M downloads "users" in its headline.

**How it makes money.** Passengers pay nothing. The Digi Yatra Foundation (DYF) is a Section 8 company set up in 2019, with the Airports Authority of India at 26% and the Delhi, Mumbai, Bengaluru, Hyderabad and Kochi airport operators holding the rest[^52]. Airports fund the gates and DYF runs the central system; the exact per-use fee paid by airports is not in opened sources <span class="badge unconfirmed">Unconfirmed</span>.

**Users and jobs.** A frequent flier wants to skip the ID check queue. An airport wants shorter queues and fewer staff at the gate. The regulator wants a common standard across airports.

**Core loop and flows.**

```diagram
type: flow
title: Path of a passenger through DigiYatra
steps:
  - Enrol | The passenger verifies an ID such as Aadhaar and takes a selfie in the app.
  - Share | Before travel the passenger shares the boarding pass with the origin airport.
  - Gate | A camera at the entry gate matches the face to the stored profile.
  - Pass | Security and boarding gates match the face again.
  - Purge | The airport deletes the data within 24 hours of departure.
```

**Moat.** Real: airport operators own the hardware and DYF owns the standard, so a rival app cannot reach the gates. Weak: the standard is set by policy, and a court case over the software stack shows how fragile the technical base is.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 4 Dec 2025: 19M downloads and an 80% adoption target by 2028[^51].
- 30 May 2026: 2.4 crore downloads, 10 crore journeys, 27 more airports planned by 2027, and 11 more regional languages by end 2026[^50].
- Delhi High Court: trial on ownership of the central system and its software is set for mid-December (year not stated in the opened page, check <span class="badge unconfirmed">Unconfirmed</span>)[^52].
- Nov 2026: international passenger trials reported at seven airports <span class="badge unconfirmed">Unconfirmed</span>.
:::

**Where it leaks.** Data trust: the deletion promise is a unilateral policy that has not had third-party audit, and critics ask whether "purge" covers airport-side records[^52]. DYF is treated as outside the RTI Act as a private non-profit (same source). Non-DigiYatra fliers have reported being photographed too <span class="badge unconfirmed">Unconfirmed</span>. Passengers without a smartphone or Aadhaar are left in the old queue.

::: depth title="Bets to watch (optional)"
**Bets to watch.** International flights and interoperability, planned for 2026[^51]. The court ruling on data ownership. Regional languages. A bigger airport count only matters if adoption rises from 30%.
:::

**Metric tree.** North star: share of departing passengers entering by face. Inputs: enrolment completion, face match success, airports live, share of flights with boarding pass shared in time. Guardrails: false rejects at the gate, complaint rate, audit result on deletion.

**Interview hooks.**
1. Leak: enrolment drops at the ID verification step. Idea: let a passenger start the selfie at the airport kiosk and finish ID later. Metric: enrolment completion. Risk: kiosk queues form.
2. Leak: trust in deletion. Idea: a visible deletion receipt in the app after each flight. Metric: opt-in rate among eligible fliers. Risk: the receipt may prove too little to calm critics.
3. Leak: 30% adoption. Idea: a priority lane share per airport that is proportional to adoption. Metric: adoption by airport. Risk: non-users get a worse queue.
4. Strategy: should DigiYatra become a general face-ID rail for hotels and trains? Stance: not yet. Fix audit and oversight first, since the trust gap would carry over to every new use.

### GeM (Government e-Marketplace)

**GeM bought Rs 5.03 lakh crore of goods and services for government in FY26, down 7.4% on the year, even as it cut its fee to 0.30% and moved small sellers to the centre.**

**Thesis.** GeM is the state's own procurement marketplace: government buyers pick from listed sellers and service providers instead of running paper tenders. It is a rail for buying, not selling to consumers. Launched on 9 August 2016, it crossed Rs 20 lakh crore of cumulative orders in August 2026[^53].

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| GMV | Rs 5.03 lakh crore, down 7.4% from Rs 5.43 lakh crore <span class="badge unconfirmed">Unconfirmed</span> | FY26 |[^10] |
| Cumulative GMV | over Rs 20 lakh crore | 8 Aug 2026 |[^53] |
| Sellers and service providers | about 25 lakh | Aug 2026 |[^53] |
| Buyer organisations | 1.37 lakh+ (PIB, Aug 2026); 1.5 lakh+ (press, Apr 2026) | Aug 2026 |[^53] |
| MSE orders | 51 lakh+ orders, Rs 2.36 lakh crore, 68% of orders, 47.1% of GMV | FY26 |[^10] |
| Transaction charge | cut from 0.50% to 0.30%; MSE exemption raised from Rs 5 lakh to Rs 10 lakh | 29 Oct 2026 |[^54] |
| Orders with no charge | about 97% | 29 Oct 2026 |[^54] |
| Catalogue | 10,660+ product categories, 350 service categories | Aug 2026 |[^53] |

The press blamed the GMV fall mainly on lower order value from central public sector enterprises[^10]. The effective date of the fee change is not stated <span class="badge unconfirmed">Unconfirmed</span>.

**How it makes money.** Government buyers fund purchases from their own budgets. Sellers pay a transaction charge on larger orders, now 0.30%, with a cap of Rs 3 lakh on orders above Rs 10 crore, down from Rs 72.50 lakh[^54]. The Caution Money deposit was dropped in July 2025 (same source). Revenue is a means, not the goal.

**Users and jobs.** A buyer officer wants a quick, auditable purchase that survives a vigilance review. A small seller wants access to government demand without lobbying. The finance ministry wants lower prices and less corruption.

**Core loop and flows.**

```diagram
type: flow
title: Path of a government purchase on GeM
steps:
  - Need | The buyer officer finds the item and checks the last price and price trend.
  - Select | The buyer picks the lowest-priced match, or runs a bid for larger orders.
  - Order | The contract is placed online with delivery terms.
  - Deliver | The seller delivers and the buyer records receipt.
  - Pay | Payment is released, and GeM SAHAY can lend against the order.
  - Resolve | Disputes and delays go to the incident process.
```

**Moat.** Real: policy preference. Direct purchases of up to Rs 25,000 can be made without a quote[^10], and buyers must check GeM availability before buying outside it[^53]. Weak: pull comes from rules, not from a better product.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- Jul 2025: Caution Money deposit discontinued[^54].
- Apr 2026: FY26 GMV reported at Rs 5.03 lakh crore, state procurement up 38.3%[^10].
- Jun 2026: pilot of 50 GeM facilitation centres with CSC-SPV[^53].
- 29 Oct 2026: transaction charge cut to 0.30% and MSE exemption to Rs 10 lakh; integration with all five TReDS exchanges[^54].
:::

**Where it leaks.** GMV fell while seller count grew, so each seller gets less. Price-first buying favours the lowest bid and can hurt quality. Late payment hits small sellers hardest, because they borrow to fulfil. Seller complaint figures were not found in opened sources <span class="badge unconfirmed">Unconfirmed</span>.

::: depth title="Bets to watch (optional)"
**Bets to watch.** GeM SAHAY lending and TReDS bill discounting for faster cash. Facilitation centres for first-time sellers[^53]. Services (350 categories) growing faster than goods.
:::

**Metric tree.** North star: government spend routed through GeM that the buyer rates as delivered on time. Inputs: active sellers per category, bids per tender, buyer repeat rate, MSE share. Guardrails: payment delay days, complaint rate, price against market.

**Interview hooks.**
1. Leak: the FY26 GMV drop. Idea: a dashboard that flags buyer organisations whose off-GeM spend is high and shows them available listings. Metric: GeM share of eligible spend. Risk: officers feel audited.
2. Leak: small sellers wait on payment. Idea: show expected payment date on every order and offer SAHAY at order time. Metric: days sales outstanding for MSEs. Risk: lenders pull back.
3. Leak: lowest price wins over quality. Idea: a seller quality score that shows next to price. Metric: repeat order rate. Risk: it could entrench big sellers.
4. Strategy: should GeM add a consumer-style marketplace for citizens? Stance: no. Its mandate is public buying, and a consumer side competes with Flipkart and Amazon with no rule advantage. Revisit only for MSE-made goods.

### DeHaat

**DeHaat sells Rs 3,010 crore a year to and from farmers, but 80% of that is thin-margin produce trading, and FY26 revenue fell 9.8% against a Rs 4,000 crore run-rate claim made four months earlier.**

**Thesis.** DeHaat is a full-stack farm platform: it sells seeds, fertiliser and crop protection to farmers through franchise centres, and buys their crops to sell on, including abroad. The farmer relationship is the asset, and trading is how it pays for it. Founded in 2012, backed by Temasek, Prosus, Peak XV, Sofina and Lightrock[^14].

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Operating revenue | Rs 3,009.9 Cr, +11%; output Rs 2,392.7 Cr, input Rs 606.7 Cr (output about 80%, calculated) | FY25 |[^55] |
| Reported profit | Rs 369 Cr, from a Rs 576.1 Cr non-cash fair-value gain; without it a loss of about Rs 207 Cr (6.9% of revenue, calculated) | FY25 |[^55] |
| EBITDA margin and ROCE | Minus 5.78% and minus 36% (Entrackr ratios) | FY25 |[^56] |
| Procurement cost | Rs 2,708 Cr (Entrackr) or Rs 2,865.3 Cr (Inc42), so a gross spread of about 10% or 5% (calculated); sources disagree <span class="badge unconfirmed">Unconfirmed</span> | FY25 |[^56][^55] |
| FY26 revenue | Rs 2,715 Cr, down 9.8%; net loss Rs 224 Cr in one report, not reported in another | Reported 2 Nov 2026 |[^57][^14] <span class="badge unconfirmed">Unconfirmed</span> |
| Profit claim | Q1 FY26 EBITDA of Rs 5 to 10 Cr (sources, not audited); run-rate claim Rs 4,000 Cr | 29 to 30 Jul 2025 |[^58] |
| Funding | $60M Series E at $700 to 800M (person familiar); over $247M raised; Rs 200 Cr venture debt from Trifecta | Nov 2022; Apr 2025 |[^59][^60] |
| Reach (company claim) | 13M farmers, 18,000 rural entrepreneurs, 11 states; exports Rs 430 Cr to 32 markets | Oct 2025; FY25 |[^60] |

**How it makes money.** Output trading earns the spread between farm-gate and buyer price. Inputs earn a retail margin, and private labels lift it: they were nearly 25% of revenue in FY25[^55]. Freight rose 41% to Rs 112.7 Cr against 11% revenue growth, so distance is the main cost lever (same source).

**Users and jobs.** A smallholder farmer wants a seed or fertiliser on credit, advice, and a buyer who pays on pickup. A DeHaat centre owner wants a franchise margin and stock support. A bulk buyer, a processor or an exporter wants graded produce on a contract date.

**Core loop and flows.**

```diagram
type: flow
title: Path of a farmer season through DeHaat
steps:
  - Register | The farmer joins through an app or a nearby DeHaat centre.
  - Advise | Crop advice and soil tests guide what to plant.
  - Buy inputs | Seeds, fertiliser and private-label products arrive at the centre.
  - Grow | The farmer follows the advice and logs crop status.
  - Sell | DeHaat buys the harvest, grades it and routes it to a buyer or an exporter.
  - Settle | Payment is made and the next season's offer is built on the record.
```

**Moat.** Real: a franchise network of about 18,000 rural entrepreneurs and a farmer data record, so inputs and output sell through one relationship (company claim). Weak: trading has no switching cost, and a mandi trader pays cash on the spot. Watch the Agristack Farmer ID, which gives any rival the same farmer record ( <span class="badge unconfirmed">Unconfirmed</span> how private firms may use it).

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 2 Nov 2026: FY26 revenue of Rs 2,715 Cr reported, down 9.8%; one report puts the loss at Rs 224 Cr against Rs 201 Cr, another says profit is not yet reported[^57][^14].
- 30 Oct 2025: Inc42 says FY26 is expected to be the first fully profitable year; DeHaat did not answer its questions[^60].
- Jul 2025: enterprise-level profitability claimed for Q1 FY26 on private labels and exclusive input deals, and an export target of Rs 800 Cr[^61].
- Aug 2022: reported layoffs, Moneycontrol said 500; the CEO said not in triple digits[^62].
- Affects: Flipkart, Swiggy Instamart, Zepto and Blinkit only if DeHaat sells produce to them (not confirmed <span class="badge unconfirmed">Unconfirmed</span>); ONDC sells its white-labelled products (the [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief rails card).
:::

**Where it leaks.** The profit headline is not profit: strip the non-cash gain and FY25 lost Rs 207 Cr[^55]. FY26 revenue is 32% below the Rs 4,000 Cr run-rate claim (calculated). Return on capital fell from minus 36% to minus 53.9%[^57]. Trading brings price, grading and working-capital risk, which falls on DeHaat and, when buying slows, on farmers with produce to sell (an inference). A search turned up no public farmer complaint data <span class="badge unconfirmed">Unconfirmed</span>.

::: depth title="Bets to watch (optional)"
**Bets to watch.** Private labels past 25% of revenue. Exports toward Rs 800 Cr. Storage and food processing, as Freshtrop was bought in 2023[^60]. Whether the FY26 filing shows a real EBITDA turn.
:::

**Metric tree.** North star: contribution after freight and credit loss per Rs 100 of produce traded. Inputs: output take rate, freight per kg, private-label share, repeat input buyers per season. Guardrails: days to pay the farmer, rejection rate at the buyer, input credit overdue.

**Interview hooks.**
1. Improve farmer retention across seasons. Leak: farmers sell to whoever pays cash. Idea: advance payment on pickup for registered farmers. Metric: share of harvest sold back to DeHaat. Risk: default and advance leakage.
2. Design a farmer app for a 2-acre farmer in Bihar (FMS casebook p.162[^63] asks how tech can support farmers)[^63]. Start with one job, a price and a buyer, not advice.
3. Reduce freight cost per kg. Cut by lane and load factor, then batch pickups. Risk: farmers wait longer.
4. Strategy: should DeHaat keep trading? Stance: yes at 80% of revenue it is the business, but report contribution per Rs 100 and cap trading working capital. Drop it only if take rate stays under freight.

### AgroStar

**AgroStar sells farm inputs through an app and about 10,000 outlets, cut its FY25 loss 56% to Rs 143.5 crore on Rs 853 crore revenue, and raised $30 million at a valuation flat since 2022.**

**Thesis.** AgroStar bets that a smallholder buys inputs on advice, so it sells agronomy first and the product second. It runs an app and nearly 10,000 retail outlets, and claims 10 million farmers and more than 200 branded products[^64]. Founded in 2013 by the Sheth brothers (same source).

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Operating revenue | Rs 853 Cr, +14.2% from Rs 747 Cr; product sales 97% | FY25 |[^15] |
| Loss | Rs 143.5 Cr against Rs 327 Cr, down 56%; 16.8% of revenue (calculated) | FY25 |[^15] |
| Cost of materials | Rs 567 Cr, so a gross spread near 33% of revenue (calculated) | FY25 |[^15] |
| Transport | Rs 145.5 Cr, +31%, or 17% of revenue (calculated) | FY25 |[^15] |
| EBITDA margin and ROCE | Minus 7.15% and minus 140.48% | FY25 |[^15] |
| Round and valuation | $30M (Rs 265.47 Cr), Just Climate Rs 190 Cr; post-money about Rs 2,190 Cr ($250M), flat from May 2022 | 11 Dec 2025 |[^65] |
| Total raised | About $150M (Entrackr, Dec 2025) or $186M (Entrackr, Mar 2026); sources disagree | Dec 2025; Mar 2026 |[^65][^15] |

**How it makes money.** It buys inputs and sells them at a retail margin, higher on its own brands. Services were Rs 13 Cr, so advice is a cost to win the sale, not a revenue line[^15]. The gross spread is wide, which is why logistics and people decide the result.

**Users and jobs.** A farmer wants the right pesticide for a pest, delivered before the window closes, and someone to ask. A retailer wants stock, credit terms and farmer leads. A brand owner wants a distribution path that avoids dealer stock-up.

**Core loop and flows.**

```diagram
type: flow
title: Path of a farmer order on AgroStar
steps:
  - Ask | The farmer posts a crop photo or a pest question in the app.
  - Advise | An agronomist replies with a recommendation and a product.
  - Order | The farmer orders through the app or an outlet.
  - Deliver | Stock ships from a warehouse to the village or outlet.
  - Follow up | The team checks the result and offers the next input.
```

**Moat.** Real: advice history and brand trust across 10 million farmers (company claim) make an input purchase repeatable. Weak: inputs are a commodity, a dealer next door sells the same molecule, and valuation flat since 2022 says investors saw no step-change.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 11 Dec 2025: Series E allotment of $30M with Just Climate; founders now hold about 7.8% combined[^65].
- 3 Mar 2026: FY25 numbers published; FY24 had been Rs 747 Cr revenue and a Rs 327 Cr loss[^15].
- 21 Jan 2026: the Agriculture Commissioner said seller GST papers are not enough checks when hazardous pesticides sell online; a Pesticides Management Bill 2025 is the vehicle[^66].
- Affects: Flipkart, Amazon and Meesho, if they list farm inputs, face the same licence rules.
:::

**Where it leaks.** Cash burn is still 17% of revenue (calculated), and transport grew twice as fast as sales. A farmer who gets a wrong or counterfeit bottle bears the crop loss, and regulators and industry say today's online checks do not cover platform accountability or traceability[^66]. Under the Insecticides Act 1968 a seller needs a licence for each product and area (same source), which complicates inventory-led delivery across states.

::: depth title="Bets to watch (optional)"
**Bets to watch.** AI advisory and omnichannel expansion, the stated use of the new money[^64]. Output marketplace products. The Pesticides Management Bill and how it treats platforms.
:::

**Metric tree.** North star: repeat input orders per farmer per season. Inputs: advice-to-order conversion, gross margin per order, delivery time, own-brand share. Guardrails: return and complaint rate, licence compliance, cost per delivery.

**Interview hooks.**
1. Raise advice-to-order conversion. Leak: advice costs money but earns no revenue. Idea: tie a one-tap order to each recommendation. Metric: orders per advice thread. Risk: wrong product pushed.
2. Cut delivery cost per order. Leak: transport Rs 145.5 Cr. Idea: batch village orders on fixed days. Risk: farmers miss the pest window.
3. Build trust in online pesticides. Leak: counterfeit worries. Idea: batch QR scan at delivery. Metric: complaint rate.
4. Strategy: AgroStar or a dealer-led model? Stance: keep outlets, because 10,000 outlets carry trust and credit, but make the app the order and advice record. Check cost per outlet order.

### Ninjacart

**Ninjacart cut revenue 19% to Rs 1,634 crore in FY25 by choice and still lost Rs 256 crore, so its claim of core profitability and a FY27 profit target is the test of whether fresh-produce B2B can work.**

**Thesis.** Ninjacart buys fruit and vegetables from farmers and sells to retailers, restaurants and quick-commerce firms within hours, so it wins on wastage and speed, not on price. Founded in 2015, it started as a consumer delivery app and pivoted to B2B[^67]. The [retail and FMCG](#i23-retail-fmcg-supply-chain) brief holds the fresh supply chain P&L and its card; this card does not repeat it ([retail and FMCG](#i23-retail-fmcg-supply-chain)).

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Operating revenue | Rs 1,634 Cr, down from Rs 2,007 Cr | FY25 (reported 26 Dec 2025) |[^13] |
| Loss | Rs 256 Cr against Rs 260 Cr; 15.7% of revenue (calculated) | FY25 |[^68] |
| Earlier years | FY23 revenue Rs 1,212 Cr, loss Rs 326 Cr | FY23 |[^68] |
| Profit claim | Core verticals operationally profitable, overall profit targeted in FY27 (company statement) | Dec 2025 |[^69] |
| Total raised | $355 to 370M depending on source; last round Rs 75 Cr (about $9.6M) in May 2022; 2022 valuation $700 to 815M is a third-party estimate | to May 2022 |[^68][^16] |
| Investors | Walmart and Flipkart put $72.5M each into the $145M Series D | Dec 2021 |[^68] |
| FY26 filing | Not found | 25 Nov 2026 | <span class="badge unconfirmed">Unconfirmed</span> |

**How it makes money.** Margin is the gap between the farm-gate price and the sale price, less logistics and wastage. It publishes no expense lines, so the split between trading margin and fees is unknown <span class="badge unconfirmed">Unconfirmed</span>. The 2021 claims of 4% wastage against up to 25% in traditional chains are company claims, set out in the [retail and FMCG](#i23-retail-fmcg-supply-chain) brief.

**Users and jobs.** A kirana, restaurant or hotel wants fresh produce at a stable price on the same morning. A quick-commerce or modern-trade buyer wants crates at a dark store on time and graded. A farmer wants a buyer at pickup and quick payment.

**Core loop and flows.**

```diagram
type: flow
title: Path of a crate through Ninjacart
steps:
  - Order | A buyer orders the day before and demand is forecast.
  - Buy | Ninjacart buys from farmers and collection centres against the forecast.
  - Grade | Produce is sorted, crated and loaded by route.
  - Deliver | A planned vehicle drops at the buyer within hours.
  - Settle | The buyer pays, the farmer is paid and unsold lots feed the next forecast.
```

**Moat.** Real: route density and forecast data across a concentrated buyer base. Weak: a mandi trader sells to the same buyer, and buyers hold the pricing power. Otipy, a consumer fresh-produce start-up that raised about $43.2M, collapsed after Zepto, Blinkit and Instamart started selling produce in under 10 minutes[^70].

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 26 Dec 2025: FY25 results and the FY27 profit target[^13].
- FY25: exited select low-margin, non-core lines and moved capital to segments with clearer unit economics; the report projects a more concentrated customer mix[^69].
- Jul 2026: one site reports $6M from Accel and Tiger Global, no company statement <span class="badge unconfirmed">Unconfirmed</span>.
- Affects: Flipkart (investor and buyer), Zepto, Swiggy Instamart and Blinkit as likely quick-commerce buyers (names not confirmed <span class="badge unconfirmed">Unconfirmed</span>); Amazon Fresh, Reliance Retail and DMart compete for the same retailer wallet.
:::

**Where it leaks.** Revenue shrank 19% and the loss barely moved, so the exited lines were not the main loss[^13]. A more concentrated customer mix raises dependence on a few buyers and the buyer's payment terms (an inference). Valuation data is four years old. Farmers feel it as unpredictable pickup volume when forecasts miss (an inference, no data).

::: depth title="Bets to watch (optional)"
**Bets to watch.** The FY26 filing, expected in early 2027 if the pattern holds (assumption). Quick-commerce share of revenue. Whether the FY27 profit target holds[^69].
:::

**Metric tree.** North star: gross profit per kg delivered after wastage. Inputs: wastage rate, load factor, orders per buyer per month, forecast accuracy. Guardrails: days to pay the farmer, fill rate, top-three customer share.

**Interview hooks.**
1. Cut wastage in fresh produce (BTC Handbook 2026 p.147[^71] lists agri-tech supply chain questions in a round 2)[^71]. Cut by stage, farm to centre, centre to truck, truck to buyer. Idea: crop-wise forecast refresh at 4pm. Metric: wastage per crate.
2. Flipkart groceries: source from FPOs and mandis for freshness and margin (FMS casebook p.143[^72])[^72]. Idea: pre-committed FPO volumes in exchange for payment in 24 hours.
3. Quick-commerce buyer keeps rejecting crates. RCA by SKU, route and grader.
4. Strategy: stay B2B or sell to shoppers? Stance: stay B2B, because Otipy shows consumer fresh loses to 10-minute delivery. Revisit if a buyer exceeds a third of revenue.

### WayCool

**WayCool lost about Rs 686 crore on Rs 1,251 crore of FY23 revenue, then cut jobs three times in a year, took debt at an 18% coupon and has no FY24 or FY25 filing the research could find, so treat its profit claims as unverified.**

**Thesis.** WayCool is an inventory-led B2B food supply chain: it buys farm produce, grains and dairy and sells to retailers, institutions and food companies, with a smaller own-brand business. Founded in 2015 in Chennai by Karthik Jayaraman and Sanjay Dasari[^73]. The [retail and FMCG](#i23-retail-fmcg-supply-chain) brief covers its place in the fresh chain ([retail and FMCG](#i23-retail-fmcg-supply-chain)).

**Numbers.**

| Metric | Figure | As of | Source |
|---|---|---|---|
| Operating revenue | Rs 1,251 Cr, up 62% from Rs 772 Cr (restated on Ind AS) | FY23 |[^74] |
| Loss | About Rs 686 Cr, up 89%, excluding a Rs 1,906 Cr fair-value loss on preference shares | FY23 |[^74] |
| Cost of materials | About Rs 1,200 Cr, so about 96% of revenue (calculated); expense Rs 1.56 per rupee of revenue | FY23 |[^74] |
| Own brands | Seven brands, about 10% of goods sales | FY23 |[^74] |
| FY24 and FY25 | Company said about Rs 1,600 Cr for FY24 (headline only); no filed numbers found | 2024 to 2026 |[^75] <span class="badge unconfirmed">Unconfirmed</span> |
| Funding | About $303 to 309M including debt; last equity value about $700M; $22.7M round led by Lightrock | to Mar 2026 |[^75][^76] |
| Debt | Rs 100 Cr from Grand Anicut at an 18% coupon, 18 months | Oct 2024 |[^77] |
| Profit claim | CM3 (contribution after fixed and variable costs) profitable, co-founder statement, unverified | Dec 2024 |[^77] |

**How it makes money.** Goods sales were 98% of revenue, mostly traded goods, so it earns a thin spread on buying, storing and delivering, plus small commission and cold-storage fees[^74]. Own brands are the margin escape and were only about 10%.

**Users and jobs.** A retailer or food processor wants consistent grade and supply across cities. A farmer wants a buyer and a payment date. A client such as a modern-trade chain wants a credit period.

**Core loop and flows.**

```diagram
type: flow
title: Path of a WayCool order
steps:
  - Source | WayCool buys produce, grains or dairy from farmers and suppliers.
  - Store | Stock is held in cold storage and processed.
  - Sell | A client orders, on credit terms.
  - Deliver | Goods move by route to retailers and institutions.
  - Collect | Payment comes in after the credit period, which pays the next purchase.
```

**Moat.** Weak. Scale across cities and cold storage help, but the model is inventory-heavy and clients hold terms. Its own-brand lines and processing are the only differentiation, and they were small.

::: depth title="Recent moves (dated detail, open when you need the news)"
**Recent moves.**
- 16 Mar 2026: $22.7M round led by Lightrock India, valuation not disclosed (article partly behind registration)[^76].
- Dec 2024: co-founder Sanjay Dasari stepped back; delayed salaries and vendor payments were reported[^77].
- 26 Jul 2024: over 200 jobs cut, the third round in a year after about 300 in 2023 and at least 70 in early 2024 (Moneycontrol and TOI via Inc42)[^73].
- Affects: Flipkart, Zepto, Swiggy Instamart, Blinkit, DMart and Reliance Retail as buyers of staples and produce; names unconfirmed <span class="badge unconfirmed">Unconfirmed</span>.
:::

**Where it leaks.** Materials eat about 96% of revenue, leaving nothing for logistics and people (calculated). Collections run late: reports tied the 2024 cuts to delayed client payments and delayed salaries[^73]. Employees, vendors and logistics partners wait for money. Raising 18% debt shows equity was hard to get[^77].

::: depth title="Bets to watch (optional)"
**Bets to watch.** Own brands and processing as margin lines. What the March 2026 round buys. A real FY25 or FY26 filing to test the CM3 claim.
:::

**Metric tree.** North star: contribution margin per Rs 100 of goods sold after wastage and credit cost. Inputs: own-brand share, receivable days, wastage, delivery cost per kg. Guardrails: vendor payables days, client concentration, cash runway.

**Interview hooks.**
1. Cut receivable days with large clients. Leak: late client payments. Idea: early-payment discount with a rate below 18% debt cost. Risk: margin gives up more than interest saved.
2. Grow own-brand share past 10%. Idea: launch in staples where WayCool already has the buyer. Metric: brand gross margin per kg.
3. Agri-tech supply chain case, as reported in BTC Handbook 2026 p.147[^71]: map the chain, name the wastage and credit points, then size one fix[^71].
4. Strategy: shrink to profit or raise to grow? Stance: shrink to the lines with positive contribution, because materials at about 96% of revenue leave no room to grow into. Change the call if a filing shows real CM3.

### Short cards: identity, health and finance rails

**Aarogya Setu.** A contact-tracing app that MeitY built in the pandemic and handed to the National Health Authority; it relaunched as Aarogya Setu 2.0 in late June 2026, a personal health record app on ABDM with ABHA creation, Scan and Register, hospital search and consent control[^38]. It earns nothing; the state funds it. Number: ABDM had 93.95 crore ABHA numbers behind it by July 2026[^37]; no 2.0 user count has been published[^36]. Leak: a pandemic brand with trust and surveillance memories must now win daily use. For Tata 1mg, PharmEasy and insurers it is a free front door for records.

**Jan Dhan.** The zero-balance bank account scheme that made Aadhaar-linked DBT and UPI reach the unbanked. Funded by the state and banks; banks earn from RuPay interchange and deposits. As of 19 Aug 2026 it had over 59 crore accounts, Rs 3.17 lakh crore deposits, 56% women, 78% rural and semi-urban, 41.29 crore RuPay cards and an average balance of Rs 5,356[^78]. Leak: reports of crores of accounts with zero balance, which the research has not verified <span class="badge unconfirmed">Unconfirmed</span>. It matters to PhonePe, Paytm and Navi because it supplies the first-time UPI user.

**UPI (public-rail view; the full view is in the [payments and UPI](#i01-payments-upi) brief).** NPCI's instant payment rail, free to users and run on bank and app fees that the government has subsidised. October 2026 saw 25.47 billion transactions worth Rs 31.53 lakh crore, about 822 million a day[^79]; PIB lists 55.49 crore individual users, 6.5 crore merchants and 731 banks[^31]. Leak: the zero-MDR economy, with a flat Rs 5 fee on large merchant payments postponed past Diwali (the byline year is uncertain <span class="badge unconfirmed">Unconfirmed</span>). It decides margins for PhonePe, Google Pay, Paytm, Razorpay and Navi.

**Account Aggregator.** A consent-based data-sharing rail run by RBI-licensed aggregators, built so a lender or wealth app can fetch bank and tax data with the user's approval. Aggregators earn per consent or data fetch from users of the data (fee detail not confirmed <span class="badge unconfirmed">Unconfirmed</span>). In FY26 it facilitated an estimated Rs 3.82 lakh crore of loans across 3.68 crore loans, 8.4% of retail and MSME lending by value[^80]. Sahamati's July 2026 newsletter shows 1,972 million consents raised against 493 million fulfilled, about 25% (calculated)[^81]. That gap is the leak. It matters to Navi, Paytm and Razorpay for faster, cheaper underwriting.

### Short cards: open commerce, mandis and governance

**e-NAM.** The National Agriculture Market links regulated mandis (APMCs) on one online trading screen so a farmer can sell across districts. It is a central scheme and charges farmers nothing as far as opened sources show; who funds the software is not confirmed <span class="badge unconfirmed">Unconfirmed</span>. By March 2026 it had 1,656 mandis, over 1.80 crore farmers, 2.73 lakh traders, 4,724 FPOs and Rs 4.84 lakh crore of cumulative trade over ten years[^12]. That is about Rs 48,000 crore a year (calculated). One leak: registered farmers are far more numerous than those who trade online, and the report lists only a grievance system, not trade share (assumption, check against the mandi count <span class="badge unconfirmed">Unconfirmed</span>). It matters to Ninjacart and WayCool, which source fresh produce, and to Flipkart, Zomato (Blinkit) and Swiggy (Instamart), whose sourcing depends on mandi price and quality.

**Samagra (Madhya Pradesh).** Samagra is the state's resident database and portal: a Samagra ID is needed for pensions, scholarships, ration and school admission, and it holds records of about 8 crore people[^82]. How it is funded and by whom it is run is not confirmed in opened sources <span class="badge unconfirmed">Unconfirmed</span>. Leak one: in Aug 2026 a suspected breach was under cyber police investigation, with data changed on the portal without district sign-off (same source). Leak two: in 2024 about 2,000 children in one tehsil lacked IDs and risked missing school, because the ID needs several documents and OTP access[^83]. Not to be confused with Telangana's Samagra Vedika, a record-matching system flagged by Amnesty and Al Jazeera for wrongful exclusion[^84]. It matters to PhonePe, Paytm and Razorpay only as a model for state data rails they may integrate with (assumption).

**UMANG.** The UMANG app is one app for central and state government services, run by MeitY. As of 23 July 2026 it listed 2,585 services, up from 166 in 2017, and over 798 crore transactions[^85]. DigiLocker, the document rail beside it, had over 72 crore users and 934 crore documents as of 31 July 2026 (same source). No fee to citizens is stated; funding is central budget (assumption). One leak: the number is service-level transactions, which says little about how many repeat users complete a service end to end <span class="badge unconfirmed">Unconfirmed</span>. It matters to Paytm and PhonePe, whose bill-payment and utilities pages compete for the same government bill and certificate use cases.

### Agritech short cards

**Agristack and Farmer ID.** Agristack is a government database of farmers, geo-referenced village land maps and a crop-sown registry, and each Farmer ID links to state land records. It earns nothing; the state pays and uses it to deliver schemes. Farmer IDs reached 8.48 crore on 4 Feb 2026 and 11 crore by 23 Oct 2026 against a 31 Mar 2027 target[^86][^87]. The leak: tenant farmers, who work much land, are only a "next priority", and the sources do not cover consent <span class="badge unconfirmed">Unconfirmed</span>. It matters because it replaces each firm's own farmer database: DeHaat, AgroStar and lenders can verify a farmer fast if allowed. see the [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief rails sections.

**Kisan Credit Card and PM-KISAN as rails.** KCC is a bank credit line for crops; PM-KISAN is a Rs 6,000 a year transfer. The state pays interest subvention on KCC: loans up to Rs 3 lakh carry 7%, or 4% with timely repayment[^88]. Over 7.72 crore KCCs were active with Rs 10.2 lakh crore outstanding as of March 2026 (same source). The 23rd PM-KISAN instalment paid about Rs 18,880 crore to 9.44 crore farmers in June 2026, with over Rs 4.46 lakh crore paid in total[^89]. The leak: payment needs land seeding, Aadhaar-linked bank accounts and e-KYC[^90], and over 11 crore families have ever benefited against 9.44 crore paid now (calculated). It matters because it is the cheap credit and cash that agritech firms compete with and ride on.

**Arya.ag.** Arya.ag stores grain near farmers and lends against it; storage was 50 to 55% of revenue, finance 25 to 30% (company, via TechCrunch). Net revenue was about Rs 450 crore with profit after tax of about Rs 34 crore in FY25, and it raised $81M in Series D in January 2026[^91]. Gross NPAs are below 0.5% (company claim, same source). The leak: it depends on grain prices, and margin calls on farmers when prices fall. It matters because it is the profitable agritech contrast to the traders above.

**BigHaat.** BigHaat sells farm inputs and produce; co-founder statements put FY25 revenue above Rs 1,100 crore, a net loss of Rs 25 crore and EBITDA-positive for three quarters[^92]. Gross margin was 15%. Growth was single digits against Rs 1,050 crore in FY24 (same source). The leak: unaudited claims and flat growth. It matters as the input-seller counterpart to AgroStar, with a smaller loss and a lower gross margin.

**The 2023 to 2026 agritech funding winter.** Funding peaked at $802M in 2022, fell 78% to $178M in 2023 and was about $160M in 2025 per Entrackr, while Inc42 says over $360M in 2024 against about $160M by October 2025; sources differ[^16][^60]. Otipy, Fraazo and Deep Rooted shut down, and Ninjacart, DeHaat and WayCool were called stalled (Entrackr, 28 Jan 2026). Money went to profitable models, such as Arya.ag. The leak: B2B2C fresh produce could not beat 10-minute delivery. It matters because buyers such as Flipkart, Zepto, Swiggy and Blinkit now own the shopper and set the supplier's price.


::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 86 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 42 items in this module
As of: 26 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [uidai.gov.in](https://uidai.gov.in/images/Aadhaar_is_the_worlds_largest_biometric_identity_system_with_approximately_134_crore_live_Aadhaar_holders.pdf)
[^2]: [newsonair.gov.in](https://newsonair.gov.in/uidai-launches-new-software-to-simplify-aadhaar-authentication/)
[^3]: [sahamati.org.in](https://sahamati.org.in/varta-the-sahamati-newsletter-june-2026/)
[^4]: [freepressjournal.in](https://freepressjournal.in/business/digilocker-crosses-7243-crore-users-umang-records-1166-crore-registrations-govt-informs-rajya-sabha)
[^5]: [businesstoday.in](https://businesstoday.in/india/story/fastag-annual-pass-crosses-1-crore-mark-over-1150-toll-plazas-covered-558389-2026-09-28)
[^6]: [businesstoday.in](https://businesstoday.in/amp/india/story/seamless-journeys-digi-yatra-to-be-extended-to-27-more-airports-by-2027-534106-2026-05-30)
[^7]: [newsonair.gov.in](https://newsonair.gov.in/over-104-crore-health-records-linked-to-over-93-crore-abha-accounts-says-govt/)
[^8]: [ondc.org](https://ondc.org/public/assets/newsletters/ondc-fy25-26-in-focus.pdf)
[^9]: [cross-border-magazine.com](https://cross-border-magazine.com/ondc-500-million-transactions-india/)
[^10]: [zeebiz.com](https://zeebiz.com/economy-infra/news-major-changes-likely-in-government-e-marketplace-portal-500000-crore-gmv-recorded-in-fy26-10-things-to-know-393212)
[^11]: [outlookbusiness.com](https://outlookbusiness.com/news/gem-slashes-transaction-charges-levied-on-sellers-service-providers-for-public-procurement)
[^12]: [lokmattimes.com](https://lokmattimes.com/business/digital-agri-push-e-nam-integrates-1656-mandis-facilitates-rs-484-lakh-crore-trade)
[^13]: [freepressjournal.in](https://freepressjournal.in/business/ninjacart-battles-256-crore-loss-eyes-2026-27-profit-breakthrough)
[^14]: [lapaasvoice.com](https://lapaasvoice.com/dehaat-reports-%E2%82%B92715-crore-revenue-in-fy26-as-agritech-startup-focuses-on-sustainable-growth/)
[^15]: [entrackr.com](https://entrackr.com/fintrackr/agrostar-crosses-rs-850-cr-revenue-in-fy25-cuts-losses-11171664)
[^16]: [entrackr.com](https://entrackr.com/report/indias-agritech-at-inflection-point-funding-revival-profitable-models-and-consolidation-11036024)
[^17]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2246220)
[^18]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2241778)
[^19]: [uidai.gov.in](https://uidai.gov.in/images/UIDAI_records_231_crore_Aadhaar_authentication_transactions_in_November_2025.pdf)
[^20]: [medianama.com](https://medianama.com/2026/11/223-aeps-payments-october-2026-cash-withdrawals)
[^21]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2308398)
[^22]: [uidai.gov.in](https://uidai.gov.in/en/aadhaar-dashboard/ekyc)
[^23]: [uidai.gov.in](https://uidai.gov.in/images/Circular_15_of_2025_08122025revised_Pricing_wef_Nov_2025.pdf)
[^24]: [scconline.com](https://scconline.com/blog/post/2025/08/21/aadhaar-authentication-fees-amendment-2025)
[^25]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2155249)
[^26]: [business-standard.com](https://business-standard.com/india-news/uidai-to-mandate-registration-for-entities-using-aadhaar-verification-125120700522_1.html)
[^27]: [biometricupdate.com](https://biometricupdate.com/202609/uidai-expands-aadhaar-face-authentication-with-native-sdk-developer-sandbox)
[^28]: ISB BTC Handbook 2026, p.125
[^29]: [negd.gov.in](https://negd.gov.in/wp-content/uploads/2025/10/Charru-Malhotra-DIgilocker-the-digital-Vault-of-India.pdf)
[^30]: [gktoday.in](https://gktoday.in/digilocker-crosses-72-crore-users-umang-reaches-11-crore)
[^31]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2291148)
[^32]: ISB BTC Handbook 2026, p.172
[^33]: [undp.org](https://undp.org/india/projects/winning-over-covid-cowin)
[^34]: [blog.lukmaanias.com](https://blog.lukmaanias.com/2026/05/12/cowin-to-u-win/2)
[^35]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=1931691)
[^36]: [static.pib.gov.in](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jul/doc202676912801.pdf)
[^37]: [organiser.org](https://organiser.org/2026/07/13/369540/bharat/from-abha-to-ai-how-ayushman-bharat-digital-mission-is-building-one-of-the-worlds-largest-digital-health-ecosystems)
[^38]: [drishtiias.com](https://drishtiias.com/state-pcs-current-affairs/aarogya-setu-20-launched-as-national-health-app)
[^39]: [yourstory.com](https://yourstory.com/2025/11/digital-personal-data-protection-dpdp-rules-2025-rollout-over-18-months)
[^40]: [whalesbook.com](https://whalesbook.com/news/English/tech/ONDC-Names-Vibhor-Jain-CEO-Amid-Revenue-Surge-and-Monetization-Woes/69d8a919e0ea10058db5eda9)
[^41]: [outlookbusiness.com](https://outlookbusiness.com/news/ondc-appoints-vibhor-jain-as-acting-ceo-following-thampy-koshys-exit)
[^42]: [inc42.com](https://inc42.com/?p=509526)
[^43]: [theprint.in](https://theprint.in/economy/5-months-since-launch-bharat-taxi-onboarded-about-7-lakh-drivers-but-rides-are-few-road-ahead-long/2982843/)
[^44]: [telanganatoday.com](https://telanganatoday.com/highway-toll-collector-ihmcl-removes-paytm-payments-bank-from-list-of-banks-authorised-to-issue-fastag)
[^45]: [angelone.in](https://angelone.in/news/economy/india-s-fy26-toll-collection-rises-14-to-82-900-crore-driven-by-fastag-and-road-expansion)
[^46]: [businesstoday.in](https://businesstoday.in/india/story/indias-toll-revolution-6-23-crore-fastag-users-77-lakh-annual-passes-and-no-stop-tolling-push-546431-2026-07-31)
[^47]: [autocarpro.in](https://autocarpro.in/news/barrier-free-tolling-gathers-pace-6-plazas-process-11-cr-vehicles-in-first-3-months-134152)
[^48]: [business-standard.com](https://business-standard.com/amp/industry/auto/new-fastag-issuance-cars-skip-kyv-february-1-2026-126010100931_1.html)
[^49]: ISB BTC Handbook 2026, p.135
[^50]: [businesstoday.in](https://businesstoday.in/india/story/seamless-journeys-digi-yatra-to-be-extended-to-27-more-airports-by-2027-534106-2026-05-30)
[^51]: [tribuneindia.com](https://tribuneindia.com/news/business/digi-yatra-scales-to-19-million-users-targets-80-adoption-by-2028)
[^52]: [theprint.in](https://theprint.in/judiciary/a-battle-over-your-digi-yatra-data-is-playing-out-in-delhi-hc-its-testing-indias-privacy-promises/2780857/)
[^53]: [pib.gov.in](https://pib.gov.in/FactsheetDetails.aspx?Id=150818)
[^54]: [ddnews.gov.in](https://ddnews.gov.in/en/gem-cuts-transaction-charges-to-0-30-raises-exemption-threshold-to-%e2%82%b910-lakh-for-mses/)
[^55]: [inc42.com](https://inc42.com/buzz/dehaat-posts-inr-369-cr-profit-in-fy25-on-back-of-non-cash-gains)
[^56]: [entrackr.com](https://entrackr.com/fintrackr/dehaat-cuts-losses-by-15-to-rs-207-cr-in-fy25-10504383)
[^57]: [newsbytesapp.com](https://newsbytesapp.com/news/business/dehaat-revenue-falls-nearly-10-to-rs2715cr-net-loss-rs224cr/tldr)
[^58]: [inc42.com](https://inc42.com/buzz/dehaat-turns-profitable-in-q1-fy26-eyes-full-year-profitability/)
[^59]: [techcrunch.com](https://techcrunch.com/2022/11/30/indian-agritech-dehaat-tops-700-million-valuation-in-60-million-funding)
[^60]: [inc42.com](https://inc42.com/features/inside-dehaats-inr-3000-cr-scale-and-its-long-road-to-profitability)
[^61]: [newsbytesapp.com](https://newsbytesapp.com/news/business/dehaat-hits-rs4000-crore-revenue-run-rate-aims-for-exports/tldr)
[^62]: [inshorts.com](https://inshorts.com/en/amp_news/dehaat-fires-employees-less-than-a-year-after-raising-$115-million-1659353442105)
[^63]: FMS ProdSoc Product Casebook 2025-26, p.162
[^64]: [yourstory.com](https://yourstory.com/2025/11/agritech-commerce-startup-agrostar-funding-just-climate)
[^65]: [entrackr.com](https://entrackr.com/decoding/agrostar-valuation-remains-flat-in-series-e-founders-stake-slips-to-8-10901013)
[^66]: [tribuneindia.com](https://tribuneindia.com/news/india/govt-bats-for-stronger-quality-assurance-traceability-of-online-sale-of-pesticides/)
[^67]: [yourstory.com](https://yourstory.com/2022/09/ninjacart-food-supply-chain-arkam-ventures-sustainable-agriculture)
[^68]: [indianstartuptimes.com](https://indianstartuptimes.com/?p=27453)
[^69]: [agrospectrumindia.com](https://agrospectrumindia.com/index.php/news/24/33159/ninjacarts-pivot-mirrors-broader-shake-up-in-indian-agritech.html)
[^70]: [inc42.com](https://inc42.com/?p=518613)
[^71]: ISB BTC Handbook 2026, p.147
[^72]: FMS ProdSoc Product Casebook 2025-26, p.143
[^73]: [inc42.com](https://inc42.com/buzz/waycool-initiates-another-round-of-layoffs-months-after-cutting-70-jobs)
[^74]: [entrackr.com](https://entrackr.com/2024/07/waycool-posts-rs-1251-cr-revenue-and-rs-686-cr-loss-in-fy23)
[^75]: [indianstartuptimes.com](https://indianstartuptimes.com/?p=27432)
[^76]: [dealstreetasia.com](https://dealstreetasia.com/?p=475923)
[^77]: [yourstory.com](https://yourstory.com/2024/12/chennai-agritech-startup-waycool-food-co-founder-sanjay-dasari-exits-company)
[^78]: [outlookbusiness.com](https://outlookbusiness.com/economy-and-policy/pm-jan-dhan-scheme-marks-12-years-number-of-accounts-crosses-59-cr-with-317-lakh-cr-deposits)
[^79]: [freepressjournal.in](https://freepressjournal.in/business/upi-transactions-hit-2547-billion-in-october-value-soars-to-3153-lakh-crore)
[^80]: [ianslive.in](https://ianslive.in/indias-account-aggregator-ecosystem-drives-rs-382-lakh-crore-loans-in-fy26--20260827133606)
[^81]: [sahamati.org.in](https://sahamati.org.in/varta-the-sahamati-newsletter-june-2026)
[^82]: [freepressjournal.in](https://freepressjournal.in/amp/bhopal/samagra-data-breach-raises-security-concerns-over-8-crore-mp-citizens-records)
[^83]: [freepressjournal.in](https://freepressjournal.in/amp/indore/bleak-future-2000-kids-deprived-of-education-due-to-samagra-id-hurdles-in-madhya-pradesh)
[^84]: [amnesty.org](https://amnesty.org/en/latest/research/2024/04/entity-resolution-in-indias-welfare-digitalization/)
[^85]: [pib.gov.in](https://pib.gov.in/FactsheetDetails.aspx?Id=150840)
[^86]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2225978)
[^87]: [egov.eletsonline.com](https://egov.eletsonline.com/2026/10/farmer-id-11-crore-agristack-digital-agriculture-mission-target-ahead-of-schedule/)
[^88]: [freepressjournal.in](https://freepressjournal.in/business/massive-102-lakh-crore-outstanding-under-farm-credit-scheme-772-crore-kccs-active-nationwide)
[^89]: [freepressjournal.in](https://freepressjournal.in/business/pm-kisan-crosses-rs-446-lakh-crore-in-benefits-nearly-944-crore-farmers-receive-23rd-instalment)
[^90]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2190074)
[^91]: [finance.yahoo.com](https://finance.yahoo.com/news/even-global-crop-prices-fall-070000157.html)
[^92]: [entrackr.com](https://entrackr.com/exclusive/exclusive-bighaat-crosses-rs-1100-cr-revenue-in-fy25-turns-ebitda-profitable-9755082)
