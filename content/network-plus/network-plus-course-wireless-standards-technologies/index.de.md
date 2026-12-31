---
title: "CompTIA Network+ N10-009: WLAN-Standards und Kanalplanung"
date: 2023-07-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Vergleiche WLAN-Standards, PHY-Datenraten und Durchsatz. Plane Funkkanäle und beurteile Roaming anhand von Messwerten für N10-009."
genre: ["Technologie", "Vernetzung", "Drahtlose Vernetzung", "Zertifizierungsprüfung", "CompTIA Network+", "IT-Ausbildung", "IT-Zertifizierung", "Drahtlose Normen", "Drahtlose Technologien", "Informationstechnologie"]
tags: ["CompTIA Netzwerk Plus", "Network+ Zertifizierungsprüfung", "Drahtlose Normen", "Drahtlose Technologien", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "Wi-Fi 4", "Wi-Fi 5", "Wi-Fi 6", "Frequenzen", "Range", "Channel Bonding", "Antennenarten", "Verschlüsselungsstandards", "SSID-Konfigurationen", "Drahtlose Vernetzung", "Prüfung zum drahtlosen Netzwerk", "Schulung zum drahtlosen Netzwerk", "Zertifizierung für drahtlose Netzwerke", "Drahtlose Netzwerktechnologie", "Sicherheit drahtloser Netzwerke", "Leistung des drahtlosen Netzwerks", "Drahtlose Netzwerkprotokolle", "Konfiguration des drahtlosen Netzwerks", "Fehlerbehebung bei drahtlosen Netzwerken", "Bewährte Praktiken für drahtlose Netzwerke"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Eine Cartoon-Illustration, die verschiedene drahtlose Netzwerkgeräte und Signale zeigt."
coverCaption: "Entfesseln Sie die Leistung von drahtlosen Netzwerken"
---

#### [Zurück zum Network+-Kurs](/network-plus-start) {#click-here-to-return-to-the-network-plus-course-page}

Drahtlose Netzwerke spielen in unserer vernetzten Welt eine entscheidende Rolle, da sie eine nahtlose Kommunikation und den Zugang zum Internet ermöglichen. Als Teil der **CompTIA Network+ Zertifizierungsprüfung** ist es wichtig, verschiedene Wireless-Standards und -Technologien zu verstehen. In diesem Artikel befassen wir uns mit den **802.11-Standards**, Frequenzen, Reichweite, Kanalbündelung, Antennentypen, Verschlüsselungsstandards und SSID-Konfigurationen, die üblicherweise in drahtlosen Netzwerken verwendet werden.

______

## Verschiedene 802.11-Standards erforschen

Die 802.11-Standards, gemeinhin als Wi-Fi bekannt, definieren die Spezifikationen für drahtlose lokale Netzwerke (WLANs).
Im Folgenden werden einige der am weitesten verbreiteten 802.11-Standards näher erläutert:

| Standard | Jahr | Frequenzband | Maximale PHY-Datenrate |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Bis zu 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Bis zu 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (Zertifizierung) | 2,4 GHz / 5 GHz | Bis zu 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (Zertifizierung) | 6 GHz (Erweiterung) | Bis zu 9,6 Gbit/s |

IEEE veröffentlichte [802.11ac 2013](https://ieeexplore.ieee.org/document/7797535/) und [802.11ax 2021](https://standards.ieee.org/ieee/802.11ax/7180/). Die letzten beiden Tabellenzeilen nennen den Start der [Wi-Fi-6-Zertifizierung](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) und der [Wi-Fi-6E-Zertifizierung](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Wi-Fi 6E erweitert 802.11ax auf 6 GHz. Prüfe örtliche Vorgaben und den Gerätesupport vor der Aktivierung. Die Tabelle nennt Obergrenzen der physikalischen Schicht. Ein 802.11ac-Client mit einem räumlichen Datenstrom erreicht bei 80 MHz unter idealen Bedingungen knapp 433 Mbit/s, selbst an einem Zugangspunkt mit acht Datenströmen. Bei 160 MHz und acht Datenströmen liegt das theoretische Maximum bei 6,93 Gbit/s. Vergleiche die ausgehandelte Datenrate mit dem gemessenen Anwendungsdurchsatz. Notiere Kanalbreite, Datenströme, Störungen und Auslastung. [Datentabelle zu 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Frequenzen, Reichweite und Kanalbindung in drahtlosen Netzwerken

In drahtlosen Netzwerken werden verschiedene Frequenzen verwendet, von denen jede ihre eigenen Eigenschaften hat. Im Folgenden werden die gebräuchlichen Frequenzen und ihre Auswirkungen auf Reichweite und Kanalbindung untersucht.

### Frequenzen und Reichweite

- **2,4 GHz**: Diese Frequenz ist weit verbreitet und bietet eine bessere Abdeckung über größere Entfernungen. Sie ist jedoch anfälliger für Störungen durch andere Geräte, wie z. B. Mikrowellen und schnurlose Telefone.

- **5GHz**: Die 5-GHz-Frequenz bietet im Vergleich zur 2,4-GHz-Frequenz höhere Datenraten und weniger Störungen. Die Reichweite ist jedoch geringer, da die Signale bei dieser Frequenz stärker gedämpft werden.

- **6 GHz**: Wi-Fi 6E nutzt zusätzliches Spektrum und weitere Kanäle, soweit örtliche Vorschriften sie erlauben. Die Geräte müssen 6 GHz unterstützen. Bei gleicher Sendeleistung und gleichem Aufbau reicht 6 GHz durch Wände meist weniger weit als 2,4 GHz. Plane die Standorte der Access Points anhand einer Funkmessung.

### Kanäle

Drahtlose Netzwerke sind in Kanäle unterteilt, und die verfügbaren Kanäle können je nach Regulierungsbereich variieren.

**Regulatorische Auswirkungen**: Verschiedene Länder haben spezifische Vorschriften für die Nutzung drahtloser Frequenzen. In den Vereinigten Staaten zum Beispiel regelt die Federal Communications Commission (FCC) die drahtlose Kommunikation unter Teil 15 ihrer Regeln und Vorschriften.

**Kanalbündelung**: Die Kanalbündelung ermöglicht die Zusammenlegung mehrerer Kanäle, um die für die Datenübertragung verfügbare Gesamtbandbreite zu erhöhen. Es verbessert die Netzleistung, indem es höhere Datenraten ermöglicht.

______

## Übersicht der Antennentypen, Verschlüsselungsstandards und SSID-Konfigurationen

Drahtlose Netzwerke basieren auf verschiedenen Komponenten, darunter Antennen, Verschlüsselungsstandards und SSID-Konfigurationen. Sehen wir uns jede dieser Komponenten im Detail an.

### Antennentypen

Drahtlose Netzwerke verwenden verschiedene Antennentypen zum Senden und Empfangen von Signalen. Die beiden häufigsten Typen sind:

- **Omni**: Omnidirektionale Antennen strahlen Signale in alle Richtungen ab und eignen sich daher für die Abdeckung eines großen Gebiets.

- **Richtantennen**: Richtantennen fokussieren die Signale in eine bestimmte Richtung und ermöglichen so Verbindungen mit größerer Reichweite in eine bestimmte Richtung.

### Verschlüsselungsstandards

Die Gewährleistung der Sicherheit drahtloser Netzwerke ist von entscheidender Bedeutung. Verschlüsselungsstandards spielen eine wichtige Rolle beim Schutz des Netzwerkverkehrs vor unberechtigtem Zugriff. Einige häufig verwendete Verschlüsselungsstandards sind:

Wähle Authentifizierung und Verschlüsselung gemeinsam. Bevorzuge WPA3 für neue Netze, wenn die Geräte es unterstützen. Nutze WPA2 mit AES-basiertem CCMP für Geräte ohne WPA3-Unterstützung. Die unten aufgeführten Varianten mit WPA und TKIP dienen der Einordnung älterer Netze.

| Modus | Typische Authentifizierung | Einsatz |
|---|---|---|
| WPA2-Personal | Ein gemeinsames Passwort (PSK) | Kleines Netz mit kompatiblen Geräten |
| WPA3-Personal | SAE | Neues privates Netz mit WPA3-fähigen Geräten |
| WPA2-Enterprise | 802.1X/EAP mit Authentifizierungsserver | Verwaltete Nutzer mit eigenen Zugangsdaten |
| WPA3-Enterprise | 802.1X/EAP mit WPA3-Schutz | Verwaltete Nutzer mit kompatiblen Geräten und kompatibler Infrastruktur |

- **WiFi Protected Access (WPA)/WPA2 Personal**: Diese Verschlüsselungsstandards verwenden den Advanced Encryption Standard (AES) oder das Temporal Key Integrity Protocol (TKIP), um die Netzwerkkommunikation für den persönlichen Gebrauch zu sichern.

- **WPA/WPA2 Enterprise**: Dieser Verschlüsselungsstandard, der AES oder TKIP verwendet, wird üblicherweise in Unternehmensumgebungen eingesetzt und bietet erweiterte Sicherheits- und Authentifizierungsmechanismen.

### SSID-Konfigurationen

Der Service Set Identifier (SSID) ist eine eindeutige Kennung, die ein drahtloses Netzwerk von einem anderen unterscheidet. Es gibt verschiedene SSID-Konfigurationen, um spezifischen Netzwerkanforderungen gerecht zu werden:

- **Basic Service Set (BSS)**: Ein BSS repräsentiert einen einzelnen Zugangspunkt (AP) und zugehörige Client-Geräte.

- **Erweiterter Dienstsatz (ESS)**: Ein ESS besteht aus mehreren APs, die miteinander verbunden sind und ein einziges logisches Netz bilden.

- **Independent Basic Service Set (Ad-hoc)**: Ad-hoc-Netze ermöglichen es Geräten, direkte Verbindungen herzustellen, ohne dass ein AP erforderlich ist.

- **Roaming**: Roaming ermöglicht es Geräten, nahtlos zwischen APs innerhalb desselben ESS zu wechseln, ohne die Verbindung zu verlieren.

______

Zusammenfassend lässt sich sagen, dass das Verständnis von Wireless-Standards und -Technologien für Netzwerkexperten, die bei der **CompTIA Network+ Zertifizierungsprüfung** glänzen wollen, von entscheidender Bedeutung ist. Durch die Erforschung der verschiedenen 802.11-Standards, Frequenzen, Reichweiten, Kanalbündelung, Antennentypen, Verschlüsselungsstandards und SSID-Konfigurationen können Einzelpersonen eine solide Grundlage für die Prinzipien drahtloser Netzwerke schaffen.

Vergessen Sie nicht, sich über die neuesten Entwicklungen und gesetzlichen Vorschriften im Zusammenhang mit drahtlosen Technologien auf dem Laufenden zu halten, da sich diese schnell weiterentwickeln. Wenn Sie diese Konzepte beherrschen, sind Sie gut gerüstet, um drahtlose Netzwerke effektiv zu entwerfen, einzurichten und Fehler zu beheben.

- [Aktuelle Prüfungsziele für N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## WLAN und Zugangspunkt bestimmen (Ziel 2.3)

Die SSID ist der für Clients sichtbare Netzname. In einem erweiterten Dienstverbund nutzen mehrere Zugangspunkte dieselbe SSID mit eigener BSSID je Funkschnittstelle. Auch fremde Netze in der Nähe verwenden mitunter denselben Namen. Bestimmen Sie den Zugangspunkt anhand von BSSID, Kanal und Controllerinventar. Die SSID allein belegt keine gemeinsame Verwaltung.

### Zweite Funkschnittstelle planen und Wechsel prüfen (Ziele 2.3 und 5.4)

Planen Sie auf Papier einen zweiten Mitarbeiter-AP. Lassen Sie den IoT-AP im gemeinsamen Labor getrennt. Im **Infrastrukturnetz** verbinden sich Clients mit einem AP. **Ad hoc** verbinden sich Teilnehmer direkt. Ein **Mesh** nutzt Verbindungen zwischen Knoten als Zubringer. Eine **Punkt-zu-Punkt**-Brücke verbindet zwei feste Standorte, oft mit Richtantennen.

Ein **autonomer AP** speichert seine Konfiguration selbst. Ein **zentral gesteuerter AP** erhält Richtlinien vom Controller. Verwenden Sie für beide Mitarbeiter-APs denselben erweiterten Netzwerknamen (ESSID) und kompatible Sicherheitseinstellungen. Notieren Sie für jede Funkschnittstelle eine eigene BSSID.

- **Kanalplanung.** Wählen Sie in den USA bei 2,4 GHz und 20 MHz Breite nach lokaler Prüfung unter den überlappungsfreien Kanälen 1, 6 und 11. Im fiktiven Beispiel ist 1 stark, 6 mäßig und 11 gar nicht belegt. Starten Sie mit einem AP auf 11 bei 20 MHz und messen Sie erneut. Breitere Kanäle brauchen mehr Spektrum. Signalstärke allein zeigt keinen freien Kanal.
- **Funkvorschriften.** IEEE 802.11h umfasst dynamische Frequenzwahl (DFS) und Sendeleistungsregelung. Auf betroffenen 5-GHz-Kanälen erfordert erkanntes Radar einen Kanalwechsel. Vergleichen Sie Kanalereignisse mit Verbindungsabbrüchen.
- **Bandsteuerung.** Ein AP lenkt geeignete Clients zu einem anderen Band wie 5 GHz. Der Client entscheidet über die Verbindung. Prüfen Sie vor der Kapazitätsplanung die 6-GHz-Unterstützung auf beiden Seiten.

**Roaming-Beispiel.** Ein Laptop wechselt das Büro. Das Signal bleibt stark, die BSSID wechselt, die Authentifizierung scheitert. Prüfen Sie zuerst Sicherheitsprofil und Authentifizierungsprotokolle des zweiten AP. Gelingt die Anmeldung, aber das Gateway fehlt, vergleichen Sie die VLAN-Zuordnungen. Ziehen Sie für den Signal-Rausch-Abstand (SNR) in dB den Rauschpegel in dBm von der Empfangsleistung in dBm ab. Für das Lager ergibt sich `−74 − (−89) = 15 dB`.

**Welcher Kanal eignet sich am besten?** Die Messwerte für Signalstärke und Rauschen beschreiben die Empfangsqualität. Prüfen Sie die Kanalbelegung mit einer Spektrumanalyse und die Kanalzuweisungen benachbarter APs im AP-Inventar. In einem weiteren fiktiven Beispiel stehen vier benachbarten APs vier zugelassene, direkt aneinandergrenzende Kanäle mit je 20 MHz in einem Block von 80 MHz zur Verfügung. Weisen Sie jedem AP den gesamten Block zu, nutzen alle vier zwangsläufig denselben Kanal. Beginnen Sie mit einem eigenen Kanal von 20 MHz pro AP. Vergleichen Sie vor der Freigabe den Datendurchsatz, die Zahl der Übertragungswiederholungen und die belegte Funkzeit zur Hauptverkehrszeit. [Leitfaden von Cisco Meraki für WLANs mit hoher Gerätedichte](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referenzen

- [Federal Communications Commission (FCC)](https://www.fcc.gov/)
- [WiFi Alliance](https://www.wi-fi.org/)
