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
summary: How two systems talk to each other, what to do when a call fails halfway, how to take a new partner live in days, and how to answer an uptime question without bluffing.
prereqs: [a2-toolkit]
group: labs
tags: [api, rest, webhook, polling, oauth, rate-limit, sdk, multi-tenant, idempotency, uptime, integrations, b2b2c]
related: [t2-lab-llm-rag, b13-tech, r6-technical-and-ai-fundamentals, r5-glossary, prep-loop, agoda-upi-wallet-failures, razorpay-checkout-conversion, amazon-order-notifications]
---

# Tech lab 1: APIs, webhooks and integration platforms

If you've worked on anything with partners, someone will ask how the integration worked, and "the engineers built an API" won't get you far. This page covers how to design one integration that works for many partners, what happens when a call fails halfway, and what to ask when someone quotes an uptime number. It takes about 20 minutes to read. The numbers in the examples are made up unless a footnote gives a source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "You have 30 partners, each integrated slightly differently. A new insurer wants to sell your service inside its app next month. What do you build so the 31st partner takes days, not months?" Write three lines: what stays the same for every partner, what changes per partner, and what you would measure.

The worked answer below uses this exact question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

An integration is a promise between two systems, and either one can fail without the other knowing. Nobody expects you to write the code. Your job is to decide the contract (what data moves, how fast, who is responsible when it breaks), turn one-off work into settings, and watch how the partner gets on.

I find a restaurant is the easiest way to picture it. You give your order to a waiter, a fixed way to ask for things, and the kitchen rings a bell with your order number when the food is ready. If the slip is lost and you order again, the number on it stops you getting two meals.

They're listening for whether you:
- keep the contract (the same for everyone) apart from the configuration (different per partner).
- ask what "real time" means before promising it, and know what happens when a call fails halfway.
- treat the partner as a customer who needs a practice environment, documents and support.
- can say what 99.99% uptime means and how it is measured.

## The approach

The same questions come up in every partner meeting: how users log in, which services show, what you send back, what the limits are. With a platform, you answer them by changing a setting, and nobody has to write new code.

### 1. Scope it and put one number on it

Ask who the partners are, which journeys matter (book, cancel, check status), what "real time" means, and how many partners there will be in a year. Then do one rough sum. The IIMB ConceptBook teaches system design in four moves (scope, a box diagram, a deep dive, then failures)[^1], and people without an engineering background lose marks by skipping the rough sum[^2], so please don't skip it.

You could say: "Before I design anything: which journeys, how many partners, and what has to happen within seconds?"

### 2. Write the contract

An **API** (application programming interface) is a fixed way for one program to ask another for data or an action. An **endpoint** is one address on it that does one job, such as "get booking" or "create booking"[^3][^4]. The caller sends a **request** and gets back a **response** with a status code and usually data. The data is often **JSON**, text with named fields such as `{"booking_id": "B17", "status": "pending"}`[^5][^6].

**REST** is the common style for web APIs. It uses the web's ordinary verbs and keeps no memory between calls: GET reads, POST creates, PUT or PATCH changes, DELETE removes[^6]. Creating the same thing twice does harm, and step 6 deals with that.

Status codes tell you who has to fix something. 200 is success, 400 means the caller sent something wrong, 500 means the server failed[^6], and 429 means too many requests. If it starts with 4, the caller has to fix it. If it starts with 5, you do.

The contract is the list of objects (a policy, a booking, a report), their fields, and the calls that change them. Give it a version number, because partners won't upgrade on your schedule.

You could say: "I'd pin down the objects, the fields and the version policy first."

### 3. Put the differences in configuration

One platform serving many partners, each with its own settings, is called **multi-tenant**, and each partner is a tenant. Settings cover which services appear, branding, limits, approval rules and fees. Partner A must never read partner B's data, and a heavy partner must not slow the others.

That second problem is why you need a **rate limit**, a cap on calls in a time window. Past it, the server answers 429[^4]. As traffic grows you add servers behind a **load balancer**, which spreads requests across them[^7]. In IIMA's page on the AI sector, developers list rate limits and quotas among their top pain points, so I'd treat the limit, the error message and the way to ask for more as product decisions[^8].

