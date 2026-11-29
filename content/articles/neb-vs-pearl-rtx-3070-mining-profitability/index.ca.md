---
title: "Rendibilitat de la mineria de NEB i Pearl amb tres RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Compara els crèdits del pool de NEB amb una estimació de Pearl per a les mateixes targetes a $0.115/kWh. Consulta el preu de NEB al llindar de rendibilitat i què implica la proposta FP8 de Pearl per a les RTX 30 i 40."
genre: ["Mineria amb GPU", "Criptomoneda"]
tags: ["NEB contra Pearl", "Rendibilitat de la RTX 3070", "Neural Engine Byte", "Pearl FP8", "Cost elèctric de les GPU", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Marges diaris de tres GPU RTX 3070, amb els crèdits de NEB a l'esquerra i l'estimació de Pearl a la dreta."
coverCaption: ""
---

Pearl va obtenir el **marge diari estimat més alt** amb les nostres tres RTX 3070. A $0.115/kWh, la prova amb Neural Engine Byte (NEB) va donar **$1.01 al dia un cop descomptat el cost elèctric de les GPU**, o **$1.25** si totes les recompenses pendents de confirmació es consolidaven. Amb les mateixes targetes, el model estimava **$2.81 al dia** per a Pearl (PRL). En aquesta prova, NEB va cobrir el cost elèctric de les targetes, un resultat que justifica tornar-lo a considerar si minar Pearl deixa de ser rendible. El marge exclou el preu de compra de les targetes.

## Què van guanyar tres RTX 3070 minant NEB

A les **7:38 del vespre del 28 de novembre de 2026, hora central dels Estats Units**, la prova a Suprnova feia unes 22.13 hores que havia començat. Al pool, les tres targetes figuraven sota un sol treballador. L'API de comptes de Suprnova mostrava **3.17454 NEB pagats, 0.86145 NEB confirmats i pendents de pagament, i 0.51558 NEB pendents de confirmació**.

El valor de `totalBalance` a l'API del pool, de 4.03599 NEB, inclou els pagaments anteriors. Si hi afegim els crèdits pendents de confirmació, el total guanyat fins aleshores al compte del pool puja a 4.55157 NEB. Els crèdits també inclouen dues proves breus de configuració fetes just abans de la sessió cronometrada. [Condicions de pagament de Suprnova](https://neb.suprnova.cc/) · [Documentació de l'API del pool](https://neb.suprnova.cc/API.html)

Vam valorar els crèdits a **$0.442 per NEB**, segons la cotització del parell NEB/USDT a SafeTrade que mostrava el pool, i vam considerar l'USDT a la par amb el dòlar. La font de cotitzacions indicava un volum d'uns 14 049 USDT en les últimes 24 hores. L'última operació serveix de referència per a la valoració. El preu al qual es pot vendre una quantitat concreta depèn de les ordres de compra, del diferencial entre compra i venda i de les comissions. Durant la prova no es va fer cap venda. [Cotitzacions de Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Mercats on cotitza NEB](https://hashrate.no/coins/NEB/markets)

| USD al dia, tres targetes | NEB, confirmats / incloent-hi els pendents de confirmació | Estimació de Pearl |
|---|---:|---:|
| **Ingressos bruts abans de comissions** | Sense mesurar | $3.67 |
| **Després de les comissions del pool i del programa de mineria** | $1.93 / $2.18 | $3.56 |
| **Cost elèctric de les GPU** | $0.93 | $0.75 |
| **Marge després del cost elèctric de les GPU** | **$1.01 / $1.25** | **$2.81** |

Les xifres parteixen de valors sense arrodonir. **Pearl va superar NEB en $1.55 al dia per al conjunt de l'equip de mineria**, fins i tot comptant els NEB pendents de confirmació. El marge de NEB va quedar un 55% per sota del de Pearl. Els crèdits pagats i els pendents ja incorporen la comissió del pool de Suprnova, de l'1%. Suprminer cobra un 0% per minar NEB. En 7837 lectures de telemetria, les targetes van registrar una potència mitjana conjunta de 336.9 W, equivalent a uns 8.09 kWh al dia. Cada targeta funcionava amb un límit de potència de 120 W. [Condicions del pool de Suprnova](https://neb.suprnova.cc/)

## Com vam estimar els ingressos de Pearl amb les mateixes targetes

Just abans del canvi, el programa de mineria indicava **70.22, 70.25 i 70.23 TH/s**, amb potències de **89.6, 93.6 i 88.7 W**, respectivament. Vam multiplicar els 210.70 TH/s totals pels ingressos de $0.0174 per TH/s i dia que indicava Hashrate.no en aquell moment, vam aplicar la comissió de l'1% de LuckyPool i la comissió del 2% per al desenvolupador de SRBMiner 3.9.0 en minar Pearl, i vam restar el cost elèctric. Els TH/s són la unitat de la càrrega de treball de Pearl. Comparar directament els TH/s de Pearl amb els MH/s de NEB donaria una proporció sense sentit. [Ingressos per unitat de potència de càlcul a Pearl](https://hashrate.no/coins/PRL) · [Condicions de LuckyPool](https://pearl.luckypool.io/) · [Taula de comissions de SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Com reproduir la comparació | Càlcul |
|---|---|
| **Equivalent diari en NEB** | NEB abonats al compte × 24 ÷ 22.13 hores × $0.442 |
| **Ingressos de Pearl després de comissions** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Cost elèctric diari** | Potència de les targetes en watts ÷ 1000 × 24 × $0.115 |

**Les xifres provenen de dades de naturalesa diferent.** Per a NEB, vam extrapolar a un dia els crèdits observats al pool. Per a Pearl, vam fer servir lectures anteriors al canvi i una taxa d'ingressos de mercat posterior. Cap columna mostra un pagament corresponent a les mateixes 24 hores, un canvi sostingut en l'ordre de rendibilitat ni un benefici calculat a partir del consum mesurat a l'endoll. El marge exclou el consum de l'ordinador amfitrió, la refrigeració, les pèrdues de la font d'alimentació, el cost del maquinari, els càrrecs de pagament i les despeses de venda. La comparació també exclou els ingressos opcionals de Pearl per mineria combinada. [Opcions de pools de Pearl](https://pearl.luckypool.io/) · [Configuració i rendibilitat de la mineria de Pearl](/articles/pearl-prl-mining-guide-2026/)

## Què implica la migració de Pearl a FP8 per a les RTX 30 i 40

El 28 de novembre, **Pearl ja havia activat FP8 a la xarxa de proves**. El canvi de consens incorporat el 26 de novembre deixava sense fixar l'altura de bloc d'activació a la xarxa principal. En aquest context, FP8 fa referència a operacions matricials en coma flotant de vuit bits amb un comportament d'arrodoniment específic. Les regles incorporaven dos perfils aritmètics, H100 i B200. Que una GPU pugui fer alguns càlculs en FP8 no implica, per si sol, que produeixi resultats acceptats per cap dels dos perfils. [Canvi de consens incorporat a Pearl](https://github.com/pearl-research-labs/pearl/pull/528) · [Perfils de dispositiu del verificador](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **Sèrie RTX 30, inclosa la nostra 3070.** Ampere no disposa d'operacions FP8 natives als Tensor Cores. Si la xarxa principal activa els perfils incorporats i no arriba a aparèixer cap programa de mineria compatible que sigui viable en la pràctica, els ingressos actuals de Pearl serviran poc per preveure els d'aquestes targetes. [Taules de capacitat de càlcul de NVIDIA](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **Sèrie RTX 40.** Ada admet FP8 de manera nativa, amb un comportament d'acumulació diferent. Una altra proposta oberta descriu un perfil per a Ada que es va provar amb una RTX 4070 Ti SUPER. Encara quedava feina pendent al verificador de consens i al sistema de proves. La proposta continuava oberta el 28 de novembre. No vam provar cap targeta RTX 40. [Proposta de perfil per a dispositius Ada i resultats de les proves](https://github.com/pearl-research-labs/pips/pull/16)

## És NEB la següent moneda rendible després de Pearl?

Els **4.94 NEB/dia** de la prova inclouen els crèdits del pool pendents de confirmació. Amb aquest rendiment, **el cost elèctric de les GPU es cobria a prop de $0.19/NEB**. Igualar el marge de $2.81 de Pearl exigia un preu d'aproximadament **$0.76/NEB**, mantenint constants el rendiment, les comissions, el cost elèctric i la taxa d'ingressos de Pearl. Si només comptes els crèdits confirmats, aquests preus pugen a uns $0.21 i $0.85. Per calcular a quin preu cobreixes el cost elèctric del teu equip de mineria, divideix el cost elèctric diari per les monedes que guanyes al dia.

**Els nous miners competirien per les mateixes recompenses.** Si els miners que deixen Pearl passen a NEB i la quantitat de monedes que el pool t'abona es redueix a la meitat després de l'ajust de dificultat, a $0.442/NEB aquestes tres targetes generarien uns $1.09 d'ingressos i deixarien **$0.16/dia** un cop descomptat el cost elèctric de les targetes, comptant els crèdits pendents de confirmació. Un consum addicional de 60 W mesurat a l'endoll costaria uns $0.17/dia. Amb un marge tan ajustat, apagar l'equip és una alternativa viable. Aquest escenari manté constants la cotització i la potència de les targetes.

**La utilitat dels resultats és un motiu addicional per fer una prova.** El programari de Pearl combina la multiplicació de matrius amb un programa de mineria que serveix models. Un pagament convencional d'un pool, per si sol, no aporta informació sobre la demanda d'inferència. NEB produeix classificadors astronòmics exportables. El seu propi experiment amb estrelles de baixa brillantor va posar de manifest una limitació de la seva utilitat amb dades de fora de la distribució d'entrenament. Els resultats tècnics de cap dels dos projectes no acrediten que hi hagi compradors per al que produeixen. [Arquitectura de mineria de Pearl](https://github.com/pearl-research-labs/pearl) · [Resultats científics i viabilitat a llarg termini de NEB](/articles/neb-blockchain-proof-of-training/)

**Si ja tens una RTX 3070, NEB mereix un lloc entre les opcions de reserva.** Abans de canviar, torna a comprovar l'activació a la xarxa principal de Pearl, les versions compatibles del programari de mineria, la dificultat de NEB i si hi ha una ordre de compra a la qual puguis vendre. Durant uns quants dies, mesura les recompenses liquidades i l'energia consumida a l'endoll, i compara els resultats amb el consum en repòs i amb els d'altres monedes. Aquesta prova compara dues monedes en un sol model de GPU. Per reproduir la part de NEB, segueix la [guia de mineria amb Suprnova](/articles/how-to-mine-neb/).
