---
title: "Lliçó 2: Ollama, vLLM, llama.cpp i Strata: triar un backend d'inferència local el 2026"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Compareu Ollama, vLLM, llama.cpp i Strata com a backend d'inferència darrere d'un broker compatible amb OpenAI. Cicle de vida de càrrega, comprovacions de salut, multi-GPU i una taula de decisió per al 2026."
genre: ["IA local", "IA autoallotjada", "Eines per a desenvolupadors", "Infraestructura d'IA"]
tags: ["comparació entre Ollama i vLLM", "comparació entre llama.cpp i Ollama", "comparació entre vLLM i llama.cpp", "motor d'inferència Strata", "backend d'inferència local", "backend compatible amb OpenAI", "backend de broker d'IA", "LLM autoallotjat", "entorn d'execució d'LLM local", "cicle de vida de càrrega del model", "keep_alive d'Ollama", "paral·lelisme tensorial de vLLM", "divisió tensorial de llama.cpp", "n-gpu-layers", "quantització GGUF", "awq gptq fp8", "quantització de la memòria cau KV", "salut de llama-server", "comprovació de salut sense càrrega", "api ps d'Ollama", "broker independent del backend", "encaminament persistent", "descàrrega per temps d'inactivitat", "inferència amb diverses GPU", "descàrrega de mescla d'experts", "qwen3.8", "16 GB de VRAM", "agent de codi local", "hermes agent", "flux de treball agentic amb broker"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Una il·lustració que compara quatre backends d'inferència local que alimenten un broker compatible amb OpenAI sobre un fons fosc."
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "vllm vs llama.cpp"]
---
[Torneu al curs Hermes Agent i IA local (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**El backend és l'entorn d'execució que carrega els pesos del model i respon amb tokens.** En una configuració amb broker, els vostres agents no hi parlen directament. Arriben a un broker compatible amb OpenAI, i el broker reenvia cada sol·licitud a un dels diversos backends d'un amfitrió amb GPU. Aquesta pàgina compara els quatre backends que val la pena executar-hi el 2026: **Ollama**, **vLLM**, **llama.cpp** i **Strata**.

**La pregunta que es respon aquí és estreta.** No "quin entorn d'execució és el millor" en abstracte, sinó "quin entorn d'execució va darrere del meu broker per a una GPU i una càrrega de treball concretes". La data d'avaluació és el 21 d'octubre de 2026, amb la documentació dels entorns verificada el 20 d'octubre de 2026. La dimensió del maquinari viu en guies separades, enllaçades a continuació. Aquest article es manté a la capa de backend.

## Punts clau

- **Ollama és l'únic backend que el broker no genera mai.** Carrega mandrosament per sol·licitud i descarrega amb `keep_alive`, i és l'únic amb una visió real de la residència sense càrrega.
- **vLLM serveix la superfície OpenAI més àmplia i el rendiment concurrent més alt**, a canvi d'una càrrega lenta a l'inici del procés i de la configuració del paral·lelisme tensorial.
- **llama.cpp dona la màxima flexibilitat GGUF en maquinari limitat**, amb descàrrega de GPU per capa, divisions fraccionàries i quantització de la memòria cau KV.
- **Strata apunta a un model de mescla d'experts molt més gran que la GPU**, mantenint els experts calents a la targeta i la resta a la RAM del sistema.
- **El broker, no el backend, sol posseir el cicle de vida del procés** per a vLLM, llama.cpp i Strata, així que alliberar en inactivitat vol dir que el broker atura el procés.

**Requisits previs:** un amfitrió amb GPU, un broker compatible amb OpenAI funcional al davant i familiaritat amb l'execució d'un model local. Llegiu primer les guies de maquinari si no heu dimensionat la VRAM per al model objectiu.

**Temps i dificultat:** intermedi. Llegir i triar un backend porta uns quinze minuts. Instal·lar i ajustar l'entorn triat porta més temps i depèn de la mida del model.

## On encaixa el motor d’inferència {#on-se-situa-el-backend}

Aquest article forma part de la sèrie **Hermes Agent i IA local: un flux de treball agentic amb broker**. Les capes van en una sola direcció:

- **Els agents** envien sol·licituds de xat a l'estil OpenAI.
- **Una vora privada de Tailscale** transporta aquestes sol·licituds dins del vostre tailnet. El patró de vora pública queda fora d'abast aquí.
- **Un broker compatible amb OpenAI** autentica, encamina pel nom del model i gestiona els processos de backend.
- **Els backends** carreguen pesos i generen tokens. Aquest article cobreix els backends.

El broker exposa un punt final i un espai de noms de models. Darrere seu, cada backend es comporta de manera diferent quan se li demana carregar, descarregar, informar de salut, dividir-se entre GPU i servir la superfície OpenAI. Aquestes diferències decideixen quin entorn d'execució fixeu a cada model.

______

## Els quatre motors d’inferència {#els-quatre-backends-dun-cop-dull}

**Trieu el backend pel format del model i les necessitats del cicle de vida, no per fidelitat a una marca.** Cadascun és compatible amb OpenAI al camí del broker, així que l'agent veu la mateixa API independentment de quin s'executi a sota.

| Backend | Paper darrere del broker |
|---|---|
| **Ollama** | Cap gestió de processos per part del broker, càrrega mandrosa nativa i descàrrega per inactivitat, magatzem de models GGUF |
| **vLLM** | Màxim rendiment concurrent i la superfície OpenAI més àmplia en un sol model |
| **llama.cpp** | Flexibilitat GGUF en maquinari limitat o mixt, descàrrega de GPU de gra fi |
| **Strata** | Un model de mescla d'experts molt més gran que la GPU, amb descàrrega a la RAM del sistema |

*Per a la majoria de configuracions d'agent d'un sol usuari en una GPU de consum, Ollama o llama.cpp són el punt de partida. Trieu vLLM quan importi la concurrència i Strata quan el model sigui molt més gran que la targeta.*

## Com gestiona els motors el servei intermediari {#com-el-broker-impulsa-cada-backend}

**El cicle de vida de càrrega és la primera diferència real.** Ollama gestiona la seva pròpia residència de models. Els altres tres carreguen un model a l'inici del procés, així que un broker els aixeca a la primera sol·licitud i els atura quan estan inactius.

| Backend | Càrrega i cicle de vida del model |
|---|---|
| **Ollama** | Càrrega mandrosa nativa a la primera sol·licitud. El broker no el genera mai. La descàrrega s'executa amb `keep_alive` |
| **vLLM** | Carrega un model a l'inici del procés. El broker inicia el procés a la primera sol·licitud i l'atura quan està inactiu |
| **llama.cpp** | Carrega un GGUF a l'inici del procés. El broker inicia i atura el procés `llama-server` |
| **Strata** | Càrrega a l'inici del procés. El broker gestiona l'inici i l'aturada. El comportament natiu d'inactivitat no està documentat |

La càrrega mandrosa d'Ollama segueix l'[API d'Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), on `keep_alive` val `5m` per defecte i un valor de `0` descarrega el model de seguida. El broker impulsa això de manera nativa en lloc de matar un procés. Per a vLLM, llama.cpp i Strata, "descàrrega per inactivitat" significa que el broker atura el procés fill en la seva escombrada d'inactivitat, alliberant la VRAM que el procés ocupava.

**Un advertiment sobre el comportament d'inactivitat de vLLM.** vLLM exposa punts finals de mode de repòs natius per alliberar i recarregar la memòria del motor sense un reinici complet. Un broker que atura el procés no fa servir aquests punts finals. Limiteu qualsevol afirmació que "la inactivitat allibera VRAM" per a vLLM al comportament d'aturada del procés, tret que el vostre broker impulsi el mode de repòs.

______

## Comprovacions de salut sense càrrega

**Una sonda de salut hauria de dir-vos que un model és viu sense forçar una càrrega en fred.** Només Ollama ofereix una sonda desacoblada de la càrrega. Els entorns gestionats pel broker es comproven per vivacitat mentre el seu procés s'executa, i un backend descarregat es reporta com a no carregat en lloc de ser generat per respondre un ping.

| Backend | Sonda de vivacitat sense carregar el model |
|---|---|
| **Ollama** | `GET /api/tags` llista models sense carregar. La residència es mostra amb `GET /api/ps` |
| **vLLM** | `GET /health` mentre el procés s'executa. Un descarregat es mostra com a no carregat, sense generar cap procés |
| **llama.cpp** | `GET /health` retorna 503 durant la càrrega i 200 quan està a punt. Es comprova només mentre s'executa |
| **Strata** | Una ruta de salut per defecte respon 200 mentre el procés propietat del broker s'executa |

El `GET /api/ps` d'Ollama és el més destacat. Informa del que és resident a la VRAM i la RAM en aquell moment, una visió que els altres tres no proporcionen sense carregar.

**Tracteu `/health` de llama.cpp com una porta d'aptitud, no com un simple ping de vivacitat.** El seu [README del servidor](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) documenta una resposta 503 que informa "Loading model" durant la càrrega de pesos i una resposta 200 que informa `{"status":"ok"}` un cop a punt. Tingueu en compte la finestra de 503 quan ajusteu els temps d'espera d'aptitud.

Un parell de sondes mínim té aquest aspecte. Totes dues comandes no s'han provat i són il·lustratives, i l'amfitrió i el port són marcadors de posició segons la regla de redacció.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Comportament documentat de `/health` de llama.cpp, extret del README del servidor revisat el 20 d'octubre de 2026, no és sortida capturada:

```text
Càrrega:  HTTP 503, el cos informa "Loading model"
A punt:   HTTP 200, el cos informa {"status":"ok"}
```

## Control de diverses GPU

**Cada backend divideix un model entre targetes amb un paràmetre diferent.** llama.cpp fa servir divisions fraccionàries, vLLM fa servir un grau de paral·lelisme enter, Ollama defineix la col·locació al dimoni i Strata manté la divisió específica del desplegament.

| Backend | Mecanisme multi-GPU |
|---|---|
| **Ollama** | Es defineix al dimoni amb `CUDA_VISIBLE_DEVICES` i `OLLAMA_*`, no pel broker |
| **vLLM** | `--tensor-parallel-size` (enter) i `--pipeline-parallel-size`, més `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` amb fraccions `--tensor-split` i descàrrega `--n-gpu-layers` |
| **Strata** | Dues o tres targetes del mateix fabricant comparteixen un model. Els paràmetres exactes de divisió són específics del desplegament |

La divisió pràctica és aquesta. vLLM vol GPU senceres i un grau de paral·lelisme, així que dues targetes volen dir `--tensor-parallel-size 2`. llama.cpp accepta fraccions amb `--tensor-split` i descarrega un nombre triat de capes amb `--n-gpu-layers`, cosa que s'adapta a targetes desiguals o a una barreja de targeta i CPU. La documentació pública de Strata afirma que dues o tres targetes del mateix fabricant comparteixen un model i no publica un paràmetre de divisió a l'estil del broker, així que tracteu el seu mapatge multi-GPU com a específic del desplegament i no com una CLI confirmada.

______

## Interfície segons el protocol d’OpenAI {#superfície-compatible-amb-openai}

**Els quatre serveixen `POST /v1/chat/completions` a través del broker**, amb streaming i sense, amb el model d'origen fixat a l'identificador de model de l'entorn d'execució. Més enllà d'aquest terra comú, les superfícies divergeixen.

| Backend | Punts finals exposats |
|---|---|
| **Ollama** | `/v1/chat/completions` compatible amb OpenAI, més `/api/*` natiu. Xat i streaming |
| **vLLM** | La més àmplia: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, `/v1/messages` d'Anthropic |
| **llama.cpp** | Xat, completions i incrustacions d'OpenAI, `/v1/messages` d'Anthropic, una ruta de reordenació i JSON restringit per esquema |
| **Strata** | `/v1` compatible amb OpenAI, `/v1/messages` d'Anthropic i `/v1/responses` d'OpenAI Responses |

**Un detall de vLLM afecta l'encaminament.** vLLM ignora el camp `user` d'OpenAI, com s'indica a la [referència de servidor en línia de vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Si confieu en l'encaminament de sessions persistents, conduïu-lo amb la capçalera de sessió del propi broker en lloc del valor `user`, ja que vLLM no respectarà `user`.

**llama.cpp afegeix sortida restringida per esquema.** El seu servidor admet restriccions de gramàtica GBNF, així que forceu una estructura JSON vàlida al backend. Tingueu en compte que la ruta nativa `/completion` no és compatible amb OpenAI. Feu servir `/v1/completions` per als clients d'OpenAI.

## Quantització i format de pesos

**El format del model decideix quin backend fins i tot considereu.** Tres dels quatre viuen al món GGUF. vLLM és l'excepció.

| Backend | Quantització i format de pesos |
|---|---|
| **Ollama** | Magatzem de models GGUF, quant triat per `model:tag`, com `q4_0` o `q8_0` |
| **vLLM** | Pesos en format Hugging Face, FP16 i BF16 més AWQ, GPTQ i FP8, segons la versió |
| **llama.cpp** | GGUF, F16 i quantitzat, amb quantització seleccionable de la memòria cau KV amb `--cache-type-k` i `--cache-type-v` |
| **Strata** | GGUF, construït sobre llama.cpp i ggml, amb variants IQ3_S, Q2_0 i IQ2_XS |

*El suport de quantització de vLLM depèn de la versió. Fixeu qualsevol afirmació sobre AWQ, GPTQ o FP8 a la versió de vLLM instal·lada en lloc de suposar una matriu fixa.*

## La realitat de la VRAM abans de comprometre-us

**La mida del fitxer de pesos és un terra, no un pressupost.** La mida d'un fitxer GGUF en GB decimals us diu els pesos, no la memòria en execució. Afegiu la memòria cau KV, que creix amb la longitud del context, més els búfers de l'entorn.

Per fer-vos una idea d'escala en un model de classe 27B, les taules públiques de fitxers GGUF mostren uns pesos Qwen3.8 27B Q4_K_M de **17,44 GB** i uns pesos ISTA-DASLab GSQ-RCO IQ3_S de **11,8 GB**. Una targeta de 16 GiB conté uns 17,18 mil milions de bytes, així que els pesos Q4_K_M no deixen espai abans de la memòria cau KV, mentre que IQ3_S sí. Aquestes són només mides de pesos i no inclouen la memòria de l'entorn d'execució.

No torneu a derivar pressupostos complets aquí. Les guies de maquinari ja fan l'aritmètica:

- [N'hi ha prou amb 16 GB de VRAM per a un LLM local?](/articles/is-16gb-vram-enough-local-llm/) per al cas de 16 GiB.
- [Guia de models, GPU i context d'IA local](/articles/local-ai-model-gpu-context-guide/) per aparellar la mida del model amb la targeta i el context.
- [Curs de servidor segur d'IA local (en anglès)](https://simeononsecurity.com/local-ai-secure-server-course-start/) per a la construcció de punta a punta.

### Calcula l’espai que queda

En l’exemple de **11,8 GB**, divideix 11,8 mil milions de bytes per 1.073.741.824 per obtenir aproximadament **10,99 GiB**. Si carregues tots aquests bytes en un dispositiu de 16 GiB, abans d’altres assignacions queden uns **5,01 GiB**. Si la pantalla i altres tasques ja ocupen 2 GiB, et queden uns **3,01 GiB** per al context, les memòries intermèdies d’execució i el marge de reserva.

Compara el pic d’ús durant la sol·licitud més llarga prevista amb la capacitat disponible. Una resposta de xat breu no permet verificar la sol·licitud llarga.

## Strata i el cas del model massa gran

**Strata existeix per a una feina: executar un model molt més gran que la GPU.** El [projecte Strata](https://github.com/Niko1221/Strata) executa Qwen3.8-Flash-Next, un model de mescla d'experts de 125 mil milions de paràmetres, en un PC de jocs mantenint els experts usats freqüentment a la targeta i el conjunt complet d'experts a la RAM del sistema. El projecte té llicència MIT i es basa en llama.cpp i ggml.

Una execució de tercers publicada il·lustra la divisió de memòria. En una RTX 4060 Ti amb 16 GB de VRAM i 64 GB de RAM, la configuració reportada va carregar 46,84 GiB de pesos d'experts i va mantenir 4.431 experts residents amb 8,45 GiB de memòria de GPU, fent servir IQ3_S amb un context de 65.536. Aquestes xifres descriuen una execució reportada en un model de mescla d'experts. No les generalitzeu a un model dens de 7B o 27B. L'[article sobre coding local amb Strata i OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) cobreix aquesta configuració completa.

**Tracteu els detalls del cicle de vida de Strata com a gestionats pel broker.** La seva documentació pública descriu l'aplicació a localhost i les superfícies d'OpenAI, Anthropic i Responses, però no publica una ruta de salut a l'estil del broker, un mecanisme d'aturada per inactivitat ni paràmetres exactes de multi-GPU. Deixeu que el broker posseeixi l'inici i l'aturada, i verifiqueu qualsevol comportament natiu d'inactivitat o de divisió amb la versió instal·lada.

______

## Quin motor d’inferència convé al teu sistema {#quin-backend-darrere-del-vostre-broker}

**Aparelleu el backend amb el format del model, la GPU i la concurrència que espereu.** Les regles següents es mapen directament amb les diferències anteriors.

- **Trieu Ollama quan vulgueu zero gestió de processos per part del broker i descàrrega per inactivitat nativa.** És l'únic backend que el broker no genera. Carrega mandrosament per sol·licitud, descarrega amb `keep_alive` i dona una visió real de la residència sense càrrega amb `/api/ps`.
- **Trieu vLLM quan necessiteu rendiment concurrent i la superfície OpenAI més àmplia en un sol model.** Espereu una primera sol·licitud lenta mentre carrega a l'inici, dimensioneu generosament els temps d'espera d'aptitud i conduïu l'encaminament persistent amb la capçalera de sessió del broker, ja que vLLM ignora `user`.
- **Trieu llama.cpp quan vulgueu flexibilitat GGUF en maquinari limitat o mixt.** Descàrrega per capa, divisions fraccionàries de GPU, quantització de la memòria cau KV, JSON restringit per GBNF i les superfícies d'OpenAI i Anthropic. Recordeu la finestra de 503 a `/health` durant la càrrega.
- **Trieu Strata quan l'objectiu sigui un model de mescla d'experts molt més gran que la GPU.** Manté els experts calents a la targeta i la resta a la RAM. Deixeu que el broker gestioni el procés i tracteu els detalls d'inactivitat, salut i divisió com a específics del desplegament.

| Si voleu | Comenceu amb |
|---|---|
| **Cap supervisió de processos i descàrrega nativa** | Ollama |
| **Alta concurrència i la superfície d'API més àmplia** | vLLM |
| **Descàrrega de gra fi en una GPU petita o mixta** | llama.cpp |
| **Un model MoE de més de 100B en una targeta de consum** | Strata |

## Agrupa els motors darrere del servei intermediari {#posa-qualsevol-dells-darrere-dun-pool}

**Quan un sol nom de model públic necessita capacitat o tolerància a fallades, agrupeu diversos backends en un pool de broker.** L'encaminament persistent manté una conversa calenta en un membre del pool per a la localitat de la KV, i la tolerància a fallades reintenta un altre membre en cas d'error abans del primer byte d'un flux. La tolerància a fallades no canvia mai silenciosament a un model diferent. Un membre desaparegut es marca com a fallit per la comprovació de salut sense càrrega en lloc de ser generat per respondre.

Aquí és on el broker guanya el seu lloc. L'agent manté un punt final i un nom de model mentre la capa de backend escala, es buida i es recupera per sota.

## Passos següents

- Llegiu [Un punt final per a cada model: construir un broker d'IA compatible amb OpenAI (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) per a la capa que encamina cap a aquests backends.
- Llegiu [Encaminament automàtic d'IA local i al núvol en una sola barreja (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) per barrejar backends locals amb models allotjats.
- Llegiu el mestre de la sèrie, [Hermes Agent i IA local: un flux de treball agentic amb broker (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), per a la pila completa.
- Dimensioneu el maquinari amb la [Guia de models, GPU i context d'IA local](/articles/local-ai-model-gpu-context-guide/) abans de comprometre-us amb un model.

Continueu amb [Lliçó 3: el broker compatible amb OpenAI (en anglès)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
