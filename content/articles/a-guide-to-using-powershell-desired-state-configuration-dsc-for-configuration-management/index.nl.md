---
title: "PowerShell DSC: een startgids"
date: 2023-04-02
lastmod: 2026-12-31
toc: true
draft: false
description: "Ontdek de kracht van PowerShell Desired State Configuration (DSC) om systeemconfiguraties te automatiseren en te beheren voor een veilige en conforme omgeving."
tags: ["PowerShell", "DSC", "Configuratiebeheer", "Automatisering", "Windows", "Systeembeheer", "Beste praktijken", "Naleving", "Beveiliging", "Infrastructuur", "DevOps", "Serverconfiguratie", "Testen", "Git", "Broncontrole", "Overheidsvoorschriften", "NIST", "CIS", "Configuratie Drift", "Aangepaste middelen"]
cover: "/img/cover/a-guide-to-using-powershell-desired-state-configuration-dsc-for-configuration-management.webp"
coverAlt: "Een cartoonbeeld van een zelfverzekerde systeembeheerder met een superheldencape, staand naast een goed georganiseerd serverrek, met een PowerShell DSC-script in de ene hand en een schild met het Windows-logo in de andere, de servers beschermend tegen configuratiedrift en beveiligingsrisico's."
coverCaption: ""
---

**Een gids voor het gebruik van PowerShell Desired State Configuration (DSC) voor configuratiebeheer**.

______

## Inleiding

PowerShell Desired State Configuration (**DSC**) is een krachtig en **essentieel hulpmiddel** voor IT-beheerders en DevOps-professionals, waarmee ze de implementatie en configuratie van Windows- en Linux-systemen kunnen automatiseren. Dit artikel biedt een uitgebreide gids voor het gebruik van PowerShell DSC voor configuratiebeheer, waaronder aanbevolen werkwijzen, overheidsvoorschriften en nuttige referenties.

______

## Aan de slag met PowerShell Desired State Configuration

### Wat is PowerShell Desired State Configuration?

PowerShell Desired State Configuration (**DSC**) is een **declaratieve taal** in PowerShell waarmee beheerders de configuratie van systemen, applicaties en services kunnen automatiseren. Het biedt een **gestandaardiseerde en consistente** manier om configuraties te beheren en ervoor te zorgen dat systemen in de gewenste staat blijven.

### Installatie van PowerShell DSC

