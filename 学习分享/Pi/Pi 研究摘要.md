---
title: Pi 研究摘要
date: 2026-04-22
tags:
  - AI学习
  - agent
  - harness
aliases:
  - pi-coding-agent
  - pi.dev研究报告
  - pi-mono
concepts:
  - "[[Agent Skills渐进式披露]]"
  - "[[Agent会话树模型]]"
  - "[[Pi Coding Agent]]"
  - "[[Steering vs Follow-up消息队列]]"
  - "[[框架-运行时-驾驭系统三层架构]]"
  - "[[驾驭工程]]"
---

# Pi Coding Agent 研究摘要

> [!abstract] 文档定位
> 基于 pi.dev 官方站点与 GitHub `badlogic/pi-mono` 仓库的结构化研究摘要。
> 用于 AI 交易决策助手项目以及内部 Agent Harness 的选型参考，重点对比 Pi 与 [[DeepAgents 研究摘要|DeepAgents]]、[[Harness Engineering 研究报告|Claude Code / Claude Agent SDK]]、Codex CLI 的设计哲学差异。

> 原始资料：[[原始资料/00-资料索引|资料索引]]
> 抓取日期：2026-04-22
> 项目主页：https://pi.dev/
> 源码：https://github.com/badlogic/pi-mono （作者：Mario Zechner / Earendil Inc.，MIT License）

---

## 一、Pi 是什么

Pi（全称 **pi-coding-agent**）是一个 **极简、可扩展的终端编码 Agent Harness**，作者一句话定位：

> "There are many coding agents, but this one is mine."
> "Pi is a minimal terminal coding harness. Adapt pi to your workflows, not the other way around."

与 DeepAgents "batteries-included" 的思路相反，Pi 主动选择了 **"最小内核 + 激进可扩展"** 的路线：凡是其他 Agent 把它做成"内置特性"的能力（MCP、子代理、Plan Mode、权限弹窗、Todo、后台 Bash……），在 Pi 里都被**刻意排除**，转而留给用户自己写扩展或装社区包。

在我们熟悉的 **Framework / Runtime / Harness 三层模型** 里，Pi 是一个 **只做 Harness** 的产品，并且把 Harness 里所有"意见"都抠到最小：

| 层级 | 定义 | 对应产品 |
|------|------|---------|
| Framework | 核心抽象、心智模型 | LangChain / pi-ai |
| Runtime | 执行、流式、状态管理 | LangGraph / pi-agent-core |
| **Harness（最小内核）** | 只提供会话、模型路由、工具调用三件事 | **pi-coding-agent** |
| Harness（意见化） | Batteries-included | DeepAgents / Claude Code |

可以认为：**DeepAgents 是"全家桶"的极端，Pi 是"最小内核"的极端**——两者代表了当前 Agent Harness 设计的两条对立路径。

---

## 二、核心能力

### 2.1 四种运行模式（Integration Modes）

Pi 把"Agent 如何被调用"显式拆成四种平行入口，这是它最容易被忽略但极重要的设计：

| 模式 | 命令示例 | 用途 |
|------|----------|------|
| **Interactive TUI** | `pi` | 终端交互式会话（默认） |
| **Print / JSON** | `pi -p "query" --mode json` | 脚本调用，结构化输出 |
| **RPC Protocol** | RPC 端点 | 非 Node 语言（Python / Go）集成 |
| **Embedded SDK** | TypeScript API | 嵌入其他应用 |

对比意义：Claude Code 本质只有 TUI + headless 两种，Pi 把 **RPC + SDK** 也提到了一等公民位置，意味着 Pi 更像一个"Agent 运行时库"而非单一 CLI。

### 2.2 Provider & Model 路由

- 原生支持 **15+ Provider**：Anthropic / OpenAI / Google / Azure / Bedrock / Mistral / Groq 等
- **会话中途切换模型**，并可预设"收藏夹"循环切换
- 由 `@mariozechner/pi-ai` 子包实现统一多 Provider LLM API

### 2.3 会话作为树（Session Tree）

这是 Pi 在会话设计上最独特的地方：

> "Sessions are stored as trees. Use `/tree` to navigate to any previous point and continue from there."

- 会话不是线性历史，而是**可分支的树**
- `/tree` 命令跳到任意历史节点，从该点重新分叉继续
- `/export` 导出为 HTML
- `/share` 发布到 GitHub Gist

**设计意义**：传统 Agent 会话一旦"走偏"就只能重新开始或 rollback；Pi 让每一次"走偏"都自然地成为分支，符合 **探索式编码** 的实际工作流。类似 Git 的分支模型迁移到了 Agent 对话。

### 2.4 消息队列（Message Queuing）

Agent 还在工作时，用户可以：
- `Enter` 提交 **steering message**（打断并调整方向）
- `Alt+Enter` 提交 **follow-up**（排队等 Agent 做完再说）

对比 Claude Code 必须等当前轮结束才能输入下一条，这个"排队 + 转向"的二分设计非常细腻。

### 2.5 上下文工程（Context Engineering）

