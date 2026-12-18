---
id: t2-lab-llm-rag
title: "Tech lab 2: LLMs, tokens, embeddings and RAG"
section: learn
order: 19
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-06
edited: 2026-12-18
answer_status: draft
summary: Design a feature that reads documents and answers questions, say what the model does and what code does, and quote cost and accuracy without bluffing.
prereqs: [t1-lab-integrations]
group: labs
tags: [llm, tokens, context-window, embeddings, rag, prompting, temperature, precision-recall, evals, structured-output, extraction, cost, latency, health-tech]
related: [t1-lab-integrations, t3-lab-evals, b14-ai, r6-technical-and-ai-fundamentals, prep-loop, snap-patient-history-agent, naukri-ai-resume-evaluation, boat-voice-earbuds]
---

# Tech lab 2: LLMs, tokens, embeddings and RAG

After this page you can design an AI feature that reads documents, with its failure paths and a cost per use. Reading takes about 20 minutes. Every number in the examples is illustrative unless a footnote gives its source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "A health-insurance app wants members to upload any lab's report, as a PDF or a phone photo, and get a plain-language summary that shows what changed since their last report. What does the AI model do in this feature, what does ordinary code do, and what is the first thing that could go wrong?" Write three lines: the model's job, the code's job, and one failure you would design for.

The worked answer below comes back to this exact question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

A **large language model** (LLM) is a model trained on huge amounts of text[^1][^2]. It does not look up an answer. It scores the likely next pieces of text, picks one, adds it and repeats, so it is fluent whether or not it is right[^3][^4]. Picture a bright intern who has read much of the internet and never opened your company's files. You hand them the right document, give them a form to fill in and check their work. Your job as a PM is to decide which work the model gets, what it may rely on, what checks it and what a wrong answer costs.

What gets scored:
- Whether you split the feature into jobs and give the model only the ones it is good at.
- Whether you can explain tokens, context and embeddings in plain words and reason about cost with them.
- Whether you know why retrieval (fetching your own documents first) exists and where it fails.
- Whether you ask what "accuracy" counts before you quote a number.
- Whether you design the no-answer, wrong-answer and human-review paths.

## The approach

### 1. Name the job

