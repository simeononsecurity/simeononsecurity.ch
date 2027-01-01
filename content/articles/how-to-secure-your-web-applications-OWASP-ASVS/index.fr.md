---
title: "Sécuriser vos applications Web avec OWASP ASVS"
date: 2023-04-03
lastmod: 2027-01-01
toc: true
draft: false
description: "Structurez les exigences de sécurité, les tests et les preuves de vérification de vos applications web avec OWASP ASVS."
tags: ["sécurité des applications web", "OWASP", "ASVS", "sécurité des applications", "normes de sécurité", "cybersécurité", "gestion des vulnérabilités", "codage sécurisé", "tests de pénétration", "modélisation des menaces", "contrôles de sécurité", "évaluation de la sécurité", "tests de sécurité automatisés", "tests de sécurité manuels", "cycle de développement sécurisé", "meilleures pratiques en matière de sécurité", "sécurité des données", "gestion des risques", "conformité", "sécurité de l'information"]
cover: "/img/cover/An_armored_shield_featuring_the_letters_ASVS_in_bold.webp"
coverAlt: "Un bouclier blindé avec les lettres ASVS en gras, le bouclier protégeant une application web à l'arrière"
coverCaption: ""
---

**Comment sécuriser vos applications web avec la norme OWASP Application Security Verification Standard (ASVS)**

______

## Introduction

La **norme OWASP Application Security Verification Standard (ASVS)** est un cadre complet pour sécuriser les applications web. Elle décrit les bonnes pratiques et fournit aux développeurs et aux professionnels de la sécurité une feuille de route claire pour créer et maintenir des applications web sécurisées. Cet article vous guidera dans le processus de mise en œuvre de l'ASVS afin de renforcer la sécurité de vos applications.

______

## Comprendre l'ASVS de l'OWASP

OWASP ASVS est un projet communautaire qui définit une norme de sécurité pour les applications web. La norme prévoit **trois niveaux de vérification**. Choisissez le niveau selon le risque de l’application et fixez la version utilisée pour l’évaluation. La [version 5.0.0 d’OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) est sortie le 30 mai 2025.

______

## Les trois niveaux de vérification {#les-quatre-niveaux-de-vérification}

### Niveau 1 : Opportuniste

Ce niveau fournit un socle de sécurité aux applications à faible risque. Utilisez des **tests de sécurité automatisés** pour repérer les vulnérabilités courantes et vérifiez les exigences applicables que l’analyseur ne sait pas évaluer.

### Niveau 2 : Standard

Le niveau 2 couvre un large socle d’exigences de sécurité applicative. Ajoutez des **tests de sécurité manuels** aux contrôles automatisés lorsqu’une exigence demande une revue du code, de la conception ou de la configuration.

### Niveau 3 : Avancé

Le niveau 3 ajoute des **exigences de haute assurance** pour les applications aux besoins de sécurité accrus. Choisissez des preuves adaptées à chaque exigence, par exemple une revue du code, un test d’intrusion autorisé ou une modélisation des menaces.

### Preuves pour les systèmes à haut risque {#niveau-4--maximum}

Si l’application traite des données très sensibles ou soutient une infrastructure critique, consignez la vérification des **exigences de niveau 3** applicables. Notez séparément les contrôles supplémentaires issus de l’évaluation des risques. Indiquez pour chaque résultat la version et l’identifiant de l’exigence, par exemple **`v5.0.0-1.2.5`**, pour orienter la revue vers la bonne édition.

______

## Implémentation de l'OWASP ASVS dans votre application Web

### Étape 1 : Déterminer le profil de risque de votre application

Identifiez les **menaces et les risques** associés à votre application afin de déterminer le niveau approprié de vérification ASVS. Prenez en compte des facteurs tels que le type de données traitées par votre application, l'impact potentiel d'une faille de sécurité et les exigences réglementaires.

### Étape 2 : Examiner les exigences ASVS

Familiarisez-vous avec les exigences ASVS pour le niveau de vérification choisi. Le [site d’ASVS sur GitHub](https://github.com/OWASP/ASVS) fournit des informations détaillées sur chaque exigence et les contrôles de sécurité associés.

### Étape 3 : Intégrer la sécurité dans votre processus de développement

Incorporez les meilleures pratiques de sécurité tout au long de votre cycle de développement, y compris la conception, le codage, les tests et le déploiement. Utilisez des outils tels que [OWASP ZAP](https://www.zaproxy.org/) pour automatiser les tests de sécurité et [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) pour détecter les vulnérabilités des bibliothèques tierces.

### Étape 4 : Effectuer des évaluations de sécurité

Effectuez des évaluations de sécurité manuelles, telles que des examens de code et des tests de pénétration, afin de valider les contrôles de sécurité de votre application. Collaborez avec des professionnels de la sécurité ou faites appel à une société de sécurité externe pour garantir une évaluation complète.

#### Étape 5 : Maintenir et améliorer la sécurité

Surveillez et mettez à jour en permanence la posture de sécurité de votre application. Examinez et mettez régulièrement à jour vos contrôles de sécurité pour faire face aux nouvelles menaces et vulnérabilités.

______

## Conclusion

L'ASVS de l'OWASP fournit un cadre solide pour sécuriser les applications web. En mettant en œuvre l'ASVS, vous pouvez identifier et traiter les vulnérabilités dès le début du cycle de développement et vous assurer que votre application est sécurisée tout au long de sa durée de vie. En suivant les étapes décrites dans cet article, vous pouvez renforcer la sécurité de vos applications web et protéger les données de vos utilisateurs.

### Références

- [OWASP ASVS sur GitHub](https://github.com/OWASP/ASVS)
- [OWASP ZAP](https://www.zaproxy.org/)
- [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/)
- [NIST Special Publication 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
