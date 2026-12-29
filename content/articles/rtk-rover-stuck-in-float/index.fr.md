---
title: "Pourquoi votre rover RTK reste en solution flottante"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnostiquez un rover RTK en mode flottant grâce à l’âge des corrections, aux messages RTCM reçus et à l’état du UM980."
genre: ["Navigation par satellite"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "Diagnostic GNSS"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Illustration d’un rover GNSS, d’une station de référence et du flux de corrections entre les deux."
coverCaption: ""
---

Hier, une équipe de topographes a obtenu une **solution RTK fixe** avec son UM980 sur un repère connu. Aujourd’hui, sur le même point et avec le même service, le rover reste en **solution flottante**. Le client indique que la connexion est ouverte. Faut-il vérifier l’acheminement des corrections ou déplacer l’antenne ?

**Partez du rover et alignez trois relevés.** Comparez les messages reçus, l’âge des corrections utilisées d’après le récepteur et l’état de la solution. Si les trames cessent avant le changement d’état, remontez leur trajet. Si les observations sont compatibles et les corrections utilisées sont récentes, vérifiez le suivi des satellites et le choix de la référence. L’équipe est fictive. La simulation montre comment lire les indices avant d’intervenir.

## Pourquoi le même repère ne donne plus une solution fixe

**En mode flottant, le récepteur estime les ambiguïtés de phase.** Il mesure la phase d’une onde radio sans connaître au départ le nombre entier de longueurs d’onde entre le satellite et l’antenne. La solution flottante estime ces nombres comme des réels. La solution fixe les résout comme des entiers. La continuité du suivi, les mesures communes et la géométrie des satellites utilisables influencent le résultat. La géométrie et la réception changent d’un jour à l’autre au même endroit. [Principes du RTK de l’ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Connexion, utilisation des corrections et résolution des ambiguïtés se vérifient séparément.** La session peut rester ouverte même si la passerelle n’écrit plus au récepteur. Une trame intacte peut contenir des mesures anciennes. Le récepteur peut utiliser des corrections fraîches tout en ayant besoin de mesures de phase plus continues. Le nombre de satellites n’indique ni les satellites ni les fréquences observés aux deux extrémités. Comparez les trois relevés avant d’agir.

## Suivre une observation de la base au rover

**RTCM est le format des données. NTRIP est un moyen de les transporter.** La base ou le réseau alimente un serveur de diffusion. Le client choisit un flux nommé, ou point de montage, puis transmet les octets à l’entrée de corrections. Une radio transmet aussi du RTCM directement, sans serveur de diffusion ni point de montage. Vérifiez ce qui atteint le rover avant de remonter le trajet. [Présentation de NTRIP par le BKG](https://igs.bkg.bund.de/ntrip/about)

Vérifiez si le point de montage fournit une **station de référence virtuelle (VRS)**. Elle a besoin de la position du rover, généralement envoyée par le client dans des messages NMEA GGA actualisés. Si le fournisseur les exige, confirmez leur arrivée. Ils servent à choisir ou générer la référence. Le GGA enregistré localement fournit aussi la qualité de la solution. Sur une liaison radio directe, examinez la sortie de la base et la liaison locale. [Connexion et transmission GGA chez Unicore](https://en.unicore.com/faq/)

**Observez l’entrée avant de modifier le montage.** Effectuez une capture passive côté récepteur ou journalisez exactement les octets transmis par la passerelle, en indiquant le point de capture. Vérifiez séparément le câblage, les paramètres série et le port choisi. Une trace côté serveur ne confirme pas la livraison. Une trace à la sortie de la passerelle ne confirme pas l’acceptation par le récepteur.

Employez un **décodeur RTCM 3 qui vérifie la somme de contrôle de chaque trame**. Relevez l’heure d’arrivée et le type. Ajoutez l’identifiant de station et l’époque d’observation s’ils figurent dans le message.

| Données reçues | Vérification |
| --- | --- |
| **Coordonnées de référence** | `1005` fournit les coordonnées de l’antenne de référence. `1006` inclut sa hauteur. Attendez l’intervalle annoncé avant de conclure à l’absence d’un message peu fréquent. |
| **Observations de phase** | Les messages multisignaux (MSM) regroupent les observations par constellation. `1074` correspond au MSM4 GPS et `1094` au MSM4 Galileo. Vérifiez la présence régulière d’observations compatibles pour les signaux suivis aux deux extrémités. |
| **Trames valides aux époques répétées** | L’horodatage de la machine donne l’arrivée. Les époques du contenu révèlent si les observations progressent ou si la passerelle livre des données retardées. |

**Partez du jeu de messages configuré.** Consultez la liste du fournisseur. Vérifiez les formats et signaux compatibles. Comparez les identifiants des messages de coordonnées et d’observations d’une même référence. Après une reconnexion, notez les changements de station ou de coordonnées et comparez-les au comportement attendu du service ou de la VRS. Consultez l’annexe 2 du [manuel de commandes N4 d’Unicore, révision 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf), puis la [description de l’interface RTCM d’u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf) pour distinguer contrôle d’intégrité et utilisation de la trame.

## Mettre la sortie du récepteur en regard de l’entrée

**Utilisez une seule horloge de collecte.** Horodatez les trames et la sortie du récepteur à leur arrivée sur le même collecteur, ou synchronisez les journaux. Distinguez l’époque d’observation, l’heure d’arrivée et l’âge différentiel annoncé. Pour vérifier la cadence, comparez les époques d’une même famille. Pour calculer un délai absolu, tenez compte des échelles temporelles et des horloges.

Notez **le micrologiciel, le flux, les paramètres du port et le montage de l’antenne**. Utilisez les journaux existants ou demandez les sorties manquantes depuis le terminal. Relevez les réglages à restaurer.

**Identifiez le trajet série.** Dans UPrecise, le visualiseur de flux affiche les messages du récepteur et l’outil RTCM reçoit les corrections. Si les applications ne partagent pas le port, affectez-le à une seule application ou utilisez une sortie séparée. Conservez la configuration enregistrée. [Instructions UPrecise d’Unicore](https://en.unicore.com/faq/)

1. **Qualité de la solution.** `GPGGA 1` demande GGA à 1 Hz sur le port courant. La commande commence par GP et l’exemple du manuel par `$GNGGA`. Repérez le type GGA indépendamment du préfixe. Séparez les valeurs par virgules en gardant les champs vides. `qual` est la sixième valeur après l’en-tête, ou l’élément 7 en le comptant. `4` indique une solution fixe, `5` une solution flottante et `1` un positionnement autonome.
2. **Âge indiqué.** `BESTNAVA 1` demande le journal ASCII `BESTNAV` à 1 Hz. Après le séparateur (`;`), `diff_age` de position est la douzième valeur, juste après l’identifiant de station. Le manuel la numérote 13 en comptant l’en-tête. Lisez le premier champ d’âge, distinct de celui de la vitesse. Zéro pour la position signifie qu’aucune correction différentielle n’est utilisée. Voir les sections 7.2.3 et 7.5.22.

**Rapprochez les relevés échantillon par échantillon.** Pour chaque sortie du récepteur, notez si une observation valide est arrivée depuis l’échantillon précédent. Conservez les heures des trames. Si une observation arrive après un échantillon, comparez-la au suivant pour attribuer correctement un changement d’état.

## Répéter une coupure avec l’antenne immobile

Pour savoir à quoi ressemble un défaut de transport, placez l’antenne immobile sous un ciel dégagé. Choisissez une source qui donne une solution fixe stable. Si le flux du jour reste **flottant**, utilisez une source éprouvée. Procédez lorsque aucun travail ne dépend de la position.

1. **Mesurez la référence.** Enregistrez une période stable à la qualité GGA `4`, les messages d’observation réguliers et l’âge habituel. Attendez l’intervalle prévu pour les messages de référence.
2. **Coupez uniquement le flux de corrections.** Suspendez le client ou la passerelle et notez la dernière observation valide. Continuez à enregistrer, avec le récepteur sous tension et l’antenne et la base en place. Fixez une durée maximale sûre. Reprenez à la limite et consignez ce résultat si la qualité reste à `4`.
3. **Rétablissez le même flux en direct.** Écartez les trames périmées en attente. Notez la première observation fraîche et le premier retour durable à `4`, s’il a lieu. Répétez dans les mêmes conditions. La solution peut passer par l’état flottant, revenir directement à l’état fixe, rester flottante ou ne pas changer.

**Simulation logicielle.** L’entrée contient des événements synthétiques étiquetés par type RTCM. Elle ne contient aucune trame d’un lien physique, donnée du UM980 ou capture terrain. Le modèle reçoit `1005` et `1074` aux secondes 0 et 9, seulement `1074` aux autres secondes actives et rien des secondes 4 à 8. Chaque observation arrive 0.4 seconde après son époque.

Le modèle passe en **solution flottante** à 3 secondes d’âge et en **positionnement autonome** à 5 secondes. Après trois observations consécutives à la reprise, il repasse en **solution fixe**. Ces réglages valent uniquement pour le simulateur. Les transitions du UM980 dépendent du micrologiciel, de la configuration et des conditions. La section 4.44 documente un âge maximal des données RTK configurable. Vérifiez si le micrologiciel installé le prend en charge. Notez le réglage disponible et conservez-le pendant l’essai.

| Temps (s) | Événements par type RTCM | Âge (s) | Qualité GGA |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Aucun | 3.4 | `5` |
| 8 | Aucun | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

À la seconde 6, absence de trames et augmentation de l’âge indiquent **un manque de corrections nouvelles**. À la seconde 8, zéro indique que le modèle n’en utilise plus. À la seconde 9, l’âge baisse et la solution reste flottante. La qualité GGA seule masque la différence entre coupure et reprise.

## Choisir une modification et vérifier le résultat

**Chez l’équipe fictive, le client reste connecté.** L’entrée de la passerelle reçoit des époques nouvelles et des trames à somme de contrôle valide. À l’entrée du UM980, les observations cessent, l’âge augmente et GGA indique toujours une solution flottante. L’équipe vérifie le transfert et trouve la passerelle reconnectée à un autre port série. Elle sélectionne le bon port. Au rover, les époques progressent de nouveau, l’âge indiqué revient à sa plage habituelle et la qualité GGA se maintient à `4`. L’antenne reste en place.

- **Aucune nouvelle trame valide.** Comparez les entrées et sorties de la passerelle et l’entrée du récepteur. Si les observations avancent à la passerelle, vérifiez port, débit série et câblage. Sinon, contrôlez client, serveur et point de montage, ou la radio. Pour une VRS, vérifiez les messages GGA exigés.
- **Trames présentes, âge élevé ou nul sans solution fixe.** Vérifiez si les époques progressent. Contrôlez identité et coordonnées de la station, types et signaux communs. Essayez un point de montage connu qui couvre le site, sous les mêmes réglages et avec la même antenne. Modifiez une entrée à la fois.
- **Corrections fraîches utilisées, solution toujours flottante.** Comparez satellites et signaux communs. Essayez le ciel dégagé loin des réflecteurs. Vérifiez le montage, le câble et les bandes de l’antenne. Tenez compte de la couverture et de la distance à la base physique. Sur une longue ligne de base, les effets atmosphériques sont moins semblables. Les réflexions perturbent la phase même près de la base. [Erreurs RTK présentées par l’ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Terminez au repère connu.** Après avoir isolé une modification, revenez au repère et contrôlez les trois relevés. Comparez la position dans le référentiel du projet et vérifiez hauteur d’antenne et tolérance. Pour les travaux importants, répétez après une initialisation indépendante à un moment adapté. La solution fixe indique un choix d’entiers. Le repère indique si le résultat convient au travail. Dans le cas fictif, les limites sont 3 cm horizontalement et 5 cm verticalement. Après une nouvelle initialisation, la qualité GGA reste à nouveau à `4` et la comparaison au repère satisfait les deux limites. Le dossier indique le port choisi, le retour des observations nouvelles et la comparaison au repère. Consignez ces éléments pour votre équipe. [Guide de terrain NOAA NGS pour le GNSS à base unique](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Pour une coupure qui remonte à votre propre base, consultez le [guide de montage de la station ESP32 et UM980 (en anglais)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) afin de vérifier sa sortie et son lien au serveur.
