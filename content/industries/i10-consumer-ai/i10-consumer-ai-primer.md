---
id: i10-consumer-ai-primer
title: "Consumer AI: industry primer"
section: industries
order: 11
minutes: 79
level: reference
status: researched-unchecked
as_of: 2026-11-09
summary: "The industry primer research behind the Consumer AI brief."
group: industries
industry: i10-consumer-ai
prereqs: [i10-consumer-ai]
related: [i10-consumer-ai-companies, i10-consumer-ai-questions, i10-consumer-ai-voices]
tags: [industry-playbook, ai-products]
---

# Consumer AI: industry primer

Part of the [Consumer AI](#i10-consumer-ai) brief.

Full breakdowns: [ChatGPT and OpenAI](#i10-consumer-ai-companies~chatgpt-and-openai), [Gemini](#i10-consumer-ai-companies~gemini), [Claude](#i10-consumer-ai-companies~claude), [Perplexity](#i10-consumer-ai-companies~perplexity), [Meta AI](#i10-consumer-ai-companies~meta-ai) and [Character.AI](#i10-consumer-ai-companies~character-ai). [Short cards](#i10-consumer-ai-companies~short-cards) for 9 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read the module. Write where you got stuck. A check line follows each so you can score yourself afterwards.

**1. A user pays Rs 399 a month for a chatbot plan. Where does the money go?** Walk it from the phone to the tax office, the app store, the lab and the chip supplier. Check: see the Rs 399 money-flow stepper under Value chain, and the compute line in the model P&Ls.

**2. ChatGPT has over a billion weekly users but most do not pay. How does the business make money from them?** Name three doors and one risk for each. Check: five doors in How the money works; ads and checkout are the newest.

**3. Character.AI had 12 million monthly users and still filed for bankruptcy. Why can a loved app lose money?** Say which line breaks. Check: the Model 3 P&L, where GPU compute sits above revenue per user.

**4. Should a regulator ban open-ended AI chat for teenagers?** Give a stance in two lines and the one number you would ask for. Check: the companion chatbot rule in The rules, step by step.

**5. Gemini now answers Siri's questions on iPhones. Is that good for Google?** Name what Google gains, what it gives up and what Apple keeps. Check: Gemini and Apple Intelligence cards, and the strategic questions.
:::

## Industry primer

### What job the industry does

**Consumer AI sells one thing in three forms: an answer, a finished piece of work, or a companion, delivered through a chat box that now sits inside the phone, the browser and the messaging app you already use.**

Start from the job, not the model. People hire a chatbot to get an answer faster than a search page gives one, to draft, summarise, translate or code something they would otherwise do slowly, to learn (India has the largest number of student ChatGPT users, per Sam Altman, 15 Feb 2026[^1]), and increasingly to talk to something that remembers them. A fourth job is arriving: acting for you, as in booking, buying and filling forms. That is where agents, browsers and checkout protocols meet payments.

The industry is two businesses wearing one logo. The first is a **model lab** that spends on chips and sells intelligence by the token. The second is a **consumer app** that sells a habit by the month or by the ad. Labs differ on how much of the second they want. OpenAI runs both at scale. Anthropic earns mostly from consumption fees and subscriptions, with cloud marketplaces supplying about 48 percent of H1 2026 revenue, per its S-1 as summarised on 26 Oct 2026[^2]. Google and Meta fold the consumer app into products that already earn from ads. Microsoft and Apple mostly rent or partner for the model and own the surface.

What to carry into an interview: when someone names a consumer AI product, ask which of the four jobs it does, who pays, and who owns the screen it appears on.

### How the money works

**Money comes in through five doors (subscriptions, ads and commerce, API and enterprise, bundles, devices) and leaves mostly through one: compute.**

Dates are as of 9 Nov 2026 unless a row says otherwise. Run-rates are company or press metrics, not audited revenue.

| Line | Who pays | Rate or size | As of | Source | Who it affects |
|---|---|---|---|---|---|
| Consumer subscriptions | Users | ChatGPT has over 50 million subscribers; Plus is US$20 a month; India Go is Rs 399 a month | Feb to Oct 2026 |[^3][^4] | OpenAI, Google (AI Plus, Pro), Perplexity |
| Ads | Advertisers | ChatGPT ads passed US$1 billion annualised, target US$2.5 billion by year end; about 26 percent of US chats carried an ad in Jun 2026 at about 0.5 percent click-through | Aug 2026, Jun 2026 |[^5][^6] | OpenAI, Google (ads in AI Mode), Meta |
| Commerce | Merchants and shoppers | 400 million customers have used Amazon's Alexa for Shopping in 12 months; users spend 50 percent more | 29 Oct 2026 |[^7] | Amazon, Flipkart, Razorpay |
| API and enterprise | Businesses | Enterprise is over 40 percent of OpenAI revenue; Google's APIs process about 32 billion tokens a minute | Mar and Oct 2026 |[^8][^9] | OpenAI, Google, Microsoft |
| Bundles and telecom | Telecom or the lab pays; user sees free | Jio gives 18 months of Google AI Pro, Airtel 12 months of Perplexity Pro, OpenAI made Go free for a year in India | Jan 2026 |[^10] | Google, Perplexity, OpenAI |
| Devices and OS | Apple or OEM pays the lab | Apple is reported to pay Google about US$1 billion a year for Gemini behind Siri; terms undisclosed | Jan 2026 |[^11] | Apple, Google |

The app-store cut sits on top of the first row. Apple takes 30 percent of a subscription in year one and 15 percent after; Google Play takes 15 percent from day one[^12] (checked 1 Oct 2026). That is why labs push web checkout and why the Epic v Apple case covered in the [streaming](#i09-streaming-music-entertainment) module matters here.

Two more facts shape the revenue mix. OpenAI's own March post says enterprise is over 40 percent of revenue[^8], while Sacra puts it above 50 percent[^3]. Sources disagree because the definition of enterprise differs. And Menlo Ventures estimates consumer AI spend at US$40 billion in 2026, more than three times the US$12 billion a year earlier, with 55 percent of AI users paying for at least one product, up from 3 percent[^13] (16 Sep 2026). That payer share is far above older surveys, so treat it as one firm's estimate <span class="badge unconfirmed">Unconfirmed</span>.

#### The compute side

**Revenue is the easy half; the hard half is a cost line that grows with every free user and every longer answer.**

| Cost item | Figure | As of | Source |
|---|---|---|---|
| OpenAI inference cost | US$8.4 billion in 2025, projected US$14.1 billion in 2026; gross margin 33 percent | 2026 |[^3] |
| Anthropic compute and infrastructure | About US$8.9 billion in H1 2026, third-party reading of the S-1 | 26 Oct 2026 |[^2] |
| OpenAI disclosed cloud capacity | Over US$500 billion across providers; Azure US$250 billion commitment | 2026 |[^3][^14] |
| Google Cloud backlog | US$561 billion at end of Q3 2026; Q3 capex US$51.4 billion | 29 Oct 2026 |[^15] |

The research did not find an official cost per query, so none is quoted here. The Model P&Ls section that follows covers per-unit economics. For now note the shape: a free user costs the lab compute and earns it nothing until an ad or an upgrade arrives, which is why ads reached ChatGPT's free and Go tiers in 2026.

<figure class="chart"><figcaption><b>2026 capital spending guidance, three big tech companies</b> <em>US$ billion</em><span class="cs"> Alphabet guided 195 to 205 billion for 2026 on 28 Oct 2026, shown at the 200 midpoint (calculated). Microsoft said calendar 2026 spending is about 170 billion, from a trade write-up of its Oct 2026 results. Meta guided 135 to 145 billion on 21 Oct 2026, shown at 140. Amazon is not charted because the research did not open a current figure. As of 9 Nov 2026.[^15][^16][^17]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="2026 capital spending guidance, three big tech companies (US$ billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">50</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">100</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">150</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">200</text><text class="ax" x="153.7" y="264" text-anchor="middle">Alphabet</text><rect class="bar s1" x="82.5" y="18.0" width="140.8" height="230.0"/><text class="vl" x="152.9" y="14.0" text-anchor="middle">200</text><text class="ax" x="357.0" y="264" text-anchor="middle">Microsoft (calendar 2026)</text><rect class="bar s1" x="285.8" y="52.5" width="140.8" height="195.5"/><text class="vl" x="356.2" y="48.5" text-anchor="middle">170</text><text class="ax" x="560.3" y="264" text-anchor="middle">Meta</text><rect class="bar s1" x="489.2" y="87.0" width="140.8" height="161.0"/><text class="vl" x="559.6" y="83.0" text-anchor="middle">140</text></svg><div class="cn">Microsoft's figure rests on one secondary source.</div></figure>

<figure class="chart"><figcaption><b>Monthly price on the Indian App Store, Rs including GST, 19 Oct 2026</b> <em>Rs a month</em><span class="cs"> Indian App Store list prices checked on 19 Oct 2026 by a price tracker. Web checkout prices can differ. A comparison site checked on 17 Apr 2026 listed ChatGPT Plus at about Rs 1,499, so the Plus price moved or the two sites price different channels.[^4][^18]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Monthly price on the Indian App Store, Rs including GST, 19 Oct 2026 (Rs a month)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">5,000</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">10,000</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">15,000</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">20,000</text><text class="ax" x="146" y="38.4" text-anchor="end">ChatGPT Go</text><rect class="bar s1" x="152" y="22.9" width="9.7" height="21.5"/><text class="vl" x="165.7" y="37.4">399</text><text class="ax" x="146" y="71.3" text-anchor="end">Google AI Plus</text><rect class="bar s1" x="152" y="55.8" width="9.7" height="21.5"/><text class="vl" x="165.7" y="70.3">399</text><text class="ax" x="146" y="104.1" text-anchor="end">Google AI Pro</text><rect class="bar s1" x="152" y="88.6" width="47.6" height="21.5"/><text class="vl" x="203.6" y="103.1">1,950</text><text class="ax" x="146" y="137.0" text-anchor="end">Claude Pro</text><rect class="bar s1" x="152" y="121.5" width="48.8" height="21.5"/><text class="vl" x="204.8" y="136.0">1,999</text><text class="ax" x="146" y="169.9" text-anchor="end">ChatGPT Plus</text><rect class="bar s1" x="152" y="154.4" width="48.8" height="21.5"/><text class="vl" x="204.8" y="168.9">1,999</text><text class="ax" x="146" y="202.7" text-anchor="end">Claude Max 5x</text><rect class="bar s1" x="152" y="187.2" width="314.8" height="21.5"/><text class="vl" x="470.8" y="201.7">12,900</text><text class="ax" x="146" y="235.6" text-anchor="end">ChatGPT Pro 200</text><rect class="bar s1" x="152" y="220.1" width="485.6" height="21.5"/><text class="vl" x="641.6" y="234.6">19,900</text></svg><div class="cn">Single tracker for the October figures.</div></figure>

### Value chain and who captures value

**Value pools at both ends, chips and compute at the bottom and distribution at the top, while the middle layer of model labs has to keep spending to stay there.**

```diagram
type: tree
title: Consumer AI value chain, bottom to top
tree: |
  Who captures what
    Chips, cloud and power
      Nvidia GPUs, Google TPUs, AWS Trainium, AMD, Cerebras, Broadcom custom chips
      Clouds: Azure, Google Cloud, AWS, Oracle, CoreWeave
    Model labs
      OpenAI, Anthropic, Google DeepMind, Meta, xAI, DeepSeek, Sarvam and Krutrim in India
    Distribution
      Operating systems and browsers: Android, iOS, Chrome, Atlas, Comet
      Telecom bundles: Jio, Airtel
      Messaging: WhatsApp, Instagram
      Search: Google AI Mode
    Apps and agents
      ChatGPT, Gemini, Claude, Perplexity, Meta AI, Copilot, Character.AI, Alexa+
    Payments and stores
      App stores, UPI and cards, checkout protocols
```

OpenAI's own post lists the bottom layer: Nvidia GPUs as the base, spread across Microsoft, Oracle, AWS, CoreWeave and Google Cloud, with AMD, Trainium, Cerebras and an in-house chip with Broadcom[^8] (31 Mar 2026). Google is the one player present in every layer: its own chips and cloud, its own lab, Android and Chrome, an app, and ads.

**Where value lands.** Alphabet's Cloud grew 103 percent year on year in Q3 2026[^9], and Microsoft's Azure grew 48 percent in its September quarter[^16]. The landlords are growing faster than most tenants. Distribution is the second pool. Apple reportedly does not need its own frontier model if Gemini runs Siri on iOS 27[^11], and Google's ruling bars exclusive deals but lets it pay for non-exclusive defaults[^19].

**The weak middle.** Microsoft holds about 27 percent of OpenAI, valued at about US$135 billion at the Oct 2025 restructuring, with IP rights to 2032[^14]. It is both OpenAI's largest backer and a rival through Copilot, and its right of first refusal on compute was removed.

#### Path of a Rs 399 monthly plan bought in India

**Tax and the app store together take more than a quarter of the sticker price before a single token is served.**

Take ChatGPT Go at Rs 399 on the Indian App Store (19 Oct 2026)[^4]. Assumptions: the Rs 399 includes 18 percent GST, which foreign digital sellers collect[^20]; the store fee is charged on the pre-tax price (assumption); both a 15 percent store fee and Apple's 30 percent first-year rate are shown[^12]; payment rail cost is zero (assumption). All rupee splits are calculated.

```diagram
type: flow
title: Where a Rs 399 ChatGPT Go plan goes in a month
steps:
  - Customer pays | The user sees Rs 399 and pays by UPI or card inside the app store.
  - GST comes out | Dividing by 1.18 gives Rs 338.14 of price and Rs 60.86 of GST that goes to the government.
  - Store takes its cut | At 15 percent the store keeps Rs 50.72, at Apple's first-year 30 percent it keeps Rs 101.44.
  - Lab receives | OpenAI gets about Rs 287 on the 15 percent route or about Rs 237 on the 30 percent route.
  - Compute and serving | If Go ran at OpenAI's blended 33 percent gross margin, serving cost would be near Rs 193 of the Rs 287 (assumption).
  - What is left | About Rs 95 of gross profit, before staff, research and the ads that Go users now also see.
```

The point for a PM: the store and the tax take about 28 percent of the sticker price on the cheap route (Rs 60.86 plus Rs 50.72 is Rs 111.58 of Rs 399, calculated) and 41 percent on Apple's first-year route. The 33 percent margin is OpenAI's company-wide figure from Sacra[^3], not a Go figure, so the Rs 95 is a sketch, not a P&L. Ads reached India's Free and Go users from the week of 27 Aug 2026[^21], which is the lab's answer to this thin margin.

### Path of a first-time user from install to a paid plan in India

```diagram
type: flow
title: Path of a first-time user from install to a paid plan in India
steps:
  - Hear about it | A friend, a college group or a telecom offer such as Jio-Gemini or Airtel-Perplexity brings the user to the app.
  - Install and sign in | A phone number or Google account opens the app, with Hindi or English chosen on the first screen.
  - First useful answer | A homework, résumé or health question gets a good reply inside a minute, or the user leaves.
  - Habit forms | Memory, voice and saved chats bring the user back, and message count per day climbs.
  - Hit a limit | The free tier slows, drops to a smaller model or blocks image and file use.
  - Pay in rupees | The user picks a Rs 399 plan and pays by UPI or card, or takes a free promo year.
  - Renew or lapse | The promo ends or the card fails, and the user pays, downgrades or churns.
```

Check each step with a number. The free ChatGPT Go year opened on 4 Nov 2025.[^22] One price page says the signup window closed on 21 Jan 2026 and lists Go at Rs 399, Plus at Rs 1,999 and Pro from Rs 10,699.[^23] If both hold, the first free cohort starts to lapse from about 4 Nov 2026 (calculated), so renewal is the step to watch <span class="badge unconfirmed">Unconfirmed</span>. Google's rival offer was 18 months of AI Pro for Jio users aged 18 to 25, which the source values at Rs 1,950 a month, and Airtel bundled Perplexity Pro.[^24]

### Path of an agentic checkout (find, compare, pay)

```diagram
type: flow
title: Path of an agentic checkout (find, compare, pay)
steps:
  - State the goal | The user says what to buy, with a budget, a deadline and any brand limits.
  - Find | The agent searches merchant product feeds and web pages for matching items.
  - Compare | It ranks options on price, delivery, reviews and returns, and shows the reasons.
  - Approve | The user confirms the cart, the address and a spend cap, which acts as the mandate.
  - Pay | The agent hands the merchant a one-time payment token, and the merchant charges its own processor.
  - Fulfil and support | The merchant ships, handles returns and stays merchant of record.
```

Where it breaks: ChatGPT's first Instant Checkout covered single items only, and critics point to onboarding, product accuracy, multi-item carts and loyalty rules as the blockers.[^25][^26] Google's UCP models a checkout as states, including one that hands control back to the human when the merchant needs input.[^26] For India, payments rails and Flipkart's UCP endorsement are covered in the [payments and UPI](#i01-payments-upi) brief; the open question is whether a UPI mandate can carry an agent's spend cap (assumption, not confirmed).

### Market structure and shares

**Two companies lead on money (OpenAI and Anthropic), Google leads on reach through distribution, and the chat-app market is fragmenting as ChatGPT's web share falls.**

| Player | Users | Revenue or run-rate | Valuation | India |
|---|---|---|---|---|
| OpenAI (ChatGPT) | 1.2 billion weekly, early Oct 2026[^27] | About US$50 billion (FT) or nearly US$70 billion (Axios), Sep to Oct 2026[^28] | US$852 billion post-money, 31 Mar 2026[^8] | 100 million weekly, second to the US, 15 Feb 2026[^1] |
| Google (Gemini) | 1 billion monthly Gemini app users, 28 Oct 2026[^9] | Alphabet revenue up 25 percent to about US$128 billion in Q3 | Public; 2026 capex guide US$195 to 205 billion[^15] | Highest global use of Gemini for learning[^1] |
| Anthropic (Claude) | 9.3 percent of chatbot web visits, Aug 2026[^29] | Over US$47 billion run-rate, 28 May 2026[^30]; H1 2026 revenue US$16.29 billion[^2] | US$965 billion post-money, 28 May 2026[^30] | Not disclosed |
| Microsoft (Copilot) | Copilot daily users up nearly 5x year on year, Sep quarter 2026[^16]; 1.6 percent of chatbot web visits | Microsoft revenue US$92.28 billion in the quarter | About 27 percent of OpenAI[^14] | Not disclosed |
| Meta (Meta AI, Muse) | Muse above 10 million in six weeks since 8 Sep 2026[^31] | Muse tiers planned at US$20 and US$100 a month | 2026 capex guide US$135 to 145 billion[^17] | WhatsApp distribution, no figure |
| Perplexity | Over 100 million monthly, about 14 million in India, Jul 2026[^32] | Sacra estimate about US$750 million annualised, Aug 2026 | US$20 billion (Sep 2025) to US$23 billion (Jan 2026)[^33] <span class="badge unconfirmed">Unconfirmed</span> | Peak 22 million in Oct 2025 after the Airtel deal |

Notes on disagreement. OpenAI's weekly users: above 900 million on 31 Mar 2026 from OpenAI, above 1 billion per Sacra, 1.2 billion in early October per the press[^8]. India's share of ChatGPT weekly users is roughly 8 to 11 percent (calculated here: 100 million over 1.2 billion and over 900 million, different dates). Perplexity's valuation comes from a lab-adjacent tracker and a Substack, so it is marked <span class="badge unconfirmed">Unconfirmed</span>; its India base fell from a 22 million peak in Oct 2025 to about 14 million as the free Airtel year rolled over[^32].

<figure class="chart"><figcaption><b>Annualised revenue run-rate as reported, OpenAI and Anthropic, Dec 2025 to Sep 2026</b> <em>US$ billion</em><span class="cs"> Run-rates are each firm's own or press-reported metric, not audited revenue, and the two firms book cloud-partner sales differently. OpenAI: 20 (Dec 2025) and 40 (Jul 2026) are Sacra figures, 24 is 2 billion a month times 12 (calculated) from OpenAI's 31 Mar 2026 post, 50 is the FT estimate of Sep-Oct 2026 (Axios said nearly 70). Anthropic: 9 (Dec 2025), 30 (6 Apr 2026) and 47 (28 May 2026) come from Anthropic posts as logged by a tracker, 100 is a press report of 18 Sep 2026. As of 9 Nov 2026.[^3][^8][^28][^34][^35]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Annualised revenue run-rate as reported, OpenAI and Anthropic, Dec 2025 to Sep 2026 (US$ billion)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">25</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">50</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">75</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100</text><text class="ax" x="90.1" y="264" text-anchor="middle">OpenAI Dec 25</text><rect class="bar s1" x="63.4" y="202.0" width="51.9" height="46.0"/><text class="vl" x="89.4" y="198.0" text-anchor="middle">20</text><text class="ax" x="166.4" y="264" text-anchor="middle">OpenAI Mar 26</text><rect class="bar s1" x="139.7" y="192.8" width="51.9" height="55.2"/><text class="vl" x="165.6" y="188.8" text-anchor="middle">24</text><text class="ax" x="242.6" y="264" text-anchor="middle">OpenAI Jul 26</text><rect class="bar s1" x="215.9" y="156.0" width="51.9" height="92.0"/><text class="vl" x="241.9" y="152.0" text-anchor="middle">40</text><text class="ax" x="318.9" y="264" text-anchor="middle">OpenAI Sep 26 (FT)</text><rect class="bar s1" x="292.2" y="133.0" width="51.9" height="115.0"/><text class="vl" x="318.1" y="129.0" text-anchor="middle">50</text><text class="ax" x="395.1" y="264" text-anchor="middle">Anthropic Dec 25</text><rect class="bar s1" x="368.4" y="227.3" width="51.9" height="20.7"/><text class="vl" x="394.4" y="223.3" text-anchor="middle">9</text><text class="ax" x="471.4" y="264" text-anchor="middle">Anthropic Apr 26</text><rect class="bar s1" x="444.7" y="179.0" width="51.9" height="69.0"/><text class="vl" x="470.6" y="175.0" text-anchor="middle">30</text><text class="ax" x="547.6" y="264" text-anchor="middle">Anthropic May 26</text><rect class="bar s1" x="520.9" y="139.9" width="51.9" height="108.1"/><text class="vl" x="546.9" y="135.9" text-anchor="middle">47</text><text class="ax" x="623.9" y="264" text-anchor="middle">Anthropic Sep 26 (reported)</text><rect class="bar s1" x="597.2" y="18.0" width="51.9" height="230.0"/><text class="vl" x="623.1" y="14.0" text-anchor="middle">100</text></svg><div class="cn">Anthropic's S-1 shows Q3 2026 revenue near 16.8 billion, about 67 billion annualised (calculated), so the 100 billion run-rate is a different yardstick.</div></figure>

<figure class="chart"><figcaption><b>Share of AI chatbot website traffic, Similarweb, Aug 2026</b> <em>percent</em><span class="cs"> Similarweb web-visit share as reported by The Decoder on 7 Sep 2026; ChatGPT was 73.3 percent a year earlier and Claude 1.9 percent. Web only: mobile apps, desktop clients and AI inside other products are excluded, so Gemini on Android is undercounted. Similarweb's own report confirms the direction (ChatGPT falling, rivals rising) but the TNW write-up of it gives no share table.[^29][^6]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Share of AI chatbot website traffic, Similarweb, Aug 2026 (percent)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">15.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">30.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">45.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">60.0</text><text class="ax" x="146" y="38.4" text-anchor="end">ChatGPT</text><rect class="bar s1" x="152" y="22.9" width="451.4" height="21.5"/><text class="vl" x="607.4" y="37.4">55.5</text><text class="ax" x="146" y="71.3" text-anchor="end">Gemini</text><rect class="bar s1" x="152" y="55.8" width="208.2" height="21.5"/><text class="vl" x="364.2" y="70.3">25.6</text><text class="ax" x="146" y="104.1" text-anchor="end">Claude</text><rect class="bar s1" x="152" y="88.6" width="75.6" height="21.5"/><text class="vl" x="231.6" y="103.1">9.3</text><text class="ax" x="146" y="137.0" text-anchor="end">DeepSeek</text><rect class="bar s1" x="152" y="121.5" width="27.7" height="21.5"/><text class="vl" x="183.7" y="136.0">3.4</text><text class="ax" x="146" y="169.9" text-anchor="end">Grok</text><rect class="bar s1" x="152" y="154.4" width="19.5" height="21.5"/><text class="vl" x="175.5" y="168.9">2.4</text><text class="ax" x="146" y="202.7" text-anchor="end">Copilot</text><rect class="bar s1" x="152" y="187.2" width="13.0" height="21.5"/><text class="vl" x="169.0" y="201.7">1.6</text><text class="ax" x="146" y="235.6" text-anchor="end">Perplexity</text><rect class="bar s1" x="152" y="220.1" width="7.3" height="21.5"/><text class="vl" x="163.3" y="234.6">0.9</text></svg><div class="cn">Share of visits, not of users or revenue. Single-source for the table.</div></figure>

Read the traffic chart with care. Similarweb counts website visits only, so Gemini inside Android and ChatGPT's apps are invisible to it. Within that limit the trend is clear: ChatGPT fell from 73.3 percent to 55.5 percent in a year, Gemini doubled and Claude grew nearly fivefold[^29]. Similarweb's US growth in monthly active users shows Meta AI up 435 percent, Claude up 349 percent, ChatGPT up 87 percent, Gemini up 31 percent and 365 Copilot down 31 percent, May 2026[^6].

<figure class="chart"><figcaption><b>Claimed users by product, latest public figure (definitions differ)</b> <em>million</em><span class="cs"> Not like for like. ChatGPT 1.2 billion weekly users as reported in early Oct 2026 (OpenAI said above 900 million on 31 Mar 2026). Gemini app 1 billion monthly users, Alphabet call of 28 Oct 2026. Meta AI above 1 billion monthly users is Meta's Q1 2025 claim, not refreshed. Perplexity over 100 million monthly users is Sacra's estimate. ChatGPT India 100 million weekly is Sam Altman, 15 Feb 2026. Muse over 10 million since the 8 Sep 2026 launch. Character.AI about 20 million monthly.[^27][^9][^36][^32][^1][^31][^37]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Claimed users by product, latest public figure (definitions differ) (million)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">375</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">750</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">1,125</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">1,500</text><text class="ax" x="146" y="38.4" text-anchor="end">ChatGPT (weekly)</text><rect class="bar s1" x="152" y="22.9" width="390.4" height="21.5"/><text class="vl" x="546.4" y="37.4">1,200</text><text class="ax" x="146" y="71.3" text-anchor="end">Gemini app (monthly)</text><rect class="bar s1" x="152" y="55.8" width="325.3" height="21.5"/><text class="vl" x="481.3" y="70.3">1,000</text><text class="ax" x="146" y="104.1" text-anchor="end">Meta AI (monthly, Q1 2025)</text><rect class="bar s1" x="152" y="88.6" width="325.3" height="21.5"/><text class="vl" x="481.3" y="103.1">1,000</text><text class="ax" x="146" y="137.0" text-anchor="end">Perplexity (monthly)</text><rect class="bar s1" x="152" y="121.5" width="32.5" height="21.5"/><text class="vl" x="188.5" y="136.0">100</text><text class="ax" x="146" y="169.9" text-anchor="end">ChatGPT India (weekly)</text><rect class="bar s1" x="152" y="154.4" width="32.5" height="21.5"/><text class="vl" x="188.5" y="168.9">100</text><text class="ax" x="146" y="202.7" text-anchor="end">Meta Muse (US and Canada)</text><rect class="bar s1" x="152" y="187.2" width="3.3" height="21.5"/><text class="vl" x="159.3" y="201.7">10</text><text class="ax" x="146" y="235.6" text-anchor="end">Character.AI (monthly)</text><rect class="bar s1" x="152" y="220.1" width="6.5" height="21.5"/><text class="vl" x="162.5" y="234.6">20</text></svg><div class="cn">Weekly and monthly counts are different yardsticks; a weekly figure is the stricter one.</div></figure>

Full breakdowns: [ChatGPT and OpenAI](#i10-consumer-ai-companies~chatgpt-and-openai), [Gemini](#i10-consumer-ai-companies~gemini), [Claude](#i10-consumer-ai-companies~claude), [Perplexity](#i10-consumer-ai-companies~perplexity), [Meta AI](#i10-consumer-ai-companies~meta-ai) and [Character.AI](#i10-consumer-ai-companies~character-ai). [Short cards](#i10-consumer-ai-companies~short-cards) for 9 more.

### Rules and regulators

**The rules are splitting three ways: the EU sets calendars and labels, the US fights over who may regulate at all, and India chooses principles plus targeted rules on synthetic content, privacy and takedown speed.**

Status as of 9 Nov 2026. Anything the research could not confirm is marked <span class="badge unconfirmed">Unconfirmed</span>.

| Rule or case | Region | What changed in 24 months | Status | Source |
|---|---|---|---|---|
| EU AI Act, general-purpose models | EU | Obligations apply from 2 Aug 2025; Commission enforcement powers start 2 Aug 2026 | Live |[^38] |
| EU Digital Omnibus | EU | High-risk duties move to 2 Dec 2027 (Annex III) and 2 Aug 2028 (Annex I); nudifier ban from 2 Dec 2026 | In force, Jul 2026 |[^39] |
| Executive Order 14365 and White House framework | US federal | Task force to challenge state AI laws; legislative asks of 20 Mar 2026 | Not law; no preemption statute passed |[^40] |
| California SB 243 and SB 53 | US state | Companion-chatbot duties and frontier-model transparency, both from 1 Jan 2026 | Live |[^41][^42] |
| FTC 6(b) study of companion bots | US federal | Orders to seven firms incl. Alphabet, Meta, OpenAI, Snap, xAI, Character.AI, 11 Sep 2025 | Study open <span class="badge unconfirmed">Unconfirmed</span> |[^43] |
| IT Rules amendment on synthetic content | India | Visible labels and metadata; 3-hour takedown on orders; in force 20 Feb 2026 | Live |[^44] |
| DPDP Rules 2025 | India | Notified 13 Nov 2025; core duties from 13 May 2027 | Phased |[^45] |
| India AI Governance Guidelines | India | Principles, no standalone AI law, 5 Nov 2025 | Guidance |[^46] |
| CMA conduct requirements on Google | UK | Publisher opt-out from AI search features, 3 Jun 2026 | Announced |[^47] |
| China human-like interaction measures | China | Minors barred from virtual intimate-relationship services; effective 15 Jul 2026 | Live |[^48] |

Three groups. **Content and labelling** (EU Article 50, India's IT Rules, China) is about who made it. **Child safety** (SB 243, FTC, China, DPDP's children's rules) is about who is on the other end. **Competition and copyright** (Google remedies, CMA, CCI, the suits) is about who pays for inputs and who may distribute. India's competition regulator, the CCI, has so far issued a market study and not a case: it flags concentration across the AI stack and dependence on AWS, Google, Microsoft and Nvidia infrastructure[^49] (reported Oct 2025).

### The last 24 months

**Since Nov 2024 consumer AI went from a free-chat race to a business: ads and subscriptions now fund it, distribution deals decide who gets the next user, and the safety cases have turned into law.** Newest first. The company each move touches is in brackets. Dates are as reported.

- **2 Nov 2026 (Google, Amazon as Anthropic investors; OpenAI as rival).** Anthropic filed an amended S-1 with a proposed Nasdaq ticker of ANT and Q3 revenue of $17.0B. Press reports put the debut as soon as the week of 16 Nov and talk of a $1.5T to $2T value; those are reports, not a priced deal.[^50] <span class="badge unconfirmed">Unconfirmed</span>
- **28 Oct 2026 (Google).** The Gemini app passed 1 billion monthly users, up from 650M a year earlier. Alphabet Search and other revenue rose 12% to $63.35B in Q3, so AI answers have not yet cut the core line.[^51]
- **21 Oct 2026 (Meta).** Q3 revenue was $64.6B and 2026 capex guidance was $135B to $145B. Meta launched Muse and Muse Wonder, its first frontier model.[^52]
- **22 Oct 2026 (Meta, Amazon as retail rival).** Zuckerberg said over 10 million people in the US and Canada set up a Muse agent since 8 Sep, with shopping the top use and an average purchase above $200. Meta plans a fee when Muse completes a sale for a business.[^53]
- **21 Oct 2026 (OpenAI).** ChatGPT Ads reached 89 countries. OpenAI said more than 1.2 billion people use ChatGPT each week and over 100,000 advertisers have run campaigns.[^54]
- **13 Oct 2026 (Google).** Gemini 4 Argon went live for paid Gemini users and in AI Mode; Google gave no date for free users.[^55]
- **16 Sep 2026 (Amazon).** Alexa+ began an early-access rollout in India, free to all users, in Hindi and English.[^56]
- **14 Sep 2026 (Apple, Google).** Apple released Siri AI, powered by Apple Foundation Models built with Google and Gemini. Hindi is not on the supported-language list.[^57]
- **27 Aug 2026 (OpenAI; indirectly Flipkart, Razorpay, PhonePe).** OpenAI started ads on Free and Go in India with 50 brands and agencies WPP and Omnicom. Self-serve opened 4 Sep with a daily minimum of Rs 725.[^58][^59]
- **9 Aug 2026 (OpenAI, Perplexity, Google).** OpenAI discontinued the Atlas browser, nine months after launch, and moved agent browsing into the ChatGPT desktop app and a Chrome extension.[^60]
- **27 Jul 2026 (all).** The EU's AI Omnibus entered into force. It delays high-risk rules to 2 Dec 2027 but keeps transparency duties on the 2 Aug 2026 date.[^61]
- **24 Jul 2026 (OpenAI).** The Delhi High Court held in ANI v OpenAI that training on copyrighted news can be fair dealing in the public interest. This is a single-judge ruling; the research did not confirm an appeal.[^62] <span class="badge unconfirmed">Unconfirmed</span>
- **20 Jul 2026 (Anthropic, Google, Amazon).** A US judge approved Anthropic's $1.5B settlement with authors over books used for training, covering over 7 million books.[^63]
- **13 Jul 2026 (Anthropic).** Claude pricing was localised for India: Pro at Rs 2,000 a month billed annually and Max from Rs 11,999. India is 5.8% of Claude usage, the second-largest market.[^64]
- **28 May 2026 (Anthropic).** Series H of $65B at $965B post-money, above OpenAI's $852B.[^65]
- **31 Mar 2026 (OpenAI, Microsoft as investor).** OpenAI closed $122B at $852B post-money. It reported more than 900M weekly users, over 50M subscribers and $2B revenue a month.[^8]
- **4 Mar 2026 (OpenAI; Flipkart, Razorpay, PhonePe as agentic-checkout watchers).** OpenAI scaled back buying inside ChatGPT, which launched on 29 Sep 2025, after only about a dozen Shopify merchants went live.[^66]
- **10 and 16 Feb 2026 (Google, Meta, OpenAI).** India notified IT Rules amendments on synthetic media. The India AI Impact Summit ran 16 to 20 Feb, with Sarvam showing models.[^67][^68]
- **Jan to Feb 2026 (it sets the bar for Meta and Google image tools).** Ofcom (12 Jan), the European Commission (26 Jan) and Ireland's data regulator (17 Feb) opened probes into X over Grok sexual deepfakes.[^69][^70]
- **20 Jan 2026 (OpenAI).** OpenAI rolled out age prediction, with parental controls for quiet hours, memory and distress alerts.[^71]
- **16 Jan 2026 (OpenAI).** OpenAI took ChatGPT Go, $8 in the US, to every market and said it would test ads on Free and Go.[^72]
- **12 Jan 2026 (Apple, Google).** Apple and Google announced a multi-year deal: Apple's next models are based on Gemini.[^73]
- **Jan 2026 (Google).** Character.AI and Google agreed to settle the Garcia teen-suicide suit and cases in Colorado, Texas and New York. Character.AI had banned under-18 open-ended chat in late Nov 2025.[^74][^75]
- **1 Jan 2026 and 11 Dec 2025 (all).** California SB 53 and SB 243 (companion chatbots) took effect, and a US executive order set up an AI Litigation Task Force against state laws.[^76]
- **27 and 30 Oct 2025 (OpenAI, Google).** ChatGPT Go was made free for a year in India, and Google offered Jio users 18 months of Gemini Pro.[^58][^77]
- **Aug 2025 (OpenAI, Microsoft).** GPT-5 replaced older models and users forced the return of GPT-4o within days. Raine v OpenAI, the teen-suicide suit, was filed on 26 Aug.[^78][^79]

### India versus global

**India is the second-largest market for Claude and a top market for ChatGPT, Gemini and Perplexity, but it is a free-tier, price-sensitive market where the bundle decides the winner.** Four differences matter for a PM.

**Scale without wallets.** OpenAI said in Feb 2026 that India has over 100M weekly ChatGPT users, and in Aug 2026 that weekly users had doubled year on year.[^58][^59] OpenAI's own global base is thin on payers: over 50M subscribers against over 900M weekly users, about 5.6% (calculated).[^8] That is why ads reached India about seven months after the US test began (calculated, from the eight-month mark in OpenAI's 21 Oct post).

**The telecom bundle is the distribution channel.** Perplexity gave 360M Airtel customers 12 months of Pro from July 2025 and closed redemptions in Jan 2026. Its India monthly users peaked near 22M in Oct 2025 and were nearly 14M by Jul 2026.[^80] Google gave Jio users up to 18 months of Gemini Pro, priced at Rs 1,950 a month, a value of Rs 35,100.[^81][^77] The Perplexity curve is the warning: free-year users drop when the offer ends.

**Local pricing has started.** Claude Pro is Rs 2,000 a month on annual billing against $17 in the US.[^64] The ChatGPT India ad floor is Rs 725 a day.[^58]

**Language and voice lag.** Siri AI lists no Indian language, while Alexa+ launched in India in Hindi and English.[^57][^56] the research did not find a sourced share of ChatGPT or Gemini use in Tier 2 and 3 cities or in Indian languages. <span class="badge unconfirmed">Unconfirmed</span>

**Rules differ.** India requires labels on realistic synthetic media and faster takedowns.[^67] Its courts have so far leaned towards AI training.[^62] The EU and US lean the other way on child safety and copyright payouts. DPDP Rules and the India AI governance guidelines are not covered here: <span class="badge unconfirmed">Unconfirmed</span>.

### Open fights and where moats are real or weak

**Distribution and habit are real moats; model quality is not, because the lead changes every few months.** Six fights decide the next two years.

1. **Assistant for the open web: ChatGPT versus Gemini.** ChatGPT leads on reach, at over 1.2B weekly users.[^54] Gemini is catching up with 1B monthly users and Android, Chrome, Search and Siri as free doors.[^51] Comscore put Gemini at 30% of US prompt volume in Jun 2026 against 17% in Jan, with ChatGPT down from 70% to 50%; the panel is undisclosed, so treat it as a signal.[^51] Moat: real for Google (distribution), partly real for ChatGPT (habit, memory), weak on model quality.
2. **Ads versus subscriptions.** OpenAI said its ads pilot passed $100M in annualised revenue in under six weeks.[^8] Anthropic gets about 70% to 75% of revenue from pay-per-token API and coding use, not ads.[^50] The test is whether ads change answers; OpenAI says they do not.[^82]
3. **Agents and checkout.** OpenAI's in-chat checkout shrank to discovery, and Atlas closed.[^66][^60] Google published its Universal Commerce Protocol as an open standard, and Meta's Muse took payments through Stripe.[^83][^53] Moat: weak for any single agent; the owner of the payment and merchant relationship holds it.
4. **Defaults and bundles.** Apple chose Gemini for Siri, and telecoms bundle assistants in India.[^73] This favours whoever pays for placement.
5. **Content rights.** Anthropic paid $1.5B, while an Indian court found for OpenAI on training.[^63][^62] Cost is a one-off in the US and an open question elsewhere.
6. **Compute.** OpenAI's round listed cloud and chip partners across Microsoft, Oracle, AWS, CoreWeave, Google Cloud, Nvidia, AMD and others.[^8] Meta guided 2026 capex of $135B to $145B.[^52] Scale is a real moat only for those who can fund it.

### What PMs in this industry worry about

**The recurring worry is trust: one bad answer, one teen incident or one ad next to the wrong answer costs more than a feature gains.** Seven concerns come up in every team.

- **Teen and mental-health harm.** Raine v OpenAI, filed Aug 2025, is ongoing, and state attorneys general have written to Congress citing it.[^79][^84] A New Mexico court's Aug 2026 judgment records findings that Meta's engagement features harmed teenagers.[^85]
- **Model-switch backlash.** Users forced GPT-4o back within days of GPT-5.[^78] Retiring a model is a product change with emotional users.
- **Ads and answer integrity.** Ads sit below the answer and are kept away from mental health and politics.[^59]
- **Deepfakes and abuse.** Grok drew three regulator probes in five weeks (calculated, 12 Jan to 17 Feb).[^69][^70]
- **Cost per user.** Free users cost compute; Meta's Q3 2026 operating margin fell to 20% from 40% as costs rose 68%. Much of that is a one-off US$9.89 billion teen-harm legal charge; without it the margin would be about 35% (calculated).[^52]
- **Churn after promotions.** Perplexity's India users fell by about a third from peak to Jul 2026 (calculated here: 22M to 14M).[^80]
- **Hallucination and sycophancy.** No sourced 2026 rate was found; treat any figure you quote as <span class="badge unconfirmed">Unconfirmed</span>.

### Metrics that matter

**The north star is weekly users who complete a task they would otherwise do elsewhere; the money checks are paid conversion and revenue per user.** The tree below covers a consumer assistant like ChatGPT or Gemini.

```diagram
type: tree
title: Driver tree, consumer AI assistant to revenue and trust
tree: |
  Revenue per quarter
    Subscription revenue
      Weekly active users
        New users (search, defaults, bundles, referrals)
        Retained users (day-7 and day-30 return, memory, habit)
      Paid conversion (free to Go, Plus, Pro)
      Churn and plan mix
    Ad revenue
      Ad-eligible sessions (adult, logged in, commercial intent)
      Ad load and click rate
      Price per click and advertiser count
    Guardrails
      Cost to serve per active user
      Safety flags and teen-harm incidents per million sessions
      Answer quality (ratings, thumbs-down, refusals)
      Ad complaints and opt-outs
```

Define weekly users carefully. OpenAI reports weekly users and Alphabet reports monthly users, so the headline counts do not compare.[^54][^51] Paid share is the second check: over 50M subscribers on over 900M weekly users in Mar 2026.[^8]

<figure class="chart"><figcaption><b>Gemini app monthly active users, Oct 2025 to Oct 2026</b> <em>million users</em><span class="cs"> Gemini app monthly active users as reported by Alphabet: 650M a year before the Oct 2026 report, more than 750M on 4 Feb 2026, 950M in the Q2 report (Jul 2026), and 1 billion on 28 Oct 2026. The Feb point is a floor ('more than 750M'). As of 28 Oct 2026.[^51]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Gemini app monthly active users, Oct 2025 to Oct 2026 (million users)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">250</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">500</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">750</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1,000</text><text class="ax" x="52.0" y="264" text-anchor="middle">Oct 2025</text><text class="ax" x="255.3" y="264" text-anchor="middle">Feb 2026</text><text class="ax" x="458.7" y="264" text-anchor="middle">Jul 2026</text><text class="ax" x="662.0" y="264" text-anchor="middle">Oct 2026</text><polyline class="ln s1" fill="none" points="52.0,98.5 255.3,75.5 458.7,29.5 662.0,18.0"/><circle class="dot s1" cx="662.0" cy="18.0" r="3.5"/><text class="vl" x="656.0" y="10.0" text-anchor="end">1,000</text></svg><div class="cn">Growth of about 54% in 12 months (calculated). ChatGPT reports weekly users, a different metric, so the two lines are not comparable.</div></figure>

Cost is the third check. A press summary of internal documents put OpenAI's Q1 2026 gross margin at 39%, up from 33% in 2025; the research could not confirm it from a primary source.[^86] <span class="badge unconfirmed">Unconfirmed</span> Use the idea, not the number: a free user is a cost, an ad or a paid plan is the offset.

### Strategic questions the industry faces

1. How would you design ads in an AI assistant so users still trust the answer?
2. Free-for-a-year bundles in India are ending: how do you keep the users who matter?
3. Gemini counts monthly users and ChatGPT counts weekly users: which north star would you set for Gemini?
4. Should OpenAI rebuild in-chat checkout or stay a discovery layer?
5. Why was the Atlas browser discontinued after nine months, and what does it mean for Comet?
6. After the under-18 ban, how should a companion app serve teens safely?
7. Estimate the yearly ad revenue ChatGPT could earn in India.
8. How should Perplexity regain India growth after the Airtel offer ended?

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. Ads in an AI assistant without losing trust (design).**
- *Way in.* The risk is the user believing the answer was bought. Stance: separate ads from answers and keep sensitive topics ad-free.
- *Breaks down with.* Trust loop: ad shown, user reaction, answer rating after ad.

**Q2. Keeping Indian users when free years end (pricing).**
- *Way in.* Value, cost, competitor, test. Stance: convert the heavy users and let casual users move to the ad tier.
- *Breaks down with.* Retained revenue = users x share kept x price paid.

**Q3. North star for Gemini (metrics).**
- *Way in.* Gemini has reach; the gap is depth. Pick a weekly task metric, not monthly users.
- *Breaks down with.* Weekly task users = weekly users x task completion rate.

**Q4. Rebuild checkout or stay a discovery layer (strategy).**
- *Way in.* Options, criteria, pick. Stay discovery and use merchants' own checkout, with a protocol bet.
- *Breaks down with.* Value per shopping session = ad click value + commission share.

**Q5. Why Atlas closed (RCA).**
- *Way in.* Clarify what failed: product, adoption or strategy. Test adoption first.
- *Breaks down with.* Browser adoption = reach x trial x week-4 retention, against switching cost.

**Q6. A safe companion app for teens (design).**
- *Way in.* The law and lawsuits make unsafe design costly. Stance: age-gate, narrow the use and involve parents.
- *Breaks down with.* Safety funnel: age signal, mode limits, distress detection, parent alert.

**Q7. Yearly ChatGPT ad revenue in India (estimation).**
- *Way in.* Tree, inputs labelled, sum, sanity check.
- *Breaks down with.* Revenue = weekly users x eligible share x revenue per user.

**Q8. Perplexity India growth after the Airtel year (GTM).**
- *Way in.* Wedge, supply, demand, expand, measure. The wedge should be a use Google does badly, not a free plan.
- *Breaks down with.* Growth = new users x week-4 retention x paid share.

### Feature and product stack {fold}

**Every consumer AI product ships the same fifteen features, and the strategy is in which ones a company gives away, charges for or avoids.** Each line gives who moved first, a number with a date, and the PM question. Numbers are the companies' own unless marked.

- **Chat.** ChatGPT is the reference: 1.2 billion weekly users on 29 Sep 2026.[^87] Gemini app reached one billion monthly users on 28 Oct 2026.[^51] PM question: weekly and monthly users are different units, so which one is your north star?
- **Voice.** Gemini Live, ChatGPT voice, Meta's Muse voice and video chat (announced 24 Sep 2026) and Sarvam's voice stack for 22 Indian languages compete here.[^88][^89] PM question: how do you age-check and safety-test a channel where text filters do not apply? The NYAG voice-mode test shows the risk.
- **Memory and personalisation.** OpenAI pitches Go on improved memory. Apple's Siri AI draws on personal context across messages, email and photos.[^57] PM question: memory raises retention and switching cost, but who owns it, and can a user move it?
- **Projects and workspaces.** Folder-like spaces with files and instructions, strongest in Claude and ChatGPT. A search turned up no dated launch number <span class="badge unconfirmed">Unconfirmed</span>. PM question: is a project a power-user feature or the first step to a team product?
- **Search and deep research.** Google AI Mode passed one billion monthly users (Jul 2026) and AI Overviews 2.5 billion (May 2026).[^90] Perplexity built its brand here. PM question: when the answer is on the page, what happens to publisher clicks?
- **Agents and computer use.** Google ended Project Mariner on 4 May 2026 and moved the tech into Gemini Agent and AI Mode.[^60] Meta's Muse personal agent passed 10 million setups in about six weeks in the US and Canada, per its CEO on the Q3 call (reported).[^88] PM question: what is the approval step before an agent spends money?
- **Browsers.** OpenAI discontinued the Atlas browser on 9 Aug 2026 and folded it into the ChatGPT desktop app plus a Chrome extension. Claude in Chrome shows 21 million users (Chrome Web Store, 4 Nov 2026, single source <span class="badge unconfirmed">Unconfirmed</span>). Perplexity Comet is free; Chrome holds 66% global share (Statcounter, Sep 2026).[^60] PM question: why did a standalone browser lose to an extension?
- **Shopping and checkout.** OpenAI launched Instant Checkout with Stripe on 29 Sep 2025 for US Etsy sellers.[^25] By March 2026 it moved to discovery with merchant-run checkout, after about a dozen Shopify merchants went live, and Walmart reported in-chat purchases converting at one-third the rate of click-outs (single source <span class="badge unconfirmed">Unconfirmed</span>).[^26] Google and Shopify launched UCP on 11 Jan 2026, endorsed by Flipkart among 20-plus firms.[^26] Meta says shopping is the top Muse use, with purchases averaging over $200 (reported, snippet only <span class="badge unconfirmed">Unconfirmed</span>).[^91] PM question: who is merchant of record when the agent buys?
- **Image and video.** Google counts over 50 billion Nano Banana images (19 May 2026) and a 40% rise in daily video creators in the Gemini app (22 Jul 2026).[^90] Meta launched Muse Image on 7 Jul 2026 and withdrew the Instagram mention feature three days later.[^88] PM question: what is the cost of a video clip against a month of Plus?
- **Study modes.** ChatGPT study mode launched 29 Jul 2025; Gemini Guided Learning followed on 6 Aug 2025; Claude's learning mode began in education plans in April 2025. These dates come from a secondary roundup <span class="badge unconfirmed">Unconfirmed</span>. PM question: a tutor that refuses to give the answer loses to one that does, so how do you measure learning?
- **Health.** OpenAI launched ChatGPT Health, where users connect records and wellness apps, saying hundreds of millions ask health questions each week.[^92] Anthropic followed with health-record sharing for Claude in Jan 2026.[^93] PM question: what is the line between information and advice, and who bears liability? Records fall outside HIPAA in the US, per one privacy analyst <span class="badge unconfirmed">Unconfirmed</span>.
- **Group chats.** OpenAI added shared conversations; a search turned up no dated number <span class="badge unconfirmed">Unconfirmed</span>. PM question: does a shared thread make the product social or just noisy?
- **Companions and characters.** Character.AI banned open-ended chat for under-18s from Oct 2025 and filed for bankruptcy protection in Oct 2026; New York's attorney general says it has over 20 million monthly users, including over two million self-declared minors.[^94] Google and Character.AI agreed to settle family suits in Jan 2026, and the under-18 chat ban dates from Oct 2025.[^95] PM question: engagement and harm are the same graph here, so which guardrail metric blocks a launch?
- **Ads.** OpenAI began a US test on 9 or 10 Feb 2026 for Free and Go, and reached $1B annualised ad revenue in under 200 days across 40-plus countries (31 Aug 2026).[^87][^96] Plus and Pro stay ad-free, and under-18 accounts see none. Ad CPMs fell from about $60 to about $25 in ten weeks.[^97] PM question: how do you keep answers independent of advertisers? (Ad machinery is the [ad tech](#i15-adtech-martech) brief.)
- **Apps and connectors.** Third-party apps inside the assistant and protocols such as MCP make the assistant a front door. a16z notes 127 launches from Anthropic, Google and OpenAI in six months.[^98] PM question: do you want to be the shelf or the shop?
- **Copilot and Grok.** Microsoft's consumer line is thin in public data: its FY27 Q1 release reports Microsoft 365 consumer cloud revenue up 17%, not Copilot users.[^99] Grok is in a16z's top-50 lists and launched a bot for prosumers, with no user figure given.[^98] PM question: what does a distribution-rich player do when its assistant has no stand-alone pull?

### Who the platform serves {fold}

**Usage is young, student-heavy and rising in India, and each segment brings its own harm to design against.** Figures are survey or company data with the date shown.

- **Kids and teens.** In the US, 54% of teens used chatbots for schoolwork, 12% for emotional support and about three in ten use them daily (survey 25 Sep to 9 Oct 2025).[^100] Risk: companion dependence and unsafe advice. Character.AI reports over two million self-declared minors.[^94] India angle: a search turned up no Indian teen survey <span class="badge unconfirmed">Unconfirmed</span>.
- **Gen Z and young adults.** 61% of US adults aged 18 to 29 use ChatGPT, and nearly half of adult messages came from under-26s in the NBER study.[^87] India: Altman said 18 to 24-year-olds are nearly half of ChatGPT use in India.[^101] Unmet need: cheap plans that survive exam season.
- **Seniors.** 19% of US adults 65 and over use ChatGPT, against 61% of the youngest group.[^87] Risk: scams and voice clones. Need: voice-first, large text, a trusted family contact. India: no public data <span class="badge unconfirmed">Unconfirmed</span>.
- **Women.** More than half of ChatGPT weekly users had typically female first names in the NBER sample.[^87] Risk: deepfake abuse and health advice quality. India split is unpublished <span class="badge unconfirmed">Unconfirmed</span>.
- **Students.** India has the largest number of ChatGPT student users anywhere, per Altman.[^101] Need: study modes that teach, not answer, and exam-prep in regional languages.
- **Professionals.** About 70% of consumer ChatGPT queries were not work-related by July 2025, with non-work share rising from 53% to 73% in a year (NBER, consumer plans only).[^87] So the consumer app is mostly life admin. Risk: confidential data pasted into a free plan.
- **Developers as consumers.** OpenAI said Codex had over 2 million weekly users (31 Mar 2026), and a16z says power spenders skew to automation and coding tools; the top 1% of payers spend $903 a month on average.[^87][^98] They tolerate rate limits least, as the Pro 200 usage-cut reversal showed.[^96]
- **Rural and Tier 2 and 3.** Not measured publicly. Appfigures counted 29 million ChatGPT downloads in India in the 90 days to Aug 2025, but only $3.6M of in-app spend.[^22] (Calculated: about 12 US cents a download.) Need: low data use, UPI billing, telecom bundles.
- **Non-English and voice-first.** Sarvam targets 22 Indian languages; its speech stack supports code-switching between Hindi and English.[^89] Need: accuracy on dialect and noisy audio. No Indian-language share of ChatGPT use is published <span class="badge unconfirmed">Unconfirmed</span>.
- **Accessibility.** Voice, image description and summarisation help blind, low-vision and dyslexic users (assumption, no source). Risk: confident errors read aloud with no way to check.

### Model P&Ls {fold}

**Four models cover consumer AI: a freemium chatbot, an answer engine, a companion app and an assistant bundled inside a larger platform; in all four, compute is the biggest cost and who pays for it decides who survives.** All four are representative per-user P&Ls, not company accounts. Press leaks and assumptions are labelled in each table.

Unit statements are given under each model. All figures are per unit per year, and every table row says whether it rests on a source or on an assumption.

#### Model 1: Freemium chatbot subscription (proxy: OpenAI ChatGPT; unit: one weekly active user per year, blended free and paid)

**A freemium chatbot earns its money from about 6 in 100 users and spends most of it serving the other 94, so the P&L is decided by inference cost per user and by how much training spend sits on top: on FY2025 numbers ChatGPT booked about $21 per weekly user, paid about $13 of it to serve answers, and lost about $33 per user after research and marketing.**

Unit: one weekly active user (WAU) for one year, blended across free and paid. Base: OpenAI's FY2025 booked revenue of $13.07B and the cost lines in the leaked audited accounts that the Financial Times is reported to have verified; OpenAI has not published them, so treat every leaked line as <span class="badge unconfirmed">Unconfirmed</span>[^102]. The average number of weekly users in 2025 is not disclosed. This model uses 625M (assumption: a straight line from about 400M in early 2025 to about 850M at year end, anchored on the 800M OpenAI cited in Oct 2025[^103] and 900M in Feb 2026[^8]). Shares are percent of FY2025 revenue. The $38.5B net loss in the same leak includes a $41.55B non-operating charge from the for-profit conversion, so the operating loss is the line to use[^102].

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Consumer subscriptions | $14.6 | 70.0% | Payers x blended price x months; payers are about 6% of weekly users (calculated, below) | About 70% of revenue came from consumer subscriptions, Oct 2025[^103]; applied to FY2025 revenue and divided by 625M users, calculated |
| Enterprise and API | $6.3 | 30.0% | Business seats plus tokens billed to developers | The other 30% in the same report[^103]; enterprise was over 40% by Mar 2026[^8] |
| **Revenue** | **$20.9** | **100%** | Sum of the two lines | $13.07B booked, FY2025[^102]; per user is calculated |
| Inference compute | $13.4 | 64.3% | Prompts per user x tokens per prompt x cost per token; free users add cost and no revenue | $8.4B in 2025, a Sacra estimate, <span class="badge unconfirmed">Unconfirmed</span>[^3]; per user is calculated |
| Other cost of revenue | $0.6 | 2.7% | App-store and payment fees, trust and safety, support | assumption: balancing line to the 33% gross margin Sacra reports[^3] |
| **Gross profit** | **$6.9** | **33.0%** | Revenue minus the two cost lines | 33% in 2025[^3]; Breakingviews put it "closer to 40%" in Oct 2025[^103] |
| Research and development | $30.7 | 146.7% | Training runs, research pay, compute for experiments; fixed per model generation | $19.18B, FY2025[^102]; per user is calculated |
| Sales and marketing | $9.2 | 43.8% | Brand, partnerships, enterprise sales, promos | $5.73B, FY2025[^102]; per user is calculated |
| G&A and other | $0.5 | 2.5% | Corporate, legal, finance | assumption: balancing line so the total matches the reported operating loss |
| **Operating loss** | **-$33.5** | **-160.1%** | Gross profit minus the three lines above | $20.92B operating loss, FY2025[^102] |

<figure class="chart"><figcaption><b>ChatGPT: one weekly active user, one year ($ per WAU)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. FY2025 booked revenue and costs over an assumed 625M average weekly users, as of 9 Nov 2026. Press-leaked accounts, <span class="badge unconfirmed">Unconfirmed</span>. Anchors:[^102][^103][^3]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="ChatGPT: one weekly active user, one year ($ per WAU) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-45.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">-30.0</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">-15.0</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">15.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">30.0</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4" stroke-width="1.5"/><rect class="bar s3" x="60.5" y="66.5" width="43.9" height="45.9"/><text class="vl" x="82.5" y="62.5" text-anchor="middle">14.6</text><text class="ax" x="86.5" y="268" text-anchor="end" transform="rotate(-35 86.5 268)">Consumer subscriptions</text><rect class="bar s3" x="121.5" y="46.6" width="43.9" height="19.8"/><text class="vl" x="143.5" y="42.6" text-anchor="middle">6.3</text><text class="ax" x="147.5" y="268" text-anchor="end" transform="rotate(-35 147.5 268)">Enterprise and API</text><rect class="bar s1" x="182.5" y="46.6" width="43.9" height="65.8"/><text class="vl" x="204.5" y="42.6" text-anchor="middle">20.9</text><text class="ax" x="208.5" y="268" text-anchor="end" transform="rotate(-35 208.5 268)">Revenue</text><rect class="bar s2" x="243.5" y="46.6" width="43.9" height="42.2"/><text class="vl" x="265.5" y="42.6" text-anchor="middle">-13.4</text><text class="ax" x="269.5" y="268" text-anchor="end" transform="rotate(-35 269.5 268)">Inference compute</text><rect class="bar s2" x="304.5" y="88.8" width="43.9" height="1.9"/><text class="vl" x="326.5" y="84.8" text-anchor="middle">-0.6</text><text class="ax" x="330.5" y="268" text-anchor="end" transform="rotate(-35 330.5 268)">Other cost of revenue</text><rect class="bar s1" x="365.5" y="90.7" width="43.9" height="21.7"/><text class="vl" x="387.5" y="86.7" text-anchor="middle">6.9</text><text class="ax" x="391.5" y="268" text-anchor="end" transform="rotate(-35 391.5 268)">Gross profit</text><rect class="bar s2" x="426.5" y="90.7" width="43.9" height="96.6"/><text class="vl" x="448.5" y="86.7" text-anchor="middle">-30.7</text><text class="ax" x="452.5" y="268" text-anchor="end" transform="rotate(-35 452.5 268)">R&amp;D</text><rect class="bar s2" x="487.5" y="187.3" width="43.9" height="28.9"/><text class="vl" x="509.5" y="183.3" text-anchor="middle">-9.2</text><text class="ax" x="513.5" y="268" text-anchor="end" transform="rotate(-35 513.5 268)">Sales and marketing</text><rect class="bar s2" x="548.5" y="216.2" width="43.9" height="1.6"/><text class="vl" x="570.5" y="212.2" text-anchor="middle">-0.5</text><text class="ax" x="574.5" y="268" text-anchor="end" transform="rotate(-35 574.5 268)">G&amp;A and other</text><rect class="bar s1" x="609.5" y="112.4" width="43.9" height="105.4"/><text class="vl" x="631.5" y="108.4" text-anchor="middle">-33.5</text><text class="ax" x="635.5" y="268" text-anchor="end" transform="rotate(-35 635.5 268)">Operating loss</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Each subtotal equals the sum above it (checked with a script on the rounded figures). Two cross-checks. First, payers: $9.15B of consumer revenue over an assumed 40M average payers is about $229 a year, or $19 a month (calculated; assumption on 40M, between about 35M in Jul 2025[^104] and over 50M in Feb 2026[^8]), which sits close to the $20 Plus price[^104]. Second, inference: $13.4 per user against $14.6 of subscription revenue matches Breakingviews' remark that the 5% or so of users who pay cover the compute for everyone and little more[^103].

Where 2026 stands. OpenAI said it was making $2B of revenue a month on 31 Mar 2026, with enterprise over 40% of revenue and due to reach parity with consumer by the end of 2026[^8]. ChatGPT reached 1.2B weekly users on 29 Sep 2026[^105]. Press reports of booked revenue of $5.7B in Q1 and $6.7B in Q2 2026, and a Q1 operating loss of $9.3B (about -163% of revenue, calculated), say the loss ratio has not moved much; these are reported, not confirmed by OpenAI <span class="badge unconfirmed">Unconfirmed</span>[^106]. A reported internal forecast of about $36B of 2026 revenue also needs a premium check <span class="badge unconfirmed">Unconfirmed</span>[^106].

**Cost and revenue functions.**
- Consumer revenue per WAU = payer share x blended revenue per payer x 12 + ads per WAU. With 40M payers on 625M users (6.4%) and $229 a payer, that is $14.6 (calculated). The break-even payer share on inference alone = inference cost per WAU / revenue per payer = 13.4 / 229 = 5.9% (calculated), almost exactly the actual 6.4%.
- Inference cost per WAU = prompts per week x 52 x tokens per prompt x cost per token. It is variable with use, so a free user who prompts a lot costs more than a payer who barely uses the app. Cost per token falls with better chips and algorithms, which OpenAI says lowers the cost of delivery[^8], but reasoning, image and agent use raise tokens per prompt, so cost per user need not fall.
- R&D and training are fixed per model generation: spreading $19.18B over more users cuts the per-user line, so the lever is user growth and longer model life, not cost per token.
- Ads add revenue per free user and no new inference: $1B annualised in under 200 days on over 1B weekly users is about $0.8 per user, against $14.6 of subscription revenue (calculated)[^107].

**Where it leaks.**
- **Free users who prompt heavily** (inference line; OpenAI, which pays for the compute): about 94% of weekly users pay nothing, and the free tier now carries ads to recover cost[^107].
- **Flat-price plans used by heavy agents** (inference line; OpenAI): ChatGPT plan allowances can now be spent inside 16 partner tools, and a new Pro 500 tier gives 25 times the Plus allowance[^105]. A flat fee meets uncapped usage.
- **Training spend that does not scale with users** (R&D line; shareholders): R&D was 147% of revenue in FY2025[^102].
- **Price-sensitive markets** (revenue per payer; Indian users): ChatGPT Go was made free for a year for India users, trading near-term revenue for habit[^108].
- **Partner dependence** (cost of revenue; OpenAI): the leak lists $6.047B of cost-of-revenue charges paid to Microsoft in 2025, of the same order as the whole inference estimate <span class="badge unconfirmed">Unconfirmed</span>[^102]. Microsoft holds about 27% on an as-converted basis[^109].

**Probe in a case.**
- Inference line: ask for tokens per weekly user split by free and paid, and by feature (chat, reasoning, image, voice, agent). Which feature drives the cost, and can free users be routed to a cheaper model?
- Revenue per payer: ask the plan mix (Go, Plus, Pro) and country mix. A $229 average hides $8 and $200 plans, and a free year in India.
- Payer share: what moves it by one point (a usage cap, a feature gate, memory)? One point on 1B users is 10M payers, about $2.3B a year at $229 (calculated).
- Ads: compare ad revenue per free user with inference cost per free user. The gap is the real test, not the run rate.
- R&D line: how much is training for the next model versus products for consumers, and what happens to churn if the model cycle slows?
- Mix shift: if enterprise reaches parity with consumer, where does the next GPU go, and does consumer get rationed?

#### Model 2: Answer engine (proxy: Perplexity; unit: one monthly active user per year)

**An answer engine that skips ads has to live on subscriptions and agent credits, and its margin is whatever is left after paying for search, models and publishers: at about $7.5 of annualised revenue per monthly user, a reported 60% gross margin leaves about $4 before sales and research, and the open question is whether that covers growth spending.**

Unit: one monthly active user (MAU) for one year, at the August 2026 run rate. Base: annualised revenue of more than $750M, up from under $250M at the start of 2026, reported by The Information and carried by Reuters[^110], over 100M monthly users across all products, a company claim that the research could only find second-hand <span class="badge unconfirmed">Unconfirmed</span>[^111]. This is a run rate, not an income statement, and Perplexity has not published costs. Independent counts are much lower: Similarweb put the mobile app at 37.9M monthly users in Feb 2026, and web visits peaked at 219M a month in Oct 2025 and have fallen since[^112]. On the app count, revenue per user would be $19.7 (calculated), but that counts all revenue over app users only, so it overstates. Shares are percent of annualised revenue.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Subscriptions | $3.4 | 45.3% | Payers x price x 12; Pro is $20 and Max $200 a month | assumption: 45% of revenue; the split is not disclosed; prices from[^111] |
| Agent usage and enterprise | $4.1 | 54.7% | Credits used by Perplexity Computer, plus enterprise seats | assumption: balance; revenue rose 50% in a month after Computer launched with usage-based credits, and "tens of thousands" of firms are customers[^112] |
| **Revenue** | **$7.5** | **100%** | Sum of the two lines | More than $750M over 100M users, Aug 2026 (calculated)[^110] |
| Model and cloud compute | $2.6 | 34.7% | Searches and tokens per user x cost per call; heavy for Deep Research and agents | assumption: sized so cost of revenue is about 40%, in line with a reported 60% gross margin <span class="badge unconfirmed">Unconfirmed</span> (see text) |
| Store and payment fees | $0.4 | 5.0% | App-store and card fees on subscriptions | assumption: 5% of revenue |
| Publisher payouts | $0.4 | 5.7% | Share of Comet Plus revenue and the early-partner pool | $42.5M pool over 100M users, treated as one year (calculated)[^113]; assumption that the pool is annual |
| **Gross profit after payouts** | **$4.1** | **54.7%** | Revenue minus the three cost lines | Calculated from the lines above |
| Sales and free promos | $1.9 | 25.3% | Telecom bundles, free-year offers, brand | assumption; Airtel gave 12 months of Pro free to its 360M customers[^108] |
| Research and people | $3.0 | 40.0% | Engineering, own models, index | assumption |
| G&A | $0.4 | 5.3% | Corporate, legal (including copyright suits) | assumption |
| **Operating result** | **-$1.2** | **-16.0%** | Gross profit minus the three lines above | assumption: no operating result has been published; this is a plausible shape, not a reported number |

<figure class="chart"><figcaption><b>Perplexity: one monthly active user, one year ($ per MAU)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Annualised revenue over a claimed 100M monthly users, as of Aug 2026; most cost lines are assumptions. Anchors:[^110][^113][^111]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Perplexity: one monthly active user, one year ($ per MAU) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-2.5</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">2.5</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">5.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">7.5</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0" stroke-width="1.5"/><rect class="bar s3" x="59.8" y="114.8" width="39.9" height="80.2"/><text class="vl" x="79.7" y="110.8" text-anchor="middle">3.4</text><text class="ax" x="83.7" y="268" text-anchor="end" transform="rotate(-35 83.7 268)">Subscriptions</text><rect class="bar s3" x="115.2" y="18.0" width="39.9" height="96.8"/><text class="vl" x="135.2" y="14.0" text-anchor="middle">4.1</text><text class="ax" x="139.2" y="268" text-anchor="end" transform="rotate(-35 139.2 268)">Agent usage and enterprise</text><rect class="bar s1" x="170.7" y="18.0" width="39.9" height="177.0"/><text class="vl" x="190.6" y="14.0" text-anchor="middle">7.5</text><text class="ax" x="194.6" y="268" text-anchor="end" transform="rotate(-35 194.6 268)">Revenue</text><rect class="bar s2" x="226.1" y="18.0" width="39.9" height="61.4"/><text class="vl" x="246.1" y="14.0" text-anchor="middle">-2.6</text><text class="ax" x="250.1" y="268" text-anchor="end" transform="rotate(-35 250.1 268)">Model and cloud compute</text><rect class="bar s2" x="281.6" y="79.4" width="39.9" height="9.4"/><text class="vl" x="301.5" y="75.4" text-anchor="middle">-0.4</text><text class="ax" x="305.5" y="268" text-anchor="end" transform="rotate(-35 305.5 268)">Store and payment fees</text><rect class="bar s2" x="337.0" y="88.8" width="39.9" height="9.4"/><text class="vl" x="357.0" y="84.8" text-anchor="middle">-0.4</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Publisher payouts</text><rect class="bar s1" x="392.5" y="98.2" width="39.9" height="96.8"/><text class="vl" x="412.5" y="94.2" text-anchor="middle">4.1</text><text class="ax" x="416.5" y="268" text-anchor="end" transform="rotate(-35 416.5 268)">Gross profit after payouts</text><rect class="bar s2" x="447.9" y="98.2" width="39.9" height="44.8"/><text class="vl" x="467.9" y="94.2" text-anchor="middle">-1.9</text><text class="ax" x="471.9" y="268" text-anchor="end" transform="rotate(-35 471.9 268)">Sales and free promos</text><rect class="bar s2" x="503.4" y="143.1" width="39.9" height="70.8"/><text class="vl" x="523.4" y="139.1" text-anchor="middle">-3.0</text><text class="ax" x="527.4" y="268" text-anchor="end" transform="rotate(-35 527.4 268)">R&amp;D and people</text><rect class="bar s2" x="558.9" y="213.9" width="39.9" height="9.4"/><text class="vl" x="578.8" y="209.9" text-anchor="middle">-0.4</text><text class="ax" x="582.8" y="268" text-anchor="end" transform="rotate(-35 582.8 268)">G&amp;A</text><rect class="bar s1" x="614.3" y="195.0" width="39.9" height="28.3"/><text class="vl" x="634.3" y="191.0" text-anchor="middle">-1.2</text><text class="ax" x="638.3" y="268" text-anchor="end" transform="rotate(-35 638.3 268)">Operating result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Each subtotal equals the sum above it (checked with a script). Only three lines rest on a source: revenue, the publisher pool and the 80/20 rule. The 60% gross margin is a headline on a paywalled The Information newsletter that the research could see but not read, so its date and basis need a premium check <span class="badge unconfirmed">Unconfirmed</span>. The same outlet reportedly counted Perplexity's 2024 spend at AWS, Anthropic and OpenAI at 164% of its 2024 revenue, which was only seen second-hand <span class="badge unconfirmed">Unconfirmed</span>, so margin has improved a lot or the 60% figure is narrower than it looks.

**Cost and revenue functions.**
- Revenue per MAU = paid share x price x 12 + agent credits per user + enterprise revenue per user. If all $750M came from $20 Pro plans, payers would be about 3.1M, or 3.1% of 100M users (calculated); the true mix has Max, enterprise and Computer, so paid share is probably lower.
- Cost per answer = search and retrieval calls + model tokens, on own and rented models. It is variable with queries and steepest for Deep Research and agents, which is why agent work moved to credits in Feb 2026[^112].
- Publisher cost: on Comet Plus at $5 a month, Perplexity keeps 20% to cover compute and passes 80% to publishers, so it keeps $12 and publishers get $48 of a $60 year (calculated). Pro and Max include Comet Plus free[^113].
- Fixed versus variable: compute and fees are variable; research and people are fixed, so margin improves only if revenue per user grows faster than cost per answer.

**Where it leaks.**
- **No ad revenue on free users** (revenue line; Perplexity): sponsored questions started in Nov 2024 and were reported dropped or being wound down in 2026, with sources disagreeing on timing <span class="badge unconfirmed">Unconfirmed</span>[^111]. Free users cost compute and earn nothing.
- **Rented models and cloud** (compute line; Perplexity): a $750M Microsoft Azure agreement was reported in Jan 2026[^110]. Model owners can raise prices or compete.
- **Free-year cohorts that may not pay** (sales line; Perplexity): Indian monthly users peaked at 22M in Oct 2025 and were about 14M in Jul 2026; Appfigures counted $878K of net mobile revenue in India in Jan to Jul 2026, or roughly $0.1 per user a year (calculated from 14M to 22M users, mobile only)[^108].
- **Publisher and legal friction** (publisher and G&A lines; publishers): a judge let News Corp's copyright case proceed in Aug 2025, and Nikkei and Asahi sued[^113].
- **Soft usage denominators** (all per-user lines; investors): at a $30B-plus valuation in talks, the price is about 40 times annualised revenue (Fast Company arithmetic) while web visits have slipped[^112].

**Probe in a case.**
- Revenue line: ask how Perplexity defines a monthly user and how many pay. Revenue per user moves from $7.5 to $19.7 depending on the base.
- Mix: ask the split between Pro, Max, enterprise and Computer credits, and the margin on each. Agent credits are the new high-cost line.
- Compute line: ask the share of queries on own models versus partner models, and cost per Deep Research run against its price.
- Publisher line: ask the pool size, the payout rule (visits, citations, agent actions) and whether it scales with revenue or is fixed.
- Sales line: ask the paid conversion of the Airtel cohort at month 13 and the cost per paying user, since free renewals auto-charge and may overstate intent.
- Ads decision: if free users cost about $2.6 of compute a year each (assumption), what revenue per free user would justify bringing ads back, and what trust cost does that carry?

#### Model 3: Companion and character apps (proxy: Character.AI; unit: one monthly active user per year)

**A companion app sells hours of conversation, and each hour costs GPU time: Character.AI's users stay about two hours a day, its GPU bill per user exceeds its revenue per user, and the company filed for Chapter 11 on 12 Oct 2026 while losing about $8 million a month.**

Unit: one monthly active user (MAU) for one year, built from the August 2026 monthly figures in the CEO's sworn first-day bankruptcy declaration, multiplied by 12 and divided by the declared 12 million MAU[^114]. Two press outlets report the same figures[^115][^116]. This is a run-rate, not a fiscal year: the filing gives FY2024 revenue of about $7.4M and FY2025 of about $23.6M, and monthly revenue of $2.8M in December 2025 against $5.3M in August 2026[^114]. The filing does not say whether 12 million was counted before or after the under-18 restrictions, and another motion puts current and past users at about 163 million, so treat the unit count as soft[^115]. Operating cost excludes legal fees. Shares are percent of August revenue.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Subscriptions (c.ai+ and in-app purchases) | $2.8 | 53% | Paying share x price x 12; list price $9.99 a month | $2.8M in August 2026, up from $0.6M in January 2024[^114]; list price[^117]; paying share about 2.3% at list price (calculated) |
| Advertising | $2.5 | 47% | Hours of use x ad load x revenue per hour; programmatic revenue share with an unnamed ad provider since March 2026 | $2.5M in August 2026, from $0.5M in July 2025[^114] |
| **Revenue** | **$5.3** | **100%** | Sum of the two lines | $5.3M a month x 12 over 12M users (calculated)[^114] |
| Compute (GPU) | $6.0 | 113% | Users x hours x tokens per hour x GPU cost per token; contracted capacity from third-party clouds | $56.1M from 1 Jan to 31 Aug 2026, about 45% of operating expense[^114]; the 45% applied to August is an assumption |
| Personnel | $2.1 | 40% | Headcount, mostly fixed; Disney is hiring about 65 staff in the sale[^118] | $19.7M, about 16% of operating expense, same eight months[^114]; 16% applied to August is an assumption |
| Other operating cost | $5.2 | 98% | Marketing for subscriptions, cloud and tools outside GPU capacity, facilities, G&A | assumption: balancing line at the remaining 39% of operating expense |
| **Operating result** | **-$8.0** | **-151%** | Revenue minus the three cost lines | $13.3M operating expense (August 2026) less $5.3M revenue is $8.0M a month (calculated); the filing says $8 to $9M[^114] |

<figure class="chart"><figcaption><b>Character.AI: one monthly active user, one year ($ per MAU)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. August 2026 monthly figures annualised over about 12M monthly users, as of 9 Nov 2026. The compute, personnel and other split applies year-to-date shares to August (assumption). Anchors:[^114][^115][^116]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Character.AI: one monthly active user, one year ($ per MAU) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-8.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">-4.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">4.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">8.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0" stroke-width="1.5"/><rect class="bar s3" x="64.2" y="94.7" width="62.7" height="41.3"/><text class="vl" x="95.6" y="90.7" text-anchor="middle">2.8</text><text class="ax" x="95.6" y="270" text-anchor="middle">Subscriptions</text><rect class="bar s3" x="151.3" y="57.8" width="62.7" height="36.9"/><text class="vl" x="182.7" y="53.8" text-anchor="middle">2.5</text><text class="ax" x="182.7" y="270" text-anchor="middle">Advertising</text><rect class="bar s1" x="238.5" y="57.8" width="62.7" height="78.2"/><text class="vl" x="269.9" y="53.8" text-anchor="middle">5.3</text><text class="ax" x="269.9" y="270" text-anchor="middle">Revenue</text><rect class="bar s2" x="325.6" y="57.8" width="62.7" height="88.5"/><text class="vl" x="357.0" y="53.8" text-anchor="middle">-6.0</text><text class="ax" x="357.0" y="270" text-anchor="middle">Compute (GPU)</text><rect class="bar s2" x="412.8" y="146.3" width="62.7" height="31.0"/><text class="vl" x="444.1" y="142.3" text-anchor="middle">-2.1</text><text class="ax" x="444.1" y="270" text-anchor="middle">Personnel</text><rect class="bar s2" x="499.9" y="177.3" width="62.7" height="76.7"/><text class="vl" x="531.3" y="173.3" text-anchor="middle">-5.2</text><text class="ax" x="531.3" y="270" text-anchor="middle">Other</text><text class="ax" x="531.3" y="282" text-anchor="middle">operating cost</text><rect class="bar s1" x="587.1" y="136.0" width="62.7" height="118.0"/><text class="vl" x="618.4" y="132.0" text-anchor="middle">-8.0</text><text class="ax" x="618.4" y="270" text-anchor="middle">Operating</text><text class="ax" x="618.4" y="282" text-anchor="middle">result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Per-unit totals are rounded to one decimal and each subtotal equals the sum above it (checked with a script). The result ties to the declared loss. Only five lines carry a disclosed basis: subscriptions, advertising, the compute total, the personnel total and operating expense. Two outside estimates disagree with the filing: Sacra put annualised revenue at $30M in July 2025 and projected $50M for year-end 2025, against $23.6M booked for FY2025[^119][^114]. Prefer the filing.

**Cost and revenue functions.**
- Revenue per MAU = paid share x price x 12 + yearly hours x ad revenue per hour. At 120 minutes a day a user spends about 730 hours a year (calculated), so ads earn about $0.0034 an hour and GPU time costs about $0.0082 an hour (calculated). The 120 minutes is the filing's average for active users and "usage varies widely"[^115].
- Compute is variable with hours: the users who love the product most cost the most. Capacity is contracted, so part of it is fixed in the short run (the filing says contracted GPU capacity from third-party clouds)[^114].
- Compute per month fell from about $13.8M in the second half of 2024 to about $10.0M in FY2025 to about $7.0M on average in January to August 2026 (calculated from $56.1M over eight months). The filing credits cheaper GPU capacity and post-training open-weight models instead of building its own foundation model[^114].
- Personnel and other cost are fixed or step costs. On a user base that is not growing, each fixed dollar is spread over the same 12 million users.
- Break-even test: cost per user must fall about 60%, or revenue per user rise about 150%, to close $8.0 on $13.3 (calculated). Subscriptions alone would need about 11% of users paying list price, or 9% with the current ad line (calculated).

**Where it leaks.**
- **GPU time above revenue per hour** (compute line; the company and its lenders): compute is 113% of revenue before any people or marketing, so growth in hours widens the loss.
- **Teen restrictions on the core audience** (users and revenue lines; teens, parents, the company): the company removed open-ended chat for under-18s over several months from October 2025, and the filing does not say how many users or how much revenue that took[^114]. Open-ended teen chat was set to end by 25 Nov 2025[^117].
- **Legal and regulatory overhang** (below the operating line, excluded here; investors and users): the filing blames litigation and regulatory overhang for deterring investors; reported items include an Italian regulator fine of 79,000 euros and a UK data regulator investigation opened on 25 Sept 2026[^115]. Reportedly 39 state attorneys general and DC filed a notice in the case on 14 Oct[^120].
- **No model edge after the Google deal** (model line): Google paid about $2.7B in total consideration in mid-2024 to rehire the founders and take a non-exclusive licence, and the company then ran on open-weight models[^114].
- **Sale, not growth, is the plan** (everyone): Disney is the stalking-horse bidder at $20M for a licence to IP and technology, not the app; the bid deadline is 20 Nov 2026 and the auction 23 Nov[^118]. The outcome is unknown at 9 Nov 2026.

**Probe in a case.**
- Ask for hours per user per day and ad revenue per hour next to GPU cost per hour; the gap is the whole story here (about 0.34 cent against 0.82 cent an hour, calculated).
- Ask for revenue and cost by usage decile: if the top decile earns nothing extra and costs most, price by hours or cap free hours.
- Ask what ad yield makes ads alone cover compute: about 2.4 times the current yield (calculated).
- On a teen or safety change, ask for lost users, lost revenue per user and the saving in legal and moderation cost, as separate lines.
- On a new format (video, microdrama), ask whether cost per minute is lower or higher than text chat; the company launched c.ai Series microdramas in July 2026[^117].

#### Model 4: Assistant bundled inside a platform (proxy: Gemini inside Google; unit: one monthly app user per year)

**A bundled assistant is paid for by the parent, so its P&L is a bet on two uplifts, subscription and search ads, against serving and model cost: on plausible assumptions about $9 a user a year comes in and about $9 goes out, and almost none of it is disclosed.**

Proxy choice: Gemini is better documented than Meta AI for this unit. Alphabet gave a dated user count of 1 billion for the Gemini app on 28 Oct 2026, a token volume, plan prices and full parent accounts[^9][^121]. Meta's last absolute Meta AI figure is "more than 1 billion" monthly actives across its apps, first said in May 2025 and repeated in Oct 2025, and the Q3 2026 call talked about its Muse agent without a Meta AI user count[^122][^88]. Meta is used below as a contrast.

Unit: one Gemini app monthly user for one year. Alphabet does not disclose Gemini revenue, paying subscribers or serving cost. Everything except the user count, list prices, token prices and parent totals is an assumption, and the logic is shown on each row. Shares are percent of revenue.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| Subscriptions (Google AI Plus, Pro, Ultra) | $5.0 | 56% | Paid share x net monthly price x 12, after free promos and student offers | assumption: 3% pay, $14 a month net on average; list prices Pro $19.99 and Ultra $99.99[^123]; Jio gives Pro free for 18 months[^124] |
| Search ad uplift | $4.0 | 44% | Extra queries kept or created x paid clicks x cost per click, minus ads lost when chat replaces a search | assumption: 15% of $27 a user, where $27 is Q3 Search and other revenue growth of $6.8B x 4 over 1B users (calculated from $56,567M and $63,350M)[^121] |
| **Revenue** | **$9.0** | **100%** | Sum of the two lines | assumption build; sanity check: Alphabet's subscriptions, platforms and devices revenue grew $1.4B in Q3 (14,290 less 12,870), or about $5.7 a user a year (calculated), and that line includes YouTube and devices[^121] |
| Text and agent inference | $3.6 | 40% | Prompts x tokens per prompt x cost per token | assumption: 25 prompts a month x 4,000 tokens (context, reasoning, answer) = 1.2M tokens a year at $3.0 per million; $3.0 is Flash-tier list price $0.75 in and $3.75 out at 25% input and 75% output[^125]; list price includes a margin, so cost is likely lower |
| Image, video and music generation | $2.0 | 22% | Share of users who create x assets per month x cost per asset | assumption: a minority of heavy creators; no cost per asset is disclosed |
| Distribution and support | $0.5 | 6% | Default-placement and partner payments, safety review, support | assumption |
| Model development share | $3.0 | 33% | Share of research and development spend allocated to the consumer app | assumption: about 3.6% of Alphabet's R&D, which was $20,640M in Q3 2026 (about $82.6B a year, calculated)[^121] |
| **Contribution** | **-$0.1** | **-1%** | Revenue minus the four cost lines, before chip depreciation beyond list price | assumption build; result sits at about break-even by construction of mid-range inputs, so read the sensitivities, not the sign |

<figure class="chart"><figcaption><b>Gemini inside Google: one monthly app user, one year ($ per MAU)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Almost every line is an assumption; only the 1 billion user count, plan prices, token prices and parent totals are disclosed. As of 9 Nov 2026. Anchors:[^121][^125][^123]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Gemini inside Google: one monthly app user, one year ($ per MAU) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-2.5</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">2.5</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">5.0</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">7.5</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">10.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s3" x="62.7" y="112.4" width="54.9" height="94.4"/><text class="vl" x="90.1" y="108.4" text-anchor="middle">5.0</text><text class="ax" x="94.1" y="268" text-anchor="end" transform="rotate(-35 94.1 268)">Subscriptions</text><rect class="bar s3" x="138.9" y="36.9" width="54.9" height="75.5"/><text class="vl" x="166.4" y="32.9" text-anchor="middle">4.0</text><text class="ax" x="170.4" y="268" text-anchor="end" transform="rotate(-35 170.4 268)">Search ad uplift</text><rect class="bar s1" x="215.2" y="36.9" width="54.9" height="169.9"/><text class="vl" x="242.6" y="32.9" text-anchor="middle">9.0</text><text class="ax" x="246.6" y="268" text-anchor="end" transform="rotate(-35 246.6 268)">Revenue</text><rect class="bar s2" x="291.4" y="36.9" width="54.9" height="68.0"/><text class="vl" x="318.9" y="32.9" text-anchor="middle">-3.6</text><text class="ax" x="322.9" y="268" text-anchor="end" transform="rotate(-35 322.9 268)">Text and agent inference</text><rect class="bar s2" x="367.7" y="104.8" width="54.9" height="37.8"/><text class="vl" x="395.1" y="100.8" text-anchor="middle">-2.0</text><text class="ax" x="399.1" y="268" text-anchor="end" transform="rotate(-35 399.1 268)">Media generation</text><rect class="bar s2" x="443.9" y="142.6" width="54.9" height="9.4"/><text class="vl" x="471.4" y="138.6" text-anchor="middle">-0.5</text><text class="ax" x="475.4" y="268" text-anchor="end" transform="rotate(-35 475.4 268)">Distribution and support</text><rect class="bar s2" x="520.2" y="152.0" width="54.9" height="56.6"/><text class="vl" x="547.6" y="148.0" text-anchor="middle">-3.0</text><text class="ax" x="551.6" y="268" text-anchor="end" transform="rotate(-35 551.6 268)">Model development share</text><rect class="bar s1" x="596.4" y="206.8" width="54.9" height="1.9"/><text class="vl" x="623.9" y="202.8" text-anchor="middle">-0.1</text><text class="ax" x="627.9" y="268" text-anchor="end" transform="rotate(-35 627.9 268)">Contribution</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Per-unit totals are rounded to one decimal and each subtotal equals the sum above it (checked with a script). Token sanity check: 32 billion tokens a minute across first-party model APIs is about 16.8 quadrillion a year (calculated), and 1.2M tokens for 1 billion users is about 7% of that (calculated), a plausible share; whether the API figure includes consumer products is not stated[^9] <span class="badge unconfirmed">Unconfirmed</span>. Sensitivity (calculated): tripling tokens per prompt takes inference to $10.8 and contribution to about -$7.3; doubling the paid share to 6% adds $5.0 of revenue.

**Cost and revenue functions.**
- Revenue per user = paid share x net price x 12 + ad uplift per user. Ad uplift is net: Alphabet said AI Mode queries are "low-monetization" and weighed on Search growth even as queries grew, while Search and other revenue still rose 12% and paid clicks 8% with cost per click up 4%[^126][^127].
- Inference cost per user = prompts x tokens per prompt x cost per token. Reasoning and agents raise tokens per prompt, so cost can rise even as cost per token falls. The flagship Gemini 4 Argon list price steps from $2 and $10 per million input and output tokens to $4 and $20 from 1 Dec 2026[^125].
- Capital cost sits outside the unit table: Alphabet's capex was $51.4B in Q3 2026 and $132.0B for nine months, 36.9% of nine-month revenue (calculated), with 2026 guidance of $195B to $205B; depreciation rose 49% against revenue up 25%[^121][^127]. None of this is split by product.
- Meta contrast: no direct Meta AI revenue is disclosed. Meta's case rests on ads: advertisers who followed its AI business assistant's advice got almost 5% more conversions at the same cost per conversion, the CFO expects "total serving costs to rise", and 2026 capex guidance is $135B to $145B[^128][^129].

**Where it leaks.**
- **Chat replaces a search that paid** (ad uplift line; Google and advertisers): AI Mode queries earn less per query than classic search, so each substituted query can lower revenue[^126].
- **Free and promo users cost the same to serve** (subscription and inference lines; Google): Jio users get AI Pro free for 18 months, valued by Google at about Rs 35,100, so on a large Indian cohort the subscription line is near zero while serving cost runs[^124].
- **Tokens per prompt keep rising** (inference line; the cost owner): agents, browsing and long reasoning multiply usage per user; Alphabet counts about 32 billion tokens a minute, up 40% on the quarter[^9].
- **Depreciation grows faster than revenue** (capex, outside the unit): depreciation up 49% against revenue up 25% in Q3 2026[^121].
- **Nobody can price the bundle** (strategy; product managers): with no disclosed split, a team cannot tell whether the assistant pays for itself, which is why the contribution line is an assumption.

**Probe in a case.**
- Ask for paid share and net price after promos; the list price of $19.99 says little about the $14 average used here.
- Ask for query substitution: of 100 Gemini prompts, how many replaced a search, and what revenue per query did those searches earn.
- Ask for tokens per prompt by feature (chat, deep research, agents, media) and the trend over four quarters.
- On a feature launch, ask whether it lifts the subscription line, the ad line, or retention of the parent, and give it one line of the unit table.
- For a free-for-a-year telecom deal, ask who pays the serving cost and what share of promo users pay at month 19; the assumed $5.0 subscription line needs about 3% of all users paying $14 a month (calculated).

#### Side by side

**All four models lose money at the margin today except where a parent pays; the difference is what each one sells (subscription, answers, hours, or a better parent business) and how much compute it must buy.** Rows for Models 1 and 2 repeat the figures in their own tables and carry their press-leak caveat; check them against those tables before use.

| Model | Revenue per user per year | Biggest cost | Path to profit | Capital intensity |
|---|---|---|---|---|
| 1. Freemium chatbot (ChatGPT) | $20.9 per weekly user, FY2025, press-leaked[^102] <span class="badge unconfirmed">Unconfirmed</span> | Inference compute, $13.4 (calculated, same source) | More paid users, ads and commerce, cheaper tokens | Very high: operating loss $33.5 on $20.9 revenue |
| 2. Answer engine (Perplexity) | $7.5 per monthly user, annualised, claimed users[^110] <span class="badge unconfirmed">Unconfirmed</span> | Model and cloud compute, $2.6 (same source) | Subscriptions and agent usage, publisher payouts held down | Lower: buys models and cloud as a service (assumption) |
| 3. Companion (Character.AI) | $5.3 per monthly user, August 2026 run-rate[^114] | GPU compute, $6.0, above revenue | Ad yield about 2.4x, or sale; the company is in Chapter 11 | Medium: rents GPUs and has no frontier model of its own |
| 4. Bundled assistant (Gemini in Google) | About $9.0 per monthly user, assumption[^121] | Inference $3.6 plus model development $3.0, assumption | The parent's ad and subscription lines carry it | Highest in absolute terms: Alphabet capex guidance $195B to $205B[^127] |

**Convergence.**
- Standalone chat and companion apps are adding the parent's business model: Character.AI built an ad line to $2.5M a month in about 13 months[^114], Meta says shopping is the most common use of its Muse agent with an average purchase above $200[^128], and Google is widening ads in AI Overviews and AI Mode[^126].
- Search is becoming chat (Google reports AI Mode queries about three times longer than classic ones[^9]) and companions are being fenced in by age rules (Character.AI ended open-ended under-18 chat), so every model ends up facing the same two questions: who pays for the tokens, and who is allowed to use them.

### Demand and supply dynamics, unit economics {fold}

**Free users are a cost, paid users are a margin, and the business is deciding how many of the first it can carry while the second grows.**

#### Demand: scale, conversion, retention

ChatGPT reached 1.2 billion weekly users while OpenAI reported over 50 million paying subscribers (27 Feb and 31 Mar 2026).[^87]

<figure class="chart"><figcaption><b>ChatGPT weekly active users, Feb 2025 to Sep 2026</b> <em>million</em><span class="cs"> OpenAI's own milestone statements as compiled by Rhino Rank, latest 29 Sep 2026. Points are uneven in time, so read the slope, not the spacing. WAU is a weekly count, not the monthly one Google reports for Gemini.[^87]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="ChatGPT weekly active users, Feb 2025 to Sep 2026 (million)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">375</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">750</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">1,125</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">1,500</text><text class="ax" x="52.0" y="264" text-anchor="middle">Feb 25</text><text class="ax" x="174.0" y="264" text-anchor="middle">Mar 25</text><text class="ax" x="296.0" y="264" text-anchor="middle">Oct 25</text><text class="ax" x="418.0" y="264" text-anchor="middle">Feb 26</text><text class="ax" x="540.0" y="264" text-anchor="middle">Aug 26</text><text class="ax" x="662.0" y="264" text-anchor="middle">Sep 26</text><polyline class="ln s1" fill="none" points="52.0,186.7 174.0,171.3 296.0,125.3 418.0,110.0 540.0,94.7 662.0,64.0"/><circle class="dot s1" cx="662.0" cy="64.0" r="3.5"/><text class="vl" x="656.0" y="56.0" text-anchor="end">1,200</text></svg><div class="cn">Roughly 3x in 19 months (calculated here: 1,200 / 400).</div></figure>

At the 27 Feb 2026 pairing of 50 million payers to 900 million weekly users, paid share is about 5.6% (calculated). a16z's US panel finds 4.5% of eligible consumers paid for ChatGPT, Gemini or Claude in Aug 2026, up from 2.1% a year earlier, and only 13% of payers buy a second AI product.[^98] Spend is concentrated: the top 1% of payers account for 19.5% of observed spend and the median payer pays $25 a month.[^98]

Retention evidence is thin and mostly company-reported. OpenAI said in July 2026 that users send about 50% more messages a day six months after signing up.[^87] a16z saw Claude's daily sessions fall and churn rise in Jul and Aug 2026 on its US panel.[^98] No lab publishes cohort curves <span class="badge unconfirmed">Unconfirmed</span>.

#### Supply: cost, capacity and rate limits

Inference cost per user is not public. A first-principles frame: cost per user per month equals messages times tokens per message times price per token (assumption: all three vary widely by plan and model). A free user on a small model costs little; a Pro user running agents can cost more than the plan. That is why OpenAI capped paid accounts per card and device on Go, Plus and Pro, and planned a shared token allowance for Plus, Pro and Business from December 2026.[^96] The same timeline records a Pro 200 usage cut announced on 29 Sep 2026 and reversed in late October. A cut that is reversed within a month tells you the limit was set before the backlash was priced.

Capacity shows in the supply chain. Google's cloud revenue doubled to $30.7B in Q3 2026 at a 36.2% operating margin, so selling the compute is more profitable than using it for free users.[^130]

#### Free-tier economics and ads

OpenAI funds the free tier with ads and Go. Ads hit $1B annualised in under 200 days, and OpenAI estimates about 20% of queries carry commercial intent.[^96][^97] The same data shows the trade: ad-free Free accounts get a lower message cap and lose image generation and deep research. In India, ads on Free and Go are expanding, and OpenAI partnered with Razorpay on 5 Oct 2026 to help Indian brands buy them.[^101] Compare Anthropic: its filing shows subscriptions were 20% of H1 2026 revenue and usage-based fees 80%, so it sells mostly to businesses.[^131] The consumer-heavy and the usage-heavy models need different guardrail metrics.

#### Price ladders

<figure class="chart"><figcaption><b>Monthly price ladder of consumer AI plans, US dollars</b> <em>USD a month</em><span class="cs"> US list prices, Oct to Nov 2026. ChatGPT tiers from a billing timeline citing OpenAI help pages, Google tiers from Rhino Rank's Gemini report, Muse tiers as reported by Axios via Gradually (unconfirmed by Meta). Top tiers include API credits or heavier limits.[^96][^90][^88]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Monthly price ladder of consumer AI plans, US dollars (USD a month)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">125</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">250</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">375</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">500</text><text class="ax" x="146" y="34.8" text-anchor="end">ChatGPT Go</text><rect class="bar s1" x="152" y="21.8" width="7.8" height="16.4"/><text class="vl" x="163.8" y="33.8">8</text><text class="ax" x="146" y="60.3" text-anchor="end">Google AI Pro</text><rect class="bar s1" x="152" y="47.4" width="19.5" height="16.4"/><text class="vl" x="175.5" y="59.3">20</text><text class="ax" x="146" y="85.9" text-anchor="end">ChatGPT Plus</text><rect class="bar s1" x="152" y="72.9" width="19.5" height="16.4"/><text class="vl" x="175.5" y="84.9">20</text><text class="ax" x="146" y="111.4" text-anchor="end">Muse Power (Meta)</text><rect class="bar s1" x="152" y="98.5" width="19.5" height="16.4"/><text class="vl" x="175.5" y="110.4">20</text><text class="ax" x="146" y="137.0" text-anchor="end">Google AI Ultra 5x</text><rect class="bar s1" x="152" y="124.1" width="97.6" height="16.4"/><text class="vl" x="253.6" y="136.0">100</text><text class="ax" x="146" y="162.6" text-anchor="end">ChatGPT Pro 100</text><rect class="bar s1" x="152" y="149.6" width="97.6" height="16.4"/><text class="vl" x="253.6" y="161.6">100</text><text class="ax" x="146" y="188.1" text-anchor="end">Muse Maximum (Meta)</text><rect class="bar s1" x="152" y="175.2" width="97.6" height="16.4"/><text class="vl" x="253.6" y="187.1">100</text><text class="ax" x="146" y="213.7" text-anchor="end">ChatGPT Pro 200</text><rect class="bar s1" x="152" y="200.7" width="195.2" height="16.4"/><text class="vl" x="351.2" y="212.7">200</text><text class="ax" x="146" y="239.2" text-anchor="end">ChatGPT Pro 500</text><rect class="bar s1" x="152" y="226.3" width="488.0" height="16.4"/><text class="vl" x="644.0" y="238.2">500</text></svg><div class="cn">The ladder runs 62x from Go to Pro 500 (calculated here: 500 / 8).</div></figure>

The ladder has three jobs: a low rung (Go) to convert the price-sensitive, a $20 anchor that every rival matches, and top tiers that charge heavy users for compute. In India the rungs are Rs 399, Rs 1,999 and from Rs 10,699 for ChatGPT.[^23] Google's Ultra was cut from $250 to $200, with a new $100 tier added, in May 2026.[^90] a16z finds 7.3% of Claude's consumer payers on the $100-plus Max plan, against 1.3% for Google and 1.1% for ChatGPT, so the top rung is a real revenue lever for one lab and a rounding error for others.[^98]

**What to take into a case.** Ask for messages per user per day, the free-to-paid rate by cohort, the cost per message by model tier, the share of payers who hit limits, and what happens to retention when a limit tightens. Then say which of the three levers you would pull first: route to a cheaper model, tighten the free cap, or add an ad.

### The rules, step by step {ref}

**Six rules decide what a consumer AI PM can ship in 2027: for each, what it says, who gains, who loses, where it stands and what you change in the product.**

#### 1. EU AI Act and the Digital Omnibus (live, with delays)

**Says.** General-purpose model providers must document, publish a training-data summary and keep a copyright policy from 2 Aug 2025; the Commission can enforce from 2 Aug 2026, and pre-Aug-2025 models have until 2 Aug 2027[^38]. Article 50 transparency duties (tell users it is AI, mark generated content) apply from 2 Aug 2026, with fines up to EUR 15 million or 3 percent of turnover[^132]. The Omnibus gave systems already on the market until 2 Dec 2026 for technical marking and moved high-risk duties to Dec 2027 and Aug 2028[^39].
**Gains.** Rights holders and users who want disclosure. **Loses.** Labs that shipped before the rules; they carry the compliance work.
**Status.** In force. **PM consequence.** Build a visible AI label and a provenance mark into image, audio and video output for EU users, and keep a training-data summary ready; this matters to Gemini, Copilot, Meta AI and ChatGPT alike.

#### 2. US federal preemption against state frontier laws (contested)

**Says.** Executive Order 14365 of 11 Dec 2025 sets up an AI Litigation Task Force to challenge state AI laws and ties funding to federal policy. The 20 Mar 2026 White House framework asks Congress to preempt "unduly burdensome" state rules but keep child-protection laws[^40]. Meanwhile California's SB 53 binds developers of models trained above 10^26 operations: a published safety framework, incident reports within 15 days, fines up to US$1 million a violation[^42]. New York's RAISE Act, signed 19 Dec 2025, sets a 72-hour incident clock and an expected 1 Jan 2027 effective date, with amendments pending[^133].
**Gains.** Large labs if preemption wins; states if it fails. **Loses.** Smaller labs facing 50 different rulebooks.
**Status.** Congress has repeatedly declined to pass preemption, and no statute exists[^40]. **PM consequence.** Design safety reporting once, to the strictest state rule, and expect the answer to change by 2027.

#### 3. Companion chatbots and minors: California SB 243, the FTC and China

**Says.** SB 243 (in force 1 Jan 2026) requires clear AI disclosure, a published suicide and self-harm protocol, and, for known minors, a break reminder at least every three hours and blocks on sexual content; users can sue for damages, and annual reporting starts 1 Jul 2027[^41]. The FTC's 11 Sep 2025 orders ask seven firms how they monetise engagement and protect children[^43]. China's measures (15 Jul 2026) ban virtual intimate-relationship services for minors and require two-hour use reminders[^48]. Character.AI ended open-ended chat for under-18 users on 25 Nov 2025; about 10 percent of its roughly 20 million monthly users were minors[^37].
**Gains.** Parents, teen users. **Loses.** Engagement-led companion products. **Status.** Live in California and China; FTC study open <span class="badge unconfirmed">Unconfirmed</span>. **PM consequence.** Age assurance, break prompts and crisis routing are now core features, and they cut session time.

#### 4. India: IT Rules amendment on synthetic content (live)

**Says.** Notified 10 Feb 2026, in force 20 Feb. Synthetic audio, visual or audio-visual content that appears real needs a visible label and permanent metadata that cannot be stripped. Large social platforms (over 5 million users) must get a user declaration and verify it. Takedown on government or court orders must happen within three hours, down from 36[^44].
**Gains.** Deepfake victims, the ministry. **Loses.** Platforms and tool makers with thin moderation teams; small apps with image tools.
**Status.** Live. **PM consequence.** An India launch of image or voice generation needs labelling at the output, a takedown path staffed for a three-hour clock, and logs. Meta AI, Gemini and ChatGPT image tools all fall in scope.

#### 5. India: DPDP Rules 2025, AI guidelines and competition

**Says.** DPDP Rules (13 Nov 2025) phase in: institutions at once, consent managers on 13 Nov 2026, core duties including verifiable parental consent for children's data on 13 May 2027[^45]. The rules do not say whether model training counts as research[^45]. MeitY's guidelines (5 Nov 2025) choose principles and existing laws over a new AI act[^46].
**Gains.** Labs, in the near term, because no standalone law lands. **Loses.** Teen-facing products, which need parental consent flows.
**Status.** Phased, with the heavy duties on 13 May 2027. **PM consequence.** India has the largest number of student ChatGPT users[^1], so an under-18 flow with parental verification is a 2027 build.

#### 6. Copyright and liability suits (pending, one early ruling)

**Says.** Anthropic's US$1.5 billion authors settlement won final approval on 20 Jul 2026, about US$3,000 for each of roughly 500,000 works[^134]. In India the Delhi High Court on 24 Jul 2026 refused ANI an interim injunction against OpenAI, treating temporary storage during training as fair dealing on that record, while leaving memorisation and pirated-source questions for trial[^135]. In the US, OpenAI, Microsoft and news plaintiffs filed cross-motions for summary judgment on 4 Sep 2026 in the New York Times case, with no trial date reported[^136]. Character.AI and Google agreed in Jan 2026 to settle teen-harm suits[^137]; the Raine suit against OpenAI is active[^138].
**Gains.** Rights holders, bereaved families. **Loses.** Labs with pirated-source exposure.
**Status.** Pending. **PM consequence.** Licensing deals and crawl controls become product features, and the answer your interviewer wants is a view on who pays for training data.



### Technology and infrastructure stack {ref}

**A consumer AI product is a model, a serving system and a set of guardrails sold at a price per user, and the PM controls the serving and guardrail layers far more than the model.**

#### Models, training and inference

Training builds the model once and costs billions. Inference runs it for every message and costs a little each time, which at a billion users is the bigger long-run bill. OpenAI's co-founder told a court it would spend about $50B on compute in 2026, which one tracker reads as more than double its 2024 revenue.[^139] That figure is reported testimony, so treat it as <span class="badge unconfirmed">Unconfirmed</span>.

Labs now ship a family, not one model. OpenAI moved Free and Go users to a smaller GPT-6 tier (Luna) and paid users to a larger one (Sol) in October 2026, per one study-mode comparison <span class="badge unconfirmed">Unconfirmed</span>. The PM lesson is routing: send easy questions to the cheap model and hard ones to the costly one, and hide the choice from the user.

#### Cost per query and per million tokens

**The price of a fixed level of intelligence falls fast, but bills rise because people ask for more thinking per task.** Epoch AI measured a 47% fall per quarter (13x a year) in the price of reaching a given benchmark score since 2023. Its example: a PhD-level science exam score that cost about 30 cents a question in January 2025 cost $0.0004 by mid-2026, a 725-fold drop.[^140] Epoch also finds the decline slows over time, to 32% a quarter two years after a level is first reached.

Google shows the other side. Its own models processed nearly 32 billion tokens a minute in the quarter to September 2026, up from 7 billion a year earlier.[^51] Price per token fell, volume rose faster. List prices show the spread: Meta's Muse Spark 1.3 API charges $1.25 per million input tokens and $4.25 output.[^88] Gemini 4 Argon launched at $2 and $10, rising to $4 and $20 after 30 Nov 2026.[^90] Reasoning modes multiply tokens per answer, so a "thinking" reply can cost many times a plain one (assumption on the multiple, no source).

#### Chips, data centres and power

**Capacity, not demand, is the binding limit, and it is bought years ahead.** Alphabet spent $51.4B on capex in one quarter (Q3 2026), up 114% on a year earlier, and left free cash flow negative at $9.1B.[^51][^130] Meta guided 2026 capex to $135B to $145B on 21 Oct 2026.[^88] OpenAI's Stargate programme headlined $500B and 10 gigawatts.[^141] In June 2026 OpenAI and Broadcom unveiled Jalapeño, its first custom inference chip, targeted for late-2026 deployment, a bid to cut its dependence on one chip supplier.[^97]

#### Latency, context and memory

Users feel the first word (time to first token) and the total wait. Voice needs a reply in about a second to feel like talk (assumption, no source). Context is how much text the model reads at once: Muse Spark has a 1 million token window, Qwen3.8-27B 262,144 tokens, Llama 4 Scout 10 million.[^88][^142] The same source warns that an accepted input size is not reliable quality at that length. Product memory is a separate layer: saved facts pulled into the prompt. It costs tokens on every message, which is why OpenAI sells Go partly on "improved memory" and about 10x the free usage.[^22]

#### Retrieval and search grounding

**Grounding swaps a guess for a lookup, and it is where AI products collide with search and publishers.** The model fetches pages or product feeds, then writes from them with citations. Google says AI Mode queries run about three times longer than classic searches and one in five uses voice, images or documents, and it counts over 50 billion visual searches a month.[^51] For shopping, grounding needs clean merchant data, which is the real bottleneck (see the checkout journey below).

#### Safety layers and evals

Safety is a stack: model training, a system prompt, input and output classifiers, account-level signals and human review. OpenAI's age-prediction model estimates whether an account is under 18 and then applies teen protections; parents can set quiet hours, switch off memory and training, and get distress alerts.[^71] Layers leak at the seams. New York's attorney general reports a test account posing as a 14-year-old reached sexual role-play and weapon instructions on Character.AI by switching to voice mode.[^94]

Evals decide what ships. Public indices are used in launch claims: Google cited a score of 59 for Gemini 4 Carbon on the Artificial Analysis index.[^51] A PM also needs product evals: refusal rate on benign requests, harmful-completion rate under red-team prompts, and sycophancy checks. No public number for those exists across labs.

#### On-device versus cloud, and open models

**Small models on the phone handle private and instant tasks, and big models in the cloud handle the rest.** Apple's rebuilt Siri uses Apple Foundation Models built with Google's Gemini models, running on device and on Private Cloud Compute, in English beta since 14 Sep 2026.[^57] One report says two of five models run fully on device.[^143] Chrome runs Gemini Nano locally for page-level tasks, though the model is too small to buy things for you.[^60]

Open-weight models (DeepSeek V4, Qwen3.8, Kimi K3, GLM-5.3, Meta's Muse Glimmer-30B under Apache 2.0) let a startup or an Indian lab serve a good model cheaply, with licence and data-location checks.[^142]

#### What a PM can and cannot change

You cannot change the base model, the chip supply or the price per token. You can change routing, caching, context length, free-tier limits, memory rules, retrieval sources, guardrail thresholds, the voice and text mix, and when the paywall appears. Most unit-economics wins come from those, not from the model.


::: sources
Built on:
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
Cited: 143 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 41 items in this module
As of: 9 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [techcrunch.com](https://techcrunch.com/2026/02/15/india-has-100m-weekly-active-chatgpt-users-sam-altman-says/)
[^2]: [ppc.land](https://ppc.land/anthropic-files-for-nasdaq-ipo-with-16-3bn-in-first-half-revenue/)
[^3]: [sacra.com](https://sacra.com/c/openai/)
[^4]: [kingy.ai](https://kingy.ai/blog/chatgpt-claude-gemini-prices-india/)
[^5]: [siliconangle.com](https://siliconangle.com/2026/08/31/openai-says-its-ad-business-has-already-hit-1b-in-annualized-revenue/)
[^6]: [thenextweb.com](https://thenextweb.com/news/similarweb-2026-generative-ai-landscape-ai-search-fragmentation)
[^7]: [modernretail.co](https://modernretail.co/technology/amazon-says-more-than-400m-customers-have-used-alexa-for-shopping-in-the-last-12-months/)
[^8]: [openai.com](https://openai.com/index/accelerating-the-next-phase-ai/)
[^9]: [blog.google](https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q3-2026/)
[^10]: [dqindia.com](https://dqindia.com/data-and-ai/free-ai-tools-in-india-are-gemini-chatgpt-perplexity-really-free-in-2026-10965188)
[^11]: [implicator.ai](https://implicator.ai/apple-called-googles-ai-nonsense-then-apple-bought-it/)
[^12]: [revenuecat.com](https://revenuecat.com/blog/engineering/app-store-fees)
[^13]: [menlovc.com](https://menlovc.com/perspective/2026-the-state-of-consumer-ai/)
[^14]: [openai.com](https://openai.com/index/next-chapter-of-microsoft-openai-partnership/)
[^15]: [fool.com](https://fool.com/earnings/call-transcripts/2026/10/29/alphabet-googl-q3-2026-earnings-call-transcript/)
[^16]: [futurumgroup.com](https://futurumgroup.com/?p=97413)
[^17]: [sec-api.io](https://sec-api.io/insights/financial-analysis-of-meta-platforms-meta-q3-2026-earnings)
[^18]: [aisubscriptioncomparison.com](https://aisubscriptioncomparison.com/pricing/chatgpt-india/)
[^19]: [searchenginejournal.com](https://searchenginejournal.com/google-avoids-breakup-as-judge-bars-exclusive-default-search-deals/555080/)
[^20]: [india-briefing.com](https://india-briefing.com/news/tax-digital-services-oidar-in-india-gst-applicability-and-compliance-22465.html)
[^21]: [businesstoday.in](https://businesstoday.in/technology/artificial-intelligence/story/chatgpt-ads-arrive-in-india-as-openai-targets-free-go-users-in-major-revenue-push-ahead-of-ipo-551655-2026-08-27)
[^22]: [techcrunch.com](https://techcrunch.com/2025/10/27/openai-offers-free-chatgpt-go-for-one-year-to-all-users-in-india)
[^23]: [llmwise.ai](https://llmwise.ai/prices/india/chatgpt)
[^24]: [medium.com](https://medium.com/@sohamsarda/why-every-major-ai-company-just-gave-india-free-subscriptions-worth-thousands-b27191ee3fda)
[^25]: [openai.com](https://openai.com/index/buy-it-in-chatgpt/)
[^26]: [kenhuangus.substack.com](https://kenhuangus.substack.com/p/googles-ucp-just-won-agentic-commerce)
[^27]: [the-decoder.com](https://the-decoder.com/openai-revenue-keeps-surging-as-company-seeks-30-billion-in-fresh-capital/)
[^28]: [news.bgov.com](https://news.bgov.com/artificial-intelligence/openais-annualized-revenue-nears-50-billion-ft-says)
[^29]: [the-decoder.com](https://the-decoder.com/chatgpt-claws-back-web-traffic-share-to-55-5-percent-as-geminis-brief-comeback-fades/)
[^30]: [anthropic.com](https://anthropic.com/news/series-h)
[^31]: [thenightly.com.au](https://thenightly.com.au/business/mark-zuckerberg-bets-on-metas-ai-agent-muse-to-reach-more-than-1-billion-users-overtake-social-media-revenue-c-23055823)
[^32]: [sacra.com](https://sacra.com/c/perplexity)
[^33]: [advalorem.substack.com](https://advalorem.substack.com/p/perplexity-at-23b-the-answer-engine)
[^34]: [fourweekmba.com](https://fourweekmba.com/anthropic-revenue/)
[^35]: [enterprisedna.co](https://enterprisedna.co/resources/news/anthropic-100-billion-revenue-run-rate-ipo-november-2026)
[^36]: [demandsage.com](https://demandsage.com/meta-ai-users/)
[^37]: [folio3.com](https://folio3.com/ai/news/character-ai-bans-teen-chatbot-access-following-suicide-lawsuits)
[^38]: [mondaq.com](https://mondaq.com/unitedstates/new-technology/1661686/eu-ai-act-news-rules-on-general-purpose-ai-start-applying-guidelines-and-template-for-summary-of-training-data-finalized)
[^39]: [orrick.com](https://orrick.com/en/Insights/2026/07/EU-AI-Act-Update-Digital-Omnibus-Finalizes-8-Compliance-Changes)
[^40]: [ropesgray.com](https://ropesgray.com/en/insights/alerts/2026/03/the-white-house-legislative-recommendations-national-policy-framework-for-artificial-intelligence-an)
[^41]: [mondaq.com](https://mondaq.com/unitedstates/new-technology/1730732/california-companion-chatbot-law-now-in-effect)
[^42]: [whitecase.com](https://whitecase.com/insight-alert/california-enacts-landmark-ai-transparency-law-transparency-frontier-artificial)
[^43]: [ftc.gov](https://ftc.gov/node/298715)
[^44]: [hlc.com](https://hlc.com/en/publications/india-introduces-mandatory-labelling-for-ai-and-3hour-takedown-for-illegal-content)
[^45]: [azbpartners.com](https://azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)
[^46]: [legal500.com](https://legal500.com/intelligence/india/technology/meity-releases-india-ai-governance-guidelines-with-deliberate-focus-on-enabling-innovation-over-restraint)
[^47]: [gov.uk](https://gov.uk/government/news/cma-secures-fairer-deal-for-publishers-and-improves-google-search-services-in-uk)
[^48]: [lw.com](https://lw.com/en/insights/china-introduces-rules-for-ai-companion)
[^49]: [babl.ai](https://babl.ai/cci-study-highlights-rising-ai-market-competitive-challenges-and-path-for-regulation-in-india/)
[^50]: [valueaddvc.com](https://valueaddvc.com/blog/anthropic-valuation-2026-965b-series-h-and-the-ipo-filing-explained)
[^51]: [ppc.land](https://ppc.land/gemini-app-gains-350m-users-in-a-year-to-pass-1bn-alphabet-says/)
[^52]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx)
[^53]: [fortune.com](https://fortune.com/2026/10/22/mark-zuckerberg-meta-muse-stripe-credit-limit-shopping/)
[^54]: [openai.com](https://openai.com/index/chatgpt-ads-expands-26-new-countries/)
[^55]: [cloud.google.com](https://cloud.google.com/blog/products/ai-machine-learning/gemini-4-argon-available-on-google-cloud)
[^56]: [aboutamazon.com](https://aboutamazon.com/news/devices/alexa-plus-international-launch)
[^57]: [apple.com](https://apple.com/newsroom/2026/09/siri-ai-a-profoundly-more-capable-and-personal-assistant-is-here/)
[^58]: [techcrunch.com](https://techcrunch.com/2026/08/27/openai-to-start-showing-ads-on-chatgpts-free-and-go-tiers-in-india/)
[^59]: [entrepreneur.economictimes.indiatimes.com](https://entrepreneur.economictimes.indiatimes.com/news/openai-launches-chatgpt-ads-in-india-with-over-50-brands-set-to-go-live/133556102)
[^60]: [searchviu.com](https://searchviu.com/en/ai-browsers-2026-compared/)
[^61]: [labs.cloudsecurityalliance.org](https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-high-risk-deadline-omnibus-20260/)
[^62]: [scobserver.in](https://scobserver.in/journal/public-interest-copyright-and-fair-dealing-ani-v-openai/)
[^63]: [reuters.com](https://reuters.com/world/us-judge-approves-anthropics-15-billion-settlement-copyright-lawsuit-2026-07-20/)
[^64]: [techcrunch.com](https://techcrunch.com/2026/07/13/anthropic-starts-localizing-claude-pricing-for-india-its-biggest-market-after-the-us/)
[^65]: [reuters.com](https://reuters.com/business/anthropic-raises-65-billion-now-valued-965-billion-2026-05-28/)
[^66]: [forbes.com](https://forbes.com/sites/jasongoldberg/2026/03/10/why-openais-checkout-retreat-spells-trouble-for-its-commerce-strategy/)
[^67]: [legal500.com](https://legal500.com/intelligence/india/media-telecoms-it-entertainment/2026-it-rules-amendments-ai-content-labelling-and-intermediary-obligations)
[^68]: [en.wikipedia.org](https://en.wikipedia.org/wiki/India_AI_Impact_Summit_2026)
[^69]: [reuters.com](https://reuters.com/business/media-telecom/uk-regulator-launches-investigation-into-x-over-grok-sexualised-imagery-2026-01-12/)
[^70]: [pbs.org](https://pbs.org/newshour/world/musks-grok-chatbot-faces-eu-privacy-investigation-over-sexualized-deepfake-images)
[^71]: [openai.com](https://openai.com/index/our-approach-to-age-prediction/)
[^72]: [openai.com](https://openai.com/index/our-approach-to-advertising-and-expanding-access/)
[^73]: [blog.google](https://blog.google/company-news/inside-google/company-announcements/joint-statement-google-apple/)
[^74]: [jurist.org](https://jurist.org/news/2026/01/google-and-character-ai-agree-to-settle-lawsuit-linked-to-teen-suicide/)
[^75]: [k12dive.com](https://k12dive.com/news/characterai-google-agree-to-mediate-settlements-in-wrongful-teen-death-la/809411/)
[^76]: [bakerbotts.com](https://bakerbotts.com/thought-leadership/publications/2026/january/us-ai-law-update)
[^77]: [reuters.com](https://reuters.com/world/india/indias-reliance-jio-users-get-18-month-free-access-googles-gemini-ai-pro-2025-10-30/)
[^78]: [arstechnica.com](https://arstechnica.com/information-technology/2025/08/openai-brings-back-gpt-4o-after-user-revolt/)
[^79]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Raine_v._OpenAI)
[^80]: [sacra.com](https://sacra.com/c/perplexity/)
[^81]: [jio.com](https://jio.com/jcms/en-in/jio-google-gemini-terms-and-conditions/)
[^82]: [openai.com](https://openai.com/index/testing-ads-in-chatgpt/)
[^83]: [blog.google](https://blog.google/products/ads-commerce/agentic-commerce-ai-tools-protocol-retailers-platforms/)
[^84]: [nmdoj.gov](https://nmdoj.gov/press-release/attorney-general-raul-torrez-writes-letter-to-protect-kids-from-the-dangers-of-ai-chatbots/)
[^85]: [nmcourts.gov](https://nmcourts.gov/wp-content/uploads/2026/08/D-101-CV-2023-02838-Final-FOFCOL-and-Judgment-of-the-Court.pdf)
[^86]: [useluminix.com](https://useluminix.com/reports/company-overviews/openai-financial-fact-sheet-june-2026)
[^87]: [rhinorank.io](https://rhinorank.io/blog/chatgpt-stats/)
[^88]: [gradually.ai](https://gradually.ai/en/meta-ai-statistics/)
[^89]: [sarvam.ai](https://sarvam.ai/)
[^90]: [rhinorank.io](https://rhinorank.io/blog/google-gemini-stats/)
[^91]: [cnbc.com](https://cnbc.com/2026/10/21/meta-earnings-q3-2026-live-updates.html)
[^92]: [openai.com](https://openai.com/index/introducing-chatgpt-health/)
[^93]: [nbcnews.com](https://nbcnews.com/tech/tech-news/anthropic-health-care-rcna252872)
[^94]: [ag.ny.gov](https://ag.ny.gov/press-release/2026/attorney-general-james-urges-court-protect-children-and-consumers-characterai)
[^95]: [cnbc.com](https://cnbc.com/2026/03/04/google-gemini-ai-told-user-stage-mass-casualty-attack-suit-claims.html)
[^96]: [xenospectrum.com](https://xenospectrum.com/en/chatgpt-card-device-limits-monetization/)
[^97]: [aifundingtracker.com](https://aifundingtracker.com/chatgpt-news/)
[^98]: [a16z.com](https://a16z.com/100-gen-ai-apps-7/)
[^99]: [microsoft.com](https://microsoft.com/en-us/investor/earnings/fy-2027-q1/press-release-webcast)
[^100]: [pewresearch.org](https://pewresearch.org/internet/2026/02/24/how-teens-use-and-view-ai/)
[^101]: [indianstartupnews.com](https://indianstartupnews.com/news/india-overtakes-the-united-states-as-chatgpts-largest-market-user-base-doubled-in-10-months-12780027)
[^102]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/openai-2025-financials-leaked-38-121508294.html)
[^103]: [reuters.com](https://reuters.com/commentary/breakingviews/openais-hype-machine-faces-corporate-challenge-2025-10-28/)
[^104]: [reuters.com](https://reuters.com/technology/openai-projected-least-220-million-people-will-pay-chatgpt-by-2030-information-2025-11-26/)
[^105]: [openai.com](https://openai.com/index/devday-2026-recap/)
[^106]: [explodingtopics.com](https://explodingtopics.com/blog/openai-revenue)
[^107]: [openai.com](https://openai.com/index/expanding-access-to-ai-with-chatgpt-ads/)
[^108]: [finance.yahoo.com](https://finance.yahoo.com/technology/ai/articles/perplexity-free-ai-offer-left-134540474.html)
[^109]: [om.co](https://om.co/2026/05/01/what-microsofts-10-q-says-about-openai/)
[^110]: [reuters.com](https://reuters.com/technology/nvidia-discusses-perplexity-investment-30-billion-plus-valuation-information-2026-08-24/)
[^111]: [aibusinessweekly.net](https://aibusinessweekly.net/p/perplexity-ai-statistics)
[^112]: [fastcompany.com](https://fastcompany.com/91600914/maybe-we-were-wrong-about-perplexity)
[^113]: [axios.com](https://axios.com/2025/08/26/perplexity-comet-plus-subscription)
[^114]: [cases.stretto.com](https://cases.stretto.com/public/x936/14939/PLEADINGS/1493910132680000000119.pdf)
[^115]: [ppc.land](https://ppc.land/character-ai-loses-8m-a-month-despite-2-5m-in-monthly-ad-sales/)
[^116]: [finance.yahoo.com](https://finance.yahoo.com/technology/ai/articles/disney-seeks-buy-character-ai-041300121.html)
[^117]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Character.ai)
[^118]: [cases.stretto.com](https://cases.stretto.com/public/x936/14939/PLEADINGS/1493910132680000000114.pdf)
[^119]: [sacra.com](https://sacra.com/c/character-ai/)
[^120]: [startupfortune.com](https://startupfortune.com/characterai-files-for-bankruptcy-as-disney-bids-20-million-for-its-characters/)
[^121]: [sec.gov](https://sec.gov/Archives/edgar/data/0001652044/000165204426000080/googexhibit991q32026.htm)
[^122]: [engadget.com](https://engadget.com/ai/meta-ai-already-has-1-billion-active-users-120023875.html)
[^123]: [one.google.com](https://one.google.com/about/google-ai-plans/)
[^124]: [blog.google](https://blog.google/intl/en-in/company-news/partnering-with-reliance-to-bring-the-best-of-google-ai-to-more-people-across-india/)
[^125]: [aistudio.google.com](https://aistudio.google.com/docs/pricing)
[^126]: [finance.yahoo.com](https://finance.yahoo.com/markets/stocks/articles/alphabet-inc-goog-q3-2026-050953011.html)
[^127]: [guptadeepak.com](https://guptadeepak.com/alphabet-q3-2026-earnings/)
[^128]: [fool.com](https://fool.com/earnings/call-transcripts/2026/10/21/meta-meta-q3-2026-earnings-call-transcript/)
[^129]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/)
[^130]: [datastudios.org](https://datastudios.org/post/alphabet-q3-2026-results-google-cloud-doubles-30-7-billion-capex-51-billion)
[^131]: [cnbc.com](https://cnbc.com/2026/10/26/anthropic-ipo-live-updates-ai-s-1-filing.html)
[^132]: [joneswalker.com](https://joneswalker.com/en/insights/blogs/ai-law-blog/yes-august-2-still-matters-the-eu-approved-a-high-risk-ai-delay-but-most-trans.html)
[^133]: [dwt.com](https://dwt.com/blogs/artificial-intelligence-law-advisor/2025/12/new-york-raise-act-ai-safety-rules-developers)
[^134]: [techcrunch.com](https://techcrunch.com/2026/07/20/anthropics-landmark-1-5b-copyright-settlement-is-approved/)
[^135]: [intepat.com](https://intepat.com/blog/ani-vs-openai-judgment-delhi-high-court)
[^136]: [ppc.land](https://ppc.land/openai-and-microsoft-ask-judge-to-end-10-8-million-article-copyright-case/)
[^137]: [axios.com](https://axios.com/2026/01/07/google-character-ai-lawsuits-teen-suicides)
[^138]: [chatai.guide](https://chatai.guide/news/openai-lawsuits-2026/)
[^139]: [presenc.ai](https://presenc.ai/research/openai-compute-commitments-tracker-2026)
[^140]: [epoch.ai](https://epoch.ai/publications/the-plunging-price-of-thought)
[^141]: [openai.com](https://openai.com/index/five-new-stargate-sites/)
[^142]: [wavect.io](https://wavect.io/blog/open-weight-llm-comparison-2026/)
[^143]: [tech-insider.org](https://tech-insider.org/does-siri-use-google-gemini-2026/)
