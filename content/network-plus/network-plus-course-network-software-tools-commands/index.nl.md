---
title: "CompTIA Network+ N10-009: Netwerktools, gatewayherstel en linkburen"
date: 2023-07-29
toc: true
draft: false
description: "Controleer gateways en vergelijk de LLDP-registraties aan beide kanten van een switchverbinding met het kabelplan."
genre: ["CompTIA Network+", "N10-009", "Computernetwerken", "Certificeringscursus"]
tags: ["CompTIA Network+", "N10-009", "Netwerkhulpmiddelen", "Netwerkpracticum", "Netwerkproblemen oplossen", "Examenvoorbereiding"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Een boeiende illustratie in cartoonstijl die een netwerkprofessional toont die vol vertrouwen verschillende tools en commando's gebruikt om een netwerk te troubleshooten.
coverCaption: Versterk je vaardigheden in netwerktroubleshooting!
lastmod: 2027-01-02
archive-genres: ["Bandbreedtetest", "Commandoregelhulpmiddelen", "CompTIA Network+ Certificering", "Netwerkconfiguratie", "Netwerktools", "Netwerktroubleshooting", "Pakketcaptatie", "WiFi-analyse"]
archive-tags: ["Apparaatconfiguratie", "arp", "Bandbreedtesnelheidstester", "Documentatie en Training", "hostname", "IP-scanner", "ipconfig", "iperf", "NetFlow-analyzer", "netstat", "Netwerksoftwaretools", "Network Plus Certificering", "nslookup", "ping", "Protocolanalyzer", "route", "Routeringstabellen", "show config", "show interface", "show route", "Terminalemulator", "TFTP-server", "traceroute"]
---

{{< section-alias "klik-hier-om-terug-te-keren-naar-de-network-plus-cursuspagina" >}}

[Klik hier om terug te keren naar de Network Plus cursuspagina](/network-plus-start)

In het vakgebied van netwerken kan het hebben van de juiste **netwerksoftwaretools** en **commandoregeltools** een groot verschil maken bij het effectief troubleshooten en beheren van netwerken. Of je nu je voorbereidt op het CompTIA Network+ Certificeringsexamen of gewoon je netwerkvaardigheden wilt verbeteren, het begrijpen van deze tools en commando's is essentieel. In dit artikel verkennen we de belangrijkste netwerksoftwaretools en commandoregeltools die elke netwerkprofessional zou moeten kennen.

## Inleiding

Netwerkprofessionals vertrouwen op diverse softwaretools en commandoregelhulpmiddelen om netwerkproblemen te diagnosticeren, netwerkverkeer te analyseren en netwerkapparaten te configureren. Deze tools helpen bij het monitoren van netwerkprestaties, het identificeren van knelpunten en het waarborgen van een soepele netwerkwerking. Laten we enkele van de meest essentiële netwerksoftwaretools en commandoregeltools bekijken die veel worden gebruikt in de industrie.

______

## Netwerksoftwaretools

| Tool/Commando | Beschrijving |
|--------------|-------------|
| **WiFi-analyzer** | Een WiFi-analyzer is een tool die wordt gebruikt om draadloze netwerken te onderzoeken en te optimaliseren. Het biedt gedetailleerde informatie over nabijgelegen toegangspunten, signaalsterkte, kanaalinterferentie en andere relevante statistieken. Met een WiFi-analyzer kunnen netwerkbeheerders de beste kanalen voor hun draadloze netwerken identificeren, interferentiebronnen opsporen en de WiFi-prestaties optimaliseren. |
| **Protocolanalyzer / Pakketcaptatie** | Een protocolanalyzer (ook bekend als een pakketcaptatietool) wordt gebruikt om netwerkverkeer op pakketniveau vast te leggen en te analyseren. Het stelt netwerkprofessionals in staat individuele netwerkpakketten te inspecteren, protocollen te analyseren, netwerkproblemen op te lossen en netwerkbeveiligingsbeoordelingen uit te voeren. Populaire protocolanalyzers zijn Wireshark en tcpdump, die uitgebreide functies bieden voor het vastleggen en analyseren van netwerkpakketten. |
| **Bandbreedtesnelheidstester** | Een bandbreedtesnelheidstester meet de snelheid en kwaliteit van een internetverbinding. Het helpt bij het beoordelen van netwerkprestaties en het identificeren van mogelijke bandbreedtelimieten. Tools zoals Ookla Speedtest en Fast.com worden vaak gebruikt om upload- en downloadsnelheden, latency en andere netwerkprestatie-indicatoren te meten. |
| **Poortscanner** | Een poortscanner is een netwerktool die wordt gebruikt om open poorten op een doelsysteem te ontdekken. Het stelt netwerkbeheerders in staat de beveiliging van hun netwerk te beoordelen door open poorten te identificeren die kwetsbaar kunnen zijn voor aanvallen. Nmap is een populaire en krachtige poortscanningtool die open poorten kan scannen, services op die poorten kan detecteren en informatie kan geven over potentiële kwetsbaarheden. |
| **TFTP-server** | Een Trivial File Transfer Protocol (TFTP) server maakt eenvoudige bestandsoverdracht tussen netwerkapparaten mogelijk. Het wordt vaak gebruikt om configuratiebestanden, firmware-updates en andere netwerkgerelateerde bestanden over te dragen. Tftpd32 en SolarWinds TFTP Server zijn veelgebruikte TFTP-serverprogramma's. |
| **NetFlow-analyzers** | NetFlow-analyzers verzamelen en analyseren flowgegevens van netwerkapparaten om inzicht te geven in netwerkverkeerspatronen, bandbreedtegebruik en applicatieprestaties. Ze helpen bij netwerkmonitoring, capaciteitsplanning en troubleshooting. Tools zoals SolarWinds NetFlow Traffic Analyzer en PRTG Network Monitor bieden uitgebreide NetFlow-analysemogelijkheden. |
| **Terminalemulator** | Een terminalemulator stelt netwerkprofessionals in staat om toegang te krijgen tot en beheer uit te voeren op externe apparaten via commandoregelinterfaces (CLI). Het biedt een tekstgebaseerde interface om netwerkapparaten te configureren en problemen op te lossen. Populaire terminalemulators zijn PuTTY (voor Windows) en Terminal (standaard voor macOS en Linux). |
| **IP-scanner** | Een IP-scanner wordt gebruikt om actieve hosts en apparaten op een netwerk te ontdekken. Het scant een reeks IP-adressen om apparaten te identificeren die momenteel online zijn. Advanced IP Scanner en Angry IP Scanner zijn populaire IP-scantools die informatie geven over de gevonden apparaten, zoals IP-adres, MAC-adres en open poorten. |

### Kies een overdracht voor apparaatinrichting (doelstelling 1.4)

Een ouder accesspoint leest een openbaar opstartbestand via TFTP. In de goedgekeurde opname gaat het eerste verzoek naar UDP-poort 69. De server antwoordt vanaf een poort die voor de overdracht is gekozen. TFTP biedt geen gebruikersauthenticatie of versleuteling. Beperk de uitzondering tot leestoegang vanuit het inrichtingsnetwerk. Verstuur configuraties met inloggegevens via een geauthenticeerde, versleutelde dienst. Controleer vóór goedkeuring het verwachte bestand en bevestig dat toegang vanaf een ander netwerk wordt geweigerd. [TFTP-specificatie, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Commandoregeltools

| Hulpmiddel/Commando | Beschrijving |
|--------------|-------------|
| **Ping** | Het ping-commando is een fundamenteel netwerktroubleshootinghulpmiddel dat wordt gebruikt om de connectiviteit tussen apparaten te testen. Het stuurt een ICMP Echo Request-bericht naar een doel-IP-adres en wacht op een ICMP Echo Reply. Door de ping-responstijd en het slagingspercentage te analyseren, kunnen netwerkbeheerders bepalen of een apparaat bereikbaar is en de netwerkvertraging beoordelen. |
| **ipconfig / ifconfig / ip** | Het ipconfig-commando op Windows, het ifconfig-commando op Linux en macOS, en het ip-commando op moderne Linux-distributies worden gebruikt om netwerkinterfaces op een apparaat te bekijken en te configureren. Ze geven informatie over IP-adressen, subnetmaskers, standaardgateways en andere parameters van netwerkinterfaces. |
| **nslookup / dig** | Het nslookup-commando op Windows en het dig-commando op Linux en macOS worden gebruikt om DNS (Domain Name System)-servers te raadplegen en informatie op te halen over domeinnamen, IP-adressen en andere DNS-records. Deze commando's helpen bij het oplossen van DNS-problemen en het verifiëren van DNS-configuraties. |
| **traceroute / tracert** | Het traceroute-commando op Linux en macOS, en het tracert-commando op Windows, wordt gebruikt om de route te traceren die pakketten afleggen van een bronapparaat naar een doelapparaat. Het toont de tussenliggende routers en hun responstijden, wat netwerkbeheerders helpt bij het identificeren van netwerkvertragingen en routeringsproblemen. |
| **arp** | Het arp-commando toont en wijzigt de Address Resolution Protocol (ARP)-cache, die IP-adressen koppelt aan MAC-adressen op een lokaal netwerk. Het helpt bij het oplossen van netwerkconnectiviteitsproblemen en het oplossen van MAC-adresconflicten. |
| **netstat** | Het netstat-commando geeft informatie over netwerkverbindingen, luisterende poorten en netwerkstatistieken op een apparaat. Het helpt bij het monitoren van netwerkactiviteit, het identificeren van open poorten en het oplossen van netwerkproblemen. |
| **hostname** | Het hostname-commando toont de hostnaam van een apparaat. Het is nuttig voor het identificeren van apparaten in een netwerk en kan worden gebruikt bij diverse netwerkbeheer taken. |
| **route** | Het route-commando wordt gebruikt om de routeringstabel op een apparaat te bekijken en te wijzigen. Het toont de IP-routeringstabel, die informatie bevat over netwerkbestemmingen en hun bijbehorende volgende-hop-routers. Dit commando is cruciaal voor het oplossen van routeringsproblemen en het configureren van statische routes. |
| **telnet** | Het telnet-commando stelt netwerkprofessionals in staat om een opdrachtregel sessie op te zetten met een extern apparaat. Het wordt vaak gebruikt voor remote beheer, configuratie en troubleshooting van netwerkapparaten. |
| **tcpdump** | Het tcpdump-commando is een krachtig pakketcaptureringstool beschikbaar op Linux en macOS. Het legt netwerkpakketten vast en maakt gedetailleerde analyse van netwerkverkeer mogelijk. Tcpdump biedt uitgebreide filteropties om te focussen op specifieke protocollen of netwerkcondities. |
| **nmap** | Nmap is een veelzijdig netwerk-scanninghulpmiddel dat wordt gebruikt voor hostdetectie, service-enumeratie en kwetsbaarheidsdetectie. Het kan grote netwerken scannen en geeft gedetailleerde informatie over ontdekte hosts, open poorten en actieve services. |


______

## Basis Netwerkplatform Commando's

Naast de eerder genoemde commandoregelhulpmiddelen gebruiken netwerkbeheerders vaak platformspecifieke commando's om netwerkapparaten te beheren en problemen op te lossen. Hier zijn enkele veelgebruikte basis netwerkplatformcommando's:

| Hulpmiddel/Commando | Beschrijving |
|--------------|-------------|
| **`show interface`** | Het `show interface`-commando toont gedetailleerde informatie over netwerkinterfaces op een apparaat. Het geeft statistieken, configuratieparameters en de operationele status van elke interface weer. Dit commando is nuttig voor het diagnosticeren van interface-gerelateerde problemen en het monitoren van interfaceprestaties. |
| **`show config`** | Het `show config`-commando wordt gebruikt om de configuratie van een netwerkapparaat te bekijken. Het toont de actieve configuratie, inclusief interface-instellingen, routeringsprotocollen, access control lists (ACL's) en andere apparaat-specifieke configuraties. Netwerkbeheerders gebruiken dit commando vaak om apparaatconfiguraties te verifiëren en configuratieproblemen op te lossen. |
| **`show route`** | Het `show route`-commando toont de routeringstabel van een netwerkapparaat. Het geeft de routes weer die door het apparaat zijn geleerd en de bijbehorende volgende-hop-routers. Netwerkbeheerders vertrouwen op dit commando om routeringsinformatie te verifiëren, routeringsproblemen op te lossen en correcte pakketdoorsturing te waarborgen. |

**Configuratie (5.5).** De aanduiding `show config` in de tabel hangt af van het platform. Op Cisco IOS toont `show running-config` de actieve configuratie en `show startup-config` de opgeslagen opstartconfiguratie. Een verschil verklaart waarom een wijziging na een herstart verloren kan gaan.

**Switch (5.5).** Het examen noemt `show mac-address-table`. Veel Cisco-switches gebruiken `show mac address-table`. Vergelijk het geleerde MAC-adres, het VLAN en de poort met de VLAN-toewijzing van de toegangspoort in `show vlan`. Hoort het werkstation in VLAN 30 maar tonen beide overzichten de poort in VLAN 20, controleer dan de poorttoewijzing voordat u de IP-instellingen van het werkstation wijzigt.

______

## Overwegingen bij het gebruik van Netwerksoftware Hulpmiddelen en Commando's

Hoewel netwerksoftwarehulpmiddelen en commandoregelprogramma's waardevolle middelen zijn voor netwerkprofessionals, is het belangrijk om enkele overwegingen in gedachten te houden:

### Controle van Apparatuurconfiguratie

Voordat u netwerksoftwarehulpmiddelen en commando's gebruikt, moet u ervoor zorgen dat u de benodigde permissies en toegangsrechten hebt voor de apparaten die u beheert. Het is cruciaal om apparaatconfiguraties te controleren en de mogelijke impact van wijzigingen of uitgevoerde commando's te begrijpen.

### Routeringstabellen

Bij het analyseren van netwerkverkeer of het oplossen van routeringsproblemen is het essentieel om de routeringstabel van uw netwerkapparaten te begrijpen. De routeringstabel bepaalt hoe pakketten in een netwerk worden doorgestuurd, en het hebben van nauwkeurige en actuele routeringsinformatie is cruciaal voor effectief netwerkbeheer.

### Documentatie en Training

Netwerksoftwarehulpmiddelen en commandoregelprogramma's hebben vaak uitgebreide documentatie en trainingsbronnen beschikbaar. Maak gebruik van deze bronnen om vertrouwd te raken met de functies en mogelijkheden van de tools die u gebruikt. Kandidaten voor het CompTIA Network+ examen kunnen verwijzen naar de officiële CompTIA Network+ examendoelstellingen en studiematerialen voor diepgaande behandeling van netwerktools en commando's.

## Herhaalbare volgorde voor diagnose van een netwerkdienst

1. Controleer de interfacestatus en het toegewezen adres. (`ipconfig /all`, `ip addr`)
2. Test de lokale gateway. (`ping <gateway-address>`)
3. Test een toegestaan IP-doel zonder DNS te gebruiken. (`ping <approved-test-address>`)
4. Bevraag een bekende resolver en vergelijk het verwachte DNS-antwoord. (`nslookup example.com`, `dig example.com`)
5. Controleer de routeringstabel en volg het pad. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Koppel luisterende poorten aan lokale processen. (`netstat -ano`, `ss -tulpn`)
7. Stel de vraag en grenzen vast vóór de pakketopname. (Wireshark, `tcpdump`)

## Kies het hulpmiddel dat bij de vraag past

| Vraag | Eerste hulpmiddel | Volgende controle |
|---|---|---|
| **Kloppen de lokale instellingen van de host?** | `ipconfig`, `ip`, `ifconfig` | Vergelijk adres, prefix, gateway en DNS met het netwerkplan. |
| **Is er een route naar de bestemming?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Controleer de passende prefix en de volgende hop. Volg het pad om te zien welke hops antwoorden. |
| **Antwoordt DNS?** | `nslookup`, `dig` | Bevraag een bekende resolver en vergelijk het antwoord met dat van de gezaghebbende server. |
| **Welke dienst luistert lokaal?** | `netstat`, `ss` | Koppel de poort aan een proces en bevestig wie de dienst beheert. |
| **Wat passeerde de interface?** | Wireshark, `tcpdump` | Bewaar een korte opname in pcapng-formaat en noteer het filter. |
| **Welke hosts stellen de dienst beschikbaar?** | Nmap | Beperk de controle tot systemen waarvoor je toestemming hebt. |

De derde hop antwoordt niet. De vierde hop en de bestemming wel. In dit voorbeeld werden pakketten verder doorgestuurd. Routers beperken soms ICMP-antwoorden. Controleer de dienst zelf vóór je een storing meldt. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Officiële Nmap-handleiding](https://nmap.org/book/man.html). Leg het tijdstip, de interface, het bronadres, het doel, de opdracht en het resultaat van de waarneming vast.

______

## Conclusie

Netwerksoftwarehulpmiddelen en commandoregelprogramma's spelen een essentiële rol bij netwerktroubleshooting, analyse en configuratie. Door deze tools te verkennen en te begrijpen, kunnen netwerkprofessionals netwerken efficiënt beheren en onderhouden, wat zorgt voor optimale prestaties en betrouwbaarheid. Of u nu zich voorbereidt op het CompTIA Network+ Certificeringsexamen of uw netwerkvaardigheden wilt verbeteren, het beheersen van deze tools zal u versterken in uw netwerkcarrière.

## Referenties

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [SolarWinds TFTP Server](https://www.solarwinds.com/free-tools/free-tftp-server)
- [Examendoelen voor CompTIA Network+](https://www.comptia.org/certifications/network)
- [Naslag voor Windows-opdrachten: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Naslag voor Windows-opdrachten: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Officiële Nmap-handleiding](https://nmap.org/book/man.html)
- [Actuele examendoelen voor CompTIA Network+ N10-009, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Protocollen voor het herkennen van buren vergelijken (examendoel 5.5)

LLDP is het leveranciersonafhankelijke IEEE-protocol voor detectie op de verbindingslaag. CDP is het eigen detectieprotocol van Cisco. Na inschakeling melden beide de identiteit, poort en mogelijkheden van een apparaat aan de buren. Kies een protocol dat beide uiteinden ondersteunen, controleer de koppeling tussen de lokale poort en de poort van de buur en volg het beleid voordat u detectie op niet-vertrouwde segmenten inschakelt.

### Controleer een uplink aan beide uiteinden {#verify-uplink-neighbor}

Volgens het goedgekeurde kabelplan is switch A verbonden met switch B. Een actuele LLDP-registratie op de uplink meldt switch C. Op de bijbehorende poort meldt switch C op zijn beurt switch A. Vergelijk beide lokale interfaces en de gemelde externe poort-ID’s met het kabelplan. Een oude buurinvoer of één poortlabel geeft minder zekerheid.

Noteer de afwijking in de topologie en vraag de netwerkbeheerder de goedgekeurde kabel te volgen voordat er iets verandert. Controleer na herstel of beide switches de bedoelde buur en poort melden. [Cisco-naslag voor LLDP-bewaking](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Gegevens over voeding en adresresolutie interpreteren (examendoel 5.5)

**Voeding.** Op geschikte PoE-switches geven de opdrachten uit de reeks `show power` voedingsgegevens. Op Cisco Catalyst toont `show power inline` het vermogensbudget, het verbruik en de poortstatus. Van 120 W is 110 W toegewezen. Een nieuw toegangspunt vraagt 15 W, dus 5 W meer dan de resterende 10 W. Controleer de poortlimiet en de reden voor de weigering voordat u de kabel verdenkt.

**Buren.** Vergelijk op een geschikte router met `show arp` elk IPv4-adres met het hardwareadres en de lokale interface. Nadat PC-A via R1 contact heeft met SRV1, hoort PC-A het MAC-adres van de lokale gateway te kennen. R1 achterhaalt het adres van de server op het rechtstreeks aangesloten server-VLAN. Een ontbrekende vermelding vóór het eerste verkeer zegt weinig. Herhaal de controle na een toegestane verbindingspoging.

Ondersteunt de simulator geen PoE, oefen dan met deze cijfers. Geef duidelijk aan wat u hebt berekend en wat het apparaat liet zien.

### Bewijs kiezen voor een storing in één richting (examendoel 5.5)

De grafiek toont verzoeken zonder antwoorden. De dienstbeheerder meldt geslaagde transacties. Controleer het meetpunt voordat u pakketverlies vaststelt.

| Vraag | Geschikt bewijs |
|---|---|
| Heeft de monitor beide richtingen vastgelegd? | Vergelijk de bronpoorten en spiegelrichtingen op de switch met het gedocumenteerde pad. Een overbelaste spiegelpoort verliest kopieën terwijl het productieverkeer gewoon aankomt. |
| Is er een aparte kopie van het verkeer op de verbinding? | Een netwerktappunt (TAP) kopieert het verkeer voor analyse. Sommige modellen gebruiken per richting een aparte uitgang. Controleer beide ingangen in het goedgekeurde meetverslag. |
| Komt de kabel uit bij de juiste aansluiting? | Een toongenerator en een sonde identificeren het kabeltraject. Een kabeltester controleert de aderaansluitingen. Geen van beide meet radiostoring. |
| Is het draadloze kanaal bezet? | Een wifi-analyser toont netwerken in de buurt, kanalen en signaalsterkten. Vergelijk die met de tellers voor zendtijdgebruik op het toegangspunt. Een snelheidstest meet de doorvoersnelheid over het gekozen pad. |

**Besluit.** In dit voorbeeld registreerde de monitor alleen de richting van de verzoeken. Noteer de meetlacune en vergelijk een goedgekeurde steekproef van beide richtingen met dezelfde transactie in het toepassingslogboek. Bewaar alleen toegestane gegevens.

## Volgende stappen {#next-steps}

Lees vervolgens [Algemene netwerkproblemen oplossen (in het Engels)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) en keer terug naar de [Network+-cursus](/network-plus-start/).

## Doorlopend practicum, stap 26: netwerkhulpmiddelen

Open de [gedeelde topologie](/network-plus-start/#opbouwend-n10-009-lab) in een geïsoleerde kopie van de simulator. Sla `26-before` op.

**Doel en taken.** Maak een bewijsmap met UTC-tijden. Leg adressen, buurcache, routes, DNS, sockets en padtests vast. Voeg een goedgekeurde gegevensstroom en de aangeleverde meting voor SRV1 toe. Noteer platform, opdracht, verwachting, waarneming en interpretatie.

### Verwacht bewijs {#expected-evidence}

Bewaar opdrachtuitvoer, pakketgegevens, tellers of diagrammen die elk resultaat onderbouwen. Vergelijk je waarnemingen met de topologie en het adresplan. Verklaar afwijkingen voordat je de toestand van de oefenomgeving wijzigt.

### Storing en herstel

Stel op PC-A een verkeerde standaardgateway in. Controleer de lokale verbinding, de route, DNS en de dienst afzonderlijk. Herstel de gateway, test de dienst en stop de opname.

### Inleveren en slaagcriterium

Lever **`26-tool-transcript.txt`** in met doel, betrokken apparatuur, risico, terugdraaiplan, bewijs van beginsituatie, storing en herstel en bevestiging van opruimen.

**Geslaagd:** Onderbouw de diagnose met metingen binnen de afgesproken reikwijdte. Vermeld de uitgevoerde opdrachten en benoem de vastgelegde resultaten die de diagnose onderbouwen. Herhaal na het herstel de servicetest en noteer de uitkomst.

[Vorige stap (Engels)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Volgende stap](/network-plus/network-troubleshooting-methodology/)

### Herhaalbare procedure

Gebruik `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` en `nslookup app.lab.example` in de console op PC-A in Packet Tracer. Gebruik op router en switch de `show`-opdrachten uit de gedeelde topologie. Leg pakketten vast in **simulatiemodus**. De aangeleverde regel `10.10.30.10 tcp/80 open http` is een waarneming van een dienst. Voor bewijs van een kwetsbaarheid is afzonderlijk onderzoek nodig.

### Examenbronnen

- [Examendoelen CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Geldende N10-009-examendoelen, versie 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
