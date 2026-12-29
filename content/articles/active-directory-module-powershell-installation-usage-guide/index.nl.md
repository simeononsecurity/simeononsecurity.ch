---
title: "Mastering Active Directory Administration met PowerShell: Installatie- en gebruikshandleiding"
date: 2023-07-25
lastmod: 2026-12-29
toc: true
draft: false
description: "Ontdek hoe u de Active Directory module voor PowerShell effectief kunt installeren en gebruiken om uw Windows Active Directory beheertaken te stroomlijnen."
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

Open Windows PowerShell 5.1 (`powershell.exe`) op de computer waar je de cmdlets nodig hebt. Bij een lege lijst ontbreekt RSAT meestal of staat de module buiten het zoekpad van de shell.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

Ontbreekt de module, volg dan vóór het importeren de passende installatiestappen hieronder.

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

## Introductie

In het huidige digitale landschap vereist het beheren en onderhouden van gebruikersaccounts, beveiligingsgroepen en andere bronnen in een Windows Active Directory (AD) omgeving efficiënte en gestroomlijnde processen. PowerShell, een krachtige scripttaal ontwikkeld door Microsoft, biedt de **Active Directory module** om AD-administratietaken te vergemakkelijken. Deze module biedt een breed scala aan cmdlets waarmee beheerders verschillende bewerkingen kunnen automatiseren en AD effectief kunnen beheren. In dit artikel gaan we dieper in op de installatie en het gebruik van de Active Directory module voor PowerShell.

## Installatie van de Active Directory-module voor PowerShell

Om te beginnen met het gebruik van de Active Directory module voor PowerShell, moet je ervoor zorgen dat deze is geïnstalleerd op je systeem. Het installatieproces kan verschillen afhankelijk van uw besturingssysteem. Hier volgen de stappen voor de installatie van de module op **Windows 10**, **Windows 11** en **Windows Server**:

### Windows 10 en Windows 11 - PowerShell

