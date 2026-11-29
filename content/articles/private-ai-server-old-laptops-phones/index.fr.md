---
title: "Quels anciens ordinateurs portables, PC et téléphones valent la peine d’être réutilisés pour une IA privée ?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Mesurez les performances d’un ancien ordinateur, déterminez quand répartir les tâches ou scinder un modèle, puis vérifiez la confidentialité, l’état de la batterie et le coût de l’électricité avant de faire tourner un serveur à domicile."
genre: ["IA locale", "Laboratoire informatique à domicile"]
tags: ["inférence locale", "réemploi de matériel", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Un téléphone envoie une requête de discussion à un ordinateur de bureau pendant qu’un portable traite une tâche de transcription distincte."
coverCaption: ""
---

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

## Lancer une discussion locale sur la machine la plus puissante

Utilisez la version officielle de llama.cpp adaptée à votre système d’exploitation et à votre matériel. Choisissez un **petit fichier GGUF contenant un modèle affiné pour suivre des instructions**, dont la licence autorise votre usage. Le format GGUF regroupe les données du modèle pour les moteurs d’inférence compatibles. Une fois `llama-server` accessible dans votre PATH, lancez le modèle à partir du fichier local dans un terminal. [Documentation du serveur llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Par défaut, le serveur écoute sur l’adresse de bouclage. Ouvrez l’adresse locale affichée au démarrage dans un navigateur **sur le même ordinateur**, puis soumettez une courte requête. Arrêtez le serveur qui s’exécute au premier plan avec `Ctrl+C` avant de mesurer les performances sur le même GPU. Si le modèle manque de mémoire, redémarrez avec un modèle plus petit ou limitez le contexte à 2 048 jetons avec `llama-server -m /path/to/model.gguf -c 2048`. Gardez assez de place dans cette limite pour la requête et la réponse.

## Mesurer séparément la vitesse en mode interactif et le débit par lots

Si vous disposez déjà d’une version compilée de llama.cpp et d’un modèle local au format GGUF, l’outil de mesure du projet teste séparément le traitement de la requête et la génération de la réponse. Remplacez le chemin d’exemple ci-dessous. Cet exemple tiré de la documentation utilise 512 jetons en entrée, 128 jetons en sortie et cinq répétitions. [Options de llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Relevez le **débit de traitement de la requête** (`pp`) et le **débit de génération** (`tg`). Avec votre requête réelle, mesurez ensuite le temps entre l’envoi et l’apparition du premier jeton, puis entre l’envoi et la fin de la réponse. Un modèle qui génère quatre jetons par seconde met environ 64 secondes à rédiger une réponse de 256 jetons *une fois la génération commencée*. Une longue requête ou un chargement à froid du modèle retarde l’apparition du premier mot. Pour une file de tâches traitées la nuit, comparez le nombre de tâches terminées par heure dont le résultat est exploitable. Une réponse rapide qui contient du code défectueux exige tout de même un nouvel essai.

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
