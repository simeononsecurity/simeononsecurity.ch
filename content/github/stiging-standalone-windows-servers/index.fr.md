---
title: "Automatiser la conformité STIG du serveur Windows avec les scripts STIG"
date: 2020-09-09
lastmod: 2026-12-23
description: "Automatisation STIG historique pour Windows Server 2012 R2, 2016 et 2019 et évaluation des référentiels actuels."
---

## Portée historique

Le [script STIG pour serveurs Windows autonomes](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) constitue une référence historique pour automatiser les paramètres de sécurité des anciens serveurs autonomes. Son README indique les référentiels suivants :

- Windows Server 2012 R2 : STIG V3R2
- Windows Server 2016 : STIG V2R2
- Windows Server 2019 : STIG V2R2

Il s'agit de révisions historiques, et non de référentiels actuels ou de preuves de compatibilité avec Windows Server 2022 ou 2025. N'utilisez pas l'automatisation distincte pour les clients Windows 10/11 sur un serveur.

## Évaluer les exigences actuelles

Les guides techniques de mise en œuvre de la sécurité (STIG) décrivent les exigences de configuration pour des produits et versions précis. L'automatisation réduit les tâches répétitives, mais l'exécution d'un script ne démontre pas la conformité. Examinez les paramètres applicables aux rôles du serveur, au matériel, aux applications installées et à la politique de sécurité.

- Consultez le [catalogue STIG du DoD](https://www.cyber.mil/stigs) pour les exigences et révisions en vigueur.
- Vérifiez l'édition du système et l'état des mises à jour de sécurité selon la [politique de cycle de vie de Microsoft](https://learn.microsoft.com/en-us/lifecycle/).
- Comparez les paramètres avec le [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Un référentiel Microsoft ne remplace pas le STIG applicable.

## Avant de modifier la configuration

1. Examinez le code source propre au serveur et chaque modification de stratégie. N'exécutez pas directement un script téléchargé.
2. Sauvegardez les stratégies et données existantes, puis établissez un plan de restauration.
3. Testez dans un environnement isolé correspondant au serveur cible avant tout déploiement en production.
4. Après le déploiement approuvé, vérifiez le fonctionnement des services et chaque contrôle STIG. Documentez séparément les exceptions et les vérifications manuelles.

Le script historique n'est pas un guide d'installation vérifié pour les versions modernes de Windows Server et ne garantit pas la conformité.
