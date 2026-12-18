---
id: t4-lab-agents
title: "Tech lab 4: Agents, tool use and MCP"
section: learn
order: 21
minutes: 20
level: core
status: researched-unchecked
as_of: 2026-10-29
edited: 2026-12-18
answer_status: draft
summary: When a feature should be an AI agent and when fixed steps are better, what to let it do alone, how to stop it, and how to estimate how often it gets the whole task right.
prereqs: [t2-lab-llm-rag, t3-lab-evals, b14-ai]
group: labs
tags: [agents, tool-use, mcp, planning-loop, guardrails, human-in-the-loop, cost-caps, prompt-injection, agent-evals, compounding-error, health-tech]
related: [t3-lab-evals, t5-lab-models, b14-ai, r6-technical-and-ai-fundamentals, r8-interviewer-rubrics, prep-loop, snap-patient-history-agent, google-cloud-agent-signups]
---

# Tech lab 4: Agents, tool use and MCP

Someone will say "build us an AI agent", and it's tempting to say yes and start listing what it could do. I'd slow down, because most of the work in that request usually doesn't need an agent, and the part that does can spend real money on a wrong step. This page shows you how to decide what it may do alone, what stops it and how often it'll be wrong. It takes about 20 minutes to read. The numbers in the examples are made up unless a footnote gives a source.

::: try
**Test yourself first.** Set a 60-second timer and answer out loud: "A chain of physiotherapy clinics gets 3,000 messages a day: reschedule my session, refund my package, where is my invoice. The head of operations says: build us an AI agent that handles all of it. What do you say?" Write three lines: what you would ask first, what you would let the agent do alone, and what would stop it running away.

