---
title: "CompTIA Network+ N10-009: draadloze beveiliging en toegang voor IoT-apparaten"
date: 2023-07-24
lastmod: 2027-01-01
toc: true
draft: false
description: "Oefen WPA2, WPA3, PSK, 802.1X en IoT-segmentatie voor Network+ N10-009. Leg een labstoring vast en controleer het herstel."
genre: ["CompTIA Netwerk Plus Certificatie Examen", "Draadloze beveiliging", "IoT-toegang", "MAC-filtering", "Plaatsing van antenne", "Vermogensniveaus", "Klant Isolatie", "Isolatie gastnetwerk", "Vooraf gedeelde sleutels", "EAP", "Geofencing", "Captive portaal", "IoT-beveiliging", "Draadloze netwerken", "Cyberbeveiliging", "IT-certificering", "Basiskennis netwerken", "Informatie Technologie", "Online leren", "Professionele ontwikkeling"]
tags: ["CompTIA Netwerk Plus", "Netwerk Plus Cursus", "Draadloze beveiliging", "IoT-toegang", "MAC-filtering", "Plaatsing van antenne", "Vermogensniveaus", "Klant Isolatie", "Isolatie gastnetwerk", "Vooraf gedeelde sleutels", "EAP", "Geofencing", "Captive portaal", "IoT-beveiliging", "Draadloze netwerken", "Cyberbeveiliging", "IT-certificering", "Basiskennis netwerken", "Online leren", "Professionele ontwikkeling", "Draadloze netwerkbeveiliging", "Draadloze technologie", "Beste praktijken voor netwerkbeveiliging", "Beveiliging van IoT-apparaten", "FCC Guidelines", "Netwerkbeveiligingsmaatregelen", "Optimalisatie van draadloze netwerken", "Draadloze netwerkprestaties", "IoT-netwerk segmentatie", "Draadloze netwerkverificatie"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Een cartoonillustratie van een slot dat een draadloze netwerkverbinding beveiligt."
coverCaption: "Ontgrendel de kracht van veilige draadloze netwerken en IoT-toegang"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Terug naar de Network+-cursus](/network-plus-start)

Draadloze netwerken zijn een integraal onderdeel van ons leven geworden, ze bieden handige connectiviteit en maken het Internet of Things (IoT) mogelijk. Met de toenemende prevalentie van draadloze technologie is het echter van het grootste belang om te zorgen voor **draadloze beveiliging**. In dit artikel bespreken we de belangrijkste overwegingen voor het beveiligen van draadloze netwerken en het beheren van IoT-toegang.

## Toegang beperken op MAC-adres en antennes plaatsen {#mac-filtering-en-juiste-plaatsing-van-antennes-implementeren}

