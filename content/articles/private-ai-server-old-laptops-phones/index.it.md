---
title: "Quali vecchi portatili, PC e smartphone vale la pena usare per l’IA privata?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Usa llama.cpp RPC per far entrare un modello nella memoria di due computer, confronta le configurazioni con Ollama e misura la velocità di elaborazione dei prompt, il margine di memoria e l’assorbimento elettrico sull’hardware che hai già e puoi destinare alla prova."
genre: ["IA locale", "Laboratorio domestico"]
tags: ["inferenza locale", "riuso dell’hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Uno smartphone invia una richiesta di chat a un PC fisso mentre un portatile si occupa di un lavoro di trascrizione separato."
coverCaption: ""
---

**Un solo modello su due computer?** Avvia `llama-server` sulla macchina che ospita il file del modello e un worker llama.cpp RPC sull’altra. Il worker tiene in memoria una parte del modello ed esegue i calcoli con il proprio hardware. Con Ollama standard, un secondo server offre un’altra destinazione a cui inviare una richiesta intera. Per scegliere, chiediti quale risorsa ti manca: spazio per un modello, tempo per elaborare un prompt lungo o capacità per servire un secondo utente.

**Parti dal computer più veloce che possiedi già.** Invia un prompt reale a un modello locale, poi decidi quale problema risolverebbe un secondo dispositivo. Un portatile di riserva giustifica il proprio consumo se completa le trascrizioni mentre il fisso gestisce la chat. Suddividere un modello tra le due macchine ha senso se nessuna dispone di memoria utilizzabile a sufficienza e il modello distribuito risponde comunque abbastanza in fretta per il tuo lavoro. Un vecchio smartphone spesso torna utile come client.

## Verifica quale modello entra nella memoria di un solo dispositivo

Tre smartphone da 8 GB e un portatile da 16 GB hanno in totale **40 GB di RAM installata**. Un’applicazione in esecuzione sul portatile vede solo la memoria del portatile. Il sistema operativo e gli altri programmi ne occupano una parte. L’ambiente di esecuzione del modello richiede spazio per i pesi, i buffer temporanei e una cache chiave-valore, che conserva informazioni sui token precedenti. Conversazioni più lunghe e più utenti collegati contemporaneamente aumentano il fabbisogno di memoria. Anche se il file del modello è più piccolo della RAM installata, prova a caricarlo con la lunghezza di contesto che intendi usare. [Dimensioni del modello, contesto e memoria](/articles/local-ai-model-gpu-context-guide/)

| Hardware che hai già | Primo lavoro da provare |
|---|---|
| **Vecchio PC da ufficio o portatile** | Carica in locale un piccolo modello quantizzato. Cronometra la generazione del riepilogo di un documento che usi regolarmente. |
| **PC fisso da gioco** | Verifica se l’ambiente di esecuzione installato riconosce la GPU. Tieni d’occhio la memoria della GPU e la RAM di sistema mentre carichi il modello. |
| **Smartphone di riserva** | Usa il browser come client di chat oppure esegui un piccolo lavoro offline. Controlla lo stato della batteria prima di lasciare il dispositivo collegato all’alimentazione. |
| **Secondo computer con prestazioni adeguate** | Assegnagli un compito autonomo, come trascrivere, generare embedding per la ricerca o eseguire una seconda copia del modello di chat. |

La quantizzazione riduce la precisione con cui si memorizzano i pesi per abbassarne l’occupazione in memoria. Un modello a miscela di esperti usa per ciascun token solo i pesi di alcuni esperti, ma l’ambiente di esecuzione deve comunque poter accedere agli altri. Spostando parte del carico sulla CPU o caricando i dati da un’unità di archiviazione, risparmi memoria sulla GPU a costo di tempi di trasferimento. Prova il file del modello, la build dell’ambiente di esecuzione e la dimensione del contesto che userai prima di acquistare un adattatore, uno switch o una GPU. [Inferenza e backend hardware di llama.cpp](https://github.com/ggml-org/llama.cpp)

### Quanta memoria in più avresti con una seconda macchina?

Prendi **Qwen2.5-14B-Instruct** come esempio per stimare la memoria necessaria. Il suo file GGUF in Q4_K_M occupa 8,99 GB su disco, pari a circa 8,37 GiB. Una GPU da 8 GiB non basta nemmeno per il solo file. Inizia misurando separatamente la VRAM libera e la RAM di sistema libera su ogni macchina. Su un dispositivo con memoria unificata, CPU e GPU condividono la stessa memoria. Contarla due volte raddoppierebbe la capacità apparente. [Dimensioni dei file quantizzati](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

La lunghezza del contesto cambia il fabbisogno di memoria. Il modello ha 48 layer, otto teste per chiavi e valori e 128 valori per testa (5.120 dimensioni dello stato nascosto divise per 40 teste di attenzione). Con chiavi e valori a 16 bit, la cache occupa circa **192 KiB** per token: due array × 48 layer × otto teste × 128 valori × due byte. Per una singola sequenza, 2.048 token richiedono circa 0,375 GiB di cache. A 8.192 token, la cache richiede 1,5 GiB. Sommando la dimensione del file, si ottengono stime di **8,75 GiB e 9,87 GiB**, senza contare i buffer di calcolo, le allocazioni e il sistema operativo. Il calcolo cambia con altri modelli e formati di cache. [Configurazione del modello Qwen](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Con 6 GiB liberi sulla GPU del PC fisso e 4 GiB liberi sul worker, nell’esempio con il contesto più lungo restano solo circa 0,13 GiB. Prova un contesto più corto o sposta alcuni layer nella RAM dell’host, poi misura. Un ThinkPad W530 con 32 GB di DDR3, una Quadro K2000M da 2 GB e un SSD richiede una valutazione diversa. Parti dall’inferenza su CPU e registra le velocità di elaborazione del prompt e di generazione. Prima di includere la VRAM nel calcolo, verifica che il runtime elenchi la Quadro. Se la CPU elabora i documenti lunghi troppo lentamente per una chat, prova a farle produrre un riepilogo durante la notte prima di aggiungere il portatile come worker RPC. [Configurazione del ThinkPad di un lettore](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="I pesi di Qwen2.5-14B e la cache F16 richiedono circa 8,75 GiB a 2.048 token e 9,87 GiB a 8.192 token, senza contare i buffer di calcolo." >}}

## Avvia una chat locale sul computer più potente

Usa la build ufficiale di llama.cpp per il tuo sistema operativo e il tuo hardware. Scegli un **piccolo file GGUF di un modello ottimizzato per seguire istruzioni** con una licenza che consenta l’uso previsto. GGUF racchiude il modello in un formato leggibile dagli ambienti di esecuzione compatibili. Con `llama-server` nel PATH, avvia il modello dal file locale tramite un terminale. [Documentazione del server llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Con le impostazioni predefinite, il server è in ascolto sull’interfaccia di loopback. Apri in un browser **sullo stesso computer** l’indirizzo locale mostrato all’avvio, poi invia un prompt breve. Ferma il server in primo piano con `Ctrl+C` prima di eseguire il benchmark sulla stessa GPU. Se esaurisci la memoria, riavvia con un modello più piccolo oppure limita il contesto a 2048 token con `llama-server -m /path/to/model.gguf -c 2048`. Entro quel limite, lascia spazio sia per il prompt sia per la risposta.

### Collega un secondo computer a llama-server

Usa due macchine fidate con la stessa revisione di llama.cpp. I comandi qui sotto seguono la revisione del progetto originale verificata il 28 novembre 2026. Sono esempi a scopo illustrativo. Compila su entrambe le macchine con `-DGGML_RPC=ON` e con il backend adatto al rispettivo hardware, per esempio `-DGGML_CUDA=ON` per una GPU NVIDIA supportata. In questa revisione, l’eseguibile del worker è `ggml-rpc-server`. Per impostazione predefinita espone gli acceleratori supportati oppure, se non ce ne sono, un dispositivo CPU. Usa il worker su CPU per provare a sfruttare la RAM di sistema libera. Tieni il GGUF sull’host principale. [Guida alla compilazione e all’uso di RPC per la revisione indicata](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**Sul worker**, esegui il comando seguente dalla directory di build. Controlla nel log di avvio che il servizio sia in ascolto sull’interfaccia di loopback e che il nome del dispositivo e la memoria libera corrispondano a quanto previsto. L’opzione `-c` del worker salva su disco i tensori di grandi dimensioni per i caricamenti successivi. Usa una macchina fidata con spazio per la cache.

```bash
./bin/ggml-rpc-server -c
```

**Sull’host principale**, inoltra una porta locale tramite SSH. Sostituisci `user@worker.example` con il tuo nome utente SSH e l’indirizzo del worker. Lascia aperto questo terminale. Il traffico della prova passa su TCP attraverso la connessione SSH. Il servizio RPC resta in ascolto sull’interfaccia di loopback del worker. Il progetto RPC descrive il backend come sperimentale e inadatto a reti aperte o ambienti sensibili. [Inoltro locale di porte con SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**In un secondo terminale sull’host principale**, avvia il server con RPC abilitato e usa lo stesso GGUF di cui hai misurato le prestazioni in locale. Qui `-c 2048` imposta la lunghezza del contesto. La modalità layer distribuisce parti consecutive del modello sui dispositivi selezionati. L’host principale serve l’interfaccia di chat.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Cerca nei log di avvio le allocazioni dei buffer remoti e verifica che l’uso della memoria sul worker aumenti al caricamento del modello. Invia lo stesso prompt della prova su un solo host. Se il dispositivo remoto non compare, controlla il tunnel, entrambe le build e il log di avvio del worker. Se un worker lento riceve troppi layer, verifica l’ordine dei dispositivi e prova una diversa proporzione con `--tensor-split`. Per impostazione predefinita, la memoria disponibile determina la quota assegnata a ciascun dispositivo. Dopo ogni modifica, confronta la velocità di elaborazione del prompt e quella di generazione. Se la cache del worker è già popolata, al caricamento si risparmia il trasferimento dei pesi. Ogni token generato continua a dipendere dai layer remoti. [Opzioni del server per i dispositivi e la ripartizione del modello](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### Cosa cambia se preferisci Ollama?

| Hardware o carico di lavoro | Configurazione da confrontare |
|---|---|
| **Due GPU in un solo computer** | Ollama standard preferisce una sola GPU quando il modello ci sta e distribuisce i modelli più grandi sulle GPU disponibili sullo stesso host. Esegui `ollama ps` mentre il modello è caricato per verificare la ripartizione tra CPU e GPU. |
| **Due computer, due richieste indipendenti** | Esegui un modello completo su ciascun server Ollama. Invia le chat al PC fisso e le richieste di riepilogo al portatile, oppure usa lo stesso modello su entrambi per servire più utenti in contemporanea. Configurare un client per collegarsi all’altro server cambia l’host che risponde. |
| **Due computer, un modello troppo grande per uno solo** | La configurazione multi-GPU documentata per Ollama standard riguarda un solo server. Usa llama.cpp RPC per ripartire un GGUF oppure valuta un fork di terze parti di Ollama per cluster rispetto ai risultati ottenuti in locale. Il progetto originale segue separatamente la richiesta di inferenza su più host. |

La differenza emerge nelle prove di un fork di Ollama per cluster con due GX10 da 128 GB collegati a 200 Gb/s. GPT-OSS 120B entrava in una sola macchina. Con 512 token di prompt, 128 token generati e un contesto impostato a 32.768 token, i manutentori hanno misurato **42,7 token di output/s su un solo host, 33,8 con la ripartizione per layer e 58,1 con il parallelismo tensoriale**. I caricamenti a freddo hanno richiesto rispettivamente 18, 78 e 86 secondi. Un modello DeepSeek da 156 GB superava la memoria di un singolo host e ha raggiunto 14,5 token di output/s con i layer distribuiti sui due host. Le velocità a caldo sono medie di tre prove, con un altro carico di lavoro sulla prima macchina. Una rete Ethernet domestica e GPU diverse tra loro richiedono una prova dedicata. [FAQ di Ollama sull’assegnazione alle GPU](https://docs.ollama.com/faq) · [Richiesta di supporto per più host nel progetto originale](https://github.com/ollama/ollama/issues/4643) · [Fork per cluster e condizioni del benchmark](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Misura separatamente la velocità interattiva e la produttività dei lavori in batch

Se hai già una build di llama.cpp e un modello locale in formato GGUF, lo strumento di benchmark del progetto misura separatamente l’elaborazione del prompt e la generazione dell’output. Sostituisci il percorso segnaposto qui sotto. Questo esempio tratto dalla documentazione usa 512 token di prompt, 128 token di output e cinque ripetizioni. [Opzioni di llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Registra la **velocità di elaborazione del prompt** (`pp`) e la **velocità di generazione** (`tg`). Cronometra poi la tua richiesta effettiva dall’invio al primo token visibile e dall’invio al completamento. Un modello che genera quattro token al secondo impiega circa 64 secondi per scrivere una risposta di 256 token *dall’inizio della generazione*. Un prompt lungo o il caricamento a freddo del modello aumentano l’attesa prima della prima parola. Per una coda notturna, confronta quanti lavori completi e utilizzabili ottieni in un’ora. Anche una risposta rapida richiede un altro tentativo se contiene codice che non funziona.

### Misura quanto aspettano i tuoi utenti

Tieni fissi il file del modello, la quantizzazione, il contesto, il prompt e la lunghezza di output richiesta. Esegui lo stesso carico di lavoro prima su un solo host, poi attraverso la rete. Ripeti con un prompt nuovo di lunghezza comparabile, così la cache dei prompt non nasconde il costo di elaborare testo nuovo. Registra a parte una prova a freddo, poi calcola la mediana di cinque prove a caldo. Con più utenti, registra sia il throughput complessivo sia l’attesa di ciascuno. [Osservazione di un lettore sull’elaborazione del prompt](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Misura | Come interpretarla |
|---|---|
| **Tempo al primo token** | Tempo che intercorre tra l’invio della richiesta e la ricezione del primo testo in streaming. Il caricamento a freddo, la coda e un prompt lungo aumentano l’attesa. |
| **Token/s del prompt e dell’output** | In Ollama, per un prompt interamente fuori cache, dividi `prompt_eval_count` per `prompt_eval_duration`. Per l’output, dividi `eval_count` per `eval_duration`. Moltiplica ciascun rapporto per un miliardo, perché le durate sono espresse in nanosecondi. |
| **Picco di memoria e swap** | Registra il picco di RAM e VRAM per dispositivo e l’attività di swap durante la generazione. PhoneBorg ha riportato un fabbisogno di 14,5 GB a fronte di 15,1 GB liberi su due telefoni. Quando uno dei telefoni ha usato tra 1 e 2,5 GB di swap, la velocità di generazione è scesa da 2,4 a 0,26 token/s. |
| **Caricamento a freddo, ricaricamento a caldo ed energia** | Registra a parte i tempi di caricamento in secondi. A 1 Gb/s, inviare 8 GiB richiede circa 69 secondi anche alla velocità nominale del collegamento, senza contare l’overhead del protocollo. Per valutare l’energia per lavoro completato, misura alla presa il consumo di entrambe le macchine sullo stesso carico di lavoro. |

Supponi che un documento contenga 4.000 token di prompt nuovi e che la risposta ne richieda 200. A 100 token di prompt/s e 10 token di output/s, la lettura richiede 40 secondi e la scrittura 20. Raddoppiare la velocità di generazione fa risparmiare 10 secondi. Raddoppiare la velocità di elaborazione del prompt ne fa risparmiare 20. Nessuna delle due stime include i tempi di coda o di caricamento. In Ollama, `load_duration` indica il tempo di caricamento. Misura il tempo al primo token dal lato client con una richiesta in streaming. [Campi delle durate in Ollama](https://docs.ollama.com/api/generate) · [Misure di PhoneBorg in condizioni di pressione sulla memoria](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## Instradare lavori indipendenti o suddividere un singolo modello?

{{< youtube id="HacERJp2D9o" enable="true" title="Non buttare il tuo vecchio telefono, aggiungilo al tuo sistema di IA locale" >}}

**L’instradamento delle richieste** assegna ogni lavoro per intero a un solo dispositivo. Per esempio, un vecchio portatile trascrive un’intervista mentre il fisso riassume la registrazione precedente. Per gestire più utenti in chat contemporaneamente, Open WebUI supporta più server Ollama. Se gli identificativi dei modelli coincidono, Open WebUI seleziona un backend per ogni richiesta. Usa la stessa versione e la stessa quantizzazione del modello su entrambe le macchine se gli utenti si aspettano risposte coerenti. L’instradamento aumenta il numero di lavori gestibili in parallelo. Ogni risposta procede alla velocità del backend scelto per la relativa richiesta. [Connessioni di Open WebUI a Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

**La suddivisione per strati** distribuisce un singolo modello tra più macchine. Per produrre una singola risposta, i valori intermedi attraversano la rete man mano che gruppi successivi di strati elaborano ciascun token. Un nodo di calcolo lento o un collegamento ad alta latenza fa attendere l’utente a ogni passaggio. **Il parallelismo tensoriale** divide tra i nodi le operazioni all’interno degli strati e richiede comunicazioni frequenti. Processori omogenei e collegamenti cablati affidabili sono una base più adatta per questa configurazione. [Backend RPC di llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

I benchmark di due progetti mostrano perché il solo numero di dispositivi dice poco. Confronta le righe *all’interno* di ciascun test. I progetti hanno usato modelli, motori di inferenza e hardware diversi.

| Progetto e modello | Token generati al secondo |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, tramite USB | Due smartphone: **2.57**. Cinque smartphone: **1.66**. I dispositivi aggiuntivi hanno anche allungato il tempo di caricamento a freddo da 6.6 a 10.7 minuti. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 su schede Raspberry Pi 5 da 8 GB | Una scheda: **5.95**. Due: **10.33**. Quattro: **13.68**. Ogni esecuzione ha elaborato 19 token di prompt e ne ha generati 77. |

La configurazione con cinque smartphone ha messo a disposizione del modello più memoria complessiva e ha ridotto la velocità di generazione di circa il 35% rispetto alla coppia più veloce. Quattro schede Pi uguali hanno raggiunto una velocità di generazione pari a circa 2.3 volte quella di una singola scheda. Se il modello entra nella memoria del tuo computer più veloce, prova prima ad assegnare un secondo lavoro indipendente. Se il modello non si carica, prova a suddividerlo tra macchine collegate via cavo e confronta il risultato con quello di un modello più piccolo o dello spostamento di parte del carico sulla CPU, in entrambi i casi sul computer più veloce. [Misurazioni di PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Misurazioni di Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Tre modi per riutilizzare l’hardware che hai già

**Una GPU meno recente in un secondo PC.** Un utente ha eseguito Qwen2.5-72B-Instruct Q3_K_M su una RTX 3090 e una RTX 3060 collegate tramite Ethernet gigabit. Ha riportato 20,7 GB sulla 3090, 10,5 GB sulla 3060, circa 4,3 GB in più finiti nella RAM di sistema e una velocità di generazione di 3,76 token/s. A quel ritmo servono circa 53 secondi per scrivere 200 token una volta avviata la generazione. Nel post principale, l’utente non ha indicato la lunghezza del prompt né una revisione del server che permetta di riprodurre la prova. Consideralo un esempio di come far entrare un modello nella memoria di dispositivi diversi. [Configurazione dell’utente con 3090 e 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Un modello mixture-of-experts offre un’altra possibilità per sperimentare la distribuzione dei componenti del modello. Tieni l’attenzione e la relativa cache sull’host più veloce e prova a spostare i pesi di alcuni esperti sul worker più lento, se la tua build supporta l’assegnazione dei singoli tensori ai dispositivi. Usa gli stessi prompt e registra sia la velocità di elaborazione del prompt sia quella di generazione. La proposta non riportava guadagni di velocità misurati né una mappatura dei tensori verificata per un GGUF specifico. [Discussione sull’assegnazione degli esperti ai dispositivi](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Un telefono come worker del modello.** La versione per cluster di PrivateLM usa un coordinatore Android e collega telefoni o tablet supportati come worker. Lo sviluppatore riporta circa 4–5 token/s per un modello da 26 miliardi di parametri distribuito su quattro dispositivi. La RAM del telefono, i limiti dell’app e la quantizzazione scelta determinano quale modello entra in memoria. Su un telefono con solo 1 GB di RAM, inizia misurando separatamente un’attività vocale o con la fotocamera. Un utente ha riferito che queste attività occupavano già quasi tutta la memoria disponibile. [Versione di PrivateLM per cluster](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Resoconto di un utente con un telefono con poca RAM](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Per provare con 2 telefoni Android, segui la [guida di PrivateLM per abbinare i telefoni, caricare il modello e verificare la quota di ciascun dispositivo](/articles/run-one-llm-on-two-android-phones/).

**Un telefono per elaborare più in fretta il prompt.** Il fork specializzato di Backburner ha abbinato un Mac con M4 Pro e 24 GB di memoria a un iPhone 17 Pro Max tramite USB-C a 10 Gb/s. Con un contesto salvato da 16.000 token, il progetto ha misurato 18,8 secondi per elaborare un’aggiunta di 2.000 token sul Mac e 13,1 secondi con il telefono. In una prova di generazione separata, con un contesto da 27.000 a 33.000 token, le velocità sono state rispettivamente di 25,0 e 25,1 token/s. Per chi sta rivedendo un documento lungo, il vantaggio è aspettare meno prima di vedere la prima parola. [Condizioni e risultati delle prove di Backburner](https://github.com/StayLameBro/backburner#results)

## Mantieni privato l’accesso e misura il consumo alla presa

**Controlla chi ha accesso a ciascun servizio.** Per impostazione predefinita Ollama si mette in ascolto sull’indirizzo di loopback e la sua API locale non richiede autenticazione. Su Linux, controlla i socket in ascolto con `ss -ltnp`. Per accedere da fuori casa, rendi disponibile tramite una VPN privata un’interfaccia con autenticazione e limita l’accesso ai backend che eseguono i modelli. Tieni i nodi RPC sperimentali di llama.cpp fuori dalle reti aperte e non affidare loro dati sensibili. Prima di inviare documenti privati, controlla il modello selezionato, il ricorso al cloud come opzione di riserva, i plugin e i log. [Impostazioni di rete predefinite di Ollama](https://docs.ollama.com/faq) · [Autenticazione dell’API di Ollama](https://docs.ollama.com/api/authentication) · [Controlli per proteggere i dati nei sistemi di IA locali](/articles/local-ai-privacy-boundary/)

**Prova lo smartphone come client.** Configura sul computer un’interfaccia HTTPS con autenticazione e mantieni il server del modello in ascolto sul loopback. Collega lo smartphone alla tua rete privata, apri l’interfaccia nel browser, accedi e seleziona lo stesso modello locale. Invia un prompt innocuo, come «Elenca tre alberi». Verifica che la richiesta compaia nel log del computer e che la risposta arrivi sullo smartphone. [Configura l’accesso privato a un server di IA locale (in inglese)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Misura alla presa la potenza assorbita a riposo e sotto carico.** A una tariffa indicativa di $0.115/kWh, un computer da 20 W sempre acceso costa circa **$20.15 all’anno** di elettricità. Un sistema che assorbe in media 4 W alla presa e genera 4.5 token al secondo impiegherebbe circa **62 ore e $0.03** per generare un milione di token di output. L’esempio presuppone una generazione continua ed esclude il caricamento del modello e i periodi di inattività. Se il sistema resta acceso per una manciata di richieste ogni sera, il consumo a riposo conta più di un basso costo per token.

Su uno smartphone dismesso, prova a eseguire un lavoro lungo a schermo spento. Quando la memoria scarseggia, Android la libera terminando i processi a priorità più bassa. Se un processo di calcolo si interrompe a metà lavoro, un buon risultato in un benchmark breve conta meno. [Gestione della memoria in Android](https://developer.android.com/topic/performance/memory-management)

Anche le condizioni della batteria incidono sulla continuità di funzionamento. Se la batteria è gonfia o lo schermo si sta staccando, rivolgiti all’assistenza del produttore o porta il dispositivo a un centro di raccolta. Google Research ha descritto un **progetto pilota già svolto con 20 smartphone** per valutare gli elaborati degli studenti e un’installazione prevista con 2000 smartphone presso la UC San Diego. Per l’uso nel data center, i ricercatori hanno estratto le schede madri e rimosso le batterie. Il progetto pilota di valutazione degli elaborati fornisce dati sul riuso dei componenti. I risultati dicono poco sulla velocità di un modello linguistico su uno smartphone integro. [Il progetto di Google Research sugli smartphone dismessi](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Indicazioni di Google per le batterie gonfie](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Tieni il dispositivo aggiuntivo se ora il modello entra in memoria, se due lavori finiscono prima o se la macchina più grande può restare in sospensione mentre quella più piccola gestisce i lavori leggeri.** Prima e dopo la modifica, annota il prompt, la lunghezza dell’output e la lettura del misuratore, usando lo stesso prompt e la stessa lunghezza di output. Queste tre verifiche ti aiutano a capire se ti serve un cavo, più memoria o nessun aggiornamento.

## Riferimenti

- [RepoChad, «Non buttare il tuo vecchio smartphone, aggiungilo alla tua IA locale» (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Metodi e risultati del benchmark di PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Test di Distributed Llama con una, due e quattro schede](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Documentazione del benchmark di llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, «Una piattaforma di calcolo a basse emissioni di carbonio con i tuoi smartphone dismessi»](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
