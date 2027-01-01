---
title: "AI 协作课程：审查、发布与恢复"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "在 GitHub、Confluence 和 Jira 中建立经过审查的 AI 协作流程，测试权限、核验发布结果，并处理部分交付后的恢复。"
educationalLevel: "初级到高级"
genre: ["人工智能", "团队协作", "软件工程"]
tags: ["AI 协作课程", "GitHub", "Confluence Cloud", "Jira Cloud", "来源归属", "人工批准", "上下文清单", "智能体交接", "合成实验环境", "RAG"]
course_landing: true
course_keywords: ["AI 协作", "Confluence Cloud", "Jira Cloud", "来源归属", "人工批准", "智能体交接", "合成实验环境"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "专业人士在网络安全工作空间中审阅共享项目工作的插画"
coverCaption: ""
---

**为开发者、运维人员和非编码贡献者构建两套完整的 AI 协作工作流程。** 把一项合成的留存期变更分别走完 GitHub 优先路线，以及 GitHub 配合 Confluence Cloud 与 Jira Cloud 的路线。每条路线都产出源记录、审阅证据、发布历史、恢复记录和全新会话交接。

## 你将构建什么

**虚构项目名为 `export-service-lab`。** 已批准的留存期为七天。你的提案将其改为三十天。其中不涉及生产数据或删除任务。该练习检验来源归属与协作，而不是合规要求。

| 路线 | 权威来源位置 | 最终产出 |
|---|---|---|
| **GitHub 优先** | 仓库策略、需求、实现、运行手册 | 经审阅的 PR、一致性日志、Issue、交接 |
| **混合工作环境** | GitHub 实现、Confluence 需求与运行手册、Jira 交付 | 定稿的提案与跨系统台账 |

**本课程落实 [AI 协作框架](/articles/one-source-many-tools-ai-collaboration-framework/)。** 该框架解释来源归属。这些课程提供确切流程、可直接复制的策略、完整示例、验证、反向测试、故障排查、回滚和练习。课程中的策略选择不是供应商默认值。

## 开始之前

**参与者：** 贡献者、产品负责人、运维负责人、维护者和发布者。人员分配应私下完成。拒绝测试要使用不同的人员，或使用组织批准的测试身份。不要创建误导性的额外账户来模拟独立审阅。

**内容与位置：** 一个一次性 GitHub 仓库，如需要可准备一个获批准的编码或聊天工具，以及供混合路线使用的专用 Confluence 与 Jira Cloud 沙箱。Python 3.10 或更高版本无需安装软件包即可运行本地实验环境。仅使用浏览器的贡献者请维护者代为运行检查。

**时机与目的：** 在接入具备写入能力的集成之前开始。预留约 10 到 14 小时，另加为期一周试点中的审阅时间。先完成 GitHub 优先路线，再在混合路线中重复该变更。目标是可重建且经过审阅的交付，而不是两个助手之间的一致意见。

**方案边界：** GitHub 的保护能力取决于套餐和可见性。Confluence 免费版缺少内容限制。Jira 免费版缺少可配置的权限方案。环境搭建课程会说明这些限制，并提供官方参考。不需要特定的付费聊天连接器、托管编码智能体、Rovo 功能或市场应用。

**时间安排。** 10–14 小时是为期一周的试点预算。前八课需要 9 小时 45 分钟至 11 小时 30 分钟，数据保留期结课项目另需 8–12 小时。依次学习和实践共需约 17 小时 45 分钟至 23 小时 30 分钟，另加评审时间。若时间不足，请另行安排结课项目。

**准备情况检查：** 打开一个 GitHub 仓库，识别其默认分支，说明一个 PR 会改变什么，并读懂一条小型 JSON 记录，例如 `{"retention_days": 7}`。进行本地检查时，确认 Python 与 Git 能在终端中运行。仅使用浏览器的工作，请在维护者陪同下完成基础、仓库和浏览器课程。提交 Issue 不需要运行智能体与 Actions 课程。

**首次环境搭建引导：** 按组织政策创建一个 GitHub 账户，并请维护者创建一个一次性仓库。从 [Git 安装程序](https://git-scm.com/downloads) 安装 Git，从 [Python 安装程序](https://www.python.org/downloads/) 安装 Python 3.10 或更高版本。在 macOS 或 Linux 上打开终端，在 Windows 上打开 PowerShell。在 macOS 或 Linux 上运行 `git --version` 和 `python3 --version`，在 Windows 上运行 `git --version` 和 `py -3 --version`。每条命令都应输出版本号。如果缺少某条命令，请在本地路线开始之前安装该工具。GitHub 的 [身份验证指南](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) 说明受支持的登录方式。不要把密码或令牌放进仓库。

**初学者环境检查：** 使用一次性个人电脑或课程提供的实验工作站，不要使用生产服务器。把 ZIP 保存到你拥有的文件夹中，并用文件管理器解压到一个新的空文件夹。打开解压后的文件夹，确认 `check.py`、`test_check.py` 和 `baseline/` 出现在同一处。在 macOS 或 Linux 终端中，用 `cd` 切换到该文件夹，并验证 `pwd` 和 `python3 --version`。在 Windows PowerShell 中，用 `Set-Location` 进入该文件夹，并验证 `Get-Location` 和 `py -3 --version`。如果手动输入路径容易出错，就从文件管理器复制文件夹路径。如果缺少 Python，请从链接的官方安装程序安装，然后重新打开终端。如果缺少 Git，请从链接的官方下载页安装，然后重新打开终端。如果解压后的文件比预期多嵌套了一层，请先进入包含 `check.py` 的文件夹，再运行课程命令。不要从 ZIP 预览或受保护的系统目录运行实验环境。没有安装工具权限的学习者，应在维护者陪同下走浏览器 Issue 路线，并把本地检查记为受阻。

**无害的 Git 预演：** 在文件管理器中创建一个一次性文件夹，并在其中打开终端。运行 `git init`。用文本编辑器保存一行的 `practice.txt`。运行 `git add practice.txt`，然后运行 `git commit -m "Practice commit"`。如果 Git 要求作者身份，请在这个预演仓库内运行 `git config user.name "Your approved name"` 和 `git config user.email "your-approved-email@example.com"`。把两个示例替换为你已批准的账户信息，然后重新提交。这些命令只为本仓库设置身份。`git status` 应报告工作区干净。这次本地预演不会发布任何内容。仓库课程会讲解远程路线及其验证。

## 先要了解的术语

| 术语 | 在本课程中的含义 |
|---|---|
| **权威来源** | 由所有者决定某项具体事实的具名记录，例如已批准的留存期 |
| **受保护分支** | 带有管理直接修改与合并规则的 GitHub 分支 |
| **拉取请求（PR）** | 供合并前审阅的拟议分支变更 |
| **本地检出** | 你电脑上的仓库文件 |
| **远程仓库** | 与本地检出相连的托管仓库位置 |
| **分支** | 用于隔离拟议变更的具名提交线 |
| **提交** | 带标识符的选定变更记录快照 |
| **清单** | 记录用于检查的来源版本与哈希的文件 |
| **绑定版本的审阅** | 对某一特定提案版本及其背后来源版本的批准 |
| **回读** | 再次打开已发布的记录以确认其最终取值 |
| **检索增强生成（RAG）** | 在请求时向 AI 响应提供选定的来源文本 |
| **嵌入与向量数据库** | 文本的数值表示，以及用于查找相似文本的存储。此处两者均为可选 |

**工作场所访问不可用时，请走 GitHub 优先路线。** 完成模块 1 到 4 以及 GitHub 优先结业项目，会得到一个部分完成的课程结果。完整的双路线完成标准需要混合工作环境练习。

| 路线 | 开始前需要安排的访问权限 |
|---|---|
| **GitHub 优先** | 一个一次性仓库、一位维护者、独立的贡献者与审阅者账户，以及该套餐和可见性下可用的分支保护 |
| **混合工作环境** | GitHub 优先所需的访问权限，另加 Confluence 与公司管理的 Jira Cloud 沙箱、环境搭建管理员权限、独立的贡献者与所有者账户，以及支持模块 5 和 6 中权限控制的套餐 |

**邀请学习者之前，先查阅环境搭建课程中的套餐控制说明。** 如果某项控制不可用，把它的实际测试标注为受阻，并完成 GitHub 优先路线。模拟的拒绝不能替代平台层面的拒绝。

## 课程模块

| # | 课程 | 读者产出 |
|---|---|---|
| **1** | [试点基础](/articles/ai-collaboration-pilot-foundation/) | 章程、权威登记表、策略、测试矩阵 |
| **2** | [GitHub 仓库搭建](/articles/ai-collaboration-github-repository/) | 来源地图、所有者、受保护边界 · [从目标分支确定代码所有者](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [智能体适配器与 Actions](/articles/ai-collaboration-github-agents-actions/) | 适配器、清单、可信基线检查 · [确认 CI 检查的修订版本](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [浏览器贡献](/articles/ai-collaboration-github-browser-workflow/) | Issue、经审阅的 PR、非编码者交接 |
| **5** | [Confluence 与 Jira 搭建](/articles/ai-collaboration-confluence-jira-setup/) | 权威页面与权限证据 · [定位父页面上的访问限制](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [核查 Jira 中重叠的角色授权](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [跨系统发布](/articles/ai-collaboration-confluence-jira-publication/) | 定稿提案与发布台账 · [评估页面未变化的请求超时](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [以地图为先的检索](/articles/ai-collaboration-map-first-retrieval/) | 查询流程与可选的 RAG 评估 · [将拒绝访问与检索记录匹配](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [漂移、恢复与交接](/articles/ai-collaboration-drift-recovery-handoffs/) | 恢复决定与全新验证 · [评估恢复暂停时的交接](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [留存期结业项目](/articles/ai-collaboration-retention-capstone/) | 两次运行与独立验收 · [评定证据缺失的访问拒绝](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [核实负责人审批的是哪一个修订版本](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [核验审核人是否为不同人员](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## 如何使用

1. 在连接工具之前，**批准基础部分**。
2. **完成模块 2 到 4**，覆盖编码智能体以及浏览器或聊天的 GitHub 贡献。
3. **完成模块 5 和 6**，以跨系统保持工作场所的权威来源。
4. **运行模块 7 和 8**，覆盖发现、漂移、拒绝、恢复与交接。
5. **交付结业项目**，覆盖两条路线并取得独立审阅。

**保留每项产出，供下一个模块使用。** 课程会说明由谁执行、改变了什么、何时继续、证据存放在哪里、该控制为何重要，以及如何验证。完整示例仅供参考。只有沙箱产出证据之后，预期结果才成为观察结果。

## 下载实验环境

**[合成实验环境压缩包](/downloads/ai-collaboration-lab.zip)** 包含基线记录、一个 Python 校验器、一份运行手册和十个单元测试。解压到空目录并按模块 1 操作。它不发起网络调用，也不需要凭据。

**该校验器不是审批服务。** 它检测来源字节漂移，以及需求、配置、提案和运行手册记录之间的不一致。实际权限、身份、所有者批准和对外发布需要单独进行课程测试。

## 完成标准

| 情形 | 需要展示的内容 |
|---|---|
| **已批准的变更** | 审阅与一致的发布回读 |
| **过期上下文** | 变更后的基线被拒绝 |
| **未授权写入** | 贡献者被平台控制拒绝 |
| **冲突** | 权威所有者协调来源 |
| **部分发布** | 未完成的交付保持可见 |
| **访问拒绝** | 未授权任务中不出现受保护文本 |
| **恢复** | 经审阅的完成或补偿操作 |
| **交接** | 全新会话独立读取来源 |

**完成需要实际观察到的证据。** 把缺失的控制标注为受阻。合成环境中的成功只能支持另一次有边界的试点，不构成自动的生产授权。

**证据行示例，仅作说明：** GitHub 优先的未授权写入测试。执行角色：贡献者。初始 `main` 版本：记录沙箱提交。尝试：用一次无害的合成修改直接推送。预期：服务器拒绝。观察结果：填写实际的终端响应，或标注为未运行。最终版本：再次读取 `main` 并记录其提交。证据：`github-first/03-unauthorized-write.md`。审阅者：独立的维护者。在沙箱给出该响应且版本未变之前，不要把此行标注为通过。

**核对发布后的检查结果。** 在组合路线中，假设 GitHub 来源和 Confluence 页面都显示了获批的数据保留变更，但 Jira 仍指向上一个修订版。将发布标记为部分完成，并记录各目标中的实际修订版。请负责人批准完成发布或采取补偿措施。在更新状态之前，重新检查三个目标。

## 后续步骤

**从 [试点基础](/articles/ai-collaboration-pilot-foundation/) 开始**。完成结业项目之后，在选择下一次试点之前，先审阅供应商处理、运行时测试、密钥、部署和生产访问。返回 [课程与手册（英文）](https://simeononsecurity.com/courses-and-playbooks/) 查看相关学习内容。

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  开始试点基础
{{< /centerbutton >}}
