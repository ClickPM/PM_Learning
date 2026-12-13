---
title: DeepSeek Harness 研究摘要
date: 2026-08-15
tags:
  - AI学习
  - harness
  - agent
concepts:
  - "[[DeepSeek Harness]]"
---

# DeepSeek Harness 研究摘要

> 主任务：拆解 DeepSeek Harness（dsh）的架构设计与实现，产出一套对标「学习分享/Pi」目录的 13 章深度教程。
> 写作日期：2026-08-15（dsh 开源后第 3 天）。素材来源、取证方法与关键结论如下。

---

## 一、任务与结论速览

| 项 | 结论 |
|----|------|
| 研究对象 | DeepSeek Harness（dsh），`@deepseek-ai/dsh-*` npm 包族 |
| 版本 | `0.1.0-rc.6`（developer preview，官方明示 rc 间破坏性变更） |
| 架构主张 | 一切皆插件：cordis IoC 容器 + 能力 seam 拆分 + 四层配置 patch |
| 产出 | 13 章教程 + README 总览 + 资料索引（本文件）位于 `学习分享/DeepSeek Harness/` |
| 核心洞察 | dsh 与 Pi 是同一道题的两种答案：减法 vs 全插件化 |

## 二、取证方法与素材

全部技术结论基于本机可复核素材，不依赖公网信息：

1. **官方包**：`~/.dsh/profiles/node_modules/@deepseek-ai/` —— 195 包，其中 185 个 dsh 包
2. **官方文档**：385 篇 README（2.54 MB），186 篇中文
3. **打包源码**：各包 `lib/index.js` + `lib/types/*.d.ts`（agent-loop 1295 行、tools 3566 行、session 1885 行）
4. **cordis 源码**：`cordis/src/*.ts`（完整 TS，约 90KB）
5. **配置实测**：`~/.dsh/profiles/web/` 三层 bundle + 8 行用户 patch + 33 行 preset
6. **运行时实测**：
   - 会话日志 `session.jsonl.zstd`（多帧 zstd，272 帧，569 事件 / 21 种类型）
   - 系统提示词 9927 字符（`request/header` 事件）
   - 27 个工具 schema 完整清单
   - 沙箱边界（工作区写成功 / 家目录写被拒）
7. **公网补充**：2026-08-13 开源 v0.1、MIT、口号"一切皆插件"、代号"黑鲸"（搜索摘要，未逐字核实）

## 三、关键发现

### 3.1 三个反直觉的事实

1. **185 个包里只有 1 个含循环逻辑**（`dsh-agent-loop`，1295 行）—— 包数量衡量的是拆分粒度，不是代码规模
2. **模型可见工具是配置产物**（本机 27 个），不是代码写死的 —— 换 preset 换工具集
3. **配置分两套账**（host 平面进程级 / agent 平面会话级）—— web-app 禁掉 24 个工具行，由 preset 每会话补回

### 3.2 五个支柱设计

| 支柱 | 章节 | 一句话 |
|------|------|--------|
| cordis 底座 | 第 2 章 | Context/Service/Plugin/Fiber/inject/dispose 六个概念撑起一切 |
| Profile 分层 | 第 3 章 | 空根 + 四层 patch，config 整体替换非合并，`!!js` 动态求值 |
| Seam 架构 | 第 4 章 | 20+ 能力接缝 = 服务定义 + 可换实现，fs 四层栈是完整样例 |
| 事件溯源 | 第 8 章 | 日志是真源，消息是派生；压缩是遮蔽不是删除 |
| fail-closed | 第 10 章 | 四平台沙箱后端 + 审批一次性授权 + 权限预设 |

### 3.3 与 Pi 的对照结论

- Pi：**减法** —— 4 个包、刻意不做子 agent/权限弹窗/计划模式、YOLO 默认
- dsh：**全插件化** —— 185 个包、四种委派机制、沙箱+审批+预设、事件溯源
- 各自的取舍都是自洽的；判据是"你的系统会不会多平台多后端长期演化"

### 3.4 十条可迁移判断

决策点事件化 / 日志真源+遮蔽压缩 / fail-closed 默认 / 生命周期硬约束 / 依赖用声明 / 横切挂流水线 / 模型体验三段式 / 软引导与硬强制分层 / 抽象与实现分离 / 压缩只追加不删除。

## 四、遗留与限制

- 公网信息均为搜索摘要，未经原网页核实（教程正文不依赖）
- dsh 官方 `.agents/notes/` 设计文档不在 npm 包内，只能转述 README 引述
- Windows ACL 后端的「已验证边界」细节未完整转述（见第 10 章警告）
- 子 agent 调研在本机不稳定（3 次失败），最终由主 agent 自读 README + 1 次成功取证完成

---

## Related Documents

- [[README-教程总览]]
- [[原始资料/00-资料索引]]
- [[Pi/README-教程总览|Pi-Agent 深度教程]] —— 对照组
- [[Harness Engineering/Harness Engineering 研究报告|Harness Engineering 研究报告]]

---
