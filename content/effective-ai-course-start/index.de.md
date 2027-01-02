---
title: "Praxiskurs für KI-Workflows: Programmieren, Testen und Übergabe"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Grenze mit ChatGPT und Programmieragenten eine Aufgabe ein, teste eine Änderung im lokalen Labor und prüfe die Übergabe an eine neue Sitzung anhand von Quellcode und Ausgabe."
educationallevel: "Einsteiger"
genre: ["Künstliche Intelligenz", "Softwareentwicklung", "Produktivität"]
tags: ["KI-Workflow-Kurs", "KI effektiv nutzen", "ChatGPT-Kurs", "Claude-Kurs", "Codex CLI", "Claude Code", "OpenCode", "MCP-Server", "KI-Agents", "Kontextfenster verwalten"]
course_landing: true
course_keywords: ["KI-Workflow", "ChatGPT", "Claude Code", "MCP-Server", "Kontextfenster verwalten"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Ein praktischer KI-Kurspfad, der ein Chat-Projekt, ein Coderepository, ein Werkzeug, eine Prüfung und ein Endergebnis verbindet"
coverCaption: ""
---

**Lerne einen verlässlichen Workflow für KI-gestützte Arbeit.** Beginne mit einer harmlosen Chat-Aufgabe. Nutze dann dasselbe fiktive Workshop-Projekt, um den Kontext einzurichten, ein kleines Programm zu bearbeiten, externe Informationen zu prüfen, eine Prüfung zu delegieren und ein fertiges Ergebnis zu verifizieren.

## Für wen dieser Kurs gedacht ist

**Starte hier, wenn du ChatGPT oder Claude nutzt und verlässlicher arbeiten willst.** Lektion 1 und 2 brauchen keinen Code und kein Terminal. Ein Coding-Agent ist ein KI-Assistent mit Zugriff auf Projektdateien und Werkzeuge. Lektion 0 bereitet das lokale Labor vor den Repository-Lektionen vor. Die [Setup-Lektion](/articles/effective-ai-course-setup/) liefert Befehle und einen Weg zum Zurücksetzen.

**Plane sieben bis zehn Stunden** für alle Lektionen und Übungen ein, plus 90 bis 120 Minuten für die Abschlussarbeit. Nutze synthetische Daten. Ein Chat-Konto und ein verfügbarer Coding-Agent unterstützen den praktischen Weg. Du brauchst keine Konten bei jedem im Kurs genannten Produkt.

**Der Lernweg** nutzt ein Chat-Konto, lokales Python und Git, Browser-Quellen und getrennte Chats statt nativer Subagents. Schritte mit MCP und Coding-Agents markiert er als nicht ausgeführt, wenn der Zugang fehlt. Dieser Weg vermittelt die Methode und lokale Prüfungen, ohne eine praktische Werkzeugnutzung zu behaupten, die im Nachweis fehlt.

| Weg | Einstieg | Abschlussnachweis |
|---|---|---|
| **Browser-Einstieg** | Lektionen 1 und 2 | Nur Chat-Artefakte, kein vollständiger Kursabschluss |
| **Lernkurs** | Lektion 0, dann Lektionen 1 bis 10 und 12 | Manuelle Laborprüfungen, Browser-Quelle, simulierter Worker, nicht verfügbare Werkzeuge als nicht ausgeführt markiert |
| **Verbundener Kurs** | Lektion 0, dann Lektionen 1 bis 10 und 12 | Beobachtete Bearbeitung durch einen Coding-Agent, MCP-Lesezugriff, Worker-Sitzung und lokale Prüfungen |

**Lektion 11 ist auf beiden vollständigen Wegen optional.** Schließe Lektion 0 vor Lektion 3 ab, auch wenn du im Browser begonnen hast. Ein Lernnachweis und ein verbundener Nachweis beschreiben unterschiedliche Belege, nicht unterschiedliche Bestehensnoten.

## Was du aufbaust

**Das gemeinsame Übungsprojekt** ist eine fiktive Werkstatt. Ein Chat-Projekt enthält den genehmigten Zeitplan. Ein herunterladbares Python-Labor meldet die Anzahl der Workshop-Aufgaben. Lektion 5 ergänzt einen Statusfilter. Die Abschlussarbeit startet mit einem frischen Labor und ergänzt einen JSON-Bericht, den ein anderes Programm lesen kann. Python 3.10 oder neuer unterstützt die Referenzlösung aus Lektion 5. Das [Startarchiv für das Labor](/downloads/effective-ai-course-lab.zip) enthält Quelldateien, Tests, zwei getrennte Anforderungen und Anweisungen zum Zurücksetzen.

| Phase | Artefakt für Lernende |
|---|---|
| **Chat** | Synthetischer Zeitplan, Projektanweisungen, korrigierte Erinnerung |
| **Repository** | Kurze `AGENTS.md`, optionaler `CLAUDE.md`-Verweis, Aufgabenpaket |
| **Werkzeuge** | MCP-Leseprotokoll oder markierte Prüfung einer Browser-Quelle |
| **Agents** | Kurzer Worker-Bericht und Integrationsentscheidung |
| **Auslieferung** | Diff des JSON-Berichts, Tests, Nutzungsprotokoll, Übergabe an eine frische Sitzung |

## Kurslektionen

| # | Lektion | Damit schließt du ab |
|---|---|---|
| **0** | [Kurslabor einrichten](/articles/effective-ai-course-setup/) | Sichere Übungsmappe und bestandene Basislinie |
| **1** | [KI mit einem verlässlichen Workflow nutzen](/articles/effective-ai-workflow-foundations/) | Korrigierte E-Mail und Prüfprotokoll |
| **2** | [ChatGPT- und Claude-Projekte: Kontext und Freigabe prüfen](/articles/effective-ai-chat-projects/) | Projektquellen, Tests in neuen Chats und Freigabeprüfung |
| **3** | [Repository-Kontext mit AGENTS.md schreiben](/articles/effective-ai-agents-md-context/) | Projektübersicht und Quellengrenze |
| **4** | [Aufgabenpakete schreiben](/articles/effective-ai-task-packets/) | Begrenzte Anfrage für eine Code-Aufgabe |
| **5** | [Erste Aufgabe eines Coding-Agent ausführen](/articles/effective-ai-coding-agent-first-task/) | Abgegrenzte Bearbeitung, Diff und Testergebnis |
| **6** | [Kontextfenster steuern](/articles/effective-ai-context-window-management/) | Kompakte Übergabe, getestet in einer neuen Sitzung |
| **7** | [MCP verbinden und testen](/articles/effective-ai-mcp-server-setup/) | Werkzeug-Leseprotokoll und Entfernungsnachweis |
| **8** | [KI-Ausgabe prüfen](/articles/effective-ai-output-verification/) | Nachweis zu Quelle, Diff, Test, Datenschutz und Kosten |
| **9** | [Aufgaben an Agents delegieren](/articles/effective-ai-agent-delegation/) | Ein unabhängiger Worker-Bericht und eine Integrationsnotiz |
| **10** | [Begrenzte Zielschleifen ausführen](/articles/effective-ai-bounded-agent-loops/) | Wiederholungsvertrag und Übergabe bei Fehlschlag · [Den erfolgreichen Befehl im Protokoll ermitteln](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Spezialisierte Agents bewerten](/articles/effective-ai-specialized-agent-evaluation/) | Optionale Zugangsübersicht und Pilotentscheidung |
| **12** | [Abschlussarbeit abschließen](/articles/effective-ai-capstone/) | Geprüfter JSON-Bericht und frische Übergabe · [Einen Status prüfen, der in den Ausgangsdaten fehlt](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Datentypen der JSON-Zählwerte prüfen](/articles/effective-ai-capstone/#verify-json-count-types) |

**Folge beim ersten Durchgang der Reihenfolge.** Die optionale Lektion zu spezialisierten Agents hilft dir, dauerhafte Werkzeuge wie OpenClaw und Hermes Agent zu beurteilen. Sie ist für die Abschlussarbeit nicht erforderlich.

## Behandelte Werkzeuge

**ChatGPT und Claude** kommen in den Projekt- und Quellenlektionen vor. **Codex in der ChatGPT-Desktop-App, Codex CLI, Claude Code CLI und OpenCode** erscheinen in der ersten Coding-Aufgabe. Spätere Lektionen behandeln `AGENTS.md`, `CLAUDE.md`, MCP-Server, Worker-Agents, Kontextfenster, Zielschleifen und Plattformen für spezialisierte Agents.

| Oberfläche | Führt die Übungsaufgabe aus | Beste Eignung in diesem Kurs |
|---|---|---|
| **ChatGPT- oder Claude-Chat-Projekt** | Chat mit hochgeladenen Projektquellen | Workshop-Entwurf und Quellenprüfungen |
| **Codex Desktop oder CLI** | Agent-Aufgabe in einem gewählten lokalen oder gehosteten Arbeitsbereich | Repository-Bearbeitung, Diff und Tests |
| **Claude Code CLI** | Agent-Sitzung, geöffnet aus der Labormappe | Repository-Bearbeitung und Worker-Prüfung |
| **OpenCode TUI** | Agent-Sitzung mit gewähltem Anbieter und lokalem Projekt | Repository-Bearbeitung mit Anbieterwahl |
| **OpenClaw oder Hermes Agent** | Getrennte dauerhafte Agent-Laufzeit, abhängig vom konfigurierten Host | Optionale Bewertung von Auslöser, Gedächtnis und Zugriff |

**Wähle eine Coding-Oberfläche für das Labor.** Prüfe ihren aktiven Arbeitsbereich, Anbieter, Berechtigungseinstellungen und lokale oder entfernte Ausführung, bevor du Dateien teilst. Die [erste Coding-Aufgabe](/articles/effective-ai-coding-agent-first-task/) nennt den Startweg. Die [Lektion zu spezialisierten Agents](/articles/effective-ai-specialized-agent-evaluation/) behandelt dauerhafte Laufzeiten.

**Für die Produktauswahl gibt es bereits eigene Leitfäden.** Nutze den [Vergleich von CLI-Coding-Agents](/articles/cli-coding-agents-comparison/) und den [Vergleich von GUI-Coding-Agents](/articles/gui-coding-agents-comparison/), wenn du eine ausführlichere Produktwahl brauchst. Dieser Kurs hält den Hauptpfad auf ein kleines Projekt fokussiert.

## Abschlussstandard

**Schließe das Artefakt jeder Lektion ab und prüfe es.** Die Abschlussarbeit verlangt sieben Prüfpunkte: Projektkurzbeschreibung, Repository-Übersicht, externe Quelle, Worker-Prüfung, abgegrenzte Bearbeitung, unabhängige Tests und frische Übergabe. Halte beobachtete Ergebnisse getrennt von erwarteten Beispielen fest. Markiere einen Schritt als nicht ausgeführt, wenn du einen Ersatzweg nutzt.

**Ein vollständiges verbundenes Ergebnis** enthält einen Code-Diff, der auf die erlaubten Dateien begrenzt ist, bestandene Tests, einen Standardzähler von 4, gültiges JSON mit zwei offenen und zwei erledigten Aufgaben, einen Fehler bei ungültigem Format und eine frische Sitzung, die Quelle und Ergebnis nennt. Ein konfiguriertes Werkzeug oder eine Agent-Meldung allein besteht keinen Prüfpunkt.

Bitte bei der Übergabe die neue Sitzung, vor dem Öffnen der Änderung die Labordatei und die Anforderung zu nennen. Vergleiche die Antwort mit der dokumentierten Anforderung. Gleiche dann die drei Ergebnisse des Abschlussprojekts mit den gespeicherten Befehlsausgaben ab. Falls eine Funktion fehlte, zeige die Ersatznachweise und benenne den noch offenen Prüfpunkt im verbundenen Lernpfad.

**Prüfe die Übergabe nach einer Änderung erneut.** Die Übergabe meldet eine bestandene JSON-Prüfung. Das Befehlsprotokoll stammt jedoch von vor der letzten Änderung. Lass den Prüfpunkt offen. Wiederhole die Prüfung mit der endgültigen Revision und notiere den Befehl und den Rückgabecode. Aktualisiere die Übergabe, damit die nächste Sitzung erkennt, welche Revision die Prüfung bestanden hat.

## Nach diesem Kurs weitermachen

**Dieser Kurs vermittelt den Einstieg in einem kleinen Repository.** Der [Kurs zur Umsetzung von KI-Zusammenarbeit](/ai-collaboration-course-start/) behandelt Teamverantwortung und Veröffentlichung über GitHub, Confluence und Jira. Sein Aufbewahrungslabor, seine Berechtigungen und seine Wiederherstellungsarbeit beginnen, nachdem du den Workflow hier kennst. Das [Rahmenwerk für KI-Zusammenarbeit](/articles/one-source-many-tools-ai-collaboration-framework/) erklärt die übergeordnete Zuständigkeit für Quellen.

**Starte mit [Kurseinrichtung](/articles/effective-ai-course-setup/)**. Kehre zu [Kurse und Playbooks (auf Englisch)](https://simeononsecurity.com/courses-and-playbooks/) zurück, um weitere Lernpfade zu finden.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Kurs einrichten
{{< /centerbutton >}}
