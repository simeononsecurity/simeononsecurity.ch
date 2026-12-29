---
title: "ECC-Arbeitsspeicher unter Linux prüfen"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Prüfe, ob ECC unter Linux aktiv ist. Vergleiche Hardware-Support, Firmware-Einstellung und Zähler für Speicherfehler."
genre: ["Hardware-Anleitungen","Systemzuverlässigkeit"]
tags: ["ECC-Arbeitsspeicher","Linux","EDAC","Speicherfehler","Heimlabor"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Darstellung eines Speichermoduls über einer dunklen Hauptplatine mit cyanfarbenen Leiterbahnen"
coverCaption: ""
---

Um zu prüfen, ob **ECC-Arbeitsspeicher** unter Linux aktiv ist, prüfe die Hardwarekombination und den aktiven Speichermodus in der Firmware. Suche anschließend auf dem Host nach Meldungen über Speicherfehler. Ein auslesbarer Zählerstand von null bedeutet, dass im Zählzeitraum für diesen Speichercontroller keine Fehler der entsprechenden Art erfasst wurden. Fehlen die Zähler, bleibt die Fehlererfassung unter Linux ungeklärt.

Führe die Prüfungen auf dem **physischen Host** deines Heimlaborservers oder Netzwerkspeichers (NAS) durch. Eine virtuelle Maschine sieht die Hardware und Telemetriedaten, die der Hypervisor bereitstellt. Der [Artikel über ECC-Arbeitsspeicher](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) erklärt, wie Fehlerkorrektur Daten schützt.

## Hardware und Firmware prüfen

Gleiche die genauen Modelle von **Prozessor und Hauptplatine oder NAS sowie die Teilenummern der installierten Speichermodule** mit der Dokumentation des Herstellers ab. Prüfe den unterstützten Modultyp und die erforderliche Steckplatzbelegung. Suche nach einer ausdrücklichen Angabe, dass deine Kombination aus Prozessor und Arbeitsspeicher ECC auf Systemebene unterstützt. Das chipinterne ECC von DDR5 arbeitet innerhalb jedes DRAM-Chips und deckt die Verbindung zum Speichercontroller nicht ab. [Kingston erklärt chipinternes ECC bei DDR5](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

Prüfe im **BIOS oder UEFI** den aktiven Speichermodus, falls der Hersteller ihn anzeigt. Notiere die Firmwareversion und die genaue angezeigte Einstellung. Falls die Hauptplatine nur `Auto` anzeigt, lies die Beschreibung des Herstellers für deine Konfiguration. Aus einem Inventareintrag geht die aktive Einstellung nicht hervor.

Verwende [dmidecode](https://www.nongnu.org/dmidecode/), um **SMBIOS** auszulesen. SMBIOS ist das Hardwareinventar, das die Firmware bereitstellt. Typ 16 beschreibt die physische Speicheranordnung. Typ 17 beschreibt die installierten Speichermodule. Lies die Teilenummer des Moduls in jedem belegten Steckplatz aus. Vergleiche die Datenbreite (`Data Width`) mit der Gesamtbreite (`Total Width`), wenn beide Angaben verfügbar sind.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

Der **Fehlerkorrekturtyp (`Error Correction Type`)** `Multi-bit ECC` in Typ 16 gibt an, dass die Speicheranordnung laut Firmware Mehrbit-ECC unterstützt. Eine größere Gesamtbreite als Datenbreite liefert einen weiteren Hinweis. Bestätige den eingestellten Modus mit Angaben der Firmware oder des Treibers, bevor du ein Ergebnis festhältst. [SMBIOS-Spezifikation, Typen 16 und 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Angaben zu Speicherfehlern unter Linux auslesen

**EDAC** steht unter Linux für Fehlererkennung und Fehlerkorrektur. Ein Treiber mit Unterstützung für Fehlermeldungen stellt die Speichercontroller als `mc0`, `mc1` und so weiter bereit. Führe diese rein lesende Prüfung in einer POSIX-Shell wie `sh` aus. [Linux-Dokumentation zu EDAC](https://docs.kernel.org/driver-api/edac.html)

```sh
for mc in /sys/devices/system/edac/mc/mc[0-9]*; do
  [ -d "$mc" ] || continue
  for field in mc_name ce_count ue_count seconds_since_reset; do
    [ -r "$mc/$field" ] || continue
    printf '%s/%s ' "${mc##*/}" "$field"
    cat "$mc/$field"
  done
done
```

**`ce_count`** zählt korrigierbare Fehler. **`ue_count`** zählt nicht korrigierbare Fehler. Bestimme das Zählintervall anhand von **`seconds_since_reset`**, wenn der Treiber dieses Feld bereitstellt. Falls vorhanden, gibt `dimm_edac_mode` in einem Verzeichnis namens `dimm*` oder `rank*` den vom Treiber gemeldeten Modus für das jeweilige Modul oder den jeweiligen Rank an. [Sysfs-Schnittstelle von EDAC unter Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Zeigt die Schleife keine brauchbaren Zählerstände, prüfe das **Kernelprotokoll des aktuellen Systemstarts**. Führe auf einem Host mit systemd den folgenden Befehl aus. Lies auf anderen Systemen das Kernelprotokoll mit `sudo dmesg`. Suche nach einer Meldung, die ausdrücklich den Arbeitsspeicher betrifft. Eine Initialisierungsmeldung des Treibers oder eine allgemeine Hardwarefehlermeldung reicht als Nachweis für die Meldung von Speicherfehlern nicht aus.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

Bei manchen Systemen **erfasst die Firmware einen Fehler zuerst** und leitet einen Fehlerdatensatz an das Betriebssystem weiter. Suche nach einem Abschnitt zum Arbeitsspeicher im Datensatz. Lies das Ereignis im Kontext des vollständigen Protokolls und prüfe das Protokoll der Hardwareverwaltung, falls vorhanden. Ein Protokoll ohne Meldungen bestätigt nicht, dass die Ereignisse das Betriebssystem erreichen. Falls der Zugriff auf das Protokoll scheitert, halte den Zugriffsfehler gesondert fest. [Format der Firmware-Fehlerdatensätze unter Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Zwei Hosts im Heimlabor vergleichen

Diese **Beispiele** zeigen, wie du dieselbe Angabe im Firmwareinventar anhand unterschiedlicher Befunde unter Linux einordnest.

| Befund | Host A, Linux-Zähler | Host B, keine brauchbaren Zähler |
| --- | --- | --- |
| Hardware | Der Hersteller unterstützt den installierten Prozessor, die Hauptplatine und die DIMMs | Der Hersteller unterstützt den installierten Prozessor, die Hauptplatine und die DIMMs |
| Firmware | SMBIOS führt `Multi-bit ECC` auf. Die Firmware zeigt den aktiven ECC-Modus an | SMBIOS führt `Multi-bit ECC` auf. Der aktive Modus ist nicht verfügbar |
| Linux | `mc0/ce_count 0` und `mc0/ue_count 0` | Keine lesbaren EDAC-Zählerstände und keine Einträge zu Speicherfehlern für den aktuellen Systemstart |
| Ergebnis | ECC laut Firmware aktiv. Linux-Zähler verfügbar und null erfasste Fehler | ECC-Unterstützung dokumentiert. Aktiver Modus und Fehlererfassung unter Linux ungeklärt |

*Auf Host A beschreibt null den beobachteten Zeitraum. Halte auf Host B fest, welche Nachweise fehlen, und prüfe den vom Hersteller dokumentierten Meldeweg.*

## Prüfergebnisse festhalten

- **Hardware:** Notiere die Modelle von Prozessor und Hauptplatine oder NAS sowie die Teilenummern der installierten DIMMs. Sichere die vom Hersteller unterstützte Konfiguration.
- **Firmware:** Notiere Firmwareversion, angezeigten aktiven Speichermodus und SMBIOS-Fehlerkorrekturtyp getrennt.
- **Linux:** Notiere die von `uname -r` ausgegebene Kernelversion, den Namen des Speichercontrollers, die CE- und UE-Zählerstände, wenn verfügbar die Zeit seit der Rücksetzung der Zähler sowie Protokolleinträge zu Speicherfehlern.
- **Ergebnis:** Halte getrennt fest, ob ECC aktiv ist und ob Linux Speicherfehler meldet. Speichere einen Referenzstand mit Datum. Wenn wiederholt korrigierte Fehler auftreten, vergleiche die Messwerte innerhalb desselben Zählintervalls und befolge die Diagnosehinweise des Herstellers.
