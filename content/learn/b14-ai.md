---
id: b14-ai
title: AI product management
section: learn
order: 16
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: Design or improve a product with AI by choosing the simplest technique that works, deciding how often it may be wrong, measuring that, and making a wrong answer cheap.
prereqs: [a2-toolkit, b13-tech]
group: question-types
question_type: ai
related: [b13-tech, b6-metrics, b8-rca, t2-lab-llm-rag, t3-lab-evals, t4-lab-agents, t5-lab-models, r6-technical-and-ai-fundamentals]
tags: [ai, llm, rag, fine-tuning, agents, evals, hallucination, guardrails, human-in-the-loop, ai-metrics, healthcare, vernacular]
---

# AI product management

Expect a question like "design an AI feature for X" or "improve X with AI", and expect the follow-up to be "what happens when it's wrong?" A chatbot with no answer to that won't get you far. This page shows you how to pick the technique, when to say no to AI, how to set a bar for "good enough", and what to say when the interviewer breaks your design. It takes about 20 minutes to read.

::: try
**Test yourself first.** A teleconsult company serving towns like Bareilly, Nashik and Guntur wants a voice assistant in Hindi and regional languages. A patient says her father has had chest pain since morning. Take 60 seconds. Write the one thing the assistant should do, one thing it must never do, one metric for day one and what happens when it is unsure.

The worked answer below uses this scenario.
:::

## What the interviewer is testing

Building with AI means making product decisions about something that won't behave the same way every time. As Kevin Weil of OpenAI puts it, "If your database works once, it works every time. And that's not true in this world."[^1] A model will be wrong some of the time, so your job moves from saying what it does to deciding how wrong is acceptable, measuring that, and making a mistake cheap. I think the best sign that you understand this is using the simplest technique that works, and saying "no AI here" when a rule or a person does better.[^2][^3]

What gets scored:
- **Problem first.** You start from a user, and say why AI does better than a simpler fix.
- **Plain terms.** You can use AI vocabulary correctly and explain it.
- **What can go wrong.** You bring up false answers, delay, cost, privacy and attacks before anyone asks.
- **A bar.** You define success beyond daily active users and satisfaction scores.
- **A fallback.** You design who takes over when the model fails.

