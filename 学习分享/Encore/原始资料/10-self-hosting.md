---
title: Encore.ts 自托管 / Docker 构建
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/docs/ts/self-host/build
concepts:
  - "[[Encore Cloud]]"
---

# Encore.ts 自托管 / Docker 构建

> [!info] 抓取说明
> 抓取日期：2026-04-28。

---

## 构建 Docker 镜像

```bash
encore build docker MY-IMAGE:TAG
```

> "This is exactly the same code path that Encore's CI system uses to build Docker images, ensuring compatibility."

## 常用参数

| 参数 | 用途 |
|---|---|
| `--base` | 自定义基础镜像（默认 Go 用 `scratch`，TS 用 `node:slim`） |
| `--services=svc1,svc2` | 仅打包指定服务 |
| `--gateways=...` | 控制内置网关 |
| `--arch=arm64` | 跨架构构建 |
| `--config=infra-config.json` | **基础设施配置文件**（部署期注入） |

应用默认监听 `8080`，可通过环境变量 `PORT` 覆盖。

## 基础设施配置（infra config）

部署期通过 JSON 配置文件告诉运行时连接哪个 Postgres / Pub/Sub / Bucket / Secret 后端——同一镜像可投放到任意 K8s / VM / Cloud Run 环境，**不改代码，仅改配置**。

## 部署目标

- 任意 Docker 容器编排平台（K8s / Nomad / ECS / Cloud Run / Fly / Railway / DigitalOcean App Platform）
- 文档单独有 DigitalOcean、Railway 的部署指引

---
