---
title: "CompTIA SecAI+ CY0-001: Fondamenti di IA e verifica della provenienza"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Verifica le revisioni delle fonti recuperate e valuta quali informazioni sono sostenute da una provenienza firmata."
genre: ["Corso CompTIA SecAI+", "Concetti di IA", "Apprendimento automatico", "Apprendimento profondo", "Modelli linguistici di grandi dimensioni", "IA generativa", "Gestione dei dati", "Sicurezza dell'IA", "CY0-001", "Intelligenza artificiale"]
tags: ["CompTIA SecAI+", "CY0-001", "apprendimento automatico", "apprendimento profondo", "transformer", "IA generativa", "modelli linguistici di grandi dimensioni", "modelli linguistici di piccole dimensioni", "progettazione dei prompt", "prompt di sistema", "adattamento mirato del modello", "quantizzazione", "potatura dei pesi", "generazione aumentata dal recupero", "embedding", "archiviazione vettoriale", "tracciabilità dei dati", "provenienza dei dati", "integrità dei dati", "ciclo di vita dell'IA", "intervento umano nel processo", "fondamenti dell'IA"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Un data center futuristico pieno di file di rack server luminosi e display olografici, su uno sfondo scuro con accenti blu e verdi vivaci."
coverCaption: "Padroneggia i fondamenti dell'IA alla base dell'esame CY0-001"
archive-genres: ["Machine learning"]
archive-tags: ["fine-tuning", "human-in-the-loop", "machine learning", "prompt engineering"]
---

[Clicca qui per tornare alla pagina del corso CompTIA SecAI+ (in inglese)](https://simeononsecurity.com/secai-plus-start/)

**Concetti di base dell'IA legati alla cybersecurity** è il **17%** dell'esame **CompTIA SecAI+ (CY0-001)**. Questo dominio costruisce il vocabolario condiviso che ti serve prima di poter proteggere l'IA o usarla per difendere una rete. *Non puoi proteggere un sistema che non comprendi, quindi padroneggia prima questi termini. Ogni dominio successivo li dà per scontati.*

L'IA non è magia. È statistica, dati e potenza di calcolo che lavorano insieme. Una volta capito come i modelli apprendono, come i prompt li guidano, come la qualità dei dati ne modella il comportamento e come un modello attraversa il suo ciclo di vita, i rischi di sicurezza diventano evidenti e le difese acquistano senso. Questo dominio ha tre obiettivi: confrontare tipi e tecniche di IA, spiegare la sicurezza dei dati per l'IA e spiegare la sicurezza lungo il ciclo di vita dell'IA.

## Fondamenti di IA e apprendimento automatico {#fondamenti-di-ia-e-machine-learning}

Il campo si annida in livelli. Ogni livello interno è un approccio più specifico alla costruzione di sistemi che imitano il ragionamento umano.

| Termine | Cosa significa |
|------|---------------|
| **Intelligenza artificiale (IA)** | Qualsiasi sistema che imita il ragionamento o il processo decisionale umano |
| **Machine learning (ML)** | Sistemi che apprendono schemi dai dati invece di seguire regole esplicite |
| **Deep learning** | Machine learning che usa reti neurali a molti strati per modellare schemi complessi |
| **IA generativa** | IA che crea nuovi contenuti come testo, immagini, audio o codice |
| **Apprendimento statistico** | Trarre inferenze dai dati con metodi statistici invece di logica scritta a mano |

*L'apprendimento statistico è alla base di tutto il machine learning. Quando vedi una domanda su come un modello "apprende", la risposta è quasi sempre l'estrazione di schemi dai dati, non regole programmate.*

## Architetture dei modelli principali

Pochi progetti specifici alimentano l'IA moderna e l'esame si aspetta che tu sappia distinguerli.

- Un **transformer** è l'architettura di rete neurale alla base dei moderni modelli linguistici. Usa un meccanismo di attenzione per pesare come le parti dell'input si relazionano tra loro, il che gli permette di gestire bene contesti lunghi.
- Una **rete generativa avversaria (GAN)** abbina due reti in competizione. Un generatore crea dati falsi e un discriminatore li valuta, e il generatore migliora finché il discriminatore non riesce più a distinguere il suo output dai dati reali.
- L'**elaborazione del linguaggio naturale (NLP)** è l'insieme di tecniche che permettono alle macchine di comprendere, interpretare e produrre il linguaggio umano.
- Un **modello linguistico di grandi dimensioni (LLM)** è un modello NLP addestrato su enormi corpora di testo per generare e ragionare sul linguaggio.
- Un **modello linguistico di piccole dimensioni (SLM)** è un modello compatto ottimizzato per l'efficienza e l'uso sul dispositivo, dove contano costo, latenza e privacy.

*Le GAN sono il motore dei deepfake, che tornano nel Dominio 3. Ricorda l'abbinamento generatore contro discriminatore.*

## Tecniche di addestramento dei modelli

Il modo in cui un modello apprende determina quali dati gli servono e dove può sbagliare.

| Metodo | Come si addestra |
|--------|---------------|
| **Apprendimento supervisionato** | Apprende da coppie di input e output etichettati |
| **Apprendimento non supervisionato** | Trova struttura e cluster in dati non etichettati |
| **Apprendimento per rinforzo** | Apprende da ricompense e penalità mentre interagisce con un ambiente |
| **Apprendimento federato** | Addestra localmente e condivide gli aggiornamenti del modello per l'aggregazione invece di raccogliere di routine i dati grezzi di addestramento |

L'apprendimento federato riduce i trasferimenti di routine dei dati grezzi, ma non garantisce la privacy. Gli aggiornamenti del modello e il modello addestrato potrebbero rivelare informazioni sui partecipanti. Valuta il flusso dei dati, applica protezioni adeguate come l'aggregazione sicura dove serve e verifica il rischio per la privacy. Vedi l'[analisi di NIST sugli attacchi alla privacy nell'apprendimento federato](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Dopo l'addestramento di base, adatti e riduci il modello per la produzione:

- **Il fine-tuning** aggiunge addestramento extra per adattare un modello preaddestrato a un compito o dominio specifico.
- **La potatura dei pesi** rimuove i pesi superflui per ridurre un modello senza perdite importanti di accuratezza.
- **La quantizzazione** riduce la precisione numerica dei pesi per risparmiare memoria e girare più veloce.
- **La validazione del modello** verifica un modello addestrato su dati tenuti da parte per confermare che generalizzi invece di memorizzare.
- **Un'epoca** è un passaggio completo dell'intero dataset di addestramento attraverso il modello.

### Confronta un modello più piccolo con uno di riferimento

Un gruppo vuole classificare le segnalazioni più rapidamente. La **potatura** elimina parametri o strutture selezionati. La **quantizzazione** riduce la precisione numerica. Misura entrambe sull'hardware previsto. Nessuna garantisce più velocità o il mantenimento dell'accuratezza per le classi rare.

Per l'**obiettivo 1.1**, confronta i modelli sugli stessi casi riservati. Se il riferimento individua 19 segnalazioni urgenti su 20 e il modello piccolo ne individua 15, la sensibilità scende dal 95% al 75%. *Se richiedi almeno il 90% di sensibilità sulle segnalazioni urgenti, scarta il modello piccolo anche se migliora l'accuratezza complessiva.*

## Progettazione dei prompt {#prompt-engineering}

Guidi il comportamento di un modello tramite i prompt e i ruoli che gli assegni, senza riaddestrarlo.

- Un **prompt di sistema** imposta il ruolo, le regole e i vincoli del modello prima che arrivi qualsiasi input dell'utente.
- Un **prompt utente** è l'input che una persona fornisce durante la conversazione.
- Un **ruolo di sistema** assegna la persona o la funzione che il modello deve assumere, come un severo revisore della sicurezza o un tutor disponibile.
- Un **template di prompt** è una struttura riutilizzabile e parametrizzata per input e output coerenti. Non è un confine di autorizzazione.

Il numero di esempi che includi nel prompt influenza anche la risposta:

| Tecnica | Esempi forniti |
|-----------|----------------|
| **Zero-shot prompting** | Nessuno, il modello si basa sull'addestramento precedente |
| **Prompt con un esempio (one-shot)** | Un solo esempio da seguire |
| **Multi-shot prompting** | Diversi esempi per stabilire lo schema |

I template di prompt e i prompt di sistema guidano il comportamento. Applica i permessi di accesso e degli strumenti fuori dal modello. Verifica gli input non attendibili per il tentativo di sovrascrivere le istruzioni.

### Verifica cosa copia il modello dagli esempi (obiettivo 1.1)

Il riepilogo di un ticket richiede il campo `owner`. L’istruzione di sistema chiede `unknown` se il ticket non indica il responsabile. Usa lo stesso modello, la stessa regola e lo stesso ticket inedito in ogni confronto. Nei risultati forniti, il prompt senza esempi restituisce `unknown`. Con un solo esempio, il modello copia `NetOps` benché il ticket non indichi alcun responsabile. Con due esempi, uno con responsabile e uno senza, restituisce `unknown`. Considera corrette la prima e la terza risposta. Prova entrambi i casi su nuovi ticket prima di adottare il modello di prompt.

## Elaborazione dei dati per l'IA

I modelli valgono quanto i loro dati, quindi gestisci e verifichi i dati a ogni passaggio.

- **La pulizia dei dati** corregge o rimuove record inesatti, incompleti e duplicati.
- **La verifica dei dati** conferma che i dati siano corretti e adatti allo scopo prima dell'addestramento.
- **La tracciabilità dei dati (data lineage)** documenta il percorso dei dati dall'origine attraverso ogni trasformazione.
- **La provenienza dei dati** stabilisce da dove provengono originariamente i dati e come sono stati prodotti.
- **L'integrità dei dati** garantisce che i dati siano accurati e non alterati per tutta la loro vita.
- **L'aumento dei dati** amplia un dataset creando copie modificate dei record esistenti.
- **Il bilanciamento dei dati** regola le proporzioni delle classi in modo che il modello non sia sbilanciato verso le classi maggioritarie.

*Lineage e provenienza confondono molte persone. La provenienza è l'origine, il lineage è il viaggio completo, compreso ogni cambiamento lungo il percorso.*

**Evita fughe di dati tra insiemi (1.2 e 1.3).** Raggruppa i record per incidente prima di separare addestramento, convalida e prova. Per questo confronto applica aumento dei dati e bilanciamento delle classi solo all'addestramento. Mantieni frequenze di classe realistiche nella valutazione finale. Se due versioni della stessa segnalazione finiscono in insiemi diversi, raggruppa di nuovo e ripeti la valutazione.

## Tipi di dati

I dati esistono in tre forme e la forma determina come li archivi ed elabori.

| Tipo | Struttura | Esempio |
|------|-----------|---------|
| **Strutturati** | Schema rigido di righe e colonne | Una tabella di database relazionale |
| **Semi-strutturati** | Tag o chiavi ma nessuno schema fisso | JSON, XML o file di log |
| **Non strutturati** | Nessun modello predefinito | Testo libero, immagini, audio o video |

## Ancoraggio con RAG

Per mantenere gli output accurati e aggiornati, ancori un modello a conoscenze esterne affidabili invece di affidarti solo a ciò che ha memorizzato durante l'addestramento.

- **La generazione aumentata dal recupero (RAG)** recupera documenti pertinenti al momento della query e li passa al modello, così la risposta è ancorata alle tue fonti affidabili.
- **Gli embedding** sono rappresentazioni vettoriali numeriche dei dati che catturano il significato, così gli elementi simili sono vicini nello spazio vettoriale.
- **L'archiviazione vettoriale** è un database di embedding che supporta una ricerca rapida per similarità per trovare il contenuto più pertinente a una query.
- **La filigrana digitale (watermarking)** incorpora un marcatore nascosto e rilevabile per identificare contenuti generati dall'IA o per impronta digitale di un modello.

**Cosa indica l'assenza di una filigrana (1.2)?** Un rilevatore non trova la filigrana nella copia compressa di un video di formazione. Annota «filigrana non rilevata» e richiedi l'originale e la documentazione della provenienza. Un generatore estraneo al sistema di marcatura o una mancata rilevazione darebbero lo stesso risultato. [Guida NIST alla provenienza firmata](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) spiega come le modifiche influiscono sul rilevamento.

*Il RAG riduce le allucinazioni dando al modello fatti da citare, ma i documenti recuperati diventano una nuova superficie di attacco. I documenti sorgente avvelenati finiscono dritti nella risposta.*

### Verifica cosa attesta una provenienza firmata {#verify-signed-media-provenance}

Un revisore riceve due copie di un video di addestramento sintetico. Per la copia A, il controllo conferma che il registro di provenienza firmato corrisponde al file e che il firmatario è nell’elenco degli editori autorizzati. Il registro descrive una scena inscenata. La copia B è stata compressa e caricata separatamente e non ha un registro di provenienza disponibile.

Per A, annota il collegamento verificato, il firmatario autorizzato e la scena inscenata dichiarata nel registro. Per B, lascia la provenienza da verificare e richiedi l’originale o un riferimento documentato alla versione approvata. Richiedi prove indipendenti prima di usare uno dei due video come prova di un evento reale. [Guida NIST alla provenienza firmata](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## Il ciclo di vita sicuro dell'IA

La sicurezza non è un passaggio da aggiungere alla fine. La costruisci in ogni fase del ciclo di vita dello sviluppo del modello, dalla prima domanda di business alla manutenzione continua.

| Fase | Cosa accade | Focus sulla sicurezza |
|-------|--------------|----------------|
| **Caso d'uso di business** | Definisci il problema e conferma che risponda a esigenze reali | Allinea il progetto agli obiettivi aziendali prima di spendere |
| **Raccolta dei dati** | Raccogli i dati da cui il modello apprenderà | Verifica l'attendibilità e l'autenticità di ogni fonte |
| **Preparazione dei dati** | Pulisci, etichetta, bilancia e trasforma i dati | Proteggi l'integrità e rimuovi presto i campi sensibili |
| **Sviluppo o selezione del modello** | Costruisci o scegli il modello | Esamina i modelli e le librerie di terze parti per il rischio della catena di fornitura |
| **Valutazione del modello** | Misura accuratezza, bias e robustezza | Verifica con input avversariali, non solo con dati puliti |
| **Distribuzione** | Rilascia il modello in produzione | Applica controlli di accesso, guardrail e crittografia |
| **Validazione** | Conferma che il modello distribuito si comporti come previsto | Verifica che generalizzi e soddisfi i requisiti in produzione |
| **Monitoraggio e manutenzione** | Osserva il modello live nel tempo | Rileva deriva, abusi, picchi di costo e accuratezza degradata |
| **Feedback e iterazione** | Rimanda i risultati del mondo reale nel miglioramento | Proteggi il ciclo di feedback da avvelenamento e distorsione |

*L'esame presenta molte domande come "in quale fase va applicato questo controllo?" Ancora ogni controllo alla sua fase del ciclo di vita invece di memorizzare i controlli isolatamente.*

Quando scegli le fonti dei dati, contano soprattutto due qualità:

- **L'attendibilità** significa che la fonte è affidabile e priva di record malevoli o di bassa qualità.
- **L'autenticità** significa che i dati sono genuini e non sono stati falsificati o manomessi in transito.

## Progettazione dell'IA centrata sull'uomo

L'IA responsabile mantiene le persone al controllo delle decisioni rilevanti. Gli obiettivi elencano tre livelli di coinvolgimento umano.

- **Human-in-the-loop** colloca una persona nel percorso decisionale per rivedere o approvare specifici output dell'IA prima che abbiano effetto.
- **La supervisione umana** è la vigilanza più ampia e continua sul comportamento e sui risultati complessivi del sistema.
- **La validazione umana** fa confermare a una persona che l'output di un modello sia corretto prima che venga considerato affidabile o usato.

*Usa human-in-the-loop quando una singola decisione richiede approvazione e la supervisione umana quando governi il sistema nel suo insieme. La distinzione compare sia in questo dominio sia nel Dominio 4.*

## Interpreta i risultati dell'IA senza esagerare

I concetti si sovrappongono senza formare una gerarchia rigida. L'apprendimento statistico comprende numerosi metodi e spesso include l'apprendimento automatico. L'IA generativa designa una famiglia di compiti. I trasformatori e le GAN sono architetture. Un sistema generativo può fare a meno di entrambe.

Un LLM genera una continuazione probabile in base all'input e ai parametri appresi. La fluidità non dimostra ragionamento corretto, fatti aggiornati o accesso a una fonte autorizzata. Valuta la risposta rispetto al compito, alle prove e all'impatto prima di fidarti. Il prompt o il ruolo cambia le istruzioni senza imporre permessi o riservatezza.

La RAG aggiunge materiale recuperato al contesto senza garantire fatti corretti o citazioni. Verifica titolarità, aggiornamento, permessi e qualità del recupero. Tratta il testo come input non attendibile per possibili istruzioni malevole o dati manipolati. Verifica le autorizzazioni durante il recupero e richiedi riferimenti a passi precisi quando servono prove.

La convalida sui dati riservati misura la generalizzazione prima del rilascio. In produzione, controlla se la configurazione corrisponde al modello approvato, se il comportamento cambia e se gli utenti riescono a generare risposte pericolose. Documenta suddivisione dei dati, condizioni di prova e soglia di accettazione per delimitare il risultato.

## Precisazioni su deepfake e formati strutturati (obiettivi 1.1 e 1.2)

Le reti generative avversarie (GAN) producono contenuti sintetici e deepfake. Anche i modelli di diffusione e altri modelli generativi creano o alterano contenuti. La famiglia del modello fornisce contesto senza provare l'autenticità di un'immagine, una voce o un video.

JSON e XML consentono schemi e convalida senza richiedere uno schema universale. JSON Schema e XML Schema permettono di imporre struttura, tipi e vincoli per applicazione. Convalida con lo schema previsto dal sistema ricevente e conserva gli input inattesi o malformati per analizzarli in sicurezza.

## Verificare la revisione della fonte recuperata (1.2)

Nel [laboratorio di rilascio offline (in inglese)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), confronta la richiesta `public-guide` con l’inventario dei documenti approvati. La risposta sembra plausibile. L’input del modello contiene la revisione r2 della guida di assistenza, mentre la policy richiede la r3.

Registra la richiesta, l’identificativo del documento e le revisioni osservata e approvata. Chiedi al responsabile del recupero quale versione ha ricevuto il modello. L’identificativo distingue il documento e la revisione distingue la copia. Nella verifica successiva, aspettati `support-guide` alla revisione r3 e una risposta dal percorso approvato.

## Passi successivi

Con le basi impostate, continua con [Proteggere i sistemi di IA](/secai-plus/securing-ai-systems/) per difendere i modelli dagli attacchi avversariali, poi con [Sicurezza assistita dall'IA (in inglese)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) per mettere l'IA al lavoro sulla difesa. Torna al [corso CompTIA SecAI+ (in inglese)](https://simeononsecurity.com/secai-plus-start/) e rivedi i [consigli per superare gli esami CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/).
