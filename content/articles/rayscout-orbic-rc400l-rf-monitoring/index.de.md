---
title: "RayScout auf dem Orbic RC400L: WLAN- und Mobilfunküberwachung"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Erfahre, wie RayScout WLAN- und Mobilfunkbeobachtungen des Orbic RC400L mit EFF-Rayhunter-Meldungen verbindet."
genre: ["WLAN-Sicherheit", "Datenschutz", "Netzwerkdiagnose"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "WLAN-Überwachung", "Mobilfunksicherheit"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Redaktionelle Illustration eines kompakten Hotspots neben getrennten WLAN- und Mobilfunksignalmustern."
coverCaption: ""
---
RayScout macht den Orbic RC400L zu einem lokalen Dashboard für WLAN- und Mobilfunkbeobachtungen. Das unabhängige Go-Projekt von AnubisDarkwatch läuft neben EFF Rayhunter und übernimmt ausgewählte Rayhunter-Meldungen. Der größte Vorteil ist der Kontext. Du siehst die drahtlose Umgebung in der Nähe und Rayhunters Ergebnisse an einem Ort. Öffne anschließend Rayhunter, um die zugrunde liegende Mobilfunkaufzeichnung zu prüfen. [RayScout-Projekt](https://github.com/anubisdarkwatch/RayScout)

Wenn du ausschließlich Mobilfunküberwachung untersuchst, beginne mit Rayhunter. Ergänze RayScout, wenn WLAN-Beobachtungen, standortbezogene Exporte oder optionale Bluetooth-Sensoren eine konkrete Frage beantworten. Dieser Überblick behandelt RayScout Version 1.0.1, veröffentlicht am 2. Dezember 2026. Die beschriebenen Funktionen stammen aus dem markierten Quellcode und der Projektdokumentation. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Was RayScout erfasst

| Eingabe | RC400L im Lieferzustand | Erwartung |
| --- | --- | --- |
| WLAN | Ja | Beobachtungen von Zugangspunkten auf 2,4 und 5 GHz, mit Herstellerhinweisen aus MAC-Adresspräfixen. |
| Mobilfunk | Ja | Zellinformationen vom Modem und eine separate Zusammenfassung der Rayhunter-Meldungen. |
| Bluetooth Low Energy | Sensor hinzufügen | Der dokumentierte XIAO ESP32-S3-Begleiter übermittelt Bluetooth-Beobachtungen an den Hub. |
| GPS | Standortquelle hinzufügen | Ein Telefon oder kompatibler Begleiter liefert Positionen für geografische Protokolle. |
| LoRa | Kompatible Hardware hinzufügen | Das optionale Wio-SX1262-Relais sendet Meldungen per Funk. |

RayScout nutzt die WLAN-Scanwerkzeuge des Hotspots und fragt das Modem regelmäßig nach Zellinformationen. WLAN-Scans können normalen Probeverkehr senden. Ein LoRa-Relais sendet, wenn du es für Meldungen verwendest. Der RC400L ist ein LTE-Hotspot. RayScouts Unterstützung für neuere Mobilfunkfelder ergänzt kein 5G-Funkmodul im Orbic. [Markierte RayScout-Dokumentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Handbuch Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Warum Rayhunter installiert bleiben sollte

**Rayhunter analysiert die eigene Mobilfunksignalisierung des Hotspots** auf Muster, die mit Mobilfunkzellen-Simulatoren verbunden sind. **RayScout fasst ausgewählte Rayhunter-Ergebnisse zusammen** und stellt sie den eigenen Beobachtungen gegenüber. Öffne die ursprüngliche Aufzeichnung in Rayhunter, wenn du den Namen der Heuristik, den Zeitpunkt oder die Aufnahme benötigst. Ein Zellwechsel in RayScout und eine Rayhunter-Warnung sind unterschiedliche Belege. Keiner davon identifiziert den Betreiber eines nahe gelegenen Senders. [EFF-Einführung zu Rayhunter](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [EFF-Erkenntnisse aus frühen Einsätzen](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Angenommen, dein eigener Zugangspunkt erscheint nach dem Hinzufügen eines Mesh-Knotens unter einer zweiten Funkadresse. RayScout bietet einen Ort, an dem du Beobachtungen vergleichen kannst. Prüfe den Funkgerätebestand deines Routers, bevor du den neuen Eintrag als unerwartet bewertest. Meldet Rayhunter zur gleichen Zeit ein Mobilfunkereignis, untersuche und protokolliere es separat. Ein gemeinsamer Zeitstempel allein rechtfertigt keine Verbindung zwischen den Ereignissen.

## Dashboard lesen und Exporte behandeln

Öffne im privaten WLAN des Orbic **`http://192.168.1.1:8090`** für RayScout und **`http://192.168.1.1:8080`** für Rayhunter. Beide verwenden HTTP. Behandle das Hotspot-WLAN als Zugangsgrenze und stelle die Oberflächen nicht in gemeinsam genutzten oder öffentlichen Netzwerken bereit. Der RayScout-Server bietet neben Beobachtungen auch Einstellungen und Exportaktionen. [RayScout-Dashboard-Dokumentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Rayhunter-Weboberflächen-Anleitung](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout bietet **WiGLE-CSV-, GeoJSON- und KML-Exporte** sowie optionale Uploads an Drittanbieter. Beginne mit einem lokalen Export. Prüfe Koordinaten und Funkkennungen vor dem Teilen. Eine Aufzeichnung in der Nähe deiner eigenen Geräte kann trotzdem Netzwerke aus der Umgebung enthalten oder Beobachtungen mit deinem Zuhause oder deiner Reiseroute verknüpfen. [Markierte RayScout-Dokumentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Für **rein lokale Nutzung** lässt du Upload-Zugangsdaten leer und sperrst den Internetzugriff, bevor du **Live Map & Radar (Live-Karte und Radar)** öffnest. Die Registerkarte startet standardmäßig mit Street Map (Straßenkarte) und ruft bei verfügbarem Standort externe Kartenkacheln ab. Die RSSI-Radaransicht funktioniert offline. [Quellcode der RayScout-Karte und des Radars](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Den nächsten Schritt wählen

Beginne mit der [RayScout-Installationsanleitung](/articles/install-rayscout-orbic-rc400l/), um ein simuliertes Dashboard zu starten oder den Hub zu einem bereits verwalteten RC400L hinzuzufügen. Das [Orbic-Datenschutzlabor mit drei Dashboards](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) erklärt die Rolle von DagShell und die Reihenfolge zur Prüfung der Dienste. Der [Rayhunter-Gerätevergleich](/articles/rayhunter-device-comparison-2026-complete-review/) behandelt Hardwareoptionen. Die [Sicherheitsanalyse zu Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) erklärt die Prüfung von Aufzeichnungen.

**Shop-Hinweis.** Wenn du einen vorbereiteten Orbic möchtest, sieh dir das [STS-Collective-Angebot mit Firmwareauswahl](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) an. Suche RayScout bei Angeboten mit DagShell-Option und bestätige deine Firmwareauswahl vor der Bestellung. Mit **SIMEONONSECURITY** erhältst du bis zu 20 % Rabatt auf berechtigte Artikel.
