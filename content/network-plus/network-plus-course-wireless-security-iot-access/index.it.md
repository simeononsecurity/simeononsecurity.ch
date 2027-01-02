---
title: "CompTIA Network+ N10-009: sicurezza wireless e accesso dei dispositivi IoT"
date: 2023-07-24
lastmod: 2027-01-01
toc: true
draft: false
description: "Esercitati con WPA2, WPA3, PSK, 802.1X e la segmentazione IoT per Network+ N10-009. Documenta un guasto di laboratorio e verifica il ripristino."
genre: ["Esame di certificazione CompTIA Network Plus", "Sicurezza wireless", "Accesso IoT", "Filtraggio MAC", "Antenna Placement", "Livelli di potenza", "Isolamento del cliente", "Isolamento della rete ospite", "Chiavi preshared", "EAP", "Geofencing", "Portale vincolato", "Sicurezza IoT", "Reti wireless", "Sicurezza informatica", "Certificazione IT", "Fondamenti di rete", "Tecnologia dell'informazione", "Apprendimento online", "Sviluppo professionale"]
tags: ["Rete CompTIA Plus", "Corso Rete Plus", "Sicurezza wireless", "Accesso IoT", "Filtraggio MAC", "Antenna Placement", "Livelli di potenza", "Isolamento del cliente", "Isolamento della rete ospite", "Chiavi preshared", "EAP", "Geofencing", "Portale vincolato", "Sicurezza IoT", "Reti wireless", "Sicurezza informatica", "Certificazione IT", "Fondamenti di rete", "Apprendimento online", "Sviluppo professionale", "Sicurezza delle reti wireless", "Tecnologia wireless", "Migliori pratiche di sicurezza della rete", "Sicurezza dei dispositivi IoT", "Linee guida FCC", "Misure di sicurezza della rete", "Ottimizzazione della rete wireless", "Prestazioni della rete wireless", "Segmentazione della rete IoT", "Autenticazione della rete wireless"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Illustrazione a fumetti di un lucchetto che protegge una connessione di rete wireless."
coverCaption: "Liberare la potenza delle reti wireless sicure e dell'accesso IoT"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Torna al corso Network+](/network-plus-start)

Le reti wireless sono diventate parte integrante della nostra vita, fornendo una comoda connettività e consentendo l'Internet delle cose (IoT). Tuttavia, con la crescente diffusione della tecnologia wireless, garantire la **sicurezza wireless** è diventato fondamentale. In questo articolo analizzeremo le considerazioni chiave per la protezione delle reti wireless e la gestione degli accessi IoT.

## Implementazione del filtraggio MAC e del corretto posizionamento dell'antenna

