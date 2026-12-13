---
title: PM_Learning
type: 首页
status: active
tags:
  - 索引
  - AI学习
---

# PM_Learning

一个 AI 原生产品经理的公开学习仓库：沉淀从模型、工具、上下文到运行时与产品化落地的系统学习路线，拆解主流 Agent Harness 的源码与设计哲学，并归档持续追踪的 AI 技术文章、外部原文与分享稿。

> [!abstract] 怎么用这个仓库
> - **想系统学**：从 [[学习分享/Agent基础知识/README-学习路线|Agent 基础知识学习路线]] 进入，按 14 个阶段读讲义、做实践。
> - **想拆一个 Harness**：直接进 Pi、Claude Code、Codex、DeepSeek Harness、Zed Agent 等系列的教程总览。
> - **想找一篇文章**：[[学习分享/AI资料/AI技术博客索引|AI 技术博客索引]] 按主题与日期组织归档；原始剪藏在 `Raws/`。
> - **想把笔记发成站点**：[[.agents/skills/notes-package-builder/SKILL|notes-package-builder]] 把 Markdown 语料打包为可发布的 Notes 交付包并自检。

## 目录地图

```text
PM_Learning/
├── 学习分享/            # 体系化教程、专题研究与分享稿
│   ├── Agent基础知识/   # 14 阶段学习路线（讲义 + 实践）+ 术语表 + 资料索引
│   ├── Pi/              # Pi Agent 框架深度教程
│   ├── Claude Code Harness/
│   ├── Codex Harness/
│   ├── DeepSeek Harness/
│   ├── Zed Agent/
│   ├── Harness Engineering/   # 横向研究报告与原始资料
│   ├── TypeScript深度教程/
│   ├── Rust深度教程/
│   ├── Encore/          # Encore 框架研究与深度教程
│   ├── AI native软件工程教程/
│   ├── AI资料/          # AI 技术博客中英归档与索引
│   └── 内容分享/        # 可直接讲述的分享稿（定稿版）
├── Raws/                # 外部原文剪藏（按原文标题存放）
├── 通用知识/            # Obsidian 语法速查、提示词模板等工具笔记
├── 外部活动/            # 线下活动纪要
└── .agents/skills/notes-package-builder/   # 笔记打包技能（计划 JSON + 构建/校验脚本）
```

## 系列入口

### Agent 与 Harness

| 系列 | 入口 | 内容 |
|---|---|---|
| Agent 基础知识（14 阶段） | [[学习分享/Agent基础知识/README-学习路线\|学习路线]] · [[学习分享/Agent基础知识/术语表-Agent与Harness核心词汇\|术语表]] · [[学习分享/Agent基础知识/资料索引-外部权威资料清单\|资料索引]] | 从能力盘点、LLM 基础、模型 API 与结构化交互、RAG 与上下文工程、Agent Loop、工具契约、Harness 内核、Runtime、Memory、Planning、多 Agent、评测、安全治理、产品设计、产品化落地到综合项目；每阶段一份讲义加一份实践 |
| Pi 深度教程 | [[学习分享/Pi/README-教程总览\|Pi 教程总览]] | 最小 Agent 内核：三层架构、Agent Loop、模型调用、工具与消息系统、事件驱动、上下文与压缩、会话管理、扩展系统与测试模式 |
| Claude Code Harness | [[学习分享/Claude Code Harness/README-教程总览\|教程总览]] | npm 包骨架、query 循环、提示词装配、上下文压缩、权限与钩子、Agent 调度与扩展面 |
| Codex Harness | [[学习分享/Codex Harness/README-教程总览\|教程总览]] | 多 crate 工程骨架、Task/Turn/Step 三级循环、模型客户端、跨平台沙箱、审批策略与会话持久化 |
| DeepSeek Harness | [[学习分享/DeepSeek Harness/README-教程总览\|教程总览]] | 全插件化底座、Profile 与 Patch 分层、Seam 架构、五段工具流水线、事件溯源会话与权限防线 |
| Zed Agent | [[学习分享/Zed Agent/README-教程总览\|教程总览]] | ACP 协议层、Thread 状态机、消息与事件流、多模型抽象、编辑内核与三层沙箱 |
| Harness Engineering | [[学习分享/Harness Engineering/Harness Engineering 研究报告\|研究报告]] | 横向研究：主流 Harness 的设计哲学、上下文工程与构建最佳实践对照 |

### 编程语言与框架深潜

