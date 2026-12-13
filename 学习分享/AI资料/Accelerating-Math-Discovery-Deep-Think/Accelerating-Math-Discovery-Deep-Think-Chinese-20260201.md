---
title: "用 Gemini Deep Think 加速数学与科学发现"
date: 2026-02-01
source: https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/
company: google-deepmind
tags:
  - AI学习
---

> [!abstract] 摘要
> Google DeepMind 宣布 Gemini Deep Think 模式正在数学、物理和计算机科学领域推动研究进展，作为专家研究人员的高级协作工具。该系统通过扩展推理和迭代验证，展现了解决专业级研究问题的能力。其数学研究智能体 Aletheia 已自主解决了此前未解的开放性问题，并在多个学科的 18 个研究课题中取得了重要成果。

> [!info] 来源
> 原文链接: [Accelerating Mathematical and Scientific Discovery with Gemini Deep Think](https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/)
> 发布日期: 2026年2月11日 | 作者: Thang Luong, Vahab Mirrokni
> 英文原文: [[Accelerating-Math-Discovery-Deep-Think-Original-20260201|English Original]]

# 用 Gemini Deep Think 加速数学与科学发现

## 概述

Google DeepMind 宣布，Gemini Deep Think 模式正在数学、物理和计算机科学领域推动研究进展，充当专家研究人员的高级协作者。该系统通过扩展推理和迭代验证，展示了解决专业级研究问题的能力。

## 数学突破

### 性能里程碑

Gemini Deep Think 的高级版本在 2025 年夏季的国际数学奥林匹克竞赛 (IMO) 中达到了金牌水平，随后在国际大学生程序设计竞赛中取得了类似成绩。随着推理时计算量的增加，该模型在 IMO-ProofBench Advanced 测试中的得分最高可达 90%。

### Aletheia：数学研究智能体

DeepMind 开发了一个名为 Aletheia 的专门研究智能体，由 Deep Think 提供支持，具备以下能力：

- 为复杂数学问题生成候选解
- 配备自然语言验证器，用于识别候选解中的缺陷
- 基于验证反馈迭代修订解决方案
- 能够承认失败，从而提高研究效率
- 集成 Google 搜索和网页浏览功能，以导航研究文献并防止虚假引用

该智能体证明，与未优化的方法相比，"可以在更低的推理时计算量下实现更高的推理质量"。

### 研究贡献

Aletheia 推动了多项研究进展：

**自主研究：**
- 在无人干预的情况下，生成了一篇关于算术几何中特征权重的研究论文

**人机协作：**
- 参与了关于独立集和相互作用粒子系统的论文
- 评估了 Bloom 的 Erdos 猜想数据库中的 700 个开放性问题
- 自主解决了四个此前未解的问题，包括 Erdos-1051
- 为其他论文贡献了中间命题

### AI 辅助数学分类体系

研究人员提出了一个按重要性分类贡献的分类体系：

- **Level 0-1:** 自主解决初级和中等难度的问题
- **Level 2:** 涉及人机协作或自主工作的可发表质量成果（已提交至知名期刊）
- **Level 3-4:** 目前尚未实现 -- 重大进展和里程碑式突破

团队指出，他们"目前不声称取得任何 Level 3 或 Level 4 的成果"。

## 物理和计算机科学应用

### 协作框架

第二篇研究论文详细介绍了一种"顾问"模型，人类通过迭代的"直觉证明" (Vibe-Proving) 循环引导 AI 验证直觉并完善证明。关键技术包括：

- **平衡提示 (Balanced Prompting):** 同时请求证明或反驳，以防止确认偏误
- **代码辅助验证 (Code-Assisted Verification):** 使用计算方法验证发现
- **跨学科综合 (Cross-Disciplinary Synthesis):** 通过结构性联系连接不同的科学领域

### 主要研究成果

在多个领域的 18 个研究问题上进行了协作：

1. **最大割和 Steiner 树问题：** 通过将连续数学工具（Kirszbraun 定理、测度论、Stone-Weierstrass 定理）应用于离散优化问题，解决了长期存在的算法瓶颈

2. **在线子模优化：** 通过构造一个特定的三元素反例，推翻了一个关于数据流处理的长期假设，解决了一个十年之久的猜想

3. **机器学习优化：** 提供了数学证明，解释了一种自动惩罚调优技术成功的原因 -- 研究人员此前通过经验发现了该技术，但缺乏理论依据

4. **AI 经济理论：** 利用高级拓扑学和序理论，将 token 拍卖的揭示原理从有理数扩展到连续实数

5. **宇宙弦物理学：** 使用 Gegenbauer 多项式计算包含奇点的引力辐射积分，将无穷级数转化为有限的闭式解

### 发表进展

大约一半的 18 个问题以顶级会议为目标，其中包括一篇已被 ICLR '26 接收的论文。其余大部分发现预计将作为期刊论文提交。

## 科学工作流程变革

该研究展示了科学家工作方式的根本性转变：

- AI 负责知识检索和严格验证
- 科学家专注于概念深度和创造性方向
- 该系统充当人类智力的"力量倍增器"
- 研究人员可以将证明完善、反例发现和跨领域桥接等工作委托给 AI 助手

## 范围与局限性

这项工作建立在 Google 此前在 AI 辅助数学方面的突破之上，代表了与数学家、物理学家和计算机科学家的广泛合作。团队承认，研究成果涵盖"多样化的领域 -- 从信息论和复杂性理论到密码学和机制设计"。

提示词和模型输出已在 GitHub 上公开，供社区复现和审查。

**关键引述：**
"在数学家和科学家的指导下，Gemini Deep Think 正在解决数学、物理和计算机科学领域的专业研究问题。"

---

## Related Documents

- [[Accelerating-Math-Discovery-Deep-Think-Original-20260201|English Original]]

---
