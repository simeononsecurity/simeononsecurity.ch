---
title: "CompTIA Network+ N10-009: ARP, NDP en IPv6-adresconflicten"
date: 2023-07-10
toc: true
draft: false
description: "Vergelijk DHCP- en statische ARP-koppelingen. Controleer IPv6-herstel via de pakketopname en interfacestatus."
genre:
- Technologie
- Netwerken
- Protocollen
- Network+ Certificering
- Probleemoplossing
- Netwerkbeveiliging
- IPv4
- IPv6
- Netwerkcommunicatie
- Adresresolutie
tags:
- ARP
- Address Resolution Protocol
- Neighbor Discovery Protocol
- NDP
- IP-adres
- MAC-adres
- netwerkcommunicatie
- probleemoplossing
- netwerkoptimalisatie
- netwerkbeveiliging
- IPv4
- IPv6
- netwerkprotocollen
- adresresolutie
- netwerkbeheerders
- CompTIA Network+ certificering
- netwerkapparaten
- ARP-cache
- ARP-spoofing
- NDP-berichten
- Router Advertisement
- Neighbor Solicitation
- Neighbor Advertisement
- Router Solicitation
- netwerkverkeersanalyse
- firmware-updates
- netwerkprestaties
- netwerkconnectiviteit
- IP-adressen naar MAC-adressen vertalen
- Uitleg van het Neighbor Discovery Protocol
- Probleemoplossing van ARP- en NDP-problemen
- Netwerkcommunicatieprotocollen
- Netwerkprestaties optimaliseren
- Netwerkbeveiliging verbeteren
- IPv6-netwerkconfiguratie
- ARP-cache wissen
- ARP-spoofing detecteren
- Netwerkverkeer analyseren
cover: /img/cover/A_symbolic_illustration_depicting_the_seamless.webp
coverAlt: Een symbolische illustratie die de naadloze verbinding tussen ARP- en NDP-protocollen weergeeft.
coverCaption: 'Ontgrendel de Kracht van ARP en NDP: Betrouwbare Netwerkcommunicatie Bouwen.'
lastmod: 2027-01-01
---

{{< section-alias "klik-hier-om-terug-te-keren-naar-de-network-plus-cursuspagina" >}}

[Klik hier om terug te keren naar de Network Plus cursuspagina](/network-plus-start)

## Inleiding

In computernetwerken spelen het Address Resolution Protocol (ARP) en het Neighbor Discovery Protocol (NDP) een cruciale rol bij het vertalen van IP-adressen naar MAC-adressen en het beheren van netwerkcommunicatie. Het begrijpen van deze protocollen is essentieel voor netwerkbeheerders en personen die het CompTIA Network+ certificeringsexamen nastreven. Dit artikel biedt een uitgebreid overzicht van ARP en NDP, hun functionaliteiten en veelvoorkomende probleemoplossingstechnieken.

### Hoe ARP adressen omzet {#hoe-arp-werkt-begrip-van-het-address-resolution-protocol}

Het **Address Resolution Protocol (ARP)** speelt een essentiële rol in lokale netwerkcommunicatie, doordat het apparaten in staat stelt het MAC-adres te bepalen dat hoort bij een specifiek IP-adres. Laten we onderzoeken hoe ARP werkt en waarom het belangrijk is voor netwerkconnectiviteit.

#### Adresresolutieproces

Wanneer een apparaat gegevens moet verzenden naar een ander apparaat op het lokale netwerk, controleert het eerst zijn **ARP-cache** om het MAC-adres te vinden dat overeenkomt met het bestemmings-IP-adres. Als het MAC-adres niet in de cache staat, start het apparaat een **ARP-verzoek**.

Het ARP-verzoekpakket bevat het IP-adres van de bedoelde bestemming. Dit pakket wordt uitgezonden naar alle apparaten op het netwerk, met het verzoek om het MAC-adres dat hoort bij het opgegeven IP-adres.

Wanneer het apparaat met het gevraagde IP-adres het ARP-verzoek ontvangt, reageert het met een **ARP-antwoord**. Dit antwoordpakket bevat het MAC-adres van het reagerende apparaat. Het oorspronkelijke apparaat werkt vervolgens zijn ARP-cache bij met het nieuw verkregen MAC-adres.

