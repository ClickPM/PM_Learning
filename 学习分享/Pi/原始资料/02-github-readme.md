---
title: pi-mono GitHub 简介
date: 2026-04-22
tags:
  - AI学习
  - agent
source: https://github.com/badlogic/pi-mono
concepts:
  - "[[Agent会话树模型]]"
  - "[[Pi Coding Agent]]"
---

# pi-mono GitHub README 归档

> [!info] 抓取说明
> 抓取日期：2026-04-22；内容为 `badlogic/pi-mono` 仓库的核心架构与子包信息摘录。

---

## 仓库定位

pi-mono 是一个 **AI Agent 工具链的 monorepo**，集成了构建 AI Agent 和管理 LLM 部署所需的多个专用包。

- **主语言**：TypeScript (96.2%) + JavaScript (2.8%)
- **构建系统**：npm workspaces
- **作者**：Mario Zechner（badlogic，Earendil Inc.）
- **License**：MIT

## 子包清单

| Package | 描述 |
|---------|------|
| `@mariozechner/pi-ai` | 多 Provider 统一 LLM API（OpenAI、Anthropic、Google 等） |
| `@mariozechner/pi-agent-core` | Agent 运行时（工具调用 + 状态管理） |
| `@mariozechner/pi-coding-agent` | 交互式编码 Agent CLI（即 `pi` 命令） |
| `@mariozechner/pi-tui` | 终端 UI 库（差分渲染） |
| `@mariozechner/pi-web-ui` | AI 聊天 Web 组件 |
| `@mariozechner/pi-mom` | Slack Bot，把消息委托给 pi 编码 Agent |
| `@mariozechner/pi-pods` | GPU Pod 上 vLLM 部署的管理 CLI |

## 架构层次

```
应用层：  pi-coding-agent   pi-mom   pi-web-ui
           │                 │       │
           └─────┬───────────┴───────┘
                 │
运行时层：   pi-agent-core （工具调用、状态管理）
                 │
模型层：     pi-ai        （15+ Provider 统一 API）

部署工具：  pi-pods        （独立，不依赖上述层）
UI 工具：   pi-tui         （被 pi-coding-agent 使用）
```

## 开发命令

```bash
npm install          # 安装依赖
npm run build        # 构建所有包
npm run check        # Lint / 格式化 / 类型检查
./test.sh            # 运行测试
./pi-test.sh         # 从源码运行 pi
```

## 项目哲学（摘自 README）

作者强调 **"public OSS session data"** 的价值：

> 用真实世界的任务、工具调用、失败和修复来改进编码 Agent，而不是靠玩具级基准测试。

配套工具 `pi-share-hf` 支持将会话发布到 Hugging Face 数据集，形成公开的 Agent 训练/评估语料。

## 配套基础设施

- **pi.dev/packages**：社区扩展浏览（npm `pi-package` 关键字）
- **Discord**：社区讨论
- **Hugging Face Datasets**（通过 `pi-share-hf`）：公开会话语料

## 与 pi-coding-agent（pi CLI）的关系

`pi` 命令只是 monorepo 的一个出口。真正的重构价值在：
- 想自建 Agent → 用 `pi-agent-core` + `pi-ai`
- 想要差分渲染 TUI → 只装 `pi-tui`
- 想做 Slack/Web 接入 → 参考 `pi-mom` / `pi-web-ui`

这种**可拆解式分层**与我们在 [[学习分享/Pi/Pi 研究摘要#二、核心能力]] 中讨论的"四种集成模式平权"是同一设计理念的两个侧面。

---

## Related Documents

- [[00-资料索引]]
- [[01-pi-dev-homepage]]
- [[学习分享/Pi/Pi 研究摘要]]

---
