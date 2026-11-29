---
title: "Liefert der Trainingsnachweis von NEB wissenschaftlich brauchbare Ergebnisse?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Bewerte die Blockchain von NEB anhand ihrer Kepler- und TESS-Modelle, eines fehlgeschlagenen Kontrolltests mit lichtschwachen Sternen und der Nachweise, die für einen dauerhaften wissenschaftlichen Einsatz nötig sind."
genre: ["Blockchain", "Maschinelles Lernen", "Astronomie"]
tags: ["Neural Engine Byte", "NEB-Trainingsnachweis", "Kepler", "TESS", "Klassifikatoren für die Astronomie", "Nachweis nützlicher Arbeit"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Vergleich von 56 als Bedeckung markierten Signalen in realen Lichtkurven mit 319 Markierungen in der Kontrolle mit umgekehrtem Vorzeichen."
coverCaption: ""
---

Neural Engine Byte (NEB) erzeugt **Modelle, die sich unabhängig prüfen lassen**. Der aussagekräftigste veröffentlichte Test zeigt zugleich, wo das Modell an seine Grenzen stößt. In Teleskopsignalen, die vom Training ausgeschlossen waren, erkannte das Modell von NEB für den Transiting Exoplanet Survey Satellite (TESS) 223 von 250 Bedeckungen. In einer Stichprobe lichtschwächerer Sterne markierte dasselbe Modell bei einer Rauschkontrolle mehr Bedeckungen als in den realen Beobachtungen. Für Astronomen rechtfertigen diese Ergebnisse einen Test des kostenlosen Modells. Wer als Miner die Stromkosten über Jahre abwägt, hat damit noch keinen Nachweis für eine Nachfrage nach den Ergebnissen. [TESS-Experiment und Kontrolltest des Projekts](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Was der Trainingsnachweis von NEB nach einem Block hinterlässt

Der **Trainingsnachweis** knüpft die Berechtigung für eine Mining-Belohnung an eine Berechnung mit Trainingsdaten. NEB rechnet mit ganzen Zahlen, damit andere Netzwerkknoten das Ergebnis exakt reproduzieren. Die Hashfunktion BLAKE3 erzeugt aus dem Ergebnis und dem Schlüssel des Versuchs ein numerisches Los. Erfüllt das Los den leichter erreichbaren Zielwert des Netzwerks, zählt der Versuch als gültiger Share. Erfüllt das Los den strengeren Blockzielwert, darf der Miner einen Block vorschlagen. [Regeln für NEB-Shares](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

Das Hauptnetz von NEB startete am 18. November 2026 mit zwei **Klassifikatoren**, kleinen neuronalen Netzen, die darauf trainiert wurden, Signale Kategorien zuzuordnen. Das Kepler-Modell unterscheidet mögliche Planetentransits von falsch positiven Signalen. Bei einem Transit sinkt die beobachtete Helligkeit eines Sterns, wenn ein Objekt vor ihm vorbeizieht. Das TESS-Modell trennt Signale, die auf Bedeckungen hindeuten, von unbrauchbaren Signalen. Jedes Modell hat eigene Gewichte, also die beim Training erlernten Zahlenwerte. Die Blöcke verwenden abwechselnd die beiden Datensätze. [Spezifikation des Hauptnetzes](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Modellarchitektur](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| Von der GPU zum wiederverwendbaren Modell | Was das Protokoll festlegt |
|---|---|
| **Versuch** | Ein Blockheader-Kandidat bestimmt 16 Datenbeispiele. Ihr Trainingsgradient, aus dem sich eine vorgeschlagene Anpassung der Gewichte ergibt, fließt in die Berechnung eines Loses ein. |
| **Share für die Blockchain** | Ein Los, das den Share-Zielwert des Netzwerks erfüllt, kommt für die Aufnahme infrage. Die leichter zu erreichenden Shares für die Abrechnung im Pool dienen einem anderen Zweck. |
| **Modellaktualisierung** | Ein Block listet die qualifizierten Shares aus der vorherigen Runde auf. Die Knoten berechnen deren Beitrag nach und aktualisieren die zugehörigen Gewichte. Bei einer leeren Liste bleiben die Gewichte unverändert. |
| **Export** | Ein Knoten stellt Modelldaten über seinen Aufruf `getmodel` bereit. Forschende verwenden gespeicherte Modellstände, um separate Beobachtungen zu bewerten und Methoden zu vergleichen. |

Für die Bewertung der Stromkosten ist dieser Unterschied wichtig. Bei einem festen Modellstand speichern Miner die exakten Berechnungsergebnisse für einzelne Datenbeispiele zwischen und verwenden sie in späteren Versuchen erneut. Mehr Versuche erhöhen die Gewinnchancen. Der Lernfortschritt wächst dadurch nicht zwangsläufig im selben Verhältnis. Der Konsens prüft die Berechnung. Eine **unabhängige Validierung** misst den wissenschaftlichen Nutzen. [Regeln für Shares und Modellaktualisierungen](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Whitepaper zur Wiederverwendung und zu den Annahmen](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Schnittstelle der Netzwerkknoten](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## Wo das astronomische Ergebnis Bestand hat

Das Projekt prüfte den bei **Block 11.457** gespeicherten Stand seines TESS-Modells anhand von 1.860 Signalen, die vom Training ausgeschlossen waren. Eine einfache Regel, die jedes Signal als unbrauchbar einstuft, liegt in 86.6 % der Fälle richtig, weil unbrauchbare Signale in der Stichprobe überwiegen. NEB erreichte 95.0 %. Die Anzahl der Fehler ist aussagekräftiger als die Gesamtquote. [TESS-Auswertung und Datenaufbereitung](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| Signale außerhalb der Trainingsdaten | Ergebnis |
|---|---:|
| **Bekannte Bedeckungen erkannt** | 223 von 250 |
| **Bekannte Bedeckungen übersehen** | 27 von 250 |
| **Unbrauchbare Signale zur Prüfung markiert** | 66 von 1.610 |
| **Anteil der Markierungen, die einer bekannten Bedeckung entsprechen** | 223 von 289, rund 77 % |

Bei **1.977 lichtschwächeren Sternen**, deren Daten mit einer anderen Verarbeitungskette aufbereitet wurden, zeigte ein Kontrolltest eine Schwäche. Das Team kehrte das Vorzeichen jeder Helligkeitskurve um. Aus einem echten Helligkeitseinbruch wird so eine Helligkeitsspitze. Trotzdem stufte das Modell in den umgekehrten Kurven 319 Signale als Bedeckungen ein, in den realen Kurven dagegen nur 56. Würden Astronomen bei dieser Stichprobe jede Modellmarkierung prüfen, ginge knappe Prüfzeit verloren. [Kontrolltest mit lichtschwachen Sternen](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

Anschließend untersuchte das Projekt die zugrunde liegenden Bildpixel, um den Ursprung eines Helligkeitsabfalls zu bestimmen. Aus zwei Durchläufen meldete das Team **sechs Bedeckungsveränderliche**, also Doppelsternsysteme, in denen die Sterne voreinander vorbeiziehen. Fünf waren bereits katalogisiert. Die Prüfung der Bildpixel lieferte die entscheidenden Belege. Das separate Programm `neb-sky` durchsucht weitere Lichtkurven auf CPU-Threads. Auch die Mining-Programme des Projekts bieten diese Suche als zuschaltbare Funktion an. Aus dem Mining eines Blocks allein lässt sich keine Teilnahme an dieser Suche ableiten. [Ergebnisse des Projekts](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Veröffentlichung der Himmelssuche](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## Was würde NEB langfristig tragfähig machen?

- **Wissenschaftlicher Einsatz.** Gib einem unabhängigen Team ein eingefrorenes Modell, Sterne, deren Daten das Modell im Training noch nie gesehen hat, und ein festes Prüfbudget. Vergleiche die Zahl der pro Stunde wiedergefundenen Kandidaten mit der eines herkömmlichen Klassifikators oder einer Suche, die bei den Bildpixeln ansetzt. Veröffentliche übersehene Signale und Fehlalarme zusammen mit den Treffern. Ein früherer Kepler-Test verdeutlicht das Risiko. Bei einer Blindprüfung mit dem älteren Testnetzmodell von Block 1.428 fand die Suche 17 bekannte Planetensignale wieder. Der Klassifikator stufte neun davon als Planetensignale ein. [Kepler-Blindtest zur Wiedererkennung](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Nutzen der Blockchain.** Vergleiche NEB mit einem herkömmlichen Trainingslauf auf denselben öffentlichen Daten. Verwende dieselbe Bewertungskennzahl für die vom Training ausgeschlossenen Daten und miss den Energieverbrauch an der Steckdose. Eine reproduzierbare Historie der Modellgewichte erleichtert Außenstehenden die Prüfung eines Ergebnisses. Ein günstigerer Trainingslauf mit gleich guter oder besserer Vorauswahl würde das wirtschaftliche Argument für Mining als Finanzierungsmodell schwächen. [NEB-Whitepaper](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Dauerhafte Sicherheit und Finanzierung.** NEB strebt einen Block pro Minute an, startete bei 20 NEB pro Block, weist dem Projekt 5 % der Blocksubvention zu und halbiert die Subvention alle 450.000 Blöcke. Beobachte die unabhängigen Miner, die Gebühreneinnahmen und die weitere Nutzung der Modelle, während die Subvention sinkt. Ein gehandelter Token und ein funktionierendes Mining-Programm belegen weder wiederkehrende Kunden noch Widerstandsfähigkeit gegen eine Konzentration des Minings. [Konsensparameter](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Sicherheitsannahmen des Projekts](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

NEB hat einen **wissenschaftlichen Praxistest** verdient. Eine langfristige Investition ins Mining braucht belastbarere Belege. Besonders aussagekräftig wäre, wenn eine unabhängige Gruppe mit einem veröffentlichten Modellstand innerhalb eines festen Budgets mehr echte Signale wiederfindet. Wenn du das Netzwerk selbst testen willst, nutze die [Anleitung zum Pool-Mining mit NEB](/articles/how-to-mine-neb/). Um die Kosten des Experiments abzuschätzen, sieh dir den [Vergleich mit Pearl auf der RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/) an.