You could say: "Per-partner behaviour lives in configuration, with an extension point for the rare real exception."

### 4. Decide how people and systems log in

Authentication confirms who is calling. Authorisation decides what they may do[^4]. You'll hear three terms here:
- An **API key** is a secret string for one server calling another.
- **OAuth 2.0** lets a user give one app limited access to another without sharing a password.
- A **JWT** (JSON web token) is a signed note that says who the user is, which the receiver can check on its own[^9]. It's how a partner's logged-in user reaches your screens without a second login.

Enterprise buyers also expect single sign-on (one login across their tools) and audit logs (a record of who did what)[^10].

You could say: "The partner already knows the user, so they pass us a signed token and the user doesn't log in again."

### 5. Choose what waits and what comes back later

A **synchronous** call waits for the answer, such as showing a free slot. An **asynchronous** one says "received" and finishes later, such as producing a medical report. I'd make anything asynchronous if it's slow or depends on a human or a third party. A **queue** holds the work until the next service is ready, so a spike doesn't crash the system. IIMA's picture is an order waiting at the dispatch counter for a rider[^4][^9].

A **webhook** is the other system calling you when something happens, at an address you registered in advance, the **callback URL**[^3]. **Polling** is asking again and again. It works when the other side can't call you, but you find out late and waste a lot of calls at scale. A webhook is fast, but your receiver has to be reachable and has to cope with repeats.

You could ask: "What does real time mean here: under two seconds, or within the user's session? And what's the retry rule if our callback URL is down?"

### 6. Plan for failure

Calls time out, arrive twice and arrive out of order. These are the words for dealing with that:
- A **timeout** is how long the caller waits before giving up.
- A **retry** tries again, and **backoff** makes each wait longer.
- An **idempotency key** is a unique id the caller attaches to a write (a call that creates or changes something), so a repeat returns the stored result without acting again.
- A **dead-letter queue** parks messages that keep failing.
- A **reconciliation** job compares both sides every night and fixes any differences.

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

Most of these are product decisions, so expect to be asked about them even in a non-technical round: what the user sees while the outcome is unknown, and whether you charge before or after confirmation. IIMA's payments primer asks what the fallback is when a UPI payment (India's instant bank transfer system) fails and how you word the error[^11].

You could say: "Every write carries an idempotency key, the user sees 'confirming' until we know, and a nightly job catches the rest."

### 7. Pick how the partner plugs in

| Way in | What the partner gets | What it costs |
|---|---|---|
| Raw API | Full control of the experience | The most engineering on their side |
| **SDK** (software development kit: a packaged library, sometimes with ready screens) | A faster build | You maintain versions for Android, iOS and web, and a partner who never updates keeps an old one alive |
| Embedded white-label screens (your screens under their brand) | The fastest launch | Little say in how it feels |

I'd pick by how strong the partner's tech team is. A large insurer with a good one may want the API, and a small broker wants embedded screens, so a platform offers all three from one contract. "Is API better than SDK?" was asked in an Airtel interview round[^12]. IIMA lists API-first design and uptime backed by a written promise as shared traits of B2B (business to business) fintech platforms[^13], and calls shipping APIs and SDKs together standard for AI platforms[^14].

Whichever one they choose, give them a **sandbox** (a practice copy of your API with fake data) and clear documents.

### 8. Say what you will measure and promise

For each partner, track time to first successful call, time to go-live, error rate and webhook delivery rate. For speed, quote **p95**, the time that 95 requests in 100 beat, because an average hides the slow ones. **Latency** is the time one request takes and **throughput** is how many are handled each second[^15]. For an event pipeline, a candidate answer in the IIMB Sigma casebook watches delivery failure rate, queue backlog, delivery latency and bounce rate[^16].

Three terms get mixed up all the time. The **SLI** (service level indicator) is the number you measure. The **SLO** (objective) is your internal target for it. The **SLA** (agreement) is the promise to customers, often with penalties[^9]. B2B fintech platforms advertise SLAs of 99.95% or more[^13].

