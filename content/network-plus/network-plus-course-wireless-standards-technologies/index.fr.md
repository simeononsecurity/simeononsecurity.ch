---
title: "CompTIA Network+ N10-009 : normes Wi-Fi et planification des canaux"
date: 2023-07-11
lastmod: 2027-01-02
toc: true
draft: false
description: "Comparez les normes Wi-Fi, les débits PHY et le débit mesuré. Planifiez les canaux et évaluez l’itinérance à partir de mesures pour N10-009."
genre: ["CompTIA Network+", "N10-009", "Réseaux informatiques", "Cours de certification"]
tags: ["CompTIA Network+", "N10-009", "Normes Wi-Fi", "laboratoire réseau", "dépannage réseau", "préparation à l’examen"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Illustration de bande dessinée présentant différents dispositifs et signaux de réseaux sans fil."
coverCaption: "Libérer la puissance des réseaux sans fil"
archive-genres: ["Examen de certification", "Mise en réseau", "Normes sans fil", "Réseau sans fil", "Technologie de l'information", "Technologies sans fil"]
archive-tags: ["802.11a", "802.11ac", "802.11ax", "802.11b", "802.11g", "802.11n", "Certification des réseaux sans fil", "Collage des canaux", "Configuration du réseau sans fil", "Configurations SSID", "Dépannage des réseaux sans fil", "Examen de certification Network+", "Examen sur les réseaux sans fil", "Formation sur les réseaux sans fil", "Fréquences", "Meilleures pratiques pour les réseaux sans fil", "Normes sans fil", "Performance des réseaux sans fil", "Protocoles de réseaux sans fil", "Range", "Technologie des réseaux sans fil", "Technologies sans fil", "Types d'antennes", "Wi-Fi 4", "Wi-Fi 5"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Revenir au cours Network+](/network-plus-start)

Les réseaux sans fil jouent un rôle crucial dans notre monde interconnecté, en permettant une communication et un accès à l'internet sans faille. Dans le cadre de l'examen de certification **CompTIA Network+**, il est essentiel de comprendre les différentes normes et technologies sans fil. Dans cet article, nous allons explorer les **normes 802.11**, les fréquences, la portée, la liaison des canaux, les types d'antennes, les normes de cryptage et les configurations SSID couramment utilisées dans les réseaux sans fil.

______

## Exploration des différentes normes 802.11

Les normes 802.11, communément appelées Wi-Fi, définissent les spécifications des réseaux locaux sans fil (WLAN).
Examinons quelques-unes des normes 802.11 les plus répandues :

| Norme | Année | Bande de fréquences | Débit physique maximal (PHY) |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Jusqu’à 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Jusqu’à 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (certification) | 2,4 GHz / 5 GHz | Jusqu’à 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certification) | 6 GHz (extension) | Jusqu’à 9,6 Gbit/s |