**MAC-filtering** staat verbindingen toe of weigert ze op basis van een lijst met adressen. De lijst helpt bij inventarisatie en eenvoudige toegangsregels. Een zichtbaar MAC-adres valt na te bootsen. Gebruik voor een persoonlijk netwerk **WPA3 of WPA2** met een sterke wachtzin. Kies **zakelijke authenticatie** voor beheerde gebruikers. Bepaal de dekking met de antenneplaatsing en controleer authenticatie apart. Zie de [beveiligingsrichtlijnen van Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Plan de antenneposities op basis van obstakels en de gewenste dekking. Meet het signaal aan de rand van het dekkingsgebied en controleer de authenticatie afzonderlijk.

## De juiste vermogensniveaus instellen voor draadloze netwerken

Het instellen van de juiste vermogensniveaus voor draadloze netwerken is cruciaal voor het handhaven van de beveiliging. Als het energieniveau te hoog is ingesteld, kan het signaal zich buiten het gewenste dekkingsgebied uitstrekken, waardoor het risico op onbevoegde toegang toeneemt. Omgekeerd kan een te laag energieniveau resulteren in slechte netwerkprestaties en een beperkte dekking.

Het is belangrijk om een **site survey** uit te voeren en de dekkingsvereisten te analyseren voordat u de vermogensniveaus configureert. Door een grondig onderzoek uit te voeren, kunt u de optimale vermogensinstellingen voor uw draadloze netwerk bepalen, waarbij dekking en beveiliging effectief in balans worden gebracht.

## Draadloze clientisolatie en gastnetwerkisolatie configureren

**Clientisolatie** beperkt direct verkeer tussen apparaten op hetzelfde toegangspunt of netwerksegment. Ze vermindert enkele aanvalspaden tussen clients. Controleer het bereik van de isolatie en test welke gedeelde gateways of segmenten bereikbaar blijven.

Een ander belangrijk aspect is de isolatie van gastnetwerken. Gastnetwerken bieden internettoegang aan bezoekers terwijl ze geïsoleerd worden van het hoofdnetwerk. Dit voorkomt ongeoorloofde toegang tot gevoelige bronnen en beschermt de integriteit van het primaire netwerk.

## Vooraf gedeelde sleutels (PSK) en authenticatiemethoden met EAP {#inzicht-in-preshared-keys-psks-en-eap-extensible-authentication-protocol}

Als het aankomt op het beveiligen van draadloze netwerken, is het essentieel om **preshared keys** (PSK's) en **EAP** (Extensible Authentication Protocol) te begrijpen. PSK's zijn wachtwoorden die gedeeld worden tussen het draadloze toegangspunt en clientapparaten. Ze worden gebruikt om een beveiligde verbinding op te zetten en ongeautoriseerde toegang te voorkomen.

Aan de andere kant is EAP een authenticatieraamwerk dat een robuuster en schaalbaar authenticatiemechanisme biedt. Het biedt verschillende methoden zoals EAP-TLS, EAP-TTLS en PEAP, die sterkere authenticatie en bescherming tegen afluisteren en onbevoegde toegang mogelijk maken.

## Locatiegebonden toegangsregels en het aanmeldportaal {#verkennen-van-geofencing-en-captive-portal-voor-verbeterde-draadloze-beveiliging}

Geofencing en aanmeldportaal zijn geavanceerde technieken die de draadloze beveiliging verder kunnen verbeteren. Geofencing omvat het definiëren van virtuele grenzen en het beperken van netwerktoegang op basis van de geografische locatie van apparaten. Dit is vooral nuttig in scenario's waar het netwerk alleen toegankelijk mag zijn binnen een specifiek fysiek gebied.

Een aanmeldportaal biedt een pagina voor aanmelding, betaling of acceptatie van voorwaarden voordat gebruikers bredere toegang krijgen. Door alleen voorwaarden te accepteren blijft de identiteit van de gebruiker onbevestigd. Combineer de portal met passende wifi-authenticatie, netwerksegmentatie en beperkte gasttoegang.

## Overwegingen voor IoT-toegang en beveiliging van IoT-apparaten

De snelle verspreiding van IoT-apparaten brengt nieuwe uitdagingen met zich mee op het gebied van beveiliging. IoT-apparaten hebben vaak beperkte computermiddelen en kunnen ingebouwde beveiligingsfuncties missen. Daarom is het beveiligen van IoT-apparaten en het beheren van IoT-toegang cruciaal om ongeautoriseerde toegang en mogelijke uitbuiting te voorkomen.

Enkele belangrijke overwegingen voor het beveiligen van IoT-apparaten zijn:

1. **Unieke referenties**: Zorg ervoor dat elk IoT-apparaat een unieke gebruikersnaam en wachtwoord heeft om onbevoegde toegang te voorkomen.
2. **Firmware-updates**: Werk de firmware van IoT-apparaten regelmatig bij om beveiligingslekken te verhelpen en de algehele beveiliging te verbeteren.
3. **Netwerksegmentatie**: Segmenteer het netwerk om IoT-apparaten te scheiden van kritieke bronnen om potentiële schade te beperken in geval van een inbreuk.
4. **Firewallregels**: Configureer firewallregels om het inkomende en uitgaande verkeer van IoT-apparaten te controleren en alleen noodzakelijke communicatie toe te staan.

Door deze overwegingen te volgen, kunt u de beveiliging van uw IoT-ecosysteem versterken.

______

Concluderend, het beveiligen van draadloze netwerken en het beheren van IoT-toegang zijn cruciaal voor het in stand houden van een robuuste en beschermde digitale omgeving. Door **MAC filtering** te implementeren, geschikte energieniveaus in te stellen, isolatie van client- en gastnetwerken te configureren, PSK's en EAP te begrijpen, geofencing en aanmeldportaal te onderzoeken en IoT-specifieke beveiligingsmaatregelen te overwegen, kunnen organisaties en individuen de risico's beperken die gepaard gaan met draadloze technologie en IoT-apparaten. Met steeds veranderende bedreigingen is het belangrijk om op de hoogte te blijven van de nieuwste beveiligingspraktijken en zich te houden aan relevante **overheidsvoorschriften** zoals de **Federal Communications Commission (FCC)** richtlijnen.

Vergeet niet dat het beveiligen van draadloze netwerken en IoT-apparaten een continu proces is dat regelmatige evaluatie, updates en proactieve maatregelen vereist. Door beveiliging prioriteit te geven en beproefde werkwijzen te volgen, kunt u zorgen voor een veiligere en betrouwbaardere draadloze omgeving.

## Referenties

- [NIST SP 800-48 Rev. 1 (ingetrokken, historische bron)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [CompTIA Network+-certificeringsexamen](https://www.comptia.org/certifications/network)

## Examendoelen voor draadloze dreigingen en toegangssituaties

Een kwaadaardige dubbelganger imiteert een vertrouwd draadloos netwerk om clients te lokken. Een onbevoegd toegangspunt (AP) is zonder toestemming aangesloten op de beheerde omgeving of werkt in de buurt. Een gastnetwerk scheidt bezoekers van personeelsvoorzieningen. Een aanmeldportaal begeleidt toegang zonder versleuteling of identiteitscontrole te vervangen. Leg voor eigen apparaten (BYOD) aanmelding, toegang en afmelding vast. Beperk IoT-apparaten tot noodzakelijke routes en diensten.

Herken aanvallen aan de gevolgen. Een overvloed aan MAC-adressen overbelast de adrestabel van een switch en verstoort het doorsturen. ARP-vergiftiging of -vervalsing koppelt laag 3 verkeerd aan laag 2. DNS-vergiftiging of -vervalsing wijzigt het resultaat van naamomzetting. Sociale manipulatie verleidt iemand om aanmeldgegevens te delen of een verbinding goed te keuren. Vergelijk gegevens van switch, DHCP, ARP, DNS, authenticatie en draadloze controller voordat je een oorzaak aanwijst. Segmentatie, geauthenticeerde toegang, beveiligd beheer en meldingen beperken de blootstelling. Geef elke maatregel een test en verantwoordelijke.

### Incidentmeldingen indelen naar gevolgen (doel 4.2)

Kies per fictieve melding een reactie. Behandel elke mogelijke oorzaak als hypothese tot de gegevens overeenstemmen.

| Melding | Gevolg en eerste verdedigende controle |
|---|---|
| De dienst reageert niet meer tijdens een verzoekpiek. | **Dienstweigering (DoS)** schaadt de beschikbaarheid. Een verspreide aanval (DDoS) heeft meerdere bronnen. Vergelijk verkeer aan de aanvoerzijde, serverbelasting en verwachte vraag voordat je een piek als aanval aanmerkt. |
| Meerdere gebruikers zien na de wifi-verbinding een onverwachte certificaatwaarschuwing. | Een **aanval door een tussenpersoon** bedreigt vertrouwelijkheid of integriteit door verkeer te observeren of wijzigen. Stop getroffen sessies. Controleer het verwachte certificaat, de beheerde AP-lijst en goedgekeurde proxywijzigingen. |
| Een resolver geeft meerdere clients een onverwacht adres. | **DNS-vervalsing** geeft een vals antwoord. **Cachevergiftiging** bewaart foute gegevens voor latere vragen. Vergelijk betrouwbare gezaghebbende records, TTL’s en resolverlogboeken. |
| Na een misleidend aanmeldbericht volgt een apparaatmelding. | **Phishing** zet iemand onder druk om gegevens te delen of acties goed te keuren. **Malware** is schadelijke software. Bewaar bericht en apparaatbewijs, volg het inperkingsbeleid en controleer andere apparaten op dezelfde symptomen. |
| Een bezoeker volgt een medewerker zonder pas door een beveiligde deur. | **Meelopen zonder controle** omzeilt individuele toegangscontrole. Meld dit bij de fysieke beveiliging en bewaar toegangslogboeken. |

### Twee fouten in adrestoewijzing onderscheiden (doel 4.2)

Een **onbevoegde DHCP-server** verstrekt leases zonder toestemming. Een client krijgt soms een bruikbaar adres met een onverwachte gateway of resolver. Vergelijk leasebron en opties met de goedgekeurde DHCP-lijst. Bewaar het bewijs en meld afwijkingen. Bij uitputting heeft de geldige server geen vrij adres voor nieuwe clients. Controleer het aantal beschikbare leases voordat je de storing aan een onbevoegde dienst toeschrijft.

### Een onjuiste aanname over doorsturen herkennen (doel 4.2)

Bij **overbelasting met MAC-adressen** leert een switch met volle tabel soms geen nieuwe bestemmingen. Afhankelijk van het beleid bereikt onbekend unicastverkeer dan extra poorten binnen het VLAN. **ARP-vergiftiging** laat een onjuiste buurkoppeling op een host achter. Vergelijk de leergebeurtenissen van de switch met de gatewayvermelding van die host. Een onverwachte koppeling bedreigt aflevering of bereikbaarheid. Controleer goedgekeurde omschakelingen voordat je de melding doorzet.

## Volgende stappen

Ga verder met [Detectie- en preventiemethoden (Engels)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) of keer terug naar de [Network+-cursus](/network-plus-start/).

## Praktijklab, stap 10: draadloze beveiliging

Breid de [gedeelde cursustopologie](/network-plus-start/#opbouwend-n10-009-lab) uit in een geïsoleerde kopie van de simulator. Sla de beginsituatie op als `10-before`.

Configureer en controleer. Maak een diagram, configuratie, opname, logboek, melding of testverslag over WPA2, WPA3, PSK, 802.1X, EAP-certificaten, beschermde frames, netwerksegmenten voor gasten en IoT, isolatie en sleutelrotatie. Koppel elke keuze aan R1, R2, SW1, SW2, AP1, SRV1 of een eindpunt in de topologie. Leg de verwachte en waargenomen resultaten vast.

### Storing invoeren en herstellen

Plaats IOT1 in het personeels-VLAN of gebruik een zwakke testsleutel. Herstel de segmentatie en verwijder de testinloggegevens.

### Inleveren en beoordelingscriterium

Lever `10-network-plus-course-wireless-security-iot-access.md` in met doel, betrokken knooppunten, risico, terugdraaiprocedure en bewijs van beginsituatie, storing, herstel en opruiming.

Geslaagd. Het verslag behandelt alle onderwerpen, onderbouwt de diagnose met bewijs en toont herstel van de vereiste dienst en verwijdering van de testwijzigingen aan.

[Vorige stap](/network-plus/network-plus-course-wireless-standards-technologies/) | [Volgende stap (Engels)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Herhaalbare uitvoering en ingevuld voorbeeld

Gebruik AP1 en AP2 om het netwerk met WPA2-PSK te segmenteren. Test de verbinding van LAP1 met SRV1 en van IOT1 met de vereiste DNS-dienst. Blokkeer andere IoT-bestemmingen met een ACL op R1. Leg één toegestane en één geblokkeerde verkeersstroom vast. De ingebouwde toegangspunten van Packet Tracer bootsen geen volledige certificaatketen voor zakelijke EAP na. Gebruik het meegeleverde verwachte resultaat: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Vermeld dat dit een voorbeeldtranscript is.

### Belangrijkste bron

- [Doelstellingen voor het CompTIA Network+ N10-009-examen, versie 4.0](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Huidige examendoelen N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
