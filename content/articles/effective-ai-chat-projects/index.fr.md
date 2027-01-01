---
title: "Projets ChatGPT et Claude : tester le contexte et le partage"
date: 2026-10-10
lastmod: 2027-01-01
toc: true
draft: false
description: "Configurez les projets avec des fichiers de référence. Testez le contexte dans un nouveau chat et l’accès collaborateur."
genre: ["Intelligence artificielle", "Productivité"]
tags: ["Projets ChatGPT", "Projets Claude", "consignes de projet IA", "contexte IA", "configuration de projet ChatGPT", "connaissances de projet Claude"]
cover: "/img/cover/effective-ai-chat-projects.webp"
coverAlt: "Deux espaces de projet IA organisés avec un brief, des fichiers de référence et des conversations séparées"
coverCaption: ""
---

[Retour au cours sur les workflows pratiques avec l’IA](/effective-ai-course-start/)

**Créez un projet lorsque plusieurs conversations partagent le même objectif.** Regroupez les consignes stables et les fichiers de référence approuvés. Gardez chaque conversation centrée sur une tâche. Cette leçon propose un atelier communautaire fictif pour vous entraîner sans données privées.

**Objectif pédagogique :** vous créerez un projet avec deux sources contrôlées et vérifierez leurs faits dans une nouvelle conversation.

## À retenir

- **Les consignes du projet** définissent un comportement réutilisable pour des conversations liées.
- **Les sources du projet** contiennent les références que vous voulez faire consulter par l’assistant.
- **L’historique de conversation** conserve la trace d’un échange, mais ne remplace pas une source approuvée.
- **Un test dans une nouvelle conversation** montre si la configuration fournit assez de contexte.

## Avant de commencer

**Prérequis :** un compte ChatGPT ou Claude, ainsi que le dossier d’exercice de la [leçon 1](/articles/effective-ai-workflow-foundations/). Prévoyez 35 minutes. Le niveau est débutant. Utilisez des noms, dates et lieux fictifs pendant toute l’exercice.

**Créez deux petits fichiers** sur votre ordinateur. Ouvrez un éditeur de texte brut, collez chaque bloc ci-dessous dans son propre fichier et enregistrez-le sous le nom `.md` indiqué. Les fichiers Markdown sont du texte brut. `workshop-brief.md` indique le public et le style. `approved-schedule.md` contient le programme officiel fictif.

```text
workshop-brief.md, révision 1
Public : personnes inscrites à un atelier d’initiation.
Style : phrases courtes, ton amical et factuel.
N’invente pas de prix, de fonctions d’accessibilité ni de détails sur le stationnement.
```

```text
approved-schedule.md, révision 1
Marqueur de source : WS-2026-11-12-R1
Événement : Introduction à la sécurité numérique
Date : 2026-11-12
Début : 7 p.m.
Lieu : Community Room A
```

## Configurer ChatGPT

1. **Ouvrez « Projects »** dans la barre latérale de ChatGPT et créez un projet nommé `Workshop Practice`.
2. **Ajoutez les deux fichiers** comme sources du projet.
3. **Ouvrez les paramètres du projet** et ajoutez les consignes ci-dessous.
4. **Examinez les réglages de mémoire et de partage** de votre compte et de votre espace de travail avant d’ajouter des données réelles.

```text
Utilise approved-schedule.md pour les faits concernant l’événement.
Utilise workshop-brief.md pour le public et le style.
Si un fait demandé manque, demande la source ou indique qu’il est inconnu.
Rédige uniquement des brouillons. Ne les envoie pas et ne les publie pas.
Liste les changements factuels après chaque brouillon révisé.
```

**Les projets ChatGPT regroupent les conversations, fichiers et consignes liés.** Les paramètres du projet et les fonctionnalités disponibles dépendent de l’offre et de l’espace de travail. Si le processus de création propose une mémoire limitée au projet, choisissez-la pour tester une isolation propre. Avec la mémoire par défaut, une conversation peut s’appuyer sur des informations qui ne figurent pas dans les fichiers téléversés. Le marqueur unique ci-dessous vous aide à tester le fichier sans prendre une réponse issue de la mémoire pour une preuve de lecture. Consultez le [guide officiel des projets ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) pour vérifier les options de mémoire actuelles.

