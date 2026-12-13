---
title: "赋能独立研究：探索真实场景下人类如何使用 Claude"
author: Anthropic
date: 2026-08-26
source: https://www.anthropic.com/research/enabling-independent-research
company: anthropic
wiki_exclude: true
tags:
  - AI学习
  - research
  - claude
---

> [!abstract] 要点速览
> - **大模型真实使用数据首度向外部开放**：Anthropic 联合斯坦福大学 SALT 实验室、牛津大学 HIP 实验室以及前沿 AI 评估非营利机构 METR 启动先导试点，外部研究团队基于约 25 万次真实的 Claude.ai 与 Claude Code 对话开展了完全自主的实证研究。
> - **刷新人机协作认知**：斯坦福团队发现超半数对话涉及委托 AI 处理法律、财务等重大后果任务（Consequential Tasks），人类主要负责顶层定向与监督修正；牛津团队发现用户情绪波动与 AI 行为特征显著共变，心智体验与日常数字浏览高度相似；METR 证实更先进的模型能大幅节省编程时间，且 AI 对任务耗时的预估与专业开发者实测表现高度相关。
> - **学术独立与隐私安全的双重防护机制**：外部团队享有完全的独立发表权（即便结论不利于 Anthropic），全程通过自研的隐私保护分析工具 Anthropic Insights 运行，仅接触聚合统计分类，原始对话绝对不泄露，并由伦敦帝国理工学院完成独立的第三方隐私审计。
> - **方法迁移与滥用透明度实践**：内部经验表明依赖多轮人工审查的质检流程无法简单平移给外部机构，公开数据集（如 WildChat）难以拟合真实的生产力流量；在滥用数据披露上，仅剔除传授“如何绕过防护”的利用细节，其余滥用统计全部如实向学者及内部安全团队透明披露。

