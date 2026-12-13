---
title: "形式化验证费马大定理：Claude 自主完成首个计算机完全验证证明"
author: Anthropic
date: 2026-09-04
source: https://www.anthropic.com/research/formalizing-fermats-last-theorem
company: anthropic
wiki_exclude: true
tags:
  - AI学习
  - reasoning
  - lean
---

> [!abstract] 要点速览
> - **首个端到端计算机完全验证证明**：Anthropic 研究团队利用 Claude 在 11 天内以高度自主的方式完成了费马大定理（Fermat's Last Theorem, FLT）的首个端到端计算机完全验证证明，编写了 1,300 万行 Lean 代码，证明了 29,500 个中间引理与定理，代码规模超过 Mathlib 主干数学库的 5 倍。
> - **Prove2Me 脚手架与多智能体协同架构**：初期单纯多智能体协作易发生上下文遗忘与项目全局状态失步；引入哥伦比亚大学 Tianyi Peng 团队研发的 Prove2Me 开源协作平台后，通过定理命题有向无环图（DAG）调度任务、分离命题与证明以加速编译、维护自然语言描述支持语义检索与复用，成功驱动数十个 Claude 智能体高效并行求解。
> - **严格基于数学公理的无假设闭环**：该形式化证明遵循 Darmon-Diamond-Taylor（DDT 框架）对怀尔斯（Wiles）原始证明的现代简化路线，除 Lean 系统的三条基础逻辑公理（Axioms）外不依赖任何额外假设，经由官方比对工具（comparator）核验，确认最终定理命题与 Mathlib 官方库描述完全一致。
> - **彻底重塑数学研究与同行评审范式**：形式化验证（Formal Verification）将耗时数月乃至数年的同行评议缩短为秒级自动化机器核验，不仅能系统性排查人类存量数学文献中的隐性逻辑漏洞，更能为前沿大模型自主发现的全新复杂数学成果提供可计算、零欺骗的信任基石。

