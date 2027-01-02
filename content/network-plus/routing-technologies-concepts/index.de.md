---
title: "CompTIA Network+ N10-009: Routenwahl und Gateway-Umschaltung · QoS"
date: 2023-07-07
lastmod: 2027-01-02
toc: true
draft: false
description: "Vergleiche Routenpräferenz, längstes Präfix und Gateway-Umschaltung. Prüfe OSPF im Labor für N10-009. Prüfen Sie QoS-Warteschlangen."
genre: ["CompTIA Network+", "N10-009", "Netzwerktechnik", "Zertifizierungskurs"]
tags: ["CompTIA Network+", "N10-009", "Routenwahl und Weiterleitung", "Netzwerklabor", "Netzwerkfehlerbehebung", "Prüfungsvorbereitung"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Eine Illustration von miteinander verbundenen Netzwerkgeräten, zwischen denen Daten fließen."
coverCaption: "Navigieren auf dem digitalen Highway: Optimierung des Netzwerk-Routings für Spitzenleistungen"
archive-genres: ["Bandbreitenmanagement", "Dynamisches Routing", "Netzwerk-Management", "Qualität der Dienstleistung", "Statisches Routing", "Vernetzung", "Weiterleitung"]
archive-tags: ["Abstandsvektor", "administrative Entfernung", "Außenverlegung", "Bandbreitenmanagement", "BGP", "dynamische Routing-Protokolle", "EIGRP", "hybride Routing-Protokolle", "inneres Routing", "Lastverteiler", "Linkstatus", "Netzoptimierung", "Netzverkehr", "OSPF", "Qualität der Dienstleistung", "RIP", "Routing-Technologien", "schaltet", "Standard-Routen", "statisches Routing", "Verkehrsgestaltung", "Zeit zu leben"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Zurück zum Network+-Kurs](/network-plus-start)

## Einleitung

In der heutigen vernetzten Welt ist ein effizientes Netzwerk-Routing für eine reibungslose Datenübertragung und Kommunikation unerlässlich. Routing-Technologien und -Konzepte spielen eine entscheidende Rolle bei der Lenkung des Netzwerkverkehrs und der Optimierung der Netzwerkleistung. In diesem Artikel werden verschiedene Routing-Protokolle wie RIP, OSPF, EIGRP und BGP sowie Link-State-, Distance-Vector- und Hybrid-Routing-Protokolle vorgestellt. Wir werden uns auch mit der Konfiguration und Verwendung von statischem Routing und Standardrouten befassen. Außerdem werden wir verschiedene Geräte und ihre Platzierung im Netzwerk vergleichen und gegenüberstellen.

{{< youtube id="YRzr56cwgCg" >}}

## Dynamische Routing-Protokolle

Dynamische Routing-Protokolle wurden entwickelt, um den Austausch von Routing-Informationen zwischen Routern zu automatisieren. Sie passen sich an Netzveränderungen an, wie z. B. Topologieänderungen oder Verbindungsausfälle, indem sie die Routing-Tabellen dynamisch aktualisieren. Schauen wir uns einige häufig verwendete dynamische Routing-Protokolle genauer an:

### Routing nach Anzahl der Hops mit RIP {#routing-internet-protocol-rip}

RIP verwendet einen Distanzvektor-Algorithmus mit der Anzahl der Router-Sprünge als Standardmetrik. Die Metrik 16 bedeutet unerreichbar. RIPv2 überträgt IPv4-Routen. Für IPv6 gibt es RIPng. [RIPv2-Spezifikation](https://www.rfc-editor.org/rfc/rfc2453) · [RIPng-Spezifikation](https://www.rfc-editor.org/rfc/rfc2080)

### OSPF und der Zustand der Netzwerkverbindungen {#open-shortest-path-first-ospf}

OSPF berechnet Pfade mit dem Dijkstra-Algorithmus und addiert die Ausgangskosten der Schnittstellen. Der Pfad mit den niedrigsten Gesamtkosten gewinnt. Manche Geräte leiten die Standardkosten aus der Bandbreite ab. Prüfe Referenzbandbreite und konfigurierte Schnittstellenkosten. [RFC 2328, Abschnitt 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Internes Routing mit EIGRP {#enhanced-interior-gateway-routing-protocol-eigrp}

Cisco entwickelte EIGRP als erweitertes Distanzvektorprotokoll. Manche Lernmaterialien nennen es hybrid. EIGRP berechnet Routen mit DUAL und unterstützt Lastverteilung über Pfade mit unterschiedlichen Kosten sowie Routenaggregation.

### Routing zwischen autonomen Systemen mit BGP {#border-gateway-protokoll-bgp}

Das Border Gateway Protocol (BGP) ist ein Protokoll für externe Gateways, das für das Routing zwischen autonomen Systemen (ASes) im Internet verwendet wird. BGP ist hoch skalierbar und ermöglicht es autonomen Systemen, Routing-Informationen auszutauschen. Es verwendet Pfadattribute und Richtlinien, um Routing-Entscheidungen auf der Grundlage von Faktoren wie Netzwerkrichtlinien, Pfadlänge und AS-Pfad zu treffen.

## Routing nach Verbindungszustand oder Distanzvektor und hybride Verfahren {#link-state--distanzvektor--und-hybrid-routing-protokolle}

Routing-Protokolle können aufgrund ihrer Funktionsweise und der Informationen, die sie zur Bestimmung von Routen verwenden, in Link-State-, Distanzvektor- und Hybrid-Protokolle unterteilt werden.

### Routingprotokolle auf Basis von Verbindungszuständen {#link-state-routing-protokolle}

OSPF-Router synchronisieren innerhalb eines Bereichs eine Datenbank über die Verbindungen und berechnen Pfade mit den Verbindungskosten. Bereichsgrenzrouter kündigen erreichbare Präfixe zwischen Bereichen an.

### Distanzvektor-Routing-Protokolle

Distanzvektor-Routing-Protokolle wie RIP verwenden eine einfache Metrik (z. B. Hop Count) und tauschen Routing-Informationen mit benachbarten Routern aus. Router geben ihre Routing-Tabellen in regelmäßigen Abständen an benachbarte Router weiter, damit diese sich ein Bild vom Netz machen können. Distanzvektorprotokolle haben nur begrenzte Kenntnisse über das gesamte Netz und können für Routing-Schleifen anfällig sein.

### Hybride Routing-Protokolle

EIGRP verwaltet eine Topologietabelle mit Zielen und Pfaden, die Nachbarn gemeldet haben. DUAL bewertet diese Pfade und ermittelt nutzbare Alternativen. Diese Tabelle unterscheidet sich von der Verbindungsdatenbank eines OSPF-Bereichs.

## Statisches Routing und Standard-Routen

Beim statischen Routing wird die Routing-Tabelle auf den Routern manuell konfiguriert, wobei die Pfade zum Erreichen bestimmter Netze festgelegt werden. Es wird typischerweise in Szenarien verwendet, in denen Änderungen der Netzwerktopologie minimal oder vorhersehbar sind. Statische Routen sind einfach zu konfigurieren und können für kleine Netzwerke oder bestimmte Netzwerksegmente nützlich sein.

Eine Standardroute, die auch als Gateway der letzten Instanz bezeichnet wird, wird verwendet, wenn keine explizite Route für ein Zielnetz existiert. Sie fungiert als Auffangroute und wird auf Routern so konfiguriert, dass der Datenverkehr zu einem Standard-Gateway geleitet wird, wenn der Router keine Kenntnis über das Zielnetz hat.

## Administrative Distanz, externes und internes Routing sowie Paketlebensdauer {#administrative-entfernung-exterior-vs-interior-und-time-to-live}

{{< youtube id="HR59xk4umWY" >}}

### Administrative Distanz {#administrative-entfernung}

Die administrative Distanz (AD) priorisiert Quellen mit nutzbaren Routen für dasselbe Präfix. Cisco IOS verwendet standardmäßig 110 für OSPF und 120 für RIP. Bei gleichem Präfix wird daher OSPF bevorzugt. Die AD gilt lokal und lässt sich ändern. [Cisco-Referenz zur administrativen Distanz](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Externes und internes Routing {#exterior-vs-interior-routing}

Externe Routing-Protokolle, wie BGP, werden für den Austausch von Routing-Informationen zwischen autonomen Systemen (AS) verwendet. Sie übernehmen das Routing zwischen verschiedenen Organisationen und Dienstanbietern. Interne Routing-Protokolle wie RIP, OSPF und EIGRP hingegen werden für das Routing innerhalb eines autonomen Systems verwendet.

### Lebensdauer von IP-Paketen (TTL) {#time-to-live-ttl}

Die Lebensdauer (TTL) begrenzt, wie lange ein IPv4-Paket unterwegs bleibt. Jeder weiterleitende Router senkt sie um mindestens eins. IPv6 nutzt eine Hop-Grenze, die je Weiterleitung um eins sinkt. Bei null wird das Paket verworfen. [IPv4-Weiterleitung](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [IPv6-Header](https://www.rfc-editor.org/rfc/rfc8200#section-3)

## Bandbreitenmanagement

Ein effizientes Bandbreitenmanagement ist entscheidend für die Optimierung der Netzwerkleistung und die Gewährleistung eines reibungslosen Verkehrsflusses. Zwei wichtige Aspekte der Bandbreitenverwaltung sind Traffic Shaping und Quality of Service (QoS).

### Datenverkehr dosieren {#traffic-shaping}

Traffic Shaping ist eine Technik zur Steuerung der Datenübertragungsrate in einem Netzwerk. Bei Überschreitung der eingestellten Senderate hält der Shaper Pakete in einer Warteschlange zurück und sendet sie bei freier Kapazität. Die Scheduling-Regel legt die Bedienreihenfolge der Verkehrsklassen fest. Eine Warteschlange erhöht die Verzögerung und verwirft Pakete, wenn sie voll ist. [Rechenbeispiel zur Warteschlange (auf Englisch)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

### Dienstgüte (QoS) {#quality-of-service-qos}

Quality of Service (QoS) bezieht sich auf die Fähigkeit eines Netzwerks, Prioritäten zu setzen und Ressourcen für verschiedene Arten von Datenverkehr auf der Grundlage ihrer Bedeutung und Anforderungen zuzuweisen. QoS-Mechanismen wie Verkehrspriorisierung, Bandbreitenzuweisung und Staumanagement tragen dazu bei, eine optimale Leistung für Echtzeitanwendungen wie Sprache und Video zu gewährleisten.

### Verzögerung in der Ausgangswarteschlange prüfen {#verify-egress-queue-delay}

Während einer Sicherung steigen die Verzögerung von Sprachanrufen und der Füllstand der Ausgangswarteschlange am Standortanschluss. Die Routingaufzeichnungen vor und während der Sicherung zeigen denselben nächsten Hop.

Vergleichen Sie Verzögerung und Paketverluste pro Klasse zwischen beiden Intervallen. Prüfen Sie im Labor die Priorisierung zugelassener Sprachanrufe bei weiterhin laufender Sicherung. Protokollieren Sie Sprachverzögerung, Sicherungsdurchsatz, verworfene Pakete in der Warteschlange und den nächsten Hop.

## Gerätevergleich und Platzierung

Verschiedene Geräte spielen in einem Netzwerk bestimmte Rollen und haben unterschiedliche Eigenschaften, die sie für bestimmte Aufgaben geeignet machen. Im Folgenden werden wir einige gängige Netzwerkgeräte vergleichen und ihre geeignete Platzierung diskutieren:

- **Router**: Router sind für die Weiterleitung des Datenverkehrs zwischen verschiedenen Netzwerken zuständig. Sie arbeiten auf der Netzwerkschicht (Layer 3) und verwenden Routing-Protokolle, um den besten Pfad für die Datenübertragung zu ermitteln.

- **Switches**: Switches arbeiten auf der Datenübertragungsschicht (Schicht 2) und erleichtern die Kommunikation zwischen Geräten innerhalb eines lokalen Netzwerks (LAN). Sie verwenden MAC-Adressen, um Datenpakete an den vorgesehenen Empfänger weiterzuleiten.

- **Firewalls**: Firewalls schützen Netzwerke vor unbefugtem Zugriff und bösartigem Datenverkehr. Sie setzen Sicherheitsrichtlinien durch, indem sie den Netzwerkverkehr untersuchen und bestimmte Verbindungen auf der Grundlage vordefinierter Regeln zulassen oder blockieren.

- **Lastverteiler**: Load Balancer verteilen den eingehenden Netzwerkverkehr auf mehrere Server, um die Ressourcenauslastung zu optimieren, die Leistung zu verbessern und eine hohe Verfügbarkeit zu gewährleisten.

- **Zugangspunkte**: Access Points (APs) stellen drahtlose Verbindungen zu Geräten innerhalb eines Netzwerks her. Sie ermöglichen die drahtlose Kommunikation, indem sie Daten zwischen drahtlosen Geräten und dem kabelgebundenen Netzwerk übertragen und empfangen.

Die Platzierung dieser Geräte hängt von der Netzwerkarchitektur und den Anforderungen ab. **Router** werden in der Regel am Netzrand platziert, um den Datenverkehr zwischen Netzen abzuwickeln. **Switches** werden innerhalb von LANs eingesetzt, um Geräte zu verbinden und die lokale Kommunikation zu erleichtern. **Firewalls** werden zwischen den Netzen aufgestellt, um sie vor externen Bedrohungen zu schützen. **Lastverteiler** werden vor Webservern platziert, um den Datenverkehr effizient zu verteilen. **Access Points** werden strategisch platziert, um in den gewünschten Bereichen eine drahtlose Abdeckung zu gewährleisten.

______

## Schlussfolgerung

Das Verständnis von **Routing-Technologien und -Konzepten** ist für Netzwerkadministratoren und IT-Experten von entscheidender Bedeutung. **Dynamische Routing-Protokolle** wie **RIP, OSPF, EIGRP und BGP** automatisieren den Prozess des Austauschs von Routing-Informationen und passen sich an Netzwerkänderungen an. **Link-State-, Distanzvektor- und hybride Routing-Protokolle** bieten verschiedene Ansätze zur Ermittlung optimaler Routen. **Statisches Routing und Standardrouten** bieten manuelle Kontrolle über Routingentscheidungen. Techniken zur **Bandbreitenverwaltung** wie **Traffic Shaping und QoS** sorgen für eine effiziente Netzauslastung. Der Vergleich und die richtige Platzierung von Netzwerkgeräten verbessert die Netzwerkleistung und -sicherheit.

Durch die Beherrschung von **Routing-Technologien und -Konzepten** können Netzwerkadministratoren **robuste und effiziente Netzwerke** aufbauen, die den Anforderungen der modernen Konnektivität gerecht werden.

## Prüfungsziele zur Routenwahl und Gateway-Redundanz

Ein Protokoll ermittelt Kandidaten mit seiner eigenen Metrik und Richtlinie. Unter nutzbaren Kandidaten für genau dasselbe Präfix entscheidet die Routenpräferenz oder die administrative Distanz über die Installation. Die Weiterleitung wählt das längste passende installierte Präfix aus der Weiterleitungstabelle (FIB). Fehlt ein spezifischerer Treffer, gilt die Standardroute.

N10-009 nennt BGP, EIGRP und OSPF für dynamisches Routing. EIGRP gilt als erweitertes Distanzvektorprotokoll, teils als Hybrid. Anders als OSPF erstellt es keine vollständige Topologiekarte. RIP und RIPng dienen nur zum Vergleich und fehlen in den aktuellen Zielen. RIPv2 überträgt IPv4-Routen, RIPng ist die eigene IPv6-Version.

Adressübersetzung (NAT) ändert Adressen an Netzgrenzen. Portübersetzung (PAT) nutzt zusätzlich Transportports, damit interne Hosts eine externe Adresse teilen. Ein Redundanzprotokoll für den ersten Hop (FHRP) bietet über mehrere Gateways eine virtuelle IP-Adresse (VIP) an. Unterschnittstellen verbinden mehrere markierte logische Netze über einen physischen Routerport. Dokumentieren Sie im Labor Gerät je Funktion, Übersetzungsrichtung, Client-Gateway und Verkehr nach Ausfall eines Gateways. Die Packet-Tracer-Grundübung mit einem Router zeigt keine Übernahme. Nutzen Sie dafür die bereitgestellten Aufzeichnungen.

Unterscheiden Sie anhand der [offiziellen Ziele für N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4) Pflichtstoff und ergänzende Beispiele.
- [Aktuelle Prüfungsziele für N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Weiterleitung und Umschaltung auswerten (Ziel 2.1)

Neben der Standardroute ist `192.0.2.0/24` installiert. Für `192.0.2.40` gewinnt /24 wegen der **Präfixlänge**. Beim Tabellenaufbau entscheidet die administrative Distanz zwischen Quellen desselben Präfixes. Eine kleinere Distanz der Standardroute verdrängt /24 nicht.

**Übersetzung prüfen.** Zwei interne Clients kontaktieren denselben externen Dienst mit derselben Quellportnummer. PAT verwendet dieselbe externe Adresse mit unterschiedlichen übersetzten Quellports. Die Rückzuordnung liefert jede Antwort an den richtigen Client. Statisches 1:1-NAT reserviert pro interner Adresse eine übersetzte Adresse. Hinter R2 fehlt im Grundaufbau ein externer Dienst. Werten Sie die Daten auf Papier aus.

Nutzen Sie dieses fiktive **FHRP**-Protokoll zur Kontrolle. Beide Gateways existieren nur auf Papier.

| Beobachtung | Vor der Wartung | Während der Wartung |
|---|---|---|
| Status von Gateway A | Aktiv | Außer Betrieb |
| Status von Gateway B | In Bereitschaft | Aktiv |
| Client-Gateway | Gemeinsame VIP | Dieselbe VIP |
| Clientanfrage an entfernten Dienst | Erfolg | Zeitüberschreitung |

**Entscheidung.** Der Rollenwechsel gelang, der Dienst blieb unerreichbar. Prüfen Sie die vorgelagerte Route von Gateway B und den Rückweg. Behalten Sie die VIP am Client bei und wiederholen Sie die Anfrage nach der Reparatur.

______

### Installation und Weiterleitung getrennt prüfen (Ziel 2.1)

Für `192.0.2.0/24` meldet OSPF die Kosten 30 und AD 110. RIP meldet zwei Sprünge und AD 120. Beide nächsten Sprünge sind erreichbar. Unter Cisco-Standardwerten wird für dieses identische Präfix die OSPF-Route installiert. Kosten und Sprungzahl sind unterschiedliche Metriken.

Die statische Standardroute mit AD 1 ist ebenfalls installiert. `192.0.2.40` passt dennoch zum /24, `203.0.113.7` nimmt die Standardroute. Fällt OSPF aus und bleibt RIP gültig, wird das RIP-/24 installiert. Prüfe Präfix, Quelle, nächsten Sprung und die Erreichbarkeit des Dienstes getrennt.

## Nächste Schritte

Lies [Bandbreitenverwaltung und QoS (auf Englisch)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) oder kehre zum [Network+-Kurs](/network-plus-start/) zurück.

## Aufbauendes Labor, Station 06: Routing

Erweitere die [gemeinsame Kurstopologie](/network-plus-start/#aufbauendes-n10-009-labor) in einer isolierten Simulatorkopie. Speichere den Ausgangszustand als `06-before`.

**Aufbauen und prüfen:** Erstelle eine Skizze, Konfiguration, Aufzeichnung, ein Protokoll, Ticket oder einen Testbericht. Decke längste Präfixübereinstimmung, Routenquelle, Metriken, statische und Standardrouten, OSPF-Kosten, NAT, PAT, FHRP, VIPs und Unterinterfaces ab. Ordne jede Entscheidung R1, R2, SW1, SW2, AP1, SRV1 oder einem Endgerät zu. Notiere Erwartung und Beobachtung.

### Störung einführen und beheben

Füge eine spezifischere Route mit falschem nächsten Sprung hinzu. Sichere Routen- und Pfadnachweise und entferne diese Route wieder.

### Abgabe und Bestehensbedingung

Reiche **`06-routing-technologies-concepts.md`** ein. Nenne Zweck, betroffene Knoten, Risiko, Rücknahme und Belege für Ausgangslage, Störung, Wiederherstellung und Bereinigung.

**Bestanden:** Der Bericht deckt jedes Thema ab, stützt die Diagnose und belegt Dienstwiederherstellung und Bereinigung.

[Vorherige Aufgabe](/network-plus/network-services-connectivity-options-architecture/) | [Nächste Aufgabe (auf Englisch)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Nachvollziehbarer Ablauf mit Beispiel

Verwende die Unterinterfaces und Routen aus dem Kurs. Konfiguriere OSPF auf R1 mit `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` und `network 10.255.0.0 0.0.0.3 area 0`. Auf R2 kommen `network 10.255.0.0 0.0.0.3 area 0` und `network 198.51.100.1 0.0.0.0 area 0` hinzu. Prüfe mit `show ip ospf neighbor` und `show ip route ospf`. Erwartet werden Nachbarstatus `FULL` und die Route `198.51.100.1/32` auf R1. Teste den längsten Treffer mit `show ip route <destination>`. Konfiguriere NAT/PAT nur auf R2, nachdem du Innen- und Außenschnittstelle festgelegt hast. Nutze das FHRP-Protokoll des Beispiels, weil die Ausgangstopologie nur ein internes Gateway hat.

### Prüfungsreferenz {#primary-reference}

Gleichen Sie Ihren Nachweis mit Prüfungsziel 2.1 ab. Kennzeichnen Sie FHRP-Beobachtungen aus dem bereitgestellten Protokoll und Messwerte aus Ihrem Simulator getrennt.

- [Aktuelle N10-009-Prüfungsziele, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
