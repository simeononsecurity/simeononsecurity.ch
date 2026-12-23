---
title: "Automatisieren der Windows Server STIG-Konformität mit STIG-Skripten"
date: 2020-09-09
lastmod: 2026-12-23
description: "Historische STIG-Automatisierung für Windows Server 2012 R2, 2016 und 2019 sowie Hinweise zur Prüfung aktueller Baselines."
---

## Historischer Geltungsbereich

Das [STIG-Skript für eigenständige Windows-Server](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) ist eine historische Referenz zur Automatisierung von Sicherheitseinstellungen auf älteren eigenständigen Servern. Die README nennt folgende Betriebssystem-Baselines:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

Dies sind historische Revisionen, keine aktuellen Baselines oder Nachweise der Kompatibilität mit Windows Server 2022 oder 2025. Verwenden Sie die separate Automatisierung für Windows-10/11-Clients nicht auf einem Server.

## Aktuelle Anforderungen prüfen

Security Technical Implementation Guides (STIGs) beschreiben Konfigurationsanforderungen für bestimmte Produkte und Versionen. Automatisierung reduziert wiederkehrende Konfigurationsarbeit, doch ein erfolgreich ausgeführtes Skript belegt keine Konformität. Prüfen Sie die Einstellungen für Serverrollen, Hardware, installierte Anwendungen und Sicherheitsrichtlinien.

- Prüfen Sie den [STIG-Katalog des DoD](https://www.cyber.mil/stigs) auf die geltenden Anforderungen und Revisionen.
- Prüfen Sie die Betriebssystemedition und den Status der Sicherheitsupdates anhand der [Microsoft-Lebenszyklusrichtlinie](https://learn.microsoft.com/en-us/lifecycle/).
- Vergleichen Sie Einstellungen mit dem [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Eine Microsoft-Baseline ersetzt nicht den geltenden STIG.

## Vor Konfigurationsänderungen

1. Prüfen Sie den serverspezifischen Quellcode und jede Richtlinienänderung. Führen Sie heruntergeladene Skripte nicht direkt aus.
2. Sichern Sie vorhandene Richtlinien und Daten und erstellen Sie einen Wiederherstellungsplan.
3. Testen Sie vor dem Produktionseinsatz in einer isolierten Umgebung, die dem Zielserver entspricht.
4. Prüfen Sie nach der genehmigten Bereitstellung die Dienstfunktionen und die einzelnen STIG-Prüfpunkte. Dokumentieren Sie Ausnahmen und manuelle Prüfungen getrennt.

Das historische Skript ist keine verifizierte Installationsanleitung für moderne Windows-Server-Versionen und garantiert keine Konformität.
