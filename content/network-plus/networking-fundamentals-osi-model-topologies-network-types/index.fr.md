---
title: "CompTIA Network+ N10-009: suivi des paquets OSI et vérification des tunnels"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Suivez les paquets dans les VLAN et réseaux virtuels. Vérifiez le transfert GRE et la protection IPsec pour le N10-009."
genre: ["Technologie", "Mise en réseau", "Infrastructure informatique", "Architecture du réseau", "Informatique", "Communication de données", "Technologie de l'information", "Sécurité des réseaux", "Gestion du réseau", "Internet"]
tags: ["principes fondamentaux de la mise en réseau", "Modèle OSI", "topologies de réseaux", "types de réseaux", "encapsulation des données", "couches du réseau", "topologie du maillage", "topologie en étoile", "topologie du bus", "topologie en anneau", "topologie hybride", "réseau peer-to-peer", "réseau client-serveur", "LAN", "MAN", "WAN", "WLAN", "PAN", "CAN", "SAN", "SDWAN", "MPLS", "mGRE", "vSwitch", "vNIC", "NFV", "hyperviseur", "liens satellites", "DSL", "internet par câble", "ligne louée", "métro-optique"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Illustration symbolique de nœuds interconnectés formant un réseau."
coverCaption: "Libérer la puissance des fondamentaux de la mise en réseau."
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Revenir au cours Network+](/network-plus-start)

Les principes fondamentaux de la mise en réseau jouent un rôle crucial dans le monde interconnecté d'aujourd'hui. Qu'il s'agisse de naviguer sur Internet, d'envoyer des courriers électroniques ou de diffuser des vidéos, toutes ces activités reposent sur une infrastructure réseau solide. Dans cet article, nous allons donner un aperçu des **fondamentaux des réseaux**, en commençant par le **modèle OSI** et les concepts d'**encapsulation**. Nous explorerons également les différentes **topologies de réseau** et leurs caractéristiques.

## Aperçu du modèle OSI et des concepts d'encapsulation

Le modèle **OSI (interconnexion de systèmes ouverts)** est un cadre conceptuel qui définit les fonctions d'un réseau en sept couches différentes. Chaque couche a des responsabilités spécifiques et interagit avec les couches supérieures et inférieures. Il est essentiel de comprendre le modèle OSI pour comprendre comment les données sont transmises et traitées sur un réseau.

### Couches du modèle OSI

{{< youtube id="G7aVKgGUe9c" >}}

1. **Couche 1 - Physique** : La couche physique transmet et reçoit les signaux qui représentent les bits. Selon le milieu, ces signaux sont électriques sur le cuivre, lumineux dans la fibre optique ou radio sur une liaison sans fil.

2. **Couche 2 - Liaison de données** : La couche liaison de données transporte les trames entre des interfaces réseau directement reliées. Les récepteurs Ethernet utilisent la séquence de contrôle de trame pour détecter les altérations et rejettent les trames qui échouent au contrôle.

3. **Couche 3 - Réseau** : La couche réseau facilite l'acheminement des paquets de données de la source à la destination à travers plusieurs nœuds du réseau. Elle traite les problèmes liés à la **congestion du réseau**, à l'**acheminement des paquets** et à l'**adressage IP**.

