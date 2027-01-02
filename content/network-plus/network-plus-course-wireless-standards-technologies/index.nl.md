---
title: "CompTIA Network+ N10-009: wifi-standaarden en kanaalplanning"
date: 2023-07-11
lastmod: 2027-01-02
toc: true
draft: false
description: "Vergelijk wifi-standaarden, PHY-snelheden en gemeten doorvoer. Plan kanalen en beoordeel roaming met meetgegevens voor N10-009."
genre: ["CompTIA Network+", "N10-009", "Computernetwerken", "Certificeringscursus"]
tags: ["CompTIA Network+", "N10-009", "Wifi-standaarden", "Netwerkpracticum", "Netwerkproblemen oplossen", "Examenvoorbereiding"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Een cartoonillustratie met verschillende draadloze netwerkapparaten en -signalen."
coverCaption: "Ontketen de kracht van draadloze netwerken"
archive-genres: ["Certificeringsexamen", "CompTIA Netwerk+", "Draadloze standaarden", "Draadloze technologieën", "Informatie Technologie", "IT-opleiding"]
archive-tags: ["802.11a", "802.11ac", "802.11ax", "802.11b", "802.11g", "802.11n", "Bereik", "Beste praktijken voor draadloze netwerken", "Certificering draadloos netwerk", "Configuratie draadloos netwerk", "Draadloze netwerk training", "Draadloze netwerkprestaties", "Draadloze netwerktechnologie", "Draadloze standaarden", "Draadloze technologieën", "Encryptienormen", "Examen draadloos netwerk", "Frequenties", "Kanaalverbinding", "Netwerk+ Certificeringsexamen", "Problemen met draadloze netwerken oplossen", "Protocollen voor draadloze netwerken", "SSID-configuraties", "Typen antennes", "Wi-Fi 4", "Wi-Fi 5", "Wi-Fi 6"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Terug naar de Network+-cursus](/network-plus-start)

Draadloze netwerken spelen een cruciale rol in onze onderling verbonden wereld en zorgen voor naadloze communicatie en internettoegang. Als onderdeel van het **CompTIA Network+ certificeringsexamen** is het essentieel om verschillende draadloze standaarden en technologieën te begrijpen. In dit artikel gaan we in op de **802.11 standaarden**, frequenties, bereik, kanaalbinding, antennetypen, encryptiestandaarden en SSID-configuraties die vaak gebruikt worden in draadloze netwerken.

______

## Verschillende 802.11 standaarden onderzoeken

De 802.11 standaarden, beter bekend als Wi-Fi, definiëren de specificaties voor draadloze lokale netwerken (WLAN's).
Laten we eens kijken naar enkele van de meest voorkomende 802.11 standaarden:

| Standaard | Jaar | Frequentieband | Maximale snelheid van de fysieke laag (PHY) |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mbit/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mbit/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mbit/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Tot 600 Mbit/s |
| 802.11ac | 2013 | 5 GHz | Tot 6,93 Gbit/s |
| 802.11ax (Wi-Fi 6) | 2019 (certificering) | 2,4 GHz / 5 GHz | Tot 9,6 Gbit/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certificering) | 6 GHz (uitbreiding) | Tot 9,6 Gbit/s |

IEEE publiceerde [de norm 802.11ac-2013](https://ieeexplore.ieee.org/document/7797535/) en [de norm 802.11ax-2021](https://standards.ieee.org/ieee/802.11ax/7180/). De laatste twee jaartallen verwijzen naar de start van [Wi-Fi 6-certificering](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) en [Wi-Fi 6E-certificering](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Wi-Fi 6E breidt 802.11ax uit naar 6 GHz. Controleer lokale regels en apparaatondersteuning voordat je de band inschakelt. De tabel toont maxima van de fysieke laag. Op 80 MHz haalt een 802.11ac-client met één ruimtelijke stroom onder ideale omstandigheden ongeveer 433 Mbit/s PHY, zelfs bij een toegangspunt met acht stromen. Het theoretische maximum van 6,93 Gbit/s vereist 160 MHz en acht stromen. Vergelijk de onderhandelde snelheid met de gemeten doorvoer van de toepassing en noteer breedte, stromen, interferentie en belasting. [Snelheidstabel voor 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Frequenties, bereik en kanaalbinding in draadloze netwerken

Draadloze netwerken maken gebruik van verschillende frequenties, elk met hun eigen unieke kenmerken. Laten we eens kijken naar de veelgebruikte frequenties en hun invloed op bereik en kanaalbinding.

### Frequenties en bereik

- **2,4GHz**: Deze frequentie wordt veel gebruikt en biedt een beter bereik over langere afstanden. Deze frequentie is echter gevoeliger voor interferentie van andere apparaten, zoals magnetrons en draadloze telefoons.

- **5GHz**: De 5GHz-frequentie biedt hogere gegevenssnelheden en minder interferentie vergeleken met 2,4GHz. Het bereik is echter kleiner door de hogere demping van signalen op deze frequentie.

- **6 GHz**. Wi-Fi 6E gebruikt extra spectrum en kanalen waar lokale regels dit toestaan. Apparaten moeten 6 GHz ondersteunen. Bij hetzelfde vermogen en dezelfde omstandigheden reikt 6 GHz door muren doorgaans minder ver dan 2,4 GHz. Baseer de plaatsing van toegangspunten op een locatieonderzoek.

### Kanalen

Draadloze netwerken zijn onderverdeeld in kanalen en de beschikbare kanalen kunnen variëren afhankelijk van het regelgevende domein.

**Regelgevingseffecten**: Verschillende landen hebben specifieke regelgeving met betrekking tot het gebruik van draadloze frequenties. In de Verenigde Staten bijvoorbeeld, reguleert de Federal Communications Commission (FCC) draadloze communicatie onder Deel 15 van hun regels en voorschriften.

**Kanaalbinding**: Channel bonding maakt het mogelijk om meerdere kanalen samen te voegen om de totale bandbreedte die beschikbaar is voor datatransmissie te vergroten. Het verbetert de netwerkprestaties door hogere gegevenssnelheden mogelijk te maken.

______

## Overzicht van antennetypen, coderingsstandaarden en SSID-configuraties

Draadloze netwerken zijn afhankelijk van verschillende componenten, waaronder antennes, coderingsstandaarden en SSID-configuraties. Laten we elk van deze componenten in detail bekijken.

### Soorten antennes

Draadloze netwerken gebruiken verschillende soorten antennes om signalen te verzenden en te ontvangen. De twee meest gebruikte types zijn:

- **Omni-antennes**: Omni-directionele antennes stralen signalen uit in alle richtingen, waardoor ze geschikt zijn om dekking te bieden over een groot gebied.

- **Directioneel**: Directionele antennes richten signalen in een specifieke richting, waardoor verbindingen met een groter bereik in een bepaalde richting mogelijk zijn.

### Encryptiestandaarden

De beveiliging van draadloze netwerken is cruciaal. Encryptiestandaarden spelen een vitale rol in het beschermen van netwerkverkeer tegen ongeoorloofde toegang. Enkele veelgebruikte versleutelingsstandaarden zijn:

Kies authenticatie en versleuteling samen. Geef bij nieuwe netwerken de voorkeur aan WPA3 als de clients het ondersteunen. Gebruik WPA2 met CCMP op basis van AES voor clients zonder WPA3. De varianten met WPA en TKIP hieronder horen bij oudere netwerken.

| Modus | Gebruikelijke authenticatie | Toepassing |
|---|---|---|
| WPA2-Personal | Gedeelde wachtzin (PSK) | Klein netwerk met compatibele clients |
| WPA3-Personal | SAE | Nieuw persoonlijk netwerk met WPA3-clients |
| WPA2-Enterprise | 802.1X/EAP met een authenticatieserver | Beheerde gebruikers met individuele inloggegevens |
| WPA3-Enterprise | 802.1X/EAP met WPA3-beveiliging | Beheerde gebruikers met compatibele apparaten en infrastructuur |

WiFi Protected Access (WPA)/WPA2 Personal: Vroege WPA-Personal-netwerken gebruikten doorgaans TKIP met een gedeelde wachtzin. Gebruik bij WPA2-Personal CCMP met AES.

WPA/WPA2 Enterprise: Vroege WPA-Enterprise-netwerken gebruikten ook TKIP, met 802.1X en een authenticatieserver. Gebruik bij WPA2-Enterprise CCMP met AES.

Gebruik de aanbevolen authenticatie en versleuteling ook als je de SSID verbergt of MAC-adressen filtert.

[Gearchiveerde N10-009-examendoelen, versie 4.0 (PDF)](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Huidige examendoelen N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### SSID-configuraties

De Service Set Identifier (SSID) is een unieke identificatie die het ene draadloze netwerk van het andere onderscheidt. Er bestaan verschillende SSID-configuraties om aan specifieke netwerkvereisten te voldoen:

- **Basic Service Set (BSS)**: Een BSS vertegenwoordigt een enkel toegangspunt (AP) en geassocieerde client-apparaten.

- **Extended Service Set (ESS)**: Een ESS bestaat uit meerdere AP's die onderling verbonden zijn om een enkel logisch netwerk te vormen.

- **Onafhankelijke basisserviceset (Ad-hoc)**: Met ad-hocnetwerken kunnen apparaten directe verbindingen tot stand brengen zonder dat er een AP nodig is.

- **Roaming**: Roaming stelt apparaten in staat om naadloos te wisselen tussen AP's binnen dezelfde ESS zonder de connectiviteit te verliezen.

______

Kortom, het begrijpen van draadloze standaarden en technologieën is van vitaal belang voor netwerkprofessionals die willen uitblinken in het **CompTIA Network+ certificeringsexamen**. Door verschillende 802.11 standaarden, frequenties, bereik, kanaalbinding, antennetypen, encryptiestandaarden en SSID-configuraties te onderzoeken, kunnen mensen een sterke basis leggen in draadloze netwerkprincipes.

Vergeet niet om op de hoogte te blijven van de nieuwste ontwikkelingen en overheidsvoorschriften met betrekking tot draadloze technologieën, aangezien deze snel evolueren. Als je deze concepten onder de knie hebt, ben je goed uitgerust om draadloze netwerken effectief te ontwerpen, te implementeren en problemen op te lossen.

Welk kanaal kies je? Metingen van signaalsterkte en ruis geven de ontvangstkwaliteit weer. Controleer de kanaalbezetting met een spectrumanalyse en zoek in de AP-inventaris op welke kanalen aan naburige AP’s zijn toegewezen. In een ander fictief voorbeeld beschikken vier naburige AP’s over vier toegestane, aaneengesloten kanalen van elk 20 MHz in één blok van 80 MHz. Als je elk AP het hele blok toewijst, moeten alle vier hetzelfde kanaal gebruiken. Begin met een apart kanaal van 20 MHz per AP. Vergelijk vóór goedkeuring van het plan de effectieve doorvoersnelheid, het aantal hertransmissies en de kanaalbezetting tijdens het drukste uur. [Handleiding van Cisco Meraki voor wifinetwerken met een hoge apparaatdichtheid](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referenties

- [Amerikaanse federale communicatiecommissie (FCC)](https://www.fcc.gov/)
- [Certificeringen van Wi-Fi Alliance](https://www.wi-fi.org/)

## Het draadloze netwerk en toegangspunt herkennen (doel 2.3)

De SSID is de netwerknaam die clients zien. In een uitgebreide dienstenset delen meerdere toegangspunten dezelfde SSID met een aparte BSSID per radio-interface. Ook onafhankelijke buurnetwerken gebruiken soms dezelfde naam. Bepaal het toegangspunt met de BSSID, het kanaal en de controllerinventaris. Alleen dezelfde SSID bewijst geen gezamenlijk beheer.

### Een tweede radio plannen en de overdracht testen (doelen 2.3 en 5.4)

Plan op papier een tweede AP voor personeel. Houd het IoT-AP van het gezamenlijke lab apart. In een **infrastructuurnetwerk** verbinden clients met een AP. Een **ad-hocnetwerk** verbindt apparaten rechtstreeks. Een **maasnetwerk** gebruikt koppelingen tussen knooppunten voor het achterliggende transport. Een **punt-tot-puntbrug** koppelt twee vaste locaties, vaak met richtantennes.

Een **zelfstandig AP** bewaart zijn eigen configuratie. Een **lichtgewicht AP** ontvangt centraal beleid van een controller. Gebruik op beide personeels-AP’s dezelfde identificatie van de uitgebreide dienstenset (ESSID) en passende beveiligingsinstellingen. Noteer per radio een andere BSSID.

- **Kanaalplan.** Controleer in de VS bij 20 MHz op 2,4 GHz het lokale gebruik en kies uit de niet-overlappende kanalen 1, 6 en 11. Bij een fictieve meting is 1 druk, 6 matig bezet en 11 vrij. Begin met één AP op 11 bij 20 MHz en meet opnieuw. Bredere kanalen gebruiken meer spectrum. Signaalsterkte alleen toont geen rustig kanaal.
- **Regelgeving.** IEEE 802.11h omvat dynamische frequentiekeuze (DFS) en regeling van zendvermogen. Op toepasselijke 5GHz-kanalen verplicht radardetectie een kanaalwissel. Vergelijk kanaalgebeurtenissen met de tijden van verbindingsverlies.
- **Bandsturing.** Het AP stimuleert geschikte clients om een andere band te kiezen, bijvoorbeeld 5 GHz. De client beslist over de verbinding. Controleer aan beide kanten ondersteuning voor 6 GHz voordat je extra capaciteit meetelt.

**Overdracht tussen AP’s.** Een laptop gaat naar een ander kantoor. Het signaal blijft sterk, de BSSID verandert en de authenticatie mislukt. Controleer eerst het beveiligingsprofiel en de authenticatielogboeken van het tweede AP. Lukt aanmelden maar verdwijnt de gateway, vergelijk dan de VLAN-toewijzingen. Trek ruis in dBm af van ontvangen vermogen in dBm voor de signaal-ruisverhouding (SNR) in dB. In het magazijn geeft dit `−74 − (−89) = 15 dB`.

## Volgende stappen

Ga verder met [Mobiele technologieën en draadloze communicatie (Engels)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) of keer terug naar de [Network+-cursus](/network-plus-start/).

## Praktijklab, stap 09: wifi-standaarden

Breid de [gedeelde cursustopologie](/network-plus-start/#opbouwend-n10-009-lab) uit in een geïsoleerde kopie van de simulator. Sla de beginsituatie op als `09-before`.

**Doel en taken.** Plaats AP1 en een voorgesteld tweede toegangspunt op een plattegrond. Leg SSID, BSSID, band, kanaal, breedte, beveiliging, antenne en type client vast. Analyseer zes monsters van RSSI, ruis en SNR. Leg 802.11h, bandsturing, roaming en het verschil tussen autonome en centraal beheerde toegangspunten uit. Maak onderscheid tussen PHY-snelheid en gemeten doorvoer.

### Verwacht bewijs

Sla opdrachtuitvoer, pakketgegevens, tellers, diagrammen of verslagen op die elke uitkomst aantonen. Vergelijk je waarnemingen met de topologie en het adresplan. Verklaar afwijkingen voordat je een instelling wijzigt.

### Storing invoeren en herstellen

Plaats beide toegangspunten op hetzelfde brede kanaal. Leg het risico op concurrentie om zendtijd vast, werk het plan bij en sla de gecorrigeerde plattegrond op.

### Inleveren en beoordelingscriterium

Lever **`09-wireless-channel-plan.md`** in met doel, betrokken knooppunten, risico, terugdraaiprocedure en bewijs van beginsituatie, storing, herstel en opruiming.

**Geslaagd:** Het plan koppelt kanaalbreedte, overlap, signaal, ruis, antenne, roaming en beveiliging aan meetgegevens.

[Vorige stap](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Volgende stap](/network-plus/network-plus-course-wireless-security-iot-access/)

### Herhaalbare uitvoering en ingevuld voorbeeld

Packet Tracer toont of een client zich associeert. Gebruik voor gekalibreerde radiometingen een apart onderzoek op locatie. Gebruik voor de radioanalyse de meegeleverde waarden bij de plattegrond: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Elke groep geeft RSSI, ruis en SNR weer. Kies kanalen en breedtes op basis van de passende gegevens. Geef aan dat de monsters zijn meegeleverd.

**Welk kanaal past?** De zes waarden beschrijven de ontvangst. Gebruik een spectrummeting en het AP-overzicht om kanaalgebruik en de kanalen van naburige toegangspunten te bepalen. In een apart fictief plan delen vier nabije punten vier aangrenzende toegestane kanalen van 20 MHz in een blok van 80 MHz. Als elk toegangspunt het hele blok gebruikt, hergebruiken ze hetzelfde kanaal. Begin met één kanaal van 20 MHz per toegangspunt en vergelijk doorvoer, hertransmissies en bezetting van het medium tijdens de piek. [Cisco Meraki-handleiding voor wifi met veel apparaten](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Belangrijkste bronnen

- [Doelstellingen voor het CompTIA Network+ N10-009-examen](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [IEEE-standaard 802.11](https://standards.ieee.org/ieee/802.11/10548/)
