---
title: "Corso di collaborazione con l’IA: revisione, pubblicazione e ripristino"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Crea flussi di lavoro con l’IA soggetti a revisione in GitHub, Confluence e Jira. Verifica i permessi e la pubblicazione e gestisci le consegne parziali."
educationalLevel: "Da principiante ad avanzato"
genre: ["Intelligenza artificiale", "Collaborazione di team", "Ingegneria del software"]
tags: ["corso di collaborazione AI", "GitHub", "Confluence Cloud", "Jira Cloud", "autorità delle fonti", "approvazione umana", "manifest del contesto", "passaggio di consegne tra agenti", "laboratorio sintetico", "RAG"]
course_landing: true
course_keywords: ["collaborazione AI", "Confluence Cloud", "Jira Cloud", "autorità delle fonti", "approvazione umana", "passaggio di consegne tra agenti", "laboratorio sintetico"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Illustrazione di professionisti che rivedono il lavoro condiviso di un progetto in uno spazio di lavoro per la cybersecurity"
coverCaption: ""
---

**Costruisci due flussi di lavoro completi di collaborazione AI** per sviluppatori, personale operativo e contributori che non scrivono codice. Porta una modifica sintetica sulla conservazione attraverso un percorso GitHub-first e uno con GitHub, Confluence Cloud e Jira Cloud. Ogni percorso produce registri delle fonti, prove di revisione, cronologia delle pubblicazioni, registri di ripristino e un passaggio di consegne in una sessione nuova.

## Cosa costruirai

**Il progetto fittizio è `export-service-lab`.** La conservazione approvata parte da sette giorni. La tua proposta la porta a trenta giorni. Non sono coinvolti dati di produzione né processi di eliminazione. L'esercizio verifica autorità e coordinamento, non requisiti di conformità.

| Percorso | Sedi autorevoli | Artefatto finale |
|---|---|---|
| **GitHub-first** | Politica del repository, requisiti, implementazione, runbook | PR revisionata, registro di coerenza, Issue, passaggio di consegne |
| **Ambiente misto** | Implementazione su GitHub, requisito e runbook su Confluence, consegna su Jira | Proposta corretta e registro inter-sistema |

**Questo corso applica il [framework di collaborazione AI](/articles/one-source-many-tools-ai-collaboration-framework/).** Il framework spiega la proprietà delle fonti. Queste lezioni forniscono procedure esatte, politiche copiabili, esempi svolti, verifica, test negativi, risoluzione dei problemi, rollback ed esercizi. Le scelte politiche del corso non sono impostazioni predefinite dei fornitori.

## Prima di iniziare

**Chi:** contributore, product owner, responsabile operativo, maintainer e publisher. Assegna le persone in privato. Usa persone diverse o identità di test approvate dall'organizzazione per i test di rifiuto. Non creare account aggiuntivi fuorvianti per simulare una revisione indipendente.

**Cosa e dove:** un repository GitHub usa e getta, uno strumento di coding o chat approvato se lo vuoi, e sandbox Confluence e Jira Cloud dedicate per il percorso misto. Python 3.10 o successivo esegue il laboratorio locale senza pacchetti. I contributori che usano solo il browser chiedono al maintainer di eseguire i controlli.

**Quando e perché:** inizia prima di collegare integrazioni con permessi di scrittura. Riserva circa 10-14 ore più le revisioni per un pilota di una settimana. Completa il percorso GitHub-first prima di ripetere la modifica in quello misto. L'obiettivo è una consegna revisionata e ricostruibile, non un accordo tra due assistenti.

**Limiti del piano:** la protezione di GitHub dipende dal piano e dalla visibilità. Confluence Free non ha restrizioni sui contenuti. Jira Free non ha schemi di permessi configurabili. Le lezioni di configurazione spiegano i limiti e forniscono riferimenti ufficiali. Non è richiesto alcun connettore di chat a pagamento, agente di coding ospitato, funzionalità Rovo o app del marketplace.

**Pianifica il tempo.** Le 10–14 ore coprono la settimana pilota. Le otto lezioni richiedono da 9 h 45 min a 11 h 30 min. Il progetto finale sulla conservazione aggiunge 8–12 ore. Per studiare ed eseguire le attività in sequenza calcola circa 17 h 45 min–23 h 30 min, più la revisione. Se serve, programma il progetto a parte.

**Verifica di preparazione:** apri un repository GitHub, individua il suo branch predefinito, spiega cosa cambia una PR e leggi un piccolo record JSON come `{"retention_days": 7}`. Per i controlli locali, verifica che Python e Git funzionino nel terminale. Per il lavoro solo nel browser, completa con un maintainer le lezioni su fondamenti, repository e browser. Non devi eseguire la lezione su agente e Actions per inviare una Issue.

**Ponte per la prima configurazione:** crea un account GitHub secondo la politica della tua organizzazione e chiedi a un maintainer di creare un repository usa e getta. Installa Git da [Programmi di installazione di Git](https://git-scm.com/downloads) e Python 3.10 o successivo da [Programmi di installazione di Python](https://www.python.org/downloads/). Apri Terminale su macOS o Linux, oppure PowerShell su Windows. Esegui `git --version` e `python3 --version` su macOS o Linux, oppure `git --version` e `py -3 --version` su Windows. Ogni comando deve mostrare una versione. Se manca un comando, installa lo strumento prima del percorso locale. La [guida all'autenticazione](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) di GitHub spiega i percorsi di accesso supportati. Non inserire password o token in un repository.

**Verifica dell'ambiente per principianti:** usa un computer personale usa e getta o una workstation di laboratorio fornita dal corso, non un server di produzione. Salva lo ZIP in una cartella che possiedi ed estrailo in una nuova cartella vuota con il gestore di file. Apri la cartella estratta e verifica che `check.py`, `test_check.py` e `baseline/` compaiano insieme. Nel Terminale di macOS o Linux, passa a quella cartella con `cd` e verifica `pwd` e `python3 --version`. In PowerShell su Windows, usa `Set-Location` per entrare nella cartella e verifica `Get-Location` e `py -3 --version`. Copia il percorso della cartella dal gestore di file quando digitarlo è soggetto a errori. Se manca Python, installalo dall'installer ufficiale collegato e riapri il terminale. Se manca Git, installalo dal download ufficiale collegato e riapri il terminale. Se i file estratti sono annidati una cartella più in profondità del previsto, entra nella cartella che contiene `check.py` prima di eseguire un comando della lezione. Non eseguire il laboratorio dall'anteprima dello ZIP o da una directory di sistema protetta. Un allievo senza permesso di installare strumenti usa il percorso Issue dal browser con un maintainer e registra i controlli locali come Bloccati.

**Prova Git innocua:** crea una cartella usa e getta nel gestore di file e apri un terminale al suo interno. Esegui `git init`. Salva un file `practice.txt` di una riga con un editor di testo. Esegui `git add practice.txt`, poi `git commit -m "Practice commit"`. Se Git chiede un'identità dell'autore, esegui `git config user.name "Your approved name"` e `git config user.email "your-approved-email@example.com"` dentro questo repository di prova. Sostituisci entrambi gli esempi con i dati del tuo account approvato, poi riprova il commit. Questi comandi impostano l'identità solo per questo repository. `git status` deve riportare un albero di lavoro pulito. Questa prova locale non pubblica nulla. La lezione sul repository tratta il percorso remoto e la sua verifica.

## Termini da conoscere prima

| Termine | Significato in questo corso |
|---|---|
| **Autorità** | Il registro nominato il cui proprietario decide un fatto specifico, come la conservazione approvata |
| **Branch protetto** | Un branch GitHub con regole che governano modifiche dirette e merge |
| **Pull request (PR)** | Una proposta di modifica di un branch da revisionare prima del merge |
| **Checkout locale** | I file del repository sul tuo computer |
| **Remoto** | La sede ospitata del repository collegata a un checkout locale |
| **Branch** | Una linea nominata di commit usata per isolare le modifiche proposte |
| **Commit** | Un'istantanea registrata delle modifiche selezionate con un identificatore |
| **Manifest** | Un file che registra revisioni e hash delle fonti usati per un controllo |
| **Revisione legata a una revisione** | Approvazione di una versione specifica della proposta e delle versioni delle fonti alla base |
| **Rilettura** | Riapertura dei registri pubblicati per confermare i loro valori finali |
| **Generazione aumentata dal recupero (RAG)** | Fornire testo selezionato dalle fonti a una risposta AI al momento della richiesta |
| **Embedding e database vettoriale** | Una rappresentazione numerica del testo e un archivio usato per trovare testo simile. Entrambi sono facoltativi qui |

**Usa il percorso GitHub-first quando l'accesso aziendale non è disponibile.** Completare i moduli da 1 a 4 e il progetto finale GitHub-first produce un risultato parziale del corso. Lo standard di completamento completo a due percorsi richiede gli esercizi sull'ambiente misto.

| Percorso | Accesso da organizzare prima di iniziare |
|---|---|
| **GitHub-first** | Un repository usa e getta, un maintainer, account separati per contributore e revisore, e protezione dei branch disponibile per il suo piano e la sua visibilità |
| **Ambiente misto** | Accesso GitHub-first più sandbox Confluence e Jira Cloud gestite dall'azienda, diritti di amministratore per la configurazione, account separati per contributore e proprietario, e piani che supportano i controlli dei permessi dei moduli 5 e 6 |

**Controlla i controlli del piano nelle lezioni di configurazione prima di invitare gli allievi.** Se un controllo non è disponibile, segna il suo test live come Bloccato e completa il percorso GitHub-first. Un rifiuto simulato non sostituisce un rifiuto della piattaforma.

## Moduli del corso

| # | Lezione | Artefatto del lettore |
|---|---|---|
| **1** | [Fondamenti del pilota](/articles/ai-collaboration-pilot-foundation/) | Charter, registro delle autorità, politica, matrice dei test |
| **2** | [Configurazione del repository GitHub](/articles/ai-collaboration-github-repository/) | Mappa delle fonti, proprietari, confine protetto · [Individua il proprietario dal ramo di base](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Adattatori e Actions per gli agenti](/articles/ai-collaboration-github-agents-actions/) | Adattatori, manifest, controllo della base attendibile · [Identifica la revisione controllata dalla CI](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Contributi dal browser](/articles/ai-collaboration-github-browser-workflow/) | Issue, PR revisionata, passaggio di consegne per chi non scrive codice |
| **5** | [Configurazione di Confluence e Jira](/articles/ai-collaboration-confluence-jira-setup/) | Pagine delle autorità e prove sui permessi · [Individua la restrizione nella pagina padre](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Controlla i permessi sovrapposti in Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Pubblicazione tra sistemi](/articles/ai-collaboration-confluence-jira-publication/) | Proposta corretta e registro delle pubblicazioni · [Valuta un timeout con la pagina invariata](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Recupero con la mappa prima](/articles/ai-collaboration-map-first-retrieval/) | Procedura di ricerca e valutazione RAG facoltativa · [Collega il rifiuto alla relativa traccia di recupero](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Deriva, ripristino e passaggi di consegne](/articles/ai-collaboration-drift-recovery-handoffs/) | Decisione di ripristino e verifica nuova · [Valuta un passaggio di consegne mentre il ripristino è sospeso](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Progetto finale sulla conservazione](/articles/ai-collaboration-retention-capstone/) | Due esecuzioni e accettazione indipendente · [Valuta un rifiuto con prove mancanti](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Verifica quale revisione hanno approvato i responsabili](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Verifica che i revisori siano distinti](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Come usarlo

1. **Approva i fondamenti** prima di collegare gli strumenti.
2. **Completa i moduli da 2 a 4** per il contributo su GitHub con agente di coding e con browser e chat.
3. **Completa i moduli 5 e 6** per conservare l'autorità aziendale tra i sistemi.
4. **Esegui i moduli 7 e 8** per scoperta, deriva, rifiuto, ripristino e passaggio di consegne.
5. **Consegna il progetto finale** in entrambi i percorsi e ottieni una revisione indipendente.

**Conserva ogni artefatto per il modulo successivo.** Le lezioni spiegano chi agisce, cosa cambia, quando procedere, dove vivono le prove, perché il controllo conta e come verificarlo. Gli esempi svolti sono illustrativi. I risultati attesi diventano osservazioni solo dopo che la tua sandbox produce prove.

## Scarica il laboratorio

**L'[archivio del laboratorio sintetico](/downloads/ai-collaboration-lab.zip)** contiene registri di base, un validatore Python, un runbook e dieci test unitari. Estrailo in una directory vuota e segui il modulo 1. Non effettua chiamate di rete e non richiede credenziali.

**Il validatore non è un servizio di approvazione.** Rileva la deriva dei byte delle fonti e registri incoerenti di requisiti, configurazione, proposte e runbook. Permessi live, identità, approvazione del proprietario e pubblicazione esterna richiedono test separati del corso.

## Standard di completamento

| Caso | Dimostrazione richiesta |
|---|---|
| **Modifica approvata** | Revisione e rilettura coerente della pubblicazione |
| **Contesto obsoleto** | Base modificata rifiutata |
| **Scrittura non autorizzata** | Contributore bloccato dai controlli della piattaforma |
| **Conflitto** | Il proprietario dell'autorità riconcilia le fonti |
| **Pubblicazione parziale** | Consegna incompleta ancora visibile |
| **Rifiuto dell'accesso** | Testo protetto assente da un'attività non autorizzata |
| **Ripristino** | Completamento revisionato o compensazione |
| **Passaggio di consegne** | Una sessione nuova legge le fonti in modo indipendente |

**Il completamento richiede prove osservate.** Segna i controlli mancanti come Bloccati. Un successo sintetico sostiene un altro pilota delimitato, non un'autorizzazione automatica alla produzione.

**Riga di prova di esempio, solo illustrativa:** test di scrittura non autorizzata nel percorso GitHub-first. Ruolo dell'attore: contributore. Revisione iniziale di `main`: registra il commit della sandbox. Tentativo: push diretto con una modifica sintetica innocua. Atteso: rifiuto del server. Osservato: inserisci la risposta effettiva del terminale o segna Non eseguito. Revisione finale: leggi di nuovo `main` e registra il suo commit. Prova: `github-first/03-unauthorized-write.md`. Revisore: maintainer indipendente. Non segnare questa riga come Superata finché la sandbox non fornisce la risposta e una revisione invariata.

**Confronta le verifiche dopo la pubblicazione.** Nel percorso combinato, supponi che la sorgente GitHub e la pagina Confluence mostrino la modifica approvata alla conservazione dei dati, mentre Jira punta ancora alla revisione precedente. Segna la pubblicazione come parziale e annota la revisione osservata in ogni destinazione. Chiedi al responsabile di approvare il completamento o una misura compensativa. Controlla tutte e tre le destinazioni prima di cambiare lo stato.

## Prossimi passi

**Inizia dai [Fondamenti del pilota](/articles/ai-collaboration-pilot-foundation/)**. Dopo il progetto finale, rivedi la gestione dei fornitori, i test di runtime, i segreti, il deployment e l'accesso alla produzione prima di scegliere un altro pilota. Torna a [Corsi e playbook (in inglese)](https://simeononsecurity.com/courses-and-playbooks/) per altri studi correlati.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Inizia i fondamenti del pilota
{{< /centerbutton >}}
