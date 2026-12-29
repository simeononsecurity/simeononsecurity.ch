---
title: "Windows Server 2019 und 2022 im Vergleich: Wann lohnt sich 2025?"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Vergleichen Sie Windows Server 2022 und Server 2019 hinsichtlich Sicherheit, Verwaltung, Automatisierung, Leistung und Planung des Umstiegs."
tags: ["Windows Server 2022", "Aktualisierung", "Unternehmen", "Sicherheit", "Verwaltung", "Automatisierung", "Leistung", "Skalierbarkeit", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Ein Bild von einem Serverraum mit Reihen von Servern, auf denen Windows Server 2022 läuft. Die Server sollten übersichtlich angeordnet und gut beleuchtet sein, was auf eine gut gewartete und effiziente IT-Infrastruktur hindeutet."
coverCaption: ""
---
## Einleitung

So wie sich die Technologie weiterentwickelt, so entwickelt sich auch die Software, die wir für den Betrieb unserer Unternehmen verwenden. Microsoft Windows Server betreibt geschäftskritische Anwendungen auf mehreren unterstützten Versionen. Vergleichen Sie 2019 und 2022 bei Sicherheit, Verwaltung und Kapazität, bevor Sie 2022 oder 2025 als Ziel wählen.

## Zwischen 2019, 2022 und 2025 entscheiden

| Entscheidung | Wann sie passt | Ende des erweiterten Microsoft-Supports |
| --- | --- | --- |
| Bei [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) bleiben | Eine erforderliche Anwendung oder ein Treiber blockiert den Wechsel. Installieren Sie weiter Patches und planen Sie die Migration. | 9. Januar 2029 |
| Auf [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) wechseln | Der Anbieter unterstützt 2022 und hat 2025 noch nicht freigegeben. | 14. Oktober 2031 |
| [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) prüfen | Workload, Hardware und Anbieter unterstützen die neuere Version oder Sie planen eine neue Bereitstellung. | 14. November 2034 |

[Von Microsoft veröffentlichte Wartungsdaten für Windows Server](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

__________________________________________________________________________________

### Erweiterte Sicherheitsfunktionen

Einer der Hauptgründe für einen Umstieg auf Windows Server 2022 sind die verbesserten Sicherheitsfunktionen. [Abgeschirmte virtuelle Maschinen](https://learn.microsoft.com/en-us/windows-server/security/guarded-fabric-shielded-vm/guarded-fabric-and-shielded-vms) gibt es bereits unter Server 2019. Bei Windows-Containern ermöglicht Server 2022 die Authentifizierung mit gruppenverwalteten Dienstkonten (gMSA) auf Hosts außerhalb der Domäne über eine portable Identität.

Windows Server 2022 aktiviert TLS 1.3 standardmäßig auf Protokollebene. Anwendungen müssen TLS 1.3 unterstützen. Der Secured-Core-Schutz hängt von kompatibler Hardware, Firmware, Treibern und Konfiguration ab. Siehe [Neuerungen in Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

[Microsoft Defender für Endpunkt](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server), früher Defender ATP, bietet Erkennung und Reaktion auf Bedrohungen unter 2019 und 2022. Binden Sie berechtigte Server in den Dienst ein.

__________________________________________________________________________________

### Verbesserte Verwaltung und Automatisierung

Das zentrale [Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/installation-options) verwaltet auch Server 2019. Diese Plattform erleichtert den Administratoren die Verwaltung und Überwachung ihrer Server sowie die Durchführung gängiger Aufgaben wie das Erstellen und Bereitstellen virtueller Maschinen. Für Server 2022 zeigt es den Secured-Core-Status an und erlaubt das Einschalten unterstützter Funktionen.

Automatisieren Sie Routineaufgaben wie Updates und Sicherungen auf beiden Versionen, um Handarbeit zu reduzieren und Abläufe einheitlich zu halten. Diese verbesserte Automatisierung kann Unternehmen Zeit und Geld sparen, da sie den Bedarf an manuellen Eingriffen reduziert und sicherstellt, dass wichtige Aufgaben konsistent und effizient ausgeführt werden. Testen Sie Updates, Sicherungen und Wiederherstellungen unter der Zielversion.

__________________________________________________________________________________

### Verbesserte Leistung und Skalierbarkeit

Microsoft nennt für Server 2022 auf unterstützter Hardware bis zu 48 TB Arbeitsspeicher und 2.048 logische Kerne. Das sind Obergrenzen für den Host. Messen Sie Durchsatz und Latenz mit Ihrer eigenen Workload.

Für größere VMs nennt Microsoft bis zu 240 virtuelle Prozessoren pro Generation-2-VM unter Hyper-V auf Server 2019 und bis zu 1.024 unter Server 2022. Beide Hyper-V-Hosts unterstützen bis zu 1.024 laufende VMs pro Server. Prüfen Sie die [Hyper-V-Grenzen](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/maximum-scale-limits) und die Grenzen des Gastbetriebssystems vor der Dimensionierung.

__________________________________________________________________________________

## Upgradepfad nach Rolle und Bereitstellung prüfen

Für Server ohne Cluster führt Microsoft direkte In-Place-Upgrades von 2019 auf 2022 und von 2019 auf 2025 per Installationsmedium auf. Prüfen Sie anhand der [Upgrade-Matrix](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) die Unterstützung für Rolle, Edition, Installationsart und Sprache.

Beim rollierenden Betriebssystemupgrade eines Failoverclusters ist nur jeweils eine Version möglich: 2019 auf 2022 auf 2025. Prüfen Sie das Verfahren in der [Matrix für Rollen und Features](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Nutzen Sie rollierende Upgrades nur für geeignete Workloads wie Hyper-V im Cluster oder Scale-Out File Server. Verwenden Sie für Failovercluster auf Azure Local den Lifecycle Manager.

Die Rollenmatrix nennt für DNS-Server, DHCP-Server und Webserver (IIS) sowohl In-Place-Upgrades als auch die Migration. Nutzen Sie die Migration, wenn die Rolle auf einen anderen Host wechseln soll.

Für Active Directory Domain Services empfiehlt Microsoft, [einen neuen Domänencontroller hinzuzufügen und den älteren herabzustufen](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Für Azure-VMs gilt das [Upgradeverfahren für Azure-VMs](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade). Prüfen Sie die Anforderung für verwaltete Datenträger.

## Fazit

Server 2022 bietet zusätzliche Sicherheits-, Verwaltungs- und Kapazitätsfunktionen für Workloads mit entsprechendem Bedarf. Gleichen Sie diese mit der Anwendungsunterstützung ab und planen Sie eine verlässliche Wiederherstellung.

Prüfen Sie zuerst 2025 für unterstützte Workloads. Wählen Sie 2022, wenn die Kompatibilität es verlangt. Geben Sie jeder Ausnahme für 2019 ein Enddatum. Prüfen Sie vor der Terminplanung den Pfad, testen Sie eine Wiederherstellung und halten Sie die Kriterien für die Rückkehr zum vorherigen Stand fest.
