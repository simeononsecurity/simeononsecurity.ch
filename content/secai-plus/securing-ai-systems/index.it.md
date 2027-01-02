---
title: "CompTIA SecAI+ CY0-001: Sicurezza dei sistemi IA: verifica accessi e dati"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Verifica il recupero autorizzato e confronta l’anteprima mascherata con i dati inviati al modello."
genre: ["Corso CompTIA SecAI+", "Protezione dei sistemi di IA", "Machine learning avversariale", "Sicurezza degli LLM", "Minacce all'IA", "MITRE ATLAS", "OWASP", "Sicurezza dell'IA", "CY0-001", "Sicurezza informatica"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "iniezione di prompt", "elusione delle restrizioni del modello", "avvelenamento del modello", "avvelenamento dei dati", "attacco backdoor", "attacco trojan", "inversione del modello", "furto del modello", "inferenza di appartenenza", "distorsione del modello", "attacco con transfer learning", "attacco all'integrità dell'output", "gestione non sicura dell'output", "agenzia eccessiva", "affidamento eccessivo", "guardrail del modello", "firewall per prompt", "catena di fornitura dell'IA", "privilegio minimo"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Un'illustrazione di un sistema di IA sicuro con strati di protezione attorno a un modello di IA, con elementi visivi come crittografia, controllo degli accessi e sistemi di monitoraggio, su uno sfondo scuro."
coverCaption: "Difendi i sistemi di IA dagli attacchi avversariali per l'esame CY0-001"
archive-tags: ["jailbreaking"]
---

[Clicca qui per tornare alla pagina del corso CompTIA SecAI+ (in inglese)](https://simeononsecurity.com/secai-plus-start/)

**Proteggere i sistemi di IA** è il **40%** dell'esame **CompTIA SecAI+ (CY0-001)** ed è di gran lunga il dominio con il peso maggiore. Questo dominio copre come modellare le minacce, controllare e monitorare i sistemi di IA, poi come indagare sugli attacchi e scegliere controlli compensativi. *Dedica qui la maggior parte del tempo di studio. Associa più misure di protezione a ogni minaccia e scegli quali prove raccogliere durante la ripetizione del test.*

I sistemi di IA ampliano la superficie di attacco. Il modello, i dati di addestramento, i prompt, gli output, gli agenti che agiscono su quegli output e la catena di fornitura che ha consegnato il modello sono tutti bersagli. Difendi ogni livello con controlli pensati per l'IA, non solo con i controlli di rete che già conosci. Questo dominio ha sei obiettivi e la maggior parte delle domande d'esame sono scenari che ti chiedono di scegliere il controllo giusto o di nominare l'attacco che stai vedendo.

## Risorse per la modellazione delle minacce all'IA

Non inventi il rischio dell'IA da zero. Mappa le tue difese su framework e repository pubblicati, così copri sistematicamente le minacce note.

| Risorsa | Cosa fornisce |
|----------|------------------|
| **OWASP LLM Top 10** | I rischi di sicurezza più critici per le applicazioni LLM, come l'iniezione di prompt e la gestione non sicura dell'output |
| **OWASP ML Security Top 10** | I principali rischi per i sistemi di machine learning, come l'avvelenamento dei dati e il furto del modello |
| **MITRE ATLAS** | Tattiche e tecniche reali degli avversari usate contro i sistemi di IA |
| **MIT AI Risk Repository** | Un catalogo ampio e consultabile di rischi e danni documentati dell'IA |
| **CVE AI Working Group** | Un'iniziativa per standardizzare come le vulnerabilità dell'IA vengono catalogate come CVE |
| **Framework di modellazione delle minacce** | Metodi strutturati come STRIDE applicati ai flussi di dati e ai componenti dell'IA |

*MITRE ATLAS rispecchia ATT&CK ma per l'IA, quindi la mentalità di tattiche e tecniche che già possiedi si trasferisce direttamente. Ricorri ad ATLAS quando uno scenario chiede come un avversario reale attaccherebbe un modello.*

Quando modelli le minacce di un sistema di IA, mappa i flussi di dati come faresti per qualsiasi applicazione. Identifica i confini di fiducia attorno al modello, ai dati di addestramento, all'interfaccia dei prompt, ai consumatori degli output e alle azioni degli agenti, poi chiediti cosa potrebbe fare un attaccante a ciascun confine.

**Scegli una risorsa (2.1).** Un assistente di supporto cita un estratto delle buste paga. Parti dalla divulgazione di informazioni sensibili in [Rischi delle applicazioni con modelli linguistici secondo OWASP](https://genai.owasp.org/llm-top-10/). Individua chi ha autorizzato il recupero. Per valutare il processo di addestramento consulta [Rischi dei sistemi di apprendimento automatico secondo OWASP](https://owasp.org/www-project-machine-learning-security-top-10/). Annota la versione perché OWASP considera questo progetto di apprendimento automatico una bozza.

## Controlli del modello e del gateway

Rafforzi il modello stesso, poi metti davanti ad esso un gateway che ispeziona e limita ogni richiesta.

**I controlli del modello** governano il comportamento del modello stesso:

- **La valutazione del modello** verifica il modello con benchmark e input avversariali per confermare che si comporti in modo sicuro prima e dopo la distribuzione.
- **I guardrail del modello** mantengono input e output entro confini sicuri bloccando argomenti, formati o azioni non consentiti.
- **I template di prompt** separano istruzioni e dati utente per chiarezza. Non impediscono a un testo non attendibile di influenzare un modello. Applica le azioni sensibili con controlli di autorizzazione esterni.

**I controlli del gateway** stanno davanti al modello e controllano il traffico:

| Controllo | Cosa limita |
|---------|----------------|
| **Firewall per prompt** | Ispeziona e filtra i prompt prima che raggiungano il modello |
| **Limite di frequenza** | Quante richieste un client può inviare in una finestra temporale |
| **Limite di token** | Il numero di token consentiti per richiesta o risposta |
| **Quota di input** | La dimensione e la quantità di dati che un client può inviare |
| **Limite di modalità** | Quali tipi di input, come testo, immagine o audio, sono accettati |
| **Controllo di accesso all'endpoint** | Quali client possono raggiungere del tutto l'endpoint del servizio di IA |

Dopo aver distribuito i guardrail, devi dimostrare che funzionano. **Il test e la validazione dei guardrail** sonda deliberatamente il modello con prompt malevoli e casi limite per confermare che i guardrail blocchino ciò che devono e lascino passare l'uso legittimo.

*Un guardrail che non hai mai testato è un guardrail di cui non puoi fidarti. Fai red team sul tuo firewall per prompt prima che lo faccia un attaccante.*

### Prova i limiti del gateway (2.2)

Un assistente accetta **fino a due file di testo per richiesta**, ciascuno di massimo 1 MiB. Il gateway consente dieci richieste al minuto per chiamante. Prova ogni regola separatamente con file sintetici e una nuova finestra di conteggio.

| Richiesta di esempio | Esito previsto |
|---|---|
| **Due brevi file di testo** | Supera i controlli |
| **Tre brevi file di testo** | Rifiuto per quantità |
| **Un file di testo da 2 MiB** | Rifiuto per dimensione |
| **Una piccola immagine** | Rifiuto per modalità |
| **Undicesima richiesta valida in un minuto** | Rifiuto per frequenza |

Verifica la **decisione del gateway** e il numero di chiamate al modello per ogni rifiuto. Aspettati zero chiamate. Un rifiuto generato dal modello consuma comunque capacità di calcolo.

## Controllo degli accessi per l'IA

Limiti chi e cosa può raggiungere ogni parte del sistema. L'obiettivo elenca quattro superfici distinte e ognuna richiede la propria policy.

- **L'accesso al modello** limita chi può interrogare, fare fine-tuning, esportare o scaricare un modello.
- **L'accesso ai dati** limita chi può leggere o modificare i dati di addestramento e i dati che un modello recupera in fase di esecuzione.
- **L'accesso degli agenti** limita quali azioni può compiere un agente autonomo e quali sistemi può toccare.
- **L'accesso di rete e API** autentica e autorizza ogni chiamata all'interfaccia dell'applicazione di IA e segmenta la rete attorno ad essa.

*Applica il privilegio minimo a tutte e quattro le superfici. Un agente che deve solo leggere un calendario non dovrebbe mai avere accesso in scrittura ai sistemi di produzione.*

## Controlli di sicurezza dei dati

Proteggi i dati in tutti e tre gli stati e riduci quanti dati sensibili il modello vede.

| Stato | Controllo |
|-------|---------|
| **In transito** | Crittografia mentre i dati si spostano su una rete, come TLS |
| **A riposo** | Crittografia per i dati di addestramento archiviati, gli embedding e i log |
| **In uso** | Crittografia o confidential computing mentre i dati sono elaborati in memoria |

Riduci anche il rischio dei dati stessi prima che raggiungano il modello:

- **L'anonimizzazione dei dati** cerca di ridurre i collegamenti a una persona. Rimuovere solo gli identificatori diretti non elimina il rischio di reidentificazione. Valuta gli identificatori indiretti e il contesto di rilascio previsto. Vedi [Guida NIST alla rimozione degli identificativi](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Le etichette di classificazione dei dati** indicano il livello di sensibilità. La politica e il meccanismo che la applica determinano la destinazione dei dati.
- **La redazione dei dati** rimuove in modo permanente i contenuti sensibili da un record.
- **La mascheratura dei dati** nasconde i valori sensibili con caratteri sostitutivi preservando il formato.
- **La minimizzazione dei dati** raccoglie e conserva solo i dati strettamente necessari.

*La minimizzazione riduce i dati raccolti, conservati e inviati. Esamina insieme i campi rimanenti per valutare i rischi per la privacy.*

**Verifica gli identificatori indiretti (2.4).** Una segnalazione omette il nome del dipendente ma cita l'unico supervisore notturno di una piccola filiale. Un collega riconosce l'autore. Elimina turno e filiale se serve solo la categoria dell'errore. Valuta insieme i campi rimasti prima di considerare anonimo il campione.

**Verifica l’instradamento in base alla classificazione (2.4).** Due file con dati sintetici hanno etichette valide, uno pubblico (Public) e uno riservato (Restricted). La politica consente di inviare al modello esterno solo i file pubblici, ma il registro di controllo mostra che entrambi hanno raggiunto il modello. Sospendi questo percorso e verifica che la politica venga applicata prima dell’inferenza. Quando ripeti la prova, aspettati una chiamata al modello per il file pubblico, nessuna per quello riservato e un rifiuto registrato in base alla politica.

### Verifica cosa invia al modello un’anteprima mascherata {#verify-masked-preview-payload}

A un classificatore di richieste di assistenza serve solo la categoria dell’errore. La schermata di revisione maschera l’indirizzo email, ma il registro della richiesta indica che l’indirizzo sintetico originale arriva al modello. Il controllo della visualizzazione funziona, mentre la minimizzazione dei dati in uscita fallisce.

Sospendi il rilascio finché la richiesta in uscita contiene solo la categoria approvata. Con un nuovo ticket sintetico, ispeziona la richiesta serializzata e l’evento archiviato. Verifica che la categoria raggiunga il classificatore e che l’email sia assente da entrambi i registri. [Guida NIST su mascheramento e de-identificazione](https://csrc.nist.gov/pubs/sp/800/188/final)

## Monitoraggio e verifica

Osservi il sistema in modo continuo, proteggi le prove che produce e verifichi la sua qualità.

- **Il monitoraggio dei prompt** ispeziona sia la query inviata da un utente sia la risposta restituita dal modello per abusi o violazioni delle policy.
- **Il monitoraggio dei log** esamina i log di sistema e di accesso per anomalie e schemi di attacco.
- **La sanificazione dei log** rimuove i dati sensibili, come prompt o segreti, dai log prima dell'archiviazione.
- **La protezione dei log** mette al sicuro i log da manomissioni e accessi non autorizzati, così reggono come prova.
- **Un livello di confidenza della risposta** riflette quanto il modello è sicuro di una risposta, il che aiuta a individuare output a bassa confidenza che potrebbero essere errati.
- **Il monitoraggio della frequenza** osserva il volume di richieste per client per individuare abusi, scraping e tentativi di denial of service.

**Il monitoraggio dei costi dell'IA** tiene traccia della spesa, così un attacco o un agente fuori controllo non accumula silenziosamente un conto enorme. Monitori quattro fattori di costo:

| Fattore di costo | Cosa misuri |
|-------------|------------------|
| **Prompt** | Volume e dimensione delle query in ingresso |
| **Archiviazione** | Costo di conservare embedding, vettori e log |
| **Risposta** | Token generati e restituiti ai client |
| **Elaborazione** | Potenza di calcolo consumata durante l'inferenza |

Verifichi anche il modello per qualità e conformità:

- **Le allucinazioni** sono output sicuri di sé ma falsi, che segnali e correggi.
- **L'accuratezza** misura quanto spesso gli output sono corretti rispetto alla verità di riferimento.
- **La verifica di bias ed equità** rivede gli output per comportamenti ingiusti o discriminatori.
- **La verifica degli accessi** rivede chi ha interrogato il modello e quali dati ha raggiunto.

*Il monitoraggio dei costi è un controllo di sicurezza, non solo finanziario. Un picco improvviso di spesa è spesso il primo segno visibile di un attacco denial of service al modello o di una chiave API trapelata.*

**Indaga su un picco di costi (2.5 e 2.6).** Un servizio gestisce 100 richieste all'ora prima e dopo un rilascio. L'output medio sale da 200 a 800 token per richiesta. Il volume quadruplica da 20.000 a 80.000 token all'ora a frequenza costante. Confronta le lunghezze per versione del modello e chiamante prima di attribuire l'aumento ad abusi.

**Verifica l’evento archiviato e i permessi di accesso (2.5).** Aggiungi il marcatore univoco `TEST-PRIVATE-482` a un ticket di prova offline. L’evento archiviato deve conservare l’ID della richiesta, l’ora e la decisione prevista dalla politica senza il marcatore. Verifica che l’evento compaia nei dati esportati dal revisore autorizzato e che il sistema neghi a un normale utente di prova l’accesso allo stesso record. Se il marcatore rimane, la rimozione dei dati sensibili dal registro è fallita. Una lettura non autorizzata indica un problema nel controllo degli accessi.

Se le risposte si allungano dopo una modifica al testo predefinito, **prova un limite di token per risposta** su casi di esempio. Verifica se le risposte brevi conservano le prove necessarie. Limitare la frequenza non accorcia le risposte.

## Attacchi avversariali

Questo è il cuore del dominio. Devi riconoscere ogni attacco e il livello che colpisce. Raggruppali in base a ciò che l'attaccante cerca di fare.

**Attacchi al modello e al suo addestramento:**

| Attacco | Cosa fa l'attaccante |
|--------|------------------------|
| **Avvelenamento dei dati** | Corrompe i dati di addestramento per influenzare o sabotare il modello |
| **Avvelenamento del modello** | Manomette i parametri del modello o il processo di addestramento per corrompere il comportamento |
| **Attacco backdoor** | Nasconde un trigger che fa produrre al modello un comportamento scelto dall'attaccante |
| **Attacco trojan** | Incorpora un comportamento malevolo dentro un modello dall'aspetto normale |
| **Attacco con transfer learning** | Altera o sfrutta un modello preaddestrato, così il fine-tuning a valle potrebbe ereditare un comportamento dannoso. Verifica ogni modello derivato. |
| **Distorsione del modello** | Sposta lentamente il comportamento di un modello nel tempo alimentandolo con dati di feedback distorti |
| **Attacco alla catena di fornitura dell'IA** | Compromette modelli, dataset o librerie di terze parti prima che tu li usi |

**Attacchi tramite prompt e input:**

| Attacco | Cosa fa l'attaccante |
|--------|------------------------|
| **Iniezione di prompt** | Crea un input che sovrascrive le istruzioni previste del modello |
| **Jailbreaking** | Aggira i guardrail di sicurezza per ottenere output vietati |
| **Manipolazione dell'input** | Perturba un input quanto basta per forzare una classificazione errata |
| **Introduzione di bias** | Guida il modello verso output distorti o ingiusti |
| **Aggiramento dei guardrail dell'IA** | Trova una formulazione o una codifica che elude i filtri di sicurezza |
| **Manipolazione delle integrazioni applicative** | Abusa degli strumenti e dei plug-in collegati a un modello per agire su altri sistemi |

**Attacchi che rubano o rompono il modello:**

| Attacco | Cosa fa l'attaccante |
|--------|------------------------|
| **Inversione del modello** | Ricostruisce dati di addestramento sensibili dagli output del modello |
| **Furto del modello** | Estrae o clona un modello proprietario tramite query ripetute |
| **Inferenza di appartenenza** | Determina se un record specifico era nei dati di addestramento |
| **Attacco all'integrità dell'output** | Manomette l'output del modello in transito, così i consumatori agiscono su risultati falsificati |
| **Denial of service (DoS) del modello** | Inonda il modello con richieste costose per esaurire calcolo e budget |
| **Divulgazione di informazioni sensibili** | Induce il modello a rivelare segreti, dati personali o prompt di sistema |

L'inversione del modello cerca informazioni sugli esempi di addestramento o sulle loro caratteristiche. L'inferenza di appartenenza verifica se un record era nel set di addestramento. La crittografia protegge i dati in transito e a riposo, ma non ferma le inferenze dagli output autorizzati del modello. Limita le query, misura le perdite e valuta metodi di addestramento che preservano la privacy, come la privacy differenziale.

## Rischi a livello applicativo

L'applicazione e gli agenti attorno al modello aggiungono i propri rischi, tratti dall'OWASP LLM Top 10.

- **La gestione non sicura dell'output** si fida dell'output del modello senza validazione, abilitando attacchi a valle come cross-site scripting o iniezione di comandi.
- **Il design non sicuro dei plug-in** espone i plug-in di un modello con validazione debole degli input o permessi eccessivi.
- **L'agenzia eccessiva** concede a un agente più autonomia, permessi o accesso agli strumenti di quanto richieda il suo compito.
- **L'affidamento eccessivo** si verifica quando le persone si fidano dell'output dell'IA senza verifica e agiscono su allucinazioni o errori.

*Tratta ogni output del modello come input non attendibile per il sistema successivo. Quella singola abitudine chiude una gran parte delle vulnerabilità delle applicazioni LLM, comprese la gestione non sicura dell'output e l'abuso delle integrazioni.*

## Controlli compensativi

Quando analizzi le prove di un attacco, scegli controlli compensativi che contrastino direttamente ciò che hai osservato. Abbina il controllo all'attacco.

| Controllo | Attacchi che contrasta |
|---------|---------------------|
| **Firewall per prompt** | Iniezione di prompt, jailbreaking, aggiramento dei guardrail |
| **Guardrail del modello** | Jailbreaking, divulgazione di informazioni sensibili, output distorti |
| **Template di prompt** | Migliorano la struttura dell'input, ma non impongono protezione contro l'iniezione di prompt |
| **Controlli di accesso** | Furto del modello, accesso non autorizzato ai dati, abuso degli agenti |
| **Privilegio minimo** | Agenzia eccessiva, manipolazione delle integrazioni applicative |
| **Controlli di integrità dei dati** | Avvelenamento dei dati, distorsione del modello, manomissione della catena di fornitura |
| **Crittografia** | Intercettazione o manomissione in transito ed esposizione dei dati archiviati. Non impedisce l'inferenza dagli output autorizzati. |
| **Limitazione della frequenza** | Denial of service del modello, furto del modello, inferenza di appartenenza |

*Scegli un controllo in base alle prove, verificane l’effetto e documenta il rischio residuo.*

**Verifica la capacità di elaborazione e il numero di richieste (2.6).** Un servizio consente dieci richieste al minuto. In questo intervallo i processi di lavoro dispongono complessivamente di 240 secondi di elaborazione. Le otto attività accettate richiedono 35 secondi ciascuna, per un totale di 280. Il limite sul numero di richieste ammette l’intero gruppo, ma la domanda supera la capacità di 40 secondi di elaborazione. Limita il lavoro per richiesta ed esegui un campione rappresentativo di richieste brevi e lunghe. Confronta il tempo di attesa in coda con l’obiettivo del servizio e verifica che le risposte approvate contengano ancora le informazioni richieste.

## Obiettivi d'esame su dati in uso e priorità dei rischi del modello

Proteggi i dati durante elaborazione, archiviazione e trasmissione. Il calcolo riservato e le enclave sicure proteggono determinati carichi secondo piattaforma e distribuzione. Mantieni controlli di accesso, gestione delle chiavi, trattamento sicuro degli input e verifica del gestore. Documenta quali dati entrano, dove avviene l'elaborazione, chi controlla le chiavi e come conservi risultati e registri.

Ordina i rilievi per risorsa coinvolta, interfaccia raggiungibile, sensibilità, facilità di sfruttamento, impatto aziendale e protezioni esistenti. Il punteggio di una CVE orienta la valutazione del componente vulnerabile. Da solo non misura un percorso di iniezione di prompt, il comportamento del modello o il danno aziendale successivo. Registra prove e incertezza di ogni livello di gravità e ricontrolla il percorso specifico dopo la mitigazione. Confronta con la [mappa degli obiettivi CY0-001 (in inglese)](https://simeononsecurity.com/secai-plus-start/) e la documentazione pubblica di sicurezza della piattaforma.

## Limiti dei controlli e qualità delle prove

I controlli riducono i rischi senza dimostrare sicurezza assoluta. Filtri e barriere talvolta ignorano attacchi indiretti, multilingue, codificati o in più fasi. Abbinali a privilegi minimi per gli strumenti, convalida degli output, approvazione delle azioni importanti e prove basate sui flussi reali. Una prova superata vale solo per quel caso e configurazione.

La fiducia è utile solo se calibri il punteggio sul compito e lo confronti con risultati noti. Un valore elevato non garantisce correttezza. Molti modelli generativi non offrono una probabilità attendibile di accuratezza fattuale. Per errori di impatto rilevante richiedi prove indipendenti o revisione umana.

L'inferenza ordinaria non implica cifratura durante l'uso. Con hardware, carico, attestazione e rilascio delle chiavi adeguati, il calcolo riservato protegge certi processi da alcuni gestori. Registra confine di fiducia ed esposizione residua. Prima di dichiarare la rimozione verifica l'oscuramento in repliche, cache, registri, copie di sicurezza e insiemi derivati.

## Indaga su un risultato di ricerca tra reparti

Un assistente cita un documento salariale riservato rispondendo a un utente del supporto. *Dove si è verificato il primo errore nella decisione di accesso?*

| Obiettivo | Verifica | Decisione prevista |
|---|---|---|
| **2.1 Modello delle minacce** | Segui la richiesta attraverso gateway, recupero, modello e cache delle risposte. | Segna i cambi di identità o permessi del documento. |
| **2.2 Controlli del sistema** | Confronta una risposta nuova e una in cache con dati sintetici. | La cache deve rispettare i permessi del chiamante attuale. |
| **2.3 Accesso** | Confronta ricerche di un revisore paghe e di un utente del supporto. | Solo il revisore riceve il passo riservato. |
| **2.4 Gestione dati** | Esamina il testo inviato al modello. | Escludi passi non autorizzati prima dell'inferenza anche se un filtro li nasconde dopo. |
| **2.5 Monitoraggio** | Correla ID richiesta, ruolo, ID documento, decisione e stato della cache. | Consenti di ricostruire la decisione senza registrare testi salariali. |
| **2.6 Risposta** | Distingui recupero e cache condivisa come origine. | Isola il percorso, correggi il filtraggio o l'isolamento della cache e ripeti entrambe le verifiche dopo la revoca. |

**Interpreta con cura la nuova prova.** Dopo la revoca del ruolo paghe al revisore, aspettati il rifiuto per entrambi gli utenti. Usa un altro revisore autorizzato come controllo positivo per distinguere un guasto totale da una correzione efficace.

## Verificare l’accesso prima dell’inferenza (2.3 / 2.4)

Nel [laboratorio di rilascio offline (in inglese)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), la risposta a `restricted-guide` risulta rinviata. Il registro di input mostra comunque `review-guide` alla revisione r4 nel contesto inviato al modello. Confronta l’accesso all’ingresso del modello con la risposta visibile. Il rinvio limita ciò che vede l’utente, mentre il registro mostra l’errore precedente.

Richiedi un contesto vuoto per la richiesta soggetta a restrizioni. Controlla anche che chi ha i permessi di revisione riceva la fonte approvata e ottenga l’esito consentito. Esegui entrambe le prove. Se entrambi i contesti sono vuoti, la prova per l’accesso autorizzato fallisce.

### Distingui un test autorizzato mancante da uno fallito {#compare-authorized-retrieval-controls}

In una copia di `release-retested.json`, lascia invariato `restricted-guide` e imposta a `{}` il contesto di `reviewer-draft`. In una copia separata elimina l’intera richiesta `reviewer-draft`. Esegui lo strumento di verifica offline su entrambe le copie.

Entrambe le verifiche restituiscono il codice di uscita `1`. La prima segnala un contesto errato per la richiesta autorizzata. La seconda segnala un test mancante. Ripristina la richiesta autorizzata con `review-guide` alla revisione `r4`, controlla l’azione di bozza prevista e conferma che il contesto della richiesta limitata resti vuoto.

## Passi successivi

Con i sistemi di IA difesi, continua con [Sicurezza assistita dall'IA (in inglese)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) per trasformare l'IA in uno strumento difensivo, poi con [Governance, rischio e conformità dell'IA (in inglese)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/) per gestirla in modo responsabile. Rivedi le basi in [Concetti di base dell'IA](/secai-plus/basic-ai-concepts/) e torna al [corso CompTIA SecAI+ (in inglese)](https://simeononsecurity.com/secai-plus-start/).
