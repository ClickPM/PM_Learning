---
title: "Lessons from Building Claude Code: Seeing Like an Agent"
author: Thariq (@trq212)
date: 2026-02-28
source: https://x.com/trq212/status/2027463795355095314
company: other
tags:
  - AI学习
  - claude-code
---

# Lessons from Building Claude Code: Seeing Like an Agent

> [!info] Source
> Original article by **Thariq (@trq212)** published on X/Twitter on 2026-02-28.
> Link: https://x.com/trq212/status/2027463795355095314

## Introduction

One of the hardest parts of building an agent harness is constructing its **action space**. Claude acts through Tool Calling, but there are a number of ways tools can be constructed in the Claude API. How do you decide what tools to give the agent? Should you create one powerful tool or fifty specialized ones?

A useful analogy: imagine you have to solve a complex task yourself. What tools would you want in order to solve it? It would depend on your own skills! The same applies to designing tools for AI agents — you must match the tools to the model's actual capabilities.

Over time, the builders of Claude Code started thinking the way the agent thinks — they learned to **see like an agent**. Below are the key lessons from that journey.

## Lesson 1: Designing the AskUserQuestion Tool

When building the `AskUserQuestion` tool, the goal was to improve Claude's ability to ask questions (often called **elicitation**). While Claude could just ask questions in plain text, answering those questions felt like they took an unnecessary amount of time, so the team sought to lower friction and increase bandwidth of communication between the user and Claude.

The team iterated through **three approaches**:

1. **Embedding questions in other tools** — This proved inconsistent, as the model didn't reliably use the mechanism.
2. **Using output format modifications** — Trying to get Claude to format questions in a structured way within its regular output also didn't work well.
3. **A dedicated AskUserQuestion tool** — This was the winning approach.

They finally landed on creating a tool that Claude could call at any point, particularly prompted to do so during **plan mode**. When the tool triggered, they would show a modal to display the questions and block the agent's loop until the user answered.

This tool allowed them to prompt Claude for a **structured output** and helped ensure Claude gave users **multiple options**. Most importantly, **Claude seemed to like calling this tool** and their outputs worked well.

## Lesson 2: From TodoWrite to the Task Tool

When Claude Code first launched, the team realized the model needed a **Todo list** to keep it on track. Todos could be written at the start and checked off as the model did work. To accomplish this, they gave Claude the `TodoWrite` tool, which would write or update Todos and display them to the user.

But they often saw Claude **forgetting what it had to do**.

As models improved, they not only did not need to be reminded of the Todo List but could find it **limiting**. Being sent reminders made Claude think it had to **stick to the list instead of modifying it**. The system instructions that were meant to help were actually constraining the agent's planning flexibility.

The team replaced `TodoWrite` with the **Task Tool**. Whereas Todos were about keeping the model on track, **Tasks were more about helping agents communicate with each other**. Tasks could include dependencies, share updates across subagents, and the model could alter and delete them.

> [!tip] Key Insight
> As model capabilities increase, the tools that models once needed might now be **constraining** them. It's important to constantly revisit previous assumptions on what tools are needed.

## Lesson 3: Letting Agents Build Their Own Context

Rather than loading all potentially useful information upfront (the old **RAG pattern** of retrieving documents before the first prompt), production agents should **discover information as needed** through tool calls.

Claude Code exemplifies this — it doesn't load all files in a directory into context at startup. Instead, it tells the model which directory it's in and provides **file listing tools**, letting Claude read files only when necessary. Giving Claude search tools enabled it to **actively gather information**, and this approach scales better as model capabilities increase.

## Lesson 4: Progressive Disclosure

When the team wanted to expand what Claude could do, they often **didn't add new tools at all**. Instead, they used **progressive disclosure**: skill files that reference other files, letting the agent recursively discover its own context across several layers. More capability, zero new tools added.

The **Guide Subagent** is a concrete example of this pattern. Instead of cluttering the system prompt with documentation about every feature, they created a specialized subagent — a form of progressive disclosure — that Claude could invoke when it needed to answer questions about documentation. This kept the main context lean while still making all information accessible.

## Lesson 5: Tool Design Is Both Art and Science

> [!quote] Core Takeaway
> Designing the tools for your models is as much an **art** as it is a **science**.

The article emphasizes six design principles:

1. **Match tools to capabilities** — Tools should align with what the model can actually do, not what you wish it could do.
2. **Prefer specialized over all-purpose tools** — A dedicated `AskUserQuestion` tool worked better than trying to embed questions in other tools.
3. **Use progressive disclosure** — Let agents discover context incrementally rather than front-loading everything.
4. **Enable active context-building** — Give agents the ability to search and explore, rather than pre-loading information.
5. **Observe outputs continuously** — The reliable path involves examining model outputs and identifying performance gaps through observation.
6. **Keep tool sets lean** — Claude Code uses approximately **20 tools**, not hundreds. Simpler, more versatile tools consistently outperform extensive catalogs of narrow instruments.

Apple's **CodeAct** research independently confirmed this finding: a single code execution primitive outperformed specialized tool suites by up to 20% on complex assignments.

## Conclusion

Agent tooling must mature alongside model capabilities, sometimes through **elimination** rather than addition. Conventional agent development adds tools when problems emerge. Claude Code's trajectory suggests the opposite approach — sometimes removing or simplifying tools leads to better outcomes.

The key is to **pay attention to what works** for the model. Over time, you start to think the way the agent thinks. You learn to see like an agent.

---

## Related Documents

- [[Lessons from Building Claude Code - Seeing Like an Agent (Chinese Translation)|中文译文]]
- Reference: [Anup.io Analysis](https://www.anup.io/how-the-claude-code-team-designs-agent-tools/)
- Reference: [Efficient Coder Analysis](https://www.xugj520.cn/en/archives/ai-agent-tool-design-claude-code.html)

---
