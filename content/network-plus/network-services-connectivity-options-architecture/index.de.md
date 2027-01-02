---
title: "CompTIA Network+ N10-009: DHCP, DNS-Fehlersuche und sichere Zeit"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Prüfe DHCP-Leasefehler, negative DNS-Cacheantworten, DNSSEC über verschlüsseltes DNS und Zeitquellen mit NTS."
genre: ["CompTIA Network+", "N10-009", "Netzwerktechnik", "Zertifizierungskurs"]
tags: ["CompTIA Network+", "N10-009", "Netzwerkdienste", "Netzwerklabor", "Netzwerkfehlerbehebung", "Prüfungsvorbereitung"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Eine Cartoon-Illustration, die verschiedene Netzwerkkomponenten und Cloud-Konnektivitätsoptionen zeigt"
coverCaption: "Erschließen Sie das Potenzial von Netzwerkdiensten und Cloud-Konnektivität"
archive-genres: ["Datenaustausch", "DHCP", "Netzdienste", "NTP", "Vernetzung"]
archive-tags: ["Architektur des Wirbelsäulen- und Blattnetzes", "Architektur", "Arten von Speichernetzwerken", "Cloud-Konnektivität für Zweigstellen", "Cloud-Konnektivitätsoptionen", "Cloud-Konzepte", "DHCP erforschen", "DNS verstehen", "dreistufige Architektur", "dreistufige Netzarchitektur", "Fibre Channel über Ethernet", "iSCSI", "Kolokation", "Konnektivitätsoptionen", "Netzdienste", "Netzwerk des Rechenzentrums", "Netzwerk-Zeitsynchronisation", "NTP", "On-Premises Datacenter", "Software-definiertes Netzwerk", "Storage Area Networks", "Unternehmensnetzarchitektur", "Unternehmensnetzwerk", "Verkehrsströme", "Vorteile von Software-definierten Netzwerken", "Wirbelsäule und Blattarchitektur", "Zweigstelle"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Zurück zum Network+-Kurs](/network-plus-start)

## Einleitung

In der Welt der Netzwerke spielen verschiedene Dienste, Konnektivitätsoptionen und architektonische Rahmenbedingungen eine entscheidende Rolle beim Aufbau einer effizienten und zuverlässigen Kommunikation. Dieser Artikel befasst sich mit drei wesentlichen Netzwerkdiensten, nämlich dem Dynamic Host Configuration Protocol (DHCP), dem Domain Name System (DNS) und dem Network Time Protocol (NTP). Wir gehen auf ihre Funktionen ein, erörtern die grundlegende Netzwerkarchitektur von Unternehmen und Rechenzentren und geben einen Überblick über Cloud-Konzepte und Konnektivitätsoptionen.

## DHCP: Vereinfachung der Netzwerkkonfiguration

{{< youtube id="e6-TaH5bkjo" >}}

Das **Dynamic Host Configuration Protocol (DHCP)** ist ein Netzwerkdienst, der die Zuweisung von IP-Adressen und Netzwerkkonfigurationsparametern an die mit einem Netzwerk verbundenen Geräte automatisiert. Durch die dynamische Zuweisung von IP-Adressen vereinfacht DHCP den Prozess der Netzwerkkonfiguration, insbesondere in großen Umgebungen.

### Umfang und Ausschlussbereiche

Ein DHCP-Bereich definiert einen Bereich von IP-Adressen, die den Geräten zugewiesen werden können. Innerhalb eines Bereichs können Ausschlussbereiche definiert werden, um bestimmte IP-Adressen für die statische Zuweisung zu reservieren oder zu verhindern, dass sie Geräten dynamisch zugewiesen werden.

### Reservierung und dynamische Zuweisung

Eine DHCP-Reservierung bindet eine Adresse an eine Clientkennung. Ein Drucker mit Reservierung fordert weiterhin eine Lease an. Ein Ausschluss hält eine Adresse für ein manuell konfiguriertes Gerät aus dem dynamischen Pool heraus. Prüfen Sie die erhaltene Lease.

Bei der dynamischen Zuweisung hingegen werden verfügbare IP-Adressen aus dem DHCP-Bereich an Geräte vergeben, die eine Netzwerkverbindung anfordern. Die dynamische Zuweisung ist nützlich für Geräte, die keine feste IP-Adresse benötigen.

### Gültigkeitsdauer und Optionen des DHCP-Adressbereichs {#lease-time-und-bereichsoptionen}

Wenn ein Gerät eine IP-Adresse von einem DHCP-Server abruft, geschieht dies für einen bestimmten Zeitraum, der Lease Time genannt wird. Die Lease Time kann an die Anforderungen der Netzwerkumgebung angepasst werden. Außerdem können DHCP-Bereichsoptionen konfiguriert werden, um den Geräten zusätzliche Parameter wie DNS-Serveradressen und Standard-Gateways zur Verfügung zu stellen.

### DHCP-Anfragen über Subnetzgrenzen weiterleiten {#dhcp-relay-und-ip-helperudp-weiterleitung}

Ein DHCP-Relay leitet Nachrichten zwischen Clients und Servern in verschiedenen Subnetzen weiter. In einer einfachen IPv4-Umgebung wählt der Server anhand der Relay-Adresse `giaddr` das Clientsubnetz und den Adresspool. Vergleichen Sie die empfangene Adresse und den ausgewählten Bereich, um Relayfehler von Poolproblemen zu unterscheiden. [RFC 2131, Abschnitt 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS: Namen in IP-Adressen übersetzen

{{< youtube id="mpQZVYPuDGU" >}}

Das **Domain Name System (DNS)** ist ein wichtiger Netzwerkdienst, der von Menschen lesbare Domänennamen in die entsprechenden IP-Adressen übersetzt, so dass Geräte im Internet und anderen Netzwerken lokalisiert werden und miteinander kommunizieren können.

### Datensatztypen und globale Hierarchie

DNS verwendet verschiedene Datensatztypen, um verschiedene Arten von Informationen zu verwalten. Dazu gehören:

- **Adresse (A)**: Ordnet einen Domänennamen einer IPv4-Adresse zu.
- **AAAA**: Ordnet einen Domänennamen einer IPv6-Adresse zu.
- **Kanonischer Name (CNAME)**: Bietet einen Alias oder alternativen Namen für einen bestehenden Domänennamen.
- **Mail-Austausch (MX)**: Gibt den Mailserver an, der für die Annahme von E-Mail-Nachrichten für eine Domäne zuständig ist.
- **Start of Authority (SOA)**: Enthält administrative Informationen über eine DNS-Zone.
- **Pointer (PTR)**: Führt eine umgekehrte DNS-Suche durch und ordnet eine IP-Adresse einem Domänennamen zu.
- **Text (TXT)**: Speichert beliebige Textdaten im Zusammenhang mit einer Domäne.
- **Dienst (SRV)**: Legt den Standort bestimmter Dienste innerhalb einer Domäne fest.
- **Namensserver (NS)**: Gibt die maßgeblichen DNS-Server für eine Domäne an.

Die Root-Server sind für die Root-Zone autoritativ. Sie verweisen Resolver an Nameserver für Top-Level-Domains wie .com und .org. Diese verweisen weiter an die Nameserver der delegierten Domains.

### Internes vs. Externes DNS und Zonenübertragungen

DNS kann in internes und externes DNS eingeteilt werden. Das interne DNS kümmert sich um die Namensauflösung innerhalb des privaten Netzwerks einer Organisation, während das externe DNS die Auflösung für öffentlich zugängliche Domänen verwaltet.

Zonentransfers sind Mechanismen, die zur Replikation von DNS-Zonendaten zwischen autoritativen Namensservern verwendet werden. Diese Übertragungen gewährleisten konsistente und aktuelle Informationen über mehrere DNS-Server hinweg.

### Gültigkeitsdauer zwischengespeicherter DNS-Antworten (TTL) {#dns-zwischenspeicherung-und-time-to-live-ttl}

DNS-Caches speichern Antworten, um wiederholte Abfragen zu vermeiden. Die TTL begrenzt die gewöhnliche Wiederverwendung einer Antwort. Fragen Sie bei Änderungen autoritative Server und rekursive Resolver getrennt ab.

### Rückwärtsauflösung und rekursive DNS-Abfragen {#reverse-dns-und-rekursiver-lookup}

Reverse DNS, auch bekannt als Reverse Lookup, ist der Prozess der Auflösung einer IP-Adresse in den entsprechenden Domainnamen. Rekursives Lookup bezieht sich auf den DNS-Abfrageprozess, bei dem ein DNS-Resolver die DNS-Hierarchie durchläuft, um die IP-Adresse zu ermitteln, die einem bestimmten Domänennamen zugeordnet ist.

## NTP: Synchronisierung der Netzwerkzeit

Das **Network Time Protocol (NTP)** ist ein Netzwerkprotokoll, das eine genaue Zeitsynchronisierung zwischen Geräten und Netzwerken gewährleistet. Eine genaue Zeitmessung ist für zahlreiche Netzwerkfunktionen wie Authentifizierung, Protokollierung und Koordination zwischen Systemen unerlässlich.

### Zeitquellen und Stufen der NTP-Hierarchie {#stratum-und-zeitquellen}

Das NTP-Stratum bezeichnet die Stellung in der Synchronisationshierarchie. Ein Primärserver mit Stratum 1 ist an eine Referenzuhr wie einen GNSS-Empfänger angeschlossen. Über NTP synchronisierte Server melden die nächsthöhere Stufe. Prüfen Sie Uhrabweichung, Laufzeit und Zustand der Quelle zusätzlich zum Stratum. Das Stratum misst die aktuelle Abweichung der Uhr nicht. [NTPv4-Spezifikation](https://www.rfc-editor.org/rfc/rfc5905)

### Zeitsynchronisation mit NTP-Servern {#clients-und-server}

In einer NTP-Infrastruktur fragen die Clients NTP-Server ab, um genaue Zeitinformationen zu erhalten. NTP-Server halten genaue Zeitreferenzen aufrecht und bieten den Clients Synchronisierungsdienste an.

### Eine authentifizierte Zeitquelle prüfen {#verify-authenticated-time-source}

Nutze die bereitgestellten Aufzeichnungen. Die Standortvorgabe verlangt eine mit Network Time Security (NTS) authentifizierte Zeitprobe und eine absolute Zeitabweichung von höchstens 10 ms. Quelle A meldet 2 ms Abweichung. Der NTS-Schlüsselaufbau war erfolgreich. Für die neueste Zeitprobe fehlt der Nachweis der NTS-Authentifizierung. Quelle B meldet 8 ms Abweichung und eine gültige authentifizierte Zeitprobe.

Wähle Quelle B. Beide Abweichungen liegen innerhalb des Grenzwerts, aber nur B erfüllt beide Prüfungen. Der erfolgreiche Schlüsselaustausch bereitet den Client auf NTS vor. Der Client muss die Authentifizierung der verwendeten NTP-Zeitprobe zusätzlich prüfen.

Halte die gewählte Quelle, die gemessene Zeitabweichung und das Authentifizierungsergebnis derselben Probe fest. Fehlt ein Nachweis, bleibt die Zeitquelle unverifiziert. [Spezifikation für Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Nach einer Verbindungsunterbrechung stammt die letzte authentifizierte Probe von B aus der Zeit vor dem Ausfall. Die neueste Probe zeigt 4 ms Abweichung, doch die Authentifizierung ist unbestätigt. Lassen Sie B unverifiziert, bis eine aktuelle, authentifizierte Probe den Grenzwert von 10 ms einhält. Protokollieren Sie Zeitpunkt, Abweichung und Authentifizierungsergebnis derselben Probe.

## Netzwerkarchitektur für Unternehmen und Rechenzentren

{{< youtube id="23H0nA-_4YE" >}}

Um einen effizienten und skalierbaren Netzbetrieb zu gewährleisten, implementieren Unternehmen häufig spezielle Architekturen. Zwei häufig verwendete Netzwerkarchitekturen sind die dreistufige Architektur und die Spine-and-Leaf-Architektur.

### Dreistufige Architektur

Die dreistufige Architektur umfasst die folgenden Schichten:

1. **Kern**: Die Kernschicht bietet Hochgeschwindigkeitsverbindungen zwischen verschiedenen Teilen des Netzes und dient als Backbone für die Datenübertragung.
2. **Verteilungs-/Aggregationsschicht**: Die Verteilungsschicht aggregiert Verbindungen von Switches der Zugriffsschicht und bietet Funktionen zur Durchsetzung von Richtlinien, Filterung und Sicherheit.
3. **Zugang/Edge**: Die Zugriffsschicht verbindet Endbenutzergeräte wie Computer und IP-Telefone mit dem Netzwerk.

Diese Architektur bietet Skalierbarkeit, Fehlertoleranz und logische Segmentierung der Netzwerkdienste.

### Softwaredefinierte Netze (SDN) {#software-defined-networking}

Software-Defined Networking (SDN) ist ein architektonischer Ansatz, bei dem die Steuerungsebene, die für die Entscheidungsfindung im Netzwerk zuständig ist, von der Datenebene, die für die Datenweiterleitung verantwortlich ist, getrennt wird. SDN besteht aus den folgenden Schichten:

1. **Anwendungsschicht**: Diese Schicht umfasst Netzwerkanwendungen und -dienste, die mit dem SDN-Controller interagieren.
2. **Kontrollschicht**: Die Steuerungsschicht besteht aus dem SDN-Controller, der die Netzrichtlinien und die Konfiguration verwaltet.
3. **Infrastrukturschicht**: Die Infrastrukturebene umfasst Netzwerk-Switches und Router, die Datenpakete gemäß den Anweisungen des SDN-Controllers weiterleiten.
4. **Management-Ebene**: Die Verwaltungsebene übernimmt Aufgaben der Netzverwaltung, wie Überwachung, Bereitstellung und Sicherheit.

SDN bietet Flexibilität, zentralisierte Verwaltung und Programmierbarkeit, so dass Unternehmen ihre Netzwerkinfrastruktur an sich ändernde Anforderungen anpassen können.

### Zweistufige Rechenzentrumsnetze {#spine--und-leaf-architektur}

Die Spine-and-Leaf-Architektur ist eine skalierbare Lösung mit hoher Bandbreite für Netzwerke in Rechenzentren. Sie besteht aus den folgenden Komponenten:

- **Softwaredefinierte Steuerung**: Eine Spine-Leaf-Topologie beschreibt die Verbindungen der Switches. Ein optionaler SDN-Controller dient zur zentralen Richtlinienverwaltung.
- **Top-of-Rack-Vermittlung**: Jedes Rack im Rechenzentrum ist mit einem Top-of-Rack-Switch verbunden, der die Konnektivität zu Servern und anderen Geräten herstellt.
- **Backbone**: Die Rückgratschicht besteht aus Hochgeschwindigkeits-Switches, die alle Leaf-Switches miteinander verbinden.
- **Verkehrsströme**: In der Spine- und Leaf-Architektur erfolgt der Datenverkehr sowohl in Nord-Süd-Richtung (zwischen dem Rechenzentrum und externen Netzwerken) als auch in Ost-West-Richtung (zwischen Servern innerhalb des Rechenzentrums).

Diese Architektur bietet verbesserte Leistung, Skalierbarkeit und Fehlertoleranz für Rechenzentrumsumgebungen.

## Cloud-Konzepte und Konnektivitätsoptionen

Cloud Computing hat die Art und Weise revolutioniert, wie Unternehmen Daten und Anwendungen speichern, verarbeiten und darauf zugreifen. Das Verständnis von Cloud-Konzepten und Konnektivitätsoptionen ist entscheidend, um die Vorteile von Cloud-Diensten nutzen zu können.

### Zweigstelle, eigenes Rechenzentrum und Betrieb beim Hoster {#zweigstelle-vs-rechenzentrum-vor-ort-vs-colocation}

{{< youtube id="-V2NJCS6qSE" >}}

Wenn Unternehmen Cloud-Konnektivität in Erwägung ziehen, müssen sie zwischen verschiedenen Bereitstellungsoptionen wählen, z. B:

- **Filialbüro**: Wählen Sie den Transportdienst und die Verschlüsselung getrennt. Eine Filiale kann einen Providerdienst oder ein VPN über eine verfügbare Verbindung nutzen.
- **Vor-Ort-Rechenzentrum**: Eine Direktanbindung stellt einen privaten Pfad bereit. Prüfen Sie die Verschlüsselung separat. AWS Direct Connect verschlüsselt den Verkehr standardmäßig nicht. [AWS Direct Connect und Verschlüsselung](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Kolokation**: Unternehmen, die ihre Infrastruktur in Rechenzentren von Drittanbietern unterbringen, können die Konnektivitätsoptionen des Rechenzentrums nutzen, z. B. direkte Cross-Connects zu Cloud-Anbietern.

Für jede Bereitstellungsoption gibt es spezielle Überlegungen zu Netzwerkdesign, Sicherheit und Leistung.

### Speichernetze (SAN) {#storage-area-networks}

{{< youtube id="prkPpAPm4lA" >}}

Storage Area Networks (SANs) bieten hochleistungsfähige Speicherkonnektivität über dedizierte Netzwerke. SANs unterstützen verschiedene Verbindungstypen, darunter:

- **Fibre Channel over Ethernet (FCoE)**: FCoE ermöglicht den Transport von Fibre-Channel-Speicherverkehr über Ethernet-Netzwerke, wodurch der Bedarf an separaten speicherspezifischen Netzwerken reduziert wird.
- **Fibre Channel**: Fibre Channel ist ein Hochgeschwindigkeits-Speicherprotokoll, das eine schnelle und zuverlässige Datenübertragung zwischen Servern und Speichergeräten ermöglicht.
- **Internet Small Computer Systems Interface (iSCSI)**: iSCSI ermöglicht den Speicherzugriff auf Blockebene über IP-Netze und ist damit eine kostengünstige und flexible Alternative zu Fibre Channel.

SANs sind entscheidend für Anwendungen, die einen schnellen und latenzarmen Zugriff auf Speicherressourcen erfordern.

## Schlussfolgerung

Netzwerkdienste, Konnektivitätsoptionen und architektonische Rahmenbedingungen bilden die Grundlage für moderne Kommunikation und Datenaustausch. DHCP vereinfacht die Netzwerkkonfiguration, DNS übersetzt Domänennamen in IP-Adressen, und NTP sorgt für eine genaue Zeitsynchronisation. Das Verständnis der Netzwerkarchitektur von Unternehmen und Rechenzentren, wie z. B. der dreistufigen Architektur und der Spine- und Leaf-Architektur, hilft bei der Entwicklung skalierbarer und effizienter Netzwerke. Darüber hinaus ermöglicht die Kenntnis von Cloud-Konzepten und Konnektivitätsoptionen Unternehmen, fundierte Entscheidungen über die Nutzung von Cloud-Diensten zu treffen. Durch die Kenntnis dieser grundlegenden Konzepte können Netzwerkadministratoren robuste und zuverlässige Netzwerkinfrastrukturen aufbauen, die den sich wandelnden Anforderungen von Unternehmen gerecht werden.

## Referenzen

- DHCP: [RFC 2131](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4](https://www.rfc-editor.org/rfc/rfc5905)
- [NTS](https://www.rfc-editor.org/rfc/rfc8915)
- Cloud-Konzepte: [Überblick über Cloud Computing](https://aws.amazon.com/what-is-cloud-computing/)
- [N10-009 Prüfungsziel 3.4 zur Konfiguration von Netzwerkdiensten (PDF, Version 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Prüfungsziele zu IPv6-Diensten und Verwaltungswegen

IPv6-Hosts bilden mit zustandsloser Adressautokonfiguration (SLAAC) aus Routerankündigungen Adressen. Je nach Netz liefert DHCPv6 weitere Konfiguration. DNSSEC prüft Herkunft und Integrität von DNS-Daten. DNS über HTTPS und DNS über TLS verschlüsseln den Weg vom Client zum Resolver, garantieren allein aber keine korrekten Antworten. NTP synchronisiert Uhren. Das Präzisionszeitprotokoll PTP ermöglicht in geeigneten Netzen genaueren Gleichlauf. Network Time Security authentifiziert den NTP-Austausch. Wählen Sie Zeitquelle und Schutz nach Genauigkeits- und Vertrauensbedarf.

Ein Standort-VPN verbindet Netze, ein Client-zu-Standort-VPN bindet einzelne Nutzer an. Ein Portal ohne eigene Clientsoftware vermittelt Zugriff über den Browser. Bei geteiltem Tunneling laufen ausgewählte Ziele über das VPN, andere über den lokalen Anschluss. Ein Volltunnel leitet den gerouteten Clientverkehr über das VPN-Gateway. Benennen Sie für jede Variante Routen, DNS-Dienst und Schutzmaßnahmen.

Zur Verwaltung dienen SSH, GUI, API oder Konsole. Ein Sprungserver bündelt den kontrollierten Zugang. Die Inband-Verwaltung nutzt das Produktionsnetz. Die Out-of-Band-Verwaltung nutzt einen separaten Weg, der bei Ausfällen hilft und eigene Zugriffskontrollen sowie Überwachung braucht. Dokumentieren Sie Berechtigte und den Protokollierungsweg für Zugriffe.

## Lokale Namenszuordnungen von DNS-Antworten unterscheiden (Ziel 3.4)

Ein Arbeitsplatz öffnet die alte Website, ein anderer erreicht den neuen Server. Direkte Abfragen desselben DNS-Resolvers liefern beiden die erwartete Antwort. **Vergleichen Sie die von jeder Anwendung verwendete Adresse mit der Resolverantwort.**

Die lokale Hosts-Datei ordnet Namen auf einem Rechner Adressen zu. Je nach Betriebssystem und Anwendung haben lokale Einträge Vorrang vor DNS. Prüfen Sie Datei, Reihenfolge der Namensauflösung und Anwendungscache auf dem betroffenen Rechner. Direkte DNS-Abfragen umgehen einige dieser Schritte.

Nehmen Sie auf Papier für PC-A einen veralteten Hosts-Eintrag für `app.lab.example` und für SRV1 den aktuellen DNS-Eintrag an. Erklären Sie die Folgen einer Änderung des gemeinsamen Eintrags für andere Clients. Prüfen Sie nach genehmigter lokaler Korrektur Adresse und Seiteninhalt.

### Veraltete DNS-Antwort klären (Ziel 3.4)

Betrachten Sie einen geplanten Serverumzug auf Papier. Der **Primärserver** hält die aktualisierte Zone. Ein **Sekundärserver** erhält per Zonentransfer eine Kopie. Beide antworten für die Zone autoritativ. Ein **rekursiver Resolver** folgt für Clients Verweisen oder verwendet gespeicherte Antworten.

| Abgefragtes System | Seriennummer der Zone | Antwort für den Dienst |
|---|---|---|
| Primärserver | 42 | Neue Adresse |
| Sekundärserver | 41 | Alte Adresse |
| Rekursiver Resolver, nicht autoritativ | Nicht angegeben | Alte Adresse, noch 90 Sekunden TTL |

**Erste Prüfung.** Untersuchen Sie die Replikation zum Sekundärserver. Ein geleerter Clientcache ändert die veraltete autoritative Antwort nicht. Stimmen die Seriennummern überein, prüfen Sie beide autoritativen Antworten und fragen Sie nach Ablauf der alten TTL erneut den Resolver ab. Kontrollieren Sie A oder AAAA in der Vorwärtszone und PTR in der Rückwärtszone getrennt. Änderungen einer Zone aktualisieren die andere nicht automatisch.

### Einen negativen DNS-Cacheeintrag untersuchen {#diagnose-cached-negative-dns-answer}

**Vergleiche die autoritative Antwort mit dem Cache des rekursiven Resolvers.** Um 10:00:00 speicherte der Resolver `NXDOMAIN` für `app.lab.example` für 120 Sekunden. Um 10:00:40 hatten beide autoritativen Server den neuen `A`-Eintrag. Um 10:01:00 meldete der Resolver weiterhin `NXDOMAIN`. Der negative Eintrag war noch 60 Sekunden gültig.

**Behalte den neuen Eintrag.** Notiere Resolver, Antwortcode und verbleibende TTL. Wiederhole die `A`-Abfrage um 10:02:05 über denselben Resolver und prüfe die Dienstadresse. Ergibt eine getrennte `AAAA`-Abfrage `NOERROR`, eine leere Antwortsektion und den `SOA`-Eintrag der Zone, existiert der Name ohne einen Eintrag des angefragten Typs.

[Zwischenspeicherung negativer Antworten durch rekursive Resolver](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### IPv6-Standardroute prüfen (Ziel 3.4)

Ein Client erhält per DHCPv6 eine IPv6-Adresse und löst den AAAA-Eintrag eines Servers auf. Lokale Übertragungen gelingen, aber eine Route aus dem Subnetz fehlt. Prüfen Sie die Routerankündigung und die **Gültigkeitsdauer des Routers**. Bei null schließen Hosts den Absender als Standardrouter aus. DHCPv6-Adressvergabe allein liefert kein Standardgateway. Prüfen Sie bei SLAAC auch, ob das angekündigte Präfix autonome Adresskonfiguration zulässt.

### Zugangsweg bei Ausfall wählen (Ziel 3.5)

Ein Routingfehler im Produktionsnetz blockiert den üblichen Sprungserver. SSH statt der grafischen Oberfläche hilft auf derselben defekten Route nicht. Wählen Sie eine separat erreichbare, genehmigte **Out-of-Band-Konsole**. Prüfen Sie vor der Wartung Identitätskontrollen und Sitzungsprotokollierung. Testen Sie nach Wiederherstellung den Inband-Zugriff vom Sprungserver und kontrollieren Sie den Wiederanlauf der automatischen API-Prüfungen.

### Verwaltungsschnittstelle auswählen (Ziel 3.5)

Nutzen Sie **SSH** für verschlüsselte Befehlszeilen, eine **grafische Benutzeroberfläche (GUI)** für interaktive Statusanzeigen oder eine **Programmierschnittstelle (API)** für wiederholbare Inventarabfragen. Eine lokale **Konsole** bietet bei Netzausfall direkten Zugriff. Ein entfernter Konsolenserver braucht weiterhin eine funktionierende Route zum Administrator. Prüfen Sie vor einer Fernwiederherstellung sein Verwaltungsnetz.

### Reservierungen von Ausschlüssen unterscheiden (Ziel 3.4)

Ein Drucker braucht eine vorhersehbare Adresse per DHCP. Eine **Reservierung** bindet die Adresse an seine Clientkennung. Ein manuell konfigurierter Router benötigt keine Zuweisung. Halten Sie seine Adresse außerhalb des dynamischen Bereichs oder definieren Sie einen **Ausschluss**. Prüfen Sie die Druckerzuweisung und vergleichen Sie Gateway und Resolver mit den genehmigten Bereichsoptionen. Prüfen Sie nach einem Adapterwechsel vor einer Bereichsänderung die Clientkennung.

### Zonentransfer schützen und DNS-Sichten prüfen (Ziel 3.4)

Fragen Sie den internen Resolver aus dem internen Netz und den öffentlichen Resolver von außen ab. Der erste soll die private Anwendungsadresse, der zweite die öffentliche Dienstadresse liefern. Notieren Sie Antwort und TTL. Prüfen Sie den konfigurierten Resolver und die DNS-Sicht, bevor Sie eine Zone ändern.

Ein berechtigter Sekundärserver braucht die neue Seriennummer der internen Zone. TSIG authentifiziert DNS-Nachrichten mit einem gemeinsamen Geheimnis und schützt deren Integrität. Geschützte Inhaltsübertragung erfordert Zonentransfer über TLS mit Authentifizierung und Autorisierung der Gegenstelle, sofern unterstützt. Prüfen Sie identische Seriennummern und den Zugriff ausschließlich für berechtigte Sekundärserver. [TSIG-Spezifikation](https://www.rfc-editor.org/rfc/rfc8945) · [TLS-Anforderungen für Zonentransfers](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### DNSSEC bei verschlüsseltem DNS prüfen (Prüfungsziel 3.4) {#check-dnssec-over-encrypted-dns}

Das Labor verlangt eine authentifizierte DNS-over-HTTPS-Verbindung (DoH) und DNSSEC-Validierung. Beide Resolver bestehen die DoH-Verbindungsprüfung. Resolver A liefert die erwartete Antwort für einen Datensatz mit gültiger Signatur. Er weist den vorgegebenen Datensatz mit ungültiger Signatur ab und protokolliert einen DNSSEC-Validierungsfehler. Resolver B liefert beide Antworten.

Geben Sie A für diese Richtlinie frei. Protokollieren Sie das DoH-Ergebnis und beide DNSSEC-Testergebnisse desselben Resolvers. Die funktionierende verschlüsselte Verbindung bestätigt den Transportschutz in dieser Prüfung. Die beiden signierten Datensätze zeigen, ob der Resolver die Validierung durchsetzt.

[Anforderungen an die DNSSEC-Validierung](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Weiterführende Lektionen

Lesen Sie [Cloud-Computing und Infrastrukturkonzepte (auf Englisch)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) oder kehren Sie zum [Network+-Kurs](/network-plus-start/) zurück.

## Aufbauendes Labor, Station 05: Netzwerkdienste

Ergänzen Sie die [gemeinsame Topologie](/network-plus-start/#aufbauendes-n10-009-labor) in einer isolierten Simulatorkopie. Speichern Sie `05-before`.

**Aufbauen und prüfen.** Dokumentieren Sie Soll und Ist für DHCP-DORA und Relay, rekursives DNS, geschützten Zonentransfer, DNS-Sichten, DNSSEC, DoH, DoT, NTP, PTP, NTS, VPN-Verwaltung, Sprungserver und Architektur. Ordnen Sie jede Entscheidung einem Gerät der Topologie zu.

### Fehler und Wiederherstellung

Tragen Sie ein falsches Ziel im DHCP-Relay ein. Belegen Sie das fehlende Angebot, korrigieren Sie das Ziel und erneuern Sie die Client-Lease.

### Fehler bei der DHCP-Adressvergabe eingrenzen (Ziele 3.4 und 5.3) {#locate-failed-dhcp-lease}

PC-A erreicht SRV1 noch mit einer gültigen DHCP-Lease. PC-B startet ohne Lease. Beide Ports gehören zu VLAN 10. Bestimmen Sie anhand der vorgegebenen Aufzeichnungen, an welcher Stelle die Adressvergabe zuerst scheitert.

| Beobachtung | Auswertung |
|---|---|
| Der `DHCPDISCOVER` von PC-B erreicht R1 über VLAN 10. | Der Broadcast des Clients erreicht das Relay. |
| R1 leitet die Anfrage an eine falsche Serveradresse weiter. | Das Relay-Ziel weicht von der vorgesehenen Adresse von SRV1 ab. |
| SRV1 erfasst keine Anfrage von PC-B. Im Pool `USERS` sind sieben Adressen frei. | Der Fehler tritt vor der Adressvergabe durch SRV1 auf. |

Stellen Sie im Labor SRV1 als Relay-Ziel wieder her. Starten Sie auf PC-B einen neuen DHCP-Austausch. Protokollieren Sie die vier Nachrichten (DORA) und vergleichen Sie Adresse, Präfix, Gateway und DNS-Server mit dem Netzplan. Die funktionierende Verbindung von PC-A bestätigt nur den Dienst für diesen Client.

[DHCP-Adressvergabe, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Abgabe und Bestehensgrenze

Reichen Sie **`05-network-services-connectivity-options-architecture.md`** ein. Erfassen Sie Ziel, betroffene Geräte, Risiko, Rücknahme, Ausgangszustand, Fehler, Wiederherstellung und Bereinigung.

**Bestanden.** Die Abgabe deckt alle Themen ab und belegt Diagnose, wiederhergestellten Dienst und Bereinigung.

[Vorherige Station (auf Englisch)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Nächste Station](/network-plus/routing-technologies-concepts/)

### Wiederholbarer Ablauf und Beispieldaten

Aktivieren Sie DHCP auf SRV1 und erstellen Sie den Pool `USERS` mit Gateway `10.10.10.1`, DNS `10.10.30.10`, Startadresse `10.10.10.100` und Maske `255.255.255.0`. Setzen Sie auf R1 G0/1.10 `ip helper-address 10.10.30.10`. Begrenzen Sie den Pool auf 25 Adressen. PC-A bezieht per DHCP eine freie Adresse von `10.10.10.100` bis `10.10.10.124` mit /24. Notieren Sie im Simulationsmodus Discover, Offer, Request und Acknowledgment (DORA). Die vorgegebenen Zeitmessdaten lauten `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms` · `NTS cookie accepted, authenticated NTP exchange` · `PTP grandmaster GM1, offset 180 ns`. Verwenden Sie für DoH, DoT, geschützte Zonentransfers und Sprungserver Entwurfsdaten. Packet Tracer bildet diese Funktionen nicht vollständig ab.

### Prüfungsunterlagen

- [Prüfungsziele für CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktuelle Prüfungsziele für N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
