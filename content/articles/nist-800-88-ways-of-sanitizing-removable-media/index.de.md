---
title: "NIST SP 800-88 Rev. 2: Leitfaden zur Datenträgerbereinigung"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Clear, Purge oder Destroy für HDDs, SSDs und wechselbare Flash-Speicher. Prüfen und dokumentieren Sie das Ergebnis."
tags: ["Datenträgerbereinigung", "NIST SP 800-88", "Festplatten", "SSDs", "USB-Sticks", "Optische Datenträger", "Datensicherheit"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Eine Person hält einen USB-Stick neben einem Schredder"
coverCaption: ""
---

Nach dem Löschen von Dateien oder einer Schnellformatierung lassen sich vertrauliche Daten auf manchen ausgemusterten Festplatten, SSDs und USB-Sticks wiederherstellen. Wie bereinigen Sie den Datenträger vor der Wiederverwendung oder Entsorgung? Wählen Sie je nach Speichertechnik, Schutzbedarf, Verbleib und internen Vorgaben **Clear, Purge oder Destroy**. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) löste Revision 1 im September 2025 ab.

{{< section-alias "warum-sollten-sie-wechselbare-datenträger-bereinigen" "methoden-aus-nist-800-88-revision-1" "physische-zerstörung" "clear-löschen" "purge" >}}

## Logisches Löschen, Bereinigen und Vernichten

- **Logisches Löschen (Clear)** setzt logische Verfahren in allen vom Benutzer adressierbaren Speicherbereichen ein. Das schützt vor einfachen, nicht invasiven Wiederherstellungsverfahren über die Benutzerschnittstelle.
- **Bereinigen (Purge)** macht die Wiederherstellung mit modernsten Labormethoden praktisch unmöglich. Der Datenträger bleibt potenziell wiederverwendbar. Bevorzugen Sie Purge, wenn möglich. Je nach Gerät kommen ein spezieller Überschreibbefehl, blockweises Löschen oder kryptografisches Löschen infrage. Mehrfache Überschreibvorgänge über den Host machen aus Clear kein Purge.
- **Vernichten (Destroy)** macht die Wiederherstellung mit modernsten Labormethoden praktisch unmöglich und verhindert die Wiederverwendung als Speicher. Setzen Sie zugelassene Geräte und ein zum Medium passendes Verfahren ein.

Rev. 2 beschreibt die Auswahl und Prüfung der Verfahren. Nutzen Sie für gerätespezifische Techniken [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) oder eine andere intern anerkannte Norm. Prüfen Sie das genaue Modell und die Schnittstelle anhand des zugelassenen Verfahrens.

## Technik nach Datenträger wählen

- **Magnetische Festplatte (HDD).** Wenn die Richtlinie Clear zulässt, überschreiben Sie alle vom Benutzer adressierbaren Bereiche mit einer zugelassenen Technik. Wählen Sie für Purge eine zugelassene geräteinterne Technik mit dokumentierter Abdeckung von Bereichen wie umgeleiteten Sektoren, die normale Schreibzugriffe nicht erreichen. Bei kompatiblen Festplatten kommt eine zugelassene Entmagnetisierung infrage, wenn keine Wiederverwendung geplant ist.
- **SSD.** Verschleißausgleich, Reservekapazität und umgeleitete Blöcke begrenzen die Reichweite von Schreibzugriffen über den Host. Nutzen Sie für Purge eine zugelassene, vom Gerät unterstützte Technik wie blockweises Löschen oder kryptografisches Löschen unter den erforderlichen Voraussetzungen. Entmagnetisieren wirkt bei SSDs nicht.
- **USB-Stick oder Speicherkarte.** Wenn die Richtlinie Clear zulässt, verwenden Sie eine zugelassene Technik für alle vom Benutzer adressierbaren Bereiche. Prüfen Sie, ob das konkrete Gerät und seine Schnittstelle eine zugelassene Purge-Technik unterstützen. Wenn Purge vorgeschrieben ist und keine zugelassene Technik zur Verfügung steht, deren Ergebnis sich überprüfen lässt, vernichten Sie den Datenträger nach dem zugelassenen Verfahren.
- **Optischer Datenträger.** Erreicht kein zugelassenes logisches Verfahren das erforderliche Schutzniveau, etwa bei einer nur einmal beschreibbaren CD, DVD oder Blu-ray-Disc, verwenden Sie ein zugelassenes Vernichtungsverfahren für optische Medien.

Nutzen Sie **kryptografisches Löschen** nur, wenn eine geeignete Verschlüsselung alle Zieldaten von Anfang an oder seit der letzten wirksamen Bereinigung geschützt hat und das Verfahren sämtliche relevanten Schlüsselkopien bereinigt, einschließlich wiederherstellbarer Sicherungen oder hinterlegter Kopien. Prüfen Sie die Vertrauenswürdigkeit der Implementierung und die erfassten Schlüssel. Siehe [Rev. 2, Abschnitt 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "schlussfolgerung" >}}

## Ausführung prüfen, Ergebnis bewerten und dokumentieren

1. **Ausführung prüfen.** Kontrollieren Sie Abschlussstatus, Fehler, Auffälligkeiten und Gerätezustand. Prüfen Sie bei einer Vernichtung die Überreste und die eingesetzten Geräte.
2. **Ergebnis bewerten.** Entscheiden Sie, ob Technik und Nachweise den geforderten Schutz belegen. Falls nicht, behalten Sie den Datenträger unter kontrollierter Verwahrung und wählen Sie eine andere zugelassene Technik oder ein stärkeres Verfahren.
3. **Verbleib dokumentieren.** Erfassen Sie Gerätekennung, Medientyp, Methode, Technik, ausführende Person, Datum, Prüfnachweis, Validierungsentscheidung und Verbleib. Siehe [Rev. 2, Abschnitte 4.5–4.6 und Anhang C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Eine SSD mit vertraulichen Daten soll das Unternehmen verlassen. Verlangt die Richtlinie Purge und unterstützt das Modell eine zugelassene blockweise Löschung, dokumentieren Sie den Befehlsstatus und prüfen Sie die Abdeckung vor der Freigabe. Meldet die SSD einen Fehler und steht keine weitere zugelassene Purge-Technik zur Verfügung, verwahren Sie die SSD bis zur zugelassenen Vernichtung und dokumentieren Sie ihren Verbleib.

Bietet ein Werkzeug ein älteres Überschreibprofil an, prüfen Sie vor der Auswahl dessen Abdeckung und Zulassung. Siehe [Geschichte der DoD-5220.22-M-Überschreibprofile](/articles/dod-5220.22-m-data-sanitization-summarized/).
