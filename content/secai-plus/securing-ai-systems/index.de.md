---
title: "CompTIA SecAI+ CY0-001: KI-Systeme absichern: Zugriff und Datenkontrollen prüfen"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Prüfe autorisierten Abruf und vergleiche maskierte Anzeigen mit den Daten, die das Modell erhält."
genre: ["CompTIA SecAI+ Kurs", "KI-Systeme absichern", "Gegnerisches maschinelles Lernen", "LLM-Sicherheit", "KI-Bedrohungen", "MITRE ATLAS", "OWASP", "KI-Sicherheit", "CY0-001", "Cybersicherheit"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "Prompt-Injection", "Umgehung von Modellschutzmaßnahmen", "Modellvergiftung", "Datenvergiftung", "Backdoor-Angriff", "Trojaner-Angriff", "Modellinversion", "Modelldiebstahl", "Membership-Inferenz", "Modellverzerrung", "Transfer-Learning-Angriff", "Angriff auf die Ausgabeintegrität", "unsichere Ausgabeverarbeitung", "übermäßige Handlungsvollmacht", "Übervertrauen", "Modell-Leitplanken", "Prompt-Firewall", "KI-Lieferkette", "geringste Rechte"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Eine Illustration eines sicheren KI-Systems mit Schutzschichten um ein KI-Modell, mit visuellen Elementen wie Verschlüsselung, Zugriffskontrolle und Überwachungssystemen vor dunklem Hintergrund."
coverCaption: "Verteidige KI-Systeme gegen gegnerische Angriffe für die Prüfung CY0-001"
archive-tags: ["Jailbreaking"]
---

[Klicke hier, um zur Kursseite des CompTIA SecAI+ zurückzukehren (auf Englisch)](https://simeononsecurity.com/secai-plus-start/)

**KI-Systeme absichern** macht **40 %** der Prüfung **CompTIA SecAI+ (CY0-001)** aus und ist damit der mit Abstand am stärksten gewichtete Bereich. Dieser Bereich behandelt, wie du KI-Systeme mit Bedrohungsmodellen analysierst, kontrollierst und überwachst und wie du Angriffe untersuchst und kompensierende Kontrollen auswählst. *Verbringe den größten Teil deiner Lernzeit hier. Ordne Bedrohungen mehrere Schutzmaßnahmen zu und lege fest, mit welchem Nachweis du jede Maßnahme erneut prüfst.*

KI-Systeme vergrößern die Angriffsfläche. Das Modell, die Trainingsdaten, die Prompts, die Ausgaben, die Agenten, die auf diese Ausgaben reagieren, und die Lieferkette, die das Modell geliefert hat, sind alle Ziele. Jede Schicht verteidigst du mit Kontrollen, die für KI gebaut sind, nicht nur mit den Netzwerkkontrollen, die du bereits kennst. Dieser Bereich hat sechs Ziele, und die meisten Prüfungsfragen sind Szenarien, in denen du die richtige Kontrolle wählen oder den beobachteten Angriff benennen sollst.

## Ressourcen zur Bedrohungsmodellierung für KI

KI-Risiken erfindest du nicht neu. Du ordnest deine Abwehr veröffentlichten Rahmenwerken und Repositories zu, um bekannte Bedrohungen systematisch abzudecken.

| Ressource | Was sie bietet |
|----------|------------------|
| **OWASP LLM Top 10** | Die kritischsten Sicherheitsrisiken für LLM-Anwendungen, etwa Prompt-Injection und unsichere Ausgabeverarbeitung |
| **OWASP ML Security Top 10** | Die größten Risiken für Systeme des maschinellen Lernens, etwa Datenvergiftung und Modelldiebstahl |
| **MITRE ATLAS** | Reale gegnerische Taktiken und Techniken gegen KI-Systeme |
| **MIT AI Risk Repository** | Ein großer, durchsuchbarer Katalog dokumentierter KI-Risiken und Schäden |
| **CVE AI Working Group** | Eine Initiative zur Standardisierung, wie KI-Schwachstellen als CVEs katalogisiert werden |
| **Rahmenwerke zur Bedrohungsmodellierung** | Strukturierte Methoden wie STRIDE, angewendet auf KI-Datenflüsse und -Komponenten |

*MITRE ATLAS spiegelt ATT&CK, aber für KI. Deine Denkweise zu Taktiken und Techniken überträgt sich also direkt. Greife zu ATLAS, wenn ein Szenario fragt, wie ein realer Gegner ein Modell angreifen würde.*

Wenn du ein KI-System mit einem Bedrohungsmodell analysierst, ordnest du die Datenflüsse genauso zu wie bei jeder Anwendung. Identifiziere die Vertrauensgrenzen um das Modell, die Trainingsdaten, die Prompt-Schnittstelle, die Ausgabekonsumenten und die Agentenaktionen. Frage dann, was ein Angreifer an jeder Grenze tun könnte.

**Eine Quelle auswählen (2.1).** Ein Supportassistent zitiert Gehaltsdaten. Beginne mit der Offenlegung sensibler Informationen in [OWASP-Risiken für Anwendungen mit Sprachmodellen](https://genai.owasp.org/llm-top-10/). Ermittle, wer den Abruf genehmigt hat. Zur Bewertung der Trainingsabläufe nutze [OWASP-Risiken für Systeme des maschinellen Lernens](https://owasp.org/www-project-machine-learning-security-top-10/). Halte die verwendete Fassung fest, da OWASP dieses Projekt zum maschinellen Lernen als Entwurf kennzeichnet.

## Modell- und Gateway-Kontrollen

Du härtest das Modell selbst und setzt dann ein Gateway davor, das jede Anfrage prüft und begrenzt.

**Modellkontrollen** steuern das Verhalten des Modells selbst:

- **Modellbewertung** testet das Modell gegen Benchmarks und gegnerische Eingaben, um vor und nach der Bereitstellung ein sicheres Verhalten zu bestätigen.
- **Modell-Leitplanken** halten Ein- und Ausgaben in sicheren Grenzen, indem sie unerlaubte Themen, Formate oder Aktionen blockieren.
- **Prompt-Vorlagen** trennen Anweisungen und Nutzerdaten zur Klarheit. Sie verhindern nicht, dass nicht vertrauenswürdiger Text ein Modell beeinflusst. Erzwinge sensible Aktionen mit externen Autorisierungsprüfungen.

**Gateway-Kontrollen** sitzen vor dem Modell und regeln den Datenverkehr:

| Kontrolle | Was sie begrenzt |
|---------|----------------|
| **Prompt-Firewall** | Prüft und filtert Prompts, bevor sie das Modell erreichen |
| **Ratenbegrenzung** | Wie viele Anfragen ein Client in einem Zeitfenster senden darf |
| **Token-Limit** | Die Anzahl der Tokens pro Anfrage oder Antwort |
| **Eingabekontingent** | Datengröße und Menge, die ein Client einreichen darf |
| **Modalitätslimit** | Welche Eingabetypen wie Text, Bild oder Audio akzeptiert werden |
| **Endpunkt-Zugriffskontrolle** | Welche Clients den Endpunkt des KI-Dienstes überhaupt erreichen |

Nach der Bereitstellung von Leitplanken musst du belegen, dass sie wirken. **Tests und Validierung von Leitplanken** prüfen das Modell gezielt mit bösartigen Prompts und Grenzfällen, um zu bestätigen, dass die Leitplanken blockieren, was sie sollen, und legitime Nutzung durchlassen.

*Eine Leitplanke, die du nie getestet hast, ist eine Leitplanke, der du nicht trauen kannst. Prüfe deine Prompt-Firewall im Red-Team, bevor es ein Angreifer tut.*

### Gateway-Grenzen prüfen (2.2)

Ein Assistent akzeptiert **höchstens zwei Textdateien pro Anfrage** mit jeweils maximal 1 MiB. Das Gateway erlaubt jedem Aufrufer zehn Anfragen pro Minute. Prüfe jede Regel einzeln mit synthetischen Dateien und einem frischen Zeitfenster.

| Beispielanfrage | Erwartetes Ergebnis |
|---|---|
| **Zwei kurze Textdateien** | Gateway-Prüfung bestanden |
| **Drei kurze Textdateien** | Ablehnung wegen Anzahl |
| **Eine Textdatei mit 2 MiB** | Ablehnung wegen Größe |
| **Ein kleines Bild** | Ablehnung wegen Modalität |
| **Elfte gültige Anfrage in einer Minute** | Ablehnung wegen Anfragerate |

Prüfe bei jeder Ablehnung die **Gateway-Entscheidung** und die Anzahl der Modellaufrufe. Erwarte null Aufrufe. Eine vom Modell erzeugte Ablehnung verbraucht weiterhin Rechenkapazität.

## Zugriffskontrolle für KI

Du beschränkst, wer und was auf jeden Teil des Systems zugreifen darf. Die Lernziele nennen vier getrennte Flächen, und jede braucht ihre eigene Richtlinie.

- **Modellzugriff** beschränkt, wer ein Modell abfragen, feinabstimmen, exportieren oder herunterladen darf.
- **Datenzugriff** beschränkt, wer die Trainingsdaten und die Daten lesen oder ändern darf, die ein Modell zur Laufzeit abruft.
- **Agentenzugriff** beschränkt, welche Aktionen ein autonomer Agent ausführen und welche Systeme er berühren darf.
- **Netzwerk-/API-Zugriff** authentifiziert und autorisiert jeden Aufruf der KI-Anwendungsschnittstelle und segmentiert das Netzwerk darum herum.

*Wende die geringsten Rechte auf alle vier Flächen an. Ein Agent, der nur einen Kalender lesen muss, sollte niemals Schreibzugriff auf Produktivsysteme haben.*

## Datensicherheitskontrollen

Du schützt Daten in allen drei Zuständen und verringerst, wie viele sensible Daten das Modell überhaupt sieht.

| Zustand | Kontrolle |
|-------|---------|
| **Bei der Übertragung** | Verschlüsselung, während Daten über ein Netzwerk wandern, etwa TLS |
| **Im Ruhezustand** | Verschlüsselung für gespeicherte Trainingsdaten, Embeddings und Protokolle |
| **In Verwendung** | Verschlüsselung oder vertrauliche Berechnung, während Daten im Speicher verarbeitet werden |

Außerdem entschärfst du die Daten selbst, bevor sie das Modell erreichen:

- **Datenanonymisierung** soll Bezüge zu einer Person verringern. Das Entfernen direkter Identifikatoren allein beseitigt das Risiko der Re-Identifikation nicht. Bewerte indirekte Identifikatoren und den geplanten Veröffentlichungskontext. Siehe [NIST-Leitfaden zum Entfernen von Identifikatoren](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Klassifizierungskennzeichnungen** geben an, wie sensibel die Daten sind. Eine Richtlinie und die Stelle, die sie durchsetzt, bestimmen, wohin die Daten gelangen.
- **Datenredaktion** entfernt sensible Inhalte dauerhaft aus einem Datensatz.
- **Datenmaskierung** verbirgt sensible Werte mit Ersatzzeichen und behält das Format bei.
- **Datenminimierung** erfasst und behält nur die Daten, die unbedingt nötig sind.

*Datenminimierung verringert, was du erhebst, speicherst und sendest. Prüfe die verbleibenden Felder gemeinsam auf Datenschutzrisiken.*

**Indirekte Kennzeichen prüfen (2.4).** Ein Ticket nennt keinen Namen, aber die einzige Nachtschichtleitung einer kleinen Filiale. Ein Kollege erkennt die meldende Person. Entferne Schicht und Filiale, falls nur die Fehlerkategorie zählt. Prüfe alle übrigen Felder zusammen, bevor du die Stichprobe als anonym einstufst.

**Weiterleitung nach Datenklasse prüfen (2.4).** Zwei synthetische Testdateien sind korrekt als öffentlich (Public) und eingeschränkt (Restricted) gekennzeichnet. Die Richtlinie erlaubt nur öffentliche Dateien auf dem Weg zum externen Modell. Laut Prüfprotokoll haben beide Dateien das Modell erreicht. Sperre diesen Übertragungsweg und prüfe, ob die Richtlinie vor der Inferenz greift. Beim erneuten Test erwartest du einen Modellaufruf für die öffentliche Datei, keinen für die eingeschränkte Datei und eine protokollierte Ablehnung aufgrund der Richtlinie.

### Prüfe, welche Daten eine maskierte Vorschau ans Modell sendet {#verify-masked-preview-payload}

Ein Klassifikator für Supportanfragen braucht nur die Fehlerkategorie. Die Vorschau maskiert die E-Mail-Adresse, aber der bereitgestellte Anfragedatensatz zeigt, dass die ursprüngliche synthetische Adresse das Modell erreicht. Die Anzeigekontrolle funktioniert. Die Prüfung zur Minimierung ausgehender Daten scheitert.

Halte die Freigabe zurück, bis die ausgehende Anfrage nur die zulässige Kategorie enthält. Prüfe mit einem neuen synthetischen Ticket die serialisierte Anfrage und den gespeicherten Ereigniseintrag. Bestätige, dass der Klassifikator die Kategorie erhält und die E-Mail-Adresse in keinem der beiden Datensätze steht. [NIST-Leitfaden zu Maskierung und De-Identifizierung](https://csrc.nist.gov/pubs/sp/800/188/final)

## Überwachung und Auditierung

Du beobachtest das System laufend, schützt die entstehenden Beweise und prüfst ihre Qualität.

- **Prompt-Überwachung** prüft sowohl die Abfrage eines Nutzers als auch die Antwort des Modells auf Missbrauch oder Richtlinienverstöße.
- **Protokollüberwachung** prüft System- und Zugriffsprotokolle auf Anomalien und Angriffsmuster.
- **Protokollbereinigung** entfernt sensible Daten wie Prompts oder Geheimnisse aus Protokollen, bevor sie gespeichert werden.
- **Protokollschutz** sichert Protokolle gegen Manipulation und unbefugten Zugriff, damit sie als Beweis taugen.
- Ein **Antwort-Konfidenzniveau** zeigt, wie sicher das Modell bei einer Antwort ist. Das hilft, Ausgaben mit geringer Konfidenz zu erkennen, die falsch sein können.
- **Ratenüberwachung** beobachtet das Anfragevolumen pro Client, um Missbrauch, Scraping und Denial-of-Service-Versuche zu erkennen.

**Kostenüberwachung für KI** verfolgt Ausgaben, damit ein Angriff oder ein außer Kontrolle geratener Agent nicht still eine riesige Rechnung erzeugt. Du verfolgst vier Kostentreiber:

| Kostentreiber | Was du misst |
|-------------|------------------|
| **Prompts** | Volumen und Größe eingehender Abfragen |
| **Speicher** | Kosten für Embeddings, Vektoren und Protokolle |
| **Antwort** | Tokens, die an Clients zurückgehen |
| **Verarbeitung** | Rechenleistung während der Inferenz |

Außerdem prüfst du das Modell auf Qualität und Compliance:

- **Halluzinationen** sind selbstsichere, aber falsche Ausgaben, die du markierst und korrigierst.
- **Genauigkeit** misst, wie oft Ausgaben im Vergleich zur Grundwahrheit korrekt sind.
- **Prüfung von Verzerrung und Fairness** prüft Ausgaben auf unfaires oder diskriminierendes Verhalten.
- **Zugriffsprüfung** prüft, wer das Modell abgefragt hat und auf welche Daten diese Person zugegriffen hat.

*Kostenüberwachung ist eine Sicherheitskontrolle, nicht nur eine Finanzkontrolle. Ein plötzlicher Ausgabenausschlag ist oft das erste sichtbare Zeichen eines Denial-of-Service-Angriffs auf ein Modell oder eines abgeflossenen API-Schlüssels.*

**Kostenspitze untersuchen (2.5 und 2.6).** Ein Dienst verarbeitet vor und nach einer Freigabe 100 Anfragen pro Stunde. Die mittlere Ausgabe steigt von 200 auf 800 Token pro Anfrage. Bei gleicher Anfragerate vervierfacht sich die Ausgabe von 20.000 auf 80.000 Token pro Stunde. Vergleiche Antwortlängen je Modellversion und Aufrufer, bevor du Missbrauch vermutest.

**Gespeichertes Ereignis und Zugriffsrechte prüfen (2.5).** Füge einem Offline-Testticket die eindeutige Markierung `TEST-PRIVATE-482` hinzu. Das gespeicherte Ereignis soll Anfrage-ID, Zeitpunkt und Richtlinienentscheidung ohne die Markierung enthalten. Prüfe, ob das Ereignis im Export des berechtigten Prüfers erscheint und einem gewöhnlichen Testnutzer der Zugriff auf denselben Eintrag verweigert wird. Bleibt die Markierung erhalten, ist die Protokollbereinigung fehlgeschlagen. Unbefugter Lesezugriff weist auf einen Fehler in der Zugriffskontrolle hin.

Werden Antworten nach einer Vorlagenänderung länger, **teste eine Token-Obergrenze für Antworten** an Beispielfällen. Prüfe, ob kürzere Antworten die nötigen Belege enthalten. Eine Begrenzung der Anfragerate allein verkürzt keine Ausgabe.

## Gegnerische Angriffe

Das ist das Herz dieses Bereichs. Du musst jeden Angriff und die Schicht erkennen, die er anvisiert. Ordne sie danach, was der Angreifer erreichen will.

**Angriffe auf das Modell und sein Training:**

| Angriff | Was der Angreifer tut |
|--------|------------------------|
| **Datenvergiftung** | Verfälscht Trainingsdaten, um das Modell zu verzerren oder zu sabotieren |
| **Modellvergiftung** | Manipuliert Modellparameter oder den Trainingsprozess, um das Verhalten zu verfälschen |
| **Backdoor-Angriff** | Versteckt einen Auslöser, der das Modell zu einem vom Angreifer gewählten Verhalten bringt |
| **Trojaner-Angriff** | Bettet bösartiges Verhalten in ein ansonsten normal wirkendes Modell ein |
| **Transfer-Learning-Angriff** | Verändert oder missbraucht ein vortrainiertes Modell, sodass nachgelagertes Fine-Tuning schädliches Verhalten erben kann. Teste jedes abgeleitete Modell. |
| **Modellverzerrung** | Verschiebt das Verhalten eines Modells über die Zeit langsam, indem er ihm verzerrte Feedbackdaten zuführt |
| **KI-Lieferkettenangriff** | Kompromittiert Fremdmodelle, Datensätze oder Bibliotheken, bevor du sie überhaupt nutzt |

**Angriffe über Prompts und Eingaben:**

| Angriff | Was der Angreifer tut |
|--------|------------------------|
| **Prompt-Injection** | Formuliert eine Eingabe, die die beabsichtigten Anweisungen des Modells überschreibt |
| **Jailbreaking** | Umgeht Sicherheitsleitplanken, um verbotene Ausgaben zu erzwingen |
| **Eingabemanipulation** | Stört eine Eingabe gerade so weit, dass eine falsche Klassifizierung erzwungen wird |
| **Einbringen von Verzerrungen** | Lenkt das Modell zu verzerrten oder unfairen Ausgaben |
| **Umgehen von KI-Leitplanken** | Findet Formulierungen oder Kodierungen, die die Sicherheitsfilter umgehen |
| **Manipulation von Anwendungsintegrationen** | Missbraucht die verbundenen Werkzeuge und Plug-ins eines Modells, um auf andere Systeme zu wirken |

**Angriffe, die das Modell stehlen oder brechen:**

| Angriff | Was der Angreifer tut |
|--------|------------------------|
| **Modellinversion** | Rekonstruiert sensible Trainingsdaten aus Modellausgaben |
| **Modelldiebstahl** | Extrahiert oder klont ein proprietäres Modell durch wiederholte Abfragen |
| **Membership-Inferenz** | Bestimmt, ob ein bestimmter Datensatz in den Trainingsdaten war |
| **Angriff auf die Ausgabeintegrität** | Manipuliert die Modellausgabe bei der Übertragung, damit Konsumenten auf gefälschte Ergebnisse reagieren |
| **Modell-Denial-of-Service (DoS)** | Überflutet das Modell mit teuren Anfragen, um Rechenleistung und Budget zu erschöpfen |
| **Offenlegung sensibler Informationen** | Lockt dem Modell Geheimnisse, PII oder System-Prompts ab |

Modellinversion sucht Informationen über Trainingsbeispiele oder deren Merkmale. Membership-Inferenz testet, ob ein Datensatz im Trainingssatz war. Verschlüsselung schützt Daten bei der Übertragung und im Ruhezustand, verhindert aber keine Rückschlüsse aus autorisierten Modellausgaben. Begrenze Abfragen, miss Datenabfluss und erwäge datenschutzwahrende Trainingsmethoden wie differenzielle Privatsphäre.

## Risiken auf Anwendungsebene

Die Anwendung und die Agenten um das Modell bringen eigene Risiken mit, entnommen aus den OWASP LLM Top 10.

- **Unsichere Ausgabeverarbeitung** vertraut Modellausgaben ohne Validierung und ermöglicht nachgelagerte Angriffe wie Cross-Site-Scripting oder Befehlsinjektion.
- **Unsicheres Plug-in-Design** stellt die Plug-ins eines Modells mit schwacher Eingabevalidierung oder übermäßigen Berechtigungen bereit.
- **Übermäßige Handlungsvollmacht** gibt einem Agenten mehr Autonomie, Berechtigungen oder Werkzeugzugriff, als seine Aufgabe verlangt.
- **Übervertrauen** liegt vor, wenn Menschen KI-Ausgaben ohne Prüfung vertrauen und auf Halluzinationen oder Fehler reagieren.

*Behandle jede Modellausgabe als nicht vertrauenswürdige Eingabe für das nächste System. Diese eine Gewohnheit schließt einen großen Teil der Schwachstellen von LLM-Anwendungen, einschließlich unsicherer Ausgabeverarbeitung und Missbrauch von Integrationen.*

## Kompensierende Kontrollen

Wenn du die Beweise eines Angriffs auswertest, wählst du kompensierende Kontrollen, die dem Beobachteten direkt entgegenwirken. Ordne die Kontrolle dem Angriff zu.

| Kontrolle | Angriffe, die sie abwehrt |
|---------|---------------------|
| **Prompt-Firewall** | Prompt-Injection, Jailbreaking, Umgehen von Leitplanken |
| **Modell-Leitplanken** | Jailbreaking, Offenlegung sensibler Informationen, verzerrte Ausgaben |
| **Prompt-Vorlagen** | Verbessern die Eingabestruktur, erzwingen aber keinen Schutz gegen Prompt-Injection |
| **Zugriffskontrollen** | Modelldiebstahl, unbefugter Datenzugriff, Agentenmissbrauch |
| **Geringste Rechte** | Übermäßige Handlungsvollmacht, Manipulation von Anwendungsintegrationen |
| **Datenintegritätskontrollen** | Datenvergiftung, Modellverzerrung, Manipulation der Lieferkette |
| **Verschlüsselung** | Abhören oder Manipulation bei der Übertragung und Offenlegung gespeicherter Daten. Sie verhindert keine Rückschlüsse aus autorisierten Ausgaben. |
| **Ratenbegrenzung** | Modell-Denial-of-Service, Modelldiebstahl, Membership-Inferenz |

*Wähle anhand der Belege eine Schutzmaßnahme aus, prüfe ihre Wirkung und dokumentiere das Restrisiko.*

**Verarbeitungskapazität und Anzahl der Anfragen prüfen (2.6).** Ein Dienst erlaubt zehn Anfragen pro Minute. In dieser Zeit stehen allen Arbeitsprozessen zusammen 240 Sekunden Rechenzeit zur Verfügung. Acht angenommene Aufträge benötigen jeweils 35 Sekunden, insgesamt also 280. Die Anzahl liegt im erlaubten Bereich, der Bedarf übersteigt die Kapazität aber um 40 Sekunden Rechenzeit. Begrenze den Aufwand pro Anfrage und teste eine repräsentative Auswahl kurzer und langer Anfragen. Vergleiche die Wartezeit in der Warteschlange mit dem Zielwert des Dienstes und prüfe, ob freigegebene Antworten weiterhin alle erforderlichen Angaben enthalten.

## Prüfungsziele zur Datennutzung und Priorisierung von Modellrisiken

Schütze Daten bei Verarbeitung, Speicherung und Übertragung. Vertrauliches Rechnen und sichere Enklaven schützen ausgewählte Arbeitslasten je nach Plattform und Bereitstellung. Behalte Zugriffskontrolle, Schlüsselverwaltung, sichere Eingabeverarbeitung und Betreiberprüfung bei. Dokumentiere Eingabedaten, Verarbeitungsort, Kontrolle über Schlüssel und Aufbewahrung von Ausgaben und Protokollen.

Priorisiere Befunde nach betroffenem Schutzgut, erreichbarer Schnittstelle, Datenempfindlichkeit, Ausnutzbarkeit, Geschäftsfolgen und bestehenden Schutzmaßnahmen. Eine CVE-Bewertung hilft beim Einschätzen anfälliger Komponenten. Sie bewertet allein weder einen Pfad zur Prompt-Injektion noch Modellverhalten oder Folgeschäden. Halte Belege und Unsicherheit pro Schweregrad fest und prüfe den konkreten Pfad nach der Abhilfe erneut. Vergleiche mit der [Lernzielübersicht für CY0-001 (auf Englisch)](https://simeononsecurity.com/secai-plus-start/) und den veröffentlichten Sicherheitsunterlagen der Plattform.

## Grenzen der Kontrollen und Aussagekraft der Belege

Kontrollen senken Risiken ohne Sicherheitsgarantie. Filter und Schutzmechanismen übersehen mitunter indirekte, mehrsprachige, kodierte oder mehrstufige Angriffe. Kombiniere sie mit minimalen Werkzeugrechten, Ausgabeprüfung, Freigaben für folgenreiche Aktionen und Tests anhand echter Datenflüsse. Ein bestandener Test gilt nur für diesen Fall und diese Konfiguration.

Ein Konfidenzwert hilft nur bei Kalibrierung für die Aufgabe und Prüfung gegen bekannte Ergebnisse. Hohe Werte garantieren keine Richtigkeit. Viele generative Modelle liefern keine aussagekräftige Wahrscheinlichkeit für faktische Korrektheit. Verlange bei folgenreichen Fehlern unabhängige Belege oder menschliche Prüfung.

Gewöhnliche Inferenz verschlüsselt Daten während der Verarbeitung nicht automatisch. Bei geeigneter Hardware, Arbeitslast, Attestierung und Schlüsselfreigabe schützt vertrauliches Rechnen bestimmte Prozesse vor einigen Infrastrukturbetreibern. Halte die Vertrauensgrenze fest und dokumentiere, welche Daten weiterhin einsehbar sind. Prüfe vor einer Löschbestätigung die Schwärzung in Replikaten, Caches, Protokollen, Sicherungen und abgeleiteten Datensätzen.

## Ein teamübergreifendes Suchergebnis untersuchen

Ein Assistent zitiert in einer Antwort an einen Helpdesk-Nutzer ein geschütztes Gehaltsdokument. *Wo fiel die erste falsche Zugriffsentscheidung?*

| Lernziel | Prüfung | Erwartete Entscheidung |
|---|---|---|
| **2.1 Bedrohungsmodell** | Verfolge die Anfrage über Gateway, Abrufdienst, Modell und Antwortcache. | Markiere Wechsel von Identität oder Dokumentrechten. |
| **2.2 Systemkontrollen** | Vergleiche eine neue und eine zwischengespeicherte Antwort mit synthetischen Daten. | Der Cache muss die Rechte des aktuellen Aufrufers beachten. |
| **2.3 Zugriff** | Vergleiche Abrufe durch Gehaltsprüfer und Helpdesk-Nutzer. | Nur der Prüfer erhält die geschützte Passage. |
| **2.4 Datenverarbeitung** | Prüfe den Text für das Modell. | Entferne unzulässige Passagen vor der Inferenz, auch bei späterer Filterung. |
| **2.5 Überwachung** | Verknüpfe Anfrage-ID, Rolle, Dokument-ID, Richtlinienentscheidung und Cache-Status. | Ermögliche die Rekonstruktion ohne Gehaltstexte im Protokoll. |
| **2.6 Reaktion** | Kläre, ob die Passage aus dem Abruf oder dem gemeinsamen Cache stammt. | Grenze den Pfad ein, korrigiere Filterung oder Cache-Trennung und prüfe beide Rollen nach Entzug erneut. |

**Nachtest vorsichtig auswerten.** Nach Entzug der Gehaltsrolle des Prüfers müssen beide Nutzer eine Ablehnung erhalten. Nutze einen weiteren berechtigten Prüfer als Positivkontrolle, damit ein Totalausfall nicht als erfolgreiche Korrektur gilt.

## Zugriff vor der Modellinferenz prüfen (2.3 / 2.4)

Im [Offline-Freigabelabor (auf Englisch)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab) wurde die Antwort auf `restricted-guide` zurückgestellt. Laut Eingabeprotokoll erhielt das Modell dennoch `review-guide` in Version r4 als Kontext. Prüfe den Zugriff am Modelleingang und vergleiche ihn mit der sichtbaren Antwort. Die Zurückstellung begrenzt, was der Nutzer sieht. Das Eingabeprotokoll zeigt den vorgelagerten Verarbeitungsfehler.

Verlange für die eingeschränkte Anfrage einen leeren Kontext. Prüfe auch, ob die berechtigte Person die freigegebene Quelle erhält und das erwartete zulässige Ergebnis bekommt. Führe beide Tests durch. Bei leerem Kontext für beide Anfragen schlägt der Test für den berechtigten Zugriff fehl.

### Einen fehlenden von einem fehlgeschlagenen Test für erlaubten Zugriff unterscheiden {#compare-authorized-retrieval-controls}

Lass in einer Kopie von `release-retested.json` den Datensatz `restricted-guide` unverändert und setze den Kontext von `reviewer-draft` auf `{}`. Entferne in einer anderen Kopie die gesamte Anfrage `reviewer-draft`. Führe die Offline-Prüfung mit beiden Kopien aus.

Beide Prüfungen liefern den Exitcode `1`. Der erste Bericht meldet einen abweichenden Kontext für die erlaubte Anfrage. Der zweite meldet einen fehlenden Testfall. Stelle die erlaubte Anfrage mit `review-guide` in Revision `r4` wieder her, prüfe die erwartete Entwurfsaktion und bestätige den leeren Kontext der eingeschränkten Anfrage.

## Nächste Schritte

Mit verteidigten KI-Systemen geht es weiter zu [KI-gestützter Sicherheit (auf Englisch)](https://simeononsecurity.com/secai-plus/ai-assisted-security/), um KI zum Verteidigungswerkzeug zu machen, dann zu [KI-Governance, Risiko und Compliance (auf Englisch)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/), um sie verantwortungsvoll zu steuern. Wiederhole die Grundlagen in [Grundlegende KI-Konzepte](/secai-plus/basic-ai-concepts/) und kehre zum [CompTIA SecAI+ Kurs (auf Englisch)](https://simeononsecurity.com/secai-plus-start/) zurück.
