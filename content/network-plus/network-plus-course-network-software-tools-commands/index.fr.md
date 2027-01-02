---
title: "CompTIA Network+ N10-009 : Outils réseau, rétablissement et voisins de liaison"
date: 2023-07-29
toc: true
draft: false
description: "Vérifiez la passerelle et comparez les relevés LLDP aux deux extrémités d’une liaison avec le plan de câblage."
genre: ["CompTIA Network+", "N10-009", "Réseaux informatiques", "Cours de certification"]
tags: ["CompTIA Network+", "N10-009", "Outils réseau", "laboratoire réseau", "dépannage réseau", "préparation à l’examen"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Une illustration engageante de style dessin animé montrant un professionnel réseau utilisant avec confiance divers outils et commandes pour dépanner un réseau.
coverCaption: Renforcez vos compétences en dépannage réseau !
lastmod: 2027-01-02
archive-genres: ["Analyse WiFi", "Capture de paquets", "Certification CompTIA Network+", "Configuration réseau", "Dépannage réseau", "Outils réseau", "Réseautage", "Test de bande passante", "Utilitaires en ligne de commande"]
archive-tags: ["Analyseur de protocoles", "Analyseur NetFlow", "Analyseur WiFi", "arp", "Certification Network Plus", "Configuration des appareils", "Documentation et formation", "hostname", "ipconfig", "iperf", "netstat", "nslookup", "Outils logiciels réseau", "ping", "route", "Scanner IP", "Serveur TFTP", "show config", "show interface", "show route", "Tables de routage", "Testeur de vitesse de bande passante", "traceroute", "Émulateur de terminal"]
---

{{< section-alias "cliquez-ici-pour-revenir-à-la-page-du-cours-network-plus" >}}

[Cliquez ici pour revenir à la page du cours Network Plus](/network-plus-start)

Dans le domaine du réseautage, disposer des bons **outils logiciels réseau** et **outils en ligne de commande** peut faire une différence significative pour dépanner et gérer efficacement les réseaux. Que vous prépariez l'examen de certification CompTIA Network+ ou que vous cherchiez simplement à améliorer vos compétences en réseautage, comprendre ces outils et commandes est essentiel. Dans cet article, nous explorerons les principaux outils logiciels réseau et outils en ligne de commande que tout professionnel réseau devrait connaître.

## Outils et commandes pour diagnostiquer un réseau {#introduction}

Les professionnels du réseau s'appuient sur une variété d'outils logiciels et d'utilitaires en ligne de commande pour diagnostiquer les problèmes réseau, analyser le trafic réseau et configurer les appareils réseau. Ces outils aident à surveiller les performances du réseau, identifier les goulets d'étranglement et assurer un fonctionnement fluide du réseau. Découvrons quelques-uns des outils logiciels réseau et outils en ligne de commande les plus essentiels et largement utilisés dans l'industrie.

______

## Outils logiciels réseau

| Outil/Commande | Description |
|--------------|-------------|
| **Analyseur WiFi** | Un analyseur WiFi est un outil utilisé pour examiner et optimiser les réseaux sans fil. Il fournit des informations détaillées sur les points d'accès à proximité, la puissance du signal, les interférences de canal et d'autres métriques pertinentes. En utilisant un analyseur WiFi, les administrateurs réseau peuvent identifier les meilleurs canaux pour leurs réseaux sans fil, détecter les sources d'interférences et optimiser les performances WiFi. |
| **Analyseur de protocoles / Capture de paquets** | Un analyseur de protocoles (également appelé outil de capture de paquets) est utilisé pour capturer et analyser le trafic réseau au niveau des paquets. Il permet aux professionnels réseau d'inspecter les paquets réseau individuels, d'analyser les protocoles, de dépanner les problèmes réseau et de réaliser des évaluations de sécurité réseau. Les analyseurs de protocoles populaires incluent Wireshark et tcpdump, qui offrent des fonctionnalités étendues pour capturer et analyser les paquets réseau. |
| **Testeur de vitesse de bande passante** | Un testeur de vitesse de bande passante mesure la vitesse et la qualité d'une connexion internet. Il aide à évaluer les performances du réseau et à identifier les limitations potentielles de bande passante. Des outils comme Ookla Speedtest et Fast.com sont couramment utilisés pour mesurer les vitesses de téléchargement et d'envoi, la latence et d'autres métriques de performance réseau. |
| **Scanner de ports** | Un scanner de ports est un outil réseau utilisé pour découvrir les ports ouverts sur un système cible. Il permet aux administrateurs réseau d'évaluer la sécurité de leur réseau en identifiant les ports ouverts qui peuvent être vulnérables aux attaques. Nmap est un outil de scan de ports populaire et puissant qui peut scanner les ports ouverts, détecter les services en cours d'exécution sur ces ports et fournir des informations sur les vulnérabilités potentielles. |
| **Serveur Trivial File Transfer Protocol (TFTP)** | Un serveur Trivial File Transfer Protocol (TFTP) permet un transfert facile de fichiers entre appareils réseau. Il est couramment utilisé pour transférer des fichiers de configuration, des mises à jour de firmware et d'autres fichiers liés au réseau. Tftpd32 et SolarWinds TFTP Server sont des logiciels de serveur TFTP largement utilisés. |
| **Analyseurs NetFlow** | Les analyseurs NetFlow collectent et analysent les données de flux provenant des appareils réseau pour fournir des informations sur les modèles de trafic réseau, l'utilisation de la bande passante et les performances des applications. Ils aident à la surveillance réseau, à la planification de capacité et au dépannage. Des outils comme SolarWinds NetFlow Traffic Analyzer et PRTG Network Monitor offrent des capacités complètes d'analyse NetFlow. |
| **Émulateur de terminal** | Un émulateur de terminal permet aux professionnels réseau d'accéder et de gérer des appareils distants via des interfaces en ligne de commande (CLI). Il fournit une interface textuelle pour configurer et dépanner les appareils réseau. Les émulateurs de terminal populaires incluent PuTTY (pour Windows) et Terminal (intégré pour macOS et Linux). |
| **Scanner IP** | Un scanner IP est utilisé pour découvrir les hôtes et appareils actifs sur un réseau. Il scanne une plage d'adresses IP pour identifier les appareils actuellement en ligne. Advanced IP Scanner et Angry IP Scanner sont des outils de scan IP populaires qui fournissent des informations sur les appareils découverts, telles que l'adresse IP, l'adresse MAC et les ports ouverts. |

### Choisir le transfert pour préparer un équipement (objectif 1.4)

Un ancien point d’accès lit une image publique de démarrage par TFTP. Dans la capture autorisée, la première requête vise le port UDP 69. Le serveur répond depuis un port choisi pour ce transfert. TFTP ne fournit ni authentification de l’utilisateur ni chiffrement. Limitez l’exception à la lecture depuis le réseau d’approvisionnement. Transférez toute configuration contenant des identifiants par un service chiffré et authentifié. Avant de valider, vérifiez l’image attendue et confirmez que l’accès est refusé depuis un autre réseau. [Spécification de TFTP, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Outils en ligne de commande

| Outil/Commande | Description |
|--------------|-------------|
| **Ping** | La commande ping est un outil fondamental de dépannage réseau utilisé pour tester la connectivité entre les appareils. Elle envoie un message ICMP Echo Request à une adresse IP cible et attend une réponse ICMP Echo Reply. En analysant le temps de réponse du ping et le taux de réussite, les administrateurs réseau peuvent déterminer si un appareil est accessible et évaluer la latence du réseau. |
| **ipconfig / ifconfig / ip** | La commande ipconfig sous Windows, la commande ifconfig sous Linux et macOS, ainsi que la commande ip sur les distributions Linux modernes, sont utilisées pour afficher et configurer les interfaces réseau d’un appareil. Elles fournissent des informations sur les adresses IP, les masques de sous-réseau, les passerelles par défaut et d’autres paramètres des interfaces réseau. |
| **nslookup / dig** | La commande nslookup sous Windows et la commande dig sous Linux et macOS sont utilisées pour interroger les serveurs DNS (Domain Name System) et récupérer des informations sur les noms de domaine, les adresses IP et d’autres enregistrements DNS. Ces commandes aident à résoudre les problèmes DNS et à vérifier les configurations DNS. |
| **traceroute / tracert** | La commande traceroute sous Linux et macOS, et la commande tracert sous Windows, servent à tracer le chemin emprunté par les paquets d’un appareil source à un appareil de destination. Elle affiche les routeurs intermédiaires et leurs temps de réponse, aidant les administrateurs réseau à identifier la latence et les problèmes de routage. |
| **arp** | La commande arp affiche et modifie le cache du protocole ARP (Address Resolution Protocol), qui associe les adresses IP aux adresses MAC sur un réseau local. Elle aide à résoudre les problèmes de connectivité réseau et les conflits d’adresses MAC. |
| **netstat** | La commande netstat fournit des informations sur les connexions réseau, les ports à l’écoute et les statistiques réseau sur un appareil. Elle aide à surveiller l’activité réseau, identifier les ports ouverts et résoudre les problèmes réseau. |
| **hostname** | La commande hostname affiche le nom d’hôte d’un appareil. Elle est utile pour identifier les appareils dans un réseau et peut être utilisée dans diverses tâches d’administration réseau. |
| **route** | La commande route sert à afficher et modifier la table de routage d’un appareil. Elle affiche la table de routage IP, qui contient des informations sur les destinations réseau et leurs routeurs de saut suivant associés. Cette commande est cruciale pour résoudre les problèmes de routage réseau et configurer des routes statiques. |
| **telnet** | La commande telnet permet aux professionnels réseau d’établir une session en ligne de commande avec un appareil distant. Elle est couramment utilisée pour la gestion à distance, la configuration et le dépannage des appareils réseau. |
| **tcpdump** | La commande tcpdump est un outil puissant de capture de paquets disponible sous Linux et macOS. Elle capture les paquets réseau et permet une analyse détaillée du trafic réseau. Tcpdump offre de nombreuses options de filtrage pour se concentrer sur des protocoles ou conditions réseau spécifiques. |
| **nmap** | Nmap est un outil polyvalent de scan réseau utilisé pour la découverte d’hôtes, l’énumération des services et la détection de vulnérabilités. Il peut scanner de grands réseaux et fournit des informations détaillées sur les hôtes découverts, les ports ouverts et les services en cours d’exécution. |


______

## Commandes de base des plateformes réseau

En plus des outils en ligne de commande mentionnés précédemment, les administrateurs réseau utilisent souvent des commandes spécifiques à la plateforme pour gérer et dépanner les appareils réseau. Voici quelques commandes de base couramment utilisées :

| Outil/Commande | Description |
|--------------|-------------|
| **`show interface`** | La commande `show interface` affiche des informations détaillées sur les interfaces réseau d’un appareil. Elle fournit des statistiques, des paramètres de configuration et l’état opérationnel de chaque interface. Cette commande est utile pour diagnostiquer les problèmes liés aux interfaces et surveiller leurs performances. |
| **`show config`** | La commande `show config` sert à afficher la configuration d’un appareil réseau. Elle montre la configuration en cours d’exécution, y compris les paramètres des interfaces, les protocoles de routage, les listes de contrôle d’accès (ACL) et d’autres configurations spécifiques à l’appareil. Les administrateurs réseau utilisent souvent cette commande pour vérifier les configurations et résoudre les problèmes liés à la configuration. |
| **`show route`** | La commande `show route` affiche la table de routage d’un appareil réseau. Elle montre les routes apprises par l’appareil et les routeurs de saut suivant associés. Les administrateurs réseau s’appuient sur cette commande pour vérifier les informations de routage, résoudre les problèmes de routage et assurer un bon acheminement des paquets. |

**Configuration (5.5).** Dans le tableau, `show config` dépend de la plateforme. Sous Cisco IOS, `show running-config` affiche la configuration active et `show startup-config` celle enregistrée pour le démarrage. Un écart explique pourquoi une modification risque de disparaître au redémarrage.

**Commutateur (5.5).** L’examen cite `show mac-address-table`. De nombreux commutateurs Cisco utilisent `show mac address-table`. Comparez l’adresse MAC apprise, le VLAN et le port à l’affectation du port d’accès dans `show vlan`. Si le poste doit appartenir au VLAN 30 et que les deux vues placent son port dans le VLAN 20, vérifiez l’affectation avant de modifier les paramètres IP du poste.

______

## Considérations lors de l’utilisation des outils et commandes réseau

Bien que les outils logiciels réseau et les utilitaires en ligne de commande soient des ressources précieuses pour les professionnels réseau, il est important de garder à l’esprit quelques considérations :

### Revue de la configuration des appareils

Avant d’utiliser des outils et commandes réseau, assurez-vous de disposer des autorisations et des droits d’accès nécessaires aux appareils que vous gérez. Il est crucial de revoir les configurations des appareils et de comprendre l’impact potentiel de toute modification ou commande que vous exécutez.

### Tables de routage

Lors de l’analyse du trafic réseau ou du dépannage des problèmes de routage, comprendre la table de routage de vos appareils réseau est essentiel. La table de routage détermine comment les paquets sont acheminés dans un réseau, et disposer d’informations de routage précises et à jour est crucial pour une gestion efficace du réseau.

### Documentation et formation

Les outils logiciels réseau et les utilitaires en ligne de commande disposent souvent d’une documentation et de ressources de formation étendues. Profitez de ces ressources pour vous familiariser avec les fonctionnalités et capacités des outils que vous utilisez. Les candidats à l’examen CompTIA Network+ peuvent se référer aux objectifs officiels de l’examen CompTIA Network+ et aux supports d’étude pour une couverture approfondie des outils et commandes réseau.

## Séquence reproductible pour diagnostiquer un service

1. Vérifiez l’état de l’interface et l’adresse attribuée. (`ipconfig /all`, `ip addr`)
2. Testez la passerelle locale. (`ping <gateway-address>`)
3. Testez une destination IP autorisée sans faire appel au DNS. (`ping <approved-test-address>`)
4. Interrogez un résolveur connu et comparez la réponse DNS attendue. (`nslookup example.com`, `dig example.com`)
5. Consultez la table de routage et suivez le trajet. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Repérez les processus à l’écoute sur les ports locaux. (`netstat -ano`, `ss -tulpn`)
7. Définissez la question et le périmètre avant la capture de paquets. (Wireshark, `tcpdump`)

## Choisir l’outil selon la question

| Question à examiner | Premier outil | Vérification suivante |
|---|---|---|
| **Les paramètres locaux du poste sont-ils valides ?** | `ipconfig`, `ip`, `ifconfig` | Comparez l’adresse, le préfixe, la passerelle et le DNS au plan réseau. |
| **Existe-t-il une route vers la destination ?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Vérifiez le préfixe correspondant et le saut suivant. Tracez le trajet pour relever les sauts qui répondent. |
| **Le DNS répond-il ?** | `nslookup`, `dig` | Interrogez un résolveur connu et comparez la réponse à celle du serveur faisant autorité. |
| **Quel service écoute localement ?** | `netstat`, `ss` | Associez le port au processus et confirmez qui gère le service. |
| **Qu’est-ce qui a traversé l’interface ?** | Wireshark, `tcpdump` | Enregistrez une courte capture au format pcapng et consignez le filtre. |
| **Quels hôtes exposent le service ?** | Nmap | Limitez la vérification aux systèmes autorisés. |

Le troisième saut reste silencieux. Le quatrième et la destination répondent. Le trafic de cette trace a continué. Certains routeurs limitent les réponses ICMP. Testez le service demandé avant de signaler une panne. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Manuel officiel de Nmap](https://nmap.org/book/man.html). Consignez l’heure de l’observation, l’interface, l’adresse source, la destination, la commande et le résultat.

______

## Récapitulatif des outils de dépannage réseau {#conclusion}

Les outils logiciels réseau et les utilitaires en ligne de commande jouent un rôle essentiel dans le dépannage, l’analyse et la configuration des réseaux. En explorant et en comprenant ces outils, les professionnels réseau peuvent gérer et maintenir efficacement les réseaux, garantissant des performances et une fiabilité optimales. Que vous prépariez l’examen de certification CompTIA Network+ ou que vous souhaitiez améliorer vos compétences en réseau, maîtriser ces outils vous donnera les moyens de réussir dans votre parcours réseau.

## Références

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [Serveur TFTP SolarWinds](https://www.solarwinds.com/free-tools/free-tftp-server)
- [Objectifs de l’examen CompTIA Network+](https://www.comptia.org/certifications/network)
- [Référence des commandes Windows: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Référence des commandes Windows: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Manuel officiel de Nmap](https://nmap.org/book/man.html)
- [Objectifs actuels de CompTIA Network+ N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Comparer les protocoles de découverte des voisins (objectif 5.5)

LLDP est le protocole de découverte de couche liaison de l’IEEE, indépendant du constructeur. CDP est le protocole de découverte propriétaire de Cisco. Une fois activés, les deux annoncent aux voisins l’identité, le port et les capacités de l’équipement. Choisissez un protocole commun aux deux extrémités, vérifiez la correspondance des ports et appliquez la politique avant toute activation sur un segment non fiable.

### Vérifier une liaison montante aux deux extrémités {#verify-uplink-neighbor}

Le plan de câblage approuvé relie le commutateur A au commutateur B. Un relevé LLDP récent sur la liaison montante indique le commutateur C. Le commutateur C signale de son côté le commutateur A sur le port correspondant. Comparez les interfaces locales et les identifiants de ports distants annoncés avec le plan. Une entrée de voisin ancienne ou une seule étiquette de port apporte un élément moins probant.

Consignez l’écart de topologie et demandez au responsable réseau de suivre le câble prévu avant toute modification. Après correction, vérifiez que les deux commutateurs indiquent chacun le voisin et le port prévus. [Référence Cisco pour la supervision de LLDP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Interpréter les données d’alimentation et de résolution d’adresses (objectif 5.5)

**Alimentation.** Sur un commutateur PoE compatible, les commandes `show power` renseignent sur l’alimentation. Sur Cisco Catalyst, `show power inline` indique le budget, la consommation et l’état des ports. Sur 120 W, 110 W sont déjà attribués. Un nouveau point d’accès demande 15 W, soit 5 W de plus que les 10 W restants. Vérifiez la limite du port et le motif du refus avant de suspecter le câble.

**Voisins.** Sur un routeur compatible, comparez chaque adresse IPv4 à son adresse matérielle et à l’interface locale avec `show arp`. Après avoir joint SRV1 via R1, PC-A devrait connaître l’adresse MAC de sa passerelle locale. R1 résout celle du serveur sur le VLAN des serveurs directement connecté. Une entrée absente avant tout trafic prouve peu de chose. Recommencez après une tentative de connexion autorisée.

Si le simulateur ne gère pas le PoE, exercez-vous avec ces chiffres. Distinguez le calcul des résultats observés sur l’équipement.

### Choisir les indices d’une panne unidirectionnelle (objectif 5.5)

Le graphique montre des requêtes sans réponse. Le responsable du service confirme la réussite des transactions. Vérifiez le point d’observation avant de conclure à une perte de paquets.

| Question à poser | Vérification utile |
|---|---|
| La sonde a-t-elle enregistré les deux sens ? | Comparez les ports sources et les sens de recopie du commutateur au trajet documenté. Un port de destination saturé perd des copies même si le trafic de production passe. |
| Existe-t-il une copie dédiée de la liaison ? | Un dispositif d’accès de test (TAP) copie le trafic pour analyse. Certains séparent les deux sens sur des sorties distinctes. Vérifiez les deux entrées dans le relevé de supervision autorisé. |
| Le câble aboutit-il à la prise prévue ? | Un générateur de tonalité et une sonde repèrent le câble. Un testeur vérifie le câblage des conducteurs. Aucun ne détecte les interférences radio. |
| Le canal sans fil est-il occupé ? | Un analyseur Wi-Fi affiche les réseaux proches, les canaux et les niveaux de signal. Comparez ces données aux compteurs de temps d’occupation radio du point d’accès. Un test de vitesse mesure le débit sur le trajet choisi. |

**Décision.** Dans cet exemple, la sonde a enregistré uniquement le sens des requêtes. Signalez la lacune de supervision, puis comparez un échantillon bidirectionnel autorisé à la même transaction dans le journal applicatif. Ne conservez que les données autorisées.

## Étapes suivantes {#next-steps}

Poursuivez avec [Résoudre les problèmes réseau courants (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/), puis revenez au [cours Network+](/network-plus-start/).

## Atelier progressif, étape 26 : outils réseau

Ouvrez la [topologie commune](/network-plus-start/#laboratoire-progressif-n10-009) dans une copie isolée du simulateur. Enregistrez `26-before`.

**Objectif et tâches.** Créez un dossier de preuves horodatées en UTC. Relevez les adresses, le cache des voisins, les routes, les réponses DNS, les sockets et les tests de chemin. Ajoutez un flux autorisé et le résultat fourni pour SRV1. Notez la plateforme, la commande, le résultat attendu, celui observé et votre interprétation.

### Preuves attendues {#expected-evidence}

Conservez les sorties de commandes, les données de paquets, les compteurs ou les schémas qui étayent chaque résultat. Comparez les observations à la topologie et au plan d’adressage. Expliquez chaque écart avant de modifier l’état du laboratoire.

### Panne et rétablissement

Indiquez une mauvaise passerelle par défaut à PC-A. Vérifiez séparément la liaison locale, le chemin, le DNS et le service. Corrigez la passerelle, retestez le service et arrêtez la capture.

### Travail à remettre et critère de réussite

Remettez **`26-tool-transcript.txt`** avec l’objectif, les nœuds, le risque, le retour arrière, les preuves avant, pendant et après l’incident et la confirmation du nettoyage.

**Réussite :** Étayez le diagnostic avec des vérifications limitées au laboratoire. Indiquez les commandes exécutées et identifiez les relevés qui étayent le diagnostic. Répétez le test du service après le rétablissement et consignez le résultat.

[Étape précédente (en anglais)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Étape suivante](/network-plus/network-troubleshooting-methodology/)

### Procédure reproductible

Exécutez `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` et `nslookup app.lab.example` dans la console de PC-A sous Packet Tracer. Utilisez les commandes `show` de la topologie commune sur le routeur et le commutateur. Relevez les paquets en **mode simulation**. La ligne fournie `10.10.30.10 tcp/80 open http` décrit un service observé. La démonstration d’une vulnérabilité demande des preuves distinctes.

### Références de l’examen

- [Objectifs de l’examen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Objectifs en vigueur du N10-009, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
