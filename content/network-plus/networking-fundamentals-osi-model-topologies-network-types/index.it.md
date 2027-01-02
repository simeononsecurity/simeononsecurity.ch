---
title: "CompTIA Network+ N10-009: tracciamento dei pacchetti OSI e verifica dei tunnel"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Segui i pacchetti tra VLAN e reti virtuali. Verifica l’inoltro GRE e la protezione IPsec per N10-009."
genre: ["Tecnologia", "Collegamento in rete", "Infrastruttura IT", "Architettura di rete", "Informatica", "Comunicazione dati", "Tecnologia dell'informazione", "Sicurezza di rete", "Gestione della rete", "Internet"]
tags: ["fondamenti di rete", "OSI model", "topologie di rete", "Tipi di rete", "incapsulamento dei dati", "Livelli di rete", "topologia di rete", "topologia a stella", "topologia bus", "topologia ad anello", "topologia ibrida", "rete peer-to-peer", "rete client-server", "LAN", "UOMO", "WAN", "WLAN", "PAN", "CAN", "SAN", "SDWAN", "MPLS", "mGRE", "vSwitch", "vNIC", "NFV", "hypervisor", "satellite link", "DSL", "Internet via cavo", "linea affittata", "metro-ottico"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Illustrazione simbolica dei nodi interconnessi che formano una rete."
coverCaption: "Liberare la potenza dei fondamenti di rete."
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Torna al corso Network+](/network-plus-start)

I fondamenti della rete svolgono un ruolo cruciale nel mondo interconnesso di oggi. Che si tratti di navigare in Internet, inviare e-mail o trasmettere video in streaming, tutte queste attività si basano su una solida infrastruttura di rete. In questo articolo forniremo una panoramica dei **fondamenti di rete**, a partire dal **modelloOSI** e dai concetti di **incapsulamento**. Esploreremo inoltre le diverse **topologie di rete** e le loro caratteristiche.

## Panoramica del modello OSI e dei concetti di incapsulamento

Il **modello OSI (interconnessione di sistemi aperti)** è un quadro concettuale che definisce le funzioni di una rete in sette diversi livelli. Ogni livello ha responsabilità specifiche e interagisce con i livelli superiori e inferiori. La comprensione del modello OSI è essenziale per capire come i dati vengono trasmessi ed elaborati attraverso una rete.

### Livelli del modello OSI

{{< youtube id="G7aVKgGUe9c" >}}

1. **Livello 1 - Fisico**: Il livello fisico si occupa dell'effettiva trasmissione e ricezione di flussi di bit grezzi su supporti fisici come fili di rame, cavi in fibra ottica o connessioni wireless.

2. **Livello 2 - Collegamento dati**: Il livello di collegamento dati trasporta le trame tra interfacce di rete collegate direttamente. I ricevitori Ethernet usano la sequenza di controllo della trama per rilevare alterazioni e scartano le trame che non superano la verifica.

3. **Livello 3 - Rete**: Il livello di rete facilita l'instradamento dei pacchetti di dati dalla sorgente alla destinazione attraverso più nodi di rete. Si occupa di problemi legati alla **congestione della rete**, all'**instradamento dei pacchetti** e all'**indirizzamento IP**.

