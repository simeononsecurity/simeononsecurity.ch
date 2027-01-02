---
title: "CompTIA Network+ N10-009: routekeuze en herstel bij gatewayuitval · QoS"
date: 2023-07-07
lastmod: 2027-01-02
toc: true
draft: false
description: "Vergelijk routevoorkeur, het langste prefix en gatewayovername voor N10-009. Verifieer OSPF en pakketdoorsturing in een lab. Controleer de QoS-wachtrijen."
genre: ["Technologie", "Netwerken", "Routing", "Netwerkprotocollen", "Netwerkbeheer", "Dynamisch routeren", "Statisch routeren", "Beheer bandbreedte", "Kwaliteit van service", "Netwerkapparaten"]
tags: ["routeringstechnologieën", "dynamische routeringsprotocollen", "RIP", "OSPF", "EIGRP", "BGP", "verbindingsstatus", "afstandsvector", "hybride routeringsprotocollen", "statische routing", "standaard routes", "administratieve afstand", "buitenrouting", "interne routering", "tijd om te leven", "bandbreedtebeheer", "vormgeving van verkeer", "kwaliteit van dienstverlening", "netwerkapparaten", "routers", "schakelaars", "firewalls", "loadbalancers", "toegangspunten", "netwerkoptimalisatie", "netwerkprestaties", "netwerkbeveiliging", "netwerkarchitectuur", "netwerkverkeer"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Een afbeelding van onderling verbonden netwerkapparaten waartussen gegevens stromen."
coverCaption: "Navigeren op de digitale snelweg: Netwerkroutering optimaliseren voor topprestaties"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Terug naar de Network+-cursus](/network-plus-start)

## Introductie

In de huidige onderling verbonden wereld is efficiënte netwerkroutering essentieel voor een vlotte gegevensoverdracht en communicatie. Routing technologieën en concepten spelen een cruciale rol in het sturen van netwerkverkeer en het optimaliseren van netwerkprestaties. Dit artikel verkent verschillende routeringsprotocollen, zoals RIP, OSPF, EIGRP en BGP, samen met link state, afstandsvector en hybride routeringsprotocollen. We zullen ook ingaan op de configuratie en het gebruik van statische routing en standaardroutes. Daarnaast zullen we verschillende apparaten en hun plaatsing op het netwerk vergelijken en tegen elkaar afzetten.

{{< youtube id="YRzr56cwgCg" >}}

## Dynamische routeprotocollen

Dynamische routeringsprotocollen zijn ontworpen om het uitwisselen van routeringsinformatie tussen routers te automatiseren. Ze passen zich aan aan netwerkveranderingen, zoals wijzigingen in de topologie of verbindingsfouten, door routeringstabellen dynamisch bij te werken. Laten we eens kijken naar enkele veelgebruikte dynamische routeringsprotocollen:

### Routering op basis van het aantal hops met RIP {#routing-internet-protocol-rip}

