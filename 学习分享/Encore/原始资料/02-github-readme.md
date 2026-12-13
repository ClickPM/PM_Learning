---
title: encoredev/encore GitHub 简介
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://github.com/encoredev/encore
concepts:
  - "[[Encore框架]]"
---

# encoredev/encore 仓库归档

> [!info] 抓取说明
> 抓取日期：2026-04-28；版本：**v1.56.7**（2026-04-23 发布）。

---

## 项目描述

> "Open source framework for building robust type-safe distributed systems with declarative infrastructure."

## 三层组件

| 层 | 角色 |
|---|---|
| **Framework** | TypeScript / Go 框架，把基础设施资源表达为类型安全对象（service、api、SQLDatabase、Topic、CronJob 等）。 |
| **Local Dev Tools** | Encore CLI 自动起本地基础设施 + 开发仪表板（trace、API 探索、服务目录、架构图、数据库工具）。 |
| **DevOps Platform**（可选） | Encore Cloud：解析应用自动在用户 AWS/GCP 账号开通基础设施，提供 preview env、tracing、metrics、cost analytics。 |

## 内置基础设施原语

- SQL Databases
- Pub/Sub
- Caching
- Cloud Storage Buckets
- Cron Jobs
- Secrets
- Service discovery & networking

## 云后端映射

| 原语 | AWS | GCP | 本地 |
|---|---|---|---|
| 数据库 | RDS | Cloud SQL | PostgreSQL (Docker) |
| Pub/Sub | SQS+SNS | Pub/Sub | NSQ |
| 计算 | Fargate | Cloud Run | encore run |
| 对象存储 | S3 | GCS | 本地 |
| 缓存 | ElastiCache | Memorystore | 本地 Redis |

## 语言版本

- **Encore.ts**：TypeScript / Node.js（也支持 Bun）。
- **Encore.go**：Go。
- 两者**共享同一套基础设施原语**与云后端抽象。

## 部署模型

- **Encore Cloud**：托管 + BYOC（应用部署到你自己的 AWS/GCP）。
- **Self-Hosted**：`encore build docker` 输出标准 Docker 镜像。
- **Kubernetes**：直接部署到现有集群。

## 关键营销原话

> "Write your application once, then deploy it anywhere without code changes."

> "Microservices without boilerplate: Call APIs in other services like regular functions."

> "...reduces coupling compared to traditional Infrastructure-as-Code."

## 仓库统计

| 项 | 数据 |
|---|---|
| Stars | 11,900 |
| Forks | 570 |
| License | **MPL-2.0** |
| Latest Release | v1.56.7（2026-04-23） |
| Total Releases | 149 |
| 主语言占比 | Go 57.2% / Rust 40.5% / TypeScript 1.9% |

## 安装

```bash
# macOS
brew install encoredev/tap/encore

# Linux
curl -L https://encore.dev/install.sh | bash

# Windows
iwr https://encore.dev/install.ps1 | iex
```

## Quickstart

```bash
# TypeScript
encore app create --example=ts/hello-world

# Go
encore app create --example=hello-world
```

## 仓库目录（顶层）

`/cli`、`/docs`、`/e2e-tests`、`/internal`、`/pkg`、`/proto`、`/runtimes`（Rust core + JS bindings）、`/tsparser`（TypeScript 静态分析器）、`/v2`。

## 团队背景

创始团队来自 **Spotify** 与 **Google**。

---
