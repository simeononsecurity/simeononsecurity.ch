---
title: "Das USB-C-Dock lädt den Laptop, aber der Monitor bleibt schwarz"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Prüfe Laden, USB-Daten und Videosignal getrennt, wenn dein USB-C-Dock den Laptop lädt und der Monitor schwarz bleibt."
genre: ["Computerhardware"]
tags: ["USB-C", "Dockingstationen", "Externe Monitore", "DisplayPort Alt Mode"]
cover: "/img/cover/usb-c-dock-monitor-not-working.webp"
coverAlt: "Illustration eines Laptops mit USB-C-Dock und einem schwarzen externen Monitor"
coverCaption: ""
---

Maya verbindet ihren Windows-Laptop über ein Ersatzkabel mit dem USB-C-Dock, das ein eigenes Netzteil hat. Das Akkusymbol zeigt an, dass der Laptop lädt. Die Tastatur funktioniert. Der HDMI-Monitor meldet **Kein Signal**. Das Kabel passt und erfüllt schon zwei Aufgaben. Ist also das Dock kaputt? Beginne mit dem Originalkabel des Docks. Kehrt das Bild damit zurück, verschwindet mit dem Ersatz und erscheint nach dem Rücktausch wieder, folgt der Ausfall in diesem Aufbau dem Ersatzkabel.

Mayas Arbeitsplatz ist ein erfundenes Beispiel. Die ausgefüllte Tabelle stammt aus einer Offline-Softwaresimulation. Nutze dieselbe Reihenfolge am eigenen Arbeitsplatz, um Kabelfehler von Problemen mit Monitor, Anschluss oder Anzeigemodus zu unterscheiden.

## Den Signalweg vor dem Kabeltausch prüfen

Maya lässt genau einen Monitor angeschlossen. Sie ermittelt den verwendeten USB-C-Anschluss am Laptop, den Host-Anschluss am Dock, dessen HDMI-Ausgang und den Eingang HDMI 1 am Monitor. Laut Laptop-Handbuch unterstützt der gewählte Anschluss den **DisplayPort-Alt-Modus**. Laut Dock-Handbuch bezieht der HDMI-Ausgang sein Signal aus nativem DisplayPort über USB-C. Das Dock-Netzteil bleibt angeschlossen.

