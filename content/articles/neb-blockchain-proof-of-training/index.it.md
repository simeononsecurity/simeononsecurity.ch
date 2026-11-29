---
title: "La prova di addestramento di NEB produce risultati scientifici utili?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Valuta la blockchain di NEB attraverso i suoi modelli Kepler e TESS, un test di controllo fallito sulle stelle meno luminose e le evidenze necessarie per un uso scientifico duraturo."
genre: ["Blockchain", "Apprendimento automatico", "Astronomia"]
tags: ["Neural Engine Byte", "Prova di addestramento di NEB", "Kepler", "TESS", "Classificatori per l’astronomia", "Prova di lavoro utile"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Confronto tra 56 segnalazioni di eclissi nelle curve di luce reali e 319 segnalazioni nel controllo con inversione di segno."
coverCaption: ""
---

Neural Engine Byte (NEB) produce **modelli disponibili per un esame indipendente**. Il test più solido pubblicato dal progetto mostra anche dove il modello smette di essere utile. Su segnali telescopici tenuti fuori dall’addestramento, il modello di NEB per il Transiting Exoplanet Survey Satellite (TESS) ha individuato 223 eclissi su 250. Su un campione di stelle meno luminose, lo stesso modello ha segnalato più eclissi nel controllo con rumore che nelle osservazioni reali. Per un astronomo, questi risultati giustificano una prova del modello gratuito. Per chi valuta se sostenere anni di costi dell’elettricità per il mining, resta da dimostrare che ci sia una domanda per i risultati prodotti. [Esperimento TESS del progetto e test di controllo](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Cosa lascia la prova di addestramento di NEB dopo un blocco

La **prova di addestramento** lega l’idoneità a ricevere una ricompensa per il mining a un calcolo sui dati di addestramento. NEB usa l’aritmetica dei numeri interi, così gli altri nodi riproducono esattamente il risultato. Una funzione di hash chiamata BLAKE3 trasforma il risultato e la chiave del tentativo in un biglietto numerico. Soddisfare la soglia di rete meno restrittiva produce una quota idonea. Soddisfare la soglia più restrittiva per il blocco permette al miner di proporre un blocco. [Regole di NEB per le quote](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

La rete principale di NEB è entrata in funzione il 18 novembre 2026 con due **classificatori**, piccole reti neurali addestrate ad assegnare etichette ai segnali. Il modello Kepler distingue i possibili transiti planetari dai falsi positivi. Un transito è un calo della luminosità di una stella quando un oggetto le passa davanti. Il modello TESS distingue i segnali simili a eclissi da quelli spuri. Ogni modello ha i propri pesi, ossia i valori appresi durante l’addestramento. I blocchi alternano i due insiemi di dati. [Specifica della rete principale](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Architettura dei modelli](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| Dalla GPU a un modello riutilizzabile | Cosa stabilisce il protocollo |
|---|---|
| **Tentativo** | L’intestazione di un blocco candidato seleziona 16 campioni. Il gradiente di addestramento calcolato su questi campioni, che indica una correzione proposta per i pesi, contribuisce a determinare un biglietto della lotteria. |
| **Quota per la blockchain** | Un biglietto che soddisfa il requisito di rete per le quote è idoneo all’inclusione. Le quote soggette a requisiti meno restrittivi, che il pool usa per la propria contabilità, hanno un’altra funzione. |
| **Aggiornamento del modello** | Un blocco elenca le quote idonee del turno precedente. I nodi ne riproducono il contributo e aggiornano i pesi associati. Se l’elenco è vuoto, i pesi restano invariati. |
| **Esportazione** | Un nodo rende disponibili i dati del modello tramite la chiamata `getmodel`. I ricercatori usano istantanee del modello per assegnare punteggi a osservazioni distinte e confrontare i metodi. |

La distinzione conta quando si valuta il costo dell’elettricità. A parità di stato del modello, i miner memorizzano nella cache i risultati esatti dei calcoli sui singoli campioni e li riusano nei tentativi successivi. Più tentativi aumentano le possibilità di vincere. Da questo non segue un aumento proporzionale dell’apprendimento. Il consenso verifica il calcolo. La **validazione indipendente** misura il valore scientifico. [Regole per le quote e gli aggiornamenti](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Libro bianco sul riuso e sulle ipotesi](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Interfaccia del nodo](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## Dove regge il risultato astronomico

Il progetto ha valutato l’istantanea del modello TESS al **blocco 11 457** su 1860 segnali tenuti fuori dall’addestramento. Una regola che classifica tutti i segnali come spuri ottiene l’86.6% di risposte corrette perché nel campione prevalgono i segnali spuri. NEB ha raggiunto il 95.0%. I conteggi degli errori sono più informativi del punteggio complessivo. [Valutazione del modello TESS e preparazione dei dati](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| Sui segnali tenuti fuori dall’addestramento | Risultato |
|---|---:|
| **Eclissi note individuate** | 223 su 250 |
| **Eclissi note sfuggite al modello** | 27 su 250 |
| **Segnali spuri segnalati per la verifica** | 66 su 1610 |
| **Percentuale di segnalazioni corrispondenti a un’eclissi nota** | 223 su 289, circa il 77% |

Su **1977 stelle meno luminose**, i cui dati sono stati elaborati con una procedura diversa, un test di controllo ha messo in evidenza un punto debole. Il gruppo ha invertito il segno di ogni curva di luce. Un calo reale diventa così un picco. Eppure il modello ha classificato come eclissi 319 segnali nelle curve invertite e solo 56 in quelle reali. Per questo campione, sottoporre tutte le segnalazioni del modello a un astronomo sprecherebbe il poco tempo disponibile per le verifiche. [Test di controllo sulle stelle meno luminose](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

Il progetto ha poi esaminato i pixel delle immagini originali per verificare da dove provenisse il calo di luminosità. In due sessioni di analisi, il gruppo ha segnalato **sei binarie a eclisse**, coppie di stelle che passano l’una davanti all’altra. Cinque erano già in catalogo. Le verifiche sui pixel hanno fornito la prova decisiva. Il programma separato `neb-sky` analizza altre curve di luce usando i thread della CPU. Anche i programmi di mining del progetto offrono questa ricerca come funzione facoltativa. Il solo fatto di estrarre un blocco non dimostra la partecipazione alla ricerca. [Risultati del progetto](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Versione del programma per la ricerca nel cielo](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## Cosa renderebbe NEB sostenibile a lungo termine?

- **Uso scientifico.** Affidare a un gruppo indipendente un modello con pesi congelati, dati di stelle mai esaminati dal modello e un budget fisso per le verifiche. Confrontare il numero di candidati recuperati all’ora con quello di un classificatore convenzionale o di una ricerca che parta dai pixel. Pubblicare i casi sfuggiti e i falsi allarmi insieme ai successi. Un precedente test su Kepler illustra il rischio. In una verifica in cieco con il vecchio modello della rete di prova al blocco 1428, la ricerca ha recuperato 17 segnali di pianeti noti e il classificatore ne ha attribuiti nove a pianeti. [Recupero in cieco dei segnali di Kepler](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Valore della blockchain.** Confrontare NEB con un addestramento convenzionale sugli stessi dati pubblici, usando la stessa metrica sui dati tenuti fuori dall’addestramento e misurando l’energia assorbita alla presa. Una cronologia riproducibile dei pesi aiuta un soggetto esterno a verificare il risultato. Un addestramento meno costoso che offra una capacità di selezione pari o superiore indebolirebbe le ragioni economiche per finanziare il progetto tramite il mining. [Libro bianco di NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Sicurezza e finanziamento nel tempo.** NEB punta a un blocco al minuto, è partito da 20 NEB per blocco, destina al progetto il 5% del sussidio e dimezza il sussidio ogni 450 000 blocchi. Monitorare i miner indipendenti, le entrate da commissioni e la continuità d’uso dei modelli man mano che il sussidio diminuisce. Un token scambiato sul mercato e un programma di mining funzionante non dimostrano né la presenza di clienti ricorrenti né la tenuta della rete di fronte alla concentrazione del mining. [Parametri di consenso](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Ipotesi del progetto sulla sicurezza](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

NEB merita **una sperimentazione in ambito scientifico**. Un investimento a lungo termine nel mining richiede evidenze più solide. Il risultato da seguire è quello di un gruppo esterno che usi un’istantanea pubblicata del modello per recuperare più segnali reali entro un budget fisso. Per provare la rete di persona, consulta la [guida al mining di NEB in pool](/articles/how-to-mine-neb/). Per stimare il costo dell’esperimento, consulta il [confronto con Pearl su RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
