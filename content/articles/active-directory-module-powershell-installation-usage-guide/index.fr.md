---
title: "Maîtriser l'administration d'Active Directory avec PowerShell : Guide d'installation et d'utilisation"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Installez ou vérifiez RSAT, diagnostiquez les commandes Active Directory manquantes et la connexion au domaine, puis confirmez l’accès par une requête en lecture seule."
genre: ["Technologie", "Fenêtres", "PowerShell", "Active Directory", "Administration", "Scripting", "IT", "Automatisation", "Serveur Windows", "Microsoft"]
tags: ["Module Active Directory pour PowerShell", "module d'importation active directory dans PowerShell", "Module Active Directory pour Windows PowerShell", "active directory PowerShell install", "installer active directory PowerShell", "PowerShell install active directory module Windows 10", "installer active directory module PowerShell Windows 10", "obtenir le module PowerShell de l'annuaire actif", "Administration de l'AD", "Windows Active Directory", "Les cmdlets PowerShell", "récupérer des informations sur l'AD", "créer des objets AD", "modifier des objets AD", "gérer la sécurité AD", "Gestion des utilisateurs AD", "Gestion des groupes AD", "AD OU management", "Scripting PowerShell", "Administration du serveur Windows", "Microsoft PowerShell", "Automatiser les tâches AD", "Installation du module PowerShell", "Guide d'administration AD", "Gestion de l'Active Directory", "Gestion de la sécurité AD", "Automatisation PowerShell", "Commandes PowerShell pour Active Directory", "Référence des cmdlets PowerShell"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "Image représentant un réseau de serveurs interconnectés et d'icônes d'utilisateurs, symbolisant la gestion et l'automatisation d'Active Directory."
coverCaption: "Débloquer la puissance de l'administration d'Active Directory avec PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

La première erreur signifie que PowerShell ne trouve pas la commande. Vérifiez le module, le shell, puis la connexion au domaine. L’erreur d’importation indique que le shell actuel n’a trouvé aucun fichier de module valide.

## Installation du module Active Directory pour PowerShell

Ouvrez Windows PowerShell 5.1 (`powershell.exe`) sur le poste où vous utiliserez les commandes. Une liste vide indique généralement que RSAT manque ou que le module se trouve hors du chemin de recherche du shell.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 et Windows 11 - PowerShell

Sur Windows 10 ou 11 Pro ou Entreprise pris en charge, vérifiez l’état depuis Windows PowerShell avec élévation de privilèges. Si vous obtenez `NotPresent`, suivez les [instructions d’installation de RSAT de Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) pour les outils AD DS et AD LDS. L’état attendu après installation est `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Exécutez la commande suivante uniquement si la fonctionnalité manque, puis vérifiez de nouveau son état.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

Sur Windows Server, vérifiez la fonctionnalité depuis Windows PowerShell avec élévation de privilèges. Si elle manque, suivez les [instructions RSAT pour Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) pour installer la fonctionnalité PowerShell pour AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Exécutez la commande suivante uniquement si la fonctionnalité manque, puis vérifiez de nouveau son état.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Systèmes hors ligne

Hors connexion, utilisez une source approuvée de fonctionnalités à la demande adaptée à la version de Windows ou la source de fonctionnalités approuvée pour Windows Server.

## Importation du module Active Directory dans PowerShell

Importez le module et vérifiez la commande dans le même shell. La sortie doit indiquer `Get-ADDomain` et la source `ActiveDirectory`. L’importation ne nécessite aucun droit d’administrateur local.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Si l’importation réussit dans Windows PowerShell 5.1 mais échoue dans PowerShell 7 (`pwsh.exe`), consultez le [tableau de compatibilité des modules de Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) pour votre version de Windows et de RSAT. Utilisez la session 5.1 en attendant de résoudre la différence de shell ou de chemin.

## Vérifier la connexion au contrôleur de domaine

Si la commande est présente mais ne trouve aucun serveur par défaut exécutant Active Directory Web Services (ADWS), vérifiez le réseau interne ou le VPN, le DNS d’AD et le port TCP 9389 d’un contrôleur connu. Remplacez le nom d’hôte d’exemple. `TcpTestSucceeded : True` confirme la connexion TCP. La requête exige aussi des identifiants valides et des droits de lecture.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Utilisation du module Active Directory pour PowerShell

Utilisez un compte de domaine disposant des droits nécessaires. La référence Microsoft ci-dessous couvre aussi la création et la modification des objets et l’appartenance aux groupes.

### Récupération des informations Active Directory

Pour gérer efficacement un environnement Active Directory (AD), il est essentiel de récupérer des informations sur divers objets AD, tels que les utilisateurs, les groupes et les unités d'organisation (OU). PowerShell fournit des cmdlets puissants qui simplifient le processus de récupération.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) Cette cmdlet vous permet de récupérer des informations détaillées sur les utilisateurs AD. Vous pouvez obtenir des attributs tels que le nom d'utilisateur, le nom d'affichage, l'adresse électronique, etc. Par exemple, pour récupérer tous les utilisateurs dont le nom commence par "johndoe", vous pouvez exécuter la commande suivante :

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Cette commande renvoie une liste d'objets d'utilisateurs correspondant au filtre spécifié.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) La cmdlet Get-ADGroup permet d'obtenir des informations sur les groupes AD. Elle permet d'accéder à des détails tels que le nom du groupe, ses membres, sa description, etc. Par exemple, pour récupérer tous les groupes de sécurité dans l'environnement AD, vous pouvez exécuter la commande suivante :

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Vous obtiendrez une liste des groupes de sécurité dans l'Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) La cmdlet Get-ADOrganizationalUnit est utilisée pour récupérer des informations sur les OU AD. Elle vous permet d'accéder à des propriétés telles que le nom de l'OU, la description, l'OU parent, etc. Pour récupérer tous les OU du domaine, vous pouvez utiliser la commande suivante :

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  L'exécution de cette commande permet d'afficher une liste de tous les OU de l'Active Directory.

En utilisant ces puissantes cmdlets, vous pouvez facilement récupérer des informations spécifiques sur les utilisateurs, les groupes et les OU d'AD, ce qui permet une administration et une gestion efficaces de votre environnement Active Directory.


Ces cmdlets vous permettent de récupérer des attributs spécifiques, de filtrer les résultats et d'effectuer des requêtes avancées pour obtenir les informations souhaitées.

## Références

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Confirmer l’accès par une requête en lecture seule

Exécutez [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) depuis un compte autorisé à lire le domaine. Remplacez `example.com` par le nom DNS du domaine et `dc01.example.com` par celui de votre contrôleur de domaine. Les deux valeurs de l’exemple correspondent à votre domaine dans la sortie réelle. La requête vérifie l’accès à l’annuaire à partir du domaine lui-même.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
