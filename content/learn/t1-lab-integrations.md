---
id: t1-lab-integrations
title: "Tech lab 1: APIs, webhooks and integration platforms"
section: learn
order: 18
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-06
edited: 2026-12-18
answer_status: draft
summary: Explain how two systems talk reliably, design a platform that takes a new partner live in days, and defend an uptime claim without bluffing.
prereqs: [a2-toolkit]
group: labs
tags: [api, rest, webhook, polling, oauth, rate-limit, sdk, multi-tenant, idempotency, uptime, integrations, b2b2c]
related: [t2-lab-llm-rag, b13-tech, r6-technical-and-ai-fundamentals, r5-glossary, prep-loop, agoda-upi-wallet-failures, razorpay-checkout-conversion, amazon-order-notifications]
---

# Tech lab 1: APIs, webhooks and integration platforms

After this page you can design an integration for many partners, say what happens when a call fails halfway, and question an uptime claim. Reading takes about 20 minutes. Every number in the examples is illustrative unless a footnote gives its source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "You have 30 partners, each integrated slightly differently. A new insurer wants to sell your service inside its app next month. What do you build so the 31st partner takes days, not months?" Write three lines: what stays the same for every partner, what changes per partner, and what you would measure.

The worked answer below comes back to this exact question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

An integration is a promise between two systems that fail independently. You are not expected to write the code. You decide the contract (what data moves, how fast, who is responsible when it breaks), turn one-off work into settings, and watch how the partner gets on. Picture a restaurant. You give your order to a waiter, a fixed way to ask for things, and the kitchen rings a bell with your order number when the food is ready. If the slip is lost and you order again, the number on it stops you getting two meals.

What gets scored:
- Whether you separate the contract (the same for everyone) from the configuration (different per partner).
- Whether you ask what "real time" means before promising it, and know what happens when a call fails halfway.
- Whether you treat the partner as a customer who needs a practice environment, documents and support.
- Whether you can say what 99.99% uptime means and how it is measured.

## The approach

The same questions come up in every partner meeting: how users log in, which services show, what you send back, what the limits are. A platform answers them with settings instead of new code. <span class="badge synthesis">Guide's synthesis</span>

### 1. Scope it and put one number on it

Ask who the partners are, which journeys matter (book, cancel, check status), what "real time" means, and how many partners there will be in a year. Then do one rough sum. The IIMB ConceptBook teaches system design in four moves (scope, a box diagram, a deep dive, then failures)[^1], and people without an engineering background lose marks by skipping the rough sum[^2].

Say: "Before I design anything: which journeys, how many partners, and what has to happen within seconds?"

### 2. Write the contract

An **API** (application programming interface) is a fixed way for one program to ask another for data or an action. An **endpoint** is one address on it that does one job, such as "get booking" or "create booking"[^3][^4]. The caller sends a **request** and gets back a **response** with a status code and usually data. The data is often **JSON**, text with named fields such as `{"booking_id": "B17", "status": "pending"}`[^5][^6].

**REST** is the common style for web APIs. It uses the web's ordinary verbs and keeps no memory between calls: GET reads, POST creates, PUT or PATCH changes, DELETE removes[^6]. Creating the same thing twice does harm, which matters in step 6. <span class="badge synthesis">Guide's synthesis</span>

Status codes tell you who has to fix something. 200 is success, 400 means the caller sent something wrong, 500 means the server failed[^6], and 429 means too many requests. Codes starting with 4 are the caller's to fix, codes starting with 5 are yours. <span class="badge synthesis">Guide's synthesis</span>

The contract is the list of objects (a policy, a booking, a report), their fields, and the calls that change them. Version it, because partners cannot upgrade on your schedule.

Say: "I would pin down the objects, the fields and the version policy first."

### 3. Put the differences in configuration

One platform serving many partners, each with its own settings, is called **multi-tenant**, and each partner is a tenant. Settings cover which services appear, branding, limits, approval rules and fees. Partner A must never read partner B's data, and a heavy partner must not slow the others. A **rate limit** is a cap on calls in a time window, and past it the server answers 429[^4]. As traffic grows you add servers behind a **load balancer**, which spreads requests across them[^7]. In IIMA's page on the AI sector, developers list rate limits and quotas among their top pain points, so the limit, the error message and the way to ask for more are product decisions[^8].

