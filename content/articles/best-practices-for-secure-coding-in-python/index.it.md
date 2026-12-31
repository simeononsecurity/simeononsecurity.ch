---
title: "Programmazione sicura in Python"
date: 2023-06-25
lastmod: 2026-12-31
toc: true
draft: false
description: "Pratiche di programmazione sicura in Python per ridurre le iniezioni SQL, il cross-site scripting e altre vulnerabilità delle applicazioni."
genre: ["Programmazione", "Sicurezza delle applicazioni", "Sviluppo Python", "Programmazione sicura", "Sviluppo web", "Analisi dei dati", "Intelligenza artificiale", "Sviluppo software", "Sicurezza informatica", "Linguaggi di programmazione"]
tags: ["programmazione sicura", "Python", "sicurezza delle applicazioni", "sviluppo web", "analisi dei dati", "intelligenza artificiale", "sviluppo software", "vulnerabilità di sicurezza", "iniezione SQL", "cross-site scripting", "buffer overflow", "violazioni dei dati", "attacchi informatici", "pratiche di programmazione sicura", "esperienza utente", "normative di settore", "autenticazione sicura", "autorizzazione sicura", "sicurezza delle password", "controllo degli accessi basato sui ruoli", "gestione delle sessioni", "verifica del codice", "test di sicurezza automatizzati", "aggiornamenti di sicurezza", "cultura della sicurezza", "linguaggi di programmazione", "sviluppo di applicazioni", "best practice di sicurezza informatica", "protezione dei dati"]
cover: "/img/cover/best-practices-for-secure-coding-in-python.webp"
coverAlt: "Uno sviluppatore software lavora a una postazione tecnologica avanzata, circondato da display olografici con codice Python e concetti di sicurezza. Colori vivaci su uno sfondo scuro sottolineano l’attenzione alla programmazione sicura."
coverCaption: "Proteggi il codice Python e metti al sicuro le applicazioni dalle minacce informatiche."
---
## Best practice per la programmazione sicura in Python: garantire una solida sicurezza delle applicazioni

Python è un **linguaggio di programmazione diffuso**, usato per **sviluppo web, analisi dei dati e intelligenza artificiale**. Con l’aumento della complessità e della diffusione delle applicazioni Python, devi dare priorità alla **sicurezza delle applicazioni**. Questo articolo presenta le **best practice per programmare in modo sicuro in Python** e ottenere una **solida sicurezza applicativa**.

### Perché la programmazione sicura in Python è importante

La **sicurezza delle applicazioni** protegge il software da accessi, modifiche, furti o distruzioni non autorizzati. Uno dei suoi aspetti più importanti è la **programmazione sicura**, cioè scrivere codice resistente a vulnerabilità note come **iniezione SQL**, **cross-site scripting (XSS)** e **buffer overflow**.

Python serve a sviluppare **applicazioni web**, **desktop** e **scientifiche**. Come qualsiasi altro linguaggio, è esposto a vulnerabilità se il codice non viene scritto in modo sicuro.

#### I rischi del codice non sicuro

Il codice non sicuro può causare **violazioni dei dati**, esposizione di informazioni sensibili, **perdite finanziarie** e **danni alla reputazione**. Gli aggressori sviluppano continuamente nuovi modi per sfruttare le vulnerabilità. Segui quindi pratiche di programmazione sicura per proteggere le applicazioni.

Una vulnerabilità frequente in Python è l’**iniezione SQL**. Un aggressore inserisce istruzioni SQL dannose nelle query al database di un’applicazione e potrebbe ottenere accesso a dati riservati. Anche il **cross-site scripting (XSS)** può essere sfruttato per sottrarre informazioni o svolgere altre attività dannose.

#### Vantaggi delle pratiche di programmazione sicura

Le **pratiche di programmazione sicura** riducono il rischio di **incidenti di sicurezza** e vulnerabilità che possono danneggiare seriamente un’organizzazione. Rendono le applicazioni meno esposte ad attacchi come **iniezione SQL** e **cross-site scripting**.

Migliorano anche **fiducia, credibilità ed esperienza utente**. Gli utenti si fidano più facilmente delle applicazioni che sanno essere sicure. Le applicazioni sicure proteggono i dati degli utenti e impediscono attività dannose.

Infine, le pratiche sicure aiutano le organizzazioni a rispettare **normative di settore** e **standard**. Molti settori impongono requisiti specifici per la sicurezza delle applicazioni. Adottare pratiche sicure aiuta a soddisfarli.

### Principi di programmazione sicura

I principi di programmazione sicura sono tecniche e linee guida che aiutano gli sviluppatori a scrivere codice sicuro. Proteggono da **attacchi informatici** che possono compromettere dati sensibili, causare perdite economiche e danneggiare la reputazione. Questi principi fondamentali riducono la vulnerabilità delle applicazioni.

#### Principio del privilegio minimo

