---
title: "Het USB-C-dock laadt de laptop op, maar de monitor blijft zwart"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Controleer opladen, USB-gegevens en beeld afzonderlijk als je USB-C-dock de laptop oplaadt en de monitor zwart blijft."
genre: ["Computerhardware"]
tags: ["USB-C", "Dockingstations", "Externe monitoren", "DisplayPort Alt Mode"]
cover: "/img/cover/usb-c-dock-monitor-not-working.webp"
coverAlt: "Illustratie van een laptop aangesloten op een USB-C-dock en een zwarte externe monitor"
coverCaption: ""
---

Maya sluit haar Windows-laptop met een vervangende kabel aan op het USB-C-dock met eigen voeding. De batterij geeft aan dat de laptop oplaadt. Het toetsenbord werkt. De HDMI-monitor meldt **Geen signaal**. De stekker past en de kabel vervult twee functies. Is het dock dan kapot? Begin met de originele kabel van het dock. Komt het beeld terug met het origineel, verdwijnt het met de vervanger en keert het terug met het origineel, dan volgt de storing in deze opstelling de vervangende kabel.

Maya’s bureau is een fictief voorbeeld. De ingevulde tabel komt uit een offline softwaremodel. Doorloop dezelfde stappen om problemen met kabel, monitor, poort en weergavemodus te onderscheiden.

## Controleer het signaalpad vóór de kabelwissel

Maya laat één monitor aangesloten. Ze zoekt de gebruikte USB-C-poort van de laptop, de hostpoort van het dock, de HDMI-uitgang van het dock en de HDMI 1-ingang op de monitor. De laptophandleiding vermeldt **DisplayPort Alt Mode** voor die poort. Volgens de handleiding van het dock gebruikt de HDMI-uitgang native DisplayPort via USB-C. De voeding van het dock blijft aangesloten.

