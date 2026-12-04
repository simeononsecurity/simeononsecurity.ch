---
title: "Orbic-RC400L-Datenschutzlabor mit Rayhunter, DagShell und RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Richte ein Datenschutzlabor mit Orbic RC400L ein und teste die lokalen Dashboards von Rayhunter, DagShell und RayScout."
genre: ["WLAN-Sicherheit", "Datenschutz", "Netzwerkdiagnose"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "Datenschutzlabor"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Redaktionelle Illustration eines kompakten Hotspots im Zentrum von drei getrennten Dashboard-Feldern."
coverCaption: ""
---

Ein Orbic RC400L vereint drei Aufgaben in einem LTE-Hotspot im Taschenformat. **EFF Rayhunter** meldet ungewöhnliche Mobilfunksignalisierung. **DagShell** zeigt Schnittstellen, Routen und Verbindungsstatus des Hotspots. **RayScout** ergänzt Beobachtungen zu WLAN und versorgender Funkzelle und fasst Rayhunter-Warnungen zusammen. Auf einem privaten Pentest-Arbeitsplatz helfen dir die drei Ansichten, deine eigene Ausrüstung zu dokumentieren und die Quelle eines Befunds einzuordnen.

Beginne mit einem vorbereiteten Gerät oder einem bestehenden autorisierten Zugriff. Prüfe immer nur einen Dienst und notiere, was nach einem Neustart funktioniert. Der RayScout-Maintainer dokumentiert den gemeinsamen Betrieb mit Rayhunter und optional DagShell. Die hier beschriebene Konfiguration aller drei Werkzeuge wurde anhand der Projektdokumentation und des Quellcodes geprüft. Leistung und Stabilität auf einem einzelnen Gerät benötigen noch einen Hardwaretest. [RayScout-v1.0.1-Dokumentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Drei Werkzeuge und drei lokale Dashboards

Verbinde dich mit dem privaten WLAN des Orbic und gib die vollständige Adresse einschließlich Schema und Port ein. Die folgenden Adressen setzen das Standardgateway des Hotspots und den Standardport jedes Dienstes voraus.

| Werkzeug | Dashboard | Verwendung |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Starte oder prüfe eine Mobilfunkaufzeichnung, untersuche Heuristiken und lade eine Aufzeichnung herunter. |
| DagShell | `https://192.168.1.1:8443/` | Prüfe Betriebszeit, Hotspot-Schnittstellen, Routen und aktive Verbindungen. |
| RayScout | `http://192.168.1.1:8090` | Sieh WLAN- und Funkzellenbeobachtungen sowie den Rayhunter-Status an und exportiere eine lokale Sitzung. |

Rayhunter und RayScout stellen ihre Dashboards über HTTP bereit. DagShell verwendet HTTPS mit einem lokalen Zertifikat. Eine Browserwarnung bedeutet, dass der Browser dem Zertifikat nicht vertraut. Prüfe das Zertifikat oder die signierende Zertifizierungsstelle anhand deiner Bereitstellungsunterlagen, bevor du dem Dashboard vertraust. Halte Verwaltungsoberflächen auf einer privaten Verwaltungsverbindung. [EFF-Dokumentation zur Weboberfläche](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [DagShell-Dashboardzugriff](https://github.com/dagnazty/DagShell#accessing) · [RayScout-Dashboardzugriff](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Starte jeweils nur einen Dienst

1. **Beginne mit Rayhunter.** Prüfe, ob auf dem Hardwareetikett RC400L steht. Setze für die Mobilfunküberwachung eine kompatible SIM-Karte ein. Laut EFF benötigt Rayhunter keinen kostenpflichtigen Mobilfunktarif. Für die gewöhnliche Internetnutzung des Hotspots gelten gesonderte Anforderungen des Anbieters. Öffne Rayhunter und prüfe, ob eine Aufzeichnung mit einem plausiblen Zeitstempel vorliegt. Speichere eine kleine Basisaufzeichnung. [EFF-Rayhunter-FAQ](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Verizon-Orbic-Support](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Prüfe DagShell auf einem vorbereiteten oder bereits verwalteten Gerät.** Öffne das HTTPS-Dashboard, prüfe die Betriebszeit und vergleiche die IP- und Routingansichten mit der bekannten Konfiguration deines Testaufbaus. Prüfe in den Bereitstellungsnotizen den installierten Build und das Zertifikat. Beschränke die Übung auf Diagnosen mit Lesezugriff. [DagShell-Projektdokumentation](https://dagnazty.github.io/DagShell/) · [Anleitung zu DagShell und Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#ergänzende-funktionen)
3. **Füge RayScout über einen bestehenden autorisierten USB-Administrationszugriff hinzu.** Nutze die [RayScout-Installationsanleitung](/articles/install-rayscout-orbic-rc400l/) für den ARMv7-Hub und ein reines USB-Dashboard. Diese Konfiguration öffnet sich auf dem angeschlossenen Computer unter `http://127.0.0.1:8090`. Ein normaler, an WLAN gebundener RayScout-Dienst verwendet die Adresse aus der Tabelle. Lies [die RayScout-Übersicht](/articles/rayscout-orbic-rc400l-rf-monitoring/), bevor du einen Bluetooth-Sensor oder eine GPS-Quelle hinzufügst.
4. **Starte neu und wiederhole die Prüfungen.** Prüfe die originale Admin-Seite, die Rayhunter-Aufzeichnung und den DagShell-Status. Starte RayScout manuell neu, wenn du die reine USB-Anleitung verwendet hast. Ein erreichbares Dashboard zeigt, dass der Webdienst antwortet. Ein neuerer Zeitstempel der Aufzeichnung, ein aktualisierter Netzwerkstatus und frische Beobachtungen prüfen die drei Datenpfade.

**Halte den Installationsumfang klar.** Die dokumentierten Abläufe der Projekte verwenden privilegierte Orbic-Zugriffswege. Ein vorkonfiguriertes Rayhunter- und DagShell-Gerät liefert eine Ausgangsbasis für die ersten beiden Dashboards. Die RayScout-USB-Anleitung setzt voraus, dass der administrative USB-Zugriff bereits besteht. Starte mit der simulierten Demo, wenn deinem Gerät dieser Zugriff fehlt.

## Prüfe die Dienste unter geringer Last

Verwende deinen eigenen Access Point und einen bekannten Netzwerkaufbau. Suche in RayScout nach einer aktuellen Beobachtung dieses Access Points. Prüfe in DagShell Route und Status des Hotspots. Notiere in Rayhunter die Zeit der aktiven Aufzeichnung und mögliche benannte heuristische Warnungen. Vergleiche die Ergebnisse mit deinem bekannten Aufbau und ändere während des Tests keine Einstellungen.

**Unterschiedliche Ports isolieren die Funkmodule nicht.** RayScout fragt AT-Schnittstellen des Modems ab und liest Rayhunter über dessen lokale HTTP-Schnittstelle. Einige Modemschnittstellen überschneiden sich mit DagShell. Wenn Ergebnisse stocken oder uneinheitlich werden, stoppe die zusätzliche Modemabfrage und prüfe Rayhunter erneut allein. Vergleiche nach jeder Änderung und notiere Versionen und Symptome. [RayScout-Mobilfunk-Collector](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [DagShell-Gerätekonfiguration](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Wenn alle drei Dashboards ausfallen, öffne die originale Orbic-Admin-Seite unter `http://192.168.1.1` erneut und prüfe WLAN-Verbindung und Gateway. Fällt nur ein Dashboard aus, prüfe Schema und Port und kontrolliere anschließend, ob der Dienst läuft. [Verizons Anleitung zur Standardverwaltung](https://www.verizon.com/support/knowledge-base-232789/)

Nutze die [Kompatibilitäts-FAQ für Rayhunter-Geräte](/articles/how-to-flash-rayhunter-devices-complete-guide/#fragen-zu-geräten-und-kompatibilität), um einen Hotspot zu identifizieren, die [Rayhunter-Fehlerbehebungsanleitung](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) bei Problemen mit Aufzeichnungen und die [Rayhunter-Sicherheitsanalyse](/articles/rayhunter-security-analysis-best-practices-2026/) zur Interpretation von Befunden. Eine Warnung ist ein Ansatzpunkt für eine Untersuchung. Ein unauffälliger Lauf schließt Überwachung nicht aus. [EFF-Erkenntnisse aus frühen Einsätzen](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Bestelle bei Bedarf eine vorbereitete Ausgangsbasis

STS Collective bietet drei passende Bestellmöglichkeiten für einen Orbic. Wähle RayScout, wenn eine DagShell-Option verfügbar ist. Prüfe vor der Bestellung Firmwareauswahl, Hardwareetikett und enthaltenes Zubehör. Mit **SIMEONONSECURITY** erhältst du bis zu 20 % Rabatt auf berechtigte Artikel.

- [Orbic RC400L mit Rayhunter und DagShell vorbereitet](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic mit wählbarem Zustand und Firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Geöffneter Orbic RC400L mit Firmwareoptionen](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Richte eine Ausgangsbasis an der ersten Frage aus, die du beantworten willst. Verwende Rayhunter für Mobilfunksignalisierung, DagShell für die Konfiguration des Hotspots und RayScout für Beobachtungen drahtloser Netzwerke in der Nähe. Speichere Aufzeichnungen und Standortdaten lokal, bis du ihren Inhalt geprüft hast.
