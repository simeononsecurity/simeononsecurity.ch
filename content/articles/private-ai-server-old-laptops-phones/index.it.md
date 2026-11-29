---
title: "Quali vecchi portatili, PC e smartphone vale la pena usare per l’IA privata?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Metti alla prova un vecchio computer, decidi quando instradare o suddividere i carichi di lavoro dell’IA e verifica privacy, condizioni della batteria e costi dell’elettricità prima di avviare un server domestico."
genre: ["IA locale", "Laboratorio domestico"]
tags: ["inferenza locale", "riuso dell’hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Uno smartphone invia una richiesta di chat a un PC fisso mentre un portatile si occupa di un lavoro di trascrizione separato."
coverCaption: ""
---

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

## Avvia una chat locale sul computer più potente

Usa la build ufficiale di llama.cpp per il tuo sistema operativo e il tuo hardware. Scegli un **piccolo file GGUF di un modello ottimizzato per seguire istruzioni** con una licenza che consenta l’uso previsto. GGUF racchiude il modello in un formato leggibile dagli ambienti di esecuzione compatibili. Con `llama-server` nel PATH, avvia il modello dal file locale tramite un terminale. [Documentazione del server llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Con le impostazioni predefinite, il server è in ascolto sull’interfaccia di loopback. Apri in un browser **sullo stesso computer** l’indirizzo locale mostrato all’avvio, poi invia un prompt breve. Ferma il server in primo piano con `Ctrl+C` prima di eseguire il benchmark sulla stessa GPU. Se esaurisci la memoria, riavvia con un modello più piccolo oppure limita il contesto a 2048 token con `llama-server -m /path/to/model.gguf -c 2048`. Entro quel limite, lascia spazio sia per il prompt sia per la risposta.

## Misura separatamente la velocità interattiva e la produttività dei lavori in batch

Se hai già una build di llama.cpp e un modello locale in formato GGUF, lo strumento di benchmark del progetto misura separatamente l’elaborazione del prompt e la generazione dell’output. Sostituisci il percorso segnaposto qui sotto. Questo esempio tratto dalla documentazione usa 512 token di prompt, 128 token di output e cinque ripetizioni. [Opzioni di llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Registra la **velocità di elaborazione del prompt** (`pp`) e la **velocità di generazione** (`tg`). Cronometra poi la tua richiesta effettiva dall’invio al primo token visibile e dall’invio al completamento. Un modello che genera quattro token al secondo impiega circa 64 secondi per scrivere una risposta di 256 token *dall’inizio della generazione*. Un prompt lungo o il caricamento a freddo del modello aumentano l’attesa prima della prima parola. Per una coda notturna, confronta quanti lavori completi e utilizzabili ottieni in un’ora. Anche una risposta rapida richiede un altro tentativo se contiene codice che non funziona.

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
