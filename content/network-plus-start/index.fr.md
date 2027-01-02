---
title: "Cours CompTIA Network+ N10-009 et travaux pratiques de dépannage"
date: 2023-07-28
toc: true
draft: false
description: "Préparez le dépannage N10-009 avec des ateliers progressifs, un examen final à trois pannes, des traces fournies et un exercice sur le trajet retour IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Réseaux", "Cours de certification"]
tags: ["CompTIA Network+", "N10-009", "laboratoire réseau", "concepts réseau", "mise en œuvre réseau", "exploitation réseau", "sécurité réseau", "dépannage réseau", "préparation à l'examen"]
course_landing: true
course_keywords: ["dépannage réseau"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Illustration de dessin animé d'une personne tenant un badge de certification Network+, entourée d'équipements réseau et de câbles, représentant le cours de maîtrise Network+."
coverCaption: "Propulsez votre carrière réseau"
---

**L'examen N10-009 comporte cinq domaines.** Consultez les objectifs officiels pour vérifier chaque thème avant de programmer votre examen. Ce cours est un guide d'étude, pas un substitut à une pratique de configuration encadrée.

| Domaine | Poids | Axe d'étude |
|---|---:|---|
| **Concepts réseau** | 23 % | Protocoles, adressage, ports et architecture |
| **Mise en œuvre réseau** | 20 % | Routage, commutation, sans-fil et installation physique |
| **Exploitation réseau** | 19 % | Surveillance, documentation, services et récupération |
| **Sécurité réseau** | 14 % | Accès, segmentation, durcissement et menaces |
| **Dépannage réseau** | 24 % | Méthode, isolation des pannes, outils et preuves |

## Ressources

Consultez le document [Objectifs officiels N10-009 (PDF v6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652) pour les intitulés actuels des sujets. Le lien AzureEdge ci-dessous mène à la version 4.0.

- [Conseils pour réussir les examens CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Examen de pratique Network+](/network-plus-practice-test/)
- [Objectifs officiels de l'examen Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Vidéos Network Plus de Professor Messer](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Ressources d'apprentissage complémentaires](/recommendations/learning_resources/)

## Domaine 1 : Concepts réseau (23 %)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Un graphique informatif présentant des nœuds réseau interconnectés et illustrant les couches du modèle OSI et leurs fonctions. Chaque couche est codée par couleur et étiquetée, ce qui forme un guide visuel pour comprendre les couches et leurs interactions." caption="Parcourir les couches réseau : un guide visuel des fondamentaux du modèle OSI." >}}

### [suivi des paquets OSI et réseaux virtuels](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#introduction-aux-fondamentaux-des-réseaux}

- Introduction à l'importance des fondamentaux des réseaux
- Panorama du modèle OSI et des concepts d'encapsulation
- Exploration des topologies réseau et de leurs caractéristiques
- Explication détaillée des sept couches du modèle OSI
- Fonctions, protocoles et exemples associés à chaque couche
- Mise en avant du rôle de l'encapsulation dans la transmission des données
- Exploration de diverses topologies réseau : bus, étoile, anneau, maillé et hybride
- Avantages, inconvénients et cas d'usage de chaque topologie
- Analyse de l'impact de la topologie sur les performances du réseau et la tolérance aux pannes
- Comparaison des réseaux LAN, WAN, MAN, PAN et WLAN
- Compréhension de la portée et des cas d'usage typiques de chaque type de réseau
- Distinction entre les réseaux client-serveur et pair à pair
- Suivre ICMP et HTTP sur un routeur, vérifier le rétablissement de la liaison et comparer des architectures réseau modernes

[Repérer une mauvaise affectation VLAN](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Vérifier ce que protège un tunnel GRE (objectifs 1.4 et 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Câbles, connecteurs et adressage IP (en anglais)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#câbles-connecteurs-et-adressage-ip}

- Panorama des différents types de câbles et de leur usage approprié
- Explication des connecteurs, des normes de terminaison et des types de fibre
- Configuration de sous-réseaux et compréhension des schémas d'adressage IP

### [Ports, protocoles et services réseau (en anglais)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#ports-protocoles-et-services-réseau}

- Explication des ports et protocoles courants et de leurs applications
- Présentation des alternatives chiffrées pour les communications sécurisées
- Compréhension des types de protocoles IP et de la différence entre connecté et sans connexion

### [Services réseau, DHCP, DNS et heure sécurisée](/network-plus/network-services-connectivity-options-architecture/) {#services-réseau-options-de-connectivité-et-architecture}

- Exploration des services DHCP, DNS et NTP et de leurs fonctionnalités
- [Comparer les traces du client, du relais et du serveur lors d’un échec d’attribution DHCP](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Vérifier l’actualité, le décalage et l’authentification d’un échantillon horaire](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Vérifier DNSSEC sur une connexion chiffrée](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Diagnostiquer une réponse DNS négative en cache](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Compréhension de l'architecture réseau de base en entreprise et en centre de données
- Synthèse des concepts cloud et des options de connectivité
- Explication des différents types de connexion dans les réseaux de stockage
- Présentation des technologies Fibre Channel, FCoE et iSCSI

### [Informatique cloud et concepts d'infrastructure (en anglais)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#informatique-cloud-et-concepts-d}

- Compréhension des modèles de déploiement : public, privé, hybride et communautaire
- Explication des modèles de service : SaaS, IaaS, PaaS et DaaS
- Introduction à l'infrastructure as code et à son importance dans l'automatisation
- Exploration des implications de sécurité dans le cloud et le multi-tenant
- Compréhension des concepts d'élasticité et d'évolutivité dans les réseaux
- Mise en avant de l'importance des mesures de sécurité réseau


## Domaine 2 : Mise en œuvre réseau (20 %)

{{< figure src="network-devices-management.webp" alt="Une image montrant un technicien réseau qui gère un panneau de contrôle avec divers équipements réseau, comme des routeurs, des commutateurs et des points d'accès. Le technicien connecte des câbles, configure des paramètres et optimise les performances du réseau. Les équipements sont étiquetés et codés par couleur pour plus de clarté." caption="Maîtriser le réseau : gestion efficace des équipements réseau." >}}

### [Introduction aux équipements réseau (en anglais)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#introduction-aux-équipements-réseau}

- Panorama des équipements réseau et de leurs rôles
- Explication des commutateurs de couche 2, des routeurs, des concentrateurs, des points d'accès, etc.
- Comparaison des différents équipements réseau et de leurs fonctionnalités

### [Technologies et concepts de routage](/network-plus/routing-technologies-concepts/)

- [Vérifier le délai de la file de sortie](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Compréhension des protocoles de routage dynamique : RIP, OSPF, EIGRP, BGP
- Explication des protocoles de routage à état de liens, à vecteur de distance et hybrides
- Configuration et usage du routage statique et des routes par défaut

### [Files QoS, mise en forme et contrôle de débit (en anglais)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#gestion-de-la-bande-passante-et-qos}

- [Calculer la file créée par une rafale et choisir comment limiter le débit (en anglais)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Introduction à la gestion de la bande passante et à la mise en forme du trafic
- Explication des principes et techniques de qualité de service (QoS)
- Mise en œuvre de la QoS pour prioriser le trafic réseau

### [Fonctions et configurations de commutation Ethernet (en anglais)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#fonctions-et-configurations-de-commutation-ethernet}

- Configuration et déploiement des VLAN et des VLAN vocaux
- Explication des configurations de port, de l'étiquetage et de l'agrégation de liens
- Mise en œuvre de la sécurité des ports, de la mise en miroir et des trames jumbo

### [Associations ARP et vérification des conflits IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#protocole-de-résolution-d}

- Compréhension d'ARP et de son rôle dans la résolution des adresses IP en adresses MAC
- Explication du protocole de découverte de voisins (NDP) dans les réseaux IPv6
- Dépannage des problèmes courants liés à ARP et à NDP

[Comparer les associations ARP en DHCP et en adressage statique](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Vérifier le rétablissement après un conflit d’adresses IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Normes et technologies sans fil](/network-plus/network-plus-course-wireless-standards-technologies/)

- Exploration des différentes normes 802.11 : a, b, g, n, ac, ax
- Fréquences, portée et agrégation de canaux dans les réseaux sans fil
- Panorama des types d'antennes, des normes de chiffrement et des configurations SSID

### [Technologies cellulaires et communication sans fil (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#technologies-cellulaires-et-communication-sans-fil}

- Compréhension des technologies cellulaires : CDMA, GSM, LTE, 3G, 4G, 5G
- Exploration des concepts MIMO et MU-MIMO en communication sans fil
- Analyse des avancées et des implications des réseaux cellulaires


## Domaine 3 : Exploitation réseau (19 %)

{{< figure src="network-performance-monitoring.webp" alt="Une image montrant un centre d'exploitation réseau (NOC) avec plusieurs écrans affichant des métriques de performance en temps réel, des journaux et des données de capteurs environnementaux. Des techniciens surveillent et gèrent les performances du réseau et traitent les problèmes. Le NOC est bien organisé et équipé d'outils de surveillance avancés." caption="Optimiser les performances du réseau : au cœur du centre d'exploitation réseau (NOC)." >}}

### [Surveillance et gestion des performances (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#surveillance-et-gestion-des-performances}
- Introduction aux métriques de performance et aux capteurs
- Compréhension des métriques de performance des équipements et des châssis
- Surveillance de la température, de l'utilisation du processeur et de la mémoire
- Métriques réseau : bande passante, latence et gigue
- Panorama de SNMP (protocole simple de gestion de réseau)
- Utilisation des traps, des OID et des MIB pour la surveillance

### [Journaux réseau et journalisation (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#journaux-réseau-et-journalisation}
- Importance des journaux des équipements réseau
- Revue des journaux et sa portée
- Types de journaux : journaux de trafic, journaux d'audit, syslog
- Niveaux de journalisation et niveaux de gravité
- Statistiques et états des interfaces, et leur interprétation
- Surveillance des erreurs et des alertes d'interface

### [Facteurs environnementaux et capteurs (en anglais)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#facteurs-environnementaux-et-capteurs}
- Surveillance des facteurs environnementaux : température, humidité, électricité
- Importance de la surveillance des inondations et de leur impact sur le réseau
- Références de base et leur importance dans la surveillance réseau
- Panorama des données NetFlow pour l'analyse réseau
- Suivi des temps de disponibilité et d'indisponibilité du réseau

### [Plans, procédures et politiques (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#plans-procédures-et-politiques}
- Introduction aux plans et procédures dans l'exploitation réseau
- Gestion des changements et son rôle dans la stabilité du réseau
- Plan de réponse aux incidents, plan de reprise après sinistre et plan de continuité des activités
- Cycle de vie des systèmes et son impact sur l'exploitation réseau
- Procédures d'exploitation standard (SOP) pour la gestion du réseau

### [Schémas et dossiers réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#documentation-et-politiques}
- Importance des documents et politiques organisationnels
- Panorama de la documentation courante : schémas réseau, schémas de câblage
- Rapports d'étude de site et rapports d'audit et d'évaluation
- Configurations de référence et leur rôle dans la gestion du réseau
- Compréhension des accords courants : NDA, SLA, MOU

### [Disponibilité et résilience du réseau (en anglais)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#disponibilité-et-résilience-du-réseau}
- Explication des concepts de haute disponibilité (HA) et de reprise après sinistre (DR)
- Répartition de charge et son rôle dans la disponibilité du réseau
- Chemins multiples et agrégation de cartes réseau pour la redondance
- Matériel redondant et clusters pour améliorer la résilience du réseau
- Prise en charge des installations et des infrastructures pour la disponibilité du réseau

### [Sauvegarde et restauration (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#sauvegarde-et-restauration}
- Importance de la sauvegarde et de la restauration des équipements réseau
- Sauvegarde et restauration de l'état et de la configuration des équipements
- Compréhension des différents sites de reprise : froid, tiède, chaud et cloud
- Mise en œuvre de mécanismes de redondance et de haute disponibilité (HA)
- MTTR, MTBF, RTO et RPO dans l'exploitation réseau

## Domaine 4 : Sécurité réseau (14 %)

{{< figure src="network-security-administration.webp" alt="Une image illustrant un administrateur réseau qui configure un pare-feu réseau, met en œuvre des listes de contrôle d'accès (ACL) et gère les correctifs et les mises à jour de micrologiciels sur les équipements réseau. L'administrateur travaille avec diligence pour renforcer la sécurité du réseau et se protéger contre les vulnérabilités." caption="Renforcer la sécurité du réseau : la vigilance de l'administrateur en action." >}}

### [Techniques de durcissement réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#techniques-de-durcissement-réseau}
- Introduction au durcissement réseau
- Bonnes pratiques de durcissement réseau
- Sécurisation de SNMP (protocole simple de gestion de réseau)
- Mise en œuvre de la protection contre les annonces de routeur (RA Guard)
- Configuration de la sécurité des ports et de l'inspection ARP dynamique
- Limitation du débit du plan de contrôle et VLAN privés

### [Sécurité physique et son importance (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#sécurité-physique-et-son-importance}
- Compréhension de l'importance de la sécurité physique
- Mise en œuvre des bonnes pratiques de sécurité physique
- Sécurisation des ports de commutation et désactivation des services inutiles
- Changement des mots de passe par défaut et application de la complexité des mots de passe
- Mise en œuvre de l'inspection DHCP (DHCP snooping) et changement du VLAN par défaut

### [Gestion des correctifs et des micrologiciels (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#gestion-des-correctifs-et-des-micrologiciels}
- Importance de la gestion des correctifs et des micrologiciels dans la sécurité réseau
- Bonnes pratiques de gestion des correctifs et des mises à jour de micrologiciels
- Configuration des listes de contrôle d'accès et de l'accès basé sur les rôles
- Compréhension des règles de pare-feu et du refus implicite ou explicite
- Considérations et bonnes pratiques de sécurité sans fil

### [Sécurité sans fil et accès IoT](/network-plus/network-plus-course-wireless-security-iot-access/) {#sécurité-sans-fil-et-accès-iot}
- Mise en œuvre du filtrage MAC et d'un emplacement d'antenne approprié
- Réglage des niveaux de puissance adaptés aux réseaux sans fil
- Configuration de l'isolement des clients sans fil et de l'isolement du réseau invité
- Compréhension des clés pré-partagées (PSK) et d'EAP (protocole d'authentification extensible)
- Exploration du géorepérage et du portail captif pour renforcer la sécurité sans fil
- Considérations sur l'accès IoT et la sécurisation des appareils IoT

### [Méthodes de détection et de prévention (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#méthodes-de-détection-et-de-prévention}
- Exploration des différentes méthodes de détection pour la sécurité réseau
- Mise en œuvre de la détection par caméra et de la détection de mouvement
- Utilisation d'étiquettes d'actif et de mécanismes de détection d'altération
- Formation des employés et son rôle dans la prévention
- Mise en œuvre de matériel de contrôle d'accès comme les lecteurs de badges et la biométrie
- Importance du verrouillage des baies, des armoires et des sas de contrôle d'accès

### [Mise au rebut et assainissement des actifs (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#mise-au-rebut-et-assainissement-des-actifs}
- Bonnes pratiques de mise au rebut des actifs en sécurité réseau
- Réalisation d'une réinitialisation d'usine et effacement des configurations
- Assainissement des appareils avant mise au rebut pour garantir la sécurité des données
- Méthodes appropriées pour mettre au rebut les actifs réseau en toute sécurité


## Domaine 5 : Dépannage réseau (24 %)

{{< figure src="network-troubleshooting-technician.webp" alt="Une image montrant un technicien réseau qui utilise des outils de diagnostic, comme un testeur de câble et un ordinateur portable avec des outils logiciels réseau, pour diagnostiquer et résoudre des problèmes de connectivité réseau. Le technicien est entouré d'une baie réseau et de câbles." caption="Le dépannage réseau en action : un technicien résout des problèmes de connectivité." >}}

### [Méthodologie de dépannage réseau](/network-plus/network-troubleshooting-methodology/)

- Introduction au dépannage réseau
- Identifier le problème : collecter des informations, interroger les utilisateurs et déterminer les symptômes
- Établir une théorie de cause probable : envisager plusieurs approches et utiliser le modèle OSI
- Tester la théorie pour déterminer la cause : confirmer ou rétablir les théories
- Établir un plan d'action : résoudre le problème et identifier les effets potentiels
- Mettre en œuvre la solution ou escalader : corriger le problème ou escalader si nécessaire
- Vérifier le fonctionnement complet du système : s'assurer que le problème est résolu et appliquer des mesures préventives
- Documenter les constats, les actions, les résultats et les enseignements tirés. Vérifiez que l’utilisateur termine sa tâche initiale avant de clore le ticket.
- [Préparer une correction et un retour arrière](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Dépannage des problèmes de connectivité des câbles (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#dépannage-des-problèmes-de-connectivité-des-câbles}
- Considérations courantes sur les câbles : débit, vitesse et distance
- Compréhension des câbles blindés et non blindés, des câbles plénum et des câbles pour montée en gaine
- Exploration des applications de câblage : câbles rollover et console, câbles croisés et alimentation par Ethernet
- Dépannage des problèmes de câbles courants : affaiblissement, interférences, brochage incorrect, ports défectueux, circuit ouvert ou court-circuit, etc.
- Outils essentiels pour le dépannage des câbles : pince à sertir, outil punchdown, générateur de tonalité, testeur de câble, etc.

### [Outils réseau, rétablissement et voisins de liaison](/network-plus/network-plus-course-network-software-tools-commands/) {#outils-logiciels-et-commandes-réseau}
- Exploration des outils logiciels réseau essentiels : analyseur Wi-Fi, analyseur de protocoles, testeur de débit, etc.
- Compréhension des outils en ligne de commande : ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert, etc.
- Commandes de base des plateformes réseau pour le dépannage : `show interface`, `show config`, `show route`, etc. Vérifiez la syntaxe du système d’exploitation de l’équipement avant d’exécuter la commande.
- Considérations lors de l'utilisation des outils et commandes réseau : revue de la configuration des équipements, tables de routage, etc.
[Vérifier quel commutateur est connecté à la liaison montante](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Dépannage des problèmes réseau généraux (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#dépannage-des-problèmes-réseau-généraux}
- Problèmes réseau courants : collisions, tempêtes de diffusion, adresses MAC et IP en double, routage asymétrique, etc.
- Techniques de dépannage pour des problèmes précis : boucles de commutation, boucles de routage, problèmes de serveur DHCP, etc.
- Considérations sur les performances réseau et références de base
- Traitement des problèmes liés à la sécurité : paramètres de pare-feu, services, ports et adresses bloqués, etc.
- Exploration des défis liés à DNS, NTP, BYOD et aux fonctionnalités sous licence

## Laboratoire progressif N10-009

Utilisez **Cisco Packet Tracer**, la dernière version stable non bêta proposée par Cisco Networking Academy. La référence n'utilise que les équipements intégrés de Packet Tracer. Aucun téléchargement d'image IOS n'est nécessaire. Gardez le projet isolé des réseaux de production.

**Prérequis :** un ordinateur pris en charge par la version actuelle de Packet Tracer, un compte gratuit Cisco Networking Academy et l'autorisation d'installer des logiciels et d'enregistrer des fichiers de projet.

**Temps :** prévoyez 20 à 30 heures pour les 29 points de contrôle et 3 heures pour l'épreuve finale pratique.

### Topologie

```text
Nuage Internet
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                  AP2 )) IOT1
```

- **R1** route les VLAN du campus et se connecte à R2 via `10.255.0.0/30`.
- **R2** représente le bord du WAN. Son interface loopback `198.51.100.1/32` représente une cible de test externe.
- **SW1** et **SW2** utilisent deux liaisons pour les travaux ultérieurs sur les VLAN, l'arbre couvrant et l'agrégation.
- **AP1** diffuse le SSID du personnel sur le VLAN 10. **AP2** diffuse le SSID IoT sur le VLAN 40.
- **PC-A**, **PC-B**, **LAP1** et **IOT1** fournissent les points de terminaison de test.
- **SRV1** se connecte à SW2 sur le VLAN 30 avec `10.10.30.10/24`. Il fournit les services Packet Tracer pris en charge au fur et à mesure que les leçons les ajoutent.

### Plan d'adressage

| Segment | Préfixe IPv4 | Préfixe de documentation IPv6 | Passerelle |
|---|---|---|---|
| **VLAN 10 Utilisateurs** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` et `::1` |
| **VLAN 20 Voix** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` et `::1` |
| **VLAN 30 Serveurs** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` et `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` et `::1` |
| **VLAN 99 Gestion** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` et `::1` |
| **R1 vers R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

Le bloc `2001:db8::/32` est réservé à la documentation. Le laboratoire l'utilise pour éviter les collisions avec de vraies affectations IPv6.

La configuration de référence vérifie la connectivité IPv4 jusqu’à R2. Configurez son adresse IPv6 de transit réservée dans cet [exercice sur le chemin de retour IPv6 (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53) facultatif, sur une copie distincte du projet.

### Obtenir Packet Tracer légalement

1. Créez un compte Cisco Networking Academy ou utilisez-en un existant.
2. Inscrivez-vous au cours gratuit [Cours d’initiation à Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000) de Cisco.
3. Téléchargez l'installateur stable non bêta le plus récent depuis le cours. N'utilisez ni miroir, ni installateur partagé, ni image IOS tierce.
4. Installez le paquet pour votre système d'exploitation, acceptez la licence de Cisco et connectez-vous.
5. Ouvrez **Help > About**. Notez la version dans `00-environment.md`.

### Inventaire des équipements

Ajoutez ces équipements intégrés :

| Nom dans le laboratoire | Équipement Packet Tracer | Quantité |
|---|---|---:|
| **R1, R2** | Routeur 2911 | 2 |
| **SW1, SW2** | Commutateur 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Tout appareil terminal IoT sans fil | 1 |

### Plan exact des ports

| Port de l'équipement | Port connecté | Rôle |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Transit routé |
| **R1 G0/1** | SW1 G0/1 | Liaison trunk 802.1Q du campus |
| **SW1 G0/2** | SW2 G0/1 | Liaison trunk 802.1Q entre commutateurs |
| **SW1 F0/1** | PC-A F0 | Accès VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | Accès VLAN 30 |
| **SW2 F0/2** | PC-B F0 | Accès VLAN 10 |
| **SW2 F0/3** | AP1 port 0 | Accès personnel VLAN 10 |
| **SW2 F0/4** | AP2 port 0 | Accès IoT VLAN 40 |
| **LAP1 Wireless0** | Radio AP1 | Sans fil du personnel |
| **IOT1 wireless** | Radio AP2 | Sans fil IoT |

Utilisez des liaisons cuivre droites pour toutes les connexions filaires. Packet Tracer gère le croisement dépendant du support Ethernet sur ces modèles d'équipement.

### Configuration de référence du routeur

Entrez cette configuration sur R1 :

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Entrez cette configuration sur R2 :

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Configuration de référence des commutateurs

Entrez ce bloc commun sur les deux commutateurs :

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

Sur SW1, entrez :

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

Sur SW2, entrez :

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Configuration des points de terminaison

Utilisez **Desktop > IP Configuration** sur chaque point de terminaison :

| Point de terminaison | Adresse IPv4 | Masque | Passerelle | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Ouvrez l'onglet **Config** de chaque point d'accès. Donnez à AP1 le SSID `LAB-STAFF` et à AP2 le SSID `LAB-IOT`. Sélectionnez WPA2-PSK lorsqu'il est disponible. Créez une clé réservée au laboratoire et gardez-la hors des captures d'écran remises. Associez LAP1 à AP1 et IOT1 à AP2. Attribuez à LAP1 `10.10.10.30/24` et à IOT1 `10.10.40.30/24` avec les passerelles de leur VLAN.

### Vérification de la référence

Exécutez :

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Faits attendus :

- R1 G0/0 et G0/1 affichent `up/up`.
- R1 liste les routes connectées pour les cinq VLAN et pour `10.255.0.0/30`.
- SW1 et SW2 listent les VLAN 10, 20, 30, 40 et 99.
- Les liaisons trunk autorisent les cinq VLAN.
- PC-A atteint sa passerelle, SRV1 et la loopback de R2.
- La trace vers `198.51.100.1` traverse `10.10.10.1` et `10.255.0.2`.

Enregistrez le fichier sous `network-plus-n10-009-baseline.pkt`. Enregistrez ensuite une deuxième copie pour chaque point de contrôle. Ne modifiez pas le fichier de référence.

### Limites de Packet Tracer et voie des preuves fournies

Packet Tracer ne reproduit pas toutes les technologies du N10-009. Utilisez le travail en direct dans Packet Tracer uniquement lorsque l'équipement choisi prend en charge la commande ou le service. Pour le reste, utilisez les preuves d'exemple remplies de la leçon correspondante.

| Sujet | Voie du cours |
|---|---|
| **Cartographies de câbles, niveaux optiques, OTDR, budgets PoE** | Analysez les preuves de couche physique fournies. Ne prétendez pas à une mesure simulée. |
| **Température, humidité, eau, alimentation et NetFlow** | Analysez les échantillons et les seuils fournis au format CSV. |
| **LTE, 5G, études RF réelles** | Analysez les données radio et d'étude de site fournies. |
| **IAM cloud, facturation, connectivité directe** | Utilisez la conception papier locale et le jeu de politiques de routage fourni. Aucun compte cloud ni frais n'est requis. |
| **SNMPv3, NTS, PTP, syslog TLS, RADIUS avancé** | Utilisez les transcriptions de commandes et les échantillons d'événements fournis lorsque Packet Tracer omet la fonction. |
| **VRRP, répartiteurs de charge, clusters, alimentation, sites de reprise** | Utilisez l'enregistrement de domaine de défaillance fourni. N'exécutez que le basculement de liaison et de route dans Packet Tracer. |
| **Accès physique, caméras, badges, mise au rebut, défaillance de micrologiciel** | Utilisez des enregistrements fictifs. Ne traitez pas la suppression d'un projet comme un contrôle physique ni comme un assainissement de support. |

### Mise en place de la référence

1. Construisez l'inventaire exact des équipements et le plan des ports.
2. Appliquez les configurations des routeurs et des commutateurs.
3. Appliquez les paramètres des points de terminaison et du sans-fil.
4. Exécutez chaque commande de vérification de la référence.
5. Corrigez tout écart avant de commencer le point de contrôle 1.
6. Enregistrez la référence en lecture seule et exportez les configurations des équipements.

**Preuves attendues de la référence :** chaque point de terminaison atteint sa passerelle. PC-A atteint SRV1. R1 atteint R2 sur `10.255.0.2`. La table MAC des commutateurs liste chaque point de terminaison connecté sur le port d'accès attendu.

**Artefact de référence :** enregistrez `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` et les configurations exportées. Notez le nom et la version du simulateur.

### Règles des points de contrôle

Chaque leçon produit un artefact numéroté. Chaque artefact doit inclure :

- **Journal des changements** avec l'objectif, les équipements concernés, le risque et l'étape de retour arrière
- **Preuves avant** issues d'une commande, d'une capture, d'un schéma, d'un compteur ou d'un enregistrement
- **Preuves de la panne** issues de la panne contrôlée assignée
- **Preuves de récupération** après la suppression de la panne
- **Déclaration de nettoyage** nommant l'instantané restauré ou le changement approuvé conservé

Un point de contrôle est validé lorsque les preuves attendues correspondent, la panne est diagnostiquée à partir des preuves, le service revient après le nettoyage et l'artefact nommé existe.

## Épreuve finale pratique

Partez d'une copie de `network-plus-n10-009-baseline.pkt`. Utilisez ces trois pannes fixes pour qu'un apprenant n'ait pas besoin d'un partenaire :

1. Sur SW2, entrez `interface g0/1` et `switchport trunk allowed vlan 10,20,40,99`.
2. Sur PC-A, ouvrez **Desktop > IP Configuration** et remplacez la passerelle par défaut par `10.10.10.254`.
3. Sur R2, supprimez `ip route 10.10.0.0 255.255.0.0 10.255.0.1` et ajoutez `ip route 10.10.0.0 255.255.0.0 Null0`.

Appliquez une panne à la fois sans lire les étapes de réparation ci-dessous. Enregistrez chaque copie défaillante. Diagnostiquez-la et réparez-la avec la méthode du cours.

1. Ouvrez un ticket et notez le périmètre, les utilisateurs concernés, les limites de sécurité et l'heure de début.
2. Dessinez le chemin attendu des paquets.
3. Collectez les preuves sur les interfaces, les VLAN, les routes, les adresses, la résolution de noms et les services.
4. Classez au moins deux théories. Testez d'abord la théorie la moins perturbatrice.
5. Réparez chaque cause confirmée au moyen d'un journal des changements écrit.
6. Vérifiez le trafic des utilisateurs, le trafic de gestion, les journaux, l'heure et la surveillance après la réparation.
7. Restaurez l'instantané propre et répétez les tests de connectivité de base.

**À remettre :** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` et `final-configs/`.

**Diagnostics attendus :** la panne 1 isole SRV1 alors que le trafic du VLAN 10 continue de traverser la liaison trunk. La panne 2 bloque PC-A au-delà de son sous-réseau local. La panne 3 laisse le trafic sortir de R1 mais rompt le chemin de retour depuis R2.

**Contrôle de la réparation :** rétablissez la liste autorisée de SW2 à `10,20,30,40,99`, la passerelle de PC-A à `10.10.10.1`, supprimez la route Null0 de R2 et restaurez `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Répétez les commandes de référence et comparez la sortie avec `00-connectivity.txt`.

**Critère de réussite :** identifiez les trois pannes, évitez les changements sans rapport, conservez les preuves avant et après, rétablissez chaque service requis, expliquez chaque chemin de paquets et revenez à l'état de référence exact.

### Épreuve finale pratique à partir des éléments fournis

Choisissez ce **parcours d’analyse des relevés** pour l’épreuve des trois pannes si vous ne disposez pas d’un simulateur ou d’une capture de paquets. Chaque ligne décrit un essai indépendant à partir de la configuration de référence sans panne. PC-A et PC-B utilisent le VLAN 10. SRV1 utilise le VLAN 30 et l’interface de bouclage appartient à R2. Appliquez les objectifs 2.1, 2.2, 5.1, 5.3 et 5.5. Pour chaque ligne, notez une panne probable, une autre hypothèse et une vérification avant de consulter les diagnostics attendus ci-dessus.

| Essai | Observations pendant la panne |
|---|---|
| **A** | PC-A atteint PC-B et sa propre passerelle, mais pas SRV1. La liaison trunk de SW1 autorise le VLAN 30. La liste des VLAN autorisés sur la liaison trunk de SW2 comprend les VLAN 10, 20, 40 et 99. Le port d’accès de SRV1 est actif dans le VLAN 30. |
| **B** | PC-A atteint PC-B et la passerelle de référence par leur adresse. La passerelle configurée sur PC-A diffère de celle de référence. Sur le segment local, les requêtes ARP concernant la passerelle configurée restent sans réponse. PC-A ne parvient pas à joindre SRV1 par son adresse, alors que PC-B y parvient. |
| **C** | PC-A atteint SRV1 et R1 atteint l’interface de bouclage de R2. R2 enregistre une requête d’écho en provenance de PC-A. Pour joindre PC-A, R2 sélectionne la route agrégée via `Null0`. PC-A ne reçoit aucune réponse. |

**Comparez les éléments recueillis.** A indique une restriction sur la liaison trunk, bien que le trafic du VLAN 10 emprunte cette même liaison. B indique une erreur de passerelle sur PC-A, bien que ce poste puisse joindre le bon routeur sur le segment local. C montre que la requête est arrivée à R2. La sélection de la route de retour entraîne le rejet de la réponse. On exclut donc l’absence de chemin aller pour cet essai.

**Vérifiez chaque réparation.** Pour A, vous devez retrouver le VLAN 30 dans les deux listes et réussir les tests de PC-A et PC-B vers SRV1. Pour B, la passerelle configurée doit correspondre à celle de référence et PC-A doit joindre SRV1 par son adresse. Pour C, R2 doit choisir l’interface de transit de R1 comme prochain saut vers PC-A et PC-A doit recevoir une réponse de l’interface de bouclage. Un test réussi par adresse confirme que la destination est joignable. Si l’accès au service par son nom échoue encore, testez séparément le DNS et le service.

**Remettez les relevés justificatifs.** Pour un essai sans export de capture, utilisez **`final-packet-evidence.txt`** à la place de **`final-captures.pcapng`**. Marquez chaque extrait `supplied` pour les données fournies ou `observed` pour vos propres observations. Consignez le point de collecte, le sens du trafic, le résultat et les limites de vos conclusions. Si vous utilisez uniquement les éléments fournis, dessinez la topologie et consignez les résultats et les configurations attendus après réparation. Pour réussir l’exercice, expliquez les trois pannes et précisez les contrôles prévus pour chaque réparation. Signalez le rétablissement du service et le nettoyage des instantanés comme non testés tant que vous n’avez pas observé les deux dans le simulateur.

## Périmètre actuel de l'examen

La liste officielle des objectifs N10-009 comporte cinq domaines : Concepts réseau à 23 %, Mise en œuvre réseau à 20 %, Exploitation réseau à 19 %, Sécurité réseau à 14 % et Dépannage réseau à 24 %. Consultez le document de l'organisme émetteur avant de réserver un examen.

- [Objectifs de l'examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs actuels de CompTIA Network+ N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Préfixe de documentation IPv6, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Couverture des objectifs numérotés de N10-009

Utilisez ce tableau avec le PDF de la version 6.0 dans la section « Périmètre actuel de l'examen ». Chaque lien mène à une leçon sur le thème numéroté. Consultez le PDF pour le détail des sous-thèmes et notez les exemples hors de portée du simulateur.

| Objectif | Leçons et thèmes traités |
|---|---|
| 1.1 Modèle de référence OSI | [Introduction aux fondamentaux des réseaux](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Équipements, applications et fonctions | [Introduction aux équipements réseau (en anglais)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Services réseau, options de connectivité et architecture](/network-plus/network-services-connectivity-options-architecture/), [Gestion de la bande passante et QoS (en anglais)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Concepts et connectivité du cloud | [Informatique cloud et concepts d'infrastructure (en anglais)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Services réseau, options de connectivité et architecture](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Ports, protocoles, services et types de trafic | [Ports, protocoles et services réseau (en anglais)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Supports de transmission et émetteurs-récepteurs | [Câbles, connecteurs et adressage IP (en anglais)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Dépannage des problèmes de connectivité des câbles (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologies, architectures et types de réseaux | [Introduction aux fondamentaux des réseaux](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Services réseau, options de connectivité et architecture](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 Adressage réseau IPv4 | [Câbles, connecteurs et adressage IP (en anglais)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Environnements réseau modernes | [Informatique cloud et concepts d'infrastructure (en anglais)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Services réseau, options de connectivité et architecture](/network-plus/network-services-connectivity-options-architecture/), [Techniques de durcissement réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Technologies de routage | [Technologies et concepts de routage](/network-plus/routing-technologies-concepts/) |
| 2.2 Technologies et fonctions de commutation | [Fonctions et configurations de commutation Ethernet (en anglais)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Équipements et technologies sans fil | [Normes et technologies sans fil](/network-plus/network-plus-course-wireless-standards-technologies/), [Sécurité sans fil et accès IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Installations physiques | [Facteurs environnementaux et capteurs (en anglais)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Sécurité physique et son importance (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Processus et procédures de l’organisation | [Plans, procédures et politiques (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Schémas et dossiers réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Gestion des correctifs et des micrologiciels (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Technologies de surveillance réseau | [Surveillance et gestion des performances (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Journaux réseau et journalisation (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Outils logiciels et commandes réseau](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Principes de reprise après sinistre | [Disponibilité et résilience du réseau (en anglais)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Sauvegarde et restauration (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 Services réseau IPv4 et IPv6 | [Services réseau, options de connectivité et architecture](/network-plus/network-services-connectivity-options-architecture/), [Protocole de résolution d'adresse (ARP) et protocole de découverte de voisins (NDP)](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Câbles, connecteurs et adressage IP (en anglais)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Méthodes d’accès et de gestion du réseau | [Techniques de durcissement réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Sécurité sans fil et accès IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Outils logiciels et commandes réseau](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Bases de la sécurité réseau | [Techniques de durcissement réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Sécurité physique et son importance (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Attaques réseau et conséquences | [Sécurité sans fil et accès IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Techniques de durcissement réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Dépannage des problèmes réseau généraux (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Fonctions de sécurité et défenses réseau | [Techniques de durcissement réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Gestion des correctifs et des micrologiciels (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Sécurité sans fil et accès IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Méthode de dépannage | [Méthodologie de dépannage réseau](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Problèmes de câblage et d’interfaces physiques | [Dépannage des problèmes de connectivité des câbles (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Outils logiciels et commandes réseau](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Problèmes de services réseau | [Services réseau, options de connectivité et architecture](/network-plus/network-services-connectivity-options-architecture/), [Dépannage des problèmes réseau généraux (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Problèmes de performances | [Surveillance et gestion des performances (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Dépannage des problèmes réseau généraux (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Outils ou protocoles adaptés | [Outils logiciels et commandes réseau](/network-plus/network-plus-course-network-software-tools-commands/), [Méthodologie de dépannage réseau](/network-plus/network-troubleshooting-methodology/) |

### Correspondances supplémentaires pour les sous-thèmes de la version 6.0

Consultez aussi ces leçons en vérifiant les points indiqués dans le document officiel de la version 6.0.

| Point de l’objectif | Leçons de référence |
|---|---|
| 3.2 Recopie de ports et versions de SNMP | [Fonctions et configurations de commutation Ethernet (en anglais)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Techniques de durcissement réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 VPN sans client, à tunnel fractionné ou intégral, bastions et gestion dans la bande ou hors bande | [Services réseau, options de connectivité et architecture](/network-plus/network-services-connectivity-options-architecture/), [Outils logiciels et commandes réseau](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Pots de miel et localisation des données | [Méthodes de détection et de prévention (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Schémas et dossiers réseau (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Saut de VLAN, fouille des poubelles et observation par-dessus l’épaule | [Méthodes de détection et de prévention (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Sécurité physique et son importance (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Itinérance sans fil | [Normes et technologies sans fil](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Générateur de tonalité et localisateur visuel de défauts | [Dépannage des problèmes de connectivité des câbles (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Portée de l’examen blanc

La banque Network+ en lien contient 68 questions. Les leçons et les tableaux de cette page couvrent davantage de thèmes. La banque seule ne démontre pas la couverture de chaque objectif N10-009. Prenez les objectifs officiels comme liste de contrôle et consignez un exemple résolu ou une décision de dépannage pour chaque thème coché comme étudié.