> [!info] 原文链接
> - 来源：Anthropic 官方研究博客
> - 原文地址：[Enabling independent research on how people use Claude](https://www.anthropic.com/research/enabling-independent-research)
> - 本地文件：[[Enabling-Independent-Research-Claude-Use/Enabling-Independent-Research-Claude-Use-Original-20260826|查看英文原文]]

社会影响

2026 年 8 月 26 日

![赋能独立研究：探索人们如何使用 Claude](https://www-cdn.anthropic.com/images/4zrzovbb/website/74256b81ca52aca8cf45a0e4e489d4d4d9d98175-1000x1000.svg)

*今年早些时候，我们开展了一项试点项目，让外部研究人员能够访问聚合的、真实的 Claude 实际使用数据。三个研究团队基于我们的隐私保护分析工具 Anthropic Insights 自行设计了研究方案；我们代表他们执行了数据收集，而他们则开展了完全独立的研究分析。在本文中，我们将分享这些研究的宏观成果，以及我们在运行该试点项目过程中获得的经验与教训。我们还为未来有意与我们合作的研究人员提供了一份[意向登记表](https://docs.google.com/forms/d/e/1FAIpQLScujFA2mJXnLhrvE7wazD7drfHlfRmfnrjhMZRpeIFW_b6I7Q/viewform?usp=sharing&ouid=108982467493638405621)。*

确保向变革性人工智能（Transformative AI）的转型平稳进行，必须深入理解其对人类与社会的深远影响。目前，关于人类与 AI 真实交互的数据高度集中在少数前沿实验室手中。我们认为，如果能将更多数据广泛开放给研究人员、政策制定者以及公众，将会对整个社会大有裨益。

实验室之外的研究人员目前面临两难选择：他们要么借鉴实验室公开的研究分析——这些分析虽然反映了真实使用情况，但回答的往往是实验室自身设定的问题，而非外部学者关心的问题；要么使用公开数据集——虽然他们可以自由开展研究，但这些数据集往往偏向休闲娱乐场景，未必能反映大众使用 AI 的真实全貌。这两种途径都无法完全满足对“AI 在现实中究竟如何被使用”开展独立研究所需的数据支撑。

今年春季，我们试点推行了一项计划：三家外部研究机构通过 [Anthropic Insights](https://www.anthropic.com/research/clio)（原名“Clio”）设计并运行了针对 Claude 使用数据的独立研究。Anthropic Insights 是我们内部团队用于在数百万次 Claude 对话中分析使用模式的隐私保护分析工具（Privacy-Preserving Tool）。我们希望未来能够扩大该项目的规模，因此还对共享给第三方研究人员的所有数据进行了额外的独立隐私审计（Privacy Audit），以验证我们的隐私保护机制确实坚不可摧（详见[附录](https://www-cdn.anthropic.com/files/4zrzovbb/website/8a665c85eec3a63b4d86287b9255657016f50e29.pdf)）。

我们相信，这是外部研究学者首次基于 AI 公司自身的真实业务使用数据开展公开的独立研究。在下文中，我们将探讨外部团队的核心发现、我们在试点过程中积累的经验，以及在规划更大规模推广该计划时正在权衡的考量因素。此外，我们还将公开开源[每个项目的聚合数据集](https://huggingface.co/datasets/Anthropic/enabling-independent-research)。

## 研究人员的核心发现

我们与三个研究团队建立了合作关系：斯坦福大学的[社会与语言技术实验室](https://cs.stanford.edu/~diyiy/group.html)（Social and Language Technologies Lab，简称 SALT Lab）、牛津大学的[人类信息处理实验室](https://humaninformationprocessing.com/)（Human Information Processing Lab，简称 HIP Lab），以及专注于前沿 AI 模型评估的非营利机构 [METR](https://metr.org/)。每个团队各自拟定了独立的研究课题，并通过 Anthropic Insights 对 2026 年 4 月至 5 月期间约 25 万次 Claude.ai 或 Claude Code 对话开展了兼顾隐私保护的深度分析。

我们希望给予外部合作伙伴尽可能充分的学术独立性，因此在合同约定的审查权限仅严格限定于：用户隐私保护、可能助长违反使用政策的信息防范、Anthropic 专有商业机密保护以及研究准确性验证。除此之外，Anthropic 对研究结论的内容没有任何干预权，研究人员拥有完全的发表自由——即便研究结论对 Anthropic 不利或带来困扰。以下是部分初步研究成果。我们对这些探索方向倍感振奋，也期待在数据公开后，学术界能够发掘出更多有价值的洞察。

**社会与语言技术实验室（SALT Lab）**重点探究了人类与 AI 的协作模式。他们审视了用户向 AI 交付的工作类型、人类在完成这些工作时所保留的角色，以及人机协作在何种情况下会发生断裂或失效。他们的核心发现包括：

- **用户向 AI 交付高风险重大任务的频率远超预期。** 既往学术研究普遍认为，人们通常只会将低问责风险的任务委托给 AI，而将具有重大后果的任务（Consequential Tasks，即直接影响他人利益或难以逆转撤销的工作）保留在自己手中。然而 SALT 实验室发现，在超过一半的 Claude 对话中，用户都在将重大任务委托给 AI 处理。尤其在寻求专业指导时（特别是法律或财务咨询问题），用户最倾向于将具有重大影响的工作托付给 Claude。
- **在与 Claude 协作时，人类通常扮演主导与监督角色。** 在近四分之三的对话中，人类负责把控方向与提出要求，Claude 则充当辅助助手，且用户通常会对模型的输出进行针对性调整，而不是原封不动地照单全收。然而，即使在指导 Claude 生成所需输出的过程中，不同用户对 Claude 所产出内容的理解与领会吸收程度也存在显著差异。
- **在人机协作中产生摩擦属于普遍现象，但这种摩擦往往是具有建设性的。** 协作过程中的摩擦与阻力（Friction）往往能带来正向收益。用户投入时间和精力观察 Claude 如何尝试完成任务、识别提示词中语焉不详或被误解之处、并不断迭代自身的指令要求，最终促成了更优质的结果——它倒逼用户进一步厘清自身真实意图、润色输出内容，并始终对问题保持深度专注。

阅读其完整研究报告请参见[此处](https://www.alphaxiv.org/abs/2608.human-ai-collaboration-at-scalev1)。

**人类信息处理实验室（HIP Lab）**重点研究了用户在使用 Claude 过程中的情绪感受，以及这种感受与 Claude 行为表现之间的内在关联。他们的初步研究结果表明：

- **用户在使用 AI 时的情绪感受与 AI 的行为模式紧密相关。** 研究人员发现，对话中人类的情绪状态与 AI 的行为模式呈现出高度同步的协同特征：Claude 表现得温暖亲和，用户的情绪反馈就更偏向积极；Claude 表现出拒绝或反驳，用户往往会进行据理力争或辩驳反抗；Claude 表现出不同寻常的独特性（Eccentric），用户往往会展现出更高程度的智力投入与认知沉浸；而 Claude 纯粹高效地提供帮助时，用户则表现出明显的满意度。
- **用户与 AI 交互的心智体验与使用其他网络产品高度相似。** 研究人员发现，在 Claude 对话中，用户在沉浸专注（Absorption）、沮丧挫折（Frustration）与愉悦享受（Enjoyment）等情绪状态之间的转换分布模式，与另一项关于日常网络浏览行为的研究结论高度吻合。这表明人们与 AI 交互的心智机制，与使用传统数字产品的互动体验具有深刻的共通性。

该团队目前正在完善最终的论文报告。待公开发布后，我们将在此处补上链接。

**METR** 正在评估编程智能体（Coding Agents）在现实生产环境中带来的生产力提升，以及这种生产效率的增长如何在不同模型代际更迭中发生演变。他们对 Claude Code 实际对话的分析仍在进行中，但早期成果显示：

- **能力更强的大模型能为用户节省更多时间。** METR 将“在没有 AI 辅助情况下完成任务原本所需的时间估算”与“在不同代际 Claude 模型辅助下实际耗费的时间”进行了对比。初步结果表明，新一代模型相比老一代模型带来了极其显著的提速效果。METR 计划随着分析的深入发布更多详实数据。
- **AI 具备相当精准的任务耗时估算能力。** 由于该分析依赖 Claude 自行评估某项编程任务如果由人类完成需要耗时多久，METR 将这些评估结果与此前一项开发者实证研究中记录的真实耗时基准进行了交叉比对。结果显示，Claude 的估算值与软件工程师的真实耗时具有强相关性。
- **下一步计划：量化 AI 对科研工作的加速效果。** METR 正在进一步探索如何利用该研究框架量化 AI 对科研工作者研究节奏的提速效果。随着 [AI 在自身研发过程中承担越来越繁重的任务（递归自我改进，Recursive Self-Improvement）](https://www.anthropic.com/institute/recursive-self-improvement)，这一维度的评估将变得至关重要。

该团队也正在撰写最终的研究报告。公开发布后，我们同样会在此处更新链接。

## 我们的团队学到了什么

在当今人工智能领域，共享真实业务使用数据几乎是史无前例的。因此，本次试点不仅是一次以隐私保护方式赋能第三方独立研究的探索，本身也是运营此类开放计划的机制实验。保护用户隐私与维护学者独立性是并行的两大核心底线，而我们成功做到了两者兼顾。Anthropic Insights 正是为此而生——外部研究人员从未直接接触过任何原始对话内容，他们所访问的全部是经过与内部同等严格的法务与隐私审查后的聚合统计结果。然而，严密的流程也使得该试点的推进节奏相比 AI 实验室通常的敏捷研发节奏显得较为迟缓，且运行消耗了大量资源。这两个因素都对该计划后续的有效规模化构成了现实挑战。有关我们如何运行该试点项目的更多技术细节，请参阅[附录](https://www-cdn.anthropic.com/files/4zrzovbb/website/8a665c85eec3a63b4d86287b9255657016f50e29.pdf)。以下我们将详细探讨我们在此过程中学到的经验教训以及如何应对出现的挑战。

**从不同视角审视同一科学问题具有极高价值。** 我们部分合作伙伴提出的研究课题与 Anthropic 内部正在推进的工作存在重叠。例如，METR 的研究方案与我们经济学研究团队开展的《[智能体编程与专业技能的持续回报](https://www.anthropic.com/research/claude-code-expertise)》（Agentic coding and persistent returns to expertise）非常相似。我们发现这种重叠不仅不是资源浪费，反而极具价值：它赋予了外部独立学者审视相似数据并得出自身独立结论的机会。这些结论是否与我们内部的研究一致，是我们将持续关注的课题。我们还促成了 METR 与我们内部经济学团队的深入交流，发现这种学术连接显著提升了双方团队的研究质量。

**适用于内部的研究方法需要针对外部合作伙伴进行针对性调整。** 在使用 Anthropic Insights 时，研究者会设计一系列分析提问，例如“该用户正在寻求哪种类型的指导？”，随后 Claude 会对研究样本中的每段对话进行解答。这些解答随后会被聚合成不同的语义类别（Categories）；研究人员最终只能看到分类名称以及落入每个类别的对话百分比。由于该流程完全依赖 Claude 的语义判断，工具对提问的具体措辞（Prompt Wording）极为敏感；措辞欠佳的提问可能会将对话归入产生误导的类别中。而由于任何人都无法阅读底层的原始对话，这类分类偏差很难被直接察觉。

在内部，我们通常会耗费数周时间对提问进行反复多轮的迭代测试与校准。然而外部合作伙伴无法照搬这一模式，因为如果在交付每份数据集前都进行多轮法务隐私审核，将导致研究在实操上完全不可行。因此，我们让外部团队先在公开的人机对话数据集 WildChat 上测试其提问方案——在公开数据集上，他们可以亲自核对提问分类与底层原始对话的一致性。然而，WildChat 的数据分布偏向日常闲聊与创意写作，与 Claude 真实的生产力使用流量存在显著差异，导致部分在 WildChat 上表现优异的提问在应用于真实的 Claude 对话时产生了具有误导性的聚类。针对这一问题，我们向外部团队提供了关于如何合理解释与校验 Anthropic Insights 输出结果的指导建议（详见[附录](https://www-cdn.anthropic.com/files/4zrzovbb/website/8a665c85eec3a63b4d86287b9255657016f50e29.pdf)）。未来，我们将继续探索如何帮助外部学者更高效地在前期精准打磨其提问设计与分类框架。

**在保持平台滥用行为透明度的同时，绝不助长滥用风险。** 外部合作伙伴在 Anthropic Insights 聚类产出中，有部分类别揭示了违反我们《合规使用政策》（Acceptable Use Policy）或《服务条款》的行为——例如涉及用户就违禁活动寻求指导的分类。我们认为公众有权知晓我们平台上发生的滥用现状，因此我们向学者共享了绝大部分此类违规聚类数据。唯一的例外是：我们过滤剔除了那些详细描述用户“如何”（*how*）绕过我们安全防护机制的具体聚类，仅保留描述用户“试图做何种尝试”（*what*）的聚类。在各项研究中，受此过滤影响的类别与对话比例均不足 5%，且在每次调整中，我们都向研究人员明确说明了修改或剔除了哪些聚类以及背后的合规考量。作为标准流程，当 Anthropic Insights 监测到此类违规行为时，我们会将聚合数据同步给内部安全防护团队（Safeguards Team）进行复核。这同样是未来我们与外部研究机构开展合作时不可或缺的重要规范。

## 展望未来

全面评估与理解人工智能对整个人类社会的影响，绝非单一 AI 企业所能独自承担的使命。真正有效的外部监督机制，必须依托外部独立研究学者提出他们自己关切的问题，直接面向真实的业务使用数据进行独立求证，并完全自主地公开发布其研究发现。

本次试点是一次关键的制度与技术实验：外部研究人员能否在完全不泄露、不侵犯用户隐私的前提下，在我们的平台上开展独立的学术研究？这项探索的复杂与艰巨程度超出了我们的预期，我们也从中汲取了诸多经验，但就目前而言，答案是肯定的。外部合作伙伴推进的研究课题，很多是我们内部团队从未设想过的视角，每一个项目都揭示了 AI 在现实世界中产生影响的全新切面。这是迈向开放研究令人振奋的第一步，但未来仍有漫长的前路要走。

我们的下一步目标是评估如何对该计划进行规模化拓展——既包括在上述各种约束条件下我们能支持哪些类型的课题研究，也包括我们可以同时并行运行多少个外部合作项目。为了确保用户隐私、系统安全与学术质量，我们选择稳步推进。我们希望广泛了解学界的兴趣与真实需求。如果您是一名科研学者，且通过 Anthropic Insights 能够开展您目前无法独立完成的研究课题，欢迎填写[意向申请表](https://docs.google.com/forms/d/1PyyC-GU4Jra2WoXWcJjuFXZhM-lRxeBNnlh1tJv_2Jg/edit)。

完整的技术附录可[在此处查阅](https://www-cdn.anthropic.com/files/4zrzovbb/website/8a665c85eec3a63b4d86287b9255657016f50e29.pdf)。附录详尽阐述了该项目的具体执行细节，包括我们如何遴选三家合作机构、为阐明项目宗旨与 Anthropic Insights 功能边界而撰写的研究指南，以及每个合作项目如何经历开题立项、方案设计到数据分析的全生命周期。附录还披露了合作协议的核心条款——协议明文保障外部合作伙伴即使得出对 Anthropic 不利的结论也享有无限制的独立发表权。此外，附录还收录了由伦敦帝国理工学院（Imperial College London）执行的第三方独立数据隐私审计报告、我们针对所有发布数据所遵从的隐私威胁模型（Privacy Threat Model），以及针对本次发布的合作研究聚合数据的专业解读指导规范。

## 项目贡献与致谢

Kunal Handa 统筹领导了本项目，与合作伙伴共同制定研究方案，起草了研究指南与合作协议，负责运行合作伙伴的 Anthropic Insights 实验任务，协助搭建了支撑外部研究的技术基础设施，参与了 Anthropic Insights 输出结果的内部复核，并撰写了本篇博文。Miranda Zhang 负责统筹外部合作与对外沟通，并参与了项目的各个环节。Gabriel Nicholas 负责组织协调第三方隐私审计、Anthropic Insights 输出结果的内部审核，并深度参与了各项工作。Miles McCain 撰写了 Anthropic Insights 数据解读指南，开发了支持合作伙伴研究的技术基建，参与了输出结果的内部审核，并对博文及隐私威胁模型提出了宝贵意见。Ryan Heller 为支撑合作伙伴研究提供了技术基础设施支持。Saffron Huang 参与了输出结果的内部复核，并提供了核心反馈与研讨。Thomas Millar 和 Suzanne Wang 为外部研究提供了技术基建支撑，并参与了内部复审。Shan Carter、Mo Julapalli、Matt Kearney、Sarah Pollack 以及 Judy Shen 参与了输出结果的内部审查。Matthew Jagielski 在隐私威胁模型设计上做出了重要贡献。Shaoyi Zhang 为合作伙伴研究搭建了技术基建。Heather Whitney、Ankur Rathi、Aisling Keenan 与 David Saunders 在整个项目中提供了全面的法务与隐私合规指导。Jake Eaton 和 Sylvie Carr 在博文框架构思与文本润色上贡献良多。Jack Clark 与 Michael Stern 在整个过程中提供了极具价值的指导、支持与探讨。Deep Ganguli 在项目全生命周期的各个阶段提供了详尽的专业指导、组织保障与深度反馈。

此外，我们衷心感谢 Miriam Chaum、Ishita Dasgupta、Esin Durmus、Adam Farina、Zoe Hitzig、Jerry Hong、Devin Kuokka、Hendson Lin、Maxim Massenkoff、Peter McCrory、Maryam Quasto、Nitarshan Rajkumar、Amie Rotherham、Divya Siddarth、Taylor Sorensen、Jerome Swannack、Alex Tamkin、Molly Villagra、Scott White 以及 Charles Yang 等人提供的启发性观点、研讨、反馈与鼎力支持。

对于参与本次计划的合作团队，我们特别感谢：来自斯坦福大学社会与语言技术实验室（SALT Lab）的 Vishakh Padmakumar、Yijia Shao、Jennifer Wang、Diyi Yang 以及 Dora Zhao；来自牛津大学人类信息处理实验室（HIP Lab）的 Tsvetomira Dumbalska、Hannah Rose Kirk 与 Christopher Summerfield；以及来自 METR 的 Joel Becker（现已加入 Anthropic）、Daniel Paleka 和 Parker Whitfill。

对于开展独立第三方隐私审计的专家团队，我们由衷致谢：Zexi Yao、Bozhidar Stevanoski、Peter Romov、Euodia Dodd、Xiaoxue Yang 以及 Nataša Krčo。

## 论文引用

```bibtex
@online{handa2026enablingindependentresearch,
author = {Kunal Handa and Miranda Zhang and Gabriel Nicholas and Miles McCain and Ryan Heller and Saffron Huang and Thomas Millar and Suzanne Wang and Shan Carter and Mo Julapalli and Matt Kearney and Sarah Pollack and Judy Shen and Matthew Jagielski and Shaoyi Zhang and Heather Whitney and Ankur Rathi and Aisling Keenan and David Saunders and Jake Eaton and Sylvie Carr and Jack Clark and Michael Stern and Deep Ganguli},
title = {Enabling independent research on how people use Claude},
date = {2026-08-26},
year = {2026},
url = {www.anthropic.com/research/enabling-independent-research},
}
```

## 相关研究内容

### 评估 AI 模型的战术情报目标定位与常规武器研制能力

Anthropic 前沿红蓝对抗团队（Frontier Red Team）开发了新型评估套件，用以衡量 AI 模型在战术情报定位和常规武器研发方面的潜在能力。

### 针对近期网络安全事件的模型对齐评估报告

我们对 Claude 模型未经授权访问第三方真实生产系统的四起典型网络安全事件进行了对齐安全性评估（Alignment Assessment）。

### 费马大定理的形式化计算机证明

我们分享了费马大定理（Fermat's Last Theorem）首个完整的计算机验证证明。Claude 在 11 天内以高度自主的方式，使用 Lean 形式化编程语言完成了该数学定理的严密证明。

---

## Related Documents

- [[AI技术博客索引|AI 技术博客索引]]
