---
title: Encore Application Model
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/docs/ts/concepts/application-model
concepts:
  - "[[Encore Application Model]]"
---

# Application Model：静态分析驱动的应用模型

> [!info] 抓取说明
> 抓取日期：2026-04-28；本页是 Encore 框架最核心的抽象。

---

## 核心命题

> "Encore works by using static analysis to understand your application."

Encore 的根机制是：**用一个专用 TypeScript / Go 静态分析器把源码解析为一张依赖图**，这张图（Application Model）同时驱动以下所有产物：

1. 客户端代码生成（type-safe client）
2. 基础设施资源开通（数据库、Pub/Sub、Bucket、Cron）
3. API 文档与 Service Catalog
4. 分布式追踪（trace 自动跨服务）
5. 架构图（Encore Flow）

## 解析对象

- **Services**：每个目录下的 `encore.service.ts`
- **APIs**：`api(...)` 包装的导出函数
- **Databases**：`new SQLDatabase(...)` 调用
- **Pub/Sub Topics**：`new Topic<T>(...)`
- **Subscriptions**：`new Subscription(...)`
- **Cron Jobs**：`new CronJob(...)`
- **Object Storage Buckets**

## 关键约束

> "Any deviation is caught as a compilation error."

因为框架、解析器、编译器**协同设计**，模型可以做到 100% 准确。这与 LangChain/Express 等"通用框架 + 通用工具"的方式相反——Encore 选择牺牲灵活性换取确定性。

## 设计哲学引用

> "When every stack looks different, all tools have to be general purpose."

Encore 的解法：**强制收敛技术栈**，在框架层固化"现代后端最佳实践"，让开发者只写业务逻辑。

## 完全开源

framework + parser + compiler 全部开源（MPL-2.0），见 `github.com/encoredev/encore`。

---