4. **Couche 4 - Transport** : Les protocoles de transport acheminent les données entre les extrémités d’une application. TCP assure une livraison fiable et ordonnée grâce aux accusés de réception et aux retransmissions. UDP envoie des datagrammes sans garantie de livraison. Choisissez le transport selon les besoins de votre application. Voir [spécification UDP](https://www.rfc-editor.org/rfc/rfc768) (RFC 768).

5. **Couche 5 - Session** : La couche session établit, maintient et termine les sessions de communication entre les applications. Elle gère le **contrôle du dialogue** et la **synchronisation** entre les périphériques.

6. **Couche 6 - Présentation** : La couche présentation se concentre sur la **syntaxe** et la **sémantique** des informations échangées entre les applications. Elle gère le **chiffrement** des données, la **compression** et le **formatage** pour une interprétation correcte.

7. **Couche 7 - Application** : La couche application représente les applications et les services réseau réels utilisés par les utilisateurs finaux. Elle fournit des services tels que **le courrier électronique**, **le transfert de fichiers**, **la navigation sur le web** et **l'accès à distance**.

### Encapsulation et décapsulation des données dans le contexte du modèle OSI

{{< youtube id="_fPzeQ9PHhA" >}}

L'encapsulation des données est le processus qui consiste à ajouter des en-têtes et des bandes-annonces spécifiques au protocole à la charge utile à chaque couche du modèle OSI. Cette encapsulation permet aux données de traverser le réseau et d'atteindre la destination prévue. Inversement, la décapsulation consiste à retirer les en-têtes et les bandes-annonces ajoutés à chaque couche du modèle OSI pour extraire la charge utile d'origine.

Dans le contexte du modèle OSI, les éléments suivants contribuent à l'encapsulation et à la décapsulation des données :

- **En-tête Ethernet** : L’en-tête Ethernet contient les adresses MAC source et destination et un champ de type ou de longueur. La séquence de contrôle figure en fin de trame.

- **En-tête du protocole Internet (IP)** : L'en-tête IP comprend les adresses IP de la source et de la destination, l'identification des paquets, le temps de vie et d'autres paramètres essentiels pour la communication basée sur IP.

- **En-tête du protocole de contrôle de transmission (TCP)/protocole de datagramme de l'utilisateur (UDP)** : Les deux en-têtes contiennent des numéros de port et un champ de somme de contrôle. TCP inclut un numéro de séquence. UDP inclut un champ de longueur.

- **Drapeaux TCP** : Les drapeaux TCP indiquent des fonctions de contrôle et des options spécifiques au cours d'une session TCP. Il s'agit notamment de drapeaux permettant d'établir des connexions, d'accuser réception de données, de mettre fin à des connexions, etc.

- **Charge utile** : Les données utiles sont les données réelles qui sont transmises, telles qu'une page web, un message électronique ou un fichier multimédia.

- **Maximum Transmission Unit (MTU)** : Le MTU représente la taille maximale d'un paquet de données qui peut être transmis sur un réseau sans fragmentation.

## Explorer les topologies de réseau et leurs caractéristiques

{{< youtube id="zbqrNg4C98U" >}}

Les topologies de réseau définissent la disposition physique ou logique des dispositifs de réseau et les interconnexions entre eux. Chaque topologie a ses propres forces et faiblesses, et le choix de la bonne topologie dépend de divers facteurs tels que l'évolutivité, la tolérance aux pannes et le coût.

### Topologie maillée

Dans une **topologie à maillage complet**, chaque appareil est connecté à tous les autres appareils, formant ainsi un réseau entièrement interconnecté. Cette redondance offre une grande tolérance aux pannes, mais peut être coûteuse et complexe à mettre en œuvre. Les topologies maillées sont couramment utilisées dans les infrastructures critiques et les environnements informatiques à haute performance.

Dans un **maillage partiel**, seuls certains couples d’appareils sont reliés directement. Dessinez les liaisons en place pour déterminer quelles pannes le réseau supporte.

### Topologie en étoile/en étoile et en étoile

Dans une topologie **en étoile**, tous les appareils sont connectés à un concentrateur ou à un commutateur central. Le concentrateur agit comme un point central de connexion, facilitant la communication entre les appareils. Cette topologie est facile à gérer et offre un contrôle centralisé, mais elle peut créer un point de défaillance unique si le concentrateur tombe en panne.

### Topologie de bus

Dans une topologie **bus**, tous les appareils sont connectés à une seule ligne de communication, appelée bus. Les données sont transmises de manière séquentielle le long du bus et les appareils reçoivent les données qui leur sont destinées. Les topologies en bus sont simples et rentables, mais elles peuvent être confrontées à la congestion du réseau et leur évolutivité est limitée.

### Topologie en anneau

Dans une **topologie en anneau**, les appareils sont connectés en chaîne circulaire, chaque appareil se connectant au suivant et le dernier appareil se connectant au premier. Les données circulent dans une seule direction autour de l'anneau. Les topologies en anneau offrent un accès équitable et peuvent gérer des charges de trafic élevées, mais peuvent souffrir d'une interruption du réseau en cas de défaillance d'un appareil.

### Topologie hybride

Une **topologie hybride** combine plusieurs topologies pour former un réseau plus souple et plus évolutif. Par exemple, une combinaison de topologies en étoile et en anneau peut assurer la redondance et la tolérance aux pannes tout en maintenant l'évolutivité.

## Types et caractéristiques des réseaux

{{< youtube id="6a-roIeJ_a4" >}}

La mise en réseau englobe différents types de réseaux, chacun répondant à des besoins et à des cas d'utilisation spécifiques. Voici quelques types de réseaux courants :

### Réseau pair à pair (P2P) {#réseau-peer-to-peer-p2p}

Dans un **réseau pair à pair (P2P)**, les appareils se connectent directement les uns aux autres sans dépendre d'un serveur centralisé. Les réseaux P2P sont souvent utilisés pour le partage de fichiers, les applications collaboratives et les systèmes décentralisés.

### Réseau client-serveur

Un **réseau client-serveur** implique des clients, qui demandent des services ou des ressources, et des serveurs, qui fournissent ces services ou ces ressources. Les réseaux client-serveur sont largement utilisés dans les environnements d'entreprise, où le contrôle centralisé et la gestion des ressources sont essentiels.

### Réseau local (LAN)

Un **réseau local (LAN)** s'étend sur une petite zone géographique, comme un immeuble de bureaux ou une maison. Il permet aux appareils du réseau de communiquer et de partager des ressources. Les réseaux locaux sont généralement utilisés pour la communication interne, le partage de fichiers et d'imprimantes.

### Réseau métropolitain (MAN)

Un **réseau métropolitain (MAN)** couvre une zone géographique plus grande qu'un LAN mais plus petite qu'un WAN. Il relie plusieurs réseaux locaux au sein d'une ville ou d'une région métropolitaine. Les MAN sont souvent utilisés par les organisations qui ont besoin d'une connectivité à haut débit entre leurs succursales ou leurs campus.

### Réseau étendu (WAN)

Un **réseau étendu (WAN)** s'étend sur une vaste zone géographique, connectant plusieurs LAN ou MAN dans différentes villes, pays ou continents. Les WAN s'appuient sur diverses technologies de communication, telles que les lignes louées, les satellites et les réseaux optiques, pour transmettre des données sur de longues distances.

### Réseau local sans fil (WLAN)

Un **réseau local sans fil (WLAN)** fournit une connectivité sans fil dans une zone limitée, généralement à l'aide de la technologie Wi-Fi. Les WLAN sont couramment présents dans les foyers, les bureaux, les cafés et les espaces publics, permettant aux utilisateurs de connecter leurs appareils sans câbles physiques.

### Réseau personnel (PAN)

Un **réseau personnel (PAN)** couvre une petite zone, généralement dans l'espace de travail d'une personne ou dans son environnement immédiat. Il permet la communication entre les appareils personnels, tels que les smartphones, les tablettes et les appareils portables.

### Réseau de campus (CAN)

Un **réseau de campus (CAN)** est un réseau qui s'étend sur un campus universitaire ou un grand campus d'entreprise. Il fournit une connectivité aux différents bâtiments et installations du campus, facilitant ainsi la communication et le partage des ressources.

### Réseau de stockage (SAN)

Un **réseau de stockage (SAN)** est un réseau spécialisé conçu à des fins de stockage. Il permet à plusieurs serveurs d'accéder à des ressources de stockage partagées, telles que des baies de disques ou des bibliothèques de bandes, par le biais d'une connexion à haut débit.

### Réseau étendu défini par logiciel (SDWAN)

**Le réseau étendu défini par logiciel (SDWAN)** est une technologie qui simplifie la gestion et la configuration des réseaux étendus en séparant le plan de contrôle du réseau du matériel sous-jacent. Elle offre un contrôle centralisé et permet aux organisations de gérer dynamiquement leur infrastructure WAN.

### Commutation multiprotocole par étiquette (MPLS)

**La commutation multiprotocole par étiquette (MPLS)** achemine le trafic à l’aide d’étiquettes. Les opérateurs utilisent MPLS pour diriger le trafic et fournir des services réseau. MPLS seul ne chiffre ni n’authentifie les paquets. Ajoutez un chiffrement adapté si le trafic exige confidentialité ou intégrité.

### Encapsulation de routage générique multipoint (mGRE)

**L'encapsulation générique multipoint (mGRE)** est une technique utilisée pour créer des réseaux privés virtuels (VPN) en encapsulant des paquets de données et en les envoyant sur un réseau multipoint. Elle permet une communication efficace entre plusieurs sites ou points d'extrémité.

### Vérifier ce que protège un tunnel GRE (objectifs 1.4 et 1.8) {#verify-gre-forwarding-and-ipsec-protection}

Selon le relevé du laboratoire, la succursale atteint le concentrateur par le réseau sous-jacent. Le concentrateur désencapsule un paquet GRE d’essai et le transmet au sous-réseau de test. Les deux passerelles signalent l’absence d’association de sécurité IPsec pour ce trafic, alors que la politique exige le chiffrement IPsec.

Consignez la réussite du transfert de test. L’exigence de chiffrement reste insatisfaite. Après la modification approuvée, vérifiez que l’association correspondante chiffre le trafic, contrôlez ses sélecteurs et comparez les compteurs de paquets protégés pendant le même test. GRE encapsule les paquets. Le chiffrement relève d’un mécanisme distinct.

[En-tête GRE et charge utile](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [Associations de sécurité IPsec](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Concepts de réseaux virtuels

{{< youtube id="A29g5-Os-u8" >}}

Les technologies de virtualisation ont révolutionné la façon dont les réseaux sont conçus et gérés. Voici quelques concepts de réseaux virtuels :

### Commutateur virtuel (vSwitch) {#vswitch}

Un **vSwitch**, ou commutateur virtuel, est un commutateur réseau logiciel qui fonctionne dans un environnement virtualisé, tel qu'un hyperviseur. Il permet la communication entre les machines virtuelles (VM) et les connecte au réseau physique.

### Carte d'interface réseau virtuelle (vNIC)

Une **carte d'interface réseau virtuelle (vNIC)** est une carte d'interface réseau virtualisée qui émule un adaptateur réseau physique au sein d'une machine virtuelle. Elle permet aux machines virtuelles de communiquer avec le commutateur virtuel et le réseau physique.

### Virtualisation de la fonction réseau (NFV)

**La virtualisation des fonctions de réseau (NFV)** est une approche qui virtualise les fonctions de réseau, telles que les pare-feu, les routeurs et les équilibreurs de charge, en les exécutant sur des serveurs standard au lieu de dispositifs matériels dédiés. Elle offre une flexibilité, une évolutivité et une réduction des coûts dans l'infrastructure du réseau.

### Hyperviseur

Un **hyperviseur** est une couche logicielle qui permet la création et la gestion de machines virtuelles. Il fournit une abstraction matérielle, permettant à plusieurs machines virtuelles de fonctionner sur un seul serveur physique.

### Repérer une mauvaise affectation VLAN sur un commutateur virtuel {#find-virtual-switch-vlan-mismatch}

Analysez ces relevés fournis, sans simulateur. Le commutateur virtuel du laboratoire ne dispose pas de liaison physique montante. Deux machines virtuelles du `VLAN 20` communiquent. Une troisième utilise le même sous-réseau IPv4, mais se trouve dans le `VLAN 30` et ne les atteint pas. Le laboratoire ne route pas le trafic entre ces VLAN.

Comparez le raccordement de l’interface virtuelle de la troisième machine à son affectation approuvée au `VLAN 20`. Après une correction approuvée, vérifiez que les machines prévues communiquent et qu’une autre machine du `VLAN 30` reste isolée. Le trajet sur le même hôte fonctionne ici sans liaison physique montante. [Guide du NIST sur la segmentation des réseaux virtuels](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Liens vers les fournisseurs

{{< youtube id="M2cJtZXJrpE" >}}

Les liens vers les fournisseurs font référence aux différents types d'options de connectivité proposées par les fournisseurs de services. Voici quelques liens de fournisseurs courants :

### Liaisons par satellite {#satellite}

**Les liaisons par satellite** utilisent des satellites de communication pour transmettre des données sur de longues distances. Elles sont souvent utilisées dans les zones reculées où les autres options de connectivité sont limitées.

### Ligne d'abonné numérique (DSL)

**Ligne d'abonné numérique (DSL)** est une technologie qui permet d'accéder à l'internet à haut débit par l'intermédiaire des lignes téléphoniques existantes. Elle offre des vitesses plus élevées que les connexions commutées traditionnelles et est largement disponible dans les environnements résidentiels et professionnels.

### Câble

**L'internet par câble** utilise les mêmes câbles coaxiaux que ceux utilisés pour la télévision par câble afin de fournir un accès à l'internet à haut débit. Il est populaire dans les zones résidentielles et offre des vitesses plus élevées que le DSL.

### Ligne louée

Une **ligne louée** est une liaison point à point dédiée entre deux sites. Elle offre une connectivité prévisible. Chiffrez le trafic confidentiel qui transite par la liaison.

### Réseau optique métropolitain {#metro-optical}

**Les réseaux métro-optiques** utilisent la technologie de la fibre optique pour fournir une connectivité à haut débit au sein d'une zone métropolitaine. Ils offrent une grande largeur de bande et une faible latence, ce qui est idéal pour les applications à forte intensité de données.

______

En conclusion, il est essentiel de comprendre les principes fondamentaux des réseaux pour construire et maintenir des infrastructures de réseau fiables et efficaces. Le **modèle OSI** fournit un cadre permettant de comprendre comment les données sont transmises et traitées à travers les différentes couches du réseau. En outre, la connaissance des **topologies de réseau** aide à concevoir des réseaux qui répondent à des exigences spécifiques en matière d'évolutivité, de tolérance aux pannes et de rentabilité. En nous familiarisant avec les différents **types de réseaux**, les **concepts de réseaux virtuels** et les **liens avec les fournisseurs**, nous pouvons prendre des décisions éclairées lors de la mise en place et de la gestion des réseaux.

Références :
- [Référence Cisco sur le modèle OSI](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Comment fonctionne Internet, Université Stanford](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Objectifs actuels du N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Objectifs de l’examen sur la topologie et le sens du trafic

Dans un campus à trois niveaux, les commutateurs d’accès raccordent les terminaux, ceux de distribution agrègent les accès et appliquent les règles, et le cœur assure un transit rapide. Un cœur fusionné regroupe distribution et cœur. Dans une architecture en feuilles et épines, chaque feuille rejoint chaque épine, rendant prévisible le trafic est-ouest entre serveurs. Le trafic nord-sud relie le centre de données aux réseaux externes. Dans une topologie en étoile intersites, les agences passent par un concentrateur central. Un maillage offre plusieurs chemins et augmente les coûts de liaison et de gestion. Comparez domaines de panne, trajets et besoins de croissance sur le schéma.

### Suivre une requête dans le modèle (objectifs 1.1 et 1.6)

PC-A demande une page à SRV1 via R1. Le câblage forme une **étoile** autour de chaque commutateur d’accès. La liaison distincte de R1 à R2 relie directement deux extrémités **point à point**. La requête au serveur local ne passe pas par R2.

| Couche | Indices à repérer |
|---|---|
| Physique et liaison de données | Les signaux transportent une trame Ethernet vers l’adresse MAC de la passerelle. La séquence de contrôle se trouve dans la **fin de trame**. R1 construit une nouvelle trame pour le réseau suivant. |
| Réseau et transport | L’IP de destination reste celle de SRV1. TCP utilise ports et numéros de séquence. L’en-tête UDP contient port source, port de destination, longueur et somme de contrôle, sans numéro de séquence. |
| Session, présentation et application | La continuité de session, le codage du texte et une réponse HTTP illustrent trois fonctions distinctes. Une connexion TCP opérationnelle seule n’en prouve aucune. |

**Contrôlez le diagnostic.** Le navigateur reçoit une réponse HTTP positive mais affiche des caractères illisibles. Comparez d’abord le codage déclaré au codage réel. La couche de présentation OSI décrit cette fonction même si l’application décode le texte.

**Distinguez deux observations (1.1).** Un commutateur signale huit nouvelles erreurs FCS en réception. Ces erreurs indiquent des échecs du contrôle d’intégrité. Comparez les compteurs aux deux extrémités et inspectez la liaison avant de déterminer la cause. L’en-tête UDP fourni contient les ports, la longueur et une somme de contrôle. L’absence de champ de séquence est normale. Avant de conclure que les messages sont arrivés dans le désordre, consultez les métadonnées de séquence de l’application, si elles existent.

## Étapes suivantes {#next-steps}

Poursuivez avec [Câbles, connecteurs et adressage IP (en anglais)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), puis revenez au [cours Network+](/network-plus-start/).

## Atelier progressif, étape 02 : OSI et réseaux modernes

Prolongez la [topologie commune](/network-plus-start/#laboratoire-progressif-n10-009) dans une copie isolée du simulateur. Enregistrez l’état initial sous `02-before`.

**Configurer et vérifier.** Montrez le rôle des PDU, des adresses MAC et IP et de l’encapsulation. Pour SD-WAN, VXLAN, l’approvisionnement automatique, la confiance zéro, SASE, SSE, la double pile, les tunnels et NAT64, associez chaque besoin et preuve attendue à un équipement.

### Panne et rétablissement

Coupez la liaison de SW1 à R1. Comparez les effets dans une étoile et dans des maillages complet et partiel. Rétablissez la liaison et testez l’application.

### Travail à remettre et critère de réussite

Remettez **`02-networking-fundamentals-osi-model-topologies-network-types.md`** avec l’objectif, les nœuds touchés, le risque, le retour arrière, les preuves avant, pendant et après l’incident et la confirmation du nettoyage.

**Réussite.** Le dossier traite tous les sujets et atteste le diagnostic, le rétablissement du service et le nettoyage.

[Étape précédente (en anglais)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Étape suivante (en anglais)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Tester séparément le chemin IP et le service web

En **mode simulation**, envoyez une PDU simple de PC-A à SRV1 pour produire une requête d’écho ICMP. Une requête ARP peut précéder l’écho. Comparez les détails entrants et sortants sur R1. Les adresses MAC changent. Les extrémités IPv4 restent `10.10.10.10` et `10.10.30.10`. R1 réduit le TTL.

Lors d’un second essai, activez HTTP sur SRV1 et ouvrez `http://10.10.30.10/` dans le navigateur de PC-A. Filtrez TCP et HTTP. Relevez l’ouverture de la connexion TCP, la requête HTTP et la page reçue. L’écho prouve la connectivité IP. L’affichage de la page prouve le rétablissement du service web. [Atelier Cisco sur les PDU simples](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Atelier Cisco de simulation HTTP](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

### Comparer la panne selon la topologie (objectif 1.6)

Tracez le chemin de PC-A à SRV1 via SW1 et R1, puis coupez la liaison SW1–R1. Testez la connectivité et l’affichage avant, pendant et après la panne. La seconde liaison SW1–SW2 sert à un autre usage et ne fournit aucune passerelle indépendante. Dessinez des chemins de rechange dans un maillage partiel et un maillage complet. Retirez d’abord une liaison, puis le seul routeur. Vérifiez à chaque fois le chemin restant.

### Choisir une architecture réseau moderne (objectif 1.8)

Traitez les cas sur papier. Reliez chaque besoin à la topologie commune. Dans le simulateur, vérifiez le trajet des paquets et le rétablissement de la liaison.

| Besoin | Décision | Preuve attendue |
|---|---|---|
| R2 a des liaisons fibre et mobile. La voix a un seuil de perte. | SD-WAN sélectionne un chemin selon l’application et les mesures. | Le trafic vocal change de chemin au-delà du seuil de perte. |
| Deux sites doivent étendre un segment Ethernet d’un locataire sur un réseau routé. | VXLAN encapsule les trames du locataire. | L’identifiant concorde aux deux extrémités. Les autres locataires restent isolés. |
| Un remplaçant de SW2 doit récupérer la configuration autorisée. | L’approvisionnement automatique authentifie le matériel. | L’inventaire et l’inscription concordent pour l’équipement, le site et la révision. |
| Un opérateur distant doit seulement consulter le tableau de bord. | La confiance zéro vérifie identité, appareil et action. | La lecture autorisée réussit. La modification est refusée. |
| Les utilisateurs veulent du filtrage et un accès contrôlé. La succursale doit aussi choisir le chemin WAN. | SSE fournit la sécurité. SASE ajoute la connectivité WAN. | La politique s’applique et la succursale enregistre le choix du chemin. |
| PC-A et SRV1 ont besoin des deux familles pendant la migration. | La double pile active IPv4 et IPv6 côte à côte. | Le service réussit dans deux essais distincts. |
| IPv6 doit traverser un segment limité à IPv4. | Un tunnel IPv6 sur IPv4 relie les routeurs compatibles. | La capture montre IPv4 à l’extérieur et IPv6 à l’intérieur. |
| Un client IPv6 seul cherche un service IPv4 seul par son nom. | DNS64 fournit l’adresse synthétique. NAT64 traduit le flux. | Vérifiez la réponse DNS, le flux traduit et la réponse du service. |

Approfondissez le cas de la succursale avec les [choix réseau dans le cloud (en anglais)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Références de l’examen

- [Objectifs de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs en vigueur du N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