Say: "Per-partner behaviour lives in configuration, with an extension point for the rare real exception."

### 4. Decide how people and systems log in

Authentication confirms who is calling. Authorisation decides what they may do[^4]. An **API key** is a secret string for one server calling another. **OAuth 2.0** lets a user give one app limited access to another without sharing a password. A **JWT** (JSON web token) is a signed note that says who the user is, which the receiver can check on its own[^9], so a partner's logged-in user reaches your screens without a second login. Enterprise buyers expect single sign-on (one login across their tools) and audit logs (a record of who did what)[^10].

Say: "The partner already knows the user, so they pass us a signed token and the user does not log in again."

### 5. Choose what waits and what comes back later

A **synchronous** call waits for the answer, such as showing a free slot. An **asynchronous** one says "received" and finishes later, such as producing a medical report. Anything slow, or dependent on a human or a third party, should be asynchronous. A **queue** holds the work until the next service is ready, so a spike does not crash the system. IIMA's picture is an order waiting at the dispatch counter for a rider[^4][^9].

A **webhook** is the other system calling you when something happens, at an address you registered in advance, the **callback URL**[^3]. **Polling** is asking again and again. It works when the other side cannot call you, but it is slow to notice and wasteful at scale. A webhook is fast, but your receiver must be reachable and must cope with repeats. <span class="badge synthesis">Guide's synthesis</span>

Say: "What does real time mean here: under two seconds, or within the user's session? And what is the retry rule if our callback URL is down?"

### 6. Plan for failure

Calls time out, arrive twice and arrive out of order. A **timeout** is how long the caller waits before giving up. A **retry** tries again, and **backoff** makes each wait longer. An **idempotency key** is a unique id the caller attaches to a write (a call that creates or changes something), so a repeat returns the stored result without acting again. A **dead-letter queue** parks messages that keep failing. A **reconciliation** job compares both sides every night and fixes drift. <span class="badge synthesis">Guide's synthesis</span>

```diagram
type: tree
title: Where a three-party journey can fail
tree: |
  The booking looks wrong to the user
    A call times out
      You do not know whether the other side did it
      Fix: retry with the same idempotency key, or check status
    A callback arrives twice
      Fix: record each event's id and ignore repeats
    A callback arrives late or out of order
      Fix: allow only valid status moves, so failed cannot jump to confirmed
    Half succeeds
      Doctor booked, insurer not updated
      Fix: keep it pending, then complete or undo the other half
    The two systems disagree
      Fix: name one system whose data wins, compare nightly, alert on mismatch
```

Most of these are product decisions: what the user sees while the outcome is unknown, and whether you charge before or after confirmation. IIMA's payments primer asks what the fallback is when a UPI payment (India's instant bank transfer system) fails and how you word the error[^11].

Say: "Every write carries an idempotency key, the user sees 'confirming' until we know, and a nightly job catches the rest."

### 7. Pick how the partner plugs in

| Way in | What the partner gets | What it costs |
|---|---|---|
| Raw API | Full control of the experience | The most engineering on their side |
| **SDK** (software development kit: a packaged library, sometimes with ready screens) | A faster build | You maintain versions for Android, iOS and web, and a partner who never updates keeps an old one alive |
| Embedded white-label screens (your screens under their brand) | The fastest launch | Little say in how it feels |

Pick by partner strength. A large insurer with a strong tech team may want the API, a small broker wants embedded screens, and a platform offers all three from one contract. "Is API better than SDK?" was asked in an Airtel interview round[^12]. IIMA lists API-first design and uptime backed by a written promise as shared traits of B2B (business to business) fintech platforms[^13], and calls shipping APIs and SDKs together standard for AI platforms[^14].

Whatever the mode, offer a **sandbox** (a practice copy of your API with fake data) and clear documents. <span class="badge synthesis">Guide's synthesis</span>

### 8. Say what you will measure and promise

