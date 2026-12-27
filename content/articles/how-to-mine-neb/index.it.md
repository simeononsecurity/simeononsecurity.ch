---
title: "Come fare mining di NEB su Linux con una GPU NVIDIA e Suprnova"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "Mina NEB su Linux con una GPU NVIDIA. Confronta indirizzi TLS, commissioni e soglie di pagamento di Suprnova, HeroMiners, 2Miners e LuckyPool."
genre: ["Mining con GPU", "Linux"]
tags: ["mining di NEB", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "pagamenti del pool"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Tre passaggi del mining di NEB in pool, dalla share inviata dalla GPU all’accredito nel pool e al pagamento sul wallet."
coverCaption: ""
---

**Per fare mining di Neural Engine Byte (NEB) su Linux, fornisci a Suprminer il tuo indirizzo pubblico di ricezione NEB e collegati alla porta TLS 7806 di Suprnova per il mining in pool.** Il primo riscontro utile è una share accettata dal pool e mostrata dal miner. Il secondo è la comparsa di un worker associato allo stesso indirizzo nel pool. Tre GeForce RTX 3070 hanno superato entrambe le verifiche nel nostro test di novembre 2026. Il test ha usato Suprminer v1.9.63 prima dell’aggiornamento di rete di dicembre. [Guida alla configurazione di Suprnova](https://neb.suprnova.cc/StartMining.html)

## Punti chiave

- Fornisci al pool solo il tuo **indirizzo pubblico di ricezione**. Conserva il file cifrato del wallet e la password su un computer fidato.
- Verifica che **ogni GPU selezionata abbia una share accettata** e controlla il nome del worker su Suprnova.
- Confronta gli [indirizzi dei pool NEB](#compare-neb-mining-pools) prima di scegliere un pool di riserva.
- Segui le ricompense dallo stato **non confermato a quello pagabile** prima di conteggiare i NEB spendibili.

## Prima di iniziare

- **Hardware e tempi.** Questa guida usa Linux x86-64 e una NVIDIA RTX 3070. La versione del miner indicata supporta la serie GTX 16 e le serie RTX dalla 20 alla 50. Si consiglia un driver NVIDIA 610 o successivo. Con un driver funzionante, calcola circa 15–30 minuti per la configurazione, più il tempo necessario per le share e il pagamento. Ti servono l’accesso a una shell e directory in cui il tuo utente abbia i permessi di scrittura. Esegui il miner come utente senza privilegi amministrativi.
- **Wallet e software.** Il progetto NEB fornisce il wallet. Suprnova distribuisce Suprminer separatamente. Salva i due download in directory diverse per tenere separati i rispettivi file delle somme di controllo. [Versione del wallet NEB](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [Versione di Suprminer usata qui sotto](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **Selezione delle schede.** Esegui `nvidia-smi -L` e annota l’UUID di ogni GPU riservata al test. Prima di avviare il test, interrompi gli altri carichi di lavoro su quelle schede. L’esempio di comando qui sotto usa una sola GPU. Il pool accetta più GPU associate allo stesso worker. [Guida di Suprminer per NEB](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. Crea un wallet e salva l’indirizzo di ricezione

Su un computer fidato, scarica il **pacchetto del wallet NEB 1.2.0** per il tuo sistema operativo. Per Linux, la versione include una chiave di firma, un elenco firmato delle somme di controllo e la firma dell’archivio. Confronta l’impronta della chiave con quella nelle istruzioni di rilascio del progetto, verifica la firma e l’archivio, quindi estrai il pacchetto. Il wallet e il miner possono risiedere su computer diversi. [Versione del wallet e istruzioni di verifica](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

La versione pubblicata del wallet per Linux x86-64 richiede **glibc 2.34 o successiva**. Controlla la versione con `getconf GNU_LIBC_VERSION` sul computer del wallet. Per Linux x86-64, metti l’archivio, il relativo file `.sig` e il file `release-key.asc` della [versione NEB 1.2.0](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) nella stessa directory. Visualizza prima la chiave.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Confronta l’impronta con **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4**, riportata nelle istruzioni di rilascio del progetto. Procedi solo se coincide. I comandi seguenti verificano la firma separata dell’archivio prima di estrarlo.

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Dalla directory estratta che contiene `neb-wallet`, usa un nome di file nuovo per il wallet. Il progetto documenta i comandi seguenti. Salta la creazione se hai già un wallet per la rete principale di NEB.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Fai una copia di sicurezza del file cifrato del wallet e della sua password.** Copia sul rig di mining solo l’indirizzo pubblico che inizia con `neb1`. Suprnova usa l’indirizzo come identificativo del tuo account. La password di mining `x` riportata qui sotto è un segnaposto per il pool. [Documentazione del wallet NEB](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Configurazione di Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Verifica Suprminer e controlla il set di dati

Sulla rete attuale usa **Suprminer v1.9.79 o successivo** con NVIDIA. Dal blocco 30420 del 9 dicembre 2026, ogni tentativo di mining di NEB usa entrambi i modelli, Kepler e TESS. [Note di Suprminer sull’aggiornamento di rete](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

In una directory vuota sul rig di mining, scarica `suprminer-1.9.120-linux-x86_64.tar.gz` dalla [pagina di download di Suprminer v1.9.120](https://github.com/ocminer/suprminer/releases/tag/v1.9.120). L’hash qui sotto vale **solo per questa build per Linux con GPU NVIDIA**. Se la verifica fallisce, fermati prima di estrarre l’archivio. Se usi un’altra versione, procurati l’hash del file specifico che hai scaricato. [Checksum SHA-256 pubblicato](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

Imposta l’UUID della GPU ricavato da `nvidia-smi -L`. Al primo avvio, Suprminer v1.9.120 scarica e verifica `neb-datasets.bin`. Per un’installazione offline, copia il **set di dati da 16 087 037 byte della rete principale** nella directory che contiene il binario, oppure passa `--neb-dataset /path/to/neb-datasets.bin`. Il test automatico confronta i risultati della GPU con quelli di riferimento della CPU per entrambi i carichi di lavoro, poi termina. [Versione del set di dati](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Test automatico del miner e opzioni offline](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Collegati al pool e verifica il worker

Sostituisci l’indirizzo qui sotto con il tuo indirizzo di ricezione e mantieni il suffisso `.rig01` come nome del worker. Avvia il miner in primo piano per vedere eventuali errori di connessione. **La porta 7806 usa una connessione cifrata per il mining in pool. La porta 7807 seleziona il mining in solitaria**, con una modalità di pagamento diversa. [Porte e impostazioni di Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Qui `-a` seleziona NEB, `-d` seleziona la GPU visibile, `-o` imposta l’endpoint del pool e `-u` specifica l’indirizzo e il nome del worker. Se la prova con una sola scheda riesce, vedrai che la GPU 0 accetta lavoro e che al tuo indirizzo è associato un worker di nome `rig01`.

Per il test sul campo con tre schede, abbiamo reso visibili i tre UUID selezionati elencandoli in `CUDA_VISIBLE_DEVICES`, separati da virgole, e abbiamo usato `-d 0,1,2`. Questi numeri corrispondono alle posizioni nell’elenco delle GPU visibili. Tutte e tre le schede hanno inviato share che il pool ha accettato. **Controlla il numero di share accettate per ogni scheda**, poi incolla l’indirizzo pubblico *senza* il suffisso del worker nel [pannello dei worker di Suprnova](https://neb.suprnova.cc/YourStats.html).

### Confronta i pool di mining NEB {#compare-neb-mining-pools}

Scegli un server TLS vicino per il mining in gruppo. Questi sono i parametri pubblicati dagli operatori al 27 dicembre 2026. La connessione TLS è riuscita su tutte e quattro le porte. Il test di novembre ha riguardato Suprnova. Per gli altri pool, resta da verificare con una prova di mining l’accettazione delle share e il pagamento dei compensi.

| Pool | Indirizzo TLS per il mining in gruppo | Commissione del pool | Pagamento minimo in NEB |
|---|---|---|---|
| [Configurazione di Suprnova](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [Configurazione di HeroMiners](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [Configurazione di 2Miners](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [Configurazione di LuckyPool](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

HeroMiners accetta l’indirizzo NEB come identificativo senza registrazione. Offre mining in gruppo e in solo, con pagamenti in NEB ogni ora quando il saldo pagabile raggiunge 1 NEB. Seleziona il mining in gruppo per il confronto con la tabella. [Commissioni e pagamenti di HeroMiners](https://neb.herominers.com/)

Per cambiare pool manualmente, arresta il miner e sostituisci il valore di `-o` con l’indirizzo TLS del nuovo pool, se supporta Suprminer. Segui la guida del pool per il formato di indirizzo, suffisso del worker e password. Se l’operatore indica un altro miner, usa una versione compatibile con l’aggiornamento di dicembre. Dopo il riavvio, attendi una share accettata nel registro del miner e cerca il tuo indirizzo pubblico nel pannello del nuovo pool. Ogni pool ha un saldo separato. Prima di cambiare, verifica la soglia di pagamento del vecchio pool rispetto al tuo saldo.

## 4. Segui la prima share fino al pagamento

Queste fasi del pagamento si riferiscono a Suprnova.

| Cosa vedi | Cosa controllare |
|---|---|
| **Il numero di share accettate sale, ma il saldo è ancora vuoto** | Una share registra il lavoro svolto. Quando il pool trova un blocco, Suprnova ripartisce le ricompense secondo il metodo di pagamento sulle ultime N share (PPLNS). |
| **L’hashrate differisce dai risultati di novembre** | Prima del blocco 30420, Kepler e TESS venivano eseguiti a velocità diverse su blocchi alternati. Confronta prove con le stesse regole di rete o segui gli accrediti su molti blocchi. |
| **Il test automatico della GPU fallisce o il pool rifiuta tutte le share** | Controlla la GPU selezionata e il set di dati. Leggi il primo errore di corrispondenza segnalato prima di proseguire. |
| **Il saldo mostra NEB non confermati** | Suprnova effettua il primo accredito per il blocco dopo una conferma e rende l’importo pagabile dopo 101 conferme. |
| **Il saldo pagabile raggiunge 0.01 NEB** | Con le impostazioni predefinite, controlla il prossimo ciclo orario di pagamenti in UTC. I destinatari si dividono la commissione di rete. |

Per Suprminer, Suprnova indica una **commissione del pool dell’1%** e una **commissione di sviluppo dello 0% sul mining di NEB con Suprminer**. Nella fase iniziale della ricompensa per blocco, le regole di consenso assegnano al miner o al pool 19 dei 20 NEB di nuova emissione per blocco e uno al progetto. Suprnova trattiene le commissioni sulle transazioni incluse nel blocco. [Commissioni del pool, maturazione degli accrediti e condizioni di pagamento](https://neb.suprnova.cc/)

## Decidi se continuare a fare mining

Interrompi una prova in primo piano con **Ctrl+C**. Registra gli orari delle osservazioni, il saldo iniziale e quello finale, i pagamenti e il consumo di energia. Un misuratore alla presa include il consumo delle ventole e le perdite dell’alimentatore. Questi costi pesano di più quando il margine giornaliero è ridotto. Per un esempio con i calcoli, vedi [Confronto di redditività tra NEB e Pearl su tre RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Per saperne di più su Kepler e TESS, vedi [Cosa produce la prova di addestramento di NEB](/articles/neb-blockchain-proof-of-training/).
