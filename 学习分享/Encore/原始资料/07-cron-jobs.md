---
title: Encore.ts Cron Jobs
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/docs/ts/primitives/cron-jobs
concepts:
  - "[[Encore五大原语]]"
---

# Encore.ts Cron Jobs 原语

> [!info] 抓取说明
> 抓取日期：2026-04-28。

---

## 声明

```typescript
import { CronJob } from "encore.dev/cron";

const _ = new CronJob("welcome-email", {
  title: "Send welcome emails",
  every: "2h",
  endpoint: sendWelcomeEmail,
});

export const sendWelcomeEmail = api({}, async () => {
  // 实现
});
```

第一个参数（unique ID）跨重构持续标识同一个 Cron Job。

## 调度格式

- **`every`**：周期性间隔，必须能整除 24h（`10m` / `6h` 合法，`7h` 非法）。
- **`schedule`**：标准 cron 表达式：

```typescript
const _ = new CronJob("accounting-sync", {
  schedule: "0 4 15 * *", // 每月 15 日 04:00 UTC
  endpoint: accountingSync,
});
```

## 关键约束

- **不在本地 / preview 环境运行**（仅生产）
- 免费档：每小时最多 1 次（具体分钟随机化）
- endpoint **必须幂等**且**不接受参数**
- `expose: true / false` 都支持

---
