---
title: "如何用 2 部旧安卓手机联合运行同一个语言模型"
date: 2026-11-28
lastmod: 2026-11-29
toc: true
draft: false
description: "用 PrivateLM 将两部 Android 手机配对，再根据手机的实测权重读取速率和千兆链路假设，估算 llama.cpp RPC 的加载时间与每秒生成的 token 数。"
genre: ["本地 AI", "家庭实验室"]
tags: ["安卓", "PrivateLM", "分布式推理", "手机集群", "内存规划"]
cover: "/img/cover/two-android-phones-one-model.webp"
coverAlt: "2 部手机共享同一个模型。左侧手机存放 3 个橙色层，右侧手机存放 5 个蓝绿色层。"
coverCaption: ""
---

**2 部旧安卓手机可以联合运行同一个语言模型。** 在 PrivateLM 中，1 部手机打开模型文件并运行聊天，另 1 部手机把部分权重存入 RAM，并用自己的 CPU 参与计算。先选一个第 1 部手机单独就能加载的小模型。分别在第 2 部手机参与和不参与时发送同一条提示词，比较回复耗时，并核对内存分配。如果你有闲置的笔记本电脑、台式电脑，或只想用一部手机作为聊天终端，请参阅 [如何为私有 AI 环境中的旧设备分配角色](/articles/private-ai-server-old-laptops-phones/)。

## 准备 2 部手机