Gebruik **Windows PowerShell 5.1 en DSC 1.1** voor het IIS-voorbeeld hieronder. DSC is onderdeel van Windows PowerShell. Gebruik op oudere Windows-versies [Windows Management Framework 5.1](https://www.microsoft.com/en-us/download/details.aspx?id=54616) alleen als je besturingssysteem op de downloadpagina staat en je Windows PowerShell moet bijwerken naar versie 5.1.

Overweeg **Microsoft DSC v3** voor nieuwe configuraties op Windows, Linux of macOS. Het hulpprogramma `dsc` leest JSON of YAML en draait op verzoek zonder lokaal configuratiebeheer. Het IIS-voorbeeld hieronder gebruikt PowerShell en MOF. Lees de [handleiding voor DSC v3-resources en adapters](https://learn.microsoft.com/en-us/powershell/dsc/overview?view=dsc-3.0) voordat je het voorbeeld omzet.

______

## DSC-configuraties aanmaken en toepassen

### DSC configuraties schrijven

Een DSC-configuratie is een **PowerShell-script** dat de gewenste toestand van een systeem beschrijft. Het bestaat uit een of meer **DSC resources** die de instellingen en eigenschappen definiëren die nodig zijn voor de onderdelen van het systeem. Hier volgt een voorbeeld van een eenvoudige DSC-configuratie die de rol Web Server (IIS) installeert op een Windows-server:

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
### DSC-configuraties toepassen
Zodra u een DSC-configuratie hebt geschreven, kunt u deze toepassen op een doelsysteem met het cmdlet **Start-DscConfiguration**. Eerst compileert u het configuratiescript door het uit te voeren in PowerShell:

```powershell
InstallIIS
```

Dit genereert een **MOF** bestand (Managed Object Format) dat de gecompileerde configuratie bevat. Pas vervolgens de configuratie toe op het doelsysteem met het volgende commando:

```powershell
Start-DscConfiguration -Path .\InstallIIS -Wait -Verbose
```

## Beste praktijken voor het gebruik van PowerShell DSC

### Modulariseer uw configuraties

Maak **modulaire en herbruikbare** configuraties door de verschillende componenten van uw infrastructuur te scheiden in **individuele DSC-resources**. Met deze aanpak kunt u uw configuraties gemakkelijk **onderhouden en schalen** als uw omgeving groeit.

### Versiebeheer gebruiken

Sla uw DSC-configuraties en aangepaste bronnen altijd op in een **bronbeheersysteem** zoals Git. Zo kunt u wijzigingen bijhouden, samenwerken met uw team en gemakkelijk terugkeren naar eerdere versies van uw configuraties wanneer dat nodig is.

### Test uw configuraties

**Testen** is een cruciaal aspect van configuratiebeheer. Test een DSC-configuratie in een **niet-productieomgeving** voordat u deze inzet, om er zeker van te zijn dat deze werkt zoals verwacht en geen onbedoelde gevolgen heeft. U kunt ook tools gebruiken zoals [Pester](https://github.com/pester/Pester) voor het automatisch testen van uw DSC-configuraties.

______

## Overheidsvoorschriften en richtlijnen

### NIST Richtlijnen

Het National Institute of Standards and Technology (NIST) geeft richtlijnen voor systeemconfiguratiebeheer. Met name bevat de publicatie [NIST SP 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf) een sectie (CM-2) over basisconfiguraties, die relevant is voor het gebruik van DSC. De richtlijnen benadrukken het belang van het onderhouden, bewaken en controleren van wijzigingen in systeemconfiguraties. PowerShell DSC kan organisaties helpen aan deze richtlijnen te voldoen door een consistente en geautomatiseerde manier te bieden om systeemconfiguraties te beheren.

### Federale wet van 2014 tot modernisering van de informatiebeveiliging (FISMA) {#federal-information-security-management-act-fisma}

De [Federale wet van 2014 tot modernisering van de informatiebeveiliging (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act) verplicht federale instanties een informatiebeveiligingsprogramma voor de hele organisatie op te stellen, vast te leggen en uit te voeren. Gebruik PowerShell DSC om goedgekeurde systeeminstellingen toe te passen als onderdeel van het configuratiebeheer.
______

## Conclusie

PowerShell Desired State Configuration (DSC) is een krachtig en flexibel hulpmiddel voor het automatiseren van de inzet en het beheer van systeemconfiguraties. Door aanbevolen werkwijzen te volgen en overheidsvoorschriften na te leven, zorgt u ervoor dat de systemen van uw organisatie in de gewenste staat blijven en aan de geldende voorschriften voldoen. Vergeet niet gebruik te maken van de bronnen in dit artikel om uw kennis van PowerShell DSC te vergroten en uw configuratiebeheerprocessen te verbeteren.
______

## Referenties

- [Officiële documentatie van PowerShell Desired State Configuration (DSC)](https://learn.microsoft.com/en-us/powershell/dsc/getting-started/wingettingstarted?view=dsc-1.1)
- [NIST SP 800-53 - Security and Privacy Controls for Federal Information Systems and Organizations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
- [Federale wet van 2014 tot modernisering van de informatiebeveiliging (FISMA)](https://www.cisa.gov/topics/cyber-threats-and-advisories/federal-information-security-modernization-act)
- [Pester - testframework voor PowerShell](https://github.com/pester/Pester)
- [Een beginnersgids voor versleuteling ter bescherming van gegevens](https://simeononsecurity.com/articles/a-beginners-guide-to-using-encryption-for-data-protection/)
- [Aanbevolen werkwijzen voor het installeren van beveiligingspatches op Windows](https://simeononsecurity.com/articles/best-practices-for-installing-security-patches-on-windows/)




