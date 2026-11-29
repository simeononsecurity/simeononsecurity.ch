---
title: "Which Old Laptops, PCs, and Phones Are Worth Using for Private AI?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Benchmark one old computer, decide when to route or split AI workloads, and check privacy, battery condition, and electricity costs before running a home server."
genre: ["Local AI", "Homelab"]
tags: ["local inference", "repurposed hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "A phone sends a chat request to a desktop while a laptop handles a separate transcription job."
coverCaption: ""
---

**Start with the fastest computer you already own.** Run one real prompt on a local model, then decide which problem a second device would solve. A spare laptop earns its power budget by finishing transcripts while the desktop handles chat. Splitting a model across both machines makes sense if neither has enough usable memory and the split still answers fast enough for your task. An old phone often earns its place as the client.

## Check what fits on one device

Three 8 GB phones and a 16 GB laptop add up to **40 GB of installed RAM**. An application on the laptop sees only the laptop’s memory. The operating system and other programs need a share. The model runtime needs room for its weights, temporary buffers and a key-value cache, which stores information about earlier tokens. Longer conversations and more simultaneous users increase those demands. A model file smaller than installed RAM still needs a load test at your intended context length. [Model size, context and memory](/articles/local-ai-model-gpu-context-guide/)

| Hardware already on hand | First job to try |
|---|---|
| **Old office PC or laptop** | Load a small quantized model locally. Time a summary of a document you use regularly. |
| **Gaming desktop** | Check whether the installed runtime recognizes the GPU. Watch GPU memory and system RAM while loading the model. |
| **Spare phone** | Use the browser as a chat client or run a small offline task. Check battery condition before leaving the device plugged in. |
| **Second capable computer** | Give the machine its own job, such as transcription, embeddings for search, or a second copy of the chat model. |

Quantization stores weights at lower precision to reduce their memory footprint. A mixture-of-experts model uses a subset of its expert weights for each token, but the runtime still needs access to the other experts. CPU offload or storage-backed loading trades scarce GPU memory for transfer time. Test the exact model file, runtime build and context size before buying an adapter, switch or GPU. [llama.cpp inference and hardware backends](https://github.com/ggml-org/llama.cpp)

## Start a local chat on the strongest host

Use the official llama.cpp build for your operating system and hardware. Choose a small **instruction-tuned GGUF file** licensed for your use. GGUF packages the model for compatible runtimes. With `llama-server` on your path, launch the local file from a terminal. [llama.cpp server documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

With default settings, the server listens on loopback. Open the local address printed at startup in a browser **on the same computer**, then send a short prompt. Stop the foreground server with `Ctrl+C` before benchmarking the same GPU. If the model runs out of memory, restart with a smaller model or limit the context to 2,048 tokens with `llama-server -m /path/to/model.gguf -c 2048`. Leave room within that limit for both the prompt and the answer.

## Measure interactive speed and batch throughput separately

If you already have a llama.cpp build and a local model in GGUF format, the project’s benchmark tool tests prompt processing and output generation separately. Replace the placeholder path below. This documented example uses 512 prompt tokens, 128 output tokens and five repetitions. [llama-bench options](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Record the **prompt-processing rate** (`pp`) and **generation rate** (`tg`). Then time your actual request from submission to the first visible token, and from submission to completion. A model generating four tokens per second needs about 64 seconds to write a 256-token answer *after generation starts*. A long prompt or cold model load adds time before the first word. For a nightly queue, compare completed, usable jobs per hour. A fast answer with broken code still needs a retry.

## Route independent jobs or split one model?

{{< youtube id="HacERJp2D9o" enable="true" title="Don't Throw Away Your Old Phone, Add It to Your Local AI" >}}

**Request routing** sends each whole job to one device. For example, an old laptop transcribes an interview while the desktop summarizes the previous recording. For simultaneous chat users, Open WebUI supports multiple Ollama servers. With matching model identifiers, Open WebUI selects a backend per request. Use the same model version and quantization on both if users expect consistent answers. Routing improves capacity for concurrent work. Each response runs at the speed of the backend selected for its request. [Open WebUI’s Ollama connections](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

**Layer splitting** spreads one model across machines. For a single response, intermediate values cross the network as successive groups of layers process each token. A slow worker or a high-latency link makes the user wait at each handoff. **Tensor parallelism** divides operations within layers among workers and requires frequent communication. Matched processors and reliable wired links make a better starting point for this design. [llama.cpp RPC backend](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Two project benchmarks show why device count alone tells you little. Compare rows *within* each test. The projects used different models, engines and hardware.

| Project and model | Generated tokens per second |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, over USB | Two phones: **2.57**. Five phones: **1.66**. The extra devices also raised cold load time from 6.6 to 10.7 minutes. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 on 8 GB Raspberry Pi 5 boards | One board: **5.95**. Two: **10.33**. Four: **13.68**. Each run processed 19 prompt tokens and generated 77. |

The five-phone configuration gave the model more aggregate memory and lowered generation speed by about 35% relative to the faster pair. Four matched Pi boards reached about 2.3 times one board’s output rate. If a model fits on your fastest host, test an independent second job first. If a model fails to load, compare a wired split with a smaller model or CPU offload on the fastest host. [PhoneBorg measurements](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Distributed Llama measurements](https://github.com/b4rtaz/distributed-llama/discussions/165)

## Keep access private and count energy at the wall

**Check who has access to each service.** Ollama binds to the loopback address by default and its local API requires no authentication. On Linux, inspect listening sockets with `ss -ltnp`. For access away from home, expose an authenticated front end over a private VPN and restrict access to its model backends. Keep experimental llama.cpp RPC workers off open networks and away from sensitive data. Check the selected model, cloud fallback, plug-ins and logs before sending private documents. [Ollama network defaults](https://docs.ollama.com/faq) · [Ollama API authentication](https://docs.ollama.com/api/authentication) · [Local AI privacy checklist](/articles/local-ai-privacy-boundary/)

**Try the phone as a client.** Set up an authenticated HTTPS front end on the host and keep the model server on loopback. Join your private network from the phone, open the front end in its browser, sign in and select the same local model. Send a harmless prompt such as “Name three trees.” Check the host log for the request and the phone for the answer. [Set up private access to a local AI server](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Measure idle and load power at the outlet.** At an illustrative $0.115/kWh, an always-on 20 W computer costs about **$20.15 per year** for electricity. A system averaging 4 W at the wall and generating 4.5 tokens per second would spend roughly **62 hours and $0.03** generating one million output tokens. The example assumes continuous generation and excludes model loading and idle time. If the rig stays online for a handful of requests each evening, idle energy matters more than a low cost per token.

For a retired phone, test a long job with the screen off. Android reclaims memory by terminating lower-priority processes under pressure. A worker disappearing mid-job changes the value of a fast short benchmark. [Android memory management](https://developer.android.com/topic/performance/memory-management)

Battery condition also affects uptime. A swollen battery or separating screen calls for manufacturer service or responsible recycling. Google Research described a **20-phone pilot** for grading student assignments and a planned 2,000-phone UC San Diego installation. Researchers used extracted motherboards and removed batteries for the datacenter environment. The grading pilot offers evidence about parts reuse. Its results say little about language-model speed on an intact phone. [Google Research’s retired-phone project](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Google’s guidance for a swollen battery](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Keep the extra device if a model now fits, two jobs finish sooner, or the larger machine sleeps while a smaller device handles light work.** Record the same prompt, output length and meter reading before and after. Those three checks tell you whether the next useful upgrade is a cable, more memory, or nothing at all.

## References

- [RepoChad, “Don't Throw Away Your Old Phone, Add It to Your Local AI” (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [PhoneBorg benchmark methods and results](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Distributed Llama’s one-, two- and four-board test](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [llama.cpp benchmark documentation](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, “A low-carbon computing platform from your retired phones”](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
