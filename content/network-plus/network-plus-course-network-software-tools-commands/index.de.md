---
title: "CompTIA Network+ N10-009: Netzwerkwerkzeuge, Gateway-Wiederherstellung und Nachbarn"
date: 2023-07-29
toc: true
draft: false
description: "Prüfe Gateways und vergleiche LLDP-Daten an beiden Enden einer Switch-Verbindung mit dem Verkabelungsplan."
genre: ["CompTIA Network+", "N10-009", "Netzwerktechnik", "Zertifizierungskurs"]
tags: ["CompTIA Network+", "N10-009", "Netzwerkwerkzeuge", "Netzwerklabor", "Netzwerkfehlerbehebung", "Prüfungsvorbereitung"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Eine ansprechende Illustration im Cartoon-Stil zeigt einen Netzwerkprofi, der selbstbewusst verschiedene Tools und Befehle verwendet, um ein Netzwerk zu beheben.
coverCaption: Stärken Sie Ihre Fähigkeiten zur Netzwerk-Fehlerbehebung!
lastmod: 2027-01-02
archive-genres: ["Bandbreitentest", "CompTIA Network+ Zertifizierung", "Kommandozeilen-Dienstprogramme", "Netzwerk-Tools", "Netzwerkkonfiguration", "Paket-Erfassung", "WiFi-Analyse"]
archive-tags: ["arp", "Bandbreiten-Geschwindigkeitstester", "Dokumentation und Schulung", "Gerätekonfiguration", "hostname", "IP-Scanner", "ipconfig", "iperf", "Kommandozeilen-Tools", "NetFlow-Analyzer", "netstat", "Network Plus Zertifizierung", "Netzwerk-Software-Tools", "nslookup", "ping", "Protokoll-Analyzer", "route", "Routing-Tabellen", "show config", "show interface", "show route", "Terminal-Emulator", "TFTP-Server", "traceroute", "WiFi-Analyzer"]
---

{{< section-alias "hier-klicken-um-zur-network-plus-kursseite-zurückzukehren" >}}

[Hier klicken, um zur Network Plus Kursseite zurückzukehren](/network-plus-start)

Im Bereich der Netzwerktechnik kann der Einsatz der richtigen **Netzwerk-Software-Tools** und **Kommandozeilen-Tools** einen erheblichen Unterschied bei der Fehlerbehebung und Verwaltung von Netzwerken ausmachen. Egal, ob Sie sich auf die CompTIA Network+ Zertifizierungsprüfung vorbereiten oder einfach Ihre Netzwerkfähigkeiten verbessern möchten, das Verständnis dieser Tools und Befehle ist unerlässlich. In diesem Artikel werden wir die wichtigsten Netzwerk-Software-Tools und Kommandozeilen-Tools vorstellen, mit denen jeder Netzwerkprofi vertraut sein sollte.

## Einführung

Netzwerkprofis verlassen sich auf eine Vielzahl von Software-Tools und Kommandozeilen-Dienstprogrammen, um Netzwerkprobleme zu diagnostizieren, den Netzwerkverkehr zu analysieren und Netzwerkgeräte zu konfigurieren. Diese Tools helfen dabei, die Netzwerkleistung zu überwachen, Engpässe zu identifizieren und einen reibungslosen Netzwerkbetrieb sicherzustellen. Lassen Sie uns einige der wichtigsten Netzwerk-Software-Tools und Kommandozeilen-Tools betrachten, die in der Branche weit verbreitet sind.

______

## Netzwerk-Software-Tools

| Tool/Befehl | Beschreibung |
|--------------|-------------|
| **WiFi-Analyzer** | Ein WiFi-Analyzer ist ein Tool zur Untersuchung und Optimierung drahtloser Netzwerke. Es liefert detaillierte Informationen über nahegelegene Zugangspunkte, Signalstärke, Kanalstörungen und andere relevante Messwerte. Mit einem WiFi-Analyzer können Netzwerkadministratoren die besten Kanäle für ihre drahtlosen Netzwerke identifizieren, Störquellen erkennen und die WiFi-Leistung optimieren. |
| **Protokoll-Analyzer / Paket-Erfassung** | Ein Protokoll-Analyzer (auch bekannt als Paket-Erfassungstool) wird verwendet, um Netzwerkverkehr auf Paketebene zu erfassen und zu analysieren. Er ermöglicht Netzwerkprofis, einzelne Netzwerkpakete zu inspizieren, Protokolle zu analysieren, Netzwerkprobleme zu beheben und Netzwerksicherheitsbewertungen durchzuführen. Beliebte Protokoll-Analyzer sind Wireshark und tcpdump, die umfangreiche Funktionen zum Erfassen und Analysieren von Netzwerkpaketen bieten. |
| **Bandbreiten-Geschwindigkeitstester** | Ein Bandbreiten-Geschwindigkeitstester misst die Geschwindigkeit und Qualität einer Internetverbindung. Er hilft bei der Bewertung der Netzwerkleistung und der Identifizierung möglicher Bandbreitenbeschränkungen. Tools wie Ookla Speedtest und Fast.com werden häufig verwendet, um Upload- und Download-Geschwindigkeiten, Latenzzeiten und andere Netzwerkleistungsmetriken zu messen. |
| **Portscanner** | Ein Portscanner ist ein Netzwerk-Tool, das verwendet wird, um offene Ports auf einem Zielsystem zu entdecken. Er ermöglicht Netzwerkadministratoren, die Sicherheit ihres Netzwerks zu bewerten, indem offene Ports identifiziert werden, die anfällig für Angriffe sein könnten. Nmap ist ein beliebtes und leistungsstarkes Port-Scanning-Tool, das offene Ports scannen, laufende Dienste auf diesen Ports erkennen und Informationen über potenzielle Schwachstellen liefern kann. |
| **TFTP-Server** | Ein Trivial File Transfer Protocol (TFTP) Server ermöglicht den einfachen Dateitransfer zwischen Netzwerkgeräten. Er wird häufig verwendet, um Konfigurationsdateien, Firmware-Updates und andere netzwerkbezogene Dateien zu übertragen. Tftpd32 und SolarWinds TFTP Server sind weit verbreitete TFTP-Server-Software. |
| **NetFlow-Analyzer** | NetFlow-Analyzer sammeln und analysieren Flussdaten von Netzwerkgeräten, um Einblicke in Netzwerkverkehrsmuster, Bandbreitennutzung und Anwendungsleistung zu geben. Sie unterstützen bei der Netzwerküberwachung, Kapazitätsplanung und Fehlerbehebung. Tools wie SolarWinds NetFlow Traffic Analyzer und PRTG Network Monitor bieten umfassende NetFlow-Analysefunktionen. |
| **Terminal-Emulator** | Ein Terminal-Emulator ermöglicht Netzwerkprofis den Zugriff auf und die Verwaltung von entfernten Geräten über Kommandozeilenschnittstellen (CLI). Er bietet eine textbasierte Schnittstelle zur Konfiguration und Fehlerbehebung von Netzwerkgeräten. Beliebte Terminal-Emulatoren sind PuTTY (für Windows) und Terminal (integriert in macOS und Linux). |
| **IP-Scanner** | Ein IP-Scanner wird verwendet, um aktive Hosts und Geräte in einem Netzwerk zu entdecken. Er scannt einen Bereich von IP-Adressen, um Geräte zu identifizieren, die derzeit online sind. Advanced IP Scanner und Angry IP Scanner sind beliebte IP-Scanning-Tools, die Informationen über die gefundenen Geräte liefern, wie IP-Adresse, MAC-Adresse und offene Ports. |

### Übertragungsweg für die Gerätebereitstellung wählen (Ziel 1.4)

Ein älterer Access Point lädt ein öffentliches Startabbild über TFTP. Im freigegebenen Mitschnitt geht die erste Anfrage an UDP-Port 69. Der Server antwortet von einem für diese Übertragung gewählten Port. TFTP bietet weder Benutzerauthentifizierung noch Verschlüsselung. Beschränken Sie die Ausnahme auf Lesezugriffe aus dem Bereitstellungsnetz. Übertragen Sie Konfigurationen mit Zugangsdaten über einen authentifizierten, verschlüsselten Dienst. Prüfen Sie vor der Freigabe das Abbild und bestätigen Sie die Ablehnung von Zugriffen aus anderen Netzen. [TFTP-Spezifikation, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Kommandozeilen-Tools

| Werkzeug/Befehl | Beschreibung |
|--------------|-------------|
| **Ping** | Der Ping-Befehl ist ein grundlegendes Netzwerk-Fehlerbehebungstool, das verwendet wird, um die Konnektivität zwischen Geräten zu testen. Er sendet eine ICMP Echo-Anfrage an eine Ziel-IP-Adresse und wartet auf eine ICMP Echo-Antwort. Durch die Analyse der Ping-Antwortzeit und Erfolgsrate können Netzwerkadministratoren feststellen, ob ein Gerät erreichbar ist und die Netzwerkverzögerung bewerten. |
| **ipconfig / ifconfig / ip** | Der Befehl ipconfig unter Windows, ifconfig unter Linux und macOS sowie der Befehl ip bei modernen Linux-Distributionen werden verwendet, um Netzwerkinterfaces auf einem Gerät anzuzeigen und zu konfigurieren. Sie liefern Informationen über IP-Adressen, Subnetzmasken, Standard-Gateways und andere Parameter der Netzwerkschnittstellen. |
| **nslookup / dig** | Der Befehl nslookup unter Windows und der Befehl dig unter Linux und macOS werden verwendet, um DNS-Server (Domain Name System) abzufragen und Informationen über Domainnamen, IP-Adressen und andere DNS-Einträge abzurufen. Diese Befehle helfen bei der Fehlerbehebung von DNS-Problemen und der Überprüfung von DNS-Konfigurationen. |
| **traceroute / tracert** | Der Befehl traceroute unter Linux und macOS sowie tracert unter Windows wird verwendet, um die Route zu verfolgen, die Pakete von einem Quellgerät zu einem Zielgerät nehmen. Er zeigt die Zwischenrouter und deren Antwortzeiten an, was Netzwerkadministratoren hilft, Netzwerkverzögerungen und Routing-Probleme zu identifizieren. |
| **arp** | Der Befehl arp zeigt den Address Resolution Protocol (ARP)-Cache an und ändert ihn, der IP-Adressen lokalen MAC-Adressen zuordnet. Er hilft bei der Fehlerbehebung von Netzwerkverbindungsproblemen und der Lösung von MAC-Adresskonflikten. |
| **netstat** | Der Befehl netstat liefert Informationen über Netzwerkverbindungen, offene Ports und Netzwerkstatistiken auf einem Gerät. Er hilft bei der Überwachung der Netzwerkaktivität, Identifizierung offener Ports und Fehlerbehebung bei Netzwerkproblemen. |
| **hostname** | Der Befehl hostname zeigt den Hostnamen eines Geräts an. Er ist nützlich zur Identifikation von Geräten in einem Netzwerk und kann in verschiedenen Netzwerkverwaltungsaufgaben verwendet werden. |
| **route** | Der Befehl route wird verwendet, um die Routing-Tabelle eines Geräts anzuzeigen und zu ändern. Er zeigt die IP-Routing-Tabelle, die Informationen über Netzwerkziele und deren zugehörige Next-Hop-Router enthält. Dieser Befehl ist entscheidend für die Fehlerbehebung bei Routing-Problemen und die Konfiguration statischer Routen. |
| **telnet** | Der Befehl telnet ermöglicht Netzwerkfachleuten, eine Kommandozeilensitzung mit einem entfernten Gerät herzustellen. Er wird häufig für Fernverwaltung, Konfiguration und Fehlerbehebung von Netzwerkgeräten verwendet. |
| **tcpdump** | Der Befehl tcpdump ist ein leistungsstarkes Paket-Erfassungstool, das unter Linux und macOS verfügbar ist. Es erfasst Netzwerkpakete und ermöglicht eine detaillierte Analyse des Netzwerkverkehrs. Tcpdump bietet umfangreiche Filteroptionen, um sich auf bestimmte Protokolle oder Netzwerkbedingungen zu konzentrieren. |
| **nmap** | Nmap ist ein vielseitiges Netzwerkscan-Tool, das für Host-Erkennung, Dienstenumeration und Schwachstellenerkennung verwendet wird. Es kann große Netzwerke scannen und liefert detaillierte Informationen über gefundene Hosts, offene Ports und laufende Dienste. |


______

## Grundlegende Netzwerkplattform-Befehle

Zusätzlich zu den zuvor genannten Kommandozeilen-Tools verwenden Netzwerkadministratoren häufig plattformspezifische Befehle, um Netzwerkgeräte zu verwalten und Fehler zu beheben. Hier sind einige häufig verwendete grundlegende Netzwerkplattform-Befehle:

| Werkzeug/Befehl | Beschreibung |
|--------------|-------------|
| **`show interface`** | Der Befehl `show interface` zeigt detaillierte Informationen über Netzwerkschnittstellen eines Geräts an. Er liefert Statistiken, Konfigurationsparameter und den Betriebsstatus jeder Schnittstelle. Dieser Befehl ist hilfreich zur Diagnose von Schnittstellenproblemen und zur Überwachung der Schnittstellenleistung. |
| **`show config`** | Der Befehl `show config` wird verwendet, um die Konfiguration eines Netzwerkgeräts anzuzeigen. Er zeigt die laufende Konfiguration, einschließlich Schnittstelleneinstellungen, Routing-Protokollen, Access Control Lists (ACLs) und anderen gerätespezifischen Konfigurationen. Netzwerkadministratoren nutzen diesen Befehl häufig, um Gerätekonfigurationen zu überprüfen und konfigurationsbezogene Probleme zu beheben. |
| **`show route`** | Der Befehl `show route` zeigt die Routing-Tabelle eines Netzwerkgeräts an. Er zeigt die vom Gerät erlernten Routen und die zugehörigen Next-Hop-Router. Netzwerkadministratoren verlassen sich auf diesen Befehl, um Routing-Informationen zu überprüfen, Routing-Probleme zu beheben und eine korrekte Paketweiterleitung sicherzustellen. |

**Konfiguration (5.5).** Der Tabelleneintrag `show config` hängt von der Plattform ab. Cisco IOS zeigt mit `show running-config` die aktive und mit `show startup-config` die gespeicherte Startkonfiguration. Abweichungen erklären, warum eine Änderung nach dem Neustart verloren gehen kann.

**Switch (5.5).** Die Prüfung nennt `show mac-address-table`. Viele Cisco-Switches verwenden `show mac address-table`. Vergleichen Sie die gelernte MAC-Adresse, das VLAN und den Port mit der VLAN-Zuordnung des Zugangsports in `show vlan`. Soll der Rechner in VLAN 30 liegen, während beide Ansichten den Port VLAN 20 zuordnen, prüfen Sie zuerst die Portzuordnung und erst danach die IP-Einstellungen des Rechners.

______

## Überlegungen bei der Verwendung von Netzwerksoftware-Tools und Befehlen

Obwohl Netzwerksoftware-Tools und Kommandozeilen-Dienstprogramme wertvolle Ressourcen für Netzwerkfachleute sind, ist es wichtig, einige Überlegungen zu beachten:

### Überprüfung der Gerätekonfiguration

Bevor Sie Netzwerksoftware-Tools und Befehle verwenden, stellen Sie sicher, dass Sie die notwendigen Berechtigungen und Zugriffsrechte für die Geräte haben, die Sie verwalten. Es ist entscheidend, die Gerätekonfigurationen zu überprüfen und die möglichen Auswirkungen von Änderungen oder ausgeführten Befehlen zu verstehen.

### Routing-Tabellen

Beim Analysieren von Netzwerkverkehr oder der Fehlerbehebung bei Routing-Problemen ist das Verständnis der Routing-Tabelle Ihrer Netzwerkgeräte unerlässlich. Die Routing-Tabelle bestimmt, wie Pakete in einem Netzwerk weitergeleitet werden, und genaue sowie aktuelle Routing-Informationen sind entscheidend für ein effektives Netzwerkmanagement.

### Dokumentation und Schulung

Netzwerksoftware-Tools und Kommandozeilen-Dienstprogramme verfügen oft über umfangreiche Dokumentationen und Schulungsressourcen. Nutzen Sie diese Ressourcen, um sich mit den Funktionen und Möglichkeiten der von Ihnen verwendeten Tools vertraut zu machen. Kandidaten für die CompTIA Network+ Prüfung können auf die offiziellen CompTIA Network+ Prüfungsziele und Lernmaterialien für eine vertiefte Behandlung von Netzwerk-Tools und Befehlen zurückgreifen.

## Wiederholbarer Ablauf zur Dienstdiagnose

1. Prüfen Sie Schnittstelle und zugewiesene Adresse. (`ipconfig /all`, `ip addr`)
2. Testen Sie das lokale Gateway. (`ping <gateway-address>`)
3. Testen Sie ein freigegebenes IP-Ziel ohne Namensauflösung. (`ping <approved-test-address>`)
4. Fragen Sie einen bekannten Resolver nach dem Namen und vergleichen Sie die Sollantwort. (`nslookup example.com`, `dig example.com`)
5. Prüfen Sie die Routingtabelle und verfolgen Sie den Pfad. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Ordnen Sie lokale Ports den lauschenden Prozessen zu. (`netstat -ano`, `ss -tulpn`)
7. Legen Sie Frage und Umfang vor dem Paketmitschnitt fest. (Wireshark, `tcpdump`)

## Werkzeug nach Fragestellung wählen

| Frage | Erstes Werkzeug | Nächste Prüfung |
|---|---|---|
| **Stimmen die lokalen Einstellungen des Hosts?** | `ipconfig`, `ip`, `ifconfig` | Vergleiche Adresse, Präfix, Gateway und DNS mit dem Netzplan. |
| **Gibt es eine Route zum Ziel?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Prüfe das passende Präfix und den nächsten Hop. Eine Pfadverfolgung zeigt, welche Hops antworten. |
| **Antwortet DNS?** | `nslookup`, `dig` | Frage einen bekannten Resolver ab und vergleiche die Antwort mit der des autoritativen Servers. |
| **Welcher Dienst lauscht lokal?** | `netstat`, `ss` | Ordne den Port einem Prozess zu und bestätige, wer für den Dienst zuständig ist. |
| **Welche Pakete liefen über die Schnittstelle?** | Wireshark, `tcpdump` | Speichere einen kurzen Mitschnitt im Format pcapng und dokumentiere den Filter. |
| **Welche Hosts bieten den Dienst an?** | Nmap | Beschränke die Prüfung auf freigegebene Systeme. |

Hop drei antwortet nicht, Hop vier und das Ziel antworten. Im Beispiel wurden Pakete weitergeleitet. Router können ICMP-Antworten begrenzen. Prüfen Sie den Dienst selbst, bevor Sie einen Ausfall melden. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Offizielles Nmap-Handbuch](https://nmap.org/book/man.html). Dokumentieren Sie Beobachtungszeit, Schnittstelle, Quelladresse, Ziel, Befehl und Ergebnis.

______

## Fazit

Netzwerksoftware-Tools und Kommandozeilen-Dienstprogramme spielen eine entscheidende Rolle bei der Fehlerbehebung, Analyse und Konfiguration von Netzwerken. Durch das Erkunden und Verstehen dieser Tools können Netzwerkfachleute Netzwerke effizient verwalten und warten, um optimale Leistung und Zuverlässigkeit sicherzustellen. Egal, ob Sie sich auf die CompTIA Network+ Zertifizierungsprüfung vorbereiten oder Ihre Netzwerkfähigkeiten verbessern möchten, das Beherrschen dieser Tools wird Sie auf Ihrem Netzwerkweg stärken.

## Quellen

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [SolarWinds TFTP Server](https://www.solarwinds.com/free-tools/free-tftp-server)
- [CompTIA Network+ Prüfungsziele](https://www.comptia.org/certifications/network)
- [Windows-Befehlsreferenz: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Windows-Befehlsreferenz: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Offizielles Nmap-Handbuch](https://nmap.org/book/man.html)
- [Aktuelle Prüfungsziele für CompTIA Network+ N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Protokolle zur Nachbarerkennung vergleichen (Prüfungsziel 5.5)

LLDP ist das herstellerunabhängige IEEE-Protokoll zur Geräteerkennung auf der Sicherungsschicht. CDP ist das proprietäre Erkennungsprotokoll von Cisco. Beide melden im aktiven Zustand benachbarten Geräten Kennung, Port und Fähigkeiten. Wählen Sie ein beidseitig unterstütztes Protokoll, prüfen Sie die Zuordnung der lokalen und entfernten Ports und beachten Sie vor der Aktivierung in nicht vertrauenswürdigen Segmenten die Richtlinien.

### Die Verbindung zwischen Switches an beiden Enden prüfen {#verify-uplink-neighbor}

Der freigegebene Verkabelungsplan sieht eine Verbindung zwischen Switch A und Switch B vor. Ein aktueller LLDP-Datensatz am Uplink nennt Switch C. Switch C meldet seinerseits Switch A am zugehörigen Port. Vergleiche beide lokalen Schnittstellen und die gemeldeten Gegenstellen-Ports mit dem Verkabelungsplan. Ein alter Nachbareintrag oder ein einzelnes Portetikett liefert weniger belastbare Angaben.

Halte die Abweichung von der geplanten Topologie fest. Bitte die zuständige Person, das freigegebene Kabel vor einer Änderung zu verfolgen. Prüfe nach der Korrektur an beiden Switches, ob sie den vorgesehenen Nachbarn und Port melden. [Cisco-Referenz zur LLDP-Überwachung](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Stromversorgung und Adressauflösung auswerten (Prüfungsziel 5.5)

**Stromversorgung.** Auf kompatiblen PoE-Switches liefert die Befehlsgruppe `show power` Leistungsdaten. Auf Cisco Catalyst zeigt `show power inline` Leistungsbudget, Verbrauch und Portstatus. Von 120 W sind 110 W vergeben. Ein neuer Zugangspunkt benötigt 15 W, also 5 W mehr als die übrigen 10 W. Prüfen Sie Portgrenze und Ablehnungsgrund, bevor Sie das Kabel verdächtigen.

**Nachbarn.** Vergleichen Sie auf einem geeigneten Router mit `show arp` jede IPv4-Adresse mit Hardwareadresse und lokaler Schnittstelle. Erreicht PC-A über R1 den Server SRV1, sollte PC-A die MAC-Adresse des lokalen Gateways kennen. R1 ermittelt die Serveradresse im direkt angeschlossenen Server-VLAN. Ein fehlender Eintrag vor dem ersten Datenverkehr sagt wenig aus. Wiederholen Sie die Prüfung nach einem genehmigten Verbindungsversuch.

Fehlt dem Simulator PoE, üben Sie mit diesen Werten. Kennzeichnen Sie die Rechnung getrennt von beobachteten Geräteausgaben.

### Nachweise für einen einseitigen Ausfall wählen (Prüfungsziel 5.5)

Die Überwachungsgrafik zeigt Anfragen ohne Antworten. Der Dienstverantwortliche meldet erfolgreiche Transaktionen. Prüfen Sie den Messpunkt, bevor Sie auf Paketverlust schließen.

| Frage | Geeigneter Nachweis |
|---|---|
| Erfasste die Überwachung beide Richtungen? | Vergleichen Sie Quellports und Richtungen der Portspiegelung mit dem dokumentierten Pfad. Ein überlastetes Spiegelziel verliert Kopien trotz erfolgreicher Weiterleitung im Produktivnetz. |
| Gibt es eine eigene Kopie des Datenverkehrs? | Ein Netzwerkabgriff (TAP) kopiert den Verkehr zur Analyse. Manche Geräte trennen die Richtungen auf zwei Ausgänge. Prüfen Sie beide Eingänge im genehmigten Messprotokoll. |
| Endet das Kabel an der richtigen Dose? | Tongenerator und Sonde identifizieren die Leitung. Ein Kabeltester prüft die Aderbelegung. Beide erkennen keine Funkstörungen. |
| Ist der Funkkanal belegt? | Ein WLAN-Analysator zeigt benachbarte Netze, Kanäle und Signalpegel. Vergleichen Sie diese mit den Zählern zur Funkzeitbelegung am Zugangspunkt. Ein Geschwindigkeitstest misst den Durchsatz auf dem gewählten Pfad. |

**Entscheidung.** Im Beispiel erfasste die Überwachung nur die Anfragerichtung. Dokumentieren Sie die Messlücke und vergleichen Sie eine genehmigte bidirektionale Stichprobe mit derselben Transaktion im Anwendungsprotokoll. Speichern Sie nur genehmigte Daten.

## Nächste Schritte {#next-steps}

Lesen Sie als Nächstes [Allgemeine Netzwerkprobleme beheben (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) und kehren Sie zum [Network+-Kurs](/network-plus-start/) zurück.

## Aufbauendes Labor, Station 26: Netzwerkwerkzeuge

Öffnen Sie die [gemeinsame Topologie](/network-plus-start/#aufbauendes-n10-009-labor) in einer isolierten Simulatorkopie. Speichern Sie `26-before`.

**Ziel und Aufgaben.** Legen Sie einen Nachweisordner mit UTC-Zeitangaben an. Erfassen Sie Adressen, Nachbarcache, Routen, DNS, Sockets und Pfadtests. Ergänzen Sie einen genehmigten Datenfluss und den vorgegebenen Befund zu SRV1. Notieren Sie Plattform, Befehl, Soll, Ist und Interpretation.

### Erwartete Nachweise {#expected-evidence}

Speichern Sie Befehlsausgaben, Paketdaten, Zähler oder Diagramme als Nachweis für jedes Prüfergebnis. Vergleichen Sie die Beobachtungen mit der Topologie und dem Adressplan. Erklären Sie jede Abweichung, bevor Sie den Laborzustand ändern.

### Fehler und Wiederherstellung

Tragen Sie auf PC-A ein falsches Standardgateway ein. Prüfen Sie den lokalen Link, die Route, DNS und den Dienst getrennt. Korrigieren Sie das Gateway, testen Sie den Dienst erneut und beenden Sie den Mitschnitt.

### Abgabe und Bestehensgrenze

Reichen Sie **`26-tool-transcript.txt`** mit Ziel, Knoten, Risiko, Rücknahme, Ausgangszustand, Fehler, Wiederherstellung und Bereinigung ein.

**Bestanden:** Belegen Sie die Diagnose mit zulässigen Prüfungen und gespeicherten Ergebnissen. Nennen Sie die ausgeführten Befehle und die Nachweise für die Diagnose. Wiederholen Sie nach der Wiederherstellung den Diensttest und protokollieren Sie das Ergebnis.

[Vorherige Station (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Nächste Station](/network-plus/network-troubleshooting-methodology/)

### Wiederholbarer Ablauf

Führen Sie in der Packet-Tracer-Eingabeaufforderung `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` und `nslookup app.lab.example` aus. Verwenden Sie für Router und Switch die `show`-Befehle der gemeinsamen Topologie. Nutzen Sie den **Simulationsmodus** für den Paketnachweis. Der Befund `10.10.30.10 tcp/80 open http` beschreibt den beobachteten Dienst. Für eine Schwachstellenfeststellung wären zusätzliche geprüfte Nachweise nötig.

### Prüfungsunterlagen

- [Prüfungsziele für CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktuelle Prüfungsziele für N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
