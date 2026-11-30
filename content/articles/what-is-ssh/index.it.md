---
title: "Guida a SSH: accesso remoto sicuro, chiavi e trasferimento di file"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Scopri cosa fa SSH, come creare chiavi, verificare le chiavi host, trasferire file e gestire le impostazioni di client e server."
tags: ["SSH", "Secure Shell", "accesso remoto", "gestione remota", "crittografia", "autenticazione", "integrità dei dati", "portabilità", "trasferimento di file", "SCP", "SFTP", "chiavi SSH", "Ed25519", "configurazione SSH", "host noti", "protocollo di rete", "esecuzione remota di comandi", "OpenSSH", "autenticazione a due fattori", "crittografia a chiave pubblica", "indirizzo IP", "nome di dominio", "terminale", "prompt dei comandi", "sicurezza", "amministratori di sistema", "sviluppatori", "metodi di autenticazione", "tunneling"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "Un'illustrazione mostra una persona che si collega in modo sicuro a un server tramite SSH."
coverCaption: ""
---

**Che cos’è SSH e come si usa?**

**SSH** (Secure Shell) è un protocollo di rete per l’accesso remoto crittografato, l’esecuzione di comandi, il port forwarding e il trasferimento di file. Un client SSH si collega a un server SSH attraverso una rete non attendibile. Il server dimostra la propria identità con una chiave host; quindi l’utente si autentica con una password, una chiave pubblica o un altro metodo configurato.

Il [manuale OpenBSD `ssh(1)`](https://man.openbsd.org/ssh) descrive il client come uno strumento per comunicazioni crittografate sicure tra host non attendibili. Questa guida si concentra su **OpenSSH**, l’implementazione presente in molti sistemi Linux, macOS, BSD e Windows.

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**Livello:** Principiante. **Tempo:** 15 minuti.

## Punti chiave

- SSH controlla la chiave host del server prima dell’autenticazione dell’utente.
- Una chiave Ed25519 protetta da una passphrase è il punto di partenza consigliato per i nuovi utenti.
- Usa `ssh` per i comandi remoti, `scp` per copiare file e `sftp` per i trasferimenti interattivi.
- Prova una nuova chiave in una sessione separata prima di disattivare l’autenticazione con password.

## Prima di iniziare

- Installa un client OpenSSH sul computer locale.
- Procurati il nome host o l’indirizzo IP del server, il nome dell’account, la porta SSH e un metodo di autenticazione approvato.
- Ottieni l’impronta della chiave host del server da una console attendibile, un registro dell’amministratore o un’altra fonte indipendente.
- Mantieni disponibile una sessione esistente con password o una console locale quando installi una chiave pubblica o modifichi le impostazioni del server.

I comandi shell di questa guida usano la sintassi POSIX su Linux, macOS, BSD o ambienti compatibili. Gli utenti OpenSSH su Windows devono adattare percorsi e comandi per i permessi a PowerShell o WSL. Esegui i comandi client sul computer locale. Esegui quelli server, incluso `sshd -t`, sul server SSH con accesso alla configurazione e alle chiavi host.

## SSH in breve

| Attività | Strumento | Risultato |
|---------|-----------|-----------|
| **Accesso remoto** | `ssh` | Aprire una shell o eseguire un comando su un host remoto |
| **Creazione delle chiavi** | `ssh-keygen` | Creare una chiave privata e la corrispondente chiave pubblica |
| **Copia di file** | `scp` | Copiare file tramite una connessione SSH |
| **Trasferimento interattivo** | `sftp` | Esplorare e trasferire file tramite SFTP |
| **Impostazioni client** | `~/.ssh/config` | Salvare opzioni di connessione per ogni host |
| **Impostazioni server** | `/etc/ssh/sshd_config` | Configurare il demone OpenSSH |

*Il canale crittografato protegge il trasporto. Verifica comunque la destinazione, limita le chiavi e controlla ogni comando remoto.*

## Vantaggi di SSH

SSH separa l’**autenticazione dell’host** dall’**autenticazione dell’utente**. Il client controlla la chiave host del server, la sua identità crittografica. Il server verifica quindi la password dell’utente, la chiave pubblica o un altro metodo consentito.

1. **Sicurezza**: SSH crittografa la sessione tra client e server. La crittografia protegge credenziali, comandi e dati restituiti mentre attraversano una rete non attendibile.

2. **Autenticazione**: SSH supporta password, chiavi pubbliche, metodi keyboard-interactive e altri metodi approvati dal server. L’autenticazione con chiave pubblica mantiene la chiave privata sul client, che durante l’accesso dimostra di possederla.

3. **Integrità dei dati**: Il trasporto SSH protegge i messaggi da modifiche non rilevate. Una sessione crittografata valida richiede comunque la verifica corretta della chiave host.

4. **Portabilità**: Client e server OpenSSH sono disponibili su Linux, macOS, BSD e Windows. Lo stesso flusso di base con `ssh`, `scp` e `sftp` funziona su queste piattaforme.

5. **Flessibilità**: SSH supporta comandi remoti, trasferimento di file, port forwarding e altre funzioni di connessione. Usa ogni funzione solo per uno scopo approvato e una destinazione verificata.

| Metodo di autenticazione | Vantaggio | Compromesso operativo |
|--------------------------|-----------|-----------------------|
| **Password** | Familiare e facile da distribuire | Esposta a tentativi di indovinare e al riuso delle credenziali |
| **Chiave pubblica** | La chiave privata resta sul client | Richiede pianificazione del ciclo di vita e del recupero della chiave |
| **Chiave pubblica con passphrase** | Aggiunge protezione se qualcuno copia il file della chiave privata | Richiede l’inserimento della passphrase o un agente SSH |
| **Keyboard-interactive o autenticazione a più fattori (MFA)** | Aggiunge una verifica gestita dal server | Richiede supporto di server e client |

***Una chiave utente protetta da passphrase è la scelta predefinita per l’amministrazione interattiva.***

## Come usare SSH

### Generare chiavi SSH

Prima di usare l’autenticazione con chiave pubblica, crea una coppia di chiavi SSH. La coppia contiene una **chiave pubblica** per l’account remoto e una **chiave privata** per il client locale. Inserisci la chiave pubblica in `~/.ssh/authorized_keys` dell’account remoto. Conserva la chiave privata sul client e proteggila con una passphrase.

1. Installa **OpenSSH** sul computer locale se manca. Consulta la documentazione ufficiale del sistema operativo.

2. Apri un terminale o un prompt dei comandi ed esegui l’esempio RSA originale:

```shell

ssh-keygen -t rsa -b 4096

```

Per una nuova chiave utente, usa **Ed25519** sui sistemi con supporto OpenSSH aggiornato:

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

Il manuale OpenBSD attuale indica Ed25519 come tipo predefinito quando `ssh-keygen` non riceve l’opzione `-t`. Il comando RSA originale resta utile per sistemi meno recenti o requisiti di compatibilità. Il flag `-b` controlla la dimensione della chiave RSA. Ed25519 usa una dimensione fissa.

3. Quando richiesto, inserisci un nome file e una passphrase robusta. Premi Invio per accettare il nome predefinito solo se la chiave servirà all’account previsto. Una passphrase vuota lascia una chiave privata copiata senza protezione a riposo.

4. La coppia di chiavi viene generata. La chiave pubblica termina in `.pub`. La chiave privata non ha estensione e deve restare segreta.

Installa la chiave pubblica tramite un accesso già esistente con password o una sessione di console locale. Su un sistema con `ssh-copy-id`, esegui:

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

Usa `~/.ssh/id_ed25519.pub` con il comando Ed25519. Il comando RSA mantenuto crea `~/.ssh/id_rsa.pub`, quindi sostituisci il percorso quando installi una chiave RSA. Se `ssh-copy-id` non è disponibile, esegui questo sul client tramite un accesso già esistente con password:

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

Il comando crea una directory remota `.ssh` protetta e aggiunge una riga con la chiave pubblica. Verifica che `~/.ssh/authorized_keys` remoto contenga la chiave prevista. Il file elenca le chiavi pubbliche abilitate all’accesso. Se la console locale è l’unico metodo di accesso, aggiungi lì la stessa riga e imposta il modo di `~/.ssh` su `700` e quello di `authorized_keys` su `600`.

Se hai scelto l’esempio RSA, sostituisci ogni percorso successivo `id_ed25519` con `id_rsa`.

Apri un nuovo terminale e prova la chiave prima di modificare le impostazioni di autenticazione del server:

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

Conferma che la nuova sessione apra l’account previsto. Mantieni disponibile la sessione esistente per il ripristino se il test fallisce.

Controlla l’impronta di una chiave pubblica prima di installarla o verificarla:

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*Non incollare una chiave privata in un ticket, una chat, nella cronologia della shell o in un comando remoto. Sostituiscila dopo una possibile divulgazione e rimuovi la chiave pubblica da ogni account autorizzato.*

### Connettersi a un server remoto

Segui questi passaggi per collegarti a un server remoto tramite SSH:

1. Ottieni l’**indirizzo IP** o il nome di dominio del server remoto.

2. Apri un terminale o un prompt dei comandi e avvia la connessione SSH con:

```shell
ssh username@remote_server_ip
```

Sostituisci `username` con il nome utente sul server e `remote_server_ip` con il vero indirizzo IP o nome di dominio.

3. Alla prima connessione, SSH mostra un avviso sulla chiave host. Prima di accettarla, confronta l’impronta con una console attendibile, un registro dell’amministratore o un’altra fonte indipendente. Il client salva le chiavi host accettate in `~/.ssh/known_hosts`.

4. Quando richiesto, inserisci la password dell’account o la passphrase della chiave privata selezionata. Scegli una chiave specifica con l’opzione `-i`:

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. Se l’autenticazione riesce, SSH apre la shell remota. Una chiave host modificata va investigata prima di un nuovo accesso. Non aggirare il controllo della chiave host per eliminare un avviso.

Per esaminare le impronte già salvate per gli host noti, usa:

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### Trasferire file con SSH

SSH supporta anche il trasferimento sicuro di file. **SCP** copia i file tramite una connessione SSH. **SFTP** offre una sessione interattiva di trasferimento.

1. Apri un terminale o un prompt dei comandi sul computer locale.

2. Usa il seguente comando per copiare un file dal computer locale al server remoto:

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

Sostituisci `/path/to/local/file` con il percorso e il nome effettivi del file locale. Sostituisci anche `username@remote_server_ip:/path/to/remote/location` con il nome utente, il server e la posizione remota appropriati.

Se la configurazione del client non seleziona la chiave prevista, indica una chiave privata specifica con `-i`:

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. Alla prima connessione spesso compare un avviso sull’autenticità dell’host. Verifica l’impronta del server prima di continuare.

4. Se richiesto, inserisci la password dell’account o la passphrase della chiave privata scelta. Il file viene copiato tramite la connessione SSH.

Per una sessione interattiva SSH File Transfer Protocol (SFTP), usa:

```shell
sftp username@remote_server_ip
```

Da OpenSSH 9.0, `scp` usa SFTP per impostazione predefinita. L’opzione `-O` seleziona il protocollo SCP legacy per la compatibilità con un server o un modello di nome file che lo richiede. Preferisci la modalità predefinita, salvo un caso di compatibilità documentato che richieda `-O`.

### Configurare SSH

I file di configurazione SSH personalizzano il comportamento del client e del server. Il file principale del server è di solito `/etc/ssh/sshd_config`. Il file client per utente è `~/.ssh/config`.

Crea un alias client in modo che le connessioni ripetute usino le stesse impostazioni verificate:

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Connettiti con l’alias:

```shell
ssh lab-server
```

`IdentityFile` seleziona la chiave. `IdentitiesOnly yes` limita le identità offerte a quelle configurate. Proteggi la directory e il file di configurazione del client:

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

Il demone OpenSSH legge per impostazione predefinita le chiavi pubbliche da `~/.ssh/authorized_keys`. Sul server, prima di applicare una modifica, controlla la sintassi del demone e la disponibilità delle chiavi host con:

```shell
sshd -t
```

Esegui questo controllo sul server con i permessi necessari per leggere configurazione e chiavi host. Non verifica la chiave autorizzata di un utente né dimostra che l’accesso con chiave pubblica funzioni. Mantieni aperta una sessione esistente mentre provi una nuova chiave. Imposta `PasswordAuthentication no` solo dopo che un accesso separato con chiave pubblica è riuscito e hai un percorso di ripristino.

| Area di configurazione | File o opzione | Domanda di controllo |
|------------------------|----------------|----------------------|
| **Alias client** | `~/.ssh/config` | L’alias indica l’host e l’utente previsti? |
| **Identità client** | `IdentityFile` | La chiave appartiene all’account previsto? |
| **Selezione identità** | `IdentitiesOnly` | Il client offrirà solo la chiave verificata? |
| **Autorizzazione server** | `~/.ssh/authorized_keys` | Ogni chiave ha un proprietario e un piano di rimozione? |
| **Ripiego con password** | `PasswordAuthentication` | Esiste un percorso di ripristino testato prima della modifica? |

## Risolvere i problemi SSH

Inizia dalla configurazione client valutata e dall’output dettagliato. Questi controlli mostrano alias, utenti, chiavi e percorsi dei file host errati senza modificare le impostazioni server:

```shell
ssh -G lab-server
ssh -vvv lab-server
```

Se l’autenticazione con chiave fallisce, controlla nell’ordine:

- **Identità host**: Confronta l’impronta visualizzata con un riferimento attendibile.
- **Coppia di chiavi**: Confronta l’impronta della chiave pubblica locale con quella installata per l’account remoto.
- **Permessi dei file**: Proteggi `~/.ssh`, `config`, le chiavi private e `authorized_keys` dagli altri utenti.
- **Selezione del client**: Controlla `IdentityFile` e `IdentitiesOnly` nella configurazione valutata.
- **Sintassi del server**: Esegui `sshd -t` prima di ricaricare una configurazione server modificata.
- **Percorso di ripristino**: Mantieni una sessione amministrativa separata fino al successo di un nuovo accesso.

In caso di errore di connessione, separa il controllo di rete da quello di autenticazione:

- **Risoluzione dei nomi**: Prova il nome host con gli strumenti DNS del sistema operativo. Usa l’indirizzo IP del server solo dopo averlo confermato da una fonte attendibile.
- **Porta e firewall**: Usa la porta SSH configurata. Verifica che il firewall del server consenta la rete del client.
- **Connessione rifiutata**: Controlla che il demone SSH sia in esecuzione e ascolti sull’indirizzo e sulla porta previsti.
- **Timeout**: Controlla routing, gruppi di sicurezza, firewall host e accesso VPN prima di cambiare le chiavi.
- **Log del server**: Esamina i log del demone SSH sul server per individuare il nome utente, la chiave o la policy rifiutati.
- **Permessi della chiave remota**: Verifica che l’account sia proprietario di `~/.ssh`, che `authorized_keys` abbia permessi restrittivi e che la directory home superiore consenta a SSH di leggere il percorso.

## Conclusione

SSH è un protocollo sicuro per l’accesso remoto e la gestione di server e computer. Crittografia, controlli delle chiavi host, metodi di autenticazione e strumenti di trasferimento file supportano amministratori, sviluppatori e altri utenti autorizzati.

Inizia con una chiave protetta da passphrase, verifica l’impronta del server, usa un alias client per ogni host e mantieni aperta una sessione di ripristino durante le modifiche al server. Avrai così un flusso SSH ripetibile senza considerare la crittografia un sostituto del controllo degli accessi.

Come passo successivo, leggi la [guida all’hardening di Linux](/articles/dos-and-donts-for-hardening-linux/) per i controlli a livello host. Per l’amministrazione ripetibile, consulta [Ansible per principianti](/articles/ansible-for-beginners/) e il relativo flusso di connessione SSH.

______

## Passi successivi

- Sostituisci host, nomi utente e percorsi di esempio con valori verificati per il tuo ambiente.
- Registra le impronte delle chiavi host e i relativi responsabili nella documentazione amministrativa.
- Prova un secondo accesso amministrativo prima di modificare le impostazioni di password o firewall.
- Aggiungi la revisione della configurazione SSH al processo di hardening e automazione del sistema.

## Riferimenti

- [SSH su Wikipedia](https://en.wikipedia.org/wiki/Secure_Shell)
- [Documentazione SCP](https://man.openbsd.org/scp)
- [Documentazione del file di configurazione SSH](https://man.openbsd.org/sshd_config)
- [Manuale OpenSSH `ssh-keygen(1)`](https://man.openbsd.org/ssh-keygen)
- [Manuale OpenSSH `ssh(1)`](https://man.openbsd.org/ssh)
- [Manuale OpenSSH `ssh_config(5)`](https://man.openbsd.org/ssh_config)
- [Manuale OpenSSH `sshd(8)`](https://man.openbsd.org/sshd)
- [Note di rilascio di OpenSSH](https://www.openssh.org/releasenotes.html)
