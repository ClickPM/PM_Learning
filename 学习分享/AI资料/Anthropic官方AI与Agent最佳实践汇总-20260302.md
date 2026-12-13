---
title: Anthropic 官方 AI、Agent 与 Claude Code 最佳实践汇总
date: 2026-03-02
tags:
  - AI学习
  - agent
  - claude-code
status: published
concepts:
  - "[[AI时代产品管理方法论]]"
  - "[[Agent编排模式]]"
  - "[[上下文工程]]"
  - "[[子代理架构]]"
  - "[[工具面设计]]"
  - "[[指令层设计]]"
  - "[[长时间运行Agent Harness]]"
---

# Anthropic 官方 AI、Agent 与 Claude Code 最佳实践汇总

> [!abstract] 概述
> 本文汇总了 Anthropic 官方发布的关于 AI Agent 构建、Claude Code 使用、提示词工程、多智能体系统等方面的最佳实践与经验。所有内容均来源于 Anthropic 官方博客、工程文档和研究论文，整理于 2026 年 3 月。

---

## 一、构建高效 AI Agent（Building Effective Agents）

> [!info] 来源
> [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — Anthropic Research

### 1.1 核心理念：简单优先

Anthropic 强调，最成功的 Agent 实现并非使用复杂框架或专用库，而是**使用简单、可组合的模式（simple, composable patterns）**。

> **关键原则：** 从最简单的方案入手，仅在确有必要时才增加复杂性。很多应用通过优化单次 LLM 调用（配合检索和上下文示例）就能解决问题。

### 1.2 Workflow vs Agent 的区别

| 概念 | 定义 | 适用场景 |
|------|------|----------|
| **Workflow（工作流）** | LLM 和工具通过**预定义代码路径**编排 | 任务可预测分解、需要一致性表现 |
| **Agent（智能体）** | LLM **动态指导自身流程**和工具使用 | 开放式问题、不可预测的步骤需求 |

### 1.3 六大架构模式

#### 模式一：增强型 LLM（Augmented LLM）

基础构建块，将 LLM 与检索、工具和记忆能力结合。模型主动生成搜索查询、选择工具、决定信息保留。

#### 模式二：提示链（Prompt Chaining）

将任务分解为**顺序步骤**，每次 LLM 调用处理上一步的输出。包含编程化"门控"来验证进度。

**适用场景：** 可分解为固定子任务的任务
**示例：** 先生成营销文案，再翻译；先验证文档大纲，再撰写全文

#### 模式三：路由（Routing）

对输入进行分类，引导到专门的下游任务，实现关注点分离。

**示例：** 客服查询分类 — 简单问题路由到成本低效的模型，复杂问题路由到能力强的模型

#### 模式四：并行化（Parallelization）

两种变体：
- **分段（Sectioning）：** 独立子任务并行执行以提高速度
- **投票（Voting）：** 同一任务多次执行以获取多样化视角

**示例：** 护栏实现（独立模型筛查不当内容）、代码漏洞审查（多重提示）

#### 模式五：编排者-工作者（Orchestrator-Workers）

中央 LLM 动态分解任务并委托给工作者 LLM，然后综合结果。与并行化的区别在于灵活性 — 子任务不是预定义的，而是根据上下文确定的。

**示例：** 跨多个文件的代码修改、多源信息收集与分析

#### 模式六：评估者-优化者（Evaluator-Optimizer）

一个 LLM 生成响应，另一个在循环中提供迭代反馈。

**示例：** 文学翻译中的细微差别捕捉、需要多轮分析的复杂搜索

### 1.4 Agent 设计的关键要素

> [!tip] Agent 工具设计最佳实践
> - 像写优秀文档字符串一样写工具定义 — "就像给团队中的初级开发者写的文档"
> - 确保参数名称和描述清晰明了
> - 包含使用示例、边界情况和边界定义
> - 应用"防错（poka-yoke）"原则 — 修改参数以防止错误
> - **真实案例：** Anthropic 在 SWE-bench 中将文件路径规格改为要求绝对路径，消除了 Agent 在根目录外工作时的错误

---

## 二、为 Agent 编写工具（Writing Tools for Agents）

> [!info] 来源
> [Writing Tools for Agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — Anthropic Engineering

### 2.1 五大工具设计原则

#### 原则一：选择正确的工具

不是所有工具都能提升 Agent 性能。应聚焦于**高影响力的工作流**。Agent 有有限的上下文窗口，使工具**执行聚合操作**比暴露底层 API 更有效。

> **示例：** 实现 `search_contacts` 而非 `list_contacts`；用一个 `schedule_event` 工具处理可用性检查和预订，而非分开的 `list_users` 和 `create_event`

#### 原则二：工具命名空间

使用前缀或后缀命名帮助 Agent 区分大量工具：`asana_search` vs `jira_search`，或 `asana_projects_search` vs `asana_users_search`

#### 原则三：有意义的响应上下文

优先返回**语义标识符**而非技术标识符。用 `name`、`file_type` 代替 `uuid`、`mime_type`。实现 `response_format` 枚举参数允许 Agent 请求"简洁"（72 tokens）或"详细"（206 tokens）响应。

#### 原则四：Token 效率

实现分页、过滤、范围选择和截断，并设置合理默认值。错误信息要提供**可操作的指导**而非晦涩代码。

> **反面：** "Invalid parameter"
> **正面：** "Expected `user_id` (integer). Received: string. Example: `user_id=12345`"

#### 原则五：工具描述的提示词工程

工具描述会被加载到 Agent 上下文中，并强烈影响行为。像给新员工做培训一样编写，使隐含知识显性化。

### 2.2 评估驱动的开发流程

1. **生成真实任务** — 组合多步骤场景
2. **创建验证器** — 使用字符串比较或 Claude-as-judge
3. **程序化运行** — 交替 LLM 和工具调用
4. **收集指标** — 不仅是准确率，还包括运行时间、token 消耗、工具错误率
5. **综合分析** — 审查 Agent 推理过程，阅读原始记录

---

## 三、高效的上下文工程（Context Engineering）

> [!info] 来源
> [Effective Context Engineering for AI Agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — Anthropic Engineering

### 3.1 什么是上下文工程

**提示词工程（Prompt Engineering）** 聚焦于制作有效的指令，特别是系统提示。**上下文工程（Context Engineering）** 扩展到管理推理期间的**所有 token**，包括系统指令、工具、MCP、外部数据、消息历史等。

> **核心问题：** "什么配置的上下文最有可能产生模型的期望行为？"

### 3.2 为什么上下文工程重要

LLM 基于 Transformer 架构，每个 token 都关注其他所有 token，产生 n^2 的关系。随着上下文窗口增大，**召回准确率下降**（即"上下文腐蚀"）。每个加入上下文窗口的 token 都在竞争模型的注意力。

### 3.3 四大上下文管理策略

#### 策略一：在正确的高度设置系统提示

避免两个极端：
- **过于脆弱：** 复杂的硬编码逻辑
- **过于模糊：** 缺少具体行为信号的高层指导

> **最优方法：** 提供"足够具体以有效指导行为，又足够灵活"的指导

#### 策略二：Token 高效的工具设计

- 工具应自包含，有明确的用途
- 最小化功能重叠
- 参数要描述性强
- 对错误要健壮

> 如果工程师不能明确识别哪个工具适用于某种情况，Agent 也会同样困难

#### 策略三：精选示例而非穷举边界情况

提供**多样的、典型的示例**，而不是列举穷尽的边界情况。

> "示例是价值千言的图片"

#### 策略四：动态上下文检索（Just-in-Time 方法）

Agent 维护轻量级引用（文件路径、查询、链接），在运行时通过工具动态加载信息，而不是预加载所有数据。

**好处：**
- 模仿人类认知和外部组织系统
- 通过探索实现渐进式发现
- 利用元数据（文件结构、命名、时间戳）作为行为信号
- 减少无关预加载信息的 token 浪费

### 3.4 长期任务管理技术

| 技术 | 描述 | 适用场景 |
|------|------|----------|
| **压缩（Compaction）** | 接近上下文限制时总结对话历史，保留架构决策、未解决 bug 和实现细节 | 大量来回对话 |
| **结构化笔记（Structured Note-Taking）** | Agent 维护持久外部笔记记录进度、目标和策略洞察 | 迭代开发 |
| **子 Agent 架构** | 将聚焦任务委派给干净上下文窗口的专业子 Agent，主 Agent 协调 | 复杂研究 |

---

## 四、长时间运行 Agent 的有效控制（Effective Harnesses）

> [!info] 来源
> [Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Anthropic Engineering

### 4.1 核心挑战

长时间运行的 AI Agent 面临根本挑战：它们在离散会话中工作，上下文之间没有记忆。**"每个新会话都从零开始，没有之前的记忆。"**

### 4.2 两阶段解决架构

#### 第一阶段：初始化 Agent

- 创建 `init.sh` 脚本运行开发环境
- 生成 `claude-progress.txt` 文件记录工作历史
- 建立 git 仓库的基线提交
- 开发全面的功能需求列表（建议 JSON 格式）

#### 第二阶段：编码 Agent

- **入职：** 读取进度文件、git 日志和功能列表
- **验证：** 开始新工作前运行基本端到端测试
- **增量进展：** 一次处理一个功能
- **文档：** 用描述性消息提交代码并更新进度

### 4.3 常见失败模式与解决方案

| 问题 | 解决方案 |
|------|----------|
| 试图一次构建所有东西 | 结构化功能列表引导增量工作 |
| 留下未记录的进度 | Git 提交 + 进度文件创造连续性 |
| 过早声称功能完成 | 标记完成前强制端到端测试 |
| 花时间理解设置 | 预写 init.sh 消除配置开销 |

### 4.4 实用的会话流程

> [!example] 标准会话开始步骤
> 1. 检查工作目录
> 2. 审查进度文件
> 3. 阅读功能列表
> 4. 检查 git 历史
> 5. 运行开发服务器
> 6. 执行基线测试

---

## 五、多智能体研究系统（Multi-Agent Research System）

> [!info] 来源
> [How We Built Our Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) — Anthropic Engineering

### 5.1 架构概述

Anthropic 开发了一个使用**编排者-工作者模式**的多 Agent 研究系统，Lead Agent 协调并行工作的专业子 Agent。

**关键流程：**
1. LeadResearcher 思考方法并将计划持久化到内存
2. 专业子 Agent 执行独立的网络搜索
3. LeadResearcher 综合结果，决定是否需要额外研究
4. CitationAgent 处理文档以将声明归因于来源

### 5.2 性能数据

> [!success] 关键发现
> 使用 Opus 4 Lead Agent + Sonnet 4 子 Agent 的多 Agent 系统，在内部研究评估中比单 Agent Opus 4 表现提升了 **90.2%**。
>
> Token 使用量解释了 80% 的性能差异，模型选择和工具调用为次要因素。

**Token 消耗对比：**
- 单 Agent 比 Chat 多 4x token
- 多 Agent 系统比 Chat 多 15x token

### 5.3 八大提示词原则

1. **像你的 Agent 一样思考** — 构建模拟以直接理解失败模式
2. **教会委派** — 提供包含目标、格式和边界的详细任务描述
3. **根据复杂度调整努力** — 嵌入明确规则将查询难度匹配到资源分配
4. **工具设计至关重要** — "Agent-工具接口与人机接口一样关键"
5. **让 Agent 自我改进** — Claude 模型可以诊断失败并建议提示改进
6. **先广后窄** — 先用宽泛查询，逐步聚焦调查
7. **引导思维过程** — 利用扩展思维作为可控的草稿本
8. **积极并行化** — 多个子 Agent（3-5个）加并行工具调用可将研究时间缩短高达 **90%**

### 5.4 评估策略

- 从小型测试集开始（约 20 个查询），代表真实模式
- 使用 LLM-as-judge，单个提示输出 0.0-1.0 的评分
- 进行人工评估以捕获边界情况、幻觉和来源选择偏差
- **聚焦结果评估而非验证特定流程步骤**

---

## 六、Claude Code 最佳实践

> [!info] 来源
> [Best Practices for Claude Code](https://code.claude.com/docs/en/best-practices) — Claude Code 官方文档

### 6.1 核心约束：上下文窗口管理

> **大多数最佳实践基于一个约束：Claude 的上下文窗口填满很快，性能随着填满而下降。**

Claude 的上下文窗口包含整个对话，包括每条消息、读取的每个文件和每个命令输出。

### 6.2 单项最高杠杆操作：提供验证方式

> [!important] 最有效的做法
> 让 Claude 能够验证自己的工作 — 运行测试、比较截图、验证输出。没有明确的成功标准，Claude 可能产出看起来正确但实际不工作的东西。

| 策略 | 改进前 | 改进后 |
|------|--------|--------|
| 提供验证标准 | "实现一个验证邮箱地址的函数" | "写一个 validateEmail 函数。测试用例：user@example.com 为 true，invalid 为 false。实现后运行测试" |
| 视觉验证 UI 变更 | "让仪表盘更好看" | "[粘贴截图] 实现这个设计。截图结果并与原始对比。列出差异并修复" |
| 解决根本原因 | "构建失败了" | "构建失败，错误为：[粘贴错误]。修复它并验证构建成功。解决根本原因，不要抑制错误" |

### 6.3 四阶段工作流

```
探索 → 规划 → 实现 → 提交
```

1. **探索（Plan Mode）：** Claude 读取文件和回答问题，不做修改
2. **规划（Plan Mode）：** 要求 Claude 创建详细的实现计划
3. **实现（Normal Mode）：** Claude 编码并根据计划验证
4. **提交（Normal Mode）：** 要求 Claude 提交并创建 PR

> [!tip] 何时跳过规划
> 如果你能用一句话描述 diff，就跳过规划。规划在以下情况最有用：不确定方法、变更涉及多个文件、或不熟悉被修改的代码。

### 6.4 编写有效的 CLAUDE.md

CLAUDE.md 是 Claude 在每次对话开始时读取的特殊文件。包含 Bash 命令、代码风格和工作流规则。

**应该包含的内容：**
- Claude 无法猜测的 Bash 命令
- 与默认不同的代码风格规则
- 测试说明和首选测试运行器
- 仓库礼仪（分支命名、PR 约定）
- 项目特有的架构决策
- 常见陷阱或非显而易见的行为

**不应包含的内容：**
- Claude 通过阅读代码就能理解的内容
- 标准语言约定
- 详细 API 文档（改为链接到文档）
- 经常变化的信息
- 文件逐个描述

> **关键提示：** 如果 CLAUDE.md 过长，Claude 会忽略一半的内容。对每一行问："去掉这个会导致 Claude 犯错吗？" 如果不会，就删除它。

### 6.5 上下文管理策略

| 操作 | 用途 |
|------|------|
| `/clear` | 在不相关任务之间重置上下文 |
| `/compact <指令>` | 带指令压缩上下文 |
| `Esc` | 停止 Claude 当前操作，保留上下文 |
| `Esc + Esc` | 打开回退菜单，恢复之前状态 |
| `/rewind` | 回退到之前的检查点 |
| 子 Agent | 在独立上下文中探索，保持主对话干净 |

> [!warning] 常见反模式
> - **厨房水槽会话：** 一个任务中混入不相关的问题。**修复：** 任务间 `/clear`
> - **反复纠正：** 修正两次后上下文被失败尝试污染。**修复：** `/clear` 并写更好的初始提示
> - **过度规格化 CLAUDE.md：** 太长导致 Claude 忽略重要规则。**修复：** 无情精简
> - **信任-验证差距：** 看似合理但不处理边界情况。**修复：** 始终提供验证
> - **无限探索：** 不限定范围的调查。**修复：** 缩小范围或使用子 Agent

### 6.6 多会话与并行工作

**Writer/Reviewer 模式：**

| 会话 A（Writer） | 会话 B（Reviewer） |
|---|---|
| 实现 API 速率限制 | |
| | 审查速率限制实现，查找边界情况和竞争条件 |
| 根据审查反馈修复问题 | |

**批量处理模式：**

```bash
for file in $(cat files.txt); do
  claude -p "Migrate $file from React to Vue." \
    --allowedTools "Edit,Bash(git commit *)"
done
```

---

## 七、提示词工程最佳实践（Prompt Engineering）

> [!info] 来源
> [Prompting Best Practices](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices) — Claude API 官方文档

### 7.1 通用原则

#### 清晰直接

像对一个缺少上下文的新员工说话。越精确解释你想要什么，结果越好。

> **黄金法则：** 把提示词给一个对任务知之甚少的同事看。如果他们困惑，Claude 也会。

#### 提供上下文以提升表现

```
# 效果较差
NEVER use ellipses

# 效果更好
Your response will be read aloud by a text-to-speech engine,
so never use ellipses since the engine won't know how to pronounce them.
```

#### 有效使用示例

- 相关：紧密匹配实际用例
- 多样：覆盖边界情况
- 结构化：用 `<example>` 标签包裹
- 建议提供 3-5 个示例

#### 使用 XML 标签结构化提示词

```xml
<instructions>具体指令</instructions>
<context>上下文信息</context>
<input>输入数据</input>
```

### 7.2 工具使用要点

Claude 最新模型经过训练以精确遵循指令，并受益于**明确指示使用特定工具**。

```
# 效果较差（Claude 只会建议）
Can you suggest some changes to improve this function?

# 效果更好（Claude 会执行更改）
Change this function to improve its performance.
```

**优化并行工具调用：** Claude 最新模型擅长并行工具执行 — 同时运行多个搜索、一次读取多个文件、并行执行 bash 命令。

### 7.3 思维与推理

#### 自适应思维（Adaptive Thinking）

Claude Opus 4.6 使用自适应思维，动态决定何时以及思考多少。根据 `effort` 参数和查询复杂度校准思维。

> [!tip] 实用建议
> - 优先使用通用指令而非规定性步骤 — "彻底思考" 通常比手写的分步计划产生更好的推理
> - 多镜头示例与思维兼容 — 在 few-shot 示例中使用 `<thinking>` 标签展示推理模式
> - 要求 Claude 自我检查 — 附加"完成之前，根据 [测试标准] 验证你的答案"

### 7.4 Agent 系统特定建议

#### 长期推理与状态跟踪

- **使用结构化格式追踪状态数据：** 测试结果用 JSON，进度笔记用自由文本
- **使用 git 追踪状态：** Git 提供已完成工作的日志和可恢复的检查点
- **强调增量进展：** 明确要求 Claude 跟踪进度并聚焦增量工作

#### 平衡自主性与安全性

```
对于难以逆转或影响共享系统的操作，在执行前请求确认。
示例：删除文件/分支、force push、rm -rf、修改共享基础设施
```

#### 子 Agent 编排

Claude Opus 4.6 具有显著改善的原生子 Agent 编排能力，可以识别何时任务需要委派并主动执行。

> [!warning] 注意过度使用
> Opus 4.6 倾向于过多使用子 Agent。当简单的直接方法就足够时（如单个 grep 调用），添加指导来限制子 Agent 的使用。

#### 减少幻觉

```xml
<investigate_before_answering>
对未打开的代码绝不推测。如果用户引用特定文件，
你必须在回答前先阅读该文件。在回答关于代码库的问题之前，
务必先调查和阅读相关文件。
</investigate_before_answering>
```

### 7.5 Claude 4.6 迁移注意事项

1. **调整反懒惰提示：** Claude 4.6 更主动，之前为克服不足而加的强调语句现在可能导致过度触发
2. **使用自适应思维替代扩展思维：** 用 `thinking: {type: "adaptive"}` 替代手动 `budget_tokens`
3. **去除预填充响应：** Claude 4.6 不再支持最后一个 assistant turn 的预填充
4. **明确请求所需行为：** 不再依赖模型推断

---

## 八、Claude Code 技能（Skills）与插件生态

> [!info] 来源
> [The Complete Guide to Building Skills for Claude](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf) — Anthropic（2026 年 1 月 29 日发布）

### 8.1 Skills 系统

Skills 是 `.claude/skills/` 目录下的 `SKILL.md` 文件，用领域知识和可复用工作流扩展 Claude 的能力。

**关键特性：**
- Claude 在相关时自动应用
- 可通过 `/skill-name` 直接调用
- 不会膨胀每次对话（与 CLAUDE.md 不同）

### 8.2 子 Agent（Subagents）

在 `.claude/agents/` 中定义专用助手，在自己的上下文中运行，有自己的工具权限。

**适用场景：**
- 需要读取大量文件的任务
- 需要专门聚焦且不污染主对话的任务
- 安全审查、代码审查等独立工作

### 8.3 Agent Teams（多 Agent 协作）

Claude Code 的 Agent Teams 采用 **Lead Agent + Subagent** 模式：
- 主编排 Agent 理解整体任务
- 分解子任务并委派给专业子 Agent
- 维护监督、监控进度、处理协调
- 完成后综合结果

**支持的模式：** Leader、Swarm、Pipeline、Watchdog

---

## 九、关键要点速查表

> [!summary] 核心原则总结

### 构建 Agent

| 原则 | 说明 |
|------|------|
| 简单优先 | 从最简单方案开始，仅在必要时增加复杂性 |
| 选择合适模式 | Workflow 用于可预测任务，Agent 用于开放问题 |
| 工具即界面 | 像设计 UI 一样设计工具接口 |
| 透明性 | 显式展示 Agent 规划步骤 |
| 可验证性 | 给 Agent 验证自身工作的能力 |

### 上下文工程

| 原则 | 说明 |
|------|------|
| 上下文是稀缺资源 | 每个 token 都在竞争模型的注意力 |
| 即时加载 | 动态检索而非预加载所有数据 |
| 精选示例 | 少量典型示例胜过穷举边界情况 |
| 结构化笔记 | 维护外部进度文件跨越上下文窗口重置 |

### Claude Code

| 原则 | 说明 |
|------|------|
| 提供验证方式 | 测试、截图、预期输出 |
| 探索 → 规划 → 实现 | 分离研究和执行 |
| 精简 CLAUDE.md | 只包含 Claude 会犯错才需要的规则 |
| 积极管理上下文 | 频繁 `/clear`，使用子 Agent |
| 尽早纠正 | 两次修正后 `/clear` 重新开始 |

---

## 十、参考资源链接

### Anthropic 官方文章

- [Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) — Agent 架构模式与设计原则
- [Writing Tools for Agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — 工具设计五大原则
- [Effective Context Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) — 上下文工程四大策略
- [Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — 长时间运行 Agent 控制
- [Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) — 多 Agent 系统实战
- [Prompt Engineering for Business Performance](https://www.anthropic.com/news/prompt-engineering-for-business-performance) — 提示词工程商业实践

### 官方文档

- [Claude Code Best Practices](https://code.claude.com/docs/en/best-practices) — Claude Code 使用最佳实践
- [Prompting Best Practices (Claude 4)](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/claude-4-best-practices) — Claude 4.6 提示词指南
- [Prompt Engineering Overview](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview) — 提示词工程概述
- [The Complete Guide to Building Skills for Claude (PDF)](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf) — Skills 构建指南

### 社区与教程

- [Anthropic Prompt Engineering Interactive Tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial) — 交互式提示词工程教程
- [Claude Code Ultimate Guide](https://github.com/FlorianBruniaux/claude-code-ultimate-guide) — 社区综合指南

---

## Related Documents

- [[CLAUDE]] — 项目 Claude Code 配置
- [[SKILLS]] — 自定义 Skills 目录

---
