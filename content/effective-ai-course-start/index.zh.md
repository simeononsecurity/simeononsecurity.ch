---
title: "实用 AI 工作流课程：编码、测试与交接"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "使用 ChatGPT 和编码智能体界定任务，在本地实验环境测试改动，并依据源码和命令输出核验向新会话的交接。"
educationallevel: "初级"
genre: ["人工智能", "软件工程", "生产力"]
tags: ["AI 工作流课程", "如何有效使用 AI", "ChatGPT 课程", "Claude 课程", "Codex CLI", "Claude Code", "OpenCode", "MCP 服务器", "AI 智能体", "上下文窗口管理"]
course_landing: true
course_keywords: ["AI 工作流", "ChatGPT", "Claude Code", "MCP 服务器", "上下文窗口管理"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "一条实用 AI 课程路径，把聊天项目、代码仓库、工具、审阅与最终结果串联起来"
coverCaption: ""
---

**学会一套可靠的 AI 辅助工作流程。** 先从一个无害的聊天任务入手。然后用同一个虚构工作坊项目来设置上下文、修改一个小程序、核查外部信息、委派一次审阅，并验证最终结果。

## 本课程面向谁

**如果你使用 ChatGPT 或 Claude，并希望更可靠地工作，就从这里开始。** 第 1 课和第 2 课不需要代码，也不需要终端。编码智能体是能访问项目文件和工具的 AI 助手。第 0 课在仓库课程之前准备好本地实验环境。[环境搭建课](/articles/effective-ai-course-setup/) 提供命令和重置方法。

**为全部课程和练习预留七到十小时**，结业项目另需 90 到 120 分钟。使用合成数据。一个聊天账户和一个可用的编码智能体即可支撑动手路线。你不需要为课程提到的每个产品都开通账户。

**自学路线** 使用聊天账户、本地 Python 与 Git、浏览器来源，并用多个独立聊天代替原生子智能体。它会把因缺少访问权限而未运行的 MCP 与编码智能体步骤标注为未运行。这条路线讲授方法和本地检查，不会把记录中不存在的工具操作说成动手实践。

| 路线 | 起点 | 完成记录 |
|---|---|---|
| **浏览器入门** | 第 1 课和第 2 课 | 仅有聊天产物，不算完成全部课程 |
| **自学课程** | 第 0 课，然后是第 1 到 10 课和第 12 课 | 手工实验检查、浏览器来源、模拟工作者、不可用工具标注为未运行 |
| **联网课程** | 第 0 课，然后是第 1 到 10 课和第 12 课 | 实际观察到的编码智能体修改、MCP 读取、工作者会话与本地检查 |

**第 11 课在两条完整路线上都是可选的。** 即使你从浏览器开始，也要在第 3 课之前完成第 0 课。自学记录和联网记录描述的是不同的证据，而不是不同的通过分数。

## 你将构建什么

**共用练习项目** 是一个虚构工作坊。一个聊天项目存放已批准的日程。一个可下载的 Python 实验环境报告工作坊任务数量。第 5 课增加状态筛选。结业项目从全新的实验环境出发，并增加一份供其他程序读取的 JSON 报告。Python 3.10 或更高版本支持第 5 课的参考实现。[起步实验压缩包](/downloads/effective-ai-course-lab.zip) 包含源文件、测试、两项独立需求和重置说明。

| 阶段 | 读者产出 |
|---|---|
| **聊天** | 合成日程、项目指令、修正后的提醒 |
| **仓库** | 简短的 `AGENTS.md`、可选的 `CLAUDE.md` 指引、任务包 |
| **工具** | MCP 读取记录，或标注过的浏览器来源核查 |
| **智能体** | 简短的工作者报告与整合决定 |
| **交付** | JSON 报告差异、测试、用量记录、全新会话交接 |

## 课程内容

| # | 课程 | 完成时你拥有 |
|---|---|---|
| **0** | [搭建课程实验环境](/articles/effective-ai-course-setup/) | 安全的练习文件夹与通过的基线 |
| **1** | [以可靠的工作流使用 AI](/articles/effective-ai-workflow-foundations/) | 修正后的邮件与审阅记录 |
| **2** | [ChatGPT 和 Claude 项目：验证上下文与共享权限](/articles/effective-ai-chat-projects/) | 项目资料、新聊天测试和共享权限检查 |
| **3** | [用 AGENTS.md 编写仓库上下文](/articles/effective-ai-agents-md-context/) | 项目地图与来源边界 |
| **4** | [编写任务包](/articles/effective-ai-task-packets/) | 有边界的代码任务请求 |
| **5** | [运行第一个编码智能体任务](/articles/effective-ai-coding-agent-first-task/) | 限定范围的修改、差异与测试结果 |
| **6** | [控制上下文窗口](/articles/effective-ai-context-window-management/) | 在新会话中测试过的精简交接 |
| **7** | [连接并测试 MCP](/articles/effective-ai-mcp-server-setup/) | 工具读取与移除记录 |
| **8** | [验证 AI 输出](/articles/effective-ai-output-verification/) | 来源、差异、测试、隐私与成本记录 |
| **9** | [委派给智能体](/articles/effective-ai-agent-delegation/) | 一份独立工作者报告与一份整合说明 |
| **10** | [运行有边界的目标循环](/articles/effective-ai-bounded-agent-loops/) | 重试约定与失败交接 · [核对哪个命令成功退出](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [评估专用智能体](/articles/effective-ai-specialized-agent-evaluation/) | 可选的访问评估表与试点决定 |
| **12** | [完成结业项目](/articles/effective-ai-capstone/) | 已验证的 JSON 报告与全新交接 · [测试初始数据中没有的状态](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [验证 JSON 计数类型](/articles/effective-ai-capstone/#verify-json-count-types) |

**第一遍请按顺序学习。** 可选的专用智能体课帮助你评估 OpenClaw 和 Hermes Agent 这类常驻工具。完成结业项目并不要求这一课。

## 涵盖的工具

**ChatGPT 与 Claude** 出现在项目和来源课程中。**ChatGPT 桌面应用中的 Codex、Codex CLI、Claude Code CLI 与 OpenCode** 出现在第一个编码任务里。后续课程涵盖 `AGENTS.md`、`CLAUDE.md`、MCP 服务器、工作者智能体、上下文窗口、目标循环和专用智能体平台。

| 使用界面 | 运行练习任务的位置 | 在本课程中的最佳用途 |
|---|---|---|
| **ChatGPT 或 Claude 聊天项目** | 结合已上传的项目来源进行聊天 | 工作坊草稿与来源核查 |
| **Codex 桌面版或 CLI** | 在选定的本地或托管工作区执行智能体任务 | 仓库修改、差异与测试 |
| **Claude Code CLI** | 从实验文件夹打开的智能体会话 | 仓库修改与工作者审阅 |
| **OpenCode 终端界面** | 使用自选供应商和本地项目的智能体会话 | 可自选供应商的仓库修改 |
| **OpenClaw 或 Hermes Agent** | 独立的常驻智能体运行时，取决于其配置的主机 | 可选的触发器、记忆与访问评估 |

**为实验环境选择一种编码界面。** 共享文件之前，先检查它的活动工作区、供应商、权限设置以及本地或远程执行方式。[第一个编码任务](/articles/effective-ai-coding-agent-first-task/) 给出启动路径。[专用智能体课](/articles/effective-ai-specialized-agent-evaluation/) 讨论常驻运行时。

**详细的产品选择已有独立指南。** 如果你需要更完整的产品对比，请使用本站的 [CLI 编码智能体对比](/articles/cli-coding-agents-comparison/) 和 [GUI 编码智能体对比](/articles/gui-coding-agents-comparison/)。本课程让主路径专注于一个小项目。

## 完成标准

**完成每课产出并加以核查。** 结业项目要求七个检查点：项目简报、仓库地图、外部来源、工作者审阅、限定范围的修改、独立测试和全新交接。把实际观察到的结果与预期示例分开记录。使用替代路线时，把相应步骤标注为未运行。

**一份完整的联网结果** 包含仅限于允许文件的代码差异、通过的测试、默认计数为 4、含两项未完成和两项已完成任务的有效 JSON、针对无效格式的报错，以及一个写明来源和结果的全新会话。仅有配置好的工具或智能体消息不能通过检查点。

将工作交给新会话时，先让新会话说出实验文件名和具体要求，再打开修改内容。把回答与记录的要求进行比对，然后用保存的命令输出核对结课项目的三项结果。如果某项功能不可用，请出示替代证据，并指出联网路径中哪个检查点仍需验证。

**修改后重新核验交接。** 交接记录显示 JSON 检查已通过，但命令日志早于最终编辑。先保留该检查项为待核验。对最终修订版运行相同检查，记录命令和退出码，再更新交接记录，让下一次会话知道哪个修订版通过了检查。

## 本课程之后继续

**本课程讲授在一个小仓库中的初级操作。** [AI 协作实施课程](/ai-collaboration-course-start/) 涵盖跨 GitHub、Confluence 和 Jira 的团队权限与发布。它的留存期实验、权限与恢复工作在你掌握这里的工作流程之后开始。[AI 协作框架](/articles/one-source-many-tools-ai-collaboration-framework/) 解释更广泛的来源归属。

**从 [课程环境搭建](/articles/effective-ai-course-setup/) 开始**。返回 [课程与手册（英文）](https://simeononsecurity.com/courses-and-playbooks/) 查看其他学习路径。

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  开始课程环境搭建
{{< /centerbutton >}}
