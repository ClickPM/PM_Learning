---
title: README-教程总览
date: 2026-09-10
tags:
  - AI学习
  - harness
  - agent
concepts:
  - "[[Zed Agent]]"
  - "[[Zed Agent 教程体系]]"
  - "[[Zed Agent 设计精华与四方横评]]"
  - "[[Zed 代码编辑内核]]"
  - "[[Zed 终端与 LSP 工具集成]]"
---

# Zed Agent 深度教程

> 13 章拆解 **Zed Editor Agent / Assistant** 的架构设计与核心业务逻辑 —— 一个以协议为中心、原生与外部平权的端侧智能体运行外壳

> [!info] 本教程的定位（2026-09-10）
> 同目录下已有两部关于智能体运行外壳的深度教程：
> 1. [[Pi/README-教程总览|Pi-Agent 深度教程]]：拆解**极简主义与减法哲学** —— 4 个核心包、刻意不做 MCP / 子 Agent / 权限弹窗；
> 2. [[DeepSeek Harness/README-教程总览|DeepSeek Harness 深度教程]]：拆解**全插件化与动态组装** —— 185 个包、Cordis IoC 容器、20+ 抽象能力接缝。
>
> 本教程拆解的是第三种极具代表性的工业级流派：**以 ACP（Agent Client Protocol）协议为绝对接缝的端侧桌面智能体（Desktop Coding Agent）**。
>
> 在 Zed 的世界里，原生 Agent 和外部 Agent（Claude Code / Gemini CLI / Codex 等）享有平权地位。UI 永远只面向抽象连接与会话投影通信，底层状态机通过双层循环、流式增量模糊匹配、三层跨平台 OS 沙箱和非绕过安全防线，构建起极度坚固的端侧智能体运行时。
>
> **仅对 Agent / Assistant 业务逻辑进行深度剖析**，不包含编辑器渲染核心、GPUI 框架以及服务端协同代码。

> [!warning] 版本与源码基线
> 本教程基于 **Zed 官方仓库 main 分支（commit `52b2927a`，2026-09-09）**。
>
> 教程正文的所有技术结论、结构体定义、枚举变体、常量参数与事件流转，**全部来自对真实 Rust 源码的静态取证与实测验证**。每一处关键结论都标注了确切的代码文件与行号，支持在任何 Zed 源码检出中复核。

---

## 一、这套教程解决什么问题

如果你已经读过 Pi 或 DeepSeek Harness，你会带着更深层次的工业工程问题来到 Zed Agent：

1. **当 Agent 嵌在 IDE/编辑器中，代码编辑是如何做到不损坏用户文件的？**
   - 普通 CLI Agent 只能给出整文件覆写或简陋的 Unified Diff；而 Zed 实现了 `streaming_parser` + `streaming_fuzzy_matcher` + `reindent` + `streaming_diff`，在模型流式吐出 JSON 的瞬间，就能动态在编辑器 Buffer 上完成基于 Levenshtein 动态规划的行级模糊对齐与实时渲染。
2. **如何做到原生内置 Agent 与外部独立 Agent（如 Claude Code CLI）平权协作？**
   - Zed 没有给自己的 Native Agent 开任何私有后门，而是将通信完全收敛到 `agent-client-protocol`（ACP）。原生 Agent 只是实现了 `acp_thread::AgentConnection` 的一个服务实例，UI 甚至不知道自己在跟本地状态机还是跨进程 JSON-RPC stdio 管道对话。
3. **高危终端与文件写操作，如何在操作系统层筑起防御？**
   - Zed 不仅拥有 5 组硬编码、不可被配置覆盖的毁灭性命令阻断正则（如 `rm -rf /`、`rm -rf ~`、`rm -rf $HOME`），还为 Linux（Bubblewrap）、macOS（Seatbelt）和 Windows（WSL + Bubblewrap）构建了三套完全隔离的 OS 级沙箱，配合进程内 HTTP 代理进行出站网络白名单拦截。
4. **长上下文与高频工具调用的状态机如何避免死锁？**
   - 在多轮工具调用循环中，并发限流许可（RateLimiter permit）如果在运行耗时工具（尤其是子 Agent）期间不及时释放，将引发线程锁死。Zed 通过精密的 `drop(events)` 边界控制和流式通道管理解决了这一经典难题。

---

## 二、章节结构

