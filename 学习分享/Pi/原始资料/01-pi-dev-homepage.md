---
title: pi.dev 主页内容
date: 2026-04-22
tags:
  - AI学习
  - agent
source: https://pi.dev/
concepts:
  - "[[Agent会话树模型]]"
  - "[[Pi Coding Agent]]"
  - "[[Steering vs Follow-up消息队列]]"
---

# pi.dev 主页内容归档

> [!info] 抓取说明
> 抓取日期：2026-04-22；内容为 pi.dev 主页各章节的核心文本摘录，保留原话引用。

---

## 项目定位

> "There are many coding agents, but this one is mine."
>
> — pi.dev 首屏标语，作者：Mario Zechner (Earendil Inc.)

## Why Pi

> "Pi is a minimal terminal coding harness. Adapt pi to your workflows, not the other way around."

Pi 通过 TypeScript 模块、Skills、Prompt 模板、主题支持扩展；这些扩展以 package 形式通过 npm 或 git 分发。

## Philosophy

> "Pi is aggressively extensible so it doesn't have to dictate your workflow."

刻意排除（不做成内置特性）：
- MCP
- Sub-agents
- Permission popups
- Plan mode
- Built-in to-dos
- Background bash

这些能力由用户通过扩展自行构建，或从社区包安装。

## Providers & Models

- 支持 15+ Provider：Anthropic、OpenAI、Google、Azure、Bedrock、Mistral、Groq 等
- 数百个可用模型
- 会话中途可切换模型
- 支持在"收藏模型"之间循环切换

## Sessions

> "Sessions are stored as trees. Use `/tree` to navigate to any previous point and continue from there."

- 会话以**树形结构**存储
- `/tree` 命令：跳到任意历史节点继续
- `/export`：导出会话为 HTML
- `/share`：通过 GitHub Gist 分享

## Context

- `AGENTS.md`：项目级指令
- `SYSTEM.md`：自定义 system prompt
- Auto-compaction：自动摘要压缩老消息
- Skills：按需加载能力
- Prompt Templates：可复用 Markdown 模板
- 扩展可注入动态上下文（支持 RAG、长期记忆）

## Queuing

Agent 工作期间的用户输入：
- `Enter` 提交 **steering message**（打断当前方向）
- `Alt+Enter` 提交 **follow-up**（排队等待下一轮）

## Extensions

> "Features that other agents bake in, you can build yourself."

TypeScript 扩展访问：tools、commands、keybindings、events、TUI。

50+ 文档化示例，涵盖：
- Sub-agents
- Plan mode
- Permission gates
- Path protection
- SSH execution
- Sandboxing

## Packages

> "Bundle extensions, skills, prompts, and themes as packages. Install from npm or git."

- 发布到 npm（用 `pi-package` 关键字）
- 或通过 git 仓库直接安装
- `/packages` 浏览器：按 extension / skill / theme / prompt 过滤；可按下载量、发布日期、字母序排序

## Integration

四种运行模式：
1. **Interactive TUI**（默认）
2. **Print / JSON**：`pi -p "query" --mode json`
3. **RPC Protocol**：非 Node 语言集成
4. **Embedded SDK**：嵌入 TypeScript 应用

## 代码片段

```bash
# 安装
npm install -g @mariozechner/pi-coding-agent

# 交互模式
pi

# 脚本模式
pi -p "query"
pi -p "query" --mode json

# 安装扩展
pi install npm:@foo/pi-tools
pi install git:github.com/badlogic/pi-doom

# 临时加载
pi -e git:github.com/user/repo
```

## 关键链接

| 链接 | 用途 |
|------|------|
| https://github.com/badlogic/pi-mono | 源码仓库 |
| https://www.npmjs.com/package/@mariozechner/pi-coding-agent | npm 发布页 |
| https://pi.dev/packages | 社区包浏览 |
| Discord | 社区讨论 |

## License

MIT（根据 GitHub 仓库声明）

---

## Related Documents

- [[00-资料索引]]
- [[学习分享/Pi/Pi 研究摘要]]

---