Controleer op ondersteunde Pro- of Enterprise-edities van Windows 10 en 11 de status in Windows PowerShell met verhoogde rechten. Volg bij `NotPresent` de [RSAT-installatiestappen van Microsoft](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) voor AD DS- en AD LDS-hulpprogramma’s. Hierna verwacht je `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Voer de volgende opdracht alleen uit als de functie ontbreekt. Controleer daarna opnieuw de status.

1. Open **Windows PowerShell** met beheerdersrechten.
2. Voer de volgende opdracht uit om de module te installeren:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. Wacht tot de installatie is voltooid. Zodra de installatie is voltooid, kunt u de Active Directory module gebruiken.

### Windows Server

Controleer op Windows Server de functie in Windows PowerShell met verhoogde rechten. Gebruik zo nodig de [RSAT-instructies voor Windows Server](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) om de AD PowerShell-functie te installeren.

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

Voer de volgende opdracht alleen uit als de functie ontbreekt. Controleer daarna opnieuw de status.

1. Open **Windows PowerShell** met beheerdersrechten.
2. Voer de volgende opdracht uit om de module te installeren:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. Wacht tot de installatie is voltooid. Zodra de installatie is voltooid, kunt u de Active Directory module gebruiken.

### Offline systemen

Gebruik voor een offline computer een goedgekeurde Features on Demand-bron voor dezelfde Windows-release of de goedgekeurde bron voor Windows Server-functies.

Controleer het optionele communityscript en gebruik het alleen als je organisatie het goedkeurt.
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## De Active Directory-module importeren in PowerShell

Voordat je de Active Directory module kunt gebruiken in PowerShell, moet je deze importeren in je huidige sessie. Volg deze stappen om de module te importeren:

1. Open na installatie van RSAT een gewone **Windows PowerShell**-sessie.
2. Voer de volgende opdracht uit om de module te importeren:

```powershell
Import-Module ActiveDirectory
```

3. De Active Directory module wordt geïmporteerd en u hebt nu toegang tot de cmdlets en functies.

## De Active Directory-module voor PowerShell gebruiken

Als de Active Directory module is geïmporteerd, kunt u de uitgebreide set cmdlets gebruiken om verschillende beheertaken uit te voeren. Laten we eens kijken naar een aantal veelgebruikte cmdlets en hun functies:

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

Gebruik een goedgekeurd labdomein en een gedelegeerd account met alleen de benodigde rechten. Gebruik bestaande testidentiteiten en een bovenliggende test-OU. De schrijfvoorbeelden simuleren de wijziging met `-WhatIf`. Verwijder de parameter alleen uit een afzonderlijke opdracht nadat je het doel hebt bevestigd en toestemming hebt gekregen. De nieuwe gebruiker is bij aanmaak uitgeschakeld. Vervang de voorbeeldnamen en -paden door die van je lab.

### Creëren en beheren van Active Directory objecten

Wanneer u met Active Directory (AD) werkt, biedt de Active Directory-module in PowerShell krachtige cmdlets voor het maken en beheren van AD-objecten. Laten we eens kijken naar enkele essentiële cmdlets voor het maken van AD-gebruikers, groepen en organisatorische eenheden (OU's).

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps) Met dit cmdlet kun je een nieuwe AD-gebruiker aanmaken. Je kunt attributen specificeren zoals gebruikersnaam, wachtwoord, e-mailadres en meer. Om bijvoorbeeld een nieuwe gebruiker aan te maken met de gebruikersnaam "john.doe" en de weergavenaam "John Doe", kun je het volgende commando gebruiken:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  Deze opdracht maakt een nieuwe gebruiker aan in de Active Directory.

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps) Met het cmdlet New-ADGroup kun je een nieuwe AD groep aanmaken. Je kunt eigenschappen instellen zoals groepsnaam, beschrijving, groepsbereik en meer. Om een nieuwe groep met de naam "Marketing" en een beschrijving te maken, kun je het volgende commando uitvoeren:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  Dit commando maakt een nieuwe groep aan in de Active Directory.

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps) Met het cmdlet New-ADOrganizationalUnit kun je een nieuwe AD OU maken. Je kunt eigenschappen opgeven zoals OU naam, OU ouder en meer. Als je bijvoorbeeld een nieuwe OU met de naam "Sales" wilt maken onder de OU "Departments", kun je het volgende commando uitvoeren:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  Deze opdracht maakt een nieuwe OU aan in de Active Directory hiërarchie.

Door gebruik te maken van deze cmdlets kun je eenvoudig nieuwe AD gebruikers, groepen en OU's maken met de gewenste eigenschappen en configuraties, waardoor je je Active Directory omgeving efficiënt kunt beheren.


### Active Directory-objecten wijzigen

Als het gaat om het wijzigen van de eigenschappen en kenmerken van bestaande Active Directory (AD)-objecten, biedt de Active Directory-module in PowerShell verschillende handige cmdlets. Laten we eens kijken naar deze cmdlets voor het wijzigen van AD-gebruikers, groepen en organisatorische eenheden (OU's).

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps) Met het Set-ADUser cmdlet kun je eigenschappen van een AD-gebruiker wijzigen. Je kunt eigenschappen zoals de weergavenaam, het e-mailadres, het telefoonnummer en meer wijzigen. Om bijvoorbeeld het telefoonnummer van een gebruiker met de gebruikersnaam "john.doe" te wijzigen, kunt u de volgende opdracht gebruiken:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  Dit commando wijzigt het telefoonnummer van de opgegeven gebruiker in de Active Directory.

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps) Met het Set-ADGroup cmdlet kun je eigenschappen van een AD groep wijzigen. Je kunt attributen zoals groepsbeschrijving, lidmaatschap, groepsbereik en meer bijwerken. Om de beschrijving van een groep met de naam "Marketing" te wijzigen in "Marketing Team", kun je het volgende commando uitvoeren:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  Met deze opdracht wordt de beschrijving van de opgegeven groep in de Active Directory bijgewerkt.

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps) Met het cmdlet Set-ADOrganizationalUnit kun je eigenschappen van een AD OU wijzigen. Je kunt kenmerken zoals de OU naam, beschrijving en meer wijzigen. Om bijvoorbeeld de beschrijving van een OU met de naam "Sales" te wijzigen in "Sales Department", kun je de volgende opdracht uitvoeren:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  Met deze opdracht wordt de beschrijving van de opgegeven OU in de Active Directory-hiërarchie bijgewerkt.

Door deze cmdlets te gebruiken, kunt u eenvoudig de eigenschappen en kenmerken van AD-objecten wijzigen en de nodige updates en aanpassingen maken om te voldoen aan de vereisten van uw organisatie.


### Beveiliging van Active Directory beheren

Naast het beheren en administreren van Active Directory (AD)-objecten, biedt de Active Directory-module in PowerShell cmdlets die specifiek zijn ontworpen om beveiligingsgerelateerde aspecten van AD af te handelen. Met deze cmdlets kunnen beheerders efficiënt gebruikerstoegang, groepslidmaatschappen en wachtwoordgerelateerde taken binnen de AD-omgeving beheren.

Hier volgen enkele veelgebruikte cmdlets voor beveiliging:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps) Met dit cmdlet kun je leden toevoegen aan een AD-groep. Door de AD-groep en de gebruikersaccounts of groepen die je wilt toevoegen op te geven, kun je eenvoudig de toegangscontrole beheren. Om bijvoorbeeld een gebruiker met de naam "JohnDoe" toe te voegen aan de groep "Managers", kun je het volgende commando gebruiken:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps) Met dit cmdlet kun je leden verwijderen uit een AD-groep. Door de AD-groep en de gebruikersaccounts of groepen die je wilt verwijderen op te geven, kun je effectief groepslidmaatschappen beheren. Om bijvoorbeeld een gebruiker met de naam "JaneSmith" te verwijderen uit de groep "Developers", kun je het volgende commando gebruiken:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps) Met dit cmdlet kun je het wachtwoord voor een AD-gebruiker instellen. Door het gebruikersaccount op te geven en een nieuw wachtwoord in te stellen, kun je het wachtwoordbeleid afdwingen en zorgen voor een veilige gebruikersauthenticatie. Hier is een voorbeeld van het instellen van een nieuw wachtwoord voor een gebruiker met de naam "AmyJohnson":

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

Door deze beveiligingsgerelateerde cmdlets te gebruiken, kunnen beheerders effectief gebruikerstoegang, groepslidmaatschappen en wachtwoordbeleid beheren binnen de Active Directory omgeving.

## Voorbeeld van Active Directory module script voor PowerShell

Het script simuleert elk voorbeeld afzonderlijk. Latere voorbeelden vereisen bestaande labobjecten, want een simulatie maakt geen objecten aan. Test één opdracht per keer.

```powershell
# De Active Directory-module importeren
Import-Module ActiveDirectory

