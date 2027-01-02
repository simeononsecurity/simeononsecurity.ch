---
title: "CompTIA Network+ N10-009 : DHCP, diagnostic DNS et heure sécurisée"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnostiquez les échecs DHCP et les réponses DNS négatives en cache. Vérifiez DNSSEC et les sources de temps avec NTS."
genre: ["CompTIA Network+", "N10-009", "Réseaux informatiques", "Cours de certification"]
tags: ["CompTIA Network+", "N10-009", "Services réseau", "laboratoire réseau", "dépannage réseau", "préparation à l’examen"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Illustration de bande dessinée présentant les différents composants du réseau et les options de connectivité en nuage"
coverCaption: "Libérer la puissance des services de réseau et de la connectivité en nuage"
archive-genres: ["DHCP", "Mise en réseau", "NTP", "Services de réseau", "Échange de données"]
archive-tags: ["architecture de la colonne vertébrale et des feuilles", "architecture de réseau à trois niveaux", "architecture des réseaux d'entreprise", "architecture à trois niveaux", "avantages des réseaux définis par logiciel", "colocation", "comprendre les DNS", "concepts de nuages", "connectivité en nuage pour les succursales", "explorer le DHCP", "Fibre Channel sur Ethernet", "iSCSI", "l'architecture des réseaux de type spine et leaf (épine dorsale et feuille)", "l'architecture", "les flux de trafic", "les types de réseaux de stockage", "NTP", "on-premises datacenter", "options de connectivité au nuage", "options de connectivité", "réseau de centres de données", "réseau d'entreprise", "réseau défini par logiciel", "réseaux de stockage", "services de réseau", "succursale", "synchronisation de l'heure du réseau"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Revenir au cours Network+](/network-plus-start)

## Services réseau, liaisons et choix d’architecture {#introduction}

Dans le monde des réseaux, divers services, options de connectivité et cadres architecturaux jouent un rôle crucial dans l'établissement d'une communication efficace et fiable. Cet article explore trois services réseau essentiels, à savoir le protocole de configuration dynamique des hôtes (DHCP), le système de noms de domaine (DNS) et le protocole de temps réseau (NTP). Nous nous pencherons sur leurs fonctionnalités, discuterons de l'architecture de base des réseaux d'entreprise et des centres de données, et donnerons un aperçu des concepts et des options de connectivité de l'informatique en nuage.

## DHCP : simplifier la configuration du réseau

{{< youtube id="e6-TaH5bkjo" >}}

**Le protocole DHCP (Dynamic Host Configuration Protocol)** est un service réseau qui automatise l'attribution d'adresses IP et de paramètres de configuration réseau aux appareils connectés à un réseau. En attribuant dynamiquement des adresses IP, le DHCP simplifie le processus de configuration du réseau, en particulier dans les environnements à grande échelle.

### Portée et plages d'exclusion

Une portée DHCP définit une plage d'adresses IP pouvant être attribuées à des périphériques. À l'intérieur d'une étendue, des plages d'exclusion peuvent être définies pour réserver des adresses IP spécifiques à une attribution statique ou pour empêcher qu'elles soient attribuées dynamiquement à des périphériques.

### Réservation et attribution dynamique

Une réservation DHCP associe une adresse à l’identifiant d’un client, par exemple une imprimante qui demande toujours un bail. Une exclusion retire une adresse de la plage dynamique pour un appareil configuré manuellement. Vérifiez le bail reçu par le client.

D'autre part, l'attribution dynamique consiste à attribuer les adresses IP disponibles à partir de l'étendue DHCP aux périphériques qui demandent une connectivité réseau. L'attribution dynamique est utile pour les périphériques qui n'ont pas besoin d'une adresse IP fixe.

### Temps de location et options d'étendue

Lorsqu'un appareil obtient une adresse IP d'un serveur DHCP, il le fait pour une période spécifique appelée durée du bail. Les délais de location peuvent être personnalisés pour répondre aux exigences de l'environnement réseau. En outre, les options d'étendue DHCP peuvent être configurées pour fournir des paramètres supplémentaires, tels que les adresses des serveurs DNS et les passerelles par défaut, aux appareils.

### Relais DHCP et aide IP/transfert UDP

Un relais DHCP transmet les messages entre des clients et des serveurs situés sur des sous-réseaux différents. Dans un réseau IPv4 simple, le serveur choisit le sous-réseau et la plage à partir de l’adresse de relais `giaddr`. Comparez cette adresse à la plage sélectionnée pour distinguer un défaut de relais d’un problème de plage. [Traitement du message DHCPDISCOVER dans le RFC 2131 (§ 4.3.1)](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS : Traduire les noms en adresses IP

{{< youtube id="mpQZVYPuDGU" >}}

**Le système de noms de domaine (DNS)** est un service réseau essentiel qui traduit les noms de domaine lisibles par l'homme en adresses IP correspondantes, ce qui permet aux appareils de se localiser et de communiquer entre eux sur l'internet et d'autres réseaux.

### Types d'enregistrements et hiérarchie globale

Le DNS utilise divers types d'enregistrements pour gérer différents types d'informations. Il s'agit notamment des types suivants

- **Adresse (A)** : Associe un nom de domaine à une adresse IPv4.
- **AAAA** : Associe un nom de domaine à une adresse IPv6.
- **Nom canonique (CNAME)** : Fournit un alias ou un nom alternatif pour un nom de domaine existant.
- **Échange de courrier (MX)** : Indique le serveur de messagerie responsable de l'acceptation des messages électroniques pour un domaine.
- **Start of authority (SOA)** : Contient des informations administratives sur une zone DNS.
- **Pointer (PTR)** : Effectue une recherche DNS inversée, en faisant correspondre une adresse IP à un nom de domaine.
- **Texte (TXT)** : Stocke des données textuelles arbitraires associées à un domaine.
- **Service (SRV)** : Définit l'emplacement de services spécifiques au sein d'un domaine.
- **Serveur de noms (NS)** : Indique les serveurs DNS faisant autorité pour un domaine.

Les serveurs racine font autorité pour la zone racine. Ils orientent le résolveur vers les serveurs des domaines de premier niveau, comme .com et .org. Ceux-ci fournissent à leur tour les délégations.

### DNS interne ou externe et transferts de zone

Le DNS peut être divisé en deux catégories : le DNS interne et le DNS externe. Le DNS interne gère la résolution des noms au sein du réseau privé d'une organisation, tandis que le DNS externe gère la résolution des domaines accessibles au public.

Les transferts de zone sont des mécanismes utilisés pour répliquer les données de la zone DNS entre les serveurs de noms faisant autorité. Ces transferts garantissent la cohérence et la mise à jour des informations sur plusieurs serveurs DNS.

### Mise en cache DNS et durée de vie (TTL)

Le cache DNS réduit les requêtes répétées. La durée de vie (TTL) limite le temps de réutilisation d’une réponse en fonctionnement normal. Après un changement, comparez les réponses des serveurs faisant autorité et celles du résolveur récursif.

### DNS inversé et recherche récursive

Le DNS inversé, également connu sous le nom de recherche inversée, est le processus de résolution d'une adresse IP vers son nom de domaine correspondant. La recherche récursive fait référence au processus de requête DNS au cours duquel un résolveur DNS parcourt la hiérarchie DNS pour obtenir l'adresse IP associée à un nom de domaine donné.

## NTP : Synchronisation du temps réseau

**Le protocole NTP (Network Time Protocol)** est un protocole de réseau qui assure une synchronisation précise de l'heure entre les appareils et les réseaux. La précision de l'heure est essentielle pour de nombreuses fonctions du réseau, notamment l'authentification, la journalisation et la coordination entre les systèmes.

### Strate et sources de temps

La strate NTP indique la position dans la hiérarchie de synchronisation. Un serveur primaire de strate 1 est relié à une horloge de référence, par exemple un récepteur GNSS. Un serveur synchronisé via NTP annonce une strate de plus que sa source. Contrôlez aussi le décalage, le délai et l’état de la source. La strate ne mesure pas l’erreur actuelle de l’horloge. [Spécification NTPv4](https://www.rfc-editor.org/rfc/rfc5905)

### Clients et serveurs

Dans une infrastructure NTP, les clients interrogent les serveurs NTP pour obtenir des informations temporelles précises. Les serveurs NTP conservent des références temporelles précises et fournissent des services de synchronisation aux clients.

### Vérifier une source horaire authentifiée {#verify-authenticated-time-source}

Utilisez les relevés fournis. La politique du site exige un échantillon de temps authentifié avec Network Time Security (NTS) et un décalage absolu de 10 ms au maximum. La source A indique un décalage de 2 ms. L’établissement des clés NTS a réussi, mais l’authentification NTS du dernier échantillon reste non vérifiée. La source B indique un décalage de 8 ms et un échantillon de temps authentifié valide.

Choisissez la source B. Les deux décalages respectent la limite, mais seule la source B répond aux deux critères. L’échange de clés prépare le client à utiliser NTS. Le client doit aussi vérifier l’authentification de l’échantillon NTP qu’il utilise.

Consignez la source choisie, le décalage observé et le résultat d’authentification pour le même échantillon. Si un relevé manque, laissez la source horaire à vérifier. [Spécification de Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Après une coupure de la liaison, le dernier échantillon authentifié de B date d’avant la panne. Le plus récent présente un décalage de 4 ms et aucun résultat d’authentification vérifié. Laissez B en attente de vérification jusqu’à ce qu’un nouvel échantillon authentifié respecte la limite de 10 ms. Consignez l’heure, le décalage et le résultat d’authentification du même échantillon.

## Architecture des réseaux d'entreprise et des centres de données

{{< youtube id="23H0nA-_4YE" >}}

Pour garantir l'efficacité et l'évolutivité des opérations de réseau, les organisations mettent souvent en œuvre des cadres architecturaux spécifiques. Deux architectures de réseau couramment utilisées sont l'architecture à trois niveaux et l'architecture "spine and leaf".

### Architecture à trois niveaux

L'architecture à trois niveaux comprend les couches suivantes :

1. **Cœur** : La couche centrale assure une connectivité à haut débit entre les différentes parties du réseau et sert de colonne vertébrale pour la transmission des données.
2. **Couche de distribution/agrégation** : La couche de distribution regroupe les connexions provenant des commutateurs de la couche d'accès et assure l'application de la politique, le filtrage et les fonctions de sécurité.
3. **Couche d'accès/Edge** : La couche d'accès connecte au réseau les appareils des utilisateurs finaux, tels que les ordinateurs et les téléphones IP.

Cette architecture assure l'évolutivité, la tolérance aux pannes et la segmentation logique des services réseau.

### Réseau défini par logiciel

La mise en réseau définie par logiciel (SDN) est une approche architecturale qui sépare le plan de contrôle, responsable de la prise de décision sur le réseau, du plan de données, responsable de l'acheminement des données. Le SDN se compose des couches suivantes :

1. **Couche d'application** : Cette couche comprend les applications et services réseau qui interagissent avec le contrôleur SDN.
2. **Couche de contrôle** : La couche de contrôle comprend le contrôleur SDN, qui gère les politiques et la configuration du réseau.
3. **Couche infrastructure** : La couche infrastructure comprend les commutateurs et les routeurs du réseau qui transmettent les paquets de données selon les instructions du contrôleur SDN.
4. **Plan de gestion** : Le plan de gestion gère les tâches de gestion du réseau, telles que la surveillance, l'approvisionnement et la sécurité.

Le SDN offre flexibilité, gestion centralisée et programmabilité, ce qui permet aux entreprises d'adapter leur infrastructure réseau à l'évolution de leurs besoins.

### Architecture de l'épine dorsale et de la feuille

L'architecture "spine and leaf" est une solution évolutive et à large bande passante pour les réseaux de centres de données. Elle se compose des éléments suivants :

- **Pilotage défini par logiciel** : Une topologie spine-leaf décrit les liaisons entre commutateurs. Un contrôleur SDN facultatif centralise les politiques.
- **Commutation au sommet du rack** : Chaque rack du centre de données est connecté à un commutateur en tête de rack, qui fournit une connectivité aux serveurs et autres dispositifs.
- **Backbone** : La couche dorsale est constituée de commutateurs à grande vitesse qui interconnectent tous les commutateurs secondaires.
- **Flux de trafic** : Dans l'architecture "spine" et "leaf", les flux de trafic se produisent à la fois dans le sens nord-sud (entre le centre de données et les réseaux externes) et dans le sens est-ouest (entre les serveurs au sein du centre de données).

Cette architecture permet d'améliorer les performances, l'évolutivité et la tolérance aux pannes dans les environnements de centres de données.

## Services en nuage et options de connectivité {#concepts-du-cloud-et-options-de-connectivité}

L'informatique en nuage a révolutionné la manière dont les entreprises stockent, traitent et accèdent aux données et aux applications. Il est essentiel de comprendre les concepts de l'informatique en nuage et les options de connectivité pour tirer parti des avantages des services en nuage.

### Succursale, centre de données sur site et hébergement chez un prestataire {#branch-office-vs-on-premises-datacenter-vs-colocation}

{{< youtube id="-V2NJCS6qSE" >}}

Lorsqu'elles envisagent de recourir à la connectivité en nuage, les entreprises doivent choisir entre différentes options de déploiement, notamment :

- **Succursale** : Une succursale peut utiliser un service d’opérateur ou établir un tunnel VPN sur une liaison disponible. Choisissez séparément le transport et le chiffrement.
- **Centre de données sur site** : Une liaison directe offre un chemin privé. Vérifiez le chiffrement séparément. AWS Direct Connect ne chiffre pas le trafic en transit par défaut. [Chiffrement sur AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Colocation** : Les entreprises qui hébergent leur infrastructure dans des centres de données tiers peuvent exploiter les options de connectivité du centre de données, telles que les connexions croisées directes avec les fournisseurs de services en nuage.

Chaque option de déploiement comporte des considérations uniques en matière de conception, de sécurité et de performance du réseau.

### Réseaux de stockage

{{< youtube id="prkPpAPm4lA" >}}

Les réseaux de stockage (SAN) offrent une connectivité de stockage haute performance sur des réseaux dédiés. Les SAN prennent en charge différents types de connexion, notamment

- **Fibre Channel over Ethernet (FCoE)** : FCoE permet de transporter le trafic de stockage Fibre Channel sur des réseaux Ethernet, réduisant ainsi le besoin de réseaux séparés spécifiques au stockage.
- **Fibre Channel** : Fibre Channel est un protocole de stockage à grande vitesse qui facilite les transferts de données rapides et fiables entre les serveurs et les dispositifs de stockage.
- **iSCSI (Internet Small Computer Systems Interface)** : iSCSI permet un accès au stockage au niveau du bloc sur les réseaux IP, ce qui en fait une alternative abordable et flexible à Fibre Channel.

Les réseaux de stockage SAN sont essentiels pour les applications nécessitant un accès rapide et à faible latence aux ressources de stockage.

## Récapitulatif des services et des liaisons réseau {#conclusion}

Les services de réseau, les options de connectivité et les cadres architecturaux constituent la base de la communication moderne et de l'échange de données. Le protocole DHCP simplifie la configuration du réseau, le protocole DNS traduit les noms de domaine en adresses IP et le protocole NTP assure une synchronisation précise du temps. La compréhension de l'architecture des réseaux d'entreprise et des centres de données, comme l'architecture à trois niveaux et l'architecture spine et leaf, permet de concevoir des réseaux évolutifs et efficaces. En outre, une bonne connaissance des concepts du cloud et des options de connectivité permet aux entreprises de prendre des décisions éclairées quant à l'utilisation des services du cloud. En maîtrisant ces concepts fondamentaux, les administrateurs réseau peuvent construire des infrastructures réseau robustes et fiables qui répondent aux besoins évolutifs des entreprises.

## Références

- DHCP : [RFC 2131](https://www.ietf.org/rfc/rfc2131.txt)
- DNS : [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4](https://www.rfc-editor.org/rfc/rfc5905)
- [NTS](https://www.rfc-editor.org/rfc/rfc8915)
- Concepts de l'informatique en nuage : [Présentation de l’informatique en nuage](https://aws.amazon.com/what-is-cloud-computing/)
- [Objectif 3.4 du N10-009, configuration des services réseau (version 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Objectifs de l’examen sur les services IPv6 et les voies d’administration

Les hôtes IPv6 forment leurs adresses à partir des annonces de routeur par autoconfiguration sans état (SLAAC). Selon le réseau, DHCPv6 fournit aussi des paramètres. DNSSEC valide l’origine et l’intégrité des données DNS. DNS sur HTTPS et DNS sur TLS chiffrent les échanges entre client et résolveur sans garantir seuls l’exactitude des réponses. NTP synchronise les horloges. Le protocole de temps de précision resserre la synchronisation sur les réseaux compatibles. Network Time Security authentifie les échanges NTP. Choisissez la source de temps et sa protection selon les exigences de précision et de confiance.

Un VPN site à site relie des réseaux. Un VPN client à site raccorde un utilisateur distant. Un portail sans client dédié donne accès par navigateur. Le tunnel fractionné dirige certaines destinations vers le VPN et les autres vers la connexion locale. Le tunnel complet envoie le trafic routé du client par la passerelle VPN. Précisez les routes, le service DNS et les contrôles de chaque option.

L’administration passe par SSH, une interface graphique, une API ou une console. Un serveur de rebond fournit un accès contrôlé. L’administration en bande emprunte le réseau de production. L’administration hors bande suit un chemin distinct, utile en cas de panne, avec ses propres contrôles d’accès et sa propre surveillance. Consignez les utilisateurs autorisés et le circuit de journalisation des accès.

## Distinguer les correspondances locales des réponses DNS (objectif 3.4)

Un poste ouvre l’ancien site tandis qu’un autre atteint le nouveau serveur. Tous deux obtiennent la réponse prévue en interrogeant directement le même résolveur DNS. **Comparez l’adresse utilisée par chaque application à la réponse du résolveur.**

Le fichier hosts local associe des noms à des adresses sur une machine. Selon le système et l’application, ces entrées priment parfois sur DNS. Contrôlez le fichier, l’ordre de résolution et le cache applicatif du poste concerné. Une requête DNS directe saute certaines étapes.

Sur papier, attribuez à PC-A une entrée hosts obsolète pour `app.lab.example` et à SRV1 l’enregistrement DNS actuel. Expliquez pourquoi modifier l’enregistrement partagé perturberait les autres clients. Après correction locale autorisée, vérifiez l’adresse obtenue et le contenu du site.

### Corriger une réponse DNS périmée (objectif 3.4)

Étudiez sur papier une migration planifiée. Le **primaire** détient la zone à jour. Le **secondaire** reçoit une copie par transfert de zone. Tous deux font autorité pour leur zone. Un **résolveur récursif** suit les renvois ou utilise une réponse en cache pour le client.

| Serveur interrogé | Numéro de série de la zone | Réponse pour le service |
|---|---|---|
| Primaire | 42 | Nouvelle adresse |
| Secondaire | 41 | Ancienne adresse |
| Résolveur récursif, réponse ne faisant pas autorité | Non indiqué | Ancienne adresse, TTL restant de 90 secondes |

**Premier contrôle.** Examinez la réplication vers le secondaire. Vider le cache client laisse un serveur faisant autorité diffuser des données périmées. Une fois les numéros alignés, vérifiez les deux réponses faisant autorité et interrogez à nouveau le résolveur après expiration de l’ancien TTL. Contrôlez séparément A ou AAAA dans la zone directe et PTR dans la zone inverse. Mettre à jour une zone ne modifie pas automatiquement l’autre.

### Diagnostiquer une réponse DNS négative en cache {#diagnose-cached-negative-dns-answer}

**Comparez la réponse du serveur faisant autorité avec le cache du résolveur récursif.** À 10:00:00, le résolveur a mis en cache `NXDOMAIN` pour `app.lab.example` pendant 120 secondes. À 10:00:40, les deux serveurs faisant autorité disposaient du nouvel enregistrement `A`. À 10:01:00, le résolveur répondait encore `NXDOMAIN`. La réponse négative restait valable 60 secondes.

**Conservez le nouvel enregistrement.** Notez le résolveur, le code de réponse et le TTL restant. À 10:02:05, répétez la requête `A` via ce résolveur et vérifiez l’adresse du service. Une requête `AAAA` distincte avec `NOERROR`, une section réponse vide et le `SOA` de la zone indique que le nom existe sans enregistrement du type demandé.

[Mise en cache des réponses négatives par les résolveurs récursifs](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Vérifier la route IPv6 par défaut (objectif 3.4)

Un client reçoit une adresse IPv6 par DHCPv6 et résout l’enregistrement AAAA d’un serveur. Les transferts locaux passent, mais aucune route ne sort du sous-réseau. Vérifiez l’annonce du routeur et sa **durée de validité comme routeur**. Une valeur nulle exclut l’émetteur des routeurs par défaut. L’attribution d’une adresse par DHCPv6 ne fournit pas à elle seule une passerelle par défaut. Avec SLAAC, vérifiez aussi si le préfixe annoncé autorise la configuration autonome.

### Choisir une voie d’accès pendant une panne (objectif 3.5)

Une panne de routage en production coupe l’accès au serveur de rebond habituel. Passer de l’interface graphique à SSH par la même route ne résout rien. Choisissez une **console hors bande** autorisée et accessible séparément. Vérifiez les contrôles d’identité et la journalisation des sessions avant intervention. Après rétablissement du routage, testez la gestion en bande depuis le serveur de rebond et vérifiez la reprise des contrôles automatiques par API.

### Choisir une interface d’administration (objectif 3.5)

Utilisez **SSH** pour une session chiffrée en ligne de commande, une **interface graphique utilisateur (GUI)** pour consulter l’état de façon interactive ou une **interface de programmation applicative (API)** pour répéter les requêtes d’inventaire. Une **console** locale donne un accès direct en cas de panne réseau. Un serveur de consoles distant nécessite toujours une route fonctionnelle vers l’administrateur. Vérifiez son réseau de gestion avant de compter sur une reprise à distance.

### Distinguer réservations et exclusions (objectif 3.4)

Une imprimante exige une adresse prévisible via DHCP. Une **réservation** associe une adresse à son identité de client. Un routeur configuré manuellement ne prend pas de bail. Gardez son adresse hors de la plage dynamique ou créez une **exclusion**. Contrôlez le bail de l’imprimante et comparez la passerelle et le résolveur proposés aux options approuvées de l’étendue. Si la carte réseau change, vérifiez l’identifiant client avant de modifier l’étendue.

### Protéger un transfert de zone et vérifier les vues DNS (objectif 3.4)

Interrogez le résolveur interne depuis le réseau interne et le résolveur public depuis son réseau. Le premier doit renvoyer l’adresse privée de l’application et le second, celle du service public. Notez chaque réponse et son TTL. Vérifiez le résolveur du client et la vue configurée avant de modifier une zone.

Un serveur secondaire autorisé doit recevoir le nouveau numéro de série de la zone interne. TSIG authentifie les messages DNS avec un secret partagé et protège leur intégrité. Pour protéger le contenu en transit, utilisez des transferts sur TLS avec authentification et autorisation des pairs si le système le permet. Vérifiez les numéros de série et limitez les transferts aux secondaires autorisés. [Spécification TSIG](https://www.rfc-editor.org/rfc/rfc8945) · [Exigences pour les transferts sur TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Vérifier DNSSEC avec du DNS chiffré (objectif 3.4) {#check-dnssec-over-encrypted-dns}

Le laboratoire exige une connexion DNS sur HTTPS (DoH) authentifiée et la validation DNSSEC. Les deux résolveurs réussissent le contrôle de connexion DoH. Le résolveur A renvoie la réponse attendue pour un enregistrement dont la signature est valide. Il rejette l’enregistrement fourni à signature invalide et journalise un échec de validation DNSSEC. Le résolveur B renvoie les deux réponses.

Autorisez A pour cette politique. Consignez le résultat de la connexion DoH et les deux résultats DNSSEC pour le même résolveur. La connexion chiffrée confirme la protection du transport pour cet essai. Les deux enregistrements signés servent à vérifier si le résolveur impose bien la validation.

[Exigences de validation DNSSEC](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Pour la suite

Poursuivez avec [Concepts du cloud et de l’infrastructure (en anglais)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) ou revenez au [cours Network+](/network-plus-start/).

## Atelier progressif, étape 05 : services réseau

Prolongez la [topologie commune](/network-plus-start/#laboratoire-progressif-n10-009) dans une copie isolée du simulateur. Enregistrez `05-before`.

**Configurer et vérifier.** Notez les résultats attendus et observés pour DORA et le relais DHCP, la récursion DNS, les transferts protégés, les vues DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, l’administration par VPN, les bastions et les architectures. Reliez chaque décision à un équipement de la topologie.

### Panne et rétablissement

Indiquez une mauvaise adresse au relais DHCP. Montrez l’absence d’offre, corrigez l’adresse et renouvelez le bail du client.

### Localiser un échec d’attribution DHCP (objectifs 3.4 et 5.3) {#locate-failed-dhcp-lease}

PC-A atteint encore SRV1 avec un bail DHCP valide. PC-B démarre sans bail. Les deux ports appartiennent au VLAN 10. À l’aide de ces relevés, repérez le premier point de défaillance.

| Observation | Interprétation |
|---|---|
| Le message `DHCPDISCOVER` de PC-B parvient à R1 sur le VLAN 10. | Le relais reçoit la diffusion du client. |
| R1 transmet la demande à une mauvaise adresse de serveur. | La destination du relais diffère de l’adresse de SRV1 dans la configuration de référence. |
| SRV1 ne consigne aucune demande de PC-B. La plage `USERS` compte sept adresses libres. | L’échec précède l’attribution d’une adresse par SRV1. |

Rétablissez SRV1 comme destination du relais dans le laboratoire. Lancez un nouvel échange sur PC-B. Consignez la découverte, l’offre, la demande et l’accusé de réception (DORA). Comparez l’adresse, le préfixe, la passerelle et le serveur DNS au plan réseau. La connexion de PC-A confirme seulement que ce poste bénéficie encore du service.

[Attribution d’adresses par DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Travail à remettre et critère de réussite

Remettez **`05-network-services-connectivity-options-architecture.md`** avec l’objectif, les nœuds touchés, le risque, le retour arrière, les preuves avant la panne, pendant la panne et après rétablissement, puis la confirmation du nettoyage.

**Réussite.** Le dossier traite chaque sujet et prouve le diagnostic, le rétablissement du service et le nettoyage.

[Étape précédente (en anglais)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Étape suivante](/network-plus/routing-technologies-concepts/)

### Procédure reproductible et données d’exemple

Activez DHCP sur SRV1. Créez la plage `USERS` avec la passerelle `10.10.10.1`, le DNS `10.10.30.10`, le début `10.10.10.100` et le masque `255.255.255.0`. Ajoutez `ip helper-address 10.10.30.10` sur R1 G0/1.10. Limitez la plage à 25 adresses. PC-A doit obtenir par DHCP une adresse libre de `10.10.10.100` à `10.10.10.124`, avec un préfixe /24. En mode simulation, relevez les phases découverte, offre, demande et accusé de réception (DORA). Les mesures temporelles fournies sont `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms` · `NTS cookie accepted, authenticated NTP exchange` · `PTP grandmaster GM1, offset 180 ns`. Pour DoH, DoT, les transferts protégés et les bastions, documentez les choix d’architecture. Packet Tracer ne prend pas toutes ces fonctions en charge.

### Références de l’examen

- [Objectifs de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs en vigueur du N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
