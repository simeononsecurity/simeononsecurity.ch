---
title: "Installare RayScout su Orbic RC400L con accesso USB autorizzato"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Avvia la demo di RayScout o installa l'hub su un Orbic RC400L con accesso amministrativo USB autorizzato."
genre: ["Sicurezza wireless", "Privacy", "Diagnostica di rete"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "installazione"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Illustrazione editoriale di un hotspot compatto collegato a un laptop tramite USB."
coverCaption: ""
---

Installa RayScout copiando l'hub ARMv7 del progetto su un Orbic RC400L la cui **sessione di debug USB esistente dispone già dell'accesso amministrativo**. Avvia l'hub in primo piano e apri il pannello tramite inoltro USB. Su un Orbic standard o un dispositivo senza accesso amministrativo già configurato, inizia dalla demo desktop qui sotto. Vedrai la stessa interfaccia con osservazioni simulate.

Questa guida si riferisce alla release **v1.0.1**. Gli eseguibili desktop sono programmi di installazione per i rispettivi sistemi operativi. Il file separato `rayscout-linux-armv7` è il binario dell'hub usato qui. Il programma di installazione e il README del tag differiscono nelle opzioni di menu; inoltre, il programma di installazione di rete si affida a un percorso di accesso privilegiato al dispositivo. La procedura di copia diretta qui sotto usa la sessione USB esistente. È stata verificata rispetto al codice sorgente del tag. L'esecuzione sul dispositivo non è ancora stata verificata. [Release RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Controlla il dispositivo e scarica i file

1. Leggi l'etichetta hardware. Usa un **Orbic RC400L** con EFF Rayhunter funzionante. Un RC400LX dall'aspetto simile o un altro dispositivo supportato da Rayhunter richiede prove di compatibilità specifiche. [Requisiti hardware di RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Esporta le registrazioni Rayhunter che ti servono e salvale lontano dall'hotspot. Carica il dispositivo e collegalo a un computer con un cavo USB che trasmetta dati e Android Debug Bridge (ADB). [Controlli delle registrazioni EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Documentazione di Android Debug Bridge](https://developer.android.com/tools/adb)
3. Scarica `rayscout-linux-armv7` dalla release contrassegnata e [`rules.json` dallo stesso tag](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Calcola lo SHA-256 del binario con `shasum -a 256 rayscout-linux-armv7` su macOS, `sha256sum rayscout-linux-armv7` su Linux oppure `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` in PowerShell. Confronta il valore completo con `digest` per l'asset ARMv7 nei [metadati della release GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Una corrispondenza conferma che il download coincide con l'asset pubblicato.

## Copia e avvia l'hub tramite USB

Dal computer controlla la sessione USB. Per questa procedura collega solo l'Orbic. Continua quando ADB mostra il dispositivo previsto come `device` e la shell esistente restituisce `uid=0`. Se ADB mostra `unauthorized` o la shell restituisce un ID utente diverso, fermati prima di copiare i file. [Documentazione di dispositivi e shell ADB](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

Nella cartella contenente i due file scaricati, salva quanto segue come `config.json`. Entrambi i listener si collegano all'interfaccia loopback del dispositivo. L'esempio usa una directory dati dedicata e mantiene disattivato l'inoltro GPS mentre controlli il pannello.

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

Crea una nuova directory di staging. Questi passaggi installano una copia separata del binario e lasciano inalterate le impostazioni di avvio e del firewall. [Codice sorgente della configurazione RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Continua solo se ADB stampa **Staging directory created**. Esegui i comandi seguenti nell'ordine indicato e fermati se un trasferimento o una modifica dei permessi non riesce.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Nella shell Orbic, avvia l'hub in primo piano.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Lascia aperto quel terminale. In un secondo terminale, configura l'inoltro dal computer. `--no-rebind` impedisce ad ADB di sostituire un inoltro già esistente sulla porta del computer. [Riferimento ai comandi ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Dopo il completamento dell'inoltro, apri **`http://127.0.0.1:8090`** sul computer collegato. Se ADB segnala un conflitto, fermati e controlla la mappatura esistente. Verifica che il pannello si carichi e mostri lo stato di Rayhunter. Confrontalo con il pannello Rayhunter sul Wi-Fi dell'hotspot. Una nuova osservazione del tuo punto di accesso verifica il percorso di raccolta. Attendi che i collector si aggiornino e usa il log in primo piano per diagnosticare eventuali problemi.

Al termine, premi **Ctrl+C** nel terminale in cui gira RayScout. Se hai creato l'inoltro descritto sopra, rimuovilo con `adb forward --remove tcp:8090`. I file di staging e l'eventuale sessione salvata restano in `/data/rayscout-local`. Con questa procedura l'hub deve essere avviato manualmente dopo un riavvio. Un'installazione configurata per l'accesso Wi-Fi usa **`http://192.168.1.1:8090`** per impostazione predefinita. Questa configurazione USB usa l'indirizzo inoltrato del computer. [Codice sorgente di avvio RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Documentazione del pannello RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Prova il pannello senza Orbic

Su macOS o Linux, installa una toolchain Go supportata. Il modulo richiede almeno Go 1.22. Scarica ed estrai i sorgenti v1.0.1 in una directory nuova, entra in `orbic-hub` e compila l'eseguibile dell'hub. Usa una configurazione temporanea, così la demo mantiene in locale HTTP, input GPS e file di sessione. [Installare Go](https://go.dev/doc/install) · [Modulo RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

Apri **`http://127.0.0.1:8090`** e attendi le osservazioni simulate. Un test desktop su un Mac con Apple Silicon ha verificato il pannello demo e le osservazioni di esempio. Il sorgente del tag v1.0.1 riporta internamente `1.0.0`; identifica quindi il download tramite il tag o il digest pubblicato. Interrompi la demo con **Ctrl+C**. [Avvio demo di RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Parti dall'hardware giusto

STS Collective offre [unità Orbic preparate con selettore del firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Cerca RayScout quando l'offerta include DagShell. Se vuoi installare l'hub da solo, prima dell'ordine controlla l'etichetta RC400L e l'accesso amministrativo USB già esistente. Usa **SIMEONONSECURITY** per ottenere fino al 20% di sconto sugli articoli idonei.

Leggi [cosa aggiunge RayScout a Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) prima di aggiungere sensori o esportazioni. Usa la [guida al laboratorio sulla privacy Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) per verificare tutti e tre i servizi, oppure la [guida alla risoluzione dei problemi Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) per la diagnostica delle registrazioni e del dispositivo.
