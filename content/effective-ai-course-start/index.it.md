---
title: "Corso pratico sui flussi con l’IA: codice, test e passaggio di consegne"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Usa ChatGPT e gli agenti di programmazione per delimitare un compito, provare una modifica in un laboratorio locale e verificare il passaggio a una nuova sessione tramite sorgente e output."
educationallevel: "Principiante"
genre: ["Intelligenza artificiale", "Ingegneria del software", "Produttività"]
tags: ["corso sui flussi di lavoro AI", "come usare l'AI in modo efficace", "corso ChatGPT", "corso Claude", "Codex CLI", "Claude Code", "OpenCode", "server MCP", "agenti AI", "gestione della finestra di contesto"]
course_landing: true
course_keywords: ["flusso di lavoro AI", "ChatGPT", "Claude Code", "server MCP", "gestione della finestra di contesto"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Un percorso pratico di corso sull'AI che collega un progetto di chat, un repository di codice, uno strumento, una revisione e un risultato finale"
coverCaption: ""
---

**Impara un flusso di lavoro affidabile per il lavoro assistito dall'AI.** Inizia con un compito di chat innocuo. Poi usa lo stesso progetto fittizio di officina per impostare il contesto, modificare un piccolo programma, verificare informazioni esterne, delegare una revisione e verificare un risultato finito.

## A chi serve questo corso

**Inizia qui se usi ChatGPT o Claude e vuoi lavorare in modo più affidabile.** Le lezioni 1 e 2 non richiedono codice né terminale. Un agente di coding è un assistente AI con accesso ai file di progetto e agli strumenti. La lezione 0 prepara il laboratorio locale prima delle lezioni sul repository. La [lezione di configurazione](/articles/effective-ai-course-setup/) fornisce i comandi e un percorso di ripristino.

**Prevedi da sette a dieci ore** per tutte le lezioni e la pratica, più 90-120 minuti per il progetto finale. Usa dati sintetici. Un account di chat e un agente di coding disponibile bastano per il percorso pratico. Non ti servono account per ogni prodotto citato nel corso.

**Il percorso di studio** usa un account di chat, Python e Git locali, fonti dal browser e chat separate al posto dei sotto-agenti nativi. Segnala come non eseguite le fasi su MCP e agenti di coding quando l'accesso non è disponibile. Questo percorso insegna il metodo e i controlli locali senza dichiarare un uso pratico degli strumenti che non risulta dai registri.

| Percorso | Da dove iniziare | Registro di completamento |
|---|---|---|
| **Introduzione nel browser** | Lezioni 1 e 2 | Solo artefatti di chat, non il completamento del corso |
| **Corso di studio** | Lezione 0, poi lezioni da 1 a 10 e 12 | Controlli manuali del laboratorio, fonte dal browser, operatore simulato, strumenti non disponibili segnati come non eseguiti |
| **Corso connesso** | Lezione 0, poi lezioni da 1 a 10 e 12 | Modifica osservata dell'agente di coding, lettura MCP, sessione di un operatore e controlli locali |

**La lezione 11 è facoltativa su entrambi i percorsi completi.** Completa la lezione 0 prima della lezione 3 anche se hai iniziato nel browser. Un registro di studio e un registro connesso descrivono prove diverse, non punteggi di superamento diversi.

## Cosa costruirai

**Il progetto pratico condiviso** è un'officina fittizia. Un progetto di chat conserva il calendario approvato. Un laboratorio Python scaricabile riporta il conteggio delle attività dell'officina. La lezione 5 aggiunge un filtro di stato. Il progetto finale parte da un laboratorio nuovo e aggiunge un report JSON che un altro programma può leggere. Python 3.10 o successivo supporta la soluzione di riferimento della lezione 5. L'[archivio del laboratorio iniziale](/downloads/effective-ai-course-lab.zip) contiene file sorgente, test, due requisiti separati e istruzioni di ripristino.

| Fase | Artefatto del lettore |
|---|---|
| **Chat** | Calendario sintetico, istruzioni di progetto, promemoria corretto |
| **Repository** | Breve `AGENTS.md`, puntatore facoltativo a `CLAUDE.md`, pacchetto di attività |
| **Strumenti** | Registro di lettura MCP o controllo dichiarato su una fonte dal browser |
| **Agenti** | Breve report dell'operatore e decisione di integrazione |
| **Consegna** | Diff del report JSON, test, registro d'uso, passaggio di consegne in una sessione nuova |

## Lezioni del corso

| # | Lezione | Concludi con |
|---|---|---|
| **0** | [Prepara il laboratorio del corso](/articles/effective-ai-course-setup/) | Cartella di pratica sicura e baseline superata |
| **1** | [Usa l'AI con un flusso di lavoro affidabile](/articles/effective-ai-workflow-foundations/) | Email corretta e registro di revisione |
| **2** | [Progetti ChatGPT e Claude: verifica contesto e condivisione](/articles/effective-ai-chat-projects/) | Fonti del progetto, prova in una nuova chat e verifica della condivisione |
| **3** | [Scrivi il contesto del repository con AGENTS.md](/articles/effective-ai-agents-md-context/) | Mappa del progetto e confine delle fonti |
| **4** | [Scrivi i pacchetti di attività](/articles/effective-ai-task-packets/) | Richiesta di attività di codice delimitata |
| **5** | [Esegui la prima attività con un agente di coding](/articles/effective-ai-coding-agent-first-task/) | Modifica circoscritta, diff e risultato dei test |
| **6** | [Controlla la finestra di contesto](/articles/effective-ai-context-window-management/) | Passaggio di consegne compatto provato in una sessione nuova |
| **7** | [Collega e prova MCP](/articles/effective-ai-mcp-server-setup/) | Registro di lettura da strumento e di rimozione |
| **8** | [Verifica l'output dell'AI](/articles/effective-ai-output-verification/) | Registro di fonte, diff, test, privacy e costo |
| **9** | [Delega agli agenti](/articles/effective-ai-agent-delegation/) | Un report indipendente dell'operatore e una nota di integrazione |
| **10** | [Esegui cicli di obiettivi delimitati](/articles/effective-ai-bounded-agent-loops/) | Contratto di retry e passaggio di consegne in caso di errore · [Controlla quale comando ha avuto esito positivo](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Valuta gli agenti specializzati](/articles/effective-ai-specialized-agent-evaluation/) | Foglio di lavoro facoltativo sugli accessi e decisione sul pilota |
| **12** | [Completa il progetto finale](/articles/effective-ai-capstone/) | Report JSON verificato e passaggio di consegne nuovo · [Prova uno stato assente nei dati iniziali](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Verifica i tipi dei conteggi JSON](/articles/effective-ai-capstone/#verify-json-count-types) |

**Segui l'ordine al primo passaggio.** La lezione facoltativa sugli agenti specializzati ti aiuta a valutare strumenti persistenti come OpenClaw e Hermes Agent. Non serve per eseguire il progetto finale.

## Strumenti trattati

**ChatGPT e Claude** compaiono nelle lezioni su progetto e fonti. **Codex nell'app desktop ChatGPT, Codex CLI, Claude Code CLI e OpenCode** compaiono nella prima attività di coding. Le lezioni successive trattano `AGENTS.md`, `CLAUDE.md`, server MCP, agenti operatore, finestre di contesto, cicli di obiettivi e piattaforme di agenti specializzati.

| Superficie | Esegue l'attività pratica | Migliore impiego in questo corso |
|---|---|---|
| **Progetto di chat ChatGPT o Claude** | Chat con fonti di progetto caricate | Bozza dell'officina e controlli delle fonti |
| **Codex desktop o CLI** | Attività dell'agente in uno spazio di lavoro locale o ospitato scelto | Modifica del repository, diff e test |
| **Claude Code CLI** | Sessione dell'agente aperta dalla cartella del laboratorio | Modifica del repository e revisione dell'operatore |
| **OpenCode TUI** | Sessione dell'agente con provider scelto e progetto locale | Modifica del repository con scelta del provider |
| **OpenClaw o Hermes Agent** | Runtime persistente separato dell'agente, in base all'host configurato | Valutazione facoltativa di trigger, memoria e accessi |

**Scegli una superficie di coding per il laboratorio.** Controlla lo spazio di lavoro attivo, il provider, le impostazioni dei permessi e l'esecuzione locale o remota prima di condividere file. La [prima attività di coding](/articles/effective-ai-coding-agent-first-task/) indica il percorso di avvio. La [lezione sugli agenti specializzati](/articles/effective-ai-specialized-agent-evaluation/) tratta i runtime persistenti.

**La scelta dettagliata dei prodotti ha già le sue guide.** Usa il [confronto degli agenti di coding CLI](/articles/cli-coding-agents-comparison/) e il [confronto degli agenti di coding GUI](/articles/gui-coding-agents-comparison/) del sito se ti serve una scelta di prodotto più ampia. Questo corso mantiene il percorso principale concentrato su un solo piccolo progetto.

## Standard di completamento

**Completa l'artefatto di ogni lezione e controllalo.** Il progetto finale richiede sette punti di controllo: brief del progetto, mappa del repository, fonte esterna, revisione dell'operatore, modifica circoscritta, test indipendenti e passaggio di consegne nuovo. Registra i risultati osservati separatamente dagli esempi attesi. Segna una fase come non eseguita quando usi un percorso alternativo.

**Un risultato connesso completo** include un diff di codice limitato ai file consentiti, test superati, un conteggio predefinito di 4, JSON valido con due attività aperte e due completate, un errore per un formato non valido e una sessione nuova che indica fonte e risultato. Un messaggio di uno strumento o di un agente configurato da solo non supera un punto di controllo.

Al passaggio di consegne, chiedi alla nuova sessione di indicare il file del laboratorio e il requisito prima di aprire la modifica. Confronta la risposta con il requisito registrato, poi verifica i tre risultati del progetto finale usando gli esiti salvati dei comandi. Se mancava una funzione, mostra le prove alternative e indica quale punto del percorso connesso resta da verificare.

**Ripeti la verifica del passaggio di consegne dopo una modifica.** Il passaggio di consegne riporta un controllo JSON riuscito, ma il registro dei comandi precede l’ultima modifica. Lascia aperto il controllo. Ripetilo sulla revisione finale e registra il comando e il codice di uscita. Aggiorna il passaggio di consegne affinché la sessione successiva sappia quale revisione ha superato il controllo.

## Continua dopo questo corso

**Questo corso insegna l'uso base in un solo piccolo repository.** Il [Corso di implementazione della collaborazione AI](/ai-collaboration-course-start/) tratta l'autorità di team e la pubblicazione su GitHub, Confluence e Jira. Il laboratorio sulla conservazione, i permessi e il lavoro di ripristino iniziano dopo che conosci il flusso di lavoro di questo corso. Il [framework di collaborazione AI](/articles/one-source-many-tools-ai-collaboration-framework/) spiega la proprietà delle fonti in senso più ampio.

**Inizia dalla [Configurazione del corso](/articles/effective-ai-course-setup/)**. Torna a [Corsi e playbook (in inglese)](https://simeononsecurity.com/courses-and-playbooks/) per altri percorsi di studio.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Inizia la configurazione del corso
{{< /centerbutton >}}
