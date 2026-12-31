---
title: "PowerShell DSC : Guide de démarrage"
date: 2023-04-02
lastmod: 2026-12-31
toc: true
draft: false
description: "Découvrez la puissance de PowerShell Desired State Configuration (DSC) pour automatiser et gérer les configurations du système pour un environnement sécurisé et conforme."
tags: ["PowerShell", "DSC", "Gestion de la configuration", "Automatisation", "Windows", "Administration des systèmes", "Meilleures pratiques", "Conformité", "Sécurité", "Infrastructure", "DevOps", "Configuration du serveur", "Essais", "Git", "Contrôle à la source", "Réglementation gouvernementale", "NIST", "CIS", "Dérive de la configuration", "Ressources personnalisées"]
cover: "/img/cover/a-guide-to-using-powershell-desired-state-configuration-dsc-for-configuration-management.webp"
coverAlt: "Image caricaturale d'un administrateur système confiant, portant une cape de super-héros, debout à côté d'un rack de serveurs bien organisé, tenant un script DSC PowerShell dans une main et un bouclier avec le logo Windows dans l'autre, protégeant les serveurs contre les dérives de configuration et les menaces de sécurité."
coverCaption: ""
---

**Guide d'utilisation de PowerShell Desired State Configuration (DSC) pour la gestion de la configuration**

______

## Introduction

PowerShell Desired State Configuration (**DSC**) est un outil puissant et **essentiel** pour les administrateurs informatiques et les professionnels DevOps, leur permettant d'automatiser le déploiement et la configuration des systèmes Windows et Linux. Cet article fournit un guide complet sur l'utilisation de PowerShell DSC pour la gestion de la configuration, y compris les meilleures pratiques, les réglementations gouvernementales et les références utiles.

______

## Premiers pas avec PowerShell Desired State Configuration

### Qu'est-ce que la configuration des états souhaités de PowerShell ?

PowerShell Desired State Configuration (**DSC**) est un **langage déclaratif** intégré à PowerShell qui permet aux administrateurs d'automatiser la configuration des systèmes, des applications et des services. Il fournit un moyen **standardisé et cohérent** de gérer les configurations et de s'assurer que les systèmes restent dans l'état désiré.

### Installation de PowerShell DSC

