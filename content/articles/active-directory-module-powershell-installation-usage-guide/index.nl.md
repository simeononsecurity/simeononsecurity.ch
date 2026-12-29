---
title: "Mastering Active Directory Administration met PowerShell: Installatie- en gebruikshandleiding"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Installeer of controleer RSAT, onderzoek ontbrekende Active Directory-opdrachten en domeinverbindingen en bevestig de toegang met een alleen-lezenquery."
genre: ["Technologie", "Windows", "PowerShell", "Active Directory", "Administratie", "Scripting", "IT", "Automatisering", "Windows server", "Microsoft"]
tags: ["Active Directory-module voor PowerShell", "module active directory importeren in PowerShell", "Active Directory-module voor Windows PowerShell", "actieve map PowerShell installeren", "actieve map installeren PowerShell", "PowerShell active directory module installeren Windows 10", "Active Directory installeren PowerShell-module Windows 10", "PowerShell-module voor actieve map ophalen", "AD administratie", "Windows Active Directory", "PowerShell cmdlets", "AD-informatie ophalen", "AD-objecten maken", "AD-objecten wijzigen", "AD-beveiliging beheren", "AD-gebruikersbeheer", "AD groepsbeheer", "AD OR beheer", "PowerShell-scripting", "Windows Server-beheer", "Microsoft PowerShell", "AD-taken automatiseren", "PowerShell-module installeren", "AD administratiegids", "Beheer van Active Directory", "AD beveiligingsbeheer", "PowerShell automatisering", "Active Directory PowerShell-opdrachten", "PowerShell cmdlet referentie"]
cover: "/img/cover/An_image_depicting_a_network_of_interconnected.webp"
coverAlt: "Een afbeelding van een netwerk van onderling verbonden servers en gebruikerspictogrammen, die het beheer en de automatisering van Active Directory symboliseert."
coverCaption: "Ontgrendel de kracht van Active Directory-beheer met PowerShell."
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

De eerste foutmelding betekent dat PowerShell de opdracht niet vindt. Controleer de module, de shell en daarna de domeinverbinding. De importfout betekent dat de huidige shell geen geldig modulebestand heeft gevonden.

## Installatie van de Active Directory-module voor PowerShell

Open Windows PowerShell 5.1 (`powershell.exe`) op de computer waar je de cmdlets nodig hebt. Bij een lege lijst ontbreekt RSAT meestal of staat de module buiten het zoekpad van de shell.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 en Windows 11 - PowerShell

Controleer op ondersteunde Pro- of Enterprise-edities van Windows 10 en 11 de status in Windows PowerShell met verhoogde rechten. Volg bij `NotPresent` de [RSAT-installatiestappen van Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) voor AD DS- en AD LDS-hulpprogramma’s. Hierna verwacht je `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Voer de volgende opdracht alleen uit als de functie ontbreekt. Controleer daarna opnieuw de status.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

Controleer op Windows Server de functie in Windows PowerShell met verhoogde rechten. Gebruik zo nodig de [RSAT-instructies voor Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) om de AD PowerShell-functie te installeren.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Voer de volgende opdracht alleen uit als de functie ontbreekt. Controleer daarna opnieuw de status.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### Offline systemen

Gebruik voor een offline computer een goedgekeurde Features on Demand-bron voor dezelfde Windows-release of de goedgekeurde bron voor Windows Server-functies.

## De Active Directory-module importeren in PowerShell

Importeer de module en controleer de opdracht in dezelfde shell. De uitvoer hoort `Get-ADDomain` met bron `ActiveDirectory` te tonen. Voor de import zijn geen lokale beheerdersrechten nodig.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

Werkt de import in Windows PowerShell 5.1 maar niet in PowerShell 7 (`pwsh.exe`), bekijk dan de [compatibiliteitstabel van Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) voor je versie van Windows en RSAT. Gebruik de 5.1-sessie totdat je het verschil in shell of modulepad hebt opgelost.

## Controleer de verbinding met de domeincontroller

Bestaat de opdracht maar vindt deze geen standaardserver met Active Directory Web Services (ADWS), controleer dan het bedrijfsnetwerk of de VPN, AD-DNS en TCP 9389 naar een bekende domeincontroller. Vervang de voorbeeldhostnaam. `TcpTestSucceeded : True` bevestigt de TCP-verbinding. De query vereist ook geldige inloggegevens en leesrechten.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## De Active Directory-module voor PowerShell gebruiken

Gebruik een domeinaccount met de benodigde rechten. De Microsoft-modulereferentie behandelt ook het maken en wijzigen van objecten en groepslidmaatschap.

### Opvragen van Active Directory informatie

Om een Active Directory (AD) omgeving effectief te beheren, is het cruciaal om informatie op te halen over verschillende AD objecten, zoals gebruikers, groepen en organisatorische eenheden (OU's). PowerShell biedt krachtige cmdlets die het opvraagproces vereenvoudigen.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps) Met dit cmdlet kun je gedetailleerde informatie ophalen over AD-gebruikers. Je kunt attributen opvragen zoals gebruikersnaam, weergavenaam, e-mailadres en meer. Om bijvoorbeeld alle gebruikers op te halen waarvan de gebruikersnaam begint met "johndoe", kun je het volgende commando uitvoeren:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  Dit commando geeft een lijst terug van gebruikersobjecten die overeenkomen met het gespecificeerde filter.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps) Met het cmdlet Get-ADGroup kun je informatie ophalen over AD-groepen. Het geeft toegang tot details zoals groepsnaam, leden, beschrijving en meer. Om bijvoorbeeld alle beveiligingsgroepen in de AD-omgeving op te halen, kun je het volgende commando uitvoeren:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  Dit geeft een lijst met beveiligingsgroepen in de Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps) Het cmdlet Get-ADOrganizationalUnit wordt gebruikt om informatie op te halen over AD OU's. Hiermee heb je toegang tot eigenschappen zoals OU naam, beschrijving, OU ouder en meer. Om alle OU's in het domein op te halen, kun je het volgende commando gebruiken:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  Als dit commando wordt uitgevoerd, wordt een lijst met alle OU's in de Active Directory weergegeven.

Door deze krachtige cmdlets te gebruiken, kunt u eenvoudig specifieke informatie ophalen over AD-gebruikers, groepen en OU's, zodat u uw Active Directory-omgeving efficiënt kunt beheren.


Met deze cmdlets kun je specifieke attributen ophalen, resultaten filteren en geavanceerde query's uitvoeren om de gewenste informatie op te halen.

## Referenties

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## Controleer de toegang met één alleen-lezenquery

Voer [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) uit met een account met leesrechten binnen het domein. Vervang `example.com` door de DNS-naam van je domein en `dc01.example.com` door de naam van je domeincontroller. De twee waarden in de uitvoer weerspiegelen je domein. De query controleert de toegang tot de directory via het domein zelf.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
