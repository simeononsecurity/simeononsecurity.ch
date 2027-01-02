---
title: "Leçon 1 : Hermes Agent pour la sécurité et l'automatisation : profils, compétences et bots expliqués"
date: 2026-10-21
lastmod: 2026-12-31
toc: true
draft: false
description: "Comprenez Hermes Agent et ses composants (profils, compétences, mémoire, bots, la passerelle et le tableau kanban) et apprenez quand le modèle persistant surpasse un agent de codage CLI par projet."
genre: ["Intelligence artificielle", "Automatisation", "Auto-hébergé", "Sécurité de l'IA"]
tags: ["hermes agent", "profils hermes", "bots hermes", "mode bot", "orchestration d'agents ia", "multi-agents", "répartiteur kanban", "compétences d'agent", "divulgation progressive", "mémoire persistante", "agents ia locaux", "point de terminaison compatible openai", "ollama", "vllm", "llama.cpp", "tailscale", "bordure privée", "courtier ia", "agent de codage cli", "automatisation de la sécurité", "profils d'agent", "passerelle d'agent", "agents planifiés", "agents cron", "déléguer une tâche", "sous-agents", "ia auto-hébergée", "agentskills.io", "model context protocol", "ia de laboratoire domestique"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Illustration de plusieurs profils d'agent étiquetés reliés à un tableau de coordination partagé et à un point de terminaison de modèle local sur fond sombre"
coverCaption: ""
---
[Retour au cours Hermes Agent et IA locale (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent est une plateforme d'agents persistante, pas une simple fenêtre de chat.** Chaque assistant dispose de son propre répertoire personnel avec une configuration, une mémoire, des compétences, des identifiants et un travail planifié distincts. Une seule installation exécute plusieurs agents nommés à la fois et les coordonne via un tableau partagé.

**Un agent de codage CLI par projet vit dans un seul dépôt le temps d'une session.** Hermes conserve l'état d'une session à l'autre et d'un projet à l'autre, livre des messages sur les plateformes de chat et exécute des tâches planifiées de lui-même. Cette page définit les composants, met en correspondance les termes et montre quand le modèle persistant justifie sa configuration supplémentaire. Les affirmations ici viennent de la documentation Hermes consultée le **21 octobre 2026**.

<!--more-->

## Points clés à retenir

- **Un profil est un foyer d'agent distinct**, avec sa propre configuration, ses clés, sa mémoire, ses compétences, ses tâches cron et sa base de données.
- **Les compétences se chargent à la demande**, donc la connaissance procédurale n'entre dans l'invite que quand le travail en a besoin.
- **La mémoire reste petite et toujours présente**, tandis que la recherche de sessions gère un rappel illimité.
- **La passerelle héberge un seul répartiteur**, qui achemine les cartes du tableau vers le profil nommé sur chaque carte.
- **Préférez Hermes à un agent CLI par projet** quand le travail s'étend sur plusieurs sessions, projets, planifications ou plusieurs agents coordonnés.

## Avant de commencer

**Prérequis :** une installation Hermes fonctionnelle et de l'aisance en ligne de commande. Vous avez besoin d'un fournisseur de modèle, local ou hébergé, joignable via un point de terminaison compatible OpenAI. Aucune expérience du kanban ou du multi-agents n'est requise.

**Temps estimé :** environ 15 minutes de lecture, et à peu près une heure pour monter un second profil et une première carte de tableau. **Difficulté :** débutant à intermédiaire.

**Portée :** c'est la première page de la série **Hermes Agent et IA locale : un flux de travail intermédié**. Elle couvre la couche des agents. Les pages suivantes couvrent la bordure privée, le courtier et les backends.

## Qu'est-ce que Hermes Agent ?

**Hermes Agent** est le produit. **L'agent** est l'assistant en cours d'exécution qui vous répond. **Un profil** est le foyer persistant que l'agent lit et écrit. Distinguer ces trois termes supprime l'essentiel de la confusion autour des configurations multi-agents.

Un profil est un répertoire personnel Hermes distinct sous **`~/.hermes/profiles/<name>/`**. Chacun contient son propre **`config.yaml`**, **`.env`**, **`SOUL.md`**, ses mémoires, sessions, compétences, tâches cron et base de données d'état. Hermes traite un répertoire comme un profil seulement s'il porte un fichier d'identité comme `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` ou `state.db`. Un dossier vide laissé par une session de connexion est ignoré.

Les mots autour des profils ont un sens précis. Utilisez le tableau ci-dessous comme glossaire pour le reste de cette page.

| Terme | Signification |
|---|---|
| **profil** | Un foyer Hermes persistant avec sa propre configuration, ses clés, sa mémoire, ses sessions, ses compétences, son cron et son état |
| **agent** | L'assistant actif qui utilise un profil. Le nom du produit est Hermes Agent |
| **Bot** | Un profil exposé dans le roster du mode Bot avec un avatar et un chat épinglé |
| **bot de messagerie** | Un compte Telegram, Discord ou Slack relié à la passerelle par son jeton de bot |
| **sous-agent** | Un enfant `delegate_task` avec une conversation neuve, créé pour une sous-tâche de raisonnement |

*Chaque Bot est un profil. Tout profil n'est pas un Bot.* La [documentation officielle des profils](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) énonce directement chacune de ces définitions.

## Profils : un foyer par agent

**Créez un profil et il devient son propre alias de commande.** Un profil nommé `coder` vous donne immédiatement `coder chat`, `coder setup` et `coder gateway start`. L'alias empêche des agents distincts de partager leur état.

Les commandes suivantes montent un second profil. Ce sont des exemples illustratifs non testés, tirés du démarrage rapide documenté.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Gardez un agent par foyer.** Pointer deux processus d'agent sur le même profil fait écrire la mémoire aux deux automatiquement, et chacun charge les écritures de l'autre dans son invite système au démarrage de la session. Deux écrivains sur un même foyer cumulent leurs entrées jusqu'à un état que personne n'a rédigé. La solution est un profil par agent, avec un fournisseur de mémoire externe quand des agents doivent partager.

**Pourquoi un lecteur soucieux de sécurité ou d'automatisation s'y intéresse :** des profils distincts donnent des identifiants distincts et des pistes d'audit distinctes. Un agent de recherche avec des clés en lecture seule et un agent de déploiement avec des clés en écriture ne partagent jamais un `.env`, donc une erreur dans l'un n'atteint pas l'autre.

## Compétences : la connaissance à la demande

**Les compétences sont des documents de connaissance chargés à la demande grâce à la divulgation progressive.** L'agent liste d'abord les compétences, en ouvre une quand une tâche correspond, puis lit un fichier lié seulement quand il a besoin du détail. Le contenu complet n'entre dans l'invite qu'à la dernière étape, ce qui garde l'usage de jetons bas.

Le mode de chargement a trois niveaux :

- **`skills_list()`** renvoie le catalogue des noms et des déclencheurs en une ligne, environ 3 000 jetons.
- **`skill_view(name)`** charge le corps complet `SKILL.md` d'une compétence quand le travail l'exige.
- **`skill_view(name, path)`** ouvre une référence, un modèle ou un script lié dans la compétence.

Les compétences vivent dans **`~/.hermes/skills/`**, la source de vérité. Les compétences fournies sont installées à l'installation et à chaque `hermes update`. Les compétences installées depuis le hub et créées par l'agent arrivent au même endroit, et un profil s'en retire avec un marqueur `.no-bundled-skills`. Le format suit la [norme ouverte agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), donc une compétence écrite pour un hôte se lit sur un autre.

> **Point clé :** les compétences étendent la connaissance sans alourdir chaque invite. L'agent ne paie le coût en jetons d'une procédure que lorsqu'il exécute cette procédure.

## Mémoire contre compétences

**La mémoire est un petit magasin de faits toujours présent. Les compétences sont des procédures à la demande.** Mélanger les deux est une erreur courante, donc la séparation ci-dessous compte. La mémoire voyage dans l'invite système à chaque tour, elle reste donc minuscule. Les compétences ne se chargent que lorsqu'elles sont pertinentes, elles portent donc le contenu long.

| Magasin | Ce qu'il contient | Taille et chargement |
|---|---|---|
| **`MEMORY.md`** | Faits sur l'environnement, conventions, leçons | 2 200 caractères (~800 jetons), toujours dans l'invite |
| **`USER.md`** | Identité et préférences de l'utilisateur | 1 375 caractères (~500 jetons), toujours dans l'invite |
| **compétences** | Connaissances procédurales | Chargées à la demande, aucun coût dans l'invite avant ouverture |
| **recherche de sessions** | Rappel du type « avons-nous parlé de X » | Illimité, recherche plein texte sur les sessions passées |

Les deux fichiers de mémoire se trouvent dans **`~/.hermes/memories/`** et sont injectés comme un instantané figé au démarrage de la session. **La mémoire ne se compacte pas automatiquement.** Une écriture au-delà de la limite de caractères renvoie une erreur au lieu de supprimer des entrées en silence, donc l'agent consolide ou retire des entrées au même tour et réessaie. La recherche de sessions, appuyée sur une recherche plein texte dans la base de données d'état, est l'outil distinct pour un rappel illimité. La [documentation sur la mémoire persistante](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) décrit ces deux comportements.

## Profils Hermes Agent et comptes de messagerie {#bots-et-bots-de-messagerie}

**Un Bot est un profil, sans nouvelle primitive à apprendre.** Le mode Bot est une interface de bureau posée sur le profil, donc un Bot a son propre rôle, modèle, mémoire, compétences et avatar, tous stockés sous `~/.hermes/profiles/<name>/`. La CLI atteint le même agent avec `hermes -p <bot> chat`, et les routines d'un Bot apparaissent dans `hermes cron list`.

Le mot « bot » a deux sens, gardez-les distincts :

- Un **Bot** est un profil affiché dans le roster du mode Bot. Vous construisez un spécialiste une fois et il reste disponible.
- Un **bot de messagerie** est un compte de plateforme, comme un compte Telegram ou Discord, connecté par la passerelle et identifié par son jeton de bot.

Un **sous-agent** n'est ni l'un ni l'autre. C'est un enfant `delegate_task` avec une conversation neuve, créé pour une sous-tâche de raisonnement et disparu quand la sous-tâche se termine. La [documentation du mode Bot](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) confirme l'équivalence entre un Bot et le profil qui le sous-tend.

## La passerelle et le répartiteur

**La passerelle est le processus hôte de longue durée.** Elle livre les messages des plateformes, exécute le cron et les routines, et héberge par défaut le **répartiteur** kanban. Une seule passerelle possède le répartiteur, donc les passerelles ne se disputent jamais le lancement du même travail. Les autres passerelles par profil désactivent le répartiteur et gardent la livraison des messages propre au profil.

Le répartiteur est une boucle, par défaut toutes les 60 secondes, avec un ensemble stable de fonctions :

- **Promeut** les tâches prêtes et récupère les réservations périmées ou plantées.
- **Réserve** une tâche de façon atomique pour que deux workers ne prennent jamais la même carte.
- **Lance** le profil nommé sur la carte comme son propre processus de système d'exploitation.

**Un assigné inconnu équivaut à une suppression silencieuse.** Une carte dont l'assigné n'est pas un nom de profil réel n'est jamais répartie et attend sans aucune erreur. Ancrez chaque carte dans un profil issu de `hermes profile list` avant de la créer. Ce seul mode de défaillance cause plus de tableaux bloqués que tout autre.

## Coordonner les tâches avec un tableau Kanban {#le-tableau-kanban--un-travail-coordonné}

**Le tableau transforme plusieurs profils en une chaîne de travail.** Chaque unité de travail est une **carte**, avec un assigné, un statut, des parents, des enfants, des commentaires et une passation. Le répartiteur fait correspondre l'assigné d'une carte à un profil et exécute le profil correspondant dans l'espace de travail épinglé de la carte, avec l'identité de la tâche définie dans son environnement et un bloc d'orientation ajouté à son invite système.

Les dépendances contrôlent le flux. Une carte enfant attend dans le backlog jusqu'à ce que chaque parent atteigne **done**, puis passe à **ready**. La tâche décomposée d'origine reste vivante comme parent pour que son orchestrateur se réveille et juge le résultat une fois les enfants terminés.

Le cycle de vie documenté fait passer une réservation par un ensemble fixe d'états :

| Étape | Signification |
|---|---|
| **ready** | Promue et en attente d'un worker libre |
| **running** | Réservée, un processus worker est actif |
| **review** | Transmise pour un second contrôle avant l'état terminé |
| **blocked** | En attente d'une entrée humaine ou d'une dépendance externe |
| **done / archived** | Terminal, résultat enregistré |

Les workers pilotent le tableau via un **ensemble d'outils `kanban_*`** dédié, pas en appelant `hermes kanban` en shell. Le résumé d'achèvement d'un worker est une auto-déclaration, pas un fait vérifié. Pour tout ce qui a des effets de bord, comme des fichiers écrits ou des téléversements, l'orchestrateur ou une voie de réviseur revérifie la sortie indépendamment avant que le travail soit final. La [référence Kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) documente le tableau, le cycle de vie et l'ensemble d'outils.

## Quand Hermes Agent surpasse un agent CLI par projet {#quand-hermes-surpasse-un-agent-cli-par-projet}

**Un agent de codage CLI par projet est limité à un dépôt pour une session.** C'est le bon outil pour des modifications ciblées dans une copie de travail. Hermes ajoute la persistance, la planification, la messagerie et la coordination multi-agents, au prix d'une configuration plus lourde. Choisissez selon la forme du travail, pas selon la marque.

| Charge de travail | Meilleur choix | Pourquoi |
|---|---|---|
| **Modifications ponctuelles dans un seul dépôt** | Agent CLI par projet | Limité à la session, aucune infrastructure permanente |
| **Travail repris d'une session à l'autre** | Profil Hermes | La mémoire et les compétences persistent dans le foyer du profil |
| **Plusieurs agents sur une tâche partagée** | Tableau kanban Hermes | Cartes durables, parents et répartition à propriétaire unique |
| **Tâches planifiées ou récurrentes** | Cron et routines Hermes | Les tâches s'exécutent sous la passerelle sans personne présente |
| **Livraison sur plateforme de chat** | Bot de messagerie Hermes | La passerelle achemine Telegram, Discord ou Slack |
| **Identifiants distincts par rôle** | Profils Hermes | Chaque foyer a son propre `.env` et sa piste d'audit |

*Pour une vue centrée sur le modèle du logiciel autour d'un appel de modèle, voir le guide complémentaire sur les harnais d'agent dans [Étapes suivantes](#next-steps).* La règle courte : privilégiez Hermes quand l'état, la planification, l'isolation ou la coordination dépassent une seule session. Gardez un agent CLI par projet pour des tâches bornées dans un dépôt.

## Où se situent les modèles locaux

**Un profil résout son modèle dans `config.yaml`, donc le point de terminaison est de la configuration, pas du code.** Hermes parle à tout point de terminaison compatible OpenAI via `provider: "custom"`, et les alias `ollama`, `vllm` et `llamacpp` pointent vers le même chemin personnalisé avec une `base_url`. Une seule URL de base sert chaque modèle listé par le point de terminaison.

La série empile quatre couches. L'agent est en haut, et chaque couche en dessous cache une préoccupation à celle du dessus :

- **Agents** : les profils Hermes et les Bots décrits sur cette page.
- **Bordure privée** : **Tailscale Aperture**, une passerelle à identité de tailnet sans port public, donc seuls les appareils de votre tailnet l'atteignent.
- **Courtier** : un point de terminaison unique, agnostique du backend et compatible OpenAI, devant plusieurs serveurs de modèles.
- **Backends** : les processus de service, comme Ollama, vLLM, llama.cpp ou Strata, un point de terminaison chacun.

Une bordure publique comme LiteLLM est hors de portée pour cette série, qui utilise à la place le chemin privé réservé au tailnet. L'extrait de profil suivant pointe un agent vers une bordure privée. C'est un exemple illustratif non testé, et chaque valeur entre chevrons est un espace réservé.

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**Épinglez les vraies valeurs quand le point de terminaison les sous-déclare.** Une bordure compatible OpenAI annonce parfois une fenêtre de contexte erronée ou attend `/v1/chat/completions` alors qu'un profil utilise par défaut une API de messages. Réglez `model_overrides.<provider>.<model>.context_window` et `model.api_mode: chat_completions` pour supprimer les approximations. Une carte kanban qui passe `model=` ou `provider=` écrase le profil pour cette seule carte.

## Exemple pratique : répartir le travail sur deux profils

**Le modèle est une carte parent et un enfant conditionné.** Un profil de recherche rassemble les sources, puis un profil de rédaction rédige à partir de la recherche terminée. L'enfant reste dans le backlog jusqu'à ce que le parent atteigne done.

Ces commandes sont des exemples illustratifs non testés. Remplacez chaque espace réservé et ne collez jamais un hôte, une clé ou un chemin utilisateur réel dans une carte.

```bash
hermes kanban create "Recherche : sources du corpus de récupération" \
  --assignee researcher

hermes kanban create "Rédaction : guide d'ingestion du corpus" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Dans un agent orchestrateur, le même flux s'exécute par appels d'outils plutôt que par verbes CLI. L'agent appelle `kanban_create` pour le parent, capture l'identifiant renvoyé, puis appelle `kanban_create` pour l'enfant avec l'identifiant capturé dans `parents`. Le rédacteur lit la recherche via son propre `kanban_show`, qui renvoie la passation du parent à traiter comme vérité de référence.

Démarrez l'hôte qui fait tourner le tableau avec les commandes suivantes. Ce sont des exemples illustratifs non testés.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Résultat attendu :** la carte du rédacteur reste dans le backlog, puis passe à ready dès que la carte du chercheur atteint done, et le répartiteur lance le profil du rédacteur dans l'espace de travail de la carte.

### Vérifie le premier passage de relais

Les cartes de recherche et de rédaction ci-dessus forment une **séquence**. Au départ, une seule carte est prête. Pour représenter la répartition des tâches en parallèle sur papier, ajoute à côté de la vérification de la source une seconde carte de recherche indépendante sur les conditions de licence. La personne qui rédige doit attendre les deux résultats. Si la vérification de la source se termine la première, il lui manque encore les détails des autorisations.

Avant de rédiger, relie chaque passage de relais à un extrait de la source. Une carte marquée comme terminée dont le document est inaccessible laisse l’affirmation correspondante sans vérification.

## Dépannage

Modes de défaillance courants, chacun formulé pour que vous le reconnaissiez avant qu'il ne coûte une heure.

- **Assigné inconnu, carte bloquée.** Une carte dont l'assigné n'est pas un profil réel n'est jamais répartie et ne signale aucune erreur. Vérifiez le nom dans `hermes profile list` avant de créer la carte.
- **La ligne d'état retarde sur la réalité.** Une passerelle signale l'inactivité pendant qu'un worker termine son dernier tour, et le répartiteur récupère un worker terminé seulement après un court délai. Lisez l'événement terminal de la tâche, pas la ligne d'état, pour confirmer qu'une exécution s'est terminée.
- **Un achèvement auto-déclaré n'est pas une vérification.** Un résumé `kanban_complete` est une affirmation. Pour les effets de bord externes, exigez un chemin, une URL ou un identifiant et inspectez-le avant de déclarer le travail terminé.
- **Invites d'approbation sur les fichiers protégés.** Écrire dans `.env` ou dans la configuration du fournisseur déclenche une invite d'approbation de commande, et un worker sans interface s'y bloque. Gardez les workers hors des fichiers protégés sauf si la tâche l'exige, et ne laissez jamais un worker saisir un secret.
- **Deux agents, un foyer.** Partager un profil entre processus cumule la mémoire écrite automatiquement jusqu'à un état que personne n'a rédigé. Donnez à chaque agent son propre profil.
- **Le point de terminaison sous-déclare le contexte ou le mode d'API.** Une bordure compatible OpenAI annonce une fenêtre erronée ou attend une autre route, ce qui produit un repli silencieux ou des 404. Épinglez explicitement `context_window` et `api_mode`.
- **Écriture de mémoire rejetée.** Une écriture de mémoire au-delà de la limite renvoie une erreur au lieu de supprimer des entrées. Consolidez ou retirez des entrées au même tour, puis réessayez.

## Étapes suivantes {#next-steps}

Vous connaissez maintenant les composants de Hermes Agent et le point où le modèle persistant justifie sa configuration. Poursuivez avec le reste de la série et les guides associés ci-dessous.

- Construisez un roster et répartissez le travail dans [Bots et profils Hermes : un flux de répartition (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Placez un seul point de terminaison devant plusieurs serveurs de modèles dans [Le courtier IA compatible OpenAI (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Ajoutez la bordure privée réservée au tailnet dans [Tailscale Aperture comme passerelle IA locale (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Lisez l'architecture complète dans [Hermes Agent et IA locale : un flux de travail intermédié (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Comparez le logiciel autour d'un appel de modèle dans [Les meilleurs harnais d'agent IA](/articles/best-ai-agent-harnesses/).
- Rédigez les règles de dépôt que vos agents lisent dans [Écrire AGENTS.md et CLAUDE.md pour les agents de codage](/articles/effective-ai-agents-md-context/).
- Partez des bases dans le [cours pratique de flux de travail IA](/effective-ai-course-start/).

Poursuivez avec [Leçon 2 : choisir un backend](/hermes-local-ai-broker-course/02-choose-a-backend/).
