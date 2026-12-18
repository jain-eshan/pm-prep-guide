---
id: i12-dev-tools-cloud-security-voices
title: "Dev tools, cloud and security: voices and operators"
section: industries
order: 13
minutes: 5
level: reference
status: researched-unchecked
as_of: 2026-11-11
summary: "The voices and operators research behind the Dev tools, cloud and security brief."
group: industries
industry: i12-dev-tools-cloud-security
prereqs: [i12-dev-tools-cloud-security]
related: [i12-dev-tools-cloud-security-primer, i12-dev-tools-cloud-security-companies, i12-dev-tools-cloud-security-questions]
tags: [industry-playbook, developer-tools-and-cloud]
---

# Dev tools, cloud and security: voices and operators

Part of the [Dev tools, cloud and security](#i12-dev-tools-cloud-security) brief.

::: banner
Researched Oct to Nov 2026 from public sources. Numbers move; open the linked source before you quote one in an interview.
Some numbers near the top of this page are marked Unconfirmed: no source has backed them yet.
:::

## Voices and operators {ref}

Eight people who run or build the products in this module, with what they said, where and when. Lenny's Podcast items carry timestamps. Web items were read on 10 Nov 2026. Quotes are exact and short; everything else is paraphrase.

1. **Boris Cherny, head of Claude Code at Anthropic. Lenny's Podcast, 19 Feb 2026, opening at 00:00:00.** He says the AI coding tool is now writing essentially all of his own code, and that he ships many pull requests a day with several agents running at once. Verbatim: "100% of my code is written by Claude Code." He also predicts the "software engineer" title fades into "builder". Use it to frame the adoption-versus-verification debate, and as the claim to test, since it comes from the tool's own maker.[^1]

2. **Ryan J. Salva, VP of Product at GitHub, who incubated Copilot. Lenny's Podcast, 4 Sep 2022, 00:26:09.** Copilot's team ran experiments on how long a suggestion can take before it breaks a developer's flow, and landed near 200 milliseconds as the sweet spot. The product lesson: latency and gray ghost-text UX were design decisions, not just model quality. He also says the idea came from GitHub Next, the unit that works on three-to-five-year bets, and that legal and trust work took more of his time than on any earlier product.[^2]

3. **Amjad Masad (Replit, 28:44 in the Nov 2024 episode) and Anton Osika (Lovable, 16:45 in the Mar 2025 episode). Lenny's Podcast.** Masad says Replit hides the cloud from users but runs on Google Cloud behind the scenes. Osika says Lovable apps deploy in one click onto Cloudflare, with the backend on Supabase. The point for a PM: vibe-coding tools are demand aggregators sitting on top of hyperscaler and edge clouds, so their growth feeds Google Cloud, Cloudflare and Supabase without those firms owning the user.[^3][^4]

4. **Satya Nadella, Microsoft CEO. FY27 Q1 earnings call, 28 Oct 2026 (transcript page).** He said agents now open more than a third of pull requests on GitHub, with agent-generated PRs up 6x in six months, and that Microsoft added 24 data centres across five continents in the quarter. CFO Amy Hood said Azure grew 48% and that demand still exceeds supply. Affects: Microsoft (Azure, GitHub, Copilot). The wording of the transcript page was not cross-checked against the Microsoft IR site, so treat exact phrasing as ` <span class="badge unconfirmed">Unconfirmed</span>` and use the numbers only with a second source.[^5]

5. **Thomas Kurian, Google Cloud CEO. CNBC interview, 23 Jul 2026 (reported by Stocktwits).** Kurian said Google would rent outside capacity for a few quarters to bring customers in and bridge them until its own capacity is ready, accepting a margin hit, and that existing customers spend about 50% above their commitments. The same report gives Google Cloud Q2 revenue of $24.8 billion, up 82%, and a 2026 capex guide of $195 to $205 billion. Affects: Google Cloud. Secondary source; confirm figures against the Alphabet release.[^6]

6. **Michael Truell, Cursor (Anysphere) CEO. Fortune Brainstorm AI, reported by TechCrunch, 9 Dec 2025.** He argued Cursor can stay ahead of the model labs by taking the best models from many providers and building its own models for specific tasks, and said pricing was shifting toward consumption because tasks now run for hours. Reported figures: $1 billion annualised revenue in Nov 2025 and a $29.3 billion valuation after a $2.3 billion round. Use it for the "model-provider dependence" and "pricing backlash" questions.[^7]

7. **Abhinav Asthana, Postman co-founder and CEO. Stack Overflow Podcast, 4 Dec 2025.** Postman began as his side project and became a business only when it sold team plans to companies. His AI view: APIs are what turn a model into an agent that acts, so Postman generates MCP servers for public APIs and is extending that to private ones. Verbatim: "Really through APIs is how AI meets the real world." The page also lists about 2,000 open feature requests handled by a feedback agent.[^8]

8. **The Ken reporting, 23 Feb 2026 (paywalled). Engineers at Amazon India, TCS and Cognizant on mandatory AI tools.** An Amazon India supervisor says developers complain that the in-house tool Kiro invents APIs and costs more verification time than it saves, and the piece notes 1,500 US Amazon engineers petitioned in February to use Claude Code instead. Its argument: enterprises can show licence counts and training completions easily, but productivity is hard to show, so adoption dashboards drive mandates. This is the Indian-IT counterpoint to item 1.[^9]

### Spare voices (read, not itemised above)
- Varun Mohan (Windsurf), Lenny, 20 Apr 2025, 01:05:09: sees 30 to 40 percent productivity gains and argues cheaper engineering raises the ROI of building more, citing a large bank with tens of thousands of engineers.[^10]
- Alexander Embiricos (OpenAI Codex), Lenny, 12 Jan 2026, 00:00:01: calls Codex a smart intern that "refuses to read Slack, doesn't check Datadog unless you ask it to."[^11]
- Matt Garman (AWS CEO), analyst Q&A at re:Invent, reported 3 Dec 2025: said the Trainium 3 response is much stronger than Trainium 2 and that AI changes jobs rather than replacing them.[^12]
- Om Malik analysis, 30 Apr 2026: the four big spenders guided to about $700 billion of 2026 capex, roughly double 2025, with free cash flow shrinking. His numbers; verify against company filings.[^13]
- Alok Bajpai (NTT Global Data Centers India), in Business Standard, 8 Oct 2025: hyperscaler orders were pending as buyers held off signing, in the story on Google's planned 1 GW, reported $10 billion Visakhapatnam cluster (reported, not confirmed at the time).[^14]


::: sources
Built on:
- ISB BTC Handbook 2026
Cited: 7 web sources, 6 podcast moments, 1 subscriber article (all in the footnotes)
Unconfirmed: 1 item in this module
As of: 11 Nov 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [Lenny's Podcast, Boris Cherny](https://www.youtube.com/watch?v=We7BZVKbCVw)
[^2]: [Lenny's Podcast, Ryan J. Salva](https://www.youtube.com/watch?v=awcd3P1DnX4)
[^3]: [Lenny's Podcast, Amjad Masad](https://www.youtube.com/watch?v=Bp_h674oIhw)
[^4]: [Lenny's Podcast, Anton Osika](https://www.youtube.com/watch?v=DZtGxNs9AVg)
[^5]: [webull.com](https://webull.com/news/15828153888932864)
[^6]: [stocktwits.com](https://stocktwits.com/news-articles/markets/equity/google-cloud-ceo-customers-spending-50-more-ai-demand-outstrips-capacity/cZZnuPsR7Ue)
[^7]: [techcrunch.com](https://techcrunch.com/?p=3074040)
[^8]: [stackoverflow.blog](https://stackoverflow.blog/2025/12/04/postman-s-journey-and-unlocking-the-power-of-apis)
[^9]: [the-ken.com](https://the-ken.com/story/engineers-gag-as-amazon-tcs-and-cognizant-ram-mandatory-ai-into-everyday-work) (subscriber article)
[^10]: [Lenny's Podcast, Varun Mohan](https://www.youtube.com/watch?v=5Z0RCxDZdrE)
[^11]: [Lenny's Podcast, Alexander Embiricos](https://www.youtube.com/watch?v=z1ISq9Ty4Cg)
[^12]: [constellationr.com](https://constellationr.com/insights/news/aws-ceo-garman-hardware-ambitions-trainium-demand-ai-and-jobs)
[^13]: [om.co](https://om.co/2026/04/30/what-i-learned-about-hyperscalers-ai-spend)
[^14]: [business-standard.com](https://business-standard.com/economy/news/google-10bn-data-centre-visakhapatnam-1gw-investment-125100800139_1.html)
