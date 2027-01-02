---
title: "Les 2: Ollama, vLLM, llama.cpp en Strata: een lokale inferentiebackend kiezen in 2026"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Vergelijk Ollama, vLLM, llama.cpp en Strata als de inferentiebackend achter een OpenAI-compatibele broker. Laadlevenscyclus, gezondheidscontroles, multi-GPU en een beslissingstabel voor 2026."
genre: ["Lokale AI", "Zelfgehoste AI", "Ontwikkelaarstools", "AI-infrastructuur"]
tags: ["vergelijking van Ollama met vLLM", "vergelijking van llama.cpp met Ollama", "vergelijking van vLLM met llama.cpp", "Strata voor lokale inferentie", "lokale inferentiebackend", "openai-compatibele backend", "inferentieserver achter de AI-broker", "zelfgehoste llm", "lokale llm-runtime", "model-laadlevenscyclus", "keep_alive ollama", "tensorparallellisme in vLLM", "tensorverdeling in llama.cpp", "n-gpu-layers", "gguf-quantisatie", "awq gptq fp8", "kv-cache-quantisatie", "statuscontrole van llama-server", "health check zonder laden", "api ps ollama", "backend-agnostische broker", "vaste route per sessie", "idle timeout ontladen", "multi-gpu-inferentie", "expertgewichten naar CPU-geheugen verplaatsen", "qwen3.8", "16 GB videogeheugen", "lokale codeeragent", "hermes agent", "gebrokerde agentic workflow"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Een illustratie die vier lokale inferentiebackends vergelijkt die één OpenAI-compatibele broker voeden op een donkere achtergrond."
coverCaption: ""
archive-tags: ["ai-broker-backend", "llama-server health", "llama.cpp vs ollama", "mixture of experts offload", "ollama vs vllm", "sticky routing", "strata inference engine", "tensor parallel vllm", "tensor split llama.cpp", "vllm vs llama.cpp"]
---
[Terug naar de cursus Hermes Agent en lokale AI (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**De backend is de runtime die uw modelgewichten laadt en tokens beantwoordt.** In een gebrokerde opstelling praten uw agents er nooit rechtstreeks mee. Ze bereiken een OpenAI-compatibele broker, en de broker stuurt elk verzoek door naar een van meerdere backends op een GPU-host. Deze pagina vergelijkt de vier backends die in 2026 de moeite waard zijn om daar te draaien: **Ollama**, **vLLM**, **llama.cpp** en **Strata**.

**De vraag die hier wordt beantwoord is smal.** Niet "welke runtime is de beste" in het algemeen, maar "welke runtime gaat achter mijn broker voor een gegeven GPU en werklast". De evaluatiedatum is 21 oktober 2026, tegen runtime-documentatie die is geverifieerd op 20 oktober 2026. Hardware-afstemming staat in aparte gidsen, hieronder gelinkt. Dit artikel blijft bij de backendlaag.

## Belangrijkste punten

- **Ollama is de enige backend die de broker nooit start.** Het laadt lui per verzoek en ontlaadt op `keep_alive`, en het is de enige met een echte residentieweergave zonder laden.
- **vLLM biedt het breedste OpenAI-oppervlak en de hoogste gelijktijdige doorvoer**, tegen de prijs van een langzame processtart en tensor-parallelle installatie.
- **llama.cpp geeft de meeste GGUF-flexibiliteit op beperkte hardware**, met GPU-offload per laag, fractionele splitsingen en KV-cache-quantisatie.
- **Strata richt zich op een mixture-of-experts-model dat veel groter is dan de GPU**, met hete experts op de kaart en de rest in systeem-RAM.
- **De broker, niet de backend, bezit meestal de proceslevenscyclus** voor vLLM, llama.cpp en Strata, dus inactief vrijgeven betekent dat de broker het proces stopt.

**Vereisten:** een GPU-host, een werkende OpenAI-compatibele broker ervoor, en bekendheid met het draaien van één lokaal model. Lees eerst de hardwaregidsen als u geen VRAM hebt afgestemd op uw doelmodel.

**Tijd en moeilijkheid:** gevorderd. Lezen en een backend kiezen kost ongeveer vijftien minuten. Het installeren en afstemmen van de gekozen runtime duurt langer en hangt af van de modelgrootte.

## Waar de inferentie plaatsvindt {#waar-de-backend-zit}

Dit artikel maakt deel uit van de reeks **Hermes Agent plus lokale AI: een gebrokerde agentic workflow**. De gelaagdheid loopt in één richting:

- **Agents** sturen chatverzoeken in OpenAI-stijl.
- **Een private Tailscale-edge** draagt die verzoeken binnen uw tailnet. Het patroon met een openbare edge valt hier buiten.
- **Een OpenAI-compatibele broker** authenticeert, routeert op modelnaam en beheert backendprocessen.
- **Backends** laden gewichten en genereren tokens. Dit artikel behandelt de backends.

De broker stelt één eindpunt en één modelnaamruimte beschikbaar. Daarachter gedraagt elke backend zich anders wanneer hem wordt gevraagd te laden, te ontladen, gezondheid te rapporteren, over GPU's te splitsen en het OpenAI-oppervlak te bedienen. Die verschillen bepalen welke runtime u aan welk model koppelt.

______

## Vier inferentieservers op een rij {#de-vier-backends-in-één-oogopslag}

**Kies de backend op modelformaat en levenscyclusbehoeften, niet op merktrouw.** Elk is OpenAI-compatibel op het brokerpad, dus de agent ziet dezelfde API ongeacht wat eronder draait.

| Backend | Rol achter de broker |
|---|---|
| **Ollama** | Geen procesbeheer door de broker, native lui laden en ontladen bij inactiviteit, GGUF-modelopslag |
| **vLLM** | Maximale gelijktijdige doorvoer en het breedste OpenAI-oppervlak op één model |
| **llama.cpp** | GGUF-flexibiliteit op beperkte of gemengde hardware, fijnmazige GPU-offload |
| **Strata** | Een mixture-of-experts-model dat veel groter is dan de GPU, met offload naar systeem-RAM |

*Voor de meeste opstellingen met één gebruiker op één consumenten-GPU is Ollama of llama.cpp het startpunt. Pak vLLM erbij wanneer gelijktijdigheid telt en Strata wanneer het model veel groter is dan de kaart.*

## Hoe de bemiddelingsdienst de inferentieservers aanstuurt {#hoe-de-broker-elke-backend-aanstuurt}

**De laadlevenscyclus is het eerste echte verschil.** Ollama beheert zijn eigen modelresidentie. De andere drie laden één model bij processtart, dus een broker start ze bij het eerste verzoek en stopt ze bij inactiviteit.

| Backend | Model laden en levenscyclus |
|---|---|
| **Ollama** | Native lui laden bij het eerste verzoek. De broker start het nooit. Ontladen loopt op `keep_alive` |
| **vLLM** | Laadt één model bij processtart. De broker start het proces bij het eerste verzoek en stopt het bij inactiviteit |
| **llama.cpp** | Laadt één GGUF bij processtart. De broker start en stopt het `llama-server`-proces |
| **Strata** | Laden bij processtart. De broker beheert het starten en stoppen. Native inactiefgedrag is niet gedocumenteerd |

Het luie laden van Ollama volgt de [API-handleiding van Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), waar `keep_alive` standaard `5m` is en een waarde van `0` het model meteen ontlaadt. De broker stuurt dit native aan in plaats van een proces te doden. Voor vLLM, llama.cpp en Strata betekent "ontladen bij inactiviteit" dat de broker het kindproces stopt tijdens zijn inactieve veeg, waardoor de VRAM vrijkomt die het proces vasthield.

**Eén voorbehoud bij het inactiefgedrag van vLLM.** vLLM biedt native sleep-mode-eindpunten om enginegeheugen vrij te geven en opnieuw te laden zonder volledige herstart. Een broker die het proces stopt, gebruikt die eindpunten niet. Beperk elke bewering dat "inactiviteit VRAM vrijgeeft" voor vLLM tot het stoppengedrag van het proces, tenzij uw broker de slaapmodus aanstuurt.

______

## Gezondheidscontroles zonder laden

**Een gezondheidssonde hoort u te vertellen dat een model leeft zonder een koude lading af te dwingen.** Alleen Ollama biedt een sonde die losstaat van laden. De door de broker beheerde runtimes worden gecontroleerd op levendigheid terwijl hun proces draait, en een niet-geladen backend rapporteert als niet geladen in plaats van te worden gestart om een ping te beantwoorden.

| Backend | Levendigheidssonde zonder een model te laden |
|---|---|
| **Ollama** | `GET /api/tags` somt modellen op zonder te laden. Residentie verschijnt via `GET /api/ps` |
| **vLLM** | `GET /health` terwijl het proces draait. Niet geladen toont als niet geladen, zonder start |
| **llama.cpp** | `GET /health` geeft 503 tijdens laden en 200 wanneer klaar. Alleen gecontroleerd terwijl het draait |
| **Strata** | Een standaard gezondheidsroute antwoordt met 200 terwijl het door de broker beheerde proces draait |

Ollama's `GET /api/ps` springt eruit. Het rapporteert wat nu in VRAM en RAM resident is, een weergave die de andere drie niet geven zonder te laden.

**Behandel llama.cpp `/health` als een gereedheidspoort, niet als een pure levendigheidsping.** De [README van de llama.cpp-server](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) documenteert een 503-antwoord dat "Loading model" rapporteert tijdens het laden van gewichten en een 200-antwoord dat `{"status":"ok"}` rapporteert zodra klaar. Houd rekening met het 503-venster wanneer u gereedheidstime-outs afstemt.

Een minimaal sonderingspaar ziet er zo uit. Beide commando's zijn ongetest en illustratief, en host en poort zijn plaatshouders volgens de redactieregel.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Gedocumenteerd gedrag van llama.cpp `/health`, uit de server-README die is gecontroleerd op 20 oktober 2026, geen vastgelegde uitvoer:

```text
Bezig met laden: HTTP 503, antwoordtekst "Loading model"
Gereed: HTTP 200, antwoordtekst {"status":"ok"}
```

## Meerdere GPU’s aansturen {#multi-gpu-besturing}

**Elke backend splitst een model over kaarten met een andere knop.** llama.cpp gebruikt fractionele splitsingen, vLLM gebruikt een geheel paralleliteitsniveau, Ollama stelt plaatsing in op de daemon, en Strata houdt de splitsing implementatiespecifiek.

| Backend | Multi-GPU-mechanisme |
|---|---|
| **Ollama** | Ingesteld op de daemon met `CUDA_VISIBLE_DEVICES` en `OLLAMA_*`, niet door de broker |
| **vLLM** | `--tensor-parallel-size` (geheel getal) en `--pipeline-parallel-size`, plus `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` met `--tensor-split`-fracties en `--n-gpu-layers`-offload |
| **Strata** | Twee of drie kaarten van hetzelfde merk delen een model. Exacte splitsingsvlaggen zijn implementatiespecifiek |

De praktische splitsing is deze. vLLM wil hele GPU's en een paralleliteitsniveau, dus twee kaarten betekent `--tensor-parallel-size 2`. llama.cpp accepteert fracties via `--tensor-split` en laadt een gekozen aantal lagen af met `--n-gpu-layers`, wat past bij ongelijke kaarten of een combinatie van kaart en CPU. De openbare documentatie van Strata stelt dat twee of drie kaarten van één merk een model delen en publiceert geen splitsingsvlag in brokerstijl, dus behandel zijn multi-GPU-toewijzing als implementatiespecifiek in plaats van als een bevestigde CLI.

______

## OpenAI-compatibel oppervlak

**Alle vier bedienen `POST /v1/chat/completions` via de broker**, streamend en niet-streamend, met het upstreammodel vastgezet op de model-id van de runtime. Voorbij deze gedeelde basis lopen de oppervlakken uiteen.

| Backend | Beschikbare eindpunten |
|---|---|
| **Ollama** | `/v1/chat/completions` OpenAI-compatibel, plus native `/api/*`. Chat en streaming |
| **vLLM** | Breedst: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, Anthropic `/v1/messages` |
| **llama.cpp** | OpenAI-chat, completions en embeddings, Anthropic `/v1/messages`, een rerank-route en schema-beperkte JSON |
| **Strata** | `/v1` OpenAI-compatibel, Anthropic `/v1/messages` en OpenAI Responses `/v1/responses` |

**Eén vLLM-detail beïnvloedt routering.** vLLM negeert het OpenAI-veld `user`, zoals opgemerkt in de [referentiegids voor online serving van vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Als u vertrouwt op sticky-session-routering, stuur die dan aan met de eigen sessiekop van de broker in plaats van met de waarde `user`, omdat vLLM `user` niet honoreert.

**llama.cpp voegt schema-beperkte uitvoer toe.** De server ondersteunt GBNF-grammaticabeperkingen, zodat u een geldige JSON-structuur op de backend afdwingt. Let op: de native `/completion`-route is niet OpenAI-compatibel. Gebruik `/v1/completions` voor OpenAI-clients.

## Quantisatie en gewichtsformaat

**Het modelformaat bepaalt welke backend u überhaupt overweegt.** Drie van de vier leven in de GGUF-wereld. vLLM is de uitzondering.

| Backend | Quantisatie en gewichtsformaat |
|---|---|
| **Ollama** | GGUF-modelopslag, quant gekozen via `model:tag` zoals `q4_0` of `q8_0` |
| **vLLM** | Gewichten in Hugging Face-formaat, FP16 en BF16 plus AWQ, GPTQ en FP8, versieafhankelijk |
| **llama.cpp** | GGUF, F16 en gequantiseerd, met kiesbare KV-cache-quant via `--cache-type-k` en `--cache-type-v` |
| **Strata** | GGUF, gebouwd op llama.cpp en ggml, met IQ3_S-, Q2_0- en IQ2_XS-varianten |

*De quantisatieondersteuning van vLLM is versieafhankelijk. Koppel elke AWQ-, GPTQ- of FP8-bewering aan uw geïnstalleerde vLLM-versie in plaats van een vaste matrix aan te nemen.*

## VRAM-realiteit voordat u zich vastlegt

**De grootte van het gewichtsbestand is een ondergrens, geen budget.** Een GGUF-bestandsgrootte in decimale GB vertelt u de gewichten, niet het draaiende geheugen. Tel de KV-cache erbij op, die groeit met de contextlengte, plus runtimebuffers.

Voor een gevoel van schaal bij een model van de 27B-klasse tonen gepubliceerde GGUF-bestandstabellen een Qwen3.8 27B Q4_K_M-gewicht van **17,44 GB** en een ISTA-DASLab GSQ-RCO IQ3_S-gewicht van **11,8 GB**. Een kaart van 16 GiB houdt ongeveer 17,18 miljard bytes, dus de Q4_K_M-gewichten laten geen ruimte voor de KV-cache, terwijl IQ3_S dat wel doet. Dit zijn alleen gewichtsgroottes, en ze bevatten geen runtimegeheugen.

Herleid hier geen volledige budgetten. De hardwaregidsen doen het rekenwerk al:

- [Is 16GB VRAM genoeg voor een lokaal LLM?](/articles/is-16gb-vram-enough-local-llm/) voor het geval van 16 GiB.
- [Gids voor lokaal AI-model, GPU en context](/articles/local-ai-model-gpu-context-guide/) voor het afstemmen van modelgrootte op kaart en context.
- [Cursus lokale AI-veilige server (in het Engels)](https://simeononsecurity.com/local-ai-secure-server-course-start/) voor de end-to-end build.

### Bereken de resterende ruimte

Deel in het voorbeeld met **11,8 GB** 11,8 miljard bytes door 1.073.741.824. Dat is ongeveer **10,99 GiB**. Als je al die gegevens op een apparaat met 16 GiB laadt, blijft vóór andere toewijzingen ongeveer **5,01 GiB** over. Gebruiken het scherm en andere taken al 2 GiB, dan blijft ongeveer **3,01 GiB** over voor context, uitvoeringsbuffers en reserve.

Vergelijk het piekgebruik tijdens je langste geplande verzoek met de beschikbare capaciteit. Met een kort chatantwoord weet je nog niet of het lange verzoek in het geheugen past.

## Strata voor een model dat te groot is voor de GPU {#strata-en-het-geval-van-het-oversized-model}

**Strata bestaat voor één taak: een model draaien dat veel groter is dan de GPU.** Het [programma Strata](https://github.com/Niko1221/Strata) draait Qwen3.8-Flash-Next, een mixture-of-experts-model met 125 miljard parameters, op een gaming-pc door vaak gebruikte experts op de kaart te houden en de volledige expertset in systeem-RAM. Het project heeft een MIT-licentie en is gebouwd op llama.cpp en ggml.

Een gepubliceerde run door een derde illustreert de geheugensplitsing. Op een RTX 4060 Ti met 16GB VRAM en 64GB RAM laadde de gerapporteerde configuratie 46,84 GiB aan expertgewichten en hield 4.431 experts resident op 8,45 GiB GPU-geheugen, met IQ3_S op 65.536 context. Die cijfers beschrijven één gerapporteerde run op een mixture-of-experts-model. Generaliseer ze niet naar een dense 7B- of 27B-model. Het [artikel over lokaal coderen met Strata en OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) behandelt deze configuratie volledig.

**Behandel de levenscyclusdetails van Strata als door de broker beheerd.** De openbare documentatie beschrijft de app op localhost en de oppervlakken OpenAI, Anthropic en Responses, maar publiceert geen gezondheidspad in brokerstijl, geen mechanisme voor afsluiten bij inactiviteit en geen exacte multi-GPU-vlaggen. Laat de broker het starten en stoppen bezitten, en verifieer elk native inactief- of splitsingsgedrag tegen uw geïnstalleerde versie.

______

## Welke inferentieserver past bij je opstelling {#welke-backend-achter-uw-broker}

**Stem de backend af op het modelformaat, de GPU en de gelijktijdigheid die u verwacht.** De onderstaande regels komen rechtstreeks overeen met de verschillen hierboven.

- **Kies Ollama wanneer u geen procesbeheer door de broker en native ontladen bij inactiviteit wilt.** Het is de enige backend die de broker niet start. Het laadt lui per verzoek, ontlaadt op `keep_alive` en geeft een echte residentieweergave zonder laden via `/api/ps`.
- **Kies vLLM wanneer u gelijktijdige doorvoer en het breedste OpenAI-oppervlak op één model nodig hebt.** Verwacht een langzaam eerste verzoek terwijl het bij de start laadt, kies ruime gereedheidstime-outs, en stuur sticky-routering aan met de sessiekop van de broker omdat vLLM `user` negeert.
- **Kies llama.cpp wanneer u GGUF-flexibiliteit op beperkte of gemengde hardware wilt.** Offload per laag, fractionele GPU-splitsingen, KV-cache-quantisatie, GBNF-beperkte JSON en zowel OpenAI- als Anthropic-oppervlakken. Onthoud het 503-venster op `/health` tijdens laden.
- **Kies Strata wanneer het doel een mixture-of-experts-model is dat veel groter is dan de GPU.** Het houdt hete experts op de kaart en de rest in RAM. Laat de broker het proces beheren en behandel details over inactiviteit, gezondheid en splitsing als implementatiespecifiek.

| Als u wilt | Begin met |
|---|---|
| **Geen procesbewaking en native ontladen** | Ollama |
| **Hoge gelijktijdigheid en het breedste API-oppervlak** | vLLM |
| **Fijnmazige offload op een kleine of gemengde GPU** | llama.cpp |
| **Een MoE-model van 100B-plus op één consumentenkaart** | Strata |

## Inferentieservers als groep inzetten {#zet-elk-van-hen-achter-een-pool}

**Wanneer één openbare modelnaam capaciteit of failover nodig heeft, groepeert u meerdere backends in een brokerpool.** Sticky-routering houdt een gesprek warm op één poollid voor KV-lokaliteit, en failover probeert een ander lid opnieuw bij een fout voordat de eerste byte van een stream is verzonden. Failover schakelt nooit stil over naar een ander model. Een verdwenen lid wordt als mislukt gemarkeerd door de gezondheidscontrole zonder laden in plaats van gestart om te antwoorden.

Hier verdient de broker zijn plaats. De agent houdt één eindpunt en één modelnaam terwijl de backendlaag eronder schaalt, leegloopt en herstelt.

## Volgende stappen

- Lees [Eén eindpunt voor elk model: een OpenAI-compatibele AI-broker bouwen (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) voor de laag die naar deze backends routeert.
- Lees [Lokale en cloud-AI automatisch routeren in één mix (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) voor het mengen van lokale backends met gehoste modellen.
- Lees de reekshoofdpagina, [Hermes Agent plus lokale AI: een gebrokerde agentic workflow (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), voor de volledige stack.
- Stem uw hardware af met de [gids voor lokaal AI-model, GPU en context](/articles/local-ai-model-gpu-context-guide/) voordat u zich aan een model vastlegt.

Ga verder met [Les 3: De OpenAI-compatibele broker (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
