---
title: "CompTIA Network+ N10-009: ARP, NDP e conflitti di indirizzi IPv6"
date: 2023-07-10
toc: true
draft: false
description: "Confronta associazioni ARP statiche e da DHCP. Verifica il ripristino IPv6 con la cattura e lo stato dell’interfaccia."
genre:
- Tecnologia
- Reti
- Protocolli
- Certificazione Network+
- Risoluzione dei Problemi
- Sicurezza di Rete
- IPv4
- IPv6
- Comunicazione di Rete
- Risoluzione Indirizzi
tags:
- ARP
- Address Resolution Protocol
- Neighbor Discovery Protocol
- NDP
- indirizzo IP
- indirizzo MAC
- comunicazione di rete
- risoluzione dei problemi
- ottimizzazione della rete
- sicurezza di rete
- IPv4
- IPv6
- protocolli di rete
- risoluzione degli indirizzi
- amministratori di rete
- certificazione CompTIA Network+
- dispositivi di rete
- cache ARP
- ARP spoofing
- messaggi NDP
- Router Advertisement
- Neighbor Solicitation
- Neighbor Advertisement
- Router Solicitation
- analisi del traffico di rete
- aggiornamenti firmware
- prestazioni di rete
- connettività di rete
- Risoluzione degli indirizzi IP in indirizzi MAC
- Spiegazione del Neighbor Discovery Protocol
- Risoluzione dei problemi di ARP e NDP
- Protocolli di comunicazione di rete
- Ottimizzazione delle prestazioni di rete
- Miglioramento della sicurezza di rete
- Configurazione della rete IPv6
- Pulizia della cache ARP
- Rilevamento di ARP spoofing
- Analisi del traffico di rete
cover: /img/cover/A_symbolic_illustration_depicting_the_seamless.webp
coverAlt: Un'illustrazione simbolica che rappresenta la connessione fluida tra i protocolli ARP e NDP.
coverCaption: 'Sblocca il Potere di ARP e NDP: Costruire una Comunicazione di Rete Affidabile.'
lastmod: 2027-01-01
---

{{< section-alias "clicca-qui-per-tornare-alla-pagina-del-corso-network-plus" >}}

[Clicca Qui per Tornare alla Pagina del Corso Network Plus](/network-plus-start)

## Introduzione

Nelle reti informatiche, l'Address Resolution Protocol (ARP) e il Neighbor Discovery Protocol (NDP) svolgono ruoli fondamentali nella risoluzione degli indirizzi IP in indirizzi MAC e nella gestione della comunicazione di rete. Comprendere questi protocolli è essenziale per gli amministratori di rete e per chi si prepara all'esame di certificazione CompTIA Network+. Questo articolo offre una panoramica completa di ARP e NDP, delle loro funzionalità e delle tecniche comuni di risoluzione dei problemi.

### Come funziona il protocollo di risoluzione degli indirizzi (ARP) {#come-funziona-arp-comprendere-laddress-resolution-protocol}

L'**Address Resolution Protocol (ARP)** svolge un ruolo vitale nella comunicazione di rete locale, permettendo ai dispositivi di determinare l'indirizzo MAC associato a un indirizzo IP specifico. Esploriamo come funziona ARP e la sua importanza nella connettività di rete.

#### Processo di Risoluzione degli Indirizzi

Quando un dispositivo deve inviare dati a un altro dispositivo sulla rete locale, controlla prima la sua **cache ARP** per trovare l'indirizzo MAC corrispondente all'indirizzo IP di destinazione. Se l'indirizzo MAC non è presente nella cache, il dispositivo avvia una **richiesta ARP**.

Il pacchetto di richiesta ARP contiene l'indirizzo IP della destinazione prevista. Questo pacchetto viene trasmesso in broadcast a tutti i dispositivi sulla rete, chiedendo l'indirizzo MAC associato all'indirizzo IP specificato.

