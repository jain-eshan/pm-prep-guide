---
id: i15-adtech-martech-primer
title: "Ad tech and martech: industry primer"
section: industries
order: 16
minutes: 95
level: reference
status: researched-unchecked
as_of: 2026-11-14
summary: "The industry primer research behind the Ad tech and martech brief."
group: industries
industry: i15-adtech-martech
prereqs: [i15-adtech-martech]
related: [i15-adtech-martech-companies, i15-adtech-martech-questions, i15-adtech-martech-voices]
tags: [industry-playbook, ad-tech-and-martech]
---

# Ad tech and martech: industry primer

Part of the [Ad tech and martech](#i15-adtech-martech) brief.

Full breakdowns: [Google Ads](#i15-adtech-martech-companies~google-ads), [Meta Ads](#i15-adtech-martech-companies~meta-ads), [Amazon Ads](#i15-adtech-martech-companies~amazon-ads), [The Trade Desk](#i15-adtech-martech-companies~the-trade-desk), [Media.net](#i15-adtech-martech-companies~media-net), [AppsFlyer](#i15-adtech-martech-companies~appsflyer), [MoEngage](#i15-adtech-martech-companies~moengage), [CleverTap](#i15-adtech-martech-companies~clevertap), [Braze](#i15-adtech-martech-companies~braze) and [Klaviyo](#i15-adtech-martech-companies~klaviyo). [Short cards](#i15-adtech-martech-companies~short-cards) for 9 more.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
:::

## Test yourself first

::: try
Attempt each prompt cold, out loud, in two minutes, before you read the module. Write where you got stuck.

**1. Google says AI Mode queries are growing but earn less per query than classic Search, and advertisers can no longer pick keywords. You are the PM for Google Ads: what do you do about monetising the answer box?** Name the ad format, the trust guardrail and what would change your call. Check: the Google Ads card (hook 2), strategic Q1 and bank Q36.

**2. Meera, 33, sells handloom sarees from Bhagalpur on Flipkart and has Rs 500 a day to spend. Design the first ad she runs and how she knows it paid back.** Name the starter format, the return number she sees and the trap of paying for clicks on her own orders. Check: strategic Q2, the Amazon Ads card (hook 1) and bank Q12 and Q30.

**3. A WhatsApp marketing message costs about Rs 0.86 and a utility message about Rs 0.115. You run pricing at MoEngage: how do you charge customers for WhatsApp?** Name the meter, who carries the template risk and the test. Check: the MoEngage card, strategic Q3 and bank Q35.

**4. The Trade Desk's revenue fell 0.5% and Amazon's DSP charges about 1% on open-web ads. You are its PM: cut the fee, add a product or merge into someone?** Name the buyers you protect and the number you watch. Check: The Trade Desk card (hook 4), strategic Q6 and BTC Handbook 2026 p.24[^1].

**5. India's consent duties start on 13 May 2027 and under-18s cannot be tracked or targeted. Design consent and opt-out for a push and WhatsApp tool used by a Bengaluru fintech.** Name the consent record, the child-safe default and the metric that tells you opt-outs are rising. Check: the CleverTap card, strategic Q7 and bank Q21.
:::

## Industry primer

### What job the industry does

**Ad tech and martech do one job: turn a person's intent or attention into a measurable sale, and the platform that owns the auction or the message channel keeps most of the money.**

Ad tech is the machinery that sells and buys attention: search and social platforms, retail media, connected TV (CTV), ad networks, demand-side platforms (DSPs) that buy for advertisers, exchanges and supply-side platforms (SSPs) that sell for publishers, plus measurement and attribution. Martech is the machinery that talks to people you already own: customer data platforms (CDPs), journey tools, email, push, SMS and WhatsApp. Ad tech rents reach from strangers, martech converts and retains known users, and the two meet at the customer ID, the consent record and the conversion event.

The buyer is rarely the user. A performance marketer or a D2C founder buys ads, a CMO or growth head buys a martech suite, and the end user never chose to be targeted or messaged. That gap is why this industry is run on measurement (did it cause a sale) and on rules (did the person agree).

::: idea
Ask four questions of any product here: who owns the auction or the channel, what is the billing meter (click, thousand impressions, percent of spend, message, seat), how is the sale measured, and what consent or rule can switch the signal off.
:::

| Layer | Example | What it sells | Billing meter |
|---|---|---|---|
| Closed platform | Google Search, Meta, Amazon, YouTube | Intent or attention inside its own walls | Click, impression, conversion |
| Open-web ad tech | The Trade Desk, AdX, SSPs, ad networks | Reach on other people's sites and apps | Percent of spend, per-thousand fees |
| App and retail ad tech | AppLovin, Criteo, Taboola, retail media networks | Installs, product sales | Cost per install, per sale |
| Measurement | AppsFlyer, Adjust, clean rooms, MMM | Proof of lift | Subscription, event volume |
| Martech | Braze, Klaviyo, MoEngage, CleverTap | Owned-audience messages | Subscription tied to users or profiles, plus message cost |

### How the money works

**Platforms sell attention by auction and take almost the whole fee, while open-web vendors and martech vendors earn a thin slice of someone else's spend or a software subscription.**

| Revenue line | Who pays | Meter and size | As of | Chip |
|---|---|---|---|---|
| Google Search and other | Advertisers | Per click, by auction. $63.35B, up 12 percent | Qtr to 30 Sep 2026 |[^2] |
| YouTube ads | Advertisers | Per view or impression. $11.2B, up 9.2 percent | Qtr to 30 Sep 2026 |[^3] |
| Google Network | Advertisers, share to publishers | $7.46B, up 1.4 percent; the open-web line is barely growing | Qtr to 30 Sep 2026 |[^2] |
| Meta advertising | Advertisers | Per impression. $63.06B, up 26 percent; impressions up 10 percent and price per ad up 14 percent | Qtr to 30 Sep 2026 |[^4] |
| Amazon advertising | Sellers, brands | Sponsored ads. $19.64B, up 10.9 percent (about 12 percent ex currency; Prime Day moved to Q2) | Qtr to 30 Sep 2026 |[^5][^6] |
| DSP fee | Advertisers | The Trade Desk takes about 21.6 percent of gross spend (2025, on $13.4B) | FY2025 |[^7] |
| Exchange fee | Publishers | Google AdX took 20 percent of each open-web display transaction, per the court | 2025 ruling |[^8] |
| App ad network | App developers, brands | AppLovin revenue $2.18B, up 55 percent; adjusted EBITDA margin 84 percent | Qtr to 30 Sep 2026 |[^9] |
| Lifecycle software | Brands | Klaviyo $387.2M, net revenue retention 108 percent; Braze $227.2M, retention 110 percent | Sep and Jul 2026 |[^10][^11] |
| WhatsApp messages | Brands, via BSPs | Per message since 1 Jul 2025; India marketing rate Rs 0.8631 against Rs 0.115 for utility (before 18 percent GST, one source) | 2026 |[^12][^13] |
| Indian engagement software | Brands | CleverTap Rs 523.1 crore in FY25; MoEngage Rs 311.5 crore in FY24 | FY25, FY24 |[^14][^15] |

Two meters explain most product decisions. Platforms charge on outcome-adjacent events (click, impression, conversion), so every new ad surface (AI answers, Reels, retail search) is a new auction inventory, and the PM question is whether extra ad load costs user trust. Martech vendors charge on seats or profiles plus message cost, so their growth leans on net revenue retention and on how many channels a customer turns on.

The newest line is the AI answer box. OpenAI said ChatGPT ads reached a $1B annualised run rate in under 200 days from a February 2026 pilot and opened self-serve in India with a Rs 725 daily minimum; Free and Go users see ads, paid tiers and minors do not.[^16][^17]

#### Chart: where the money goes
<figure class="chart"><figcaption><b>Global ad spend by channel, 2026 forecast (USD billion)</b> <em>USD billion</em><span class="cs"> WARC forecast of 8 Oct 2026: total $1,343.0B, up 11.9 percent. Social, search and retail media together are 66.4 percent of spend (calculated here: 892.4 divided by 1,343.0). TV is forecast to fall 1.8 percent in 2027. Other forecasters differ: Dentsu (27 May 2026) puts 2026 at about $1.06 trillion and WPP Media (16 Jun 2026) at $1.3 trillion, so use the shape, not the decimal.[^18][^19]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Global ad spend by channel, 2026 forecast (USD billion) (USD billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">100.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">200.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">300.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">400.0</text><text class="ax" x="146" y="45.0" text-anchor="end">Social</text><rect class="bar s1" x="152" y="24.9" width="481.4" height="30.7"/><text class="vl" x="637.4" y="44.0">394.6</text><text class="ax" x="146" y="91.0" text-anchor="end">Search</text><rect class="bar s1" x="152" y="70.9" width="360.8" height="30.7"/><text class="vl" x="516.8" y="90.0">295.7</text><text class="ax" x="146" y="137.0" text-anchor="end">Retail media</text><rect class="bar s1" x="152" y="116.9" width="246.6" height="30.7"/><text class="vl" x="402.6" y="136.0">202.1</text><text class="ax" x="146" y="183.0" text-anchor="end">TV</text><rect class="bar s1" x="152" y="162.9" width="215.0" height="30.7"/><text class="vl" x="371.0" y="182.0">176.2</text><text class="ax" x="146" y="229.0" text-anchor="end">Online video</text><rect class="bar s1" x="152" y="208.9" width="67.3" height="30.7"/><text class="vl" x="223.3" y="228.0">55.2</text></svg></figure>

### Value chain and who captures value

**On the open web the advertiser's dollar passes through many hands, while inside Google, Meta and Amazon it goes straight to one seller, which is why the closed platforms win share.**

```diagram
type: tree
title: Open-web programmatic chain, from advertiser to publisher (take rates where sourced)
tree: |
  Advertiser (brand, D2C founder, app studio)
    Agency or holding company (planning, buying fee, rates not sourced here)
      DSP (The Trade Desk about 21.6 percent of gross spend, Google DV360, Amazon DSP)
        Data and verification (audience data fees, viewability and fraud checks, rates vary)
          Exchange and SSP (Google AdX 20 percent in the court record, Magnite, PubMatic, Index Exchange)
            Publisher ad server (Google Ad Manager)
              Publisher (news site, app, CTV channel)
```

| Layer | Who captures margin | Squeeze | Chip |
|---|---|---|---|
| Closed platform (search, social, retail) | The platform itself; no DSP or SSP between advertiser and inventory | Regulators and advertiser fatigue |[^2] |
| DSP | Buyer-side tool, 20 percent range | Agency pressure, Amazon DSP, fee cuts |[^20] |
| Exchange and ad server | Google, which court found held both ends | US remedy rejected a forced AdX sale; EU still pushing a structural fix |[^21] |
| Publisher | Whatever remains | Only 54.0 percent of programmatic spend became qualified impressions for stronger advertisers, 32.1 percent for weaker ones |[^22] |
| Measurement | Attribution and clean-room vendors | Platforms mark their own homework; Google retired its Attribution Reporting API in 2025 |[^23] |

The ANA benchmark counts spend that reaches fraud-free, viewable, measurable, non-made-for-advertising impressions. Its market-level index was 43.3 percent in Q1 2026, and made-for-advertising share rose to 1.1 percent from 0.4 to 0.6 percent in 2025, so the "ad tech tax" is partly waste rather than fees.[^22] For a PM, the opening is waste removal: supply-path pruning, curation, and outcome-based buying that pays only for qualified impressions.

### Path of a search ad, from query to paid click

**A search ad is won in a per-query auction where bid alone does not decide: quality and context set the rank, and the winner usually pays less than its maximum bid.**

```diagram
type: flow
title: Path of a search ad, from query to paid click
steps:
  - Query arrives | A person types or speaks a query, and Google reads the words plus location, device and time.
  - Eligibility | Advertisers whose keywords, AI Max matching or Performance Max signals fit the query enter, and ads below a quality threshold are dropped.
  - Ad Rank auction | Each ad location runs its own auction scoring bid, expected click rate, relevance, landing page, context and expected impact of assets.
  - Ad shown | The winners render with assets such as links and phone numbers, in positions above or below the organic results.
  - Click and price | The advertiser is billed per click, often below its maximum bid, with a higher rank gap raising certainty and cost.
  - Conversion measured | A tag or imported event reports a sale or lead, subject to consent signals.
  - Bidding learns | Automated bidding and budgets adjust toward the target cost or return on the next query.
```

The mechanics come from Google's own help pages: Ad Rank is calculated twice per auction (eligibility, then position) and quality can let a lower bid win a higher position at a lower price.[^24][^25] A court also found that Google used its market power to raise text-ad prices without a competitive check, so how Google tunes price and quality is a regulated topic, not just a product one.[^26]

PM implication: every step is a lever. Eligibility is where AI Max widens matching into searches that earlier had no ad, Ad Rank is where quality competes with money, and conversion measurement is where privacy rules bite. Meanwhile Alphabet's search line grew 12 percent year on year but only $79M over the prior quarter, so the growth question is pricing and new surfaces, not just more queries.[^2]

### Path of a lifecycle message, from user event to opened message

**A lifecycle message is a chain of gates: an event, a consent check, a channel choice, a carrier hand-off, and a delivery reputation test, and failing any one of them silently kills the send.**

```diagram
type: flow
title: Path of a lifecycle message, from user event to opened message
steps:
  - User event | The app or site SDK sends an event such as cart abandoned to the engagement tool, for example Braze, Klaviyo, MoEngage or CleverTap.
  - Journey and consent | The journey decides entry, frequency caps and channel, and drops anyone who has not agreed or has opted out.
  - Channel and timing | The tool picks push, email or WhatsApp and a send time, weighing message cost and fatigue.
  - Hand-off | Push goes to FCM or Apple's service, email to a sending server signed with SPF, DKIM and DMARC, WhatsApp to an approved template through a provider.
  - Delivery gate | Gmail and Yahoo check authentication, one-click unsubscribe and the spam-complaint rate before the inbox.
  - Open and click | The device or inbox reports an open or tap, which is the first signal a PM sees.
  - Conversion and holdout | The sale is credited to the journey, ideally against a holdout group that got no message.
```

Each channel has a different failure mode and a different cost. Push is almost free but its open report is weak: FCM reports opens only for notifications received while the app is in the background.[^27] Email is cheap but guarded: senders above 5,000 messages a day to Gmail need SPF, DKIM and DMARC and one-click unsubscribe on marketing mail, and a user-reported spam rate at or above 0.3 percent removes access to Gmail's help.[^28][^29] WhatsApp is the highest-intent channel and the most expensive: per-message pricing since 1 July 2025, a free 24-hour reply window, and a free 72-hour window when a Click to WhatsApp ad starts the chat.[^12]

In India, SMS also runs through telecom rules. TRAI's third amendment to the commercial communications rules, announced 18 September 2026, requires misused headers or templates to be suspended within six hours and limits inquiry-based messages to seven days after the inquiry.[^30] The PM implication: choose the channel by cost and by the gate it must pass, and measure with holdouts because opens are noisy. Apple's mail privacy feature also inflates email opens (the mechanism is known, the size is not quoted here). <span class="badge unconfirmed">Unconfirmed</span>

### Market structure and shares

**Three sellers, Alphabet, Meta and Amazon, hold about three-fifths of global ad spend outside China, social, search and retail media are two-thirds of spend, and India is already majority digital.**

Full breakdowns: [Google Ads](#i15-adtech-martech-companies~google-ads), [Meta Ads](#i15-adtech-martech-companies~meta-ads), [Amazon Ads](#i15-adtech-martech-companies~amazon-ads), [The Trade Desk](#i15-adtech-martech-companies~the-trade-desk), [Media.net](#i15-adtech-martech-companies~media-net), [AppsFlyer](#i15-adtech-martech-companies~appsflyer), [MoEngage](#i15-adtech-martech-companies~moengage), [CleverTap](#i15-adtech-martech-companies~clevertap), [Braze](#i15-adtech-martech-companies~braze) and [Klaviyo](#i15-adtech-martech-companies~klaviyo). [Short cards](#i15-adtech-martech-companies~short-cards) for 9 more.

#### Global spend by channel and by player

Forecasters disagree on the total, so cite the source with the number.

| Forecaster | 2026 total | Growth | Date | Chip |
|---|---|---|---|---|
| WARC | $1,343.0B | 11.9 percent | 8 Oct 2026 |[^19][^18] |
| WPP Media | $1.3 trillion ex US political | 8.9 percent | 16 Jun 2026 |[^31][^32] |
| Dentsu | About $1.06 trillion | 5.0 percent; digital 69 percent of spend | 27 May 2026 |[^33] |

By player, Alphabet, Amazon and Meta take 59.7 percent of global spend outside China ($659.6B) in WARC's October view, up from 56.1 percent in 2025; WPP Media's June figure for the same three is 57.6 percent.[^18][^34][^31] Channel growth differs sharply: Dentsu sees retail media up 12.3 percent, CTV up 11.5 percent, search up 3.4 percent and linear TV flat in 2026, while WARC's search figure is 14.2 percent, another reason to name the forecaster.[^33][^18] WPP puts generative search at $5.1B in 2026 and projects over $100B by 2030, so AI answers are a tiny but fast-growing ad surface.[^31]

For the 2025 split by player type, Magna's June 2025 update counted core search at $217B, retailer search at $140B, social at $242B and CTV at $23B, but it flagged internal inconsistencies, so treat it as a rough guide.[^35]

#### Chart: ad revenue by seller
<figure class="chart"><figcaption><b>Advertising revenue by seller, quarter to 30 Sep 2026 (USD billion)</b> <em>USD billion</em><span class="cs"> One quarter each, as reported: Google advertising (Search and other, YouTube ads, Network), Meta advertising, Amazon advertising services, AppLovin revenue, The Trade Desk revenue. The Trade Desk and AppLovin are ad tech vendors whose revenue is a fee, not the ad spend they carry. As of 30 Sep 2026.[^2][^4][^5][^9][^36]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Advertising revenue by seller, quarter to 30 Sep 2026 (USD billion) (USD billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">25.00</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">50.00</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">75.00</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">100.00</text><text class="ax" x="146" y="45.0" text-anchor="end">Google ads</text><rect class="bar s1" x="152" y="24.9" width="400.2" height="30.7"/><text class="vl" x="556.2" y="44.0">82.01</text><text class="ax" x="146" y="91.0" text-anchor="end">Meta ads</text><rect class="bar s1" x="152" y="70.9" width="307.7" height="30.7"/><text class="vl" x="463.7" y="90.0">63.06</text><text class="ax" x="146" y="137.0" text-anchor="end">Amazon ads</text><rect class="bar s1" x="152" y="116.9" width="95.8" height="30.7"/><text class="vl" x="251.8" y="136.0">19.64</text><text class="ax" x="146" y="183.0" text-anchor="end">AppLovin</text><rect class="bar s1" x="152" y="162.9" width="10.6" height="30.7"/><text class="vl" x="166.6" y="182.0">2.18</text><text class="ax" x="146" y="229.0" text-anchor="end">The Trade Desk</text><rect class="bar s1" x="152" y="208.9" width="3.6" height="30.7"/><text class="vl" x="159.6" y="228.0">0.74</text></svg></figure>

#### Chart: growth by line
<figure class="chart"><figcaption><b>Latest quarter growth, year on year (percent)</b> <em>percent</em><span class="cs"> The Trade Desk is left off the bars because it fell 0.5 percent. Lines differ (ad revenue, software subscription, vendor revenue), so read as direction. Amazon ads is distorted by Prime Day moving to Q2 in 2026; Amazon says about 12 percent excluding currency. Quarters to 30 Sep 2026 except Braze (31 Jul 2026).[^9][^4][^11][^10]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Latest quarter growth, year on year (percent) (percent)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">15.0</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">30.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">45.0</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">60.0</text><text class="ax" x="146" y="36.4" text-anchor="end">AppLovin</text><rect class="bar s1" x="152" y="22.3" width="447.3" height="18.6"/><text class="vl" x="603.3" y="35.4">55.0</text><text class="ax" x="146" y="65.1" text-anchor="end">Braze</text><rect class="bar s1" x="152" y="51.1" width="213.1" height="18.6"/><text class="vl" x="369.1" y="64.1">26.2</text><text class="ax" x="146" y="93.9" text-anchor="end">Meta ads</text><rect class="bar s1" x="152" y="79.8" width="211.5" height="18.6"/><text class="vl" x="367.5" y="92.9">26.0</text><text class="ax" x="146" y="122.6" text-anchor="end">Klaviyo</text><rect class="bar s1" x="152" y="108.6" width="203.3" height="18.6"/><text class="vl" x="359.3" y="121.6">25.0</text><text class="ax" x="146" y="151.4" text-anchor="end">Google Search</text><rect class="bar s1" x="152" y="137.3" width="97.6" height="18.6"/><text class="vl" x="253.6" y="150.4">12.0</text><text class="ax" x="146" y="180.1" text-anchor="end">Amazon ads</text><rect class="bar s1" x="152" y="166.1" width="88.7" height="18.6"/><text class="vl" x="244.7" y="179.1">10.9</text><text class="ax" x="146" y="208.9" text-anchor="end">YouTube ads</text><rect class="bar s1" x="152" y="194.8" width="74.8" height="18.6"/><text class="vl" x="230.8" y="207.9">9.2</text><text class="ax" x="146" y="237.6" text-anchor="end">Google Network</text><rect class="bar s1" x="152" y="223.6" width="11.4" height="18.6"/><text class="vl" x="167.4" y="236.6">1.4</text></svg></figure>

Read the growth chart as a split: platforms with owned demand and AI ranking (Meta, Google Search, AppLovin) grow fast, while open-web lines (Google Network, The Trade Desk) are flat. The Trade Desk's Q3 revenue fell 0.5 percent to $736M, with adjusted EBITDA margin down to 36 percent and a Q4 floor of $755M.[^36] Its CEO said the company is still operating below the level of growth it expects.[^36]

#### India ad market

| Item | Figure | As of | Chip |
|---|---|---|---|
| Total ad market | Rs 1,55,105 crore, up 12 percent (expanded definition) | 2025 |[^37] |
| Digital | Rs 93,156 crore, 60 percent share, up 22 percent | 2025 |[^37] |
| 2026 projection | About Rs 1,74,605 crore; digital about Rs 1,11,976 crore, 64 percent | 2026 |[^38] |
| Quick commerce ads | About Rs 4,000 crore in 2025, about Rs 6,000 crore in 2026 | 2025 to 2026 |[^38] |
| Linear TV | About Rs 32,855 crore, flat | 2026 projection |[^38] |

On the narrower legacy definition the market is Rs 1,15,291 crore with 46 percent digital in 2025, so check which definition a source uses before quoting digital share.[^37] MSME digital spend (Rs 35,814 crore in 2025) is a big part of the expanded total, which is why Meta, Google and quick commerce sellers target small sellers.[^37]

#### Chart: India digital and traditional
<figure class="chart"><figcaption><b>India advertising by medium, 2025 actual and 2026 projected (Rs crore)</b> <em>Rs crore</em><span class="cs"> Pitch Madison Advertising Report 2026, expanded definition (includes quick commerce and MSME digital spend). 2025: total Rs 1,55,105 crore, digital 60 percent. 2026 projection: total about Rs 1,74,605 crore, digital about 64 percent. Traditional for 2026 is the legacy-series figure, so digital plus traditional sums to the total (calculated).[^37][^38]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="India advertising by medium, 2025 actual and 2026 projected (Rs crore) (Rs crore)"><line class="g" x1="52" x2="662" y1="248.0" y2="248.0"/><text class="ax" x="46" y="252.0" text-anchor="end">0</text><line class="g" x1="52" x2="662" y1="190.5" y2="190.5"/><text class="ax" x="46" y="194.5" text-anchor="end">50,000</text><line class="g" x1="52" x2="662" y1="133.0" y2="133.0"/><text class="ax" x="46" y="137.0" text-anchor="end">100,000</text><line class="g" x1="52" x2="662" y1="75.5" y2="75.5"/><text class="ax" x="46" y="79.5" text-anchor="end">150,000</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">200,000</text><text class="ax" x="204.5" y="264" text-anchor="middle">2025</text><rect class="bar s1" x="97.8" y="140.9" width="213.5" height="107.1"/><text class="vl in" x="204.5" y="198.4" text-anchor="middle">93,156</text><rect class="bar s2" x="97.8" y="69.6" width="213.5" height="71.2"/><text class="vl in" x="204.5" y="109.2" text-anchor="middle">61,949</text><text class="ax" x="509.5" y="264" text-anchor="middle">2026 projected</text><rect class="bar s1" x="402.8" y="119.2" width="213.5" height="128.8"/><text class="vl in" x="509.5" y="187.6" text-anchor="middle">111,976</text><rect class="bar s2" x="402.8" y="47.2" width="213.5" height="72.0"/><text class="vl in" x="509.5" y="87.2" text-anchor="middle">62,629</text></svg><div class="lg"><span><i class="sw s1"></i>Digital</span><span><i class="sw s2"></i>Traditional</span></div></figure>

#### Vendor shares in ad tech and martech

Reliable share-of-market figures for vendors are not public, so this guide gives revenue, growth and structure instead.

| Vendor | Latest figure | Role | Chip |
|---|---|---|---|
| Google (AdX and ad server) | AdX had roughly nine times the share of its next competitor | Exchange |[^8] |
| Klaviyo | Over 211,000 customers; 4,725 above $50K annual recurring revenue; FY26 revenue guide about $1.54B | E-commerce lifecycle |[^10] |
| Braze | 2,789 customers; revenue $738.2M in FY to 31 Jan 2026 | Mobile engagement |[^11][^39] |
| CleverTap | Rs 523.1 crore, up about 17.9 percent | Indian mobile engagement |[^14] |
| MoEngage | Rs 311.5 crore | Indian mobile engagement |[^15] |

Consolidation is the live story. On 20 October 2026 Salesforce agreed to buy Braze for $47.50 a share in cash, about $5.66B of enterprise value or about 7.7 times trailing revenue (the article's arithmetic), with closing expected in Salesforce's fiscal 2028 and subject to shareholder and regulatory approval.[^39] It puts two of the three 2025 Gartner leaders in multichannel marketing hubs under one owner.[^39] Pick this for any question on whether martech standalone vendors survive.

### Rules and regulators

**Four rule families set the roadmap: competition (ad tech and search), privacy and consent, messaging rules, and platform self-rules; the detail goes to the step-by-step section.**

| Rule | Regulator | What it does | Status and date | Chip |
|---|---|---|---|---|
| US v. Google, ad tech | US court (E.D. Va.) | Rejected AdX sale and open-sourcing the auction logic; accepted most behavioural remedies | Order 2 Sep 2026; final judgment papers due 2 Oct; Google plans appeal |[^21] |
| US v. Google, search | US court (D.D.C.) | Bars exclusive distribution deals; no Chrome sale; no query-level data to advertisers | Remedies 2 Sep 2025; final judgment stage Dec 2025 |[^40][^26] |
| EU ad tech decision | European Commission | EUR 2.95B fine; says only a structural remedy ends the conflict | Decision 5 Sep 2025; Google annulment action 12 Jan 2026; no remedy decision found |[^41][^42] |
| DMA pay-or-consent | European Commission | EUR 200M fine on Meta; less-personalised ad choice | Fine Apr 2025; new EU choice from Jan 2026 |[^43] |
| WhatsApp data sharing | CCI, NCLAT, Supreme Court | Rs 213.14 crore penalty upheld; consent framework; CCI appeal on five-year ad-data ban pending | Supreme Court hearing Feb 2026 |[^44] |
| DPDP Rules | MeitY, Data Protection Board | Consent managers from 13 Nov 2026; notice, consent and children's data duties from 13 May 2027, including limits on tracking and targeted ads to children | Phased |[^45] |
| TRAI commercial communications | TRAI | Third amendment tightens headers, templates, consent registry, automated calls | Announced 18 Sep 2026 |[^30] |
| Chrome cookies | Google, UK CMA | Privacy Sandbox ad APIs retired; cookies stay; CMA released Google from commitments | Oct 2025 |[^23][^46] |
| Gmail and Yahoo bulk-sender rules | Google, Yahoo (private) | SPF, DKIM, DMARC; one-click unsubscribe; spam rate under 0.3 percent | Since 1 Feb 2024 |[^28] |
| WhatsApp pricing | Meta (private) | Per-message pricing; higher marketing rate from 1 Jan 2026 | Rate card 1 Apr 2026 |[^12] |

Not confirmed here: ASCI influencer rules, India's dark-pattern guidelines, the online-gaming ad ban, Apple's tracking prompt dates and US state privacy laws. <span class="badge unconfirmed">Unconfirmed</span> They are covered in the {ref} step-by-step section, which another writer owns. For a PM, three consequences matter: the open-web fix is behavioural, not a break-up, so Google's ad stack stays integrated for now; India's consent regime starts biting on 13 May 2027, so consent records and child-safe targeting need building this year; and messaging channels are now policed by both the regulator and the carrier platform.

### The rules, step by step {ref}

**Ad tech and martech are being reshaped by 18 live or pending rules, and the pattern is that courts and regulators are choosing conduct rules over break-ups, while privacy rules keep tightening the data that targeting and messaging run on.**

Each entry gives what the rule says, who gains, who loses, and status with a date. "An inference" marks the guide's own inference on who gains or loses. Status is as of 13 Nov 2026 and rests on the sources named, so check a primary court or regulator page before quoting a date in an interview.

#### 1. US v. Google (ad tech): liability and remedies

- **What it says.** In April 2025 the court found Google illegally locked publishers into its ad exchange, and did not find Google's advertiser-side tools unlawful.[^42] On 2 Sep 2026 Judge Brinkema rejected the divestiture of AdX and the open-sourcing of the DFP auction logic, and accepted most behavioural remedies as modified.[^21] Per a later unsealing, the ordered terms include DFP interoperating with other exchanges including Prebid, AdWords not routing bids to AdX and DFP unless advertisers instruct it, exportable DFP and AdX data for publishers, and a monitor and technical committee for six years against the 15 years plaintiffs sought. DV360 was spared.[^47][^48]
- **Who gains.** Google keeps AdX and DFP. An inference: Prebid, rival exchanges (Magnite, PubMatic, Index) and publishers using header bidding gain a fairer path to Google's demand.
- **Who loses.** The DOJ lost its break-up. Publishers lose the escrow fund the plaintiffs proposed, which the judge declined.[^47]
- **Status.** A joint proposed final judgment was due 2 Oct 2026, and Google has said since April 2025 it will appeal the liability finding; the research read no confirmed appeal filing on the remedies.[^21] Google Network revenue was $7.46 billion in Q3 2026, up about 1 percent.[^49] Affects: Google, Media.net, Microsoft (Xandr), Amazon.

#### 2. US v. Google (search): remedies and Chrome

- **What it says.** Judge Mehta found in Aug 2024 that Google illegally maintained its search monopoly, issued a 230-page remedies ruling on 2 Sep 2025 that rejected a Chrome sale, and entered final judgment on 5 Dec 2025.[^50] Terms: no exclusive contracts for Search, Chrome, Assistant and Gemini; default deals expire after one year; data sharing at marginal cost; search syndication for five years with a cap of 40 percent of annual US queries in year one; a five-member technical committee; 31 days' notice of ad auction changes; choice screens.[^50]
- **Who gains.** An inference: Microsoft Bing, DuckDuckGo, Perplexity and OpenAI gain query and index access; browsers and OEMs lose the guaranteed default payment.
- **Who loses.** Google loses exclusivity and some data advantage; the DOJ lost the Chrome divestiture. The 31-day notice on ad auction changes is a direct constraint on the Ads team's pricing and ranking releases (an inference).
- **Status.** Google filed a notice of appeal on 16 Jan 2026, and the DOJ and states cross-appealed in Feb 2026 to restore the Chrome divestiture.[^51] On 7 May 2026 Judge Mehta denied, without prejudice, Google's request for a partial stay.[^48] Google filed its opening appeal brief on 22 May 2026.[^140] Oral argument is set for January 2027.[^110]

#### 3. FTC v. Meta: outcome

- **What it says.** On 18 Nov 2025 Judge Boasberg ruled that Meta does not hold a monopoly in social networking, which defeated the FTC's bid to spin off Instagram and WhatsApp.[^52]
- **Who gains.** Meta keeps one ad system across Facebook, Instagram, WhatsApp and Threads, which matters for click-to-message and cross-app ranking.
- **Who loses.** The FTC; an inference: TikTok, Snap and Pinterest lose the argument that Meta's reach was won by buying rivals.
- **Status.** The FTC announced on 20 Jan 2026 that it will appeal; the research read no court or schedule.[^53]

#### 4. EU ad-tech decision and fine

- **What it says.** On 5 Sep 2025 the Commission fined Google 2.95 billion euros under Article 102 (case AT.40670) for self-preferencing across the publisher ad server and programmatic buying. The redacted decision was published 14 Jan 2026.[^41]
- **Who gains.** An inference: European publishers and rival exchanges. The Commission's position is that only divesting part of the services would cure the conflict of interest.[^42]
- **Who loses.** Google. On 13 Nov 2025 it offered behavioural fixes only: AdX bids to rival ad servers, removing Unified Pricing Rules, no First Look or Last Look, and an independent trustee for three years.[^41]
- **Status.** Google filed an annulment action (T-794/25) on 12 Jan 2026, and the appeal does not suspend its remedy duties. As of the latest source checked (2 Sep 2026) the Commission had announced no decision on the remedy, after the US court declined a break-up.[^42]

#### 5. EU DMA: pay-or-consent and less personalised ads

- **What it says.** In April 2025 the Commission fined Meta 200 million euros under the DMA for its "Subscription for No Ads" model, and Meta appealed on 2 Jul 2025. Meta's Less Personalized Ads option launched in Nov 2024 and Meta says it uses 90 percent less data.[^54]
- **Who gains.** Users get a choice screen; an inference: contextual and first-party-data advertisers gain relative reach.
- **Who loses.** Meta's EU ad yield; the ad-free subscription is priced at 5.99 euros a month on desktop and 7.99 on mobile.[^54]
- **Status.** Meta rolled out revised choice flows in Jan 2026, with a non-dismissible reminder for users who clicked "OK" due in Jan 2027. On 17 Mar 2026 consumer group BEUC argued the new model still breaches the DMA, GDPR and unfair-practices law.[^55] The research read no Commission verdict on the 2026 model. Meta also began ads on WhatsApp Channels and Status in the EU from 6 Mar 2026, with personal chats unchanged.[^54]

#### 6. Apple ATT and the challenges to it

- **What it says.** ATT (iOS 14.5, April 2021) forces an opt-in prompt before an app tracks across apps, and consent for ad profiling fell to roughly 11 to 15 percent.[^56]
- **Who gains.** Apple (App Store and its own ads, per the Italian finding) and, an inference, large first-party-data platforms that adapted more easily. **Who loses.** Smaller developers and advertisers with higher costs.[^56]
- **Status.** France fined Apple 150 million euros on 31 Mar 2025 and Italy fined it 98.6 million euros on 22 Dec 2025 for making developers ask users twice.[^56] On 17 Aug 2026 Germany's Bundeskartellamt closed its probe after Apple agreed to neutral prompt wording, to let developers combine its prompt with their own, and to a seven-year trustee.[^57] Measurement is moving to AdAttributionKit, reported to cover 77 percent of referral-based App Store conversions (industry data).[^56]

#### 7. Chrome cookies and Privacy Sandbox wind-down

- **What it says.** On 22 Apr 2025 Google said it would keep third-party cookies in Chrome and add no new prompt.[^58] On 17 Oct 2025 it retired Topics, Protected Audience, Attribution Reporting, IP Protection and other Privacy Sandbox APIs; CHIPS, FedCM and Private State Tokens remain.[^46]
- **Who gains.** Cookie-based ad tech and publishers. In June 2025 the CMA reported publisher revenue fell about 30 percent when using Privacy Sandbox tools instead of cookies.[^59]
- **Who loses.** Firms that built Privacy Sandbox products; privacy advocates. The UK CMA released Google from its commitments over the objection of all 15 consultation respondents.[^46]
- **Status.** Settled for now. The identity bet for ad tech is back on UID2, clean rooms and first-party data, not a Google replacement.

#### 8. India: DPDP Act and Rules

- **What it says.** The Rules were issued on 14 Nov 2025 (the instruments are dated 13 Nov 2025 per another source, so dates below are computed).[^60][^61] Consent managers must register with the Data Protection Board from 13 Nov 2026 (today), core duties for businesses start 13 May 2027, and verifiable parental consent is needed for anyone under 18.[^61] Penalties reach Rs 250 crore per breach, and a consent manager needs Rs 2 crore of net worth.[^60]
- **Who gains.** Consent managers and consent-platform vendors; users get one place to withdraw consent. **Who loses.** Martech and ad tech that rely on bought or inferred audiences, and any product that profiles under-18s (an inference; the Act's ban on targeted ads to children is from background). <span class="badge unconfirmed">Unconfirmed</span>
- **Status.** As of Aug 2026 the Board had no reported chair or members, and as of 21 Oct 2026 no Board application process or consent manager interoperability framework was published. Secondary reports of a shorter 18-month period were not backed by a Gazette document.[^61]

#### 9. India: CCI orders on Google and Meta/WhatsApp

- **What it says.** Google: in Oct 2022 the CCI fined it Rs 1,337.76 crore on Android (upheld by the NCLAT in Mar 2023) and Rs 936.44 crore on Play (cut to Rs 216.69 crore). On 1 Aug 2025 it consolidated and widened an ad tech probe on a complaint by the Alliance of Digital India Foundation (members include Paytm), alleging tying of DFP to AdX and of DV360 to AdX, and last-look advantages.[^62]
- **Meta/WhatsApp.** The CCI penalised Meta Rs 213.14 crore in Nov 2024 over WhatsApp's 2021 privacy policy. In Nov 2025 the NCLAT upheld the penalty and reversed the finding that Meta used messaging dominance to protect its advertising position, and on 13 Jan 2026 Meta and WhatsApp appealed to the Supreme Court.[^63]
- **Who gains and loses.** An inference: Indian publishers and ad tech (Media.net, Paytm as complainant) gain from the Google ad tech probe; Google and Meta lose room to bundle. **Status.** The Director General's investigation and the Supreme Court appeal are both pending, with no order dates read.

#### 10. India: TRAI commercial communications and DLT

- **What it says.** TRAI's Third Amendment to the 2018 regulations (press release 18 Sep 2026) adds AI/ML detection of spam senders, three unique complaints in ten days as a trigger (down from five) when the sender is also flagged, a seven-day window for messages after a customer inquiry, suspension of misused headers or templates within six hours, and a termination charge of "up to 0.05 per minute" on unregistered A2P calls (currency not stated in the release).[^30]
- **Who gains.** Consumers; compliant senders using registered headers and templates on the DLT platform. **Who loses.** Telemarketers whose resources are disconnected for one year when they misuse a header, and senders on legacy consents that cannot be verified.[^30]
- **Status.** Final regulations introduced 18 Sep 2026; the release states no effective date, so do not quote a start date. <span class="badge unconfirmed">Unconfirmed</span>

#### 11. WhatsApp Business: pricing per message

- **What it says.** Since 1 Jul 2025 Meta charges per delivered template message by category and country. Marketing is always charged; utility and authentication are charged outside an open service window; a 72-hour free window follows a Click-to-WhatsApp ad.[^12] From 1 Oct 2026, service messages beyond 1,000 free a month per number, and utility messages inside an open window, became chargeable.[^64]
- **India specifics.** India's marketing rate rose on 1 Jan 2026 and its authentication-international rate on 1 Apr 2026. Customers billed to India must move accounts to rupee billing by 31 Dec 2026 or message delivery stops from 1 Jan 2027.[^64] One vendor blog lists the marketing base rate at Rs 0.8631 a message.[^65]
- **Who gains.** Meta; businesses that run conversations from ads. **Who loses.** Brands that blast marketing templates, and martech and BSP vendors (MoEngage, CleverTap, Gupshup) whose customers see a higher bill. An inference.
- **Status.** Live. Marketing Messages API users can set a maximum price per marketing message in 2026.[^64]

#### 12. India: ASCI influencer and dark-pattern rules

- **What it says.** The ASCI influencer guidelines as described in May 2026 require the label (#Ad, #Sponsored) as the first caption line, a verbal and text disclosure in the first 10 seconds of video, and persistent disclosure for AI virtual influencers. ASCI scans with its National Advertising Monitoring Service and can refer repeat cases to the CCPA, which can fine up to Rs 10 lakh on individuals and Rs 50 lakh on entities.[^66]
- **Dark patterns.** ASCI's 2024 "Conscious Patterns" report found 52 of 53 top Indian apps used dark patterns; ASCI says its guidelines complement the CCPA's dark-pattern rules.[^67] The research did not confirm the CCPA list of 13 patterns from a source checked. <span class="badge unconfirmed">Unconfirmed</span>
- **Who gains.** Consumers; compliant creator agencies. **Who loses.** Brands relying on undisclosed gifting and apps with drip pricing or countdown timers. **Status.** Live; no effective date stated in the source.

#### 13. India: the online gaming ban and its effect on ads

- **What it says.** The Promotion and Regulation of Online Gaming Act, 2025 banned real-money gaming, which had been a top advertiser category. Real-money gaming was about 11 percent (Rs 80 billion) of an India digital ad market of Rs 700 billion, per EY and Dream11, and about 7.8 percent of overall ad revenue.[^68]
- **Who loses.** IPL, which lost about Rs 15 billion or 25 percent of an estimated Rs 60 billion of ad revenue; Meta, broadcasters and creators. Elara Capital estimated digital ad growth would slow by 300 basis points to 7.5 percent.[^68]
- **Who gains.** An inference: advertisers priced out of auctions (D2C, fintech, edtech) get cheaper inventory, and free-to-play studios such as Zynga turn to ad-led models. **Status.** In force since Aug 2025 (enactment date not given in the source).

#### 14. Gmail, Yahoo and Outlook bulk-sender rules

- **What it says.** Senders of 5,000 or more emails a day to Gmail or Yahoo must pass SPF and DKIM, publish DMARC at least at p=none with a reporting address, support one-click unsubscribe (RFC 8058), and keep spam complaints under 0.3 percent, with 0.1 percent a soft target.[^69]
- **Who gains.** Deliverability-focused ESPs and senders with clean lists. **Who loses.** Mid-sized B2B senders with partial DKIM and white-label resellers, hit hardest in 2024.[^69]
- **Status.** Enforced from Feb 2024 (soft throttling first); Outlook.com and Hotmail adopted similar rules in 2025. One author expects Google to require p=quarantine or p=reject around 2026 or 2027, which is a prediction, not a rule.[^69]

#### 15. US: CAN-SPAM

- **What it says.** Eight requirements: accurate headers, non-deceptive subject lines, ad identification, a physical postal address, a clear opt-out, opt-out rights for members, opt-outs honoured within 10 business days, and responsibility for third-party senders. Each violating email carries a penalty of up to $53,088.[^70]
- **Who gains and loses.** An inference: consumers gain little, because CAN-SPAM is opt-out and the inbox providers' rules (entry 14) bite harder in practice. Senders lose if they buy lists. **Status.** In force, penalty figure updated Jan 2024 per the FTC.

#### 16. US state privacy laws

- **What it says.** A June 2026 review counts 24 states with comprehensive privacy laws (its own summary line says 23), adding Alabama, Louisiana, Oklahoma and Vermont in 2026. Most let consumers opt out of targeted advertising and sale, require consent for sensitive data, and many require honouring browser signals such as Global Privacy Control. Cure periods are typically 30 to 60 days.[^71]
- **Who gains.** Consent-management and clean-room vendors. **Who loses.** Data brokers and retargeting advertisers. **Status.** Not all of the new laws are yet effective, and the source gives no per-state dates. <span class="badge unconfirmed">Unconfirmed</span>

#### 17. EU AI Act: ad disclosures

- **What it says.** From 2 Aug 2026 the Article 50 transparency duties apply: providers must make synthetic content detectable, and deployers must disclose deepfakes and certain AI-generated content. The provider-side machine-readable marking duty for systems already on the market is deferred to 2 Dec 2026.[^72]
- **Who gains.** Users; makers of watermarking and detection tools. **Who loses.** Generative-creative tools (Advantage+ creative, Google's AI ad assets, Canva-style makers) and advertisers using synthetic people. The source does not discuss advertising, so the ad application is an inference and needs legal confirmation. **Status.** In force since 2 Aug 2026 with the one deferral above.

#### 18. Political ads: EU transparency regulation

- **What it says.** The EU's political advertising regulation (TTPA) restricts targeting and demands transparency. Meta said it found "an untenable level of complexity and legal uncertainty", and from 6 Oct 2025 political, electoral and social-issue ads are no longer delivered in the EU.[^73]
- **Who gains.** Organic political content and broadcasters (an inference). **Who loses.** Campaigns that bought reach on Meta, and the EU ad revenue line. The Meta page points to Google taking a similar step but gives no detail, so check Google's own page before you say the same of Google. <span class="badge unconfirmed">Unconfirmed</span> **Status.** Live in the EU; Meta keeps authorisation, "paid for by" labels and the Ad Library elsewhere. The research read no India-specific political ad rule source and list it as a gap.

### Feature and product stack {fold}

**Every ad platform now sells one idea, hand the AI a goal and a budget, and every martech vendor sells the same four channels plus an AI agent, so a good answer names the limit of one feature and the question behind it.**

Launch years marked "background" are general background, not from a checked source, and are marked <span class="badge unconfirmed">Unconfirmed</span>. Where the research read no dated source, the row says so.

#### Google Ads

| Feature | What it does | Launched, dated | Limits and numbers | PM question |
| --- | --- | --- | --- | --- |
| Search ads with broad match and smart bidding | Auction on query intent, AI sets bids | Core, long-running | Search and other revenue $63.35 billion in Q3 2026, up 12 percent[^49] | If AI answers the query, what is a click worth? |
| Performance Max | One campaign across Search, YouTube, Display, Maps, Gmail | Background: 2021 <span class="badge unconfirmed">Unconfirmed</span> | No Q3 2026 number read | How does an advertiser audit where the money went? |
| AI Max for Search | Expands keywords and rewrites copy using AI | Background: 2025 <span class="badge unconfirmed">Unconfirmed</span> | No dated number read | Who owns the brand-safety risk of generated copy? |
| Ads in AI Mode and AI Overviews | Ads beside generative answers, with a multiturn format for follow-ups coming to the US | Oct 2026 report | Execs cite "lower monetization" in AI Mode; query growth at a five-year high[^74] | Do longer conversations create more ad slots or fewer? |
| Universal Shopping Cart | Agent-style cart across merchants, rolling out in the US | Oct 2026 | Early; no numbers[^74] | Who pays when the agent, not the user, picks the merchant? |
| YouTube ads | In-stream, Shorts, TV screens, Demand Gen | Core | YouTube ads $11.21 billion, up about 9 percent[^49] | Does Shorts monetise at long-form rates? |
| AdSense, AdMob, Ad Manager (Network) | Pays publishers and apps, runs the exchange | Core | Network revenue $7.46 billion, up about 1 percent[^49]; AdX takes roughly a fifth of gross publisher revenue[^21] | Does open-web supply shrink as AI answers replace pages? |
| Google Marketing Platform (DV360, CM360) | Buying and campaign management for large advertisers | Core | DV360 was spared from the US remedies[^47] | Do agencies keep a neutral DSP? |
| Consent Mode v2 and Meridian | Models conversions for non-consenting users; open-source MMM | Background: 2024 and 2025 <span class="badge unconfirmed">Unconfirmed</span> | No dated number read | How much of a reported conversion is modelled? |

#### Meta, Amazon and The Trade Desk

| Feature | What it does | Launched, dated | Limits and numbers | PM question |
| --- | --- | --- | --- | --- |
| Meta Advantage+ (campaigns, creative) | AI picks audience, placement, creative | Background: 2022 onward <span class="badge unconfirmed">Unconfirmed</span> | Q3 2026 ad impressions up 10 percent and price per ad up 14 percent[^4] | When both volume and price rise, who captures the gain, Meta or the advertiser? |
| Meta ranking models (Andromeda, GEM, Lattice) | Retrieval and ranking for ads | Background: 2025 <span class="badge unconfirmed">Unconfirmed</span> | Meta cites AI for conversion and price gains; no model metric read | Can a small advertiser see why a user was shown the ad? |
| Click-to-message and WhatsApp ads | Ad opens a chat; 72-hour free window | Core; pricing from 1 Jul 2025 | Messages free for 72 hours after a Click-to-WhatsApp ad[^12] | Is the chat a lead or a support cost? |
| Ads on WhatsApp Channels and Status | First in-app ad slots in WhatsApp | EU rollout from 6 Mar 2026 | Personal chats stay ad-free[^54] | Will India see the same slots? |
| Amazon sponsored ads, DSP | Retail-media search ads and programmatic | Core | Ad revenue $19.64 billion in Q3 2026, up 10.9 percent; guided to high teens in Q4[^75] | How much of the slowdown is Prime Day timing? |
| Full-Funnel Campaigns, Ads Agent, Campaign Manager beta | One plan across sponsored, display, video, streaming TV | Full-Funnel to all US advertisers, Q3 2026 | No adoption data released[^5] | Does an agent remove the agency or the advertiser's control? |
| Prime Video ads | Ads default for subscribers | 2024 | Jassy says Prime Video is profitable on its own[^75] | What ad load before churn rises? |
| Amazon Marketing Cloud, Rufus ads, Netflix/Roku/Disney deals | Clean room; ads in the shopping assistant; third-party supply | No dated source read <span class="badge unconfirmed">Unconfirmed</span> | None read | Is Amazon DSP a threat to The Trade Desk? |
| TTD Kokai, Zuma | AI planning and bidding | Zuma released Aug 2026 | Median 21 percent CPA gain across 62 A/B tests versus 32 percent claimed at launch[^76] | Is a smaller claimed gain a sign of maturity or saturation? |
| TTD OpenPath, Netflix, Sellers and Publishers 500+ | Direct publisher paths; Netflix inventory in Kokai from Nov 2026 | Q3 2026 release | OptimizeRx brings authenticated HCP reach through OpenPath[^36] | Does a direct path cut TTD's own fee? |
| TTD take rate and fees | Platform fee on spend | Publicis dispute resolved 12 Jun 2026 | Take rate stays within about 1.5 points of its average per the CEO; revenue down 0.5 percent in Q3[^76] | Who audits an agency's DSP fees? |

#### Mobile growth and measurement

| Feature | What it does | Launched, dated | Limits and numbers | PM question |
| --- | --- | --- | --- | --- |
| AppsFlyer measurement and deep linking | Install and revenue attribution; AI Link Generator | Blog list current to 16 Sep 2026[^77] | No SKAN statistics on the page | How do you attribute an install that began in an AI assistant? |
| AppsFlyer Agentic AI Suite (Agent Hub, MCP, AI Assistant) | Lets agents query measurement data | Listed on its newsroom page[^78] | No launch date read | What can an agent change without human sign-off? |
| AppsFlyer data collaboration | Clean-room style matching between advertiser and publisher | A 2026 blog says independent platforms are gone "except one"[^77] | Vendor claim | Is neutrality a feature or a risk? |
| AdAttributionKit (Apple) | Replaces SKAN for iOS attribution | Reported 77 percent of referral-based App Store conversions[^56] | Industry data | Who reports first, Apple or the MMP? |
| AppLovin AXON and self-serve | AI ad engine; open to all advertisers from Jun 2026 | Q3 2026 revenue $2.18 billion, up 55 percent; net revenue per install up 55 percent, installs up 2 percent[^9] | A securities class action filed 16 Sep 2026[^9] | Can a closed AI engine be audited by advertisers? |

#### Martech: Braze, Klaviyo, MoEngage, CleverTap, WhatsApp

| Feature | What it does | Launched, dated | Limits and numbers | PM question |
| --- | --- | --- | --- | --- |
| Braze journeys and channels | Cross-channel orchestration for large brands | Core | Quarter to Jul 2026 revenue $227.2 million, up 26.2 percent, NRR 110 percent, 2,789 customers[^79] | Does NRR hold when seats and messages cost more? |
| Braze MCP server | Lets LLMs read Braze data | Sep 2025 | Launched alongside fiscal Q2 2026 results[^80] | Who is liable if an agent sends the wrong message? |
| Klaviyo Composer | AI agent that builds flows and segments | Relaunched Oct 2026 | Over 10,000 daily active accounts, about 5 percent of daily actives; free credits delay revenue[^81] | How do you price an agent, credits or outcomes? |
| Klaviyo Customer Agent, Headless, MCP | Resolution agent; data access from outside AI tools | Q3 2026 | Resolution rates up 25 points; MCP in 70,000 accounts[^82] | Priced on outcomes, who defines a resolution? |
| Klaviyo Data Platform and send-time | Warehouse and profile layer; personalised send time | Q3 2026 | Over 2 billion send-time messages, up 25 percent in the quarter[^82] | Does a CDP inside the ESP lock the customer in? |
| Klaviyo SMS and WhatsApp | Text channel with carrier-fee pricing | Q3 2026 | Gross margin 75 percent and falling as text grows[^82] | Is a text-heavy mix good revenue or low-margin revenue? |
| MoEngage | Indian-founded engagement platform, now global | Raised $100 million on 5 Nov 2025 and $180 million Series F on 17 Dec 2025[^83] | No revenue read | Does a WhatsApp price rise squeeze its India margins? |
| CleverTap | Retention platform; bought Leanplum | Leanplum closed 13 Jun 2022; Sunil Thomas returned as CEO on 12 Nov 2024[^84] | No FY25 figures read | Can it match MoEngage on funding? |
| WhatsApp marketing templates | Approved templates priced by category | Per-message from 1 Jul 2025 | India marketing Rs 0.8631 against utility Rs 0.1150[^65] | Should a brand disguise a promo as utility? |
| WhatsApp max price per marketing message | Advertiser caps bid-like price | 2026 | Marketing cost varies per message when set[^64] | Does message pricing become an auction? |
| ChatGPT ads | Labelled ads under answers for US adults on free and Go tiers | Announced 16 Jan 2026 | No ads for under-18s or on health, mental health, politics[^85] | Can ads stay independent of answers at scale? |

Legal backdrop on one row you may be asked about: a report says the FTC and 22 states filed a complaint over Amazon's sponsored ads pricing, and Amazon's guidance assumes no settlements.[^5] The research read no complaint text. <span class="badge unconfirmed">Unconfirmed</span>

### Who the platform serves {fold}

**An ad platform has a buyer who pays, a user who is shown the ad and a publisher or creator who hosts it, and the product has to keep all three from leaving at once.**

Where the research read no sourced number for a segment this page gives none. Product mappings are from the sources in the rules and feature sections; the rest is an inference.

#### Advertisers and marketers

| Segment | Job | Friction | Product that serves them |
| --- | --- | --- | --- |
| SMB advertiser | Get customers with no agency | Cannot audit automated campaigns; account suspension with no human to call | Performance Max, Advantage+, AppLovin self-serve (open to all from Jun 2026)[^9] |
| Enterprise brand | Reach and proof of incrementality | Walled-garden data, three dashboards | Google Marketing Platform, Amazon DSP, clean rooms |
| Agency | Plan, buy and report for many clients | Fee transparency; AI agents cut the work they bill for | A DSP such as The Trade Desk; the Publicis dispute resolved 12 Jun 2026[^76] |
| D2C brand | Profitable acquisition, then repeat purchase | Rising CAC, iOS signal loss | Meta ads into Klaviyo or WhatsApp flows |
| App developer | Install, then retain | Attribution after ATT; user acquisition cost | AppsFlyer, AppLovin, AdAttributionKit |
| Marketers and CRM teams | Send the right message on the right channel | Deliverability rules, WhatsApp price per message, fatigue | Braze, Klaviyo, MoEngage, CleverTap |
| Political advertiser | Reach voters inside rules | Meta ended EU political ads from Oct 2025[^73] | Google and TV; Meta ad libraries outside the EU |

**SMB advertisers and rural or Tier 2 and 3 advertisers.** These advertisers buy through the self-serve flow, and the friction is trust: a campaign that is optimised by a model they cannot read and billed by a meter they cannot predict. Vernacular matters because a small advertiser in a Tier 2 town writes copy in Hindi, Tamil or Marathi and needs the AI to translate and not to drift. The research read no sourced Indian number on vernacular ad share or Tier 2 and 3 advertiser counts, so this page gives none.

**Kirana and local advertisers.** The job is "tell the people within 3 km I have stock". The product is a local ad that ends in a WhatsApp chat, and the 72-hour free window after a Click-to-WhatsApp ad makes the chat cheaper than a template blast.[^12] The friction is the rupee billing rule: Indian-billed accounts must move to INR by 31 Dec 2026 or delivery stops on 1 Jan 2027.[^64]

**Creators and publishers.** Creators need disclosure that does not kill reach; under the ASCI rules the label must be the first caption line.[^66] Publishers need a fair path into Google's demand, which the US remedy order aims at through Prebid interoperability and data export.[^47] The CMA reported that publisher revenue fell about 30 percent on Privacy Sandbox tools, which is why cookies staying matters to them.[^59]

#### The people who see the ads

| Segment | Job | Friction | Product or rule that protects them |
| --- | --- | --- | --- |
| Kids and teens | Use apps without being profiled | Age is hard to verify | DPDP: verifiable parental consent under 18 from 13 May 2027[^61]; ChatGPT excludes accounts under 18[^85] |
| Women | Safe, relevant ads, fewer harassing messages | Spam and unwanted DMs from marketers | TRAI complaint triggers cut to three in ten days (with a flagged sender)[^30] |
| Seniors | Read ads and messages without being misled | Dark patterns, small text, scams | ASCI dark-pattern work: 52 of 53 top apps used them in its 2024 report[^67] |
| EU users | Choose how much data is used | Choice screens that nudge | Less personalised ads; BEUC says the 2026 model still breaches the rules[^55] |

**Kids and teens.** Meta and Google run teen account defaults that limit ad targeting, but the research read no dated 2026 source for the details, so do not quote a specific default. <span class="badge unconfirmed">Unconfirmed</span> The sourced rule is Indian: a child is anyone under 18, and parent verification can use details already held or a Digital Locker token.[^61] A PM building an engagement product for under-18s should assume ad targeting is off.

**Women and seniors.** The research read no source that sizes either segment as advertiser or audience, so this page gives no numbers. The product point is that these two groups carry the highest cost of a bad ad or a spam message: harassment for women, fraud for seniors. That is why TRAI's header suspension within six hours and ASCI's named violators matter.[^30]

### Demand and supply dynamics, unit economics {fold}

**The ad market is growing at 5 to 12 percent depending on who counts, nearly all of it flowing to three platforms, while the open-web middle shrinks and martech sells on retention.**

#### Market size and share

Three forecasts disagree on size because they count different things. WARC (Q3 2026) puts 2026 global ad spend at $1.34 trillion, up 11.9 percent, with Alphabet, Amazon and Meta taking 59.7 percent ($659.6 billion) outside China.[^86] WPP Media (midyear) says $1.3 trillion, up 8.9 percent excluding US political.[^32] Dentsu (May 2026) says $1.06 trillion, up 5.0 percent, with digital at 69 percent of 56 markets.[^87] Quote the source with its scope, never a blended number.

Channel growth in WARC's forecast: social up 21.3 percent to $394.6 billion, search up 14.2 percent to $295.7 billion, retail media up 14.3 percent to $202.1 billion, video on demand and streaming up 15.1 percent to $48.4 billion.[^86] Dentsu has search growth slowing to 3.4 percent as AI, retail and social search compete.[^87] For India, the only sourced base is a digital ad market of Rs 700 billion in CY24 (EY and Dream11).[^68] A search turned up no 2026 India forecast in sources checked, so any India growth figure needs a fresh check. <span class="badge unconfirmed">Unconfirmed</span>

<figure class="chart"><figcaption><b>Advertising revenue in the latest quarter, selected platforms</b> <em>US$ billion</em><span class="cs"> Quarter ended 30 Sep 2026 for every bar. Alphabet is total Google advertising ($82.01 billion, up 10.6 percent).[^49] Meta is advertising revenue ($63.06 billion, up 26 percent).[^4] Amazon is advertising services ($19.64 billion, up 10.9 percent).[^75] AppLovin is total revenue, almost all advertising ($2.18 billion, up 55 percent).[^9] The Trade Desk is revenue ($0.736 billion, down 0.5 percent).[^36]</span></figcaption>
<svg viewBox="0 0 680 300" role="img" aria-label="Advertising revenue in the latest quarter, selected platforms (US$ billion)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.00</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">25.00</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">50.00</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">75.00</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">100.00</text><text class="ax" x="146" y="45.0" text-anchor="end">Google (Alphabet)</text><rect class="bar s1" x="152" y="24.9" width="400.2" height="30.7"/><text class="vl" x="556.2" y="44.0">82.01</text><text class="ax" x="146" y="91.0" text-anchor="end">Meta</text><rect class="bar s1" x="152" y="70.9" width="307.7" height="30.7"/><text class="vl" x="463.7" y="90.0">63.06</text><text class="ax" x="146" y="137.0" text-anchor="end">Amazon</text><rect class="bar s1" x="152" y="116.9" width="95.8" height="30.7"/><text class="vl" x="251.8" y="136.0">19.64</text><text class="ax" x="146" y="183.0" text-anchor="end">AppLovin</text><rect class="bar s1" x="152" y="162.9" width="10.6" height="30.7"/><text class="vl" x="166.6" y="182.0">2.18</text><text class="ax" x="146" y="229.0" text-anchor="end">The Trade Desk</text><rect class="bar s1" x="152" y="208.9" width="3.6" height="30.7"/><text class="vl" x="159.6" y="228.0">0.74</text></svg><div class="cn">Three platforms sit at tens of billions a quarter. The open-web buying layer (The Trade Desk) is under a billion and shrank.</div>
</figure>

Amazon's ad line is about 24 percent of Google's ad line in the quarter (calculated here: 19.64 / 82.01). The point of the chart is the gap between the closed platforms and the open-web buying layer.

#### How price and volume move

A platform's ad revenue is impressions times price, and Meta shows both levers at once: impressions up 10 percent and average price per ad up 14 percent in Q3 2026.[^4] Google shows the opposite problem: query growth at a five-year high but "lower monetization" in AI Mode, which opens a gap between usage and revenue.[^74] Search and YouTube ads grew 12 and 9 percent against 15 percent each a year earlier.[^74]

**Auction mechanics in one paragraph.** Search and social run auctions where the winner is the highest bid times predicted quality (expected click or conversion), so a better ranking model raises revenue without raising the bid. Open-web exchanges moved to first-price auctions, which is why bid shading and supply path optimisation exist. The cost an advertiser sees is CPM (per thousand impressions), CPC (per click) or CPA (per action), and ROAS is revenue over spend. These are background definitions, not sourced figures. The research read no dated 2026 CPM, CPC or ROAS benchmark the research could open, so quote none; if asked, say the figures vary by category and country and describe the mechanism.

#### Open-web economics

AdX takes roughly a fifth of gross revenue from publishers, per a market report.[^21] The Trade Desk's revenue fell 0.5 percent to $736 million, and it had a partner deal worth about 3 points of growth that will not recur; an Oppenheimer analyst estimated underlying revenue fell about 8 percent.[^76] Amazon's DSP was reported to have risen from under 10 percent to just under 20 percent of tracked programmatic spend in about 15 months (Guideline data via the same article). The CEO says TTD's take rate has stayed within about 1.5 points of its average and gives no current figure.[^76] Adjusted EBITDA margin was 36 percent against 43 percent a year earlier.[^36]

#### Seasonality

Q4 is the retail peak and the holiday season is starting now. The Trade Desk guides Q4 revenue to at least $755 million, only about 2.6 percent above Q3, and its CFO says Q1 has historically fallen about 25 percent from Q4 after election years.[^76] Amazon guided ad growth to the high teens in Q4, and its Q3 slowdown was partly Prime Day moving to June.[^5] Google called Q2 unusually strong because of the World Cup.[^74] Political ads were a mid-single-digit share of TTD's Q3 revenue and fall away after an election.[^76]

#### Martech: net revenue retention, margin and message cost

Martech sells on retention. Braze's net revenue retention was 110 percent for the quarter reported on 8 Sep 2026, with 2,789 customers.[^79] Klaviyo's was 108 percent, down from 110 percent in Q1, with 22 percent of ARR from customers on three or more products and gross margin of 74.9 percent against 76.3 percent a year ago.[^81] Management says a heavier text-messaging mix will pressure Q4 margin, which is the same mechanism as WhatsApp pricing: pass-through channel costs lower gross margin even as revenue rises.[^82] The research read no LTV to CAC figure from any of these vendors, so this page gives none.

<figure class="chart"><figcaption><b>WhatsApp Business Platform base rate per delivered message, India</b> <em>rupees per message</em><span class="cs"> Base rates from one vendor blog dated 20 Jan 2026 that describes rates as of Aug 2026, so check Meta's rate card before budgeting.[^65] Meta's own page confirms the per-message model from 1 Jul 2025 and that India's marketing rate rose on 1 Jan 2026, but lists no rupee amounts.[^64]</span></figcaption>
<svg viewBox="0 0 680 300" role="img" aria-label="WhatsApp Business Platform base rate per delivered message, India (rupees per message)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0000</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">0.6250</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">1.2500</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">1.8750</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">2.5000</text><text class="ax" x="146" y="50.8" text-anchor="end">Marketing</text><rect class="bar s1" x="152" y="26.6" width="168.5" height="38.8"/><text class="vl" x="324.5" y="49.8">0.8631</text><text class="ax" x="146" y="108.2" text-anchor="end">Utility</text><rect class="bar s1" x="152" y="84.1" width="22.4" height="38.8"/><text class="vl" x="178.4" y="107.2">0.1150</text><text class="ax" x="146" y="165.8" text-anchor="end">Authentication</text><rect class="bar s1" x="152" y="141.6" width="22.4" height="38.8"/><text class="vl" x="178.4" y="164.8">0.1150</text><text class="ax" x="146" y="223.2" text-anchor="end">Authentication international</text><rect class="bar s1" x="152" y="199.1" width="487.4" height="38.8"/><text class="vl" x="643.4" y="222.2">2.4971</text></svg><div class="cn">A marketing message costs about 7.5 times a utility message (calculated here: 0.8631 / 0.1150). That gap is why templates get re-categorised.</div>
</figure>

At the listed marketing rate, a send of one lakh templates costs about Rs 86,310 in Meta fees (calculated here: 100,000 x 0.8631), before any provider fee. A marketing message costs about 7.5 times a utility message (calculated). Assumption for a worked case: a brand converts 1 in 100 delivered messages into a Rs 500 order; revenue per message is Rs 5 against a Rs 0.86 fee, a gross return of about 5.8 times before product cost and provider fee. That conversion rate is an assumption, not a benchmark.

#### Worked example

A D2C brand spends Rs 100 on Meta ads and gets a click at Rs 10 (assumption). With 5 percent of clickers buying at Rs 800 (assumption), 10 clicks give 0.5 orders, revenue Rs 400, ROAS 4.0. If Meta's price per ad rises 14 percent, as it did in Q3 2026, and conversion is flat, ROAS falls to about 3.5 (calculated here: 4.0 / 1.14).[^4] That is the squeeze the advertiser feels when AI lifts the platform's price, and it is why advertisers push for incrementality proof.

### Technology and infrastructure stack {ref}

**An ad is a decision made in about the time a page loads by a chain of systems that each take a fee and each keep a log, and a message is the same chain with a phone network in place of a web page.**

```diagram
type: flow
title: Path of one open-web ad impression from page load to bill
steps:
  - Page loads | The publisher's ad server (Google's DFP, or a rival) finds an empty slot and asks for bids, often with header bidding through Prebid.
  - Exchange runs the auction | An exchange such as AdX, Magnite or PubMatic sends the request to many buyers, and Unified Pricing Rules or floors set the minimum price.
  - Buyers bid | Each DSP (DV360, The Trade Desk, Amazon DSP) scores the user with its model and returns a bid within a fraction of a second.
  - Winner is chosen and the ad is served | The highest first-price bid wins, the creative loads, and the ad server records the impression.
  - Measure and attribute | Viewability, fraud checks, brand-safety tags and an MMP or clean room tie the impression to a click, install or sale.
  - Money settles | Advertiser pays the DSP, the DSP pays the exchange, the exchange pays the publisher, and each step keeps a fee.
```

**Auction and bidding stack.** The core parts are the publisher ad server, the exchange, the supply-side platform, the demand-side platform and the buyer's agency trading desk. The US court found Google had tied its ad server to its exchange, and the remedy order requires DFP to interoperate with other exchanges and AdWords not to route bids to AdX and DFP unless told.[^47] In an inference the practical effect is that Prebid becomes a first-class path into Google's demand. The Commission's offer to remove Unified Pricing Rules shows what is at stake: a price floor that publishers could not vary by bidder.[^41]

**Identity.** Chrome keeps third-party cookies and has retired the Topics and Protected Audience APIs, so cookie-based IDs persist on the web.[^46] On iOS the identifier (IDFA) is opt-in and consent ran at roughly 11 to 15 percent.[^56] Logged-in and first-party IDs (email-based IDs such as UID2, retailer IDs) fill the gap; The Trade Desk's Q3 release did not mention UID2, so this page gives no current usage figure.[^36]

**Clean rooms and data collaboration.** A clean room lets two parties match their customer data without handing over raw rows. Amazon Marketing Cloud, Google's Ads Data Hub and warehouse-based rooms are the main kinds, and AppsFlyer's own blog claims that independent platforms are gone "except one".[^77] That is a vendor claim. Consent managers under India's DPDP Rules will add a consent layer in front of such data flows from 2027.[^61]

**SDKs and APIs.** Mobile attribution sits in an SDK inside the app; on iOS it relies on Apple's attribution framework, which covers about 77 percent of referral-based App Store conversions in one industry estimate.[^56] Messaging runs on APIs: Meta's Marketing Messages API lets a business set a maximum price per message.[^64] A new layer is the MCP server, which lets an AI agent read and act on a vendor's data; Klaviyo reports 70,000 accounts using its server and Braze launched one in Sep 2025.[^82][^80]

**CDP and journey engines.** A customer data platform stores one profile per person and a journey engine decides the next message. Klaviyo describes its data platform as a marketing data warehouse with a SQL interface and a unified profile, which puts the CDP inside the email and SMS product.[^82] Reverse ETL tools that push warehouse data to these engines are covered in the [data and AI](#i13-data-analytics-enterprise-ai) brief.

**Message delivery rails.** Email depends on authentication (SPF, DKIM, DMARC) and complaint rates under the Gmail and Yahoo rules.[^69] SMS in India runs on registered headers and templates on the telecom operators' DLT platform, with TRAI's 2026 amendment adding AI detection and six-hour suspension of misused templates.[^30] WhatsApp runs through Meta's Cloud API, usually via a business solution provider, billed per message.[^12] Push and in-app run on the phone makers' notification services (background) <span class="badge unconfirmed">Unconfirmed</span>.

**Measurement.** Methods include platform-reported attribution, incrementality tests, marketing mix modelling and brand lift. Google's Meridian and Meta's Robyn are open-source mix models (background) <span class="badge unconfirmed">Unconfirmed</span>. The Trade Desk reported a median 21 percent CPA improvement across 62 tests for Kokai Zuma and says open measurement launches later in Q4 2026.[^76]

**AI ranking and agent models.** The revenue engine is a prediction model. AppLovin tied nearly 50 percent gaming growth to a partial rollout of new ad-prediction models, and Meta credits AI for price and conversion gains.[^9] Amazon now makes "Ads Agent" the front door to its ad platform.[^5] The compliance edge is that the EU AI Act transparency duties apply to synthetic ad creative from 2 Aug 2026.[^72]

### The last 24 months

**Three forces shaped the last two years: AI moved from a feature to the ad product itself, the open-web ad stack lost its legal fight but kept its structure, and India turned privacy and messaging into rules that touch every lifecycle tool.** Newest first. Each item says which company it touches. A search turned up no 2026 data for Microsoft Advertising, LinkedIn Marketing Solutions or Uber Ads; treat those as gaps.

- **13 Nov 2026, DPDP consent-manager duties start.** Consent manager registration takes effect 12 months after the 13 Nov 2025 notification; the core duties (notice, consent, children's data) follow on 13 May 2027.[^88] Affects Flipkart, Zomato, Swiggy, PhonePe, Paytm and every Indian martech tool: consent becomes a product surface.
- **9 Nov 2026, The Trade Desk Q3.** Revenue $736M, down 0.5%, the first fall since its 2016 IPO; Q4 guide at least $755M, about 11% below Q4 2025 (calculated). Netflix audiences open to Kokai buyers from November.[^36][^89] Affects Amazon: its DSP is taking share.
- **5 Nov 2026, Klaviyo Q3.** Revenue $387.2M, up 25%; net revenue retention 108%; Q4 guide about 21% growth.[^90] Growth is slowing, so the lifecycle category is maturing.
- **4 Nov 2026, AppLovin Q3.** Revenue $2.18B, up 55%, 84% adjusted EBITDA margin; e-commerce advertiser spend up triple digits year on year.[^91] Affects Zynga and every game and app growth team ([gaming](#i16-gaming)).
- **30 Oct 2026, Affle Q2 FY27.** Revenue Rs 784 crore, up 21.2%; 128.93 million converted users.[^92] The Indian mobile ad network still grows above 20%.
- **29 Oct 2026, Amazon Q3 advertising.** $19.64B, up 10.9% (12% excluding currency), slowed by Prime Day moving to June; Q4 guided to high-teens growth.[^93] Affects Flipkart, Meesho and Zepto, who compete for the same sponsored-product budgets.
- **28 Oct 2026, Alphabet Q3.** Search and other $63.35B, up 12%, but only $79M above Q2; YouTube ads $11.21B, up 9.2%; Network $7.46B, up 1.4%; total ads $82.01B, up 10.6%.[^94] Affects Google directly: ads fell to 64.3% of revenue from 72.5%.
- **Q3 2026 (reported late Oct), Meta.** Ad revenue $63.06B, up 26%; impressions up 10%, price per ad up 14%; 3.64B daily people.[^95] Meta also booked a $9.89B charge for an up-to-$18.59B teen-harm settlement with 52 state attorneys general (same source). Meta is the growth leader; Indian D2C and Flipkart sellers feel its pricing.
- **Early Sep 2026, US v. Google ad tech remedies.** Judge Brinkema refused to order a sale of AdX; remedies are behavioural for six years, with DFP forced to interoperate with rival exchanges and a monitor.[^42][^96] Affects Google Ad Manager and Media.net, a publisher-side rival.
- **31 Aug 2026, FTC and 22 states sue Amazon over ad pricing.** The complaint says clicks charged at the advertiser's own bid rose from 4% in late 2020 to 79.1% in 2024, and puts surcharges at about $20B. Amazon denies it.[^97] Auction transparency is now a product-risk topic for Flipkart Ads and Swiggy ads too.
- **29 Aug 2026, ChatGPT ads go live in India.** Free and Go (Rs 399 a month) users see labelled ads; daily budgets start at Rs 725; no ads near health topics or for under-18s.[^98] Sources disagree on buying: one says self-serve from 4 Sep, another said "coming soon" on 29 Aug.[^99] Ads reached 41 markets in days; the US started 9 Feb 2026.[^100] Affects Google Search: a new place to ask and be sold to.
- **Early Sep 2026, Braze FQ2 FY27.** Revenue $227.2M, up 26.2%; net retention 110%; 361 customers above $500K.[^101] Peer of MoEngage and CleverTap, which pitch themselves against Braze.
- **Sep 2026, Dynamic Search Ads upgrade to AI Max.** Announced at Google Marketing Live on 20 May 2026, which also showed ads inside AI Mode and Direct Offers; Google said "You can't choose keywords anymore."[^102] Affects every Indian Search advertiser.
- **23 Jun 2026, MoEngage buys Aampe.** All-cash, reportedly tens of millions of dollars; MoEngage serves over 1,350 brands and raised $280M about six months earlier.[^103] Affects Swiggy, an Aampe user.
- **22 May 2026, Walmart Q1 FY27.** International advertising revenue up 32%, credited to Flipkart.[^104] Flipkart Ads is a profit line, not a cost.
- **28 Apr 2026, Adobe completes Semrush.** Closing confirmed by that date; price not in the source.[^105] Search-visibility data now sits inside a creative and martech suite.
- **18 Feb 2026, Pitch Madison report.** India's ad market Rs 1,55,105 crore in 2025, 60% digital; quick-commerce ads Rs 4,000 crore, up 202%.[^106] Affects Zepto, Blinkit, Swiggy Instamart.
- **1 Jan 2026, WhatsApp marketing messages cost more in India.** Rs 0.8631 each, about 10% up; utility and authentication stay near Rs 0.115.[^107] Affects Razorpay, PhonePe, Cars24 and Tata 1mg, whose notifications run on WhatsApp.
- **Jan 2026, Meta's EU less-personalised ads option begins.** The Commission announced it on 8 Dec 2025 and keeps monitoring.[^108]
- **15 Dec 2025, NCLAT widens WhatsApp consent safeguards.** On 4 Nov 2025 it kept the Rs 213.14 crore CCI penalty but dropped the five-year ban on sharing data with Meta for ads; the Supreme Court heard Meta's appeal in Feb 2026.[^109] Affects any Indian business messaging on WhatsApp.
- **5 Dec 2025, US search final judgment.** Six years of remedies: no exclusive deals, data sharing and syndication to qualified rivals, a technical committee; no Chrome sale. Google appealed on 16 Jan 2026; argument is set for January 2027.[^110][^50] Affects Google Search and Chrome.
- **13 Nov 2025, DPDP Rules notified.** Under-18s: no tracking or targeted ads; penalties up to Rs 250 crore for security failures.[^111]
- **Sep 2025, EU fines Google 2.95 billion euros over ad tech.** The Commission still says only a partial sale fixes the conflict; Google offered behavioural fixes.[^42]

<figure class="chart"><figcaption><b>Ad revenue growth, latest quarter</b> <em>percent year on year</em><span class="cs"> Year-on-year growth in advertising revenue for the quarter to 30 Sep 2026, percent. Meta total advertising; Google Search and other; Amazon advertising services (10.9% reported, 12% excluding currency, Prime Day moved to June); YouTube ads; Google Network. The Trade Desk fell 0.5% and is not charted. As of 13 Nov 2026.[^95][^94][^93]</span></figcaption><svg viewBox="0 0 680 300" role="img" aria-label="Ad revenue growth, latest quarter (percent year on year)"><line class="g" x1="152.0" x2="152.0" y1="18" y2="248"/><text class="ax" x="152.0" y="264" text-anchor="middle">0.0</text><line class="g" x1="274.0" x2="274.0" y1="18" y2="248"/><text class="ax" x="274.0" y="264" text-anchor="middle">7.5</text><line class="g" x1="396.0" x2="396.0" y1="18" y2="248"/><text class="ax" x="396.0" y="264" text-anchor="middle">15.0</text><line class="g" x1="518.0" x2="518.0" y1="18" y2="248"/><text class="ax" x="518.0" y="264" text-anchor="middle">22.5</text><line class="g" x1="640.0" x2="640.0" y1="18" y2="248"/><text class="ax" x="640.0" y="264" text-anchor="middle">30.0</text><text class="ax" x="146" y="45.0" text-anchor="end">Meta ads</text><rect class="bar s1" x="152" y="24.9" width="422.9" height="30.7"/><text class="vl" x="578.9" y="44.0">26.0</text><text class="ax" x="146" y="91.0" text-anchor="end">Google Search</text><rect class="bar s1" x="152" y="70.9" width="195.2" height="30.7"/><text class="vl" x="351.2" y="90.0">12.0</text><text class="ax" x="146" y="137.0" text-anchor="end">Amazon ads</text><rect class="bar s1" x="152" y="116.9" width="177.3" height="30.7"/><text class="vl" x="333.3" y="136.0">10.9</text><text class="ax" x="146" y="183.0" text-anchor="end">YouTube ads</text><rect class="bar s1" x="152" y="162.9" width="149.7" height="30.7"/><text class="vl" x="305.7" y="182.0">9.2</text><text class="ax" x="146" y="229.0" text-anchor="end">Google Network</text><rect class="bar s1" x="152" y="208.9" width="22.8" height="30.7"/><text class="vl" x="178.8" y="228.0">1.4</text></svg></figure>

Chrome kept third-party cookies and Google wound down most Privacy Sandbox APIs during 2025 (see the rules step by step for the sourced entry). <span class="badge unconfirmed">Unconfirmed</span>

### India versus global

**India is a mobile-first, 60-percent-digital market where retail media, quick commerce and WhatsApp carry the growth; the US is a search-and-social duopoly plus Amazon, now under antitrust and AI pressure.**

- **Size.** India's ad market was Rs 1,55,105 crore in 2025, up 12%, with digital at Rs 93,156 crore (60%).[^106] WPP Media puts India at $22.74B in 2026, growth 9.7%.[^112] Global ad revenue is forecast near $1.3 trillion, up 8.9% in 2026.[^113] Two forecasters, two definitions: use direction, not level.
- **Retail media is the fast lane.** Retail media, e-commerce and related ads reached Rs 10,257 crore, up 27%; quick-commerce ads Rs 4,000 crore, up 202%.[^106] Walmart's international ad revenue rose 32% on Flipkart.[^104] In the US the equivalent is Amazon at $19.64B a quarter.[^93]
- **Small advertisers drive volume.** MSME digital spend was Rs 35,814 crore, up 21%.[^106] A self-serve, vernacular, low-minimum product wins here; ChatGPT's Rs 725 daily floor shows the same logic.[^98]
- **CTV is small but doubling.** CTV about Rs 6,000 crore against linear TV Rs 32,855 crore, down 5%.[^106]
- **Messaging is paid per message.** WhatsApp marketing costs Rs 0.8631, utility about Rs 0.115, so the template category is a cost lever, a thing US email-first tools do not face.[^107]
- **Privacy law is new, not mature.** India's core duties start 13 May 2027, after the US and EU have lived with theirs for years.[^88] Meta and WhatsApp's data-sharing case is still at the Supreme Court.[^114]
- **Indian ad tech sells to apps.** Affle grew 21.2% on conversion-priced ads; the model rewards installs and purchases, not impressions.[^92]

### Open fights and where moats are real or weak

**Moats are real where the platform owns intent or a closed loop of purchase data, and weak where a buyer can route spend around the tool.**

| Fight | Real moat | Weak moat | Evidence |
|---|---|---|---|
| Search vs AI answers | Google: Search and other $63.35B, query growth at a five-year high | Keyword control: AI Max and PMax replace keywords |[^94][^102] |
| Social AI ad engines | Meta: impressions up 10% and price per ad up 14% together | Teen-harm liability and EU consent |[^95] |
| Retail media | Amazon and Flipkart: purchase data and shelf position | Auction trust: FTC alleges 79.1% of clicks at own bid |[^97] |
| Open-web DSP | None proven: The Trade Desk revenue fell 0.5% | Fees: Amazon DSP undercuts on fees |[^89] |
| Publisher ad stack | Google Ad Manager after a six-year, behavioural-only remedy | Forced interoperability with rival exchanges |[^96] |
| Lifecycle messaging | Braze net retention 110%; Klaviyo tied to Shopify data | Seat or send pricing vs agent pricing; WhatsApp cost pass-through |[^101][^90] |
| Mobile growth | AppLovin: 84% EBITDA margin on its engine | Self-serve for small merchants is not yet the target |[^91] |

The sharpest fight is who owns the buying decision when an AI writes the answer: Google wants it inside AI Mode, OpenAI inside ChatGPT, and Amazon inside Rufus. This is an inference, not a sourced claim.

### What PMs in this industry worry about

**The worries are advertiser trust in the auction, AI that hides what it did, signal loss from consent, and a messaging bill that rises faster than revenue.**

- **Auction trust.** Amazon denies the FTC claim but the complaint shows how a hidden reserve price damages trust.[^97] PMs need price explanations advertisers can read.
- **Black-box automation.** Advertisers report AI Max sending specific queries to generic landing pages.[^102] Control, reporting and opt-out are product features, not afterthoughts.
- **Ads inside answers.** ChatGPT ads sit below the answer, labelled, and skip health topics.[^98] The worry is trust loss in the answer itself.
- **Consent and children.** DPDP bans tracking and targeted ads for under-18s.[^111] Legacy audience data without proof of consent is a live risk.
- **Notification fatigue.** Every extra push or WhatsApp marketing message costs about Rs 0.86 and risks an opt-out.[^107]
- **Measurement.** Retail media and AI tools grade their own homework; incrementality tests slow scaling, as AppLovin itself says.[^91]
- **Platform concentration.** One policy change at Google, Meta or Amazon moves a whole category.

### Metrics that matter

**An ad platform lives on advertiser return and user trust; a lifecycle tool lives on retained revenue per customer and message deliverability.** Anchors: Meta impressions up 10% and price per ad up 14%[^95]; Braze net retention 110% and Klaviyo 108%[^101][^90].

```diagram
type: tree
title: Driver tree for an ad platform
tree: |
  North star: advertiser-attributed incremental conversions per rupee of spend
    Revenue = impressions x price per ad
      Ad load (ads per session)
      Fill and relevance (eligible advertisers per slot)
      Bid density and auction price
    Advertiser return
      Conversion rate of ad clicks
      Incrementality (tested lift, not last-click)
      Share of small advertisers who stay active at day 30
    Inputs
      Daily active users and sessions
      Signal quality (consented data, first-party feeds)
      Automation share of spend (AI campaigns)
    Guardrails
      User satisfaction and ad hide rate
      Invalid traffic and fraud rate
      Advertiser complaints about pricing or suspensions
      Share of ad spend on policy-sensitive topics
```

```diagram
type: tree
title: Driver tree for a lifecycle-messaging tool
tree: |
  North star: net revenue retention of customers (and message-driven revenue per customer)
    Customers
      New logos by segment
      Churn and downgrades
    Revenue per customer
      Channels in use (push, email, WhatsApp, in-app)
      Messages or monthly users billed
      Add-ons (AI agents, CDP, decisioning)
    Marketer outcomes
      Delivered and opened rate per channel
      Conversion per message
      Revenue per message vs cost per message
    Guardrails
      Opt-out and unsubscribe rate
      Spam complaints and sender reputation
      WhatsApp template rejection rate
      Consent coverage of audience under DPDP
```

### Strategic questions the industry faces

1. Google shows ads inside AI Mode, and advertisers can no longer choose keywords. How do you monetise AI answers without losing user or advertiser trust (strategy)?
2. Design a way for a small Flipkart seller in a Tier 2 city to start advertising and see a return (design).
3. WhatsApp marketing messages cost about 7.5 times a utility message. How should a lifecycle tool like MoEngage price WhatsApp for its customers (pricing)?
4. An advertiser's cost per sale rose 30 percent a month after switching to AI Max. What happened (RCA)?
5. What are the success metrics for ChatGPT ads in India (metrics)?
6. Amazon's DSP undercuts The Trade Desk on fees and revenue is falling. What does The Trade Desk do (strategy)?
7. India's DPDP Rules start on 13 May 2027. Design consent and opt-out for a push and WhatsApp tool (design)?
8. Estimate the ad revenue of India's quick-commerce platforms in a year (estimation).

### Strategic questions: ways in

No model answers. Each entry gives the way in and the idea that breaks the question down.

**Q1. Monetising AI Mode without losing trust (strategy).**
- *Way in.* The test is whether you protect the answer while keeping the ad business. Stance: ads only where a purchase intent is clear, and labelled.
- *Breaks down with.* Revenue = AI Mode queries x share with commercial intent x ad coverage x price.

**Q2. Starter ads for a small Flipkart seller (design).**
- *Way in.* The seller has no time, little cash and distrusts auctions. Stance: one tap, capped spend, plain return.
- *Breaks down with.* Seller ROAS = attributed sales / spend, tested against a no-ad listing.

**Q3. Pricing WhatsApp in a lifecycle tool (pricing).**
- *Way in.* The cost is Meta's, not yours. Stance: pass it through, then price value on top.
- *Breaks down with.* Revenue per message = platform fee + margin on carrier cost; margin must stay positive after Meta's rate changes.

**Q4. Cost per sale up 30 percent after AI Max (RCA).**
- *Way in.* Separate measurement, release and external causes before blaming the product. Stance: likely a query-to-page mismatch.
- *Breaks down with.* Cost per sale = cost per click / (click-to-sale rate); find which side moved.

**Q5. Success metrics for ChatGPT ads in India (metrics).**
- *Way in.* Revenue is easy; trust is the constraint. Stance: advertiser return up, answer quality unchanged.
- *Breaks down with.* Platform revenue = ad-eligible sessions x ads shown x click rate x price.

**Q6. The Trade Desk versus Amazon DSP (strategy).**
- *Way in.* Do not chase fee cuts first. Stance: sell neutrality and results.
- *Breaks down with.* Take rate x gross spend.

**Q7. Consent and opt-out under DPDP (design).**
- *Way in.* The user is a Tier 2 customer reading in a regional language. Stance: ask once, per channel, and prove it.
- *Breaks down with.* Consent coverage = users with valid, purpose-linked consent / audience.

**Q8. Sizing quick-commerce ad revenue (estimation).**
- *Way in.* Orders times ad income per order. Stance: sanity-check against the published figure.
- *Breaks down with.* Orders x ad income per order; ad income = sponsored listings + brand banners.

### Model P&Ls {fold}

**Four models make money in four different places: an ad-funded platform on ad price and impressions, retail media on a shelf that already exists, an independent DSP on a thin fee on someone else's spend, and martech on subscriptions that depend on retention.**

These are representative unit P&Ls built from the latest filings and reports, not any one company's accounts. Each uses the closest public company as a proxy, and every line says whether it is sourced or an assumption. Where a company does not report a line (Amazon's ad margin, for example), the number is labelled assumption and carries no chip.

| Model | Proxy | Unit | Base and period | Revenue anchor |
|---|---|---|---|---|
| Ad-funded platform | Meta | $100 of total revenue (97.6 of it advertising, calculated) | Quarter to 30 Sep 2026 | $64,601M total, $63,061M advertising[^95] |
| Retail media | Amazon Ads (Flipkart or Zomato as India comparator) | $100 of ad revenue | Quarter to 30 Sep 2026 | $19,637M advertising services[^5] |
| Independent DSP and ad network | The Trade Desk (Criteo and Taboola as contrast) | $100 of gross spend on the platform | FY2025, the year gross spend is disclosed | $13,394.7M spend, $2,896.3M revenue[^115] |
| Martech SaaS | Klaviyo (Braze; MoEngage or CleverTap in India) | $100 of revenue | Quarter to 30 Sep 2026 | $387.2M revenue[^116] |

#### Ad-funded platform (proxy: Meta; unit: $100 of revenue, 97.6 of it advertising)

**An ad-funded platform turns each $100 of ad revenue into about 35 of operating profit before one-offs, but 21 of that $100 goes on serving cost (data centres and AI compute) and 31 on research and development, so the margin is won by how cheaply each impression is served and how much each impression sells for, and lost to compute, AI research and legal bills.**

Unit and base: $100 of Meta total revenue in Q3 2026 (quarter ended 30 Sep 2026, the latest filed). Total revenue was $64,601M and advertising $63,061M, up 26%[^95][^117]. Advertising is 97.6% of revenue (calculated), so this is an ad-funded unit. Costs are not split by ad and non-ad lines in the filing, so Reality Labs, which lost $4,129M in the quarter, sits inside the cost lines (6.4 per $100, calculated)[^95]. This is a representative P&L built from one company's quarter, not Meta's own account of its ad business.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Revenue** | **$100.0** | **100%** | Daily active people x ad impressions per person x price per ad; Q3 impressions +10% and price per ad +14% | $64,601M total, $63,061M ads[^95][^117] |
| Cost of revenue | -$20.7 | 20.7% | Data centre depreciation, third-party cloud, content and creator costs, payment fees; up 45% on a year earlier against impressions up 10% | $13,369M[^118] |
| Research and development | -$31.0 | 31.0% | Engineers, AI training and ranking compute, third-party AI token costs, stock pay; up 32% while engineering headcount fell 16% | $20,054M[^118] |
| Marketing and sales | -$5.2 | 5.2% | Advertiser sales and support, brand promotion, AI token costs; mostly scales with advertiser count | $3,333M[^118] |
| G&A before the charge | -$7.7 | 7.7% | Legal, finance, policy and corporate overhead | $4,967M (calculated here: $14,857M less $9,890M)[^118] |
| **Operating income before the charge** | **$35.4** | **35.4%** | Revenue less the four cost lines | $22.88B, company figure[^95] |
| Legal charge, teen litigation | -$15.3 | 15.3% | One-off, recorded in G&A: August 2026 agreement with 52 attorneys general, payments up to about $18.59B in all | $9.89B[^95][^117] |
| **Operating income** | **$20.1** | **20.1%** | After the charge; company reports a 20% margin | $12,988M[^95][^117] |

<figure class="chart"><figcaption><b>Ad-funded platform: $100 of revenue to operating income ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Meta Q3 2026 (quarter ended 30 Sep 2026), GAAP, per $100 of total revenue (97.6 of it advertising), as of 13 Nov 2026; figures are rounded so the bars add and Reality Labs is inside the cost bars. Anchors:[^95][^117][^118]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Ad-funded platform: $100 of revenue to operating income ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.0</text><rect class="bar s1" x="62.7" y="18.0" width="54.9" height="236.0"/><text class="vl" x="90.1" y="14.0" text-anchor="middle">100.0</text><text class="ax" x="94.1" y="268" text-anchor="end" transform="rotate(-35 94.1 268)">Revenue</text><rect class="bar s2" x="138.9" y="18.0" width="54.9" height="48.9"/><text class="vl" x="166.4" y="14.0" text-anchor="middle">-20.7</text><text class="ax" x="170.4" y="268" text-anchor="end" transform="rotate(-35 170.4 268)">Cost of revenue</text><rect class="bar s2" x="215.2" y="66.9" width="54.9" height="73.2"/><text class="vl" x="242.6" y="62.9" text-anchor="middle">-31.0</text><text class="ax" x="246.6" y="268" text-anchor="end" transform="rotate(-35 246.6 268)">R&amp;D</text><rect class="bar s2" x="291.4" y="140.0" width="54.9" height="12.3"/><text class="vl" x="318.9" y="136.0" text-anchor="middle">-5.2</text><text class="ax" x="322.9" y="268" text-anchor="end" transform="rotate(-35 322.9 268)">Marketing and sales</text><rect class="bar s2" x="367.7" y="152.3" width="54.9" height="18.2"/><text class="vl" x="395.1" y="148.3" text-anchor="middle">-7.7</text><text class="ax" x="399.1" y="268" text-anchor="end" transform="rotate(-35 399.1 268)">G&amp;A before charge</text><rect class="bar s1" x="443.9" y="170.5" width="54.9" height="83.5"/><text class="vl" x="471.4" y="166.5" text-anchor="middle">35.4</text><text class="ax" x="475.4" y="268" text-anchor="end" transform="rotate(-35 475.4 268)">Operating income before charge</text><rect class="bar s2" x="520.2" y="170.5" width="54.9" height="36.1"/><text class="vl" x="547.6" y="166.5" text-anchor="middle">-15.3</text><text class="ax" x="551.6" y="268" text-anchor="end" transform="rotate(-35 551.6 268)">Legal charge</text><rect class="bar s1" x="596.4" y="206.6" width="54.9" height="47.4"/><text class="vl" x="623.9" y="202.6" text-anchor="middle">20.1</text><text class="ax" x="627.9" y="268" text-anchor="end" transform="rotate(-35 627.9 268)">Operating income</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $100.0 less $20.7, $31.0, $5.2 and $7.7 is $35.4; less $15.3 is $20.1 (calculated, checked with a script). Family of Apps alone earned $17,117M on $64,158M of revenue, a 26.7% margin, or 42.1% before the charge if the charge sits in that segment (assumption)[^95].

**Per user view.** On 3.64 billion daily active people in September 2026, ad revenue is about $69 per person a year and total revenue $71 (calculated here: quarter x 4 over a September headcount)[^95]. On that base, serving cost is $15, R&D $22, marketing and sales $4 and operating income $14 per person-year (calculated). The mix hides large gaps: Meta says strong growth in lower-monetising regions and surfaces held price per ad down[^119]. An Indian user earns far less than the $69 average (assumption; Meta does not publish revenue by user in India).

**How the reported lines map to the lines a product manager thinks in.** Meta reports none of these splits, so the figures are assumptions about where each line's dollars go and they overlap with the table above.

| Product line | Sits inside | Per $100 | Why |
|---|---|---|---|
| Traffic acquisition | Nowhere, mostly | about 0 | Meta owns the screens, so it pays no search-style distribution fee (assumption) |
| Content and creator costs | Cost of revenue | about 2 | Creator bonuses, partner and content payments (assumption) |
| Infrastructure and AI serving compute | Cost of revenue | about 15 | The 10-Q names data centres, depreciation and third-party cloud as the driver[^118] |
| Ad-ranking and ads-product R&D | R&D | about 9 | Ranking models, measurement, ad tools; the rest of R&D is general AI (assumption) |
| Sales and support | Marketing and sales | 5.2 | Reported line[^118] |
| Trust and safety | Spread over cost of revenue, R&D, G&A | about 5 | Reviewers, integrity models, ad review (assumption) |

The contrast with search: Alphabet paid $16,366M of traffic acquisition cost against $82,012M of Google advertising revenue in Q3 2026, which is 20.0 per $100 (calculated)[^120]. Meta's entire reported cost of revenue is 20.7 per $100 of revenue, so owning the distribution is worth roughly what Google hands to partners (calculated).

**Cost and revenue functions.**
- Ad revenue = daily active people x impressions per person x average price per ad. Q3 shows it: 1.10 x 1.14 is 1.25, close to the 26% growth reported (calculated)[^95]. Price per ad rose because ranking improved: Meta credits GEM with 1.7% more offsite conversions and 9.6% more app conversions[^119].
- Serving cost per impression = infrastructure cost / impressions. Cost of revenue rose 45% against impressions up 10%, so cost per impression rose about 32% (calculated; the line also holds non-ad items)[^118]. It is a step cost: capex of $135B to $145B in 2026 turns into depreciation later[^117].
- R&D is fixed per model generation and does not fall when users fall. Meta's CFO said moving content-understanding models to Muse cut per-unit processing cost by more than 80%[^119].
- Marketing and sales is variable with advertiser count; the AI business assistant lifted conversions almost 5% at the same cost per conversion and advertiser spend 9%[^119].

**Where it leaks.**
- Compute: cost of revenue grew 45% while revenue grew 26%[^118]. The line hit is cost of revenue; the shareholder pays, and the advertiser pays later through a higher price per ad.
- R&D at 31.0 per $100 is the biggest cost, and part of it is third-party AI token cost[^118]. The line hit is R&D; it leaks when a model gain of 1.4% to 9.6% costs more compute than the extra ad revenue (assumption on the trade).
- Legal and trust: 15.3 per $100 went on the teen-harm settlement. The line hit is G&A; teens, parents and attorneys general are the injured side, and the cost lands on advertisers' returns.
- Concentration: Meta's 10-K says substantially all revenue comes from marketers on Facebook and Instagram[^121]. A change in advertiser budgets moves every line at once.
- Price pressure: price per ad rose 14% globally[^119], and one trade report puts the US and Canada rise at 23%[^122] <span class="badge unconfirmed">Unconfirmed</span>. The advertiser line hit is return on ad spend; small advertisers feel it first (assumption).

**Probe in a case.**
- Revenue: split the 26% growth into impressions (+10%) and price (+14%). Ask how much of price is better ranking and how much is scarcity.
- Cost of revenue: ask for cost per 1,000 impressions and the share that is depreciation. Test what happens if impressions grow 10% a year and serving cost per impression stays flat.
- R&D: ask for conversion gain per dollar of compute. A 1.7% lift on $63B of ads is about $1.1B a quarter (calculated, if the lift applied to all ads, which it does not), against a compute bill that is not disclosed.
- Marketing and sales: ask how many advertisers are self-serve and what a support contact costs; small advertisers churn and cost more to serve (assumption).
- Trust and safety: ask what a scam ad costs in refunds, review and fines before deciding to slow ad approval.
- India: ask what ARPU in India is against the $69 average and what a rupee of ad revenue costs to serve. Lower price per ad may still be worth it if serving cost per impression is low.

#### Retail media (proxy: Amazon Ads, with Flipkart or Zomato as India comparator; unit: $100 of ad revenue)

**Retail media is the best margin in retail because the shelf already exists, but its profit is borrowed from sellers: Amazon earns about half of each ad dollar as margin only while sellers can pay it back through sales, and the seller's breakeven return on ad spend, not Amazon's cost, sets the ceiling.**

Unit and base: $100 of Amazon advertising services revenue, Q3 2026 (quarter ended 30 Sep 2026). Revenue was $19,637M, up 10.9% as reported and 12% excluding currency, slowed by Prime Day moving into Q2; Amazon guided Q4 ad growth to the high teens[^5]. Amazon does not split sponsored ads from its demand-side platform and Prime Video ads[^5], so the unit is all ad revenue, mostly sponsored ads (assumption). Amazon reports no ad cost or ad margin, so the revenue line is the only company figure in the main table; every cost is an assumption, shown as such. This is a representative P&L, not Amazon's accounts.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Sponsored-ad revenue** | **$100.0** | **100%** | Clicks x cost per click, or impressions x CPM; set by auction, so it rises with seller demand per search | $19,637M[^5] |
| Ad serving, ranking and measurement compute | -$5.0 | 5.0% | Auction, ranking and reporting on traffic that already exists; incremental cost of an extra ad is small | assumption: little incremental infrastructure |
| Ad sales, support and onboarding | -$10.0 | 10.0% | Account managers, agency incentives, self-serve support | assumption: about a tenth of ad revenue |
| Ad product and ranking R&D | -$14.0 | 14.0% | Sponsored brands, Rufus prompts, measurement, DSP | assumption: below Meta's 31 because the retail stack is shared |
| **Contribution before shelf costs** | **$71.0** | **71.0%** | Revenue less three direct costs | sum of the lines above |
| Referral fees waived to keep ads flowing | -$7.0 | 7.0% | Fee given up on SKUs where Amazon trades fee income for ad income, as in India's below Rs 1,000 waiver | assumption on size; waiver reported[^123] <span class="badge unconfirmed">Unconfirmed</span> |
| Shopper conversion lost to ad load | -$8.0 | 8.0% | Each sponsored slot pushes an organic listing down; lower relevance lowers conversion | assumption |
| Cost to serve ad-driven orders | -$6.0 | 6.0% | Fulfilment, delivery and returns on sales the ad pulled forward, net of fees earned | assumption |
| **Operating margin** | **$50.0** | **50.0%** | After shelf costs | assumption; no ad margin is reported |
| Memo: retail operating income per $100 of ad revenue | $52.5 | n/a | North America $8,723M plus International $1,580M, not summed into the P&L | $10,303M, calculated[^5] |
| Memo: sellers' average ACoS | 28.4 to 32.5 | n/a | Ad spend as a share of ad-attributed sales, the seller's price of an ad |[^124] |

<figure class="chart"><figcaption><b>Retail media: $100 of ad revenue to operating margin ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts. Only the revenue base is a company figure: Amazon advertising services $19,637M, Q3 2026, as of 13 Nov 2026. Every cost bar is an assumption, and Amazon does not report an ad margin. Anchor:[^5]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Retail media: $100 of ad revenue to operating margin ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">25.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">50.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">75.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">100.0</text><rect class="bar s1" x="61.5" y="18.0" width="48.8" height="236.0"/><text class="vl" x="85.9" y="14.0" text-anchor="middle">100.0</text><text class="ax" x="89.9" y="268" text-anchor="end" transform="rotate(-35 89.9 268)">Ad revenue</text><rect class="bar s2" x="129.3" y="18.0" width="48.8" height="11.8"/><text class="vl" x="153.7" y="14.0" text-anchor="middle">-5.0</text><text class="ax" x="157.7" y="268" text-anchor="end" transform="rotate(-35 157.7 268)">Ad serving compute</text><rect class="bar s2" x="197.0" y="29.8" width="48.8" height="23.6"/><text class="vl" x="221.4" y="25.8" text-anchor="middle">-10.0</text><text class="ax" x="225.4" y="268" text-anchor="end" transform="rotate(-35 225.4 268)">Ad sales and support</text><rect class="bar s2" x="264.8" y="53.4" width="48.8" height="33.0"/><text class="vl" x="289.2" y="49.4" text-anchor="middle">-14.0</text><text class="ax" x="293.2" y="268" text-anchor="end" transform="rotate(-35 293.2 268)">Ad product R&amp;D</text><rect class="bar s1" x="332.6" y="86.4" width="48.8" height="167.6"/><text class="vl" x="357.0" y="82.4" text-anchor="middle">71.0</text><text class="ax" x="361.0" y="268" text-anchor="end" transform="rotate(-35 361.0 268)">Contribution</text><rect class="bar s2" x="400.4" y="86.4" width="48.8" height="16.5"/><text class="vl" x="424.8" y="82.4" text-anchor="middle">-7.0</text><text class="ax" x="428.8" y="268" text-anchor="end" transform="rotate(-35 428.8 268)">Referral fees waived</text><rect class="bar s2" x="468.2" y="103.0" width="48.8" height="18.9"/><text class="vl" x="492.6" y="99.0" text-anchor="middle">-8.0</text><text class="ax" x="496.6" y="268" text-anchor="end" transform="rotate(-35 496.6 268)">Shopper conversion cost</text><rect class="bar s2" x="535.9" y="121.8" width="48.8" height="14.2"/><text class="vl" x="560.3" y="117.8" text-anchor="middle">-6.0</text><text class="ax" x="564.3" y="268" text-anchor="end" transform="rotate(-35 564.3 268)">Cost to serve ad orders</text><rect class="bar s1" x="603.7" y="136.0" width="48.8" height="118.0"/><text class="vl" x="628.1" y="132.0" text-anchor="middle">50.0</text><text class="ax" x="632.1" y="268" text-anchor="end" transform="rotate(-35 632.1 268)">Operating margin</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $100 less $5, $10 and $14 is $71; less $7, $8 and $6 is $50 (calculated, checked with a script). Sanity check against a company figure: a 50% margin on $19,637M is $9.8B, about 95% of the two retail segments' $10.3B operating income; at 40% it is 76% and at 60% it is 114%, which would mean the rest of retail loses money (calculated, margin is an assumption)[^5].

**The seller's side of the same $100.** A marketplace take rate has three parts. In sample seller P&Ls reported in February 2023, the referral fee was 15%, fulfilment 20% to 35% and advertising up to 15%, so Amazon took 50% or more of sellers' revenue[^125]. Sellers' average ACoS in 2026 is 28.4% (Jungle Scout) to 32.5% (AdBadger), which is ROAS of 3.5 to 3.1 (calculated)[^124]. Take a seller with a $100 product, $30 of cost of goods, $15 of referral and $20 of fulfilment (assumption): it keeps $35 before ads, so breakeven ACoS is 35% and breakeven ROAS 2.9. At a 32.5% ACoS it keeps 2.5 points on ad-attributed sales (calculated). Amazon cannot raise ad price much further without pushing that seller below zero.

**Comparators.** Instacart reports a full P&L: Q3 2026 revenue $1,095M, of which advertising and other was $331M (30.2%), against operating income of $174M[^126]. Per $100 of order value that is revenue 10.4, cost of revenue 2.9, operating income 1.7 (calculated)[^126]. Ads and other revenue is 1.9 times operating income, almost exactly Amazon's 1.9 times retail operating income (calculated, a coincidence of ratios, not a rule). DoorDash agreed on 29 Oct 2026 to buy Instacart for about $17B, which puts a delivery platform with its own ad business next to Uber and Swiggy[^127]. In India, Flipkart Internet booked Rs 6,317 crore of ad income in FY25, 30.8% of Rs 20,493 crore revenue and 4.2 times its Rs 1,494 crore net loss (calculated)[^128]. Eternal does not report Blinkit ad revenue separately, and a blog's estimate of ad margin above 80% has no named source[^123] <span class="badge unconfirmed">Unconfirmed</span>. Walmart's global advertising grew 38% in Q2 FY27 and reached $6.4B in FY26[^129].

**Cost and revenue functions.**
- Ad revenue = sessions x sponsored slots per session x click rate x cost per click. Cost per click is a second-price-style auction price (assumption), so more sellers bidding on a fixed shelf lifts it without any new cost.
- Incremental cost of an ad = serving compute + support + R&D share. The first two are almost fixed and the shelf is free, which is why margin is high (assumption).
- Fee-versus-ads substitution: waiving a referral of r on a SKU pays only if ad-attributed share of its sales >= r / ACoS. At 15% referral and 30% ACoS that is 50%; at 8% it is 27% (calculated, ACoS sourced above)[^124][^125].
- Seller ROAS limit: ad price can rise until ACoS equals seller margin before ads, about 35% in the example above (assumption).

**Where it leaks.**
- Seller margin: ACoS is now 28.4% to 32.5%, up from roughly 25% to 30% in 2024[^124]. The line hit is the seller's contribution; small sellers exit or cut ads, which lowers Amazon's ad revenue next quarter.
- Ad load and shopper trust: more sponsored slots lower relevance. The line hit is shopper conversion; shoppers who do not buy never reach the ad.
- Fee give-ups: a waiver costs fee income on every SKU, and only the SKUs with high ad attach repay it (referral fees waived line).
- Cannibalised sales: ads on branded searches charge sellers for sales that would have come anyway. The line hit is seller ROAS, not Amazon's cost; the brand sees it as paying for its own name (assumption on size).
- Concentration in timing: ad growth slowed to 10.9% when Prime Day moved quarters[^5]. The advertiser budget follows events, so revenue lumps.

**Probe in a case.**
- Revenue: ask for ad revenue per 100 searches and the share of sellers that advertise. Without it, price and volume cannot be separated.
- Fee waiver: ask for ad attach rate on waived SKUs against the r / ACoS test, before cutting more fees.
- Ad load: ask for conversion with one, two and three sponsored slots per page. Stop where lost organic sales equal added ad revenue.
- Seller ROAS: ask for ACoS and margin before ads by seller size. The segment where ACoS exceeds margin is the churn risk.
- Margin: ask what a platform with no existing shelf, such as a new quick-commerce app, earns per $100 of ads; the 50 above does not transfer without traffic.
- India: ask what share of Flipkart-style ad income comes from sponsored listings against brand display, and whether Rs 6,317 crore in ad income can cover a net loss of Rs 1,494 crore if seller growth slows.

#### Independent DSP and ad network (proxy: The Trade Desk, with Criteo or Taboola as the contrast)

**The Trade Desk keeps about 21.6 cents of every dollar spent on its platform as revenue and 4.4 cents as operating income, because the fee has to pay for compute, engineers and a global sales force that do not shrink when spend stalls; in Q3 2026 revenue fell 0.5% while platform operations cost rose 23.4%.**

Unit and base: $100 of gross spend, meaning what advertisers spend on the platform including the fee. Revenue here is net, not gross: the company "reports revenue net of amounts it pays suppliers for the cost of advertising inventory"[^130], so the other $78.4 of each $100 is media and supplier cost the platform never books as revenue. The base year is FY2025 because gross spend is disclosed once a year: $13,394.7M against revenue of $2,896.3M, a ratio of 21.6% (calculated)[^115]. The same ratio for 2024 is 20.3% (calculated from $2,444.8M and $12,040.9M), which matches the 20.3% AdExchanger reported for 2024 in April 2025[^131]. An August 2026 article instead cites an outside estimate of "a 12 to 15% range" for the take rate; the company does not publish one, and the gap is probably fee alone against fee plus data and services[^132] <span class="badge unconfirmed">Unconfirmed</span>. These are representative per-unit numbers rescaled from one company's filing, not its accounts; lines are rounded to 0.1, so a subtotal can differ by 0.1.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Gross spend (base)** | **$100.0** | base | Advertisers x budgets x share of wallet | $13,394.7M in 2025, up 11%[^115] |
| Media and supplier cost passed through | -$78.4 | base | Inventory bought from exchanges and publishers plus supplier data; not the platform's revenue | gross spend less revenue (calculated) |
| **Revenue (platform fee, data, services)** | **$21.6** | **100%** | Gross spend x take rate | $2,896.3M, up from $2,444.8M[^115] |
| Platform operations | $4.6 | 21.4% | Queries per second x compute cost, plus data costs, hosting and client support; grows with query volume, not spend | $619.1M, up from $472.0M[^115] |
| Sales and marketing | $4.8 | 22.2% | Account teams, agency incentives and events; step cost per region | $644.3M[^115] |
| Technology and development | $3.9 | 18.1% | Engineers on Kokai, OpenPath and AI; a step cost per product | $525.1M[^115] |
| G&A | $3.9 | 17.9% | Finance, legal and corporate cost; 2025 carried CEO long-term grants | $518.5M, down from $535.8M[^115] |
| **Total operating expenses** | **$17.2** | **79.7%** | Sum of the four lines | $2,307.0M[^115] |
| **Operating income (margin)** | **$4.4** | **20.3%** | Revenue less operating expenses | $589.3M[^115] |
| Memo: stock-based pay (inside the lines above) | $3.7 | 16.9% | Equity granted to staff; spread across all four lines | $490.6M[^115] |
| Memo: net income | $3.3 | 15.3% | After other income of $69.4M and tax of $215.5M | $443.3M[^115] |

<figure class="chart"><figcaption><b>Independent DSP: platform revenue per $100 of gross spend to operating income ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts: The Trade Desk GAAP, year ended 31 Dec 2025, per $100 of gross spend ($13,394.7M); the other $78.4 of each $100 is media and supplier cost the platform passes through and does not report as revenue. Scaling is calculated. As of 13 Nov 2026. Anchors:[^115]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Independent DSP: platform revenue per $100 of gross spend to operating income ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="195.0" y2="195.0"/><text class="ax" x="46" y="199.0" text-anchor="end">6.0</text><line class="g" x1="52" x2="662" y1="136.0" y2="136.0"/><text class="ax" x="46" y="140.0" text-anchor="end">12.0</text><line class="g" x1="52" x2="662" y1="77.0" y2="77.0"/><text class="ax" x="46" y="81.0" text-anchor="end">18.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">24.0</text><rect class="bar s1" x="66.2" y="41.6" width="73.2" height="212.4"/><text class="vl" x="102.8" y="37.6" text-anchor="middle">21.6</text><text class="ax" x="102.8" y="270" text-anchor="middle">Revenue (fee,</text><text class="ax" x="102.8" y="282" text-anchor="middle">data, services)</text><rect class="bar s2" x="167.9" y="41.6" width="73.2" height="45.2"/><text class="vl" x="204.5" y="37.6" text-anchor="middle">-4.6</text><text class="ax" x="204.5" y="270" text-anchor="middle">Platform</text><text class="ax" x="204.5" y="282" text-anchor="middle">operations</text><rect class="bar s2" x="269.6" y="86.8" width="73.2" height="47.2"/><text class="vl" x="306.2" y="82.8" text-anchor="middle">-4.8</text><text class="ax" x="306.2" y="270" text-anchor="middle">Sales and</text><text class="ax" x="306.2" y="282" text-anchor="middle">marketing</text><rect class="bar s2" x="371.2" y="134.0" width="73.2" height="38.3"/><text class="vl" x="407.8" y="130.0" text-anchor="middle">-3.9</text><text class="ax" x="407.8" y="270" text-anchor="middle">Technology and</text><text class="ax" x="407.8" y="282" text-anchor="middle">development</text><rect class="bar s2" x="472.9" y="172.4" width="73.2" height="38.3"/><text class="vl" x="509.5" y="168.4" text-anchor="middle">-3.9</text><text class="ax" x="509.5" y="270" text-anchor="middle">G&amp;A</text><rect class="bar s1" x="574.6" y="210.7" width="73.2" height="43.3"/><text class="vl" x="611.2" y="206.7" text-anchor="middle">4.4</text><text class="ax" x="611.2" y="270" text-anchor="middle">Operating income</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $21.6 of revenue less $17.2 of operating cost leaves $4.4, and the four cost lines add to $17.2 (calculated, checked with a script). The base year is the last full year before the squeeze. In Q3 2026 revenue was $736.0M against $739.4M a year earlier, platform operations were $200.2M or 27.2% of revenue (21.9% a year earlier), and operating income was $92.6M, or 12.6% of revenue against 21.8% (calculated)[^133][^134]. That quarter held $44.3M of restructuring charges and $95.1M of stock-based pay; adjusted EBITDA was $265.8M, a 36% margin; and retention stayed above 95%[^133]. The CFO said about 3 points of Q3 revenue came from a strategic partner deal that will not recur, and that certain costs once booked as a reduction of revenue now sit in platform operations, without a figure[^76]. So part of the cost rise is reclassification, and the size is unknown <span class="badge unconfirmed">Unconfirmed</span>.

Contrast with ad networks. Criteo and Taboola book gross revenue and then subtract the cost of buying the traffic, so their revenue and margins are not comparable with the net figures above. Compare them after traffic cost.

| Company (quarter to 30 Sep 2026) | Revenue basis | What it keeps after traffic cost | Profit read | Basis |
|---|---|---|---|---|
| The Trade Desk | Net fee on spend | Revenue $736.0M is already net | Operating income 12.6% of revenue |[^133] |
| Criteo | Gross | Contribution ex-TAC $240.4M, 57.7% of $416.5M revenue; about 20% of $1.2B media spend (calculated, spend is rounded) | Adjusted EBITDA $64.5M, 27% of contribution ex-TAC, down from 36% |[^135] |
| Taboola | Gross | Revenue $462.3M less traffic cost $277.6M (60.1% of revenue, calculated); ex-TAC gross profit $188.8M | Adjusted EBITDA $56.0M, 29.7% of ex-TAC gross profit (calculated); operating income $26.9M includes part of a roughly $77M nine-month settlement gain |[^136] |

The read-across: Criteo's contribution ex-TAC is about 20 cents of each media dollar, the same range as The Trade Desk's fee ratio (calculated), and both are under pressure; Criteo's contribution ex-TAC fell 17% in the quarter[^135].

**Cost and revenue functions.**
- Revenue = gross spend x take rate. Gross spend = advertisers x budget x share of wallet. The CEO said the take rate has moved within 1.5 points of its average over a decade and that he would consider cutting it if growth made up the difference[^76].
- Platform operations = queries handled x compute cost per query + data purchases + hosting. It scales with queries, not with dollars, so when spend per query falls, the cost per spend dollar rises. In Q3 2026 it rose 23.4% while revenue fell 0.5%[^134].
- Sales, technology and G&A are mostly people and step costs: the September 2026 cut removed about 575 roles, roughly 15% of 3,843 staff[^134].
- Operating margin = take rate - (platform operations + S&M + T&D + G&A, each per dollar of spend). With costs held, a one-point cut in take rate takes operating income from $4.4 to $3.4 per $100, a 23% fall (calculated).

**Where it leaks.**
- Take rate against free fees: Amazon's DSP charges 1% on open-web publisher ads and nothing on programmatic guaranteed deals on its own media[^132]. The line hit is revenue; the advertiser gains, the platform loses.
- Compute cost: platform operations went from 21.9% to 27.2% of revenue in a year[^134]. The line hit is platform operations; shareholders pay.
- Agency concentration: two holding companies each exceeded 10% of gross billings in 2025[^115], and the Publicis dispute ran until June 2026[^76]. The line hit is revenue and sales and marketing.
- Stock-based pay: 16.9% of revenue in 2025, which is why GAAP operating margin is 20.3% while the Q3 2026 adjusted EBITDA margin is 36%[^133]. The line hit is every function.
- Opaque fee: the company does not publish its take rate and gave no gross spend for Q3 2026[^76]. The line hit is revenue; advertisers and agencies cannot check what they pay.

**Probe in a case.**
- Revenue line: ask for the take rate split between platform fee and data or services, by client size, and whether revenue is gross or net before comparing any two ad-tech margins.
- Take-rate cut: with costs fixed, cutting the take rate from 21.6 to 19.6 needs spend to rise about 10.2% (100 x 21.6 / 19.6, calculated) just to hold revenue; ask whether the spend would come.
- Platform operations: ask cost per billion queries and the share of queries that become bids; cutting wasted queries (supply path clean-up) is the cheapest margin gain.
- Sales and marketing: ask the revenue share of the top holding companies and what rebates or incentives they receive.
- Indian ad tech: ask the average CPM; if CPMs are lower, the same compute cost per query sits on less spend, so the take rate must be higher or the compute cheaper (assumption).

#### Martech SaaS (proxy: Braze or Klaviyo; Indian proxy MoEngage or CleverTap)

**Klaviyo turned each revenue dollar into 74.2 cents of gross profit in Q3 2026 and spent 37.1 cents of it on sales and marketing, ending at a GAAP operating result of -1.2 cents; net revenue retention of 108% is what makes that selling cost pay back.**

Unit and base: $100 of revenue for the three months ended 30 September 2026. Revenue is mainly subscription fees and the release does not split it, so total revenue is the base[^137]. Q3 revenue was $387.2M, up 25%, from more than 211,000 customers[^116]. Per customer-year that is about $7,340 (calculated here: Q3 revenue x 4 / 211,000, rough because "over 211,000" is a floor and text-message revenue peaks in Q4). Plans are tiered by the number of consumer profiles stored and by messages sent[^137]. The release does not split cost of revenue, so messaging, hosting and support sit in one line. Representative per-unit numbers rescaled from one company's filing, not its accounts.

| Line | Per unit | Share | What drives it (cost or revenue function) | Basis |
|---|---|---|---|---|
| **Revenue** | **$100.0** | **100%** | Customers x profile-tier price + message volume | $387.2M, up 25% from $310.9M[^116] |
| Cost of revenue (cloud, outbound messages, support, amortised software) | $25.8 | 25.8% | Fixed cloud and support plus a variable cost per email, text and WhatsApp message sent | $99.8M, up 31.1%; $14.6M of the $23.7M rise came from texts and WhatsApp, 62% (calculated)[^137] |
| **Gross profit** | **$74.2** | **74.2%** | Revenue less cost of revenue | $287.4M, 74.2% against 75.5% a year earlier[^116] |
| Sales and marketing | $37.1 | 37.1% | Commissions, partner revenue share and advertising; Shopify revenue-share fees were $9.3M, 2.4 of the 37.1 (calculated) | $143.7M[^137][^116] |
| Research and development | $25.2 | 25.2% | Engineers on the platform and new agents; a step cost per product | $97.5M, up from $72.7M[^116] |
| G&A | $13.1 | 13.1% | Corporate cost and payment-processing fees | $50.7M[^116] |
| **Total operating expenses** | **$75.4** | **75.4%** | Sum of the three lines | $291.9M[^116] |
| **Operating result (margin)** | **-$1.2** | **-1.2%** | Gross profit less operating expenses | -$4.5M[^116] |
| Memo: stock-based pay (inside the lines above) | $10.9 | 10.9% | Equity granted to staff | $42.1M; non-GAAP operating income $56.9M, 14.7%[^116] |
| Memo: net income | $0.2 | 0.2% | After $6.6M of other income, mostly interest, and $1.4M of tax | $0.7M[^116] |

<figure class="chart"><figcaption><b>Martech SaaS: $100 of revenue to GAAP operating result ($ per $100)</b> <em>$</em><span class="cs"> Representative unit P&L, not company accounts: Klaviyo GAAP, three months ended 30 Sep 2026, scaled to $100 of revenue (calculated). As of 13 Nov 2026. Anchors:[^116][^137]</span></figcaption><svg viewBox="0 0 680 340" role="img" aria-label="Martech SaaS: $100 of revenue to GAAP operating result ($ per $100) ($)"><line class="g" x1="52" x2="662" y1="254.0" y2="254.0"/><text class="ax" x="46" y="258.0" text-anchor="end">-30.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8"/><text class="ax" x="46" y="210.8" text-anchor="end">0.0</text><line class="g" x1="52" x2="662" y1="159.6" y2="159.6"/><text class="ax" x="46" y="163.6" text-anchor="end">30.0</text><line class="g" x1="52" x2="662" y1="112.4" y2="112.4"/><text class="ax" x="46" y="116.4" text-anchor="end">60.0</text><line class="g" x1="52" x2="662" y1="65.2" y2="65.2"/><text class="ax" x="46" y="69.2" text-anchor="end">90.0</text><line class="g" x1="52" x2="662" y1="18.0" y2="18.0"/><text class="ax" x="46" y="22.0" text-anchor="end">120.0</text><line class="g" x1="52" x2="662" y1="206.8" y2="206.8" stroke-width="1.5"/><rect class="bar s1" x="64.2" y="49.5" width="62.7" height="157.3"/><text class="vl" x="95.6" y="45.5" text-anchor="middle">100.0</text><text class="ax" x="95.6" y="270" text-anchor="middle">Revenue</text><rect class="bar s2" x="151.3" y="49.5" width="62.7" height="40.6"/><text class="vl" x="182.7" y="45.5" text-anchor="middle">-25.8</text><text class="ax" x="182.7" y="270" text-anchor="middle">Cost of</text><text class="ax" x="182.7" y="282" text-anchor="middle">revenue</text><rect class="bar s1" x="238.5" y="90.1" width="62.7" height="116.7"/><text class="vl" x="269.9" y="86.1" text-anchor="middle">74.2</text><text class="ax" x="269.9" y="270" text-anchor="middle">Gross profit</text><rect class="bar s2" x="325.6" y="90.1" width="62.7" height="58.4"/><text class="vl" x="357.0" y="86.1" text-anchor="middle">-37.1</text><text class="ax" x="357.0" y="270" text-anchor="middle">Sales and</text><text class="ax" x="357.0" y="282" text-anchor="middle">marketing</text><rect class="bar s2" x="412.8" y="148.4" width="62.7" height="39.6"/><text class="vl" x="444.1" y="144.4" text-anchor="middle">-25.2</text><text class="ax" x="444.1" y="270" text-anchor="middle">R&amp;D</text><rect class="bar s2" x="499.9" y="188.1" width="62.7" height="20.6"/><text class="vl" x="531.3" y="184.1" text-anchor="middle">-13.1</text><text class="ax" x="531.3" y="270" text-anchor="middle">G&amp;A</text><rect class="bar s1" x="587.1" y="206.8" width="62.7" height="1.9"/><text class="vl" x="618.4" y="202.8" text-anchor="middle">-1.2</text><text class="ax" x="618.4" y="270" text-anchor="middle">Operating</text><text class="ax" x="618.4" y="282" text-anchor="middle">result</text></svg><div class="lg"><span><i class="sw s1"></i>Revenue or subtotal</span><span><i class="sw s2"></i>Cost</span><span><i class="sw s3"></i>Other income</span></div></figure>

Subtotals tie: $100.0 less $25.8 leaves $74.2, and $74.2 less $75.4 of operating cost leaves -$1.2 (calculated, checked with a script). A year earlier operating expenses were 79.0% of revenue and gross margin 75.5%, so the operating result was -3.5% (calculated): scale won back 3.6 points of operating cost and messaging cost took back 1.3 points of gross margin[^116].

Net revenue retention effect. Klaviyo's NRR was 108% against 109% a year earlier; it counts expansion, price increases and reactivations, excludes new customers, and the company blamed the dip on lapping earlier price changes[^137][^10]. Braze reported 110% for all customers and 112% for customers above $500K of ARR for the 12 months to 31 July 2026[^138]; MoEngage's enterprise NRR was about 120%, enterprise only[^139]. The effect on this P&L: a $100 cohort bills $126 after three renewals at NRR 108 (1.08 cubed) and $73 at NRR 90 (calculated), at the same 74.2% gross margin, with little new selling cost on the expansion (assumption). With 25% revenue growth and an NRR of 108%, about 8 points of growth come from existing customers and about 17 from new ones (calculated, approximate because NRR is a trailing, ARR-weighted figure). Against that, Q3 selling cost of $143.7M compares with a rise of $76.3M in quarterly revenue, $1.88 of S&M per $1 of new revenue (calculated, crude because S&M also retains). That is why NRR drift from 109 to 108 matters more than it looks.

Contrast, Braze (quarter to 31 July 2026): revenue $227.2M, up 26.2%, of which subscription $207.7M or 91.4%; cost of revenue 33.2% of revenue (GAAP gross margin 66.8%); S&M 40.9%, R&D 19.9%, G&A 14.0%; GAAP operating result -8.0%, non-GAAP operating margin 9.7%; stock-based pay 15.7% of revenue (calculated from the release's dollar lines)[^138]. Braze had 2,789 customers, 361 of them above $500K of ARR, so revenue per customer-year is about $326,000 (calculated) against Klaviyo's $7,340. Klaviyo is a self-serve product sold through a commerce platform; Braze is sales-led enterprise software, which fits its higher S&M and lower margin (an inference).

Indian proxies, indicative only. MoEngage India Pvt Ltd (standalone) reported FY24 revenue of Rs 311.5 Cr, expenses of Rs 326.9 Cr and a loss of Rs 15.4 Cr, a -4.9% margin; FY23 revenue was Rs 244.8 Cr[^15]. Inc42 reported in February 2026 that MoEngage had ARR near $100M, enterprise customers at about 70% of revenue, and a regional split of about 30% North America, 25% Europe and Middle East and 45% India and Southeast Asia[^139]. CleverTap Pvt Ltd reported FY25 revenue of Rs 523.1 Cr, expenses of Rs 457.9 Cr and profit of Rs 48.6 Cr, a 9.3% margin, with revenue up 17.9%[^14]. These are standalone Indian entities from an aggregator page that says to verify; group accounts including overseas parents are not shown, so margins are not comparable with Klaviyo's <span class="badge unconfirmed">Unconfirmed</span>. A search turned up no gross margin or cost split for either company.

**Cost and revenue functions.**
- Revenue = customers x (tier price by profiles + message overage). NRR = (expansion + price rises - contraction - churn) / starting ARR; Klaviyo's includes price rises, so NRR can flatter real usage growth[^137].
- Cost of revenue = fixed cloud and support + messages sent x cost per message. Email is cheap; text and WhatsApp carry carrier or platform fees, so mix shift cuts gross margin. Management expects gross margin to "decline modestly in the near term" as text and WhatsApp volume grows[^137].
- S&M = commissions + partner revenue share + advertising. The Shopify share is variable with referred revenue ($9.3M in Q3), and prepaid-marketing amortisation of $13.2M is fixed[^137].
- Operating margin = gross margin - S&M - R&D - G&A. R&D and G&A are step and fixed costs, so their share falls with scale; messaging and S&M are variable and do not.

**Where it leaks.**
- Messaging mix: cost of revenue rose 31.1% against revenue growth of 25%, and gross margin fell from 75.5% to 74.2%[^137]. The line hit is cost of revenue; the vendor carries it unless pricing passes it on.
- Platform dependence: about 77.9% of ARR at 31 December 2025 came from customers also using Shopify, and the agreement runs to 2029[^137]. The line hit is S&M and revenue; merchants face one vendor decision made by their platform.
- Retention drift: NRR slipped to 108% from 109%. The line hit is revenue; the vendor must find more new logos at 37.1 cents of S&M per dollar.
- Q4 seasonality: text usage is concentrated in Q4, so cost of revenue jumps in the holiday quarter[^137]. The line hit is cost of revenue; customers feel it as overage bills.
- Stock-based pay: 10.9% of revenue is the gap between a 14.7% non-GAAP and a -1.2% GAAP operating margin[^116]. The line hit is every function; shareholders pay through dilution.

**Probe in a case.**
- Revenue line: ask NRR by customer size and how much of it is price rises against more profiles or messages.
- Cost of revenue: ask cost per message by channel (email, SMS, WhatsApp, push) and whether messages are priced at cost, marked up or bundled; in India, add that WhatsApp template pricing and TRAI sender rules set the floor (assumption).
- S&M line: ask CAC payback by channel and the revenue share paid to partners; test a case where the top partner's share rises.
- Gross margin: ask what a 10-point rise in text and WhatsApp mix does to gross margin; at 62% of the cost increase from messaging, the answer is not small.
- R&D line: ask whether new AI agents are priced per outcome, per seat or bundled; unpriced agents add compute cost with no revenue.
- Operating margin: argue on GAAP and show the stock-pay bridge (10.9 points).

#### Side by side

**The four models earn in different places: the platform keeps almost all of a high-priced auction, retail media borrows margin from sellers, the DSP lives on a 21.6% fee that compute and people eat, and martech lives on retention.**

| Model | Take rate or gross margin | Biggest cost | Path to profit | Capital intensity |
|---|---|---|---|---|
| Ad-funded platform (Meta) | Gross margin 79.3% (calculated here: 100 less cost of revenue of 20.7); operating margin 35.4% before a one-off legal charge, 20.1% after[^118] | Research and development at 31.0 per $100, then cost of revenue at 20.7[^118] | Already there: raise price per ad (up 14%) and impressions (up 10%) faster than compute and legal cost[^95] | High: 2026 capex guided at $135B to $145B[^4] |
| Retail media (Amazon Ads) | About 50 per $100 of ad revenue as operating margin, an assumption because no ad margin is reported | Ad product and ranking R&D at 14.0 and ad sales at 10.0 (assumption); the real ceiling is the seller's breakeven return | Add ad slots to traffic that already exists; trade referral fees for ad income | Low on top of the retail base (assumption) |
| Independent DSP (The Trade Desk) | Revenue is 21.6% of gross spend; operating margin 20.3% of revenue, 4.4 per $100 of spend (calculated)[^115] | Sales and marketing at $4.8 and platform operations at $4.6 per $100 of spend[^115] | Hold the take rate, cut compute per query; Q3 2026 revenue fell 0.5% while platform operations rose 23.4%[^36] | Low to medium: nine-month 2026 capex of $226.7M was 28% of operating cash flow of $803.7M (calculated)[^133] |
| Martech SaaS (Klaviyo) | Gross margin 74.2%[^116] | Sales and marketing at 37.1% of revenue[^137] | Lift net retention (108%), scale R&D and G&A, hold messaging margin; GAAP operating result was -1.2% | Low: free cash flow margin 6.4% (calculated here: $24.8M over $387.2M)[^116] |

Convergence, line one: retail media and DSPs now collide, so the open-web fee is squeezed by the owner of the shelf. Amazon's DSP charges about 1% on open-web inventory, and Criteo's retail media line shows a network chasing the same retail budgets.[^132][^135] Convergence, line two: platforms keep building what martech and agencies sell. Klaviyo already depends on one commerce platform for about 77.9% of ARR, and The Trade Desk's AI tools claim 32% lower cost per acquisition across 62 launch campaigns (a company claim), which moves value toward whoever owns the model (an inference).[^137][^134] In a case, ask which line the customer buys on purpose (a subscription) and which is taken from a flow they would run anyway (a take rate or ad fee), because the second kind is the one regulation or a rival's price can remove.


::: sources
Built on:
- IIMB Sigma PM Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2026
- ISB BTC Handbook 2025
Cited: 139 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 26 items in this module
As of: 14 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: ISB BTC Handbook 2026, p.24
[^2]: [ppc.land](https://ppc.land/google-search-sales-gain-just-79m-on-q2-as-query-growth-hits-5-year-high/)
[^3]: [cordcuttersnews.com](https://cordcuttersnews.com/?p=258849)
[^4]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/)
[^5]: [ppc.land](https://ppc.land/amazon-ad-revenue-growth-drops-to-11-after-prime-day-moves-to-june/)
[^6]: [aboutamazon.com](https://aboutamazon.com/news/company-news/amazon-earnings-q3-2026-report)
[^7]: [adexchanger.com](https://adexchanger.com/marketers/the-trade-desk-faces-headwinds-as-investors-reconsider-the-thesis-of-objective-indie-ad-tech/)
[^8]: [ag.ny.gov](https://ag.ny.gov/sites/default/files/court-filings/united-states-of-america-et-al-v-google-llc-memorandum-opinion-2025.pdf)
[^9]: [ppc.land](https://ppc.land/applovin-revenue-gains-55-to-2-18bn-as-new-ad-models-lift-gaming/)
[^10]: [s25.q4cdn.com](https://s25.q4cdn.com/801988311/files/doc_news/Klaviyo-Delivers-Solid-Q3-with-Enterprise-Growth-Multi-Product-Strength-and-Agent-Traction-2026.pdf)
[^11]: [businesswire.com](https://businesswire.com/news/home/20260908586699/en/Braze-Reports-Strong-Fiscal-Second-Quarter-2027-Results)
[^12]: [developers.facebook.com](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)
[^13]: [myoperator.com](https://myoperator.com/blog/whatsapp-business-api-pricing-india-2026)
[^14]: [inc42.com](https://inc42.com/company/clevertap/financials/)
[^15]: [inc42.com](https://inc42.com/company/moengage/financials/)
[^16]: [aiweekly.co](https://aiweekly.co/alerts/openai-says-chatgpt-ads-hit-1b-annualized-run-rate-in-under-200-days-as-self)
[^17]: [businesstoday.in](https://businesstoday.in/technology/artificial-intelligence/story/chatgpt-ads-arrive-in-india-as-openai-targets-free-go-users-in-major-revenue-push-ahead-of-ipo-551655-2026-08-27)
[^18]: [ppc.land](https://ppc.land/warc-forecasts-social-media-ad-spend-gains-21-3-to-394-6bn-in-2026/)
[^19]: [bandt.com.au](https://bandt.com.au/apparent-contradiction-surging-social-retail-media-search-investment-fuels-11-9-global-ad-spend-growth/)
[^20]: [mediaplanningtool.com](https://mediaplanningtool.com/the-trade-desk/pricing)
[^21]: [ppc.land](https://ppc.land/doj-loses-adx-divestiture-bid-as-brinkema-accepts-behavioral-remedies/)
[^22]: [ana.net](https://ana.net/content/show/id/pr-2026-05-programmatic)
[^23]: [privacysandbox.google.com](https://privacysandbox.google.com/blog/update-on-plans-for-privacy-sandbox-technologies)
[^24]: [support.google.com](https://support.google.com/google-ads/answer/1722122)
[^25]: [support.google.com](https://support.google.com/google-ads/answer/6366577)
[^26]: [law.justia.com](https://law.justia.com/cases/federal/district-courts/district-of-columbia/dcdce/1:2020cv03010/223205/1436/)
[^27]: [firebase.google.com](https://firebase.google.com/docs/cloud-messaging/understand-delivery)
[^28]: [support.google.com](https://support.google.com/mail/answer/81126)
[^29]: [support.google.com](https://support.google.com/mail/answer/14229414)
[^30]: [trai.gov.in](https://trai.gov.in/sites/default/files/2026-09/PR_No119of2026.pdf)
[^31]: [wppmedia.com](https://wppmedia.com/news/report-this-year-next-year-midyear-2026)
[^32]: [exchange4media.com](https://exchange4media.com/advertising-news/global-ad-revenue-to-grow-89-by-end-of-2026-wpp-media-155474.html)
[^33]: [dentsu.com](https://dentsu.com/news-releases/ad-spend-growth-is-projected-to-slow-to-5-percent-in-2026-still-outpacing-economic-growth)
[^34]: [warc.com](https://warc.com/press/press-releases/25-12-11_global-ad-market-prospects-upgraded-to-8-but-growth-concentrated-in-big-tech-platforms)
[^35]: [magnaglobal.com](https://magnaglobal.com/?p=9255)
[^36]: [investors.thetradedesk.com](https://investors.thetradedesk.com/news-and-events/news/news-details/2026/The-Trade-Desk-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
[^37]: [exchange4media.com](https://exchange4media.com/advertising-news/pmar-2026-indias-rs-155-lakh-crore-ad-market-is-already-60-digital-152117.html)
[^38]: [exchange4media.com](https://exchange4media.com/marketing-news/indias-total-adex-poised-to-cross-rs-175-lakh-crore-in-2026-pmar-152312.html)
[^39]: [ppc.land](https://ppc.land/salesforce-agrees-to-buy-braze-for-5-66bn-in-cash/)
[^40]: [congress.gov](https://congress.gov/crs_external_products/LSB/HTML/LSB11362.html)
[^41]: [ppc.land](https://ppc.land/european-commission-releases-public-google-adtech-decision-as-structural-remedies-loom/)
[^42]: [thenextweb.com](https://thenextweb.com/news/google-ad-exchange-no-divestiture-brinkema-ruling-eu-adtech-2-95bn-structural-remedy-dma)
[^43]: [nairametrics.com](https://nairametrics.com/2025/12/08/meta-to-give-eu-users-choice-over-personalised-ads-from-january-2026/)
[^44]: [medianama.com](https://medianama.com/2026/02/223-whatsapp-sc-users-control-data-sharing-what-this-means/)
[^45]: [compliancehub.wiki](https://compliancehub.wiki/india-dpdp-consent-manager-november-2026-phase-two-deadline-compliance/)
[^46]: [adexchanger.com](https://adexchanger.com/privacy/google-pulls-the-plug-on-topics-paapi-and-other-major-privacy-sandbox-apis-as-the-cma-says-cheerio/)
[^47]: [techpolicy.press](https://techpolicy.press/a-deep-dive-into-the-antitrust-remedies-that-spared-googles-ad-tech-business/)
[^48]: [legal500.com](https://legal500.com/intelligence/united-states/antitrust-competition-law/antitrust-&-competition-technology-q3-2026-update)
[^49]: [thedesk.net](https://thedesk.net/2026/10/alphabet-google-youtube-q3-2026-earnings-report/)
[^50]: [ppc.land](https://ppc.land/google-files-appeal-challenging-six-year-search-remedies/)
[^51]: [theusastandard.com](https://theusastandard.com/technology/doj-google-chrome-appeal-behavioral-remedies)
[^52]: [wtop.com](https://wtop.com/social-media/2026/01/ftc-says-it-will-appeal-meta-antitrust-decision/)
[^53]: [washingtontimes.com](https://washingtontimes.com/news/2026/jan/21/ftc-says-appeal-meta-antitrust-ruling/)
[^54]: [ppc.land](https://ppc.land/metas-2026-dma-report-reveals-whatsapp-ads-a-eu200m-fine-and-a-defiant-stance-on-personalized-advertising/)
[^55]: [beuc.eu](https://beuc.eu/press-releases/metas-latest-consent-ads-model-still-unlawful-according-consumer-groups-analysis)
[^56]: [ppc.land](https://ppc.land/italy-fines-apple-eu98-6-million-for-making-developers-ask-users-twice/)
[^57]: [thenextweb.com](https://thenextweb.com/news/apple-att-consent-germany-bundeskartellamt)
[^58]: [techradar.com](https://techradar.com/pro/security/google-privacy-sandbox-is-no-more)
[^59]: [ppc.land](https://ppc.land/chrome-kills-most-privacy-sandbox-technologies-after-adoption-fails/)
[^60]: [india-briefing.com](https://india-briefing.com/news/dpdp-rules-2025-india-data-protection-law-compliance-40769.html)
[^61]: [mojoauth.com](https://mojoauth.com/blog/india-dpdp-consent-managers-november-2026.md)
[^62]: [outlookbusiness.com](https://outlookbusiness.com/explainers/cci-launches-new-probe-into-googles-adtech-stack-what-are-the-allegations-against-it)
[^63]: [storyboard18.com](https://storyboard18.com/how-it-works/meta-whatsapp-move-supreme-court-against-nclat-order-on-%e2%82%b9213-crore-cci-penalty-87561.htm)
[^64]: [developers.facebook.com](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing.md)
[^65]: [quickreply.ai](https://quickreply.ai/whatsapp-automation/whatsapp-business-api-pricing)
[^66]: [sansalegal.com](https://sansalegal.com/post/asci-influencer-advertising-guidelines-2026-disclosure-rules-for-paid-content-and-ai-influencers)
[^67]: [exchange4media.com](https://exchange4media.com/industry-briefing-news/asci-launches-influencer-led-consumer-awareness-campaign-on-greenwashing-and-dark-patterns-152397.html)
[^68]: [socialsamosa.com](https://socialsamosa.com/industry-updates/ban-wipes-rs-15-billion-ipl-ad-revenue-9756856)
[^69]: [blog.fxrm.com](https://blog.fxrm.com/google-and-yahoos-2024-bulk-sender-rules-two-years-on-what-actually-got-enforced/)
[^70]: [ftc.gov](https://ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
[^71]: [bytebacklaw.com](https://bytebacklaw.com/2026/06/u-s-state-privacy-law-landscape-expands-to-24-states-what-the-latest-legislative-wave-means-for-businesses/)
[^72]: [morganlewis.com](https://morganlewis.com/ja/blogs/sourcingatmorganlewis/2026/08/eu-ai-acts-transparency-rules-what-went-into-effect-on-2-august)
[^73]: [about.fb.com](https://about.fb.com/news/2025/07/ending-political-electoral-and-social-issue-advertising-in-the-eu/)
[^74]: [marketingdive.com](https://marketingdive.com/news/googles-ai-overhaul-of-search-hits-snags-as-ad-revenue-growth-cools/873150)
[^75]: [thedesk.net](https://thedesk.net/2026/10/amazon-q3-2026-earnings-report/)
[^76]: [ppc.land](https://ppc.land/trade-desks-flat-q3-included-3-points-from-a-partner-deal-that-wont-recur/)
[^77]: [appsflyer.com](https://appsflyer.com/blog/)
[^78]: [appsflyer.com](https://appsflyer.com/company/newsroom/)
[^79]: [webull.com](https://webull.com/news/15544673588719616)
[^80]: [itiger.com](https://itiger.com/news/2565504625)
[^81]: [finviz.com](https://finviz.com/news/416356/klaviyo-beats-and-raises-again-but-a-21-q4-guide-slipping-nrr-and-a-missing-2027-outlook-keep-the-deceleration-story-front-and-center)
[^82]: [s25.q4cdn.com](https://s25.q4cdn.com/801988311/files/content_files/Klaviyo-Q3-2026-Earnings-Transcript.pdf)
[^83]: [entrackr.com](https://entrackr.com/tag/moengage)
[^84]: [entrackr.com](https://entrackr.com/tag/clevertap)
[^85]: [openai.com](https://openai.com/index/our-approach-to-advertising-and-expanding-access/)
[^86]: [thedesk.net](https://thedesk.net/2026/10/warc-global-ad-spending-forecast-2026-revised/)
[^87]: [insight.dentsu.com](https://insight.dentsu.com/ad-spend-may-2026/)
[^88]: [ssrana.in](https://ssrana.in/articles/meity-notifies-final-digital-personal-data-protection-rules-2025/)
[^89]: [ppc.land](https://ppc.land/trade-desk-revenue-drops-0-5-its-first-decline-since-its-2016-ipo)
[^90]: [martechedge.com](https://martechedge.com/news/klaviyo-q3-revenue-climbs-25-as-ai-agents-and-enterprise-adoption-expand)
[^91]: [ppc.land](https://ppc.land/applovin-revenue-gains-55-to-2-18bn-as-new-ad-models-lift-gaming)
[^92]: [multibagg.ai](https://multibagg.ai/market-pulse/articles/affle-q2-revenue-growth-outlook-announcement-cmvxt15af001s2gq6a2qqrfrg)
[^93]: [ppc.land](https://ppc.land/amazon-ad-revenue-growth-drops-to-11-after-prime-day-moves-to-june)
[^94]: [ppc.land](https://ppc.land/google-search-sales-gain-just-79m-on-q2-as-query-growth-hits-5-year-high)
[^95]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/default.aspx)
[^96]: [techpolicy.press](https://techpolicy.press/a-deep-dive-into-the-antitrust-remedies-that-spared-googles-ad-tech-business)
[^97]: [ppc.land](https://ppc.land/amazon-charged-advertisers-their-full-bid-79-of-the-time-ftc-says)
[^98]: [freepressjournal.in](https://freepressjournal.in/tech/openai-expands-chatgpt-ads-to-india-free-and-go-users-to-see-sponsored-content-from-50-brands)
[^99]: [relevantaudience.com](https://relevantaudience.com/ai/chatgpt-ads-41-markets-india-launch/)
[^100]: [ppc.land](https://ppc.land/openai-gains-32-chatgpt-ad-markets-in-5-days-as-india-goes-live)
[^101]: [pulse2.com](https://pulse2.com/braze-q2-revenue-rises-26-to-227-2-million-as-ai-adoption-accelerates/)
[^102]: [ppc.land](https://ppc.land/google-marketing-live-2026-every-announcement-that-actually-matters)
[^103]: [techcrunch.com](https://techcrunch.com/2026/06/23/indias-moengage-bets-marketings-future-on-millions-of-ai-agents/)
[^104]: [inc42.com](https://inc42.com/buzz/flipkart-drives-walmarts-ecommerce-advertising-growth-in-q1-fy27/)
[^105]: [exchange4media.com](https://exchange4media.com/announcements-news/adobe-completes-semrush-acquisition-154240.html)
[^106]: [socialsamosa.com](https://socialsamosa.com/report/digital-sixty-percent-indias-ad-market-pitch-madison-advertising-report-11125052)
[^107]: [routemobile.com](https://routemobile.com/?p=24920)
[^108]: [thecurrent.com](https://thecurrent.com/marketing/data-privacy-meta-users-option-less-personalized-ads-eu)
[^109]: [business-standard.com](https://business-standard.com/industry/news/nclat-directions-extend-privacy-guidelines-advertising-related-data-whatsapp-to-sc-126022300983_1.html)
[^110]: [ecorpit.com](https://ecorpit.com/google-search-antitrust-appeal-2027-seo-ads/)
[^111]: [socialsamosa.com](https://socialsamosa.com/experts-speak/dpdp-to-push-a-major-reset-for-ad-targeting-and-personalisation-10785467)
[^112]: [storyboard18.com](https://storyboard18.com/advertising/indias-ad-revenue-to-hit-22-7-billion-growth-to-reach-9-7-in-2026-wpp-media-85504.htm)
[^113]: [ana.net](https://ana.net/magazines/show/id/news-2026-06-17-wpp-global-ad-revenue-growth)
[^114]: [theweek.in](https://theweek.in/news/sci-tech/2026/02/22/supreme-court-to-hear-meta-whatsapp-privacy-policy-case-heres-what-it-is-about.html)
[^115]: [sec.gov](https://sec.gov/Archives/edgar/data/1671933/000167193326000014/ttd-20251231.htm)
[^116]: [sec.gov](https://sec.gov/Archives/edgar/data/0001835830/000183583026000045/confidentialfiscalq32026ea.htm)
[^117]: [finviz.com](https://finviz.com/news/405782/meta-reports-third-quarter-2026-results)
[^118]: [sec.gov](https://sec.gov/Archives/edgar/data/0001326801/000162828026066773/meta-20260930.htm)
[^119]: [s21.q4cdn.com](https://s21.q4cdn.com/399680738/files/content_files/META-Q3-2026-Prepared-Remarks.pdf)
[^120]: [jamessharp.co.uk](https://jamessharp.co.uk/market-news/alphabet-announces-third-quarter-2026-results/)
[^121]: [fortune.com](https://fortune.com/company-assets/1548/quartr/annual-report-10-k-b7912-2026-01-29-11-26-03.pdf)
[^122]: [ppc.land](https://ppc.land/meta-takes-9-89bn-teen-settlement-charge-as-ad-revenue-gains-26/)
[^123]: [basispointinsight.com](https://basispointinsight.com/Story/Home/the-business-holding-blinkit-s-margins-together-is-amazon-s-home-turf_22c36e2aa638.html)
[^124]: [eightx.co](https://eightx.co/blog/average-ecommerce-acos-amazon-by-vertical-2026)
[^125]: [marketplacepulse.com](https://marketplacepulse.com/articles/amazon-takes-a-50-cut-of-sellers-revenue)
[^126]: [sec.gov](https://sec.gov/Archives/edgar/data/0001579091/000119312526437014/d24470dex991.htm)
[^127]: [ppc.land](https://ppc.land/instacart-ad-revenue-gains-23-to-331m-in-quarter-before-doordash-deal/)
[^128]: [storyboard18.com](https://storyboard18.com/advertising/flipkarts-ad-income-jumps-27-in-rs-6317-crore-in-fy25-80906.htm)
[^129]: [ppc.land](https://ppc.land/walmart-ad-business-gains-38-as-walmart-connect-hits-43-in-q2/)
[^130]: [sec.gov](https://sec.gov/Archives/edgar/data/0001671933/000167193325000125/ttd-20250630.htm)
[^131]: [adexchanger.com](https://adexchanger.com/online-advertising/as-ctv-blooms-its-knives-out-for-the-trade-desks-take-rate)
[^132]: [ppc.land](https://ppc.land/trade-desk-faces-rivals-wrapping-guaranteed-deals-in-agentic-ai-at-1-fees/)
[^133]: [sec.gov](https://sec.gov/Archives/edgar/data/0001671933/000167193326000115/ttd-20261109x8kexx991.htm)
[^134]: [ppc.land](https://ppc.land/trade-desk-revenue-drops-0-5-its-first-decline-since-its-2016-ipo/)
[^135]: [finviz.com](https://finviz.com/news/415206/criteo-reports-third-quarter-2026-results)
[^136]: [sec.gov](https://sec.gov/Archives/edgar/data/0001840502/000114036126041880/ef20084035_ex99-1.htm)
[^137]: [sec.gov](https://sec.gov/Archives/edgar/data/0001835830/000183583026000046/kvyo-20260930.htm)
[^138]: [s25.q4cdn.com](https://s25.q4cdn.com/307167611/files/content_files/2026-07-31-Braze-Inc-Q2-27-Earnings-Release-FINAL.pdf)
[^139]: [inc42.com](https://inc42.com/features/the-economics-of-retention-how-moengage-built-a-defensible-moat-in-a-crowded-market/)
[^140]: [macrumors.com](https://macrumors.com/2026/05/22/google-search-monopoly-appeal/)
