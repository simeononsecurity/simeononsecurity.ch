---
title: "CompTIA SecAI+ CY0-001: KI-Grundlagen und Herkunftsnachweise"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Prüfe abgerufene Quellrevisionen und bewerte, welche Aussagen ein signierter Herkunftsnachweis für Medien stützt."
genre: ["CompTIA SecAI+ Kurs", "KI-Konzepte", "Maschinelles Lernen", "Tiefes Lernen", "Große Sprachmodelle", "Generative KI", "Datenverwaltung", "KI-Sicherheit", "CY0-001", "Künstliche Intelligenz"]
tags: ["CompTIA SecAI+", "CY0-001", "maschinelles Lernen", "Tiefes Lernen", "Transformer", "generative KI", "große Sprachmodelle", "kleine Sprachmodelle", "Gezielte Gestaltung von Prompts", "System-Prompts", "Feinabstimmung von Modellen", "Quantisierung", "Ausdünnen von Modellgewichten", "retrieval-augmentierte Generierung", "Vektoreinbettungen", "Vektorspeicher", "Daten-Lineage", "Daten-Provenienz", "Datenintegrität", "KI-Lebenszyklus", "Menschliche Mitwirkung im Ablauf", "KI-Grundlagen"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Ein futuristisches Rechenzentrum mit Reihen leuchtender Serverracks und holografischen Displays vor dunklem Hintergrund mit kräftigen blauen und grünen Akzenten."
coverCaption: "Meistere die KI-Grundlagen hinter der Prüfung CY0-001"
archive-tags: ["Fine-Tuning", "Prompt-Engineering", "Pruning"]
---

[Klicke hier, um zur Kursseite des CompTIA SecAI+ zurückzukehren (auf Englisch)](https://simeononsecurity.com/secai-plus-start/)

**Grundlegende KI-Konzepte für die Cybersicherheit** machen **17 %** der Prüfung **CompTIA SecAI+ (CY0-001)** aus. Dieser Bereich legt das gemeinsame Vokabular fest, das du brauchst, bevor du KI absichern oder zur Verteidigung eines Netzwerks einsetzen kannst. *Ein System, das du nicht verstehst, kannst du nicht schützen. Beherrsche diese Begriffe zuerst. Jeder spätere Bereich setzt sie voraus.*

KI ist keine Magie. Sie besteht aus Statistik, Daten und Rechenleistung im Zusammenspiel. Wenn du siehst, wie Modelle lernen, wie Prompts sie steuern, wie Datenqualität ihr Verhalten prägt und wie ein Modell seinen Lebenszyklus durchläuft, werden die Sicherheitsrisiken offensichtlich und die Abwehrmaßnahmen verständlich. Dieser Bereich hat drei Ziele: KI-Typen und Techniken vergleichen, Datensicherheit für KI erklären und Sicherheit über den gesamten KI-Lebenszyklus erklären.

## Grundlagen von KI und maschinellem Lernen

Das Feld ist in Schichten aufgebaut. Jede innere Schicht ist ein spezifischerer Ansatz für Systeme, die menschliches Denken nachahmen.

| Begriff | Bedeutung |
|------|---------------|
| **Künstliche Intelligenz (KI)** | Jedes System, das menschliches Denken oder menschliche Entscheidungen nachahmt |
| **Maschinelles Lernen (ML)** | Systeme, die Muster aus Daten lernen, statt expliziten Regeln zu folgen |
| **Deep Learning** | Maschinelles Lernen mit vielen Schichten neuronaler Netze zur Modellierung komplexer Muster |
| **Generative KI** | KI, die neue Inhalte wie Text, Bilder, Audio oder Code erzeugt |
| **Statistisches Lernen** | Schlussfolgerungen aus Daten mit statistischen Methoden statt handgeschriebener Logik |

*Statistisches Lernen bildet die Grundlage des gesamten maschinellen Lernens. Bei einer Frage dazu, wie ein Modell "lernt", lautet die Antwort fast immer Musterextraktion aus Daten und nicht programmierte Regeln.*

## Wichtige Modellarchitekturen

Einige konkrete Designs treiben moderne KI an, und die Prüfung erwartet, dass du sie unterscheidest.

- Ein **Transformer** ist die Architektur neuronaler Netze hinter modernen Sprachmodellen. Er nutzt einen Attention-Mechanismus, um zu gewichten, wie Teile der Eingabe zueinander stehen. Damit verarbeitet er langen Kontext gut.
- Ein **generatives gegnerisches Netz (GAN)** verbindet zwei konkurrierende Netze. Ein Generator erzeugt gefälschte Daten und ein Diskriminator bewertet sie. Der Generator wird besser, bis der Diskriminator seine Ausgabe nicht mehr von echten Daten unterscheiden kann.
- **Verarbeitung natürlicher Sprache (NLP)** umfasst die Techniken, mit denen Maschinen menschliche Sprache verstehen, interpretieren und erzeugen.
- Ein **großes Sprachmodell (LLM)** ist ein NLP-Modell, das auf riesigen Textkorpora trainiert wurde, um Sprache zu erzeugen und zu verarbeiten.
- Ein **kleines Sprachmodell (SLM)** ist ein kompaktes Modell für Effizienz und den Einsatz auf Geräten, bei denen Kosten, Latenz und Datenschutz zählen.

*GANs sind der Motor hinter Deepfakes, die in Bereich 3 wieder auftauchen. Merke dir das Paar aus Generator und Diskriminator.*

## Techniken zum Modelltraining

Wie ein Modell lernt, bestimmt, welche Daten es braucht und wo es schiefgehen kann.

| Methode | Wie trainiert wird |
|--------|---------------|
| **Überwachtes Lernen** | Lernt aus beschrifteten Paaren von Eingabe und Ausgabe |
| **Unüberwachtes Lernen** | Findet Struktur und Cluster in unbeschrifteten Daten |
| **Bestärkendes Lernen** | Lernt aus Belohnungen und Strafen bei der Interaktion mit einer Umgebung |
| **Föderiertes Lernen** | Trainiert lokal und teilt Modellaktualisierungen zur Aggregation, statt routinemäßig Rohdaten zusammenzuführen |

Föderiertes Lernen verringert routinemäßige Übertragungen von Rohdaten, garantiert aber keine Privatsphäre. Modellaktualisierungen und das trainierte Modell können Informationen über Teilnehmer preisgeben. Prüfe den Datenfluss, setze passende Schutzmaßnahmen wie sichere Aggregation ein, wo sie nötig sind, und teste das Datenschutzrisiko. Siehe [die Analyse von NIST zu Datenschutzangriffen auf föderiertes Lernen](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Nach dem Basistraining passt du das Modell für den Produktivbetrieb an und verkleinerst es:

- **Fine-Tuning** ergänzt zusätzliches Training, um ein vortrainiertes Modell an eine bestimmte Aufgabe oder Domäne anzupassen.
- **Pruning** entfernt unnötige Gewichte, um ein Modell ohne großen Genauigkeitsverlust zu verkleinern.
- **Quantisierung** senkt die numerische Präzision der Gewichte, um Speicher zu sparen und schneller zu laufen.
- **Modellvalidierung** testet ein trainiertes Modell auf zurückgehaltenen Daten, um zu bestätigen, dass es generalisiert und nicht nur auswendig lernt.
- Eine **Epoche** ist ein vollständiger Durchlauf des gesamten Trainingsdatensatzes durch das Modell.

### Ein kleineres Modell mit einer Referenz vergleichen

Ein Team möchte Tickets schneller einordnen. Beim **Beschneiden** entfallen ausgewählte Parameter oder Strukturen. Die **Quantisierung** senkt die numerische Präzision. Miss beide Verfahren auf der vorgesehenen Hardware. Keines garantiert mehr Tempo oder gleichbleibende Genauigkeit bei seltenen Klassen.

Vergleiche für **Lernziel 1.1** beide Modelle anhand derselben zurückgehaltenen Fälle. Erkennt die Referenz 19 von 20 dringenden Tickets und das kleinere Modell 15, sinkt die Trefferquote für diese Klasse von 95 % auf 75 %. *Verlangst du für dringende Tickets mindestens 90 % Trefferquote, verwirf das kleinere Modell auch bei höherer Gesamtgenauigkeit.*

## Prompts entwerfen {#prompt-engineering}

Das Verhalten eines Modells steuerst du über die Prompts und Rollen, die du ihm gibst, ohne es neu zu trainieren.

- Ein **System-Prompt** legt Rolle, Regeln und Beschränkungen des Modells fest, bevor Nutzereingaben eintreffen.
- Ein **Nutzer-Prompt** ist die Eingabe, die eine Person während der Konversation liefert.
- Eine **Systemrolle** weist die Persona oder Funktion zu, die das Modell einnehmen soll, etwa ein strenger Sicherheitsprüfer oder ein hilfreicher Tutor.
- Eine **Prompt-Vorlage** ist eine wiederverwendbare, parametrisierte Struktur für konsistente Ein- und Ausgaben. Sie ist keine Autorisierungsgrenze.

Auch die Anzahl der Beispiele im Prompt prägt die Antwort:

| Technik | Anzahl der Beispiele |
|-----------|----------------|
| **Zero-Shot-Prompting** | Keine, das Modell stützt sich auf vorheriges Training |
| **Prompt mit einem Beispiel (One-Shot)** | Ein einzelnes Beispiel zum Nachahmen |
| **Multi-Shot-Prompting** | Mehrere Beispiele, um das Muster zu zeigen |

Prompt-Vorlagen und System-Prompts lenken das Verhalten. Erzwinge Zugriffs- und Werkzeugberechtigungen außerhalb des Modells. Prüfe nicht vertrauenswürdige Eingaben auf Anweisungsüberschreibung.

### Prüfen, was das Modell aus Beispielen übernimmt (Ziel 1.1)

Eine Ticketzusammenfassung verlangt das Feld `owner`. Der Systemprompt fordert `unknown`, wenn das Ticket niemanden als zuständig nennt. Verwenden Sie für jeden Vergleich dasselbe Modell, dieselbe Regel und dasselbe unbekannte Ticket. In den vorgegebenen Ausgaben liefert der Prompt ohne Beispiel `unknown`. Mit einem Beispiel kopiert das Modell `NetOps`, obwohl im Ticket keine Zuständigkeit steht. Mit je einem Beispiel mit und ohne Zuständigkeit liefert es für dieses Ticket `unknown`. Werten Sie die erste und dritte Ausgabe als korrekt. Testen Sie vor der Übernahme der Vorlage neue Tickets mit und ohne Zuständigkeit.

## Datenverarbeitung für KI

Modelle sind nur so gut wie ihre Daten. Deshalb verwaltest und prüfst du sie in jedem Schritt.

- **Datenbereinigung** korrigiert oder entfernt ungenaue, unvollständige und doppelte Datensätze.
- **Datenverifikation** bestätigt vor dem Training, dass Daten korrekt und zwecktauglich sind.
- **Daten-Lineage** dokumentiert den Weg der Daten von der Herkunft durch jede Transformation.
- **Daten-Provenienz** legt fest, woher Daten ursprünglich stammen und wie sie erzeugt wurden.
- **Datenintegrität** stellt sicher, dass Daten über ihre gesamte Lebensdauer korrekt und unverändert sind.
- **Datenaugmentation** erweitert einen Datensatz durch veränderte Kopien vorhandener Datensätze.
- **Datenausgleich** passt Klassenanteile an, damit das Modell nicht zugunsten der Mehrheitsklassen verzerrt wird.

*Lineage und Provenienz werden oft verwechselt. Provenienz ist die Herkunft, Lineage ist der gesamte Weg einschließlich jeder Änderung unterwegs.*

**Datenlecks zwischen Teilmengen vermeiden (1.2 und 1.3).** Gruppiere zusammengehörige Einträge nach Vorfall, bevor du Trainings-, Validierungs- und Testdaten trennst. Beschränke bei diesem Vergleich die Datenerweiterung und den Klassenausgleich auf den Trainingssatz. Bewahre realistische Klassenhäufigkeiten für die Schlussprüfung. Landen zwei Versionen desselben Tickets in verschiedenen Teilmengen, gruppiere neu und wiederhole die Auswertung.

## Datentypen

Daten kommen in drei Formen, und die Form bestimmt, wie du sie speicherst und verarbeitest.

| Typ | Struktur | Beispiel |
|------|-----------|---------|
| **Strukturiert** | Starres Schema aus Zeilen und Spalten | Eine relationale Datenbanktabelle |
| **Halbstrukturiert** | Tags oder Schlüssel, aber kein festes Schema | JSON, XML oder Protokolldateien |
| **Unstrukturiert** | Kein vordefiniertes Modell | Freitext, Bilder, Audio oder Video |

## Fundierung mit RAG

Damit Ausgaben korrekt und aktuell bleiben, fundierst du ein Modell in vertrauenswürdigem externen Wissen, statt dich nur auf das während des Trainings Gelernte zu verlassen.

- **Retrieval-augmentierte Generierung (RAG)** ruft zur Abfragezeit relevante Dokumente ab und übergibt sie dem Modell, damit dessen Antwort in deinen vertrauenswürdigen Quellen fundiert ist.
- **Embeddings** sind numerische Vektordarstellungen von Daten, die Bedeutung erfassen. Ähnliche Elemente liegen im Vektorraum deshalb nah beieinander.
- Ein **Vektorspeicher** ist eine Datenbank aus Embeddings, die schnelle Ähnlichkeitssuche unterstützt, um den relevantesten Inhalt für eine Abfrage zu finden.
- **Wasserzeichnung** bettet eine verborgene, erkennbare Markierung ein, um KI-generierte Inhalte zu kennzeichnen oder ein Modell zu kennzeichnen.

**Was sagt ein fehlendes Wasserzeichen aus (1.2)?** Ein Detektor findet in der komprimierten Kopie eines Schulungsvideos keine Markierung. Vermerke „keine Markierung erkannt“ und fordere Originaldatei und Herkunftsnachweis an. Ein Generator außerhalb des Markierungssystems oder ein übersehenes Zeichen ergäben denselben Befund. [NIST-Leitfaden zu signierten Herkunftsnachweisen](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) erläutert den Einfluss von Bearbeitungen auf die Erkennung.

*RAG verringert Halluzinationen, weil das Modell Fakten zum Zitieren erhält. Die abgerufenen Dokumente werden aber zu einer neuen Angriffsfläche. Vergiftete Quelldokumente fließen direkt in die Antwort.*

### Prüfe die Aussage eines signierten Herkunftsnachweises {#verify-signed-media-provenance}

Eine Prüferin erhält zwei Kopien eines synthetischen Schulungsvideos. Bei Kopie A bestätigt das Prüfwerkzeug, dass der signierte Herkunftsnachweis zur Datei gehört. Der Unterzeichner steht auf der Liste freigegebener Herausgeber. Der Nachweis beschreibt eine gestellte Szene. Kopie B wurde separat komprimiert und hochgeladen. Ihr Herkunftsnachweis fehlt.

Dokumentiere für A die bestätigte Bindung, den freigegebenen Unterzeichner und die Angabe zur gestellten Szene. Lasse die Herkunft von B unverifiziert und fordere das Original oder einen dokumentierten Bezug zur freigegebenen Version an. Verlange unabhängige Belege, bevor du eines der Videos als Nachweis eines realen Ereignisses wertest. [NIST-Leitfaden zu signierten Herkunftsnachweisen](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## Der sichere KI-Lebenszyklus

Sicherheit ist kein Schritt, den du am Ende anhängst. Du baust sie in jede Phase des Modellentwicklungs-Lebenszyklus ein, von der ersten Geschäftsfrage bis zum laufenden Betrieb.

| Phase | Was passiert | Sicherheitsfokus |
|-------|--------------|----------------|
| **Geschäftsanwendungsfall** | Problem definieren und prüfen, ob es echte Anforderungen erfüllt | Projekt vor Ausgaben an Unternehmensziele ausrichten |
| **Datenerfassung** | Daten sammeln, aus denen das Modell lernt | Vertrauenswürdigkeit und Echtheit jeder Quelle prüfen |
| **Datenvorbereitung** | Daten bereinigen, beschriften, ausgleichen und transformieren | Integrität schützen und sensible Felder früh entfernen |
| **Modellentwicklung/-auswahl** | Modell bauen oder auswählen | Fremdmodelle und Bibliotheken auf Lieferkettenrisiko prüfen |
| **Modellbewertung** | Genauigkeit, Verzerrung und Robustheit messen | Gegen gegnerische Eingaben testen, nicht nur gegen saubere Daten |
| **Bereitstellung** | Modell in den Produktivbetrieb bringen | Zugriffskontrollen, Leitplanken und Verschlüsselung anwenden |
| **Validierung** | Bestätigen, dass das bereitgestellte Modell wie vorgesehen arbeitet | Prüfen, ob es generalisiert und Anforderungen im Betrieb erfüllt |
| **Überwachung und Wartung** | Das laufende Modell über die Zeit beobachten | Drift, Missbrauch, Kostenausschläge und sinkende Genauigkeit erkennen |
| **Feedback und Iteration** | Ergebnisse aus der Praxis in Verbesserungen einfließen lassen | Die Rückkopplung gegen Vergiftung und Verzerrung absichern |

*Die Prüfung formuliert viele Fragen als "in welcher Phase sollte diese Kontrolle greifen?". Ordne jede Kontrolle ihrer Lebenszyklusphase zu, statt Kontrollen isoliert auswendig zu lernen.*

Bei der Wahl deiner Datenquellen zählen zwei Eigenschaften am meisten:

- **Vertrauenswürdigkeit** bedeutet, dass die Quelle zuverlässig und frei von bösartigen oder minderwertigen Datensätzen ist.
- **Echtheit** bedeutet, dass die Daten echt sind und nicht gefälscht oder unterwegs manipuliert wurden.

## Menschenzentrierte Gestaltung von KI-Systemen {#menschzentriertes-ki-design}

Verantwortungsvolle KI lässt Menschen die Kontrolle über folgenreiche Entscheidungen. Die Lernziele nennen drei Stufen menschlicher Beteiligung.

- **Human-in-the-Loop** setzt eine Person in den Entscheidungsweg, um bestimmte KI-Ausgaben zu prüfen oder zu genehmigen, bevor sie wirksam werden.
- **Menschliche Aufsicht** ist die breitere, laufende Überwachung des Gesamtverhaltens und der Ergebnisse eines Systems.
- **Menschliche Validierung** lässt eine Person bestätigen, dass die Ausgabe eines Modells korrekt ist, bevor sie vertraut oder verwendet wird.

*Nutze Human-in-the-Loop, wenn eine einzelne Entscheidung eine Freigabe braucht, und menschliche Aufsicht, wenn du das System als Ganzes steuerst. Der Unterschied zeigt sich in diesem Bereich und in Bereich 4.*

## KI-Ergebnisse ohne Übertreibung einordnen

Die Begriffe überschneiden sich und bilden keine strenge Hierarchie. Statistisches Lernen umfasst viele Methoden, darunter häufig maschinelles Lernen. Generative KI bezeichnet eine Aufgabenfamilie. Transformer und GANs sind Modellarchitekturen. Generative Systeme kommen auch ohne beide aus.

Ein LLM erzeugt aus Eingabe und erlernten Parametern eine wahrscheinliche Fortsetzung. Flüssige Sprache belegt weder korrekte Schlüsse noch aktuelle Fakten oder Zugriff auf eine zugelassene Quelle. Beurteile vor der Nutzung Aufgabe, Belege und Folgen. Ein Prompt oder eine Rolle ändert Anweisungen, erzwingt aber weder Berechtigungen noch Vertraulichkeit.

RAG ergänzt den Kontext um abgerufene Inhalte, garantiert aber weder korrekte Fakten noch Quellenangaben. Prüfe Verantwortliche, Aktualität, Zugriffsrechte und Abrufqualität. Behandle Texte wegen möglicher schädlicher Anweisungen oder manipulierter Aussagen als nicht vertrauenswürdig. Prüfe Rechte beim Abruf und fordere konkrete Fundstellen, wenn Belege wichtig sind.

Die Validierung mit zurückgehaltenen Daten prüft vor der Freigabe die Verallgemeinerung. Prüfe im Betrieb, ob die Einstellungen zum genehmigten Modell passen, ob sich das Verhalten ändert und ob Nutzer unsichere Ausgaben auslösen. Dokumentiere Datenaufteilung, Testbedingungen und Akzeptanzschwelle für den Geltungsbereich des Ergebnisses.

## Deepfakes und strukturierte Datenformate einordnen (Lernziele 1.1 und 1.2)

Generative gegnerische Netzwerke (GANs) erzeugen synthetische Medien und Deepfakes. Auch Diffusionsmodelle und andere generative Modelle erstellen oder verändern Medien. Die Modellfamilie liefert Kontext, beweist aber keine Echtheit von Bildern, Stimmen oder Videos.

JSON und XML erlauben Schemata und Validierung ohne universelles Pflichtschema. Mit JSON Schema und XML Schema legst du Struktur, Typen und Einschränkungen pro Anwendung fest. Prüfe gegen das vom Zielsystem erwartete Schema und bewahre fehlerhafte oder unerwartete Eingaben zur sicheren Analyse auf.

## Version der abgerufenen Quelle prüfen (1.2)

Vergleiche im [Offline-Freigabelabor (auf Englisch)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab) die Anfrage `public-guide` mit der Liste freigegebener Dokumente. Die Antwort klingt plausibel. Das Modell erhielt den Supportleitfaden in Version r2, obwohl die Richtlinie r3 verlangt.

Halte die Anfrage, die Dokument-ID sowie die beobachtete und die freigegebene Version fest. Lass die für den Abruf verantwortliche Person bestätigen, welche Fassung das Modell erhalten hat. Die Dokument-ID bezeichnet das Dokument, die Version die konkrete Fassung. Erwarte im Wiederholungstest `support-guide` in Version r3 und eine Antwort über den freigegebenen Pfad.

## Nächste Schritte

Mit den Grundlagen im Rücken geht es weiter zu [KI-Systeme absichern](/secai-plus/securing-ai-systems/), um Modelle gegen gegnerische Angriffe zu verteidigen, dann zu [KI-gestützter Sicherheit (auf Englisch)](https://simeononsecurity.com/secai-plus/ai-assisted-security/), um KI für die Verteidigung einzusetzen. Kehre zum [CompTIA SecAI+ Kurs (auf Englisch)](https://simeononsecurity.com/secai-plus-start/) zurück und lies die [Tipps zum Bestehen von CompTIA-Prüfungen](/articles/tips-and-tricks-for-passing-comptia-exams/).