Pi 的上下文机制与 DeepAgents / Claude Code 高度一致（说明 **AGENTS.md 规范已成事实标准**）：

```
AGENTS.md            项目级指令，始终加载
SYSTEM.md            自定义 system prompt
Skills               按需加载的能力包（渐进式披露）
Prompt Templates     可复用的 Markdown 模板
Auto-compaction      老消息自动压缩
Dynamic Context      通过扩展注入（RAG / 长期记忆）
```

注意：**长期记忆、RAG 这些能力不在内核里**，而是作为扩展点暴露给用户或社区包去实现。这与 DeepAgents 内置 StoreBackend 形成鲜明对比。

### 2.6 扩展系统（Extensions）

> "Features that other agents bake in, you can build yourself."

TypeScript 模块形式的扩展，可访问：
- **Tools**：工具注册
- **Commands**：自定义 `/slash` 命令
- **Keybindings**：快捷键
- **Events**：会话生命周期事件
- **TUI**：终端 UI 渲染

官方文档给出了 **50+ 扩展示例**，涵盖：
- Sub-agents（作者刻意不做成内置，让你自己写）
- Plan Mode
- Permission gates / Path protection
- SSH execution
- Sandboxing

### 2.7 包生态（Packages）

- 扩展、Skills、Prompt 模板、主题均可打成 **Package**
- 发布渠道：**npm** 或 **git 仓库**
- 识别约定：npm 包用 `pi-package` 关键字
- 安装命令：

```bash
pi install npm:@foo/pi-tools
pi install git:github.com/badlogic/pi-doom
pi -e git:github.com/user/repo    # 临时加载
```

pi.dev/packages 页面提供 4 类过滤：`extension` / `skill` / `theme` / `prompt`。

---

## 三、Monorepo 架构（pi-mono）

Pi 并非单一 CLI，而是**一整套 Agent 构件**：

| Package | 职责 |
|---------|------|
| `@mariozechner/pi-ai` | 多 Provider 统一 LLM API |
| `@mariozechner/pi-agent-core` | Agent 运行时（工具调用 + 状态管理） |
| `@mariozechner/pi-coding-agent` | 我们讨论的 **pi CLI** 本体 |
| `@mariozechner/pi-tui` | 终端 UI 库（差分渲染） |
| `@mariozechner/pi-web-ui` | Web Chat 组件 |
| `@mariozechner/pi-mom` | Slack Bot，把消息转给 pi 执行 |
| `@mariozechner/pi-pods` | vLLM 在 GPU Pod 上的部署 CLI |

**架构价值**：每一层都可单独使用——你可以只要 `pi-ai` 做多模型路由，或者只要 `pi-tui` 做差分渲染 TUI，这比 Claude Code / Codex 的"整体交付"更模块化。

---

## 四、与同类 Harness 的对比

| 维度 | **Pi** | DeepAgents | Claude Code / Agent SDK | Codex CLI |
|------|--------|-----------|------------------------|-----------|
| **设计哲学** | 最小内核 + 激进扩展 | Batteries-included | Opinionated 工作流 | Opinionated 工作流 |
| **模型支持** | 15+ Provider | 100+ Provider | Claude 系列 | OpenAI 系列 |
| **语言** | TypeScript | Python + TS | Python + TS | TypeScript |
| **会话模型** | **树形 + 分支** | 线性 | 线性 | 线性 |
| **消息队列** | **steering + follow-up** | ❌ | 仅 follow-up | ❌ |
| **运行模式** | TUI / print / RPC / SDK | SDK + Server | TUI / headless | TUI |
| **内置子代理** | ❌（扩展实现） | ✅ | ❌（SDK 可用） | ❌ |
| **内置 Plan Mode** | ❌（扩展实现） | ✅ | ✅ | ❌ |
| **内置 Todo** | ❌（扩展实现） | ✅ | ✅ | ❌ |
| **MCP 支持** | ❌（主动排除） | ✅ | ✅ | ✅ |
| **虚拟文件系统** | ❌ | ✅ 可插拔后端 | ❌ | ❌ |
| **长期记忆** | 扩展点 | ✅ 内置 Store | ❌ | ❌ |
| **权限/HITL** | 扩展实现 | ✅ per-tool | ✅ 模式 | ✅ 模式 |
| **Skill 系统** | ✅ Agent Skills | ✅ Agent Skills | ✅ Agent Skills | ❌ |
| **包生态** | ✅ npm / git | ❌ | ❌（内置 plugin） | ❌ |
| **许可证** | MIT | MIT | MIT（CLI 专有） | Apache-2.0 |

### Pi 的独特价值

1. **极简内核**：核心代码量极小，易审计、易理解——对"Agent 到底在做什么"有洁癖的人天然偏爱
2. **会话树**：从根本上改变"一次会话只能走一条路"的限制
3. **消息队列双模**：steering / follow-up 的交互粒度更细
4. **四种集成模式平权**：不歧视脚本场景和嵌入场景
5. **包生态自由度**：用 npm / git 而非中心化的 Marketplace

### Pi 的取舍代价