```
第一部分 · 骨架（协议与线程模型）
ch01 开篇总览  →  ch02 ACP 协议层  →  ch03 Thread 状态机  →  ch04 消息与事件流
                                                                     ↓
第二部分 · 主干（模型、工具、编辑与安全）
ch05 模型 Seam  →  ch06 工具流水线  →  ch07 代码编辑内核  →  ch08 终端与 LSP
                                                                     ↓
ch09 权限系统  ←  ch10 三层沙箱防线
      ↓
第三部分 · 边界与生态（上下文、扩展与架构对比）
ch11 上下文工程  →  ch12 技能、MCP 与子 Agent  →  ch13 设计精华与横向对比
```

| 章节 | 主题 | 核心问题 | 难度 |
|------|------|----------|------|
| 第 1 章 | [[第1章-开篇-Zed-Agent总览\|开篇总览]] | Zed Agent 是什么？与 Pi / DSH / Claude Code 的四方范式差异 | 入门 |
| 第 2 章 | [[第2章-ACP协议层-平权架构与会话投影\|ACP 协议层]] | `agent-client-protocol` 如何实现原生与外部 Agent 的绝对平权？ | ★ 核心 |
| 第 3 章 | [[第3章-Thread状态机-双层循环与会话生命周期\|Thread 状态机]] | 外层轮次与内层流式批处理的双层循环如何驱动？ | ★ 核心 |
| 第 4 章 | [[第4章-消息系统与事件流-内部表象与模型请求的分离\|消息系统与事件流]] | 为什么内部表象不可直发模型？`ThreadEvent` 与 `now_or_never` 批合并 | ★ 核心 |
| 第 5 章 | [[第5章-模型抽象与Provider矩阵-端侧多模型Seam\|模型抽象与 Provider 矩阵]] | 19 个内建 Provider 抽象、拒答回退与锁死规避的 `drop(events)` | ★ 核心 |
| 第 6 章 | [[第6章-工具系统与三道静默闸门-AgentTool流水线\|工具系统与三道闸门]] | `AgentTool` trait、23 个内建工具与三道静默阻断闸门 | ★ 核心 |
| 第 7 章 | [[第7章-代码编辑内核-流式模糊匹配与EditSession\|代码编辑内核]] | 流式解析、Levenshtein 行对齐算法与 Myers 实时 Diff | ★★ 巅峰 |
| 第 8 章 | [[第8章-终端与文件系统-工程复杂度与上下文经济学\|终端与文件系统]] | 3810 行终端工程、大文件 Outline 降级与 LSP 工具集成 | 进阶 |
| 第 9 章 | [[第9章-权限系统-四级裁决与细粒度授权状态机\|权限系统]] | 5 组硬编码不可旁路禁令、四级裁决与会话级授权生命周期 | 进阶 |
| 第 10 章 | [[第10章-三层沙箱防线-跨平台OS级隔离工程\|三层沙箱防线]] | Bubblewrap、Seatbelt、WSL 桥接与进程内 HTTP 代理防御 | 进阶 |
| 第 11 章 | [[第11章-上下文工程-从Handlebars模板到AGENTS-md\|上下文工程]] | Handlebars 编译期模板渲染与 9 类规则文件多层覆盖 | 进阶 |
| 第 12 章 | [[第12章-扩展与委派-Skills-MCP与子Agent协同\|扩展与委派]] | Skills 渐进披露、MCP 动态工具注册与子 Agent 隔离委派 | 进阶 |
| 第 13 章 | [[第13章-设计精华与架构得失-四方横评与工程启示\|设计精华与横向对比]] | 工业级 Desktop Harness 的 5 大设计宝藏与局限权衡 | 总结 |

---

## 三、素材基线：代码取证路径

本教程的所有事实都可在一份检出的 Zed 官方源码仓库中复核验证：

