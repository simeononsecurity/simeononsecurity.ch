---
title: "CompTIA Network+ N10-009: OSI-Paketverfolgung und Tunnelprüfung"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Verfolge Pakete in VLANs und virtuellen Netzen. Prüfe GRE-Weiterleitung und IPsec-Schutz für N10-009."
genre: ["Technologie", "Vernetzung", "IT-Infrastruktur", "Netzarchitektur", "Informatik", "Datenkommunikation", "Informationstechnologie", "Netzwerksicherheit", "Netzwerk-Management", "Internet"]
tags: ["Netzwerk-Grundlagen", "OSI-Modell", "Netzwerktopologien", "Netzwerktypen", "Datenkapselung", "Netzwerkschichten", "Maschentopologie", "Sterntopologie", "Bus-Topologie", "Ringtopologie", "Hybridtopologie", "Peer-to-Peer-Netzwerk", "Client-Server-Netzwerk", "LAN", "MAN", "WAN", "WLAN", "PAN", "CAN", "SAN", "SDWAN", "MPLS", "mGRE", "vSwitch", "vNIC", "NFV", "Hypervisor", "Satellitenverbindungen", "DSL", "Kabelinternet", "Mietleitung", "metro-optisch"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Eine symbolische Darstellung von miteinander verbundenen Knoten, die ein Netz bilden."
coverCaption: "Entfesseln Sie die Kraft der Netzwerkgrundlagen."
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Zurück zum Network+-Kurs](/network-plus-start)

In der vernetzten Welt von heute spielen die Grundlagen der Vernetzung eine entscheidende Rolle. Ob beim Surfen im Internet, beim Versenden von E-Mails oder beim Streaming von Videos - all diese Aktivitäten sind auf eine robuste Netzwerkinfrastruktur angewiesen. In diesem Artikel geben wir einen Überblick über die **Grundlagen der Netzwerktechnik**, beginnend mit dem **OSI-Modell** und **Kapselungskonzepten**. Wir werden auch verschiedene **Netzwerktopologien** und ihre Eigenschaften untersuchen.

## Überblick über das OSI-Modell und Verkapselungskonzepte

Das **OSI-Modell (Verbindung offener Systeme)** ist ein konzeptioneller Rahmen, der die Funktionen eines Netzwerks in sieben verschiedenen Schichten definiert. Jede Schicht hat spezifische Verantwortlichkeiten und interagiert mit den darüber und darunter liegenden Schichten. Das Verständnis des OSI-Modells ist wichtig, um zu verstehen, wie Daten über ein Netzwerk übertragen und verarbeitet werden.

### OSI-Modell-Schichten

{{< youtube id="G7aVKgGUe9c" >}}

1. **Schicht 1 - Physikalisch**: Die physikalische Schicht befasst sich mit der eigentlichen Übertragung und dem Empfang von Rohdatenströmen über physikalische Medien wie Kupferleitungen, Glasfaserkabel oder drahtlose Verbindungen.

2. **Schicht 2 - Datenverbindung**: Die Sicherungsschicht überträgt Rahmen zwischen direkt verbundenen Netzwerkschnittstellen. Ethernet-Empfänger erkennen beschädigte Rahmen anhand der Rahmenprüfsequenz und verwerfen Rahmen, die die Prüfung nicht bestehen.

3. **Schicht 3 - Netzwerk**: Die Netzwerkschicht erleichtert die Weiterleitung von Datenpaketen von der Quelle zum Ziel über mehrere Netzwerkknoten hinweg. Sie befasst sich mit Problemen im Zusammenhang mit **Netzüberlastung**, **Paketweiterleitung** und **IP-Adressierung**.

