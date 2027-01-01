---
title: "CompTIA Network+ N10-009: selezione delle rotte e commutazione del gateway · QoS"
date: 2023-07-07
lastmod: 2027-01-01
toc: true
draft: false
description: "Confronta preferenza, prefisso più lungo e commutazione del gateway per N10-009. Verifica OSPF e l’inoltro in laboratorio. Verifica le code QoS."
genre: ["Tecnologia", "Collegamento in rete", "Instradamento", "Protocolli di rete", "Gestione della rete", "Instradamento dinamico", "Instradamento statico", "Gestione della larghezza di banda", "Qualità del servizio", "Dispositivi di rete"]
tags: ["tecnologie di routing", "protocolli di routing dinamico", "RIP", "OSPF", "EIGRP", "BGP", "stato del collegamento", "vettore distanza", "protocolli di routing ibridi", "instradamento statico", "percorsi predefiniti", "distanza amministrativa", "percorso esterno", "instradamento interno", "tempo di vivere", "Gestione della larghezza di banda", "Modellamento del traffico", "qualità del servizio", "dispositivi di rete", "router", "interruttori", "firewall", "bilanciatori di carico", "punti di accesso", "ottimizzazione della rete", "prestazioni della rete", "sicurezza della rete", "architettura di rete", "traffico di rete"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Un'illustrazione di dispositivi di rete interconnessi con dati che scorrono tra loro."
coverCaption: "Navigare sull'autostrada digitale: Ottimizzare l'instradamento della rete per ottenere le massime prestazioni"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Torna al corso Network+](/network-plus-start)

## Introduzione

Nel mondo interconnesso di oggi, un instradamento di rete efficiente è essenziale per una trasmissione e una comunicazione fluida dei dati. Le tecnologie e i concetti di instradamento svolgono un ruolo cruciale nell'indirizzare il traffico di rete e nell'ottimizzare le prestazioni della rete. Questo articolo esplora vari protocolli di routing, come RIP, OSPF, EIGRP e BGP, oltre a protocolli di routing a stato di collegamento, a vettore di distanza e ibridi. Approfondiremo anche la configurazione e l'uso del routing statico e delle rotte predefinite. Inoltre, confronteremo e contrapporremo i diversi dispositivi e il loro posizionamento sulla rete.

{{< youtube id="YRzr56cwgCg" >}}

## Protocolli di routing dinamico

I protocolli di routing dinamico sono progettati per automatizzare il processo di scambio di informazioni di routing tra i router. Si adattano ai cambiamenti della rete, come le modifiche alla topologia o i guasti ai collegamenti, aggiornando dinamicamente le tabelle di routing. Vediamo nel dettaglio alcuni protocolli di routing dinamico comunemente utilizzati:

### Protocollo di informazioni di instradamento (RIP) {#protocollo-di-instradamento-internet-rip}

