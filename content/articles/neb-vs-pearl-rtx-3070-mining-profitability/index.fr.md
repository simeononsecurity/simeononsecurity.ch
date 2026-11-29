---
title: "Rentabilité du minage de NEB et de Pearl sur trois RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Comparez les crédits NEB du pool à une estimation des revenus de Pearl sur les mêmes cartes, à 0,115 $/kWh. Voyez à quel cours le NEB atteint le seuil de rentabilité et ce que la proposition FP8 de Pearl implique pour les RTX 30 et 40."
genre: ["Minage sur GPU", "Cryptomonnaie"]
tags: ["NEB face à Pearl", "Rentabilité des RTX 3070", "Neural Engine Byte", "Pearl FP8", "Coût de l’électricité des GPU", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Marges quotidiennes de trois RTX 3070 après déduction de l’électricité consommée par les cartes, avec les crédits NEB à gauche et l’estimation pour Pearl à droite."
coverCaption: ""
---

Pearl affichait la **marge quotidienne estimée la plus élevée après déduction de l’électricité consommée par nos trois RTX 3070**. À 0,115 $/kWh, l’essai de Neural Engine Byte (NEB) donnait **1,01 $ par jour après déduction de l’électricité consommée par les cartes**, ou **1,25 $** si toutes les récompenses non confirmées devenaient payables. Sur les mêmes cartes, l’estimation pour Pearl (PRL) atteignait **2,81 $ par jour**. Lors de cet essai, le NEB a couvert le coût de l’électricité consommée par les cartes, ce qui justifie de l’examiner de nouveau si le minage de Pearl cesse d’être rentable. La marge exclut le prix d’achat des cartes.

## Ce que trois RTX 3070 ont rapporté en minant du NEB

Le **28 novembre 2026 à 19 h 38, heure du Centre**, l’essai sur Suprnova durait depuis environ 22,13 heures. Un seul worker regroupait les trois cartes. L’API de Suprnova indiquait pour le compte **3,17454 NEB déjà versés, 0,86145 NEB confirmés en attente de versement et 0,51558 NEB non confirmés**.

Le champ `totalBalance` de l’API du pool affiche 4,03599 NEB, versements antérieurs compris. En ajoutant les crédits non confirmés, le total gagné à ce jour sur le compte du pool atteint 4,55157 NEB. Ces crédits couvrent aussi deux brefs essais de configuration effectués juste avant la session chronométrée. [Conditions de versement de Suprnova](https://neb.suprnova.cc/) · [Documentation de l’API du pool](https://neb.suprnova.cc/API.html)

Nous avons valorisé les crédits à **0,442 $ par NEB**, d’après le cours de la paire NEB/USDT sur SafeTrade fourni par le pool, en supposant la parité entre l’USDT et le dollar. Le flux affichait un volume d’environ 14 049 USDT sur les 24 dernières heures. Le cours de la dernière transaction donne une estimation de la valeur. Le prix de vente accessible pour une quantité donnée dépend des offres d’achat, de l’écart entre les cours acheteur et vendeur et des frais. L’essai ne comprend aucune vente. [Flux de cours de Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Marchés où le NEB est coté](https://hashrate.no/coins/NEB/markets)

| USD par jour, trois cartes | NEB, confirmés / non confirmés inclus | Estimation pour Pearl |
|---|---:|---:|
| **Revenu brut avant frais** | Non mesuré | 3,67 $ |
| **Après frais du pool et du logiciel de minage** | 1,93 $ / 2,18 $ | 3,56 $ |
| **Électricité consommée par les cartes** | 0,93 $ | 0,75 $ |
| **Marge après déduction de l’électricité consommée par les cartes** | **1,01 $ / 1,25 $** | **2,81 $** |

Les calculs reposent sur les valeurs non arrondies. Même en comptant les crédits NEB non confirmés, **Pearl devançait le NEB de 1,55 $ par jour pour l’ensemble de la machine de minage**, soit une marge inférieure de 55 % pour le NEB par rapport à Pearl. Les crédits déjà versés et ceux en attente tiennent déjà compte des frais de 1 % du pool Suprnova. Suprminer prélève 0 % sur le NEB. Sur 7 837 relevés de télémétrie, les cartes ont consommé en moyenne 336,9 W au total, soit environ 8,09 kWh par jour. La limite de puissance de chaque carte était fixée à 120 W. [Conditions du pool Suprnova](https://neb.suprnova.cc/)

## Comment nous avons estimé les revenus de Pearl sur les mêmes cartes

Juste avant le basculement, le logiciel de minage indiquait **70,22, 70,25 et 70,23 TH/s**, pour des puissances respectives de **89,6, 93,6 et 88,7 W**. Nous avons multiplié le total de 210,70 TH/s par le revenu journalier par TH/s estimé à cet instant par Hashrate.no, soit 0,0174 $ par TH/s par jour. Nous avons ensuite appliqué les frais de 1 % de LuckyPool et les frais de développement de 2 % prélevés par SRBMiner 3.9.0 sur Pearl, puis soustrait le coût de l’électricité. L’unité TH/s correspond à la charge de calcul de Pearl. Comparer directement les TH/s de Pearl aux MH/s du NEB donnerait un rapport dépourvu de sens. [Revenu par TH/s pour Pearl](https://hashrate.no/coins/PRL) · [Conditions de LuckyPool](https://pearl.luckypool.io/) · [Tableau des frais de SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Reproduire la comparaison | Calcul |
|---|---|
| **Valeur quotidienne des crédits NEB en dollars** | NEB crédités × 24 ÷ 22,13 heures × 0,442 $ |
| **Revenu de Pearl après frais** | 210,70 × 0,0174 $ × 0,99 × 0,98 |
| **Coût quotidien de l’électricité** | Puissance des cartes en watts ÷ 1 000 × 24 × 0,115 $ |

**Ces chiffres reposent sur des données de nature différente.** Pour le NEB, les crédits observés sur le pool sont ramenés à une journée. Pour Pearl, l’estimation combine les relevés d’avant le basculement et une estimation du revenu par TH/s relevée plus tard. Aucune des deux colonnes ne rend compte de versements sur une même période de 24 heures, d’une inversion durable de l’écart de rentabilité ou d’un bénéfice calculé à partir d’une mesure à la prise. La marge exclut la consommation du système hôte et du refroidissement, les pertes du bloc d’alimentation, le coût du matériel, les frais de versement et les frais de vente. La comparaison exclut aussi les revenus tirés de l’option de minage fusionné de Pearl. [Pools de minage de Pearl](https://pearl.luckypool.io/) · [Configuration et rentabilité du minage de Pearl](/articles/pearl-prl-mining-guide-2026/)

## Ce que le passage de Pearl au FP8 implique pour les RTX 30 et 40

Au 28 novembre, **Pearl avait activé le FP8 sur le réseau de test**. La modification du consensus intégrée le 26 novembre ne fixait aucune hauteur d’activation sur le réseau principal. Le FP8 désigne ici des opérations matricielles en virgule flottante sur huit bits, avec des règles d’arrondi précises. Les règles intégraient deux profils arithmétiques, H100 et B200. La capacité d’un GPU à effectuer certains calculs en FP8 ne suffit pas à produire des résultats acceptés selon l’un ou l’autre de ces profils. [Modification intégrée au consensus de Pearl](https://github.com/pearl-research-labs/pearl/pull/528) · [Profils matériels du vérificateur](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **RTX série 30, dont notre 3070.** Les Tensor Cores d’Ampere ne prennent pas en charge les opérations FP8 en mode natif. Si le réseau principal active les profils intégrés et qu’aucun logiciel de minage compatible et utilisable en pratique ne voit le jour, les revenus actuels de Pearl donneront une mauvaise indication des revenus futurs de ces cartes. [Tableaux des capacités de calcul NVIDIA](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **RTX série 40.** Ada prend en charge le FP8 en mode natif, avec un comportement différent lors de l’accumulation. Une proposition distincte, encore ouverte, décrit un profil Ada testé sur une RTX 4070 Ti SUPER. Des travaux restaient à mener sur le vérificateur du consensus et le système de preuve. La proposition était toujours ouverte au 28 novembre. Nous n’avons testé aucune carte RTX 40. [Proposition de profil matériel Ada et résultats des tests](https://github.com/pearl-research-labs/pips/pull/16)

## Le NEB sera-t-il la prochaine cryptomonnaie rentable à miner après Pearl ?

Le rendement de **4,94 NEB/jour** pendant l’essai correspond aux crédits du pool, récompenses non confirmées comprises. À ce rendement, **le coût de l’électricité consommée par les cartes était couvert à partir d’environ 0,19 $/NEB**. Égaler la marge de Pearl de 2,81 $ exigeait un cours d’environ **0,76 $/NEB**, à rendement, frais, coût de l’électricité et taux de revenu de Pearl constants. En comptant uniquement les crédits confirmés, ces seuils passent à environ 0,21 $ et 0,85 $. Pour calculer le cours qui couvre l’électricité de votre machine de minage, divisez le coût quotidien de l’électricité par le nombre d’unités gagnées par jour.

**Les nouveaux mineurs concurrenceraient les mineurs en place pour les mêmes récompenses.** Si d’anciens mineurs de Pearl rejoignent le réseau NEB et que le nombre de NEB crédités est divisé par deux après l’ajustement de la difficulté, un cours de 0,442 $/NEB donne environ 1,09 $ de revenu et une marge de **0,16 $/jour** après déduction de l’électricité consommée par ces trois cartes, crédits non confirmés compris. Une puissance supplémentaire de 60 W mesurée à la prise coûterait environ 0,17 $/jour. Avec une marge aussi faible, arrêter la machine est une option crédible. Ce scénario suppose que le cours et la puissance consommée par les cartes restent constants.

**L’utilité des calculs constitue une autre raison de faire un essai.** Le logiciel de Pearl associe la multiplication matricielle à un logiciel de minage qui met des modèles à disposition pour l’inférence. Un versement classique du pool ne fournit à lui seul aucune indication sur la demande en inférence. Le NEB produit des classificateurs astronomiques exportables. L’expérience menée par le projet sur les étoiles peu lumineuses a révélé une limite de leur utilité lorsque les données s’écartent de la distribution d’entraînement. Les résultats techniques des deux projets ne prouvent pas qu’un acheteur existe pour les résultats produits. [Architecture de minage de Pearl](https://github.com/pearl-research-labs/pearl) · [Résultats scientifiques et viabilité à long terme du NEB](/articles/neb-blockchain-proof-of-training/)

**Si vous possédez déjà une RTX 3070, gardez le NEB parmi vos options de repli.** Avant de basculer, vérifiez de nouveau l’état de l’activation sur le réseau principal de Pearl, les versions de logiciels de minage prises en charge, la difficulté du NEB et le prix auquel une offre d’achat permet de vendre. Sur plusieurs jours, relevez les récompenses effectivement versées et la consommation d’électricité à la prise, ainsi que la puissance au repos et les résultats obtenus avec les cryptomonnaies concurrentes. Cet essai compare deux cryptomonnaies sur un seul modèle de GPU. Pour reproduire la partie de l’essai consacrée au NEB, suivez le [guide de minage sur Suprnova](/articles/how-to-mine-neb/).
