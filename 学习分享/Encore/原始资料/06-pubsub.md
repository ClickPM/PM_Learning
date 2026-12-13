---
title: Encore.ts Pub/Sub
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/docs/ts/primitives/pubsub
concepts:
  - "[[Encore五大原语]]"
---

# Encore.ts Pub/Sub 原语

> [!info] 抓取说明
> 抓取日期：2026-04-28。

---

## Topic 声明

```typescript
import { Topic } from "encore.dev/pubsub";

export interface SignupEvent { userID: string; }

export const signups = new Topic<SignupEvent>("signups", {
  deliveryGuarantee: "at-least-once",
});
```

## 发布

```typescript
const messageID = await signups.publish({ userID: id });
```

## 订阅

```typescript
import { Subscription } from "encore.dev/pubsub";

const _ = new Subscription(signups, "send-welcome-email", {
  handler: async (event) => { /* ... */ },
});
```

每个 Subscription 独立消费一份事件流。慢消费者只阻塞自己，不影响其他订阅者。

## 失败处理 / DLQ

失败按 retry policy 重试，超过上限进入 **dead-letter queue**，等修复后人工重放。

## 投递语义

| 选项 | 含义 |
|---|---|
| `at-least-once`（默认） | 可能重复投递，handler 必须幂等 |
| `exactly-once` | 基础设施级别精确一次（仍存在罕见网络异常导致重投的边界情况） |

云吞吐上限：
- `exactly-once`：AWS 300 msg/s，GCP 3,000+ msg/s
- 有序投递：AWS 300 msg/s，GCP 1 MBps / ordering key

## 消息属性

```typescript
import { Topic, Attribute } from "encore.dev/pubsub";

export interface SignupEvent {
  userID: string;
  source: Attribute<string>; // 作为 KV 头部，不进入 JSON body
}
```

## 有序 Topic

```typescript
export const cartEvents = new Topic<CartEvent>("cart-events", {
  deliveryGuarantee: "at-least-once",
  orderingAttribute: "shoppingCartID",
});
```

同一 ordering key 内的消息**按序处理**（会有 head-of-line 阻塞代价）。

## Topic 引用（跨服务）

```typescript
import { Publisher } from "encore.dev/pubsub";
const ref = cartEvents.ref<Publisher>();
// ref.publish() 可用
```

目前仅支持 `Publisher` 权限。

## 后端实现

| 环境 | 实现 |
|---|---|
| 本地 | NSQ |
| AWS | SNS + SQS |
| GCP | Cloud Pub/Sub |

由 Encore 的 Rust 运行时统一抽象，开发者代码不变。

---
