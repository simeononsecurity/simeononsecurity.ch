---
title: "CompTIA Network+ N10-009: Diagnosi di rete e ambito della modifica"
date: 2023-07-27
lastmod: 2027-01-01
toc: true
draft: false
description: "Verifica un’ipotesi, limita la correzione e controlla il servizio per gli utenti coinvolti e per quelli non coinvolti."
genre: ["Formazione IT", "Risoluzione dei problemi di rete", "Certificazione di rete", "Formazione IT", "Reti di computer", "Competenze informatiche", "Conoscenze tecniche", "Professionisti IT", "Concetti di rete", "Supporto di rete"]
tags: ["metodologia di risoluzione dei problemi di rete", "problemi di rete", "Professionisti IT", "OSI model", "strumenti di rete", "Fasi di risoluzione dei problemi", "prestazioni della rete", "Competenze informatiche", "risoluzione dei problemi", "diagnostica di rete", "documentare la risoluzione dei problemi", "configurazione di rete", "collaborazione con gli utenti", "regolamenti governativi", "standard di settore", "PCI DSS", "HIPAA", "GDPR", "Documentazione di rete", "miglioramento continuo", "base di conoscenza della rete", "funzionalità del sistema", "misure preventive", "ottimizzazione delle prestazioni di rete", "Strumenti per la risoluzione dei problemi di rete", "connettività di rete", "Corso di formazione IT", "processo di risoluzione dei problemi di rete", "tecniche di risoluzione dei problemi di rete", "Le migliori pratiche di supporto alla rete", "Guida alla risoluzione dei problemi di rete"]
cover: "/img/cover/An_illustration_depicting_a_network_engineer_u.webp"
coverAlt: "Un'illustrazione che raffigura un ingegnere di rete che utilizza una lente di ingrandimento per analizzare le connessioni di rete e risolvere i problemi."
coverCaption: "Liberate le vostre capacità di risoluzione dei problemi di rete"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Torna al corso Network+](/network-plus-start)

## Introduzione

La risoluzione dei problemi di rete è un'abilità cruciale per i professionisti dell'IT per identificare e risolvere i problemi nelle reti di computer. Che si tratti di una connessione Internet lenta, di interruzioni di rete o di problemi di connettività, la **risoluzione dei problemi di rete** consente di **diagnosticare** e **riparare** questi problemi in modo efficace. In questo articolo esploreremo la **metodologia** alla base della risoluzione dei problemi di rete, compresi i passaggi necessari e gli strumenti utilizzati.

______

## Identificare il problema

Il primo passo nella risoluzione dei problemi di rete è **identificare il problema**. Ciò comporta la **raccolta di informazioni**, le **domande agli utenti** e la **determinazione dei sintomi**. Per raccogliere informazioni, si può iniziare chiedendo agli utenti interessati il problema che stanno riscontrando. La comprensione dei sintomi e della portata del problema è fondamentale per restringere le possibili cause.

Durante questa fase, è essenziale documentare le informazioni raccolte, compresi i dispositivi interessati, la configurazione di rete e gli eventuali messaggi di errore. La **documentazione corretta** aiuta a mantenere un approccio organizzato e consente una **collaborazione efficiente** con altri membri del team o con il supporto esterno, se necessario.

______

## Stabilire una teoria della causa probabile

Una volta raccolte le informazioni necessarie, il passo successivo è quello di **stabilire una teoria della causa probabile**. Ciò comporta la considerazione di più approcci e l'utilizzo del **modelloOSI** come quadro di riferimento per la risoluzione dei problemi.

Il modello **OSI (interconnessione di sistemi aperti)** è un modello concettuale che descrive come i diversi protocolli di rete interagiscono e consentono la comunicazione tra i dispositivi. È composto da sette livelli: **Fisico, Data Link, Rete, Trasporto, Sessione, Presentazione e Applicazione**. Analizzando i sintomi e identificando il livello interessato, è possibile restringere le cause potenziali.

Ad esempio, se il problema è legato alla connettività Internet, potrebbe essere causato da un problema al livello **Rete**, come un indirizzamento IP errato o problemi di routing. Utilizzando il modello OSI, è possibile sviluppare una teoria sulla probabile causa e concentrare gli sforzi di risoluzione dei problemi di conseguenza.

______

## Verificare la teoria per determinare la causa

Una volta stabilita la teoria della causa probabile, è il momento di **testare la teoria** per determinare la causa effettiva del problema. Questa fase prevede un approccio sistematico per **confermare o ristabilire** le teorie sviluppate durante la fase precedente.

A seconda della natura del problema, è possibile utilizzare vari **strumenti di risoluzione dei problemi di rete** per raccogliere ulteriori informazioni e convalidare le proprie teorie. Questi strumenti possono includere **ping**, **traceroute**, **analizzatori di rete** e **scanner di porte**. Utilizzando questi strumenti, è possibile eseguire test per verificare la connettività, analizzare il traffico di rete e identificare eventuali anomalie.

