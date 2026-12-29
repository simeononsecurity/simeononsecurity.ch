---
title: "Administració d'Active Directory amb PowerShell"
date: 2023-07-25
toc: true
draft: false
description: "Instal·leu o comproveu l’RSAT, diagnostiqueu ordres absents de l’Active Directory i problemes de connexió al domini, i confirmeu l’accés amb una consulta de només lectura."
genre:
- Tecnologia
- Windows
- PowerShell
- Active Directory
- Administració
- Scripting
- TI
- Automatització
- Windows Server
- Microsoft
tags:
- mòdul d'Active Directory per a PowerShell
- importar mòdul active directory a PowerShell
- mòdul d'Active Directory per a Windows PowerShell
- instal·lació active directory PowerShell
- instal·lar active directory PowerShell
- PowerShell instal·lar mòdul active directory Windows 10
- instal·lar mòdul active directory PowerShell Windows 10
- obtenir mòdul active directory PowerShell
- administració AD
- Windows Active Directory
- cmdlets de PowerShell
- recuperar informació AD
- crear objectes AD
- modificar objectes AD
- gestionar seguretat AD
- gestió d'usuaris AD
- gestió de grups AD
- gestió d'unitats organitzatives AD
- scripting PowerShell
- administració Windows Server
- Microsoft PowerShell
- automatitzar tasques AD
- instal·lació de mòduls PowerShell
- guia d'administració AD
- gestió d'Active Directory
- gestió de seguretat AD
- automatització PowerShell
- comandes PowerShell d'Active Directory
- referència de cmdlets PowerShell
cover: /img/cover/active-directory-module-powershell-installation-usage-guide.webp
coverAlt: Una il·lustració d'una pantalla d'ordinador mostrant una consola de PowerShell amb cmdlets acolorits, envoltada de representacions abstractes de comptes d'usuari i grups, sobre un fons fosc.
coverCaption: Desbloqueja el poder de l'administració d'Active Directory amb PowerShell.
lastmod: 2026-12-29
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

El primer error indica que el PowerShell no troba l’ordre. Comproveu el mòdul, l’intèrpret i la connexió al domini, en aquest ordre. L’error d’importació indica que l’intèrpret actual no ha trobat cap fitxer de mòdul vàlid.

## Instal·lació del mòdul d'Active Directory per a PowerShell

Obriu el Windows PowerShell 5.1 (`powershell.exe`) a l’ordinador on fareu servir les ordres. Si la llista és buida, probablement hi manca l’RSAT o el mòdul és fora del camí de cerca de l’intèrpret.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 i Windows 11 - PowerShell

En una edició Pro o Enterprise compatible del Windows 10 o 11, comproveu l’estat des d’una sessió elevada del Windows PowerShell. Si diu `NotPresent`, seguiu les [instruccions d’instal·lació de l’RSAT de Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) per a les eines d’AD DS i AD LDS. Després ha de dir `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Executeu l’ordre següent només si hi manca la característica i torneu-ne a comprovar l’estat.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

Al Windows Server, comproveu la característica en una sessió elevada del Windows PowerShell. Si cal, seguiu les [instruccions de l’RSAT per al Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) per instal·lar la característica del PowerShell per a l’AD.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Executeu l’ordre següent només si hi manca la característica i torneu-ne a comprovar l’estat.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Sistemes fora de línia

En un equip sense connexió, feu servir una font aprovada de característiques a petició per a la versió del Windows o la font aprovada de característiques del Windows Server.

## Importació del mòdul d'Active Directory a PowerShell

Importeu el mòdul i comproveu l’ordre al mateix intèrpret. Hauríeu de veure `Get-ADDomain` amb origen `ActiveDirectory`. La importació no requereix drets d’administració local.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Si funciona al Windows PowerShell 5.1 però falla al PowerShell 7 (`pwsh.exe`), consulteu la [taula de compatibilitat de mòduls de Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) per a la vostra versió del Windows i de l’RSAT. Feu servir la sessió 5.1 mentre resoleu la diferència d’intèrpret o de camí del mòdul.

## Comproveu la connexió al controlador de domini

Si l’ordre existeix però no troba un servidor predeterminat amb Active Directory Web Services (ADWS), comproveu la xarxa corporativa o VPN, el DNS de l’AD i el port TCP 9389 d’un controlador conegut. Substituïu el nom d’exemple. `TcpTestSucceeded : True` confirma la connexió TCP. La consulta també requereix credencials vàlides i accés de lectura.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## Ús del mòdul d'Active Directory per a PowerShell

Feu servir un compte de domini amb els permisos necessaris. La referència de Microsoft explica també la creació i modificació d’objectes i la pertinença a grups.

### Recuperació d'informació d'Active Directory

Per gestionar eficaçment un entorn Active Directory (AD), cal recuperar informació sobre diversos objectes AD, com usuaris, grups i unitats organitzatives (OUs). PowerShell proporciona cmdlets potents que simplifiquen aquest procés de recuperació.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps): Aquest cmdlet permet recuperar informació detallada sobre usuaris AD. Pots obtenir atributs com nom d'usuari, nom per mostrar, adreça de correu electrònic i més. Per exemple, per recuperar tots els usuaris els noms d'usuari dels quals comencen per "johndoe", pots executar la següent comanda:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Aquesta comanda retornarà una llista d'objectes d'usuari que coincideixin amb el filtre especificat.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps): Amb el cmdlet Get-ADGroup, pots obtenir informació sobre grups AD. Proporciona accés a detalls com nom del grup, membres, descripció i més. Per exemple, per recuperar tots els grups de seguretat de l'entorn AD, pots executar la següent comanda:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Això proporcionarà una llista de grups de seguretat a l'Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps): El cmdlet Get-ADOrganizationalUnit s'utilitza per recuperar informació sobre les unitats organitzatives (OUs) d'AD. Permet accedir a propietats com nom de la OU, descripció, OU pare i més. Per obtenir totes les OUs del domini, pots utilitzar la següent comanda:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Executar aquesta comanda mostrarà una llista de totes les OUs a l'Active Directory.

Utilitzant aquests cmdlets potents, pots recuperar fàcilment informació específica sobre usuaris, grups i OUs d'AD, permetent una administració i gestió eficient del teu entorn Active Directory.


Aquests cmdlets permeten recuperar atributs específics, filtrar resultats i realitzar consultes avançades per obtenir la informació desitjada.

## Referències

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Confirmeu l’accés amb una consulta de només lectura

Executeu [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) amb un compte autoritzat a llegir el domini. Substituïu `example.com` pel nom DNS del domini i `dc01.example.com` pel nom del controlador de domini. Els dos valors de sortida reflectiran el vostre domini. La consulta comprova l’accés al directori a través del domini mateix.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