| 模块 / 领域 | 核心文件路径 | 规模（行数） | 核心取证点 |
|------------|-------------|-------------|-----------|
| ACP 协议抽象 | `crates/acp_thread/src/connection.rs` | 1,138 行 | `AgentConnection` 接口与 8 个可选能力 trait |
| 会话与投影 | `crates/acp_thread/src/acp_thread.rs` | 11,442 行 | `AcpThread`、`AgentThreadEntry`、`ToolCall` 状态机 |
| 原生线程状态机 | `crates/agent/src/thread.rs` | 8,895 行 | `Thread` 结构体、双层执行循环、上下文压缩 |
| 原生 Agent 胶水 | `crates/agent/src/agent.rs` | 7,369 行 | `NativeAgentConnection`、事件向 ACP 投影转化 |
| 外部 Agent 接入 | `crates/agent_servers/src/acp.rs` | 5,069 行 | stdio JSON-RPC 管道、调试回退、进程生命周期 |
| 工具系统核心 | `crates/agent/src/tools.rs` | 294 行 | `tools!` 宏、23 个内置工具定义、三道静默闸门 |
| 代码编辑会话 | `crates/agent/src/tools/edit_session.rs` | 1,299 行 | `EditSession`、编辑管线控制 |
| 流式模糊匹配 | `crates/agent/src/tools/edit_session/streaming_fuzzy_matcher.rs` | 1,179 行 | Levenshtein 动态规划矩阵、行对齐算法 |
| 流式 JSON 解析 | `crates/agent/src/tools/edit_session/streaming_parser.rs` | 1,304 行 | 增量 delta 提取、悬空转义字符抑制 |
| 终端工具实现 | `crates/agent/src/tools/terminal_tool.rs` | 3,810 行 | 命令安全解析、输出流截断、PTY 交互绑定 |
| 权限判定引擎 | `crates/agent/src/tool_permissions.rs` | 2,419 行 | 硬编码禁令正则、4 级权限模式解析 |
| OS 跨平台沙箱 | `crates/sandbox/src/` | 9,400 行 | `linux_bubblewrap.rs`、`macos_seatbelt.rs`、`windows_wsl.rs` |
| 系统提示词模板 | `crates/agent/src/templates/system_prompt.hbs` | 279 行 | 生产环境完整系统提示词装配规范 |
| 规则与技能系统 | `crates/prompt_store/` 与 `crates/agent_skills/` | 4,171 行 | 9 类规范识别、`.agents/skills` 渐进式加载 |
| 多模型适配层 | `crates/language_models/src/provider/` | 18,071 行 | 19 个 Provider 的差异抹平与流式适配 |

---

## 四、四方框架架构谱系对照

| 维度 | [[Pi/README-教程总览\|Pi-Agent]] | [[DeepSeek Harness/README-教程总览\|DeepSeek Harness]] | Claude Code | **Zed Agent** |
|------|-----------|------------------------|-------------|---------------|
| **主导哲学** | 减法 —— 极简核心，以轻量扩展补充 | 拆分 —— 一切皆插件，IoC 驱动所有能力 | 黑箱 —— 纵向一体化 CLI 终端工具 | **平权 —— 协议驱动，端侧安全与原生外部统一** |
| **主语言** | TypeScript | TypeScript | TypeScript (编译混淆) | **Rust** |
| **接入接缝** | 动态注册的 Tools / Extensions | 20+ 个 Seam 服务与 Profile Patch | 内部硬编码循环与 CLI 参数 | **ACP（Agent Client Protocol）绝对抽象** |
| **内置工具数** | 4 核心 + 3 辅助 | 27 个（由 Preset 动态决定） | ~15 个内建工具 | **23 个编译期注册工具** |
| **编辑策略** | 基础文件全写 / 简单替换 | 标准 Tool 插件调用 | 结构化 Patch 替换 | **流式增量模糊行匹配 + Myers 实时渲染** |
| **沙箱隔离** | 无（宿主裸跑，依赖代码规约） | 4 层软件策略过滤 | 部分 Docker / 容器沙箱 | **OS 原生沙箱（bwrap/seatbelt/wsl）+ 进程内 HTTP 代理** |
| **安全防线** | 扩展自定义确认回调 | 策略插件拦截 | 用户询问确认弹窗 | **5 大硬编码绝对阻断 + 4 级规则 + 线程独立 Grant 缓存** |
| **会话持久化** | 扁平 JSON 追加日志 | 事件溯源 JSONL | 磁盘 Session 存储 | **SQLite (`db.rs`) + 内存会话管理** |

---

## Related Documents

- [[Zed Agent 研究摘要]] —— 本教程的完整调研背景、代码基线与核心架构洞察
- [[原始资料/00-资料索引]] —— 官方源码、协议规范与关键代码文件对照索引
- [[Pi/README-教程总览|Pi-Agent 深度教程]] —— 极简主义与减法哲学的对照组
- [[DeepSeek Harness/README-教程总览|DeepSeek Harness 深度教程]] —— 全插件化与 Seam 架构的对照组

---
