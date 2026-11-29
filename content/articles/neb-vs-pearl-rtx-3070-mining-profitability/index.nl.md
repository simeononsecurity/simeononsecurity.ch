---
title: "Rendement van NEB- en Pearl-mining op drie RTX 3070-kaarten"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Vergelijk de bijgeschreven NEB-poolbeloningen met een schatting voor Pearl op dezelfde kaarten bij $0.115/kWh. Bekijk bij welke NEB-koers je de stroomkosten terugverdient en wat Pearls FP8-voorstel betekent voor de RTX 30- en 40-serie."
genre: ["GPU-mining", "Cryptovaluta"]
tags: ["NEB tegenover Pearl", "Rendement van de RTX 3070", "Neural Engine Byte", "Pearl FP8", "Stroomkosten van GPU’s", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Dagelijkse GPU-marges voor drie RTX 3070-kaarten, met links de bijgeschreven NEB-beloningen en rechts de schatting voor Pearl."
coverCaption: ""
---

Pearl had op onze drie RTX 3070-kaarten de **hoogste geschatte dagelijkse GPU-marge**. Bij $0.115/kWh kwam de proef met Neural Engine Byte (NEB) uit op **$1.01 per dag na aftrek van de GPU-stroomkosten**, of **$1.25** als alle onbevestigde beloningen definitief zouden worden. Voor Pearl (PRL) kwamen we met dezelfde kaarten uit op een geschatte **$2.81 per dag**. NEB dekte in deze proef de stroomkosten van de kaarten zelf. Dat rechtvaardigt een nieuwe proef als Pearl-mining onrendabel wordt. De aanschafprijs van de kaarten valt buiten de marge.

## Wat drie RTX 3070-kaarten met NEB opleverden

Op **28 november 2026 om 19:38 uur (Central Time)** liep de Suprnova-proef ongeveer 22.13 uur. Alle drie de kaarten draaiden onder één worker. De account-API van Suprnova toonde **3.17454 NEB uitbetaald, 0.86145 NEB bevestigd en in afwachting van uitbetaling, en 0.51558 NEB onbevestigd**.

De `totalBalance` van 4.03599 NEB in de pool-API omvat eerdere uitbetalingen. Met de nog onbevestigde beloningen erbij was er op de poolaccount tot dan toe 4.55157 NEB verdiend. In deze bijschrijvingen zitten ook de beloningen uit twee korte testruns tijdens het instellen, direct vóór de sessie waarvan we de duur hebben gemeten. [Uitbetalingsvoorwaarden van Suprnova](https://neb.suprnova.cc/) · [Documentatie van de pool-API](https://neb.suprnova.cc/API.html)

We waardeerden de bijgeschreven beloningen op **$0.442 per NEB** op basis van de NEB/USDT-koers van SafeTrade die de pool doorgaf. We rekenden één USDT als één dollar. De koersfeed meldde een handelsvolume van ongeveer 14.049 USDT over de voorgaande 24 uur. De laatste transactie geeft een indicatie van de waarde. De haalbare verkoopprijs voor een bepaalde hoeveelheid hangt af van de biedprijzen, de spread en de handelskosten. Tijdens deze proef hebben we niets verkocht. [Koersfeed van Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Handelsmarkten voor NEB](https://hashrate.no/coins/NEB/markets)

| USD per dag, drie kaarten | NEB, bevestigd / inclusief onbevestigd | Schatting voor Pearl |
|---|---:|---:|
| **Bruto vóór kosten** | Niet gemeten | $3.67 |
| **Na aftrek van pool- en minerkosten** | $1.93 / $2.18 | $3.56 |
| **Stroomkosten van de GPU’s** | $0.93 | $0.75 |
| **Marge na aftrek van de GPU-stroomkosten** | **$1.01 / $1.25** | **$2.81** |

De cijfers zijn berekend met onafgeronde waarden. Ook met de nog onbevestigde NEB-beloningen meegerekend **lag de geschatte dagmarge voor Pearl op de drie kaarten $1.55 hoger**. De NEB-marge lag daarmee 55% onder die van Pearl. In de uitbetaalde en openstaande beloningen is de poolvergoeding van 1% van Suprnova al verrekend. Suprminer rekent 0% voor NEB. Over 7837 telemetriemetingen verbruikten de kaarten samen gemiddeld 336.9 W, ongeveer 8.09 kWh per dag. Voor elke kaart gold een vermogenslimiet van 120 W. [Poolvoorwaarden van Suprnova](https://neb.suprnova.cc/)

## Hoe we de opbrengst van Pearl op dezelfde kaarten schatten

Vlak vóór de overstap meldde de minersoftware **70.22, 70.25 en 70.23 TH/s**, bij een opgenomen vermogen van respectievelijk **89.6, 93.6 en 88.7 W**. We vermenigvuldigden het totaal van 210.70 TH/s met de later bij Hashrate.no genoteerde dagopbrengst van $0.0174 per TH/s per dag. Daarna verrekenden we de poolvergoeding van 1% van LuckyPool en de ontwikkelaarsvergoeding van 2% die SRBMiner 3.9.0 voor Pearl rekent. Tot slot trokken we de stroomkosten af. De eenheid TH/s hoort bij de berekeningen van Pearl. Een directe vergelijking tussen TH/s voor Pearl en MH/s voor NEB levert geen betekenisvolle verhouding op. [Opbrengst voor Pearl](https://hashrate.no/coins/PRL) · [Voorwaarden van LuckyPool](https://pearl.luckypool.io/) · [Vergoedingentabel van SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| De vergelijking narekenen | Berekening |
|---|---|
| **NEB omgerekend per dag** | Bijgeschreven NEB × 24 ÷ 22.13 uur × $0.442 |
| **Pearl-opbrengst na vergoedingen** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Stroomkosten per dag** | Kaartvermogen in W ÷ 1000 × 24 × $0.115 |

**De cijfers komen uit verschillende soorten gegevens.** Voor NEB rekenden we de waargenomen poolbijschrijvingen om naar één dag. Voor Pearl gebruikten we metingen van vóór de overstap en een markttarief van later. Geen van beide kolommen geeft een uitbetaling over dezelfde 24 uur, een blijvende omslag in rendement of een winstmarge op basis van metingen aan het stopcontact. Het stroomverbruik van de hostcomputer, koeling, verliezen in de voeding, hardwarekosten, uitbetalingskosten en verkoopkosten vallen buiten de marge. Ook de opbrengst uit optionele gecombineerde mining bij Pearl valt buiten de vergelijking. [Poolopties voor Pearl](https://pearl.luckypool.io/) · [Pearl-mining instellen en het rendement berekenen](/articles/pearl-prl-mining-guide-2026/)

## Wat Pearls overstap naar FP8 betekent voor de RTX 30- en 40-serie

Op 28 november **had Pearl FP8 op het testnet geactiveerd**. Bij de op 26 november samengevoegde wijziging van de consensusregels bleef de blokhoogte voor activering op het mainnet oningevuld. FP8 staat hier voor matrixbewerkingen met 8-bits zwevendekommagetallen en specifieke afrondingsregels. De regels omvatten twee rekenprofielen, H100 en B200. Dat een GPU bepaalde FP8-bewerkingen ondersteunt, volstaat op zichzelf niet om resultaten te leveren die onder een van beide profielen worden geaccepteerd. [Samengevoegde wijziging van de consensusregels van Pearl](https://github.com/pearl-research-labs/pearl/pull/528) · [Apparaatprofielen voor de verificatie](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **RTX 30-serie, inclusief onze 3070.** Ampere ondersteunt geen native FP8-bewerkingen op de Tensor Cores. Als het mainnet de samengevoegde profielen activeert en er geen bruikbare, compatibele minersoftware verschijnt, is de huidige Pearl-opbrengst een slechte voorspeller voor deze kaarten. [Compute-capabilitytabellen van NVIDIA](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **RTX 40-serie.** Ada ondersteunt native FP8-bewerkingen, met ander gedrag bij het optellen van tussenresultaten. Een afzonderlijk, nog openstaand voorstel beschrijft een Ada-profiel dat is getest met een RTX 4070 Ti SUPER. Aan de consensusverificatie en het bewijssysteem moest nog worden gewerkt. Op 28 november stond het voorstel nog open. We hebben geen kaart uit de RTX 40-serie getest. [Voorstel voor Ada-apparaten en testresultaten](https://github.com/pearl-research-labs/pips/pull/16)

## Is NEB na Pearl de volgende rendabele munt?

De **4.94 NEB per dag** uit de proef omvat alle poolbijschrijvingen, inclusief de nog onbevestigde beloningen. Bij die opbrengst **waren de GPU-stroomkosten rond $0.19/NEB gedekt**. Om de Pearl-marge van $2.81 te evenaren, was ongeveer **$0.76/NEB** nodig bij een gelijkblijvende opbrengst in munten, gelijke vergoedingen, gelijke stroomkosten en hetzelfde Pearl-tarief. Met uitsluitend bevestigde beloningen komen deze koersen uit op ongeveer $0.21 en $0.85. Deel voor je eigen mininginstallatie de dagelijkse stroomkosten door het aantal verdiende munten per dag om de koers te berekenen waarbij je de stroomkosten terugverdient.

**Nieuwe miners zouden om dezelfde beloningen concurreren.** Als voormalige Pearl-miners overstappen op NEB en je na de aanpassing van de moeilijkheidsgraad nog maar half zoveel munten bijgeschreven krijgt, levert $0.442/NEB op deze drie kaarten ongeveer $1.09 aan inkomsten op en blijft **$0.16 per dag** over na aftrek van de stroomkosten van de kaarten zelf. Hierbij tellen de nog onbevestigde beloningen mee. Een extra 60 W aan het stopcontact zou ongeveer $0.17 per dag kosten. Bij zo’n kleine marge is uitschakelen een reëel alternatief. In dit scenario blijven de koers en het opgenomen vermogen van je kaarten gelijk.

**De mogelijke praktische waarde is een aparte reden om te testen.** De software van Pearl combineert matrixvermenigvuldiging met minersoftware die AI-modellen beschikbaar stelt voor inferentie. Een gewone pooluitbetaling op zichzelf zegt niets over de vraag naar inferentie. NEB levert exporteerbare astronomische classificatiemodellen op. Het eigen experiment met lichtzwakke sterren liet zien dat die modellen buiten de verdeling van de trainingsgegevens beperkt bruikbaar zijn. De technische resultaten van beide projecten tonen niet aan dat er een koper is voor wat ze opleveren. [Miningarchitectuur van Pearl](https://github.com/pearl-research-labs/pearl) · [Wetenschappelijke resultaten en levensvatbaarheid van NEB op lange termijn](/articles/neb-blockchain-proof-of-training/)

**Heb je al een RTX 3070, dan is NEB een uitwijkoptie.** Controleer vóór je overstapt opnieuw de status van de activering op het Pearl-mainnet, de ondersteunde versies van de minersoftware, de moeilijkheidsgraad van NEB en een biedprijs waartegen je daadwerkelijk kunt verkopen. Registreer over meerdere dagen de definitief verwerkte beloningen en meet het energieverbruik aan het stopcontact. Neem ook het stroomverbruik in rust en de resultaten voor concurrerende munten mee. Deze proef vergelijkt twee munten op één GPU-model. Volg de [handleiding voor NEB-mining via Suprnova](/articles/how-to-mine-neb/) om het NEB-deel van de proef te herhalen.
