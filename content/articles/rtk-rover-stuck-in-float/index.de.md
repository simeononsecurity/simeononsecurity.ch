---
title: "Warum dein RTK-Rover in der Float-Lösung bleibt"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnose für RTK im Float-Modus anhand des Korrekturalters, der empfangenen RTCM-Nachrichten und des UM980-Status."
genre: ["Satellitennavigation"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "GNSS-Fehlersuche"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Illustration eines GNSS-Rovers, einer Referenzstation und des Korrekturdatenstroms zwischen beiden."
coverCaption: ""
---

Gestern erreichte ein Vermessungsteam mit seinem UM980 am bekannten Kontrollpunkt **RTK Fixed**. Heute bleibt der Rover dort mit demselben Korrekturdienst in **RTK Float**. Der Client ist verbunden. Sollte das Team den Korrekturweg prüfen oder die Antenne versetzen?

**Beginne am Rover und vergleiche drei Aufzeichnungen auf einer Zeitachse.** Erfasse eingehende Meldungen, das vom Empfänger gemeldete Alter der verwendeten Korrekturen und den Positionsstatus. Stoppen die Rahmen vor dem Statuswechsel, prüfe die Übertragung. Treffen kompatible Beobachtungen ein und nutzt der Rover aktuelle Korrekturen, prüfe Signalverfolgung und Eignung der Referenz. Das Team ist fiktiv. Die Simulation zeigt, wie du die Befunde vor einer Änderung liest.

## Warum derselbe Kontrollpunkt keine Fix-Lösung mehr ergibt

**In Float sind die Mehrdeutigkeiten der Trägerphase noch nicht ganzzahlig bestimmt.** Der Empfänger misst die Phase der Funkwelle. Die ganze Anzahl der Wellenlängen zwischen Satellit und Antenne kennt er anfangs nicht. Float schätzt diese Zahlen als reelle Werte, Fixed bestimmt ganze Zahlen. Kontinuierliche Signalverfolgung, gemeinsame Messungen und die Geometrie nutzbarer Satelliten beeinflussen die Auflösung. Der gleiche Standort bietet am nächsten Tag andere Empfangsbedingungen. [RTK-Grundlagen der ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Verbindung, Korrekturverwendung und Mehrdeutigkeitsauflösung sind getrennte Befunde.** Die Sitzung kann offen bleiben, obwohl die Bridge nichts mehr an den Empfänger weiterleitet. Intakte Rahmen können veraltete Messungen tragen. Der Empfänger kann aktuelle Korrekturen verwenden und trotzdem weitere kontinuierliche Phasenmessungen benötigen. Die Satellitenzahl verrät nicht, welche Satelliten und Frequenzen beide Enden empfangen. Vergleiche die drei Aufzeichnungen.

## Verfolge eine Beobachtung von der Basis zum Rover

**RTCM ist das Datenformat. NTRIP ist ein Übertragungsweg.** Eine Basis oder ein Netzwerkdienst speist den Strom in einen Caster ein. Der Client wählt den benannten Mountpoint und leitet die Bytes zum Korrektureingang weiter. Eine direkte Funkstrecke kann RTCM ohne Caster und Mountpoint liefern. Prüfe zuerst den Rover und verfolge den Weg bei Bedarf rückwärts. [NTRIP-Übersicht des BKG](https://igs.bkg.bund.de/ntrip/about)

Kläre, ob der Mountpoint eine **virtuelle Referenzstation (VRS)** bereitstellt. Eine VRS braucht den Standort des Rovers, meist über aktuelle NMEA-GGA-Meldungen vom Client. Prüfe deren Zustellung, falls sie der Dienst verlangt. Diese Ausgabe dient zur Wahl oder Erzeugung der Referenz. Im lokalen GGA-Protokoll liest du die Lösungsqualität. Bei direktem Funk prüfst du den Basisausgang und die Funkstrecke. [Unicore-Anleitung zu Verbindung und GGA](https://en.unicore.com/faq/)

**Erfasse den Eingang vor Änderungen.** Zeichne passiv auf der Empfängerseite auf oder protokolliere die weitergeleiteten Bytes mit einem Hinweis auf den Messort an der Bridge. Prüfe Eingangsport, serielle Einstellungen und Verkabelung separat. Der Caster-Mitschnitt weist keine Zustellung nach. Das Bridge-Protokoll weist keine Annahme durch den Empfänger nach.

Nutze einen **RTCM-3-Decoder mit Prüfsummenprüfung**. Notiere Ankunftszeit und Typ jedes gültigen Rahmens. Ergänze Stationskennung und Beobachtungsepoche, wenn vorhanden.

| Daten am Eingang | Prüfung |
| --- | --- |
| **Referenzkoordinaten** | `1005` liefert die Koordinaten der Referenzantenne. `1006` enthält auch ihre Höhe. Warte das vorgegebene Intervall seltener Referenzmeldungen ab. |
| **Phasenbeobachtungen** | Multiple Signal Messages (MSM) gruppieren Beobachtungen nach Konstellation. `1074` ist GPS MSM4 und `1094` Galileo MSM4. Prüfe regelmäßige kompatible Beobachtungen gemeinsam verfolgter Signale. |
| **Gültige Rahmen mit wiederholten Epochen** | Der Rechnerzeitstempel beschreibt die Ankunft. Die Epochen im Datenstrom zeigen, ob die Beobachtungen fortschreiten oder verspätet eintreffen. |

**Beginne mit den konfigurierten Nachrichtentypen.** Prüfe die Liste des Anbieters auf kompatible Formate und Signale. Vergleiche Stationskennungen der Koordinaten- und Beobachtungsrahmen für dieselbe Referenz. Notiere Änderungen nach einer neuen Verbindung und vergleiche sie mit dem Verhalten des Anbieters oder der VRS. Siehe Anhang 2 der [N4-Befehlsreferenz von Unicore, Revision 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf). Die [RTCM-Schnittstellenbeschreibung von u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf) zeigt, wie sich Rahmenprüfung und Verwendung unterscheiden.

## Lege Empfängerausgabe und Eingangsprotokoll nebeneinander

**Verwende eine Rechneruhr.** Versieh Rahmen und Empfängermeldungen bei der Erfassung mit Zeitstempeln. Nutze einen gemeinsamen Logger oder synchronisiere die Protokolle. Trenne Beobachtungsepoche, Ankunftszeit und gemeldetes Differenzialalter. Prüfe Intervalle innerhalb derselben Nachrichtenfamilie. Für absolute Verzögerungen musst du Uhren und Zeitskalen berücksichtigen.

Notiere **Firmware, Eingangsstrom, Portparameter und Antennenaufbau**. Nutze vorhandene Ausgaben oder fordere die fehlenden Meldungen im Terminal an. Halte die alten Einstellungen zur Wiederherstellung fest.

**Halte den seriellen Pfad fest.** UPrecise zeigt die Empfängermeldungen in der Datenstromansicht und empfängt Netzkorrekturen im RTCM-Werkzeug. Wenn die Programme den Port nicht teilen können, nutze je Port ein Programm oder einen separaten Protokollport. Behalte die gespeicherte Konfiguration bei. [UPrecise-Anleitung von Unicore](https://en.unicore.com/faq/)

1. **Lösungsqualität.** `GPGGA 1` fordert GGA mit 1 Hz am aktuellen Port an. Der Befehl beginnt mit GP, das Beispiel mit `$GNGGA`. Erkenne den Meldungstyp unabhängig von der Talker-Kennung. Teile an Kommas und behalte leere Felder. `qual` ist nach dem Kopf der sechste Wert. In der Tabelle ist es Element 7, da dort der Kopf mitzählt. `4` steht für Fixed, `5` für Float und `1` für Einzelpunktpositionierung.
2. **Gemeldetes Alter.** `BESTNAVA 1` fordert das ASCII-Protokoll `BESTNAV` mit 1 Hz an. Hinter dem Kopftrennzeichen (`;`) ist das Positionsfeld `diff_age` der zwölfte kommagetrennte Nutzdatenwert, direkt nach der Stationskennung. Die Referenz zählt den Kopf mit und nennt es Element 13. Nutze das erste Altersfeld für die Position. Das zweite gehört zur Geschwindigkeit. Null für die Position bedeutet laut Unicore, dass keine Differenzialkorrektur verwendet wird. Siehe Abschnitt 7.2.3 und 7.5.22.

**Gleiche die drei Aufzeichnungen für jede Probe ab.** Notiere, ob seit der vorherigen Empfängerausgabe ein gültiger Beobachtungsrahmen eintraf. Bewahre die Rahmenzeitstempel auf. Trifft eine Beobachtung erst nach einer Probe ein, vergleiche sie mit der nächsten. So ordnest du kurze Lücken richtig zu.

## Unterbrich den Korrekturstrom bei unbewegter Antenne

Für den Vergleich stellt das Team die Antenne unbewegt unter freien Himmel und nutzt eine Quelle mit stabiler Fix-Lösung. Bleibt der aktuelle Strom in **Float**, verwende für den Versuch eine erprobte Quelle. Führe ihn durch, wenn keine Positionierungsaufgabe von der Ausgabe abhängt.

1. **Erfasse die Referenz.** Zeichne ein stabiles Intervall mit GGA-Qualität `4`, wiederkehrenden Beobachtungen und üblichem Differenzialalter auf. Warte das erwartete Intervall der Referenzmeldungen ab.
2. **Unterbrich nur die Rover-Korrekturen.** Pausiere den Client oder die Bridge. Markiere die letzte gültige Beobachtung. Lass Empfänger und Protokollierung laufen und Basis und Antenne an Ort und Stelle. Lege eine sichere maximale Dauer fest und setze an der Grenze fort. Bleibt die Qualität bei `4`, notiere das.
3. **Stelle denselben Live-Strom wieder her.** Verwirf alte Rahmen aus der Warteschlange. Markiere die erste frische Beobachtung und die erste dauerhafte Rückkehr zu `4`, wenn sie eintritt. Wiederhole mit demselben Aufbau. Der Rover kann über Float oder direkt zu Fixed zurückkehren, in Float bleiben oder ohne Statuswechsel weiterlaufen.

**Softwaresimulation.** Die Eingabe besteht aus synthetischen Ereignissen mit RTCM-Typen ohne echte Übertragungsrahmen, UM980-Eingabe oder Feldaufzeichnung. Der Simulator registriert `1005` und `1074` in Sekunde 0 und 9, nur `1074` in den anderen aktiven Sekunden und keine Ereignisse von Sekunde 4 bis 8. Jede Beobachtung trifft 0.4 Sekunden nach ihrer Epoche ein.

Das Modell wechselt bei einem Alter von 3 Sekunden zu **Float** und bei 5 Sekunden zur **Einzelpunktpositionierung**. Drei aufeinanderfolgende Beobachtungen nach Wiederaufnahme stellen **Fixed** wieder her. Die Werte gelten nur für das Modell. Die Übergänge des UM980 hängen von Firmware, Konfiguration und Bedingungen ab. Abschnitt 4.44 der N4-Referenz beschreibt ein einstellbares maximales RTK-Datenalter. Prüfe die Unterstützung der installierten Firmware. Notiere die Einstellung, falls verfügbar, und belasse sie während des Versuchs.

| Zeit (s) | Ereignisse nach RTCM-Typ | Alter (s) | GGA-Qualität |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Keine | 3.4 | `5` |
| 8 | Keine | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

Bei Sekunde 6 zeigen der Ausfall der Rahmen und der Altersanstieg **fehlende neue Korrekturen**. Null in Sekunde 8 bedeutet, dass das Modell keine Korrektur nutzt. In Sekunde 9 sinkt das Alter bereits, während Float bestehen bleibt. Allein an GGA könntest du den Ausfall und die Erholung verwechseln.

## Wähle eine Änderung und überprüfe die Wirkung

**Beim fiktiven Team bleibt der Client verbunden.** Am Bridge-Eingang kommen fortschreitende Epochen und intakte Rahmen an. Am UM980-Eingang fehlen Beobachtungen, das Alter steigt und GGA bleibt in Float. Die Bridge hat sich mit einem anderen seriellen Port verbunden. Das Team wählt den vorgesehenen Empfängereingang. Am Rover schreiten die Epochen wieder fort, das gemeldete Alter kehrt in den erprobten Bereich zurück und die GGA-Qualität bleibt bei `4`. Die Antenne bleibt an Ort und Stelle.

- **Keine neuen gültigen Rahmen.** Vergleiche Ein- und Ausgang der Bridge mit dem Empfängereingang. Bei aktuellen Beobachtungen an der Bridge prüfe Port, Baudrate und Verbindung. Fehlen sie bereits dort, prüfe Client, Caster und Mountpoint oder die Funkstrecke. Bei VRS prüfe benötigte aktuelle GGA-Meldungen.
- **Rahmen treffen ein, aber das Alter bleibt hoch oder liegt ohne Fix bei null.** Prüfe fortschreitende Epochen, Stationskennung, Referenzkoordinaten, unterstützte Meldungen und gemeinsame Signale. Teste einen bekannten Mountpoint für den Standort mit derselben Antenne und Empfängerkonfiguration. Ändere jeweils eine Variable.
- **Der Empfänger nutzt aktuelle Korrekturen und bleibt in Float.** Vergleiche gemeinsame Satelliten und Signale. Teste freie Sicht fern von Wänden, Dächern und Fahrzeugen. Prüfe Antennenmontage, Kabel, Bänder, Dienstabdeckung und Abstand zur physischen Basis. Auf einer weiteren Strecke ähneln sich atmosphärische Effekte weniger. Reflexionen stören die Phasenschätzung auch nahe der Basis. [ESA zu RTK-Fehlerquellen](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Schließe am bekannten Kontrollpunkt ab.** Kehre nach einer isolierten Änderung dorthin zurück und erfasse die drei Protokolle erneut. Prüfe Koordinatenbezug, Antennenhöhe und Projekttoleranz. Wiederhole wichtige Kontrollen nach unabhängiger Initialisierung zu einem geeigneten Zeitpunkt. Fixed steht für eine ganzzahlige Lösung. Der Kontrollpunkt zeigt, ob die Position für die Arbeit reicht. Im fiktiven Projekt sind 3 cm horizontal und 5 cm vertikal zulässig. Nach einer neuen Initialisierung bleibt die GGA-Qualität erneut bei `4` und der Vergleich am Kontrollpunkt erfüllt beide Grenzen. Notiere den korrigierten Port, wieder fortschreitende Beobachtungen und den Vergleich am Kontrollpunkt. [NOAA-NGS-Feldrichtlinien für GNSS mit Einzelbasis](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Liegt die Ursache an deiner Basis, prüfe mit der [Anleitung zur ESP32- und UM980-Basisstation (Englisch)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) deren Korrekturausgang und Verbindung zum Caster.
