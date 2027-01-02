---
title: "第 2 课：Ollama、vLLM、llama.cpp 和 Strata：2026 年如何选择本地推理后端"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "比较作为 OpenAI 兼容代理服务后端的 Ollama、vLLM、llama.cpp 和 Strata。涵盖模型加载生命周期、健康检查、多 GPU，以及 2026 年的决策表。"
genre: ["本地 AI", "自托管 AI", "开发者工具", "AI 基础设施"]
tags: ["Ollama 与 vLLM 对比", "llama.cpp 与 Ollama 对比", "vLLM 与 llama.cpp 对比", "strata 推理引擎", "本地推理后端", "openai 兼容后端", "ai 代理后端", "自托管 llm", "本地 llm 运行时", "模型加载生命周期", "keep_alive ollama", "张量并行 vllm", "张量分割 llama.cpp", "n-gpu-layers", "gguf 量化", "awq gptq fp8", "kv 缓存量化", "llama-server 健康检查", "非加载健康检查", "api ps ollama", "后端无关代理", "粘性路由", "空闲超时卸载", "多 gpu 推理", "专家混合卸载", "qwen3.8", "16gb 显存", "本地编码代理", "hermes agent", "代理化智能工作流"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "比较四个本地推理后端接入同一个 OpenAI 兼容代理服务的示意图，背景深色。"
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "vllm vs llama.cpp"]
---
[返回 Hermes Agent 与本地 AI 课程 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**后端是加载模型权重并生成令牌的运行时。** 在代理化设置中，你的代理从不直接与它通信。代理访问 OpenAI 兼容的代理服务，代理服务把每个请求转发到 GPU 主机上的多个后端之一。本页比较 2026 年值得在该位置运行的四个后端：**Ollama**、**vLLM**、**llama.cpp** 和 **Strata**。

**这里回答的问题很具体。** 不是抽象的“哪个运行时最好”，而是“在给定 GPU 和工作负载下，哪个运行时适合放在我的代理服务后面”。评估日期为 2026 年 10 月 21 日，依据是 2026 年 10 月 20 日核实的运行时文档。硬件选型在单独指南中，链接见下文。本文只讨论后端层。

## 要点

- **Ollama 是代理服务唯一不会生成的后端。** 它按请求延迟加载，并在 `keep_alive` 到期时卸载，也是唯一提供真正非加载驻留视图的后端。
- **vLLM 提供最广的 OpenAI 接口面和最高的并发吞吐**，代价是进程启动加载缓慢和需要设置张量并行。
- **llama.cpp 在受限硬件上提供最大的 GGUF 灵活性**，支持逐层 GPU 卸载、分数分割和 KV 缓存量化。
- **Strata 面向远大于 GPU 的专家混合模型**，把热专家保留在显卡上，其余放在系统内存中。
- **对于 vLLM、llama.cpp 和 Strata，进程生命周期通常由代理服务而非后端管理**，因此空闲释放意味着代理服务停止进程。

**前提条件：** 一台 GPU 主机、在其前方运行可用的 OpenAI 兼容代理服务，以及运行过一个本地模型的经验。如果尚未为目标模型估算显存，请先阅读硬件指南。

**时间与难度：** 中级。阅读并选择后端约需十五分钟。安装和调优所选运行时需要更久，取决于模型大小。

## 后端所处的位置

本文属于系列 **Hermes Agent 与本地 AI：代理化智能工作流**。分层沿一个方向展开：

- **代理**发送 OpenAI 风格聊天请求。
- **私有 Tailscale 边缘**在 tailnet 内承载这些请求。公共边缘模式不在本文范围。
- **OpenAI 兼容代理服务**进行认证、按模型名路由，并管理后端进程。
- **后端**加载权重并生成令牌。本文讨论后端。

代理服务暴露一个端点和一套模型命名空间。在其背后，每个后端在被要求加载、卸载、报告健康、跨 GPU 分割以及服务 OpenAI 接口时表现不同。这些差异决定你把哪个运行时固定到哪个模型。

______

## 四个后端概览

**按模型格式和生命周期需求选择后端，而不是品牌忠诚。** 在代理服务路径上，每个后端都兼容 OpenAI，因此无论底层运行哪个，代理看到的 API 相同。

| 后端 | 在代理服务后的角色 |
|---|---|
| **Ollama** | 代理服务无需管理进程，原生延迟加载和空闲卸载，GGUF 模型存储 |
| **vLLM** | 单模型上最大的并发吞吐和最广的 OpenAI 接口面 |
| **llama.cpp** | 在受限或混合硬件上的 GGUF 灵活性，细粒度 GPU 卸载 |
| **Strata** | 远大于 GPU 的专家混合模型，支持系统内存卸载 |

*对于多数单用户、单块消费级 GPU 的代理设置，起点是 Ollama 或 llama.cpp。并发重要时选 vLLM，模型远大于显卡时选 Strata。*

## 代理服务如何驱动各后端

**加载生命周期是第一个真正的差异。** Ollama 管理自己的模型驻留。其他三个在进程启动时加载一个模型，因此代理服务在首个请求时启动它们，空闲时关闭。

| 后端 | 模型加载与生命周期 |
|---|---|
| **Ollama** | 首个请求时原生延迟加载。代理服务从不生成它。卸载由 `keep_alive` 执行 |
| **vLLM** | 进程启动时加载一个模型。代理服务在首个请求时启动进程，空闲时停止 |
| **llama.cpp** | 进程启动时加载一个 GGUF。代理服务启动和停止 `llama-server` 进程 |
| **Strata** | 进程启动时加载。代理服务管理启动和停止。原生空闲行为未记录 |

Ollama 的延迟加载遵循 [Ollama 的 API 参考](https://github.com/ollama/ollama/blob/main/docs/api.md)，其中 `keep_alive` 默认 `5m`，值为 `0` 会立即卸载模型。代理服务原生驱动这一行为，而不是杀死进程。对于 vLLM、llama.cpp 和 Strata，“空闲卸载”意味着代理服务在空闲扫描时停止子进程，释放进程占用的显存。

**关于 vLLM 空闲行为的一个注意点。** vLLM 暴露原生睡眠模式端点，可在不完全重启的情况下释放并重载引擎内存。代理服务停止进程不会使用这些端点。除非你的代理服务驱动睡眠模式，否则把 vLLM 的“空闲释放显存”说法限定为进程停止行为。

______

## 非加载健康检查

**健康探测应告诉你模型存活，而不强制冷加载。** 只有 Ollama 提供与加载解耦的探测。代理服务管理的运行时在进程运行时检查存活，未加载的后端报告为未加载，而不是为响应 ping 而被生成。

| 后端 | 不加载模型的存活探测 |
|---|---|
| **Ollama** | `GET /api/tags` 列出模型而不加载。驻留情况通过 `GET /api/ps` 显示 |
| **vLLM** | 进程运行时 `GET /health`。未加载显示为未加载，不生成进程 |
| **llama.cpp** | `GET /health` 加载期间返回 503，就绪时返回 200。仅在运行时检查 |
| **Strata** | 代理服务拥有的进程运行时，默认健康路由返回 200 |

Ollama 的 `GET /api/ps` 最为突出。它报告当前驻留在显存和内存中的内容，其他三个后端在不加载的情况下无法提供这一视图。

**把 llama.cpp 的 `/health` 视为就绪门，而不是纯存活 ping。** 其[服务器 README](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)记录：权重加载期间返回 503 并报告`Loading model`（正在加载模型），就绪后返回 200 并报告 `{"status":"ok"}`。调整就绪超时时要把 503 窗口考虑在内。

一组最小探测如下。两条命令均未经测试，是示例，按脱敏规则使用占位主机和端口。

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

llama.cpp `/health` 的文档行为，来自 2026 年 10 月 20 日查阅的服务器 README，不是抓取输出：

```text
加载中：HTTP 503，响应正文含 "Loading model"
就绪：HTTP 200，响应正文含 {"status":"ok"}
```

## 多 GPU 控制

**每个后端用不同的旋钮把模型分割到多张显卡。** llama.cpp 使用分数分割，vLLM 使用整数并行度，Ollama 在守护进程上设置放置，Strata 的分割取决于部署。

| 后端 | 多 GPU 机制 |
|---|---|
| **Ollama** | 在守护进程上用 `CUDA_VISIBLE_DEVICES` 和 `OLLAMA_*` 设置，不由代理服务设置 |
| **vLLM** | `--tensor-parallel-size`（整数）和 `--pipeline-parallel-size`，以及 `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` 配合 `--tensor-split` 分数和 `--n-gpu-layers` 卸载 |
| **Strata** | 两到三张同型号显卡共享一个模型。具体分割标志取决于部署 |

实际划分如下。vLLM 需要整块 GPU 和并行度，因此两张显卡意味着 `--tensor-parallel-size 2`。llama.cpp 通过 `--tensor-split` 接受分数，并用 `--n-gpu-layers` 卸载指定层数，适合不均衡显卡或显卡加 CPU 的混合。Strata 的公开文档说明两到三张同型号显卡共享一个模型，未公布代理服务风格的分割标志，因此把其多 GPU 映射视为取决于部署，而非已确认的 CLI。

______

## OpenAI 兼容接口面

**四个后端都通过代理服务提供 `POST /v1/chat/completions`**，支持流式和非流式，上游模型固定为运行时的模型 id。在此共同基础之上，接口面出现分化。

| 后端 | 暴露的端点 |
|---|---|
| **Ollama** | OpenAI 兼容的 `/v1/chat/completions`，以及原生 `/api/*`。聊天和流式 |
| **vLLM** | 最广：`/v1/completions`、`/v1/chat/completions`、`/v1/responses`、`/v1/embeddings`、`/v1/models`、Anthropic `/v1/messages` |
| **llama.cpp** | OpenAI 聊天、补全和嵌入，Anthropic `/v1/messages`，重排路由，以及模式约束 JSON |
| **Strata** | `/v1` OpenAI 兼容、Anthropic `/v1/messages`，以及 OpenAI Responses `/v1/responses` |

**一个 vLLM 细节影响路由。** vLLM 忽略 OpenAI 的 `user` 字段，如 [vLLM 在线服务参考](https://docs.vllm.ai/en/latest/serving/online_serving/)所述。如果你依赖粘性会话路由，请使用代理服务自己的会话头，而不是 `user` 值，因为 vLLM 不会遵循 `user`。

**llama.cpp 增加模式约束输出。** 其服务器支持 GBNF 语法约束，因此可在后端强制有效的 JSON 结构。注意原生 `/completion` 路由不兼容 OpenAI。OpenAI 客户端请使用 `/v1/completions`。

## 量化与权重格式

**模型格式决定你能考虑哪些后端。** 四个中有三个生活在 GGUF 世界。vLLM 是例外。

| 后端 | 量化与权重格式 |
|---|---|
| **Ollama** | GGUF 模型存储，量化由 `model:tag` 选择，例如 `q4_0` 或 `q8_0` |
| **vLLM** | Hugging Face 格式权重，FP16 和 BF16，以及 AWQ、GPTQ 和 FP8，取决于版本 |
| **llama.cpp** | GGUF，F16 和量化，可通过 `--cache-type-k` 和 `--cache-type-v` 选择 KV 缓存量化 |
| **Strata** | GGUF，构建于 llama.cpp 和 ggml 之上，提供 IQ3_S、Q2_0 和 IQ2_XS 变体 |

*vLLM 的量化支持取决于版本。把任何 AWQ、GPTQ 或 FP8 说法固定到你安装的 vLLM 版本，而不要假设固定的支持矩阵。*

## 提交前的显存现实

**权重文件大小是下限，不是预算。** 以十进制 GB 表示的 GGUF 文件大小告诉你权重，而不是运行内存。还要加上随上下文长度增长的 KV 缓存以及运行时缓冲。

以 27B 级模型感受规模：公开的 GGUF 文件表显示，Qwen3.8 27B Q4_K_M 权重为 **17.44 GB**，ISTA-DASLab GSQ-RCO IQ3_S 权重为 **11.8 GB**。16 GiB 显卡可容纳约 171.8 亿字节，因此 Q4_K_M 权重在 KV 缓存之前就没有余量，而 IQ3_S 有余量。这些只是权重大小，不包含运行时内存。

不要在这里重新推导完整预算。硬件指南已经算过：

- [16GB 显存够运行本地 LLM 吗？](/articles/is-16gb-vram-enough-local-llm/)讨论 16 GiB 情况。
- [本地 AI 模型、GPU 与上下文指南](/articles/local-ai-model-gpu-context-guide/)帮助把模型大小匹配到显卡和上下文。
- [本地 AI 安全服务器课程 (英语)](https://simeononsecurity.com/local-ai-secure-server-course-start/)提供端到端搭建。

### 算出剩余空间

以 **11.8 GB** 为例，用118亿字节除以1,073,741,824，得到约 **10.99 GiB**。如果将这些字节全部加载到一台16 GiB的设备上，在其他分配之前还剩约 **5.01 GiB**。假设显示输出和其他任务已经占用2 GiB，那么用于上下文、运行时缓冲区和预留空间的内存约为 **3.01 GiB**。

用计划中最长的请求运行一次，将峰值占用与可用容量对比。一次简短的聊天回复无法验证长请求是否能装入内存。

## Strata 与超大模型场景

**Strata 只为一件事存在：运行远大于 GPU 的模型。** [Strata 项目](https://github.com/Niko1221/Strata)在一台游戏 PC 上运行 Qwen3.8-Flash-Next，一个 1250 亿参数的专家混合模型，把常用专家保留在显卡上，把完整专家集放在系统内存中。该项目采用 MIT 许可证，构建于 llama.cpp 和 ggml 之上。

一份公开的第三方运行说明了内存划分。在 16GB 显存和 64GB 内存的 RTX 4060 Ti 上，报告配置加载了 46.84 GiB 专家权重，将 4,431 个专家驻留在 8.45 GiB GPU 内存中，使用 IQ3_S 和 65,536 上下文。这些数字描述的是一次专家混合模型上的报告运行。不要把它们推广到稠密 7B 或 27B 模型。[Strata 与 OpenCode 本地编码文章](/articles/strata-opencode-local-coding-agent-16gb/)完整介绍了这一配置。

**把 Strata 的生命周期细节视为由代理服务管理。** 其公开文档描述 localhost 上的应用以及 OpenAI、Anthropic 和 Responses 接口，但未公布代理服务风格的健康路径、空闲关闭机制或确切的多 GPU 标志。让代理服务负责启动和停止，并针对已安装版本核实任何原生空闲或分割行为。

______

## 在代理服务后选择哪个后端

**让后端匹配模型格式、GPU 和预期并发。** 下面的规则直接对应上述差异。

- **当你想要零代理服务进程管理并需要原生空闲卸载时，选择 Ollama。** 它是代理服务唯一不生成的后端。它按请求延迟加载，在 `keep_alive` 到期时卸载，并通过 `/api/ps` 提供真正的非加载驻留视图。
- **当你需要并发吞吐和单模型上最广的 OpenAI 接口面时，选择 vLLM。** 预计启动加载时首个请求较慢，宽松设置就绪超时，并用代理服务会话头驱动粘性路由，因为 vLLM 忽略 `user`。
- **当你需要在受限或混合硬件上获得 GGUF 灵活性时，选择 llama.cpp。** 逐层卸载、分数 GPU 分割、KV 缓存量化、GBNF 约束 JSON，以及 OpenAI 和 Anthropic 接口。记住加载期间 `/health` 的 503 窗口。
- **当目标是远大于 GPU 的专家混合模型时，选择 Strata。** 它把热专家保留在显卡上，其余放在内存中。让代理服务管理进程，并视空闲、健康和分割细节为取决于部署。

| 如果你想要 | 从以下开始 |
|---|---|
| **无需照看进程，原生卸载** | Ollama |
| **高并发和最广 API 接口面** | vLLM |
| **小型或混合 GPU 上的细粒度卸载** | llama.cpp |
| **单块消费级显卡上的 100B 以上 MoE 模型** | Strata |

## 把它们放进池中

**当一个公开模型名需要容量或故障转移时，把多个后端组合成代理服务池。** 粘性路由让对话在一个池成员上保持热度，以获得 KV 局部性，故障转移在流的首字节前重试另一个成员。故障转移绝不静默切换到不同模型。消失的成员会由非加载健康检查标记为失败，而不是被生成来应答。

这正是代理服务的价值所在。代理保持一个端点和一个模型名，而后端层在下方扩展、排空并恢复。

## 下一步

- 阅读[每个模型一个端点：构建 OpenAI 兼容 AI 代理服务 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/)，了解路由到这些后端的那一层。
- 阅读[在一个组合中自动路由本地与云端 AI (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/)，了解本地后端与托管模型的混合。
- 阅读系列总览 [Hermes Agent 与本地 AI：代理化智能工作流 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)，了解完整技术栈。
- 在确定模型前用[本地 AI 模型、GPU 与上下文指南](/articles/local-ai-model-gpu-context-guide/)选型硬件。

继续学习[第 3 课：OpenAI 兼容代理服务 (英语)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/)。
