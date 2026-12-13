---
title: "The Diff：2026 年 10 月刊"
author: Joseph Lyons
date: 2026-11-05
source: https://delta.dev/blog/the-diff-2026-10
company: other
tags:
  - AI学习
  - agent
  - claude-code
  - harness
concepts:
  - "[[Delta多人协作Agent平台]]"
---

> [!abstract] 要点速览
> - **跨工具多人协作（DeltaDB + Claude Code 插件）**：扩展 Delta 命令行界面（CLI）并推出首个 Claude Code 插件，支持通过 `/delta share` 与 `/delta join` 在各自终端会话或 Delta 客户端之间实时共享上下文、中途接力任务。
> - **团队协同与远程 MCP 接入**：上线 `@提及` 功能（打通操作系统级通知与收件箱归集），并支持连接远程模型上下文协议（MCP）服务器，内置 Figma、Linear、Cloudflare、GitHub 等预置配置及自定义开放授权（OAuth）接入。
> - **多级嵌套子线程与交互体验升级**：解除子线程单层限制，支持多级 `/fork`、子线程内评审与 `/land` 合入；新增单线程多终端选择器（`@!`）、`@delta` 对话式改配置、线程颜色与标签合一、跨端设置与 API 密钥同步，以及全新移动端 Delta Web 触控布局。
> - **质量周与底层架构深潜**：通过「质量周」集中修复超 70 项体验与稳定性缺陷（超长行 Diff 响应、终端卡死与闪烁、已删代码评论回溯历史版本等），并分享了基于 Rust + Cloudflare Durable Objects 的细粒度版本控制、并发编辑合并与新型工作树（Worktree）设计。
> - **后续路线图预告**：即将推出 Zed / Pi / Codex 的 DeltaDB 集成、智能体客户端协议（ACP）支持、脱离本机在线限制的云端运行器（Cloud Runners），以及从代码反向追溯生成对话的仓库级上下文能力。

