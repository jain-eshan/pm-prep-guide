---
id: i27-public-digital-infrastructure-agritech-primer
title: "Public digital infrastructure and agritech: industry primer"
section: industries
order: 28
minutes: 72
level: reference
status: researched-unchecked
as_of: 2026-11-26
summary: "The industry primer research behind the Public digital infrastructure and agritech brief."
group: industries
industry: i27-public-digital-infrastructure-agritech
prereqs: [i27-public-digital-infrastructure-agritech]
related: [i27-public-digital-infrastructure-agritech-companies, i27-public-digital-infrastructure-agritech-questions, i27-public-digital-infrastructure-agritech-voices]
tags: [industry-playbook, govtech-public-rails-and-agritech]
---

# Public digital infrastructure and agritech: industry primer

Part of the [Public digital infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief.

Full breakdowns: [Aadhaar](#i27-public-digital-infrastructure-agritech-companies~aadhaar), [DigiLocker](#i27-public-digital-infrastructure-agritech-companies~digilocker), [CoWIN](#i27-public-digital-infrastructure-agritech-companies~cowin), [ABDM and ABHA](#i27-public-digital-infrastructure-agritech-companies~abdm-and-abha), [ONDC](#i27-public-digital-infrastructure-agritech-companies~ondc), [FASTag](#i27-public-digital-infrastructure-agritech-companies~fastag), [DigiYatra](#i27-public-digital-infrastructure-agritech-companies~digiyatra), [GeM](#i27-public-digital-infrastructure-agritech-companies~gem-government-e-marketplace), [DeHaat](#i27-public-digital-infrastructure-agritech-companies~dehaat), [AgroStar](#i27-public-digital-infrastructure-agritech-companies~agrostar), [Ninjacart](#i27-public-digital-infrastructure-agritech-companies~ninjacart), [WayCool](#i27-public-digital-infrastructure-agritech-companies~waycool) and [Agritech short cards](#i27-public-digital-infrastructure-agritech-companies~agritech-short-cards). [Short cards](#i27-public-digital-infrastructure-agritech-companies~short-cards-identity-health-and-finance-rails) for 4 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read the primer. Write where you got stuck. Each prompt names the Strategic question that answers it.

**1. ONDC has 500 million cumulative transactions but about nine million a month. Why has open commerce not become UPI, and what would you build first?** Name the wedge, not the vision. See Strategic question 1.

**2. The FASTag annual pass makes a crossing cost about Rs 15 against Rs 70 to 80 for a normal trip. Who loses, who pays, and how would you price it?** Follow the money to the toll operator. See Strategic question 2.

**3. A lending app (think Navi) loses users in KYC. Design the onboarding using Aadhaar and DigiLocker.** Start from the moment of drop-off. See Strategic question 3.

**4. DeHaat does Rs 3,010 crore of revenue and still loses money. Where would you take it?** Split input spread from output spread. See Strategic question 5.

**5. 11 crore farmers now have a farmer ID. Why is trade on e-NAM still small, and what does the ID change?** Count buyers, not farmers. See Strategic question 7.
:::

## Industry primer

### What job the industry does

**This primer covers two linked things: public digital rails that give every Indian an identity, a payment address, a document vault and a data-sharing channel at near-zero price, and agritech, which tries to earn a margin selling to farmers who are the least digitised users on those rails.**

Rails do jobs that private firms cannot do alone. Aadhaar proves who you are, DigiLocker proves what you hold, FASTag pays a road toll without a stop, GeM lets the state buy, ONDC lets any app sell to any buyer, and Agristack tries to give each farmer a verified record of land and crop. The design rule is the same each time: the state owns the registry and the protocol, private players own the product. Each rail has a pull from an anchor user (banks for Aadhaar, drivers for FASTag, ministries for GeM).

| Rail or segment | The job | Who pays | Examples | The meter a PM watches |
|---|---|---|---|---|
| Identity and credentials | Prove who you are and what you hold | Banks, fintechs, telecoms, the state | Aadhaar, DigiLocker, eSign | Authentications a day, eKYC success rate, cost per verification |
| Payments and data sharing | Move money, share financial data with consent | Merchants, lenders, banks | UPI ([payments and UPI](#i01-payments-upi)), Account Aggregator, Jan Dhan | Volume, linked accounts, consent grant rate |
| Open commerce and procurement | Match buyers and sellers across apps | Sellers, buyers, the state | ONDC, GeM, e-NAM | Orders a month, repeat rate, seller activation |
| Mobility and tolls | Pay and pass without friction | Road users, toll operators | FASTag, DigiYatra | Crossings, share of non-stop lanes, dispute rate |
| Health records | One health ID and a consent trail | The state, hospitals | ABHA and ABDM ([healthcare](#i19-healthcare-pharma)), CoWIN (history) | Records linked, facilities live |
| Agritech | Inputs, advice, output sale, farm credit | Farmers, buyers, lenders | DeHaat, AgroStar, Ninjacart, WayCool | Gross margin per farmer, repeat purchase, working capital days |

::: idea
Ask four things of any public rail or agritech product: who is the anchor user who must use it, what does one use cost and who pays, what private product can be built on it that could not be built before, and what breaks trust (a leak, a failed authentication, a missed payment). If the rail is optional and the incumbent is already good, it will stall, as ONDC retail did.
:::

### How the money works

**Public rails charge almost nothing by design, so the revenue sits at the edges: a few rupees per eKYC to the state, a small interchange slice to issuer banks, a seller fee that GeM keeps cutting, and for agritech a thin spread between buying and selling that working capital and logistics eat.**

| Rail or model | Who pays | Price or take | Where private money sits | As of |
|---|---|---|---|---|
| Aadhaar eKYC (successful) and yes/no | Banks, fintechs (KUAs) pay UIDAI | Rs 3.60 per successful eKYC, up from Rs 3.40; Rs 0.60 per yes/no or failed eKYC; telecoms have separate rates | The KUA bills the customer or absorbs it; the saving is paper KYC cost | 1 Nov 2025[^1] |
| DigiLocker | The state funds it; users pay nothing | No consumer fee found; any fee to requesting firms not confirmed <span class="badge unconfirmed">Unconfirmed</span> | Fintechs pull verified documents instead of building their own | 12 Aug 2026[^2] |
| UPI | Free to users; merchant fee a live fight | see the [payments and UPI](#i01-payments-upi) brief | PSP apps and banks | Oct 2026[^3] |
| FASTag toll | Road user pays toll; annual pass Rs 3,075 for 200 crossings | Issuer bank interchange fee set at 1% from 1 Apr 2022, down from 1.5% (current rate not confirmed <span class="badge unconfirmed">Unconfirmed</span>) | Issuer banks, tag and wallet apps | Aug 2022 and Mar 2026[^4][^5] |
| GeM | Sellers pay a transaction charge | 0.30% (from 0.50%); orders up to Rs 10 lakh free; 97% of orders pay nothing; cap Rs 3 lakh | Sellers' working capital and bid services | 7 Aug 2026[^6] |
| ONDC retail | Seller and buyer apps set fees; network fee small | Near zero against 25% to 40% platform fees at Amazon and Flipkart, per one report | Buyer apps earn on commission or ads; logistics partners earn per delivery | May 2025[^7] |
| Agri input retail (AgroStar) | Farmers | Product sales Rs 827 crore, materials Rs 567 crore, so gross spread about 31% (calculated) | Margin on seeds, crop protection, own brands | FY25[^8] |
| Agri input plus output (DeHaat) | Farmers and buyers | Revenue Rs 3,010 crore, procurement Rs 2,708 crore, so spread about 10% (calculated) <span class="badge unconfirmed">Unconfirmed</span> | Commission, private label, farmer finance | FY25[^9] |
| Fresh supply chain (Ninjacart) | Retailers, quick-commerce players | Operating revenue Rs 1,634 crore, loss Rs 256 crore | Fulfilment fees, trading spread | FY25[^10] |

Three mechanics matter. First, the state prices to adoption: GeM cut its fee from 0.50% to 0.30% and made most orders free, and NHAI cut the toll interchange fee, which banks said would reduce NETC income by 31%.[^4] A cheap rail shifts the pain to whoever depended on the fee. Second, eKYC at Rs 3.60 on 47.19 crore successful transactions in one month (Nov 2025) is at most about Rs 170 crore a month (calculated; telecom rates differ, so treat as a ceiling).[^11] Third, agritech revenue is mostly pass-through: DeHaat's output trade is about 80% of revenue, and procurement is 83% of its expenditure.[^9] Sources differ on DeHaat's FY25 result: Entrackr shows a Rs 207 crore loss, Inc42 a Rs 369 crore profit driven by non-cash fair-value gains with an operating loss near Rs 207 crore, so quote "an operating loss of about Rs 207 crore".[^12]

<figure class="chart"><figcaption><b>India agritech funding, USD million</b> <em>USD million</em><span class="cs"> <b>Agritech funding fell from a 2022 peak of $802 million to $160 million in 2025.</b> Entrackr, as of 28 Jan 2026; 2024 is calculated from the reported rise of nearly 30% over 2023 (about $231 million).[^13]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="India agritech funding, USD million (USD million)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">250</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">500</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">750</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1,000</text><text class="ax" x="102.8" y="264" text-anchor="middle">2020</text><rect class="bar s1" x="67.2" y="212.3" width="69.7" height="35.7"/><text class="vl" x="102.1" y="208.3" text-anchor="middle">155</text><text class="ax" x="204.5" y="264" text-anchor="middle">2021</text><rect class="bar s1" x="168.9" y="103.1" width="69.7" height="144.9"/><text class="vl" x="203.8" y="99.1" text-anchor="middle">630</text><text class="ax" x="306.2" y="264" text-anchor="middle">2022</text><rect class="bar s1" x="270.6" y="63.5" width="69.7" height="184.5"/><text class="vl" x="305.4" y="59.5" text-anchor="middle">802</text><text class="ax" x="407.8" y="264" text-anchor="middle">2023</text><rect class="bar s1" x="372.2" y="207.1" width="69.7" height="40.9"/><text class="vl" x="407.1" y="203.1" text-anchor="middle">178</text><text class="ax" x="509.5" y="264" text-anchor="middle">2024</text><rect class="bar s1" x="473.9" y="194.9" width="69.7" height="53.1"/><text class="vl" x="508.8" y="190.9" text-anchor="middle">231</text><text class="ax" x="611.2" y="264" text-anchor="middle">2025</text><rect class="bar s1" x="575.6" y="211.2" width="69.7" height="36.8"/><text class="vl" x="610.4" y="207.2" text-anchor="middle">160</text></svg></figure>

### Value chain and who captures value

**Value sits with whoever owns the user relationship on top of a free rail (a bank app, a lender, a mobility app) or the farmer relationship at the village centre, while the rail owner earns pennies and the middlemen in agri trade are squeezed but not removed.**

```diagram
type: tree
title: Public rails and agritech, from user to payout
tree: |
  Citizen, driver, merchant or farmer
    Identity and consent (state builds)
      Aadhaar, DigiLocker, eSign
      Consent managers under DPDP
    Money and data (state builds, private apps front)
      UPI, FASTag (NETC), Jan Dhan accounts
      Account Aggregator (consented bank data)
    Market and commerce rails
      ONDC (retail, mobility, logistics)
      GeM (public procurement)
      e-NAM (mandi trade)
    Farm data layer
      Agristack farmer ID, land and crop sown records
    Private products on top
      Fintech onboarding and lending (Navi, PhonePe, Paytm, Razorpay)
      Mobility and delivery apps (Uber, Rapido, Namma Yatri)
      Agritech (DeHaat, AgroStar, Ninjacart, WayCool)
    Payout and settlement
      Issuer and acquirer banks, NBFCs, toll operators
```

Who captures value, in one line each. The state captures reach and data, not revenue. Issuer banks and wallet apps capture the toll interchange and float <span class="badge unconfirmed">Unconfirmed</span>. A fintech captures lower KYC cost and faster lending, which is why eKYC fees of Rs 3.60 are cheap to it. A seller on GeM captures a buyer with a guaranteed payer but pays in delayed receipts. An agritech captures the input margin and credit book if it owns the village outlet (DeHaat's 8,000-plus centres is a company claim), and a farmer captures a better price only when the buyer side is deep.[^14]

### Path of a farmer's season on a DeHaat-type app, from input order to harvest sale

**The loop earns twice, on the input at sowing and on the output at harvest, and its risk sits in the credit and the unsold produce between those two moments.**

```diagram
type: flow
title: Path of a farmer from seed order to harvest sale
steps:
  - Register and verify | The farmer joins through a village centre or the app, and the platform links a farmer ID or land record where it exists.
  - Order inputs | The farmer orders seed, fertiliser and crop protection, often on credit, and the centre delivers or hands over the stock.
  - Get advice | An agronomist or app advisory flags sowing time, pests and dosage during the season.
  - Harvest and grade | The farmer harvests and the platform grades the produce for a buyer.
  - Sell and settle | A trader, processor or retailer buys the produce and the platform pays the farmer, netting off any input credit.
  - Reorder | The farmer returns for the next season if price, credit and advice worked.
```

The economics concentrate in two hops. At "order inputs" the spread is real: AgroStar kept about 31% over materials cost on product sales (calculated).[^8] At "sell and settle" it is thin: DeHaat's blended spread is near 10% (calculated), with output at about 80% of revenue.[^9] DeHaat holds Rs 78 crore of cash against Rs 1,149 crore of current assets, so working capital is the constraint.[^9] PM questions: where do farmers drop (between harvest and a firm bid), and does the farmer ID cut the cost of the credit step. Company-claimed reach: more than 14 lakh registered farmers.[^14]

### Path of a Rs 150 toll on FASTag, from tag read to the issuer bank

**A FASTag toll is a four-party payment (road user, issuer bank, acquirer bank, toll operator) that settles in minutes, and the annual pass changes it from a per-crossing sale to a prepaid subscription whose gap NHAI fills.**

```diagram
type: flow
title: Path of a Rs 150 toll from tag read to settlement
steps:
  - Approach the lane | The car reaches a toll plaza and the reader scans the FASTag on the windscreen.
  - Look up the tag | The plaza's acquirer bank checks the tag with the NETC system and finds the vehicle's issuer bank.
  - Debit the account | The issuer bank debits the linked prepaid account or the annual pass, and the barrier opens.
  - Settle | NETC settles between the issuer bank and the acquirer bank, which credits the toll operator.
  - Share the fee | An interchange fee on the toll value goes to the issuing side under NHAI rules.
  - Handle exceptions | A low balance, a blacklisted tag or a missed read becomes a double charge or an e-notice at a barrier-free plaza.
```

On a Rs 150 toll, a 1% interchange fee is Rs 1.50 (calculated from the 2022 rate, current rate not confirmed <span class="badge unconfirmed">Unconfirmed</span>). The annual pass flips the maths: Rs 3,075 over 200 crossings is about Rs 15 a crossing (calculated), against Rs 70 to 80 for a typical private vehicle trip, so a heavy user pays about 80% less.[^5][^15] NHAI reimburses operators, with a return journey paid at 1.5 times the standard toll and a cap of two one-way trips a day per plaza, at an estimated cost of up to Rs 3,000 crore a year.[^16] In barrier-free lanes about 10% of vehicles at operating plazas triggered a payment failure and an e-notice (as of July 2026), and an unpaid notice doubles after 72 hours.[^17]

<figure class="chart"><figcaption><b>FASTag annual passes issued, lakh</b> <em>lakh</em><span class="cs"> <b>The annual pass reached 1 crore users in about 13 and a half months (calculated).</b> NHAI 15 Mar 2026 (56 lakh), MoRTH reply 30 Jul 2026 (77 lakh, data to June), MoRTH 28 Sep 2026 (over 100 lakh).[^5][^18][^19]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="FASTag annual passes issued, lakh (lakh)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">25</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">50</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">75</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100</text><text class="ax" x="153.7" y="264" text-anchor="middle">15 Mar 2026</text><rect class="bar s1" x="82.5" y="119.2" width="140.8" height="128.8"/><text class="vl" x="152.9" y="115.2" text-anchor="middle">56</text><text class="ax" x="357.0" y="264" text-anchor="middle">Jun 2026</text><rect class="bar s1" x="285.8" y="70.9" width="140.8" height="177.1"/><text class="vl" x="356.2" y="66.9" text-anchor="middle">77</text><text class="ax" x="560.3" y="264" text-anchor="middle">28 Sep 2026</text><rect class="bar s1" x="489.2" y="18.0" width="140.8" height="230.0"/><text class="vl" x="559.6" y="14.0" text-anchor="middle">100</text></svg></figure>

### Market structure and shares

**There are no market shares in public rails, so read adoption and activity: identity and payments are saturated, tolls are near-universal, and the contested rails (ONDC, e-NAM, Agristack) show registrations far ahead of use.**

| Rail | Adoption or activity | As of | Read it as |
|---|---|---|---|
| Aadhaar | About 134 crore live holders; more than 17,000 crore cumulative authentications[^20] | 18 Mar 2026 | Saturated; growth is in use |
| Aadhaar use | 231 crore authentications in a month, 47.19 crore eKYC, 28.29 crore face authentications (from 12.04 crore a year earlier)[^11] | Nov 2025 | Face auth is the growth line |
| Aadhaar load | About 10 crore authentications a day, capacity planning for 25 to 30 crore; over 600 entities; Aadhaar app near 6 crore downloads[^21] | 9 Sep 2026 | Capacity is a design input |
| DigiLocker | 72.43 crore users; 5,437 document and service types (661 central, 4,776 state)[^2] | 12 Aug 2026 | Reach is high; issuance depth varies by state |
| UPI and Account Aggregator | UPI 25.47 billion transactions; AA 2.88 billion accounts enabled, 284.6 million linked, 179 data providers, 989 users[^22] | Oct 2026; 31 Mar 2026 | AA is an order of magnitude below UPI in use |
| Jan Dhan | More than 58.84 crore accounts, 32.79 crore held by women[^23] | 22 Jul 2026 | The account base under DBT |
| FASTag | 6.23 crore active users; annual pass over 1 crore; FY26 toll collection Rs 82,900 crore (a second-hand report)[^18][^24] | Jun to Sep 2026; FY26 | Near-universal on highways |
| ONDC | 500 million cumulative; 218 million in FY26; about nine million a month in June 2026; about 5 lakh sellers; mobility 56% of volume in 2025[^25][^26][^7] | Jun to Jul 2026 | Real but small, and mobility-led |
| GeM | Rs 5 lakh crore-plus GMV in FY26; Rs 20 lakh crore cumulative from 3.78 crore orders; 25.45 lakh sellers; 12.25 lakh MSEs[^27][^6] | FY26; 7 Aug 2026 | The one commerce rail that clearly works |
| ABHA and ABDM | 86.6 crore ABHA numbers, 90.7 crore records linked[^28] | 11 Mar 2026 | Numbers created, not visits made |
| DigiYatra | Over 2.4 crore app downloads, 10 crore journeys, 27 more airports to reach 65[^29] | 30 May 2026 | Opt-in, airport-led |
| e-NAM and Agristack | e-NAM 1,656 mandis, 1.80 crore farmers, 2.73 lakh traders, Rs 4.84 lakh crore cumulative trade; 11 crore farmer IDs[^30][^31] | Mar and Oct 2026 | One buyer for about 66 registered farmers (calculated) |

CoWIN is history: it ran the Covid vaccine campaign, and the lasting facts are the June 2023 data-leak episode, in which the health ministry called reports of a breach baseless and asked CERT-In to investigate.[^32] A dose total was not confirmed on the pages read. <span class="badge unconfirmed">Unconfirmed</span>

Agritech structure, FY25 unless noted:

| Player | Revenue | Result | Funding or status |
|---|---|---|---|
| DeHaat | Rs 3,010 crore, up 12.5% | Operating loss about Rs 207 crore; EBITDA margin -5.78%; Q1 FY26 EBITDA profit claimed at Rs 5 to 10 crore[^14] | $230 million raised, valuation over $700 million (third-party figure) |
| Ninjacart | Rs 1,634 crore, down about 19% | Loss Rs 256 crore; targets profit in FY27[^10] | Dropped low-margin lines for fulfilment |
| AgroStar | Rs 853 crore, up 14.2% | Loss Rs 143.5 crore, down 56% | $30 million round led by Just Climate, 20 Nov 2025[^33] |
| WayCool | Rs 1,251 crore in FY23 (one report; another says Rs 1,600 crore) | FY23 loss about Rs 686 crore; later FY not confirmed <span class="badge unconfirmed">Unconfirmed</span> | 200-plus layoffs reported 26 Jul 2024[^34] |
| BigHaat | Rs 1,100 crore | EBITDA profitable (reported) | Not confirmed |

Sector funding: about $2 billion across 253 deals from 2020 to 2025, with Otipy, Fraazo and Deep Rooted closed and Ninjacart, DeHaat and WayCool described as stalled.[^13] Profit sits in niche, capital-light models: Arya.ag Rs 34 crore profit and Nutrifresh Rs 14 crore on Rs 145 crore.[^13]

Full breakdowns: [Aadhaar](#i27-public-digital-infrastructure-agritech-companies~aadhaar), [DigiLocker](#i27-public-digital-infrastructure-agritech-companies~digilocker), [CoWIN](#i27-public-digital-infrastructure-agritech-companies~cowin), [ABDM and ABHA](#i27-public-digital-infrastructure-agritech-companies~abdm-and-abha), [ONDC](#i27-public-digital-infrastructure-agritech-companies~ondc), [FASTag](#i27-public-digital-infrastructure-agritech-companies~fastag), [DigiYatra](#i27-public-digital-infrastructure-agritech-companies~digiyatra), [GeM](#i27-public-digital-infrastructure-agritech-companies~gem-government-e-marketplace), [DeHaat](#i27-public-digital-infrastructure-agritech-companies~dehaat), [AgroStar](#i27-public-digital-infrastructure-agritech-companies~agrostar), [Ninjacart](#i27-public-digital-infrastructure-agritech-companies~ninjacart), [WayCool](#i27-public-digital-infrastructure-agritech-companies~waycool) and [Agritech short cards](#i27-public-digital-infrastructure-agritech-companies~agritech-short-cards). [Short cards](#i27-public-digital-infrastructure-agritech-companies~short-cards-identity-health-and-finance-rails) for 4 more.

### Rules and regulators

**The binding rules are the Aadhaar framework (shaped by the Supreme Court's privacy rulings), the DPDP Act and Rules, NHAI and NPCI toll rules, and scheme-level government orders for GeM, ONDC and Agristack; the big pending items are the main DPDP duties in May 2027 and satellite tolling.**

Status tags: LAW (in force), GUIDANCE, PENDING, VERIFY.

| Rule | What it says | Who is hit | Status as of 25 Nov 2026 |
|---|---|---|---|
| Aadhaar Act 2016 and Supreme Court limits | The Court struck down Section 57, which let private firms use Aadhaar by contract; the Feb 2025 Aadhaar Authentication for Good Governance amendment rules let private entities authenticate "in the public interest" through a ministry approved by MeitY on UIDAI's recommendation[^35] | Banks, fintechs, e-commerce, travel, health firms | LAW; a challenge to the 2019 voluntary-authentication amendment is pending |
| UIDAI fee circular 15 of 2025 | eKYC Rs 3.60, yes/no Rs 0.60, revised every 24 months with CPI[^1] | Every KUA | LAW from 1 Nov 2025 |
| DPDP Act 2023 and Rules 2025 | Consent manager framework from 13 Nov 2026 (net worth at least Rs 2 crore); data principal rights, fiduciary duties and Board penalties from 13 May 2027; verifiable parental consent under 18[^36] | Every app handling personal data | LAW in phases; government exemptions not detailed on the pages read <span class="badge unconfirmed">Unconfirmed</span> |
| National Highways Fee Rules 2008 and NHAI circulars | At least 60 km between plazas in a direction; annual pass Rs 3,075 from 1 Apr 2026; e-notice doubles after 72 hours[^18] | Operators, issuer banks, drivers | LAW; satellite tolling PENDING with no decision |
| GeM terms | Transaction charge 0.30%, orders up to Rs 10 lakh free, cap Rs 3 lakh[^6] | Sellers | In force; seller complaints not researched <span class="badge unconfirmed">Unconfirmed</span> |
| Digital Agriculture Mission | Rs 2,817 crore outlay approved 2 Sep 2024; Agristack farmer ID target date 31 Mar 2027[^31] | Lenders, insurers, agritech | In force; ID is not mandatory for most benefits on the pages read <span class="badge unconfirmed">Unconfirmed</span> |
| ONDC network policy | Participants follow network rules; one report flags DPDP gaps on damages and data transfers[^7] | Apps, sellers | GUIDANCE and contract |

PM implications: the consent clock means onboarding flows need a consent log by May 2027; a fee that is cut by the state (GeM, interchange) is a revenue assumption you cannot hold; and any product that stores Aadhaar data invites the Section 57 argument.

### The last 24 months

**Since late 2024 the rails matured in use (face authentication, annual pass, barrier-free tolling, 11 crore farmer IDs) while the commerce rails split: GeM kept growing and ONDC retail stalled.** <span class="badge unconfirmed">Unconfirmed</span>

- **13 to 14 Nov 2026, DPDP consent managers.** The framework took effect and the Board portal opened, which touches Razorpay, PhonePe, Cred and Navi onboarding and consent flows.[^36]
- **9 Sep 2026, UIDAI face authentication SDK.** Partners can run face authentication on their own servers and serve Indians abroad, which lowers latency and cost for PhonePe, Razorpay and Navi style onboarding.[^21]
- **Nov 2025, Uber Direct on ONDC.** A delivery product from Uber went live on the network.[^26]
- **2024 to 2025, Paytm and PhonePe step back from ONDC retail.** Paytm removed the ONDC shopping icon and PhonePe's Pincode exited.[^7]

Sector and company events, newest first.

- **23 Oct 2026.** 11 crore Agristack farmer IDs, five months ahead of the 31 Mar 2027 target.[^31]
- **28 Sep 2026.** FASTag annual pass passes 1 crore holders.[^19]
- **17 Aug 2026.** Six barrier-free plazas have processed 1.1 crore vehicles and Rs 147 crore in tolls since 1 May.[^17]
- **7 Aug 2026.** GeM crosses Rs 20 lakh crore cumulative GMV; ONDC reports 500 million cumulative transactions in July.[^6][^25]
- **18 Mar 2026.** UIDAI reports about 134 crore live Aadhaar holders.[^20]
- **26 Dec 2025.** Ninjacart reports FY25 revenue down to Rs 1,634 crore and a Rs 256 crore loss.[^10]
- **1 Nov 2025.** Aadhaar eKYC fee rises to Rs 3.60.[^1]
- **30 Oct 2025.** DeHaat FY25: revenue above Rs 3,000 crore, growth of 11% its lowest in recent years.[^12]
- **15 Aug 2025.** FASTag annual pass launches at Rs 3,000.[^5]
- **Feb 2025.** Aadhaar authentication opened to private entities in the public interest.[^35]
- **2 Sep 2024.** Cabinet approves the Digital Agriculture Mission, Rs 2,817 crore.[^31]

### India versus global

**India built public rails for scale and left use to the market, which gave it the fastest consumer rollouts (Aadhaar, UPI) and the same open question everywhere: whether a state protocol can make a private market work (ONDC) rather than just move money.**

| Country or bloc | The rail | A fact | As of |
|---|---|---|---|
| India | Aadhaar and UPI | 134 crore holders; UPI 25.47 billion transactions in a month[^20] | Mar and Oct 2026 |
| Brazil | Pix, central-bank run | 55.2% of all payments and about 44 billion transactions in H1 2026; the US listed Pix among complaints behind a tariff[^37] | H1 2026 |
| Estonia | X-Road data exchange | 2.2 billion transactions a year; links public and private systems[^38] | Undated page |
| EU | Digital identity wallet | Deadline 24 Dec 2026 for every state; 24 of 27 expected to miss it[^39] | 16 Sep 2026 |
| MOSIP exports | Open-source national ID platform from IIIT Bangalore | 29 countries signed MoUs; Morocco first, Nigeria brownfield[^40] | 11 Feb 2026 |
| United States | No national digital ID or state-run payment rail | Identity and payments are private and fragmented (no figure) | n/a |

Three differences. India's rails are state-owned protocols with private front-ends; Pix is run by the central bank and also took over a majority of payments, so India's lead is in how early and cheaply it built, not in being the only one. The EU is behind India on delivery but ahead on privacy architecture, which is where DPDP is heading. And ONDC's early cross-border test (a Singapore buyer sourcing tea) shows exports are a possibility, not a number.[^25] Singapore's own identity rail was not researched here. <span class="badge unconfirmed">Unconfirmed</span>

### Open fights and where moats are real or weak

**A moat on a public rail is real where the rail is mandatory-adjacent and free (Aadhaar, UPI, FASTag), and weak where the rail competes with an incumbent that is already convenient (ONDC retail, e-NAM), so the moat for a PM sits in the product on top.**

| Fight | Moat view | Evidence |
|---|---|---|
| ONDC against Amazon, Flipkart and quick commerce | Weak in retail, real in mobility and logistics | Retail orders fell from 6.5 million in Oct 2024 to 4.6 million in Feb 2025; mobility 56% of volume[^7] |
| Aadhaar eKYC against alternatives (video KYC, DigiLocker pulls) | Real: lowest cost and highest reach | Rs 3.60 per eKYC; 47.19 crore in a month[^11] |
| FASTag annual pass against per-trip tolls | Real for users; a fiscal question for NHAI | Up to Rs 3,000 crore a year of reimbursement estimated[^16] |
| Barrier-free tolling against plazas | Early: unpaid-toll friction | About 10% of vehicles at operating plazas generate e-notices[^17] |
| GeM against private B2B marketplaces | Real: the state is the buyer | Rs 20 lakh crore cumulative; 97% of orders free[^6] |
| Account Aggregator against screen-scraping and bureau data | Mixed: big enabled base, small active use | 2.88 billion accounts enabled versus 284.6 million linked[^22] |
| DeHaat and AgroStar against village retailers | Weak: spread thin, credit heavy | Gross spread about 10% for DeHaat (calculated)[^9] |
| Capital-light agritech against asset-heavy | Real so far | Arya.ag Rs 34 crore profit; Otipy and Fraazo closed[^13] |

The pattern: a rail wins when someone is forced or paid to use it, and loses when the user must change a habit for a benefit the incumbent already gives.

### What PMs in this industry worry about

**A rail PM worries about trust and capacity first, because a leak or an outage hits a billion people, then about whether anyone uses what was built, and an agritech PM worries about working capital and the season.**

- **Privacy and leaks.** The CoWIN episode in June 2023 showed how fast a credibility problem starts, even when the government calls reports baseless.[^32] DigiYatra's stance is that passenger data stays encrypted on the user's own device.[^29]
- **Capacity and failure.** Aadhaar handles about 10 crore authentications a day and is planning for 25 to 30 crore, so a failed authentication is a product problem, not an edge case.[^21]
- **Price changes by the state.** GeM's fee cut and NHAI's interchange cut each hit a partner's revenue overnight.
- **Registration is not use.** 86.6 crore ABHA numbers and 11 crore farmer IDs say little about visits or loans.[^28]
- **Incentives that fade.** ONDC cut incentives from Rs 2.5 crore to Rs 30 lakh per app in late 2024 and retail orders fell.[^7]
- **Working capital and seasons (agritech).** DeHaat holds Rs 78 crore cash against Rs 1,149 crore of current assets, and sells in crop cycles.[^9]
- **Exclusion.** Women are 26% of registered farmers and tenants barely appear (28,680 registered across five states), so a credit product built on farmer ID misses them.[^31]

### Metrics that matter

**A rail runs on adoption and success rate (how many use it and how often it works), and an agritech runs on gross margin per farmer and working-capital days; registrations and downloads are vanity unless they convert to repeat use.**

```diagram
type: tree
title: Driver tree for a public rail product and an agritech
tree: |
  North star: repeat, successful use by the people the rail was built for
    Public rail (identity, toll, commerce)
      Reach
        Registered users and active users in a month
      Success rate
        First-attempt authentication or payment success
        Time to complete (a sub-2-minute KYC is the stated aim)
      Depth
        Transactions per active user
        Share of non-stop or app-based flows
      Trust
        Complaints, disputes, e-notices, consent withdrawals
    Agritech
      Revenue = farmers x orders x basket
        Active farmers per village centre
        Repeat input purchase per season
      Margin
        Input spread and private-label share
        Output spread net of logistics
      Capital
        Credit given and repaid at harvest
        Working-capital days
```

| Metric | What it tells you | Latest figure | Source |
|---|---|---|---|
| Authentications a day | Load and use | About 10 crore a day |[^21] |
| Face share of authentication | Mix shift | 28.29 of 231 crore, about 12% (calculated) |[^11] |
| Annual pass share | Subscription take-up | About 33% of electronic car, jeep and van toll transactions |[^18] |
| ONDC monthly transactions | Network activity | About nine million (June 2026) |[^25] |
| GeM MSE share of orders | Inclusion | 68% of orders, 47.1% of GMV (FY26) |[^27] |
| Gross spread (agritech) | Whether the model can pay for logistics | DeHaat about 10%; AgroStar about 31% (calculated) |[^8] |

### Strategic questions the industry faces

1. ONDC has about nine million transactions a month against UPI's 25 billion. Which wedge should it back, and what would you stop doing? (strategy)
2. The FASTag annual pass costs about Rs 15 a crossing and NHAI funds the gap. How would you price and structure it? (pricing)
3. Design a sub-two-minute KYC for a lending app (Navi, PhonePe) using Aadhaar face authentication and DigiLocker. (design)
4. DPDP consent managers are live. Should a payments company such as Razorpay or PhonePe register one, partner or ignore it? (strategy)
5. DeHaat has Rs 3,010 crore of revenue and a thin spread. Where should it focus: inputs, outputs or farm credit? (strategy; agritech)
6. 11 crore farmers have a farmer ID. Design a seasonal credit product for a small farmer on top of it. (design; agritech)
7. e-NAM has 1.80 crore farmers but only 2.73 lakh traders. Diagnose why trade stays small and what to change. (RCA)

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. ONDC wedge (strategy).**
- *Way in.* The test is whether you pick a wedge with real pull instead of defending a vision. Stance: back mobility and logistics, not food or grocery retail.
- *Breaks down with.* Network value = buyer apps x seller apps x repeat rate.

**Q2. FASTag annual pass pricing (pricing).**
- *Way in.* The pass is a subscription with a hidden subsidy, so the test is who funds it. Stance: keep it, tier it by use.
- *Breaks down with.* Net toll per crossing = pass price / crossings used, versus the per-trip fee.

**Q3. Sub-two-minute KYC (design).**
- *Way in.* The test is a concrete user and a drop-off point. Stance: face authentication first, DigiLocker for documents, OTP as fallback.
- *Breaks down with.* Funnel: consent, authenticate, fetch documents, verify, decide.

**Q4. Consent manager (strategy).**
- *Way in.* The test is seeing that a consent manager is accountable to the user, which clashes with selling. Stance: integrate first, register only with a clear role.
- *Breaks down with.* Consent value = grants x reuse across firms, minus handling cost.

**Q5. DeHaat focus (strategy).**
- *Way in.* The test is separating spread by activity. Stance: grow inputs and services, trade output only against a buyer contract.
- *Breaks down with.* Contribution = spread minus logistics minus credit loss.

**Q6. Seasonal farm credit on farmer ID (design).**
- *Way in.* The test is a specific farmer and a repayment source. Stance: lend in inputs, repay at harvest sale.
- *Breaks down with.* Limit = acreage x input cost per acre x advance share.

**Q7. e-NAM diagnosis (RCA).**
- *Way in.* The test is a structured cut, not a guess. Stance: the buyer side is thin.
- *Breaks down with.* Trade = buyers x bids per buyer x lots per bid.

### Feature and product stack {fold}

**Every product in this industry does one of four jobs: it proves who you are (Aadhaar, DigiLocker, ABHA, farmer ID), it moves money or access on a public rail (FASTag, DigiYatra, ONDC, GeM, e-NAM), it sells inputs and advice to a farmer (DeHaat, AgroStar), or it moves produce from farm to buyer (Ninjacart, WayCool); the PM question is always who pays when the rail is free and the private layer must earn a margin on top.**

Each line gives what the feature does, who launched it and when, limits and numbers with chips, and the PM question it raises. Data is as of 25 Nov 2026 unless a line gives its own date. Where the research opened no source the line carries no number and is marked. UPI is the [payments and UPI](#i01-payments-upi) brief, lending and credit are the [banking and lending](#i17-banking-lending-cards) brief, health records and pharmacies are the [healthcare](#i19-healthcare-pharma) brief, DigiYatra as travel is the [travel](#i20-travel-hospitality) brief, FASTag as a vehicle product is the [auto and EV](#i22-auto-ev-energy) brief, supply chain is the [retail and FMCG](#i23-retail-fmcg-supply-chain) brief.

#### Identity and credentials

- **Aadhaar biometric and OTP authentication.** UIDAI (the Unique Identification Authority of India) lets a registered entity confirm a person by fingerprint, iris, face or OTP. About 134 crore live Aadhaar holders and more than 17,000 crore cumulative authentications at 18 Mar 2026.[^20] The UIDAI dashboard shows 19,050.81 crore authentications labelled FY 2025-26 and 513 authentication user agencies, which cannot be a single-year figure beside the cumulative 17,000 crore; it is read here as cumulative and flagged.[^41] <span class="badge unconfirmed">Unconfirmed</span> PM question: what is the success rate for a manual labourer whose fingerprints have worn away, and what is the fallback.
- **Aadhaar eKYC.** The user consents once and the holder's name, address, date of birth and photo come back to the requesting entity as a signed record. 47.19 crore eKYC transactions in Nov 2025, up more than 24 percent on Nov 2024.[^11] PM question: eKYC replaces a branch visit, so what does a lender do when the name on Aadhaar does not match the PAN.
- **Aadhaar face authentication.** The user's face is matched against the Aadhaar photo with an AI and ML model on a phone; no fingerprint device is needed. 28.29 crore face transactions in Nov 2025 against 12.04 crore a year earlier, and about 60 percent of pensioner digital life certificates that month used it.[^11] On 9 Sep 2026 UIDAI announced a face authentication SDK that lets institutions run checks on their own servers.[^21] PM question: what liveness and spoof checks stop a photo of a photo.
- **Offline verification and the new Aadhaar app.** The app, launched 28 Jan 2026, lets a holder show verified age or ID without sharing the Aadhaar number; it holds up to five family profiles, even for people with no phone.[^42] UIDAI approved a rule in Dec 2025 requiring entities such as hotels and event organisers to register before verifying, to end photocopies of Aadhaar cards.[^43] Aadhaar app downloads were near 6 crore by Sep 2026.[^21] PM question: a verifier who stores nothing has no logs, so who handles a dispute.
- **Masked Aadhaar and the virtual ID.** The holder shares a number with the first digits hidden, or a temporary 16 digit virtual ID, so a vendor never holds the full number. UIDAI introduced both in 2018, from general knowledge; the research opened no UIDAI page for the dates or digit counts. <span class="badge unconfirmed">Unconfirmed</span> PM question: does masking lower fraud if the vendor can still link records on name and date of birth.
- **DigiLocker issued documents.** A government cloud wallet where an issuer (CBSE, a state transport department, a university) pushes a document that the holder shares with a verifier. 72.43 crore registered users, 72.86 crore document access transactions and 5,437 document types (661 Central, 4,776 State) at 31 Jul 2026; the UMANG service app had 11.66 crore users and 798 crore transactions.[^2] A search turned up no count of documents issued, so this page gives none. PM question: registered users are 72 crore but access transactions are about 1 per user, so what makes a user come back.
- **Aadhaar-seeded flows (DBT and eKYC for welfare).** PM-KISAN pays Rs 2,000 three times a year; the 22nd instalment on 13 Mar 2026 sent Rs 18,640 crore to 9.32 crore families. eKYC is mandatory, by a face-authentication app, OTP or fingerprint at a Common Service Centre, and payments are held where several family members claim.[^44] PM question: a withheld payment is the exclusion cost of a clean list, so who sees the reason and who fixes it.
- **Agristack farmer ID.** A state-run farmers registry (with geo-referenced village maps and a crop-sown registry) that gives each farmer a number. 8.48 crore farmer IDs at 4 Feb 2026, and a Digital Crop Survey in 604 districts covering 28.5 crore plots in Kharif 2025.[^45] Later headlines say 10.31 crore, 10.33 crore (Aug 2026) and 11 crore (Oct 2026) farmer IDs; only the headlines were read. <span class="badge unconfirmed">Unconfirmed</span> PM question: the ID is a rail, so which private product (credit, insurance, input subsidy) will make a farmer want one.
- **CoWIN vaccination certificate.** The 2021 vaccine booking app issued a QR certificate that sat in DigiLocker and Aarogya Setu; the research opened no 2026 source on dose counts or the 2023 data-leak reports, so this page gives no number. <span class="badge unconfirmed">Unconfirmed</span> PM question: a one-time rail with no ongoing job, so what survives it? See ABHA and the [healthcare](#i19-healthcare-pharma) brief.

#### Payments, toll and travel rails

- **FASTag.** A UHF RFID sticker on the windscreen debits a prepaid account at a toll plaza. 6.23 crore active users at June 2026.[^18] NHAI (National Highways Authority of India) and IHMCL run the rail; issuer banks sell the tag. PM question: the bank earns issuer fees and float, so what does a bank do when the pass cuts the per-trip fee.
- **FASTag annual pass.** Launched 15 Aug 2025 for non-commercial cars, jeeps and vans: Rs 3,075 pays for one year or 200 toll-plaza crossings, whichever comes first. Over 1 crore passes by 28 Sep 2026 and about 1,150 fee plazas covered.[^19] 77 lakh passes and nearly 63 crore pass-linked transactions at June 2026, about 33 percent of electronic car, jeep and van toll transactions.[^18] PM question: average use is below the cap, so who pays for the gap (see the unit-economics section).
- **FASTag KYV removal.** From 1 Feb 2026, new car FASTags skip the post-issue Know Your Vehicle check; vehicle details are checked against the VAHAN database before activation, and KYV runs only after a complaint.[^46] PM question: friction fell for honest users, so what fraud rate did NHAI accept.
- **Non-FASTag penalty tolling.** From 15 Nov 2025 a vehicle without a valid FASTag pays 1.25 times the fee by UPI or 2 times in cash.[^47] PM question: a price nudge that pushes people to a rail, and a UPI-at-toll flow that must work at highway speed.
- **Multi-lane free flow (MLFF) and satellite tolling.** Cameras and ANPR (automatic number plate recognition) read the plate and the tag with no barrier. 17 plazas approved, 5 operational and 104 identified at July 2026; no final decision on GNSS (satellite) tolling, and an expert committee asked for more discussion.[^18] PM question: free flow moves the enforcement problem from the plaza to the back office.
- **DigiYatra face boarding.** A passenger registers once with Aadhaar and a selfie, then walks through airport gates by face. Over 2.4 crore app downloads and over 10 crore journeys at 30 May 2026, 27 more airports to reach 65 by 2027, average entry time down from 15 to 5 seconds, and data held on the passenger's device.[^48] Downloads are not users, so this page gives no active-user figure. PM question: consent is the product, so how does a traveller who declines get the same speed. The [travel](#i20-travel-hospitality) brief.
- **UPI and UPI-linked rails.** UPI ([payments and UPI](#i01-payments-upi)) is the payment layer beneath FASTag top-ups, ONDC checkout and PM-KISAN credits; no UPI figure is added here.
- **Account Aggregator (AA) consent flow.** A regulated intermediary lets a person share bank, tax or fund data with a lender after a consent click. 17 operational AAs, 176 data providers and 1,076 data users live, 197.2 crore consents raised and 49.3 crore fulfilled (about 25 percent, calculated) in the Sahamati June 2026 edition.[^49] The page printed "2887+ million accounts enabled" and "1972+ million consents raised"; million is converted to crore here, and the unit of the first figure is unclear. <span class="badge unconfirmed">Unconfirmed</span> PM question: three quarters of consents never turn into data, so where does the funnel break.

#### Open commerce and procurement

- **ONDC buyer apps and seller apps.** ONDC (Open Network for Digital Commerce) lets any buyer app show any seller's catalogue under the Beckn protocol. 218 million transactions in FY 2025-26, over 500 million cumulative by July 2026, but close to 9 million a month in June 2026; the source does not reconcile 218 million a year (about 18 million a month, calculated) with 9 million.[^25][^26] Around 500,000 sellers in about 1,000 cities (same cross-border source, June 2026). PM question: which buyer app owns the customer and who pays for repeat orders.
- **ONDC mobility and ticketing.** Metro and bus tickets, plus cab rides. Over 300,000 metro and bus tickets a day on 25+ buyer apps, 9 metros, 21 cities with bus ticketing; Bharat Taxi in 7 cities.[^26] A separate source says over 370,000 journeys a day on 35+ apps in June 2026.[^25] PM question: tickets are low-value and high-frequency, so is this the real volume engine.
- **ONDC logistics and FIFO.** Hyperlocal and small-fleet delivery for sellers. 50,000+ delivery executives in 250+ cities, 25 percent of logistics orders through FIFO (the first-in first-out matching of riders), first FIFO order Aug 2025, Uber Direct live Nov 2025; rider pickup time cut from 15 to under 6 minutes (network claims).[^26] PM question: lower rider wait is a cost win, so who captures it, the seller or the rider.
- **ONDC credit and investments.** Loans through the network: Rs 218 crore in the first year since May 2025, 5 percent to new-to-credit borrowers; 28 of 50 AMCs live, about 46,000 investors, Rs 99.3 crore invested.[^26] See the [wealth and insurance](#i18-wealth-insurance-crypto) brief. PM question: Rs 218 crore is small against bank-scale lending, so is credit a feature or a niche.
- **ONDC kirana and DigiDukaan.** Online catalogue and distributor ordering for small stores: 10,000+ kiranas at launch in March 2026, 13,000+ in Hyderabad and Jaipur by Aug 2026.[^26][^25] PM question: the kirana is the supply side, so what does a Rs 250 a month enablement cost buy (the network says Rs 200 to 250 today, to zero with DigiDukaan; brand claim).
- **ONDC agriculture (Amazing India).** 800+ sellers, 8 aggregators, 1,500+ FPOs and 7 warehouses.[^25] PM question: FPOs sell staples at thin margin, so what is the order frequency.
- **GeM bidding and reverse auction.** GeM (Government e-Marketplace) lets a government buyer buy from a catalogue, run a bid, or run a reverse auction (sellers lower price live). Purchases up to Rs 25,000 can be made directly; above that, bidding or price comparison is needed.[^50] FY26 GMV was Rs 5.03 lakh crore, down 7.4 percent from Rs 5.43 lakh crore; MSEs placed 68 percent of orders and 47.1 percent of GMV (same source). PM question: GMV fell while orders to small sellers rose, so whose orders shrank.
- **GeM new tools.** Other-currency tendering, ML catalogue validation, real-time anomaly analytics (same Zeebiz source). PM question: a rail that polices fake catalogues is a trust product.

#### Health

- **ABHA (Ayushman Bharat Health Account).** A 14 digit health ID that links a person's records across providers. Over 93 crore ABHA accounts and over 104 crore records linked at 6 Jul 2026.[^51] the [healthcare](#i19-healthcare-pharma) brief holds the product view. PM question: 93 crore IDs against 104 crore records is about 1.1 records per ID (calculated), so the ID exists but the record layer is thin.
- **ABDM consent manager and Scan and Share.** The research opened no source with 2026 figures for either; they are named so you can place them. <span class="badge unconfirmed">Unconfirmed</span>

#### Agriculture inputs, advisory, output and finance rails

- **DeHaat Kisan app and hubs.** DeHaat (founded 2012) sells seeds, fertiliser and crop-protection products, gives advice, and buys produce through hub-and-spoke centres. FY25 revenue was split output about Rs 2,392.7 crore and input about Rs 606.7 crore; FY26 operating revenue Rs 2,715 crore, down about 9.8 percent.[^52] A search turned up no hub or farmer count, so this page gives none. PM question: output trading is 80 percent of revenue, so is the app an input business or a trading business.
- **AgroStar advice and e-commerce.** AgroStar gives farmers phone and app advice and sells inputs, with deliveries to the village. FY25 operating revenue Rs 853 crore, up 14.2 percent; loss Rs 143.5 crore, down 56 percent; product sales 97 percent of revenue.[^8] It raised $30 million in a round reported in 2025 and 2026.[^13] PM question: advice is free to the farmer, so how does it turn into a sale and a repeat sale.
- **Ninjacart retail and Agri-OS.** Ninjacart moves produce from farmers to retailers and, now, to quick-commerce and institutional buyers; the company says the core fulfilment business grew over 100 percent and is operationally profitable (company claim). FY25 operating revenue Rs 1,634 crore, down from Rs 2,007 crore, and loss Rs 256 crore, with the profit target moved to FY 2026-27.[^10] The research opened no source on a software product named Agri-OS, so none is described. <span class="badge unconfirmed">Unconfirmed</span> PM question: after dropping low-margin lines, is Ninjacart a logistics business with a farmer-supply moat.
- **WayCool.** A fresh produce and staples supplier to retailers, restaurants and institutions. It has raised about $307 million at a reported valuation around $700 million; the research opened no current-year revenue source.[^13] <span class="badge unconfirmed">Unconfirmed</span> PM question: why is a $700 million valuation unchanged since the funding winter.
- **e-NAM (electronic National Agriculture Market).** An online trading screen over state mandis. 1,656 mandis, over 1.80 crore farmers, 2.73 lakh traders, 4,724 FPOs and Rs 4.84 lakh crore cumulative trade at March 2026, in 10 years.[^30] PM question: Rs 4.84 lakh crore over ten years is about Rs 48,000 crore a year (calculated), a small slice of India's farm trade, so what keeps traders off the screen.
- **Fertiliser subsidy via DBT.** Farmers buy at a controlled retail price; the state pays the maker. Budget estimate for 2026-27 is Rs 1.71 lakh crore and is likely to be exceeded as import costs rise; Kharif 2026 P and K subsidy is Rs 41,534 crore, up about 12 percent.[^53][^54] PM question: a fixed farm-gate price means an input marketplace cannot compete on price, only on service and credit.
- **Namo Drone Didi.** 15,000 drones for women self-help groups with an outlay of Rs 1,261 crore for 2023-24 to 2025-26; only 500 distributed at Feb 2026.[^45] PM question: 500 of 15,000 is the adoption gap, so is the drone or the operator the bottleneck.
- **Short-card items.** Aarogya Setu, Jan Dhan, Samagra: not researched in this part, no figures given. <span class="badge unconfirmed">Unconfirmed</span>

### Who the platform serves {fold}

**The rails are built for the median adult with a phone, a bank account and a fingerprint; the people they fail are the poorest, the oldest, the offline and the unregistered, and each failure shows up as a withheld payment, a rejected tag or a blocked boarding gate.**

Each line gives what the segment needs, where it is excluded, and a number where the research opened one. Data is as of 25 Nov 2026.

| Segment | What it needs | Where it is excluded | Number |
|---|---|---|---|
| Citizens (general) | Identity once, reuse everywhere | Name or date mismatch between Aadhaar, PAN and school records; OTP fails with no mobile link | 134 crore live Aadhaar holders, 18 Mar 2026[^20] |
| Kids and teens | A parent-linked ID, age proof | DPDP needs parent consent under 18; app lets one holder carry up to 5 profiles | 5 profiles per app[^42] |
| Gen Z | Instant KYC, UPI, ticket in one tap | Age checks for social media and gaming now lean on Aadhaar app | age verification feature, Jan 2026 (same source) |
| Seniors | Pension proof without a queue | Fingerprints fade; face auth fixes this but needs a smartphone | about 60 percent of pensioner life certificates by face, Nov 2025[^11] |
| Women | Own ID, own bank account, own phone | Shared family phones; 70,069 Common Service Centres run by women entrepreneurs | 70,069 of 4,07,122 centres, June 2026[^2] |
| Rural, Tier 2 and 3 | Local-language, low-data, assisted service | Connectivity; the assisted channel is the Common Service Centre | 4,07,122 centres at Gram Panchayat level (same source) |
| Feature-phone users | USSD or voice flows | App-based rails (DigiLocker, DigiYatra, ONDC apps) assume a smartphone | no sourced feature-phone count <span class="badge unconfirmed">Unconfirmed</span> |
| Migrants | Portable ration, health, bank ID | State-run registries; address on Aadhaar is the home village | no sourced figure <span class="badge unconfirmed">Unconfirmed</span> |
| Farmers: marginal and small | Inputs on credit, MSP or mandi access, DBT | Fragmented land records, tenant farmers with no title, farmer ID needs land record | 8.48 crore farmer IDs, Feb 2026[^45] |
| Farmers: large | Mandi price discovery, export | Few exclusions; they are the early users of apps | not sourced |
| FPOs | Aggregation, warehouse, credit | Compliance cost; thin margins | 4,724 FPOs on e-NAM[^30] |

Two more segments are the payers, not the users. Kirana stores and MSMEs pay with time: ONDC says 10,000+ kiranas joined DigiDukaan at launch and a brand pays Rs 200 to 250 a month to digitise each one (network claim).[^26] Government buyers pay with a budget: 1.5 lakh buyer organisations on GeM, and over 11 lakh registered MSE sellers who placed 68 percent of FY26 orders.[^50] Enterprises pay for the rails directly: about 513 authentication user agencies on the UIDAI dashboard, each paying per transaction (fee in the rules section).[^41]

Three exclusion modes repeat across products:
- **Biometric failure.** Worn fingerprints and old irises fail; face authentication is the stated fix, and it grew about 135 percent in a year (28.29 crore against 12.04 crore, calculated).[^11]
- **Name and record mismatch.** A cleaner list means held payments: PM-KISAN holds payment where several family members claim.[^44]
- **Digital literacy and connectivity.** The assisted channel (Common Service Centres) exists because the app route fails; a search turned up no study of app failure rates, so this page gives none. <span class="badge unconfirmed">Unconfirmed</span>

### Model P&Ls {fold}

**Three models earn in this industry, and each fails at a different line: a full-stack agri marketplace earns a thin trading margin, a produce supply chain earns more but burns it on people and network, and a participant on a public rail earns a small fee because the state set the price of access.** The P&Ls below are representative, not any one company's accounts. Each says which lines are sourced and which are assumption. Filing figures come from press summaries of Registrar of Companies accounts, so line labels follow the press.

#### Agri input plus output full-stack marketplace (proxy: DeHaat FY25; unit: Rs 100 of operating revenue)

**DeHaat keeps about Rs 10 of every Rs 100 it sells after paying for inputs and produce, and employees, freight and other costs take Rs 18.23 (calculated), so the full stack lost Rs 6.88 per Rs 100 in FY25 before a non-cash gain; the model is a trading spread of about 10 percent asked to fund a village network.**

Unit and base: Rs 100 of FY25 consolidated operating revenue, Rs 3,009.9 crore, which is gross sales and not commission[^55][^9]. Agri-input sales were Rs 606.7 crore (20.2%, calculated) and output linkage Rs 2,392.7 crore (79.5%, calculated)[^55]. Procurement was Rs 2,708 crore, 83% of total expenditure of Rs 3,257 crore, and the EBITDA margin was minus 5.78%[^9]. Employee cost was Rs 174.9 crore (FY24 Rs 206.8 crore) and transport and freight Rs 112.7 crore (FY24 Rs 79.6 crore)[^55]. The other expenses line is a balancing figure (calculated) and includes finance cost, depreciation, marketing and any credit losses, none of which the press summaries itemise.

The sources disagree on cost of goods: Inc42 shows Rs 2,865.3 crore, a 4.8% gross margin (calculated). Entrackr's Rs 2,708 crore is used because it ties to the 83% share of expenditure <span class="badge unconfirmed">Unconfirmed</span>. Reported consolidated profit of Rs 369 crore is not an operating result: it includes a Rs 576.1 crore non-cash fair-value gain on preference shares, so the loss without it is about Rs 207 crore[^55]. The latest year is worse: FY26 operating revenue fell 9.8% to Rs 2,715 crore and the net loss rose to Rs 224 crore from Rs 201 crore (reported 2 Nov 2026)[^56].

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Operating revenue (gross sales)** | **Rs 100.00** | **100.0%** | Input volume x price plus output tonnes moved x sale price; output is booked gross, so revenue moves with commodity prices and volumes | Rs 3,009.9 crore, FY25[^55] |
| Procurement of agri materials and produce | -Rs 89.97 | -90.0% | Farm-gate price or supplier price x quantity; moves with commodity prices, so the spread is what matters | Rs 2,708 crore[^9] |
| **Gross margin** | **Rs 10.03** | **10.0%** | Input share x input margin + output share x trading margin | Sales less procurement (calculated); Inc42 cost basis gives Rs 4.80[^55] |
| Employee benefits | -Rs 5.81 | -5.8% | Field agents and centre staff x pay; mostly fixed per village cluster | Rs 174.9 crore[^55] |
| Transport and freight | -Rs 3.74 | -3.7% | Tonnes x km x rate per tonne-km; up 41% on a year while revenue rose 11% | Rs 112.7 crore[^55] |
| Other expenses (finance, depreciation, marketing, credit loss; balancing) | -Rs 8.68 | -8.7% | Interest on working capital, hub assets, promotions, farmer-credit write-offs; mix not disclosed | Balancing figure: total expenditure Rs 3,257 crore less the three lines above (calculated) |
| **Operating result** | **-Rs 8.20** | **-8.2%** | Gross margin less operating costs | Calculated; EBITDA margin was -5.78% before depreciation and finance[^9] |
| Other income | +Rs 1.03 | +1.0% | Interest on deposits and investment gains | Rs 30.9 crore[^55] |
| Tax and reconciling residual | +Rs 0.29 | +0.3% | Small gap between expenditure less income and the reported loss | Calculated, assumption |
| **Net loss before fair-value gain** | **-Rs 6.88** | **-6.9%** | Sum of the lines above | About Rs 207 crore[^9] |

<figure class="chart"><figcaption><b>Agri full-stack marketplace: Rs 100 of operating revenue to net loss (Rs, DeHaat FY25)</b> <em>Rs per Rs 100 of operating revenue</em><span class="cs"> Representative unit P&L, not company accounts. Rs 100 of DeHaat FY25 consolidated operating revenue (Rs 3,009.9 crore), as of 25 Nov 2026. Revenue, procurement, employee, freight, other income and net loss are reported; other expenses and the residual are balancing figures (calculated). Anchors:[^9][^55]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Agri full-stack marketplace: Rs 100 of operating revenue to net loss (Rs, DeHaat FY25) (Rs per Rs 100 of operating revenue)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-30.00</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">30.00</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">60.00</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">90.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.00</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s1" x="60.5" y="49.5" width="43.9" height="157.3"/><text class="vl" x="82.5" y="45.5" text-anchor="middle">100.00</text><text class="ax" x="86.5" y="268" text-anchor="end" transform="rotate(-35 86.5 268)">Revenue</text><rect class="bar s2" x="121.5" y="49.5" width="43.9" height="141.6"/><text class="vl" x="143.5" y="45.5" text-anchor="middle">-89.97</text><text class="ax" x="147.5" y="268" text-anchor="end" transform="rotate(-35 147.5 268)">Procurement</text><rect class="bar s1" x="182.5" y="191.0" width="43.9" height="15.8"/><text class="vl" x="204.5" y="187.0" text-anchor="middle">10.03</text><text class="ax" x="208.5" y="268" text-anchor="end" transform="rotate(-35 208.5 268)">Gross margin</text><rect class="bar s2" x="243.5" y="191.0" width="43.9" height="9.1"/><text class="vl" x="265.5" y="187.0" text-anchor="middle">-5.81</text><text class="ax" x="269.5" y="268" text-anchor="end" transform="rotate(-35 269.5 268)">Employee</text><rect class="bar s2" x="304.5" y="200.2" width="43.9" height="5.9"/><text class="vl" x="326.5" y="196.2" text-anchor="middle">-3.74</text><text class="ax" x="330.5" y="268" text-anchor="end" transform="rotate(-35 330.5 268)">Freight</text><rect class="bar s2" x="365.5" y="206.0" width="43.9" height="13.7"/><text class="vl" x="387.5" y="202.0" text-anchor="middle">-8.68</text><text class="ax" x="391.5" y="268" text-anchor="end" transform="rotate(-35 391.5 268)">Other expenses</text><rect class="bar s1" x="426.5" y="206.8" width="43.9" height="12.9"/><text class="vl" x="448.5" y="202.8" text-anchor="middle">-8.20</text><text class="ax" x="452.5" y="268" text-anchor="end" transform="rotate(-35 452.5 268)">Operating result</text><rect class="bar s3" x="487.5" y="218.1" width="43.9" height="1.6"/><text class="vl" x="509.5" y="214.1" text-anchor="middle">1.03</text><text class="ax" x="513.5" y="268" text-anchor="end" transform="rotate(-35 513.5 268)">Other income</text><rect class="bar s3" x="548.5" y="217.6" width="43.9" height="1.0"/><text class="vl" x="570.5" y="213.6" text-anchor="middle">0.29</text><text class="ax" x="574.5" y="268" text-anchor="end" transform="rotate(-35 574.5 268)">Residual</text><rect class="bar s1" x="609.5" y="206.8" width="43.9" height="10.8"/><text class="vl" x="631.5" y="202.8" text-anchor="middle">-6.88</text><text class="ax" x="635.5" y="268" text-anchor="end" transform="rotate(-35 635.5 268)">Net loss before fair-value gain</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

**Cross-checks on the input side.** AgroStar, an input-led peer, had FY25 operating revenue of Rs 853 crore, cost of materials Rs 567 crore (66.5%, so a 33.5% gross margin, calculated), transport Rs 145.5 crore (17.1%), employees Rs 108 crore (12.7%) and a loss of Rs 143.5 crore[^8]. BigHaat reported a 15% gross margin and a Rs 25 crore loss on Rs 1,100 crore of revenue[^57]. Inputs carry the margin, output carries the volume.

**Cost and revenue functions.**
- Gross margin = input share x input margin + output share x trading margin. If DeHaat's input margin matched AgroStar's 33.5% on a 20.2% share, inputs would give Rs 6.75 of the Rs 10.03, leaving about a 4.1% margin on output (calculated, assumption on the input margin). Mix shifts margin faster than price.
- Freight cost = tonnes x distance x rate per tonne-km. It is variable, but it rises when the platform serves thinner, more distant villages. AgroStar's 17.1% against DeHaat's 3.7% shows how much a last-mile input business pays to move goods.
- Employee cost is a step cost per village cluster. It was 57.9% of gross margin (calculated here: Rs 174.9 crore on Rs 301.9 crore), so each cluster needs minimum sales to pay for its agent.
- Working capital drives the finance cost: inputs sold on credit and produce paid for before resale. ROCE was minus 36%[^9].

**Where it leaks.**
- Gross margin line: output is traded at a thin spread, so a price swing or a bad lot wipes the margin. Farmer and platform share the loss.
- Other expenses line: Rs 8.68 per Rs 100 is the biggest unexplained cost; farmer credit is the usual suspect, but the press does not break it out <span class="badge unconfirmed">Unconfirmed</span>.
- Freight line: freight grew 41% against revenue growth of 11%, which may mean longer or lower-density routes (an inference).
- Revenue line: FY26 sales fell 9.8% while total expenses fell only over 8%, so the loss grew[^56].
- Below the line: the Rs 369 crore headline profit is non-cash; stop there and you miss the Rs 207 crore loss.

**Probe in a case.**
- Gross margin line: ask for margin by crop and by input category, and for private label share; private label was nearly 25% of FY25 revenue per the CEO[^58].
- Revenue line: ask whether gross or net revenue is compared; a 10% margin on gross sales is not a 10% commission.
- Employee line: ask sales per village agent and the break-even cluster size.
- Freight line: ask cost per tonne-km by route type.
- Other expenses line: ask the bad-debt rate on farmer credit and who bears it.
- Capital line: ask days of inventory and receivables; they decide whether growth consumes cash.

#### B2B fresh-produce supply chain (proxy: Ninjacart FY25, with WayCool FY23 as a cross-check; unit: Rs 100 of operating revenue)

**Ninjacart keeps Rs 17.10 of every Rs 100 of sales after produce cost, but employees, other expenses and Rs 12.75 of costs not itemised in the press summary (finance and depreciation, an inference) take Rs 37.11, so it lost Rs 15.67 per Rs 100 in FY25; it lifted gross margin from about 4 to 17 by dropping low-margin revenue, which is why sales fell 19 percent.**

Unit and base: Rs 100 of FY25 revenue from operations, Rs 1,634 crore, down from Rs 2,007 crore[^59][^10]. An earlier report put FY24 gross revenue at Rs 2,002.7 crore, with no expense figures given[^60]. The FY25 lines come from one report of the filing: total revenue Rs 1,705 crore (including Rs 71 crore other income), cost of goods sold Rs 1,354.6 crore, employee benefits Rs 227 crore, other expenses Rs 171 crore, total expenses Rs 1,961 crore and a loss of Rs 256 crore[^61]. The three itemised costs add to Rs 1,752.6 crore, so Rs 208.4 crore is a balancing figure (calculated). The company said it dropped low-margin segments, that core businesses are operating-profitable and growing over 100% a year, and that it aims at overall profit in FY27[^59].

The same report puts FY24 cost of goods at Rs 1,923.5 crore, 95.8% of Rs 2,007 crore (calculated), a gross margin of 4.2%. The research could not find WayCool FY24 or FY25 consolidated accounts; its FY23 filing, reported in July 2024, showed revenue of Rs 1,251 crore, cost of materials of Rs 1,200 crore (95.9%, calculated), total expenditure of Rs 1,951 crore and a loss of Rs 686 crore, excluding Rs 1,906 crore of fair-value losses on preference shares[^62].

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Revenue from operations** | **Rs 100.00** | **100.0%** | Kg sold to retailers, restaurants and processors x price per kg; falls when low-margin lines are dropped | Rs 1,634 crore[^59] |
| Cost of goods sold (produce bought, net of shrink) | -Rs 82.90 | -82.9% | Farm-gate price x kg bought, plus wastage between pickup and sale; the spread to selling price is the margin | Rs 1,354.6 crore[^61] |
| **Gross margin** | **Rs 17.10** | **17.1%** | Selling price less buying price less shrink, weighted by product mix | Calculated; FY24 was 4.2% on the same source |
| Employee benefits | -Rs 13.89 | -13.9% | Collection-centre, sorting, sales and fleet staff; step cost per centre, mostly fixed | Rs 227 crore[^61] |
| Other expenses | -Rs 10.47 | -10.5% | Logistics, rent, packaging, technology and overheads, mix not disclosed | Rs 171 crore, up 10%[^61] |
| Costs not itemised (balancing; probably finance, depreciation and write-offs) | -Rs 12.75 | -12.8% | Interest on debt and working capital, depreciation on centres and vehicles | Total expenses Rs 1,961 crore less the three lines above (calculated, reading assumed) |
| **Operating result** | **-Rs 20.01** | **-20.0%** | Gross margin less all costs | Calculated |
| Other income | +Rs 4.34 | +4.3% | Interest and investment income on raised capital | Rs 71 crore[^61] |
| **Net loss** | **-Rs 15.67** | **-15.7%** | Operating result plus other income | Rs 256 crore[^59] |

<figure class="chart"><figcaption><b>Fresh-produce supply chain: Rs 100 of revenue to net loss (Rs, Ninjacart FY25)</b> <em>Rs per Rs 100 of revenue</em><span class="cs"> Representative unit P&L, not company accounts. Rs 100 of Ninjacart FY25 revenue from operations (Rs 1,634 crore), as of 25 Nov 2026. Cost of goods, employee, other expenses, other income and loss come from a press report of the filing; costs not itemised are a balancing figure (calculated). Anchors:[^61][^59]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Fresh-produce supply chain: Rs 100 of revenue to net loss (Rs, Ninjacart FY25) (Rs per Rs 100 of revenue)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-40.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">40.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">80.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0" stroke-width="1.5"/><rect class="bar s1" x="61.5" y="47.5" width="48.8" height="147.5"/><text class="vl" x="85.9" y="43.5" text-anchor="middle">100.00</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Revenue</text><rect class="bar s2" x="129.3" y="47.5" width="48.8" height="122.3"/><text class="vl" x="153.7" y="43.5" text-anchor="middle">-82.90</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Cost of goods</text><rect class="bar s1" x="197.0" y="169.8" width="48.8" height="25.2"/><text class="vl" x="221.4" y="165.8" text-anchor="middle">17.10</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Gross margin</text><rect class="bar s2" x="264.8" y="169.8" width="48.8" height="20.5"/><text class="vl" x="289.2" y="165.8" text-anchor="middle">-13.89</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Employee</text><rect class="bar s2" x="332.6" y="190.3" width="48.8" height="15.4"/><text class="vl" x="357.0" y="186.3" text-anchor="middle">-10.47</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Other expenses</text><rect class="bar s2" x="400.4" y="205.7" width="48.8" height="18.8"/><text class="vl" x="424.8" y="201.7" text-anchor="middle">-12.75</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">Costs not itemised</text><rect class="bar s1" x="468.2" y="195.0" width="48.8" height="29.5"/><text class="vl" x="492.6" y="191.0" text-anchor="middle">-20.01</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">Operating result</text><rect class="bar s3" x="535.9" y="218.1" width="48.8" height="6.4"/><text class="vl" x="560.3" y="214.1" text-anchor="middle">4.34</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">Other income</text><rect class="bar s1" x="603.7" y="195.0" width="48.8" height="23.1"/><text class="vl" x="628.1" y="191.0" text-anchor="middle">-15.67</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Net loss</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

**Cost and revenue functions.**
- Gross margin = (selling price per kg less buying price per kg less shrink per kg) / selling price. Shrink is not disclosed, so ask for it.
- Employee cost is a step cost per centre and route. It took 81.2% of gross margin (calculated here: Rs 227 crore on Rs 279.4 crore), so each centre needs enough kilograms a day.
- Gross margin moves with mix more than with price. Cost of goods fell 30% while revenue fell 19%, and gross margin went from 4.2% to 17.1% (calculated). The loss stayed flat because costs other than goods rose from Rs 417.5 crore to Rs 606.4 crore, up 45% (calculated from Rs 2,341 crore and Rs 1,961 crore of total expenses).

**Where it leaks.**
- Gross margin line: a produce spread of 4 percent in FY24, and the same 4 percent at WayCool in FY23, cannot carry a network. If the farmer is paid at pickup and the retailer pays later (assumption), the platform holds the gap.
- Employee line: 81% of gross margin; a half-empty centre costs the same as a full one.
- Non-itemised line: Rs 12.75 per Rs 100, probably finance and depreciation; lenders and equity investors feel it.
- Revenue line: sales shrank 19% by choice, so selection, not scale, is the lever.

**Probe in a case.**
- Gross margin line: ask margin and shrink by product (leafy, tomato, onion, fruit) and by customer type (retail chain, restaurant, processor).
- Revenue line: ask which segments were dropped, their margin, and whether the remaining revenue is repeat or one-off.
- Employee line: ask kilograms per centre per day and the break-even centre.
- Other expenses line: ask cost per kg by leg (pickup, centre, delivery) and load factor.
- Non-itemised line: ask debt, interest rate and days of working capital.
- Customer line: ask receivable days by buyer and top-ten buyer share.

#### Public-rail participant (proxy: an ONDC buyer app; unit: Rs 100 of delivered order value, GMV)

**A buyer app on ONDC earns a finder fee of about Rs 3 per Rs 100 of delivered orders, against the 15 to 30 percent that marketplaces take, so it breaks even only if its costs stay under about Rs 3.4; the rail owner itself lost Rs 147 crore on Rs 33 crore of revenue in FY25, so the subsidy that carried early participants has been cut.** This P&L is built from the public fee terms, so only the fee lines are sourced; every cost line is assumption.

Unit and base: Rs 100 of delivered GMV, with an average order of Rs 400 (assumption, chosen above the Rs 250 network-fee threshold). The buyer app faces the customer; the seller app lists the shop and runs the order. A worked example on a Rs 1,000 order uses a buyer-app finder fee of 3% plus 18% GST, with the rate set between the apps and able to change[^63]. Another source gives about 3% for buyer apps and 2% for seller apps, against 15 to 30% for marketplaces per Kalaari[^64]. The ONDC network fee is Rs 1.50 per successful order above Rs 250, payable by seller apps, and it was postponed from 1 January to 1 April to 1 July[^65]; a page checked on 20 Aug 2026 says no live figure is published[^63] <span class="badge unconfirmed">Unconfirmed</span>. Monthly incentives per participant were cut from about Rs 3 crore in July 2024 to about Rs 30 lakh[^66].

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Finder fee from seller apps** | **Rs 3.00** | **100.0%** | Fee rate x delivered order value; no fee on cancelled or fully refunded orders; 18% GST is charged on top and passed on | 3% worked example[^63][^64] |
| ONDC incentive | +Rs 0.40 | +13.3% | Capped per participant per month; used share depends on order volume | Cap about Rs 30 lakh a month[^66]; Rs 0.40 is an assumption (40% of the cap used at Rs 30 crore of monthly GMV) |
| **Total revenue** | **Rs 3.40** | **113.3%** | Fee plus incentive | Calculated |
| Customer offers and acquisition | -Rs 1.25 | -41.7% | New buyers x cost per buyer, plus discounts the buyer app funds | assumption: Rs 5 per Rs 400 order |
| Support, refunds and disputes | -Rs 0.45 | -15.0% | Tickets per order x cost per ticket; grows with the number of seller apps in each order | assumption: Rs 1.80 per order |
| Cloud and engineering | -Rs 0.30 | -10.0% | Largely fixed; protocol integration and catalogue search | assumption |
| Team | -Rs 1.60 | -53.3% | Product, growth and operations headcount, mostly fixed | assumption: about Rs 48 lakh a month at Rs 30 crore of monthly GMV |
| **Operating result** | **-Rs 0.20** | **-6.7%** | Revenue less costs; positive only above this volume or with lower offers | Calculated, assumption |

Shares here are of the Rs 3.00 fee. The sourced split of a Rs 1,000 order shows who pays: the seller nets Rs 935 after a Rs 30 buyer-app fee, a Rs 20 seller-app fee, Rs 5 of TCS and Rs 1 of TDS, plus GST of Rs 5.40 and Rs 3.60 on the two fees[^63]. Per Rs 100 that is Rs 93.50 to the seller, Rs 3.00 and Rs 0.54 GST to the buyer app, Rs 2.00 and Rs 0.36 GST to the seller app, and Rs 0.50 and Rs 0.10 of tax deducted at source (calculated here: it sums to Rs 100). The TCS and TDS are credits against tax, not costs.

<figure class="chart"><figcaption><b>ONDC buyer app: Rs 100 of delivered GMV to operating result (Rs)</b> <em>Rs per Rs 100 of GMV</em><span class="cs"> Representative unit P&L, not company accounts. Rs 100 of delivered ONDC order value, as of 25 Nov 2026. The finder fee rate (3%) and the incentive cap are sourced; every cost line and the incentive take-up are assumptions. Anchors:[^63][^66]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="ONDC buyer app: Rs 100 of delivered GMV to operating result (Rs) (Rs per Rs 100 of GMV)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-1.00</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">1.00</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">2.00</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">3.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">4.00</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s1" x="62.7" y="65.2" width="54.9" height="141.6"/><text class="vl" x="90.1" y="61.2" text-anchor="middle">3.00</text><text class="ax" x="94.1" y="268" text-anchor="end" transform="rotate(-35 94.1 268)">Finder fee</text><rect class="bar s3" x="138.9" y="46.3" width="54.9" height="18.9"/><text class="vl" x="166.4" y="42.3" text-anchor="middle">0.40</text><text class="ax" x="170.4" y="268" text-anchor="end" transform="rotate(-35 170.4 268)">ONDC incentive</text><rect class="bar s1" x="215.2" y="46.3" width="54.9" height="160.5"/><text class="vl" x="242.6" y="42.3" text-anchor="middle">3.40</text><text class="ax" x="246.6" y="268" text-anchor="end" transform="rotate(-35 246.6 268)">Total revenue</text><rect class="bar s2" x="291.4" y="46.3" width="54.9" height="59.0"/><text class="vl" x="318.9" y="42.3" text-anchor="middle">-1.25</text><text class="ax" x="322.9" y="268" text-anchor="end" transform="rotate(-35 322.9 268)">Offers and acquisition</text><rect class="bar s2" x="367.7" y="105.3" width="54.9" height="21.2"/><text class="vl" x="395.1" y="101.3" text-anchor="middle">-0.45</text><text class="ax" x="399.1" y="268" text-anchor="end" transform="rotate(-35 399.1 268)">Support and disputes</text><rect class="bar s2" x="443.9" y="126.6" width="54.9" height="14.2"/><text class="vl" x="471.4" y="122.6" text-anchor="middle">-0.30</text><text class="ax" x="475.4" y="268" text-anchor="end" transform="rotate(-35 475.4 268)">Cloud and engineering</text><rect class="bar s2" x="520.2" y="140.7" width="54.9" height="75.5"/><text class="vl" x="547.6" y="136.7" text-anchor="middle">-1.60</text><text class="ax" x="551.6" y="268" text-anchor="end" transform="rotate(-35 551.6 268)">Team</text><rect class="bar s1" x="596.4" y="206.8" width="54.9" height="9.4"/><text class="vl" x="623.9" y="202.8" text-anchor="middle">-0.20</text><text class="ax" x="627.9" y="268" text-anchor="end" transform="rotate(-35 627.9 268)">Operating result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

**The rail owner's own P&L.** ONDC reported FY25 revenue of Rs 33.41 crore against expenses of Rs 180.54 crore and a net loss of Rs 147.13 crore, so revenue covered 18.5% of cost (calculated), per Tracxn data quoted by a news site[^67]. It processed 218 million transactions in FY 2025-26[^26]. Magicpin, a large ONDC seller app, reported an FY24 EBITDA margin of minus 8.67% and Rs 1.10 spent per rupee earned, with ONDC subsidies among its revenue lines[^68]. That is a cross-check, not a buyer-app P&L.

**Cost and revenue functions.**
- Participant revenue = GMV x fee rate; the rate is bilateral, so only volume raises revenue.
- Offers and acquisition = new buyers x cost per buyer; variable, and the first line cut once subsidy ends.
- Support cost per order rises with each extra party, because a failed delivery is traced across buyer app, seller app and logistics partner.
- Team and cloud are fixed, so operating result = GMV x (fee rate less variable cost rate) less fixed cost; break-even GMV = fixed cost / (fee rate less variable cost rate). With the rates above that rate is 3.40% less 1.70% (calculated), so Rs 1.90 of fixed cost per Rs 100 of GMV needs about 12 percent more volume than the assumed Rs 30 crore a month to cover itself (calculated).

**Where it leaks.**
- Revenue line: the incentive is capped and falling, and the fee is bilateral, so a seller app can renegotiate it.
- Offers line: marketplaces fund bigger discounts; Rs 1.25 of the Rs 3.00 fee is the customer's reason to switch.
- Support line: a dispute touches several parties and the buyer app answers to the customer for all of them.
- Seller side: a seller nets Rs 93.50 per Rs 100, better than a 15 to 30% commission, but that money must also fund delivery and returns[^64].
- Rail line: a network fee on seller apps will be pushed into seller prices or the buyer-app fee.

**Probe in a case.**
- Revenue line: ask whether the fee is fixed by contract, and what share of volume comes from two seller apps.
- Incentive line: ask what profit looks like at zero incentive.
- Offers line: ask repeat rate by cohort and cost per repeat order; one-time offer-led buyers are not a base.
- Support line: ask the dispute rate by seller app and who pays refunds.
- Team line: ask the break-even monthly GMV from the formula above, and whether it is reachable in categories with orders above Rs 250.
- Rail line: ask what happens to the fee split if ONDC levies its Rs 1.50.

#### Side by side

**The three models earn from different places and fail at different lines: DeHaat and Ninjacart earn a trading spread and lose it to a physical network, while a buyer app earns a small fee and loses it to acquisition and people; the two filed models lost money in FY25, and the built-up buyer-app case sits near break-even only with an incentive that is being cut.**

| Model | Take rate or gross margin | Biggest cost | Path to profit | Capital intensity |
|---|---|---|---|---|
| Full-stack agri marketplace (DeHaat FY25) | Gross margin Rs 10.03 per Rs 100 of gross sales | Procurement, Rs 89.97 | More input and private label mix, exports, fewer low-margin crops | High: credit to farmers, inventory, ROCE minus 36% |
| Fresh-produce supply chain (Ninjacart FY25) | Gross margin Rs 17.10, up from 4.2% in FY24 | Produce cost Rs 82.90, then employees Rs 13.89 | Drop low-margin lines, grow core fulfilment, profit aimed at FY27 | High: centres, fleet, working capital |
| ONDC buyer app (assumption-built) | Finder fee Rs 3.00 per Rs 100 of GMV | Team Rs 1.60 and offers Rs 1.25 | About 12 percent more volume than the assumed Rs 30 crore a month, or lower offers | Low, but exposed to the rail owner's subsidy and fee changes |

Each row comes from the matching P&L above. The models converge in two ways: agri marketplaces are moving up the margin ladder through private label, exports and financing partners rather than trading, and rail-based apps are moving towards owning the customer through their own logistics and loyalty, the way a marketplace does (an inference). The question to ask in a case is where the spread is thick enough to pay for the network, because that is the line every model is trying to find. see the [retail and FMCG](#i23-retail-fmcg-supply-chain) brief.

### Demand and supply dynamics, unit economics {fold}

**The public rails earn almost nothing per use and win on volume and lock-in, while agritech earns a thin gross margin on a product the state has already priced; the PM test for either is who pays for the last mile.**

Worked numbers marked assumption carry no chip. Arithmetic on reported totals is labelled "calculated". Data is as of 25 Nov 2026 unless a line gives its own date. Company P&Ls are in the Model P&Ls section; this section holds the rail economics and the driver trees.

#### Public rails: what one use costs and who pays

| Rail | Unit economics | Basis |
|---|---|---|
| Aadhaar authentication | Yes or no check Rs 0.60; eKYC Rs 3.60 if it succeeds (up from Rs 3.40) and Rs 0.60 if it fails, from 1 Nov 2025 |[^1] |
| Aadhaar volume | 47.19 crore eKYC and 28.29 crore face transactions in Nov 2025, 231 crore authentications in all |[^11] |
| Ceiling on eKYC fee income | 47.19 crore times Rs 3.60 is about Rs 170 crore a month | Calculated; upper bound, since government users and telecom operators pay different or no fees and the paid share is not known |
| FASTag annual pass | Rs 3,075 over at most 200 crossings is Rs 15.4 a crossing at the cap |[^19] (calculated) |
| Actual pass use | 63 crore pass transactions over 77 lakh passes is about 82 crossings a pass |[^18] (calculated; passes were issued at different dates, so true annual use is higher) |
| Pass revenue | 1 crore passes at Rs 3,075 is about Rs 3,075 crore | Calculated; assumes all paid in full |
| Penalty toll | 1.25 times the fee by UPI, 2 times in cash without a valid tag |[^47] |

Toll logic. A pass pays back for a driver whose normal toll is Rs 100 after about 31 crossings (Rs 3,075 over Rs 100, calculated, fee level is an assumption). A pass holder who uses 82 crossings pays Rs 37.5 a crossing, against Rs 100, so the road operator earns about 62 percent less on that trip (calculated, same assumption). The government decides who funds that gap; the source checked does not say how revenue is shared between NHAI and concessionaires, and this page gives no split. <span class="badge unconfirmed">Unconfirmed</span> The lesson for a PM: a discount tied to a rail grows adoption fast (1 crore passes in 13 months) and moves revenue risk to the supplier of the road.

ONDC economics. The network is funded, not paid. MSME TEAM funding is Rs 277 crore (Rs 2.77 billion) from FY 2024-25 to FY 2026-27.[^25] Spread evenly over three years that is about Rs 92 crore a year, or about Rs 4 for each of the 21.8 crore FY26 transactions (calculated; even spread is an assumption).[^26] A search turned up no sourced seller commission or buyer-app take rate, so this page gives none; the network claims a brand pays Rs 200 to 250 a month per kirana to digitise, falling to zero with DigiDukaan. <span class="badge unconfirmed">Unconfirmed</span>

GeM economics. The fee for sellers fell. Orders up to Rs 10 lakh pay nothing (earlier Rs 5 lakh); Rs 10 lakh to Rs 10 crore pay 0.30 percent (earlier 0.45); above Rs 10 crore a flat Rs 3 lakh (earlier cap Rs 72.5 lakh).[^69] On a Rs 10 crore order the fee falls from Rs 4.5 lakh to Rs 3 lakh (calculated). The source gives 9 August with no year; it matches the 10-year mark in Aug 2026, so it is read as 2026. <span class="badge unconfirmed">Unconfirmed</span> FY26 GMV fell 7.4 percent to Rs 5.03 lakh crore.[^50]

#### Agritech: input GMV, mandi spread and last-mile cost

| Business | Figure | Basis |
|---|---|---|
| DeHaat FY25 | Output Rs 2,392.7 crore against input Rs 606.7 crore, so output is about 80 percent of revenue (calculated) |[^52] |
| DeHaat FY25 profit quality | Net profit Rs 369 crore included a non-cash gain of about Rs 576 crore; without it, loss about Rs 207 crore | same source |
| AgroStar FY25 gross margin | Revenue Rs 853 crore less cost of materials Rs 567 crore leaves about 33.5 percent (calculated) |[^8] |
| AgroStar last-mile | Transport Rs 145.5 crore is about 17 percent of revenue (calculated), up 31 percent while revenue rose 14.2 percent | same source |
| AgroStar EBITDA margin | minus 7.15 percent | same source |
| Ninjacart FY25 | Revenue Rs 1,634 crore, loss Rs 256 crore, loss about 15.7 percent of revenue (calculated) |[^10] |
| Funding winter | Agritech equity: $802 million in 2022, $178 million in 2023, about $160 million in 2025 |[^13] |

Farmer acquisition and credit loss. The research opened no sourced customer acquisition cost or default rate for any of the four companies, so any number here would be an invention. Use the AgroStar line as the bound: a 33.5 percent gross margin has to cover Rs 145.5 crore of transport and Rs 108 crore of staff on Rs 853 crore of revenue, which is why the company still lost about Rs 143.5 crore. If it extended credit and lost 2 percent of sales, that would cost about Rs 17 crore (assumption, calculated), about an eighth of the loss. Mandi spread and wastage: the research opened no sourced spread. Treat a worked example as an assumption: a vegetable bought at Rs 20 a kg at the farm and sold at Rs 35 leaves Rs 15 to cover transport, crates, shrinkage and retailer margin (assumption).

Subsidy shapes the input business. The retail price of fertiliser is held; the state pays the gap, with a 2026-27 estimate of Rs 1.71 lakh crore likely to be exceeded.[^53] So an input marketplace sells the same product at the same price as the village dealer, and wins only on credit, advice, delivery and trust. That is why AgroStar and DeHaat sell seeds and crop protection (unsubsidised) and advice.

#### Driver trees

```diagram
type: tree
title: Public rail economics (FASTag annual pass)
tree: |
  Net revenue to the road system
    Pass revenue
      Passes sold
      Price per pass (Rs 3,075)
    Per-crossing yield
      Crossings per pass (cap 200, average about 82 so far)
      Fee a non-pass driver would have paid
    Cost to serve
      Plaza and back-office cost
      Bank issuer and top-up fees
      Fraud and leakage
```

```diagram
type: tree
title: Agri input marketplace contribution per farmer
tree: |
  Contribution per farmer a year
    Gross margin on inputs
      Share of unsubsidised products (seeds, crop protection)
      Brand and private-label mix
    Cost to serve
      Last-mile delivery and returns
      Advisory and field staff
      Credit loss on sales on credit
    Retention
      Repeat purchase each season
      Share of wallet won from the village dealer
```

```diagram
type: tree
title: Fresh-produce B2B supply chain margin per kg
tree: |
  Margin per kg
    Buy price from the farmer
      Aggregation fee and mandi charge
    Sell price to the buyer
      Retailer, restaurant or quick-commerce price
    Losses
      Wastage and grading rejects
      Returns and price disputes
    Cost to move
      Transport and crates
      Cold chain and sorting centre
      Working capital days
```

#### Interview use

- **If asked why the FASTag annual pass is a good product but a hard business:** Rs 3,075 over 200 crossings is Rs 15.4 a crossing at the cap and the average use is about 82, so the driver saves money and the supplier of the road earns less per trip; adoption passed 1 crore in 13 months.[^19]
- **If asked why agritech struggles:** AgroStar earns about 33.5 percent gross margin and spends about 17 percent of revenue on transport, DeHaat is 80 percent output trading, Ninjacart lost 15.7 percent of revenue in FY25, and funding fell from $802 million in 2022 to about $160 million in 2025.[^8]
- **If asked how the state pays for a free rail:** Aadhaar charges Rs 3.60 per successful eKYC and Rs 0.60 per failed check or yes-or-no check, so the fee is a price on private use and the state funds the rest.[^1]

### The rules, step by step {ref}

**Aadhaar is lawful for welfare and for services the law names, not as a condition of private service, while the DPDP Rules phase in consent managers from 13 Nov 2026 and the rest from 13 May 2027; the PM question is which rule binds your product today and which binds it next May.**

Each rule gives what it says, who gains, who loses, status and date. Status is as of 25 Nov 2026. Where the research opened only a secondary source this page says so.

#### Aadhaar Act 2016 and the Puttaswamy rulings

- **What it says.** On 24 Aug 2017 the Supreme Court held privacy a fundamental right. On 26 Sep 2018 it upheld the Aadhaar Act but struck down Section 57, so private entities cannot require Aadhaar as a condition of service (bank accounts, school admissions and mobile service were named); it upheld use for income tax and welfare.[^70]
- **Who gains.** Individuals, who can refuse Aadhaar to a private firm.
- **Who loses.** Private firms that wanted a free universal ID check.
- **Status and date.** Law and binding judgments. Secondary source: the Wikipedia summary was read, not the judgment. <span class="badge unconfirmed">Unconfirmed</span>

#### Aadhaar authentication and offline verification rules, 2025 and 2026

- **What it says.** UIDAI notified rules in Dec 2025: authentication only with prior consent and for a specific purpose, users may share limited attributes such as age and photo, a person cannot be compelled to authenticate by Aadhaar, and face authentication for government agencies in controlled and limited settings.[^71] The same month UIDAI approved registration for entities that verify Aadhaar (hotels, event organisers), to be notified.[^43]
- **Who gains.** Holders, who share less; verifiers who use the app and avoid storing copies.
- **Who loses.** Operators who photocopy cards; small hotels and shops that must register.
- **Status and date.** Notified Dec 2025 (exact date not stated in the source); registration rule "to be notified" at 7 Dec 2025, and the research did not confirm that it has been. <span class="badge unconfirmed">Unconfirmed</span> A rule of Jan 2025 that opened Aadhaar authentication to more private entities is mentioned in coverage the research did not open. <span class="badge unconfirmed">Unconfirmed</span>

#### Aadhaar authentication fee

- **What it says.** From 1 Nov 2025 a yes-or-no check costs Rs 0.60 and a successful eKYC for a KYC user agency other than a telecom operator costs Rs 3.60 (from Rs 3.40); a failed eKYC is Rs 0.60.[^1]
- **Who gains.** UIDAI recovers cost.
- **Who loses.** Lenders, wallets and brokers that run eKYC at scale (assumption that Navi, Paytm and PhonePe each use eKYC; the research opened none of their filings).
- **Status and date.** In force from 1 Nov 2025. The circular lists no exempt category in the part read.

#### DPDP Act 2023 and DPDP Rules 2025

- **What it says.** The Rules were notified by a Gazette dated 13 Nov 2025 (Bar and Bench; other sources say 14 Nov, and the research could not settle the date). Data Protection Board provisions took effect at once; Rule 4 on consent managers applies after 12 months, 13 Nov 2026; Rules 3, 5 to 16, 22 and 23 (notice, consent, rights, security, children's data, exemptions, cross-border) apply after 18 months, 13 May 2027. Breaches must be reported within 72 hours; logs and traffic data kept at least one year for the scheduled purposes; children need verifiable parent consent.[^72]
- **Who gains.** Individuals through consent and breach notice; consent-manager firms.
- **Who loses.** Any app that collects data without a notice, and any rail that stores Aadhaar numbers.
- **Status and date.** Law, phased. Consent managers became live on 13 Nov 2026, twelve days ago. Government exemptions under Section 17 of the Act exist; the source gives no detail. <span class="badge unconfirmed">Unconfirmed</span> Affects: Razorpay, PhonePe and Cred.

#### ONDC governance and network policy

- **What it says.** The network runs on a protocol and a network policy that sets participant roles (buyer app, seller app, gateway, registry). The research opened no ONDC policy document. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Small sellers if buyer apps list them; buyer apps if they keep the customer.
- **Who loses.** Platforms with closed marketplaces.
- **Status and date.** Network policy, not statute. Affects: Flipkart, Swiggy, Zomato and Paytm are the named comparison points.

#### NHAI: FASTag, KYV, annual pass and the electronic tolling framework

- **What it says.** National Highways Fee Rules 2008 were amended: from 15 Nov 2025 a vehicle without a valid FASTag pays 1.25 times the fee by UPI or 2 times in cash.[^47] From 1 Feb 2026 new car FASTags skip post-issue KYV and are checked against VAHAN before activation.[^46] A March 2026 amendment ties the electronic toll system to VAHAN and sends e-notices for unpaid fees, with a 72-hour window to respond.[^73] A minimum 60 km gap between plazas in the same direction applies.[^18]
- **Who gains.** Car owners (annual pass, less KYV friction); NHAI (enforcement by plate).
- **Who loses.** Cash and non-tag users; commercial vehicles, which the pass excludes; issuer banks on fee income.
- **Status and date.** Law (rules). A Third Amendment 2026 appears in a headline the research did not open. <span class="badge unconfirmed">Unconfirmed</span> Satellite tolling: no decision. Paytm's FASTag was moved off the NHAI issuer list in 2024; the research opened no source. <span class="badge unconfirmed">Unconfirmed</span>

#### DigiYatra Foundation data rules

- **What it says.** The ministry describes a privacy-by-design model: data encrypted, stored on the passenger's device, shared with the origin airport for a limited time.[^48] The research opened no Foundation policy or parliamentary reply.
- **Who gains.** Passengers who pass quickly; airports.
- **Who loses.** Passengers who decline biometrics, if lanes are uneven.
- **Status and date.** Policy and statement, not statute; DPDP applies from May 2027. <span class="badge unconfirmed">Unconfirmed</span>

#### GeM rules and fee changes

- **What it says.** Direct purchase to Rs 25,000, bid or compare above that; seller fee cut as in the economics section.[^50][^69]
- **Who gains.** MSE and large-order sellers (fee falls). **Who loses.** GeM's own fee income.
- **Status and date.** Fee change effective 9 August, year not stated in the source. <span class="badge unconfirmed">Unconfirmed</span> Seller complaints about GeM: a search turned up no sourced complaint count; this page gives none. <span class="badge unconfirmed">Unconfirmed</span>

#### ABDM and telemedicine rules

- **What it says.** ABHA is a 14 digit ID; over 93 crore accounts and 104 crore linked records at 6 Jul 2026.[^51] The research did not open the ABDM health data policy or the Telemedicine Practice Guidelines; the [healthcare](#i19-healthcare-pharma) brief holds both.
- **Who gains.** Patients with records. **Who loses.** Providers with weak data practice.
- **Status and date.** Policy and guidelines. <span class="badge unconfirmed">Unconfirmed</span>

#### Agristack and the farmer registry

- **What it says.** States build the three registries (farmers, geo-referenced village maps, crop sown); 8.48 crore farmer IDs at 4 Feb 2026 and a Digital Crop Survey over 28.5 crore plots in Kharif 2025.[^45] The research did not open a rule that makes the ID mandatory for a benefit; the PM-KISAN article checked names eKYC, not farmer ID.[^44] <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Farmers with land title and a phone; lenders and insurers who get verified data.
- **Who loses.** Tenant farmers and families with disputed titles.
- **Status and date.** Programme, state-led, not a statute.

#### Account Aggregator and RBI rules

- **What it says.** An RBI-licensed non-bank AA moves data only on the holder's consent; 17 AAs operate, with 176 data providers and 1,076 data users live.[^49] The research did not open the Master Direction text or the SRO recognition date. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Borrowers with thin files; lenders. **Who loses.** Data holders that used to gatekeep.
- **Status and date.** Regulation. The [banking and lending](#i17-banking-lending-cards) brief.

#### e-NAM and the APMC reform

- **What it says.** e-NAM links 1,656 mandis; the government offers up to Rs 75 lakh per mandi in assistance.[^30] Mandi law is a state subject; the 2020 central farm laws were repealed in 2021 and the 2017 model APMC Act is advice only; the research opened no source for either. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Farmers who can sell across mandis. **Who loses.** Mandi traders who lose local price control.
- **Status and date.** Scheme (since 2016); reform varies by state.

#### Fertiliser subsidy and DBT

- **What it says.** Nutrient Based Subsidy for P and K fertilisers, Kharif 2026 (1 Apr to 30 Sep 2026): Rs 41,534 crore, 28 grades, rates per kg of nitrogen Rs 47.32, phosphate Rs 52.76, sulphur Rs 3.16, potash Rs 2.38.[^54] The 2026-27 total estimate is Rs 1.71 lakh crore and likely to be exceeded.[^53]
- **Who gains.** Farmers (held retail price), fertiliser makers. **Who loses.** The exchequer; unsubsidised input sellers.
- **Status and date.** Scheme, renewed each season.

#### Not researched in this part

PM Fasal Bima, Kisan Credit Card, Soil Health Card, mKisan, Bhashini, UMANG and mParivahan beyond user counts, UPI Lite and offline rails, eSign, the digital rupee, ULI and OCEN, DEPA, SBI YONO Krishi, MOSIP exports, Estonia and Pix comparisons, CoWIN leak outcomes, Telemedicine rules, state APMC acts. Each is in the coverage map with a reason. <span class="badge unconfirmed">Unconfirmed</span>

### Technology and infrastructure stack {ref}

**The stack has five layers (identity, open protocol, payments and toll hardware, data exchange and consent, agri data), and in each the state owns the registry or the standard while private firms build the app on top.**

The research opened few engineering documents, so lines without a chip are standard practice and marked as such.

#### Identity and biometrics

- **Modes.** Fingerprint, iris, face and OTP; face runs on AI and ML matching.[^20]
- **Scale.** Daily authentications near 10 crore, with planned capacity of 25 to 30 crore a day; more than 600 entities on the platform.[^21]
- **Offline verification.** QR scan and app-to-app checks that need no call to the central database for each check, which also cuts downtime.[^43]

#### Open protocol and registries

- **Beckn and ONDC.** A common protocol so a buyer app speaks to any seller app through a gateway and a registry; standard design, no source opened. <span class="badge unconfirmed">Unconfirmed</span>
- **Registries.** Farmer, village map, crop sown (Agristack), the ABHA registry and the DigiLocker issuer list (5,437 document types).[^2]

#### Payments and toll tech (RFID, ANPR, GNSS)

- **RFID.** A UHF tag read at the plaza; the bank account behind it tops up by UPI or card (standard practice). <span class="badge unconfirmed">Unconfirmed</span>
- **ANPR and MLFF.** Cameras plus RFID plus AI at plazas with no barrier; 5 operational sites at July 2026.[^18]
- **GNSS.** Satellite tracking of distance travelled; no national decision yet (same source). Adoption depends on an on-board unit, which is a hardware rollout problem.

#### Data exchange and consent

- **Account Aggregator.** Data provider, aggregator and data user, with a consent artefact between them; 295 million monthly data shares.[^49]
- **DPDP consent managers.** Live from 13 Nov 2026 for registered firms.[^72]
- **VAHAN link.** The vehicle database now checks FASTag activation and e-notices (see rules).[^73]

#### Agri data and satellite or drone

- **Digital Crop Survey.** Field-level crop mapping: 604 districts, 28.5 crore plots in Kharif 2025.[^45]
- **Drones.** 15,000 targeted for women self-help groups; 500 distributed at Feb 2026 (same source).
- **Satellite imagery for yield and insurance.** The research opened no source; named for completeness. <span class="badge unconfirmed">Unconfirmed</span>


::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 73 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 49 items in this module
As of: 26 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [uidai.gov.in](https://uidai.gov.in/images/Circular_15_of_2025_08122025revised_Pricing_wef_Nov_2025.pdf)
[^2]: [freepressjournal.in](https://freepressjournal.in/business/digilocker-crosses-7243-crore-users-umang-records-1166-crore-registrations-govt-informs-rajya-sabha)
[^3]: [india.entrepreneur.com](https://india.entrepreneur.com/business-news/upi-hits-record-25-47-bn-transactions-in-october-daily-value-crosses-inr-1-l-cr)
[^4]: [constructionworld.in](https://constructionworld.in/transport-infrastructure/highways-and-roads-infrastructure/banks-appeal-against-lowering-of-fees-to-run-fastag-services/35830)
[^5]: [nhai.gov.in](https://nhai.gov.in/nhai/sites/default/files/2026-03/NHAI_Press_Release-EN_15-03-2026.pdf)
[^6]: [tribuneindia.com](https://tribuneindia.com/news/business/gem-completes-10-years-crosses-rs-20-lakh-crore-in-cumulative-gmv/)
[^7]: [business-standard.com](https://business-standard.com/companies/news/ondc-ecommerce-failure-struggles-india-125050501101_1.html)
[^8]: [entrackr.com](https://entrackr.com/fintrackr/agrostar-crosses-rs-850-cr-revenue-in-fy25-cuts-losses-11171664)
[^9]: [entrackr.com](https://entrackr.com/fintrackr/dehaat-cuts-losses-by-15-to-rs-207-cr-in-fy25-10504383)
[^10]: [freepressjournal.in](https://freepressjournal.in/business/ninjacart-battles-256-crore-loss-eyes-2026-27-profit-breakthrough)
[^11]: [uidai.gov.in](https://uidai.gov.in/images/UIDAI_records_231_crore_Aadhaar_authentication_transactions_in_November_2025.pdf)
[^12]: [inc42.com](https://inc42.com/features/inside-dehaats-inr-3000-cr-scale-and-its-long-road-to-profitability)
[^13]: [entrackr.com](https://entrackr.com/report/indias-agritech-at-inflection-point-funding-revival-profitable-models-and-consolidation-11036024)
[^14]: [inc42.com](https://inc42.com/buzz/dehaat-turns-profitable-in-q1-fy26-eyes-full-year-profitability/)
[^15]: [business-standard.com](https://business-standard.com/amp/industry/auto/fastag-annual-pass-impact-toll-revenue-crisil-125062500620_1.html)
[^16]: [angelone.in](https://angelone.in/news/economy/fastag-annual-passes-nhai-to-reimburse-toll-operators-for-revenue-shortfall)
[^17]: [autocarpro.in](https://autocarpro.in/news/barrier-free-tolling-gathers-pace-6-plazas-process-11-cr-vehicles-in-first-3-months-134152)
[^18]: [businesstoday.in](https://businesstoday.in/india/story/indias-toll-revolution-6-23-crore-fastag-users-77-lakh-annual-passes-and-no-stop-tolling-push-546431-2026-07-31)
[^19]: [businesstoday.in](https://businesstoday.in/india/story/fastag-annual-pass-crosses-1-crore-mark-over-1150-toll-plazas-covered-558389-2026-09-28)
[^20]: [uidai.gov.in](https://uidai.gov.in/images/Aadhaar_is_the_worlds_largest_biometric_identity_system_with_approximately_134_crore_live_Aadhaar_holders.pdf)
[^21]: [newsonair.gov.in](https://newsonair.gov.in/uidai-launches-new-software-to-simplify-aadhaar-authentication/)
[^22]: [financialservices.gov.in](https://financialservices.gov.in/account-aggregator-framework)
[^23]: [angelone.in](https://angelone.in/news/economy/pmjdy-accounts-cross-58-84-crore-women-hold-32-79-crore-rural-areas-45-77-crore)
[^24]: [angelone.in](https://angelone.in/news/economy/india-s-fy26-toll-collection-rises-14-to-82-900-crore-driven-by-fastag-and-road-expansion)
[^25]: [cross-border-magazine.com](https://cross-border-magazine.com/ondc-500-million-transactions-india/)
[^26]: [ondc.org](https://ondc.org/public/assets/newsletters/ondc-fy25-26-in-focus.pdf)
[^27]: [angelone.in](https://angelone.in/news/economy/gem-achieves-18-4-lakh-crore-gmv-crosses-5-lakh-crore-in-fy26-driven-by-mse-growth)
[^28]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2241085)
[^29]: [businesstoday.in](https://businesstoday.in/india/story/seamless-journeys-digi-yatra-to-be-extended-to-27-more-airports-by-2027-534106-2026-05-30)
[^30]: [lokmattimes.com](https://lokmattimes.com/business/digital-agri-push-e-nam-integrates-1656-mandis-facilitates-rs-484-lakh-crore-trade)
[^31]: [egov.eletsonline.com](https://egov.eletsonline.com/2026/10/farmer-id-11-crore-agristack-digital-agriculture-mission-target-ahead-of-schedule/)
[^32]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=1931691)
[^33]: [inc42.com](https://inc42.com/?p=539168)
[^34]: [outlookbusiness.com](https://outlookbusiness.com/corporate/waycool-lays-off-over-200-employees-in-third-round-of-cuts-this-year-report)
[^35]: [techcrunch.com](https://techcrunch.com/2025/02/02/india-expands-aadhaar-authentication-for-businesses-raising-privacy-concerns/)
[^36]: [inc42.com](https://inc42.com/buzz/dpdp-act-implementation-meity-opens-consent-manager-registration-portal/)
[^37]: [riotimesonline.com](https://riotimesonline.com/brazil-pix-55-percent-payments-central-bank-2026/)
[^38]: [e-estonia.com](https://e-estonia.com/solutions/interoperability-services/x-road/)
[^39]: [euronews.com](https://euronews.com/2026/09/16/eu-digital-wallet-24-of-27-members-will-miss-the-deadline)
[^40]: [biometricupdate.com](https://biometricupdate.com/202602/mosip-connect-2026-targets-sustainability-practical-use-cases-for-digital-id)
[^41]: [uidai.gov.in](https://uidai.gov.in/en/aadhaar-dashboard/authentication-dashboard)
[^42]: [indiatvnews.com](https://indiatvnews.com/technology/news/new-aadhaar-app-enables-age-verification-on-social-media-without-sharing-personal-data-2026-01-28-1027895)
[^43]: [business-standard.com](https://business-standard.com/india-news/uidai-to-mandate-registration-for-entities-using-aadhaar-verification-125120700522_1.html)
[^44]: [businesstoday.in](https://businesstoday.in/personal-finance/news/story/pm-kisan-installment-today-22nd-instalment-to-be-disbursed-today-over-rs-18640-cr-to-reach-932-cr-farmer-families-520449-2026-03-13)
[^45]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2225978)
[^46]: [scconline.com](https://scconline.com/blog/post/2026/01/03/nhai-fastag-know-your-vehicle-discontinued-2026/)
[^47]: [outlookbusiness.com](https://outlookbusiness.com/economy-and-policy/new-highway-toll-collection-rule-for-non-fastag-users-to-incentivise-digital-payments)
[^48]: [businesstoday.in](https://businesstoday.in/amp/india/story/seamless-journeys-digi-yatra-to-be-extended-to-27-more-airports-by-2027-534106-2026-05-30)
[^49]: [sahamati.org.in](https://sahamati.org.in/varta-the-sahamati-newsletter-june-2026/)
[^50]: [zeebiz.com](https://zeebiz.com/economy-infra/news-major-changes-likely-in-government-e-marketplace-portal-500000-crore-gmv-recorded-in-fy26-10-things-to-know-393212)
[^51]: [newsonair.gov.in](https://newsonair.gov.in/over-104-crore-health-records-linked-to-over-93-crore-abha-accounts-says-govt/)
[^52]: [lapaasvoice.com](https://lapaasvoice.com/dehaat-reports-%E2%82%B92715-crore-revenue-in-fy26-as-agritech-startup-focuses-on-sustainable-growth/)
[^53]: [angelone.in](https://angelone.in/news/economy/india-s-fertiliser-subsidy-set-to-exceed-1-71-lakh-crore-on-higher-global-prices)
[^54]: [angelone.in](https://angelone.in/news/economy/government-clears-41-534-crore-subsidy-for-phosphatic-and-potassic-fertilisers-for-kharif-2026-season)
[^55]: [inc42.com](https://inc42.com/buzz/dehaat-posts-inr-369-cr-profit-in-fy25-on-back-of-non-cash-gains)
[^56]: [newsbytesapp.com](https://newsbytesapp.com/news/business/dehaat-revenue-falls-nearly-10-to-rs2715cr-net-loss-rs224cr/tldr)
[^57]: [entrackr.com](https://entrackr.com/exclusive/exclusive-bighaat-crosses-rs-1100-cr-revenue-in-fy25-turns-ebitda-profitable-9755082)
[^58]: [inc42.com](https://inc42.com/buzz/dehaat-turns-profitable-in-q1-fy26-eyes-full-year-profitability)
[^59]: [business-standard.com](https://business-standard.com/companies/news/ninjacart-posts-rs-256-cr-loss-in-fy25-revenue-drops-to-rs-1-634-cr-125122600743_1.html)
[^60]: [entrackr.com](https://entrackr.com/fintrackr/ninjacart-claims-rs-2002-cr-in-gross-revenue-for-fy24-7372513)
[^61]: [startuppedia.in](https://startuppedia.in/trending/startup-news/bengaluru-based-b2b-agritech-platform-ninjacart-reports-rs-1705-crore-revenue-in-fy25-loss-at-rs-256-crore-11458917)
[^62]: [entrackr.com](https://entrackr.com/2024/07/waycool-posts-rs-1251-cr-revenue-and-rs-686-cr-loss-in-fy23)
[^63]: [kaarobari.com](https://kaarobari.com/en/guides/ondc-seller-app-fees-comparison)
[^64]: [nikhilsharma.com](https://nikhilsharma.com/library/ondc-channel-or-distraction)
[^65]: [inc42.com](https://inc42.com/buzz/ondc-again-delays-network-fee-implementation)
[^66]: [business-standard.com](https://business-standard.com/companies/news/ondc-retail-decline-incentive-cuts-service-fee-growth-mobility-logistics-125032700419_1.html)
[^67]: [startupnews.fyi](https://startupnews.fyi/2025/11/28/ondcs-fy25-loss-narrows-to-rs-147-crore-even-as-expenses-stay-high-revenue-more-than-doubles/)
[^68]: [entrackr.com](https://entrackr.com/fintrackr/magicpin-triples-revenue-to-rs-870-cr-in-fy24-cuts-losses-8710385)
[^69]: [outlookbusiness.com](https://outlookbusiness.com/news/gem-slashes-transaction-charges-levied-on-sellers-service-providers-for-public-procurement)
[^70]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Aadhaar)
[^71]: [india.com](https://india.com/technology/from-consent-to-verification-decoding-the-impact-of-indias-new-aadhaar-authentication-rules-8231916/)
[^72]: [barandbench.com](https://barandbench.com/view-point/meity-notifies-final-digital-personal-data-protection-rules-2025)
[^73]: [newsonair.gov.in](https://newsonair.gov.in/govt-amends-national-highways-fee-rules-2026-to-strengthen-toll-compliance-and-digital-enforcement)
