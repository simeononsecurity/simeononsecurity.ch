---
title: "Kurs zur KI-Zusammenarbeit: Prüfung, Veröffentlichung und Wiederherstellung"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Richte überprüfte KI-Workflows in GitHub, Confluence und Jira ein. Teste Berechtigungen, kontrolliere die Veröffentlichung und behebe unvollständige Auslieferungen."
educationalLevel: "Einsteiger bis Fortgeschritten"
genre: ["Künstliche Intelligenz", "Teamzusammenarbeit", "Softwareentwicklung"]
tags: ["Kurs zur KI-Zusammenarbeit", "GitHub", "Confluence Cloud", "Jira Cloud", "Zuständigkeit für Quellen", "menschliche Freigabe", "Kontextmanifest", "Agent-Übergabe", "synthetisches Labor", "RAG"]
course_landing: true
course_keywords: ["KI-Zusammenarbeit", "Confluence Cloud", "Jira Cloud", "Zuständigkeit für Quellen", "menschliche Freigabe", "Agent-Übergabe", "synthetisches Labor"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Illustration von Fachleuten, die gemeinsame Projektarbeit in einer Cybersicherheitsumgebung prüfen"
coverCaption: ""
---

**Baue zwei vollständige Workflows für KI-Zusammenarbeit** für Entwickler, Betriebspersonal und Mitwirkende ohne Programmierkenntnisse. Führe eine synthetische Änderung an der Aufbewahrung durch einen GitHub-Weg und durch GitHub mit Confluence Cloud und Jira Cloud. Jeder Weg erzeugt Quellennachweise, Prüfbelege, Veröffentlichungsverlauf, Wiederherstellungsnachweise und eine Übergabe an eine frische Sitzung.

## Was du aufbaust

**Das fiktive Projekt heißt `export-service-lab`.** Die genehmigte Aufbewahrung beginnt bei sieben Tagen. Dein Vorschlag ändert sie auf dreißig Tage. Es sind keine Produktionsdaten und kein Löschjob beteiligt. Die Übung prüft Zuständigkeit und Koordination, nicht Compliance-Anforderungen.

| Weg | Verbindliche Orte | Endergebnis |
|---|---|---|
| **GitHub zuerst** | Repository-Richtlinie, Anforderungen, Umsetzung, Runbook | Geprüfter PR, Konsistenzprotokoll, Issue, Übergabe |
| **Gemischter Arbeitsplatz** | GitHub-Umsetzung, Confluence-Anforderung und Runbook, Jira-Auslieferung | Korrigierter Vorschlag und systemübergreifendes Verzeichnis |

**Dieser Kurs setzt das [Rahmenwerk für KI-Zusammenarbeit](/articles/one-source-many-tools-ai-collaboration-framework/) um.** Das Rahmenwerk erklärt die Zuständigkeit für Quellen. Diese Lektionen liefern genaue Verfahren, übernehmbare Richtlinien, ausgearbeitete Beispiele, Prüfung, Negativtests, Fehlerbehebung, Rollback und Übungen. Die Richtlinienentscheidungen des Kurses sind keine Herstellervorgaben.

## Bevor du beginnst

**Wer:** Mitwirkende, Product Owner, Betriebsverantwortliche, Maintainer und Veröffentlichende. Weise Personen privat zu. Nutze getrennte Personen oder von der Organisation genehmigte Testidentitäten für Ablehnungstests. Erstelle keine irreführenden zusätzlichen Konten, um eine unabhängige Prüfung zu simulieren.

**Was und wo:** ein entbehrliches GitHub-Repository, ein genehmigtes Coding- oder Chat-Werkzeug bei Bedarf und eigene Confluence- und Jira-Cloud-Sandboxes für den gemischten Weg. Python 3.10 oder neuer führt das lokale Labor ohne Pakete aus. Mitwirkende, die nur im Browser arbeiten, bitten den Maintainer, die Prüfungen auszuführen.

**Wann und warum:** beginne, bevor du schreibfähige Integrationen anbindest. Plane etwa 10 bis 14 Stunden plus Prüfung in einem einwöchigen Pilotprojekt ein. Schließe den GitHub-Weg ab, bevor du die Änderung im gemischten Weg wiederholst. Das Ziel ist nachvollziehbare geprüfte Auslieferung, nicht Einigkeit zwischen zwei Assistenten.

**Grenzen des Plans:** Der GitHub-Schutz hängt von Plan und Sichtbarkeit ab. Confluence Free bietet keine Inhaltseinschränkungen. Jira Free bietet keine konfigurierbaren Berechtigungsschemata. Die Setup-Lektionen erklären die Grenzen und nennen offizielle Referenzen. Kein bestimmter bezahlter Chat-Connector, gehosteter Coding-Agent, keine Rovo-Funktion und keine Marketplace-App ist erforderlich.

**Zeitplanung.** Die 10–14 Stunden gelten für die Pilotwoche. Die acht Lektionen dauern 9 Std. 45 Min. bis 11 Std. 30 Min. Für das Abschlussprojekt zur Aufbewahrung kommen 8–12 Stunden hinzu. Plane für Lernen und Ausführung nacheinander rund 17 Std. 45 Min. bis 23 Std. 30 Min. plus Prüfung ein. Lege das Projekt bei Bedarf auf einen eigenen Termin.

**Bereitschaftsprüfung:** Öffne ein GitHub-Repository, ermittle seinen Standardbranch, erkläre, was ein PR ändert, und lies einen kleinen JSON-Datensatz wie `{"retention_days": 7}`. Prüfe für lokale Tests, ob Python und Git in deinem Terminal laufen. Schließe für reine Browserarbeit die Grundlagen-, Repository- und Browserlektion mit einem Maintainer ab. Du musst die Lektion zu Agent und Actions nicht ausführen, um ein Issue einzureichen.

**Brücke zur Ersteinrichtung:** Erstelle ein GitHub-Konto nach der Richtlinie deiner Organisation und bitte einen Maintainer, ein entbehrliches Repository anzulegen. Installiere Git von [Git-Installationspakete](https://git-scm.com/downloads) und Python 3.10 oder neuer von [Python-Installationspakete](https://www.python.org/downloads/). Öffne Terminal unter macOS oder Linux oder PowerShell unter Windows. Führe `git --version` und `python3 --version` unter macOS oder Linux aus, oder `git --version` und `py -3 --version` unter Windows. Jeder Befehl sollte eine Version ausgeben. Fehlt ein Befehl, installiere das Werkzeug vor dem lokalen Weg. Der [Leitfaden zur Authentifizierung](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) von GitHub erklärt die unterstützten Anmeldewege. Lege keine Passwörter oder Token in einem Repository ab.

**Umgebungsprüfung für Anfänger:** Nutze einen entbehrlichen privaten Computer oder eine vom Kurs gestellte Labor-Workstation, keinen Produktionsserver. Speichere die ZIP-Datei in einem Ordner, der dir gehört, und entpacke sie mit dem Dateimanager in einen neuen leeren Ordner. Öffne den entpackten Ordner und prüfe, ob `check.py`, `test_check.py` und `baseline/` zusammen erscheinen. Wechsle im macOS- oder Linux-Terminal mit `cd` in diesen Ordner und prüfe `pwd` und `python3 --version`. Nutze in Windows PowerShell `Set-Location`, um in den Ordner zu wechseln, und prüfe `Get-Location` und `py -3 --version`. Kopiere den Ordnerpfad aus dem Dateimanager, wenn das Tippen fehleranfällig ist. Fehlt Python, installiere es über den verlinkten offiziellen Installer und öffne das Terminal erneut. Fehlt Git, installiere es über den verlinkten offiziellen Download und öffne das Terminal erneut. Liegen die entpackten Dateien eine Ebene tiefer als erwartet, wechsle in den Ordner mit `check.py`, bevor du einen Kursbefehl ausführst. Führe das Labor nicht aus der ZIP-Vorschau oder einem geschützten Systemordner aus. Wer keine Werkzeuge installieren darf, nutzt den Issue-Weg im Browser mit einem Maintainer und trägt die lokalen Prüfungen als Blockiert ein.

**Harmlose Git-Übung:** Erstelle einen entbehrlichen Ordner in deinem Dateimanager und öffne dort ein Terminal. Führe `git init` aus. Speichere eine einzeilige Datei `practice.txt` mit einem Texteditor. Führe `git add practice.txt` und dann `git commit -m "Practice commit"` aus. Fragt Git nach einer Autorenidentität, führe `git config user.name "Your approved name"` und `git config user.email "your-approved-email@example.com"` in diesem Übungsrepository aus. Ersetze beide Beispiele durch deine genehmigten Kontodaten und wiederhole dann den Commit. Diese Befehle setzen die Identität nur für dieses Repository. `git status` sollte einen sauberen Arbeitsbaum melden. Diese lokale Übung veröffentlicht nichts. Die Repository-Lektion behandelt den entfernten Weg und seine Prüfung.

## Begriffe, die du zuerst brauchst

| Begriff | Bedeutung in diesem Kurs |
|---|---|
| **Zuständigkeit** | Der benannte Datensatz, dessen Eigentümer über einen bestimmten Fakt entscheidet, etwa die genehmigte Aufbewahrung |
| **Geschützter Branch** | Ein GitHub-Branch mit Regeln für direkte Änderungen und Merges |
| **Pull Request (PR)** | Eine vorgeschlagene Branch-Änderung zur Prüfung vor dem Merge |
| **Lokaler Checkout** | Die Repository-Dateien auf deinem Computer |
| **Remote** | Der gehostete Repository-Ort, der mit einem lokalen Checkout verbunden ist |
| **Branch** | Eine benannte Folge von Commits, die vorgeschlagene Änderungen trennt |
| **Commit** | Ein aufgezeichneter Schnappschuss ausgewählter Änderungen mit einer Kennung |
| **Manifest** | Eine Datei mit Quellenrevisionen und Hashes für eine Prüfung |
| **Revisionsgebundene Prüfung** | Freigabe einer bestimmten Vorschlagsversion und der dahinterliegenden Quellenversionen |
| **Rückleseprüfung** | Erneutes Öffnen veröffentlichter Datensätze, um ihre endgültigen Werte zu bestätigen |
| **Retrieval-Augmented Generation (RAG)** | Bereitstellung ausgewählten Quellentexts für eine KI-Antwort zum Zeitpunkt der Anfrage |
| **Embedding und Vektordatenbank** | Eine numerische Textdarstellung und ein Speicher zum Finden ähnlicher Texte. Beide sind hier optional |

**Nutze den GitHub-Weg, wenn kein Zugang am Arbeitsplatz verfügbar ist.** Der Abschluss der Module 1 bis 4 und der GitHub-Abschlussarbeit ergibt ein teilweises Kursergebnis. Der vollständige Standard mit zwei Wegen erfordert die Übungen am gemischten Arbeitsplatz.

| Weg | Vor dem Start zu klärender Zugang |
|---|---|
| **GitHub zuerst** | Ein entbehrliches Repository, ein Maintainer, getrennte Konten für Mitwirkende und Prüfende und Branch-Schutz, der für Plan und Sichtbarkeit verfügbar ist |
| **Gemischter Arbeitsplatz** | Zugang wie beim GitHub-Weg plus Confluence- und firmenverwaltete Jira-Cloud-Sandboxes, Administratorrechte für die Einrichtung, getrennte Konten für Mitwirkende und Eigentümer und Pläne, die die Berechtigungskontrollen aus Modul 5 und 6 unterstützen |

**Prüfe die Plankontrollen in den Setup-Lektionen, bevor du Lernende einlädst.** Ist eine Kontrolle nicht verfügbar, markiere ihren Live-Test als Blockiert und schließe den GitHub-Weg ab. Eine simulierte Ablehnung ersetzt keine Ablehnung durch die Plattform.

## Kursmodule

| # | Lektion | Artefakt für Lernende |
|---|---|---|
| **1** | [Pilotgrundlage](/articles/ai-collaboration-pilot-foundation/) | Charta, Zuständigkeitsregister, Richtlinie, Testmatrix |
| **2** | [GitHub-Repository einrichten](/articles/ai-collaboration-github-repository/) | Quellenübersicht, Eigentümer, geschützte Grenze · [Code-Owner im Zielbranch ermitteln](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Agent-Adapter und Actions](/articles/ai-collaboration-github-agents-actions/) | Adapter, Manifest, Prüfung der vertrauenswürdigen Basis · [Den geprüften PR-Stand bestimmen](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Beiträge im Browser](/articles/ai-collaboration-github-browser-workflow/) | Issue, geprüfter PR, Übergabe an Nicht-Programmierer |
| **5** | [Confluence und Jira einrichten](/articles/ai-collaboration-confluence-jira-setup/) | Zuständigkeitsseiten und Berechtigungsnachweise · [Die Einschränkung auf der übergeordneten Seite finden](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Überlappende Rollenrechte in Jira prüfen](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Veröffentlichung über Systeme hinweg](/articles/ai-collaboration-confluence-jira-publication/) | Festgelegter Vorschlag und Veröffentlichungsprotokoll · [Timeout bei unveränderter Seite einordnen](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Abruf mit Projektübersicht zuerst](/articles/ai-collaboration-map-first-retrieval/) | Suchverfahren und optionale RAG-Bewertung · [Die Verweigerung dem zugehörigen Abrufprotokoll zuordnen](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Abweichung, Wiederherstellung und Übergaben](/articles/ai-collaboration-drift-recovery-handoffs/) | Entscheidung zur Wiederherstellung und frische Prüfung · [Eine Übergabe bei angehaltener Wiederherstellung bewerten](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Abschlussarbeit zur Aufbewahrung](/articles/ai-collaboration-retention-capstone/) | Zwei Durchläufe und unabhängige Abnahme · [Zugriffsverweigerung bei fehlenden Nachweisen bewerten](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Prüfe, welche Revision die Verantwortlichen freigegeben haben](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Verschiedene Prüfer bestätigen](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## So nutzt du den Kurs

1. **Genehmige die Grundlage**, bevor du Werkzeuge anbindest.
2. **Schließe die Module 2 bis 4 ab** für Beiträge über Coding-Agent und Browser oder Chat.
3. **Schließe die Module 5 und 6 ab**, um die Zuständigkeit am Arbeitsplatz über Systeme hinweg zu wahren.
4. **Führe die Module 7 und 8 aus** für Auffinden, Abweichung, Ablehnung, Wiederherstellung und Übergabe.
5. **Liefere die Abschlussarbeit** auf beiden Wegen und hole eine unabhängige Prüfung ein.

**Bewahre jedes Artefakt für das nächste Modul auf.** Die Lektionen erklären, wer handelt, was sich ändert, wann du fortfährst, wo Belege liegen, warum die Kontrolle zählt und wie du sie prüfst. Ausgearbeitete Beispiele sind illustrativ. Erwartete Ergebnisse werden erst zu Beobachtungen, wenn deine Sandbox Belege liefert.

## Das Labor herunterladen

**Das [Archiv des synthetischen Labors](/downloads/ai-collaboration-lab.zip)** enthält Basisaufzeichnungen, einen Python-Validator, ein Runbook und zehn Unit-Tests. Entpacke es in ein leeres Verzeichnis und folge Modul 1. Es führt keine Netzwerkaufrufe aus und benötigt keine Zugangsdaten.

**Der Validator ist kein Freigabedienst.** Er erkennt Abweichungen bei Quelldateien und inkonsistente Datensätze bei Anforderungen, Konfiguration, Vorschlag und Runbook. Live-Berechtigungen, Identität, Eigentümerfreigabe und externe Veröffentlichung erfordern separate Kurstests.

## Abschlussstandard

| Fall | Erforderlicher Nachweis |
|---|---|
| **Genehmigte Änderung** | Prüfung und konsistente Rückleseprüfung der Veröffentlichung |
| **Veralteter Kontext** | Geänderte Basis abgelehnt |
| **Unbefugter Schreibzugriff** | Mitwirkender durch Plattformkontrollen abgelehnt |
| **Konflikt** | Zuständiger Eigentümer gleicht Quellen ab |
| **Teilweise Veröffentlichung** | Unvollständige Auslieferung bleibt sichtbar |
| **Zugriffsverweigerung** | Geschützter Text fehlt in unbefugter Aufgabe |
| **Wiederherstellung** | Geprüfter Abschluss oder Ausgleich |
| **Übergabe** | Frische Sitzung liest Quellen unabhängig |

**Der Abschluss erfordert beobachtete Belege.** Markiere fehlende Kontrollen als Blockiert. Ein synthetischer Erfolg stützt einen weiteren begrenzten Piloten, keine automatische Freigabe für die Produktion.

**Beispielzeile für Belege, nur zur Veranschaulichung:** Test für unbefugten Schreibzugriff auf dem GitHub-Weg. Rolle des Handelnden: Mitwirkender. Anfangsrevision von `main`: Commit der Sandbox eintragen. Versuch: direkter Push mit einer harmlosen synthetischen Änderung. Erwartet: Ablehnung durch den Server. Beobachtet: tatsächliche Terminalantwort eintragen oder als Nicht ausgeführt markieren. Endrevision: `main` erneut lesen und den Commit eintragen. Beleg: `github-first/03-unauthorized-write.md`. Prüfende Person: unabhängiger Maintainer. Markiere diese Zeile erst als Bestanden, wenn die Sandbox die Antwort und die unveränderte Revision liefert.

**Gleiche die Prüfergebnisse nach der Veröffentlichung ab.** Im kombinierten Pfad zeigen die GitHub-Quelle und die Confluence-Seite die genehmigte Änderung der Aufbewahrungsregeln, während Jira noch auf die vorherige Revision verweist. Markiere die Veröffentlichung als teilweise erfolgt und notiere die beobachtete Revision an jedem Ziel. Lass die zuständige Person den Abschluss der Veröffentlichung oder eine Ausgleichsmaßnahme freigeben. Prüfe alle drei Ziele erneut, bevor du den Status änderst.

## Nächste Schritte

**Starte mit der [Pilotgrundlage](/articles/ai-collaboration-pilot-foundation/)**. Prüfe nach der Abschlussarbeit den Umgang der Anbieter, Laufzeittests, Secrets, Bereitstellung und Produktionszugriff, bevor du einen weiteren Piloten wählst. Kehre zu [Kurse und Playbooks (auf Englisch)](https://simeononsecurity.com/courses-and-playbooks/) zurück, um verwandte Lerninhalte zu finden.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Pilotgrundlage starten
{{< /centerbutton >}}
