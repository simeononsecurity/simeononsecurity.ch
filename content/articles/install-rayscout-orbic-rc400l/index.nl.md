---
title: "RayScout installeren op een Orbic RC400L met geautoriseerde USB-toegang"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Start de RayScout-demo of installeer de hub op een Orbic RC400L met bevoegde USB-beheerderstoegang."
genre: ["Draadloze beveiliging", "Privacy", "Netwerkdiagnostiek"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "installatie"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Redactionele illustratie van een compacte hotspot die via USB met een laptop is verbonden."
coverCaption: ""
---

Installeer RayScout door de ARMv7-hub van het project te kopiëren naar een Orbic RC400L waarvan de **bestaande USB-debugsessie al beheerderstoegang heeft**. Start de hub op de voorgrond en open het dashboard via USB-doorsturing. Begin met de desktopdemo hieronder op een standaard-Orbic of een apparaat zonder bestaande beheerderstoegang. Je krijgt dezelfde interface met gesimuleerde waarnemingen.

Deze handleiding volgt de release **v1.0.1**. De desktopbestanden zijn installatieprogramma's voor hun respectieve besturingssystemen. Het aparte bestand `rayscout-linux-armv7` is het hub-binaire bestand dat we hier gebruiken. Het installatieprogramma en de README met tag verschillen in de menuopties, en het netwerkinstallatieprogramma gebruikt een bevoorrechte toegangsmethode voor het apparaat. De directe kopieerprocedure hieronder gebruikt je bestaande USB-sessie. De procedure is gecontroleerd aan de hand van de getagde broncode. Een uitvoering op het apparaat is nog niet geverifieerd. [RayScout-release v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Controleer het apparaat en download de bestanden

1. Lees het hardwarelabel. Gebruik een **Orbic RC400L** waarop EFF Rayhunter werkt. Een apparaat dat erop lijkt, zoals de RC400LX, of een ander door Rayhunter ondersteund apparaat vereist eigen compatibiliteitsbewijs. [Hardwarevereisten voor RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Exporteer de Rayhunter-opnamen die je nodig hebt en bewaar ze buiten de hotspot. Laad het apparaat op en sluit het met een USB-kabel die data ondersteunt aan op een computer met Android Debug Bridge (ADB). [Opnamebediening van EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Documentatie van Android Debug Bridge](https://developer.android.com/tools/adb)
3. Download `rayscout-linux-armv7` uit de getagde release en [`rules.json` van dezelfde tag](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Bereken de SHA-256 van het binaire bestand met `shasum -a 256 rayscout-linux-armv7` op macOS, `sha256sum rayscout-linux-armv7` op Linux of `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` in PowerShell. Vergelijk de volledige waarde met `digest` voor het ARMv7-bestand in de [GitHub-releasemetadata van v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Een overeenkomst bevestigt dat de download overeenkomt met het gepubliceerde bestand.

## Plaats en start de hub via USB

Controleer vanaf je computer de USB-sessie. Sluit voor deze procedure alleen de Orbic aan. Ga verder wanneer ADB het verwachte apparaat als `device` vermeldt en de bestaande shell `uid=0` meldt. Als ADB `unauthorized` meldt of de shell een andere gebruikers-ID heeft, stop dan voordat je bestanden kopieert. [Documentatie over ADB-apparaten en shells](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

Sla in de map met de twee gedownloade bestanden het volgende op als `config.json`. Beide listeners zijn gebonden aan de loopbackinterface van het apparaat. Het voorbeeld gebruikt een eigen gegevensmap en houdt GPS-doorsturing uitgeschakeld terwijl je het dashboard controleert.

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

Maak een nieuwe stagingmap. Deze stappen installeren een aparte kopie van het binaire bestand en laten de instellingen voor opstarten en de firewall ongemoeid. [Broncode van de RayScout-configuratie](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Ga alleen verder als ADB **Staging directory created** afdrukt. Voer de onderstaande opdrachten in de aangegeven volgorde uit en stop als een overdracht of machtigingswijziging mislukt.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Start de hub op de voorgrond in de Orbic-shell.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Laat die terminal open. Configureer in een tweede terminal de doorsturing naar de computer. Met `--no-rebind` vervangt ADB geen bestaande doorsturing op de computerpoort. [ADB-opdrachtreferentie](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Open **`http://127.0.0.1:8090`** op de verbonden computer zodra de doorsturing is gelukt. Als ADB een conflict meldt, stop dan en controleer de bestaande koppeling. Controleer of het dashboard wordt geladen en de Rayhunter-status meldt. Vergelijk de status met het Rayhunter-dashboard via de wifi van de hotspot. Een nieuwe waarneming van je eigen toegangspunt controleert het verzamelpad; geef de verzamelaars de tijd om bij te werken en gebruik het voorgrondlogboek om problemen te onderzoeken.

Druk als je klaar bent op **Ctrl+C** in de terminal waarin RayScout draait. Verwijder de doorsturing die je hierboven hebt ingesteld met `adb forward --remove tcp:8090`. De stagingbestanden en eventuele opgeslagen sessie blijven staan in `/data/rayscout-local`. Met deze procedure moet je de hub na een herstart handmatig starten. Een installatie die via wifi bereikbaar is, gebruikt standaard **`http://192.168.1.1:8090`**. Deze USB-configuratie gebruikt het doorgestuurde adres van de computer. [Broncode voor het starten van RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Documentatie van het RayScout-dashboard](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Probeer het dashboard zonder Orbic

Installeer op macOS of Linux een ondersteunde Go-toolchain. De module vereist minimaal Go 1.22. Download en pak de v1.0.1-broncode uit in een nieuwe map, ga naar `orbic-hub` en bouw het uitvoerbare hubbestand. Gebruik een tijdelijke configuratie, zodat de demo HTTP, GPS-invoer en sessiebestanden lokaal houdt. [Go installeren](https://go.dev/doc/install) · [RayScout-module](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

Open **`http://127.0.0.1:8090`** en wacht op de gesimuleerde waarnemingen. Een desktoptest op een Apple Silicon-Mac heeft het demodashboard en voorbeeldwaarnemingen bevestigd. De getagde v1.0.1-broncode vermeldt intern `1.0.0`; gebruik daarom de tag of de gepubliceerde digest om je download te identificeren. Stop de demo met **Ctrl+C**. [RayScout-demostart](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Begin met de juiste hardware

STS Collective biedt [voorbereide Orbic-apparaten met een firmwarekeuze](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Zoek naar RayScout wanneer de aanbieding DagShell vermeldt. Als je de hub zelf wilt installeren, controleer dan het RC400L-label en de bestaande USB-beheerderstoegang voordat je bestelt. Gebruik **SIMEONONSECURITY** voor maximaal 20% korting op in aanmerking komende artikelen.

Lees [wat RayScout aan Rayhunter toevoegt](/articles/rayscout-orbic-rc400l-rf-monitoring/) voordat je sensoren of exports toevoegt. Gebruik de [Orbic-privacylabgids](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) om alle drie de diensten te controleren, of de [Rayhunter-gids voor probleemoplossing](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) voor opname- en apparaatsdiagnostiek.