L’IEEE a publié [802.11ac en 2013](https://ieeexplore.ieee.org/document/7797535/) et [802.11ax en 2021](https://standards.ieee.org/ieee/802.11ax/7180/). Les deux dernières dates du tableau marquent le lancement des [certifications Wi-Fi 6](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) et [Wi-Fi 6E](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Le Wi-Fi 6E étend 802.11ax à la bande des 6 GHz. Vérifiez la réglementation locale et la compatibilité des appareils avant d’activer cette bande. Le tableau indique les plafonds de la couche physique. Avec un canal de 80 MHz et un seul flux spatial, un client 802.11ac atteint environ 433 Mbit/s au niveau physique dans des conditions idéales, même si le point d’accès gère huit flux. Le maximum théorique de 6,93 Gbit/s demande huit flux et 160 MHz. Comparez le débit négocié au débit applicatif mesuré. Relevez la largeur, les flux, les interférences et la charge. [Tableau des débits 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Fréquences, portée et liaison de canaux dans les réseaux sans fil

Les réseaux sans fil utilisent différentes fréquences, chacune ayant ses propres caractéristiques. Examinons les fréquences les plus courantes et leur impact sur la portée et la liaison des canaux.

### Fréquences et portée

- **2,4 GHz** : Cette fréquence est largement utilisée et offre une meilleure couverture sur de plus longues distances. Cependant, elle est plus sensible aux interférences provenant d'autres appareils, tels que les micro-ondes et les téléphones sans fil.

- **5GHz** : La fréquence 5GHz offre des débits de données plus élevés et réduit les interférences par rapport à la fréquence 2,4GHz. Cependant, sa portée est plus courte en raison de l'atténuation plus importante des signaux à cette fréquence.

- **6 GHz**. Wi-Fi 6E exploite une bande et des canaux supplémentaires selon les règles locales. Les appareils doivent prendre en charge le 6 GHz. À puissance et conditions identiques, le 6 GHz porte généralement moins loin à travers les murs que le 2,4 GHz. Choisissez l’emplacement des points d’accès après une étude de couverture.

### Canaux

Les réseaux sans fil sont divisés en canaux, et les canaux disponibles peuvent varier en fonction du domaine réglementaire.

**Impacts réglementaires** : Différents pays disposent de réglementations spécifiques concernant l'utilisation des fréquences sans fil. Aux États-Unis, par exemple, la Commission fédérale des communications (FCC) réglemente les communications sans fil dans le cadre de la partie 15 de ses règles et réglementations.

**Channel Bonding** : La liaison de canaux permet l'agrégation de plusieurs canaux afin d'augmenter la largeur de bande globale disponible pour la transmission de données. Il améliore les performances du réseau en permettant des débits de données plus élevés.

______

## Aperçu des types d'antennes, des normes de cryptage et des configurations SSID

Les réseaux sans fil reposent sur différents composants, notamment les antennes, les normes de cryptage et les configurations SSID. Examinons chacun de ces composants en détail.

### Types d'antennes

Les réseaux sans fil utilisent différents types d'antennes pour transmettre et recevoir des signaux. Les deux types les plus courants sont les suivants :

- **Omni** : Les antennes omnidirectionnelles émettent des signaux dans toutes les directions, ce qui leur permet de couvrir une zone étendue.

- **Directionnelles** : Les antennes directionnelles concentrent les signaux dans une direction spécifique, ce qui permet d'établir des connexions à plus longue portée dans une direction particulière.

### Normes de cryptage

Il est essentiel de garantir la sécurité des réseaux sans fil. Les normes de cryptage jouent un rôle essentiel dans la protection du trafic réseau contre les accès non autorisés. Les normes de cryptage les plus couramment utilisées sont les suivantes

Choisissez ensemble l’authentification et le chiffrement. Privilégiez WPA3 pour un nouveau réseau si les clients le prennent en charge. Pour les clients dépourvus de WPA3, utilisez WPA2 avec CCMP fondé sur AES. Les variantes WPA et TKIP citées ci-dessous correspondent aux réseaux anciens.

| Mode | Authentification courante | Cas d’usage |
|---|---|---|
| WPA2-Personal | Phrase secrète partagée (PSK) | Petit réseau avec des clients compatibles |
| WPA3-Personal | SAE | Nouveau réseau personnel avec des clients WPA3 |
| WPA2-Enterprise | 802.1X/EAP avec un serveur d’authentification | Utilisateurs gérés avec des identifiants individuels |
| WPA3-Enterprise | 802.1X/EAP avec les protections WPA3 | Utilisateurs gérés avec des appareils et une infrastructure compatibles |

WiFi Protected Access (WPA)/WPA2 Personal: Les premiers réseaux WPA-Personal utilisaient généralement TKIP avec une phrase secrète partagée. En WPA2-Personal, utilisez CCMP avec AES.

WPA/WPA2 Enterprise: Les premiers réseaux WPA-Enterprise utilisaient aussi TKIP, avec 802.1X et un serveur d’authentification. En WPA2-Enterprise, utilisez CCMP avec AES.

Gardez l’authentification et le chiffrement recommandés même si vous masquez le SSID ou filtrez les adresses MAC.

[Objectifs archivés du N10-009, version 4.0 (PDF)](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs actuels du N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Configurations SSID

Le SSID (Service Set Identifier) est un identifiant unique qui distingue un réseau sans fil d'un autre. Il existe différentes configurations SSID pour répondre aux besoins spécifiques des réseaux :

- **Ensemble de services de base (BSS)** : Un BSS représente un seul point d'accès (AP) et les appareils clients associés.

- **Extended Service Set (ESS)** : Un ESS se compose de plusieurs points d'accès interconnectés pour former un réseau logique unique.

- **Ensemble de services de base indépendants (Ad-hoc)** : Les réseaux ad hoc permettent aux appareils d'établir des connexions directes sans avoir besoin d'un point d'accès.

- **Itinérance** : L'itinérance permet aux appareils de passer d'un point d'accès à l'autre au sein d'un même ESS sans perdre la connectivité.

______

En conclusion, la compréhension des normes et des technologies sans fil est essentielle pour les professionnels des réseaux qui souhaitent exceller dans l'examen de certification **CompTIA Network+**. En explorant les différentes normes 802.11, les fréquences, la portée, la liaison des canaux, les types d'antennes, les normes de cryptage et les configurations SSID, les individus peuvent construire une base solide dans les principes des réseaux sans fil.

N'oubliez pas de vous tenir au courant des dernières avancées et réglementations gouvernementales liées aux technologies sans fil, car elles évoluent rapidement. En maîtrisant ces concepts, vous serez bien équipé pour concevoir, déployer et dépanner efficacement les réseaux sans fil.

Quel canal choisir ? Les mesures du signal et du bruit indiquent la qualité de réception. Vérifiez l’occupation des canaux par une analyse du spectre et consultez l’inventaire des AP pour connaître les canaux attribués aux AP voisins. Dans un autre scénario fictif, quatre AP voisins disposent de quatre canaux contigus autorisés de 20 MHz chacun dans un bloc de 80 MHz. Attribuer le bloc entier à chaque AP oblige les quatre à réutiliser le même canal. Commencez par attribuer un canal distinct de 20 MHz à chaque AP. Avant de valider le plan, comparez le débit utile, le nombre de retransmissions et le temps d’occupation du canal à l’heure de pointe. [Guide Cisco Meraki des réseaux Wi-Fi à haute densité](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Références

- [Commission fédérale des communications des États-Unis (FCC)](https://www.fcc.gov/)
- [Certifications de la Wi-Fi Alliance](https://www.wi-fi.org/)

## Identifier le réseau sans fil et le point d’accès (objectif 2.3)

Le SSID désigne le réseau vu des clients. Un ensemble de services étendu permet à plusieurs points d’accès de partager le SSID avec un BSSID distinct par interface radio. Des réseaux voisins indépendants réutilisent aussi le même nom. Identifiez le point d’accès par le BSSID, le canal et l’inventaire du contrôleur. Un SSID identique ne prouve pas une gestion commune.

### Prévoir une seconde radio et contrôler l’itinérance (objectifs 2.3 et 5.4)

Prévoyez sur papier un second AP pour le personnel. Gardez séparé l’AP IoT du laboratoire commun. En mode **infrastructure**, les clients s’associent à un AP. Le mode **ad hoc** relie les pairs directement. Un réseau **maillé** utilise les liens entre nœuds pour la collecte. Un pont **point à point** relie deux sites fixes, souvent avec des antennes directionnelles.

Un **AP autonome** conserve sa configuration. Un **AP léger** reçoit les règles du contrôleur central. Utilisez sur les deux AP du personnel le même identifiant d’ensemble de services étendu (ESSID) et des paramètres de sécurité compatibles. Notez un BSSID différent par radio.

- **Plan des canaux.** Aux États-Unis, pour 20 MHz dans la bande de 2,4 GHz, vérifiez l’occupation locale et choisissez parmi les canaux sans chevauchement 1, 6 et 11. Dans un relevé fictif, le 1 est chargé, le 6 modérément utilisé et le 11 libre. Essayez un AP sur le 11 à 20 MHz et mesurez à nouveau. Les canaux plus larges consomment davantage de spectre. La puissance seule ne révèle pas un canal libre.
- **Réglementation.** IEEE 802.11h prévoit la sélection dynamique de fréquence (DFS) et le contrôle de puissance d’émission. Sur les canaux concernés à 5 GHz, la détection d’un radar impose un changement de canal. Comparez les événements de canal aux heures de déconnexion.
- **Orientation de bande.** L’AP encourage les clients compatibles à rejoindre une autre bande, par exemple 5 GHz. Le client décide de l’association. Vérifiez la prise en charge de 6 GHz des deux côtés avant de compter sur cette capacité.

**Cas d’itinérance.** Un portable change de bureau. Le signal reste fort, le BSSID change et l’authentification échoue. Vérifiez d’abord le profil de sécurité et les journaux d’authentification du second AP. Si l’authentification réussit mais que la passerelle devient inaccessible, comparez les affectations VLAN. Pour obtenir le rapport signal sur bruit (SNR) en dB, soustrayez le bruit en dBm de la puissance reçue en dBm. Dans la réserve, le relevé donne `−74 − (−89) = 15 dB`.

## Étapes suivantes

Poursuivez avec [Technologies cellulaires et communication sans fil (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) ou revenez au [cours Network+](/network-plus-start/).

## Atelier progressif, étape 09 : normes Wi-Fi

Étendez la [topologie commune du cours](/network-plus-start/#laboratoire-progressif-n10-009) dans une copie isolée du simulateur. Enregistrez l’état initial sous le nom `09-before`.

**Objectif et tâches.** Placez AP1 et un deuxième point d’accès sur un plan. Notez le SSID, le BSSID, la bande, le canal, la largeur, la sécurité, l’antenne et le type de client. Analysez six relevés de RSSI, de bruit et de SNR. Expliquez 802.11h, l’orientation des clients vers une autre bande, l’itinérance et la différence entre points d’accès autonomes et légers. Distinguez débit PHY et débit mesuré.

### Preuves attendues

Enregistrez les sorties de commandes, paquets, compteurs, schémas ou relevés nécessaires pour établir chaque résultat. Comparez les observations à la topologie et au plan d’adressage. Expliquez tout écart avant de modifier la configuration.

### Introduire une panne et rétablir le service

Placez les deux points d’accès sur le même canal large. Notez le risque de contention, révisez le plan et enregistrez la disposition corrigée.

### Document à remettre et critère de réussite

Remettez **`09-wireless-channel-plan.md`** avec l’objectif, les nœuds touchés, le risque, la procédure de retour arrière, les preuves de l’état initial, de la panne, du rétablissement et du nettoyage.

**Réussite :** Le plan relie largeur et chevauchement des canaux, signal, bruit, antenne, itinérance et sécurité aux valeurs mesurées.

[Étape précédente](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Étape suivante](/network-plus/network-plus-course-wireless-security-iot-access/)

### Procédure reproductible et exemple rempli

Packet Tracer fournit des preuves d’association. Pour obtenir des mesures radio étalonnées, réalisez un relevé sur site distinct. Pour l’analyse radio, utilisez les relevés fournis sur le plan : `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Chaque groupe donne le RSSI, le bruit et le SNR. Choisissez les canaux et les largeurs à partir des données pertinentes. Identifiez les relevés comme des valeurs fournies.

**Quel canal retenir ?** Les six relevés décrivent la réception. Utilisez un relevé de spectre et l’inventaire des points d’accès pour connaître l’occupation et les canaux voisins. Dans un exemple fictif distinct, quatre points d’accès proches disposent de quatre canaux de 20 MHz adjacents autorisés dans un bloc de 80 MHz. Affecter tout le bloc à chacun les force à réutiliser le même canal. Commencez par un canal de 20 MHz par point d’accès. Comparez débit, retransmissions et occupation du médium à l’heure de pointe. [Guide Cisco Meraki pour le Wi-Fi à haute densité](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Principales références

- [Objectifs de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Norme IEEE 802.11](https://standards.ieee.org/ieee/802.11/10548/)
