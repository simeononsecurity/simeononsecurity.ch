---
title: "CompTIA Network+ N10-009: standard Wi-Fi e pianificazione dei canali"
date: 2023-07-11
lastmod: 2027-01-02
toc: true
draft: false
description: "Confronta standard Wi-Fi, velocità PHY e traffico effettivo. Pianifica i canali e valuta il roaming con misurazioni per N10-009."
genre: ["CompTIA Network+", "N10-009", "Reti informatiche", "Corso di certificazione"]
tags: ["CompTIA Network+", "N10-009", "Standard Wi-Fi", "Laboratorio di reti", "Risoluzione dei problemi di rete", "Preparazione all'esame"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Un'illustrazione a fumetti che mostra diversi dispositivi e segnali di rete wireless."
coverCaption: "Liberate la potenza delle reti wireless"
archive-genres: ["Collegamento in rete", "Esame di certificazione", "Rete wireless", "Standard wireless", "Tecnologie wireless"]
archive-tags: ["802.11a", "802.11ac", "802.11ax", "802.11b", "802.11g", "802.11n", "Certificazione di rete wireless", "Configurazione della rete wireless", "Configurazioni SSID", "Esame di certificazione Network+", "Esame di rete wireless", "Formazione sulle reti wireless", "Frequenze", "Gamma", "Legame dei canali", "Migliori pratiche per le reti wireless", "Prestazioni della rete wireless", "Protocolli di rete wireless", "Rete CompTIA Plus", "Risoluzione dei problemi della rete wireless", "Standard wireless", "Tecnologia di rete wireless", "Tecnologie wireless", "Tipi di antenna", "Wi-Fi 4", "Wi-Fi 5"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Torna al corso Network+](/network-plus-start)

Le reti wireless svolgono un ruolo cruciale nel nostro mondo interconnesso, consentendo comunicazioni e accesso a Internet senza interruzioni. Nell'ambito dell'esame di certificazione **CompTIA Network+**, è essenziale comprendere i vari standard e tecnologie wireless. In questo articolo esploreremo gli **standard 802.11**, le frequenze, la portata, il channel bonding, i tipi di antenna, gli standard di crittografia e le configurazioni SSID comunemente utilizzate nelle reti wireless.

______

## Esplorazione dei diversi standard 802.11

Gli standard 802.11, comunemente noti come Wi-Fi, definiscono le specifiche per le reti locali wireless (WLAN).
Approfondiamo alcuni degli standard 802.11 più diffusi:

| Standard | Anno | Banda di frequenza | Velocità massima al livello fisico (PHY) |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Fino a 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Fino a 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (certificazione) | 2,4 GHz / 5 GHz | Fino a 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certificazione) | 6 GHz (estensione) | Fino a 9,6 Gbit/s |