**Il filtro MAC** consente o rifiuta le connessioni in base a un elenco di indirizzi. Aiuta a tenere l’inventario e ad applicare regole di accesso di base. Un indirizzo MAC visibile può essere imitato. Per una rete personale usa **WPA3 o WPA2** con una passphrase robusta. Per gli utenti gestiti usa l’**autenticazione aziendale**. Usa la posizione delle antenne per regolare la copertura e verifica l’autenticazione a parte. Consulta le [indicazioni di sicurezza della Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Pianifica la posizione delle antenne in base agli ostacoli e all’area da coprire. Misura il segnale ai confini dell’area e verifica l’autenticazione separatamente.

## Impostazione della potenza di trasmissione per le reti senza fili {#impostazione-di-livelli-di-potenza-adeguati-per-le-reti-wireless}

L'impostazione di livelli di potenza adeguati per le reti wireless è fondamentale per mantenere la sicurezza. Se il livello di potenza è troppo alto, il segnale può estendersi oltre l'area di copertura desiderata, aumentando il rischio di accesso non autorizzato. Al contrario, se il livello di potenza è troppo basso, le prestazioni della rete possono essere scarse e la copertura limitata.

È importante eseguire un **sondaggio del sito** e analizzare i requisiti di copertura prima di configurare i livelli di potenza. Eseguendo un'indagine approfondita, è possibile determinare le impostazioni di potenza ottimali per la rete wireless, bilanciando efficacemente copertura e sicurezza.

## Configurazione dell’isolamento dei client Wi-Fi e della rete per gli ospiti {#configurazione-dellisolamento-dei-client-wireless-e-della-rete-guest}

**L’isolamento dei client** limita la comunicazione diretta tra i dispositivi dello stesso punto di accesso o segmento. Riduce alcuni rischi tra client. Verifica quali connessioni copre l’isolamento e quali gateway condivisi o segmenti restano raggiungibili.

Un altro aspetto importante è l'isolamento delle reti guest. Le reti guest forniscono l'accesso a Internet ai visitatori, isolandoli dalla rete principale. Ciò impedisce l'accesso non autorizzato a risorse sensibili e protegge l'integrità della rete principale.

## Chiavi precondivise (PSK) e metodi di autenticazione EAP {#comprendere-le-chiavi-preshared-psk-e-eap-extensible-authentication-protocol}

Quando si tratta di proteggere le reti wireless, è essenziale comprendere le **chiavi condivise** (PSK) e l'**EAP** (Extensible Authentication Protocol). Le PSK sono password condivise tra il punto di accesso wireless e i dispositivi client. Vengono utilizzate per stabilire una connessione sicura e impedire l'accesso non autorizzato.

D'altra parte, EAP è un framework di autenticazione che fornisce un meccanismo di autenticazione più robusto e scalabile. Offre vari metodi come EAP-TLS, EAP-TTLS e PEAP, che consentono un'autenticazione più forte e una protezione contro le intercettazioni e gli accessi non autorizzati.

## Regole di accesso basate sulla posizione e portali di accesso {#esplorazione-di-geofencing-e-captive-portal-per-una-maggiore-sicurezza-wireless}

Il geofencing e il portale di accesso sono tecniche avanzate che possono migliorare ulteriormente la sicurezza wireless. Il geofencing consiste nel definire confini virtuali e limitare l'accesso alla rete in base alla posizione geografica dei dispositivi. Questo è particolarmente utile negli scenari in cui la rete deve essere accessibile solo all'interno di una specifica area fisica.

Un portale captive presenta una pagina di accesso, pagamento o accettazione delle condizioni prima di ampliare l’accesso. L’accettazione delle condizioni lascia l’identità dell’utente senza verifica. Abbina il portale all’autenticazione Wi-Fi adatta, alla segmentazione e a limiti di accesso per gli ospiti.

## Considerazioni sull'accesso all'IoT e sulla sicurezza dei dispositivi IoT

La rapida proliferazione dei dispositivi IoT introduce nuove sfide in termini di sicurezza. I dispositivi IoT hanno spesso risorse computazionali limitate e possono mancare di funzioni di sicurezza integrate. Pertanto, la messa in sicurezza dei dispositivi IoT e la gestione dell'accesso IoT sono fondamentali per prevenire l'accesso non autorizzato e il potenziale sfruttamento.

Alcune considerazioni chiave per la sicurezza dei dispositivi IoT includono:

1. **Credenziali uniche**: Assicurarsi che ogni dispositivo IoT abbia un nome utente e una password unici per evitare accessi non autorizzati.
2. **Aggiornamenti del firmware**: Aggiornare regolarmente il firmware dei dispositivi IoT per correggere le vulnerabilità di sicurezza e migliorare la sicurezza generale.
3. **Segmentazione della rete**: Segmentare la rete per separare i dispositivi IoT dalle risorse critiche e limitare i danni potenziali in caso di violazione.
4. **Regole del firewall**: Configurare le regole del firewall per controllare il traffico in entrata e in uscita dei dispositivi IoT, consentendo solo le comunicazioni necessarie.

Seguendo queste considerazioni, è possibile rafforzare la sicurezza del proprio ecosistema IoT.

______

In conclusione, la protezione delle reti wireless e la gestione degli accessi IoT sono fondamentali per mantenere un ambiente digitale solido e protetto. Implementando il **filtro MAC**, impostando livelli di potenza appropriati, configurando l'isolamento della rete client e guest, comprendendo PSK ed EAP, esplorando il geofencing e il portale di accesso e prendendo in considerazione misure di sicurezza specifiche per l'IoT, le organizzazioni e gli individui possono mitigare i rischi associati alla tecnologia wireless e ai dispositivi IoT. Con le minacce in continua evoluzione, è importante rimanere aggiornati sulle ultime pratiche di sicurezza e aderire alle **regole governative** pertinenti, come le linee guida della **Federal Communications Commission (FCC)**.

Ricordate che la sicurezza delle reti wireless e dei dispositivi IoT è un processo continuo che richiede valutazioni, aggiornamenti e misure proattive regolari. Dando priorità alla sicurezza e seguendo le best practice, è possibile garantire un ambiente wireless più sicuro e affidabile.

## Riferimenti

- [NIST SP 800-48 Rev. 1 (ritirata, riferimento storico)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [Esame di certificazione CompTIA Network+](https://www.comptia.org/certifications/network)

## Obiettivi d’esame sulle minacce alle reti senza fili e sui casi di accesso {#obiettivi-desame-sulle-minacce-wireless-e-i-casi-di-accesso}

Un gemello malevolo imita una rete fidata per attirare client. Un punto di accesso (AP) abusivo è collegato all’ambiente gestito o opera nelle vicinanze senza autorizzazione. Una rete ospiti separa i visitatori dalle risorse del personale. Un portale di accesso guida l’utente senza sostituire cifratura e controlli d’identità. Definisci registrazione, accesso e dismissione dei dispositivi personali (BYOD). Limita i dispositivi IoT a rotte e servizi indispensabili.

Riconosci gli attacchi dagli effetti. L’inondazione di indirizzi MAC satura la tabella dello switch e altera l’inoltro. L’avvelenamento o la falsificazione ARP crea una falsa associazione fra livelli 3 e 2. L’equivalente DNS altera la risoluzione dei nomi. L’ingegneria sociale induce a rivelare credenziali o approvare connessioni. Prima di attribuire la causa confronta dati di switch, DHCP, ARP, DNS, autenticazione e controller wireless. Segmentazione, accesso autenticato, gestione protetta e avvisi riducono l’esposizione. Assegna a ogni controllo una prova e un responsabile.

### Classificare le segnalazioni per impatto (obiettivo 4.2)

Scegli una risposta per ogni segnalazione fittizia. Considera ogni causa un’ipotesi fino a conferma.

| Segnalazione | Impatto e prima verifica difensiva |
|---|---|
| Il servizio non risponde durante un picco di richieste. | La **negazione del servizio (DoS)** riduce la disponibilità. Un attacco distribuito (DDoS) coinvolge più fonti. Confronta traffico a monte, carico del server e domanda prevista prima di classificare il picco come attacco. |
| Più utenti ricevono un avviso inatteso sul certificato dopo il collegamento Wi-Fi. | Un **attacco con intermediario** minaccia riservatezza o integrità osservando o alterando il traffico. Interrompi le sessioni coinvolte. Verifica certificato previsto, inventario degli AP gestiti e modifiche autorizzate al proxy. |
| Un risolutore restituisce un indirizzo inatteso a più client. | La **falsificazione DNS** fornisce una risposta falsa. L’**avvelenamento della cache** conserva dati errati per le richieste successive. Confronta record autoritativi fidati, TTL e registri del risolutore. |
| Dopo un messaggio di accesso ingannevole compare un avviso sul dispositivo. | Il **phishing** spinge a rivelare dati o approvare azioni. Il **malware** è software dannoso. Conserva messaggio e prove del dispositivo, segui la procedura di contenimento e cerca sintomi analoghi altrove. |
| Un visitatore segue un dipendente oltre una porta controllata senza esibire il tesserino. | L’**ingresso al seguito** elude il controllo individuale. Avvisa la sicurezza fisica e conserva i registri degli accessi. |

### Distinguere due guasti nell’assegnazione di indirizzi (obiettivo 4.2)

Un **server DHCP abusivo** rilascia concessioni senza autorizzazione. Un client potrebbe ricevere un indirizzo funzionante con gateway o risolutore inatteso. Confronta origine e opzioni della concessione con l’inventario DHCP autorizzato. Conserva le prove e segnala la discrepanza. Se l’intervallo è esaurito, il server legittimo non ha indirizzi liberi per nuovi client. Controlla le concessioni disponibili prima di attribuire il disservizio a un server abusivo.

### Individuare un presupposto errato sull’inoltro (obiettivo 4.2)

Con l’**inondazione di MAC**, uno switch con tabella piena rischia di non apprendere nuove destinazioni. Secondo le regole dello switch, il traffico unicast sconosciuto raggiunge altre porte della VLAN. L’**avvelenamento ARP** lascia invece un’associazione errata con un vicino sull’host. Confronta gli eventi di apprendimento dello switch con la voce del gateway sull’host interessato. Un’associazione inattesa rischia di deviare le consegne o interrompere la connessione. Prima di inoltrare la segnalazione verifica i registri delle commutazioni autorizzate.

## Passaggi successivi

Prosegui con [Metodi di rilevamento e prevenzione (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) oppure torna al [corso Network+](/network-plus-start/).

## Laboratorio progressivo, tappa 10: sicurezza delle reti senza fili {#laboratorio-progressivo-tappa-10-sicurezza-wireless}

Estendi la [topologia condivisa del corso](/network-plus-start/#laboratorio-progressivo-n10-009) in una copia isolata del simulatore. Salva lo stato iniziale come `10-before`.

Configura e verifica. Prepara un diagramma, una configurazione, una cattura, un log, un ticket o un verbale di prova. Includi WPA2, WPA3, PSK, 802.1X, certificati EAP, trame protette, segmentazione degli ospiti e dei dispositivi IoT, isolamento e rotazione delle chiavi. Collega ogni scelta a R1, R2, SW1, SW2, AP1, SRV1 o a un dispositivo della topologia. Registra i risultati attesi e quelli osservati.

### Introdurre un guasto e ripristinare il servizio

Sposta IOT1 nella VLAN del personale oppure usa una chiave di prova debole. Ripristina la segmentazione e rimuovi la credenziale di prova.

### Consegna e criterio di superamento

Consegna `10-network-plus-course-wireless-security-iot-access.md` indicando scopo, nodi interessati, rischio, procedura per annullare la modifica e riscontri dello stato iniziale, del guasto, del ripristino e della rimozione delle modifiche di prova.

Superato. Il documento copre tutti i temi, sostiene la diagnosi con dati, dimostra il ripristino del servizio e conferma la rimozione delle modifiche di prova.

[Tappa precedente](/network-plus/network-plus-course-wireless-standards-technologies/) | [Tappa successiva (in inglese)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Procedura ripetibile ed esempio compilato

Usa AP1 e AP2 per la segmentazione con WPA2-PSK. Verifica la connessione da LAP1 a SRV1 e da IOT1 al servizio DNS necessario. Impedisci l’accesso alle altre destinazioni IoT con un’ACL su R1. Registra un flusso consentito e uno bloccato. Gli access point integrati in Packet Tracer non riproducono l’intera catena di certificati di EAP aziendale. Usa il risultato atteso fornito: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Indica che proviene da una trascrizione di esempio.

### Riferimento principale

- [Obiettivi dell’esame CompTIA Network+ N10-009, versione 4.0](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Obiettivi attuali di N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
