---
title: "CompTIA Network+ N10-009: WLAN-Standards und Kanalplanung"
date: 2023-07-11
lastmod: 2027-01-02
toc: true
draft: false
description: "Vergleiche WLAN-Standards, PHY-Datenraten und Durchsatz. Plane Funkkanäle und beurteile Roaming anhand von Messwerten für N10-009."
genre: ["CompTIA Network+", "N10-009", "Netzwerktechnik", "Zertifizierungskurs"]
tags: ["CompTIA Network+", "N10-009", "WLAN-Standards", "Netzwerklabor", "Netzwerkfehlerbehebung", "Prüfungsvorbereitung"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Eine Cartoon-Illustration, die verschiedene drahtlose Netzwerkgeräte und Signale zeigt."
coverCaption: "Entfesseln Sie die Leistung von drahtlosen Netzwerken"
archive-genres: ["Drahtlose Normen", "Drahtlose Technologien", "Drahtlose Vernetzung", "Vernetzung", "Zertifizierungsprüfung"]
archive-tags: ["802.11a", "802.11ac", "802.11ax", "802.11b", "802.11g", "802.11n", "Antennenarten", "Bewährte Praktiken für drahtlose Netzwerke", "Channel Bonding", "CompTIA Netzwerk Plus", "Drahtlose Netzwerkprotokolle", "Drahtlose Netzwerktechnologie", "Drahtlose Normen", "Drahtlose Technologien", "Drahtlose Vernetzung", "Fehlerbehebung bei drahtlosen Netzwerken", "Frequenzen", "Konfiguration des drahtlosen Netzwerks", "Leistung des drahtlosen Netzwerks", "Network+ Zertifizierungsprüfung", "Prüfung zum drahtlosen Netzwerk", "Range", "Schulung zum drahtlosen Netzwerk", "Sicherheit drahtloser Netzwerke", "SSID-Konfigurationen", "Wi-Fi 4", "Wi-Fi 5", "Zertifizierung für drahtlose Netzwerke"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Zurück zum Network+-Kurs](/network-plus-start)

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

WiFi Protected Access (WPA)/WPA2 Personal: Frühe WPA-Personal-Netze nutzten meist TKIP mit einem gemeinsamen Passwort. Für WPA2-Personal verwende AES-basiertes CCMP.

WPA/WPA2 Enterprise: Auch frühe WPA-Enterprise-Netze nutzten TKIP, hier mit 802.1X und einem Authentifizierungsserver. Für WPA2-Enterprise verwende AES-basiertes CCMP.

Behalten Sie die empfohlene WLAN-Authentifizierung und -Verschlüsselung bei, auch wenn Sie die SSID verbergen oder MAC-Adressen filtern.

[Archivierte Prüfungsziele für N10-009, Version 4.0 (PDF)](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktuelle Prüfungsziele für N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### SSID-Konfigurationen

Der Service Set Identifier (SSID) ist eine eindeutige Kennung, die ein drahtloses Netzwerk von einem anderen unterscheidet. Es gibt verschiedene SSID-Konfigurationen, um spezifischen Netzwerkanforderungen gerecht zu werden:

- **Basic Service Set (BSS)**: Ein BSS repräsentiert einen einzelnen Zugangspunkt (AP) und zugehörige Client-Geräte.

- **Erweiterter Dienstsatz (ESS)**: Ein ESS besteht aus mehreren APs, die miteinander verbunden sind und ein einziges logisches Netz bilden.

- **Independent Basic Service Set (Ad-hoc)**: Ad-hoc-Netze ermöglichen es Geräten, direkte Verbindungen herzustellen, ohne dass ein AP erforderlich ist.

- **Roaming**: Roaming ermöglicht es Geräten, nahtlos zwischen APs innerhalb desselben ESS zu wechseln, ohne die Verbindung zu verlieren.

______

Zusammenfassend lässt sich sagen, dass das Verständnis von Wireless-Standards und -Technologien für Netzwerkexperten, die bei der **CompTIA Network+ Zertifizierungsprüfung** glänzen wollen, von entscheidender Bedeutung ist. Durch die Erforschung der verschiedenen 802.11-Standards, Frequenzen, Reichweiten, Kanalbündelung, Antennentypen, Verschlüsselungsstandards und SSID-Konfigurationen können Einzelpersonen eine solide Grundlage für die Prinzipien drahtloser Netzwerke schaffen.

Vergessen Sie nicht, sich über die neuesten Entwicklungen und gesetzlichen Vorschriften im Zusammenhang mit drahtlosen Technologien auf dem Laufenden zu halten, da sich diese schnell weiterentwickeln. Wenn Sie diese Konzepte beherrschen, sind Sie gut gerüstet, um drahtlose Netzwerke effektiv zu entwerfen, einzurichten und Fehler zu beheben.

Welcher Kanal eignet sich am besten? Die Messwerte für Signalstärke und Rauschen beschreiben die Empfangsqualität. Prüfen Sie die Kanalbelegung mit einer Spektrumanalyse und die Kanalzuweisungen benachbarter APs im AP-Inventar. In einem weiteren fiktiven Beispiel stehen vier benachbarten APs vier zugelassene, direkt aneinandergrenzende Kanäle mit je 20 MHz in einem Block von 80 MHz zur Verfügung. Weisen Sie jedem AP den gesamten Block zu, nutzen alle vier zwangsläufig denselben Kanal. Beginnen Sie mit einem eigenen Kanal von 20 MHz pro AP. Vergleichen Sie vor der Freigabe den Datendurchsatz, die Zahl der Übertragungswiederholungen und die belegte Funkzeit zur Hauptverkehrszeit. [Leitfaden von Cisco Meraki für WLANs mit hoher Gerätedichte](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referenzen

- [US-Kommunikationsbehörde (FCC)](https://www.fcc.gov/)
- [Zertifizierungen der Wi-Fi Alliance](https://www.wi-fi.org/)

## WLAN und Zugangspunkt bestimmen (Ziel 2.3)

Die SSID ist der für Clients sichtbare Netzname. In einem erweiterten Dienstverbund nutzen mehrere Zugangspunkte dieselbe SSID mit eigener BSSID je Funkschnittstelle. Auch fremde Netze in der Nähe verwenden mitunter denselben Namen. Bestimmen Sie den Zugangspunkt anhand von BSSID, Kanal und Controllerinventar. Die SSID allein belegt keine gemeinsame Verwaltung.

### Zweite Funkschnittstelle planen und Wechsel prüfen (Ziele 2.3 und 5.4)

Planen Sie auf Papier einen zweiten Mitarbeiter-AP. Lassen Sie den IoT-AP im gemeinsamen Labor getrennt. Im **Infrastrukturnetz** verbinden sich Clients mit einem AP. **Ad hoc** verbinden sich Teilnehmer direkt. Ein **Mesh** nutzt Verbindungen zwischen Knoten als Zubringer. Eine **Punkt-zu-Punkt**-Brücke verbindet zwei feste Standorte, oft mit Richtantennen.

Ein **autonomer AP** speichert seine Konfiguration selbst. Ein **zentral gesteuerter AP** erhält Richtlinien vom Controller. Verwenden Sie für beide Mitarbeiter-APs denselben erweiterten Netzwerknamen (ESSID) und kompatible Sicherheitseinstellungen. Notieren Sie für jede Funkschnittstelle eine eigene BSSID.

- **Kanalplanung.** Wählen Sie in den USA bei 2,4 GHz und 20 MHz Breite nach lokaler Prüfung unter den überlappungsfreien Kanälen 1, 6 und 11. Im fiktiven Beispiel ist 1 stark, 6 mäßig und 11 gar nicht belegt. Starten Sie mit einem AP auf 11 bei 20 MHz und messen Sie erneut. Breitere Kanäle brauchen mehr Spektrum. Signalstärke allein zeigt keinen freien Kanal.
- **Funkvorschriften.** IEEE 802.11h umfasst dynamische Frequenzwahl (DFS) und Sendeleistungsregelung. Auf betroffenen 5-GHz-Kanälen erfordert erkanntes Radar einen Kanalwechsel. Vergleichen Sie Kanalereignisse mit Verbindungsabbrüchen.
- **Bandsteuerung.** Ein AP lenkt geeignete Clients zu einem anderen Band wie 5 GHz. Der Client entscheidet über die Verbindung. Prüfen Sie vor der Kapazitätsplanung die 6-GHz-Unterstützung auf beiden Seiten.

**Roaming-Beispiel.** Ein Laptop wechselt das Büro. Das Signal bleibt stark, die BSSID wechselt, die Authentifizierung scheitert. Prüfen Sie zuerst Sicherheitsprofil und Authentifizierungsprotokolle des zweiten AP. Gelingt die Anmeldung, aber das Gateway fehlt, vergleichen Sie die VLAN-Zuordnungen. Ziehen Sie für den Signal-Rausch-Abstand (SNR) in dB den Rauschpegel in dBm von der Empfangsleistung in dBm ab. Für das Lager ergibt sich `−74 − (−89) = 15 dB`.

## Nächste Schritte

Lies [Mobilfunktechniken und drahtlose Kommunikation (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) oder kehre zum [Network+-Kurs](/network-plus-start/) zurück.

## Aufbauendes Labor, Station 09: WLAN-Standards

Erweitere die [gemeinsame Kurstopologie](/network-plus-start/#aufbauendes-n10-009-labor) in einer isolierten Kopie des Simulators. Speichere den Ausgangszustand als `09-before`.

**Ziel und Aufgaben.** Zeichne AP1 und einen vorgeschlagenen zweiten AP in den Grundriss. Notiere SSID, BSSID, Band, Kanal, Breite, Sicherheit, Antenne und Clienttyp. Werte sechs Stichproben mit RSSI, Rauschen und SNR aus. Erkläre 802.11h, Bandsteuerung, Roaming und die Unterschiede zwischen eigenständigen und zentral verwalteten APs. Vergleiche PHY-Rate und gemessenen Durchsatz.

### Erwartete Nachweise

Sichere Befehlsausgaben, Paketdaten, Zählerstände, Zeichnungen oder Protokolle zu jedem Ergebnis. Vergleiche deine Beobachtungen mit Topologie und Adressplan. Erkläre jede Abweichung vor einer Änderung.

### Störung einführen und beheben

Lege beide APs auf denselben breiten Kanal. Notiere das Risiko, dass sie um Sendezeit konkurrieren. Überarbeite den Plan und speichere die korrigierte Anordnung.

### Abgabe und Bestehensbedingung

Reiche **`09-wireless-channel-plan.md`** ein. Nenne Zweck, betroffene Knoten, Risiko, Rücknahme, Nachweise für Ausgangslage, Störung und Wiederherstellung sowie die Entfernung aller Teständerungen.

**Bestanden:** Der Plan verbindet Kanalbreite, Überlappung, Signal, Rauschen, Antenne, Roaming und Sicherheit mit den Messwerten.

[Vorherige Aufgabe](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Nächste Aufgabe](/network-plus/network-plus-course-wireless-security-iot-access/)

### Nachvollziehbarer Ablauf mit Beispiel

Packet Tracer zeigt die WLAN-Anmeldung der Clients. Verwende für eine kalibrierte Funkmessung eine separate Vor-Ort-Erhebung. Nutze für die Funkanalyse die vorgegebenen Werte aus dem Grundriss: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Jede Gruppe enthält RSSI, Rauschen und SNR. Wähle Kanäle und Breiten anhand der passenden Aufzeichnungen. Kennzeichne die Stichproben als vorgegeben.

**Welcher Kanal passt?** Die sechs Stichproben beschreiben den Empfang. Ermittle Kanalbelegung und benachbarte APs anhand einer Spektrummessung und des AP-Inventars. In einem fiktiven Plan sind vier benachbarte 20-MHz-Kanäle innerhalb eines 80-MHz-Blocks für vier nahe beieinanderliegende APs zugelassen. Wenn jeder AP den ganzen Block belegt, verwenden alle denselben Kanal. Beginne mit einem 20-MHz-Kanal pro AP. Vergleiche Durchsatz, Wiederholungen und Funkzeit während der Hauptlast. [Cisco-Meraki-Leitfaden für WLANs mit hoher Clientdichte](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Zentrale Quellen

- [CompTIA Network+: Prüfungsziele für N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [IEEE-Norm 802.11](https://standards.ieee.org/ieee/802.11/10548/)
