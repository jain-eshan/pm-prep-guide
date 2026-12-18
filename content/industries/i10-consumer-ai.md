---
id: i10-consumer-ai
title: "Consumer AI"
section: industries
order: 11
minutes: 15
level: playbook
status: spot-checked
as_of: 2026-11-09
summary: "How chatbots earn from subscriptions, ads and bundles, why compute decides the margin, who the players are, and the questions you're likely to get."
prereqs: [i00-playbook-system]
group: industries
industry: i10-consumer-ai
tags: [industry-playbook, ai-products]
---

# Consumer AI

About 6 in 100 ChatGPT weekly users paid in early 2026, and the free ones still cost money to serve. So whatever an AI company asks you to design, whether it's a study feature for students or an assistant that buys things for you, be ready to say who pays for it and what could go wrong when people trust it. This brief covers how the money moves, who the players are, what PMs here worry about, and the questions you're likely to get. It's about 15 minutes of reading, and the four longer pages linked at the end have the detail.

## The industry in one screen

- **The job:** sell an answer, a finished piece of work or a companion, through a chat box inside the phone, the browser and the messaging app. A newer job is acting for you, such as booking or buying. Two businesses often share one logo: a model lab (it trains and runs the AI model) and a consumer app that sells a habit by the month or by the ad.
- **The money:** subscriptions, ads, shopping, business sales and bundles come in. Compute (the chips and cloud power that run the model) is what goes out. ChatGPT reported more than 1.2 billion weekly users and ads in 89 countries in October 2026.[^1]
- **What's changing:** companies are fighting over the screen where you ask the question. Gemini, Google's assistant, passed 1 billion monthly users on 28 October 2026.[^2]
- **Companies to know:** ChatGPT (made by OpenAI), Gemini, Claude (made by Anthropic), Perplexity, Meta AI and Character.AI. See also the [Google ecosystem](#i07-google-ecosystem), [social and messaging](#i08-social-messaging-creator), [ad tech](#i15-adtech-martech), [edtech](#i26-edtech) and [payments and UPI](#i01-payments-upi) briefs.

In an interview I'd say early on that a free user costs money until an ad or a paid plan pays it back. Next I'd talk about defaults and telecom bundles (a phone plan that includes the app free), because they can decide who gets the next user. I'd also be careful with engagement as a goal. When it hurts people it becomes a legal and business risk, as Character.AI's October 2026 bankruptcy filing shows.[^3]

## How the money flows

Take ChatGPT Go, the low-priced paid plan, at Rs 399 a month on the Indian App Store.[^4] The splits below are calculated, assuming the price includes 18% GST, the store fee is charged on the pre-tax price, and payment costs nothing.[^5][^6]

```diagram
type: flow
title: Where a Rs 399 plan goes in a month
steps:
  - Customer pays Rs 399 | By UPI or card, inside the app store
  - GST comes out | Rs 60.86, leaving Rs 338.14
  - Store takes its cut | Rs 50.72 at 15%, or Rs 101.44 at Apple's first-year 30%
  - Lab receives | About Rs 287, or about Rs 237
  - Serving the answers | Near Rs 193 of the Rs 287 if Go matched OpenAI's company-wide margin, which is an assumption
  - What is left | About Rs 95 before staff and research
```

The last two steps use a 33% gross margin (revenue left after the cost of serving it). That's a third-party figure for all of OpenAI and not for Go, so the Rs 95 is only a rough idea.[^7]

| Revenue line | Who pays | Size, with date |
|---|---|---|
| Subscriptions | Users | ChatGPT has over 50 million subscribers, Plus is US$20 a month, Go is Rs 399[^7][^4] |
| Ads | Advertisers | ChatGPT ads passed US$1 billion a year at the current pace, August 2026[^8] |
| Shopping | Merchants and shoppers | 400 million customers used Amazon's AI shopping assistant in 12 months, to October 2026[^9] |
| Business and API sales (developers pay to use the model in their own products) | Businesses | Over 40% of OpenAI revenue, March 2026[^10] |
| Bundles | A telecom firm or the AI company; the user sees "free" | Jio gave 18 months of Google AI Pro, Airtel 12 months of Perplexity Pro[^11] |
| Devices | Phone maker pays the AI company | Apple is reported to pay Google about US$1 billion a year, terms undisclosed, January 2026[^12] |

Not many people pay. Those 6 in 100 are worked out from over 50 million subscribers and over 900 million weekly users.[^10] That's why ads reached Free and Go users in India from August 2026.[^13]

**A free user is a cost, and an ad or a paid plan is what offsets it.** The cost of each question falls as models get cheaper, but longer answers and agents (AI that carries out a task in steps) push it back up.[^14]

## The players

| Company | Model | Scale, with date | Edge | Weak spot |
|---|---|---|---|---|
| [ChatGPT](#i10-consumer-ai-companies~chatgpt-and-openai) (OpenAI) | Free, paid tiers, ads, business sales | 1.2 billion weekly users, September 2026[^15] | Brand and habit | Operating loss of US$12.3 billion in April to June 2026, per an unaudited press report[^16] |
| [Gemini](#i10-consumer-ai-companies~gemini) (Google) | Free, paid plans, bundled with Android and Workspace | Over 1 billion monthly app users, October 2026[^17] | Android, Chrome, Search and Siri as free doors | Does not say how many pay |
| [Claude](#i10-consumer-ai-companies~claude) (Anthropic) | Paid plans and, mostly, business usage fees | US$16.3 billion revenue, January to June 2026, all lines[^18] | Reputation for coding and writing | Consumer user count not published; no UPI[^19] |
| [Perplexity](#i10-consumer-ai-companies~perplexity) | Answer engine with cited sources, plus paid agents | Above US$750 million a year at the current pace, August 2026, a press report[^20] | Fast answers with citations | Owns no model or default placement |
| [Meta AI](#i10-consumer-ai-companies~meta-ai) (Meta) | Free inside WhatsApp, Instagram and Facebook, plus paid Muse agent | 3.64 billion daily users across Meta apps, September 2026[^21] | Already on the phone | Chats feed ads, a trust risk[^22] |
| [Character.AI](#i10-consumer-ai-companies~character-ai) | Companion chat with ads and subscription | Filed for Chapter 11 (US court protection from creditors), 12 October 2026[^23] | Loyal character fans | Teen-safety suits and compute cost |
| [Sarvam](#i10-consumer-ai-companies~short-cards) | Indian model lab with the Indus chat app | Indus beta launched February 2026; no user count[^24] | Indian languages and voice | Small funding against US labs |

Full breakdowns: [ChatGPT and OpenAI](#i10-consumer-ai-companies~chatgpt-and-openai), [Gemini](#i10-consumer-ai-companies~gemini), [Claude](#i10-consumer-ai-companies~claude), [Perplexity](#i10-consumer-ai-companies~perplexity), [Meta AI](#i10-consumer-ai-companies~meta-ai) and [Character.AI](#i10-consumer-ai-companies~character-ai). [Short cards](#i10-consumer-ai-companies~short-cards) for 9 more.

Be careful when you compare these numbers. Meta's 3.64 billion counts people using any Meta app, not Meta AI users, and Gemini counts by the month while ChatGPT counts by the week.

## What PMs here worry about

- **Teen and mental-health harm.** Raine v. OpenAI, a suit over a teenager's death filed in August 2025, is ongoing.[^25] Character.AI ended open-ended chat for under-18s in late 2025.[^26]
- **Ads against answer trust.** About 26% of US ChatGPT chats carried an ad in June 2026, with about 0.5% of ads clicked.[^27] OpenAI keeps ads below answers and away from mental health and politics.[^28]
- **Cost per user.** OpenAI's cost of running its models was US$8.4 billion in 2025 and was projected at US$14.1 billion for 2026.[^7]
- **Churn when the free offer ends.** Perplexity's India monthly users went from a peak near 22 million in October 2025, after the Airtel deal, to nearly 14 million in July 2026.[^29]
- **Model changes.** When GPT-5 replaced older models in August 2025, users forced GPT-4o back within days.[^30] People get attached to a model, so plan for that when you retire one.
- **Rules.** India requires labels on realistic AI-made media and faster takedowns from 20 February 2026.[^31] The main duties under its data protection rules (DPDP, the Digital Personal Data Protection Rules) start on 13 May 2027.[^32]

## Metrics that matter

The north star, the one number that shows users getting value, is **weekly users who complete a task they would otherwise do elsewhere**. I'd read paid conversion (the share of users who pay) and revenue per user beside it.

```diagram
type: tree
title: Driver tree for a consumer assistant
tree: |
  Revenue per quarter
    Subscriptions
      Weekly active users
        New users (search, defaults, bundles, referrals)
        Retained users (day-7 and day-30 return, memory, habit)
      Paid conversion
      Churn and plan mix
    Ads
      Ad-eligible sessions (adult, logged in, wants to buy something)
      Ad load and click rate
      Price per click and number of advertisers
    Guardrails
      Cost to serve per active user
      Safety flags per million sessions
      Answer quality (ratings, thumbs-down, refusals)
      Ad complaints and opt-outs
```

If weekly users rise but revenue stays flat, use the tree to check whether the new users are on free bundles, then paid conversion, then whether their sessions can carry ads. The guardrails (numbers that must not get worse) are cost to serve, safety flags, answer quality and ad complaints.

## Questions you will get

The first six were reported by candidates. The two marked Aced come from a public question bank, which gives you the question and nothing else. One is reworded from a practice drill, and I've added the last for practice. The [questions page](#i10-consumer-ai-questions) has more, with sources and a way into each.

1. **"Design ChatGPT to raise engagement among students."** Reported in an interview write-up; the company is not clear.[^33] Pick one student and one study job. I'd measure whether a learning habit forms, because minutes spent won't tell you that.
2. **"How would you decide whether to build an AI chatbot to resolve customer queries?"** Reported at Airtel, product manager, round 1.[^34] Sort the complaints by type first. For some of them it's better to fix the cause than to answer faster.
3. **"What is the biggest threat to ads now with AI in the scene?"** Reported at Media.net, product manager, round 1.[^35] Map advertiser, platform, publisher and user, then pick one threat and defend it.
4. **"Improve your favourite desktop app using agentic AI."** Reported at Darwinbox, product manager, round 1.[^36] Find a job with several steps that people repeat, and compare an agent with a simple rule. The rule may be enough.
5. **"Microsoft has data on users' likes, contacts and daily schedules. Design a product with AI."** Reported at Microsoft, program manager, round 3.[^37] I'd choose one daily job where the use of data is clear and the user has agreed to it.
6. **"Design Alexa for housewives, and push for a moonshot idea."** Reported at BrowserStack, APM (associate product manager), round 2.[^38] Design for a person and a moment, then offer ideas from safe to bold.
7. **"Users say Gemini is confident but wrong. How do you fix it?"** [Aced: Google DeepMind, Google](https://www.aced.io/questions/5994/fix-gemini-confidence). Split errors by query type, then check grounding (answers tied to real sources) and how the product shows doubt.
8. **"Design safeguards for an AI that can act for a user, such as buying or booking."** [Aced: OpenAI](https://www.aced.io/questions/6259/design-safeguards-ai-user-actions). Rank actions by how hard they are to undo, and ask for more approval as you go up the list.
9. **"An AI assistant's suggestion-acceptance rate keeps rising. Is that value or flattery?"** Reworded from an enterprise practice drill.[^39] Look at acceptance next to later reversals and outcomes the user can't fake.
10. **"Paid Perplexity users who came through a telecom free offer are not renewing."** Some of them never chose to pay, and others tried it and left. Separate the two, because only the second group is telling you about the product.

## Go deeper

- [Industry primer](#i10-consumer-ai-primer): the money flow, value chain, market shares, rules, India against global and four model per-user P&Ls (profit and loss accounts).
- [Companies](#i10-consumer-ai-companies): a players table, full breakdowns of ChatGPT, Gemini, Claude, Perplexity, Meta AI and Character.AI, and short cards on others.
- [Questions and drills](#i10-consumer-ai-questions): the full question bank, a way into each, and case write-ups from the handbook.
- [Voices and operators](#i10-consumer-ai-voices): what product leaders and analysts have said in public, with links.

::: sources
Built on:
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- IIMA ProdMan PrepBook 2025-26
- ISB BTC Handbook 2026
Cited: 32 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 9 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [openai.com](https://openai.com/index/chatgpt-ads-expands-26-new-countries/)
[^2]: [ppc.land](https://ppc.land/gemini-app-gains-350m-users-in-a-year-to-pass-1bn-alphabet-says/)
[^3]: [cases.stretto.com](https://cases.stretto.com/public/x936/14939/PLEADINGS/1493910132680000000119.pdf)
[^4]: [kingy.ai](https://kingy.ai/blog/chatgpt-claude-gemini-prices-india/)
[^5]: [india-briefing.com](https://india-briefing.com/news/tax-digital-services-oidar-in-india-gst-applicability-and-compliance-22465.html)
[^6]: [revenuecat.com](https://revenuecat.com/blog/engineering/app-store-fees)
[^7]: [sacra.com](https://sacra.com/c/openai/)
[^8]: [siliconangle.com](https://siliconangle.com/2026/08/31/openai-says-its-ad-business-has-already-hit-1b-in-annualized-revenue/)
[^9]: [modernretail.co](https://modernretail.co/technology/amazon-says-more-than-400m-customers-have-used-alexa-for-shopping-in-the-last-12-months/)
[^10]: [openai.com](https://openai.com/index/accelerating-the-next-phase-ai/)
[^11]: [dqindia.com](https://dqindia.com/data-and-ai/free-ai-tools-in-india-are-gemini-chatgpt-perplexity-really-free-in-2026-10965188)
[^12]: [implicator.ai](https://implicator.ai/apple-called-googles-ai-nonsense-then-apple-bought-it/)
[^13]: [businesstoday.in](https://businesstoday.in/technology/artificial-intelligence/story/chatgpt-ads-arrive-in-india-as-openai-targets-free-go-users-in-major-revenue-push-ahead-of-ipo-551655-2026-08-27)
[^14]: [epoch.ai](https://epoch.ai/publications/the-plunging-price-of-thought)
[^15]: [openai.com](https://openai.com/index/devday-2026-recap)
[^16]: [investing.com](https://investing.com/news/stock-market-news/openais-q2-revenue-growth-lagged-anthropic-as-losses-deepened-wsj-reports-4866258)
[^17]: [datastudios.org](https://datastudios.org/post/alphabet-q3-2026-results-google-cloud-doubles-30-7-billion-capex-51-billion)
[^18]: [tomtunguz.com](https://tomtunguz.com/anthropics-s1-grew-eleven-fold)
[^19]: [gadgetsnow.indiatimes.com](https://gadgetsnow.indiatimes.com/tech-news/anthropic-rolls-out-claude-pricing-in-india-pro-plan-starts-at-rs-2000-per-month/articleshow/132389770.cms)
[^20]: [fastcompany.com](https://fastcompany.com/91600914/maybe-we-were-wrong-about-perplexity)
[^21]: [investor.atmeta.com](https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Third-Quarter-2026-Results/)
[^22]: [about.fb.com](https://about.fb.com/news/2025/10/improving-your-recommendations-apps-ai-meta/)
[^23]: [bondoro.com](https://bondoro.com/character-ai/)
[^24]: [techcrunch.com](https://techcrunch.com/2026/02/20/indias-sarvam-launches-indus-ai-chat-app-as-competition-heats-up/)
[^25]: [en.wikipedia.org](https://en.wikipedia.org/wiki/Raine_v._OpenAI)
[^26]: [blog.character.ai](https://blog.character.ai/u18-chat-announcement/)
[^27]: [thenextweb.com](https://thenextweb.com/news/similarweb-2026-generative-ai-landscape-ai-search-fragmentation)
[^28]: [entrepreneur.economictimes.indiatimes.com](https://entrepreneur.economictimes.indiatimes.com/news/openai-launches-chatgpt-ads-in-india-with-over-50-brands-set-to-go-live/133556102)
[^29]: [sacra.com](https://sacra.com/c/perplexity/)
[^30]: [arstechnica.com](https://arstechnica.com/information-technology/2025/08/openai-brings-back-gpt-4o-after-user-revolt/)
[^31]: [hlc.com](https://hlc.com/en/publications/india-introduces-mandatory-labelling-for-ai-and-3hour-takedown-for-illegal-content)
[^32]: [azbpartners.com](https://azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/)
[^33]: FMS ProdSoc Product Casebook 2025-26, p.163
[^34]: ISB BTC Handbook 2026, p.124
[^35]: ISB BTC Handbook 2026, p.87
[^36]: ISB BTC Handbook 2026, p.75
[^37]: ISB BTC Handbook 2026, p.168
[^38]: ISB BTC Handbook 2026, p.129
[^39]: ISB BTC Handbook 2026, p.182
