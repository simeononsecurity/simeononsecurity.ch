---
title: "Corso CompTIA Network+ N10-009 e laboratori di risoluzione dei problemi"
date: 2023-07-28
toc: true
draft: false
description: "Esercitati sui guasti N10-009 con laboratori progressivi, una prova finale con tre guasti, trascrizioni e un esercizio sul percorso di ritorno IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Reti", "Corso di certificazione"]
tags: ["CompTIA Network+", "N10-009", "laboratorio di rete", "concetti di rete", "implementazione di rete", "operazioni di rete", "sicurezza di rete", "risoluzione dei problemi di rete", "preparazione all'esame"]
course_landing: true
course_keywords: ["risoluzione dei problemi di rete"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Illustrazione cartoon di una persona che tiene un badge di certificazione Network+, circondata da dispositivi di rete e cavi, che rappresenta il corso Network+ Mastery."
coverCaption: "Dai impulso alla tua carriera nelle reti"
---

**L'esame N10-009 ha cinque domini.** Usa gli obiettivi ufficiali per verificare ogni argomento prima di prenotare l'esame. Questo corso è una guida di studio, non un sostituto della pratica di configurazione supervisionata.

| Dominio | Peso | Focus di studio |
|---|---:|---|
| **Concetti di rete** | 23% | Protocolli, indirizzamento, porte e architettura |
| **Implementazione di rete** | 20% | Routing, commutazione, wireless e installazione fisica |
| **Operazioni di rete** | 19% | Monitoraggio, documentazione, servizi e ripristino |
| **Sicurezza di rete** | 14% | Accesso, segmentazione, hardening e minacce |
| **Risoluzione dei problemi di rete** | 24% | Metodo, isolamento dei guasti, strumenti ed evidenze |

## Risorse

Per i nomi aggiornati degli argomenti, consulta il [PDF di N10-009, versione 6.0](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652). Il link AzureEdge qui sotto rimanda alla versione 4.0.

- [Suggerimenti per superare gli esami CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Test di pratica Network+](/network-plus-practice-test/)
- [Obiettivi ufficiali dell'esame Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Video Network Plus di Professor Messer](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Risorse di apprendimento aggiuntive](/recommendations/learning_resources/)

## Dominio 1: Concetti di rete (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Grafica informativa con nodi di rete interconnessi che illustra i livelli del modello OSI e le loro funzioni. Ogni livello è colorato ed etichettato, creando una guida visiva per comprendere i livelli e le loro interazioni." caption="Orientarsi tra i livelli di rete: guida visiva ai fondamenti del modello OSI." >}}

### [tracciamento dei pacchetti OSI e reti virtuali](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#introduzione-ai-fondamenti-delle-reti}

- Introduzione all'importanza dei fondamenti delle reti
- Panoramica del modello OSI e dei concetti di incapsulamento
- Esplorazione delle topologie di rete e delle loro caratteristiche
- Spiegazione dettagliata dei sette livelli del modello OSI
- Funzioni, protocolli ed esempi associati a ogni livello
- Enfasi sul ruolo dell'incapsulamento nella trasmissione dei dati
- Esplorazione di varie topologie di rete: bus, stella, anello, maglia e ibrida
- Vantaggi, svantaggi e casi d'uso di ogni topologia
- Discussione dell'impatto della topologia su prestazioni e tolleranza ai guasti
- Confronto tra LAN, WAN, MAN, PAN e WLAN
- Comprensione dell'ambito e dei casi d'uso tipici di ogni tipo di rete
- Differenza tra reti client-server e peer-to-peer
- Seguire ICMP e HTTP attraverso un router, verificare il ripristino del collegamento e confrontare progetti di rete moderni

[Individua una VLAN errata sullo switch virtuale](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Verifica che cosa protegge un tunnel GRE (obiettivi 1.4 e 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Cavi, connettori e indirizzamento IP (in inglese)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#cavi-connettori-e-indirizzamento-ip}

- Panoramica dei diversi tipi di cavo e del loro uso appropriato
- Spiegazione di connettori, standard di terminazione e tipi di fibra
- Configurazione delle subnet e comprensione degli schemi di indirizzamento IP

### [Porte, protocolli e servizi di rete (in inglese)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#porte-protocolli-e-servizi-di-rete}

- Spiegazione delle porte e dei protocolli comuni e delle loro applicazioni
- Introduzione di alternative cifrate per la comunicazione sicura
- Comprensione dei tipi di protocollo IP e della differenza tra connection-oriented e connectionless

### [Servizi di rete, DHCP, DNS e ora sicura](/network-plus/network-services-connectivity-options-architecture/) {#servizi-di-rete-opzioni-di-connettività-e-architettura}

- Esplorazione dei servizi DHCP, DNS e NTP e delle loro funzionalità
- [Confrontare le evidenze di client, relay e server quando il lease DHCP non arriva](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Verifica data, scarto e autenticazione di un campione orario](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Verifica DNSSEC su una connessione cifrata](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Diagnostica una risposta DNS negativa in cache](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Comprensione dell'architettura di rete aziendale e dei datacenter di base
- Sintesi dei concetti cloud e delle opzioni di connettività
- Spiegazione dei diversi tipi di connessione nelle storage area network
- Discussione delle tecnologie Fibre Channel, FCoE e iSCSI

### [Servizi di calcolo in cloud e concetti di infrastruttura (in inglese)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#cloud-computing-e-concetti-di-infrastruttura}

- Comprensione dei modelli di deployment: pubblico, privato, ibrido e community
- Spiegazione dei modelli di servizio: SaaS, IaaS, PaaS e DaaS
- Introduzione all'infrastructure as code e alla sua importanza nell'automazione
- Esplorazione delle implicazioni di sicurezza nel cloud computing e nella multitenancy
- Comprensione dei concetti di elasticità e scalabilità nelle reti
- Sottolineatura dell'importanza delle misure di sicurezza di rete


## Dominio 2: Implementazione di rete (20%)

{{< figure src="network-devices-management.webp" alt="Immagine di un tecnico di rete che gestisce un pannello di controllo con vari dispositivi di rete, come router, switch e access point. Il tecnico collega cavi, configura impostazioni e ottimizza le prestazioni della rete. I dispositivi sono etichettati e colorati per chiarezza." caption="Padroneggiare la rete: gestione efficiente dei dispositivi di rete." >}}

### [Introduzione ai dispositivi di rete (in inglese)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#introduzione-ai-dispositivi-di-rete}

- Panoramica dei dispositivi di rete e dei loro ruoli
- Spiegazione di switch di livello 2, router, hub, access point e altri dispositivi
- Confronto tra vari dispositivi di rete e le loro funzionalità

### [Tecnologie e concetti di routing](/network-plus/routing-technologies-concepts/)

- [Verifica il ritardo nella coda in uscita](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Comprensione dei protocolli di routing dinamico: RIP, OSPF, EIGRP, BGP
- Spiegazione dei protocolli link state, distance vector e ibridi
- Configurazione e uso del routing statico e delle route predefinite

### [Code QoS, regolazione del flusso e controllo delle velocità (in inglese)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#gestione-della-larghezza-di-banda-e-qos}

- [Calcola i dati accodati durante un picco e scegli come limitare il traffico (in inglese)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Introduzione alla gestione della larghezza di banda e al traffic shaping
- Spiegazione dei principi e delle tecniche di quality of service (QoS)
- Implementazione di QoS per dare priorità al traffico di rete

### [Funzionalità e configurazioni della commutazione Ethernet (in inglese)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#funzionalità-e-configurazioni-della-commutazione-ethernet}

- Configurazione e deployment di VLAN e Voice VLAN
- Spiegazione delle configurazioni delle porte, del tagging e dell'aggregazione
- Implementazione di port security, mirroring e jumbo frame

### [Associazioni ARP e verifica dei conflitti IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#address-resolution-protocol-arp-e-neighbor-discovery-protocol}

- Comprensione di ARP e del suo ruolo nella risoluzione degli indirizzi IP in indirizzi MAC
- Spiegazione del Neighbor Discovery Protocol (NDP) nelle reti IPv6
- Risoluzione dei problemi comuni legati ad ARP e NDP

[Confronta le prove ARP per DHCP e indirizzi statici](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Verifica il ripristino dopo un conflitto di indirizzi IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Norme e tecnologie senza fili](/network-plus/network-plus-course-wireless-standards-technologies/) {#standard-e-tecnologie-wireless}

- Esplorazione dei diversi standard 802.11: a, b, g, n, ac, ax
- Frequenze, portata e channel bonding nelle reti wireless
- Panoramica dei tipi di antenna, degli standard di crittografia e delle configurazioni SSID

### [Tecnologie cellulari e comunicazioni senza fili (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#tecnologie-cellulari-e-comunicazione-wireless}

- Comprensione delle tecnologie cellulari: CDMA, GSM, LTE, 3G, 4G, 5G
- Esplorazione dei concetti di MIMO e MU-MIMO nella comunicazione wireless
- Analisi dei progressi e delle implicazioni delle reti cellulari


## Dominio 3: Operazioni di rete (19%)

{{< figure src="network-performance-monitoring.webp" alt="Immagine di un network operations center (NOC) con più schermi che mostrano metriche di prestazione in tempo reale, log e dati dei sensori ambientali. I tecnici monitorano e gestiscono le prestazioni della rete e affrontano eventuali problemi. Il NOC è ben organizzato e dotato di strumenti di monitoraggio avanzati." caption="Ottimizzare le prestazioni della rete: dentro il network operations center (NOC)." >}}

### [Monitoraggio e gestione delle prestazioni (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#monitoraggio-e-gestione-delle-prestazioni}
- Introduzione alle metriche di prestazione e ai sensori
- Comprensione delle metriche di prestazione di dispositivo e chassis
- Monitoraggio di temperatura, uso della CPU e memoria
- Metriche di rete: larghezza di banda, latenza e jitter
- Panoramica di SNMP (protocollo semplice di gestione della rete)
- Uso di trap, OID e MIB per il monitoraggio

### [Log e registrazione di rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#log-e-registrazione-di-rete}
- Importanza dei log dei dispositivi di rete
- Revisione dei log e il suo significato
- Tipi di log: log di traffico, log di audit, syslog
- Livelli di logging e livelli di severità
- Statistiche e stato delle interfacce e loro interpretazione
- Monitoraggio degli errori o degli avvisi delle interfacce

### [Fattori ambientali e sensori (in inglese)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#fattori-ambientali-e-sensori}
- Monitoraggio dei fattori ambientali: temperatura, umidità, elettricità
- Importanza del monitoraggio del flooding e del suo impatto sulla rete
- Baseline e loro significato nel monitoraggio della rete
- Panoramica dei dati NetFlow per l'analisi di rete
- Monitoraggio dell'uptime e del downtime della rete

### [Piani, procedure e politiche (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#piani-procedure-e-politiche}
- Introduzione a piani e procedure nelle operazioni di rete
- Gestione delle modifiche e il suo ruolo nel mantenere la stabilità della rete
- Piano di risposta agli incidenti, piano di disaster recovery e piano di continuità operativa
- Ciclo di vita del sistema e il suo impatto sulle operazioni di rete
- Procedure operative standard (SOP) per la gestione della rete

### [Documentazione e politiche (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#documentazione-e-politiche}
- Importanza dei documenti e delle politiche organizzative
- Panoramica della documentazione comune: diagrammi di rete, schemi di cablaggio
- Report di site survey e report di audit e valutazione
- Configurazioni di baseline e il loro ruolo nella gestione della rete
- Comprensione degli accordi comuni: NDA, SLA, MOU

### [Disponibilità e resilienza della rete (in inglese)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#disponibilità-e-resilienza-della-rete}
- Spiegazione dei concetti di alta disponibilità (HA) e disaster recovery (DR)
- Bilanciamento del carico e il suo ruolo nel garantire la disponibilità della rete
- Multipathing e NIC teaming per la ridondanza
- Hardware ridondante e clustering per migliorare la resilienza della rete
- Supporto di strutture e infrastrutture per l'uptime della rete

### [Backup e ripristino (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#backup-e-ripristino}
- Importanza del backup e ripristino dei dispositivi di rete
- Backup e ripristino dello stato e della configurazione dei dispositivi
- Comprensione dei diversi siti di ripristino: cold, warm, hot e cloud
- Implementazione di meccanismi di ridondanza e alta disponibilità (HA)
- MTTR, MTBF, RTO e RPO nelle operazioni di rete

## Dominio 4: Sicurezza di rete (14%)

{{< figure src="network-security-administration.webp" alt="Immagine di un amministratore di rete che configura un firewall di rete, implementa liste di controllo degli accessi (ACL) e gestisce aggiornamenti di patch e firmware sui dispositivi di rete. L'amministratore lavora con impegno per rafforzare la sicurezza della rete e proteggere dalle vulnerabilità." caption="Rafforzare la sicurezza di rete: la vigilanza dell'amministratore in azione." >}}

### [Rafforzamento della sicurezza di rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#tecniche-di-hardening-della-rete}
- Introduzione all'hardening della rete
- Best practice per l'hardening della rete
- Messa in sicurezza di SNMP (protocollo semplice di gestione della rete)
- Implementazione di Router Advertisement (RA) Guard
- Configurazione di port security e dynamic ARP inspection
- Control plane policing e VLAN private

### [Sicurezza fisica e la sua importanza (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#sicurezza-fisica-e-la-sua-importanza}
- Comprensione del significato della sicurezza fisica
- Implementazione delle best practice per la sicurezza fisica
- Messa in sicurezza delle porte switch e disattivazione dei servizi non necessari
- Cambio delle password predefinite e applicazione della complessità delle password
- Implementazione di DHCP snooping e cambio della VLAN predefinita

### [Aggiornamenti del firmware e correzioni software (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#gestione-di-patch-e-firmware}
- Importanza della gestione di patch e firmware nella sicurezza di rete
- Best practice per gestire patch e aggiornamenti firmware
- Configurazione di liste di controllo degli accessi e accesso basato sui ruoli
- Comprensione delle regole del firewall e del deny implicito ed esplicito
- Considerazioni e best practice per la sicurezza wireless

### [Sicurezza senza fili e accesso IoT](/network-plus/network-plus-course-wireless-security-iot-access/) {#sicurezza-wireless-e-accesso-iot}
- Implementazione del filtro MAC e del corretto posizionamento delle antenne
- Impostazione di livelli di potenza adeguati per le reti wireless
- Configurazione dell'isolamento dei client wireless e della rete guest
- Comprensione delle preshared key (PSK) e di EAP (protocollo di autenticazione estensibile)
- Limitazione dell’accesso per area geografica e uso di un portale web per l’accesso degli ospiti
- Considerazioni per l'accesso IoT e la messa in sicurezza dei dispositivi IoT

### [Metodi di rilevamento e prevenzione (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#metodi-di-rilevamento-e-prevenzione}
- Esplorazione di vari metodi di rilevamento per la sicurezza di rete
- Implementazione del rilevamento tramite telecamera e del rilevamento del movimento
- Uso di tag per asset e meccanismi di rilevamento delle manomissioni
- Formazione dei dipendenti e il suo ruolo nella prevenzione
- Implementazione di hardware per il controllo accessi come lettori di badge e biometria
- Importanza del blocco di rack, armadi e vestiboli per il controllo accessi

### [Dismissione dei beni e cancellazione sicura dei dati (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#dismissione-e-sanitizzazione-degli-asset}
- Best practice per la dismissione degli asset nella sicurezza di rete
- Esecuzione del ripristino di fabbrica e cancellazione delle configurazioni
- Sanitizzazione dei dispositivi prima della dismissione per garantire la sicurezza dei dati
- Metodi corretti per smaltire gli asset di rete in modo sicuro


## Dominio 5: Risoluzione dei problemi di rete (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="Immagine di un tecnico di rete che usa strumenti diagnostici, come un cable tester e un laptop con strumenti software di rete, per risolvere problemi di connettività di rete. Il tecnico è circondato da un rack di rete e cavi." caption="Risoluzione dei problemi di rete in azione: il tecnico risolve problemi di connettività." >}}

### [Metodologia di risoluzione dei problemi di rete](/network-plus/network-troubleshooting-methodology/)

- Introduzione alla risoluzione dei problemi di rete
- Identificare il problema: raccogliere informazioni, interrogare gli utenti e determinare i sintomi
- Stabilire una teoria della causa probabile: considerare più approcci e usare il modello OSI
- Verificare la teoria per determinare la causa: confermare o ristabilire le teorie
- Stabilire un piano d'azione: risolvere il problema e identificare gli effetti potenziali
- Implementare la soluzione o escalare: correggere il problema o escalare se necessario
- Verificare la piena funzionalità del sistema: assicurarsi che il problema sia risolto e implementare misure preventive
- Documentare risultati, azioni, esiti e lezioni apprese. Verifica che l’utente completi l’attività iniziale prima di chiudere il ticket.
- [Pianifica una correzione con un ripristino chiaro](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Risoluzione dei problemi di connettività dei cavi (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#risoluzione-dei-problemi-di-connettività-dei-cavi}
- Considerazioni comuni sui cavi: throughput, velocità e distanza
- Comprensione dei cavi schermati e non schermati, plenum e riser-rated
- Esplorazione delle applicazioni dei cavi: cavi rollover e console, cavi crossover e Power over Ethernet
- Risoluzione dei problemi comuni dei cavi: attenuazione, interferenze, pinout errato, porte guaste, open e short e altro
- Strumenti essenziali per la risoluzione dei problemi dei cavi: crimpatrice, punchdown tool, tone generator, cable tester e altro

### [Strumenti di rete, ripristino del gateway e vicini](/network-plus/network-plus-course-network-software-tools-commands/) {#strumenti-e-comandi-software-di-rete}
- Esplorazione degli strumenti software di rete essenziali: analizzatore WiFi, analizzatore di protocollo, tester di velocità della larghezza di banda e altro
- Comprensione degli strumenti da riga di comando: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert e altro
- Comandi di base della piattaforma di rete per la risoluzione dei problemi: `show interface`, `show config`, `show route` e altro. Verifica la sintassi del sistema operativo del dispositivo prima di eseguire il comando.
- Considerazioni sull'uso degli strumenti e dei comandi software di rete: revisione della configurazione dei dispositivi, tabelle di routing e altro
[Verifica quale switch è collegato all’uplink](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Risoluzione dei problemi generali di rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#risoluzione-dei-problemi-generali-di-rete}
- Problemi di rete comuni: collisioni, broadcast storm, indirizzi MAC e IP duplicati, routing asimmetrico e altro
- Tecniche di risoluzione per problemi specifici: switching loop, routing loop, problemi del server DHCP e altro
- Considerazioni sulle prestazioni di rete e baseline
- Gestione dei problemi legati alla sicurezza: impostazioni del firewall, servizi, porte e indirizzi bloccati e altro
- Esplorazione delle sfide di DNS, NTP, BYOD e funzionalità con licenza

## Laboratorio progressivo N10-009

Usa **Cisco Packet Tracer**, la versione stabile non beta più recente offerta tramite Cisco Networking Academy. La baseline usa solo dispositivi Packet Tracer integrati. Non serve scaricare immagini IOS. Mantieni il progetto isolato dalle reti di produzione.

**Prerequisiti:** un computer supportato dalla versione attuale di Packet Tracer, un account gratuito Cisco Networking Academy e il permesso di installare software e salvare file di progetto.

**Tempo:** prevedi da 20 a 30 ore per i 29 checkpoint e 3 ore per l'esame finale pratico.

### Topologia

```text
Cloud Internet
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                  AP2 )) IOT1
```

- **R1** instrada le VLAN del campus e si connette a R2 tramite `10.255.0.0/30`.
- **R2** rappresenta il bordo WAN. Il suo loopback `198.51.100.1/32` rappresenta un target di test esterno.
- **SW1** e **SW2** usano due link per il lavoro successivo su VLAN, spanning tree e aggregazione.
- **AP1** serve l'SSID dello staff sulla VLAN 10. **AP2** serve l'SSID IoT sulla VLAN 40.
- **PC-A**, **PC-B**, **LAP1** e **IOT1** forniscono gli endpoint di test.
- **SRV1** si collega a SW2 nella VLAN 30 su `10.10.30.10/24`. Fornisce i servizi Packet Tracer supportati man mano che le lezioni li aggiungono.

### Piano di indirizzamento

| Segmento | Prefisso IPv4 | Prefisso di documentazione IPv6 | Gateway |
|---|---|---|---|
| **VLAN 10 Utenti** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` e `::1` |
| **VLAN 20 Voce** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` e `::1` |
| **VLAN 30 Server** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` e `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` e `::1` |
| **VLAN 99 Gestione** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` e `::1` |
| **Da R1 a R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

Il blocco `2001:db8::/32` è riservato alla documentazione. Il laboratorio lo usa per evitare collisioni con assegnazioni IPv6 reali.

La configurazione di base verifica la connettività IPv4 verso R2. Configura l’indirizzo IPv6 di transito riservato a R2 in questo [esercizio sul percorso di ritorno IPv6 (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53) facoltativo, usando una copia separata del progetto.

### Ottenere Packet Tracer legalmente

1. Crea o usa un account Cisco Networking Academy.
2. Iscriviti al corso gratuito di Cisco [Corso introduttivo a Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000).
3. Scarica l'installer stabile non beta più recente dal corso. Non usare mirror, installer condivisi o immagini IOS di terze parti.
4. Installa il pacchetto per il tuo sistema operativo, accetta la licenza di Cisco e accedi.
5. Apri **Help > About**. Registra la versione in `00-environment.md`.

### Inventario dei dispositivi

Aggiungi questi dispositivi integrati:

| Nome nel laboratorio | Dispositivo Packet Tracer | Quantità |
|---|---|---:|
| **R1, R2** | router 2911 | 2 |
| **SW1, SW2** | switch 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Qualsiasi dispositivo IoT wireless finale | 1 |

### Mappa esatta delle porte

| Porta del dispositivo | Porta connessa | Ruolo |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Transito routed |
| **R1 G0/1** | SW1 G0/1 | Trunk 802.1Q del campus |
| **SW1 G0/2** | SW2 G0/1 | Trunk 802.1Q tra switch |
| **SW1 F0/1** | PC-A F0 | Accesso VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | Accesso VLAN 30 |
| **SW2 F0/2** | PC-B F0 | Accesso VLAN 10 |
| **SW2 F0/3** | AP1 Port 0 | Accesso VLAN 10 per lo staff |
| **SW2 F0/4** | AP2 Port 0 | Accesso VLAN 40 per IoT |
| **LAP1 Wireless0** | radio di AP1 | Wireless dello staff |
| **IOT1 wireless** | radio di AP2 | Wireless IoT |

Usa cavi in rame straight-through per tutte le connessioni cablate. Packet Tracer gestisce il crossover medium-dependent Ethernet su questi modelli di dispositivo.

### Configurazione di base del router

Inserisci questa configurazione su R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Inserisci questa configurazione su R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Configurazione di base degli switch

Inserisci questo blocco condiviso su entrambi gli switch:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

Su SW1, inserisci:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

Su SW2, inserisci:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Configurazione dei dispositivi terminali {#configurazione-degli-endpoint}

Usa **Desktop > IP Configuration** su ogni endpoint:

| Endpoint | Indirizzo IPv4 | Maschera | Gateway | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Apri la scheda **Config** di ogni access point. Assegna ad AP1 l'SSID `LAB-STAFF` e ad AP2 l'SSID `LAB-IOT`. Seleziona WPA2-PSK quando disponibile. Crea una chiave solo per il laboratorio e tienila fuori dagli screenshot inviati. Collega LAP1 ad AP1 e IOT1 ad AP2. Assegna a LAP1 `10.10.10.30/24` e a IOT1 `10.10.40.30/24` con i rispettivi gateway VLAN.

### Verifica di base

Esegui:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Fatti attesi:

- R1 G0/0 e G0/1 mostrano `up/up`.
- R1 elenca le route connesse per tutte e cinque le VLAN e per `10.255.0.0/30`.
- SW1 e SW2 elencano le VLAN 10, 20, 30, 40 e 99.
- I trunk consentono tutte e cinque le VLAN.
- PC-A raggiunge il suo gateway, SRV1 e il loopback di R2.
- Il trace verso `198.51.100.1` attraversa `10.10.10.1` e `10.255.0.2`.

Salva il file come `network-plus-n10-009-baseline.pkt`. Poi salva una seconda copia per ogni checkpoint. Non modificare il file di baseline.

### Limiti di Packet Tracer e percorso delle evidenze fornite

Packet Tracer non riproduce ogni tecnologia N10-009. Usa il lavoro live in Packet Tracer solo dove il dispositivo scelto supporta il comando o il servizio. Per il resto usa le evidenze di esempio compilate nella lezione corrispondente.

| Argomento | Percorso nel corso |
|---|---|
| **Mappe dei cavi, livelli ottici, OTDR, budget PoE** | Analizza le evidenze fornite sul livello fisico. Non dichiarare una misurazione simulata. |
| **Temperatura, umidità, acqua, alimentazione e NetFlow** | Analizza i campioni in stile CSV e le soglie forniti. |
| **LTE, 5G, survey RF reali** | Analizza i dati radio e di survey forniti. |
| **IAM cloud, fatturazione, connettività diretta** | Usa il progetto cartaceo locale e il fixture fornito con le route policy. Non servono account cloud né costi. |
| **SNMPv3, NTS, PTP, syslog TLS, RADIUS avanzato** | Usa le trascrizioni dei comandi e i campioni di eventi forniti quando Packet Tracer omette la funzionalità. |
| **VRRP, load balancer, cluster, alimentazione, siti di ripristino** | Usa il record fornito dei domini di guasto. Esegui in Packet Tracer solo il failover di link e route. |
| **Accesso fisico, telecamere, badge, dismissione, guasto del firmware** | Usa record fittizi. Non trattare l'eliminazione di un progetto come controllo fisico o sanitizzazione dei supporti. |

### Rilevazione della configurazione di riferimento {#preparazione-della-baseline}

1. Costruisci l'inventario dei dispositivi e la mappa delle porte esatti.
2. Applica le configurazioni di router e switch.
3. Applica le impostazioni degli endpoint e del wireless.
4. Esegui ogni comando di verifica di base.
5. Correggi qualsiasi discrepanza prima di iniziare il checkpoint 1.
6. Salva la baseline in sola lettura ed esporta le configurazioni dei dispositivi.

**Evidenze attese della baseline:** ogni endpoint raggiunge il suo gateway. PC-A raggiunge SRV1. R1 raggiunge R2 su `10.255.0.2`. La tabella MAC degli switch elenca ogni endpoint collegato sulla porta di accesso attesa.

**Artefatto della baseline:** salva `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` e le configurazioni esportate. Registra nome e versione del simulatore.

### Regole delle tappe di verifica {#regole-dei-checkpoint}

Ogni lezione produce un artefatto numerato. Ogni artefatto deve includere:

- **Registro delle modifiche** con scopo, dispositivi interessati, rischio e passo di rollback
- **Evidenze prima** da un comando, una cattura, un diagramma, un contatore o un record
- **Evidenze del guasto** dal guasto controllato assegnato
- **Evidenze di ripristino** dopo la rimozione del guasto
- **Dichiarazione di pulizia** con il nome dello snapshot ripristinato o della modifica approvata mantenuta

Un checkpoint è superato quando le evidenze attese corrispondono, il guasto è diagnosticato dalle evidenze, il servizio torna dopo la pulizia e l'artefatto indicato esiste.

## Esame finale pratico

Parti da una copia di `network-plus-n10-009-baseline.pkt`. Usa questi tre guasti fissi così che chi studia non abbia bisogno di un partner:

1. Su SW2 inserisci `interface g0/1` e `switchport trunk allowed vlan 10,20,40,99`.
2. Su PC-A apri **Desktop > IP Configuration** e sostituisci il gateway predefinito con `10.10.10.254`.
3. Su R2 rimuovi `ip route 10.10.0.0 255.255.0.0 10.255.0.1` e aggiungi `ip route 10.10.0.0 255.255.0.0 Null0`.

Applica un guasto alla volta senza leggere i passaggi di riparazione qui sotto. Salva ogni copia guasta. Diagnostica e ripara con il metodo del corso.

1. Apri un ticket e registra ambito, utenti interessati, limiti di sicurezza e ora di inizio.
2. Disegna il percorso atteso dei pacchetti.
3. Raccogli evidenze su interfacce, VLAN, route, indirizzi, risoluzione dei nomi e servizi.
4. Ordina almeno due ipotesi. Verifica prima l'ipotesi meno invasiva.
5. Ripara ogni causa confermata tramite un registro delle modifiche scritto.
6. Verifica il traffico utente, il traffico di gestione, i log, l'ora e il monitoraggio dopo la riparazione.
7. Ripristina lo snapshot pulito e ripeti i test di connettività principali.

**Consegna:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` e `final-configs/`.

**Diagnosi attese:** il guasto 1 isola SRV1 mentre il traffico della VLAN 10 attraversa ancora il trunk. Il guasto 2 blocca PC-A oltre la sua subnet locale. Il guasto 3 permette al traffico di uscire da R1 ma interrompe il percorso di ritorno da R2.

**Verifica della riparazione:** ripristina la lista consentita di SW2 su `10,20,30,40,99`, il gateway di PC-A su `10.10.10.1`, rimuovi la route Null0 di R2 e ripristina `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Ripeti i comandi di base e confronta l'output con `00-connectivity.txt`.

**Criterio di superamento:** identifica tutti e tre i guasti, evita modifiche non correlate, conserva le evidenze prima e dopo, ripristina ogni servizio richiesto, spiega ogni percorso dei pacchetti e torna allo stato di baseline esatto.

### Prova pratica finale con i dati forniti

Se non hai un simulatore o una cattura dei pacchetti, usa il **percorso basato sui registri forniti** per la prova finale con tre guasti. Ogni riga descrive una prova separata che parte dalla configurazione di riferimento senza guasti. PC-A e PC-B usano la VLAN 10. SRV1 usa la VLAN 30 e l’interfaccia di loopback appartiene a R2. Applica gli obiettivi 2.1, 2.2, 5.1, 5.3 e 5.5. Prima di leggere le diagnosi attese riportate sopra, annota per ogni riga un guasto probabile, un’ipotesi alternativa e una verifica.

| Prova | Osservazioni durante il guasto |
|---|---|
| **A** | PC-A raggiunge PC-B e il proprio gateway, ma non SRV1. Il trunk di SW1 ammette la VLAN 30. L’elenco delle VLAN ammesse sul trunk di SW2 comprende 10, 20, 40 e 99. La porta di accesso di SRV1 è attiva sulla VLAN 30. |
| **B** | PC-A raggiunge PC-B e il gateway di riferimento tramite indirizzo. Il gateway configurato su PC-A differisce da quello di riferimento. Sul segmento locale le richieste ARP per il gateway configurato restano senza risposta. PC-A non raggiunge SRV1 tramite indirizzo, mentre PC-B ci riesce. |
| **C** | PC-A raggiunge SRV1 e R1 raggiunge il loopback di R2. R2 registra una richiesta di eco da PC-A. Per raggiungere PC-A, R2 seleziona la rotta aggregata tramite `Null0`. PC-A non riceve risposta. |

**Confronta i dati.** La prova A indica una restrizione sul trunk, anche se lo stesso trunk trasporta il traffico della VLAN 10. La prova B indica un gateway errato sull’host, anche se PC-A raggiunge direttamente il router corretto sul segmento locale. Nella prova C la richiesta arriva a R2. La rotta di ritorno selezionata scarta la risposta, quindi in questa prova il percorso di andata esiste.

**Verifica ogni correzione.** Nella prova A, verifica che entrambi gli elenchi ammettano la VLAN 30 e che PC-A e PC-B raggiungano SRV1. Nella prova B, il gateway configurato deve coincidere con quello di riferimento e PC-A deve raggiungere SRV1 tramite indirizzo. Nella prova C, R2 deve scegliere l’interfaccia di transito di R1 come prossimo salto verso PC-A e PC-A deve ricevere una risposta dal loopback. Una prova riuscita tramite indirizzo conferma la raggiungibilità. Se il servizio continua a non funzionare tramite nome, verifica separatamente il DNS e il servizio.

**Consegna le evidenze tratte dai registri.** Se non hai esportato la cattura, usa **`final-packet-evidence.txt`** al posto di **`final-captures.pcapng`**. Contrassegna ogni estratto con `supplied` (fornito) oppure `observed` (osservato) e indica il punto di raccolta, la direzione, il risultato e i limiti delle conclusioni. Se usi solo i dati forniti, disegna la topologia e documenta i risultati e le configurazioni attesi dopo la correzione. Per superare l’esercizio, spiega tutti e tre i guasti e descrivi le verifiche previste per ciascuna correzione. Segna il ripristino del servizio e la pulizia delle istantanee come non verificati finché non osservi entrambi nel simulatore.

## Ambito attuale dell'esame

Gli obiettivi ufficiali N10-009 elencano cinque domini: Concetti di rete al 23%, Implementazione di rete al 20%, Operazioni di rete al 19%, Sicurezza di rete al 14% e Risoluzione dei problemi di rete al 24%. Controlla il documento dell'organizzazione che emette la certificazione prima di prenotare un esame.

- [Obiettivi dell'esame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi attuali di CompTIA Network+ N10-009, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Prefisso di documentazione IPv6, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Copertura degli obiettivi numerati N10-009

Usa questa tabella insieme al PDF della versione 6.0 nella sezione «Ambito attuale dell'esame». Ogni collegamento porta a una lezione sull’argomento numerato. Consulta il PDF per i sottoargomenti specifici e annota quali esempi esulano dalle capacità del simulatore.

| Obiettivo | Lezioni e contenuti |
|---|---|
| 1.1 Modello di riferimento OSI | [Introduzione ai fondamenti delle reti](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Dispositivi, applicazioni e funzioni | [Introduzione ai dispositivi di rete (in inglese)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Servizi di rete, opzioni di connettività e architettura](/network-plus/network-services-connectivity-options-architecture/), [Gestione della larghezza di banda e QoS (in inglese)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Concetti e connettività del cloud | [Cloud computing e concetti di infrastruttura (in inglese)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Servizi di rete, opzioni di connettività e architettura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Porte, protocolli, servizi e tipi di traffico | [Porte, protocolli e servizi di rete (in inglese)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Mezzi di trasmissione e ricetrasmettitori | [Cavi, connettori e indirizzamento IP (in inglese)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Risoluzione dei problemi di connettività dei cavi (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologie, architetture e tipi di rete | [Introduzione ai fondamenti delle reti](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Servizi di rete, opzioni di connettività e architettura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 Indirizzamento di rete IPv4 | [Cavi, connettori e indirizzamento IP (in inglese)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Ambienti di rete moderni | [Cloud computing e concetti di infrastruttura (in inglese)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Servizi di rete, opzioni di connettività e architettura](/network-plus/network-services-connectivity-options-architecture/), [Tecniche di hardening della rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Tecnologie di instradamento | [Tecnologie e concetti di routing](/network-plus/routing-technologies-concepts/) |
| 2.2 Tecnologie e funzioni di commutazione | [Funzionalità e configurazioni della commutazione Ethernet (in inglese)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Dispositivi e tecnologie senza fili | [Standard e tecnologie wireless](/network-plus/network-plus-course-wireless-standards-technologies/), [Sicurezza wireless e accesso IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Installazioni fisiche | [Fattori ambientali e sensori (in inglese)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Sicurezza fisica e la sua importanza (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Processi e procedure organizzative | [Piani, procedure e politiche (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Documentazione e politiche (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Gestione di patch e firmware (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Tecnologie di monitoraggio della rete | [Monitoraggio e gestione delle prestazioni (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Log e registrazione di rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Strumenti e comandi software di rete](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Principi di ripristino dopo un disastro | [Disponibilità e resilienza della rete (in inglese)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Backup e ripristino (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 Servizi di rete IPv4 e IPv6 | [Servizi di rete, opzioni di connettività e architettura](/network-plus/network-services-connectivity-options-architecture/), [Address Resolution Protocol (ARP) e Neighbor Discovery Protocol](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Cavi, connettori e indirizzamento IP (in inglese)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Metodi di accesso e gestione della rete | [Tecniche di hardening della rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Sicurezza wireless e accesso IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Strumenti e comandi software di rete](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Basi della sicurezza di rete | [Tecniche di hardening della rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Sicurezza fisica e la sua importanza (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Attacchi alla rete e conseguenze | [Sicurezza wireless e accesso IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Tecniche di hardening della rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Risoluzione dei problemi generali di rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Funzioni di sicurezza e difese di rete | [Tecniche di hardening della rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Gestione di patch e firmware (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Sicurezza wireless e accesso IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Metodo di risoluzione dei problemi | [Metodologia di risoluzione dei problemi di rete](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Problemi di cablaggio e interfacce fisiche | [Risoluzione dei problemi di connettività dei cavi (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Strumenti e comandi software di rete](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Problemi dei servizi di rete | [Servizi di rete, opzioni di connettività e architettura](/network-plus/network-services-connectivity-options-architecture/), [Risoluzione dei problemi generali di rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Problemi di prestazioni | [Monitoraggio e gestione delle prestazioni (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Risoluzione dei problemi generali di rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Strumenti o protocolli adatti | [Strumenti e comandi software di rete](/network-plus/network-plus-course-network-software-tools-commands/), [Metodologia di risoluzione dei problemi di rete](/network-plus/network-troubleshooting-methodology/) |

### Corrispondenze aggiuntive per i sottoargomenti della versione 6.0

Consulta anche queste lezioni quando verifichi i punti indicati nel documento ufficiale della versione 6.0.

| Voce dell’obiettivo | Lezioni di riferimento |
|---|---|
| 3.2 Duplicazione delle porte e versioni SNMP | [Funzionalità e configurazioni della commutazione Ethernet (in inglese)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Tecniche di hardening della rete (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 VPN senza client, con tunnel diviso o completo, host di salto e gestione in banda o fuori banda | [Servizi di rete, opzioni di connettività e architettura](/network-plus/network-services-connectivity-options-architecture/), [Strumenti e comandi software di rete](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Sistemi esca e ubicazione dei dati | [Metodi di rilevamento e prevenzione (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Documentazione e politiche (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Salto tra VLAN, ricerca tra i rifiuti e osservazione da dietro le spalle | [Metodi di rilevamento e prevenzione (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Sicurezza fisica e la sua importanza (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Roaming senza fili | [Standard e tecnologie wireless](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Generatore di toni e localizzatore visivo di guasti | [Risoluzione dei problemi di connettività dei cavi (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Ambito della prova pratica

La banca dati Network+ collegata contiene 68 domande. Le lezioni e le tabelle di questa pagina trattano più argomenti. La banca da sola non dimostra la copertura di ogni obiettivo N10-009. Usa gli obiettivi ufficiali come elenco di controllo e annota un esempio svolto o una decisione diagnostica per ciascun argomento che segni come studiato.
