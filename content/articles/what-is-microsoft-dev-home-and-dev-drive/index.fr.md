---
title: "Fin du support de Dev Home et configuration de Dev Drive sous Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft a arrêté le support de Dev Home en mai 2025. Configurez Dev Drive dans les paramètres de Windows 11."
tags: ["Accueil Dev", "Entraînement Dev", "Développement Windows", "flux de développement", "widgets personnalisables", "configuration de la machine", "Intégration de GitHub", "stockage optimisé", "Développeurs Windows", "flux de travail rationalisé", "code management", "suivi du projet", "optimisation du stockage", "outils de développement", "productivité des développeurs", "Windows environment", "ReFS volume format", "l'optimisation des performances", "performance du système de fichiers", "Dépôts GitHub", "solution de stockage", "Windows 11", "gestion du stockage", "efficient collaboration", "actifs de développement", "outils de productivité", "Windows Dev Docs", "efficacité du développement", "optimisation du flux de travail", "Environnement de développement Windows"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Un dessin représente un développeur qui travaille sur un ordinateur."
coverCaption: ""
---

Microsoft a arrêté le support de Dev Home en mai 2025. Dev Drive reste disponible sous Windows 11. Vous pouvez créer un lecteur de développement dans les **Paramètres de Windows** sans installer Dev Home.

{{< section-alias "dev-drive--stockage-amélioré-pour-les-développeurs-windows" "principales-caractéristiques-de-dev-drive" >}}

## Configurer Dev Drive dans les paramètres de Windows 11

Dev Drive est un volume de stockage basé sur le système de fichiers ReFS (Resilient File System), optimisé pour les tâches de développement. Vous avez besoin de Windows 11 à partir de la build 22621.2338, de droits d’administration locale et d’au moins 50 Go d’espace libre sur le disque. Microsoft indique un minimum de 8 Go de mémoire et recommande 16 Go.

1. Ouvrez **Paramètres** > **Système** > **Stockage** > **Paramètres de stockage avancés** > **Disques & volumes**. Sélectionnez **Créer un lecteur de développement**.
2. Sélectionnez **Créer un nouveau VHD** pour configurer un disque dur virtuel sans redimensionner de partition. Saisissez un nom, choisissez un dossier dans votre profil utilisateur et définissez une capacité d’au moins 50 Go. Microsoft recommande le format **VHDX** et le type **Taille dynamique**. Suivez les instructions à l’écran pour créer le volume.
3. Ouvrez **Ce PC** dans l’Explorateur de fichiers et vérifiez que le nouveau lecteur apparaît. Utilisez-le pour les dépôts de code source, les caches de paquets et les fichiers générés par la compilation. Laissez vos applications, comme votre éditeur, sur leur lecteur habituel.

Pour utiliser une partition physique, choisissez **Redimensionner un volume existant** afin de libérer de l’espace ou sélectionnez l’option d’espace disque non alloué si elle apparaît. Il vous faut au moins 50 Go d’espace non alloué. Sauvegardez vos fichiers avant de redimensionner le volume. Définissez l’étiquette, la lettre de lecteur et la taille du nouveau volume. Windows désigne le nouveau volume comme lecteur de développement lors du formatage. Windows ne prend pas en charge la conversion sur place d’un volume existant. Reformater un volume en efface le contenu.

Si l’option **Créer un lecteur de développement** manque, recherchez les mises à jour de Windows et redémarrez votre PC. Sur un PC géré par votre employeur, demandez à votre administrateur si la stratégie autorise Dev Drive.

{{< section-alias "dev-home--le-centre-de-contrôle-pour-les-développeurs-windows" "caractéristiques-principales-de-dev-home" >}}

## À quoi servait Dev Home

Dev Home était un tableau de bord destiné aux développeurs sous Windows. Ses widgets affichaient l’activité du processeur, du processeur graphique, de la mémoire, du réseau et de GitHub. Ses outils de configuration facilitaient l’installation d’applications, le clonage de dépôts, l’application d’une configuration WinGet et la création d’un lecteur de développement. La [vidéo de lancement de 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) présente l’ancienne application Dev Home.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "conclusion" >}}

## Références

- [Microsoft Learn : documentation archivée de Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn : configurer Dev Drive sous Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
