---
title: "Perché il tuo rover RTK resta in modalità float"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnostica un rover RTK in modalità float con l’età delle correzioni, i messaggi RTCM ricevuti e lo stato dell’UM980."
genre: ["Navigazione satellitare"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "Diagnostica GNSS"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Illustrazione di un rover GNSS, di una stazione di riferimento e del flusso di correzioni tra i due."
coverCaption: ""
---

Ieri una squadra di rilievo ha ottenuto **RTK fisso** con l’UM980 su un punto noto. Oggi, sullo stesso punto e con lo stesso servizio, il rover rimane in **float**. Il client risulta connesso. Conviene verificare il flusso o spostare l’antenna?

**Parti dal rover e allinea tre registri.** Confronta i messaggi in ingresso, l’età delle correzioni usate secondo il ricevitore e lo stato della soluzione. Se cessano le trame prima del calo, segui il percorso dei dati. Se arrivano osservazioni compatibili e il rover usa correzioni recenti, verifica l’inseguimento dei satelliti e la scelta della stazione di riferimento. La squadra è immaginaria. La simulazione mostra come leggere i dati prima di intervenire.

## Perché lo stesso punto non dà più una soluzione fissa

**Il float descrive la stima delle ambiguità di fase.** Il ricevitore misura la fase di un’onda radio ma inizialmente non conosce il numero intero di lunghezze d’onda tra satellite e antenna. Il float stima incognite reali. La soluzione fissa le risolve come interi. Contano la continuità del segnale, le misure comuni e la geometria dei satelliti utilizzabili. Lo stesso luogo può avere geometria e ricezione diverse il giorno dopo. [Fondamenti RTK dell’ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Connessione, uso delle correzioni e risoluzione delle ambiguità rispondono a domande diverse.** La sessione può restare aperta mentre il ponte smette di inoltrare i dati. Una trama integra può essere in ritardo. Il rover può usare dati recenti e avere ancora bisogno di misure di fase continue. Il numero di satelliti non indica quali satelliti e frequenze sono condivisi. Confronta i tre registri.

## Segui un’osservazione dalla base al rover

**RTCM è il formato dei dati. NTRIP è un mezzo di trasporto.** La base o la rete manda il flusso a un server di distribuzione. Il client sceglie un flusso identificato dal punto di montaggio e inoltra i byte all’ingresso delle correzioni. Un collegamento radio può fornire RTCM direttamente, senza server o punto di montaggio. Controlla prima il ricevitore, poi risali il percorso. [Panoramica di NTRIP del BKG](https://igs.bkg.bund.de/ntrip/about)

Verifica se il punto fornisce una **stazione di riferimento virtuale (VRS)**. Le serve la posizione del rover, di solito nelle frasi NMEA GGA aggiornate trasmesse dal client. Se richieste, verifica che arrivino al servizio. Il GGA inviato aiuta a scegliere o generare il riferimento. Quello registrato localmente mostra anche la qualità della soluzione. Con la radio diretta controlla l’uscita della base e il collegamento locale. [Istruzioni Unicore per la connessione e GGA](https://en.unicore.com/faq/)

**Osserva l’ingresso prima di modificare il sistema.** Esegui una cattura passiva lato ricevitore oppure registra i byte inoltrati e annota che la cattura è al ponte. Verifica a parte l’ingresso, i parametri seriali e il cablaggio. Il registro del server non conferma la consegna. Quello del ponte non conferma che il ricevitore abbia accettato i messaggi.

Usa un **decodificatore RTCM 3 che verifichi la somma di controllo di ogni trama**. Registra ora di arrivo e tipo, oltre a identificativo della stazione ed epoca di osservazione se presenti.

| Dato in arrivo | Verifica |
| --- | --- |
| **Coordinate di riferimento** | `1005` fornisce le coordinate dell’antenna di riferimento. `1006` comprende l’altezza. Attendi l’intervallo previsto per i messaggi meno frequenti. |
| **Osservazioni di fase** | I messaggi a segnali multipli (MSM) raggruppano le osservazioni per costellazione. `1074` è GPS MSM4 e `1094` Galileo MSM4. Verifica l’arrivo regolare di osservazioni compatibili per segnali seguiti da entrambe le unità. |
| **Trame valide con epoche ripetute** | L’ora del computer indica l’arrivo. Le epoche indicano se le osservazioni progrediscono o se il ponte consegna dati in ritardo. |

**Parti dai tipi configurati.** Controlla se il rover supporta i formati e segnali indicati dal fornitore. Confronta gli identificativi delle trame di coordinate e di osservazione della stessa stazione. Dopo una riconnessione, verifica eventuali cambiamenti di riferimento o coordinate rispetto al comportamento della VRS o del servizio. Vedi l’appendice 2 del [manuale dei comandi Unicore N4, revisione 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf) e la [descrizione dell’interfaccia RTCM di u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf), che distingue una trama verificata da una trama utilizzata.

## Affianca l’uscita del ricevitore al registro di ingresso

**Usa un solo orologio.** Marca le trame e le uscite quando il computer le rileva. Usa un unico acquisitore o sincronizza i registri. Tieni distinti epoca, arrivo ed età differenziale indicata. Confronta epoche della stessa famiglia per controllarne gli intervalli. Per misurare un ritardo assoluto tieni conto degli orologi e delle scale temporali.

Annota **firmware, flusso, parametri delle porte e montaggio dell’antenna**. Usa i registri esistenti oppure richiedi quelli mancanti da terminale. Registra le impostazioni da ripristinare.

**Documenta il percorso seriale.** UPrecise visualizza i messaggi del ricevitore nella finestra del flusso e riceve correzioni con lo strumento RTCM. Se gli strumenti non condividono una porta, assegnala a uno solo o usa una porta di registrazione separata. Conserva la configurazione salvata. [Istruzioni Unicore per UPrecise](https://en.unicore.com/faq/)

1. **Qualità della soluzione.** `GPGGA 1` richiede GGA a 1 Hz sulla porta corrente. Il comando inizia con GP, l’esempio con `$GNGGA`. Riconosci il tipo GGA indipendentemente dal prefisso. Dividi alle virgole conservando i campi vuoti. `qual` è il sesto valore dopo l’intestazione, il settimo nella tabella che include l’intestazione. `4` indica fisso, `5` float e `1` posizionamento autonomo.
2. **Età indicata.** `BESTNAVA 1` richiede il registro ASCII `BESTNAV` a 1 Hz. Dopo il delimitatore (`;`), `diff_age` della posizione è il dodicesimo valore separato da virgole, subito dopo l’identificativo della stazione. Nel manuale è l’elemento 13, intestazione inclusa. Usa il primo campo di età, distinto da quello della velocità. Zero per la posizione significa che non è in uso alcuna correzione differenziale. Vedi le sezioni 7.2.3 e 7.5.22.

**Confronta i tre riscontri campione per campione.** Annota se dopo il campione precedente è arrivata un’osservazione valida e conserva l’orario di ogni trama. Se l’osservazione arriva dopo un campione, confrontala con il successivo per capire se una breve pausa precede davvero il cambio di stato.

## Prova un’interruzione con l’antenna ferma

Usa un’antenna ferma a cielo aperto e una fonte che dia un fisso stabile. Se il flusso attuale resta in **float**, esegui il confronto con una fonte collaudata. Procedi quando nessun lavoro dipende dalla posizione del rover.

1. **Registra il riferimento.** Raccogli un intervallo stabile con qualità GGA `4`, osservazioni ricorrenti ed età abituale. Attendi la cadenza prevista dei messaggi di riferimento.
2. **Interrompi soltanto la consegna delle correzioni.** Sospendi il client o il ponte e marca l’ultima osservazione valida. Continua a registrare e lascia alimentato il ricevitore. Tieni fermi base e antenna. Fissa una durata massima sicura e riprendi al limite. Se la qualità rimane `4`, annotalo.
3. **Ripristina lo stesso flusso in diretta.** Scarta le trame obsolete in coda. Marca la prima osservazione recente e il primo ritorno duraturo a `4`, se avviene. Ripeti senza cambiare il montaggio. La soluzione può passare per float, tornare direttamente a fisso, restare float o rimanere invariata.

**Simulazione software.** L’ingresso contiene eventi sintetici etichettati con i tipi RTCM, senza trame di un collegamento reale, input dell’UM980 o acquisizioni sul campo. Il simulatore registra `1005` e `1074` ai secondi 0 e 9, solo `1074` negli altri secondi attivi e nulla dal secondo 4 all’8. Ogni osservazione arriva a 0.4 secondi dalla propria epoca.

Il modello passa a **float** a 3 secondi e al **posizionamento autonomo** a 5 secondi. Dopo tre osservazioni consecutive dalla ripresa torna **fisso**. Questi parametri valgono solo nel simulatore. Nel reale UM980 contano firmware, configurazione e condizioni. La sezione 4.44 documenta l’età massima configurabile dei dati RTK. Verifica se l’opzione è disponibile nella versione installata, annotala e lasciala invariata durante la prova.

| Tempo (s) | Eventi per tipo RTCM | Età (s) | Qualità GGA |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Nessuno | 3.4 | `5` |
| 8 | Nessuno | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

Al secondo 6 l’assenza di trame e l’età crescente indicano **mancanza di correzioni recenti**. Al secondo 8 lo zero indica che il modello non usa correzioni. Al secondo 9 l’età torna bassa e la soluzione resta float. La qualità GGA da sola non distingue interruzione e ripresa.

## Scegli una modifica e verifica il risultato

**Nel caso immaginario, il client resta connesso.** All’ingresso del ponte arrivano epoche nuove e trame con somma valida. All’ingresso dell’UM980 mancano nuove osservazioni, l’età sale e GGA resta in float. La squadra scopre che il ponte si è riconnesso a un’altra porta seriale. Sceglie quella prevista. Al rover le epoche tornano ad avanzare, l’età indicata rientra nell’intervallo collaudato e la qualità GGA resta a `4`. L’antenna rimane ferma.

- **Nessuna nuova trama valida.** Confronta ingresso e uscita del ponte con l’ingresso del ricevitore. Se il ponte riceve osservazioni attuali, verifica porta, velocità e collegamento. Se non le riceve, controlla client, server e punto di montaggio oppure la radio. Per VRS verifica che arrivi il GGA richiesto.
- **Arrivano trame, ma l’età è alta o zero senza fisso.** Verifica epoche, identificativo, coordinate, tipi supportati e segnali comuni. Prova un punto di montaggio noto per la zona con la stessa antenna e impostazioni. Cambia una sola variabile alla volta.
- **Correzioni recenti in uso, ma la soluzione resta float.** Confronta satelliti e segnali comuni. Cerca cielo aperto lontano da superfici riflettenti. Controlla antenne, cavi, bande, copertura e distanza dalla base fisica. A distanze maggiori gli effetti atmosferici si assomigliano meno. I riflessi alterano la fase anche vicino alla base. [Errori RTK descritti dall’ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Concludi sul punto noto.** Una volta isolata una modifica, torna al punto e ripeti i tre riscontri. Confronta la posizione nel sistema di riferimento del progetto. Verifica altezza dell’antenna e tolleranza. Per lavori importanti ripeti dopo un’inizializzazione indipendente in un momento adatto. Fisso indica una soluzione intera. Il punto noto verifica se la posizione è adatta al lavoro. Nel progetto immaginario i limiti sono 3 cm in orizzontale e 5 cm in verticale. Dopo una nuova inizializzazione, la qualità GGA resta di nuovo a `4` e la verifica sul punto rispetta entrambi i limiti. Registra porta corretta, ritorno delle osservazioni aggiornate e confronto sul punto noto. [Indicazioni di campo NOAA NGS per GNSS a base singola](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Se l’interruzione risale alla tua base, usa la [guida della stazione ESP32 e UM980 (in inglese)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) per verificare l’uscita delle correzioni e il collegamento al server.
