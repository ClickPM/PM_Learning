---
title: Encore Cloud 平台
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/docs/platform
concepts:
  - "[[Encore Cloud]]"
---

# Encore Cloud 平台概览

> [!info] 抓取说明
> 抓取日期：2026-04-28；来源 Encore 官方文档 Platform 入口。

---

## 定位

> "...a development platform for running production applications in your own AWS or GCP environment."

> "It automates infrastructure provisioning, deployments, and operations, while providing built-in observability including distributed tracing, metrics, and logs."

## BYOC 模型

应用不部署在 Encore 自家基础设施上，而是**部署到用户自己的 AWS / GCP 账号**——Encore Cloud 仅作为控制平面解析 Application Model，并通过 IAM 角色帮你开通对应资源（RDS / SQS+SNS / Fargate / Cloud SQL / Pub/Sub / Cloud Run / GCS / Memorystore 等）。

## 内置可观测性

- Distributed Tracing
- Metrics
- Logs

## 平台能力（来自官方导航 + 主页）

- **Preview Environments**：每个 PR 自动一个完整临时环境
- **Encore Flow**：架构图（实时反映 Application Model）
- **Service Catalog / API Explorer**
- **CI/CD**：自动化构建、部署
- **IAM / RBAC**（团队权限）
- **Cost Insights / Cost Analytics**
- **Secrets Management**
- **Database Migrations 编排**

## 性能宣称

> "Teams using Encore Cloud report 2-3x faster development speed and 93% less time spent on DevOps."

## 与开源框架的关系

Encore 框架本身（Framework + Runtime + Parser + CLI）完全开源（MPL-2.0），可独立使用 + 自行 `encore build docker` 自托管。Encore Cloud 是**可选**的商业 SaaS 控制平面。

---
