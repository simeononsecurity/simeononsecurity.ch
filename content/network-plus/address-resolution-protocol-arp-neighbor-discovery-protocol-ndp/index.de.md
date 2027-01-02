---
title: "CompTIA Network+ N10-009: ARP, NDP und IPv6-Adresskonflikte"
date: 2023-07-10
toc: true
draft: false
description: "Vergleiche ARP-Zuordnungen aus DHCP und manueller Vergabe. Prüfe die IPv6-Wiederherstellung mit Mitschnitt und Schnittstellenstatus."
genre:
- Technologie
- Netzwerke
- Protokolle
- Network+ Zertifizierung
- Fehlerbehebung
- Netzwerksicherheit
- IPv4
- IPv6
- Netzwerkkommunikation
- Adressauflösung
tags:
- ARP
- Address Resolution Protocol
- Neighbor Discovery Protocol
- NDP
- IP-Adresse
- MAC-Adresse
- Netzwerkkommunikation
- Fehlerbehebung
- Netzwerkoptimierung
- Netzwerksicherheit
- IPv4
- IPv6
- Netzwerkprotokolle
- Adressauflösung
- Netzwerkadministratoren
- CompTIA Network+ Zertifizierung
- Netzwerkgeräte
- ARP-Cache
- ARP-Spoofing
- NDP-Nachrichten
- Router Advertisement
- Neighbor Solicitation
- Neighbor Advertisement
- Router Solicitation
- Netzwerkverkehrsanalyse
- Firmware-Updates
- Netzwerkleistung
- Netzwerkverbindung
- Auflösung von IP-Adressen in MAC-Adressen
- Erklärung des Neighbor Discovery Protocol
- Fehlerbehebung bei ARP- und NDP-Problemen
- Netzwerkkommunikationsprotokolle
- Optimierung der Netzwerkleistung
- Verbesserung der Netzwerksicherheit
- IPv6-Netzwerkkonfiguration
- Leeren des ARP-Caches
- Erkennung von ARP-Spoofing
- Analyse des Netzwerkverkehrs
cover: /img/cover/A_symbolic_illustration_depicting_the_seamless.webp
coverAlt: Eine symbolische Darstellung, die die nahtlose Verbindung zwischen den Protokollen ARP und NDP zeigt.
coverCaption: 'Entfesseln Sie die Kraft von ARP und NDP: Aufbau zuverlässiger Netzwerkkommunikation.'
lastmod: 2027-01-01
---

{{< section-alias "hier-klicken-um-zur-network-plus-kursseite-zurückzukehren" >}}

[Hier klicken, um zur Network Plus Kursseite zurückzukehren](/network-plus-start)

## Einführung

In Computernetzwerken spielen das Address Resolution Protocol (ARP) und das Neighbor Discovery Protocol (NDP) eine entscheidende Rolle bei der Auflösung von IP-Adressen in MAC-Adressen und der Verwaltung der Netzwerkkommunikation. Das Verständnis dieser Protokolle ist für Netzwerkadministratoren und Personen, die die CompTIA Network+ Zertifizierungsprüfung anstreben, unerlässlich. Dieser Artikel bietet einen umfassenden Überblick über ARP und NDP, ihre Funktionen und gängige Fehlerbehebungstechniken.

### Funktionsweise der Adressauflösung mit ARP {#wie-arp-funktioniert-verständnis-des-address-resolution-protocol}

Das **Address Resolution Protocol (ARP)** spielt eine wichtige Rolle in der lokalen Netzwerkkommunikation, indem es Geräten ermöglicht, die MAC-Adresse zu einer bestimmten IP-Adresse zu ermitteln. Lassen Sie uns erkunden, wie ARP funktioniert und welche Bedeutung es für die Netzwerkverbindung hat.

#### Adressauflösungsprozess

Wenn ein Gerät Daten an ein anderes Gerät im lokalen Netzwerk senden muss, überprüft es zunächst seinen **ARP-Cache**, um die MAC-Adresse zu der Ziel-IP-Adresse zu finden. Ist die MAC-Adresse nicht im Cache vorhanden, initiiert das Gerät eine **ARP-Anfrage**.