- **开箱不即用**：想要子代理、Plan Mode、MCP 都得自己装包或写扩展
- **社区规模小**：相对 Claude Code / DeepAgents 生态仍处早期
- **TypeScript-only**：扩展必须写 TS（跨语言只能用 RPC 模式，体验有折扣）
- **无官方长期记忆 / 沙箱**：生产场景需自建

---

## 五、设计哲学：为什么"刻意排除"

Pi 的 Philosophy 页面列出了**主动不做**的功能：

> MCP / sub-agents / permission popups / plan mode / built-in to-dos / background bash

作者给出的理由是：**"Pi is aggressively extensible so it doesn't have to dictate your workflow."**

这与我们在 [[Harness Engineering 研究报告|Harness Engineering 方法论]] 中强调的 **"Harness 是工作流的表达而非技术栈"** 相通——但 Pi 走得更极端：**连 Harness 本身的工作流都不预设**，让用户从最小原语开始组合。

这种路线的风险与收益：

| 收益 | 风险 |
|------|------|
| 任何工作流都能"长"出来，不用对抗默认值 | 用户需有能力自建工作流 |
| 核心代码可审计、可信度高 | 团队协作成本高（每个工程师装的扩展不同） |
| 扩展点定义清晰，无"底层魔法" | 社区分裂，缺少共识最佳实践 |

**适合场景**：个人资深工程师、小型技术团队、需要深度定制的研究型项目。
**不适合场景**：强调统一体验的企业团队、产品型 Agent（如 AI 交易决策助手面向 C 端用户）。

---

## 六、对我们项目的启发

虽然 Pi 本身作为"产品型 Agent 底座"不适合 **AI 交易决策助手**（我们需要确定性工作流、HITL、长期记忆），但它在几个设计点上值得借鉴：

### 6.1 会话树模型

- 复杂多条件方案探索（如多维度筛选、比价、改期/变更等）天然是"分支式"（改日期、改条件、改方案组合）
- 当前线性会话模型丢失了"回到上一个分叉点"的能力
- 可以在 DeepAgents 的 `Checkpointer` 基础上，暴露类似 `/tree` 的分支切换命令给用户
- 映射：[[DeepAgents 研究摘要#2.3 虚拟文件系统（Pluggable Backends）]] 里 `CompositeBackend` 的 `/sessions/` 路径就是一个天然的树形存储锚点

### 6.2 Steering vs Follow-up 的显式区分

- 当前 Chat UI 所有输入都被当作 follow-up，但用户其实经常想"打断 Agent 换方向"
- 可以在前端交互上增加 **"立即插入"** 按钮（steering，中断当前工具调用）vs **"排队等下一轮"** 按钮（follow-up）
- 对应到内部 AI 助手 Harness 工程方案：`create_order` HITL 中断后，如果用户选"reject + 新方向"，本质就是一次 steering

### 6.3 四种运行模式的平权

- 交易 Agent 不仅要服务 Web 用户，还要能被**运营后台脚本**（批量评估、回测）、**外部系统**（CRM 触发回访）调用
- Pi 的 TUI / print / RPC / SDK 四模式对应我们的 Web UI / 脚本模式 / HTTP API / Python SDK
- 建议从 Day 1 就把这四个出口设计成平权接口，而不是"Web 优先，其他后补"

### 6.4 Package 发布机制

- 交易领域的 `domain-rules` / `pricing-strategy` / `domain-knowledge` Skills 如果要跨团队复用（比如其他业务线团队）
- 可借鉴 `pi-package` 的 npm 关键字约定 + `pi install` 机制，避免自建 Marketplace

### 6.5 反向启示：我们不走 Pi 的路

Pi 的"刻意排除"在交易场景是**负面的**——我们需要：
- **内置 HITL**：下单前必须人工确认
- **内置长期记忆**：跨会话记住用户偏好（偏好属性、品牌偏好）
- **内置 Grounding 校验**：输出必须可溯源到工具结果
- **内置审计**：合规要求所有工具调用可回放

所以我们的方案仍应选 **DeepAgents 路线**（见内部 AI 助手 Harness 工程方案），Pi 仅作为**思想参考**而非技术栈候选。

---

## 七、快速上手

```bash
# 安装
npm install -g @mariozechner/pi-coding-agent

# 交互模式
pi

# 脚本模式
pi -p "重构这个函数" --mode json

# 安装社区扩展
pi install npm:@foo/pi-tools
pi install git:github.com/badlogic/pi-doom

# 临时加载扩展（不安装）
pi -e git:github.com/user/repo
```

常用斜杠命令：

| 命令 | 作用 |
|------|------|
| `/tree` | 导航会话树，切换到任意历史节点 |
| `/export` | 导出会话为 HTML |
| `/share` | 发布到 GitHub Gist |
| `/install` | 安装包 |

项目级配置文件：
- `AGENTS.md`：项目指令（始终加载）
- `SYSTEM.md`：自定义 system prompt

---

## Related Documents

- [[原始资料/00-资料索引|Pi 资料索引]]
- [[DeepAgents 研究摘要]]
- [[Harness Engineering 研究报告]]
- 内部 AI 助手 Harness 工程方案（未随库迁移）

---