A year has 525,600 minutes, so 99.9% uptime allows about 526 minutes (8.8 hours) of downtime a year, 99.99% about 53, and 99.999% about 5. When someone quotes an uptime number, ask which endpoints it was measured at, over what window, and whether a partner's own downtime is excluded. A company can also set a floor, such as action when uptime drops below 99.9%[^17].

You could say: "I'd watch days to go-live, error rate and webhook delivery by partner, and I'd want to know how that 99.99% is measured."

### When not to build a platform

If you have two partners and no likely third, a clean custom integration is cheaper, and I'd say so in the interview. Build the platform once the same questions keep coming back and slow go-lives are costing you revenue.

## Worked answer

I made up this situation and its numbers for practice.

::: example title="Worked answer: the 31st partner"

**Clarify.** "What does go-live include: the technical connection, or testing and approvals too? What's slowest today? Is the aim speed or lower cost? Does this insurer want an API or ready screens? And what has to feel instant to their user?"

Suppose testing and approvals take most of the time, the aim is speed, their tech team is small, and users should see free slots at once but can wait a little for confirmation.

::: why
If you don't ask where the time goes, you can design a clever API when the real delay is approvals. The other questions decide how the insurer plugs in and what can run in the background.
:::

**Size it.** "I'll assume a generous peak of 20 bookings a second, each causing about six calls: create, the call to the clinic, its callback, two status checks and one notification. That's about 120 a second for us. The insurer sends three of them, so 60 a second. I'd cap it near 150, so a runaway loop on their side gets a 429 and doesn't slow the other 30."

**Contract and configuration.** "One versioned API for services, slots, bookings and reports, the same for all 31. Each partner gets settings our own operations team can edit, with a change log: which services show, branding, limits, approval rules and who gets alerted. A normal partner doesn't need an engineer."

**Login and delivery.** "Their team is small, so I'd give them embedded screens under their brand. Their app passes a signed token, so users don't log in again. Slots load while the user waits. Booking returns 'confirming' at once and the clinic answers by webhook, which we pass on to the insurer."

**Failure.** "A double tap on book carries one idempotency key, so the second gets the first result. A repeated callback has an event id we already hold. If the clinic times out, the booking stays pending until a status check or the nightly job settles it."

**Going live.** "They get a sandbox with fake data, a test checklist they run themselves, and one standard acceptance script. I'd agree that script up front, because that's what cuts the approval delay."

**The interviewer pushes.** "You said a normal partner doesn't need an engineer. This insurer wants its own field and its own approval step before a booking goes through."

"Then this isn't a normal partner, and next month's date is at risk. If they really need the field, it goes into a new version of the contract as optional, so others can use it. The approval step adds a status, 'waiting for insurer', between pending and confirmed, so the screen, the nightly check and the error messages change. I'd build it behind a flag (a switch that turns it on for one partner) and charge for it. I'd offer to launch next month on the standard flow and add the step after. If they can't do that, the date moves and I say so now. If three partners ask for it, it moves into the core."

::: why
The candidate takes back the earlier claim for this case, says what the request changes, and puts a price and a rule on custom work.
:::

**Close.** "A normal partner is configuration, a sandbox and a checklist. This one also needs an extension. I'd watch days to first call and to go-live, error rate and webhook delivery, and the share of go-lives that needed engineering. That last share should keep falling. If it doesn't, the platform isn't doing its job."
:::

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| Opening | "We'd build a flexible API." | "Where does a go-live lose its days today?" |
| Real time | Promises it. | Asks whether it means two seconds or the same session, then picks what waits. |
| Failure | Only describes the day everything works. | Covers timeouts, repeats, half success and a nightly comparison. |
| Custom request | "Sure, we'll add it." | Makes it an optional field, then an extension at a price, then part of the core after three asks. |
| Uptime | "99.99%." | Says how it's measured, over what window, and what's excluded. |

## Mistakes to avoid

::: trap
**Saying "we built an API" and stopping.** The interviewer still knows nothing about what you designed. **Fix:** name the contract, what waits and what doesn't, how failures are handled and one metric.
:::

::: trap
**Promising real time without defining it.** It can mean 200 milliseconds or "before the user closes the app". **Fix:** ask which one they mean, then make the first synchronous and the second asynchronous with a webhook.
:::

