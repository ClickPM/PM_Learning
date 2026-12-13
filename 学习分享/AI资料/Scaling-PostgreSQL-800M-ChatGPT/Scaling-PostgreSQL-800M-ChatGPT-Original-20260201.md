---
title: "Scaling PostgreSQL to 800 Million ChatGPT Users"
date: 2026-02-01
source: https://openai.com/index/scaling-postgresql/
company: openai
tags:
  - AI学习
---

# Scaling PostgreSQL to 800 Million ChatGPT Users

> [!info] 文章信息
> - **来源：** [OpenAI Blog](https://openai.com/index/scaling-postgresql/)
> - **发布日期：** 2026-02-01

---

For years, PostgreSQL has been one of the most critical, under-the-hood data systems powering core products like ChatGPT and OpenAI's API. As our user base grows rapidly, the demands on our databases have increased exponentially, too. Over the past year, our PostgreSQL load has grown by more than 10x, and it continues to rise quickly.

Our efforts to advance our production infrastructure to sustain this growth revealed a new insight: PostgreSQL can be scaled to reliably support much larger read-heavy workloads than many previously thought possible. The system (initially created by a team of scientists at University of California, Berkeley) has enabled us to support massive global traffic with a single primary Azure PostgreSQL flexible server instance and nearly 50 read replicas spread over multiple regions globally. This is the story of how we've scaled PostgreSQL at OpenAI to support millions of queries per second for 800 million users through rigorous optimizations and solid engineering; we'll also cover key takeaways we learned along the way.

## Cracks in our initial design

After the launch of ChatGPT, traffic grew at an unprecedented rate. To support it, we rapidly implemented extensive optimizations at both the application and PostgreSQL database layers, scaled up by increasing the instance size, and scaled out by adding more read replicas. This architecture has served us well for a long time. With ongoing improvements, it continues to provide ample runway for future growth.

It may sound surprising that a single-primary architecture can meet the demands of OpenAI's scale; however, making this work in practice isn't simple. We've seen several SEVs caused by Postgres overload, and they often follow the same pattern: an upstream issue causes a sudden spike in database load, such as widespread cache misses from a caching-layer failure, a surge of expensive multi-way joins saturating CPU, or a write storm from a new feature launch. As resource utilization climbs, query latency rises and requests begin to time out. Retries then further amplify the load, triggering a vicious cycle with the potential to degrade the entire ChatGPT and API services.

Although PostgreSQL scales well for our read-heavy workloads, we still encounter challenges during periods of high write traffic. This is largely due to PostgreSQL's multiversion concurrency control (MVCC) implementation, which makes it less efficient for write-heavy workloads. For example, when a query updates a tuple or even a single field, the entire row is copied to create a new version. Under heavy write loads, this results in significant write amplification. It also increases read amplification, since queries must scan through multiple tuple versions (dead tuples) to retrieve the latest one. MVCC introduces additional challenges such as table and index bloat, increased index maintenance overhead, and complex autovacuum tuning.

## Scaling PostgreSQL to millions of QPS

To mitigate these limitations and reduce write pressure, we've migrated, and continue to migrate, shardable (i.e. workloads that can be horizontally partitioned), write-heavy workloads to sharded systems such as Azure Cosmos DB, optimizing application logic to minimize unnecessary writes. We also no longer allow adding new tables to the current PostgreSQL deployment. New workloads default to the sharded systems.

Even as our infrastructure has evolved, PostgreSQL has remained unsharded, with a single primary instance serving all writes. The primary rationale is that sharding existing application workloads would be highly complex and time-consuming, requiring changes to hundreds of application endpoints and potentially taking months or even years. Since our workloads are primarily read-heavy, and we've implemented extensive optimizations, the current architecture still provides ample headroom to support continued traffic growth. While we're not ruling out sharding PostgreSQL in the future, it's not a near-term priority given the sufficient runway we have for current and future growth.

## Key optimizations

### Connection management

One of the first bottlenecks we hit was connection management. With nearly 50 read replicas and thousands of application instances, the number of database connections grew rapidly. We implemented PgBouncer as a connection pooler in front of every PostgreSQL instance, dramatically reducing the connection overhead on the database servers.

### Query optimization

We invested heavily in query optimization, identifying and rewriting the most expensive queries. This included adding missing indexes, rewriting complex joins, and implementing materialized views for frequently accessed aggregations. We also built internal tooling to automatically detect query regressions and alert on-call engineers.

### Caching strategy

We implemented a multi-layer caching strategy with Redis and in-application caches to reduce the load on PostgreSQL. The caching layer handles the majority of read traffic, with PostgreSQL serving as the source of truth for cache misses and writes.

### Replica routing

We built intelligent replica routing that distributes read traffic across replicas based on their current load and replication lag. This ensures that no single replica becomes a bottleneck and that users always get fresh data.

## Lessons learned

1. **PostgreSQL can scale further than you think.** With proper optimization, a single-primary PostgreSQL architecture can support massive scale.

2. **Monitoring is everything.** Detailed monitoring of query patterns, connection pools, and replication lag was essential for identifying and resolving issues before they became outages.

3. **Invest in tooling early.** Automated query analysis, regression detection, and deployment tooling paid for themselves many times over.

4. **Plan for failure modes.** Understanding how PostgreSQL behaves under extreme load helped us build resilience into our architecture.

PostgreSQL continues to be a cornerstone of OpenAI's infrastructure, and we're excited to continue pushing its boundaries as we scale to serve even more users.