4. **Livello 4 - Trasporto**: I protocolli di trasporto trasferiscono dati tra gli endpoint delle applicazioni. TCP offre una consegna affidabile e ordinata grazie alle conferme di ricezione e alle ritrasmissioni. UDP invia datagrammi senza garanzia di consegna. Scegli il comportamento di trasporto richiesto dall’applicazione. Vedi [specifica UDP](https://www.rfc-editor.org/rfc/rfc768) (RFC 768).

5. **Livello 5 - Sessione**: Il livello di sessione imposta, mantiene e termina le sessioni di comunicazione tra le applicazioni. Gestisce il **controllo del dialogo** e la **sincronizzazione** tra i dispositivi.

6. **Livello 6 - Presentazione**: Il livello di presentazione si concentra sulla **sintassi** e sulla **semantica** delle informazioni scambiate tra le applicazioni. Gestisce la **crittografia** dei dati, la **compressione** e la **formattazione** per una corretta interpretazione.

7. **Livello 7 - Applicazione**: Il livello applicativo rappresenta le applicazioni e i servizi di rete utilizzati dagli utenti finali. Fornisce servizi quali **email**, **trasferimento di file**, **navigazione web** e **accesso remoto**.

### Incapsulamento e decapsulamento dei dati nel contesto del modello OSI

{{< youtube id="_fPzeQ9PHhA" >}}

L'incapsulamento dei dati è il processo di aggiunta di intestazioni e trailer specifici del protocollo al carico utile a ogni livello del modello OSI. Questo incapsulamento consente ai dati di attraversare la rete e raggiungere la destinazione prevista. Al contrario, la decapsulazione consiste nel rimuovere le intestazioni e i trailer aggiunti a ogni livello del modello OSI per estrarre il carico utile originale.

Nel contesto del modello OSI, i seguenti elementi contribuiscono all'incapsulamento e al decapsulamento dei dati:

- **Intestazione Ethernet**: L’intestazione Ethernet contiene gli indirizzi MAC di origine e destinazione e un campo di tipo o lunghezza. La sequenza di controllo si trova nella coda della trama.

- **Internet Protocol (IP) Header**: L'intestazione IP comprende gli indirizzi IP di origine e di destinazione, l'identificazione del pacchetto, il time-to-live e altri parametri essenziali per la comunicazione basata su IP.

- **Intestazioni TCP (Transmission Control Protocol)/User Datagram Protocol (UDP)**: Entrambe le intestazioni contengono numeri di porta e un campo per la somma di controllo. TCP include un numero di sequenza. UDP include un campo di lunghezza.

- **Bandiere TCP**: I flag TCP indicano funzioni e opzioni di controllo specifiche durante una sessione TCP. Comprendono flag per stabilire connessioni, riconoscere i dati, terminare le connessioni e altro ancora.

- **Carico utile**: Il payload è il dato effettivo che viene trasmesso, come una pagina web, un messaggio di posta elettronica o un file multimediale.

- **Unità massima di trasmissione (MTU)**: L'MTU rappresenta la dimensione massima di un pacchetto di dati che può essere trasmesso su una rete senza frammentazione.

## Esplorazione delle topologie di rete e delle loro caratteristiche

{{< youtube id="zbqrNg4C98U" >}}

Le topologie di rete definiscono la disposizione fisica o logica dei dispositivi di rete e le interconnessioni tra di essi. Ogni topologia ha i suoi punti di forza e di debolezza e la scelta della topologia giusta dipende da vari fattori come la scalabilità, la tolleranza ai guasti e il costo.

### Topologia a maglie

In una **topologia a maglia completa**, ogni dispositivo è collegato a ogni altro dispositivo, formando una rete completamente interconnessa. Questa ridondanza offre un'elevata tolleranza agli errori, ma può essere costosa e complessa da implementare. Le topologie mesh sono comunemente utilizzate nelle infrastrutture critiche e negli ambienti di calcolo ad alte prestazioni.

Una maglia completa collega ogni coppia di dispositivi. Una **maglia parziale** offre collegamenti diretti solo tra alcuni dispositivi. Prima di stimare la tolleranza ai guasti, disegna i collegamenti effettivi e verifica quali percorsi alternativi restano disponibili.

### Topologia a stella con nodo centrale {#topologia-starhub-and-spoke}

In una topologia **stellare**, tutti i dispositivi sono collegati a un hub o switch centrale. L'hub funge da punto di connessione centrale, facilitando la comunicazione tra i dispositivi. Questa topologia è facile da gestire e fornisce un controllo centralizzato, ma può creare un singolo punto di guasto se l'hub si guasta.

### Topologia a bus

In una topologia **bus**, tutti i dispositivi sono collegati a un'unica linea di comunicazione, chiamata bus. I dati vengono trasmessi in sequenza lungo il bus e i dispositivi ricevono i dati a loro destinati. Le topologie a bus sono semplici e convenienti, ma possono presentare congestioni di rete e hanno una scalabilità limitata.

### Topologia ad anello

In una **topologia ad anello**, i dispositivi sono collegati in una catena circolare, con ogni dispositivo che si collega al successivo e l'ultimo che si collega al primo. I dati circolano in un'unica direzione attorno all'anello. Le topologie ad anello offrono un accesso equo e possono gestire carichi di traffico elevati, ma possono subire interruzioni della rete in caso di guasto di un dispositivo.

### Topologia ibrida

Una **topologia ibrida** combina più topologie per formare una rete più flessibile e scalabile. Ad esempio, una combinazione di topologie a stella e ad anello può fornire ridondanza e tolleranza ai guasti mantenendo la scalabilità.

## Tipi di rete e caratteristiche

{{< youtube id="6a-roIeJ_a4" >}}

Le reti comprendono vari tipi di reti, ognuna delle quali risponde a esigenze e casi d'uso specifici. Ecco alcuni tipi di rete comuni:

### Rete tra nodi paritari (P2P) {#rete-peer-to-peer-p2p}

In una rete **peer-to-peer (P2P)**, i dispositivi si connettono direttamente tra loro senza affidarsi a un server centralizzato. Le reti P2P sono spesso utilizzate per la condivisione di file, applicazioni collaborative e sistemi decentralizzati.

### Rete client-server

Una rete **client-server** coinvolge i client, che richiedono servizi o risorse, e i server, che forniscono tali servizi o risorse. Le reti client-server sono ampiamente utilizzate negli ambienti aziendali, dove il controllo centralizzato e la gestione delle risorse sono essenziali.

### Rete locale (LAN)

Una **rete locale (LAN)** si estende su una piccola area geografica, come un edificio o una casa. Consente ai dispositivi all'interno della rete di comunicare e condividere le risorse. Le LAN sono comunemente utilizzate per la comunicazione interna, la condivisione di file e stampanti.

### Rete di area metropolitana (MAN)

Una **rete metropolitana (MAN)** copre un'area geografica più ampia di una LAN ma più piccola di una WAN. Collega più LAN all'interno di una città o di una regione metropolitana. Le MAN sono spesso utilizzate dalle organizzazioni che necessitano di connettività ad alta velocità tra le loro filiali o campus.

### Rete geografica (WAN)

Una **rete di area vasta (WAN)** si estende su un'ampia area geografica, collegando più LAN o MAN in città, paesi o continenti diversi. Le WAN si basano su varie tecnologie di comunicazione, come linee affittate, satelliti e reti ottiche, per trasmettere dati su lunghe distanze.

### Rete locale senza fili (WLAN)

Una **rete locale wireless (WLAN)** fornisce connettività wireless in un'area limitata, in genere utilizzando la tecnologia Wi-Fi. Le WLAN si trovano comunemente nelle case, negli uffici, nelle caffetterie e negli spazi pubblici e consentono agli utenti di collegare i propri dispositivi senza cavi fisici.

### Rete personale (PAN)

Una **rete personale (PAN)** copre una piccola area, in genere all'interno dello spazio di lavoro di una persona o nelle sue immediate vicinanze. Consente la comunicazione tra dispositivi personali, come smartphone, tablet e dispositivi indossabili.

### Rete area campus (CAN)

Una **rete di area campus (CAN)** è una rete che si estende su un campus universitario o su un grande campus aziendale. Fornisce connettività a vari edifici e strutture all'interno dell'area del campus, facilitando la comunicazione e la condivisione delle risorse.

### Rete di area di archiviazione (SAN)

Una **rete di archiviazione (SAN)** è una rete specializzata progettata per scopi di archiviazione. Consente a più server di accedere a risorse di archiviazione condivise, come array di dischi o librerie di nastri, tramite una connessione ad alta velocità.

### Rete geografica definita via software (SD-WAN) {#software-defined-wide-area-network-sdwan}

La **Software-Defined Wide Area Network (SDWAN)** è una tecnologia che semplifica la gestione e la configurazione delle WAN separando il piano di controllo della rete dall'hardware sottostante. Fornisce un controllo centralizzato e consente alle organizzazioni di gestire dinamicamente la propria infrastruttura WAN.

### Commutazione di etichette multiprotocollo (MPLS)

**Il Multiprotocol Label Switching (MPLS)** inoltra il traffico usando etichette. I fornitori lo usano per instradare il traffico ed erogare servizi di rete. MPLS da solo non cifra né autentica i pacchetti. Aggiungi una cifratura adatta se serve riservatezza o integrità.

### Incapsulamento multipunto con mGRE {#multipoint-generic-routing-encapsulation-mgre}

Il **Multipoint Generic Routing Encapsulation (mGRE)** è una tecnica utilizzata per creare reti private virtuali (VPN) incapsulando i pacchetti di dati e inviandoli su una rete multipunto. Consente una comunicazione efficiente tra più siti o endpoint.

### Verifica che cosa protegge un tunnel GRE (obiettivi 1.4 e 1.8) {#verify-gre-forwarding-and-ipsec-protection}

Nel registro del laboratorio, la sede raggiunge il concentratore attraverso la rete sottostante. Il concentratore decapsula un pacchetto GRE di prova e lo inoltra alla sottorete di test. Nessuno dei due gateway segnala un’associazione di sicurezza IPsec per quel traffico, benché la policy richieda la cifratura IPsec.

Registra l’inoltro riuscito della prova. Il requisito di cifratura resta insoddisfatto. Dopo la modifica approvata, verifica la cifratura sull’associazione corrispondente, controlla i selettori di traffico e confronta i contatori dei pacchetti protetti durante la stessa prova. GRE incapsula i pacchetti. La cifratura richiede un meccanismo separato.

[Intestazione GRE e carico utile](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [Associazioni di sicurezza IPsec](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Concetti di rete virtuale

{{< youtube id="A29g5-Os-u8" >}}

Le tecnologie di virtualizzazione hanno rivoluzionato il modo di progettare e gestire le reti. Ecco alcuni concetti di rete virtuale:

### Switch virtuale (vSwitch) {#vswitch}

Un **vSwitch**, o switch virtuale, è uno switch di rete basato su software che opera in un ambiente virtualizzato, come un hypervisor. Consente la comunicazione tra le macchine virtuali (VM) e le collega alla rete fisica.

### Scheda di interfaccia di rete virtuale (vNIC)

Una **scheda di interfaccia di rete virtuale (vNIC)** è una scheda di interfaccia di rete virtualizzata che emula una scheda di rete fisica all'interno di una macchina virtuale. Consente alle macchine virtuali di comunicare con lo switch virtuale e la rete fisica.

### Virtualizzazione delle funzioni di rete (NFV)

La **Virtualizzazione delle funzioni di rete (NFV)** è un approccio che virtualizza le funzioni di rete, come firewall, router e bilanciatori di carico, eseguendole su server standard invece che su dispositivi hardware dedicati. Offre flessibilità, scalabilità e riduzione dei costi dell'infrastruttura di rete.

### Ipervisore

Un **hypervisor** è un livello software che consente la creazione e la gestione di macchine virtuali. Fornisce l'astrazione dell'hardware, consentendo l'esecuzione di più macchine virtuali su un singolo server fisico.

### Individua una VLAN errata sullo switch virtuale {#find-virtual-switch-vlan-mismatch}

Analizza questi registri senza eseguire un simulatore. Lo switch virtuale del laboratorio non ha un collegamento fisico di uplink. Due macchine virtuali in `VLAN 20` comunicano. Una terza usa la stessa sottorete IPv4 ma è collegata a `VLAN 30`, quindi non le raggiunge. Il laboratorio non instrada il traffico tra queste VLAN.

Confronta il collegamento dell’interfaccia virtuale della terza macchina con l’assegnazione approvata a `VLAN 20`. Dopo una correzione approvata, controlla che le macchine previste comunichino e che un altro dispositivo in `VLAN 30` resti isolato. In questo laboratorio il percorso sullo stesso host funziona senza uplink fisico. [Guida NIST alla segmentazione delle reti virtuali](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Collegamenti alla rete dell’operatore {#link-al-provider}

{{< youtube id="M2cJtZXJrpE" >}}

I link dei provider si riferiscono ai vari tipi di opzioni di connettività offerte dai provider. Ecco alcuni link di provider comuni:

### Collegamenti via satellite {#satellite}

I collegamenti **satellitari** utilizzano i satelliti di comunicazione per trasmettere dati su lunghe distanze. Sono spesso utilizzati in aree remote dove le altre opzioni di connettività sono limitate.

### Linea di abbonamento digitale (DSL)

La **Digital Subscriber Line (DSL)** è una tecnologia che fornisce accesso a Internet ad alta velocità attraverso le linee telefoniche esistenti. Offre velocità maggiori rispetto alle tradizionali connessioni dial-up ed è ampiamente disponibile in ambienti residenziali e aziendali.

### Cavo

**Internet via cavo** utilizza gli stessi cavi coassiali usati per la televisione via cavo per fornire accesso a Internet ad alta velocità. È molto diffuso nelle aree residenziali e offre velocità maggiori rispetto alla DSL.

### Linea affittata

Una **linea affittata** è un collegamento punto-punto dedicato tra due sedi. Offre connettività prevedibile. Cifra il traffico riservato che attraversa il collegamento.

### Collegamenti ottici metropolitani {#metro-ottica}

Le reti **metro-ottiche** utilizzano la tecnologia della fibra ottica per fornire connettività ad alta velocità all'interno di un'area metropolitana. Offrono un'elevata larghezza di banda e una bassa latenza, ideali per le applicazioni ad alta intensità di dati.

______

In conclusione, la comprensione dei fondamenti del networking è fondamentale per costruire e mantenere infrastrutture di rete affidabili ed efficienti. Il **modelloOSI** fornisce un quadro di riferimento per comprendere come i dati vengono trasmessi ed elaborati attraverso i diversi livelli di rete. Inoltre, la conoscenza delle **topologie di rete** aiuta a progettare reti che soddisfano requisiti specifici di scalabilità, tolleranza ai guasti ed efficienza dei costi. Familiarizzando con i vari **tipi di rete**, con i **concetti di rete virtuale** e con i **collegamenti di provider**, possiamo prendere decisioni informate quando impostiamo e gestiamo le reti.

Riferimenti:
- [Riferimento Cisco al modello OSI](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Come funziona Internet, Università di Stanford](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Obiettivi attuali di N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Obiettivi d’esame sulla topologia e la direzione del traffico

In un campus a tre livelli gli switch di accesso collegano i dispositivi, quelli di distribuzione aggregano gli accessi e applicano le regole, mentre il nucleo offre transito veloce. Un nucleo accorpato riunisce distribuzione e nucleo. In una struttura a foglie e dorsali ogni foglia raggiunge ogni dorsale, rendendo prevedibile il traffico est-ovest tra server. Il traffico nord-sud collega il centro dati alle reti esterne. In una topologia a raggiera le filiali passano per un nodo centrale. Una maglia offre più percorsi con costi superiori di collegamento e gestione. Sul diagramma confronta domini di guasto, percorsi e necessità di crescita.

### Seguire una richiesta nel modello (obiettivi 1.1 e 1.6)

PC-A richiede una pagina a SRV1 tramite R1. Il cablaggio forma una **stella** intorno a ogni switch di accesso. Il collegamento separato da R1 a R2 unisce direttamente due estremi **punto a punto**. La richiesta al server locale non richiede il passaggio verso R2.

| Livello | Elementi da riconoscere |
|---|---|
| Fisico e collegamento dati | I segnali trasportano una trama Ethernet verso l’indirizzo MAC del gateway. La sequenza di controllo si trova nella **coda della trama**. R1 crea una nuova trama per la rete successiva. |
| Rete e trasporto | L’IP di destinazione resta quello di SRV1. TCP usa porte e numeri di sequenza. L’intestazione UDP comprende porta sorgente, porta di destinazione, lunghezza e somma di controllo, senza numero di sequenza. |
| Sessione, presentazione e applicazione | Continuità della sessione, codifica del testo e risposta HTTP illustrano tre funzioni diverse. Una connessione TCP funzionante da sola non ne dimostra nessuna. |

**Verifica la diagnosi.** Il browser riceve una risposta HTTP positiva ma mostra caratteri illeggibili. Confronta prima la codifica dichiarata con quella effettiva. Il livello di presentazione OSI descrive questa funzione anche se la decodifica avviene nell’applicazione.

**Distingui due osservazioni (1.1).** Uno switch segnala otto nuovi errori FCS in ricezione. Questi errori indicano il mancato superamento dei controlli di integrità. Confronta i contatori alle due estremità e controlla il collegamento prima di stabilire la causa. L’intestazione UDP fornita contiene porte, lunghezza e somma di controllo. L’assenza di un campo di sequenza è normale. Prima di concludere che i messaggi siano arrivati fuori ordine, consulta i metadati di sequenza dell’applicazione, se disponibili.

## Passi successivi {#next-steps}

Prosegui con [Cavi, connettori e indirizzamento IP (in inglese)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) e torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 02: OSI e reti moderne

Estendi la [topologia condivisa](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva lo stato iniziale come `02-before`.

**Configura e verifica.** Mostra come si collegano PDU, incapsulamento, indirizzi MAC e IP. Per SD-WAN, VXLAN, provisioning automatico, zero trust, SASE, SSE, doppio stack, tunnel e NAT64 associa a ogni requisito e risultato atteso un apparato della topologia.

### Guasto e ripristino

Disattiva il collegamento tra SW1 e R1. Confronta gli effetti su stella, maglia completa e maglia parziale. Ripristina il collegamento e verifica l’applicazione.

### Consegna e criterio di superamento

Consegna **`02-networking-fundamentals-osi-model-topologies-network-types.md`** con obiettivo, nodi interessati, rischio, rollback, prove iniziali, di guasto e di ripristino e conferma della pulizia.

**Superato.** Il documento tratta tutti gli argomenti e dimostra diagnosi, ripristino e pulizia.

[Tappa precedente (in inglese)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Tappa successiva (in inglese)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Verifica separatamente il percorso IP e il servizio web

In **modalità simulazione**, invia una PDU semplice da PC-A a SRV1 per generare una richiesta echo ICMP. Se manca la risoluzione dell’indirizzo, può comparire prima ARP. Confronta i dettagli in ingresso e in uscita su R1. Gli indirizzi MAC cambiano e gli estremi IPv4 restano `10.10.10.10` e `10.10.30.10`. R1 riduce il TTL.

In una prova separata attiva HTTP su SRV1 e apri `http://10.10.30.10/` nel browser di PC-A. Filtra gli eventi TCP e HTTP. Registra l’apertura di TCP, la richiesta HTTP e la pagina ricevuta. L’echo dimostra la raggiungibilità IP. La pagina caricata dimostra il ripristino del servizio web. [Laboratorio Cisco sulla PDU semplice](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Laboratorio Cisco di simulazione HTTP](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

### Confronta il guasto nelle diverse topologie (obiettivo 1.6)

Disegna il percorso da PC-A a SRV1 attraverso SW1 e R1. Disattiva il collegamento SW1–R1. Verifica raggiungibilità e caricamento della pagina prima, durante e dopo il guasto. Il secondo collegamento SW1–SW2 ha un altro scopo e non offre un gateway indipendente. Disegna percorsi alternativi con una maglia parziale e una completa. Elimina prima un collegamento e poi l’unico router. Verifica in entrambi i casi se resta un percorso utilizzabile.

### Scegli un progetto di rete moderno (obiettivo 1.8)

Svolgi i casi su carta. Collega ogni requisito alla topologia. Usa il simulatore per seguire i pacchetti e ripristinare il collegamento.

| Requisito | Decisione | Verifica prevista |
|---|---|---|
| R2 dispone di fibra e rete mobile. La voce ha una soglia di perdita. | SD-WAN sceglie il percorso in base all’applicazione e alle misure. | La voce cambia percorso quando quello preferito supera la soglia. |
| Due sedi devono estendere un segmento Ethernet di un tenant. | VXLAN incapsula i frame del tenant sulla rete instradata. | Gli identificatori coincidono e gli altri tenant restano isolati. |
| Il sostituto di SW2 deve ricevere la configurazione approvata. | Il provisioning automatico autentica l’apparato. | Inventario e registrazione concordano su apparato, sede e revisione. |
| L’operatore remoto deve soltanto leggere il pannello. | Zero trust verifica identità, apparato e azione. | La lettura autorizzata riesce e la modifica viene negata. |
| Gli utenti vogliono filtro web e accesso controllato. La filiale deve scegliere il percorso WAN. | SSE eroga le funzioni di sicurezza. SASE le abbina alla rete WAN. | Le regole di sicurezza funzionano e la filiale registra la scelta del percorso. |
| PC-A e SRV1 richiedono IPv4 e IPv6 durante la migrazione. | Il doppio stack esegue entrambe le famiglie. | Il servizio funziona in due prove distinte. |
| IPv6 deve attraversare un segmento solo IPv4. | Un tunnel IPv6 su IPv4 collega i router compatibili. | La cattura mostra l’intestazione IPv4 esterna e il pacchetto IPv6 interno. |
| Un client solo IPv6 richiede per nome un servizio solo IPv4. | DNS64 forma l’indirizzo sintetico. NAT64 traduce il flusso. | Controlla la risposta DNS, il flusso tradotto e la risposta del servizio. |

Approfondisci il caso della filiale con le [scelte di rete nel cloud (in inglese)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Riferimenti per l’esame

- [Obiettivi dell’esame CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi N10-009 in vigore, versione 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
