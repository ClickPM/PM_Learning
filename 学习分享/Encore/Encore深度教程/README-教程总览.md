---
title: README-教程总览
date: 2026-08-28
tags:
  - AI学习
  - 基础设施
wiki_exclude: true
---

# Encore.ts 深度教程

> 基于 Encore.ts 官方文档、官方教程（REST API / Uptime Monitor）、官方博客（Rust 运行时、TypeScript AI、MCP Deep Dive）与 GitHub `encoredev/skills` 仓库整合编写的中文深度教程，**只覆盖 Encore.ts（TypeScript 变体），不含 Encore.go**。第 17–20 章为本教程重点：Encore 内置的 LLM Rules、Agent Skills、MCP Server 三件套详解与 AI 原生开发工作流，素材含本机真实项目 `encore.ts.ticketBookingB2B` 的落地经验。

> [!info] 本教程的定位
> 这不是对官方文档的逐页搬运，而是面向实践重新组织的中文教程：原语篇（第 3–12 章）以"声明 → 规则 → 实战模式 → 误区"展开，实战篇（第 13–14 章）完整中文化两个官方教程，AI 篇（第 17–20 章）把官方分散在文档与博客的 AI 能力整合为可落地的工作流。示例尽量采用订单/支付/履约等通用业务场景。与 [[学习分享/Encore/Encore 研究摘要|Encore 研究摘要]] 互补：摘要回答"是什么/为什么"，本教程回答"怎么做"。

> [!important] Wiki 编译排除
> 本目录中的全部 Markdown 文档均带有 `wiki_exclude: true`，不会被 wiki-compile 扫描、提炼或写入概念库。

> 版本基准：encore CLI **v1.57+**（2026-08 最新 v1.58.x）。官方文档：https://encore.dev/docs/ts

---

## 一、学习目标

完成本教程后，你应该能够：

1. 解释应用模型 (Application Model)、静态分析与 Rust 运行时如何支撑 Encore 的自动化能力。
2. 用五大原语（Service/API、SQLDatabase、Pub/Sub、Cron、Bucket/Cache）声明式地构建分布式后端。
3. 正确使用类型校验、鉴权三件套、流式 API、中间件与结构化日志。
4. 独立完成 URL 短链与 Uptime 监控两个完整项目，并用 `encore test` 建立零 mock 的测试闭环。
5. 用 `encore gen client` 打通前端类型链路；掌握自托管 Docker 与 Encore Cloud 两条部署路径。
6. 配齐 LLM Rules + Agent Skills + MCP 三层 AI 上下文，按"发现→实现→自验→审查"的标准循环用 AI 开发 Encore 应用。

## 二、章节结构

| 章节 | 核心内容 | 难度 |
|---|---|---|
| [[学习分享/Encore/Encore深度教程/第1章-开篇-EncoreTS定位应用模型与Rust运行时\|第1章：开篇]] | 定位、应用模型、Rust 运行时、五大原语总览 | 入门 |
| [[学习分享/Encore/Encore深度教程/第2章-环境搭建-安装HelloWorld与本地开发仪表盘\|第2章：环境搭建]] | 安装、app create、encore run、本地仪表盘、daemon | 入门 |
| [[学习分享/Encore/Encore深度教程/第3章-服务与API-类型化端点路径参数与错误处理\|第3章：服务与 API]] | api() 全选项、四种签名、APIError 17 码、raw/static | 核心 |
| [[学习分享/Encore/Encore深度教程/第4章-请求校验-类型即校验与参数来源\|第4章：请求校验]] | 类型即校验、校验器、Query/Header/Cookie 参数来源 | 核心 |
| [[学习分享/Encore/Encore深度教程/第5章-数据库-SQLDatabase迁移查询与ORM集成\|第5章：数据库]] | 迁移规则、查询全家族、事务、db CLI、knex/Drizzle | 核心 |
| [[学习分享/Encore/Encore深度教程/第6章-服务架构-微服务拆分与服务间调用\|第6章：服务架构]] | 拆分决策、目录模式、~encore/clients、元数据 | 核心 |
| [[学习分享/Encore/Encore深度教程/第7章-PubSub-主题订阅与事件驱动\|第7章：Pub/Sub]] | Topic/Subscription、投递语义、有序、DLQ、幂等 | 进阶 |
| [[学习分享/Encore/Encore深度教程/第8章-定时任务与密钥-CronJob与Secrets\|第8章：定时任务与密钥]] | CronJob 约束、扫表模式、secret() 与环境解析 | 基础 |
| [[学习分享/Encore/Encore深度教程/第9章-对象存储与缓存-Bucket与CacheCluster\|第9章：对象存储与缓存]] | Bucket 全操作、签名 URL、权限引用、类型安全键空间 | 进阶 |
| [[学习分享/Encore/Encore深度教程/第10章-鉴权-authHandler与Gateway\|第10章：鉴权]] | 三件套、两张行为表、JWT/APIKey/Cookie、测试 mock | 核心 |
| [[学习分享/Encore/Encore深度教程/第11章-流式API-WebSocket三种模式\|第11章：流式 API]] | streamIn/Out/InOut、握手、广播模式、客户端消费 | 进阶 |
| [[学习分享/Encore/Encore深度教程/第12章-中间件CORS日志与元数据\|第12章：横切能力]] | middleware target、CORS、结构化日志、零埋点追踪 | 进阶 |
| [[学习分享/Encore/Encore深度教程/第13章-实战一-URL短链服务\|第13章：实战一]] | URL 短链：官方 REST API 教程完整中文版 | 实战 |
| [[学习分享/Encore/Encore深度教程/第14章-实战二-Uptime监控系统\|第14章：实战二]] | Uptime 监控：3 服务 2 库 1 Cron 1 主题完整走通 | 实战 |
| [[学习分享/Encore/Encore深度教程/第15章-测试与前端集成-encore-test与类型化客户端\|第15章：测试与前端]] | encore test 哲学、五组测试模式、gen client、CORS | 工程 |
| [[学习分享/Encore/Encore深度教程/第16章-部署-自托管Docker与EncoreCloud\|第16章：部署]] | build docker、infra-config、BYOC、CLI 全景速查 | 工程 |
| [[学习分享/Encore/Encore深度教程/第17章-AI原生开发一-为什么Encore对AI友好\|第17章：AI 原生（一）]] | 选择爆炸、-87% 代码、三道防线、三件套总览 | **重点** |
| [[学习分享/Encore/Encore深度教程/第18章-AI原生开发二-LLMRules与AgentSkills详解\|第18章：AI 原生（二）]] | llm-rules init、规则文件解剖、15 个技能、SKILL.md 机制 | **重点** |
| [[学习分享/Encore/Encore深度教程/第19章-AI原生开发三-MCPServer详解\|第19章：AI 原生（三）]] | MCP 19 工具九类、接入配置、四大工作流、安全边界 | **重点** |
| [[学习分享/Encore/Encore深度教程/第20章-AI原生开发四-AI开发实战工作流\|第20章：AI 原生（四）]] | 三层上下文、标准开发循环、反模式、团队落地清单 | **重点** |

