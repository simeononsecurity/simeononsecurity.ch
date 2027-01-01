---
title: "Installer les mises à jour cumulatives de sécurité dans Windows"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Apprenez à installer les mises à jour cumulatives de sécurité dans Windows et appliquez les bonnes pratiques pour protéger votre système contre les cyberattaques."
tags: ["Windows", "correctifs de sécurité", "cybersécurité", "sécurité du système", "Microsoft", "mises à jour cumulatives", "gestion des correctifs", "sauvegarde des données", "Spectre Meltdown", "chiffrement", "vulnérabilités du système", "mises à jour système", "déploiement de correctifs", "environnements hors production", "configuration du système", "sécurité informatique", "système de gestion des correctifs", "analyse des vulnérabilités", "notes de version", "maintenance du système"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Un technicien d'origines diverses est assis à un bureau devant un écran affichant une mise à jour Windows. Des appareils technologiques l'entourent, dans un décor sombre aux accents bleus et verts."
coverCaption: ""
---

**Installer les mises à jour cumulatives de sécurité dans Windows**

Microsoft publie des **mises à jour de sécurité cumulatives** pour corriger les vulnérabilités de Windows. Choisissez le paquet correspondant à votre version et à votre architecture. Il contient les correctifs antérieurs de la base de maintenance et les nouveaux.

## Pourquoi installer les mises à jour cumulatives de sécurité

Les **mises à jour cumulatives de sécurité** sont essentielles pour protéger Windows. Elles corrigent les vulnérabilités et les failles que des cybercriminels pourraient exploiter. Leur absence peut entraîner de graves problèmes de sécurité et des violations de données.

## Comprendre les mises à jour cumulatives de sécurité

Une **mise à jour cumulative** évite d’installer séparément chaque correctif mensuel précédent. Depuis Windows 11 24H2, une installation depuis le Microsoft Update Catalog exige encore les points de contrôle précédents indiqués pour le paquet cible. Consultez le [guide Microsoft des mises à jour de point de contrôle](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates).

______

## Étapes d'installation des mises à jour cumulatives

L'installation d'une **mise à jour cumulative de sécurité** dans Windows se déroule en quelques étapes simples :

1. **Recherchez les mises à jour :** sous Windows 11, ouvrez **Paramètres > Windows Update** ou recherchez Windows Update depuis le menu Démarrer. Sélectionnez **Rechercher des mises à jour**. Sur un poste géré, suivez le calendrier fixé par votre organisation.

2. **Téléchargez et installez :** utilisez Windows Update si disponible. Il gère automatiquement les prérequis liés aux points de contrôle. Pour une installation manuelle depuis le catalogue, choisissez la bonne architecture et appliquez les points de contrôle requis dans l’ordre avant le paquet cible.

3. **Redémarrer :** Une fois l'installation terminée, redémarrez l'ordinateur pour appliquer les mises à jour. Faites-le même si Windows ne vous le demande pas, car certaines mises à jour ne prennent effet qu'après le redémarrage.

4. **Vérifiez la mise à jour installée :** sous Windows 11, ouvrez **Paramètres > Windows Update > Historique des mises à jour** et recherchez le numéro de KB. Recherchez **`winver`** depuis Démarrer, puis comparez le numéro de build du système en cours d’exécution avec celui de votre version dans l’[historique des versions de Windows 11 de Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). La [FAQ de Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq) indique le chemin du menu.

**Exemple pratique.** [KB5066835](https://support.microsoft.com/help/5066835) correspond au build **26100.6899** sous Windows 11 24H2 et au build **26200.6899** sous 25H2. Si une mise à jour cumulative plus récente est installée, vérifiez son KB et son build dans le même tableau. Si le poste reste en dessous du build prévu pour sa version, relevez le build installé, le KB cible et les éventuelles erreurs de l’historique avant de réessayer.

**Lisez les notes de version** pour repérer les fonctionnalités ou paramètres exigeant une étape distincte. Le [guide Microsoft pour les clients Windows](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) indique les réglages de registre applicables à Spectre et Meltdown et leurs effets sur les performances.

Ces étapes contribuent à maintenir Windows à jour et à protéger le système contre les cybermenaces.

______

## Bonnes pratiques pour installer les mises à jour cumulatives de sécurité

Suivez ces bonnes pratiques afin d'installer correctement les **mises à jour cumulatives de sécurité**.

### Lire les informations sur les correctifs

Avant d'installer une **mise à jour cumulative de sécurité**, lisez attentivement les **notes de version**. Elles contiennent des renseignements importants sur le correctif, notamment les problèmes connus, les exigences système et les prérequis. Vous pourrez ainsi vérifier sa compatibilité et éviter les problèmes liés à l'installation.

Par exemple, la **mise à jour Windows 10 de mars 2021** [KB5000802](https://support.microsoft.com/help/5000802) provoquait des plantages avec certaines imprimantes et applications sur les versions 2004 et 20H2. La liste des problèmes connus décrit le défaut et la mise à jour corrective publiée par Microsoft.

**Certains correctifs peuvent nécessiter une configuration supplémentaire ou des changements de paramètres après l'installation.** Les notes de version de chaque mise à jour précisent ces éléments. Suivez soigneusement les consignes pour installer et configurer correctement le correctif.

En bref, lire les notes de version avant d'installer une mise à jour cumulative de sécurité aide à éviter les problèmes et à installer la mise à jour correctement.```

### Correctifs cumulatifs

Vérifiez le **canal de mise à jour** avant de planifier une installation manuelle. Windows Update ou WSUS gère les points de contrôle. Dans le Microsoft Update Catalog, ouvrez la fenêtre de téléchargement du paquet cible et relevez les points précédents avant de préparer l’installation hors ligne.

**Consultez tout de même les notes de version de chaque correctif pour vérifier que les versions antérieures sont bien incluses.** C'est généralement le cas, mais il existe des exceptions. Un correctif publié après la dernière mise à jour cumulative peut ne pas figurer dans la plus récente et devra alors être installé séparément.

**Examinez séparément les changements de configuration.** Les notes récentes peuvent omettre des réglages anciens encore nécessaires, comme certains paramètres de registre liés à Spectre et Meltdown. Consultez le guide initial des fonctionnalités que vous utilisez.

Les correctifs cumulatifs comprennent généralement toutes les mises à jour de sécurité et tous les correctifs antérieurs. Vérifiez tout de même les notes de version pour confirmer que votre système est protégé.

### Exigences supplémentaires

Vérifiez les **prérequis supplémentaires** avant le déploiement. Les réglages de protection contre Spectre et Meltdown dépendent de la vulnérabilité et de la configuration du système. Testez les effets sur les performances sur un appareil représentatif.

**Pour éviter les problèmes, consultez les notes de version et respectez les exigences supplémentaires.** Il peut s'agir de définir de nouveaux paramètres ou de modifier la configuration existante. Assurez-vous de bien comprendre votre système avant de le modifier.

Connaître les exigences supplémentaires d'une **mise à jour cumulative de sécurité** contribue à maintenir votre système protégé. Prenez le temps d'examiner les notes de version et les exigences.

### Sauvegarder vos données

Il est recommandé de sauvegarder vos données avant d'installer une mise à jour ou un correctif, en particulier une **mise à jour cumulative de sécurité**. Celle-ci peut avoir un impact important sur votre système. En cas de problème pendant l'installation, vous pourrez restaurer vos données depuis une sauvegarde.

Vous pouvez utiliser un disque dur externe, un service cloud comme Dropbox ou Google Drive, ou un logiciel de sauvegarde comme Acronis ou EaseUS. Quelle que soit la méthode retenue, créez une sauvegarde complète du système et des données, puis conservez-la dans un endroit sûr.

Il est également conseillé de créer un point de restauration avant d'installer le correctif. Ce point est un instantané de la configuration et des paramètres du système. Il vous permettra de revenir à un état antérieur en cas de problème.

La sauvegarde des données et la création d'un point de restauration avant l'installation d'une **mise à jour cumulative de sécurité** protègent votre système et vos données si l'installation rencontre un problème.

### Installer régulièrement les correctifs

Installez régulièrement les **mises à jour cumulatives de sécurité** pour protéger votre système. Elles corrigent les nouvelles vulnérabilités et les problèmes de sécurité.

En 2021, Microsoft a publié plusieurs correctifs pour la vulnérabilité PrintNightmare. Celle-ci permettait à des attaquants de prendre le contrôle à distance du système d'une victime. L'installation du correctif de Microsoft protégeait contre ce type d'attaque.

L'installation rapide des correctifs maintient votre système à jour avec les dernières mesures de sécurité. Elle contribue à prévenir les attaques et à assurer le bon fonctionnement du système.

### Tester dans un environnement hors production

Testez les **mises à jour cumulatives de sécurité** dans un environnement hors production avant de les installer en production. Cela permet de repérer les problèmes potentiels liés au correctif.

Supposons qu'une application web fonctionne dans un environnement de production. Avant d'installer un nouveau correctif de sécurité, testez-le dans un environnement hors production afin de détecter d'éventuels problèmes de compatibilité ou de performances.

Un test dans un environnement hors production permet de détecter et de corriger les problèmes avant qu'ils affectent l'application en service. Vous réduisez ainsi le risque d'interruption ou de perte de données causée par un correctif non testé.

Les tests hors production permettent de vérifier qu'un correctif n'aura pas d'effet négatif sur l'environnement de production.

### Utiliser un système de gestion des correctifs

Un **système de gestion des correctifs** est un outil automatisé qui aide à gérer et à déployer les **mises à jour cumulatives de sécurité** sur plusieurs systèmes. Il automatise le déploiement et réduit le temps et les efforts nécessaires pour maintenir les systèmes à jour.

Utilisez **Microsoft Configuration Manager** (anciennement SCCM) pour déployer les mises à jour depuis une console centrale. Après avoir configuré et synchronisé un point de mise à jour logicielle, laissez les clients lancer leur analyse et transmettre leur état. Vérifiez les mises à jour installées et les erreurs d’analyse dans le regroupement pilote avant d’étendre le déploiement.

Un système de gestion des correctifs présente plusieurs avantages :

- **Déploiement automatisé des correctifs :** automatise le déploiement et réduit le temps et les efforts requis pour maintenir les systèmes à jour.
- **Gestion centralisée :** fournit une console unique pour suivre les correctifs et les déployer sur plusieurs systèmes.
- **Rapports et conformité :** aide à vérifier que les systèmes sont à jour et respectent les politiques de sécurité.

Un système de gestion des correctifs simplifie leur déploiement et contribue à maintenir tous les systèmes à jour, ce qui réduit les risques d'incident de sécurité et d'interruption.```

______

## Conclusion

L'installation de **mises à jour cumulatives de sécurité** dans Windows est essentielle pour protéger votre système. Suivez les étapes et les bonnes pratiques de cet article pour installer correctement les mises à jour et maintenir le système à jour. Sauvegardez toujours vos données avant une mise à jour et testez régulièrement les correctifs dans un environnement hors production avant leur déploiement en production. Ces bonnes pratiques réduisent le risque de cyberattaque et contribuent à protéger votre système.

## Références :

[1] Microsoft. (2021, 12 janvier). Security Update Guide. Consulté le 22 mars 2023 sur https://msrc.microsoft.com/update-guide/

[2] Microsoft. Présentation des mises à jour logicielles dans Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Consulté le 22 mars 2023 sur https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Consulté le 22 mars 2023 sur https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10 février). Guide to Enterprise Patch Management Technologies. Consulté le 22 mars 2023 sur https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Consulté le 22 mars 2023 sur https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
