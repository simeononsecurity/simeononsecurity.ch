---
title: "Stratégie de groupe non appliquée ? Diagnostiquez le problème avec GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "GPResult repère les liens GPO manquants, les refus de sécurité et les paramètres définis par une GPO prioritaire."
genre: ["Administration Windows", "Dépannage système"]
tags: ["Stratégie de groupe", "GPResult", "Active Directory", "Priorité des GPO"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Illustration d’une loupe au-dessus de rapports superposés à côté d’un poste de travail"
coverCaption: ""
---

Vous avez configuré une stratégie d’ordinateur dans Active Directory, mais le poste utilise toujours l’ancien paramètre. Pourquoi la stratégie de groupe ne s’applique-t-elle pas ? Exécutez GPResult sur l’ordinateur concerné et vérifiez trois points dans l’ordre. **La GPO est-elle dans l’étendue d’application ? L’ordinateur a-t-il satisfait au filtrage de sécurité ? Quelle GPO détermine le paramètre ?**

À la fin de cet exercice, vous disposerez de six rapports HTML et d’un dossier de diagnostic qui associe chaque modification à son résultat. Pour revoir les liens et l’héritage, consultez la [présentation des objets de stratégie de groupe](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Préparer une unité d’organisation de test et générer les rapports

Utilisez un domaine Active Directory hors production, une unité d’organisation (OU) nommée `GPResult-Lab` et un poste Windows 11 Pro ou Entreprise x64 nommé `LAB-PC01` et joint au domaine. Placez le **compte d’ordinateur** directement dans l’OU de test. Utilisez un compte autorisé à gérer les GPO de test et leurs liens, avec un accès administrateur local sur le client.

Dans la console de gestion des stratégies de groupe (GPMC), créez deux GPO sans lien, nommées `LAB-GP-Target` et `LAB-GP-Override`. Dans chacune, modifiez **Configuration ordinateur > Stratégies > Modèles d’administration > Système > Afficher des messages d’état très détaillés**. Définissez le paramètre sur **Activé** dans la GPO cible et sur **Désactivé** dans la seconde GPO. Laissez la configuration ordinateur activée dans les deux GPO, conservez le filtrage de sécurité par défaut et n’ajoutez aucun filtre WMI. Avant de commencer, vérifiez dans « Héritage de stratégie de groupe » sur l’OU de test si des GPO concurrentes existent. Microsoft documente le [paramètre des messages d’état détaillés](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Sur `LAB-PC01`, exécutez les commandes suivantes dans une **Invite de commandes** avec des droits élevés. Utilisez un nouveau dossier local à chaque exécution. Attendez la fin du traitement réussi de la stratégie d’ordinateur avant d’enregistrer un rapport. Exécutez les commandes une par une. Arrêtez-vous si la préparation du dossier ou l’actualisation de la stratégie échoue.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Ouvrez le fichier HTML et vérifiez le nom de l’ordinateur, l’heure du dernier traitement de stratégie et le contrôleur de domaine. Dans les résultats de l’ordinateur, cherchez le nom de la GPO, puis le paramètre et la **GPO gagnante** associée. GPResult lit le dernier jeu de stratégie résultant (RSoP) calculé. GPUpdate demande un nouveau cycle de traitement. Consultez les références Microsoft des commandes [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) et [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Comparer trois paires de rapports avant et après modification

Ces **exemples d’extraits de rapports** illustrent les résultats attendus. Générez vos propres fichiers HTML sous Windows et recopiez les messages exacts de vos rapports dans le dossier de diagnostic.

### 1. La GPO est hors de l’étendue d’application

Tant qu’aucune des deux GPO n’est liée, `LAB-GP-Target` ne devrait figurer ni dans la liste des GPO appliquées ni dans celle des GPO refusées de `01-scope-before.html`. Dans la GPMC, vérifiez l’absence de lien vers la GPO cible sur `GPResult-Lab`, sur tout conteneur parent pertinent et sur tout site applicable. Liez la GPO cible à l’OU de test. Laissez la seconde GPO sans lien.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Rapport | Extrait attendu |
|--------|------------------|
| **Avant** | `LAB-GP-Target` est absente |
| **Après** | `LAB-GP-Target` est appliquée. La GPO cible impose **Activé**. |

### 2. Le filtrage de sécurité bloque l’application de la GPO

Conservez le lien de la GPO cible. Dans ses autorisations, sous **Délégation > Avancé**, laissez **Lecture** autorisée pour les **Utilisateurs authentifiés** et décochez **Autoriser** pour **Appliquer la stratégie de groupe**. Laissez la case « Refuser » décochée et vérifiez que l’ordinateur de test ne reçoit aucune autre autorisation d’appliquer la stratégie. Actualisez la stratégie et enregistrez le premier rapport.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

Dans **Étendue > Filtrage de sécurité** de la GPO cible, ajoutez `LAB-PC01` en tant qu’objet ordinateur. Vérifiez que l’ordinateur dispose maintenant des autorisations **Lecture** et **Appliquer la stratégie de groupe**. Actualisez la stratégie et enregistrez le second rapport. Si l’ordinateur n’apparaît pas, sélectionnez **Types d’objets > Ordinateurs** dans le sélecteur.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Rapport | Extrait attendu |
|--------|------------------|
| **Avant** | `LAB-GP-Target` figure dans les GPO refusées en raison du filtrage de sécurité |
| **Après** | `LAB-GP-Target` est appliquée. La GPO cible impose **Activé**. |

### 3. Une autre GPO détermine le paramètre

Conservez les autorisations qui fonctionnent pour la GPO cible. Liez `LAB-GP-Override` à la même OU et attribuez-lui **l’ordre de liaison 1**. Dans une même OU, le lien dont le numéro d’ordre est le plus bas a normalement la priorité. Consultez les [règles de traitement des stratégies de groupe](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) de Microsoft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

Dans l’onglet **Objets de stratégie de groupe liés** de l’OU, placez `LAB-GP-Target` en première position dans l’ordre de liaison. Laissez les deux liens activés. Actualisez la stratégie et enregistrez le second rapport.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Rapport | Extrait attendu |
|--------|------------------|
| **Avant** | Les deux GPO sont appliquées. La seconde GPO impose **Désactivé**. |
| **Après** | Les deux GPO sont appliquées. La GPO cible impose **Activé**. |

## Enregistrer le dossier de diagnostic et rétablir l’environnement de test

Utilisez cet exemple rempli comme modèle. Joignez chaque paire de rapports à votre ticket ou déposez-la dans l’espace de stockage des éléments de preuve approuvé. Relevez **l’heure du traitement et le contrôleur de domaine dans chaque rapport**. Restreignez l’accès aux fichiers HTML, car ils identifient les ordinateurs, les comptes, les groupes et les paramètres de stratégie.

| Champ du dossier | Exemple de test |
|--------------|-------------|
| **Cible** | `LAB-PC01`, étendue ordinateur, OU `GPResult-Lab` |
| **Paramètre attendu** | Afficher des messages d’état très détaillés, **Activé** |
| **Étendue** | `01-scope-before.html` / `01-scope-after.html`. Ajout du lien sur l’OU. La GPO cible est devenue visible et s’est appliquée. |
| **Sécurité** | `02-security-before.html` / `02-security-after.html`. Attribution des autorisations de lecture et d’application de la stratégie à l’ordinateur de test. Le refus a disparu. |
| **Priorité** | `03-precedence-before.html` / `03-precedence-after.html`. Déplacement de la GPO cible en première position. La GPO cible détermine désormais le paramètre à la place de la seconde GPO. |

Copiez ces champs dans le ticket pour chaque fichier HTML.

```text
Fichier du rapport :
Heure de capture et fuseau horaire :
Heure du dernier traitement de la stratégie de l’ordinateur :
Contrôleur de domaine :
État du GPO ou motif du refus :
GPO prioritaire et valeur du paramètre :
```

Si le rapport reste obsolète ou si l’actualisation échoue, utilisez **Observateur d’événements > Journaux des applications et des services > Microsoft > Windows > GroupPolicy > Opérationnel**. Repérez le cycle en échec au moyen de son **ActivityID**, puis vérifiez l’erreur consignée et le contrôleur de domaine qui a traité la stratégie. Après une modification, vérifiez que la réplication du domaine a transmis au client le nouvel état de la GPO et du lien avant de modifier quoi que ce soit d’autre. Si le problème concerne une stratégie utilisateur, recueillez les résultats de l’utilisateur concerné avec `gpresult /scope user /h user.html` dans sa session. Le [guide de dépannage des stratégies de groupe](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) de Microsoft explique comment corréler les événements.

À la fin de l’exercice, supprimez uniquement les deux liens de test, actualisez la stratégie d’ordinateur et générez un rapport final. Vérifiez que les deux GPO de test sont absentes et comparez le paramètre à son état initial. Conservez les deux rapports pour chaque décision afin que la prochaine personne chargée de l’administration sache ce qui a changé et pourquoi.
