---
title: "CompTIA Network+ N10-009: DHCP, DNS-problemen en veilige tijd"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Onderzoek mislukte DHCP-leases en negatieve DNS-cacheantwoorden. Controleer DNSSEC en tijdbronnen met NTS."
genre: ["CompTIA Network+", "N10-009", "Computernetwerken", "Certificeringscursus"]
tags: ["CompTIA Network+", "N10-009", "Netwerkdiensten", "Netwerkpracticum", "Netwerkproblemen oplossen", "Examenvoorbereiding"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Een cartoonillustratie die verschillende netwerkcomponenten en cloudconnectiviteitsopties laat zien"
coverCaption: "Ontsluit de kracht van netwerkservices en cloudconnectiviteit"
archive-genres: ["Cloud computing", "DHCP", "Netwerkdiensten", "NTP", "Uitwisseling van gegevens"]
archive-tags: ["architectuur", "bedrijfsnetwerk", "bedrijfsnetwerkarchitectuur", "cloudconcepten", "cloudconnectiviteit voor bijkantoren", "colocatie", "connectiviteitsopties", "datacenternetwerk", "DHCP verkennen", "drielaagse architectuur", "drieledige netwerkarchitectuur", "Fibre Channel over Ethernet", "iSCSI", "netwerk tijdsynchronisatie", "NTP", "on-premises datacenter", "opslagnetwerken", "opties voor cloudconnectiviteit", "ruggengraat- en bladnetwerkarchitectuur", "softwaregedefinieerde netwerken", "soorten netwerken voor opslagruimte", "understanding DNS", "verkeersstromen", "vestiging", "voordelen van softwaregedefinieerde netwerken", "wervelkolom en bladarchitectuur"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Terug naar de Network+-cursus](/network-plus-start)

## Introductie

In de wereld van netwerken spelen verschillende diensten, verbindingsopties en architecturale raamwerken een cruciale rol in het tot stand brengen van efficiënte en betrouwbare communicatie. Dit artikel onderzoekt drie essentiële netwerkdiensten, namelijk Dynamic Host Configuration Protocol (DHCP), Domain Name System (DNS) en Network Time Protocol (NTP). We gaan dieper in op hun functionaliteiten, bespreken de basisnetwerkarchitectuur voor bedrijven en datacenters en geven een overzicht van cloudconcepten en connectiviteitsopties.

## DHCP: netwerkconfiguratie vereenvoudigen

{{< youtube id="e6-TaH5bkjo" >}}

**Dynamic Host Configuration Protocol (DHCP)** is een netwerkservice waarmee automatisch IP-adressen en netwerkconfiguratieparameters worden toegewezen aan apparaten die op een netwerk zijn aangesloten. Door dynamisch IP-adressen toe te wijzen, vereenvoudigt DHCP het proces van netwerkconfiguratie, vooral in grootschalige omgevingen.

### Reikwijdte en uitsluitingsbereiken

Een DHCP-bereik definieert een bereik van IP-adressen die aan apparaten kunnen worden toegewezen. Binnen een bereik kunnen uitsluitingsbereiken worden gedefinieerd om specifieke IP-adressen te reserveren voor statische toewijzing of om te voorkomen dat ze dynamisch aan apparaten worden toegewezen.

### Reservering en dynamische toewijzing

Een DHCP-reservering koppelt een adres aan een client-ID. Een printer met een reservering vraagt nog steeds een lease aan. Een uitsluiting houdt een adres buiten de dynamische pool voor een handmatig ingesteld apparaat. Controleer het ontvangen leaseadres.

Aan de andere kant worden bij dynamische toewijzing beschikbare IP-adressen uit het DHCP-bereik toegewezen aan apparaten die om netwerkconnectiviteit vragen. Dynamische toewijzing is nuttig voor apparaten die geen vast IP-adres nodig hebben.

### Leasetijd en bereikopties

Wanneer een apparaat een IP-adres van een DHCP-server krijgt, doet het dit voor een specifieke periode die de leasetijd wordt genoemd. Leasetijden kunnen aangepast worden om aan de vereisten van de netwerkomgeving te voldoen. Daarnaast kunnen DHCP scope opties geconfigureerd worden om bijkomende parameters, zoals DNS serveradressen en standaard gateways, aan de apparaten te geven.

### DHCP-verzoeken tussen subnetten doorsturen {#dhcp-relay-en-ip-helperudp-doorsturen}

Een DHCP-relay stuurt berichten door tussen clients en servers in verschillende subnetten. In een eenvoudige IPv4-opzet gebruikt de server het relay-adres `giaddr` om het clientsubnet en de pool te bepalen. Vergelijk dit veld met het gekozen bereik om relayfouten van poolproblemen te onderscheiden. [RFC 2131, paragraaf 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

## DNS: Namen vertalen naar IP-adressen

{{< youtube id="mpQZVYPuDGU" >}}

**Domain Name System (DNS)** is een kritieke netwerkservice die door mensen leesbare domeinnamen vertaalt naar de bijbehorende IP-adressen, waardoor apparaten elkaar kunnen vinden en met elkaar kunnen communiceren op het internet en andere netwerken.

### Soorten DNS-records en de hiërarchie van domeinnamen {#record-typen-en-globale-hiërarchie}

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

De rootservers zijn gezaghebbend voor de rootzone. Ze verwijzen resolvers naar de naamservers voor topleveldomeinen zoals .com en .org. Die verwijzen vervolgens naar de gedelegeerde domeinen.

### Interne versus externe DNS en zoneoverdrachten

DNS kan worden onderverdeeld in intern en extern DNS. Intern DNS zorgt voor naamomzetting binnen het privénetwerk van een organisatie, terwijl extern DNS zorgt voor omzetting voor publiek toegankelijke domeinen.

Zoneoverdrachten zijn mechanismen die worden gebruikt om DNS-zonegegevens te repliceren tussen gezaghebbende naamservers. Deze overdrachten zorgen voor consistente en bijgewerkte informatie op meerdere DNS-servers.

### Bewaartijd van DNS-antwoorden (TTL) {#dns-caching-en-tijd-tot-leven-ttl}

DNS-caches bewaren antwoorden om herhaalde aanvragen te beperken. De TTL bepaalt hoe lang een antwoord bij normaal gebruik opnieuw mag worden gebruikt. Vergelijk na een wijziging de gezaghebbende antwoorden met die van de recursieve resolver.

### Omgekeerde DNS en recursief zoeken

Omgekeerde DNS, ook bekend als omgekeerde opzoeking, is het proces van het omzetten van een IP-adres naar de overeenkomstige domeinnaam. Recursief zoeken verwijst naar het DNS-queryproces waarbij een DNS-oplosser de DNS-hiërarchie doorkruist om het IP-adres te verkrijgen dat bij een bepaalde domeinnaam hoort.

## NTP: Netwerktijd synchroniseren

**Network Time Protocol (NTP)** is een netwerkprotocol dat zorgt voor een nauwkeurige tijdsynchronisatie tussen apparaten en netwerken. Nauwkeurige tijdwaarneming is van vitaal belang voor vele netwerkfuncties, zoals verificatie, logging en coördinatie tussen systemen.

### NTP-niveaus en tijdbronnen {#stratum-en-tijdbronnen}

Het NTP-stratum geeft de plaats in de synchronisatiehiërarchie aan. Een primaire server met stratum 1 is verbonden met een referentieklok, zoals een GNSS-ontvanger. Een server die via NTP synchroniseert, meldt een stratum hoger dan zijn bron. Controleer ook tijdsverschil, vertraging en bronstatus. Het stratum meet de huidige klokafwijking niet. [NTPv4-specificatie](https://www.rfc-editor.org/rfc/rfc5905)

### Clients en servers

In een NTP-infrastructuur vragen cliënten NTP-servers om accurate tijdinformatie. NTP servers onderhouden nauwkeurige tijdreferenties en bieden synchronisatiediensten aan cliënten.

### Controleer een geauthenticeerde tijdbron {#verify-authenticated-time-source}

Gebruik de meegeleverde registraties. Het locatiebeleid vereist een met Network Time Security (NTS) geauthenticeerde tijdmeting en een absolute klokafwijking van maximaal 10 ms. Bron A meldt 2 ms afwijking. De NTS-sleuteluitwisseling is geslaagd, maar de NTS-authenticatie van de laatste tijdmeting is niet bevestigd. Bron B meldt 8 ms afwijking en een geldige geauthenticeerde tijdmeting.

Kies bron B. Beide afwijkingen vallen binnen de limiet, maar alleen bron B voldoet aan beide eisen. De sleuteluitwisseling maakt de client klaar voor NTS. De client controleert ook de authenticatie van de NTP-tijdmeting die hij gebruikt.

Noteer de gekozen bron, de gemeten afwijking en het authenticatieresultaat voor dezelfde meting. Ontbreekt een registratie, laat de tijdbron dan ongeverifieerd. [Specificatie van Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Na een verbindingsonderbreking blijkt het laatste geauthenticeerde monster van B van vóór de storing te zijn. Het nieuwste monster toont een afwijking van 4 ms, zonder geverifieerd authenticatieresultaat. Laat B ongeverifieerd totdat een nieuw geauthenticeerd monster aan de grens van 10 ms voldoet. Noteer het tijdstip, de afwijking en het authenticatieresultaat voor hetzelfde monster.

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

- **Softwaregedefinieerd beheer**: Een spine-leaf-topologie beschrijft hoe switches zijn verbonden. Een optionele SDN-controller dient voor centraal beleid.
- **Top-of-Rack Switching**: Elk rack in het datacenter is verbonden met een top-of-rack switch, die connectiviteit biedt aan servers en andere apparaten.
- **Ruggengraatlaag**: De ruggengraatlaag bestaat uit snelle switches die alle bladschakelaars met elkaar verbinden.
- **Verkeersstromen**: In de ruggengraat- en bladarchitectuur vinden verkeersstromen zowel noord-zuid (tussen het datacenter en externe netwerken) als oost-west (tussen servers binnen het datacenter) plaats.

Deze architectuur biedt betere prestaties, schaalbaarheid en fouttolerantie voor datacenteromgevingen.

## Cloudconcepten en connectiviteitsopties

Cloud computing heeft een revolutie teweeggebracht in de manier waarop organisaties gegevens en applicaties opslaan, verwerken en benaderen. Inzicht in cloudconcepten en connectiviteitsopties is cruciaal om de voordelen van cloudservices te benutten.

### Vestiging, eigen rekencentrum en uitbestede huisvesting {#vestiging-vs-datacenter-op-locatie-vs-colocatie}

{{< youtube id="-V2NJCS6qSE" >}}

Wanneer organisaties cloudconnectiviteit overwegen, moeten ze kiezen tussen verschillende implementatieopties, zoals:

- **Vestiging**: Een vestiging gebruikt bijvoorbeeld een providerdienst of een VPN over een beschikbare verbinding. Kies transport en versleuteling afzonderlijk.
- **Eigen datacenter**: Een rechtstreekse verbinding biedt een privaat pad. Controleer versleuteling apart. AWS Direct Connect versleutelt verkeer onderweg standaard niet. [Versleuteling bij AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
- **Colocatie**: Organisaties die hun infrastructuur coloceren in datacenters van derden kunnen gebruikmaken van de connectiviteitsopties van het datacenter, zoals directe kruisverbindingen met cloudproviders.

Elke implementatieoptie heeft unieke overwegingen met betrekking tot netwerkontwerp, beveiliging en prestaties.

### Opslagnetwerken (SAN) {#storage-area-networks}

{{< youtube id="prkPpAPm4lA" >}}

Storage Area Networks (SAN's) bieden hoogperformante opslagconnectiviteit via speciale netwerken. SAN's ondersteunen verschillende verbindingstypes, waaronder:

- **Fibre Channel over Ethernet (FCoE)**: FCoE maakt het transport van Fibre Channel-opslagverkeer via Ethernet-netwerken mogelijk, waardoor er minder afzonderlijke opslagspecifieke netwerken nodig zijn.
- **Fibre Channel**: Fibre Channel is een opslagprotocol met hoge snelheid dat snelle en betrouwbare gegevensoverdracht tussen servers en opslagapparaten mogelijk maakt.
- **Internet Small Computer Systems Interface (iSCSI)**: iSCSI biedt toegang tot opslag op blokniveau via IP-netwerken, waardoor het een betaalbaar en flexibel alternatief is voor Fibre Channel.

SAN's zijn essentieel voor toepassingen die een snelle toegang met lage latentie tot opslagbronnen vereisen.

## Conclusie

Netwerkdiensten, connectiviteitsopties en architecturale raamwerken vormen de basis van moderne communicatie en gegevensuitwisseling. DHCP vereenvoudigt netwerkconfiguratie, DNS vertaalt domeinnamen naar IP-adressen en NTP zorgt voor nauwkeurige tijdsynchronisatie. Inzicht in bedrijfs- en datacenternetwerkarchitectuur, zoals de drielagenarchitectuur en spine- en leaf-architectuur, helpt bij het ontwerpen van schaalbare en efficiënte netwerken. Daarnaast stelt kennis van cloudconcepten en connectiviteitsopties organisaties in staat om weloverwogen beslissingen te nemen over het gebruik van cloudservices. Door deze fundamentele concepten te begrijpen, kunnen netwerkbeheerders robuuste en betrouwbare netwerkinfrastructuren bouwen die voldoen aan de veranderende behoeften van bedrijven.

## Referenties

- DHCP: [RFC 2131](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4](https://www.rfc-editor.org/rfc/rfc5905)
- [NTS](https://www.rfc-editor.org/rfc/rfc8915)
- Cloudconcepten: [Overzicht van cloudcomputing](https://aws.amazon.com/what-is-cloud-computing/)
- [N10-009-examendoel 3.4, netwerkdiensten configureren (versie 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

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

### Onderzoek een negatief DNS-antwoord in de cache {#diagnose-cached-negative-dns-answer}

**Vergelijk het autoritatieve antwoord met de cache van de recursieve resolver.** Om 10:00:00 sloeg de resolver `NXDOMAIN` voor `app.lab.example` 120 seconden op. Om 10:00:40 hadden beide autoritatieve servers het nieuwe `A`-record. Om 10:01:00 gaf de resolver nog steeds `NXDOMAIN` terug. De negatieve cachevermelding had nog 60 seconden te gaan.

**Behoud het nieuwe record.** Noteer de resolver, antwoordcode en resterende TTL. Herhaal om 10:02:05 de `A`-query via dezelfde resolver en controleer het serviceadres. Een aparte `AAAA`-query met `NOERROR`, een lege antwoordsectie en het `SOA`-record van de zone betekent dat de naam bestaat zonder een record van het gevraagde type.

[Hoe recursieve resolvers negatieve antwoorden cachen](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### De standaardroute voor IPv6 controleren (doel 3.4)

Een client krijgt een IPv6-adres via DHCPv6 en vindt het AAAA-record van een server. Lokale overdrachten werken, maar er ontbreekt een route buiten het subnet. Controleer de routeradvertentie en de **geldigheidsduur van de router**. Bij nul sluiten hosts de afzender uit als standaardrouter. DHCPv6-adrestoewijzing alleen levert geen standaardgateway. Controleer bij SLAAC ook of het aangekondigde prefix autonome adresconfiguratie toestaat.

### Een toegangspad kiezen tijdens een storing (doel 3.5)

Een routeringsfout in productie blokkeert de normale tussenserver. SSH via dezelfde defecte route in plaats van de grafische interface helpt niet. Kies een goedgekeurde **console buiten de band** met een onafhankelijk pad. Controleer identiteitstoetsing en sessieregistratie vóór onderhoud. Test na herstel het gewone beheer binnen de band vanaf de tussenserver en controleer of automatische API-controles hervatten.

### Een beheerinterface kiezen (doel 3.5)

Gebruik **SSH** voor een versleutelde opdrachtregelsessie, een **grafische gebruikersinterface (GUI)** voor interactieve statuscontrole of een **programmeerinterface voor toepassingen (API)** voor herhaalbare inventarisvragen. Een lokale **console** geeft directe toegang bij netwerkuitval. Een consoleserver op afstand vereist nog steeds een werkende route naar de beheerder. Controleer het beheernetwerk voordat je rekent op herstel op afstand.

### Reserveringen en uitsluitingen onderscheiden (doel 3.4)

Een printer heeft een voorspelbaar adres via DHCP nodig. Een **reservering** koppelt een adres aan de clientidentiteit. Een handmatig ingestelde router gebruikt geen lease. Houd zijn adres buiten de dynamische reeks of stel een **uitsluiting** in. Controleer de printerlease en vergelijk de aangeboden gateway en resolver met de goedgekeurde bereikopties. Controleer na een adapterwissel eerst de clientidentificatie voordat je het bereik wijzigt.

### Beveilig zoneoverdracht en controleer DNS-weergaven (doelstelling 3.4)

Bevraag de interne resolver vanaf het interne netwerk en de openbare resolver vanaf zijn bedoelde netwerk. De eerste geeft het private adres van de toepassing en de tweede het openbare dienstadres. Noteer antwoord en TTL. Controleer de resolver van de client en de ingestelde weergave voordat je een zone wijzigt.

Een bevoegde secundaire server heeft het nieuwe serienummer van de interne zone nodig. TSIG verifieert DNS-berichten met een gedeeld geheim en beschermt de integriteit. Gebruik voor vertrouwelijkheid tijdens transport zoneoverdracht via TLS met authenticatie en autorisatie van de tegenpartij, als het systeem dit ondersteunt. Controleer of de serienummers gelijk zijn en alleen bevoegde secundaire servers overdrachten uitvoeren. [TSIG-specificatie](https://www.rfc-editor.org/rfc/rfc8945) · [Vereisten voor overdracht via TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Controleer DNSSEC bij versleutelde DNS (doelstelling 3.4) {#check-dnssec-over-encrypted-dns}

Het lab vereist een geauthenticeerde verbinding voor DNS via HTTPS (DoH) en DNSSEC-validatie. Beide resolvers komen door de DoH-verbindingscontrole. Resolver A geeft het verwachte antwoord voor een record met een geldige handtekening. A weigert het aangeleverde record met een ongeldige handtekening en registreert een DNSSEC-validatiefout. Resolver B geeft beide antwoorden.

Keur A goed voor dit beleid. Leg voor dezelfde resolver het DoH-verbindingsresultaat en beide DNSSEC-resultaten vast. Een werkende versleutelde verbinding bevestigt de transportbeveiliging van deze controle. Met de twee ondertekende records toets je of de resolver validatie afdwingt.

[Eisen voor DNSSEC-validatie](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Volgende stappen

Lees [Cloudcomputing en infrastructuur (Engels)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) of keer terug naar de [Network+-cursus](/network-plus-start/).

## Doorlopend practicum, stap 05: netwerkdiensten

Breid de [gedeelde topologie](/network-plus-start/#opbouwend-n10-009-lab) uit in een geïsoleerde kopie van de simulator. Sla `05-before` op.

**Bouw en controleer.** Leg de verwachte en waargenomen uitkomsten vast voor DHCP-DORA en relay, DNS-recursie, beveiligde overdracht, DNS-weergaven, DNSSEC, DoH, DoT, NTP, PTP, NTS, beheer via VPN, jumpservers en architectuur. Koppel je keuzes aan apparaten uit de topologie.

### Storing en herstel

Stel een fout doeladres in op de DHCP-relay. Toon aan dat er geen aanbod binnenkomt, herstel het adres en vernieuw de lease van de client.

### Bepaal waar de DHCP-toewijzing faalt (doelen 3.4 en 5.3) {#locate-failed-dhcp-lease}

PC-A bereikt SRV1 nog met een geldige DHCP-lease. PC-B start zonder lease. Beide poorten horen bij VLAN 10. Gebruik de gegeven registraties om de eerste fout in het proces te vinden.

| Waarneming | Interpretatie |
|---|---|
| Het bericht `DHCPDISCOVER` van PC-B bereikt R1 op VLAN 10. | De broadcast van de client bereikt de relay. |
| R1 stuurt het verzoek door naar een onjuist serveradres. | De bestemming van de relay wijkt af van het adres van SRV1 in de basisconfiguratie. |
| SRV1 registreert geen verzoek van PC-B. In de pool `USERS` zijn zeven adressen vrij. | De toewijzing faalt voordat SRV1 een adres uitdeelt. |

Herstel SRV1 als bestemming van de relay in het lab. Start een nieuwe DHCP-uitwisseling op PC-B. Leg de vier berichten (DORA) vast. Vergelijk het adres, de prefix, de gateway en de DNS-server met het netwerkplan. De werkende verbinding van PC-A toont alleen aan dat die client nog toegang heeft.

[Adrestoewijzing met DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Inleveren en slaagcriterium

Lever **`05-network-services-connectivity-options-architecture.md`** in met doel, betrokken apparaten, risico, terugdraaiplan, bewijs van beginsituatie, storing en herstel en bevestiging van opruimen.

**Geslaagd.** Het verslag behandelt alle onderwerpen en onderbouwt de diagnose, het herstel en het opruimen.

[Vorige stap (Engels)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Volgende stap](/network-plus/routing-technologies-concepts/)

### Herhaalbare procedure en voorbeeldgegevens

Schakel DHCP in op SRV1. Maak pool `USERS` met gateway `10.10.10.1`, DNS `10.10.30.10`, beginadres `10.10.10.100` en masker `255.255.255.0`. Voeg `ip helper-address 10.10.30.10` toe op R1 G0/1.10. Beperk de pool tot 25 adressen. PC-A krijgt via DHCP een vrij adres van `10.10.10.100` tot `10.10.10.124` met /24. Noteer in simulatiemodus ontdekking, aanbod, aanvraag en bevestiging (DORA). De tijdvoorbeelden zijn `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms` · `NTS cookie accepted, authenticated NTP exchange` · `PTP grandmaster GM1, offset 180 ns`. Leg de ontwerpkeuzes vast voor DoH, DoT, beveiligde overdracht en jumpservers. Packet Tracer ondersteunt deze functies slechts gedeeltelijk.

### Examenbronnen

- [Examendoelen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Geldende N10-009-examendoelen, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