[Exponent's PM course](https://www.aced.io/courses/pm) reports that AI questions often arrive inside product sense, execution and behavioural rounds.

## The approach

There are seven moves. If the prompt is "improve X with AI", add one in front, which is to find the real friction in the current product.

### 1. Start with the user and the job

Ask who is struggling, and with what. One interview report in an FMS casebook advises dropping AI jargon in a ChatGPT case, so I'd only use a term when you can give the reasoning behind it.[^4]

### 2. Say why AI beats the simple fix

A rule, a lookup or a better screen may solve it. I'd skip a large language model (LLM, a model trained on huge amounts of text to predict the next piece of it) in these cases: a rule is enough, a wrong answer is costly and cannot be checked (a drug dose, legal advice), users need identical and explainable answers, you have no examples or feedback, or the law forbids it. India's 2020 telemedicine guidelines do not permit AI or machine learning platforms to consult or prescribe, though they may assist a registered doctor.[^5]

::: say
"Could a rule or a better screen solve this? I want AI only where it adds something."
:::

### 3. Scope narrowly and name the "never"

Give the model one job and write down what it must not do. A narrow job is one you can test.

::: say
"It takes in the history and routes the patient. It never diagnoses."
:::

### 4. Climb the ladder only when the test says so

| Tool | Fixes | Costs you | Health example |
|---|---|---|---|
| **Prompting** (instructions and examples) | Ignored format, tone or rules | Little, and quick to change | Turn a rambling voice note into an intake form |
| **RAG** (retrieval-augmented generation: fetch approved documents and answer from them) | Missing or fresh facts | A search system | "Is the clinic open on Sunday?" |
| **Fine-tuning** (train further on your examples) | Style, format or cost on a narrow job | Labelled data and retraining | Map Bhojpuri-flavoured Hindi symptoms to your codes |
| **Agent** (plans, calls other software, repeats) | Multi-step tasks | Delay, cost, more that can break | Check slots, book, remind |

IIMA ProdMan PrepBook 2025-26, p.102-103; IIMA ProdMan PrepBook 2025-26, p.108-109; IIMA ProdMan PrepBook 2025-26, p.113-115; XLRI Prometheus PM Casebook 2025, p.14-15

```diagram
type: flow
title: Which technique first? A decision flow
steps:
  - Is AI needed at all? | If a rule, a lookup or a human does it cheaper and safely, stop here
  - Try a plain prompt | Clear instructions and 3 to 5 examples, randomness (called temperature) set low. Test on real cases with known good answers
  - Fails on missing facts? | Fetch approved documents and answer only from them
  - Fails on style, format or cost? | Consider training further on your examples, or a smaller model
  - Needs several steps or tools? | Let it act in steps, with narrow permissions and a confirm step
  - Add checks and a human fallback | Run it silently beside people first, then widen what it may do
```

People mix up RAG and fine-tuning a lot. RAG changes what the model knows, and fine-tuning changes how it behaves, so trying to teach facts by fine-tuning is a common mistake. RAG is something you build around the model: retrieve, then generate from what was retrieved.[^6][^7]

Models read in tokens, chunks of a word or less. You pay per token and delay grows with them, and Indic scripts usually need more tokens than English for the same meaning. The context window is how much text the model sees in one call, and anything outside it is forgotten.[^8] Use the smallest model that passes your tests.[^9] A course on software product management at ISB puts the order as: start with a general model, ground it in your data, fine-tune only if you have the people and data, never train your own.[^10] Buy before you build, and keep the model easy to swap.[^11][^12]

::: say
"A plain prompt and a test set first. Retrieval only if it fails on facts."
:::

### 5. Design for being wrong

A **hallucination** is a fluent answer that is false or unsupported. It happens because the model picks a likely continuation and does not check facts.[^13][^14] In a voice product, errors also come in when retrieval fetches the wrong document or speech-to-text mishears.

- **Ground it.** Answer only from supplied sources, show the source, allow "I don't know", narrow the scope and check with ordinary code. You'll get fewer errors this way, but you won't get to zero.[^15][^3]
- **Put a human in the loop.** You can choose **suggest** (AI drafts, a person decides), **approve** (AI acts after a yes) or **auto with audit** (AI acts and people sample the logs, only when mistakes are cheap). Let AI act alone when the task is open-ended, errors are cheap and feedback is clear. In finance or health it advises and does not decide.[^3]
- **Limit what it can touch.** A determined attacker can get past guardrails, the filters and refusal rules around a model. Sander Schulhoff, who runs contests in attacking AI, puts it as "you can patch a bug, but you can't patch a brain."[^16] His defence is plain engineering, where you give the AI only the data and permissions its task needs.[^17][^18]
- **Protect the data.** Collect the minimum, take consent in the user's language and do not train on conversations without permission. India's data protection rules were notified on 14 November 2025 with an 18-month phased timeline.[^19]

An **agent** works towards a goal in a loop, where a plain workflow follows fixed rules.[^20] Its errors add up: at 95% per step, ten steps succeed about 60% of the time. It can also chase a badly stated goal ("maximise sales" becomes endless discounts), take an irreversible action, be hijacked by instructions hidden in text it reads (prompt injection), run up cost, or report success without doing the job.[^3][^21] So give it narrow permissions, a confirm step before anything irreversible, step and spending caps, a log and an off switch.

::: say
"It will be wrong sometimes, so here is who catches it and what it cannot touch."
:::

### 6. Define good enough, and its cost

An **eval** is a test set for your AI feature, and Weil compares it to an exam for the model.[^22] Start with a **golden set** of 100 to 300 real inputs with expert-written ideal answers or pass-and-fail rules, including dialects and hostile inputs. Add each new failure as a case, never edit old ones, and compare two versions on the same set. Run it offline before shipping and after every change, then watch real users online (what they accept, edit or escalate).

Hamel Husain and Shreya Shankar teach reading a few dozen real conversations, grouping what went wrong and fixing the commonest first.[^23] They warn against starting with ready-made scores such as "hallucination" or "toxicity", because those may have little to do with what goes wrong for your users.[^37] You don't need a committee for this. One person with domain knowledge can do it, often the product manager.[^24] If you use a model to grade outputs, give each failure type its own yes or no judge and check it against human labels first.[^25][^26][^27] Do error analysis before you run A/B tests (two versions compared on live users).[^28] I like how the course at ISB puts it: "If you cannot write the eval, you have not specified the requirement."[^10]

The pass rate decides how much the product is allowed to do: not ship, suggest, draft or act by itself. Weil's point is that 60%, 95% and 99.5% right call for different products.[^1] Split the set by group too, since a 90 percent average can hide 70 percent for one language. (From Exponent's course.)

