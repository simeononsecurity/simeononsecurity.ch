---
title: "DoD 5220.22-M: Überschreiben und heutige Datenträgerbereinigung"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Was das alte Überschreibprofil DoD 5220.22-M bedeutete und wie Sie heute eine Datenträgerbereinigung wählen und prüfen."
tags: ["DoD 5220.22-M", "Datenträgerbereinigung", "NISPOM", "NIST SP 800-88", "Daten überschreiben", "Datensicherheit"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Eine Festplatte mit einem Symbol für das sichere Löschen von Daten"
coverCaption: ""
---

Ihr Löschprogramm bietet die Voreinstellung **DoD 5220.22-M** an. Ist sie für die Freigabe eines ausgemusterten Laufwerks geeignet? Die Bezeichnung steht für ein historisches Überschreibprofil. Wählen Sie ein Verfahren anhand des Geräts, der Schutzbedürftigkeit der Daten, des Verbleibs und der für den Datenträger geltenden Vorgaben. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) beschreibt den aktuellen Rahmen für die Datenträgerbereinigung.

{{< section-alias "was-ist-die-spezifikation-dod-522022-m" "warum-ist-die-spezifikation-dod-522022-m-wichtig" >}}

## Was die historische Bezeichnung bedeutete

DoD 5220.22-M war das **Betriebshandbuch des nationalen Programms für Industriesicherheit (NISPOM)**. Eine ältere Matrix zur Löschung und Bereinigung führte für geeignete Magnetplatten eine Überschreibfolge auf. Sie schrieb ein Zeichen, sein Komplement und ein zufälliges Zeichen und prüfte anschließend das Ergebnis. Die Matrix schloss das Verfahren für Datenträger mit Informationen der Geheimhaltungsstufe Streng geheim aus. Siehe [historische NISPOM-Matrix, Verfahren d](https://allegrosupport.com/products/d522022m.pdf).

Das US-Verteidigungsministerium strich die Vorgaben zum Überschreiben 2006 aus dem Handbuch. Die aktuelle [NISPOM-Vorschrift, 32 CFR Teil 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) regelt den Schutz von Verschlusssachen im nationalen Programm für Industriesicherheit. Befolgen Sie für erfasste klassifizierte Datenträger die geltenden Vertragsvorgaben und Weisungen der zuständigen Sicherheitsbehörde. Siehe §§ 117.15(g) und 117.18 sowie [NIST Rev. 2, Abschnitt 3.1.1, Fußnote 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "umsetzung-der-spezifikation-dod-522022-m" "wie-wird-die-spezifikation-dod-522022-m-verwendet" "beispiele-für-datenbereinigungssoftware-gemäß-dod-522022-m" >}}

## Ein aktuelles Verfahren und Werkzeug auswählen

- **Magnetische Festplatte (HDD).** Ist die Stufe Clear (Löschen) laut Richtlinie zulässig, eignet sich ein genehmigtes Überschreiben des gesamten vom Nutzer adressierbaren Speichers. Ist Purge (gründliche Bereinigung) vorgeschrieben, wählen Sie ein genehmigtes Verfahren mit der erforderlichen Geräteabdeckung.
- **SSD, USB-Flash-Laufwerk oder Speicherkarte.** Normale Überschreibdurchgänge erreichen keine Speicherbereiche, die das Hostsystem nicht adressieren kann. Verwenden Sie bei vorgeschriebenem Purge ein genehmigtes, vom Gerät unterstütztes Verfahren. Steht kein genehmigtes Purge-Verfahren mit überprüfbarem Ergebnis zur Verfügung, setzen Sie ein genehmigtes Vernichtungsverfahren ein.
- **Nachweise des Werkzeugs.** Prüfen Sie das genaue Modell und die Schnittstelle, die erfassten Speicherbereiche, gemeldete Fehler und die vom Werkzeug erzeugten Nachweise. Eine Herstellervoreinstellung oder die Zahl der Durchgänge allein belegt weder die Einhaltung der Vorgaben noch eine wirksame Bereinigung.

Der [NIST-Leitfaden Rev. 2 zur Datenträgerbereinigung](/articles/nist-800-88-ways-of-sanitizing-removable-media/) erläutert die Wahl zwischen Clear (Löschen), Purge (gründlicher Bereinigung) und Destroy (Vernichtung), die Voraussetzungen für kryptografisches Löschen und die in Rev. 2 genannten Gerätestandards.

{{< section-alias "einhaltung-der-spezifikation-dod-522022-m" "fazit" >}}

## Das Ergebnis vor der Freigabe prüfen

Prüfen Sie Abschlussstatus und Fehler oder bei einer Vernichtung die Überreste. Bewerten Sie das Ergebnis anhand Ihrer Richtlinie und der zu bereinigenden Daten. Dokumentieren Sie Gerät, Methode, Verfahren und Werkzeug, ausführende Person, Datum, Prüfnachweis, Validierungsentscheidung und Verbleib. Bewahren Sie Geräte mit fehlgeschlagener Bereinigung unter kontrolliertem Zugriff auf, während Sie ein anderes genehmigtes Verfahren wählen oder den Fall eskalieren. Siehe [NIST Rev. 2, Abschnitte 4.5–4.6 und Anhang C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Schreibt Ihre Richtlinie beispielsweise Purge vor, bevor ein USB-Flash-Laufwerk Ihre Organisation verlässt, genügt ein Erfolgsbericht über drei normale Überschreibdurchgänge vom Hostsystem nicht. Steht kein genehmigtes Purge-Verfahren für das Gerät zur Verfügung, dokumentieren Sie die Ablehnung und vernichten Sie es mit einem genehmigten Verfahren, bevor Sie es aus der kontrollierten Verwahrung freigeben.