RIP è un protocollo a vettore di distanza che usa il numero di salti come metrica predefinita. Il valore 16 indica una destinazione irraggiungibile. RIPv2 trasporta rotte IPv4. Per IPv6 si usa il protocollo distinto RIPng. [Specifica RIPv2](https://www.rfc-editor.org/rfc/rfc2453) · [Specifica RIPng](https://www.rfc-editor.org/rfc/rfc2080)

### Routing a stato di collegamento con OSPF {#open-shortest-path-first-ospf}

OSPF usa l’algoritmo di Dijkstra e somma i costi d’uscita delle interfacce. Preferisce il percorso con il costo complessivo più basso. Alcuni apparati calcolano il costo predefinito dalla larghezza di banda. Verifica la larghezza di banda di riferimento e i costi impostati. [RFC 2328, sezione 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Routing interno con EIGRP {#enhanced-interior-gateway-routing-protocol-eigrp}

Cisco ha sviluppato EIGRP come protocollo avanzato a vettore di distanza. Alcuni testi lo chiamano ibrido. Usa DUAL e supporta la distribuzione del carico su rotte di costo diverso e il riepilogo delle rotte.

### Protocollo gateway di confine (BGP)

Il Border Gateway Protocol (BGP) è un protocollo di gateway esterno utilizzato per l'instradamento tra sistemi autonomi (AS) in Internet. BGP è altamente scalabile e consente ai sistemi autonomi di scambiare informazioni di routing. Utilizza gli attributi e le politiche di percorso per prendere decisioni di instradamento basate su fattori quali le politiche di rete, la lunghezza del percorso e il percorso AS.

## Protocolli di instradamento a stato di collegamento, a vettore di distanza e ibridi

I protocolli di routing possono essere classificati in link state, distance vector e ibridi in base al loro funzionamento e alle informazioni che utilizzano per determinare i percorsi.

### Protocolli di instradamento allo stato di collegamento

All’interno di un’area OSPF i router sincronizzano il database sullo stato dei collegamenti e calcolano i percorsi a partire dai costi. I router di confine annunciano i prefissi raggiungibili tra aree.

### Protocolli di instradamento a vettore di distanza

I protocolli di instradamento a vettore di distanza, come il RIP, utilizzano una metrica semplice (come il conteggio degli hop) e scambiano informazioni di instradamento con i router vicini. I router pubblicizzano periodicamente le loro tabelle di routing ai router vicini, consentendo loro di costruire un quadro della rete. I protocolli vettoriali a distanza hanno una conoscenza limitata della rete complessiva e possono essere soggetti a loop di instradamento.

### Protocolli di instradamento ibridi

EIGRP mantiene una tabella con destinazioni e percorsi annunciati dai vicini. DUAL valuta quali percorsi alternativi sono utilizzabili. Questa tabella è distinta dal database di stato dei collegamenti di un’area OSPF.

## Routing statico e rotte predefinite

Il routing statico prevede la configurazione manuale della tabella di routing sui router, specificando i percorsi per raggiungere reti specifiche. È tipicamente utilizzato in scenari in cui i cambiamenti della topologia di rete sono minimi o prevedibili. Le rotte statiche sono facili da configurare e possono essere utili per piccole reti o segmenti di rete specifici.

Un percorso predefinito, noto anche come gateway di ultima istanza, viene utilizzato quando non esiste un percorso esplicito per una rete di destinazione. Funziona come una rotta di recupero e viene configurata sui router per indirizzare il traffico verso un gateway predefinito quando il router non è a conoscenza della rete di destinazione.

## Distanza amministrativa, esterno vs interno e tempo di vita

{{< youtube id="HR59xk4umWY" >}}

### Distanza amministrativa

La distanza amministrativa (AD) classifica le fonti che offrono rotte utilizzabili per lo stesso prefisso. Cisco IOS usa per impostazione predefinita 110 per OSPF e 120 per RIP. A parità di prefisso è preferito OSPF. La distanza è locale e configurabile. [Riferimento Cisco sulla distanza amministrativa](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Routing esterno e interno

I protocolli di routing esterni, come BGP, sono utilizzati per scambiare informazioni di routing tra sistemi autonomi (AS). Gestiscono il routing tra diverse organizzazioni e fornitori di servizi. I protocolli di routing interno, invece, come RIP, OSPF ed EIGRP, sono utilizzati per il routing all'interno di un sistema autonomo.

### Tempo di vita (TTL)

Il tempo di vita (TTL) limita quanto un pacchetto IPv4 può restare in transito. Ogni router che lo inoltra sottrae almeno uno. IPv6 usa il limite di salti, ridotto di uno per inoltro. Il pacchetto viene scartato a zero. [Inoltro IPv4](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [Intestazione IPv6](https://www.rfc-editor.org/rfc/rfc8200#section-3)

## Gestione della larghezza di banda

Una gestione efficiente della larghezza di banda è fondamentale per ottimizzare le prestazioni della rete e garantire un flusso regolare del traffico. Due aspetti importanti della gestione della larghezza di banda sono il traffic shaping e la qualità del servizio (QoS).

### Modellamento del traffico

Il traffic shaping è una tecnica utilizzata per controllare la velocità di trasmissione dei dati su una rete. Quando il traffico supera il ritmo di trasmissione configurato, il meccanismo di shaping accoda i pacchetti e li invia quando c’è capacità. La politica di scheduling stabilisce quali classi servire per prime. La coda aggiunge ritardo e scarta pacchetti se si riempie. [Esempio di calcolo di una coda (in inglese)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

### Qualità del servizio (QoS)

La qualità del servizio (QoS) si riferisce alla capacità di una rete di assegnare priorità e risorse a diversi tipi di traffico in base alla loro importanza e ai loro requisiti. I meccanismi QoS, come la prioritizzazione del traffico, l'allocazione della larghezza di banda e la gestione della congestione, contribuiscono a garantire prestazioni ottimali per le applicazioni in tempo reale come voce e video.

### Verifica il ritardo nella coda in uscita {#verify-egress-queue-delay}

Durante un backup, aumenta il ritardo delle chiamate e si riempie la coda in uscita del collegamento di filiale. I registri di instradamento indicano lo stesso hop successivo prima e durante il backup.

Confronta ritardo e perdita di pacchetti per classe nei due intervalli. Prova in laboratorio la priorità per il traffico vocale autorizzato mentre il backup rimane attivo. Registra il ritardo delle chiamate, il flusso del backup, i pacchetti scartati in coda e l’hop successivo.

## Confronto e posizionamento dei dispositivi

I diversi dispositivi svolgono ruoli specifici in una rete e hanno caratteristiche diverse che li rendono adatti a compiti particolari. Confrontiamo e contrapponiamo alcuni dispositivi di rete comuni e discutiamo la loro collocazione appropriata:

- **Router**: I router sono responsabili dell'indirizzamento del traffico tra reti diverse. Operano a livello di rete (Layer 3) e utilizzano protocolli di routing per determinare il percorso migliore per la trasmissione dei dati.

- **Switch**: Gli switch operano a livello di collegamento dati (Layer 2) e facilitano la comunicazione tra i dispositivi di una rete locale (LAN). Utilizzano gli indirizzi MAC per inoltrare i pacchetti di dati al destinatario previsto.

- **Firewall**: I firewall proteggono le reti da accessi non autorizzati e traffico dannoso. Applicano i criteri di sicurezza ispezionando il traffico di rete e consentendo o bloccando connessioni specifiche in base a regole predefinite.

- **Bilanciatori di carico**: I bilanciatori di carico distribuiscono il traffico di rete in entrata su più server per ottimizzare l'utilizzo delle risorse, migliorare le prestazioni e garantire un'elevata disponibilità.

- **Punti di accesso**: I punti di accesso (AP) forniscono connettività wireless ai dispositivi di una rete. Consentono la comunicazione wireless trasmettendo e ricevendo dati tra i dispositivi wireless e la rete cablata.

La collocazione di questi dispositivi dipende dall'architettura e dai requisiti della rete. I **Router** sono generalmente collocati sul perimetro della rete per gestire il traffico tra le reti. Gli **interruttori** sono distribuiti all'interno delle LAN per collegare i dispositivi e facilitare la comunicazione locale. I **Firewall** sono posizionati tra le reti per proteggere dalle minacce esterne. I **bilanciatori di carico** sono posizionati davanti ai server web per distribuire il traffico in modo efficiente. Gli **Access Point** sono posizionati strategicamente per fornire una copertura wireless nelle aree desiderate.

______

## Conclusione

La comprensione delle **tecnologie e dei concetti di routing** è fondamentale per gli amministratori di rete e i professionisti IT. I **protocolli di routing dinamico** come **RIP, OSPF, EIGRP e BGP** automatizzano il processo di scambio di informazioni di routing e si adattano ai cambiamenti della rete. **I protocolli di routing ibridi, vettori di distanza e allo stato di collegamento** offrono diversi approcci per determinare i percorsi ottimali. **L'instradamento statico e le rotte predefinite** forniscono un controllo manuale sulle decisioni di instradamento. Le tecniche di **gestione della larghezza di banda** come il **traffic shaping e il QoS** garantiscono un utilizzo efficiente della rete. Il confronto e il posizionamento appropriato dei dispositivi di rete migliora le prestazioni e la sicurezza della rete.

Padroneggiando le **tecnologie e i concetti di routing**, gli amministratori di rete possono costruire **reti robuste ed efficienti** che soddisfano le esigenze della connettività moderna.

## Obiettivi d’esame sulla scelta delle rotte e la ridondanza dei gateway

Il protocollo applica metrica e politica proprie ai suoi candidati. Per lo stesso prefisso il router installa la rotta utilizzabile della fonte con preferenza o distanza amministrativa migliore. In fase di inoltro sceglie il prefisso installato più lungo nella tabella di inoltro (FIB) che corrisponde alla destinazione. La rotta predefinita si applica senza corrispondenze più specifiche.

N10-009 cita BGP, EIGRP e OSPF per il routing dinamico. EIGRP è un protocollo avanzato a vettore di distanza, talvolta definito ibrido. Non costruisce la mappa topologica completa di OSPF. RIP e RIPng servono da confronto e non figurano negli obiettivi attuali. RIPv2 trasporta rotte IPv4 e RIPng è la versione distinta per IPv6.

La traduzione degli indirizzi (NAT) modifica gli indirizzi al confine della rete. La traduzione delle porte (PAT) usa anche le porte di trasporto per condividere un indirizzo esterno fra più host interni. Un protocollo di ridondanza del primo salto (FHRP) permette a più gateway di presentare un IP virtuale (VIP). Le sottointerfacce gestiscono più reti logiche con tag su una sola interfaccia fisica del router. In laboratorio annota dispositivo per funzione, direzione della traduzione, gateway del client e traffico dopo il guasto di un gateway. La configurazione base di Packet Tracer con un router non mostra la commutazione. Usa i dati forniti.

Distingui le materie obbligatorie dagli esempi integrativi tramite gli [obiettivi ufficiali N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4).
- [Obiettivi attuali di N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Leggere i dati di inoltro e commutazione (obiettivo 2.1)

Con la rotta predefinita e `192.0.2.0/24` installate, i pacchetti verso `192.0.2.40` seguono /24 per la **lunghezza del prefisso**. Nella costruzione della tabella, la distanza amministrativa distingue fonti dello stesso prefisso. Una distanza inferiore sulla rotta predefinita non prevale su /24.

**Verifica la traduzione.** Due client interni contattano lo stesso servizio remoto usando lo stesso numero di porta di origine. PAT assegna lo stesso indirizzo esterno con porte di origine tradotte diverse. Le associazioni inverse recapitano ogni risposta al client corretto. La NAT statica 1:1 riserva un indirizzo tradotto per ogni indirizzo interno. Nello scenario base manca un servizio esterno oltre R2. Esamina i dati su carta.

Usa questo registro **FHRP** fittizio per la verifica. I due gateway esistono solo su carta.

| Osservazione | Prima della manutenzione | Durante la manutenzione |
|---|---|---|
| Stato del gateway A | Attivo | Fuori servizio |
| Stato del gateway B | In attesa | Attivo |
| Gateway del client | VIP condiviso | Stesso VIP |
| Richiesta del client al servizio remoto | Riuscita | Tempo scaduto |

**Decisione.** I ruoli sono cambiati come previsto, ma il servizio resta fuori uso. Controlla la rotta a monte di B e il percorso di ritorno. Mantieni il VIP sul client e ripeti la richiesta dopo la riparazione.

______

### Distingui la rotta installata da quella usata per l’inoltro (obiettivo 2.1)

Per `192.0.2.0/24`, OSPF offre costo 30 e AD 110, mentre RIP offre due salti e AD 120. Entrambi i salti successivi sono raggiungibili. Con i valori predefiniti Cisco si installa OSPF per lo stesso prefisso. Il costo OSPF e il numero di salti di RIP misurano aspetti diversi.

È installata anche la rotta statica predefinita con AD 1. `192.0.2.40` usa la /24, mentre `203.0.113.7` usa la rotta predefinita. Se OSPF ritira la rotta e RIP rimane valido, si installa la /24 RIP. Registra il prefisso, la fonte, il salto successivo e l’esito di una prova del servizio in seguito alla modifica.

## Passaggi successivi

Prosegui con [Gestione della larghezza di banda e QoS (in inglese)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) o torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 06: instradamento

Estendi la [topologia condivisa del corso](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva lo stato iniziale come `06-before`.

**Configura e verifica:** Crea uno schema, una configurazione, una cattura, un log, un ticket o un rapporto di test. Includi prefisso più lungo, fonte, metriche, rotte statiche e predefinite, costo OSPF, NAT, PAT, FHRP, VIP e sottointerfacce. Collega ogni scelta a R1, R2, SW1, SW2, AP1, SRV1 o a un dispositivo finale. Annota risultato atteso e osservato.

### Introdurre un guasto e ripristinare il servizio

Aggiungi una rotta più specifica con salto successivo errato. Salva le prove della rotta e del tracciamento, poi rimuovi la rotta.

### Consegna e criterio di superamento

Consegna **`06-routing-technologies-concepts.md`** con scopo, nodi interessati, rischio, annullamento della modifica e riscontri dello stato iniziale, del guasto, del ripristino e della rimozione delle modifiche di prova.

**Superato:** Il rapporto copre tutti i temi e dimostra diagnosi, ripristino e rimozione delle modifiche di prova.

[Tappa precedente](/network-plus/network-services-connectivity-options-architecture/) | [Tappa successiva (in inglese)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Procedura ripetibile ed esempio compilato

Usa le sottointerfacce e le rotte del corso. Su R1 imposta OSPF con `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` e `network 10.255.0.0 0.0.0.3 area 0`. Su R2 aggiungi `network 10.255.0.0 0.0.0.3 area 0` e `network 198.51.100.1 0.0.0.0 area 0`. Verifica con `show ip ospf neighbor` e `show ip route ospf`. Il vicino deve mostrare `FULL` e R1 deve apprendere `198.51.100.1/32`. Verifica il prefisso più lungo con `show ip route <destination>`. Configura NAT/PAT soltanto su R2 dopo aver definito le interfacce interna ed esterna. Usa il registro FHRP fornito, perché la topologia iniziale ha un solo gateway interno.

### Riferimento per l’esame {#primary-reference}

Confronta le evidenze con l’obiettivo 2.1. Distingui le osservazioni FHRP del registro fornito dalle misure eseguite nel simulatore.

- [Obiettivi N10-009 in vigore, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
