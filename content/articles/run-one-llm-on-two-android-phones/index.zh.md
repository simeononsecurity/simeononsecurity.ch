---
title: "如何用 2 部旧安卓手机联合运行同一个语言模型"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "用 PrivateLM 配对 2 部安卓手机，分别用单机和双机加载同一个 GGUF 模型，核对每部手机分担的权重，并实测额外内存是否有帮助。"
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

## 旧手机生成一条回复要多久？

DistAi 的开发者测试了 Samsung Galaxy Note 10 (Exynos 9825) 和 Huawei Mate 10 Pro (Kirin 970)。下表采用 **DistAi 的实测数据**。词元是文本的基本片段。下文估算的是手机读完提示词后的生成耗时。[测试硬件和实测结果](https://github.com/alex8819/DistAi/blob/b1c17109498e87b3db99f8f23648d84483b68bb9/NOTES.md#does-distributing-add-speed)

| 测试负载 | 报告结果 | 实际影响 |
|---|---|---|
| 0.5B 小模型 | 三星手机单独运行时生成速度为 28 词元/秒，华为手机单独运行时达到 12–17 词元/秒。通过 Wi-Fi 联合运行时，每部手机分配 12 层，双机生成速度为 5 词元/秒。 | 按这些速率，生成 100 个输出词元，双机约需 20 秒，三星手机单独运行约需 3.6 秒。两者均需另计提示词处理时间。 |
| 较大的 7B Q6_K 模型，6.3 GB | 2 部手机都无法单独容纳该模型。联合运行时，生成速度为 0.8 词元/秒。 | 生成 100 个词元约需 125 秒，另计加载和提示词处理时间。 |
| 低内存电脑和三星手机 | 通过网络共享连接时，2 台设备各分配 14 层。一处计算内核改动将输入 2,048 个词元、输出 300 个词元的任务耗时从 445 秒缩短至 305 秒。 | 2 次计时使用同一对设备。耗时缩短源于这套配置上的软件改动。 |

自行对比时，请固定模型、上下文长度和提示词。单独记录首次加载的耗时。先预热 1 次，再为每种配置新建 3 次聊天并计时，比较各配置耗时的中位数。记录耗时的同时，也记录输出长度。如果 2 人都需要使用一个每部手机都能单独容纳的小模型，可以在 2 部手机上各开一个独立聊天，测量从开始到 2 条回复均生成完毕的时间。如果 1 人需要使用一个 2 部手机都无法单独容纳的模型，就看能否在此人可接受的时间内生成完整回复。

**测试结束后**，在协调端卸载模型。若要解除配对，请点按工作端旁的移除图标。在重新接入共享网络前，将 2 部设备的集群角色都切换为 `Off` (关闭)。[工作端和协调端的界面控件](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/views/cluster_view.dart)
