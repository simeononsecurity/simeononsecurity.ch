---
title: "NIST SP 800-88 Rev. 2: gids voor het veilig wissen van opslagmedia"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Kies Clear, Purge of Destroy voor HDD’s, SSD’s en verwisselbaar flashgeheugen. Controleer en registreer het resultaat."
tags: ["Veilig wissen", "NIST SP 800-88", "Harde schijven", "SSD’s", "USB-sticks", "Optische schijven", "Gegevensbeveiliging"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Iemand houdt een USB-stick vast naast een versnipperaar"
coverCaption: ""
---

Na gewoon verwijderen of snel formatteren zijn gevoelige bestanden soms nog terug te halen op afgedankte harde schijven, SSD’s en USB-sticks. Hoe maak je jouw opslagmedium veilig voor hergebruik of afvoer? Kies **Clear, Purge of Destroy** op basis van de opslagtechnologie, de gevoeligheid van de gegevens, de bestemming en het organisatiebeleid. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) verving revisie 1 in september 2025.

{{< section-alias "waarom-verwijderbare-media-veilig-wissen" "methoden-uit-nist-800-88-revision-1" "fysieke-vernietiging" "clear-wissen" "purge-grondige-reiniging" >}}

## Logisch wissen, grondig wissen en vernietigen

- **Logisch wissen (Clear).** Pas logische technieken toe op alle opslaglocaties die de gebruiker kan adresseren. Dit beschermt tegen eenvoudig, niet-invasief herstel via de gebruikersinterface.
- **Grondig wissen (Purge).** Maakt herstel met de meest geavanceerde laboratoriumtechnieken onhaalbaar. Het medium blijft mogelijk herbruikbaar. Geef waar mogelijk de voorkeur aan Purge. Afhankelijk van het apparaat omvat een goedgekeurde techniek bijvoorbeeld een speciale overschrijfopdracht, het wissen van blokken of cryptografisch wissen. Herhaald overschrijven vanaf het hostsysteem maakt van Clear geen Purge.
- **Vernietigen (Destroy).** Maakt herstel met de meest geavanceerde laboratoriumtechnieken onhaalbaar en sluit hergebruik voor opslag uit. Gebruik goedgekeurde apparatuur en een procedure die bij het medium past.

Rev. 2 beschrijft hoe je een methode kiest en het resultaat beoordeelt. Raadpleeg voor apparaatspecifieke technieken [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) of een andere norm die je organisatie accepteert. Toets het exacte model en de interface aan de goedgekeurde procedure.

## Kies een techniek per opslagmedium

- **Magnetische harde schijf (HDD).** Als het beleid Clear toestaat, overschrijf je alle door de gebruiker adresseerbare locaties met een goedgekeurde techniek. Gebruik voor Purge een goedgekeurde ingebouwde techniek met gedocumenteerde dekking van gebieden buiten het bereik van gewone schrijfbewerkingen, zoals omgeleide sectoren. Goedgekeurd demagnetiseren is een optie voor geschikte magnetische schijven als hergebruik niet nodig is.
- **SSD.** Slijtageverdeling, reservecapaciteit en omgeleide blokken beperken het bereik van schrijfbewerkingen vanaf het hostsysteem. Gebruik voor Purge een goedgekeurde techniek die het apparaat ondersteunt, zoals blokken wissen of cryptografisch wissen onder de juiste voorwaarden. Demagnetiseren werkt niet bij SSD’s.
- **USB-stick of geheugenkaart.** Als het beleid Clear toestaat, gebruik je een goedgekeurde techniek voor alle door de gebruiker adresseerbare opslag. Controleer of het specifieke apparaat en de aansluiting toegang bieden tot een goedgekeurde Purge-techniek. Als Purge verplicht is en geen goedgekeurde techniek zowel beschikbaar als verifieerbaar is, gebruik je een goedgekeurde vernietigingsmethode.
- **Optische schijf.** Als geen goedgekeurde logische techniek de vereiste bescherming biedt, bijvoorbeeld bij een eenmalig beschrijfbare cd, dvd of Blu-ray-disc, gebruik je een goedgekeurde vernietigingsmethode voor optische media.

Gebruik **cryptografisch wissen** alleen als passende versleuteling vanaf het begin of sinds de laatste effectieve sanering alle doelgegevens beschermde en de procedure alle relevante sleutelkopieën wist, inclusief herstelbare reservekopieën en in bewaring gegeven kopieën. Controleer de betrouwbaarheid van de implementatie en welke sleutels de procedure afdekt. Zie [Rev. 2, paragraaf 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "conclusie" >}}

## Verifieer, valideer en registreer

1. **Verifieer de uitvoering.** Controleer de voltooiingsstatus, fouten, afwijkingen en de toestand van het apparaat. Inspecteer bij vernietiging de resten en controleer welke apparatuur is ingezet.
2. **Valideer het resultaat.** Stel vast of de techniek en het bewijs aan de vereiste bescherming voldoen. Als validatie mislukt, houd je het apparaat onder gecontroleerd beheer en kies je een andere goedgekeurde techniek of een strengere methode.
3. **Registreer de bestemming.** Leg de apparaatidentificatie, het soort opslagmedium, de methode, de techniek, de uitvoerder, de datum, het verificatiebewijs, het validatiebesluit en de bestemming vast. Zie [Rev. 2, paragrafen 4.5–4.6 en bijlage C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Stel dat een SSD met gevoelige gegevens je organisatie verlaat. Als het beleid Purge vereist en het model een goedgekeurde techniek voor het wissen van blokken ondersteunt, registreer je de uitkomst van de opdracht en valideer je de dekking voor vrijgave. Meldt het apparaat een fout en is er geen andere goedgekeurde Purge-techniek, houd de schijf dan onder beheer tot goedgekeurde vernietiging en leg de bestemming vast.

Biedt een programma een verouderd overschrijfprofiel, controleer dan de feitelijke dekking en goedkeuring voordat je een methode kiest. Zie de [geschiedenis van DoD 5220.22-M-overschrijfprofielen](/articles/dod-5220.22-m-data-sanitization-summarized/).