## 三、建议路线

- **第一次接触 Encore**：第 1→2→3→4→5 章打底，然后直接做第 13 章实战一。
- **有后端框架经验、想快速评估**：第 1 章 + 第 13、14 章实战 + 第 16 章部署，半天可完成。
- **准备在项目中用 AI 开发**：第 17→18→19→20 章连读（前置要求：至少做过一个实战章），再回头按需补原语章。
- **做技术选型汇报**：第 1 章 + [[学习分享/Encore/Encore 研究摘要|研究摘要]]（对比表与代价分析在摘要里）。
- **日常查手册**：第 3–12 章按原语索引，各章末尾"常见误区"是排错快查表。

## 四、贯穿全书的心智模型

```text
TypeScript 源码（业务代码 + 原语声明）
        ↓  静态分析 (tsparser)
Application Model（服务/API/DB/Topic/Cron/Bucket/Secret 依赖图）
        ↓  同时驱动
本地基础设施 ┃ 云端开通 ┃ API 文档 ┃ 客户端 SDK ┃ 分布式追踪 ┃ 架构图 ┃ MCP 工具
        ↓  运行时
Rust 层（路由/校验/连接池/网关）→ 你的 TypeScript 处理函数
```

> [!warning] 一切自动化的前提是"走原语"
> 绕过原语（直连 pg、手起 Redis 客户端、自拼 HTTP 调兄弟服务）的代码不进应用模型：没有自动开通、没有追踪、没有文档、MCP 看不见。用 Encore 的第一纪律：**所有 I/O 走原语**。

## 五、资料边界

本教程整合的原始来源：Encore.ts 官方文档（primitives / develop / observability / self-host / CLI 各节）、官方教程 Building a REST API 与 Building an Uptime Monitor（仅取 TypeScript 版）、官方博客（Rust Runtime、How AI Agents Want to Write TypeScript、MCP Server Deep Dive）、GitHub `encoredev/skills` 仓库，以及本机项目 `encore.ts.ticketBookingB2B` 的一手落地经验（1053 行官方规则快照、8 个已安装技能、Windows 中文用户名坑、`api.static` 构建期约束等）。早期抓取的官方页面归档见 [[学习分享/Encore/原始资料/00-资料索引|Encore 资料索引]]（2026-04 抓取，AI/MCP 部分以本教程 2026-08 的核实为准）。

---

## Related Documents

- [[学习分享/Encore/Encore深度教程/第1章-开篇-EncoreTS定位应用模型与Rust运行时|第1章：开篇]]
- [[学习分享/Encore/Encore深度教程/第17章-AI原生开发一-为什么Encore对AI友好|第17章：AI 原生开发（一）]]
- [[学习分享/Encore/Encore 研究摘要|Encore 研究摘要]]
- [[学习分享/Encore/原始资料/00-资料索引|Encore 资料索引]]
- [[学习分享/TypeScript深度教程/README-教程总览|TypeScript 深度教程]]

---
