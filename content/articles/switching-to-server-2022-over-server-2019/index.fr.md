---
title: "Windows Server 2019 ou 2022 et quand évaluer 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Comparez Windows Server 2019 et 2022, vérifiez les dates de support et choisissez une méthode de mise à niveau ou de migration prise en charge."
tags: ["Windows Server 2022", "Mise à niveau", "Entreprises", "Sécurité", "Gestion", "Automatisation", "Performances", "Évolutivité", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Image d'une salle de serveurs avec des rangées de serveurs fonctionnant sous Windows Server 2022. Les serveurs doivent être bien rangés et bien éclairés, ce qui laisse supposer une infrastructure informatique bien entretenue et efficace."
coverCaption: ""
---

## Introduction

Choisissez une version cible par charge de travail. Conservez Windows Server 2019 temporairement si une dépendance documentée bloque la mise à niveau. Passez à 2022 si votre fournisseur le prend en charge et n’a pas encore certifié 2025. Évaluez d’abord 2025 pour les nouveaux déploiements ou les charges de travail dont la compatibilité est confirmée.

## Choisir entre 2019, 2022 et 2025

| Décision | Quand la choisir | Fin du support étendu Microsoft |
| --- | --- | --- |
| Conserver [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Une application ou un pilote indispensable bloque la migration. Continuez les mises à jour et fixez une date de migration. | 9 janvier 2029 |
| Passer à [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | Le fournisseur prend en charge 2022 et n’a pas encore certifié 2025. | 14 octobre 2031 |
| Évaluer [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | La charge, le matériel et le fournisseur sont compatibles ou vous préparez un nouveau déploiement. | 14 novembre 2034 |

[Dates de maintenance de Windows Server publiées par Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## Fonctionnalités de sécurité améliorées

Windows Server 2022 active TLS 1.3 par défaut au niveau du protocole. Les applications doivent aussi le prendre en charge. La protection de serveur à noyau sécurisé dépend du matériel, du microprogramme, des pilotes et de la configuration. Consultez les [nouveautés de Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

## Amélioration de la gestion et de l'automatisation

Windows Admin Center gère aussi Server 2019. Microsoft a ajouté des commandes pour inspecter et activer les fonctions de noyau sécurisé disponibles sur Server 2022. Testez vos automatismes de mise à jour, de sauvegarde et de restauration sur la version cible.

## Amélioration des performances et de l'évolutivité

Microsoft indique jusqu’à 48 To de mémoire et 2 048 cœurs logiques pour Server 2022 sur matériel compatible. Ces limites s’appliquent à l’hôte. Mesurez le débit et la latence de vos charges avant de prévoir un gain de performances.

## Vérifier la méthode selon le rôle et le déploiement

Pour un serveur hors cluster, Microsoft indique des mises à niveau sur place de 2019 à 2022 ou directement à 2025 via un support d’installation. Vérifiez le rôle, l’édition, le type d’installation et la langue dans la [matrice de mise à niveau](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Pour un cluster de basculement, la mise à niveau propagée du système avance d’une seule version à la fois, de 2019 à 2022 puis à 2025. Consultez la [matrice des rôles et fonctionnalités](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features) pour le processus applicable. Limitez la mise à niveau propagée aux charges éligibles, comme Hyper-V en cluster ou le serveur de fichiers avec montée en puissance parallèle. Pour les clusters de basculement sur Azure Local, utilisez Lifecycle Manager.

La matrice des rôles prévoit la mise à niveau sur place et la migration pour les serveurs DNS, DHCP et Web (IIS). Choisissez la migration pour déplacer le rôle vers un autre hôte.

Pour Active Directory Domain Services, Microsoft privilégie [l’ajout d’un nouveau contrôleur de domaine suivi de la rétrogradation de l’ancien](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). Pour une machine virtuelle Azure, appliquez la [procédure de mise à niveau Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) et vérifiez l’exigence de disques managés.

## Conclusion

Évaluez d’abord 2025 pour les charges compatibles. Choisissez 2022 si la compatibilité l’impose et donnez une date de fin à toute exception pour 2019. Avant de planifier le changement, vérifiez le parcours, testez une restauration et consignez les critères de retour arrière.