Quando il dispositivo con l'indirizzo IP richiesto riceve la richiesta ARP, risponde con un pacchetto di **risposta ARP**. Questo pacchetto di risposta contiene l'indirizzo MAC del dispositivo che risponde. Il dispositivo originale aggiorna quindi la sua cache ARP con il nuovo indirizzo MAC ottenuto.

#### Cache ARP

La cache ARP, nota anche come tabella ARP, è un database locale memorizzato su un dispositivo. Mantiene un registro delle associazioni IP-MAC scoperte tramite richieste e risposte ARP. La cache ARP aiuta a ottimizzare le prestazioni di rete riducendo la necessità di frequenti richieste ARP.

Tuttavia, le voci nella cache ARP hanno una durata limitata e possono essere invalidate se il dispositivo corrispondente cambia il proprio indirizzo MAC o diventa irraggiungibile. I processi regolari di richiesta e aggiornamento ARP garantiscono che la cache rimanga aggiornata.

#### Falsificazione dei messaggi ARP {#arp-spoofing}

**ARP spoofing** è una tecnica dannosa utilizzata dagli attaccanti per manipolare le tabelle ARP e intercettare il traffico di rete. Nell'ARP spoofing, gli attaccanti inviano risposte ARP false con il proprio indirizzo MAC, ingannando i dispositivi affinché associno il loro indirizzo MAC a un indirizzo IP specifico.

Reindirizzando il traffico di rete verso i propri dispositivi, gli attaccanti possono intercettare o modificare la comunicazione. Questo può portare a varie minacce alla sicurezza, inclusi furto di dati e accessi non autorizzati.

Usa l’**ispezione dinamica ARP (DAI)** per verificare le associazioni IPv4-MAC sulle porte soggette al controllo. Una **lista di indirizzi MAC consentiti** ammette indirizzi specifici. La verifica dell’associazione controlla anche l’IPv4 dichiarato.