Das ARP-Anfragepaket enthält die IP-Adresse des beabsichtigten Ziels. Dieses Paket wird an alle Geräte im Netzwerk gesendet und fragt nach der MAC-Adresse, die mit der angegebenen IP-Adresse verknüpft ist.

Wenn das Gerät mit der angeforderten IP-Adresse die ARP-Anfrage erhält, antwortet es mit einem **ARP-Antwortpaket**. Dieses Antwortpaket enthält die MAC-Adresse des antwortenden Geräts. Das ursprüngliche Gerät aktualisiert daraufhin seinen ARP-Cache mit der neu erhaltenen MAC-Adresse.

#### Einträge im ARP-Zwischenspeicher {#arp-cache}

Der ARP-Cache, auch ARP-Tabelle genannt, ist eine lokale Datenbank, die auf einem Gerät gespeichert ist. Sie führt Aufzeichnungen über IP-zu-MAC-Adresszuordnungen, die durch ARP-Anfragen und -Antworten entdeckt wurden. Der ARP-Cache hilft, die Netzwerkleistung zu optimieren, indem er die Notwendigkeit häufiger ARP-Anfragen reduziert.

Allerdings haben Einträge im ARP-Cache eine begrenzte Lebensdauer und können ungültig werden, wenn das entsprechende Gerät seine MAC-Adresse ändert oder nicht mehr erreichbar ist. Regelmäßige ARP-Anfragen und Aktualisierungen sorgen dafür, dass der Cache aktuell bleibt.

#### Gefälschte ARP-Zuordnungen {#arp-spoofing}

**ARP-Spoofing** ist eine bösartige Technik, die von Angreifern verwendet wird, um ARP-Tabellen zu manipulieren und den Netzwerkverkehr abzufangen. Beim ARP-Spoofing senden Angreifer gefälschte ARP-Antworten mit ihrer eigenen MAC-Adresse und täuschen so Geräte, ihre MAC-Adresse mit einer bestimmten IP-Adresse zu verknüpfen.

Durch die Umleitung des Netzwerkverkehrs auf ihre eigenen Geräte können Angreifer die Kommunikation belauschen oder verändern. Dies kann zu verschiedenen Sicherheitsbedrohungen führen, einschließlich Datendiebstahl und unbefugtem Zugriff.

Nutze **Dynamic ARP Inspection (DAI)** zur Prüfung von IPv4-MAC-Zuordnungen an überwachten Switchports. Eine **MAC-Zulassungsliste** lässt bestimmte Adressen zu. Die Zuordnungsprüfung berücksichtigt zusätzlich die angegebene IPv4-Adresse.

