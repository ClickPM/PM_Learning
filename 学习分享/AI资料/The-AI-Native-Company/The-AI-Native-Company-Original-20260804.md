---
title: "The AI-Native Company: When One Person Can Manage an Entire Workforce of Agents"
author: Garry Tan
date: 2026-08-04
source: https://articles.zsxq.com/id_e8tjuw23wodx.html
company: other
tags:
  - AI学习
  - agent
  - prompt-caching
concepts:
  - "[[AI原生公司]]"
---

> [!info] 原文信息
> - **标题**：The AI-Native Company: When One Person Can Manage an Entire Workforce of Agents
> - **讲者**：Garry Tan（Y Combinator）
> - **整理转载**：雷哥AI 解决方案（知识星球），原标题《The AI-Native Company 比较靠谱的落地方式》
> - **原视频**：[youtube.com/watch?v=eBUyTS7SzV4](https://www.youtube.com/watch?v=eBUyTS7SzV4)
> - **转载出处**：[articles.zsxq.com](https://articles.zsxq.com/id_e8tjuw23wodx.html)
> - **抓取日期**：2026-08-04
> - **中文概要**：[[The-AI-Native-Company/The-AI-Native-Company-Chinese-20260804|AI 原生公司：一个人如何管理一支 Agent 队伍]]

%% 本文即完整正文（已校对）；剔除了原剪藏文末的星球入群二维码（base64 图片）与推广文案。原始剪藏 `Raws/The AI-Native Company 比较靠谱的落地方式.md` 已于 2026-08-05 删除（正文已全量收录至此，可从 git 历史恢复）。 %%

# The AI-Native Company: When One Person Can Manage an Entire Workforce of Agents

The real promise of AI is not simply that it helps people write code faster. It gives individuals and organizations a chance to redesign the basic structure of work. Tasks that once required hundreds—or even thousands—of people may increasingly be completed by one person directing a coordinated workforce of AI agents.

This is not a metaphor for some distant future. It is an operating model that is already beginning to emerge. The important question is no longer merely, "What can AI help me do?" It is this: What would a company look like if it were designed around AI from its first day?

## From Higher Productivity to a New Way of Working

In 2013, while serving as a partner at Y Combinator, the speaker was also building YC's internal social network. He estimates that, at full effort, he produced about 14 usable lines of logical code per day. Once comments, scaffolding, and repetitive material were removed, that level of output was fairly normal for a software engineer at the time.

Today, despite running YC full-time and spending fewer hours coding, he estimates that his output has increased by roughly 400 times. Lines of code are obviously an imperfect measure of productivity. AI-generated code can be verbose, and much of it may be scaffolding. Even after applying an extremely harsh discount, however, the increase could still be eightfold. Under a more moderate estimate, it could be dozens of times higher than before.

The exact number—whether 8x, 80x, or 400x—is not the most important point. What matters is that someone achieving a 2x improvement and someone achieving a 100x improvement may be using the same model, with the same weights, context window, and API. The difference does not lie primarily in the model. It lies in how the work is wired together.

YC has seen the same pattern among its startups. In its Winter 2025 batch, roughly a quarter of the companies had codebases that were 95 percent AI-generated. That fact alone does not prove that AI-generated code caused their growth. What YC has observed, however, is that its fastest-growing founders do not treat AI as autocomplete. They treat it as a workforce—one that can be assigned, trained, evaluated, and improved.

The companies bending the growth curve are not simply using better tools. They have designed the work differently.

## Skill Files as Employees, Routing Rules as Management

Once AI is understood as a workforce, many ideas from agent engineering begin to resemble familiar parts of an organization.

- A skill file is like an employee. It defines one capability and explains a specific job clearly enough for that job to be performed.
- A resolver or routing table is like an org chart. When a task arrives, it determines who should handle it, which resources should be used, and where the work should go next.
- Filing and execution rules are the company's internal processes. They specify what information should be loaded and what procedure should be followed in each situation.
- Trigger tests and evaluations are performance reviews. They verify that tasks are routed correctly and that each skill actually produces the intended result.

Historically, building an organization meant hiring people, assigning roles, documenting procedures, training teams, and managing their performance. A significant part of that structure can now be encoded in Markdown files and software.

When someone sits down with Claude Code, Codex, or another agentic system, they are no longer merely writing software. They are hiring, training, and managing a workforce made of instructions, skills, tools, and context.

An AI-native company, therefore, is not a conventional company with an AI feature bolted onto its existing workflow. It is designed from the beginning to encode much of its work in reusable skills. Agents execute those skills across engineering, sales, support, operations, and finance. Engineers maintain the skill system and take responsibility for the work that agents cannot yet complete reliably on their own.

This new model is already producing unusual levels of revenue per employee. The talk cites Emergent, an AI application builder, which reportedly went from public launch to nine figures in annual recurring revenue in eight months. When it crossed $15 million in ARR, it had only 15 employees. Retell AI reportedly reached about $60 million with a team of approximately 40.

Regardless of how those figures change over time, the direction is clear: companies built natively around AI can achieve a level of output per person that was previously extremely rare.

The transformation is not limited to engineers. As YC becomes more AI-native, people in media, events, and finance are also building skill files and scheduled jobs. One finance employee who had never considered herself a programmer consolidated roughly one hundred Excel workbooks into a single internal application. She did not become a conventional software developer. She became a manager of agents.

That is the larger opportunity. The goal is not merely to create a few 400x engineers. It is to build an organization in which everyone can operate with radically greater leverage.

## Put Computation in the Right Place

Building such a system requires a clear distinction between two very different kinds of computation.

The first takes place in latent space: the domain of the large language model. Models are useful for taste, judgment, semantic understanding, and interpreting what a person means when they express a vague request. These tasks are inherently nondeterministic. The model performs the reasoning, while prompts, rules, and skill files steer its behavior.

The second takes place in deterministic space: the domain of conventional software. Data storage, exact calculations, state management, constraint checking, and repeatable logic belong in code, databases, and other reliable systems.

Many failures in AI applications occur because a task is placed on the wrong side of this boundary.

Consider a problem YC faced while planning an event. Suppose 800 attendees must be seated so that the people to the left and right of each person are especially valuable for them to meet. A language model can understand each attendee's background, interests, and potential connections. That is a latent-space problem. But the coordinates, occupancy status, and constraints of 800 seats should not exist only inside the model's context window. They belong in a deterministic program.

The strongest architecture does not ask the model to do everything. It asks the model to understand like a human and the software to calculate like a machine.

## A Company Is Not Three Books. It Is a Library.

Human working memory is remarkably limited. The classic "seven, plus or minus two" observation in cognitive psychology describes how few units of information people can hold in mind at once. Checklists, org charts, filing cabinets, and management systems are all, in one sense, external prosthetics for that limitation.

An AI agent can hold as many as a million tokens in context—roughly a thousand pages. One way to explain this is to imagine an agent keeping three *Harry Potter* books open at the same time, locating a small detail anywhere in them, and synthesizing information across all three within seconds. Compared with a human mind juggling a handful of items, this is already a radically different operating regime.

Yet three books are simultaneously a great deal and very little. A real company is not three books. It is a library containing every email, meeting, decision, rationale, customer conversation, project record, and postmortem in its history.

The question that determines whether an agent behaves like a genius or a goldfish is therefore not whether the library contains the right information. It is who decides which three books should be open on the desk for the task at hand.

That is the essence of context engineering.

A "company brain" is the library plus the librarian. Retrieval-augmented generation is only the underlying primitive. The difficult questions surround it:

- What information is worth recording in the first place?
- How should it be enriched, labeled, and linked?
- What belongs in frequently accessed hot memory, and what should remain in cold storage?
- Who decides what is true when two facts conflict?
- How are outdated, incorrect, or duplicated records identified and removed?

Retrieval itself is relatively easy. Building something worth retrieving from is the real product.

## From Assistant to Colleague

The speaker calls his own knowledge system GBrain. It acts as a retrieval and context layer for agents, deciding which parts of a large personal or organizational archive should be loaded for a particular task.

His personal system began with the equivalent of a room full of books. It has since grown to approximately 220,000 pages, generated largely by agents from email, meetings, two decades of notes, and accumulated personal experience.

When a founder sends him an email about a crisis, his agent can retrieve every relevant previous conversation, identify portfolio companies that encountered similar problems, and surface what actually worked for them—all before he has finished reading the new message. The agent performs its task with access to what he already knows.

That is the difference between an assistant and a colleague. An assistant responds to an isolated request. A colleague understands the history surrounding it.

Company brains also have serious failure modes. A knowledge base that nobody curates soon becomes a garbage dump with excellent search. The system may surface an outdated fact with complete confidence. A bad skill file may encode a bad process and repeat it indefinitely. Conflicting information may make outputs impossible to trust or audit.

The essential capability is therefore not memory alone, but memory plus hygiene. Every fact should have provenance. New information should trigger checks when it conflicts with existing knowledge. A librarian—part human, part agent—must continually prune, merge, correct, and reorganize the collection.

Treat the company brain as production infrastructure and its value will compound. Treat it as a dumping ground and it will produce an agent that is confidently wrong in ways no one can trace.

## Never Do One-Off Work

An AI-native organization becomes more capable through a simple but demanding discipline: never do one-off work.

The first time an agent performs a task, its output may resemble the work of an inexperienced intern. A person can critique it, request revisions, and guide it toward a satisfactory result. But once the result is good, the task is still not complete. The final step is to "skillify" it: turn the successful process into a reusable skill containing the instructions, judgment criteria, required context, tool usage, and known failure cases.

If the same task must be explained from the beginning a second time, the first attempt failed to create an organizational asset.

An organization that continually converts experience into skills becomes smarter after every task. One that does not will wake up every morning with amnesia, regardless of how capable its underlying model may be.

Model quality is rented. It changes with vendors, versions, prices, and access. A company's own memory, procedures, and accumulated context are assets it can own.

## The Shape of an AI-Native Company

A company built from scratch today can adopt a structure very different from that of a conventional business:

- Keep the core team small and enable every person to direct agents.
- Create clear, testable, and continuously improved skill files for recurring work.
- Keep founders close to the code, the product, and frontline information.
- Build a company brain so knowledge begins compounding in the first week.
- Combine a rich library with an active librarian that selects the right context for every task.
- Separate latent-space judgment from deterministic computation.
- Convert every valuable completed task into a reusable organizational capability.

The specific tools are secondary. The same principles can be applied with OpenClaw, Codex, or another agent framework. What matters is treating skills like employees, the knowledge base like institutional memory, and context management as a fundamental part of the work.

## Abundance Is Shipped Software

Many people respond to AI by asking what will happen to existing jobs. The concern is understandable, but a narrow focus on replacement overlooks the other half of the picture: individuals can now access knowledge and execution capacity that once belonged only to large institutions.

The speaker describes a friend whose son has a rare form of epilepsy. To understand the condition, the father assembled a repository of 80,000 Markdown files—a knowledge system devoted to one child. He pushed himself toward the frontier of what humanity knows about that specific illness without a laboratory, a grant, or institutional permission. He had a laptop, a library, and a librarian capable of finding the right material.

This is not a sentimental side story. It is the same architecture described throughout the talk: a library, a librarian, and the right three books opened at the right moment—directed toward what someone loves most.

People have long looked at difficult problems and said, "I wish I could hire that expert," "This codebase is too broken to fix," "This archive is too large to read," or "This dataset is too messy to clean." We are entering a world in which many of those judgments are no longer valid.

The purpose of an AI-native company is not merely to do more work with fewer employees. Its deeper purpose is to make projects possible that could never begin before because the cost, scale, or expertise required was out of reach.

Abundance is not a policy paper. It is shipped software.

What we need to build is not only the AI-native company itself, but also the layer beneath it: memory, context, skills, and a compounding library that makes every future task easier than the last.

For the first time, we may truly be able to boil the ocean.

---

## Related Documents

- 中文概要：[[The-AI-Native-Company/The-AI-Native-Company-Chinese-20260804|AI 原生公司：一个人如何管理一支 Agent 队伍]]
- [[Running-an-AI-native-engineering-org/Running-an-AI-native-engineering-org-Original-20260603|Running an AI-native engineering org (Anthropic)]]
- [[学习分享/AI资料/AI技术博客索引|AI 技术博客索引]]

---
