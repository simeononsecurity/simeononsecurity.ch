---
title: "Supportende für Dev Home und Einrichtung von Dev Drive unter Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft beendete den Support für Dev Home im Mai 2025. Richten Sie Dev Drive in den Einstellungen von Windows 11 ein."
tags: ["Dev Home", "Dev Drive", "Windows-Entwicklung", "Entwicklungs-Workflow", "anpassbare Widgets", "Maschinenkonfiguration", "GitHub-Integration", "optimierte Lagerung", "Windows-Entwickler", "gestraffter Arbeitsablauf", "Kodexmanagement", "Projektüberwachung", "Speicheroptimierung", "Entwicklungswerkzeuge", "Entwicklerproduktivität", "Windows-Umgebung", "ReFS Volumenformat", "Leistungsoptimierung", "Leistung des Dateisystems", "GitHub-Repositories", "Speicherlösung", "Fenster 11", "Speicherverwaltung", "effiziente Zusammenarbeit", "Entwicklungswerte", "Produktivitätswerkzeuge", "Windows-Entwicklungsdokumente", "Entwicklungseffizienz", "Workflow-Optimierung", "Windows-Entwicklungsumgebung"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Eine Cartoon-Illustration zeigt einen Entwickler bei der Arbeit am Computer."
coverCaption: ""
---

Microsoft beendete den Support für Dev Home im Mai 2025. Dev Drive ist unter Windows 11 weiterhin verfügbar. Sie erstellen ein Entwicklerlaufwerk in den **Windows-Einstellungen**, ohne Dev Home zu installieren.

{{< section-alias "dev-drive-verbesserter-speicherplatz-für-windows-entwickler" "hauptmerkmale-von-dev-drive" >}}

## Dev Drive in den Einstellungen von Windows 11 einrichten

Dev Drive ist ein Speichervolume auf Basis des Resilient File System (ReFS), das für Entwicklungsaufgaben optimiert ist. Sie benötigen Windows 11 ab Build 22621.2338, lokale Administratorrechte und mindestens 50 GB freien Speicherplatz. Microsoft nennt 8 GB Arbeitsspeicher als Mindestanforderung und empfiehlt 16 GB.

1. Öffnen Sie **Einstellungen** > **System** > **Speicher** > **Erweiterte Speichereinstellungen** > **Datenträger & Volumes**. Wählen Sie **Entwicklerlaufwerk erstellen**.
2. Wählen Sie **Neue VHD erstellen**, um eine virtuelle Festplatte einzurichten, ohne die Größe einer Partition zu ändern. Geben Sie einen Namen ein, wählen Sie einen Ordner in Ihrem Benutzerprofil und legen Sie die Kapazität auf mindestens 50 GB fest. Microsoft empfiehlt **VHDX** und den Typ **Dynamisch erweitern**. Folgen Sie den weiteren Anweisungen, um das Volume zu erstellen.
3. Öffnen Sie im Datei-Explorer **Dieser PC** und prüfen Sie, ob das neue Laufwerk angezeigt wird. Verwenden Sie es für Quellcode-Repositories, Paketcaches und Build-Ausgaben. Lassen Sie Anwendungen wie Ihren Editor auf dem bisherigen Laufwerk.

Wenn Sie eine physische Partition verwenden möchten, wählen Sie **Größe eines vorhandenen Volumes ändern**, um Speicherplatz freizugeben. Falls die Option für nicht zugewiesenen Speicherplatz auf dem Datenträger angezeigt wird, können Sie diese wählen. Sie benötigen mindestens 50 GB nicht zugewiesenen Speicherplatz. Sichern Sie Ihre Dateien vor der Größenänderung. Legen Sie die Bezeichnung, den Laufwerkbuchstaben und die Größe des neuen Volumes fest. Windows kennzeichnet das neue Volume bei der Formatierung als Entwicklerlaufwerk. Windows unterstützt die direkte Konvertierung eines vorhandenen Volumes nicht. Beim erneuten Formatieren eines Volumes wird sein Inhalt gelöscht.

Fehlt die Option **Entwicklerlaufwerk erstellen**, suchen Sie nach Windows-Updates und starten Sie den PC neu. Fragen Sie bei einem vom Arbeitgeber verwalteten PC Ihre Administration, ob die Richtlinie Entwicklerlaufwerke zulässt.

{{< section-alias "dev-home-das-kontrollzentrum-für-windows-entwickler" "die-wichtigsten-funktionen-von-dev-home" >}}

## Wofür Dev Home gedacht war

Dev Home war ein Dashboard für die Windows-Entwicklung. Seine Widgets zeigten die Aktivität von CPU, GPU, Arbeitsspeicher, Netzwerk und GitHub. Die Tools zur Rechnerkonfiguration halfen beim Installieren von Apps, Klonen von Repositories, Anwenden einer WinGet-Konfiguration und Erstellen eines Entwicklerlaufwerks. Das [Video zur Einführung im Jahr 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) stellt die damalige App Dev Home vor.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "fazit" "referenzen" >}}

## Quellen

- [Microsoft Learn: Archivierte Dev-Home-Dokumentation](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: Dev Drive unter Windows 11 einrichten](https://learn.microsoft.com/en-us/windows/dev-drive/)