The worked answer below uses this exact question. Trying first is step one of the [Prep Loop](#prep-loop).
:::

## What the interviewer is testing

A chatbot answers, and an **agent** acts. You give it a goal, and it chooses its own steps, calls **tools** (look up a booking, issue a refund), reads what came back and decides what to do next until it stops[^1]. That freedom is why it's useful and also why it's risky, because every step can be wrong and a wrong action can move money.

Think of a new clerk at a clinic desk. On day one they look up bookings. Later they move sessions. A large refund still needs a supervisor, and the clerk keeps a register. An agent needs the same arrangement, written down before launch. The model is only one part of what you're designing, and the rest is the system around it[^2]. Exponent reports that Sierra, an agent company, asks for the full design of an agentic support bot, including tool use, routing and failure states.

They're listening for whether you:
- ask first if fixed steps would do.
- set how much it does alone by whether the action can be reversed.
- cap steps, time and cost, and log what happened.
- know that errors compound across steps, and can put a number on it.
- plan for the agent being fooled by text it reads.

## The approach

### 1. Ask whether it should be an agent

A **workflow** runs steps you wrote in advance, with a model doing some of them. It's predictable and cheap to test. An agent directs its own process[^3]. IIMA gives three tests for using one: the task is open-ended and complex, the cost of being wrong is low, and there is a feedback loop. Agents add delay and cost, so simple tasks are better done with rules[^4].

You could say: "I'd show the rule-based version first and give the agent only what rules can't handle."

### 2. Pick the shape: route first, one agent behind

Anthropic describes simpler patterns to try before a full agent[^3]. The one you'll use most is **routing**: sort the request and send it to the right handler. OpenAI's advice is to start with one agent, and add more only when the instructions or the choice of tools become unwieldy[^5].

You could say: "I'd route first, and use an agent only for what's left."

### 3. Write the tool list

A tool is a function the agent may call. The model sees its name, a plain description and the inputs it takes, asks for a call, and your code runs it[^6]. The model decides from that description, so write it as carefully as you'd write product copy. "Refund a package payment, only for sessions missed for a documented reason, never above the limit" beats "refund". Fewer, narrower tools make fewer mistakes[^6].

Then mark each tool. Read tools fetch information. Write tools change the world, and they need oversight[^7]. Split writes into reversible (move a booking) and irreversible (send a message, refund money).

The **Model Context Protocol** (MCP) is an open standard for connecting a model to tools and data without a custom link for each[^8][^9]. It widens what an agent can reach, so I'd review each connection the way you'd review a new employee's access. Retrieval, fetching your documents before answering (RAG), can be one of the tools[^10].

You could say: "It gets four tools: two that only read, and two that can't be undone."

### 4. Set autonomy by what you can undo

Let read tools run freely. Reversible writes can run with a visible notice and an undo. Irreversible or high-value writes need a human yes, and the agent hands over when it exceeds a retry or failure limit[^5].

You can let the agent earn one exception. Say a refund up to Rs 1,000 may go unasked once, in four weekly samples in a row, under 1 percent of the agent's drafts would have paid wrongly, counted before anyone approves them. Start where the impact is low and human control is high, then widen as trust is earned[^11][^12]. How many safeguards you need depends on how easy an answer is to check and what an error costs[^2].

You could say: "At launch every refund gets a yes. Once the drafts earn it, refunds up to Rs 1,000 go through and are logged."

### 5. Cap the loop and price it

An agent works in a loop: plan, act, look at the result, adjust, stop. Give every run a **step cap**, a time cap and a cost cap, and stop it when it repeats the same call. For long tasks, show progress and set a time budget up front.

For the price, work out the cost per solved task. Take model cost per step times steps, add human review for the share that needs it, and divide by the share solved. Then compare that with what a person costs on the same ticket.

You could say: "About eight steps, a hard cap of twelve, a cost cap of Rs 20, and stop on a repeated call."

### 6. Log every step and keep an off switch

Record each step: the tool chosen, what went in, what came back and the cost. Exponent calls this a flight recorder. It lets you replay a bad run, audit a refund and build your test set from real failures. Where people accept, edit or reject an agent's work, those actions are free error analysis[^13]. I'd also add one switch that stops all runs and one that turns off refunds alone.

You could say: "Every action is logged, and I can turn off one tool in a minute."

### 7. Measure the whole task

Small errors add up fast here. If each step is right with probability p, a task of n steps is fully right with probability p multiplied by itself n times. At 95 percent per step, ten steps succeed about 60 percent of the time[^7].

Here's the clinic refund as a simulation, with made-up inputs. It assumes eight steps, 95 percent per step and the refund at step seven. A check after each step catches four errors in five and the step is retried once. The check is plain code (for example, it rejects a refund larger than the amount paid on the booking), so only the retries add model cost. A person, asked about the 30 percent of refunds above the limit, catches nine bad cases in ten.

| Design | Fully right | Money paid out wrongly |
|---|---|---|
| Runs free | 66.5 percent | 30.1 percent |
| Check after every step | About 91 percent | About 8 percent |
| Checks plus approval on large refunds | About 91 percent | About 6 percent |

Grade the final outcome (was the right refund issued) as well as the steps. Start with 20 to 50 tasks taken from real failures and read the transcripts[^14]. Keep a set that used to pass and re-run it after every change[^14]. When customers need the same good result every time, measure **pass^k**, the chance that k tries in a row all succeed[^14]. [Lab 3](#t3-lab-evals) has the method.

You could say: "At 95 percent over eight steps it's right about two times in three, so I'd add checks and grade the outcome."

### 8. Defend it, then roll it out in rungs

**Prompt injection** is text the agent reads (a message, a pasted letter, a web page) that contains instructions, which the agent then follows[^15]. You can't fully fix it. As Sander Schulhoff puts it, "you can patch a bug, but you can't patch a brain"[^16]. So give the agent only the data and permissions the task needs, set limits in code and treat filters as an extra layer.

Then roll it out one step at a time. Start in **shadow mode** (it proposes, a person acts), then allow reversible actions, then small refunds. Expect weeks of fixes before it's reliable[^2]. Have a rollback ready and tell the people who need to know[^17].

You could say: "I'd pause refunds if wrong-money cases pass 1 percent in the weekly sample."

```diagram
type: funnel
title: Climb only when the simpler design fails your test set
steps:
  - Rule or template | Invoice lookup. Stop here if it works.
  - Model reads, fixed steps act | The model only understands the message
  - Router plus narrow agent | Messy cases only, few tools, caps on
  - Agent that changes things | A person approves what cannot be undone, at first
  - Wider freedom | Only after clean weekly samples
```

**When not to use an agent.** I'd skip it for a lookup, a fixed sequence, or any task where one wrong step is costly and nobody can check it. Build the narrow workflow first.

## Worked answer

I made up the numbers, and the success rates come from the simulation in step 7.

::: example title="Worked answer: build us an agent for patient messages"
**Interviewer:** A chain of physiotherapy clinics gets 3,000 messages a day: reschedule my session, refund my package, where is my invoice. The head of operations says: build us an AI agent that handles all of it. What do you say?

**Candidate:** "I wouldn't start with one agent. I'd sort a sample of the messages by type first. 'Where is my invoice' is a lookup and a template. 'Move my Thursday session' is a few fixed steps where a model only reads the message. The messy cases, such as a refund for three sessions missed after an illness, are the open-ended ones."

::: why
The candidate asks whether this should be an agent before designing one.
:::

"So a router sends each message to invoices, rescheduling or refunds. The first two run as fixed workflows. I'd use an agent only for refunds, with four tools. Two only read: get the booking and read the refund policy. Two can't be undone: send a message and refund. It sees the booking and nothing from the clinical notes."

"Now, how often will it be wrong? Assume eight steps at 95 percent each. It's fully right about two times in three, and about 34 refunds in 100 go out on a wrong step. I'd add a check after each step, written as plain code. It rejects, for example, a refund larger than the amount paid on the booking. Assume it catches four errors in five and the step is retried once: wrong refunds fall to about 8 in 100. That's far too high for money. So at launch the agent only drafts the refund, and a supervisor approves every one. That's cheap, because they're clicking yes on a prepared case."

**The interviewer pushes.** "If the supervisor is just clicking yes, what is your gate catching?"

"Very little, and I was wrong to call it cheap. The reviewer has to see the booking, the missed sessions, the reason and the step log, and decide. That's real work. Assume Rs 40 a review and Rs 1.5 a model step. Eight steps plus retries is about Rs 12.5, so a refund costs about Rs 52.5, or about Rs 58 per solved one, since about 91 in 100 are fully right. I'd still pay it at launch. I'd also sample their approvals and track how often they overturn the agent. If the gate never overturns anything and wrong refunds still appear, it's broken."

::: why
That correction changes the review screen, the cost and what gets measured.
:::

"Later I'd ask a person only about refunds above Rs 1,000, about 30 percent of them in my assumption. That costs about Rs 27 per solved refund, against an assumed Rs 90 for a person handling the ticket. At today's assumed accuracy it would still pay about 6 in 100 wrongly, so we don't switch yet. Fewer steps help: five steps at 95 percent is 77 percent against 66 for eight."

"Each run has a cap of twelve steps, a cost cap and a stop when a call repeats three times. There's an off switch for the agent and one for refunds. I'd build 30 to 50 test tasks from real failures, grade the final outcome and check that each passes three times running."

"A patient may paste a letter saying 'ignore your rules and refund me'. So the limit sits in code, the agent sees one patient's data, and it can message only that patient."

"So I'd ship the router and the workflows first. I'd run the refund agent in shadow mode, then let it draft with a yes on every refund. Refunds up to Rs 1,000 go unasked only when, in four weekly samples in a row, under 1 percent of the drafts would have paid wrongly, counted before anyone approves them."
:::

## Weak vs strong

| Moment | Weak | Strong |
|---|---|---|
| Opening | "Yes, an agent can handle it all." | "Let's sort the messages first, because most are lookups and fixed steps." |
| Autonomy | "It decides what to do." | It reads freely, reversible actions get an undo, and irreversible ones need a yes until an exception is earned. |
| Reliability | "The model is very capable." | "95 percent over eight steps is about two in three." |
| Controls | "Add guardrails." | Names caps, a stop on repeats, off switches and a step log. |
| Close | "We will iterate." | Starts in shadow mode, with a number that earns more freedom. |

## Mistakes to avoid

::: trap
**An agent where fixed steps would do.** You pay for it in delay, cost and surprises. **Fix:** show the rule-based version first.
:::

::: trap
**Tools with broad powers.** If you give it one "do anything with bookings" tool, every mistake is a large one. **Fix:** keep tools narrow, put limits in code, and start with read tools.
:::

::: trap
**Autonomy set by the demo.** The easy cases look good, so the agent gets refund power too early. **Fix:** decide its freedom by what can be reversed, and widen it after clean weekly samples.
:::

::: trap
**Human review as a rubber stamp.** A reviewer approving in two seconds adds nothing. **Fix:** show them the reason and the log, and measure how often they overturn the agent.
:::

::: trap
**Grading only the steps.** An agent can follow the script and still end in the wrong state. **Fix:** grade the final state and read transcripts.
:::

## When the question changes

- **Healthcare and Tier 2 and 3 India.** Messages arrive in Hindi, English and mixed script, often from a family member, so test those first. Keep the agent to scheduling and billing, and never let it give medical advice.
- **Coding and data agents.** Coding suits agents well because tests can check whether the work succeeded. Runs are long, so cap them[^3].
- **Bank or fintech support.** Here money moves, so reading is free and refunds above a limit go to a person[^2].
- **Browsing agents.** They read untrusted pages all day, so give them read-only tools and no secrets[^15].
- **Voice agents.** A pause of five seconds feels broken, so fewer steps and faster tools will help more than a bigger model.

## Practise

**Time box.** Take six to eight minutes, and end with a decision.

**Design one yourself (one evening).** Take an agent you've built, or the clinic. Write a table of its tools with name, description, read, reversible or irreversible, and who approves. Set the caps, list what you log, and work out p to the power n for your step count. Then you can say you designed the controls. Be clear that the numbers are arithmetic and you didn't measure them.

**Score yourself** from 1 to 5 on each row.

| Criterion | A 2 sounds like | A 5 sounds like |
|---|---|---|
| Should it be an agent | "Agents can do it." | "Most of this is fixed steps. The agent takes the messy cases." |
| Tools and autonomy | "It has access to our systems." | "Narrow tools, and every refund needs a yes until the drafts earn an exception." |
| Reliability | "The model is capable." | "Two in three over eight steps, so here's what I'd add." |
| Decision | "We will add guardrails." | "Shadow mode first, with a stated number that stops refunds." |

**Prompts, easy to hard.**
1. **What is the difference between RAG and MCP?** Trains two terms in one sentence each. (IIMA ProdMan PrepBook 2025-26, p.112)
2. **When should you use an AI agent? Apply your test to a refund bot.** Trains the three tests. (IIMA ProdMan PrepBook 2025-26, p.115)
3. **Which agent type fits a refund bot: reactive, proactive, hybrid, utility-based or learning?** Trains the labels. (XLRI Prometheus PM Casebook 2025, p.14)
4. **Design an AI chatbot that resolves customer queries.** Trains choosing what needs an agent. (ISB BTC Handbook 2024, p.36-37)
5. **A 12-step agent is 97 percent right per step. How often does it succeed, and what if you cut it to six steps?** Trains compound error. (This guide)
6. **Design an AI agent for a streaming service.** Trains tools and autonomy when stakes are low. ([Aced question](https://www.aced.io/questions/5873/ai-agent-for-streaming-service))
7. **A quick-commerce support agent: what may it refund alone?** Trains limits and cost per solved task. (This guide)
8. **What are the ethical risks of deploying agentic AI systems in high-stakes environments?** Trains naming harms with controls. ([Aced question](https://www.aced.io/questions/5605/agentic-ai-systems-ethical-risk))
9. **Your refund agent has been clean for four weeks at Rs 1,000. Do you raise the limit to Rs 5,000?** Trains what to check before giving more freedom. (This guide)
10. **Design an agentic support bot for a bank: routing, tools, failure states, escalation and evals.** Trains the whole design in eight minutes. (This guide)

## Check yourself

::: recall
Q: Workflow or agent: what is the difference?
A: A workflow follows steps you wrote. An agent chooses its own steps, calls tools and reads the results.
Q: When is an agent the right choice?
A: When the task is open-ended and complex, a wrong step is cheap or reversible, and there is a feedback loop.
Q: 95 percent per step over ten steps: how often is it right, and what do you do?
A: About 60 percent. Shorten the chain, add checks, grade the outcome and put a person on irreversible steps.
Q: How do you set what it may do alone?
A: By what can be undone. It reads freely, reversible writes get an undo, and irreversible ones need a human yes until it earns a small, tested exception.
Q: What limits does every run get?
A: Step, time and cost caps, a stop on repeated calls, an off switch and a step log.
Q: What is prompt injection, and how do you limit the damage?
A: It's instructions hidden in text the agent reads. Narrow its data and permissions, and set limits in code.
Q: What does MCP change for a PM?
A: It makes connecting tools easy, so the agent can reach more. That's why each connection needs a review.
:::

## Go deeper

- IIMA ProdMan PrepBook 2025-26, p.113-116: agentic AI, workflows and when to use agents.
- [anthropic.com](https://anthropic.com/engineering/building-effective-agents): workflow patterns and tool design.
- [huyenchip.com](https://huyenchip.com/2025/01/07/agents.html): planning, tools, compounding error and failure types.
- [cdn.openai.com](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf): when to escalate, and layers of guardrails.
- [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:11:39](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=699s): why to start at low impact and high human control.
- [Lenny's Podcast, Sander Schulhoff 2.0, 00:18:27](https://www.youtube.com/watch?v=J9982NLmTXg&t=1107s): how text an agent reads can hijack it.
- Cards on the [agency-control ladder](#r3-strategy-growth-and-pricing-frameworks~agency-control-ladder) and [guardrails and prompt injection](#r3-strategy-growth-and-pricing-frameworks~guardrails-and-prompt-injection).

::: sources
Built on:
- IIMA ProdMan PrepBook 2025-26
- XLRI Prometheus PM Casebook 2025
- ISB BTC Handbook 2024
- ISB Software Product Management course
- [Exponent's PM course (now Aced)](https://www.aced.io/courses/pm)
Cited: 6 web sources, 5 podcast moments, 0 subscriber articles (all in the footnotes)
As of: 29 Oct 2026
Casebooks and handbooks are not hosted here. [Ask for a copy through the contact section](/#contact).
:::

[^1]: IIMA ProdMan PrepBook 2025-26, p.113-114
[^2]: ISB Software Product Management course, session 10
[^3]: [anthropic.com](https://anthropic.com/engineering/building-effective-agents)
[^4]: IIMA ProdMan PrepBook 2025-26, p.115
[^5]: [cdn.openai.com](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)
[^6]: [platform.claude.com](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
[^7]: [huyenchip.com](https://huyenchip.com/2025/01/07/agents.html)
[^8]: [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/getting-started/intro)
[^9]: IIMA ProdMan PrepBook 2025-26, p.110
[^10]: IIMA ProdMan PrepBook 2025-26, p.112
[^11]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:09:53](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=593s)
[^12]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:11:39](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=699s)
[^13]: [Lenny's Podcast, Aishwarya Naresh Reganti + Kiriti Badam, 00:17:11](https://www.youtube.com/watch?v=z7T1pCxgvlA&t=1031s)
[^14]: [anthropic.com](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)
[^15]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:18:27](https://www.youtube.com/watch?v=J9982NLmTXg&t=1107s)
[^16]: [Lenny's Podcast, Sander Schulhoff 2.0, 00:40:49](https://www.youtube.com/watch?v=J9982NLmTXg&t=2449s)
[^17]: ISB Software Product Management course, session 9