| 系列 | 入口 | 内容 |
|---|---|---|
| TypeScript 深度教程 | [[学习分享/TypeScript深度教程/README-教程总览\|教程总览]] | 类型建模、高级类型、工程化、模块与发布策略，并附官方 Handbook 与工具链资料归档 |
| Rust 深度教程 | [[学习分享/Rust深度教程/README-教程总览\|教程总览]] | 所有权与借用、抽象能力、并发、异步与工程化，含多线程 Web 服务器与 Mini-Redis 综合实战 |
| Encore | [[学习分享/Encore/Encore 研究摘要\|研究摘要]] · [[学习分享/Encore/Encore深度教程/README-教程总览\|深度教程]] | 声明式后端框架：服务与 API、数据库、PubSub、定时任务、部署与 AI 原生开发工作流 |

### AI 学习方法与技术博客归档

| 内容 | 入口 |
|---|---|
| AI native 软件工程教程 | [[学习分享/AI native软件工程教程/课程目录AI native软件工程师\|课程目录]]（7 篇：AI 时代如何学技术、AI 原生开发与开源、分层构建等） |
| AI 技术博客归档（中英对照，持续增量） | [[学习分享/AI资料/AI技术博客索引\|AI 技术博客索引]] |

### 分享稿（内容分享，均为定稿）

| 主题 | 文件 |
|---|---|
| Karpathy 的 LLM Wiki 方法论：复利工程与知识开放 | [[学习分享/内容分享/karpathy的LLM-wiki方法论与我们的实践/Karpathy的LLM-Wiki方法论与我们的实践-v3.0\|定稿 v3.0]] |
| Pi 实战：从最小内核到个性化 AI 工作站 | [[学习分享/内容分享/pi实战/Pi实战-从最小内核到我们的个性化AI工作站\|Pi 实战]] |
| 四大 Agent Harness 对比：技术选型、设计思想与构建最佳实践 | [[学习分享/内容分享/四大Agent Harness对比/四大Agent Harness对比-技术选型、设计思想与构建最佳实践\|Harness 对比]] |
| 远程控制自动化开发（培训分享） | [[学习分享/内容分享/远程控制自动化开发/远程控制自动化开发-培训分享\|培训分享]] |
| 从本地 Coding Agent 到长时间运行的 Personal Agent | [[学习分享/内容分享/长时间运行Agent与Personal-Agent产品设计/从本地Coding-Agent到长时间运行的Personal-Agent\|Personal Agent 产品设计]] |
| AI 工具订阅方法 | [[学习分享/内容分享/AI工具订阅方法/AI 工具订阅方法\|订阅方法]] |

### 外部原文与工具笔记

- `Raws/`：外部原文剪藏，按原文标题存放，例如 [[Raws/Thread by @karpathy|Karpathy 的 LLM 知识库推文]]、[[Raws/How the Open Knowledge Format can improve data sharing|开放知识格式发布原文]]、[[Raws/The new rules of context engineering for Claude 5 models|上下文工程新规则]] 等；
- [[通用知识/Obsidian-markdown相关/Obsidian-markdown语法|Obsidian Markdown 语法速查]]；
- 提示词模板：[[通用知识/提示词模板/claude-code skill 生成提示词|claude-code skill 生成提示词]]。

### 外部活动

| 日期 | 活动 | 纪要 |
|---|---|---|
| 2026-11-28 | GrokBot 合肥 Meetup | [[外部活动/2026-11-28-GrokBot合肥Meetup/2026-11-28 GrokBot 合肥 Meetup 活动纪要\|活动纪要]]（多 Agent 岗位分工、额度治理与团队中转枢纽实践） |

## 如何新增内容

1. 教程或系列 → `学习分享/<主题>/`，系列写 `README-教程总览.md` 串起各章；
2. 外部原文 → `Raws/<原文标题>.md`，单个系列的大型归档放 `学习分享/AI资料/` 并更新索引；
3. 分享稿 → `学习分享/内容分享/<主题>/`，只保留定稿版；
4. 工具用法与提示词 → `通用知识/<子主题>/`；
5. 外部活动 → `外部活动/<YYYY-MM-DD-活动名>/`，纪要放在目录内（大体积附件不进仓库）；
6. 仓库内引用使用双链 `[[目录/文件名|显示名]]`（表格内管道符写为 `\|`）；外部网页使用普通 Markdown 链接。

## 仓库约定

- 本仓库是 Obsidian 知识库，写作与引用约定见 [[AGENTS|AGENTS.md]]；
- 公开仓库卫生：不提交凭据、私有地址、内部系统名称与未脱敏的业务案例，示例一律使用通用场景；
- 把 `学习分享/` 打包为 Notes 发布包时使用 [[.agents/skills/notes-package-builder/SKILL|notes-package-builder]] 技能，先构建校验、再单独发布。

---

## Related Documents

- [[AGENTS|AGENTS.md — 仓库结构与写作约定]]
- [[学习分享/Agent基础知识/README-学习路线|Agent 基础知识学习路线]]
- [[.agents/skills/notes-package-builder/SKILL|notes-package-builder 技能说明]]

---
