---
title: "Cosa succederebbe se RSA venisse violato oggi?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Scopri cosa esporrebbe una violazione pratica di RSA, quali sessioni TLS manterrebbero la riservatezza e come ripristinare certificati, token e sistemi di firma."
genre: ["Crittografia", "Risposta agli incidenti"]
tags: ["RSA", "compromissione di chiavi crittografiche", "TLS", "forward secrecy", "PKI", "firma del codice", "agilità crittografica"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Un componente ceramico fratturato su una scheda elettronica scura con piste blu e ambra."
coverCaption: ""
---

Se qualcuno dimostrasse un metodo affidabile e accessibile per recuperare chiavi private RSA dalle normali chiavi pubbliche, due aspetti richiederebbero attenzione immediata. **I dati registrati e protetti con il trasporto di chiavi RSA potrebbero diventare leggibili. I sistemi che si affidano alle firme RSA potrebbero accettare identità, token o aggiornamenti contraffatti.** Le sessioni TLS precedenti che usavano Diffie-Hellman effimero manterrebbero la riservatezza contro il solo recupero delle chiavi RSA, supponendo che lo scambio resti sicuro e che i segreti di sessione siano rimasti privati. [RFC 10015, trasporto di chiavi TLS obsoleto](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Questo è un incidente ipotetico. Nella valutazione del 3 dicembre 2026, il BSI tedesco non ha rilevato una minaccia immediata e diffusa per la crittografia normalmente distribuita, sulla base delle informazioni disponibili. La risposta qui descritta presuppone un metodo verificato in modo indipendente per recuperare chiavi private RSA a un costo rilevante per i sistemi interessati. Per capire come un computer quantistico potrebbe arrivare a questo punto, leggi la [guida alla migrazione post-quantistica](/articles/post-quantum-cryptography-rsa-migration/). [Valutazione del BSI tedesco, dicembre 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## Che cosa costituirebbe una violazione di RSA?

La prima decisione riguarda **quali chiavi e operazioni sono compromesse dal risultato**. Una chiave pubblica RSA contiene il modulo. Fattorizzare un modulo generato correttamente a un costo pratico permetterebbe di ricostruire le capacità della chiave privata, con effetti sulla cifratura RSA e sulle firme RSA per le dimensioni di chiave coinvolte. Un difetto in una libreria che gestisce una modalità di cifratura avrebbe una portata più limitata. La fuga di una chiave privata indica i sistemi che condividono quella chiave e la fiducia che essa delega. [RFC 8017, cifratura e firme RSA](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 Parte 1, compromissione delle chiavi](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Risultato segnalato | Cosa accertare prima di agire | Prima risposta |
|---|---|---|
| Esposizione di una chiave privata | Dove vengono riutilizzate la stessa chiave e la relativa fiducia | Sostituisci la chiave e rimuovi la fiducia interessata |
| Difetto nella libreria o nel padding | Quali versioni, operazioni e configurazioni sono esposte | Applica la correzione, disabilita la modalità interessata e valuta l'esposizione della chiave |
| Recupero pratico di chiavi private RSA | Quali dimensioni e distribuzioni comuni di chiavi sono interessate e quale costo è previsto per ciascuna chiave | Pianifica la rimozione delle dipendenze RSA interessate dai prodotti |

Un'ora per chiave resta rilevante per un'autorità di certificazione, un emittente di token o un sistema che firma aggiornamenti. Una sola chiave fidata potrebbe coprire migliaia di sistemi. Lo stesso costo ha un effetto diverso su chiavi generate in modo indipendente e distribuite tra servizi non correlati. Prima di considerare una dimostrazione come misura di un'esposizione su larga scala, chiedi **quante risorse servono per chiave, il tasso di insuccesso e le prove di riproduzione indipendente**. Cambiare il padding o l'hash non risolve la compromissione di una chiave privata RSA recuperata. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Linee guida NIST sulla gestione delle chiavi](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Quale traffico passato diventerebbe leggibile?

### Trasporto di chiavi RSA nel TLS precedente

Nel TLS legacy con scambio di chiavi `TLS_RSA_*`, il client cifra il segreto premaster con la chiave pubblica RSA del server. Se qualcuno avesse registrato l'intero handshake e il traffico cifrato, il successivo recupero della chiave privata RSA esporrebbe i dati usati per derivare le chiavi di traffico. La cifratura dei dati potrebbe essere stata AES-256. La vulnerabilità dipende dal modo in cui la sessione ha ottenuto la chiave AES. **Sostituire oggi il certificato del server lascerebbe esposte le registrazioni precedenti.** RFC 10015 depreca il trasporto di chiavi RSA in TLS 1.2 e DTLS 1.2. [RFC 10015, trasporto di chiavi RSA](https://www.rfc-editor.org/rfc/rfc10015.html)

### Diffie-Hellman effimero con autenticazione RSA

In una connessione TLS 1.2 `ECDHE_RSA`, il Diffie-Hellman effimero su curva ellittica stabilisce il segreto condiviso e RSA autentica lo scambio. Anche TLS 1.3 supporta le firme RSA per l'autenticazione, mentre i suoi handshake completi con chiave pubblica usano uno scambio di chiavi separato. Il solo recupero della chiave di firma RSA non permetterebbe di ricavare il segreto effimero dalla registrazione. **Le connessioni future sarebbero esposte all'impersonificazione se i client continuassero a fidarsi dell'autenticazione compromessa.** Un aggressore avrebbe anche bisogno di un modo per presentarsi a quei client come endpoint legittimo. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, autenticazione e forward secrecy](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Due percorsi TLS. Il trasporto di chiavi RSA espone il traffico registrato dopo il recupero della chiave del server. Il Diffie-Hellman effimero protegge il traffico passato dal solo recupero RSA, mentre le sessioni future autenticate con RSA sono esposte all'impersonificazione." caption="Confronta lo scambio di chiavi e l'autenticazione per ogni connessione registrata." >}}

Questa distinzione riguarda una **violazione limitata a RSA**. Un sistema quantistico in grado di eseguire l'algoritmo di Shor su scala sufficiente minaccerebbe anche i logaritmi discreti usati dal Diffie-Hellman tradizionale e dalle curve ellittiche. Valuta le sessioni riprese e i dati anticipati separatamente dagli handshake completi, perché le proprietà di scambio delle chiavi sono diverse. Una sessione con scambio di chiavi ibrido ML-KEM ha una dipendenza diversa per la riservatezza, mentre la catena di certificati e le firme dell'handshake richiedono comunque una valutazione separata. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, ripresa e dati anticipati](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, gruppi TLS ibridi](https://www.rfc-editor.org/rfc/rfc10024.html)

### E-mail, backup ed esportazioni cifrate

I dati archiviati presentano una distinzione simile. Un archivio cifrato spesso contiene il testo cifrato AES e una copia della chiave dei dati incapsulata per ciascun destinatario. **Il recupero della chiave RSA di un destinatario metterebbe a rischio ogni vecchia copia accessibile incapsulata con quella chiave.** Controlla l'envelope o il record di gestione delle chiavi per identificare l'algoritmo di incapsulamento effettivo. S/MIME e CMS supportano diversi meccanismi, quindi il formato del file da solo non dimostra l'esposizione. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM in CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Se una terza parte possiede già la vecchia chiave incapsulata e il testo cifrato, incapsulare nuovamente la tua copia non le impedisce di decifrare la propria. Per i dati sotto il tuo controllo, usa nuove chiavi dati con un meccanismo di incapsulamento supportato e cifra di nuovo i dati se le chiavi esistenti potrebbero essere state esposte. Applica i requisiti di conservazione ad archivi, backup immutabili e prove di incidenti conservate. [NIST SP 800-57 Parte 1, recupero e compromissione delle chiavi](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Quali identità non sarebbero più affidabili?

### Siti web e autorità di certificazione

Inizia dal **percorso completo del certificato**. Una chiave RSA finale autentica un sito specifico o un insieme di nomi. Una chiave CA compromessa ha un impatto più ampio perché i client si fidano dei certificati emessi dall'autorità della CA, nel rispetto dei vincoli applicabili a nomi e policy. Un certificato finale con una chiave pubblica a curva ellittica potrebbe comunque dipendere da un'intermedia RSA o da un'ancora di fiducia. Controlla ogni chiave dell'emittente e la firma dell'handshake accettata dal client. [RFC 5280, convalida del percorso di certificazione](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, autenticazione dei certificati](https://www.rfc-editor.org/rfc/rfc9846.html)

Un'unica chiave finale compromessa richiede in genere una nuova chiave, la revoca e l'emissione di un certificato sostitutivo. **Una violazione dell'algoritmo su larga scala richiederebbe anche modifiche coordinate a ciò che i client e gli archivi attendibili accettano.** Un nuovo certificato con RSA interessato ripristinerebbe la dipendenza. Se la CA compromessa resta attendibile, sostituire soltanto il certificato legittimo del sito non impedisce ai client di accettare un altro certificato valido emesso da quella CA. Coordina le azioni sulla CA e sugli archivi attendibili, testa il percorso sostitutivo sui client effettivi e considera i sistemi con chiavi bloccate. [Requisiti di base TLS del CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Un client si fida di una radice RSA e di un'intermedia RSA. L'intermedia firma un certificato finale ECDSA, lasciando la connessione dipendente da RSA a livello dell'emittente." caption="L'algoritmo della chiave pubblica del certificato finale è una dipendenza. Controlla anche le chiavi dell'emittente e l'ancora di fiducia." >}}

### Token API e accesso amministrativo

Un'API che accetta `RS256` si fida delle firme RSA sulle dichiarazioni dei token. Se fosse possibile recuperare la chiave privata dell'emittente, un token contraffatto potrebbe superare la verifica della firma nei servizi che si fidano ancora della chiave pubblica corrispondente. **Una breve durata limita la validità di un token rubato.** Una chiave recuperata continua a produrre firme per nuovi token finché i servizi la accettano. Identifica ogni servizio che accetta l'emittente, interrompi quando necessario l'accettazione della chiave e dell'algoritmo di firma interessati e controlla le chiavi memorizzate nella cache da gateway API e applicazioni. [RFC 7518, algoritmi JOSE](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, buone pratiche JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

Anche SSH separa l'autenticazione di host e utenti dallo scambio di chiavi del trasporto. `rsa-sha2-256` e `rsa-sha2-512` usano chiavi RSA con funzioni hash più robuste rispetto al vecchio schema di firma `ssh-rsa`. Il recupero di una chiave RSA comprometterebbe anche queste firme. Controlla le chiavi host server attendibili, le chiavi utente e le autorità di certificazione SSH prima di dichiarare sicuro un ambiente. Fornisci ai client un modo verificato per apprendere le chiavi host sostitutive. [RFC 8332, firme RSA in SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, scambio di chiavi SSH](https://www.rfc-editor.org/rfc/rfc9142.html)

### Software, firmware e firme a lunga durata

Gli aggiornamenti software dipendono dalle chiavi riconosciute dai client. Se un dispositivo si fida di una chiave di firma radice RSA interessata, un nuovo firmatario sul server di build modifica la release successiva, ma lascia invariata la policy di verifica del dispositivo. Pianifica **in che modo i verificatori installati riceveranno una nuova ancora di fiducia e rifiuteranno le vecchie firme** prima di affidarti alla sostituzione. Se tutte le chiavi autorizzate per la transizione della fiducia sono compromesse, il ripristino potrebbe richiedere un canale indipendente di distribuzione o provisioning. [Specifica The Update Framework, chiavi radice e ripristino](https://theupdateframework.github.io/specification/latest/)

Per una release precedente, conserva artefatti noti e affidabili, hash, metadati firmati e registrazioni indipendenti. Un timestamp aiuta solo se la sua catena di fiducia e le prove dell'ora restano affidabili. Controlla l'origine del timestamp e la policy di convalida delle firme storiche. [RFC 3161, protocollo di timestamp](https://www.rfc-editor.org/rfc/rfc3161.html) · [Linee guida NIST sulla gestione delle chiavi](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Cosa dovrebbero fare per prima cosa i responsabili della risposta?

### 1. Conferma l'ambito e conserva le prove

Tratta la prima segnalazione come una pista d'indagine. Individua l'operazione interessata, l'intervallo delle dimensioni delle chiavi, le risorse necessarie, la dimostrazione e la valutazione indipendente. Tieni separate le informazioni confermate dall'organizzazione dalle domande ancora aperte. Conserva **metadati dell'handshake, catene di certificati, identificatori delle chiavi di firma, versioni degli archivi attendibili, artefatti verificati e log pertinenti**. Limita l'accesso alle prove in base alla policy di gestione degli incidenti. Le prove storiche servono a valutare l'esposizione della riservatezza, mentre le configurazioni attuali mostrano il rischio di impersonificazione. [NIST SP 800-61 Rev. 3, risposta agli incidenti](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Ordina il lavoro in base all'esposizione della fiducia e della riservatezza

| Dipendenza | Prove da raccogliere | Prima azione di contenimento |
|---|---|---|
| CA o autorità di firma RSA | Percorso attendibile, verificatori e chiavi delegate | Coordina revoca o rimozione della fiducia e stabilisci una sostituzione verificata |
| Firmatario di token RSA | ID delle chiavi di emittente e verificatori, algoritmi accettati, distribuzione delle chiavi | Smetti di accettare il firmatario interessato e ripristina un percorso di firma verificato |
| Trasporto legacy della chiave RSA in TLS | Sessioni negoziate per ogni collegamento di rete e ID storici delle chiavi interessate | Rimuovi il trasporto di chiavi RSA e valuta l'esposizione del traffico conservato |
| Chiave dati incapsulata con RSA | Copie di testo cifrato, chiavi dei destinatari e conservazione | Proteggi le copie accessibili e ruota il materiale di cifratura esposto |
| Firma di firmware o pacchetti | Ancore di fiducia dei dispositivi, policy di aggiornamento e meccanismo di ripristino | Verifica una transizione sicura della fiducia prima di riprendere il percorso di aggiornamento interessato |

Le priorità dipendono da **quale fiducia raggiunge il maggior numero di sistemi e quale perdita di riservatezza è più difficile da invertire**. Un provider di identità con scambio TLS ibrido richiede comunque una valutazione delle chiavi di firma dei token. Dai precedenza a un gateway obsoleto se i dati trasportati restano sensibili per anni. Registra il responsabile e le prove necessarie per chiudere ogni azione. [NIST SP 800-57 Parte 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Linee guida NIST sull'agilità crittografica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Sostituisci la fiducia e testa il risultato sui percorsi reali

Scegli le sostituzioni in base al problema confermato. Se un risultato classico riguarda RSA e un'analisi indipendente supporta gli algoritmi a curva ellittica, un'opzione esistente basata su curve ellittiche potrebbe contenere il rischio a breve termine per un'applicazione con peer compatibili. Se la minaccia raggiunge anche i logaritmi discreti, pianifica l'istituzione di chiavi post-quantistiche e l'autenticazione per ogni protocollo. **ML-KEM e ML-DSA hanno funzioni diverse.** Prima di imporre una sostituzione, conferma gruppi supportati, catena di certificati, modulo crittografico e servizio approvati quando richiesti, oltre al percorso di ripristino. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Testa sia il successo sia il fallimento. Verifica che la sostituzione funzioni con i client previsti, che le vecchie chiavi siano rifiutate, che la rotazione raggiunga i verificatori in cache e che i client non supportati ricevano un errore controllato. Testa separatamente il percorso browser-edge e quello edge-origin. Dopo l'aggiornamento, registra la policy configurata insieme all'algoritmo negoziato o accettato da ogni client o servizio testato. [Linee guida NIST sull'agilità crittografica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Scenario di incidente guidato

Un'azienda individua tre dipendenze RSA nel servizio di benefit. Il sito rivolto ai clienti ha un certificato RSA TLS 1.3 e le sessioni complete esaminate usavano ECDHE effimero. Un gateway precedente accettava il trasporto statico RSA per il flusso dati di un partner. I gateway API della stessa azienda accettano token da un emittente RSA. Supponi che sia stato confermato il recupero pratico della chiave RSA e che non siano trapelati segreti di sessione.

1. **I responsabili delle identità** sostituiscono il firmatario dei token e rimuovono la vecchia chiave da ogni verificatore. In un ambiente controllato testano il rifiuto di un token interno firmato con la chiave ritirata.
2. **I responsabili del sito web** sostituiscono la fiducia nel certificato interessato e verificano le catene risultanti e gli algoritmi dell'handshake sui client supportati. Le sessioni ECDHE registrate restano fuori dalla valutazione della decifratura storica basata sul solo recupero RSA.
3. **I responsabili dei dati** identificano periodi e chiavi usati dal flusso legacy del partner. Disabilitano il vecchio scambio e valutano quali trasferimenti già registrati esporrebbero dati sensibili.

Tutte e tre le dipendenze coinvolgono RSA, ma le prove necessarie per chiuderle sono diverse. Un team verifica **il rifiuto della chiave dell'emittente**, un altro verifica **il percorso di autenticazione attivo** e il terzo registra **l'esposizione storica**. Tieni separate queste conclusioni nel registro dell'incidente. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Cosa significa per te

Se usi un servizio interessato, segui l'avviso verificato e applica gli aggiornamenti di browser, sistema operativo e applicazione tramite canali di distribuzione attendibili. Se il servizio conferma l'esposizione delle credenziali, cambiale tramite la procedura di recupero verificata. Se ricevi messaggi contraddittori su un aggiornamento di sicurezza urgente, contatta il fornitore o il servizio tramite un canale noto prima di agire.

Se gestisci un servizio, scegli una transazione critica e annota **ogni chiave che stabilisce la segretezza, autentica la connessione, firma l'identità o verifica un aggiornamento software**. Registra chi controlla ogni verificatore e come riceve una sostituzione. Testa la modifica mentre disponi di un percorso di aggiornamento attendibile. La preparazione più utile consiste nelle prove che il sistema accetterà la nuova fiducia e rifiuterà la vecchia. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Linee guida NIST sull'agilità crittografica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Riferimenti

- [RFC 8017, specifiche della crittografia RSA](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, deprecazione degli scambi di chiave obsoleti TLS 1.2 e DTLS 1.2](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, profilo Internet per certificati X.509 e CRL](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 Parte 1 Rev. 5, gestione delle chiavi](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, raccomandazioni per la risposta agli incidenti](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, guida alla transizione post-quantistica](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, considerazioni sull'agilità crittografica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
