---
title: "Fine del supporto per Dev Home e configurazione di Dev Drive in Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft ha terminato il supporto per Dev Home a maggio 2025. Configura Dev Drive nelle impostazioni di Windows 11."
tags: ["Casa del sviluppatore", "Unità Dev", "Sviluppo di Windows", "flusso di lavoro dello sviluppo", "widget personalizzabili", "configurazione della macchina", "Integrazione con GitHub", "stoccaggio ottimizzato", "Sviluppatori Windows", "flusso di lavoro ottimizzato", "gestione del codice", "monitoraggio del progetto", "ottimizzazione dello stoccaggio", "strumenti di sviluppo", "produttività degli sviluppatori", "Ambiente Windows", "Formato del volume ReFS", "ottimizzazione delle prestazioni", "prestazioni del file system", "Repository GitHub", "soluzione di stoccaggio", "Windows 11", "gestione dell'archiviazione", "collaborazione efficiente", "attività di sviluppo", "strumenti di produttività", "Documenti per sviluppatori di Windows", "efficienza dello sviluppo", "ottimizzazione del flusso di lavoro", "Ambiente di sviluppo Windows"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Un disegno raffigura uno sviluppatore al lavoro al computer."
coverCaption: ""
---

Microsoft ha terminato il supporto per Dev Home a maggio 2025. Dev Drive è ancora disponibile in Windows 11. Puoi creare un'unità di sviluppo dalle **Impostazioni di Windows** senza installare Dev Home.

{{< section-alias "dev-drive-archiviazione-migliorata-per-gli-sviluppatori-windows" "caratteristiche-principali-di-dev-drive" >}}

## Configurare Dev Drive nelle impostazioni di Windows 11

Dev Drive è un volume di archiviazione basato su ReFS (Resilient File System), ottimizzato per le attività di sviluppo. Servono Windows 11 con build 22621.2338 o successiva, autorizzazioni di amministratore locale e almeno 50 GB di spazio libero sul disco. Microsoft indica 8 GB di memoria come requisito minimo e ne consiglia 16.

1. Apri **Impostazioni** > **Sistema** > **Archiviazione** > **Impostazioni di archiviazione avanzate** > **Dischi e volumi**. Seleziona **Crea unità di sviluppo**.
2. Seleziona **Crea nuovo VHD** per configurare un disco rigido virtuale senza ridimensionare una partizione. Immetti un nome, scegli una cartella nel tuo profilo utente e imposta una capacità di almeno 50 GB. Microsoft consiglia il formato **VHDX** e il tipo **Espansione dinamica**. Segui le istruzioni sullo schermo per creare il volume.
3. Apri **Questo PC** in Esplora file e verifica che la nuova unità sia visibile. Usala per i repository del codice sorgente, le cache dei pacchetti e i file prodotti dalla compilazione. Lascia le applicazioni, come l'editor, nell'unità abituale.

Per usare una partizione fisica, scegli **Ridimensiona un volume esistente** per liberare spazio oppure seleziona l'opzione per lo spazio non allocato sul disco, se compare. Servono almeno 50 GB di spazio non allocato. Esegui il backup dei file prima di ridimensionare il volume. Imposta l'etichetta, la lettera dell'unità e le dimensioni del nuovo volume. Windows contrassegna il nuovo volume come unità di sviluppo durante la formattazione. Windows non supporta la conversione sul posto di un volume esistente. Riformattare un volume ne cancella il contenuto.

Se manca l'opzione **Crea unità di sviluppo**, verifica la disponibilità di aggiornamenti per Windows e riavvia il PC. Se il PC è gestito dall'azienda, chiedi all'amministratore se i criteri consentono l'uso di Dev Drive.

{{< section-alias "dev-home-il-centro-di-controllo-per-gli-sviluppatori-di-windows" "caratteristiche-principali-di-dev-home" >}}

## A cosa serviva Dev Home

Dev Home era un dashboard per chi sviluppava in Windows. I widget mostravano l'attività di CPU, GPU, memoria, rete e GitHub. Gli strumenti di configurazione del computer semplificavano l'installazione di app, la clonazione di repository, l'applicazione di una configurazione WinGet e la creazione di un'unità di sviluppo. Il [video di lancio del 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) presenta la precedente app Dev Home.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "conclusione" >}}

## Riferimenti

- [Microsoft Learn: documentazione archiviata di Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: configurare Dev Drive in Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