Il **principio del privilegio minimo** stabilisce che il codice debba avere solo i permessi necessari per svolgere le sue funzioni. Così, anche se viene compromesso, i danni restano limitati e diminuisce la probabilità di un attacco riuscito.

Se un’applicazione deve leggere un file, concedile solo i permessi di lettura e non quelli di scrittura. Un aggressore che ne assume il controllo non potrà modificare il file e causare una violazione.

#### Difesa in profondità

Il principio della **difesa in profondità** prevede più livelli di meccanismi di sicurezza nell’applicazione. Se un livello fallisce, gli altri continuano a proteggere il sistema e riducono il rischio di un attacco riuscito.

Un’applicazione può combinare **firewall**, **sistemi di rilevamento delle intrusioni** e **controlli degli accessi**. Ogni livello aggiunge protezione e rende più difficile superare le difese.

#### Convalida e sanificazione degli input

La **validazione degli input** controlla tipo, lunghezza e valori ammessi prima dell’elaborazione. Applica anche le difese adatte alla destinazione. Usa parametri SQL, codifica l’output HTML secondo il contesto e passa elenchi di argomenti ai sottoprocessi. Consulta la [guida OWASP alla validazione degli input](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html).

In un modulo di pagamento, verifica formato e lunghezza previsti. Passa il valore come dato all’integrazione di pagamento e tieni i dati della carta fuori dai registri dell’applicazione.

#### Gestione sicura degli errori

La **gestione sicura degli errori** tratta errori ed eccezioni senza rivelare informazioni sensibili né creare altre vulnerabilità. Gli aggressori possono usare i messaggi di errore per individuare i punti deboli di un’applicazione.

Un messaggio che rivela lo schema del database, per esempio, fornisce informazioni utili a un aggressore e facilita un attacco. I messaggi devono aiutare l’utente a capire il problema senza esporre dettagli riservati.

Questi principi aiutano a creare applicazioni meno vulnerabili agli **attacchi informatici**. Tieni sempre presente la sicurezza durante la scrittura del codice e segui le best practice.

### Best practice di sicurezza specifiche per Python

I principi precedenti valgono per ogni linguaggio. Quando scrivi codice Python, considera anche queste pratiche specifiche.

#### Usare librerie e moduli sicuri

Uno dei vantaggi di Python è l’ampia scelta di librerie e moduli, ma non tutti sono sicuri. Usa **librerie** e **moduli di terze parti** solo da fonti affidabili e mantienili aggiornati.

Alcune librerie possono avere vulnerabilità non ancora scoperte. Segui gli avvisi di sicurezza relativi alle librerie che usi e adotta misure adeguate per ridurre i rischi.

#### Evitare le insidie di sicurezza più comuni in Python

I tipi dinamici di Python rendono importante verificare i valori in ingresso. Evita di interpolare gli input nell’SQL anche con una stringa f. Con il [collegamento dei parametri in sqlite3](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries), l’istruzione SQL e i valori vengono passati separatamente.

```python
from contextlib import closing
import sqlite3

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE contacts (name TEXT)")
    db.execute("INSERT INTO contacts VALUES (?)", ("O'Neil",))
    result = db.execute("SELECT name FROM contacts WHERE name = ?", ("O'Neil",))
    print(result.fetchone() == ("O'Neil",))
```

L’esempio stampa `True` per il cognome `O'Neil` senza eseguire l’escape dell’apostrofo a mano. Il database esiste solo in memoria. Se il valore manca, `fetchone()` restituisce `None`.

