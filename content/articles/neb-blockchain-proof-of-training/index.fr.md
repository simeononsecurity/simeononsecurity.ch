---
title: "La preuve d’entraînement de NEB produit-elle des résultats utiles à la recherche ?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Évaluez la blockchain de NEB à partir de ses modèles Kepler et TESS, d’un test témoin révélant une défaillance du modèle sur des étoiles peu lumineuses et des éléments nécessaires à un usage scientifique durable."
genre: ["Blockchain", "Apprentissage automatique", "Astronomie"]
tags: ["Neural Engine Byte", "preuve d’entraînement de NEB", "Kepler", "TESS", "classificateurs pour l’astronomie", "preuve de travail utile"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Comparaison entre 56 signalements d’éclipses dans les courbes de lumière réelles et 319 signalements dans le test témoin à courbes inversées."
coverCaption: ""
---

Neural Engine Byte (NEB) produit des **modèles accessibles à des fins d’examen indépendant**. Le test publié le plus probant met aussi en évidence les limites du modèle évalué. Sur des signaux télescopiques exclus de l’entraînement, le modèle de NEB pour le Transiting Exoplanet Survey Satellite (TESS) a repéré 223 éclipses sur 250. Sur un échantillon d’étoiles moins lumineuses, le même modèle a signalé davantage d’éclipses dans un test témoin simulant du bruit que dans les observations réelles. Pour un astronome, ces résultats justifient de tester un modèle gratuit. Pour un mineur qui envisage des années de consommation électrique, la demande pour les modèles produits reste à démontrer. [Expérience TESS du projet et test témoin](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Ce que laisse la preuve d’entraînement de NEB après un bloc

La **preuve d’entraînement** lie l’admissibilité à une récompense de minage à un calcul sur les données d’entraînement. NEB utilise l’arithmétique entière pour que les autres nœuds reproduisent exactement le résultat. Une fonction de hachage appelée BLAKE3 transforme le résultat et la clé de tentative en un ticket numérique. Satisfaire au seuil le moins exigeant du réseau donne droit à une part admissible. Satisfaire au seuil plus strict du bloc autorise le mineur à proposer un bloc. [Règles de NEB relatives aux parts](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

Le réseau principal de NEB a été lancé le 18 novembre 2026 avec deux **classificateurs**, de petits réseaux neuronaux entraînés à attribuer des étiquettes aux signaux. Le modèle Kepler distingue les transits planétaires possibles des faux positifs. Un transit correspond à une baisse de luminosité d’une étoile lorsqu’un objet passe devant elle. Le modèle TESS distingue les signaux qui ressemblent à des éclipses des signaux parasites. Chaque modèle a ses propres poids, les valeurs apprises pendant l’entraînement. Les blocs alternent entre les deux jeux de données. [Spécification du réseau principal](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Architecture des modèles](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| Du GPU au modèle réutilisable | Ce que le protocole établit |
|---|---|
| **Tentative** | Un en-tête candidat sélectionne 16 échantillons. Le gradient d’entraînement associé à ces échantillons, qui indique un ajustement proposé des poids, contribue à déterminer un ticket de loterie. |
| **Part admissible sur la chaîne** | Un ticket qui satisfait à la cible fixée par le réseau pour les parts est admissible à l’inclusion dans la chaîne. Les parts comptabilisées par un pool, soumises à un seuil moins exigeant, servent à un autre usage. |
| **Mise à jour du modèle** | Un bloc répertorie les parts admissibles du tour précédent. Les nœuds reproduisent leur contribution et mettent à jour les poids associés. Une liste vide laisse les poids inchangés. |
| **Exportation** | Un nœud donne accès aux données du modèle via son appel `getmodel`. Les chercheurs utilisent des instantanés du modèle pour attribuer des scores à d’autres observations et comparer les méthodes. |

Cette distinction compte dans l’évaluation de la facture d’électricité. Pour un état donné du modèle, les mineurs mettent en cache les résultats exacts des calculs effectués sur chaque échantillon et les réutilisent lors de tentatives ultérieures. Multiplier les tentatives augmente les chances de gagner, sans pour autant garantir une progression proportionnelle de l’apprentissage. Le consensus vérifie le calcul. La **validation indépendante** mesure la valeur scientifique. [Règles relatives aux parts et aux mises à jour](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Réutilisation des calculs et hypothèses dans le livre blanc](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Interface du nœud](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## Dans quelles conditions le résultat astronomique tient-il ?

Le projet a évalué l’instantané de son modèle TESS au **bloc 11 457** sur 1 860 signaux exclus de l’entraînement. Une règle qui classe tous les signaux comme parasites donne 86,6 % de réponses correctes, car ces signaux dominent l’échantillon. NEB a atteint 95,0 %. Le décompte des erreurs renseigne davantage que le score global. [Évaluation de TESS et préparation des données](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| Sur les signaux exclus de l’entraînement | Résultat |
|---|---:|
| **Éclipses connues repérées** | 223 sur 250 |
| **Éclipses connues non repérées** | 27 sur 250 |
| **Signaux parasites signalés pour vérification** | 66 sur 1 610 |
| **Proportion des signalements correspondant à une éclipse connue** | 223 sur 289, soit environ 77 % |

Sur **1 977 étoiles moins lumineuses** dont les données ont suivi une autre chaîne de traitement, un test témoin a révélé une faiblesse. L’équipe a inversé le signe des valeurs de chaque courbe de lumière. Une baisse réelle de luminosité se transforme ainsi en pic. Le modèle a pourtant classé 319 signaux comme des éclipses dans les courbes inversées, contre seulement 56 dans les courbes réelles. Sur cet échantillon, soumettre chaque signalement du modèle à un astronome gaspillerait une partie du temps limité dont il dispose pour les vérifier. [Test témoin sur les étoiles peu lumineuses](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

Le projet a ensuite examiné les pixels des images d’origine pour localiser la source d’une baisse de luminosité. En deux séries d’analyses, l’équipe a signalé **six binaires à éclipses**, des paires d’étoiles qui passent l’une devant l’autre. Cinq figuraient déjà dans des catalogues. L’examen des pixels a fourni les éléments décisifs. Le programme distinct `neb-sky` analyse davantage de courbes de lumière en répartissant le travail entre plusieurs fils d’exécution du processeur. Les logiciels de minage du projet proposent aussi cette recherche en option. Le minage d’un bloc ne suffit pas à établir une participation à cette recherche. [Résultats du projet](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Publication de l’outil de recherche astronomique](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## Qu’est-ce qui rendrait NEB viable à long terme ?

- **Usage scientifique.** Confiez à une équipe indépendante un modèle figé, des étoiles dont le modèle n’a jamais vu les données et un budget de vérification fixe. Comparez le nombre de candidats retrouvés par heure à celui obtenu avec un classificateur classique ou une recherche qui commence par l’examen des pixels. Publiez les signaux manqués et les fausses alertes avec les réussites. Un essai antérieur sur Kepler illustre le risque. Lors d’une vérification en aveugle avec l’ancien modèle du réseau de test au bloc 1 428, la recherche a retrouvé 17 signaux planétaires déjà connus et le classificateur en a identifié neuf comme des signaux planétaires. [Recherche en aveugle sur les données de Kepler](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Apport de la blockchain.** Comparez NEB à un entraînement classique sur les mêmes données publiques, avec le même indicateur de performance sur les données exclues de l’entraînement et une mesure de l’énergie consommée à la prise. Un historique reproductible des poids aide une personne extérieure au projet à auditer un résultat. Un entraînement moins coûteux offrant une présélection aussi bonne ou meilleure affaiblirait l’argument économique en faveur du minage comme mécanisme de financement. [Livre blanc de NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Sécurité et financement durables.** NEB vise un bloc par minute, a démarré à 20 NEB par bloc, alloue 5 % de la subvention de bloc au projet et divise cette subvention par deux tous les 450 000 blocs. Suivez le nombre de mineurs indépendants, les recettes tirées des frais et la poursuite de l’utilisation des modèles à mesure que la subvention diminue. L’existence d’un jeton qui s’échange et d’un logiciel de minage opérationnel ne démontre ni l’existence d’une clientèle régulière ni la résistance à la concentration du minage. [Paramètres de consensus](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Hypothèses de sécurité du projet](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

NEB mérite un **essai en conditions de recherche**. Un investissement à long terme dans le minage exige des preuves plus solides. Le résultat à surveiller serait celui d’une équipe extérieure qui retrouverait davantage de signaux réels à l’aide d’un instantané publié, avec un budget fixe. Pour tester vous-même le réseau, consultez le [mode d’emploi pour miner du NEB avec Suprnova](/articles/how-to-mine-neb/). Pour chiffrer l’expérience, consultez le [comparatif avec Pearl sur RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
