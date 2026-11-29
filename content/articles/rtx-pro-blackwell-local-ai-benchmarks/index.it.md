---
title: "Benchmark NVIDIA RTX PRO Blackwell per l’IA in locale: da 16 a 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Confronta cinque GPU RTX PRO Blackwell per chat in locale, generazione video e agenti di programmazione in esecuzione simultanea. Scopri in quali casi 24, 32, 48 e 96 GB di VRAM cambiano il risultato."
genre: ["Hardware per l’IA", "IA in locale"]
tags: ["NVIDIA RTX PRO Blackwell", "benchmark delle GPU", "VRAM", "agenti di programmazione", "generazione video", "tempo al primo token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Cinque schede RTX PRO Blackwell a confronto per capacità di memoria, dai 16 GB della 2000 ai 96 GB della 6000."
coverCaption: ""
---

Per una workstation dedicata alla chat in locale e alla generazione video, mi fermerei alla **RTX PRO 4500 da 32 GB**. La scheda da 24 GB gestiva già un modello da 27 miliardi di parametri con precisione a 4 bit. Quella da 32 GB ha ospitato la versione a 8 bit e ha completato tutti e nove i lavori di generazione video. Il passaggio a 48 GB non ha permesso di caricare altri modelli tra gli otto in prova, ma ha portato il numero di agenti di programmazione simultanei **da nove a 16**. [Benchmark di Alex Ziskind](#references)

La scelta dipende da cosa deve stare in memoria contemporaneamente. Per un solo utente, dimensiona la scheda in base al modello che usi o al rendering più impegnativo. Per un server condiviso, tieni conto sia dei pesi sia delle conversazioni. Un server di inferenza condivide tra gli utenti una sola copia dei pesi del modello. Ogni conversazione attiva richiede comunque memoria per il proprio prompt e la propria risposta.

## Quanta memoria serve a un agente di programmazione?

Un agente di programmazione legge file, richiama strumenti e riutilizza i risultati nei turni successivi. Ogni sessione aperta mantiene lo stato della conversazione nella memoria della GPU. Il test **Agent Headroom** ha riprodotto una sessione di programmazione registrata, comprese le chiamate agli strumenti, usando lo stesso modello da 9B sulle cinque schede. Ogni agente aveva spazio per un massimo di 64.000 token di contesto. Un agente veniva conteggiato solo se completava tutti i turni. [Benchmark degli agenti](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Passando dalla scheda con meno memoria a quella con più memoria, la capacità totale è aumentata di sei volte e il numero di agenti gestiti è diventato **19 volte maggiore**. Ogni scheda ospitava una sola copia del modello. La memoria libera dopo il caricamento del modello ospitava le sessioni aggiuntive. Le sessioni condividevano comunque le risorse di calcolo e la larghezza di banda della memoria. Ai rispettivi carichi di prova, ciascun agente sulla 4500 generava testo più rapidamente di un agente sulla 6000, ma la 6000 gestiva 29 agenti simultanei in più.

| Modello RTX PRO e VRAM | Agenti che hanno completato tutti i turni | Velocità di generazione per agente a quel carico |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Dato non riportato |
| **4000 · 24 GB** | 5 | Dato non riportato |
| **4500 · 32 GB** | 9 | Circa 61 token/s |
| **5000 · 48 GB** | 16 | Dato non riportato |
| **6000 Max-Q · 96 GB** | 38 | Circa 19 token/s |

{{< figure src="agent-capacity.webp" alt="Sulle cinque schede RTX PRO, gli agenti eseguiti in parallelo che completano tutti i turni passano da 2 a 5, 9, 16 e 38." caption="Sessioni completate con un solo modello da 9B condiviso e una finestra di contesto di 64K per agente." >}}

## Perché gli utenti aspettano anche quando il modello è già caricato

Il **tempo al primo token** misura l’attesa tra l’invio di una richiesta e l’arrivo della prima parte della risposta. Nella prova con 64 richieste simultanee a vLLM, ogni utente ha inviato 1.024 token e ne ha richiesti 256 in risposta. Con Gemma 4 31B, l’attesa per il primo token è passata **da 29 secondi sulla 5000 da 48 GB a 2,3 secondi sulla 6000 da 96 GB**. Per un team che aspetta davanti al terminale, quei 26,7 secondi contano più della velocità con cui viene generato il resto di una risposta breve. [Benchmark del server condiviso](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

La scheda da 32 GB mostra come si forma la coda con un modello diverso. Dopo il caricamento del modello da 27B, la 4500 aveva spazio per circa **65.000 token** nella cache di chiavi e valori (KV). Questa cache conserva le chiavi e i valori dei token precedenti, evitando al modello di ricalcolarli a ogni passaggio. Se tutte e 64 le richieste raggiungessero contemporaneamente la lunghezza massima, totalizzerebbero **81.920 token**, ossia 64 × (1.024 + 256). I soli prompt totalizzavano 65.536 token, già vicini alla capacità stimata e arrotondata della cache. L’attesa per il primo token ha raggiunto **24,2 secondi**. La pressione sulla cache spiega in parte il ritardo, anche se le schede differiscono per risorse di calcolo e larghezza di banda. Questi tempi sono esempi riferiti a carichi specifici. Il benchmark non specifica quale statistica di latenza sia stata usata, quante esecuzioni siano state effettuate o come fosse configurata la cache. [Come funziona la cache KV secondo vLLM](https://docs.vllm.ai/en/latest/design/paged_attention/)

Per un confronto diretto, la tabella e il grafico qui sotto riportano i risultati di **Gemma 4 31B** su entrambe le schede.

| Modello RTX PRO e VRAM | Tempo al primo token con 64 richieste |
|---|---:|
| **5000 · 48 GB** | 29 secondi |
| **6000 Max-Q · 96 GB** | 2,3 secondi |

{{< figure src="first-token-wait.webp" alt="Attesa per il primo token con Gemma 4 31B e 64 richieste: 29 secondi sulla PRO 5000 e 2,3 secondi sulla PRO 6000." caption="Stesso modello e stesse lunghezze delle richieste su entrambe le schede. Le barre più corte indicano tempi di attesa inferiori." >}}

## Quando 24 GB e 32 GB fanno la differenza per un singolo lavoro

Per la chat interattiva, verifica prima se il modello **entra interamente nella memoria della GPU**. Tutte e cinque le schede sono state provate sulla stessa workstation Dell Precision con processore Xeon e 128 GB di RAM di sistema. La scheda da 96 GB era la RTX PRO 6000 Blackwell Max-Q Workstation Edition. Per eseguire Qwen 27B a 4 bit servivano circa 16,6 GB. Con la RTX PRO 2000 da 16 GB, la CPU ha svolto parte del lavoro. Sulla RTX PRO 4000 da 24 GB, il modello è entrato per intero nella GPU. La velocità di generazione è passata **da 12,9 a 32,3 token al secondo**, circa 2,5 volte quella iniziale. La scheda da 96 GB ha raggiunto circa 80 token al secondo nella stessa prova di chat. [Benchmark con un solo utente](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| Modello RTX PRO e VRAM | Dove è stato eseguito il modello a 4 bit | Velocità di generazione di Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU e CPU | 12,9 token/s |
| **4000 · 24 GB** | Solo GPU | 32,3 token/s |
| **6000 Max-Q · 96 GB** | Solo GPU | Circa 80 token/s |

{{< figure src="chat-output.webp" alt="Con un solo utente, Qwen 27B genera 12,9, 32,3 e circa 80 token al secondo sulle tre GPU RTX PRO." caption="Una sessione di chat con precisione a 4 bit. La scheda da 16 GB ha richiesto anche l’intervento della CPU." >}}

### Cosa guadagni passando da 32 GB a 48 GB?

Nel confronto con **llama.cpp**, entrambe le schede hanno ospitato gli stessi sei degli otto modelli provati. La 5000 da 48 GB è risultata più veloce sia nell’elaborazione del prompt sia nella generazione della risposta. Il confronto non specifica a quale modello si riferisca ciascuna percentuale. Il modello successivo tra quelli in prova richiedeva circa 60 GB. Un carico ipotetico da 40 GB darebbe alla scheda da 48 GB un chiaro vantaggio in termini di capacità. Per approfondire precisione e contesto, consulta la [guida all’hardware da 32 GB per Qwen](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Fase dell’inferenza | Aumento della velocità della 5000 rispetto alla 4500 |
|---|---:|
| **Elaborazione del prompt** | Circa 30% |
| **Generazione della risposta** | Circa 44% |

{{< figure src="phase-speed.webp" alt="La PRO 5000 da 48 GB elabora i prompt a una velocità superiore di circa il 30% e genera le risposte a una velocità superiore di circa il 44% rispetto alla PRO 4500 da 32 GB." caption="Ogni percentuale confronta la stessa fase sulle due schede. Un aumento del 44% della velocità di generazione non riduce del 44% la durata del lavoro." >}}

### Quale scheda completa tutti e nove i video?

Nella generazione video, il criterio di riuscita è più netto. La prova con **LTX 2.5** in ComfyUI combinava tre risoluzioni con durate di 5, 10 e 20 secondi. Un video veniva conteggiato solo se l’intero lavoro si svolgeva sulla scheda. Inizialmente, la scheda da 16 GB ha prodotto un video a 720p trasferendo i dati dalla RAM di sistema man mano che servivano. Disattivare questa modalità ha fatto emergere il limite di memoria. [Benchmark di generazione video](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Video completati usando solo la GPU | Esito della prova |
|---|---:|---|
| **2000 · 16 GB** | 0 su 9 | Anche il lavoro meno impegnativo superava la memoria della GPU. |
| **4000 · 24 GB** | 6 su 9 | Tre lavori superavano ancora il limite. |
| **4500 · 32 GB** | 9 su 9 | Generare 20 secondi di video a 1080p ha richiesto quasi nove minuti. |

{{< figure src="gpu-only-clips.webp" alt="Lavori di generazione video completati usando solo la GPU, su nove: zero sulla PRO 2000, sei sulla 4000 e nove sulla 4500." caption="Tre risoluzioni e tre durate in ComfyUI. Il conteggio comprendeva solo i video generati interamente sulla GPU." >}}

Se produci abitualmente video di 20 secondi, usane uno per valutare la scheda prima dell’acquisto. Il dato dei nove minuti riguarda un solo video. Il conteggio mostra quali schede hanno completato tutte le prove e non riporta i tempi delle altre combinazioni di risoluzione e durata.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Quanta energia serve per completare un lavoro?

La misura in **token per joule** indica quanto testo genera una GPU con una data quantità di energia. Nella chat con un solo utente e un modello da 9B, le quattro schede con meno memoria hanno prodotto **da 76 a 79 token per joule**, contro **51** sulla 6000. A questi livelli di efficienza, per generare 1.000 token servono circa **13 joule** sulle schede con meno memoria e **20 joule** sulla 6000. Questi valori riguardano l’energia assorbita dalla scheda GPU, misurata con NVIDIA SMI. Una misura alla presa includerebbe anche i consumi della CPU e delle ventole e le perdite dell’alimentatore. [Benchmark energetico](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Definizioni NVIDIA sulla potenza assorbita dalla scheda](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Con il carico di 64 utenti, le quattro schede con meno memoria hanno prodotto circa 15 token per joule, contro circa 10 sulla 6000. La 4500 ha registrato il minor consumo di energia della GPU per immagine o video completato tra i risultati riportati. La 2000 non ha completato alcun video usando solo la GPU, quindi un confronto in joule tra tutte e cinque le schede sullo stesso video generato interamente sulla GPU sarebbe fuorviante.

| Efficienza energetica della scheda GPU | Dalla RTX PRO 2000 alla 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Chat con un solo utente e modello da 9B** | 76–79 token/J | 51 token/J |
| **Inferenza per 64 utenti** | Circa 15 token/J | Circa 10 token/J |

{{< figure src="energy-efficiency.webp" alt="Efficienza energetica della GPU nella chat con un solo utente e nell’inferenza per 64 utenti, misurata in token generati per joule per ciascun gruppo di schede." caption="Valori più alti indicano più testo generato per joule di energia consumata dalla GPU. L’intervallo 76–79 copre le quattro schede con meno memoria." >}}

Per un servizio condiviso, valuta l’energia per risposta insieme al tempo di attesa accettabile per gli utenti. Un video che può finire durante la notte e un assistente di programmazione che blocca il lavoro nell’editor hanno scadenze diverse.

## Cos’altro indicano le misurazioni?

**Per due schede da 48 GB si stimano 32 sessioni di agenti. Una sola scheda da 96 GB ne ha completate 38.** Supponiamo che ciascuna 5000 esegua una copia indipendente del modello da 9B e che le richieste si distribuiscano equamente tra le due. Raddoppiando le 16 sessioni misurate, si stimano 32 sessioni completate per la coppia. Da sola, la 6000 ne ha completate 38, sei in più, circa il 19% sopra la stima. La riproduzione della sessione registrata è stata eseguita solo su configurazioni a scheda singola. Suddividere un unico modello tra due GPU costituisce una configurazione diversa.

| Configurazione per la riproduzione della sessione con il modello da 9B | Sessioni | Origine del dato |
|---|---:|---|
| **Una 5000 da 48 GB** | 16 | Misurate |
| **Due 5000 da 48 GB** | 32 | Stimate, 16 per ogni copia indipendente del modello |
| **Una 6000 Max-Q da 96 GB** | 38 | Misurate |

{{< figure src="agent-deployment-options.webp" alt="Su una scheda da 48 GB, 16 agenti hanno completato tutti i turni. Su una scheda da 96 GB ne hanno completati 38. Per due schede indipendenti da 48 GB si stimano 32 agenti." caption="La barra tratteggiata rappresenta una stima. I tempi di coda, la potenza assorbita e la velocità per agente nella configurazione a due schede richiedono ancora una prova." >}}

**Una velocità di generazione superiore del 44% fa risparmiare meno del 44% del tempo.** Supponiamo che sulla 4500 un lavoro richieda 50 secondi per elaborare il prompt e 50 secondi per generare la risposta. Se gli aumenti di velocità misurati, del 30% e del 44%, valgono entrambi per il tuo modello, lo stesso lavoro sulla 5000 richiede circa **73 secondi** (50 ÷ 1,30 per il prompt più 50 ÷ 1,44 per la risposta). Il risparmio è di circa 27 secondi, al netto dell’attesa in coda e del caricamento del modello. Cronometra entrambe le fasi del tuo lavoro prima di valutare il costo del passaggio.

**Per questi carichi di lavoro testuali, considera che la 6000 richiede circa la metà in più di energia della GPU per token.** L’energia per token è il reciproco dei token per joule. A parità di token generati con il modello da 9B, dividendo 76–79 per 51 si ottiene un **consumo energetico della GPU superiore del 49–55%** sulla 6000. I dati per 64 utenti danno una stima simile: 15 ÷ 10, ovvero circa **il 50% in più**. Un’attesa più breve per il primo token ha comunque valore per un team con molte richieste. Il calcolo esclude sia il costo dell’elettricità sia le ore di inattività.

## Quale RTX PRO sceglierei?

Per **una sessione di chat con un modello da 27B a 4 bit**, sceglierei la 4000 da 24 GB. Per **la chat a 8 bit e tutti i lavori di generazione video**, sceglierei la 4500 da 32 GB. La 5000 da 48 GB ha senso quando un carico specifico supera i 32 GB o quando da dieci a 16 agenti devono completare contemporaneamente la riproduzione della sessione usata nel test. Tra le schede provate, la 6000 da 96 GB si è distinta con il carico di 64 utenti su Gemma e con i modelli che superano i 48 GB.

Prima di acquistare, registra la lunghezza in token del tuo prompt più lungo, il picco di sessioni simultanee e quanti secondi i tuoi utenti sono disposti ad aspettare prima di vedere il primo testo. Riproduci quel carico con il modello e la precisione che intendi usare. Per il video, includi il tuo clip più lungo e verifica se il motore di rendering ha usato la RAM di sistema. A ogni ripetizione usa lo stesso file del modello, la stessa versione del software di esecuzione e la stessa precisione della cache. Per il confronto tra le cinque schede non sono disponibili questi dettagli né la variabilità tra le esecuzioni. Scegli la scheda con meno memoria tra quelle che rispettano i tuoi tempi.

### Trova su Amazon i modelli di GPU provati

Verifica la VRAM e l’edizione nella scheda prodotto, soprattutto per la **5000 da 48 GB** e la **6000 Max-Q**. In qualità di affiliato Amazon, percepisco commissioni sugli acquisti idonei.

| RTX PRO Blackwell | Scheda prodotto su Amazon USA |
|---|---|
| **2000** | [RTX PRO 2000 da 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000 da 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500 da 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000 da 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition da 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Riferimenti {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Pubblicato il 28 novembre 2026. Configurazione della workstation, carichi di lavoro e misurazioni alla base di tabelle e grafici. PNY ha fornito l’hardware per il confronto.
- [Specifiche delle GPU NVIDIA RTX PRO per desktop](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Gamma di prodotti e capacità di memoria.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Come il motore di attenzione organizza chiavi e valori nella memoria della GPU.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definizioni delle misure di potenza assorbita dalla scheda.
