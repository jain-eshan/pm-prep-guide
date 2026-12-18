---
id: b12-estimation
title: Estimation and guesstimates
section: learn
order: 14
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Size almost anything aloud, with a tree the interviewer has agreed to, easy Indian numbers, groups that behave differently and a sanity check at the end.
prereqs: [a2-toolkit]
group: question-types
question_type: estimation
related: [a2-toolkit, b11-pricing, b13-tech, r4-metrics-and-formulas, r7-interview-answer-structures]
tags: [estimation, guesstimate, top-down, bottom-up, india-numbers, sanity-check]
---

# Estimation and guesstimates

"How many Uber rides happen in Hyderabad on an ordinary day?" Nobody in the room knows, and you're not expected to either. You're expected to break the question into a few numbers you can guess, multiply them aloud and check whether the result makes sense. If mental maths in front of someone is what worries you, there's a set of round Indian numbers further down that makes it easier. Allow about 20 minutes, and come back for the practice prompts during the week.

::: try
**Test yourself first.** How many Uber rides happen in Hyderabad on an ordinary day? Cars only, both ends inside the city. Take 60 seconds with no calculator. Write down your tree of numbers (more than the total), the two you trust least, and one way to check the total.

The worked answer below uses this question.
:::

## What the interviewer is testing

An estimation question, often called a guesstimate, tests whether you can turn a vague question into a small tree of numbers you can guess, multiply them without losing your place, and notice when the result is silly. Almost any reasonable number is accepted, as long as it comes with some structure, stated assumptions and a check. Product managers do this for real when they size a market, plan servers or judge whether a feature is worth building.[^1][^2] The interviewer also wants to see how you behave when you're told you're wrong.[^1][^3]

What gets scored:
- **Scope.** You pin down what is counted before you touch a number.
- **Structure.** Your tree is logical, and each end of it is something you can guess.
- **Numbers.** You use round figures, split people where they behave differently, and say each assumption.
- **A check.** You test the answer and give a range.
- **What you do when challenged.** You can change one input and show how the total moves.

