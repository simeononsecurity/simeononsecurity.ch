---
title: "Quels anciens ordinateurs portables, PC et téléphones valent la peine d’être réutilisés pour une IA privée ?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Utilisez le RPC de llama.cpp pour répartir un modèle sur deux ordinateurs, comparez les options d’Ollama et mesurez la vitesse de traitement des prompts, la marge mémoire et la puissance électrique sur du matériel de réserve."
genre: ["IA locale", "Laboratoire informatique à domicile"]
tags: ["inférence locale", "réemploi de matériel", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un téléphone envoie une requête de discussion à un ordinateur de bureau pendant qu’un portable traite une tâche de transcription distincte."
coverCaption: ""
---

**Un seul modèle sur deux ordinateurs ?** Lancez `llama-server` sur la machine qui contient le fichier du modèle et un worker RPC de llama.cpp sur l’autre. Le worker héberge une partie du modèle et effectue les calculs avec son propre matériel. Avec la version standard d’Ollama, un second serveur vous donne une autre destination à laquelle envoyer une requête entière. Pour choisir, demandez-vous ce qui vous manque : de la mémoire pour un seul modèle, du temps pour lire un long prompt ou de la capacité pour un deuxième utilisateur.

**Commencez par l’ordinateur le plus rapide que vous possédez déjà.** Soumettez une requête réelle à un modèle local, puis déterminez quel problème résoudrait un deuxième appareil. Un portable de réserve justifie sa consommation s’il termine des transcriptions pendant que le PC de bureau gère les conversations. Répartir un modèle entre les deux machines a du sens si aucune ne dispose de suffisamment de mémoire utilisable et si le modèle réparti répond assez vite pour votre tâche. Un ancien téléphone trouve souvent sa place comme client.

## Vérifier ce qui tient sur un seul appareil

Trois téléphones de 8 Go et un portable de 16 Go totalisent **40 Go de RAM installée**. Une application exécutée sur le portable n’a accès qu’à la mémoire du portable. Le système d’exploitation et les autres programmes en mobilisent une partie. Le moteur d’inférence a besoin de place pour les poids du modèle, les tampons temporaires et un cache clés-valeurs qui conserve des informations sur les jetons précédents. Des conversations plus longues et davantage d’utilisateurs simultanés augmentent ces besoins. Même si le fichier du modèle est plus petit que la RAM installée, testez son chargement avec la longueur de contexte prévue. [Taille du modèle, contexte et mémoire](/articles/local-ai-model-gpu-context-guide/)

| Matériel déjà disponible | Première tâche à essayer |
|---|---|
| **Ancien PC de bureautique ou portable** | Chargez localement un petit modèle quantifié. Chronométrez la production d’un résumé d’un document que vous utilisez régulièrement. |
| **PC de bureau conçu pour le jeu** | Vérifiez si le moteur d’inférence installé reconnaît le GPU. Surveillez la mémoire du GPU et la RAM du système pendant le chargement du modèle. |
| **Téléphone de réserve** | Utilisez le navigateur comme client de discussion ou exécutez une petite tâche hors ligne. Vérifiez l’état de la batterie avant de laisser l’appareil branché. |
| **Deuxième ordinateur suffisamment performant** | Confiez une tâche propre à cette machine, par exemple la transcription, la génération de représentations vectorielles pour la recherche ou l’exécution d’une deuxième instance du modèle conversationnel. |

La quantification stocke les poids avec une précision réduite pour diminuer leur empreinte mémoire. Un modèle à mélange d’experts n’utilise qu’une partie des poids de ses experts pour chaque jeton, mais le moteur d’inférence doit garder accès aux autres experts. Le déport vers le CPU ou le chargement à la demande depuis le stockage économise de la mémoire GPU au prix d’un temps de transfert supplémentaire. Testez le fichier exact du modèle, la version compilée du moteur d’inférence et la taille du contexte avant d’acheter un adaptateur, un commutateur réseau ou un GPU. [Inférence et prise en charge du matériel dans llama.cpp](https://github.com/ggml-org/llama.cpp)

### Quelle marge mémoire une seconde machine apporterait-elle ?

Prenons **Qwen2.5-14B-Instruct** pour estimer la mémoire nécessaire. Son fichier GGUF en Q4_K_M occupe 8,99 Go sur disque, soit environ 8,37 Gio. Un GPU doté de 8 Gio ne suffit déjà pas pour le fichier seul. Commencez par mesurer séparément la VRAM libre et la RAM système libre sur chaque machine. Sur un appareil à mémoire unifiée, le CPU et le GPU partagent la même mémoire. Les compter séparément doublerait la capacité apparente. [Taille des fichiers quantifiés](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

La longueur du contexte change les besoins en mémoire. Ce modèle comporte 48 couches, huit têtes de clés et de valeurs et 128 valeurs par tête (5 120 dimensions cachées divisées par 40 têtes d’attention). Avec des clés et des valeurs sur 16 bits, le cache d’un token occupe environ **192 Kio** : deux tableaux × 48 couches × huit têtes × 128 valeurs × deux octets. Pour une seule séquence, 2 048 tokens nécessitent environ 0,375 Gio de cache. À 8 192 tokens, le cache nécessite 1,5 Gio. En ajoutant la taille du fichier, on obtient des estimations de **8,75 Gio et 9,87 Gio**, hors tampons de calcul, allocations et système d’exploitation. Le calcul varie selon le modèle et le format du cache. [Configuration du modèle Qwen](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Avec 6 Gio libres sur le GPU du PC de bureau et 4 Gio libres sur le worker, il ne reste qu’environ 0,13 Gio dans l’exemple au contexte le plus long. Essayez un contexte plus court ou placez quelques couches dans la RAM de l’hôte, puis mesurez. Un ThinkPad W530 avec 32 Go de DDR3, une Quadro K2000M de 2 Go et un SSD pose une autre question. Commencez par l’inférence sur CPU et relevez les débits de traitement du prompt et de génération. Vérifiez que la Quadro figure dans la liste des périphériques de votre moteur d’inférence avant d’inclure sa VRAM dans le calcul. Si le CPU lit les longs documents trop lentement pour une conversation interactive, essayez de produire un résumé pendant la nuit avant d’ajouter le portable comme worker RPC. [Configuration du ThinkPad d’un lecteur](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Les poids de Qwen2.5-14B et le cache F16 nécessitent environ 8,75 Gio à 2 048 tokens et 9,87 Gio à 8 192 tokens, hors tampons de calcul." >}}

## Lancer une discussion locale sur la machine la plus puissante

Utilisez la version officielle de llama.cpp adaptée à votre système d’exploitation et à votre matériel. Choisissez un **petit fichier GGUF contenant un modèle affiné pour suivre des instructions**, dont la licence autorise votre usage. Le format GGUF regroupe les données du modèle pour les moteurs d’inférence compatibles. Une fois `llama-server` accessible dans votre PATH, lancez le modèle à partir du fichier local dans un terminal. [Documentation du serveur llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Par défaut, le serveur écoute sur l’adresse de bouclage. Ouvrez l’adresse locale affichée au démarrage dans un navigateur **sur le même ordinateur**, puis soumettez une courte requête. Arrêtez le serveur qui s’exécute au premier plan avec `Ctrl+C` avant de mesurer les performances sur le même GPU. Si le modèle manque de mémoire, redémarrez avec un modèle plus petit ou limitez le contexte à 2 048 jetons avec `llama-server -m /path/to/model.gguf -c 2048`. Gardez assez de place dans cette limite pour la requête et la réponse.

### Ajouter un second ordinateur derrière llama-server

Utilisez deux machines de confiance avec la même révision de llama.cpp. Les commandes ci-dessous correspondent à la révision du projet amont consultée le 28 novembre 2026. Elles servent d’exemples de documentation. Compilez llama.cpp sur les deux machines avec `-DGGML_RPC=ON` et le backend adapté à leur matériel, par exemple `-DGGML_CUDA=ON` pour un GPU NVIDIA pris en charge. Dans cette révision, le binaire du worker est `ggml-rpc-server`. Par défaut, il expose les accélérateurs pris en charge ou, à défaut, un périphérique CPU. Utilisez le worker CPU pour tester la RAM système disponible. Gardez le fichier GGUF sur l’hôte principal. [Guide de compilation et d’utilisation du RPC pour cette révision](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**Sur le worker**, exécutez la commande suivante depuis le répertoire de compilation. Dans le journal de démarrage, vérifiez que le worker écoute sur l’interface de bouclage et que le nom du périphérique et la mémoire libre correspondent à vos attentes. L’option `-c` du worker met les gros tenseurs en cache sur son disque pour les chargements suivants. Utilisez une machine de confiance disposant de suffisamment d’espace pour ce cache.

```bash
./bin/ggml-rpc-server -c
```

**Sur l’hôte principal**, redirigez un port local via SSH. Remplacez `user@worker.example` par le nom d’utilisateur SSH et l’adresse du worker. Laissez ce terminal ouvert. La connexion SSH transporte le trafic de cet essai sur TCP. Le service RPC reste à l’écoute sur l’interface de bouclage du worker. Le projet RPC présente ce backend comme expérimental et inadapté aux réseaux ouverts ou aux environnements sensibles. [Redirection de port locale avec SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**Dans un second terminal sur l’hôte principal**, démarrez le serveur avec le RPC activé et le même fichier GGUF que lors de votre test local. Ici, `-c 2048` fixe la longueur du contexte. Le mode layer place des parties successives du modèle sur les périphériques sélectionnés. L’hôte principal fournit l’interface de conversation.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Repérez les allocations de tampons distants dans les journaux de démarrage et vérifiez que la mémoire utilisée par le worker augmente au chargement du modèle. Envoyez le même prompt que lors de l’essai sur un seul hôte. Si le périphérique distant n’apparaît pas, vérifiez le tunnel, les deux compilations et le journal de démarrage du worker. Si un worker lent reçoit trop de couches, vérifiez l’ordre des périphériques et essayez un autre ratio pour `--tensor-split`. Par défaut, la mémoire disponible détermine la part attribuée à chaque périphérique. Comparez les débits de traitement du prompt et de génération après chaque modification. Si le cache du worker contient déjà des poids, ceux-ci n’ont pas à être retransférés au chargement. Chaque token généré dépend toujours des couches distantes. [Options de sélection des périphériques et de répartition du serveur](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### Qu’est-ce qui change si vous préférez Ollama ?

| Votre matériel ou votre charge de travail | Configuration à comparer |
|---|---|
| **Deux GPU dans un même ordinateur** | La version standard d’Ollama privilégie un seul GPU si le modèle y tient et répartit les modèles plus volumineux entre les GPU disponibles sur l’hôte. Exécutez `ollama ps` pendant que le modèle est chargé pour vérifier sa répartition entre CPU et GPU. |
| **Deux ordinateurs, deux requêtes indépendantes** | Exécutez un modèle complet sur chaque serveur Ollama. Acheminez les conversations vers le PC de bureau et les résumés vers le portable, ou utilisez des modèles identiques pour servir plusieurs utilisateurs en parallèle. En configurant un client pour qu’il pointe vers l’autre serveur, vous changez l’hôte qui répond. |
| **Deux ordinateurs, un modèle trop volumineux** | La répartition multi-GPU documentée pour la version standard d’Ollama couvre un seul serveur. Utilisez le RPC de llama.cpp pour répartir un GGUF ou comparez un fork tiers d’Ollama conçu pour les clusters à votre configuration locale de référence. Le projet amont suit séparément la demande d’inférence sur plusieurs hôtes. |

Les essais d’un fork d’Ollama conçu pour les clusters illustrent cette différence sur deux GX10 de 128 Go reliés à 200 Gb/s. GPT-OSS 120B tenait sur une seule machine. Avec 512 tokens en entrée, 128 tokens générés et un contexte réglé à 32 768 tokens, les mainteneurs ont mesuré **42,7 tokens générés/s sur un seul hôte, 33,8 avec une répartition par couches et 58,1 avec le parallélisme tensoriel**. Les chargements à froid ont pris respectivement 18, 78 et 86 secondes. Un modèle DeepSeek de 156 Go dépassait la capacité mémoire d’un hôte et a atteint 14,5 tokens générés/s avec ses couches réparties sur les deux machines. Ces débits à chaud sont des moyennes sur trois essais, avec une autre charge de travail sur la première machine. Un réseau Ethernet domestique et des GPU de modèles différents demandent leurs propres essais. [FAQ d’Ollama sur le placement des modèles](https://docs.ollama.com/faq) · [Demande de prise en charge de plusieurs hôtes dans le projet amont](https://github.com/ollama/ollama/issues/4643) · [Fork pour clusters et conditions des essais](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Mesurer séparément la vitesse en mode interactif et le débit par lots

Si vous disposez déjà d’une version compilée de llama.cpp et d’un modèle local au format GGUF, l’outil de mesure du projet teste séparément le traitement de la requête et la génération de la réponse. Remplacez le chemin d’exemple ci-dessous. Cet exemple tiré de la documentation utilise 512 jetons en entrée, 128 jetons en sortie et cinq répétitions. [Options de llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Relevez le **débit de traitement de la requête** (`pp`) et le **débit de génération** (`tg`). Avec votre requête réelle, mesurez ensuite le temps entre l’envoi et l’apparition du premier jeton, puis entre l’envoi et la fin de la réponse. Un modèle qui génère quatre jetons par seconde met environ 64 secondes à rédiger une réponse de 256 jetons *une fois la génération commencée*. Une longue requête ou un chargement à froid du modèle retarde l’apparition du premier mot. Pour une file de tâches traitées la nuit, comparez le nombre de tâches terminées par heure dont le résultat est exploitable. Une réponse rapide qui contient du code défectueux exige tout de même un nouvel essai.

### Mesurer le temps d’attente de vos utilisateurs

Gardez le même fichier de modèle, la même quantification, le même contexte, le même prompt et la même longueur de sortie demandée. Exécutez la même charge sur un seul hôte, puis sur les deux via le réseau. Répétez avec un nouveau prompt de longueur comparable pour que la mise en cache ne masque pas le coût de lecture d’un nouveau texte. Consignez séparément un essai à froid, puis prenez la médiane de cinq essais à chaud. Avec plusieurs utilisateurs, relevez le débit total et le temps d’attente de chacun. [Observation d’un lecteur sur le traitement des prompts](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Mesure | Comment l’interpréter |
|---|---|
| **Temps jusqu’au premier token** | Délai entre l’envoi de la requête et la réception du premier fragment de texte en streaming. Un chargement à froid, une file d’attente et un long prompt allongent tous ce délai. |
| **Tokens d’entrée et de sortie par seconde** | Dans Ollama, pour un prompt entièrement absent du cache, divisez `prompt_eval_count` par `prompt_eval_duration`. Pour la sortie, divisez `eval_count` par `eval_duration`. Multipliez chaque quotient par un milliard, car les durées sont exprimées en nanosecondes. |
| **Pics de mémoire et swap** | Relevez les pics d’utilisation de la RAM et de la VRAM pour chaque appareil, ainsi que l’activité du swap pendant la génération. PhoneBorg a indiqué un besoin de 14,5 Go pour 15,1 Go libres au total sur deux téléphones. Quand l’un des téléphones a utilisé entre 1 et 2,5 Go de swap, le débit de génération est passé de 2,4 à 0,26 token/s. |
| **Chargement à froid, rechargement à chaud et énergie** | Consignez séparément les temps de chargement, en secondes. À 1 Gb/s, transférer 8 Gio prend environ 69 secondes, même au débit nominal de la liaison et hors surcoût des protocoles. Pour mesurer l’énergie consommée par tâche terminée, branchez les deux machines sur des wattmètres et mesurez la consommation pour la même charge de travail. |

Supposons qu’un document contienne 4 000 tokens d’entrée absents du cache et que la réponse compte 200 tokens. À 100 tokens d’entrée/s et 10 tokens de sortie/s, la lecture prendrait 40 secondes et la rédaction 20. Doubler le débit de sortie ferait gagner 10 secondes. Doubler le débit de traitement du prompt en ferait gagner 20. Ces estimations excluent la mise en file d’attente et le chargement. Dans Ollama, `load_duration` indique le temps de chargement. Mesurez côté client le délai jusqu’au premier token sur une requête en streaming. [Champs de durée d’Ollama](https://docs.ollama.com/api/generate) · [Mesures de PhoneBorg sous pression mémoire](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## Acheminer des tâches indépendantes ou répartir un seul modèle ?

{{< youtube id="HacERJp2D9o" enable="true" title="Gardez votre ancien téléphone et intégrez-le à votre système d’IA local" >}}

Le **routage des requêtes** envoie chaque tâche entière à un seul appareil. Par exemple, un ancien portable transcrit un entretien pendant que le PC de bureau résume l’enregistrement précédent. Pour servir plusieurs utilisateurs simultanément, Open WebUI prend en charge plusieurs serveurs Ollama. Lorsque les identifiants de modèle correspondent, Open WebUI sélectionne un serveur d’inférence pour chaque requête. Utilisez la même version du modèle et la même quantification sur les deux serveurs si les utilisateurs attendent des réponses cohérentes. Le routage augmente le nombre de tâches que vous pouvez traiter en parallèle. Chaque réponse est générée à la vitesse du serveur sélectionné pour sa requête. [Connexions d’Open WebUI aux serveurs Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

La **répartition par couches** distribue un seul modèle entre plusieurs machines. Pour une même réponse, les valeurs intermédiaires transitent par le réseau à mesure que les groupes de couches traitent chaque jeton les uns après les autres. Un nœud de calcul lent ou une liaison à forte latence fait attendre l’utilisateur à chaque passage d’un nœud à l’autre. Le **parallélisme tensoriel** répartit les opérations au sein des couches entre les nœuds de calcul et exige des échanges fréquents. Des processeurs de même modèle et des liaisons filaires fiables constituent une meilleure base pour cette architecture. [Moteur RPC de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Les mesures de deux projets montrent pourquoi le nombre d’appareils, à lui seul, renseigne peu. Comparez les résultats *au sein de chaque essai*. Les projets ont utilisé des modèles, des moteurs d’inférence et du matériel différents.

| Projet et modèle | Jetons générés par seconde |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, via USB | Deux téléphones : **2,57**. Cinq téléphones : **1,66**. Les appareils supplémentaires ont aussi fait passer le temps de chargement à froid de 6,6 à 10,7 minutes. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 sur des cartes Raspberry Pi 5 de 8 Go | Une carte : **5,95**. Deux : **10,33**. Quatre : **13,68**. Chaque essai a traité 19 jetons en entrée et en a généré 77. |

La configuration à cinq téléphones a fourni davantage de mémoire au modèle au total et réduit le débit de génération d’environ 35 % par rapport à la paire, plus rapide. Quatre cartes Pi identiques ont atteint environ 2,3 fois le débit d’une seule carte. Si le modèle tient sur votre machine la plus rapide, commencez par tester une deuxième tâche indépendante. Si le modèle ne se charge pas, comparez la répartition sur un réseau filaire à l’exécution d’un modèle plus petit ou au déport vers le CPU sur votre machine la plus rapide. [Mesures de PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Mesures de Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Trois usages pour votre matériel de réserve

**Un ancien GPU dans un second PC.** Un utilisateur a exécuté Qwen2.5-72B-Instruct Q3_K_M sur deux PC reliés par Ethernet gigabit, équipés respectivement d’une RTX 3090 et d’une RTX 3060. Il a indiqué 20,7 Go sur la 3090, 10,5 Go sur la 3060, environ 4,3 Go de débordement dans la RAM système et un débit de 3,76 tokens générés/s. À ce rythme, produire 200 tokens prend environ 53 secondes une fois la génération lancée. Dans son message principal, l’utilisateur n’a précisé ni la longueur du prompt ni la révision du serveur qui permettrait de reproduire l’essai. Considérez ce retour comme un exemple de modèle ayant tenu en mémoire sur du matériel hétérogène. [Configuration de l’utilisateur avec une 3090 et une 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Un modèle à mélange d’experts offre une autre possibilité de placement à tester. Gardez le mécanisme d’attention et son cache sur l’hôte le plus rapide, puis essayez de déplacer les poids de certains experts vers le worker le plus lent si votre compilation prend en charge le placement des tenseurs. Utilisez les mêmes prompts et relevez les débits d’entrée et de sortie. La proposition ne s’accompagnait d’aucune mesure de gain de vitesse ni d’une répartition des tenseurs vérifiée pour un fichier GGUF précis. [Discussion sur le placement des experts](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Un téléphone comme worker du modèle.** La version cluster de PrivateLM utilise un coordinateur Android et associe des téléphones ou tablettes compatibles comme workers. Le développeur indique entre 4 et 5 tokens/s environ pour un modèle de 26 milliards de paramètres réparti sur quatre appareils. La RAM des téléphones, les limites de l’application et la quantification choisie déterminent quels modèles tiennent en mémoire. Sur un téléphone doté de seulement 1 Go de RAM, commencez par mesurer une tâche vocale ou une tâche utilisant la caméra, en l’exécutant seule. Un utilisateur a indiqué que ces tâches occupaient déjà presque toute la mémoire disponible. [Version cluster de PrivateLM](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Retour d’un utilisateur de téléphone à faible mémoire](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Pour faire l’essai avec 2 téléphones Android, suivez le [guide PrivateLM pour associer les appareils, charger le modèle et vérifier la part de chaque téléphone](/articles/run-one-llm-on-two-android-phones/).

**Un téléphone pour accélérer la lecture du prompt.** Le fork spécialisé de Backburner a associé un Mac M4 Pro doté de 24 Go à un iPhone 17 Pro Max via une liaison USB-C à 10 Gb/s. Avec 16 000 tokens de contexte sauvegardé, le projet a mesuré 18,8 secondes pour lire un ajout de 2 000 tokens sur le Mac et 13,1 secondes avec le téléphone. Lors d’un essai de génération distinct, avec un contexte de 27 000 à 33 000 tokens, les débits mesurés étaient de 25,0 et 25,1 tokens/s. Pour la révision d’un long document, le gain se situe dans l’attente plus courte avant le premier mot. [Conditions et résultats des essais de Backburner](https://github.com/StayLameBro/backburner#results)

## Réserver l’accès aux personnes autorisées et mesurer la consommation à la prise

**Vérifiez qui a accès à chaque service.** Par défaut, Ollama écoute sur l’adresse de bouclage et son API locale ne nécessite aucune authentification. Sous Linux, examinez les sockets en écoute avec `ss -ltnp`. Pour accéder au service hors de chez vous, rendez une interface avec authentification accessible via un VPN privé et restreignez l’accès aux serveurs d’inférence sous-jacents. Gardez les nœuds RPC expérimentaux de llama.cpp à l’écart des réseaux ouverts et des données sensibles. Vérifiez le modèle sélectionné, le recours éventuel au cloud, les extensions et les journaux avant d’envoyer des documents privés. [Paramètres réseau par défaut d’Ollama](https://docs.ollama.com/faq) · [Authentification de l’API d’Ollama](https://docs.ollama.com/api/authentication) · [Points à vérifier pour protéger la confidentialité de votre IA locale](/articles/local-ai-privacy-boundary/)

**Essayez le téléphone comme client.** Configurez une interface HTTPS avec authentification sur la machine hôte et laissez le serveur du modèle à l’écoute sur l’adresse de bouclage. Connectez le téléphone à votre réseau privé, ouvrez l’interface dans son navigateur, identifiez-vous et sélectionnez le même modèle local. Envoyez une requête sans contenu sensible, par exemple « Cite trois arbres. » Vérifiez que la requête figure dans le journal de la machine hôte et que la réponse s’affiche sur le téléphone. [Configurer un accès privé à un serveur d’IA local (en anglais)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Mesurez la puissance à la prise au repos et en charge.** À titre d’exemple, au tarif de 0,115 $/kWh, un ordinateur de 20 W allumé en permanence coûte environ **20,15 $ par an** en électricité. Un système qui tire en moyenne 4 W à la prise et génère 4,5 jetons par seconde prendrait environ **62 heures pour un coût de 0,03 $** pour générer un million de jetons en sortie. Cet exemple suppose une génération continue et exclut le chargement du modèle et les périodes d’inactivité. Si la machine reste en ligne pour traiter quelques requêtes chaque soir, la consommation au repos compte davantage qu’un faible coût par jeton.

Sur un téléphone qui ne vous sert plus, testez une tâche longue avec l’écran éteint. Lorsque la mémoire vient à manquer, Android en libère en arrêtant les processus moins prioritaires. Si un processus de calcul s’arrête en cours de tâche, un bon résultat sur un test court perd de sa valeur. [Gestion de la mémoire sous Android](https://developer.android.com/topic/performance/memory-management)

L’état de la batterie influe aussi sur la disponibilité de l’appareil. Si la batterie est gonflée ou si l’écran se décolle, faites intervenir le fabricant ou confiez l’appareil à une filière de recyclage adaptée. Google Research a décrit un **projet pilote mené avec 20 téléphones** pour noter des devoirs d’étudiants, ainsi qu’une installation prévue de 2 000 téléphones à l’université de Californie à San Diego. Pour adapter le matériel aux conditions d’un centre de données, les chercheurs ont utilisé des cartes mères extraites des téléphones et retiré les batteries. Le projet pilote de notation fournit des données sur le réemploi des composants. Ses résultats renseignent peu sur la vitesse d’un modèle de langage exécuté sur un téléphone intact. [Projet de réemploi de téléphones de Google Research](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Consignes de Google en cas de batterie gonflée](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Gardez l’appareil supplémentaire si un modèle tient désormais en mémoire, si deux tâches se terminent plus vite ou si la machine la plus puissante reste en veille pendant qu’un appareil plus modeste traite les tâches légères.** Avant et après le changement, utilisez la même requête et la même longueur de réponse, puis notez le relevé du compteur électrique. Ces trois vérifications vous aident à déterminer si votre prochaine amélioration passe par un câble, davantage de mémoire ou aucun changement.

## Références

- [RepoChad, « Gardez votre ancien téléphone et intégrez-le à votre IA locale » (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Méthodes et résultats des mesures de performance de PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Essai de Distributed Llama avec une, deux et quatre cartes](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Documentation de l’outil de mesure des performances de llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, « Une plateforme informatique à faible empreinte carbone à partir de vos anciens téléphones »](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
