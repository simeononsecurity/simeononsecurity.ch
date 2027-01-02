---
title: "Cours pratique de travail avec l’IA : code, tests et passation"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Utilisez ChatGPT et des agents de programmation pour délimiter une tâche, tester une modification en local et vérifier la passation à une nouvelle session à partir du code source et de la sortie."
educationallevel: "Débutant"
genre: ["Intelligence artificielle", "Ingénierie logicielle", "Productivité"]
tags: ["cours de workflow IA", "comment utiliser l'IA efficacement", "cours ChatGPT", "cours Claude", "Codex CLI", "Claude Code", "OpenCode", "serveur MCP", "agents IA", "gestion de la fenêtre de contexte"]
course_landing: true
course_keywords: ["workflow IA", "ChatGPT", "Claude Code", "serveur MCP", "gestion de la fenêtre de contexte"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Un parcours de cours pratique sur l'IA reliant un projet de chat, un dépôt de code, un outil, une revue et un résultat final"
coverCaption: ""
---

**Apprenez un workflow fiable pour le travail assisté par IA.** Commencez par une tâche de chat sans risque. Utilisez ensuite le même projet d'atelier fictif pour définir le contexte, modifier un petit programme, vérifier une information externe, déléguer une revue et valider un résultat terminé.

## À qui s'adresse ce cours

**Commencez ici si vous utilisez ChatGPT ou Claude et voulez travailler de façon plus fiable.** Les leçons 1 et 2 ne demandent ni code ni terminal. Un agent de codage est un assistant IA avec accès aux fichiers du projet et à des outils. La leçon 0 prépare le laboratoire local avant les leçons sur le dépôt. La [leçon d'installation](/articles/effective-ai-course-setup/) fournit les commandes et une procédure de remise à zéro.

**Prévoyez sept à dix heures** pour toutes les leçons et la pratique, plus 90 à 120 minutes pour le projet final. Utilisez des données synthétiques. Un compte de chat et un agent de codage disponible suffisent pour le parcours pratique. Vous n'avez pas besoin de comptes chez tous les produits cités dans le cours.

**Le parcours d'étude** utilise un compte de chat, Python et Git en local, des sources dans le navigateur et des chats séparés à la place des sous-agents natifs. Il signale comme non exécutées les étapes MCP et agents de codage lorsque l'accès manque. Ce parcours enseigne la méthode et les contrôles locaux sans revendiquer un usage réel des outils absent du dossier.

| Parcours | Point de départ | Preuve d'achèvement |
|---|---|---|
| **Introduction dans le navigateur** | Leçons 1 et 2 | Artefacts de chat uniquement, pas l'achèvement complet du cours |
| **Cours d'étude** | Leçon 0, puis leçons 1 à 10 et 12 | Contrôles manuels du laboratoire, source dans le navigateur, travailleur simulé, outils indisponibles marqués non exécutés |
| **Cours connecté** | Leçon 0, puis leçons 1 à 10 et 12 | Modification d'agent de codage observée, lecture MCP, session de travailleur et contrôles locaux |

**La leçon 11 est facultative sur les deux parcours complets.** Terminez la leçon 0 avant la leçon 3 même si vous avez commencé dans le navigateur. Un dossier d'étude et un dossier connecté décrivent des preuves différentes, pas des notes de réussite différentes.

## Ce que vous allez construire

**Le projet de pratique commun** est un atelier fictif. Un projet de chat contient son calendrier approuvé. Un laboratoire Python téléchargeable compte les tâches de l'atelier. La leçon 5 ajoute un filtre d'état. Le projet final part d'un laboratoire neuf et ajoute un rapport JSON qu'un autre programme peut lire. Python 3.10 ou une version ultérieure prend en charge la solution de référence de la leçon 5. L'[archive du laboratoire de départ](/downloads/effective-ai-course-lab.zip) contient les fichiers source, les tests, deux exigences distinctes et les instructions de remise à zéro.

| Étape | Artefact du lecteur |
|---|---|
| **Chat** | Calendrier synthétique, instructions du projet, rappel corrigé |
| **Dépôt** | `AGENTS.md` court, pointeur `CLAUDE.md` facultatif, paquet de tâche |
| **Outils** | Relevé de lecture MCP ou contrôle de source dans le navigateur étiqueté |
| **Agents** | Rapport court du travailleur et décision d'intégration |
| **Livraison** | Diff du rapport JSON, tests, relevé d'usage, passation en session neuve |

## Leçons du cours

| # | Leçon | Résultat à la fin |
|---|---|---|
| **0** | [Configurer le laboratoire du cours](/articles/effective-ai-course-setup/) | Dossier de pratique sûr et base de référence validée |
| **1** | [Utiliser l'IA avec un workflow fiable](/articles/effective-ai-workflow-foundations/) | Courriel corrigé et relevé de revue |
| **2** | [Projets ChatGPT et Claude : tester le contexte et le partage](/articles/effective-ai-chat-projects/) | Sources du projet, test dans une nouvelle conversation et vérification du partage |
| **3** | [Écrire le contexte du dépôt avec AGENTS.md](/articles/effective-ai-agents-md-context/) | Carte du projet et périmètre des sources |
| **4** | [Rédiger des paquets de tâche](/articles/effective-ai-task-packets/) | Demande de tâche de code délimitée |
| **5** | [Lancer votre première tâche d'agent de codage](/articles/effective-ai-coding-agent-first-task/) | Modification cadrée, diff et résultat de test |
| **6** | [Maîtriser les fenêtres de contexte](/articles/effective-ai-context-window-management/) | Passation compacte testée dans une nouvelle session |
| **7** | [Connecter et tester MCP](/articles/effective-ai-mcp-server-setup/) | Relevé de lecture d'outil et de retrait |
| **8** | [Vérifier la sortie de l'IA](/articles/effective-ai-output-verification/) | Relevé de source, diff, test, confidentialité et coût |
| **9** | [Déléguer à des agents](/articles/effective-ai-agent-delegation/) | Un rapport de travailleur indépendant et une note d'intégration |
| **10** | [Exécuter des boucles d'objectif bornées](/articles/effective-ai-bounded-agent-loops/) | Contrat de nouvelle tentative et passation en cas d'échec · [Vérifier quelle commande a réussi](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Évaluer les agents spécialisés](/articles/effective-ai-specialized-agent-evaluation/) | Fiche d'accès facultative et décision de pilote |
| **12** | [Réaliser le projet final](/articles/effective-ai-capstone/) | Rapport JSON vérifié et passation en session neuve · [Tester un statut absent des données initiales](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Vérifier le type des nombres dans le rapport JSON](/articles/effective-ai-capstone/#verify-json-count-types) |

**Suivez l'ordre pour votre premier passage.** La leçon facultative sur les agents spécialisés vous aide à évaluer des outils persistants comme OpenClaw et Hermes Agent. Elle n'est pas nécessaire pour réaliser le projet final.

## Outils couverts

**ChatGPT et Claude** apparaissent dans les leçons sur le projet et les sources. **Codex dans l'application de bureau ChatGPT, Codex CLI, Claude Code CLI et OpenCode** apparaissent dans la première tâche de code. Les leçons suivantes couvrent `AGENTS.md`, `CLAUDE.md`, les serveurs MCP, les agents travailleurs, les fenêtres de contexte, les boucles d'objectif et les plateformes d'agents spécialisés.

| Surface | Exécute la tâche de pratique | Meilleur usage dans ce cours |
|---|---|---|
| **Projet de chat ChatGPT ou Claude** | Chat avec sources de projet téléversées | Brouillon d'atelier et contrôles de sources |
| **Codex bureau ou CLI** | Tâche d'agent dans un espace de travail local ou hébergé choisi | Modification du dépôt, diff et tests |
| **Claude Code CLI** | Session d'agent ouverte depuis le dossier du laboratoire | Modification du dépôt et revue par un travailleur |
| **OpenCode TUI** | Session d'agent avec un fournisseur choisi et un projet local | Modification du dépôt avec choix du fournisseur |
| **OpenClaw ou Hermes Agent** | Runtime d'agent persistant séparé, selon son hôte configuré | Évaluation facultative du déclencheur, de la mémoire et des accès |

**Choisissez une seule surface de codage pour le laboratoire.** Vérifiez son espace de travail actif, son fournisseur, ses réglages de permission et son exécution locale ou distante avant de partager des fichiers. La [première tâche de code](/articles/effective-ai-coding-agent-first-task/) donne le chemin de lancement. La [leçon sur les agents spécialisés](/articles/effective-ai-specialized-agent-evaluation/) traite des runtimes persistants.

**Le choix détaillé des produits a déjà ses propres guides.** Utilisez la [comparaison des agents de codage CLI](/articles/cli-coding-agents-comparison/) et la [comparaison des agents de codage GUI](/articles/gui-coding-agents-comparison/) du site si vous avez besoin d'un choix de produit plus long. Ce cours garde le parcours principal centré sur un petit projet.

## Norme d'achèvement

**Terminez l'artefact de chaque leçon et vérifiez-le.** Le projet final demande sept points de contrôle : brief du projet, carte du dépôt, source externe, revue par un travailleur, modification cadrée, tests indépendants et passation en session neuve. Consignez les résultats observés séparément des exemples attendus. Marquez une étape comme non exécutée lorsque vous suivez un parcours de repli.

**Un résultat connecté complet** comprend un diff de code limité aux fichiers autorisés, des tests qui passent, un décompte par défaut de 4, un JSON valide avec deux tâches ouvertes et deux tâches terminées, une erreur pour un format invalide et une session neuve qui nomme la source et le résultat. Un outil configuré ou un message d'agent seul ne valide pas un point de contrôle.

Lors du passage de relais à une nouvelle session, demandez-lui de nommer le fichier du laboratoire et l’exigence avant d’ouvrir la modification. Comparez sa réponse à l’exigence consignée, puis confrontez les trois résultats du projet final aux sorties enregistrées des commandes. Si une fonction manquait, présentez les preuves de substitution et précisez quel point du parcours connecté reste à vérifier.

**Vérifiez de nouveau la passation après une modification.** La passation indique que la vérification JSON a réussi, mais le journal des commandes précède la dernière modification. Laissez ce point de contrôle ouvert. Relancez la même vérification sur la révision finale et consignez la commande et son code de sortie. Actualisez la passation pour que la session suivante sache quelle révision a réussi.

## Continuer après ce cours

**Ce cours enseigne l'usage débutant dans un petit dépôt.** Le [cours de mise en œuvre de la collaboration IA](/ai-collaboration-course-start/) couvre l'autorité d'équipe et la publication sur GitHub, Confluence et Jira. Son laboratoire de rétention, ses permissions et son travail de reprise commencent après la maîtrise du workflow présenté ici. Le [cadre de collaboration IA](/articles/one-source-many-tools-ai-collaboration-framework/) explique la propriété des sources au sens large.

**Commencez par la [configuration du cours](/articles/effective-ai-course-setup/)**. Revenez aux [cours et playbooks (en anglais)](https://simeononsecurity.com/courses-and-playbooks/) pour d'autres parcours d'étude.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Commencer la configuration du cours
{{< /centerbutton >}}
