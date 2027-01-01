---
title: "Kumulative Sicherheitsupdates in Windows installieren"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Erfahre, wie du kumulative Sicherheitsupdates in Windows installierst und dein System mit bewährten Verfahren vor Cyberangriffen schützt."
tags: ["Windows", "Sicherheitsupdates", "Cybersicherheit", "Systemsicherheit", "Microsoft", "kumulative Updates", "Patchverwaltung", "Datensicherung", "Spectre Meltdown", "Verschlüsselung", "Systemschwachstellen", "Systemupdates", "Patchbereitstellung", "Nicht-Produktionsumgebungen", "Systemkonfiguration", "IT-Sicherheit", "Patchverwaltungssystem", "Schwachstellenscans", "Versionshinweise", "Systemwartung"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Ein Techniker mit unterschiedlichem Hintergrund sitzt an einem Schreibtisch vor einem Monitor mit der Windows-Updateanzeige. Um ihn herum liegen technische Geräte. Blaue und grüne Akzente beleuchten den dunklen Raum."
coverCaption: ""
---

**Kumulative Sicherheitsupdates in Windows installieren**

Microsoft veröffentlicht **kumulative Sicherheitsupdates**, um Windows-Schwachstellen zu beheben. Wähle das Paket für deine Windows-Version und Prozessorarchitektur. Es enthält frühere Korrekturen für die Wartungsbasis und die neuen Fehlerbehebungen.

## Warum kumulative Sicherheitsupdates wichtig sind

**Kumulative Sicherheitsupdates** sind entscheidend, um dein Windows-System zu schützen. Sie schließen Schwachstellen und Sicherheitslücken, die Cyberangreifer ausnutzen könnten. Wenn du diese Updates nicht installierst, kann es zu erheblichen Sicherheitsproblemen und Datenschutzverletzungen kommen.

## Kumulative Sicherheitsupdates verstehen

Mit einem **kumulativen Update** musst du nicht jeden früheren Monatspatch einzeln installieren. Seit Windows 11 24H2 benötigt die Installation aus dem Microsoft Update Catalog weiterhin alle für das Zielupdate aufgeführten vorangehenden Checkpoints. Sieh in [Microsofts Leitfaden zu Checkpoint-Updates](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates) nach.

______

## Kumulative Sicherheitsupdates installieren

Die Installation eines **kumulativen Sicherheitsupdates** in Windows besteht aus wenigen einfachen Schritten:

1. **Nach Updates suchen:** Öffne in Windows 11 **Einstellungen > Windows Update** oder suche im Startmenü nach Windows Update. Wähle **Nach Updates suchen**. Halte dich auf verwalteten Rechnern an den Updateplan deiner Organisation.

2. **Herunterladen und installieren:** Verwende nach Möglichkeit Windows Update. Es berücksichtigt die Checkpoint-Voraussetzungen automatisch. Wähle bei manueller Installation aus dem Katalog die passende Architektur und installiere die erforderlichen Checkpoints in der richtigen Reihenfolge vor dem Zielupdate.

3. **Neu starten:** Starte den Computer nach der Installation neu, damit die Updates übernommen werden. Starte ihn auch dann neu, wenn Windows dich nicht dazu auffordert, denn manche Updates werden erst nach einem Neustart wirksam.

4. **Installiertes Update prüfen:** Öffne in Windows 11 **Einstellungen > Windows Update > Updateverlauf** und suche nach der KB-Nummer. Suche im Startmenü nach **`winver`** und vergleiche den laufenden Betriebssystembuild mit dem Eintrag für deine Windows-Version im [Windows-11-Versionsverlauf von Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). Den Menüpfad findest du in den [häufig gestellten Fragen zu Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq).

**Praxisbeispiel.** [KB5066835](https://support.microsoft.com/help/5066835) entspricht bei Windows 11 24H2 dem Build **26100.6899** und bei 25H2 dem Build **26200.6899**. Ist ein neueres kumulatives Update installiert, prüfe dessen KB-Nummer und Build in derselben Tabelle. Liegt das Gerät noch unter dem Zielbuild für seine Version, notiere vor einem erneuten Versuch den installierten Build, die vorgesehene KB-Nummer und Fehler aus dem Updateverlauf.

**Lies die Versionshinweise**, um zusätzliche Schritte für Funktionen oder Einstellungen zu erkennen. [Microsofts Hinweise für Windows-Clients](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) erklären die passenden Registrierungseinstellungen für Spectre- und Meltdown-Gegenmaßnahmen und deren Auswirkungen auf die Leistung.

Mit diesen Schritten bleibt dein Windows-System mit den neuesten Sicherheitspatches auf dem aktuellen Stand und vor Cyberbedrohungen geschützt.

______

## Bewährte Verfahren für kumulative Sicherheitsupdates

Beachte diese bewährten Verfahren, damit **kumulative Sicherheitsupdates** ordnungsgemäß installiert werden.

### Patchhinweise lesen

Lies vor der Installation eines **kumulativen Sicherheitsupdates** sorgfältig die **Versionshinweise**. Sie enthalten wichtige Informationen zum Patch, etwa zu bekannten Problemen, Systemanforderungen und Voraussetzungen. So kannst du die Kompatibilität mit deinem System prüfen und Probleme während der Installation vermeiden.

Das **Windows-10-Update vom März 2021** [KB5000802](https://support.microsoft.com/help/5000802) führte etwa in den Versionen 2004 und 20H2 beim Drucken aus bestimmten Anwendungen auf bestimmten Druckern zu Abstürzen. Der Eintrag zu bekannten Problemen nennt den Fehler und Microsofts Korrekturupdate.

**Manche Patches erfordern nach der Installation zusätzliche Konfigurationen oder geänderte Einstellungen.** Die Versionshinweise für jedes Update enthalten dazu Informationen. Befolge die Anweisungen sorgfältig, damit der Patch korrekt installiert und konfiguriert wird.

Lies die Versionshinweise vor der Installation eines kumulativen Sicherheitsupdates. So kannst du mögliche Probleme vermeiden und das Update korrekt installieren.```

### Kumulative Patches

Prüfe vor einer manuellen Installation den **Updatekanal**. Windows Update oder WSUS berücksichtigen die Checkpoints. Öffne im Microsoft Update Catalog den Downloaddialog für das Zielupdate und ermittle die vorangehenden Checkpoints, bevor du das Offlinepaket zusammenstellst.

**Prüfe trotzdem die Versionshinweise jedes Patches, um festzustellen, ob alle früheren Patches enthalten sind.** In der Regel ist das der Fall, aber es gibt Ausnahmen. Ein Patch, der nach dem letzten kumulativen Update veröffentlicht wurde, ist möglicherweise nicht im neuesten Update enthalten und muss dann separat installiert werden.

**Prüfe Konfigurationsänderungen separat.** Aktuelle Versionshinweise erwähnen unter Umständen ältere Einstellungen nicht mehr, die du weiterhin brauchst, etwa Registrierungseinstellungen für bestimmte Spectre- und Meltdown-Gegenmaßnahmen. Prüfe die ursprünglichen Hinweise zu den Funktionen, die du nutzt.

Kumulative Patches umfassen normalerweise alle früheren Sicherheitsupdates und Patches. Prüfe dennoch die Versionshinweise, damit dein System geschützt ist.

### Zusätzliche Anforderungen

Prüfe vor der Einführung **zusätzliche Voraussetzungen**. Die passende Abwehr gegen Spectre und Meltdown hängt von der Schwachstelle und der Systemkonfiguration ab. Teste die Auswirkungen auf die Leistung auf einem repräsentativen Gerät.

**Lies die Versionshinweise und erfülle alle zusätzlichen Anforderungen, um Probleme zu vermeiden.** Dazu kann es gehören, neue Einstellungen vorzunehmen oder bestehende Konfigurationen zu ändern. Mach dich mit deinem System vertraut, bevor du Änderungen vornimmst.

Wenn du die zusätzlichen Anforderungen eines **kumulativen Sicherheitsupdates** kennst, kannst du dein System geschützt halten. Nimm dir Zeit, die Versionshinweise und Anforderungen zu prüfen.

### Daten sichern

Es empfiehlt sich, vor der Installation von Updates oder Patches eine Datensicherung zu erstellen, besonders vor **kumulativen Sicherheitsupdates**. Diese Updates können erhebliche Auswirkungen auf dein System haben. Falls während der Installation ein Problem auftritt, kannst du deine Daten aus einer Sicherung wiederherstellen.

Du kannst deine Daten auf einer externen Festplatte, in einem Cloudspeicher wie Dropbox oder Google Drive oder mit einer Sicherungssoftware wie Acronis oder EaseUS sichern. Unabhängig von der Methode solltest du eine vollständige Sicherung deines Systems und deiner Daten erstellen und sie an einem sicheren Ort aufbewahren.

Zusätzlich zur Datensicherung solltest du vor der Installation des Patches einen Wiederherstellungspunkt erstellen. Er enthält eine Momentaufnahme der Systemkonfiguration und Einstellungen. Bei Problemen kannst du damit zu einem früheren Zustand zurückkehren.

Eine Datensicherung und ein Wiederherstellungspunkt vor der Installation eines **kumulativen Sicherheitsupdates** schützen dein System und deine Daten, falls es während der Installation zu Problemen kommt.

### Patches regelmäßig installieren

Installiere regelmäßig **kumulative Sicherheitsupdates**, um dein System zu schützen. Diese Patches beheben neue Schwachstellen und Sicherheitsprobleme.

Microsoft veröffentlichte 2021 beispielsweise mehrere Patches für die PrintNightmare-Schwachstelle. Sie ermöglichte es Angreifern, ein fremdes System aus der Ferne zu übernehmen. Die Installation des Microsoft-Patches schützte vor dieser Art von Angriff.

Wenn du Patches zeitnah installierst, bleibt dein System mit den neuesten Schutzmaßnahmen aktuell. Das hilft, mögliche Angriffe abzuwehren und den reibungslosen Betrieb des Systems zu sichern.

### In einer Nicht-Produktionsumgebung testen

Teste **kumulative Sicherheitsupdates** in einer Nicht-Produktionsumgebung, bevor du sie in der Produktionsumgebung installierst. So lassen sich mögliche Probleme erkennen, die durch den Patch entstehen könnten.

Angenommen, in deiner Produktionsumgebung läuft eine Webanwendung. Bevor du einen neuen Sicherheitspatch installierst, solltest du ihn in einer Nicht-Produktionsumgebung testen, um Kompatibilitäts- oder Leistungsprobleme auszuschließen.

Durch Tests in einer Nicht-Produktionsumgebung kannst du Probleme erkennen und beheben, bevor sie sich auf deine Live-Anwendung auswirken. Das verringert das Risiko von Ausfällen oder Datenverlust durch einen ungeprüften Patch.

Tests in einer Nicht-Produktionsumgebung helfen sicherzustellen, dass der Patch die Produktionsumgebung nicht beeinträchtigt.

### Ein Patchverwaltungssystem verwenden

Ein **Patchverwaltungssystem** ist ein automatisiertes Werkzeug, mit dem sich **kumulative Sicherheitsupdates** auf mehreren Systemen verwalten und bereitstellen lassen. Es automatisiert die Patchbereitstellung und senkt den Zeit- und Arbeitsaufwand, der nötig ist, um Systeme aktuell zu halten.

Verteilen Sie Updates mit **Microsoft Configuration Manager** (früher SCCM) über eine zentrale Konsole. Richten Sie einen Softwareupdatepunkt ein und synchronisieren Sie ihn. Lassen Sie die Clients nach Updates suchen und ihren Status melden. Prüfen Sie in der Pilotsammlung die installierten Updates und Suchfehler, bevor Sie die Bereitstellung ausweiten.

Ein Patchverwaltungssystem bietet unter anderem folgende Vorteile:

- **Automatische Patchbereitstellung:** Das System automatisiert die Bereitstellung und reduziert den Aufwand, Systeme aktuell zu halten.
- **Zentrale Verwaltung:** Eine zentrale Konsole erleichtert die Überwachung und Bereitstellung von Patches auf mehreren Systemen.
- **Berichte und Compliance:** Berichte und Compliance-Funktionen helfen dabei, sicherzustellen, dass Systeme aktuell sind und Sicherheitsrichtlinien erfüllen.

Ein Patchverwaltungssystem vereinfacht die Bereitstellung von Patches und hält Systeme aktuell. So sinkt das Risiko von Sicherheitsvorfällen und Ausfallzeiten.```

______

## Fazit

Die Installation **kumulativer Sicherheitsupdates** in Windows ist entscheidend, um dein System zu schützen. Befolge die in diesem Artikel beschriebenen Schritte und bewährten Verfahren, damit die Installation korrekt abläuft und dein System mit den neuesten Sicherheitspatches aktuell bleibt. Sichere deine Daten vor jedem Update und teste Patches regelmäßig in einer Nicht-Produktionsumgebung, bevor du sie in die Produktionsumgebung einspielst. So verringerst du das Risiko von Cyberangriffen und schützt dein System.

## Quellen:

[1] Microsoft. (2021, 12. Januar). Security Update Guide. Abgerufen am 22. März 2023 von https://msrc.microsoft.com/update-guide/

[2] Microsoft. Einführung in Softwareupdates in Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Abgerufen am 22. März 2023 von https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Abgerufen am 22. März 2023 von https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10. Februar). Guide to Enterprise Patch Management Technologies. Abgerufen am 22. März 2023 von https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Abgerufen am 22. März 2023 von https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