Utilisez **Windows PowerShell 5.1 et DSC 1.1** pour l’exemple IIS ci-dessous. Windows PowerShell fournit DSC. Sur les anciennes versions de Windows, utilisez [Windows Management Framework 5.1](https://www.microsoft.com/en-us/download/details.aspx?id=54616) seulement si la page de téléchargement liste votre système et si vous devez mettre Windows PowerShell à niveau vers la version 5.1.

Pour les nouvelles configurations sous Windows, Linux ou macOS, évaluez **Microsoft DSC v3**. L’outil `dsc` lit du JSON ou du YAML et s’exécute à la demande sans gestionnaire de configuration local. L’exemple IIS ci-dessous utilise PowerShell et MOF. Consultez le [guide des ressources et adaptateurs de DSC v3](https://learn.microsoft.com/en-us/powershell/dsc/overview?view=dsc-3.0) avant de le porter.

______

## Création et application des configurations DSC

### Écrire des configurations DSC

Une configuration DSC est un **script PowerShell** qui décrit l'état souhaité d'un système. Elle consiste en une ou plusieurs **ressources DSC** qui définissent les paramètres et les propriétés requis pour les composants du système. Voici un exemple de configuration DSC simple qui installe le rôle de serveur Web (IIS) sur un serveur Windows :

```powershell
Configuration InstallIIS {
    Import-DscResource -ModuleName PSDesiredStateConfiguration

    Node 'localhost' {
        WindowsFeature IIS {
            Ensure = 'Present'
            Name   = 'Web-Server'
        }
    }
}
```
### Application des configurations DSC
Une fois que vous avez écrit une configuration DSC, vous pouvez l'appliquer à un système cible à l'aide de la cmdlet **Start-DscConfiguration**. Tout d'abord, compilez le script de configuration en l'exécutant dans PowerShell :

```powershell
InstallIIS
```

Cette opération génère un fichier **MOF** (Managed Object Format) qui contient la configuration compilée. Ensuite, appliquez la configuration au système cible à l'aide de la commande suivante :

```powershell
Start-DscConfiguration -Path .\InstallIIS -Wait -Verbose
```

## Meilleures pratiques pour l'utilisation de PowerShell DSC

### Modulariser vos configurations

Créez des configurations **modulaires et réutilisables** en séparant les différents composants de votre infrastructure en **ressources DSC individuelles**. Cette approche vous permet de **maintenir et de faire évoluer** facilement vos configurations au fur et à mesure que votre environnement se développe.

### Utiliser le contrôle des sources

Stockez toujours vos configurations DSC et vos ressources personnalisées dans un **système de contrôle des sources** tel que Git. Cette pratique vous permet de suivre les modifications, de collaborer avec votre équipe et de revenir facilement aux versions précédentes de vos configurations si nécessaire.

### Testez vos configurations

**Les tests** sont un aspect crucial de la gestion des configurations. Avant de déployer une configuration DSC, testez-la dans un **environnement hors production** pour vous assurer qu'elle fonctionne comme prévu et qu'elle n'a pas de conséquences inattendues. Vous pouvez également utiliser des outils tels que [Pester](https://github.com/pester/Pester) pour le test automatisé de vos configurations DSC.

______

## Réglementations et directives gouvernementales

### Lignes directrices du NIST

Le National Institute of Standards and Technology (NIST) fournit des lignes directrices pour la gestion de la configuration des systèmes. En particulier, la publication [NIST SP 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) contient une section (CM-2) sur les configurations de base, pertinente pour l'utilisation de DSC. Ces directives soulignent l'importance de maintenir, de surveiller et de contrôler les changements apportés aux configurations du système. PowerShell DSC peut aider les organisations à se conformer à ces directives en fournissant un moyen cohérent et automatisé de gérer les configurations du système.

### Loi fédérale de 2014 sur la modernisation de la sécurité de l’information (FISMA) {#loi-fédérale-sur-la-gestion-de-la-sécurité-de-linformation-fisma}

La [Loi fédérale de 2014 sur la modernisation de la sécurité de l’information (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act) impose aux agences fédérales d’élaborer, de documenter et de mettre en œuvre un programme de sécurité de l’information à l’échelle de l’agence. Utilisez PowerShell DSC pour appliquer les paramètres système approuvés dans le cadre de la gestion des configurations.
______

## Conclusion

PowerShell Desired State Configuration (DSC) est un outil puissant et flexible qui permet d'automatiser le déploiement et la gestion des configurations système. En suivant les meilleures pratiques et en adhérant aux réglementations gouvernementales, vous pouvez vous assurer que les systèmes de votre organisation restent dans l'état souhaité tout en maintenant la conformité. N'oubliez pas d'utiliser les ressources fournies dans cet article pour améliorer votre compréhension de PowerShell DSC et vos processus de gestion de la configuration.
______

## Références

- [Documentation officielle de PowerShell Desired State Configuration (DSC)](https://learn.microsoft.com/en-us/powershell/dsc/getting-started/wingettingstarted?view=dsc-1.1)
- [NIST SP 800-53 - Security and Privacy Controls for Federal Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- [Loi fédérale de 2014 sur la modernisation de la sécurité de l’information (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act)
- [Pester - framework de test pour PowerShell](https://github.com/pester/Pester)
- [Guide du débutant pour utiliser le chiffrement afin de protéger les données](https://simeononsecurity.com/articles/a-beginners-guide-to-using-encryption-for-data-protection/)
- [Bonnes pratiques pour installer des correctifs de sécurité sous Windows](https://simeononsecurity.com/articles/best-practices-for-installing-security-patches-on-windows/)




