---
id: b11-pricing
title: Pricing and monetisation
section: learn
order: 13
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Price a product or test a price change by fixing the goal, building a range from two or more anchors, checking break-even and naming the test that would settle it.
prereqs: [b9-strategy]
group: question-types
question_type: pricing
related: [b9-strategy, b10-gtm, b12-estimation, r3-strategy-growth-and-pricing-frameworks, r4-metrics-and-formulas, rapido-bike-taxi-flat-fee]
tags: [pricing, monetisation, willingness-to-pay, elasticity, break-even, freemium, take-rate, tier-2-3]
---

# Pricing and monetisation

After this page you can take "how would you price X", "how would you make money from X" or "what if we cut the price", build a defensible range, check the break-even and say how you would test it. Reading takes about 20 minutes; the practice prompts at the end fill a week.

::: try
**Test yourself first.** A quick-commerce app charges ₹299 a month for a membership with free delivery. The founder wants to drop it to ₹249. Take 60 seconds with a pen. Write three or four things you would want to know, and the single number that would decide whether she is right.

The worked answer below returns to this exact setup.
:::

## What the interviewer is testing

Nobody can know the right price in a meeting room, so your number matters less than how you reach it. You fix what the business wants first, bracket the price with more than one anchor (a fixed reference point such as cost), allow for different kinds of customer, and check the answer with arithmetic. A monetisation question ("how would you make money from X") is the same exercise with one step in front: decide who pays and how, then how much. The books teach the same anchors: cost, competitors and customer value.[^1][^2][^3]

What gets scored:
- **Goal first.** You ask what the price is for before you name a figure.
- **A range, then a number.** You use at least two anchors and commit.
- **Segments.** You see that customers value the product differently.
- **Break-even.** You can work out what volume a price change needs.
- **A test.** You say how you would check the price and what could go wrong.

## The approach

```diagram
type: flow
title: Pricing in seven moves
steps:
  - Goal | Share, profit or first-time use
  - Stage | New category, growing or mature
  - Anchors | Cost floor, competitor reference, value ceiling
  - Segments | Who values it how much
  - Model | How you charge
  - Maths | Margin per sale, the volume that keeps profit level, how demand reacts
  - Test and commit | A range, one number, one experiment, one risk
```

### 1. Fix the goal

Ask what the price is meant to do. A lower price tends to win share, a higher one protects profit, and a premium brand should not slash prices overnight.[^2][^4][^5]

::: say
"Before I suggest a number, is the aim to grow share, make the most profit, or get people to try it at all?"
:::

### 2. Place the product

In a young market customers have no price in their heads, so cost and value set it. In a crowded one, competitors set the reference and you position against it. A distinctive launch can open high and come down (called skimming); a challenger that needs volume can open low and raise later (penetration).[^6][^7][^4]

::: say
"Is this a new category, or are there established players whose prices customers already know?"
:::

### 3. Build the range from at least two anchors

- **Cost** gives the floor: unit cost plus margin, or the price at which you break even. It suits physical goods and says little about digital ones, where one more user costs almost nothing.[^8][^3]
- **Competitors** give a reference: what the nearest alternative costs, plus a premium for what you do better or less for what you do worse. Think widely about the alternative. For a cheap airline it can be a bus; for Zoom, a flight.[^9]
- **Value** gives the ceiling: what the customer gains or saves, in rupees, against their next best option. Price hours saved.[^10][^9]

::: say
"Cost tells me where I stop losing money, competitors tell me where the crowd is, and value tells me the most anyone would pay."
:::

In a classic Kindle Fire HD case, a teardown (taking the device apart to cost its parts) puts unit cost at $174, and the nearest rival tablet sells at $199. The case recommends pricing at the floor, because the device exists to sell books and films.[^1][^11] Add two points: parts are not design, marketing or support, so the true floor is higher; and the choice depends on a goal of platform share, so say it.

### 4. Segment before you settle

Willingness to pay (WTP) is spread across customers, so one price undercharges some and loses others. Cinemas discount matinees and students for this reason. Good, better and best tiers let customers sort themselves, and a middle option can make the top one look reasonable.[^12][^13] Madhavan Ramanujam suggests arriving with options, because the talk then moves from price to value.[^14]

::: say
"I wouldn't charge everyone the same. Who gets the most value here, and who is most price-sensitive?"
:::

### 5. Choose the model, then the number