Per informazioni più dettagliate ed esempi, puoi consultare la [documentazione dell'Address Resolution Protocol (ARP)](https://www.rfc-editor.org/rfc/rfc826) fornita dall'Internet Engineering Task Force (IETF).

Comprendere come funziona ARP è essenziale per amministratori di rete e ingegneri, permettendo loro di risolvere problemi di connettività di rete e implementare adeguate misure di sicurezza.

## Spiegazione di NDP nelle Reti IPv6

Nelle reti IPv6, il Neighbor Discovery Protocol (NDP) viene utilizzato per svolgere funzioni simili a quelle di ARP nelle reti IPv4. NDP fornisce risoluzione degli indirizzi, scoperta dei router, rilevamento di dispositivi non raggiungibili e rilevamento di indirizzi duplicati nelle reti IPv6.

### Come funziona NDP {#come-funziona-arp-comprendere-le-funzioni-di-ndp}

Il Neighbor Discovery Protocol (NDP) è un componente cruciale delle reti IPv6, svolgendo funzioni simili all'Address Resolution Protocol (ARP) nelle reti IPv4. In questo articolo, approfondiremo il funzionamento interno di NDP e le sue funzioni chiave, fornendo spiegazioni chiare ed esempi.

#### Risoluzione degli Indirizzi

La prima funzione di NDP è la risoluzione degli indirizzi, che consiste nel risolvere gli indirizzi IPv6 nei corrispondenti indirizzi di livello collegamento (ad esempio, indirizzi MAC) sulla rete locale. Questo processo è essenziale affinché i dispositivi possano comunicare tra loro all'interno della rete. Proprio come ARP in IPv4, NDP consente ai dispositivi di trovare l'indirizzo MAC associato a un indirizzo IPv6 specifico.

#### Scoperta del Router

NDP facilita la scoperta dei router sulla rete, permettendo ai dispositivi di ottenere gli indirizzi IPv6 e le capacità di instradamento dei router. Scoprendo i router, i dispositivi possono instradare efficacemente il traffico IPv6 e garantire una connettività corretta. I router svolgono un ruolo cruciale nell'inoltro dei pacchetti tra le reti, e NDP aiuta a identificarli e comunicare con essi.

#### Rilevamento di Dispositivi Non Raggiungibili (NUD)

Il rilevamento dei vicini irraggiungibili (NUD) verifica se il prossimo salto IPv6 resta raggiungibile mentre si invia traffico. L’avanzamento di un protocollo superiore o un annuncio del vicino sollecitato conferma la raggiungibilità. In assenza di conferma si inviano richieste unicast al vicino. Dopo i tentativi falliti si dovrebbe eliminare la voce dalla cache. Un nuovo pacchetto può avviare un’altra selezione del prossimo salto, anche tramite un diverso router predefinito idoneo. [RFC 4861, sezione 7.3.3](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Verifica il vicino prima della rotta.** PC-A ha una rotta IPv6 predefinita valida e la voce del gateway è `STALE`. La conferma precedente è scaduta. Invia un pacchetto di test e osserva la risposta del protocollo superiore o le richieste e risposte del vicino. Se il gateway non risponde alle sonde, controlla il collegamento e i router predefiniti autorizzati prima di cambiare rotta.

#### Rilevamento di Indirizzi Duplicati (DAD)

Per prevenire conflitti di indirizzi, NDP utilizza il Rilevamento di Indirizzi Duplicati (DAD). Prima di assegnare un indirizzo IPv6 a un dispositivo, DAD verifica se l'indirizzo è già in uso sulla rete. Il dispositivo invia un messaggio di Neighbor Solicitation per controllare la presenza di indirizzi duplicati. Se viene rilevato un conflitto, il dispositivo dovrà selezionare un indirizzo IPv6 diverso per garantire l'unicità ed evitare interruzioni della rete.

Queste funzioni contribuiscono collettivamente al corretto funzionamento delle reti IPv6, assicurando una comunicazione efficiente e un instradamento appropriato. Comprendere come funziona NDP e la sua importanza nei protocolli di rete è fondamentale per amministratori e ingegneri di rete.

Per informazioni più dettagliate ed esempi, puoi consultare la [Specificazione del Protocollo di Scoperta dei Vicini IPv6](https://www.rfc-editor.org/rfc/rfc4861) fornita dall'Internet Engineering Task Force (IETF).

### Messaggi NDP e SLAAC {#come-funziona-arp-comprendere-i-messaggi-ndp-e-slaac}

Per capire come funziona il Protocollo di Risoluzione Indirizzi (ARP) nelle reti IPv4, è importante esplorare le funzioni del Protocollo di Scoperta dei Vicini (NDP) nelle reti IPv6. NDP utilizza diversi tipi di messaggi per svolgere le sue funzioni, garantendo una comunicazione di rete efficiente. Approfondiamo i dettagli dei messaggi NDP e la loro importanza.

#### Messaggi NDP

NDP utilizza vari tipi di messaggi per svolgere le sue funzioni:

- **Neighbor Solicitation (NS):** Quando un dispositivo deve trovare l'indirizzo del livello collegamento di un vicino, invia un messaggio NS come richiesta. Questo messaggio invita il vicino a fornire il proprio indirizzo di livello collegamento.

- **Neighbor Advertisement (NA):** In risposta a un messaggio NS, un dispositivo invia un messaggio NA, che contiene il proprio indirizzo di livello collegamento. Il messaggio NA aiuta a completare il processo di risoluzione degli indirizzi, permettendo ai dispositivi di comunicare tra loro.

- **Router Solicitation (RS):** Per scoprire i router sulla rete, un dispositivo invia un messaggio RS. Questo messaggio aiuta a identificare la presenza di router e consente ulteriori comunicazioni con essi.

- **Router Advertisement (RA):** I router inviano periodicamente messaggi RA per annunciare la loro presenza e fornire informazioni di configurazione della rete. Questi messaggi sono fondamentali affinché i dispositivi ottengano i dettagli necessari sulla rete, come i prefissi di rete e altri parametri di configurazione.

#### NDP e Autoconfigurazione Senza Stato (SLAAC)

NDP svolge un ruolo vitale nel processo di Autoconfigurazione Senza Stato (SLAAC) nelle reti IPv6. SLAAC permette ai dispositivi di generare i propri indirizzi IPv6 basandosi sulle informazioni del prefisso di rete ottenute dai messaggi di Router Advertisement. Sfruttando i messaggi di Router Advertisement di NDP, i dispositivi possono configurare automaticamente le loro interfacce di rete con indirizzi IPv6 appropriati.

Per informazioni più approfondite sul Protocollo di Scoperta dei Vicini e il suo ruolo nelle reti IPv6, puoi consultare la [Specificazione del Protocollo di Scoperta dei Vicini IPv6](https://www.rfc-editor.org/rfc/rfc4861) fornita dall'Internet Engineering Task Force (IETF).

Comprendere i meccanismi di NDP e la sua relazione con ARP nelle reti IPv4 è essenziale per amministratori e ingegneri di rete, permettendo loro di garantire una comunicazione di rete efficiente e sicura.

## Risoluzione dei Problemi di ARP e NDP

Quando si lavora con **ARP** e **NDP**, gli amministratori di rete possono incontrare vari problemi che possono influire sulla connettività di rete. Ecco alcune tecniche comuni per la risoluzione di questi problemi:

1. **Pulizia della Cache ARP:** Se ci sono voci errate o obsolete nella cache ARP, pulirla può risolvere problemi di connettività. Questo può essere fatto usando il comando `arp` su [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) o il comando `arp -d` su [Linux](https://man7.org/linux/man-pages/man8/arp.8.html).

2. **Verifica delle Voci nella Tabella ARP:** Gli amministratori dovrebbero verificare che le voci degli indirizzi MAC nella tabella ARP corrispondano agli indirizzi IP corretti. Voci non corrispondenti possono essere corrette manualmente usando il comando `arp`.

3. **Rilevamento di ARP Spoofing:** Per rilevare l'ARP spoofing, gli amministratori di rete possono utilizzare strumenti come **Arpwatch** o **Wireshark** per monitorare il traffico ARP e identificare eventuali incongruenze o cambiamenti inattesi nelle associazioni degli indirizzi MAC.

4. **Risoluzione dei Problemi di Configurazione NDP:** Nelle reti IPv6, se i dispositivi non ottengono le corrette informazioni di configurazione di rete dai messaggi di Router Advertisement, gli amministratori dovrebbero controllare le impostazioni NDP del router e assicurarsi che l'intervallo di invio dei messaggi di router advertisement e i parametri di configurazione siano corretti.

5. **Analisi del Traffico di Rete:** Durante la risoluzione dei problemi di ARP e NDP, analizzare il traffico di rete usando strumenti di cattura pacchetti come **Wireshark** può fornire preziose informazioni sulla comunicazione tra dispositivi. Questo può aiutare a identificare anomalie o errori nei messaggi ARP o NDP.

6. **Aggiornamenti del Firmware dei Dispositivi di Rete:** Mantenere aggiornati i dispositivi di rete con il firmware più recente può aiutare a risolvere problemi noti o vulnerabilità relative ad ARP e NDP. Controlla il sito del produttore per aggiornamenti firmware e segui il processo di aggiornamento consigliato.

Ricorda che la risoluzione dei problemi di rete richiede un approccio sistematico, che include la raccolta di informazioni, l'isolamento del problema e l'applicazione di soluzioni appropriate basate sull'analisi del problema.

Per ulteriori informazioni sulla risoluzione dei problemi di ARP e NDP, consulta la documentazione e le risorse fornite dal sistema operativo o dai produttori dell'equipaggiamento di rete.

## Verifica la cache dei vicini e i controlli di rete

Controlla interfaccia, VLAN, prefisso e gateway prima della cache. Annota stato e indirizzo MAC prima di eliminare una voce.

Windows

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Segui questo ordine di verifica prima di svuotare la cache:

1. Controlla l’interfaccia, la VLAN, l’indirizzo IP, il prefisso e il gateway predefinito.
2. Controlla lo stato della voce in cache. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE` indicano fasi diverse della risoluzione dei vicini.
3. Acquisisci il traffico sul collegamento interessato. Cerca richieste ARP senza risposta, risposte inattese o annunci IPv6 provenienti da un router non autorizzato.
4. Confronta l’indirizzo MAC osservato con la tabella di inoltro dello switch e con l’inventario dei dispositivi previsti.
5. Registra la voce obsoleta prima di cancellarla e ripeti il test. Svuotare prima la cache elimina le tracce.

`REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE`

Confronta il MAC con l’inventario e la tabella dello switch. Se la risoluzione fallisce, cerca sul collegamento una richiesta senza risposta.

DAI controlla ARP con le associazioni pertinenti [Guida Cisco all’ispezione dinamica ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf). RA Guard filtra gli annunci di router in base al ruolo delle porte e al supporto dello switch. Verifica i controlli separatamente. [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html) [RFC 826](https://www.rfc-editor.org/rfc/rfc826) definisce la risoluzione degli indirizzi IPv4. Consulta gli aspetti di sicurezza in [Scoperta dei vicini in RFC 4861](https://www.rfc-editor.org/rfc/rfc4861). Il superamento dei due controlli, da solo, non stabilisce l’affidabilità del dispositivo.

## Conclusione: Comprendere ARP e NDP nella Comunicazione di Rete

In conclusione, il **Protocollo di Risoluzione Indirizzi (ARP)** e il **Protocollo di Scoperta dei Vicini (NDP)** svolgono ruoli cruciali nella comunicazione di rete e nella risoluzione degli indirizzi. Comprendendo come funziona ARP, puoi risolvere problemi e ottimizzare la connettività di rete.

ARP è responsabile della risoluzione degli indirizzi IP in indirizzi MAC nelle reti locali. Funziona inviando **pacchetti di richiesta e risposta ARP** per **ottenere l'indirizzo MAC associato** a un indirizzo IP specifico. La **cache ARP**, o **tabella ARP**, memorizza queste associazioni per **ottimizzare le prestazioni di rete**.

Analogamente, **NDP svolge funzioni simili nelle reti IPv6**. Risolve gli indirizzi IPv6 in indirizzi di livello collegamento e facilita la scoperta dei router, il rilevamento di vicini non raggiungibili e il rilevamento di indirizzi duplicati.

Implementando misure di sicurezza come l'ispezione ARP e il filtraggio degli indirizzi MAC, puoi mitigare i rischi associati all'ARP spoofing, una tecnica malevola usata per intercettare il traffico di rete.

Comprendere questi protocolli è essenziale per gli amministratori di rete e per chi si prepara agli esami di certificazione di rete. Applicando le conoscenze acquisite da questo articolo, puoi risolvere efficacemente i problemi comuni di rete e garantire prestazioni e sicurezza ottimali.

Per informazioni più dettagliate ed esempi, puoi consultare la [documentazione del Protocollo di Risoluzione Indirizzi (ARP)](https://www.rfc-editor.org/rfc/rfc826) fornita dall'Internet Engineering Task Force (IETF) e la specifica del [Protocollo di Scoperta del Vicino IPv6](https://www.rfc-editor.org/rfc/rfc4861).

## Riferimenti

- [Protocollo di Risoluzione Indirizzi (ARP)](https://www.rfc-editor.org/rfc/rfc826)
- [Scoperta del Vicino per IP Versione 6 (IPv6)](https://www.rfc-editor.org/rfc/rfc4861)
- [Autoconfigurazione senza stato degli indirizzi IPv6](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [Esame di Certificazione CompTIA Network+](https://www.comptia.org/certifications/network)
- [Obiettivi attuali di CompTIA Network+ N10-009, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Passi successivi {#next-steps}

Prosegui con [Standard e tecnologie wireless](/network-plus/network-plus-course-wireless-standards-technologies/) e torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 08: ARP e NDP

Apri la [topologia condivisa](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva `08-before`.

**Scopo e attività.** Svuota le cache. Cattura richiesta e risposta ARP, richieste e annunci dei router e dei vicini e DAD. Annota gli stati dei vicini. Documenta il prerequisito del DHCP snooping per DAI e i ruoli delle porte e i limiti di RA Guard.

### Evidenze attese

Salva l’output della cache dei vicini e la cattura dei pacchetti prima del guasto e dopo il ripristino. Confronta l’interfaccia e gli indirizzi IP e MAC della voce con la risposta catturata. Se il simulatore omette un evento, registra il comportamento atteso separatamente dalle osservazioni.

### Verifica le prove ARP per indirizzi DHCP e statici {#compare-dai-binding-evidence}

Su una VLAN Catalyst con `DAI`, due dispositivi inviano ARP da porte di accesso soggette al controllo. Gli indirizzi IPv4 e MAC del portatile coincidono con l’associazione registrata dal controllo DHCP. La stampante con IP statico non ha un’associazione DHCP né una `ACL` ARP applicabile. Il registro mostra il portatile che supera la verifica e lo switch che scarta l’ARP della stampante.

Confronta la stampante con l’inventario approvato e con l’associazione statica dell’`ACL` ARP applicata. Dopo una modifica approvata, verifica entrambi i dispositivi e conferma che un indirizzo non corrispondente venga ancora respinto. Registra l’origine dell’associazione e l’esito di ogni verifica. [Guida Cisco all’ispezione dinamica ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Guasto e ripristino

Assegna un indirizzo IPv6 duplicato. Conserva la prova DAD, rimuovi il duplicato, svuota le voci obsolete e verifica il ripristino.

### Verifica un conflitto di indirizzi IPv6 con due registrazioni {#verify-ipv6-address-conflict}

Usa le registrazioni fornite. Inizialmente l’indirizzo dell’host è provvisorio. La cattura mostra poi un annuncio di vicino da un secondo host per lo stesso indirizzo di destinazione. Il primo host segnala un duplicato e lascia l’indirizzo inutilizzabile.

Il registro del ripristino mostra che l’host usa l’indirizzo autorizzato al termine del rilevamento degli indirizzi duplicati (DAD). Un ping da quell’indirizzo a un altro dispositivo nella stessa VLAN riesce. La sola assenza di una risposta nella cattura non conferma il ripristino. Nel resoconto indica l’indirizzo di destinazione coincidente, lo stato dell’indirizzo locale e il risultato della nuova prova nella stessa VLAN. [Procedura DAD nella sezione 5.4 della RFC 4862](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Consegna e criterio di superamento

Consegna **`08-arp-ndp-capture.md`** con scopo, nodi, rischio, rollback, prove iniziali, di guasto e di ripristino e conferma della pulizia.

**Superato:** Distingui risoluzione degli indirizzi, raggiungibilità del vicino, rilevamento dei router e selezione delle rotte.

[Tappa precedente (in inglese)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Tappa successiva](/network-plus/network-plus-course-wireless-standards-technologies/)

### Procedura ripetibile

In **modalità simulazione**, filtra ARP e ICMPv6 sulla connessione PC-A–SW1. Esegui `arp -d` e `ping 10.10.10.1` su PC-A. Registra la richiesta broadcast e la risposta unicast. Controlla `show ipv6 neighbors` su R1. Usa `2001:db8:10::10/64` su PC-A e `2001:db8:10::1/64` su R1. Se il simulatore omette DAD, annota a parte la sequenza attesa: sorgente `::`, multicast del nodo sollecitato, richiesta al vicino e nessun annuncio per un indirizzo libero.

### Riferimenti per l’esame

- [Obiettivi dell’esame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi N10-009 in vigore, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
