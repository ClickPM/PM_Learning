---
title: 第12章-扩展与委派-Skills-MCP与子Agent协同
date: 2026-09-10
tags:
  - AI学习
  - harness
  - agent
concepts:
  - "[[Zed 扩展与委派]]"
---

# 第12章：扩展与委派 —— Skills、MCP 与子 Agent 协同

> 单体智能体再强大，其单次交互的上下文容量与注意力带宽终究存在物理极限。当面对复杂的跨仓库架构重构、海量领域特化 SOP 或是需要并行查阅大量模块的代码任务时，单体设计必然走向崩溃。Zed 构筑了一套由内而外的三级扩展与委派体系 —— 基于“渐进式披露”的 Skills 技能系统、基于开放生态的 MCP（Model Context Protocol）客户端，以及具备强上下文隔离与级联生命周期的子智能体（Subagent）编排。本章将全面拆解这一协同网络。

---

## 一、开场：从单体智能体到分布式协作网络

在智能体工程演进的早期，人们往往试图把所有工具和所有知识一股脑塞进一个巨大的 System Prompt 中。这种做法在真实工业场景下迅速撞墙：
1. **注意力稀释（Attention Dilution）**：系统提示词超过 30k Token 后，大模型对具体用户指令的遵循能力呈现断崖式下跌；
2. **工具 Schema 爆炸**：当注册了 50 个工具时，单纯描述这些工具的 JSON Schema 就会吃掉上万 Token，模型在挑选工具时极易发生幻觉误用；
3. **上下文污染（Context Pollution）**：探索性排查产生的数万行调试日志与核心代码审查纠缠在一起，导致智能体彻底“迷失”。

Zed 的解法是**分而治之的三级协同体系**：
- **第一级：知识与 SOP 扩展（Skills）** —— 用最小的元数据目录占位，智能体在需要时才按需调取全文（渐进式披露）；
- **第二级：外部工具与数据协议扩展（MCP）** —— 以标准协议动态挂载外部数据库、文档检索器与三方服务；
- **第三级：任务与算力多线程委派（Subagents）** —— 派生具备全新空白上下文的子智能体并发执行探查，最后仅回传高密度精炼结论。

---

## 二、Skills 系统：渐进式披露与严格预算防御

在 `crates/agent_skills/agent_skills.rs`（2,204 行）中，Zed 实现了目前行业内最为精炼的技能加载内核。

```mermaid
flowchart TD
    subgraph Storage_Layout["文件系统双层存储架构"]
        GlobalSkills["全局技能目录<br/>~/.agents/skills/*/SKILL.md<br/>(%USERPROFILE%\\.agents\\skills)"]
        ProjectSkills["项目局部技能目录<br/>&lt;project_root&gt;/.agents/skills/*/SKILL.md"]
    end

    subgraph Scan_Phase["第一阶段: 启动时轻量扫描与预算控制"]
        Concurrency["并发 I/O 限制<br/>SKILL_IO_CONCURRENCY = 16"]
        ParseFrontmatter["仅提取 YAML Frontmatter<br/>(name + description)"]
        BudgetGuard{"50KB 目录预算截断<br/>MAX_SKILL_DESCRIPTIONS_SIZE"}
    end

    subgraph Prompt_Phase["第二阶段: 提示词元数据植入"]
        CatalogBlock["&lt;available_skills&gt;<br/>注入微小元数据目录"]
    end

    subgraph Execution_Phase["第三阶段: 按需渐进式披露"]
        MatchTask{"模型判定任务与某技能匹配?"}
        CallSkill["调用 skill(name) 工具"]
        ReadBody["按需读取完整 SKILL.md 正文<br/>MAX_SKILL_FILE_SIZE = 100KB"]
        ExecuteSOP["精确执行领域特化 SOP"]
    end

    GlobalSkills --> Concurrency
    ProjectSkills --> Concurrency
    Concurrency --> ParseFrontmatter
    ParseFrontmatter --> BudgetGuard
    BudgetGuard --> CatalogBlock
    CatalogBlock --> MatchTask
    MatchTask -->|匹配成功| CallSkill
    CallSkill --> ReadBody
    ReadBody --> ExecuteSOP
```

### 2.1 目录结构与作用域隔离
系统支持全局与项目两个层级的技能存储：
- **项目局部作用域**：位于每个工程的 `.agents/skills/<skill-name>/SKILL.md`，专属于当前仓库（如特定的部署 SOP、专有框架编写指南）；
- **全局作用域**：位于用户主目录的 `~/.agents/skills/<skill-name>/SKILL.md`（Windows 上为 `%USERPROFILE%\.agents\skills`），跨项目共享。

### 2.2 渐进式披露的两阶段法则
1. **阶段一（元数据目录注入）**：在系统提示词组装时，系统绝对不会把几十个技能的全文塞进去。它仅在 `<available_skills>` 块中渲染出简短的索引：
   ```xml
   <available_skills>
     <skill>
       <name>axure-extractor</name>
       <description>Structured extraction of Axure RP prototypes...</description>
       <location>~/.agents/skills/axure-extractor/SKILL.md</location>
     </skill>
   </available_skills>
   ```
