---
title: "GPResult: Ontbrekend Windows-groepsbeleid opsporen"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Spoor ontbrekende of geweigerde GPO's op met GPResult en controleer welk GPO een instelling bepaalt."
genre: ["Windows-beheer", "Active Directory"]
tags: ["GPResult", "Groepsbeleid", "Probleemoplossing"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "In elkaar grijpende tandwielen op een donkere achtergrond."
coverCaption: ""
---

Waarom geldt een Windows-instelling niet voor de beoogde gebruiker of computer? **GPResult** toont de **resulterende set beleidsregels (RSoP)** voor een specifiek account of apparaat. Het HTML-rapport laat zien of een groepsbeleidsobject (GPO) ontbreekt, is geweigerd of is toegepast terwijl een ander GPO voorrang heeft voor de instelling.

- **Waar je de opdracht uitvoert.** Gebruik de opdrachtprompt op het betrokken apparaat met Windows 11 of Windows Server. Het apparaat moet lid zijn van een Active Directory-domein.
- **Wat je nodig hebt.** Zorg dat je weet welk GPO en welke instelling je verwacht. Gebruik voor gebruikersbeleid de sessie van de betrokken gebruiker en voor computerbeleid een opdrachtprompt met verhoogde rechten.
- **Tijd en moeilijkheidsgraad.** Reken op ongeveer 5 tot 10 minuten om het eerste rapport te maken en te lezen. Voor het lezen hoef je het domeinbeleid niet te wijzigen.

## Maak het rapport op de betrokken computer

Voer de eerste opdracht voor gebruikersbeleid uit in de sessie van de betrokken gebruiker. Voer de tweede opdracht voor computerbeleid op hetzelfde apparaat uit in een opdrachtprompt met verhoogde rechten.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Open het bestand in de tijdelijke map van het account dat de opdracht uitvoerde. Kies een nieuwe bestandsnaam als het bestand al bestaat en je het eerdere rapport wilt behouden. Controleer vóór het vergelijken van de resultaten de vermelde gebruiker of computer en het tijdstip van verwerking. Gebruik voor een tekstsamenvatting `gpresult /scope user /r` of `gpresult /scope computer /r` binnen hetzelfde bereik. De [opdrachtreferentie voor GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) vermeldt de rapportopties en platformspecifieke details.

Gebruik op Windows ARM64 `"%SystemRoot%\SysWOW64\gpresult.exe"` in plaats van `gpresult` met dezelfde argumenten. Als [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) `/h` weigert, gebruik dan het overzicht met `/r` en controleer het gebeurtenislogboek zoals hieronder beschreven.

## Lees het resultaat en kies wat je controleert

| Wat het rapport toont | Wat je vervolgens controleert |
| --- | --- |
| Het GPO staat bij geweigerd of uitgefilterd beleid | Lees de reden. Controleer het beveiligingsfilter, het WMI-filter of de status van het betreffende GPO-onderdeel. |
| Het GPO staat in geen van beide lijsten | Controleer de OU van het account, ingeschakelde koppelingen, overname en gebeurtenissen rond de verwerking van groepsbeleid. |
| Het GPO is toegepast, maar de instelling wijkt af | Zoek de instelling in het rapport en ga na welk GPO die levert. Vergelijk de voorrang in de console Groepsbeleidsbeheer (GPMC). |

**Voorbeeld.** Ana meldt zich aan op `PC-01` en verwacht dat `Pilot-User` de opdracht Uitvoeren uit het startmenu verwijdert. Haar gebruikersrapport laat zien dat het beveiligingsfilter `Pilot-User` heeft geweigerd. Controleer het lidmaatschap van de beoogde testgroep en de GPO-machtigingen **Lezen** en **Groepsbeleid toepassen** in GPMC. Meld je na een geautoriseerde correctie af en weer aan. Maak een nieuw rapport. Controleer of Windows het GPO toepast en of dit GPO de verwachte instelling levert. Dit voorbeeld laat zien wat je in het rapport hoort terug te vinden.

Controleer voor gebruikersbeleid ook of het [betrokken computeraccount leesmachtiging heeft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) om het GPO op te halen.

## Als GPResult de oorzaak niet verklaart

Open op de betrokken computer in Logboeken het groepsbeleidslogboek **Operationeel**. Koppel de gebeurtenissen met de **ActivityID** aan de laatste mislukte verwerking. Volg [Microsofts handleiding voor het oplossen van groepsbeleidsproblemen](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) om die gebeurtenissen te volgen. Houd de rapporten binnen je organisatie. Ze kunnen accountnamen, apparaatnamen en beleidsinstellingen bevatten.

Wijst het rapport op het verkeerde account of de verkeerde koppeling? Lees dan eerst [hoe Windows-GPO's op gebruikers en computers worden toegepast](/articles/what-are-gpos-group-policy-objects/) voordat je het bereik wijzigt.