#### Vermeldingen in de ARP-cache van een host {#arp-cache}

De ARP-cache, ook wel ARP-tabel genoemd, is een lokale database die op een apparaat wordt opgeslagen. Het houdt een overzicht bij van IP-naar-MAC-adreskoppelingen die zijn ontdekt via ARP-verzoeken en -antwoorden. De ARP-cache helpt de netwerkprestaties te optimaliseren door het aantal ARP-verzoeken te verminderen.

Echter, vermeldingen in de ARP-cache hebben een beperkte levensduur en kunnen ongeldig worden als het bijbehorende apparaat zijn MAC-adres wijzigt of onbereikbaar wordt. Regelmatige ARP-verzoeken en updates zorgen ervoor dat de cache actueel blijft.

#### Vervalste ARP-koppelingen {#arp-spoofing}

**ARP-spoofing** is een kwaadaardige techniek die aanvallers gebruiken om ARP-tabellen te manipuleren en netwerkverkeer te onderscheppen. Bij ARP-spoofing sturen aanvallers valse ARP-antwoorden met hun eigen MAC-adres, waardoor apparaten hun MAC-adres koppelen aan een specifiek IP-adres.

Door netwerkverkeer om te leiden naar hun eigen apparaten, kunnen aanvallers meeluisteren of de communicatie wijzigen. Dit kan leiden tot diverse beveiligingsrisico's, waaronder datadiefstal en ongeautoriseerde toegang.

Gebruik **Dynamic ARP Inspection (DAI)** om IPv4-MAC-koppelingen op gecontroleerde switchpoorten te verifiëren. Een **lijst met toegestane MAC-adressen** bepaalt welke adressen zijn toegestaan. De koppelingscontrole toetst ook het opgegeven IPv4-adres.

