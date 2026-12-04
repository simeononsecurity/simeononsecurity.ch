---
title: "Cryptographie post-quantique et RSA : quoi migrer et ce qui bloque encore le déploiement"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Comparez les risques quantiques pour RSA et AES, examinez les estimations d’attaque de RSA-2048 et planifiez une migration post-quantique autour de TLS, du support fournisseur et de FIPS 140-3."
genre: ["Cryptographie", "Cybersécurité"]
tags: ["cryptographie post-quantique", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "migration cryptographique"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Illustration éditoriale d’un anneau et d’un réseau de points reliés à côté d’un boîtier à semi-conducteurs"
coverCaption: ""
---

La **cryptographie post-quantique (PQC)** remplace les algorithmes à clé publique dont les fondements mathématiques seraient compromis par un ordinateur quantique suffisamment puissant. Le gain de sécurité vient du changement de problème difficile. RSA repose sur la difficulté à factoriser un grand entier. **ML-KEM**, la norme du NIST pour l’établissement post-quantique de clés, repose sur un problème de réseau pour lequel aucune attaque pratique n’est connue aux paramètres normalisés. Le chiffrement symétrique moderne comme AES remplit une autre fonction et reste dans la conception. [Présentation NIST de la cryptographie post-quantique](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [Feuille de route de transition du NIST](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 est vulnérable en théorie. Au 3 décembre 2026, aucune compromission vérifiée publiquement d’un module RSA-2048 généré correctement n’a été démontrée.** L’algorithme quantique existe. Les démonstrations publiques de matériel restent loin des calculs avec correction d’erreurs nécessaires pour une attaque complète. Des recherches assistées par l’IA ont réduit certaines estimations du travail requis. Ces progrès méritent de l’attention, même avant l’arrivée du matériel adapté. [Feuille de route de transition du NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Évaluation du BSI de décembre 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Recherche de circuits RSA-2048 assistée par l’IA](https://arxiv.org/abs/2611.31158)

Commencez par les **connexions qui transportent des informations qu’un attaquant voudrait voler aujourd’hui pour les déchiffrer plus tard**. Mettez à niveau l’établissement des clés sur chaque segment réseau pertinent, puis migrez l’authentification et la signature selon leurs propres parcours. Des normes et des logiciels existent déjà pour certains déploiements. Le blocage apparaît lorsqu’une application masque le réglage, qu’un pair ne peut pas négocier le groupe ou que le **module FIPS 140-3** requis ne propose pas de service approuvé pour l’opération.

## Points clés

- **RSA et les courbes elliptiques partagent une faiblesse quantique.** Des clés RSA plus grandes augmentent la marge de sécurité classique, mais conservent le problème de factorisation. L’algorithme de Shor s’applique aussi aux problèmes de logarithme discret qui sous-tendent les schémas courants Diffie-Hellman et à courbes elliptiques.
- **Une future compromission de RSA-2048 prendrait tout de même du temps.** Les estimations publiées pour certaines machines hypothétiques vont de quelques heures à quelques jours, avec de grandes différences d’architecture et d’hypothèses sur les ressources. AES fait face à une autre menace quantique : une accélération générale de la recherche de clés.
- **Une connexion sécurisée remplit plusieurs fonctions cryptographiques.** Une connexion TLS peut employer l’établissement hybride de clés ML-KEM, un certificat RSA ou ECDSA et AES-GCM pour les données en transit. Chaque choix répond à une question de sécurité différente.
- **FIPS 203 et FIPS 140-3 répondent à des questions différentes.** Le premier définit ML-KEM. Le second couvre les exigences de validation d’un module cryptographique précis. Confirmez l’opération approuvée pour la version, la plateforme et le mode exacts envisagés.
- **Appuyez-vous sur les preuves de négociation.** Une note de version indiquant qu’un navigateur, un répartiteur de charge, un VPN, une application ou un serveur prend en charge la PQC ne dit pas grand-chose d’une session tant que vous n’avez pas vérifié les deux extrémités et l’algorithme sélectionné.
- **Protégez dès maintenant les relations de confiance à long terme.** Les dossiers confidentiels sont une priorité à court terme, car les données interceptées restent conservées. Planifiez aussi tôt la migration des micrologiciels, des racines de certificats et des signatures d’artefacts, puisque le remplacement des clés de vérification prend du temps.

## Pourquoi la cryptographie post-quantique est-elle plus forte que RSA ?

### Le problème difficile change

RSA utilise un module formé par la multiplication de grands nombres premiers. Les ordinateurs classiques ne disposent pas de méthode générale pratique pour factoriser un module RSA correctement généré et de taille recommandée. Un **ordinateur quantique pertinent pour la cryptanalyse**, parfois abrégé CRQC, disposerait de ressources quantiques assez fiables pour exécuter l’algorithme de Shor sur de vrais paramètres cryptographiques. L’algorithme de Shor résout la factorisation d’entiers et les logarithmes discrets en temps polynomial dans le modèle quantique concerné. [NIST IR 8547, algorithmes vulnérables aux ordinateurs quantiques](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Passer de RSA-2048 à **RSA-3072** améliore la marge classique. Les recommandations du NIST sur la gestion des clés associent à ces tailles de module environ 112 et 128 bits de sécurité classique, respectivement. Aucune des deux modifications ne remplace l’hypothèse de difficulté de factorisation. **ECDH, ECDSA et EdDSA** utilisent des courbes elliptiques avec des clés publiques bien plus petites, mais l’algorithme de Shor s’applique aussi à leur problème sous-jacent de logarithme discret. [Recommandations du NIST sur la gestion des clés](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** remplace le problème sous-jacent par Module Learning With Errors. On peut se représenter son nom comme un grand ensemble d’équations structurées auxquelles s’ajoutent de petites erreurs. Retrouver les informations cachées à partir des données publiques demande de résoudre un problème différent de la factorisation de RSA ou du calcul d’un logarithme discret sur une courbe elliptique. **ML-DSA** s’appuie aussi sur des réseaux structurés, mais remplit une autre fonction cryptographique. **SLH-DSA** construit des signatures avec des fonctions de hachage et fournit une solution de signature approuvée issue d’une autre famille mathématique. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Ce que les processeurs quantiques actuels ont démontré

Un **qubit physique** est un élément matériel soumis au bruit. Un **qubit logique** encode des informations quantiques sur plusieurs qubits physiques afin que la machine détecte et corrige les erreurs pendant le calcul. La mesure pertinente est le nombre d’opérations logiques fiables que la machine maintient sur une grande opération. Un simple décompte des qubits ne tient pas compte des taux d’erreur, des opérations prises en charge ni du temps nécessaire pour terminer un circuit. [Recherche du NIST sur le calcul tolérant aux pannes à atomes neutres](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

En décembre 2026, des chercheurs de Quantinuum ont rapporté un **décodage des erreurs en temps réel et des opérations logiques universelles** sur Helios au moyen d’un code représentant huit qubits logiques sur 30 qubits physiques. L’expérience démontre une méthode de correction des erreurs pendant des opérations utiles sur un petit bloc codé. Une exécution complète de Shor exigerait un système bien plus vaste, capable de maintenir les opérations logiques requises et la correction d’erreurs pendant tout le calcul. Des expériences sur de petits entiers ou des circuits dont les réponses sont connues ne démontrent pas cette capacité. [Rapport matériel de Quantinuum](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Article expérimental](https://arxiv.org/abs/2612.02257)

### Combien de temps prendrait une attaque quantique contre RSA-2048 ?

**Le temps polynomial décrit l’évolution du travail selon la taille de l’entrée.** Pour une taille de clé précise, la machine exécute tout de même un circuit volumineux. La durée dépend de la vitesse de correction des erreurs, d’exécution des opérations logiques et de réaction aux mesures. Du matériel supplémentaire permet à une conception d’effectuer une partie du travail en parallèle. Des conceptions différentes produisent des estimations différentes pour une même taille de clé. [Article de Shor sur la factorisation](https://arxiv.org/abs/quant-ph/9508027) · [Estimation des ressources de Google pour RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Estimation publiée pour un module RSA-2048 | Qubits physiques modélisés | Durée d’exécution prévue |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Moins d’un million de qubits bruités | Moins d’une semaine |
| Pappalardo et collègues, 2026, conception compacte à cat qubits | Environ 23 000 cat qubits | 3,14 jours |
| Pappalardo et collègues, 2026, conception plus rapide à cat qubits | Environ 611 000 cat qubits | 1,25 heure |

Ce sont des **estimations des ressources de machines proposées**. Les deux études supposent un cycle de correction des erreurs d’une microseconde et un temps de réaction du contrôle de 10 microsecondes. Gidney utilise un code de surface et un taux d’erreur de porte de 0,1 %. Les configurations de cat qubits citées supposent une probabilité d’inversion de phase au niveau du circuit de 0,05 % et aucune inversion de bit. Les nombres bruts de qubits ne correspondent pas à des capacités équivalentes entre les conceptions. Ces estimations indiquent la durée possible d’une exécution une fois le matériel adapté disponible. Elles ne donnent aucune date de disponibilité de ce matériel. [Estimation de ressources de Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Estimations des ressources pour les cat qubits](https://arxiv.org/abs/2610.37839v2)

**Une exécution réussie cible un module.** La récupération de la clé privée d’un certificat RSA réutilisé toucherait chaque système reposant sur la même clé. Les autres clés générées indépendamment exigeraient des attaques distinctes. Les anciennes sessions TLS avec confidentialité persistante reposent aussi sur leurs propres échanges éphémères. Tenez compte de cette distinction lors de l’inventaire des clés de certificats partagées et des anciens transports de clés RSA. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Pourquoi AES reste dans la pile

**AES** protège de gros volumes de données au moyen d’une clé secrète partagée par les deux parties. Shor exploite la factorisation et les logarithmes discrets, les mathématiques des schémas classiques à clé publique. Pour AES, la menace quantique générique est **l’algorithme de Grover**, qui réduit, dans une recherche idéalisée de clé, le nombre d’essais d’environ `2^k` à `2^(k/2)` pour une clé de `k` bits. Il s’agit d’une accélération quadratique. Le coût de recherche continue de croître de façon exponentielle avec la longueur de clé. [Norme AES du NIST](https://csrc.nist.gov/pubs/fips/197/final) · [FAQ PQC du NIST sur l’algorithme de Grover](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Chiffrement symétrique | Recherche exhaustive classique, ordre de grandeur des essais | Recherche Grover idéalisée, ordre de grandeur des requêtes |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

La colonne de droite compte des **requêtes quantiques idéalisées**, en supposant une clé choisie aléatoirement et suffisamment de texte en clair et chiffré connus pour l’identifier. Pour estimer la durée, tenez compte d’un circuit AES réversible et de nombreuses itérations séquentielles avec correction des erreurs. Le NIST souligne aussi que la parallélisation de grandes recherches réduit l’avantage de Grover par rapport à une recherche classique parallèle. AES-256 offre une meilleure marge contre la recherche de clé lorsque votre profil la prend en charge ou l’exige. [FAQ PQC du NIST sur la recherche quantique pratique](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Exemple :** une archive chiffrée avec AES-256 dépend toujours de la façon dont le service protège sa clé AES. Si l’archive contient une clé enveloppée avec RSA, une future compromission de RSA pourrait révéler la clé et permettre un déchiffrement AES normal. Conservez le chiffrement des données et donnez la priorité à l’**échange ou à l’enveloppement de clé** vulnérable sur chaque parcours. [NIST SP 800-56B Rev. 2, transport de clés RSA](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Fonction cryptographique | Exemple actuel | Migration post-quantique |
|---|---|---|
| **Établir des clés de session** | ECDHE, DH classique ou transport de clés RSA dans les anciens systèmes | Utilisez un protocole vérifié qui prend en charge ML-KEM ou un établissement hybride de clés |
| **Prouver une identité ou une origine** | Signatures RSA-PSS, ECDSA ou EdDSA | Prévoyez la signature et la vérification compatibles avec ML-DSA ou SLH-DSA |
| **Chiffrer du trafic ou des fichiers** | AES avec un mode adapté, comme AES-GCM pour TLS | Conservez un chiffrement symétrique adapté et protégez l’établissement et le stockage de ses clés |

*Commencez par le modèle de menace. Avant de choisir un remplacement, identifiez l’opération à clé publique qui protège les données ou la décision de confiance.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Schéma montrant l’établissement de clés et la vérification d’identité comme opérations distinctes avant qu’AES ne protège les données de l’application" >}}

## Pourquoi migrer avant qu’un ordinateur quantique soit prêt ?

### Capturer maintenant, déchiffrer plus tard

Un tiers qui enregistre aujourd’hui les échanges chiffrés obtient **une copie du texte chiffré et des données publiques de négociation**. Si les parties utilisent uniquement l’établissement traditionnel de clés à clé publique, une future attaque quantique contre une négociation enregistrée mettrait les données transportées en danger. Même ECDHE éphémère, qui fournit la confidentialité persistante face à la compromission ultérieure d’une clé de signature à long terme, dépend encore de la sécurité de l’échange éphémère enregistré sur le réseau. Une **négociation hybride post-quantique** prise en charge réduit cette exposition précise sur le segment où les deux pairs la négocient. [Feuille de route de transition du NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Exemple illustratif :** un organisme de recherche transfère des résultats d’examen et leurs justificatifs en 2026. Ces dossiers restent sensibles pendant **15 ans**, jusqu’en 2041. Si les achats, les remplacements, les mises à jour et les tests de déploiement prennent **quatre ans**, le déploiement se termine en 2030.

Comparez **la durée de confidentialité des données plus le délai de migration** au temps incertain avant une attaque pratique. Des achats longs et des données sensibles conservées longtemps renforcent l’intérêt d’un démarrage précoce. [NIST IR 8547, calendrier de migration](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Données ou actif | Première question à poser |
|---|---|
| **Dossiers de patients ou de recherche** | Pendant combien de temps une transmission enregistrée révélerait-elle des informations sensibles ? |
| **Sauvegardes et exports** | Quel mécanisme à clé publique protège les clés AES des données stockées, et qui détient les anciennes copies ? |
| **Confiance du micrologiciel et du démarrage** | Combien de temps les appareils déployés accepteront-ils la racine de signature actuelle, et comment recevront-ils la nouvelle ? |
| **Contenu public à courte durée de vie** | Quelle session transporte des identifiants ou du trafic administratif authentifié avec le contenu public ? |

### Les signatures ont un calendrier différent

Une **clé de signature** protège l’intégrité et l’origine. Dès qu’un attaquant peut récupérer ou imiter l’opération privée de signature à partir de la clé publique, un vérificateur vulnérable risque d’accepter un micrologiciel ou un certificat falsifié. Les appareils qui resteront en service dix ans ont besoin d’un moyen pratique d’installer de nouveaux algorithmes de vérification et de nouvelles ancres de confiance. La signature actuelle des micrologiciels mérite une attention particulière même si le micrologiciel ne contient pas de données privées. [Feuille de route de transition du NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [Centre de ressources de la NSA sur la PQC](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Exemple détaillé :** une flotte vérifie ses micrologiciels avec une clé intégrée au premier étage du chargeur d’amorçage. Installer un nouveau signataire sur le serveur de compilation modifie la signature suivante, mais la flotte a toujours besoin d’un vérificateur compatible et d’une ancre de confiance. Concevez et testez **la mise à jour du vérificateur avant de désactiver l’ancien signataire**. Conservez des paquets de récupération signés et vérifiez le comportement de retour arrière, y compris si un appareil manque plusieurs cycles de mise à jour.

{{< youtube id="TRp1TyHHvoI" title="L’IA vient-elle de casser le chiffrement ?" enable="true" >}}

## Les normes NIST et ce que chacune remplace

**FIPS 203** spécifie ML-KEM, un **mécanisme d’encapsulation de clés** fondé sur les réseaux de modules. Une partie utilise la clé publique d’encapsulation d’un pair pour créer un texte chiffré et un secret partagé. Le pair récupère le même secret avec sa clé privée de désencapsulation. Un protocole authentifié dérive ensuite des clés de trafic à partir du secret partagé et utilise le chiffrement symétrique pour les données de l’application. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, recommandations pour les KEM](https://csrc.nist.gov/pubs/sp/800/227/final)

| Jeu de paramètres ML-KEM | Clé d’encapsulation | Texte chiffré |
|---|---:|---:|
| **ML-KEM-512** | 800 octets | 768 octets |
| **ML-KEM-768** | 1 184 octets | 1 088 octets |
| **ML-KEM-1024** | 1 568 octets | 1 568 octets |

*Les trois jeux produisent un secret partagé de 32 octets. Dans l’IR 8547, le NIST recommande ML-KEM-768 comme valeur par défaut générale. Suivez le profil nommé lorsqu’un contrat ou une politique applicable exige un autre jeu.* [FIPS 203, tableau 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** spécifie ML-DSA pour les signatures. Un signataire utilise une clé privée et publie une signature. Un vérificateur utilise la clé publique pour contrôler les octets signés. **FIPS 205** spécifie SLH-DSA, qui offre une diversité fondée sur les fonctions de hachage et des signatures plus grandes. Choisissez selon la politique, la taille des signatures, les performances de signature et de vérification, le modèle de confiance et la disponibilité des implémentations. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| Jeu de paramètres ML-DSA | Clé publique | Signature |
|---|---:|---:|
| **ML-DSA-44** | 1 312 octets | 2 420 octets |
| **ML-DSA-65** | 1 952 octets | 3 309 octets |
| **ML-DSA-87** | 2 592 octets | 4 627 octets |

*Ces tailles couvrent les clés et signatures brutes. Les certificats et les encodages de protocole ajoutent des octets.* [FIPS 204, tableau 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, identifiants de certificat ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, identifiants de certificat SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)

La **diversité des algorithmes** compte, car un nouveau résultat sur les réseaux structurés pourrait toucher plusieurs membres d’une même famille d’algorithmes déployée. Le NIST a retenu **HQC**, un KEM fondé sur les codes, pour le normaliser en tant que future solution de remplacement de ML-KEM. L’annonce de ce choix marque une étape vers une norme. Pour les achats de production, utilisez les normes publiées et les solutions validées autorisées par votre politique. [Sélection de HQC par le NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## TLS hybride, SSH, VPN et support des certificats

### Ce que protège le TLS hybride

**La RFC 10024** définit trois groupes hybrides d’accord de clés pour TLS 1.3. Le groupe couramment déployé `X25519MLKEM768` combine Diffie-Hellman éphémère X25519 et ML-KEM-768. TLS incorpore les deux secrets selon la construction décrite dans la RFC 9954. La protection prévue résiste à la défaillance d’un composant si l’autre reste sûr et si le protocole et l’implémentation respectent leurs hypothèses. La règle de repli hybride doit aussi être testée. Une connexion qui sélectionne uniquement X25519 n’inclut pas la contribution ML-KEM. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminologie hybride](https://www.rfc-editor.org/rfc/rfc9794.html)

**L’établissement de clés et l’authentification sont négociés séparément.** Un service utilisant un certificat RSA profite tout de même de l’établissement hybride des clés contre l’enregistrement passif d’une session. Une signature de négociation ou une chaîne de certificats classique reste importante pour évaluer un attaquant futur qui interagit avec la connexion ou usurpe l’identité d’un serveur. Consignez séparément le groupe négocié, la signature de négociation et la chaîne de certificats. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Graphique comparant des parts X25519 de 32 octets aux parts X25519MLKEM768 de 1 216 octets côté client et de 1 120 octets côté serveur" >}}

| Groupe d’échange de clés TLS | Part du client | Part du serveur |
|---|---:|---:|
| **X25519** | 32 octets | 32 octets |
| **X25519MLKEM768** | 1 216 octets | 1 120 octets |
| **SecP256r1MLKEM768** | 1 249 octets | 1 153 octets |
| **SecP384r1MLKEM1024** | 1 665 octets | 1 665 octets |

*La comparaison porte sur les charges utiles brutes des parts de clé.* Par rapport à une seule part X25519, l’hybride X25519 ajoute **1 184 octets côté client** et **1 088 octets côté serveur**. Les extensions, parts supplémentaires proposées, chaînes de certificats et en-têtes de transport ajoutent d’autres coûts. [Encodage des parts de clé TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, tailles des parts hybrides](https://www.rfc-editor.org/rfc/rfc10024.html)

### Là où le déploiement bloque

**La taille de connexion et la latence** doivent être mesurées séparément. Un ClientHello plus grand occupe parfois plusieurs segments TCP. Avec QUIC, la taille de l’annonce interagit avec celle des datagrammes UDP et avec la limite d’amplification du serveur avant la validation de l’adresse. D’anciens proxys ou dispositifs d’inspection risquent de mal gérer les messages plus grands ou des groupes inconnus. Mesurez **le taux de réussite, le groupe négocié, la latence de négociation, les tentatives et l’utilisation du processeur** sur des liaisons ordinaires et limitées. Une part plus grande ne révèle pas à elle seule le coût des allers-retours ni le débit soutenu. [Transport QUIC, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS pour QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Testez séparément les **sessions complètes et reprises**, et incluez 0-RTT si votre service accepte les données anticipées. Les données anticipées utilisent des clés dérivées du secret prépartagé avant que le serveur ne fournisse une nouvelle part. Une négociation complète avec un groupe hybride indique quel échange protège la négociation complète. Vérifiez le mode de reprise séparément lorsque vous mesurez la couverture. [TLS 1.3, négociation complète, reprise et 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** a ajouté ML-KEM, ML-DSA et SLH-DSA et a modifié le comportement TLS par défaut pour privilégier les groupes hybrides. Les notes de version d’OpenSSL indiquent que `X25519MLKEM768` et `X25519` sont proposés par défaut. Une application peut intégrer sa propre bibliothèque, figer la liste des groupes, charger un autre fournisseur ou terminer les connexions sur un proxy. Vérifiez le résultat du service en cours d’exécution sur des connexions représentatives. [Notes de version d’OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Documentation OpenSSL sur les groupes pris en charge](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**Le support des navigateurs ne représente que la moitié d’un déploiement TLS.** Chrome 131 a remplacé l’hybride Kyber provisoire par la variante ML-KEM définitive, avec un autre identifiant de groupe TLS. Le 3 décembre 2026, Mozilla a signalé une protection post-quantique pour **52 % des négociations TLS initiées par Firefox** et a cité la faible adoption côté serveur comme contrainte. Mesurez le pourcentage de sessions qui négocient l’établissement hybride des clés sur votre service. [Transition de Chrome vers ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Mise à jour de Mozilla sur le déploiement post-quantique](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** a ajouté `mlkem768x25519-sha256`, et **10.0** a fait de ce schéma le choix par défaut. Les deux pairs doivent toujours disposer d’une configuration compatible. OpenSSH **10.1** avertit par défaut lorsque l’échange de clés choisi n’offre pas de protection post-quantique. [Support post-quantique d’OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, spécification informative de l’échange hybride de clés SSH](https://www.rfc-editor.org/rfc/rfc10042.html)

Vérifiez séparément **l’authentification des hôtes et des utilisateurs SSH**. OpenSSH 10.6 a activé l’algorithme de signature hybride `ssh-mldsa44-ed25519`, et 10.6p2 a autorisé son utilisation comme algorithme de signature d’autorité de certification. Une mise à jour du seul échange de clés conserve la configuration de confiance des hôtes et utilisateurs. [Notes de version d’OpenSSH 10.6 et 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

Les **déploiements VPN** exigent des contrôles propres au protocole exact et à ses pairs. IKEv2 dispose d’un cadre permettant plusieurs échanges de clés et d’une autre extension pour combiner une clé prépartagée post-quantique. Ces RFC décrivent les capacités du protocole. Les options proposées par le VPN dépendent de la passerelle, du client, du provisionnement, des algorithmes sélectionnés, de l’accélération matérielle et du module cryptographique propre à la plateforme. [RFC 9370, échanges multiples de clés IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, clés prépartagées post-quantiques IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="La NSA vient de publier une alerte urgente sur le chiffrement" enable="true" >}}

### Un point de terminaison qui semble sécurisé peut cacher un segment classique

**Exemple :** un portail d’avantages sociaux négocie TLS hybride entre un navigateur et un nœud périphérique CDN. Le CDN termine la connexion du navigateur, puis ouvre une autre connexion vers l’origine du portail. L’enregistrement d’une session entre le nœud périphérique et l’origine, qui n’utilise que l’ECDHE classique, reste vulnérable à un déchiffrement ultérieur si un attaquant acquiert les capacités quantiques nécessaires. Vérifiez les réglages du nœud périphérique et de l’origine, puis incluez le trafic de la base de données, les sauvegardes et les autres parcours en aval au besoin. [Réglages TLS vers l’origine de Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Schéma de sessions TLS distinctes entre navigateur et nœud périphérique, puis entre ce nœud et l’origine, seule la première négociant l’établissement hybride des clés" >}}

### Le support des certificats exige sa propre migration

Les **identifiants d’algorithme X.509** permettent aux logiciels d’encoder et de reconnaître l’algorithme d’un certificat. La RFC 9881 définit les identifiants ML-DSA, la RFC 9909 couvre SLH-DSA et la RFC 9935 concerne les clés ML-KEM utilisées pour l’encapsulation. La publication d’un identifiant n’est qu’un élément. Les règles d’émission, magasins de confiance, outils d’autorité de certification, parties qui se fient au certificat, vérification de révocation, infrastructure de test et clients d’anciens systèmes d’exploitation définissent les limites réelles du déploiement. Démontrez l’inscription, le renouvellement, la révocation et la récupération sur votre flotte réelle avant d’imposer un nouveau profil de certificat. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Pourquoi la validation FIPS 140-3 prend plus de temps que le support logiciel

**FIPS 203 est devenu définitif en août 2024.** Le support de la bibliothèque, le certificat de validation d’un module couvrant l’implémentation et le support du produit dans une configuration approuvée sont des jalons distincts. Si la politique exige les trois, la date de déploiement dépend du dernier. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Preuve | Ce qu’elle vous indique |
|---|---|
| **FIPS 203, 204 ou 205** | L’algorithme et les jeux de paramètres normalisés par le NIST |
| **Programme de validation des algorithmes cryptographiques (CAVP)** | L’implémentation d’algorithme testée respecte les exigences applicables |
| **Certificat de module CMVP** | Un module cryptographique défini a satisfait aux exigences FIPS 140 dans des conditions documentées |
| **Guide de configuration du fournisseur et preuves d’exécution** | La version du produit utilise le module et effectue l’opération requise dans la configuration approuvée |

Les **limites du module** expliquent une grande partie de la différence. Un laboratoire examine un module précis, notamment ses rôles, services, gestion des paramètres de sécurité sensibles, autotests et environnement opérationnel. Le Cryptographic Module Validation Program examine le dossier du laboratoire. Un certificat peut comporter une réserve, couvrir certaines versions seulement ou mentionner un service que l’application utilisatrice n’appelle jamais. La **Security Policy** du module précise les conditions de déploiement. La documentation d’intégration du fournisseur doit expliquer comment le produit les respecte. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [Manuel de gestion du CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**L’identifiant du groupe hybride compte en mode approuvé.** La RFC 10024 place le secret partagé ML-KEM en premier dans `X25519MLKEM768`. Pour `SecP256r1MLKEM768` et `SecP384r1MLKEM1024`, le secret ECDHE vient en premier. La dérivation hybride approuvée décrite dans la RFC exige une implémentation certifiée pour le premier schéma. Vérifiez la politique de sécurité du module et les éventuelles exigences supplémentaires de votre organisation concernant les deux composants. [RFC 10024, section 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Ce que montrent les dates publiques

**OpenSSL 3.5** a livré le support PQC en avril 2025. Le certificat NIST **OpenSSL FIPS Provider 3.5.9 no 5586** donne une date de validation initiale au **13 novembre 2026** et répertorie les services approuvés ML-KEM, ML-DSA et SLH-DSA. Environ 19 mois séparent la première version de la bibliothèque et ce certificat de module. Pour attribuer cette durée, il faut des éléments distincts sur le développement du fournisseur, les tests en laboratoire et le temps passé par la demande en examen CMVP. [Annonce de la version OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [Certificat CMVP no 5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Politique de sécurité du module](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

Le **module cryptographique Sansec HSM, certificat no 5503**, porte une date de validation initiale au **25 août 2026** et répertorie des opérations approuvées pour ces trois familles d’algorithmes. Le défi des achats consiste à trouver un module validé qui couvre **l’opération, l’intégration et l’environnement exacts** dont votre produit a besoin. Par exemple, une opération de signature approuvée sur un HSM nécessite encore une autorité de certification compatible et un support applicatif suffisant. [Certificat CMVP no 5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

Le NIST a utilisé un **programme de validation transitoire à durée limitée** pour les anciens dossiers admissibles, avec une expiration du certificat après deux ans et une procédure de suivi définie. La date limite initiale de dépôt précédait le 1er janvier 2024, et celle de notification le 1er octobre 2024. Un nouveau module PQC en 2026 doit suivre la voie en vigueur prévue par les règles CMVP applicables. Demandez aux fournisseurs le certificat ou le statut réel, le périmètre prévu et la plateforme cible. [Transitions programmatiques du CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Modules en cours de traitement](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Schéma reliant une norme d’algorithme, une implémentation testée, un certificat de module, l’intégration du produit et une connexion de production négociée" >}}

### Que demander au fournisseur avant l’achat

1. **Identifiez le build exact.** Demandez le build du produit, la version du module cryptographique, le numéro du certificat et les plateformes couvertes par la politique de sécurité.
2. **Vérifiez le service précis.** Demandez quelles opérations approuvées couvrent l’encapsulation et la désencapsulation ML-KEM, l’établissement de clés dans le groupe hybride choisi, ou la signature et la vérification.
3. **Demandez une preuve d’exécution.** Demandez comment vérifier le mode approuvé et le groupe négocié. Contrôlez les deux extrémités et tout terminateur TLS intermédiaire.
4. **Examinez les réserves.** Confirmez les restrictions pertinentes concernant les sources d’entropie, les clés externes, les jeux de paramètres, les environnements d’exploitation approuvés et les mises à jour.
5. **Anticipez les retards.** Si la combinaison requise est toujours à l’étude, suivez cette dépendance d’achat ou de déploiement. Utilisez une configuration conforme en production et préparez les tests de compatibilité lorsque la politique le permet.

**Exemple :** un client soumis à une réglementation demande FIPS 140-3 pour une passerelle. Le fournisseur montre un certificat pour un autre build de module et une capture de négociation hybride sur un build de test. Demandez le certificat et la politique de sécurité du **build de production remis au client**, puis vérifiez le service hybride réel en mode approuvé.

## Ce que signifient les échéances gouvernementales en décembre 2026

La **version finale du NIST IR 8547** prévoit la dépréciation, après **2030**, de certains schémas de signature et d’établissement de clés vulnérables aux ordinateurs quantiques, puis leur interdiction dans les normes et recommandations du NIST après **2035**. Le rapport fixe des objectifs antérieurs pour les systèmes fédéraux plus prioritaires. Traitez ces dates comme des échéances de planification et des transitions de normes. Elles ne prédisent pas quand une attaque quantique deviendra pratique. [NIST IR 8547 final](https://csrc.nist.gov/pubs/ir/8547/final)

**L’Executive Order 14412 et le mémo OMB M-26-15** fixent un calendrier de migration fédérale américain plus serré. Le décret fixe au 31 décembre **2030** l’établissement post-quantique des clés, puis au 31 décembre **2031** les signatures numériques post-quantiques sur les actifs fédéraux à haute valeur et les systèmes à fort impact. Le mémo OMB met en œuvre la migration pour les systèmes visés, mais exclut les systèmes de sécurité nationale. Vérifiez quelle autorité s’applique avant d’utiliser une date dans un plan d’achat ou de correction. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

La section 6 du décret demande aussi au NIST de **réviser les processus CMVP pour accélérer la validation** dans les 180 jours suivant le 22 juin 2026. Cette directive n’élimine pas la dépendance du projet tant que le certificat de module nécessaire et la configuration du produit ne sont pas disponibles. [Executive Order 14412, section 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

Les **National Security Systems** suivent les recommandations applicables de la NSA et du CNSS, dont CNSA 2.0 pour les usages concernés. Le **2 décembre 2026**, la NSA a exhorté les propriétaires, opérateurs et fournisseurs de NSS à accélérer immédiatement la migration. Les recommandations soulignent l’inventaire cryptographique, les dépendances TLS et de confiance, les achats, les produits validés et la prise en charge des futurs changements d’algorithmes. Les autres organisations doivent déterminer leurs dates selon les contrats, les réglementations et la durée de conservation des données. [Avis de la NSA de décembre 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [Centre de ressources PQC de la NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Les géants de la technologie et la NSA lancent une alerte urgente sur le chiffrement" enable="true" >}}

## Ce que les recherches récentes signifient pour la sécurité au sens large

### Ce que l’IA a changé pour la menace RSA

**L’IA aide déjà les chercheurs à trouver de meilleurs circuits.** Un prépublication de Li et collègues, datée de novembre 2026, utilise un LLM pour rechercher de meilleures conceptions d’arithmétique quantique dans l’algorithme de Shor. L’équipe prévoit un circuit RSA-2048 nécessitant moins d’un milliard d’opérations Toffoli, un type de porte quantique utilisé pour estimer le coût du circuit. Le travail vérifie des composants de conception et estime le travail logique. Il ne rapporte ni l’exécution du circuit complet ni la récupération d’une véritable clé RSA-2048. [Li et collègues, compilation quantique RSA-2048](https://arxiv.org/abs/2611.31158)

**Les recherches assistées par l’IA pourraient réduire les ressources quantiques requises ou aider à trouver un raccourci classique.** Le deuxième résultat modifierait la menace même sans ordinateur quantique. Dans son évaluation du 3 décembre, le BSI allemand n’a constaté aucune menace immédiate et généralisée contre la cryptographie normalement déployée, d’après les informations disponibles. L’agence a averti que les progrès des mathématiques assistées par l’IA pourraient raccourcir les calendriers de migration actuels. Face à une affirmation de rupture de RSA, cherchez un module représentatif de 2 048 bits, des facteurs vérifiés indépendamment ou une démonstration équivalente valide, ainsi qu’un coût indiqué. Des clés générées avec faiblesse et des cas de test réduits répondent à des questions plus limitées. [Évaluation des risques du BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

La même exigence de preuve vaut pour les autres primitives. Anthropic a signalé en juillet 2026 une attaque améliorée sur **sept des dix tours d’AES-128**. AES-128 complet utilise les dix. De son côté, le NCSC britannique n’a trouvé aucune menace pratique contre **ML-KEM ou ML-DSA** normalisés dans les travaux théoriques récents sur les problèmes de réseau et a maintenu ses conseils de migration. Avant de modifier une décision de production, examinez l’algorithme concerné, les paramètres et le modèle de calcul. [Recherche d’Anthropic sur AES à nombre de tours réduit](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Évaluation du NCSC britannique sur la recherche post-quantique](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### Que se passerait-il si P = NP ?

**P vs. NP est une question ouverte en calcul classique.** En gros, P contient les problèmes de décision qui se résolvent en temps polynomial. NP contient les problèmes de décision dont les solutions proposées se vérifient en temps polynomial. Le problème de décision de la factorisation demande si un nombre possède un facteur non trivial inférieur à une limite donnée. Il est facile de vérifier un facteur proposé par division. Une méthode efficace pour répondre à ces questions par oui ou non permettrait aussi de réduire les limites jusqu’à trouver un facteur. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Énoncé formel du problème par Stephen Cook](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Une démonstration constructive et pratique de P = NP aurait des conséquences au-delà de RSA.** Une recherche générale efficace menacerait aussi d’autres hypothèses à clé publique et les clés symétriques, puisque l’on peut facilement vérifier une clé candidate par rapport à des textes clairs et chiffrés connus. Le temps polynomial seul ne donne pas une durée pratique pour les tailles de paramètres courantes. Une preuve de P ≠ NP établirait une séparation dans le pire cas, tout en laissant possible une factorisation efficace ou des attaques sur des problèmes cryptographiques particuliers. L’algorithme de Shor montre déjà pourquoi la menace quantique sur RSA n’exige pas de résoudre cette question classique. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich sur la complexité en cryptographie](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Article original de Shor](https://arxiv.org/abs/quant-ph/9508027)

**La sécurité dépend d’un inventaire qui franchit les frontières organisationnelles.** Une transaction commerciale peut passer par des navigateurs, des passerelles gérées, des services SaaS tiers et du stockage. Les navigateurs, services gérés et appareils réseau évoluent selon des calendriers différents. Consignez le responsable et les preuves à chaque frontière, puis prévoyez les renouvellements et remplacements dans les contrats fournisseurs.

**L’agilité algorithmique exige une définition opérationnelle.** Une liste d’algorithmes configurable aide à l’arrivée d’un nouveau primitif. La flotte a également besoin de capacité, de bibliothèques, d’ancres de confiance, de surveillance et de procédures de récupération pour évoluer en sécurité. Définissez l’agilité comme la **capacité démontrée à tester, déployer, mesurer et annuler un nouveau profil approuvé**. Conservez les anciens algorithmes uniquement lorsque la politique le permet et documentez la date de fin des exceptions. Un indicateur de fonctionnalité sans preuve de déploiement est un signal de préparation faible. [Feuille de route de transition du NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Centre de ressources PQC de la NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**La concentration crée de l’urgence sans exiger un remplacement précipité.** L’établissement hybride de clés réduit l’exposition à une faiblesse imprévue. Des approches mathématiques indépendantes, comme les signatures fondées sur le hachage, offrent d’autres choix aux défenseurs lorsque la politique et les contraintes produit le permettent. Changer plusieurs dépendances de confiance à la fois augmente le risque d’interruption. Migrez par parcours réseau et chaîne de vérification validés, en attribuant un responsable à chaque exception. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Le chiffrement des banques n’est pas cassé ! - Computerphile" enable="true" >}}

## Un plan de déploiement avec des contrôles mesurables

### 1. Inventoriez les décisions cryptographiques

Consignez **chaque point de terminaison, client, protocole, bibliothèque cryptographique, chaîne de certificats, signataire, magasin de clés, limite de module et durée de conservation des données pris en charge**. Incluez les tâches hors trafic interactif, comme les exports par lots, comptes de service, sauvegardes hors ligne, intégration des appareils et reprise après sinistre. Déterminez qui décide du profil cryptographique utilisé par chaque parcours. Collectez un état de référence avant de modifier les valeurs par défaut. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15, conseils sur l’inventaire et la migration](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Testez la confidentialité hybride sur un parcours contrôlé

Choisissez un service avec **un trafic sensible à longue durée de vie et des points de terminaison que vous contrôlez**. Vérifiez qu’un client et un serveur représentatifs négocient le groupe attendu, puis contrôlez chaque segment TLS. Ajoutez au même test un ancien client, une liaison contrainte et un intermédiaire. Consignez le groupe, le taux de réussite, le temps de négociation p95, les échecs et le comportement de récupération. Indiquez les mesures et les versions logicielles concernées. Testez séparément la configuration approuvée au besoin. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Testez séparément la confiance et les signatures

Dressez la liste des **signataires et vérificateurs** pour les certificats, logiciels, micrologiciels, démarrage, dépôts de paquets et dossiers signés en interne. Testez les nouvelles signatures dans un environnement de préproduction sur chaque vérificateur prévu, y compris le matériel ancien et les outils de récupération hors ligne. Établissez un plan de transition pour les clés, les ancres de confiance et les objets historiques signés. Pour les signatures avec état fondées sur le hachage, respectez les exigences de gestion d’état ou utilisez une solution approuvée adaptée au flux de travail. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Prévoyez la sortie des logiciels non pris en charge

Pour chaque dépendance sans support, suivez **le responsable, le jalon du fournisseur, l’impact sur la politique, les données concernées et la date de remplacement**. Fixez à chaque exception une expiration et un motif de clôture mesurable. Une limite cryptographique codée en dur dans un produit qui doit rester en service plusieurs années est une priorité d’achat.

| Contrôle de migration | Preuve à recueillir |
|---|---|
| **Interopérabilité** | Résultats de test montrant le groupe ou la signature sélectionné pour chaque paire de pairs requise |
| **Performances** | Réussite des connexions, latence p95, nouvelles tentatives, CPU et comportement du transport avant et après |
| **Conformité** | Certificat actif exact, politique de sécurité, service, environnement opérationnel et résultat du mode approuvé |
| **Continuité de confiance** | Comportement vérifié d’inscription, renouvellement, révocation, récupération du micrologiciel et retour arrière |
| **Exceptions héritées** | Responsable nommé, profil de repli autorisé, périmètre et date de retrait |

**Étape suivante :** choisissez le parcours réseau qui transporte les données sensibles pendant la durée la plus longue. Repérez le groupe actif d’établissement de clés sur chaque segment. Si le parcours reste classique, déterminez si le premier blocage vient d’un pair, d’un réglage produit, d’un protocole ou d’une exigence de validation. Planifiez en parallèle la migration des signatures et des ancres de confiance. Les deux plans exigent des preuves du système en production avant leur clôture.

Pour le contexte matériel et le modèle de calcul, consultez la [présentation des ordinateurs quantiques et de la cybersécurité](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Références

### Normes NIST, validation et politique de migration

- [FIPS 203, encapsulation de clé ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, signatures numériques ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, signatures numériques SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, exigences de sécurité pour les modules cryptographiques](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, recommandations sur les mécanismes d’encapsulation de clés](https://csrc.nist.gov/pubs/sp/800/227/final)
- [NIST IR 8547 final, transition vers les normes de cryptographie post-quantique](https://csrc.nist.gov/pubs/ir/8547/final)
- [Recherche de modules validés NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, protéger le pays contre les attaques cryptographiques avancées](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, mise en œuvre de la migration vers la cryptographie post-quantique](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Normes Internet

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, échange hybride de clés dans TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, groupes TLS hybrides post-quantiques et traditionnels](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, échange hybride ML-KEM et traditionnel de clés SSH](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA dans X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA dans X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM dans X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Matériel quantique et cryptanalyse

- [Algorithmes quantiques polynomiaux de Shor pour la factorisation et les logarithmes discrets](https://arxiv.org/abs/quant-ph/9508027)
- [Estimation de Gidney pour la factorisation de RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo et collègues, estimations des ressources RSA-2048 sur cat qubits](https://arxiv.org/abs/2610.37839v2)
- [Brown et collègues, décodage des erreurs en temps réel sur un processeur quantique](https://arxiv.org/abs/2612.02257)
- [Li et collègues, compilation assistée par l’IA pour factoriser RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Autres vidéos

- [L’IA vient-elle de casser le chiffrement ?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Les géants de la technologie et la NSA lancent une alerte URGENTE sur le chiffrement : « NE L’IGNOREZ PAS »](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [La NSA vient de publier une alerte urgente sur le chiffrement…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Le chiffrement des banques n’est pas cassé ! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