| Metric | What it tells you | How it misleads |
|---|---|---|
| Task success rate | Did the case get what it needed | Needs a clear definition |
| Acceptance rate | Share of suggestions kept | Rubber-stamping inflates it |
| Edit distance | How much users change the draft | Few edits may mean little reading |
| Escalation rate | Share handed to a person | Low can mean it's doing too much by itself, high can make it too expensive to run |
| Unsafe-answer rate | From an audited sample | Small samples, so report counts |
| Latency (delay), typical and p95 | p95 is the time 95 of 100 requests beat | Averages hide the slow tail |
| Cost per resolved task | All costs, human review included, divided by cases resolved | Dividing by attempts hides failures |

IIMB Sigma PM Casebook 2025-26, p.69; IIMA ProdMan PrepBook 2025-26, p.71

Quality, delay and cost pull against each other. In a voice bot, the delays from listening, writing and speaking add up.[^29]

::: say
"The bar is this pass rate on the test set, checked for each language, at this cost per resolved case."
:::

### 7. Stage the rollout

Start in **shadow** (the AI runs silently while people do the work), then assist, then give it freedom for low-risk steps. Say what would make you pause it. The ISB course warns that an AI product becomes stable only after months of strangers asking it things nobody foresaw.[^10]

::: say
"I widen what it can do only when the audited error rate stays under the bar for four weeks."
:::

## Worked answer

The prompt picks up from the one you tried and uses the cost-of-being-wrong test from step 5.[^3]

::: example title="Worked answer: A voice health assistant for Tier 2 and 3 India"
**Interviewer:** You are the PM at a primary-care company running clinics and teleconsults in Bareilly, Nashik and Guntur. Design an AI assistant for patients.

**User and job.** "I'll assume callers who speak Hindi or a regional language mixed with English, on basic phones and weak networks. A woman looking after parents and children doesn't know whether something needs a doctor today, or which one. The front desk drowns in repeat calls and doctors ask the same history again."

**Why AI.** "A phone menu can book a slot, and should. It can't turn a rambling spoken complaint into a history a doctor can read. That's the part I'd give to a model."

**Scope.** "Voice intake and routing to the right person. It asks follow-ups, writes a summary, suggests a level of care for a clinician to confirm and handles slots. It never names a disease, a cause or a drug."

::: why
Keeping the job narrow keeps you on the right side of the 2020 telemedicine guidelines, with a registered doctor in charge.[^5]
:::

**Ladder.** "Speech-to-text and text-to-speech tested on phone-quality audio, a prompted model for the intake, retrieval over clinic-approved material such as hours and preparation leaflets, and no fine-tuning unless the test set shows a gap. Booking is a small agent that must get a yes: 'Kal shaam 5 baje, Dr. Verma, sahi hai?'"

**Being wrong.** "Clinicians write a fixed list of red flags, such as chest pain, breathlessness and heavy bleeding in pregnancy. It runs beside the model. If it fires, a nurse or doctor takes the call at once and the caller is told to call emergency services. The list overrides the model. A clinician reviews every summary before it affects care, so summaries are suggest, booking is approve and the model decides nothing medical on its own. Consent is taken in the caller's language, and we store only what the doctor needs."