How you charge often matters more than how much, because it decides who can afford to start and how revenue grows with use.[^15][^16][^17] Decide in two steps: first who pays, then the structure (flat, tiered, by usage, by locked features, or a mix). That order is from [Exponent's PM course](https://www.aced.io/courses/pm). <span class="badge unconfirmed">Unconfirmed</span>

| Model | Fits when | Watch out for |
|---|---|---|
| Freemium (free base, paid extras) | A free user costs little and the free version spreads itself | A free tier so generous that nobody upgrades |
| Advertising | Large, frequent audience that will not pay | Ads that hurt use; thin revenue per user |
| Subscription | Value arrives continuously | Churn (people cancelling); annual lump sums where cash is tight |
| Bundling | Several products with different fans | People feel they pay for things they do not use |
| In-app purchase | Casual, high-reach games and creator tools | Resentment at paying to win; rules on children's spending |
| Take rate or commission (a cut of each transaction) | You sit between two sides of a payment or order | Both sides deal directly to avoid you |
| Razor and blade | A cheap device leads to repeat purchases | A subsidy with no repeat buying is a loss |
| Per seat (per user, in business software) | Each user gets similar value | Discourages adding colleagues |
| Usage or outcome | Value follows consumption or a measurable result | Bills are hard to predict |

IIMB One Stop ConceptBook, p.81; IIMA ProdMan PrepBook 2025-26, p.213-214; XLRI Prometheus PM Casebook 2025, p.65-70; IIMA Consult Club Casebook 2026-27, "Travel & tourism industry (2/2)" panorama; [Lenny's Podcast, Madhavan Ramanujam, 00:39:20](https://www.youtube.com/watch?v=NR85H55eYkM&t=2360s)

Patrick Campbell, founder of ProfitWell, calls the value metric (the thing you charge per) the strongest pricing lever, since a good one lets big customers pay more and small ones less.[^17] If you serve two or more segments, name the unit and why it tracks value.

::: say
"I'd charge per consultation, because that is what the clinic values and it grows as they do."
:::

### 6. Check the maths

Elasticity is how far volume moves when price moves: percentage change in quantity divided by percentage change in price. A cinema cuts tickets by 10% and sells 25% more seats, so elasticity is 2.5, demand is "elastic" and revenue rises (0.9 × 1.25 = 1.125). If it sells only 5% more, elasticity is 0.5, "inelastic", and revenue falls (0.9 × 1.05 = 0.945). Necessities and habits tend to be inelastic.[^2] <span class="badge synthesis">Guide's synthesis</span>

Revenue is not profit, so work out the volume that keeps profit level. With ΔP as the price change and m as the margin per unit:

- After a **cut**, volume must rise by at least ΔP ÷ (m − ΔP).
- After a **rise**, you can lose up to ΔP ÷ (m + ΔP) of volume.

At a price of ₹100 and a cost of ₹60, margin is ₹40. A ₹10 cut needs 10 ÷ 30, or 33% more units. A ₹10 rise survives a loss of 10 ÷ 50, or 20% of units. Thin margins make cuts expensive. <span class="badge synthesis">Guide's synthesis</span>

::: say
"For this cut to pay, volume has to rise by a third. Do we believe demand is that elastic?"
:::

### 7. Test, then commit

The surest way to learn a price is to try several, and Amazon varies prices over time for this reason. Where you cannot experiment, survey, but people promise more than they pay, so discount the results.[^1] Test on new customers or a few cities, because people in one pool compare notes. Judge on profit per visitor, since a lower price nearly always converts better. Watch guardrails (numbers that must not get worse) such as churn, refunds and support tickets, and decide in advance whether current customers keep their old price. Test rises too: Ramanujam says the reluctance is often more emotional than logical.[^18] <span class="badge synthesis">Guide's synthesis</span>

Then stress-test your number: does it take sales from another plan, what does it signal about the product, and is it a launch price or the lasting one? (From Exponent's course.) <span class="badge unconfirmed">Unconfirmed</span> When you say the number, say what it buys in everyday terms. Ramanujam's example is a $30 a month email app framed as a dollar a day for time saved each week.[^19]

::: say
"I'd launch at this price, test one step higher in two cities, and change course if profit per visitor falls."
:::

**When not to use the seven moves.** A one-off, high-stakes deal such as a vendor negotiation turns on each side's alternatives and the other side's cost; see the GPU (graphics chip) vendor case in IIMA.[^20] If the interviewer hands you a price and asks whether it is right, keep the anchors brief and spend your time on break-even.

## Worked answer

The prompt is the one you tried. It borrows its method from an Amazon Prime case[^1][^21] and uses invented India numbers. Written with AI and not yet reviewed.

::: example title="Worked answer: Cut a membership from ₹299 to ₹249"
**Goal.** "Is the aim share or profit? And is the membership mostly free delivery, or also discounts?" The interviewer says: grow paid members without losing money; free delivery and some discounts.

**Stage and anchors.** "I'll assume customers have seen other delivery memberships, so they have a reference price; I'd look those up. The price on the table is already set, so I'll go light on anchors. One check on value, though. If delivery costs ₹30 and someone orders three or four times a month, free delivery alone is worth ₹90 to ₹120. The discounts have to carry the rest of the fee, and I'd want to know what they cost us."

**Segments and model.** "Members today are probably heavy users, who gain most from free delivery. Whether a cut brings in more like them or lighter ones is what I know least. I'll keep the monthly subscription and treat current and new members separately."

::: why
A price cut hurts the existing base before it helps. Agreeing that split before computing is the habit to copy.
:::

**Maths, with assumptions said aloud.**
- 20 lakh members today. Each pays ₹50 a month less: ₹50 × 12 × 20 lakh = ₹120 crore a year lost.
- A new member pays ₹249 × 12, about ₹3,000 a year.
- They stop paying delivery fees they paid before: ₹30 × 3 orders × 12, about ₹1,100.
- They order once more a month at ₹450, with about 10% contribution (what is left after the costs of that order): about ₹500 a year.
- Net gain per new member: about ₹2,400.

"The cut is ₹600 a year per head, so I need ₹600 ÷ ₹2,400 = 25% more members, or 5 lakh, to stand still. The price falls about 17%, so elasticity has to be about 1.5."

::: why
Price cut per head divided by gain per new head is all you need. The Prime case checks the same way: a $10 cut over a $60 gain needs 17% growth, and the case assumed 20%.
:::

**The interviewer pushes.** "You gave every new member one extra order a month. People who join only for the lower price are your lighter users. Will they?"

**The correction.** "Probably not, and that moves two lines. Say they order half as much, before and after: the extra order is worth about ₹250, not ₹500, which alone takes the bar to 600 ÷ 2,150, or 28%. But they also paid fewer delivery fees before, 1.5 orders a month instead of 3, about ₹550 a year. The gain is then 3,000 minus 550 plus 250, about ₹2,700, and the bar is about 22%. So it depends on who joins, between 22% and 28%. With 20% more members I lose money either way; at 30% I make money either way. I've left discount costs out, which push the bar up, so I'd plan on 28%."

::: why
One point from the interviewer changes two inputs, and they pull opposite ways. Move only the one named and you get the answer wrong.
:::

**Test and commit.** "I recommend keeping ₹299 for now and testing ₹249 for everyone in one city against a comparable city at ₹299, for six weeks, as a limited offer. A 28% rise in a year, spread evenly (my assumption), is about 3% in six weeks. So I'd cut only if member numbers grow at least 3 points more than in the control city, and as many new members renew in month two as there. I'd also track their orders before and after joining. The risk is deal-seekers who join and leave, so I'd watch churn. I'd rule out ₹249 for new members only, since people compare notes. I'd also rule out a ₹2,999 annual plan, which hands current members the same cut by another route. If the test fails, I'd try a cheaper tier limited to students and Tier 2 cities."
:::

Go back to your page. The deciding number was the rise in members needed, 22% to 28% here, set against what a 17% price cut can deliver.

## Weak vs strong

| Weak | Strong |
|---|---|
| Names a price in the first sentence | Asks the goal, then builds a range |
| Cost plus margin only, or copies a rival | Floor, reference and ceiling |
| One price for everyone | Says who gets which tier |
| "Revenue will go up" | Break-even volume and an elasticity check |
| "It depends" | A number, and what would change it |
| Treats a survey as proof | Treats it as a hint and runs a live test |

## Mistakes to avoid

::: trap
**Naming a price before the goal.** Share and profit point to different prices. **Fix:** ask in your first half minute and repeat the goal when you commit.
:::

::: trap
**Using one anchor.** Cost alone ignores the customer, and copying rivals invites price wars.[^3][^9] **Fix:** give a range from at least two.
:::

::: trap
**Forgetting current customers.** A cut applies to everyone, while new volume arrives a little at a time. **Fix:** separate current from new, and subtract any fees new customers stop paying.
:::

::: trap
**Treating revenue as profit.** Revenue can recover while profit does not. **Fix:** run break-even on margin per unit.
:::

::: trap
**Not committing.** Stopping at "it depends" reads as weak. **Fix:** pick a point and name what would move it.
:::

## When the question changes

- **"How would you increase revenue?"** Candidates report this as a standard cousin of pricing. Break revenue into drivers, find the weakest and name the lever that moves it.[^4]

```diagram
type: tree
title: What drives revenue in a consumer app
tree: |
  Revenue
    Customers
      Win more (reach, referral)
      Lose fewer (retention)
    Share who pay
      Free to paid
      Trial to paid
    Revenue per paying customer
      Price and plan mix
      Orders or usage
      Add-ons and bundles
    Other income
      Ads and sponsorship
```

- **A rival cuts price by 20%.** Ask how much your customers overlap and whether the ones at risk are valuable. Compare what you would lose with what matching costs, and consider a narrow reply, such as a lower tier or bundle.
- **Business software.** If the product assists a person and its effect is hard to prove, charge per seat. If it consumes resources or works alone, charge by usage. If it works alone and you can prove the result, charge on outcomes and take more of the value.[^22][^13] ISB's Software Product Management course gives the example of a software firm moving from a fixed licence toward commission tied to results, tested in cycles. Before paying for advertising, know roughly what a customer earns you over time (lifetime value), or be able to afford losing the money.[^23]
- **Marketplaces and payments.** You set a take rate on one or both sides, low enough that neither goes around you. On UPI (India's instant bank-to-bank payment system) apps cannot charge users, so they earn from merchant tools, ads and financial products; merchant fees are still debated.[^24] <span class="badge unconfirmed">Unconfirmed</span>
- **Hardware.** Sell the device near cost and earn on content or refills, if buyers stay.[^1][^25]
- **AI features.** Each use has a real cost, so a flat price can lose money on heavy users. Decide how you will charge from the start, because a low first price teaches people to expect more for less.[^26] Set the free limit high enough to get something useful, in a unit people understand, such as sessions. Tokens, the chunks of text a model is billed by, mean little to them. <span class="badge unconfirmed">Unconfirmed</span>
- **Health and smaller cities (Tier 2 and 3).** Customers may prefer small amounts, so price per day, week or consultation. Recurring auto-debit can be less comfortable than a prepaid recharge, and annual plans need a lump sum. Telecom bundles often help, and the IIMA casebook cites a ₹149 mobile plan as a Netflix India move. In health, price against what the family pays today and check who pays: patient, employer, insurer or government scheme. An IIMB digital autism therapy case uses ₹3 lakh a year of in-person therapy as the ceiling, then affordability cuts the market from about 5 million children to about 2 million.[^27][^28] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

## Practise

**Time box.** Two minutes aloud for the short form and six to eight for a full answer that ends in a commitment. Separately, get a price-cut break-even done in under three minutes.

**Score yourself.** Score each row from 1 to 5. Any row at 2 is your next drill.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Goal | Names a price at once. | "Is this for share or profit? That changes the number." |
| Anchors and segments | One rival's price, for everyone. | A floor, a reference and a ceiling, and who gets which tier. |
| Maths | "More volume will make up for it." | "This cut needs up to 28% more members to earn the same." |
| Commit and test | A wide range. | One number, one experiment, one risk and a rule for reversing. |

**Prompts, easy to hard.**
1. **Suggest ten ways to make money from a private park, and pick two.** Trains widening before choosing. (ISB BTC Handbook 2024, p.85)
2. **Price the Kindle Fire HD, given its teardown cost and a rival tablet's price.** Trains a tight range. (Decode and Conquer, Lewis C. Lin, ch.9; IIMC PM Casebook 2023-24, p.87)
3. **Set a price for a JioSaavn family plan.** Trains pricing a bundle for a household. (IIMB Sigma PM Casebook 2025-26, p.62)
4. **Amazon wants to cut the Prime fee from $79.99 to $69.99. Build the financials.** Trains break-even. (Decode and Conquer, Lewis C. Lin, ch.9)
5. **Price Amazon Prime in India from the value of each benefit.** Trains the value ceiling. (IIMB Sigma PM Casebook 2025-26, p.64)
6. **Netflix India is weighing paid sharing and a tier with ads. What do you advise?** Trains spotting sales taken from your own plans. (IIMA ProdMan PrepBook 2025-26, p.282-283)
7. **Price UberXL with a per-kilometre rate and a minimum fare.** Trains unit arithmetic. (IIMC PM Casebook 2023-24, p.89)
8. **Price a digital autism therapy product and say who pays.** Trains affordability. (IIMB ICON Consulting Casebook 2026-27, p.197)
9. **You're a PM for Spotify. How would you increase revenue 5x in the next five years?** Trains revenue drivers. ([Aced question](https://www.aced.io/questions/3851))

## Check yourself

::: recall
Q: What are the three anchors, and which gives the floor and which the ceiling?
A: Cost gives the floor, competitors give a reference and customer value gives the ceiling.
Q: Why ask about the goal before naming a price?
A: A share goal pushes the price down and a profit goal pushes it up, so the same product has different right prices.
Q: Price ₹200, unit cost ₹120, and you cut by ₹20. What volume rise keeps profit level?
A: Margin is ₹80, so 20 ÷ 60, or 33%.
Q: A 10% cut raises volume by 4%. What happens to revenue?
A: Elasticity is 0.4, so demand is inelastic and revenue falls (0.9 × 1.04 = 0.936).
Q: What makes the required rise in members go up?
A: A bigger cut, or less gain per new member: fewer extra orders or more delivery fees given up.
Q: When do you test a price instead of surveying?
A: Whenever you can, because people say they will pay more than they do.[^1]
:::

## Go deeper

- Decode and Conquer, Lewis C. Lin, ch.9: two full pricing answers with break-even, to hear the maths said aloud.
- IIMA ProdMan PrepBook 2025-26, p.211: the book's introduction to pricing, on the anchors.
- [Lenny's Podcast, Madhavan Ramanujam](https://www.youtube.com/watch?v=NR85H55eYkM&t=1691s), from 00:28:11: why to settle how you charge early, and what AI changes.
- [Rapido's flat fee](#rapido-bike-taxi-flat-fee): a full pricing case.
- [Pricing strategies](#r3-strategy-growth-and-pricing-frameworks~pricing-strategies) and [Price change impact](#r3-strategy-growth-and-pricing-frameworks~price-change-impact): the cards behind moves 3 and 6.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMB Sigma PM Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMC PM Casebook 2023-24
- IIMB One Stop ConceptBook
- IIMA Consult Club Casebook 2026-27
- IIMB ICON Consulting Casebook 2026-27
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 0 web sources, 6 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 5 items in this module
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: Decode and Conquer, Lewis C. Lin, ch.9
[^2]: IIMB Sigma PM Casebook 2025-26, p.61
[^3]: IIMA ProdMan PrepBook 2025-26, p.211
[^4]: ISB BTC Handbook 2024, p.28
[^5]: IIMA ProdMan PrepBook 2025-26, p.212
[^6]: IIMA ProdMan PrepBook 2025-26, p.214
[^7]: XLRI Prometheus PM Casebook 2025, p.66-69
[^8]: XLRI Prometheus PM Casebook 2025, p.65
[^9]: ISB BTC Handbook 2024, p.29
[^10]: IIMA ProdMan PrepBook 2025-26, p.211-212
[^11]: IIMC PM Casebook 2023-24, p.87-88
[^12]: XLRI Prometheus PM Casebook 2025, p.68
[^13]: IIMA ProdMan PrepBook 2025-26, p.213
[^14]: [Lenny's Podcast, Madhavan Ramanujam, 00:21:39](https://www.youtube.com/watch?v=NR85H55eYkM&t=1299s)
[^15]: IIMB One Stop ConceptBook, p.81
[^16]: IIMA ProdMan PrepBook 2025-26, p.212-214
[^17]: [Lenny's Podcast, Patrick Campbell, 00:20:47](https://www.youtube.com/watch?v=FjLSCrSg5QY&t=1247s)
[^18]: [Lenny's Podcast, Madhavan Ramanujam, 00:55:58](https://www.youtube.com/watch?v=NR85H55eYkM&t=3358s)
[^19]: [Lenny's Podcast, Madhavan Ramanujam, 00:13:15](https://www.youtube.com/watch?v=NR85H55eYkM&t=795s)
[^20]: IIMA ProdMan PrepBook 2025-26, p.284
[^21]: IIMA ProdMan PrepBook 2025-26, p.280
[^22]: [Lenny's Podcast, Madhavan Ramanujam, 00:39:20](https://www.youtube.com/watch?v=NR85H55eYkM&t=2360s)
[^23]: ISB Software Product Management course, session 9
[^24]: IIMA Consult Club Casebook 2026-27, "Payments industry (1/2)"
[^25]: XLRI Prometheus PM Casebook 2025, p.69
[^26]: [Lenny's Podcast, Madhavan Ramanujam, 00:28:11](https://www.youtube.com/watch?v=NR85H55eYkM&t=1691s)
[^27]: IIMA ProdMan PrepBook 2025-26, p.282
[^28]: IIMB ICON Consulting Casebook 2026-27, p.197
