---
title: "CompTIA SecAI+ CY0-001 : Fondamentaux de l’IA et vérification de la provenance"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Vérifiez les révisions des sources récupérées et les éléments qu’atteste la provenance signée d’un contenu multimédia."
genre: ["Cours CompTIA SecAI+", "Concepts de l'IA", "Apprentissage automatique", "Apprentissage profond", "Grands modèles de langage", "IA générative", "Gestion des données", "Sécurité de l'IA", "CY0-001", "Intelligence artificielle"]
tags: ["CompTIA SecAI+", "CY0-001", "apprentissage automatique", "apprentissage profond", "transformeurs", "IA générative", "grands modèles de langage", "petits modèles de langage", "ingénierie des invites", "invites système", "ajustement fin", "quantification", "élagage", "génération augmentée par récupération", "plongements", "stockage vectoriel", "traçabilité des données", "provenance des données", "intégrité des données", "cycle de vie de l'IA", "humain dans la boucle", "fondamentaux de l'IA"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Un centre de données futuriste rempli de rangées de baies de serveurs lumineuses et d'écrans holographiques, sur fond sombre avec des accents bleus et verts vifs."
coverCaption: "Maîtrisez les fondamentaux de l'IA derrière l'examen CY0-001"
---

[Cliquez ici pour revenir à la page du cours CompTIA SecAI+ (en anglais)](https://simeononsecurity.com/secai-plus-start/)

**Les concepts de base de l'IA liés à la cybersécurité** représentent **17 %** de l'examen **CompTIA SecAI+ (CY0-001)**. Ce domaine construit le vocabulaire commun dont vous avez besoin avant de pouvoir sécuriser l'IA ou l'utiliser pour défendre un réseau. *Vous ne pouvez pas protéger un système que vous ne comprenez pas, alors maîtrisez d'abord ces termes. Tous les domaines suivants les supposent.*

L'IA n'est pas magique. C'est de la statistique, des données et de la puissance de calcul qui travaillent ensemble. Une fois que vous voyez comment les modèles apprennent, comment les invites les orientent, comment la qualité des données façonne leur comportement et comment un modèle traverse son cycle de vie, les risques de sécurité deviennent évidents et les défenses prennent sens. Ce domaine comporte trois objectifs : comparer les types et techniques d'IA, expliquer la sécurité des données pour l'IA et expliquer la sécurité tout au long du cycle de vie de l'IA.

## Fondements de l'IA et de l'apprentissage automatique

Le domaine s'emboîte en couches. Chaque couche interne est une approche plus précise pour construire des systèmes qui imitent le raisonnement humain.

| Terme | Ce que cela signifie |
|------|---------------|
| **Intelligence artificielle (IA)** | Tout système qui imite le raisonnement ou la prise de décision humaine |
| **Apprentissage automatique (ML)** | Systèmes qui apprennent des motifs à partir des données au lieu de suivre des règles explicites |
| **Apprentissage profond** | Apprentissage automatique qui utilise des réseaux de neurones à plusieurs couches pour modéliser des motifs complexes |
| **IA générative** | IA qui crée du contenu nouveau comme du texte, des images, de l'audio ou du code |
| **Apprentissage statistique** | Tirer des inférences des données avec des méthodes statistiques plutôt qu'avec une logique écrite à la main |

*L'apprentissage statistique sous-tend tout l'apprentissage automatique. Quand vous voyez une question sur la façon dont un modèle « apprend », la réponse est presque toujours l'extraction de motifs à partir des données, pas des règles programmées.*

## Architectures de modèles clés

Quelques conceptions précises alimentent l'IA moderne, et l'examen attend de vous que vous les distinguiez.

- Un **transformeur** est l'architecture de réseau de neurones derrière les modèles de langage modernes. Il utilise un mécanisme d'attention pour pondérer la relation entre les parties de l'entrée, ce qui lui permet de bien gérer un contexte long.
- Un **réseau antagoniste génératif (GAN)** associe deux réseaux concurrents. Un générateur crée de fausses données et un discriminateur les juge, et le générateur s'améliore jusqu'à ce que le discriminateur ne distingue plus sa sortie de données réelles.
- Le **traitement automatique du langage naturel (NLP)** est l'ensemble des techniques qui permettent aux machines de comprendre, d'interpréter et de produire le langage humain.
- Un **grand modèle de langage (LLM)** est un modèle NLP entraîné sur d'immenses corpus de texte pour générer et raisonner sur le langage.
- Un **petit modèle de langage (SLM)** est un modèle compact ajusté pour l'efficacité et l'usage sur appareil, là où le coût, la latence et la confidentialité comptent.

*Les GAN sont le moteur des hypertrucages, qui reviennent au domaine 3. Retenez l'association générateur contre discriminateur.*

## Techniques d'entraînement des modèles

La façon dont un modèle apprend détermine les données dont il a besoin et les endroits où il peut se tromper.

| Méthode | Comment il s'entraîne |
|--------|---------------|
| **Apprentissage supervisé** | Apprend à partir de paires entrée-sortie étiquetées |
| **Apprentissage non supervisé** | Trouve une structure et des groupes dans des données non étiquetées |
| **Apprentissage par renforcement** | Apprend à partir de récompenses et de pénalités en interagissant avec un environnement |
| **Apprentissage fédéré** | S'entraîne localement et partage les mises à jour du modèle pour agrégation au lieu de regrouper régulièrement les enregistrements d'entraînement bruts |

L'apprentissage fédéré réduit les transferts réguliers de données brutes, mais il ne garantit pas la confidentialité. Les mises à jour du modèle et le modèle entraîné peuvent révéler des informations sur les participants. Évaluez le flux de données, appliquez des protections adaptées comme l'agrégation sécurisée lorsque c'est nécessaire, et testez le risque pour la vie privée. Voir [l'analyse de NIST sur les attaques contre la vie privée dans l'apprentissage fédéré](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Après l'entraînement de base, vous adaptez et réduisez le modèle pour la production :

- **L'ajustement fin** ajoute un entraînement supplémentaire pour adapter un modèle préentraîné à une tâche ou un domaine précis.
- **L'élagage** supprime les poids inutiles pour réduire un modèle sans perte majeure de précision.
- **La quantification** réduit la précision numérique des poids pour économiser de la mémoire et aller plus vite.
- **La validation du modèle** teste un modèle entraîné sur des données mises de côté pour confirmer qu'il généralise au lieu de mémoriser.
- Une **époque** est une passe complète de l'ensemble des données d'entraînement dans le modèle.

### Comparer un modèle plus petit à un modèle de référence

Une équipe veut accélérer le classement des tickets. L’**élagage** supprime certains paramètres ou structures. La **quantification** réduit la précision numérique. Mesurez les deux techniques sur le matériel prévu. Aucune ne garantit une accélération ni le maintien de l’exactitude pour les classes rares.

Pour l’**objectif 1.1**, comparez les modèles sur les mêmes cas réservés. Si la référence détecte 19 tickets urgents sur 20 et le petit modèle 15, le rappel passe de 95 % à 75 %. *Si vous exigez un rappel minimal de 90 % pour les tickets urgents, écartez le petit modèle même si l’exactitude globale augmente.*

## Ingénierie des invites

Vous orientez le comportement d'un modèle par les invites et les rôles que vous lui donnez, sans le réentraîner.

- Une **invite système** définit le rôle, les règles et les contraintes du modèle avant l'arrivée de toute entrée utilisateur.
- Une **invite utilisateur** est l'entrée qu'une personne fournit pendant la conversation.
- Un **rôle système** attribue la persona ou la fonction que le modèle doit adopter, comme un réviseur de sécurité strict ou un tuteur utile.
- Un **modèle d'invite** est une structure réutilisable et paramétrée pour des entrées et des sorties cohérentes. Ce n'est pas une frontière d'autorisation.

Le nombre d'exemples que vous incluez dans l'invite façonne aussi la réponse :

| Technique | Exemples fournis |
|-----------|----------------|
| **Invite zéro exemple** | Aucun, le modèle s'appuie sur son entraînement antérieur |
| **Invite à un exemple** | Un seul exemple à suivre |
| **Invite à plusieurs exemples** | Plusieurs exemples pour établir le motif |

Les modèles d'invite et les invites système orientent le comportement. Appliquez les autorisations d'accès et d'outils en dehors du modèle. Testez les entrées non fiables pour détecter une tentative de contournement des instructions.

### Vérifier ce que le modèle copie des exemples (objectif 1.1)

Le résumé d’un ticket exige le champ `owner`. L’instruction système demande `unknown` si le ticket ne nomme aucun responsable. Gardez le même modèle, la même règle et le même ticket inédit pour chaque comparaison. Dans les réponses fournies, l’invite sans exemple retourne `unknown`. Avec un exemple, le modèle copie `NetOps` malgré l’absence de responsable. Deux exemples, avec et sans responsable, donnent `unknown` pour cet enregistrement. Validez la première et la troisième réponse. Testez les deux situations sur de nouveaux tickets avant de retenir le modèle d’invite.

## Traitement des données pour l'IA

Les modèles valent ce que valent leurs données, alors vous les gérez et les vérifiez à chaque étape.

- **Le nettoyage des données** corrige ou supprime les enregistrements inexacts, incomplets et en double.
- **La vérification des données** confirme que les données sont correctes et adaptées à l'usage avant l'entraînement.
- **La traçabilité des données** documente le parcours des données depuis l'origine à travers chaque transformation.
- **La provenance des données** établit d'où viennent les données à l'origine et comment elles ont été produites.
- **L'intégrité des données** garantit que les données sont exactes et non altérées tout au long de leur vie.
- **L'augmentation des données** agrandit un jeu de données en créant des copies modifiées d'enregistrements existants.
- **L'équilibrage des données** ajuste les proportions de classes pour que le modèle ne soit pas biaisé vers les classes majoritaires.

*La traçabilité et la provenance se confondent souvent. La provenance est l'origine, la traçabilité est le parcours complet, y compris chaque changement en cours de route.*

**Éviter les fuites entre ensembles (1.2 et 1.3).** Regroupez les enregistrements par incident avant de séparer entraînement, validation et test. Pour cette comparaison, réservez l’augmentation des données et le rééquilibrage des classes à l’entraînement. Conservez des fréquences de classes réalistes pour l’évaluation finale. Si deux versions du même ticket figurent dans des ensembles différents, refaites les groupes et recommencez l’évaluation.

## Types de données

Les données prennent trois formes, et la forme détermine la façon dont vous les stockez et les traitez.

| Type | Structure | Exemple |
|------|-----------|---------|
| **Structurées** | Schéma rigide de lignes et de colonnes | Une table de base de données relationnelle |
| **Semi-structurées** | Balises ou clés mais pas de schéma fixe | JSON, XML ou fichiers journaux |
| **Non structurées** | Aucun modèle prédéfini | Texte libre, images, audio ou vidéo |

## Ancrage avec le RAG

Pour garder des sorties exactes et à jour, vous ancrez un modèle dans des connaissances externes fiables au lieu de vous fier uniquement à ce qu'il a mémorisé pendant l'entraînement.

- La **génération augmentée par récupération (RAG)** récupère des documents pertinents au moment de la requête et les fournit au modèle pour que sa réponse s'appuie sur vos sources fiables.
- Les **plongements** sont des représentations vectorielles numériques des données qui capturent le sens, de sorte que les éléments similaires sont proches dans l'espace vectoriel.
- Le **stockage vectoriel** est une base de données de plongements qui permet une recherche de similarité rapide pour trouver le contenu le plus pertinent pour une requête.
- Le **filigrane** intègre un marqueur caché et détectable pour identifier un contenu généré par IA ou pour marquer un modèle.

**Que signifie l’absence de filigrane (1.2) ?** Un détecteur ne trouve aucune marque dans une copie compressée d’une vidéo de formation. Notez « aucune marque détectée » et demandez l’original et le relevé de provenance. Un générateur hors du dispositif de marquage ou une erreur de détection donnerait le même résultat. [Guide du NIST sur la provenance signée](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) explique comment les modifications influencent la détection.

*Le RAG réduit les hallucinations en donnant au modèle des faits à citer, mais les documents récupérés deviennent une nouvelle surface d'attaque. Des documents sources empoisonnés se retrouvent directement dans la réponse.*

### Vérifier ce qu’atteste une provenance signée {#verify-signed-media-provenance}

Une personne chargée de la revue reçoit deux copies d’une vidéo de formation synthétique. Pour la copie A, l’outil de vérification confirme que le relevé de provenance signé correspond au fichier et que le signataire figure sur la liste des éditeurs autorisés. Le relevé décrit une scène mise en scène. La copie B a été compressée et chargée séparément. Aucun relevé de provenance n’est disponible pour cette copie.

Pour A, consignez le lien vérifié, le signataire autorisé et la mise en scène indiquée dans le relevé. Pour B, laissez la provenance à vérifier et demandez l’original ou un lien documenté avec la version approuvée. Exigez des éléments indépendants avant de considérer l’une des vidéos comme une preuve d’un événement réel. [Guide du NIST sur la provenance signée](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## Le cycle de vie sécurisé de l'IA

La sécurité n'est pas une étape que vous ajoutez à la fin. Vous l'intégrez à chaque étape du cycle de vie de développement du modèle, de la première question métier à la maintenance continue.

| Étape | Ce qui se passe | Priorité de sécurité |
|-------|--------------|----------------|
| **Cas d'usage métier** | Définir le problème et confirmer qu'il répond à des besoins réels | Aligner le projet sur les objectifs de l'entreprise avant de dépenser |
| **Collecte des données** | Rassembler les données à partir desquelles le modèle apprendra | Vérifier la fiabilité et l'authenticité de chaque source |
| **Préparation des données** | Nettoyer, étiqueter, équilibrer et transformer les données | Protéger l'intégrité et retirer tôt les champs sensibles |
| **Développement ou sélection du modèle** | Construire ou choisir le modèle | Évaluer les modèles et bibliothèques tiers pour le risque de chaîne d'approvisionnement |
| **Évaluation du modèle** | Mesurer la précision, le biais et la robustesse | Tester avec des entrées adverses, pas seulement des données propres |
| **Déploiement** | Mettre le modèle en production | Appliquer des contrôles d'accès, des garde-fous et le chiffrement |
| **Validation** | Confirmer que le modèle déployé se comporte comme prévu | Vérifier qu'il généralise et respecte les exigences en production |
| **Surveillance et maintenance** | Observer le modèle en direct dans le temps | Détecter la dérive, les abus, les pics de coût et la baisse de précision |
| **Rétroaction et itération** | Réinjecter les résultats du monde réel dans l'amélioration | Protéger la boucle de rétroaction contre l'empoisonnement et la déformation |

*L'examen formule beaucoup de questions comme « à quelle étape faut-il appliquer ce contrôle ? ». Rattachez chaque contrôle à son étape du cycle de vie plutôt que de mémoriser les contrôles isolément.*

Quand vous choisissez vos sources de données, deux qualités comptent le plus :

- **La fiabilité** signifie que la source est fiable et exempte d'enregistrements malveillants ou de faible qualité.
- **L'authenticité** signifie que les données sont véritables et n'ont pas été falsifiées ou modifiées en transit.

## Conception d'IA centrée sur l'humain

Une IA responsable garde les personnes aux commandes des décisions lourdes de conséquences. Les objectifs listent trois niveaux d'implication humaine.

- **L'humain dans la boucle** place une personne dans le chemin de décision pour examiner ou approuver des sorties d'IA précises avant qu'elles prennent effet.
- **La supervision humaine** est la surveillance globale et continue du comportement et des résultats du système.
- **La validation humaine** demande à une personne de confirmer qu'une sortie de modèle est correcte avant qu'on lui fasse confiance ou qu'on agisse dessus.

*Utilisez l'humain dans la boucle quand une décision individuelle doit être validée, et la supervision humaine quand vous gouvernez le système dans son ensemble. La distinction apparaît dans ce domaine comme dans le domaine 4.*

## Interpréter les résultats de l’IA sans exagérer

Les concepts se recoupent sans former de hiérarchie stricte. L’apprentissage statistique regroupe de nombreuses méthodes et englobe souvent l’apprentissage automatique. L’IA générative désigne une famille de tâches. Les transformeurs et les GAN sont des architectures. Un système génératif peut se passer des deux.

Un LLM produit une suite probable à partir de l’entrée et des paramètres appris. La fluidité ne prouve ni raisonnement correct, ni actualité des faits, ni accès à une source autorisée. Évaluez la réponse selon la tâche, les preuves et les conséquences avant de vous y fier. Une invite ou un rôle modifie les consignes sans imposer les droits d’accès ni la confidentialité.

Le RAG ajoute du contenu récupéré au contexte sans garantir l’exactitude ni les citations. Vérifiez le propriétaire des sources, leur actualité, les droits et la qualité de récupération. Traitez le texte comme une entrée non fiable car il risque de contenir des consignes malveillantes ou des faits manipulés. Vérifiez les autorisations dès la récupération et exigez des renvois à des passages précis si des preuves sont nécessaires.

La validation sur données réservées mesure la généralisation avant diffusion. En production, vérifiez si la configuration correspond au modèle approuvé, si le comportement dérive et si des utilisateurs obtiennent des réponses dangereuses. Consignez la répartition des données, les conditions et le seuil d’acceptation pour préciser la portée du résultat.

## Nuances sur les hypertrucages et les formats structurés (objectifs 1.1 et 1.2)

Les réseaux antagonistes génératifs (GAN) produisent des médias synthétiques et des hypertrucages. Les modèles de diffusion et d’autres modèles génératifs créent ou modifient aussi des médias. La famille du modèle fournit du contexte sans prouver l’authenticité d’une image, d’une voix ou d’une vidéo.

JSON et XML acceptent les schémas et la validation sans imposer un schéma universel. JSON Schema et XML Schema permettent d’imposer structure, types et contraintes par application. Validez selon le schéma attendu par le système destinataire et conservez les entrées mal formées ou inattendues pour une analyse sécurisée.

## Vérifier la version de la source récupérée (1.2)

Dans le [laboratoire de mise en service hors ligne (en anglais)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), comparez la requête `public-guide` à l’inventaire des documents approuvés. La réponse paraît plausible. L’entrée du modèle contient la version r2 du guide d’assistance alors que la politique exige la r3.

Notez la requête, l’identifiant du document et les versions observée et approuvée. Demandez à la personne chargée de la récupération de confirmer quelle version a alimenté le modèle. L’identifiant désigne le document et la version désigne l’exemplaire précis. Lors du nouvel essai, attendez-vous à voir `support-guide` en version r3 et une réponse par le circuit approuvé.

## Étapes suivantes

Avec les fondements en place, poursuivez avec [Sécuriser les systèmes d'IA](/secai-plus/securing-ai-systems/) pour défendre les modèles contre les attaques adverses, puis [Sécurité assistée par l'IA (en anglais)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) pour mettre l'IA au service de la défense. Revenez au [cours CompTIA SecAI+ (en anglais)](https://simeononsecurity.com/secai-plus-start/) et consultez les [astuces pour réussir les examens CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/).
