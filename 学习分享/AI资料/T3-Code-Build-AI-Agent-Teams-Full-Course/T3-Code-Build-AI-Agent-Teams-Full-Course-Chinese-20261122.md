---
title: "T3 Code 实战全教程：用全线前沿模型组建 AI 智能体团队"
type: 外部资料
domain: AI技术
status: 已完成
date: 2026-12-11
created: 2026-12-11
published: 2026-11-22
author: Codez (@0xCodez)
source_url: https://x.com/0xCodez/status/2124586834072330269
source: https://x.com/0xCodez/status/2124586834072330269
company: other
sources:
  - "[[T3-Code-Build-AI-Agent-Teams-Full-Course/T3-Code-Build-AI-Agent-Teams-Full-Course-Original-20261122]]"
provenance: ai
last_verified:
tags:
  - AI学习
  - agent
  - harness
concepts:
  - "[[Multi-Agent Orchestration]]"
related: []
---

# T3 Code 实战全教程：用全线前沿模型组建 AI 智能体团队

> [!abstract] 要点速览
> - **控制平面取代人工搬运**：T3 Code 并非大模型本身，而是运行在本地的智能体控制平面（control plane），统一纳管 Claude Code、Codex、Antigravity、Grok Build 等原生运行框架（agent harness），提供共享会话线程、Git 工作树（worktree）、权限控制、移动端遥控与内置 MCP 服务。
> - **按模型特长分工编队**：由 Fable 5.2（High 推理强度）担任技术主程负责写 `SPEC.md` 与拆解任务，Opus 5.5 担任并行开发执行者，GPT-6.2 Astra 跨模型家族只读测试找 Bug，Gemini 4 Neon 专职文档与文案，再加云端常驻的 Grok Bot 充当 7×24 小时调度员。
> - **工程护栏防止并行失控**：单主干只留一名写入者，并行任务一律隔离在独立 Git worktree 中；按角色收紧权限模式（禁用默认 Full access，评审与外部调度保持 Supervised）；给 MCP 服务器“瘦身”，避免多会话并发撑爆内存与进程数。
> - **标准化交接协议**：通过仓库根目录的 `TEAM.md` 团队章程与七字段 `BRIEF` 交接模板消除子智能体“零上下文起步”的隐患，配合 `delegate_task`、`@model`、`/goal` 与 `/btw` 侧聊实现低干扰编排，并将交叉评审限制在最多 3 轮。
> - **远程交付与全天候运转**：右侧面板一键提交、推送并提 PR，结合 `npx t3 connect` 即可在手机端远程审批与合码；通过远程 MCP + OAuth 接入 Grok Bot 后，团队在你离线时也能持续接单派活。

