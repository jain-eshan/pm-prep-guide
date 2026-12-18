---
id: i17-banking-lending-cards-primer
title: "Banking, lending and cards: industry primer"
section: industries
order: 18
minutes: 100
level: reference
status: researched-unchecked
as_of: 2026-11-16
summary: "The industry primer research behind the Banking, lending and cards brief."
group: industries
industry: i17-banking-lending-cards
prereqs: [i17-banking-lending-cards]
related: [i17-banking-lending-cards-companies, i17-banking-lending-cards-questions, i17-banking-lending-cards-voices]
tags: [industry-playbook, banking-and-lending]
---

# Banking, lending and cards: industry primer

Part of the [Banking, lending and cards](#i17-banking-lending-cards) brief.

Full breakdowns: [HDFC Bank](#i17-banking-lending-cards-companies~hdfc-bank), [ICICI Bank](#i17-banking-lending-cards-companies~icici-bank), [SBI YONO](#i17-banking-lending-cards-companies~sbi-yono), [Kotak Mahindra Bank](#i17-banking-lending-cards-companies~kotak-mahindra-bank-kotak811), [Slice](#i17-banking-lending-cards-companies~slice), [Navi](#i17-banking-lending-cards-companies~navi), [KreditBee](#i17-banking-lending-cards-companies~kreditbee), [Bajaj Finserv](#i17-banking-lending-cards-companies~bajaj-finserv), [Jupiter](#i17-banking-lending-cards-companies~jupiter), [Chime](#i17-banking-lending-cards-companies~chime), [Revolut](#i17-banking-lending-cards-companies~revolut), [Nubank](#i17-banking-lending-cards-companies~nubank) and [Capital One](#i17-banking-lending-cards-companies~capital-one). [Short cards](#i17-banking-lending-cards-companies~short-cards) for 10 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read on. Write where you got stuck. Each prompt names where to look.

**1. You are a PM at Navi. The company wants a credit card for its UPI and loan users. Who is the first user, and what does the card do that a bank card does not?** Name the user moment, the credit risk you accept and the number you watch after 30 days. See Question bank 1, Navi card.

**2. You are asked to find the issues in ICICI Bank's iMobile Pay and improve it. What do you say?** Name two leaks by user type and one metric. See Question bank 7, ICICI card.

**3. Cards in force grew about 10% but September spend fell year on year. Find the cause.** Name the cuts (issuer, category, online against in-store, spend per card) before any cause. See Strategic question 7.

**4. A digital lender sees personal-loan disbursals fall 15% in a week. What do you check first?** Separate measurement, release, partner and rule causes before demand. See Question bank 32.

**5. A bank wants to stop mule accounts and scam payments without freezing honest users. Where does AI help, and where does it not?** Name the false-positive cost and the human check. See Question bank 30.
:::

## Industry primer

### What job the industry does

**Banks, card issuers and lenders hold other people's idle money, lend it to people who need it now, move payments between the two, and earn from the spread, the fees and the data, while carrying the risk that some borrowers never repay.**

India's scheduled banks held Rs 284.37 lakh crore of deposits and Rs 232.54 lakh crore of loans on 15 Oct 2026, with credit growing 17.94% a year against 16.60% for deposits.[^1] Loans are growing faster than deposits, so the credit-deposit ratio is about 82% (calculated) and deposit gathering is a product problem again. A PM in this industry works on four moments: opening an account (KYC friction), getting a limit or loan (credit decision), paying (rails and fraud), and being chased or helped when money is late (collections and service).

Five business models share the word "bank". The licence each one holds decides what it may do with the money.

| Model | Example | Who pays | The meter |
|---|---|---|---|
| Retail bank | HDFC Bank, SBI, ICICI Bank | Borrowers pay interest, depositors are paid less, merchants and customers pay fees | Net interest margin: HDFC Bank reported 3.32% on interest-earning assets in the quarter to 30 Sep 2026[^2][^3] |
| Card issuer | SBI Card, HDFC Bank cards, Capital One | Merchants pay interchange, cardholders pay interest and fees | Spend per card, revolve rate and credit cost: Capital One's domestic card charge-off rate was 3.98% in Q3 2026[^4] |
| NBFC and digital lender | Bajaj Finance, KreditBee, Moneyview | Borrowers pay interest and a processing fee | Yield less cost of funds less credit cost: Bajaj Finance's gross NPA was 1.06% on a Rs 5,84,624 crore book[^5] |
| Neobank | Chime, Nubank, Jupiter, Fi | Merchants pay interchange through a partner bank, members pay for instant loans and advances | Active members and revenue per member: Chime earned $270 per active member in Q3 2026[^6] |
| Buy now pay later | Simpl, LazyPay, Flipkart Pay Later, Klarna, Affirm | Merchants pay a discount, users pay late fees or interest | Approval rate against loss rate (no figure sourced here) |

::: idea
Ask four questions of any bank, card or lending product: who holds the licence and the balance sheet, who pays and on what meter, what does one bad loan cost, and which rule can switch the product off.
:::

### How the money works

**A bank earns the gap between what it lends at and what its deposits cost, a card business adds interchange and revolving interest, and a digital lender earns a high yield that lives or dies on credit cost.**

| Revenue or cost line | Who pays or bears it | Rate or size | As of | Chip |
|---|---|---|---|---|
| NII and NIM | Borrowers, net of depositors | HDFC Bank NII Rs 346.2 billion, NIM 3.32% on earning assets; SBI whole-bank NIM 2.94%; Nubank NIM 22.5%; Capital One 8.41% | Q2 to Q3 2026 |[^2][^7][^8][^4] |
| Fees | Customers | HDFC Bank other income Rs 138.3 billion (all non-interest income, not fees alone) | Qtr to 30 Sep 2026 |[^2] |
| Interchange | Merchant, through the acquirer | Chime payments revenue $444.4M, 61.9% of revenue (calculated); India UPI and RuPay debit carry zero MDR since 1 Jan 2020 | Qtr to 30 Sep 2026 |[^9][^10] |
| Forex markup | Customers spending abroad | No figure confirmed in pages opened <span class="badge unconfirmed">Unconfirmed</span> | n/a | n/a |
| Processing fees | Borrower, collected at disbursal | Assumption: 2% of the loan plus 18% GST | n/a | assumption |
| DSA and co-lending | Lender pays the partner; partners share the loan | Co-lender keeps at least 10% of each loan; default guarantee capped at 5% | From 1 Jan 2026 |[^11] |
| Float and CASA | Bank gets cheap funds | HDFC Bank average CASA Rs 9,712 billion of Rs 31,664 billion average deposits, about 30.7% (calculated) | Qtr to 30 Sep 2026 |[^2] |
| Cost of funds | The bank | HDFC Bank 4.4%, flat on the quarter | Qtr to 30 Sep 2026 |[^3] |
| Credit cost | The lender | HDFC Bank 0.44%; SBI 0.22%; Capital One card charge-offs 3.98% | Q2 to Q3 2026 |[^2][^7][^4] |
| Cost-to-income | The bank | HDFC Bank 39.1%; Nubank efficiency ratio 19.5% | Q2 2026 |[^2][^12] |

<figure class="chart"><figcaption><b>How HDFC Bank turned revenue into profit, quarter to 30 Sep 2026 (Rs billion)</b> <em>Rs billion</em><span class="cs"> HDFC Bank Q2 FY27, board-approved 17 Oct 2026. Net interest income 346.2, other income 138.3, operating expenses 189.7 (cost-to-income 39.1 percent), provisions 35.7, profit after tax 195.1. Tax and other is the residual, 64.0 (calculated). The steps sum to the reported profit (calculated).[^2][^3]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="How HDFC Bank turned revenue into profit, quarter to 30 Sep 2026 (Rs billion) (Rs billion)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">150.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">300.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">450.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">600.0</text><rect class="bar s1" x="66.2" y="117.8" width="73.2" height="136.2"/><text class="vl" x="102.8" y="113.8" text-anchor="middle">346.2</text><text class="ax" x="102.8" y="270" text-anchor="middle">Net interest</text><text class="ax" x="102.8" y="282" text-anchor="middle">income</text><rect class="bar s3" x="167.9" y="63.4" width="73.2" height="54.4"/><text class="vl" x="204.5" y="59.4" text-anchor="middle">138.3</text><text class="ax" x="204.5" y="270" text-anchor="middle">Other income</text><rect class="bar s2" x="269.6" y="63.4" width="73.2" height="74.6"/><text class="vl" x="306.2" y="59.4" text-anchor="middle">-189.7</text><text class="ax" x="306.2" y="270" text-anchor="middle">Operating</text><text class="ax" x="306.2" y="282" text-anchor="middle">expenses</text><rect class="bar s2" x="371.2" y="138.0" width="73.2" height="14.0"/><text class="vl" x="407.8" y="134.0" text-anchor="middle">-35.7</text><text class="ax" x="407.8" y="270" text-anchor="middle">Provisions</text><rect class="bar s2" x="472.9" y="152.1" width="73.2" height="25.2"/><text class="vl" x="509.5" y="148.1" text-anchor="middle">-64.0</text><text class="ax" x="509.5" y="270" text-anchor="middle">Tax and other</text><rect class="bar s1" x="574.6" y="177.3" width="73.2" height="76.7"/><text class="vl" x="611.2" y="173.3" text-anchor="middle">195.1</text><text class="ax" x="611.2" y="270" text-anchor="middle">Profit after tax</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

The chart shows why a bank PM cares about two lines. Operating expenses take about 39 paise of every rupee of revenue at HDFC Bank, and provisions take about 7 paise (calculated), so a small move in the cost of funds or credit cost changes profit faster than a new feature does. Rates matter here: the Monetary Policy Committee raised the repo rate by 25 basis points to 5.50% at its 5 to 7 Oct 2026 meeting and moved to a calibrated tightening stance.[^13][^14]

A card issuer and a digital lender add a second meter. The card issuer earns interchange on every swipe whether or not the customer revolves, while the lender earns interest only on balances outstanding, so spend growth and credit growth are different levers. Margin is not comparable across rows: Nubank's 22.5% NIM is a high-yield unsecured book in Brazil, not a better bank than SBI.

### Model P&Ls {fold}

**Banking and lending look like one business but are four: a full-service bank lives on the spread between loans and deposits and keeps about Rs 1.78 of every Rs 100 of assets, a card issuer lives on fees and revolving interest and keeps about Rs 1,362 on a card that brings in Rs 9,292, and the difference is who pays for funding and who carries the credit loss.**

These are representative unit P&Ls built from the latest filings, not any one company's accounts. Each uses the closest listed company as a proxy and says on every line whether it is sourced or an assumption. This H3 holds four models: a full-service retail bank, a credit card issuer, a digital personal-loan lender or NBFC and a neobank. This part sets out the first two; a second part adds the lender and the neobank and ends with the side-by-side table. Figures are for the September 2026 quarter (Q2 FY27) unless stated, annualised by four, and current to 15 Nov 2026.

| Model | Proxy | Unit | Base and period | Revenue anchor |
|---|---|---|---|---|
| Full-service retail bank | HDFC Bank (ICICI Bank as contrast) | Rs 100 of average assets | Standalone, quarter to 30 Sep 2026, x4 | Net interest income Rs 34,619 crore, other income Rs 13,831 crore[^15] |
| Credit card issuer | SBI Card | One average card in force for a year | Quarter to 30 Sep 2026, x4 | Total income Rs 5,302 crore on 2.32 crore cards[^16][^17] |

#### Full-service retail bank (proxy: HDFC Bank, ICICI Bank or SBI latest annual or Q2 FY27 numbers; unit: Rs 100 of average assets)

**A full-service bank turns Rs 100 of assets into Rs 4.42 of net revenue, 71% of it the spread between what loans and investments earn and what deposits and borrowings cost, and keeps Rs 1.78 after Rs 1.73 of running cost, Rs 0.33 of provisions and Rs 0.58 of tax; the profit is made in the spread and the cost line, and fees only decorate it.**

Unit and base: HDFC Bank standalone results for the quarter to 30 Sep 2026, annualised by four (calculated), per Rs 100 of average total assets. The bank does not print average assets, so it is backed out of the reported net interest margin (NIM) of 3.16% on total assets: Rs 34,619 crore x 4 / 3.16% is about Rs 43.8 lakh crore (calculated)[^18]. The check works: annualised profit after tax over that base is 1.781%, against a reported return on assets of 1.78%[^19] (calculated). The standalone filing prints profit after tax as Rs 19,609.96 crore in the table but its own lines foot to Rs 19,509.96 crore, which matches the press release's Rs 195.1 billion, so this page uses the footed figure[^15]. Shares are of net revenue (net interest income plus other income), so the two interest lines run above 100%.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Interest earned | Rs 7.62 | 172% | Loans, investments and cash balances x yield; yield on assets 7.6%. Of the Rs 7.62, advances give Rs 5.97, investments Rs 1.39 and RBI balances and other Rs 0.25 | Rs 83,427 crore, advances Rs 65,458 crore[^15]; yield[^19] |
| Interest expended | -Rs 4.46 | 101% | Deposits and borrowings x cost; cost of funds about 4.4%, CASA (current and savings) 31.6% of deposits | Rs 48,807 crore[^15]; cost of funds[^20]; CASA[^18] |
| **Net interest income** | **Rs 3.16** | **71%** | Spread on assets; NIM 3.16% on total assets, 3.32% on interest-earning assets | Rs 346.2 billion[^18][^19] |
| Fees and commissions | +Rs 0.88 | 20% | Cards, payments, loan processing, third-party products sold through branches and apps; 70% of other income | Rs 96.9 billion[^18] |
| Other non-interest income | +Rs 0.38 | 9% | Foreign exchange and derivatives (Rs 15.5 billion), trading gains (Rs 7.8 billion), recoveries and dividends (Rs 18.1 billion) | Rs 138.3 billion total less fees[^18] (calculated) |
| **Net revenue** | **Rs 4.42** | **100%** | Net interest income plus other income | Rs 484.5 billion[^19] |
| Staff cost | -Rs 0.62 | 14% | Branch and head-office headcount x pay; mostly fixed or stepped | Rs 6,774 crore[^15] |
| Other operating cost | -Rs 1.11 | 25% | Branches, technology, card and payment processing, marketing, collections (assumption on the split; the filing gives only the total) | Rs 12,193 crore[^15] |
| **Pre-provision profit** | **Rs 2.69** | **61%** | Net revenue less running cost; cost to income 39.1% | Rs 294.8 billion (calculated)[^19] |
| Provisions | -Rs 0.33 | 7% | Average loans x credit cost; total credit cost ratio 0.44% of loans, GNPA 1.11% | Rs 3,574 crore[^15]; ratios[^18] |
| **Profit before tax** | **Rs 2.36** | **53%** | Pre-provision profit less provisions | Rs 25,910 crore[^15] |
| Tax | -Rs 0.58 | 13% | About 24.7% of profit before tax (calculated) | Rs 6,400 crore[^15] |
| **Profit after tax** | **Rs 1.78** | **40%** | Return on assets 1.78% | Rs 19,510 crore[^15]; Rs 195.1 billion[^18] |

<figure class="chart"><figcaption><b>Full-service retail bank: Rs 100 of average assets to profit after tax (Rs)</b> <em>Rs</em><span class="cs"> Representative unit P&L, not company accounts. HDFC Bank standalone Q2 FY27 (quarter ended 30 Sep 2026), annualised (x4), per Rs 100 of average assets implied by the reported 3.16% NIM, as of 15 Nov 2026. Anchors:[^15][^18][^19]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Full-service retail bank: Rs 100 of average assets to profit after tax (Rs) (Rs)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">2.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">4.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">6.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">8.00</text><rect class="bar s1" x="58.6" y="29.2" width="33.8" height="224.8"/><text class="vl" x="75.5" y="25.2" text-anchor="middle">7.62</text><text class="ax" x="79.5" y="268" text-anchor="end" transform="rotate(-35 79.5 268)">Interest earned</text><rect class="bar s2" x="105.5" y="29.2" width="33.8" height="131.6"/><text class="vl" x="122.4" y="25.2" text-anchor="middle">-4.46</text><text class="ax" x="126.4" y="268" text-anchor="end" transform="rotate(-35 126.4 268)">Interest expended</text><rect class="bar s1" x="152.4" y="160.8" width="33.8" height="93.2"/><text class="vl" x="169.3" y="156.8" text-anchor="middle">3.16</text><text class="ax" x="173.3" y="268" text-anchor="end" transform="rotate(-35 173.3 268)">Net interest income</text><rect class="bar s3" x="199.3" y="134.8" width="33.8" height="26.0"/><text class="vl" x="216.2" y="130.8" text-anchor="middle">0.88</text><text class="ax" x="220.2" y="268" text-anchor="end" transform="rotate(-35 220.2 268)">Fees and commissions</text><rect class="bar s3" x="246.3" y="123.6" width="33.8" height="11.2"/><text class="vl" x="263.2" y="119.6" text-anchor="middle">0.38</text><text class="ax" x="267.2" y="268" text-anchor="end" transform="rotate(-35 267.2 268)">Other non-interest income</text><rect class="bar s1" x="293.2" y="123.6" width="33.8" height="130.4"/><text class="vl" x="310.1" y="119.6" text-anchor="middle">4.42</text><text class="ax" x="314.1" y="268" text-anchor="end" transform="rotate(-35 314.1 268)">Net revenue</text><rect class="bar s2" x="340.1" y="123.6" width="33.8" height="18.3"/><text class="vl" x="357.0" y="119.6" text-anchor="middle">-0.62</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Staff cost</text><rect class="bar s2" x="387.0" y="141.9" width="33.8" height="32.7"/><text class="vl" x="403.9" y="137.9" text-anchor="middle">-1.11</text><text class="ax" x="407.9" y="268" text-anchor="end" transform="rotate(-35 407.9 268)">Other operating cost</text><rect class="bar s1" x="434.0" y="174.6" width="33.8" height="79.4"/><text class="vl" x="450.8" y="170.6" text-anchor="middle">2.69</text><text class="ax" x="454.8" y="268" text-anchor="end" transform="rotate(-35 454.8 268)">Pre-provision profit</text><rect class="bar s2" x="480.9" y="174.6" width="33.8" height="9.7"/><text class="vl" x="497.8" y="170.6" text-anchor="middle">-0.33</text><text class="ax" x="501.8" y="268" text-anchor="end" transform="rotate(-35 501.8 268)">Provisions</text><rect class="bar s1" x="527.8" y="184.4" width="33.8" height="69.6"/><text class="vl" x="544.7" y="180.4" text-anchor="middle">2.36</text><text class="ax" x="548.7" y="268" text-anchor="end" transform="rotate(-35 548.7 268)">Profit before tax</text><rect class="bar s2" x="574.7" y="184.4" width="33.8" height="17.1"/><text class="vl" x="591.6" y="180.4" text-anchor="middle">-0.58</text><text class="ax" x="595.6" y="268" text-anchor="end" transform="rotate(-35 595.6 268)">Tax</text><rect class="bar s1" x="621.6" y="201.5" width="33.8" height="52.5"/><text class="vl" x="638.5" y="197.5" text-anchor="middle">1.78</text><text class="ax" x="642.5" y="268" text-anchor="end" transform="rotate(-35 642.5 268)">Profit after tax</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Rupee amounts per unit are rounded to the paisa and each subtotal is the sum above it (calculated, checked with a script); the profit before tax bar is one paisa below the unrounded Rs 2.365. ICICI Bank is the contrast: in the same quarter its NIM was 4.18% (4.30% a year earlier), net interest income Rs 25,339 crore and profit after tax Rs 14,843 crore[^21]. The research did not open a source that explains the margin gap, so treat any reason as a hypothesis to test (an inference).

**Cost and revenue functions.**
- Net interest income = average earning assets x asset yield less average funding x cost of funds. At HDFC's size, 10 basis points of margin on Rs 43.8 lakh crore is about Rs 4,400 crore a year (calculated). Every deposit rupee costs the bank something, but a current or savings rupee costs far less than a term deposit, so CASA (31.6%) is the cheapest lever[^18].
- Operating cost = branches, people and technology. These are mostly fixed or step costs: a new branch or a tech platform costs the same whether it serves 10,000 or 100,000 customers, so cost to income (39.1%) falls only when revenue per unit of cost rises. In the quarter net revenue grew 5.6% and operating cost 5.5%, so the ratio barely moved (calculated from[^19]).
- Provisions = average loans x credit cost (0.44%). This is variable and cyclical, and it is where a retail loan book (cards, personal loans, microfinance) shows stress first[^18].
- Fees = volume x take rate on payments, cards, forex and distribution. They need no balance sheet, so they lift return on assets without lifting funding need.

**Where it leaks.**
- Margin: NIM is 3.16% against ICICI Bank's 4.18%, and the bank's deposits grew 18.8% against 16.4% for advances (calculated from the filing), so the advances-to-deposits ratio fell from 98.0% to 96.0%[^15]. Idle deposits cost interest and earn little. The line hit is net interest income; the shareholder bears it.
- Funding mix: CASA was 31.6% of deposits in Sep 2026[^18] against 38% in HDFC Bank's Q3 FY24 deck (Dec 2023)[^22]. Interest expended grew 8.1% against 8.8% for interest earned this quarter (calculated)[^15], so funding cost is not yet outrunning yield, but each point of CASA lost raises the funding bill. The depositor gains; the line hit is interest expended.
- Fees: other income fell 3.6% year on year, from Rs 14,350 crore to Rs 13,831 crore (calculated)[^15]. The line hit is other non-interest income.
- Cost: 14% of net revenue goes to staff and 25% to other operating cost. A customer who walks into a branch for a service a phone could handle is the leak (an inference). The line hit is other operating cost.
- Credit: provisions rose 2.1% year on year to Rs 3,574 crore (calculated)[^15]. A fall in the 1.11% gross NPA ratio can hide a rise in write-offs, so ask for both[^18].

**Probe in a case.**
- Net interest income: ask for yield on assets, cost of funds and CASA ratio over eight quarters. Decide whether a loan-growth push (yield) or a deposit push (cost) is cheaper per paisa of margin.
- Interest expended: ask what a rupee of CASA costs against a term-deposit rupee. A savings-account feature that lifts balances by 5% is worth the interest saved, not the balance (an inference).
- Fees: ask which fees are tied to a customer's second product (card, insurance, mutual fund) and what share of customers hold only a salary account. Cross-sell moves this line without moving the balance sheet.
- Other operating cost: ask the cost to serve per digital and per branch customer. Moving a service to the app cuts cost only if the branch cost falls too.
- Provisions: ask for credit cost by product, vintage and the share of unsecured loans, then decide where to tighten. ICICI Bank NRI and iMobilePay questions have been reported in interviews[^23][^24].
- Return on assets: ask what 10 basis points of margin or 5 points of cost to income is worth, using the figures above, before proposing any feature.

#### Credit card issuer (proxy: SBI Card, plus HDFC Bank and ICICI card disclosures; unit: one active card for a year, or Rs 100 of average receivables, state which)

**A card issuer earns Rs 9,292 a year on an average card, of which fees and interest split almost evenly, and keeps Rs 1,362 after Rs 1,380 of funding, Rs 4,644 of running cost and Rs 1,436 of credit loss; the margin is won on how many cards actually spend and how few borrowers default, not on how many cards are issued.**

Unit and base: one average card in force for a year, not Rs 100 of receivables. SBI Card's quarter to 30 Sep 2026, multiplied by four, divided by 2.28 crore average cards. The company reports 2.32 crore cards at quarter end and spends of Rs 194,000 per card annualised, so average cards are taken as Rs 110,689 crore x 4 / Rs 194,000 (calculated)[^17]. HDFC Bank and ICICI Bank do not publish card-level P&Ls in the documents the research opened; HDFC's earnings call gave only new card issuance of 1.4 million in the quarter[^20]. Shares are of total income, which includes other income of Rs 161 crore. For the asset view, SBI Card's own deck shows the same quarter per Rs 100 of average assets: revenue 30.3, finance costs 4.5, operating costs 15.1, credit costs 4.7, taxes 1.5 and return on average assets 4.4 (reported figures are rounded)[^17]. A bank earns 1.78 on the same measure, so the issuer is a thinner balance sheet that earns a lot more per rupee of assets and funds itself at 4.2 times its equity[^17].

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Interest income | Rs 4,401 | 47% | Average receivables x yield (16.1%); only the 22% of the book that revolves pays interest, with 45% transactors and 33% on EMI | Rs 2,511 crore[^16][^17] |
| Fee and commission income | +Rs 4,266 | 46% | Interchange on spends (Rs 194,000 per card a year), annual and joining fees, late fees, processing fees | Rs 2,434 crore[^16] |
| Other income | +Rs 625 | 7% | Business development incentive income Rs 188 crore, other income Rs 161 crore, services and insurance commission Rs 8 crore | Rs 357 crore (calculated)[^16] |
| **Total income** | **Rs 9,292** | **100%** | Sum of the three | Rs 5,302 crore[^16][^25] |
| Finance costs | -Rs 1,380 | 15% | Borrowings Rs 47,850 crore x cost of funds 6.6% (Rs 3,158 crore a year against Rs 3,149 crore booked, calculated) | Rs 787 crore[^16]; COF[^17] |
| Fee and commission expense | -Rs 586 | 6% | Not broken out in the deck; typically payment, network and partner costs (assumption) | Rs 334 crore[^16] |
| Operating and other expenses | -Rs 3,684 | 40% | New card acquisition (11.06 lakh accounts in the quarter), rewards, collections, technology and marketing; the deck does not split them | Rs 2,102 crore[^16][^17] |
| Staff and depreciation | -Rs 374 | 4% | Employee benefits Rs 181 crore plus depreciation Rs 33 crore; small because sales and collections are largely outsourced (assumption) | Rs 214 crore (calculated)[^16] |
| Credit cost (impairment) | -Rs 1,436 | 15% | Receivables x gross credit cost (5.6%); write-offs Rs 849 crore, recoveries Rs 159 crore in the quarter | Rs 819 crore[^16]; rates[^17] |
| **Profit before tax** | **Rs 1,832** | **20%** | Income less all costs | Rs 1,046 crore[^16] |
| Tax | -Rs 470 | 5% | About 25.6% of profit before tax (calculated) | Rs 268 crore[^16] |
| **Profit after tax** | **Rs 1,362** | **15%** | Return on average assets 4.4%, on equity 18.4% | Rs 778 crore[^16][^25]; ratios[^17] |

<figure class="chart"><figcaption><b>Credit card issuer: one average card in force for a year to profit after tax (Rs)</b> <em>Rs</em><span class="cs"> Representative unit P&L, not company accounts. SBI Card Q2 FY27 (quarter ended 30 Sep 2026) x4, divided by 2.28 crore average cards (calculated from reported spends per card), as of 15 Nov 2026. Anchors:[^16][^17]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Credit card issuer: one average card in force for a year to profit after tax (Rs) (Rs)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">2,500</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">5,000</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">7,500</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">10,000</text><rect class="bar s1" x="59.1" y="150.1" width="36.6" height="103.9"/><text class="vl" x="77.4" y="146.1" text-anchor="middle">4,401</text><text class="ax" x="81.4" y="268" text-anchor="end" transform="rotate(-35 81.4 268)">Interest income</text><rect class="bar s3" x="110.0" y="49.5" width="36.6" height="100.7"/><text class="vl" x="128.2" y="45.5" text-anchor="middle">4,266</text><text class="ax" x="132.2" y="268" text-anchor="end" transform="rotate(-35 132.2 268)">Fee and commission income</text><rect class="bar s3" x="160.8" y="34.7" width="36.6" height="14.8"/><text class="vl" x="179.1" y="30.7" text-anchor="middle">625</text><text class="ax" x="183.1" y="268" text-anchor="end" transform="rotate(-35 183.1 268)">Other income</text><rect class="bar s1" x="211.6" y="34.7" width="36.6" height="219.3"/><text class="vl" x="229.9" y="30.7" text-anchor="middle">9,292</text><text class="ax" x="233.9" y="268" text-anchor="end" transform="rotate(-35 233.9 268)">Total income</text><rect class="bar s2" x="262.4" y="34.7" width="36.6" height="32.6"/><text class="vl" x="280.8" y="30.7" text-anchor="middle">-1,380</text><text class="ax" x="284.8" y="268" text-anchor="end" transform="rotate(-35 284.8 268)">Finance costs</text><rect class="bar s2" x="313.3" y="67.3" width="36.6" height="13.8"/><text class="vl" x="331.6" y="63.3" text-anchor="middle">-586</text><text class="ax" x="335.6" y="268" text-anchor="end" transform="rotate(-35 335.6 268)">Fee and commission expense</text><rect class="bar s2" x="364.1" y="81.1" width="36.6" height="86.9"/><text class="vl" x="382.4" y="77.1" text-anchor="middle">-3,684</text><text class="ax" x="386.4" y="268" text-anchor="end" transform="rotate(-35 386.4 268)">Operating and other expenses</text><rect class="bar s2" x="415.0" y="168.0" width="36.6" height="8.8"/><text class="vl" x="433.3" y="164.0" text-anchor="middle">-374</text><text class="ax" x="437.3" y="268" text-anchor="end" transform="rotate(-35 437.3 268)">Staff and depreciation</text><rect class="bar s2" x="465.8" y="176.9" width="36.6" height="33.9"/><text class="vl" x="484.1" y="172.9" text-anchor="middle">-1,436</text><text class="ax" x="488.1" y="268" text-anchor="end" transform="rotate(-35 488.1 268)">Credit cost (impairment)</text><rect class="bar s1" x="516.6" y="210.8" width="36.6" height="43.2"/><text class="vl" x="534.9" y="206.8" text-anchor="middle">1,832</text><text class="ax" x="538.9" y="268" text-anchor="end" transform="rotate(-35 538.9 268)">Profit before tax</text><rect class="bar s2" x="567.5" y="210.8" width="36.6" height="11.1"/><text class="vl" x="585.8" y="206.8" text-anchor="middle">-470</text><text class="ax" x="589.8" y="268" text-anchor="end" transform="rotate(-35 589.8 268)">Tax</text><rect class="bar s1" x="618.3" y="221.9" width="36.6" height="32.1"/><text class="vl" x="636.6" y="217.9" text-anchor="middle">1,362</text><text class="ax" x="640.6" y="268" text-anchor="end" transform="rotate(-35 640.6 268)">Profit after tax</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Each rupee amount is rounded to the whole rupee and each subtotal is the sum above it (calculated, checked with a script); profit before tax and profit after tax are one rupee below the unrounded figures. The cost-to-income ratio that SBI Card reports, 58.7%, is operating cost of Rs 2,649 crore over total income less finance costs, which equals the sum of the three middle cost lines above (calculated)[^17].

**Cost and revenue functions.**
- Interest income = average receivables x yield. Only revolvers pay it, so the revolver share (22%) is the lever; the transactor (45%) pays no interest and earns the issuer interchange only[^17].
- Spend-linked fee income = spend per card x interchange rate. A third-party summary of the earnings call puts interchange at about 1.35% of spends, which would be Rs 2,619 per card, 61% of fee income (calculated) <span class="badge unconfirmed">Unconfirmed</span>[^26]. Interchange scales with spend at almost no extra cost, so it is the best revenue per rupee of risk.
- Funding cost = borrowings x cost of funds (6.6%). An issuer without deposits pays market rates, which is why SBI Card pays 6.6% on its funds against about 4.4% for HDFC Bank[^20], and why finance costs take 15% of its income.
- Credit cost = receivables x loss rate. It is variable and cyclical: impairment fell 36.6% year on year while receivables fell 2.5% (calculated), the main reason profit after tax rose 74.8%[^16].

**Where it leaks.**
- Credit loss: Rs 1,436 of every Rs 9,292 a card earns goes to impairment. The line hit is credit cost; unsecured borrowers who stop paying cost the issuer twice, in the loss and in the collections spend.
- Idle cards: only 53% of retail cards were active in the last 30 days[^17]. Cards that do not spend earn no interchange, but a card still costs to issue and service (an inference). The line hit is operating cost.
- Growth without balance: cards rose 7.9% year on year while receivables fell 2.5% and total spends rose 3.4% (calculated)[^17][^16]. Each new card brings less. The line hit is interest income.
- Costs rising faster than interest: fee and commission expense rose 24.1% and the operating line 3.9%, against interest income up 0.8% (calculated)[^16]. The line hit is fee and commission expense.
- Fee regulation: an analyst on the call pointed to regulatory focus on cutting fee income across lenders (third-party summary) <span class="badge unconfirmed">Unconfirmed</span>[^26]. The line hit is fee income; the cardholder pays today and gains if it falls.

**Probe in a case.**
- Credit cost: ask gross and net credit cost by vintage, by income band and by revolver or transactor. Tightening approvals cuts loss but cuts growth, so ask the cost per approved card.
- Fee income: ask the spend per card by segment and the interchange rate by category (travel, online, UPI on RuPay credit). A co-brand that lifts spend per card (Rs 167,000 retail, Rs 194,000 with corporate) earns more fee income at no funding cost[^17].
- Operating cost: ask the cost to acquire a card and its payback period, and how much of the Rs 3,684 is rewards. Rewards that lift spend must beat their own cost.
- Interest income: ask what lifts revolver share safely. A pay-in-instalments feature (EMI) raises yield, but only if the borrower can pay it back.
- Funding: ask what an extra 50 basis points of cost of funds does to margin on Rs 47,850 crore of borrowings (about Rs 240 crore a year, calculated).
- Launch case: when asked to launch a card, set the three lines (spend per card, revolver share, credit cost) before any feature. Interviewers have reported a Navi credit card launch and a BNPL growth question[^27][^28].

#### Digital personal-loan lender or NBFC (proxy: Bajaj Finance, plus KreditBee or other disclosures from DRHP or RHP filings or Moneyview, Fibe, Navi Finserv; unit: one Rs 50,000 loan for its life, or Rs 100 of average loan book, state which)

**A digital lender earned Rs 19.75 of income a year on each Rs 100 of managed loans in the quarter to September 2026 and kept Rs 4.64 before tax, because the cost of money (Rs 3.35), credit cost (Rs 4.94) and the sourcing and servicing bill inside other expenses (Rs 5.07) take 68% of income; Bajaj Finance, with cheaper money and 129 million customers to cross-sell, keeps Rs 6.04 on the same Rs 100.**

Unit and base: Rs 100 of average managed assets under management (AUM) for one year, not one Rs 50,000 loan; per-loan lifetime numbers are not disclosed by any lender the research found. The anchor is Moneyview, which listed on the NSE and filed consolidated results for the quarter to 30 September 2026: total income Rs 1,145.6 Cr, profit after tax Rs 200.7 Cr[^29][^30]. Managed AUM was Rs 23,892 Cr, up 6.1% on the quarter, of which 74.7% sits off the lender's own books with partner banks and NBFCs; on-book AUM was Rs 6,036 Cr[^31]. Average managed AUM is Rs 23,205 Cr (calculated here: Rs 23,892 Cr and the implied June figure of Rs 22,518 Cr). Every rupee line is the quarter x 4 / 23,205. Because most of the book is off balance sheet, finance cost and credit cost fall on a smaller base than the one in the denominator, so the per-Rs-100 ratios flatter a pure on-book lender; treat the table as a shape. Representative per-unit numbers rescaled from one company's filing, not its accounts.

| Line | Per unit (Rs) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Total income (base)** | **19.75** | **100%** | Interest on the on-book loans plus fees earned on off-book loans plus other income; the filing does not split interest from fees | Rs 1,145.6 Cr, up 42.4% on the year[^29][^30] |
| Finance costs | 3.35 | 17.0% | Average borrowings x cost of funds; variable with the on-book loan book | Rs 194.4 Cr; cost of borrowings 14.1%, down from 14.9%[^29][^31] |
| Credit cost (impairment) | 4.94 | 25.0% | Expected loss booked when a loan is disbursed, so rises with growth; GNPA 2.42%, collection efficiency 98.64% | Rs 286.5 Cr on Rs 7,701 Cr of disbursals, 3.7% (calculated)[^29][^31] |
| Other expenses (sourcing, marketing, collections, tech) | 5.07 | 25.7% | Cost per loan sourced x loans disbursed; mostly variable, falls as repeat borrowers replace new ones | Rs 293.9 Cr; the line mix is not split in the quarter (assumption: advertising is the largest part, as in the DRHP nine months to Dec 2025, Rs 315 Cr of Rs 2,080 Cr of expenses <span class="badge unconfirmed">Unconfirmed</span>)[^29][^32] |
| Employee benefit expense | 1.68 | 8.5% | Headcount x pay; a step cost that AI automation is meant to hold flat | Rs 97.4 Cr[^29] |
| Depreciation and amortisation | 0.07 | 0.4% | Fixed; small because the model is asset-light | Rs 4.2 Cr[^29] |
| **Total expenses** | **15.11** | **76.5%** | Sum of the five lines above | Rs 876.5 Cr[^29] |
| **Profit before tax** | **4.64** | **23.5%** | Total income less total expenses | Rs 269.2 Cr[^29][^30] |
| Tax | 1.18 | 6.0% | About 25.4% of profit before tax (calculated) | Rs 68.4 Cr[^29] |
| **Profit after tax** | **3.46** | **17.5%** | Profit before tax less tax | Rs 200.7 Cr[^29][^30] |
| Memo: operating cost ratio | 6.82 | 34.5% | Employee, other expenses and depreciation as a share of total income; the company says 34.5% against 38.4% a year ago | Rs 395.6 Cr (calculated)[^31] |

<figure class="chart"><figcaption><b>Digital lender: income to profit after tax (Rs per Rs 100 of average managed AUM, annualised)</b> <em>Rs</em><span class="cs"> Representative unit P&L, not company accounts: Moneyview consolidated, quarter to 30 Sep 2026, annualised (x4) and divided by average managed AUM of Rs 23,205 Cr (calculated). As of 15 Nov 2026. Anchors:[^29][^31][^30]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Digital lender: income to profit after tax (Rs per Rs 100 of average managed AUM, annualised) (Rs)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">5.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">10.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">15.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">20.00</text><rect class="bar s1" x="61.5" y="20.9" width="48.8" height="233.1"/><text class="vl" x="85.9" y="16.9" text-anchor="middle">19.75</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Total income</text><rect class="bar s2" x="129.3" y="20.9" width="48.8" height="39.5"/><text class="vl" x="153.7" y="16.9" text-anchor="middle">-3.35</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Finance costs</text><rect class="bar s2" x="197.0" y="60.5" width="48.8" height="58.3"/><text class="vl" x="221.4" y="56.5" text-anchor="middle">-4.94</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Credit cost</text><rect class="bar s2" x="264.8" y="118.8" width="48.8" height="59.8"/><text class="vl" x="289.2" y="114.8" text-anchor="middle">-5.07</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Other expenses</text><rect class="bar s2" x="332.6" y="178.6" width="48.8" height="19.8"/><text class="vl" x="357.0" y="174.6" text-anchor="middle">-1.68</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Employees</text><rect class="bar s2" x="400.4" y="198.4" width="48.8" height="1.0"/><text class="vl" x="424.8" y="194.4" text-anchor="middle">-0.07</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">Depreciation</text><rect class="bar s1" x="468.2" y="199.2" width="48.8" height="54.8"/><text class="vl" x="492.6" y="195.2" text-anchor="middle">4.64</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">Profit before tax</text><rect class="bar s2" x="535.9" y="199.2" width="48.8" height="13.9"/><text class="vl" x="560.3" y="195.2" text-anchor="middle">-1.18</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">Tax</text><rect class="bar s1" x="603.7" y="213.2" width="48.8" height="40.8"/><text class="vl" x="628.1" y="209.2" text-anchor="middle">3.46</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Profit after tax</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: Rs 19.75 less Rs 15.11 of expenses leaves Rs 4.64, and Rs 4.64 less Rs 1.18 of tax leaves Rs 3.46 (calculated, checked with a script). Now the same Rs 100 at Bajaj Finance, a deposit-and-bond funded NBFC (consolidated, Q2 FY27, annualised on average AUM of Rs 565,784 Cr, calculated from Rs 584,624 Cr at September and Rs 37,680 Cr added in the quarter)[^5].

| Per Rs 100 of average AUM, a year | Digital lender (Moneyview) | Bajaj Finance | Basis |
|---|---|---|---|
| Income after funding cost | 16.40 | 11.29 | Bajaj: net total income Rs 15,974 Cr, of which net interest income Rs 13,335 Cr[^5][^33] |
| Operating cost | 6.82 | 3.73 | Bajaj: 33.0% of net total income[^33][^34] |
| Credit cost | 4.94 | 1.53 | Bajaj: loan losses and provisions Rs 2,166 Cr, including a Rs 337 Cr management overlay; the company's own ratio is 1.56% of average assets under finance[^5][^34] |
| Profit before tax | 4.64 | 6.04 | Bajaj: Rs 8,537 Cr[^5][^33] |
| Profit after tax | 3.46 | 4.50 | Bajaj: Rs 6,367 Cr[^5][^34] |

The digital lender earns about Rs 5 more after funding on each Rs 100 (Rs 16.40 against Rs 11.29) and loses all of it, and more, on operating cost (Rs 3.1 more) and credit cost (Rs 3.4 more) (calculated). Bajaj's operating cost is Rs 5,271 Cr implied from the 33.0% ratio, not a reported rupee figure (calculated), and the Bajaj rows round to 0.01, so 11.29 less 3.73 less 1.53 shows 6.03 against the reported-profit figure of 6.04. Bajaj's cost of funds is given as 7.87% in one report and 7.31% in another, both down 9 basis points on the quarter; neither is shown as fact[^35][^36] <span class="badge unconfirmed">Unconfirmed</span>.

**Cost and revenue functions.**
- Income = on-book yield x on-book loans + fee rate x off-book loans originated. At 74.7% off book, a quarter in which partner banks lend less cuts income without cutting loans sourced (an inference)[^31].
- Finance cost = average borrowings x cost of funds. At 14.1%, the implied borrowings are about Rs 5,500 Cr (calculated here: Rs 194.4 Cr x 4 / 0.141), close to the Rs 6,036 Cr on book; each point of cost of funds is about Rs 55 Cr a year. It is variable with the book, and the rate is set by the credit rating (A- with positive outlook for the NBFC arm)[^31].
- Credit cost = disbursals x expected loss rate at origination + write-offs on older loans. It is front-loaded, so a quarter of fast growth shows more cost and less profit than the same book standing still (assumption on the accounting rule: expected-loss provisioning under Ind AS).
- Operating cost = loans sourced x cost per loan + servicing cost per live loan. Sourcing is variable; collections are the part automation can cut: the company says 67% of collection calls are handled by AI voice bots[^31].

**Where it leaks.**
- Cost of funds: the digital lender pays about 14.1% for borrowings against roughly 7.3% to 7.9% at Bajaj (calculated from the two quoted figures, <span class="badge unconfirmed">Unconfirmed</span>). The line hit is finance costs; the borrower pays through the loan rate.
- Credit cost: 25.0% of income against Bajaj's Rs 1.53 per Rs 100 of AUM; GNPA is 2.42% against Bajaj's 1.06%[^31][^5]. The line hit is credit cost; first-time borrowers and the lender's investors carry it.
- Sourcing: other expenses are 25.7% of income and recur for every new borrower. The line hit is other expenses; the case is how many of the 72 lakh active borrowers come back for a second loan[^30].
- Partner dependence: 74.7% of AUM is funded by others, so fee income depends on banks and NBFCs choosing to lend through the app (an inference). The line hit is total income; the partner lender holds the credit risk it is paid for.
- Growth outrunning provisions: Bajaj booked a Rs 337 Cr management overlay in the quarter while growing 26%[^34]. The line hit is credit cost; shareholders see it as lower profit before it shows as bad loans.

**Probe in a case.**
- Total income line: ask the on-book yield, the fee rate on off-book loans, and the share of fee income that is one-off processing fees against recurring servicing fees.
- Finance cost line: ask for the borrowing mix by lender and the spread over the loan yield; test what a rating upgrade, a bank partnership or deposit access would do to Rs 3.35.
- Credit cost line: ask for loss rates by vintage, by first or repeat borrower and by city tier; tie it to the reported Flipkart BNPL question, which grows 20% a month and asks what you would watch to avoid a default problem[^28].
- Other expenses line: ask cost per loan sourced by channel and the repeat-borrower share; cutting marketing lowers cost now and shrinks next year's book.
- Operating margin: ask which line the lender would cut first if the regulator caps fees or the loan rate (assumption: a regulatory change is a plausible follow-up).
- Interview context: an ICICI round was reported to cover credit, P2P, BNPL and monetisation[^37], and Navi's feedback says it wants people good with numbers and product sense[^38]; this P&L is the numbers.

#### Neobank, interchange-led (proxy: Chime 10-K or latest 10-Q, Nubank for contrast; unit: one active member per year)

**Chime earned about $270 of revenue per active member in the quarter to September 2026, 62% of it from card payments revenue, and kept $12.89 (4.8%) as operating profit after paying 16% of revenue in fraud and credit losses and 23.5% on sales and marketing; the margin is made on transaction costs and losses (74% transaction margin), not on deposits.**

Unit and base: one active member for one year, from the quarter to 30 September 2026 x 4, divided by 10.65M average active members (calculated here: 10.9M at September and about 10.4M at June, from about 500K added in the quarter). Revenue was $718.0M, up 32%, with 10.9M active members, up 20%, and an average revenue per active member (ARPAM) of $270[^6][^39]. The per-member revenue calculated here, $269.67 matches the reported $270. Chime is a financial technology company, not a bank; its accounts are held at The Bancorp Bank and Stride Bank[^40]. Costs include $17.1M of restructuring and $1.7M of stock-based charitable expense in the quarter, about $7.05 per member-year (calculated)[^39]. Representative per-unit numbers rescaled from one company's filing, not its accounts; lines are rounded to 0.01.

| Line | Per unit ($) | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Payments revenue (card interchange and related) | 166.76 | 61.8% | Purchase volume per member x take rate; the release labels it payments, read here as mainly interchange <span class="badge unconfirmed">Unconfirmed</span> | $444M, up 22%[^6][^39] |
| Platform-related revenue (MyPay, Instant Loans, other) | 102.91 | 38.2% | Advances and loans originated x fee rate; the growth line | $274M, up 52%[^6][^39] |
| **Revenue (base)** | **269.67** | **100%** | Sum of the two lines | $718.0M, up 32%[^6][^41] |
| Transaction costs (cost of revenue) | 27.02 | 10.0% | Processing, network and bank-partner fees; variable with card volume | $71.9M[^6] |
| **Gross profit** | **242.65** | **90.0%** | Revenue less transaction costs | $646.1M[^6] |
| Transaction and risk losses | 43.42 | 16.1% | Fraud, disputes and credit losses on advances; variable with volume and with MyPay | $115.6M, up 19%[^6][^41] |
| Member support and operations | 39.36 | 14.6% | Support agents and disputes handling per member; semi-variable | $104.8M[^6] |
| Sales and marketing | 63.27 | 23.5% | Spend per new member x gross additions plus referral and brand; step cost | $168.5M against $153.6M[^6] |
| Technology and development | 44.86 | 16.6% | Engineers and platform; fixed between product launches | $119.4M[^6] |
| General and administrative | 37.07 | 13.7% | Corporate cost; includes the quarter's restructuring charge, about $17M (assumption on which line holds it) | $98.7M[^6] |
| Depreciation and amortisation | 1.78 | 0.7% | Fixed; very small | $4.7M[^6] |
| **Total operating expenses** | **229.76** | **85.2%** | Sum of the six lines from losses to depreciation | $611.7M[^6] |
| **Operating result (margin)** | **12.89** | **4.8%** | Gross profit less operating expenses | $34.3M, against a $64.7M loss a year ago[^6] |
| Memo: transaction profit (transaction margin) | 199.23 | 73.9% | Revenue less transaction costs less transaction and risk losses; the company's non-GAAP margin of 74% | $530.5M[^6] |
| Memo: adjusted EBITDA | 51.57 | 19.1% | Operating result before stock pay, restructuring and other items the company adds back | $137.3M[^6] |
| Memo: net income | 16.42 | 6.1% | Operating result plus $9.7M of other income, less $0.25M tax | $43.7M, third straight GAAP profit[^6][^39] |

<figure class="chart"><figcaption><b>Neobank: revenue to operating result ($ per active member-year)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts: Chime GAAP, quarter to 30 Sep 2026, annualised (x4) and divided by 10.65M average active members (calculated). As of 15 Nov 2026. Anchors:[^6][^39]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Neobank: revenue to operating result ($ per active member-year) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.00</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">80.00</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">160.00</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">240.00</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">320.00</text><rect class="bar s1" x="60.5" y="55.1" width="43.9" height="198.9"/><text class="vl" x="82.5" y="51.1" text-anchor="middle">269.67</text><text class="ax" x="86.5" y="268" text-anchor="end" transform="rotate(-35 86.5 268)">Revenue</text><rect class="bar s2" x="121.5" y="55.1" width="43.9" height="19.9"/><text class="vl" x="143.5" y="51.1" text-anchor="middle">-27.02</text><text class="ax" x="147.5" y="268" text-anchor="end" transform="rotate(-35 147.5 268)">Transaction costs</text><rect class="bar s1" x="182.5" y="75.0" width="43.9" height="179.0"/><text class="vl" x="204.5" y="71.0" text-anchor="middle">242.65</text><text class="ax" x="208.5" y="268" text-anchor="end" transform="rotate(-35 208.5 268)">Gross profit</text><rect class="bar s2" x="243.5" y="75.0" width="43.9" height="32.0"/><text class="vl" x="265.5" y="71.0" text-anchor="middle">-43.42</text><text class="ax" x="269.5" y="268" text-anchor="end" transform="rotate(-35 269.5 268)">Transaction and risk losses</text><rect class="bar s2" x="304.5" y="107.1" width="43.9" height="29.0"/><text class="vl" x="326.5" y="103.1" text-anchor="middle">-39.36</text><text class="ax" x="330.5" y="268" text-anchor="end" transform="rotate(-35 330.5 268)">Member support</text><rect class="bar s2" x="365.5" y="136.1" width="43.9" height="46.7"/><text class="vl" x="387.5" y="132.1" text-anchor="middle">-63.27</text><text class="ax" x="391.5" y="268" text-anchor="end" transform="rotate(-35 391.5 268)">Sales and marketing</text><rect class="bar s2" x="426.5" y="182.8" width="43.9" height="33.1"/><text class="vl" x="448.5" y="178.8" text-anchor="middle">-44.86</text><text class="ax" x="452.5" y="268" text-anchor="end" transform="rotate(-35 452.5 268)">Technology</text><rect class="bar s2" x="487.5" y="215.8" width="43.9" height="27.3"/><text class="vl" x="509.5" y="211.8" text-anchor="middle">-37.07</text><text class="ax" x="513.5" y="268" text-anchor="end" transform="rotate(-35 513.5 268)">G&amp;A</text><rect class="bar s2" x="548.5" y="243.2" width="43.9" height="1.3"/><text class="vl" x="570.5" y="239.2" text-anchor="middle">-1.78</text><text class="ax" x="574.5" y="268" text-anchor="end" transform="rotate(-35 574.5 268)">D&amp;A</text><rect class="bar s1" x="609.5" y="244.5" width="43.9" height="9.5"/><text class="vl" x="631.5" y="240.5" text-anchor="middle">12.89</text><text class="ax" x="635.5" y="268" text-anchor="end" transform="rotate(-35 635.5 268)">Operating result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $269.67 less $27.02 leaves $242.65, and $242.65 less six cost lines of $229.76 leaves $12.89 (calculated, checked with a script). The company guides full-year 2026 revenue to $2.792B to $2.802B and adjusted EBITDA to $519M to $524M, so the fourth quarter is guided at a 21% to 22% adjusted EBITDA margin[^6].

The contrast, Nubank in the quarter to 30 June 2026 (its Q3 2026 release was not found on 15 Nov <span class="badge unconfirmed">Unconfirmed</span>): 139M customers, average revenue per active customer of about $17 a month, or about $204 a year (calculated), net income $1.1B, a cost of credit of $1.7B (about $49 per customer-year, calculated) and an efficiency ratio of 19.5%[^42]. Its gross profit mix is credit 41%, fees 25% and float 34%[^42]. Nubank makes money on lending its own deposits ($45.3B); Chime makes it mainly on swipes and short advances through partner banks.

**Cost and revenue functions.**
- Payments revenue = purchase volume per member x take rate. A third-party summary puts Q3 purchase volume at $38.5B, so $444M is about 1.15% of volume and each member spends about $14,460 a year on the card (calculated)[^41] <span class="badge unconfirmed">Unconfirmed</span>. The rate is set by networks and bank partners, not by Chime; whether the partner banks fall under the US debit interchange cap is worth checking <span class="badge unconfirmed">Unconfirmed</span>.
- Platform revenue = advances originated x fee rate. MyPay originations hit a record $5.3B in the quarter and the product has an annualised revenue rate above $500M[^39]. Fees rise with volume, but so do credit losses, so the line is variable at both ends.
- Transaction margin = 1 - transaction costs/revenue - losses/revenue = 1 - 10.0% - 16.1% = 73.9%. Transaction costs and losses are variable; support is semi-variable; technology and G&A are fixed, so adding members at a stable transaction margin adds almost pure profit. Losses were 17.9% of revenue a year ago (calculated here: $97.1M / $543.5M)[^6].
- Operating margin = transaction margin - support - marketing - technology - G&A - D&A, as shares of revenue: 73.9% - 14.6% - 23.5% - 16.6% - 13.7% - 0.7% = 4.8% (calculated). Marketing was 28.3% of revenue a year ago, so the improvement came from marketing and technology scale, not from a higher take rate (calculated).

**Where it leaks.**
- Interchange dependence: 61.8% of revenue is payments revenue, growing 22% against 52% for platform revenue[^39]. The line hit is revenue; a fall in card spend or in the rate lands on every member.
- Fraud and credit losses: $43.42 per member-year, 16.1% of revenue, and up 19% against revenue up 32%[^41]. The line hit is transaction and risk losses; members with a stolen card or a failed repayment, and Chime, feel it. The loan allowance was $73M on a $165M loan balance, 44% (calculated)[^41] <span class="badge unconfirmed">Unconfirmed</span>.
- Customer acquisition: sales and marketing is $63.27 per member-year, more than a fifth of revenue, and net additions were 1.8M over twelve months[^39]. The line hit is sales and marketing; the member who signs up for a bonus and leaves costs the most.
- Support load: $39.36 per member-year to answer disputes and locked accounts. The line hit is member support; members with frozen funds are the unhappiest and the likeliest to post about it (an inference).
- Partner banks: Chime holds no bank charter and depends on two partner banks for the accounts[^40]. The line hit is transaction costs and revenue; a partner bank's regulatory problem lands on Chime's members (an inference).

**Probe in a case.**
- Payments revenue line: ask purchase volume per member by direct-deposit and non-direct-deposit members; interchange follows the primary account, so the case is how to turn a second-wallet user into a salary account.
- Platform line: ask advance take-up by member, fee rate and loss rate by cohort; MyPay lifts revenue per member but raises the loss line (and consider the same guardrails question as Flipkart BNPL[^28]).
- Losses line: ask the split between fraud, disputes and credit losses; each has a different fix (limits, verification, underwriting).
- Marketing line: ask payback in months per member (acquisition cost / monthly gross profit per member) and the share of new members from referrals; at $242.65 gross profit a year, about $20 a month (calculated), the payback is short if cost per member is under about $100 (assumption).
- India translation: ask what replaces interchange where UPI carries no merchant fee (verify the current merchant discount rate rule <span class="badge unconfirmed">Unconfirmed</span>), which is why Indian neobanks lean on lending, cards or a partner bank's deposits.

#### Side by side

**The four banking models earn in four different places: a bank on the spread between loans and deposits, a card issuer on interest plus fees, a digital lender on a loan yield less funding and credit cost, and a neobank on card swipes plus short advances.**

| Model | Take rate or yield | Biggest cost | Path to profit | Capital intensity |
|---|---|---|---|---|
| Retail bank (see model 1) | Net interest margin plus fees on the book (figures in the retail bank model above) | Interest paid on deposits, then staff and branches | Cheap CASA funding and cost-to-income discipline | Very high: regulatory capital and reserves |
| Card issuer (see model 2) | Interest on revolving balances plus interchange and fees (figures in the card issuer model above) | Rewards, credit cost and acquisition | Revolve share, credit quality and spend per card | High: receivables funded on the balance sheet |
| Digital lender or NBFC (Moneyview, Bajaj) | Total income Rs 19.75 per Rs 100 of managed AUM for the digital lender; Bajaj Rs 11.29 after funding[^29][^5] | Credit cost and sourcing for the digital lender (25.0% and 25.7% of income); operating cost for Bajaj (33.0% of net income) | Cut funding cost and credit cost; grow repeat borrowers; Bajaj reaches 4.5% post-tax return on AUM[^33] | Medium to high: 25.3% of Moneyview's AUM is on book (calculated here: 100 less 74.7%)[^31] |
| Neobank (Chime) | Revenue $269.67 per active member; transaction margin 73.9%[^6] | Sales and marketing 23.5% of revenue, then fraud and credit losses 16.1% | Add members at stable transaction margin; fixed technology and G&A shrink as a share | Low: partner banks hold the accounts[^40] |

Convergence, line one: the lender and the neobank add balance sheet, and the banks add apps. Moneyview owns a rated NBFC and keeps a quarter of its managed loans on its own book[^31]; Chime plans an unsecured credit card next year[^39]; Nubank holds $45.3B of deposits and a $39.4B credit book[^42]. Convergence, line two: scale lenders look like digital companies, with Bajaj at 128.85M customers and 13.45M new loans in one quarter at a 33.0% cost ratio[^33], and the partnership model (a fintech front end, a regulated partner's balance sheet) is how Moneyview and Chime both reach customers without a full bank. In a case, ask who holds the balance sheet and who owns the customer: the first carries the credit and funding risk, the second carries the acquisition cost.

### Value chain and who captures value

**The customer deals with an app, but the licence holder, the network, the bureau and the core system each take a share, and the party that owns the licence and the customer keeps most of it.**

```diagram
type: tree
title: Who touches a loan or a card payment, from customer to collections
tree: |
  Customer (applies, spends, repays)
    Front end and distribution (bank app, fintech app, merchant checkout, DSA or lending service provider)
      Licence holder and balance sheet (bank or NBFC; in the US a partner bank behind a neobank, the BaaS model)
        Rails and networks (Visa, Mastercard, RuPay and UPI, with the issuer and the acquirer either side)
        Credit bureaus (CIBIL, CRIF, Experian, TransUnion) for the score and for reporting
        Core banking and software vendors (Finacle, TCS BaNCS, Temenos, Fiserv, Jack Henry)
      Collections and servicing (own team or agency, under the recovery conduct rules)
```

| Layer | Who captures value | Evidence | Chip |
|---|---|---|---|
| Licence and balance sheet | The bank or NBFC; Chime agreed to buy Stride Bank's parent for about $590 million to own a charter, expected to close in the first half of 2027 | A neobank that rents a licence shares margin, one that owns it keeps it |[^9] |
| Front end | The app that owns the customer; Nubank in the US is not a bank and offers products through Lead Bank, Member FDIC | Reach without a licence |[^43] |
| Network and issuer | Issuer takes interchange, network a small fee per swipe | In a US example about $1.75 of $100 goes to the issuer and $0.18 to the network |[^44] |
| Lending service provider | Paid by the lender, not the borrower, and barred from holding the funds | Digital Lending Directions, 8 May 2025 |[^45] |
| Collections | Cost of the lender; harmonised recovery conduct rules announced in Feb 2026, status not confirmed | Harassment risk lands on the lender |[^46] |

<figure class="chart"><figcaption><b>Where $100 of a US credit card purchase goes (USD)</b> <em>USD</em><span class="cs"> Illustrative worked example from a reference page, undated and US-based, not an Indian rate card. The retailer keeps about $98, the issuing bank earns about $1.75 as interchange, the network about $0.18 and the merchant account provider about $0.07; the four sum to $100 (calculated). Indian credit card interchange was not confirmed in the pages opened.[^44]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Where $100 of a US credit card purchase goes (USD) (USD)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">25.00</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">50.00</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">75.00</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">100.00</text><text class="ax" x="146" y="50.8" text-anchor="end">Retailer</text><rect class="bar s1" x="152" y="26.6" width="478.2" height="38.8"/><text class="vl" x="634.2" y="49.8">98.00</text><text class="ax" x="146" y="108.2" text-anchor="end">Issuing bank (interchange)</text><rect class="bar s1" x="152" y="84.1" width="8.5" height="38.8"/><text class="vl" x="164.5" y="107.2">1.75</text><text class="ax" x="146" y="165.8" text-anchor="end">Network (Visa or Mastercard)</text><rect class="bar s1" x="152" y="141.6" width="0.9" height="38.8"/><text class="vl" x="156.9" y="164.8">0.18</text><text class="ax" x="146" y="223.2" text-anchor="end">Merchant account provider</text><rect class="bar s1" x="152" y="199.1" width="0.3" height="38.8"/><text class="vl" x="156.3" y="222.2">0.07</text></svg></figure>

PM implication: the party that holds the licence can price the product, and the party that holds only the screen has to pay the licence holder or buy one. That is why app-led players in both countries either partner with a bank or buy one, and why Chime is paying about $590 million for a bank. The Indian equivalent of renting is the lending service provider model, and its limits are in the rules below.

### Path of a Rs 50,000 personal loan from tap to disbursal

**A digital loan is a chain of seven checks that can finish in minutes, and the rules decide who may touch the money at the last step.**

```diagram
type: flow
title: Path of a Rs 50,000 personal loan from tap to disbursal
steps:
  - Tap and consent | The user opens a lending app, taps apply and gives express consent to share data.
  - KYC | The lender verifies identity and address through its KYC process, often by Aadhaar eKYC or video KYC.
  - Bureau and data check | The lender pulls the credit report and reads bank, income and device data to price the risk.
  - Offer with Key Fact Statement | The user sees the amount, tenor, APR, fees and a cooling-off period before accepting.
  - e-sign and mandate | The user signs digitally and sets up an auto-debit for repayment.
  - Disbursal | The lender sends the money straight to the borrower's own bank account, never through the app's pool account.
  - Servicing and collection | EMIs are collected directly into the lender's account, and late dues move to reminders and recovery.
```

The rules shape three steps. At the offer step the Key Fact Statement must show the annual percentage rate, and the borrower may exit within a cooling-off period of at least one day by repaying the principal and interest for the days used. At disbursal and repayment the money flows directly between the borrower and the lender, with no third-party pool account.[^45] Fintechs hold 56.8% of loans below Rs 50,000 and show 6.4% delinquency on them, against 5.7% for NBFCs.[^47]

Worked example (assumption, calculated): at 24% a year for 12 months the EMI on Rs 50,000 is about Rs 4,728, so the borrower pays Rs 56,736 and Rs 6,736 is interest. With a 2% processing fee of Rs 1,000 and Rs 180 of GST on it, the borrower receives Rs 48,820, and the effective rate on the money received is about 28.7% a year nominal, or 32.8% compounded. That gap between the quoted rate and the real cost is what the APR disclosure exists to show.

### Path of a credit card swipe, from tap to statement

**One tap triggers an authorisation in seconds, and the merchant, the acquirer, the network and the issuer are each paid out of the same transaction later.**

```diagram
type: flow
title: Path of a credit card swipe, from tap to statement
steps:
  - Tap or insert | The cardholder taps the card or phone at a terminal run by an acquiring bank.
  - Acquirer and network | The acquirer sends the request over Visa, Mastercard or RuPay to the bank that issued the card.
  - Issuer authorisation | The issuer checks the limit, the fraud score and the added authentication rules, then approves or declines.
  - Approval | The reply returns through the network and the terminal prints or shows approved.
  - Clearing and settlement | The network nets the day's transactions, the issuer pays the acquirer less interchange and the acquirer pays the merchant less its discount rate.
  - Statement | The cycle closes, the statement shows total due and minimum due, and the interest-free period depends on paying in full.
  - Repay or revolve | Full payment earns the issuer only interchange, while a partial payment starts interest on the balance.
```

The split of one purchase is small. In a US example from a reference page, the issuer earns about $1.75 on $100, the network about $0.18 and the merchant account provider about $0.07, leaving the retailer about $98.[^44] The same page records an EU cap of 0.3% on credit and 0.2% on debit interchange since 8 Jun 2015.[^44] In India, UPI and RuPay debit carry zero MDR since 1 Jan 2020, and NPCI's proposed 0.4% charge on larger UPI merchant payments was deferred on 13 Oct 2026 until after Diwali.[^10][^48] Credit card interchange in India was not confirmed in the pages opened. <span class="badge unconfirmed">Unconfirmed</span>

On the statement side, the RBI card Directions require the minimum due to cover accrued interest and charges, so it cannot leave a balance that grows without payment, and the interest-free period needs full payment.[^49] A cardholder who pays in full is a loss for the issuer apart from interchange, so rewards, fees and revolve decide the economics.

### Market structure and shares

**India's banking money is concentrated in a few large banks and card issuers, unsecured and gold lending are the fast-moving edges, and the global neobank winners are the ones that now own a licence.**

Full breakdowns: [HDFC Bank](#i17-banking-lending-cards-companies~hdfc-bank), [ICICI Bank](#i17-banking-lending-cards-companies~icici-bank), [SBI YONO](#i17-banking-lending-cards-companies~sbi-yono), [Kotak Mahindra Bank](#i17-banking-lending-cards-companies~kotak-mahindra-bank-kotak811), [Slice](#i17-banking-lending-cards-companies~slice), [Navi](#i17-banking-lending-cards-companies~navi), [KreditBee](#i17-banking-lending-cards-companies~kreditbee), [Bajaj Finserv](#i17-banking-lending-cards-companies~bajaj-finserv), [Jupiter](#i17-banking-lending-cards-companies~jupiter), [Chime](#i17-banking-lending-cards-companies~chime), [Revolut](#i17-banking-lending-cards-companies~revolut), [Nubank](#i17-banking-lending-cards-companies~nubank) and [Capital One](#i17-banking-lending-cards-companies~capital-one). [Short cards](#i17-banking-lending-cards-companies~short-cards) for 10 more.

#### India banks

| Measure | Figure | As of | Chip |
|---|---|---|---|
| Bank credit and deposits | Credit Rs 232.54 lakh crore (up 17.94%), deposits Rs 284.37 lakh crore (up 16.60%) | 15 Oct 2026 |[^1] |
| Same series, other basis | Credit growth 18.2%, deposit growth 16.7%; credit Rs 2,27,42,777 crore | 15 Oct 2026 |[^50] |
| Credit-deposit ratio | 80.98% stock; private banks 84% to 86%, public banks 74% to 76% | 30 Sep 2026 |[^51] |
| Gross NPA, all banks | 1.8%, a multi-decade low; baseline 1.9% by March 2028 | Mar 2026 |[^52] |
| Bank credit growth, FY26 | 14.5%, public banks about 16.4%, private banks about 13.5% | FY26 |[^53] |

The two credit-growth readings differ by 0.3 points because the sources use different bases (one is an RBI fortnight summary, the other the Weekly Statistical Supplement); both are shown.

| Bank | Profit, Q2 FY27 | NIM | Asset quality | Growth | Chip |
|---|---|---|---|---|---|
| HDFC Bank | Rs 195.1 billion, up 4.7% | 3.32% on earning assets (3.16% on assets) | Gross NPA 1.11% | Deposits up 18.8%, about 14.8% without a one-off FCNR window (calculated) |[^2][^3] |
| ICICI Bank | Rs 148.43 billion, up 20.1% | Not in the pages opened | Net NPA 0.30%, CET-1 16.01% | Deposits up 27.1% as one outlet reports <span class="badge unconfirmed">Unconfirmed</span> |[^54] |
| SBI | Rs 23,038 crore, up 14.28% | 2.94% (domestic 3.11%) | Gross NPA 1.39%, credit cost 0.22% | Advances up 17.84%, deposits up 12.27% |[^7] |

<figure class="chart"><figcaption><b>Quarterly profit after tax, quarter to 30 Sep 2026 (Rs crore)</b> <em>Rs crore</em><span class="cs"> Q2 FY27 results. SBI 23,038 (up 14.28 percent); HDFC Bank 19,510 (Rs 195.1 billion, up 4.7 percent); ICICI Bank 14,843 (Rs 148.43 billion, up 20.1 percent); Bajaj Finance 6,367 consolidated (up 29 percent); SBI Card 777.6 (up 75 percent). HDFC and ICICI crore figures are the reported billion figures divided by ten (calculated). Results were published 17 Oct to 3 Nov 2026.[^7][^2][^54][^5][^55]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Quarterly profit after tax, quarter to 30 Sep 2026 (Rs crore) (Rs crore)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">6,250</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">12,500</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">18,750</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">25,000</text><text class="ax" x="146" y="45.0" text-anchor="end">SBI</text><rect class="bar s1" x="152" y="24.9" width="449.7" height="30.7"/><text class="vl" x="605.7" y="44.0">23,038</text><text class="ax" x="146" y="91.0" text-anchor="end">HDFC Bank</text><rect class="bar s1" x="152" y="70.9" width="380.8" height="30.7"/><text class="vl" x="536.8" y="90.0">19,510</text><text class="ax" x="146" y="137.0" text-anchor="end">ICICI Bank</text><rect class="bar s1" x="152" y="116.9" width="289.7" height="30.7"/><text class="vl" x="445.7" y="136.0">14,843</text><text class="ax" x="146" y="183.0" text-anchor="end">Bajaj Finance</text><rect class="bar s1" x="152" y="162.9" width="124.3" height="30.7"/><text class="vl" x="280.3" y="182.0">6,367</text><text class="ax" x="146" y="229.0" text-anchor="end">SBI Card</text><rect class="bar s1" x="152" y="208.9" width="15.2" height="30.7"/><text class="vl" x="171.2" y="228.0">778</text></svg></figure>

SBI's deposits are growing slower than its advances, and HDFC Bank's reported deposit growth leans on a temporary window, so deposit gathering is the shared pressure. This matters for ICICI, HDFC and the Indian lenders that fund themselves in the same deposit market.

#### India cards

| Issuer | Cards, Aug 2026 | Spend, Aug 2026 | Spend share (calculated) | Chip |
|---|---|---|---|---|
| HDFC Bank | 27.09 million | Rs 61,233 crore, up 1.83% | about 30.3% |[^56] |
| SBI Card | 22.96 million | Rs 35,313 crore, down 10.8% | about 17.5% |[^56] |
| ICICI Bank | 19.83 million | Rs 32,334 crore, down 4.9% | about 16.0% |[^56] |
| Axis Bank | 16.29 million | Rs 22,704 crore, down 4.7% | about 11.2% |[^56] |
| Industry, Aug 2026 | 124.05 million (112.34 million a year earlier) | Rs 2.02 trillion, down 2.8% on July | n/a |[^56] |
| Industry, Sep 2026 | 12.53 crore cards, up 10.4% | Rs 2.04 lakh crore, down 5.9% on the year | n/a |[^57][^58] |

<figure class="chart"><figcaption><b>Credit cards in force by issuer, August 2026 (million)</b> <em>million</em><span class="cs"> RBI data as reported for August 2026: 124.05 million cards in total, up from 112.34 million a year earlier. HDFC Bank 27.09, SBI Card 22.96, ICICI Bank 19.83, Axis Bank 16.29. Others 37.88 is the remainder (calculated). September 2026 total was 12.53 crore (125.3 million).[^56][^57]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Credit cards in force by issuer, August 2026 (million) (million)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">10.00</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">20.00</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">30.00</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">40.00</text><text class="ax" x="146" y="45.0" text-anchor="end">HDFC Bank</text><rect class="bar s1" x="152" y="24.9" width="330.5" height="30.7"/><text class="vl" x="486.5" y="44.0">27.09</text><text class="ax" x="146" y="91.0" text-anchor="end">SBI Card</text><rect class="bar s1" x="152" y="70.9" width="280.1" height="30.7"/><text class="vl" x="436.1" y="90.0">22.96</text><text class="ax" x="146" y="137.0" text-anchor="end">ICICI Bank</text><rect class="bar s1" x="152" y="116.9" width="241.9" height="30.7"/><text class="vl" x="397.9" y="136.0">19.83</text><text class="ax" x="146" y="183.0" text-anchor="end">Axis Bank</text><rect class="bar s1" x="152" y="162.9" width="198.7" height="30.7"/><text class="vl" x="354.7" y="182.0">16.29</text><text class="ax" x="146" y="229.0" text-anchor="end">All others</text><rect class="bar s1" x="152" y="208.9" width="462.1" height="30.7"/><text class="vl" x="618.1" y="228.0">37.88</text></svg></figure>

September 2026 was the first annual fall in card spend since February 2021, and the reporting attributes it largely to festive sales starting in October, with August and September together down only 0.4%.[^57] Online spend fell 12.5% while in-store spend rose 7.2%, and spend per card was Rs 16,305.[^58] Issuance had already slowed: new cards fell 28% to 4.4 million in Q2 FY26, private banks took nearly 78% of new cards, and late-stage delinquency fell to 8.9% from 15%.[^59] SBI Card's gross NPA was 1.90% at 30 Sep 2026 on a profit of Rs 777.60 crore, up 75%.[^55]

#### India lending (NBFCs, digital lenders, microfinance, gold)

| Segment | Figure | As of | Chip |
|---|---|---|---|
| Bajaj Finance | Book Rs 5,84,624 crore, up 26%; profit Rs 6,367 crore, up 29%; gross NPA 1.06%; 128.85 million customers | Qtr to 30 Sep 2026 |[^5] |
| Gold loans | Rs 5.14 trillion outstanding; growth 42.4% a year since March 2024 | May 2026 |[^47][^60] |
| Loans below Rs 50,000 | Fintechs 56.8% of loans, credit up 41.6%, delinquency 6.4%; NBFCs 30.7%, delinquency 5.7%; banks 10.1% | Mar 2026 |[^47] |
| Unsecured and secured retail | Unsecured retail gross NPA 1.7%, secured 0.7% | Mar 2026 |[^60] |
| Microfinance | Credit grew after seven quarters of decline, yet borrowers fell by 22.7 lakh in the quarter; 9.7% of borrowers have loans from three or more lenders | Mar 2026 |[^47] |
| Household debt | 45.5% of GDP | Sep 2025 |[^60] |

<figure class="chart"><figcaption><b>Share of loans below Rs 50,000 by lender type, March 2026 (percent)</b> <em>percent</em><span class="cs"> RBI Financial Stability Report, June 2026, as summarised by Kotak Neo. Fintechs hold 56.8 percent of loans below Rs 50,000 (credit up 41.6 percent a year, delinquency 6.4 percent); NBFCs 30.7 percent (delinquency 5.7 percent); banks 10.1 percent. The three sum to 97.6 percent (calculated). An independent summary also says fintechs hold more than half.[^47][^53]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Share of loans below Rs 50,000 by lender type, March 2026 (percent) (percent)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">15.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">30.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">45.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">60.0</text><text class="ax" x="146" y="60.3" text-anchor="end">Fintechs</text><rect class="bar s1" x="152" y="29.5" width="462.0" height="52.2"/><text class="vl" x="618.0" y="59.3">56.8</text><text class="ax" x="146" y="137.0" text-anchor="end">NBFCs</text><rect class="bar s1" x="152" y="106.2" width="249.7" height="52.2"/><text class="vl" x="405.7" y="136.0">30.7</text><text class="ax" x="146" y="213.7" text-anchor="end">Banks</text><rect class="bar s1" x="152" y="182.8" width="82.1" height="52.2"/><text class="vl" x="238.1" y="212.7">10.1</text></svg></figure>

Small digital loans are where the risk concentrates: unsecured loans are 70.5% of fintech lenders' portfolios.[^47] For Bajaj Finance, a Rs 5.8 lakh crore book is the context for its consumer EMI franchise, and a gross NPA of 1.06% suggests the book is performing.

#### Global neobanks and cards

| Company | Latest figures | As of | Chip |
|---|---|---|---|
| Nubank | 143 million customers; revenue $6.3 billion, up 37%; net income $1.1 billion; ROE 32%; credit $41.6 billion; deposits $47.5 billion | Qtr to 30 Sep 2026 |[^8] |
| Nubank Mexico | Operating as a bank from 6 Aug 2026; about 16 million customers | Aug 2026 |[^12] |
| Chime | Revenue $718.0M, up 32%; 10.9 million active members; net income $43.7M; purchase volume $38.5B | Qtr to 30 Sep 2026 |[^6] |
| Chime lending | MyPay originations $5.3B; Instant Loans $381M | Qtr to 30 Sep 2026 |[^6] |
| Capital One | Net income $3,539M; card purchase volume $254.7B; domestic card charge-offs 3.98%; NIM 8.41% | Qtr to 30 Sep 2026 |[^4] |

<figure class="chart"><figcaption><b>Nubank customers by country, quarter to 30 Sep 2026 (million)</b> <em>million</em><span class="cs"> Nu Holdings Q3 2026, released 12 Nov 2026: 143 million customers in total. Brazil nearly 120 million (shown as 120), Mexico 16.6 million, Colombia 6.1 million. The three bars sum to 142.7 million because Brazil is rounded (calculated). Mexico began operating as a bank on 6 Aug 2026.[^8][^12]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Nubank customers by country, quarter to 30 Sep 2026 (million) (million)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">37.5</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">75.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">112.5</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">150.0</text><text class="ax" x="146" y="60.3" text-anchor="end">Brazil</text><rect class="bar s1" x="152" y="29.5" width="390.4" height="52.2"/><text class="vl" x="546.4" y="59.3">120.0</text><text class="ax" x="146" y="137.0" text-anchor="end">Mexico</text><rect class="bar s1" x="152" y="106.2" width="54.0" height="52.2"/><text class="vl" x="210.0" y="136.0">16.6</text><text class="ax" x="146" y="213.7" text-anchor="end">Colombia</text><rect class="bar s1" x="152" y="182.8" width="19.8" height="52.2"/><text class="vl" x="175.8" y="212.7">6.1</text></svg></figure>

Chime is now profitable and is buying a bank. The deal for Stride Bank's parent, signed 8 Sep 2026 for about $590 million cash, is pending approval from the Comptroller of the Currency and the Federal Reserve, and it would make Chime a bank holding company.[^9] Capital One's quarter carried $338 million of Discover integration cost and $47 million for Brex.[^4] Revolut, Wells Fargo and Klarna figures were not confirmed. <span class="badge unconfirmed">Unconfirmed</span>

### Rules and regulators

**The Reserve Bank of India writes the rules that decide who may lend, how a digital loan must be disclosed and paid out, and how a card may be priced, and most of these are final law, not draft.**

#### Digital lending (final law, 8 May 2025)
The Digital Lending Directions replaced the 2022 guidelines and the 2023 guarantee rules. Every digital lending app must be reported to RBI (by 15 Jun 2025), the borrower must get a Key Fact Statement with the APR, the cooling-off period is at least one day, money moves directly between borrower and lender, data stays in India, and a default guarantee is capped at 5% of the portfolio and barred for digitally offered revolving credit and credit cards, which in an inference limits guarantee-backed pay-later lines such as Flipkart's.[^45] On 13 Feb 2026 an amendment let NBFCs count guarantee cover in provisioning again.[^61]

#### Co-lending (final, effective 1 Jan 2026)
Each lender keeps at least 10% of every loan, the default guarantee stays within 5%, asset classification is at borrower level, and a partner may rely on the originator's KYC.[^11]

#### Credit and debit cards (final)
The Credit Cards and Debit Cards Directions, issued 28 Nov 2025 and amended with effect from 1 Oct 2026, require a board-set interest ceiling, a quoted APR and a minimum due that stops negative amortisation, and allow co-branding without prior approval while barring the partner from seeing transaction data.[^49] Network choice dates from a 6 Mar 2024 order: issuers above 1 million outstanding cards must offer Visa, Mastercard, RuPay, Amex or Diners at issue and at renewal.[^62] The 2025 Directions page did not mention it, so confirm it carried over. <span class="badge unconfirmed">Unconfirmed</span>

#### Unsecured loan risk weights (final)
In Nov 2023 RBI raised the risk weight on consumer credit from 100% to 125%. On 25 Feb 2025 it cut microfinance consumer credit back to 100% and cut weights for bank loans to NBFCs rated A and above from 1 Apr 2025.[^63] Whether 125% still applies to other personal loans was not confirmed. <span class="badge unconfirmed">Unconfirmed</span>

#### KYC, fraud and authentication
KYC sits in the KYC Directions, 2025.[^64] Digital payment authentication Directions (issued 25 Sep 2025) applied from 1 Apr 2026, with a risk-based cross-border card-not-present rule due 1 Oct 2026.[^65]

#### Changed in the last 24 months, and pending
Final: the Responsible Business Conduct Directions of June 2026 (advertising, sales and DSAs), effective 1 Jan 2027, and the UFS amendment of 15 Jun 2026 on NBFC agency business, effective 1 Jan 2027.[^65] Reported, not confirmed from RBI text: from 1 Apr 2027 a three-day grace before a card is marked past due, with late fees on the outstanding balance only.[^66][^67] <span class="badge unconfirmed">Unconfirmed</span> Draft: the customer-liability amendments with a compensation scheme for small-value fraud (comments closed 6 Apr 2026, no final found), the draft PPI Directions (22 Apr 2026) and draft model-risk guidance (24 Jun 2026).[^64][^65] Pending at NPCI, not RBI: the 0.4% UPI merchant charge, deferred on 13 Oct 2026.[^68]

### The rules, step by step {ref}

**Indian lending and cards are now run by a dense RBI rulebook that rewards disclosure, data minimisation and clean IT, and punishes speed that outruns controls, while the US and EU rules are still arguing about who owns the customer's data and who pays for fraud.**

Each entry gives what the rule says, who gains, who loses, and status with a date. "An inference" marks the guide's own inference. Status is as of 15 Nov 2026. Several explainers below are law-firm, fintech or trade-press summaries of RBI texts, so check the RBI page before you quote a clause in an interview. Items the research could not confirm carry ` <span class="badge unconfirmed">Unconfirmed</span>`.

#### 1. India: RBI (Digital Lending) Directions, 2025

- **What it says.** Issued 8 May 2025, they replace the 2022 digital lending guidelines and the 2023 default loss guarantee (DLG) guidelines.[^69][^70] Every digital lending app (DLA), including those run by lending service providers (LSPs), had to be reported to the RBI's CIMS portal by 15 June 2025.[^69]
- **Borrower protections.** The lender must give a Key Fact Statement (KFS), which must also list penal charges and grievance officer details.[^69][^70] The cooling-off period is at least 1 day for every loan, set by the lender's board, and the borrower can exit by repaying principal and APR, with a one-time processing fee allowed.[^69]
- **Money flow, DLG and data.** Disbursal and repayment must go directly between borrower and lender, never through an LSP account.[^70] DLG cover is capped at 5% of the disbursed portfolio and must be invoked within 120 days of overdue.[^69] Data needs express consent, must sit in India, and biometric data cannot be stored unless law requires it.[^69] Multi-lender LSPs must show all matching offers, and LSPs cannot use dark patterns.[^70]
- **Who gains.** Banks and NBFCs with their own apps, and borrowers who can compare APRs. **Who loses.** Marketplaces that earned fees from borrowers or ran loans through their own accounts, and lenders that relied on large first-loss guarantees from a partner.
- **Status.** Law, in force. An inference: the 5% cap and the ban on LSP-held money turn "fintech originates, bank funds" into "bank owns the customer record", which is the central fact for KreditBee, Navi and Bajaj-style products.

#### 2. India: credit and debit card issuance rules, 2022 Master Direction and 2024-26 changes

- **What it says.** The base text is the RBI Master Direction on credit and debit card issuance and conduct, thought to be dated 21 April 2022 (from memory, not checked against a source). <span class="badge unconfirmed">Unconfirmed</span> Later changes are scattered across circulars. One secondary tracker lists a 1 Jan 2026 digital banking directions update covering virtual card KYC, app-based card controls and fee disclosure, plus quarterly granular card-portfolio data due within 15 working days of quarter-end.[^71]
- **Caveat.** That tracker gives no circular numbers or RBI links, so treat each date as unconfirmed.[^71] <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Cardholders get clearer fees and in-app controls. **Who loses.** Issuers with dark-pattern upsells and thin data operations.
- **Status.** The Master Direction is law. The 2026 items are described as in force or unspecified by the tracker, so check each. An inference: the story to tell in an interview is not one rule but the direction, which is more disclosure and more reporting every year.

#### 3. India: card network choice (March 2024 circular)

- **What it says.** On 6 March 2024 the RBI told issuers not to sign agreements that stop them using other networks, and to offer eligible customers a choice among Visa, Mastercard, RuPay, Amex and Diners at issue, and at renewal for existing cards.[^72][^73]
- **Effective date and exemptions.** Customer choice was due 6 September 2024. Issuers with 10 lakh (1 million) or fewer active cards and issuers using their own network are exempt.[^73]
- **Who gains.** RuPay, which can now be pitched as an option on every new card, and customers who want UPI-linked credit. **Who loses.** Visa and Mastercard exclusivity deals with large issuers.
- **Status.** Law. One April 2026 blog argues the effect is incremental because big issuers make one network the default, and it expects a review of card processing fees later in 2026 with no date.[^74] <span class="badge unconfirmed">Unconfirmed</span> An inference: the lever that changes behaviour is the default, so a design question is who sets it.

#### 4. India: RuPay credit on UPI and credit lines on UPI

- **What it says.** Linking RuPay credit cards to UPI was allowed from 8 June 2022.[^75] An NPCI circular dated 4 Oct 2022 set nil MDR for these transactions up to Rs 2,000, in line with an RBI direction.[^76] Credit lines on UPI (small pre-approved loans) launched in 2023.[^77]
- **Size.** NPCI's CEO said in Aug 2024 that about Rs 10,000 crore a month of credit card spend ran on UPI, of which only Rs 100 to 200 crore was credit lines.[^77] A secondary tracker counts 23 banks live on RuPay credit on UPI by March 2026.[^78] <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** RuPay issuers, UPI apps and merchants, who pay no MDR below Rs 2,000. **Who loses.** Issuers who earn interchange on small tickets.
- **Status.** Operating law and NPCI rules. The MDR question is live: in Oct 2026 the Governor said a small UPI fee "would not have a major impact" and that he saw no drop in volumes, after saying in Oct 2025 UPI would stay zero-cost.[^79][^80] An inference: the Oct 2026 wording is the first softening, so any UPI-credit business case should be run with and without MDR.

#### 5. India: risk weights on unsecured loans (Nov 2023 tightening, Feb 2025 partial easing)

- **What it says.** On 16 Nov 2023 the RBI raised the risk weight on consumer credit from 100% to 125% and added 25 points to bank exposure to NBFCs rated better than the 100% bucket.[^81] On 25 Feb 2025 it reversed the NBFC add-on from 1 April 2025, and cut the weight on microfinance consumer credit from 125% to 100% immediately.[^63]
- **Not eased.** One law-firm note says the 125% weight on consumer credit including personal loans stays rooted in the Nov 2023 notification, and does not mention cards.[^63] The research did not find a later easing of personal-loan or card weights. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** NBFCs, because their bank funding got cheaper, and microfinance lenders.[^82] **Who loses.** Banks' unsecured consumer books carry higher capital.
- **Status.** Law. In Oct 2025 the RBI also said risk weights on NBFC infrastructure lending would fall.[^83] An inference: capital rules, not headlines, set how fast unsecured credit grows.

#### 6. India: authentication of digital payments (effective 1 April 2026)

- **What it says.** Issued 25 Sep 2025, effective 1 Apr 2026, the Directions require two-factor authentication for all digital payments, with at least one dynamic factor outside card-present payments.[^84] They push risk-based checks, tokenisation for all requestors, and issuer liability to compensate customers for losses.[^84]
- **Who gains.** Customers, and vendors of device-binding and biometrics. **Who loses.** Flows that depend on SMS OTP alone, and merchants with high drop-off at the second factor.
- **Status.** Law, in force from 1 Apr 2026. An inference: the design question is how to meet the rule with the least friction, for example in-app biometric as the second factor.

#### 7. India: fraud liability, compensation, mis-selling and recovery agents

- **What it says.** Draft ideas in the 6 Feb 2026 policy included up to Rs 25,000 compensation for small-value fraud, drafts on advertising and sale of financial products to curb mis-selling, and a review of recovery agent conduct.[^85] The liability directions were then issued on 24 June 2026, effective 1 Jan 2027.[^86]
- **Final terms reported.** Banks must prove customer liability, give reasons and evidence on a rejection, and finish investigations within 30 calendar days. Small-value fraud up to Rs 50,000, reported to the bank and to 1930 within five calendar days, gets the lower of 85% of net loss or Rs 25,000.[^86]
- **Who gains.** Victims of scams, including those tricked into paying. **Who loses.** Banks and payment apps with weak fraud detection.
- **Status.** Final law, effective 1 Jan 2027. The mis-selling and recovery-agent items were drafts or reviews in Feb 2026, and the research did not confirm final versions. <span class="badge unconfirmed">Unconfirmed</span> An inference: this is the reason "safe by design" features are now a P&L item.

#### 8. India: fraud infrastructure, MuleHunter.AI, IDPIC and bank.in

- **What it says.** MuleHunter.AI, built by the RBI Innovation Hub, flags mule accounts, and in Aug 2025 six banks used it with 15 more due within about two months.[^87] A Sep 2026 report put it at 26 banks as of March 2026, and said the shared fraud intelligence platform (IDPIC) runs as a pilot in eight banks.[^88]
- **bank.in.** Banks had to move digital banking to the exclusive bank.in domain by 31 Oct 2025, announced in the 7 Feb 2025 policy and operationalised by a 22 Apr 2025 circular.[^89]
- **Who gains.** Banks that adopt early and customers who can spot a real bank URL. **Who loses.** Mule account networks, and smaller banks that lack data scientists.
- **Status.** MuleHunter is voluntary adoption, free to banks for now, and bank.in is a mandate.[^87] The 90% alert-precision figure is an RBI official's claim, not an independent result. <span class="badge unconfirmed">Unconfirmed</span>

#### 9. India: Paytm Payments Bank (licence cancelled 24 April 2026)

- **What it says.** The RBI stopped new onboarding in 2022, banned fresh deposits, credits and wallet top-ups in Jan 2024, and cancelled the licence on 24 Apr 2026, citing Banking Regulation Act section 22(3) grounds and saying it had enough liquidity to repay deposits.[^90][^91]
- **Aftermath.** Paytm's UPI handle moved to a multi-bank structure led by Yes Bank, Paytm got approval to onboard new UPI users in Oct 2024 and a payment aggregator licence in Nov 2025.[^91]
- **Who gains.** Partner banks that took the settlement flows, and competing apps. **Who loses.** Paytm's deposit and bank-led lending model.
- **Status.** Final. The bank is to be wound up through the High Court. An inference: the lesson is that a regulated licence can be lost for control failures even when the app keeps running, which is why Paytm now rents bank rails. This is covered in depth in the [payments and UPI](#i01-payments-upi) brief.

#### 10. India: Kotak (April 2024) and HDFC (Dec 2020) technology curbs and their lifting

- **Kotak.** On 24 Apr 2024 the RBI barred Kotak Mahindra Bank from onboarding new customers online and from issuing new credit cards, after IT risk and information security governance was found deficient for two consecutive years.[^92][^93] It lifted the curbs on 12 Feb 2025 after remedial steps and an external audit.[^92]
- **HDFC.** On 2 Dec 2020 the RBI halted new credit cards and Digital 2.0 launches after outages.[^94] The research could not confirm the lifting dates from the page checked. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Customers and peers with cleaner stacks. **Who loses.** The bank during the curb, which lost its fastest acquisition channel.
- **Status.** Both lifted. An inference: the RBI penalises the growth channel, not the whole bank, so product leaders should treat uptime and IT governance as launch gates.

#### 11. India: Bajaj Finance eCOM and Insta EMI Card (Nov 2023 to May 2024)

- **What it says.** On 15 Nov 2023 the RBI stopped Bajaj Finance from sanctioning and disbursing loans under eCOM and the online Insta EMI Card, and the company paused new EMI card issuance.[^95] The RBI's stated issue was Key Fact Statements: none for those loans, and incomplete ones elsewhere.[^96]
- **Lifting.** The curb was lifted by a letter dated 2 May 2024 after remedial action.[^95]
- **Who gains.** Honest-disclosure lenders. **Who loses.** BNPL and EMI products that hide fees in the checkout flow.
- **Status.** Lifted. Insta EMI Card offers pre-approved credit up to Rs 2,00,000.[^96] An inference: this is the case to cite for "guardrails" on a BNPL growth question such as BTC Handbook 2026 p.181[^28].[^28]

#### 12. India: Navi Finserv and three other NBFCs (October 2024 order)

- **What it says.** The RBI told four NBFCs, including Navi Finserv, to stop sanctioning and disbursing loans. The order is dated 17 Oct 2024 in one source and 21 Oct 2024 in another.[^97][^98] The reasons cited were pricing policy and regulatory non-compliance, within a wider push on excessive interest rates.[^99]
- **Lifting.** Navi's curb was lifted in early Dec 2024 after several rounds of talks and a commitment to fair loan pricing.[^98] The other three followed in Jan 2025.[^97]
- **Who gains.** Borrowers, from tighter price discipline. **Who loses.** Fast-growing digital lenders priced above the RBI's comfort.
- **Status.** Lifted. Business Standard called it the shortest business restriction in four years.[^97] An inference: Navi interviews ask about launching products, so say you would design pricing disclosure first, because Navi's own history shows the RBI watches it.[^27]

#### 13. India: gold loans (Lending Against Gold and Silver Collateral Directions, 2025)

- **What it says.** Issued 6 June 2025, lenders must comply by 1 April 2026.[^100] The loan-to-value ceiling for consumption loans is 85% up to Rs 2.5 lakh, 80% up to Rs 5 lakh and 75% above that, maintained through the tenor.[^100][^101]
- **Other terms.** Bullet loans are capped at 12 months with renewal allowed, assaying must follow uniform protocols, and auctions need public notice and a reserve price of at least 90% of current value.[^100] Surplus after recovery must be returned within seven working days.[^101]
- **Who gains.** Small borrowers (higher LTV) and transparency-minded lenders. **Who loses.** Lenders that depended on opaque valuation and auctions.
- **Status.** Law, with the 1 Apr 2026 deadline passed. This page does not cover the IIFL Finance gold-loan order of 2024. <span class="badge unconfirmed">Unconfirmed</span>

#### 14. India: microfinance

- **What it says.** The 2022 framework defined microfinance as collateral-free loans to households with annual income up to Rs 3 lakh, capped total fixed obligations at 50% of income, and removed the cap on interest rates in favour of a board-approved pricing policy.[^102][^103] It applies from 1 Apr 2022.[^102]
- **2025.** The Feb 2025 risk-weight cut to 100% for microfinance consumer credit (entry 5) is the latest easing the research found.[^63] A July 2025 Master Direction exists but the research could not open it. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** NBFC-MFIs and banks lending to them. **Who loses.** Over-indebted households when multi-lending grows.
- **Status.** Law. An inference: microfinance stress is a credit-bureau and income-assessment problem, so entry 18 matters here.

#### 15. India: co-lending directions (effective 1 January 2026)

- **What it says.** The Co-lending Arrangements Directions apply from 1 Jan 2026, remove discretionary co-lending, require each partner to hold at least 10% of the funding, and allow DLG up to 5% of outstanding loans.[^104]
- **Customer-facing rules.** There must be a single customer interface, a comprehensive KFS, a website list of active partners, and SMA or NPA status shared with the partner by the next working day.[^104]
- **Who gains.** Bank-NBFC pairs with clean data pipes. **Who loses.** Loose arrangements where the NBFC passes on the riskiest loans.
- **Status.** Law. The summary does not state the issue date, only that the article is dated 6 Aug 2025.[^104]

#### 16. India: KYC, V-CIP and Central KYC

- **What it says.** The RBI replaced its 2016 KYC Master Direction on 28 Nov 2025 with separate directions per regulated entity, and re-issued the commercial banks version on 1 Oct 2026, according to one compliance explainer.[^105] <span class="badge unconfirmed">Unconfirmed</span> KYC is refreshed every 2 years for high-risk, 8 years for medium-risk and 10 years for low-risk customers.[^105]
- **V-CIP.** Video KYC is treated as equal to face-to-face and needs a trained official, recording, liveness checks and storage in India.[^105] The 14 Aug 2025 amendment accepted Aadhaar Face Authentication for remote identification, required KYC for occasional transactions of Rs 50,000 or more and for all international remittances, and required written reasons for rejecting a KYC application.[^106]
- **Who gains.** Digital-first onboarding stacks. **Who loses.** Accounts with stale KYC, which face restriction or closure after notice.[^105]
- **Status.** Law.

#### 17. India: credit bureau reporting

- **What it says.** An RBI press release dated 4 Dec 2025 moved reporting to credit information companies from periodic bulk files to weekly incremental submissions, across ten amendment directions.[^107] One report gives 1 Apr 2026 as the start, with updates due on the 7th, 14th, 21st, 28th and last day of each month.[^108] Another note says weekly reporting by 1 Jul 2026 was still a draft, so the date conflicts.[^109] <span class="badge unconfirmed">Unconfirmed</span>
- **Existing rules.** Reporting every 15 days has applied since 1 Jan 2025, and a correction delayed beyond 30 days after a complaint earns the borrower Rs 100 a day.[^109]
- **Who gains.** Good payers, whose prepayments show faster, and underwriting models. **Who loses.** Stacked borrowers, whose new inquiries and misses show faster.
- **Status.** Final in the press release, effective date disputed between sources.

#### 18. India: minor accounts

- **What it says.** Under the April 2025 circular, minors of any age may hold savings and term deposits through a guardian, and those aged 10 and above may open and operate accounts on their own.[^110] Banks may offer internet banking, debit cards and cheque books by their risk policy, and no overdraft is allowed.[^110]
- **Who gains.** Teen-focused neobank and bank products. **Who loses.** Products that relied on the parent holding all control.
- **Status.** Law. Banks had to align policies by 1 Jul 2025.[^110]

#### 19. India: scale-based regulation, consolidated directions and deposit insurance

- **Scale-based regulation.** NBFCs are grouped into layers by size and risk, with stricter rules at the top. The framework is thought to date from Oct 2022, with an upper-layer listing requirement, but the research did not open a source this pass. <span class="badge unconfirmed">Unconfirmed</span>
- **Consolidation.** On 1 Oct 2025 the RBI released about 250 draft Master Directions consolidating rules across up to 30 areas for 11 types of regulated entity.[^111] In Feb 2026 NBFCs under Rs 1,000 crore with no public funds were exempted from registration.[^85]
- **Deposit insurance.** Cover stays Rs 5 lakh per depositor per bank, and risk-based premiums were planned from 1 Apr 2026, replacing a flat rate of about 12 paise per Rs 100.[^112] A raise to Rs 7.5 lakh was with the PMO in June 2026, not approved.[^113] <span class="badge unconfirmed">Unconfirmed</span>
- **Status.** Consolidation is draft in the pages checked. Insurance pricing is a plan, cover change is a proposal.

#### 20. US: CFPB section 1033 open banking rule

- **What it says.** The CFPB's final rule of 22 Oct 2024 requires providers to make covered data available to consumers and authorised third parties, effective 17 Jan 2025.[^114] On 22 Aug 2025 the CFPB issued an advance notice to reconsider who counts as a representative, fees, security and privacy.[^115]
- **Latest.** A 25 Jun 2026 CFPB item on uniform standards for financial data reporting exists, but the page does not say if it touches 1033.[^116] <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Fintechs and aggregators if the rule stands. **Who loses.** Large banks if they cannot charge data fees.
- **Status.** Under reconsideration as of the last confirmed page, so state it as contested. Needs a premium check for the 2026 court and compliance dates.

#### 21. US: Durbin and the Credit Card Competition Act

- **What it says.** The Durbin amendment caps debit interchange at 21 cents plus 5 basis points of the transaction, plus 1 cent for fraud prevention, for banks above $10 billion in assets, effective 1 Oct 2011.[^117] The Credit Card Competition Act would extend a routing-choice idea to credit, but the research could not open a source for its 2026 status. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Merchants, and networks other than Visa and Mastercard if routing opens. **Who loses.** Issuers whose rewards are funded by credit interchange.
- **Status.** Durbin is law. The Act is a bill, status unconfirmed.

#### 22. US: Capital One and Discover

- **What it says.** Capital One completed its Discover acquisition in May 2025 in an all-stock deal valued at $35.3 billion, after US regulators approved it in April 2025.[^118] It now owns the Discover Card, Diners Club and Pulse networks.[^118]
- **Network migration.** The page checked does not describe moving Capital One debit or credit to the Discover network. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Capital One, which owns a payment network, not only a card. **Who loses.** Visa and Mastercard over time, if migration happens.
- **Status.** Completed. An inference: it is the closest global analogue to the RBI's network-choice push, because the issuer is also trying to own rails.

#### 23. US: Synapse and BaaS enforcement

- **What happened.** Synapse filed for Chapter 11 in April 2024, and the trustee estimated a shortfall of $65 million to $96 million between its records and partner banks' records in May 2024.[^119] A class action named four partner banks including Evolve Bank & Trust.[^119]
- **Effect.** Regulators increased scrutiny of record-keeping and partner oversight in bank-fintech programmes.[^120] The research could not confirm the Evolve and other consent orders from the pages opened. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Banks with direct ledger control. **Who loses.** Middleware with weak reconciliation.
- **Status.** Ongoing. An inference: India's co-lending and DLA rules (entries 1, 15) already hold the bank accountable for ledger and customer data.

#### 24. UK: FCA, Revolut licence and Open Banking

- **What it says.** Revolut received a UK licence with restrictions in July 2024 and its full licence on 11 Mar 2026, bringing FSCS cover on deposits up to 120,000 pounds and permission for consumer credit.[^121] <span class="badge unconfirmed">Unconfirmed</span>
- **Open Banking.** The CMA order of 2016 forced the nine largest banks to share data from 13 Jan 2018.[^122] The research did not confirm 2026 UK open banking policy. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Revolut, which can lend on its own balance sheet. **Who loses.** Incumbent banks' pricing power.

#### 25. EU: PSD3 and the Payment Services Regulation

- **What it says.** The Commission proposed PSD3 to build on PSD2 and widen open banking.[^123] The research could not open a source for the trilogue outcome, fraud liability terms or application date. <span class="badge unconfirmed">Unconfirmed</span>
- **Status.** Proposal at last confirmed page. Needs a premium check at the EU Commission or Council pages.

#### 26. Brazil: Pix and Open Finance

- **What it says.** Pix launched in 2020 and reports about 200 million monthly users, with monthly volume near R$3.4 trillion in Q1 2026, 8.6 times credit and debit cards combined.[^124] <span class="badge unconfirmed">Unconfirmed</span> Open Finance passed 100 million connected accounts and 154 million active consents by 2026, but fewer than 50% of users finish the consent journey, per ABFintechs.[^122]
- **US pressure.** The USTR opened a Section 301 investigation in July 2025 that appeared to target Pix.[^124]
- **An inference.** Brazil's consent drop-off is a ready fact for any account-aggregator design question.

#### 27. US: GENIUS Act (stablecoins, light)

- **What it says.** Signed 18 Jul 2025, it sets a federal framework requiring payment stablecoins to be backed one-for-one by dollars or low-risk assets, outside bank deposit insurance.[^125] The page did not give implementation dates. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Stablecoin issuers and fintechs that want cheap settlement. **Who loses.** Banks if stablecoins hold payment balances. An inference: Revolut's reported EURR stablecoin launch shows neobanks are moving first.[^121] <span class="badge unconfirmed">Unconfirmed</span>

### Feature and product stack {fold}

**Every banking and lending feature is a way to hold the customer's money, lend against their future, or move their payments, and the RBI rules above decide which of the three a fintech may do on its own licence.**

Each line gives what the product does, who launched or leads it, numbers with chips, and the PM question it raises. Where a search turned up no sourced number, the line says so. Insurance and mutual funds sit in the [wealth and insurance](#i18-wealth-insurance-crypto) brief and payment rails in the [payments and UPI](#i01-payments-upi) brief.

- **Savings and current account.** The core liability product that funds lending. Kotak launched the 811 online savings account in March 2017, and it helped the bank double customers by Sep 2018.[^92] Jan Dhan had about 50.09 crore accounts in Aug 2023.[^126] PM question: what makes an account primary, meaning salary and bills land there, rather than a dormant zero-balance one?
- **Fixed and recurring deposits.** The price-sensitive deposit. The repo rate rose to 5.50% on 7 Oct 2026, existing FDs keep their booked rate, and banks are expected to raise fresh FD rates (a market expectation, not an RBI measure).[^127] PM question: how do you stop deposits leaving for a rival with a higher rate, without raising your own cost of funds across the book?
- **Credit card.** Revolving credit with interchange and rewards. About 111 million cards were outstanding in mid-2025 per a card-issuer blog citing RBI.[^128] <span class="badge unconfirmed">Unconfirmed</span> Reported question: "launch the Navi credit card".[^27] PM question: who is the first 100,000 customer, and what stops them going dormant after the welcome offer?
- **UPI and QR.** The default payment rail and the top of the funnel for every bank app. UPI did about 208.8 billion transactions worth Rs 298.6 trillion in 2025.[^75] PM question: UPI is free, so what does a bank gain from a UPI user, and how do you turn a payment into a loan?
- **EMI and BNPL.** Point-of-sale credit. Bajaj's Insta EMI Card offers pre-approved credit up to Rs 2,00,000, and the RBI paused it for KFS gaps in Nov 2023.[^96] Reported question: Flipkart BNPL growing 20% month on month, what to watch.[^28] PM question: which leading indicator tells you default risk before the 30-day bucket does?
- **Personal loan.** Unsecured, app-based, short tenor. It now needs a KFS, a cooling-off right of at least 1 day and direct disbursal to the borrower.[^69] Consumer credit carries a 125% bank risk weight from Nov 2023.[^81] PM question: how do you underwrite a thin-file user in 60 seconds without breaching the data rules?
- **Home loan.** Secured, long tenor, floating rate. HDFC Ltd merged into HDFC Bank on 1 Jul 2023 at 42 HDFC Bank shares per 25 HDFC Ltd shares.[^94] Floating loans linked to the repo pass on the Oct 2026 hike at the next reset.[^127] PM question: what does a digital home-loan journey look like when document collection, not approval, is the bottleneck?
- **Gold loan.** Secured small-ticket credit. Loan-to-value is up to 85% for loans up to Rs 2.5 lakh, from 1 Apr 2026.[^100] PM question: how do you digitise valuation and storage trust, since the borrower must be present at assaying?
- **Business loan and overdraft.** The collateral-free limit for micro and small enterprises rose from Rs 10 lakh to Rs 20 lakh for loans sanctioned or renewed from 1 Apr 2026.[^85] PM question: can UPI settlement history stand in for a balance sheet?
- **Cards on UPI and credit lines on UPI.** About Rs 10,000 crore a month of credit card spend rode UPI in Aug 2024, with credit lines only Rs 100 to 200 crore of it.[^77] PhonePe launched its Credit Line on UPI on 23 Aug 2024.[^75] PM question: why did cards on UPI outgrow credit lines, and what would change that?
- **Forex and NRI.** NRIs with international mobile numbers could pay via UPI from NRE and NRO accounts from 30 Apr 2023 in listed countries.[^75] All international remittances now need KYC regardless of amount.[^106] Reported question: design an NRI product for ICICI Bank and its go-to-market.[^23] PM question: what is the NRI's real job, remittance, family support or investment back home?
- **Insurance and mutual fund cross-sell.** Bancassurance and wealth are the [wealth and insurance](#i18-wealth-insurance-crypto) brief, but the rule here is mis-selling: the Feb 2026 policy proposed draft instructions on advertising and sale of financial products.[^85] Navi's insurance app has a reported MVP question, an EMI payment in 15 days.[^27] PM question: what consent and disclosure makes a cross-sell a service, not a dark pattern?
- **Bill pay.** A habit product that brings monthly visits. The research did not find a sourced volume. PM question: does bill pay create a loan or deposit moment, or only a cost?
- **Rewards and offers.** The cost line of cards and the acquisition line of UPI. RuPay credit on UPI carries nil MDR up to Rs 2,000, so rewards must be paid from elsewhere.[^76] PM question: which rewards change behaviour, and which only subsidise purchases that would happen anyway?
- **Credit score view.** A free-looking engagement hook that feeds lending. Lenders now report to bureaus weekly, but the rule does not entitle borrowers to a free weekly report.[^109] PM question: does showing a score raise loan conversion enough to pay for the bureau pull?
- **Minor accounts and teen products.** Children aged 10 and above may operate their own savings account since the April 2025 circular.[^110] PM question: how do parents keep visibility when the child is the account operator?
- **Senior products.** The Feb 2026 policy planned a discussion paper on fraud safeguards such as lagged credits and extra authentication for users including senior citizens.[^85] This page does not cover Senior Citizens Savings Scheme numbers. PM question: how do you add friction for scam victims without humiliating the legitimate senior user?
- **Super-app banking.** SBI's YONO launched 24 Nov 2017 and YONO 2.0 rolled out on 15 Dec 2025, merging mobile and internet banking.[^129] Reported question: improve iMobilePay.[^24] PM question: is one app for everything better than a lean app per job?

### Who the platform serves {fold}

**The same bank has six very different customers, and what works for a salaried metro user on UPI fails for a feature-phone user, a seller, or a gig worker with irregular income.**

Each segment gets needs, the product that serves it and a number or example. Where the research has no sourced number this page says so rather than estimate.

- **Kids and teens.** Need: pocket money, a first account, parental safety. Product: minor accounts, where children aged 10 and above may operate their own account with internet banking and debit cards at the bank's risk policy, and no overdraft.[^110] Jupiter, Fi and Kotak Junior are named in the brief for this segment. The research did not source their customer numbers.
- **Gen Z.** Need: a fast first card or credit line, cashback, no paperwork. Product: RuPay credit on UPI and app-first cards. UPI-linked card transactions reportedly grew 340% year on year in Oct to Dec 2025 per one aggregator.[^130] <span class="badge unconfirmed">Unconfirmed</span>
- **Women.** Need: access, safety, credit in their own name. Jan Dhan accounts were about 56% held by women in Aug 2022.[^126] Kotak Mahila and Bank of Baroda products are named in the brief but the research did not source them here.
- **Seniors.** Need: safe interest income, simple fraud-proof flows, human help. The Feb 2026 policy planned extra authentication and lagged credits for some users including senior citizens.[^85]
- **NRIs.** Need: remittance, NRE and NRO accounts, investments and property back home. International numbers can pay via UPI from NRE and NRO accounts in listed countries since 30 Apr 2023.[^75] ICICI's NRI product question was reported at BTC Handbook 2026 p.149[^23].[^23]
- **Salaried.** Need: salary account, card, quick personal loan, home loan. Axis and HDFC compete on this base. Q2 FY27 net interest margins were 3.36% at Axis and 3.16% at HDFC Bank, against 4.18% at ICICI Bank and 4.31% at Kotak.[^131][^132]
- **Gig workers and the thin-file.** Need: credit without payslips, instant payouts, small tickets. The Account Aggregator interoperability announced on 7 Oct 2026 helps lenders see bank data from any licensed AA app.[^127] A search turned up no sourced gig-worker credit number.
- **Rural and Tier 2 and 3.** Need: cash-in and cash-out points, local language, crop and gold credit. About 67% of Jan Dhan accounts were rural or semi-urban in Aug 2022.[^126] The Feb 2026 policy planned updated Kisan Credit Card norms and a review of business correspondent guidelines in rural and remote areas.[^85]
- **Feature-phone users.** Need: UPI without a smartphone. UPI 123PAY launched on 8 Mar 2022 for about 400 million feature-phone users, and the limit rose from Rs 5,000 to Rs 10,000 on 9 Oct 2024.[^75] The page reports about 200,000 active users on one 2022 date, which suggests adoption is thin.[^75]
- **MSMEs.** Need: working capital, invoice finance, collateral-free loans. Collateral-free limit for micro and small enterprises moves to Rs 20 lakh from 1 Apr 2026.[^85]
- **Merchants by size.** Small shops want free UPI and settlement, mid-size want POS and overdraft, large want cash management. UPI is zero MDR today, and the Governor said in Oct 2026 a small fee would not hurt volumes.[^79]
- **Enterprises.** Need: cash management, trade finance, API banking. In Oct 2025 the RBI said banks can finance corporate acquisitions and withdrew the 2016 large-borrower framework.[^83]

### Demand and supply dynamics, unit economics {fold}

**A bank earns the spread between what it pays for deposits and what it lends at, a card issuer earns interchange and revolve interest, and a digital lender survives only if yield minus funding minus credit loss minus opex stays above zero.**

All worked numbers below are assumptions, labelled, and sanity-checked against the sourced figures named.

#### Deposits and cost of funds

Deposits are the cheap funding that banks rent out as loans, and the share held in current and savings accounts (CASA) decides the cost. SBI's CASA ratio was 38.32% against 39.63% a year earlier, as of Q2 FY27.[^131] In the same quarter SBI's advances grew 17.84% against deposits at 12.27%, and HDFC Bank's advances grew about 16.3% against deposits about 18.8%.[^131] An inference: where loans outgrow deposits, banks must pay up for money, so the RBI's repo hike to 5.50% on 7 Oct 2026 lands on cost of funds first.[^133]

Worked cost of funds (assumption): if CASA is 38% at 3% and term deposits are 62% at 6.5%, blended cost is 0.38 x 3 + 0.62 x 6.5 = 5.17% (calculated). Sanity check: SBI's CASA ratio is sourced above, but the two rates are assumptions and the research has no sourced bank cost-of-funds figure. <span class="badge unconfirmed">Unconfirmed</span>

#### Card economics per active card

A card is profitable only if revolvers pay enough to cover rewards and losses. Revenue has three lines: interchange (the merchant fee shared with the issuer), interest on balances carried, and fees. The cost lines are rewards, credit loss, funding, servicing and acquisition.

Worked example, per active card per year (all assumptions): spend Rs 1,50,000 and interchange 1.5% gives Rs 2,250. Average revolving balance Rs 6,000 at 42% a year gives Rs 2,520. Fees Rs 600. Revenue is Rs 5,370 (calculated). Costs: rewards 1% of spend Rs 1,500, credit loss Rs 900, funding on Rs 12,000 average receivables at 8% Rs 960, servicing and fraud Rs 1,000, acquisition amortised Rs 500, total Rs 4,860 (calculated). Profit is Rs 510 per card (calculated).

Stress it: cut the revolving balance to Rs 2,400 and interest falls to Rs 1,008, so profit becomes minus Rs 1,002 (calculated). Sanity checks: one secondary page says Visa and Mastercard merchant fees run about 1.5% to 2% per swipe, which brackets the 1.5% assumption.[^78] <span class="badge unconfirmed">Unconfirmed</span> RuPay credit on UPI has nil MDR up to Rs 2,000, so the interchange line is zero for small tickets.[^76] An inference: a UPI-routed card behaves like a debit card for the issuer unless revolve interest carries the P&L.

#### Lending unit economics

A digital lender's margin per Rs 100 of average loans is yield, minus cost of funds, minus credit cost, minus opex including collections. Assume yield 24%, cost of funds 10%, credit cost 6%, opex 5% (all assumptions). Pre-tax return is 24 - 10 - 6 - 5 = 3% of average loans (calculated).

Sanity checks. Banks' net interest margins in Q2 FY27 were 3.16% at HDFC Bank, 3.36% at Axis, 4.18% at ICICI and 4.31% at Kotak, so a 14% gross spread (24 less 10, calculated) is several times a bank's because the book is unsecured.[^131][^132] Axis Bank reported a net credit cost of 0.45% for the quarter, as a bank number mostly on secured and prime loans, so a 6% assumption for unsecured digital credit is far higher and flagged for a premium check.[^131] <span class="badge unconfirmed">Unconfirmed</span> If the borrower leaves after the 1-day cooling-off right, the lender keeps only the disclosed processing fee.[^69] A 5% DLG cap means a fintech partner cannot absorb more than 5% of the portfolio loss, so credit cost sits mainly on the lender.[^104]

### Technology and infrastructure stack {ref}

**A bank's real product is its ledger, and almost every failure in the rules section, the Kotak and HDFC curbs, the Synapse collapse, the Paytm exit, traces back to the ledger, the identity check or the fraud layer rather than the app.**

This section lists the layers, who supplies them and what breaks.

- **Core banking.** The system of record for accounts, balances and interest. Vendors the brief names are Finacle, TCS BaNCS, Temenos, Oracle Flexcube, Mambu, Thought Machine, Finastra, Jack Henry, Fiserv and FIS. The research did not source market shares. What breaks: outages and batch failures. The RBI cited repeated core banking and online channel outages for Kotak in Apr 2024, and outages at HDFC in Dec 2020.[^93][^94]
- **UPI, APIs and switch.** Banks connect through NPCI's UPI rails and a payment switch. UPI ran about 22 billion transactions worth Rs 27.97 lakh crore in Dec 2025.[^128] <span class="badge unconfirmed">Unconfirmed</span> What breaks: downtime at peak, which is why Paytm moved to a multi-bank handle.[^91]
- **Cards, processors and tokenisation.** Networks Visa, Mastercard, RuPay, Amex and Diners, with processors behind issuers. The Sep 2025 authentication Directions require tokenisation for all requestors on all channels.[^84] What breaks: network lock-in, which the March 2024 choice circular targets.[^73]
- **KYC and eKYC.** Aadhaar OTP, biometric and offline XML, Digital KYC, V-CIP and a 14-digit Central KYC identifier.[^105] V-CIP recordings must be stored in India, Aadhaar XML files used must be no more than three working days old, and accounts go live only after a concurrent audit.[^105] <span class="badge unconfirmed">Unconfirmed</span> What breaks: drop-off at liveness and mismatched names.
- **Credit bureaus.** TransUnion CIBIL, CRIF, Experian and Equifax receive weekly data under the 2025-26 reporting changes.[^107] What breaks: wrong or late data. A correction delayed beyond 30 days earns the borrower Rs 100 a day.[^109]
- **Account Aggregator.** Consent-based sharing of financial data. On 7 Oct 2026 the RBI said NBFC account aggregators would be made interoperable, and that deposit accounts would join the monthly consolidated account statement via the AA network, targeted for 31 Dec 2026.[^127] the [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief covers AA in depth. Brazil's equivalent lost over half of users at the consent step.[^122]
- **Fraud engines.** Banks run their own rules and models, plus the RBI Innovation Hub's MuleHunter.AI, which ran in 26 banks as of March 2026, and a shared platform in pilot in eight banks.[^88] What breaks: false positives that block good users, and mule accounts that appear in new banks.
- **Cloud and outages.** One report says Revolut had a worldwide outage on 20 Oct 2026 linked to a Google Cloud failure, and a customer data breach confirmed on 12 Sep 2026.[^121] <span class="badge unconfirmed">Unconfirmed</span> What breaks: single-vendor concentration. The RBI issued an IT governance Master Direction in Nov 2023.[^120]
- **Bank-as-a-service middleware.** In the US, Synapse's ledger and the partner banks' records diverged by an estimated $65 million to $96 million.[^119] What breaks: reconciliation between the fintech and the bank.
- **AI in banking.** Uses include chatbots (EVA, Eno, Erica), underwriting models, fraud models and LLM assistants. The research did not source adoption numbers for these. <span class="badge unconfirmed">Unconfirmed</span> The nearest sourced fact is MuleHunter.AI's claimed 90% positive alert rate, which is an RBI official's claim.[^87]

### The last 24 months

**In 24 months Indian lenders went from regulator bans and an unsecured-loan hangover to record profits, while a policy rate hike (7 Oct 2026), a UPI merchant fee and card-spend weakness reopened the margin question.** Newest first. Each item says which company it touches. Gaps: a search turned up no 2026 source for Bajaj Finserv app moves, Flipkart or Amazon pay-later, or Razorpay lending, so those carry no dated item.

- **4 Nov 2026, Chime Q3.** Revenue $718M, up 32%; active members 10.9M, up 20%; net income $44M; MyPay origination $5.3B with loss rates near 1%.[^6] Read-across for Navi and Paytm: small-ticket credit inside a primary account can pay.
- **3 Nov 2026, SBI Q2 FY27.** Net profit Rs 23,037.95 crore, up 14.28%, but it includes a Rs 7,288.47 crore one-off from an asset-management stake sale; GNPA 1.39%; deposits up 12.27% against advances up 18.17%.[^134] One source <span class="badge unconfirmed">Unconfirmed</span>. Affects HDFC and ICICI: the deposit race is tight.
- **3 Nov 2026, UPI October.** 25.47 billion transactions worth Rs 31.53 lakh crore; in September PhonePe held 45.6% of volume, Google Pay 32.2% and Paytm 8.1%.[^48] Affects PhonePe, Google Pay, Paytm and Navi (about 3.5% share, see 24 Sep).
- **Late Oct 2026, card data for September.** Cards in force 125.3M, up about 10%; spend down 5.9% year on year.[^57] HDFC Bank 32% of spend and Rs 23,800 per card against an industry Rs 16,400.[^135] August showed 124.05M cards and Rs 2.02 trillion of spend, with e-commerce spend up 4.77%.[^56] Affects HDFC, ICICI, and e-commerce card co-brands at Amazon and Flipkart.
- **27 Oct 2026, Paytm Q2 FY27.** Profit Rs 225 crore against Rs 21 crore; revenue Rs 2,648 crore, up 28%; financial-services distribution revenue Rs 912 crore, up 49%.[^136] Affects Paytm: loan distribution is now a core earner.
- **24 Oct 2026, Kotak Q2 FY27.** Standalone profit Rs 4,212 crore, up 29%; NIM 4.31% against 4.54%, blamed on FCNR(B) deposits; GNPA 1.04%.[^137] This is the first full year after RBI lifted its 2024 curbs (see 12 Feb 2025).
- **20 Oct 2026, Capital One Q3.** Net income $3,539M, up 11%; discount and interchange fees up 29% to $2,335M as the Discover network earns; Discover integration cost $338M in the quarter.[^138] Read-across for HDFC and ICICI: owning the network changes card economics.
- **19 Oct 2026, Bajaj Finance Q2 FY27.** Profit Rs 6,367 crore, up 29%; AUM Rs 5,84,624 crore, up 26.5%; GNPA 1.06%; 4.5M new customers in the quarter; cost of funds 7.87%.[^35] One source <span class="badge unconfirmed">Unconfirmed</span>. Affects Bajaj, the benchmark for consumer EMI lending.
- **17 Oct 2026, HDFC Bank Q2 FY27.** Profit Rs 19,510 crore, up 4.7%; NII Rs 34,619 crore; NIM 3.16% on assets; GNPA 1.11%; deposits up 18.8%; CASA 31.6%.[^139][^140] Affects HDFC: post-merger it is still rebuilding margin.
- **17 Oct 2026, ICICI Bank Q2 FY27.** Profit Rs 14,843 crore, up 20.1%; NIM 4.18% from 4.36% in Q1; GNPA 1.20%.[^21] Average CASA fell to 35.8% and reported growth was lifted by FCNR(B) deposits raised through an RBI swap facility.[^141] One source for CASA <span class="badge unconfirmed">Unconfirmed</span>. Affects ICICI, including its NRI push.
- **17 Oct 2026, Axis Bank Q2 FY27.** Profit Rs 7,003.3 crore, up 37.6%; NIM 3.36%; GNPA 1.16%; CASA 36%.[^142] One source <span class="badge unconfirmed">Unconfirmed</span>. Peer benchmark for HDFC and ICICI.
- **13 Oct 2026, NPCI defers UPI MDR.** A 0.4% merchant fee on selected person-to-merchant payments above Rs 2,000, capped at Rs 300, was due on 15 Oct; NPCI held it back for the festive season with no new date.[^143][^144] Affects PhonePe, Google Pay, Paytm, Razorpay and merchants such as Flipkart, Amazon, Swiggy and Zomato. This is deferred, not law in force.
- **13 Oct 2026, Wells Fargo Q3.** Net income $5.95B, up 6%; revenue $21.87B; more than 660,000 new card accounts.[^145] The asset cap lifted on 3 Jun 2025 now shows as card growth.
- **7 Oct 2026, RBI raises the repo rate.** Up 25 bps to 5.50%, the first hike since Feb 2023 per one source, stance "calibrated tightening"; FY27 inflation 5.2%, growth 7.1%.[^146][^14] Affects every lender: Navi and Bajaj cost of funds, HDFC and ICICI margins.
- **7 Oct 2026, RBI on Account Aggregators.** NBFC-AAs to become interoperable and deposit data to appear in consolidated statements, both targeted for 31 Dec 2026.[^147] Affects Navi and Bajaj underwriting; the [public infrastructure and agritech](#i27-public-digital-infrastructure-agritech) brief covers the rail.
- **24 Sep 2026, Navi FY26.** Loss Rs 465.99 crore on operating revenue Rs 2,981.7 crore; lending book Rs 13,138 crore, up 57.2%; GNPA 1.25%; personal loans 92% of AUM; UPI share 3.5%.[^148] One source <span class="badge unconfirmed">Unconfirmed</span>. Affects Navi directly.
- **10 Sep 2026, Nubank US launch.** US products launched through Missouri-based Lead Bank after a conditional OCC national bank approval in January.[^149][^150] Final FDIC and Federal Reserve approvals were still pending in January. The research could not find Nubank Q3 2026 results <span class="badge unconfirmed">Unconfirmed</span>.
- **13 Aug 2026, Navi IPO plan.** Filing pencilled for Jan to Mar 2027, about $315M per Bloomberg, with Prosus reported at about Rs 13,000 crore valuation.[^151] One source <span class="badge unconfirmed">Unconfirmed</span>. Affects Navi.
- **11 Aug 2026, Slice Q1 FY27.** Profit Rs 50.9 crore; deposits Rs 5,765 crore; CASA 43.9%; GNPA 4.36%.[^152] The bank pivot paid off after the October 2024 merger, but asset quality is weaker than the large banks.
- **30 Jun 2026, RBI Financial Stability Report.** Bank GNPA 1.8% at March 2026, projected 1.9% by March 2028.[^52] Microfinance credit grew for the first time after seven quarters of decline, while borrowers fell by 22.7 lakh.[^153]
- **Apr to Jun 2026, RBI rule pipeline.** Final: scale-based NBFC amendments (29 Apr, 24 Jun) and conduct rules on advertising and third-party sales, effective 1 Jan 2027. Draft: PPI directions (22 Apr) and model-risk guidance (24 Jun).[^65] Affects Paytm, PhonePe and Bajaj Markets, which sell third-party products.
- **7 May and 8 Apr 2026, digital lenders list and raise.** Kissht raised Rs 926 crore in an IPO that closed up 22% on debut.[^154] KreditBee raised $280M at $1.5B valuation and plans an IPO this financial year.[^155] Affects Navi: public comparables for its personal-loan book.
- **1 Jan and 1 Apr 2026, rules in force.** Co-lending directions (10% retention, loss guarantee up to 5%) took effect on 1 Jan.[^11] Two-factor authentication directions for digital payments had a 1 Apr compliance date.[^65] Affects Navi and Bajaj co-lending.
- **11 Mar 2026, Revolut full UK licence and Fi winds down.** The PRA lifted restrictions on Revolut; it had about 13M UK customers and about 70M worldwide.[^156] Its 2025 revenue was £4.5B and pretax profit £1.7B.[^157] The same week Fi told 3.5M customers its banking service with Federal Bank was ending.[^158] Affects Slice and Navi: scale or a licence, not a thin app.
- **28 Nov 2025, RBI card conduct directions.** For small finance banks and regional rural banks (the pages checked): late fees only after three days past due, at least a fortnight to pay, a one-page key fact statement, no unsolicited cards.[^159][^160] The commercial-bank text was not opened and RBI network choice for cards is not confirmed here <span class="badge unconfirmed">Unconfirmed</span>. Affects HDFC, ICICI and any Navi card.
- **Dec 2025, the personal-loan slowdown.** Banks and NBFCs held Rs 15.95 lakh crore of personal loans, up 11.6% year on year.[^161] Growth had been 14.2% in January 2025 against 18.2% a year earlier.[^162] New card issuance fell 28% in Jul to Sep 2025.[^59] Affects Navi, Bajaj, HDFC.
- **May to Jun 2025, lending rules.** The Digital Lending Directions came out in May (the page checked is dated 15 May 2025): DLA reporting from 15 Jun 2025, a key fact statement before signing, a cooling-off exit.[^163] A 7 Jun report says RBI barred lending against gold bullion and raised loan-to-value for small NBFC gold loans to 85%.[^164] The final text was not opened <span class="badge unconfirmed">Unconfirmed</span>.
- **18 May to 11 Jun 2025, global milestones.** Capital One closed Discover for about $51.8B in stock on 18 May.[^138] The Fed lifted the $1.95 trillion Wells Fargo asset cap on 3 Jun.[^165] Chime priced its IPO at $27 on 11 Jun.[^166]
- **12 Feb 2025 and 2 Dec 2024, RBI lifts curbs.** RBI removed the April 2024 curbs on Kotak (online onboarding and new credit cards).[^167] It lifted the October 2024 stop on Navi Finserv loan sanction, citing fixes on fair loan pricing.[^168] IIFL's gold-loan ban (4 Mar 2024) was lifted on 19 Sep 2024, just before this window.[^169] Pattern: RBI stops new business, the firm fixes, RBI lifts in about two to ten months.
- **Oct 2024, Slice merges into North East Small Finance Bank.** The merger completed in October 2024 and the combined bank reported its first profit in FY26.[^152]

Not confirmed: HDFC and ICICI outage or curb news in 2026, the Bajaj 2023 to 2024 RBI action and its lifting (not opened), Synapse follow-ups, and RBI card-network choice. Premium check: ET Prime or Mint for RuPay credit on UPI share and the deposit-growth story behind SBI's gap.

### India versus global

**India built the cheapest retail payment rail and the strictest stop-business regulator, so its lenders compete on distribution and risk models, while the West competes on interchange, rewards and charters.**

```diagram
type: compare
title: India and the US or UK on the same job
left: India
right: United States and United Kingdom
rows:
  - UPI is free to the payer, so the account is the product | Cards and ACH carry the rewards, so interchange funds the product
  - RuPay credit cards ride on UPI | Visa and Mastercard dominate, and Capital One now owns a network
  - Fintechs need a bank or NBFC licence partner | Chime uses partner banks, Nubank and Revolut chase their own charters
  - RBI orders a stop on new business, then lifts it | Consent orders, asset caps, and a stalled open banking rule
  - Account Aggregator is live and being widened | The US 1033 data rule is enjoined and being rewritten
```

- **Rails.** UPI did 25.47 billion transactions in October 2026, about 822 million a day.[^48] A zero-fee rail means the first fee on it, the deferred 0.4% MDR, is a major strategic event.[^143]
- **Cards.** India has 125.3M cards and about Rs 2 trillion of monthly spend, so spend per card is about Rs 16,300.[^57] Capital One earned $2,335M of discount and interchange fees in one quarter through its own network.[^138] Indian issuers pay network fees; Capital One now collects them.
- **Neobank path.** Chime has 10.9M active members and a MyPay line that originated $5.3B in a quarter.[^6] In India the same position needs a licence: Slice became a bank and Fi shut its banking service after its partner bank ended the tie.[^152][^158]
- **Regulator style.** RBI acted on Navi Finserv and Kotak by order, and lifted both after fixes.[^168][^167] In the US, the Wells Fargo cap lasted seven years.[^165]
- **Open data.** The CFPB rule is on the books but effectively unenforceable after a Kentucky court injunction; the CFPB plans to allow bank fees after a free-request threshold.[^170] India's RBI is making Account Aggregators interoperable by 31 Dec 2026.[^147]

### Open fights and where moats are real or weak

**Moats are real where a firm owns cheap deposits, a network or a primary account, and weak where growth rests on a partner bank, a loan-pricing gap or a free rail.**

| Fight | Real moat | Weak moat | Evidence |
|---|---|---|---|
| Deposits | HDFC and Axis hold CASA of 31.6% and 36% | ICICI average CASA fell to 35.8%, term deposits and FCNR(B) fill the gap |[^139][^141] |
| Card issuing | HDFC takes 32% of spend and Rs 23,800 per card | Spend fell 5.9% year on year; issuance fell 28% in a 2025 quarter |[^57][^59] |
| UPI apps | PhonePe 45.6% and Google Pay 32.2% of volume | No fee on the rail; the MDR is deferred |[^48] |
| Digital personal loans | Bajaj: AUM Rs 5,84,624 crore, GNPA 1.06% | Navi's book is 92% personal loans and still loss-making |[^35][^148] |
| Neobank versus bank | Chime: 10.9M members, third straight GAAP profit | Fi's banking service ended after a partner bank exit |[^6][^158] |
| Card network | Capital One owns Discover and reissued debit onto it | RuPay on UPI is a rail fight Indian issuers do not control |[^138] |
| Open data | India: AA rail, widening by Dec 2026 | US: fee rewrite favours banks over aggregators, on this guide's reading |[^170] |

The sharpest fight is whether lenders can price risk better than the regulator tolerates: RBI's lift-after-fixes pattern shows the licence is the moat. This is an inference, not a sourced claim.

### What PMs in this industry worry about

**The worries are a stop-business order from RBI, margin squeeze as the rate cycle turns, and unsecured credit that looks clean until a cohort ages.**

- **Regulator action.** Kotak lost online onboarding and new cards from 24 Apr 2024 to 12 Feb 2025, and Navi Finserv lost loan sanction from 21 Oct to 2 Dec 2024.[^167][^168] Pricing fairness, KFS and consent flows are product features, not legal footnotes.
- **Margin compression.** NIM fell at ICICI (4.36% to 4.18%), Kotak (4.54% to 4.31% year on year) and HDFC (3.26% to 3.16% on assets).[^21][^137][^139] A rate hike on 7 Oct raises funding cost before asset yields reprice.
- **Concentration.** Navi's personal loans are 92% of AUM and CareEdge flagged it as an asset-quality risk.[^148]
- **Card growth stalled.** Spend fell 5.9% year on year in September on a high base.[^57] A PM must separate base effect from real demand loss before changing offers.
- **Fee on a free rail.** The 0.4% MDR on larger merchant payments is deferred, and its start date is open.[^143]
- **Microfinance and small loans.** Borrowers fell by 22.7 lakh in the March 2026 quarter even as credit grew.[^153]
- **Cyber and AI risk.** The June 2026 FSR named AI-enabled cyberattacks as the top near-term cyber risk.[^52]
- **Partner-bank dependence.** Fi's service ended when Federal Bank realigned its business.[^158]

### Metrics that matter

**A bank's north star is profit after credit cost on a stable deposit base; a card issuer's is spend that is active, paid on time and revolved profitably.** Peer values below are from Q2 FY27 results (Jul to Sep 2026) unless noted.

```diagram
type: tree
title: Driver tree for a lender such as Navi Finserv or Bajaj Finance
tree: |
  North star: profit after credit cost = AUM x (yield - cost of funds - credit cost - opex)
    AUM
      Applications and approval rate
      Disbursement per customer and ticket size
      Repeat borrowers and run-off
    Yield minus cost of funds
      Pricing and processing fee
      Cost of funds (repo, deposits, co-lending partner)
    Credit cost
      First-payment default and early delinquency (30, 60, 90 days)
      Collection efficiency and recovery
    Guardrails
      Complaint rate and recovery-agent conduct
      Key fact statement and cooling-off compliance
      Concentration (share of personal loans in AUM)
```

```diagram
type: tree
title: Driver tree for a credit card issuer
tree: |
  North star: profit per active card = (interchange + interest + fees) - rewards - credit cost - opex
    Active cards
      Cards issued and approval rate
      Activation within 30 days
      Share of cards with a spend each month
    Spend per active card
      Primary-card share (wallet share)
      Category mix (online, POS, UPI-linked)
    Revenue per Rs of spend
      Interchange net of rewards
      Revolve share and interest margin
      Fees (annual, late, forex)
    Guardrails
      Delinquency (30 and 90 days) and credit cost
      Dispute and complaint rate
      Fraud loss and authorisation success
```

| Metric | Definition | Recent value or healthy range | Chip |
|---|---|---|---|
| NIM | Net interest income over average interest-earning assets | Large banks: HDFC 3.16% on assets, Axis 3.36%, ICICI 4.18%, Kotak 4.31% |[^140][^21] |
| CASA ratio | Current and savings deposits as a share of deposits | HDFC 31.6%, Axis 36%, Slice 43.9% |[^139][^152] |
| GNPA | Loans 90+ days overdue over gross advances | SBI 1.39%, HDFC 1.11%, Navi 1.25%, Slice 4.36% |[^134][^148] |
| Credit cost | Provisions on loans over average loans, annualised | SBI about 0.22%, HDFC 0.44%, Axis 0.45% |[^134][^142] |
| Cost-to-income | Operating cost over operating income | No sourced figure found; roughly 35 to 45% for large private banks is an assumption | <span class="badge unconfirmed">Unconfirmed</span> |
| Collection efficiency | Amount collected over amount due in the month | No public peer benchmark found; track by cohort | <span class="badge unconfirmed">Unconfirmed</span> |
| Approval rate | Approved applications over applications | No public benchmark found; falls when underwriting tightens | <span class="badge unconfirmed">Unconfirmed</span> |

| Metric | Definition | Recent value or healthy range | Chip |
|---|---|---|---|
| Card spend per card | Monthly card spend over cards in force | Industry Rs 16,400; HDFC Rs 23,800; SBI Card Rs 15,100 (Sep 2026) |[^135] |
| Revolve share | Share of card balances that carry interest | No sourced figure; receivables over spend was 12.3% (trailing three months) as a proxy |[^135] |
| Card activation | Cards with a first spend within 30 days | No public benchmark found; low activation means paid acquisition wasted | <span class="badge unconfirmed">Unconfirmed</span> |
| Primary-account share | Customers whose salary or main spend sits with you | No public benchmark; CASA and spend per card are the proxies | <span class="badge unconfirmed">Unconfirmed</span> |
| UPI success rate | Successful over attempted payments | No figure opened this pass; volume was 25.47 billion in Oct 2026 |[^48] |
| App uptime | Share of time core flows work | No public figure opened; outages triggered the HDFC curbs of 2020 to 2021 (background, not sourced here) | <span class="badge unconfirmed">Unconfirmed</span> |
| Complaint rate | Complaints per 10,000 accounts or cards | No sourced figure; RBI Ombudsman route exists after 30 days |[^160] |

### Strategic questions the industry faces

1. You are PM at Navi: launch our credit card (GTM, reported in BTC Handbook 2026 p.170[^27]).[^27]
2. Design an MVP for EMI payment on the Navi insurance app, to launch in 15 days (design, BTC Handbook 2026 p.170[^27]).[^27]
3. What issues do you see in ICICI's iMobile Pay and how would you improve it (improve, BTC Handbook 2026 p.132[^24])?[^24]
4. Design a product for ICICI Bank for NRIs (GTM, BTC Handbook 2026 p.149[^23]).[^23]
5. Flipkart BNPL grows 20 percent month on month. What would you watch so it does not become a default problem (metrics, BTC Handbook 2026 p.181[^28])?[^28]
6. NPCI will levy a 0.4 percent merchant fee on UPI payments above Rs 2,000. What should a payments app do (strategy)?
7. Card spend fell 5.9 percent year on year while cards in force grew about 10 percent. Find the cause (RCA).
8. Estimate the yearly interchange pool of Indian credit cards (estimation).

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. Launch the Navi credit card (GTM).**
- *Way in.* The test is whether you start from Navi's own users, not a generic card launch. Stance: sell to existing UPI and loan users first.
- *Breaks down with.* Card profit = active cards x spend x (interchange - rewards) + revolve interest - credit cost.

**Q2. EMI MVP on the Navi insurance app in 15 days (design).**
- *Way in.* The test is scoping: reuse Navi's lending stack, build one screen, not a new product.
- *Breaks down with.* Funnel: premium views, EMI taps, approvals, first EMI paid.

**Q3. Improve ICICI iMobile Pay (improve).**
- *Way in.* Pick one user and one moment where trust breaks: a failed payment. Stance: fix recovery, not features.
- *Breaks down with.* Success rate = bank-side success x app-side success x network success.

**Q4. Product for ICICI NRIs (GTM).**
- *Way in.* Wedge is money moving into India, which ICICI already has an appetite for.
- *Breaks down with.* NRI value = deposits + remittance fees + cross-sell loans.

**Q5. Flipkart BNPL growing 20 percent a month (metrics).**
- *Way in.* Fast growth hides default because losses show late. Stance: track cohorts, not totals.
- *Breaks down with.* Loss = cohort size x default x loss given default; watch default by weeks since first purchase.

**Q6. UPI MDR of 0.4 percent above Rs 2,000 (strategy).**
- *Way in.* The fee is deferred, so the answer is a plan for a date not yet set.
- *Breaks down with.* Revenue = payments above Rs 2,000 x 0.4% (capped) x share the app keeps (assumption).

**Q7. Card spend down 5.9 percent while cards grew about 10 percent (RCA).**
- *Way in.* Separate base effect, mix and real demand. Stance: likely base effect, check before acting.
- *Breaks down with.* Spend = cards in force x active share x spend per active card.

**Q8. Yearly interchange pool of Indian credit cards (estimation).**
- *Way in.* Tree: spend times take rate. Say the assumption aloud.
- *Breaks down with.* Pool = cards x spend per card x 12 x interchange rate.

::: sources
Built on:
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- IIMC PM Casebook 2023-24
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 164 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 67 items in this module
As of: 16 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [theweek.in](https://theweek.in/wire-updates/business/2026/10/30/bank-credit-grows-17-94-pc-outpaces-deposit-growth-rbi-data.html)
[^2]: [investywise.com](https://investywise.com/?p=120847)
[^3]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/hdfc-bank-q2-fy27-results-cmvl8pdbv00072jpawkcjr0qm)
[^4]: [investor.capitalone.com](https://investor.capitalone.com/news-releases/news-release-details/capital-one-reports-third-quarter-2026-net-income-35-billion-or)
[^5]: [kotakneo.com](https://kotakneo.com/news/stocks/bajaj-finance-share-price-and-q2-fy-27-results/)
[^6]: [sec.gov](https://sec.gov/Archives/edgar/data/0001795586/000179558626000052/ex991q326.htm)
[^7]: [investywise.com](https://investywise.com/?p=128779)
[^8]: [nu.com](https://nu.com/en/newsroom/company/nu-holdings-ltd-reports-third-quarter-2026-financial-results)
[^9]: [sec.gov](https://sec.gov/Archives/edgar/data/0001795586/000179558626000056/chym-20260930.htm)
[^10]: [en.wikipedia.org](https://en.wikipedia.org/wiki/RuPay)
[^11]: [yourstory.com](https://yourstory.com/2025/08/kyc-rbi-co-lending-directions-nbfc-digital-lending)
[^12]: [cdn.nubank.com.br](https://cdn.nubank.com.br/newsletter/nuheadlines-editions/50/nuheadlines-50-en.html)
[^13]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63839)
[^14]: [drishtiias.com](https://drishtiias.com/daily-updates/daily-news-analysis/rbi-mpc-raises-repo-rate-to-5-50/print_manually)
[^15]: [hdfc.bank.in](https://hdfc.bank.in/content/dam/hdfcbankpws/in/en/pdf/about-us/financial-results/2026-2027/quarter-2/financial-results-for-the-quarter-ended-sep-30-2026.pdf)
[^16]: [sbicard.com](https://sbicard.com/sbi-card-en/assets/docs/pdf/who-we-are/notices/SEFilingOutcomeofBoardMeeting23oct2026.pdf)
[^17]: [sbicard.com](https://sbicard.com/sbi-card-en/assets/docs/pdf/who-we-are/notices/Investor-Presentation.pdf)
[^18]: [hdfc.bank.in](https://hdfc.bank.in/content/dam/hdfcbankpws/in/en/pdf/about-us/financial-results/2026-2027/quarter-2/press-release-sep-2026.pdf)
[^19]: [hdfc.bank.in](https://hdfc.bank.in/content/dam/hdfcbankpws/in/en/pdf/about-us/financial-results/2026-2027/quarter-2/q2fy27-earnings-presentation.pdf)
[^20]: [hdfc.bank.in](https://hdfc.bank.in/content/dam/hdfcbankpws/in/en/pdf/about-us/financial-results/2026-2027/quarter-2/HDFCB-Transcript-Oct17-2026-vF.pdf)
[^21]: [businesstoday.in](https://businesstoday.in/markets/stocks/story/icici-bank-q2-results-net-profit-jumps-20-to-rs-14843-crore-nim-contracts-562250-2026-10-17)
[^22]: [hdfc.bank.in](https://hdfc.bank.in/content/dam/hdfcbankpws/in/en/personal-banking/about-us/stakeholders-information/disclosures/schedule-of-investor-and-analyst-meet/investor-presentation.pdf)
[^23]: ISB BTC Handbook 2026, p.149
[^24]: ISB BTC Handbook 2026, p.132
[^25]: [fintechbiznews.com](https://fintechbiznews.com/fintech-digital-payment-/sbi-cards-pat-up-75-yoy-at-rs778-cr)
[^26]: [compoundingai.in](https://compoundingai.in/market-news/sbicard-q2-fy27-earnings-call)
[^27]: ISB BTC Handbook 2026, p.170
[^28]: ISB BTC Handbook 2026, p.181
[^29]: [nsearchives.nseindia.com](https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_210552_05112026184411_iXBRL_WEB.html)
[^30]: [inc42.com](https://inc42.com/?p=579397)
[^31]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/moneyview-hybrid-aum-funding-model-ppt-cmw3jh8hy0065jk2rc69p6h2b)
[^32]: [entrackr.com](https://entrackr.com/fintrackr/moneyview-reports-rs-210-cr-profit-on-rs-2373-cr-revenue-in-9m-fy26-11177162)
[^33]: [investywise.com](https://investywise.com/bajaj-finance-financial-results-for-q2-fy27-announced/)
[^34]: [compoundingai.in](https://compoundingai.in/market-news/bajfinance-q2-fy27-results-analysis)
[^35]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/bajaj-finance-q2fy27-profit-guidance-cmvkyh0al002f2ls0snyacaw4)
[^36]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/bajaj-q2-83a80772-c528-4d6b-b9f6-f084e10d8189)
[^37]: ISB BTC Handbook 2026, p.153
[^38]: ISB BTC Handbook 2026, p.137
[^39]: [247wallst.com](https://247wallst.com/cards/chime-financial-q3-2026-earnings-chym-01m6m94zb3mqcp3v2s1t3wjxy9)
[^40]: [chime.com](https://chime.com/newsroom/chime-reports-third-quarter-2026-financial-results/)
[^41]: [panabee.com](https://panabee.com/news/chime-financial-earnings-q3-2026)
[^42]: [international.nubank.com.br](https://international.nubank.com.br/company/nu-holdings-ltd-reports-second-quarter-2026-financial-results/)
[^43]: [nu.com](https://nu.com/en/newsroom/company/nu-holdings-ltd-reports-second-quarter-2026-financial-results)
[^44]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Interchange_fee)
[^45]: [mondaq.com](https://mondaq.com/india/financial-services/1629916/rbi-digital-lending-directions-2025-an-overview)
[^46]: [indiafintech.substack.com](https://indiafintech.substack.com/p/rbis-february-2026-policy-the-regulatory)
[^47]: [kotakneo.com](https://kotakneo.com/news/regulations/rbi-financial-stability-report-bank-npas-below-2-percent-fy28/)
[^48]: [india.entrepreneur.com](https://india.entrepreneur.com/business-news/upi-hits-record-25-47-bn-transactions-in-october-daily-value-crosses-inr-1-l-cr)
[^49]: [rbi.org.in](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13155)
[^50]: [productgrowth.in](https://productgrowth.in/numbers/bank-credit-deposit-growth-india/)
[^51]: [fintechbiznews.com](https://fintechbiznews.com/lenders-banks/pvt-banks-relying-heavily-on-higher-cost-tds-cds)
[^52]: [businesstoday.in](https://businesstoday.in/latest/corporate/story/bank-npas-may-edge-up-to-1-9-by-fy28-despite-stronger-balance-sheets-rbi-in-financial-stability-report-540134-2026-06-30)
[^53]: [elplaw.in](https://elplaw.in/wp-content/uploads/2026/07/Financial-stability-report-June-2026-some-important-takeaways.pdf)
[^54]: [investywise.com](https://investywise.com/?p=122594)
[^55]: [psuconnect.in](https://psuconnect.in/financial/sbi-cards-reports-strong-q2-fy27-results-pat-rises-75-yoy-to-777-60-crore)
[^56]: [angelone.in](https://angelone.in/news/economy/credit-card-spending-declines-by-2-8-to-2-02-trillion-in-august-2026)
[^57]: [lapaasvoice.com](https://lapaasvoice.com/credit-card-spending-falls-5-9-in-september-first-decline-since-february-2021/)
[^58]: [newsbytesapp.com](https://newsbytesapp.com/news/business/india-s-credit-card-spending-falls-for-first-time-since-2021/story)
[^59]: [openthemagazine.com](https://openthemagazine.com/business/credit-card-growth-loses-steam-as-issuance-slumps-and-banks-turn-cautious)
[^60]: [policycircle.org](https://policycircle.org/economy/rbi-financial-stability-report-loans/amp/)
[^61]: [sansalegal.com](https://sansalegal.com/post/rbi-eases-default-loss-guarantee-rules-for-nbfcs-in-digital-lending-framework)
[^62]: [inc42.com](https://inc42.com/buzz/rbi-asks-banks-to-offer-customers-flexible-card-network-choice)
[^63]: [khaitanco.com](https://khaitanco.com/thought-leadership/relief-for-NBFCs-and-Microfinance-Institutions)
[^64]: [mondaq.com](https://mondaq.com/india/financial-services/1757678/banking-finance-digest-march-09-2026)
[^65]: [khaitanco.com](https://khaitanco.com/sites/default/files/2026-09/Fintech%20Roundup_0.pdf)
[^66]: [outlookbusiness.com](https://outlookbusiness.com/news/rbi-credit-card-rules-change-heres-what-cardholders-should-know)
[^67]: [indiatvnews.com](https://indiatvnews.com/amp/business/personal-finance/big-relief-for-credit-card-users-as-rbi-s-new-rule-provides-3-days-of-grace-period-on-bill-payment-details-2026-04-30-1039477)
[^68]: [analyticsinsight.net](https://analyticsinsight.net/news/upis-record-breaking-october-puts-merchant-monetization-back-in-focus)
[^69]: [argus-p.com](https://argus-p.com/updates/updates/rbi-digital-lending-directions-2025-an-overview/)
[^70]: [legal500.com](https://legal500.com/intelligence/india/technology/digital-lending-directions-2025)
[^71]: [cardtrail.in](https://cardtrail.in/news/rbi-credit-card-circular-2025-2026/)
[^72]: [money9.com](https://money9.com/news/exclusive/banks-must-give-option-to-choose-card-network-rbi-130902.html)
[^73]: [lexplosion.in](https://lexplosion.in/?p=137081)
[^74]: [bankingindiaupdate.pages.dev](https://bankingindiaupdate.pages.dev/blog/2026-04-30-indian-credit-card-rules-april-2026/)
[^75]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Unified_Payments_Interface)
[^76]: [outlookbusiness.com](https://outlookbusiness.com/news/no-charge-for-rupay-credit-card-use-on-upi-for-transaction-up-to-rs-2-000-npci-news-227737)
[^77]: [siasat.com](https://siasat.com/credit-card-spendings-via-upi-platform-touch-new-high-3074900)
[^78]: [cardtrail.in](https://cardtrail.in/news/rupay-credit-card-upi-expansion-2026/)
[^79]: [upstox.com](https://upstox.com/news/market-news/economy/rbi-mpc-meeting-october-7-2026-live-updates-governor-sanjay-malhotra-speech-repo-rate-hike-key-highlights/liveblog-201398/)
[^80]: [nationalheraldindia.com](https://nationalheraldindia.com/business/rbi-holds-repo-rate-at-55-pc-eases-prudential-norms-and-confirms-upi-will-stay-free)
[^81]: [mondaq.com](https://mondaq.com/india/financial-services/1600072/rbi-eases-risk-weight-on-consumer-credit-and-bank-loan-relief-for-nbfcs-and-microfinance-institutions)
[^82]: [upstox.com](https://upstox.com/news/market-news/stocks/banking-nbf-cs-stocks-jump-up-to-8-as-rbi-eases-risk-weight-for-lending-check-details/article-148767)
[^83]: [basispointinsight.com](https://basispointinsight.com/Story/partly-monetary-policy--largely-credit-policy-_cd363a03981d.html)
[^84]: [kpmg.com](https://kpmg.com/in/en/insights/2025/12/reserve-bank-of-india-rbi-authentication-mechanisms-for-digital-payment-transactions-directions-2025.html)
[^85]: [outlookmoney.com](https://outlookmoney.com/banking/rbi-mpc-meet-2026-rbi-announces-measures-to-ease-lending-promotion-of-digital-payments-and-financial-inclusion)
[^86]: [outlookmoney.com](https://outlookmoney.com/banking/who-pays-when-a-digital-fraud-takes-place-rbi-shifts-burden-of-proof-to-banks)
[^87]: [business-standard.com](https://business-standard.com/amp/industry/banking/15-more-banks-to-adopt-rbi-s-mulehunter-fraud-detection-tool-by-october-125080101845_1.html)
[^88]: [ibtimes.co.in](https://ibtimes.co.in/rbi-speeds-idpic-rollout-combat-digital-payment-frauds-pilot-running-8-banks-906120)
[^89]: [businesstoday.in](https://businesstoday.in/personal-finance/banking/story/rbi-mandates-banks-to-adopt-bankin-domains-for-safer-digital-access-check-faqs-473150-2025-04-22)
[^90]: [rbi.org.in](https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62621)
[^91]: [businesstoday.in](https://businesstoday.in/latest/corporate/story/rbi-cancels-paytm-payments-bank-licence-what-it-means-for-operations-upi-wallet-payments-customers-527405-2026-04-24)
[^92]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Kotak_Mahindra_Bank)
[^93]: [business-standard.com](https://business-standard.com/amp/finance/news/rbi-lifts-restrictions-on-kotak-mahindra-bank-on-onboarding-new-customers-125021201519_1.html)
[^94]: [en.wikipedia.org](https://en.wikipedia.org/wiki/HDFC_Bank)
[^95]: [businesstoday.in](https://businesstoday.in/amp/latest/corporate/story/rbi-lifts-restrictions-on-bajaj-finances-ecom-insta-emi-card-with-immediate-effect-428050-2024-05-02)
[^96]: [business-standard.com](https://business-standard.com/amp/finance/personal-finance/rbi-lifts-curbs-what-the-bajaj-fin-insta-emi-card-controversy-is-about-124050300201_1.html)
[^97]: [business-standard.com](https://business-standard.com/amp/finance/news/cease-desist-reserve-bank-of-india-s-quick-shift-on-nbfc-curbs-125010901457_1.html)
[^98]: [yourstory.com](https://yourstory.com/2024/12/rbi-lifts-lending-restrictions-on-navi-finserv-after-remedial-actions)
[^99]: [entrackr.com](https://entrackr.com/news/rbi-lifts-loan-sanction-ban-on-sachin-bansal-led-navi-finserv-7665724)
[^100]: [corporate.cyrilamarchandblogs.com](https://corporate.cyrilamarchandblogs.com/2025/11/fig-paper-no-52-rbi-directions-on-lending-against-gold-and-silver-collateral-a-harmonised-regulatory-framework/)
[^101]: [shriramfinance.in](https://shriramfinance.in/articles/gold-loan/2026/rbi-releases-final-guidelines-for-lending-against-gold-and-silver-collateral)
[^102]: [indiainfoline.com](https://indiainfoline.com/news/markets/icra-rbis-revised-regulatory-framework-to-harmonise-microfinance-regulations-across-lenders-provides-more-flexibility-to-nbfc-mfis)
[^103]: [indiainfoline.com](https://indiainfoline.com/news/markets/reserve-bank-of-india-removes-pricing-caps-for-microfinance-lenders)
[^104]: [vinodkothari.com](https://vinodkothari.com/2025/08/rbi-issues-co-lending-directions-2025/)
[^105]: [hyperverge.co](https://hyperverge.co/blog/rbi-kyc-guidelines/)
[^106]: [ksandk.com](https://ksandk.com/md/newsletter/rbis-revised-kyc-directions-2025/)
[^107]: [taxmann.com](https://taxmann.com/post/blog/rbi-amends-credit-information-reporting-directions-to-mandate-weekly-credit-data-submission/)
[^108]: [oga-prod.angelone.in](https://oga-prod.angelone.in/news/economy/rbi-mandates-weekly-loan-data-reporting-to-credit-information-companies-from-april-1-2026)
[^109]: [caalley.com](https://caalley.com/news-updates/indian-news/your-credit-report-goes-weekly-what-rbi-s-new-rules-mean-for-emis-cards-and-loans)
[^110]: [business-standard.com](https://business-standard.com/amp/finance/news/rbi-permits-minors-above-10-yrs-to-operate-bank-accounts-independently-125042101090_1.html)
[^111]: [sarafpartners.com](https://sarafpartners.com/rbi-publishes-its-statement-on-developmental-and-regulatory-policy/)
[^112]: [outlookmoney.com](https://outlookmoney.com/personal-finance/rbi-to-introduce-risk-based-deposit-insurance-pricing-from-april-2026-depositor-cover-to-remain-unchanged)
[^113]: [kotakneo.com](https://kotakneo.com/news/market-news/government-bank-deposit-insurance-cover-7-5-lakh-finance-ministry-pmo-proposal/)
[^114]: [consumerfinance.gov](https://consumerfinance.gov/rules-policy/final-rules/required-rulemaking-on-personal-financial-data-rights/)
[^115]: [consumerfinance.gov](https://consumerfinance.gov/personal-financial-data-rights/)
[^116]: [consumerfinance.gov](https://consumerfinance.gov/about-us/newsroom/)
[^117]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Durbin_amendment)
[^118]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Capital_One)
[^119]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Synapse_Financial_Technologies)
[^120]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Banking_as_a_service)
[^121]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Revolut)
[^122]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Open_banking)
[^123]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Payment_Services_Directive)
[^124]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Pix_(payment_system))
[^125]: [en.wikipedia.org](https://en.wikipedia.org/wiki/GENIUS_Act)
[^126]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Pradhan_Mantri_Jan_Dhan_Yojana)
[^127]: [corplawupdates.in](https://corplawupdates.in/updates/rbi-repo-rate-hike-5-50-percent-october-2026)
[^128]: [gokiwi.in](https://gokiwi.in/blog/rbi-and-npci-data)
[^129]: [en.wikipedia.org](https://en.wikipedia.org/wiki/YONO)
[^130]: [sixfinance.app](https://sixfinance.app/news/credit-cards/upi-and-digital-payments/upi-linked-credit-cards-see-explosive-growth-hdfc-axis-icici-expand-rupay-lineup)
[^131]: [5paisa.com](https://5paisa.com/blog/banking-stocks-to-watch-after-q2-fy27-results)
[^132]: [kalkine.co.in](https://kalkine.co.in/article/earnings/october-17-results-day-banking-giants-report-as-icici-shines-hdfc-bank-steady-and-axis-rebounds)
[^133]: [business-standard.com](https://business-standard.com/finance/news/rbi-mpc-october-2026-repo-rate-hike-inflation-growth-gdp-sanjay-malhotra-126100700222_1.html)
[^134]: [compoundingai.in](https://compoundingai.in/market-news/sbin-q2-fy27-results-analysis)
[^135]: [hellobanker.in](https://hellobanker.in/?p=92770)
[^136]: [devdiscourse.com](https://devdiscourse.com/article/business/3997726-paytm-q2-fy27-profit-rises-over-10-fold-to-225-crore-revenue-grows-28-to-2648-crore)
[^137]: [psuconnect.in](https://psuconnect.in/financial/kotak-mahindra-bank-q2fy27-results-standalone-pat-rises-29-to-4212-crore)
[^138]: [beancount.io](https://beancount.io/blog/2026/10/21/capital-one-fy2026-q3-earnings-analysis)
[^139]: [hellobanker.in](https://hellobanker.in/hdfc-bank-q2-results-fy27-net-profit-rises-4-7-to-₹19510-crore-npa-ratio-improves-to-1-11/)
[^140]: [goodreturns.in](https://goodreturns.in/news/hdfc-bank-q2-results-good-or-bad-largest-indian-bank-earns-rs-19-510-crore-profit-nii-up-10-yoy-1542241.html)
[^141]: [indmoney.com](https://indmoney.com/blog/stocks/icici-bank-q2-results)
[^142]: [hellobanker.in](https://hellobanker.in/axis-bank-q2-results-fy27-net-profit-jumps-37-6-to-₹7003-crore-nii-beats-estimates-and-asset-quality-improves/)
[^143]: [theweek.in](https://theweek.in/news/biz-tech/2026/10/13/npci-defers-upi-mdr-until-after-diwali.amp.html)
[^144]: [freepressjournal.in](https://freepressjournal.in/business/upi-transactions-fall-18-in-september-to-2407-billion-ahead-of-october-15-mdr-rollout)
[^145]: [vermoegenszentrum.ch](https://vermoegenszentrum.ch/en/stock-exchange-and-markets/news/wells-fargo-q3-2026-net-income-rises-6-usd-595-billion-eps-climbs)
[^146]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63742)
[^147]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=63743)
[^148]: [inc42.com](https://inc42.com/buzz/ipo-bound-navis-fy26-loss-more-than-triples-to-₹466-cr/)
[^149]: [fool.com](https://fool.com/investing/2026/10/25/nu-holdings-1-billion-quarter-launching-us/)
[^150]: [fintool.com](https://fintool.com/news/nubank-us-banking-charter-occ-approval)
[^151]: [thenextweb.com](https://thenextweb.com/news/navi-sachin-bansal-315m-ipo)
[^152]: [inc42.com](https://inc42.com/buzz/slice-swings-to-₹51-cr-profit-in-q1-total-income-rises-39-yoy/)
[^153]: [freepressjournal.in](https://freepressjournal.in/business/microfinance-credit-grows-after-seven-quarters-as-borrower-base-shrinks-rbi-financial-stability-report)
[^154]: [pulse.bot](https://pulse.bot/fintech/deals/kissht-raises-112m-in-ipo-shares-surge-22-on-debut-99082e33-df13-4485-8a5b-af57b7935dd1/)
[^155]: [businesstoday.in](https://businesstoday.in/technology/story/kreditbee-turns-unicorn-with-280-million-funding-gears-up-for-ipo-push-524566-2026-04-08)
[^156]: [bankingdive.com](https://bankingdive.com/news/revolut-gets-full-uk-license-storonsky-pra-mobilization/814457/)
[^157]: [ajbell.co.uk](https://ajbell.co.uk/news/articles/revolut-reveals-record-profit-landmark-year-customer-base-jumps)
[^158]: [techcrunch.com](https://techcrunch.com/2026/03/11/india-neobank-fi-winds-down-banking-services-on-its-platform)
[^159]: [rbi.org.in](https://rbi.org.in/SCRIPTS/BS_ViewMasDirections.aspx?id=13123)
[^160]: [rbi.org.in](https://rbi.org.in/SCRIPTS/BS_ViewMasDirections.aspx?id=13052)
[^161]: [theweek.in](https://theweek.in/theweek/business/2026/05/25/personal-loans-your-quickest-route-to-funds-but-at-what-cost.html)
[^162]: [outlookmoney.com](https://outlookmoney.com/banking/personal-loan-growth-dips-to-142-per-cent-in-january-rbi-data)
[^163]: [lexplosion.in](https://lexplosion.in/rbi-issues-consolidated-guidelines-on-digital-lending-effective-immediately/)
[^164]: [outlookbusiness.com](https://outlookbusiness.com/markets/rbi-bans-lending-against-gold-bullion-allows-loans-on-jewellery-to-balance-risk-liquidity)
[^165]: [insurancenewsnet.com](https://insurancenewsnet.com/oarticle/feds-lift-wells-fargo-2t-asset-cap-penalty-imposed-after-fake-account-scandal)
[^166]: [chime.com](https://chime.com/newsroom/chime-announces-pricing-of-initial-public-offering/)
[^167]: [rbi.org.in](https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=59737)
[^168]: [rbi.org.in](https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=59226)
[^169]: [freepressjournal.in](https://freepressjournal.in/amp/business/rbi-lifts-ban-on-iifl-finances-gold-loan-business)
[^170]: [consumerfinancemonitor.com](https://consumerfinancemonitor.com/2026/06/26/open-banking-regulation-in-2026-federal-regulation-resurfaces-as-states-bring-data-sharing-into-focus/)
