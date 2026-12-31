---
title: "Einde ondersteuning voor Dev Home en Dev Drive instellen in Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft stopte in mei 2025 met de ondersteuning van Dev Home. Maak een Dev Drive via Instellingen in Windows 11."
tags: ["Dev Home", "Dev Drive", "Windows ontwikkeling", "ontwikkelingsworkflow", "aanpasbare widgets", "machineconfiguratie", "GitHub-integratie", "geoptimaliseerde opslag", "Windows ontwikkelaars", "gestroomlijnde workflow", "codebeheer", "projecttoezicht", "opslagoptimalisatie", "ontwikkelingshulpmiddelen", "productiviteit van ontwikkelaars", "Windows-omgeving", "ReFS volumeformaat", "prestatie-optimalisatie", "prestaties van het bestandssysteem", "GitHub-repositories", "opslagoplossing", "Windows 11", "opslagbeheer", "efficiënte samenwerking", "ontwikkelingsactiva", "productiviteitsmiddelen", "Windows Documenten", "ontwikkelingsrendement", "workflow optimalisatie", "Windows ontwikkelingsomgeving"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Cartoonillustratie van een ontwikkelaar die achter een computer werkt."
coverCaption: ""
---

Microsoft stopte in mei 2025 met de ondersteuning van Dev Home. Dev Drive is nog beschikbaar in Windows 11. U maakt een Dev Drive via **Windows-instellingen** zonder Dev Home te installeren.

{{< section-alias "dev-drive-verbeterde-opslag-voor-windows-ontwikkelaars" "belangrijkste-kenmerken-van-dev-drive" >}}

## Dev Drive instellen in Windows 11

Een Dev Drive is een opslagvolume op basis van het Resilient File System (ReFS), geoptimaliseerd voor ontwikkeltaken. U hebt Windows 11 build 22621.2338 of nieuwer, lokale beheerdersrechten en minstens 50 GB vrije schijfruimte nodig. Microsoft noemt 8 GB geheugen als minimum en raadt 16 GB aan.

1. Open **Instellingen** > **Systeem** > **Opslag** > **Geavanceerde opslaginstellingen** > **Schijven en volumes**. Kies **Dev Drive maken**.
2. Kies **Nieuwe VHD maken** om een virtuele harde schijf in te stellen zonder de grootte van een partitie te wijzigen. Voer een naam in, kies een map in uw gebruikersprofiel en stel de capaciteit in op minstens 50 GB. Microsoft raadt **VHDX** en **Dynamisch uitbreiden** aan. Volg de overige stappen om het volume te maken.
3. Open **Deze pc** in Verkenner en controleer of het nieuwe station verschijnt. Gebruik het voor broncodeopslagplaatsen, pakketcaches en buildbestanden. Laat toepassingen zoals uw editor op hun gebruikelijke station staan.

Wilt u een fysieke partitie gebruiken? Kies **Het formaat van een bestaand volume wijzigen** om ruimte vrij te maken of kies de optie voor niet-toegewezen schijfruimte als die verschijnt. U hebt minstens 50 GB niet-toegewezen ruimte nodig. Maak een back-up van uw bestanden voordat u de grootte wijzigt. Stel de naam, stationsletter en grootte van het nieuwe volume in. Windows wijst het nieuwe volume bij het formatteren aan als Dev Drive. Windows ondersteunt geen directe omzetting van een bestaand volume. Als u een volume opnieuw formatteert, wist u de inhoud.

Ontbreekt **Dev Drive maken**? Controleer of er Windows-updates beschikbaar zijn en start de pc opnieuw op. Beheert uw organisatie de pc? Vraag uw beheerder dan of het beleid Dev Drive toestaat.

{{< section-alias "dev-home-het-controlecentrum-voor-windows-ontwikkelaars" "belangrijkste-kenmerken-van-dev-home" >}}

## Waar Dev Home voor diende

Dev Home was een dashboard voor Windows-ontwikkelaars. De widgets toonden processor-, GPU-, geheugen- en netwerkgegevens, plus activiteit op GitHub. Met de configuratiehulpmiddelen konden ontwikkelaars apps installeren, opslagplaatsen klonen, een WinGet-configuratie toepassen en een Dev Drive aanmaken. De [introductievideo uit 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) laat de voormalige Dev Home-app zien.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "conclusie" "referenties" >}}

## Bronnen

- [Microsoft Learn: gearchiveerde documentatie over Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: een Dev Drive instellen in Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
