---
title: "CompTIA Network+ N10-009 : ARP, NDP et conflits d’adresses IPv6"
date: 2023-07-10
toc: true
draft: false
description: "Comparez les associations ARP statiques et issues de DHCP. Vérifiez le rétablissement IPv6 par capture et état d’interface."
genre:
- Technologie
- Réseautage
- Protocoles
- Certification Network+
- Dépannage
- Sécurité réseau
- IPv4
- IPv6
- Communication réseau
- Résolution d'adresses
tags:
- ARP
- Protocole de résolution d'adresses
- Protocole de découverte des voisins
- NDP
- Adresse IP
- Adresse MAC
- communication réseau
- dépannage
- optimisation réseau
- sécurité réseau
- IPv4
- IPv6
- protocoles réseau
- résolution d'adresses
- administrateurs réseau
- certification CompTIA Network+
- appareils réseau
- cache ARP
- usurpation ARP
- messages NDP
- Annonce de routeur
- Sollicitation de voisin
- Annonce de voisin
- Sollicitation de routeur
- analyse du trafic réseau
- mises à jour du firmware
- performance réseau
- connectivité réseau
- Résolution des adresses IP en adresses MAC
- Explication du protocole de découverte des voisins
- Dépannage des problèmes ARP et NDP
- Protocoles de communication réseau
- Optimisation des performances réseau
- Renforcement de la sécurité réseau
- Configuration réseau IPv6
- Vidage du cache ARP
- Détection de l'usurpation ARP
- Analyse du trafic réseau
cover: /img/cover/A_symbolic_illustration_depicting_the_seamless.webp
coverAlt: Une illustration symbolique représentant la connexion fluide entre les protocoles ARP et NDP.
coverCaption: 'Déverrouillez la puissance d''ARP et NDP : Construire une communication réseau fiable.'
lastmod: 2027-01-01
---

{{< section-alias "cliquez-ici-pour-revenir-à-la-page-du-cours-network-plus" >}}

[Cliquez ici pour revenir à la page du cours Network Plus](/network-plus-start)

## Résolution des adresses et découverte des voisins {#introduction}

Dans les réseaux informatiques, le protocole de résolution d'adresses (ARP) et le protocole de découverte des voisins (NDP) jouent des rôles cruciaux dans la résolution des adresses IP en adresses MAC et la gestion de la communication réseau. Comprendre ces protocoles est essentiel pour les administrateurs réseau et les personnes préparant l'examen de certification CompTIA Network+. Cet article offre un aperçu complet d'ARP et NDP, de leurs fonctionnalités et des techniques courantes de dépannage.

### Fonctionnement d'ARP : Comprendre le protocole de résolution d'adresses

Le **protocole de résolution d'adresses (ARP)** joue un rôle vital dans la communication locale du réseau, permettant aux appareils de déterminer l'adresse MAC associée à une adresse IP spécifique. Explorons comment ARP fonctionne et son importance dans la connectivité réseau.

#### Processus de résolution d'adresses

Lorsqu'un appareil doit envoyer des données à un autre appareil sur le réseau local, il vérifie d'abord son **cache ARP** pour trouver l'adresse MAC correspondant à l'adresse IP de destination. Si l'adresse MAC n'est pas présente dans le cache, l'appareil initie une **requête ARP**.

Le paquet de requête ARP contient l'adresse IP de la destination visée. Ce paquet est diffusé à tous les appareils du réseau, demandant l'adresse MAC associée à l'adresse IP spécifiée.

Lorsque l'appareil avec l'adresse IP demandée reçoit la requête ARP, il répond par un paquet **réponse ARP**. Ce paquet de réponse contient l'adresse MAC de l'appareil répondant. L'appareil d'origine met alors à jour son cache ARP avec la nouvelle adresse MAC obtenue.

#### Cache ARP

Le cache ARP, également appelé table ARP, est une base de données locale stockée sur un appareil. Il conserve un enregistrement des correspondances IP-MAC découvertes via les requêtes et réponses ARP. Le cache ARP aide à optimiser les performances réseau en réduisant la nécessité de requêtes ARP fréquentes.

Cependant, les entrées du cache ARP ont une durée de vie limitée et peuvent être invalidées si l'appareil correspondant change d'adresse MAC ou devient inaccessible. Les processus réguliers de requête et de mise à jour ARP garantissent que le cache reste à jour.

#### Usurpation ARP