> [!info] 原文链接
> 原文：[[学习分享/AI资料/The-Diff-October-2026/The-Diff-October-2026-Original-20261105|English Original]]
> 作者：Joseph Lyons（[Delta Blog / Zed Industries](https://delta.dev/blog/the-diff-2026-10)），发布于 2026-11-05

# The Diff：2026 年 10 月刊

> 通过 Claude Code 协同开发、用 @提及 邀请队友加入对话线程、连接远程 MCP 服务器，以及 10 月的更多精彩更新。

![初秋时节绿意盎然的森林中一条铺满落叶的小径。](https://images.zed.dev/blog/the-diff/2026-10/cover_photo.webp)

波兰卡托维兹，穆尔茨科夫斯基森林（Murckowski Forest）。摄影：Piotr Osiewicz。

对于 Zed Industries 团队而言，这是无比忙碌的一个月。本月的核心主题是将 Delta 与大家日常已在使用的工具和工作流打通：通过 Claude Code 共享对话线程（Thread）、扩展命令行界面（CLI）以支持更多集成，以及通过远程模型上下文协议（MCP）服务器让智能体（Agent）能够调用外部工具。我们还上线了一系列强大的新功能，例如多级嵌套子线程（Subthread）和 @提及（@mentions）。下面让我们逐一了解这些更新的细节。

## 核心亮点

### 在惯用工具中使用 DeltaDB

许多用户反馈希望能直接在自己惯用的工具中享受到 Delta 的多人协作能力，为此我们扩展了 [Delta CLI](https://delta.dev/docs/cli/get-started) 来实现这一目标。我们推出的首个集成是 Claude Code 插件：只需分享当前会话，队友就能在任务进行中途直接从他们自己的 Claude Code 会话或 Delta 客户端接手协作。

![](https://customer-snccc0j9v3kfzkif.cloudflarestream.com/baf9bd237710dc1cefd3ae7415227ff7/thumbnails/thumbnail.jpg?time=0s&width=1920&height=1080&fit=clip)

*（原网页此处附演示视频）*

配置过程非常快捷：

1. 安装插件：
	```sh
	claude plugin marketplace add zed-industries/delta-claude
	claude plugin install delta@zed-industries
	```
2. 启动一个新的 Claude Code 会话，然后在项目的 Git 检出目录中运行 `/delta share`
3. 将生成的链接发送给队友

安装好插件后，队友只需运行 `/delta join <link>` 即可加入会话。

更多详情请参阅[发布公告](https://delta.dev/blog/claude-code-multiplayer)，或查看[插件文档](https://delta.dev/docs/cli/claude-code)获取完整的安装配置与会话共享指南。

### @提及（@mentions）

借助 @提及 功能，你可以轻松地将[所属组织](https://delta.dev/docs/account/authenticate#create-an-organization)内的队友直接邀请进当前线程。只需在线程正文或评论中输入 `@` 并跟上队友的 GitHub 用户名即可。如果对方开启了系统通知，将会收到操作系统级提醒；同时该提及也会出现在 Delta 的收件箱（Inbox）中，方便他们稍后查阅。

![](https://images.zed.dev/blog/the-diff/2026-10/at-mentions.webp)

*（原网页此处附演示视频）*

### 远程 MCP 服务器支持

现在你可以将[远程 MCP 服务器连接](https://delta.dev/docs/agents/mcp#connect-an-mcp-server)至 Delta，让你的 Agent 直接调用各类外部服务的工具。安装远程 MCP 服务器非常简单：在 `Settings` > `MCP` 中，`Available`（可用）标签页已内置了 Figma、Linear、Cloudflare 和 GitHub 等常用服务的预置配置。

如果你需要的服务器不在 Delta 的预置目录中，也可以点击 `Available` 标签页中的 `Add Custom Server`（添加自定义服务器）手动接入。Delta 默认会自动探测身份认证要求，同时也支持使用你自己的客户端 ID（Client ID）及可选客户端密钥（Client Secret）进行自定义开放授权（OAuth）配置。

![Delta 的 MCP 设置界面，展示了 Available 标签页下包括 Figma 在内的预置服务器列表以及 `Add Custom Server` 按钮。](https://images.zed.dev/blog/the-diff/2026-10/remote_mcp_servers.webp)

Delta 的 MCP 设置界面，展示了 Available 标签页下包括 Figma 在内的预置服务器列表以及 `Add Custom Server` 按钮。

### 子线程的多级嵌套

子线程不再受限于单层结构。现在你可以在子线程内部继续使用 `/fork` 创建下一级子线程，而且子线程的行为也更接近顶层主线程：你可以直接在子线程内发起代码评审，或使用 `/land` 合入变更。当 Agent 开启子线程来委派子任务时，你也可以直接进入该子线程与它对话并引导其工作方向。

![Delta 的线程侧边栏，展示了在一个移动端 UI 项目下嵌套了多层深度的子线程。](https://images.zed.dev/blog/the-diff/2026-10/nested_subthreads.webp)

Delta 的线程侧边栏，展示了在一个移动端 UI 项目下嵌套了多层深度的子线程。

子线程非常适合以下场景：

- 探索解决问题的不同技术方案
- 在被队友 `@` 提及的线程中快速梳理上下文、跟进进展
- 并行推进多项工作

……而且这一切都不会污染主线程的上下文。

如需了解这些工作流的实际演示，可以观看 Danilo 的[子线程实操演示视频](https://www.youtube.com/watch?v=i1IProLb_UM)，或阅读 Nathan 撰写的[在 Delta 中协同规划与构建的实践分享](https://delta.dev/blog/planning-together-in-delta)。

### 单线程多终端支持

在消息输入框中输入 `!` 可以打开或唤起内联终端。现在，输入 `@!` 则会打开[终端选择器](https://delta.dev/docs/agents/terminals#open-a-terminal)，你可以在其中新建另一个终端会话（`1`），或将已有的终端会话重新调回内联视图（`2`）。

![Delta 线程中打开了两个终端并展开 @! 选择器。标注 1 指示在各个工作树中启动新终端的选项；标注 2 指示标记为 pwd 和 ls 的已有终端会话。](https://images.zed.dev/blog/the-diff/2026-10/multiple_terminals_2.webp)

Delta 线程中打开了两个终端并展开 `@!` 选择器。标注 1 指示在各个工作树（Worktree）中启动新终端的选项；标注 2 指示标记为 `pwd` 和 `ls` 的已有终端会话。

### 移动端 Delta Web 体验升级

Delta Web 推出了全新的移动端布局。单一标签栏即可让你在对话、代码变更、文件与已打开文档之间快速切换；线程导航、模型选择及其他控制项现在均以适合触控操作的面板形式展开。这些改进共同让 Delta 在移动设备上的使用体验流畅了许多。

![移动端 Delta Web 展示带有内联代码变更的对话视图。](https://images.zed.dev/blog/the-diff/2026-10/web_mobile_thread_view_2.webp)

线程视图（Thread）

![移动端 Delta Web 在底部抽屉面板中展开消息概览。](https://images.zed.dev/blog/the-diff/2026-10/web_mobile_message_overview_2.webp)

消息概览（Message overview）

![移动端 Delta Web 在底部抽屉面板中展开收件箱。](https://images.zed.dev/blog/the-diff/2026-10/web_mobile_inbox_2.webp)

收件箱（Inbox）

### @delta，帮我改配置

想调整某项设置时，你当然可以去翻阅[设置文档](https://delta.dev/docs/configuration/settings)，但那样未免有些枯燥，也不够酷。现在，你只需在线程中提及 `@delta`，直接让它帮你完成配置修改即可。

![Delta 线程界面，展示 Agent 正在更新自身设置以配置 Ollama。](https://images.zed.dev/blog/the-diff/2026-10/delta_configures_self.webp)

Delta 线程界面，展示 Agent 正在更新自身设置以配置 Ollama。

上方截图取自[我的 Ollama 配置演示视频](https://www.youtube.com/watch?v=Y4mpyFDb4xc)，视频中我直接让 Delta 自己完成了配置。

### 线程颜色与标签合二为一

最初，我们把「线程颜色」和「标签」作为两套独立机制引入，用来帮助整理线程。但在实际使用一段时间后，我们发现两者的功能高度重叠，将它们合并为统一的交互体验显然更加合理。现在，为线程指定颜色时，系统默认会自动打上以该颜色命名的[标签](https://delta.dev/docs/agents/threads#tag-and-filter-threads)。如果想自定义标签名称，只需在线程的右键菜单中打开 `More Tags…`，然后选择 `Manage Tags…` 即可。

![Delta 侧边栏中线程的右键菜单，在 Tags 子菜单上方展示颜色色块，鼠标悬停的色块显示其自定义标签名 The Diff。](https://images.zed.dev/blog/the-diff/2026-10/merged_colors_and_tags.webp)

Delta 侧边栏中线程的右键菜单，在 Tags 子菜单上方展示颜色色块，鼠标悬停的色块显示其自定义标签名「The Diff」。

需要注意的是，由于你可能需要对子线程进行不同的分类标记，子线程不再自动继承父线程的颜色。若想一次性为某个线程下的所有子线程打上相同标签，可右键点击父线程并选择 `Apply Tag to Subthreads`（将标签应用至所有子线程）。

## 本月更多更新

- **设置与密钥跨端同步**：你的个人设置现在会随账号在桌面端与网页端之间自动同步；模型提供商的 API 密钥（API Key）也会在不同桌面端设备之间同步。
- **分享文件与差异视图中的选中文本**：`Copy Link to Selection`（复制选中内容链接）现在支持直接生成指向文件或代码差异（Diff）中选中文本的链接，也支持链接到线程内任意位置的评论。在 macOS 上可使用快捷键 `cmd-opt-l`，在 Windows 和 Linux 上可使用 `ctrl-alt-l`。
- **更完善的图片支持**：Delta 全链路的图片体验得到了增强。现在你可以从线程中将图片在独立标签页内打开，并进行缩放和平移查看；在 macOS、Windows 和网页端均支持将图片复制到剪贴板。此外，粘贴到评论区中的图片现在也会显示预览，与直接在线程主输入框中粘贴图片的行为保持一致。

## 质量周（Quality Week）

「质量周」是源于 Zed 代码仓库的一项 Zed Industries 工程传统：每年会有几次，我们暂停一周的新功能开发，全员集中精力修复缺陷。这个月，我们将这一传统带到了 Delta 项目中。

我们在质量周期间关闭了超过 70 个问题（Issue），以下是部分重点修复：

- 提升了在审阅包含超长代码行的文件时，代码差异视图（Diff）的响应速度。
- 修复了部分终端程序在停止接收输入时可能导致 Delta 界面卡死的问题。
- 消除了终端输出在空白行附近出现的闪烁现象。
- 修复了设置恢复失败的缺陷，避免重启 Delta 后已保存的偏好设置意外丢失。
- 针对已删除代码上的评论，点击后现在会自动打开该代码仍存在时的历史文件版本或历史差异视图。

感谢每一位提交缺陷报告或协助我们定位问题的用户。欢迎继续在 Delta 中通过 `/send-feedback` 向我们反馈意见。

## Delta 亮相 AI Engineer NYC 2026

就在今年夏天参加 AI Engineer World’s Fair 大会时，由于 Delta 仍处于严格保密研发阶段，我们最多只能含蓄地*暗示*团队正在打磨一款新产品。而在这次的纽约 AI Engineer 大会（AI Engineer NYC）上，情况和氛围就截然不同了：

随着 Delta 正式公开亮相，我们决定在 AI Engineer NYC 上全力出击：现场准备了**海量** Delta 周边礼品，并带来了密集的实机演示，全方位展示我们团队日常如何使用 Delta，以及它如何提升整个团队与 Agent 协同工作的效率。

这类技术大会非常棒，我们很喜欢倾听大家的真实反馈并将其带回给团队。现场交流中有几个高频被提及的话题：

- 大家希望能在自己惯用的运行框架（Harness）中直接共享对话和代码。此后我们已经[[#在惯用工具中使用 DeltaDB|扩展了 CLI 并基于它构建了首个 Claude Code 插件]]，更多工具集成也已在路上。
- 大家非常喜欢直接在 Agent 的回复内容上添加评论的设计！太棒了，我们自己也对这个功能爱不释手！

连续几天的展会虽然让身体颇为疲惫、嗓子也快说哑了，但能与正在使用我们工具的开发者、或是希望深入了解它们的朋友面对面交流，始终是一件无比荣幸的事。

以下是我们在纽约参会期间的一些精彩瞬间：

![参会者聚集在 Zed 展台前，背景屏幕上写着“Delta brings meaning back to your code”](https://images.zed.dev/blog/the-diff/2026-10/ai_engineer_demoing_2.webp)

Zed 团队正在为现场观众演示 Delta

![观众在 AI Engineer Expo 标识牌下观看 Delta 演示](https://images.zed.dev/blog/the-diff/2026-10/ai_engineer_demoing_1.webp)

Zed 团队为另一组参会者演示 Delta

![AI Engineer NYC 现场四人围在笔记本电脑前观看 Delta 演示。](https://images.zed.dev/blog/the-diff/2026-10/ai_engineer_demoing_3.webp)

Anthony 和 Richard 正在为 WorkOS 团队的伙伴演示 Delta（向 Nick 和 Zack 问好）

![Zed 展台圆形周边货架特写，摆放着米色与黑色的文化衫和袜子](https://images.zed.dev/blog/the-diff/2026-10/ai_engineer_merch.webp)

Zed 的周边展台（这款棒球袜在现场赢得了满堂彩！）

*特别致谢 Esther、Kasey、Danilo 和 Franciska 出色地完成了周边筹备与展台搭建工作。*

## 延伸阅读

- Antonio 深入剖析了[如何使用 Rust 与 Cloudflare Durable Objects 构建细粒度版本控制系统](https://delta.dev/blog/fine-grained-version-control-for-agents)。如果你想深入了解 DeltaDB 的底层架构——从 SQLite 本地存储与状态同步，到如何保持界面高响应度，这篇文章不容错过。
- Conrad 讲解了 [DeltaDB 如何合并并发编辑](https://delta.dev/blog/future-of-version-control)，详细梳理了并行修改如何达成一致性消解，以及历史版本如何实现高效存储。
- 在[《摆脱工作树的桎梏》（Escaping the tyranny of worktrees）](https://delta.dev/blog/escaping-the-tyranny-of-worktrees)一文中，Conrad 阐释了 Delta 工作树与 Git 工作树的本质区别，并给出了让项目更好适配多 Agent 并行开发的实用建议。
- Franciska 分享了她与团队及 Agent 在同一线程内协同工作的体验——[再也不用把初稿复制到 Google Docs 收集审阅意见，再把反馈一条条粘贴回 Claude 了](https://delta.dev/blog/please-stop-sending-me-google-docs)。

## 结语与预告

以上就是本月通讯的全部内容。如果你好奇接下来还会有什么新动作，这里有一份抢先预告：

- 面向 Zed、Pi 和 Codex 的 DeltaDB 集成，让你无需离开惯用工具即可通过共享线程展开多人协作。
- 智能体客户端协议（ACP）支持，让你可以在 Delta 应用内部接入并使用其他运行框架。
- 云端运行器（Cloud Runners），让你的 Agent 能够脱离本地机器的在线状态限制独立运行。
- 更丰富的团队与组织内共享线程发现机制。
- 依托 Zed 扩展生态，支持更多编程语言的语法高亮。
- 仓库级上下文（Repository-level context），支持将代码一路溯源回产出这段代码的对话过程。更多细节即将揭晓！

我们对这些即将到来的新特性充满期待，迫不及待想把它们带给大家。我们 11 月见！

---

## Related Documents

- [[学习分享/AI资料/The-Diff-October-2026/The-Diff-October-2026-Original-20261105|English Original]]
- [[学习分享/AI资料/AI技术博客索引|AI 技术博客索引]]

---
