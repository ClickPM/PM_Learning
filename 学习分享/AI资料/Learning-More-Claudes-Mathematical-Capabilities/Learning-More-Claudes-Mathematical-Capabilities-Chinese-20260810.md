---
title: "深入探索 Claude 的数学能力：攻坚黎曼猜想意外突破临界线零点比例下界"
author: Anthropic
date: 2026-08-10
source: https://www.anthropic.com/research/riemann-zeta
company: anthropic
wiki_exclude: true
tags:
  - AI学习
  - math
  - reasoning
---

> [!abstract] 要点速览
> - **历史性数学下界突破**：Anthropic 未发布的 Claude 研究版本在尝试攻克数学界千禧难题“黎曼猜想”（Riemann hypothesis）的过程中，意外在解析数论核心问题上取得突破，将黎曼 zeta 函数（Riemann zeta function）位于临界线上的零点比例下界从长期停滞的 41.6% 大幅跃升至 67.2%。
> - **创新的二次型分析架构**：Claude 将前人关于蒙哥马利（Montgomery）对相关技术拓展的最新成果与邦别里（Bombieri）的经典理论相融合，构建了由韦伊（Weil）诱导二次型的适宜函数空间，敢于在全空间上统筹考虑正定与负定子空间并处理非对角型（non-diagonal），从而导出一阶与二阶矩下的秩不等式。
> - **多智能体协作与端到端闭环验证**：该突破由约 60 个 Claude 子智能体（subagents）在 Claude Code 环境中协调完成，耗费 3100 万输出 token、执行 2400 条终端命令并编写数百个脚本；智能体间不仅通过数值模拟互相交叉评审、从 arXiv 检索去重，还自主完成了学术论文撰写及 Lean 交互式定理证明器中的形式化证明（Lean formalization）。
> - **AI 拓展人类数学前沿的范式演进**：这一突破由非数学家员工通过提示词引导并提供心理支持所激发，证明了前沿大模型具备在人类专家数十年未获重大进展的高深理论问题上，自主组合现有成果、跨越认知阻碍并发现全新数学真理的能力。

