---
title: Rust Runtime for TypeScript（官方博客）
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/blog/rust-runtime
concepts:
  - "[[Encore Rust运行时]]"
---

# What We Learned Building a Rust Runtime for TypeScript

> [!info] 抓取说明
> 抓取日期：2026-04-28；来源 Encore 官方博客。

---

## 三段式架构

| 组件 | 角色 |
|---|---|
| `runtimes/core`（Rust） | HTTP 接收/路由、请求解析与校验、响应序列化、DB 连接池、Pub/Sub、追踪、指标、对象存储、缓存、Pingora 网关 |
| `runtimes/js`（NAPI bindings） | Node.js ↔ Rust 桥接 |
| `tsparser`（Rust） | TypeScript 静态分析，提取 Application Model |

## 引用原文

> "Node.js (or Bun, which we also support) starts the process and imports the Encore library as a native module. The library then takes over infrastructure concerns."

> "...the full HTTP request lifecycle (routing, request parsing and validation, response serialization), database connection pooling and querying, pub/sub across three cloud providers, distributed tracing, metrics collection, object storage, caching, and an API gateway powered by Pingora."

## 关键工程细节

- **Rust → JS 调用**：fork 了 napi-rs 的 `ThreadSafeFunction`，捕获返回值并把 JS Promise 桥到 tokio future。
- **`CancellationGuard`**：处理 Rust future 提前 drop 但 JS handler 还在跑的边界（保证 trace 正常关闭，比如超时）。
- **三家云的 Pub/Sub**：用 trait object（`Arc<dyn Topic>`），不用泛型，避免代码膨胀。
- **自定义二进制 trace 协议**：替换 protobuf，使用 varint 编码 + 单调时间锚点，避免时钟漂移，降低海量 trace 的数据开销。
- **嵌入式 API 网关**：把 Cloudflare 的 **Pingora** 直接嵌入运行时，TypeScript auth handler 在网关里同步执行，免去独立代理与序列化开销。

## 性能基准（150 并发，5 次取最优）

| 框架 | req/s | P99 latency |
|---|---|---|
| **Encore.ts** | **121,005** | **2.3 ms** |
| Bun + Zod | 101,611 | 3.7 ms |
| Elysia + TypeBox | 82,617 | — |
| Fastify + Ajv | 62,207 | 4.1 ms |
| Express + Zod | 15,707 | 11.9 ms |

> "9x the throughput of Express.js with 80% less latency"

校验在 Rust 层用预先抽出的类型信息执行，**非法请求根本不进 JS 层**——也是缓解 DoS 的副作用。

## 代码量与开发周期

- Rust runtime：**67,077 LOC**
- Go runtime（与 Rust 共存）：**42,629 LOC**
- 开发周期：**约 2 年**

## 团队复盘

- 早期应建立结构化错误类型（不只用 `anyhow::Context`）
- OpenTelemetry 适配器应优先做
- TypeScript 类型解析强烈依赖 **snapshot testing**（防回归非常有效）

## 关于"Rust for Go"

> "Memory ownership at the Go-Rust boundary is tricky when Go can move objects during GC, and cgo has its own performance overhead."

短期内 Go runtime 会保留独立的 Go 实现。

---
