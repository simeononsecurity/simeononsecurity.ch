---
title: "Waarom je RTK-rover in float blijft"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Onderzoek een RTK-rover in float met de correctieleeftijd, ontvangen RTCM-berichten en de oplossingsstatus van de UM980."
genre: ["Satellietnavigatie"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "GNSS-probleemoplossing"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Illustratie van een GNSS-rover, een referentiestation en de correctiestroom tussen beide."
coverCaption: ""
---

Gisteren kreeg een landmeetploeg met de UM980 **RTK Fixed** op een bekend controlepunt. Vandaag blijft de rover daar met dezelfde correctiedienst in **RTK Float**. De client is verbonden. Moet de ploeg het correctiepad onderzoeken of de antenne verplaatsen?

**Begin bij de rover en zet drie registraties op één tijdlijn.** Vergelijk ontvangen berichten, de door de ontvanger gemelde leeftijd van gebruikte correcties en de oplossingsstatus. Stoppen de frames vóór de terugval, volg dan het transport. Komen compatibele waarnemingen aan en gebruikt de rover actuele correcties, controleer dan signaalvolging en de referentiebron. De ploeg is fictief. De simulatie laat zien hoe je de gegevens leest voordat je iets verandert.

## Waarom hetzelfde punt geen vaste oplossing meer geeft

**In float schat de ontvanger de ambiguïteiten van de draaggolffase.** Hij meet de fase zonder aanvankelijk het gehele aantal golflengtes tussen satelliet en antenne te kennen. De float-oplossing schat reële waarden. Fixed bepaalt gehele waarden. Continue waarneming, gemeenschappelijke metingen en de geometrie van bruikbare satellieten spelen mee. Op dezelfde plek veranderen de geometrie en ontvangst van dag tot dag. [RTK-grondslagen van ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Verbinding, correctiegebruik en ambiguïteitsoplossing zijn aparte controles.** De sessie blijft soms open terwijl de bridge niets meer doorstuurt. Een intact frame kan verouderd zijn. De ontvanger kan recente correcties gebruiken en toch meer continue fasemetingen nodig hebben. Het aantal satellieten vertelt niet welke satellieten en frequenties gemeenschappelijk zijn. Vergelijk alle drie registraties.

## Volg één waarneming van de basis naar de rover

**RTCM is het formaat. NTRIP is een manier om de gegevens te vervoeren.** De basis of netwerkdienst levert een stroom aan de caster. De client kiest een koppelpunt en stuurt bytes naar de correctie-ingang. Een radioverbinding kan rechtstreeks RTCM afleveren zonder caster of koppelpunt. Controleer eerst wat de rover bereikt. [NTRIP-overzicht van BKG](https://igs.bkg.bund.de/ntrip/about)

Controleer of het koppelpunt een **virtueel referentiestation (VRS)** levert. Een VRS heeft de roverpositie nodig, gewoonlijk via actuele NMEA GGA-berichten van de client. Bevestig de aflevering als de aanbieder ze vereist. Met deze uitgaande kopie kiest of maakt de dienst de referentie. In de lokale GGA lees je ook de oplossingskwaliteit. Controleer bij directe radioverbinding de basisuitgang en lokale route. [Unicore-instructies voor verbinding en GGA](https://en.unicore.com/faq/)

**Observeer de ingang vóór je de opstelling verandert.** Registreer passief aan de ontvanger, of leg precies vast welke bytes de bridge doorstuurt en vermeld het meetpunt. Controleer ingangspoort, seriële instellingen en bedrading apart. Een casterlog bewijst geen levering. Een bridgelog bewijst geen acceptatie door de ontvanger.

Gebruik een **RTCM 3-decoder met controlesomcontrole per frame**. Registreer aankomsttijd en geldig berichttype, en indien aanwezig het stations-ID en waarnemingstijdstip.

| Ontvangen gegevens | Wat je controleert |
| --- | --- |
| **Referentiecoördinaten** | `1005` geeft de coördinaten van de referentieantenne. `1006` bevat ook de hoogte. Wacht het verwachte interval voor minder frequente berichten af. |
| **Fasewaarnemingen** | Multisignaalberichten (MSM) groeperen metingen per constellatie. `1074` is GPS MSM4 en `1094` Galileo MSM4. Controleer of compatibele metingen van gemeenschappelijke signalen regelmatig aankomen. |
| **Geldige frames met herhaalde waarnemingstijden** | De computer noteert de aankomsttijd. Controleer in de gegevens of waarnemingstijden oplopen of vertraagde data worden aangeleverd. |

**Begin met de geconfigureerde berichtset.** Controleer de door de aanbieder verwachte formaten en signalen. Vergelijk stations-ID’s van coördinaten en waarnemingen voor dezelfde referentie. Noteer veranderingen van station of coördinaten na een nieuwe verbinding en vergelijk met het verwachte VRS- of dienstgedrag. Zie bijlage 2 van de [N4-commandoreferentie van Unicore, revisie 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf), en de [RTCM-interfacebeschrijving van u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf) voor het onderscheid tussen framecontrole en daadwerkelijk gebruik.

## Zet de ontvangeruitvoer naast de invoerregistratie

**Gebruik één computerklok.** Geef frames en uitvoer bij ontvangst een tijdstempel. Gebruik één verzamelprogramma of synchroniseer de logs. Onderscheid waarnemingstijd, aankomsttijd en gemelde correctieleeftijd. Vergelijk bij cadanscontrole tijden uit dezelfde berichtfamilie. Voor absolute vertraging moet je de klokken en tijdschalen meenemen.

Noteer **firmware, stroom, poortinstellingen en antenneopstelling**. Gebruik bestaande uitvoer of vraag ontbrekende logs op via de terminal. Noteer oude uitvoerinstellingen voor herstel.

**Leg de seriële route vast.** UPrecise toont berichten in het gegevensvenster en ontvangt correcties met de RTCM-functie. Als programma’s een poort niet kunnen delen, houd het bij één programma per poort of gebruik een afzonderlijke logpoort. Behoud de opgeslagen configuratie. [UPrecise-instructies van Unicore](https://en.unicore.com/faq/)

1. **Oplossingskwaliteit.** `GPGGA 1` vraagt GGA met 1 Hz aan op de huidige poort. De opdracht begint met GP en de voorbeelduitvoer met `$GNGGA`. Herken het GGA-type met iedere toegestane prefix. Splits bij komma’s en behoud lege velden. `qual` is de zesde waarde na de kop, of item 7 als de kop meetelt. `4` is Fixed, `5` Float en `1` zelfstandige positionering.
2. **Gemelde leeftijd.** `BESTNAVA 1` vraagt het ASCII-log `BESTNAV` aan op 1 Hz. Na het scheidingsteken (`;`) is positie-`diff_age` de twaalfde kommagescheiden waarde, direct na stations-ID. In de handleiding is het item 13 met de kop meegeteld. Lees het eerste leeftijdsveld, dat losstaat van snelheid. Nul op de positie betekent dat geen differentiële correctie in gebruik is. Zie secties 7.2.3 en 7.5.22.

**Vergelijk de drie registraties per uitvoermoment.** Noteer of sinds de vorige uitvoer een geldig waarnemingsframe is aangekomen. Bewaar de frametijden. Vergelijk een waarneming die na de uitvoer komt met de volgende uitvoer. Zo plaats je korte onderbrekingen bij de juiste status.

## Oefen een onderbreking met stilstaande antenne

Zet de antenne stil onder vrije hemel en gebruik een bron met een stabiele vaste oplossing. Blijft de huidige stroom in **Float**, gebruik dan een beproefde bron. Voer de proef uit terwijl geen werk afhangt van de ontvangerpositie.

1. **Leg de referentie vast.** Neem een stabiel interval met GGA-kwaliteit `4`, terugkerende waarnemingen en de gebruikelijke leeftijd op. Wacht ook het verwachte interval van referentieberichten af.
2. **Onderbreek alleen de correcties.** Pauzeer client of bridge en markeer de laatste geldige waarneming. Houd ontvanger en registratie aan en laat antenne en basis staan. Stel vooraf een veilige maximale pauzeduur in. Hervat bij die limiet en noteer het als de kwaliteit op `4` blijft.
3. **Herstel dezelfde actuele stroom.** Verwijder verouderde frames uit de wachtrij. Markeer de eerste actuele waarneming en de eerste blijvende terugkeer naar `4`, indien die optreedt. Herhaal met dezelfde opstelling. De rover kan via Float of direct naar Fixed teruggaan, in Float blijven of niet van status veranderen.

**Softwaresimulatie.** De invoer bestaat uit synthetische gebeurtenissen met RTCM-typen zonder echte frames, UM980-invoer of veldopname. De simulator toont `1005` en `1074` op seconde 0 en 9, alleen `1074` op de andere actieve seconden en niets van seconde 4 tot en met 8. Elke waarneming komt 0.4 seconde na haar waarnemingstijd aan.

Het model schakelt bij 3 seconden naar **Float** en bij 5 naar **zelfstandige positionering**. Drie opeenvolgende waarnemingen na hervatting herstellen **Fixed**. Dit zijn simulatorinstellingen. Bij de UM980 bepalen firmware, instellingen en omstandigheden de overgangen. Sectie 4.44 beschrijft een instelbare maximale leeftijd van RTK-gegevens. Controleer ondersteuning voor de geïnstalleerde versie, noteer de beschikbare instelling en laat die staan tijdens de proef.

| Tijd (s) | Gebeurtenissen per RTCM-type | Leeftijd (s) | GGA-kwaliteit |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Geen | 3.4 | `5` |
| 8 | Geen | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

Op seconde 6 duiden de ontbrekende frames en stijgende leeftijd op **geen nieuwe correcties**. Nul op seconde 8 betekent dat het model geen correctie gebruikt. Op seconde 9 daalt de leeftijd maar blijft de oplossing in Float. Alleen GGA-kwaliteit laat het verschil tussen uitval en herstel niet zien.

## Kies een wijziging en controleer het resultaat

**Bij de fictieve ploeg blijft de client verbonden.** De bridge ontvangt frames met geldige controlesommen en oplopende waarnemingstijden. De UM980-ingang krijgt geen waarnemingen, de leeftijd stijgt en GGA blijft Float. Het team ontdekt dat de bridge na herverbinden een andere seriële poort gebruikt. Het kiest de bedoelde poort. Bij de rover lopen de waarnemingstijden weer op, keert de gemelde leeftijd terug naar het beproefde bereik en blijft de GGA-kwaliteit op `4`. De antenne blijft staan.

- **Geen nieuwe geldige frames.** Vergelijk bridge-ingang en -uitgang met de roveringang. Zijn de waarnemingen actueel bij de bridge, controleer dan poort, baudrate en bedrading. Zo niet, bekijk dan client, caster en koppelpunt of de radioverbinding. Controleer vereiste live GGA bij VRS.
- **Frames komen aan, maar de leeftijd blijft hoog of is nul zonder vaste oplossing.** Controleer waarnemingstijden, ID, referentiecoördinaten, berichtondersteuning en gemeenschappelijke signalen. Probeer een bekend geschikt koppelpunt met dezelfde antenne en instellingen. Wijzig één ding tegelijk.
- **Er worden actuele correcties gebruikt, maar Float blijft.** Vergelijk gemeenschappelijke satellieten en signalen. Test onder vrije hemel uit de buurt van reflectoren. Controleer antenne, kabel, banden, dekking en afstand tot de fysieke basis. Atmosferische effecten zijn bij grotere afstand minder gelijk. Reflecties kunnen de fase ook bij de basis verstoren. [RTK-fouten volgens ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Sluit af op het bekende punt.** Ga na één wijziging terug en controleer de drie registraties opnieuw. Vergelijk met de bekende positie in het projectreferentiestelsel. Controleer antennehoogte en tolerantie. Herhaal belangrijk werk na onafhankelijke initialisatie op een geschikt moment. Fixed geeft een gehele oplossing aan. Het punt geeft aan of de positie bruikbaar is. In het fictieve werk zijn de grenzen 3 cm horizontaal en 5 cm verticaal. Na nieuwe initialisatie blijft de GGA-kwaliteit opnieuw op `4` en voldoet de vergelijking op het controlepunt aan beide grenzen. Noteer de juiste poort, terugkeer van actuele waarnemingen en de vergelijking op het punt. [NOAA NGS-veldrichtlijnen voor GNSS met één basis](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Komt de onderbreking van jouw basis, controleer de correctie-uitgang en casterverbinding met de [handleiding voor het ESP32- en UM980-basisstation (Engels)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/).