RIP is een afstandsvectorprotocol dat standaard het aantal hops als metriek gebruikt. Een metriek van 16 betekent dat de bestemming onbereikbaar is. RIPv2 verwerkt IPv4-routes en RIPng is het aparte protocol voor IPv6. [RIPv2-specificatie](https://www.rfc-editor.org/rfc/rfc2453) · [RIPng-specificatie](https://www.rfc-editor.org/rfc/rfc2080)

### Routering op basis van verbindingsstatus met OSPF {#open-kortste-pad-eerst-ospf}

OSPF gebruikt het algoritme van Dijkstra en telt de uitgaande kosten van de interfaces op. Het pad met de laagste totale kosten heeft voorrang. Sommige apparaten baseren de standaardkosten op bandbreedte. Controleer de referentiebandbreedte en de ingestelde kosten. [RFC 2328, sectie 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Verbeterd intern routeringsprotocol (EIGRP)

Cisco ontwikkelde EIGRP als uitgebreid afstandsvectorprotocol. Sommige leermiddelen noemen het hybride. EIGRP gebruikt DUAL en ondersteunt lastverdeling over routes met ongelijke kosten en routesamenvatting.

### Grensgatewayprotocol (BGP)

Border Gateway Protocol (BGP) is een extern gatewayprotocol dat wordt gebruikt voor routering tussen autonome systemen (ASen) op het internet. BGP is zeer schaalbaar en laat autonome systemen toe om routeringsinformatie uit te wisselen. Het gebruikt padattributen en beleidsregels om routeringsbeslissingen te nemen op basis van factoren zoals netwerkbeleid, padlengte en AS-pad.

## Routeringsprotocollen op basis van verbindingsstatus, afstandsvectoren en hybride methoden {#link-state-afstandvector-en-hybride-routeringsprotocollen}

Routing protocollen kunnen gecategoriseerd worden in link state, afstandsvector en hybride op basis van hun werking en de informatie die ze gebruiken om routes te bepalen.

### Routeringsprotocollen op basis van verbindingsstatus {#link-state-routeerprotocollen}

OSPF-routers synchroniseren binnen hun gebied een database van verbindingen en berekenen paden aan de hand van de verbindingskosten. Gebiedsgrensrouters adverteren bereikbare prefixen tussen gebieden.

### Afstandsvectorprotocollen {#afstandvectorrouteringsprotocollen}

Afstandvectorrouteringsprotocollen, zoals RIP, gebruiken een eenvoudige metriek (zoals het aantal hops) en wisselen routeringsinformatie uit met naburige routers. Routers adverteren periodiek hun routeringstabellen aan naburige routers, zodat ze een beeld van het netwerk kunnen vormen. Afstandvectorprotocollen hebben een beperkte kennis van het hele netwerk en kunnen gevoelig zijn voor routing loops.

### Hybride routeringsprotocollen

EIGRP houdt een tabel bij met bestemmingen en paden die buren melden. DUAL bepaalt welke alternatieven in aanmerking komen. Deze tabel verschilt van de verbindingsdatabase van een OSPF-gebied.

## Statische routering en standaardroutes {#statische-routing-en-standaard-routes}

Statisch routeren houdt in dat de routeringstabel op routers handmatig geconfigureerd wordt, waarbij de paden om specifieke netwerken te bereiken gespecificeerd worden. Het wordt typisch gebruikt in scenario's waar de netwerktopologie minimaal of voorspelbaar verandert. Statische routes zijn eenvoudig te configureren en kunnen nuttig zijn voor kleine netwerken of specifieke netwerksegmenten.

Een standaardroute, ook wel gateway of last resort genoemd, wordt gebruikt als er geen expliciete route bestaat voor een bestemmingsnetwerk. Het fungeert als een vangnetroute en wordt geconfigureerd op routers om verkeer naar een standaard gateway te leiden wanneer de router het bestemmingsnetwerk niet kent.

## Administratieve afstand, externe en interne routering en pakketlevensduur {#administratieve-afstand-buitenste-vs-binnenste-en-tijd-tot-leven}

{{< youtube id="HR59xk4umWY" >}}

### Administratieve afstand

Administratieve afstand (AD) rangschikt bronnen die bruikbare routes naar hetzelfde prefix bieden. In Cisco IOS zijn de standaardwaarden 110 voor OSPF en 120 voor RIP. Bij hetzelfde prefix heeft OSPF voorrang. De afstand is lokaal en instelbaar. [Cisco-referentie over administratieve afstand](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Externe en interne routering {#exterior-vs-interior-routing}

Externe routeringsprotocollen, zoals BGP, worden gebruikt om routeringsinformatie uit te wisselen tussen autonome systemen (ASen). Ze behandelen routering tussen verschillende organisaties en serviceproviders. Interne routeringsprotocollen, zoals RIP, OSPF en EIGRP, worden daarentegen gebruikt voor routering binnen een autonoom systeem.

### Levensduur van IP-pakketten (TTL) {#time-to-live-ttl}

Time to Live (TTL) begrenst hoe lang een IPv4-pakket onderweg blijft. Elke router die het pakket doorstuurt, verlaagt de waarde met minstens één. IPv6 verlaagt de hoplimiet per doorstuurknooppunt met één. Bij nul wordt het pakket weggegooid. [IPv4-doorstuurregels](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [IPv6-headerspecificatie](https://www.rfc-editor.org/rfc/rfc8200#section-3)

## Bandbreedtebeheer

Efficiënt bandbreedtebeheer is cruciaal voor het optimaliseren van netwerkprestaties en het verzekeren van een soepele verkeersstroom. Twee belangrijke aspecten van bandbreedtebeheer zijn traffic shaping en quality of service (QoS).

### Vormgeven van verkeer

Traffic shaping is een techniek die gebruikt wordt om de snelheid van gegevensoverdracht op een netwerk te regelen. Als verkeer de ingestelde verzendsnelheid overschrijdt, zet de shaper pakketten in een wachtrij en stuurt ze wanneer er capaciteit beschikbaar is. Het planningsbeleid bepaalt welke verkeersklasse eerst aan de beurt is. De wachtrij voegt vertraging toe en verwerpt pakketten als de rij vol raakt. [Rekenvoorbeeld voor een wachtrij (in het Engels)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

### Dienstkwaliteit (QoS) {#quality-of-service-qos}

Quality of Service (QoS) verwijst naar de mogelijkheid van een netwerk om voorrang te geven en middelen toe te wijzen aan verschillende soorten verkeer op basis van hun belang en vereisten. QoS-mechanismen, zoals verkeersprioritering, bandbreedtetoewijzing en congestiebeheer, helpen optimale prestaties te garanderen voor realtime toepassingen zoals spraak en video.

### Controleer de vertraging in de uitgaande wachtrij {#verify-egress-queue-delay}

Tijdens een back-up neemt de vertraging van gesprekken toe en loopt de uitgaande wachtrij van de vestigingsverbinding vol. De routeringsgegevens tonen voor en tijdens de back-up dezelfde volgende hop.

Vergelijk vertraging en pakketverlies per klasse over beide perioden. Test in het lab voorrang voor toegestaan spraakverkeer terwijl de back-up loopt. Leg de gespreksvertraging, back-upsnelheid, pakketuitval in de wachtrij en de volgende hop vast.

## Vergelijking en plaatsing van apparaten

Verschillende apparaten spelen een specifieke rol in een netwerk en hebben verschillende eigenschappen die ze geschikt maken voor bepaalde taken. Laten we een aantal veelgebruikte netwerkapparaten vergelijken en hun geschikte plaatsing bespreken:

- **Routers**: Routers zijn verantwoordelijk voor het sturen van verkeer tussen verschillende netwerken. Ze werken op de netwerklaag (Laag 3) en gebruiken routeringsprotocollen om het beste pad voor gegevensoverdracht te bepalen.

- **Schakelaars**: Switches werken op de datalinklaag (laag 2) en vergemakkelijken de communicatie tussen apparaten binnen een lokaal netwerk (LAN). Ze gebruiken MAC-adressen om gegevenspakketten door te sturen naar de beoogde ontvanger.

- **Firewalls**: Firewalls beschermen netwerken tegen ongeautoriseerde toegang en kwaadwillig verkeer. Ze dwingen beveiligingsbeleid af door netwerkverkeer te inspecteren en specifieke verbindingen toe te staan of te blokkeren op basis van vooraf gedefinieerde regels.

- **Loadbalancers**: Load balancers verdelen inkomend netwerkverkeer over meerdere servers om het gebruik van bronnen te optimaliseren, prestaties te verbeteren en een hoge beschikbaarheid te garanderen.

- **Toegangspunten**: Access points (AP's) bieden draadloze connectiviteit aan apparaten binnen een netwerk. Ze maken draadloze communicatie mogelijk door gegevens te verzenden en te ontvangen tussen draadloze apparaten en het bekabelde netwerk.

De plaatsing van deze apparaten hangt af van de netwerkarchitectuur en de vereisten. **Routers** worden meestal aan de rand van het netwerk geplaatst om verkeer tussen netwerken af te handelen. **Switches** worden binnen LAN's geplaatst om apparaten met elkaar te verbinden en lokale communicatie te vergemakkelijken. **Firewalls** worden tussen netwerken geplaatst om bescherming te bieden tegen bedreigingen van buitenaf. **Load balancers** worden voor webservers geplaatst om het verkeer efficiënt te verdelen. **Toegangspunten** worden strategisch geplaatst om draadloze dekking te bieden in de gewenste gebieden.

______

## Conclusie

Inzicht in **routing technologieën en concepten** is cruciaal voor netwerkbeheerders en IT-professionals. **Dynamische routeringsprotocollen** zoals **RIP, OSPF, EIGRP en BGP** automatiseren het proces van het uitwisselen van routeringsinformatie en passen zich aan netwerkveranderingen aan. **Link state, afstandsvector en hybride routeringsprotocollen** bieden verschillende benaderingen om optimale routes te bepalen. **Statische routering en standaardroutes** bieden handmatige controle over routeringsbeslissingen. **Bandbreedtebeheer** technieken zoals **traffic shaping en QoS** zorgen voor een efficiënt netwerkgebruik. Het op de juiste manier vergelijken en plaatsen van netwerkapparaten verbetert de netwerkprestaties en -beveiliging.

Door **routingtechnologieën en -concepten** te beheersen, kunnen netwerkbeheerders **robuuste en efficiënte netwerken** bouwen die voldoen aan de eisen van moderne connectiviteit.

## Examendoelen voor routekeuze en redundante gateways

Elk protocol gebruikt zijn eigen metriek en beleid om kandidaten te kiezen. Bij bruikbare routes voor exact hetzelfde prefix bepaalt routevoorkeur of administratieve afstand welke bron wordt geïnstalleerd. Bij doorsturen zoekt de router in de forwarding-informatietabel (FIB) naar de langste overeenkomst. De standaardroute geldt als geen specifieker prefix overeenkomt.

N10-009 noemt BGP, EIGRP en OSPF voor dynamische routering. EIGRP is een geavanceerd afstandsvectorprotocol. Sommige boeken noemen het hybride, maar het maakt geen volledige topologiekaart zoals OSPF. RIP en RIPng dienen ter vergelijking en ontbreken in de huidige doelen. RIPv2 vervoert IPv4-routes en RIPng is de aparte IPv6-versie.

Netwerkadresvertaling (NAT) wijzigt adressen op de netwerkgrens. Poortvertaling (PAT) gebruikt ook transportpoorten zodat interne hosts één extern adres delen. Een redundantieprotocol voor de eerste hop (FHRP) laat meerdere gateways één virtueel IP-adres (VIP) aanbieden. Subinterfaces bedienen meerdere getagde logische netwerken via één fysieke routerinterface. Noteer in het lab per functie het apparaat, de vertaalrichting, de gateway van de client en het verkeersverloop bij uitval van een gateway. De basisopstelling in Packet Tracer met één router toont geen omschakeling. Gebruik daarvoor de meegeleverde gegevens.

Onderscheid verplichte stof van aanvullende voorbeelden met de [officiële doelen voor N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4).
- [Huidige examendoelen N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Gegevens over doorsturen en omschakelen lezen (doel 2.1)

Met de standaardroute en `192.0.2.0/24` geïnstalleerd volgt verkeer naar `192.0.2.40` de /24 vanwege de **prefixlengte**. Bij het opbouwen van de tabel bepaalt de administratieve afstand de bron voor hetzelfde prefix. Een kleinere afstand voor de standaardroute verdringt de /24 niet.

**Controleer de vertaling.** Twee interne clients benaderen dezelfde externe dienst met hetzelfde bronpoortnummer. PAT kent hetzelfde externe adres toe met verschillende vertaalde bronpoorten. De omgekeerde koppelingen sturen elk antwoord naar de juiste client. Statische 1-op-1-NAT reserveert per intern adres een vertaald adres. De basisopstelling heeft geen externe dienst voorbij R2. Analyseer de gegevens op papier.

Gebruik dit fictieve **FHRP**-overzicht als controle. De twee gateways bestaan alleen op papier.

| Waarneming | Voor onderhoud | Tijdens onderhoud |
|---|---|---|
| Status van gateway A | Actief | Buiten bedrijf |
| Status van gateway B | Stand-by | Actief |
| Gateway van de client | Gedeeld VIP | Hetzelfde VIP |
| Clientverzoek aan externe dienst | Geslaagd | Wachttijd verstreken |

**Besluit.** De rollen wisselden zoals verwacht, maar de dienst bleef onbereikbaar. Controleer de route van gateway B naar het bovenliggende netwerk en de terugweg. Behoud het VIP op de client en herhaal het verzoek na herstel.

______

### Bepaal welke route wordt geïnstalleerd en welke het verkeer gebruikt (doelstelling 2.1)

Voor `192.0.2.0/24` biedt OSPF kosten 30 en AD 110. RIP biedt twee hops en AD 120. Beide volgende hops zijn bereikbaar. Met de Cisco-standaardwaarden wordt voor het gelijke prefix de OSPF-route geïnstalleerd. Kosten en het aantal hops zijn verschillende maten.

De statische standaardroute met AD 1 is ook geïnstalleerd. `192.0.2.40` neemt de /24, `203.0.113.7` gebruikt de standaardroute. Als OSPF de route intrekt en de RIP-route geldig blijft, wordt de RIP-/24 geïnstalleerd. Leg prefix, routebron, volgende hop en het resultaat van een diensttest na de wijziging vast.

## Volgende stappen

Ga verder met [Bandbreedtebeheer en QoS (Engels)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) of keer terug naar de [Network+-cursus](/network-plus-start/).

## Praktijklab, stap 06: routering

Breid de [gedeelde cursustopologie](/network-plus-start/#opbouwend-n10-009-lab) uit in een geïsoleerde kopie van de simulator. Sla de beginsituatie op als `06-before`.

**Bouw en controleer:** Maak een diagram, configuratie, opname, logboek, melding of testverslag. Behandel het langste prefix, routebronnen, metriek, statische en standaardroutes, OSPF-kosten, NAT, PAT, FHRP, VIP’s en subinterfaces. Koppel keuzes aan R1, R2, SW1, SW2, AP1, SRV1 of een eindpunt. Leg het verwachte en het waargenomen resultaat vast.

### Storing invoeren en herstellen

Voeg een specifiekere route toe met een verkeerde volgende hop. Leg route en pad vast en verwijder de route.

### Inleveren en beoordelingscriterium

Lever **`06-routing-technologies-concepts.md`** in met doel, betrokken knooppunten, risico, terugdraaiprocedure en bewijs van beginsituatie, storing, herstel en opruiming.

**Geslaagd:** Het verslag behandelt alle onderwerpen en onderbouwt diagnose, herstel en opruiming.

[Vorige stap](/network-plus/network-services-connectivity-options-architecture/) | [Volgende stap (Engels)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Herhaalbare uitvoering en ingevuld voorbeeld

Gebruik de subinterfaces en routes uit de cursus. Stel OSPF in op R1 met `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` en `network 10.255.0.0 0.0.0.3 area 0`. Voeg op R2 `network 10.255.0.0 0.0.0.3 area 0` en `network 198.51.100.1 0.0.0.0 area 0` toe. Controleer met `show ip ospf neighbor` en `show ip route ospf`. Verwacht buurstatus `FULL` en route `198.51.100.1/32` op R1. Test het langste prefix met `show ip route <destination>`. Configureer NAT/PAT alleen op R2 nadat de interne en externe interfaces zijn bepaald. Gebruik het meegeleverde FHRP-verslag, want de begintopologie heeft één interne gateway.

### Examenreferentie {#primary-reference}

Vergelijk je bewijs met examendoel 2.1. Maak onderscheid tussen FHRP-waarnemingen uit het verstrekte verslag en je eigen metingen in de simulator.

- [Actuele N10-009-examendoelen, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
