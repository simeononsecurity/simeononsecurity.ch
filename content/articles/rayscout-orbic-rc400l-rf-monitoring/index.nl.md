---
title: "RayScout op de Orbic RC400L: wifi- en mobiele monitoring"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Lees hoe RayScout wifi- en mobiele waarnemingen van de Orbic RC400L combineert met meldingen van EFF Rayhunter."
genre: ["Draadloze beveiliging", "Privacy", "Netwerkdiagnostiek"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Wifi-monitoring", "Mobiele beveiliging"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Redactionele illustratie van een compacte hotspot naast afzonderlijke wifi- en mobiele signaalpatronen."
coverCaption: ""
---
RayScout maakt van de Orbic RC400L een lokaal dashboard voor waarnemingen van wifi en mobiele netwerken. Het onafhankelijke Go-project van AnubisDarkwatch draait naast EFF Rayhunter en haalt geselecteerde Rayhunter-meldingen op. Het belangrijkste voordeel is context. Je ziet de draadloze omgeving in de buurt en de bevindingen van Rayhunter op één plek. Open daarna Rayhunter om de onderliggende mobiele opname te bekijken. [RayScout-project](https://github.com/anubisdarkwatch/RayScout)

Gebruik voor onderzoek naar uitsluitend mobiele surveillance eerst Rayhunter. Voeg RayScout toe wanneer wifi-waarnemingen, locatiegebonden exports of optionele Bluetooth-sensoren een specifieke vraag helpen beantwoorden. Dit overzicht behandelt RayScout-versie 1.0.1, uitgebracht op 2 december 2026. De functies hieronder komen uit de getagde broncode en projectdocumentatie. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Wat RayScout waarneemt

| Invoer | Standaard RC400L | Verwachting |
| --- | --- | --- |
| Wifi | Ja | Waarnemingen van toegangspunten op 2,4 en 5 GHz, met leveranciersaanwijzingen op basis van MAC-adresprefixen. |
| Mobiel netwerk | Ja | Celgegevens van de modem en een apart overzicht van Rayhunter-meldingen. |
| Bluetooth Low Energy | Sensor toevoegen | De gedocumenteerde XIAO ESP32-S3-companion stuurt Bluetooth-waarnemingen naar de hub. |
| GPS | Locatiebron toevoegen | Een telefoon of compatibele companion levert de positie voor geografische logging. |
| LoRa | Compatibele hardware toevoegen | Het optionele Wio-SX1262-relais verstuurt meldingen via radio. |

RayScout gebruikt de wifi-scantools van de hotspot en vraagt de modem periodiek om celgegevens. Wifi-scans kunnen normaal probeverkeer versturen. Een LoRa-relais zendt wanneer je het voor meldingen gebruikt. De RC400L is een LTE-hotspot. Ondersteuning van RayScout voor het uitlezen van nieuwere mobiele velden voegt geen 5G-radio toe aan de Orbic. [Getagde RayScout-documentatie](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Handleiding Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Waarom Rayhunter geïnstalleerd blijft

**Rayhunter analyseert de eigen mobiele signalering van de hotspot** op patronen die verband houden met simulatoren van mobiele basisstations. **RayScout vat geselecteerde bevindingen van Rayhunter samen** en zet ze naast eigen waarnemingen. Open de oorspronkelijke opname in Rayhunter wanneer je de heuristieknaam, timing of vastlegging nodig hebt. Een mastwissel in RayScout en een waarschuwing van Rayhunter zijn verschillende bewijzen. Geen van beide identificeert de beheerder van een zender in de buurt. [Introductie van Rayhunter door EFF](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Bevindingen van EFF uit vroege implementaties](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Stel dat je eigen toegangspunt na het toevoegen van een mesh-node verschijnt onder een tweede radioadres. RayScout geeft je een plek om de waarnemingen te vergelijken. Controleer de radio-inventaris van je router voordat je de nieuwe vermelding als onverwacht beoordeelt. Als Rayhunter rond hetzelfde tijdstip een mobiele gebeurtenis meldt, inspecteer en registreer die gebeurtenis apart. Alleen een gedeeld tijdstip is geen grond om beide met elkaar te verbinden.

## Het dashboard lezen en exports behandelen

Open op het privé-wifi van de Orbic **`http://192.168.1.1:8090`** voor RayScout en **`http://192.168.1.1:8080`** voor Rayhunter. Beide gebruiken HTTP. Behandel het hotspot-wifi als toegangsgrens en stel de interfaces niet beschikbaar op gedeelde of openbare netwerken. De server van RayScout biedt naast waarnemingen ook instellingen en exportacties. [Dashboarddocumentatie van RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Webinterfacehandleiding van Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout biedt exports als **WiGLE CSV, GeoJSON en KML**, met optionele uploads naar derden. Begin met een lokale export. Controleer coördinaten en radio-identificaties voordat je gegevens deelt. Een trace rond je eigen apparatuur kan nog steeds netwerken in de buurt bevatten of je waarnemingen koppelen aan je woning of reisroute. [Getagde RayScout-documentatie](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

Voor **alleen lokaal gebruik** laat je uploadgegevens leeg en blokkeer je internettoegang voordat je **Live Map & Radar (livekaart en radar)** opent. Het tabblad begint standaard met Street Map (straatkaart) en vraagt externe kaarttegels op zodra een locatie beschikbaar is. De RSSI-radarweergave werkt offline. [Broncode van de RayScout-kaart en radar](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Je volgende stap kiezen

Begin met de [RayScout-installatiehandleiding](/articles/install-rayscout-orbic-rc400l/) om een gesimuleerd dashboard te starten of de hub aan een reeds beheerde RC400L toe te voegen. Bekijk het [Orbic-privacylab met drie dashboards](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) voor de rol van DagShell en de volgorde waarin je elke dienst controleert. De [Rayhunter-vergelijking van apparaten](/articles/rayhunter-device-comparison-2026-complete-review/) behandelt hardwarekeuzes. De [beveiligingsanalyse van Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) behandelt het beoordelen van opnamen.

**Winkelvermelding.** Bekijk voor een voorbereide Orbic de [STS Collective-vermelding met firmwarekeuze](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Zoek RayScout op vermeldingen met een DagShell-optie en controleer je firmwarekeuze voordat je bestelt. Gebruik **SIMEONONSECURITY** voor maximaal 20% korting op in aanmerking komende artikelen.
