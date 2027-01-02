---
title: "CompTIA Network+ N10-009: OSI-pakkettracering en tunnelcontrole"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Volg pakketten door VLAN’s en virtuele netwerken. Controleer GRE-doorsturing en IPsec-beveiliging voor N10-009."
genre: ["Technologie", "Netwerken", "IT-infrastructuur", "Netwerkarchitectuur", "Informatica", "Datacommunicatie", "Informatie Technologie", "Netwerkbeveiliging", "Netwerkbeheer", "Internet"]
tags: ["netwerkbeginselen", "OSI-model", "netwerktopologieën", "netwerktypes", "gegevensinkapseling", "netwerklagen", "netwerktopologie", "stertopologie", "bustopologie", "ringtopologie", "hybride topologie", "peer-to-peer netwerk", "client-server-netwerk", "LAN", "MAN", "WAN", "WLAN", "PAN", "KAN", "SAN", "SDWAN", "MPLS", "mGRE", "vSwitch", "vNIC", "NFV", "hypervisor", "satellietverbindingen", "DSL", "kabelinternet", "huurlijn", "metro-optisch"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Een symbolische illustratie van onderling verbonden knooppunten die een netwerk vormen."
coverCaption: "De kracht van netwerkgrondbeginselen ontketenen."
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Terug naar de Network+-cursus](/network-plus-start)

Netwerkfundamenten spelen een cruciale rol in de onderling verbonden wereld van vandaag. Of je nu op het internet surft, e-mails verstuurt of video's streamt, al deze activiteiten zijn afhankelijk van een robuuste netwerkinfrastructuur. In dit artikel geven we een overzicht van **netwerkbeginselen**, te beginnen met het **OSI-model** en **inkapseling** concepten. We zullen ook verschillende **netwerk topologieën** en hun kenmerken onderzoeken.

## Overzicht van het OSI-model en inkapselingsconcepten

Het **OSI-model (onderlinge verbinding van open systemen)** is een conceptueel raamwerk dat de functies van een netwerk definieert in zeven verschillende lagen. Elke laag heeft specifieke verantwoordelijkheden en interageert met de lagen erboven en eronder. Inzicht in het OSI-model is essentieel om te begrijpen hoe gegevens over een netwerk worden verzonden en verwerkt.

### Lagen van het OSI-model {#osi-model-lagen}

{{< youtube id="G7aVKgGUe9c" >}}

1. **Laag 1 - Fysiek**: De fysieke laag behandelt de feitelijke overdracht en ontvangst van ruwe bitstromen over fysieke media zoals koperdraden, glasvezelkabels of draadloze verbindingen.

2. **Laag 2 - Gegevensverbinding**: De datalinklaag vervoert frames tussen rechtstreeks verbonden netwerkinterfaces. Ethernet-ontvangers gebruiken de framecontrolereeks om beschadigingen op te sporen en verwerpen frames die de controle niet doorstaan.

3. **Laag 3 - Netwerk**: De netwerklaag vergemakkelijkt de routering van gegevenspakketten van de bron naar de bestemming over meerdere netwerkknooppunten. Deze laag behandelt problemen met **netwerkcongestie**, **packetrouting** en **IP-adressering**.

