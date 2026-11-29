---
title: "哪些旧笔记本、台式机和手机值得用来运行私有 AI？"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "用 llama.cpp RPC 让两台电脑共同容纳一个模型，对比 Ollama 的不同方案，并在闲置硬件上测量提示词处理速度、内存余量和功耗。"
genre: ["本地 AI", "家庭实验室"]
tags: ["本地推理", "旧硬件再利用", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "一部手机向台式机发送聊天请求，同时一台笔记本电脑在处理另一项音频转录任务。"
coverCaption: ""
---

**两台电脑共跑一个模型？** 在存放模型文件的机器上运行 `llama-server`，在另一台机器上运行 llama.cpp RPC 工作节点。工作节点存放模型的一部分，并用自己的硬件参与计算。使用原版 Ollama 时，第二台服务器提供的是另一个接收完整请求的去处。选择方案前，先弄清缺的是容纳单个模型的空间、处理长提示词的时间，还是同时为第二位用户服务的能力。

**从你手头最快的电脑开始。** 用本地模型处理一条实际会用到的提示词，再判断第二台设备要解决什么问题。如果备用笔记本能在台式机处理聊天时完成转录任务，额外耗电就有了回报。如果两台机器各自的可用内存都不够，而拆分模型后响应速度仍能满足任务要求，就值得让两台机器合跑一个模型。旧手机往往适合充当客户端。

## 确认单台设备能装下什么模型

三部各有 8 GB 内存的手机加上一台有 16 GB 内存的笔记本，共有 **40 GB 的已安装内存**。笔记本上的应用只能访问笔记本自身的内存。操作系统和其他程序也要占用一部分。模型运行时需要为权重、临时缓冲区和键值缓存留出空间。键值缓存用于保存先前词元的信息。对话越长，同时使用的用户越多，内存需求就越高。即使模型文件小于已安装内存容量，也要按实际打算使用的上下文长度做加载测试。[模型大小、上下文与内存](/articles/local-ai-model-gpu-context-guide/)

| 手头已有的硬件 | 首个试跑任务 |
|---|---|
| **旧办公台式机或笔记本** | 在本机加载一个小型量化模型。用一份常用文档做摘要，记录耗时。 |
| **游戏台式机** | 检查已安装的运行时是否识别 GPU。加载模型时观察显存和系统内存的占用。 |
| **备用手机** | 用浏览器充当聊天客户端，或在离线状态下运行一个小任务。长时间插电前先检查电池状况。 |
| **另一台性能足够的电脑** | 给这台机器单独安排任务，例如音频转录、生成用于搜索的嵌入向量，或运行同一聊天模型的另一份实例。 |

量化以较低精度存储权重，从而减少内存占用。混合专家模型处理每个词元时，只使用部分专家的权重，但运行时仍需能访问其他专家。将部分计算卸载到 CPU，或依托存储设备加载模型，都以增加传输时间为代价，节省紧张的显存。购买转接器、交换机或 GPU 前，先用准备采用的模型文件、运行时构建版本和上下文长度做测试。[llama.cpp 推理与硬件后端](https://github.com/ggml-org/llama.cpp)

### 第二台机器能多提供多少内存？

以 **Qwen2.5-14B-Instruct** 为例估算容量。它的 Q4_K_M GGUF 文件占用 8.99 GB 磁盘空间，约合 8.37 GiB。光是文件大小，就已经超过了 8 GiB GPU 的显存容量。先分别测量每台机器的可用显存和可用系统内存。在采用统一内存的设备上，CPU 和 GPU 共用同一内存池。把两者相加会把账面容量算成实际容量的两倍。[各量化版本的文件大小](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

上下文长度会改变内存需求。这个模型有 48 层、8 个键值头，每个头有 128 个值（5,120 个隐藏维度除以 40 个注意力头）。键和值各用 16 位时，每个 token 的缓存约占 **192 KiB**，即 2 个数组 × 48 层 × 8 个头 × 128 个值 × 2 字节。对于单条序列，2,048 个 token 约需 0.375 GiB 缓存。达到 8,192 个 token 时，缓存需要 1.5 GiB。加上文件大小，两种情况下的估算分别为 **8.75 GiB 和 9.87 GiB**，尚未计入计算缓冲区、内存分配和操作系统开销。换用其他模型或缓存格式，计算结果也会变。[Qwen 模型配置](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

如果台式机有 6 GiB 可用显存，工作节点还有 4 GiB 可用，那么在上下文较长的那个例子中，两台机器合计只剩约 0.13 GiB 余量。试着缩短上下文，或把部分层放进主机的系统内存，再实际测量。一台配有 32 GB DDR3 内存、2 GB Quadro K2000M 和 SSD 的 ThinkPad W530，面临的是另一个问题。先用 CPU 推理，记录提示词处理速度和输出速度。在把显存纳入预算之前，先确认推理运行时是否列出了这块 Quadro。如果 CPU 处理长文档太慢，跟不上聊天节奏，先试着让电脑在夜间生成摘要，再考虑把这台笔记本用作 RPC 工作节点。[读者的 ThinkPad 配置](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Qwen2.5-14B 的权重和 F16 缓存在 2,048 个 token 时约需 8.75 GiB，在 8,192 个 token 时约需 9.87 GiB，尚未计入计算缓冲区。" >}}

## 在性能最强的主机上启动本地聊天

使用与操作系统和硬件匹配的 llama.cpp 官方构建版本。选择一个小型 **经过指令微调的 GGUF 模型文件**，并确认许可证允许你的用途。GGUF 将模型打包成兼容运行时能够加载的格式。确认 `llama-server` 已在 PATH 环境变量指定的路径中，然后在终端中启动服务并加载本地模型文件。[llama.cpp 服务器文档](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

默认设置下，服务器监听回环地址。在 **同一台电脑上** 用浏览器打开启动时显示的本地地址，然后发送一条简短的提示词。在同一块 GPU 上跑基准测试之前，用 `Ctrl+C` 停止在前台运行的服务器。如果模型耗尽可用内存，换用更小的模型重启，或用 `llama-server -m /path/to/model.gguf -c 2048` 将上下文限制为 2,048 个词元。提示词和回答都要计入这个上限，记得为两者预留空间。

### 给 llama-server 接入第二台电脑

使用两台可信机器，并让两台运行同一修订版本的 llama.cpp。以下命令依据 2026 年 11 月 28 日查阅的上游修订版本，属于文档示例。编译两台机器上的程序时，都启用 `-DGGML_RPC=ON`，并启用各自硬件对应的后端，例如受支持的 NVIDIA GPU 使用 `-DGGML_CUDA=ON`。此版本的工作节点可执行文件是 `ggml-rpc-server`。它默认提供受支持的加速设备，在没有可用加速设备时则提供 CPU 设备。用 CPU 工作节点测试空闲系统内存。GGUF 文件留在主机上。[固定版本的 RPC 编译与使用指南](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**在工作节点上**，从构建目录运行以下命令。检查启动日志，确认监听地址在回环接口上，并核对设备名称和可用内存是否符合预期。工作节点的 `-c` 会把大型张量缓存到本机磁盘，供后续加载使用。选用可信且有足够磁盘空间存放缓存的机器。

```bash
./bin/ggml-rpc-server -c
```

**在主机上**，通过 SSH 转发本地端口。将 `user@worker.example` 替换为你登录工作节点时使用的 SSH 用户名和主机名。保持此终端开启。此实验的流量通过 SSH 连接走 TCP。RPC 仍只在工作节点的回环接口上监听。RPC 项目将该后端描述为实验性功能，认为它不适合开放网络或敏感环境。[SSH 本地端口转发](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**在主机上打开第二个终端**，用本地基准测试时的同一个 GGUF 文件启动启用了 RPC 的服务器。这里用 `-c 2048` 设置上下文长度。按层拆分模式（layer mode）将模型的连续层段分配给选定的设备。聊天接口由主机提供。

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

在启动日志中查看远程缓冲区的分配记录，并确认模型加载时工作节点的内存占用有所上升。发送与单机测试相同的提示词。如果远程设备没有出现，检查 SSH 隧道、两端的构建版本和配置和工作节点的启动日志。如果较慢的工作节点分到了太多层，检查设备顺序，再试一个不同的 `--tensor-split` 比例。默认情况下，各设备的可用内存决定其分配份额。每次调整后都对比提示词处理速度和生成速度。工作节点已有缓存时，加载阶段可省去已缓存权重的传输。生成每个 token 时仍要用到远程设备上的层。[服务器设备与拆分选项](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### 如果你更想用 Ollama，有什么不同？

| 你的硬件或工作负载 | 可对比的方案 |
|---|---|
| **一台电脑，两块 GPU** | 原版 Ollama 在单块 GPU 装得下模型时优先使用单卡，较大的模型则分布到同一台主机的可用 GPU 上。模型加载后，运行 `ollama ps` 查看模型在 CPU 和 GPU 上的分布。 |
| **两台电脑，两个独立请求** | 在每台 Ollama 服务器上运行一个完整模型。把聊天请求发给台式机，把摘要请求发给笔记本，也可以在两台机器上运行相同的模型，为并发用户提供服务。将客户端指向另一台服务器，就由那台主机处理请求。 |
| **两台电脑，一个单机装不下的模型** | 原版 Ollama 文档所述的多 GPU 放置方案适用于单台服务器。可以用 llama.cpp RPC 拆分 GGUF，也可以测试第三方 Ollama 集群分支，并与本地基准对比。上游项目另行跟踪跨主机推理的需求。 |

一个 Ollama 集群分支用两台各配有 128 GB 内存的 GX10 做了测试，两台机器通过 200 Gb/s 链路相连。单台机器就能容纳 GPT-OSS 120B。测试使用 512 个提示词 token，生成 128 个 token，上下文长度设为 32,768 个 token。维护者测得的输出速率为 **单机 42.7 token/s、按层拆分 33.8 token/s、张量并行 58.1 token/s**。冷加载分别耗时 18 秒、78 秒和 86 秒。一个 156 GB 的 DeepSeek 模型超出了单台机器的内存容量，在两台机器间按层拆分后，输出速率达到 14.5 token/s。这些热态速率是 3 次运行的平均值，测试时第一台机器还在运行另一项工作负载。家用以太网和不同型号的 GPU 组合需要单独测试。[Ollama 的模型放置常见问题](https://docs.ollama.com/faq) · [上游的跨主机推理需求](https://github.com/ollama/ollama/issues/4643) · [集群分支与基准测试条件](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## 分开测量交互速度与批处理吞吐量

如果你已经有 llama.cpp 的构建版本和本地 GGUF 模型，项目自带的基准测试工具会分别测量提示词处理和输出生成。替换下方的占位路径。文档中的这个示例使用 512 个提示词元和 128 个输出词元，重复测试五次。[llama-bench 选项](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

记录 **提示词处理速率**（`pp`）和 **生成速率**（`tg`）。然后发送一个实际请求，分别记录从提交到首个词元可见、从提交到输出完成的耗时。模型每秒生成四个词元时，*从开始生成算起*，写完 256 个词元的回答约需 64 秒。提示词较长或模型尚未加载，都会延长首个词出现前的等待时间。对于夜间任务队列，比较每小时完成且结果可用的任务数。即使回答生成得快，代码有错也得重试。

### 测量用户实际要等多久

固定模型文件、量化方式、上下文长度、提示词和请求的输出长度。先在单台主机上运行，再通过网络跨主机运行相同的工作负载。换一条长度相近的新提示词重复测试，避免提示词缓存掩盖处理新文本的开销。单独保留一次冷运行结果，再取 5 次热运行的中位数。测试多用户场景时，同时记录总吞吐量和每位用户的等待时间。[读者对提示词处理速度的观察](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| 测量指标 | 如何解读 |
|---|---|
| **首 token 延迟** | 从提交请求到收到第一段流式文本所用的时间。冷加载、排队和长提示词都会增加等待时间。 |
| **提示词处理速率与输出速率（token/s）** | 在 Ollama 中，如果提示词完全未命中缓存，用 `prompt_eval_count` 除以 `prompt_eval_duration`。计算输出速率时，用 `eval_count` 除以 `eval_duration`。由于耗时以纳秒计，两个比值都要乘以 10 亿，才得到每秒处理或输出的 token 数。 |
| **内存峰值与交换活动** | 记录各设备的系统内存和显存占用峰值，以及生成期间的内存交换活动。据 PhoneBorg 报告，测试需要 14.5 GB 内存，两部手机合计有 15.1 GB 可用内存。当其中一部手机发生 1–2.5 GB 的内存交换时，生成速率从 2.4 token/s 降至 0.26 token/s。 |
| **冷加载、热重载与耗电量** | 单独记录加载耗时，单位为秒。在 1 Gb/s 链路上，即使跑满线速，传输 8 GiB 也约需 69 秒，还未计入协议开销。要计算每完成一项任务的耗电量，在两台机器的电源插座处计量它们运行同一工作负载时的用电量。 |

假设一份文档包含 4,000 个尚未缓存的提示词 token，回复需要 200 个 token。按提示词处理速率 100 token/s、输出速率 10 token/s 计算，读完需要 40 秒，写完需要 20 秒。输出速率翻倍可省 10 秒，提示词处理速率翻倍可省 20 秒。两项估算均未计入排队或加载时间。在 Ollama 中，`load_duration` 表示加载耗时。首 token 延迟则通过流式请求在客户端计时。[Ollama 的计时字段](https://docs.ollama.com/api/generate) · [PhoneBorg 在内存压力下的测试结果](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## 给独立任务做路由，还是拆分同一个模型？

{{< youtube id="HacERJp2D9o" enable="true" title="别扔掉旧手机，把它接入你的本地 AI 系统" >}}

**请求路由** 将每项完整任务交给一台设备。例如，旧笔记本转录一段采访，同时台式机为上一段录音生成摘要。为支持多名用户同时聊天，Open WebUI 可连接多个 Ollama 服务器。模型标识符一致时，Open WebUI 会为每个请求选择一个后端。如果用户期望回答一致，两台机器应使用相同的模型版本和量化规格。路由让系统能同时处理更多任务。每条回答的生成速度取决于该请求选中的后端。[Open WebUI 的 Ollama 连接设置](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

**按层拆分** 把一个模型的不同层分配到多台机器。生成同一条回答时，每个词元依次经过各组模型层，中间值需要通过网络传递。工作节点较慢或链路延迟较高时，每次交接都会增加用户的等待时间。**张量并行** 将每层内部的运算分给多个工作节点，需要频繁通信。采用规格一致的处理器和稳定的有线连接，更适合作为这类方案的起点。[llama.cpp RPC 后端](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

两个项目的基准测试表明，单看设备数量很难判断性能。请在*同一项测试内*比较数据。两个项目使用了不同的模型、推理引擎和硬件。

| 项目与模型 | 每秒生成词元数 |
|---|---|
| **PhoneBorg**，Qwen3-30B-A3B-Instruct-2507，UD-Q3_K_XL，通过 USB 连接 | 两部手机：**2.57**。五部手机：**1.66**。增加设备后，冷加载时间也从 6.6 分钟增至 10.7 分钟。 |
| **Distributed Llama v0.12.3**，在配备 8 GB 内存的 Raspberry Pi 5 板卡上运行 Llama 3.2 3B Instruct Q40 | 一块板卡：**5.95**。两块：**10.33**。四块：**13.68**。每次运行处理 19 个提示词元，并生成 77 个词元。 |

五部手机的配置给模型提供了更多总内存，但生成速度比更快的两部手机配置低约 35%。四块同规格 Pi 板卡的输出速率约为单块板卡的 2.3 倍。如果最快的主机能装下模型，先试着把一项独立任务交给第二台设备。如果模型加载失败，就比较两类方案：通过有线网络拆分模型，以及在最快的主机上改用更小的模型或将部分计算卸载到 CPU。[PhoneBorg 实测数据](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Distributed Llama 实测数据](https://github.com/b4rtaz/distributed-llama/discussions/165)

### 闲置硬件的三种用法

**用第二台电脑里的旧显卡。** 一位用户通过千兆以太网，把 Qwen2.5-72B-Instruct Q3_K_M 分布到 RTX 3090 和 RTX 3060 上运行。据其报告，3090 占用 20.7 GB 显存，3060 占用 10.5 GB 显存，另有约 4.3 GB 放进系统内存，生成速率为 3.76 token/s。按这个速率估算，从开始生成算起，输出 200 个 token 约需 53 秒。用户没有在主帖中注明提示词长度，也没有提供足以复现测试的服务器修订版本。把这个案例视为不同型号的硬件共同容纳模型的实例。[用户的 3090 与 3060 配置](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

混合专家模型（MoE）提供了另一种放置方案。让注意力计算及其缓存留在较快的主机上。如果你的构建支持指定张量的放置位置，可以尝试把选定的专家权重移到较慢的工作节点。使用相同的提示词，分别记录提示词处理速率和输出速率。提出这项建议时，未提供实测加速数据，也未提供针对具体 GGUF 文件且经过验证的张量映射。[关于专家权重放置的讨论](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**让手机充当模型工作节点。** PrivateLM 的集群版本使用一台 Android 设备负责协调，并将受支持的手机或平板配对为工作节点。据开发者报告，一个 26B 模型分布在 4 台设备上运行时，速率约为 4–5 token/s。能装下多大的模型，取决于手机的 RAM、应用限制和具体的量化方式。如果手机只有 1 GB RAM，先单独测一项语音或相机任务。一位机主报告，这类任务已占用几乎全部可用内存。[PrivateLM 集群版本](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [低内存手机机主的报告](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

想用 2 部安卓手机试一试，请参照 [PrivateLM 操作指南，完成配对、加载并核对每部手机分担的权重](/articles/run-one-llm-on-two-android-phones/)。

**用手机加快提示词处理。** Backburner 的专用分支通过 10 Gb/s USB-C，将一台配有 24 GB 内存的 M4 Pro Mac 与一部 iPhone 17 Pro Max 相连。在已保存 16,000 个 token 的上下文时，项目团队测得，Mac 单独处理新增的 2,000 个 token 用了 18.8 秒，接入手机后用了 13.1 秒。在另一项生成测试中，上下文长度为 27,000–33,000 个 token，两种配置的速率分别为 25.0 和 25.1 token/s。对修订长文档的人来说，接入手机缩短了看到回复第一个词之前的等待时间。[Backburner 的测试条件与结果](https://github.com/StayLameBro/backburner#results)

## 限制服务访问，在插座端计量用电

**检查谁能访问各项服务。** Ollama 默认绑定到回环地址，其本地 API 无需身份验证。在 Linux 上，用 `ss -ltnp` 检查处于监听状态的套接字。需要从家外访问时，通过私有 VPN 提供需要身份验证的前端，并限制对前端所用模型后端的访问。让实验性的 llama.cpp RPC 工作节点远离开放网络和敏感数据。发送私密文档前，检查所选模型、云端回退设置、插件和日志。[Ollama 默认网络设置](https://docs.ollama.com/faq) · [Ollama API 身份验证](https://docs.ollama.com/api/authentication) · [本地 AI 隐私检查清单](/articles/local-ai-privacy-boundary/)

**试试用手机当客户端。** 在主机上搭建需要身份验证的 HTTPS 前端，让模型服务器继续监听回环地址。用手机接入你的私有网络，在手机浏览器中打开前端，登录并选择同一个本地模型。发送一条无害的提示词，例如“说出三种树的名称。”在主机日志里确认收到请求，再在手机上查看回答。[为本地 AI 服务器配置私有访问（英文）](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**在插座端测量空闲和负载功耗。** 以 $0.115/kWh 的电价为例，一台功耗为 20 W、全天开机的电脑每年电费约为 **$20.15**。如果一套系统在插座端的平均功耗为 4 W，每秒生成 4.5 个词元，那么生成一百万个输出词元约需 **62 小时，电费约为 $0.03**。这个例子假设系统持续生成输出，未计入模型加载和空闲时间。如果设备一直开着，每晚却只处理少数几个请求，那么空闲耗电比低廉的单词元成本更值得关注。

对于退役手机，在熄屏状态下跑一次长任务。内存紧张时，Android 会终止优先级较低的进程来回收内存。如果工作进程在任务中途退出，短时跑分再快，参考价值也会降低。[Android 内存管理](https://developer.android.com/topic/performance/memory-management)

电池状况也会影响设备持续运行的时间。如果电池鼓包或屏幕与机身分离，应联系厂商维修，或交给正规渠道回收。Google Research 介绍了一个学生作业评分试点，**使用了 20 部手机**，还介绍了计划在加州大学圣迭戈分校部署 2,000 部手机的项目。为适应数据中心环境，研究人员拆出主板并移除了电池。评分试点为零部件再利用提供了实证，但其结果对判断完整手机运行语言模型的速度帮助有限。[Google Research 的退役手机项目](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Google 关于电池鼓包的处理指南](https://support.google.com/pixelphone/answer/15738128?hl=en)

**如果多用一台设备后能装下模型、两项任务完成得更快，或小设备能处理轻量任务并让大机器休眠，就留下这台额外的设备。** 调整前后使用相同的提示词和输出长度，并记录两次的电表读数。这三项对照能帮你判断接下来是该换根线、加内存，还是无需升级。

## 参考资料

- [RepoChad，《旧手机别扔，把它接入你的本地 AI》（YouTube）](https://www.youtube.com/watch?v=HacERJp2D9o)
- [PhoneBorg 基准测试方法与结果](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Distributed Llama 单板、双板和四板测试](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [llama.cpp 基准测试文档](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research，《用退役手机搭建低碳计算平台》](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
