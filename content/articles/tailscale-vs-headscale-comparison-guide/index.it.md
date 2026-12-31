---
title: "Tailscale e Headscale a confronto"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Confronta Tailscale e Headscale per modello di hosting, gestione delle identità, funzionalità, costi, operatività e supporto, e scegli la VPN mesh basata su WireGuard più adatta alle tue esigenze."
genre: ["VPN", "Sicurezza di rete", "Hosting autonomo", "WireGuard", "Zero Trust", "Reti mesh", "Software libero", "Infrastruttura cloud", "Accesso remoto", "Gestione della rete"]
tags: ["tailscale a confronto con headscale", "headscale a confronto con tailscale", "vpn in hosting autonomo", "vpn wireguard", "vpn mesh", "reti zero trust", "alternativa a tailscale", "configurazione di headscale", "confronto tra vpn", "VPN a codice sorgente aperto", "prezzi di tailscale", "funzionalità di headscale", "rete mesh wireguard", "rete privata", "prestazioni delle vpn", "funzionalità di tailscale", "installazione di headscale", "reti mesh", "accesso remoto sicuro", "sicurezza delle vpn", "coordinamento di rete", "tailnet", "distribuzione di vpn", "vpn aziendale", "vpn per homelab", "reti in hosting autonomo", "costo di tailscale", "headscale con docker", "gestione delle vpn", "server di coordinamento wireguard"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "Illustrazione di una rete mesh con dispositivi interconnessi da linee luminose su uno sfondo scuro. I dispositivi sono rappresentati da icone stilizzate dai colori vivaci che simboleggiano connessioni sicure."
coverCaption: ""
---

## Introduzione

**Tailscale** gestisce il servizio di coordinamento della tua VPN a maglia basata su [WireGuard](https://www.wireguard.com/). **Headscale** ti permette di gestire un server di coordinamento compatibile e continuare a usare i client Tailscale sui tuoi dispositivi. Scegli tra un servizio gestito e la responsabilità diretta del server, dei suoi dati e del ripristino.

Entrambe le configurazioni supportano connessioni dirette tra peer. Se i peer hanno bisogno di un relay, il percorso del traffico dipende dalla configurazione dei relay e dai server raggiungibili da entrambi i dispositivi.

______

## Come funzionano le VPN mesh e WireGuard

Per capire il confronto, conviene partire dalla tecnologia alla base delle due soluzioni:

### Che cos'è WireGuard?

**WireGuard** è un protocollo VPN moderno ad alte prestazioni che offre:
- **Prestazioni elevate:** Fino a 10 volte più veloce di OpenVPN
- **Superficie di attacco minima:** Circa 4.000 righe di codice, contro le oltre 100.000 di OpenVPN
- **Crittografia moderna:** Curve25519, ChaCha20, Poly1305
- **Integrazione nel kernel Linux:** A partire da Linux 5.6 (2020)

### Che cos'è una VPN mesh?

Una **VPN mesh** crea connessioni peer-to-peer tra i dispositivi, evitando di instradare tutto il traffico attraverso un server centrale:
- **Connessioni dirette:** I dispositivi si collegano direttamente tra loro quando possibile
- **Attraversamento del NAT:** Supera automaticamente firewall e NAT
- **Latenza ridotta:** Evita passaggi superflui attraverso server centrali
- **Prestazioni migliori:** Sfrutta tutta la larghezza di banda disponibile tra i peer

### Il ruolo dei server di coordinamento

WireGuard è un protocollo. Per creare una VPN mesh serve un **server di coordinamento** (o piano di controllo) che:
- Gestisca l'autenticazione e l'autorizzazione dei dispositivi
- Distribuisca le chiavi pubbliche dei peer
- Faciliti l'attraversamento del NAT e l'individuazione dei peer
- Gestisca le regole di controllo degli accessi
- Fornisca la risoluzione DNS all'interno della rete

**Tailscale** e **Headscale** sono entrambi server di coordinamento che svolgono queste funzioni.

______

## Panoramica di Tailscale e Headscale

| Aspetto | Tailscale | Headscale |
| --- | --- | --- |
| **Piano di controllo** | Tailscale ospita e mantiene il servizio | Tu ospiti e mantieni il server |
| **Licenza** | Servizio ospitato con componenti client a codice aperto | Server con licenza BSD a 3 clausole |
| **Software client** | Client Tailscale | Client Tailscale compatibili |
| **Ambito della rete** | Tailnet gestita dalla console di amministrazione | Una tailnet per server Headscale |
| **Costi** | Tariffe del piano e costi a consumo, ove previsti | Hosting, larghezza di banda e tempo del personale |

______

{{< section-alias "sviluppi-futuri-e-piano-di-lavoro" "piano-di-sviluppo-di-tailscale-2026" "stato-di-headscale-2026" >}}

## Confronto dettagliato delle funzionalità

Questa tabella confronta il servizio ospitato da Tailscale con **Headscale v0.29.9**. Verifica i limiti del tuo piano Tailscale e della piattaforma client. Quando installi Headscale, consulta la documentazione della versione del server e prova i client e i criteri che intendi usare. [Documentazione delle funzioni di Tailscale](https://tailscale.com/docs/features) · [Elenco delle funzioni di Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Funzionalità di rete di base

| Funzione | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Rete a maglia WireGuard e attraversamento del NAT** | Supportati | Supportati tramite i client Tailscale |
| **Router di sottorete e nodi di uscita** | Supportati | Supportati |
| **Commutazione delle rotte in caso di guasto** | Router ridondanti che annunciano lo stesso prefisso | Commutazione tra rotte con lo stesso prefisso. Pianifica separatamente il ripristino del server di controllo |
| **MagicDNS e DNS differenziato** | Supportati | Supportati, con record DNS aggiuntivi facoltativi |
| **IPv4 e IPv6** | Supportati | Supportati |

Consulta la [commutazione delle rotte in caso di guasto in Headscale](https://headscale.net/stable/ref/routes/#high-availability).

### Controllo degli accessi e sicurezza

| Funzione | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **ACL, Grants ed etichette** | Supportati | Supportati con limiti nella sintassi dei criteri |
| **Fornitore di identità** | Accesso gestito tramite fornitori supportati | Registrazione tramite OIDC. Le attestazioni OIDC relative ai gruppi non popolano i gruppi delle ACL |
| **Regole sullo stato di sicurezza dei dispositivi** | Gli attributi variano in base al piano | Non supportate |
| **Tailnet Lock** | Supportato | Non supportato |

Consulta i [limiti dei criteri di Headscale](https://headscale.net/stable/ref/policy/), l'[uso di OIDC in Headscale](https://headscale.net/stable/ref/oidc/) e la [funzione Tailnet Lock di Tailscale](https://tailscale.com/docs/features/tailnet-lock).

### Gestione e amministrazione

| Funzione | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Amministrazione** | Console di amministrazione ospitata e API REST | Interfaccia a riga di comando del server e API REST e gRPC. Le interfacce web della comunità sono progetti separati |
| **Client mobili** | Tailscale per Android e iOS | Le stesse app configurate per un server di coordinamento personalizzato |
| **Registri dei flussi di rete** | Disponibili nei piani che includono la funzione | Non supportati. Usa i registri del server e del client per la diagnostica |

Consulta la [documentazione delle API di Headscale](https://headscale.net/stable/ref/api/) e i [registri dei flussi di rete di Tailscale](https://tailscale.com/docs/features/logging/network-flow-logs).

### Funzionalità avanzate

| Funzione | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Supportato sui client compatibili | Supportato. Verifica la piattaforma client e i criteri SSH |
| **Taildrop e Taildrive** | Supportati | Supportati |
| **Serve e Funnel** | Condivisione privata con Serve e pubblica con Funnel | Questa versione non supporta nessuna delle due funzioni |
| **DERP** | Mappa dei relay di Tailscale con opzioni per relay personalizzati | Mappa dei relay di Tailscale per impostazione predefinita, con DERP integrato o personalizzato facoltativo |
| **Peer Relay** | Richiede un dispositivo relay configurato e raggiungibile | Supportato con client compatibili e un criterio per i relay |

______

## Confronto dei costi (2026)

### Prezzi di Tailscale

Controlla il piano attuale per verificare i limiti per utenti e risorse, le funzioni incluse e la fatturazione. Il piano **Personal** è gratuito per uso personale e prevede fino a sei utenti, dispositivi utente illimitati e una quota separata per le risorse con etichetta. Dimensiona le installazioni a pagamento in base al piano applicabile. [Prezzi di Tailscale](https://tailscale.com/pricing)

### Costi di Headscale

Headscale non prevede un costo di licenza per il software. Metti a bilancio **hosting, larghezza di banda dei relay, monitoraggio, copie di sicurezza e tempo del personale**. Nel confronto dei costi totali, includi il lavoro di ripristino e le eventuali infrastrutture separate per l'identità o i relay.

______

## Confronto delle prestazioni

{{< section-alias "benchmark-delle-prestazioni-in-condizioni-reali-2026" "test-della-velocità-di-trasferimento-peer-to-peer" "test-di-latenza" >}}

### Latenza e velocità di trasferimento

Le **connessioni dirette** trasportano il traffico WireGuard tra peer tramite UDP. A parità di endpoint, versioni client e condizioni di rete, cambiare il solo server di coordinamento non permette di prevedere una differenza di velocità. La CPU degli endpoint, la capacità del percorso e le condizioni di rete influiscono comunque sul risultato. I percorsi diretti hanno di solito una latenza inferiore e una velocità di trasferimento maggiore perché evitano il passaggio dal relay. [Tipi di connessione di Tailscale](https://tailscale.com/docs/reference/connection-types)

Le **connessioni tramite relay** trasportano lo stesso traffico cifrato da un capo all'altro passando per un altro dispositivo. I client Tailscale iniziano normalmente su **DERP**, poi tentano un percorso diretto tramite UDP. Se la connessione diretta non riesce, usano un **Peer Relay** configurato e raggiungibile, quando disponibile. Altrimenti continuano a usare DERP. La distanza, la larghezza di banda disponibile e il carico del relay influiscono sulla latenza e sulla velocità effettiva di trasferimento. Per impostazione predefinita, Headscale usa la mappa DERP di Tailscale. Puoi anche aggiungere relay integrati o personalizzati. Se rimuovi tutti gli altri relay, un solo server DERP integrato costituisce un singolo punto di guasto. [Configurazione DERP in Headscale](https://headscale.net/stable/ref/derp/)

Per confrontare i tuoi percorsi, esegui `tailscale ping <peer>` e controlla `tailscale status` durante il trasferimento. Una risposta iniziale via DERP seguita da una risposta diretta indica un cambio di percorso. Ripeti lo stesso trasferimento con gli stessi endpoint, le stesse versioni client e nella stessa direzione. Registra separatamente il tempo di andata e ritorno e la velocità effettiva di trasferimento per ogni percorso confermato. Se il traffico continua a passare tramite un relay, esegui `tailscale netcheck` su entrambi gli endpoint. [Riferimento della riga di comando di Tailscale](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "utilizzo-delle-risorse" >}}

### Scalabilità

Headscale consiglia **SQLite**. Il supporto per PostgreSQL è in modalità di manutenzione. Dimensiona l'installazione con una prova pilota che rispecchi il numero di nodi, le modifiche alle rotte, il ricambio dei dispositivi e il traffico dei relay. [Domande frequenti su Headscale](https://headscale.net/stable/about/faq/)

______

## Confronto della sicurezza

### Sicurezza dell'infrastruttura

| Aspetto | Tailscale | Headscale |
| --- | --- | --- |
| **Sicurezza del server di controllo** | Tailscale mantiene il servizio ospitato | Tu proteggi l'host, TLS, la configurazione e l'accesso amministrativo |
| **Traffico tra peer** | WireGuard cifra i dati utili da un capo all'altro | Stessa cifratura WireGuard lato client |
| **Autorizzazione dei nodi** | Se attivato, Tailnet Lock aggiunge le firme dei nodi attendibili | Tailnet Lock non è supportato |

### Aspetti relativi alla privacy

Headscale ti permette di scegliere dove conservare il **database di coordinamento**. Considera anche i metadati elaborati dal fornitore di identità, dal fornitore dell'infrastruttura e dagli eventuali relay di terze parti che usi. Per esempio, la mappa DERP predefinita indirizza ancora i client ai relay di Tailscale quando serve DERP. I peer cifrano i propri dati utili da un capo all'altro sia sui percorsi diretti sia su quelli tramite relay. [Configurazione DERP in Headscale](https://headscale.net/stable/ref/derp/) · [Tipi di connessione di Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Confronto della configurazione e della distribuzione

### Configurare Tailscale

**Tempo necessario:** 5-10 minuti

1. **Crea un account** su [tailscale.com](https://tailscale.com/)
2. **Installa il client** su ogni dispositivo (con un comando o scaricando l'app)
3. **Autenticati** tramite OAuth (Google, Microsoft, GitHub, ecc.)
4. **Configura le ACL** (facoltativo, anche in un secondo momento)
5. **Fatto!** La rete è subito operativa

**Esempio di installazione (Linux):**

> **Controlla lo script di installazione prima di eseguirlo.** Scaricalo in un file temporaneo, esaminalo e verifica la distribuzione dell'host e la provenienza del pacchetto. Dopo l'installazione, esegui `tailscale version` e `tailscale status` per verificare il risultato. Se l'installazione non riesce, rimuovi il pacchetto con il gestore di pacchetti della tua distribuzione e ripristina lo stato precedente dei pacchetti dal backup di sistema.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Configurare Headscale

**Tempo necessario:** 30-90 minuti (prima configurazione)

1. **Predisponi un server** (VPS con IP pubblico, consigliato almeno 1 GB di RAM)
2. **Configura il DNS** (record A che punta al server)
3. **Installa Headscale** (tramite il gestore di pacchetti o Docker)
4. **Configura Headscale** (config.yaml con URL del server, database, ecc.)
5. **Configura i certificati TLS** (consigliato Let's Encrypt)
6. **Avvia il servizio Headscale**
7. **Crea gli utenti** da riga di comando con `headscale users create alice`
8. **Installa il client Tailscale** su ogni dispositivo
9. **Configura i client** affinché usino il server di coordinamento personalizzato
10. **Registra i nodi** tramite autenticazione web o chiavi di preautenticazione
11. **Configura le ACL** (file policy.json)

**Esempio di installazione di Headscale (Ubuntu):**
```bash
# Installa Headscale
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Configura Headscale
sudo nano /etc/headscale/config.yaml
# Imposta server_url su https://headscale.example.com

# Avvia il servizio
sudo systemctl enable --now headscale

# Crea un utente
headscale users create myuser

# Sul computer client
sudo tailscale up --login-server=https://headscale.example.com
```

Per registrare un dispositivo senza OIDC, apri l'URL di registrazione mostrato dal client e approva il dispositivo sul server. [Autenticazione web in Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Configurazione più semplice:** **Tailscale** è decisamente più semplice da configurare la prima volta.

______

## Complessità operativa

### Gestione quotidiana

| Attività | Tailscale | Headscale |
| --- | --- | --- |
| **Aggiornamenti** | Tailscale aggiorna il piano di controllo ospitato. Tu gestisci gli aggiornamenti di client e dispositivi | Tu aggiorni Headscale, l'host del servizio e i client |
| **Copie di sicurezza** | Tailscale si occupa delle copie di sicurezza della propria piattaforma. Tu conservi copie dei criteri della tailnet e delle impostazioni dell'installazione | Tu esegui le copie di sicurezza del database, della configurazione, dei criteri e delle chiavi del server |
| **Ripristino** | Tailscale ripristina il proprio servizio. Tu ripristini l'accesso al sistema di identità e i dispositivi e verifichi rotte e criteri | Tu ripristini lo stato di coordinamento e gli eventuali relay che ospiti, poi verifichi client, rotte e criteri |

### Carico di manutenzione

**Tailscale.** Conserva una copia dei criteri della tailnet e un piano di ripristino per il fornitore di identità, gli endpoint, i router di sottorete e i nodi di uscita. Durante un'interruzione del servizio di coordinamento, i dispositivi attivi con lo stato in cache e chiavi valide potrebbero ancora raggiungere i peer già noti. Le nuove registrazioni e le modifiche ai criteri dipendono dal servizio di coordinamento. [Documentazione dei criteri della tailnet](https://tailscale.com/docs/features/tailnet-policy-file) · [Comportamento di Tailscale durante un'interruzione del coordinamento](https://tailscale.com/docs/reference/coordination-server-down) · [Sicurezza della piattaforma Tailscale](https://tailscale.com/security)

**Headscale.** Prima di aggiornare, arresta il servizio e salva una copia di sicurezza del database e della configurazione su un altro host. Includi i file dei criteri conservati separatamente, le chiavi del server e gli eventuali segreti TLS o OIDC fuori dalle directory standard. Segui nell'ordine le versioni minori stabili indicate nella documentazione, usa l'ultima patch di ciascuna e consulta le note di rilascio per eventuali modifiche alla configurazione. Prima di fare affidamento sulla copia, prova a ripristinare insieme lo stato del database e la configurazione corrispondente. Dopo il ripristino, verifica la registrazione, le regole di accesso, le rotte, il DNS e una connessione tramite relay. [Guida di Headscale agli aggiornamenti e alle copie di sicurezza](https://headscale.net/stable/setup/upgrade/)

Se gestisci il piano di controllo, prova il [backup e ripristino di Headscale su un server sostitutivo](/articles/headscale-backup-restore-drill/).

**Monitoraggio.** Assegna a un operatore il controllo della raggiungibilità del piano di controllo, della scadenza dei certificati TLS e degli errori di backup. Invia gli avvisi tramite un canale indipendente dal server Headscale. Mantieni privato l'[endpoint delle metriche di Headscale](https://headscale.net/stable/ref/debug/).

______

## Suggerimenti per caso d'uso

### Quando scegliere Tailscale

Scegli **Tailscale** se vuoi che il fornitore gestisca il piano di controllo, se ti servono funzioni come Tailnet Lock o Funnel o se hai bisogno di un contratto di assistenza commerciale. Verifica quali funzioni include il piano e mantieni un responsabile per gli aggiornamenti dei client e il ripristino degli endpoint.

### Quando scegliere Headscale

Scegli **Headscale** se vuoi ospitare il database di coordinamento e disponi di una persona che applichi le patch al server, mantenga l'accesso ai relay e provi il ripristino. Prima di migrare, esegui una prova pilota con ogni funzione e piattaforma client di cui hai bisogno.

### Approccio ibrido con entrambe le soluzioni

Alcune organizzazioni usano **entrambe le soluzioni**:

1. **Tailscale per la produzione** - Infrastruttura critica con SLA e supporto
2. **Headscale per sviluppo e test** - Ambienti di sviluppo a costi contenuti
3. **Tailscale per gli utenti non tecnici** - Attivazione semplice per il personale
4. **Headscale per i team tecnici** - Tecnici abituati all'hosting autonomo

______

## Scenari di migrazione

### Migrare da Tailscale a Headscale

**Motivazione:** Riduzione dei costi, sovranità sui dati, maggiore controllo

**Procedura:**
1. Installa il server Headscale e verificane il funzionamento
2. Prova Headscale con un gruppo di dispositivi non critici
3. Esporta le ACL da Tailscale e adattale a Headscale
4. Migra gradualmente i dispositivi al server di coordinamento Headscale
5. Aggiorna le configurazioni DNS e le rotte delle sottoreti
6. Disattiva l'abbonamento a Tailscale

**Difficoltà:**
- Non esiste uno strumento di migrazione automatica
- Tutti i dispositivi devono autenticarsi di nuovo
- La sintassi delle ACL è compatibile, ma serve verificarne il funzionamento

**Tempo necessario:** 5-20 ore a seconda della complessità

### Migrare da Headscale a Tailscale

**Motivazione:** Minore carico operativo, funzionalità aziendali, supporto migliore

**Procedura:**
1. Crea un account Tailscale e configura le ACL
2. Installa i client Tailscale (sullo stesso dispositivo puoi sostituire il client esistente)
3. Accedi da ogni dispositivo alla tailnet ospitata di destinazione. Nelle interfacce a riga di comando compatibili, usa `tailscale login --login-server=https://controlplane.tailscale.com`
4. Verifica la connettività e i controlli degli accessi
5. Dismetti il server Headscale

**Difficoltà:**
- Tutti i dispositivi devono autenticarsi di nuovo
- Alcuni utenti potrebbero aver bisogno di un account Tailscale (email o SSO)
- Occorre gestire il cambiamento e informare gli utenti

**Tempo necessario:** 2-8 ore a seconda delle dimensioni della rete

______

## Comunità ed ecosistema

### Ecosistema di Tailscale

| Risorsa | Disponibilità |
|----------|--------------|
| **Documentazione ufficiale** | ✅ Completa e ben aggiornata |
| **Forum della comunità** | ✅ Forum attivo con la partecipazione del personale di Tailscale |
| **Server Discord** | ✅ Molto attivo, con personale che risponde prontamente |
| **Segnalazioni su GitHub** | ❌ Codice chiuso (feedback tramite il forum) |
| **Stack Overflow** | ✅ Tag attivo con oltre 2.000 domande |
| **Tutorial su YouTube** | ✅ Contenuti ufficiali e della comunità |
| **Integrazioni** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP, ecc. |

### Ecosistema di Headscale

| Risorsa | Disponibilità |
|----------|--------------|
| **Documentazione ufficiale** | ✅ Buona, curata dalla comunità |
| **Forum della comunità** | ⚠️ La comunità usa GitHub Discussions come forum |
| **Server Discord** | ✅ Server della comunità attivo |
| **Segnalazioni su GitHub** | ✅ Open source, sezione delle segnalazioni attiva (oltre 38.900 stelle) |
| **Stack Overflow** | ⚠️ Comunità più piccola (circa 100 domande) |
| **Tutorial su YouTube** | ⚠️ Contenuti creati dalla comunità |
| **Interfacce web** | ⚠️ Diverse opzioni della comunità (Headscale-UI, Headplane, ouroboros) |
| **Operatore Kubernetes** | ⚠️ Operatore mantenuto dalla comunità |

**Dimensioni delle comunità (2026):**
- **Tailscale:** Oltre 100.000 membri attivi nella comunità, con il sostegno di un'azienda ben finanziata
- **Headscale:** Oltre 10.000 membri attivi nella comunità, progetto open source

______

## Esempi di configurazione avanzata

### Headscale con Docker Compose

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/web
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### Esempio di ACL per Headscale

```json
{
  "groups": {
    "group:admin": ["alice@", "bob@"],
    "group:developers": ["charlie@", "diana@"]
  },
  "hosts": {
    "production-db": "100.64.0.10/32",
    "staging-db": "100.64.0.20/32"
  },
  "acls": [
    {
      "action": "accept",
      "src": ["group:admin"],
      "dst": ["*:*"]
    },
    {
      "action": "accept",
      "src": ["group:developers"],
      "dst": ["staging-db:5432", "autogroup:self:*"]
    }
  ]
}
```

### Configurazione del client Tailscale con Headscale

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Con una chiave di preautenticazione
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Risoluzione dei problemi comuni

### Problemi con Tailscale

| Problema | Soluzione |
|---------|----------|
| **Impossibile connettersi al server di coordinamento** | Controlla il firewall e verifica la connettività Internet |
| **La connessione diretta non riesce** | Controlla entrambi i dispositivi con `tailscale netcheck`. Usa `tailscale status` per identificare il percorso tramite relay in uso |
| **Latenza elevata** | Verifica che la connessione sia diretta, senza relay |
| **Chiave scaduta** | Autenticati di nuovo o disattiva la scadenza delle chiavi nella console di amministrazione |
| **Le ACL bloccano il traffico** | Esamina le regole ACL e verifica il funzionamento della configurazione |

### Problemi con Headscale

| Problema | Soluzione |
|---------|----------|
| **I nodi non si registrano** | Verifica che l'URL di Headscale sia raggiungibile e controlla il certificato TLS |
| **La risoluzione DNS non funziona** | Verifica che MagicDNS sia configurato correttamente in config.yaml |
| **Il relay DERP non funziona** | Controlla che la porta STUN (3478/udp) sia aperta e verifica la configurazione di DERP |
| **Nodi offline dopo il riavvio** | Verifica che i client siano configurati per avviarsi all'accensione |
| **Le modifiche alle ACL non hanno effetto** | Ricarica Headscale con `systemctl reload headscale` |
| **Database danneggiato** | Ripristina il database e la configurazione corrispondente da un backup verificato |

### Comandi di diagnostica

```bash
# Diagnostica di Tailscale
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Diagnostica di Headscale
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Visualizza i log
```

______

## Buone pratiche di sicurezza

### Per entrambe le soluzioni

1. **Attiva la scadenza delle chiavi** - Richiedi una nuova autenticazione a intervalli regolari
2. **Applica il principio del privilegio minimo** - Concedi tramite le ACL solo gli accessi necessari
3. **Assegna tag ai nodi dell'infrastruttura** - Separa i dispositivi degli utenti dai server
4. **Attiva la MFA** - Richiedi l'autenticazione a più fattori per l'accesso degli utenti
5. **Controlla i registri** - Consulta i registri di audit e di diagnostica disponibili nella tua configurazione
6. **Mantieni aggiornati i client** - Applica tempestivamente le patch di sicurezza

### Sicurezza specifica per Headscale

1. **Rafforza la sicurezza del sistema operativo del server** - Segui i benchmark CIS e disattiva i servizi superflui
2. **Usa Let's Encrypt** - Automatizza la gestione dei certificati TLS
3. **Configura fail2ban** - Previeni i tentativi di accesso a forza bruta
4. **Esegui backup regolari** - Automatizza i backup del database in una posizione separata
5. **Aggiorna tempestivamente** - Controlla le nuove release di Headscale per le patch di sicurezza
6. **Segmenta la rete** - Isola il server Headscale su una VLAN di gestione
7. **Attiva il firewall** - Esponi solo le porte necessarie (443, 3478/udp)

______

## Conclusioni

Scegli **Tailscale** se vuoi un servizio di coordinamento gestito o **Headscale** se vuoi occuparti di coordinamento e ripristino. Basa la scelta sulle funzioni che ti servono e sui percorsi di rete che usano i tuoi dispositivi. Prima di cambiare, prova una connessione rappresentativa da ogni rete.

______

## Riferimenti e risorse

1. [Sito ufficiale di Tailscale](https://tailscale.com/)
2. [Documentazione di Tailscale](https://tailscale.com/kb/)
3. [Documentazione ufficiale di Headscale](https://headscale.net/)
4. [Repository GitHub di Headscale](https://github.com/juanfont/headscale)
5. [Sito ufficiale di WireGuard](https://www.wireguard.com/)
6. [Blog di Tailscale - Come funziona Tailscale](https://tailscale.com/blog/how-tailscale-works/)
7. [Architettura Zero Trust del NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Documento tecnico di WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
