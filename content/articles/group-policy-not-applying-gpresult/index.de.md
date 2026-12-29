---
title: "Gruppenrichtlinie greift nicht? So finden Sie die Ursache mit GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Warum greift die Gruppenrichtlinie nicht? GPResult zeigt fehlende Verknüpfungen, Filter und den Vorrang anderer GPOs."
genre: ["Windows-Administration", "Systemfehlerbehebung"]
tags: ["Gruppenrichtlinie", "GPResult", "Active Directory", "GPO-Vorrang"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Illustration einer Lupe über überlappenden Berichtsblättern neben einem Arbeitsplatzrechner"
coverCaption: ""
---

Sie haben in Active Directory eine Computerrichtlinie eingerichtet, doch der Arbeitsplatzrechner verwendet weiterhin die alte Einstellung. Warum wird die Gruppenrichtlinie nicht angewendet? Führen Sie GPResult auf dem betroffenen Computer aus und prüfen Sie der Reihe nach drei Punkte. **Liegt das GPO im Geltungsbereich? Hat der Computer den Sicherheitsfilter passiert? Welches GPO bestimmt die Einstellung?**

Am Ende dieser Übung haben Sie sechs HTML-Berichte und ein Diagnoseprotokoll, das jede Änderung ihrem Ergebnis zuordnet. Zum Auffrischen der Grundlagen zu Verknüpfungen und Vererbung lesen Sie die [Einführung in Gruppenrichtlinienobjekte](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Test-OU vorbereiten und Berichte erstellen

Verwenden Sie eine Active-Directory-Domäne außerhalb der Produktion, eine Organisationseinheit (OU) namens `GPResult-Lab` und einen in die Domäne eingebundenen Arbeitsplatzrechner namens `LAB-PC01` mit Windows 11 Pro oder Enterprise (x64). Legen Sie das **Computerkonto** direkt in der Test-OU ab. Verwenden Sie ein Konto, das die Test-GPOs und ihre Verknüpfungen verwalten darf. Auf dem Client benötigen Sie lokale Administratorrechte.

Erstellen Sie in der Gruppenrichtlinien-Verwaltungskonsole (GPMC) zwei unverknüpfte GPOs namens `LAB-GP-Target` und `LAB-GP-Override`. Bearbeiten Sie in beiden **Computerkonfiguration > Richtlinien > Administrative Vorlagen > System > Sehr detaillierte Statusmeldungen anzeigen**. Setzen Sie das Ziel-GPO auf **Aktiviert** und das zweite GPO auf **Deaktiviert**. Lassen Sie die Computerkonfiguration in beiden GPOs aktiviert, behalten Sie die Standardsicherheitsfilterung bei und fügen Sie keinen WMI-Filter hinzu. Prüfen Sie vor Beginn auf der Registerkarte Gruppenrichtlinienvererbung der Test-OU, ob konkurrierende GPOs vorhanden sind. Microsoft dokumentiert die [Einstellung für detaillierte Statusmeldungen](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Führen Sie auf `LAB-PC01` die folgenden Befehle in einer **Eingabeaufforderung** mit erhöhten Rechten aus. Verwenden Sie für jeden Durchlauf einen neuen lokalen Ordner. Warten Sie vor dem Speichern eines Berichts, bis die Verarbeitung der Computerrichtlinie erfolgreich abgeschlossen ist. Führen Sie die Befehle einzeln aus. Brechen Sie ab, wenn das Anlegen oder Öffnen des Ordners oder die Richtlinienaktualisierung fehlschlägt.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Öffnen Sie den HTML-Bericht und prüfen Sie den Computernamen, den Zeitpunkt der letzten Richtlinienverarbeitung und den Domänencontroller. Suchen Sie in den Computerergebnissen zuerst nach dem GPO-Namen, dann nach der Richtlinieneinstellung und dem zugehörigen **maßgeblichen GPO**. GPResult liest den zuletzt verarbeiteten Richtlinienergebnissatz (RSoP). GPUpdate stößt einen neuen Verarbeitungszyklus an. Lesen Sie bei Microsoft die Befehlsreferenzen zu [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) und [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Drei Berichtspaare vor und nach der Änderung vergleichen

Die **beispielhaften Berichtsauszüge** zeigen die erwarteten Ergebnisse. Erzeugen Sie unter Windows eigene HTML-Berichte und übernehmen Sie deren genaue Meldungen in das Diagnoseprotokoll.

### 1. Das GPO liegt außerhalb des Geltungsbereichs

Solange beide GPOs unverknüpft sind, sollte `LAB-GP-Target` in `01-scope-before.html` weder in der Liste der angewendeten noch in der Liste der verweigerten GPOs stehen. Prüfen Sie in der GPMC, dass das Ziel-GPO weder mit `GPResult-Lab` noch mit einem relevanten übergeordneten Container oder Standort verknüpft ist. Verknüpfen Sie das Ziel-GPO mit der Test-OU. Lassen Sie das zweite GPO unverknüpft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Bericht | Erwarteter Auszug |
|--------|------------------|
| **Vorher** | `LAB-GP-Target` fehlt |
| **Nachher** | `LAB-GP-Target` wurde angewendet. Das Ziel-GPO setzt **Aktiviert** durch. |

### 2. Die Sicherheitsfilterung verweigert das GPO

Lassen Sie das Ziel-GPO verknüpft. Lassen Sie unter **Delegierung > Erweitert** die Berechtigung **Lesen** für **Authentifizierte Benutzer** bestehen und entfernen Sie das Häkchen bei **Zulassen** für **Gruppenrichtlinie übernehmen**. Lassen Sie Verweigern leer und stellen Sie sicher, dass der Testcomputer die Berechtigung zur Übernahme der Richtlinie nicht auf anderem Weg erhält. Aktualisieren Sie die Richtlinie und speichern Sie den Vorher-Bericht.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

Fügen Sie unter **Bereich > Sicherheitsfilterung** des Ziel-GPOs `LAB-PC01` als Computerobjekt hinzu. Prüfen Sie, ob der Computer jetzt über die Berechtigungen **Lesen** und **Gruppenrichtlinie übernehmen** verfügt. Aktualisieren Sie die Richtlinie und speichern Sie den Nachher-Bericht. Wird der Computer nicht angezeigt, wählen Sie im Dialog **Objekttypen > Computer** aus.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Bericht | Erwarteter Auszug |
|--------|------------------|
| **Vorher** | `LAB-GP-Target` wird wegen der Sicherheitsfilterung als verweigert aufgeführt |
| **Nachher** | `LAB-GP-Target` wurde angewendet. Das Ziel-GPO setzt **Aktiviert** durch. |

### 3. Ein anderes GPO bestimmt die Einstellung

Behalten Sie die funktionierenden Berechtigungen des Ziel-GPOs bei. Verknüpfen Sie `LAB-GP-Override` mit derselben OU und setzen Sie es auf **Verknüpfungsreihenfolge 1**. Innerhalb einer OU hat normalerweise die Verknüpfung mit der kleinsten Nummer Vorrang. Microsoft erläutert die [Regeln für die Verarbeitung von Gruppenrichtlinien](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing).

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

Verschieben Sie `LAB-GP-Target` auf der Registerkarte **Verknüpfte Gruppenrichtlinienobjekte** der OU auf Position 1. Lassen Sie beide Verknüpfungen aktiviert. Aktualisieren Sie die Richtlinie und speichern Sie den Nachher-Bericht.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Bericht | Erwarteter Auszug |
|--------|------------------|
| **Vorher** | Beide GPOs wurden angewendet. Das zweite GPO setzt **Deaktiviert** durch. |
| **Nachher** | Beide GPOs wurden angewendet. Das Ziel-GPO setzt **Aktiviert** durch. |

## Diagnoseprotokoll speichern und Testumgebung wiederherstellen

Verwenden Sie das ausgefüllte Beispiel als Vorlage. Hängen Sie jedes Berichtspaar an Ihr Ticket an oder legen Sie es im freigegebenen Nachweisspeicher ab. Übernehmen Sie aus **jedem Bericht den Verarbeitungszeitpunkt und den Domänencontroller**. Beschränken Sie den Zugriff auf die HTML-Berichte, da sie Computer, Konten, Gruppen und Richtlinieneinstellungen offenlegen.

| Protokollfeld | Beispiel aus der Testumgebung |
|--------------|-------------|
| **Ziel** | `LAB-PC01`, Computerrichtlinien, OU `GPResult-Lab` |
| **Erwartete Einstellung** | Sehr detaillierte Statusmeldungen anzeigen, **Aktiviert** |
| **Geltungsbereich** | `01-scope-before.html` / `01-scope-after.html`. Verknüpfung mit der OU hinzugefügt. Das Ziel-GPO wurde sichtbar und angewendet. |
| **Sicherheit** | `02-security-before.html` / `02-security-after.html`. Testcomputer erhielt die Berechtigungen zum Lesen und Übernehmen der Richtlinie. Die Verweigerung entfiel. |
| **Vorrang** | `03-precedence-before.html` / `03-precedence-after.html`. Ziel-GPO auf Verknüpfungsposition 1 verschoben. Nun bestimmt das Ziel-GPO die Einstellung anstelle des zweiten GPOs. |

Übernehmen Sie diese Felder für jede HTML-Datei in das Ticket.

```text
Berichtsdatei:
Erfassungszeit und Zeitzone:
Zeit der letzten Verarbeitung der Computerrichtlinie:
Domänencontroller:
GPO-Status oder Grund der Ablehnung:
Vorrangiges GPO und Einstellungswert:
```

Falls der Bericht veraltet bleibt oder die Aktualisierung fehlschlägt, öffnen Sie **Ereignisanzeige > Anwendungs- und Dienstprotokolle > Microsoft > Windows > GroupPolicy > Betriebsbereit**. Ordnen Sie den fehlgeschlagenen Zyklus anhand seiner **ActivityID** zu. Prüfen Sie dann den protokollierten Fehler und den Domänencontroller, der die Richtlinie verarbeitet hat. Stellen Sie nach einer Änderung sicher, dass der Client durch Domänenreplikation den neuen Stand des GPOs und seiner Verknüpfung sieht, bevor Sie weitere Änderungen vornehmen. Bei einem Problem mit einer Benutzerrichtlinie erfassen Sie die Ergebnisse mit `gpresult /scope user /h user.html` in der Sitzung des betroffenen Benutzers. Microsoft beschreibt in der [Anleitung zur Fehlerbehebung bei Gruppenrichtlinien](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance), wie Sie die Ereignisse zuordnen.

Entfernen Sie zum Abschluss nur die beiden Testverknüpfungen, aktualisieren Sie die Computerrichtlinie und erstellen Sie einen abschließenden Bericht. Prüfen Sie, ob beide Test-GPOs fehlen, und vergleichen Sie die Einstellung mit dem Ausgangszustand. Bewahren Sie für jede Entscheidung das Vorher-Nachher-Paar auf, damit die nächste zuständige Person nachvollziehen kann, was sich geändert hat und warum.
