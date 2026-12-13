---
title: "[源码]AI coding最后一公里问题-Validation流程（从Intent到CI的完整拆解）"
source: https://articles.zsxq.com/id_jm18tgov14m0.html
author:
  - "[[雷哥]]"
published:
created: 2026-06-16
description:
tags:
  - clippings
wiki_exclude: true
---
[来自： 雷哥AI 解决方案](https://wx.zsxq.com/group/28882285418421)

这篇文章整理的是一次完整的代码 validation 讨论：从 `Intent -> Rebase -> Review -> Test -> Document -> Lint -> Push -> PR -> CI` ，一直到后来我们为什么会把它简化成一个更轻量的 `review-push Skill` 。

核心结论先放在前面：

`no-mistakes` 是一个完整的本地 gate 系统。它不是简单地帮你执行几条命令，而是在你的真实远程仓库前面放了一道本地验证门。代码先推到本地 gate remote，gate 在独立 worktree 里跑完整验证流程；只有通过验证后，才会把代码推到真正的 upstream，并尝试创建或更新 PR。  
(源码： [https://github.com/kunchenguid/no-mistakes](https://github.com/kunchenguid/no-mistakes))

而 Skill 不是这个 gate 系统本身。Skill 更像是一份给 Agent 看的操作手册，告诉 Agent 在什么场景下应该怎么调用程序、怎么处理返回结果、什么时候停下来问人。如果我们不想用复杂的 gate，也可以把 Review、Test、Lint、Push 这几步整理成一个轻量 Skill，靠固定脚本和 Agent 协作来完成 push 前验证。

## 一、为什么需要 Validation

传统开发里，开发者通常是这样做的：

1. 本地写代码。
2. 本地跑测试和 lint。
3. `git push origin feature/x` 。
4. 创建 PR。
5. 等 CI。
6. 修失败，再 push。
7. 人工 review。
8. 最后 merge。

Agent 参与编码以后，问题会变得更明显：

- Agent 可以很快改代码，但它也可能改错。
- Agent 可能修了一个点，却破坏另一个点。
- Agent 可能没有理解用户真实意图，只是让测试通过。
- Agent 可能生成看似合理但没有实际验证的代码。
- 如果直接 push 到远程，后续修复、PR、CI 都会变成远程上的噪声。

所以 validation 的目标不是“多跑几个命令”，而是建立一条可重复、可追踪、可自动修复、又不会绕过人的验证链路。

它要解决几个问题：

- 代码是否基于最新主干。
- 代码是否符合用户最初意图。
- 代码是否有明显 bug、风险、边界条件问题。
- 测试是否真的证明功能可用。
- 文档是否同步。
- lint 和格式是否干净。
- push 是否安全。
- PR 描述是否准确。
- CI 是否通过。
- 遇到需要产品判断的问题时，是否让人决策，而不是让 Agent 擅自决定。

## 二、完整流程是不是程序写死的

在 `no-mistakes` 里，完整 pipeline 的节点顺序是固定的。

源码里的顺序是：

```
Intent -> Rebase -> Review -> Test -> Document -> Lint -> Push -> PR -> CI
```

也就是说，这不是 Agent 自己临时决定“先 review 还是先 test”。程序层面已经把这九个节点固定下来了。

可以跳过某些节点，例如：

```sh
no-mistakes axi run --intent "..." --skip pr,ci
```

但这叫“跳过固定节点”，不是“重新编排 pipeline”。如果想改变节点顺序、删除节点、插入新节点，本质上就要改程序，或者另写一个轻量 Skill。

可以用这个图理解：

```
flowchart LR
  A["Intent<br/>提取用户意图"] --> B["Rebase<br/>同步主干和远程分支"]
  B --> C["Review<br/>模型审查代码风险"]
  C --> D["Test<br/>测试和证据"]
  D --> E["Document<br/>同步文档"]
  E --> F["Lint<br/>静态检查和格式"]
  F --> G["Push<br/>推到真实 upstream"]
  G --> H["PR<br/>创建或更新 PR"]
  H --> I["CI<br/>监控检查和修复失败"]
```

每一步都可以产生 finding。finding 不是普通日志，而是结构化结果，通常包含：

- 严重级别： `error` 、 `warning` 、 `info`
- 文件和行号
- 问题描述
- 动作类型： `auto-fix` 、 `ask-user` 、 `no-op`

这三个动作非常重要：

- `auto-fix` ：可以安全自动修的问题，例如局部 bug、错误处理、机械性修复。
- `ask-user` ：涉及需求、产品语义、业务规则、用户意图的问题，必须问人。
- `no-op` ：信息性提醒，不阻塞流程。

## 三、no-mistakes 的 gate 模型

`no-mistakes` 不是直接在你的当前目录里跑所有东西。它的核心设计是 gate remote。

安装后，本地项目会多一个类似这样的 git remote：

```
no-mistakes -> /Users/you/.no-mistakes/repos/<repo-id>.git
```

这个 remote 是一个本地 bare repo。你不是直接 push 到 `origin` ，而是先 push 到 `no-mistakes` ：

```sh
git push no-mistakes HEAD:refs/heads/feature/x
```

或者通过 Agent 入口：

```sh
no-mistakes axi run --intent "增加手工添加血压的功能"
```

`axi run` 内部也会触发一次到 gate remote 的 push，并把 intent、skip 等信息通过 git push options 带过去。

gate remote 收到 push 后，会通过 `post-receive` hook 通知 no-mistakes daemon。daemon 收到通知后，会创建一条 run，并在独立 worktree 里执行 pipeline。

所以完整链路是：

```
sequenceDiagram
  participant Dev as "开发工作区"
  participant Gate as "本地 gate remote"
  participant Daemon as "no-mistakes daemon"
  participant WT as "独立 validation worktree"
  participant Upstream as "真实 upstream"

  Dev->>Gate: git push no-mistakes
  Gate->>Daemon: post-receive notify-push
  Daemon->>WT: 创建/准备 worktree
  WT->>WT: Intent/Rebase/Review/Test/Document/Lint
  WT->>Upstream: Push 通过后的分支
  WT->>Upstream: 创建或更新 PR
  WT->>Upstream: 监控 CI
```

这个模型的好处是：

- pipeline 的改动不会污染你正在开发的工作区。
- Agent 的自动修复发生在 validation worktree 中。
- gate 可以在通过验证前拦住真实远程 push。
- 每个 run 都有日志、状态、finding、round 历史。
- 如果流程中断，你可以重新 attach 或 respond。

它的代价是：

- 比普通脚本复杂得多。
- 会多一个本地 remote。
- 会有 daemon、hook、bare repo、worktree 的概念。
- 使用者需要理解“push 到 gate”和“push 到 origin”的区别。

## 四、Worktree 到底是什么

Worktree 可以理解为同一个 git 仓库对象数据库上的另一个物理 checkout。

它不是复制一份完整仓库，也不是新建一个远程分支。它更像是：

- `.git` 对象、refs 等底层仓库数据可以共享。
- 每个 worktree 有自己的工作目录。
- 每个 worktree 可以有自己的 checkout 状态。
- 不同 worktree 之间文件修改互相隔离。

所以 worktree 适合并行。

比如你可以这样组织：

```
repo/
repo-feature-a/
repo-feature-b/
repo-feature-c/
```

每个目录都是一个 worktree，各自 checkout 不同分支：

```
feature/a
feature/b
feature/c
```

这样多个 Agent 可以在不同目录里同时改代码，互不影响工作区文件。

但要注意一个关键点：严格来说，Git 不推荐也通常不允许同一个本地分支同时被多个 worktree 正常 checkout。也就是说，“一个分支起三个 worktree 同时开发”不是标准用法。

更合理的并行方式是：

```
feature/main-task
feature/main-task-part-a
feature/main-task-part-b
feature/main-task-part-c
```

三个子任务分别在不同 worktree 的不同分支上开发。完成后再把这些子分支合并回集成分支：

```sh
git switch feature/main-task
git merge feature/main-task-part-a
git merge feature/main-task-part-b
git merge feature/main-task-part-c
```

或者用 cherry-pick：

```sh
git cherry-pick <commit-a>
git cherry-pick <commit-b>
git cherry-pick <commit-c>
```

然后再把集成分支提交 PR 到主分支。

`no-mistakes` 里的 worktree 不是为了让你手工并行开发多个功能，而是为了让 validation pipeline 在隔离目录里处理当前 push 的分支。它的核心作用是隔离和可恢复，不是替代你的分支管理策略。

## 五、Intent：第一步是在理解“用户到底想干什么”

Intent 是第一步。

它解决的问题是：代码 diff 只能告诉我们“改了什么”，但不一定告诉我们“为什么改”。

比如 diff 里看到新增了一个表单字段，Review Agent 不知道这是：

- 用户明确要加的功能。
- Agent 自己误加的功能。
- 临时调试残留。
- 为了兼容某个业务规则。

Intent 的作用就是给后续步骤提供任务背景。

Intent 有两种来源。

第一种是用户显式传入：

```sh
no-mistakes axi run --intent "增加手工添加血压的功能"
```

这种情况下，传入的 intent 是权威信息。程序会直接使用它，不再扫描本地 Agent transcript。

第二种是自动推断。

如果没有显式 intent，并且配置里开启了 intent extraction，程序会扫描近期本地 Agent 的会话记录，寻找和本次 diff 文件、时间窗口、提交范围最匹配的 session，然后让 Agent 总结用户意图。

Intent 阶段的特点：

- 它是 best-effort 的。
- 找不到匹配 transcript 不会阻塞 pipeline。
- 推断失败通常会标记为 skipped，而不是让整条流程失败。
- 如果显式传了 `--intent` ，就不会依赖 transcript。
- 提取出来的 intent 会进入后续 Review、Test、Document、Lint、PR 的 prompt。

Intent 的价值在 Review 和 Test 阶段尤其明显。

Review 不只是看代码有没有 bug，还要判断问题是不是挑战了作者意图。如果一个问题涉及“这个功能到底该不该这样做”，就应该是 `ask-user` ，而不是 Agent 自作主张修掉。

Test 也不只是跑单测，而是要验证“用户想要的功能有没有真的工作”。这就是为什么 no-mistakes 的 Test 阶段会强调 evidence。

## 六、Rebase：只影响当前验证分支，不是合并到主分支

Rebase 是第二步。

我们前面讨论时最容易混淆的一点就是：Rebase 不是把你的代码合并到主分支。

它做的是：把当前要验证的分支，放到最新的远程状态上重新应用一遍。

更直白地说：

```
你的功能分支 + 最新主分支代码 -> 更新后的你的功能分支
```

它改变的是当前分支的提交历史或 worktree 状态，不会改主分支。

在 no-mistakes 里，Rebase 大致会做几件事：

1. fetch 最新的 `origin/<default_branch>` ，通常是 `origin/main` 。
2. 如果当前分支不是默认分支，也会 fetch `origin/<branch>` 。
3. 对非默认分支，先尝试 rebase 到 `origin/<branch>` 。
4. 再尝试 rebase 到 `origin/<default_branch>` 。
5. 如果发生冲突，记录冲突文件，进入可修复或待审批状态。
6. 如果 rebase 后分支相对默认分支已经没有 diff，说明变化可能已经被合入，后续步骤可以全部跳过。

可以这样理解：

```
origin/main:       A---B---C
feature/x:        A---D---E

fetch 后发现 main 变成：
origin/main:       A---B---C---F---G

rebase 后：
feature/x:        A---B---C---F---G---D'---E'
```

这里 `D'` 、 `E'` 是重新应用后的提交。主分支没有变，变的是功能分支。

为什么还要 rebase 到 `origin/<branch>` ？

因为 gate 或之前的 pipeline 可能已经在远程功能分支上产生过自动修复提交。如果本地当前 HEAD 没有包含那些提交，就需要先同步远程功能分支，避免覆盖之前的修复。

但如果检测到 force push，说明用户可能明确重写了历史。这个时候 no-mistakes 会跳过 `origin/<branch>` 这个 rebase target，避免把用户想丢弃的旧自动修复提交又带回来。

Rebase 阶段有几个关键边界：

- 它不等于 merge 到主分支。
- 它不修改主分支。
- 它是在 validation worktree 或当前验证分支上操作。
- 有冲突时可以让 Agent 解决，但只应该改冲突相关文件。
- 如果冲突涉及业务取舍，应该让人决策。

## 七、Review：模型审查，但不是随便聊天

Review 是第三步。

这个阶段确实会调用 Agent，也就是使用模型来审查代码。但它不是“让模型随便看看”，而是程序给 Agent 一个明确的 prompt，并要求返回结构化 JSON。

Review prompt 的核心要求包括：

- 阅读相关历史和 diff。
- 聚焦 changed code 引入的风险。
- 必要时检查周边代码、调用点、共享 helper、测试和不变量。
- 不运行测试，因为后面有专门 Test 阶段。
- 分析 bug、风险、代码简化机会。
- 不报告格式、lint、编译、类型检查问题。
- 每个 finding 尽量绑定文件和行号。
- 对每个 finding 设置 action： `ask-user` 、 `auto-fix` 、 `no-op` 。
- 最后给出风险级别： `low` 、 `medium` 、 `high` 。

Review 特别强调一件事：不要把产品判断伪装成代码修复。

例如：

```
“这个功能似乎不应该存在”
“这个字段应该改成配置项”
“这个删除看起来不合理”
```

这些都可能是合理意见，但它们挑战了作者意图，所以默认应该是 `ask-user` 。

而下面这些更可能是 `auto-fix` ：

```
空指针风险
错误处理遗漏
边界条件 bug
安全问题
明显性能回退
机械性代码质量问题
```

### Review 的 prompt 能不能扩展

从当前 no-mistakes 设计看，Review prompt 主要写在程序源码里。用户可以配置一些周边参数，比如：

- 使用哪个 Agent。
- ignore patterns。
- auto-fix 次数。
- intent 是否启用。

但“Review 规范本身”不是一个简单开放的外部 `review.md` 。

这就是我们讨论时觉得不舒服的地方：如果你在 Java 项目、JS 项目、Python 项目里想使用不同 review 规范，写死的通用 prompt 就会不够灵活。

如果想调整，有几种方式：

1. fork 或修改 no-mistakes 源码，直接改 Review prompt。
2. 给项目增加更具体的测试、lint、文档和代码规范，让 Agent 在上下文中读到。
3. 使用更轻量的 Skill，把 review 规范放到 `review.md` ，让子 Agent 按这个文件执行。

我们后来选择的轻量方案就是第三种。

### Review 的自动修复是不是每次新开 Agent

每次自动修复本质上都是一次新的 `Agent.Run` 调用。

对于不同 Agent 后端，底层可能是一次新的 CLI 调用、一个新的 subprocess，或者一个 agent server 的一次新请求。但从 pipeline 逻辑看，每一轮都是重新进入 step：

```
Review 初审 -> 产生 findings -> 选择 auto-fix findings -> Fix Prompt -> Agent 修改 -> Review 复查
```

它不会简单把上一次完整对话无脑带进去，而是把上一次 finding、round history、user intent 等结构化信息放进新的 prompt。

这也是为什么后来我们设计 `review-push Skill` 时，强调 Review 要用子 Agent。原因不是神秘，而是为了避免 review 上下文污染主 Agent 后续的修复、测试、lint 和 push 决策。

## 八、自动修复循环：不是无限跑

no-mistakes 的每个 step 都有可能进入“执行 -> 发现问题 -> 修复 -> 复查”的循环。

循环的控制权在 executor 里。

大致逻辑是：

```
执行 step
  如果没有阻塞 finding -> 完成
  如果有 auto-fix finding 且 auto-fix 次数没用完 -> 进入 fix mode，重跑 step
  如果有 ask-user finding -> 暂停，等待用户 approve/fix/skip/abort
  如果用户选择 fix -> 带着用户选中的 finding 和说明重跑 step
  如果用户 approve -> 当前 step 通过
  如果用户 skip -> 当前 step 跳过
  如果用户 abort -> 整个 run 失败或取消
```

默认配置里，auto-fix 次数大致是：

```yaml
auto_fix:
  rebase: 3
  lint: 3
  test: 3
  review: 0
  document: 3
  ci: 3
```

注意 Review 默认是 `0` ，也就是 review finding 默认不自动修。这是比较保守的设计，因为 Review 很容易涉及产品语义和作者意图。

但用户可以通过 TUI 或 `axi respond --action fix` 明确要求修某些 finding。

这里最重要的是：Agent 不是拥有最终决策权的人。Agent 可以提出 finding、做安全修复、重跑验证；但涉及意图、业务、产品判断时，应该停下来让人决定。

## 九、Test：不只是跑测试，还要证明用户意图

Test 是第四步。

如果配置了测试命令，no-mistakes 会先跑配置命令：

```yaml
commands:
  test: "go test -race ./..."
```

或者其他项目可以是：

```yaml
commands:
  test: "npm test"
```

命令失败时，会生成 test finding，通常是 `auto-fix` ，然后进入修复循环。

但 Test 阶段比普通 CI 更进一步：如果有用户 intent，即使配置测试命令已经通过，也可能继续让 Agent 收集 evidence。

这点非常关键。

因为“测试通过”不等于“功能真的按用户想要的方式工作”。尤其是 UI、CLI、API、文档生成、数据持久化这类需求，需要能展示结果的证据。

Test prompt 会要求 Agent：

- 理解用户 intent。
- 判断什么证据能证明 intent 已满足。
- 优先提供产品级证据，例如截图、GIF、视频、渲染 UI、CLI 输出、API response、数据库状态。
- UI 变化尽量提供视觉证据。
- 如果没有现成测试，就写或改测试。
- 如果自动化无法证明，就做手工验证并记录步骤。
- 如果证据不足，要报告 warning，并让用户决定。

Test 输出里除了 findings，还会包含：

- `tested`
- `testing_summary`
- `artifacts`

这让 PR 里的 Testing 部分不只是“ran npm test”，而是更接近“我验证了什么，以及证据在哪里”。

## 十、Document：让文档和代码保持同步

Document 是第五步。

它会先看当前 branch 相对 base 的 diff。如果没有需要文档同步的变化，直接跳过。

如果有变化，它会让 Agent：

- 读 diff 和改动文件。
- 判断变更类型：新功能、API 变化、配置变化、行为变化、删除功能等。
- 搜索项目里的 README、docs、doc comments、配置示例。
- 找出所有文档缺口。
- 直接修改文档或 doc comment。
- 只报告无法解决或需要人判断的文档问题。

Document 阶段有一个边界：

```
只能改文档或注释，不能改可执行行为或测试。
```

如果 Agent 返回结构化结果失败，no-mistakes 不会盲目信任它，而是会要求人工确认文档状态。这一点很重要，因为文档同步常常涉及“描述是否准确”，不能只看文件有没有改。

## 十一、Lint：有配置就跑命令，没配置就让 Agent 探测

Lint 是第六步。

如果项目配置了 lint 命令：

```yaml
commands:
  lint: "npm run lint"
```

那 no-mistakes 会直接执行这个命令。

失败时：

- 生成 lint finding。
- 标记为可自动修。
- 进入 fix mode。
- Agent 修复后重跑 lint。

如果没有配置 lint 命令，no-mistakes 会让 Agent 自己探测项目里的 lint、format、静态分析工具，然后运行、修复、复查。

这个设计适合通用工具，但也会显得重。

我们后来讨论轻量 `review-push Skill` 时，就明确不想让 `test.sh` 和 `lint.sh` 再做复杂自动探测。因为那样就又变成一个小型 no-mistakes 了。

对项目内 Skill 来说，更好的方式是：

```sh
# test.sh
cd front && npm run build
cd back && uv run python -m compileall app seed.py
```

```sh
# lint.sh
cd front && npm run lint
git diff --check
```

也就是说：

```
no-mistakes = 通用 gate 程序，可以复杂
项目内 review-push Skill = 固定流程，脚本越薄越好
```

## 十二、Push：这一步才真正推到 upstream

Push 是第七步。

在 no-mistakes 里，前面所有步骤都通过之后，才会真正 push 到 upstream。

Push 阶段会做几件事：

1. 如果配置了 format 命令，先运行 format。
2. 如果 Test evidence 配置为存进 repo，则把 evidence 加入提交。
3. 检查 validation worktree 是否还有未提交改动。
4. 如果有 Agent 修复或文档更新等改动，自动提交：

```
no-mistakes: apply agent fixes
```

1. 查询 upstream 当前分支 SHA。
2. 使用 `--force-with-lease` 安全推送。
3. 更新 run 的 HeadSHA。

这里的 push 不是 push 到本地 gate，而是 push 到真实 upstream。

这也是 no-mistakes 最核心的保护：只有前面验证都通过，代码才会离开本地 gate，进入真正远程仓库。

为什么用 `--force-with-lease` ？

因为 rebase 或 Agent 修复可能改变提交历史。普通 force push 太危险，可能覆盖别人刚推上去的提交。 `--force-with-lease` 会带着“我预期远程现在应该是哪个 SHA”的条件，只有远程没有被别人更新时才允许覆盖。

## 十三、PR：创建或更新，不会自动合并

PR 是第八步。

这个阶段会尝试识别 upstream provider，例如 GitHub、GitLab、Bitbucket。如果没有对应 provider、CLI 不可用、未认证，或者当前分支就是默认分支，则 PR step 会跳过。

如果可以创建 PR，它会：

1. 确定当前 feature branch。
2. 计算 branch 相对 base 的完整变更。
3. 读取 commit log 和 diff stat。
4. 汇总前面 pipeline 的结果。
5. 让 Agent 生成 PR title 和 body。
6. 程序再追加确定性的 sections：
	- Intent
		- Risk Assessment
		- Testing
		- Pipeline
7. 如果已有 PR，就更新 PR。
8. 如果没有 PR，就创建 PR。

PR 阶段不会自动 merge。

这一点我们专门讨论过：GitHub 远程不会因为你创建了 PR 就自动合并。除非仓库配置了 auto-merge，或者有人、机器人、规则引擎在 checks passed 后执行 merge，否则 PR 会一直保持 open。

所以：

```
PR created != PR merged
checks passed != PR merged
```

在生产环境里，通常都应该通过 PR 合并主分支。这样有审查、有 CI、有审批记录、有回滚线索。

个人项目里直接 merge 到主分支也不是绝对错误，但它少了审查边界和历史记录。如果项目开始多人协作，建议尽快切到 PR 模式。

Fork PR 和同仓库分支 PR 的区别是：

- 同仓库 PR：你在同一个 repo 里开 feature branch，然后向 main 提 PR。
- Fork PR：你先 fork 一份 repo，在 fork 里开 branch，最后向原 repo 提 PR。

开源项目常用 fork PR，因为外部贡献者通常不能直接 push 原仓库分支。公司内部项目更常见的是同仓库 feature branch PR。

## 十四、CI：监控 PR 状态，但不替人点 merge

CI 是第九步。

它会在 PR 创建后持续监控：

- PR 是否 merged。
- PR 是否 closed。
- mergeable state 是否有冲突。
- CI checks 是否 pending、failed、passed。

如果 PR 已经 merged，CI step 完成。

如果 PR closed，也视为完成。

如果 checks failed，no-mistakes 可以尝试自动修复：

1. 拉取失败 check 名称。
2. 如果 provider 支持，抓取失败日志。
3. 让 Agent 诊断失败。
4. Agent 修代码。
5. 提交：

```
no-mistakes: apply CI fixes
```

1. push 回 upstream。
2. 等 CI 重新跑。

如果 PR 有 merge conflict，CI fix prompt 会要求 Agent rebase 到 base branch 并解决冲突。

但如果 checks 已经 passed，而 PR 没有人 merge，会发生什么？

在 Agent 驱动的 `axi run` 模式下，它会返回一个 `checks-passed` outcome，意思是：

```
代码验证通过，远程 checks 已绿，但 PR 还没有被人或自动化合并。
```

这不是 bug，而是一个边界设计。

no-mistakes 不能默认替你点 merge，因为 merge 是仓库治理动作，可能涉及：

- reviewer approval
- branch protection
- release timing
- squash/merge/rebase merge 策略
- 是否等待产品验收
- 是否需要手工改 PR 描述

所以如果没有用户或其他自动化去 merge，流程不会凭空把 PR 合掉。

这也是为什么我们后来认为：对你现有项目来说，到 Push 为止就已经很有用；PR 和 CI 可以先不跑。

## 十五、为什么会出现那些报错

我们使用过程中看到过几个典型错误。

### 1\. default branch 被拒绝

错误类似：

```
refusing to validate "main": it is the default branch
```

原因： `axi run` 要求你在 feature branch 上验证。它不会默认验证 main。

正确做法：

```sh
git switch -c feature/blood-pressure-manual-entry
```

然后再运行：

```sh
no-mistakes axi run --intent "增加手工添加血压的功能" --skip pr,ci
```

### 2\. 工作区有未提交改动

错误类似：

```
uncommitted changes in the working tree
```

原因： `axi run` 验证的是已提交历史，不会自动把你的本地脏改动打包进去。

正确做法：

```sh
git add -A
git commit -m "feat: add manual blood pressure entry"
```

然后再跑 validation。

### 3\. no previous run

错误类似：

```
no previous run for branch feature/...
```

通常和 gate remote 状态、删除远程 ref、rerun 逻辑有关。意思是当前命令路径想基于已有 run 做事情，但这个 branch 没有可复用的 run 记录。

### 4\. fetch first

错误类似：

```
Updates were rejected because the remote contains work that you do not have locally
```

这个 remote 指的是本地 gate remote，不一定是 GitHub。

原因可能是之前的 pipeline 或 gate ref 上已经有一些提交，而你当前本地分支没有包含它们。

所以才会建议：

```sh
git fetch no-mistakes feature/xxx
git merge --ff-only FETCH_HEAD
```

这不是让你同步 GitHub 主分支，而是让你的本地分支和 no-mistakes gate remote 里的同名分支对齐。

这也是 gate 系统复杂的地方：它引入了一个本地中间 remote，所以你需要理解 `origin` 和 `no-mistakes` 是两个不同的 remote。

## 十六、Skill 版本到底是什么

Skill 不是 magic。

Skill 本质上是一份给 Agent 读的说明文档，也可以附带脚本、参考资料、模板和 prompt。

所以 no-mistakes 提供 Skill 版本时，它并不是把 pipeline 改成“由 Skill 自己执行”。它的 Skill 主要作用是告诉 Agent：

- 什么情况下要运行 no-mistakes。
- 应该调用什么命令。
- 遇到 gate 输出时怎么 respond。
- 遇到 `ask-user` finding 时必须问用户。
- 如何处理 `checks-passed` 。
- 什么时候不要擅自 approve。

换句话说：

```
no-mistakes 程序 = 真正的 pipeline 引擎
no-mistakes Skill = Agent 调用这个引擎的操作说明
```

这和我们后来设计的轻量 `review-push Skill` 不一样。

轻量 `review-push Skill` 是我们不想使用完整 gate 程序时，自己定义的一套 push 前流程：

```
Review -> 修复 -> Test -> Lint -> 报告 -> Push
```

它没有 daemon，没有 gate remote，没有 PR/CI monitor，也没有复杂 worktree 生命周期。

它更像：

```
我要 push 之前，请 Agent 串行完成这些固定动作。
```

## 十七、为什么我们最终做了轻量 review-push Skill

完整 no-mistakes 很强，但对某些项目来说太重。

尤其是你现在的项目需求：

- 先让 Agent 平时自由开发。
- 开发完成后本地 commit。
- 真正 push 之前，再执行一次 review、test、lint。
- 能自动修复就修。
- 需要人判断就停下来。
- 最后生成一份漂亮的 HTML 报告。
- 通过后 push 当前分支。
- 暂时不跑 PR 和 CI。

这时完整 gate 模型就不是必须的。

我们可以把 Skill 做成这样：

```
主 Agent
  -> 启动 code-reviewer 子 Agent，按 review.md 做代码审查
  -> 如果有 auto-fix finding，主 Agent 修复
  -> 重新 review，最多两轮
  -> 运行 scripts/test.sh
  -> 失败则修复并重跑，最多两轮
  -> 运行 scripts/lint.sh
  -> 失败则修复并重跑，最多两轮
  -> 生成 HTML 报告
  -> push 当前分支
```

这里最关键的设计是：Review 用子 Agent。

原因是 Review 上下文通常很重，会读 diff、源码、规范、风险点。如果这些内容全塞进主 Agent 上下文，后面修复、测试、lint、push 的上下文会被污染。

所以更干净的方式是：

```
code-reviewer 子 Agent：负责审查，输出 review.json
主 Agent：只读结构化结果，决定修复、测试、lint、push
```

这样 review 规范可以放在：

```
.qoder/skills/review-push/references/review.md
```

子 Agent 的系统提示词可以放在：

```
.qoder/agents/code-reviewer.md
```

或者：

```
.qoder/skills/review-push/prompts/review-system.md
```

最终报告由脚本生成：

```
.review-push/latest.html
```

## 十八、为什么 test.sh 和 lint.sh 应该很薄

一开始我们写的 `test.sh` 和 `lint.sh` 做了很多自动探测：

- 扫 `package.json`
- 判断 `test:ci` 、 `test` 、 `build`
- 扫 `pyproject.toml`
- 判断 pytest、compileall、ruff
- 支持 Go、Rust 等

这适合“通用程序”，但不适合“项目内 Skill”。

原因是：如果 Skill 里的脚本开始做复杂探测，它就慢慢变成另一个 no-mistakes 了。

而项目内 Skill 的优势恰恰是简单明确：

```sh
# test.sh
cd front && npm run build
cd back && uv run python -m compileall app seed.py
```

```sh
# lint.sh
cd front && npm run lint
git diff --check
```

脚本可以保留一些外壳：

- 创建运行目录。
- 写 `test.log` 。
- 写 `test.json` 。
- 写 `lint.log` 。
- 写 `lint.json` 。

因为 HTML 报告要消费这些结果。

但核心命令应该直接、明确、项目化。

总结就是：

```
脚本的外壳可以稳定
脚本的命令应该简单
项目适配不靠自动猜，靠显式写
```

## 十九、两种方案怎么选

### 适合 no-mistakes 完整 gate 的场景

如果你的项目有这些需求，适合用完整 no-mistakes：

- 多人协作。
- 需要强制所有 push 先过 gate。
- 希望自动创建 PR。
- 希望 PR body 自动包含验证结果。
- 希望监控 CI 并自动修失败。
- 希望 Agent 修复发生在隔离 worktree。
- 希望有 daemon、TUI、run history、approval flow。
- 希望 push 到真实 upstream 前一定过完整 pipeline。

### 适合轻量 review-push Skill 的场景

如果你的项目更像这样，适合轻量 Skill：

- 个人项目或小团队项目。
- 不想引入 gate remote 和 daemon。
- 已经习惯本地 commit。
- 只想 push 前跑 Review/Test/Lint。
- 暂时不需要自动 PR 和 CI。
- 想把 review 规范开放成 `review.md` 。
- 想要一个 HTML 报告作为本地验证证据。

这时流程可以简化成：

```
开发 -> commit -> review-push Skill -> Review/Test/Lint/Report -> push
```

## 二十、最终理解

完整 validation 不是某一个命令，也不是“让模型 review 一下”。

它是一套把代码从本地变成可合并变更的工程流程：

```
先理解意图
再同步主干
再审查风险
再验证功能
再同步文档
再清理静态问题
再安全 push
再生成 PR
最后监控 CI
```

`no-mistakes` 把这套流程做成了一个完整 gate 系统，适合严格的工程链路。

Skill 则更轻。它可以只是调用 no-mistakes 的说明文档，也可以是我们自己定义的一套固定 push 前检查流程。

真正重要的不是工具名字，而是边界：

- 哪些事情 Agent 可以自动做。
- 哪些事情必须让人决定。
- 哪些验证必须在 push 前完成。
- 哪些证据足以证明功能真的可用。
- 哪些流程适合程序化，哪些流程适合项目内约定。

如果只记住一句话，可以这样理解：

```
no-mistakes 是完整的 validation gate；
review-push Skill 是轻量的 push 前验证约定；
两者解决的是同一类问题，但复杂度和适用场景不同。
```

## 附：源码

通过网盘分享的文件： [AIcoding-validations.zip](http://aicoding-validations.zip/)

链接: [https://pan.baidu.com/s/1EYkeVC0or-pH2kGarVGy9Q](https://pan.baidu.com/s/1EYkeVC0or-pH2kGarVGy9Q) 提取码: 5uvx

\--来自百度网盘超级会员v5的分享

![](data:image/png;base64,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)

扫码加入星球

查看更多优质内容

https://wx.zsxq.com/mweb/views/joingroup/join\_group.html?group\_id=28882285418421