# Active Directory-informatie ophalen
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# Een nieuwe Active Directory-gebruiker maken
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# Een nieuwe Active Directory-groep maken
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# Een nieuwe Active Directory-organisatie-eenheid maken
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Active Directory-objecten wijzigen
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Active Directory-beveiliging beheren
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## Huidige controles voor RSAT en PowerShell

Microsoft distribueert de Active Directory-module nu via Remote Server Administration Tools (RSAT). Installeer de functie op ondersteunde Windows-clientversies op aanvraag vanuit een verhoogde PowerShell-sessie:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Gebruik op Windows Server de door Microsoft gedocumenteerde procedure voor serverfuncties:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

Controleer de module voordat u beheeropdrachten uitvoert:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

De [referentie voor de ActiveDirectory-module](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) vermeldt dat RSAT de module levert en somt de beschikbare cmdlets op. Gebruik de versie die bij het hostbesturingssysteem past. PowerShell 7 vereist aandacht voor compatibiliteit. Test de module daarom op een niet-productiewerkstation voordat u een bestaande beheerworkflow wijzigt.

Als operationele aanbeveling: gebruik `-WhatIf` wanneer een cmdlet dit ondersteunt, beperk query’s met `-Server` wanneer een specifieke domeincontroller van belang is en vraag alleen de benodigde machtigingen aan. PowerShell documenteert `-WhatIf` bij de [algemene parameters](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters). Bewaar wachtwoorden niet in de opdrachtgeschiedenis of in scripts. Gebruik liever de veilige [Get-Credential-prompt](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), een beveiligde geheimenopslag of een gedelegeerd serviceaccount met een gedocumenteerde rotatieprocedure.

## Conclusie

Concluderend kan worden gesteld dat de **Active Directory module voor PowerShell** een krachtig hulpmiddel is waarmee Windows Active Directory efficiënt en gemakkelijk kan worden beheerd. Door de module te installeren en te importeren, krijg je toegang tot een uitgebreide set **cmdlets** die verschillende AD-gerelateerde taken vereenvoudigen.

Met de Active Directory module kunt u een breed scala aan bewerkingen uitvoeren, zoals het ophalen van informatie over AD-objecten, het maken van nieuwe objecten, het wijzigen van eigenschappen en het beheren van beveiliging. Deze module stelt beheerders in staat om administratieve taken te automatiseren, workflows te stroomlijnen en het soepel functioneren van Active Directory omgevingen te garanderen.

Door gebruik te maken van **PowerShell** en de **Active Directory module**, kunt u uw AD beheermogelijkheden uitbreiden en de efficiëntie van AD beheerprocessen verbeteren. Of u nu een systeembeheerder, IT professional of Active Directory manager bent, de Active Directory module voorziet u van de benodigde tools om uw AD infrastructuur effectief te beheren.

Gebruik de kracht van **PowerShell** en de **Active Directory module** om uw AD beheertaken te stroomlijnen, uw productiviteit te verhogen en een veilige en goed georganiseerde Active Directory omgeving te onderhouden.

## Referenties

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## Controleer de toegang met één alleen-lezenquery

Voer [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) uit met een account met leesrechten binnen het domein. Vervang `example.com` door de DNS-naam van je domein en `dc01.example.com` door de naam van je domeincontroller. De twee waarden in de uitvoer weerspiegelen je domein. De query controleert de toegang tot de directory via het domein zelf.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
