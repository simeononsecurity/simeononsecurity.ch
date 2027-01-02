---
title: "Lezione 1: Hermes Agent per sicurezza e automazione: profili, skill e bot spiegati"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Comprendi Hermes Agent e le sue parti, profili, skill, memoria, bot, il gateway e la board kanban, e scopri quando il modello persistente batte un agente di coding CLI per progetto."
genre: ["Intelligenza artificiale", "Automazione", "Hosting autonomo", "Sicurezza dell'IA"]
tags: ["hermes agent", "profili hermes", "bot hermes", "modalità bot", "orchestrazione di agenti IA", "multi-agente", "dispatcher kanban", "skill degli agenti", "divulgazione progressiva", "memoria persistente", "agenti IA locali", "endpoint compatibile OpenAI", "ollama", "vllm", "llama.cpp", "tailscale", "edge privato", "broker IA", "agente di coding CLI", "automazione della sicurezza", "profili degli agenti", "gateway degli agenti", "agenti pianificati", "agenti cron", "delega dei compiti", "sottoagenti", "IA self-hosted", "agentskills.io", "Model Context Protocol", "IA per home lab"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Illustrazione di diversi profili di agenti etichettati collegati a una board di coordinamento condivisa e a un endpoint di modello locale su uno sfondo scuro"
coverCaption: ""
---
[Torna al corso Hermes Agent e IA locale (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent è una piattaforma di agenti persistente, non una singola finestra di chat.** Dà a ogni assistente la propria directory home con configurazione, memoria, skill, credenziali e lavoro pianificato separati. Una singola installazione esegue diversi agenti con nome contemporaneamente e li coordina su una board condivisa.

**Un agente di coding CLI per progetto vive dentro un repository per una sessione.** Hermes conserva lo stato tra sessioni e tra progetti, consegna messaggi sulle piattaforme di chat ed esegue job pianificati da solo. Questa pagina definisce le parti, mappa i termini e mostra quando il modello persistente giustifica la configurazione extra. Le affermazioni qui derivano dalla documentazione di Hermes consultata il **21 ottobre 2026**.

<!--more-->

## Punti chiave

- **Un profilo è una home separata per l'agente**, con la propria configurazione, chiavi, memoria, skill, job cron e database.
- **Le skill si caricano on demand**, quindi la conoscenza procedurale entra nel prompt solo quando il lavoro lo richiede.
- **La memoria resta piccola e sempre presente**, mentre la ricerca nelle sessioni gestisce il richiamo illimitato.
- **Il gateway ospita un dispatcher**, che instrada le card della board al profilo indicato su ciascuna card.
- **Preferisci Hermes a un agente CLI per progetto** quando il lavoro attraversa sessioni, progetti, pianificazioni o diversi agenti coordinati.

## Prima di iniziare

**Prerequisiti:** un'installazione di Hermes funzionante e dimestichezza con la riga di comando. Ti serve un provider di modelli, locale o ospitato, raggiungibile tramite un endpoint compatibile OpenAI. Non è richiesta esperienza con kanban o con più agenti.

**Tempo stimato:** circa 15 minuti per la lettura e circa un'ora per avviare un secondo profilo e una prima card della board. **Difficoltà:** da principiante a intermedio.

**Ambito:** questa è la prima pagina della serie **Hermes Agent e IA locale: un flusso di lavoro con broker**. Copre il livello degli agenti. Le pagine successive coprono l'edge privato, il broker e i backend.

## Che cos'è Hermes Agent?

**Hermes Agent** è il prodotto. **L'agente** è l'assistente in esecuzione che ti risponde. **Un profilo** è la home persistente che l'agente legge e scrive. Tenere separati questi tre termini elimina gran parte della confusione attorno alle configurazioni multi-agente.

Un profilo è una directory home Hermes separata sotto **`~/.hermes/profiles/<name>/`**. Ognuna contiene il proprio **`config.yaml`**, **`.env`**, **`SOUL.md`**, memorie, sessioni, skill, job cron e database di stato. Hermes tratta una directory come profilo solo quando contiene un file di identità come `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` o `state.db`. Una cartella vuota lasciata dal logging viene ignorata.

Le parole attorno ai profili hanno significati precisi. Usa la tabella seguente come glossario per il resto della pagina.

| Termine | Significato |
|---|---|
| **profilo** | Una home Hermes persistente con configurazione, chiavi, memoria, sessioni, skill, cron e stato propri |
| **agente** | L'assistente live che usa un profilo. Il nome del prodotto è Hermes Agent |
| **Bot** | Un profilo mostrato nel roster della modalità Bot con un avatar e una chat fissata |
| **bot di messaggistica** | Un account Telegram, Discord o Slack collegato al gateway tramite il suo token bot |
| **sottoagente** | Un figlio di `delegate_task` con una conversazione nuova, generato per un sotto-compito di ragionamento |

*Ogni Bot è un profilo. Non ogni profilo è un Bot.* La [documentazione ufficiale sui profili](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) afferma direttamente ciascuna di queste definizioni.

## Profili: una directory separata per ogni agente {#profili-una-home-per-agente}

**Crea un profilo e diventa subito un alias di comando.** Un profilo chiamato `coder` ti dà subito `coder chat`, `coder setup` e `coder gateway start`. L'alias tiene agenti separati fuori dallo stato reciproco.

I comandi seguenti avviano un secondo profilo. Sono esempi illustrativi non testati, tratti dalla guida rapida documentata.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Usa un profilo separato per ogni agente.** Puntare due processi agente allo stesso profilo fa scrivere la memoria automaticamente a entrambi, e ciascuno carica le scritture dell'altro nel proprio prompt di sistema all'avvio della sessione. Due scrittori su una home combinano le rispettive voci in uno stato che nessuno ha scritto. La soluzione è un profilo per agente, con un provider di memoria esterno quando gli agenti devono condividere.

**Perché a chi si occupa di sicurezza o automazione importa:** profili separati danno credenziali separate e audit trail separati. Un agente di ricerca con chiavi in sola lettura e un agente di deploy con chiavi in scrittura non condividono mai un `.env`, quindi un errore in uno non raggiunge l'altro.

## Procedure caricate quando servono {#skill-conoscenza-on-demand}

**Le skill sono documenti di conoscenza on demand caricati con divulgazione progressiva.** L'agente elenca prima le skill, ne apre una quando un compito corrisponde e legge un file collegato solo quando gli serve il dettaglio. Il contenuto completo entra nel prompt solo all'ultimo passaggio, il che mantiene basso il consumo di token.

Il modello di caricamento ha tre livelli:

- **`skills_list()`** restituisce il catalogo di nomi e trigger di una riga, circa 3.000 token.
- **`skill_view(name)`** carica l'intero corpo `SKILL.md` di una skill quando il lavoro lo richiede.
- **`skill_view(name, path)`** apre un riferimento, un template o uno script collegato dentro la skill.

Le skill vivono in **`~/.hermes/skills/`**, la fonte di verità. Le skill incluse vengono seminate all'installazione e a ogni `hermes update`. Le skill installate dall'hub e quelle create dall'agente finiscono nello stesso posto, e un profilo può rinunciarvi con un marcatore `.no-bundled-skills`. Il formato segue lo [standard aperto agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), quindi una skill scritta per un host si legge su un altro.

> **Punto chiave:** le skill scalano la conoscenza senza gonfiare ogni prompt. L'agente paga il costo in token di una procedura solo quando esegue la procedura.

## Memoria contro skill

**La memoria è un archivio di fatti piccolo e sempre presente. Le skill sono procedure on demand.** Mescolare i due è un errore comune, quindi la separazione sotto conta. La memoria viaggia nel prompt di sistema a ogni turno, quindi resta minuscola. Le skill si caricano solo quando sono pertinenti, quindi contengono il materiale lungo.

| Archivio | Cosa contiene | Dimensione e caricamento |
|---|---|---|
| **`MEMORY.md`** | Fatti sull'ambiente, convenzioni, lezioni apprese | 2.200 caratteri (~800 token), sempre nel prompt |
| **`USER.md`** | Identità e preferenze dell'utente | 1.375 caratteri (~500 token), sempre nel prompt |
| **skill** | Conoscenza procedurale | Caricate on demand, nessun costo nel prompt finché non vengono aperte |
| **ricerca nelle sessioni** | Richiamo del tipo "abbiamo parlato di X" | Illimitata, ricerca full-text sulle sessioni passate |

Entrambi i file di memoria stanno in **`~/.hermes/memories/`** e vengono iniettati come snapshot congelato all'avvio della sessione. **La memoria non si compatta automaticamente.** Una scrittura oltre il limite di caratteri restituisce un errore invece di scartare voci in silenzio, quindi l'agente consolida o rimuove voci nello stesso turno e riprova. La ricerca nelle sessioni, basata sulla ricerca full-text nel database di stato, è lo strumento separato per il richiamo illimitato. La [documentazione sulla memoria persistente](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) descrive entrambi i comportamenti.

## Bot e bot di messaggistica

**Un Bot è un profilo, senza alcuna nuova primitiva da imparare.** La modalità Bot è un'interfaccia desktop sopra il profilo, quindi un Bot ha il proprio ruolo, modello, memoria, skill e avatar, tutti archiviati sotto `~/.hermes/profiles/<name>/`. La CLI raggiunge lo stesso agente con `hermes -p <bot> chat`, e le routine di un Bot compaiono in `hermes cron list`.

La parola "bot" ha due significati, quindi tienili separati:

- Un **Bot** è un profilo mostrato nel roster della modalità Bot. Costruisci uno specialista una volta e resta disponibile.
- Un **bot di messaggistica** è un account di piattaforma, come un account Telegram o Discord, collegato tramite il gateway e identificato dal suo token bot.

Un **sottoagente** non è nessuno dei due. È un figlio di `delegate_task` con una conversazione nuova, generato per un sotto-compito di ragionamento e sparito quando il sotto-compito termina. La [documentazione sulla modalità Bot](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) conferma l'equivalenza tra un Bot e il profilo che lo sottende.

## Recapito dei messaggi e assegnazione delle attività {#il-gateway-e-il-dispatcher}

**Il gateway è il processo host di lunga durata.** Consegna i messaggi delle piattaforme, esegue cron e routine e ospita il **dispatcher** kanban per impostazione predefinita. Un solo gateway possiede il dispatcher, quindi i gateway non corrono mai per generare lo stesso lavoro. Gli altri gateway per profilo disattivano il dispatcher e mantengono la consegna dei messaggi di proprietà del profilo.

Il dispatcher è un ciclo, predefinito ogni 60 secondi, con una serie costante di compiti:

- **Promuove** i task pronti e recupera le rivendicazioni obsolete o interrotte.
- **Rivendica** un task in modo atomico, così due worker non prendono mai la stessa card.
- **Genera** il profilo indicato sulla card come processo del sistema operativo a sé.

**Un assegnatario sconosciuto equivale a un abbandono silenzioso.** Una card il cui assegnatario non è un nome di profilo reale non viene mai dispatchata e resta in attesa senza errore. Ancora ogni card a un profilo tratto da `hermes profile list` prima di crearla. Questa singola modalità di errore causa più board bloccate di qualsiasi altra.

## Coordinare le attività con una bacheca Kanban {#la-board-kanban-lavoro-coordinato}

**La board trasforma diversi profili in una pipeline di lavoro.** Ogni unità di lavoro è una **card**, con un assegnatario, uno stato, genitori, figli, commenti e un passaggio di consegne. Il dispatcher abbina l'assegnatario di una card a un profilo e esegue il profilo abbinato nel workspace fissato della card, con l'identità del task impostata nel suo ambiente e un blocco di guida aggiunto al suo prompt di sistema.

Le dipendenze regolano il flusso. Una card figlia attende nel backlog finché ogni genitore non raggiunge **done**, poi viene promossa a **ready**. Il task scomposto originale resta vivo come genitore, così il suo orchestratore si sveglia per giudicare il risultato quando i figli finiscono.

Il ciclo di vita documentato porta una rivendicazione attraverso un insieme fisso di stati:

| Fase | Significato |
|---|---|
| **ready** | Promosso e in attesa di un worker libero |
| **running** | Rivendicato, un processo worker è attivo |
| **review** | Passato per un secondo controllo prima di done |
| **blocked** | In attesa di input umano o di una dipendenza esterna |
| **done / archived** | Terminale, risultato registrato |

I worker guidano la board tramite un **toolset `kanban_*`** dedicato, non eseguendo `hermes kanban` da shell. Il riepilogo di completamento di un worker è un'autodichiarazione, non un fatto verificato. Per qualsiasi cosa con effetti collaterali, come file scritti o upload, l'orchestratore o una corsia di revisione ricontrolla l'output in modo indipendente prima che il lavoro sia definitivo. Il [riferimento Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) documenta la board, il ciclo di vita e il toolset.

## Quando Hermes Agent batte un agente CLI per progetto {#quando-hermes-batte-un-agente-cli-per-progetto}

**Un agente di coding CLI per progetto è limitato a un repository per una sessione.** È lo strumento giusto per modifiche mirate dentro un checkout. Hermes aggiunge persistenza, pianificazione, messaggistica e coordinamento multi-agente, al costo di più configurazione. Scegli in base alla forma del lavoro, non al marchio.

| Carico di lavoro | Si adatta meglio | Perché |
|---|---|---|
| **Modifiche una tantum in un singolo repo** | Agente CLI per progetto | Limitato alla sessione, nessuna infrastruttura permanente |
| **Lavoro ripreso tra sessioni** | Profilo Hermes | Memoria e skill persistono nella home del profilo |
| **Diversi agenti su un task condiviso** | Board kanban Hermes | Card durevoli, genitori e dispatch a proprietario unico |
| **Job pianificati o ricorrenti** | Cron e routine Hermes | I job girano sotto il gateway senza una persona presente |
| **Consegna su piattaforme di chat** | Bot di messaggistica Hermes | Il gateway instrada Telegram, Discord o Slack |
| **Credenziali separate per ruolo** | Profili Hermes | Ogni home ha il proprio `.env` e audit trail |

*Per una visione incentrata sul modello del software attorno a una chiamata al modello, vedi la guida complementare sugli harness degli agenti in [Passi successivi](#next-steps).* La regola breve: ricorri a Hermes quando stato, pianificazione, isolamento o coordinamento durano più di una singola sessione. Mantieni un agente CLI per progetto per compiti limitati dentro un repo.

## Dove si inseriscono i modelli locali

**Un profilo risolve il suo modello da `config.yaml`, quindi l'endpoint è configurazione, non codice.** Hermes parla con qualsiasi endpoint compatibile OpenAI tramite `provider: "custom"`, e gli alias `ollama`, `vllm` e `llamacpp` mappano allo stesso percorso custom con un `base_url`. Un solo base URL serve ogni modello elencato dall'endpoint.

La serie impila quattro livelli. L'agente sta in cima e ogni livello sottostante nasconde una preoccupazione a quello sopra:

- **Agenti** sono i profili Hermes e i Bot descritti in questa pagina.
- **Edge privato** è **Tailscale Aperture**, un gateway con identità tailnet e senza porte pubbliche, quindi solo i dispositivi sulla tua tailnet lo raggiungono.
- **Broker** è un endpoint unico, indipendente dal backend e compatibile OpenAI, davanti a diversi server di modelli.
- **Backend** sono i processi di servizio, come Ollama, vLLM, llama.cpp o Strata, uno per endpoint.

Un edge pubblico come LiteLLM è fuori dall'ambito di questa serie, che usa invece il percorso privato, solo tailnet. Lo snippet di profilo seguente punta un agente a un edge privato. È un esempio illustrativo non testato e ogni valore tra parentesi angolari è un segnaposto.

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**Fissa i valori reali quando l'endpoint li riporta in modo insufficiente.** Un edge compatibile OpenAI a volte pubblicizza una finestra di contesto errata o si aspetta `/v1/chat/completions` mentre un profilo usa per impostazione predefinita una messages API. Imposta `model_overrides.<provider>.<model>.context_window` e `model.api_mode: chat_completions` per eliminare le congetture. Una card kanban che passa `model=` o `provider=` sovrascrive il profilo per quella singola card.

## Esempio pratico: distribuire il lavoro a due profili

**Lo schema è una card genitore e un figlio vincolato.** Un profilo di ricerca raccoglie le fonti, poi un profilo scrittore redige dalla ricerca completata. Il figlio resta nel backlog finché il genitore non raggiunge done.

Questi comandi sono esempi illustrativi non testati. Sostituisci ogni segnaposto e non incollare mai un host, una chiave o un percorso utente reale in una card.

```bash
hermes kanban create "Ricerca: fonti del corpus di recupero" \
  --assignee researcher

hermes kanban create "Bozza: guida all'ingestione del corpus" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Dentro un agente orchestratore, lo stesso flusso gira come chiamate di strumenti invece che come verbi CLI. L'agente chiama `kanban_create` per il genitore, cattura l'id restituito, poi chiama `kanban_create` per il figlio con l'id catturato in `parents`. Lo scrittore legge la ricerca tramite il proprio `kanban_show`, che restituisce il passaggio di consegne del genitore da trattare come verità di riferimento.

Avvia l'host che esegue la board con i comandi seguenti. Sono esempi illustrativi non testati.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Risultato atteso:** la card dello scrittore resta nel backlog, poi viene promossa a ready nel momento in cui la card del ricercatore raggiunge done, e il dispatcher genera il profilo scrittore nel workspace della card.

### Verifica il primo passaggio di consegne

Le schede di ricerca e scrittura qui sopra formano una **sequenza**. All’inizio solo una scheda è pronta. Per rappresentare su carta il lavoro in parallelo, disegna una seconda scheda di ricerca indipendente per le condizioni di licenza, accanto a quella per la verifica della fonte. Chi scrive deve attendere entrambi i risultati. Se la verifica della fonte termina per prima, mancano ancora i dettagli sulle autorizzazioni.

Prima di scrivere, collega ogni passaggio di consegne a un brano della fonte. Una scheda segnata come completata con un documento inaccessibile lascia la relativa affermazione senza verifica.

## Risoluzione dei problemi

Modalità di errore comuni, ciascuna formulata in modo che tu la riconosca prima che ti costi un'ora.

- **Assegnatario sconosciuto, card bloccata.** Una card il cui assegnatario non è un profilo reale non viene mai dispatchata e non mostra alcun errore. Controlla il nome con `hermes profile list` prima di creare la card.
- **La riga di stato è in ritardo rispetto alla realtà.** Un gateway segnala inattivo mentre un worker completa il suo turno finale, e il dispatcher recupera un worker finito solo dopo un breve ritardo. Leggi l'evento terminale del task, non la riga di stato, per confermare che un'esecuzione sia terminata.
- **Il completamento autodichiarato non è verifica.** Un riepilogo `kanban_complete` è un'affermazione. Per effetti collaterali esterni, richiedi un percorso, un URL o un id e ispezionalo prima di dichiarare il lavoro concluso.
- **Prompt di approvazione su file protetti.** Scrivere in `.env` o nella configurazione del provider attiva un prompt di approvazione del comando, e un worker headless si blocca. Tieni i worker lontani dai file protetti a meno che il task non li richieda, e non lasciare mai che un worker digiti un segreto.
- **Due agenti, una home.** Condividere un profilo tra processi combina la memoria scritta automaticamente in uno stato che nessuno ha scritto. Dai a ogni agente il proprio profilo.
- **L'endpoint riporta male il contesto o la modalità API.** Un edge compatibile OpenAI pubblicizza una finestra errata o si aspetta un percorso diverso, producendo fallback silenziosi o 404. Fissa esplicitamente `context_window` e `api_mode`.
- **Scrittura della memoria rifiutata.** Una scrittura di memoria oltre il limite restituisce un errore invece di scartare voci. Consolida o rimuovi voci nello stesso turno, poi riprova.

## Passi successivi {#next-steps}

Ora conosci le parti di Hermes Agent e il punto in cui il modello persistente giustifica la sua configurazione. Continua con il resto della serie e le guide correlate qui sotto.

- Costruisci un roster e distribuisci il lavoro in [Bot e profili Hermes: un flusso di lavoro fan-out (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Metti un endpoint davanti a diversi server di modelli in [Il broker IA compatibile OpenAI (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Aggiungi l'edge privato solo tailnet in [Tailscale Aperture come gateway IA locale (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Leggi l'architettura completa in [Hermes Agent e IA locale: un flusso di lavoro con broker (in inglese)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Confronta il software attorno a una chiamata al modello in [I migliori harness per agenti IA](/articles/best-ai-agent-harnesses/).
- Scrivi le regole del repository che i tuoi agenti leggono in [Scrivere AGENTS.md e CLAUDE.md per gli agenti di coding](/articles/effective-ai-agents-md-context/).
- Parti dalle basi nel [corso pratico sul flusso di lavoro con l'IA](/effective-ai-course-start/).

Continua con [Lezione 2: scegliere un backend](/hermes-local-ai-broker-course/02-choose-a-backend/).
