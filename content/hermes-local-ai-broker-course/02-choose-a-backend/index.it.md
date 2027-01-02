---
title: "Lezione 2: Ollama, vLLM, llama.cpp e Strata: scegliere un backend di inferenza locale nel 2026"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Confronta Ollama, vLLM, llama.cpp e Strata come backend di inferenza dietro un broker compatibile OpenAI. Ciclo di vita del caricamento, controlli di salute, multi-GPU e una tabella decisionale per il 2026."
genre: ["IA locale", "IA self-hosted", "Strumenti per sviluppatori", "Infrastruttura IA"]
tags: ["confronto tra Ollama e vLLM", "confronto tra llama.cpp e Ollama", "confronto tra vLLM e llama.cpp", "motore di inferenza Strata", "backend di inferenza locale", "backend compatibile OpenAI", "backend del broker IA", "LLM self-hosted", "runtime LLM locale", "ciclo di vita del caricamento del modello", "keep_alive ollama", "parallelismo tensoriale vLLM", "split tensoriale llama.cpp", "n-gpu-layers", "quantizzazione GGUF", "awq gptq fp8", "quantizzazione della cache KV", "stato di salute di llama-server", "controllo di salute senza caricamento", "api ps ollama", "broker indipendente dal backend", "routing sticky", "scarico per timeout di inattività", "inferenza multi-GPU", "offload di mixture of experts", "qwen3.8", "16 GB di VRAM", "agente di coding locale", "hermes agent", "flusso di lavoro agentico con broker"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Un'illustrazione che confronta quattro backend di inferenza locale che alimentano un unico broker compatibile OpenAI su uno sfondo scuro."
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "vllm vs llama.cpp"]
---
[Torna al corso Hermes Agent e IA locale (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Il backend è il runtime che carica i pesi del tuo modello e genera i token.** In una configurazione con broker i tuoi agenti non parlano mai direttamente con esso. Raggiungono un broker compatibile OpenAI, e il broker inoltra ogni richiesta a uno dei diversi backend su un host GPU. Questa pagina confronta i quattro backend che vale la pena eseguire lì nel 2026: **Ollama**, **vLLM**, **llama.cpp** e **Strata**.

**La domanda a cui risponde è ristretta.** Non "quale runtime è il migliore" in astratto, ma "quale runtime va dietro il mio broker per una data GPU e un dato carico di lavoro". La data di valutazione è il 21 ottobre 2026, rispetto alla documentazione dei runtime verificata il 20 ottobre 2026. Il dimensionamento hardware vive in guide separate, collegate sotto. Questo articolo resta sul livello dei backend.

## Punti chiave

- **Ollama è l'unico backend che il broker non genera mai.** Carica in modo lazy a ogni richiesta e scarica su `keep_alive`, ed è l'unico con una vera vista di residenza senza caricamento.
- **vLLM serve la superficie OpenAI più ampia e il throughput concorrente più alto**, al costo di un caricamento lento all'avvio del processo e della configurazione del parallelismo tensoriale.
- **llama.cpp offre la massima flessibilità GGUF su hardware vincolato**, con offload GPU per livello, split frazionari e quantizzazione della cache KV.
- **Strata punta a un modello mixture-of-experts molto più grande della GPU**, tenendo gli esperti caldi sulla scheda e il resto nella RAM di sistema.
- **Di solito è il broker, non il backend, a possedere il ciclo di vita del processo** per vLLM, llama.cpp e Strata, quindi liberare la memoria quando è inattivo significa che il broker ferma il processo.

**Prerequisiti:** un host GPU, un broker compatibile OpenAI funzionante davanti ad esso e familiarità con l'esecuzione di un modello locale. Leggi prima le guide hardware se non hai dimensionato la VRAM per il modello di destinazione.

**Tempo e difficoltà:** intermedio. Leggere e scegliere un backend richiede circa quindici minuti. Installare e ottimizzare il runtime scelto richiede più tempo e dipende dalla dimensione del modello.

## Dove viene eseguita l’inferenza {#dove-si-colloca-il-backend}

Questo articolo fa parte della serie **Hermes Agent e IA locale: un flusso di lavoro agentico con broker**. La stratificazione va in una sola direzione:

- **Gli agenti** inviano richieste di chat in stile OpenAI.
- **Un edge privato Tailscale** trasporta quelle richieste dentro la tua tailnet. Il modello con edge pubblico è fuori dall'ambito qui.
- **Un broker compatibile OpenAI** autentica, instrada per nome del modello e gestisce i processi dei backend.
- **I backend** caricano i pesi e generano i token. Questo articolo copre i backend.

Il broker espone un endpoint e uno spazio dei nomi dei modelli. Dietro di esso, ogni backend si comporta diversamente quando gli si chiede di caricare, scaricare, riportare lo stato di salute, dividersi tra GPU e servire la superficie OpenAI. Queste differenze decidono quale runtime associ a quale modello.

______

## I quattro motori di inferenza {#i-quattro-backend-in-sintesi}

**Scegli il backend in base al formato del modello e alle esigenze del ciclo di vita, non alla fedeltà a un marchio.** Ognuno è compatibile OpenAI sul percorso del broker, quindi l'agente vede la stessa API indipendentemente da quale giri sotto.

| Backend | Ruolo dietro il broker |
|---|---|
| **Ollama** | Nessuna gestione del processo da parte del broker, caricamento lazy nativo e scarico per inattività, archivio di modelli GGUF |
| **vLLM** | Massimo throughput concorrente e la superficie OpenAI più ampia su un singolo modello |
| **llama.cpp** | Flessibilità GGUF su hardware vincolato o misto, offload GPU a grana fine |
| **Strata** | Un modello mixture-of-experts molto più grande della GPU, con offload nella RAM di sistema |

*Per la maggior parte delle configurazioni con un solo utente e una GPU consumer, Ollama o llama.cpp sono il punto di partenza. Ricorri a vLLM quando conta la concorrenza e a Strata quando il modello è molto più grande della scheda.*

## Come il servizio intermediario gestisce i motori {#come-il-broker-guida-ogni-backend}

**Il ciclo di vita del caricamento è la prima vera differenza.** Ollama gestisce da solo la residenza dei modelli. Gli altri tre caricano un modello all'avvio del processo, quindi un broker li avvia alla prima richiesta e li ferma quando sono inattivi.

| Backend | Caricamento del modello e ciclo di vita |
|---|---|
| **Ollama** | Caricamento lazy nativo alla prima richiesta. Il broker non lo genera mai. Lo scarico avviene su `keep_alive` |
| **vLLM** | Carica un modello all'avvio del processo. Il broker avvia il processo alla prima richiesta e lo ferma quando è inattivo |
| **llama.cpp** | Carica un GGUF all'avvio del processo. Il broker avvia e ferma il processo `llama-server` |
| **Strata** | Caricamento all'avvio del processo. Il broker gestisce avvio e arresto. Il comportamento nativo di inattività non è documentato |

Il caricamento lazy di Ollama segue l'[API di Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), dove `keep_alive` vale `5m` per impostazione predefinita e un valore `0` scarica subito il modello. Il broker lo guida in modo nativo invece di uccidere un processo. Per vLLM, llama.cpp e Strata, "scarico per inattività" significa che il broker ferma il processo figlio alla sua scansione di inattività, liberando la VRAM che il processo occupava.

**Un avvertimento sul comportamento di inattività di vLLM.** vLLM espone endpoint nativi di sleep mode per liberare e ricaricare la memoria del motore senza un riavvio completo. Un broker che ferma il processo non usa quegli endpoint. Limita qualsiasi affermazione sul fatto che l'inattività liberi la VRAM per vLLM al comportamento di arresto del processo, a meno che il tuo broker non guidi la sleep mode.

______

## Controlli di salute senza caricamento

**Una sonda di salute dovrebbe dirti che un modello è vivo senza forzare un caricamento a freddo.** Solo Ollama offre una sonda separata dal caricamento. I runtime gestiti dal broker vengono controllati per la vitalità mentre il loro processo gira, e un backend non caricato viene riportato come non caricato invece di essere generato per rispondere a un ping.

| Backend | Sonda di vitalità senza caricamento del modello |
|---|---|
| **Ollama** | `GET /api/tags` elenca i modelli senza caricarli. La residenza si vede tramite `GET /api/ps` |
| **vLLM** | `GET /health` mentre il processo gira. Non caricato appare come non caricato, senza generazione |
| **llama.cpp** | `GET /health` restituisce 503 durante il caricamento e 200 quando è pronto. Controllato solo mentre è in esecuzione |
| **Strata** | Una rotta di salute predefinita risponde 200 mentre il processo di proprietà del broker gira |

Il `GET /api/ps` di Ollama è l'elemento distintivo. Riporta ciò che è residente in VRAM e RAM in questo momento, una vista che gli altri tre non forniscono senza caricamento.

**Tratta `/health` di llama.cpp come un cancello di prontezza, non come un semplice ping di vitalità.** Il suo [README del server](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) documenta una risposta 503 che riporta "Loading model" durante il caricamento dei pesi e una risposta 200 che riporta `{"status":"ok"}` una volta pronto. Tieni conto della finestra 503 quando regoli i timeout di prontezza.

Una coppia minima di sonde è questa. Entrambi i comandi sono non testati e illustrativi, e host e porta sono segnaposto secondo la regola di redazione.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Comportamento documentato di `/health` di llama.cpp, dal README del server controllato il 20 ottobre 2026, non output catturato:

```text
Caricamento:  HTTP 503, il corpo riporta "Loading model"
Pronto:       HTTP 200, il corpo riporta {"status":"ok"}
```

## Gestione di più GPU {#controllo-multi-gpu}

**Ogni backend divide un modello tra le schede con una manopola diversa.** llama.cpp usa split frazionari, vLLM usa un grado di parallelismo intero, Ollama imposta il posizionamento sul daemon e Strata mantiene lo split specifico della distribuzione.

| Backend | Meccanismo multi-GPU |
|---|---|
| **Ollama** | Impostato sul daemon con `CUDA_VISIBLE_DEVICES` e `OLLAMA_*`, non dal broker |
| **vLLM** | `--tensor-parallel-size` (intero) e `--pipeline-parallel-size`, più `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` con frazioni `--tensor-split` e offload `--n-gpu-layers` |
| **Strata** | Due o tre schede dello stesso produttore condividono un modello. I flag di split esatti dipendono dalla distribuzione |

La divisione pratica è questa. vLLM vuole GPU intere e un grado di parallelismo, quindi due schede significano `--tensor-parallel-size 2`. llama.cpp accetta frazioni tramite `--tensor-split` e sposta un numero scelto di livelli con `--n-gpu-layers`, il che si adatta a schede non uniformi o a una combinazione scheda più CPU. La documentazione pubblica di Strata afferma che due o tre schede dello stesso produttore condividono un modello e non pubblica un flag di split in stile broker, quindi tratta la sua mappatura multi-GPU come specifica della distribuzione più che come una CLI confermata.

______

## Superficie compatibile OpenAI

**Tutti e quattro servono `POST /v1/chat/completions` tramite il broker**, in streaming e non streaming, con il modello upstream fissato all'id del modello del runtime. Oltre questa base condivisa, le superfici divergono.

| Backend | Endpoint esposti |
|---|---|
| **Ollama** | `/v1/chat/completions` compatibile OpenAI, più `/api/*` nativo. Chat e streaming |
| **vLLM** | La più ampia: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, `/v1/messages` di Anthropic |
| **llama.cpp** | Chat, completions ed embeddings OpenAI, `/v1/messages` di Anthropic, una rotta di rerank e JSON vincolato da schema |
| **Strata** | `/v1` compatibile OpenAI, `/v1/messages` di Anthropic e Responses di OpenAI `/v1/responses` |

**Un dettaglio di vLLM influisce sul routing.** vLLM ignora il campo `user` di OpenAI, come indicato nel [riferimento al serving online di vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Se ti affidi al routing sticky delle sessioni, guidalo con l'header di sessione del broker invece del valore `user`, dato che vLLM non rispetterà `user`.

**llama.cpp aggiunge output vincolato da schema.** Il suo server supporta vincoli di grammatica GBNF, quindi imponi una struttura JSON valida a livello di backend. Nota che la rotta nativa `/completion` non è compatibile OpenAI. Usa `/v1/completions` per i client OpenAI.

## Quantizzazione e formato dei pesi

**Il formato del modello decide quale backend consideri persino.** Tre dei quattro vivono nel mondo GGUF. vLLM è l'eccezione.

| Backend | Quantizzazione e formato dei pesi |
|---|---|
| **Ollama** | Archivio di modelli GGUF, quantizzazione scelta da `model:tag` come `q4_0` o `q8_0` |
| **vLLM** | Pesi in formato Hugging Face, FP16 e BF16 più AWQ, GPTQ e FP8, in base alla versione |
| **llama.cpp** | GGUF, F16 e quantizzato, con quantizzazione della cache KV selezionabile tramite `--cache-type-k` e `--cache-type-v` |
| **Strata** | GGUF, basato su llama.cpp e ggml, con varianti IQ3_S, Q2_0 e IQ2_XS |

*Il supporto alla quantizzazione di vLLM dipende dalla versione. Fissa qualsiasi affermazione su AWQ, GPTQ o FP8 alla tua versione di vLLM installata invece di presumere una matrice fissa.*

## La realtà della VRAM prima di impegnarti

**La dimensione del file dei pesi è un minimo, non un budget.** La dimensione di un file GGUF in GB decimali ti dice i pesi, non la memoria in esecuzione. Aggiungi la cache KV, che cresce con la lunghezza del contesto, più i buffer del runtime.

Per avere un'idea di scala su un modello da 27 miliardi di parametri, le tabelle pubblicate dei file GGUF mostrano un peso Qwen3.8 27B Q4_K_M a **17,44 GB** e un peso ISTA-DASLab GSQ-RCO IQ3_S a **11,8 GB**. Una scheda da 16 GiB contiene circa 17,18 miliardi di byte, quindi i pesi Q4_K_M non lasciano spazio prima della cache KV, mentre IQ3_S sì. Queste sono solo dimensioni dei pesi e non includono la memoria del runtime.

Non ricalcolare qui i budget completi. Le guide hardware fanno già i calcoli:

- [16 GB di VRAM bastano per un LLM locale?](/articles/is-16gb-vram-enough-local-llm/) per il caso da 16 GiB.
- [Guida a modello IA locale, GPU e contesto](/articles/local-ai-model-gpu-context-guide/) per abbinare la dimensione del modello a scheda e contesto.
- [Corso su server IA locale sicuro (in inglese)](https://simeononsecurity.com/local-ai-secure-server-course-start/) per la build end-to-end.

### Calcola lo spazio rimanente

Nell’esempio da **11,8 GB**, dividi 11,8 miliardi di byte per 1.073.741.824 per ottenere circa **10,99 GiB**. Se carichi tutti questi byte su un dispositivo da 16 GiB, restano circa **5,01 GiB** prima delle altre allocazioni. Se lo schermo e le altre attività occupano già 2 GiB, restano circa **3,01 GiB** per il contesto, i buffer di esecuzione e il margine di riserva.

Confronta il picco di utilizzo durante la richiesta più lunga prevista con la capacità disponibile. Una breve risposta in chat non verifica che la richiesta lunga rientri nella memoria.

## Strata e il caso del modello sovradimensionato

**Strata esiste per un solo compito: eseguire un modello molto più grande della GPU.** Il [progetto Strata](https://github.com/Niko1221/Strata) esegue Qwen3.8-Flash-Next, un modello mixture-of-experts da 125 miliardi di parametri, su un PC da gaming tenendo gli esperti usati di frequente sulla scheda e l'intero insieme di esperti nella RAM di sistema. Il progetto ha licenza MIT ed è basato su llama.cpp e ggml.

Un'esecuzione di terze parti pubblicata illustra la divisione della memoria. Su una RTX 4060 Ti con 16 GB di VRAM e 64 GB di RAM, la configurazione riportata ha caricato 46,84 GiB di pesi degli esperti e mantenuto 4.431 esperti residenti con 8,45 GiB di memoria GPU, usando IQ3_S a un contesto di 65.536. Quei numeri descrivono una singola esecuzione riportata su un modello mixture-of-experts. Non generalizzarli a un modello denso da 7B o 27B. L'[articolo sul coding locale con Strata e OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) copre questa configurazione in dettaglio.

**Tratta i dettagli del ciclo di vita di Strata come gestiti dal broker.** La sua documentazione pubblica descrive l'app su localhost e le superfici OpenAI, Anthropic e Responses, ma non pubblica un percorso di salute in stile broker, un meccanismo di arresto per inattività o flag multi-GPU esatti. Lascia che il broker gestisca avvio e arresto, e verifica qualsiasi comportamento nativo di inattività o split rispetto alla tua versione installata.

______

## Quale motore di inferenza scegliere {#quale-backend-dietro-il-tuo-broker}

**Abbina il backend al formato del modello, alla GPU e alla concorrenza che prevedi.** Le regole sotto corrispondono direttamente alle differenze sopra.

- **Scegli Ollama quando vuoi zero gestione del processo da parte del broker e scarico nativo per inattività.** È l'unico backend che il broker non genera. Carica in modo lazy a ogni richiesta, scarica su `keep_alive` e offre una vera vista di residenza senza caricamento tramite `/api/ps`.
- **Scegli vLLM quando ti servono throughput concorrente e la superficie OpenAI più ampia su un singolo modello.** Aspettati una prima richiesta lenta mentre carica all'avvio, dimensiona generosamente i timeout di prontezza e guida il routing sticky con l'header di sessione del broker, dato che vLLM ignora `user`.
- **Scegli llama.cpp quando vuoi flessibilità GGUF su hardware vincolato o misto.** Offload per livello, split GPU frazionari, quantizzazione della cache KV, JSON vincolato da GBNF e superfici sia OpenAI sia Anthropic. Ricorda la finestra 503 su `/health` durante il caricamento.
- **Scegli Strata quando l'obiettivo è un modello mixture-of-experts molto più grande della GPU.** Tiene gli esperti caldi sulla scheda e il resto in RAM. Lascia che il broker gestisca il processo e tratta i dettagli di inattività, salute e split come specifici della distribuzione.

| Se vuoi | Inizia con |
|---|---|
| **Nessuna gestione manuale del processo e scarico nativo** | Ollama |
| **Alta concorrenza e la superficie API più ampia** | vLLM |
| **Offload a grana fine su una GPU piccola o mista** | llama.cpp |
| **Un modello MoE da oltre 100B su una singola scheda consumer** | Strata |

## Raggruppare più motori dietro il servizio intermediario {#metti-uno-qualsiasi-di-essi-dietro-un-pool}

**Quando un singolo nome pubblico di modello richiede capacità o failover, raggruppa diversi backend in un pool del broker.** Il routing sticky mantiene una conversazione calda su un membro del pool per la località della cache KV, e il failover riprova con un altro membro in caso di errore prima del primo byte di uno stream. Il failover non passa mai silenziosamente a un modello diverso. Un membro scomparso viene contrassegnato come fallito dal controllo di salute senza caricamento invece di essere generato per rispondere.

Qui il broker guadagna il suo posto. L'agente mantiene un endpoint e un nome di modello mentre il livello dei backend scala, si svuota e si riprende sotto.

## Passi successivi

- Leggi [Un endpoint per ogni modello: costruire un broker IA compatibile OpenAI (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) per il livello che instrada a questi backend.
- Leggi [Routing automatico tra IA locale e cloud in un unico mix (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) per combinare backend locali e modelli ospitati.
- Leggi il master della serie, [Hermes Agent e IA locale: un flusso di lavoro agentico con broker (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), per l'intero stack.
- Dimensiona l'hardware con la [Guida a modello IA locale, GPU e contesto](/articles/local-ai-model-gpu-context-guide/) prima di impegnarti su un modello.

Continua con [Lezione 3: il broker compatibile OpenAI (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
