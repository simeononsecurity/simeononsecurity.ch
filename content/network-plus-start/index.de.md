---
title: "Kurs zu CompTIA Network+ N10-009 und Laborübungen zur Fehlersuche"
date: 2023-07-28
toc: true
draft: false
description: "Übe für N10-009 mit aufeinander aufbauenden Laborübungen, einer Abschlussprüfung mit drei Fehlern, Beispielprotokollen und einer Übung zum IPv6-Rückweg."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Netzwerktechnik", "Zertifizierungskurs"]
tags: ["CompTIA Network+", "N10-009", "Netzwerklabor", "Netzwerkkonzepte", "Netzwerkimplementierung", "Netzwerkbetrieb", "Netzwerksicherheit", "Fehlerbehebung im Netzwerk", "Prüfungsvorbereitung"]
course_landing: true
course_keywords: ["Fehlerbehebung im Netzwerk"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Eine Cartoon-Illustration einer Person, die ein Network+-Zertifizierungsabzeichen hält, umgeben von Netzwerkgeräten und Kabeln, die den Network+-Mastery-Kurs darstellt."
coverCaption: "Stärke deine Netzwerk-Karriere"
---

**Die Prüfung N10-009 hat fünf Domänen.** Prüfe jedes Thema anhand der offiziellen Prüfungsziele, bevor du deine Prüfung buchst. Dieser Kurs ist ein Lernleitfaden und kein Ersatz für betreute Konfigurationspraxis.

| Domäne | Gewichtung | Lernschwerpunkt |
|---|---:|---|
| **Netzwerkkonzepte** | 23% | Protokolle, Adressierung, Ports und Architektur |
| **Netzwerkimplementierung** | 20% | Routing, Switching, Funk und physische Installation |
| **Netzwerkbetrieb** | 19% | Überwachung, Dokumentation, Dienste und Wiederherstellung |
| **Netzwerksicherheit** | 14% | Zugriff, Segmentierung, Härtung und Bedrohungen |
| **Fehlerbehebung im Netzwerk** | 24% | Methodik, Fehlereingrenzung, Werkzeuge und Nachweise |

## Ressourcen

Die aktuellen Themenbezeichnungen stehen im Dokument [Offizielle Prüfungsziele für N10-009 (PDF v6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652). Der AzureEdge-Link unten führt zur Version 4.0.

- [Tipps zum Bestehen von CompTIA-Prüfungen](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Network+ Übungstest (auf Englisch)](/network-plus-practice-test/)
- [Offizielle Prüfungsziele für Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Professor Messers Network-Plus-Videos](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Weitere Lernressourcen](/recommendations/learning_resources/)

## Domäne 1: Netzwerkkonzepte (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Eine informative Grafik mit verbundenen Netzwerkknoten, die die Schichten des OSI-Modells und ihre Funktionen zeigt. Jede Schicht ist farbcodiert und beschriftet und dient als visueller Leitfaden zum Verständnis der Schichten und ihrer Wechselwirkungen." caption="Durch die Netzwerkschichten navigieren: ein visueller Leitfaden zu den Grundlagen des OSI-Modells." >}}

### [OSI-Paketverfolgung und virtuelle Netze](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#einführung-in-netzwerkgrundlagen}

- Einführung in die Bedeutung von Netzwerkgrundlagen
- Überblick über das OSI-Modell und Kapselungskonzepte
- Netzwerktopologien und ihre Eigenschaften erkunden
- Ausführliche Erklärung der sieben Schichten des OSI-Modells
- Funktionen, Protokolle und Beispiele zu jeder Schicht
- Betonung der Rolle der Kapselung bei der Datenübertragung
- Verschiedene Netzwerktopologien erkunden: Bus, Stern, Ring, Mesh und Hybrid
- Vorteile, Nachteile und Einsatzfälle jeder Topologie
- Auswirkungen der Topologie auf Netzwerkleistung und Fehlertoleranz
- Vergleich von LAN, WAN, MAN, PAN und WLAN
- Umfang und typische Einsatzfälle der einzelnen Netzwerktypen
- Unterschied zwischen Client-Server- und Peer-to-Peer-Netzen
- ICMP und HTTP über einen Router verfolgen, die Wiederherstellung des Uplinks prüfen und moderne Netzwerkentwürfe vergleichen

[Eine falsche VLAN-Zuweisung am virtuellen Switch finden](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Prüfe, was ein GRE-Tunnel schützt (Ziele 1.4 und 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Kabel, Steckverbinder und IP-Adressierung (auf Englisch)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#kabel-steckverbinder-und-ip-adressierung}

- Überblick über Kabeltypen und ihren passenden Einsatz
- Steckverbinder, Anschlussnormen und Glasfaserarten erklären
- Subnetze konfigurieren und IP-Adressierungsschemata verstehen

### [Ports, Protokolle und Netzwerkdienste (auf Englisch)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#ports-protokolle-und-netzwerkdienste}

- Gängige Ports und Protokolle und ihre Anwendungen erklären
- Verschlüsselte Alternativen für sichere Kommunikation vorstellen
- IP-Protokolltypen verstehen und verbindungsorientierte von verbindungslosen Verfahren unterscheiden

### [Netzwerkdienste, DHCP, DNS und sichere Zeit](/network-plus/network-services-connectivity-options-architecture/) {#netzwerkdienste-konnektivitätsoptionen-und-architektur}

- DHCP-, DNS- und NTP-Dienste und ihre Funktionen erkunden
- [Bei einem DHCP-Fehler die Daten von Client, Relay und Server vergleichen](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Aktualität, Abweichung und Authentifizierung einer Zeitprobe prüfen](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [DNSSEC über eine verschlüsselte Verbindung prüfen](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Einen negativen DNS-Cacheeintrag untersuchen](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Grundlegende Unternehmens- und Rechenzentrumsarchitektur verstehen
- Cloud-Konzepte und Konnektivitätsoptionen zusammenfassen
- Verschiedene Verbindungstypen in Storage Area Networks erklären
- Fibre Channel, FCoE und iSCSI-Technologien besprechen

### [Cloud-Computing und Infrastrukturkonzepte (auf Englisch)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#cloud-computing-und-infrastrukturkonzepte}

- Bereitstellungsmodelle verstehen: öffentlich, privat, hybrid und Community
- Dienstmodelle erklären: SaaS, IaaS, PaaS und DaaS
- Einführung in Infrastructure as Code und ihre Bedeutung für die Automatisierung
- Sicherheitsauswirkungen von Cloud-Computing und Mandantenfähigkeit erkunden
- Konzepte von Elastizität und Skalierbarkeit in Netzwerken verstehen
- Bedeutung von Maßnahmen zur Netzwerksicherheit hervorheben


## Domäne 2: Netzwerkimplementierung (20%)

{{< figure src="network-devices-management.webp" alt="Ein Bild eines Netzwerktechnikers, der ein Bedienfeld mit verschiedenen Netzwerkgeräten wie Routern, Switches und Access Points verwaltet. Der Techniker verbindet Kabel, konfiguriert Einstellungen und optimiert die Netzwerkleistung. Die Geräte sind zur Übersicht beschriftet und farbcodiert." caption="Das Netzwerk beherrschen: effizientes Verwalten von Netzwerkgeräten." >}}

### [Einführung in Netzwerkgeräte (auf Englisch)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#einführung-in-netzwerkgeräte}

- Überblick über Netzwerkgeräte und ihre Rollen
- Erklärung von Layer-2-Switches, Routern, Hubs, Access Points und weiteren Geräten
- Vergleich verschiedener Netzwerkgeräte und ihrer Funktionen

### [Routing-Technologien und Konzepte](/network-plus/routing-technologies-concepts/)

- [Verzögerung in der Ausgangswarteschlange prüfen](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Dynamische Routingprotokolle verstehen: RIP, OSPF, EIGRP, BGP
- Link-State-, Distance-Vector- und hybride Routingprotokolle erklären
- Konfiguration und Nutzung von statischem Routing und Standardrouten

### [QoS-Warteschlangen, Verkehrsformung und Ratenkontrolle (auf Englisch)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#bandbreitenmanagement-und-qos}

- [Warteschlange bei einer Lastspitze berechnen und die Ratenbegrenzung wählen (auf Englisch)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Einführung in Bandbreitenmanagement und Traffic Shaping
- Prinzipien und Techniken von Quality of Service (QoS) erklären
- QoS zur Priorisierung von Netzwerkverkehr umsetzen

### [VLANs, Switchports und Portsicherheit (auf Englisch)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#ethernet-switching-funktionen-und-konfigurationen}

- VLANs und Voice-VLANs konfigurieren und bereitstellen
- Portkonfigurationen, Tagging und Aggregation erklären
- Portsicherheit, Mirroring und Jumbo Frames umsetzen

### [ARP-Zuordnungen und Prüfung von IPv6-Adresskonflikten](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#adressauflösungsprotokoll-arp-und-nachbarerkennungsprotokoll-ndp}

- ARP verstehen und seine Rolle beim Auflösen von IP-Adressen in MAC-Adressen
- Nachbarerkennungsprotokoll (NDP) in IPv6-Netzen erklären
- Häufige Probleme mit ARP und NDP beheben

[DHCP- und statische ARP-Nachweise vergleichen](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Wiederherstellung nach einem IPv6-Adresskonflikt prüfen](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Funkstandards und Technologien](/network-plus/network-plus-course-wireless-standards-technologies/)

- Verschiedene 802.11-Standards erkunden: a, b, g, n, ac, ax
- Frequenzen, Reichweite und Kanalebündelung in Funknetzen
- Überblick über Antennentypen, Verschlüsselungsstandards und SSID-Konfigurationen

### [Mobilfunktechnologien und drahtlose Kommunikation (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#mobilfunktechnologien-und-drahtlose-kommunikation}

- Mobilfunktechnologien verstehen: CDMA, GSM, LTE, 3G, 4G, 5G
- Konzepte MIMO und MU-MIMO in der drahtlosen Kommunikation erkunden
- Fortschritte und Auswirkungen von Mobilfunknetzen analysieren


## Domäne 3: Netzwerkbetrieb (19%)

{{< figure src="network-performance-monitoring.webp" alt="Ein Bild eines Network Operations Center (NOC) mit mehreren Bildschirmen, die Leistungskennzahlen in Echtzeit, Protokolle und Daten von Umgebungssensoren zeigen. Techniker überwachen und steuern die Netzwerkleistung und bearbeiten auftretende Probleme. Das NOC ist gut organisiert und mit modernen Überwachungswerkzeugen ausgestattet." caption="Netzwerkleistung optimieren: im Network Operations Center (NOC)." >}}

### [Netzwerkleistung überwachen und steuern (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#leistungsüberwachung-und--management}
- Einführung in Leistungskennzahlen und Sensoren
- Leistungskennzahlen von Geräten und Gehäusen verstehen
- Temperatur, CPU-Auslastung und Speicher überwachen
- Netzwerkkennzahlen: Bandbreite, Latenz und Jitter
- Überblick über SNMP (einfaches Netzwerkverwaltungsprotokoll)
- Traps, OIDs und MIBs zur Überwachung nutzen

### [Netzwerkprotokolle und Protokollierung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#netzwerkprotokolle-und-protokollierung}
- Bedeutung von Protokollen auf Netzwerkgeräten
- Protokollprüfungen und ihre Bedeutung
- Protokollarten: Verkehrsprotokolle, Audit-Protokolle, Syslog
- Protokollierungsstufen und Schweregrade
- Schnittstellenstatistiken und -status und ihre Interpretation
- Überwachung von Schnittstellenfehlern oder Warnmeldungen

### [Umweltfaktoren und Sensoren (auf Englisch)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#umweltfaktoren-und-sensoren}
- Umweltfaktoren überwachen: Temperatur, Luftfeuchtigkeit, Stromversorgung
- Bedeutung der Überwachung von Überflutungen und ihre Auswirkung auf das Netzwerk
- Baselines und ihre Bedeutung bei der Netzwerküberwachung
- Überblick über NetFlow-Daten zur Netzwerkanalyse
- Betriebszeit und Ausfallzeit des Netzwerks verfolgen

### [Pläne, Verfahren und Richtlinien (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#pläne-verfahren-und-richtlinien}
- Einführung in Pläne und Verfahren im Netzwerkbetrieb
- Änderungsmanagement und seine Rolle für die Netzwerkstabilität
- Plan für Vorfallreaktion, Notfallwiederherstellung und Geschäftskontinuität
- Systemlebenszyklus und seine Auswirkung auf den Netzwerkbetrieb
- Standard Operating Procedures (SOPs) für das Netzwerkmanagement

### [Dokumentation und Richtlinien (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#dokumentation-und-richtlinien}
- Bedeutung organisatorischer Dokumente und Richtlinien
- Überblick über übliche Dokumentation: Netzwerkpläne, Verkabelungspläne
- Standortprüfberichte und Audit- und Bewertungsberichte
- Basiskonfigurationen und ihre Rolle im Netzwerkmanagement
- Übliche Vereinbarungen verstehen: NDA, SLA, MOU

### [Netzwerkverfügbarkeit und Ausfallsicherheit (auf Englisch)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#netzwerkverfügbarkeit-und-ausfallsicherheit}
- Konzepte für Hochverfügbarkeit (HA) und Notfallwiederherstellung (DR) erklären
- Lastverteilung und ihre Rolle für die Netzwerkverfügbarkeit
- Multipathing und NIC-Teaming für Redundanz
- Redundante Hardware und Clustering für höhere Ausfallsicherheit
- Gebäude- und Infrastrukturunterstützung für die Betriebszeit des Netzwerks

### [Sicherung und Wiederherstellung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#sicherung-und-wiederherstellung}
- Bedeutung von Sicherung und Wiederherstellung von Netzwerkgeräten
- Gerätezustand und Konfiguration sichern und wiederherstellen
- Verschiedene Wiederherstellungsstandorte verstehen: kalt, warm, heiß und Cloud
- Redundanz- und Hochverfügbarkeitsmechanismen (HA) umsetzen
- MTTR, MTBF, RTO und RPO im Netzwerkbetrieb

## Domäne 4: Netzwerksicherheit (14%)

{{< figure src="network-security-administration.webp" alt="Ein Bild eines Netzwerkadministrators, der eine Netzwerkfirewall konfiguriert, Zugriffskontrolllisten (ACLs) umsetzt und Patch- und Firmware-Updates auf Netzwerkgeräten verwaltet. Der Administrator arbeitet sorgfältig daran, die Netzwerksicherheit zu erhöhen und vor Schwachstellen zu schützen." caption="Netzwerksicherheit stärken: die Wachsamkeit des Administrators in Aktion." >}}

### [Härtungstechniken für Netzwerke (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#härtungstechniken-für-netzwerke}
- Einführung in die Netzwerkhärtung
- Bewährte Verfahren für die Netzwerkhärtung
- SNMP (einfaches Netzwerkverwaltungsprotokoll) absichern
- Router Advertisement (RA) Guard umsetzen
- Portsicherheit und dynamische ARP-Prüfung konfigurieren
- Control-Plane-Policing und private VLANs

### [Physische Sicherheit und ihre Bedeutung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#physische-sicherheit-und-ihre-bedeutung}
- Bedeutung der physischen Sicherheit verstehen
- Bewährte Verfahren für physische Sicherheit umsetzen
- Switchports absichern und nicht benötigte Dienste deaktivieren
- Standardpasswörter ändern und Passwortkomplexität erzwingen
- DHCP Snooping umsetzen und das Standard-VLAN ändern

### [Korrekturen und Firmware-Aktualisierungen verwalten (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#patch--und-firmware-management}
- Bedeutung von Patch- und Firmware-Management für die Netzwerksicherheit
- Bewährte Verfahren für Patches und Firmware-Updates
- Zugriffskontrolllisten und rollenbasierte Zugriffe konfigurieren
- Firewallregeln und implizites und explizites Verweigern verstehen
- Sicherheitsaspekte für Funknetze und bewährte Verfahren

### [Funksicherheit und IoT-Zugriff](/network-plus/network-plus-course-wireless-security-iot-access/) {#funksicherheit-und-iot-zugriff}
- MAC-Filterung und passende Antennenplatzierung umsetzen
- Geeignete Sendeleistungen für Funknetze einstellen
- Client-Isolierung im Funknetz und Gastnetz-Isolierung konfigurieren
- Preshared Keys (PSKs) und EAP (erweiterbares Authentifizierungsprotokoll) verstehen
- Geofencing und Anmeldeportal für mehr Funksicherheit erkunden
- Aspekte für IoT-Zugriff und Absicherung von IoT-Geräten

### [Erkennungs- und Präventionsmethoden (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#erkennungs--und-präventionsmethoden}
- Verschiedene Erkennungsmethoden für die Netzwerksicherheit erkunden
- Kamerabasierte Erkennung und Bewegungsmeldung umsetzen
- Asset-Tags und Manipulationserkennung nutzen
- Mitarbeiterschulung und ihre Rolle bei der Prävention
- Zugangskontrollhardware wie Badge-Leser und Biometrie umsetzen
- Bedeutung abgeschlossener Racks, Schränke und Zugangsschleusen

### [Entsorgung und Bereinigung von Assets (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#entsorgung-und-bereinigung-von-assets}
- Bewährte Verfahren für die Entsorgung von Assets in der Netzwerksicherheit
- Werkseinstellungen zurücksetzen und Konfigurationen löschen
- Geräte vor der Entsorgung bereinigen, um Datensicherheit zu gewährleisten
- Geeignete Methoden zur sicheren Entsorgung von Netzwerkassets


## Domäne 5: Fehlerbehebung im Netzwerk (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="Ein Bild eines Netzwerktechnikers, der Diagnosewerkzeuge wie einen Kabeltester und einen Laptop mit Netzwerk-Softwarewerkzeugen nutzt, um Verbindungsprobleme zu diagnostizieren und zu beheben. Der Techniker ist von einem Netzwerkschrank und Kabeln umgeben." caption="Fehlerbehebung im Netzwerk in Aktion: der Techniker behebt Verbindungsprobleme." >}}

### [Methodik zur Fehlerbehebung im Netzwerk](/network-plus/network-troubleshooting-methodology/)

- Einführung in die Fehlerbehebung im Netzwerk
- Problem identifizieren: Informationen sammeln, Nutzer befragen und Symptome bestimmen
- Theorie einer wahrscheinlichen Ursache aufstellen: mehrere Ansätze prüfen und das OSI-Modell nutzen
- Theorie prüfen, um die Ursache zu bestimmen: Theorien bestätigen oder erneut aufstellen
- Aktionsplan aufstellen: Problem lösen und mögliche Auswirkungen bestimmen
- Lösung umsetzen oder eskalieren: Problem beheben oder bei Bedarf eskalieren
- Volle Systemfunktion prüfen: sicherstellen, dass das Problem behoben ist, und vorbeugende Maßnahmen umsetzen
- Erkenntnisse, Maßnahmen, Ergebnisse und Lektionen dokumentieren. Prüfe vor dem Abschluss des Tickets, ob der Nutzer die ursprüngliche Aufgabe erledigen kann.
- [Eine Reparatur mit Rückfallplan vorbereiten](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Fehlerbehebung bei Kabelverbindungsproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#fehlerbehebung-bei-kabelverbindungsproblemen}
- Übliche Kabelaspekte: Durchsatz, Geschwindigkeit und Entfernung
- Geschirmte und ungeschirmte Kabel, Plenum- und Riser-Kabel verstehen
- Kabelanwendungen erkunden: Rollover- und Konsolenkabel, Crossover-Kabel und Power over Ethernet
- Häufige Kabelprobleme beheben: Dämpfung, Störungen, falsche Pinbelegung, defekte Ports, offene und kurzgeschlossene Adern und mehr
- Wichtige Werkzeuge zur Kabeldiagnose: Crimpzange, Auflegewerkzeug, Tongenerator, Kabeltester und mehr

### [Netzwerkwerkzeuge, Gateway-Wiederherstellung und Nachbarn](/network-plus/network-plus-course-network-software-tools-commands/) {#netzwerk-softwarewerkzeuge-und-befehle}
- Wichtige Netzwerk-Softwarewerkzeuge erkunden: WLAN-Analysator, Protokollanalysator, Bandbreitentester und mehr
- Kommandozeilenwerkzeuge verstehen: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert und mehr
- Grundlegende Plattformbefehle zur Fehlerbehebung: `show interface`, `show config`, `show route` und mehr. Prüfe vor der Ausführung die Syntax für das Betriebssystem des Geräts.
- Aspekte bei Netzwerk-Softwarewerkzeugen und Befehlen: Prüfung der Gerätekonfiguration, Routingtabellen und mehr
[Prüfe, welcher Switch am Uplink angeschlossen ist](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Fehlerbehebung bei allgemeinen Netzwerkproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#fehlerbehebung-bei-allgemeinen-netzwerkproblemen}
- Häufige Netzwerkprobleme: Kollisionen, Broadcast-Stürme, doppelte MAC- und IP-Adressen, asymmetrisches Routing und mehr
- Techniken für bestimmte Probleme: Switching-Schleifen, Routing-Schleifen, DHCP-Server-Probleme und mehr
- Netzwerkleistung und Baselines
- Sicherheitsbezogene Probleme behandeln: Firewalleinstellungen, blockierte Dienste, Ports und Adressen und mehr
- Herausforderungen mit DNS, NTP, BYOD und lizenzierten Funktionen erkunden

## Aufbauendes N10-009-Labor

Nutze **Cisco Packet Tracer** in der neuesten stabilen Nicht-Beta-Version, die Cisco Networking Academy anbietet. Die Basis verwendet nur integrierte Packet-Tracer-Geräte. Ein IOS-Image muss nicht heruntergeladen werden. Halte das Projekt von Produktionsnetzen getrennt.

**Voraussetzungen:** Ein Rechner, den die aktuelle Packet-Tracer-Version unterstützt, ein kostenloses Konto bei Cisco Networking Academy und die Berechtigung, Software zu installieren und Projektdateien zu speichern.

**Zeit:** Plane 20 bis 30 Stunden für die 29 Checkpoints und 3 Stunden für die praktische Abschlussprüfung.

### Topologie

```text
Internet-Cloud
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                  AP2 )) IOT1
```

- **R1** leitet die Campus-VLANs und ist über `10.255.0.0/30` mit R2 verbunden.
- **R2** steht für den WAN-Rand. Seine Loopback-Adresse `198.51.100.1/32` steht für ein externes Testziel.
- **SW1** und **SW2** nutzen zwei Verbindungen für spätere Arbeiten an VLANs, Spanning Tree und Aggregation.
- **AP1** bedient die Mitarbeiter-SSID in VLAN 10. **AP2** bedient die IoT-SSID in VLAN 40.
- **PC-A**, **PC-B**, **LAP1** und **IOT1** dienen als Testendpunkte.
- **SRV1** hängt in VLAN 30 an SW2 mit `10.10.30.10/24`. Es bietet unterstützte Packet-Tracer-Dienste, sobald Lektionen sie ergänzen.

### Adressplan

| Segment | IPv4-Präfix | IPv6-Dokumentationspräfix | Gateway |
|---|---|---|---|
| **VLAN 10 Benutzer** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` und `::1` |
| **VLAN 20 Sprache** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` und `::1` |
| **VLAN 30 Server** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` und `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` und `::1` |
| **VLAN 99 Management** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` und `::1` |
| **R1 zu R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

Der Block `2001:db8::/32` ist für Dokumentation reserviert. Das Labor nutzt ihn, um Kollisionen mit echten IPv6-Zuweisungen zu vermeiden.

Die Basiskonfiguration prüft die IPv4-Verbindung zu R2. Richte die für R2 reservierte IPv6-Transitadresse in der optionalen [Übung zum IPv6-Rückweg (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53) ein. Verwende dafür eine separate Projektkopie.

### Packet Tracer legal beziehen

1. Erstelle ein Konto bei Cisco Networking Academy oder nutze ein vorhandenes.
2. Schließe den kostenlosen Kurs [Einführungskurs zu Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000) von Cisco ab.
3. Lade den neuesten stabilen Nicht-Beta-Installer aus dem Kurs herunter. Nutze keinen Mirror, keinen geteilten Installer und kein IOS-Image von Drittanbietern.
4. Installiere das Paket für dein Betriebssystem, akzeptiere die Lizenz von Cisco und melde dich an.
5. Öffne **Help > About**. Notiere die Version in `00-environment.md`.

### Gerätebestand

Füge diese integrierten Geräte hinzu:

| Laborbezeichnung | Packet-Tracer-Gerät | Anzahl |
|---|---|---:|
| **R1, R2** | 2911 Router | 2 |
| **SW1, SW2** | 2960 Switch | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Beliebiges drahtloses IoT-Endgerät | 1 |

### Genaue Portzuordnung

| Geräteport | Verbundener Port | Rolle |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Geroutete Transitverbindung |
| **R1 G0/1** | SW1 G0/1 | 802.1Q-Campus-Trunk |
| **SW1 G0/2** | SW2 G0/1 | 802.1Q-Switch-Trunk |
| **SW1 F0/1** | PC-A F0 | VLAN-10-Zugang |
| **SW2 F0/1** | SRV1 F0 | VLAN-30-Zugang |
| **SW2 F0/2** | PC-B F0 | VLAN-10-Zugang |
| **SW2 F0/3** | AP1 Port 0 | VLAN-10-Zugang für Mitarbeiter |
| **SW2 F0/4** | AP2 Port 0 | VLAN-40-IoT-Zugang |
| **LAP1 Wireless0** | AP1-Funk | Funk für Mitarbeiter |
| **IOT1 wireless** | AP2-Funk | IoT-Funk |

Nutze für alle kabelgebundenen Verbindungen gerade Kupferkabel (Straight-Through). Packet Tracer übernimmt den medienabhängigen Crossover für Ethernet bei diesen Gerätemodellen.

### Basiskonfiguration des Routers

Gib diese Konfiguration auf R1 ein:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Gib diese Konfiguration auf R2 ein:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Basiskonfiguration der Switches

Gib diesen gemeinsamen Block auf beiden Switches ein:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

Gib auf SW1 ein:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

Gib auf SW2 ein:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Endpunkt-Einrichtung

Nutze **Desktop > IP Configuration** auf jedem Endpunkt:

| Endpunkt | IPv4-Adresse | Maske | Gateway | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Öffne bei jedem Access Point die Registerkarte **Config**. Gib AP1 die SSID `LAB-STAFF` und AP2 die SSID `LAB-IOT`. Wähle WPA2-PSK, wenn verfügbar. Erstelle einen Schlüssel nur für das Labor und halte ihn aus eingereichten Screenshots heraus. Verbinde LAP1 mit AP1 und IOT1 mit AP2. Weise LAP1 `10.10.10.30/24` und IOT1 `10.10.40.30/24` mit ihren VLAN-Gateways zu.

### Basisprüfung

Führe aus:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Erwartete Fakten:

- R1 G0/0 und G0/1 zeigen `up/up`.
- R1 listet verbundene Routen für alle fünf VLANs und `10.255.0.0/30`.
- SW1 und SW2 listen die VLANs 10, 20, 30, 40 und 99.
- Die Trunks erlauben alle fünf VLANs.
- PC-A erreicht sein Gateway, SRV1 und das Loopback von R2.
- Die Route zu `198.51.100.1` führt über `10.10.10.1` und `10.255.0.2`.

Speichere die Datei als `network-plus-n10-009-baseline.pkt`. Speichere dann für jeden Checkpoint eine zweite Kopie. Bearbeite die Basisdatei nicht.

### Grenzen von Packet Tracer und Weg über bereitgestellte Nachweise

Packet Tracer bildet nicht jede Technologie aus N10-009 nach. Nutze echte Packet-Tracer-Arbeit nur dort, wo das gewählte Gerät den Befehl oder Dienst unterstützt. Nutze für den Rest die ausgefüllten Beispielnachweise in der passenden Lektion.

| Thema | Kursweg |
|---|---|
| **Kabelpläne, optische Pegel, OTDR, PoE-Budgets** | Analysiere die bereitgestellten Nachweise der physischen Schicht. Behaupte keine simulierte Messung. |
| **Temperatur, Luftfeuchtigkeit, Wasser, Stromversorgung und NetFlow** | Analysiere die bereitgestellten CSV-Beispiele und Schwellenwerte. |
| **LTE, 5G, echte Funkfeldmessungen** | Analysiere bereitgestellte Funk- und Messdaten. |
| **Cloud-IAM, Abrechnung, direkte Konnektivität** | Nutze den lokalen Papierentwurf und die bereitgestellte Routingrichtlinien-Vorlage. Ein Cloud-Konto oder eine Gebühr ist nicht erforderlich. |
| **SNMPv3, NTS, PTP, Syslog über TLS, erweitertes RADIUS** | Nutze bereitgestellte Befehlsprotokolle und Ereignisbeispiele, wenn Packet Tracer die Funktion nicht bietet. |
| **VRRP, Load Balancer, Cluster, Stromversorgung, Wiederherstellungsstandorte** | Nutze den bereitgestellten Ausfalldomänen-Datensatz. Führe in Packet Tracer nur Link- und Routen-Failover aus. |
| **Physischer Zugriff, Kameras, Badges, Entsorgung, Firmware-Ausfall** | Nutze fiktive Datensätze. Behandle das Löschen eines Projekts nicht als physische Kontrolle oder Medienbereinigung. |

### Basisaufbau

1. Erstelle den genauen Gerätebestand und die Portzuordnung.
2. Wende die Router- und Switchkonfigurationen an.
3. Wende die Einstellungen für Endpunkte und Funk an.
4. Führe jeden Prüfbefehl der Basis aus.
5. Behebe jede Abweichung, bevor du Checkpoint 1 beginnst.
6. Speichere die schreibgeschützte Basis und exportiere die Gerätekonfigurationen.

**Erwarteter Basisnachweis:** Jeder Endpunkt erreicht sein Gateway. PC-A erreicht SRV1. R1 erreicht R2 unter `10.255.0.2`. Die MAC-Tabelle der Switches führt jeden angeschlossenen Endpunkt am erwarteten Zugangsport.

**Basisartefakt:** Speichere `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` und die exportierten Konfigurationen. Notiere Name und Version des Simulators.

### Regeln für Checkpoints

Jede Lektion erzeugt ein nummeriertes Artefakt. Jedes Artefakt muss enthalten:

- **Änderungsprotokoll** mit Zweck, betroffenen Geräten, Risiko und Rückbauschritt
- **Nachweis vor der Änderung** aus einem Befehl, einer Aufzeichnung, einem Diagramm, einem Zähler oder einem Datensatz
- **Fehlernachweis** aus dem zugewiesenen kontrollierten Fehler
- **Wiederherstellungsnachweis** nach dem Entfernen des Fehlers
- **Aufräumerklärung** mit dem wiederhergestellten Snapshot oder der beibehaltenen genehmigten Änderung

Ein Checkpoint gilt als bestanden, wenn der erwartete Nachweis übereinstimmt, der Fehler aus Nachweisen diagnostiziert wird, der Dienst nach dem Aufräumen zurückkehrt und das genannte Artefakt vorliegt.

## Praktische Abschlussprüfung

Beginne mit einer Kopie von `network-plus-n10-009-baseline.pkt`. Nutze diese drei festen Fehler, damit Lernende keine zweite Person brauchen:

1. Gib auf SW2 `interface g0/1` und `switchport trunk allowed vlan 10,20,40,99` ein.
2. Öffne auf PC-A **Desktop > IP Configuration** und ersetze das Standard-Gateway durch `10.10.10.254`.
3. Entferne auf R2 `ip route 10.10.0.0 255.255.0.0 10.255.0.1` und füge `ip route 10.10.0.0 255.255.0.0 Null0` hinzu.

Setze jeweils einen Fehler um, ohne die Reparaturschritte weiter unten zu lesen. Speichere jede fehlerhafte Kopie. Diagnostiziere und behebe sie nach der Kursmethode.

1. Eröffne ein Ticket und notiere Umfang, betroffene Nutzer, Sicherheitsgrenzen und Startzeit.
2. Zeichne den erwarteten Paketpfad.
3. Sammle Nachweise zu Schnittstellen, VLANs, Routen, Adressen, Namensauflösung und Diensten.
4. Ordne mindestens zwei Theorien. Prüfe die am wenigsten störende Theorie zuerst.
5. Behebe jede bestätigte Ursache über ein schriftliches Änderungsprotokoll.
6. Prüfe nach der Reparatur Nutzerverkehr, Managementverkehr, Protokolle, Zeit und Überwachung.
7. Stelle den sauberen Snapshot wieder her und wiederhole die zentralen Konnektivitätstests.

**Abgabe:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` und `final-configs/`.

**Erwartete Diagnosen:** Fehler 1 isoliert SRV1, während VLAN-10-Verkehr den Trunk weiter passiert. Fehler 2 stoppt PC-A hinter dem lokalen Subnetz. Fehler 3 erlaubt Verkehr, R1 zu verlassen, bricht aber den Rückweg von R2.

**Reparaturprüfung:** Stelle die erlaubte Liste auf SW2 auf `10,20,30,40,99` zurück, das Gateway von PC-A auf `10.10.10.1`, entferne die Null0-Route auf R2 und stelle `ip route 10.10.0.0 255.255.0.0 10.255.0.1` wieder her. Wiederhole die Basisbefehle und vergleiche die Ausgabe mit `00-connectivity.txt`.

**Bestehenskriterium:** Identifiziere alle drei Fehler, vermeide sachfremde Änderungen, bewahre Nachweise vor und nach der Änderung, stelle jeden erforderlichen Dienst wieder her, erkläre jeden Paketpfad und kehre in den exakten Basisstand zurück.

### Praktische Abschlussprüfung mit bereitgestellten Nachweisen

Wähle für die drei Fehler die **Auswertung der vorliegenden Protokolle**, falls dir ein Simulator oder ein Paketmitschnitt fehlt. Jede Zeile beschreibt einen eigenen Durchlauf ab dem fehlerfreien Ausgangszustand. PC-A und PC-B nutzen VLAN 10. SRV1 nutzt VLAN 30, die Loopback-Schnittstelle gehört zu R2. Wende die Prüfungsziele 2.1, 2.2, 5.1, 5.3 und 5.5 an. Notiere für jede Zeile einen wahrscheinlichen Fehler, eine alternative Erklärung und eine Prüfung, bevor du die erwarteten Diagnosen oben liest.

| Durchlauf | Beobachtungen während des Fehlers |
|---|---|
| **A** | PC-A erreicht PC-B und sein eigenes Gateway, aber nicht SRV1. Der Trunk von SW1 erlaubt VLAN 30. Auf dem Trunk von SW2 stehen die VLANs 10, 20, 40 und 99 auf der Liste der zulässigen VLANs. Der Zugangsport von SRV1 ist in VLAN 30 aktiv. |
| **B** | PC-A erreicht PC-B und das Gateway der Ausgangskonfiguration über die jeweilige Adresse. Das auf PC-A eingestellte Gateway weicht von der Ausgangskonfiguration ab. Im lokalen Segment bleiben ARP-Anfragen für das eingestellte Gateway unbeantwortet. PC-A erreicht SRV1 über die Adresse nicht, PC-B hingegen schon. |
| **C** | PC-A erreicht SRV1 und R1 erreicht die Loopback-Schnittstelle von R2. R2 protokolliert eine eingehende Echoanfrage von PC-A. Für PC-A wählt R2 die zusammengefasste Route über `Null0`. PC-A erhält keine Antwort. |

**Vergleiche die Nachweise.** A spricht für eine Einschränkung am Trunk, obwohl derselbe Trunk Datenverkehr für VLAN 10 überträgt. B deutet auf ein falsch eingestelltes Gateway auf PC-A hin, obwohl PC-A den richtigen Router im lokalen Segment erreicht. C zeigt, dass die Anfrage bei R2 ankam. Die Routenauswahl für den Rückweg führt zum Verwerfen der Antwort. Damit scheidet ein fehlender Hinweg für diesen Durchlauf aus.

**Prüfe jede Reparatur.** Bei A erwartest du VLAN 30 auf beiden Listen und erfolgreiche Tests von PC-A und PC-B zu SRV1. Bei B soll das eingestellte Gateway der Ausgangskonfiguration entsprechen und PC-A soll SRV1 über die Adresse erreichen. Bei C soll R2 die Transitschnittstelle von R1 als nächsten Hop zu PC-A wählen. PC-A soll eine Antwort von der Loopback-Schnittstelle erhalten. Ein erfolgreicher Adresstest bestätigt die Erreichbarkeit. Wenn der Zugriff auf den Dienst über den Namen weiterhin fehlschlägt, prüfe DNS und Dienst getrennt.

**Reiche die Protokollnachweise ein.** Verwende für einen Durchlauf ohne exportierten Paketmitschnitt **`final-packet-evidence.txt`** anstelle von **`final-captures.pcapng`**. Kennzeichne jeden Auszug mit `supplied` für bereitgestellte Daten oder `observed` für eigene Beobachtungen. Halte Erfassungspunkt, Richtung, Ergebnis und Grenzen der Aussagekraft fest. Wenn du nur die bereitgestellten Daten nutzt, zeichne die Topologie und dokumentiere die erwarteten Ergebnisse und Konfigurationen nach der Reparatur. Um die Übung zu bestehen, erkläre alle drei Fehler und beschreibe die vorgesehenen Reparaturprüfungen. Kennzeichne die Wiederherstellung des Dienstes und die Bereinigung der Snapshots als ungeprüft, bis du beides im Simulator beobachtet hast.

## Aktueller Prüfungsumfang

Die offiziellen Prüfungsziele für N10-009 nennen fünf Domänen: Netzwerkkonzepte mit 23 %, Netzwerkimplementierung mit 20 %, Netzwerkbetrieb mit 19 %, Netzwerksicherheit mit 14 % und Fehlerbehebung im Netzwerk mit 24 %. Prüfe das Dokument der ausstellenden Organisation, bevor du eine Prüfung buchst.

- [Prüfungsziele für CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktuelle Prüfungsziele für CompTIA Network+ N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [IPv6-Dokumentationspräfix, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Abdeckung der nummerierten Prüfungsziele für N10-009

Nutzen Sie diese Zuordnung zusammen mit der PDF-Datei in Version 6.0 unter „Aktueller Prüfungsumfang“. Jeder Link führt zu einer Lektion zum nummerierten Thema. Lesen Sie die Unterpunkte im PDF nach und notieren Sie, welche Beispiele der Simulator nicht abbildet.

| Prüfungsziel | Lektionen und Inhalte |
|---|---|
| 1.1 OSI-Referenzmodell | [Einführung in Netzwerkgrundlagen](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Geräte, Anwendungen und Funktionen | [Einführung in Netzwerkgeräte (auf Englisch)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Netzwerkdienste, Konnektivitätsoptionen und Architektur](/network-plus/network-services-connectivity-options-architecture/), [Bandbreitenmanagement und QoS (auf Englisch)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Cloud-Konzepte und Anbindung | [Cloud-Computing und Infrastrukturkonzepte (auf Englisch)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Netzwerkdienste, Konnektivitätsoptionen und Architektur](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Ports, Protokolle, Dienste und Verkehrsarten | [Ports, Protokolle und Netzwerkdienste (auf Englisch)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Übertragungsmedien und Transceiver | [Kabel, Steckverbinder und IP-Adressierung (auf Englisch)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Fehlerbehebung bei Kabelverbindungsproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologien, Architekturen und Netzwerktypen | [Einführung in Netzwerkgrundlagen](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Netzwerkdienste, Konnektivitätsoptionen und Architektur](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 IPv4-Netzwerkadressierung | [Kabel, Steckverbinder und IP-Adressierung (auf Englisch)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Moderne Netzwerkumgebungen | [Cloud-Computing und Infrastrukturkonzepte (auf Englisch)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Netzwerkdienste, Konnektivitätsoptionen und Architektur](/network-plus/network-services-connectivity-options-architecture/), [Härtungstechniken für Netzwerke (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Routing-Techniken | [Routing-Technologien und Konzepte](/network-plus/routing-technologies-concepts/) |
| 2.2 Switching-Techniken und Funktionen | [VLANs, Switchports und Portsicherheit (auf Englisch)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Drahtlose Geräte und Techniken | [Funkstandards und Technologien](/network-plus/network-plus-course-wireless-standards-technologies/), [Funksicherheit und IoT-Zugriff](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Physische Installationen | [Umweltfaktoren und Sensoren (auf Englisch)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Physische Sicherheit und ihre Bedeutung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Organisatorische Prozesse und Verfahren | [Pläne, Verfahren und Richtlinien (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Dokumentation und Richtlinien (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Patch- und Firmware-Management (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Techniken zur Netzwerküberwachung | [Leistungsüberwachung und -management (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Netzwerkprotokolle und Protokollierung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Netzwerk-Softwarewerkzeuge und Befehle](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Grundlagen der Wiederherstellung im Katastrophenfall | [Netzwerkverfügbarkeit und Ausfallsicherheit (auf Englisch)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Sicherung und Wiederherstellung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 IPv4- und IPv6-Netzwerkdienste | [Netzwerkdienste, Konnektivitätsoptionen und Architektur](/network-plus/network-services-connectivity-options-architecture/), [Adressauflösungsprotokoll (ARP) und Nachbarerkennungsprotokoll (NDP)](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Kabel, Steckverbinder und IP-Adressierung (auf Englisch)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Methoden für Netzwerkzugriff und Verwaltung | [Härtungstechniken für Netzwerke (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Funksicherheit und IoT-Zugriff](/network-plus/network-plus-course-wireless-security-iot-access/), [Netzwerk-Softwarewerkzeuge und Befehle](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Grundlagen der Netzwerksicherheit | [Härtungstechniken für Netzwerke (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Physische Sicherheit und ihre Bedeutung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Netzwerkangriffe und Auswirkungen | [Funksicherheit und IoT-Zugriff](/network-plus/network-plus-course-wireless-security-iot-access/), [Härtungstechniken für Netzwerke (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Fehlerbehebung bei allgemeinen Netzwerkproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Sicherheitsfunktionen und Schutzmaßnahmen im Netzwerk | [Härtungstechniken für Netzwerke (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Patch- und Firmware-Management (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Funksicherheit und IoT-Zugriff](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Methodik der Fehlersuche | [Methodik zur Fehlerbehebung im Netzwerk](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Probleme mit Verkabelung und physischen Schnittstellen | [Fehlerbehebung bei Kabelverbindungsproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Netzwerk-Softwarewerkzeuge und Befehle](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Probleme mit Netzwerkdiensten | [Netzwerkdienste, Konnektivitätsoptionen und Architektur](/network-plus/network-services-connectivity-options-architecture/), [Fehlerbehebung bei allgemeinen Netzwerkproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Leistungsprobleme | [Leistungsüberwachung und -management (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Fehlerbehebung bei allgemeinen Netzwerkproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Geeignete Werkzeuge oder Protokolle | [Netzwerk-Softwarewerkzeuge und Befehle](/network-plus/network-plus-course-network-software-tools-commands/), [Methodik zur Fehlerbehebung im Netzwerk](/network-plus/network-troubleshooting-methodology/) |

### Ergänzende Zuordnung der Unterthemen aus Version 6.0

Ziehen Sie bei der Prüfung der genannten Punkte im offiziellen Dokument der Version 6.0 auch diese Lektionen heran.

| Unterpunkt des Prüfungsziels | Zugehörige Lektionen |
|---|---|
| 3.2 Portspiegelung und SNMP-Versionen | [VLANs, Switchports und Portsicherheit (auf Englisch)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Härtungstechniken für Netzwerke (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 Clientlose VPNs, VPNs mit geteiltem oder vollständigem Tunnel, Sprungserver und Verwaltung innerhalb oder außerhalb des Nutznetzes | [Netzwerkdienste, Konnektivitätsoptionen und Architektur](/network-plus/network-services-connectivity-options-architecture/), [Netzwerk-Softwarewerkzeuge und Befehle](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Locksysteme und Speicherort der Daten | [Erkennungs- und Präventionsmethoden (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Dokumentation und Richtlinien (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 VLAN-Wechsel durch Angriffe, Durchsuchen von Abfällen und Blick über die Schulter | [Erkennungs- und Präventionsmethoden (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Physische Sicherheit und ihre Bedeutung (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Roaming im Funknetz | [Funkstandards und Technologien](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Tongenerator und optisches Fehlerortungsgerät | [Fehlerbehebung bei Kabelverbindungsproblemen (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Umfang der Übungsprüfung

Der verlinkte Network+-Fragenkatalog enthält derzeit 68 Fragen. Die Lektionen und Tabellen auf dieser Seite behandeln mehr Themen. Der Katalog allein belegt keine vollständige Abdeckung aller N10-009-Ziele. Nutzen Sie die offiziellen Ziele als Prüfliste. Halten Sie für jedes als bearbeitet markierte Thema ein gelöstes Beispiel oder eine Entscheidung bei der Fehlersuche fest.
