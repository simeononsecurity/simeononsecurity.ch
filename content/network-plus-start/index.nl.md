---
title: "CompTIA Network+ N10-009-cursus met practica voor het oplossen van netwerkstoringen"
date: 2023-07-28
toc: true
draft: false
description: "Oefen N10-009-probleemoplossing met opeenvolgende labs, een eindopdracht met drie storingen, aangeleverde logboeken en een IPv6-retourrouteoefening."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Netwerken", "Certificeringscursus"]
tags: ["CompTIA Network+", "N10-009", "netwerklab", "netwerkconcepten", "netwerkimplementatie", "netwerkoperaties", "netwerkbeveiliging", "netwerkprobleemoplossing", "examentraining"]
course_landing: true
course_keywords: ["netwerkprobleemoplossing"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Cartoonillustratie van een persoon met een Network+ certificeringsbadge, omringd door netwerkapparaten en kabels, die de Network+ Mastery Course voorstelt."
coverCaption: "Versterk je netwerkcarrière"
---

**Het N10-009-examen heeft vijf domeinen.** Controleer elk onderwerp aan de hand van de officiële doelstellingen voordat je je examen plant. Deze cursus is een studiegids en geen vervanging voor begeleide configuratieoefening.

| Domein | Weging | Studiefocus |
|---|---:|---|
| **Netwerkconcepten** | 23% | Protocollen, adressering, poorten en architectuur |
| **Netwerkimplementatie** | 20% | Routering, switching, draadloos en fysieke installatie |
| **Netwerkoperaties** | 19% | Monitoring, documentatie, diensten en herstel |
| **Netwerkbeveiliging** | 14% | Toegang, segmentatie, hardening en dreigingen |
| **Netwerkprobleemoplossing** | 24% | Methode, foutisolatie, hulpmiddelen en bewijs |

## Bronnen

Raadpleeg de [PDF van N10-009, versie 6.0](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652) voor de actuele onderwerpnamen. De AzureEdge-link hieronder gaat naar versie 4.0.

- [Tips om CompTIA-examens te halen](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Network+ oefentest](/network-plus-practice-test/)
- [Officiële examendoelstellingen voor Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Video's van Professor Messer over Network+](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Aanvullende leermiddelen](/recommendations/learning_resources/)

## Domein 1: Netwerkconcepten (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Een informatieve afbeelding met onderling verbonden netwerkknooppunten die de lagen van het OSI-model en hun functies tonen. Elke laag heeft een eigen kleur en label, als visuele gids voor de lagen en hun onderlinge werking." caption="De netwerklagen doorgronden: een visuele gids voor de basis van het OSI-model." >}}

### [OSI-pakkettracering en virtuele netwerken](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#inleiding-tot-netwerkfundamenten}

- Inleiding tot het belang van netwerkfundamenten
- Overzicht van het OSI-model en encapsulatieconcepten
- Verkenning van netwerktopologieën en hun kenmerken
- Gedetailleerde uitleg van de zeven lagen van het OSI-model
- Functies, protocollen en voorbeelden per laag
- De rol van encapsulatie bij datatransmissie
- Verschillende netwerktopologieën: bus, ster, ring, mesh en hybride
- Voordelen, nadelen en toepassingen per topologie
- De invloed van topologie op netwerkprestaties en fouttolerantie
- Vergelijking van LAN, WAN, MAN, PAN en WLAN
- Reikwijdte en typische toepassingen per netwerktype
- Het verschil tussen client-server- en peer-to-peernetwerken
- ICMP en HTTP via een router volgen, herstel van de uplink controleren en moderne netwerkontwerpen vergelijken

[Vind een verkeerde VLAN-toewijzing](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Controleer wat een GRE-tunnel beveiligt (doelstellingen 1.4 en 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Kabels, connectoren en IP-adressering (in het Engels)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#kabels-connectoren-en-ip-adressering}

- Overzicht van kabeltypen en hun juiste gebruik
- Connectoren, afsluitnormen en glasvezeltypen
- Subnetten configureren en IP-adresseringsschema's begrijpen

### [Poorten, protocollen en netwerkdiensten (in het Engels)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#poorten-protocollen-en-netwerkdiensten}

- Veelgebruikte poorten en protocollen en hun toepassingen
- Versleutelde alternatieven voor veilige communicatie
- IP-protocoltypen en verbindingsgericht versus verbindingsloos

### [Netwerkdiensten, DHCP, DNS en veilige tijd](/network-plus/network-services-connectivity-options-architecture/) {#netwerkdiensten-connectiviteitsopties-en-architectuur}

- Verkenning van DHCP-, DNS- en NTP-diensten en hun werking
- [Vergelijk bij een mislukte DHCP-toewijzing de gegevens van client, relay en server](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Controleer ouderdom, afwijking en authenticatie van een tijdmeting](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Controleer DNSSEC via een versleutelde verbinding](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Onderzoek een negatief DNS-antwoord in de cache](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Basisarchitectuur van bedrijfs- en datacenternetwerken
- Samenvatting van cloudconcepten en connectiviteitsopties
- Verschillende verbindingstypen in storage area networks
- Fibre Channel-, FCoE- en iSCSI-technologieën

### [Cloudcomputing en infrastructuurconcepten (in het Engels)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#cloudcomputing-en-infrastructuurconcepten}

- Implementatiemodellen: publiek, privaat, hybride en community
- Servicemodellen: SaaS, IaaS, PaaS en DaaS
- Inleiding tot infrastructure as code en het belang ervan voor automatisering
- Beveiligingsaspecten van cloudcomputing en multitenancy
- Elasticiteit en schaalbaarheid in netwerken
- Het belang van netwerkbeveiligingsmaatregelen


## Domein 2: Netwerkimplementatie (20%)

{{< figure src="network-devices-management.webp" alt="Een afbeelding van een netwerktechnicus die een bedieningspaneel beheert met verschillende netwerkapparaten, zoals routers, switches en access points. De technicus sluit kabels aan, configureert instellingen en optimaliseert netwerkprestaties. De apparaten hebben labels en kleuren voor de duidelijkheid." caption="Het netwerk beheersen: efficiënt beheer van netwerkapparaten." >}}

### [Inleiding tot netwerkapparaten (in het Engels)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#inleiding-tot-netwerkapparaten}

- Overzicht van netwerkapparaten en hun rollen
- Uitleg over Layer 2-switches, routers, hubs, access points en meer
- Vergelijking van netwerkapparaten en hun kenmerken

### [Routeringstechnologieën en -concepten](/network-plus/routing-technologies-concepts/)

- [Controleer de vertraging in de uitgaande wachtrij](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Dynamische routeringsprotocollen: RIP, OSPF, EIGRP, BGP
- Link-state-, distance-vector- en hybride routeringsprotocollen
- Configuratie en gebruik van statische routering en standaardroutes

### [QoS-wachtrijen, verkeersdosering en verkeersbegrenzing (in het Engels)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#bandbreedtebeheer-en-qos}

- [Bereken de wachtrij bij een verkeerspiek en kies hoe je de snelheid begrenst (in het Engels)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Inleiding tot bandbreedtebeheer en traffic shaping
- Principes en technieken van quality of service (QoS)
- QoS toepassen om netwerkverkeer prioriteit te geven

### [Ethernet-switchingfuncties en -configuraties (in het Engels)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#ethernet-switchingfuncties-en--configuraties}

- Configuratie en inzet van VLAN's en voice-VLAN's
- Poortconfiguraties, tagging en aggregatie
- Poortbeveiliging, mirroring en jumbo frames toepassen

### [ARP-koppelingen en controle van IPv6-adresconflicten](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#address-resolution-protocol-arp-en-neighbor-discovery-protocol}

- ARP en de rol ervan bij het omzetten van IP-adressen naar MAC-adressen
- Neighbor Discovery Protocol (NDP) in IPv6-netwerken
- Veelvoorkomende problemen met ARP en NDP oplossen

[Vergelijk ARP-bewijs voor DHCP en vaste adressen](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Controleer het herstel na een IPv6-adresconflict](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Draadloze standaarden en technologieën](/network-plus/network-plus-course-wireless-standards-technologies/)

- De 802.11-standaarden a, b, g, n, ac en ax
- Frequenties, bereik en channel bonding in draadloze netwerken
- Antennetypen, versleutelingsstandaarden en SSID-configuraties

### [Cellulaire technologieën en draadloze communicatie (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#cellulaire-technologieën-en-draadloze-communicatie}

- Cellulaire technologieën: CDMA, GSM, LTE, 3G, 4G, 5G
- MIMO en MU-MIMO in draadloze communicatie
- Ontwikkelingen en gevolgen van cellulaire netwerken


## Domein 3: Netwerkoperaties (19%)

{{< figure src="network-performance-monitoring.webp" alt="Een afbeelding van een network operations center (NOC) met meerdere schermen die realtime prestatiegegevens, logboeken en gegevens van omgevingssensoren tonen. Technici bewaken en beheren de netwerkprestaties en pakken problemen aan. Het NOC is overzichtelijk ingericht en beschikt over geavanceerde monitoringtools." caption="Netwerkprestaties optimaliseren: in het network operations center (NOC)." >}}

### [Prestatiemonitoring en -beheer (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#prestatiemonitoring-en--beheer}
- Inleiding tot prestatiegegevens en sensoren
- Prestatiegegevens van apparaten en chassis
- Temperatuur, CPU-gebruik en geheugen bewaken
- Netwerkgegevens: bandbreedte, latentie en jitter
- Overzicht van SNMP (eenvoudig protocol voor netwerkbeheer)
- Traps, OID's en MIB's gebruiken voor monitoring

### [Gebeurtenissen vastleggen in netwerklogboeken (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#netwerklogboeken-en-logging}
- Het belang van logboeken van netwerkapparaten
- Logboekreviews en hun betekenis
- Soorten logboeken: verkeerslogboeken, auditlogboeken, syslog
- Logniveaus en ernstniveaus
- Interfacestatistieken en hun interpretatie
- Interfacefouten of waarschuwingen bewaken

### [Omgevingsfactoren en sensoren (in het Engels)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#omgevingsfactoren-en-sensoren}
- Omgevingsfactoren bewaken: temperatuur, luchtvochtigheid, elektrisch
- Het belang van wateroverlast bewaken en de invloed ervan op het netwerk
- Baselines en hun betekenis voor netwerkmonitoring
- Overzicht van NetFlow-gegevens voor netwerkanalyse
- Uptime en downtime van het netwerk volgen

### [Plannen, procedures en beleid (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#plannen-procedures-en-beleid}
- Inleiding tot plannen en procedures in netwerkoperaties
- Changemanagement en de rol ervan bij netwerkstabiliteit
- Incidentresponseplan, noodherstelplan en bedrijfscontinuïteitsplan
- Systeemlevenscyclus en de invloed ervan op netwerkoperaties
- Standaardprocedures (SOP's) voor netwerkbeheer

### [Documentatie en beleid (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#documentatie-en-beleid}
- Het belang van organisatiedocumenten en beleid
- Veelvoorkomende documentatie: netwerkdiagrammen, bekabelingsdiagrammen
- Siteonderzoeksrapporten en audit- en beoordelingsrapporten
- Basisconfiguraties en hun rol in netwerkbeheer
- Veelvoorkomende overeenkomsten: NDA, SLA, MOU

### [Netwerkbeschikbaarheid en veerkracht (in het Engels)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#netwerkbeschikbaarheid-en-veerkracht}
- Concepten voor hoge beschikbaarheid (HA) en disaster recovery (DR)
- Loadbalancing en de rol ervan bij netwerkbeschikbaarheid
- Multipathing en NIC-teaming voor redundantie
- Redundante hardware en clustering voor meer netwerkveerkracht
- Faciliteiten en infrastructuur voor netwerkuptime

### [Back-up en herstel (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#back-up-en-herstel}
- Het belang van back-up en herstel van netwerkapparaten
- Apparaatstatus en configuratie back-uppen en herstellen
- De verschillende herstelsites: koud, warm, heet en cloud
- Redundantie en hoge beschikbaarheid (HA) toepassen
- MTTR, MTBF, RTO en RPO in netwerkoperaties

## Domein 4: Netwerkbeveiliging (14%)

{{< figure src="network-security-administration.webp" alt="Een afbeelding van een netwerkbeheerder die een netwerkfirewall configureert, access control lists (ACL's) toepast en patch- en firmware-updates op netwerkapparaten beheert. De beheerder werkt nauwgezet aan betere netwerkbeveiliging en bescherming tegen kwetsbaarheden." caption="Netwerkbeveiliging versterken: waakzaamheid van de beheerder in de praktijk." >}}

### [Technieken voor netwerkhardening (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#technieken-voor-netwerkhardening}
- Inleiding tot netwerkhardening
- Aanbevolen werkwijzen voor netwerkhardening
- SNMP (eenvoudig protocol voor netwerkbeheer), beveiligen
- Router Advertisement (RA) Guard toepassen
- Poortbeveiliging en dynamic ARP inspection configureren
- Control plane policing en private VLAN's

### [Fysieke beveiliging en het belang ervan (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#fysieke-beveiliging-en-het-belang-ervan}
- Het belang van fysieke beveiliging
- Aanbevolen werkwijzen voor fysieke beveiliging toepassen
- Switchpoorten beveiligen en overbodige diensten uitschakelen
- Standaardwachtwoorden wijzigen en wachtwoordcomplexiteit afdwingen
- DHCP snooping toepassen en de standaard-VLAN wijzigen

### [Firmware en softwarecorrecties beheren (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#patch--en-firmwarebeheer}
- Het belang van patch- en firmwarebeheer voor netwerkbeveiliging
- Aanbevolen werkwijzen voor patches en firmware-updates
- Access control lists en rolgebaseerde toegang configureren
- Firewallregels en impliciete en expliciete deny begrijpen
- Draadloze beveiliging en aanbevolen werkwijzen

### [Draadloze beveiliging en IoT-toegang](/network-plus/network-plus-course-wireless-security-iot-access/)
- MAC-filtering en een juiste antenneplaatsing toepassen
- Geschikte zendvermogens instellen voor draadloze netwerken
- Cliëntisolatie en gastnetwerkscheiding configureren
- Preshared keys (PSK's) en EAP (uitbreidbaar authenticatieprotocol) begrijpen
- Toegang beperken per geografisch gebied en gasten laten aanmelden via een webportaal
- Aandachtspunten voor IoT-toegang en het beveiligen van IoT-apparaten

### [Detectie- en preventiemethoden (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#detectie--en-preventiemethoden}
- Detectiemethoden voor netwerkbeveiliging
- Cameragebaseerde detectie en bewegingsdetectie toepassen
- Assettags en manipulatiesensoren gebruiken
- Training van medewerkers en de rol ervan bij preventie
- Toegangsbeheershardware zoals badgelezers en biometrie toepassen
- Het belang van afgesloten racks, kasten en toegangssluiizen

### [Afvoer en opschoning van assets (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#afvoer-en-opschoning-van-assets}
- Aanbevolen werkwijzen voor het afvoeren van assets in netwerkbeveiliging
- Fabrieksinstellingen herstellen en configuraties wissen
- Apparaten opschonen voor afvoer om gegevens te beschermen
- Juiste methoden om netwerkassets veilig af te voeren


## Domein 5: Netwerkprobleemoplossing (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="Een afbeelding van een netwerktechnicus die diagnostische hulpmiddelen gebruikt, zoals een kabeltester en een laptop met netwerksoftware, om connectiviteitsproblemen op te sporen en op te lossen. De technicus staat bij een netwerkrack met kabels." caption="Netwerkprobleemoplossing in de praktijk: een technicus lost connectiviteitsproblemen op." >}}

### [Methodiek voor netwerkprobleemoplossing](/network-plus/network-troubleshooting-methodology/)

- Inleiding tot netwerkprobleemoplossing
- Het probleem vaststellen: gegevens verzamelen, gebruikers bevragen en symptomen bepalen
- Een theorie over de waarschijnlijke oorzaak opstellen: meerdere invalshoeken bekijken en het OSI-model gebruiken
- De theorie testen om de oorzaak te bepalen: theorieën bevestigen of opnieuw opstellen
- Een actieplan opstellen: het probleem oplossen en mogelijke gevolgen benoemen
- De oplossing toepassen of escaleren: het probleem verhelpen of zo nodig escaleren
- De volledige werking van het systeem controleren: bevestigen dat het probleem is opgelost en preventieve maatregelen nemen
- Bevindingen, acties, resultaten en lessen documenteren. Controleer of de gebruiker de oorspronkelijke taak voltooit voordat je de melding sluit.
- [Plan een reparatie die je kunt terugdraaien](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Kabelconnectiviteitsproblemen oplossen (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#kabelconnectiviteitsproblemen-oplossen}
- Veelvoorkomende kabelaspecten: doorvoer, snelheid en afstand
- Afgeschermde en niet-afgeschermde kabels, plenum- en riserkabels
- Kabeltoepassingen: rollover- en consolekabels, crossoverkabels en Power over Ethernet
- Veelvoorkomende kabelproblemen oplossen: demping, interferentie, onjuiste pinout, slechte poorten, open en kortsluiting en meer
- Essentiële hulpmiddelen voor kabelproblemen: krimptang, punchdown-tool, toongenerator, kabeltester en meer

### [Netwerktools, gatewayherstel en linkburen](/network-plus/network-plus-course-network-software-tools-commands/) {#netwerksoftwaretools-en--commando}
- Essentiële netwerksoftware: WiFi-analyzer, protocolanalyzer, bandbreedtetester en meer
- Opdrachtregelprogramma's: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert en meer
- Basiscommando's voor netwerkplatformen bij probleemoplossing: `show interface`, `show config`, `show route` en meer. Controleer vóór uitvoering de syntaxis voor het besturingssysteem van het apparaat.
- Aandachtspunten bij netwerksoftware en -commando's: configuratie van apparaten, routeringstabellen en meer
[Controleer welke switch op de uplink is aangesloten](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Algemene netwerkproblemen oplossen (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#algemene-netwerkproblemen-oplossen}
- Veelvoorkomende netwerkproblemen: collisies, broadcast storms, dubbele MAC- en IP-adressen, asymmetrische routering en meer
- Technieken voor specifieke problemen: switching loops, routeringslussen, problemen met DHCP-servers en meer
- Netwerkprestaties en baselines
- Beveiligingsproblemen aanpakken: firewallinstellingen, geblokkeerde diensten, poorten en adressen en meer
- Uitdagingen met DNS, NTP, BYOD en gelicentieerde functies

## Opbouwend N10-009-lab

Gebruik **Cisco Packet Tracer**, de nieuwste stabiele niet-bèta-versie die Cisco Networking Academy aanbiedt. De basislijn gebruikt alleen ingebouwde Packet Tracer-apparaten. Je hoeft geen IOS-image te downloaden. Houd het project geïsoleerd van productienetwerken.

**Vereisten:** Een computer die door de huidige Packet Tracer-versie wordt ondersteund, een gratis account bij Cisco Networking Academy en toestemming om software te installeren en projectbestanden op te slaan.

**Tijd:** Reken op 20 tot 30 uur voor de 29 controlepunten en 3 uur voor de praktische eindopdracht.

### Topologie

```text
Internetwolk
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                  AP2 )) IOT1
```

- **R1** routeert campus-VLAN's en verbindt met R2 via `10.255.0.0/30`.
- **R2** staat voor de WAN-rand. De loopback `198.51.100.1/32` staat voor een extern testdoel.
- **SW1** en **SW2** gebruiken twee links voor later werk met VLAN's, spanning tree en aggregatie.
- **AP1** levert de SSID voor medewerkers op VLAN 10. **AP2** levert de IoT-SSID op VLAN 40.
- **PC-A**, **PC-B**, **LAP1** en **IOT1** vormen de testeindpunten.
- **SRV1** is aangesloten op SW2 in VLAN 30 op `10.10.30.10/24`. Het apparaat levert de ondersteunde Packet Tracer-diensten zodra de lessen die toevoegen.

### Adresplan

| Segment | IPv4-prefix | IPv6-documentatieprefix | Gateway |
|---|---|---|---|
| **VLAN 10 Gebruikers** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` en `::1` |
| **VLAN 20 Spraak** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` en `::1` |
| **VLAN 30 Servers** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` en `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` en `::1` |
| **VLAN 99 Beheer** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` en `::1` |
| **R1 naar R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

Het blok `2001:db8::/32` is gereserveerd voor documentatie. Het lab gebruikt het om botsingen met echte IPv6-toewijzingen te voorkomen.

De basisconfiguratie controleert de IPv4-verbinding met R2. Stel het gereserveerde IPv6-transitadres voor R2 in tijdens de optionele [oefening over de IPv6-retourroute (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53), in een aparte kopie van het project.

### Packet Tracer legaal verkrijgen

1. Maak een account bij Cisco Networking Academy aan of gebruik een bestaand account.
2. Schrijf je in voor de gratis cursus [Introductiecursus Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000) van Cisco.
3. Download de nieuwste stabiele niet-bèta-installer uit de cursus. Gebruik geen mirror, gedeelde installer of IOS-image van derden.
4. Installeer het pakket voor je besturingssysteem, accepteer de licentie van Cisco en meld je aan.
5. Open **Help > About**. Noteer de versie in `00-environment.md`.

### Apparateninventaris

Voeg deze ingebouwde apparaten toe:

| Labnaam | Packet Tracer-apparaat | Aantal |
|---|---|---:|
| **R1, R2** | 2911-router | 2 |
| **SW1, SW2** | 2960-switch | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Willekeurig draadloos IoT-eindapparaat | 1 |

### Exacte poorttoewijzing

| Apparaatpoort | Verbonden poort | Rol |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Gerouteerde transit |
| **R1 G0/1** | SW1 G0/1 | 802.1Q campus-trunk |
| **SW1 G0/2** | SW2 G0/1 | 802.1Q switch-trunk |
| **SW1 F0/1** | PC-A F0 | VLAN 10-toegang |
| **SW2 F0/1** | SRV1 F0 | VLAN 30-toegang |
| **SW2 F0/2** | PC-B F0 | VLAN 10-toegang |
| **SW2 F0/3** | AP1 Port 0 | VLAN 10-toegang medewerkers |
| **SW2 F0/4** | AP2 Port 0 | VLAN 40 IoT-toegang |
| **LAP1 Wireless0** | AP1-radio | Draadloos medewerkers |
| **IOT1 draadloos** | AP2-radio | Draadloos IoT |

Gebruik koperen straight-through-verbindingen voor alle bekabelde verbindingen. Packet Tracer regelt de mediumafhankelijke Ethernet-crossover op deze apparaatmodellen.

### Basisconfiguratie van de router

Voer deze configuratie in op R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Voer deze configuratie in op R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Basisconfiguratie van de switch

Voer dit gedeelde blok in op beide switches:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

Voer op SW1 in:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

Voer op SW2 in:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Eindpunten instellen

Gebruik op elk eindpunt **Desktop > IP Configuration**:

| Eindpunt | IPv4-adres | Masker | Gateway | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Open het tabblad **Config** van elk access point. Geef AP1 de SSID `LAB-STAFF` en AP2 de SSID `LAB-IOT`. Kies WPA2-PSK wanneer beschikbaar. Maak een sleutel die alleen voor het lab dient en houd die buiten ingeleverde schermafbeeldingen. Verbind LAP1 met AP1 en IOT1 met AP2. Wijs LAP1 `10.10.10.30/24` en IOT1 `10.10.40.30/24` toe met hun VLAN-gateways.

### Basisverificatie

Voer uit:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Verwachte resultaten:

- R1 G0/0 en G0/1 tonen `up/up`.
- R1 vermeldt direct verbonden routes voor alle vijf VLAN's en `10.255.0.0/30`.
- SW1 en SW2 vermelden VLAN's 10, 20, 30, 40 en 99.
- De trunks staan alle vijf VLAN's toe.
- PC-A bereikt de eigen gateway, SRV1 en de loopback van R2.
- De trace naar `198.51.100.1` loopt via `10.10.10.1` en `10.255.0.2`.

Sla het bestand op als `network-plus-n10-009-baseline.pkt`. Sla daarna een tweede kopie op voor elk controlepunt. Bewerk het basislijnbestand niet.

### Beperkingen van Packet Tracer en de route met aangeleverd bewijs

Packet Tracer bootst niet elke N10-009-technologie na. Gebruik live Packet Tracer-werk alleen waar het gekozen apparaat het commando of de dienst ondersteunt. Gebruik voor de rest het ingevulde voorbeeldbewijs uit de bijbehorende les.

| Onderwerp | Route in de cursus |
|---|---|
| **Kabelmetingen, optische niveaus, OTDR, PoE-budgetten** | Analyseer het aangeleverde bewijs van de fysieke laag. Beweer geen gesimuleerde meting. |
| **Temperatuur, luchtvochtigheid, water, stroom en NetFlow** | Analyseer de aangeleverde voorbeeldbestanden in CSV-stijl en de drempelwaarden. |
| **LTE, 5G, echte RF-metingen** | Analyseer aangeleverde radio- en meetgegevens. |
| **Cloud-IAM, facturering, directe connectiviteit** | Gebruik het lokale papieren ontwerp en de aangeleverde route-policy-fixture. Je hebt geen cloudaccount of betaling nodig. |
| **SNMPv3, NTS, PTP, syslog TLS, geavanceerde RADIUS** | Gebruik aangeleverde commandotranscripten en gebeurtenisvoorbeelden wanneer Packet Tracer de functie mist. |
| **VRRP, loadbalancers, clusters, stroom, herstelsites** | Gebruik het aangeleverde failure-domain-record. Voer in Packet Tracer alleen failover van links en routes uit. |
| **Fysieke toegang, camera's, badges, afvoer, firmwarestoring** | Gebruik fictieve records. Zie het verwijderen van een project niet als fysieke beveiliging of opschoning van media. |

### Basisopstelling

1. Bouw de exacte apparateninventaris en poorttoewijzing.
2. Pas de router- en switchconfiguraties toe.
3. Pas de instellingen voor eindpunten en draadloos toe.
4. Voer elk verificatiecommando van de basislijn uit.
5. Los elke afwijking op voordat je controlepunt 1 start.
6. Sla de alleen-lezen basislijn op en exporteer de apparaatconfiguraties.

**Verwacht basisbewijs:** Elk eindpunt bereikt de eigen gateway. PC-A bereikt SRV1. R1 bereikt R2 op `10.255.0.2`. De MAC-tabel van de switch vermeldt elk aangesloten eindpunt op de verwachte access-poort.

**Basisartefact:** Sla `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` en de geëxporteerde configuraties op. Noteer de naam en versie van de simulator.

### Regels voor controlepunten

Elke les levert een genummerd artefact op. Elk artefact bevat:

- **Wijzigingsrecord** met doel, betrokken apparaten, risico en terugdraaistap
- **Bewijs vooraf** uit een commando, capture, diagram, teller of record
- **Storingsbewijs** uit de toegewezen gecontroleerde storing
- **Herstelbewijs** nadat de storing is opgeheven
- **Opruimverklaring** met de herstelde snapshot of de behouden goedgekeurde wijziging

Een controlepunt is geslaagd wanneer het verwachte bewijs klopt, de storing uit bewijs is gediagnosticeerd, de dienst na het opruimen terugkeert en het genoemde artefact bestaat.

## Praktische eindopdracht

Begin met een kopie van `network-plus-n10-009-baseline.pkt`. Gebruik deze drie vaste storingen, zodat een deelnemer geen partner nodig heeft:

1. Voer op SW2 `interface g0/1` en `switchport trunk allowed vlan 10,20,40,99` in.
2. Open op PC-A **Desktop > IP Configuration** en vervang de standaardgateway door `10.10.10.254`.
3. Verwijder op R2 `ip route 10.10.0.0 255.255.0.0 10.255.0.1` en voeg `ip route 10.10.0.0 255.255.0.0 Null0` toe.

Pas één storing tegelijk toe zonder de herstelstappen hieronder te lezen. Sla elke foutieve kopie op. Diagnoseer en herstel de storing volgens de methode van de cursus.

1. Open een ticket en noteer de omvang, getroffen gebruikers, veiligheidsgrenzen en starttijd.
2. Teken het verwachte pakketpad.
3. Verzamel bewijs over interfaces, VLAN's, routes, adressen, naamresolutie en diensten.
4. Rangschik minstens twee theorieën. Test eerst de theorie die het minst verstoort.
5. Herstel elke bevestigde oorzaak via een schriftelijk wijzigingsrecord.
6. Controleer na het herstel gebruikersverkeer, beheerverkeer, logboeken, tijd en monitoring.
7. Herstel de schone snapshot en herhaal de belangrijkste connectiviteitstests.

**Lever in:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` en `final-configs/`.

**Verwachte diagnoses:** Storing 1 isoleert SRV1 terwijl VLAN 10-verkeer de trunk blijft passeren. Storing 2 stopt PC-A buiten het eigen subnet. Storing 3 laat verkeer R1 verlaten, maar breekt het retourpad vanaf R2.

**Herstelcontrole:** Zet de toegestane lijst van SW2 terug naar `10,20,30,40,99`, de gateway van PC-A naar `10.10.10.1`, verwijder de Null0-route op R2 en herstel `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Herhaal de basislijncommando's en vergelijk de uitvoer met `00-connectivity.txt`.

**Slaaggrens:** Herken alle drie storingen, vermijd ongerelateerde wijzigingen, bewaar bewijs voor en na, herstel elke vereiste dienst, leg elk pakketpad uit en keer terug naar de exacte basisstatus.

### Praktische eindopdracht met aangeleverde gegevens

Gebruik voor de eindopdracht met drie storingen **de aangeleverde registraties** als je geen simulator of pakketopname hebt. Elke rij beschrijft een afzonderlijke proef vanuit de storingsvrije basisconfiguratie. PC-A en PC-B gebruiken VLAN 10. SRV1 gebruikt VLAN 30 en de loopbackinterface hoort bij R2. Pas de examendoelen 2.1, 2.2, 5.1, 5.3 en 5.5 toe. Noteer voor elke rij een waarschijnlijke oorzaak, een alternatieve verklaring en één controle voordat je de verwachte diagnoses hierboven bekijkt.

| Proef | Waarnemingen tijdens de storing |
|---|---|
| **A** | PC-A bereikt PC-B en de eigen gateway, maar SRV1 is onbereikbaar. De trunk van SW1 laat VLAN 30 toe. De lijst met toegestane VLAN’s op de trunk van SW2 bevat 10, 20, 40 en 99. De toegangspoort van SRV1 is actief in VLAN 30. |
| **B** | PC-A bereikt PC-B en de gateway uit de basisconfiguratie via hun adres. Op PC-A staat een andere gateway ingesteld. Op het lokale segment blijven ARP-verzoeken voor de ingestelde gateway onbeantwoord. PC-A bereikt SRV1 niet via het adres, terwijl PC-B hierin slaagt. |
| **C** | PC-A bereikt SRV1 en R1 bereikt de loopbackinterface van R2. R2 registreert een echoverzoek van PC-A. Voor PC-A kiest R2 de samengevatte route via `Null0`. PC-A ontvangt geen antwoord. |

**Vergelijk de waarnemingen.** A wijst op een beperking op de trunk, ook al laat diezelfde trunk verkeer van VLAN 10 door. B wijst op een verkeerde gateway op PC-A, ook al bereikt PC-A de juiste router rechtstreeks op het lokale segment. Bij C bereikte het verzoek R2. De gekozen retourroute verwerpt het antwoord. Een ontbrekende heenroute valt bij deze proef dus af als oorzaak.

**Controleer elk herstel.** Bij A verwacht je VLAN 30 op beide lijsten met toegestane VLAN’s en geslaagde tests van PC-A en PC-B naar SRV1. Bij B moet de ingestelde gateway overeenkomen met de basisconfiguratie en moet PC-A SRV1 via het adres bereiken. Bij C verwacht je dat R2 de transitinterface van R1 kiest als volgende hop naar PC-A en dat PC-A antwoord krijgt van de loopbackinterface. Een geslaagde adrestest bevestigt de bereikbaarheid. Werkt de dienst via de naam nog steeds niet, test dan DNS en de dienst afzonderlijk.

**Lever bewijs uit de registraties in.** Gebruik bij een proef zonder geëxporteerde pakketopname **`final-packet-evidence.txt`** in plaats van **`final-captures.pcapng`**. Geef elk fragment het label `supplied` (aangeleverd) of `observed` (zelf waargenomen). Noteer het meetpunt, de richting, het resultaat en de grenzen van je conclusie. Werk je uitsluitend met aangeleverde gegevens, teken dan de topologie en noteer de verwachte resultaten en configuraties na herstel. Om te slagen moet je alle drie de storingen verklaren en de verwachte herstelcontroles beschrijven. Markeer het herstel van de dienst en het opruimen van de momentopnamen als ongetest totdat je beide in de simulator hebt waargenomen.

## Actuele examenomvang

De officiële N10-009-doelstellingen noemen vijf domeinen: netwerkconcepten 23%, netwerkimplementatie 20%, netwerkoperaties 19%, netwerkbeveiliging 14% en netwerkprobleemoplossing 24%. Controleer het document van de uitgevende organisatie voordat je een examen boekt.

- [CompTIA Network+ N10-009-examendoelstellingen](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Actuele examendoelen voor CompTIA Network+ N10-009, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [IPv6-documentatieprefix, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Dekking van de genummerde examendoelen van N10-009

Gebruik deze tabel met het pdf-bestand van versie 6.0 onder ‘Actuele examenomvang’. Elke link verwijst naar een les over het genummerde onderwerp. Zoek de specifieke deelonderwerpen op in de pdf en noteer welke voorbeelden buiten het bereik van de simulator vallen.

| Examendoel | Lessen en inhoud |
|---|---|
| 1.1 OSI-referentiemodel | [Inleiding tot netwerkfundamenten](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Apparaten, toepassingen en functies | [Inleiding tot netwerkapparaten (Engelstalig)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Netwerkdiensten, connectiviteitsopties en architectuur](/network-plus/network-services-connectivity-options-architecture/), [Bandbreedtebeheer en QoS (Engelstalig)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Cloudconcepten en verbindingen | [Cloudcomputing en infrastructuurconcepten (Engelstalig)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Netwerkdiensten, connectiviteitsopties en architectuur](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Poorten, protocollen, diensten en verkeerstypen | [Poorten, protocollen en netwerkdiensten (Engelstalig)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Transmissiemedia en zendontvangers | [Kabels, connectoren en IP-adressering (Engelstalig)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Kabelconnectiviteitsproblemen oplossen (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologieën, architecturen en netwerktypen | [Inleiding tot netwerkfundamenten](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Netwerkdiensten, connectiviteitsopties en architectuur](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 IPv4-netwerkadressering | [Kabels, connectoren en IP-adressering (Engelstalig)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Moderne netwerkomgevingen | [Cloudcomputing en infrastructuurconcepten (Engelstalig)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Netwerkdiensten, connectiviteitsopties en architectuur](/network-plus/network-services-connectivity-options-architecture/), [Technieken voor netwerkhardening (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Routeringstechnieken | [Routeringstechnologieën en -concepten](/network-plus/routing-technologies-concepts/) |
| 2.2 Schakeltechnieken en functies | [Ethernet-switchingfuncties en -configuraties (Engelstalig)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Draadloze apparaten en technieken | [Draadloze standaarden en technologieën](/network-plus/network-plus-course-wireless-standards-technologies/), [Draadloze beveiliging en IoT-toegang](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Fysieke installaties | [Omgevingsfactoren en sensoren (Engelstalig)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Fysieke beveiliging en het belang ervan (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Organisatieprocessen en procedures | [Plannen, procedures en beleid (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Documentatie en beleid (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Patch- en firmwarebeheer (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Technieken voor netwerkbewaking | [Prestatiemonitoring en -beheer (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Netwerklogboeken en logging (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Netwerksoftwaretools en -commando's](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Principes van herstel na een ramp | [Netwerkbeschikbaarheid en veerkracht (Engelstalig)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Back-up en herstel (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 IPv4- en IPv6-netwerkdiensten | [Netwerkdiensten, connectiviteitsopties en architectuur](/network-plus/network-services-connectivity-options-architecture/), [Address Resolution Protocol (ARP) en Neighbor Discovery Protocol](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Kabels, connectoren en IP-adressering (Engelstalig)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Methoden voor netwerktoegang en beheer | [Technieken voor netwerkhardening (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Draadloze beveiliging en IoT-toegang](/network-plus/network-plus-course-wireless-security-iot-access/), [Netwerksoftwaretools en -commando's](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Grondbeginselen van netwerkbeveiliging | [Technieken voor netwerkhardening (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Fysieke beveiliging en het belang ervan (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Netwerkaanvallen en gevolgen | [Draadloze beveiliging en IoT-toegang](/network-plus/network-plus-course-wireless-security-iot-access/), [Technieken voor netwerkhardening (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Algemene netwerkproblemen oplossen (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Beveiligingsfuncties en verdedigingsmaatregelen voor netwerken | [Technieken voor netwerkhardening (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Patch- en firmwarebeheer (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Draadloze beveiliging en IoT-toegang](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Methodiek voor probleemoplossing | [Methodiek voor netwerkprobleemoplossing](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Problemen met bekabeling en fysieke interfaces | [Kabelconnectiviteitsproblemen oplossen (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Netwerksoftwaretools en -commando's](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Problemen met netwerkdiensten | [Netwerkdiensten, connectiviteitsopties en architectuur](/network-plus/network-services-connectivity-options-architecture/), [Algemene netwerkproblemen oplossen (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Prestatieproblemen | [Prestatiemonitoring en -beheer (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Algemene netwerkproblemen oplossen (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Geschikte hulpmiddelen of protocollen | [Netwerksoftwaretools en -commando's](/network-plus/network-plus-course-network-software-tools-commands/), [Methodiek voor netwerkprobleemoplossing](/network-plus/network-troubleshooting-methodology/) |

### Aanvullende koppelingen voor deelonderwerpen uit versie 6.0

Raadpleeg ook deze lessen bij controle van de genoemde punten in het officiële document van versie 6.0.

| Onderdeel van het examendoel | Bijbehorende lessen |
|---|---|
| 3.2 Poortspiegeling en SNMP-versies | [Ethernet-switchingfuncties en -configuraties (Engelstalig)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Technieken voor netwerkhardening (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 VPN’s zonder client, met gesplitste of volledige tunnel, tussenservers en beheer binnen of buiten de reguliere verbinding | [Netwerkdiensten, connectiviteitsopties en architectuur](/network-plus/network-services-connectivity-options-architecture/), [Netwerksoftwaretools en -commando's](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Loksystemen en gegevenslocatie | [Detectie- en preventiemethoden (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Documentatie en beleid (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Overspringen tussen VLAN’s, afval doorzoeken en over de schouder meekijken | [Detectie- en preventiemethoden (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Fysieke beveiliging en het belang ervan (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Roaming op draadloze netwerken | [Draadloze standaarden en technologieën](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Toongenerator en visuele foutzoeker | [Kabelconnectiviteitsproblemen oplossen (Engelstalig)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Bereik van het oefenexamen

De gekoppelde Network+-vragenbank telt momenteel 68 vragen. De lessen en de tabellen op deze pagina behandelen meer onderwerpen. De vragenbank alleen bewijst niet dat alle N10-009-doelen aan bod komen. Gebruik de officiële doelen als controlelijst en noteer bij elk afgevinkt onderwerp een uitgewerkt voorbeeld of een beslissing bij het oplossen van een probleem.
