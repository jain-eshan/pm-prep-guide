---
id: b13-tech
title: Technical fluency and system design for PMs
section: learn
order: 15
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Explain how a product works in plain words, sketch a system with its trade-offs and failures, and ask engineers questions that move the work forward.
prereqs: [a2-toolkit]
group: question-types
question_type: technical
related: [a2-toolkit, b8-rca, b14-ai, r6-technical-and-ai-fundamentals, t1-lab-integrations, t5-lab-models]
tags: [apis, databases, caching, queues, microservices, reliability, security, upi, system-design, healthcare]
---

# Technical fluency and system design for PMs

After this page you can take "design this system" or "how does this work", ask the right questions, sketch it in boxes, say what breaks and what you would ask engineers. Reading takes about 20 minutes; the practice prompts at the end fill a week.

::: try
**Test yourself first.** You tap Pay on a UPI app (UPI is India's instant bank-to-bank payment system) to book a doctor's appointment. After 30 seconds the app says "Payment failed", but your bank's SMS says Rs 500 has left your account. You tap Pay again. In 60 seconds, write what could have happened behind the screen, what the app should have shown, and two questions you would ask the engineers.

The worked answer below returns to this moment.
:::

## What the interviewer is testing

A technical round checks that you can describe how a product works with boxes and arrows, name the trade-off behind each choice and predict what breaks under load or failure.[^1][^2] A product manager (PM) decides what the product promises while engineers write the code, and each promise (instant confirmation, no lost money) costs engineering effort. <span class="badge synthesis">Guide's synthesis</span> [Exponent's PM course](https://www.aced.io/courses/pm) reports that many big companies have no separate technical round, and the depth shows up in follow-ups elsewhere. <span class="badge unconfirmed">Unconfirmed</span>

What gets scored:
- **Plain explanation.** You can explain an idea to a non-engineer in two sentences.
- **Scope first.** You ask what it must do and how big it is before drawing.
- **Trade-offs.** You commit to a choice and say what would change it.
- **Failure.** You raise duplicates, outages and spikes before you are asked.
- **Honest depth.** You say what you do not know and what you would ask.

## The approach

Six moves, built from the four steps in the IIMB concept book and the habits in Decode and Conquer.[^3][^1]

```diagram
type: flow
title: A design answer in six moves
steps:
  - Requirements | What it does, how well, how big
  - Rough sums | Requests a second, average and busiest
  - Main flow | Five to seven boxes, when all goes well
  - Data | What is stored, who reads and writes
  - Break it | Timeouts, repeats, outages, spikes
  - Close | Trade-off, metric, question for engineers
```

### 1. Pin the requirements

Ask for three things: what it must do (functional), how well it must do it (non-functional: speed, uptime, correctness, privacy) and how big it is. Write them from the user's journey, one step at a time, and say them back. The same product needs a different design for 1,000 users and for 10 million.[^2][^4]

Uptime is a percentage: 99.9% allows about 8.8 hours of downtime a year, 99.99% about 53 minutes and 99.999% about 5. Each extra 9 in that figure costs far more.[^5]

Security belongs here too: who you are (authentication), what you may do (authorisation), and personal data collected only if needed, encrypted and kept out of logs. An OTP (one-time password) proves you hold a phone, but SMS can be late or fail. India's Digital Personal Data Protection Act, 2023 centres on consent and purpose limits, and its Rules were notified in November 2025 with about 18 months of phasing.[^6][^7] <span class="badge unconfirmed">Unconfirmed</span>

::: say
"What must it do, how many users and requests, and what must never go wrong?"
:::

### 2. Do the rough sums

Daily actions divided by 86,400 seconds gives requests per second, and the peak on a sale or advertising day is often 5 to 10 times the average. This decides whether you need one server or many. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

::: say
"10 million users doing 5 actions a day is about 600 a second on average, and maybe 5,000 at peak."
:::

### 3. Draw the main flow

The happy path is the flow when all works. Keep it to five to seven boxes. Draw the screens' states too: loading, empty, error and pending.[^8] <span class="badge synthesis">Guide's synthesis</span>

```diagram
type: flow
title: What happens when a user taps "Book now"
steps:
  - 'Client | The app or browser on the phone: shows screens, sends the request securely'
  - 'Traffic layer | Images and files come from a nearby copy; a load balancer spreads requests over many servers'
  - 'Front door | Checks who you are, caps how often you can call, passes the request to the right service'
  - 'Service | Business rules: is the slot free, what is the price, create the booking'
  - 'Cache | Fast memory holding hot answers (slot lists, prices) to spare the database'
  - 'Database | The durable source of truth; slower, so touched carefully'
  - 'Queue and workers | Slow jobs run after the reply: SMS, invoice, analytics events'
  - 'Third parties | Payment gateway, SMS provider; they call back when something happens'
```

IIMA ProdMan PrepBook 2025-26, p.122-127; FMS ProdSoc Product Casebook 2025-26, p.28-31

The client is the app or browser, and the server is a computer in a data centre holding the rules and data. Anything on the phone can be tampered with, so price, stock and payment status are decided on the server.[^9][^10] An API (application programming interface) is the waiter between two programs. The common style, REST, uses plain verbs (GET reads, POST creates) and status codes: 200 is fine, 400 means your mistake, 500 means theirs. A webhook reverses direction: the other system calls your address when something happens, so you stop asking every few seconds.[^11][^12]

One codebase (a monolith) is simple; many small services (microservices) can be scaled one by one, but calls between them can fail. Will Larson says Stripe deliberately kept one Ruby codebase so engineers built user features.[^6][^13] <span class="badge synthesis">Guide's synthesis</span>

::: say
"Here is the main flow. Tell me where you want me to go deeper."
:::

### 4. Walk the data

Ask what is stored, who writes it, who reads it and which happens more. A relational (SQL) database stores tables and guarantees a transaction completes in full or not at all, so use it for money, bookings and stock. NoSQL (non-relational) stores have a flexible shape and spread across machines more easily, often with weaker guarantees: sessions, catalogues, feeds. An index lets the database jump to the right rows, like the index of a book, at a small cost to writes.[^14][^15][^1]

A cache keeps a copy of an answer somewhere faster: the phone, server memory, or a CDN (content delivery network, copies of files kept in many cities). The price is staleness. Cache what is read often and rarely changes, such as doctor profiles. Never cache what must be exact when a decision is made, such as a wallet balance or slot availability at payment.[^16][^1]

Name the events you will log ("user tapped Pay, order number, time"), because your metrics are only as good as these.[^17]

::: say
"Doctor profiles can be cached. The slot and the money cannot."
:::

### 5. Break it on purpose

For every arrow ask what happens if it fails, repeats or never returns.[^2]

- **Timeout.** The longest a caller waits. It means "unknown", not "failed".
- **Retry.** Try again after a wait that doubles each time, plus a little randomness so thousands of phones do not retry in the same second.
- **Idempotency.** Doing it twice equals doing it once. A charge is safe to retry only if it carries a unique key the server remembers.
- **Webhooks.** They can arrive twice, late or out of order. Store each event's number, ignore old ones, check the sender's signature and poll (ask again) as a backup.
- **Payment states.** Created, authorised, captured, failed, pending or refunded. "Pending" is the honest answer while the bank has not replied. Never show "failed" while money may still move.
- **Circuit breaker.** After many failures from a partner, stop calling it for a while and fall back, so it does not slow everything.
- **Queue.** Slow jobs such as SMS wait in line for background workers, which absorbs spikes. Jobs can run twice, and failed ones need somewhere to wait.[^6]
- **Rate limit.** A cap on calls per user per minute. The product decision is what that user sees.

<span class="badge synthesis">Guide's synthesis</span>

::: say
"What happens if this call succeeds but the reply never arrives?"
:::

### 6. Close with a call

Name the bottleneck, the trade-off you chose and what would flip it, what changes at twice the scale, what you would measure and what you would ask engineers.[^18] Measure the slow tail: p95 and p99 are the times within which 95 and 99 of 100 requests finish, and an average can look fine while one user in twenty times out. <span class="badge synthesis">Guide's synthesis</span> Say how you would ship it: a feature flag switches it on for a slice of users, a staged rollout widens in steps, and a force update retires a broken app version. <span class="badge synthesis">Guide's synthesis</span> Buy what is not your edge (payments, maps, SMS) and build what sets you apart. <span class="badge synthesis">Guide's synthesis</span>

::: say
"I'd ship it behind a flag, watch p95 payment time, and ask engineers what the gateway does when it is slow."
:::

**When not to run all six.** Asked for an algorithm, think aloud in pseudo code (code-like plain words).[^1] One senior Airtel interviewer wanted strategy and no technicalities.[^19]

## Worked answer

The prompt extends the one you tried, using payment questions candidates reported.[^20] Written with AI and not yet reviewed.

::: example title="Worked answer: Payment flow for a doctor-booking app"
**Interviewer:** You are the PM for a doctor-booking app, think Practo. Patients pick a slot and prepay Rs 500 by UPI. Design the flow and tell me what can go wrong.

**Requirements.** "What is peak volume, and which is worse, a double booking or a double charge?" The interviewer says about 50 bookings a second after a TV advert, and a double charge is worse. "So it must book a slot and take payment, and above all never charge twice."

**Maths.** "50 a second is modest. I'd expect a few app servers behind a load balancer and one relational database to cope, and I'd confirm that with engineers."

**Happy path.** "The app asks our booking service for the slot. The service holds it for 8 minutes in one all-or-nothing database step, so only one patient gets it, then creates a payment order with a unique ID at the payment gateway, the company that moves the money. The patient enters their UPI PIN in their bank app, and the gateway reports by webhook. On success we confirm, and queue the SMS and the doctor's alert. If the call times out, the app says the payment failed and offers a retry."

**Data.** "Slots, orders with their ID and state, and bookings. Slot lists are read far more than written, so they can be cached, but the hold and the payment state come from the database."

::: why
Hold before pay, because slots are contested and payment is slow. A webhook tells the server the outcome even if the app is closed.
:::

**The interviewer pushes.** "You said a timeout shows 'failed' with a retry. The bank has already debited the patient, and they tap Pay again. Now what?"

**The correction.** "That was wrong. A timeout is an unknown. First, a pending state: the app says 'Confirming your payment, please do not pay again', and the slot stays held. Second, one key and one order ID for each booking attempt, so a second tap reuses the order, and any second real payment on a paid order is flagged for automatic refund. Third, we settle the unknown: wait for the webhook, ask the gateway about pending orders at growing gaps, and match its daily settlement file against our bookings. Money without a booking means confirm or refund. A booking without money means release the slot. Failed debits reverse through the banks, and RBI (Reserve Bank of India) turnaround rules require reversal by the next day, with Rs 100 a day of compensation for delay."

::: why
The candidate admits the first design trusted the network, then adds a state, a key and a matching job, each against a named failure.
:::

**Other failures.** "If payment is still pending when the hold ends, I'd extend to a cap, say 15 minutes, then refund and offer the next slot with a small credit. If the gateway is down, we stop offering that method and say why. A slow SMS vendor only delays the queue. In an advert spike, a rate limit stops one client flooding us."

**Close.** "The trade-off is hold length: a longer hold saves more patients and wastes more doctor time, so I'd ask operations and finance for numbers. I'd watch payment success by method and bank, time from pending to final, double-debit complaints per 10,000 bookings and unmatched records. I'd release it behind a flag to a small group first. For engineers: does the gateway honour our key when we create an order, how often does it resend a webhook, and how long does a UPI request stay valid?"
:::

The RBI rule and the design choices are the guide's reading; check current rules before quoting them.[^21] <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>

## Weak vs strong

The same prompt, "design a notifications service":

| Weak | Strong |
|---|---|
| Starts with Kafka (a tool for streaming events) and microservices | Starts with channels, volumes and what must never fail |
| No numbers | Estimates peak requests per second first |
| Only the happy path | Walks timeouts, duplicates, outages and spikes |
| One queue for everything | Separate lanes, so an OTP never waits behind a promotion |
| Names the best technology | Names the trade-off behind each choice |

## Mistakes to avoid

::: trap
**Name-dropping.** A brand name with no reason sounds rehearsed. **Fix:** state the problem first ("SMS is slow and comes in bursts, so a queue"), and say "a cache" unless you can say why one product beats another.
:::

::: trap
**Skipping scale or the unhappy path.** A design with no numbers cannot be judged, and interviewers probe failure. **Fix:** ask for users and peak, then break each arrow.[^2]
:::

::: trap
**Treating a timeout as a failure.** In payments it causes double debits and support tickets. **Fix:** add a pending state and a way to settle it. <span class="badge synthesis">Guide's synthesis</span>
:::

::: trap
**Bluffing.** Going deep on a half-known topic invites a follow-up you lose. **Fix:** state your depth, give the effect on the product and list what you would ask.[^1]
:::

::: trap
**Designing for a billion users on day one.** Early scale costs money and time. **Fix:** size for the stated users and mention the next step up. <span class="badge synthesis">Guide's synthesis</span>
:::

## When the question changes

- **"Explain X."** Give two sentences, then go one level deeper each time you are asked, and stop where your knowledge stops. For a CDN: copies of files near users; on a miss it fetches from your own server and keeps the copy for a set time; if your server is down, serve the old copy a little longer. It suits images, not live payment status. <span class="badge synthesis">Guide's synthesis</span> Cookie against cache: a cookie is a small note a site keeps in your browser to remember you; a cache keeps copies of content to load it faster.[^22]
- **Four classic systems.**

| Prompt | Ask first | The hard part |
|---|---|---|
| Notifications service | Which channels, transactional or promotional, what peak | An OTP must not wait behind a promotion; cap messages per user. Delivery is not guaranteed[^23] |
| URL shortener | Reads against writes, expiry, custom names | Codes that never collide, fast redirects, abusive links |
| Ride matching | City size, how fast a match must be | Heavy location updates; never offer one driver to two riders |
| Booking system | Fixed seats or flexible slots, hold time | Two people, one seat, and releasing abandoned holds |

IIMB Sigma PM Casebook 2025-26, p.72-73; IIMB One Stop ConceptBook, p.75-77 <span class="badge synthesis">Guide's synthesis</span>

- **Developer and business API products (Razorpay, Stripe).** The API is the product: stable versions, clear error codes, a sandbox (test copy), webhook retries and a published uptime promise. Larson's line on Stripe: "If the API is down, you lose money."[^24]
- **AI features.** Add delay, cost per call and a fallback for slow or wrong answers. The model is one part; the checks, fallbacks and human steps around it are the rest.[^25] See [AI product sense](#b14-ai).
- **A fault such as "login fails for some users".** Check the measurement first, then split by app version, phone and network, line up what shipped, and find the smallest broken group.[^26] One Airtel candidate traced a login failure to OTPs not reaching other operators' numbers.[^27] See [root cause analysis](#b8-rca).
- **Working with engineers.** Instead of "when will it be done", ask: small, medium or large, how sure, what is the riskiest unknown and what can we cut. Ryan Singer suggests starting from appetite, the most time you are willing to spend, then fitting the scope to it.[^28] Tech debt is a shortcut that makes later changes slower. Camille Fournier warns that rewrites are a trap, because teams badly underestimate the migration, and prefers improving one contained part at a time.[^29] She also says success is in the details, so follow what you can before asking an engineer to explain the rest.[^30] Marty Cagan gives engineers feasibility (can it be built), so bring them in early.[^31]
- **"Walk me through a system you built."** Exponent reports this at Stripe. Prepare one you know cold: the parts, the data flow, the main trade-off and one thing you would change. <span class="badge unconfirmed">Unconfirmed</span>
- **Health and smaller cities (Tier 2 and 3).** Design for weak networks and cheap phones. Offline-first means the app works from a copy on the device and syncs later, so decide who wins when two edits collide. Support local languages and add SMS fallbacks. A website that installs to the home screen suits low-end phones better than an app from a store. <span class="badge synthesis">Guide's synthesis</span> India's digital health system, the Ayushman Bharat Digital Mission (ABDM), gives patients a health ID called an ABHA (Ayushman Bharat Health Account) number, which its documentation says can be created with a mobile number or Aadhaar, and records move on consent.[^32][^33] Check current ABDM and UIDAI (Aadhaar authority) rules. <span class="badge unconfirmed">Unconfirmed</span>

## Practise

**Time box.** Six to eight minutes for a full design answer, ending in a choice.

**Score yourself.** Score each row from 1 to 5. Any row at 2 is your next drill.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Scope | Draws boxes at once. | "What must it do, how big is it, what must never go wrong?" |
| Failure | "We need scalability." | Names the double charge, the pending state and the spike, with what the user sees. |
| Trade-offs | "Redis is best." | "A cache for speed, at the cost of old prices, so the cart checks again on the server." |
| Depth | Repeats the definition. | Goes one level deeper, then says what to ask an engineer. |

**Prompts, easy to hard.**
1. **Explain what an API is to a five-year-old, then with an app you use daily.** Trains plain words. (XLRI Prometheus PM Casebook 2025, p.148; ISB BTC Handbook 2024, p.103)
2. **What is the difference between a cookie and a cache, and when does each help?** Trains a short contrast. (ISB BTC Handbook 2024, p.87)
3. **Design the first release of Amazon's notification system. What do you cut?** Trains scope. (IIMB Sigma PM Casebook 2025-26, p.72-73)
4. **Which non-functional requirements matter most for a payment platform?** Trains ranking. (ISB BTC Handbook 2024, p.108)
5. **The Airtel app's login fails for some users. Find the cause.** Trains narrowing a fault. (ISB BTC Handbook 2024, p.36)
6. **Design an emergency hospital-bed finder, with its non-functional requirements.** Trains correctness under pressure. (ISB BTC Handbook 2024, p.109)
7. **A document server in the US is slow for your colleagues. Diagnose it and fix it.** Trains latency. (Decode and Conquer, Lewis C. Lin, ch.7)
8. **Design an offline payment device for small merchants, with a fixed budget and 12 months.** Trains constraints. (ISB BTC Handbook 2024, p.109)
9. **Design ride matching for a two-wheeler taxi app in a smaller city on weak networks.** Trains failure and scale together. (this guide)

## Check yourself

::: recall
Q: Why must price and stock be decided on the server?
A: Anything on the phone can be altered, so rules and money belong where the user cannot touch them.
Q: What is idempotency, and why do payments need it?
A: Doing a request twice equals doing it once. Retries after timeouts are normal, so without a key a retry can charge twice.
Q: How much downtime a year do 99.9% and 99.99% allow?
A: About 8.8 hours and about 53 minutes.
Q: The money left the account but your call timed out. What do you do?
A: Show pending, reuse the same order on retry, settle by webhook and status check, then confirm, refund or release.
Q: How do you stop an OTP waiting behind a marketing blast?
A: Separate queues for each message type, each with its own workers and limits.
Q: An engineer says "three weeks". What do you ask?
A: How sure, the riskiest unknown, what can be cut to hit a date and which outside companies it depends on.
:::

## Go deeper

- Decode and Conquer, Lewis C. Lin, ch.7: technical questions, for the habit of talking aloud.
- IIMB One Stop ConceptBook, p.75-77: the four-step design method behind the six moves.
- [System design in four steps](#r6-technical-and-ai-fundamentals~system-design-in-four-steps) and [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability): the cards behind moves 1 and 5.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMB One Stop ConceptBook
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 4 web sources, 6 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 6 items in this module
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: Decode and Conquer, Lewis C. Lin, ch.7
[^2]: IIMB One Stop ConceptBook, p.75
[^3]: IIMB One Stop ConceptBook, p.75-77
[^4]: ISB BTC Handbook 2024, p.109
[^5]: IIMA ProdMan PrepBook 2025-26, p.124-125, p.127
[^6]: IIMA ProdMan PrepBook 2025-26, p.122
[^7]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2190014)
[^8]: IIMB One Stop ConceptBook, p.76
[^9]: IIMA ProdMan PrepBook 2025-26, p.126
[^10]: FMS ProdSoc Product Casebook 2025-26, p.28
[^11]: IIMA ProdMan PrepBook 2025-26, p.122, p.126
[^12]: FMS ProdSoc Product Casebook 2025-26, p.30-31
[^13]: [Lenny's Podcast, Will Larson, 00:23:21](https://www.youtube.com/watch?v=Z9ftpRhRiJE&t=1401s)
[^14]: IIMA ProdMan PrepBook 2025-26, p.123
[^15]: FMS ProdSoc Product Casebook 2025-26, p.34
[^16]: IIMA ProdMan PrepBook 2025-26, p.123-125
[^17]: FMS ProdSoc Product Casebook 2025-26, p.35-36
[^18]: IIMB One Stop ConceptBook, p.77
[^19]: ISB BTC Handbook 2024, p.39
[^20]: ISB BTC Handbook 2024, p.103, p.108-109
[^21]: [rbi.org.in](https://rbi.org.in/commonman/English/scripts/Notification.aspx?Id=3074)
[^22]: ISB BTC Handbook 2024, p.87
[^23]: IIMB Sigma PM Casebook 2025-26, p.73
[^24]: [Lenny's Podcast, Will Larson, 00:09:28](https://www.youtube.com/watch?v=Z9ftpRhRiJE&t=568s)
[^25]: ISB Software Product Management course, session 10
[^26]: ISB Software Product Management course, session 7
[^27]: ISB BTC Handbook 2024, p.36
[^28]: [Lenny's Podcast, Ryan Singer, 00:19:39](https://www.youtube.com/watch?v=GF-yUANql0c&t=1179s)
[^29]: [Lenny's Podcast, Camille Fournier, 00:16:24](https://www.youtube.com/watch?v=hZSh0rs20uI&t=984s)
[^30]: [Lenny's Podcast, Camille Fournier, 00:04:05](https://www.youtube.com/watch?v=hZSh0rs20uI&t=245s)
[^31]: [Lenny's Podcast, Marty Cagan, 00:24:58](https://www.youtube.com/watch?v=9N4ZgNaWvI0&t=1498s)
[^32]: [docs.coronasafe.network](https://docs.coronasafe.network/abdm-documentation/building-blocks/abha-number-service)
[^33]: [blog.mygov.in](https://blog.mygov.in/usage-of-qr-codes-for-faster-hospital-registrations)
