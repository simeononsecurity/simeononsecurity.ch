---
title: "Windows Server 2019 of 2022 en wanneer je 2025 evalueert"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Vergelijk Windows Server 2019 en 2022, controleer de ondersteuningsdatums en kies een bij je workload passend upgrade- of migratiepad."
tags: ["Windows Server 2022", "Systeemupgrade", "Bedrijven", "Beveiliging", "Beheer", "Automatisering", "Prestaties", "Schaalbaarheid", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Een afbeelding van een serverruimte met rijen servers waarop Windows Server 2022 draait. De servers moeten netjes gerangschikt en goed verlicht zijn, wat duidt op een goed onderhouden en efficiënte IT-infrastructuur."
coverCaption: ""
---

## Inleiding

Kies per workload een doelversie. Behoud Windows Server 2019 tijdelijk als een gedocumenteerde afhankelijkheid een upgrade blokkeert. Ga naar 2022 als je leverancier die versie ondersteunt en 2025 nog niet heeft gecertificeerd. Evalueer 2025 eerst voor nieuwe implementaties of workloads met bevestigde ondersteuning.

## Kies tussen 2019, 2022 en 2025

| Keuze | Wanneer deze past | Einde uitgebreide ondersteuning van Microsoft |
| --- | --- | --- |
| Bij [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) blijven | Een vereiste toepassing of stuurprogramma blokkeert de overstap. Blijf updates installeren en plan de migratie. | 9 januari 2029 |
| Naar [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) overstappen | De leverancier ondersteunt 2022 en heeft 2025 nog niet gecertificeerd. | 14 oktober 2031 |
| [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) evalueren | Workload, hardware en leverancier ondersteunen de nieuwere release of je plant een nieuwe implementatie. | 14 november 2034 |

[Door Microsoft gepubliceerde onderhoudsdatums voor Windows Server](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## Verbeterde beveiligingsfuncties

Windows Server 2022 schakelt TLS 1.3 standaard in op protocolniveau. Applicaties moeten het ook ondersteunen. Secured-core-bescherming vereist compatibele hardware, firmware, stuurprogramma’s en instellingen. Zie [wat nieuw is in Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

## Verbeterd beheer en automatisering

Windows Admin Center beheert ook Server 2019. Voor Server 2022 heeft Microsoft bediening toegevoegd om beschikbare Secured-core-functies te inspecteren en in te schakelen. Test geautomatiseerde updates, back-ups en herstel op de doelversie.

## Verbeterde prestaties en schaalbaarheid

Microsoft vermeldt maximaal 48 TB geheugen en 2.048 logische kernen op ondersteunde hardware voor Server 2022. Dat zijn hostlimieten. Meet de doorvoer en latentie van je workload voordat je uitgaat van prestatiewinst.

## Controleer het upgradepad per rol en implementatie

Voor een server zonder cluster vermeldt Microsoft directe in-place upgrades van 2019 naar 2022 of 2025 via installatiemedia. Controleer rol, editie, installatietype en taal in de [upgradematrix](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Een rollende OS-upgrade van een failovercluster gaat één versie per keer vooruit, van 2019 naar 2022 en daarna naar 2025. Raadpleeg de [matrix voor rollen en functies](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features) voor de toepasselijke procedure. Gebruik rollende upgrades alleen voor geschikte workloads zoals Hyper-V in een cluster of Scale-Out File Server. Gebruik Lifecycle Manager voor failoverclusters op Azure Local.

De rollenmatrix vermeldt zowel in-place upgrades als migratie voor DNS Server, DHCP Server en Web Server (IIS). Kies migratie als de rol naar een andere host moet.

Voor Active Directory Domain Services geeft Microsoft de voorkeur aan [een nieuwe domeincontroller toevoegen en de oude degraderen](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Volg voor een Azure-VM de [upgradeprocedure voor Azure-VM’s](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) en controleer de vereiste voor beheerde schijven.

## Conclusie

Evalueer 2025 eerst voor ondersteunde workloads. Gebruik 2022 als compatibiliteit dat vereist. Geef elke uitzondering voor 2019 een einddatum. Bevestig het pad, test herstel en leg terugrolcriteria vast voordat je de wijziging inplant.
