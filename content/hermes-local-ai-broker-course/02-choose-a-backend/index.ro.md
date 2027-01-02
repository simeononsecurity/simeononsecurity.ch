---
title: "Lecția 2: Ollama, vLLM, llama.cpp și Strata: alegerea unui backend local de inferență în 2026"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Comparați Ollama, vLLM, llama.cpp și Strata ca backend de inferență în spatele unui broker compatibil OpenAI. Ciclul de încărcare, verificările de sănătate, multi-GPU și un tabel de decizie pentru 2026."
genre: ["IA locală", "IA auto-găzduită", "Instrumente pentru dezvoltatori", "Infrastructură IA"]
tags: ["comparație între Ollama și vLLM", "comparație între llama.cpp și Ollama", "comparație între vLLM și llama.cpp", "motor de inferență strata", "backend local de inferență", "backend compatibil openai", "backend broker ia", "llm auto-găzduit", "runtime llm local", "ciclul de viață al încărcării modelului", "keep_alive ollama", "paralelism tensorial în vLLM", "împărțirea tensorilor în llama.cpp", "n-gpu-layers", "cuantizare gguf", "awq gptq fp8", "cuantizare cache kv", "sănătate llama-server", "verificare de sănătate fără încărcare", "api ps ollama", "broker independent de backend", "rutare sticky", "descărcare la timeout de inactivitate", "inferență multi gpu", "descărcare mixture of experts", "qwen3.8", "16gb vram", "agent local de codare", "hermes agent", "flux de lucru agentic brokerizat"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "O ilustrație care compară patru backenduri locale de inferență care alimentează un broker compatibil OpenAI, pe un fundal întunecat."
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "tensor parallel vllm", "tensor split llama.cpp", "vllm vs llama.cpp"]
---
[Reveniți la cursul Hermes Agent și IA locală (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Backendul este runtime-ul care încarcă ponderile modelului și răspunde cu tokeni.** Într-o configurație brokerizată, agenții nu vorbesc niciodată direct cu el. Ei ajung la un broker compatibil OpenAI, iar brokerul redirecționează fiecare cerere către unul dintre mai multe backenduri de pe un host GPU. Această pagină compară cele patru backenduri care merită rulate acolo în 2026: **Ollama**, **vLLM**, **llama.cpp** și **Strata**.

**Întrebarea la care răspunde acest text este îngustă.** Nu „care runtime este cel mai bun” în abstract, ci „care runtime stă în spatele brokerului meu pentru un anumit GPU și volum de lucru”. Data evaluării este 21 octombrie 2026, față de documentația runtime-urilor verificată la 20 octombrie 2026. Dimensionarea hardware se află în ghiduri separate, legate mai jos. Acest articol rămâne la stratul de backend.

## Concluzii cheie

- **Ollama este singurul backend pe care brokerul nu îl generează niciodată.** Încarcă leneș la fiecare cerere și descarcă la `keep_alive` și este singurul cu o vedere reală a rezidenței fără încărcare.
- **vLLM oferă cea mai largă suprafață OpenAI și cel mai mare debit concurent**, cu costul unei încărcări lente la pornirea procesului și al configurării tensor-parallel.
- **llama.cpp oferă cea mai mare flexibilitate GGUF pe hardware constrâns**, cu descărcare pe GPU per strat, divizări fracționare și cuantizarea cache-ului KV.
- **Strata vizează un model mixture-of-experts mult mai mare decât GPU-ul**, păstrând experții fierbinți pe placă și restul în RAM-ul sistemului.
- **Brokerul, nu backendul, deține de obicei ciclul de viață al procesului** pentru vLLM, llama.cpp și Strata, așa că eliberarea la inactivitate înseamnă că brokerul oprește procesul.

**Cerințe preliminare:** un host GPU, un broker compatibil OpenAI funcțional în fața lui și familiaritate cu rularea unui model local. Citiți mai întâi ghidurile hardware dacă nu ați dimensionat VRAM-ul pentru modelul țintă.

**Timp și dificultate:** Intermediar. Citirea și alegerea unui backend durează aproximativ cincisprezece minute. Instalarea și reglarea runtime-ului ales durează mai mult și depinde de dimensiunea modelului.

## Unde se execută inferența {#unde-se-află-backendul}

Acest articol face parte din seria **Hermes Agent plus IA locală: un flux de lucru agentic brokerizat**. Stratificarea merge într-o singură direcție:

- **Agenții** trimit cereri de chat în stil OpenAI.
- **O margine privată Tailscale** transportă aceste cereri în interiorul tailnetului. Tiparul de margine publică este în afara domeniului aici.
- **Un broker compatibil OpenAI** autentifică, rutează după numele modelului și gestionează procesele backend.
- **Backendurile** încarcă ponderile și generează tokeni. Acest articol acoperă backendurile.

Brokerul expune un endpoint și un spațiu de nume de modele. În spatele lui, fiecare backend se comportă diferit când i se cere să încarce, să descarce, să raporteze starea de sănătate, să se dividă între GPU-uri și să servească suprafața OpenAI. Aceste diferențe decid ce runtime atașați la ce model.

______

## Cele patru motoare de inferență {#cele-patru-backenduri-dintr-o-privire}

**Alegeți backendul după formatul modelului și nevoile de ciclu de viață, nu după loialitatea față de marcă.** Fiecare este compatibil OpenAI pe calea brokerului, așa că agentul vede același API indiferent de ce rulează dedesubt.

| Backend | Rol în spatele brokerului |
|---|---|
| **Ollama** | Zero gestionare a procesului de către broker, încărcare leneșă și descărcare la inactivitate native, depozit de modele GGUF |
| **vLLM** | Debit concurent maxim și cea mai largă suprafață OpenAI pe un singur model |
| **llama.cpp** | Flexibilitate GGUF pe hardware constrâns sau mixt, descărcare fină pe GPU |
| **Strata** | Un model mixture-of-experts mult mai mare decât GPU-ul, cu descărcare în RAM-ul sistemului |

*Pentru majoritatea configurațiilor de agent cu un singur utilizator pe un GPU de consum, Ollama sau llama.cpp este punctul de plecare. Apelați la vLLM când concurența contează și la Strata când modelul este mult mai mare decât placa.*

## Cum gestionează serviciul intermediar motoarele {#cum-conduce-brokerul-fiecare-backend}

**Ciclul de viață al încărcării este prima diferență reală.** Ollama își gestionează propria rezidență a modelului. Celelalte trei încarcă un model la pornirea procesului, așa că un broker le pornește la prima cerere și le oprește când sunt inactive.

| Backend | Încărcarea modelului și ciclul de viață |
|---|---|
| **Ollama** | Încărcare leneșă nativă la prima cerere. Brokerul nu îl generează niciodată. Descărcarea rulează pe `keep_alive` |
| **vLLM** | Încarcă un model la pornirea procesului. Brokerul pornește procesul la prima cerere, îl oprește când este inactiv |
| **llama.cpp** | Încarcă un GGUF la pornirea procesului. Brokerul pornește și oprește procesul `llama-server` |
| **Strata** | Încărcare la pornirea procesului. Brokerul gestionează pornirea și oprirea. Comportamentul nativ la inactivitate nu este documentat |

Încărcarea leneșă a Ollama urmează [API-ul Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), unde `keep_alive` are implicit `5m`, iar valoarea `0` descarcă modelul imediat. Brokerul conduce acest lucru nativ, în loc să omoare un proces. Pentru vLLM, llama.cpp și Strata, „descărcare la inactivitate” înseamnă că brokerul oprește procesul copil la baleiajul de inactivitate, eliberând VRAM-ul pe care procesul îl deținea.

**O precizare despre comportamentul vLLM la inactivitate.** vLLM expune endpointuri native de mod sleep pentru a elibera și reîncărca memoria motorului fără o repornire completă. Un broker care oprește procesul nu folosește aceste endpointuri. Limitați orice afirmație „inactivitatea eliberează VRAM” pentru vLLM la comportamentul de oprire a procesului, dacă brokerul nu conduce modul sleep.

______

## Verificări de sănătate fără încărcare

**O sondă de sănătate ar trebui să vă spună că un model este viu fără a forța o încărcare la rece.** Doar Ollama oferă o sondă decuplată de încărcare. Runtime-urile gestionate de broker sunt verificate pentru viu în timp ce procesul lor rulează, iar un backend descărcat raportează că nu este încărcat, în loc să fie generat pentru a răspunde la un ping.

| Backend | Sondă de viu fără încărcarea modelului |
|---|---|
| **Ollama** | `GET /api/tags` listează modelele fără încărcare. Rezidența apare prin `GET /api/ps` |
| **vLLM** | `GET /health` în timp ce procesul rulează. Descărcat apare ca neîncărcat, fără generare |
| **llama.cpp** | `GET /health` returnează 503 în timpul încărcării și 200 când este gata. Verificat doar în timp ce rulează |
| **Strata** | O rută de sănătate implicită răspunde 200 în timp ce rulează procesul deținut de broker |

`GET /api/ps` al Ollama este remarcabil. Raportează ce este rezident în VRAM și RAM chiar acum, o vedere pe care celelalte trei nu o oferă fără încărcare.

**Tratați `/health` al llama.cpp ca o poartă de pregătire, nu ca un simplu ping de viu.** [README-ul serverului](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) documentează un răspuns 503 care raportează „Loading model” în timpul încărcării ponderilor și un răspuns 200 care raportează `{"status":"ok"}` odată gata. Țineți cont de fereastra 503 când reglați timeouturile de pregătire.

O pereche minimă de sonde arată astfel. Ambele comenzi sunt netestate și ilustrative, iar hostul și portul sunt substituenți conform regulii de redactare.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Comportamentul documentat al `/health` la llama.cpp, din README-ul serverului verificat la 20 octombrie 2026, nu ieșire capturată:

```text
Încărcare:  HTTP 503, corpul raportează "Loading model"
Gata:       HTTP 200, corpul raportează {"status":"ok"}
```

## Gestionarea mai multor GPU-uri {#control-multi-gpu}

**Fiecare backend împarte un model între plăci cu un alt buton.** llama.cpp folosește divizări fracționare, vLLM folosește un grad paralel întreg, Ollama setează plasarea pe daemon, iar Strata păstrează divizarea specifică implementării.

| Backend | Mecanism multi-GPU |
|---|---|
| **Ollama** | Setat pe daemon cu `CUDA_VISIBLE_DEVICES` și `OLLAMA_*`, nu de broker |
| **vLLM** | `--tensor-parallel-size` (întreg) și `--pipeline-parallel-size`, plus `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` cu fracții `--tensor-split` și descărcare `--n-gpu-layers` |
| **Strata** | Două sau trei plăci de același tip partajează un model. Fanioanele exacte de divizare sunt specifice implementării |

Divizarea practică este următoarea. vLLM vrea GPU-uri întregi și un grad paralel, așa că două plăci înseamnă `--tensor-parallel-size 2`. llama.cpp acceptă fracții prin `--tensor-split` și descarcă un număr ales de straturi cu `--n-gpu-layers`, ceea ce se potrivește plăcilor neuniforme sau unui mix placă plus CPU. Documentația publică a Strata afirmă că două sau trei plăci de același tip partajează un model și nu publică un fanion de divizare în stil broker, așa că tratați maparea sa multi-GPU ca specifică implementării, nu ca un CLI confirmat.

______

## Suprafața compatibilă OpenAI

**Toate patru servesc `POST /v1/chat/completions` prin broker**, cu streaming și fără, cu modelul upstream fixat la id-ul de model al runtime-ului. Dincolo de acest nivel comun, suprafețele diverg.

| Backend | Endpointuri expuse |
|---|---|
| **Ollama** | `/v1/chat/completions` compatibil OpenAI, plus `/api/*` nativ. Chat și streaming |
| **vLLM** | Cea mai largă: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, Anthropic `/v1/messages` |
| **llama.cpp** | Chat, completions și embeddings OpenAI, Anthropic `/v1/messages`, o rută de rerank și JSON constrâns de schemă |
| **Strata** | `/v1` compatibil OpenAI, Anthropic `/v1/messages` și OpenAI Responses `/v1/responses` |

**Un detaliu vLLM afectează rutarea.** vLLM ignoră câmpul `user` al OpenAI, după cum se menționează în [referința de servire online vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Dacă vă bazați pe rutarea cu sesiune sticky, conduceți-o cu antetul de sesiune propriu al brokerului, nu cu valoarea `user`, deoarece vLLM nu va respecta `user`.

**llama.cpp adaugă rezultate constrânse de schemă.** Serverul său acceptă constrângeri de gramatică GBNF, așa că forțați o structură JSON validă la backend. Rețineți că ruta nativă `/completion` nu este compatibilă OpenAI. Folosiți `/v1/completions` pentru clienții OpenAI.

## Cuantizare și formatul ponderilor

**Formatul modelului decide ce backend luați în considerare.** Trei dintre cele patru trăiesc în lumea GGUF. vLLM este excepția.

| Backend | Cuantizare și formatul ponderilor |
|---|---|
| **Ollama** | Depozit de modele GGUF, cuantizarea aleasă prin `model:tag`, precum `q4_0` sau `q8_0` |
| **vLLM** | Ponderi în format Hugging Face, FP16 și BF16 plus AWQ, GPTQ și FP8, în funcție de versiune |
| **llama.cpp** | GGUF, F16 și cuantizat, cu cuantizare selectabilă a cache-ului KV prin `--cache-type-k` și `--cache-type-v` |
| **Strata** | GGUF, construit pe llama.cpp și ggml, cu variante IQ3_S, Q2_0 și IQ2_XS |

*Suportul de cuantizare vLLM depinde de versiune. Atașați orice afirmație despre AWQ, GPTQ sau FP8 la versiunea vLLM instalată, în loc să presupuneți o matrice fixă.*

## Realitatea VRAM înainte de a vă angaja

**Dimensiunea fișierului de ponderi este un minim, nu un buget.** Dimensiunea unui fișier GGUF în GB zecimal vă spune ponderile, nu memoria de rulare. Adăugați cache-ul KV, care crește cu lungimea contextului, plus bufferele de runtime.

Pentru o idee despre scară la un model din clasa 27B, tabelele publicate de fișiere GGUF arată o pondere Qwen3.8 27B Q4_K_M la **17,44 GB** și o pondere ISTA-DASLab GSQ-RCO IQ3_S la **11,8 GB**. O placă de 16 GiB ține aproximativ 17,18 miliarde de octeți, așa că ponderile Q4_K_M nu lasă loc înainte de cache-ul KV, în timp ce IQ3_S lasă. Acestea sunt doar dimensiuni ale ponderilor și nu includ memoria de runtime.

Nu rederivați bugetele complete aici. Ghidurile hardware fac deja aritmetica:

- [Sunt 16 GB de VRAM suficienți pentru un LLM local?](/articles/is-16gb-vram-enough-local-llm/) pentru cazul de 16 GiB.
- [Ghid de modele, GPU și context pentru IA locală](/articles/local-ai-model-gpu-context-guide/) pentru potrivirea dimensiunii modelului cu placa și contextul.
- [Cursul de server securizat pentru IA locală (în engleză)](https://simeononsecurity.com/local-ai-secure-server-course-start/) pentru construcția de la un capăt la altul.

### Calculează spațiul rămas

În exemplul de **11,8 GB**, împarte 11,8 miliarde de octeți la 1.073.741.824 pentru a obține aproximativ **10,99 GiB**. Dacă încarci toți acești octeți pe un dispozitiv de 16 GiB, rămân aproximativ **5,01 GiB** înaintea altor alocări. Dacă afișajul și celelalte sarcini ocupă deja 2 GiB, rămân aproximativ **3,01 GiB** pentru context, bufferele de execuție și rezerva de memorie.

Compară consumul maxim din timpul celei mai lungi cereri planificate cu memoria disponibilă. Un răspuns scurt în chat nu confirmă că cererea lungă încape în memorie.

## Strata și cazul modelului supradimensionat

**Strata există pentru o singură sarcină: să ruleze un model mult mai mare decât GPU-ul.** [Proiectul Strata](https://github.com/Niko1221/Strata) rulează Qwen3.8-Flash-Next, un model mixture-of-experts cu 125 de miliarde de parametri, pe un PC de gaming, păstrând experții folosiți frecvent pe placă și setul complet de experți în RAM-ul sistemului. Proiectul este licențiat MIT și construit pe llama.cpp și ggml.

O rulare terță publicată ilustrează împărțirea memoriei. Pe un RTX 4060 Ti cu 16 GB VRAM și 64 GB RAM, configurația raportată a încărcat 46,84 GiB de ponderi de experți și a ținut 4.431 de experți rezidenți la 8,45 GiB de memorie GPU, folosind IQ3_S la un context de 65.536. Aceste cifre descriu o singură rulare raportată pe un model mixture-of-experts. Nu le generalizați la un model dens de 7B sau 27B. [Articolul despre codare locală cu Strata și OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) acoperă pe deplin această configurație.

**Tratați specificurile ciclului de viață al Strata ca gestionate de broker.** Documentația sa publică descrie aplicația pe localhost și suprafețele OpenAI, Anthropic și Responses, dar nu publică o cale de sănătate în stil broker, un mecanism de oprire la inactivitate sau fanioane multi-GPU exacte. Lăsați brokerul să dețină pornirea și oprirea și verificați orice comportament nativ de inactivitate sau divizare față de versiunea instalată.

______

## Ce motor de inferență să alegi {#ce-backend-în-spatele-brokerului}

**Potriviți backendul cu formatul modelului, GPU-ul și concurența așteptată.** Regulile de mai jos se mapează direct pe diferențele de mai sus.

- **Alegeți Ollama când doriți zero gestionare a procesului de către broker și descărcare la inactivitate nativă.** Este singurul backend pe care brokerul nu îl generează. Încarcă leneș la fiecare cerere, descarcă la `keep_alive` și oferă o vedere reală a rezidenței fără încărcare prin `/api/ps`.
- **Alegeți vLLM când aveți nevoie de debit concurent și de cea mai largă suprafață OpenAI pe un singur model.** Așteptați-vă la o primă cerere lentă în timp ce se încarcă la pornire, dimensionați generos timeouturile de pregătire și conduceți rutarea sticky cu antetul de sesiune al brokerului, deoarece vLLM ignoră `user`.
- **Alegeți llama.cpp când doriți flexibilitate GGUF pe hardware constrâns sau mixt.** Descărcare per strat, divizări fracționare pe GPU, cuantizarea cache-ului KV, JSON constrâns GBNF și suprafețele OpenAI și Anthropic. Amintiți-vă de fereastra 503 pe `/health` în timpul încărcării.
- **Alegeți Strata când scopul este un model mixture-of-experts mult mai mare decât GPU-ul.** Ține experții fierbinți pe placă și restul în RAM. Lăsați brokerul să gestioneze procesul și tratați detaliile de inactivitate, sănătate și divizare ca specifice implementării.

| Dacă doriți | Începeți cu |
|---|---|
| **Fără supravegherea proceselor și descărcare nativă** | Ollama |
| **Concurență ridicată și cea mai largă suprafață API** | vLLM |
| **Descărcare fină pe un GPU mic sau mixt** | llama.cpp |
| **Un model MoE de peste 100B pe o singură placă de consum** | Strata |

## Grupează motoarele în spatele serviciului intermediar {#puneți-oricare-dintre-ele-într-un-pool}

**Când un singur nume public de model are nevoie de capacitate sau failover, grupați mai multe backenduri într-un pool de broker.** Rutarea sticky menține o conversație caldă pe un membru al pool-ului pentru localitatea KV, iar failover-ul reîncearcă alt membru la eroare înainte de primul octet al unui stream. Failover-ul nu comută niciodată în tăcere la un model diferit. Un membru dispărut este marcat eșuat de verificarea de sănătate fără încărcare, în loc să fie generat pentru a răspunde.

Aici brokerul își merită locul. Agentul păstrează un endpoint și un nume de model, în timp ce stratul de backend scalează, se golește și se recuperează dedesubt.

## Pașii următori

- Citiți [Un endpoint pentru fiecare model: construirea unui broker de IA compatibil OpenAI (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) pentru stratul care rutează către aceste backenduri.
- Citiți [Rutarea automată a IA locale și cloud într-un singur mix (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) pentru combinarea backendurilor locale cu modele găzduite.
- Citiți documentul principal al seriei, [Hermes Agent plus IA locală: un flux de lucru agentic brokerizat (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), pentru stiva completă.
- Dimensionați-vă hardware-ul cu [Ghidul de modele, GPU și context pentru IA locală](/articles/local-ai-model-gpu-context-guide/) înainte de a alege un model.

Continuați cu [Lecția 3: Brokerul compatibil OpenAI (în engleză)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