2. **阶段二（按需动态提取）**：大模型平时只知道“我有这个技能”，当用户真正说“帮我提取 Axure 原型”时，模型主动发起工具调用 `skill(name: "axure-extractor")`，此时系统才通过 `skill_tool.rs` 毫秒级读取正文注入后续对话！

### 2.3 工业级三大预算守卫（Budgets）
在 `crates/agent_skills/agent_skills.rs:37-55` 中，Zed 硬编码了三道安全配额：

```rust
// crates/agent_skills/agent_skills.rs:37-55
/// 并发扫描 I/O 上限，防止成百上千个 skills 冲垮 OS 文件描述符
const SKILL_IO_CONCURRENCY: usize = 16;

/// 单个 SKILL.md 文件的尺寸硬上限 (100KB)
pub const MAX_SKILL_FILE_SIZE: usize = 100 * 1024;

/// 系统提示词中所有技能元数据描述的总上限 (50KB)
pub const MAX_SKILL_DESCRIPTIONS_SIZE: usize = 50 * 1024;
```
【来源：crates/agent_skills/agent_skills.rs:37-55】

一旦某个技能的描述过于冗长，系统会自动发出 `SkillLoadWarning::DescriptionTooLong` 告警并在提示词中截断；一旦文件超过 100KB，强制拒绝加载，坚决捍卫系统的上下文经济学底线。

---

## 三、MCP 客户端集成：`crates/context_server`

在 `crates/context_server/src/context_server.rs` 中，Zed 实现了作为 **Model Context Protocol（MCP）客户端**的完整网络与进程驱动。

### 3.1 传输模式双驱动
1. **Stdio 进程管道（`ContextServerTransport::Stdio`）**：
   - 启动本地命令行工具（如 `npx @modelcontextprotocol/server-postgres`）；
   - 通过进程的标准输入输出（stdin/stdout）建立双向 JSON-RPC 通道；
2. **远程 HTTP / SSE 流式传输（`ContextServerTransport::Custom`）**：
   - 针对内网或公网部署的微服务型 MCP 节点，支持 Streamable HTTP / Server-Sent Events；
   - 实现了完整的 HTTP 认证握手（`crates/context_server/src/oauth.rs: WwwAuthenticate`）。

### 3.2 动态工具接入：`ContextServerRegistry`
在 `crates/agent/src/tools/context_server_registry.rs`（656 行）中，外部 MCP Server 提供的能力被无缝桥接：
- 动态向 MCP Server 查询 `tools/list`；
- 将每一个远端返回的 MCP Tool 动态编译为 `LanguageModelRequestTool`；
- 直接并入当前 `Thread` 的候选工具集中！模型调用该工具时，调用载荷通过 JSON-RPC 自动中继给 MCP Server 执行，并将返回值透明交回 Agent 循环。

---

## 四、子 Agent 委派：`spawn_agent_tool.rs`

如果说 Skills 扩展了认知，MCP 扩展了手脚，那么 **`spawn_agent`（派生子智能体）** 就赋予了系统多线程并发解决复杂问题的能力。

在 `crates/agent/src/tools/spawn_agent_tool.rs`（311 行）中，定义了这一强大的委派原语：

```rust
// crates/agent/src/tools/spawn_agent_tool.rs:40-52
#[derive(Debug, Clone, Serialize, Deserialize, JsonSchema)]
pub struct SpawnAgentToolInput {
    /// 在 UI 上展示的任务简短标签（如 "Researching alternatives"）
    pub label: String,
    
    /// 发送给子智能体的具体任务提示词（要求必须自包含全部必要上下文）
    pub message: String,
    
    /// 可选：如果希望继续与先前已存在的某个子 Agent 对话，传入其 session_id；省略则创建全新实例
    pub session_id: Option<acp::SessionId>,
}
```
【来源：crates/agent/src/tools/spawn_agent_tool.rs:40-52】

### 4.1 为什么必须强调“自包含上下文”？
注意工具在系统提示词中的权威规范：
> *"An agent does not see your conversation history. Include all relevant context (file paths, requirements, constraints) in the message."*

**深度架构解密**：
子 Agent 之所以高效，是因为它**不继承父智能体臃肿的万行历史**！
它拥有一个全新的、纯净的上下文窗口。因此，父智能体必须像项目经理给外包专家下发工单一样，在 `message` 中清晰写明：“请阅读 `src/db.rs` 中的第 100-200 行，分析这里的并发连接池为什么会发生死锁，给出修复建议”。

