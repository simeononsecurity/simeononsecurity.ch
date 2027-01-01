---
title: "Absicherung Ihrer Webanwendungen mit OWASP ASVS"
date: 2023-04-03
lastmod: 2027-01-01
toc: true
draft: false
description: "Nutzen Sie OWASP ASVS, um Sicherheitsanforderungen, Tests und Verifizierungsnachweise für Webanwendungen zu strukturieren."
tags: ["Sicherheit von Webanwendungen", "OWASP", "ASVS", "Anwendungssicherheit", "Sicherheitsstandards", "Cybersicherheit", "Schwachstellenmanagement", "sichere Kodierung", "Penetrationstests", "Bedrohungsmodellierung", "Sicherheitskontrollen", "Sicherheitsbewertung", "automatisierte Sicherheitstests", "manuelle Sicherheitstests", "sicherer Softwareentwicklungszyklus", "bewährte Sicherheitsverfahren", "Datensicherheit", "Risikomanagement", "Regelkonformität", "Informationssicherheit"]
cover: "/img/cover/An_armored_shield_featuring_the_letters_ASVS_in_bold.webp"
coverAlt: "Ein gepanzertes Schild mit den fettgedruckten Buchstaben ASVS, hinter dem das Schild eine Webanwendung schützt"
coverCaption: ""
---

**Wie Sie Ihre Webanwendungen mit dem OWASP Application Security Verification Standard sichern**

______

## Einführung

Der **OWASP Application Security Verification Standard (ASVS)** ist ein umfassender Rahmen für die Sicherung von Webanwendungen. Er umreißt bewährte Sicherheitspraktiken und bietet einen klaren Fahrplan für Entwickler und Sicherheitsexperten, um sichere Webanwendungen zu erstellen und zu pflegen. Dieser Artikel führt Sie durch den Prozess der Implementierung des ASVS, um die Sicherheit Ihrer Anwendung zu erhöhen.

______

## Verständnis der OWASP ASVS

OWASP ASVS ist ein Gemeinschaftsprojekt, das einen Sicherheitsstandard für Webanwendungen definiert. Der Standard sieht **drei Prüfstufen** vor. Wählen Sie eine Stufe nach dem Risiko der Anwendung und legen Sie die Version für Ihre Prüfung fest. Die [Ausgabe OWASP ASVS 5.0.0](https://owasp.org/www-project-application-security-verification-standard/) erschien am 30. Mai 2025.

______

## Die drei Prüfstufen {#die-vier-verifizierungsstufen}

### Stufe 1: Opportunistisch

Diese Stufe bietet einen Grundschutz für Anwendungen mit niedrigem Risiko. Nutzen Sie **automatisierte Sicherheitstests**, um häufige Schwachstellen zu finden. Prüfen Sie auch die anwendbaren Anforderungen, die der Scanner nicht bewerten kann.

### Stufe 2: Standard

Stufe 2 deckt ein breites Spektrum an Anforderungen für die Anwendungssicherheit ab. Ergänzen Sie automatisierte Prüfungen durch **manuelle Sicherheitstests**, wenn Sie für eine Anforderung Code, Entwurf oder Konfiguration prüfen müssen.

### Stufe 3: Erweitert

Stufe 3 ergänzt **Anforderungen für ein hohes Sicherheitsniveau** bei Anwendungen mit erhöhtem Schutzbedarf. Wählen Sie passende Nachweise je Anforderung, etwa Codeprüfung, autorisierte Penetrationstests oder Bedrohungsmodellierung.

### Nachweise für Systeme mit hohem Risiko {#stufe-4-maximal}

Verarbeitet die Anwendung hochsensible Daten oder unterstützt sie kritische Infrastruktur, dokumentieren Sie die Prüfung der einschlägigen **Anforderungen der Stufe 3**. Erfassen Sie zusätzliche Prüfungen aus der Risikobewertung separat. Nennen Sie bei jedem Ergebnis Version und Anforderungskennung, etwa **`v5.0.0-1.2.5`**, damit Prüfer die richtige Ausgabe finden.

______

## Implementierung von OWASP ASVS in Ihrer Webanwendung

### Schritt 1: Bestimmen Sie das Risikoprofil Ihrer Anwendung

Identifizieren Sie die **Bedrohungen und Risiken**, die mit Ihrer Anwendung verbunden sind, um den angemessenen Grad der ASVS-Überprüfung zu bestimmen. Berücksichtigen Sie dabei Faktoren wie die Art der Daten, die Ihre Anwendung verarbeitet, die potenziellen Auswirkungen eines Sicherheitsverstoßes und etwaige gesetzliche Anforderungen.

### Schritt 2: Überprüfen Sie die ASVS-Anforderungen

Machen Sie sich mit den ASVS-Anforderungen für die gewählte Verifizierungsstufe vertraut. Das [ASVS-Repository auf GitHub](https://github.com/OWASP/ASVS) bietet detaillierte Informationen zu jeder Anforderung und den damit verbundenen Sicherheitskontrollen.

### Schritt 3: Integrieren Sie die Sicherheit in Ihren Entwicklungsprozess

Integrieren Sie bewährte Sicherheitspraktiken in Ihren gesamten Entwicklungszyklus, einschließlich Entwurf, Kodierung, Tests und Bereitstellung. Nutzen Sie Tools wie [OWASP ZAP](https://www.zaproxy.org/) für automatisierte Sicherheitstests und [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/), um Schwachstellen in Bibliotheken von Drittanbietern zu identifizieren.

### Schritt 4: Sicherheitsbewertungen durchführen

Führen Sie manuelle Sicherheitsbewertungen durch, z. B. Code-Reviews und Penetrationstests, um die Sicherheitskontrollen Ihrer Anwendung zu überprüfen. Arbeiten Sie mit Sicherheitsexperten zusammen oder beauftragen Sie ein externes Sicherheitsunternehmen, um eine gründliche Bewertung zu gewährleisten.

#### Schritt 5: Aufrechterhalten und Verbessern der Sicherheit

Überwachen und aktualisieren Sie kontinuierlich die Sicherheitslage Ihrer Anwendung. Überprüfen und aktualisieren Sie regelmäßig Ihre Sicherheitskontrollen, um neuen Bedrohungen und Schwachstellen zu begegnen.

______

## Schlussfolgerung

Der OWASP ASVS bietet einen robusten Rahmen für die Sicherung von Webanwendungen. Durch die Implementierung des ASVS können Sie Schwachstellen frühzeitig im Entwicklungszyklus erkennen und beheben und sicherstellen, dass Ihre Anwendung während ihrer gesamten Lebensdauer sicher ist. Wenn Sie die in diesem Artikel beschriebenen Schritte befolgen, können Sie die Sicherheit Ihrer Webanwendungen verbessern und die Daten Ihrer Benutzer schützen.

### Referenzen

- [OWASP ASVS auf GitHub](https://github.com/OWASP/ASVS)
- [OWASP ZAP](https://www.zaproxy.org/)
- [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/)
- [NIST Special Publication 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