Evita `eval()` con input non attendibili. [ast.literal_eval()](https://docs.python.org/3/library/ast.html#ast.literal_eval) analizza solo valori letterali Python, ma alcuni input esauriscono memoria o stack. Per dati strutturati limita la dimensione prima dell’[analisi del JSON](https://docs.python.org/3/library/json.html) e convalida i campi. Un’espressione regolare è adatta a un formato testuale piccolo e ben definito.

#### Proteggere l’archiviazione e la trasmissione dei dati

Gli aggressori prendono spesso di mira l’archiviazione e la trasmissione dei dati. Per proteggere quelli archiviati, usa **algoritmi di cifratura robusti** e meccanismi sicuri, come un **gestore di password**. Trasmetti sempre i dati tramite un canale sicuro come **HTTPS**.

Valuta anche la sicurezza di **servizi e API di terze parti** usati per trasmettere o archiviare dati. Esaminali attentamente e verifica che seguano le best practice e rispettino normative pertinenti come **GDPR** o **HIPAA**.

Seguendo queste pratiche specifiche per Python, gli sviluppatori possono ridurre il rischio di vulnerabilità nel codice e proteggere i dati sensibili dagli aggressori.

### Implementare autenticazione e autorizzazione sicure

Autenticazione e autorizzazione sono componenti essenziali della sicurezza delle applicazioni web. L’**autenticazione** verifica l’identità dell’utente, mentre l’**autorizzazione** concede l’accesso in base ai suoi privilegi. Ecco alcune best practice per implementarle in modo sicuro in Python.

#### Best practice per la sicurezza delle password

Le password sono un meccanismo di autenticazione comune. Usa criteri robusti, come lunghezza minima, requisiti di complessità e scadenza. Archivia le password in modo sicuro usando **hashing** e **salting**.

Spesso le password sono l’anello debole della sicurezza di un’applicazione web. Quelle brevi o semplici sono facili da indovinare o violare, mentre riutilizzarle su più siti può causare una serie di incidenti. Informa gli utenti sulle buone pratiche e applica criteri rigorosi.

#### Controllo degli accessi basato sui ruoli

Il **controllo degli accessi basato sui ruoli (RBAC)** concede l’accesso in base al ruolo o alla mansione dell’utente. In questo modo gli utenti accedono solo alle risorse necessarie per il loro lavoro. RBAC aiuta a impedire accessi non autorizzati a dati e funzioni sensibili.

Puoi implementare RBAC con tecniche come le **liste di controllo degli accessi (ACL)** o il **controllo degli accessi basato sugli attributi (ABAC)**. Considera le esigenze dell’applicazione e dei suoi utenti e rivedi e aggiorna regolarmente ruoli e permessi.

#### Gestione e sicurezza delle sessioni

Le applicazioni web usano spesso le sessioni per mantenere lo stato tra una richiesta e l’altra. Usa **HTTPS** per trasmettere i cookie di sessione e archivia i dati di sessione in modo sicuro. Previeni anche il **dirottamento di sessione** e gli **attacchi di fissazione della sessione**.

Questi attacchi avvengono quando un aggressore ottiene l’ID di sessione intercettandolo durante il trasferimento o inducendo l’utente a rivelarlo. Puoi prevenirli rigenerando l’ID di sessione e convalidando l’indirizzo IP e lo user agent.

Queste pratiche aiutano a proteggere le applicazioni web dalle vulnerabilità comuni di autenticazione e autorizzazione.

### Verificare e aggiornare regolarmente il codice

Anche con le migliori pratiche, nell’applicazione possono comparire vulnerabilità. **Verificare e aggiornare il codice** regolarmente aiuta a trovarle e risolverle prima che vengano sfruttate.

#### Revisione del codice per la sicurezza

Le **revisioni del codice** sono essenziali nello sviluppo software. Esamina il codice con attenzione alla sicurezza per individuare e correggere vulnerabilità. Le revisioni aiutano anche a seguire i **principi di programmazione sicura** e le best practice.

Durante una revisione, cerca vulnerabilità comuni come **iniezione SQL** e attacchi **cross-site scripting (XSS)**. Verifica che i dati sensibili siano cifrati correttamente e che i controlli degli accessi impediscano accessi non autorizzati.

Le revisioni possono essere manuali o basate su **strumenti automatizzati**. Una revisione manuale comporta un esame approfondito da parte di uno sviluppatore o di un professionista della sicurezza. Gli strumenti automatizzati eseguono scansioni per individuare potenziali vulnerabilità.

#### Test di sicurezza automatizzati

I **test di sicurezza automatizzati** usano strumenti per cercare automaticamente potenziali vulnerabilità nel codice. Aiutano a individuare i rischi in modo rapido ed efficiente. Usali insieme alle revisioni del codice.

Gli strumenti impiegano tecniche come **analisi statica**, **analisi dinamica** e **fuzz testing**. L’analisi statica esamina il codice senza eseguirlo; quella dinamica lo esegue in un ambiente di prova. Il fuzz testing invia input casuali o imprevisti e osserva la risposta dell’applicazione.

I test automatizzati possono trovare problemi sfuggiti alla revisione manuale. Non sono però perfetti e possono generare falsi positivi o falsi negativi.

#### Restare aggiornati su vulnerabilità e aggiornamenti

Per mantenere la sicurezza delle applicazioni, resta aggiornato su vulnerabilità e correzioni. Consulta regolarmente i bollettini di sicurezza e le patch pubblicati da fornitori e ricercatori.

Conosci anche le tecniche d’attacco più comuni, come **phishing**, **ingegneria sociale** e **attacchi brute force**. Capirle aiuta a proteggere meglio le applicazioni.

Aggiorna software e sistemi con le ultime patch di sicurezza per impedire lo sfruttamento di vulnerabilità note.

In sintesi, audit e aggiornamenti regolari del codice, revisioni di sicurezza, test automatizzati e attenzione agli avvisi di sicurezza sono tutti passaggi importanti.

### Costruire una cultura della sicurezza nello sviluppo Python

Le **pratiche di programmazione sicura** sono essenziali per la sicurezza delle applicazioni. Segui le best practice descritte e integra la sicurezza nel processo di sviluppo per proteggere meglio le applicazioni.