**The interviewer pushes.** "Your red-flag list depends on your speech-to-text. It hears 'seene', chest, as 'sone', sleep. The list never fires and the model says it is probably gas. What now?"

**The correction.** "That hole is real, because I put the list after a step I had not checked. Also, 'gas' already breaks my 'never', which was only an instruction, and a model can ignore one. Three changes. The assistant reads back what it heard before doing anything else: 'Aapne kaha seene mein dard hai, sahi?' If the speech system is unsure or the caller says no, the call goes to a nurse. And code checks every reply before it is spoken: only questions and sentences that clinicians approved get through, so no cause reaches the caller. Anything else becomes 'I will connect you to a nurse'."

::: why
The candidate concedes, finds where the error came in and changes the order of the design. The read-back covers an error the language model did not make. The code check enforces what the instruction could only ask for.
:::

**Success and cost.** "The headline is the share of patients reaching the right level of care in the target time, checked by clinician audit. On day one I watch missed red flags, where any miss is reviewed. I tune towards sending too many to a nurse, because a missed emergency is far worse, and measure missed escalations on a test set of a few hundred clinician-written cases in each language, with noisy audio. I also watch transcription errors, doctors' edits and p95 response time. On assumed numbers, 100 sessions at Rs 6 of AI cost each are Rs 600, and 30 escalations at Rs 40 add Rs 1,200. A clinician reviews every summary; I'll assume Rs 10 of their time each, Rs 1,000 more. If 80 patients end up in the right care with no repeat call in a week, Rs 2,800 over 80 is Rs 35 per resolved case. All-human, at Rs 40 a session and 85 resolved, is about Rs 47."

**Follow-up.** "Too many escalations will blow up that cost." "I'd relax it only for low-risk cases as audits allow."

**Rollout.** "Shadow first, then assist in one clinic, each step after four clean weeks of audit. Cheaper is not enough: it spreads, and books on its own, only once it resolves 85 in 100 like the all-human desk. A missed red flag in the audit, or one language below the bar, pauses that language."
:::

## Weak vs strong

| Weak | Strong |
|---|---|
| "I would add a chatbot" | Starts with the user and says why AI does better than a simpler fix |
| Ignores false answers | Shows where errors enter and adds layers against them |
| Measures daily users and satisfaction | Task success, edits, escalations, cost per resolved task |
| Full freedom on day one | Shadow, assist, then limited freedom with a pause rule |
| Never says "no AI here" | Names where a rule or a person is better |

## Mistakes to avoid

::: trap
**Starting from the tool.** "Just add a chatbot" skips what the user is trying to do. **Fix:** open with the user's problem and the simpler options you rejected.
:::

::: trap
**Promising no false answers.** The interviewer will test that claim. **Fix:** say the rate is never zero, and make a wrong answer cheap with scope, sources, rules and review.
:::

::: trap
**Fine-tuning to teach facts.** Fine-tuning changes behaviour more than knowledge. **Fix:** retrieve the facts and keep them current.
:::

::: trap
**One accuracy number.** A single average can hide a group the product fails. **Fix:** read real cases, split the test set by language and group, and check any model judge against people.[^25]
:::

::: trap
**Treating a guardrail as a lock.** A filter that is itself a model can be tricked. **Fix:** limit what the AI can see and do.[^16]
:::

## When the question changes

