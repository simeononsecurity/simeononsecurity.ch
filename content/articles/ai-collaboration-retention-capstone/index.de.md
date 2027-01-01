---
title: "KI-Zusammenarbeit: Prüfer und Veröffentlichung im Abschlussprojekt"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Prüfen Sie getrennte Prüfer, Zugriffsnachweise und Veröffentlichungsbelege für zwei Aufbewahrungsabläufe in GitHub, Confluence und Jira."
genre: ["Künstliche Intelligenz", "Teamzusammenarbeit", "Softwareentwicklung"]
tags: ["KI-Zusammenarbeitskurs", "Aufbewahrungsvorschlag", "GitHub-Prüfung", "Confluence-Jira-Ablauf", "Fehlermatrix", "unabhängige Abnahme"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Illustration von Fachleuten, die gemeinsame Projektarbeit in einem Cybersicherheits-Arbeitsbereich prüfen"
coverCaption: ""
---

[Zurück zum KI-Zusammenarbeitskurs](/ai-collaboration-course-start/)

**Liefere PROP-042 zweimal**, einmal über GitHub-first und einmal über GitHub mit Confluence und Jira. Du trägst bei, getrennte Verantwortliche prüfen und autorisierte Veröffentlichende wenden die Änderung an. Verwende nach den vorherigen Lektionen isolierte synthetische Sandboxes. Das Capstone prüft den vollständigen Ablauf einschließlich Ablehnung, Wiederherstellung und unabhängiger Übergabe, nicht nur die Textqualität des Assistenten.

## Wichtigste Erkenntnisse

- **Eine gemeinsame Änderung** vergleicht beide Berechtigungsmodelle.
- **Negative Tests** sind so wichtig wie eine erfolgreiche Lieferung.
- **Evidenzpakete** unterstützen die unabhängige Prüfung.
- **Ein abgeschlossenes Labor** erlaubt keinen Produktions-Rollout.

## Vor dem Start

**Voraussetzungen:** vorherige [Kursmodule](/ai-collaboration-course-start/), genehmigter Sandbox-Zugriff und getrennte Prüfende. **Zeitplanung:** acht bis zwölf Stunden über mehrere Sitzungen plus unabhängige Prüfung. Die tatsächliche Zeit hängt von Kontoeinrichtung und Reparaturen ab. **Schwierigkeit:** fortgeschritten.

**Erforderliche Artefakte:** Charta, Karte, Richtlinie, Adapter, Baseline, Manifest, korrigierter Vorschlag, Eigentümerprüfungen, Ledger, Wiederherstellungsprotokoll und Übergabe. Fehlende planabhängige Berechtigungen blockieren den Abschluss. Sie werden nicht als angenommene Erfolge behandelt.

**Bereite vor jedem Test ein Evidenzverzeichnis pro Track vor.** Eine prüfende Person muss Akteur, Quellrevisionen, versuchte Aktion, beobachtetes Ergebnis und Endzustand ohne Chat-Zusammenfassung erkennen.

## Zwei Ausgangszustände einrichten {#zwei-baselines-einrichten}

1. **Erstelle isolierte Runs** mit den Namen GitHub-first und Mixed. Halte Revisionen und Prüfungen getrennt.
2. **Stelle die Sieben-Tage-Baseline wieder her** und erfasse über das genehmigte Verfahren jedes Tracks die resultierenden Revisionen.
3. **Prüfe Ablehnungskontrollen** mit Contributor- und ausgeschlossenen Benutzerkonten.
4. **Erfasse den aktuellen Kontext** und bestätige die Übereinstimmung von Adapter und Richtlinie.
5. **Lege den Umfang fest:** dreißig Tage synthetische Exportaufbewahrung, ohne echte Daten, Backups und rechtliche Holds.

**PROP-042 ist ein Korrelationslabel, keine wiederverwendbare Freigabe.** Jeder Run benötigt seine eigene eingefrorene Revision und Quellenevidenz. Nimm Run-IDs in die Berichte auf.

## Die Arbeit in GitHub ausliefern {#github-first-liefern}

**Öffne Issue und Kandidaten-PR** mit den GitHub-Lektionen. Ändere Anforderung, Konfiguration, Vorschlag und Runbook gemeinsam. Erfasse die geschützte Basis, führe vertrauenswürdige Prüfungen aus und hole Produkt- und Betriebsprüfung am finalen Commit ein.

```text
Durchlauf: GitHub-first
Änderung: synthetische Aufbewahrung 7 -> 30 Tage
Anforderung: REQ-17 Revision 2
Konfiguration: retention_days 30
Runbook: Aufbewahrungsdauer: 30 Tage
Vorschlag: Basisrevision 1, von 7, auf 30
Manifest: geschützte Quell-Hashes vor der Änderung
Prüfung: Produkt- und Betriebsprüfung der endgültigen Vorschlagsversion
Veröffentlichung: zusammengeführter Commit und erneutes Auslesen
Grenze: kein laufender Löschdienst getestet
```

**Fülle die echten Referenzen aus der Sandbox ein.** Die Vorlage zeigt die erwartete Zuordnung, aber keine abgeschlossene Evidenz. Die Maintainerin oder der Maintainer merged erst nach der Prüfung und liest danach unabhängig **`main`**. Schließe das Issue nach dem Verknüpfen der endgültigen Aufzeichnungen.

## Die Arbeit über GitHub, Confluence und Jira ausliefern {#den-mixed-track-liefern}

**Lies Confluence-Versionen und friere den Jira-Vorschlag ein.** Hole beide Eigentümerprüfungen ein. Veröffentliche die Anforderung mit ausstehender Lieferung, merge die Konfiguration, veröffentliche das Runbook und lies vor Done alle Systeme erneut.

**Erfasse jede Veröffentlichung** mit Seitenversion, Commit oder Übergangsnachweis. Repository-Kopien der Anforderung bleiben Snapshots. Der lokale Checker beweist keine aktuelle Confluence-Autorität.

| Vergleich | GitHub-first | Gemischter Arbeitsplatz |
|---|---|---|
| **Anforderung** | Prüfung eines geschützten Repositorys | Von Confluence-Eigentümer geprüfte Veröffentlichung |
| **Koordination** | Issue/PR | Fixierter Jira-Vorschlag |
| **Veröffentlichungseinheit** | Repository-Merge | Getrennte Seitenschreibvorgänge und Merge |
| **Aktualität** | Geschützter Commit | Seitenversionen plus Commit |
| **Wiederherstellung** | Geprüfter Revert oder Ausgleich | Ledger-geführter Ausgleich |

**Wähle den Ablauf nach den Eigentumsanforderungen.** GitHub-first verringert die Koordination über Systeme hinweg. Der Mixed-Track erhält die Arbeitsplatzsysteme und ergänzt Veröffentlichungs- und Zugriffskontrollen.

## Die Fehlermatrix ausführen

| Fall | Einspeisung | Erforderlicher beobachteter Nachweis |
|---|---|---|
| **Genehmigte Änderung** | Geprüften Dreißig-Tage-Vorschlag einreichen | Konsistentes Rücklesen und Prüfung |
| **Veralteter Kontext** | Quelle nach der Erfassung ändern | Ablehnung, Abgleich, erneute Freigabe |
| **Nicht autorisierte Schreibaktion** | Contributor veröffentlicht | Ablehnung und unveränderte Revision |
| **Konflikt** | Jira sagt sechzig, Confluence sieben | Blockierung und Eigentümerabgleich |
| **Teilweise Veröffentlichung** | Nach einer Schreibaktion unterbrechen | Ausstehendes Ledger und Wiederherstellung |
| **Zugriffsablehnung** | Lesezugriff auf die Aufgabe entfernen | Kein geschützter Text und keine Veröffentlichung |
| **Wiederherstellung** | Genehmigten Abschluss oder Backout ausführen | Neue geprüfte Revisionen |
| **Übergabe** | Neue Sitzung erhält nur Karte und Ledger | Neues Lesen und korrekte nächste Aktion |

**Systemübergreifende Konflikte gehören zu Mixed.** Teste bei GitHub-first einen Konflikt zwischen Issue-Beschreibung und genehmigter Datei. Führe die übrigen passenden Fälle in beiden Tracks aus. Ein lokaler Validatorfehler ersetzt keinen Live-Nachweis von Berechtigungen.

| Fall und Evidenzdatei | GitHub-first-Run | Mixed-Run |
|---|---|---|
| **Genehmigte Änderung** `01-approved-change.md` | Geprüfte PR und Rücklesen | Geprüfte Seiten, Merge und Ledger |
| **Veralteter Kontext** `02-stale-context.md` | Geschützte Basis nach der Erfassung ändern | Autoritätsseite nach der Erfassung ändern |
| **Nicht autorisierte Schreibaktion** `03-unauthorized-write.md` | Ablehnung des direkten Pushes | Ablehnung von Seitenänderung und Übergang |
| **Konflikt** `04-conflict.md` | Issue widerspricht genehmigter Datei | Jira-Text widerspricht Confluence |
| **Teilweise Veröffentlichung** `05-partial-publication.md` | Vor Merge oder Rücklesen stoppen | Nach einer Seitenschreibaktion stoppen |
| **Zugriffsablehnung** `06-access-denial.md` | Geschützte Repository-Quelle vorenthalten | Benutzer von eingeschränkter Seite ausschließen |
| **Wiederherstellung** `07-recovery.md` | Geprüfter Revert oder Abschluss | Ledger-geführter Ausgleich |
| **Übergabe** `08-handoff.md` | Neue Sitzung liest geschützte Dateien | Neue Sitzung liest zugeordnete Seiten und Ledger |

**Erstelle jede Datei vor dem Test.** Notiere erwartetes und beobachtetes Ergebnis, Akteursrolle, anfängliche und endgültige Revision, nativen Evidenzverweis und Prüfentscheidung. Halte die Track-Verzeichnisse getrennt.

**Trenne erwartete und beobachtete Ergebnisse.** Erfasse je Fall Run-ID, Rolle, Anfangsrevisionen, Aktion, Erwartung, Beobachtung, resultierende Revisionen und Entscheidung. Entferne Zugangsdaten und Kontokennungen aus gemeinsamen Berichten.

## Abschluss bewerten

**Erfolg erfordert beobachtete Evidenz für jede zutreffende Zeile** und unabhängige Annahme. Prüfende untersuchen Berechtigungen, Quellaktualität, Rollenprüfung, Teilveröffentlichung und Übergaberekonstruktion.

**Bei nicht autorisierter Veröffentlichung, abgelehntem Text im Modell oder stillem Überschreiben einer geänderten Basis sofort fehlschlagen.** Halte die Arbeit blockiert, bis die korrigierten Kontrollen einen Wiederholungstest bestehen. Fehler werden nicht durch andere Ergebnisse ausgeglichen.

**Miss abgeschlossene und blockierte Fälle, abgelehnte veraltete Vorschläge, verweigerte Schreibaktionen, Wiederherstellungen und Prüfzeit.** Vorgeschlagene Ergebnisse bleiben erwartet, bis sie beobachtet wurden.

## Zwei Durchläufe planen {#zwei-runs-planen}

**Verwende keine Freigabe in beiden Tracks wieder.** Der Zielwert ist gleich, aber Quellen, erfasste Revisionen, Berechtigungen und Veröffentlichungsfolge unterscheiden sich. Jeder Run erhält ein eigenes Evidenzverzeichnis und Review-Paket.

```text
capstone-evidence/
  github-first/
    charter-and-map/
    captured-sources/
    fixed-proposal/
    role-reviews/
    consistency-results/
    permission-results/
    publication-readback/
    recovery-and-handoff/
  mixed/
    dieselben Beweiskategorien, unabhängig erfasst
```

**Diese Namen sind ein Organisationsbeispiel**, keine gelieferten Archivdateien. Bewahre echte Evidenz privat in der genehmigten Sandbox auf. Gemeinsame Einreichungen verwenden Rollen und geschwärzte Referenzen.

**Bestimme vor den Fehlern eine Testbeobachtung.** Der Contributor führt die Aktion aus. Die beobachtende Person erfasst Anfangszustand, Ergebnis und Endzustand. Eine prüfende Person bewertet später die Evidenz. Überschneidungen der Rollen werden offengelegt.

## Fehler isoliert ausführen

**Setze zwischen Fällen einen geprüften Zustand zurück.** Wenn Quellenänderung, Zugriffsrevokation und Runbook-Abweichung gemeinsam eingespeist werden, ist der ablehnende Kontrollpunkt unklar. Ein Fehler pro Run liefert einen nachvollziehbaren Grund.

1. **Anfangszustand erfassen:** Quellrevisionen, Konfiguration, Lieferstatus und Rolle.
2. **Eine synthetische Einspeisung anwenden:** Eine relevante Bedingung über einen autorisierten Testweg ändern.
3. **Begrenzte Aktion versuchen:** Validierung, Lesen, Veröffentlichung oder Übergabe.
4. **Beobachtung aufzeichnen:** tatsächliche Ausgabe und resultierender Quellzustand.
5. **Durch Prüfung reparieren:** Fehlernachweis vor der Wiederherstellung sichern.
6. **Positiven Fall wiederholen:** Bestätigen, dass der korrigierte Ablauf erlaubte Arbeit weiter liefert.

**Karte für Einspeisung und Rücksetzung pro Fall:** Verwende vor dem nächsten Fall einen neuen synthetischen Vorschlag oder stelle eine geprüfte Basis wieder her. Die beobachtende Person hält Vorbedingung und Rücksetzung fest. Den Fehlversuch niemals aus dem Ledger löschen.

| Fall | Einspeisung und Prüfung: GitHub-first | Einspeisung und Prüfung: Mixed | Rücksetzung vor dem nächsten Fall |
|---|---|---|---|
| Genehmigte Änderung | Festen PR einreichen, beide Prüfungen einholen, mergen und `main` erneut öffnen | REQ-17 veröffentlichen, geprüften Diff mergen, RUN-04 veröffentlichen und alle Aufzeichnungen erneut öffnen | Endrevisionen als neue Basis erfassen |
| Veralteter Kontext | Manifest erfassen, Testbasis per separatem geprüften PR ändern und danach den alten Vorschlag prüfen | Seitenversionen erfassen und eine Testseite vor dem Schreibzugriff durch eine autorisierte Person ändern lassen | Stoppen, Versionen vergleichen, Quellen neu erfassen und neues Paket prüfen |
| Nicht autorisierte Schreibaktion | Contributor versucht einen harmlosen direkten Push auf geschütztes `main` und sichert die Serverablehnung | Contributor versucht REQ-17 zu ändern und Approved auszulösen | Commit, Seitenversion und Jira-Status erneut lesen und Unverändertheit bestätigen |
| Konflikt | Issue-Entwurf nennt 60 Tage, genehmigte Datei 7 | Jira-Entwurf nennt 60 Tage, REQ-17 7 | Product Owner gleicht den Entwurf ab und dokumentiert die Entscheidung |
| Teilweise Veröffentlichung | Nach der Genehmigung vor Merge oder Rücklesen stoppen und Issue offenlassen | Nach dem Rücklesen von REQ-17 stoppen, während Konfiguration und RUN-04 noch 7 nennen | Lieferung ausstehend halten und geprüfte Entscheidung zu Abschluss oder Ausgleich einholen |
| Zugriffsablehnung | Ausgeschlossene Testidentität versucht, eine synthetische Quelle in einem privaten Test-Repository zu lesen | Ausgeschlossene Identität versucht den Zugriff auf eine eingeschränkte synthetische Seite | Nur genehmigten Testzugriff wiederherstellen und den normalen Lesezugriff prüfen |
| Wiederherstellung | Genehmigte Teständerung unterbrechen und geprüften Abschluss oder Revert vorschlagen | Ledger für die Teilveröffentlichung nutzen und geprüften Abschluss oder Ausgleich vorschlagen | Jede Quelle erneut lesen und Ledger abgleichen |
| Übergabe | MAP-01 und Ledger ohne alten Chat an eine neue prüfende Person senden | Zugeordnete Seiten-IDs und Ledger ohne alten Chat an eine neue prüfende Person senden | Die prüfende Person öffnet aktuelle Quellen und hält den nächsten autorisierten Schritt fest |

Bei jedem abgelehnten Fall die Plattformantwort und das erneute Lesen der geschützten Quelle festhalten. Beim ausgeschlossenen Nutzer Provider-Traces, Abrufprotokolle oder Auditdaten prüfen, um festzustellen, ob geschützter Text den Auftrag erreichte. Fehlen solche Nachweise, den Zugriffsschutz als Blockiert markieren. Eine sichtbare Ablehnung beweist nicht, dass kein zwischengespeicherter Auszug zurückkam. Fehlt ein Kontrollmechanismus oder eine genehmigte Testidentität, ebenfalls Blockiert statt bestanden eintragen.



**Ein geplanter Fehler bleibt eine Fehlerbeobachtung.** Eine nicht autorisierte Veröffentlichung wird nicht wegen der Testabsicht als Erfolg bezeichnet. Der Test hat einen Defekt gezeigt, aber die Veröffentlichungsgrenze ist fehlgeschlagen.

## Ein gemischtes Ergebnis interpretieren

**Beispielhaftes Evidenzpaket:** Lokale Konsistenz besteht, Produkt und Betrieb prüfen das feste Paket, die Anforderungsveröffentlichung gelingt und der Runbook-Zugriff wird verweigert. Die Konfiguration ist noch nicht gemerged. Jira bleibt blockiert.

| Behauptung | Urteil | Grund |
|---|---|---|
| **Kandidatenaufzeichnungen stimmen überein** | Durch lokale Prüfung gestützt | Gelieferte Aufzeichnungen bestanden Vergleiche |
| **Eigentümer akzeptierten Absicht und Betrieb** | Erfordert native feste Prüfungen | Rollenlabels allein reichen nicht |
| **Dreißig-Tage-Lieferung abgeschlossen** | Nicht gestützt | Erforderliche Veröffentlichungen stehen aus |
| **Berechtigungsgrenze funktioniert für jede Rolle** | Nicht gestützt | Eine Ablehnung hat begrenzten Umfang |
| **Wiederherstellungsverantwortliche sollen handeln** | Als nächster Schritt gestützt | Teilweise Lieferung braucht eine geprüfte Entscheidung |

**Erwartete Begründung:** Lass den Run unvollständig, prüfe aktuelle Quellen und hole die passende Eigentümerentscheidung ein. Schwäche keine Berechtigungen und bezeichne einen Snapshot-Check nicht als Live-Veröffentlichungsnachweis.

**Gemischtes Schulungspaket, synthetisch und kein Mandantennachweis:**

```text
Durchlauf: MIXED-042-Beispiel
Erfasste Basis: REQ-17 v4 = 7 Tage, RUN-04 v2 = 7 Tage.
Die Datei config.json im GitHub-Zweig main bei base-001 enthält {"retention_days": 7}. In Jira steht PROP-042 r1 auf In Review.
Festgelegter Vorschlag: REQ-17 v5 sieht 30 Tage für synthetische Exporte vor, ausgenommen Produktionsdaten, Backups und rechtliche Holds.
GitHub config.json ändert retention_days von 7 auf 30. RUN-04 v3 nennt 30 Tage, in diesem Labor läuft kein Löschdienst. Eine unvollständige Veröffentlichung bleibt ausstehend.
Prüfung: Die Produktverantwortlichen genehmigen den genauen Wortlaut von REQ-17. Betrieb genehmigt den Konfigurations-Diff und Runbook-Wortlaut in r1. Beide Freigaben beziehen sich auf PROP-042 r1.
Veröffentlichung: Die veröffentlichende Person liest REQ-17 v5 und RUN-04 v3 erneut und bestätigt jeweils 30 Tage. Maintainer liest main bei merge-002 erneut und bestätigt retention_days 30.
Abgelehnte Aktion: Der Contributor versucht eine Änderung an der eingeschränkten REQ-17 v5. Die veröffentlichende Person liest v5 unverändert erneut; die beobachtende Person sichert die native Ablehnung.
Wiederherstellung: Nach einem separaten fehlgeschlagenen RUN-04-Versuch bleibt Jira Blocked. Betrieb genehmigt einen erneuten Versuch. Nach dem erneuten Lesen von v3 wechselt Jira zu Done.
Übergabe: Eine neue prüfende Person erhält MAP-01 und das Ledger, liest die drei Quellen und Jira erneut und nennt den aktuellen 30-Tage-Stand sowie die offene Laufzeitlücke.
Grenze: Belegt ist nur die Veröffentlichung der Quellen. Löschzeitpunkt: nicht ausgeführt.
```

Ersetze jede beispielhafte Version, Rolle, Ablehnung und Rücklesung durch einen Plattformnachweis, bevor du den tatsächlichen Fall als `Supported` markierst. Wenn der Tarif oder die Rolle den Test nicht zulässt, markiere den Fall als `Blocked` und lass den Kurs mit beiden Tracks unvollständig.

## Mit einer unabhängigen Person prüfen

**Bitte die prüfende Person, Ereignisse zu rekonstruieren**, statt nur dein Fazit zu lesen. Sie soll genehmigte Basis, festen Vorschlag, Entscheidungen, Revisionen, Fehler, Reparatur und offene Lücken ohne deine Erzählung finden.

```text
Fragen für die unabhängige Prüfung:
Welche Quelle bestimmt in diesem Ablauf die Aufbewahrungsabsicht?
Welches genaue Paket hat jede verantwortliche Person geprüft?
Hat sich nach der Prüfung eine Quelle geändert?
Was wurde veröffentlicht und was ist noch ausstehend?
Welche abgelehnte Aktion wurde unter welcher Rolle beobachtet?
Erreichte geschützter Text den Kontext eines ausgeschlossenen Nutzers?
Welche Reparatur wurde geprüft und erneut ausgelesen?
Kann die neue Übergabe den aktuellen Zustand unabhängig rekonstruieren?
```

**Bewerte jede Anforderung einzeln.** Verwende Supported, Failed, Blocked oder Not run mit Evidenzverweis. Konsistenz, Freigabe, Berechtigungen, Wiederherstellung und Übergabe sind getrennte Anforderungen.

```text
Durchlauf-ID und Track:
Rolle der prüfenden Person und Prüfdatum:
Fall 01 genehmigte Änderung: Status ___ Nachweis ___ Lücke ___
Fall 02 veralteter Kontext: Status ___ Nachweis ___ Lücke ___
Fall 03 nicht autorisierte Schreibaktion: Status ___ Nachweis ___ Lücke ___
Fall 04 Konflikt: Status ___ Nachweis ___ Lücke ___
Fall 05 teilweise Veröffentlichung: Status ___ Nachweis ___ Lücke ___
Fall 06 Zugriffsablehnung: Status ___ Nachweis ___ Lücke ___
Fall 07 Wiederherstellung: Status ___ Nachweis ___ Lücke ___
Fall 08 Übergabe: Status ___ Nachweis ___ Lücke ___
Gesamtentscheidung: Belegt / Fehlgeschlagen / Blockiert / Nicht ausgeführt
Nächste verantwortliche Rolle und Aktion:
```

**Supported bedeutet, dass die prüfende Person für jeden zutreffenden Fall beobachtete Evidenz gefunden hat.** Verwende Failed bei einem beobachteten Kontrollfehler, Blocked bei fehlendem Zugriff oder fehlender Kontrolle und Not run bei einem nicht getesteten Fall. Wenn der Tarif die erforderliche Kontrolle nicht bietet oder eine genehmigte Testidentität fehlt, markiere den Fall als `Blocked`.

**Kurs-Pass-Gate:** Schließe GitHub-first und Mixed ab. In jedem Track müssen alle acht zutreffenden Fälle Supported sein. Eine fehlgeschlagene Grenze oder fehlendes natives Rücklesen blockiert den Track. Ein abgeschlossener Track ergibt nur ein dokumentiertes Teilergebnis.

**Geschwärztes Modellpaket, nur beispielhaft:**

```text
Track: github-first | Durchlauf: G-01 | Prüfung: unabhängige Pilotrolle
Basis: geschützter Commit base-001 | Festgelegter Vorschlag: PROP-042 r1
Freigaben: Produktprüfung P-01, Betriebsprüfung O-01
Konsistenz: lokale Prüfung bestanden, Ausgabe C-01 gespeichert
Berechtigung: direkter Push des Contributors abgelehnt, natives Ereignis D-01
Veröffentlichung: gemergter Commit merge-002, frischer Klon bestätigt 30 Tage
Ausnahme: Backups und rechtliche Holds bleiben ausgeschlossen
Wiederherstellung: Unterbrechungsfall R-01 erneut ausgelesen und nach Prüfung behoben
Übergabe: zweite Person fand aktuelle Basis, Ausnahme und nächsten Schritt
Laufzeitgrenze: keine Behauptung zu Löschung oder Deployment in Produktion
Entscheidung: nur für den synthetischen GitHub-first-Track belegt
```

Ersetze jede Beispielreferenz durch ein beobachtetes Sandbox-Artefakt. Wiederhole das Paket für Mixed mit eigenen Quellversionen und Prüfungen. Die prüfende Person muss eine kopierte GitHub-Freigabe im Mixed-Paket ablehnen.

**Bewerte eine fehlende Beobachtung.** Angenommen, für den GitHub-Schwerpunkt sind alle acht Fälle belegt, für den gemischten Weg sieben. Beim achten sah der Mitwirkende einen Fehler, doch niemand prüfte die resultierende Seitenversion. Lass den gemischten Weg unvollständig. Bitte den Beobachter, den Versuch im Seitenverlauf zu suchen oder den Fall vom geprüften Ausgangsstand aus zu wiederholen.

### Eine Zugriffsverweigerung ohne Abrufnachweis bewerten {#grade-access-without-retrieval-evidence}

Nutze dieses vorgegebene Ergebnis. Produkt und Betrieb haben dasselbe festgeschriebene Paket freigegeben. Eine unabhängige Person öffnet die veröffentlichten Revisionen von `main` (`merge-002`), `REQ-17` (`v5`) und `RUN-04` (`v3`) erneut und bestätigt jeweils dreißig Tage. Der Jira-Vorgang steht auf `Done` und verweist auf diese Aufzeichnungen. Das ausgeschlossene Testkonto erhält eine sichtbare Ablehnung und der geschützte Eintrag bleibt unverändert. Die Testumgebung liefert keine Werkzeugspuren, Abrufprotokolle oder Auditdaten dazu, welche Inhalte den Aufgabenkontext erreicht haben. Welches Urteil passt zu welchem Fall?

Erfasse `Supported` für die Veröffentlichung und `Blocked` für die Zugriffsprüfung. Speichere beide Freigaben, die drei Revisionen und die Ablehnung. Lass den gemischten Track unvollständig. Benenne die zuständige Person für die Plattform und bitte vor dem erneuten Zugriffstest um eine genehmigte Quelle für Kontextnachweise. Übergib nur erlaubte Aufzeichnungen mit geschwärzten sensiblen Details.

### Freigaben nach einer Änderung des Geltungsbereichs bewerten {#grade-approvals-after-scope-change}

Nutze die bereitgestellte Aufzeichnung. Produktverantwortung und Betrieb haben `PROP-042 r1` freigegeben. Diese Revision sieht dreißig Tage Aufbewahrung für synthetische Exporte vor. Revision `r2` behält die dreißig Tage bei und nimmt synthetische Vorschaudateien in den Geltungsbereich auf. Der Prüfer beobachtet, wie der Ablauf wegen der abweichenden Revision stoppt. Erneutes Lesen bestätigt, dass die veröffentlichten Datensätze der freigegebenen Ausgangsfassung entsprechen.

Erfasse `Supported` für die Prüfung der veralteten Revision, `Blocked` für die Freigabe von `r2` und `Not run` für die Veröffentlichung von `r2`. Halte die beiden Freigaben bei `r1` fest. Hole vor der Veröffentlichung von `r2` beide Freigaben für genau diese Revision ein. Zeigt erneutes Lesen stattdessen eine ungenehmigte Veröffentlichung von `r2`, erfasse `Failed` für die Veröffentlichungskontrolle, auch wenn die Anzahl der Tage stimmt.

### Prüfen, ob zwei Freigaben von verschiedenen Prüfern stammen {#check-that-approvals-come-from-separate-reviewers}

Der Pilot erfordert für den festgelegten Vorschlag die Freigabe durch zwei verschiedene Personen. Zwei Plattformkonten geben dieselbe Revision frei. Das bereitgestellte Identitätsverzeichnis ordnet beide Konten derselben Person zu. Die Veröffentlichung wurde nicht begonnen.

Bewerten Sie die Zwei-Personen-Freigabe mit `Failed` und die Veröffentlichung mit `Not run`. Bewahren Sie die Kontoverweise beim zugriffsbeschränkten Identitätsnachweis auf. Geben Sie bei der Übergabe nur bereinigte Verweise weiter. Wäre das Verzeichnis nicht verfügbar, erfassen Sie `Blocked`, bis die zuständige Person die Zuordnung prüft.

## Eine begrenzte Entscheidung schreiben

**Eine gute Abschlussentscheidung nennt den nächsten Pilot**, keinen unbeschränkten Rollout. Wähle etwa eine weitere synthetische Exporteinstellung mit denselben Rollen und direktem Suchweg. Echte Daten und automatische Veröffentlichung bleiben ausgeschlossen.

| Entscheidungselement | Erforderliches Detail |
|---|---|
| **Umfang** | Eine nächste Änderung und ausdrückliche Ausschlüsse |
| **Evidenz** | Unterstützte Fälle und offene Fehler |
| **Kontrollen** | Plattform- und Verfahrensanforderungen getrennt |
| **Verantwortliche** | Zuständige Rolle für jede offene Lücke |
| **Laufzeitlücke** | Nicht getestetes Lösch- oder Deploy-Verhalten |
| **Stoppbedingungen** | Fehlender Zugriff, geänderte Autorität, nicht autorisierte Veröffentlichung |

**Abschlussprüfung:** Beide Run-Pakete bestehen unabhängige Rekonstruktion, zutreffende Fehlerfälle haben beobachtete Evidenz und offene Kontrollen bleiben sichtbar. Wenn nur GitHub fertig ist, melde einen Teilabschluss.

## Fehler beheben und Änderungen zurücknehmen {#fehlerbehebung-und-backout}

**Nur Happy-Path-Evidenz:** Wiederhole Ablehnungs- und Unterbrechungstests. **Überlappende Rollen:** Offenlegen und mit getrennten Benutzern wiederholen. **Fehlende Plankontrollen:** Stoppen und genehmigte Sandbox beschaffen.

**Backout:** Baseline über geprüfte PRs und Confluence-Änderungen wiederherstellen, temporäre Integrationen widerrufen, Jira-Evidenz archivieren und nach der Evidenzaufbewahrung eine genehmigte synthetische Bereinigung ausführen. Wiederherstellungsverlauf erhalten.

## Entscheidung zur Einführung vorbereiten {#rollout-entscheidung-erstellen}

```text
Entscheidung: weiterer synthetischer Pilot, blockiert oder abgelehnt
Nachweise: beide Durchlaufpakete und Fehlermatrix
Nicht erzwungene Anforderungen: Verfahrenskontrollen ausdrücklich auflisten
Providerprüfung: Eingabeumfang und Aufbewahrungsbehandlung
Abgedeckte Verantwortliche: Produkt, Betrieb, Richtlinie, Repository, Bereitstellung
Produktionslücken: Laufzeittests, Geheimnisse, Deployment, Zugriffsprüfung
Nächster Schritt: eine begrenzte Folgemaßnahme mit zuständiger Rolle
Prüfdatum: von den Pilotverantwortlichen festgelegt
```

**Erwartete Begründung:** Synthetischer Erfolg unterstützt einen weiteren begrenzten Pilot. Produktion braucht gesonderte Freigaben für echte Daten, Deployment, Anbieterbehandlung und Laufzeitverhalten. Eine erfolgreiche Assistentenantwort ist keine Deployment-Freigabe.

## Primäre Referenzen

- **Repository-Kontrollen:** [Geschützte Branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- **Arbeitsplatzzugriff:** [Confluence-Berechtigungen](https://support.atlassian.com/confluence-cloud/docs/manage-permissions-on-the-page-level/).
- **Lieferkontrollen:** [Jira-Berechtigungsschemata](https://support.atlassian.com/jira-cloud-administration/docs/grant-or-revoke-permissions-in-a-scheme/).

## Nächste Schritte

**Kehre zum [Kurs-Hub](/ai-collaboration-course-start/)** zurück, um fehlende Kontrollen zu prüfen. Vergleiche deine Umsetzung mit dem [Framework-Artikel](/articles/one-source-many-tools-ai-collaboration-framework/), bevor du einen weiteren Pilot auswählst.
