---
title: "Cursus Netwerk Plus: Netwerkservices, verbindingsopties en architectuur verkennen"
date: 2023-07-04
toc: true
draft: false
description: "Ontdek de functionaliteiten van DHCP, DNS en NTP-services, begrijp de netwerkarchitectuur van bedrijven en datacenters en verken cloudconcepten en connectiviteitsopties voor naadloze communicatie en gegevensbeheer."
genre: ["Technologie", "Netwerken", "Connectiviteit", "Uitwisseling van gegevens", "Netwerkarchitectuur", "Cloud computing", "Netwerkdiensten", "DNS", "DHCP", "NTP"]
tags: ["netwerkdiensten", "connectiviteitsopties", "architectuur", "DHCP", "DNS", "NTP", "bedrijfsnetwerk", "datacenternetwerk", "cloudconcepten", "connectiviteit", "drielaagse architectuur", "softwaregedefinieerde netwerken", "wervelkolom en bladarchitectuur", "verkeersstromen", "vestiging", "on-premises datacenter", "colocatie", "opslagnetwerken", "Fibre Channel over Ethernet", "iSCSI", "DHCP verkennen", "understanding DNS", "netwerk tijdsynchronisatie", "bedrijfsnetwerkarchitectuur", "opties voor cloudconnectiviteit", "drieledige netwerkarchitectuur", "voordelen van softwaregedefinieerde netwerken", "ruggengraat- en bladnetwerkarchitectuur", "cloudconnectiviteit voor bijkantoren", "soorten netwerken voor opslagruimte"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Een cartoonillustratie die verschillende netwerkcomponenten en cloudconnectiviteitsopties laat zien"
coverCaption: "Ontsluit de kracht van netwerkservices en cloudconnectiviteit"
---

#### [Terug naar de Network+-cursus](/network-plus-start) {#click-here-to-return-to-the-network-plus-course-page}

## Introductie

In de wereld van netwerken spelen verschillende diensten, verbindingsopties en architecturale raamwerken een cruciale rol in het tot stand brengen van efficiënte en betrouwbare communicatie. Dit artikel onderzoekt drie essentiële netwerkdiensten, namelijk Dynamic Host Configuration Protocol (DHCP), Domain Name System (DNS) en Network Time Protocol (NTP). We gaan dieper in op hun functionaliteiten, bespreken de basisnetwerkarchitectuur voor bedrijven en datacenters en geven een overzicht van cloudconcepten en connectiviteitsopties.

## DHCP: netwerkconfiguratie vereenvoudigen

{{< youtube id="e6-TaH5bkjo" >}}

**Dynamic Host Configuration Protocol (DHCP)** is een netwerkservice waarmee automatisch IP-adressen en netwerkconfiguratieparameters worden toegewezen aan apparaten die op een netwerk zijn aangesloten. Door dynamisch IP-adressen toe te wijzen, vereenvoudigt DHCP het proces van netwerkconfiguratie, vooral in grootschalige omgevingen.

### Reikwijdte en uitsluitingsbereiken

Een DHCP-bereik definieert een bereik van IP-adressen die aan apparaten kunnen worden toegewezen. Binnen een bereik kunnen uitsluitingsbereiken worden gedefinieerd om specifieke IP-adressen te reserveren voor statische toewijzing of om te voorkomen dat ze dynamisch aan apparaten worden toegewezen.

### Reservering en dynamische toewijzing

DHCP staat de reservering toe van specifieke IP-adressen voor apparaten die statische toewijzing vereisen. Dit zorgt ervoor dat kritieke apparaten, zoals servers of netwerkprinters, altijd hetzelfde IP-adres krijgen.

Aan de andere kant worden bij dynamische toewijzing beschikbare IP-adressen uit het DHCP-bereik toegewezen aan apparaten die om netwerkconnectiviteit vragen. Dynamische toewijzing is nuttig voor apparaten die geen vast IP-adres nodig hebben.

### Leasetijd en bereikopties

Wanneer een apparaat een IP-adres van een DHCP-server krijgt, doet het dit voor een specifieke periode die de leasetijd wordt genoemd. Leasetijden kunnen aangepast worden om aan de vereisten van de netwerkomgeving te voldoen. Daarnaast kunnen DHCP scope opties geconfigureerd worden om bijkomende parameters, zoals DNS serveradressen en standaard gateways, aan de apparaten te geven.

### DHCP Relay en IP Helper/UDP doorsturen

In grotere netwerken worden DHCP relay agents of IP helper adressen gebruikt om DHCP verzoeken en antwoorden door te sturen tussen DHCP clients en servers die zich in verschillende subnetten bevinden. Hierdoor kunnen DHCP-diensten worden gecentraliseerd en kunnen IP-adressen efficiënt over meerdere netwerksegmenten worden toegewezen.

## DNS: Namen vertalen naar IP-adressen

{{< youtube id="mpQZVYPuDGU" >}}

**Domain Name System (DNS)** is een kritieke netwerkservice die door mensen leesbare domeinnamen vertaalt naar de bijbehorende IP-adressen, waardoor apparaten elkaar kunnen vinden en met elkaar kunnen communiceren op het internet en andere netwerken.

### Record Typen en globale hiërarchie

DNS gebruikt verschillende recordtypes om verschillende soorten informatie te beheren. Deze omvatten:

- **Adres (A)**: Zet een domeinnaam om in een IPv4-adres.
- **AAAA**: Zet een domeinnaam om in een IPv6-adres.
- **Canonieke naam (CNAME)**: Biedt een alias of alternatieve naam voor een bestaande domeinnaam.
- **Mail exchange (MX)**: Specificeert de mailserver die verantwoordelijk is voor het accepteren van e-mailberichten voor een domein.
- **Begin autoriteit (SOA)**: Bevat administratieve informatie over een DNS-zone.
- **Pointer (PTR)**: Voert omgekeerde DNS-opzoeking uit, waarbij een IP-adres wordt toegewezen aan een domeinnaam.
- **Tekst (TXT)**: Slaat willekeurige tekstgegevens op die aan een domein zijn gekoppeld.
- **Dienst (SRV)**: Definieert de locatie van specifieke services binnen een domein.
- **Naamserver (NS)**: Geeft de gezaghebbende DNS-servers voor een domein aan.

Deze records zijn georganiseerd in een globale hiërarchie, beginnend bij de root DNS-servers, die informatie over topleveldomeinen opslaan (bijv. .com, .org). Deze hiërarchische structuur maakt efficiënte en gedecentraliseerde resolutie van domeinnamen mogelijk.

### Interne versus externe DNS en zoneoverdrachten

DNS kan worden onderverdeeld in intern en extern DNS. Intern DNS zorgt voor naamomzetting binnen het privénetwerk van een organisatie, terwijl extern DNS zorgt voor omzetting voor publiek toegankelijke domeinen.

Zoneoverdrachten zijn mechanismen die worden gebruikt om DNS-zonegegevens te repliceren tussen gezaghebbende naamservers. Deze overdrachten zorgen voor consistente en bijgewerkte informatie op meerdere DNS-servers.

### DNS-caching en tijd tot leven (TTL)

DNS caching verbetert de prestaties door recentelijk opgeloste domeinnaam- en IP-adreskoppelingen op te slaan. Caches kunnen bestaan op DNS-servers, routers en zelfs individuele apparaten. De Time to Live (TTL)-waarde die aan DNS-records is gekoppeld, bepaalt hoe lang informatie in de cache geldig blijft voordat deze door gezaghebbende DNS-servers moet worden vernieuwd.

### Omgekeerde DNS en recursief zoeken

Omgekeerde DNS, ook bekend als omgekeerde opzoeking, is het proces van het omzetten van een IP-adres naar de overeenkomstige domeinnaam. Recursief zoeken verwijst naar het DNS-queryproces waarbij een DNS-oplosser de DNS-hiërarchie doorkruist om het IP-adres te verkrijgen dat bij een bepaalde domeinnaam hoort.

## NTP: Netwerktijd synchroniseren

**Network Time Protocol (NTP)** is een netwerkprotocol dat zorgt voor een nauwkeurige tijdsynchronisatie tussen apparaten en netwerken. Nauwkeurige tijdwaarneming is van vitaal belang voor vele netwerkfuncties, zoals verificatie, logging en coördinatie tussen systemen.

### Stratum en tijdbronnen

NTP werkt op basis van een hiërarchisch model dat stratum heet. Stratum 0 vertegenwoordigt de meest nauwkeurige tijdbron, typisch geleverd door atoomklokken of satellietgebaseerde systemen. Stratum 1 servers synchroniseren hun tijd met stratum 0 bronnen, enzovoort.

### Clients en servers

In een NTP-infrastructuur vragen cliënten NTP-servers om accurate tijdinformatie. NTP servers onderhouden nauwkeurige tijdreferenties en bieden synchronisatiediensten aan cliënten.

## Netwerkarchitectuur voor bedrijven en datacenters

{{< youtube id="23H0nA-_4YE" >}}

Om efficiënte en schaalbare netwerkoperaties te garanderen, implementeren organisaties vaak specifieke architecturale raamwerken. Twee veelgebruikte netwerkarchitecturen zijn de drielagenarchitectuur en de ruggengraat- en bladarchitectuur.

### Drielagenarchitectuur

De drielagenarchitectuur bestaat uit de volgende lagen:

1. **Core**: De core-laag biedt hogesnelheidsverbindingen tussen verschillende delen van het netwerk en dient als ruggengraat voor datatransmissie.
2. **Distributie-/aggregatielaag**: De distributielaag aggregeert verbindingen van toegangslaagschakelaars en biedt beleidshandhaving, filtering en beveiligingsfuncties.
3. **Toegangslaag/randlaag**: De toegangslaag verbindt eindgebruikersapparaten, zoals computers en IP-telefoons, met het netwerk.

Deze architectuur biedt schaalbaarheid, fouttolerantie en logische segmentatie van netwerkdiensten.

### Software-gedefinieerde netwerken

SDN (Software-Defined Networking) is een architecturale benadering die het besturingsvlak, dat verantwoordelijk is voor de netwerkbeslissingen, scheidt van het gegevensvlak, dat verantwoordelijk is voor het doorsturen van gegevens. SDN bestaat uit de volgende lagen:

1. **Applicatielaag**: Deze laag omvat netwerktoepassingen en -services die interageren met de SDN-controller.
2. **Besturingslaag**: De controlelaag bestaat uit de SDN-controller, die het netwerkbeleid en de configuratie beheert.
3. **Infrastructuurlaag**: De infrastructuurlaag bestaat uit netwerkswitches en routers die gegevenspakketten doorsturen volgens de instructies van de SDN-controller.
4. **Beheerslaag**: Het managementvlak handelt netwerkbeheertaken af, zoals bewaking, provisionering en beveiliging.

SDN biedt flexibiliteit, gecentraliseerd beheer en programmeerbaarheid, waardoor organisaties hun netwerkinfrastructuur kunnen aanpassen aan veranderende vereisten.

### Ruggengraat- en bladarchitectuur

De ruggengraat- en bladarchitectuur is een schaalbare oplossing met hoge bandbreedte voor datacenternetwerken. Ze bestaat uit de volgende componenten:

- **Software-gedefinieerd netwerk**: De spine en leaf architectuur maakt vaak gebruik van SDN principes voor gecentraliseerde controle en programmeerbaarheid.
- **Top-of-Rack Switching**: Elk rack in het datacenter is verbonden met een top-of-rack switch, die connectiviteit biedt aan servers en andere apparaten.
- **Ruggengraatlaag**: De ruggengraatlaag bestaat uit snelle switches die alle bladschakelaars met elkaar verbinden.
- **Verkeersstromen**: In de ruggengraat- en bladarchitectuur vinden verkeersstromen zowel noord-zuid (tussen het datacenter en externe netwerken) als oost-west (tussen servers binnen het datacenter) plaats.

Deze architectuur biedt betere prestaties, schaalbaarheid en fouttolerantie voor datacenteromgevingen.

## Cloudconcepten en connectiviteitsopties

Cloud computing heeft een revolutie teweeggebracht in de manier waarop organisaties gegevens en applicaties opslaan, verwerken en benaderen. Inzicht in cloudconcepten en connectiviteitsopties is cruciaal om de voordelen van cloudservices te benutten.

### Vestiging vs. Datacenter op locatie vs. Colocatie

{{< youtube id="-V2NJCS6qSE" >}}

Wanneer organisaties cloudconnectiviteit overwegen, moeten ze kiezen tussen verschillende implementatieopties, zoals:

- **Branch Office**: Vestigingen maken doorgaans verbinding met de cloud via speciale netwerkverbindingen, zoals MPLS of VPN-tunnels.
- **Datacenter op locatie**: Datacenters op locatie kunnen directe verbindingen tot stand brengen met cloudserviceproviders, waardoor veilige connectiviteit met lage latency mogelijk is.
- **Colocatie**: Organisaties die hun infrastructuur coloceren in datacenters van derden kunnen gebruikmaken van de connectiviteitsopties van het datacenter, zoals directe kruisverbindingen met cloudproviders.

Elke implementatieoptie heeft unieke overwegingen met betrekking tot netwerkontwerp, beveiliging en prestaties.

### Storage Area Networks

{{< youtube id="prkPpAPm4lA" >}}

Storage Area Networks (SAN's) bieden hoogperformante opslagconnectiviteit via speciale netwerken. SAN's ondersteunen verschillende verbindingstypes, waaronder:

- **Fibre Channel over Ethernet (FCoE)**: FCoE maakt het transport van Fibre Channel-opslagverkeer via Ethernet-netwerken mogelijk, waardoor er minder afzonderlijke opslagspecifieke netwerken nodig zijn.
- **Fibre Channel**: Fibre Channel is een opslagprotocol met hoge snelheid dat snelle en betrouwbare gegevensoverdracht tussen servers en opslagapparaten mogelijk maakt.
- **Internet Small Computer Systems Interface (iSCSI)**: iSCSI biedt toegang tot opslag op blokniveau via IP-netwerken, waardoor het een betaalbaar en flexibel alternatief is voor Fibre Channel.

SAN's zijn essentieel voor toepassingen die een snelle toegang met lage latentie tot opslagbronnen vereisen.

## Conclusie

Netwerkdiensten, connectiviteitsopties en architecturale raamwerken vormen de basis van moderne communicatie en gegevensuitwisseling. DHCP vereenvoudigt netwerkconfiguratie, DNS vertaalt domeinnamen naar IP-adressen en NTP zorgt voor nauwkeurige tijdsynchronisatie. Inzicht in bedrijfs- en datacenternetwerkarchitectuur, zoals de drielagenarchitectuur en spine- en leaf-architectuur, helpt bij het ontwerpen van schaalbare en efficiënte netwerken. Daarnaast stelt kennis van cloudconcepten en connectiviteitsopties organisaties in staat om weloverwogen beslissingen te nemen over het gebruik van cloudservices. Door deze fundamentele concepten te begrijpen, kunnen netwerkbeheerders robuuste en betrouwbare netwerkinfrastructuren bouwen die voldoen aan de veranderende behoeften van bedrijven.

## Examendoelen voor IPv6-diensten en beheerpaden

IPv6-hosts vormen adressen uit routeradvertenties via automatische adresconfiguratie zonder status (SLAAC). Afhankelijk van het ontwerp levert DHCPv6 ook instellingen. DNSSEC controleert herkomst en integriteit van DNS-gegevens. DNS via HTTPS en DNS via TLS versleutelen het transport tussen client en resolver, maar garanderen op zichzelf geen juiste antwoorden. NTP synchroniseert klokken. Het precisietijdprotocol zorgt op geschikte netwerken voor nauwkeuriger synchronisatie. Network Time Security voegt authenticatie toe aan NTP-verkeer. Kies tijdbron en beveiliging op basis van vereiste nauwkeurigheid en betrouwbaarheid.

Een VPN tussen locaties verbindt netwerken. Een VPN tussen client en locatie verbindt een externe gebruiker. Een portaal zonder aparte client werkt via de browser. Bij een gesplitste tunnel gaan gekozen bestemmingen via het VPN en de overige via de lokale verbinding. Een volledige tunnel stuurt het gerouteerde clientverkeer via de VPN-gateway. Benoem per ontwerp routes, DNS-dienst en controles.

Beheer verloopt via SSH, een grafische interface, een API of een console. Een tussenserver biedt een gecontroleerd toegangspunt. Beheer binnen de band gebruikt het productienetwerk. Beheer buiten de band volgt een eigen pad, handig bij productiestoringen, en vereist eigen toegangscontrole en bewaking. Leg bevoegde gebruikers en de bestemming van toegangslogboeken vast.

## Lokale naamtoewijzingen onderscheiden van DNS-antwoorden (doel 3.4)

Eén werkstation opent de oude site, een tweede bereikt de nieuwe server. Beide krijgen bij directe navraag bij dezelfde DNS-resolver het verwachte antwoord. **Vergelijk het adres van elke toepassing met het antwoord van de resolver.**

Het lokale hosts-bestand koppelt namen aan adressen op één computer. Afhankelijk van besturingssysteem en toepassing krijgt een lokale regel voorrang op DNS. Controleer het bestand, de volgorde van naamomzetting en de toepassingscache op het getroffen werkstation. Een directe DNS-vraag slaat enkele stappen over.

Geef PC-A op papier een verouderde hosts-regel voor `app.lab.example` en SRV1 het actuele DNS-record. Leg uit waarom een wijziging van het gedeelde record andere clients zou hinderen. Controleer na goedgekeurde lokale correctie het gevonden adres en de site-inhoud.

### Een verouderd DNS-antwoord oplossen (doel 3.4)

Onderzoek op papier een geplande serververhuizing. De **primaire server** heeft de bijgewerkte zone. De **secundaire server** krijgt een kopie via zoneoverdracht. Beide geven gezaghebbende antwoorden voor hun zone. Een **recursieve resolver** volgt verwijzingen of gebruikt een opgeslagen antwoord namens de client.

| Bevraagd systeem | Serienummer van de zone | Antwoord voor de dienst |
|---|---|---|
| Primaire server | 42 | Nieuw adres |
| Secundaire server | 41 | Oud adres |
| Recursieve resolver, niet-gezaghebbend antwoord | Niet getoond | Oud adres, nog 90 seconden TTL |

**Eerste controle.** Onderzoek replicatie naar de secundaire server. Alleen de clientcache verversen laat een gezaghebbende server oude gegevens leveren. Controleer na overeenstemming van de serienummers beide gezaghebbende antwoorden en bevraag de resolver opnieuw na afloop van de oude TTL. Controleer A of AAAA in de voorwaartse zone en PTR in de omgekeerde zone apart. Een wijziging in één zone werkt de andere niet automatisch bij.

### De standaardroute voor IPv6 controleren (doel 3.4)

Een client krijgt een IPv6-adres via DHCPv6 en vindt het AAAA-record van een server. Lokale overdrachten werken, maar er ontbreekt een route buiten het subnet. Controleer de routeradvertentie en de **geldigheidsduur van de router**. Bij nul sluiten hosts de afzender uit als standaardrouter. DHCPv6-adrestoewijzing alleen levert geen standaardgateway. Controleer bij SLAAC ook of het aangekondigde prefix autonome adresconfiguratie toestaat.

### Een toegangspad kiezen tijdens een storing (doel 3.5)

Een routeringsfout in productie blokkeert de normale tussenserver. SSH via dezelfde defecte route in plaats van de grafische interface helpt niet. Kies een goedgekeurde **console buiten de band** met een onafhankelijk pad. Controleer identiteitstoetsing en sessieregistratie vóór onderhoud. Test na herstel het gewone beheer binnen de band vanaf de tussenserver en controleer of automatische API-controles hervatten.

### Een beheerinterface kiezen (doel 3.5)

Gebruik **SSH** voor een versleutelde opdrachtregelsessie, een **grafische gebruikersinterface (GUI)** voor interactieve statuscontrole of een **programmeerinterface voor toepassingen (API)** voor herhaalbare inventarisvragen. Een lokale **console** geeft directe toegang bij netwerkuitval. Een consoleserver op afstand vereist nog steeds een werkende route naar de beheerder. Controleer het beheernetwerk voordat je rekent op herstel op afstand.

### Reserveringen en uitsluitingen onderscheiden (doel 3.4)

Een printer heeft een voorspelbaar adres via DHCP nodig. Een **reservering** koppelt een adres aan de clientidentiteit. Een handmatig ingestelde router gebruikt geen lease. Houd zijn adres buiten de dynamische reeks of stel een **uitsluiting** in. Controleer de printerlease en vergelijk de aangeboden gateway en resolver met de goedgekeurde bereikopties. Controleer na een adapterwissel eerst de clientidentificatie voordat je het bereik wijzigt.

## Referenties

- DHCP: [https://www.ietf.org/rfc/rfc2131.txt](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [https://www.ietf.org/rfc/rfc1035.txt](https://www.ietf.org/rfc/rfc1035.txt)
- NTP: [https://www.ietf.org/rfc/rfc958.txt](https://www.ietf.org/rfc/rfc958.txt)
- Cloudconcepten: [https://aws.amazon.com/what-is-cloud-computing/](https://aws.amazon.com/what-is-cloud-computing/)
- [Huidige examendoelen N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
