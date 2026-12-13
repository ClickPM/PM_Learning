---
title: "我的 Agents 如何在生产中自愈"
author: Vishnu Suresh
date: 2026-04-03
source: https://blog.langchain.com/production-agents-self-heal/
company: langchain
tags:
  - AI学习
  - agent
  - harness
concepts:
  - "[[Agent自愈]]"
---

> [!abstract] 核心要点
> 1. **部署后最难的不是发版，而是快速识别回归、定位原因并闭环修复。**
> 2. **LangChain 把 build failure 检查、服务端回归监控和 coding agent 修复串成自动化流水线。**
> 3. **系统使用 7 天 baseline + 60 分钟部署后窗口，并用 Poisson 检验判断错误是否显著异常。**
> 4. **一旦确认真实问题，就触发 Open SWE 自动修复并提 PR。**

> [!info] 原文链接
> [[Production-Agents-Self-Heal/Production-Agents-Self-Heal-Original-20260403|English Original]] — LangChain Blog, by Vishnu Suresh

这篇文章讲的是一个非常“生产味”的问题：**发版之后怎么办？** 代码上线本身并不总是最难的，真正让人头疼的是，如何快速发现是不是刚刚那次部署引入了回归、如何判断问题是不是新改动造成的、以及怎样在用户还没明显感知前把修复闭环起来。作者给出的答案是一条“自愈式部署流水线”。
整套流程围绕 GTM Agent 展开。它本身基于 Deep Agents 构建，通过 LangSmith Deployments 部署，而真正负责自动修复的是内部 coding agent——Open SWE。自愈链路在每次部署到生产后触发，主要分成两条路径：一条检查 Docker build 是否立即失败，另一条在部署后的时间窗口里观察服务器侧错误是否显著上升。只要任一路径确认问题成立，就把上下文交给 Open SWE，让它研究代码库、生成修复并自动提 PR。
文中对“如何判断这是回归而不是噪声”写得尤其细。生产环境本来就会有背景错误率，比如网络超时、第三方 API 波动、暂态失败等，所以不能简单地看“有没有报错”。作者先收集过去 7 天的错误日志，把 UUID、时间戳和长数字等变量归一化成 error signature，形成 baseline；然后再观察当前 revision 在部署后 60 分钟内的错误分布。为了比较这两个不同时间尺度的数据，他们采用了 **Poisson 分布检验**：如果某个签名在观察窗口里的实际次数显著高于基线预测值（p < 0.05），就标记为潜在回归。对于 baseline 中完全不存在的新错误，则看它是否在窗口期重复出现。
一旦 build 失败或服务端回归被确认，系统就会把相关日志、最近提交与 diff 一并交给 Open SWE。这样，修复 agent 不需要从零猜问题，而是拿着相对明确的故障上下文开始工作。整个过程实现的是“检测—归因—修复—提 PR”的自动闭环。
这篇文章的价值在于，它把“生产自愈”从概念讲到了具体工程实现：不是笼统说让 agent 自己修 bug，而是把监控、统计判断、上下文打包和代码修复串成了一条能落地的流水线。

---

## Related Documents

- [[学习分享/AI资料/AI技术博客索引]]
