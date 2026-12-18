---
id: r6-technical-and-ai-fundamentals
title: Technical and AI fundamentals
section: look-up
order: 7
minutes: 90
level: reference
status: researched-unchecked
as_of: 2026-10-11
summary: Explain twenty-one technical and AI concepts in plain words, say what product decision each one changes, and answer the follow-up an interviewer asks next.
prereqs: [a2-toolkit]
group: shelf
tags: [tech, ai, reference]
---

# Technical and AI fundamentals

This shelf is for the technical round. Each card gives you one line a non-engineer can say aloud, the product decision the concept changes, and the question an interviewer asks next. Read it in order once: system and web basics, data and reliability, machine learning, large language models, then trust. After that, use it as a lookup. The worked system-design answer is in [Technical fluency and system design](#b13-tech) and the worked AI-feature answer is in [AI product management](#b14-ai). This shelf holds the concepts those answers use.

When you are asked to explain something, use three moves: clarify the scope of the question, explain step by step with a metaphor, then close with a one-line summary and invite questions.[^1] Marily Nika's favourite interview question is to explain a database to a three-year-old, because it tests plain language more than knowledge.[^2] Every card ends with a "Say it simply" line built for that test.

## System design in four steps

**What it is.** A way to answer "design X" with boxes, arrows and numbers instead of code. IIMB-CB gives four steps: understand the problem and define scope, propose a high-level design and get agreement, deep dive where the interviewer points, then wrap up with bottlenecks and failure cases.[^3] The book files this chapter under optional topics that most summer interviews skip, and tells you to study it for final placements.[^4]

**Use it when.** The prompt is "design a notifications system", "design Instagram" or "an app to find hospital beds". **Skip it when.** The prompt is a concept or an algorithm. For those D&C says clarify, work a simple base case, talk aloud, write, review, and accept pseudo code.[^5]

**How, step by step.**
1. **Scope.** Ask which features, which platform, how many users and how fast they grow. Write your assumptions in a corner. Split needs into functional (what it does) and non-functional (speed, uptime, correctness, security), and give each a number.[^6]
2. **Sketch.** For each key feature draw five to seven boxes: client, API, service, data store, cache, CDN, queue. Run a back-of-envelope check on scale and think aloud.[^7]
3. **Deep dive.** Let the interviewer pick the box. Good picks are the data model and why SQL or NoSQL, one API call with its request and reply, one key query, and the first bottleneck.[^8][^9]
4. **Wrap.** Name bottlenecks, error and corner cases, how it is run and monitored, and the next scaling step. Tie it back to what the customer sees.[^8]

```diagram
type: flow
title: Four steps, in the order you speak them
steps:
  - Scope | Features, users, growth, assumptions, numbers for speed and uptime
  - Sketch | Five to seven boxes per key feature, back-of-envelope scale check
  - Deep dive | Data model, one API call, one query, first bottleneck
  - Wrap | Failure cases, operations, next scaling step, link to the customer
```

**Formula or scale.** Average requests per second = daily actions / 86,400. Peak is some multiple of the average. Say your multiple aloud and call it an assumption.

**Mini example.** A teleconsult app expects 10 lakh bookings a day (invented). 1,000,000 / 86,400 is about 12 a second on average. After a TV ad, assume ten times that, about 120 a second. One modest database copes. The real risk is two patients grabbing the same slot, so the deep dive goes on slot holds and payments, not on sharding.

**What each source adds.**
- **MentorCruise** (9 Mar 2026) stretches the four steps to nine: numeric goals, architecture and data flow, data model, core APIs with request and reply shapes, one key query, scaling bottlenecks, reliability (single points of failure, degraded modes, consistency), trade-offs, tie back to the customer. Its named pitfalls: hand-waving the technical parts, skipping API design, vague goals like "fast and reliable", one design presented as the only one, ignoring failure.[^9]
- **Aakash Gupta** (26 Feb 2025, paywalled, intro only) reports from mentees that about half of the questions ask for a large app and about 30% for a product category. At Google, one candidate found scoping and estimation mattered more than the technical solution. He also warns that much public PM system-design content is AI-written or pitched at engineer depth.[^10]
- **BTC-HB** shows both ends. A hospital-bed-finder answer used CIRCLES, then listed functional and non-functional needs such as availability and scalability.[^11] A senior Airtel interviewer wanted a zoomed-out strategy, not technicalities.[^12]

**In the interview.** The interviewer checks that you clarify before drawing, size the problem, name trade-offs and think about failure without being asked. A rough split of the time (my advice): a quarter on scope and numbers, half on sketch and deep dive, a quarter on failure and next steps. Expect "What breaks first at ten times the load?" Short answer: the busiest data store or a third party, so you read from a [cache](#r6-technical-and-ai-fundamentals~caching) or replicas, move slow work to a [queue](#r6-technical-and-ai-fundamentals~message-queues) and keep the contested write simple. Answer shape: [Technical round answer](#r7-interview-answer-structures~technical-round-answer).

**Product decision it changes.** The numbers you promise before anyone builds: uptime, speed, correctness. Each one is a cost line and a user promise.

**Traps.**
- **Naming tools before problems.** "Kafka and Kubernetes" with no reason sounds rehearsed. Fix: state the problem first, the tool second.
- **No numbers.** A design nobody can size cannot be judged. Fix: do the per-second arithmetic aloud.
- **Happy path only.** Fix: for every arrow ask what happens if it fails, repeats or never returns.
- **Designing for a billion users on day one.** Fix: right-size to the stated users and name the next step up.

**Say it simply.**
::: say
"First I pin down what it must do and how big it gets, then I draw a few boxes, then I go deep where you point, then I say what breaks."
:::

**Go deeper.**
- IIMB One Stop ConceptBook, p.75-77: the four steps with a social-media example; p.77 lists five solved prompts (Twitter, Instagram, Prime Video, web crawler, WhatsApp). Book pages.
- Decode and Conquer, Lewis C. Lin, ch.7: the five-habit approach and nine practice prompts. Book chapter.
- [mentorcruise.com](https://mentorcruise.com/blog/systems-design-is-now-a-pm-interview-and-how-to-prepare-for-it-56e07): the nine-step version with sample ride-sharing prompts. Article.
- [news.aakashg.com](https://news.aakashg.com/p/system-design-interview): how often each question type appears (paywalled, preview only). Article.
- [Technical fluency and system design](#b13-tech) six moves and a full payment-flow answer. Module.

## APIs and REST

**What it is.** An API is the agreed set of rules for one program to ask another for data or an action. A web API is the gateway between a client and a resource.[^13] IIMA's picture is the waiter between you and the kitchen.[^14] REST is the common style: every resource has an address, each request stands alone (stateless), responses say whether they can be cached, and client and server can change separately.[^13]

**Use it when.** You explain how two systems talk: app and server, you and Razorpay. **Skip it when.** The question is about screens only.

**How a call is built.** A request has an address (the endpoint), a method, headers, an optional body and parameters. GET reads and can be cached. POST creates, and a repeat can duplicate. PUT updates, and a repeat gives the same result. DELETE removes.[^13] Replies carry a status class: 2xx worked, 3xx redirected, 4xx your side erred, 5xx the server erred.[^15]

```http
POST /v1/bookings HTTP/1.1
Host: api.clinicapp.example
Authorization: Bearer <token>
Idempotency-Key: bk-4411-try-1
Content-Type: application/json

{ "slot_id": "S-20931", "patient_id": "P-5521" }
```

```http
HTTP/1.1 201 Created
Content-Type: application/json

{ "booking_id": "B-88012", "status": "pending_payment", "hold_seconds": 480 }
```

Invented example. The headers say who is asking and which attempt this is. The body says what to do. The status code and body say what happened.

**What each source adds.**
- **FMS** adds the webhook: an API is request-based (you ask), a webhook is event-based (they tell you) and posts to a callback URL you registered in advance. It also defines an endpoint as one URL that does one job.[^16]
- **IIMA** compares styles. REST is easy to read and debug but can over-fetch or under-fetch data. gRPC is faster and mainly used between servers, but harder for people to read. WebSockets keep a two-way connection open for chat and live updates.[^17]
- **AWS** lists four sign-in methods: basic, bearer token, API key (it calls this less secure because the key travels with every call), and OAuth (scoped, expiring tokens).[^13]
- **MentorCruise** says PM rounds may ask you to sketch endpoints for a feature and may probe REST conventions, auth, rate limiting and versioning.[^9]

**In the interview.** "Explain an API to a five-year-old" appears in XLRI's interview reports, and a Paytm-style candidate explained it through the movie-booking feature they use most.[^18][^19] Another report asks whether an API or an SDK is better for a KYC product.[^20] Short answer: the API is the contract. An SDK is a packaged code library that wraps that contract for one platform, so it speeds partners up and costs you a library to maintain per platform. <span class="badge synthesis">Guide's synthesis</span> Next probe: "What if the client retries a POST?" See [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability). Practice in [Tech lab 1](#t1-lab-integrations).

**Product decision it changes.** What you expose to partners, how you version it, and what happens to the partners built on the old version when you change it. A rate limit caps calls per key per minute; decide it with the partner's peak in mind.

**Traps.**
- **Explaining with jargon.** "A REST endpoint over HTTP" explains nothing to a non-engineer. Fix: waiter and kitchen first, then one real feature.
- **Forgetting retries.** Fix: say POST can duplicate and name the idempotency key.

**Say it simply.**
::: say
"An API is the waiter: the app gives it an order in a fixed format, it carries it to the kitchen and brings back the result."
:::

**Go deeper.**
- [aws.amazon.com](https://aws.amazon.com/what-is/restful-api): REST principles, request parts and auth options. Docs.
- FMS ProdSoc Product Casebook 2025-26, p.30-31: API versus webhook with food-ordering analogies. Book pages.
- IIMA ProdMan PrepBook 2025-26, p.126: HTTP, REST, gRPC and WebSockets side by side. Book page.
- [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview): request, response and status codes. Docs.

## Client-server and latency

**What it is.** The client (browser or app) always starts the exchange and the server answers. HTTP moves discrete requests and replies, and one page load triggers many of them: the page first, then every script, style and image it names. Proxies in between can cache, filter, balance load or log.[^15] FMS lists the supporting parts with analogies: IP address as home address, DNS as phone book, HTTPS as a sealed envelope, packets as parcels.[^21] **Latency** is the time one request takes. **Throughput** is how much the system handles per unit time.[^22]

**Use it when.** Someone says "it is slow" or "it timed out". **Skip it when.** The problem is wrong output, not slow output.

**Read latency with percentiles, not averages.** Google's SRE book gives the case: an average of 100 ms can hide 1% of requests taking near 5 seconds.[^23] Those slow requests are real users. Nielsen's perception limits give you a target: about 0.1 second feels instant, about 1 second keeps the flow, about 10 seconds loses attention.[^24]

**Where the time goes.** D&C's server-bottleneck question splits a slow response into network, server, storage, database and application, then goes layer by layer.[^5] Levers: a CDN serves static files from a copy near the user[^25], a [cache](#r6-technical-and-ai-fundamentals~caching) answers repeat reads, fewer round trips, smaller payloads, servers nearer users. <span class="badge synthesis">Guide's synthesis</span>

**Mini example.** A booking screen on a weak 4G connection makes 12 calls one after another. At 400 ms each (invented) that is 4.8 seconds before the patient sees anything. Merge them into 3 calls and it is about 1.2 seconds. The fix is a product and API decision, not a faster server.

**In the interview.** The interviewer checks that you separate latency from throughput, ask for p95 or p99, and segment before guessing. Expect "The app is slow only for some users. Why?" Short answer: segment by network, device, region and app version, find where the p95 moved, then walk the layers above. Pair it with [Metric trees and RCA](#r4-metrics-and-formulas~metric-trees-and-rca). Google's four golden signals are a monitoring starter: latency, traffic, errors, saturation.[^23]

**Product decision it changes.** Which latency number you commit to (p95, not average), what the user sees while waiting (progress, skeleton screens), and how light the product must be for cheap phones and thin data plans.

**Traps.**
- **Quoting the average.** Fix: ask for p95 and p99.
- **Treating a timeout as a failure.** It is an unknown. Fix: design a pending state, see [Idempotency and reliability](#r6-technical-and-ai-fundamentals~idempotency-and-reliability).

**Say it simply.**
::: say
"Latency is how long one tap takes to get an answer, and I judge it by the slowest one in twenty, not the average."
:::

**Go deeper.**
- [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview): client, server and proxies in plain language. Docs.
- [sre.google](https://sre.google/sre-book/monitoring-distributed-systems): percentiles and the four golden signals. Book chapter.
- [nngroup.com](https://nngroup.com/articles/response-times-3-important-limits): the 0.1, 1 and 10 second limits. Article.
- Decode and Conquer, Lewis C. Lin, ch.7: the server-bottleneck practice prompt (question 9). Book chapter.

## Databases and SQL

**What it is.** A database is the durable store of truth. A relational database keeps linked tables of rows and columns, and SQL is the language to store, change, search and retrieve data. A shared identifier links a product row to its colour row, so the colour is stored once.[^26] NoSQL stores keep documents, key-value pairs or graphs, scale out by adding machines, and are schema-free; IIMA notes they often give up some consistency for that flexibility.[^27]

**Use it when.** Money, bookings and inventory need exact answers: choose relational. Feeds, sessions and flexible catalogues: NoSQL or an in-memory store. **Skip it when.** You are asked about analytics events only; those flow to a warehouse.[^28]

**ACID in four words.** Atomicity: a transaction completes in full or not at all. Consistency: rules always hold. Isolation: simultaneous transactions do not corrupt each other. Durability: committed data survives a crash.[^27][^29]

```sql
-- Completed rides in the last 30 days, by city (invented schema)
SELECT d.city, COUNT(*) AS completed_rides
FROM rides r
JOIN drivers d ON d.id = r.driver_id
WHERE r.status = 'completed'
  AND r.completed_at >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY d.city
ORDER BY completed_rides DESC;

-- Make that filter fast: an index on the columns you filter by
CREATE INDEX idx_rides_status_time ON rides (status, completed_at);
```

Read it aloud: from rides, link each ride to its driver, keep completed rides from the last 30 days, count them per city, biggest first. This is the shape of query MentorCruise says PM rounds ask for: filtering, joining, ordering, grouping.[^9]

**What each source adds.**
- **PostgreSQL docs**: an index is a side structure that lets the database find rows without scanning the whole table. It speeds filters and joins, adds work to every insert, update and delete, and unused indexes should go.[^30]
- **IIMA** adds in-memory databases (Redis, Memcached) that keep data mainly in RAM for fast reads, used for caching and sessions.[^27]
- **MentorCruise** lists read replicas and sharding as scaling steps. A read replica is an extra copy used for reading; sharding splits the data across machines.[^9] <span class="badge synthesis">Guide's synthesis</span>

**In the interview.** The interviewer checks that you pick a store by the data's job, not by fashion, and can read a simple query. Expect "A page that lists a doctor's slots got slow. Why?" Short answer: the filtered column has no index, the table grew a lot, the code makes many small trips, many writers fight for one row, or reports run on the live database. Practice the plain-words test: explain a database to a child.[^2]

**Product decision it changes.** Where the single source of truth lives for each fact (slot, payment, health record) and which facts can tolerate a copy that lags. Every dashboard number is also a query: ask to see its definition before you trust it. See [Funnel metrics](#r4-metrics-and-formulas~funnel-metrics).

**Traps.**
- **SQL against NoSQL as a fight.** Fix: match the store to the job and say what you give up.
- **Joining a one-to-many table and counting.** Rows multiply and totals inflate. Fix: count distinct IDs, or aggregate before joining. <span class="badge synthesis">Guide's synthesis</span>

**Say it simply.**
::: say
"A database is a very organised cupboard: every fact has one shelf, and an index is the label that lets you find the shelf without opening every door."
:::

**Go deeper.**
- [aws.amazon.com](https://aws.amazon.com/what-is/sql): what SQL does and how NoSQL differs. Docs.
- [postgresql.org](https://postgresql.org/docs/current/indexes-intro.html): indexes in one page. Docs.
- IIMA ProdMan PrepBook 2025-26, p.123: SQL, NoSQL, ACID and in-memory side by side. Book page.
- FMS ProdSoc Product Casebook 2025-26, p.34: an orders-app example of how a DBMS validates and writes. Book page.

## Caching

**What it is.** A cache is a fast layer that holds a small, temporary copy of data so the slow source is asked less often. A hit means the copy was found. A miss means you go to the slow source. A high hit rate means the cache works.[^31] A **TTL** (time to live) says how long a copy stays valid; set it to match how often the data really changes. Caches live in the browser, at the CDN edge, in the application and in database memory.[^31]

**Use it when.** Data is read often and changes rarely. **Skip it when.** The value must be exact at the moment of a decision.

**Formula or scale.** Hit rate = hits / (hits + misses). If 900 of 1,000 requests hit the cache, the hit rate is 90% and the database sees 10% of the traffic (invented numbers).

**Mini example.** For a clinic app, a rule of thumb you can defend:

| Data | Cache? | TTL (illustrative) | Why |
|---|---|---|---|
| Doctor profile and photo | Yes | a day | Changes rarely |
| List of open slots | Yes, briefly | seconds | Stale means a failed booking, so re-check at hold time |
| Wallet balance at payment | No | none | Must be exact when money moves |

**What each source adds.**
- **D&C** proposes an in-memory distributed cache to cut database trips in its slow-server answer.[^5] IIMA calls the CDN a specific reverse-proxy network that serves static files from the nearest server.[^25]
- **BTC-HB** records a real question: what is the difference between a cookie and a cache. A cookie is a small note a site stores in your browser to remember you; a cache stores copies of content to load faster.[^32]
- **LLM caches** come in three kinds: a prompt cache reuses a shared prompt prefix, an exact cache returns a stored answer to an identical request, and a semantic cache answers a similar request, which is the riskiest because similar questions can need different answers.[^33][^34] Vendor pricing pages bill cache reads at a fraction of normal input price; check the current page.[^35]

**In the interview.** The interviewer checks that you state the cost, which is staleness, and say why it is acceptable here. A sentence to reuse: "I would cache X for Y because it changes about Z; the risk is stale data, which is fine here because the booking re-checks." <span class="badge synthesis">Guide's synthesis</span> Expect "What happens when the cached value is wrong?" Short answer: the final write re-checks the source of truth, and a short TTL bounds the error.

**Product decision it changes.** How stale you let a screen be, and which action re-checks the truth. That is a product call about trust, not only an engineering one.

**Traps.**
- **Caching what must be exact.** Fix: cache for display, re-check for decisions.
- **A long TTL on fast-changing data.** Fix: match the TTL to the change rate.

**Say it simply.**
::: say
"A cache is a sticky note of the answer you gave a minute ago, quick to read and sometimes out of date."
:::

**Go deeper.**
- [aws.amazon.com](https://aws.amazon.com/caching): hits, misses, TTL and where caches live. Docs.
- IIMA ProdMan PrepBook 2025-26, p.124: CDNs and load balancers with the Zomato-style analogy. Book page.
- [eugeneyan.com](https://eugeneyan.com/writing/llm-patterns): exact, semantic and prompt caching for LLM products. Article.

## Message queues

**What it is.** A queue lets one part of a system drop a job and move on while another part picks it up later. Producers add messages, consumers take them, and each message goes to one consumer. The queue decouples the two sides, so work happens in the background, spikes get buffered and jobs can be batched.[^36] IIMA's picture is the dispatch counter that holds finished orders until a rider is free.[^14] For one message to many receivers, a publish-subscribe topic sits in front of the queues.[^36]

**Use it when.** Work is slow, bursty or not needed before you reply: SMS, invoices, analytics events, reminders. **Skip it when.** The user needs the answer in the same breath, such as "is this seat still free".

**Mini example.** A patient pays Rs 500. The booking service confirms the booking and drops three jobs on queues: SMS to the patient, alert to the doctor, an analytics event. If the SMS vendor is slow, only the SMS job waits; checkout does not.

**What each source adds.**
- **IIMB-S** shows what to measure on a notification system: delivery failure rate against the SLA, plus system health such as queue backlog, delivery latency and email bounce rate, alongside opt-out rate.[^37]
- **IIMA** places queues, streams and WebSockets in one "async and real-time" layer that answers how spikes and events are handled.[^38]
- **Failed jobs** need somewhere to wait for inspection. That holding area is called a dead-letter queue. <span class="badge synthesis">Guide's synthesis</span>

**In the interview.** The interviewer checks that you name what the queue costs. Results arrive "soon", not "now", a job can run twice so the worker must be [idempotent](#r6-technical-and-ai-fundamentals~idempotency-and-reliability), and failed jobs need an owner. Expect "An OTP is stuck behind a promotional blast. Fix it." Short answer: separate lanes with their own workers and limits, OTP at top priority, promotions capped per user. The full notifications walk-through is in [Technical fluency](#b13-tech).

**Product decision it changes.** Which actions are "now" and which are "soon", what status the user sees in between ("processing"), and how long you retry before telling a human.

**Traps.**
- **One queue for everything.** Fix: lanes by importance.
- **Silent delay.** Fix: show a status and a way out.

**Say it simply.**
::: say
"A queue is a to-do tray: the app drops the job and walks on, and a worker clears the tray in the background."
:::

**Go deeper.**
- [aws.amazon.com](https://aws.amazon.com/message-queue): producers, consumers and fan-out. Docs.
- IIMB Sigma PM Casebook 2025-26, p.72-73: a notification-system design walk-through with metrics. Casebook pages.
- IIMA ProdMan PrepBook 2025-26, p.122: the food-app analogy for the whole system. Book page.

## Monolith vs microservices

**What it is.** A monolith is one codebase deployed as one unit. Microservices split a system into small services organised around business jobs, each owning its data and talking over lightweight APIs.[^39] IIMA calls them specialised kitchens: payments, search, order tracking and rider matching each run on their own.[^14]

**Use it when.** You are asked to choose an architecture, or why a release is slow. **Skip it when.** The interviewer wants a feature design.

| | Monolith | Microservices |
|---|---|---|
| Start-up speed | Fast, one place to look | Slower, more setup |
| Team independence | Teams collide as it grows | Teams ship on their own |
| Scaling | Whole thing together | One part alone |
| Failure | One bug can take everything down | Calls between services fail and need fallbacks |
| Debugging | One log | Trace across services |

[martinfowler.com](https://martinfowler.com/articles/microservices.html) <span class="badge synthesis">Guide's synthesis</span>

**What each source adds.**
- **Fowler** lists the costs of microservices: remote calls are slower, refactoring across services is harder, and complexity moves into the connections. His "microservice premium" says the overhead pays off only for complex systems, so start as a monolith unless the team has real microservice experience. He calls that advice tentative.[^39][^40]
- **Will Larson** describes Stripe running a Ruby monolith by policy, so engineers built features for users instead of tooling for many languages.[^41]
- **Design for failure** is one of Fowler's nine traits: clients degrade gracefully, with circuit breakers and monitoring.[^39]

**Where sources disagree.** Monolith-first is Fowler's default. He also concedes that microservices from day one suit replacing an existing system whose boundaries are already known.[^40]

**In the interview.** The interviewer checks that you ask before answering. Three questions: how big is the team, how often do you need to release, and how well do you understand the domain. <span class="badge synthesis">Guide's synthesis</span> Expect "We are a 10-person start-up. Microservices?" Short answer: no; one deployable, clear internal modules, extract a service when one part needs its own scale or its own team.

**Product decision it changes.** Who owns an outage, how fast one team can ship without another, and how much of the roadmap goes to platform work instead of features.

**Traps.**
- **Microservices as a badge.** Fix: justify by team and scale, not fashion.
- **Splitting before the boundaries are clear.** Fix: modular monolith first.

**Say it simply.**
::: say
"A monolith is one big kitchen that is easy to run until it is crowded; microservices are separate kitchens that cook faster but need runners between them."
:::

**Go deeper.**
- [martinfowler.com](https://martinfowler.com/bliki/MonolithFirst.html): the short monolith-first argument. Article.
- [martinfowler.com](https://martinfowler.com/articles/microservices.html): definition, nine traits and trade-offs (Mar 2014). Article.
- IIMA ProdMan PrepBook 2025-26, p.122: the kitchen analogy and the other system-design parts. Book page.
- [Lenny's Podcast, Will Larson, 00:23:21](https://www.youtube.com/watch?v=Z9ftpRhRiJE&t=1401s): why Stripe kept a monolith as a strategy choice. Podcast.

## CAP theorem

**What it is.** Networks split. When the link between two copies of a database breaks, the system must pick: refuse some requests to stay correct (consistency), or answer from possibly stale data (availability). It cannot do both while the split lasts.[^42] Strong consistency means every read after a write sees it. Eventual consistency means reads catch up if writes stop, with a short window of disagreement; DNS is Werner Vogels' main example.[^43]

**Use it when.** You are asked "what is CAP" or how a feature behaves when part of the system is unreachable. **Skip it when.** You run one database on one machine.

**Mini example.** A payment ledger must be strongly consistent: two screens must never show different balances, so under a split it may say "try again" and refuse. A like count can be eventually consistent: showing 1,203 on one phone and 1,207 on another for a few seconds hurts nobody. A doctor's open slots sit in between: show them from a copy, but let the booking step decide. <span class="badge synthesis">Guide's synthesis</span>

**What each source adds.**
- **Vogels** (23 Dec 2008): many apps tolerate stale data if the inconsistency window is shorter than a user's next page load.[^43]
- **Kleppmann** (11 May 2015): the labels "CP" and "AP" oversimplify real systems. Better questions: which operation, what guarantee, what happens under each fault, what latency, how hard to run.[^42]
- **IIMA** gives the product-level cue: relational databases are known for strong consistency and transactions; NoSQL often trades some consistency for flexibility and scale.[^27]

**Where sources disagree.** The older phrasing is "pick two of three". The modern reading from Vogels and Kleppmann is that the choice bites only during a partition. Use the modern one.[^42]

**In the interview.** The interviewer checks that you can say it without reciting a triangle. Expect "Is your design CP or AP?" Short answer: it depends on the operation; money and slot ownership are strict, counts and feeds are loose; here is what the user sees during a split.

**Product decision it changes.** For each feature, whether the product prefers "wrong but available" or "right but sometimes unavailable", and what message the user sees when it must refuse.

**Traps.**
- **Reciting "pick two".** Fix: tie it to a partition and to one feature.
- **One answer for the whole product.** Fix: choose per operation.

**Say it simply.**
::: say
"If the network splits, I either stop and stay correct or carry on and risk a stale answer, and I choose per feature: strict for money, loose for likes."
:::

**Go deeper.**
- [martin.kleppmann.com](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html): what CAP really says. Article.
- [allthingsdistributed.com](https://allthingsdistributed.com/2008/12/eventually_consistent.html): consistency models in plain words. Article.
- IIMA ProdMan PrepBook 2025-26, p.123: where SQL and NoSQL sit on consistency. Book page.

## Idempotency and reliability

**What it is.** An action is idempotent if doing it twice has the same effect as doing it once. Reading a page is. "Charge Rs 500" is not, unless the request carries a unique key the server remembers. Networks fail between "request sent" and "reply received", so clients retry, and a retry without a key is a second charge. Stripe's rule: send a unique idempotency key with a create or update; retrying with the same key returns the saved result instead of repeating the action; the same key with different parameters errors; GET and DELETE are idempotent by definition. Keys can be pruned after 24 hours on API v1 (docs fetched 11 Oct 2026).[^44]

```http
POST /v1/payments HTTP/1.1
Idempotency-Key: pay-B-88012-1
Content-Type: application/json

{ "booking_id": "B-88012", "amount_inr": 500 }
```

Send this twice after a timeout: the first call debits once; the second returns the same result and debits nothing. Invented example in Stripe's style.

**Use it when.** Any action with money, stock or messages that a user or a retry might repeat. **Skip it when.** The action is a pure read.

**Reliability words.** Availability is uptime as a percentage. A year has 525,600 minutes (my arithmetic):

| Availability | Downtime a year | Downtime in a 30-day month |
|---|---|---|
| 99% | about 3.65 days | about 7.2 hours |
| 99.9% | about 8.8 hours | about 43 minutes |
| 99.99% | about 53 minutes | about 4.3 minutes |
| 99.999% | about 5 minutes | about 26 seconds |

An **SLI** is the measurement, an **SLO** the internal target, an **SLA** the promise to customers with consequences, and the error budget is the failure you may spend (100% minus the SLO).[^38] Each extra nine costs far more than the last. Google's golden signals (latency, traffic, errors, saturation) are what you watch, and "errors" includes a wrong answer sent with a success code.[^23] Link: [SLI, SLO and error budget](#r4-metrics-and-formulas~sli-slo-and-error-budget).

**What each source adds.**
- **IIMA** (fintech tips): plan the fallback when a UPI payment fails, say how errors are communicated, and be ready to whiteboard the money flow from user action to settlement and reconciliation.[^45]
- **BTC-HB** shows the interview angle: a Pine Labs round asked what non-functional requirements are and how to optimise through SQL. Reliability is the obvious non-functional requirement to raise for a payments company.[^46]
- **Will Larson** on Stripe's incident work: "If the API is down, you lose money." Reliability at a payments company is the product.[^47]
- **Retries** should wait longer each time, or a failure becomes a retry storm. <span class="badge synthesis">Guide's synthesis</span>

**In the interview.** The interviewer checks that you treat a timeout as an unknown. Expect "The bank debited the user but your call timed out. What now?" Short answer: show pending, reuse the same order on retry, resolve by webhook and status poll, reconcile daily, then confirm, refund or release. The full flow is in [Technical fluency](#b13-tech).

**Product decision it changes.** What the user sees during uncertainty (pending, not failed), how long you hold the slot, and what uptime you promise in writing.

**Traps.**
- **Retrying without a key.** Fix: one key per user intent.
- **Promising five nines.** Fix: quote the minutes of downtime it allows and ask what it costs.

**Say it simply.**
::: say
"Idempotent means a retry is safe: tap Pay twice with the same key and the money moves once."
:::

**Go deeper.**
- [docs.stripe.com](https://docs.stripe.com/api/idempotent_requests): how keys behave, with edge cases. Docs.
- [sre.google](https://sre.google/sre-book/monitoring-distributed-systems): golden signals and percentiles. Book chapter.
- IIMA ProdMan PrepBook 2025-26, p.138: fintech failure and money-flow tips. Book page.
- [Tech lab 1](#t1-lab-integrations) integrations, retries and uptime claims. Module.

## Layered software product

**What it is.** One table that lets you place any term in the right layer. IIMA names nine layers, each with the question it answers.[^38] FMS gives a shorter version: frontend, backend, database, APIs, and DevOps with infrastructure.[^48]

| Layer | The question it answers | Typical parts |
|---|---|---|
| Experience | How do users interact? | Web and mobile screens |
| Application logic | What business rules run? | Services, workflows |
| Integration | How do parts talk cleanly? | REST, GraphQL, gRPC, gateways |
| Data | Where is the truth stored and read fast? | SQL, NoSQL, caches, search |
| Async and real-time | How are spikes and events handled? | Queues, streams, WebSockets |
| Delivery and runtime | Where does code run and scale? | Containers, functions, autoscaling |
| Reliability | How is health measured and protected? | SLOs, SLIs, error budgets, alerts |
| Security and access | Who can do what? | Login, permissions, secrets |
| Edge and delivery | How is content made fast and global? | CDN, edge caching |

IIMA ProdMan PrepBook 2025-26, p.127

**Use it when.** A problem is vague ("login fails for some users") and you need to say which layer owns it. **Skip it when.** The interviewer wants the happy path only.

**Mini example.** An Airtel-style candidate found that app login failed because OTPs were not reaching other operators' numbers.[^49] In layers: the user sees an Experience symptom; the cause sits in Security and access (the OTP step) and Integration (the SMS gateway); the fix is a second login method, tested by A/B before rollout.

**What each source adds.**
- **IIMA** pairs each part with a food-app picture: database as storehouse, API as waiter, microservices as kitchens, queue as dispatch counter, load balancer as traffic manager.[^14][^25]
- **IIMA's AI chapter** reuses the idea. Its stack runs from infrastructure, foundation models, data and middleware (vector databases, orchestration), to applications and integrations, and its tip for AI rounds is "think in layers".[^50][^51]
- **Where PMs sit.** The layer names tell you whom to ask: design for Experience, a backend lead for Integration and Data, SRE or platform for Reliability.

**In the interview.** The interviewer checks that you localise a problem before fixing it. Expect "Where would you look first?" Short answer: reproduce it, find the layer that owns the symptom, then ask that team what changed.

**Product decision it changes.** Who owns a requirement and what it costs. "Show live order status" lands in Async and real-time. "Prove it is safe" lands in Security and access.

**Traps.**
- **Jumping to a fix in the Experience layer.** Fix: ask which layer the symptom comes from.
- **Using layer names as decoration.** Fix: attach each to a concrete question.

**Say it simply.**
::: say
"A product is a stack of layers, from the screen down to the servers, and I first ask which layer the problem lives in."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.127: the nine-layer table with tools. Book page.
- IIMA ProdMan PrepBook 2025-26, p.122-126: the analogies, scaling, networking and API patterns that feed it. Book pages.
- FMS ProdSoc Product Casebook 2025-26, p.29: the five-layer tech stack. Book page.
- IIMA ProdMan PrepBook 2025-26, p.180: the AI technology stack by layer. Book page.

## Supervised vs unsupervised learning

**What it is.** Machine learning is a system that learns patterns from data instead of following hand-written rules.[^52] **Supervised** learning trains on labelled examples (inputs with the right answer) and predicts for new inputs: classification picks a category (spam or not, fraud or not), regression predicts a number (delivery time). **Unsupervised** learning finds structure in unlabelled data: clustering for segments, association for "bought together", dimensionality reduction to simplify. **Reinforcement** learning learns by trial and error from rewards.[^53][^54] **Semi-supervised** mixes a few labels with many unlabelled examples.[^55]

**Use it when.** You are asked how a prediction feature is built, or where its data comes from. **Skip it when.** A simple rule does the job.

**Mini example.** A clinic network wants three things (invented). Predict which booked patients will not show up: supervised classification, trained on past bookings labelled "came" or "did not come". Predict consultation length: supervised regression. Group patients by visit pattern: unsupervised clustering, and a human must check whether the groups mean anything, then decide what to do with each.[^55]

**What each source adds.**
- **IIMA**: split labelled data into a training set (to learn) and a testing set (to measure accuracy and check for overfitting).[^56] Recommenders come in three kinds: content-based (similar attributes to past likes), knowledge-based (ask preferences), collaborative filtering (behaviour of similar users).[^57]
- **IIMA's family table** gives PM questions per model type. Linear models: a simple baseline, but they may miss complex patterns. Tree models: explainable, but can overfit. Neural networks: find complex patterns in big data, but are a black box, which is a trust and debugging risk.[^58]
- **XLRI** lists seven stages of a model's life: problem definition, data collection, data preparation, exploratory analysis, modelling, feature engineering, deployment. Data preparation is the most time-consuming.[^59]
- **Marily Nika** explains a model as a child's brain trained by repetition: show a rhino and an elephant many times and the child learns to label new animals, with a confidence attached.[^60]

**In the interview.** The interviewer checks that you ask where labels come from. FMS says LLMs and ML systems follow input data, learn patterns, predict, improve with feedback.[^61] Expect "How would you segment our users, and how would you know the segments are useful?" Short answer: cluster on behaviour, then test whether each segment responds differently to an action you can take; a cluster that changes no decision is trivia.

**Product decision it changes.** Whether you can build the feature at all: do you have labelled data, who labels it, at what cost, and how will you notice when it goes stale.

**Traps.**
- **Assuming the data exists.** Fix: ask what label, from whom, how many.
- **Trusting clusters.** Fix: validate with humans and an action test.

**Say it simply.**
::: say
"Supervised is learning from answered questions; unsupervised is sorting a pile with no answer key and then asking what the piles mean."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.64-67: terms, learning types, training basics and recommenders. Book pages.
- XLRI Prometheus PM Casebook 2025, p.19-20: learning types and the seven-stage lifecycle. Book pages.
- [developers.google.com](https://developers.google.com/machine-learning/intro-to-ml/supervised): supervised learning in Google's course. Docs.
- [ibm.com](https://ibm.com/think/topics/supervised-vs-unsupervised-learning): side-by-side with examples. Article.
- [Lenny's Podcast, Marily Nika, 00:18:52](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=1132s): the child-and-rhino explanation. Podcast.

## Precision recall and F1

**What it is.** A classifier's calls fall into four boxes: true positive (flagged, right), false positive (flagged, wrong), false negative (missed), true negative (correctly left alone). Precision asks: of those I flagged, how many were right. Recall asks: of those that were real, how many did I catch.[^62]

**Formula or scale.**
- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- Accuracy = (TP + TN) / all
- F1 = 2TP / (2TP + FP + FN), the harmonic mean of precision and recall

**Mini example.** A tuberculosis-screening model reads 1,000 chest X-rays at a Tier 2 clinic (invented). Fifty patients really have it.

| | Actually has it | Does not |
|---|---|---|
| Flagged | TP 40 | FP 20 |
| Not flagged | FN 10 | TN 930 |

Accuracy is 97%. Precision is 40/60 = 0.67. Recall is 40/50 = 0.80. F1 is 80/110 = 0.73. A model that flags nobody scores 95% accuracy and catches no one, which is why accuracy lies when positives are rare. Raise the threshold so the model flags only 40: TP 32, FP 8, FN 18. Precision rises to 0.80 and recall falls to 0.64. Raising the threshold usually cuts false positives and adds false negatives.[^62]

**Use it when.** The output is a yes or no and one error costs more than the other. **Skip it when.** The model predicts a number; use error size instead.

**What each source adds.**
- **IIMA** frames the PM question before any formula: what is our tolerance for false positives against false negatives, and what is the user impact of each.[^63] It lists F1 and accuracy next to hallucination rate and eval coverage among AI model metrics.[^64]
- **Google's course** says choose by cost: recall when misses are costly, false-positive rate when false alarms are costly, precision when a positive call must be reliable.[^62]
- **PAIR** says price both errors by real-world consequence, with the thresholds and the action on crossing them fixed in advance.[^65]
- **Husain and Shankar** use the same 2x2 to check an LLM judge against human labels, and warn that raw agreement misleads when one class dominates.[^66]

**In the interview.** BTC-HB records a head of product asking about precision, recall and confidence, which the candidate called a surprise.[^67] Expect "Recall is 95% and precision is 20%. Ship?" Short answer: it depends on the cost of a false alarm and who absorbs it. If a nurse reviews each flag and has capacity, yes; if every flag sends a patient for an expensive test, no.

**Product decision it changes.** Where you set the threshold, who reviews the flags, and which of the two numbers is the launch gate. Link: [AI product metrics](#r4-metrics-and-formulas~ai-product-metrics), [Guardrail and counter metrics](#r4-metrics-and-formulas~guardrail-and-counter-metrics), [Eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design).

**Traps.**
- **Quoting accuracy on rare events.** Fix: show the confusion matrix.
- **Quoting F1 alone.** It hides which error is costlier. Fix: report both numbers and the cost of each error.

**Say it simply.**
::: say
"Precision is how many of my alarms were real; recall is how many real cases my alarms caught; I tune the dial by which mistake hurts more."
:::

**Go deeper.**
- [developers.google.com](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall): confusion matrix to F1, with worked numbers. Docs.
- IIMA ProdMan PrepBook 2025-26, p.71: the five questions to ask before an ML project. Book page.
- [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:57:55](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3475s): the 2x2 for judging a judge. Podcast.

## Bias variance and overfitting

**What it is.** A model can fail in two opposite ways. **High bias** means too simple: it underfits and does badly on training data and new data. **High variance** means too sensitive to its training set: it overfits, memorising the training data and doing badly on new data.[^68] More model complexity usually lowers bias and raises variance. Overfitting comes from unrepresentative training data or an overly complex model, and the tell is validation loss rising while training loss keeps falling.[^69] IIMA uses the plain version: the testing set checks whether the model memorised instead of learning.[^56]

**Use it when.** A model scores well in the lab and badly in production. **Skip it when.** The failure is a bug in the data pipeline, not in the model.

**Mini example.** A no-show model trained on Bengaluru clinic data scores 97% offline (invented). In Bareilly it drops to 78%, because patients book differently, pay differently and reach the clinic by different routes. The model learned Bengaluru, not no-shows. The fix is more representative data, a held-out test set from the new city, and monitoring after launch.

**What each source adds.**
- **IBM**: the common fixes are more representative data, a simpler model, regularisation, ensembles, cross-validation and early stopping.[^68]
- **Google**: always hold out a test set that was never used for tuning.[^69]
- **IIMA** flags the model families: tree-based models can overfit, and neural networks are a black box that hurts user trust and debugging.[^58] Its pre-build checklist asks whether the data is representative of all your users and how you will know performance is degrading over time.[^63]
- **Bias has a second meaning.** In fairness, bias is when a system treats groups unequally. BTC-HB records a design question where news personalisation should not use gender, income or political leaning, because that brings bias into the recommender.[^32] Keep the two meanings apart and say which you mean; the fairness one belongs to [Trust lens](#r6-technical-and-ai-fundamentals~trust-lens).

**In the interview.** The interviewer checks that you do not trust an offline number. Expect "The model tested at 95% but the live metric barely moved. Why?" Short answer: overfitting, data that does not look like production, leakage of test data into training, or an offline metric that is not the product metric. Check these in order, then plan an online test. See [Experiment statistics](#r4-metrics-and-formulas~experiment-statistics).

**Product decision it changes.** What evidence you demand before launch: a test set that mirrors real users by segment, a staged rollout and a monitor for drift.

**Traps.**
- **Celebrating a training score.** Fix: ask for the held-out score.
- **One city, one language, one device.** Fix: slice the test set by segment.

**Say it simply.**
::: say
"Overfitting is a student who memorised last year's paper: great on the practice test, lost on the real exam."
:::

**Go deeper.**
- [ibm.com](https://ibm.com/think/topics/bias-variance-tradeoff): bias and variance without maths. Article.
- [developers.google.com](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting): the loss-curve tell and the test-set rule. Docs.
- IIMA ProdMan PrepBook 2025-26, p.66[^58] training and testing sets, and what to ask about each model family. Book pages.

## Tokens, context window and temperature

**What it is.** A **token** is the chunk of text a model reads and writes: a character, part of a word, a word or punctuation. In English, about 4 characters or three-quarters of a word is one token, so 100 tokens is about 75 words. Other languages differ, so count them directly. Cost, speed and limits all count tokens.[^70] IIMA describes the same step: the model turns text into tokens, predicts the next one, feeds it back in and repeats.[^71]

The **context window** is the model's working memory for one call. It holds the system prompt, every message, tool definitions and results, and the model's own output. Input and output share it. More context is not automatically better, because accuracy can degrade as it fills (Anthropic calls this "context rot"). Current Claude models list 1M tokens and older ones 200k (docs fetched 11 Oct 2026; sizes change, so check).[^72]

**Temperature** sets randomness. Low is steadier, high is more varied. IIMA's guide: about 0.2 for factual work such as summaries and extraction, about 0.9 for brainstorming; top-K keeps only the K likeliest words and top-P keeps the smallest set whose probabilities add up to P.[^73] Even at the lowest setting output is mostly, not perfectly, repeatable.[^74] **Date flag:** as of 11 Oct 2026 Anthropic's latency page says some current models accept only the default temperature and use an "effort" setting to trade quality for speed and cost. Say "where the model exposes it".[^75]

**Use it when.** You size the cost or speed of an AI feature. **Skip it when.** You are asked what the model "knows"; that is a different card.

**Formula or scale.** Cost per call = input tokens x input price + output tokens x output price. Chip Huyen's 2023 prices are out of date; keep the shape, not the numbers.[^74]

**Mini example.** A clinic assistant sends 3,000 input tokens and gets 300 back. Invented prices: Rs 0.2 per 1,000 input tokens, Rs 0.8 per 1,000 output tokens. Cost is 3 x 0.2 + 0.3 x 0.8 = Rs 0.84 a call, or Rs 84,000 a day at 100,000 calls. Trim the prompt to 1,500 tokens and you save Rs 0.30 a call, Rs 30,000 a day. Thinking tokens are part of the billed output.[^76] Cached input is cheaper than fresh input.[^35]

**What each source adds.**
- **Google's ML course** puts about 400 tokens at 300 words, in line with the 75-word rule.[^77]
- **Huyen**: outputs are probabilistic, so write prompts like code: version them, test them on examples, and re-test when the model changes.[^74]
- **Cost and speed levers**: a faster or smaller model, lower effort, shorter prompt and output, token caps, streaming, caching, and batch jobs for non-urgent work. Over-compressing a prompt removes context the model needs.[^75] Caching and batch discounts are on the pricing page.[^35]

**In the interview.** The interviewer checks that you can size an AI feature, not just describe it. Expect "What does this cost at 10 times the volume?" Short answer: calls x tokens x price, then name the levers above and the quality you would risk by pulling each. Follow with [AI product metrics](#r4-metrics-and-formulas~ai-product-metrics), where cost per resolved task lives. Practice: [Tech lab 2](#t2-lab-llm-rag).

**Product decision it changes.** The prompt-length budget, which model tier each task gets, how much chat history you keep, and whether a task needs steady output (extraction) or varied output (ideas).

**Traps.**
- **Assuming an English token count for Hindi or Tamil.** Fix: count real text.
- **Promising a temperature setting.** Fix: check the model first.
- **Stuffing the window.** Fix: keep only what the task needs.

**Say it simply.**
::: say
"Tokens are the words the model is billed in, the context window is the desk it can see at once, and temperature is how much it is allowed to improvise."
:::

**Go deeper.**
- [help.openai.com](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them): the 4-characters rule and why counts matter. Docs.
- [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/context-windows): the window as working memory and context rot. Docs.
- IIMA ProdMan PrepBook 2025-26, p.98-100: next-word prediction, encoding and sampling controls. Book pages.
- [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency): latency and cost levers. Docs.

## Embeddings and vector search

**What it is.** An embedding is a list of numbers (a vector) that represents meaning, so items with similar meaning sit close together. Semantic search has three steps: embed the documents, embed the query, return the nearest vectors. It finds matches with few shared words.[^78] Google's course notes that these dense vectors replace huge sparse encodings and capture relations, which is why "hot dog" lands nearer "shawarma" than "salad".[^79]

**Use it when.** Users describe what they want in their own words: search, "you may also like", and the retrieval step of [RAG](#r6-technical-and-ai-fundamentals~rag-vs-mcp). **Skip it when.** The target is an exact identifier such as an error code, SKU or drug code. Embeddings miss those, so pair them with keyword search (BM25).[^80]

**Mini example.** A pharmacy app user types "sugar ki dawai" (invented). Keyword search finds nothing. Embedding search returns diabetes medicines because the query and those listings mean similar things. A search for a batch code such as "BX-2291" must still match exactly, so the product runs both and merges the results.

**What each source adds.**
- **Eugene Yan**: keyword plus embedding search usually beats either alone, and metadata filters such as date or rating refine results.[^33]
- **Chip Huyen**: a chunk that never mentions the keyword cannot be retrieved, and chunk size is a trade-off. Too long and you waste room, too short and each piece lacks meaning. Her fixes: add a summary, metadata or hypothetical questions to each chunk. She says the biggest gain in most RAG systems comes from better data preparation, not from agonising over which vector database to use.[^81][^82]
- **Anthropic** (19 Sep 2024, vendor's own test data): prepending a short context to each chunk, adding keyword search and reranking cut top-20 retrieval failures from 5.7% to 1.9%. Run your own eval before copying the idea.[^80]
- **IIMA** shows the older cousin: collaborative-filtering recommenders learn hidden "latent factors" from ratings, which is the same idea of placing users and items in a shared space.[^57]

**In the interview.** The interviewer checks that you can explain "search that understands meaning" and its limits. Expect "Why not just use keyword search?" Short answer: people phrase the same need differently, and keywords miss synonyms and other languages; but keywords win on exact identifiers, so use both.

**Product decision it changes.** Whether search and recommendations run on meaning, on keywords or both; how you cut documents into pieces; and how you test retrieval quality before you test the answers built on it.

**Traps.**
- **Embeddings for everything.** Fix: keep keyword search for IDs and names.
- **Debating vector databases first.** Fix: fix chunking and data preparation first.

**Say it simply.**
::: say
"An embedding puts every sentence on a map by meaning, and search means finding the points nearest your question."
:::

**Go deeper.**
- [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/embeddings): the three steps with a worked query. Docs.
- [developers.google.com](https://developers.google.com/machine-learning/crash-course/embeddings): why dense vectors capture meaning. Docs.
- [Lenny's Podcast, Chip Huyen, 00:32:04](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=1924s): chunking and retrieval pitfalls in plain talk. Podcast.
- [anthropic.com](https://anthropic.com/news/contextual-retrieval): hybrid retrieval and reranking, with numbers. Article.

## RAG vs MCP

**What it is.** **RAG** (retrieval-augmented generation) fetches relevant information from a knowledge source, adds it to the prompt, and has the model answer from that. **MCP** (Model Context Protocol) is an open standard for connecting AI applications to tools, data sources and workflows, which lets an assistant take actions in other systems. The MCP docs compare it to a USB-C port for AI apps.[^83] IIMA's one-line split: RAG supplies knowledge, MCP supplies the ability to act.[^84]

| | RAG | MCP |
|---|---|---|
| Purpose | Raise knowledge and accuracy | Extend what the model can do |
| Does | Retrieves documents, data or API results to inform an answer | Connects to tools and APIs to run a task |
| Best for | Enterprise search, Q&A bots, summaries | Agents that must act |
| Typical risk (this guide, not in IIMA) | Wrong or stale retrieval | Wrong or unsafe action |

IIMA ProdMan PrepBook 2025-26, p.112

**Use it when.** You choose between "the model must know this" and "the model must do this". **Skip it when.** The knowledge fits in the prompt. Anthropic says a knowledge base under about 200,000 tokens can often go straight into the prompt, and prompt caching makes that cheaper (post dated 19 Sep 2024; check current sizes).[^80]

**How RAG runs, in five steps.** The prompt and query go to a search over a knowledge source; relevant information comes back; the prompt, query and that context go to the model; it writes the answer; the answer returns.[^85] It cuts hallucination and generic answers and updates knowledge without retraining the model. IIMA gives three uses: questions about recent events, summaries of daily internal reports, and personalised recommendations from purchase history.[^86]

**How MCP runs.** An MCP client inside the AI assistant talks to an MCP server that translates a request such as "update the latest Excel file" into commands the tool understands. A protocol defines how messages look. Before MCP each external action needed its own API and custom logic; after it, an agent can send read, write and modify requests through one standard.[^87]

**What each source adds.**
- **IIMA**: the two work together. An MCP system can use RAG as one of its tools to retrieve first, then use other MCP tools to act.[^84]
- **XLRI**: RAG makes answers more factual, lets them cite sources and avoids invented replies on topics outside training data. Its interview angle: enterprise search or a helpdesk with RAG, so talk latency, cost and freshness of the knowledge base.[^88][^89]
- **Tool use** is the layer underneath. You define a tool with a name, description and argument schema, the model returns a structured call, your code runs it, and the model continues.[^90] MCP standardises how those tools are offered, so you build once and integrate in many clients.[^83]

**Where sources disagree.** IIMA calls RAG "a feature in modern LLMs" and ties it to a 2021 training cut-off for early ChatGPT. That is loose: RAG is a pattern you build (retrieve, then generate), and newer models have later cut-offs.[^91] XLRI describes retrieval pre-processing as tokenisation, stemming and stop-word removal, which is keyword-search preparation and may not match embedding-based retrieval.[^88] Treat them as definitions, not design guidance.

**In the interview.** The interviewer checks that you do not treat the two as rivals. Expect "Our support bot gives outdated answers and cannot issue refunds. What do you add?" Short answer: RAG over the live policy for the outdated answers; a refund tool, exposed through a protocol like MCP with a confirm step and a limit, for the action. The answer shape is in [AI product answer](#r7-interview-answer-structures~ai-product-answer); the choice among prompt, RAG and fine-tuning is in [Build, prompt, RAG or fine-tune](#r3-strategy-growth-and-pricing-frameworks~build-prompt-rag-or-fine-tune).

**Product decision it changes.** What the assistant may read and what it may do, which are different permissions with different risks. Reading the wrong page is a quality bug. Issuing a wrong refund is a loss.

**Traps.**
- **"RAG or MCP?"** as a choice. Fix: ask whether the gap is knowledge or action.
- **Skipping retrieval quality.** Fix: evaluate retrieval first, then the answer. See [Eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design).
- **Opening actions without limits.** Fix: least privilege and a confirm step. See [Agents and tool use](#r6-technical-and-ai-fundamentals~agents-and-tool-use).

**Say it simply.**
::: say
"RAG hands the model the right pages to read; MCP hands it the right buttons to press."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.108-112: RAG, MCP architecture and the comparison table. Book pages.
- XLRI Prometheus PM Casebook 2025, p.14: RAG definition and use cases. Book page.
- [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/getting-started/intro): MCP in a page. Docs.
- [anthropic.com](https://anthropic.com/news/contextual-retrieval): why plain RAG misses and three fixes. Article.
- [Lenny's Podcast, Chip Huyen, 00:32:04](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=1924s): RAG explained by a practitioner. Podcast.
- [Tech lab 2](#t2-lab-llm-rag) build a document question-answering feature. Module.

## Hallucination and grounding

**What it is.** A hallucination is a fluent answer that is false or unsupported. A base model is not connected to outside sources, so it can state falsehoods with confidence and give generic answers to specific questions.[^85] It predicts a likely next word and does not look facts up.[^92] **Grounding** is the family of fixes that tie the answer to supplied sources. It lowers the rate and never makes it zero.

**Use it when.** You are asked "how do you reduce hallucination" or "can we trust the output". **Skip it when.** The task has no factual claim, such as a rewrite of text the user supplied.

**How, step by step.** Anthropic's guide lists techniques, and labels them mitigations, not guarantees.[^93]
1. Let the model say "I don't know" with a set phrase.
2. Restrict it to the documents you supply.
3. On long documents (over about 20k tokens), have it extract word-for-word quotes first.
4. Require a supporting quote or citation per claim and drop unsupported claims.
5. Run the same prompt several times and compare; inconsistency flags risk. Eugene Yan adds validating structured output.[^33]
6. Ask the model to verify its own draft, and review its reasoning when an answer looks wrong.
7. Wrap the product: show sources, make dismissal easy, and hand off to a human when unsure.

**Mini example.** A clinic assistant is asked, "Is Dr Verma free on Sunday?" With a retrieved timetable it answers and shows the source. With nothing retrieved it says "I am not sure, let me connect you to the front desk" and does not guess. Where errors can enter a voice product: the model never saw the fact, retrieval fetched the wrong page, speech-to-text misheard, or the model overclaimed. See [AI product management](#b14-ai).

**What each source adds.**
- **Husain and Shankar** show the habit: reading real traces turned up a leasing assistant offering virtual tours that the property did not have, a hallucination found by reading, not by a dashboard.[^94] Hamel's FAQ suggests measuring it with a concrete failing case such as an unanswerable question.[^95]
- **IIMA** lists "groundedness or hallucination rate" first among AI model metrics.[^64] In finance or health it advises using the model in an advisory role instead of giving it decisions.[^96]
- **XLRI** says RAG helps the model respond more factually, cite sources and avoid made-up replies outside its training data.[^88]

**In the interview.** The interviewer checks that you do not promise zero. Expect "What if it tells a patient the chest pain is just gas?" Short answer: concede the risk, narrow the scope so it routes and does not diagnose, put a clinician-written rule above the model, ground and cite, tune towards escalation, test on a golden set, and stage the rollout. The full version is in [AI product management](#b14-ai).

**Product decision it changes.** Whether the product answers or refuses when unsure, whether it shows its source, and which topics a human must review. Measure on an audited sample and report counts. Link: [AI product metrics](#r4-metrics-and-formulas~ai-product-metrics), [Human in the loop](#r3-strategy-growth-and-pricing-frameworks~human-in-the-loop).

**Traps.**
- **Promising zero hallucinations.** Fix: say the rate is never zero and make a wrong answer cheap.
- **Blaming the model for a retrieval miss.** Fix: check what was retrieved before judging the answer.

**Say it simply.**
::: say
"The model writes what sounds likely, so I make it answer only from approved pages, show them, and say I don't know when the pages are silent."
:::

**Go deeper.**
- [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations): the technique list. Docs.
- IIMA ProdMan PrepBook 2025-26, p.109: what a base model gets wrong and how RAG helps. Book page.
- [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:23:16](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1396s): a real hallucination found while reading traces. Podcast.
- [eugeneyan.com](https://eugeneyan.com/writing/llm-patterns): defensive UX and consistency checks. Article.

## Agents and tool use

**What it is.** A plain workflow follows steps you wrote. An agent chooses its own steps toward a goal, calls tools, looks at what came back and decides what to do next. Anthropic draws the line the same way: workflows follow code paths you define, agents direct their own process, and you should start simple.[^97] IIMA contrasts a one-shot GenAI reply with an agent loop of perceive, reason, act, feedback and learn, and gives the workflow example of an alert when an inbox passes 10,000 mails, where an agent would also sort the mail and send a summary.[^98]

**Tool use** is the plumbing. You give the model a tool's name, a description and an argument schema. The model decides whether to call it and returns a structured request. Your code runs it and returns the result.[^90]

```json
{
  "name": "get_open_slots",
  "description": "List open appointment slots for one doctor on one date.",
  "input_schema": {
    "type": "object",
    "properties": {
      "doctor_id": { "type": "string" },
      "date": { "type": "string" }
    },
    "required": ["doctor_id", "date"]
  }
}
```

Invented tool. The model's side of the exchange is a call such as `get_open_slots` with `doctor_id` D-17 and a date. The description does real work: it is how the model decides when to use the tool.

**Use it when.** The task is open-ended, the cost of a wrong step is low or reversible, and there is a clear feedback loop. IIMA's three tests: open-ended and complex (agents add latency and cost, so simple tasks suit rules), low cost of being wrong, and a feedback loop.[^96] **Skip it when.** A fixed workflow does the job, or a wrong action is expensive.

**Failure modes.** Compounding error: at 95% per step, ten steps succeed about 60% of the time (0.95 to the tenth power); at 99% per step, about 90%.[^99] Chip Huyen also names wrong tool, wrong parameter, a false claim of success and too many steps. A vague goal such as "maximize sales" can send an agent spamming discounts.[^96] Text the agent reads can hijack it, and with agents that act the damage is real, unlike a chatbot.[^100]

**What each source adds.**
- **Anthropic** names five workflow patterns before full agents: prompt chaining, routing, parallelisation, orchestrator-workers and evaluator-optimizer. Good targets are customer support (success is measurable, tools look up accounts and issue refunds) and coding (tests check the output).[^97]
- **Chip Huyen** (7 Jan 2025) sorts tools into three kinds: knowledge augmentation, capability extension and write actions, and says write actions need oversight.[^99]
- **OpenAI's guide**: an agent is a model plus tools plus instructions. Start with one agent in a loop and add more only when prompts or tool choice get unwieldy.[^101]
- **Reganti and Badam**: every decision you hand to an agent costs control, so start with low impact and high human control, then raise autonomy as trust is earned.[^102][^103]
- **XLRI** names five agent types: reactive, proactive, hybrid, utility-based and learning.[^88]

**Where sources disagree.** Whether foundation models can plan at all is debated: critics such as Yann LeCun say autoregressive models cannot, while Huyen suggests the limit may come from how we use them. Present it as open.[^99]

**In the interview.** The interviewer checks that you know when not to use an agent and how you would cap one. Expect "Design an agent that books appointments." Short answer: read-only tools run freely, booking asks the patient to confirm, a step and cost cap stops loops, every action is logged, and there is an off switch. Controls and levels: [Human in the loop](#r3-strategy-growth-and-pricing-frameworks~human-in-the-loop) and [Agency-control ladder](#r3-strategy-growth-and-pricing-frameworks~agency-control-ladder). Answer shape: [AI product answer](#r7-interview-answer-structures~ai-product-answer).

**Product decision it changes.** Which actions the agent may take alone, which need a yes, and what budget of steps, time and money it gets.

**Traps.**
- **An agent where a workflow would do.** Fix: show the rule-based version first.
- **Broad permissions.** Fix: expose the fewest tools and the narrowest data.

**Say it simply.**
::: say
"A workflow follows my script; an agent writes its own script, so I limit what buttons it can press and ask a human before anything that cannot be undone."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.113-116: agentic AI, workflows and when to use agents. Book pages.
- [anthropic.com](https://anthropic.com/engineering/building-effective-agents): workflow patterns and tool design. Article.
- [huyenchip.com](https://huyenchip.com/2025/01/07/agents.html): planning, tools and failure modes. Article.
- [platform.claude.com](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview): how a tool call works. Docs.
- [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:09:53](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=593s): the agency-control trade-off. Podcast.

## Fine-tuning vs prompting

**What it is.** **Prompting** steers a model at call time with instructions and examples. **Fine-tuning** trains the model further on your examples so its behaviour changes. OpenAI treats the choice as two separate levers: context optimisation, which fixes what the model knows (RAG), and model optimisation, which fixes how it behaves, such as format, tone and reasoning consistency (fine-tuning). Diagnose which failure you have before choosing.[^104] **Term clash:** XLRI uses "fine-tuning" to mean refining a prompt over several tries, not training a model.[^105] Ask which one the speaker means.

**Use it when.** Prompting is not giving the format, tone or reliability you need and the gap is behaviour. **Skip it when.** The gap is missing facts; that is RAG. See [RAG vs MCP](#r6-technical-and-ai-fundamentals~rag-vs-mcp).

**The prompt ladder, cheapest first.** IIMA lists zero-shot (instructions only), one-shot and few-shot (add worked examples), role prompting (act as a PM writing for the CEO), chain-of-thought (reason step by step) and ReAct (alternate reasoning with tool use such as a search). Its guidance: start simple, state format, length and tone, say what to do rather than what to avoid, show examples, test and save versions.[^106] XLRI's checklist agrees: be specific, give context, add examples, state constraints, iterate.[^107]

**How to decide, step by step.** OpenAI's flow: write an eval set of 20 or more questions with right answers, run the prompt, review failures, label each a knowledge gap or a behaviour gap, change one thing, re-run.[^104] Fine-tuning data bar from the same guide: about 50 or more high-quality examples, quality over volume, training data that looks like production inputs, and a held-out set to catch overfitting.

**Mini example, with numbers from OpenAI's guide.** On an Icelandic sentence-correction task, GPT-4 zero-shot scored 62, with 3 examples 70, fine-tuned GPT-3.5 on 1,000 examples 78, fine-tuned GPT-4 87, and fine-tuned GPT-4 plus RAG 83. Adding RAG lowered the score, because the problem was behaviour and retrieval only added noise. The guide's date is not shown, and the models are old, so use it for the logic, not the numbers.[^104]

**What each source adds.**
- **OpenAI**: "good enough" can be computed. Its customer-service example weighs the cost of failures against the value of successes and lands on a break-even accuracy near 81.5%, and asking a clarifying question lowers the cost of an error.[^104]
- **Sander Schulhoff**: if you use one technique, use few-shot examples. He says role prompts do little for accuracy tasks (his view).[^108][^109]
- **Chip Huyen**: supervised fine-tuning trains a model on expert demonstrations; preference tuning uses comparisons, which people find easier than scores.[^110][^111]
- **Eugene Yan** warns of an "alignment tax": gains on one task can cost performance on others, and provider terms may limit using outputs to train a competing model.[^33]

**Where sources disagree.** Huyen puts data quality and better prompts ahead of fine-tuning.[^112] Kevin Weil expects the future to be broad models fine-tuned on use-case data and measured with custom evals.[^113] A fair reading: prompt first, fine-tune when your evals show a behaviour gap.

**In the interview.** The interviewer checks the order of operations. Expect "Should we fine-tune a model on our policy documents?" Short answer: no, policies are knowledge, so retrieve them; fine-tune only if the tone or format stays wrong after good prompts and examples. This refines the ladder in [AI product management](#b14-ai): the rungs are two levers, and you pick by diagnosis. Full decision card: [Build, prompt, RAG or fine-tune](#r3-strategy-growth-and-pricing-frameworks~build-prompt-rag-or-fine-tune).

**Product decision it changes.** Whether you spend on labelled examples and a held-out eval set, who owns that data, and how you keep the system working when the base model changes.

**Traps.**
- **Fine-tuning to teach facts.** Fix: retrieve facts, tune behaviour.
- **No eval set.** Fix: write 20 questions first.

**Say it simply.**
::: say
"Prompting is giving the model clearer instructions; fine-tuning is sending it on a course; and I try the instructions first because they cost almost nothing."
:::

**Go deeper.**
- [developers.openai.com](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy): the two-lever diagnosis with worked numbers. Docs.
- IIMA ProdMan PrepBook 2025-26, p.102-103: the prompt techniques table and guidelines. Book pages.
- [Lenny's Podcast, Sander Schulhoff, 00:12:18](https://www.youtube.com/watch?v=eKuFqQKYRrA&t=738s): prompting techniques that work. Podcast.
- [Lenny's Podcast, Chip Huyen, 00:07:34](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=454s): fine-tuning basics in plain words. Podcast.

## Trust lens

**What it is.** A three-part answer to "how would you make this product trustworthy". IIMA frames trust as the question "Can I trust this product with my time, my data, my money, or even my beliefs?" and splits it into **security**, **resilience** and **governance**.[^114]

| Lens | The question | What you design |
|---|---|---|
| Security | What are we promising users when they share data, pay or sign in, and can we keep it under stress? | Safeguards that make users feel safe without friction |
| Resilience | Can the product absorb shocks and still deliver its core value? | Fault tolerance and recovery, valued as much as new features |
| Governance | Should we build this, and who could be harmed? | Fairness, transparency, accountability, decisions explained |

IIMA ProdMan PrepBook 2025-26, p.121

**Use it when.** The product holds money, health data or AI output. **Skip it when.** The prompt asks only for engagement ideas.

**Mini example.** A health-records app for patients in Tier 2 towns (invented). Security: consent in the patient's language, minimum data, masked IDs in logs. Resilience: works offline, degrades to SMS when the network drops, records are not lost mid-sync. Governance: no AI reading of records without consent, and a rule that the app suggests and a doctor decides.

**What each source adds.**
- **IIMA fintech tips**: think compliance-first, anchor on trust over short-term metrics (even if it costs a few), design for failure, and be able to map the whole money flow. It lists compliance as an afterthought as a common pitfall that leads to rollbacks or fines.[^45]
- **IIMA AI tips**: address ethics before being asked, and show trust through an eval harness that tests accuracy and safety. It names single-vendor lock-in and shallow evals as pitfalls.[^51]
- **PAIR**: trust should be calibrated to ability, reliability and benevolence, so users neither over-trust nor reject the system outright.[^115]
- **Sander Schulhoff**: a model-based guardrail is not a lock. Limit what the AI can see and do, since any data it can reach can be made to leak.[^116]
- **India rules (check for updates).** The DPDP Rules were announced in a PIB release on 14 Nov 2025 with an 18-month phased timeline. They expect clear consent notices, prompt breach notices, verifiable consent for children's data with limited exemptions including healthcare, and a response to erasure requests within 90 days at most.[^117] India's 2020 telemedicine guidelines say AI and ML platforms are not permitted for consultations, though they may assist a registered practitioner.[^118]

**In the interview.** The interviewer checks that you reach past features to promises and harms. Expect "How would you build trust in an AI health assistant?" Short answer: governance first (no diagnosis, human decides), then security (consent, minimum data, least privilege), then resilience (a fallback when the model or network fails), with a metric for each: missed-escalation rate, incidents, uptime. Pair with [Human in the loop](#r3-strategy-growth-and-pricing-frameworks~human-in-the-loop) and [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist).

**Product decision it changes.** What you refuse to build or ship, what friction you accept for safety, and what you give up in the short term for trust.

**Traps.**
- **Treating trust as a legal checkbox.** Fix: tie each lens to a design choice and a number.
- **Only security.** Fix: add resilience and governance, since users feel outages and unfair outcomes too.

**Say it simply.**
::: say
"Trust has three parts: keep the promise, keep it when things go wrong, and decide carefully what we should build at all."
:::

**Go deeper.**
- IIMA ProdMan PrepBook 2025-26, p.120-121: the three lenses with PM questions. Book pages.
- IIMA ProdMan PrepBook 2025-26, p.138[^51] fintech and AI interview tips on trust. Book pages.
- [pair.withgoogle.com](https://pair.withgoogle.com/chapter/explainability-trust): calibrated trust in AI products. Guidebook chapter.
- [genai.owasp.org](https://genai.owasp.org/llmrisk/llm01-prompt-injection): prompt injection and its mitigations. Reference.
- [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2190014): the DPDP Rules release. Government page.

## IoT and blockchain for PMs

**What it is.** **IoT** (Internet of Things) is a network of physical devices with sensors, software and connectivity that collect, exchange and act on data.[^119] **Blockchain** is a ledger copied across many computers, with transactions grouped into blocks that are chained by cryptographic hashes, so past records are hard to alter.[^120] Both are buzzwords until you ask what problem they solve.

**IoT, how it works.** Sense (sensors capture data), communicate (Wi-Fi, Bluetooth, Zigbee, 5G or MQTT carry it to a gateway or cloud), process (on the device edge for speed, or in the cloud for depth), act (alert or automatic action), then a feedback loop that improves it.[^121]

| Source | Its IoT breakdown |
|---|---|
| FMS | Devices and sensors; connectivity; data processing; action layer[^122] |
| XLRI | Device hardware; device software; communication; data and analytics[^123] |
| IIMA | Sense; communicate; process; act; feedback loop[^121] |

They name the same loop differently. XLRI adds the digital twin, a virtual copy of a physical object or process kept current in real time.[^123]

**Blockchain, how it works.** Each block is linked to the previous one by a hash, and validated blocks are added by a consensus rule such as Proof of Work or Proof of Stake. A mistake is fixed by adding a reversing transaction, so both stay visible.[^120] Types: public or private, and permissionless or permissioned. A private permissioned chain is the enterprise model, suited to B2B settings such as supply chains, banking and healthcare.[^124] Smart contracts are coded agreements that run when conditions are met.[^125]

**Use it when.** IoT: the product must sense or act in the physical world. Blockchain: several parties who do not trust each other must write to one shared record with no neutral owner. **Skip it when.** One organisation controls the data: a normal database is cheaper and faster. IIMA's decision chart starts from whether you need a database at all and whether multiple parties write to it, and most branches end at "no blockchain".[^126]

**Mini example.** IoT: a Bluetooth blood-pressure cuff in a village clinic sends readings to a phone, the phone batches them when the network returns, and a rule alerts a health worker above a threshold (invented). The PM questions are battery life, what happens offline, who fixes a broken device, and how patients consent. Blockchain: if three labs and one hospital group want a shared tamper-proof record, ask first whether the hospital group simply owns the database.

**What each source adds.**
- **FMS** gives the interview lines. IoT extends product design beyond the screen, so manage edge conditions and minimise user friction. For blockchain, ask whether the use case really needs decentralisation, then design around key and wallet complexity.[^127]
- **FMS metrics for blockchain**: transaction throughput (TPS), gas fees, latency, retention in decentralised apps, wallet activation and usage.[^128]
- **IIMA shortcomings**: high energy use in mining, poor user experience (wallets, private keys, smart contracts) and regulatory uncertainty.[^125] Its business examples (a 2017 bank KYC pilot, a 2018 trade-finance settlement, a 2018 Walmart mango trace taking 2.2 seconds instead of 7 days) are the book's dated claims, not benchmarks.[^125]
- **XLRI** places blockchain inside Web3 with smart contracts, decentralised apps and tokens.[^129]
- **IIMB-CB** lists IoT and ML products as one of the product types a PM may meet, and notes the text says seven types but lists six.[^130]

**In the interview.** The interviewer checks that your default is scepticism. Expect "Would you use blockchain to share patient records?" Short answer: only if several parties who distrust each other must write and no one can own the record; otherwise a normal database with access controls and audit logs; and design for key loss, consent and regulation if you do.

**Product decision it changes.** Whether the physical or decentralised layer earns its cost: device lifetime and support for IoT, the user-experience tax of keys and wallets for blockchain.

**Traps.**
- **Blockchain as a database upgrade.** Fix: name who the distrusting parties are.
- **IoT without the offline case.** Fix: state what the device does when the network drops.

**Say it simply.**
::: say
"IoT lets a product sense and act in the real world, and blockchain is a shared notebook nobody can quietly edit, which I use only when no one party can be trusted to hold it."
:::

**Go deeper.**
- FMS ProdSoc Product Casebook 2025-26, p.42-43: IoT components and blockchain design considerations with metrics. Book pages.
- IIMA ProdMan PrepBook 2025-26, p.84-90: blockchain properties, types, shortcomings and the decision chart, then IoT. Book pages.
- XLRI Prometheus PM Casebook 2025, p.23[^129] the IoT stack, digital twin and Web3 components. Book pages.

## Check yourself

::: recall
Q: Name the four steps of a system-design answer and the one thing each must produce.
A: Scope (numbers), sketch (five to seven boxes), deep dive (data model, one API call, one query), wrap (bottlenecks and failure cases).[^3]
Q: What does an idempotency key do, and what happens when a client retries a payment with the same key?
A: The server returns the saved result and does not charge twice. The same key with different parameters errors.[^44]
Q: Why judge latency by p95 and not the average?
A: An average of 100 ms can hide 1% of requests near 5 seconds, and those are real users.[^23]
Q: Give one thing to cache and one thing never to cache, with the reason.
A: Cache doctor profiles because they change rarely; never cache the wallet balance at payment because it must be exact.[^31]
Q: In a model screening 1,000 X-rays with 50 true cases, TP 40, FP 20, FN 10, TN 930, what are accuracy, precision, recall?
A: 97%, 0.67 and 0.80. A model that flags nobody scores 95% accuracy and zero recall.[^62]
Q: A model is 97% offline and 78% in a new city. What is the likely cause and the fix?
A: Overfitting to unrepresentative data; add representative data and a held-out test from the new city.[^69]
Q: What is the difference between RAG and MCP?
A: RAG supplies knowledge by retrieving then generating; MCP lets the model act through tools and APIs; they work together.[^84]
Q: A prompt fails on tone and format, not on facts. Prompting, RAG or fine-tuning?
A: It is a behaviour gap, so better prompts and examples first, then fine-tuning if evals still show the gap.[^104]
Q: An agent is 95% reliable per step across 10 steps. How often does it succeed, and what do you add?
A: About 60%. Add confirm steps, shorter chains, caps and a human fallback.[^99]
Q: What are the three lenses of the trust answer?
A: Security (keep the promise), resilience (keep it under stress), governance (should we build it, who could be harmed).[^131]
:::

::: sources
Built on:
- Decode and Conquer, Lewis C. Lin (2nd edition)
- IIMB One Stop ConceptBook
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2024
Cited: 46 web sources, 18 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 0 items in this module
As of: 11 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::


[^1]: [igotanoffer.com](https://igotanoffer.com/blogs/product-manager/technical-interview-questions)
[^2]: [Lenny's Podcast, Marily Nika, 00:45:57](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=2757s)
[^3]: IIMB One Stop ConceptBook, p.75-77
[^4]: IIMB One Stop ConceptBook, p.64
[^5]: Decode and Conquer, Lewis C. Lin, ch.7
[^6]: IIMB One Stop ConceptBook, p.75-76
[^7]: IIMB One Stop ConceptBook, p.76
[^8]: IIMB One Stop ConceptBook, p.77
[^9]: [mentorcruise.com](https://mentorcruise.com/blog/systems-design-is-now-a-pm-interview-and-how-to-prepare-for-it-56e07)
[^10]: [news.aakashg.com](https://news.aakashg.com/p/system-design-interview)
[^11]: ISB BTC Handbook 2024, p.109
[^12]: ISB BTC Handbook 2024, p.39
[^13]: [aws.amazon.com](https://aws.amazon.com/what-is/restful-api)
[^14]: IIMA ProdMan PrepBook 2025-26, p.122
[^15]: [developer.mozilla.org](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
[^16]: FMS ProdSoc Product Casebook 2025-26, p.30-31
[^17]: IIMA ProdMan PrepBook 2025-26, p.126
[^18]: XLRI Prometheus PM Casebook 2025, p.148
[^19]: ISB BTC Handbook 2024, p.103
[^20]: ISB BTC Handbook 2024, p.38
[^21]: FMS ProdSoc Product Casebook 2025-26, p.28
[^22]: IIMA ProdMan PrepBook 2025-26, p.125
[^23]: [sre.google](https://sre.google/sre-book/monitoring-distributed-systems)
[^24]: [nngroup.com](https://nngroup.com/articles/response-times-3-important-limits)
[^25]: IIMA ProdMan PrepBook 2025-26, p.124
[^26]: [aws.amazon.com](https://aws.amazon.com/what-is/sql)
[^27]: IIMA ProdMan PrepBook 2025-26, p.123
[^28]: FMS ProdSoc Product Casebook 2025-26, p.35
[^29]: FMS ProdSoc Product Casebook 2025-26, p.34
[^30]: [postgresql.org](https://postgresql.org/docs/current/indexes-intro.html)
[^31]: [aws.amazon.com](https://aws.amazon.com/caching)
[^32]: ISB BTC Handbook 2024, p.87
[^33]: [eugeneyan.com](https://eugeneyan.com/writing/llm-patterns)
[^34]: [huyenchip.com](https://huyenchip.com/2024/07/25/genai-platform.html)
[^35]: [platform.claude.com](https://platform.claude.com/docs/en/about-claude/pricing)
[^36]: [aws.amazon.com](https://aws.amazon.com/message-queue)
[^37]: IIMB Sigma PM Casebook 2025-26, p.73
[^38]: IIMA ProdMan PrepBook 2025-26, p.127
[^39]: [martinfowler.com](https://martinfowler.com/articles/microservices.html)
[^40]: [martinfowler.com](https://martinfowler.com/bliki/MonolithFirst.html)
[^41]: [Lenny's Podcast, Will Larson, 00:23:21](https://www.youtube.com/watch?v=Z9ftpRhRiJE&t=1401s)
[^42]: [martin.kleppmann.com](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html)
[^43]: [allthingsdistributed.com](https://allthingsdistributed.com/2008/12/eventually_consistent.html)
[^44]: [docs.stripe.com](https://docs.stripe.com/api/idempotent_requests)
[^45]: IIMA ProdMan PrepBook 2025-26, p.138
[^46]: ISB BTC Handbook 2024, p.108
[^47]: [Lenny's Podcast, Will Larson, 00:09:28](https://www.youtube.com/watch?v=Z9ftpRhRiJE&t=568s)
[^48]: FMS ProdSoc Product Casebook 2025-26, p.29
[^49]: ISB BTC Handbook 2024, p.36
[^50]: IIMA ProdMan PrepBook 2025-26, p.180
[^51]: IIMA ProdMan PrepBook 2025-26, p.184
[^52]: IIMA ProdMan PrepBook 2025-26, p.64
[^53]: IIMA ProdMan PrepBook 2025-26, p.65
[^54]: XLRI Prometheus PM Casebook 2025, p.19
[^55]: [ibm.com](https://ibm.com/think/topics/supervised-vs-unsupervised-learning)
[^56]: IIMA ProdMan PrepBook 2025-26, p.66
[^57]: IIMA ProdMan PrepBook 2025-26, p.67
[^58]: IIMA ProdMan PrepBook 2025-26, p.70
[^59]: XLRI Prometheus PM Casebook 2025, p.20
[^60]: [Lenny's Podcast, Marily Nika, 00:18:52](https://www.youtube.com/watch?v=qNPPoj1qUG0&t=1132s)
[^61]: FMS ProdSoc Product Casebook 2025-26, p.38
[^62]: [developers.google.com](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall)
[^63]: IIMA ProdMan PrepBook 2025-26, p.71
[^64]: IIMA ProdMan PrepBook 2025-26, p.182
[^65]: [pair.withgoogle.com](https://pair.withgoogle.com/chapter/user-needs)
[^66]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:57:55](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3475s)
[^67]: ISB BTC Handbook 2024, p.60
[^68]: [ibm.com](https://ibm.com/think/topics/bias-variance-tradeoff)
[^69]: [developers.google.com](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting)
[^70]: [help.openai.com](https://help.openai.com/en/articles/4936856-what-are-tokens-and-how-to-count-them)
[^71]: IIMA ProdMan PrepBook 2025-26, p.99
[^72]: [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[^73]: IIMA ProdMan PrepBook 2025-26, p.100
[^74]: [huyenchip.com](https://huyenchip.com/2023/04/11/llm-engineering.html)
[^75]: [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-latency)
[^76]: [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/extended-thinking)
[^77]: [developers.google.com](https://developers.google.com/machine-learning/crash-course/llm)
[^78]: [platform.claude.com](https://platform.claude.com/docs/en/build-with-claude/embeddings)
[^79]: [developers.google.com](https://developers.google.com/machine-learning/crash-course/embeddings)
[^80]: [anthropic.com](https://anthropic.com/news/contextual-retrieval)
[^81]: [Lenny's Podcast, Chip Huyen, 00:32:04](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=1924s)
[^82]: [Lenny's Podcast, Chip Huyen, 00:34:02](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=2042s)
[^83]: [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/getting-started/intro)
[^84]: IIMA ProdMan PrepBook 2025-26, p.112
[^85]: IIMA ProdMan PrepBook 2025-26, p.109
[^86]: IIMA ProdMan PrepBook 2025-26, p.108-109
[^87]: IIMA ProdMan PrepBook 2025-26, p.110-111
[^88]: XLRI Prometheus PM Casebook 2025, p.14
[^89]: XLRI Prometheus PM Casebook 2025, p.212
[^90]: [platform.claude.com](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
[^91]: IIMA ProdMan PrepBook 2025-26, p.108
[^92]: IIMA ProdMan PrepBook 2025-26, p.98
[^93]: [platform.claude.com](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
[^94]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:23:16](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1396s)
[^95]: [hamel.dev](https://hamel.dev/blog/posts/evals-faq)
[^96]: IIMA ProdMan PrepBook 2025-26, p.115
[^97]: [anthropic.com](https://anthropic.com/engineering/building-effective-agents)
[^98]: IIMA ProdMan PrepBook 2025-26, p.113-114
[^99]: [huyenchip.com](https://huyenchip.com/2025/01/07/agents.html)
[^100]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:18:27](https://www.youtube.com/watch?v=J9982NLmTXg&t=1107s)
[^101]: [cdn.openai.com](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
[^102]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:09:53](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=593s)
[^103]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:11:39](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=699s)
[^104]: [developers.openai.com](https://developers.openai.com/api/docs/guides/optimizing-llm-accuracy)
[^105]: XLRI Prometheus PM Casebook 2025, p.16
[^106]: IIMA ProdMan PrepBook 2025-26, p.102-103
[^107]: XLRI Prometheus PM Casebook 2025, p.16-17
[^108]: [Lenny's Podcast, Sander Schulhoff, 00:12:18](https://www.youtube.com/watch?v=eKuFqQKYRrA&t=738s)
[^109]: [Lenny's Podcast, Sander Schulhoff, 00:20:25](https://www.youtube.com/watch?v=eKuFqQKYRrA&t=1225s)
[^110]: [Lenny's Podcast, Chip Huyen, 00:07:34](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=454s)
[^111]: [Lenny's Podcast, Chip Huyen, 00:16:53](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=1013s)
[^112]: [Lenny's Podcast, Chip Huyen, 00:04:40](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=280s)
[^113]: [Lenny's Podcast, Kevin Weil, 00:23:58](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1438s)
[^114]: IIMA ProdMan PrepBook 2025-26, p.120
[^115]: [pair.withgoogle.com](https://pair.withgoogle.com/chapter/explainability-trust)
[^116]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:48:49](https://www.youtube.com/watch?v=J9982NLmTXg&t=2929s)
[^117]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2190014)
[^118]: [ibanet.org](https://ibanet.org/article/15234243-b534-45f6-b303-4919cfe9a2dc)
[^119]: IIMA ProdMan PrepBook 2025-26, p.89
[^120]: IIMA ProdMan PrepBook 2025-26, p.84
[^121]: IIMA ProdMan PrepBook 2025-26, p.90
[^122]: FMS ProdSoc Product Casebook 2025-26, p.42
[^123]: XLRI Prometheus PM Casebook 2025, p.23
[^124]: IIMA ProdMan PrepBook 2025-26, p.86
[^125]: IIMA ProdMan PrepBook 2025-26, p.87
[^126]: IIMA ProdMan PrepBook 2025-26, p.88
[^127]: FMS ProdSoc Product Casebook 2025-26, p.42-43
[^128]: FMS ProdSoc Product Casebook 2025-26, p.43
[^129]: XLRI Prometheus PM Casebook 2025, p.27
[^130]: IIMB One Stop ConceptBook, p.9-10
[^131]: IIMA ProdMan PrepBook 2025-26, p.120-121
