---
title: "NVIDIA RTX PRO Blackwell benchmarks for local AI: 16 to 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Compare five RTX PRO Blackwell GPUs on local chat, video generation and concurrent coding agents. See where 24, 32, 48 and 96 GB of VRAM change the result."
genre: ["AI Hardware", "Local AI"]
tags: ["NVIDIA RTX PRO Blackwell", "GPU benchmarks", "VRAM", "coding agents", "video generation", "time to first token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Five RTX PRO Blackwell cards compared by memory capacity, from 16 GB on the 2000 to 96 GB on the 6000."
coverCaption: ""
---

The **32 GB RTX PRO 4500** is where I’d stop for a workstation running local chat and video generation. The 24 GB card already handled a 27-billion-parameter model at 4-bit precision. The 32 GB card held the 8-bit version and finished all nine video jobs. Moving to 48 GB added no new model from the eight-model test set, but raised the number of simultaneous coding agents from **nine to 16**. [Benchmarks by Alex Ziskind](#references)

Your buying decision depends on what has to fit at the same time. For one person, size the card around your model or hardest render. For a shared server, budget for conversations as well as weights. One model server shares a single copy of its weights across users. Each active conversation still needs memory for its own prompt and response.

## How much memory does a coding agent need?

A coding agent reads files, calls tools and carries the results into later turns. Each open session keeps conversation state in GPU memory. The **Agent Headroom** test replayed a recorded coding session, including tool calls, on the same 9B model across five cards. Each agent got room for up to 64,000 tokens of context. An agent counted only if every turn finished. [Agent benchmark](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Six times the total memory supported **19 times as many agents** from the smallest card to the largest. The model took up space once on each card. Extra memory beyond that fixed cost held more sessions. Those sessions still shared compute and memory bandwidth. At the two tested loads, an agent on the 4500 generated text faster than an agent on the 6000, but the 6000 served 29 more agents at once.

| RTX PRO model and VRAM | Agents completing every turn | Output per agent at that load |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Unreported |
| **4000 · 24 GB** | 5 | Unreported |
| **4500 · 32 GB** | 9 | About 61 tokens/s |
| **5000 · 48 GB** | 16 | Unreported |
| **6000 Max-Q · 96 GB** | 38 | About 19 tokens/s |

{{< figure src="agent-capacity.webp" alt="Completed concurrent agents rise from 2 to 5, 9, 16 and 38 across five RTX PRO cards." caption="Completed sessions with one shared 9B model and a 64K context window per agent." >}}

## Why a loaded model still makes users wait

**Time to first token** measures how long you wait after sending a request before the first piece of the answer arrives. With 64 simultaneous requests to vLLM, each user sent 1,024 tokens and requested 256 back. On Gemma 4 31B, the first-token wait fell from **29 seconds on the 48 GB 5000 to 2.3 seconds on the 96 GB 6000**. For a team waiting at a terminal, those 26.7 seconds matter more than the speed of the rest of a short answer. [Shared-server benchmark](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

The 32 GB card illustrates the queue with a different model. After loading the 27B model, the 4500 had room for about **65,000 tokens** in its key-value (KV) cache. The cache stores keys and values from earlier tokens, saving the model from recomputing them at each step. If all 64 requests reached their full length together, they would total **81,920 tokens**, or 64 × (1,024 + 256). The prompts alone totaled 65,536 tokens, already close to the rounded cache estimate. The first-token wait reached **24.2 seconds**. Cache pressure helps explain the delay, though compute and bandwidth also differ between cards. Use these timings as workload examples. The exact latency statistic, run count and cache settings are unspecified. [vLLM’s explanation of the KV cache](https://docs.vllm.ai/en/latest/design/paged_attention/)

For a direct comparison, the table and chart below use **Gemma 4 31B** on both cards.

| RTX PRO model and VRAM | Time to first token at 64 requests |
|---|---:|
| **5000 · 48 GB** | 29 seconds |
| **6000 Max-Q · 96 GB** | 2.3 seconds |

{{< figure src="first-token-wait.webp" alt="Gemma 4 31B first-token wait at 64 requests: 29 seconds on the PRO 5000 and 2.3 seconds on the PRO 6000." caption="Same model and request lengths on both cards. Shorter bars mean less waiting." >}}

## Where 24 GB and 32 GB change a single job

For interactive chat, first check whether the model **fits entirely on the GPU**. All five cards ran in the same Dell Precision Xeon workstation with 128 GB of system RAM. The 96 GB card was the RTX PRO 6000 Blackwell Max-Q Workstation Edition. A 4-bit Qwen 27B run needed about 16.6 GB. On the 16 GB RTX PRO 2000, the CPU handled part of the work. On the 24 GB RTX PRO 4000, the whole model fit. Output rose from **12.9 to 32.3 tokens per second**, about 2.5 times the speed. The 96 GB card reached roughly 80 tokens per second on the same chat task. [Single-user benchmark](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| RTX PRO model and VRAM | Where the 4-bit model ran | Qwen 27B output |
|---|---|---:|
| **2000 · 16 GB** | GPU and CPU | 12.9 tokens/s |
| **4000 · 24 GB** | GPU only | 32.3 tokens/s |
| **6000 Max-Q · 96 GB** | GPU only | About 80 tokens/s |

{{< figure src="chat-output.webp" alt="Single-user Qwen 27B output reaches 12.9, 32.3 and about 80 tokens per second on three RTX PRO GPUs." caption="One chat session at 4-bit precision. The 16 GB card needed CPU assistance." >}}

### What do you gain moving from 32 GB to 48 GB?

In the **llama.cpp** comparison, both cards fit the same six of eight tested models. The 48 GB 5000 gained speed both while reading the prompt and while writing the answer. The individual model behind each percentage is unspecified. The next model in the test set needed about 60 GB. A hypothetical 40 GB workload would give the 48 GB card a clear capacity advantage. For more on precision and context, see the [32 GB Qwen hardware guide](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Inference phase | Rate increase on the 5000 over the 4500 |
|---|---:|
| **Prompt processing** | About 30% |
| **Answer generation** | About 44% |

{{< figure src="phase-speed.webp" alt="The 48 GB PRO 5000 processes prompts about 30% faster and generates output about 44% faster than the 32 GB PRO 4500." caption="Each percentage compares the same phase across cards. A 44% increase in generation rate does not translate into a 44% shorter job." >}}

### Which card finishes all nine video clips?

Video generation gives a clearer pass or fail. The **LTX 2.5** workload in ComfyUI combined three resolutions with durations of 5, 10 and 20 seconds. A clip counted only when the entire job ran on the card. The 16 GB card initially produced a 720p clip by streaming from system RAM. Disabling that fallback exposed the memory limit. [Video-generation benchmark](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | GPU-only clips completed | What changed |
|---|---:|---|
| **2000 · 16 GB** | 0 of 9 | Even the smallest job exceeded GPU memory. |
| **4000 · 24 GB** | 6 of 9 | Three jobs still exceeded the limit. |
| **4500 · 32 GB** | 9 of 9 | Generating 20 seconds at 1080p took nearly nine minutes. |

{{< figure src="gpu-only-clips.webp" alt="GPU-only video jobs completed out of nine: zero on the PRO 2000, six on the 4000 and nine on the 4500." caption="Three resolutions and three durations in ComfyUI. A clip counted only when generation stayed on the GPU." >}}

If you routinely make 20-second clips, use one of those clips as your purchase test. The nine-minute figure applies to one clip. The pass counts establish which cards finished the full set, but give no times for the other resolution and duration combinations.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## What does a completed job cost in energy?

**Tokens per joule** measures how much text a GPU generates for a given amount of energy. In single-user 9B chat, the four smaller cards delivered **76 to 79 tokens per joule**, compared with **51** on the 6000. At those rates, 1,000 output tokens take roughly **13 joules** on the smaller cards and **20 joules** on the 6000. Those figures cover GPU board energy measured with NVIDIA SMI. A wall meter would also capture the CPU, fans and power supply losses. [Energy benchmark](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [NVIDIA board-power definitions](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Under the 64-user load, the four smaller cards delivered roughly 15 tokens per joule, against roughly 10 on the 6000. The 4500 had the lowest reported GPU energy per finished image or clip. The 2000 finished no GPU-only clips, so a five-way comparison in joules for the same GPU-only clip would be misleading.

| GPU board efficiency | RTX PRO 2000 through 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Single-user 9B chat** | 76–79 tokens/J | 51 tokens/J |
| **64-user serving** | About 15 tokens/J | About 10 tokens/J |

{{< figure src="energy-efficiency.webp" alt="GPU energy efficiency for single-user chat and 64-user serving, measured in output tokens per joule for each card group." caption="Higher values mean more text per joule of GPU energy. The 76–79 range spans the four smaller cards." >}}

For a shared service, weigh energy per answer alongside the wait your users tolerate. A clip that finishes overnight and a coding assistant blocking an editor have different deadlines.

## What else do the measurements imply?

**Two 48 GB cards project to 32 agent sessions. One 96 GB card completed 38.** Suppose each 5000 runs its own copy of the 9B model and requests split evenly between them. Doubling the measured 16 sessions projects 32 completed sessions across the pair. The 6000 completed 38 on its own, six more, or about 19% above the projection. Only the single-card configurations ran the replay. A pair with one model split across both devices is a different configuration.

| Deployment for the 9B replay | Sessions | Basis |
|---|---:|---|
| **One 48 GB 5000** | 16 | Measured |
| **Two 48 GB 5000s** | 32 | Projected, 16 per independent model copy |
| **One 96 GB 6000 Max-Q** | 38 | Measured |

{{< figure src="agent-deployment-options.webp" alt="One 48 GB card completed 16 agents and one 96 GB card completed 38. Two independent 48 GB cards project to 32." caption="The hatched bar represents an estimate. Queueing, power and per-agent speed for the two-card deployment still require a test." >}}

**A 44% higher output rate saves less than 44% of your time.** Suppose a job takes 50 seconds to process its prompt and 50 seconds to generate its answer on the 4500. If the measured 30% and 44% rate gains both apply to your model, the same work on the 5000 takes about **73 seconds** (50 ÷ 1.30 for the prompt plus 50 ÷ 1.44 for the answer). The saving is about 27 seconds before queueing or model loading. Time both phases of your own job before pricing the upgrade.

**Budget roughly half again as much GPU energy per token on the 6000 for these text workloads.** Energy per token is the reciprocal of tokens per joule. For the same 9B output length, 76–79 divided by 51 gives **49–55% more GPU energy** on the 6000. The 64-user figures give a similar estimate, 15 ÷ 10 or about **50% more**. The shorter first-token wait still has value for a busy team. This calculation prices neither electricity nor idle hours.

## Which RTX PRO would I choose?

For **one 27B chat session at 4-bit precision**, I’d choose the 24 GB 4000. For **8-bit chat and the full set of video jobs**, I’d choose the 32 GB 4500. The 48 GB 5000 makes sense when a specific workload crosses the 32 GB limit or when ten to 16 agents need to finish the tested replay together. In this group, the 96 GB 6000 earned its place on the 64-user Gemma workload and on models too large for 48 GB.

Before buying, record your longest prompt in tokens, your peak concurrent sessions and how many seconds your users will wait for first text. Replay that mix with your intended model and precision. For video, add your longest clip and check whether the renderer used system RAM. Use a fixed model file, runtime version and cache precision across repeat runs. Those details and run-to-run variation are unavailable for the five-card comparison. Choose the smallest card meeting your deadline.

### Find the tested GPU models on Amazon

Check the VRAM and edition on the listing, especially the **48 GB 5000** and the **Max-Q 6000**. As an Amazon Associate, I earn from qualifying purchases.

| RTX PRO Blackwell | Amazon US listing |
|---|---|
| **2000** | [RTX PRO 2000, 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000, 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500, 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000, 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition, 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## References {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Published November 28, 2026. Workstation setup, workloads and measurements for the tables and charts. PNY supplied hardware for the comparison.
- [NVIDIA RTX PRO desktop GPU specifications](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Product lineup and memory capacities.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). How the attention engine organizes keys and values in GPU memory.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definitions for board power readings.
