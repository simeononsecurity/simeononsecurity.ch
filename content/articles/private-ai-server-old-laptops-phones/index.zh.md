---
title: "哪些旧笔记本、台式机和手机值得用来运行私有 AI？"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "先用一台旧电脑做基准测试，再判断何时按请求分配 AI 任务、何时拆分模型。运行家庭服务器前，检查隐私设置、电池状况和电费。"
genre: ["本地 AI", "家庭实验室"]
tags: ["本地推理", "旧硬件再利用", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "一部手机向台式机发送聊天请求，同时一台笔记本电脑在处理另一项音频转录任务。"
coverCaption: ""
---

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

## 在性能最强的主机上启动本地聊天

使用与操作系统和硬件匹配的 llama.cpp 官方构建版本。选择一个小型 **经过指令微调的 GGUF 模型文件**，并确认许可证允许你的用途。GGUF 将模型打包成兼容运行时能够加载的格式。确认 `llama-server` 已在 PATH 环境变量指定的路径中，然后在终端中启动服务并加载本地模型文件。[llama.cpp 服务器文档](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

默认设置下，服务器监听回环地址。在 **同一台电脑上** 用浏览器打开启动时显示的本地地址，然后发送一条简短的提示词。在同一块 GPU 上跑基准测试之前，用 `Ctrl+C` 停止在前台运行的服务器。如果模型耗尽可用内存，换用更小的模型重启，或用 `llama-server -m /path/to/model.gguf -c 2048` 将上下文限制为 2,048 个词元。提示词和回答都要计入这个上限，记得为两者预留空间。

## 分开测量交互速度与批处理吞吐量

如果你已经有 llama.cpp 的构建版本和本地 GGUF 模型，项目自带的基准测试工具会分别测量提示词处理和输出生成。替换下方的占位路径。文档中的这个示例使用 512 个提示词元和 128 个输出词元，重复测试五次。[llama-bench 选项](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

记录 **提示词处理速率**（`pp`）和 **生成速率**（`tg`）。然后发送一个实际请求，分别记录从提交到首个词元可见、从提交到输出完成的耗时。模型每秒生成四个词元时，*从开始生成算起*，写完 256 个词元的回答约需 64 秒。提示词较长或模型尚未加载，都会延长首个词出现前的等待时间。对于夜间任务队列，比较每小时完成且结果可用的任务数。即使回答生成得快，代码有错也得重试。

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
