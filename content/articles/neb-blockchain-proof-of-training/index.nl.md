---
title: "Levert het trainingsbewijs van NEB bruikbare wetenschap op?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Beoordeel de blockchain van NEB aan de hand van de Kepler- en TESS-modellen, een mislukte controletest met lichtzwakke sterren en het bewijs dat nodig is voor blijvend wetenschappelijk gebruik."
genre: ["Blockchain", "Machinaal leren", "Astronomie"]
tags: ["Neural Engine Byte", "trainingsbewijs van NEB", "Kepler", "TESS", "astronomische classificatiemodellen", "bewijs van nuttig werk"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Vergelijking van 56 als eclips gemarkeerde signalen in echte lichtkrommen met 319 markeringen in de controle met omgekeerd teken."
coverCaption: ""
---

Neural Engine Byte (NEB) levert **modellen die onafhankelijk kunnen worden onderzocht**. De sterkste gepubliceerde test laat ook zien waar het model tekortschiet. Op telescoopsignalen die buiten de training waren gehouden, vond het model van NEB voor de Transiting Exoplanet Survey Satellite (TESS) 223 van de 250 eclipsen. In een steekproef van lichtzwakkere sterren markeerde hetzelfde model meer eclipsen in een ruiscontrole dan in de echte waarnemingen. Voor een astronoom rechtvaardigen die resultaten een test met een gratis model. Voor een miner die de stroomkosten over meerdere jaren afweegt, blijft de vraag naar de resultaten onbewezen. [TESS-experiment en controletest van het project](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Wat levert het trainingsbewijs van NEB op na een blok?

Bij **trainingsbewijs** bepaalt een berekening op trainingsgegevens of een miner in aanmerking komt voor een miningbeloning. NEB rekent met gehele getallen, zodat andere nodes het resultaat exact kunnen reproduceren. De hashfunctie BLAKE3 zet het resultaat en de sleutel van de poging om in een numeriek lot. Voldoet het lot aan de soepelere netwerkdrempel, dan levert de poging een geldige share op. Voldoet het aan de strengere blokdrempel, dan mag de miner een blok voorstellen. [Regels voor NEB-shares](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

Het mainnet van NEB ging op 18 november 2026 van start met twee **classificatiemodellen**, kleine neurale netwerken die zijn getraind om signalen van een label te voorzien. Het Kepler-model onderscheidt mogelijke planeetovergangen van foutpositieven. Een transit is een dip in de helderheid van een ster wanneer een object voor de ster langs beweegt. Het TESS-model onderscheidt signalen die op eclipsen lijken van onbruikbare signalen. Elk model heeft eigen gewichten, de getallen die het tijdens de training leert. Opeenvolgende blokken wisselen af tussen de twee datasets. [Mainnetspecificatie](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Modelarchitectuur](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| Van GPU naar herbruikbaar model | Wat het protocol vastlegt |
|---|---|
| **Poging** | Een kandidaat-blokheader selecteert 16 voorbeelden. De trainingsgradiënt voor die voorbeelden, een voorgestelde aanpassing van de gewichten, helpt het lot te bepalen. |
| **Share voor de blockchain** | Een lot dat aan de sharedrempel van het netwerk voldoet, komt in aanmerking voor opname. Shares die aan de soepelere drempel van een pool voldoen, dienen voor de eigen administratie van die pool. |
| **Modelupdate** | Een blok vermeldt de shares uit de vorige ronde die aan de voorwaarden voldoen. Nodes berekenen hun bijdrage opnieuw en werken de bijbehorende gewichten bij. Bij een lege lijst blijven de gewichten gelijk. |
| **Export** | Een node stelt modelgegevens beschikbaar via de aanroep `getmodel`. Onderzoekers gebruiken momentopnamen om afzonderlijke waarnemingen te beoordelen en methoden te vergelijken. |

Dit onderscheid telt mee bij het beoordelen van de stroomkosten. Zolang het model in dezelfde toestand blijft, slaan miners de exacte berekeningen voor afzonderlijke voorbeelden op en gebruiken ze die opnieuw bij latere pogingen. Meer pogingen geven meer kans om te winnen. Daaruit volgt geen evenredige toename van wat het model leert. Het consensusmechanisme verifieert de berekening. **Onafhankelijke validatie** meet de wetenschappelijke waarde. [Regels voor shares en updates](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Whitepaper over hergebruik en aannames](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Node-interface](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## Waar het astronomische resultaat standhoudt

Het project evalueerde de TESS-momentopname bij **blok 11.457** op 1860 signalen die buiten de training waren gehouden. Een regel die elk signaal als onbruikbaar aanmerkt, classificeert 86.6% correct, omdat onbruikbare signalen de steekproef domineren. NEB kwam op 95.0%. De aantallen fouten geven de lezer meer inzicht dan het totaalpercentage. [TESS-evaluatie en voorbereiding van de gegevens](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| Op de signalen buiten de training | Resultaat |
|---|---:|
| **Bekende eclipsen herkend** | 223 van de 250 |
| **Bekende eclipsen gemist** | 27 van de 250 |
| **Onbruikbare signalen gemarkeerd voor beoordeling** | 66 van de 1610 |
| **Aandeel markeringen dat overeenkomt met een bekende eclips** | 223 van de 289, ongeveer 77% |

Bij **1977 lichtzwakkere sterren** die via een andere verwerkingsketen waren geanalyseerd, bracht een controletest een zwak punt aan het licht. Het team keerde het teken van elke lichtkromme om. Een echte dip wordt zo een piek. Op de omgekeerde krommen classificeerde het model 319 signalen als eclipsen, tegenover slechts 56 op de echte krommen. In deze steekproef zou het doorsturen van elk gemarkeerd signaal naar een astronoom schaarse beoordelingstijd verspillen. [Controletest met lichtzwakke sterren](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

Het project onderzocht vervolgens de onderliggende beeldpixels om vast te stellen waar een dip vandaan kwam. Over twee zoekrondes rapporteerde het team **zes eclipserende dubbelsterren**, paren van sterren die voor elkaar langs bewegen. Vijf stonden al in een catalogus. De pixelcontroles leverden het doorslaggevende bewijs. Het afzonderlijke programma `neb-sky` doorzoekt meer lichtkrommen met CPU-threads. De miningsoftware van het project biedt deze zoekfunctie ook aan als optie die gebruikers zelf inschakelen. Wie een blok minet, toont daarmee op zichzelf geen deelname aan deze zoektocht aan. [Projectresultaten](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Release van de software voor het doorzoeken van de hemel](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## Wat zou NEB op lange termijn levensvatbaar maken?

- **Wetenschappelijk gebruik.** Geef een onafhankelijk team een vastgezet model, sterren die het model nog niet heeft gezien en een vast beoordelingsbudget. Vergelijk het aantal teruggevonden kandidaten per uur met dat van een conventioneel classificatiemodel of een zoekmethode die begint bij de beeldpixels. Publiceer gemiste signalen en valse alarmen naast de successen. Een eerdere Kepler-test illustreert het risico. In een blinde test met het oudere testnetmodel bij blok 1428 vond de zoekmethode 17 bekende planeetsignalen terug en classificeerde het model er negen als planeetsignalen. [Blinde test op het terugvinden van Kepler-signalen](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Meerwaarde van de blockchain.** Vergelijk NEB met een conventionele trainingsronde op dezelfde openbare gegevens, met dezelfde scoremaat op apart gehouden testgegevens en met meting van het energieverbruik aan het stopcontact. Een reproduceerbare geschiedenis van de gewichten helpt een buitenstaander een resultaat te controleren. Als een goedkopere trainingsronde even goed of beter presteert bij de selectie van signalen, verzwakt dat de economische onderbouwing voor mining als financieringsmechanisme. [NEB-whitepaper](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Duurzame beveiliging en financiering.** NEB mikt op één blok per minuut, begon met 20 NEB per blok, wijst 5% van de bloksubsidie toe aan het project en halveert de subsidie om de 450.000 blokken. Volg de onafhankelijke miners, de inkomsten uit transactiekosten en het voortgezette gebruik van de modellen terwijl de subsidie daalt. Een verhandeld token en werkende miningsoftware tonen noch aan dat er terugkerende klanten zijn, noch dat het netwerk bestand is tegen concentratie van mining. [Consensusparameters](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Beveiligingsaannames van het project](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

NEB verdient **een proef in de onderzoekspraktijk**. Een investering in mining voor de lange termijn vraagt om sterker bewijs. Het resultaat om op te letten is of een externe groep met een gepubliceerde momentopname binnen een vast budget meer echte signalen terugvindt. Wil je het netwerk zelf testen, gebruik dan de [gids voor NEB-mining via een pool](/articles/how-to-mine-neb/). Wil je de kosten van het experiment inschatten, bekijk dan de [vergelijking met Pearl op de RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
