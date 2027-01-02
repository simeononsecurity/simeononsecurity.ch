---
title: "CompTIA Network+ N10-009 : choix des routes et basculement de passerelle · QoS"
date: 2023-07-07
lastmod: 2027-01-02
toc: true
draft: false
description: "Comparez la préférence des routes, le préfixe le plus long et le basculement de passerelle. Vérifiez OSPF pour N10-009. Vérifiez les files QoS."
genre: ["CompTIA Network+", "N10-009", "Réseaux informatiques", "Cours de certification"]
tags: ["CompTIA Network+", "N10-009", "Routage", "laboratoire réseau", "dépannage réseau", "préparation à l’examen"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Illustration de dispositifs de réseau interconnectés entre lesquels circulent des données."
coverCaption: "Naviguer sur l'autoroute numérique : Optimiser le routage des réseaux pour des performances maximales"
archive-genres: ["Dispositifs de réseau", "Gestion de la bande passante", "Gestion du réseau", "Mise en réseau", "Qualité du service", "Routage dynamique", "Routage statique", "Routage"]
archive-tags: ["BGP", "distance administrative", "EIGRP", "gestion de la bande passante", "interrupteurs", "la qualité du service", "le temps de vivre", "le trafic sur le réseau", "les protocoles de routage dynamique", "mise en forme du trafic", "OSPF", "protocoles de routage hybrides", "RIP", "routage extérieur", "routage intérieur", "routage statique", "routes par défaut", "technologies de routage", "vecteur de distance", "équilibreurs de charge", "état du lien"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Revenir au cours Network+](/network-plus-start)

## Rôle du routage dans un réseau {#introduction}

Dans le monde interconnecté d'aujourd'hui, un routage efficace des réseaux est essentiel pour une transmission et une communication fluides des données. Les technologies et les concepts de routage jouent un rôle crucial dans l'orientation du trafic réseau et l'optimisation des performances du réseau. Cet article explore différents protocoles de routage, tels que RIP, OSPF, EIGRP et BGP, ainsi que les protocoles de routage à état de liens, à vecteur de distance et hybrides. Nous nous pencherons également sur la configuration et l'utilisation du routage statique et des routes par défaut. En outre, nous comparerons et opposerons différents dispositifs et leur emplacement sur le réseau.

{{< youtube id="YRzr56cwgCg" >}}

## Protocoles de routage dynamique

Les protocoles de routage dynamique sont conçus pour automatiser le processus d'échange d'informations de routage entre les routeurs. Ils s'adaptent aux changements du réseau, tels que les modifications de la topologie ou les défaillances de liaison, en mettant à jour les tables de routage de manière dynamique. Examinons de plus près certains protocoles de routage dynamique couramment utilisés :

### Protocole d’information de routage (RIP) {#routage-internet-protocol-rip}

RIP est un protocole à vecteur de distance dont la métrique par défaut compte les sauts. La valeur 16 indique une destination inaccessible. RIPv2 transporte des routes IPv4. RIPng est distinct et concerne IPv6. [Spécification RIPv2](https://www.rfc-editor.org/rfc/rfc2453) · [Spécification RIPng](https://www.rfc-editor.org/rfc/rfc2080)

### Routage à état de liens avec OSPF {#open-shortest-path-first-ospf}

OSPF applique l’algorithme de Dijkstra et additionne les coûts de sortie des interfaces. Le chemin de plus faible coût total est préféré. Certains équipements calculent le coût par défaut à partir du débit. Vérifiez le débit de référence et les coûts configurés. [Section 16 du RFC 2328](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Protocole de routage de passerelle intérieure amélioré (EIGRP)

Cisco a développé EIGRP, un protocole avancé à vecteur de distance. Certains manuels le qualifient d’hybride. Il emploie l’algorithme DUAL et gère le partage sur des chemins de coûts différents et l’agrégation de routes.

### Protocole de passerelle frontalière (BGP)

Border Gateway Protocol (BGP) est un protocole de passerelle extérieure utilisé pour le routage entre les systèmes autonomes (AS) sur Internet. Le BGP est très évolutif et permet aux systèmes autonomes d'échanger des informations de routage. Il utilise des attributs de chemin et des politiques pour prendre des décisions de routage basées sur des facteurs tels que les politiques de réseau, la longueur du chemin et le chemin AS.

## Protocoles de routage à état de liens, à vecteur de distance et hybrides

Les protocoles de routage peuvent être classés en protocoles à état de liens, à vecteur de distance et hybrides en fonction de leur fonctionnement et des informations qu'ils utilisent pour déterminer les itinéraires.

### Protocoles de routage à état de liens

Les routeurs OSPF synchronisent une base de données d’état des liens dans leur aire et calculent les chemins à partir des coûts. Les routeurs de bordure annoncent les préfixes accessibles entre aires.

### Protocoles de routage à vecteur de distance

Les protocoles de routage à vecteur de distance, tels que RIP, utilisent une métrique simple (comme le nombre de sauts) et échangent des informations de routage avec les routeurs voisins. Les routeurs annoncent périodiquement leurs tables de routage aux routeurs voisins, ce qui leur permet de se faire une idée du réseau. Les protocoles à vecteur de distance ont une connaissance limitée de l'ensemble du réseau et peuvent être sujets à des boucles de routage.

### Protocoles de routage hybrides

EIGRP conserve les destinations et chemins annoncés par ses voisins dans une table de topologie. DUAL évalue ces chemins et détermine les solutions utilisables. Cette table est distincte de la base des liens d’une aire OSPF.

## Routage statique et routes par défaut

Le routage statique consiste à configurer manuellement la table de routage des routeurs, en spécifiant les chemins d'accès à des réseaux spécifiques. Il est généralement utilisé dans des scénarios où les changements de topologie du réseau sont minimes ou prévisibles. Les routes statiques sont faciles à configurer et peuvent être utiles pour les petits réseaux ou les segments de réseau spécifiques.

Une route par défaut, également connue sous le nom de passerelle de dernier recours, est utilisée lorsqu'il n'existe pas de route explicite pour un réseau de destination. Elle agit comme une route fourre-tout et est configurée sur les routeurs pour diriger le trafic vers une passerelle par défaut lorsque le routeur ne connaît pas le réseau de destination.

## Distance administrative, extérieur vs intérieur, et durée de vie

{{< youtube id="HR59xk4umWY" >}}

### Distance administrative

La distance administrative (AD) classe les sources qui proposent une route utilisable vers le même préfixe. Cisco IOS attribue par défaut 110 à OSPF et 120 à RIP. Pour le même préfixe, la route OSPF est préférée. L’AD est locale et configurable. [Référence Cisco sur la distance administrative](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Routage extérieur et routage intérieur

Les protocoles de routage extérieur, comme BGP, sont utilisés pour échanger des informations de routage entre les systèmes autonomes (AS). Ils gèrent le routage entre différentes organisations et fournisseurs de services. En revanche, les protocoles de routage intérieur, tels que RIP, OSPF et EIGRP, sont utilisés pour le routage au sein d'un système autonome.

### Temps de vie (TTL)

La durée de vie (TTL) limite le temps de transit d’un paquet IPv4. Chaque routeur qui relaie le paquet réduit cette valeur d’au moins un. En IPv6, chaque transfert réduit la limite de sauts d’une unité. Le paquet est abandonné à zéro. [Règles de transfert IPv4](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [En-tête IPv6](https://www.rfc-editor.org/rfc/rfc8200#section-3)

## Gestion de la bande passante

Une gestion efficace de la bande passante est essentielle pour optimiser les performances du réseau et garantir un flux de trafic fluide. Deux aspects importants de la gestion de la bande passante sont la mise en forme du trafic et la qualité de service (QoS).

### Mise en forme du trafic

La mise en forme du trafic est une technique utilisée pour contrôler le taux de transmission des données sur un réseau. Lorsque le trafic dépasse le débit configuré, le mécanisme de mise en forme place les paquets en file et les transmet dès que la capacité le permet. La politique d’ordonnancement détermine quelles classes sont servies en premier. La file ajoute du délai et rejette des paquets lorsqu’elle est pleine. [Exemple de calcul pour une file d’attente (en anglais)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

### Qualité de service (QoS)

La qualité de service (QoS) désigne la capacité d'un réseau à hiérarchiser et à allouer des ressources à différents types de trafic en fonction de leur importance et de leurs besoins. Les mécanismes de QoS, tels que la priorisation du trafic, l'allocation de la bande passante et la gestion de la congestion, contribuent à garantir des performances optimales pour les applications en temps réel telles que la voix et la vidéo.

### Vérifier le délai de la file de sortie {#verify-egress-queue-delay}

Pendant une sauvegarde, le délai des appels augmente et la file de sortie de la liaison de l’agence se remplit. Les relevés de routage indiquent le même prochain saut avant et pendant la sauvegarde.

Comparez le délai et la perte de paquets par classe sur les deux périodes. Testez en laboratoire la priorité du trafic vocal autorisé pendant la sauvegarde. Notez le délai des appels, le débit de sauvegarde, les rejets dans la file et le prochain saut.

## Comparaison et placement des dispositifs

Différents dispositifs jouent des rôles spécifiques dans un réseau et présentent des caractéristiques variées qui les rendent adaptés à des tâches particulières. Comparons et opposons certains dispositifs réseau courants et discutons de leur emplacement approprié :

- **Routers** : Les routeurs sont chargés de diriger le trafic entre les différents réseaux. Ils opèrent au niveau de la couche réseau (couche 3) et utilisent des protocoles de routage pour déterminer le meilleur chemin pour la transmission des données.

- **Commutateurs** : Les commutateurs fonctionnent au niveau de la couche liaison de données (couche 2) et facilitent la communication entre les appareils au sein d'un réseau local (LAN). Ils utilisent les adresses MAC pour transmettre les paquets de données à leur destinataire.

- **Pare-feu** : Les pare-feu protègent les réseaux contre les accès non autorisés et le trafic malveillant. Ils mettent en œuvre des politiques de sécurité en inspectant le trafic réseau et en autorisant ou en bloquant des connexions spécifiques sur la base de règles prédéfinies.

- **Équilibreurs de charge** : Les répartiteurs de charge distribuent le trafic réseau entrant sur plusieurs serveurs afin d'optimiser l'utilisation des ressources, d'améliorer les performances et d'assurer une haute disponibilité.

- **Points d'accès** : Les points d'accès (AP) fournissent une connectivité sans fil aux appareils au sein d'un réseau. Ils permettent la communication sans fil en transmettant et en recevant des données entre les appareils sans fil et le réseau câblé.

L'emplacement de ces dispositifs dépend de l'architecture et des besoins du réseau. Les **routeurs** sont généralement placés à la périphérie du réseau pour gérer le trafic entre les réseaux. Les **commutateurs** sont déployés au sein des réseaux locaux pour connecter les appareils et faciliter la communication locale. Les **pare-feu** sont placés entre les réseaux pour les protéger contre les menaces extérieures. Les **équilibreurs de charge** sont placés devant les serveurs web pour répartir efficacement le trafic. Les **points d'accès** sont placés stratégiquement pour fournir une couverture sans fil dans les zones souhaitées.

______

## Récapitulatif des choix de routage {#conclusion}

La compréhension des **technologies et concepts de routage** est cruciale pour les administrateurs de réseaux et les professionnels de l'informatique. **Les protocoles de routage dynamique** comme **RIP, OSPF, EIGRP et BGP** automatisent le processus d'échange d'informations de routage et s'adaptent aux changements du réseau. **Les protocoles de routage à état de lien, à vecteur de distance et hybrides** offrent différentes approches pour déterminer les itinéraires optimaux. **Le routage statique et les itinéraires par défaut** permettent un contrôle manuel des décisions de routage. **Les techniques de gestion de la bande passante** telles que **la mise en forme du trafic et la qualité de service** garantissent une utilisation efficace du réseau. Comparer et placer les équipements réseau de manière appropriée permet d'améliorer les performances et la sécurité du réseau.

En maîtrisant les **technologies et concepts de routage**, les administrateurs réseau peuvent construire des **réseaux robustes et efficaces** qui répondent aux exigences de la connectivité moderne.

## Objectifs de l’examen sur la sélection des routes et la redondance des passerelles

Chaque protocole choisit ses candidats selon sa métrique et sa politique. Pour un préfixe identique, la préférence ou la distance administrative départage les sources utilisables. Le transfert s’appuie sur le préfixe installé le plus long qui correspond à la destination dans la table de transfert (FIB). La route par défaut s’applique sans correspondance plus précise.

N10-009 cite BGP, EIGRP et OSPF pour le routage dynamique. EIGRP est un protocole avancé à vecteur de distance, parfois qualifié d’hybride. Il ne construit pas la carte topologique complète d’OSPF. RIP et RIPng servent de comparaison et ne figurent pas dans les objectifs actuels. RIPv2 transporte les routes IPv4, RIPng est une version distincte pour IPv6.

La traduction d’adresses (NAT) modifie les adresses en bordure de réseau. La traduction de ports (PAT) exploite aussi les ports de transport pour partager une adresse externe entre hôtes internes. Un protocole de redondance du premier saut (FHRP) permet à plusieurs passerelles de présenter une IP virtuelle (VIP). Les sous-interfaces relient plusieurs réseaux logiques étiquetés sur une interface physique du routeur. En laboratoire, notez l’équipement chargé de chaque fonction, le sens de traduction, la passerelle du client et le trafic après panne. Le scénario de base de Packet Tracer avec un seul routeur ne montre pas le basculement. Utilisez les relevés fournis.

Distinguez le programme obligatoire des exemples complémentaires grâce aux [objectifs officiels de N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4).
- [Objectifs actuels du N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Lire les relevés de transfert et de basculement (objectif 2.1)

Avec la route par défaut et `192.0.2.0/24` installées, les paquets vers `192.0.2.40` suivent /24 selon la **longueur du préfixe**. À la construction de la table, la distance administrative départage les sources du même préfixe. Une distance moindre sur la route par défaut ne supplante pas /24.

**Vérifiez la traduction.** Deux clients internes contactent le même service distant depuis le même numéro de port source. PAT leur attribue une même adresse externe avec deux ports sources traduits distincts. Les correspondances inverses dirigent chaque réponse vers le bon client. Le NAT statique 1:1 réserve une adresse traduite par adresse interne. Le scénario de base ne comporte aucun service externe au-delà de R2. Étudiez ces relevés sur papier.

Utilisez ce relevé **FHRP** fictif pour le contrôle. Les deux passerelles existent uniquement sur papier.

| Observation | Avant la maintenance | Pendant la maintenance |
|---|---|---|
| Passerelle A | Active | Hors ligne |
| Passerelle B | En attente | Active |
| Passerelle du client | VIP partagée | Même VIP |
| Requête du client au service distant | Succès | Délai dépassé |

**Décision.** Les rôles ont basculé comme prévu, mais le service reste indisponible. Contrôlez la route en amont de B et le chemin retour. Gardez la VIP du client et répétez la requête après réparation.

______

### Distinguer l’installation d’une route du transfert (objectif 2.1)

Pour `192.0.2.0/24`, OSPF offre un coût de 30 et une AD de 110. RIP offre deux sauts et une AD de 120. Les deux sauts suivants sont joignables. Avec les valeurs Cisco par défaut, OSPF fournit la route installée car le préfixe est identique. Le coût et le nombre de sauts sont des mesures différentes.

La route statique par défaut d’AD 1 est aussi installée. Les paquets pour `192.0.2.40` prennent le /24 et ceux pour `203.0.113.7` prennent la route par défaut. Si OSPF retire sa route et que la route RIP reste valable, le /24 RIP est installé. Notez le préfixe, la source, le saut suivant et le résultat d’un test de service après le changement.

## Étapes suivantes

Poursuivez avec [Gestion de la bande passante et qualité de service (en anglais)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) ou revenez au [cours Network+](/network-plus-start/).

## Atelier progressif, étape 06 : routage

Étendez la [topologie commune du cours](/network-plus-start/#laboratoire-progressif-n10-009) dans une copie isolée du simulateur. Enregistrez l’état initial sous le nom `06-before`.

**Configurez et vérifiez :** Préparez un schéma, une configuration, une capture, un journal, un ticket ou un compte rendu de test. Couvrez le préfixe le plus long, la source, les métriques, les routes statiques et par défaut, le coût OSPF, NAT, PAT, FHRP, les VIP et les sous-interfaces. Associez chaque décision à R1, R2, SW1, SW2, AP1, SRV1 ou à un terminal. Notez le résultat attendu et le résultat observé.

### Introduire une panne et rétablir le service

Ajoutez une route plus spécifique vers un saut suivant incorrect. Conservez le relevé de route et la trace, puis supprimez la route.

### Document à remettre et critère de réussite

Remettez **`06-routing-technologies-concepts.md`** avec l’objectif, les nœuds touchés, le risque, le retour arrière et les preuves de l’état initial, de la panne, du rétablissement et du nettoyage.

**Réussite :** Le compte rendu couvre chaque thème, étaye le diagnostic et confirme la remise en service et le nettoyage.

[Étape précédente](/network-plus/network-services-connectivity-options-architecture/) | [Étape suivante (en anglais)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Procédure reproductible et exemple rempli

Utilisez les sous-interfaces et les routes du cours. Configurez OSPF sur R1 avec `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` et `network 10.255.0.0 0.0.0.3 area 0`. Sur R2, ajoutez `network 10.255.0.0 0.0.0.3 area 0` et `network 198.51.100.1 0.0.0.0 area 0`. Vérifiez avec `show ip ospf neighbor` et `show ip route ospf`. Le voisin doit afficher `FULL` et R1 doit apprendre `198.51.100.1/32`. Testez le plus long préfixe avec `show ip route <destination>`. Configurez NAT/PAT uniquement sur R2, après avoir défini les interfaces interne et externe. Utilisez le relevé FHRP fourni, car cette topologie n’a qu’une seule passerelle interne.

### Référence de l’examen {#primary-reference}

Comparez vos preuves à l’objectif 2.1. Distinguez les observations FHRP du relevé fourni des mesures de votre simulateur.

- [Objectifs en vigueur du N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
