---
title: "Tests de performances des NVIDIA RTX PRO Blackwell pour l’IA locale : de 16 à 96 Go"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Comparez cinq GPU RTX PRO Blackwell en conversation locale, en génération vidéo et avec des agents de programmation exécutés en parallèle. Voyez dans quels cas 24, 32, 48 ou 96 Go de VRAM changent le résultat."
genre: ["Matériel pour l’IA", "IA locale"]
tags: ["NVIDIA RTX PRO Blackwell", "Tests de performances des GPU", "VRAM", "agents de programmation", "génération vidéo", "délai avant le premier jeton", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Comparaison de cinq cartes RTX PRO Blackwell selon leur capacité mémoire, de 16 Go sur la 2000 à 96 Go sur la 6000."
coverCaption: ""
---

Pour une station de travail destinée à la conversation locale et à la génération vidéo, je m’arrêterais à la **RTX PRO 4500 de 32 Go**. La carte de 24 Go prenait déjà en charge un modèle de 27 milliards de paramètres en précision 4 bits. La carte de 32 Go a pu charger la version 8 bits et mener à bien les neuf tâches vidéo. Le passage à 48 Go n’a permis de charger aucun modèle supplémentaire parmi les huit modèles testés, mais a fait passer le nombre d’agents de programmation simultanés de **neuf à 16**. [Tests de performances d’Alex Ziskind](#references)

Votre choix dépend de ce qui doit tenir en mémoire en même temps. Pour une seule personne, dimensionnez la carte en fonction de votre modèle ou du rendu le plus exigeant. Pour un serveur partagé, prévoyez de la mémoire pour les conversations en plus des poids. Un serveur de modèles partage une seule copie des poids entre les utilisateurs. Chaque conversation active a toutefois besoin de mémoire pour sa propre invite et sa réponse.

## De combien de mémoire un agent de programmation a-t-il besoin ?

Un agent de programmation lit des fichiers, appelle des outils et réutilise les résultats lors des tours suivants. Chaque session ouverte conserve l’état de la conversation en mémoire GPU. Le test **Agent Headroom** a rejoué une session de programmation enregistrée, appels d’outils compris, avec le même modèle 9B sur cinq cartes. Chaque agent disposait d’un contexte allant jusqu’à 64 000 jetons. Un agent était comptabilisé uniquement s’il terminait tous ses tours. [Test des agents de programmation](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

De la plus petite à la plus grande carte, une capacité mémoire six fois supérieure a permis d’exécuter **19 fois plus d’agents**. Une seule copie du modèle occupait de la mémoire sur chaque carte. Une fois cet espace réservé, la mémoire restante servait à héberger davantage de sessions. Ces sessions se partageaient toujours les ressources de calcul et la bande passante mémoire. Aux deux niveaux de charge testés, un agent sur la 4500 générait du texte plus vite qu’un agent sur la 6000, mais la 6000 prenait en charge 29 agents de plus en parallèle.

| Modèle RTX PRO et VRAM | Agents ayant terminé tous leurs tours | Débit par agent à cette charge |
|---|---:|---:|
| **2000 · 16 Go** | 2 | Non communiqué |
| **4000 · 24 Go** | 5 | Non communiqué |
| **4500 · 32 Go** | 9 | Environ 61 jetons/s |
| **5000 · 48 Go** | 16 | Non communiqué |
| **6000 Max-Q · 96 Go** | 38 | Environ 19 jetons/s |

{{< figure src="agent-capacity.webp" alt="Sur les cinq cartes RTX PRO, le nombre d’agents simultanés ayant terminé tous leurs tours passe de 2 à 5, 9, 16 et 38." caption="Sessions terminées avec un modèle 9B partagé et une fenêtre de contexte de 64K jetons par agent." >}}

## Pourquoi les utilisateurs attendent même quand le modèle est chargé

Le **délai avant le premier jeton** mesure le temps écoulé entre l’envoi d’une requête et l’arrivée du premier élément de réponse. Lors du test avec 64 requêtes simultanées adressées à vLLM, chaque utilisateur envoyait 1 024 jetons et en demandait 256 en retour. Avec Gemma 4 31B, ce délai est passé de **29 secondes sur la 5000 de 48 Go à 2,3 secondes sur la 6000 de 96 Go**. Pour une équipe qui attend devant un terminal, ces 26,7 secondes comptent davantage que la vitesse de génération du reste d’une réponse courte. [Test sur un serveur partagé](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

La carte de 32 Go illustre l’attente en file avec un autre modèle. Une fois le modèle 27B chargé, la 4500 pouvait stocker environ **65 000 jetons** dans son cache de clés et de valeurs (KV). Ce cache conserve les clés et les valeurs des jetons précédents pour éviter au modèle de les recalculer à chaque étape. Si les 64 requêtes atteignaient toutes leur longueur maximale en même temps, elles totaliseraient **81 920 jetons**, soit 64 × (1 024 + 256). Les invites à elles seules représentaient 65 536 jetons, déjà proches de la capacité estimée et arrondie du cache. Le délai avant le premier jeton a atteint **24,2 secondes**. La pression sur le cache explique en partie ce délai, sachant que les ressources de calcul et la bande passante diffèrent aussi d’une carte à l’autre. Ces temps illustrent des charges de travail précises. La statistique de latence exacte, le nombre d’exécutions et les réglages du cache ne sont pas précisés. [Explication du cache KV par vLLM](https://docs.vllm.ai/en/latest/design/paged_attention/)

Pour permettre une comparaison directe, le tableau et le graphique ci-dessous présentent les résultats obtenus avec **Gemma 4 31B** sur les deux cartes.

| Modèle RTX PRO et VRAM | Délai avant le premier jeton avec 64 requêtes |
|---|---:|
| **5000 · 48 Go** | 29 secondes |
| **6000 Max-Q · 96 Go** | 2,3 secondes |

{{< figure src="first-token-wait.webp" alt="Avec Gemma 4 31B et 64 requêtes, le délai avant le premier jeton est de 29 secondes sur la PRO 5000 et de 2,3 secondes sur la PRO 6000." caption="Même modèle et mêmes longueurs de requête sur les deux cartes. Plus la barre est courte, moins l’attente est longue." >}}

## Ce que changent 24 ou 32 Go pour une seule tâche

Pour la conversation interactive, vérifiez d’abord si le modèle **tient entièrement sur le GPU**. Les cinq cartes ont été testées dans la même station de travail Dell Precision équipée d’un processeur Xeon et de 128 Go de RAM système. La carte de 96 Go était la RTX PRO 6000 Blackwell Max-Q Workstation Edition. Une exécution de Qwen 27B en 4 bits nécessitait environ 16,6 Go. Sur la RTX PRO 2000 de 16 Go, le CPU prenait en charge une partie des calculs. Sur la RTX PRO 4000 de 24 Go, le modèle tenait entièrement en mémoire GPU. Le débit est passé de **12,9 à 32,3 jetons par seconde**, soit une vitesse environ 2,5 fois supérieure. La carte de 96 Go a atteint environ 80 jetons par seconde sur la même tâche de conversation. [Test en mode mono-utilisateur](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| Modèle RTX PRO et VRAM | Matériel utilisé pour exécuter le modèle 4 bits | Débit de Qwen 27B |
|---|---|---:|
| **2000 · 16 Go** | GPU et CPU | 12,9 jetons/s |
| **4000 · 24 Go** | GPU seul | 32,3 jetons/s |
| **6000 Max-Q · 96 Go** | GPU seul | Environ 80 jetons/s |

{{< figure src="chat-output.webp" alt="En mode mono-utilisateur, Qwen 27B atteint 12,9, 32,3 et environ 80 jetons par seconde sur trois GPU RTX PRO." caption="Une seule session de conversation en précision 4 bits. La carte de 16 Go a eu besoin du CPU." >}}

### Que gagne-t-on en passant de 32 à 48 Go ?

Dans le comparatif **llama.cpp**, les deux cartes pouvaient charger les mêmes six modèles sur les huit testés. La 5000 de 48 Go traitait l’invite et générait la réponse plus rapidement. Le modèle correspondant à chaque pourcentage n’est pas précisé. Le modèle suivant de la série de tests nécessitait environ 60 Go. Une charge de travail qui exigerait 40 Go donnerait un net avantage à la carte de 48 Go en matière de capacité mémoire. Pour en savoir plus sur la précision et le contexte, consultez [32 Go de VRAM pour Qwen 27B : guide du matériel IA local pour octobre 2026](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Phase d’inférence | Gain de débit de la 5000 par rapport à la 4500 |
|---|---:|
| **Traitement de l’invite** | Environ 30 % |
| **Génération de la réponse** | Environ 44 % |

{{< figure src="phase-speed.webp" alt="La PRO 5000 de 48 Go traite les invites environ 30 % plus vite et génère les réponses environ 44 % plus vite que la PRO 4500 de 32 Go." caption="Chaque pourcentage compare la même phase sur les deux cartes. Une hausse de 44 % du débit de génération ne réduit pas de 44 % la durée de la tâche." >}}

### Quelle carte génère les neuf clips vidéo jusqu’au bout ?

En génération vidéo, le critère de réussite est plus clair. Le test **LTX 2.5** dans ComfyUI combinait trois résolutions avec des durées de 5, 10 et 20 secondes. Un clip était comptabilisé uniquement si toute la tâche s’exécutait sur la carte. Au départ, la carte de 16 Go a produit un clip en 720p en transférant les données au fil du calcul depuis la RAM système. La désactivation de ce mécanisme de secours a mis en évidence la limite de la mémoire GPU. [Test de génération vidéo](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Clips générés entièrement sur le GPU | Résultat |
|---|---:|---|
| **2000 · 16 Go** | 0 sur 9 | Même la tâche la moins exigeante dépassait la capacité de la mémoire GPU. |
| **4000 · 24 Go** | 6 sur 9 | Trois tâches dépassaient encore la capacité de la carte. |
| **4500 · 32 Go** | 9 sur 9 | La génération d’un clip de 20 secondes en 1080p a pris près de neuf minutes. |

{{< figure src="gpu-only-clips.webp" alt="Sur neuf tâches vidéo, la PRO 2000 en a terminé zéro entièrement sur le GPU, la 4000 en a terminé six et la 4500 en a terminé neuf." caption="Trois résolutions et trois durées dans ComfyUI. Un clip était comptabilisé uniquement si toute la génération s’effectuait sur le GPU." >}}

Si vous produisez régulièrement des clips de 20 secondes, servez-vous de l’un d’eux pour tester la carte avant l’achat. Le temps de neuf minutes correspond à un seul clip. Le nombre de réussites indique quelles cartes ont terminé toute la série, sans renseigner sur les temps de génération des autres combinaisons de résolution et de durée.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Combien d’énergie faut-il pour mener une tâche à bien ?

Le **nombre de jetons par joule** mesure la quantité de texte qu’un GPU génère pour une quantité d’énergie donnée. En conversation mono-utilisateur avec un modèle 9B, les quatre cartes de plus faible capacité ont produit **76 à 79 jetons par joule**, contre **51** sur la 6000. À ces niveaux d’efficacité, la génération de 1 000 jetons demande environ **13 joules** sur les quatre cartes de plus faible capacité et **20 joules** sur la 6000. Ces chiffres correspondent à l’énergie consommée par la carte graphique, mesurée à l’aide de NVIDIA SMI. Une mesure à la prise inclurait aussi la consommation du CPU et des ventilateurs, ainsi que les pertes de l’alimentation. [Test de consommation énergétique](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Définitions NVIDIA des mesures de puissance de la carte](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Sous la charge de 64 utilisateurs, les quatre cartes de plus faible capacité ont produit environ 15 jetons par joule, contre environ 10 sur la 6000. Parmi les valeurs publiées, la 4500 affichait la consommation d’énergie GPU la plus faible par image ou clip terminé. La 2000 n’a terminé aucun clip entièrement sur le GPU. Une comparaison en joules entre les cinq cartes pour un même clip généré entièrement sur le GPU serait donc trompeuse.

| Efficacité énergétique de la carte graphique | RTX PRO 2000 à 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Conversation mono-utilisateur avec un modèle 9B** | 76–79 jetons/J | 51 jetons/J |
| **Inférence pour 64 utilisateurs** | Environ 15 jetons/J | Environ 10 jetons/J |

{{< figure src="energy-efficiency.webp" alt="Efficacité énergétique des GPU en conversation mono-utilisateur et en inférence pour 64 utilisateurs, mesurée en jetons générés par joule pour chaque groupe de cartes." caption="Plus la valeur est élevée, plus le GPU produit de texte par joule consommé. La plage de 76–79 couvre les quatre cartes de plus faible capacité." >}}

Pour un service partagé, mettez en balance l’énergie consommée par réponse et le délai acceptable pour vos utilisateurs. Un clip qui peut se terminer pendant la nuit et un assistant de programmation qui bloque un éditeur n’ont pas les mêmes contraintes de délai.

## Que peut-on encore déduire de ces mesures ?

**Deux cartes de 48 Go permettraient, selon l’estimation, de mener à terme 32 sessions d’agents. Une seule carte de 96 Go en a terminé 38.** Supposons que chaque 5000 exécute sa propre copie du modèle 9B et que les requêtes se répartissent à parts égales entre les cartes. En doublant les 16 sessions mesurées sur une carte, on estime que la paire terminerait 32 sessions. La 6000 en a terminé 38 à elle seule, soit six de plus, environ 19 % au-dessus de l’estimation. Seules les configurations à une carte ont rejoué la session enregistrée. Répartir un seul modèle sur deux cartes constitue une autre configuration.

| Configuration pour rejouer la session avec le modèle 9B | Sessions | Origine du chiffre |
|---|---:|---|
| **Une 5000 de 48 Go** | 16 | Mesuré |
| **Deux 5000 de 48 Go** | 32 | Estimé, 16 par copie indépendante du modèle |
| **Une 6000 Max-Q de 96 Go** | 38 | Mesuré |

{{< figure src="agent-deployment-options.webp" alt="Sur une carte de 48 Go, 16 agents ont terminé tous leurs tours. Sur une carte de 96 Go, 38 agents y sont parvenus. Avec deux cartes indépendantes de 48 Go, le total est estimé à 32." caption="La barre hachurée indique une estimation. Les temps d’attente en file, la puissance électrique et le débit par agent restent à mesurer sur la configuration à deux cartes." >}}

**Un débit de génération supérieur de 44 % vous fait gagner moins de 44 % de temps.** Supposons que, sur la 4500, une tâche prenne 50 secondes pour traiter l’invite et 50 secondes pour générer la réponse. Si les gains de débit mesurés de 30 % et de 44 % s’appliquent tous deux à votre modèle, la même tâche prend environ **73 secondes** sur la 5000 (50 ÷ 1,30 pour l’invite, plus 50 ÷ 1,44 pour la réponse). Le gain est d’environ 27 secondes, hors mise en file d’attente et chargement du modèle. Chronométrez les deux phases de votre propre tâche avant de chiffrer le changement de carte.

**Pour ces tâches de génération de texte, comptez environ moitié plus d’énergie GPU par jeton sur la 6000.** L’énergie par jeton est l’inverse du nombre de jetons par joule. À longueur de réponse identique avec le modèle 9B, en divisant les valeurs de la plage 76–79 par 51, on obtient **49–55 % d’énergie GPU en plus** sur la 6000. Les chiffres pour 64 utilisateurs donnent une estimation comparable, avec un rapport de 15 ÷ 10, soit environ **50 % de plus**. Un délai plus court avant le premier jeton reste un avantage pour une équipe très sollicitée. Ce calcul exclut le prix de l’électricité et les périodes d’inactivité.

## Quelle RTX PRO choisirais-je ?

Pour **une seule session de conversation avec un modèle 27B en précision 4 bits**, je choisirais la 4000 de 24 Go. Pour **la conversation en 8 bits et l’ensemble des tâches vidéo**, je choisirais la 4500 de 32 Go. La 5000 de 48 Go se justifie lorsqu’une charge de travail précise dépasse la limite de 32 Go ou lorsque dix à 16 agents doivent tous terminer en parallèle la session rejouée lors du test. Dans ce groupe, la 6000 de 96 Go se justifie pour la charge Gemma à 64 utilisateurs et pour les modèles trop volumineux pour tenir dans 48 Go.

Avant l’achat, relevez la longueur en jetons de votre invite la plus longue, le nombre maximal de sessions simultanées et le nombre de secondes que vos utilisateurs sont prêts à attendre avant de voir le premier texte. Reproduisez cette charge avec le modèle et la précision que vous comptez utiliser. Pour la vidéo, ajoutez votre clip le plus long et vérifiez si le moteur de rendu a utilisé la RAM système. Conservez le même fichier de modèle, la même version du moteur d’exécution et la même précision de cache d’un essai à l’autre. Ces détails et la variation entre les essais ne sont pas disponibles pour le comparatif des cinq cartes. Choisissez la carte de plus faible capacité qui respecte votre délai.

### Retrouvez les modèles de GPU testés sur Amazon

Vérifiez la quantité de VRAM et l’édition sur la fiche produit, en particulier pour la **5000 de 48 Go** et la **6000 Max-Q**. En tant que Partenaire Amazon, je perçois une commission sur les achats éligibles.

| RTX PRO Blackwell | Fiche produit sur Amazon États-Unis |
|---|---|
| **2000** | [RTX PRO 2000, 16 Go](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000, 24 Go](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500, 32 Go](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000, 48 Go](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition, 96 Go](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Références {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Publication le 28 novembre 2026. Configuration de la station de travail, charges de travail et mesures reprises dans les tableaux et les graphiques. PNY a fourni du matériel pour le comparatif.
- [Caractéristiques techniques des GPU NVIDIA RTX PRO pour ordinateurs de bureau](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Gamme de produits et capacités mémoire.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Organisation des clés et des valeurs en mémoire GPU par le moteur d’attention.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Définitions des mesures de puissance de la carte.