Für detailliertere Informationen und Beispiele können Sie die [Address Resolution Protocol (ARP) Dokumentation](https://www.rfc-editor.org/rfc/rfc826) der Internet Engineering Task Force (IETF) konsultieren.

Das Verständnis der Funktionsweise von ARP ist für Netzwerkadministratoren und Ingenieure unerlässlich, um Netzwerkverbindungsprobleme zu beheben und geeignete Sicherheitsmaßnahmen umzusetzen.

## Erklärung von NDP in IPv6-Netzwerken

In IPv6-Netzwerken wird das Neighbor Discovery Protocol (NDP) verwendet, um Funktionen ähnlich wie ARP in IPv4-Netzwerken auszuführen. NDP bietet Adressauflösung, Routererkennung, Erkennung unerreichbarer Nachbarn und Duplikaterkennung von Adressen in IPv6-Netzwerken.

### Wie NDP funktioniert: Verständnis der Funktionen von NDP

Das Neighbor Discovery Protocol (NDP) ist ein wesentlicher Bestandteil von IPv6-Netzwerken und erfüllt Funktionen, die dem Address Resolution Protocol (ARP) in IPv4-Netzwerken ähneln. In diesem Artikel werden wir die Funktionsweise von NDP und seine Hauptfunktionen erläutern und klare Erklärungen sowie Beispiele bieten.

#### Adressauflösung

Die erste Funktion von NDP ist die Adressauflösung, bei der IPv6-Adressen in die entsprechenden Link-Layer-Adressen (z. B. MAC-Adressen) im lokalen Netzwerk aufgelöst werden. Dieser Prozess ist entscheidend, damit Geräte innerhalb des Netzwerks miteinander kommunizieren können. Ähnlich wie ARP in IPv4 ermöglicht NDP Geräten, die MAC-Adresse zu einer bestimmten IPv6-Adresse zu finden.

#### Routererkennung

NDP erleichtert die Erkennung von Routern im Netzwerk, sodass Geräte die IPv6-Adressen und Routing-Fähigkeiten der Router erhalten können. Durch die Entdeckung der Router können Geräte IPv6-Verkehr effektiv weiterleiten und eine ordnungsgemäße Verbindung sicherstellen. Router spielen eine entscheidende Rolle beim Weiterleiten von Paketen zwischen Netzwerken, und NDP unterstützt bei der Identifizierung und Kommunikation mit ihnen.

#### Erkennung nicht erreichbarer Nachbarn (NUD) {#neighbor-unreachability-detection-nud}

Die Erkennung nicht erreichbarer Nachbarn (NUD) prüft beim Senden, ob der nächste IPv6-Hop erreichbar bleibt. Fortschritt eines höheren Protokolls oder eine angeforderte Neighbor Advertisement bestätigt die Erreichbarkeit. Ohne Bestätigung sendet der Absender gezielte Neighbor Solicitations per Unicast. Schlagen die Wiederholungen fehl, soll der Eintrag aus dem Nachbarcache entfernt werden. Ein weiteres Paket kann die Wahl des nächsten Hops erneut auslösen, auch über einen anderen zulässigen Standardrouter. [RFC 4861, Abschnitt 7.3.3](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Nachbar vor Route prüfen.** PC-A hat eine gültige IPv6-Standardroute. Der Eintrag für das Gateway steht auf `STALE`. Die frühere Bestätigung ist damit abgelaufen. Senden Sie ein Testpaket und prüfen Sie Protokollfortschritt oder Nachbaranfragen und Antworten. Antwortet das Gateway nicht auf die Prüfungen, kontrollieren Sie den Link und die zugelassenen Standardrouter, bevor Sie Routen ändern.

#### Duplikaterkennung von Adressen (DAD)

Um Adresskonflikte zu vermeiden, verwendet NDP die Duplikaterkennung von Adressen (DAD). Bevor eine IPv6-Adresse einem Gerät zugewiesen wird, überprüft DAD, ob die Adresse bereits im Netzwerk verwendet wird. Das Gerät sendet eine Neighbor Solicitation-Nachricht, um nach doppelten Adressen zu suchen. Wird ein Konflikt festgestellt, muss das Gerät eine andere IPv6-Adresse auswählen, um Einzigartigkeit zu gewährleisten und Netzwerkstörungen zu vermeiden.

Diese Funktionen tragen gemeinsam zum reibungslosen Betrieb von IPv6-Netzwerken bei, indem sie eine effiziente Kommunikation und ordnungsgemäße Weiterleitung sicherstellen. Das Verständnis der Funktionsweise von NDP und seiner Bedeutung in Netzwerkprotokollen ist für Netzwerkadministratoren und Ingenieure entscheidend.

Für detailliertere Informationen und Beispiele können Sie die [Spezifikation zur IPv6-Nachbarerkennung](https://www.rfc-editor.org/rfc/rfc4861) der Internet Engineering Task Force (IETF) konsultieren.

### NDP-Nachrichten und SLAAC {#wie-arp-funktioniert-verständnis-von-ndp-nachrichten-und-slaac}

Um zu verstehen, wie das Address Resolution Protocol (ARP) in IPv4-Netzwerken funktioniert, ist es wichtig, die Funktionen des Neighbor Discovery Protocol (NDP) in IPv6-Netzwerken zu untersuchen. NDP verwendet verschiedene Nachrichtentypen, um seine Funktionen auszuführen und eine effiziente Netzwerkkommunikation zu ermöglichen. Lassen Sie uns die Details der NDP-Nachrichten und ihre Bedeutung näher betrachten.

#### NDP-Nachrichten

NDP nutzt verschiedene Nachrichtentypen, um seine Funktionen zu erfüllen:

- **Neighbor Solicitation (NS):** Wenn ein Gerät die Link-Layer-Adresse eines Nachbarn ermitteln muss, sendet es eine NS-Nachricht als Anfrage. Diese Nachricht fordert den Nachbarn auf, seine Link-Layer-Adresse bereitzustellen.

- **Neighbor Advertisement (NA):** Als Antwort auf eine NS-Nachricht sendet ein Gerät eine NA-Nachricht, die seine Link-Layer-Adresse enthält. Die NA-Nachricht unterstützt den Adressauflösungsprozess und ermöglicht die Kommunikation zwischen Geräten.

- **Router Solicitation (RS):** Um Router im Netzwerk zu entdecken, sendet ein Gerät eine RS-Nachricht. Diese Nachricht hilft, die Anwesenheit von Routern zu identifizieren und die weitere Kommunikation mit ihnen zu ermöglichen.

- **Router Advertisement (RA):** Router senden periodisch RA-Nachrichten, um ihre Anwesenheit anzukündigen und Netzwerk-Konfigurationsinformationen bereitzustellen. Diese Nachrichten sind entscheidend, damit Geräte notwendige Details über das Netzwerk erhalten, wie Netzwerkpräfixe und andere Konfigurationsparameter.

#### NDP und zustandslose Adressautokonfiguration (SLAAC) {#ndp-und-stateless-address-autoconfiguration-slaac}

NDP spielt eine wichtige Rolle im Stateless Address Autoconfiguration (SLAAC)-Prozess in IPv6-Netzwerken. SLAAC ermöglicht es Geräten, ihre eigenen IPv6-Adressen basierend auf Netzwerkpräfixinformationen zu generieren, die aus Router Advertisement-Nachrichten erhalten werden. Durch die Nutzung der Router Advertisement-Nachrichten von NDP können Geräte ihre Netzwerkschnittstellen automatisch mit passenden IPv6-Adressen konfigurieren.

Für ausführlichere Informationen zum Neighbor Discovery Protocol und seiner Rolle in IPv6-Netzwerken können Sie die [Spezifikation zur IPv6-Nachbarerkennung](https://www.rfc-editor.org/rfc/rfc4861) der Internet Engineering Task Force (IETF) einsehen.

Das Verständnis der Mechanismen von NDP und seiner Beziehung zu ARP in IPv4-Netzwerken ist für Netzwerkadministratoren und Ingenieure unerlässlich, um eine effiziente und sichere Netzwerkkommunikation zu gewährleisten.

## Fehlerbehebung bei ARP- und NDP-Problemen

Beim Arbeiten mit **ARP** und **NDP** können Netzwerkadministratoren auf verschiedene Probleme stoßen, die die Netzwerkverbindung beeinträchtigen können. Hier sind einige gängige Techniken zur Fehlerbehebung:

1. **Leeren des ARP-Caches:** Wenn falsche oder veraltete Einträge im ARP-Cache vorhanden sind, kann das Leeren des Caches Verbindungsprobleme beheben. Dies kann mit dem `arp`-Befehl unter [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) oder dem `arp -d`-Befehl unter [Linux](https://man7.org/linux/man-pages/man8/arp.8.html) durchgeführt werden.

2. **Überprüfung der ARP-Tabelleneinträge:** Administratoren sollten sicherstellen, dass die MAC-Adressen in der ARP-Tabelle den korrekten IP-Adressen entsprechen. Falsche Einträge können manuell mit dem `arp`-Befehl korrigiert werden.

3. **Erkennung von ARP-Spoofing:** Zur Erkennung von ARP-Spoofing können Netzwerkadministratoren Tools wie **Arpwatch** oder **Wireshark** verwenden, um den ARP-Verkehr zu überwachen und Inkonsistenzen oder unerwartete Änderungen in den MAC-Adresszuordnungen zu identifizieren.

4. **Behebung von NDP-Konfigurationsproblemen:** In IPv6-Netzwerken sollten Administratoren, wenn Geräte keine korrekten Netzwerk-Konfigurationsinformationen aus Router Advertisement-Nachrichten erhalten, die NDP-Einstellungen des Routers überprüfen und sicherstellen, dass das Router-Advertisement-Intervall und die Konfigurationsparameter korrekt sind.

5. **Analyse des Netzwerkverkehrs:** Bei der Fehlerbehebung von ARP- und NDP-Problemen kann die Analyse des Netzwerkverkehrs mit Paket-Erfassungstools wie **Wireshark** wertvolle Einblicke in die Kommunikation zwischen Geräten bieten. Dies hilft, Anomalien oder Fehler in ARP- oder NDP-Nachrichten zu erkennen.

6. **Firmware-Updates für Netzwerkgeräte:** Die Aktualisierung der Firmware von Netzwerkgeräten auf die neueste Version kann bekannte Probleme oder Sicherheitslücken im Zusammenhang mit ARP und NDP beheben. Überprüfen Sie die Website des Herstellers auf Firmware-Updates und folgen Sie dem empfohlenen Upgrade-Prozess.

Denken Sie daran, dass die Fehlerbehebung bei Netzwerkproblemen einen systematischen Ansatz erfordert, einschließlich Informationssammlung, Problemisolierung und Anwendung geeigneter Lösungen basierend auf der Analyse des Problems.

Für weitere Informationen zur Fehlerbehebung bei ARP- und NDP-Problemen konsultieren Sie die Dokumentation und Ressourcen der jeweiligen Betriebssysteme oder Hersteller von Netzwerkausrüstung.

## Nachbarcache prüfen und Schutzfunktionen einordnen

Prüfen Sie Schnittstelle, VLAN, Präfix und Gateway vor dem Cache. Notieren Sie Zustand und MAC-Adresse, bevor Sie einen Eintrag löschen.

Windows

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Prüfen Sie die folgenden Punkte in dieser Reihenfolge, bevor Sie den Cache leeren:

1. Bestätigen Sie Schnittstelle, VLAN, IP-Adresse, Präfix und Standardgateway.
2. Prüfen Sie den Zustand des Cache-Eintrags. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE` bezeichnen unterschiedliche Phasen der Nachbarauflösung.
3. Zeichnen Sie den Verkehr auf der betroffenen Verbindung auf. Suchen Sie nach einer unbeantworteten ARP-Anfrage, einer unerwarteten Antwort oder IPv6-Routerankündigungen eines nicht freigegebenen Routers.
4. Vergleichen Sie die beobachtete MAC-Adresse mit der Weiterleitungstabelle des Switches und dem erwarteten Gerätebestand.
5. Dokumentieren Sie den veralteten Eintrag vor dem Löschen und wiederholen Sie danach den Test. Vorzeitiges Leeren beseitigt die Nachweise.

`REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE`

Vergleichen Sie die MAC-Adresse mit Inventar und Weiterleitungstabelle. Suchen Sie bei fehlender Auflösung auf dem betroffenen Link nach Anfragen ohne Antwort.

DAI prüft ARP gegen passende Adressbindungen [Cisco-Leitfaden zur dynamischen ARP-Prüfung](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf). RA Guard filtert Routerankündigungen je nach Portrolle und Switch-Unterstützung. Prüfen Sie beide Funktionen getrennt. [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html) [RFC 826](https://www.rfc-editor.org/rfc/rfc826) beschreibt die IPv4-Adressauflösung. Die Sicherheitsaspekte stehen unter [Nachbarerkennung in RFC 4861](https://www.rfc-editor.org/rfc/rfc4861). Die bestandenen Prüfungen allein belegen nicht, dass dem Gerät vertraut werden darf.

## Fazit: Verständnis von ARP und NDP in der Netzwerkkommunikation

Zusammenfassend spielen das **Address Resolution Protocol (ARP)** und das **Neighbor Discovery Protocol (NDP)** eine entscheidende Rolle in der Netzwerkkommunikation und Adressauflösung. Durch das Verständnis der Funktionsweise von ARP können Sie Netzwerkverbindungen besser diagnostizieren und optimieren.

ARP ist verantwortlich für die Auflösung von IP-Adressen in MAC-Adressen in lokalen Netzwerken. Es funktioniert durch das Senden von **ARP-Anfrage- und Antwortpaketen**, um die **MAC-Adresse zu erhalten, die mit einer bestimmten IP-Adresse verknüpft ist**. Der **ARP-Cache** oder die **ARP-Tabelle** speichert diese Zuordnungen, um die **Netzwerkleistung zu optimieren**.

Ebenso **erfüllt NDP ähnliche Funktionen in IPv6-Netzwerken**. Es löst IPv6-Adressen in Link-Layer-Adressen auf und erleichtert die Routererkennung, die Erkennung unerreichbarer Nachbarn und die Duplikaterkennung von Adressen.

Durch die Implementierung von Sicherheitsmaßnahmen wie ARP-Inspektion und MAC-Adressfilterung können Sie die Risiken von ARP-Spoofing mindern, einer böswilligen Technik, die verwendet wird, um Netzwerkverkehr abzufangen.

Das Verständnis dieser Protokolle ist für Netzwerkadministratoren und Personen, die sich auf Netzwerkzertifizierungsprüfungen vorbereiten, unerlässlich. Durch die Anwendung des in diesem Artikel erworbenen Wissens können Sie häufige Netzwerkprobleme effektiv beheben und optimale Leistung sowie Sicherheit gewährleisten.

Für detailliertere Informationen und Beispiele können Sie die vom Internet Engineering Task Force (IETF) bereitgestellte [Address Resolution Protocol (ARP) Dokumentation](https://www.rfc-editor.org/rfc/rfc826) und die Spezifikation des [IPv6 Neighbor Discovery Protocol](https://www.rfc-editor.org/rfc/rfc4861) einsehen.

## Quellen

- [Address Resolution Protocol (ARP)](https://www.rfc-editor.org/rfc/rfc826)
- [Neighbor Discovery für IP Version 6 (IPv6)](https://www.rfc-editor.org/rfc/rfc4861)
- [Zustandslose Autokonfiguration von IPv6-Adressen](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [CompTIA Network+ Zertifizierungsprüfung](https://www.comptia.org/certifications/network)
- [Aktuelle Prüfungsziele für CompTIA Network+ N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Nächste Schritte {#next-steps}

Lesen Sie als Nächstes [WLAN-Standards und Funktechnologien](/network-plus/network-plus-course-wireless-standards-technologies/) und kehren Sie zum [Network+-Kurs](/network-plus-start/) zurück.

## Aufbauendes Labor, Station 08: ARP und NDP

Öffnen Sie die [gemeinsame Topologie](/network-plus-start/#aufbauendes-n10-009-labor) in einer isolierten Simulatorkopie. Speichern Sie `08-before`.

**Ziel und Aufgaben.** Leeren Sie die relevanten Caches. Erfassen Sie ARP-Anfrage und Antwort sowie Router Solicitation, Router Advertisement, Neighbor Solicitation, Neighbor Advertisement und DAD. Notieren Sie die Nachbarzustände. Beschreiben Sie DHCP Snooping als Grundlage für DAI und die Rolle der Ports sowie die Grenzen von RA Guard.

### Erwartete Nachweise

Speichere die Ausgabe des Nachbarcaches und den Paketmitschnitt vor dem Fehler und nach der Wiederherstellung. Gleiche die Schnittstelle sowie die IP- und MAC-Adressen des Eintrags mit der aufgezeichneten Antwort ab. Fehlt im Simulator ein Ereignis, dokumentiere das erwartete Verhalten getrennt von deinen Beobachtungen.

### DHCP- und statische ARP-Nachweise prüfen {#compare-dai-binding-evidence}

In einem Catalyst-VLAN mit `DAI` senden zwei Geräte ARP über kontrollierte Access-Ports. Die IPv4- und MAC-Adressen des Laptops stimmen mit der Zuordnung aus DHCP Snooping überein. Für den statisch adressierten Drucker fehlen der DHCP-Eintrag und eine passende ARP-`ACL`. Laut Prüfprotokoll besteht der Laptop die Zuordnungsprüfung, während der Switch das ARP-Paket des Druckers verwirft.

Vergleiche den Drucker mit dem freigegebenen Inventareintrag und der statischen Zuordnung in der angewandten ARP-`ACL`. Prüfe nach einer genehmigten Änderung beide Geräte erneut und bestätige, dass eine falsche Adresse weiterhin abgewiesen wird. Halte Quelle und Entscheidung jeder Zuordnungsprüfung fest. [Cisco-Leitfaden zur dynamischen ARP-Prüfung](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Fehler und Wiederherstellung

Vergeben Sie eine doppelte IPv6-Adresse. Sichern Sie den DAD-Nachweis. Entfernen Sie das Duplikat, löschen Sie veraltete Cacheeinträge und prüfen Sie die wiederhergestellte Kommunikation.

### IPv6-Adresskonflikt anhand zweier Protokolle prüfen {#verify-ipv6-address-conflict}

Nutze die bereitgestellten Aufzeichnungen. Zunächst ist die Adresse des Hosts vorläufig. Der Mitschnitt zeigt dann eine Neighbor Advertisement von einem zweiten Host für dieselbe Zieladresse. Der erste Host meldet ein Duplikat und verwendet die Adresse nicht.

Das Wiederherstellungsprotokoll zeigt, dass der Host seine freigegebene Adresse nach Abschluss der Erkennung doppelter Adressen (DAD) verwendet. Ein Ping von dieser Adresse zu einem anderen Gerät im selben VLAN ist erfolgreich. Ein Mitschnitt ohne Antwort reicht allein als Nachweis der Wiederherstellung nicht aus. Halte die übereinstimmende Zieladresse, den Status der lokalen Adresse und den erneuten Test im selben VLAN fest. [DAD-Verfahren in RFC 4862, Abschnitt 5.4](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Abgabe und Bestehensgrenze

Reichen Sie **`08-arp-ndp-capture.md`** mit Ziel, Knoten, Risiko, Rücknahme, Ausgangs-, Fehler- und Wiederherstellungsnachweis und Bereinigung ein.

**Bestanden:** Trennen Sie darin Adressauflösung, Nachbarerreichbarkeit, Routererkennung und Routenwahl.

[Vorherige Station (auf Englisch)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Nächste Station](/network-plus/network-plus-course-wireless-standards-technologies/)

### Wiederholbarer Ablauf

Filtern Sie auf der Verbindung PC-A–SW1 im **Simulationsmodus** ARP und ICMPv6. Führen Sie auf PC-A `arp -d` und `ping 10.10.10.1` aus. Speichern Sie die Broadcast-Anfrage und Unicast-Antwort. Prüfen Sie an R1 `show ipv6 neighbors`. Verwenden Sie `2001:db8:10::10/64` für PC-A und `2001:db8:10::1/64` für R1. Fehlt im Simulator das DAD-Ereignis, notieren Sie die erwartete Sequenz getrennt: Quelle `::`, Solicited-Node-Multicast, Neighbor Solicitation und keine Neighbor Advertisement bei einer freien Adresse.

### Prüfungsunterlagen

- [Prüfungsziele für CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktuelle Prüfungsziele für N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