L'**usurpation ARP** est une technique malveillante utilisée par les attaquants pour manipuler les tables ARP et intercepter le trafic réseau. Dans l'usurpation ARP, les attaquants envoient de fausses réponses ARP avec leur propre adresse MAC, trompant les appareils pour qu'ils associent leur adresse MAC à une adresse IP spécifique.

En redirigeant le trafic réseau vers leurs propres appareils, les attaquants peuvent écouter ou modifier la communication. Cela peut entraîner diverses menaces de sécurité, notamment le vol de données et l'accès non autorisé.

Utilisez **l’inspection dynamique d’ARP (DAI)** pour vérifier les associations IPv4-MAC sur les ports inspectés. Une **liste d’adresses MAC autorisées** admet certaines adresses. Le contrôle de l’association vérifie aussi l’adresse IPv4 déclarée.

Pour des informations plus détaillées et des exemples, vous pouvez consulter la [documentation du protocole de résolution d'adresses (ARP)](https://www.rfc-editor.org/rfc/rfc826) fournie par l'Internet Engineering Task Force (IETF).

Comprendre le fonctionnement d'ARP est essentiel pour les administrateurs et ingénieurs réseau, leur permettant de dépanner les problèmes de connectivité réseau et de mettre en œuvre des mesures de sécurité appropriées.

## Explication du NDP dans les réseaux IPv6

Dans les réseaux IPv6, le protocole de découverte des voisins (NDP) est utilisé pour effectuer des fonctions similaires à ARP dans les réseaux IPv4. NDP fournit la résolution d'adresses, la découverte de routeurs, la détection d'inaccessibilité des voisins et la détection d'adresses dupliquées dans les réseaux IPv6.

### Fonctionnement de NDP {#fonctionnement-darp--comprendre-les-fonctions-de-ndp}

Le protocole de découverte des voisins (NDP) est un composant crucial des réseaux IPv6, effectuant des fonctions similaires au protocole de résolution d'adresses (ARP) dans les réseaux IPv4. Dans cet article, nous allons approfondir le fonctionnement interne de NDP et ses fonctions clés, en fournissant des explications claires et des exemples.

#### Résolution d'adresses

La première fonction de NDP est la résolution d'adresses, qui consiste à résoudre les adresses IPv6 en leurs adresses de couche liaison correspondantes (par exemple, les adresses MAC) sur le réseau local. Ce processus est essentiel pour que les appareils communiquent entre eux au sein du réseau. Tout comme ARP en IPv4, NDP permet aux appareils de trouver l'adresse MAC associée à une adresse IPv6 spécifique.

#### Découverte de routeur

NDP facilite la découverte des routeurs sur le réseau, permettant aux appareils d'obtenir les adresses IPv6 et les capacités de routage des routeurs. En découvrant les routeurs, les appareils peuvent acheminer efficacement le trafic IPv6 et assurer une connectivité appropriée. Les routeurs jouent un rôle crucial dans le transfert des paquets entre réseaux, et NDP aide à les identifier et à communiquer avec eux.

#### Détection d'inaccessibilité des voisins (NUD)

La détection des voisins injoignables (NUD) vérifie que le prochain saut IPv6 reste joignable pendant les envois. La progression d’un protocole supérieur ou une annonce de voisin sollicitée confirme la joignabilité. Sans confirmation, l’émetteur envoie des sollicitations unicast. Après l’échec des tentatives, il devrait retirer l’entrée du cache de voisinage. Un autre paquet peut déclencher une nouvelle sélection du prochain saut, dont un autre routeur par défaut admissible. [Déroulement de la vérification selon le RFC 4861](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Vérifiez le voisin avant la route.** PC-A a une route IPv6 par défaut valide et l’entrée de la passerelle est en état `STALE`. La confirmation précédente a expiré. Envoyez un paquet de test. Vérifiez la progression dans les couches supérieures ou les sollicitations et réponses. Si la passerelle ne répond à aucune sonde, contrôlez la liaison et les entrées des routeurs par défaut autorisés avant de modifier les routes.

#### Détection d'Adresse Dupliquée (DAD)

Pour éviter les conflits d'adresses, NDP utilise la Détection d'Adresse Dupliquée (DAD). Avant d'attribuer une adresse IPv6 à un appareil, DAD vérifie si l'adresse est déjà utilisée sur le réseau. L'appareil envoie un message de Sollicitation de Voisin pour vérifier les adresses dupliquées. En cas de conflit détecté, l'appareil devra choisir une autre adresse IPv6 pour garantir l'unicité et éviter les perturbations réseau.

Ces fonctions contribuent collectivement au bon fonctionnement des réseaux IPv6, assurant une communication efficace et un routage approprié. Comprendre le fonctionnement de NDP et son importance dans les protocoles réseau est crucial pour les administrateurs et ingénieurs réseau.

Pour des informations plus détaillées et des exemples, vous pouvez consulter la [Spécification du Protocole de Découverte de Voisin IPv6](https://www.rfc-editor.org/rfc/rfc4861) fournie par l'Internet Engineering Task Force (IETF).

### Messages NDP et SLAAC {#comment-fonctionne-arp--comprendre-les-messages-ndp-et-slaac}

Pour comprendre comment fonctionne le protocole de résolution d'adresses (ARP) dans les réseaux IPv4, il est important d'explorer les fonctions du protocole de découverte de voisinage (NDP) dans les réseaux IPv6. NDP utilise différents types de messages pour accomplir ses fonctions, offrant une communication réseau efficace. Plongeons dans les détails des messages NDP et leur importance.

#### Messages NDP

NDP utilise plusieurs types de messages pour réaliser ses fonctions :

- **Sollicitation de Voisin (NS) :** Lorsqu'un appareil doit trouver l'adresse de la couche liaison d'un voisin, il envoie un message NS comme requête. Ce message invite le voisin à fournir son adresse de couche liaison.

- **Annonce de Voisin (NA) :** En réponse à un message NS, un appareil envoie un message NA, qui contient son adresse de couche liaison. Le message NA aide à compléter le processus de résolution d'adresse, permettant aux appareils de communiquer entre eux.

- **Sollicitation de Routeur (RS) :** Pour découvrir les routeurs sur le réseau, un appareil envoie un message RS. Ce message aide à identifier la présence des routeurs et permet une communication ultérieure avec eux.

- **Annonce de Routeur (RA) :** Les routeurs envoient périodiquement des messages RA pour annoncer leur présence et fournir des informations de configuration réseau. Ces messages sont essentiels pour que les appareils obtiennent les détails nécessaires sur le réseau, tels que les préfixes réseau et d'autres paramètres de configuration.

#### NDP et Autoconfiguration d'Adresse Sans État (SLAAC)

NDP joue un rôle vital dans le processus d'Autoconfiguration d'Adresse Sans État (SLAAC) dans les réseaux IPv6. SLAAC permet aux appareils de générer leurs propres adresses IPv6 basées sur les informations de préfixe réseau obtenues à partir des messages d'Annonce de Routeur. En tirant parti des messages d'Annonce de Routeur de NDP, les appareils peuvent configurer automatiquement leurs interfaces réseau avec des adresses IPv6 appropriées.

Pour des informations plus approfondies sur le protocole de découverte de voisinage et son rôle dans les réseaux IPv6, vous pouvez consulter la [Spécification du Protocole de Découverte de Voisin IPv6](https://www.rfc-editor.org/rfc/rfc4861) fournie par l'Internet Engineering Task Force (IETF).

Comprendre les mécanismes de NDP et sa relation avec ARP dans les réseaux IPv4 est essentiel pour les administrateurs et ingénieurs réseau, leur permettant d'assurer une communication réseau efficace et sécurisée.

## Dépannage des problèmes ARP et NDP

Lorsqu'ils travaillent avec **ARP** et **NDP**, les administrateurs réseau peuvent rencontrer divers problèmes pouvant affecter la connectivité réseau. Voici quelques techniques courantes de dépannage pour résoudre ces problèmes :

1. **Vider le cache ARP :** En cas d'entrées incorrectes ou obsolètes dans le cache ARP, le vider peut résoudre les problèmes de connectivité. Cela peut être fait en utilisant la commande `arp` sur [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) ou la commande `arp -d` sur [Linux](https://man7.org/linux/man-pages/man8/arp.8.html).

2. **Vérifier les entrées de la table ARP :** Les administrateurs doivent vérifier que les entrées d'adresses MAC dans la table ARP correspondent aux bonnes adresses IP. Les entrées erronées peuvent être corrigées manuellement avec la commande `arp`.

3. **Détecter le spoofing ARP :** Pour détecter le spoofing ARP, les administrateurs réseau peuvent utiliser des outils comme **Arpwatch** ou **Wireshark** pour surveiller le trafic ARP et identifier toute incohérence ou changement inattendu dans les correspondances d'adresses MAC.

4. **Résoudre les problèmes de configuration NDP :** Dans les réseaux IPv6, si les appareils n'obtiennent pas les bonnes informations de configuration réseau à partir des messages d'Annonce de Routeur, les administrateurs doivent vérifier les paramètres NDP du routeur et s'assurer de l'intervalle et des paramètres de configuration appropriés pour les annonces de routeur.

5. **Analyser le trafic réseau :** Lors du dépannage des problèmes ARP et NDP, analyser le trafic réseau avec des outils de capture de paquets comme **Wireshark** peut fournir des informations précieuses sur la communication entre appareils. Cela peut aider à identifier toute anomalie ou erreur dans les messages ARP ou NDP.

6. **Mises à jour du firmware des équipements réseau :** Maintenir les équipements réseau à jour avec le dernier firmware peut aider à résoudre des problèmes connus ou des vulnérabilités liées à ARP et NDP. Consultez le site du fabricant pour les mises à jour de firmware et suivez le processus de mise à jour recommandé.

N'oubliez pas que le dépannage des problèmes réseau nécessite une approche systématique, incluant la collecte d'informations, l'isolation du problème et l'application de solutions appropriées basées sur l'analyse du problème.

Pour plus d'informations sur le dépannage des problèmes ARP et NDP, consultez la documentation et les ressources fournies par le système d'exploitation ou les fabricants d'équipements réseau concernés.

## Vérifier le cache des voisins et les protections du réseau

Vérifiez l’interface, le VLAN, le préfixe et la passerelle avant le cache. Relevez l’état et l’adresse MAC avant de supprimer une entrée.

Windows

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Suivez cet ordre de dépannage avant de vider le cache :

1. Vérifiez l’interface, le VLAN, l’adresse IP, le préfixe et la passerelle par défaut.
2. Vérifiez l’état de l’entrée du cache. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE` correspondent à différentes étapes de la résolution de voisins.
3. Capturez le trafic sur la liaison concernée. Recherchez une requête ARP sans réponse, une réponse inattendue ou des annonces IPv6 émises par un routeur non autorisé.
4. Comparez l’adresse MAC observée avec la table de transfert du commutateur et l’inventaire des appareils attendus.
5. Consignez l’entrée périmée avant de la supprimer, puis répétez le test. Vider le cache en premier efface les indices.

`REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE`

Comparez la MAC avec l’inventaire et la table du commutateur. En cas d’échec de résolution, cherchez une requête sans réponse sur la liaison concernée.

DAI vérifie ARP à partir des associations applicables [Guide Cisco de l’inspection dynamique d’ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf). RA Guard filtre les annonces de routeur selon le rôle des ports et les capacités du matériel. Testez les contrôles séparément. [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html) [RFC 826](https://www.rfc-editor.org/rfc/rfc826) définit la résolution d’adresses IPv4. Consultez les considérations de sécurité dans [Découverte des voisins dans le RFC 4861](https://www.rfc-editor.org/rfc/rfc4861). La réussite de ces deux tests ne suffit pas à établir la confiance dans l’appareil.

## Récapitulatif des rôles d’ARP et de NDP {#conclusion--comprendre-arp-et-ndp-dans-la-communication-réseau}

En conclusion, le **protocole de résolution d'adresses (ARP)** et le **protocole de découverte de voisinage (NDP)** jouent des rôles cruciaux dans la communication réseau et la résolution d'adresses. En comprenant comment fonctionne ARP, vous pouvez dépanner et optimiser la connectivité réseau.

ARP est responsable de la résolution des adresses IP en adresses MAC sur les réseaux locaux. Il fonctionne en envoyant des **paquets de requête et de réponse ARP** pour **obtenir l'adresse MAC associée** à une adresse IP spécifique. Le **cache ARP**, ou **table ARP**, stocke ces correspondances pour **optimiser les performances réseau**.

De même, **NDP remplit des fonctions similaires dans les réseaux IPv6**. Il résout les adresses IPv6 en adresses de couche liaison et facilite la découverte des routeurs, la détection d'inaccessibilité des voisins et la détection d'adresses dupliquées.

En mettant en œuvre des mesures de sécurité telles que l'inspection ARP et le filtrage des adresses MAC, vous pouvez atténuer les risques liés au spoofing ARP, une technique malveillante utilisée pour intercepter le trafic réseau.

Comprendre ces protocoles est essentiel pour les administrateurs réseau et les personnes préparant des examens de certification réseau. En appliquant les connaissances acquises dans cet article, vous pouvez résoudre efficacement les problèmes réseau courants et garantir des performances et une sécurité optimales.

Pour des informations plus détaillées et des exemples, vous pouvez consulter la [documentation du protocole de résolution d'adresses (ARP)](https://www.rfc-editor.org/rfc/rfc826) fournie par l'Internet Engineering Task Force (IETF) et la spécification du [protocole de découverte des voisins IPv6](https://www.rfc-editor.org/rfc/rfc4861).

## Références

- [Protocole de résolution d'adresses (ARP)](https://www.rfc-editor.org/rfc/rfc826)
- [Découverte des voisins pour la version 6 du protocole IP (IPv6)](https://www.rfc-editor.org/rfc/rfc4861)
- [Autoconfiguration d'adresse sans état IPv6](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [Examen de certification CompTIA Network+](https://www.comptia.org/certifications/network)
- [Objectifs actuels de CompTIA Network+ N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Étapes suivantes {#next-steps}

Poursuivez avec [Normes et technologies sans fil](/network-plus/network-plus-course-wireless-standards-technologies/), puis revenez au [cours Network+](/network-plus-start/).

## Atelier progressif, étape 08 : ARP et NDP

Ouvrez la [topologie commune](/network-plus-start/#laboratoire-progressif-n10-009) dans une copie isolée du simulateur. Enregistrez `08-before`.

**Objectif et tâches.** Videz les caches concernés. Capturez requête et réponse ARP, sollicitations et annonces de routeur et de voisin, et DAD. Relevez les états des voisins. Documentez DHCP snooping comme prérequis de DAI, ainsi que le rôle des ports et les limites de RA Guard.

### Preuves attendues

Enregistrez le contenu du cache des voisins et la capture de paquets avant la panne et après le rétablissement. Comparez l’interface et les adresses IP et MAC de l’entrée avec la réponse capturée. Si le simulateur omet un événement, consignez le comportement attendu séparément de vos observations.

### Vérifier les associations ARP en DHCP et en adressage statique {#compare-dai-binding-evidence}

Sur un VLAN Catalyst avec `DAI`, deux appareils envoient des paquets ARP depuis des ports d’accès inspectés. Les adresses IPv4 et MAC du portable correspondent à l’association issue de la surveillance DHCP. L’imprimante à adresse statique n’a ni association DHCP ni `ACL` ARP applicable. Le relevé montre que le portable passe la vérification et que le commutateur rejette l’ARP de l’imprimante.

Rapprochez l’imprimante de l’inventaire approuvé et de l’association statique dans l’`ACL` ARP appliquée. Après une modification approuvée, vérifiez les deux appareils et confirmez que toute adresse discordante reste refusée. Consignez la source de l’association et la décision pour chaque vérification. [Guide Cisco de l’inspection dynamique d’ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Panne et rétablissement

Attribuez une adresse IPv6 en double. Conservez les preuves DAD, retirez le doublon et effacez les entrées périmées. Vérifiez le rétablissement de la communication.

### Vérifier un conflit d’adresses IPv6 à partir de deux relevés {#verify-ipv6-address-conflict}

Utilisez les relevés fournis. Au départ, l’adresse de l’hôte est provisoire. La capture montre ensuite une annonce de voisin émise par un deuxième hôte pour la même adresse cible. Le premier hôte signale un doublon et laisse l’adresse inutilisable.

Le relevé de rétablissement montre que l’hôte utilise son adresse autorisée après la détection d’adresses en double (DAD). Le ping depuis cette adresse vers un autre hôte du même VLAN réussit. Une capture sans réponse ne suffit pas à vérifier le rétablissement. Consignez l’adresse cible commune, l’état de l’adresse locale et le résultat du nouvel essai dans le même VLAN. [Procédure DAD dans la section 5.4 du RFC 4862](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Travail à remettre et critère de réussite

Remettez **`08-arp-ndp-capture.md`** avec l’objectif, les nœuds, le risque, le retour arrière, les preuves avant, pendant et après l’incident et la confirmation du nettoyage.

**Réussite :** Distinguez résolution d’adresses, joignabilité du voisin, découverte du routeur et sélection de la route.

[Étape précédente (en anglais)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Étape suivante](/network-plus/network-plus-course-wireless-standards-technologies/)

### Procédure reproductible

En **mode simulation**, filtrez ARP et ICMPv6 sur la liaison PC-A–SW1. Exécutez `arp -d` puis `ping 10.10.10.1` sur PC-A. Relevez la requête diffusée et la réponse unicast. Consultez `show ipv6 neighbors` sur R1. Utilisez `2001:db8:10::10/64` pour PC-A et `2001:db8:10::1/64` pour R1. Si le simulateur omet DAD, notez séparément la séquence attendue : source `::`, destination multicast du nœud sollicité, sollicitation de voisin et aucune annonce pour une adresse libre.

### Références de l’examen

- [Objectifs de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs en vigueur du N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
