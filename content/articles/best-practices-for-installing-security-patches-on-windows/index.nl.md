---
title: "Cumulatieve beveiligingsupdates installeren in Windows"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Leer cumulatieve beveiligingsupdates in Windows installeren en volg praktische stappen om je systeem tegen cyberaanvallen te beschermen."
tags: ["Windows", "beveiligingsupdates", "cyberbeveiliging", "systeembeveiliging", "Microsoft", "cumulatieve updates", "patchbeheer", "gegevensback-up", "Spectre Meltdown", "versleuteling", "systeemkwetsbaarheden", "systeemupdates", "patchimplementatie", "niet-productieomgevingen", "systeemconfiguratie", "IT-beveiliging", "patchbeheersysteem", "kwetsbaarheidsscans", "releaseopmerkingen", "systeemonderhoud"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Een technicus met een diverse achtergrond zit aan een bureau. Op de desktopmonitor staat een Windows-updatescherm en er liggen technische gadgets omheen. Blauwe en groene accenten verlichten de donkere omgeving."
coverCaption: ""
---

**Cumulatieve beveiligingsupdates installeren in Windows**

Microsoft publiceert **cumulatieve beveiligingsupdates** om kwetsbaarheden in Windows te verhelpen. Kies het pakket voor jouw Windows-versie en processorarchitectuur. Het bevat eerdere correcties voor die onderhoudsbasis en de nieuwe correcties.

## Waarom cumulatieve beveiligingsupdates belangrijk zijn

**Cumulatieve beveiligingsupdates** zijn belangrijk om je Windows-systeem te beveiligen. Ze verhelpen kwetsbaarheden en beveiligingslekken die aanvallers kunnen misbruiken. Als je deze updates niet installeert, kunnen ernstige beveiligingsproblemen en datalekken ontstaan.

## Cumulatieve beveiligingsupdates begrijpen

Een **cumulatieve update** bespaart je de afzonderlijke installatie van alle eerdere maandelijkse patches. Vanaf Windows 11 24H2 vereist installatie vanuit de Microsoft Update Catalog nog steeds de voorafgaande controlepuntupdates die bij de doelupdate staan vermeld. Raadpleeg [Microsofts handleiding voor controlepuntupdates](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates).

______

## Cumulatieve beveiligingsupdates installeren

Een **cumulatieve beveiligingsupdate** installeren in Windows bestaat uit een paar eenvoudige stappen:

1. **Zoek naar updates:** open **Instellingen > Windows Update** in Windows 11 of zoek vanuit Start naar Windows Update. Kies **Naar updates zoeken**. Volg op een beheerde computer het updateschema van je organisatie.

2. **Download en installeer:** gebruik Windows Update als het beschikbaar is. Dat regelt de vereiste controlepunten automatisch. Kies bij handmatige installatie uit de catalogus de juiste architectuur en pas de vereiste controlepunten in volgorde toe vóór de doelupdate.

3. **Opnieuw opstarten:** Start de computer na de installatie opnieuw op om de updates toe te passen. Doe dit ook als Windows niet om een herstart vraagt, want sommige updates werken pas na een herstart.

4. **Controleer de geïnstalleerde update:** Open in Windows 11 **Instellingen > Windows Update > Updategeschiedenis** en zoek het KB-nummer. Zoek via Start naar **`winver`** en vergelijk de actieve build met de vermelding voor jouw Windows-versie in [Microsofts releasegeschiedenis van Windows 11](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). Het menupad staat bij de [veelgestelde vragen over Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq).

**Praktijkvoorbeeld.** [KB5066835](https://support.microsoft.com/help/5066835) hoort bij build **26100.6899** op Windows 11 24H2 en **26200.6899** op 25H2. Als er een nieuwere cumulatieve update is geïnstalleerd, zoek je het bijbehorende KB-nummer en buildnummer op in dezelfde tabel. Loopt het apparaat nog achter op de doelbuild voor zijn versie, noteer dan de geïnstalleerde build, de beoogde KB en eventuele fouten in de updategeschiedenis voordat je het opnieuw probeert.

**Lees de releaseopmerkingen** voor functies en instellingen die een extra stap vereisen. Raadpleeg [Microsofts richtlijn voor Windows-clients](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) voor de toepasselijke registerinstellingen tegen Spectre en Meltdown en de gevolgen voor de prestaties.

Met deze stappen houd je Windows bijgewerkt met de nieuwste beveiligingspatches en bescherm je het systeem tegen cyberdreigingen.

______

## Aanbevolen werkwijzen voor cumulatieve beveiligingsupdates

Volg deze aanbevolen werkwijzen om **cumulatieve beveiligingsupdates** correct te installeren.

### Patchinformatie lezen

Lees de **releaseopmerkingen** zorgvuldig voordat je een **cumulatieve beveiligingsupdate** installeert. Ze bevatten belangrijke informatie over de patch, zoals bekende problemen, systeemvereisten en voorwaarden. Zo controleer je of de patch met je systeem werkt en voorkom je problemen tijdens de installatie.

De **Windows 10-update van maart 2021** [KB5000802](https://support.microsoft.com/help/5000802) veroorzaakte bijvoorbeeld crashes bij afdrukken vanuit bepaalde apps naar bepaalde printers op versies 2004 en 20H2. De lijst met bekende problemen beschrijft het defect en de herstelupdate van Microsoft.

**Sommige patches vereisen na de installatie extra configuratie of gewijzigde instellingen.** De releaseopmerkingen bij elke update bevatten hierover informatie. Volg de instructies zorgvuldig om de patch goed te installeren en configureren.

Kortom, het lezen van de releaseopmerkingen is een belangrijke stap voordat je een cumulatieve beveiligingsupdate installeert. Zo voorkom je mogelijke problemen en kun je de update correct installeren.```

### Cumulatieve patches

Controleer het **updatekanaal** voordat je een handmatige installatie voorbereidt. Windows Update of WSUS regelt de controlepunten. Open in de Microsoft Update Catalog het downloadvenster van de doelupdate en stel de voorafgaande controlepuntupdates vast voordat je het offlinepakket samenstelt.

**Controleer wel de releaseopmerkingen van elke patch om na te gaan of alle eerdere patches zijn opgenomen.** Dat is meestal zo, maar er zijn uitzonderingen. Een patch die na de vorige cumulatieve update is uitgebracht, zit mogelijk niet in de nieuwste update en moet dan afzonderlijk worden geïnstalleerd.

**Controleer configuratiewijzigingen afzonderlijk.** In de laatste releaseopmerkingen kunnen oudere instellingen ontbreken die je omgeving nog nodig heeft, zoals registerinstellingen voor specifieke maatregelen tegen Spectre en Meltdown. Raadpleeg de oorspronkelijke instructies voor de functies die je gebruikt.

Cumulatieve patches bevatten doorgaans alle eerdere beveiligingsupdates en patches. Controleer toch de releaseopmerkingen om zeker te weten dat je systeem goed is beschermd.

### Aanvullende vereisten

Controleer **aanvullende vereisten** vóór de uitrol. De instellingen tegen Spectre en Meltdown hangen af van de kwetsbaarheid en systeemconfiguratie. Test de gevolgen voor de prestaties op een representatief apparaat.

**Lees de releaseopmerkingen en volg eventuele aanvullende vereisten om problemen te voorkomen.** Het kan nodig zijn nieuwe instellingen toe te passen of bestaande configuratie te wijzigen. Zorg dat je begrijpt hoe je systeem werkt voordat je dit doet.

Als je weet welke aanvullende vereisten gelden voor een **cumulatieve beveiligingsupdate**, kun je je systeem blijven beveiligen. Neem de tijd om de releaseopmerkingen en vereisten te controleren.

### Maak een back-up van je gegevens

Het is verstandig om een back-up te maken voordat je updates of patches installeert, vooral bij **cumulatieve beveiligingsupdates**. Deze updates kunnen een grote invloed hebben op je systeem. Als er tijdens de installatie iets misgaat, kun je de gegevens via een back-up herstellen.

Je kunt gegevens opslaan op een externe schijf, in een cloudservice zoals Dropbox of Google Drive, of met back-upsoftware zoals Acronis of EaseUS. Welke methode je ook kiest, maak een volledige back-up van je systeem en gegevens en bewaar die op een veilige plek.

Maak naast een back-up ook een herstelpunt voordat je de patch installeert. Een herstelpunt is een momentopname van de systeemconfiguratie en instellingen. Bij problemen kun je daarmee teruggaan naar een eerdere toestand.

Met een back-up en herstelpunt vóór de installatie van een **cumulatieve beveiligingsupdate** bescherm je je systeem en gegevens als er iets misgaat.

### Installeer patches regelmatig

Installeer regelmatig **cumulatieve beveiligingsupdates** om je systeem te beveiligen. Deze patches verhelpen nieuwe kwetsbaarheden en beveiligingsproblemen.

Microsoft bracht in 2021 bijvoorbeeld verschillende patches uit voor de kwetsbaarheid PrintNightmare. Hiermee konden aanvallers op afstand de controle over het systeem van een slachtoffer overnemen. De Microsoft-patch beschermde tegen dit type aanval.

Door patches snel te installeren, houd je je systeem up-to-date met de nieuwste beveiligingsmaatregelen. Dit helpt aanvallen te voorkomen en zorgt ervoor dat je systeem goed blijft werken.

### Test in een niet-productieomgeving

Test **cumulatieve beveiligingsupdates** eerst in een niet-productieomgeving voordat je ze in productie installeert. Zo kun je problemen opsporen die door de patch kunnen ontstaan.

Stel dat je een webapplicatie in een productieomgeving hebt. Test een nieuwe beveiligingspatch eerst in een niet-productieomgeving om te controleren of er geen compatibiliteits- of prestatieproblemen ontstaan.

Door in een niet-productieomgeving te testen, kun je problemen oplossen voordat ze je live applicatie raken. Zo verklein je het risico op uitval of gegevensverlies door een niet-geteste patch.

Testen in een niet-productieomgeving helpt voorkomen dat een patch de productieomgeving nadelig beïnvloedt.

### Gebruik een patchbeheersysteem

Een **patchbeheersysteem** is een geautomatiseerd hulpmiddel voor het beheren en implementeren van **cumulatieve beveiligingsupdates** op meerdere systemen. Het automatiseert de patchimplementatie en vermindert de tijd en moeite die nodig zijn om systemen bij te werken.

Gebruik **Microsoft Configuration Manager** (voorheen SCCM) om updates vanuit één console uit te rollen. Stel een software-updatepunt in en synchroniseer het. Laat de clients daarna scannen en hun status melden. Controleer in de pilotverzameling welke updates zijn geïnstalleerd en of scans mislukten voordat je de uitrol uitbreidt.

Een patchbeheersysteem biedt onder andere:

- **Automatische patchimplementatie:** automatiseert de uitrol en vermindert de tijd en moeite die nodig zijn om systemen bij te werken.
- **Centraal beheer:** biedt één console om patches op meerdere systemen te volgen en uit te rollen.
- **Rapportage en naleving:** helpt vaststellen of systemen bijgewerkt zijn en aan beveiligingsbeleid voldoen.

Een patchbeheersysteem vereenvoudigt het implementatieproces en helpt systemen bij te werken. Zo verklein je het risico op beveiligingsincidenten en uitval.```

______

## Conclusie

Het installeren van **cumulatieve beveiligingsupdates** in Windows is essentieel om je systeem te beveiligen. Volg de stappen en aanbevolen werkwijzen uit dit artikel om updates correct te installeren en je systeem actueel te houden. Maak altijd een back-up voordat je updates installeert en test patches regelmatig in een niet-productieomgeving voordat je ze in productie uitrolt. Zo verklein je het risico op cyberaanvallen en blijft je systeem veilig.

## Bronnen:

[1] Microsoft. (2021, 12 januari). Security Update Guide. Opgehaald op 22 maart 2023 via https://msrc.microsoft.com/update-guide/

[2] Microsoft. Introductie tot software-updates in Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Opgehaald op 22 maart 2023 via https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Opgehaald op 22 maart 2023 via https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10 februari). Guide to Enterprise Patch Management Technologies. Opgehaald op 22 maart 2023 via https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Opgehaald op 22 maart 2023 via https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
