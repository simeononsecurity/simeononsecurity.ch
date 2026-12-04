---
title: "Crittografia post-quantistica e RSA: cosa migrare e cosa blocca ancora la distribuzione"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Confronta i rischi quantistici per RSA e AES, esamina le stime di attacco a RSA-2048 e pianifica una migrazione post-quantistica tenendo conto di TLS, del supporto dei fornitori e di FIPS 140-3."
genre: ["Crittografia", "Sicurezza informatica"]
tags: ["crittografia post-quantistica", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "migrazione crittografica"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Illustrazione editoriale di un anello e di un reticolo di punti collegati accanto a un package a semiconduttori"
coverCaption: ""
---

La **crittografia post-quantistica (PQC)** sostituisce gli algoritmi a chiave pubblica la cui matematica verrebbe compromessa da un computer quantistico sufficientemente capace. Il miglioramento della sicurezza deriva dal cambiamento del problema difficile. RSA si basa sulla difficoltà di scomporre un intero grande in fattori. **ML-KEM**, lo standard NIST per la negoziazione post-quantistica delle chiavi, si basa su un problema reticolare per il quale non è noto alcun attacco pratico ai parametri standardizzati. La moderna crittografia simmetrica, come AES, ha una funzione diversa e resta parte del progetto. [Panoramica NIST sulla crittografia post-quantistica](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [Roadmap di transizione NIST](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 è vulnerabile in teoria. Al 3 dicembre 2026, non esiste una compromissione verificata pubblicamente di un modulo RSA-2048 generato correttamente.** L'algoritmo quantistico esiste. Le dimostrazioni pubbliche dell'hardware sono ancora lontane dai calcoli con correzione degli errori necessari per un attacco completo. La ricerca assistita dall'AI ha ridotto alcune stime del lavoro necessario. Questi progressi meritano attenzione anche prima che esista l'hardware adatto. [Roadmap di transizione NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Valutazione BSI di dicembre 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Ricerca sui circuiti RSA-2048 assistita dall'AI](https://arxiv.org/abs/2611.31158)

Inizia dalle **connessioni che trasportano informazioni che vale la pena rubare oggi e decifrare in seguito**. Aggiorna la negoziazione delle chiavi su ogni tratto di rete pertinente, quindi migra autenticazione e firma lungo percorsi distinti. Per alcune distribuzioni esistono già standard e supporto software. Il problema emerge quando un'applicazione nasconde l'impostazione, un peer non riesce a negoziare il gruppo o il **modulo FIPS 140-3** richiesto non dispone di un servizio approvato per l'operazione.

## Punti chiave

- **RSA e curve ellittiche condividono una vulnerabilità quantistica.** Chiavi RSA più grandi aumentano il margine di sicurezza classico, ma mantengono il problema della fattorizzazione. L'algoritmo di Shor si applica anche ai problemi del logaritmo discreto alla base dei comuni schemi Diffie-Hellman e a curve ellittiche.
- **Una futura compromissione di RSA-2048 richiederebbe comunque tempo.** Le stime pubblicate per alcune macchine ipotetiche variano da ore a giorni, con grandi differenze nelle architetture e nelle risorse ipotizzate. AES affronta una minaccia quantistica diversa: un'accelerazione generica della ricerca delle chiavi.
- **Una connessione sicura svolge più funzioni crittografiche.** Una connessione TLS potrebbe usare la negoziazione ibrida delle chiavi ML-KEM, un certificato RSA o ECDSA e AES-GCM per i dati in transito. Ogni scelta risponde a una diversa domanda di sicurezza.
- **FIPS 203 e FIPS 140-3 rispondono a domande diverse.** Il primo definisce ML-KEM. Il secondo copre i requisiti di convalida di uno specifico modulo crittografico. Verifica l'operazione approvata nella versione, piattaforma e modalità esatte che stai valutando.
- **Usa le prove della negoziazione.** Una nota di rilascio che dichiara il supporto PQC in un browser, bilanciatore, VPN, applicazione o server dice poco su una sessione finché non controlli entrambi gli endpoint e l'algoritmo selezionato.
- **Proteggi subito i rapporti di fiducia di lunga durata.** I dati riservati sono una priorità a breve termine perché le copie intercettate rimangono disponibili. Pianifica in anticipo anche firmware, radici dei certificati e firma degli artefatti, perché sostituire le chiavi di verifica richiede tempo.

## Perché la crittografia post-quantistica è più forte di RSA?

### Cambia il problema difficile

RSA usa un modulo ottenuto moltiplicando grandi numeri primi. I computer classici non dispongono di un metodo generale pratico per fattorizzare un modulo RSA generato correttamente e di dimensioni consigliate. Un **computer quantistico rilevante per la crittoanalisi**, a volte abbreviato CRQC, avrebbe risorse quantistiche affidabili sufficienti per eseguire l'algoritmo di Shor con parametri crittografici reali. L'algoritmo di Shor risolve la fattorizzazione degli interi e i logaritmi discreti in tempo polinomiale nel modello quantistico pertinente. [NIST IR 8547, algoritmi vulnerabili ai computer quantistici](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Passare da RSA-2048 a **RSA-3072** migliora il margine classico. Le linee guida NIST sulla gestione delle chiavi associano a queste dimensioni del modulo circa 112 e 128 bit di forza di sicurezza classica, rispettivamente. Nessuna delle due modifiche sostituisce l'ipotesi della fattorizzazione. **ECDH, ECDSA ed EdDSA** usano curve ellittiche con chiavi pubbliche molto più piccole, ma l'algoritmo di Shor si applica anche al problema del logaritmo discreto sottostante. [Linee guida NIST per la gestione delle chiavi](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** cambia il problema sottostante in Module Learning With Errors. Un modo utile di leggere il nome è immaginare un grande insieme di equazioni strutturate con piccoli errori aggiunti. Recuperare le informazioni nascoste dai dati pubblici richiede di risolvere un problema diverso dalla fattorizzazione di RSA o dal calcolo di un logaritmo discreto su una curva ellittica. Anche **ML-DSA** si basa su reticoli strutturati, ma svolge un compito crittografico diverso. **SLH-DSA** costruisce firme usando funzioni hash e fornisce un'alternativa approvata per la firma appartenente a una famiglia matematica diversa. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Cosa hanno dimostrato i processori quantistici odierni

Un **qubit fisico** è un elemento hardware soggetto a rumore. Un **qubit logico** codifica l'informazione quantistica su più qubit fisici, in modo che la macchina rilevi e corregga gli errori durante il calcolo. La misura rilevante è il numero di operazioni logiche affidabili che la macchina mantiene in un calcolo esteso. Il conteggio grezzo dei qubit non considera tassi di errore, operazioni supportate e tempo necessario per completare un circuito. [Ricerca NIST sul calcolo tollerante ai guasti con atomi neutri](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

Nel dicembre 2026, i ricercatori di Quantinuum hanno riferito **decodifica degli errori in tempo reale e operazioni logiche universali** su Helios usando un codice che codifica otto qubit logici in 30 qubit fisici. L'esperimento dimostra un metodo per correggere gli errori durante operazioni utili su un piccolo blocco codificato. Un'esecuzione completa di Shor richiederebbe un sistema molto più grande, capace di mantenere le operazioni logiche e la correzione degli errori necessarie per l'intero calcolo. Gli esperimenti con interi piccoli o circuiti con risultati noti non dimostrano questa capacità. [Rapporto hardware Quantinuum](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Articolo sperimentale](https://arxiv.org/abs/2612.02257)

### Quanto tempo richiederebbe un attacco quantistico a RSA-2048?

**Il tempo polinomiale descrive come il lavoro scala con la dimensione dell'input.** Per una specifica dimensione della chiave, la macchina deve comunque eseguire un circuito molto grande. Il tempo dipende dalla velocità di correzione degli errori, esecuzione delle operazioni logiche e risposta alle misurazioni. Hardware aggiuntivo consente a un progetto di svolgere parte del lavoro in parallelo. Progetti diversi producono stime diverse per la stessa dimensione della chiave. [Articolo di Shor sulla fattorizzazione](https://arxiv.org/abs/quant-ph/9508027) · [Stima delle risorse Google per RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Stima pubblicata per un modulo RSA-2048 | Qubit fisici modellati | Tempo di esecuzione previsto |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Meno di 1 milione di qubit rumorosi | Meno di una settimana |
| Pappalardo e colleghi, 2026, progetto compatto con cat qubit | Circa 23.000 cat qubit | 3,14 giorni |
| Pappalardo e colleghi, 2026, progetto più veloce con cat qubit | Circa 611.000 cat qubit | 1,25 ore |

Sono **stime delle risorse per macchine proposte**. Entrambi gli studi ipotizzano un ciclo di correzione degli errori di 1 microsecondo e una reazione del controllo di 10 microsecondi. Gidney usa un codice di superficie e un tasso di errore dei gate dello 0,1%. Le configurazioni citate dei cat qubit ipotizzano una probabilità di inversione di fase a livello di circuito dello 0,05% e nessuna inversione di bit. I conteggi grezzi dei qubit nei diversi progetti non misurano capacità equivalenti. Le stime indicano quanto potrebbe durare un'esecuzione quando esisterà l'hardware adatto. Non forniscono una data per la sua disponibilità. [Stima delle risorse Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Stime delle risorse per i cat qubit](https://arxiv.org/abs/2610.37839v2)

**Un'esecuzione riuscita prende di mira un modulo.** Recuperare la chiave privata di un certificato RSA riutilizzato avrebbe effetto su ogni sistema che usa la stessa chiave. Le altre chiavi generate in modo indipendente richiederebbero attacchi separati; inoltre, le precedenti sessioni TLS con forward secrecy si basano sui propri scambi effimeri. Tieni presente questa distinzione quando inventari le chiavi di certificato condivise e il vecchio trasporto delle chiavi RSA. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Perché AES resta nello stack

**AES** protegge grandi volumi di dati usando una chiave segreta condivisa dalle due parti. Shor sfrutta la fattorizzazione e i logaritmi discreti, la matematica alla base dei tradizionali schemi a chiave pubblica. Per AES, la minaccia quantistica generica è **l'algoritmo di Grover**, che in una ricerca idealizzata delle chiavi riduce il numero di tentativi da circa `2^k` a `2^(k/2)` per una chiave di `k` bit. È un'accelerazione quadratica. Il costo di ricerca continua a crescere esponenzialmente con la lunghezza della chiave. [Standard AES NIST](https://csrc.nist.gov/pubs/fips/197/final) · [FAQ NIST PQC sull'algoritmo di Grover](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Cifrario simmetrico | Ricerca esaustiva classica, ordine dei tentativi | Ricerca idealizzata di Grover, ordine delle query |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

La colonna destra conta **query quantistiche idealizzate** ipotizzando una chiave scelta casualmente e abbastanza testo in chiaro e cifrato noti da identificarla. Per stimare il tempo trascorso, considera un circuito AES reversibile e molte iterazioni sequenziali con correzione degli errori. NIST osserva anche che parallelizzare grandi ricerche riduce il vantaggio di Grover rispetto a una ricerca classica parallela. AES-256 offre un margine maggiore nella ricerca della chiave quando il tuo profilo lo supporta o lo richiede. [FAQ NIST PQC sulla ricerca quantistica pratica](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Esempio:** un archivio cifrato con AES-256 dipende comunque da come il servizio protegge la chiave AES. Se l'archivio include una chiave avvolta con RSA, una futura compromissione di RSA potrebbe esporla e consentire la normale decifratura AES. Mantieni il cifrario dei dati e assegna priorità alla **negoziazione o all'avvolgimento della chiave** vulnerabile su ciascun percorso. [NIST SP 800-56B Rev. 2, trasporto delle chiavi RSA](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Funzione crittografica | Esempio attuale | Migrazione post-quantistica |
|---|---|---|
| **Stabilire chiavi di sessione** | ECDHE, DH classico o trasporto delle chiavi RSA nei sistemi meno recenti | Usa un protocollo verificato che supporti ML-KEM o la negoziazione ibrida delle chiavi |
| **Dimostrare identità o origine** | Firme RSA-PSS, ECDSA o EdDSA | Pianifica firma e verifica compatibili con ML-DSA o SLH-DSA |
| **Cifrare traffico o file** | AES con una modalità adatta, per esempio AES-GCM per TLS | Mantieni una crittografia simmetrica appropriata e proteggi le modalità di negoziazione e archiviazione delle chiavi |

*Prima il modello di minaccia. Prima di scegliere un sostituto, identifica l'operazione a chiave pubblica che protegge i dati o la decisione di fiducia.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagramma che mostra la negoziazione delle chiavi e la verifica dell'identità come operazioni separate prima che AES protegga i dati dell'applicazione" >}}

## Perché migrare prima che sia pronto un computer quantistico?

### Raccogliere ora, decifrare in seguito

Una terza parte che oggi registra scambi cifrati ottiene **una copia del testo cifrato e dei dati pubblici dell'handshake**. Se le parti hanno usato solo la negoziazione tradizionale delle chiavi a chiave pubblica, un futuro attacco quantistico all'handshake registrato metterebbe a rischio il traffico sottostante. Anche ECDHE effimero, che fornisce forward secrecy contro la successiva compromissione di una chiave di firma a lungo termine, dipende ancora dalla sicurezza dello scambio effimero registrato sulla rete. Un **handshake ibrido post-quantistico** supportato affronta questa specifica esposizione sul tratto in cui entrambi i peer lo negoziano. [Roadmap di transizione NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Esempio illustrativo:** un'organizzazione di ricerca trasferisce risultati di esami e documenti correlati nel 2026. I dati restano sensibili per **15 anni**, fino al 2041. Se acquisto, sostituzione, aggiornamenti e test di distribuzione richiedono **quattro anni**, la distribuzione termina nel 2030.

Confronta **la durata della riservatezza dei dati più il tempo necessario alla migrazione** con il tempo incerto che manca a un attacco pratico. Un lungo ciclo di acquisto e dati riservati a lungo rendono più utile iniziare prima. [NIST IR 8547, tempistiche della migrazione](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Dato o risorsa | Prima domanda da porre |
|---|---|
| **Cartelle cliniche o di ricerca** | Per quanto tempo una trasmissione registrata rivelerebbe ancora informazioni sensibili? |
| **Backup ed esportazioni** | Quale meccanismo a chiave pubblica protegge le chiavi AES dei dati archiviati e chi conserva le vecchie copie? |
| **Fiducia nel firmware e nell'avvio** | Per quanto tempo i dispositivi distribuiti accetteranno l'attuale chiave radice di firma e come riceveranno quella nuova? |
| **Contenuti pubblici di breve durata** | Quale sessione trasporta credenziali o traffico amministrativo autenticato insieme al materiale pubblico? |

### Le firme hanno una scadenza diversa

Una **chiave di firma** protegge integrità e origine. Quando un aggressore è in grado di recuperare o emulare l'operazione privata di firma dalla chiave pubblica, un verificatore vulnerabile potrebbe accettare un'immagine firmware o un certificato contraffatto. I dispositivi che resteranno in servizio per un decennio hanno bisogno di un metodo pratico per installare nuovi algoritmi di verifica e ancore di fiducia. Il firmware attualmente firmato merita attenzione anche quando non contiene dati privati. [Roadmap di transizione NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [Centro risorse NSA sulla crittografia post-quantistica](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Esempio svolto:** una flotta verifica il firmware con una chiave fissata nel primo stadio del bootloader. Installare un nuovo firmatario sul server di build cambia la firma successiva, ma la flotta ha ancora bisogno di un verificatore e di un'ancora di fiducia compatibili. Progetta e testa **l'aggiornamento del verificatore prima di disattivare il vecchio firmatario**. Conserva pacchetti di ripristino firmati e verifica il comportamento di downgrade, incluso ciò che accade se un dispositivo salta più cicli di aggiornamento.

{{< youtube id="TRp1TyHHvoI" title="L'AI ha appena violato la crittografia?" enable="true" >}}

## Gli standard NIST e cosa sostituisce ciascuno

**FIPS 203** specifica ML-KEM, un **meccanismo di incapsulamento delle chiavi** basato su reticoli modulari. Una parte usa la chiave pubblica di incapsulamento del peer per creare un testo cifrato e un segreto condiviso. Il peer recupera lo stesso segreto con la propria chiave privata di decapsulamento. Un protocollo autenticato deriva poi le chiavi di traffico dal materiale condiviso e usa la crittografia simmetrica per i dati dell'applicazione. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, raccomandazioni per i KEM](https://csrc.nist.gov/pubs/sp/800/227/final)

| Set di parametri ML-KEM | Chiave di incapsulamento | Testo cifrato |
|---|---:|---:|
| **ML-KEM-512** | 800 byte | 768 byte |
| **ML-KEM-768** | 1.184 byte | 1.088 byte |
| **ML-KEM-1024** | 1.568 byte | 1.568 byte |

*Tutti e tre i set producono un segreto condiviso di 32 byte. Nell'IR 8547 NIST raccomanda ML-KEM-768 come opzione predefinita generale. Segui il profilo indicato quando un contratto o una policy applicabile richiede un set diverso.* [FIPS 203, tabella 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** specifica ML-DSA per le firme. Un firmatario usa una chiave privata e pubblica una firma. Un verificatore usa la chiave pubblica per controllare i byte firmati. **FIPS 205** specifica SLH-DSA, che offre diversità basata su hash e firme più grandi. Scegli in base a policy, dimensione della firma, prestazioni di firma e verifica, modello di fiducia e disponibilità dell'implementazione. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| Set di parametri ML-DSA | Chiave pubblica | Firma |
|---|---:|---:|
| **ML-DSA-44** | 1.312 byte | 2.420 byte |
| **ML-DSA-65** | 1.952 byte | 3.309 byte |
| **ML-DSA-87** | 2.592 byte | 4.627 byte |

*Queste dimensioni riguardano chiavi e firme non codificate. Certificati e codifiche di protocollo aggiungono altri byte.* [FIPS 204, tabella 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, identificatori di certificato ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, identificatori di certificato SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)

La **diversità degli algoritmi** conta perché un nuovo risultato sui reticoli strutturati potrebbe influire su più di un membro della stessa famiglia di algoritmi distribuita. NIST ha selezionato **HQC**, un KEM basato sui codici, per standardizzarlo come futura alternativa a ML-KEM. La selezione annunciata è un passo verso uno standard. Per gli acquisti di produzione, usa gli standard pubblicati e le opzioni convalidate consentite dalla tua policy. [Selezione HQC di NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## TLS ibrido, SSH, VPN e supporto dei certificati

### Cosa protegge TLS ibrido

**RFC 10024** definisce tre gruppi ibridi di accordo delle chiavi per TLS 1.3. Il gruppo comunemente distribuito `X25519MLKEM768` combina Diffie-Hellman effimero X25519 e ML-KEM-768. TLS integra entrambi i segreti usando la costruzione descritta nella RFC 9954. La protezione prevista sopravvive al fallimento di un componente se l'altro resta sicuro e se protocollo e implementazione rispettano le proprie ipotesi. La policy di fallback ibrido richiede comunque test. Una connessione che seleziona solo X25519 non include il contributo di ML-KEM. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminologia ibrida](https://www.rfc-editor.org/rfc/rfc9794.html)

**La negoziazione delle chiavi e l'autenticazione sono separate.** Un servizio che usa un certificato basato su RSA beneficia comunque della negoziazione ibrida delle chiavi contro la registrazione passiva della sessione. Una firma di handshake o una catena di certificati classiche restano rilevanti nella valutazione di un futuro aggressore che interagisce con la connessione o impersona un server. Registra come campi separati il gruppo negoziato, la firma dell'handshake e la catena di certificati. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Grafico che confronta share X25519 da 32 byte con share X25519MLKEM768 da 1.216 byte per i client e 1.120 byte per i server" >}}

| Gruppo di scambio chiavi TLS | Share del client | Share del server |
|---|---:|---:|
| **X25519** | 32 byte | 32 byte |
| **X25519MLKEM768** | 1.216 byte | 1.120 byte |
| **SecP256r1MLKEM768** | 1.249 byte | 1.153 byte |
| **SecP384r1MLKEM1024** | 1.665 byte | 1.665 byte |

*Il confronto usa le lunghezze grezze dei payload delle share.* L'ibrido X25519 aggiunge **1.184 byte lato client** e **1.088 byte lato server** rispetto alla singola share X25519. Estensioni, ulteriori share offerte, catene di certificati e intestazioni di trasporto aggiungono altri costi. [Codifica delle share TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, dimensioni delle share ibride](https://www.rfc-editor.org/rfc/rfc10024.html)

### Dove si interrompe la distribuzione

**Dimensione della connessione e latenza** richiedono misurazioni separate. Un ClientHello più grande a volte si estende su più segmenti TCP. Con QUIC, la dimensione dell'hello interagisce con quella dei datagrammi UDP e con il limite di amplificazione del server prima della convalida dell'indirizzo. Proxy o dispositivi di ispezione meno recenti potrebbero gestire male messaggi più grandi o gruppi non familiari. Misura **tasso di successo, gruppo negoziato, latenza dell'handshake, tentativi e CPU** su collegamenti ordinari e limitati. Una share più grande non indica da sola né il costo dei round trip né il throughput sostenuto. [Trasporto QUIC, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS per QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Prova separatamente le **sessioni complete e riprese**, includendo 0-RTT se il servizio accetta dati anticipati. I dati anticipati usano chiavi derivate dalla chiave precondivisa prima che il server contribuisca con una share fresca. Un handshake completo con gruppo ibrido indica quale scambio ha protetto l'handshake completo. Verifica separatamente la modalità di ripresa quando definisci la copertura. [TLS 1.3, handshake completo, ripresa e 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** ha introdotto il supporto a ML-KEM, ML-DSA e SLH-DSA e ha cambiato il comportamento TLS predefinito per preferire i gruppi ibridi. Le note di rilascio di OpenSSL descrivono l'offerta predefinita di `X25519MLKEM768` e `X25519`. Un'applicazione potrebbe includere la propria libreria, fissare l'elenco dei gruppi, caricare un provider diverso o terminare le connessioni su un proxy. Verifica il risultato del servizio in esecuzione per connessioni rappresentative. [Note di rilascio OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Documentazione OpenSSL sui gruppi supportati](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**Il supporto del browser è solo metà di una distribuzione TLS.** Chrome 131 è passato dall'ibrido Kyber in bozza alla variante ML-KEM definitiva con un diverso identificatore di gruppo TLS. Il 3 dicembre 2026 Mozilla ha riferito protezione post-quantistica nel **52% degli handshake TLS avviati da Firefox** e ha indicato la limitata adozione lato server come vincolo. Misura la percentuale di sessioni che negoziano lo scambio ibrido delle chiavi sul tuo servizio. [Transizione di Chrome a ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Aggiornamento Mozilla sulla distribuzione post-quantistica](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** ha aggiunto `mlkem768x25519-sha256` e **10.0** ha impostato lo schema come scelta predefinita. Entrambi i peer devono comunque avere una configurazione compatibile. OpenSSH **10.1** avvisa per impostazione predefinita se lo scambio di chiavi selezionato manca di protezione post-quantistica. [Supporto post-quantistico OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, specifica informativa per lo scambio ibrido di chiavi SSH](https://www.rfc-editor.org/rfc/rfc10042.html)

Verifica separatamente l'**autenticazione host e utente SSH**. OpenSSH 10.6 ha abilitato l'algoritmo di firma ibrido `ssh-mldsa44-ed25519`, e 10.6p2 ne ha consentito l'uso come algoritmo di firma CA. Aggiornare solo lo scambio delle chiavi mantiene la configurazione di fiducia esistente per host e utenti. [Note di rilascio OpenSSH 10.6 e 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

Le **distribuzioni VPN** richiedono controlli distinti per il protocollo esatto e i peer. IKEv2 dispone di un framework per più scambi di chiavi e di un'altra estensione per combinare una chiave precondivisa post-quantistica. Le RFC descrivono le capacità del protocollo. Le opzioni offerte dalla VPN dipendono da gateway, client, provisioning, algoritmi selezionati, offload hardware e modulo crittografico specifico della piattaforma. [RFC 9370, più scambi di chiavi IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, chiavi precondivise post-quantistiche IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="La NSA ha appena emesso un avviso urgente sulla crittografia" enable="true" >}}

### Un endpoint dall'aspetto sicuro potrebbe nascondere un tratto classico

**Esempio:** un portale welfare negozia TLS ibrido da un browser al nodo edge di una CDN. La CDN termina la connessione del browser e ne apre una nuova verso l'origine del portale. Una registrazione della sessione edge-origine che usa solo ECDHE classico resta vulnerabile alla decifratura successiva se un aggressore ottiene le capacità quantistiche necessarie. Controlla le impostazioni del nodo edge e dell'origine, quindi includi il traffico verso il database, i backup e altri percorsi a valle quando necessario. [Impostazioni TLS dell'origine Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagramma con sessioni TLS separate tra browser ed edge e tra edge e origine, con negoziazione ibrida delle chiavi soltanto sulla prima" >}}

### Il supporto dei certificati richiede una migrazione distinta

Gli **identificatori di algoritmo X.509** consentono al software di codificare e riconoscere l'algoritmo di un certificato. RFC 9881 definisce gli identificatori ML-DSA, RFC 9909 copre SLH-DSA e RFC 9935 riguarda le chiavi ML-KEM usate per l'incapsulamento delle chiavi. Un identificatore pubblicato è solo un elemento. Politiche di emissione, archivi di fiducia, strumenti CA, parti che si affidano al certificato, controlli di revoca, infrastruttura di test e client con sistemi operativi meno recenti determinano il perimetro reale della distribuzione. Dimostra registrazione, rinnovo, revoca e ripristino sull'intera flotta reale prima di richiedere un nuovo profilo di certificato. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Perché la convalida FIPS 140-3 richiede più tempo del supporto software

**FIPS 203 è diventato definitivo nell'agosto 2024.** Il supporto della libreria, un certificato di convalida del modulo che copra l'implementazione e il supporto del prodotto in una configurazione approvata sono traguardi distinti. Se la policy li richiede tutti e tre, la data di distribuzione dipende dall'ultimo. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Prova | Cosa ti indica |
|---|---|
| **FIPS 203, 204 o 205** | L'algoritmo e i set di parametri standardizzati da NIST |
| **Programma di convalida degli algoritmi crittografici (CAVP)** | L'implementazione dell'algoritmo testata è conforme ai requisiti applicabili |
| **Certificato del modulo CMVP** | Un modulo crittografico definito ha soddisfatto i requisiti FIPS 140 nelle condizioni documentate |
| **Guida di configurazione del fornitore e prove a runtime** | La versione del prodotto si collega al modulo ed esegue l'operazione richiesta nella configurazione approvata |

I **confini del modulo** spiegano gran parte della differenza. Un laboratorio esamina un modulo specifico, compresi ruoli, servizi, gestione dei parametri di sicurezza sensibili, autotest e ambiente operativo. Il Cryptographic Module Validation Program esamina la documentazione del laboratorio. Un certificato potrebbe includere una riserva, coprire solo alcune versioni o elencare un servizio che l'applicazione non invoca mai. La **Security Policy** del modulo indica le condizioni di distribuzione, mentre la documentazione d'integrazione del fornitore dovrebbe spiegare come il prodotto le soddisfa. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [Manuale di gestione CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**L'identificatore del gruppo ibrido conta nella modalità approvata.** RFC 10024 colloca per primo il segreto condiviso ML-KEM in `X25519MLKEM768`. Per `SecP256r1MLKEM768` e `SecP384r1MLKEM1024`, il segreto ECDHE viene prima. La derivazione ibrida approvata descritta nella RFC richiede un'implementazione certificata per il primo schema. Controlla la security policy del modulo e gli eventuali requisiti aggiuntivi della tua organizzazione su entrambi i componenti. [RFC 10024, sezione 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Cosa mostrano le date pubbliche

**OpenSSL 3.5** ha distribuito il supporto PQC nell'aprile 2025. Il certificato NIST **OpenSSL FIPS Provider 3.5.9 n. 5586** riporta come data di convalida iniziale il **13 novembre 2026**, con servizi approvati ML-KEM, ML-DSA e SLH-DSA. Tra la prima versione della libreria e questo certificato del modulo sono trascorsi circa 19 mesi. Per attribuire l'intervallo occorrono prove separate sullo sviluppo del fornitore, sui test di laboratorio e sul tempo trascorso dalla domanda in revisione CMVP. [Annuncio del rilascio OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [Certificato CMVP n. 5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Policy di sicurezza del modulo](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

Il **Sansec HSM Cryptographic Module, certificato n. 5503**, riporta la data di convalida iniziale del **25 agosto 2026** ed elenca operazioni approvate per queste tre famiglie di algoritmi. Il problema degli acquisti consiste nel trovare un modulo convalidato che copra **l'operazione, l'integrazione e l'ambiente esatti** richiesti dal prodotto. Per esempio, un'operazione di firma approvata su un HSM richiede comunque un'autorità di certificazione compatibile e un supporto applicativo sufficiente. [Certificato CMVP n. 5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NIST ha usato un **programma di convalida transitoria a tempo limitato** per le domande meno recenti idonee, con scadenza del certificato dopo due anni e una procedura di follow-up definita. La scadenza iniziale per l'invio era prima del 1º gennaio 2024 e quella per la notifica prima del 1º ottobre 2024. Un nuovo modulo PQC nel 2026 richiede un percorso attuale secondo le regole CMVP applicabili. Chiedi ai fornitori il certificato o lo stato effettivo, l'ambito previsto e la piattaforma di destinazione. [Transizioni programmatiche CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Moduli in corso](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagramma che collega uno standard algoritmico, un'implementazione testata, il certificato di un modulo, l'integrazione del prodotto e una connessione di produzione negoziata" >}}

### Cosa chiedere a un fornitore prima di acquistare

1. **Identifica la build esatta.** Richiedi la build del prodotto, la versione del modulo crittografico, il numero di certificato e le piattaforme coperte dalla security policy.
2. **Verifica il servizio specifico.** Chiedi quali operazioni approvate coprono incapsulamento e decapsulamento ML-KEM, la negoziazione delle chiavi nel gruppo ibrido scelto o la firma e la verifica.
3. **Richiedi prove a runtime.** Chiedi come verificare la modalità approvata e il gruppo negoziato. Controlla entrambi gli endpoint e qualsiasi terminatore TLS intermedio.
4. **Esamina le riserve.** Conferma le restrizioni pertinenti su fonti di entropia, chiavi esterne, set di parametri, ambienti operativi approvati e aggiornamenti.
5. **Pianifica i ritardi.** Se la combinazione richiesta è ancora in corso, monitora la dipendenza di acquisto o distribuzione. In produzione usa una configurazione conforme e prepara i test di compatibilità dove la policy lo consente.

**Esempio:** un cliente soggetto a regolamentazione richiede FIPS 140-3 per un gateway. Il fornitore mostra un certificato per una build diversa del modulo e uno screenshot della negoziazione ibrida su una build di test. Chiedi il certificato e la security policy della **build di produzione fornita al cliente** e verifica il servizio ibrido effettivo nella modalità approvata.

## Cosa significano le scadenze governative a dicembre 2026

La versione **finale di NIST IR 8547** pianifica la dismissione dopo il **2030** di specifici schemi di firma e negoziazione delle chiavi vulnerabili ai computer quantistici e il divieto, secondo standard e linee guida NIST, dopo il **2035**. Il rapporto elenca obiettivi precedenti per i sistemi federali ad alta priorità. Considera queste date come termini di pianificazione e transizione degli standard. Non prevedono quando un attacco quantistico diventerà pratico. [NIST IR 8547 finale](https://csrc.nist.gov/pubs/ir/8547/final)

**Executive Order 14412 e OMB M-26-15** definiscono un percorso di migrazione federale statunitense più stretto. L'ordine esecutivo fissa il 31 dicembre **2030** per la negoziazione post-quantistica delle chiavi e il 31 dicembre **2031** per le firme digitali post-quantistiche sugli asset federali di alto valore e sui sistemi ad alto impatto. Il memorandum OMB attua la migrazione per i sistemi coperti ed esclude dal proprio ambito i sistemi di sicurezza nazionale. Prima di usare una data in un piano di acquisizione o bonifica, verifica quale autorità si applica. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

La sezione 6 dell'ordine incarica inoltre NIST di **rivedere i processi CMVP per accelerare la convalida** entro 180 giorni dal 22 giugno 2026. L'ordine di accelerare la convalida non elimina la dipendenza del progetto finché non sono disponibili il certificato del modulo e la configurazione del prodotto necessari. [Executive Order 14412, sezione 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

I **National Security Systems** seguono le linee guida applicabili di NSA e CNSS, inclusa CNSA 2.0 per gli usi coperti. Il **2 dicembre 2026**, NSA ha esortato proprietari, operatori e fornitori NSS ad accelerare immediatamente la migrazione. Le linee guida evidenziano inventari crittografici, dipendenze TLS e di fiducia, acquisti, prodotti convalidati e supporto per futuri cambiamenti degli algoritmi. Le altre organizzazioni dovrebbero stabilire le date in base a contratti, normative e durata dei dati. [Avviso NSA di dicembre 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [Centro risorse NSA PQC](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Giganti tecnologici e NSA lanciano un avviso urgente sulla crittografia" enable="true" >}}

## Cosa significa la ricerca recente per la sicurezza più ampia

### Cosa ha cambiato l'AI per la minaccia RSA

**L'AI aiuta già i ricercatori a cercare circuiti migliori.** Un preprint del novembre 2026 di Li e colleghi usa un LLM per cercare progetti migliori per l'aritmetica quantistica nell'algoritmo di Shor. Il gruppo riferisce un circuito RSA-2048 previsto con meno di un miliardo di operazioni Toffoli, un tipo di gate quantistico usato per stimare il costo del circuito. Il lavoro verifica componenti del progetto e stima il lavoro logico. Non riferisce di aver eseguito il circuito completo né di aver recuperato una vera chiave RSA-2048. [Li e colleghi, compilazione quantistica per RSA-2048](https://arxiv.org/abs/2611.31158)

**La ricerca assistita dall'AI potrebbe ridurre le risorse quantistiche richieste o aiutare a trovare una scorciatoia classica.** Il secondo risultato cambierebbe la minaccia anche senza un computer quantistico. Nella valutazione del 3 dicembre, il BSI tedesco non ha rilevato, in base alle informazioni disponibili, una minaccia immediata e diffusa alla crittografia normalmente distribuita. L'agenzia ha avvertito che i progressi della matematica assistita dall'AI potrebbero abbreviare gli attuali calendari di migrazione. Per una dichiarazione di compromissione RSA, cerca un modulo rappresentativo da 2.048 bit, fattori verificati in modo indipendente o una dimostrazione equivalente valida e un costo dichiarato. Le chiavi generate male e i casi di test ridotti rispondono a domande più limitate. [Valutazione del rischio BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

Lo stesso limite delle prove vale per altri primitivi. Nel luglio 2026 Anthropic ha riferito un attacco migliorato su **sette dei dieci round di AES-128**. AES-128 completo ne usa dieci. Separatamente, la NCSC britannica non ha rilevato una minaccia pratica per **ML-KEM o ML-DSA** standardizzati dovuta ai recenti studi teorici sui problemi reticolari e ha mantenuto le proprie indicazioni di migrazione. Prima di cambiare una decisione di produzione, controlla algoritmo interessato, parametri e modello di calcolo. [Ricerca Anthropic sugli attacchi a round ridotti di AES](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Valutazione NCSC britannica sulla ricerca post-quantistica](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### E se P fosse uguale a NP?

**P vs. NP è una questione aperta sul calcolo classico.** In termini generali, P contiene problemi decisionali risolvibili in tempo polinomiale. NP contiene problemi decisionali per i quali le soluzioni proposte si verificano in tempo polinomiale. Il problema decisionale della fattorizzazione chiede se un numero abbia un fattore non banale fino a un limite specificato. Un fattore proposto è facile da verificare tramite divisione. Un metodo efficiente per rispondere a queste domande sì/no consentirebbe anche di restringere i limiti fino a trovare un fattore. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Enunciato formale del problema di Stephen Cook](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Un risultato costruttivo e pratico che dimostrasse P = NP avrebbe conseguenze oltre RSA.** Una ricerca generale efficiente minaccerebbe anche altre ipotesi a chiave pubblica e le chiavi simmetriche, perché una chiave candidata è facile da verificare rispetto a testo in chiaro e testo cifrato noti. Il tempo polinomiale da solo non fornisce una durata pratica per le dimensioni dei parametri comuni. Una prova di P ≠ NP stabilirebbe una separazione nel caso peggiore e lascerebbe comunque spazio a una fattorizzazione efficiente o ad attacchi su problemi crittografici specifici. L'algoritmo di Shor mostra già perché la minaccia quantistica a RSA non richiede la soluzione di questa domanda classica. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich sulla complessità in crittografia](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Articolo originale di Shor](https://arxiv.org/abs/quant-ph/9508027)

**La sicurezza dipende da un inventario che attraversi i confini organizzativi.** Una transazione aziendale potrebbe passare da browser, gateway gestiti, SaaS di terze parti e archiviazione. Browser, servizi gestiti e apparati di rete seguono calendari di rilascio separati. Registra responsabile e prove a ogni confine e inserisci nei contratti con i fornitori le tappe per rinnovi e sostituzioni.

**L'agilità algoritmica richiede una definizione operativa.** Un elenco configurabile di algoritmi aiuta quando compare un nuovo primitivo. La flotta ha comunque bisogno di capacità, librerie, ancore di fiducia, monitoraggio e procedure di ripristino per cambiare in sicurezza. Definisci l'agilità come **capacità dimostrata di testare, distribuire, misurare e ripristinare un nuovo profilo approvato**. Mantieni i vecchi algoritmi soltanto dove la policy lo consente e documenta la data di dismissione delle eccezioni. Un flag di funzionalità senza prove di distribuzione è un segnale debole di preparazione. [Roadmap di transizione NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Centro risorse NSA PQC](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**La concentrazione crea urgenza senza richiedere una sostituzione affrettata.** La negoziazione ibrida delle chiavi riduce l'esposizione a una debolezza imprevista; approcci matematici indipendenti, come le firme basate su hash, offrono ai difensori più opzioni quando policy e vincoli di prodotto lo consentono. Cambiare più dipendenze di fiducia contemporaneamente aumenta il rischio di interruzione. Migra per percorso di rete e catena di verifica convalidati, assegnando la responsabilità per ogni eccezione. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="La crittografia bancaria non è stata violata! - Computerphile" enable="true" >}}

## Un piano di distribuzione con controlli misurabili

### 1. Inventaria le decisioni crittografiche

Registra **ogni endpoint, client, protocollo, libreria crittografica, catena di certificati, firmatario, archivio delle chiavi, confine del modulo e durata dei dati supportati**. Includi attività fuori dal traffico interattivo, come esportazioni batch, account di servizio, backup offline, onboarding dei dispositivi e disaster recovery. Identifica chi decide quale profilo crittografico usa ciascun percorso. Raccogli una baseline iniziale prima di cambiare le impostazioni predefinite. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15, linee guida per inventario e migrazione](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Prova la riservatezza ibrida su un percorso controllato

Scegli un servizio con **traffico sensibile di lunga durata ed endpoint che controlli**. Osserva se un client e un server rappresentativi negoziano il gruppo previsto, quindi verifica ogni tratto TLS. Aggiungi al test un client legacy, un collegamento limitato e un intermediario. Registra gruppo, tasso di successo, tempo p95 dell'handshake, errori e comportamento di ripristino. Specifica cosa hai misurato e con quali versioni software. Se necessario, testa separatamente la configurazione approvata. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Prova separatamente fiducia e firma

Elenca **firmatari e verificatori** di certificati, software, firmware, boot, repository di pacchetti e documenti firmati internamente. In un ambiente di staging prova le nuove firme su ogni verificatore previsto, compresi hardware meno recente e strumenti di ripristino offline. Definisci un piano di transizione per chiavi, ancore di fiducia e oggetti firmati storici. Per le firme hash stateful, segui i requisiti di gestione dello stato applicabili o usa un'alternativa approvata adatta al flusso di lavoro. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Definisci un piano di uscita dal software non supportato

Per ogni dipendenza priva di supporto, traccia **responsabile, tappa del fornitore, impatto sulla policy, dati interessati e data di sostituzione**. Assegna a ogni eccezione una scadenza e una motivazione misurabile per chiuderla. Un confine crittografico hardcoded in un prodotto con ancora anni di servizio è una priorità d'acquisto.

| Controllo della migrazione | Prove da raccogliere |
|---|---|
| **Interoperabilità** | Risultati dei test che mostrano il gruppo o la firma selezionati per ogni coppia di peer richiesta |
| **Prestazioni** | Successo delle connessioni, latenza p95, tentativi, CPU e comportamento del trasporto prima e dopo |
| **Conformità** | Certificato attivo esatto, security policy, servizio, ambiente operativo e risultato della modalità approvata |
| **Continuità della fiducia** | Comportamento verificato di registrazione, rinnovo, revoca, ripristino firmware e rollback |
| **Eccezioni legacy** | Responsabile nominato, profilo di fallback consentito, ambito e data di ritiro |

**Prossimo passo:** scegli il percorso di rete che trasporta i dati sensibili più longevi. Individua il gruppo attivo di negoziazione delle chiavi su ogni tratto. Se il percorso è ancora classico, determina se il primo ostacolo è un peer, un'impostazione del prodotto, un protocollo o un requisito di convalida. Pianifica in parallelo la migrazione di firma e ancore di fiducia. Prima di chiudere entrambi i piani servono prove dal sistema in esecuzione.

Per informazioni di base sull'hardware e sul modello di calcolo, leggi la [panoramica su computer quantistici e cybersecurity](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Riferimenti

### Standard NIST, convalida e policy di migrazione

- [FIPS 203, incapsulamento delle chiavi ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, firme digitali ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, firme digitali SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, requisiti di sicurezza per moduli crittografici](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, raccomandazioni per i meccanismi di incapsulamento delle chiavi](https://csrc.nist.gov/pubs/sp/800/227/final)
- [NIST IR 8547 finale, transizione agli standard di crittografia post-quantistica](https://csrc.nist.gov/pubs/ir/8547/final)
- [Ricerca NIST CMVP dei moduli convalidati](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, proteggere la nazione dagli attacchi crittografici avanzati](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, attuazione della migrazione alla crittografia post-quantistica](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Standard Internet

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, scambio ibrido delle chiavi in TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, gruppi TLS ibridi post-quantistici e tradizionali](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, scambio ibrido delle chiavi SSH ML-KEM e tradizionale](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA per X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA per X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM per X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Hardware quantistico e crittoanalisi

- [Algoritmi quantistici in tempo polinomiale di Shor per fattorizzazione e logaritmi discreti](https://arxiv.org/abs/quant-ph/9508027)
- [Stima di Gidney per la fattorizzazione di RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo e colleghi, stime delle risorse RSA-2048 con cat qubit](https://arxiv.org/abs/2610.37839v2)
- [Brown e colleghi, decodifica degli errori in tempo reale su un processore quantistico](https://arxiv.org/abs/2612.02257)
- [Li e colleghi, compilazione assistita dall'AI per la fattorizzazione di RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Altri video

- [L'AI ha appena violato la crittografia?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Giganti tecnologici e NSA lanciano un avviso URGENTE sulla crittografia: "NON IGNORARLO"](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [La NSA ha appena emesso un avviso urgente sulla crittografia…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [La crittografia bancaria non è stata violata! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