Say which of these it is: extract (pull fields from a document), classify (put it in a bucket), retrieve and answer (find the passage, then reply), generate (write something new) or act (use tools and take steps, covered in [lab 4](#t4-lab-agents)). Each fails differently and needs its own test. Before that, ask whether a plain rule could do it. IIMA's framework for applying AI opens with the user problem and the data you have[^5]. The model is one component, and the product is everything around it: the supplied facts, the refusal rules, cost control and the hand-over to a person[^6].

Say: "First I would say which job this is, because a wrong extraction and a wrong answer fail in different ways."

### 2. Count tokens and cost

A model reads and writes **tokens**, small pieces of text, each a word or part of one[^7]. Google's rule of thumb is about 4 characters per token, or 100 tokens for 60 to 80 English words[^8]. The **context window** is how much it can take in one request, including the answer it writes. You pay for input and output tokens, and long output is slow because it is written one token at a time.

Text in Indian scripts can cost several times more tokens per word than English. One Indian model maker cites 4 to 8 tokens per word against about 1.4 for English in some earlier multilingual models, which is a vendor's own figure[^9]. A bigger window also does not mean better recall: research found models use facts at the start and end of a long input better than facts in the middle[^10].

For a rough cost, assume 50 cents per million input tokens and 3 dollars per million output tokens. A three-page report at 258 tokens a page[^11] is 774 tokens. Add 600 for instructions and examples, about 1,400 in. A form of about forty fields, each with name, value, unit, range and date, is long, so assume 1,700 tokens out. That is 0.0007 dollars in plus 0.0051 out, about 0.006 dollars for one call. Price every call the design makes. <span class="badge synthesis">Guide's synthesis</span> This cost repeats with every user, and the ISB course on software product management warns that at production volume the token bill can exceed what the people it replaces would cost[^6].

Say: "I would estimate tokens in and out per request, because cost and delay come from there."

### 3. Write the prompt and fix the shape of the answer

The **system prompt** is your standing instruction: the role, what is unacceptable, when to refuse and when to hand over[^6]. **Temperature** is a randomness dial. Keep it low for extraction and summaries, high for brainstorming[^12]. Show two or three correctly filled examples, which is called **few-shot** prompting[^13], and say what to do when unsure: "return null (empty) if the value is not on the page".

**Structured output** makes the model answer as a fixed form, usually JSON (text with named fields). Google's documentation is plain about the limit: the shape is guaranteed valid, the values are not, and your app must check them[^14].

The null rule is a trade. **Precision** is the share of returned values that are right. **Recall** is the share of values on the page that were found[^5]. Returning null when unsure buys precision and costs recall. An interview round reported in an ISB handbook asked for precision, recall and confidence[^15].

Say: "The form gives me the shape. Code checks the content."

### 4. Find the right text

An **embedding** turns a piece of text into a long list of numbers, so texts with similar meaning sit close together[^7]. To search, you embed the question and fetch the nearest stored pieces, usually by cosine similarity (how closely two lists point the same way)[^16]. A **vector database** stores these and finds neighbours fast, though approximately.

Meaning search misses exact strings such as a test code or a policy clause number. So add keyword search (the two together are called hybrid), filter by details such as member and policy version, and have a second model re-rank the top results.

Say: "I would check whether the right passage shows up before I judge the answer."

### 5. Build the retrieval pipeline

**Retrieval-augmented generation** (RAG) fetches passages from your own documents and gives them to the model, so it answers from fresh, specific material and can point to it[^17][^18]. It has two halves[^19]. Offline, you clean the documents, cut them into chunks, embed each and store it with its details. Online, you retrieve the top few chunks, tell the model to answer only from them and cite them, then check the citations. Chunks that are too small lose meaning, and chunks that are too large bury the useful line. Cut by section or table row and keep tables whole. <span class="badge synthesis">Guide's synthesis</span>

RAG improves what a model knows. The **Model Context Protocol** (MCP) is an open standard that lets an assistant use tools and take actions, and retrieval can be one of those tools[^20].

Say: "Chunk by section, attach member and version, and require a citation or a clear 'not found'."

### 6. Pick the lightest technique that works

| Technique | Use it when |
|---|---|
| Plain rules in code | The layout is fixed, or the answer is a calculation |
| Prompt only | The model already knows enough and you need no source |
| Long context with caching | A small, stable set of documents is asked about repeatedly |
| RAG | Knowledge is large or changing, and you must cite it and control who sees what |
| Fine-tuning (further training on your examples) | A narrow task at high volume, with labelled data, still falls short |

Long context has a catch: when you need many separate facts from one big input, accuracy drops, and caching (reusing already processed text) is what makes repeat questions affordable[^21]. The ISB course's ladder runs the same way: a general model, then your own data, then fine-tuning only if you have the people and data, and never training your own[^6].

Say: "A prompt and a test set first, retrieval if it fails on facts, fine-tuning only if it still falls short at scale."

### 7. Write the test and say what accuracy counts

An **eval** is a set of realistic cases with a pass rule fixed before launch. If you cannot write it, you have not specified the requirement[^6]. Use real inputs, have someone who knows the domain write the answer key, give critical fields their own threshold and re-run it after every change. IIMA lists shallow evals as a common pitfall[^22]. [Lab 3](#t3-lab-evals) covers this.

"96% accurate" can mean 96 of every 100 fields. A report has about forty fields. If errors were independent, the chance that all forty are right is 0.96 to the power 40, about 0.2. So four reports in five carry at least one wrong field. A misread lab address is cosmetic, a misread creatinine (a kidney test) is not. <span class="badge synthesis">Guide's synthesis</span>

Say: "Accuracy of what, per field or per report, on which sample, against whose answer key?"

### 8. Design the failure and the human

Decide what the user sees when the model fails, and where a person reviews. Where a wrong answer is costly, IIMA advises using the model to advise, with a person deciding[^23]. Stream long answers so people see progress. Cache repeat text[^21], and send easy cases to a small, cheaper model[^24]. Log every request so the eval can grow.

Say: "A time and cost budget per request, and a review path for anything that could harm the user."

```diagram
type: tree
title: Where a lab-report reader can go wrong
tree: |
  The member sees a wrong or confusing result
    The model read the page badly
      Blurry or skewed photo
      Fix: check image quality, ask for a retake
      Handwriting or a stamp over a number
      Fix: mark the field unreadable, never guess
    The model filled the form wrongly
      Wrong unit, wrong row, lost decimal point
      Fix: unit table in code, sensible ranges, two passes that must agree
    The reference range is wrong
      The model recalled a textbook range
      Fix: take the range printed by the lab
    The explanation overreaches
      The model diagnoses or reassures
      Fix: approved wording, no diagnosis, source value beside each sentence
    Data leaks
      Another member's file is fetched
      Fix: filter by member before search, log access
```

### When not to use a model

A fixed layout from one source needs a template, which is cheaper and predictable. Change since last report is arithmetic, so compute it in code. If a wrong answer is dangerous and nobody can review it, automate the preparation and leave the decision to a person. IIMA's example: summarising a patient's history is a better use than diagnosing from it[^23].

## Worked answer

This answer was written with AI and has not yet been reviewed. The situation and its numbers are invented for practice.

::: example title="Worked answer: a lab-report reader inside an insurer's app"

**Clarify.** "Who reads the result, the member or a doctor? What can they do with it? Are reports typed PDFs from a few big labs, or phone photos from thousands of small ones? And what can a wrong number lead to?"

Suppose the answers are: members, many small labs and phone photos, they can book a doctor call, and a wrong number could change a health decision.

::: why
Photos from small labs make reading quality the main risk. A health decision at stake makes review and careful wording part of the feature.
:::

**Split the jobs.** "The model gets three: read the page into a form, write the explanation and answer member questions. Code checks values, converts units and compares with the last report. What we may say lives in approved wording. The first thing I expect to go wrong is a bad read: a blurry photo turns 1.2 into 12, and the model explains it calmly."

**Read and extract.** "I would test two routes on about 300 real reports from big and small labs: send the image straight to a model that reads images, or first run OCR (software that turns a picture of text into text) and have the model structure it. I would pick on field accuracy, then cost and ease of debugging. The form is test name, value, unit, the lab's printed range and date, with null for anything missing or illegible."

**Check in code.** "Units are converted from a table we own, impossible values are flagged, and I run the extraction twice and treat disagreement as doubt. Each value is judged against the range printed on that report."

**Explain.** "Only then does the model write, from the checked numbers. It says what moved and suggests a doctor call for values outside the range. If the member asks 'Is this serious?', it does not diagnose. It shows how far outside the range the value is, and a value our clinicians have marked urgent triggers approved wording and the call button."

::: why
The model is kept to the jobs named above. Nothing medical comes from its memory.
:::

**Member questions.** "For 'what is LDL' (a type of cholesterol), I retrieve from content our clinicians approved, answer only from it with the source, and say 'I could not find this' otherwise. Records are filtered by member before any search. No fine-tuning: this content changes and must be cited."

**Test.** "Doctors read a set of real reports and write the answer key. I grade each field and each report, with a stricter bar for glucose and creatinine."

**The interviewer pushes.** "You said you would pick on field accuracy. Say the winner gets 96 percent of fields right. Do you launch?"

"No, and field accuracy was the wrong thing to lead with. At forty fields that is 1.6 wrong fields per report on average, and if errors are independent only about 20 percent of reports are fully right. I would pick and launch on a different number: the share of reports we can show safely. A report is shown on its own only if every critical field passes its checks and the two passes agree. The others go to a reviewer or get a request for a clearer photo. Before launch I also need the share of wrong critical fields that slip through those checks, measured against the doctors' key."

::: why
One headline number becomes a routing rule and a harm-weighted test. The correction changes what decides the launch.
:::

**Cost and close.** "Assume 50 cents per million tokens in and 3 dollars out, with the image sent straight to the model. Each report takes three calls. Two extraction passes each read 1,400 tokens and write an assumed 1,700, about 0.006 dollars a pass. The explanation reads an assumed 2,300 (instructions plus the form) and writes 300, about 0.002 dollars. That is about 0.014 dollars a report, or 13,700 dollars for a million. Member questions and human review are extra and unpriced, and review is probably the bigger bill. I would watch critical-field accuracy, the share shown automatically, cost per report and errors members report. If reported errors rise while test accuracy holds, the test set no longer looks like real uploads."
:::

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| First move | "We would use AI to read the report." | Says what the model does and what code does. |
| Accuracy | One number. | Per field and per report, weighted by harm. |
| Facts | Lets the model supply medical ranges. | Takes the lab's printed range and approved content with citations. |
| Retrieval | "We would add RAG." | Chunks, member filter, hybrid search and the no-answer case. |
| Cost | Not mentioned. | Tokens in and out, cost per report, a lever. |

## Mistakes to avoid

::: trap
**Saying "we used an LLM" and stopping.** It names a tool. **Fix:** say the job, what the model sees, what checks the output and what happens when it is wrong.
:::

::: trap
**Trusting the model's memory for facts that matter.** Ranges, drug facts and policy terms come out fluent and sometimes wrong. **Fix:** supply them from a source you control and ask for a citation.
:::

::: trap
**Treating retrieval as magic.** If the right passage is not fetched, a better model cannot save the answer. **Fix:** measure whether the right chunk is in the top few, then judge the answer.
:::

::: trap
**No answer path.** A model asked a question will answer even when the documents say nothing. **Fix:** instruct it to say "not found", and test questions that have no answer.
:::

## When the question changes

- **B2B2C (business to business to consumer: you live inside an insurer's app).** The partner owns the member, so your wrong summary becomes their complaint. Agree wording and who answers before launch.
- **Healthcare and insurance.** Consent, how long you keep data and access logs are part of the feature. Ask early whether your model provider keeps or trains on what you send. IIMA's AI sector page lists data residency (where data is stored) and compliance with India's Digital Personal Data Protection (DPDP) law among enterprise pain points[^25]. <span class="badge synthesis">Guide's synthesis</span> <span class="badge unconfirmed">Unconfirmed</span>
- **Tier 2 and 3 India.** Expect skewed, dim photos, handwriting and regional languages. Test on those, add a retake prompt and check token cost for Indian scripts.
- **Internal or support assistant.** Permissions by user, a visible source and a "not found" answer. Refresh the index when documents change, or it quotes yesterday's policy.

## Practise

**Time box.** Six to eight minutes for a design prompt: stakes, the split between model and code, the failure path, per-field accuracy and one cost number.

**Build it first (15 minutes).** Paste a made-up three-row report with one value missing into any chat assistant. Ask for a form, once with "return null if a value is not on the page" and once without. Then ask something the report cannot answer, with and without "say not found". Write what each result means for the design. <span class="badge synthesis">Guide's synthesis</span>

**Score yourself** from 1 to 5 on each row.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Plain words | "The LLM embeds chunks into a vector store." | "Each passage becomes numbers, so we can find the ones closest in meaning to the question." |
| Failure | "It might hallucinate (make things up)." | Blurry photo, wrong unit, missed passage and no-answer case, each with a fix. |
| Flow | Upload, AI, result. | Read, check, compare, explain, route, with model and code jobs marked. |
| Numbers | "Highly accurate and cheap." | Per-report accuracy, a review rule and cost per report. |

**Prompts, easy to hard.**
1. **Define hallucinations in LLMs.** Trains explaining confident false answers. ([Aced question](https://www.aced.io/questions/5610/define-llm-hallucinations))
2. **What's the effect of adjusting an LLM's context window size?** Trains cost against recall. ([Aced question](https://www.aced.io/questions/5612/adjust-llm-context-window-size))
3. **What is RAG, and when would you not use it?** Trains the technique choice. (IIMA ProdMan PrepBook 2025-26, p.108-109; XLRI Prometheus PM Casebook 2025, p.14)
4. **Design an Instagram feature that uses AI.** Trains picking a pain point and a safe use. (IIMB Sigma PM Casebook 2025-26, p.69)
5. **Design a reader for any lab's report.** Trains splitting model and code jobs. (IIMA ProdMan PrepBook 2025-26, p.101)
6. **Build an assistant that answers an insurer's members from policy documents.** Trains the not-found answer and freshness. (XLRI Prometheus PM Casebook 2025, p.212)
7. **Retrieval finds the right passage only 70% of the time. What do you try, in order?** Trains retrieval diagnosis. (IIMA ProdMan PrepBook 2025-26, p.109)
8. **What does a million requests a month cost, and how would you cut it?** Trains token arithmetic. (IIMA ProdMan PrepBook 2025-26, p.181, p.184)
9. **5% of outputs are doubtful. Design the human review.** Trains autonomy by cost of error. (IIMA ProdMan PrepBook 2025-26, p.115; XLRI Prometheus PM Casebook 2025, p.213)
10. **Design a RAG system to help TikTok's content moderation team detect misinformation.** Trains retrieval against fast-changing facts. ([Aced question](https://www.aced.io/questions/5634/design-tiktok-rag-to-detect-misinformation))

## Check yourself

::: recall
Q: What are a token, an embedding and RAG, in one sentence each?
A: A token is a small piece of text the model reads and writes. An embedding is text turned into numbers so similar meanings sit close. RAG fetches passages from your documents so the model answers from them and can cite them.
Q: Why can a model be fluent and wrong?
A: It predicts likely next text, so fluency and truth are separate.
Q: What does structured output guarantee?
A: The shape of the answer. The values still need checks in code.
Q: A field is 96 percent accurate and a report has forty. What is the problem?
A: Only about one report in five is fully right if errors are independent, so weight by harm and route on critical fields.
Q: Name two ways RAG fails and a fix for each.
A: The right chunk is not fetched (add keyword search, better chunking, re-ranking). It is fetched but misquoted (require citations and check them).
Q: The bill is three times the estimate. What do you check?
A: Real input and output length, retries and duplicate calls, the share in Indian scripts, and whether the fixed prompt is cached.
:::

## Go deeper

- IIMA ProdMan PrepBook 2025-26, p.98-103: how an LLM predicts text, model types and prompting; read before step 3.
- IIMA ProdMan PrepBook 2025-26, p.108-112: the RAG loop and RAG against MCP.
- XLRI Prometheus PM Casebook 2025, p.212-213: what interviewers ask about RAG and responsible AI.
- [arxiv.org](https://arxiv.org/abs/2307.03172): "Lost in the Middle", before you argue for long context over retrieval.
- [ai.google.dev](https://ai.google.dev/gemini-api/docs): Google's model pages on tokens, documents and structured output; re-check a number there before quoting it.
- The [AI module](#b14-ai), and cards on [build, prompt, RAG or fine-tune](#r3-strategy-growth-and-pricing-frameworks~build-prompt-rag-or-fine-tune) and [eval design](#r3-strategy-growth-and-pricing-frameworks~eval-design).

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- FMS ProdSoc Product Casebook 2025-26
- XLRI Prometheus PM Casebook 2025
- IIMB Sigma PM Casebook 2025-26
- ISB BTC Handbook 2024
- ISB Software Product Management course
Cited: 9 web sources, 0 podcast moments, 0 subscriber articles (all in the footnotes)
Unconfirmed: 1 item in this module
As of: 6 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.64
[^2]: FMS ProdSoc Product Casebook 2025-26, p.37-39
[^3]: IIMA ProdMan PrepBook 2025-26, p.98
[^4]: FMS ProdSoc Product Casebook 2025-26, p.38
[^5]: IIMA ProdMan PrepBook 2025-26, p.71
[^6]: ISB Software Product Management course, session 10
[^7]: IIMA ProdMan PrepBook 2025-26, p.99
[^8]: [ai.google.dev](https://ai.google.dev/gemini-api/docs/tokens)
[^9]: [sarvam.ai](https://sarvam.ai/blogs/sarvam-1)
[^10]: [arxiv.org](https://arxiv.org/abs/2307.03172)
[^11]: [ai.google.dev](https://ai.google.dev/gemini-api/docs/document-processing)
[^12]: IIMA ProdMan PrepBook 2025-26, p.100
[^13]: IIMA ProdMan PrepBook 2025-26, p.102
[^14]: [ai.google.dev](https://ai.google.dev/gemini-api/docs/structured-output)
[^15]: ISB BTC Handbook 2024, p.60
[^16]: [ai.google.dev](https://ai.google.dev/gemini-api/docs/embeddings)
[^17]: [arxiv.org](https://arxiv.org/abs/2005.11401)
[^18]: IIMA ProdMan PrepBook 2025-26, p.109
[^19]: XLRI Prometheus PM Casebook 2025, p.14
[^20]: IIMA ProdMan PrepBook 2025-26, p.110-112
[^21]: [ai.google.dev](https://ai.google.dev/gemini-api/docs/long-context)
[^22]: IIMA ProdMan PrepBook 2025-26, p.184
[^23]: IIMA ProdMan PrepBook 2025-26, p.115
[^24]: IIMA ProdMan PrepBook 2025-26, p.101
[^25]: IIMA ProdMan PrepBook 2025-26, p.182
