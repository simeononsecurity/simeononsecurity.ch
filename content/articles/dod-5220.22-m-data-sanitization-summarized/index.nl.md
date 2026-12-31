---
title: "DoD 5220.22-M-overschrijving en actuele gegevenssanering"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Wat het oude DoD 5220.22-M-overschrijfprofiel betekende en hoe je nu een saneringsmethode kiest en controleert."
tags: ["DoD 5220.22-M", "Sanering van gegevensdragers", "NISPOM", "NIST SP 800-88", "Gegevens overschrijven", "Gegevensbeveiliging"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Een harde schijf met een symbool voor veilig wissen van gegevens"
coverCaption: ""
---

Je wisprogramma biedt een **DoD 5220.22-M**-profiel. Is dit geschikt voordat je een afgeschreven schijf vrijgeeft? Het label verwijst naar een historisch overschrijfprofiel. Kies een techniek op basis van het apparaat, de gevoeligheid van de gegevens, de bestemming en de regels voor de gegevensdrager. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) geeft het actuele kader voor de sanering van gegevensdragers.

{{< section-alias "wat-is-de-dod-522022-m-specificatie" "waarom-is-de-dod-522022-m-specificatie-belangrijk" >}}

## Wat het historische label betekende

DoD 5220.22-M was het **operationele handboek van het Amerikaanse nationale programma voor industriële veiligheid (NISPOM)**. Een oude wis- en saneringsmatrix noemde een overschrijfvolgorde voor magnetische schijven waarop die methode van toepassing was. De reeks schreef een teken, het complement daarvan en een willekeurig teken, en verifieerde daarna het resultaat. De matrix sloot deze methode uit voor dragers met als Top Secret geclassificeerde informatie. Zie [de historische NISPOM-matrix, methode d](https://allegrosupport.com/products/d522022m.pdf).

Het Amerikaanse ministerie van Defensie verwijderde de overschrijfspecificaties in 2006 uit het handboek. De huidige [NISPOM-regel, 32 CFR deel 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) regelt de bescherming van gerubriceerde informatie binnen het nationale programma voor industriële veiligheid. Volg voor gerubriceerde dragers binnen de reikwijdte van de regel de toepasselijke contracteisen en aanwijzingen van de bevoegde veiligheidsinstantie. Zie §§ 117.15(g) en 117.18 en [NIST Rev. 2, paragraaf 3.1.1, voetnoot 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "de-dod-522022-m-specificatie-toepassen" "hoe-wordt-de-dod-522022-m-specificatie-gebruikt" "voorbeelden-van-gegevenssaneringssoftware-die-voldoet-aan-dod-522022-m" >}}

## Kies een actuele methode en een hulpmiddel

- **Magnetische harde schijf (HDD).** Een goedgekeurde overschrijving van alle opslag die de gebruiker kan adresseren, past bij Clear (wissen) als het beleid dit niveau toestaat. Vereist het beleid Purge (grondig schonen), kies dan een goedgekeurde techniek die alle vereiste delen van het apparaat bestrijkt.
- **SSD, USB-stick of geheugenkaart.** Gewone overschrijfrondes bereiken geen opslaggebieden die het hostsysteem niet kan adresseren. Gebruik bij een Purge-eis een goedgekeurde techniek die het apparaat ondersteunt. Is geen goedgekeurde Purge-techniek zowel beschikbaar als verifieerbaar, gebruik dan een goedgekeurde vernietigingsmethode.
- **Bewijs uit het hulpmiddel.** Controleer het precieze model en de interface, de bestreken opslaggebieden, gemelde fouten en de gegevens die het hulpmiddel vastlegt. Een leveranciersprofiel of het aantal rondes op zichzelf toont geen naleving of effectieve sanering aan.

De [NIST-gids Rev. 2 voor sanering van gegevensdragers](/articles/nist-800-88-ways-of-sanitizing-removable-media/) legt uit hoe je kiest tussen Clear (wissen), Purge (grondig schonen) en Destroy (vernietigen). De gids behandelt ook de voorwaarden voor cryptografisch wissen en de apparaatnormen waarnaar revisie 2 verwijst.

{{< section-alias "naleving-van-de-dod-522022-m-specificatie" "conclusie" >}}

## Verifieer het resultaat voor vrijgave

Controleer of de bewerking is voltooid en of er fouten zijn gemeld. Inspecteer bij vernietiging de resten. Valideer het resultaat tegen je beleid en de betrokken gegevens. Leg apparaat, methode, techniek en hulpmiddel, uitvoerder, datum, verificatiebewijs, validatiebesluit en bestemming vast. Houd apparaten waarvan de sanering is mislukt in gecontroleerde bewaring terwijl je een andere goedgekeurde techniek kiest of de zaak escaleert. Zie [NIST Rev. 2, paragrafen 4.5–4.6 en bijlage C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Stel dat je beleid Purge vereist voordat een USB-stick de organisatie verlaat. Een succesrapport voor drie gewone schrijfrondes vanaf het hostsysteem voldoet dan niet. Heb je geen goedgekeurde Purge-techniek voor het apparaat, leg de afwijzing dan vast en vernietig het volgens een goedgekeurde methode voordat het de gecontroleerde bewaring verlaat.
