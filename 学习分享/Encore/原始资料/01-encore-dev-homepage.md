---
title: encore.dev 主页内容
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/
concepts:
  - "[[Encore框架]]"
---

# encore.dev 主页内容归档

> [!info] 抓取说明
> 抓取日期：2026-04-28；保留官方文案的原话引用。

---

## 项目定位

> "Batteries included TypeScript framework for building distributed systems"

> "Define services and infrastructure in code using structured patterns. Encore automates provisioning, wiring, documentation, and observability."

## 核心价值主张（首屏）

1. **基础设施即代码（声明式）**："Declare what your application needs directly in TypeScript, and Encore automatically provisions it."
2. **零配置本地开发**："No Docker Compose. No config files. No manual setup."
3. **性能宣称**：相对 Express.js **9× faster**——基准 121,005 req/s（Encore.ts）vs 15,707 req/s（Express）。
4. **自动化开发者工具**：自动生成文档、架构图、分布式追踪，无需手动埋点。
5. **生态兼容**："No npm dependencies"，但与 Node.js 生态完全兼容。

## Encore.ts vs Encore.go

主页同时陈列两个变体：
- **Encore.ts**：TypeScript 后端框架（首页主推）。
- **Encore.go**：Go 后端框架，提供等价的基础设施原语。

## 内置基础设施原语（Built-in Primitives）

- PostgreSQL Databases
- Pub/Sub Messaging
- Object Storage
- Cron Jobs
- Secrets Management
- Caching

## 开发者工具

- **Service Catalog**：API 探索器
- **Real-time Architecture Diagrams**：实时架构图（Encore Flow）
- **Distributed Tracing**：内置，无需埋点
- **Local Dev Dashboard**：本地仪表板
- **Type-safe API schemas**：类型安全 API
- **Hot reload**

## 部署模型

- **本地**：`encore run` 自动起服务，自动开 Postgres / NSQ Docker 容器。
- **Encore Cloud（可选托管平台）**：把应用解析后供给到用户自己的 AWS/GCP 账号（BYOC）。
- **兼容**：AWS、GCP、DigitalOcean、Kubernetes、GitHub、Vercel、Netlify。

## 开源与许可证

- GitHub stars：**11,900+**
- 100+ contributors
- License: **MPL-2.0**（Mozilla Public License 2.0）

## 客户引用

- **Groupon**：开发速度提升 2–3×、项目周期缩短 90%。
- **Bookshop.org**：DevOps 时间减少 95%。
- **Echo**：肯定其面向服务的模式与基础设施抽象。

---
