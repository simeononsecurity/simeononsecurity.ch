---
title: "CompTIA Network+ N10-009 : sécurité sans fil et accès des appareils IoT"
date: 2023-07-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Étudiez WPA2, WPA3, PSK et 802.1X pour Network+ N10-009. Provoquez une panne contrôlée en labo et documentez le rétablissement."
genre: ["CompTIA Network+", "N10-009", "Réseaux informatiques", "Cours de certification"]
tags: ["CompTIA Network+", "N10-009", "sécurité sans fil", "laboratoire réseau", "dépannage réseau", "préparation à l’examen"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Illustration d’un cadenas protégeant une connexion au réseau sans fil."
coverCaption: "Sécuriser le Wi-Fi et limiter l’accès des objets connectés"
---

[Revenir au cours Network+](/network-plus-start)

Les réseaux sans fil relient des terminaux et des objets connectés (IoT). La **sécurité sans fil** dépend de la manière dont le réseau vérifie les identités, limite les accès et sépare ses usages. Cette leçon présente les protections du Wi-Fi et la gestion du droit d’accès des objets connectés.

## Mettre en place le filtrage MAC et placer les antennes

**Le filtrage MAC** autorise ou refuse les connexions selon une liste d’adresses. La liste sert à l’inventaire et à l’application de règles d’accès simples. Une adresse MAC observable reste falsifiable. Pour un réseau personnel, choisissez WPA3 ou WPA2 avec une phrase secrète robuste. Pour des utilisateurs gérés, utilisez une authentification d’entreprise. Placez les antennes en fonction de la couverture souhaitée et vérifiez les contrôles d’accès séparément. Voir la [Recommandations de sécurité de la Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Placez les antennes en fonction des obstacles et de la zone à couvrir. Mesurez le signal aux limites de cette zone et vérifiez l’authentification séparément.

## Régler la puissance d’émission

Une puissance trop élevée étend la couverture au-delà de la zone prévue et rend le réseau joignable depuis des endroits indésirables. Une puissance trop faible réduit la couverture et peut dégrader les connexions.

Effectuez une **étude de couverture sur place** avant de régler la puissance. Déterminez les zones à desservir, mesurez le signal et adaptez la puissance aux besoins de connexion et à la portée souhaitée.

## Isoler les clients Wi-Fi et le réseau invité

L’isolation des clients limite les communications directes entre appareils connectés au même point d’accès ou au même segment. Elle réduit certaines possibilités d’attaque entre clients. Vérifiez où elle s’applique, puis testez si les clients atteignent encore les passerelles communes ou d’autres segments.

Un réseau invité isolé offre un accès à Internet aux visiteurs tout en séparant les ressources internes. Vérifiez les services accessibles depuis ce réseau afin de limiter les visiteurs aux usages prévus.

## Comprendre les clés prépartagées et EAP

Une **clé prépartagée** (PSK) est un secret commun au point d’accès et aux appareils clients. Sur un réseau personnel, les utilisateurs saisissent souvent la même phrase secrète. **EAP** est le protocole d’authentification extensible qui accueille différentes méthodes de vérification des identités.

EAP fournit un cadre pour des méthodes comme EAP-TLS, EAP-TTLS et PEAP. Une méthode adaptée et bien configurée aide à vérifier les identités et à protéger les informations d’authentification.

## Appliquer des limites géographiques et utiliser un portail captif

Le géorepérage définit une frontière virtuelle et restreint les accès d’après la position des appareils. Il sert lorsque la politique prévoit une zone physique précise dans laquelle les appareils sont autorisés à se connecter.

Un portail captif affiche une page de connexion, de paiement ou d’acceptation des conditions avant d’autoriser un accès plus large. L’acceptation des conditions laisse l’identité de l’utilisateur sans vérification. Associez le portail à une authentification Wi-Fi adaptée, à la segmentation du réseau et à des restrictions pour les visiteurs.

## Protéger les objets connectés et limiter leur accès

Les objets connectés ont souvent des ressources limitées et peu de protections intégrées. Limitez leur accès au réseau aux échanges nécessaires à leur fonction.

Appliquez ces mesures aux appareils IoT :

1. **Identifiants uniques** : attribuez à chaque appareil son propre nom d’utilisateur et son propre mot de passe.
2. **Mises à jour du micrologiciel** : installez régulièrement les mises à jour pour corriger les vulnérabilités.
3. **Segmentation du réseau** : séparez les appareils IoT des services critiques pour réduire les conséquences d’un incident.
4. **Règles de pare-feu** : limitez les flux entrants et sortants aux communications requises par chaque appareil.

Ces mesures limitent les accès aux appareils IoT et les possibilités de propagation vers les autres segments.

______

Vérifiez ensemble le **filtrage MAC**, la puissance d’émission, l’isolation des clients et des visiteurs, ainsi que l’usage de PSK et d’EAP. Tenez compte des besoins réels de sécurité lorsque vous déployez un portail captif ou des restrictions géographiques. Respectez les **règles locales** applicables, dont celles de la **Federal Communications Commission (FCC)** aux États-Unis.

Réexaminez régulièrement les réglages du Wi-Fi et des objets connectés. Adaptez les appareils et les politiques quand la technologie ou les exigences évoluent.

## Références

- [NIST SP 800-48 rév. 1 (retirée, référence historique)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [Examen de certification CompTIA Network+](https://www.comptia.org/certifications/network)

## Objectifs d’examen sur les menaces Wi-Fi et le contrôle des accès

Un faux jumeau imite un réseau sans fil de confiance pour attirer des clients. Un point d’accès non autorisé est connecté à l’environnement géré ou fonctionne à proximité. Un réseau invité sépare les visiteurs des ressources du personnel. Le portail captif organise les étapes d’accès. Prévoyez le chiffrement et la vérification des identités séparément. Définissez comment inscrire les appareils personnels (BYOD), quels accès leur donner et comment les retirer. Limitez les routes et les services des appareils IoT à ce qu’exige leur fonction.

Reconnaissez les attaques courantes à leurs effets. Une saturation de la table MAC d’un commutateur modifie son comportement de transfert. Une falsification ARP établit une correspondance erronée entre les couches 3 et 2. Une falsification DNS produit un résultat de résolution altéré. L’ingénierie sociale incite une personne à divulguer un identifiant ou à approuver une connexion. Rapprochez les traces du commutateur, de DHCP, d’ARP, de DNS, de l’authentification et du contrôleur Wi-Fi avant d’attribuer une cause. La segmentation, l’accès authentifié, l’administration protégée et les alertes réduisent l’exposition. Associez à chaque mesure un test et une personne responsable.

### Classer les signalements selon leur impact (objectif 4.2)

Choisissez une réaction pour chaque signalement fictif. Traitez chaque cause supposée comme une hypothèse tant que les indices ne concordent pas.

| Signalement | Impact et première vérification défensive |
|---|---|
| Le service cesse de répondre pendant un pic de requêtes. | Un **déni de service (DoS)** réduit la disponibilité. Une attaque distribuée (DDoS) fait intervenir plusieurs sources. Comparez le trafic en amont, la charge du serveur et la demande attendue avant de conclure à une attaque. |
| Après la connexion au Wi-Fi, plusieurs personnes signalent un avertissement de certificat inattendu. | Une **attaque par interposition** menace la confidentialité ou l’intégrité lorsqu’un intermédiaire observe ou modifie les échanges. Interrompez les sessions touchées. Vérifiez le certificat attendu, l’inventaire des points d’accès gérés et les changements de proxy autorisés. |
| Un résolveur renvoie une adresse inattendue à plusieurs clients. | La **falsification DNS** fournit une réponse erronée. L’**empoisonnement du cache** conserve une donnée fausse qui touche les requêtes suivantes. Comparez les enregistrements issus de sources faisant autorité et approuvées, leurs durées de vie (TTL) et les journaux du résolveur. |
| Un terminal déclenche une alerte après un message de connexion trompeur. | L’**hameçonnage** pousse une personne à divulguer des informations ou à approuver une action. Un **logiciel malveillant** exécute des actions nuisibles. Conservez le message et les traces du terminal, appliquez la procédure de confinement et cherchez les mêmes symptômes sur d’autres appareils. |
| Un visiteur suit un employé à travers une porte contrôlée sans présenter son badge. | Le **passage dans le sillage d’une autre personne** contourne le contrôle individuel. Signalez l’événement au service de sécurité et conservez les traces d’accès. |

### Distinguer deux pannes d’attribution d’adresse (objectif 4.2)

Un **serveur DHCP non autorisé** distribue des baux hors de la gestion prévue. Un client peut obtenir une adresse utilisable mais recevoir une passerelle ou un résolveur inattendu. Comparez l’origine et les options du bail avec l’inventaire DHCP autorisé. Conservez le bail comme preuve et signalez l’écart. Si la plage d’adresses est épuisée, le serveur légitime n’a plus d’adresse à proposer aux nouveaux clients. Vérifiez le nombre d’adresses disponibles avant d’attribuer la panne à un service non autorisé.

### Repérer une erreur dans l’hypothèse de transfert (objectif 4.2)

En cas de **saturation de la table MAC**, le commutateur peut cesser d’apprendre de nouvelles destinations. Les trames à destination unicast inconnue atteignent alors d’autres ports du même VLAN selon la configuration. L’**empoisonnement ARP** laisse, lui, une correspondance de voisinage incorrecte sur un hôte. Comparez les événements d’apprentissage du commutateur à l’entrée de passerelle sur l’hôte concerné. Une mauvaise correspondance peut détourner les trames ou interrompre la connexion. Vérifiez les traces des basculements autorisés avant de signaler le cas.

## Pour continuer

Passez aux [méthodes de détection et de prévention (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) ou revenez au [cours Network+](/network-plus-start/).

## Étape 10 du laboratoire progressif : sécurité sans fil

Cette étape prolonge la [topologie commune du cours](/network-plus-start/#laboratoire-progressif-n10-009). Travaillez dans une copie isolée du simulateur. Enregistrez l’état initial sous `10-before`.

**Construire et vérifier :** produisez un schéma, une configuration, une capture, un journal, un ticket ou une fiche de test couvrant WPA2, WPA3, PSK, 802.1X, les certificats EAP, les trames protégées, la segmentation des visiteurs et de l’IoT, l’isolation et la rotation des clés. Reliez chaque choix à R1, R2, SW1, SW2, AP1, SRV1 ou à un terminal de la topologie commune. Notez le résultat attendu et le résultat observé.

### Provoquer la panne et rétablir le service

Placez IOT1 sur le VLAN du personnel ou utilisez une clé de test faible. Rétablissez la segmentation et retirez la clé de test.

### Livrable et critère de réussite

Remettez **`10-network-plus-course-wireless-security-iot-access.md`**. Indiquez l’objectif, les nœuds touchés, le risque et le retour arrière, puis joignez les preuves de l’état initial, de la panne, du rétablissement et du nettoyage.

**Réussite :** le livrable couvre tous les sujets demandés, étaye le diagnostic, démontre le rétablissement du service requis et confirme le nettoyage.

[Étape précédente](/network-plus/network-plus-course-wireless-standards-technologies/) | [Étape suivante (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Parcours reproductible et exemple rempli

Utilisez AP1 et AP2 pour segmenter les accès avec WPA2-PSK. Testez la liaison de LAP1 à SRV1 et celle de IOT1 au service DNS requis. Bloquez les autres destinations IoT à l’aide d’une ACL sur R1. Consignez un flux autorisé et un flux refusé. Les points d’accès intégrés de Packet Tracer ne reproduisent pas une chaîne de certificats EAP d’entreprise complète. Utilisez l’exemple de résultat attendu : `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Identifiez cet exemple comme une trace fournie.

### Source principale

- [Objectifs de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs N10-009 en vigueur, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