IEEE ha pubblicato [802.11ac nel 2013](https://ieeexplore.ieee.org/document/7797535/) e [802.11ax nel 2021](https://standards.ieee.org/ieee/802.11ax/7180/). Le ultime due date indicano l’avvio delle certificazioni [Wi-Fi 6](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) e [Wi-Fi 6E](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Wi-Fi 6E estende 802.11ax a 6 GHz. Verifica le norme locali e la compatibilità dei dispositivi prima di attivare la banda. La tabella riporta i limiti del livello fisico. Con un canale da 80 MHz e un solo flusso spaziale, un client 802.11ac raggiunge circa 433 Mbit/s PHY in condizioni ideali, anche su un access point a otto flussi. Il limite teorico di 6,93 Gbit/s richiede otto flussi e 160 MHz. Confronta la velocità negoziata con il traffico applicativo misurato e annota larghezza, flussi, interferenze e carico. [Velocità di 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Frequenze, portata e aggregazione dei canali nelle reti senza fili {#frequenze-portata-e-legame-di-canale-nelle-reti-wireless}

Le reti wireless utilizzano diverse frequenze, ciascuna con caratteristiche uniche. Analizziamo le frequenze più comuni e il loro impatto sulla portata e sul channel bonding.

### Frequenze e portata

- **2,4GHz**: Questa frequenza è ampiamente utilizzata e fornisce una migliore copertura su distanze maggiori. Tuttavia, è più soggetta a interferenze da parte di altri dispositivi, come microonde e telefoni cordless.

- **5GHz**: La frequenza a 5GHz offre una velocità di trasmissione dati più elevata e una riduzione delle interferenze rispetto a quella a 2,4GHz. Tuttavia, ha una portata inferiore a causa della maggiore attenuazione dei segnali a questa frequenza.

- **6 GHz**. Wi-Fi 6E usa spettro e canali aggiuntivi dove le norme locali lo consentono. I dispositivi devono supportare i 6 GHz. A parità di potenza e condizioni, il segnale a 6 GHz in genere attraversa le pareti con una portata inferiore rispetto a quello a 2,4 GHz. Pianifica i punti di accesso dopo un sopralluogo radio.

### Canali

Le reti wireless sono suddivise in canali e i canali disponibili possono variare a seconda dell'ambito normativo.

**Impatti normativi**: I diversi Paesi hanno normative specifiche sull'utilizzo delle frequenze wireless. Ad esempio, negli Stati Uniti, la Federal Communications Commission (FCC) regolamenta le comunicazioni wireless in base alla Parte 15 delle proprie norme e regolamenti.

**Channel Bonding**: Il channel bonding consente l'aggregazione di più canali per aumentare la larghezza di banda complessiva disponibile per la trasmissione dei dati. Migliora le prestazioni della rete consentendo velocità di trasmissione dati più elevate.

______

## Panoramica dei tipi di antenna, degli standard di crittografia e delle configurazioni SSID

Le reti wireless si basano su vari componenti, tra cui antenne, standard di crittografia e configurazioni SSID. Analizziamo in dettaglio ciascuno di questi componenti.

### Tipi di antenna

Le reti wireless utilizzano diversi tipi di antenne per trasmettere e ricevere i segnali. I due tipi più comuni sono:

- **Omni**: Le antenne omnidirezionali irradiano i segnali in tutte le direzioni e sono quindi adatte a fornire una copertura su un'ampia area.

- **Direzionali**: Le antenne direzionali focalizzano i segnali in una direzione specifica, consentendo connessioni a lungo raggio in una determinata direzione.

### Standard di crittografia

Garantire la sicurezza delle reti wireless è fondamentale. Gli standard di crittografia svolgono un ruolo fondamentale nel proteggere il traffico di rete da accessi non autorizzati. Alcuni standard di crittografia comunemente utilizzati sono:

Scegli insieme autenticazione e cifratura. Preferisci WPA3 per una rete nuova se i client lo supportano. Per i client senza WPA3 usa WPA2 con CCMP basato su AES. Le varianti con WPA e TKIP riportate sotto appartengono alle reti meno recenti.

| Modalità | Autenticazione tipica | Caso d’uso |
|---|---|---|
| WPA2-Personal | Passphrase condivisa (PSK) | Rete piccola con client compatibili |
| WPA3-Personal | SAE | Nuova rete personale con client WPA3 |
| WPA2-Enterprise | 802.1X/EAP con un server di autenticazione | Utenti gestiti con credenziali individuali |
| WPA3-Enterprise | 802.1X/EAP con protezioni WPA3 | Utenti gestiti con dispositivi e infrastruttura compatibili |

WiFi Protected Access (WPA)/WPA2 Personal: Le prime reti WPA-Personal usavano in genere TKIP con una frase segreta condivisa. Per WPA2-Personal usa CCMP con AES.

WPA/WPA2 Enterprise: Anche le prime reti WPA-Enterprise usavano TKIP, con 802.1X e un server di autenticazione. Per WPA2-Enterprise usa CCMP con AES.

Mantieni l’autenticazione e la cifratura consigliate anche se nascondi l’SSID o applichi un filtro sugli indirizzi MAC.

[Obiettivi archiviati N10-009, versione 4.0 (PDF)](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi attuali di N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Configurazioni SSID

Il Service Set Identifier (SSID) è un identificatore unico che distingue una rete wireless da un'altra. Esistono diverse configurazioni SSID per soddisfare i requisiti specifici della rete:

- **Basic Service Set (BSS)**: Un BSS rappresenta un singolo punto di accesso (AP) e i dispositivi client associati.

- **Extended Service Set (ESS)**: Un ESS è costituito da più AP interconnessi per formare una singola rete logica.

- **Independent Basic Service Set (Ad-hoc)**: Le reti ad-hoc consentono ai dispositivi di stabilire connessioni dirette senza la necessità di un AP.

- **Roaming**: Il roaming consente ai dispositivi di passare senza problemi da un AP all'altro all'interno dello stesso ESS senza perdere la connettività.

______

In conclusione, la comprensione degli standard e delle tecnologie wireless è fondamentale per i professionisti di rete che desiderano eccellere nell'esame di certificazione **CompTIA Network+**. Esplorando i diversi standard 802.11, le frequenze, la portata, il channel bonding, i tipi di antenna, gli standard di crittografia e le configurazioni SSID, gli individui possono costruire una solida base nei principi della rete wireless.

Ricordate di rimanere aggiornati sugli ultimi progressi e sulle normative governative relative alle tecnologie wireless, che si evolvono rapidamente. Padroneggiando questi concetti, sarete ben attrezzati per progettare, implementare e risolvere i problemi delle reti wireless in modo efficace.

Quale canale scegliere? Le misure del segnale e del rumore descrivono la qualità della ricezione. Verifica l’occupazione dei canali con un’analisi dello spettro e consulta l’inventario degli AP per individuare i canali assegnati agli AP vicini. In un altro esempio ipotetico, quattro AP vicini hanno a disposizione quattro canali contigui consentiti da 20 MHz ciascuno in un unico blocco da 80 MHz. Assegnare l’intero blocco a ogni AP obbliga tutti e quattro a riutilizzare lo stesso canale. Inizia con un canale distinto da 20 MHz per ogni AP. Prima di approvare il piano, confronta la velocità di trasferimento effettiva, il numero di ritrasmissioni e il tempo di occupazione del canale nell’ora di punta. [Guida di Cisco Meraki alle reti Wi-Fi ad alta densità](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Riferimenti

- [Commissione federale delle comunicazioni statunitense (FCC)](https://www.fcc.gov/)
- [Certificazioni della Wi-Fi Alliance](https://www.wi-fi.org/)

## Identificare la rete senza fili e il punto di accesso (obiettivo 2.3) {#identificare-rete-wireless-e-punto-di-accesso-obiettivo-23}

L’SSID identifica la rete vista dai client. Un insieme di servizi esteso consente a più punti di accesso di condividere l’SSID con un BSSID distinto per interfaccia radio. Anche reti vicine indipendenti riusano lo stesso nome. Identifica il punto di accesso con BSSID, canale e inventario del controller. Lo stesso SSID non dimostra una gestione comune.

### Progettare una seconda radio e verificare il passaggio fra AP (obiettivi 2.3 e 5.4)

Prevedi su carta un secondo AP per il personale. Tieni separato l’AP IoT del laboratorio comune. In modalità **infrastruttura** i client si associano a un AP. Una rete **ad hoc** collega direttamente i dispositivi. Una rete **a maglia** usa i collegamenti fra nodi per il trasporto verso la dorsale. Un ponte **punto a punto** unisce due sedi fisse, spesso con antenne direzionali.

Un **AP autonomo** conserva la propria configurazione. Un **AP leggero** riceve le regole dal controller centrale. Usa su entrambi gli AP del personale lo stesso identificativo dell’insieme di servizi esteso (ESSID) e impostazioni di sicurezza compatibili. Registra un BSSID diverso per radio.

- **Piano dei canali.** Negli Stati Uniti, con 20 MHz a 2,4 GHz, verifica l’uso locale e scegli fra i canali senza sovrapposizione 1, 6 e 11. In un rilievo fittizio, il canale 1 è molto occupato, il 6 moderatamente occupato e l’11 libero. Prova un AP sul canale 11 a 20 MHz e ripeti il rilievo. Canali più larghi occupano più spettro. La sola potenza del segnale non indica un canale libero.
- **Normativa.** IEEE 802.11h comprende selezione dinamica della frequenza (DFS) e controllo della potenza di trasmissione. Sui canali interessati a 5 GHz, rilevare un radar impone il cambio di canale. Confronta gli eventi dei canali con gli orari delle disconnessioni.
- **Orientamento di banda.** L’AP invita i client compatibili a usare un’altra banda, ad esempio 5 GHz. Il client decide l’associazione. Verifica il supporto di 6 GHz su entrambi prima di contare sulla capacità aggiuntiva.

**Passaggio fra AP.** Un portatile cambia ufficio. Il segnale resta forte, cambia il BSSID e l’autenticazione fallisce. Verifica prima il profilo di sicurezza e i registri di autenticazione del secondo AP. Se l’autenticazione riesce ma il gateway diventa irraggiungibile, confronta le assegnazioni VLAN. Per ottenere il rapporto segnale-rumore (SNR) in dB sottrai il rumore in dBm dalla potenza ricevuta in dBm. In magazzino ottieni `−74 − (−89) = 15 dB`.

## Passaggi successivi

Prosegui con [Tecnologie cellulari e comunicazioni wireless (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) o torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 09: standard Wi-Fi

Estendi la [topologia condivisa del corso](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva lo stato iniziale come `09-before`.

**Obiettivo e attività.** Posiziona AP1 e un secondo punto di accesso sulla pianta. Annota SSID, BSSID, banda, canale, larghezza, sicurezza, antenna e tipo di client. Analizza sei campioni di RSSI, rumore e SNR. Spiega 802.11h, l’orientamento verso un’altra banda, il roaming e la differenza tra AP autonomi e leggeri. Distingui la velocità PHY dalla velocità effettiva misurata.

### Dati attesi

Salva risultati dei comandi, dati dei pacchetti, contatori, schemi o registri che dimostrino ogni risultato. Confronta le osservazioni con la topologia e il piano di indirizzamento. Spiega le discrepanze prima di cambiare la configurazione.

### Introdurre un guasto e ripristinare il servizio

Imposta entrambi gli AP sullo stesso canale largo. Registra il rischio di contesa, aggiorna il piano e salva la disposizione corretta.

### Consegna e criterio di superamento

Consegna **`09-wireless-channel-plan.md`** con scopo, nodi interessati, rischio, procedura per annullare la modifica e riscontri dello stato iniziale, del guasto, del ripristino e della rimozione delle modifiche di prova.

**Superato:** Il piano collega larghezza dei canali, sovrapposizione, segnale, rumore, antenna, roaming e sicurezza ai dati misurati.

[Tappa precedente](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Tappa successiva](/network-plus/network-plus-course-wireless-security-iot-access/)

### Procedura ripetibile ed esempio compilato

Packet Tracer mostra i risultati dell’associazione. Per ottenere misure radio calibrate, esegui un rilievo separato sul posto. Per l’analisi radio usa i campioni forniti con la pianta: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Ogni gruppo indica RSSI, rumore e SNR. Scegli canali e larghezze in base ai dati pertinenti. Segnala che i campioni sono già forniti.

**Quale canale scegliere?** I sei campioni descrivono la ricezione. Usa un’analisi dello spettro e l’inventario degli AP per conoscere l’occupazione e i canali delle radio vicine. In uno scenario ipotetico distinto, quattro AP vicini dispongono di quattro canali adiacenti consentiti da 20 MHz in un blocco da 80 MHz. Assegnando tutto il blocco a ogni AP, tutti riutilizzano lo stesso canale. Inizia con un canale da 20 MHz per AP. Confronta velocità effettiva, ritrasmissioni e occupazione del mezzo durante il picco di traffico. [Guida Cisco Meraki per il Wi-Fi ad alta densità](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Riferimenti principali

- [Obiettivi dell’esame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Norma IEEE 802.11](https://standards.ieee.org/ieee/802.11/10548/)