- **"Improve X with AI."** Find the friction, then ask which part AI removes. One casebook answer on Instagram has a clean user, pain and feature flow but nothing on errors, evals or cost, so I'd add those.[^30]
- **Classic machine learning (recommendations, fraud, arrival times).** You need labelled data (examples already marked right or wrong), a choice between false alarms and missed cases, and a watch on drift (accuracy slipping as behaviour changes). Ask what happens when it's wrong.[^31][^2]
- **Indian languages.** Test speech options such as Bhashini and Sarvam on your own recordings. One vendor write-up says voice models get worse with dialects, mixed languages and phone audio, and are ready for pilots more than broad launches.[^32]
- **Accessibility and children.** Say where accuracy could let these users down, and keep human review.[^33][^34][^35]
- **Fairness.** Say who could be worse served: a language, age, region or device. Filter clicks before reusing them as training data, so the majority's habits do not take over. Tell users when AI drives a serious decision and give them a person to challenge it. (Partly from Exponent's course.)[^36]
- **Health in smaller towns (Tier 2 and 3).** Design for voice first, low bandwidth and shared phones. People there trust the local doctor deeply, so the AI should support the doctor and not replace them.[^5][^19]

## Practise

**Time box.** Take six to eight minutes for a full answer, and end with a choice and a condition that would reverse it.

**Score yourself.** Score each row from 1 to 5. If a row is at 2, practise that next.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Problem first | "Add a chatbot." | "A rule fixes half of this, and I'd use AI for the rest." |
| Technique | "Use GPT." | "Prompt first, retrieval if facts are missing, an agent only with checks." |
| Bar and cost | "High accuracy." | "This pass rate on a sliced test set, at this cost per resolved case." |
| Safety | "Add guardrails." | "No diagnosis, a list that overrides the model, a named person to take over." |