Het signaalpad is **USB-C-videopoort op de laptop → kabel naar het dock → HDMI-uitgang van het dock → HDMI-kabel → HDMI 1-ingang van de monitor**. Alleen de kabel naar de laptop verandert. Een tweede USB-C-poort op het dock is mogelijk bedoeld voor accessoires of voeding. Een tweede poort op de laptop kan andere functies hebben. Zoek de juiste poorten op in de handleidingen. Microsoft noemt zowel de alternatieve modus van de poort als de kabelmogelijkheden bij een beperkte beeldverbinding. [Microsoft-hulp bij USB-C-problemen](https://support.microsoft.com/en-us/windows/fix-usb-c-problems-in-windows-f4e0e529-74f5-cdae-3194-43743f30eed2)

Voordat Maya de kabel verdenkt, kiest ze HDMI 1. Ze sluit tijdelijk een werkende HDMI-bron aan met dezelfde HDMI-kabel en ingang en controleert of het beeld stabiel blijft. Blijft het scherm zwart, dan probeert ze een andere HDMI-kabel of ingang. Beeld van de onafhankelijke bron bevestigt dat dit deel werkt voor de geteste modus. De omzetting in het dock en de verbinding met de laptop blijven mogelijke oorzaken. [Microsoft-controles voor één monitor](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows)

## Controleer drie functies op dezelfde aansluiting

Maya test afzonderlijk omdat één stekker drie mechanismen samenbrengt. **USB Power Delivery (USB PD)** bepaalt wat het dock aanbiedt en de laptop vraagt. Het batterijpictogram geeft alleen aan of de laptop op dat moment oplaadt. Maya haalt de aparte oplader los en begint onder de ingestelde laadlimiet. Het toetsenbord controleert eenvoudige USB-communicatie. Werkende toetsaanslagen bewijzen geen SuperSpeed-verbinding.

Beeld vereist in deze opstelling DisplayPort Alt Mode. Die modus voert native video over snelle signaallijnen die ontbreken in een kabel voor alleen opladen en USB 2.0-gegevens. Het wattage op de kabel bewijst niets over die lijnen. [USB-IF-overzicht van Power Delivery](https://www.usb.org/usb-charger-pd) · [VESA-vragen over DisplayPort via USB-C](https://www.displayport.org/faq/) · [USB-IF-specificatie voor Type-C-kabels en -stekkers, versie 2.5](https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24)

In de handleiding controleert Maya of het dock een USB 2.0-verbinding met de laptop ondersteunt. Dan merkt ze de kabels:

- **A:** De volledig bedrade originele kabel van het dock die bij de eerste proef een beeld geeft.
- **B:** De vervanger die volgens de specificatie alleen USB 2.0-gegevens en opladen ondersteunt.

1. **Begin met A.** Laat één monitor aangesloten. Druk op **Windows + P** en kies **Uitbreiden**. Is de monitor beschikbaar, kies dan een modus die dock en monitor ondersteunen, bijvoorbeeld 1920 × 1080 bij 60 Hz. Controleer het beeld. Geeft A nooit beeld, ga dan naar de foutscenario’s hieronder.
2. **Noteer drie resultaten.** Bekijk de laadindicator. Typ een regel in een teksteditor met het bedrade toetsenbord aan het dock. Verplaats een venster naar de externe monitor en controleer het beeld.
3. **Vervang alleen de kabel naar de laptop.** Wissel A voor B zonder de HDMI-kabel of monitoringang te veranderen. Herhaal de drie controles. Sluit A opnieuw aan voor een derde ronde. Wijzigt Windows de projectiemodus, kies dan opnieuw **Uitbreiden** en noteer de wijziging.

## Lees het A/B/A-resultaat

**Softwaresimulatie.** Het dock biedt in het model 65 W. De laptop meldt opladen vanaf 45 W. A heeft een limiet van 100 W, USB-gegevens en DisplayPort-signaallijnen. Voor B geldt 60 W en USB 2.0-gegevens zonder DisplayPort-lijnen. Het beschikbare vermogen is de laagste waarde van aanbod en kabellimiet. De drie controles geven 65 W, 60 W en 65 W. Dat zijn vermogensgrenzen in het model. De proef liep alleen in software, zonder laptop, dock of monitor aan te sluiten.

| Kabel naar laptop | Laadt op | USB-gegevens | Beeld |
| --- | --- | --- | --- |
| A, origineel | Ja | Toetsaanslagen komen door | Beeld |
| B, USB 2.0 | Ja | Toetsaanslagen komen door | Geen signaal |
| A, opnieuw aangesloten | Ja | Toetsaanslagen komen door | Beeld |

**Controleproef.** Bij een limiet van 15 W voor B verandert de laadstatus in Nee. Het toetsenbord werkt nog en de monitor krijgt nog steeds geen signaal. Alleen het beschikbare vermogen verandert. Noteer in een echte opstelling de laadstatus bij laag vermogen apart. Onderhandeling tussen apparaten, accutoestand en gebruik beïnvloeden die status.

De laatste ronde met A telt. De eerste is een referentie. Zodra B het beeld verliest terwijl het toetsenbord werkt, wijst de proef naar het videopad. De laatste A herstelt het beeld zonder andere hardwarewissel. De vervanger is ongeschikt voor dit videopad. De USB 2.0-specificatie verklaart waarom. Geeft een onbekende kabel dezelfde uitkomst, controleer dan de specificatie en staat om een kabel zonder video-ondersteuning van een defect te onderscheiden.

Mislukt de laatste A, herstel dan een stabiele referentie voordat je B aanwijst. Sluit A opnieuw aan, bevestig ingang en projectiemodus en herhaal de eerste proef. Werkt ook het toetsenbord niet met B, controleer dan USB 2.0-ondersteuning aan de hostkant van het dock en herhaal de toetsenbordtest met A. Volgen beide storingen B, dan wijst de wissel de falende verbinding aan. Voor ontbrekende DisplayPort-lijnen als verklaring heb je de specificaties van kabel en dock nodig.

## Volg het pad van je resultaat

### A geeft nooit beeld

Herhaal de proef met een onafhankelijke HDMI-bron. Werkt die, sluit het dock dan aan met A en bevestig de gebruikte poorten. Open **Instellingen → Systeem → Beeldscherm → Meerdere beeldschermen → Detecteren**. Staat de monitor in de lijst, kies dan **Uitbreiden** en een ondersteunde referentiemodus. Ontbreekt de monitor, probeer dan rechtstreeks een werkende video-uitgang van de laptop of gebruik een tweede computer die de vereiste videomodus ondersteunt. Verander één onderdeel per poging. Werkte de opstelling eerder, volg dan na de hardwarecontroles de aanwijzingen van de fabrikant voor het dock en de grafische software. [Microsoft-stappen voor detectie van een beeldscherm](https://support.microsoft.com/en-us/windows/how-to-use-multiple-monitors-in-windows-329c6962-5a4d-b481-7baa-bec9671f728a)

Controleer de eisen van het dock vóór je software wijzigt. Maya’s dock gebruikt **native DisplayPort Alt Mode**. Een **DisplayLink**-uitgang stuurt grafische gegevens over USB en vereist compatibele software. Zoek het stuurprogramma en de ondersteunde systemen voor je model op. Sommige docks gebruiken verschillende videopaden per poort. Een **Thunderbolt- of USB4**-dock kan beeldgegevens tunnelen. Controleer de combinatie van poort, kabel en dock, inclusief een gedocumenteerde terugvaloptie op een gewone USB-C-poort. Stel vast welke uitgang je test om A/B/A goed te duiden. [DisplayLink-graphics van Synaptics](https://www.synaptics.com/products/displaylink-graphics) · [USB-IF-uitleg over USB4](https://www.usb.org/usb4) · [Intel-uitleg over Thunderbolt 4](https://www.intel.com/content/www/us/en/architecture-and-technology/thunderbolt/thunderbolt-4-vs-usb-c.html)

### Beeld werkt in de referentiemodus maar valt uit in de gewenste modus

Houd de werkende kabel en één scherm aangesloten. Verander resolutie en verversingsfrequentie één voor één. Kies eerst de juiste monitor onder **Instellingen → Systeem → Beeldscherm → Geavanceerd beeldscherm**. Keer terug naar de laatste stabiele instelling als het beeld wegvalt of een optie ontbreekt. Controleer de grenzen van het dock voor de videomodus en HDMI-uitgang, daarna de monitoringang en de kabelspecificatie.

De certificering Premium High Speed HDMI dekt bijvoorbeeld functies zoals 4K bij 60 Hz. Controleer voor 4K bij 120 Hz elk deel van het signaalpad, ook of het HDMI-traject een Ultra High Speed HDMI-kabel vereist. Werkt de keten op 1080p en valt die pas bij hogere instellingen uit, controleer dan de capaciteit en stabiliteit van de verbinding. [Microsoft-stappen voor de verversingsfrequentie](https://support.microsoft.com/en-us/windows/change-the-refresh-rate-on-your-monitor-in-windows-c8ea729e-0678-015c-c415-f806f04aae5a) · [HDMI-kabelcertificering](https://www.hdmi.org/spec/premiumcable) · [Ultra High Speed HDMI-kabel](https://www.hdmi.org/spec21sub/ultrahighspeedcable)

## Controleer de oplossing vóór je accessoires toevoegt

Maya houdt kabel A. Voor een reservekabel zoekt ze expliciete video-ondersteuning en het vermogen dat de laptop en het dock vereisen. Ze controleert of Windows de monitor weergeeft, verplaatst een venster naar het scherm op de gewenste resolutie en frequentie en herhaalt de proef na opnieuw aansluiten. Daarna voegt ze accessoires één voor één toe. Het A/B/A-resultaat vertelt haar welke kabel ze voor beeld moet vervangen en helpt als het probleem terugkomt.

[Lees over de verschillen tussen USB-standaarden en USB-poorten](/articles/usb-standards-and-ports_-a-users-guide/).
