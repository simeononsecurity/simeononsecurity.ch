---
title: "Backup e ripristino di Headscale su un server sostitutivo"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Esegui il backup di Headscale con SQLite, ripristinalo su un host isolato e verifica connessioni, DNS e rotte."
genre: ["Sicurezza di rete", "Hosting autonomo"]
tags: ["Headscale", "SQLite", "ripristino di emergenza", "instradamento di sottoreti"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Due chassis per server con una copia protetta del database in transito verso lo chassis sostitutivo."
coverCaption: ""
---

Il tuo server Headscale si guasta. I dispositivi registrati si riconnetteranno dopo il trasferimento del backup di SQLite su un altro server? Ripristina insieme il database, la configurazione e le chiavi del server. Poi riattiva l'URL di controllo originale su un server sostitutivo isolato e verifica i dispositivi rispetto ai risultati di riferimento.

Questa esercitazione di backup e ripristino di Headscale ti dà un tempo di ripristino, l'elenco delle verifiche superate dal server sostitutivo e l'esito del ritorno al server originale. Usa dati di laboratorio e client di laboratorio già registrati per tenere l'esercitazione fuori dalla tailnet di produzione.

## Prepara l'esercitazione di ripristino

Usa due server Linux o macchine virtuali con la stessa versione di Headscale, un nome host di controllo riservato al laboratorio e un certificato TLS attendibile per quel nome. Se intendi conservare la proprietà numerica dei file, usa gli stessi ID utente e gruppo per il servizio sui due server. Annota la versione e il tipo di installazione. I comandi qui sotto presuppongono un pacchetto Linux standard con systemd. Se usi contenitori, arresta il contenitore di Headscale e salva la configurazione e i dati montati sul server. [Requisiti di installazione di Headscale](https://headscale.net/stable/setup/requirements/)

Tieni entrambi i server, i client, il router di sottorete e il servizio di prova in un laboratorio isolato. Colloca il servizio di prova su una sottorete priva di accesso diretto dai client. Limita l'accesso all'infrastruttura esterna. Usa un relay di laboratorio se serve alla topologia. Registra prima i due client di prova e il router di sottorete sul server di origine. Mantieni intatto il loro stato locale di Tailscale per tutta l'esercitazione.

Prima di arrestare il server di origine, annota **l'ID e l'indirizzo IP nella tailnet** di ogni nodo, il nome MagicDNS di un nodo corrispondente e una rotta di sottorete approvata. Verifica che un client raggiunga il servizio in ascolto e che all'altro venga negato l'accesso. Dal client a cui è stato negato l'accesso, verifica l'esito di una prova separata consentita verso lo stesso server applicativo attraverso il router, per esempio una richiesta a una seconda porta. Ripeti tutte e tre le prove dopo la commutazione e dopo il ritorno al server originale.

## Salva SQLite e l'identità del server

Conserva insieme i **componenti dello stesso backup**. Individua i percorsi nella configurazione dell'installazione in uso prima di creare l'archivio.

| Cosa includere | Cosa verificare |
|---|---|
| SQLite e directory dei dati | Il percorso configurato del database, gli eventuali file di giornale e la chiave Noise. Includi la chiave del relay integrato se è abilitato. |
| Configurazione e criteri di accesso | Includi i criteri se sono memorizzati in un file e l'eventuale file dei record DNS aggiuntivi. I criteri memorizzati nel database vengono copiati con SQLite. Salva separatamente i file referenziati al di fuori delle directory standard. |
| Dipendenze del punto di accesso | Conserva la configurazione del proxy inverso, il materiale TLS attendibile o la procedura di emissione e il record DNS di laboratorio. Documenta le impostazioni specifiche del servizio, le regole del firewall e chi gestisce ogni dipendenza. |

Le [istruzioni di backup di Headscale](https://headscale.net/stable/setup/upgrade/) indicano di arrestare il servizio e copiare entrambe le directory standard. Arresta anche qualsiasi altro processo che scriva nel database. Nella modalità di registrazione preventiva (WAL) di SQLite, una modifica confermata potrebbe trovarsi ancora nel WAL. Conserva l'eventuale file WAL accanto al database corrispondente. [Registrazione preventiva in SQLite](https://sqlite.org/wal.html)

Sul server di origine, usa un account con accesso a sudo. Questi comandi creano una directory privata e archiviano i percorsi standard. Se un percorso del backup è un collegamento simbolico, salva anche la sua destinazione. I comandi di backup si interrompono in caso di errore. Se falliscono dopo l'arresto di Headscale, esamina l'errore e riavvia il server di origine prima di riprogrammare l'esercitazione.

```bash
(
  set -e
  umask 077
  backup_dir=$(mktemp -d)
  printf '%s\n' "$backup_dir"
  sudo systemctl stop headscale
  sudo tar --numeric-owner -C / -cpf - etc/headscale var/lib/headscale \
    > "$backup_dir/headscale.tar"
  cd "$backup_dir"
  sha256sum headscale.tar > headscale.tar.sha256
  tar -tf headscale.tar
)
```

Confronta l'elenco dei contenuti dell'archivio con l'inventario. Conserva l'archivio, la somma di controllo e le dipendenze salvate a parte su uno spazio di archiviazione cifrato esterno al server e ad accesso limitato. Una somma di controllo rileva modifiche accidentali quando la confronti con una copia attendibile. L'archivio contiene chiavi private e potrebbe contenere credenziali. Tieni fermo il server di origine durante la commutazione e conservane lo stato originale per il ritorno al server originale.

## Ripristina sul server sostitutivo

Avvia il cronometro del ripristino quando dichiari il server di origine non disponibile. Includi nel tempo misurato il recupero dell'archivio e la preparazione del sostituto se avvengono dopo quel momento. Annota se il server sostitutivo era già stato predisposto.

1. Copia il backup completo in una directory privata del server sostitutivo isolato. Installa la stessa versione di Headscale. Un aggiornamento di Headscale può migrare il database. Programma quindi il cambio di versione come esercitazione separata. [Ordine di aggiornamento di Headscale](https://headscale.net/stable/setup/upgrade/)
2. Arresta Headscale sul server sostitutivo. Sposta altrove le directory iniziali `/etc/headscale` e `/var/lib/headscale`, se presenti. Ripristina in directory vuote per evitare di mescolare vecchi file di database o di giornale con quelli ripristinati.
3. Sul server sostitutivo, esegui i comandi seguenti dalla directory privata che contiene il backup. L'estrazione viene eseguita solo se la somma di controllo è valida.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Ripristina le dipendenze esterne. Verifica proprietà e accesso con l'account del servizio sul server sostitutivo, incluso l'accesso in scrittura alla directory di SQLite. Accertati che le chiavi e i criteri configurati siano presenti. La [guida alla configurazione di Headscale](https://headscale.net/stable/ref/configuration/) spiega come trovare le impostazioni della versione in uso. Con Headscale fermo, copia la directory ripristinata del database in una posizione separata con accesso in scrittura ed esegui `PRAGMA quick_check;` sulla copia con l'interfaccia a riga di comando di SQLite. Il risultato atteso è `ok`.
5. Fai puntare il **record DNS di controllo riservato al laboratorio** al server sostitutivo. Mantieni la stessa `server_url` ed escludi il server di origine dal punto di accesso. Lascia scadere le risposte DNS memorizzate nella cache del laboratorio.
6. Sul server sostitutivo, convalida la configurazione e avvia Headscale. Fermati ed esamina l'errore se uno dei due comandi fallisce.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Verifica dai client che il nome host di controllo li porti al server sostitutivo e che il certificato TLS sia attendibile. Poi consulta i registri del server sostitutivo e gli elenchi di nodi e rotte. Il controllo di integrità del database e questi comandi sul server offrono una prima valutazione. Le prove dai client stabiliscono se la rete ripristinata funziona.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Verifica riconnessioni, DNS, rotte e criteri di accesso

Usa entrambi i client già registrati. Se necessario, riavvia i loro demoni Tailscale per forzare nuove sessioni, senza disconnettere o registrare di nuovo i client. Annota ogni intervento necessario sui client. Il traffico tra nodi e i criteri in uso prima del guasto possono rimanere attivi durante un'interruzione del server di controllo perché i client conservano in cache lo stato della rete. Conferma la presenza di nuove sessioni di controllo sul server sostitutivo prima di contare le riconnessioni. [Comportamento di Tailscale quando il server di coordinamento è indisponibile](https://tailscale.com/docs/reference/coordination-server-down)

| Verifica | Evidenza da registrare |
|---|---|
| **Riconnessione** | Il server sostitutivo mostra attività recente dei client. Confronta gli ID e gli indirizzi IP originali dei nodi. Annota quanti client si sono riconnessi sul totale e se qualcuno ha dovuto accedere di nuovo. |
| **DNS** | Esegui `getent ahostsv4` con il nome MagicDNS completo del nodo corrispondente da un client Linux. Confronta la risposta con l'IP del nodo annotato. Se usi DNS suddiviso o record aggiuntivi, esegui una query di esempio per ciascun tipo in uso. [DNS di Headscale](https://headscale.net/stable/ref/dns/) |
| **Rotta di sottorete** | Confronta i prefissi approvati con quelli effettivamente serviti usando `headscale nodes list-routes`. Dal client autorizzato, invia una richiesta all'applicazione dietro il router e controlla il corpo della risposta. I client Linux devono avere l'accettazione delle rotte abilitata. [Rotte di sottorete di Headscale](https://headscale.net/stable/ref/routes/) |
| **Criteri di accesso** | Apri una nuova connessione da ogni client allo stesso servizio in ascolto. La richiesta autorizzata dovrebbe riuscire e quella negata dovrebbe fallire entro il tempo di attesa scelto. Conferma la rotta del client non autorizzato ed esegui una prova separata consentita prima di attribuire il fallimento ai criteri di accesso. [Criteri di accesso di Headscale](https://headscale.net/stable/ref/policy/) |

Per verificare un servizio, usa un URL di prova dietro il router con una risposta nota. Sostituisci l'indirizzo e la porta dell'esempio con i valori del laboratorio. Esegui il comando da ogni client e annota il risultato. Lo scadere del tempo di attesa, da solo, non identifica la causa.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Ferma il cronometro del ripristino dopo aver superato tutte le verifiche richieste. Annota data e ora dell'archivio e l'ultima modifica nota sul server di origine. Controlla cosa è successo dopo la copia, in particolare la rimozione di nodi, le nuove registrazioni, le approvazioni di rotte, le modifiche ai criteri e le rotazioni delle chiavi. Applica le correzioni necessarie prima di esporre qualsiasi servizio di produzione ripristinato.

## Torna al server originale

Avvia un cronometro separato quando decidi di tornare al server originale. Arresta il server sostitutivo e rimuovilo dal punto di accesso del laboratorio. Fai puntare di nuovo il record DNS o la destinazione del proxy al server originale e avvia il servizio originale con i dati conservati. Attendi che scadano le risposte DNS del punto di accesso memorizzate nella cache. Conferma la presenza di nuove sessioni di controllo sull'istanza originale e ripeti le prove di DNS, rotte e criteri di accesso prima di fermare il cronometro.

Se il server originale è andato perso, puntare di nuovo il record DNS verso quel server non ripristinerà il servizio. Usa un altro server pulito con il backup salvato e la stessa versione del software. Se il server sostitutivo ha accettato modifiche dopo la commutazione, riconciliale prima del ritorno. Mantieni un solo server attivo sul punto di accesso di controllo durante il passaggio.

## Registra il risultato dell'esercitazione

Il 29 dicembre 2026 ho svolto l'esercitazione con Headscale v0.29.9, SQLite e Tailscale v1.106.6. Ho usato spazi dei nomi di rete e directory dei dati separati per l'istanza originale e quella sostitutiva in un'unica macchina virtuale Linux senza connessione esterna. Un indirizzo IP flottante ha mantenuto invariato l'URL di controllo HTTP. Ho riavviato Tailscale sui nodi registrati senza modificare il loro stato locale.

| Verifica | Risultato osservato |
|---|---|
| Riconnessione dei client | Si sono riconnessi 3 nodi su 3 in entrambe le direzioni. I due client e il router di sottorete hanno conservato gli ID dei nodi e gli indirizzi IP nella tailnet, senza accedere di nuovo. |
| MagicDNS | Dopo il ripristino e il ritorno all'istanza originale, entrambi i client hanno risolto il nome MagicDNS completo del router nel suo indirizzo IP originale nella tailnet. |
| Rotta di sottorete | Il prefisso ripristinato è rimasto approvato e attivo. Il client autorizzato ha raggiunto l'applicazione dietro il router dopo entrambe le commutazioni. |
| Criteri di accesso | Dopo entrambe le commutazioni, il client non autorizzato ha esaurito il tempo di attesa sulla porta con restrizioni ed è riuscito a raggiungere una porta consentita sullo stesso server applicativo. |
| Tempo di ripristino | **36,01 secondi** dalla dichiarazione dell'interruzione al superamento di tutte le verifiche sull'istanza sostitutiva. Anche la verifica della somma di controllo dell'archivio e il controllo di integrità di SQLite sono riusciti. |
| Esito del ritorno all'istanza originale | **72,12 secondi** per tornare all'istanza originale e superare le stesse verifiche. |

I tempi provengono da una sola esecuzione completa, con l'istanza sostitutiva già predisposta e un archivio locale. Un tempo di attesa più breve aveva interrotto un'esecuzione precedente durante le prove TCP attraverso il router. Nel laboratorio ho interrogato direttamente MagicDNS. L'integrazione con il risolutore del sistema, le modifiche DNS del punto di accesso, TLS e l'inoltro tramite relay richiedono verifiche separate.

Conserva i tempi di ripristino e di ritorno al server originale assieme all'inventario del backup e ai risultati delle prove. Usa le stesse verifiche nell'esercitazione successiva per confrontare i tempi e individuare eventuali perdite di copertura. Se devi decidere chi gestirà il piano di controllo, consulta il [confronto tra Tailscale e Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
