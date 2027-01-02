---
title: "第 1 课：面向安全与自动化的 Hermes Agent：配置文件、技能和机器人详解"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "了解 Hermes Agent 及其各部分：配置文件、技能、记忆、机器人、网关和看板，并了解持久化模式何时优于按项目的 CLI 编码代理。"
genre: ["人工智能", "自动化", "自托管", "AI 安全"]
tags: ["hermes agent", "hermes 配置文件", "hermes 机器人", "机器人模式", "AI 代理编排", "多代理", "看板调度器", "代理技能", "渐进式披露", "持久记忆", "本地 AI 代理", "OpenAI 兼容端点", "ollama", "vllm", "llama.cpp", "tailscale", "私有边缘", "AI 代理", "cli 编码代理", "安全自动化", "代理配置文件", "代理网关", "定时代理", "cron 代理", "委派任务", "子代理", "自托管 AI", "agentskills.io", "模型上下文协议", "家庭实验室 AI"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "多组带标签的代理配置文件连接到共享协调板和本地模型端点的示意图，背景深色"
coverCaption: ""
archive-tags: ["bot mode"]
---
[返回 Hermes Agent 与本地 AI 课程 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent 是持久化代理平台，而不是单一聊天窗口。** 它给每个助手独立的 home 目录，各自拥有配置、记忆、技能、凭据和定时工作。一次安装可同时运行多个命名代理，并通过共享看板协调它们。

**按项目的 CLI 编码代理只在一个仓库、一个会话内工作。** Hermes 跨会话、跨项目保留状态，在聊天平台投递消息，并自行运行定时任务。本页定义各部分，梳理术语，并说明持久化模式何时值得额外配置。本文的说法来自 **2026 年 10 月 21 日** 查阅的 Hermes 文档。

<!--more-->

## 要点

- **配置文件是独立的代理 home**，拥有自己的配置、密钥、记忆、技能、cron 任务和数据库。
- **技能按需加载**，因此过程性知识只在工作需要时进入提示。
- **记忆保持精简且始终存在**，会话搜索负责无限召回。
- **网关托管一个调度器**，把看板卡片路由到每张卡片指定的配置文件。
- **当工作跨越会话、项目、计划或多个协调代理时**，选择 Hermes 而非按项目的 CLI 代理。

## 开始之前

**前提条件：** 已安装可用的 Hermes，并熟悉命令行。你需要一个模型提供方，本地或托管均可，通过 OpenAI 兼容端点访问。不要求看板或多代理经验。

**预计时间：** 阅读约 15 分钟，搭建第二个配置文件和第一张看板卡片约 1 小时。**难度：** 初级到中级。

**范围：** 这是系列 **Hermes Agent 与本地 AI：代理化工作流** 的第一页。它涵盖代理层。后续页面涵盖私有边缘、代理和后端。

## 什么是 Hermes Agent？

**Hermes Agent** 是产品。**代理**是正在运行的、回应你的助手。**配置文件**是代理读写的持久化 home。区分这三个术语，可以消除多代理设置中的大部分困惑。

配置文件是 **`~/.hermes/profiles/<name>/`** 下的独立 Hermes 主目录。每个都拥有自己的 **`config.yaml`**、**`.env`**、**`SOUL.md`**、记忆、会话、技能、cron 任务和状态数据库。只有当目录带有身份文件（如 `config.yaml`、`.env`、`SOUL.md`、`profile.yaml`、`auth.json` 或 `state.db`）时，Hermes 才将其视为配置文件。仅因日志留下的空文件夹会被忽略。

配置文件相关的词语有精确含义。把下表当作本页余下部分的词汇表。

| 术语 | 含义 |
|---|---|
| **profile** | 持久化的 Hermes 主目录，拥有自己的配置、密钥、记忆、会话、技能、cron 和状态 |
| **agent** | 使用某个配置文件的运行中助手。产品名称是 Hermes Agent |
| **Bot** | 在 Bot Mode 名册中出现的配置文件，带头像和固定聊天 |
| **消息机器人** | 通过机器人令牌接入网关的 Telegram、Discord 或 Slack 账号 |
| **subagent** | 由 `delegate_task` 创建的子任务，拥有全新对话，用于推理子任务 |

*每个 Bot 都是配置文件。并非每个配置文件都是 Bot。* [官方配置文件文档](https://hermes-agent.nousresearch.com/docs/user-guide/profiles)直接给出这些定义。

## 配置文件：每个代理使用独立的配置目录 {#配置文件每个代理一个-home}

**创建配置文件后，它会成为独立的命令别名。** 名为 `coder` 的配置文件会立即提供 `coder chat`、`coder setup` 和 `coder gateway start`。别名让不同代理不会进入彼此的状态。

以下命令用于创建第二个配置文件。它们未经测试，是取自文档快速入门的示例。

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**每个代理使用独立的配置目录。** 让两个代理进程指向同一配置文件，两者都会自动写入记忆，并且每个代理在会话开始时会把另一个的写入加载进系统提示。两个进程写入同一配置目录时，各自的记录会混在一起，难以追溯来源。解决办法是每个代理一个配置文件，代理需要共享时使用外部记忆提供方。

**安全或自动化读者为何关心：** 独立配置文件带来独立凭据和独立审计轨迹。拥有只读密钥的研究代理和拥有写密钥的部署代理从不共用 `.env`，因此一个出错不会波及另一个。

## 技能：按需知识

**技能是按需加载的知识文档，采用渐进式披露。** 代理先列出技能，任务匹配时打开一个，只在需要细节时读取链接文件。完整内容只在最后一步进入提示，从而保持较低的令牌消耗。

加载模式有三个层级：

- **`skills_list()`** 返回名称和单行触发条件的目录，约 3,000 个令牌。
- **`skill_view(name)`** 在工作需要时加载某个技能的完整 `SKILL.md` 正文。
- **`skill_view(name, path)`** 打开技能内链接的参考、模板或脚本。

技能位于 **`~/.hermes/skills/`**，这是事实来源。内置技能在安装和每次 `hermes update` 时播种。从 Hub 安装和代理创建的技能落在同一位置，配置文件可用 `.no-bundled-skills` 标记选择不加载内置技能。格式遵循 [agentskills.io 开放标准](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills)，因此为一个宿主编写的技能可在另一个宿主读取。

> **要点：** 技能扩展知识而不膨胀每个提示。代理只在执行流程时支付该流程的令牌成本。

## 记忆与技能的区别

**记忆是小型、始终存在的事实存储。技能是按需流程。** 混淆两者是常见错误，因此下面的划分很重要。记忆每轮都随系统提示传入，所以保持极小。技能只在相关时加载，因此能承载长篇材料。

| 存储 | 保存什么 | 大小与加载 |
|---|---|---|
| **`MEMORY.md`** | 环境事实、约定、经验教训 | 2,200 字符（约 800 令牌），始终在提示中 |
| **`USER.md`** | 用户身份和偏好 | 1,375 字符（约 500 令牌），始终在提示中 |
| **skills** | 过程性知识 | 按需加载，打开前无提示成本 |
| **会话搜索** | “我们讨论过 X 吗”式召回 | 无限，对过去会话进行全文搜索 |

两个记忆文件都位于 **`~/.hermes/memories/`**，并在会话开始时作为冻结快照注入。**记忆不会自动压缩。** 写入超过字符限制会返回错误，而不是静默丢弃条目，因此代理会在同一轮中合并或删除条目后重试。会话搜索由状态数据库的全文搜索支持，是用于无限召回的独立工具。[持久记忆文档](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)描述了这两种行为。

## 机器人与消息机器人

**Bot 就是配置文件，没有需要学习的新原语。** Bot Mode 是配置文件的桌面界面，因此 Bot 拥有自己的角色、模型、记忆、技能和头像，全部存储在 `~/.hermes/profiles/<name>/` 下。CLI 通过 `hermes -p <bot> chat` 到达同一代理，Bot 的例程会出现在 `hermes cron list` 中。

“bot”一词有两种含义，要区分开：

- **Bot** 是 Bot Mode 名册中显示的配置文件。你构建一次专家，它便一直可用。
- **消息机器人**是平台账号，例如 Telegram 或 Discord 账号，通过网关连接，并由其机器人令牌标识。

**子代理**两者都不是。它是由 `delegate_task` 创建的子任务，拥有全新对话，为推理子任务而生，子任务结束即消失。[Bot Mode 文档](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode)确认 Bot 与其背后的配置文件等价。

## 网关与调度器

**网关是长期运行的宿主进程。** 它投递平台消息，运行 cron 和例程，并默认托管看板**调度器**。只有一个网关拥有调度器，因此网关不会争抢生成同一工作。其他按配置文件的网关关闭调度器，消息投递仍归配置文件所有。

调度器是一个循环，默认每 60 秒一次，职责固定：

- **提升**就绪任务，并回收过期或崩溃的认领。
- **原子认领**任务，避免两个工作者抢到同一张卡片。
- **生成**卡片指定的配置文件，作为独立操作系统进程。

**未知负责人等于静默丢弃。** 负责人不是真实配置文件名时，卡片永远不会被调度，只会无错误地等待。创建卡片前，务必把负责人锚定到 `hermes profile list` 中的配置文件。这个单一故障模式造成的卡住看板比任何其他原因都多。

## 看板：协调工作

**看板把多个配置文件变成工作流水线。** 每个工作单元是一张**卡片**，带有负责人、状态、父卡、子卡、评论和交接。调度器把卡片负责人匹配到配置文件，并在卡片固定的工作区运行匹配的配置文件，同时在环境中设置任务身份，并向系统提示加入指导块。

依赖关系控制流动。子卡在积压中等待，直到每个父卡达到 **done**，然后提升为 **ready**。原始分解任务作为父卡保持存活，使编排器在子任务完成后醒来判断结果。

文档中的生命周期让认领经过固定状态：

| 阶段 | 含义 |
|---|---|
| **ready** | 已提升，等待空闲工作者 |
| **running** | 已认领，工作者进程活跃 |
| **review** | 已交接，完成前进行二次检查 |
| **blocked** | 等待人工输入或外部依赖 |
| **done / archived** | 终态，结果已记录 |

工作者通过专用 **`kanban_*` 工具集**驱动看板，而不是通过 shell 调用 `hermes kanban`。工作者的完成摘要是自我报告，不是已验证事实。对于有副作用的事情，例如写入文件或上传，编排器或审查通道会在工作最终确定前独立复查输出。[看板参考](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban)记录了看板、生命周期和工具集。

## Hermes Agent 何时优于按项目的 CLI 代理 {#hermes-何时优于按项目的-cli-代理}

**按项目的 CLI 编码代理限定在一个仓库、一个会话。** 它是检出目录内专注编辑的正确工具。Hermes 增加持久化、调度、消息和多代理协调，代价是更多配置。按工作形态选择，而不按品牌。

| 工作负载 | 更适合 | 原因 |
|---|---|---|
| **单一仓库中的一次性编辑** | 按项目的 CLI 代理 | 会话范围，无常驻基础设施 |
| **跨会话恢复的工作** | Hermes 配置文件 | 记忆和技能持久保存在配置文件 home 中 |
| **多个代理处理共享任务** | Hermes 看板 | 持久卡片、父卡和单一所有者调度 |
| **计划或重复任务** | Hermes 的 `cron` 任务和例程 | 任务在网关下无人值守运行 |
| **聊天平台投递** | Hermes 消息机器人 | 网关路由 Telegram、Discord 或 Slack |
| **按角色分离凭据** | Hermes 配置文件 | 每个 home 有自己的 `.env` 和审计轨迹 |

*想从模型优先的角度了解模型调用周围的软件，请参阅[下一步](#下一步)中的代理 harness 配套指南。* 简短规则：当状态、计划、隔离或协调超出单个会话时选择 Hermes。有界且仓库内的任务保留按项目的 CLI 代理。

## 本地模型的位置

**配置文件从 `config.yaml` 解析模型，因此端点是配置而非代码。** Hermes 通过 `provider: "custom"` 与任何 OpenAI 兼容端点通信，别名 `ollama`、`vllm` 和 `llamacpp` 映射到同一自定义路径，并带 `base_url`。一个基础 URL 服务端点列出的每个模型。

本系列堆叠四层。代理位于顶部，下面每一层对上一层隐藏一个关注点：

- **代理**是本页描述的 Hermes 配置文件与 Bot。
- **私有边缘**是 **Tailscale Aperture**，一个基于 tailnet 身份的网关，没有公共端口，只有你 tailnet 上的设备能访问。
- **代理服务**是一个与后端无关、OpenAI 兼容的端点，位于多个模型服务器之前。
- **后端**是服务进程，例如 Ollama、vLLM、llama.cpp 或 Strata，各一个端点。

像 LiteLLM 这样的公共边缘不在本系列范围内，本系列改用仅限 tailnet 的私有路径。以下配置文件片段把代理指向私有边缘。它未经测试，是示例，尖括号中的每个值都是占位符。

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**当端点少报值时，固定真实值。** OpenAI 兼容边缘有时公布错误的上下文窗口，或期望 `/v1/chat/completions`，而配置文件默认使用消息 API。设置 `model_overrides.<provider>.<model>.context_window` 和 `model.api_mode: chat_completions` 可消除猜测。看板卡片传入 `model=` 或 `provider=` 会为该卡片覆盖配置文件。

## 示例：把工作分发给两个配置文件

**模式是一张父卡和一张受控子卡。** 研究配置文件收集资料，然后写作配置文件根据完成的研究起草。子卡留在积压中，直到父卡达到 done。

这些命令未经测试，是示例。替换每个占位符，绝不要把真实主机、密钥或用户路径粘贴到卡片中。

```bash
hermes kanban create "Research: retrieval corpus sources" \
  --assignee researcher

hermes kanban create "Draft: corpus ingestion guide" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

在编排器代理内部，同一流程以工具调用而非 CLI 命令运行。代理为父卡调用 `kanban_create`，捕获返回的 id，然后为子卡调用 `kanban_create`，在 `parents` 中放入捕获的 id。写入者通过自己的 `kanban_show` 读取研究，它返回父卡交接作为事实依据。

用以下命令启动运行看板的宿主机。它们未经测试，是示例。

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **预期结果：** 写入者卡片留在积压中，研究卡片达到 done 的那一刻提升为 ready，调度器在卡片工作区生成写入者配置文件。

### 检查第一次交接

上面的调研卡和写作卡构成一条 **顺序流程**。开始时，只有一张卡可以着手处理。要在纸上演示任务的并行分派，可以在来源核查旁画一张独立的调研卡，用于核查许可条款。让写作者等待两张卡都有结果。即使来源核查先完成，写作者仍然缺少许可细节。

起草前，把每次交接与来源中的具体段落对应起来。如果卡片标记为完成，但相关文档无法访问，对应的说法就仍未得到核实。

## 故障排查

常见故障模式，表述方式便于你在浪费一小时前识别。

- **未知负责人，卡片卡住。** 负责人不是真实配置文件的卡片永远不会调度，也不报错。创建卡片前用 `hermes profile list` 核对名称。
- **状态行落后于现实。** 工作者完成最后一轮时网关仍报告空闲，调度器要短暂延迟后才回收已完成的工作者。要确认运行结束，读取任务的终态事件，而非状态行。
- **自我报告的完成不是验证。** `kanban_complete` 摘要是声明。对于外部副作用，要求提供路径、URL 或 id，并在称工作完成前检查。
- **受保护文件上的批准提示。** 写入 `.env` 或提供方配置会触发命令批准提示，无头工作者会卡住。除非任务需要，不要让工作者接触受保护文件，绝不要让工作者输入密钥。
- **两个代理，一个 home。** 进程间共享配置文件会把自动写入的记忆叠加成无人编写的状态。给每个代理自己的配置文件。
- **端点少报上下文或 API 模式错误。** OpenAI 兼容边缘公布错误窗口或期望不同路由，导致静默回退或 404。显式固定 `context_window` 和 `api_mode`。
- **记忆写入被拒绝。** 超过限制的记忆写入返回错误，而不是丢弃条目。在同一轮中合并或删除条目后重试。

## 下一步

你现在了解了 Hermes Agent 的各个部分，以及持久化模式何时值得配置。继续阅读本系列其余内容和下面的相关指南。

- 在 [Hermes 机器人与配置文件：分发工作流 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/)中构建名册并分发工作。
- 在 [OpenAI 兼容 AI 代理服务 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/)中把一个端点放在多个模型服务器之前。
- 在 [Tailscale Aperture 作为本地 AI 网关 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/)中添加仅限 tailnet 的私有边缘。
- 在 [Hermes Agent 与本地 AI：代理化工作流 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)中阅读完整架构。
- 在[最佳 AI 代理 harness](/articles/best-ai-agent-harnesses/)中比较模型调用周围的软件。
- 在[为编码代理编写 AGENTS.md 和 CLAUDE.md](/articles/effective-ai-agents-md-context/)中编写代理读取的仓库规则。
- 从[实用 AI 工作流课程](/effective-ai-course-start/)的基础开始。

继续学习[第 2 课：选择后端](/hermes-local-ai-broker-course/02-choose-a-backend/)。
