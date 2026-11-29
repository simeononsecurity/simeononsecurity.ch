---
title: "How to Run One Language Model on Two Old Android Phones"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Pair two Android phones with PrivateLM, load the same GGUF alone and together, verify each phone’s share, and measure whether the extra memory helps."
genre: ["Local AI", "Homelab"]
tags: ["Android", "PrivateLM", "distributed inference", "phone clusters", "memory planning"]
cover: "/img/cover/two-android-phones-one-model.webp"
coverAlt: "Two phones share one model. The left phone holds three orange layers and the right holds five teal layers."
coverCaption: ""
---

**Two old Android phones can run one language model together.** In PrivateLM, one phone opens the model file and runs the chat. The other holds some of the weights in RAM and computes with its CPU. Start with a small model that fits the first phone. Run the same prompt with and without the second phone, then check both the answer time and the memory split. For a spare laptop, desktop, or a phone you want to use only as a chat screen, see [how to choose a role for old hardware in a private AI setup](/articles/private-ai-server-old-laptops-phones/).

## Prepare the two phones

Both phones need a 64-bit ARM build of Android 9 or later. Pick the faster phone with more free memory as the coordinator. Keep both awake for the first run. The steps below follow PrivateLM’s Android cluster release and its source. The speed measurements farther down come from a separate project using named devices. [PrivateLM cluster release](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Android build requirements](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/android/app/build.gradle.kts)

1. On both phones, download `PrivateLM-1.0.7.apk` from the release assets above. Open the file and, if Android asks, allow the app you used to open the file to install this package. Turn that install permission off again afterward.
2. On the **coordinator only**, download `qwen2.5-0.5b-instruct-q4_k_m.gguf` from Qwen. GGUF is the model file format for this lab. The download is 491 MB. Leave space for the downloaded file and an imported copy. The worker receives its assigned weights when the model loads. [Qwen’s exact model file](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/main/qwen2.5-0.5b-instruct-q4_k_m.gguf)
3. Put both phones on a private Wi-Fi network where they can reach each other. A spare router with no internet uplink and only your test devices connected works after the downloads. The worker accepts unauthenticated llama.cpp RPC connections. Leave the optional HTTP server off and use a harmless prompt. [Android worker implementation](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/local_plugins/llama_flutter_android/android/src/main/cpp/jni_wrapper.cpp)

## Pair the worker and run the model twice

1. On both phones, open `Settings` and select `Phone cluster`. On the spare phone choose `Worker`. If Android prompts for unrestricted battery use, respond to the prompt and return to PrivateLM. Keep the worker screen open until its QR code appears. On the coordinator choose `Master`, tap `Scan a worker's QR code`, and point the coordinator’s camera at the worker’s screen. Allow camera access if prompted.
2. Check for `Workers (1)` on the coordinator. This confirms pairing. If pairing fails, check that both phones are still on the same network and the router allows Wi-Fi clients to contact each other. For a camera problem, use `Find nearby` on the coordinator and tap `Add` beside your worker. [Pairing controls](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/views/cluster_view.dart)
3. On the coordinator open `Models`, then `My models`. Tap `Import`, choose `Import file`, and select the downloaded GGUF in Android’s file picker. When the file appears in the library, tap `Load` on its row. Use a GGUF for this test. PrivateLM’s LiteRT models run on one phone. [Model library controls](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/views/model_view.dart)
4. **Time the coordinator alone.** When the app offers a choice, select `Load on this phone only`. Open `Chat` and send “Give me five ways to reuse an old phone.” Record the time from send to first visible text and from send to the finished answer. Keep the output so you can compare answer lengths. If the app chooses a split automatically, you have no solo timing from this load. Choose a smaller GGUF for the comparison.
5. **Run the same file on both phones.** In the model library, tap `Unload` on the active model. Load the same file again. If the coordinator has room, tap `Share with 1 worker`. For a model exceeding the coordinator’s budget, the app selects devices automatically when their combined budget suffices. Start a fresh chat and repeat the prompt with the same settings. [Model placement in this release](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/services/cluster_service.dart)

**Prove both phones are doing work.** Return to the coordinator’s cluster screen. Under `Loaded model`, look for `Running on 2 phones` and a positive weight share for each device. The app reads the remote weight buffers and estimates the coordinator’s share from the rest of the file. On the worker, `Sharing with master` and a positive `Holding` value provide a second check. A paired worker with no allocation does not count as a split run.

## Choose a bigger model or a third phone

Suppose Android reports **2 GiB free on the coordinator and 2 GiB free on the worker**. This release budgets 70% of the coordinator’s free RAM and 75% of the worker’s reported free RAM. Together the budget is 1.40 + 1.50 = **2.90 GiB**. The planner estimates the model’s requirement as 1.10 times its file size. Qwen2.5-3B-Instruct Q4_K_M is 2.105 GB on disk, or about 1.96 GiB. The estimate is **2.16 GiB**. That exceeds either phone’s budget alone and fits the estimated two-phone budget. This is a worked estimate. A long context, temporary buffers, or another app consuming RAM can still cause the load to fail. [Qwen’s 3B file](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct-GGUF/blob/main/qwen2.5-3b-instruct-q4_k_m.gguf) · [Planner calculation](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/services/cluster_service.dart)

**Try that file only after the small model works.** Unload the small model, import the larger file on the coordinator, load it and check both shares again. To test a third phone, install the same APK, join the same private network, select the worker role and scan its QR code from the coordinator. Unload and reload the model. Check held memory on each worker. The coordinator groups workers with the same reported model name into one row. The planner leaves unneeded devices out of some loads.

## How long does a reply take on older phones?

DistAi’s developers tested a Samsung Galaxy Note 10 (Exynos 9825) and a Huawei Mate 10 Pro (Kirin 970). The table uses **DistAi measurements**. A token is a piece of text. The time estimates below cover generation after the phones have read the prompt. [Hardware and measured results](https://github.com/alex8819/DistAi/blob/b1c17109498e87b3db99f8f23648d84483b68bb9/NOTES.md#does-distributing-add-speed)

| Workload | Reported result | Practical consequence |
|---|---|---|
| Small 0.5B model | Samsung alone generated 28 tokens/s. Huawei alone reached 12–17. With 12 layers per phone over Wi-Fi, the pair produced 5. | At those rates, 100 output tokens would take about 20 seconds on the pair and 3.6 seconds on the Samsung, plus prompt processing. |
| Larger 7B Q6_K model, 6.3 GB | Neither phone held the model alone. Together they generated 0.8 tokens/s. | Budget about 125 seconds to generate 100 tokens, plus loading and prompt processing. |
| Low-memory PC and Samsung phone | With 14 layers on each, a kernel change reduced a 2,048-input, 300-output-token task from 445 to 305 seconds over tethering. | Both timings used the same pair. The improvement came from a software change on that setup. |

For your own comparison, keep the model, context length and prompt fixed. Time the first load separately. Run one warm-up, then three fresh chats per arrangement and compare the middle result. Record output length alongside elapsed time. If two people need a small model that fits on each phone, try one independent chat on each handset and time how long both answers take. If one person needs a model neither handset holds alone, the useful result is a completed answer within that person’s time budget.

**When you finish**, unload the model on the coordinator. To forget the pairing, tap the remove icon beside the worker. Switch the cluster role to `Off` on both devices before reconnecting to a shared network. [Worker and coordinator controls](https://github.com/orailnoor/cross-platform-llm-client/blob/b12a87118c1c05ccc617539d1b9dbfe94dcfc99c/lib/views/cluster_view.dart)