[Exponent's PM course](https://www.aced.io/courses/pm) reports that big global companies have largely dropped these questions, while campus reports in this guide still include them (Amazon, Microsoft, Uber). I'd check whether the companies you're interviewing with ask them before you spend a week on it.

## The approach

```diagram
type: flow
title: Estimation in six moves
steps:
  - Clarify | What counts, which unit, period and place
  - Pick the shape | From the whole, from one unit, or from capacity
  - Draw the tree | Three to five branches, then get a nod
  - Fill in the numbers | Round figures, groups, reasons
  - Compute aloud | A unit on every line
  - Check | A second route, the weakest input, a range
```

### 1. Clarify

Pin down what is being counted, over what period, and where. "Uber rides" can mean cars only or also autos and bikes, and "per day" can mean an average day or the busiest one. Most silly answers come from answering a slightly different question.[^4][^5]

::: say
"Do you want rides on an average day, cars only, inside city limits?"
:::

### 2. Pick the shape and say it

Choose the route where you trust your guesses most.[^1][^4][^6]

| Shape | How it works | Use it when | Where it goes wrong |
|---|---|---|---|
| Top-down | Start from a whole population and filter it | You know the splits (households, devices, users) | Each filter looks fine and the total is still far too big |
| Bottom-up | Take one unit (a shop, a rider, a toll plaza) and multiply by the number of units | You know how one unit behaves but not the market | The unit is not typical, or the count is a guess |
| Supply-limited | Ask what the scarce thing (lifts, lanes, drivers) can physically handle | Capacity caps the answer | Demand may never reach capacity |

::: say
"I'll start from people and filter down to riders, then multiply by how often each rides, because I can guess that better than the size of the market."
:::

### 3. Draw the tree and get a nod

Write three to five branches that multiply to the answer, each ending in a number you can guess, with no gaps or overlap. Then ask whether the structure works before you compute anything. If the tree is wrong you'll waste the whole five minutes, and the interviewer can usually fix it in ten seconds.[^4][^5]

::: say
"Rides equal riders times rides each, with riders split into heavy, regular and occasional. Does that work?"
:::

### 4. Fill in the numbers, group by group

Round as much as you can. 17 becomes 20, and it helps to round one number up and the next down so the errors cancel. Then split people into segments (groups that behave differently), because an average hides them. If 10 people ride 20 times a month and 90 ride 0.5 times, the average is 2.45, though nine in ten ride far less than that. Ask how often each person buys or uses the thing too, since frequency drives the size of a category.[^7]

::: say
"Most adults rarely take a cab, so I'll split riders into heavy, regular and occasional."
:::

You can start from these rounded figures. The books disagree on some of them, so pick one, call it an assumption and move on. The year is 2026 unless stated.

| Quantity | Use this | Where it comes from |
|---|---|---|
| Population | 140 crore | 1.4 bn[^8]; 1,450 M datasheet[^9]; 1,412 M in 2021[^10] |
| Households | 35 crore, 4 per household (urban 3.7, rural 4.4) |[^11]; an IIMB ICON casebook uses about 30 crore[^6] |
| Urban share | 35% urban, 65% rural | 35/65[^12]; 37/63[^9]; 40/60[^8] |
| Age | Under 15: 25%; 15 to 24: 18%; 25 to 44: 30%; 45 to 59: 17%; 60+: 10%. Adults (15+) about 75% |[^13]; an FMS casebook has 26% under 15[^12] |
| Income | Top two tiers (upper-middle and above) about 20% of people | 15% + 5%[^8]; same 20%[^13]; the FMS casebook gives 12%[^12] |
| Metros (crore) | Delhi 3.5, Mumbai 2.2, Kolkata 1.6, Bengaluru 1.4, Chennai 1.2, Hyderabad 1.1 |[^14]; Hyderabad is 0.9% of India (1.26 crore) in[^8] |
| Phones and net | Mobile ~80% of people, smartphone ~50%, internet ~55%, social media ~35%, TV in ~70% of households, laptop ~15% |[^13]; smartphone is 70% in[^15] |
| Vehicles | Two-wheelers in ~50% of households (~17 crore), cars in ~8% (~3 crore) |[^14]; the IIMB concept book (2021) says 15 crore two-wheelers and 20 crore cars[^10]; 20 crore cars would be over half of all households, so treat it with suspicion |
| Replacement cycle | Smartphone 3 yrs, laptop 5, TV 8, car 8 to 10, fridge 10 |[^13] |

### 5. Compute aloud, with units

If you do the arithmetic silently, the interviewer can't catch a slip. Say it aloud, with the units. Work in lakh and crore, and keep the digits apart from the zeros.

- 1 lakh is 10^5 and 1 crore is 10^7. 1 million is 10 lakh and 1 billion is 100 crore, so 1.4 billion is 140 crore.
- Multiply digits, then count zeros. 4 lakh x 3 crore is 12, and lakh times crore is a lakh crore, so 12 lakh crore.
- For 8% of 70 lakh, take 8 x 7 lakh and divide by 10, which gives 5.6 lakh.
- A day has 86,400 seconds. Call it 1 lakh and accept that you are 16% high.
- Use 30 days a month and 365 a year.

::: say
"5.6 lakh riders times 3.8 rides a month is about 21 lakh rides a month."
:::

### 6. Check and give a range

Test the answer against a known figure, a second route or a per-person sense check. Name your weakest input and say whether it's likely too high or too low.[^4][^1] Then name the assumption that will drift over time. Annie Duke tells of a game founder whose estimate of 31 weeks to break even was far too kind, because the cost of winning users rose as the market filled.[^16] Itamar Gilad places this kind of rough sum among the early, cheap checks on an idea, so say what data you'd replace it with.[^17]

::: say
"That is about one ride per 360 residents a day, which feels low but possible. My weakest input is the rider share, so I'd quote 20,000 to 40,000."
:::

**When not to use this.** If the number is a fact you could look up in ten seconds, say what you think it is and move on. If the question is really about entering a market or making a profit, the estimate is only one step in a bigger answer.

## Worked answer

The prompt is the one you tried, a version a candidate reported.[^5] The figures are assumptions.

```diagram
type: tree
title: Uber rides per day in Hyderabad (final version)
tree: |
  Uber rides a day, about 28,000
    Adults in the city: 70 lakh (1 crore people)
      Can afford regular app cabs: 20% (top two income tiers)
        Use an app cab each month: 40%, so 5.6 lakh users
          Heavy 10%: 20 rides a month
          Regular 30%: 4 rides a month
          Occasional 60%: 1 ride a month
    All app cabs: 21 lakh rides a month, 71,000 a day
    Uber share: 40%
    Check: 28,000 rides / 8 trips = 3,500 active cars
```

::: example title="Worked answer: Uber rides a day in Hyderabad"
**Clarify.** "Rides on an average day, cars only, both ends inside the city, Uber and no other app?" The interviewer says yes.

::: why
Each question takes a branch off the tree: autos and bikes, airport trips, rival apps.
:::

**Shape and tree.** "I'll start from the city's adults, filter to people who use app cabs, multiply by rides each, then take Uber's share. Is that fine?" The interviewer says to go ahead.

**First pass.** "Hyderabad is about 1 crore people; the books say 1.1 to 1.26 crore, and I'll round down. Adults are about 70 lakh. Say 15% use app cabs, so about 10 lakh riders. At a flat 3 rides a month that is 30 lakh rides a month, a little over 1 lakh a day. If Uber has half, roughly 50,000 a day. Before I split riders by how often they ride, does that rider share sound right?"

**The interviewer pushes.** "15% of all adults on app cabs every month sounds high."

**The correction.** "Fair, that was one blunt percentage. Regular cab use needs a certain income, so I'll filter in two steps: the top 20% of adults by income, and 40% of those use an app cab in a month. That is 8% of adults, 5.6 lakh riders. Now the mix: 10% heavy at 20 rides a month, 30% regular at 4 and 60% occasional at 1. That averages 3.8, so 5.6 lakh x 3.8 is about 21 lakh rides a month, or 71,000 a day across apps. I also gave Uber half too quickly. With Rapido, Ola and others, I'd call it 40%, which is about 28,000 rides a day."

::: why
The filter changes, so the total is rebuilt. Riders nearly halve, rides per rider rise a little and Uber's share falls, which takes 50,000 down to 28,000. The rider filter matters most.
:::

**Check.** "28,000 is one ride per 360 residents a day. If a car does about 8 trips a day, that needs about 3,500 active Uber cars, plausible for a city of a crore. My weakest inputs are the rider filter and Uber's share, and I rounded the city and adult figures down, so I may be low. I'd say 20,000 to 40,000. Does 3,500 cars sound right to you? With real data, I'd replace the rider filter first, and I'd watch Uber's share, which can shift as rivals push."
:::

## Weak vs strong

| Weak | Strong |
|---|---|
| Starts calculating at once | Clarifies, names the shape and gets a nod on the tree |
| One average user for everyone | Segments where behaviour differs |
| 1.37 crore x 62% | Round numbers |
| Assumptions kept in the head | Every input said with a reason |
| Stops at the total | A second check, the weakest input, a range |
| Defends the number when challenged | Changes one input and shows the effect |

## Mistakes to avoid

::: trap
**Computing before agreeing the tree.** A tidy total from the wrong structure scores nothing. **Fix:** draw the branches, then ask if the structure works.[^4]
:::

::: trap
**Using an average user.** Most people never use the product, and an average hides that. **Fix:** add a "who uses it at all" filter, then split by how often.
:::

::: trap
**Mixing units.** A casebook answer on Uber drivers in Bangalore divides a whole day's rides by two rides an hour, as if each driver worked one hour a day. At about eight trips a day, its 1.7 lakh drivers falls to roughly 43,000.[^18] **Fix:** write the unit on every line and match the divisor to the period.
:::

::: trap
**Stacking filters that each look fine.** Seven filters of 70% leave you with only 8%. **Fix:** after the last one, turn the total into a per-person figure and ask if you believe it.
:::

::: trap
**Noticing a failed check and moving on.** A published answer on lifts reaches about 70, then cites a real 83-floor tower with 46, and never reconciles them.[^1] **Fix:** when a check is off by more than about twice, say so and find the input to blame.
:::

## When the question changes

The inputs in these examples are assumptions, so correct them if you know better.

- **Capacity questions.** For lifts in a 50-storey office, take 50 floors of 100 people, with 12% arriving in the worst 5 minutes: 600 people, or 120 a minute. A lift carrying 15 on a 4-minute round trip moves about 4 a minute, so you need 30, in practice three banks of ten.[^1]
- **Revenue.** For a toll plaza between Delhi and Chandigarh, 8 lanes x 360 vehicles an hour x 24 hours at 40% busy is about 28,000 vehicles a day. At an average toll of ₹160 that is ₹45 lakh a day, about ₹165 crore a year. Check it: India's FY26 toll of US$8.7 bn is roughly ₹74,000 crore, or about ₹130 crore for each of an assumed 560 plazas. So ₹165 crore for a busy plaza fits. A casebook's own all-India build gives ₹30,000 crore, under half of ₹74,000 crore, so say which you trust and why.[^19][^20]
- **Cost.** For what a Swiggy delivery partner needs per delivery to break even: ₹5,000 a month of fixed cost over 650 deliveries is ₹7.7, and petrol and upkeep add ₹21, so about ₹29. Count the rider's time at ₹100 an hour and about three deliveries an hour, and it is about ₹60. Say both and ask which is meant.[^21]
- **Things people own.** For iPhones in Chennai, take 90 lakh adults by income: 35% of the top fifth, 5% of the next 30% and 0.5% of the rest (mostly refurbished), about 8 lakh. A candidate was praised for counting refurbished phones.[^22] If you're asked for yearly sales, divide the number in use by the replacement cycle. One casebook puts two-wheelers sold in India at about 24 million a year from renewal plus new demand.[^13][^6]
- **A place you don't know.** For healthcare providers in Louisiana, borrow a ratio you do know: 13.6 clinicians per 1,000 people across 4.6 million is about 63,000, and one facility per 3,000 people is about 1,500. Ask whether "provider" means people or buildings.[^23]
- **Product usage and servers.** Go from population to internet users to app users to activity, and size servers for the peak, which can be several times the average. Think about scale when you judge a change, too. A 2 to 3 percent shift on 10 million users is 200,000 to 300,000 people, while on 5,000 users it is noise.[^7]
- **Health and smaller cities (Tier 2 and 3).** Use ratios such as staff per 1,000 people or beds per lakh. National urban averages overstate small towns, and internet and smartphone use drop outside big cities, so cut harder at each filter.

## Practise

**Time box.** Take five minutes aloud to clarify, name the shape, draw the tree, get a nod, compute and check. Then spend one minute changing an input and saying how the total moves.

**Score yourself.** Score each row from 1 to 5. If a row is at 2, practise that next.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Clarify | Starts multiplying. | "Cars only, both ends inside the city, an ordinary day?" |
| Tree | A long chain of guesses. | Three to five branches, agreed before any arithmetic. |
| Numbers | One average person and 1.37 crore households. | Round figures, split by behaviour, each said aloud. |
| Check | Stops at the total. | A second check, the least trusted input and a range. |

**Prompts, easy to hard.**
1. **How many cups of tea are drunk each day at FMS Delhi, a business school?** Trains a small, closed group. (FMS Consulting Club Casebook 2026-27, p.42)
2. **How much pizza does India eat in a year?** Trains filtering with a frequency. (IIMB ICON Consulting Casebook 2026-27, p.285)
3. **Estimate McDonald's revenue.** Trains bottom-up from one outlet. (Decode and Conquer, Lewis C. Lin, ch.8)
4. **How many ATMs are there in India?** Trains top-down. (XLRI Prometheus PM Casebook 2025, p.59)
5. **How many households in India own a pet?** Trains defining what counts. (ISB BTC Handbook 2024, p.76)
6. **How many orders does Swiggy get in a day?** Trains frequency by segment. (IIMB Sigma PM Casebook 2025-26, p.102)
7. **How many bike taxis does a city need?** Trains the supply-limited shape. (IIMB Sigma PM Casebook 2025-26, p.97)
8. **What does YouTube earn in a day?** Trains users, watch time and ads together. (IIMA ProdMan PrepBook 2025-26, p.220)
9. **How many Uber drivers are there in Bangalore?** Trains matching units to the period. (IIMB Sigma PM Casebook 2025-26, p.99)
10. **How much toll is collected across India in a year? Check it against FASTag (electronic toll tag) totals.** Trains a second route. (IIMA Consult Club Casebook 2026-27, p.387)

## Check yourself

::: recall
Q: When do you choose bottom-up over top-down?
A: When you know one unit's behaviour better than the size of the market, such as a store or a rider.
Q: Why get a nod on the tree before computing?
A: If the structure is wrong the arithmetic is worthless, and it's cheap to fix early.[^4]
Q: Convert 1.4 billion to crore, and 25 crore to millions.
A: 140 crore and 250 million.
Q: 3 lakh rides a day at ₹200 each. What is the daily revenue?
A: ₹6 crore.
Q: Why split users into segments?
A: A few heavy users pull the average up, so one "typical" figure describes nobody.
Q: Your Chennai estimate says 2 crore iPhones. What now?
A: Chennai has about 1.2 crore people, so find the input that is too large and rerun.
Q: The interviewer says your answer is ten times too high. What do you do?
A: Ask which part looks off, walk down to the weakest input, change it with a reason and say how far the total moves.
:::

## Go deeper

- Decode and Conquer, Lewis C. Lin, ch.8: top-down and bottom-up with five annotated answers, to hear the narration.
- IIMA ProdMan PrepBook 2025-26, p.186-188: seven tips and a reference data page to set against the figures above.
- IIMA ProdMan PrepBook 2025-26, p.219-221: three worked guesstimates with answers.
- IIMB Sigma PM Casebook 2025-26, p.119: digital benchmarks on one page.
- XLRI Prometheus PM Casebook 2025, p.56-60: worked sizing answers that use round numbers.
- [Lenny's Podcast, Annie Duke](https://www.youtube.com/watch?v=svQMODvIGAE&t=4618s), from 01:16:58: how an assumption drifts and changes the decision.
- [Estimation toolkit](#r4-metrics-and-formulas~estimation-toolkit) and [Estimation answer](#r7-interview-answer-structures~estimation-answer): this page as cards.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMA ProdMan PrepBook 2025-26
- IIMB ICON Consulting Casebook 2026-27
- IIMA Consult Club Casebook 2026-27
- IIMB One Stop ConceptBook
- FMS Consulting Club Casebook 2026-27
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 0 web sources, 2 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: Decode and Conquer, Lewis C. Lin, ch.8
[^2]: IIMA ProdMan PrepBook 2025-26, p.186
[^3]: IIMA ProdMan PrepBook 2025-26, p.186-187
[^4]: IIMA ProdMan PrepBook 2025-26, p.187
[^5]: ISB BTC Handbook 2024, p.97
[^6]: IIMB ICON Consulting Casebook 2026-27, p.288
[^7]: ISB Software Product Management course, session 7
[^8]: IIMA ProdMan PrepBook 2025-26, p.188
[^9]: IIMA Consult Club Casebook 2026-27, p.480
[^10]: IIMB One Stop ConceptBook, p.45
[^11]: IIMA Consult Club Casebook 2026-27, p.479-480
[^12]: FMS Consulting Club Casebook 2026-27, p.46
[^13]: IIMA Consult Club Casebook 2026-27, p.479
[^14]: IIMA Consult Club Casebook 2026-27, p.481
[^15]: IIMB Sigma PM Casebook 2025-26, p.119
[^16]: [Lenny's Podcast, Annie Duke, 01:16:58](https://www.youtube.com/watch?v=svQMODvIGAE&t=4618s)
[^17]: [Lenny's Podcast, Itamar Gilad, 00:40:04](https://www.youtube.com/watch?v=aJWSn-tz3jQ&t=2404s)
[^18]: IIMB Sigma PM Casebook 2025-26, p.99
[^19]: ISB BTC Handbook 2024, p.87
[^20]: IIMA Consult Club Casebook 2026-27, p.387
[^21]: ISB BTC Handbook 2024, p.65
[^22]: ISB BTC Handbook 2024, p.84
[^23]: ISB BTC Handbook 2024, p.73