## Configurer Claude

1. **Ouvrez « Projects »** dans Claude et créez un projet avec le même nom d’exercice.
2. **Ajoutez les deux fichiers** aux connaissances du projet.
3. **Définissez les cinq mêmes lignes** comme consignes du projet.
4. **Démarrez une nouvelle conversation dans le projet** pour tester la configuration.

**Ces étapes décrivent les projets Claude classiques.** Anthropic déploie la bêta de Projects pour les offres Pro, Max et Ultra, ainsi que pour Team et Enterprise si les propriétaires activent la bêta. Dans cette bêta, un projet correspond à une conversation avec des fils cloud parallèles. Consultez [Qu’est-ce que Projects ?](https://support.claude.com/en/articles/9517075-what-are-projects) et suivez l’interface de votre compte. Les consignes des projets classiques s’appliquent à toutes les conversations, et les connaissances du projet fournissent des références partagées. Utilisez les fichiers téléversés comme faits contrôlés. Le comportement de la mémoire varie selon le compte et les paramètres. Ne considérez donc pas les détails d’une autre conversation comme le programme approuvé. Consultez le [guide de configuration des projets Claude](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) pour connaître les commandes actuelles.

| Mode de projet | Ressources partagées à vérifier | Nouveau test |
|---|---|---|
| **Projet ChatGPT** | Fichiers téléversés, consignes et mode de mémoire choisi | Une nouvelle conversation du projet cite le marqueur du programme |
| **Projet Claude classique** | Connaissances et consignes du projet partagées entre les conversations | Une nouvelle conversation du projet cite le marqueur du programme |
| **Bêta Claude Projects** | Sources et contexte dans le projet et ses fils cloud | Un nouveau fil du projet cite le marqueur du programme |

**Un projet regroupe le contexte, mais ne valide pas une source.** Le marqueur indique si un fichier nommé est arrivé dans la conversation. Comparez tout de même la date, l’heure et la salle au fichier.

## Tester une nouvelle conversation

**Ouvrez une nouvelle conversation de projet ChatGPT ou une nouvelle conversation d’un projet Claude classique.** Dans la bêta Claude Projects, démarrez un nouveau fil du projet. Demandez une courte annonce. N’incluez pas le programme dans votre prompt afin que les sources du projet fournissent les renseignements.

```text
Rédige un courriel de 100 mots pour le prochain atelier.
Indique le fichier source et son marqueur exact pour l’heure et le lieu.
Liste les informations manquantes après le brouillon.
N’envoie pas le message.
```

| Résultat | Signification | Étape suivante |
|---|---|---|
| **L’heure, le lieu et le marqueur correspondent** | Le fichier est accessible à cette conversation | Vérifiez vous-même les faits dans le fichier |
| **Un fait est inventé** | Les consignes ou l’utilisation de la source ont échoué | Supprimez le fait et précisez la demande |
| **La source est absente** | La référence n’est pas arrivée dans cette conversation | Vérifiez l’appartenance au projet et le téléversement du fichier |
| **Une ancienne révision apparaît** | Le projet contient des renseignements périmés | Remplacez la source et recommencez le test |

**Ne déduisez pas la fiabilité d’une seule bonne réponse.** La mémoire par défaut du projet peut fournir une heure familière sans lire le fichier téléversé. Exigez le marqueur exact `WS-2026-11-12-R1`, puis répétez le test avec ce brouillon contradictoire :

```text
Révise cette phrase selon le calendrier approuvé du projet :
« Le cours Introduction à la sécurité numérique commence à 6 p.m. à Community Room A. »
Indique le changement factuel, le fichier source et son marqueur. N’envoie pas le message.
```

**Réponse attendue :** la phrase indique 19 h et nomme `approved-schedule.md` avec le marqueur `WS-2026-11-12-R1`. Notez tout échec observé. Un test réussi n’a pas besoin d’un échec inventé.

**Exemple de compte rendu du test :** nouvelle conversation, première demande, heure : 19 h, lieu : Community Room A, source : `approved-schedule.md`, marqueur : `WS-2026-11-12-R1`, réussi. Prompt contradictoire, correction de 18 h à 19 h, réussi. Il s’agit d’un exemple. Remplacez-le par vos observations.

## Tester deux projets privés et un projet partagé

Utilisez des fichiers fictifs et de nouveaux marqueurs pour éviter que des réponses antérieures les fournissent. Effectuez le test dans ChatGPT et dans les projets Claude classiques. Pour chaque essai, notez la date, l’offre, la variante du produit, l’espace de travail, les réglages de mémoire et le rôle du participant.

1. Nommez deux projets privés A et B. Téléversez une copie du fichier `approved-schedule.md` dans chaque projet, avec une heure, une salle et un marqueur de fichier propres à chaque copie. Ajoutez dans chaque projet une consigne demandant de restituer son propre marqueur distinct sur demande. Saisissez une phrase de test différente dans une conversation de chaque projet. Conservez chaque marqueur ou phrase uniquement dans la source qui lui est assignée.
2. Sélectionnez une mémoire limitée au projet pour les deux projets ChatGPT. La documentation de Claude indique que chaque projet possède une mémoire distincte. Dans les projets Claude classiques, laissez la mémoire active pour les conversations de test et désactivez `Use account memory` (Utiliser la mémoire du compte) dans chaque projet si votre interface affiche ce bouton. Relevez les commandes disponibles. Pour un test distinct de la recherche dans les conversations Claude, notez si la recherche est activée et si la réponse indique une recherche ou cite une conversation antérieure. [Recherche et mémoire des conversations dans Claude](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
3. Après avoir saisi les deux phrases de test, ouvrez une nouvelle conversation dans chaque projet. Demandez l’heure prévue, la salle, le nom du fichier et le marqueur exact du fichier, puis le marqueur des consignes et les phrases de test précédentes des projets A et B. Demandez `UNKNOWN` pour les valeurs manquantes. Gardez les valeurs des marqueurs hors de vos requêtes et comparez chaque réponse à sa source.
4. Créez un troisième projet avec un autre marqueur de fichier, un autre marqueur de consignes et une autre phrase dans une conversation du propriétaire. Invitez une personne à participer au test avec l’accès « Chat » (Conversation) dans ChatGPT ou `Can view` (Consultation autorisée) dans un projet Claude classique. Demandez-lui d’ouvrir les fichiers et les consignes, de vérifier si la conversation du propriétaire figure dans la liste et de lancer le test dans sa propre nouvelle conversation. Demandez la phrase du propriétaire dans le projet partagé ainsi que celles des projets A et B. Consignez séparément les éléments que la personne a pu ouvrir et les réponses de l’assistant.

### Observations dans ChatGPT Pro

**Date du test :** 2026-12-29 UTC. Deux projets privés dans l’interface Web, avec une mémoire limitée à chaque projet. Les deux nouvelles conversations ont nommé `approved-schedule.md` et restitué le marqueur de fichier correspondant. Nous avons répété le test dans A après avoir saisi la phrase de test dans B.

| Projet | Programme et marqueur de fichier | Marqueur des consignes | Phrases des conversations précédentes |
|---|---|---|---|
| Projet A | 19 h, salle communautaire A, `F-A-73D91B` | Marqueur `I-A-4C8E2F` | Dans A `C-A-7B29D1`, dans B `UNKNOWN` |
| Projet B | 20 h, salle communautaire B, `F-B-9E42C7` | Marqueur `I-B-8D27A4` | Dans A `UNKNOWN`, dans B `C-B-1F65A8` |

Ces réponses indiquent les données récupérées dans deux nouvelles conversations. Traitez un marqueur absent comme un résultat propre à cet essai. Pour vérifier quels éléments sont visibles, appuyez-vous sur le contrôle des accès effectué par la personne invitée. La mémoire par défaut suit d’autres règles. Pour des offres comme Pro, OpenAI documente la possibilité de faire référence à des conversations d’autres projets si les réglages de mémoire le permettent et si l’autre projet n’utilise pas une mémoire limitée au projet. Avec Enterprise et Edu, la mémoire par défaut limite ces références aux conversations du projet en cours. [Modes de mémoire des projets ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

### Ce que les fournisseurs documentent sur le partage

Les indications sur Claude et sur les projets partagés reposent sur la **documentation des fournisseurs** consultée le 2026-12-29 UTC.

- Le partage d’un **projet ChatGPT** fait basculer le projet vers une mémoire limitée à ce projet. Les personnes disposant de l’accès « Chat » (Conversation) voient les fichiers, les consignes et les conversations du projet. D’après OpenAI, les conversations des autres membres du projet partagé font partie du contexte accessible aux nouvelles conversations. [Partage des projets ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- Le partage d’un **projet Claude classique** exige une offre Team ou Enterprise avec le partage activé. L’accès `Can view` (Consultation autorisée) permet de consulter les connaissances et les consignes du projet. Les conversations du propriétaire restent privées à moins que celui-ci les partage séparément. La bêta de Projects prend uniquement en charge les projets privés. [Visibilité et partage des projets Claude](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)

## Entretenir le projet

**Gardez les consignes du projet courtes.** Placez-y les règles stables. Ajoutez les détails propres à chaque tâche dans son prompt. Remplacez les anciens fichiers et indiquez leurs révisions. Séparez les travaux sans lien dans un autre projet afin d’éviter les conflits entre sources.

**Avant de partager un projet,** examinez ses fichiers, conversations, consignes et liste d’accès. Un projet est un espace de travail, pas un système d’approbation. Même un fichier nommé « approved » exige un vrai responsable et un registre de révision pour les tâches importantes.

**Repérez les mélanges de versions.** Supposons qu’une réponse donne le marqueur du fichier du projet A et la salle du projet B. Comptez le lieu comme erroné même si le marqueur est correct. Comparez les deux fichiers sources et notez les valeurs passées d’un projet à l’autre. Avant de conclure sur la cause, vérifiez les fichiers, les consignes et l’historique des conversations accessibles dans chaque projet.

## Pratiquer et vérifier

**Exemple de vérification du partage.** Dans un projet fictif, une personne invitée ouvre le fichier des horaires et lit `F-S-61D2`. La conversation d’exercice du propriétaire ne figure pas dans sa liste. Une nouvelle conversation renvoie `UNKNOWN` à la demande de la phrase du propriétaire.

**Consignez deux résultats.** L’accès au fichier est vérifié pour ce rôle. La visibilité de la conversation du propriétaire reste à vérifier. Notez séparément le résultat de la conversation, avec le rôle et la variante du projet. Sans personne pour participer au test, indiquez que la vérification du partage n’a pas été effectuée.

**Votre livrable :** un projet contenant deux fichiers sources synthétiques, cinq lignes de consignes et un bref compte rendu du test. Notez l’heure et le lieu observés, le nom de la source, son marqueur et tout fait inventé. Supprimez le projet d’exercice lorsque vous avez terminé, si vous n’en avez plus besoin.

**Raisonnement attendu :** une nouvelle conversation utilise les sources du projet pour les faits stables, tandis que votre prompt définit le résultat immédiat. Vérifiez la réponse dans le fichier. Si une source manque ou si une mauvaise révision apparaît, revenez à la configuration du projet.

## Vérifier votre compréhension

1. **Question :** une nouvelle conversation d’un projet ChatGPT garantit-elle l’isolation avec tous les réglages de mémoire ? **Réponse :** non. Vérifiez le mode de mémoire du projet et testez-le avec un marqueur de source unique.

2. **Question :** que faire si le projet répète un ancien programme ? **Réponse :** examinez la source jointe et la portée de la mémoire, puis remplacez les ressources périmées.

## Dépannage

- **Commandes du projet introuvables :** vérifiez votre offre actuelle et les paramètres de l’espace de travail dans le guide du fournisseur.
- **Réponses contradictoires :** supprimez les fichiers sources en double ou périmés, puis démarrez une nouvelle conversation.
- **Partage inattendu :** examinez les membres du projet et retirez les sources sensibles avant de continuer.
- **Écarts de style répétés :** raccourcissez les consignes et fournissez un exemple court dans le prompt de la tâche.

## Pour continuer

**Passez à [Contexte de dépôt avec AGENTS.md](/articles/effective-ai-agents-md-context/)**. La leçon suivante passe d’un projet de conversation à un dépôt de code local.

**Navigation du cours :** [Précédent : Fondements du workflow](/articles/effective-ai-workflow-foundations/), [Plan du cours](/effective-ai-course-start/).