::: trap
**Retries without idempotency.** A retry on a payment or booking can charge or book twice. **Fix:** give every write an idempotency key, so a repeat gets the stored result.
:::

::: trap
**Custom work for every partner.** You turn into a services company, and each fix has to be repeated for every version. **Fix:** try an optional field first, then an extension behind a flag with a price, and only move it into the core after repeated asks.
:::

::: trap
**Quoting uptime as a bare number.** 99.99% means nothing until you define it. **Fix:** say where it's measured, over what window, and whether a partner's outage counts.
:::

## When the question changes

- **B2B2C (business to business to consumer: you live inside another company's app).** The partner owns the customer, so your slow screen becomes their bad review. Write your error messages in their tone.
- **Healthcare and insurance.** Here consent, access logs and collecting only what you need are product requirements. India's Digital Personal Data Protection (DPDP) Rules were notified on 14 November 2025 with an eighteen-month phase-in, so the main duties on companies handling personal data apply from about May 2027[^18]. The Ayushman Bharat Digital Mission, with its ABHA health IDs and consent flows, applies in places[^19]. The dates can move, so look them up before you quote them.
- **Marketplace.** Money moves between suppliers and buyers, so idempotency and reconciliation matter even more.
- **AI feature behind an API.** Calls are slow, priced per token (a chunk of text) and rate limited. Set timeouts and decide what the user sees if the model fails. You may also hear about the Model Context Protocol (MCP), which gives an AI assistant one standard way to reach many tools[^20]. [Lab 2](#t2-lab-llm-rag) covers the model side.

## Practise

**Time box.** Keep a design prompt to five to seven minutes: scope, what's contract and what's configuration, the failure path, and one number to watch.

**Look at a real one first (10 minutes).** On a food-ordering site in a desktop browser, right-click, choose Inspect and open the Network tab (a list of the page's requests). Search for something, click a new row, and note the verb, address, status code and JSON. Then ask yourself what would go wrong if the same write were sent twice.

**Score yourself** from 1 to 5 on each row.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Plain words | "We expose REST endpoints and use webhooks for async." | Gives one sentence and one picture per term, and a non-engineer could follow it. |
| Failure | "We would add retries." | Covers unknown outcomes, repeats, late callbacks and half success, each with a fix. |
| Flow | Boxes with no direction and nothing marked as waiting. | Puts the steps in order, marks the calls that wait, and names the system whose data wins. |
| Product decision | Stops at the architecture. | Says what the user sees while pending, when they pay, which metric matters and what was cut. |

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
A: "Confirming", with a time by which they'll know. Save it as pending and move to confirmed or failed on the callback.
Q: What does 99.99% allow in a year, and what do you ask about it?
A: About 53 minutes. Ask where it's measured, over what window, and whether a partner's downtime is excluded.
Q: A partner's call gets a 429. What does it mean?
A: They hit the rate limit and should wait, then retry with growing gaps. Your job is a sensible limit per partner, a clear message and a way to ask for more.
Q: API key, OAuth or signed token?
A: Use a key for one trusted server calling another, OAuth when a user grants limited access without a password, and a signed token when the partner already knows the user.
Q: The nightly check shows the systems disagree on 2% of bookings. What now?
A: Treat it as a product bug. Find the pattern, fix the cause, repair the records, tell affected users and alert on the mismatch rate.
:::

## Go deeper

- FMS ProdSoc Product Casebook 2025-26, p.30-31: APIs and webhooks with the restaurant picture. I'd read this first.
- IIMA ProdMan PrepBook 2025-26, p.122-127: a system-design primer on databases, scaling and styles of API. It fits well after step 2.
- IIMB One Stop ConceptBook, p.75-77: the four-step design answer and a list of solved designs to practise on.
- Decode and Conquer, Lewis C. Lin, ch.7: answering a technical question aloud, with a server bottleneck to diagnose.
- [docs.stripe.com](https://docs.stripe.com/api/idempotent_requests): Stripe's idempotency rules, where keys can be pruned after at least 24 hours. It's useful to see a real contract.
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