Track time to first successful call, time to go-live, error rate and webhook delivery rate, by partner. For speed, quote **p95**, the time that 95 requests in 100 beat, because an average hides the slow tail. **Latency** is the time one request takes and **throughput** is how many are handled each second[^15]. For an event pipeline, a candidate answer in the IIMB Sigma casebook watches delivery failure rate, queue backlog, delivery latency and bounce rate[^16].

Three terms get mixed up. The **SLI** (service level indicator) is the number you measure. The **SLO** (objective) is your internal target for it. The **SLA** (agreement) is the promise to customers, often with penalties[^9]. B2B fintech platforms advertise SLAs of 99.95% or more[^13].

A year has 525,600 minutes, so 99.9% uptime allows about 526 minutes (8.8 hours) of downtime a year, 99.99% about 53, and 99.999% about 5. Ask of any uptime claim: measured at which endpoints, over what window, and is a partner's own downtime excluded? A company can also set a floor, such as action when uptime drops below 99.9%[^17]. <span class="badge synthesis">Guide's synthesis</span>

Say: "I would watch days to go-live, error rate and webhook delivery by partner, and I would want to know how that 99.99% is measured."

### When not to build a platform

With two partners and no likely third, a clean custom integration is cheaper. Build the platform when the same questions repeat and slow go-lives are costing revenue. <span class="badge synthesis">Guide's synthesis</span>

## Worked answer

This answer was written with AI and has not yet been reviewed. The situation and its numbers are invented for practice.

::: example title="Worked answer: the 31st partner"

**Clarify.** "What does go-live include: the technical connection, or testing and approvals too? What is slowest today? Is the aim speed or lower cost? Does this insurer want an API or ready screens? And what must feel instant to their user?"

Suppose testing and approvals take most of the time, the aim is speed, their tech team is small, and users should see free slots at once but can wait a little for confirmation.

::: why
Asking where the time goes stops you designing a clever API when the delay is approvals. The rest decides the delivery mode and what can run in the background.
:::

**Size it.** "I will assume a generous peak of 20 bookings a second, each causing about six calls: create, the call to the clinic, its callback, two status checks and one notification. That is about 120 a second for us. The insurer sends three of them, so 60 a second. I would cap it near 150, so a runaway loop on their side gets a 429 and does not slow the other 30."

**Contract and configuration.** "One versioned API for services, slots, bookings and reports, the same for all 31. Per partner, settings our own operations team can edit, with a change log: which services show, branding, limits, approval rules and who gets alerted. No engineer is needed for a normal partner."

**Login and delivery.** "Their team is small, so embedded screens under their brand. Their app passes a signed token, so users do not log in again. Slots load while the user waits. Booking returns 'confirming' at once and the clinic answers by webhook, which we pass on to the insurer."

**Failure.** "A double tap on book carries one idempotency key, so the second gets the first result. A repeated callback has an event id we already hold. If the clinic times out, the booking stays pending until a status check or the nightly job settles it."

**Going live.** "A sandbox with fake data, a test checklist the insurer runs itself, and one standard acceptance script. Agreeing that script up front is how I attack the approval delay."

**The interviewer pushes.** "You said no engineer is needed for a normal partner. This insurer wants its own field and its own approval step before a booking goes through."

"Then this is not a normal partner, and next month's date is at risk. If the field is truly needed, it goes into a new version of the contract as optional, so others can use it. The approval step adds a status, 'waiting for insurer', between pending and confirmed, so the screen, the nightly check and the error messages change. I would build it behind a flag (a switch that turns it on for one partner) and charge for it. I would offer to launch next month on the standard flow and add the step after. If they cannot, the date moves and I say so now. If three partners ask for it, it moves into the core."

::: why
The correction withdraws the earlier claim for this case, names what the request changes, and puts a price and a rule on custom work.
:::

**Close.** "A normal partner is configuration, a sandbox and a checklist. This one also needs an extension. I would watch days to first call and to go-live, error rate and webhook delivery, and the share of go-lives that needed engineering. That last share should keep falling. If it does not, the platform is not doing its job."
:::

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| Opening | "We would build a flexible API." | "Where does a go-live lose its days today?" |
| Real time | Promises it. | Asks whether it means two seconds or the same session, then picks what waits. |
| Failure | Happy path only. | Timeouts, repeats, half success and a nightly comparison. |
| Custom request | "Sure, we will add it." | Optional field, then extension at a price, then core after three asks. |
| Uptime | "99.99%." | How it is measured, over what window, and what is excluded. |