Der Signalweg lautet **USB-C-Videoanschluss des Laptops → Kabel zum Dock → HDMI-Ausgang des Docks → HDMI-Kabel → Monitoreingang HDMI 1**. Nur das Kabel zum Laptop wechselt. Ein zweiter USB-C-Anschluss am Dock dient möglicherweise für Zubehör oder die Stromversorgung. Ein weiterer Anschluss am Laptop könnte andere Funktionen bieten. Ermittle die vorgesehenen Anschlüsse im Handbuch. Microsoft nennt bei eingeschränkter Videoverbindung sowohl den Alt-Modus des Anschlusses als auch die Fähigkeiten des Kabels. [Microsoft-Hilfe zu USB-C-Problemen](https://support.microsoft.com/en-us/windows/fix-usb-c-problems-in-windows-f4e0e529-74f5-cdae-3194-43743f30eed2)

Bevor Maya das Kabel zum Dock verdächtigt, wählt sie am Monitor HDMI 1. Mit demselben HDMI-Kabel und Eingang schließt sie vorübergehend eine funktionierende HDMI-Quelle an und prüft, ob das Bild stabil bleibt. Bleibt der Bildschirm schwarz, versucht sie ein anderes HDMI-Kabel oder einen anderen Eingang. Ein Bild von der unabhängigen Quelle bestätigt diesen Teil der Verbindung für den getesteten Modus. Die Signalumwandlung im Dock und der Weg zum Laptop bleiben offen. [Microsoft-Prüfschritte für einen Monitor](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows)

## Drei Funktionen an derselben Verbindung prüfen

Maya prüft getrennt, weil im selben Stecker drei Funktionen zusammenlaufen. **USB Power Delivery (USB PD)** regelt, welche Leistung das Dock anbietet und welche der Laptop anfordert. Das Akkusymbol zeigt lediglich, ob der Laptop gerade lädt. Maya zieht das separate Netzteil ab und startet unterhalb der eingestellten Akkuladegrenze. Die Tastatur testet grundlegende USB-Datenübertragung. Reagierende Tasten belegen keine SuperSpeed-Verbindung.

Das Bild braucht in diesem Aufbau den DisplayPort-Alt-Modus. Er überträgt natives Video auf schnellen Signalleitungen, die einem reinen USB-2.0-Kabel für Daten und Laden fehlen. Die Wattangabe allein belegt diese Leitungen nicht. [USB-IF-Überblick zu Power Delivery](https://www.usb.org/usb-charger-pd) · [VESA-FAQ zu DisplayPort über USB-C](https://www.displayport.org/faq/) · [USB-IF-Spezifikation für Typ-C-Kabel und -Steckverbinder, Version 2.5](https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24)

Maya prüft im Dock-Handbuch, ob die Verbindung zum Laptop auch mit USB 2.0 funktioniert. Dann kennzeichnet sie die beiden Kabel:

- **A:** Das voll beschaltete Originalkabel des Docks, das im Ausgangstest ein Bild liefert.
- **B:** Das Ersatzkabel, laut Spezifikation nur für USB-2.0-Daten und Laden, ohne Videounterstützung.

1. **Mit A beginnen.** Lass einen Monitor angeschlossen. Drücke **Windows + P** und wähle **Erweitern**. Wenn Windows den Monitor anbietet, wähle eine von Dock und Monitor unterstützte Auflösung und Bildfrequenz, etwa 1920 × 1080 bei 60 Hz. Prüfe das Bild. Falls A nie ein Bild liefert, gehe zu den Fehlerfällen unten.
2. **Drei Ergebnisse festhalten.** Prüfe die Ladeanzeige. Tippe mit der am Dock angeschlossenen Kabeltastatur eine Zeile in einen Texteditor. Schiebe ein Fenster auf den externen Monitor und kontrolliere das Bild.
3. **Nur das Kabel zum Laptop tauschen.** Ersetze A durch B und wiederhole alle drei Prüfungen mit unverändertem Monitoreingang und HDMI-Kabel. Schließe A erneut an und prüfe wieder. Ändert Windows dabei den Projektionsmodus, wähle erneut **Erweitern** und notiere die Änderung.

## Das A/B/A-Ergebnis lesen

**Softwaresimulation.** Im Modell bietet das Dock 65 W an. Der Laptop meldet Laden ab 45 W. Für A gelten maximal 100 W, USB-Daten und DisplayPort-Signalleitungen. Für B gelten maximal 60 W und USB-2.0-Daten ohne DisplayPort-Leitungen. Die verfügbare Leistung entspricht dem kleineren Wert aus Dock-Angebot und Kabelgrenze. Die drei Durchläufe ergeben 65 W, 60 W und 65 W. Diese Werte zeigen die modellierten Leistungsgrenzen. Der Lauf erfolgte nur in Software, ohne angeschlossenen Laptop, Dock oder Monitor.

| Kabel zum Laptop | Lädt | USB-Daten | Video |
| --- | --- | --- | --- |
| A, mitgeliefert | Ja | Tasten reagieren | Bild |
| B, USB 2.0 | Ja | Tasten reagieren | Kein Signal |
| A, erneut verbunden | Ja | Tasten reagieren | Bild |

**Kontrolllauf.** Mit einer Grenze von 15 W für B lädt der Laptop im Modell nicht mehr. Die Tastatur funktioniert weiterhin und der Bildschirm meldet weiterhin kein Signal. Das Modell ändert nur die verfügbare Leistung. Halte an deinem Arbeitsplatz das Ladeverhalten bei geringer Leistung getrennt fest. Aushandlung, Akkuzustand und Arbeitslast beeinflussen den Ladestatus.

Der letzte Durchlauf mit A ist entscheidend. Der erste liefert den Ausgangspunkt. Wenn bei B die Tastatur geht, das Bild aber ausfällt, rückt der Videoweg in den Fokus. Mit A kehrt das Bild ohne weiteren Hardwarewechsel zurück. Das Ersatzkabel ist damit für diesen Aufbau ungeeignet. Seine USB-2.0-Spezifikation erklärt den Befund. Zeigt ein unbekanntes Kabel dasselbe Muster, prüfe Spezifikation und Zustand. So unterscheidest du ein Kabel ohne Videofunktion von einem defekten.

Wenn das letzte A scheitert, stell zuerst einen stabilen Ausgangszustand her. Stecke A neu ein, prüfe Monitoreingang und Projektionsmodus und wiederhole den Ausgangstest. Wenn B auch die Tastatur verliert, prüfe USB-2.0-Unterstützung am Host-Anschluss des Docks und ob die Tastatur mit A noch funktioniert. Folgen beide Ausfälle B, grenzt der Tausch die fehlerhafte Verbindung ein. Erst die Angaben zu Kabel und Dock zeigen, ob fehlende DisplayPort-Leitungen den Bildausfall erklären.

## Den passenden Fehlerfall verfolgen

### A liefert nie ein Bild

Wiederhole den unabhängigen HDMI-Test. Funktioniert der Weg, verbinde das Dock über A und prüfe beide Host-Anschlüsse. Öffne **Einstellungen → System → Anzeige → Mehrere Anzeigen → Erkennen**. Listet Windows den Monitor, wähle **Erweitern** und versuche einen unterstützten Ausgangsmodus. Fehlt der Monitor weiter, prüfe einen funktionierenden Videoausgang des Laptops direkt oder verbinde das Dock mit einem zweiten Rechner, dessen Anschluss laut Hersteller den Videomodus des Docks unterstützt. Ändere pro Versuch eine Sache. Bei einem früher funktionierenden Aufbau helfen anschließend die Grafik- und Dock-Hinweise des Herstellers. [Microsoft-Schritte zur Bildschirmerkennung](https://support.microsoft.com/en-us/windows/how-to-use-multiple-monitors-in-windows-329c6962-5a4d-b481-7baa-bec9671f728a)

Prüfe vor Softwareänderungen, was das Dock erfordert. Mayas Dock nutzt **nativen DisplayPort-Alt-Modus**. Ein **DisplayLink**-Ausgang überträgt Grafikdaten über USB und braucht passende Software auf dem Rechner. Prüfe beim Modell Treiber und unterstützte Betriebssysteme. Manche Docks nutzen je nach Buchse unterschiedliche Signalwege. Ein **Thunderbolt- oder USB4**-Dock kann Anzeigedaten getunnelt übertragen. Prüfe Anschluss, Host-Kabel und Dock gemeinsam, einschließlich eines dokumentierten Rückfalls auf einen gewöhnlichen USB-C-Host. Erst wenn der getestete Ausgang feststeht, lässt sich A/B/A richtig deuten. [DisplayLink-Grafik von Synaptics](https://www.synaptics.com/products/displaylink-graphics) · [USB-IF-Überblick zu USB4](https://www.usb.org/usb4) · [Intels Überblick zu Thunderbolt 4](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/thunderbolt-4-vs-usb-c.html)

### Im Ausgangsmodus läuft das Bild, im Zielmodus fällt es aus

Lass das funktionierende Host-Kabel und einen Monitor angeschlossen. Ändere erforderliche Auflösung und Bildfrequenz nacheinander. Wähle in Windows unter **Einstellungen → System → Anzeige → Erweiterte Anzeige** den richtigen Monitor aus, bevor du die Bildfrequenz umstellst. Fehlt ein Modus oder fällt das Bild aus, kehre zur letzten stabilen Einstellung zurück. Prüfe die Grenzen des Docks für den Videomodus des Laptops und den HDMI-Ausgang, dann die Möglichkeiten des Monitoreingangs und die Kabelspezifikation.

Die Zertifizierung Premium High Speed HDMI deckt beispielsweise Funktionen wie 4K bei 60 Hz ab. Prüfe für 4K bei 120 Hz jede Station der Verbindung und ob der HDMI-Abschnitt ein Ultra High Speed HDMI-Kabel erfordert. Läuft die Kette bei 1080p und scheitert erst darüber, prüfe Kapazität und Stabilität der Verbindung. [Microsoft-Schritte zur Bildfrequenz](https://support.microsoft.com/en-us/windows/change-the-refresh-rate-on-your-monitor-in-windows-c8ea729e-0678-015c-c415-f806f04aae5a) · [HDMI-Kabelzertifizierung](https://www.hdmi.org/spec/premiumcable) · [Ultra High Speed HDMI-Kabel](https://www.hdmi.org/spec21sub/ultrahighspeedcable)

## Die Lösung vor weiterem Zubehör prüfen

Im Beispiel behält Maya A. Als Ersatz wählt sie ein Host-Kabel mit ausdrücklich genannter Videounterstützung und der nötigen Leistung für Rechner und Dock. Sie prüft, ob Windows den Monitor anzeigt, schiebt ein Fenster bei der gewünschten Auflösung und Bildfrequenz auf den Bildschirm und wiederholt den Test nach erneutem Anschließen. Danach ergänzt sie Zubehör einzeln. Der A/B/A-Vergleich zeigt, welches Kabel sie für Video ausmustert, und gibt ihr einen Ausgangspunkt für spätere Fehler.

[Unterschiede zwischen USB-Standards und Anschlüssen](/articles/usb-standards-and-ports_-a-users-guide/).
