---
title: "GPResult: Fehlende Windows-Gruppenrichtlinien untersuchen"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Finden Sie mit GPResult fehlende oder abgelehnte GPOs und prüfen Sie, welches GPO eine Einstellung vorgibt."
genre: ["Windows-Administration", "Active Directory"]
tags: ["GPResult", "Gruppenrichtlinien", "Problembehandlung"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Ineinandergreifende Zahnräder auf dunklem Hintergrund."
coverCaption: ""
---

Warum hat eine Windows-Einstellung den vorgesehenen Benutzer oder Computer nicht erreicht? **GPResult** zeigt den **Richtlinienergebnissatz (RSoP)** für ein bestimmtes Konto oder Gerät. Der HTML-Bericht zeigt, ob ein Gruppenrichtlinienobjekt (GPO) fehlt, abgelehnt wurde oder zwar gilt, aber ein anderes GPO die Einstellung vorgibt.

- **Wo Sie den Befehl ausführen.** Öffnen Sie die Eingabeaufforderung auf dem betroffenen Gerät mit Windows 11 oder Windows Server. Das Gerät muss einer Active Directory-Domäne angehören.
- **Was Sie brauchen.** Halten Sie das erwartete GPO und die erwartete Einstellung fest. Verwenden Sie für Benutzerrichtlinien die Sitzung des betroffenen Benutzers und für Computerrichtlinien eine Eingabeaufforderung mit erhöhten Rechten.
- **Zeit und Aufwand.** Für das Erstellen und Lesen des ersten Berichts brauchen Sie etwa 5 bis 10 Minuten. Zum Lesen des Berichts sind keine Änderungen an Domänenrichtlinien erforderlich.

## Bericht auf dem betroffenen Computer erstellen

Führen Sie in der Sitzung des betroffenen Benutzers den ersten Befehl für Benutzerrichtlinien aus. Führen Sie für Computerrichtlinien den zweiten Befehl auf demselben Gerät in einer Eingabeaufforderung mit erhöhten Rechten aus.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Öffnen Sie die Datei im temporären Ordner des Kontos, das den Befehl ausgeführt hat. Wenn die Datei bereits vorhanden ist, wählen Sie einen neuen Dateinamen, damit der frühere Bericht erhalten bleibt. Prüfen Sie vor dem Vergleich der Ergebnisse den angegebenen Benutzer oder Computer und den Zeitpunkt der Richtlinienverarbeitung. Für eine Textzusammenfassung verwenden Sie im selben Geltungsbereich `gpresult /scope user /r` oder `gpresult /scope computer /r`. Die [Befehlsreferenz für GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) führt die Berichtsoptionen und plattformspezifischen Hinweise auf.

Verwenden Sie unter Windows ARM64 `"%SystemRoot%\SysWOW64\gpresult.exe"` anstelle von `gpresult` mit denselben Argumenten. Lehnt [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) die Option `/h` ab, nutzen Sie die Zusammenfassung mit `/r` und prüfen Sie das Ereignisprotokoll wie unten beschrieben.

## Bericht auswerten und die nächste Prüfung wählen

| Anzeige im Bericht | Nächster Prüfschritt |
| --- | --- |
| Das GPO steht unter den abgelehnten oder herausgefilterten Richtlinien | Lesen Sie die Begründung. Prüfen Sie den Sicherheitsfilter, den WMI-Filter oder ob der betreffende GPO-Bereich deaktiviert ist. |
| Das GPO steht in keiner der beiden Listen | Prüfen Sie die OU des Kontos, die aktivierten Verknüpfungen, die Vererbung und die Ereignisse zur Gruppenrichtlinienverarbeitung. |
| Das GPO wurde angewendet, aber die Einstellung weicht ab | Suchen Sie die Einstellung im Bericht und prüfen Sie, welches GPO sie vorgibt. Vergleichen Sie die Rangfolge in der Gruppenrichtlinien-Verwaltungskonsole (GPMC). |

**Beispiel.** Ana meldet sich an `PC-01` an und erwartet, dass `Pilot-User` den Befehl „Ausführen“ aus dem Startmenü entfernt. Laut ihrem Benutzerbericht wurde `Pilot-User` durch die Sicherheitsfilterung abgelehnt. Prüfen Sie die Mitgliedschaft in der vorgesehenen Testgruppe und die GPO-Berechtigungen **Lesen** und **Gruppenrichtlinie übernehmen** in der GPMC. Melden Sie sich nach einer autorisierten Korrektur ab und wieder an. Erstellen Sie einen neuen Bericht. Prüfen Sie, ob das GPO gilt und die erwartete Einstellung vorgibt. Das Beispiel zeigt, welche Ergebnisse im Bericht zu erwarten sind.

Prüfen Sie bei Benutzerrichtlinien außerdem, ob das [betroffene Computerkonto Leseberechtigung hat](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions), um das GPO abzurufen.

## Wenn GPResult die Ursache nicht erklärt

Öffnen Sie auf dem betroffenen Computer in der Ereignisanzeige das Gruppenrichtlinienprotokoll **Betriebsbereit**. Ordnen Sie die Ereignisse anhand der **ActivityID** dem letzten fehlgeschlagenen Verarbeitungsvorgang zu. Folgen Sie [Microsofts Anleitung zur Problembehandlung bei Gruppenrichtlinien](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance), um die Ereignisse nachzuverfolgen. Geben Sie die Berichte nur innerhalb Ihrer Organisation weiter. Sie können Konto- und Gerätenamen sowie Richtlinieneinstellungen enthalten.

Wenn der Bericht auf das falsche Konto oder die falsche Verknüpfung hinweist, lesen Sie vor einer Änderung des Geltungsbereichs nach, [wie Windows-GPOs Benutzer und Computer erreichen](/articles/what-are-gpos-group-policy-objects/).