```mermaid
sequenceDiagram
    participant Main as 主线程 Agent
    participant Tool as spawn_agent 工具
    participant Sub as 子智能体 Thread (纯净上下文)
    participant LLM as LLM Provider

    Main->>Tool: 调用 spawn_agent(label, message)
    Tool->>Sub: Thread::new_subagent(parent)
    Note over Sub: 继承模型配置与 linked_action_log
    Sub->>LLM: 带着紧凑的目标独立运行双层循环
    loop 子智能体内部迭代
        LLM-->>Sub: 执行 grep / read_file
    end
    Sub-->>Tool: 产出最终终结消息 (Final Message)
    Tool-->>Main: 回传结构化结论，数万 Token 探查过程被彻底物理丢弃！
```

### 4.2 会话复用与追加交互（Session Continuation）
如果主 Agent 在收到子 Agent 的研究报告后，发现还有一处细节没弄懂，它不需要重新派生一个全新的人格。
通过在下一次调用中传递 `session_id: Some("subagent_123")`，主 Agent 可以直接在这个子智能体的生命周期中追加提问：
> *"针对你刚才提到的第二点，如果把连接池大小改成 32 会怎样？"*
子 Agent 带着它刚刚建立起来的局部代码记忆，立即完成高精度补充解答！

### 4.3 级联生命周期与配置继承
在 `crates/agent/src/thread.rs:1331` 中，子智能体的创建逻辑展现了极高的严谨性：
- **配置继承**：`test_subagent_inherits_settings_at_creation` 证明，子智能体在诞生时会自动继承父线程的模型选择、Thinking 预算、执行速度以及沙箱策略；
- **级联取消（Cascade Cancellation）**：父线程通过 `running_subagents: Vec<WeakEntity<Thread>>` 持有所有活跃子 Agent 的弱引用。一旦用户在主界面点击“Cancel”或关闭标签页，母体立即向下广播取消信号，所有在后台跑代码的子 Agent 瞬间被同步杀死，杜绝后台算力空转；
- **修改审计归流（`linked_action_log`）**：子 Agent 如果在委派任务中修改了文件，其所有的代码编辑动作会被自动汇聚到父线程持有的 `linked_action_log` 中，最终统一呈现在主界面供人类开发者审阅。

---

## 五、同级并行对话：`create_thread_tool.rs`

除了黑盒委派的 `spawn_agent`，Zed 还通过 `create_thread_tool.rs`（201 行）提供了另一种协作维度：
- `spawn_agent` 是**智能体之间（Agent-to-Agent）**的静默分工；
- `create_thread` 则是**面向人类开发者（Human-facing）**的上下文平行裂变。当主智能体发现当前任务涉及完全不同维度的独立模块时，它可以主动调用 `create_thread` 为用户开辟一个全新的同级 Tab 窗口，让开发者可以在另一个会话中同时开展互不干扰的对话。

---

## 六、动手复核

你可以在本地源码检出中执行以下命令，验证本章引用的关键数据与结构定义：

```bash
# 1. 验证 agent_skills 中三大核心预算常量的定义
sed -n '35,55p' crates/agent_skills/agent_skills.rs

# 2. 查看 spawn_agent 工具结构体的输入定义
sed -n '40,65p' crates/agent/src/tools/spawn_agent_tool.rs

# 3. 检查子 Agent 级联取消与弱引用持有的代码
grep -n -C 5 "running_subagents" crates/agent/src/thread.rs

# 4. 检查 context_server 中支持的传输模式定义
grep -n -C 5 "enum ContextServerTransport" crates/context_server/src/context_server.rs

# 5. 查看子 Agent 继承父线程配置的单元测试
grep -n -C 10 "test_subagent_inherits_settings_at_creation" crates/agent/src/thread.rs
```

---

## 七、总结

三级扩展体系将 Zed Agent 从一个孤立的对话框，蜕变为了一个充满无限延展可能的协同工作站：
- **Skills 实现了知识的四两拨千斤**：用微小的 50KB 元数据索引，按需撬动庞大的专业领域 SOP；
- **MCP 打通了工具的全球大生态**：让本地与远程数据、三方服务自由插入 Agent 神经元；
- **Subagents 构建了并发与隔离的执行集群**：以完全纯净的独立上下文、级联取消与审计流归集，优雅解决了长任务上下文膨胀的世纪难题。

在下一章 —— 本教程的**终结篇（第 13 章）**中，我们将汇聚前 12 章的全部洞见，进行一次宏大的四方框架哲学横评，并提炼出 Zed Agent 留给整个软件工程界的五大经典设计宝藏。

---

## Related Documents

- [[README-教程总览]] —— 教程目录与阅读指南
- [[第11章-上下文工程-从Handlebars模板到AGENTS-md]] —— 上一章：系统提示词装配与规则层叠
- [[第13章-设计精华与架构得失-四方横评与工程启示]] —— 下一章：终章 · 架构设计精华与四方横评
- [[第3章-Thread状态机-双层循环与会话生命周期]] —— 子 Agent 派生与避免并发死锁回顾

---
