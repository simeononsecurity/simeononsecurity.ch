---
title: "Que se passerait-il si RSA était cassé aujourd'hui ?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Découvrez ce qu'une attaque pratique contre RSA exposerait, quelles sessions TLS resteraient confidentielles et comment rétablir les certificats, les jetons et les systèmes de signature."
genre: ["Cryptographie", "Réponse aux incidents"]
tags: ["RSA", "compromission de clé cryptographique", "TLS", "confidentialité persistante", "PKI", "signature de code", "agilité cryptographique"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Un composant en céramique fissuré sur une carte électronique sombre parcourue de pistes bleues et ambrées."
coverCaption: ""
---

Si quelqu'un démontrait une méthode fiable et abordable pour retrouver des clés privées RSA à partir de clés publiques ordinaires, deux problèmes exigeraient une attention immédiate. **Les données enregistrées et protégées par le transport de clés RSA pourraient devenir lisibles. Les systèmes qui font confiance aux signatures RSA pourraient accepter de fausses identités, de faux jetons ou de fausses mises à jour.** Les anciennes sessions TLS qui utilisaient Diffie-Hellman éphémère resteraient confidentielles face à la seule récupération d'une clé RSA, à condition que l'échange soit resté sûr et que les secrets de session soient demeurés privés. [RFC 10015, transport de clés TLS obsolète](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Il s'agit d'un incident hypothétique. Dans son évaluation du 3 décembre 2026, le BSI allemand n'a relevé aucune menace immédiate et généralisée contre les déploiements cryptographiques habituels, selon les informations disponibles. La réponse ci-dessous suppose qu'une méthode de récupération de clés privées RSA a été vérifiée indépendamment et que son coût concerne les systèmes touchés. Pour comprendre comment un ordinateur quantique pourrait atteindre ce stade, consultez le [guide de migration vers la cryptographie post-quantique](/articles/post-quantum-cryptography-rsa-migration/). [Évaluation du BSI allemand de décembre 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## Qu'est-ce qui constituerait une attaque contre RSA ?

Il faut d'abord déterminer **quelles clés et opérations le résultat compromet**. Une clé publique RSA contient le module. Factoriser un module correctement généré à un coût pratique permettrait de retrouver les capacités de la clé privée. Cela toucherait le chiffrement RSA et les signatures RSA pour les tailles de clé concernées. Une erreur de bibliothèque dans le traitement d'un mode de chiffrement aurait une portée plus limitée. La fuite d'une clé privée désigne les systèmes qui partagent cette clé et la confiance qu'elle délègue. [RFC 8017, chiffrement et signatures RSA](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57, partie 1, compromission des clés](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Résultat signalé | Points à établir avant d'agir | Première réponse |
|---|---|---|
| Exposition d'une clé privée | Où la même clé et la confiance associée sont réutilisées | Remplacez la clé et retirez la confiance concernée |
| Défaut de bibliothèque ou de remplissage | Quelles versions, opérations et configurations sont exposées | Appliquez le correctif, désactivez le mode concerné et évaluez l'exposition de la clé |
| Récupération pratique de clés privées RSA | Quelles tailles de clé et distributions courantes sont touchées, et quel est le coût par clé | Prévoyez la suppression des dépendances RSA concernées dans les produits |

Une heure par clé resterait importante pour une autorité de certification, un émetteur de jetons ou un signataire de mises à jour. Une seule clé de confiance pourrait couvrir des milliers de systèmes. Le même coût n'a pas le même effet sur des clés générées indépendamment et réparties entre des services sans lien. Avant de traiter une démonstration comme une mesure de l'exposition à grande échelle, demandez **les ressources nécessaires par clé, le taux d'échec et la preuve d'une reproduction indépendante**. Changer le remplissage ou le hachage ne corrige pas une clé privée RSA récupérée. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Conseils du NIST sur la gestion des clés](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Quel trafic passé deviendrait lisible ?

### Transport de clés RSA dans les anciennes versions de TLS

Dans l'ancien TLS avec un échange de clés `TLS_RSA_*`, le client chiffre le secret prémaster avec la clé publique RSA du serveur. Si quelqu'un avait enregistré l'intégralité de la négociation et du trafic chiffré, la récupération ultérieure de la clé privée RSA exposerait les éléments servant à dériver les clés de trafic. Le chiffrement des données pouvait être AES-256. La faiblesse tient à la façon dont la session a obtenu la clé AES. **Remplacer le certificat du serveur aujourd'hui ne protégerait pas les captures précédentes.** La RFC 10015 déprécie le transport de clés RSA dans TLS 1.2 et DTLS 1.2. [RFC 10015, transport de clés RSA](https://www.rfc-editor.org/rfc/rfc10015.html)

### Diffie-Hellman éphémère avec authentification RSA

Dans une connexion TLS 1.2 `ECDHE_RSA`, Diffie-Hellman éphémère sur courbe elliptique établit le secret partagé et RSA authentifie l'échange. TLS 1.3 prend également en charge les signatures RSA pour l'authentification, tandis que ses négociations complètes à clé publique utilisent un échange de clés distinct. La récupération de la seule clé de signature RSA ne permettrait pas de retrouver le secret éphémère à partir de l'enregistrement. **Les connexions futures risquent l'usurpation d'identité si les clients continuent de faire confiance à l'authentification compromise.** Un attaquant aurait aussi besoin d'un moyen de se présenter comme un point de terminaison auprès de ces clients. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, authentification et confidentialité persistante](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Deux chemins TLS. Le transport de clés RSA expose le trafic enregistré après la récupération de la clé serveur. Diffie-Hellman éphémère protège le trafic passé contre la seule récupération RSA, tandis que les futures sessions authentifiées par RSA risquent l'usurpation d'identité." caption="Comparez l'établissement des clés et l'authentification pour chaque connexion enregistrée." >}}

Cette distinction concerne une **attaque limitée à RSA**. Un système quantique capable d'exécuter l'algorithme de Shor à une échelle suffisante menacerait aussi les logarithmes discrets utilisés par Diffie-Hellman traditionnel et les courbes elliptiques. Évaluez les sessions reprises et les données anticipées séparément des négociations complètes, car leurs propriétés d'établissement de clés diffèrent. Une session utilisant un établissement hybride de clés ML-KEM repose sur une autre dépendance de confidentialité, mais sa chaîne de certificats et les signatures de négociation doivent toujours être évaluées séparément. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, reprise et données anticipées](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, groupes TLS hybrides](https://www.rfc-editor.org/rfc/rfc10024.html)

### E-mails, sauvegardes et exports chiffrés

Les données stockées présentent une distinction similaire. Une archive chiffrée contient souvent le texte chiffré AES et une copie de la clé de données encapsulée pour chaque destinataire. **La récupération de la clé RSA d'un destinataire mettrait en danger chaque ancienne copie accessible encapsulée avec cette clé.** Consultez l'enveloppe ou l'enregistrement de gestion des clés pour connaître l'algorithme d'encapsulation réellement utilisé. S/MIME et CMS prennent en charge plusieurs mécanismes. Le format du fichier ne suffit donc pas à établir l'exposition. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM dans CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Si un tiers possède déjà l'ancienne clé encapsulée et le texte chiffré, réencapsuler votre copie ne rend pas la sienne inutilisable. Pour les données que vous contrôlez, utilisez de nouvelles clés de données avec un mécanisme d'encapsulation pris en charge et rechiffrez les données si les clés existantes ont pu être exposées. Appliquez vos exigences de conservation aux archives, aux sauvegardes immuables et aux preuves d'incident conservées. [NIST SP 800-57, partie 1, récupération et compromission des clés](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Quelles identités ne seraient plus fiables ?

### Sites Web et autorités de certification

Commencez par le **chemin de certification complet**. Une clé RSA finale authentifie un site précis ou un ensemble de noms. Une clé d'autorité de certification compromise a des effets plus larges, car les clients font confiance aux certificats émis sous l'autorité de cette AC, sous réserve des contraintes de nom et de politique applicables. Un certificat final doté d'une clé publique sur courbe elliptique peut encore dépendre d'une AC intermédiaire RSA ou d'une ancre de confiance RSA. Vérifiez chaque clé d'émetteur et la signature de négociation acceptée par le client. [RFC 5280, validation du chemin de certification](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, authentification des certificats](https://www.rfc-editor.org/rfc/rfc9846.html)

La compromission d'une seule clé finale nécessite généralement une nouvelle clé, la révocation et la réémission du certificat. **Une attaque à l'échelle de l'algorithme exigerait aussi des changements coordonnés de ce que les clients et les magasins de confiance acceptent.** Un nouveau certificat utilisant RSA concerné rétablirait la dépendance. Si l'AC compromise reste approuvée, remplacer uniquement un certificat de site légitime n'empêche pas les clients d'accepter un autre certificat valide émis par cette AC. Coordonnez les mesures relatives à l'AC et aux magasins de confiance, testez le chemin de remplacement sur la flotte réelle et tenez compte des systèmes utilisant l'épinglage de clés. [Exigences de base TLS du CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Un client fait confiance à une racine RSA et à une autorité intermédiaire RSA. L'autorité intermédiaire signe un certificat final ECDSA, ce qui laisse la connexion dépendante de RSA au niveau de l'émetteur." caption="L'algorithme de clé publique du certificat final n'est qu'une dépendance. Vérifiez aussi les clés d'émetteur et l'ancre de confiance." >}}

### Jetons API et accès administratif

Une API qui accepte `RS256` fait confiance aux signatures RSA des déclarations de jeton. Si la clé privée de l'émetteur était récupérable, un jeton falsifié pourrait réussir la vérification de signature auprès des services faisant toujours confiance à la clé publique correspondante. **Une courte durée de vie limite la période de validité d'un jeton volé.** Une clé récupérée permet toujours de signer de nouveaux jetons tant que les services l'acceptent. Identifiez chaque service qui accepte l'émetteur, cessez si nécessaire d'accepter la clé de signature et l'algorithme concernés, et vérifiez les clés mises en cache par les passerelles API et les applications. [RFC 7518, algorithmes JOSE](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, bonnes pratiques JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH distingue également l'authentification des hôtes et des utilisateurs de l'échange de clés de transport. `rsa-sha2-256` et `rsa-sha2-512` utilisent des clés RSA avec des fonctions de hachage plus robustes que l'ancien schéma de signature `ssh-rsa`. La récupération d'une clé RSA toucherait aussi ces signatures. Avant de déclarer un environnement sûr, vérifiez les clés d'hôte des serveurs, les clés utilisateur et les autorités de certification SSH de confiance. Donnez aux clients un moyen vérifié de recevoir les clés d'hôte de remplacement. [RFC 8332, signatures RSA dans SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, échange de clés SSH](https://www.rfc-editor.org/rfc/rfc9142.html)

### Logiciels, micrologiciels et signatures durables

Les mises à jour logicielles reposent sur les clés que les clients reconnaissent. Si un appareil fait confiance à une clé racine de signature RSA concernée, remplacer le signataire sur le serveur de compilation modifie la prochaine version, mais laisse inchangée la politique de vérification de l'appareil. Planifiez **la façon dont les vérificateurs installés recevront une nouvelle ancre de confiance et rejetteront les anciennes signatures** avant de compter sur le remplacement. Si toutes les clés autorisées pour cette transition sont compromises, le rétablissement peut exiger un canal de distribution ou de provisionnement indépendant. [Spécification de The Update Framework, clés racines et rétablissement](https://theupdateframework.github.io/specification/latest/)

Pour une ancienne version, conservez des artefacts reconnus comme fiables, leurs empreintes, les métadonnées signées et des enregistrements indépendants. Un horodatage n'aide que si sa propre chaîne de confiance et les preuves de l'heure restent fiables. Vérifiez la source de l'horodatage et la politique de validation des signatures historiques. [RFC 3161, protocole d'horodatage](https://www.rfc-editor.org/rfc/rfc3161.html) · [Conseils du NIST sur la gestion des clés](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Que doivent faire d'abord les intervenants ?

### 1. Confirmez le périmètre et conservez les preuves

Traitez le premier signalement comme une piste d'incident. Identifiez l'opération touchée, la plage de tailles de clés, les ressources nécessaires, la démonstration et l'évaluation indépendante. Distinguez ce que l'organisation a confirmé des questions encore ouvertes. Conservez **les métadonnées de négociation, les chaînes de certificats, les identifiants de clés de signature, les versions des magasins de confiance, les artefacts vérifiés et les journaux pertinents**. Limitez l'accès aux preuves conformément à votre politique de traitement des incidents. Les preuves historiques aident à évaluer la perte de confidentialité. Les configurations actuelles révèlent le risque d'usurpation d'identité. [NIST SP 800-61 Rev. 3, réponse aux incidents](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Hiérarchisez les actions selon l'exposition de la confiance et de la confidentialité

| Dépendance | Preuves à recueillir | Première mesure de confinement |
|---|---|---|
| AC RSA ou autorité de signature | Chemin de confiance, vérificateurs et clés déléguées | Coordonnez la révocation ou le retrait de confiance et établissez un remplacement vérifié |
| Signataire de jetons RSA | Identifiants de clés de l'émetteur et des vérificateurs, algorithmes acceptés, distribution des clés | Cessez d'accepter le signataire concerné et rétablissez un chemin de signature vérifié |
| Transport de clés RSA dans une ancienne version de TLS | Sessions négociées pour chaque liaison réseau et anciens identifiants des clés concernées | Supprimez le transport de clés RSA et évaluez l'exposition du trafic conservé |
| Clé de données encapsulée avec RSA | Copies de texte chiffré, clés des destinataires et conservation | Protégez les copies accessibles et renouvelez le matériel de chiffrement exposé |
| Signature de micrologiciel ou de paquets | Ancres de confiance des appareils, politique de mise à jour et mécanisme de rétablissement | Vérifiez une transition de confiance sûre avant de reprendre le parcours de mise à jour concerné |

Les priorités dépendent de **la confiance qui atteint le plus de systèmes et de la perte de confidentialité la plus difficile à inverser**. Un fournisseur d'identité doté d'un échange TLS hybride doit tout de même faire évaluer ses clés de signature de jetons. Donnez la priorité à une ancienne passerelle si les données qu'elle transportait restent sensibles pendant des années. Notez le responsable et les preuves requises pour clôturer chaque action. [NIST SP 800-57, partie 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Conseils du NIST sur l'agilité cryptographique](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Remplacez la confiance et testez le résultat sur des chemins réels

Choisissez les remplacements en fonction du problème confirmé. Si un résultat classique touche RSA et qu'une analyse indépendante confirme les algorithmes à courbe elliptique, une option de ce type déjà disponible pourrait contenir temporairement le risque pour une application dont les homologues sont compatibles. Si la menace touche aussi les logarithmes discrets, planifiez l'établissement de clés post-quantiques et l'authentification pour chaque protocole. **ML-KEM et ML-DSA ont des fonctions différentes.** Avant d'appliquer un remplacement, confirmez les groupes pris en charge, la chaîne de certificats, le module et le service cryptographiques approuvés lorsqu'ils sont requis, ainsi que le parcours de rétablissement. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Testez la réussite et l'échec. Vérifiez que le remplacement fonctionne avec les clients attendus, que les anciennes clés échouent, que la rotation atteint les vérificateurs en cache et que les clients incompatibles reçoivent un échec contrôlé. Testez séparément le parcours navigateur-vers-edge et edge-vers-origine. Après la mise à jour, consignez la politique configurée ainsi que l'algorithme négocié ou accepté par chaque client ou service testé. [Conseils du NIST sur l'agilité cryptographique](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Scénario d'incident détaillé

Une entreprise découvre trois dépendances à RSA dans son service de prestations. Le site client possède un certificat RSA TLS 1.3 et les sessions complètes examinées utilisaient ECDHE éphémère. Une ancienne passerelle acceptait le transport RSA statique pour un flux partenaire. Les passerelles API de la même entreprise acceptent des jetons d'un émetteur RSA. Supposez qu'une récupération pratique des seules clés RSA a été confirmée et qu'aucun secret de session n'a fui.

1. **Les intervenants chargés des identités** remplacent le signataire des jetons et retirent l'ancienne clé de chaque vérificateur. Dans un environnement contrôlé, ils testent le rejet d'un jeton de test conservé en interne et signé avec la clé retirée.
2. **Les intervenants Web** remplacent la confiance dans le certificat concerné et vérifient les chaînes obtenues et les algorithmes de négociation sur les clients pris en charge. Les sessions ECDHE enregistrées restent hors de l'évaluation du déchiffrement historique découlant de la seule récupération RSA.
3. **Les intervenants chargés des données** identifient les périodes et les clés utilisées par l'ancien flux partenaire. Ils désactivent l'ancien échange et évaluent quels transferts enregistrés exposeraient des données sensibles.

Les trois dépendances impliquent RSA, mais les preuves de clôture diffèrent. Une équipe vérifie **le rejet de la clé de l'émetteur**, une autre vérifie **le parcours d'authentification actif**, et la troisième consigne **l'exposition historique**. Séparez ces conclusions dans le registre d'incident. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Ce que cela signifie pour vous

Si vous utilisez un service concerné, suivez son avis vérifié et appliquez les mises à jour du navigateur, du système d'exploitation et des applications par des canaux de distribution fiables. Si le service confirme l'exposition d'identifiants, modifiez-les en suivant sa procédure de rétablissement vérifiée. Si des messages contradictoires signalent une mise à jour de sécurité urgente, contactez le fournisseur ou le service par un moyen connu avant d'agir.

Si vous exploitez un service, choisissez une transaction critique et consignez **chaque clé qui établit la confidentialité, authentifie la connexion, signe l'identité ou vérifie une mise à jour logicielle**. Notez qui contrôle chaque vérificateur et comment celui-ci reçoit un remplacement. Testez le changement tant que vous disposez d'un parcours de mise à jour fiable. La préparation la plus utile consiste à prouver que le système acceptera la nouvelle confiance et rejettera l'ancienne. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Conseils du NIST sur l'agilité cryptographique](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Références

- [RFC 8017, spécifications de la cryptographie RSA](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, abandon des échanges de clés TLS 1.2 et DTLS 1.2 obsolètes](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, profil Internet des certificats X.509 et des listes CRL](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57, partie 1, révision 5, gestion des clés](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, recommandations de réponse aux incidents](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, guide de transition post-quantique](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, considérations sur l'agilité cryptographique](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
