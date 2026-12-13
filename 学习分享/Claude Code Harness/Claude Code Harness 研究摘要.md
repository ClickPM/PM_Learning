---
title: Claude Code Harness 研究摘要
date: 2026-08-25
tags:
  - AI学习
  - harness
  - agent
  - claude-code
concepts:
  - "[[Claude Code Agent Loop]]"
  - "[[Claude Code Agent调度]]"
  - "[[Claude Code Harness]]"
  - "[[Claude Code Harness 教程体系]]"
  - "[[Claude Code 五层压缩]]"
  - "[[Claude Code 内建Agent]]"
  - "[[Claude Code 扩展面]]"
  - "[[Claude Code 权限模型]]"
  - "[[Claude Code 缓存经济学]]"
  - "[[Claude Code 钩子系统]]"
---

# Claude Code Harness 研究摘要

> 本文是 [[README-教程总览|Claude Code Harness 深度教程]] 的调研背景与结论摘要。不想读 15 章的话，读这一篇。

---

## 一、研究对象与基线

| 项 | 值 |
|---|---|
| 对象 | Claude Code（`@anthropic-ai/claude-code`） |
| 许可证 | 闭源商业产品 |
| 取证材料 | [`tvytlx/claude-code-deep-dive`](https://github.com/tvytlx/claude-code-deep-dive) 的 `extracted-source/` |
| 材料来源 | npm 包 `cli.js.map` 里的 `sourcesContent` 字段还原 |
| 快照提交 | `d2bab20`（2026-03-31） |
| 快照年代标志 | 提示词常量里的前沿模型是 `Claude Opus 4.6`；模型 ID 表只到 `claude-opus-4-6` / `claude-sonnet-4-6` / `claude-haiku-4-5-20251001` |
| 构建类型 | **外部版**（`USER_TYPE === 'external'`，实证见下） |
| 本机对照 CLI | **2.1.241**（npm 当时最新 2.1.245） |
| 语言 | TypeScript（bun 打包） |

---

## 二、取证方法与它的两条硬边界

### 2.1 材料是怎么来的

Source Map v3 规范里的 `sourcesContent` 字段存放**原始源文件的完整文本**，为的是让 DevTools 在没有源文件时也能显示原始代码。Claude Code 的 npm 包发布时带着这个字段，于是把它解析出来就得到了一份带注释、带 TODO、带内部 PR 编号的原始 TypeScript。

**保真度接近读开源仓库**——注释里能看到生产事故编号（`inc-3930`、`gh-30217`、`CC-1180`）、BigQuery 查询日期（`BQ 2026-03-10`）、A/B 实验 ID（`sai-20260310-161901`）、内部人名（Safeguards 团队），甚至开发者写给自己看的段子。

### 2.2 边界一：这是外部版，`feature()` 关掉的模块已被物理删除

`query.ts` 里条件 require 的 6 个模块，在 `extracted-source/` 里**一个都不存在**：

```
缺失  services/compact/reactiveCompact       feature('REACTIVE_COMPACT')
缺失  services/compact/snipCompact           feature('HISTORY_SNIP')
缺失  services/contextCollapse/index         feature('CONTEXT_COLLAPSE')
缺失  services/skillSearch/prefetch          feature('EXPERIMENTAL_SKILL_SEARCH')
缺失  jobs/classifier                        feature('TEMPLATES')
缺失  utils/taskSummary                      feature('BG_SESSIONS')
```

同样缺失的还有 `cachedMicrocompact`、`proactive/`、`SleepTool`、`REPLTool`、`WorkflowTool`、`DiscoverSkillsTool`、`coordinator/workerAgent` 等。

更直接的铁证在 `AgentTool.tsx` 里——`process.env.USER_TYPE` 被构建期 `--define` 替换成了字面量：

```ts
if ("external" === 'ant' && effectiveIsolation === 'remote') { … }
```

**受影响最大的是第 7 章的五层压缩，其中四层的实现代码不在**，只能从调用签名、类型标注和注释还原设计意图（教程里逐条标了 `[推断]`）。

反过来说，这也是 DCE 有效性最直接的证明：**外部版产物里确实一行内部实验代码都没有。**

### 2.3 边界二：没有 git 历史，只有横截面

不像 Codex 教程能追"Guardian 什么时候进的仓库"，本教程**不做时间线考古**。而且快照（Opus 4.6 时代）比本机运行的 2.1.241 旧，教程里遇到对不上的地方都明说了（比如附件类型 `total_tokens_reminder` 在快照里 grep 不到）。

### 2.4 补了一层本机实测

为了弥补上面两条，教程引入了第二种证据：**本机 2.1.241 的运行痕迹**。

`~/.claude/projects/-workspace-project/` 下 48 个会话、28 MB transcript，扫出来的条目分布成了教程里最有说服力的一组数据（见 §4）。

---

## 三、规模基线 [源码]

| 指标 | 数值 |
|---|---|
| 源文件 | 1902（1332 `.ts` + 552 `.tsx` + 18 `.js`） |
| 代码行数 | 512685 |
| 主循环 `query.ts` | 1729 行 |
| 系统提示词装配 `prompts.ts` | 914 行 |
| 工具执行链 `toolExecution.ts` | 1745 行 |
| 钩子系统 `hooks.ts` | **5022 行**（最大单文件） |
| 会话存储 `sessionStorage.ts` | 5105 行 |
| 权限系统 | 24 文件 / 9409 行 |
| MCP | 23 文件 / 12238 行（其中认证 2465 行） |
| Agent 调度 | 20 文件 / 6782 行 |
| 压缩子系统 | 11 文件 / 3960 行 |
| 插件子系统 | 39 文件 |
| 工具目录 | 42 个 |
| 内建命令 | 71（`src/commands/` 下 101 个目录） |
| **编译期特性开关 `feature()`** | **89 个唯一值** |
| **钩子事件** | **27 个** |
| **钩子类型** | **4 种**（command / prompt / agent / http） |
| 附件类型 | 58 个（含 10 个钩子子类型） |
| 权限模式 | 6（外部 5 + 内部 `auto`）+ 不可选的 `bubble` |
| 权限规则来源 | 8 |
| 决策原因类型 | 11（含 `never` 穷尽性检查） |
| 上下文压缩层数 | **5** |
| 内建 agent | 6 |
| `Tool` 接口成员 | 47 |

---

## 四、本机实测基线 [实测]

48 个会话的 transcript 条目分布：

| 类型 | 条数 |
|---|---:|
| `assistant` | 3499 |
| **`attachment`** | **3336** |
| `user` | 2046 |
| `last-prompt` | 584 |
| `mode` | 333 |
| `queue-operation` | 290 |
| 其余 8 类 | 合计 ~400 |

**附件条目几乎和助手消息一样多，比用户消息还多 63%——上下文里将近一半的东西不是对话，是系统注入的运行时状态。**

附件子类型分布（16 种实际出现）：

| 类型 | 条数 | 说明 |
|---|---:|---|
| `hook_non_blocking_error` | **2249** | **本仓的问题，见 §7.1** |
| `total_tokens_reminder` | 664 | 快照里没有这个名字 |
| `deferred_tools_delta` | 130 | 延迟工具增量公告 |
| `task_reminder` | 130 | |
| `mcp_instructions_delta` | 100 | MCP 说明增量公告 |
| `skill_listing` | 44 | |
| `agent_listing_delta` | 38 | agent 列表增量公告 |
| 其余 9 类 | 合计 ~82 | |

三个 `*_delta` 全部出现，**确认第 6 章那套"把动态列表从缓存前缀里救出来"的设计在 2.1.241 上是活的。**

---

## 五、核心结论

### 5.1 组织原则是上下文经济学

Pi 优化核心简单性，dsh 优化能力可替换性，Codex 优化产品完备性。**Claude Code 优化 token 成本与上下文占用。**

为保护 prompt cache 前缀而做的设计，教程数出至少 12 处，分布在 12 个互不相干的子系统里：

1. 系统提示词里的字符串哨兵 `SYSTEM_PROMPT_DYNAMIC_BOUNDARY`（边界前用 `scope: 'global'` **跨用户**缓存）
2. `DANGEROUS_uncachedSystemPromptSection` + 一个代码里不读的 `_reason` 参数
3. agent 列表从工具描述搬进附件（原本占机队 **10.2%** 的 cache_creation token）
4. fork 子进程用固定占位符 `'Fork started — processing in background'` 让前缀逐字节相同
5. 附件里"3 天前保存"这类字样在创建时算好，防止跨午夜变字节
6. 1h TTL 的资格与 allowlist 在会话内闩死（**一次翻转约烧 20K token**）
7. 消息级只打一个 `cache_control`（理由来自服务端 KV page 淘汰算法）
8. 系统提示词 section 注册表默认 memoize 到 `/clear`
9. 时间触发的 microcompact（闲置 >60 分钟 = 缓存必然过期 = 清理边际代价为零）
10. 缓存编辑式 microcompact（不破坏前缀的前提下缩小前缀）
11. fork 透传父进程已渲染的提示词字节（重新生成可能因 GrowthBook 冷热漂移）
12. 压缩本身走 forked agent 复用主对话缓存（不走这条是 **98% 缓存未命中**）

配套三层设施：**约定**（哨兵 + 缺失告警）+ **类型**（`DANGEROUS_` 命名与强制理由 + `_I_VERIFIED_THIS_IS_NOT_CODE_OR_FILEPATHS` 后缀）+ **观测**（727 行的缓存断裂检测，逐维度 hash + 逐工具 hash + 可读 diff）。

### 5.2 决策依据是机队级成本数字

注释里反复出现同一种论证：

- 只读 agent 砍掉 CLAUDE.md → **每周省 50–150 亿 token**（基数：每周 3400 万次以上 Explore 调用）
- 只读 agent 砍掉 gitStatus → **每周省 10–30 亿 token**
- 一次性 agent 省掉 SendMessage 尾巴 → **135 字符 × 3400 万次/周**
- 数字长度锚点 vs "be concise" → **多省 1.2% 输出 token**
- autocompact 断路器 → 事故前**全球每天浪费 25 万次 API 调用**（单会话最高连续失败 3272 次）
- **77%** 的工具侧缓存断裂来自"描述变了但工具没增没减"
- 压缩提示词的"不许调工具"前言 → 失败率从 **0.01% 降回**（Sonnet 4.6 上曾涨到 2.79%）

**能做这类优化的前提是机队级可观测性**：工具执行链上十几个打点，全部带 `queryChainId` / `queryDepth`。

### 5.3 提示词被当作工程产物管理

- `@[MODEL LAUNCH]` 标记 = 针对具体模型版本行为偏差的补丁，标了"等模型改好就删"
- **"虚假声明率 v8 是 29–30%，v4 是 16.7%"** —— 提示词是针对这个回归写的缓解措施
- 消息数组的形状（system-reminder 折进 tool_result）做过 A/B（`sai-20260310-161901, Arm B`）
- 行为提示词**成对写**：不许假装成功也不许过度对冲；不要 gold-plate 也不要半途而废
- 内外版目标函数不同：外部版优化"短"，内部版优化"读者的理解成本"（甚至有反 KPI 的论证）

### 5.4 五层压缩与它的执行顺序

```
① 工具结果落盘（完全可逆）
② snip                [不可见]
③ microcompact（清老工具结果，只清 8 种可重跑的工具）
④ context-collapse    [不可见]
⑤ autocompact（整段摘要，最有损，给 transcript 路径兜底）
⑥ reactive compact（撞 413 之后）[不可见]
```

**顺序原则**："便宜的、保真度高的先上；只有都没压下去才动最贵最有损的整段摘要。"

阈值全有出处：给摘要输出留 20000 token，是因为摘要长度的 p99.99 是 17387。

### 5.5 用 prompt 构造问责结构

验证 agent 是最完整的例子：

- **命名它自己的两种失败模式**（verification avoidance、被前 80% 迷惑）
- **逐字列出六句托词并反驳**（"代码看起来是对的"、"实现者的测试过了"、"这大概没问题"…）
- **规定证据格式**：没有 Command run 块的 PASS 等于跳过
- **堵死逃生口**：PARTIAL 只给环境限制，不给"我拿不准"
- **建立抽查机制**：主 agent 侧的"验证合同"要求 PASS 后重跑 2–3 条命令核对，而验证 agent 的提示词里明说"调用方可能会抽查"

**自律（前四条）+ 他律（第五条）的闭环。只有自律的验证会随任务变难而退化。**

### 5.6 和 Codex 的分歧是威胁模型的分歧

| | Codex | Claude Code |
|---|---|---|
| 沙箱 | 自研四套（Seatbelt / Landlock+seccomp / bwrap / AppContainer） | **外包**给 `@anthropic-ai/sandbox-runtime` |
| 第一防线 | **隔离**（假设 agent 会被劫持） | **规则 + 审批**（假设 agent 会犯错） |
| 模型判官 | Guardian，8281 字节公开风险分类学 | `auto` 模式分类器，内部构建专有，输入是整个 transcript |
| 判官失效 | 回退人工审批 | 连续 3 次 / 累计 20 次拒绝 → 回退弹窗 |
| 危险 allow 规则 | —— | **显式清单**（`Bash(python:*)` = 任意代码执行），进 auto 模式时剥掉 |
| 远程止血 | —— | bypass 模式有 killswitch |

---

## 六、教程结构

15 章，四部分：

```
骨架   ch01 总览 → ch02 工程骨架 → ch03 Agent Loop
上下文 ch04 缓存经济学 → ch05 系统提示词 → ch06 附件通道 → ch07 五层压缩
工具   ch08 工具系统 → ch09 执行链 → ch10 权限 → ch11 钩子
Agent  ch12 fork 与 fresh → ch13 内建 agent → ch14 扩展面 → ch15 设计精华
```

**第 4 章是枢纽**——不理解缓存经济学，后面每一章都会觉得"这里为什么要绕这么一大圈"。

全书标了 **29 条可迁移的设计判断**，其中 10 条标星（汇总在第 15 章 §3）。

---

## 七、对本仓的可操作结论

### 7.1 一个之前没被记录过的上下文开销（**已于 2026-08-25 修复**）

**[实测] `hook_non_blocking_error` 附件 2249 条，占本仓全部附件的 64%。**

来源：`.claude/settings.json` 注册的**四个** PowerShell 钩子，命令全部硬编码 `powershell.exe`。**根因不是"Linux 没有 PowerShell"**——本机 `pwsh` 7.6.5 装着，缺的只是 Windows 那个可执行文件名。四个 `.ps1` 在 `pwsh` 下实测全部正常。

| 钩子 | matcher | 条数 |
|---|---|---:|
| `log-query.ps1` | `Bash\|PowerShell` | **1472** |
| `inject-dir-claude-md.ps1` | `Write\|Edit\|MultiEdit\|Read\|NotebookEdit` | 334 |
| `sync-agents-md.ps1` | `Write\|Edit\|MultiEdit` | 244 |
| `guard-windows-encoding.ps1` | `Write\|Edit\|MultiEdit` | 198 |

**挂在 `Bash` 上的那个占了三分之二**——"哪个钩子最费上下文"由 matcher 触发频率决定，和钩子本身重不重要无关。

**钩子失败不阻塞工具（功能正常），但每次都往上下文塞一条附件。** 本仓 `CLAUDE.md` 里原来那条 "Rule (Linux/macOS)" 处理的是**功能缺失**（目录级 CLAUDE.md 不会被注入），没提到**上下文开销**——实测显示后者是更大的代价。

**已实施的修法**：四个命令改成运行时解析解释器 —— `powershell.exe` 优先（Windows 行为一字不变）、回退 `pwsh`、两者都没有则静默 `exit 0`；用 `exec` 让脚本自身的退出码透传，所以降级的只是"找不到解释器"，不是"脚本跑挂了"。改完后 `sync-agents-md` 在 Linux 上首次成功重新生成 `AGENTS.md`，密集操作两分钟新增错误为 0。根 `CLAUDE.md` 与子目录 `CLAUDE.md` 里描述该限制的三处措辞已同步更新。

### 7.2 技能 frontmatter 有四个字段值得用起来

| 字段 | 本仓适用场景 |
|---|---|
| `context: 'fork'` | `axure-extractor` / `ai-blog-fetcher` 等批量技能——中间输出主线程一概不需要；原来的批量数据抓取技能已归档，改走单条查询 + CLI 原生命令 |
| `model:` / `effort:` | `markdown-parser` / `table-parser` / `graph-parser` 等机械型技能 |
| `paths:` | `docs/prd/` 下自动挂 PRD 技能，`docs/code-analysis/` 下自动挂代码分析技能 |
| `hooks:` | 技能自带钩子，比往全局 `settings.json` 堆更内聚 |

### 7.3 技能描述的前 250 字符才是真正的触发文案

技能清单的预算是**上下文窗口的 1%**（默认 8000 字符），单条硬上限 `MAX_LISTING_DESC_CHARS = 250`。本仓 40+ 个技能，多数 description 远超 250 字符——**它们在清单里已经被截断了。**

**建议**：把最关键的触发词放在 description 的前 250 字符内。

### 7.4 已经在做对的事

- **CLAUDE.md 的 `**Trigger:** … **read** reference` 模式** = 第 14 章那个"技能 token 只算 frontmatter，正文按需加载"，是渐进披露的标准实现
- **"不要主动去 `gh pr view --comments` 拉评论"** = 第 12 章 fork 的"不要偷看 output_file"
- **不预测 Windows Claude 的审核结果** = 第 12 章 fork 的"不要抢跑"

**已有规则和 Claude Code 内部的 fork 协议是同构的**——它们解决同一个问题：异步委派中，委派方对结果的无知必须被显式承认。

### 7.5 `remote-branch-review` 可以加五条

把第 13 章验证 agent 那套搬进去：命名失败模式（"审核回避"）、逐字反驳托词（"改动很小"/"提交者说测过了"）、规定证据格式、堵死"有条件通过"、写明"用户会随机重看一两条"。

**第五条在本仓天然成立**——用户本来就在看，只需要把它写进技能里让审核方知道。

---

## 八、这套研究没覆盖的

- **被 DCE 掉的一切**：reactive compact / snip / context-collapse / cached microcompact 的实现、proactive-Kairos 自主运行线、coordinator 模式、workflow 脚本、REPL 模式、auto 模式分类器的提示词模板
- **篇幅原因略过的**：TUI 层（485 文件）、会话存储的 5105 行（恢复/分叉/远程水合）、LSP、MCP 认证的 2465 行、遥测与 Perfetto、SessionMemory、teammate 完整形态
- **材料性质决定做不了的**：时间线考古、演进方向判断

---

## Related Documents

- [[README-教程总览]] —— 15 章教程入口
- [[第15章-设计精华-四种harness哲学对照]] —— 29 条判断的完整汇总
- [[原始资料/00-资料索引]]
- [[Codex Harness/Codex Harness 研究摘要]] —— 工程完备路线的对照
- [[DeepSeek Harness/DeepSeek Harness 研究摘要]] —— 全插件化路线的对照
- [[Harness Engineering/Harness Engineering 研究报告]] —— 行业方法论背景

---