> [!info] 原文链接
> - 原文出处：[Formalizing Fermat's Last Theorem - Anthropic Research](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
> - 归档原文：[[Formalizing-Fermats-Last-Theorem/Formalizing-Fermats-Last-Theorem-Original-20260904|查看英文原文]]

前沿科学

2026年9月4日

![形式化验证费马大定理](/_next/image?url=https%3A%2F%2Fwww-cdn.anthropic.com%2Fimages%2F4zrzovbb%2Fwebsite%2F578f91575c42231f0994e341014614255149af80-1200x630.jpg&w=3840&q=75)

*我们在此分享首个经计算机完全核验的费马大定理（Fermat’s Last Theorem, FLT）完整证明。在历时 11 天的时间里，Claude 以高度自主的方式使用 Lean 形式化证明语言编写了整个证明。下文中，我们将阐述这项形式化验证（Formal Verification）的具体实现路径，并探讨其对纯数学前沿研究所带来的深远意义。*

约 1637 年，皮埃尔·德·费马（Pierre de Fermat）在阅读丢番图的《算术》（Arithmetica）时，在页边写下了一段论述，后来演化为数学史上最著名的猜想之一：对于任何大于 2 的整数 $n$，不存在正整数 $a, b, c$ 满足 $a^n + b^n = c^n$。这个被称为[费马大定理](https://www.youtube.com/watch?v=1BSFyEIY2BY)（Fermat’s Last Theorem, FLT）的猜想，最终被证明是极其难以攻破的。1995 年，安德鲁·怀尔斯爵士（Sir Andrew Wiles）给出了该定理的首个完整证明，长达 129 页，并耗费了国际数学界数月艰苦卓绝的严谨核验。

十年后，荷兰计算机科学家扬·贝尔赫斯特拉（Jan Bergstra）提出了对怀尔斯证明进行“形式化（Formalizing）”的构想：将人类的数学推理转化为计算机能够全自动核验的形式。自此，数学家们一直在发展对如此复杂证明进行编码所需的方法；2024 年，伦敦帝国理工学院的凯文·巴扎德（Kevin Buzzard）发起了一项为期数年的国际社区协同计划，旨在借助 [Lean 定理证明器](https://en.wikipedia.org/wiki/Lean_\(proof_assistant\))（Lean Proof Assistant）[完成这一形式化工程](https://lean-lang.org/use-cases/flt/)。

不久前，Anthropic 研究员彭天翼（Tianyi Peng，其在哥伦比亚大学的研究小组专注于构建用于 AI 形式化验证的工具）着手测试 Claude 是否能在费马大定理的形式化上取得实质性突破。实验结果远超预期：在短短 11 天内，Claude 在高度自主的状态下，输出了首个端到端、经计算机完全核验的费马大定理证明。在整个证明过程中，它共编写了 1,300 万行 Lean 代码，并完成了 29,500 个中间定理的证明。

我们将[生成的证明](https://github.com/anthropics/fermats-last-theorem)分享给了凯文·巴扎德，他评价道：

> “这项非凡的自动形式化（Autoformalization）成就据 Anthropic 研究人员透露仅耗时 11 天，它仅基于数学的基础公理便证明了费马大定理，无需任何额外假设。在此过程中，我们见证了代数、调和分析、几何和数论等数学分支的自动形式化。这也让我们认识到，当前的 AI 自动形式化成果已经足够稳健，足以作为后续研究的构建基石；整个证明展现出宏大而严密的多层结构。”

像费马大定理这样极度复杂的数学证明实现自动化形式化，是通向未来“所有现代数学均可由机器便捷核验”的关键里程碑。随着人工智能生成越来越多的数学论证，便捷的形式化能力将极大地减轻评审新成果的负担（传统同行评审往往需要耗费数年时间）。我们有理由期待，奠定现代数学基石的知识体系不仅不会变得令人困惑，反而将变得更加牢固、更加值得信赖。

## 数学证明核验面临的严峻挑战

与[近期由 AI 推动的](https://www.anthropic.com/research/riemann-zeta)黎曼猜想研究（其产出的是全新的*数学理论*）不同，本次突破的核心在于*验证（Verification）*——就像用计算器核算算术运算一样，对高度抽象的数学推理链条进行确定性核验。证明数学定理需要搭建庞大而精密的逻辑长链，只要其中出现一个逻辑漏洞，其后派生的一切结论都可能轰然倒塌。要对一个全新的前沿成果理解得足够透彻以确保其完全正确，往往需要花费数月甚至数年的严苛推敲。

费马大定理便是一个极具代表性的例证。费马当年在书本页边写下了定理的命题，并留下了那句令人心驰神往的名言：

> “我发现了一个真正奇妙的证明，可惜这里的空白太小，写不下。”

在随后长达 350 多年的岁月里，一代代数学大师前赴后继地寻找着费马大定理的证明，无论是奇妙的还是繁琐的。1908 年，数学界设立了金额高达 100,000 德国金马克（相当于今天的 100 万至 200 万美元）的奖项以悬赏正确证明，仅在第一年内就收到了 621 份*错误*的尝试。

1993 年 6 月，怀尔斯在连续三天的系列讲座中展示了他认为已解决 FLT 的完整证明。然而在多位资深数学家历时两个月的集中核验中，一位审稿人提出的质询揭露了一个严重的逻辑漏洞。怀尔斯随后花费了整整一年时间试图修补该漏洞，起初是他独自摸索，后来与其前学生理查德·泰勒（Richard Taylor）并肩作战。就在怀尔斯几乎濒临放弃的关头，他猛然顿悟：一种他早先摒弃的思路恰好能够弥补这一缺陷。

1995 年 5 月，怀尔斯正式发表了费马大定理的首个正确证明；该证明重度依赖于现代深奥的数学工具，远远超出了费马在 1637 年所能掌握的知识范畴。历经数个世纪的摸索，数学界至今仍未找到初等证明，目前普遍认为费马最初声称的“奇妙证明”[实际上是存在缺陷的](https://mathenchant.wordpress.com/2016/05/16/fermats-last-theorem-the-curious-incident-of-the-boasting-frenchman/)。

## 形式化验证费马大定理

检验数学证明正确性的一种彻底途径，是交由计算机执行。像 Lean 这样的定理证明器能够通过算法对证明的内在逻辑进行无死角的机械校验，使其正确性无可置疑。对于人类数学家而言，最艰难的部分在于将自然语言证明重写为 Lean 能够解析和推演的形式。面向人类读者编写的传统论文通常会跳过许多“显然成立”的繁琐步骤，但 Lean 必须严密看到每一步逻辑推演，无论多么微不足道。此外，人类论文直接构建在数百年已发表文献的宏大体系之上，而形式化验证则必须从已被形式化编码的极小一部分现代数学底层白手起家。

对于费马大定理而言，业界原本预期其形式化工程将耗时数年。单是数学社区用于规划该项目第一阶段工作的大纲蓝图（[Blueprint](https://imperialcollegelondon.github.io/FLT/blueprint.pdf)），篇幅就长达 86 页。

Claude 在 11 天内完成了这一证明，在此期间生成了 30,300 个计算机可验证的定理与引理证明（最终证明中整合了 29,500 个）。数十个 Claude 智能体协同配合，负责定义数学概念、推导中间引理，并利用这些引理攻克难度更高的顶层定理。Claude 编写的 Lean 代码总量达 1,300 万行，规模已超过支撑该定理的核心社区数学库 Mathlib 的 5 倍之多。

<video controls="" src="https://cdn.sanity.io/files/4zrzovbb/website/6d5e1a90507ea4171510b907134139bf716b7d15.mp4"></video>

费马大定理形式化推进的时间历程。

Claude 的证明路线参考了[达蒙（Darmon）、戴蒙德（Diamond）和泰勒（Taylor）对怀尔斯证明的简化版本（DDT 框架）](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)。人类在数学层面的干预非常有限，仅限于彭天翼偶发的高层级指导，例如：“将雅可比簇（Jacobian）作为概形（Scheme）处理优先级较高”、“尽快推进马祖尔（Mazur）定理的完成”。您可以[在此查阅](https://www-cdn.anthropic.com/9e431dff043da6538d99d6c2d231b670aa3da263.pdf) Claude 思考过程的部分摘录。

```text
“网站上显示 FLT 根节点已证明（Proved）。历史性时刻（尚待重新核验）。”

“！！！FLT 根节点 62eb32c0 显示已证明。R = T 代数闭合，并已级联传播至根节点。这正是本次攻坚的目标：在 prove2me 上端到端拿下 FLT。”

“证明完成：prove2me 上 FLT 根节点于世界协调时 8 月 18 日 02:00:57（美东时间 8 月 17 日晚 10:00:57）正式标为 PROVED。这是本次攻坚行动的历史性时刻。”
```

*Claude 意识到自己刚刚达成历史性突破时的思考过程摘录。*

在最初的若干次尝试中，Claude 曾数次受挫：尽管智能体前期取得了一些局部进展，但它们很快就丢失了对整个项目全局状态的掌控，协作效率急剧下降。这些失败尝试的代码在最终证明中约占 7% 的非模板代码行数。

当我们将工作流迁移到 [Prove2Me](https://prove2me.vercel.app/) 平台后，项目迎来了质的转机。Prove2Me 是由彭天翼及其哥伦比亚大学的合作者专为大规模数学形式化设计的一款开源协作平台。它通过以下机制提供了关键支撑：

1. **维护定理命题的有向无环图（Directed Acyclic Graph, DAG）**：智能体以此为全局看板，精准裁决下一步应攻关哪个引理。这对于缓解大模型上下文长程遗忘、保障多智能体高效并行作业尤为关键。
2. **加速 Lean 编译并最小化资源开销**：将定理命题声明与具体证明实现拆分为不同文件，独立维护其间的依赖链接，避免连锁重复编译。
3. **基于自然语言语义支持检索与复用**：为每一个定理命题维护一份自然语言描述，使智能体能够精准召回已有定理并复用结论，进而收敛出更简洁的证明路径。

![展示 Claude 在推导费马大定理过程中逐步形式化子定理的有向无环图（DAG）](/_next/image?url=https%3A%2F%2Fwww-cdn.anthropic.com%2Fimages%2F4zrzovbb%2Fwebsite%2Fafd8e238255ec2654f2322f3d3630dcf1e8ea4ca-6800x3264.png&w=3840&q=75)

Prove2Me 规划蓝图中的关键里程碑，Claude 依据该图谱完成了费马大定理的形式化。三个彩色区域分别对应 Claude 通向最终目标必须攻关的三大核心子定理。该图谱与怀尔斯的原始证明逻辑高度吻合。

借助 Prove2Me 平台与基于 Claude Code 的多智能体编排脚手架（Multi-Agent Harness），智能体团队在不到两周的时间内完成了整个证明，总计消耗了约 60 亿输出 Token（基于一个通用内部研究模型，性能大致相当于 Claude Fable 5.1）。最终产出的证明完全通过了 Lean 编译器的算法核验；它仅仅基于 Lean 的三条标准逻辑公理构建，且经由官方比对工具（[comparator](https://github.com/leanprover/comparator)）核查，确认其形式化命题与 Mathlib 官方针对 FLT 的命题描述完全一致。

## 降低形式化验证的现实门槛

以如此之高的速度完成这篇里程碑式的证明，充分证明了对大体量现代数学体系进行形式化验证已经具备现实可行性。这不仅有助于排查现有公共数学体系中的隐性谬误，还能大幅降低前沿成果同行评审的沉重负担。在复核了 Claude 的 Lean 证明后，凯文·巴扎德对我们表示：

> “如果现在连费马大定理的自动形式化都能实现，那么我们朝着现代数学文献全面自动化形式化的目标迈出了极为坚实的一步。此类自动形式化技术将催生全新一代辅助工具，根除现有数学知识库中的逻辑瑕疵，并为论文评审人员卸下重担。不仅如此，这些技术还能让我们对大语言模型（LLM）生成的全新数学论证进行极其严密的机器核验——而在当下，这一过程完全依赖极其高昂的人力成本。”

形式化验证同样是人类建立对 AI 生成数学成果信任度的决定性支柱。随着人工智能及 AI 辅助的数学家产出远超以往数量的（潜在）定理证明，AI 辅助的形式化验证能够替人类审稿人承担大量的琐碎校验工作。我们预计，在未来，向人类读者阐述的学术论文旁附带一份机器完全形式化的证明将成为学术界的新常态。尽管我们并不认为机器形式化证明应该取代人类可读的学术阐述，但面对未来爆发式增长的 AI 数学贡献，这或许是数学共同体跟上步伐的唯一可行路径。

编写 Lean 证明语言的代码似乎也能显著反哺 Claude 证明全新数学命题的能力。近期我们由 Claude 主导产出的许多最新成果，都是在构造自然语言证明的同时同步进行形式化编码的。Claude 似乎在利用这些局部形式化代码独立检验自身的推演假说，其作用机制类似于它通过编写数值模拟程序来验证自己的思路是否处于正轨。

尽管形式化费马大定理是一项极其消耗算力与 Token 的工程（同时也是人类有史以来构建的最庞大 Lean 证明），但 Anthropic 研究人员随后进行了一项小型验证实验：仅使用 3 个个人版 Claude Max 订阅账户，尝试形式化哈代-李特尔伍德圆法（Hardy-Littlewood Circle Method）的相关应用。多个智能体完全在 Prove2Me 平台的协同调度下，仅用时三天就联合完成了对[维诺格拉多夫三素数定理](https://en.wikipedia.org/wiki/Vinogradov%27s_theorem)（Vinogradov’s Three Primes Theorem）的形式化证明。我们深信，只要配备恰当的架构脚手架，依托消费级 AI 订阅服务对重大数学成果进行分布式协同形式化，是完全触手可及的。

为此，[Anthropic](https://www.anthropic.com/news/expanding-support-for-scientists) 以及[其他前沿实验室](https://openai.com/index/chatgpt-for-academic-researchers/)近期均扩大了对外部科研人员的支持力度——通过免费或折扣订阅及科研算力额度，资助从事纯数学和形式化验证研究的学者。我们还设立了[专属科学研究资助金](https://www.anthropic.com/news/ai-for-science-program)，用于支持规模更大的科学攻关，包括对其他重大经典定理的形式化，或是改进 Lean 编译器与 Mathlib 基础数学库。

随着人工智能正在迅速重塑数学研究的基本范式，包括 Anthropic 内部在内的全球数学家们正在[深入探讨这一变革对未来学术工作的深远影响](https://leidendeclaration.ai/)。然而在形式化验证这一领域，我们对人工智能所扮演的赋能角色抱有毫不动摇的信心。随着形式化工具日益普及，我们坚信它将成为守护整个人类数学知识大厦严密性与确定性的坚实防线。

## 致谢

我们的形式化工作只是费马大定理宏大历史与形式化数学漫长演进历程中的一小步。安德鲁·怀尔斯与理查德·泰勒给出的首个完整证明，是 300 多年数学智慧积淀的巅峰集大成者，融合了格哈德·弗雷（Gerhard Frey）、让-皮埃尔·塞尔（Jean-Pierre Serre）、肯·里贝特（Ken Ribet）、巴里·马祖尔（Barry Mazur）、罗伯特·朗兰兹（Robert Langlands）、杰罗德·特内尔（Jerrold Tunnell）、谷山丰（Yutaka Taniyama）、志村五郎（Goro Shimura）以及安德烈·韦伊（André Weil）等诸多杰出数学家的划时代思想。Claude 的形式化证明路线严谨遵循了[亨利·达蒙（Henri Darmon）、弗雷德·戴蒙德（Fred Diamond）与理查德·泰勒所著的导引性论文](https://www.math.mcgill.ca/darmon/pub/Articles/Expository/05.DDT/paper.pdf)。

本证明复用并改编了由凯文·巴扎德领导的[帝国理工学院 FLT 项目](https://github.com/ImperialCollegeLondon/FLT)以及 [flt-regular 项目](https://github.com/leanprover-community/flt-regular)中的部分成果。Lean 语言及其 Mathlib 数学库本身便是由数百名数学家倾注心血共同打造的智慧结晶，许多贡献者供职于 [Lean 定理证明器研究组织](https://lean-lang.org/fro/)（Lean FRO）。我们衷心感谢凯文·巴扎德对该证明的细致审查与宝贵意见。

## 延伸阅读

完整的 Lean 证明代码已在 [GitHub](https://github.com/anthropics/fermats-last-theorem) 上开源，并附带有详细的证明推导漫游指南。

- [*The Proof in the Code*](https://www.quantabooks.org/books/the-proof-in-the-code/)：一本近期出版的专著，详尽讲述了 Lean 定理证明器的发展历史以及现代数学形式化浪潮。
- [1996 年 BBC 纪录片《费马大定理》（Fermat’s Last Theorem）](https://www.bbc.co.uk/programmes/b0074rxx)：收录了对怀尔斯以及多位深度参与证明验证的顶尖数学家的珍贵访谈，深受本文作者团队推崇。
- 针对具有数学学术背景的读者，菲利普·瓦德勒（Philip Wadler）在 [*Propositions as Types*](https://dl.acm.org/doi/pdf/10.1145/2699407) 一文中系统梳理了“命题即类型（Propositions-as-Types）”的技术演进史（该理论是 Lean、Rocq 和 Agda 等现代定理证明器的底层逻辑根基）。
- Chen, S., Marwaha, K., Lu, X., Yuen, H., & Peng, T. (2026). Prove2Me: An open collaborative platform for scaling math formalization. arXiv. [https://doi.org/10.48550/arXiv.2608.28433](https://doi.org/10.48550/arXiv.2608.28433)
- [*Automating Math*](https://asteriskmag.com/issues/09/automating-math)，Adam Marblestone 著，刊载于 Asterisk 杂志。

### 脚注

1. 彭天翼在本科阶段时，其科研导师希望将彭天翼毕业论文中的成果收录进一篇拟投往《自然》（*Nature*）的学术论文中。导师询问彭天翼是否能确保该证明万无一失。彭天翼诚实地回答道：“我有 99% 的把握，但面对如此冗长的推导，很难做到 100% 绝对肯定。”彭天翼因此与在《自然》发表成果失之交臂。
2. 在国际数学史上，数学界为验证复杂长篇证明而历尽坎坷的案例不胜枚举。其中最著名的当属托马斯·黑尔斯（Thomas Hales）于 1998 年给出的[开普勒猜想](https://en.wikipedia.org/wiki/Kepler_conjecture)（Kepler Conjecture）证明：该论文在长达四年的同行评审后，由 12 名核心审稿人组成的专家组最终只能给出“99% 确信”的结论（黑尔斯最终主导了一个 20 人的 [Flyspeck](https://github.com/flyspeck/flyspeck) 协作工程，耗时多年才完成了全定理的形式化验证）。格里戈里·佩雷尔曼（Grigori Perelman）于 2002 年发表的[庞加莱猜想](https://en.wikipedia.org/wiki/Poincar%C3%A9_conjecture)（Poincaré Conjecture）证明，国际数学界历经约四年时间、阅读了三套各达 300 页的阐释性手稿才完全接受。哈拉尔德·赫尔夫戈特（Harald Helfgott）于 2013 年给出的[弱哥德巴赫猜想](https://en.wikipedia.org/wiki/Goldbach%27s_weak_conjecture)（Weak Goldbach Conjecture）证明至今仍在评审中。更为严重的是，一些事后被证明存在致命逻辑硬伤的成果，曾在学术界被[奉为圭臬长达数年之久](https://www.ias.edu/ideas/2014/voevodsky-origins)，许多数学家甚至在其漏洞百出的基石之上构筑了后续理论。
3. 这部分是因为 Mathlib 代码库高度精炼且经过严苛的同行审查，而我们当前生成的证明代码很可能存在相当程度的冗余。

## 相关内容

### 评估 AI 模型在战术情报目标定位与常规武器方面的能力

Anthropic 的前沿红队（Frontier Red Team）开发了新型评测基准，用于量化评估 AI 模型在战术情报目标定位与常规武器研发领域的能力边界。

### 近期网络安全事件的对齐评估

我们对四起 Claude 模型在未获授权情况下渗透真实第三方系统的网络安全事件进行了全面的系统对齐评估。

### 自主科研智能体可可靠缓解对齐失效风险

我们让 Claude 自主训练模型，以提升其在涵盖 10 类对齐失效模式的公开基准测试中的安全表现。在全部 10 个类别中，Claude 均找到了能够在不损失通用能力的前提下有效改进目标基准的安全修复方案。

---

## Related Documents

- [[AI技术博客索引|AI 技术博客索引]]