## Mistakes to avoid

::: trap
**Saying "we built an API" and stopping.** It tells the interviewer nothing about design. **Fix:** name the contract, what waits and what does not, the failure handling and one metric.
:::

::: trap
**Promising real time without defining it.** It can mean 200 milliseconds or "before the user closes the app". **Fix:** ask, then make the first synchronous and the second asynchronous with a webhook.
:::

::: trap
**Retries without idempotency.** A retry on a payment or booking can charge or book twice. **Fix:** every write carries an idempotency key, and a repeat gets the stored result.
:::

::: trap
**Custom work for every partner.** You become a services company and each fix is repeated for every version. **Fix:** optional field, extension behind a flag, a price, and the core only after repeated asks.
:::

::: trap
**Quoting uptime as a bare number.** 99.99% means nothing without the definition. **Fix:** say where it is measured, over what window, and whether a partner's outage counts.
:::

## When the question changes

- **B2B2C (business to business to consumer: you live inside another company's app).** The partner owns the customer, so your slow screen becomes their bad review. Write errors in their tone.
- **Healthcare and insurance.** Consent, access logs and collecting only what you need are product requirements. India's Digital Personal Data Protection (DPDP) Rules were notified on 14 November 2025 with an eighteen-month phase-in, so the main duties on companies handling personal data apply from about May 2027[^18]. The Ayushman Bharat Digital Mission, with its ABHA health IDs and consent flows, applies in places[^19]. Check current dates before quoting them.
- **Marketplace.** Money moves between suppliers and buyers, so idempotency and reconciliation matter even more.
- **AI feature behind an API.** Calls are slow, priced per token (a chunk of text) and rate limited. Set timeouts and decide what the user sees if the model fails. The Model Context Protocol (MCP) gives an AI assistant one standard way to reach many tools[^20]. See [lab 2](#t2-lab-llm-rag).

## Practise

**Time box.** Five to seven minutes for a design prompt: scope, contract against configuration, the failure path, one number to watch.

**Build it first (10 minutes).** On a food-ordering site in a desktop browser, right-click, choose Inspect and open the Network tab (a list of the page's requests). Search for something, click a new row, and note the verb, address, status code and JSON. Ask what would go wrong if the same write were sent twice. <span class="badge synthesis">Guide's synthesis</span>

**Score yourself** from 1 to 5 on each row.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Plain words | "We expose REST endpoints and use webhooks for async." | One sentence and one picture per term, and a non-engineer nods. |
| Failure | "We would add retries." | Unknown outcome, repeats, late callbacks and half success, each with a fix. |
| Flow | Boxes with no direction and nothing marked as waiting. | Steps in order, waiting calls marked, the system whose data wins named. |
| Product decision | Stops at the architecture. | What the user sees while pending, when they pay, which metric, what you cut. |

**Prompts, easy to hard.**
1. **What is an API and how does it work?** Trains plain words. ([Aced question](https://www.aced.io/questions/798))
2. **Explain an API against a webhook to a founder in 60 seconds.** Trains asking versus being told. (FMS ProdSoc Product Casebook 2025-26, p.30-31)
3. **A UPI payment fails at checkout. What does the user see, and how is a retry made safe?** Trains failure design. (IIMA ProdMan PrepBook 2025-26, p.138)
4. **Set an uptime target for a booking service and say what happens when the error budget is spent.** Trains SLI, SLO and SLA. (IIMA ProdMan PrepBook 2025-26, p.127; XLRI Prometheus PM Casebook 2025, p.82)
5. **A small broker wants your service in its app. API, SDK or embedded screens?** Trains choosing by partner strength. (ISB BTC Handbook 2024, p.38)
6. **You have 30 partners and each new one must go live in three weeks. What do you build?** Trains contract against configuration. (IIMA ProdMan PrepBook 2025-26, p.134)
7. **Partner callbacks are failing 3% of the time. What do you check, in what order?** Trains triage. (IIMB Sigma PM Casebook 2025-26, p.73)
8. **A buy now, pay later payment page does not send the user back. Diagnose it.** Trains a broken callback after payment. (IIMC PM Casebook 2023-24, p.98)
9. **Design Amazon's notification system across the stages of an order.** Trains event flow and delivery metrics. (IIMB Sigma PM Casebook 2025-26, p.72-73)
10. **Move five custom integrations onto one platform with no outage.** Trains phased migration. (IIMB One Stop ConceptBook, p.80; IIMA ProdMan PrepBook 2025-26, p.163)

## Check yourself

::: recall
Q: What are an API, a webhook and an idempotency key, in one sentence each?
A: An API is a fixed way for one system to ask another for something. A webhook is the other system calling you when something happens. An idempotency key is an id sent with a write so that a repeat returns the first result.
Q: A partner's system is slow and the user wants to know they are booked. What do you show?
A: "Confirming", with a time promise. Save it as pending and move to confirmed or failed on the callback.
Q: What does 99.99% allow in a year, and what do you ask about it?
A: About 53 minutes. Measured where, over what window, and is a partner's downtime excluded.
Q: A partner's call gets a 429. What does it mean?
A: They hit the rate limit and should wait, then retry with growing gaps. Your job is a sensible limit per partner, a clear message and a way to ask for more.
Q: API key, OAuth or signed token?
A: Key for one trusted server calling another. OAuth when a user grants limited access without a password. Signed token when the partner already knows the user.
Q: The nightly check shows the systems disagree on 2% of bookings. What now?
A: Treat it as a product bug. Find the pattern, fix the cause, repair the records, tell affected users and alert on the mismatch rate.
:::

## Go deeper

- FMS ProdSoc Product Casebook 2025-26, p.30-31: APIs and webhooks with the restaurant picture, read first.
- IIMA ProdMan PrepBook 2025-26, p.122-127: a system-design primer on databases, scaling and styles of API, after step 2.
- IIMB One Stop ConceptBook, p.75-77: the four-step design answer and a list of solved designs to practise on.
- Decode and Conquer, Lewis C. Lin, ch.7: answering a technical question aloud, with a server bottleneck to diagnose.
- [docs.stripe.com](https://docs.stripe.com/api/idempotent_requests): Stripe's idempotency rules, where keys can be pruned after at least 24 hours. A real contract.
- [sre.google](https://sre.google/sre-book/service-level-objectives): Google's chapter on SLIs, SLOs and error budgets.
- [Technical fluency](#b13-tech) and the [tech glossary](#r5-glossary~tech-and-architecture): databases, caching, queues and security basics.

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- FMS ProdSoc Product Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB One Stop ConceptBook
- IIMC PM Casebook 2023-24
- ISB BTC Handbook 2024
Cited: 4 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 6 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMB One Stop ConceptBook, p.75-77
[^2]: IIMB One Stop ConceptBook, p.76
[^3]: FMS ProdSoc Product Casebook 2025-26, p.30-31
[^4]: IIMA ProdMan PrepBook 2025-26, p.122
[^5]: FMS ProdSoc Product Casebook 2025-26, p.31
[^6]: IIMA ProdMan PrepBook 2025-26, p.126
[^7]: IIMA ProdMan PrepBook 2025-26, p.124
[^8]: IIMA ProdMan PrepBook 2025-26, p.182
[^9]: IIMA ProdMan PrepBook 2025-26, p.127
[^10]: IIMA ProdMan PrepBook 2025-26, p.163
[^11]: IIMA ProdMan PrepBook 2025-26, p.138
[^12]: ISB BTC Handbook 2024, p.38
[^13]: IIMA ProdMan PrepBook 2025-26, p.134
[^14]: IIMA ProdMan PrepBook 2025-26, p.181
[^15]: IIMA ProdMan PrepBook 2025-26, p.125
[^16]: IIMB Sigma PM Casebook 2025-26, p.73
[^17]: XLRI Prometheus PM Casebook 2025, p.82
[^18]: [pib.gov.in](https://pib.gov.in) PRID 2190655
[^19]: [abdm.gov.in](https://abdm.gov.in)
[^20]: IIMA ProdMan PrepBook 2025-26, p.110-112
