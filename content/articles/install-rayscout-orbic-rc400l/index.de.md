---
title: "RayScout auf einem Orbic RC400L mit autorisiertem USB-Zugriff installieren"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Starte die RayScout-Demo oder installiere den Hub auf einem Orbic RC400L mit autorisiertem USB-Administratorzugriff."
genre: ["WLAN-Sicherheit", "Datenschutz", "Netzwerkdiagnose"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "Installation"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Redaktionelle Illustration eines kompakten Hotspots, der per USB mit einem Laptop verbunden ist."
coverCaption: ""
---

Installiere RayScout, indem du den ARMv7-Hub des Projekts auf einen Orbic RC400L kopierst, dessen **bestehende USB-Debugsitzung bereits Administratorzugriff hat**. Starte den Hub im Vordergrund und öffne das Dashboard über die USB-Weiterleitung. Bei einem serienmäßigen Orbic oder einem Gerät ohne vorhandenen Administratorzugriff beginnst du mit der Desktop-Demo unten. Sie zeigt dieselbe Oberfläche mit simulierten Beobachtungen.

Diese Anleitung bezieht sich auf die Version **v1.0.1**. Die Desktop-Dateien sind Installationsprogramme für die jeweiligen Betriebssysteme. Die separate Datei `rayscout-linux-armv7` ist die hier verwendete Hub-Binärdatei. Das Installationsprogramm und die getaggte README unterscheiden sich bei den Menüoptionen. Das Netzwerkinstallationsprogramm nutzt einen privilegierten Gerätezugriff. Das direkte Kopierverfahren unten verwendet deine vorhandene USB-Sitzung. Es wurde anhand des getaggten Quellcodes geprüft. Ein Lauf auf dem Gerät ist noch nicht verifiziert. [RayScout-Version v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Gerät prüfen und Dateien herunterladen

1. Lies das Hardwareetikett. Verwende einen **Orbic RC400L** mit funktionierendem EFF Rayhunter. Ein ähnlich aussehender RC400LX oder ein anderes von Rayhunter unterstütztes Gerät benötigt eigene Kompatibilitätsnachweise. [RayScout-Hardwareanforderungen](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Exportiere benötigte Rayhunter-Aufzeichnungen und speichere sie außerhalb des Hotspots. Lade das Gerät auf und verbinde es mit einem datenfähigen USB-Kabel mit einem Computer, auf dem Android Debug Bridge (ADB) läuft. [EFF-Steuerung für Aufzeichnungen](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Dokumentation zu Android Debug Bridge](https://developer.android.com/tools/adb)
3. Lade `rayscout-linux-armv7` aus der getaggten Version und [`rules.json` aus demselben Tag](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json) herunter. Berechne die SHA-256-Prüfsumme der Binärdatei mit `shasum -a 256 rayscout-linux-armv7` unter macOS, `sha256sum rayscout-linux-armv7` unter Linux oder `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` in PowerShell. Vergleiche den vollständigen Wert mit `digest` für das ARMv7-Artefakt in den [GitHub-Versionsmetadaten für v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Eine Übereinstimmung bestätigt, dass der Download dem veröffentlichten Artefakt entspricht.

## Hub über USB übertragen und starten

Prüfe am Computer die USB-Sitzung. Schließe für dieses Verfahren nur den Orbic an. Fahre fort, wenn ADB das erwartete Gerät als `device` aufführt und die vorhandene Shell `uid=0` meldet. Wenn ADB `unauthorized` meldet oder die Shell eine andere Benutzer-ID hat, halte vor dem Kopieren der Dateien an. [ADB-Dokumentation zu Geräten und Shells](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

Speichere im Ordner mit den beiden heruntergeladenen Dateien den folgenden Inhalt als `config.json`. Beide Listener sind an die Loopback-Schnittstelle des Geräts gebunden. Das Beispiel verwendet ein eigenes Datenverzeichnis und lässt die GPS-Weiterleitung während der Dashboard-Prüfung ausgeschaltet.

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

Erstelle ein neues Staging-Verzeichnis. Diese Schritte installieren eine separate Kopie der Binärdatei und lassen Start- und Firewall-Einstellungen unverändert. [RayScout-Konfigurationsquellcode](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Fahre nur fort, wenn ADB **Staging directory created** ausgibt. Führe die folgenden Befehle in der angegebenen Reihenfolge aus und halte an, wenn eine Übertragung oder Berechtigungsänderung fehlschlägt.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Starte den Hub in der Orbic-Shell im Vordergrund.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Lass dieses Terminal geöffnet. Richte in einem zweiten Terminal die Weiterleitung zum Computer ein. `--no-rebind` verhindert, dass ADB eine vorhandene Weiterleitung am Computer-Port ersetzt. [ADB-Befehlsreferenz](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Öffne nach erfolgreicher Weiterleitung auf dem verbundenen Computer **`http://127.0.0.1:8090`**. Wenn ADB einen Konflikt meldet, halte an und prüfe die vorhandene Zuordnung. Prüfe, ob das Dashboard geladen wird und den Rayhunter-Status anzeigt. Vergleiche ihn mit dem Rayhunter-Dashboard über das WLAN des Hotspots. Eine neue Beobachtung deines eigenen Zugangspunkts prüft den Erfassungspfad. Warte, bis die Collector-Daten aktualisiert sind, und nutze das Vordergrundprotokoll zur Fehlersuche.

Drücke nach Abschluss **Ctrl+C** im Terminal, in dem RayScout läuft. Falls du die Weiterleitung oben eingerichtet hast, entferne sie mit `adb forward --remove tcp:8090`. Die Staging-Dateien und eine eventuell gespeicherte Sitzung bleiben unter `/data/rayscout-local`. Bei diesem Verfahren muss der Hub nach einem Neustart manuell gestartet werden. Eine für WLAN-Zugriff konfigurierte Installation verwendet standardmäßig **`http://192.168.1.1:8090`**. Diese USB-Konfiguration verwendet die weitergeleitete Computeradresse. [Quellcode zum RayScout-Start](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [RayScout-Dashboarddokumentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Dashboard ohne Orbic ausprobieren

Installiere unter macOS oder Linux eine unterstützte Go-Toolchain. Das Modul setzt mindestens Go 1.22 voraus. Lade den Quellcode von v1.0.1 herunter, entpacke ihn in ein neues Verzeichnis, wechsle zu `orbic-hub` und baue die ausführbare Hub-Datei. Verwende eine separate Konfiguration, damit HTTP, GPS-Eingabe und Sitzungsdateien in der Demo lokal bleiben. [Go installieren](https://go.dev/doc/install) · [RayScout-Modul](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

Öffne **`http://127.0.0.1:8090`** und warte auf die simulierten Beobachtungen. Ein Desktoptest auf einem Apple-Silicon-Mac bestätigte das Demo-Dashboard und die Beispielbeobachtungen. Der getaggte Quellcode v1.0.1 meldet intern `1.0.0`; identifiziere deinen Download daher anhand des Tags oder der veröffentlichten Prüfsumme. Beende die Demo mit **Ctrl+C**. [RayScout-Demostart](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Mit der passenden Hardware beginnen

STS Collective bietet [vorbereitete Orbic-Geräte mit Firmware-Auswahl](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) an. Achte auf RayScout, wenn das Angebot DagShell umfasst. Wenn du den Hub selbst installieren möchtest, prüfe vor der Bestellung das RC400L-Etikett und den vorhandenen USB-Administratorzugriff. Mit **SIMEONONSECURITY** erhältst du bis zu 20 % Rabatt auf berechtigte Artikel.

Lies [was RayScout zu Rayhunter hinzufügt](/articles/rayscout-orbic-rc400l-rf-monitoring/), bevor du Sensoren oder Exporte hinzufügst. Verwende den [Orbic-Datenschutzleitfaden](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/), um alle drei Dienste zu prüfen, oder den [Rayhunter-Fehlerbehebungsleitfaden](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) für Aufzeichnungen und Gerätediagnose.
