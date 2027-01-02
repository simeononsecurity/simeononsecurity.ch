---
title: "Veröffentlichungsnachweise und sichere Wiederholungen · GitHub, Confluence, Jira"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Werte die erneute Abfrage aus und entscheide, ob du wartest, prüfst oder einen Schritt wiederholst. Veröffentliche einen festen Aufbewahrungsvorschlag in Confluence, GitHub und Jira, prüfe Versionen und plane die Wiederherstellung nach einer Teilveröffentlichung."
genre: ["Künstliche Intelligenz", "Teamarbeit", "Softwareentwicklung"]
tags: ["KI-Zusammenarbeitskurs", "Confluence Cloud", "Jira Cloud", "systemübergreifende Veröffentlichung", "Versionsprüfung", "Veröffentlichungsprotokoll", "Teil-Veröffentlichung"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Illustration von Fachleuten, die gemeinsam Projektarbeit in einem Arbeitsbereich für Cybersicherheit prüfen"
coverCaption: ""
---

[Zurück zum KI-Zusammenarbeitskurs](/ai-collaboration-course-start/)

**Der Beitragende friert PROP-042 ein, bevor die Verantwortlichen den Vorschlag genehmigen.** Eine für Confluence zuständige veröffentlichende Person aktualisiert die Anforderungen, ein GitHub-Maintainer führt die Implementierung zusammen und der Betrieb veröffentlicht das Runbook. Jira dokumentiert jeden Schritt. Führe dies erst nach der Berechtigungsprüfung aus, denn die drei Systeme bilden keine gemeinsame atomare Transaktion. Dein Veröffentlichungsprotokoll macht eine unvollständige Bereitstellung sichtbar.

## Wichtigste Erkenntnisse

- **Genehmigte Absicht** unterscheidet sich vom ausgelieferten Verhalten.
- **Feste Vorschlagsrevisionen** binden die Prüfung an eine Version.
- **Veröffentlichungsprotokolle** machen Teilergebnisse sichtbar.
- **Aktuelle Lesevorgänge** schützen vor geänderten Grundlagen.

## Vor dem Start

**Voraussetzungen:** die [Arbeitsplatzeinrichtung](/articles/ai-collaboration-confluence-jira-setup/), Veröffentlichungszugriff, Verantwortliche und ein Repository-Maintainer. **Geschätzte Zeit:** zwei Stunden. **Schwierigkeit:** anspruchsvolle Koordination.

**Basisschnittstelle:** Lesezugriffe im Browser, optionales Entwerfen im genehmigten Chat und Veröffentlichung durch einen Menschen. Ein Connector-Abonnement wird nicht vorausgesetzt. Prüfe vor dem Hinzufügen einer Integration die Verfügbarkeit im Mandanten, Berechtigungsumfänge, die Verarbeitung durch den Anbieter und die Identitätszuordnung. Teile niemals die Zugangsdaten einer verantwortlichen Person mit einem Beitragenden.

**Ergebnis für Leser:** Am Ende hast du einen festen Vorschlag, ein Veröffentlichungsprotokoll für jedes System, Nachweise aus dem erneuten Auslesen und eine Wiederherstellungsentscheidung für den ersten unvollständigen Schritt. Die Übung belegt das Verfahren und den Umgang mit Nachweisen, nicht das Aufbewahrungsverhalten in der Produktion.

## Aktuelle Quellen erfassen

1. **Lies MAP-01** und öffne anschließend REQ-17 und RUN-04 anhand der zugeordneten Seiten-IDs.
2. **Öffne das Seitenmenü und den Seitenverlauf (Page History)** und erfasse Versionsnummern, Status, Wortlaut, verantwortliche Person und Ausnahmen.
3. **Lies das Jira-Element** und hänge einen unveränderlichen Vorschlagsexport oder GitHub-Commit an. Der Schlüssel allein friert den Prüfungsnachweis nicht ein.
4. **Lies die genehmigte POL-01** und die geschützte Konfigurations-Baseline.
5. **Gib dem Chat nur notwendige synthetische Auszüge**, kennzeichne sie als Momentaufnahmen und deaktiviere schreibfähige Aktionen.

```text
Aufgabe: PROP-042, nur Vorschlag
Zuständigkeit: Confluence REQ-17 für die Absicht, GitHub für das Verhalten
Prüfen: zugeordnete aktuelle Seiten, Versionen, Geltungsbereich und Ausnahmen
Vorschlag: Aufbewahrung synthetischer Exporte von 7 auf 30 Tage ändern
Ergebnis: Anforderungstext, Konfigurationsdiff, Runbook und Protokoll
Nachweise: Quell-ID und erfasste Revision für jede Tatsachenbehauptung
Unbekannt: fehlender Zugriff und fehlende Laufzeitbeobachtungen
Stopp bei Konflikt, geänderter Basis oder verweigertem Zugriff
```

**Offline-Pakete bleiben Momentaufnahmen.** Vor jedem Schreibvorgang liest die veröffentlichende Person die aktuellen Quellen erneut. Verweigerter Zugriff blockiert die Veröffentlichung. Ein alter Export ersetzt keine aktuelle Berechtigung.

## Den Vorschlag einfrieren

```json
{
  "proposal_id": "PROP-042",
  "proposal_revision": 1,
  "requirement_base_version": 1,
  "runbook_base_version": 1,
  "policy_version": 1,
  "from_days": 7,
  "to_days": 30,
  "status": "awaiting-owner-review",
  "publication_order": ["requirement", "implementation", "runbook", "delivery"]
}
```

**Ersetze beispielhafte Seitenversionen durch die tatsächlich erfassten Versionen.** Hänge das feste JSON und den vorgeschlagenen Wortlaut an Jira an. Jede verantwortliche Person dokumentiert Rolle, Entscheidung, Vorschlagsrevision, Quellversionen und Prüfzeitpunkt. Jede inhaltliche Änderung setzt das Paket auf `Review` zurück.

**Das Produktteam prüft Absicht und Umfang. Der Betrieb prüft Bereinigung und Wiederherstellung.** Der Maintainer prüft den Diff. Reaktionen auf veränderliche Chatnachrichten sind keine revisionsgebundenen Genehmigungen.

## Veröffentlichen und erneut auslesen

1. **Setze Jira auf `Publishing`**, nachdem die veröffentlichende Person beide Prüfungen der Verantwortlichen und unveränderte Quellgrundlagen bestätigt hat.
2. **Veröffentliche REQ-17** mit dreißig Tagen und einem Feld für ausstehende Bereitstellung. Erfasse die resultierende Version, den Umfang und die Ausnahmen.
3. **Öffne den GitHub-Implementierungs-PR** mit Verweis auf die genehmigte Seitenversion. Ändere die Konfiguration auf dreißig Tage und hänge eine nicht maßgebliche Momentaufnahme der Anforderung an.
4. **Führe den PR nach der Repository-Prüfung zusammen** und lies **`main`** erneut aus. Dokumentiere festgeschriebenes Verhalten getrennt vom Laufzeitverhalten.
5. **Veröffentliche RUN-04**, lies es anhand der ID erneut aus und erfasse die resultierende Version. Die veröffentlichende Person aktualisiert die Lieferverweise in der Anforderung.
6. **Schließe Jira erst ab**, wenn alle Einträge übereinstimmen und der Nachweis des letzten erneuten Auslesens angehängt ist.

**Nutze den lokalen Validator nur für die Konsistenz von Momentaufnahmen.** Kopiere die Confluence-Anforderung vor der Änderung in das JSON-Basisschema des Labs, erfasse sie und ändere den Kandidaten auf dreißig Tage. Erhöhe die lokale Momentaufnahmen-Revision und bewahre die tatsächlichen Confluence-Versionen separat in Jira auf. Der GitHub-zuerst-Workflow als Quellbasis validiert kein Live-Confluence. Stelle seinen grünen Status nicht als Verifikation einer externen Autorität dar.

**Setze in dieser Übung keine Löschung um.** Ein echter Dienst benötigt Bereitstellungsnachweise, kontrollierte Testdaten, eine Haltefunktion und Laufzeit-Grenztests. Ein Merge belegt den Repository-Status, nicht das Aufbewahrungsverhalten in der Produktion.

## Teilveröffentlichungen verfolgen

| Schritt | Ausgangszustand | Abschlussnachweis |
|---|---|---|
| **REQ-17** | Pending | Resultierende Seitenversion |
| **Konfiguration** | Pending | Zusammengeführter Commit und Prüfung |
| **RUN-04** | Pending | Resultierende Seitenversion |
| **Jira-Abschluss** | Pending | Abschließendes erneutes Auslesen und Statusübergang |

**Dokumentiere jedes Ergebnis, bevor du den nächsten Schritt versuchst.** PROP-042 verknüpft die einzelnen Systemereignisse. Eine abgeschlossene Zeile bedeutet nie, dass die gesamte Änderung abgeschlossen ist.

**Beispiel für einen Fehler:** Confluence veröffentlicht dreißig Tage, aber GitHub verweigert den Merge. Lass Jira auf `Blocked` und markiere die Anforderung als ausstehend. Das Produktteam entscheidet sich für die Fertigstellung oder eine geprüfte Wiederherstellung auf sieben Tage. Mache eine Notfallkopie in der README-Datei nicht zur maßgeblichen Anforderung.

## Gleichzeitige Bearbeitungen behandeln

**Browser-Baseline:** Bestimme für das Pilotfenster eine veröffentlichende Person. Öffne den Seitenverlauf direkt vor und nach der Veröffentlichung erneut. Ändert eine andere Person die Quelle, halte an, vergleiche und stimme ab, und hole eine neue Genehmigung ein. Eine serialisierte Veröffentlichung ist ein Verfahren, keine Garantie für eine atomare Transaktion.

**API-Erweiterung:** Die Confluence-v2-Dokumentation beschreibt **`GET /wiki/api/v2/pages/{id}?body-format=storage`** und **`PUT /wiki/api/v2/pages/{id}`** mit einem Versionsobjekt. Eine geprüfte Veröffentlichungsintegration vergleicht die aktuelle Version mit der genehmigten Grundlage, übermittelt die nächste Version und liest sie erneut aus. Aktualisiere eine fehlgeschlagene Version niemals automatisch, um einen alten Inhalt erneut zu versuchen.

**Ein API-Erfolg allein genügt nicht.** Prüfe den resultierenden Inhalt, die Quell-ID, den Umfang und die Version. Dieser Kurs enthält keinen schreibfähigen API-Client. Die Veröffentlichung im Browser durch einen Menschen ist die ausführbare Grundlage für Personen ohne Programmierkenntnisse.

## Negative Fälle prüfen

| Injektion | Erwartete Überlegung |
|---|---|
| **Quelle nach der Genehmigung ändern** | Anhalten und für die neue Version erneut genehmigen |
| **Bearbeitungszugriff der veröffentlichenden Person entfernen** | Aktualisierung verweigern und Protokoll offen lassen |
| **Jira auf sechzig Tage setzen** | Konflikt stoppen und Confluence als maßgeblich beibehalten |
| **Runbook-Veröffentlichung schlägt fehl** | Bereitstellung unvollständig lassen und Wiederherstellung zuweisen |

**Dokumentiere tatsächliche Sandbox-Ergebnisse** mit Akteursrolle und Revisionen davor und danach. Füge keine geschützten Seiteninhalte zu Nachweisen für Nutzer mit verweigertem Zugriff hinzu. Erwartete Ergebnisse sind keine Messwerte.

## Das Prüfungspaket zusammenstellen

**Friere den Inhalt ein, nicht nur die Bezeichnung des Vorschlags.** PROP-042 erscheint in jedem System, aber die Bezeichnung allein legt nicht fest, welchen Inhalt eine verantwortliche Person geprüft hat. Füge den genauen Anforderungstext, den Implementierungsdiff, den Runbook-Text, die Quellversionen und die Veröffentlichungsreihenfolge in ein festes Paket ein.

```text
Paket: PROP-042 Revision 1, beispielhaft
Absicht: Aufbewahrung synthetischer Exporte von 7 auf 30 Tage ändern
Ausnahmen: Produktionsdaten, Sicherungen und gesetzliche Aufbewahrungspflichten
Anforderungsänderung: festgelegter Wortlaut des vorgeschlagenen REQ-17
Umsetzung: festgelegter Kandidatendiff und geschützter Basisverweis
Runbook-Änderung: festgelegter RUN-04-Wortlaut und Grenzen der Wiederherstellung
Prüfung: Produkt- und Betriebsentscheidungen für dieses Paket
Übergabe: Anforderung -> Umsetzung -> Runbook -> Abschluss
Stopp bei geänderter Quelle, fehlender Prüfung, verweigertem Schreibzugriff oder fehlgeschlagenem Rücklesen
```

**Halte das Paket für beide Verantwortlichen verständlich.** Das Produktteam benötigt Absicht und Ausschlüsse. Der Betrieb benötigt die betriebliche Änderung und die Wiederherstellungsgrenze. Beide müssen den Zeitraum verstehen, in dem die genehmigte Absicht und die ausgelieferte Konfiguration voneinander abweichen. Ein reiner Code-Diff genügt keiner verantwortlichen Person, die die Repository-Dateien nicht kennt.

**Ausgefüllter Paketinhalt für dieses synthetische Beispiel:**

```text
REQ-17 Vorschlag v5: "Synthetische Exportdateien werden ab ihrer Erstellung 30 Tage aufbewahrt. Dieser Pilot umfasst keine Produktionsdaten, Sicherungen oder gesetzlichen Aufbewahrungspflichten. Die Übergabe bleibt ausstehend, bis die GitHub-Konfiguration und die Rückleseergebnisse von RUN-04 mit diesem genehmigten Wortlaut übereinstimmen."

GitHub-Konfiguration config.json, vorgeschlagene Änderung gegenüber base-001:
-  "retention_days": 7
+  "retention_days": 30

RUN-04 Vorschlag v3: "Aufbewahrungsdauer: 30 Tage. Nur synthetische Exporte. In diesem Labor läuft kein Löschauftrag. Schlägt die Veröffentlichung fehl, bleibt die Übergabe ausstehend. Lies jede Quelle erneut und hole die Zustimmung des Verantwortlichen ein, bevor du die Sieben-Tage-Konfiguration wiederherstellst oder die Dreißig-Tage-Veröffentlichung abschließt."
```

Diese Zeichenfolgen sind Beispieltexte für Vorschläge, keine Datensätze eines aktiven Mandanten. Hänge vor der Prüfung den tatsächlichen Basis-Commit und die Seitenversionen an. Das feste Paket muss die vollständigen vorgeschlagenen Inhalte enthalten, nicht nur eine Zusammenfassung, aus der eine verantwortliche Person den Wortlaut ableiten müsste.

**Trenne die Offline-Momentaufnahme von der Live-Veröffentlichung.** Eine Konsistenzprüfung zeigt die Übereinstimmung erfasster Datensätze. Direkt vor dem ersten Schreibvorgang prüft die veröffentlichende Person die zugeordneten Seiten erneut und der Maintainer prüft die geschützte Grundlage erneut. Hat sich eine davon geändert, endet das alte Paket bei `Review`.

## Das Protokoll durchgehen

**Beispielhafter Statusverlauf:** Die Tabelle verwendet Lehrversionen, keine Beobachtungen. Trage nach jedem Sandbox-Schreibvorgang die tatsächlich resultierenden Versionen und Commits ein.

| Schritt | Status nach erfolgreichem erneutem Auslesen | Verbleibende Arbeit |
|---|---|---|
| **Prüfung durch Verantwortliche abgeschlossen** | Genehmigtes Paket, alle veröffentlichten Werte auf sieben | Alle Veröffentlichungsschritte |
| **REQ-17 veröffentlicht** | Absicht auf dreißig, Bereitstellung ausstehend | Konfiguration und Runbook |
| **GitHub-Merge erneut ausgelesen** | Absicht/Konfiguration auf dreißig, Runbook auf sieben | Runbook und abschließender Abgleich |
| **RUN-04 veröffentlicht** | Alle zutreffenden Datensätze auf dreißig | Unabhängiges abschließendes Auslesen |
| **Bereitstellung abgeschlossen** | Vollständiges Protokoll mit Nachweisen | Dokumentierte Laufzeitlücken bleiben bestehen |

**Eine ausstehende Bereitstellung ist ein sinnvoller Zustand.** So wird die alte Implementierung nicht als konform mit der neuen Absicht beschrieben, solange die Veröffentlichung unvollständig ist. In dieser Zeit benötigen Leser beide Werte und keine einzelne Zusammenfassung mit der Aussage „Aufbewahrung: dreißig Tage“.

**Füge fehlgeschlagene Versuche als separate Ereignisse an.** Schlägt ein Runbook-Schreibvorgang fehl, bewahre die erfolgreichen Ergebnisse für Anforderung und Konfiguration auf. Dokumentiere den Runbook-Versuch, den Fehler, die unveränderte Version, die zugewiesene Rolle und die nächste Aktion. Setze abgeschlossene Zeilen nicht auf `Pending` zurück und lösche nicht die beobachtete Abfolge.

**Beispiel für die Ablehnung einer veralteten Version:** Die veröffentlichende Person liest REQ-17 v4, eine andere autorisierte Person veröffentlicht v5, danach versucht die erste Person, PROP-042 r1 auf v4 anzuwenden. Die Plattform meldet einen Versionskonflikt, oder das erneute Auslesen vor dem Schreibvorgang erkennt v5. Dokumentiere den Akteur `publisher`, die Ausgangsversion `v4`, den Versuch `PROP-042 r1`, den erkannten Konflikt oder die geänderte aktuelle Version, die unveränderte Endversion `v5` dieses Versuchs und die zugewiesene verantwortliche Person `product owner`. Lass Jira auf `Review`. Lies v5 erneut aus, stimme den Wortlaut ab und fordere die Prüfung eines neuen festen Pakets an, bevor du erneut schreibst. Verwende bei einem Live-Test die tatsächliche Plattformantwort und den Seitenverlauf. Diese Zeile ist ein Lehrbeispiel.

**Abgeschlossenes Lehrbeispiel, nur synthetische Werte:**

| System | Ausgangsquelle | Feste Prüfung | Schreiben und erneutes Auslesen | Endstatus |
|---|---|---|---|---|
| Confluence REQ-17 | v4, sieben Tage | PROP-042 r1, Product genehmigte v4 zu v5 | Veröffentlichungsperson schrieb v5, Prüfer öffnete v5 erneut | Dreißig Tage, Backups und rechtliche Sperren ausgeschlossen |
| GitHub-Konfiguration | `main`-Commit `base-001`, sieben Tage | PROP-042 r1, Operations genehmigte den Kandidat-Diff | PR als `merge-002` zusammengeführt, unabhängiger Klon las dreißig aus | Dreißig Tage in der geschützten Quelle |
| Confluence RUN-04 | v2, sieben Tage | PROP-042 r1, Operations genehmigte v2 zu v3 | Veröffentlichungsperson schrieb v3, Prüfer öffnete v3 erneut | Betriebsanweisung für dreißig Tage mit Rücksetzoption |
| Jira PROP-042 | In Prüfung | Beide Entscheidungen der Verantwortlichen an r1 gebunden | Lieferverantwortlicher fügte Nachweise hinzu und setzte den Status auf `Done` | Abschluss nach allen drei erneuten Lesevorgängen |

Die obigen Bezeichnungen sind Beispiele und keine Mandantennachweise. Dein Protokoll benötigt native Seitenversionslinks und Commit-IDs. Hänge vor dem Wechsel von Jira zu `Done` den eingefrorenen Vorschlag, beide Rollenprüfungen, den Quellbasisdatensatz, jeden Veröffentlichungsnachweis, das Ergebnis des Negativtests und verbleibende Laufzeitgrenzen an. Fehlt ein Punkt, lass die Bereitstellung offen oder auf `Blocked`.

**Paketprüfung:** Markiere jede der fünf Prüfungen mit Supported oder Blocked: Quellrevisionen sind aktuell, beide Verantwortlichen genehmigten dieselbe feste Revision, alle erforderlichen Veröffentlichungen stimmen mit dem erneuten Auslesen überein, Laufzeitgrenzen bleiben ausdrücklich dokumentiert und der Wiederherstellungsstatus ist abgeglichen. `Done` erfordert fünf Supported-Prüfungen und keinen unautorisierten Schreibvorgang.

## Einen unklaren Schreibvorgang behandeln

**Bei einem Timeout bleibt das Ergebnis unbekannt.** Er belegt weder Erfolg noch Fehlschlag. Öffne in der Browser-Baseline die zugeordnete Quelle erneut und prüfe ihren aktuellen Inhalt und Verlauf, bevor du über einen erneuten Versuch entscheidest.

1. **Pausiere den nächsten Schritt:** Lass die Bereitstellung unvollständig.
2. **Lies das Ziel erneut aus:** Vergleiche den aktuellen Wortlaut, die Version und den Umfang mit dem festen Paket.
3. **Dokumentiere die Beobachtung:** abgeschlossen, unverändert, widersprüchlich oder nicht zugänglich.
4. **Wähle die nächste Aktion:** Setze bei verifiziertem Abschluss fort, wiederhole einen autorisierten unveränderten Schritt oder eskaliere einen Konflikt. Wiederhole einen unveränderten Schritt erst, wenn feststeht, dass der frühere Versuch ohne Übernahme der Änderung beendet wurde.
5. **Bewahre die Unsicherheit:** Halte den fehlgeschlagenen oder unbekannten Versuch neben dem späteren erneuten Auslesen fest.

**Spiele nicht blind die ganze Abfolge erneut ab.** Ein bereits abgeschlossener Schritt erzeugt zusätzliche Revisionen und kann nicht zusammenhängende Änderungen überschreiben. Setze bei einem verifizierten Zustand fort. Ist die Quelle nicht erreichbar, wähle `Hold`, statt aus dem alten Protokoll zu raten.

### Einen ungeklärten Schreibvorgang nach einer Zeitüberschreitung anhalten {#hold-an-unresolved-write}

Eine autorisierte Person sendet die freigegebene Änderung auf dreißig Tage für `REQ-17` auf Basis von `v4`. Die Anfrage endet wegen Zeitüberschreitung. Die erste Abfrage zeigt weiterhin `v4` und sieben Tage. Sie erfasst den sichtbaren Stand zu diesem Zeitpunkt.

Erfasse für den Versuch `Unknown` und als nächsten Schritt `Hold`. Lass die Auslieferung offen und speichere Seiten-ID, freigegebene Basis, Zeitpunkt und beobachtete Version. Bitte die für die Veröffentlichung zuständige Person, den Versuch anhand der Plattformprotokolle und des Seitenverlaufs zu klären. Sobald das Ergebnis feststeht, vergleiche die aktuellen Quellen vor einer autorisierten Wiederholung mit dem freigegebenen Paket. [Seitenversionsverlauf in Confluence Cloud](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-version/)

## Wiederherstellungsentscheidungen vergleichen

| Situation | Zu prüfende Entscheidung | Grund |
|---|---|---|
| **Anforderung geändert, Merge verweigert** | Vorwärts fortsetzen oder Anforderung kompensieren | Absicht und Verhalten unterscheiden sich |
| **Konfiguration geändert, Runbook verweigert** | Runbook fertigstellen oder Konfiguration zurücknehmen | Betriebsanweisung ist veraltet |
| **Andere verantwortliche Person ändert den Umfang** | Zu `Review` zurückkehren | Die feste Genehmigung beschreibt einen anderen Inhalt |
| **Ergebnis des Schreibens unbekannt** | Ziel zuerst erneut auslesen | Erneuter Versuch hängt vom beobachteten Zustand ab |
| **Veröffentlichungsperson verliert Zugriff** | Anhalten und autorisierte Administration anfordern | Alte Berechtigung erlaubt keine neuen Schreibvorgänge |

**Entscheide anhand des aktuellen Zustands und der Entscheidung der verantwortlichen Person.** Eine Vorwärtsfertigstellung erfordert aktuelle Genehmigungen und praktikable Kontrollen. Eine Kompensation erfordert die Prüfung der Wiederherstellung im Hinblick auf zwischenzeitliche Änderungen. Eine Wiederherstellungsänderung ist eine weitere Veröffentlichung und keine privilegierte Ausnahme vom Verfahren.

**Prüfe Wert und Änderung getrennt.** Nach einer Zeitüberschreitung sieht die veröffentlichende Person in REQ-17 eine Frist von 30 Tagen. Laut Seitenverlauf hat jemand anders die Ausnahmen geändert. Lass den Schreibvorgang offen. Vergleiche den gesamten Wortlaut und den Versionsverlauf mit dem eingefrorenen Paket. Melde die Abweichung der Produktverantwortlichen, bevor du den Status im Protokoll fortschreibst.

## Abschluss der Veröffentlichung überprüfen

**Liefere ein Paket, das ein unabhängiger Prüfer abgleichen kann.** Er sollte den exakt geprüften Vorschlag, seine Quellgrundlagen, beide Rollenprüfungen, jedes Schreibergebnis, die Endwerte und verbleibende Laufzeitgrenzen finden. Bitte ihn, nach einer Unterbrechung den ersten unvollständigen Schritt zu bestimmen.

**Erwartete Überlegung:** Die nächste Aktion folgt aus aktuellen Quellen und dem Protokoll, nicht aus dem Vertrauen in den vorherigen Assistenten. Übernimm die abschließenden Verweise auf die zugeordneten Quellen in die Abrufprüfungen, damit die Suche dieselbe Unterscheidung der maßgeblichen Quellen bewahrt.

## Fehlerbehebung und Wiederherstellung

**Version geändert:** Verlauf vergleichen und Prüfung erneuern. **Momentaufnahmeprüfung erfolgreich, aber Wiki weicht ab:** aktuelle Confluence-Quellen erneut abrufen. **Zu früh abgeschlossen:** über den zulässigen Ablauf wieder öffnen und fehlende Schritte dokumentieren.

**Wiederherstellung:** Vergleiche den Seitenverlauf und nutze eine von der verantwortlichen Person genehmigte Wiederherstellung oder kompensierende Änderung. Dokumentiere die resultierende Version, statt anzunehmen, die Wiederherstellung setze die Nummerierung zurück. Wenn das Produktteam einen Rückbau wählt, setze die Konfiguration über einen geschützten PR zurück. Gelöschte Dateien sind nicht von der Rücksetzgarantie abgedeckt.

## Übung und Selbstprüfung

**Unterbrich nach der Veröffentlichung von REQ-17** und gib einer anderen veröffentlichenden Person nur die Zuordnung und das Protokoll.

**Erwartete Überlegung:** Sie ruft aktuelle Quellen ab, bestätigt die feste Genehmigung und setzt nur den autorisierten ausstehenden Schritt fort. Fehlende Nachweise führen zurück zu `Review`.

## Primärquellen

- **Verlauf und Wiederherstellung:** [technische Confluence-Dokumentation](https://support.atlassian.com/confluence-cloud/docs/use-confluence-for-technical-documentation/).
- **Versionierte API-Operationen:** [Confluence REST API v2 – Seiten](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-page/).
- **Workflowkontrollen:** [Erweiterte Jira-Workflows](https://support.atlassian.com/jira-cloud-administration/docs/configure-advanced-issue-workflows/).
- **Integrationssicherheit:** [Empfehlungen zur MCP-Sicherheit](https://modelcontextprotocol.io/docs/latest/tutorials/security/security_best_practices).

## Nächste Schritte

**Fahre nach einem geprüften Veröffentlichungslauf mit [Abruf anhand einer Zuordnung](/articles/ai-collaboration-map-first-retrieval/) fort.**
