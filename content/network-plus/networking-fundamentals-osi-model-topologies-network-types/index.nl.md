---
title: "Netwerk Plus Cursus: Het OSI-model, topologieën en netwerktypes begrijpen"
date: 2023-07-01
toc: true
draft: false
description: "Ontdek het belang van netwerkfundamenten, waaronder het OSI-model, netwerktopologieën en verschillende soorten netwerken, voor het bouwen van efficiënte en betrouwbare infrastructuren."
genre: ["Technologie", "Netwerken", "IT-infrastructuur", "Netwerkarchitectuur", "Informatica", "Datacommunicatie", "Informatie Technologie", "Netwerkbeveiliging", "Netwerkbeheer", "Internet"]
tags: ["netwerkbeginselen", "OSI-model", "netwerktopologieën", "netwerktypes", "gegevensinkapseling", "netwerklagen", "netwerktopologie", "stertopologie", "bustopologie", "ringtopologie", "hybride topologie", "peer-to-peer netwerk", "client-server-netwerk", "LAN", "MAN", "WAN", "WLAN", "PAN", "KAN", "SAN", "SDWAN", "MPLS", "mGRE", "vSwitch", "vNIC", "NFV", "hypervisor", "satellietverbindingen", "DSL", "kabelinternet", "huurlijn", "metro-optisch"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Een symbolische illustratie van onderling verbonden knooppunten die een netwerk vormen."
coverCaption: "De kracht van netwerkgrondbeginselen ontketenen."
---

#### [Terug naar de Network+-cursus](/network-plus-start) {#click-here-to-return-to-the-network-plus-course-page}

Netwerkfundamenten spelen een cruciale rol in de onderling verbonden wereld van vandaag. Of je nu op het internet surft, e-mails verstuurt of video's streamt, al deze activiteiten zijn afhankelijk van een robuuste netwerkinfrastructuur. In dit artikel geven we een overzicht van **netwerkbeginselen**, te beginnen met het **OSI-model** en **inkapseling** concepten. We zullen ook verschillende **netwerk topologieën** en hun kenmerken onderzoeken.

## Overzicht van het OSI-model en inkapselingsconcepten

Het **OSI (Open Systems Interconnection) model** is een conceptueel raamwerk dat de functies van een netwerk definieert in zeven verschillende lagen. Elke laag heeft specifieke verantwoordelijkheden en interageert met de lagen erboven en eronder. Inzicht in het OSI-model is essentieel om te begrijpen hoe gegevens over een netwerk worden verzonden en verwerkt.

### OSI Model Lagen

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

In een **mesh topologie** is elk apparaat verbonden met elk ander apparaat en vormt zo een volledig onderling verbonden netwerk. Deze redundantie biedt een hoge fouttolerantie maar kan duur en complex zijn om te implementeren. Mesh-topologieën worden vaak gebruikt in kritieke infrastructuur en krachtige computeromgevingen.

### Ster/Hub-en-Spaak Topologie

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

### Peer-to-Peer (P2P) netwerk

In een **peer-to-peer (P2P) netwerk** maken apparaten rechtstreeks verbinding met elkaar zonder afhankelijk te zijn van een gecentraliseerde server. P2P-netwerken worden vaak gebruikt voor het delen van bestanden, samenwerkingstoepassingen en gedecentraliseerde systemen.

### Client-server-netwerk

Een **client-server-netwerk** heeft clients die diensten of bronnen aanvragen en servers die deze diensten of bronnen leveren. Client-server netwerken worden veel gebruikt in bedrijfsomgevingen, waar gecentraliseerde controle en middelenbeheer essentieel zijn.

### Lokaal netwerk (LAN)

Een **local area network (LAN)** strekt zich uit over een klein geografisch gebied, zoals een kantoorgebouw of een huis. Het stelt apparaten binnen het netwerk in staat om te communiceren en bronnen te delen. LAN's worden vaak gebruikt voor interne communicatie, het delen van bestanden en printers.

### Metropolitaan netwerk (MAN)

Een **metropolitan area network (MAN)** bestrijkt een groter geografisch gebied dan een LAN maar kleiner dan een WAN. Het verbindt meerdere LAN's binnen een stad of grootstedelijke regio. MAN's worden vaak gebruikt door organisaties die een snelle verbinding nodig hebben tussen hun vestigingen of campussen.

### Wide Area Network (WAN)

Een **wide area network (WAN)** omspant een groot geografisch gebied en verbindt meerdere LAN's of MAN's in verschillende steden, landen of continenten. WAN's maken gebruik van verschillende communicatietechnologieën, zoals huurlijnen, satellieten en optische netwerken, om gegevens over lange afstanden te verzenden.

### Draadloos lokaal netwerk (WLAN)

Een **draadloos lokaal netwerk (WLAN)** biedt draadloze connectiviteit binnen een beperkt gebied, meestal met behulp van Wi-Fi-technologie. WLAN's worden vaak aangetroffen in huizen, kantoren, coffeeshops en openbare ruimten, en stellen gebruikers in staat om hun apparaten zonder fysieke kabels aan te sluiten.

### PAN (Personal Area Network)

Een **personal area network (PAN)** bestrijkt een klein gebied, meestal binnen iemands werkruimte of directe omgeving. Het maakt communicatie mogelijk tussen persoonlijke apparaten, zoals smartphones, tablets en draagbare apparaten.

### Campus Area Network (CAN)

Een **campus area network (CAN)** is een netwerk dat zich uitstrekt over een universiteitscampus of een grote bedrijfscampus. Het biedt connectiviteit met verschillende gebouwen en faciliteiten binnen het campusgebied, wat communicatie en het delen van middelen vergemakkelijkt.

### SAN (Storage Area Network)

Een **storage area network (SAN)** is een gespecialiseerd netwerk dat ontworpen is voor opslagdoeleinden. Het geeft meerdere servers toegang tot gedeelde opslagbronnen, zoals disk arrays of tape libraries, via een snelle verbinding.

### SDWAN (Software-Defined Wide Area Network)

**Software-Defined Wide Area Network (SDWAN)** is een technologie die het beheer en de configuratie van WAN's vereenvoudigt door het netwerkbesturingsvlak te scheiden van de onderliggende hardware. Het biedt gecentraliseerde controle en stelt organisaties in staat om hun WAN-infrastructuur dynamisch te beheren.

### Multiprotocol Label Switching (MPLS)

**Multiprotocol Label Switching (MPLS)** is een routeringstechniek die labels gebruikt om gegevenspakketten efficiënt door een netwerk te sturen. Het biedt krachtige, betrouwbare en veilige communicatie, waardoor het geschikt is voor serviceproviders en ondernemingen.

### Multipoint Generic Routing Encapsulation (mGRE)

**Multipoint Generic Routing Encapsulation (mGRE)** is een techniek die wordt gebruikt om virtuele privénetwerken (VPN's) te maken door gegevenspakketten in te kapselen en ze over een multipuntsnetwerk te verzenden. Het maakt efficiënte communicatie mogelijk tussen meerdere sites of eindpunten.

## Virtuele netwerkconcepten

{{< youtube id="A29g5-Os-u8" >}}

Virtualisatietechnologieën hebben een revolutie teweeggebracht in de manier waarop netwerken worden ontworpen en beheerd. Hier zijn enkele virtuele netwerkconcepten:

### vSwitch

Een **vSwitch**, of virtuele switch, is een op software gebaseerde netwerkswitch die binnen een gevirtualiseerde omgeving werkt, zoals een hypervisor. Het maakt communicatie tussen virtuele machines (VM's) mogelijk en verbindt ze met het fysieke netwerk.

### Virtuele netwerkinterfacekaart (vNIC)

Een **virtuele netwerkinterfacekaart (vNIC)** is een gevirtualiseerde netwerkinterfacekaart die een fysieke netwerkadapter emuleert binnen een virtuele machine. Hiermee kunnen VM's communiceren met de virtuele switch en het fysieke netwerk.

### Network Function Virtualization (NFV)

**Network Function Virtualization (NFV)** is een aanpak waarbij netwerkfuncties, zoals firewalls, routers en loadbalancers, worden gevirtualiseerd door ze op standaardservers uit te voeren in plaats van op speciale hardwareapparaten. Het biedt flexibiliteit, schaalbaarheid en kostenbesparingen in netwerkinfrastructuur.

### Hypervisor

Een **hypervisor** is een softwarelaag die het creëren en beheren van virtuele machines mogelijk maakt. Het biedt hardware-abstractie, waardoor meerdere VM's op één fysieke server kunnen draaien.

## Provider koppelingen

{{< youtube id="M2cJtZXJrpE" >}}

Providerlinks verwijzen naar de verschillende soorten connectiviteitsopties die door serviceproviders worden aangeboden. Hier zijn enkele veel voorkomende providerlinks:

### Satelliet

**Satelliet** links maken gebruik van communicatiesatellieten om gegevens over lange afstanden te versturen. Ze worden vaak gebruikt in afgelegen gebieden waar andere verbindingsmogelijkheden beperkt zijn.

### Digitale abonneelijn (DSL)

**Digital Subscriber Line (DSL)** is een technologie die internettoegang met hoge snelheid biedt via bestaande telefoonlijnen. Het biedt hogere snelheden dan traditionele inbelverbindingen en is wijdverspreid beschikbaar in residentiële en zakelijke omgevingen.

### Kabel

**Kabelinternet** maakt gebruik van dezelfde coaxkabels die voor kabeltelevisie worden gebruikt om snelle internettoegang te bieden. Het is populair in woonwijken en biedt hogere snelheden dan DSL.

### Huurlijn

Een **leaselijn** is een speciale punt-tot-punt-verbinding tussen twee locaties. Het biedt betrouwbare en veilige connectiviteit, waardoor het geschikt is voor bedrijven met hoge bandbreedtevereisten.

### Metro-optisch

**Metro-optische** netwerken gebruiken optische vezeltechnologie om hogesnelheidsconnectiviteit binnen een grootstedelijk gebied te bieden. Ze bieden een hoge bandbreedte en een lage latentie, ideaal voor data-intensieve toepassingen.

______

Tot besluit: inzicht in netwerkfundamenten is cruciaal voor het bouwen en onderhouden van betrouwbare en efficiënte netwerkinfrastructuren. Het **OSI-model** biedt een kader om te begrijpen hoe gegevens over verschillende netwerklagen worden verzonden en verwerkt. Daarnaast helpt kennis van **netwerktopologieën** bij het ontwerpen van netwerken die voldoen aan specifieke eisen voor schaalbaarheid, fouttolerantie en kostenefficiëntie. Door vertrouwd te raken met verschillende **netwerktypes**, **virtuele netwerkconcepten** en **providerlinks** kunnen we weloverwogen beslissingen nemen bij het opzetten en beheren van netwerken.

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

Referenties:
- [Cisco-overzicht van het OSI-model](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Hoe internet werkt, Stanford University](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Huidige examendoelen N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
