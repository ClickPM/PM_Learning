---
title: README-教程总览
date: 2026-08-25
tags:
  - AI学习
wiki_exclude: true
---

# TypeScript 深度教程

> 递归抓取并整合[菜鸟教程 TypeScript 系列](https://www.runoob.com/typescript/ts-tutorial.html)与[TypeScript 官方 Handbook](https://www.typescriptlang.org/zh/docs/handbook/typescript-from-scratch.html)：共抓取 196 个页面（菜鸟教程 72 篇、官方完整侧栏 124 篇，含 TypeScript 1.1～6.0 Release Notes），重组为 JavaScript 基础 → TypeScript 类型系统 → 工程化 → 高级类型 → 模块与声明 → 浏览器与工具链 → 版本演进 → 实战的完整路径。

> [!info] 本教程的定位
> 这不是对网页的逐段搬运，而是面向实践重新组织的中文教程。菜鸟教程提供中文主题广度和示例，官方 Handbook 补齐函数与对象细节、类型操作、模块理论、声明文件、JSDoc、DOM/JSX、构建工具和项目配置。每个抓取页面都记录在[[学习分享/TypeScript深度教程/原始资料/01-递归抓取覆盖清单|递归抓取覆盖清单]]中，并映射到至少一个整合章节。

> [!important] Wiki 编译排除
> 本目录中的全部 Markdown 文档均带有 `wiki_exclude: true`，不会被 wiki-compile 扫描、提炼或写入概念库。

---

## 一、学习目标

完成本教程后，你应该能够：

1. 解释 TypeScript 与 JavaScript 在语法、类型检查和运行时上的关系。
2. 使用基础类型、联合类型、接口、类型别名、泛型和类型收窄描述业务数据。
3. 正确处理 `null`、`undefined`、`unknown`、`any`、异步错误和外部数据。
4. 配置 `tsconfig.json`，组织模块、声明文件和多包项目。
5. 阅读并使用条件类型、映射类型、工具类型、`keyof`、索引访问类型和 `infer`。
6. 在 Node.js、React 或 Vue 项目中建立类型安全边界，并从 JavaScript 渐进迁移。

## 二、章节结构

| 章节 | 核心内容 | 难度 |
|---|---|---|
| [[学习分享/TypeScript深度教程/第1章-开篇-TypeScript与JavaScript及开发环境|第1章：开篇]] | TypeScript 定位、类型擦除、安装、编译、VS Code | 入门 |
| [[学习分享/TypeScript深度教程/第2章-语言基础-变量类型运算与控制流|第2章：语言基础]] | 变量、基础类型、数组、元组、枚举、控制流 | 入门 |
| [[学习分享/TypeScript深度教程/第3章-函数与对象-签名重载接口类与泛型|第3章：函数与对象]] | 函数、重载、对象、接口、类、泛型 | 基础 |
| [[学习分享/TypeScript深度教程/第4章-类型建模-联合交叉字面量与类型收窄|第4章：类型建模]] | 联合、交叉、字面量、守卫、判别联合 | 核心 |
| [[学习分享/TypeScript深度教程/第5章-集合异步与错误边界|第5章：集合、异步与错误]] | Map、Set、迭代器、Promise、async/await、Result | 基础 |
| [[学习分享/TypeScript深度教程/第6章-模块化工程-tsconfig模块声明与迁移|第6章：模块化工程]] | tsconfig、模块、声明文件、路径映射、JS 迁移 | 工程 |
| [[学习分享/TypeScript深度教程/第7章-高级类型-工具条件映射索引与infer|第7章：高级类型]] | Utility Types、条件类型、映射类型、keyof、infer | 进阶 |
| [[学习分享/TypeScript深度教程/第8章-类的高级能力-继承抽象混入与装饰器|第8章：类的高级能力]] | 继承、多态、抽象类、修饰符、Mixin、装饰器 | 进阶 |
| [[学习分享/TypeScript深度教程/第9章-大型工程-Monorepo项目引用测试与性能|第9章：大型工程]] | Project References、Monorepo、测试、性能 | 工程 |
| [[学习分享/TypeScript深度教程/第10章-综合实战-Node服务与前端框架类型设计|第10章：综合实战]] | Node.js、React、Vue、API 类型边界 | 实战 |
| [[学习分享/TypeScript深度教程/第11章-兼容性与推断-结构类型方差与类型关系|第11章：兼容性与推断]] | 结构类型、赋值兼容、方差、推断与不同编程背景 | 进阶 |
| [[学习分享/TypeScript深度教程/第12章-模块深潜-宿主解析ESM-CJS与发布策略|第12章：模块深潜]] | 宿主、解析、ESM/CJS、库发布 | 进阶 |
| [[学习分享/TypeScript深度教程/第13章-声明文件-类型值命名空间与库发布|第13章：声明文件]] | `.d.ts`、声明合并、模块增强与发布 | 进阶 |
| [[学习分享/TypeScript深度教程/第14章-JavaScript渐进类型化-JSDoc检查与声明生成|第14章：JavaScript 渐进类型化]] | `checkJs`、JSDoc、迁移与声明生成 | 工程 |
| [[学习分享/TypeScript深度教程/第15章-浏览器开发-DOM-JSX与资源管理|第15章：浏览器开发]] | DOM、JSX、Symbol 与资源生命周期 | 应用 |
| [[学习分享/TypeScript深度教程/第16章-构建与工具链-tsc-Babel-Watch及多环境集成|第16章：构建与工具链]] | tsc、Babel、Watch、bundler 和多环境 | 工程 |
| [[学习分享/TypeScript深度教程/第17章-版本演进-TypeScript1到6的关键能力路线|第17章：版本演进]] | TypeScript 1.x～6.0 的能力演进与升级路线 | 参考 |
| [[学习分享/TypeScript深度教程/第18章-设计精华-写出可靠TypeScript的原则|第18章：设计精华]] | 可靠 TypeScript 的原则、反模式、后续路线 | 总结 |

## 三、建议路线

- **JavaScript 初学者**：严格按第 1～6 章学习，并同步补齐 JavaScript 对象、原型、模块、Promise 与事件循环。
- **有 JavaScript 经验**：第 1 章快速建立正确定位，重点学习第 3、4、6、7 章。
- **前端开发者**：基础章节后直达第 7、9、10 章，特别关注外部数据校验、组件 Props 与状态建模。
- **Node.js 开发者**：重点学习第 5、6、9、10 章，明确类型检查不能替代运行时输入校验。
- **维护大型项目**：把第 4、6、7、9、11～18 章作为长期手册。

## 四、贯穿全书的心智模型

```text
JavaScript 决定运行时语义
        ↓
TypeScript 在运行前分析代码并报告类型问题
        ↓
编译时擦除类型，输出 JavaScript
        ↓
浏览器或 Node.js 执行 JavaScript
```

> [!warning] TypeScript 不会验证网络响应
> `const user = await response.json() as User` 只是告诉编译器“相信我”，并没有验证真实数据。跨网络、文件、数据库和用户输入的边界仍需运行时校验。

## 五、资料边界

本教程参考了菜鸟教程 TypeScript 系列当前目录所覆盖的基础类型、函数、类、泛型、模块、高级类型、工程配置和框架实战，也采用了官方文档对 TypeScript 定位的解释。示例、结构、练习和工程建议均重新组织，用于个人学习与 Obsidian 内部检索。

原始页面索引见：[[学习分享/TypeScript深度教程/原始资料/00-资料索引|原始资料索引]]。

---

## Related Documents

- [[学习分享/TypeScript深度教程/第1章-开篇-TypeScript与JavaScript及开发环境|第1章：TypeScript 与 JavaScript 及开发环境]]
- [[学习分享/TypeScript深度教程/第18章-设计精华-写出可靠TypeScript的原则|第18章：写出可靠 TypeScript 的原则]]
- [[学习分享/TypeScript深度教程/原始资料/01-递归抓取覆盖清单|196 篇递归抓取覆盖清单]]
- [[学习分享/Rust深度教程/README-教程总览|Rust 深度教程]]
- 说明：抓取过程的结构化中间产物为一次性脚本产物，未随仓库提交；可引用成品均收录于 `原始资料/` 目录

---