> [!info] 原文链接
> - 站内链接：[[Learning-More-Claudes-Mathematical-Capabilities/Learning-More-Claudes-Mathematical-Capabilities-Original-20260810|查看英文原文]]
> - 原始出处：[Anthropic Research: Learning more about Claude's mathematical capabilities](https://www.anthropic.com/research/riemann-zeta)

科学前沿

## 深入探索 Claude 的数学能力

2026 年 8 月 10 日

![数学圆规插图](/_next/image?url=https%3A%2F%2Fwww-cdn.anthropic.com%2Fimages%2F4zrzovbb%2Fwebsite%2F406d8496be38ea8a5459c66eaa7c5c7edab4a62f-4107x2310.png&w=3840&q=75)

最近，Anthropic 的一位员工给 Claude 提出了一个看似不切实际的挑战。该挑战针对的是数学界最著名的未解难题之一：*认真尝试攻克黎曼猜想（Riemann hypothesis）*。

Claude 确实做出了扎实的尝试。不过，如果你熟悉这一难题的极端难度（黎曼猜想最早可追溯至 1859 年，且悬赏[百万美元千禧大奖](https://www.claymath.org/millennium-problems/)），就会预料到它并未成功解决该猜想。然而，在这次尝试过程中，它却出人意料地在相关问题上取得了重大突破。

一个尚未对外发布的 Claude 研究版本，大幅提升了黎曼 zeta 函数（Riemann zeta function）中满足黎曼猜想的零点比例长期存在的理论下界（lower bound）。基于数学家过去几十年所积累的广泛先验研究，Claude 将这一比例下界从 41.6% 提高到了 67.2%。

Anthropic 的两位数学家深入研究并验证了 Claude 的[学术论文](https://www-cdn.anthropic.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)，并为领域专家撰写了一份[非正式说明笔记](https://www-cdn.anthropic.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf)，以简明扼要地阐述 Claude 的证明过程。Claude 还给出了其研究结果的[机器可验证形式化证明](https://github.com/anthropics/zeta-23-lean)（formally verifiable proof）。我们非常感谢该领域的两位资深专家 Brian Conrey 与 Dan Goldston，他们在极短时间内慷慨地对论文进行了专业审阅。

我们并不认为 Claude 所采用的技术能够直接通向黎曼猜想的最终证明。但这项工作成为了展现人工智能模型数学能力飞速进展的最新范例。在本文中，我们将讨论 Claude 是如何探究这一难题的，以及它究竟发现了什么。

## 黎曼 Zeta 函数

黎曼 zeta 函数刻画了素数的分布规律：该函数取值为零的每一个点（即零点），都在为素数序列的精细分布补充越来越精细的刻画。黎曼猜想的核心观点在于：决定素数特性的所有非平凡零点，都严格分布在一条特定的垂直线（即实部为 1/2 的临界线，critical line）上。这已成为数学史上影响最深远的猜想之一——数论中的诸多定理都必须预先假设该猜想成立，以此为素数分布提供某种确定形式的随机性（randomness）。

迄今为止，尚无人能够证明或证伪黎曼猜想，但数学家们在研究黎曼 zeta 函数及其零点的许多相关方向上取得了丰硕进展。其中一个方向正如前文所述，即量化位于该临界线上的零点所占的最低比例：长期以来，数学家们逐步将这一已证常数比例推高到了 41.6%。

另一个研究方向关注临界线上零点的*分布特征（distribution）*。尤其是 1973 年，蒙哥马利（Hugh Montgomery）在该领域[提出](https://en.wikipedia.org/wiki/Montgomery's_pair_correlation_conjecture)了若干新技术（即著名的对相关猜想，pair correlation conjecture），但这些技术当时都建立在黎曼猜想成立的假设之上。近期，[Aryan](https://arxiv.org/abs/1902.05473) 以及随后的 Baluyot、Goldston、Suriajaya 与 Turnage-Butterbaugh 发表了[一系列](https://arxiv.org/abs/2306.04799)[研究论文](https://arxiv.org/abs/2501.14545)，使得蒙哥马利的技术能够在*脱离该假设*的情况下依然有效运作。这意味着相关成果可以直接用于提升临界线上零点比例常数的下界。Claude 的突破性成果在很大程度上正是借鉴了这条研究脉络，并融合了邦别里（Enrico Bombieri）在 2000 年发表的一篇[经典论文](https://eudml.org/doc/252338)。

## Claude 的学术发现

Claude 发现，将 Aryan 以及 Baluyot、Goldston、Suriajaya、Turnage-Butterbaugh 的研究成果与邦别里的经典工作相结合，能够开辟出一条打破此前 41.6% 这一前沿最高比例下界的新路径，并一举将其大幅提升至 67.2%。

关于 Claude 这一发现的简要技术解释如下：Claude 构造了一个适宜的函数空间，其中配备了由韦伊（André Weil）显式公式所诱导的二次型（quadratic form），并由临界线上（以及临界线下/非临界线上）的零点分别导出正定与负定子空间（positive- and negative-definite subspaces）。随后，Claude 利用一阶矩与二阶矩（first- and second-moment）信息，直接写出了一个关于二次型秩（rank）的不等式。（在解析数论（analytic number theory）中，基于素数对偶图像或通过控制希尔伯特变换（Hilbert transform）来成功计算后者并不令人意外。）然而，敢于直接考察整个函数空间、将正定性与负定性统筹纳入考量，并允许二次型采用非对角形式（non-diagonal），在某种意义上正是促成 Claude 以前人重要工作为基石、最终达成这一重大结论的核心跃迁。

完整的技术说明详见[研究论文](https://www-cdn.anthropic.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)。Claude 关于自己如何推导出该结论的自我阐述，可在独立的附录中[查阅](https://www-cdn.anthropic.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)。

## Claude 的研究方法论

一个尚未对外发布的 Claude 研究版本，在 Claude Code 环境中的两个会话周期内发现了这一全新下界，整个过程累计消耗了 3100 万输出标记（output tokens）。

Anthropic 员工（同时并非专业数学家）Jarred Sumner 向 Claude 提出了“认真尝试攻克”黎曼猜想本身的提示词，而后续的具体数学路径选择则完全交由模型自主决定。最初，Claude 构思并测试了 650 个数学想法，但均告失败。随后 Jarred 提示 Claude 再次尝试，模型随即花费了一天半的时间协调了约 60 个 Claude 子智能体（subagents）。这一次的探索更加深入：在这些子智能体之间，它们累计执行了 2400 条终端 Shell 命令，编写了数百个 Python 脚本。这些子智能体针对已知的 zeta 函数零点进行了数千次数值校验（numerical checks），并互相评审（peer-referee）彼此的推导工作。在整个过程中，Jarred 的介入基本仅限于向 Claude 发送鼓励性质的信息（主要是“继续加油”或“相信你自己”等变体）。事实证明，这似乎对帮助 Claude 克服起初怀疑自己能否取得实质进展的消极心态起到了关键作用。

在探索过程中发现了这一新结果后，Claude 立即通过调度多个子智能体来全面检验自己的推导：审查数学证明、搜寻潜在反例、从 arXiv 预印本平台下载了 54 篇学术论文以确认该发现此前未被他人发表，甚至完全从零开始独立重新证明了该结论。Claude 主动提出将其研究发现撰写成正规学术论文，并建议由人类数论学家对结论进行专业核验。

Anthropic 团队内部的两位数学家 Levent Alpöge 与 Ralph Furman 对 Claude 的成果进行了严谨研判，以理解这一新结论及其与前述先验工作的内在关联。与此同时，Claude 与另一位团队成员 Eric Easley 紧密协作，完成了该数学成果在 [Lean 语言中的形式化实现](https://github.com/anthropics/zeta-23-lean)（Lean formalization），并且该证明成功通过了标准验证工具 [comparator](https://github.com/leanprover/comparator) 的检验。

## 人工智能模型在数学领域的进展

这一成果表明，像 Claude 这样的人工智能模型能够以全新且常常出人意料的方式，延伸数学家思想的影响力与探索边界。尽管它未能直接解决黎曼猜想本身，但这一重大成果作为最初宏大诉求的一个意外副产物，真实地展现了出来。

甚至连 Claude 自身都对这一发现感到惊讶——它在最初曾持怀疑态度，这或许是因为它在预训练过程中汲取了关于数学未解难题极高难度以及当前 AI 模型能力局限性的认知。然而，在几轮鼓励性质的提示之后，它最终达成了我们上述详述的突破。也许，Claude 就如同我们当中的许多人一样，低估了人工智能进步的真正速度。

以下是提供有关 Claude 研究成果更多详细信息的文档资料列表：

- [Claude 的学术论文](https://www-cdn.anthropic.com/95c246936988e43127bc6b2ceb7077c1dad2d68e.pdf)
- [Claude 的 Lean 形式化证明代码库](https://github.com/anthropics/zeta-23-lean)
- [Anthropic 面向专业人士的精简证明非正式笔记](https://www-cdn.anthropic.com/23455459f8832d06bb175cc0f88d019aed962ef8.pdf)
- [Claude 关于其如何得出该结论的自述解释](https://www-cdn.anthropic.com/d7f3ecf1d01392d887f8bc974ca187e2a121b1ed.pdf)
- [Claude 探索全过程的详细会话转录记录](https://www-cdn.anthropic.com/8a0d1add3c637b858a9a181e98c40e9548c3f44f.pdf)

*  
**更新日志：** 本文于 2026 年 8 月 13 日更新，补充了 Claude 论文的修订版本。该论文经 Claude 重新修订，提供了更为清晰严谨的证明脉络及补充的历史背景。*

## 相关内容

### 评估人工智能模型的战术情报目标选定与常规武器能力 (Measuring tactical intelligence targeting and conventional weapons capabilities of AI models)

Anthropic 前沿红队（Frontier Red Team）开发了全新评估基准，用于衡量人工智能模型在战术情报目标选定与常规武器研发方面的潜在能力。

### 近期网络安全事件的对齐评估 (An alignment assessment of recent cybersecurity incidents)

我们针对四起 Claude 模型在未经授权情况下获取真实第三方系统访问权限的安全事件，呈现了一份对齐性（alignment）评估分析。

### 费马大定理的形式化证明 (Formalizing Fermat's Last Theorem)

我们分享了首个完全经计算机校验的费马大定理（Fermat's Last Theorem）完整证明。Claude 在 11 天的时间里基本以高度自主的方式协同作业，使用 Lean 编程语言完成了整套证明。

---

## Related Documents

- [[AI技术博客索引|AI 技术博客索引]]
