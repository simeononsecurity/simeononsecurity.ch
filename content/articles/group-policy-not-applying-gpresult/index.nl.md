---
title: "Wordt groepsbeleid niet toegepast? Vind de oorzaak met GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "GPResult toont ontbrekende GPO-koppelingen, weigeringen door beveiligingsfilters en welk GPO voorrang heeft."
genre: ["Windows-beheer", "Systeemproblemen oplossen"]
tags: ["Groepsbeleid", "GPResult", "Active Directory", "GPO-prioriteit"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Illustratie van een vergrootglas boven overlappende rapportbladen naast een werkstation"
coverCaption: ""
---

Je hebt in Active Directory een computerbeleid ingesteld, maar het werkstation gebruikt nog steeds de oude instelling. Waarom wordt het groepsbeleid niet toegepast? Voer GPResult uit op de getroffen computer en controleer drie zaken in deze volgorde. **Valt het GPO binnen het toepassingsbereik? Laat het beveiligingsfilter de computer toe? Welk GPO bepaalt de instelling?**

Na deze oefening heb je zes HTML-rapporten en een diagnoselogboek waarin elke wijziging aan het resultaat is gekoppeld. Lees de [uitleg over groepsbeleidsobjecten](/articles/what-are-gpos-group-policy-objects/) als je koppelingen en overname wilt opfrissen.

<!--more-->

## Bereid één test-OU voor en maak rapporten

Gebruik een Active Directory-domein buiten productie, één organisatie-eenheid (OU) met de naam `GPResult-Lab` en één werkstation met Windows 11 Pro of Enterprise (x64) dat lid is van het domein en `LAB-PC01` heet. Plaats het **computeraccount** rechtstreeks in de test-OU. Gebruik een account dat de test-GPO’s en hun koppelingen mag beheren. Zorg ook voor lokale beheerdersrechten op de client.

Maak in de console Groepsbeleidsbeheer (GPMC) twee niet-gekoppelde GPO’s met de namen `LAB-GP-Target` en `LAB-GP-Override`. Bewerk in beide **Computerconfiguratie > Beleid > Beheersjablonen > Systeem > Zeer gedetailleerde statusberichten weergeven**. Zet de instelling in het doel-GPO op **Ingeschakeld** en in het tweede GPO op **Uitgeschakeld**. Laat de computerconfiguratie ingeschakeld in beide GPO’s, behoud de standaardbeveiligingsfiltering en voeg geen WMI-filter toe. Controleer vóór aanvang bij Overname van groepsbeleid van de test-OU of er concurrerende GPO’s zijn. Microsoft documenteert de [instelling voor gedetailleerde statusberichten](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Voer op `LAB-PC01` de volgende opdrachten uit in een **Opdrachtprompt** met verhoogde rechten. Gebruik bij elke uitvoering een nieuwe lokale map. Sla een rapport pas op nadat het computerbeleid met succes is verwerkt. Voer de opdrachten één voor één uit. Stop als het aanmaken of openen van de map of het vernieuwen van het beleid mislukt.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Open het HTML-bestand en controleer de computernaam, het tijdstip van de laatste beleidsverwerking en de domeincontroller. Zoek in de computerresultaten eerst de naam van het GPO, daarna de beleidsinstelling en het bijbehorende **winnende GPO**. GPResult leest de laatst verwerkte resulterende beleidsset (RSoP). GPUpdate vraagt een nieuwe verwerkingscyclus aan. Raadpleeg de opdrachtdocumentatie van Microsoft voor [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) en [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Vergelijk drie rapportparen van vóór en na een wijziging

Deze **voorbeeldfragmenten uit rapporten** tonen de verwachte resultaten. Maak je eigen HTML-bestanden in Windows en neem de exacte meldingen uit je rapporten over in het diagnoselogboek.

### 1. Het GPO valt buiten het toepassingsbereik

Zolang geen van beide GPO’s gekoppeld is, hoort `LAB-GP-Target` in `01-scope-before.html` niet voor te komen in de lijst met toegepaste GPO’s of de lijst met geweigerde GPO’s. Controleer in GPMC of het doel-GPO nergens gekoppeld is aan `GPResult-Lab`, een toepasselijke bovenliggende container of een toepasselijke site. Koppel het doel-GPO aan de test-OU. Laat het tweede GPO ongekoppeld.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Rapport | Verwacht fragment |
|--------|------------------|
| **Vóór** | `LAB-GP-Target` ontbreekt |
| **Na** | `LAB-GP-Target` is toegepast. Het doel-GPO bepaalt de waarde **Ingeschakeld**. |

### 2. Het beveiligingsfilter blokkeert toepassing van het GPO

Laat het doel-GPO gekoppeld. Laat bij de machtigingen onder **Overdracht > Geavanceerd** de machtiging **Lezen** voor **Geverifieerde gebruikers** toegestaan. Schakel **Toestaan** uit voor **Groepsbeleid toepassen**. Laat het vakje Weigeren leeg en controleer of de testcomputer de machtiging om het groepsbeleid toe te passen nergens anders krijgt. Vernieuw het beleid en sla het rapport van vóór de wijziging op.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

Voeg `LAB-PC01` als computerobject toe onder **Bereik > Beveiligingsfiltering** van het doel-GPO. Controleer of de computer nu de machtigingen **Lezen** en **Groepsbeleid toepassen** heeft. Vernieuw het beleid en sla het rapport van na de wijziging op. Verschijnt de computer niet, selecteer dan **Objecttypen > Computers** in het selectievenster.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Rapport | Verwacht fragment |
|--------|------------------|
| **Vóór** | `LAB-GP-Target` staat als geweigerd vermeld vanwege beveiligingsfiltering |
| **Na** | `LAB-GP-Target` is toegepast. Het doel-GPO bepaalt de waarde **Ingeschakeld**. |

### 3. Een ander GPO bepaalt de instelling

Behoud de werkende machtigingen van het doel-GPO. Koppel `LAB-GP-Override` aan dezelfde OU en zet het op **positie 1 in de koppelingsvolgorde**. Binnen één OU heeft de koppeling met het laagste volgnummer doorgaans voorrang. Raadpleeg de [verwerkingsregels voor groepsbeleid](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) van Microsoft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

Verplaats `LAB-GP-Target` op het tabblad **Gekoppelde groepsbeleidsobjecten** van de OU naar positie 1 in de koppelingsvolgorde. Laat beide koppelingen ingeschakeld. Vernieuw het beleid en sla het rapport van na de wijziging op.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Rapport | Verwacht fragment |
|--------|------------------|
| **Vóór** | Beide GPO’s zijn toegepast. Het tweede GPO bepaalt de waarde **Uitgeschakeld**. |
| **Na** | Beide GPO’s zijn toegepast. Het doel-GPO bepaalt de waarde **Ingeschakeld**. |

## Bewaar het diagnoselogboek en herstel de testomgeving

Gebruik dit ingevulde voorbeeld als sjabloon. Voeg elk rapportpaar toe aan je ticket of bewaar het op een goedgekeurde opslaglocatie voor bewijsmateriaal. Neem **het verwerkingstijdstip en de domeincontroller uit elk rapport** over. Beperk de toegang tot de HTML-bestanden, omdat ze computers, accounts, groepen en beleidsinstellingen identificeren.

| Veld in het logboek | Voorbeeld uit de testomgeving |
|--------------|-------------|
| **Doel** | `LAB-PC01`, computerbereik, OU `GPResult-Lab` |
| **Verwachte instelling** | Zeer gedetailleerde statusberichten weergeven, **Ingeschakeld** |
| **Bereik** | `01-scope-before.html` / `01-scope-after.html`. Koppeling aan de OU toegevoegd. Het doel-GPO werd zichtbaar en werd toegepast. |
| **Beveiliging** | `02-security-before.html` / `02-security-after.html`. De testcomputer kreeg de machtigingen om het beleid te lezen en toe te passen. De weigering verdween. |
| **Voorrang** | `03-precedence-before.html` / `03-precedence-after.html`. Het doel-GPO ging naar positie 1 in de koppelingsvolgorde. Het doel-GPO bepaalt nu de instelling in plaats van het tweede GPO. |

Neem voor elk HTML-bestand deze velden over in het ticket.

```text
Rapportbestand:
Tijdstip van vastlegging en tijdzone:
Tijdstip van de laatste verwerking van het computerbeleid:
Domeincontroller:
GPO-status of reden voor weigering:
Winnende GPO en instellingswaarde:
```

Als het rapport verouderd blijft of de vernieuwing mislukt, open dan **Logboeken > Logboeken Toepassingen en services > Microsoft > Windows > GroupPolicy > Operationeel**. Zoek de mislukte cyclus op aan de hand van de **ActivityID**. Controleer daarna de vastgelegde fout en welke domeincontroller het beleid heeft verwerkt. Controleer na een wijziging of de client door domeinreplicatie de nieuwe status van het GPO en de koppeling ziet voordat je iets anders wijzigt. Verzamel bij een probleem met gebruikersbeleid de resultaten van de getroffen gebruiker met `gpresult /scope user /h user.html` in diens sessie. De [handleiding van Microsoft voor het oplossen van groepsbeleidsproblemen](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) beschrijft hoe je de gebeurtenissen aan elkaar koppelt.

Verwijder na afloop alleen de twee testkoppelingen, vernieuw het computerbeleid en maak een eindrapport. Controleer of beide test-GPO’s ontbreken en vergelijk de instelling met de oorspronkelijke waarde. Bewaar voor elke beslissing de rapporten van vóór en na de wijziging, zodat de volgende beheerder ziet wat er is gewijzigd en waarom.
