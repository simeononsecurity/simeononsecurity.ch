---
title: "Cours sur la collaboration avec l’IA : revue, publication et rétablissement"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Créez des processus de travail avec l’IA soumis à revue dans GitHub, Confluence et Jira. Testez les autorisations, vérifiez la publication et corrigez les livraisons partielles."
educationalLevel: "Débutant à avancé"
genre: ["Intelligence artificielle", "Collaboration d'équipe", "Ingénierie logicielle"]
tags: ["cours de collaboration IA", "GitHub", "Confluence Cloud", "Jira Cloud", "autorité des sources", "approbation humaine", "manifeste de contexte", "passation d'agent", "laboratoire synthétique", "RAG"]
course_landing: true
course_keywords: ["collaboration IA", "Confluence Cloud", "Jira Cloud", "autorité des sources", "approbation humaine", "passation d'agent", "laboratoire synthétique"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Illustration de professionnels qui examinent un travail de projet partagé dans un espace de travail de cybersécurité"
coverCaption: ""
---

**Construisez deux workflows complets de collaboration IA** pour les développeurs, les équipes d'exploitation et les contributeurs non codeurs. Menez une modification synthétique de rétention à travers un parcours GitHub d'abord et un parcours GitHub avec Confluence Cloud et Jira Cloud. Chaque piste produit des relevés de sources, des preuves de revue, un historique de publication, des relevés de reprise et une passation en session neuve.

## Ce que vous allez construire

**Le projet fictif est `export-service-lab`.** La rétention approuvée commence à sept jours. Votre proposition la porte à trente jours. Aucune donnée de production ni tâche de suppression n'entre en jeu. L'exercice teste l'autorité et la coordination, pas des exigences de conformité.

| Piste | Sources faisant autorité | Artefact final |
|---|---|---|
| **GitHub d'abord** | Politique du dépôt, exigences, mise en œuvre, runbook | PR revue, journal de cohérence, Issue, passation |
| **Environnement mixte** | Mise en œuvre GitHub, exigence et runbook Confluence, livraison Jira | Proposition corrigée et registre inter-systèmes |

**Ce cours met en œuvre le [cadre de collaboration IA](/articles/one-source-many-tools-ai-collaboration-framework/).** Le cadre explique la propriété. Ces leçons fournissent des procédures exactes, des politiques copiables, des exemples travaillés, la vérification, des tests négatifs, le dépannage, le retour arrière et des exercices. Les choix de politique du cours ne sont pas des valeurs par défaut de fournisseur.

## Avant de commencer

**Qui :** contributeur, responsable produit, responsable des opérations, mainteneur et éditeur. Attribuez les personnes en privé. Utilisez des personnes distinctes ou des identités de test approuvées par l'organisation pour les tests de refus. Ne créez pas de comptes supplémentaires trompeurs pour simuler une revue indépendante.

**Quoi et où :** un dépôt GitHub jetable, un outil de code ou de chat approuvé si vous le souhaitez, et des bacs à sable Confluence et Jira Cloud dédiés pour le parcours mixte. Python 3.10 ou une version ultérieure exécute le laboratoire local sans paquet. Les contributeurs qui travaillent uniquement dans le navigateur demandent au mainteneur d'exécuter les contrôles.

**Quand et pourquoi :** commencez avant de brancher des intégrations capables d'écrire. Prévoyez environ 10 à 14 heures, plus la revue, sur un pilote d'une semaine. Terminez le parcours GitHub d'abord avant de répéter la modification dans le parcours mixte. L'objectif est une livraison revue et reconstructible, pas un accord entre deux assistants.

**Limites du plan :** la protection GitHub dépend du plan et de la visibilité. Confluence Free n'a pas de restrictions de contenu. Jira Free n'a pas de schémas de permissions configurables. Les leçons d'installation expliquent les limites et fournissent des références officielles. Aucun connecteur de chat payant, agent de codage hébergé, fonction Rovo ou application de place de marché particulier n'est requis.

**Planifiez votre temps.** Les 10 à 14 h couvrent la semaine pilote. Les huit leçons demandent de 9 h 45 à 11 h 30. Le projet final sur la conservation ajoute 8 à 12 h. Comptez environ 17 h 45 à 23 h 30 pour étudier et pratiquer dans l’ordre, plus la révision. Au besoin, programmez le projet à part.

**Contrôle de préparation :** ouvrez un dépôt GitHub, identifiez sa branche par défaut, expliquez ce qu'une PR modifie et lisez un petit enregistrement JSON comme `{"retention_days": 7}`. Pour les contrôles locaux, vérifiez que Python et Git fonctionnent dans votre terminal. Pour le travail dans le navigateur uniquement, suivez les leçons de fondation, de dépôt et de navigateur avec un mainteneur. Vous n'avez pas besoin de suivre la leçon sur les agents et Actions pour soumettre une Issue.

**Passerelle pour une première installation :** créez un compte GitHub selon la politique de votre organisation et demandez à un mainteneur de créer un dépôt jetable. Installez Git depuis [Les installateurs de Git](https://git-scm.com/downloads) et Python 3.10 ou une version ultérieure depuis [Les installateurs de Python](https://www.python.org/downloads/). Ouvrez le Terminal sous macOS ou Linux, ou PowerShell sous Windows. Exécutez `git --version` et `python3 --version` sous macOS ou Linux, ou `git --version` et `py -3 --version` sous Windows. Chaque commande doit afficher une version. Si une commande manque, installez l'outil avant la piste locale. Le [guide d'authentification](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) de GitHub explique les méthodes de connexion prises en charge. Ne placez jamais de mots de passe ni de jetons dans un dépôt.

**Contrôle de l'environnement pour débutants :** utilisez un ordinateur personnel jetable ou une station de laboratoire fournie par le cours, pas un serveur de production. Enregistrez le ZIP dans un dossier qui vous appartient et extrayez-le dans un nouveau dossier vide avec le gestionnaire de fichiers. Ouvrez le dossier extrait et confirmez que `check.py`, `test_check.py` et `baseline/` apparaissent ensemble. Dans le Terminal macOS ou Linux, placez-vous dans ce dossier avec `cd` et vérifiez `pwd` et `python3 --version`. Dans PowerShell sous Windows, utilisez `Set-Location` pour entrer dans le dossier et vérifiez `Get-Location` et `py -3 --version`. Copiez le chemin du dossier depuis le gestionnaire de fichiers lorsque la saisie manuelle risque d'erreurs. Si Python manque, installez-le depuis le programme d'installation officiel lié et rouvrez le terminal. Si Git manque, installez-le depuis le téléchargement officiel lié et rouvrez le terminal. Si les fichiers extraits sont imbriqués un dossier plus profond que prévu, entrez dans le dossier qui contient `check.py` avant d'exécuter une commande de leçon. N'exécutez pas le laboratoire depuis l'aperçu du ZIP ni depuis un dossier système protégé. Un apprenant sans droit d'installation utilise la voie Issue dans le navigateur avec un mainteneur et consigne les contrôles locaux comme bloqués.

**Répétition Git sans risque :** créez un dossier jetable dans votre gestionnaire de fichiers et ouvrez un terminal à cet endroit. Exécutez `git init`. Enregistrez un fichier `practice.txt` d'une ligne avec un éditeur de texte. Exécutez `git add practice.txt`, puis `git commit -m "Practice commit"`. Si Git demande une identité d'auteur, exécutez `git config user.name "Your approved name"` et `git config user.email "your-approved-email@example.com"` dans ce dépôt de répétition. Remplacez les deux exemples par les détails de votre compte approuvé, puis relancez le commit. Ces commandes définissent l'identité pour ce dépôt uniquement. `git status` doit signaler une arborescence de travail propre. Cette répétition locale ne publie rien. La leçon sur le dépôt couvre la voie distante et sa vérification.

## Termes à connaître d'abord

| Terme | Sens dans ce cours |
|---|---|
| **Autorité** | L'enregistrement nommé dont le propriétaire décide d'un fait précis, comme la rétention approuvée |
| **Branche protégée** | Une branche GitHub dotée de règles sur les modifications directes et les fusions |
| **Pull request (PR)** | Une modification de branche proposée pour revue avant fusion |
| **Copie locale** | Les fichiers du dépôt sur votre ordinateur |
| **Dépôt distant** | L'emplacement hébergé du dépôt relié à une copie locale |
| **Branche** | Une ligne nommée de commits servant à isoler des modifications proposées |
| **Commit** | Un instantané enregistré des modifications choisies, avec un identifiant |
| **Manifeste** | Un fichier qui consigne les révisions et les empreintes de sources utilisées pour un contrôle |
| **Revue liée à une révision** | L'approbation d'une version précise d'une proposition et des versions de sources qui la sous-tendent |
| **Relecture de contrôle** | L'ouverture à nouveau des enregistrements publiés pour confirmer leurs valeurs finales |
| **Génération augmentée par récupération (RAG)** | Fournir un texte source choisi à une réponse IA au moment de la demande |
| **Plongement et base vectorielle** | Une représentation numérique du texte et un stockage servant à trouver un texte similaire. Les deux sont facultatifs ici |

**Utilisez la piste GitHub d'abord lorsque l'accès en entreprise manque.** Terminer les modules 1 à 4 et le projet final GitHub d'abord produit un résultat partiel. La norme d'achèvement complète à deux pistes exige les exercices en environnement mixte.

| Piste | Accès à préparer avant de commencer |
|---|---|
| **GitHub d'abord** | Un dépôt jetable, un mainteneur, des comptes contributeur et relecteur distincts, et une protection de branche disponible selon le plan et la visibilité |
| **Environnement mixte** | L'accès GitHub d'abord, plus des bacs à sable Confluence et Jira Cloud gérés par l'entreprise, des droits d'administrateur d'installation, des comptes contributeur et propriétaire distincts, et des plans qui prennent en charge les contrôles de permission des modules 5 et 6 |

**Vérifiez les contrôles du plan dans les leçons d'installation avant d'inviter des apprenants.** Si un contrôle manque, étiquetez son test réel comme bloqué et terminez la piste GitHub d'abord. Un refus simulé ne remplace pas un refus de plateforme.

## Modules du cours

| # | Leçon | Artefact du lecteur |
|---|---|---|
| **1** | [Fondation du pilote](/articles/ai-collaboration-pilot-foundation/) | Charte, registre d'autorité, politique, matrice de tests |
| **2** | [Configuration du dépôt GitHub](/articles/ai-collaboration-github-repository/) | Carte des sources, propriétaires, périmètre protégé · [Identifier le propriétaire depuis la branche de base](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Adaptateurs d'agent et Actions](/articles/ai-collaboration-github-agents-actions/) | Adaptateurs, manifeste, contrôle de base de confiance · [Identifier la révision contrôlée par la CI](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Contributions dans le navigateur](/articles/ai-collaboration-github-browser-workflow/) | Issue, PR revue, passation pour non-codeur |
| **5** | [Installation de Confluence et Jira](/articles/ai-collaboration-confluence-jira-setup/) | Pages d'autorité et preuves de permissions · [Repérer une restriction sur la page parente](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Vérifier le chevauchement des droits Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Publication inter-systèmes](/articles/ai-collaboration-confluence-jira-publication/) | Proposition corrigée et registre de publication · [Évaluer un dépassement de délai avec une page inchangée](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Récupération par la carte d'abord](/articles/ai-collaboration-map-first-retrieval/) | Procédure de recherche et évaluation RAG facultative · [Évaluer un refus avec des preuves manquantes](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Dérive, reprise et passations](/articles/ai-collaboration-drift-recovery-handoffs/) | Décision de reprise et vérification en session neuve · [Évaluer une passation pendant une reprise suspendue](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Projet final sur la rétention](/articles/ai-collaboration-retention-capstone/) | Deux exécutions et acceptation indépendante · [Évaluer un refus quand les preuves manquent](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Vérifier la révision approuvée par les responsables](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Vérifier que les réviseurs sont distincts](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Comment l'utiliser

1. **Approuvez la fondation** avant de connecter des outils.
2. **Terminez les modules 2 à 4** pour la contribution GitHub par agent de codage et par navigateur ou chat.
3. **Terminez les modules 5 et 6** pour préserver l'autorité en entreprise d'un système à l'autre.
4. **Suivez les modules 7 et 8** pour la découverte, la dérive, le refus, la reprise et la passation.
5. **Livrez le projet final** sur les deux pistes et obtenez une revue indépendante.

**Conservez chaque artefact pour le module suivant.** Les leçons expliquent qui agit, ce qui change, quand continuer, où vivent les preuves, pourquoi le contrôle compte et comment le vérifier. Les exemples travaillés sont illustratifs. Les résultats attendus ne deviennent des observations qu'une fois que votre bac à sable produit des preuves.

## Télécharger le laboratoire

**L'[archive du laboratoire synthétique](/downloads/ai-collaboration-lab.zip)** contient des enregistrements de référence, un validateur Python, un runbook et dix tests unitaires. Extrayez-la dans un dossier vide et suivez le module 1. Elle n'effectue aucun appel réseau et ne demande aucun identifiant.

**Le validateur n'est pas un service d'approbation.** Il détecte la dérive des octets des sources et les incohérences entre les enregistrements d'exigence, de configuration, de proposition et de runbook. Les permissions réelles, l'identité, l'approbation du propriétaire et la publication externe exigent des tests de cours distincts.

## Norme d'achèvement

| Cas | Démonstration requise |
|---|---|
| **Modification approuvée** | Revue et relecture de contrôle d'une publication cohérente |
| **Contexte périmé** | Base modifiée rejetée |
| **Écriture non autorisée** | Contributeur refusé par les contrôles de la plateforme |
| **Conflit** | Le propriétaire de l'autorité réconcilie les sources |
| **Publication partielle** | Livraison incomplète toujours visible |
| **Refus d'accès** | Texte protégé absent d'une tâche non autorisée |
| **Reprise** | Achèvement ou compensation revus |
| **Passation** | Une session neuve lit les sources de façon indépendante |

**L'achèvement exige des preuves observées.** Marquez les contrôles manquants comme bloqués. Un succès synthétique appuie un autre pilote borné, pas une autorisation de production automatique.

**Exemple de ligne de preuve, illustratif seulement :** test d'écriture non autorisée sur la piste GitHub d'abord. Rôle de l'acteur : contributeur. Révision initiale de `main` : consignez le commit du bac à sable. Tentative : envoi direct avec une modification synthétique sans risque. Attendu : rejet par le serveur. Observé : saisissez la réponse réelle du terminal ou marquez non exécuté. Révision finale : relisez `main` et consignez son commit. Preuve : `github-first/03-unauthorized-write.md`. Relecteur : mainteneur indépendant. Ne marquez pas cette ligne comme réussie avant que le bac à sable fournisse la réponse et la révision inchangée.

**Rapprochez les vérifications après publication.** Dans le parcours combiné, supposez que la source GitHub et la page Confluence présentent la modification approuvée de la durée de conservation, tandis que Jira pointe encore vers la révision précédente. Indiquez que la publication est partielle et consignez la révision observée à chaque destination. Demandez à la personne responsable d’approuver la finalisation ou une mesure compensatoire. Consultez les trois destinations avant de modifier le statut.

## Étapes suivantes

**Commencez par la [fondation du pilote](/articles/ai-collaboration-pilot-foundation/)**. Après le projet final, examinez le traitement par le fournisseur, les tests d'exécution, les secrets, le déploiement et l'accès en production avant de choisir un autre pilote. Revenez aux [cours et playbooks (en anglais)](https://simeononsecurity.com/courses-and-playbooks/) pour des études connexes.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Commencer la fondation du pilote
{{< /centerbutton >}}
