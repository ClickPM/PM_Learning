---
title: Encore.ts Services & APIs
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source:
  - https://encore.dev/docs/ts/primitives/services
  - https://encore.dev/docs/ts/primitives/defining-apis
concepts:
  - "[[Encore五大原语]]"
  - "[[Encore框架]]"
---

# Encore.ts 服务与 API 定义

> [!info] 抓取说明
> 抓取日期：2026-04-28；合并 Services 与 Defining APIs 两份官方文档。

---

## 服务定义

每个服务是一个目录，根处放一个 `encore.service.ts`：

```typescript
import { Service } from "encore.dev/service";
export default new Service("my-service");
```

该目录及其子目录即被 Encore 识别为该服务的代码。

## 多服务目录结构

```
/my-app
├── package.json
├── encore.app
│   ├── hello/
│   │   ├── encore.service.ts
│   │   └── hello.ts
│   └── world/
│       ├── encore.service.ts
│       └── world.ts
```

> "Encore.ts makes it simple to build applications with one or many services, without needing to manually handle the typical complexity of developing microservices."

## 定义 API（最小例子）

```typescript
import { api } from "encore.dev/api";

export const ping = api(
  { method: "POST" },
  async (p: PingParams): Promise<PingResponse> => {
    return { message: `Hello ${p.name}!` };
  },
);
```

Encore 解析源码后即知请求 / 响应 schema，自动校验。

## 暴露控制

| 选项 | 含义 |
|---|---|
| `expose: false`（默认） | **私有 API**，仅其他服务 / cron 可调用 |
| `expose: true` | 公开到互联网 |

## 路径与方法

```typescript
export const getBlogPost = api(
  { method: "GET", path: "/blog/:id/*path" },
  async (params: { id: number; path: string }): Promise<BlogPost> => { /* ... */ }
);
```

支持 `GET / POST / PUT / DELETE / HEAD / PATCH`，路径占位符 `:name`，通配 `*name`。

## 查询参数与请求体

```typescript
import { Query } from "encore.dev/api";

interface Params {
  limit: Query<number>; // 总是 query
  author: string;       // GET/HEAD/DELETE 时是 query，其余是 body
}
```

## Header & Cookie

```typescript
import { Header, Cookie } from "encore.dev/api";

interface Params {
  language: Header<"Accept-Language">;
  settings?: Cookie<"settings">;
}
```

## 自定义状态码

```typescript
import { api, HttpStatus } from "encore.dev/api";

interface Response { msg: string; status: HttpStatus; }

export const endpoint = api(
  { expose: true, method: "GET", path: "/path" },
  async (): Promise<Response> => ({ msg: "Hello", status: HttpStatus.Created })
);
```

## 鉴权与敏感数据

- `auth: true` → 调用 auth handler 校验。
- `sensitive: true` → "Encore automatically redacts all request and response payloads and excludes HTTP headers from traces."

## 服务间调用

> "Microservices without boilerplate: Call APIs in other services like regular functions."

跨服务调用就是普通函数调用，Encore 编译器自动织入分布式 RPC + 追踪。

## Raw 端点

`api.raw()` 暴露原生请求/响应对象，用于 webhook 等需要直接控制 HTTP 的场景。

---
