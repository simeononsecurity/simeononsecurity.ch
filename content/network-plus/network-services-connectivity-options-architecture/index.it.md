---
title: "CompTIA Network+ N10-009: DHCP, diagnosi DNS e ora sicura"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnostica lease DHCP falliti e risposte DNS negative in cache. Verifica DNSSEC e sorgenti orarie con NTS."
genre: ["CompTIA Network+", "N10-009", "Reti informatiche", "Corso di certificazione"]
tags: ["CompTIA Network+", "N10-009", "Servizi di rete", "Laboratorio di reti", "Risoluzione dei problemi di rete", "Preparazione all'esame"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Un'illustrazione a fumetti che mostra i vari componenti di rete e le opzioni di connettività cloud"
coverCaption: "Sbloccare la potenza dei servizi di rete e della connettività cloud"
archive-genres: ["Collegamento in rete", "DHCP", "NTP", "Scambio di dati", "Servizi di rete"]
archive-tags: ["architettura a tre livelli", "architettura della colonna vertebrale e delle foglie", "architettura di rete a tre livelli", "architettura di rete aziendale", "architettura di rete spine e foglie", "architettura", "capire il DNS", "centro dati on-premises", "colocazione", "concetti di cloud", "connettività cloud per le filiali", "esplorare il DHCP", "Fibre Channel su Ethernet", "filiale", "flussi di traffico", "iSCSI", "NTP", "opzioni di connettività cloud", "Opzioni di connettività", "rete aziendale", "rete definita dal software", "rete di data center", "reti di archiviazione", "sincronizzazione dell'ora di rete", "tipi di reti di storage area", "vantaggi della rete definita dal software"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Torna al corso Network+](/network-plus-start)

## Introduzione

Nel mondo delle reti, vari servizi, opzioni di connettività e strutture architettoniche svolgono un ruolo cruciale nello stabilire una comunicazione efficiente e affidabile. Questo articolo esplorerà tre servizi di rete essenziali, ovvero Dynamic Host Configuration Protocol (DHCP), Domain Name System (DNS) e Network Time Protocol (NTP). Approfondiremo le loro funzionalità, discuteremo l'architettura di base delle reti aziendali e dei data center e forniremo una panoramica dei concetti di cloud e delle opzioni di connettività.

## DHCP: semplificare la configurazione di rete

{{< youtube id="e6-TaH5bkjo" >}}

Il **Dynamic Host Configuration Protocol (DHCP)** è un servizio di rete che automatizza l'assegnazione degli indirizzi IP e dei parametri di configurazione di rete ai dispositivi collegati a una rete. Assegnando dinamicamente gli indirizzi IP, il DHCP semplifica il processo di configurazione della rete, soprattutto in ambienti di grandi dimensioni.

### Ambito di applicazione e intervalli di esclusione

Un ambito DHCP definisce un intervallo di indirizzi IP che possono essere assegnati ai dispositivi. All'interno di un ambito, è possibile definire intervalli di esclusione per riservare indirizzi IP specifici per l'assegnazione statica o impedire che vengano assegnati ai dispositivi in modo dinamico.

### Prenotazione e assegnazione dinamica

Una prenotazione DHCP associa un indirizzo all’identificativo del client. Una stampante con prenotazione continua a richiedere un lease. Un’esclusione riserva spazio fuori dall’intervallo dinamico per un dispositivo configurato manualmente. Verifica il lease effettivo.

L'assegnazione dinamica, invece, prevede l'assegnazione degli indirizzi IP disponibili nell'ambito del DHCP ai dispositivi che richiedono la connettività di rete. L'assegnazione dinamica è utile per i dispositivi che non richiedono un indirizzo IP fisso.

### Tempo di locazione e opzioni di ambito

Quando un dispositivo ottiene un indirizzo IP da un server DHCP, lo fa per un periodo specifico chiamato tempo di locazione. I tempi di locazione possono essere personalizzati per soddisfare i requisiti dell'ambiente di rete. Inoltre, le opzioni di ambito DHCP possono essere configurate per fornire ai dispositivi parametri aggiuntivi, come gli indirizzi dei server DNS e i gateway predefiniti.

### Inoltro delle richieste DHCP tra sottoreti {#relay-dhcp-e-ip-helperinoltro-udp}

Un relay DHCP inoltra i messaggi tra client e server in sottoreti diverse. In una rete IPv4 semplice il server usa l’indirizzo `giaddr` del relay per individuare la sottorete del client e scegliere il pool. Confronta questo campo con l’ambito selezionato per distinguere un errore del relay da un problema di indirizzi disponibili. [RFC 2131, sezione 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS: Tradurre i nomi in indirizzi IP

{{< youtube id="mpQZVYPuDGU" >}}

Il **Domain Name System (DNS)** è un servizio di rete fondamentale che traduce i nomi di dominio leggibili dall'uomo nei corrispondenti indirizzi IP, consentendo ai dispositivi di localizzarsi e comunicare tra loro in Internet e in altre reti.

### Tipi di record DNS e gerarchia dei domini {#tipi-di-record-e-gerarchia-globale}

Il DNS utilizza vari tipi di record per gestire diversi tipi di informazioni. Questi includono:

- **Indirizzo (A)**: Mappatura di un nome di dominio a un indirizzo IPv4.
- **AAAA**: Mappa un nome di dominio a un indirizzo IPv6.
- **Nome canonico (CNAME)**: Fornisce un alias o un nome alternativo per un nome di dominio esistente.
- **Scambio di posta (MX)**: Specifica il server di posta responsabile dell'accettazione dei messaggi e-mail per un dominio.
- **Start of authority (SOA)**: Contiene informazioni amministrative su una zona DNS.
- **Pointer (PTR)**: Esegue il reverse DNS lookup, mappando un indirizzo IP a un nome di dominio.
- **Testo (TXT)**: Memorizza dati testuali arbitrari associati a un dominio.
- **Servizio (SRV)**: Definisce la posizione di servizi specifici all'interno di un dominio.
- **Name server (NS)**: Indica i server DNS autorevoli per un dominio.

I server radice sono autoritativi per la zona radice e rimandano i resolver ai server dei domini di primo livello come .com e .org. Questi indirizzano a loro volta il resolver verso i domini delegati.

### DNS interno ed esterno e trasferimenti di zone

Il DNS può essere suddiviso in DNS interno ed esterno. Il DNS interno gestisce la risoluzione dei nomi all'interno della rete privata di un'organizzazione, mentre il DNS esterno gestisce la risoluzione dei domini accessibili al pubblico.

I trasferimenti di zona sono meccanismi utilizzati per replicare i dati delle zone DNS tra server dei nomi autorevoli. Questi trasferimenti garantiscono informazioni coerenti e aggiornate su più server DNS.

### Durata di conservazione delle risposte DNS (TTL) {#caching-dns-e-tempo-di-vita-ttl}

La cache DNS conserva le risposte per ridurre le richieste ripetute. Il TTL ne limita il riuso nel funzionamento ordinario. Dopo una modifica, confronta le risposte autoritative con quelle del resolver ricorsivo.

### Risoluzione DNS inversa e ricerca ricorsiva {#reverse-dns-e-ricerca-ricorsiva}

Il DNS inverso, noto anche come reverse lookup, è il processo di risoluzione di un indirizzo IP al nome di dominio corrispondente. La ricerca ricorsiva si riferisce al processo di interrogazione DNS in cui un resolver DNS attraversa la gerarchia DNS per ottenere l'indirizzo IP associato a un determinato nome di dominio.

## NTP: sincronizzazione dell'ora di rete

Il **Network Time Protocol (NTP)** è un protocollo di rete che garantisce una sincronizzazione precisa dell'ora tra i dispositivi e le reti. La precisione dell'ora è fondamentale per numerose funzioni di rete, tra cui l'autenticazione, la registrazione e il coordinamento tra i sistemi.

### Livelli della gerarchia NTP e fonti orarie {#stratum-e-fonti-di-tempo}

Lo strato NTP indica la posizione nella gerarchia di sincronizzazione. Un server primario di strato 1 si collega a un orologio di riferimento, per esempio un ricevitore GNSS. Un server sincronizzato tramite NTP annuncia lo strato successivo a quello della sorgente. Controlla anche scostamento, ritardo e stato della sorgente. Lo strato non misura l’errore attuale dell’orologio. [Specifica NTPv4](https://www.rfc-editor.org/rfc/rfc5905)

### Clienti e server

In un'infrastruttura NTP, i client interrogano i server NTP per ottenere informazioni precise sull'ora. I server NTP mantengono riferimenti temporali accurati e forniscono servizi di sincronizzazione ai client.

### Verifica una fonte oraria autenticata {#verify-authenticated-time-source}

Usa i registri forniti. La politica del sito richiede un campione orario autenticato con Network Time Security (NTS) e uno scarto assoluto dell’orologio di 10 ms al massimo. La fonte A indica uno scarto di 2 ms. Lo scambio di chiavi NTS è riuscito, ma l’autenticazione NTS dell’ultimo campione non risulta verificata. La fonte B indica uno scarto di 8 ms e un campione orario autenticato valido.

Scegli la fonte B. Entrambi gli scarti rientrano nel limite, ma solo B soddisfa entrambi i requisiti. Lo scambio di chiavi prepara il client a usare NTS. Il client deve anche verificare l’autenticazione del campione NTP che usa.

Nel registro della nuova prova, annota la fonte scelta, lo scarto osservato e l’esito dell’autenticazione dello stesso campione. Se manca un dato, lascia la fonte oraria come non verificata. [Specifica di Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Dopo un’interruzione del collegamento, l’ultimo campione autenticato di B risulta precedente al guasto. Il campione più recente mostra uno scarto di 4 ms, ma manca un esito di autenticazione verificato. Lascia B in attesa di verifica finché un nuovo campione autenticato rispetta il limite di 10 ms. Registra l’ora, lo scarto e l’esito di autenticazione per lo stesso campione.

## Architettura di rete aziendale e dei data center

{{< youtube id="23H0nA-_4YE" >}}

Per garantire operazioni di rete efficienti e scalabili, le organizzazioni spesso implementano framework architetturali specifici. Due architetture di rete comunemente utilizzate sono l'architettura a tre livelli e l'architettura spine e foglie.

### Architettura a tre livelli

L'architettura a tre livelli comprende i seguenti strati:

1. **Core**: Il livello centrale fornisce connettività ad alta velocità tra le diverse parti della rete e funge da spina dorsale per la trasmissione dei dati.
2. **Livello di distribuzione/aggregazione**: Il livello di distribuzione aggrega le connessioni dagli switch del livello di accesso e fornisce funzioni di applicazione dei criteri, filtraggio e sicurezza.
3. **Livello di accesso/Edge**: Il livello di accesso collega i dispositivi degli utenti finali, come computer e telefoni IP, alla rete.

Questa architettura offre scalabilità, tolleranza agli errori e segmentazione logica dei servizi di rete.

### Reti definite dal software

Il Software-Defined Networking (SDN) è un approccio architettonico che separa il piano di controllo, responsabile del processo decisionale della rete, dal piano dati, responsabile dell'inoltro dei dati. SDN è composto dai seguenti livelli:

1. **Livello applicazione**: Questo livello comprende le applicazioni e i servizi di rete che interagiscono con il controller SDN.
2. **Livello di controllo**: Il livello di controllo è costituito dal controller SDN, che gestisce le politiche e la configurazione della rete.
3. **Livello infrastruttura**: Il livello di infrastruttura comprende gli switch e i router di rete che inoltrano i pacchetti di dati in base alle istruzioni del controller SDN.
4. **Piano di gestione**: Il piano di gestione gestisce le attività di gestione della rete, come il monitoraggio, il provisioning e la sicurezza.

L'SDN offre flessibilità, gestione centralizzata e programmabilità, consentendo alle organizzazioni di adattare l'infrastruttura di rete alle mutevoli esigenze.

### Architettura con commutatori di dorsale e di accesso {#architettura-spine-e-foglie}

L'architettura spine and leaf è una soluzione scalabile e ad alta larghezza di banda per le reti dei data center. È costituita dai seguenti componenti:

- **Controllo definito dal software**: La topologia spine-leaf descrive i collegamenti tra switch. Un controller SDN facoltativo centralizza le regole.
- **Commutazione Top-of-Rack**: Ogni rack del data center è collegato a uno switch top-of-rack, che fornisce connettività ai server e ad altri dispositivi.
- **Backbone**: Il livello spine è costituito da switch ad alta velocità che interconnettono tutti gli switch leaf.
- **Flussi di traffico**: Nell'architettura spine e leaf, i flussi di traffico avvengono sia in direzione nord-sud (tra il datacenter e le reti esterne) sia in direzione est-ovest (tra i server all'interno del datacenter).

Questa architettura offre prestazioni, scalabilità e tolleranza ai guasti migliori per gli ambienti dei data center.

## Concetti di cloud e opzioni di connettività

Il cloud computing ha rivoluzionato il modo in cui le organizzazioni archiviano, elaborano e accedono ai dati e alle applicazioni. La comprensione dei concetti di cloud e delle opzioni di connettività è fondamentale per sfruttare i vantaggi dei servizi cloud.

### Sede distaccata, centro dati interno e apparati ospitati presso terzi {#branch-office-vs-datacenter-on-premises-vs-colocation}

{{< youtube id="-V2NJCS6qSE" >}}

Quando si prende in considerazione la connettività cloud, le organizzazioni devono scegliere tra diverse opzioni di distribuzione, come ad esempio:

- **Filiale**: Una filiale può usare un servizio del gestore o un tunnel VPN su una connessione disponibile. Scegli separatamente trasporto e cifratura.
- **Data center locale**: Una connessione diretta offre un percorso privato. Verifica la cifratura. AWS Direct Connect non cifra il traffico in transito per impostazione predefinita. [Cifratura di AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Colocazione**: Le organizzazioni che hanno collocato la propria infrastruttura in datacenter di terzi possono sfruttare le opzioni di connettività del datacenter, come le connessioni incrociate dirette ai fornitori di servizi cloud.

Ciascuna opzione di implementazione comporta considerazioni specifiche in merito alla progettazione della rete, alla sicurezza e alle prestazioni.

### Reti di area di archiviazione

{{< youtube id="prkPpAPm4lA" >}}

Le Storage Area Network (SAN) forniscono connettività di storage ad alte prestazioni su reti dedicate. Le SAN supportano vari tipi di connessione, tra cui:

- **Fibre Channel over Ethernet (FCoE)**: FCoE consente il trasporto del traffico di storage Fibre Channel su reti Ethernet, riducendo la necessità di reti separate specifiche per lo storage.
- **Fibre Channel**: Fibre Channel è un protocollo di archiviazione ad alta velocità che facilita trasferimenti di dati veloci e affidabili tra server e dispositivi di archiviazione.
- **iSCSI (Internet Small Computer Systems Interface)**: iSCSI consente l'accesso allo storage a livello di blocco su reti IP, rappresentando un'alternativa conveniente e flessibile a Fibre Channel.

Le SAN sono fondamentali per le applicazioni che richiedono un accesso ad alta velocità e a bassa latenza alle risorse di storage.

## Conclusione

I servizi di rete, le opzioni di connettività e le strutture architettoniche costituiscono la base della comunicazione e dello scambio di dati moderni. Il DHCP semplifica la configurazione della rete, il DNS traduce i nomi di dominio in indirizzi IP e l'NTP garantisce una sincronizzazione temporale accurata. La comprensione dell'architettura di rete aziendale e dei data center, come l'architettura a tre livelli e l'architettura spine e foglie, aiuta a progettare reti scalabili ed efficienti. Inoltre, la familiarità con i concetti di cloud e le opzioni di connettività consente alle organizzazioni di prendere decisioni informate sullo sfruttamento dei servizi cloud. Imparando a conoscere questi concetti fondamentali, gli amministratori di rete possono realizzare infrastrutture di rete robuste e affidabili, in grado di soddisfare le esigenze in continua evoluzione delle aziende.

## Riferimenti

- DHCP: [RFC 2131](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4](https://www.rfc-editor.org/rfc/rfc5905)
- [NTS](https://www.rfc-editor.org/rfc/rfc8915)
- Concetti di cloud: [Introduzione al cloud computing](https://aws.amazon.com/what-is-cloud-computing/)
- [Obiettivo 3.4 di N10-009, configurazione dei servizi di rete (versione 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Obiettivi d’esame sui servizi IPv6 e i percorsi di gestione

Gli host IPv6 generano indirizzi dagli annunci dei router tramite autoconfigurazione senza stato (SLAAC). Secondo il progetto, anche DHCPv6 fornisce parametri. DNSSEC convalida origine e integrità dei dati DNS. DNS su HTTPS e DNS su TLS cifrano il trasporto tra client e risolutore, ma da soli non garantiscono risposte corrette. NTP sincronizza gli orologi. Il protocollo di precisione temporale migliora la sincronizzazione nelle reti compatibili. Network Time Security autentica gli scambi NTP. Scegli fonte oraria e protezione secondo i requisiti di precisione e fiducia.

Una VPN tra sedi collega reti, mentre una VPN tra client e sede collega un utente remoto. Un portale senza client dedicato offre accesso dal browser. Il tunnel diviso invia alcune destinazioni alla VPN e le altre alla connessione locale. Il tunnel completo instrada il traffico del client attraverso il gateway VPN. Indica rotte, servizio DNS e controlli di ogni soluzione.

La gestione avviene tramite SSH, interfaccia grafica, API o console. Un server di transito offre un ingresso amministrativo controllato. La gestione in banda usa la rete di produzione. Quella fuori banda usa un percorso distinto, utile durante i guasti, con controlli di accesso e monitoraggio propri. Registra gli utenti autorizzati e il percorso dei registri di accesso.

## Distinguere le associazioni locali dalle risposte DNS (obiettivo 3.4)

Una postazione apre la vecchia versione del sito, un’altra raggiunge il nuovo server. Entrambe ricevono la risposta prevista interrogando direttamente lo stesso risolutore DNS. **Confronta l’indirizzo usato da ogni applicazione con la risposta del risolutore.**

Il file hosts locale associa nomi e indirizzi su una macchina. A seconda del sistema operativo e dell’applicazione, una voce locale ha talvolta precedenza sul DNS. Controlla file, ordine di risoluzione e cache dell’applicazione sulla postazione interessata. Una richiesta DNS diretta salta alcuni passaggi.

Su carta assegna a PC-A una voce hosts obsoleta per `app.lab.example` e a SRV1 il record DNS aggiornato. Spiega perché modificare il record condiviso disturberebbe gli altri client. Dopo la correzione locale autorizzata, verifica l’indirizzo risolto e il contenuto del sito.

### Risolvere una risposta DNS obsoleta (obiettivo 3.4)

Analizza su carta una migrazione pianificata. Il **primario** conserva la zona aggiornata. Il **secondario** riceve una copia tramite trasferimento di zona. Entrambi rispondono in modo autoritativo per la zona. Un **risolutore ricorsivo** segue i rinvii o usa una risposta in cache per conto del client.

| Sistema interrogato | Numero di serie della zona | Risposta per il servizio |
|---|---|---|
| Primario | 42 | Nuovo indirizzo |
| Secondario | 41 | Vecchio indirizzo |
| Risolutore ricorsivo, risposta non autoritativa | Non indicato | Vecchio indirizzo, TTL residuo di 90 secondi |

**Primo controllo.** Esamina la replica al secondario. Svuotare la cache del client lascia un server autoritativo con dati vecchi. Quando i numeri coincidono, verifica entrambe le risposte autoritative e interroga di nuovo il risolutore alla scadenza del vecchio TTL. Controlla separatamente A o AAAA nella zona diretta e PTR nella zona inversa. Aggiornare una zona non aggiorna automaticamente l’altra.

### Diagnostica una risposta DNS negativa in cache {#diagnose-cached-negative-dns-answer}

**Confronta la risposta autorevole con la cache del resolver ricorsivo.** Alle 10:00:00 il resolver ha conservato `NXDOMAIN` per `app.lab.example` per 120 secondi. Alle 10:00:40 entrambi i server autorevoli avevano il nuovo record `A`. Alle 10:01:00 il resolver restituiva ancora `NXDOMAIN`, con 60 secondi rimanenti per la risposta negativa.

**Mantieni il nuovo record.** Annota il resolver, il codice di risposta e il TTL rimanente. Alle 10:02:05 ripeti la query `A` con lo stesso resolver e verifica l’indirizzo del servizio. Una query `AAAA` separata con `NOERROR`, sezione di risposta vuota e record `SOA` della zona indica che il nome esiste senza un record del tipo richiesto.

[Come i resolver ricorsivi conservano le risposte negative](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Verificare la rotta predefinita IPv6 (obiettivo 3.4)

Un client riceve un indirizzo IPv6 da DHCPv6 e risolve il record AAAA di un server. I trasferimenti locali funzionano, ma manca una rotta oltre la sottorete. Controlla l’annuncio del router e la sua **durata di validità come router**. Il valore zero esclude il mittente dai router predefiniti. La sola assegnazione DHCPv6 non fornisce un gateway predefinito. Con SLAAC verifica anche se il prefisso annunciato permette la configurazione autonoma.

### Scegliere un accesso durante un guasto (obiettivo 3.5)

Un guasto di routing in produzione isola il consueto server di transito. Passare dall’interfaccia grafica a SSH sulla stessa rotta interrotta non aiuta. Scegli una **console fuori banda** autorizzata, raggiungibile per una via indipendente. Verifica i controlli di identità e la registrazione delle sessioni prima della manutenzione. Dopo il ripristino delle rotte, prova la gestione in banda dal server di transito e verifica la ripresa dei controlli automatici via API.

### Scegliere un’interfaccia di gestione (obiettivo 3.5)

Usa **SSH** per una sessione cifrata da riga di comando, un’**interfaccia grafica utente (GUI)** per consultare lo stato in modo interattivo o un’**interfaccia di programmazione delle applicazioni (API)** per interrogazioni ripetibili dell’inventario. Una **console** locale dà accesso diretto se la rete non funziona. Un server di console remoto richiede comunque una rotta funzionante verso l’amministratore. Verifica la rete di gestione prima di affidarti al ripristino remoto.

### Distinguere prenotazioni ed esclusioni (obiettivo 3.4)

Una stampante richiede un indirizzo prevedibile tramite DHCP. Una **prenotazione** associa un indirizzo all’identità del client. Un router configurato manualmente non usa concessioni. Tieni il suo indirizzo fuori dall’intervallo dinamico o inserisci un’**esclusione**. Verifica la concessione della stampante e confronta gateway e risolutore offerti con le opzioni approvate dell’ambito. Se cambia la scheda di rete, controlla l’identificativo del client prima di modificare l’ambito.

### Proteggi il trasferimento di zona e verifica le viste DNS (obiettivo 3.4)

Interroga il resolver interno dalla rete interna e quello pubblico dalla rete prevista. Il primo deve restituire l’indirizzo privato dell’applicazione e il secondo l’indirizzo del servizio pubblico. Annota risposta e TTL. Controlla il resolver del client e la vista configurata prima di modificare una zona.

Un server secondario autorizzato deve ricevere il nuovo numero di serie della zona interna. TSIG autentica i messaggi DNS con un segreto condiviso e ne tutela l’integrità. Per proteggere il contenuto in transito, usa trasferimenti su TLS con autenticazione e autorizzazione dei nodi, se supportati. Verifica che i numeri di serie coincidano e che soltanto i secondari autorizzati effettuino i trasferimenti. [Specifica TSIG](https://www.rfc-editor.org/rfc/rfc8945) · [Requisiti dei trasferimenti su TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Verifica DNSSEC con DNS cifrato (obiettivo 3.4) {#check-dnssec-over-encrypted-dns}

Il laboratorio richiede una connessione DNS su HTTPS (DoH) autenticata e la convalida DNSSEC. Entrambi i resolver superano il controllo della connessione DoH. Il resolver A fornisce la risposta attesa per un record con firma valida. Rifiuta il record di prova con firma non valida e registra un errore di convalida DNSSEC. Il resolver B restituisce entrambe le risposte.

Approva A per questa politica. Registra l’esito della connessione DoH ed entrambi gli esiti DNSSEC per lo stesso resolver. La connessione cifrata conferma la protezione del trasporto in questa prova. I due record firmati servono a verificare se il resolver impone la convalida.

[Requisiti per la convalida DNSSEC](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Passi successivi

Continua con [Cloud computing e infrastruttura (in inglese)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) o torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 05: servizi di rete

Estendi la [topologia condivisa](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva `05-before`.

**Configura e verifica.** Registra risultati attesi e osservati per DORA e relay DHCP, ricorsione DNS, trasferimenti protetti, viste DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, gestione via VPN, jump host e architetture. Collega ogni scelta a un apparato della topologia.

### Guasto e ripristino

Imposta nel relay DHCP un indirizzo errato. Mostra l’assenza dell’offerta, correggi l’indirizzo e rinnova il lease del client.

### Individuare il guasto nell’assegnazione DHCP (obiettivi 3.4 e 5.3) {#locate-failed-dhcp-lease}

PC-A raggiunge ancora SRV1 con un lease DHCP valido. PC-B parte senza lease. Entrambe le porte appartengono alla VLAN 10. Individua il primo punto di guasto con i registri forniti.

| Osservazione | Interpretazione |
|---|---|
| Il messaggio `DHCPDISCOVER` di PC-B raggiunge R1 sulla VLAN 10. | Il broadcast del client arriva al relay. |
| R1 inoltra la richiesta a un indirizzo di server errato. | La destinazione del relay differisce dall’indirizzo di SRV1 nella configurazione di riferimento. |
| SRV1 non registra richieste da PC-B. Nel gruppo `USERS` ci sono sette indirizzi liberi. | Il guasto si verifica prima che SRV1 assegni un indirizzo. |

Ripristina SRV1 come destinazione del relay nel laboratorio. Avvia un nuovo scambio su PC-B. Registra scoperta, offerta, richiesta e conferma (DORA). Confronta indirizzo, prefisso, gateway e server DNS con il piano di rete. La connessione di PC-A conferma il servizio solo per quel client.

[Assegnazione degli indirizzi tramite DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Consegna e criterio di superamento

Consegna **`05-network-services-connectivity-options-architecture.md`** con obiettivo, nodi interessati, rischio, rollback, prove iniziali, di guasto e di ripristino e conferma della pulizia.

**Superato.** Il documento tratta tutti gli argomenti e dimostra diagnosi, ripristino del servizio e pulizia.

[Tappa precedente (in inglese)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Tappa successiva](/network-plus/routing-technologies-concepts/)

### Procedura ripetibile e dati di esempio

Attiva DHCP su SRV1. Crea il pool `USERS` con gateway `10.10.10.1`, DNS `10.10.30.10`, indirizzo iniziale `10.10.10.100` e maschera `255.255.255.0`. Aggiungi `ip helper-address 10.10.30.10` su R1 G0/1.10. Limita il pool a 25 indirizzi. PC-A deve ottenere con DHCP un indirizzo libero da `10.10.10.100` a `10.10.10.124`, con prefisso /24. In modalità simulazione annota scoperta, offerta, richiesta e conferma (DORA). Usa i dati temporali forniti: `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms` · `NTS cookie accepted, authenticated NTP exchange` · `PTP grandmaster GM1, offset 180 ns`. Documenta le scelte di progetto per DoH, DoT, trasferimenti protetti e jump host. Packet Tracer non implementa tutte queste funzioni.

### Riferimenti per l’esame

- [Obiettivi dell’esame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi N10-009 in vigore, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
