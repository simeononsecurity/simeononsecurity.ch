---
title: "NEB-Mining unter Linux mit einer NVIDIA-GPU und Suprnova"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "Mine NEB unter Linux mit einer NVIDIA-GPU. Vergleiche TLS-Adressen, Gebühren und Mindestauszahlungen von Suprnova, HeroMiners, 2Miners und LuckyPool."
genre: ["GPU-Mining", "Linux"]
tags: ["NEB-Mining", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "Pool-Auszahlungen"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "NEB-Mining im Pool in drei Schritten: vom GPU-Share über die Poolgutschrift bis zur Auszahlung an die Wallet."
coverCaption: ""
---

**Um Neural Engine Byte (NEB) unter Linux zu minen, gib in Suprminer deine öffentliche NEB-Empfangsadresse an und verbinde dich über den TLS-Port 7806 mit dem Suprnova-Pool.** Das erste aussagekräftige Signal ist ein akzeptierter Share in der Miner-Ausgabe. Das zweite ist ein Worker, den der Pool unter derselben Adresse anzeigt. In unserem Test im November 2026 bestanden drei GeForce RTX 3070 beide Prüfungen. Der Test lief vor dem Netzwerk-Upgrade im Dezember mit Suprminer v1.9.63. [Einrichtungsanleitung für Suprnova](https://neb.suprnova.cc/StartMining.html)

## Das Wichtigste auf einen Blick

- Gib dem Pool nur deine **öffentliche Empfangsadresse**. Bewahre die verschlüsselte Wallet-Datei und das Passwort auf deinem vertrauenswürdigen Computer auf.
- Prüfe, ob **jede ausgewählte GPU einen akzeptierten Share** vorweist und ob der Worker-Name bei Suprnova erscheint.
- Vergleiche die [Adressen der NEB-Miningpools](#compare-neb-mining-pools), bevor du einen Ersatzpool auswählst.
- Verfolge die Gutschriften **von unbestätigt bis auszahlbar**, bevor du die NEB als verfügbar einrechnest.

## Vor dem Start

- **Hardware und Zeitaufwand.** Diese Anleitung verwendet x86-64-Linux und eine NVIDIA RTX 3070. Die hier verwendete Miner-Version unterstützt die GTX-16-Serie und die RTX-Serien 20 bis 50. Empfohlen wird ein NVIDIA-Treiber ab Version 610. Plane bei funktionierendem Treiber etwa 15 bis 30 Minuten für die Einrichtung ein. Dazu kommt die Wartezeit auf Shares und die Auszahlung. Du brauchst Zugang zu einer Shell und Verzeichnissen, in denen du Schreibrechte hast. Starte den Miner ohne Administratorrechte.
- **Wallet und Software.** Das NEB-Projekt stellt die Wallet bereit. Suprnova bietet Suprminer separat an. Speichere die beiden Downloads in verschiedenen Verzeichnissen, damit ihre Prüfsummendateien getrennt bleiben. [Veröffentlichung der NEB-Wallet](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [Suprminer-Version für diese Anleitung](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **Auswahl der Grafikkarten.** Führe `nvidia-smi -L` aus und notiere die UUID jeder GPU, die für diesen Test vorgesehen ist. Beende zuerst alle anderen Aufgaben auf diesen Karten. Das folgende Shell-Beispiel verwendet eine GPU. Der Pool akzeptiert mehrere GPUs unter demselben Worker. [NEB-Anleitung für Suprminer](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. Wallet erstellen und Empfangsadresse speichern

Lade auf einem vertrauenswürdigen Computer das **NEB-Wallet-Paket in Version 1.2.0** für dein Betriebssystem herunter. Zur Linux-Version gehören ein Signaturschlüssel, eine signierte Prüfsummenliste und eine Signatur für das Archiv. Vergleiche den Fingerabdruck des Schlüssels mit der Veröffentlichungsanleitung des Projekts, prüfe die Signatur und das Archiv und entpacke anschließend das Paket. Wallet und Miner dürfen auf verschiedenen Computern laufen. [Wallet-Veröffentlichung und Prüfanleitung](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

Die veröffentlichte Wallet für x86-64-Linux setzt **glibc 2.34 oder neuer** voraus. Prüfe die Version auf dem Wallet-Computer mit `getconf GNU_LIBC_VERSION`. Lege für x86-64-Linux das Archiv, die zugehörige Datei `.sig` und die Schlüsseldatei `release-key.asc` aus der [Veröffentlichung von NEB 1.2.0](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) in dasselbe Verzeichnis. Zeige zuerst den Schlüssel an.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Vergleiche den Fingerabdruck mit **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** aus der Veröffentlichungsanleitung des Projekts. Fahre nur bei Übereinstimmung fort. Der folgende Schritt prüft die separate Signatur des Archivs, bevor das Archiv entpackt wird.

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Wechsle in das entpackte Verzeichnis mit `neb-wallet` und verwende einen neuen Dateinamen für die Wallet. Das Projekt dokumentiert die folgenden Befehle. Falls du bereits eine Wallet für das NEB-Mainnet hast, überspringe die Erstellung.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Sichere die verschlüsselte Wallet-Datei und das zugehörige Passwort.** Kopiere nur die öffentliche Adresse, die mit `neb1` beginnt, auf den Mining-Rechner. Suprnova verwendet die Adresse als dein Konto. Das unten verwendete Mining-Passwort `x` dient dem Pool als Platzhalter. [Dokumentation der NEB-Wallet](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Einrichtung von Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Suprminer verifizieren und den Datensatz prüfen

Nutze im aktuellen Netzwerk **Suprminer v1.9.79 oder neuer** mit NVIDIA. Seit Block 30420 vom 9. Dezember 2026 verwendet jeder NEB-Miningversuch beide Modelle, Kepler und TESS. [Suprminer-Hinweise zum Netzwerk-Upgrade](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

Lade `suprminer-1.9.120-linux-x86_64.tar.gz` von der [Downloadseite für Suprminer v1.9.120](https://github.com/ocminer/suprminer/releases/tag/v1.9.120) in ein leeres Verzeichnis auf dem Mining-Rechner herunter. Der folgende Hashwert gilt **ausschließlich für diese Linux-Version für NVIDIA-GPUs**. Schlägt die Prüfung fehl, brich vor dem Entpacken ab. Für eine andere Version brauchst du den Hashwert der konkreten Downloaddatei. [Veröffentlichte SHA-256-Prüfsumme](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

Verwende die von `nvidia-smi -L` ausgegebene UUID der GPU. Beim ersten Start lädt Suprminer v1.9.120 die Datei `neb-datasets.bin` herunter und prüft sie. Kopiere für eine Offline-Installation den **Mainnet-Datensatz mit 16.087.037 Byte** in das Verzeichnis der ausführbaren Datei oder übergib `--neb-dataset /path/to/neb-datasets.bin`. Der Selbsttest vergleicht die GPU-Ergebnisse für beide Arbeitslasten mit der CPU-Referenz und beendet sich anschließend. [Veröffentlichung des Datensatzes](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Miner-Selbsttest und Offline-Optionen](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Mit dem Pool verbinden und den Worker überprüfen

Ersetze die Adresse unten durch deine Empfangsadresse und behalte den Suffix `.rig01` als Worker-Kennung bei. Starte den Miner im Vordergrund, damit du Verbindungsfehler siehst. **Port 7806 dient dem verschlüsselten Pool-Mining. Port 7807 wählt Solo-Mining**, bei dem die Auszahlungen anders verlaufen. [Suprnova-Ports und -Einstellungen](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

Hier wählt `-a` NEB aus, `-d` wählt die sichtbare GPU aus, `-o` legt den Endpunkt des Pools fest und `-u` übergibt die Adresse und den Worker-Namen. Bei einem erfolgreichen Lauf mit einer Karte meldet der Miner einen akzeptierten Share für GPU 0 und der Pool zeigt unter deiner Adresse einen Worker namens `rig01` an.

Für den Praxistest mit drei Karten haben wir die drei ausgewählten UUIDs als kommagetrennte Liste in `CUDA_VISIBLE_DEVICES` angegeben und `-d 0,1,2` verwendet. Die Zahlen entsprechen der Reihenfolge in der Liste der sichtbaren GPUs. Alle drei Karten haben Shares eingereicht, die der Pool akzeptiert hat. **Prüfe den Zähler für akzeptierte Shares jeder Karte** und füge dann die öffentliche Adresse *ohne* Worker-Suffix in die [Worker-Übersicht von Suprnova](https://neb.suprnova.cc/YourStats.html) ein.

### NEB-Miningpools vergleichen {#compare-neb-mining-pools}

Wähle für gemeinsames Mining einen TLS-Server in deiner Nähe. Die Betreiber veröffentlichten diese Einstellungen mit Stand vom 27. Dezember 2026. An allen vier Beispielports war der TLS-Verbindungsaufbau erfolgreich. Der November-Test lief auf Suprnova. Ob die anderen Pools Shares annehmen und auszahlen, muss ein Mining-Test zeigen.

| Pool | TLS-Adresse für gemeinsames Mining | Poolgebühr | Mindestauszahlung in NEB |
|---|---|---|---|
| [Suprnova einrichten](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [HeroMiners einrichten](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [2Miners einrichten](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [LuckyPool einrichten](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

Bei HeroMiners meldest du dich ohne Registrierung mit deiner NEB-Adresse an. Der Anbieter unterstützt gemeinsames Mining und Solo-Mining. Sobald das auszahlbare Guthaben 1 NEB erreicht, erfolgt die Auszahlung in einem stündlichen Sammellauf. Wähle zum Vergleich mit der Tabelle gemeinsames Mining. [Gebühren und Auszahlungen bei HeroMiners](https://neb.herominers.com/)

Stoppe den Miner vor einem manuellen Poolwechsel. Falls der neue Pool Suprminer unterstützt, ersetze den Wert von `-o` durch seine TLS-Adresse. Beachte die Anleitung des Pools für Adresse, Worker-Suffix und Passwortformat. Nennt der Anbieter einen anderen Miner, nutze eine Version, die mit dem Dezember-Upgrade kompatibel ist. Warte nach dem Neustart auf einen akzeptierten Share im Miner-Protokoll und suche deine öffentliche Adresse im Dashboard des neuen Pools. Jeder Pool führt sein eigenes Guthaben. Prüfe vor dem Wechsel, ob das alte Guthaben die Mindestauszahlung erreicht.

## 4. Den ersten Share bis zur Auszahlung verfolgen

Die folgenden Auszahlungsstufen gelten für Suprnova.

| Anzeige | Was du prüfen solltest |
|---|---|
| **Der Zähler für akzeptierte Shares steigt, das Guthaben ist noch leer** | Ein Share dokumentiert geleistete Rechenarbeit. Wenn der Pool Blöcke findet, verteilt Suprnova die Belohnungen nach den letzten N Shares (Pay-per-Last-N-Shares, PPLNS). |
| **Die Hashrate weicht von den November-Ergebnissen ab** | Vor Block 30420 liefen Kepler und TESS in abwechselnden Blöcken mit unterschiedlicher Geschwindigkeit. Vergleiche Läufe mit denselben Netzwerkregeln oder verfolge die Gutschriften über viele Blöcke. |
| **Der GPU-Selbsttest schlägt fehl oder der Pool lehnt jeden Share ab** | Prüfe die ausgewählte GPU und den Datensatz. Sieh dir die erste gemeldete Abweichung an, bevor du fortfährst. |
| **Das Guthaben zeigt unbestätigte NEB an** | Suprnova schreibt die Belohnung für einen Block nach der ersten Bestätigung gut. Nach 101 Bestätigungen ist die Gutschrift auszahlbar. |
| **Das auszahlbare Guthaben erreicht 0.01 NEB** | Achte bei Standardeinstellungen auf den nächsten stündlichen Auszahlungslauf nach UTC. Die Empfänger teilen sich die Netzwerkgebühr. |

Suprnova nennt für Suprminer **1% Pool-Gebühr** und **0% NEB-Entwicklergebühr**. In der ersten Phase der Blocksubvention gehen 19 der 20 neu ausgegebenen NEB pro Block an den Miner oder den Pool. Nach den Konsensregeln geht ein NEB an das Projekt. Suprnova behält die Transaktionsgebühren des Blocks ein. [Pool-Gebühren, Reifezeit und Auszahlungsbedingungen](https://neb.suprnova.cc/)

## Entscheiden, ob sich weiteres Mining lohnt

Beende einen Testlauf im Vordergrund mit **Strg+C**. Halte die Beobachtungszeitpunkte, Anfangs- und Endguthaben, Auszahlungen und den Energieverbrauch fest. Ein Strommessgerät an der Steckdose erfasst auch den Verbrauch der Lüfter und die Verluste des Netzteils. Diese Kosten fallen bei einer geringen Tagesmarge besonders ins Gewicht. Ein Rechenbeispiel findest du unter [Rentabilität von NEB und Pearl im Vergleich auf drei RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Hintergrund zu Kepler und TESS findest du unter [Was der Trainingsnachweis von NEB erzeugt](/articles/neb-blockchain-proof-of-training/).
