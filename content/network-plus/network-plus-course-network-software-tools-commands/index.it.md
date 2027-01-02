---
title: "CompTIA Network+ N10-009: Strumenti di rete, ripristino del gateway e vicini"
date: 2023-07-29
toc: true
draft: false
description: "Verifica il gateway e confronta i registri LLDP dei due estremi di un collegamento con il piano di cablaggio."
genre: ["CompTIA Network+", "N10-009", "Reti informatiche", "Corso di certificazione"]
tags: ["CompTIA Network+", "N10-009", "Strumenti di rete", "Laboratorio di reti", "Risoluzione dei problemi di rete", "Preparazione all'esame"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Un'illustrazione in stile cartone animato che mostra un professionista di rete che utilizza con sicurezza vari strumenti e comandi per risolvere problemi di rete.
coverCaption: Potenzia le Tue Competenze di Risoluzione dei Problemi di Rete!
lastmod: 2027-01-02
archive-genres: ["Analisi WiFi", "Cattura Pacchetti", "Certificazione CompTIA Network+", "Configurazione della Rete", "Strumenti di Rete", "Test della Banda", "Utility da Riga di Comando"]
archive-tags: ["Analizzatore di Protocollo", "Analizzatore NetFlow", "Analizzatore WiFi", "arp", "Certificazione Network Plus", "Documentazione e Formazione", "Emulatore di Terminale", "hostname", "ipconfig", "iperf", "netstat", "nslookup", "ping", "route", "Scanner IP", "Server TFTP", "show config", "show interface", "show route", "Strumenti da Riga di Comando", "Strumenti Software di Rete", "Tabelle di Routing", "Tester di Velocità della Banda", "traceroute"]
---

{{< section-alias "clicca-qui-per-tornare-alla-pagina-del-corso-network-plus" >}}

[Clicca Qui per Tornare alla Pagina del Corso Network Plus](/network-plus-start)

Nel campo delle reti, disporre degli **strumenti software di rete** e degli **strumenti da riga di comando** giusti può fare una differenza significativa nella risoluzione dei problemi e nella gestione efficace delle reti. Che tu stia preparando l'esame di certificazione CompTIA Network+ o semplicemente desideri migliorare le tue competenze di rete, comprendere questi strumenti e comandi è essenziale. In questo articolo esploreremo i principali strumenti software di rete e strumenti da riga di comando che ogni professionista di rete dovrebbe conoscere.

## Introduzione

I professionisti delle reti si affidano a una varietà di strumenti software e utility da riga di comando per diagnosticare problemi di rete, analizzare il traffico di rete e configurare dispositivi di rete. Questi strumenti aiutano a monitorare le prestazioni della rete, identificare colli di bottiglia e garantire operazioni di rete fluide. Esaminiamo alcuni degli strumenti software di rete e strumenti da riga di comando più essenziali e ampiamente utilizzati nel settore.

______

## Strumenti Software di Rete

| Strumento/Comando | Descrizione |
|--------------|-------------|
| **Analizzatore WiFi** | Un analizzatore WiFi è uno strumento utilizzato per esaminare e ottimizzare le reti wireless. Fornisce informazioni dettagliate sui punti di accesso vicini, la potenza del segnale, le interferenze di canale e altre metriche rilevanti. Utilizzando un analizzatore WiFi, gli amministratori di rete possono identificare i canali migliori per le loro reti wireless, rilevare fonti di interferenza e ottimizzare le prestazioni WiFi. |
| **Analizzatore di Protocollo / Cattura Pacchetti** | Un analizzatore di protocollo (noto anche come strumento di cattura pacchetti) viene utilizzato per catturare e analizzare il traffico di rete a livello di pacchetto. Permette ai professionisti di rete di ispezionare singoli pacchetti di rete, analizzare protocolli, risolvere problemi di rete e effettuare valutazioni di sicurezza della rete. Analizzatori di protocollo popolari includono Wireshark e tcpdump, che offrono funzionalità estese per la cattura e l'analisi dei pacchetti di rete. |
| **Tester di Velocità della Banda** | Un tester di velocità della banda misura la velocità e la qualità di una connessione internet. Aiuta a valutare le prestazioni della rete e a identificare potenziali limitazioni di banda. Strumenti come Ookla Speedtest e Fast.com sono comunemente usati per misurare velocità di upload e download, latenza e altre metriche di prestazioni di rete. |
| **Scanner di Porte** | Uno scanner di porte è uno strumento di rete utilizzato per scoprire porte aperte su un sistema target. Permette agli amministratori di rete di valutare la sicurezza della loro rete identificando porte aperte che potrebbero essere vulnerabili ad attacchi. Nmap è uno strumento di scansione porte popolare e potente che può scansionare porte aperte, rilevare servizi in esecuzione su quelle porte e fornire informazioni su potenziali vulnerabilità. |
| **Server Trivial File Transfer Protocol (TFTP)** | Un server Trivial File Transfer Protocol (TFTP) consente un facile trasferimento di file tra dispositivi di rete. È comunemente usato per trasferire file di configurazione, aggiornamenti firmware e altri file correlati alla rete. Tftpd32 e SolarWinds TFTP Server sono software server TFTP ampiamente utilizzati. |
| **Analizzatori NetFlow** | Gli analizzatori NetFlow raccolgono e analizzano i dati di flusso dai dispositivi di rete per fornire informazioni sui modelli di traffico di rete, l'uso della banda e le prestazioni delle applicazioni. Aiutano nel monitoraggio della rete, nella pianificazione della capacità e nella risoluzione dei problemi. Strumenti come SolarWinds NetFlow Traffic Analyzer e PRTG Network Monitor offrono capacità complete di analisi NetFlow. |
| **Emulatore di Terminale** | Un emulatore di terminale permette ai professionisti di rete di accedere e gestire dispositivi remoti utilizzando interfacce da riga di comando (CLI). Fornisce un'interfaccia testuale per configurare e risolvere problemi dei dispositivi di rete. Emulatori di terminale popolari includono PuTTY (per Windows) e Terminal (integrato in macOS e Linux). |
| **Scanner IP** | Uno scanner IP viene utilizzato per scoprire host e dispositivi attivi su una rete. Scansiona un intervallo di indirizzi IP per identificare dispositivi attualmente online. Advanced IP Scanner e Angry IP Scanner sono strumenti di scansione IP popolari che forniscono informazioni sui dispositivi rilevati, come indirizzo IP, indirizzo MAC e porte aperte. |

### Scegli il trasferimento per la preparazione dei dispositivi (obiettivo 1.4)

Un access point datato legge via TFTP un’immagine di avvio pubblica. Nella cattura autorizzata, la prima richiesta va alla porta UDP 69 e il server risponde da una porta scelta per il trasferimento. TFTP non offre autenticazione degli utenti né cifratura. Limita l’eccezione alla sola lettura dalla rete di provisioning. Per configurazioni con credenziali usa un servizio autenticato e cifrato. Prima di approvare, verifica l’immagine attesa e il rifiuto di accessi da altre reti. [Specifica TFTP, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Strumenti da Riga di Comando

| Strumento/Comando | Descrizione |
|--------------|-------------|
| **Ping** | Il comando ping è uno strumento fondamentale per la risoluzione dei problemi di rete utilizzato per testare la connettività tra dispositivi. Invia un messaggio ICMP Echo Request a un indirizzo IP di destinazione e attende una risposta ICMP Echo Reply. Analizzando il tempo di risposta del ping e il tasso di successo, gli amministratori di rete possono determinare se un dispositivo è raggiungibile e valutare la latenza di rete. |
| **ipconfig / ifconfig / ip** | Il comando ipconfig su Windows, il comando ifconfig su Linux e macOS, e il comando ip sulle distribuzioni Linux moderne sono usati per visualizzare e configurare le interfacce di rete su un dispositivo. Forniscono informazioni su indirizzi IP, maschere di sottorete, gateway predefiniti e altri parametri delle interfacce di rete. |
| **nslookup / dig** | Il comando nslookup su Windows e il comando dig su Linux e macOS sono utilizzati per interrogare i server DNS (Domain Name System) e recuperare informazioni su nomi di dominio, indirizzi IP e altri record DNS. Questi comandi aiutano nella risoluzione dei problemi DNS e nella verifica delle configurazioni DNS. |
| **traceroute / tracert** | Il comando traceroute su Linux e macOS, e il comando tracert su Windows, sono usati per tracciare il percorso che i pacchetti seguono da un dispositivo sorgente a un dispositivo di destinazione. Mostrano i router intermedi e i loro tempi di risposta, aiutando gli amministratori di rete a identificare latenza e problemi di instradamento. |
| **arp** | Il comando arp visualizza e modifica la cache del protocollo Address Resolution Protocol (ARP), che mappa gli indirizzi IP agli indirizzi MAC in una rete locale. Aiuta nella risoluzione dei problemi di connettività di rete e nella risoluzione di conflitti di indirizzi MAC. |
| **netstat** | Il comando netstat fornisce informazioni sulle connessioni di rete, le porte in ascolto e le statistiche di rete su un dispositivo. Aiuta a monitorare l'attività di rete, identificare porte aperte e risolvere problemi di rete. |
| **hostname** | Il comando hostname visualizza il nome host di un dispositivo. È utile per identificare i dispositivi in una rete e può essere utilizzato in varie attività di amministrazione di rete. |
| **route** | Il comando route è usato per visualizzare e modificare la tabella di routing su un dispositivo. Mostra la tabella di routing IP, che contiene informazioni sulle destinazioni di rete e sui router next-hop associati. Questo comando è cruciale per risolvere problemi di instradamento e configurare rotte statiche. |
| **telnet** | Il comando telnet consente ai professionisti di rete di stabilire una sessione da riga di comando con un dispositivo remoto. È comunemente usato per la gestione remota, la configurazione e la risoluzione dei problemi di dispositivi di rete. |
| **tcpdump** | Il comando tcpdump è uno strumento potente per la cattura di pacchetti disponibile su Linux e macOS. Cattura i pacchetti di rete e consente un'analisi dettagliata del traffico di rete. Tcpdump offre ampie opzioni di filtraggio per concentrarsi su protocolli specifici o condizioni di rete particolari. |
| **nmap** | Nmap è uno strumento versatile di scansione di rete usato per la scoperta degli host, l'enumerazione dei servizi e il rilevamento delle vulnerabilità. Può scansionare reti di grandi dimensioni e fornisce informazioni dettagliate sugli host scoperti, le porte aperte e i servizi in esecuzione. |


______

## Comandi di Base della Piattaforma di Rete

Oltre agli strumenti da riga di comando menzionati in precedenza, gli amministratori di rete spesso utilizzano comandi specifici della piattaforma per gestire e risolvere problemi dei dispositivi di rete. Ecco alcuni comandi di base comunemente usati per le piattaforme di rete:

| Strumento/Comando | Descrizione |
|--------------|-------------|
| **`show interface`** | Il comando `show interface` visualizza informazioni dettagliate sulle interfacce di rete di un dispositivo. Fornisce statistiche, parametri di configurazione e stato operativo di ogni interfaccia. Questo comando è utile per diagnosticare problemi legati alle interfacce e monitorare le prestazioni delle stesse. |
| **`show config`** | Il comando `show config` è usato per visualizzare la configurazione di un dispositivo di rete. Mostra la configurazione attiva, inclusi i parametri delle interfacce, i protocolli di routing, le liste di controllo accessi (ACL) e altre configurazioni specifiche del dispositivo. Gli amministratori di rete usano spesso questo comando per verificare le configurazioni e risolvere problemi correlati. |
| **`show route`** | Il comando `show route` mostra la tabella di routing di un dispositivo di rete. Visualizza le rotte apprese dal dispositivo e i router next-hop associati. Gli amministratori di rete si affidano a questo comando per verificare le informazioni di routing, risolvere problemi di instradamento e garantire un corretto inoltro dei pacchetti. |

**Configurazione (5.5).** Nella tabella, `show config` dipende dalla piattaforma. Su Cisco IOS, `show running-config` mostra la configurazione attiva e `show startup-config` quella salvata per l’avvio. Una differenza spiega perché una modifica rischia di sparire al riavvio.

**Switch (5.5).** L’esame cita `show mac-address-table`. Molti switch Cisco usano `show mac address-table`. Confronta l’indirizzo MAC appreso, la VLAN e la porta con l’appartenenza della porta di accesso mostrata da `show vlan`. Se la postazione deve stare nella VLAN 30 ma entrambe le viste collocano la porta nella VLAN 20, verifica l’assegnazione prima di cambiare le impostazioni IP della postazione.

______

## Considerazioni nell'uso di Strumenti e Comandi Software di Rete

Sebbene gli strumenti software di rete e le utility da riga di comando siano risorse preziose per i professionisti di rete, è importante tenere a mente alcune considerazioni:

### Revisione della Configurazione del Dispositivo

Prima di utilizzare strumenti software di rete e comandi, assicurati di avere le autorizzazioni e i diritti di accesso necessari ai dispositivi che gestisci. È fondamentale rivedere le configurazioni dei dispositivi e comprendere l'impatto potenziale di eventuali modifiche o comandi eseguiti.

### Tabelle di Routing

Quando si analizza il traffico di rete o si risolvono problemi di instradamento, è essenziale comprendere la tabella di routing dei dispositivi di rete. La tabella di routing determina come i pacchetti vengono inoltrati in una rete, e avere informazioni di routing accurate e aggiornate è cruciale per una gestione efficace della rete.

### Documentazione e Formazione

Gli strumenti software di rete e le utility da riga di comando spesso dispongono di ampia documentazione e risorse di formazione disponibili. Approfitta di queste risorse per familiarizzare con le funzionalità e le capacità degli strumenti che usi. I candidati all'esame CompTIA Network+ possono fare riferimento agli obiettivi ufficiali dell'esame CompTIA Network+ e ai materiali di studio per una copertura approfondita degli strumenti e comandi di rete.

## Sequenza ripetibile per diagnosticare un servizio

1. Controlla lo stato dell’interfaccia e l’indirizzo assegnato. (`ipconfig /all`, `ip addr`)
2. Verifica il gateway locale. (`ping <gateway-address>`)
3. Verifica una destinazione IP autorizzata senza ricorrere al DNS. (`ping <approved-test-address>`)
4. Interroga un resolver noto e confronta la risposta DNS prevista. (`nslookup example.com`, `dig example.com`)
5. Controlla la tabella di routing e segui il percorso. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Identifica i processi in ascolto sulle porte locali. (`netstat -ano`, `ss -tulpn`)
7. Definisci la domanda e l’ambito prima di catturare pacchetti. (Wireshark, `tcpdump`)

## Scegliere lo strumento in base alla domanda

| Domanda | Primo strumento | Verifica successiva |
|---|---|---|
| **Le impostazioni locali dell’host sono valide?** | `ipconfig`, `ip`, `ifconfig` | Confronta indirizzo, prefisso, gateway e DNS con il piano di rete. |
| **Esiste una rotta verso la destinazione?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Verifica il prefisso corrispondente e il salto successivo. Traccia il percorso per osservare quali salti rispondono. |
| **Il DNS risponde?** | `nslookup`, `dig` | Interroga un risolutore noto e confronta la risposta con quella del server autorevole. |
| **Quale servizio resta in ascolto in locale?** | `netstat`, `ss` | Associa la porta al processo e conferma chi è responsabile del servizio. |
| **Che cosa è transitato dall’interfaccia?** | Wireshark, `tcpdump` | Salva una breve cattura in formato pcapng e annota il filtro. |
| **Quali host espongono il servizio?** | Nmap | Limita la verifica ai sistemi autorizzati. |

Il terzo salto tace. Il quarto e la destinazione rispondono. I pacchetti della traccia sono proseguiti. Alcuni router limitano le risposte ICMP. Verifica il servizio prima di dichiarare un guasto. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Manuale ufficiale di Nmap](https://nmap.org/book/man.html). Registra l’ora del rilevamento, l’interfaccia, l’indirizzo sorgente, la destinazione, il comando e il risultato.

______

## Conclusione

Gli strumenti software di rete e le utility da riga di comando svolgono un ruolo vitale nella risoluzione dei problemi di rete, nell'analisi e nella configurazione. Esplorando e comprendendo questi strumenti, i professionisti di rete possono gestire e mantenere le reti in modo efficiente, garantendo prestazioni e affidabilità ottimali. Che tu stia preparando l'esame di certificazione CompTIA Network+ o desideri migliorare le tue competenze di networking, padroneggiare questi strumenti ti darà potere nel tuo percorso di rete.

## Riferimenti

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [SolarWinds TFTP Server](https://www.solarwinds.com/free-tools/free-tftp-server)
- [Obiettivi dell'esame CompTIA Network+](https://www.comptia.org/certifications/network)
- [Riferimento dei comandi di Windows: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Riferimento dei comandi di Windows: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Manuale ufficiale di Nmap](https://nmap.org/book/man.html)
- [Obiettivi attuali di CompTIA Network+ N10-009, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Confrontare i protocolli di rilevamento dei vicini (obiettivo 5.5)

LLDP è il protocollo IEEE di rilevamento a livello di collegamento, indipendente dal produttore. CDP è il protocollo di rilevamento proprietario di Cisco. Quando sono attivi, entrambi comunicano ai vicini identità, porta e capacità del dispositivo. Scegli un protocollo supportato alle due estremità, verifica la corrispondenza delle porte e applica le regole aziendali prima di abilitare il rilevamento sui segmenti non fidati.

### Verifica il collegamento tra switch alle due estremità {#verify-uplink-neighbor}

Il piano di cablaggio approvato indica un collegamento tra gli switch A e B. Un registro LLDP recente sull’uplink indica lo switch C. A sua volta, C indica lo switch A sulla porta corrispondente. Confronta le interfacce locali e gli identificativi delle porte remote annunciati con il piano. Una voce vecchia o una sola etichetta di porta offre un riscontro più debole.

Registra la discrepanza nella topologia e chiedi al responsabile della rete di seguire il cavo previsto prima di fare modifiche. Dopo la correzione, verifica che i due switch indichino il vicino e la porta previsti. [Riferimento Cisco per il monitoraggio di LLDP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Interpretare i dati di alimentazione e risoluzione degli indirizzi (obiettivo 5.5)

**Alimentazione.** Sugli switch PoE compatibili la famiglia `show power` fornisce dati sull’alimentazione. Su Cisco Catalyst, `show power inline` indica potenza totale disponibile, consumo e stato delle porte. Su 120 W, lo switch ne ha già assegnati 110 W. Un nuovo punto di accesso chiede 15 W, cioè 5 W oltre i 10 W residui. Verifica il limite della porta e il motivo del rifiuto prima di sospettare del cavo.

**Vicini.** Su un router compatibile usa `show arp` per confrontare ogni indirizzo IPv4 con quello hardware e l’interfaccia locale. Dopo aver raggiunto SRV1 tramite R1, PC-A dovrebbe conoscere il MAC del gateway locale. R1 risolve l’indirizzo del server sulla VLAN dei server direttamente connessa. Una voce assente prima del traffico dice poco. Ripeti il controllo dopo un tentativo di connessione autorizzato.

Se il simulatore non supporta PoE, esercitati con queste cifre. Distingui il calcolo dai dati osservati sul dispositivo.

### Scegliere le prove per un guasto unidirezionale (obiettivo 5.5)

Il grafico mostra richieste senza risposte. Il responsabile del servizio conferma transazioni riuscite. Controlla il punto di osservazione prima di concludere che vi sia perdita di pacchetti.

| Domanda | Prova utile |
|---|---|
| Il monitor ha registrato le due direzioni? | Confronta le porte sorgente e le direzioni di duplicazione dello switch con il percorso documentato. Una destinazione sovraccarica perde copie anche quando l’inoltro in produzione riesce. |
| Esiste una copia dedicata del traffico sul collegamento? | Un punto di accesso di prova (TAP) copia il traffico per l’analisi. Alcuni separano le direzioni su uscite distinte. Controlla i due ingressi nel registro di monitoraggio autorizzato. |
| Il cavo raggiunge la presa prevista? | Un generatore di toni e una sonda identificano la tratta. Un tester verifica la mappatura dei fili. Nessuno dei due rileva interferenze radio. |
| Il canale radio è occupato? | Un analizzatore Wi-Fi mostra reti vicine, canali e livelli di segnale. Confrontali con i contatori del tempo di occupazione radio del punto di accesso. Un test di velocità misura il flusso effettivo sul percorso scelto. |

**Decisione.** Nell’esempio il monitor ha registrato solo la direzione delle richieste. Documenta la lacuna nel monitoraggio, poi confronta un campione bidirezionale autorizzato con la stessa transazione nel registro applicativo. Conserva solo i dati autorizzati.

## Passi successivi {#next-steps}

Prosegui con [Risoluzione dei problemi di rete comuni (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) e torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 26: strumenti di rete

Apri la [topologia condivisa](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva `26-before`.

**Scopo e attività.** Crea una cartella per le prove con orari UTC. Registra indirizzi, cache dei vicini, rotte, DNS, socket e prove del percorso. Aggiungi un flusso autorizzato e il dato fornito per SRV1. Indica piattaforma, comando, risultato previsto, osservazione e interpretazione.

### Evidenze attese {#expected-evidence}

Salva gli output dei comandi, i dati dei pacchetti, i contatori o i diagrammi che attestano ogni risultato. Confronta le osservazioni con la topologia e il piano di indirizzamento. Spiega ogni discrepanza prima di modificare lo stato del laboratorio.

### Guasto e ripristino

Imposta un gateway predefinito errato su PC-A. Verifica separatamente collegamento locale, percorso, DNS e servizio. Ripristina il gateway, controlla il servizio e interrompi la cattura.

### Consegna e criterio di superamento

Consegna **`26-tool-transcript.txt`** con scopo, nodi, rischio, rollback, prove iniziali, di guasto e di ripristino e conferma della pulizia.

**Superato:** Dimostra la diagnosi con i controlli previsti per il laboratorio. Indica i comandi eseguiti e identifica i risultati registrati a sostegno della diagnosi. Ripeti il test del servizio dopo il ripristino e annota il risultato.

[Tappa precedente (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Tappa successiva](/network-plus/network-troubleshooting-methodology/)

### Procedura ripetibile

Esegui `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` e `nslookup app.lab.example` nella console di PC-A in Packet Tracer. Usa i comandi `show` della topologia su router e switch. Registra i pacchetti in **modalità simulazione**. Il dato fornito `10.10.30.10 tcp/80 open http` identifica il servizio osservato. Per dimostrare la presenza di una vulnerabilità servono prove distinte.

### Riferimenti per l’esame

- [Obiettivi dell’esame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi N10-009 in vigore, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
