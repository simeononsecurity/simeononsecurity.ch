---
title: "Leçon 2 : Ollama, vLLM, llama.cpp et Strata : choisir un backend d'inférence local en 2026"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Comparez Ollama, vLLM, llama.cpp et Strata comme backend d'inférence derrière un courtier compatible OpenAI. Cycle de chargement, contrôles de santé, multi-GPU et un tableau de décision pour 2026."
genre: ["IA locale", "IA auto-hébergée", "Outils de développement", "Infrastructure IA"]
tags: ["comparaison entre Ollama et vLLM", "comparaison entre llama.cpp et Ollama", "comparaison entre vLLM et llama.cpp", "moteur d'inférence strata", "backend d'inférence local", "backend compatible openai", "backend de courtier ia", "llm auto-hébergé", "runtime llm local", "cycle de chargement du modèle", "keep_alive ollama", "parallélisme tensoriel dans vLLM", "répartition des tenseurs dans llama.cpp", "n-gpu-layers", "quantification gguf", "awq gptq fp8", "quantification du cache kv", "santé llama-server", "contrôle de santé sans chargement", "api ps ollama", "courtier agnostique du backend", "routage persistant", "déchargement sur inactivité", "inférence multi gpu", "déport de mélange d'experts", "qwen3.8", "16 Go de vram", "agent de codage local", "hermes agent", "flux de travail agentique intermédié"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Une illustration comparant quatre backends d'inférence locaux alimentant un seul courtier compatible OpenAI sur fond sombre."
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "tensor parallel vllm", "tensor split llama.cpp", "vllm vs llama.cpp"]
---
[Retour au cours Hermes Agent et IA locale (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Le backend est le runtime qui charge les poids de votre modèle et produit les jetons.** Dans une configuration intermédiée, vos agents ne lui parlent jamais directement. Ils atteignent un courtier compatible OpenAI, et le courtier transmet chaque requête à l'un des plusieurs backends sur un hôte GPU. Cette page compare les quatre backends qui valent la peine d'être exécutés là en 2026 : **Ollama**, **vLLM**, **llama.cpp** et **Strata**.

**La question traitée ici est étroite.** Pas « quel runtime est le meilleur » dans l'abstrait, mais « quel runtime se place derrière mon courtier pour un GPU et une charge de travail donnés ». La date d'évaluation est le 21 octobre 2026, face à une documentation des runtimes vérifiée le 20 octobre 2026. Le dimensionnement matériel relève de guides distincts, liés ci-dessous. Cet article reste sur la couche des backends.

## Points clés à retenir

- **Ollama est le seul backend que le courtier ne lance jamais.** Il charge paresseusement à chaque requête et se décharge selon `keep_alive`, et c'est le seul à offrir une vraie vue de résidence sans chargement.
- **vLLM sert la surface OpenAI la plus large et le meilleur débit concurrent**, au prix d'un démarrage de processus lent et d'une configuration tensor-parallel.
- **llama.cpp offre la plus grande souplesse GGUF sur du matériel contraint**, avec déport GPU par couche, répartitions fractionnaires et quantification du cache KV.
- **Strata vise un modèle à mélange d'experts bien plus gros que le GPU**, en gardant les experts chauds sur la carte et le reste en mémoire système.
- **Le courtier, pas le backend, possède généralement le cycle de vie du processus** pour vLLM, llama.cpp et Strata, donc libérer l'inactivité signifie que le courtier arrête le processus.

**Prérequis :** un hôte GPU, un courtier compatible OpenAI fonctionnel devant lui, et de la familiarité avec l'exécution d'un modèle local. Lisez d'abord les guides matériels si vous n'avez pas dimensionné la VRAM pour votre modèle cible.

**Temps et difficulté :** intermédiaire. Lire et choisir un backend prend environ quinze minutes. Installer et régler le runtime choisi prend plus longtemps et dépend de la taille du modèle.

## Où se fait l’inférence {#où-se-situe-le-backend}

Cet article fait partie de la série **Hermes Agent et IA locale : un flux de travail agentique intermédié**. L'empilement va dans un seul sens :

- **Les agents** envoient des requêtes de chat de style OpenAI.
- **Une bordure privée Tailscale** transporte ces requêtes dans votre tailnet. Le modèle de bordure publique est hors de portée ici.
- **Un courtier compatible OpenAI** authentifie, achemine par nom de modèle et gère les processus des backends.
- **Les backends** chargent les poids et génèrent les jetons. Cet article couvre les backends.

Le courtier expose un point de terminaison et un espace de noms de modèles. Derrière lui, chaque backend se comporte différemment quand on lui demande de charger, décharger, signaler sa santé, se répartir sur plusieurs GPU et servir la surface OpenAI. Ces différences décident quel runtime vous épinglez à quel modèle.

______

## Les quatre moteurs d’inférence {#les-quatre-backends-en-un-coup-dœil}

**Choisissez le backend selon le format du modèle et les besoins du cycle de vie, pas par fidélité à une marque.** Chacun est compatible OpenAI sur le chemin du courtier, donc l'agent voit la même API quel que soit celui qui tourne en dessous.

| Backend | Rôle derrière le courtier |
|---|---|
| **Ollama** | Aucune gestion de processus par le courtier, chargement paresseux et déchargement sur inactivité natifs, magasin de modèles GGUF |
| **vLLM** | Débit concurrent maximal et surface OpenAI la plus large sur un seul modèle |
| **llama.cpp** | Souplesse GGUF sur du matériel contraint ou mixte, déport GPU fin |
| **Strata** | Un modèle à mélange d'experts bien plus gros que le GPU, avec déport en mémoire système |

*Pour la plupart des configurations d'agent à un seul utilisateur sur un GPU grand public, Ollama ou llama.cpp est le point de départ. Pensez à vLLM quand la concurrence compte et à Strata quand le modèle dépasse largement la carte.*

## Comment le courtier pilote les moteurs d’inférence {#comment-le-courtier-pilote-chaque-backend}

**Le cycle de chargement est la première vraie différence.** Ollama gère sa propre résidence de modèle. Les trois autres chargent un modèle au démarrage du processus, donc un courtier les démarre à la première requête et les arrête quand ils sont inactifs.

| Backend | Chargement du modèle et cycle de vie |
|---|---|
| **Ollama** | Chargement paresseux natif à la première requête. Le courtier ne le lance jamais. Le déchargement s'appuie sur `keep_alive` |
| **vLLM** | Charge un modèle au démarrage du processus. Le courtier démarre le processus à la première requête, l'arrête quand il est inactif |
| **llama.cpp** | Charge un GGUF au démarrage du processus. Le courtier démarre et arrête le processus `llama-server` |
| **Strata** | Chargement au démarrage du processus. Le courtier gère le démarrage et l'arrêt. Le comportement natif d'inactivité n'est pas documenté |

Le chargement paresseux d'Ollama suit l'[API Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), où `keep_alive` vaut `5m` par défaut et une valeur de `0` décharge le modèle immédiatement. Le courtier pilote cela nativement plutôt que de tuer un processus. Pour vLLM, llama.cpp et Strata, « déchargement sur inactivité » signifie que le courtier arrête le processus enfant lors de son balayage d'inactivité, libérant la VRAM que le processus occupait.

**Une mise en garde sur le comportement d'inactivité de vLLM.** vLLM expose des points de terminaison natifs de mode sommeil pour libérer et recharger la mémoire du moteur sans redémarrage complet. Un courtier qui arrête le processus n'utilise pas ces points de terminaison. Limitez toute affirmation « l'inactivité libère la VRAM » pour vLLM au comportement d'arrêt de processus, sauf si votre courtier pilote le mode sommeil.

______

## Contrôles de santé sans chargement

**Une sonde de santé doit vous dire qu'un modèle est vivant sans forcer un chargement à froid.** Seul Ollama offre une sonde découplée du chargement. Les runtimes gérés par le courtier sont contrôlés pour leur vivacité pendant que leur processus tourne, et un backend déchargé est signalé comme non chargé plutôt que lancé pour répondre à un ping.

| Backend | Sonde de vivacité sans chargement de modèle |
|---|---|
| **Ollama** | `GET /api/tags` liste les modèles sans charger. La résidence apparaît via `GET /api/ps` |
| **vLLM** | `GET /health` pendant que le processus tourne. Déchargé apparaît comme non chargé, sans lancement |
| **llama.cpp** | `GET /health` renvoie 503 pendant le chargement et 200 quand il est prêt. Contrôlé seulement pendant l'exécution |
| **Strata** | Une route de santé par défaut répond 200 pendant que le processus possédé par le courtier tourne |

Le `GET /api/ps` d'Ollama est le point fort. Il indique ce qui réside en VRAM et en RAM à l'instant présent, une vue que les trois autres ne fournissent pas sans chargement.

**Traitez `/health` de llama.cpp comme un portillon de disponibilité, pas comme un simple ping de vivacité.** Son [README du serveur](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) documente une réponse 503 signalant « Loading model » pendant le chargement des poids et une réponse 200 signalant `{"status":"ok"}` une fois prêt. Tenez compte de la fenêtre 503 quand vous réglez les délais de disponibilité.

Une paire de sondes minimale ressemble à ceci. Les deux commandes sont non testées et illustratives, et l'hôte et le port sont des espaces réservés selon la règle de rédaction.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Comportement documenté de `/health` de llama.cpp, d'après le README du serveur consulté le 20 octobre 2026, pas une sortie capturée :

```text
Chargement : HTTP 503, le corps indique "Loading model"
Prêt :        HTTP 200, le corps indique {"status":"ok"}
```

## Pilotage de plusieurs GPU {#contrôle-multi-gpu}

**Chaque backend répartit un modèle sur plusieurs cartes avec un levier différent.** llama.cpp utilise des répartitions fractionnaires, vLLM un degré de parallélisme entier, Ollama règle le placement sur le démon et Strata garde la répartition propre au déploiement.

| Backend | Mécanisme multi-GPU |
|---|---|
| **Ollama** | Réglé sur le démon avec `CUDA_VISIBLE_DEVICES` et `OLLAMA_*`, pas par le courtier |
| **vLLM** | `--tensor-parallel-size` (entier) et `--pipeline-parallel-size`, plus `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` avec des fractions `--tensor-split` et le déport `--n-gpu-layers` |
| **Strata** | Deux ou trois cartes de même modèle partagent un modèle. Les options exactes de répartition dépendent du déploiement |

La répartition pratique est celle-ci. vLLM veut des GPU entiers et un degré de parallélisme, donc deux cartes signifient `--tensor-parallel-size 2`. llama.cpp accepte des fractions via `--tensor-split` et déporte un nombre choisi de couches avec `--n-gpu-layers`, ce qui convient aux cartes inégales ou à un mélange carte et processeur. La documentation publique de Strata indique que deux ou trois cartes de même modèle partagent un modèle et ne publie pas d'option de répartition de style courtier, donc traitez son mappage multi-GPU comme propre au déploiement plutôt que comme une CLI confirmée.

______

## Interface selon le protocole OpenAI {#surface-compatible-openai}

**Les quatre servent `POST /v1/chat/completions` via le courtier**, en flux et hors flux, avec le modèle amont épinglé à l'identifiant de modèle du runtime. Au-delà de ce socle commun, les surfaces divergent.

| Backend | Points de terminaison exposés |
|---|---|
| **Ollama** | `/v1/chat/completions` compatible OpenAI, plus `/api/*` natif. Chat et flux |
| **vLLM** | La plus large : `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, `/v1/messages` d'Anthropic |
| **llama.cpp** | Chat, complétions et plongements OpenAI, `/v1/messages` d'Anthropic, une route de rerangement et du JSON contraint par schéma |
| **Strata** | `/v1` compatible OpenAI, `/v1/messages` d'Anthropic et `/v1/responses` d'OpenAI Responses |

**Un détail vLLM influence le routage.** vLLM ignore le champ `user` d'OpenAI, comme le note la [référence de service en ligne vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Si vous comptez sur un routage de session persistant, pilotez-le avec l'en-tête de session du courtier plutôt qu'avec la valeur `user`, puisque vLLM n'honorera pas `user`.

**llama.cpp ajoute une sortie contrainte par schéma.** Son serveur prend en charge les contraintes de grammaire GBNF, donc vous imposez une structure JSON valide au niveau du backend. Notez que la route native `/completion` n'est pas compatible OpenAI. Utilisez `/v1/completions` pour les clients OpenAI.

## Quantification et format des poids

**Le format du modèle décide du backend que vous envisagez même.** Trois des quatre vivent dans le monde GGUF. vLLM est l'exception.

| Backend | Quantification et format des poids |
|---|---|
| **Ollama** | Magasin de modèles GGUF, quantification choisie par `model:tag` comme `q4_0` ou `q8_0` |
| **vLLM** | Poids au format Hugging Face, FP16 et BF16 plus AWQ, GPTQ et FP8, selon la version |
| **llama.cpp** | GGUF, F16 et quantifié, avec quantification du cache KV sélectionnable via `--cache-type-k` et `--cache-type-v` |
| **Strata** | GGUF, construit sur llama.cpp et ggml, livrant les variantes IQ3_S, Q2_0 et IQ2_XS |

*La prise en charge de la quantification par vLLM dépend de la version. Épinglez toute affirmation sur AWQ, GPTQ ou FP8 à votre version installée de vLLM plutôt que de supposer une matrice fixe.*

## La réalité de la VRAM avant de vous engager

**La taille du fichier de poids est un plancher, pas un budget.** Une taille de fichier GGUF en Go décimaux vous donne les poids, pas la mémoire en fonctionnement. Ajoutez le cache KV, qui grandit avec la longueur du contexte, plus les tampons du runtime.

Pour donner une idée d'échelle sur un modèle de classe 27B, les tables publiques de fichiers GGUF montrent un poids Qwen3.8 27B Q4_K_M à **17,44 Go** et un poids ISTA-DASLab GSQ-RCO IQ3_S à **11,8 Go**. Une carte de 16 GiB contient environ 17,18 milliards d'octets, donc les poids Q4_K_M ne laissent aucune place avant le cache KV, alors que IQ3_S en laisse. Ce sont des tailles de poids seulement, et elles n'incluent pas la mémoire du runtime.

Ne refaites pas les budgets complets ici. Les guides matériels font déjà l'arithmétique :

- [16 Go de VRAM suffisent-ils pour un LLM local ?](/articles/is-16gb-vram-enough-local-llm/) pour le cas des 16 GiB.
- [Guide des modèles, GPU et contexte pour l'IA locale](/articles/local-ai-model-gpu-context-guide/) pour faire correspondre la taille du modèle à la carte et au contexte.
- [Cours de serveur IA local sécurisé (en anglais)](https://simeononsecurity.com/local-ai-secure-server-course-start/) pour la construction de bout en bout.

### Calcule l’espace restant

Dans l’exemple de **11,8 GB**, divise 11,8 milliards d’octets par 1 073 741 824 pour obtenir environ **10,99 GiB**. Si tu charges tous ces octets sur un appareil de 16 GiB, il reste environ **5,01 GiB** avant les autres allocations. Si l’affichage et les autres tâches occupent déjà 2 GiB, il reste environ **3,01 GiB** pour le contexte, les tampons d’exécution et la marge de sécurité.

Compare le pic de consommation pendant la requête la plus longue que tu prévois avec la capacité disponible. Une courte réponse de chat ne valide pas cette requête longue.

## Strata et le cas du modèle surdimensionné

**Strata existe pour une seule tâche : exécuter un modèle bien plus gros que le GPU.** Le [projet Strata](https://github.com/Niko1221/Strata) exécute Qwen3.8-Flash-Next, un modèle à mélange d'experts de 125 milliards de paramètres, sur un PC de jeu en gardant les experts fréquemment utilisés sur la carte et l'ensemble complet des experts en mémoire système. Le projet est sous licence MIT et construit sur llama.cpp et ggml.

Une exécution tierce publiée illustre la répartition de mémoire. Sur une RTX 4060 Ti avec 16 Go de VRAM et 64 Go de RAM, la configuration rapportée chargeait 46,84 GiB de poids d'experts et gardait 4 431 experts résidents dans 8,45 GiB de mémoire GPU, avec IQ3_S sur un contexte de 65 536. Ces chiffres décrivent une exécution rapportée sur un modèle à mélange d'experts. Ne les généralisez pas à un modèle dense de 7B ou 27B. L'[article sur le codage local Strata et OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) couvre cette configuration en entier.

**Traitez les détails du cycle de vie de Strata comme gérés par le courtier.** Sa documentation publique décrit l'application sur localhost et les surfaces OpenAI, Anthropic et Responses, mais elle ne publie ni chemin de santé de style courtier, ni mécanisme d'arrêt sur inactivité, ni options multi-GPU exactes. Laissez le courtier posséder le démarrage et l'arrêt, et vérifiez tout comportement natif d'inactivité ou de répartition sur votre version installée.

______

## Quel moteur d’inférence choisir {#quel-backend-derrière-votre-courtier}

**Faites correspondre le backend au format du modèle, au GPU et à la concurrence attendue.** Les règles ci-dessous se rapportent directement aux différences ci-dessus.

- **Choisissez Ollama quand vous voulez zéro gestion de processus par le courtier et un déchargement natif sur inactivité.** C'est le seul backend que le courtier ne lance pas. Il charge paresseusement à chaque requête, se décharge selon `keep_alive` et donne une vraie vue de résidence sans chargement via `/api/ps`.
- **Choisissez vLLM quand vous avez besoin de débit concurrent et de la surface OpenAI la plus large sur un seul modèle.** Attendez-vous à une première requête lente pendant le chargement au démarrage, dimensionnez généreusement les délais de disponibilité et pilotez le routage persistant avec l'en-tête de session du courtier puisque vLLM ignore `user`.
- **Choisissez llama.cpp quand vous voulez la souplesse GGUF sur du matériel contraint ou mixte.** Déport par couche, répartitions GPU fractionnaires, quantification du cache KV, JSON contraint par GBNF, et les surfaces OpenAI comme Anthropic. Rappelez-vous la fenêtre 503 sur `/health` pendant le chargement.
- **Choisissez Strata quand l'objectif est un modèle à mélange d'experts bien plus gros que le GPU.** Il garde les experts chauds sur la carte et le reste en RAM. Laissez le courtier gérer le processus et traitez les détails d'inactivité, de santé et de répartition comme propres au déploiement.

| Si vous voulez | Commencez par |
|---|---|
| **Aucune surveillance de processus et déchargement natif** | Ollama |
| **Une forte concurrence et la surface d'API la plus large** | vLLM |
| **Un déport fin sur un GPU petit ou mixte** | llama.cpp |
| **Un modèle MoE de plus de 100B sur une carte grand public** | Strata |

## Regrouper les moteurs derrière le courtier {#placez-nimporte-lequel-derrière-un-pool}

**Quand un nom de modèle public a besoin de capacité ou de bascule, regroupez plusieurs backends dans un pool de courtier.** Le routage persistant garde une conversation au chaud sur un membre du pool pour la localité KV, et la bascule réessaie un autre membre en cas d'erreur avant le premier octet d'un flux. La bascule ne passe jamais silencieusement à un autre modèle. Un membre disparu est marqué en échec par le contrôle de santé sans chargement plutôt que lancé pour répondre.

C'est ici que le courtier gagne sa place. L'agent garde un point de terminaison et un nom de modèle pendant que la couche des backends monte en charge, se vide et se rétablit en dessous.

## Étapes suivantes

- Lisez [Un point de terminaison pour chaque modèle : construire un courtier IA compatible OpenAI (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) pour la couche qui achemine vers ces backends.
- Lisez [Routage automatique de l'IA locale et cloud dans un seul mélange (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) pour mélanger des backends locaux et des modèles hébergés.
- Lisez le maître de la série, [Hermes Agent et IA locale : un flux de travail agentique intermédié (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), pour la pile complète.
- Dimensionnez votre matériel avec le [guide des modèles, GPU et contexte pour l'IA locale](/articles/local-ai-model-gpu-context-guide/) avant de vous engager sur un modèle.

Poursuivez avec [Leçon 3 : le courtier compatible OpenAI (en anglais)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