4. **Schicht 4 - Transport**: Transportprotokolle übertragen Daten zwischen Anwendungsendpunkten. TCP liefert Daten dank Bestätigungen und erneuter Übertragung zuverlässig und in der richtigen Reihenfolge. UDP sendet Datagramme ohne Zustellgarantie. Wähle das Transportprotokoll nach den Anforderungen deiner Anwendung. Siehe [UDP-Spezifikation](https://www.rfc-editor.org/rfc/rfc768) (RFC 768).

5. **Schicht 5 - Sitzung**: Die Sitzungsschicht baut Kommunikationssitzungen zwischen Anwendungen auf, unterhält sie und beendet sie. Sie verwaltet die **Dialogsteuerung** und die **Synchronisierung** zwischen Geräten.

6. **Schicht 6 - Präsentation**: Die Präsentationsschicht konzentriert sich auf die **Syntax** und **Semantik** der zwischen den Anwendungen ausgetauschten Informationen. Sie kümmert sich um **Datenverschlüsselung**, **Komprimierung** und **Formatierung** für die richtige Interpretation.

7. **Schicht 7 - Anwendung**: Die Anwendungsschicht stellt die eigentlichen Netzanwendungen und -dienste dar, die von den Endnutzern verwendet werden. Sie bietet Dienste wie **E-Mail**, **Dateitransfer**, **Browsing im Internet** und **Fernzugriff**.

### Datenkapselung und -entkapselung im Kontext des OSI-Modells

{{< youtube id="_fPzeQ9PHhA" >}}

Unter Datenkapselung versteht man das Hinzufügen von protokollspezifischen Headern und Trailern zu den Nutzdaten auf jeder Schicht des OSI-Modells. Diese Verkapselung ermöglicht es den Daten, das Netz zu durchqueren und das vorgesehene Ziel zu erreichen. Umgekehrt werden bei der Entkapselung die hinzugefügten Header und Trailer auf jeder Schicht des OSI-Modells entfernt, um die ursprüngliche Nutzlast zu extrahieren.

Im Kontext des OSI-Modells tragen die folgenden Elemente zur Datenkapselung und -entkapselung bei:

- **Ethernet-Header**: Der Ethernet-Header enthält die MAC-Adressen von Quelle und Ziel sowie ein Typ- oder Längenfeld. Die Rahmenprüfsequenz steht im Schlussteil des Rahmens.

- **Internet-Protokoll (IP)-Kopfzeile**: Der IP-Header enthält die Quell- und Ziel-IP-Adressen, die Paketidentifikation, die Time-to-Live und andere wichtige Parameter für die IP-basierte Kommunikation.

- **Transmission Control Protocol (TCP)/User Datagram Protocol (UDP)-Kopfzeilen**: Beide Header enthalten Portnummern und ein Prüfsummenfeld. TCP enthält eine Sequenznummer. UDP enthält ein Längenfeld.

- **TCP-Flaggen**: TCP-Flags kennzeichnen spezifische Kontrollfunktionen und Optionen während einer TCP-Sitzung. Dazu gehören Flags für den Aufbau von Verbindungen, die Bestätigung von Daten, das Beenden von Verbindungen und mehr.

- **Nutzlast**: Die Nutzdaten sind die eigentlichen Daten, die übertragen werden, z. B. eine Webseite, eine E-Mail-Nachricht oder eine Mediendatei.

- **Maximale Übertragungseinheit (MTU)**: Die MTU gibt die maximale Größe eines Datenpakets an, das ohne Fragmentierung über ein Netzwerk übertragen werden kann.

## Untersuchung von Netztopologien und ihren Merkmalen

{{< youtube id="zbqrNg4C98U" >}}

Netzwerktopologien definieren die physische oder logische Anordnung von Netzgeräten und die Verbindungen zwischen ihnen. Jede Topologie hat ihre eigenen Stärken und Schwächen, und die Wahl der richtigen Topologie hängt von verschiedenen Faktoren wie Skalierbarkeit, Fehlertoleranz und Kosten ab.

### Mesh-Topologie

In einer **vollvermaschten Topologie** ist jedes Gerät mit jedem anderen Gerät verbunden und bildet ein vollständig zusammenhängendes Netz. Diese Redundanz bietet eine hohe Fehlertoleranz, kann aber kostspielig und komplex in der Implementierung sein. Mesh-Topologien werden häufig in kritischen Infrastrukturen und Hochleistungscomputerumgebungen eingesetzt.

Bei einer **Teilvermaschung** haben nur ausgewählte Gerätepaare eine direkte Verbindung. Zeichne die vorhandenen Verbindungen ein und prüfe, welche Ausfälle das Netz verkraftet.

### Sterntopologie mit zentralem Knoten {#sternhub-und-speichen-topologie}

Bei einer **Sterntopologie** sind alle Geräte an einen zentralen Hub oder Switch angeschlossen. Der Hub fungiert als zentraler Verbindungspunkt und erleichtert die Kommunikation zwischen den Geräten. Diese Topologie ist einfach zu verwalten und bietet eine zentrale Steuerung, kann aber bei einem Ausfall des Hubs zu einem Single Point of Failure führen.

### Bus-Topologie

In einer **Bustopologie** sind alle Geräte an eine einzige Kommunikationsleitung, den Bus, angeschlossen. Die Daten werden sequentiell über den Bus übertragen, und die Geräte empfangen die für sie bestimmten Daten. Bustopologien sind einfach und kostengünstig, können aber zu Netzwerküberlastungen führen und sind nur begrenzt skalierbar.

### Ring-Topologie

In einer **Ringtopologie** sind die Geräte in einer kreisförmigen Kette verbunden, wobei jedes Gerät mit dem nächsten und das letzte Gerät wieder mit dem ersten verbunden ist. Die Daten zirkulieren in einer Richtung durch den Ring. Ringtopologien bieten einen fairen Zugang und können hohe Verkehrslasten bewältigen, können aber durch den Ausfall eines Geräts zu Netzwerkunterbrechungen führen.

### Hybride Topologie

Eine **Hybridtopologie** kombiniert mehrere Topologien, um ein flexibleres und skalierbares Netz zu bilden. Beispielsweise kann eine Kombination aus Stern- und Ringtopologien Redundanz und Fehlertoleranz bieten und gleichzeitig die Skalierbarkeit erhalten.

## Netzwerktypen und -merkmale

{{< youtube id="6a-roIeJ_a4" >}}

Die Vernetzung umfasst verschiedene Netzwerktypen, die jeweils auf bestimmte Bedürfnisse und Anwendungsfälle zugeschnitten sind. Hier sind einige gängige Netzwerktypen:

### Netz mit gleichberechtigten Teilnehmern (P2P) {#peer-to-peer-p2p-netzwerk}

In einem **Peer-to-Peer (P2P)-Netzwerk** verbinden sich Geräte direkt miteinander, ohne auf einen zentralen Server angewiesen zu sein. P2P-Netzwerke werden häufig für die gemeinsame Nutzung von Dateien, kollaborative Anwendungen und dezentrale Systeme verwendet.

### Client-Server-Netzwerk

Ein **Client-Server-Netzwerk** umfasst Clients, die Dienste oder Ressourcen anfordern, und Server, die diese Dienste oder Ressourcen bereitstellen. Client-Server-Netze sind in Unternehmensumgebungen weit verbreitet, in denen eine zentrale Steuerung und Ressourcenverwaltung unerlässlich sind.

### Lokales Netzwerk (LAN)

Ein **Local Area Network (LAN)** erstreckt sich über ein kleines geografisches Gebiet, wie z. B. ein Bürogebäude oder ein Haus. Es ermöglicht den Geräten innerhalb des Netzes zu kommunizieren und Ressourcen gemeinsam zu nutzen. LANs werden in der Regel für die interne Kommunikation, die gemeinsame Nutzung von Dateien und Druckern verwendet.

### Stadtnetz (MAN) {#metropolitan-area-network-man}

Ein **Metropolitan Area Network (MAN)** deckt ein größeres geografisches Gebiet als ein LAN, aber ein kleineres als ein WAN ab. Es verbindet mehrere LANs innerhalb einer Stadt oder Großstadtregion. MANs werden häufig von Unternehmen genutzt, die eine Hochgeschwindigkeitsverbindung zwischen ihren Niederlassungen oder Standorten benötigen.

### Weitverkehrsnetz (WAN) {#wide-area-network-wan}

Ein **Weitverkehrsnetz (WAN)** erstreckt sich über ein großes geografisches Gebiet und verbindet mehrere LANs oder MANs über verschiedene Städte, Länder oder Kontinente hinweg. WANs stützen sich auf verschiedene Kommunikationstechnologien, wie Mietleitungen, Satelliten und optische Netze, um Daten über große Entfernungen zu übertragen.

### Drahtloses lokales Netzwerk (WLAN)

Ein **Wireless Local Area Network (WLAN)** bietet eine drahtlose Verbindung innerhalb eines begrenzten Bereichs, in der Regel mit Wi-Fi-Technologie. WLANs sind häufig in Wohnungen, Büros, Cafés und öffentlichen Räumen zu finden und ermöglichen es den Nutzern, ihre Geräte ohne physische Kabel anzuschließen.

### Persönliches Netz (PAN) {#personal-area-network-pan}

Ein **Personal Area Network (PAN)** deckt einen kleinen Bereich ab, in der Regel innerhalb des Arbeitsplatzes oder der unmittelbaren Umgebung einer Person. Es ermöglicht die Kommunikation zwischen persönlichen Geräten, wie Smartphones, Tablets und tragbaren Geräten.

### Campusnetz (CAN) {#campus-area-network-can}

Ein **Campus Area Network (CAN)** ist ein Netzwerk, das sich über einen Universitätscampus oder einen großen Unternehmenscampus erstreckt. Es bietet Konnektivität zu verschiedenen Gebäuden und Einrichtungen innerhalb des Campusgeländes und erleichtert die Kommunikation und die gemeinsame Nutzung von Ressourcen.

### Speichernetz (SAN) {#storage-area-network-san}

Ein **Storage Area Network (SAN)** ist ein spezielles Netzwerk für Speicherzwecke. Es ermöglicht mehreren Servern den Zugriff auf gemeinsam genutzte Speicherressourcen, wie z. B. Festplatten-Arrays oder Bandbibliotheken, über eine Hochgeschwindigkeitsverbindung.

### Softwaredefiniertes Weitverkehrsnetz (SD-WAN) {#software-defined-wide-area-network-sdwan}

**Software-Defined Wide Area Network (SDWAN)** ist eine Technologie, die die Verwaltung und Konfiguration von WANs vereinfacht, indem sie die Steuerungsebene des Netzwerks von der zugrunde liegenden Hardware trennt. Sie bietet eine zentrale Steuerung und ermöglicht es Unternehmen, ihre WAN-Infrastruktur dynamisch zu verwalten.

### Weiterleitung mit MPLS-Labels {#multiprotocol-label-switching-mpls}

**Multiprotocol Label Switching (MPLS)** leitet Datenverkehr anhand von Labels weiter. Anbieter nutzen MPLS zur Verkehrslenkung und für Netzwerkdienste. MPLS selbst verschlüsselt oder authentifiziert keine Pakete. Ergänze eine geeignete Verschlüsselung, wenn Vertraulichkeit oder Integrität erforderlich ist.

### Mehrpunkt-Tunnel mit mGRE {#multipoint-generic-routing-encapsulation-mgre}

**Multipoint Generic Routing Encapsulation (mGRE)** ist eine Technik zur Schaffung virtueller privater Netze (VPNs), bei der Datenpakete eingekapselt und über ein Mehrpunktnetz gesendet werden. Sie ermöglicht eine effiziente Kommunikation zwischen mehreren Standorten oder Endpunkten.

### Prüfe, was ein GRE-Tunnel schützt (Ziele 1.4 und 1.8) {#verify-gre-forwarding-and-ipsec-protection}

Laut Laborprotokoll erreicht die Zweigstelle den Hub über das zugrunde liegende Netz. Der Hub entkapselt ein GRE-Testpaket und leitet es an das Testsubnetz weiter. Beide Gateways melden für diesen Verkehr keine IPsec-Sicherheitsassoziation, obwohl die Richtlinie IPsec-Verschlüsselung verlangt.

Dokumentiere die erfolgreiche Weiterleitung im Test. Die Verschlüsselungsanforderung bleibt offen. Prüfe nach der genehmigten Änderung bei demselben Test die Verschlüsselung der passenden Assoziation, ihre Verkehrsselektoren und die Zählerstände für geschützte Pakete. GRE kapselt Pakete. Verschlüsselung ist eine separate Funktion.

[GRE-Kopf und Nutzdaten](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [IPsec-Sicherheitsassoziationen](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Virtuelle Netzwerkkonzepte

{{< youtube id="A29g5-Os-u8" >}}

Virtualisierungstechnologien haben die Art und Weise, wie Netzwerke entworfen und verwaltet werden, revolutioniert. Hier sind einige Konzepte für virtuelle Netzwerke:

### Virtueller Switch (vSwitch) {#vswitch}

Ein **vSwitch** oder virtueller Switch ist ein softwarebasierter Netzwerk-Switch, der in einer virtualisierten Umgebung, z. B. einem Hypervisor, arbeitet. Er ermöglicht die Kommunikation zwischen virtuellen Maschinen (VMs) und verbindet sie mit dem physischen Netzwerk.

### Virtuelle Netzwerkschnittstellenkarte (vNIC)

Eine **virtuelle Netzwerkschnittstellenkarte (vNIC)** ist eine virtualisierte Netzwerkschnittstellenkarte, die einen physischen Netzwerkadapter innerhalb einer virtuellen Maschine emuliert. Sie ermöglicht VMs die Kommunikation mit dem virtuellen Switch und dem physischen Netzwerk.

### Netzwerkfunktionsvirtualisierung (NFV)

**Netzwerkfunktionsvirtualisierung (NFV)** ist ein Ansatz, bei dem Netzwerkfunktionen wie Firewalls, Router und Load Balancer virtualisiert werden, indem sie auf Standardservern statt auf dedizierten Hardwaregeräten ausgeführt werden. Er bietet Flexibilität, Skalierbarkeit und Kosteneinsparungen in der Netzwerkinfrastruktur.

### Hypervisor für virtuelle Maschinen {#hypervisor}

Ein **Hypervisor** ist eine Softwareschicht, die die Erstellung und Verwaltung von virtuellen Maschinen ermöglicht. Er bietet eine Abstraktion der Hardware, so dass mehrere virtuelle Maschinen auf einem einzigen physischen Server laufen können.

### Eine falsche VLAN-Zuweisung am virtuellen Switch finden {#find-virtual-switch-vlan-mismatch}

Bearbeite den Fall anhand der vorgegebenen Protokolle ohne Simulator. Der virtuelle Switch im Labor hat keinen physischen Uplink. Zwei virtuelle Maschinen in `VLAN 20` erreichen sich gegenseitig. Eine dritte verwendet dasselbe IPv4-Subnetz, hängt aber in `VLAN 30` und erreicht die anderen nicht. Im Labor gibt es kein Routing zwischen diesen VLANs.

Vergleiche den Anschluss der virtuellen Netzwerkkarte der dritten Maschine mit ihrer freigegebenen Zuweisung zu `VLAN 20`. Prüfe nach der genehmigten Korrektur den Verkehr zwischen den vorgesehenen Maschinen. Bestätige, dass ein getrenntes System in `VLAN 30` sie weiterhin nicht erreicht. Der Pfad auf demselben Host benötigt hier keinen physischen Uplink. [NIST-Leitfaden zur Segmentierung virtueller Netze](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Verbindungen zum Netzanbieter {#anbieter-links}

{{< youtube id="M2cJtZXJrpE" >}}

Provider-Links beziehen sich auf die verschiedenen Arten von Konnektivitätsoptionen, die von Dienstanbietern angeboten werden. Hier sind einige gängige Anbieterlinks:

### Satellit

**Satellitenverbindungen** nutzen Kommunikationssatelliten, um Daten über große Entfernungen zu übertragen. Sie werden häufig in abgelegenen Gebieten eingesetzt, in denen andere Verbindungsmöglichkeiten begrenzt sind.

### Internetzugang über die Telefonleitung (DSL) {#digital-subscriber-line-dsl}

**Digital Subscriber Line (DSL)** ist eine Technologie, die einen Hochgeschwindigkeits-Internetzugang über bestehende Telefonleitungen ermöglicht. Sie bietet schnellere Geschwindigkeiten als herkömmliche Wählverbindungen und ist sowohl im privaten als auch im geschäftlichen Umfeld weit verbreitet.

### Kabel

Das **Kabel**-Internet nutzt die gleichen Koaxialkabel, die auch für das Kabelfernsehen verwendet werden, um einen Hochgeschwindigkeits-Internetzugang zu ermöglichen. Es ist in Wohngebieten beliebt und bietet im Vergleich zu DSL höhere Geschwindigkeiten.

### Mietleitung

Eine **Mietleitung** ist eine dedizierte Punkt-zu-Punkt-Verbindung zwischen zwei Standorten. Sie bietet eine planbare Verbindung. Für vertraulichen Datenverkehr ist eine zusätzliche Verschlüsselung erforderlich.

### Optische Verbindungen im Stadtgebiet {#metro-optisch}

**Metro-optische** Netze nutzen die Glasfasertechnologie, um Hochgeschwindigkeitsverbindungen innerhalb eines Ballungsgebiets bereitzustellen. Sie bieten eine hohe Bandbreite und niedrige Latenzzeiten, ideal für datenintensive Anwendungen.

______

Zusammenfassend lässt sich sagen, dass das Verständnis der Netzwerkgrundlagen entscheidend für den Aufbau und die Wartung zuverlässiger und effizienter Netzwerkinfrastrukturen ist. Das **OSI-Modell** bietet einen Rahmen, um zu verstehen, wie Daten über verschiedene Netzwerkschichten übertragen und verarbeitet werden. Darüber hinaus hilft das Wissen über **Netztopologien** beim Entwurf von Netzwerken, die bestimmte Anforderungen an Skalierbarkeit, Fehlertoleranz und Kosteneffizienz erfüllen. Indem wir uns mit verschiedenen **Netzwerktypen**, **virtuellen Netzkonzepten** und **Provider-Links** vertraut machen, können wir bei der Einrichtung und Verwaltung von Netzen fundierte Entscheidungen treffen.

Referenzen:
- [Cisco-Referenz zum OSI-Modell](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Wie das Internet funktioniert, Stanford University](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Aktuelle Prüfungsziele für N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Prüfungsziele zu Topologie und Verkehrsrichtung

Im dreistufigen Campusnetz binden Zugangsswitches Endgeräte an. Verteilungsswitches bündeln Zugänge und setzen Richtlinien um. Der Kern transportiert Daten schnell. Ein zusammengefasster Kern vereint Verteilung und Kern. Bei Spine-Leaf verbindet sich jeder Leaf mit jedem Spine. So wird Ost-West-Verkehr zwischen Servern planbar. Nord-Süd-Verkehr verbindet Rechenzentrum und externe Netze. Bei Hub-and-Spoke läuft Zweigstellenverkehr über einen zentralen Knoten. Ein vermaschtes Netz bietet mehrere Wege, erhöht aber Verbindungs- und Verwaltungskosten. Vergleichen Sie im Diagramm Ausfallbereiche, Verkehrswege und Wachstumsbedarf.

### Eine Anfrage durch die Schichten verfolgen (Ziele 1.1 und 1.6)

PC-A fordert über R1 eine Seite von SRV1 an. Die Verkabelung bildet um jeden Zugangsswitch einen **Stern**. Die separate Leitung von R1 zu R2 ist eine direkte **Punkt-zu-Punkt-Verbindung**. Die lokale Serveranfrage braucht den Weg zu R2 nicht.

| Schicht | Erkennbare Merkmale |
|---|---|
| Bitübertragung und Sicherung | Die Signale übertragen einen Ethernet-Rahmen an die MAC-Adresse des Gateways. Die Rahmenprüfsequenz steht im **Schlussteil**. R1 erzeugt für das nächste Netz einen neuen Rahmen. |
| Vermittlung und Transport | Die Ziel-IP bleibt die von SRV1. TCP nutzt Ports und Sequenznummern. Der UDP-Kopf enthält Quellport, Zielport, Länge und Prüfsumme, aber keine Sequenznummer. |
| Sitzung, Darstellung und Anwendung | Sitzungsfortbestand, Textkodierung und HTTP-Antwort zeigen drei Funktionen. Eine funktionierende TCP-Verbindung allein belegt keine davon. |

**Diagnose prüfen.** Der Browser erhält eine HTTP-Erfolgsmeldung, zeigt aber unlesbare Zeichen. Vergleichen Sie zuerst angegebene und tatsächliche Textkodierung. Die OSI-Darstellungsschicht beschreibt diese Funktion auch dann, wenn die Anwendung selbst dekodiert.

**Zwei Beobachtungen unterscheiden (1.1).** Ein Switch meldet beim Empfang acht neue FCS-Fehler. Bei diesen Rahmen ist die Integritätsprüfung fehlgeschlagen. Vergleichen Sie die Zähler an beiden Enden und prüfen Sie die Verbindung, bevor Sie die Ursache bestimmen. Der vorliegende UDP-Header enthält Portnummern, Länge und Prüfsumme. Ein Feld für die Sequenznummer fehlt bei UDP grundsätzlich. Prüfen Sie gegebenenfalls die Metadaten der Anwendung zur Reihenfolge, bevor Sie auf eine vertauschte Nachrichtenfolge schließen.

## Nächste Schritte {#next-steps}

Lesen Sie als Nächstes [Kabel, Steckverbinder und IP-Adressierung (auf Englisch)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) und kehren Sie zum [Network+-Kurs](/network-plus-start/) zurück.

## Aufbauendes Labor, Station 02: OSI und moderne Netze

Ergänzen Sie die [gemeinsame Topologie](/network-plus-start/#aufbauendes-n10-009-labor) in einer isolierten Simulatorkopie. Speichern Sie `02-before` vor der ersten Änderung.

**Aufbauen und prüfen.** Belegen Sie anhand der Geräte in der Topologie, wie PDUs, MAC- und IP-Adressen und Kapselung zusammenwirken. Halten Sie für SD-WAN, VXLAN, automatische Bereitstellung, Zero Trust, SASE, SSE, Dual Stack, Tunnel und NAT64 jeweils Bedarf, Entwurf und erwarteten Nachweis fest.

### Fehler und Wiederherstellung

Unterbrechen Sie den Uplink SW1–R1. Vergleichen Sie Stern, Vollvermaschung und Teilvermaschung. Nehmen Sie den Uplink wieder in Betrieb und prüfen Sie die Anwendung.

### Abgabe und Bestehensgrenze

Reichen Sie **`02-networking-fundamentals-osi-model-topologies-network-types.md`** ein. Erfassen Sie Ziel, betroffene Knoten, Risiko, Rücknahme, Ausgangszustand, Fehler, Wiederherstellung und Bereinigung.

**Bestanden.** Die Abgabe behandelt alle Themen und belegt Diagnose, wiederhergestellten Dienst und Bereinigung.

[Vorherige Station (auf Englisch)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Nächste Station (auf Englisch)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### IP-Pfad und Webdienst getrennt prüfen

Senden Sie im **Simulationsmodus** eine einfache PDU von PC-A an SRV1 für eine ICMP-Echoanfrage. Bei noch unbekannter MAC-Adresse erscheint eventuell zuerst ARP. Vergleichen Sie die Eingangsdaten und Ausgangsdaten an R1. Die MAC-Adressen ändern sich, während `10.10.10.10` und `10.10.30.10` die IPv4-Endpunkte bleiben. R1 verringert die TTL.

Aktivieren Sie in einem weiteren Durchlauf HTTP auf SRV1 und öffnen Sie `http://10.10.30.10/` im Browser von PC-A. Filtern Sie nach TCP und HTTP. Erfassen Sie den TCP-Verbindungsaufbau, die HTTP-Anfrage und die geladene Seite. Das Echo belegt Erreichbarkeit auf IP-Ebene. Die geladene Seite belegt die Wiederherstellung des Webdiensts. [Cisco-Labor zur einfachen PDU](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Cisco-Labor zur HTTP-Simulation](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

### Ausfall in mehreren Topologien vergleichen (Ziel 1.6)

Zeichnen Sie PC-A, SW1, R1 und SRV1 und unterbrechen Sie den Uplink SW1–R1. Prüfen Sie IP-Erreichbarkeit und Seitenaufruf vor dem Fehler, währenddessen und danach. Der zweite Link zwischen SW1 und SW2 stellt kein separates Gateway bereit. Zeichnen Sie für Teil- und Vollvermaschung alternative Wege. Streichen Sie einen Link und anschließend den einzigen Router. Prüfen Sie jeweils, ob ein nutzbarer Pfad bleibt.

### Moderne Netze entwerfen (Ziel 1.8)

Bearbeiten Sie die folgenden Fälle auf Papier. Ordnen Sie die Anforderungen den Geräten der gemeinsamen Topologie zu. Die Simulatorkopie dient der Paketverfolgung und der Fehlerbehebung am Uplink.

| Anforderung | Entscheidung | Prüfnachweis |
|---|---|---|
| R2 nutzt Glasfaser und Mobilfunk für Sprache. | SD-WAN wählt den WAN-Pfad nach Verlustgrenze und Anwendungsrichtlinie. | Der Sprachpfad wechselt beim Überschreiten der Verlustgrenze. |
| Zwei Standorte verbinden ein Mandantensegment über ein geroutetes Netz. | VXLAN kapselt Mandantenrahmen. | Die Kennung stimmt auf beiden Seiten. Fremde Mandanten bleiben getrennt. |
| Ein Ersatz für SW2 soll die genehmigte Konfiguration erhalten. | Automatische Bereitstellung prüft die Geräteidentität. | Inventar und Anmeldung stimmen bei Gerät, Standort und Revision überein. |
| Ein entfernter Bediener braucht Lesezugriff. | Zero Trust prüft Identität, Gerät und Aktion. | Lesen ist erlaubt, Konfigurationsänderungen sind gesperrt. |
| Nutzer brauchen Webfilter und kontrollierten Zugriff, die Filiale zusätzlich WAN-Pfadwahl. | SSE liefert Sicherheitsdienste. SASE verknüpft sie mit der WAN-Anbindung. | Die Sicherheitsrichtlinie greift. Die Filiale belegt die Pfadwahl. |
| PC-A und SRV1 brauchen bei der Umstellung IPv4 und IPv6. | Dual Stack betreibt beide Protokolle parallel. | Der Dienst funktioniert in zwei getrennten Tests. |
| IPv6 muss ein IPv4-Netz queren. | Ein IPv6-über-IPv4-Tunnel verbindet passende Router. | Der Mitschnitt zeigt außen IPv4 und innen IPv6. |
| Ein reiner IPv6-Client braucht einen IPv4-Dienst über dessen Namen. | DNS64 bildet die IPv6-Antwort. NAT64 übersetzt den Datenfluss. | DNS-Antwort, IPv4-Datenfluss und Dienstantwort stimmen. |

Ein weiteres Beispiel finden Sie bei den [Cloud-Netzentscheidungen für eine Filiale (auf Englisch)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Prüfungsunterlagen

- [Prüfungsziele für CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktuelle Prüfungsziele für N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
