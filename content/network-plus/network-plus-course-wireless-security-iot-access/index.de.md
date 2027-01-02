---
title: "CompTIA Network+ N10-009: WLAN-Sicherheit und IoT-Zugriff"
date: 2023-07-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Übe für Network+ N10-009 mit WPA2, WPA3, PSK und 802.1X. Protokolliere einen Testfehler und belege die Wiederherstellung im Labor."
genre: ["CompTIA Network+", "N10-009", "Netzwerktechnik", "Zertifizierungskurs"]
tags: ["CompTIA Network+", "N10-009", "WLAN-Sicherheit", "Netzwerklabor", "Netzwerkfehlerbehebung", "Prüfungsvorbereitung"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Gezeichnetes Vorhängeschloss zum Schutz einer drahtlosen Netzwerkverbindung."
coverCaption: "WLANs absichern und IoT-Zugriffe begrenzen"
---

[Zurück zum Network+-Kurs](/network-plus-start)

WLANs verbinden Endgeräte und Geräte des Internets der Dinge (IoT) mit dem Netzwerk. **WLAN-Sicherheit** umfasst die Authentifizierung der Geräte, die Reichweite des Funksignals und die Trennung der erlaubten Zugriffe. Diese Lektion behandelt geeignete Schutzmaßnahmen für WLANs und IoT-Geräte.

## MAC-Filter einsetzen und Antennen platzieren

**MAC-Filter** erlauben oder verweigern Verbindungen anhand einer Adressliste. Die Liste hilft bei der Inventarisierung und bei einfachen Zugriffsregeln. Sichtbare MAC-Adressen lassen sich nachahmen. Setze für ein privates WLAN WPA3 oder WPA2 mit einer starken Passphrase ein. Nutze für verwaltete Benutzer die Enterprise-Authentifizierung. Plane die Antennenposition für die gewünschte Abdeckung und prüfe die Zugriffskontrolle separat. Siehe [Sicherheitshinweise der Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Plane die Antennenstandorte unter Berücksichtigung von Hindernissen und des gewünschten Abdeckungsbereichs. Miss das Signal am Rand dieses Bereichs und prüfe die Authentifizierung separat.

## Passende WLAN-Sendeleistung einstellen

Zu hohe Sendeleistung trägt das Signal über den vorgesehenen Bereich hinaus. Dadurch ist das WLAN auch von unerwünschten Standorten aus erreichbar. Eine zu niedrige Sendeleistung begrenzt die Abdeckung und kann die Verbindungsqualität verschlechtern.

Führe vor der Einstellung der Sendeleistung eine **Funkmessung vor Ort** durch und bestimme die benötigte Abdeckung. Nutze die Ergebnisse, um die Sendeleistung passend zur gewünschten Reichweite und zur Netzleistung einzustellen.

## WLAN-Clients und Gastnetz isolieren

Die Client-Isolation beschränkt die direkte Kommunikation zwischen Geräten am selben Access Point oder im selben Netzwerksegment. Sie verringert einige Angriffsmöglichkeiten zwischen Clients. Überprüfe, wo die Isolation greift und ob die Clients weiterhin gemeinsame Gateways oder andere Segmente erreichen.

Ein isoliertes Gastnetz bietet Besuchern Internetzugang und hält interne Ressourcen getrennt. Prüfe, welche Dienste für Gäste erreichbar sind, damit die erlaubte Internetverbindung keinen Zugriff auf das interne Netz eröffnet.

## Vorab geteilte Schlüssel und EAP verstehen

Ein **vorab geteilter Schlüssel** (PSK) ist ein gemeinsames Geheimnis für den Access Point und die WLAN-Clients. In privaten Netzen geben Benutzer dafür häufig dieselbe Passphrase ein. **EAP** bezeichnet das erweiterbare Authentifizierungsprotokoll für unterschiedliche Anmeldeverfahren.

EAP stellt ein Rahmenwerk für Authentifizierungsverfahren wie EAP-TLS, EAP-TTLS und PEAP bereit. Mit der passenden Methode und Konfiguration lassen sich einzelne Identitäten prüfen und Anmeldedaten besser schützen.

## Standortbezogene Zugangsregeln und Anmeldeportale {#geofencing-und-anmeldeportale-einordnen}

Beim Geofencing begrenzt eine virtuelle Grenze den zulässigen Standort von Geräten. Eine standortabhängige Richtlinie ist sinnvoll, wenn der Zugriff nur in einem bestimmten Bereich erlaubt sein soll.

Ein Anmeldeportal zeigt vor dem erweiterten Netzwerkzugriff eine Webseite für die Anmeldung, Bezahlung oder Zustimmung zu Nutzungsbedingungen an. Die bloße Zustimmung prüft keine Benutzeridentität und belegt keine Zugriffsberechtigung. Kombiniere das Portal mit passender WLAN-Authentifizierung, Segmentierung und Zugriffsgrenzen für Gäste.

## IoT-Geräte absichern und ihren Zugriff begrenzen

IoT-Geräte verfügen oft über wenige Ressourcen und nur begrenzte integrierte Schutzfunktionen. Der Netzwerkzugriff sollte auf den vorgesehenen Zweck des jeweiligen Geräts begrenzt sein.

Prüfe für jedes Gerät diese Schutzmaßnahmen:

1. **Eigene Zugangsdaten**: Verwende für jedes IoT-Gerät einen eigenen Benutzernamen und ein eigenes Passwort.
2. **Firmware-Updates**: Aktualisiere die Firmware regelmäßig, um bekannte Schwachstellen zu beheben.
3. **Netzwerksegmentierung**: Trenne IoT-Geräte von kritischen Ressourcen, um die Folgen einer Störung oder Kompromittierung zu begrenzen.
4. **Firewall-Regeln**: Erlaube in beiden Richtungen nur den für die Funktion des Geräts erforderlichen Datenverkehr.

Diese Maßnahmen begrenzen den Zugriff auf IoT-Geräte und die Reichweite eines Vorfalls in anderen Segmenten.

______

Prüfe **MAC-Filter**, Sendeleistung, Client-Isolation, Gastnetz und die eingesetzten Verfahren für PSK und EAP gemeinsam. Berücksichtige beim Geofencing und beim Anmeldeportal den tatsächlichen Schutzbedarf der Geräte. Halte die geltenden **gesetzlichen Vorschriften** ein, darunter in den USA die Vorgaben der **Federal Communications Commission (FCC)**.

Überprüfe die Einstellungen von WLAN und IoT-Geräten regelmäßig. Aktualisiere Geräte und Richtlinien, wenn sich die eingesetzte Technik oder die Anforderungen ändern.

## Quellen

- [NIST SP 800-48 Rev. 1 (zurückgezogen, historische Referenz)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [CompTIA-Network+-Zertifizierungsprüfung](https://www.comptia.org/certifications/network)

## Prüfungsziele zu WLAN-Bedrohungen und Zugriffen

Ein nachgeahmtes WLAN (Evil Twin) gibt sich als vertrauenswürdiges Netz aus, um Clients anzulocken. Ein unzulässiger Access Point ist mit der verwalteten Umgebung verbunden oder wird in deren Nähe betrieben. Ein Gastnetz trennt den Besucherzugriff von internen Ressourcen. Ein Anmeldeportal führt Nutzer durch den Zugriffsprozess. Verschlüsselung und Identitätsprüfung müssen separat vorgesehen sein. Lege für private Endgeräte nach dem BYOD-Prinzip fest, wie Geräte registriert werden, worauf sie zugreifen dürfen und wann ihre Berechtigungen entfallen. Beschränke die Routen und Dienste für IoT-Geräte auf deren Aufgabe.

Erkenne typische Angriffe an ihren Auswirkungen. Eine Überlastung der MAC-Tabelle eines Switches verändert die Weiterleitung. Bei ARP-Manipulationen ist die Zuordnung zwischen Schicht 3 und Schicht 2 falsch. DNS-Manipulationen führen zu einem veränderten Ergebnis der Namensauflösung. Beim Social Engineering wird eine Person zur Preisgabe von Zugangsdaten oder zur Freigabe einer Verbindung gedrängt. Gleiche die Hinweise aus Switch, DHCP, ARP, DNS, Authentifizierung und WLAN-Controller ab, bevor du eine Ursache festlegst. Segmentierung, authentifizierter Zugriff, geschützte Verwaltung und Alarmierung verringern die Angriffsfläche. Benenne für jede Maßnahme eine zuständige Person und einen Test.

### Vorfallmeldungen nach ihren Auswirkungen einordnen (Prüfungsziel 4.2)

Wähle anhand der fiktiven Meldungen eine Reaktion. Behandle jede vermutete Ursache als Hypothese, bis die Belege zusammenpassen.

| Meldung | Auswirkung und erste defensive Prüfung |
|---|---|
| Während eines Anstiegs der Anfragen antwortet der Dienst nicht mehr. | Ein **Denial of Service (DoS)** beeinträchtigt die Verfügbarkeit. Bei einem verteilten Angriff (DDoS) gibt es mehrere Quellen. Prüfe vorgelagerten Datenverkehr, Serverlast und erwartete Nachfrage, bevor du von einem Angriff ausgehst. |
| Mehrere Benutzer melden eine unerwartete Zertifikatswarnung nach dem WLAN-Beitritt. | Ein **Angriff auf dem Übertragungsweg** gefährdet Vertraulichkeit oder Integrität, wenn eine Zwischenstelle den Verkehr einsehen oder verändern kann. Beende die betroffenen Sitzungen. Vergleiche das erwartete Zertifikat, die verwalteten Access Points und freigegebene Proxy-Änderungen. |
| Ein Resolver liefert mehreren Clients eine unerwartete Adresse. | **DNS-Spoofing** liefert eine falsche Antwort. **Cache-Manipulation** hinterlässt falsche Daten im Cache und beeinflusst spätere Anfragen. Vergleiche vertrauenswürdige autoritative Einträge, Gültigkeitsdauern (TTL) und Resolver-Protokolle. |
| Auf eine täuschende Anmeldenachricht folgt ein Alarm am Endgerät. | **Phishing** drängt Personen zur Preisgabe von Informationen oder zur Freigabe einer Aktion. **Schadsoftware** führt unerwünschte Aktionen aus. Sichere die Nachricht und die Belege am Endgerät. Folge den Regeln zur Eindämmung und prüfe andere Geräte auf dieselben Symptome. |
| Ein Besucher folgt einem Mitarbeiter durch eine kontrollierte Tür, ohne einen Ausweis vorzuzeigen. | Durch **unbemerktes Mitgehen** wird die individuelle Zutrittskontrolle umgangen. Melde den Vorfall dem Sicherheitsdienst und sichere die Zutrittsprotokolle. |

### Zwei Fehler bei der IP-Adressvergabe unterscheiden (Prüfungsziel 4.2)

Ein **nicht autorisierter DHCP-Server** vergibt Adressen außerhalb der vorgesehenen Verwaltung. Ein Client kann eine funktionsfähige Adresse, aber ein unerwartetes Gateway oder einen anderen Resolver erhalten. Gleiche Quelle und Optionen der Zuweisung mit der Liste freigegebener DHCP-Server ab. Sichere die Belege und melde die Abweichung. Bei einem erschöpften Adresspool besitzt der berechtigte Server dagegen keine freie Adresse für neue Clients. Prüfe den Bestand verfügbarer Adressen, bevor du den Ausfall einem unzulässigen Dienst zuschreibst.

### Eine falsche Annahme zur Weiterleitung erkennen (Prüfungsziel 4.2)

Bei einer **Überlastung der MAC-Tabelle** kann ein Switch neue Zieladressen möglicherweise nicht mehr lernen. Unbekannter Unicast-Verkehr erreicht dann je nach Konfiguration weitere Anschlüsse desselben VLANs. **ARP-Manipulationen** führen dagegen zu einer falschen Nachbarzuordnung auf einem Endgerät. Vergleiche die Lernereignisse des Switches mit dem Gateway-Eintrag des betroffenen Geräts. Eine falsche Zuordnung kann zu fehlgeleitetem Verkehr oder einem Verbindungsverlust führen. Prüfe Protokolle über genehmigte Umschaltungen, bevor du den Vorfall eskalierst.

## Nächste Schritte

Lies als Nächstes [Erkennungs- und Präventionsverfahren (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) oder kehre zum [Network+-Kurs](/network-plus-start/) zurück.

## Stufenlabor 10: WLAN-Sicherheit

Diese Aufgabe erweitert die [gemeinsame Kurstopologie](/network-plus-start/#aufbauendes-n10-009-labor). Arbeite in einer isolierten Kopie der Simulation. Speichere den Ausgangszustand als `10-before`.

**Erstellen und überprüfen:** Erstelle eine Skizze, Konfiguration, Aufzeichnung, ein Protokoll, Ticket oder Testergebnis zu WPA2, WPA3, PSK, 802.1X, EAP-Zertifikaten, geschützten Frames, Gast- und IoT-Segmentierung, Isolation und Schlüsselwechsel. Beziehe jede Entscheidung auf R1, R2, SW1, SW2, AP1, SRV1 oder ein Endgerät in der gemeinsamen Topologie. Halte Soll- und Ist-Ergebnisse fest.

### Fehler setzen und Verbindung wiederherstellen

Verschiebe IOT1 in das Mitarbeiter-VLAN oder verwende einen schwachen Testschlüssel. Stelle die Segmentierung wieder her und entferne den Testschlüssel.

### Abgabe und Bestehenskriterium

Reiche **`10-network-plus-course-wireless-security-iot-access.md`** ein. Dokumentiere Zweck, betroffene Knoten, Risiko, Rücksetzverfahren sowie Belege für Ausgangszustand, Fehler, Wiederherstellung und Bereinigung.

**Bestanden:** Die Abgabe behandelt alle genannten Themen, belegt die Diagnose, weist die Wiederherstellung des benötigten Dienstes nach und dokumentiert die Bereinigung.

[Vorherige Aufgabe](/network-plus/network-plus-course-wireless-standards-technologies/) | [Nächste Aufgabe (auf Englisch)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Reproduzierbarer Ablauf und Ergebnisbeispiel

Verwende AP1 und AP2 für die Segmentierung mit WPA2-PSK. Prüfe die Verbindung von LAP1 zu SRV1 und von IOT1 zum benötigten DNS-Dienst. Sperre weitere Ziele für IOT1 über eine ACL auf R1 und dokumentiere einen erlaubten und einen blockierten Datenfluss. Mit den eingebauten Access Points in Packet Tracer lässt sich keine vollständige Enterprise-EAP-Zertifikatskette prüfen. Nutze den vorgegebenen Erwartungswert: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Kennzeichne den Eintrag als Beleg aus einem vorgegebenen Protokoll.

### Hauptquelle

- [CompTIA-Network+-Prüfungsziele für N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktuelle Prüfungsziele für N10-009, Version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