4. **Laag 4 - Transport**: Transportprotocollen vervoeren gegevens tussen eindpunten van toepassingen. TCP levert betrouwbaar en in de juiste volgorde met ontvangstbevestigingen en hertransmissies. UDP verzendt datagrammen zonder aflevergarantie. Kies het transportgedrag dat je toepassing nodig heeft. Zie [de UDP-specificatie](https://www.rfc-editor.org/rfc/rfc768) (RFC 768).

5. **Laag 5 - Sessie**: De sessielaag zet communicatiesessies tussen applicaties op, onderhoudt ze en beëindigt ze. Het beheert **dialoogcontrole** en **synchronisatie** tussen apparaten.

6. **Laag 6 - Presentatie**: De presentatielaag richt zich op de **syntaxis** en **semantiek** van de informatie die wordt uitgewisseld tussen applicaties. Het behandelt **gegevenscodering**, **compressie** en **opmaak** voor de juiste interpretatie.

7. **Laag 7 - Toepassing**: De applicatielaag vertegenwoordigt de eigenlijke netwerktoepassingen en -diensten die door eindgebruikers worden gebruikt. Deze laag biedt diensten zoals **email**, **bestandsoverdracht**, **webbrowsing** en **toegang op afstand**.

### Gegevensinkapseling en -decapsulatie binnen de context van het OSI-model

{{< youtube id="_fPzeQ9PHhA" >}}

Gegevensinkapseling is het proces van het toevoegen van protocol-specifieke headers en trailers aan de payload op elke laag van het OSI-model. Door deze inkapseling kunnen de gegevens door het netwerk reizen en de beoogde bestemming bereiken. Omgekeerd bestaat decapsulatie uit het verwijderen van de toegevoegde headers en trailers op elke laag van het OSI-model om de originele payload eruit te halen.

Binnen de context van het OSI-model dragen de volgende elementen bij aan het inkapselen en inkapselen van gegevens:

- **Ethernet koptekst**: De Ethernet-kop bevat de MAC-adressen van bron en bestemming en een veld voor het type of de lengte. De framecontrolereeks staat in het sluitstuk van het frame.

- **Internet Protocol (IP)-header**: De IP-header bevat de IP-adressen van bron en bestemming, pakketidentificatie, time-to-live en andere essentiële parameters voor IP-gebaseerde communicatie.

- **TCP (Transmission Control Protocol)/User Datagram Protocol (UDP) Headers**: Beide koppen bevatten poortnummers en een veld voor de controlesom. TCP bevat een volgnummer. UDP bevat een lengteveld.

- **TCP-vlaggen**: TCP-flags geven specifieke controlefuncties en opties aan tijdens een TCP-sessie. Ze bevatten vlaggen voor het tot stand brengen van verbindingen, het bevestigen van gegevens, het beëindigen van verbindingen en meer.

- **Payload**: De payload zijn de gegevens die worden verzonden, zoals een webpagina, e-mailbericht of mediabestand.

- **Maximale transmissie-eenheid (MTU)**: MTU staat voor de maximale grootte van een gegevenspakket dat zonder fragmentatie over een netwerk kan worden verzonden.

## Netwerk topologieën en hun kenmerken onderzoeken

{{< youtube id="zbqrNg4C98U" >}}

Netwerktopologieën definiëren de fysieke of logische rangschikking van netwerkapparaten en de onderlinge verbindingen. Elke topologie heeft zijn eigen sterke en zwakke punten en het kiezen van de juiste topologie hangt af van verschillende factoren zoals schaalbaarheid, fouttolerantie en kosten.

### Mesh-topologie

In een **volledig vermaasde topologie** is elk apparaat verbonden met elk ander apparaat en vormt zo een volledig onderling verbonden netwerk. Deze redundantie biedt een hoge fouttolerantie maar kan duur en complex zijn om te implementeren. Mesh-topologieën worden vaak gebruikt in kritieke infrastructuur en krachtige computeromgevingen.

In een **gedeeltelijk vermaasd netwerk** hebben alleen bepaalde apparaatparen een directe verbinding. Teken de bestaande verbindingen om te bepalen welke storingen het ontwerp opvangt.

### Stertopologie met een centraal knooppunt {#sterhub-en-spaak-topologie}

In een **star topologie** zijn alle apparaten verbonden met een centrale hub of switch. De hub fungeert als centraal verbindingspunt en vergemakkelijkt de communicatie tussen apparaten. Deze topologie is eenvoudig te beheren en biedt gecentraliseerde controle, maar kan een enkelvoudig storingspunt creëren als de hub uitvalt.

### Bus topologie

In een **bustopologie** zijn alle apparaten verbonden met een enkele communicatielijn, een bus genaamd. Gegevens worden sequentieel over de bus verzonden en apparaten ontvangen de gegevens die voor hen bedoeld zijn. Bustopologieën zijn eenvoudig en kosteneffectief, maar kunnen last hebben van netwerkcongestie en hebben een beperkte schaalbaarheid.

### Ringtopologie

In een **ringtopologie** zijn apparaten verbonden in een cirkelvormige keten, waarbij elk apparaat verbinding maakt met het volgende en het laatste apparaat weer verbinding maakt met het eerste. Gegevens circuleren in één richting rond de ring. Ringtopologieën bieden eerlijke toegang en kunnen hoge verkeersbelastingen aan, maar kunnen last hebben van netwerkstoringen als een apparaat uitvalt.

### Hybride topologie

Een **hybride topologie** combineert meerdere topologieën om een flexibeler en schaalbaarder netwerk te vormen. Een combinatie van ster- en ringtopologieën kan bijvoorbeeld redundantie en fouttolerantie bieden met behoud van schaalbaarheid.

## Netwerktypes en -kenmerken

{{< youtube id="6a-roIeJ_a4" >}}

Netwerken omvatten verschillende soorten netwerken, elk voor specifieke behoeften en gebruikssituaties. Hier zijn enkele veelvoorkomende netwerktypes:

### Netwerk met gelijkwaardige deelnemers (P2P) {#peer-to-peer-p2p-netwerk}

In een **peer-to-peer (P2P) netwerk** maken apparaten rechtstreeks verbinding met elkaar zonder afhankelijk te zijn van een gecentraliseerde server. P2P-netwerken worden vaak gebruikt voor het delen van bestanden, samenwerkingstoepassingen en gedecentraliseerde systemen.

### Client-server-netwerk

Een **client-server-netwerk** heeft clients die diensten of bronnen aanvragen en servers die deze diensten of bronnen leveren. Client-server netwerken worden veel gebruikt in bedrijfsomgevingen, waar gecentraliseerde controle en middelenbeheer essentieel zijn.

### Lokaal netwerk (LAN)

Een **local area network (LAN)** strekt zich uit over een klein geografisch gebied, zoals een kantoorgebouw of een huis. Het stelt apparaten binnen het netwerk in staat om te communiceren en bronnen te delen. LAN's worden vaak gebruikt voor interne communicatie, het delen van bestanden en printers.

### Metropolitaan netwerk (MAN)

Een **metropolitan area network (MAN)** bestrijkt een groter geografisch gebied dan een LAN maar kleiner dan een WAN. Het verbindt meerdere LAN's binnen een stad of grootstedelijke regio. MAN's worden vaak gebruikt door organisaties die een snelle verbinding nodig hebben tussen hun vestigingen of campussen.

### Netwerk over grote afstanden (WAN) {#wide-area-network-wan}

Een **wide area network (WAN)** omspant een groot geografisch gebied en verbindt meerdere LAN's of MAN's in verschillende steden, landen of continenten. WAN's maken gebruik van verschillende communicatietechnologieën, zoals huurlijnen, satellieten en optische netwerken, om gegevens over lange afstanden te verzenden.

### Draadloos lokaal netwerk (WLAN)

Een **draadloos lokaal netwerk (WLAN)** biedt draadloze connectiviteit binnen een beperkt gebied, meestal met behulp van Wi-Fi-technologie. WLAN's worden vaak aangetroffen in huizen, kantoren, coffeeshops en openbare ruimten, en stellen gebruikers in staat om hun apparaten zonder fysieke kabels aan te sluiten.

### Persoonlijk netwerk (PAN) {#pan-personal-area-network}

Een **personal area network (PAN)** bestrijkt een klein gebied, meestal binnen iemands werkruimte of directe omgeving. Het maakt communicatie mogelijk tussen persoonlijke apparaten, zoals smartphones, tablets en draagbare apparaten.

### Campusnetwerk (CAN) {#campus-area-network-can}

Een **campusnetwerk (CAN)** verbindt locaties binnen een universiteitscampus of een groot bedrijfsterrein. Het biedt connectiviteit met verschillende gebouwen en faciliteiten binnen het campusgebied, wat communicatie en het delen van middelen vergemakkelijkt.

### Opslagnetwerk (SAN) {#san-storage-area-network}

Een **storage area network (SAN)** is een gespecialiseerd netwerk dat ontworpen is voor opslagdoeleinden. Het geeft meerdere servers toegang tot gedeelde opslagbronnen, zoals disk arrays of tape libraries, via een snelle verbinding.

### Softwaregedefinieerd netwerk over grote afstanden (SD-WAN) {#sdwan-software-defined-wide-area-network}

**Software-Defined Wide Area Network (SDWAN)** is een technologie die het beheer en de configuratie van WAN's vereenvoudigt door het netwerkbesturingsvlak te scheiden van de onderliggende hardware. Het biedt gecentraliseerde controle en stelt organisaties in staat om hun WAN-infrastructuur dynamisch te beheren.

### Doorsturen met MPLS-labels {#multiprotocol-label-switching-mpls}

**Multiprotocol Label Switching (MPLS)** stuurt verkeer door met labels. Providers gebruiken MPLS om verkeer te sturen en netwerkdiensten aan te bieden. MPLS versleutelt of authenticeert zelf geen pakketten. Voeg passende versleuteling toe als vertrouwelijkheid of integriteit vereist is.

### Meerpuntsinkapseling met mGRE {#multipoint-generic-routing-encapsulation-mgre}

**Multipoint Generic Routing Encapsulation (mGRE)** is een techniek die wordt gebruikt om virtuele privénetwerken (VPN's) te maken door gegevenspakketten in te kapselen en ze over een multipuntsnetwerk te verzenden. Het maakt efficiënte communicatie mogelijk tussen meerdere sites of eindpunten.

### Controleer wat een GRE-tunnel beveiligt (doelstellingen 1.4 en 1.8) {#verify-gre-forwarding-and-ipsec-protection}

In het labverslag bereikt het filiaal de hub via het onderliggende netwerk. De hub verwijdert de GRE-inkapseling van een testpakket en stuurt het door naar het testsubnet. Beide gateways melden voor dit verkeer geen IPsec-beveiligingsassociatie, terwijl het beleid IPsec-versleuteling vereist.

Leg de geslaagde doorsturing van het testpakket vast. De versleutelingseis is nog open. Controleer na de goedgekeurde wijziging tijdens dezelfde test of de bijbehorende associatie versleutelt, welke verkeersselectors gelden en hoe de tellers van beveiligde pakketten veranderen. GRE zorgt voor inkapseling. Versleuteling vereist een afzonderlijk mechanisme.

[GRE-header en payload](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [IPsec-beveiligingsassociaties](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Virtuele netwerkconcepten

{{< youtube id="A29g5-Os-u8" >}}

Virtualisatietechnologieën hebben een revolutie teweeggebracht in de manier waarop netwerken worden ontworpen en beheerd. Hier zijn enkele virtuele netwerkconcepten:

### Virtuele switch (vSwitch) {#vswitch}

Een **vSwitch**, of virtuele switch, is een op software gebaseerde netwerkswitch die binnen een gevirtualiseerde omgeving werkt, zoals een hypervisor. Het maakt communicatie tussen virtuele machines (VM's) mogelijk en verbindt ze met het fysieke netwerk.

### Virtuele netwerkinterfacekaart (vNIC)

Een **virtuele netwerkinterfacekaart (vNIC)** is een gevirtualiseerde netwerkinterfacekaart die een fysieke netwerkadapter emuleert binnen een virtuele machine. Hiermee kunnen VM's communiceren met de virtuele switch en het fysieke netwerk.

### Virtualisatie van netwerkfuncties (NFV) {#network-function-virtualization-nfv}

**Network Function Virtualization (NFV)** is een aanpak waarbij netwerkfuncties, zoals firewalls, routers en loadbalancers, worden gevirtualiseerd door ze op standaardservers uit te voeren in plaats van op speciale hardwareapparaten. Het biedt flexibiliteit, schaalbaarheid en kostenbesparingen in netwerkinfrastructuur.

### Hypervisor voor virtuele machines {#hypervisor}

Een **hypervisor** is een softwarelaag die het creëren en beheren van virtuele machines mogelijk maakt. Het biedt hardware-abstractie, waardoor meerdere VM's op één fysieke server kunnen draaien.

### Vind een verkeerde VLAN-toewijzing op een virtuele switch {#find-virtual-switch-vlan-mismatch}

Gebruik deze gegevens voor een oefening zonder simulator. De virtuele switch in het lab heeft geen fysieke uplink. Twee virtuele machines in `VLAN 20` bereiken elkaar. Een derde gebruikt hetzelfde IPv4-subnet, maar is aangesloten op `VLAN 30` en bereikt de andere machines niet. Er is geen routering tussen deze VLAN’s in het lab.

Vergelijk de aansluiting van de virtuele netwerkinterface van de derde machine met haar goedgekeurde toewijzing aan `VLAN 20`. Controleer na een goedgekeurde correctie of de bedoelde machines communiceren en of een apart systeem in `VLAN 30` nog steeds geïsoleerd is. Op dezelfde host werkt dit pad zonder fysieke uplink. [NIST-richtlijn voor de segmentatie van virtuele netwerken](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Aansluitingen op het netwerk van de aanbieder {#provider-koppelingen}

{{< youtube id="M2cJtZXJrpE" >}}

Providerlinks verwijzen naar de verschillende soorten connectiviteitsopties die door serviceproviders worden aangeboden. Hier zijn enkele veel voorkomende providerlinks:

### Satelliet

**Satelliet** links maken gebruik van communicatiesatellieten om gegevens over lange afstanden te versturen. Ze worden vaak gebruikt in afgelegen gebieden waar andere verbindingsmogelijkheden beperkt zijn.

### Digitale abonneelijn (DSL)

**Digital Subscriber Line (DSL)** is een technologie die internettoegang met hoge snelheid biedt via bestaande telefoonlijnen. Het biedt hogere snelheden dan traditionele inbelverbindingen en is wijdverspreid beschikbaar in residentiële en zakelijke omgevingen.

### Kabel

**Kabelinternet** maakt gebruik van dezelfde coaxkabels die voor kabeltelevisie worden gebruikt om snelle internettoegang te bieden. Het is populair in woonwijken en biedt hogere snelheden dan DSL.

### Huurlijn

Een **huurlijn** is een speciale punt-tot-puntverbinding tussen twee locaties. Ze biedt voorspelbare connectiviteit. Versleutel vertrouwelijk verkeer over die verbinding.

### Optische verbindingen in stedelijke gebieden {#metro-optisch}

**Metro-optische** netwerken gebruiken optische vezeltechnologie om hogesnelheidsconnectiviteit binnen een grootstedelijk gebied te bieden. Ze bieden een hoge bandbreedte en een lage latentie, ideaal voor data-intensieve toepassingen.

______

Tot besluit: inzicht in netwerkfundamenten is cruciaal voor het bouwen en onderhouden van betrouwbare en efficiënte netwerkinfrastructuren. Het **OSI-model** biedt een kader om te begrijpen hoe gegevens over verschillende netwerklagen worden verzonden en verwerkt. Daarnaast helpt kennis van **netwerktopologieën** bij het ontwerpen van netwerken die voldoen aan specifieke eisen voor schaalbaarheid, fouttolerantie en kostenefficiëntie. Door vertrouwd te raken met verschillende **netwerktypes**, **virtuele netwerkconcepten** en **providerlinks** kunnen we weloverwogen beslissingen nemen bij het opzetten en beheren van netwerken.

Referenties:
- [Cisco-overzicht van het OSI-model](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Hoe internet werkt, Stanford University](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Huidige examendoelen N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Examendoelen voor topologie en verkeersrichting

In een campusnetwerk met drie lagen verbinden toegangsswitches eindapparaten, bundelen distributieswitches de toegang en passen ze beleid toe, en verzorgt de kern snel transport. Een samengevoegde kern combineert distributie en kern. In een blad-ruggengraatstructuur verbindt elk blad met elke ruggengraatswitch. Zo wordt oost-westverkeer tussen servers voorspelbaar. Noord-zuidverkeer loopt tussen het datacentrum en externe netwerken. Een naaf-en-spaakstructuur leidt vestigingsverkeer via een centraal knooppunt. Een maasnetwerk biedt meerdere paden maar verhoogt verbindings- en beheerkosten. Vergelijk in het diagram storingsdomeinen, verkeerspaden en groeibehoeften.

### Een verzoek door de lagen volgen (doelen 1.1 en 1.6)

PC-A vraagt via R1 een pagina op van SRV1. De bekabeling vormt een **ster** rond elke toegangsswitch. De aparte verbinding tussen R1 en R2 koppelt twee eindpunten rechtstreeks in een **punt-tot-puntverbinding**. Het lokale serververzoek hoeft niet over de verbinding naar R2.

| Laag | Waarneembare gegevens |
|---|---|
| Fysieke laag en datalinklaag | De signalen vervoeren een Ethernet-frame naar het MAC-adres van de gateway. De framecontrolereeks staat in het **sluitstuk**. R1 maakt een nieuw frame voor het volgende netwerk. |
| Netwerk en transport | Het IP-doeladres blijft dat van SRV1. TCP gebruikt poorten en volgnummers. De UDP-kop bevat bronpoort, bestemmingspoort, lengte en controlesom, zonder volgnummer. |
| Sessie, presentatie en toepassing | Sessiecontinuïteit, tekstcodering en een HTTP-antwoord zijn drie verschillende functies. Alleen een werkende TCP-verbinding bewijst geen van drieën. |

**Toets je diagnose.** Een browser krijgt een succesvolle HTTP-reactie maar toont onleesbare tekens. Vergelijk eerst de opgegeven tekstcodering met de werkelijke codering. De OSI-presentatielaag beschrijft deze functie, ook als de toepassing zelf decodeert.

**Houd twee waarnemingen uit elkaar (1.1).** Een switch meldt acht nieuwe FCS-fouten bij ontvangst. Deze fouten wijzen op mislukte integriteitscontroles. Vergelijk de tellers aan beide uiteinden en inspecteer de verbinding voordat je de oorzaak vaststelt. De meegeleverde UDP-kop bevat poortnummers, lengte en controlesom. Het ontbreken van een veld voor het volgnummer is normaal. Controleer eerst of de toepassing metadata over de volgorde bijhoudt en raadpleeg die voordat je concludeert dat berichten in de verkeerde volgorde aankwamen.

## Volgende stappen {#next-steps}

Lees vervolgens [Kabels, connectoren en IP-adressering (in het Engels)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) en keer terug naar de [Network+-cursus](/network-plus-start/).

## Doorlopend practicum, stap 02: OSI en moderne netwerken

Breid de [gedeelde topologie](/network-plus-start/#opbouwend-n10-009-lab) uit in een geïsoleerde kopie van de simulator. Sla de beginsituatie op als `02-before`.

**Bouw en controleer.** Toon de samenhang aan tussen PDU’s, inkapseling en MAC- en IP-adressen. Koppel de eisen en verwachte resultaten voor SD-WAN, VXLAN, automatische inrichting, zero trust, SASE, SSE, dual stack, tunnels en NAT64 aan apparatuur uit de topologie.

### Storing en herstel

Schakel de verbinding van SW1 naar R1 uit. Vergelijk een ster, een volledig maasnetwerk en een gedeeltelijk maasnetwerk. Zet de verbinding weer aan en test de toepassing.

### Inleveren en slaagcriterium

Lever **`02-networking-fundamentals-osi-model-topologies-network-types.md`** in met doel, betrokken apparatuur, risico, terugdraaiplan, bewijs van beginsituatie, storing en herstel en bevestiging van opruimen.

**Geslaagd.** Het verslag behandelt alle onderwerpen en bewijst diagnose, herstel en opruimen.

[Vorige stap (Engels)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Volgende stap (Engels)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Controleer het IP-pad en de webdienst afzonderlijk

Stuur in **simulatiemodus** een eenvoudige PDU van PC-A naar SRV1 voor een ICMP-echoaanvraag. Als het adres nog niet bekend is, verschijnt mogelijk eerst ARP. Vergelijk inkomende en uitgaande PDU’s op R1. De MAC-adressen veranderen en `10.10.10.10` en `10.10.30.10` blijven de IPv4-adressen van de eindpunten. R1 verlaagt de TTL.

Zet bij een afzonderlijke test HTTP aan op SRV1 en open `http://10.10.30.10/` in de browser op PC-A. Selecteer TCP en HTTP in het filter. Noteer de TCP-verbindingsopbouw, de HTTP-aanvraag en de geladen pagina. De echo bewijst IP-bereikbaarheid. De geladen pagina toont herstel van de webdienst. [Cisco-practicum eenvoudige PDU](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Cisco-practicum HTTP-simulatie](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

### Vergelijk de storing per topologie (doelstelling 1.6)

Teken het pad van PC-A via SW1 en R1 naar SRV1. Schakel alleen de verbinding SW1–R1 uit. Controleer IP-bereikbaarheid en paginaweergave voor, tijdens en na de storing. De tweede lijn tussen SW1 en SW2 heeft een andere functie en levert geen onafhankelijke gateway. Teken een volledig en een gedeeltelijk maasnetwerk. Streep eerst één lijn en daarna de enige router weg. Zoek beide keren een bruikbaar resterend pad.

### Kies een modern netwerkontwerp (doelstelling 1.8)

Werk de volgende ontwerpen op papier uit. Koppel elke eis aan apparatuur in de topologie. Gebruik de simulator voor pakketonderzoek en herstel van de uplink.

| Eis | Ontwerpbesluit | Bewijs |
|---|---|---|
| R2 heeft glasvezel en mobiel bereik en spraak kent een verliesdrempel. | SD-WAN kiest een pad op grond van applicatiebeleid en metingen. | Het spraakpad wisselt zodra het voorkeursnetwerk de verliesdrempel overschrijdt. |
| Twee locaties willen een Ethernetsegment van één tenant doortrekken. | VXLAN kapselt de frames in voor vervoer over het gerouteerde netwerk. | De tenant-ID komt overeen. Andere tenants blijven gescheiden. |
| Een vervanger van SW2 moet goedgekeurde instellingen krijgen. | Automatische inrichting verifieert het apparaat. | Inventaris en registratie komen overeen voor apparaat, locatie en revisie. |
| Een beheerder op afstand krijgt alleen leesrechten. | Zero trust controleert identiteit, apparaat en actie. | Een toegestane leesactie slaagt. Een wijziging wordt geweigerd. |
| Gebruikers vragen webfiltering en toegangsbewaking. De vestiging heeft ook WAN-padkeuze nodig. | SSE levert beveiliging. SASE combineert beveiliging met WAN-netwerken. | De beveiligingsregels werken. De vestiging houdt WAN-padkeuze bij. |
| PC-A en SRV1 vereisen beide adresfamilies tijdens de overgang. | Dual stack draait IPv4 en IPv6 naast elkaar. | De dienst werkt in twee afzonderlijke controles. |
| IPv6 moet een segment met alleen IPv4 doorkruisen. | Een IPv6-over-IPv4-tunnel verbindt geschikte routers. | Het pakketspoor toont een buitenste IPv4-header en een binnenste IPv6-pakket. |
| Een client met alleen IPv6 wil een dienst met alleen IPv4 via een naam bereiken. | DNS64 geeft een synthetisch IPv6-adres. NAT64 vertaalt de gegevensstroom. | Het DNS-antwoord, de vertaalde stroom en het antwoord van de dienst kloppen. |

Lees het uitgebreidere praktijkgeval bij de [cloudnetwerkkeuzes voor een vestiging (Engels)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Examenbronnen

- [Examendoelen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Geldende N10-009-examendoelen, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