Voor meer gedetailleerde informatie en voorbeelden kunt u de [Address Resolution Protocol (ARP) documentatie](https://www.rfc-editor.org/rfc/rfc826) raadplegen die wordt aangeboden door de Internet Engineering Task Force (IETF).

Het begrijpen van hoe ARP werkt is essentieel voor netwerkbeheerders en engineers, zodat zij netwerkconnectiviteitsproblemen kunnen oplossen en passende beveiligingsmaatregelen kunnen implementeren.

## Uitleg van NDP in IPv6-netwerken

In IPv6-netwerken wordt het Neighbor Discovery Protocol (NDP) gebruikt om functies uit te voeren die vergelijkbaar zijn met ARP in IPv4-netwerken. NDP verzorgt adresresolutie, routerontdekking, detectie van onbereikbare buren en duplicaatadresdetectie in IPv6-netwerken.

### Hoe NDP werkt {#hoe-arp-werkt-begrip-van-de-functies-van-ndp}

Het Neighbor Discovery Protocol (NDP) is een cruciaal onderdeel van IPv6-netwerken en vervult functies die vergelijkbaar zijn met het Address Resolution Protocol (ARP) in IPv4-netwerken. In dit artikel duiken we in de werking van NDP en zijn belangrijkste functies, met duidelijke uitleg en voorbeelden.

#### Adresresolutie

De eerste functie van NDP is adresresolutie, waarbij IPv6-adressen worden vertaald naar hun overeenkomstige link-layer adressen (bijvoorbeeld MAC-adressen) op het lokale netwerk. Dit proces is essentieel zodat apparaten binnen het netwerk met elkaar kunnen communiceren. Net als ARP in IPv4 stelt NDP apparaten in staat het MAC-adres te vinden dat hoort bij een specifiek IPv6-adres.

#### Routerontdekking

NDP maakt het mogelijk routers op het netwerk te ontdekken, zodat apparaten de IPv6-adressen en routeringsmogelijkheden van deze routers kunnen verkrijgen. Door routers te ontdekken kunnen apparaten IPv6-verkeer effectief routeren en zorgen voor correcte connectiviteit. Routers spelen een cruciale rol bij het doorsturen van pakketten tussen netwerken, en NDP helpt bij het identificeren en communiceren met deze routers.

#### Detectie van onbereikbare buren (NUD)

Detectie van onbereikbare buren (NUD) controleert tijdens IPv6-verkeer of de volgende hop nog bereikbaar is. Voortgang in een hoger protocol of een aangevraagde aankondiging van de buur bevestigt de bereikbaarheid. Zonder bevestiging stuurt de zender unicast-verzoeken naar de buur. Na mislukte pogingen hoort de vermelding uit de buurcache te verdwijnen. Bij een volgend pakket kan de host de volgende hop opnieuw kiezen, eventueel via een andere geschikte standaardrouter. [RFC 4861, paragraaf 7.3.3](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Controleer de buur vóór de route.** PC-A heeft een geldige IPv6-standaardroute en de gatewayvermelding is `STALE`. De vorige bevestiging is verlopen. Stuur een testpakket en kijk naar voortgang in hogere lagen of naar verzoeken en antwoorden. Controleer bij uitblijvende antwoorden eerst de verbinding en de toegestane standaardrouters voordat je routes wijzigt.

#### Detectie van Dubbele Adressen (DAD)

Om adresconflicten te voorkomen, gebruikt NDP Detectie van Dubbele Adressen (DAD). Voordat een IPv6-adres aan een apparaat wordt toegewezen, controleert DAD of het adres al in gebruik is op het netwerk. Het apparaat stuurt een Neighbor Solicitation-bericht om te controleren op dubbele adressen. Als er een conflict wordt gedetecteerd, moet het apparaat een ander IPv6-adres kiezen om uniciteit te waarborgen en netwerkstoringen te voorkomen.

Deze functies dragen gezamenlijk bij aan de soepele werking van IPv6-netwerken, waarbij efficiënte communicatie en correcte routering worden gegarandeerd. Het begrijpen van hoe NDP werkt en het belang ervan in netwerkprotocollen is cruciaal voor netwerkbeheerders en -ingenieurs.

Voor meer gedetailleerde informatie en voorbeelden kunt u verwijzen naar de [Specificatie voor IPv6-buurdetectie](https://www.rfc-editor.org/rfc/rfc4861) die wordt aangeboden door de Internet Engineering Task Force (IETF).

### NDP-berichten en SLAAC {#hoe-arp-werkt-begrip-van-ndp-berichten-en-slaac}

Om te begrijpen hoe het Address Resolution Protocol (ARP) werkt in IPv4-netwerken, is het belangrijk om de functies van het Neighbor Discovery Protocol (NDP) in IPv6-netwerken te onderzoeken. NDP gebruikt verschillende berichttypen om zijn functies uit te voeren en zorgt zo voor efficiënte netwerkcommunicatie. Laten we dieper ingaan op de details van NDP-berichten en hun betekenis.

#### NDP-berichten

NDP maakt gebruik van verschillende berichttypen om zijn functies te vervullen:

- **Neighbor Solicitation (NS):** Wanneer een apparaat het link-laagadres van een buur wil vinden, stuurt het een NS-bericht als verzoek. Dit bericht vraagt de buur om zijn link-laagadres te verstrekken.

- **Neighbor Advertisement (NA):** Als antwoord op een NS-bericht stuurt een apparaat een NA-bericht, dat zijn link-laagadres bevat. Het NA-bericht helpt bij het adresresolutieproces, waardoor apparaten met elkaar kunnen communiceren.

- **Router Solicitation (RS):** Om routers op het netwerk te ontdekken, stuurt een apparaat een RS-bericht. Dit bericht helpt bij het identificeren van de aanwezigheid van routers en maakt verdere communicatie met hen mogelijk.

- **Router Advertisement (RA):** Routers sturen periodiek RA-berichten om hun aanwezigheid aan te kondigen en netwerkconfiguratie-informatie te verstrekken. Deze berichten zijn cruciaal voor apparaten om noodzakelijke details over het netwerk te verkrijgen, zoals netwerkprefixen en andere configuratieparameters.

#### NDP en stateloze adresautoconfiguratie (SLAAC) {#ndp-en-stateless-address-autoconfiguration-slaac}

NDP speelt een essentiële rol in het Stateless Address Autoconfiguration (SLAAC)-proces in IPv6-netwerken. SLAAC stelt apparaten in staat om hun eigen IPv6-adressen te genereren op basis van netwerkprefixinformatie die wordt verkregen uit Router Advertisement-berichten. Door gebruik te maken van NDP's Router Advertisement-berichten kunnen apparaten hun netwerkinterfaces automatisch configureren met geschikte IPv6-adressen.

Voor diepgaandere informatie over het Neighbor Discovery Protocol en de rol ervan in IPv6-netwerken kunt u verwijzen naar de [Specificatie voor IPv6-buurdetectie](https://www.rfc-editor.org/rfc/rfc4861) die wordt aangeboden door de Internet Engineering Task Force (IETF).

Het begrijpen van de mechanismen van NDP en de relatie ervan met ARP in IPv4-netwerken is essentieel voor netwerkbeheerders en -ingenieurs, zodat zij efficiënte en veilige netwerkcommunicatie kunnen waarborgen.

## Problemen met ARP en NDP oplossen

Bij het werken met **ARP** en **NDP** kunnen netwerkbeheerders verschillende problemen tegenkomen die de netwerkconnectiviteit kunnen beïnvloeden. Hier zijn enkele veelvoorkomende technieken voor probleemoplossing:

1. **De ARP-cache wissen:** Als er onjuiste of verouderde vermeldingen in de ARP-cache staan, kan het wissen ervan verbindingsproblemen oplossen. Dit kan worden gedaan met het `arp`-commando op [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) of het `arp -d`-commando op [Linux](https://man7.org/linux/man-pages/man8/arp.8.html).

2. **Controleren van ARP-tabelvermeldingen:** Beheerders moeten controleren of de MAC-adresvermeldingen in de ARP-tabel overeenkomen met de juiste IP-adressen. Verkeerde vermeldingen kunnen handmatig worden gecorrigeerd met het `arp`-commando.

3. **Detecteren van ARP-spoofing:** Om ARP-spoofing te detecteren, kunnen netwerkbeheerders tools gebruiken zoals **Arpwatch** of **Wireshark** om ARP-verkeer te monitoren en eventuele inconsistenties of onverwachte wijzigingen in MAC-adreskoppelingen te identificeren.

4. **Oplossen van NDP-configuratieproblemen:** In IPv6-netwerken, als apparaten niet de juiste netwerkconfiguratie-informatie uit Router Advertisement-berichten ontvangen, moeten beheerders de NDP-instellingen van de router controleren en zorgen voor een correcte routeradvertentie-interval en configuratieparameters.

5. **Analyseren van netwerkverkeer:** Bij het oplossen van ARP- en NDP-problemen kan het analyseren van netwerkverkeer met behulp van packet capture-tools zoals **Wireshark** waardevolle inzichten bieden in de communicatie tussen apparaten. Dit kan helpen bij het identificeren van afwijkingen of fouten in ARP- of NDP-berichten.

6. **Firmware-updates voor netwerkapparaten:** Het up-to-date houden van netwerkapparaten met de nieuwste firmware kan helpen bekende problemen of kwetsbaarheden met betrekking tot ARP en NDP aan te pakken. Controleer de website van de fabrikant voor firmware-updates en volg het aanbevolen upgradeproces.

Onthoud dat het oplossen van netwerkproblemen een systematische aanpak vereist, inclusief het verzamelen van informatie, het isoleren van het probleem en het toepassen van passende oplossingen op basis van de analyse van het probleem.

Voor meer informatie over het oplossen van ARP- en NDP-problemen kunt u de documentatie en bronnen raadplegen die worden aangeboden door het betreffende besturingssysteem of de fabrikanten van netwerkapparatuur.

## Controleer buurcache en netwerkbeveiliging

Controleer interface, VLAN, prefix en gateway vóór de cache. Schrijf de status en het MAC-adres op voordat je een vermelding verwijdert.

Windows

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Volg deze diagnosevolgorde voordat je de cache wist:

1. Controleer de interface, VLAN, het IP-adres, de prefix en de standaardgateway.
2. Controleer de status van de cachevermelding. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE` duiden verschillende fasen van buurresolutie aan.
3. Leg verkeer vast op de getroffen verbinding. Zoek naar een onbeantwoord ARP-verzoek, een onverwacht antwoord of IPv6-routeraankondigingen van een onbevoegde router.
4. Vergelijk het waargenomen MAC-adres met de doorstuurtabel van de switch en de verwachte apparaatinventaris.
5. Leg de verouderde vermelding vast voordat je die wist en herhaal daarna de test. Als je de cache eerst wist, verdwijnt het bewijs.

`REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE`

Vergelijk het MAC-adres met de inventaris en de tabel van de switch. Zoek bij mislukte resolutie op de verbinding naar een verzoek zonder antwoord.

DAI controleert ARP aan de hand van geldige bindingen [Cisco-handleiding voor dynamische ARP-inspectie](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf). RA Guard filtert routeraankondigingen volgens poortrol en ondersteuning. Test de maatregelen afzonderlijk. [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html) [RFC 826](https://www.rfc-editor.org/rfc/rfc826) definieert IPv4-adresresolutie. Lees de beveiligingsaspecten in [Buurdetectie in RFC 4861](https://www.rfc-editor.org/rfc/rfc4861). Geslaagde controles bewijzen op zichzelf niet dat het apparaat vertrouwd is.

## Conclusie: Begrip van ARP en NDP in Netwerkcommunicatie

Samenvattend spelen het **Address Resolution Protocol (ARP)** en het **Neighbor Discovery Protocol (NDP)** cruciale rollen in netwerkcommunicatie en adresresolutie. Door te begrijpen hoe ARP werkt, kunt u netwerkconnectiviteit oplossen en optimaliseren.

ARP is verantwoordelijk voor het vertalen van IP-adressen naar MAC-adressen op lokale netwerken. Het werkt door **ARP-aanvraag- en antwoordpakketten** te verzenden om **het MAC-adres te verkrijgen dat hoort bij een specifiek IP-adres**. De **ARP-cache**, of **ARP-tabel**, slaat deze koppelingen op om de **netwerkprestaties te optimaliseren**.

Op dezelfde manier **vervult NDP vergelijkbare functies in IPv6-netwerken**. Het vertaalt IPv6-adressen naar link-laagadressen en faciliteert routerontdekking, detectie van onbereikbare buren en detectie van dubbele adressen.

Door beveiligingsmaatregelen te implementeren zoals ARP-inspectie en MAC-adresfiltering, kunt u de risico's van ARP-spoofing verminderen, een kwaadaardige techniek die wordt gebruikt om netwerkverkeer te onderscheppen.

Het begrijpen van deze protocollen is essentieel voor netwerkbeheerders en personen die zich voorbereiden op netwerkcertificeringsexamens. Door de kennis uit dit artikel toe te passen, kunt u effectief veelvoorkomende netwerkproblemen oplossen en zorgen voor optimale prestaties en beveiliging.

Voor meer gedetailleerde informatie en voorbeelden kunt u verwijzen naar de [Address Resolution Protocol (ARP) documentatie](https://www.rfc-editor.org/rfc/rfc826) die wordt aangeboden door de Internet Engineering Task Force (IETF) en de [IPv6 Neighbor Discovery Protocol](https://www.rfc-editor.org/rfc/rfc4861) specificatie.

## Referenties

- [Address Resolution Protocol (ARP)](https://www.rfc-editor.org/rfc/rfc826)
- [Neighbor Discovery voor IP Versie 6 (IPv6)](https://www.rfc-editor.org/rfc/rfc4861)
- [Stateloze automatische configuratie van IPv6-adressen](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [CompTIA Network+ Certificeringsexamen](https://www.comptia.org/certifications/network)
- [Actuele examendoelen voor CompTIA Network+ N10-009, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Volgende stappen {#next-steps}

Lees vervolgens [Draadloze standaarden en technieken](/network-plus/network-plus-course-wireless-standards-technologies/) en keer terug naar de [Network+-cursus](/network-plus-start/).

## Doorlopend practicum, stap 08: ARP en NDP

Open de [gedeelde topologie](/network-plus-start/#opbouwend-n10-009-lab) in een geïsoleerde kopie van de simulator. Sla `08-before` op.

**Doel en taken.** Maak de betrokken caches leeg. Leg ARP-verzoeken en antwoorden vast, ook router- en buurverzoeken, aankondigingen en DAD. Noteer de buurstatussen. Beschrijf DHCP-snooping als voorwaarde voor DAI en documenteer de poortrollen en beperkingen van RA Guard.

### Verwacht bewijs

Bewaar de uitvoer van de buurcache en de pakketopname vóór de storing en na het herstel. Vergelijk de interface en de IP- en MAC-adressen uit de cachevermelding met het vastgelegde antwoord. Als de simulator een gebeurtenis overslaat, leg je het verwachte gedrag apart vast van je waarnemingen.

### Controleer ARP-bewijs voor DHCP en vaste adressen {#compare-dai-binding-evidence}

Op een Catalyst-VLAN met `DAI` sturen twee apparaten ARP via geïnspecteerde toegangspoorten. De IPv4- en MAC-adressen van de laptop komen overeen met de registratie uit DHCP-snooping. De printer met een vast adres heeft geen DHCP-koppeling of toepasselijke ARP-`ACL`. Het verslag laat zien dat de laptop de controle doorstaat en de switch het ARP-pakket van de printer verwerpt.

Vergelijk de printer met de goedgekeurde inventaris en de statische koppeling in de toegepaste ARP-`ACL`. Controleer na een goedgekeurde wijziging beide apparaten opnieuw en bevestig dat een afwijkend adres nog steeds wordt geweigerd. Noteer de bron van de koppeling en het oordeel bij elke controle. [Cisco-handleiding voor dynamische ARP-inspectie](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Storing en herstel

Ken een dubbel IPv6-adres toe. Bewaar DAD-bewijs, verwijder het dubbele adres en ruim verouderde cachevermeldingen op. Controleer het herstel.

### Controleer een IPv6-adresconflict met twee registraties {#verify-ipv6-address-conflict}

Gebruik de meegeleverde registraties. Het adres van de host is aanvankelijk voorlopig. In de pakketopname staat vervolgens een Neighbor Advertisement van een tweede host voor hetzelfde doeladres. De eerste host meldt een dubbel adres en gebruikt het adres niet.

De herstelregistratie laat zien dat de host zijn goedgekeurde adres gebruikt nadat de detectie van dubbele adressen (DAD) is voltooid. Een ping vanaf dat adres naar een ander apparaat in hetzelfde VLAN slaagt. Een pakketopname zonder antwoord bewijst op zichzelf geen herstel. Noteer het overeenkomende doeladres, de uitkomst voor het lokale adres en de hertest in hetzelfde VLAN. [DAD-procedure in sectie 5.4 van RFC 4862](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Inleveren en slaagcriterium

Lever **`08-arp-ndp-capture.md`** in met doel, betrokken apparatuur, risico, terugdraaiplan, bewijs voor, tijdens en na de storing en bevestiging van opruimen.

**Geslaagd:** Onderscheid adresresolutie, bereikbaarheid van buren, routerdetectie en routeselectie.

[Vorige stap (Engels)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Volgende stap](/network-plus/network-plus-course-wireless-standards-technologies/)

### Herhaalbare procedure

Filter ARP en ICMPv6 op de lijn PC-A–SW1 in **simulatiemodus**. Voer `arp -d` en `ping 10.10.10.1` uit op PC-A. Leg het broadcastverzoek en unicastantwoord vast. Controleer `show ipv6 neighbors` op R1. Stel `2001:db8:10::10/64` in op PC-A en `2001:db8:10::1/64` op R1. Als DAD ontbreekt in de simulator, noteer dan apart de verwachte reeks: bron `::`, solicited-node-multicast, buurverzoek en geen buuraankondiging voor een vrij adres.

### Examenbronnen

- [Examendoelen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Geldende N10-009-examendoelen, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
