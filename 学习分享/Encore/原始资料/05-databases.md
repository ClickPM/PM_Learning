---
title: Encore.ts SQL Databases
date: 2026-04-28
tags:
  - AI学习
  - 基础设施
source: https://encore.dev/docs/ts/primitives/databases
concepts:
  - "[[Encore五大原语]]"
---

# Encore.ts SQL Databases 原语

> [!info] 抓取说明
> 抓取日期：2026-04-28。

---

## 声明数据库

```typescript
import { SQLDatabase } from "encore.dev/storage/sqldb";

const db = new SQLDatabase("todo", {
  migrations: "./migrations",
});
```

构造参数：数据库名 + 迁移目录路径。

## Migrations 文件命名

`<number>_<description>.up.sql`，按数字升序：

```
todo/
├── migrations/
│   ├── 1_create_table.up.sql
│   └── 2_add_field.up.sql
├── todo.ts
└── todo.test.ts
```

## 查询 API

| 方法 | 用途 |
|---|---|
| `db.query` | 异步迭代器，逐行处理 |
| `db.queryRow` | 单行或 null |
| `db.queryAll` | 数组 |
| `db.rawQuery / rawQueryRow / rawQueryAll` | 原生 SQL + 占位符 |

```typescript
const all = await db.query`SELECT * FROM todo_item`;
for await (const item of all) { /* ... */ }

const row = await db.queryRow`SELECT title FROM todo_item WHERE id = ${id}`;

const row2 = await db.rawQueryRow(
  "SELECT title FROM todo_item WHERE id = $1",
  id
);
```

## 写入

```typescript
await db.exec`
  INSERT INTO todo_item (title, done) VALUES (${title}, false)
`;
```

## 事务

实现 `AsyncDisposable`，未 commit 自动回滚：

```typescript
await using tx = await db.begin();
await db.exec`INSERT INTO todo_item ...`;
await db.exec`INSERT INTO todo_item ...`;
await tx.commit();
```

## 本地 PostgreSQL 自动开通

`encore run` 启动后用 Docker 拉起 `encoredotdev/postgres` 镜像（已含 `pgvector`、`PostGIS`）。要求本机已装 Docker。

## ORM 兼容性

支持 **Prisma**、**Drizzle** 等基于标准 SQL driver + 纯 SQL migration 的 ORM。Encore 不提供独立 ORM，由你自己挑。

---