Durante questa fase, è importante **documentare i risultati** e aggiornare la teoria della causa probabile, se necessario. Questa documentazione aiuta a mantenere una **base di conoscenza** delle fasi di risoluzione dei problemi e consente una **risoluzione più rapida** di problemi simili in futuro.

______

## Stabilire un piano d'azione

Una volta confermata la teoria della causa, il passo successivo è quello di **stabilire un piano d'azione** per risolvere il problema. Questo piano deve includere le fasi, le procedure e le risorse necessarie per risolvere il problema. È importante considerare i **potenziali effetti** della soluzione proposta sulla rete e sui suoi utenti.

In alcuni casi, la soluzione può comportare modifiche alla configurazione, la sostituzione dell'hardware difettoso o l'aggiornamento del firmware o del software. È fondamentale seguire le **migliori pratiche** e aderire a qualsiasi **regolamento governativo** o **standard industriale** pertinente durante il processo di risoluzione dei problemi. Applica **PCI DSS** ai sistemi di pagamento interessati e gli obblighi di **HIPAA** o **GDPR** pertinenti ai dati. Documenta i controlli richiesti e verificali dopo la modifica. [Requisiti PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/) · [Regola di sicurezza HIPAA](https://www.hhs.gov/hipaa/for-professionals/security/index.html) · [Articolo 32 del GDPR](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679)

### Pianifica una correzione circoscritta e il suo ripristino {#plan-a-scoped-repair}

Il registro approvato del laboratorio mostra che un ambito DHCP distribuisce il resolver DNS sbagliato. Un ambito vicino sullo stesso server distribuisce ancora il resolver approvato. L’assistenza è autorizzata a correggere l’ambito interessato. Quali utenti potrebbero risentire di una modifica all’intero server? Quale evidenza richiederebbe il ripristino?

Registra il valore precedente dell’opzione e l’ambito interessato. Modifica solo quell’ambito. Controlla un nuovo lease, la risoluzione dei nomi e l’attività iniziale dell’utente. Ripeti il controllo del servizio dall’ambito non interessato. Se il servizio peggiora, fermati e usa la procedura di ripristino approvata. Registra entrambi i risultati prima di chiudere il ticket.

______

## Attuare la soluzione o risolvere il problema

Dopo aver stabilito un piano d'azione, è possibile procedere alla **attuazione della soluzione** in base alla linea d'azione scelta. Questa fase prevede l'esecuzione dei passaggi necessari per risolvere il problema e ripristinare la normale funzionalità della rete.

Durante l'implementazione, è importante **monitorare i progressi** e verificare che le modifiche previste abbiano l'effetto sperato. Se la soluzione iniziale non funziona o se si incontrano problemi imprevisti, potrebbe essere necessario **escalare il problema** a un livello di supporto superiore, come i tecnici di rete o il supporto del fornitore.

______

## Verifica della piena funzionalità del sistema

Una volta implementata la soluzione, è essenziale **verificare la piena funzionalità del sistema**. Questa fase assicura che il problema sia stato risolto e che la rete funzioni come previsto. È possibile eseguire test per convalidare la connettività, verificare eventuali errori residui e valutare le prestazioni complessive della rete.

Inoltre, è fondamentale **attuare misure preventive** per evitare problemi simili in futuro. Ciò può includere l'**aggiornamento della documentazione**, la **configurazione degli strumenti di monitoraggio** o la **fornitura di formazione agli utenti** sulle migliori pratiche per l'utilizzo della rete e la risoluzione dei problemi.

______

## Documentare i risultati, le azioni, i risultati e le lezioni apprese

Infine, è importante **documentare** tutti i risultati, le azioni intraprese, i risultati e le lezioni apprese durante il processo di risoluzione dei problemi. Questa documentazione serve come **riferimento** per i futuri scenari di risoluzione dei problemi e contribuisce al **miglioramento continuo** delle operazioni di rete.

Mantenendo una **base di conoscenza** dei problemi passati e delle relative risoluzioni, è possibile semplificare il processo di risoluzione dei problemi ed evitare di ripetere gli stessi passaggi. La documentazione consente inoltre un'efficace **condivisione delle conoscenze** all'interno del team e garantisce il mantenimento dell'esperienza collettiva.

______

## Conclusione

La risoluzione dei problemi di rete è un processo sistematico che prevede l'identificazione e la risoluzione dei problemi nelle reti di computer. Seguendo una metodologia ben definita, i professionisti IT possono diagnosticare e risolvere efficacemente i problemi di rete, riducendo al minimo i tempi di inattività e garantendo prestazioni di rete ottimali.

Ricordate di raccogliere informazioni, stabilire teorie basate sul modello OSI, testare tali teorie, creare un piano d'azione, implementare le soluzioni, verificare la funzionalità del sistema e documentare l'intero processo. Seguendo questi passaggi e utilizzando gli strumenti giusti, potrete diventare abili risolutori di problemi di rete.

## Scegliere da dove iniziare le prove (obiettivo 5.1)

PC-A non apre un sito su SRV1. Chiedi cosa è cambiato, conferma il sintomo e verifica cause semplici come un cavo scollegato o un nome errato. Registra separatamente i guasti indipendenti per evitare che una riparazione ne nasconda un altro.

| Approccio | Prima verifica | Cosa determina il passo successivo? |
|---|---|---|
| **Dal basso verso l’alto** | Esamina lo stato del collegamento e il cablaggio. | Se il collegamento funziona, verifica la VLAN di accesso e le impostazioni IP. |
| **Dall’alto verso il basso** | Leggi l’errore applicativo e confronta il nome richiesto con quello previsto. | Un errore di risoluzione suggerisce di verificare le impostazioni del risolutore e la raggiungibilità del DNS. |
| **Dividi e conquista** | Prova un servizio noto per accettare richieste tramite indirizzo IP. | Se funziona, controlla risoluzione dei nomi e impostazioni applicative. Altrimenti verifica gateway, rotta e regole di filtraggio. |

Un ping fallito ammette più spiegazioni. Prima di concludere che il percorso è interrotto, verifica se la destinazione risponde normalmente a ICMP.

### Decidere quando coinvolgere un responsabile (obiettivo 5.1)

Due utenti chiamano dopo uno spostamento di scrivanie. Il primo non vede accesa la spia di collegamento. Il secondo raggiunge l’applicazione per indirizzo ma riceve un errore di risoluzione. Apri segnalazioni separate e riproduci ogni sintomo nel laboratorio autorizzato quando possibile.

Nel primo caso un cavetto di rete verificato ripristina il collegamento e l’utente completa una transazione. Registra la sostituzione, etichetta il cavo guasto e aggiorna il piano di cablaggio. Nel secondo il risolutore configurato restituisce una risposta inattesa. Se modificare la zona supera i tuoi permessi, coinvolgi il responsabile DNS. Includi richiesta, record previsto, risposta ottenuta, data e ora e impatto operativo. Tieni aperta la segnalazione finché l’utente non completa l’attività iniziale tramite il nome.

## Passaggi successivi

Prosegui con [Risoluzione dei problemi di collegamento via cavo (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) o torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 27: metodo di diagnosi

Estendi la [topologia condivisa del corso](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva lo stato iniziale come `27-before`.

**Configura e verifica:** Crea uno schema, una configurazione, una cattura, un log, un ticket o un rapporto di test. Includi ambito, sicurezza, stato iniziale, ipotesi, test, approvazione, annullamento della modifica, verifica, conferma dell’utente, passaggio al supporto e documentazione. Collega ogni scelta a R1, R2, SW1, SW2, AP1, SRV1 o un dispositivo finale. Annota il risultato atteso e quello osservato.

### Introdurre un guasto e ripristinare il servizio

Usa un guasto scelto da un compagno. Verifica prima un’ipotesi errata, correggi la causa sostenuta dai dati e ripristina lo stato iniziale.

### Consegna e criterio di superamento

Consegna **`27-network-troubleshooting-methodology.md`** con scopo, nodi interessati, rischio, procedura per annullare la modifica e riscontri dello stato iniziale, del guasto, del ripristino e della rimozione delle modifiche di prova.

**Superato:** Il rapporto tratta ogni argomento, dimostra la diagnosi e conferma che il servizio è tornato disponibile e le modifiche di prova sono state rimosse.

[Tappa precedente](/network-plus/network-plus-course-network-software-tools-commands/) | [Tappa successiva (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)

### Procedura ripetibile ed esempio di ticket

Imposta il gateway di PC-A su `10.10.10.254` per introdurre il guasto di laboratorio. Confronta il valore con la configurazione iniziale. Se il test per indirizzo diretto fallisce, esamina il percorso di rete prima del DNS. Esempio di apertura del ticket: `scope PC-A beyond local subnet, safety no production access, baseline gateway 10.10.10.1, direct-IP test failed, observed gateway 10.10.10.254, gateway mismatch supported by ipconfig`. Correggi il gateway, verifica SRV1 e l’interfaccia di loopback di R2, registra la conferma dell’utente e ripristina il file iniziale.

### Decidere se chiudere il ticket (obiettivo 5.1)

Usa i risultati forniti per una filiale simulata. SRV1 ospita `portal.lab.example` e risponde normalmente a ICMP. Ripristinando il gateway di PC-A a `10.10.10.1`, PC-A raggiunge SRV1 a `10.10.30.10` e l’interfaccia di loopback di R2 a `198.51.100.1`. L’utente riceve ancora un errore di risoluzione dei nomi. Registra il ripristino della connettività IP e lascia aperto il ticket. Confronta il server DNS configurato e il record atteso con la risposta effettiva. Inoltra al responsabile del DNS se non sei autorizzato a correggere il record.

Il responsabile del DNS corregge il record di prova. PC-A risolve il nome nell’indirizzo di SRV1 e l’utente completa l’attività iniziale. Registra risultato e ora del test per indirizzo, la risposta DNS corretta, il risultato dell’applicazione e la conferma dell’utente. Aggiorna le note sullo stato iniziale o l’avviso di gateway errato. Chiudi il ticket dopo aver salvato le prove del ripristino e della rimozione delle modifiche di prova.

### Riferimento principale

- [Obiettivi dell’esame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi attuali di N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
