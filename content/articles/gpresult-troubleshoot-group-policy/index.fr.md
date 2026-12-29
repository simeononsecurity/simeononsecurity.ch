---
title: "GPResult : diagnostiquer une stratégie de groupe Windows qui ne s’applique pas"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Repérez les GPO Windows absents ou refusés avec GPResult et identifiez celui qui définit le paramètre effectif."
genre: ["Administration Windows", "Active Directory"]
tags: ["GPResult", "Stratégie de groupe", "Dépannage"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Des engrenages reliés entre eux sur un fond sombre."
coverCaption: ""
---

Pourquoi un paramètre Windows ne s’applique-t-il pas à l’utilisateur ou à l’ordinateur prévu ? **GPResult** affiche le **jeu de stratégie résultant (RSoP)** pour un compte ou un appareil donné. Le rapport HTML permet de distinguer un objet de stratégie de groupe (GPO) absent ou refusé d’un GPO appliqué dont le paramètre vient d’un autre objet prioritaire.

- **Où lancer la commande.** Utilisez l’invite de commandes sur l’appareil Windows 11 ou Windows Server concerné, joint à un domaine Active Directory.
- **Ce dont vous avez besoin.** Identifiez le GPO et le paramètre attendus. Utilisez la session de l’utilisateur concerné pour les stratégies utilisateur et une invite avec élévation de privilèges pour les stratégies ordinateur.
- **Durée et difficulté.** Comptez environ 5–10 minutes pour recueillir et lire le premier rapport. La lecture du rapport ne nécessite aucune modification des stratégies du domaine.

## Générer le rapport sur l’ordinateur concerné

Pour les stratégies utilisateur, lancez la première commande dans la session de l’utilisateur concerné. Pour les stratégies ordinateur, lancez la deuxième depuis une invite de commandes avec élévation de privilèges sur le même appareil.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Ouvrez le fichier depuis le dossier temporaire du compte qui a lancé la commande. Si ce fichier existe déjà, choisissez un autre nom pour conserver le rapport précédent. Vérifiez le nom de l’utilisateur ou de l’ordinateur et l’heure du traitement avant de comparer les résultats. Pour un résumé texte, utilisez `gpresult /scope user /r` ou `gpresult /scope computer /r` selon la portée. La [référence de la commande GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) décrit les options de rapport et les particularités de chaque plateforme.

Sur Windows ARM64, remplacez `gpresult` par `"%SystemRoot%\SysWOW64\gpresult.exe"` en conservant les mêmes arguments. Si [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) refuse `/h`, utilisez le résumé `/r` et consultez le journal des événements comme indiqué plus bas.

## Lire le résultat et choisir la vérification suivante

| Ce qu’indique le rapport | Ce qu’il faut vérifier |
| --- | --- |
| Le GPO figure parmi les stratégies refusées ou filtrées | Lisez le motif. Vérifiez le filtre de sécurité, le filtre WMI ou si la section concernée du GPO est désactivée. |
| Le GPO ne figure dans aucune liste | Vérifiez l’OU du compte, les liaisons actives, l’héritage et les événements de traitement des stratégies de groupe. |
| Le GPO s’est appliqué, mais le paramètre diffère | Repérez le paramètre dans le rapport et vérifiez quel GPO l’a défini. Comparez les priorités dans la console de gestion des stratégies de groupe (GPMC). |

**Exemple.** Ana ouvre une session sur `PC-01` et s’attend à ce que `Pilot-User` retire la commande Exécuter du menu Démarrer. Son rapport utilisateur montre que le filtrage de sécurité a refusé `Pilot-User`. Vérifiez l’appartenance au groupe pilote ainsi que les autorisations **Lecture** et **Appliquer la stratégie de groupe** du GPO dans GPMC. Après une correction autorisée, fermez la session, reconnectez-vous et produisez un nouveau rapport. Vérifiez que le GPO s’est appliqué et a défini le paramètre attendu. Cet exemple illustre les constats attendus dans le rapport.

Pour une stratégie utilisateur, vérifiez aussi que le [compte de l’ordinateur concerné dispose de l’autorisation de lecture](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) pour récupérer le GPO.

## Si GPResult n’explique pas l’échec

Sur l’ordinateur concerné, ouvrez le journal **Opérationnel** des stratégies de groupe dans l’Observateur d’événements. Utilisez l’**ActivityID** pour relier les événements à la dernière instance de traitement en échec. Suivez le [guide Microsoft de dépannage des stratégies de groupe](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) pour suivre ces événements. Gardez les rapports au sein de votre organisation. Ils peuvent contenir des noms de comptes ou d’appareils et des paramètres de stratégie.

Si le rapport désigne une liaison ou un compte incorrect, relisez [comment les GPO Windows ciblent les utilisateurs et les ordinateurs](/articles/what-are-gpos-group-policy-objects/) avant de modifier la portée.
