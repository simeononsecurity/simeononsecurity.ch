---
title: "Orbic RC400L-privacylab met Rayhunter, DagShell en RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Richt een privacylab met een Orbic RC400L in en test de lokale dashboards van Rayhunter, DagShell en RayScout."
genre: ["Draadloze beveiliging", "Privacy", "Netwerkdiagnostiek"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "privacylab"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Redactionele illustratie van een compacte hotspot tussen drie afzonderlijke dashboardpanelen."
coverCaption: ""
---

Een Orbic RC400L combineert drie functies in een LTE-hotspot op zakformaat. **EFF Rayhunter** signaleert ongebruikelijke mobiele signalering. **DagShell** toont de interfaces, routes en verbindingsstatus van de hotspot. **RayScout** voegt waarnemingen van wifi en de dienende zendmast toe en vat Rayhunter-waarschuwingen samen. Op een privépentestbank helpen de drie weergaven je eigen apparatuur te documenteren en te begrijpen welke laag een bevinding opleverde.

Begin met een voorbereid toestel of bestaande bevoegde toegang. Controleer één dienst tegelijk en noteer wat na een herstart werkt. De beheerder van RayScout documenteert gelijktijdig gebruik met Rayhunter en optioneel DagShell. De beschreven drievoudige opstelling is getoetst aan de documentatie en broncode van de projecten. Prestaties en stabiliteit op één toestel moeten nog op hardware worden getest. [RayScout v1.0.1-documentatie](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Drie tools en drie lokale dashboards

Maak verbinding met het eigen privénetwerk van de Orbic en voer het volledige adres in, inclusief schema en poort. De adressen hieronder gaan uit van de standaardgateway van de hotspot en de standaardpoort van elke dienst.

| Tool | Dashboard | Gebruik |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Start of bekijk een mobiele opname, inspecteer heuristieken en download een opname. |
| DagShell | `https://192.168.1.1:8443/` | Controleer uptime, hotspotinterfaces, routes en actieve verbindingen. |
| RayScout | `http://192.168.1.1:8090` | Bekijk wifi- en zendmastwaarnemingen, Rayhunter-status en exporteer een lokale sessie. |

Rayhunter en RayScout leveren hun dashboards via HTTP. DagShell gebruikt HTTPS met een lokaal certificaat. Een browserwaarschuwing betekent dat de browser het certificaat niet vertrouwt. Controleer het certificaat of de ondertekenende CA in je provisioningregistratie voordat je het dashboard vertrouwt. Houd beheerinterfaces op een privébeheerverbinding. [EFF-documentatie over de webinterface](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Toegang tot het DagShell-dashboard](https://github.com/dagnazty/DagShell#accessing) · [Toegang tot het RayScout-dashboard](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Start één dienst tegelijk

1. **Begin met Rayhunter.** Controleer of het hardwarelabel RC400L vermeldt. Plaats een compatibele simkaart voor mobiele monitoring. Volgens EFF is een betaald abonnement niet nodig voor Rayhunter. Gewoon hotspotinternetgebruik valt onder afzonderlijke eisen van de provider. Open Rayhunter en controleer of er een opname met een aannemelijk tijdstip staat. Bewaar een kleine baseline-opname. [Veelgestelde vragen over EFF Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Verizon-ondersteuning voor Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Controleer DagShell op een voorbereid of al beheerd toestel.** Open het HTTPS-dashboard, controleer de uptime en vergelijk de IP- en routeringsweergaven met de bekende configuratie van je testbank. Raadpleeg de provisioningnotities voor de geïnstalleerde build en het certificaat. Beperk de oefening tot alleen-lezen diagnostiek. [DagShell-projectdocumentatie](https://dagnazty.github.io/DagShell/) · [Handleiding voor DagShell en Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#aanvullende-mogelijkheden)
3. **Voeg RayScout toe via bestaande bevoegde USB-beheerstoegang.** Volg de [installatiehandleiding voor RayScout](/articles/install-rayscout-orbic-rc400l/) voor de ARMv7-hub en een dashboard dat alleen via USB werkt. Die configuratie opent op `http://127.0.0.1:8090` op de aangesloten computer. Een gewone RayScout-dienst die aan wifi is gebonden gebruikt het adres uit de tabel. Lees [het RayScout-overzicht](/articles/rayscout-orbic-rc400l-rf-monitoring/) voordat je een Bluetooth-sensor of GPS-bron toevoegt.
4. **Herstart en herhaal de controles.** Controleer de standaardbeheerpagina, de Rayhunter-opname en de DagShell-status. Start RayScout handmatig opnieuw als je de USB-handleiding gebruikte. Een bereikbaar dashboard bewijst dat de webdienst reageert. Een nieuwer opnametijdstip, bijgewerkte netwerkstatus en verse waarnemingen testen de drie datapaden.

**Houd de installatiescope duidelijk.** De gedocumenteerde workflows van de projecten gebruiken bevoorrechte Orbic-toegangspaden. Een vooraf geconfigureerd toestel met Rayhunter en DagShell geeft je een uitgangspunt voor de eerste twee dashboards. De RayScout USB-procedure begint met bestaande administratieve USB-toegang. Start met de gesimuleerde demo als je toestel die toegang mist.

## Controleer de diensten met een kleine belasting

Gebruik je eigen accesspoint en een bekende netwerktopologie. Zoek in RayScout naar een recente waarneming van dat accesspoint. Controleer in DagShell de route en status van de hotspot. Noteer in Rayhunter de actieve opnametijd en eventuele benoemde heuristische waarschuwingen. Vergelijk de resultaten met je bekende configuratie en wijzig geen instellingen tijdens de test.

**Verschillende poorten isoleren de radio's niet.** RayScout bevraagt modem-AT-interfaces en leest Rayhunter via diens lokale HTTP-interface. Sommige modeminterfaces overlappen met DagShell. Stop de extra modempolling als resultaten stokken of inconsistent worden en controleer Rayhunter opnieuw op zichzelf. Vergelijk na elke wijziging en noteer versies en symptomen. [RayScout-mobiele collector](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [DagShell-apparaatconfiguratie](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Als alle drie dashboards uitvallen, open dan de standaardbeheerpagina van de Orbic op `http://192.168.1.1` en controleer wifi en gateway. Als er maar één uitvalt, controleer dan schema en poort en kijk vervolgens of de dienst actief is. [Standaardbeheerinstructies van Verizon](https://www.verizon.com/support/knowledge-base-232789/)

Gebruik de [compatibiliteits-FAQ voor Rayhunter-apparaten](/articles/how-to-flash-rayhunter-devices-complete-guide/#vragen-over-apparaten-en-compatibiliteit) om een hotspot te identificeren, de [gids voor probleemoplossing met Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) voor opnamefouten en de [beveiligingsanalyse voor Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) om bevindingen te interpreteren. Een waarschuwing is een aanwijzing om te onderzoeken. Een stille meting sluit surveillance niet uit. [EFF-bevindingen uit vroege implementaties](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Bestel zo nodig een voorbereide uitgangsopstelling

STS Collective biedt drie relevante bestelopties voor een Orbic. Kies RayScout wanneer een DagShell-optie beschikbaar is en bevestig vóór bestelling de firmwarekeuze, het hardwarelabel en de meegeleverde accessoires. Gebruik **SIMEONONSECURITY** voor maximaal 20% korting op in aanmerking komende artikelen.

- [Orbic RC400L voorbereid met Rayhunter en DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic met keuze uit conditie en firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Open-box Orbic RC400L met firmwareopties](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Bouw een uitgangsopstelling rond de eerste vraag die je wilt beantwoorden. Gebruik Rayhunter voor mobiele signalering, DagShell voor de configuratie van de hotspot en RayScout voor waarnemingen van draadloze netwerken in de omgeving. Bewaar opnamen en locatiegegevens lokaal totdat je hebt gecontroleerd wat ze bevatten.
