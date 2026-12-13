---
title: "Rakuten fixes issues twice as fast with Codex"
author: OpenAI
date: 2026-03-11
source: https://openai.com/index/rakuten
company: openai
tags:
  - AI学习
---

> [!info]
> 原文来源：OpenAI。主题聚焦于乐天如何将 Codex 嵌入工程体系，用于提速、提质与增强自治开发。

[Rakuten](https://www.rakuten.com/) is a global innovation company operating across e-commerce, fintech, and mobile communications, serving both consumers and merchants at massive scale. With 30,000 employees worldwide, its engineering teams ship across a large, complex product ecosystem where both speed and reliability are essential.

That’s why Yusuke Kaji, General Manager of AI for Business at Rakuten, has spent the past year pushing agentic workflows deeper into how teams plan, build, and validate software. Codex—the coding agent from OpenAI—has become a core part of Rakuten’s engineering stack, especially where the company needs to move faster without compromising security.

Over the past year, Rakuten engineers have used Codex across operations and software delivery to compress incident response, including roughly a 50% reduction in mean time to recovery (MTTR), strengthen CI/CD with automated code review and vulnerability checks, and support more autonomous development on complex projects.

“Speed without safety is not success,” Kaji says.

## Three engineering priorities

Rakuten frames its AI engineering agenda around three operational priorities:

- Build faster: Teams use Codex in operational workflows, including KQL-based monitoring and diagnosis, to accelerate root-cause analysis and remediation, helping compress MTTR by up to 50%.
- Build safer: Codex is invoked in CI/CD for code review and vulnerability checks, applying internal standards automatically so teams can ship quickly with guardrails.
- Operate smarter: Codex drives larger, ambiguous projects from partial specifications toward working implementations, reducing dependence on perfectly-defined requirements and shortening delivery cycles from quarters to weeks.

Codex maps directly to each priority as a dependable agent within a broader engineering toolkit.

## Faster incident response

At Rakuten, speed is not just about feature throughput; it also includes recovery time when things break. Teams use KQL, Azure’s query system for logs and telemetry, to monitor APIs and analyze system signals. Codex works alongside these workflows to identify likely root causes and suggest fixes, shortening the path from alert to remediation.

From a site reliability engineering perspective, this reduces the manual effort of stitching together queries, logs, and patches. Engineers can focus more on validating and deploying fixes. Rakuten estimates this approach can reduce MTTR by approximately 50%, which is why OpenAI summarizes the case as “fixing issues twice as fast.”

## Safer CI/CD

As delivery accelerates, review and deployment often become bottlenecks. Rakuten addresses this by integrating Codex directly into its CI/CD pipeline.

Codex performs code review and vulnerability checks before changes reach production. Rakuten supplies its internal coding principles and standards so that Codex’s reviews align with company expectations.

The result is that safety checks happen consistently and automatically, enabling teams to move faster without lowering engineering standards.

## More autonomous development

Rakuten’s third focus area is “AI-nization,” meaning a move toward more autonomous execution. Codex is used not only for maintenance and review, but also for carrying larger, ambiguous projects end-to-end. Instead of waiting for perfectly specified requirements, Codex can move forward from partial requirements and produce usable implementation artifacts.

The article gives a concrete example: building a mobile app version of an existing web-based AI agent service. According to the post, Codex implemented the full specification, including a Python/FastAPI backend and a Swift/SwiftUI iOS app with the required backend APIs, without step-by-step human instruction. Rakuten says this reduced a project timeline from roughly one quarter to a matter of weeks.

## Changing the engineer’s role

As Codex takes on more code generation work, Rakuten is shifting the role of engineers. The emphasis moves away from checking every line of code and toward defining clearer specifications and establishing measurable verification criteria.

In other words, engineers increasingly act as spec writers, reviewers of outcomes, and owners of validation standards.

## Takeaway

This case study is less about a single product announcement and more about a pattern: treating coding agents as infrastructure components inside engineering workflows. Rakuten uses Codex across incident response, CI/CD governance, and autonomous project delivery, showing how an organization can combine speed, safety, and execution autonomy rather than choosing only one.