> [!info] 原文与来源声明
> - 原文标题：T3 Code: build ai agent teams with all frontier models (Full-Course)
> - 作者：Codez（[@0xCodez](https://x.com/0xCodez)）
> - X 原文：<https://x.com/0xCodez/status/2124586834072330269>
> - 发布日期：2026-11-22
> - 版权归原作者所有，仅供学习交流。
> - 英文原文：[[T3-Code-Build-AI-Agent-Teams-Full-Course/T3-Code-Build-AI-Agent-Teams-Full-Course-Original-20261122|英文原文]]

![封面图](https://pbs.twimg.com/media/HXwHeLPXQAA7VV6.jpg)

大多数使用 AI 智能体（AI agent）的人，桌面布局都如出一辙：一个终端里开着 Claude Code，另一个终端跑着 Codex，背后还叠着一个 Gemini 网页标签页，手机上开着 Grok。而夹在正中间的那个人类，只能不停地在各个窗口之间复制粘贴上下文。

这根本算不上团队。这只是四个标签页，外加一个筋疲力尽的“人工路由器”。

11 月 9 日至 18 日期间，三款前沿大模型接连发布。T3 Code 的作者 [@theo](https://x.com/theo) 并没有从中押注某一个赢家，而是把它们全部招致麾下：

> **引用推文 —— [Theo - t3.gg (@theo)](https://x.com/theo/status/2123273253850628260)**
> 又赶上一波出乎意料好用的新模型发布，真庆幸自己一直在用 T3 Code。
>
> - Fable 牵头核心实现
> - GPT-6.2 Astra 担任实测找茬的测试员
> - Gemini 4 Neon 担任专属文案写手
>
> 而且全部直接运行在各自的原生运行框架与订阅之上 :)

这篇实战指南，就是把这条推文完整落地的手把手教程。

此外，我们还补上了 Theo 推文里没有的一环：**让 Grok Bot 担任永不休眠的调度员（dispatcher）**，在你离线时持续把新任务送进团队流水线。

> 更多 AI 前沿实战内容，欢迎关注我的 Substack：<https://substack.com/@0xmovez>

**建议先收藏本文。** 第 03 步和第 04 步，你以后每开一个新项目都会重新翻出来照着用。

![文章配图](https://pbs.twimg.com/media/HXvTbPHWkAAd3sN.jpg)

**T3 Code 不是模型，而是控制平面（control plane）。**

它只是运行在你本机上的一个轻量服务，用来承载各家厂商原生的智能体运行框架（agent harness，包括 Claude Code、Codex、Antigravity、Grok Build 等），并为它们统一提供共享会话线程、Git 工作树（Git worktree）、权限管控、手机客户端、模型上下文协议（Model Context Protocol，MCP）服务器，以及彼此交接工作的机制。

## 六步落地路线

1. **安装**：一口气装好 T3 Code 与五大智能体
2. **配置**：默认设置、回退机制、Git worktree 与权限边界
3. **招募**：编写团队章程与各角色提示词
4. **委派**：让技术主程独立跑完一个真实功能
5. **实测与发布**：跨模型家族（cross-family）评审，手机端直接提 PR
6. **7×24 小时运转**：接入 Grok Bot、定时任务与 Webhook

## 敲命令之前，先把团队岗位定下来

先明确每个岗位的职责边界。下面这套角色分工综合了 Theo 的分享、公开配置方案的开发者实践，以及各家模型厂商对自家产品的定位说明。

![文章配图](https://pbs.twimg.com/media/HXvVJ5BXoAAKdW0.jpg)

- **Fable 5.2（技术主程 / Lead）**：编写规格文档、拆解任务切片，并亲手攻克最难的那一块。Anthropic 旗下专攻高难度工作的旗舰模型。
- **Opus 5.5（开发执行者 / Builders）**：在各自独立的 Git worktree 中并行推进切片任务，价格只有 Fable 的一半。
- **Grok Bot（调度员 / Dispatcher）**：常驻云端、全天候在线，盯紧收件箱、X 与 Slack，把外部来单整理成任务送进 T3。
- **Gemini 4 Neon（文案与文档 / Copywriter）**：负责文档、更新日志与界面文案，五者之中成本最低。
- **GPT-6.2 Astra（测试员 / Playtester）**：专门负责“把版本搞崩”。来自不同模型家族，自然拥有不同的盲区。

---

## 01. 安装：一次装齐 T3 Code 与五大智能体

**T3 Code 就运行在你的代码和各家智能体登录态所在的机器上。**

你的手机和浏览器都只是连向这台机器的遥控窗口。整个安装环节建议预留 20 分钟。

### 1.1 安装 T3 Code

```bash
brew install --cask t3-code
# Windows
winget install T3Tools.T3Code
# macOS / Linux 命令行版本（安装 `t3`，装完后运行 `t3`）
curl -fsSL https://t3.codes/install.sh | sh
# Windows PowerShell 命令行版本
irm https://t3.codes/install.ps1 | iex
# 免安装直接体验一次
npx t3@latest
```

### 1.2 登录承载四款模型的三大运行框架

![文章配图](https://pbs.twimg.com/media/HXv5KeIXIAAVor5.jpg)

提前记住三个细节，后面至少能帮你省下一个小时的排错时间：

- **有两个 Claude 账号？** 用 `CLAUDE_CONFIG_DIR=~/.claude_personal claude auth login` 为第二个账号分配独立配置目录，再前往 **Settings → Providers** 添加第二个 Claude 实例。不同账号之间会保持完全隔离。
- **通过 ChatGPT 订阅使用 Codex** 是可行的，但若想解锁 Fast 档位速度，则必须使用已有的 Codex CLI 登录态。
- **Antigravity** 可以直接使用 **Gemini API key** 登录，而不必绑定个人 Google 账号；界面中能看到哪些模型由 Google 侧决定。

### 1.3 从官方源头核对每个席位的成本

![文章配图](https://pbs.twimg.com/media/HXv5xfLWQAA_uwA.jpg)

![文章配图](https://pbs.twimg.com/media/HXv5tSXXUAAud2c.jpg)

### 1.4 正式组队前，先给每个席位做一次冒烟测试

一位在 dev.to 上记录过双智能体 T3 配置的开发者总结过一条铁律：每个检查点都要单独验证，在允许任何模型动文件之前，先做一次纯回复测试（smoke test）。

为每个模型各开一个线程，发送下面这段指令：

```text
请仅回复以下确切文本："ok from <你的模型名称>"。
不要读取、运行或修改任何内容。
```

确认左侧栏出现四个线程、四个不同厂商的图标，并收到四条 `"ok"` 回复。

输入框中的模型选择器会直接按名称显示当前模型，如下图所示的 `"Opus 5.5 Medium"` 标签。

![文章配图](https://pbs.twimg.com/media/HXv6NYXX0AE7TRY.jpg)

---

## 02. 配置：默认项、回退策略、工作树与权限

**正是这一步，把一个普通的聊天客户端真正变成了一支工程团队。**

Harry Smaje 每天都在一台 MacBook 上并行跑十几个线程，并公开了自己的全套配置。下面就是结合我们这五名成员改写后的实战手册。

### 2.1 配置 Settings → Threads

![文章配图](https://pbs.twimg.com/media/HXv6h88XkAAI6Zq.jpg)

### 2.2 工作树原则：每个目录只允许一位写入者

Flavio Copes 在他的 T3 深度测评中给出过一条准则：主工作目录（main checkout）上只保留一名写入者，其余真正相互独立的并行任务一律放到各自的 Git worktree 中。

落地之后的界面效果如下所示：侧边栏里每个线程都牢牢绑定在自己的专属分支上。

![文章配图](https://pbs.twimg.com/media/HXv6xoDXMAIXNez.jpg)

### 2.3 为每个角色指定专属权限模式

T3 Code 提供四种权限模式。请按角色职责来定权限，千万不要凭心情乱选：

![文章配图](https://pbs.twimg.com/media/HXv7J9HWkAAQ8nQ.jpg)

Tailkits 的指南特别提醒：新建线程默认处于 **Full access（完全访问）** 模式。在把智能体指向任何有价值的仓库之前，务必先把权限降下来。

在 Antigravity 上，只有当你的登录方式本身支持时才会出现 Auto 模式，否则线程将以 **Supervised（受监督）** 模式运行。而 Grok Build 不提供 Auto-accept edits（自动接受编辑）模式。

### 2.4 给你的 MCP 服务器“瘦身”

每一个并行运行的智能体，都会各自加载一份所有已配置的 MCP 服务器副本。

Smaje 在一台 24 GB 内存的 M4 Pro 上同时跑了 19 个 Claude 会话，结果直接飙出了 371 个 MCP 进程和 11 GB 的 swap 交换内存。下面就是单个会话里整套 MCP 栈的资源开销：

![文章配图](https://pbs.twimg.com/media/HXv7eoKWQAAteWN.jpg)

---

## 03. 招募：团队章程与角色提示词

**子智能体启动时手里只有你给它的那段提示词，除此之外一无所知。** 它看不到父线程的任何历史记录。

GILD 在 T3 Code 里运行调研类智能体时踩过这个坑，并总结成了一条规范：把发给子智能体的每一段提示词，都写成一份信息自洽、要素齐全的任务简报（complete brief）。

因此，这支团队需要两件核心基础设施：一份所有智能体开工前必读的团队章程文件，以及一套每次交接都强制遵守的简报格式。

### 3.1 团队章程：仓库根目录下的 `TEAM.md`

Claude Code、Codex、Antigravity 与 Grok Build 均支持读取项目级指令文件（Grok Build 在 `x.ai/cli` 上明确列出了对 `AGENTS.md` 的支持）。

把团队规则集中写进一份文件，并在各框架对应的指令文件中引用它：

```markdown
# TEAM.md · 执行任何任务前请先阅读

## Roles（角色分工）
- Lead (Fable 5.2): 编写 SPEC.md、拆解任务，并亲自承接最难的切片。
- Builders (Opus 5.5): 每人负责一个任务切片，各自独占一个 Git worktree。
- Playtester (GPT-6.2 Astra): 只读权限。只报告 Bug，绝不直接修改代码。
- Copywriter (Gemini 4 Neon): 仅限改动 docs/、README.md、CHANGELOG.md、src/i18n/。
- Dispatcher (Grok Bot): 负责提单派发任务。绝不合并代码，绝不触发部署。

## Rules（协作规则）
- 每次任务交接都必须使用下方的 BRIEF 格式。
- 只有当 DONE WHEN 验收条件通过时，任务才算完成。
- 评审轮次上限为 3 轮；未经人类介入，智能体之间的连续交接上限为 4 次。
- 未经人类明确批准，严禁触碰 .env*、数据库迁移文件（migrations）或 CI 配置。

## BRIEF format（简报字段）
BRIEF FOR / ROLE / GOAL / CONTEXT / DONE WHEN / DO NOT / RETURN
```

### 3.2 任务简报：每次交接必填七个字段

```text
BRIEF FOR: @<model>
ROLE:      <lead | builder | playtester | copywriter>
GOAL:      <用一句话说清楚期望交付的结果>
CONTEXT:   <涉及的文件、已敲定的决策、指向 SPEC.md 的位置>
DONE WHEN: <某项测试通过、某条命令返回退出码 0，或核对清单全部成立>
DO NOT:    <禁止触碰的文件、严禁执行的命令>
RETURN:    <明确要求回报的具体内容>
```

### 3.3 四大核心角色提示词

**技术主程 · Fable 5.2（Prompt 01）：**

```text
你是本项目的技术主程（tech lead）。请先阅读 TEAM.md，暂时不要编写功能代码。

任务：<功能描述>
验收标准：<我如何确认该功能已经正常工作>

1. 阅读代码库，编写 SPEC.md，明确目标、涉及文件、潜在风险与测试计划。
2. 暂停并等待我审批 SPEC.md。
3. 将工作拆分为互不重叠文件范围的独立切片。
4. 针对每个切片，调用 delegate_task 在独立 worktree 中启动 @opus 执行者，并附上完整的 BRIEF。
5. 由你亲自承接难度最高的切片。
6. 所有执行者完工后，将改动 diff 委派给 @astra 进行只读评审。
7. 修复它发现的问题。评审最多进行 3 轮，满 3 轮即停止并向我汇报。
8. 最后将 README.md、CHANGELOG.md 与 UI 文案委派给 @neon。

汇报内容：任务切片清单、各切片负责人、测试结果、尚未关闭的风险项。
```

为什么 Fable 只开 High 档位，而不用 max？来看看 Theo 在不触发限流的前提下榨干 Fable 生产力的心得：

> **引用推文 —— [Theo - t3.gg (@theo)](https://x.com/theo/status/2072481845363822914)**
> 今天用 Fable 干完了海量活，而且全程没撞到速率限制。分享几个我的实操技巧：
>
> 1. 目前我用 Fable 只开 `"high"` 推理强度。`xhigh` 太吃 Token；至于 `max/extra`，在我看来简直就是个烧钱熔炉，产出质量反而不如更低档位。
>
> 2. 我教会了 Claude Code 在大量实现类任务中把 Codex 当作回退执行者。GPT-5.5 的可控性极强，而 Fable 完全能学会怎么去驾驭它。
>
> 3. 我在自己的 `CLAUDE.md` 里专门写了一大段规则，规定编排工作流和子智能体时，不同任务分别优先调度哪个模型。
>
> 4. 那些没必要消耗高阶 Token 的重活（比如计算机操控、大范围代码库分析等），我都交给其他模型跑完，再把结论汇总回传给 Fable。

**开发执行者 · Opus 5.5：**

```text
BRIEF FOR: @opus
ROLE:      builder
GOAL:      为 POST /api/upload 增加限流：每个 API key 每分钟最多 60 次请求。
CONTEXT:   见 SPEC.md 第 2 节。复用 lib/redis.ts 中已有的 Redis 客户端。
DONE WHEN: `npm test -- upload` 全部通过，且新增测试用例覆盖 429 限流路径。
DO NOT:    触碰 /ui 目录、修改 package.json，或执行数据库迁移。
RETURN:    改动文件清单、测试输出日志，以及任何你拿不准的细节。
```

**测试员 · GPT-6.2 Astra：**

```text
BRIEF FOR: @astra
ROLE:      playtester (read-only)
GOAL:      想办法把这次改动测崩，找出真实用户会踩到的 Bug。
CONTEXT:   任务：<task>。所有执行者汇总后的 diff，以及 SPEC.md。
DONE WHEN: 你已逐一尝试过：空输入、超大输入、双标签页并发操作、弱网环境、
           Unicode 字符（例如 "Piña"）、过期鉴权态、缺失权限等场景。
DO NOT:    编辑或修复任何文件，只做问题报告。
RETURN:    带编号的问题清单。每条包含：复现步骤、预期行为、实际表现、严重级别（1-3）。
```

**文案与文档 · Gemini 4 Neon：**

```text
BRIEF FOR: @neon
ROLE:      copywriter
GOAL:      为本次新功能更新 README.md、CHANGELOG.md 与界面文案。
CONTEXT:   SPEC.md 以及最终 diff。语气要求：短句为主，拒绝黑话，不搞浮夸宣传。
DONE WHEN: 所有新增的用户可见文案均已补齐，且更新日志在 3 行以内讲清楚改了什么、
           为什么值得用户关心。
DO NOT:    触碰 docs/、README.md、CHANGELOG.md、src/i18n/ 以外的任何文件。
RETURN:    已编辑的文件清单以及新增的更新日志条目。
```

---

## 04. 委派：让主程独立跑通一个真实功能

**在 T3 Code 里，一个智能体可以直接启动任意厂商、任意模型上的其他智能体。** 承担这项能力的工具就是 `delegate_task`，它内置在 T3 Code 自带的 MCP 服务器之中：

> **引用推文 —— [Theo - t3.gg (@theo)](https://x.com/theo/status/2106123856759120317)**
> 这个 PR 里包含的更新清单：
>
> - 支持 Pi。
> - 额度限流重置后自动恢复继续执行。
> - T3 Code MCP（支持创建、启动、发消息、等待、读取、搜索以及中断线程）。
> - `delegate_task` 允许智能体在任意厂商或模型上启动子智能体。
> - ACP Registry：可一键接入注册表中的任意智能体（Devin、Cline、Kimi、Droid 等）。
> - Cursor 改走官方 Cursor SDK，不再依赖（不好用的）CLI。
> - 支持 OpenCode 2。
> - 智能体可以重命名线程、重新生成标题、关联 PR 以及归档收尾线程。
> - 新增用于 worktree 交接，以及列出和关闭预览环境（previews）的 MCP 工具。
> - 完善的服务端排队（queueing）与实时纠偏（steering）机制。
> - 线程分叉（Thread forking）。
> - 支持在线程中途随时切换模型厂商或具体模型。
> - 原生子智能体会以子线程形式呈现在谱系视图（lineage view）中，完整展示其模型、状态与历史记录。
> - 使用 `@` 配合线程名，或直接从侧边栏拖拽线程，即可将其挂载为上下文。
> - 定时任务（Scheduled tasks）。
> - 还有一大堆我一时想不起来的改进。
>
> 这波终于落地了，太兴奋了。接下来还有不少收尾打磨要做，未来几天会密集更新，敬请期待 :)

![文章配图](https://pbs.twimg.com/media/HXv9YbUWcAAxT9t.jpg)

### 4.1 启动技术主程

按下 `Cmd/Ctrl+K` → 新建线程 → 选择 **Claude → Fable 5.2**，推理强度设为 **High**，权限模式设为 **Supervised**。

把第 3 节的 Prompt 01 连同你的具体任务粘贴进去。Theo 自己启动一个新项目时的极速流程也完全如此：

> **引用推文 —— [Theo - t3.gg (@theo)](https://x.com/theo/status/2114500712168292431)**
> @orcdev 给你一个超省事的做法：
> 1. 打开 T3 Code
> 2. `Cmd+K` 输入 "new project"
> 3. 命名为 `"personal-cli-proxy"`，回车
> 4. 选择 Claude -> Opus 5.5
> 5. 贴入上面的链接
> 6. 直接吩咐它："照着 Theo 这里的方式帮我把代理配起来"

### 4.2 用 `@` 精准点名目标模型

在输入框中键入 `@` 加上模型名称的一部分（例如 `@opus`、`@astra`、`@neon`），即可告诉主程在委派子任务时该选用哪款模型，而不会改变当前线程自身的模型配置。若需精确指定到某个运行框架，用冒号连接即可，如 `@opus:opencode`。

### 4.3 用 `/goal` 钉死终点线

在 Claude、Codex 以及 OpenCode 2.2.5+ 中，使用 `/goal` 可以让智能体跨多轮持续推进，直到它自行判断目标达成。线程界面上方会持续展示当前 **Goal** 及其完成进度。

### 4.4 实时观察整支团队运作

打开 **Agents** 视图。每一个子智能体都会显示为一条独立线程，你可以把它拖到主程旁边并排查看。只要你叫停主程，其名下的所有子智能体也会同步停止。

子智能体触发的权限审批会经由主程统一汇总到你面前。一轮执行完成后，最终呈现的效果大致如下：

![文章配图](https://pbs.twimg.com/media/HXv-AiyXwAAyIXk.jpg)

### 4.5 零打断提问：侧聊（side chats）

在消息开头加上 `/btw` 或 `/side`，就会拉起一个侧聊窗口。它会继承当前主线程已知的全部上下文，同时完全不打断主线程继续干活：

```text
/btw 为什么你把上传功能拆成了两个切片，而不是合成一个？
/btw 到目前为止改动风险最高的是哪个文件，原因是什么？
```

---

## 05. 实测与发布：跨模型家族评审，手机一键提 PR

**来自同一模型家族的评审者，往往与开发执行者共享相同的思维盲区。**

这正是团队里必须引入 Astra 的全部意义。目前公开数据最扎实的是 GILD 团队——他们在 T3 Code 内部让 Opus 和 Astra 互审彼此产出的代码：

![文章配图](https://pbs.twimg.com/media/HXv-gejWUAA6b7J.jpg)

来自一线实践者的两条铁律：

- **评审循环最多 3 轮封顶。** 超过 3 轮还没收敛，就该由人类拍板（来自 GILD 的经验）。
- **“只读”只是一句口头约定，并不是系统硬锁。** Smaje 专门叮嘱评审智能体“只读不改”，因为“底层并没有强制约束机制”。所以务必在提示词里明文写死，并把评审线程的权限保持在 **Supervised**。

### 5.1 在右侧面板直接交付上线

每个线程都有自己对应的分支、相对于 `main` 分支的完整 diff，以及一键完成 commit、push 和发起 PR 的按钮：

```bash
npx t3 connect   # 将手机 App 与你的本地开发机配对
```

> **引用推文 —— [Theo - t3.gg (@theo)](https://x.com/theo/status/2082613200441524514)**
> T3 Code 现已登陆 iOS 和 Android。
>
> 在终端运行 `npx t3 connect`，装好手机 App，你就能完全远程操控本机的 Claude 和 Codex。
>
> 依然 100% 免费，依然 100% 开源。好好享用吧。

而在 Fable 5.1 与 Astra 这一代模型落地之后，Theo 对“何时放权让智能体自己合并代码”的门槛也发生了变化：

> **引用推文 —— [Theo - t3.gg (@theo)](https://x.com/theo/status/2095691652442837310)**
> Fable 5.1 和 GPT-6 Astra 带来的最大跨越在于：我终于有底气说出那句“只要你对改动有把握，就可以直接 merge”了。

---

## 06. 7×24 小时运转：Grok Bot、定时任务与 Webhook

**前面五步，都需要你坐在电脑前才会启动。第 06 步，则是让整支团队在你不在场时也能自动开工。**

Grok Bot 是 xAI 推出的常驻型智能体（standing agent）。它运行在专属的云端电脑上，能够登录你日常使用的各类工具和网站，持续后台值守，并在需要人工拍板时主动给你发消息请求审批。

它于 8 月 11 日发布 Beta 版，并于 11 月 11 日正式推出 Grok Bot 1.0，新增了可在 Slack 和 Teams 中共享使用的 Team Bots 能力。

> **引用推文 —— [Grok Bot (@bot)](https://x.com/bot/status/2120582957782200586)**
> 隆重推出 Grok Bot 1.0：与你整个团队并肩作战的 AI 同事。
>
> 共享 Bot、在 Slack 和 Teams 里与它们协同办公、把它们拉进会议，看着它们不断学习、变得越来越得力。

在我们这支团队里，Grok Bot 并不负责写代码，它扮演的是**调度员（dispatcher）**：盯紧所有需求来源，把杂乱信息清洗成结构清晰的任务，自动投递进 T3 Code。

### 6.1 通过 MCP 将 Grok Bot 接入 T3 Code

T3 Code 内置了一个面向“外部智能体”开放的 MCP 服务器。根据官方文档，凡是支持基于 HTTP 与 OAuth 的远程 MCP 服务器的智能体均可接入，而云端托管型智能体必须使用 T3 Connect 提供的远程地址。

1. 在 T3 Code 中打开 **Settings → Environments** → 打开对应环境菜单 → 点击 **Copy MCP URL**（确保已开启 T3 Connect，以便云端机器人能够访问）。
2. 在 Grok Bot 中新增一个远程 MCP 服务器，填入刚复制的 URL，鉴权方式选择 **OAuth**。
3. 在 T3 弹出的授权页面上批准登录，权限模式务必选择 **Supervised**，不要给 Full access。

---

## Related Documents

- [[T3-Code-Build-AI-Agent-Teams-Full-Course/T3-Code-Build-AI-Agent-Teams-Full-Course-Original-20261122|英文原文]]
- [[AI技术博客索引|AI 技术博客索引]]

---