**Prompts, easy to hard.**
1. **Design an Instagram feature that uses AI, with failure handling, evals and cost.** Trains finishing the answer. (IIMB Sigma PM Casebook 2025-26, p.69-70)
2. **Microsoft wants a product that uses AI to help remote workers be productive. Design it.** Trains problem first. (IIMB Sigma PM Casebook 2025-26, p.17)
3. **Design an AI emergency tool for a pet-owner app, and say what it must never claim.** Trains scope. (IIMB Sigma PM Casebook 2025-26, p.23)
4. **Should a refund bot be an agent?** Trains the test for letting AI act. (IIMA ProdMan PrepBook 2025-26, p.115)
5. **Improve Ola for visually impaired users with image recognition.** Trains accuracy risk and fallback. (IIMB Sigma PM Casebook 2025-26, p.89)
6. **Should Airtel build an AI chatbot to resolve customer queries?** Trains build or not. (ISB BTC Handbook 2024, p.36-37)
7. **Design a computer for deaf people.** Trains AI captions and their errors. (Google PM Strategy Q&A Series, Ashish Gayakwar, q.2)
8. **You own an internal AI platform that other teams build agents on. What is your strategy, and your one metric?** Trains platform thinking. ([Aced question](https://www.aced.io/questions/6611/internal-ai-platform-strategy-metrics))
9. **Your assistant scores 92 percent overall and 71 percent on one language. Do you launch, and what do you fix?** Trains slicing. (this guide)

## Check yourself

::: recall
Q: What do prompting, RAG and fine-tuning each fix?
A: Format and rules; missing or fresh facts; behaviour or cost on a narrow job.
Q: Why do language models state false things, and where else can errors enter a voice product?
A: They predict likely text. In a voice product, errors also come from mishearing and wrong retrieval.
Q: Why test both offline and online?
A: Offline is quick but knows only the cases you imagined. Online is realistic but slower and riskier.
Q: A team trusts a model judge that scores 1 to 5. What is wrong?
A: The scale is vague, one judge covers many failures and nobody has checked it against human labels.
Q: How often does an agent that is 95% reliable per step finish 10 steps?
A: About 60%, so add checks, confirm steps, shorter chains and a human fallback.
Q: The interviewer says your assistant missed chest pain. What do you do?
A: Concede, find where the error came in, then change the design: read-back, a code check on what it can say, escalation and a test case.
:::

## Go deeper

- IIMA ProdMan PrepBook 2025-26, p.98-103: language models, model types and prompting.
- IIMA ProdMan PrepBook 2025-26, p.113-116: agents and when to use them.
- [Lenny's Podcast, Kevin Weil](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1096s), from 00:18:16: how the accuracy level changes the product.
- Labs: [retrieval](#t2-lab-llm-rag), [evals](#t3-lab-evals), [models](#t5-lab-models).
- [AI feature checklist](#r3-strategy-growth-and-pricing-frameworks~ai-feature-checklist) and [AI product metrics](#r4-metrics-and-formulas~ai-product-metrics): this page as cards.

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- FMS ProdSoc Product Casebook 2025-26
- IIMB Sigma PM Casebook 2025-26
- Google PM Strategy Q&A Series, Ashish Gayakwar
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 3 web sources, 16 podcast moments, 1 subscriber article (all in the footnotes)
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: [Lenny's Podcast, Kevin Weil, 00:18:16](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1096s)
[^2]: IIMA ProdMan PrepBook 2025-26, p.71
[^3]: IIMA ProdMan PrepBook 2025-26, p.115
[^4]: FMS ProdSoc Product Casebook 2025-26, p.164
[^5]: [ibanet.org](https://ibanet.org/article/15234243-b534-45f6-b303-4919cfe9a2dc)
[^6]: IIMA ProdMan PrepBook 2025-26, p.108
[^7]: [Lenny's Podcast, Chip Huyen, 00:32:04](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=1924s)
[^8]: IIMA ProdMan PrepBook 2025-26, p.99
[^9]: IIMA ProdMan PrepBook 2025-26, p.100-101
[^10]: ISB Software Product Management course, session 10
[^11]: [Lenny's Podcast, Kevin Weil, 01:15:41](https://www.youtube.com/watch?v=scsW6_2SPC4&t=4541s)
[^12]: [Lenny's Podcast, Mike Krieger, 00:53:29](https://www.youtube.com/watch?v=DKrBGOFs0GY&t=3209s)
[^13]: IIMA ProdMan PrepBook 2025-26, p.98
[^14]: IIMA ProdMan PrepBook 2025-26, p.109
[^15]: XLRI Prometheus PM Casebook 2025, p.14
[^16]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:40:49](https://www.youtube.com/watch?v=J9982NLmTXg&t=2449s)
[^17]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:00:00](https://www.youtube.com/watch?v=J9982NLmTXg&t=0s)
[^18]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:48:49](https://www.youtube.com/watch?v=J9982NLmTXg&t=2929s)
[^19]: [pib.gov.in](https://pib.gov.in/PressReleasePage.aspx?PRID=2190014)
[^20]: IIMA ProdMan PrepBook 2025-26, p.113-114
[^21]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:18:27](https://www.youtube.com/watch?v=J9982NLmTXg&t=1107s)
[^22]: [Lenny's Podcast, Kevin Weil, 00:19:23](https://www.youtube.com/watch?v=scsW6_2SPC4&t=1163s)
[^23]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:17:07](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=1027s)
[^24]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:00:49](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=49s)
[^25]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:47:56](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=2876s)
[^26]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:52:16](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3136s)
[^27]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 00:56:28](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=3388s)
[^28]: [Lenny's Podcast, Hamel Husain & Shreya Shankar, 01:17:27](https://www.youtube.com/watch?v=BsWxPI9UM4c&t=4647s)
[^29]: [Lenny's Podcast, Chip Huyen, 01:01:45](https://www.youtube.com/watch?v=qbvY0dQgSJ4&t=3705s)
[^30]: IIMB Sigma PM Casebook 2025-26, p.69-70
[^31]: IIMA ProdMan PrepBook 2025-26, p.66
[^32]: [imayandigital.com](https://imayandigital.com/perspectives/indian-language-voice-ai-readiness-2026)
[^33]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.2
[^34]: Google PM Strategy Q&A Series, Ashish Gayakwar, q.3
[^35]: IIMB Sigma PM Casebook 2025-26, p.89
[^36]: XLRI Prometheus PM Casebook 2025, p.213
[^37]: [Building eval systems that improve your AI product, by Hamel Husain and Shreya Shankar, Lenny's Newsletter, 2025](https://www.lennysnewsletter.com/p/building-eval-systems-that-improve) (subscriber article)