两部手机都需要运行 64 位 ARM 版 Android，且系统版本为 Android 9 或更高。选运行更快、空闲内存更多的那部作为协调端。首次运行时，让 2 部手机都保持唤醒。以下步骤以 PrivateLM 的安卓版集群发行版及其源代码为依据。下文的速度数据来自另一个项目，测试设备的型号已列出。[PrivateLM 集群发行版](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [安卓构建要求](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/android/app/build.gradle.kts)

1. 在 2 部手机上分别从上方发行版的附件中下载 `PrivateLM-1.0.7.apk`。打开文件。如果安卓系统提示授权，请允许用于打开文件的应用安装此软件包。安装后关闭这项权限。
2. **只在协调端**从 Qwen 下载 `qwen2.5-0.5b-instruct-q4_k_m.gguf`。本实验使用 GGUF 格式的模型文件。下载文件为 491 MB。请为下载文件和导入后的副本预留存储空间。模型加载时，工作端会收到分配给自己的权重。[本实验使用的 Qwen 模型文件](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/main/qwen2.5-0.5b-instruct-q4_k_m.gguf)
3. 将 2 部手机接入同一个私有 Wi-Fi 网络，确保彼此可通信。完成下载后，可以使用一台未接入互联网、且只连接测试设备的备用路由器。工作端接受未经身份验证的 llama.cpp RPC 连接。让可选的 HTTP 服务器保持关闭，并使用一条无害的提示词。[安卓工作端的实现](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/local_plugins/llama_flutter_android/android/src/main/cpp/jni_wrapper.cpp)

## 配对工作端并运行模型 2 次

1. 在 2 部手机上打开 `Settings` (设置)，选择 `Phone cluster` (手机集群)。在备用手机上选择 `Worker` (工作端)。如果安卓系统提示是否允许不受限制地使用电池，请处理提示，然后返回 PrivateLM。保持工作端页面打开，等待二维码出现。在协调端选择 `Master` (协调端)，点按 `Scan a worker's QR code` (扫描工作端二维码)，再用协调端的摄像头对准工作端屏幕。如果系统提示，请允许访问摄像头。
2. 确认协调端显示 `Workers (1)` (工作端数量为 1)。出现此状态即表示配对成功。如果配对失败，请确认 2 部手机仍在同一个网络中，并检查路由器是否允许 Wi-Fi 客户端相互通信。如果摄像头有问题，请在协调端使用 `Find nearby` (查找附近设备)，然后点按对应工作端旁的 `Add` (添加)。[配对界面控件](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/views/cluster_view.dart)
3. 在协调端打开 `Models` (模型)，再进入 `My models` (我的模型)。点按 `Import` (导入)，选择 `Import file` (导入文件)，然后在安卓文件选择器中选中已下载的 GGUF 文件。文件出现在模型库后，点按该行的 `Load` (加载)。本次测试请使用 GGUF 文件。PrivateLM 的 LiteRT 模型在单部手机上运行。[模型库界面控件](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/views/model_view.dart)
4. **测量协调端单独运行的耗时。** 应用提供选项时，选择 `Load on this phone only` (仅在本机加载)。打开 `Chat` (聊天)，发送“请给我 5 种让旧手机重新派上用场的方法。”分别记录从发送到首次看到文字、从发送到回复完整生成的耗时。保留输出，方便比较回复长度。如果应用自动把模型分配给多部手机，这次加载便无法提供单机耗时。请选择一个更小的 GGUF 文件来做对比。
5. **在 2 部手机上联合运行同一个文件。** 在模型库中，点按当前模型对应的 `Unload` (卸载)。重新加载同一个文件。如果协调端有足够的内存，点按 `Share with 1 worker` (与 1 个工作端共享)。如果模型超出协调端的内存预算，而多部设备的合计预算足够，应用会自动选择参与运行的设备。新建聊天，使用相同设置再次发送同一条提示词。[此版本的模型分配机制](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/services/cluster_service.dart)

**确认 2 部手机都参与了计算。** 返回协调端的集群页面。在 `Loaded model` (已加载的模型) 下，确认显示 `Running on 2 phones` (正在 2 部手机上运行)，并且每部设备分到的权重都大于 0。应用读取远端的权重缓冲区，再根据模型文件的剩余部分估算协调端分担的权重。在工作端，确认显示 `Sharing with master` (正与协调端共享)，且 `Holding` (模型权重占用的内存) 的数值大于 0，作为再次核对的依据。工作端即使已配对，只要没有分到权重，这次运行就不算分布式运行。

## 选择更大的模型或加入第 3 部手机

假设安卓系统报告 **协调端有 2 GiB 空闲内存，工作端也有 2 GiB 空闲内存**。此版本将协调端空闲 RAM 的 70% 和工作端报告的空闲 RAM 的 75% 分别计入预算。合计预算为 1.40 + 1.50 = **2.90 GiB**。规划器按模型文件大小的 1.10 倍估算所需内存。Qwen2.5-3B-Instruct Q4_K_M 的磁盘文件大小为 2.105 GB，约合 1.96 GiB。估算所需内存为 **2.16 GiB**。这个数值超出任意 1 部手机的单机预算，但在双机的估算预算内。以上是按公式算出的估值。较长的上下文、临时缓冲区或其他应用占用 RAM，仍可能导致加载失败。[Qwen 的 3B 模型文件](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/blob/main/qwen2.5-3b-instruct-q4_k_m.gguf) · [规划器的计算方式](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/services/cluster_service.dart)

**先确认小模型能正常运行，再试这个文件。** 卸载小模型，在协调端导入并加载较大的文件，然后再次检查 2 部手机各自分到的权重。要测试第 3 部手机，请在这部手机上安装相同的 APK，接入同一个私有网络，将角色设为工作端，再用协调端扫描这部手机的二维码。卸载并重新加载模型。检查每个工作端为模型占用的内存。协调端会把上报相同设备型号名称的工作端合并显示在同一行。规划器在部分加载过程中会跳过不需要的设备。

## 1 Gb/s 的链路能为 llama.cpp 手机集群带来什么？

**给工作节点分配 Qwen2.5-3B 的 18 个块时，按 100 MB/s 估算，发送权重约需 8.34 秒。加载完成后，同一分配方案的估算生成速度为 6.83 输出 token/s。** 这些估算结合了手机的计算速率和假设的链路速率。Redmi 的有线 USB 连接上限更低。冷启动时，数百 MB 的权重只需传输一次。生成时，每部手机从各自的 RAM 读取分配给自己的权重，llama.cpp RPC 负责在手机之间传送中间结果。[PrivateLM 如何分配模型层和输出层权重](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/local_plugins/llama_flutter_android/android/src/main/cpp/jni_wrapper.cpp#L297-L341)

### 估算生成一个 token 所需的时间

DistAi 在一次简短的 Q4_0 矩阵向量乘法测试中测得，**Galaxy Note 10 达到 14.6 GB/s**，**Redmi Note 12 Pro 达到 12.0 GB/s**。这两个数值反映了各手机在该测试中处理量化权重的速率。将这些速率用于 Q4_K_M 模型只能得到近似值。这里使用的 Qwen GGUF 模型有 36 个 Transformer 块。将这些块、输出投影层、最终归一化层以及输入嵌入矩阵中一行的存储字节数相加，可得 **每个 token 约需读取 1.924 GB 的权重**。缓存命中情况、计算内核的选择、更长的注意力上下文以及发热都会影响手机上的实际速率。[DistAi 的手机实测数据](https://github.com/alex8819/DistAi/blob/b1c17109498e87b3db99f8f23648d84483b68bb9/app/src/main/java/com/distai/app/RpcBench.kt#L10-L16) · [本文所用的 Qwen GGUF 文件](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/blob/7dabda4d13d513e3e842b20f0d435c732f172cbe/qwen2.5-3b-instruct-q4_k_m.gguf)

按 **每次只生成一个 token** 计算，将每部手机分到的权重字节数除以该手机每秒能处理的有效字节数，再把各手机的用时相加。随后加上传送中间数据和等待 RPC 的时间。在各分 18 个块的示例中，Galaxy 约读取 1.090 GB，Redmi 读取 0.834 GB。两部手机的计算用时合计为 **1.090 ÷ 14.6 + 0.834 ÷ 12.0 ≈ 0.144 秒**，尚未计入通信。虽然块数相同，Galaxy 保留了输出投影层，因此要读取更多字节。

| 分配示例（Galaxy 列在前） | 冷加载时需发送给工作节点的权重 | 每个输出 token 的估算用时 | 估算生成速度（输出 token/s） |
|---|---:|---:|---:|
| Galaxy 单独运行，承担全部 36 个块 | 0 MB | 131.78 ms | 7.59 |
| Galaxy 27 个块，Redmi 9 个块 | 432 MB | 140.35 ms | 7.12 |
| Galaxy 18 个块，Redmi 18 个块 | 834 MB | 146.32 ms | 6.83 |
| Galaxy 12 个块，两部 Redmi 各 12 个块 | 合计 1,106 MB | 152.52 ms | 6.56 |

表中假设 **有效载荷吞吐量为 100 MB/s**，并假设每生成一个输出 token，每个工作节点会产生 16 KiB 流量，并额外等待 2 ms 完成同步。一个含 2,048 个数值的隐藏状态采用 32 位浮点数表示时，单向传输量为 8 KiB。估算中的 16 KiB 相当于两次这样的传输。实际的张量类型、路由、RPC 消息数量和等待时间取决于构建版本和分配方案。各分 18 个块时，加载和提示词处理完成后，估算 **生成 100 个输出 token 约需 14.6 秒**。应用会自行决定如何分配。解读运行结果时，请以设备上显示的分配情况为准。[Qwen 模型维度](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/aa8e72537993ba99e69dfaafa59ed015b17504d1/config.json)

### 区分千兆端口速率与手机之间的传输速率

扣除帧封装和协议开销之前，**1 Gb/s** 链路的速率上限为 **125 MB/s**。工作节点缓存为空时，将 18 个块的 834,207,744 字节有效载荷除以 125 MB/s，得出 **仅权重传输就至少需要 6.67 秒** 的理论下限。按 10 MB/s 计算，同一批权重的传输耗时为 **83.42 秒**。假设同步延迟保持不变，有效载荷吞吐量从 100 MB/s 降到 10 MB/s 时，加载完成后的生成速度估算值仅从 **6.83 降到 6.77 token/s**。反过来，若有效载荷吞吐量保持在 100 MB/s，每个 token 的等待时间从 2 ms 增至 10 ms，估算速度会降至 **6.48 token/s**。读取存储、分配内存和初始化都会增加启动用时。工作节点已缓存所需权重时，加载开销也会不同。[llama.cpp RPC 的传输和缓存机制](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

{{< figure src="gigabit-shard-transfer.webp" link="gigabit-shard-transfer.webp" alt="工作节点分到的权重为 834.2 MB。传输速率为 10、25、50、100 和 125 MB/s 时，估算的传输用时分别为 83.42、33.37、16.68、8.34 和 6.67 秒。" >}}

**Redmi 的 USB 端口限制了传输速率。** 搭载 MediaTek 芯片的 Redmi Note 12 Pro 5G 配备 USB 2.0 端口。即使接上千兆以太网适配器，端口的原始速率上限仍为 480 Mb/s，折合 60 MB/s。按该端口的上限计算，传输 18 个块至少需要 **13.90 秒**。如果你实测得到 25 MB/s，则传输时间按 **33.37 秒** 估算。Notebookcheck 在这款手机的 USB 文件复制测试中测得 44 MB/s。以太网吞吐量需要单独测量。[Redmi 的 USB 端口和文件复制测试](https://www.notebookcheck.net/Xiaomi-Redmi-Note-12-Pro-5G-review-Slim-5G-smartphone-with-OIS-at-flagship-level.709529.0.html) · [USB-IF 高速 USB 规范](https://www.usb.org/node/214)

**测量工作节点实际使用的网络路径。** 即使接入点有千兆以太网上行链路，连接同一接入点的两部手机也可能全程通过 Wi-Fi 交换数据。PrivateLM 在 Android 上生成配对二维码时会查找 Wi-Fi 接口。进行有线测试时，请在可信的隔离网络中使用兼容的 USB 以太网适配器，并在两端使用匹配的原生 RPC 构建版本。如果两端都能运行 iperf3，先在工作节点上运行 `iperf3 -s`，再从协调节点依次运行 `iperf3 -c WORKER_ADDRESS` 和 `iperf3 -c WORKER_ADDRESS -R`。记录两个方向各自接收端的吞吐量，将 Mb/s 数值除以 8 换算为 MB/s，然后停止测试服务端。[PrivateLM 的网络接口选择方式](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/services/cluster_service.dart#L221-L232) · [iperf3 用法](https://software.es.net/iperf/invoking.html)

### 用原生 llama.cpp RPC 核对估算结果

要在命令行中做对照测试，请按 [原生 RPC 工作节点设置指南](/articles/private-ai-server-old-laptops-phones/) 配置，并在两端使用同一个启用了 RPC 的 llama.cpp 修订版本。在协调节点上运行这些命令前，分别在 `MODEL` 和 `RPC_ENDPOINT` 中设置 GGUF 路径和可访问的工作节点端点。`RPC_DEVICE` 的值取自设备列表。对于这个包含 36 个块的 Qwen 模型，指定修订版本会把输出层的槽位计入请求分配到工作节点的槽位总数。要将 18 个重复块分配到工作节点，请请求 19 个槽位，并将输出层和嵌入层的权重固定在协调节点的 CPU 上。启动工作节点时设置其线程数，并在每轮测试中保持一致。在详细日志中核对两台设备的缓冲区大小。这样可让不同构建版本采用预期的分配方案，各版本的计算内核和手机的温度仍可能不同。[指定版本的 llama-bench 选项](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/llama-bench/README.md)

```bash
llama-bench -m "$MODEL" -ngl 0 -t 4 -p 512 -n 128 -r 5
llama-bench --rpc "$RPC_ENDPOINT" --list-devices
llama-bench -m "$MODEL" --rpc "$RPC_ENDPOINT" -dev "$RPC_DEVICE" \
  -sm layer -ngl 19 -ot '^(output|token_embd)\.weight$=CPU' -t 4 -p 512 -n 128 -r 5 -v
```

分别记录提示词处理（`pp512`）和生成（`tg128`）的结果。分别测量无缓存加载和有缓存重启的用时，等手机达到正常工作温度后，再做一次加载完成后的生成测试。要针对你的手机做估算，请使用每部手机独立运行同一个 GGUF 模型时实测的生成速度。若两部手机的速度分别为 8 和 4 token/s，且各承担每个 token 一半的计算量，则未计入 RPC 开销时的估算值为 **0.5 ÷ 8 + 0.5 ÷ 4 = 0.1875 秒/token**，即 **5.33 token/s**。将这个估算值与分摊计算时的实测速率对照，可看出每个 token 有多少耗时尚未被估算模型解释。

## 旧手机生成一条回复要多久？

DistAi 的开发者测试了 Samsung Galaxy Note 10 (Exynos 9825) 和 Huawei Mate 10 Pro (Kirin 970)。下表采用 **DistAi 的实测数据**。词元是文本的基本片段。下文估算的是手机读完提示词后的生成耗时。[测试硬件和实测结果](https://github.com/alex8819/DistAi/blob/b1c17109498e87b3db99f8f23648d84483b68bb9/NOTES.md#does-distributing-add-speed)

| 测试负载 | 报告结果 | 实际影响 |
|---|---|---|
| 0.5B 小模型 | 三星手机单独运行时生成速度为 28 词元/秒，华为手机单独运行时达到 12–17 词元/秒。通过 Wi-Fi 联合运行时，每部手机分配 12 层，双机生成速度为 5 词元/秒。 | 按这些速率，生成 100 个输出词元，双机约需 20 秒，三星手机单独运行约需 3.6 秒。两者均需另计提示词处理时间。 |
| 较大的 7B Q6_K 模型，6.3 GB | 2 部手机都无法单独容纳该模型。联合运行时，生成速度为 0.8 词元/秒。 | 生成 100 个词元约需 125 秒，另计加载和提示词处理时间。 |
| 低内存电脑和三星手机 | 通过网络共享连接时，2 台设备各分配 14 层。一处计算内核改动将输入 2,048 个词元、输出 300 个词元的任务耗时从 445 秒缩短至 305 秒。 | 2 次计时使用同一对设备。耗时缩短源于这套配置上的软件改动。 |

自行对比时，请固定模型、上下文长度和提示词。单独记录首次加载的耗时。先预热 1 次，再为每种配置新建 3 次聊天并计时，比较各配置耗时的中位数。记录耗时的同时，也记录输出长度。如果 2 人都需要使用一个每部手机都能单独容纳的小模型，可以在 2 部手机上各开一个独立聊天，测量从开始到 2 条回复均生成完毕的时间。如果 1 人需要使用一个 2 部手机都无法单独容纳的模型，就看能否在此人可接受的时间内生成完整回复。

**测试结束后**，在协调端卸载模型。若要解除配对，请点按工作端旁的移除图标。在重新接入共享网络前，将 2 部设备的集群角色都切换为 `Off` (关闭)。[工作端和协调端的界面控件](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/views/cluster_view.dart)
