---
title: "Postkwantumcryptografie versus RSA: wat moet je migreren en wat blokkeert de invoering?"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Vergelijk kwantumrisico's voor RSA en AES, bekijk schattingen voor een aanval op RSA-2048 en plan een postkwantummigratie rond TLS, leveranciersondersteuning en FIPS 140-3."
genre: ["Cryptografie", "Cyberbeveiliging"]
tags: ["postkwantumcryptografie", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "cryptografische migratie"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Redactionele illustratie van een ring en een rooster van verbonden punten naast een halfgeleiderpakket"
coverCaption: ""
---

**Postkwantumcryptografie (PQC)** vervangt algoritmen met openbare sleutels waarvan de onderliggende wiskunde onveilig wordt zodra er een voldoende krachtige kwantumcomputer beschikbaar is. De beveiligingswinst komt voort uit een ander moeilijk probleem. RSA steunt op de moeilijkheid om een groot getal te ontbinden in factoren. **ML-KEM**, de NIST-standaard voor postkwantumsleuteluitwisseling, steunt op een roosterprobleem waarvoor bij de gestandaardiseerde parameters geen praktische aanval bekend is. Moderne symmetrische versleuteling, zoals AES, heeft een andere functie en blijft onderdeel van het ontwerp. [NIST-overzicht van postkwantumcryptografie](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [NIST-routekaart voor de overgang](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 is in theorie kwetsbaar. Op 3 december 2026 is er geen publiek geverifieerde doorbraak gemeld van een correct gegenereerde RSA-2048-modulus.** Het kwantumalgoritme bestaat. Publieke hardwaredemonstraties blijven ver verwijderd van de foutgecorrigeerde berekening die een volledige aanval vereist. Onderzoek met hulp van AI heeft sommige schattingen van de benodigde inspanning verlaagd. Die vooruitgang verdient aandacht, ook zolang de geschikte hardware ontbreekt. [NIST-routekaart voor de overgang](https://csrc.nist.gov/pubs/ir/8547/final) · [BSI-beoordeling van december 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Onderzoek naar AI-ondersteunde RSA-2048-circuits](https://arxiv.org/abs/2611.31158)

Begin met **verbindingen die informatie vervoeren die nu gestolen en later ontsleuteld kan worden**. Upgrade de sleuteluitwisseling op elke relevante netwerkverbinding en migreer authenticatie en ondertekening daarna via aparte trajecten. Voor sommige toepassingen bestaan de standaarden en softwareondersteuning al. Het knelpunt ontstaat wanneer een toepassing de instelling verbergt, een peer de groep niet kan onderhandelen of de vereiste **FIPS 140-3-module** geen goedgekeurde dienst voor die bewerking heeft.

## Belangrijkste punten

- **RSA en elliptische krommen delen een kwantumzwakte.** Grotere RSA-sleutels vergroten de klassieke veiligheidsmarge, maar laten het factorisatieprobleem bestaan. Het algoritme van Shor geldt ook voor de discrete-logaritmeproblemen achter gangbare Diffie-Hellman- en elliptische-krommeschema's.
- **Een toekomstige doorbraak van RSA-2048 kost nog steeds tijd.** Gepubliceerde schattingen voor hypothetische machines lopen uiteen van uren tot dagen, met grote verschillen in architectuur en aannames over middelen. AES heeft een ander kwantumrisico: een algemene versnelling van het zoeken naar sleutels.
- **Een beveiligde verbinding voert meerdere cryptografische taken uit.** Een TLS-verbinding kan hybride sleuteluitwisseling met ML-KEM gebruiken, een RSA- of ECDSA-certificaat inzetten en AES-GCM gebruiken voor gegevens tijdens transport. Elke keuze beantwoordt een andere beveiligingsvraag.
- **FIPS 203 en FIPS 140-3 beantwoorden verschillende vragen.** De eerste definieert ML-KEM. De tweede bevat validatievereisten voor een specifieke cryptografische module. Controleer de goedgekeurde bewerking in de exacte versie, het platform en de modus die je overweegt.
- **Gebruik bewijs van de onderhandelde verbinding.** Een releasebericht waarin een browser, load balancer, VPN, toepassing of server PQC-ondersteuning meldt, zegt weinig over een sessie totdat je beide eindpunten en het geselecteerde algoritme controleert.
- **Bescherm vertrouwen dat lang moet meegaan.** Vertrouwelijke dossiers hebben op korte termijn prioriteit omdat onderschepte gegevens bewaard blijven. Firmware, certificaatroots en ondertekening van artefacten vragen ook om vroege planning, want verificatiesleutels vervangen kost tijd.

## Wat maakt postkwantumcryptografie sterker dan RSA?

### Het moeilijke probleem verandert

RSA gebruikt een modulus die ontstaat door grote priemgetallen met elkaar te vermenigvuldigen. Klassieke computers hebben geen praktische algemene methode om een correct gegenereerde RSA-modulus van aanbevolen grootte te factoriseren. Een **cryptanalytisch relevante kwantumcomputer**, soms afgekort tot CRQC, zou genoeg betrouwbare kwantumbronnen hebben om het algoritme van Shor op echte cryptografische parameters uit te voeren. Het algoritme van Shor lost factorisatie van gehele getallen en discrete logaritmen in polynomiale tijd op binnen het relevante kwantummodel. [NIST IR 8547, algoritmen die kwetsbaar zijn voor kwantumaanvallen](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

De overstap van RSA-2048 naar **RSA-3072** vergroot de klassieke veiligheidsmarge. De richtlijnen voor sleutelbeheer van NIST koppelen deze modulusgroottes respectievelijk aan ongeveer 112 en 128 bits klassieke veiligheidssterkte. Geen van beide vervangt de factorisatieaanname. **ECDH, ECDSA en EdDSA** gebruiken elliptische krommen met veel kleinere openbare sleutels, maar het algoritme van Shor geldt ook voor hun onderliggende discrete-logaritmeprobleem. [NIST-richtlijnen voor sleutelbeheer](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** verandert het onderliggende probleem in Module Learning With Errors. Je kunt de naam lezen als een grote verzameling gestructureerde vergelijkingen waaraan kleine fouten zijn toegevoegd. Verborgen gegevens uit de openbare gegevens terughalen vereist het oplossen van een ander probleem dan RSA factoriseren of een discrete logaritme op een elliptische kromme berekenen. **ML-DSA** steunt ook op gestructureerde roosters, maar heeft een andere cryptografische functie. **SLH-DSA** bouwt handtekeningen op basis van hashfuncties en biedt een goedgekeurd alternatief voor ondertekening uit een andere wiskundige familie. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Wat de huidige kwantumprocessors hebben aangetoond

Een **fysieke qubit** is een hardware-element dat onderhevig is aan ruis. Een **logische qubit** codeert kwantuminformatie over meerdere fysieke qubits, zodat de machine fouten tijdens de uitvoering detecteert en corrigeert. De relevante maatstaf is hoeveel betrouwbare logische bewerkingen de machine tijdens een grote berekening kan uitvoeren. Een ruwe qubittelling laat foutpercentages, ondersteunde bewerkingen en de benodigde rekentijd buiten beschouwing. [NIST-onderzoek naar fouttolerante neutrale-atoomcomputers](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

In december 2026 rapporteerden onderzoekers van Quantinuum **realtime foutdecodering en universele logische bewerkingen** op Helios, met een code die acht logische qubits in 30 fysieke qubits codeert. Het experiment toont een methode om fouten tijdens nuttige bewerkingen op een kleine gecodeerde groep te corrigeren. Een volledige uitvoering van Shor vereist een veel groter systeem dat de noodzakelijke logische bewerkingen en foutcorrectie tijdens de hele berekening kan volhouden. Experimenten met kleine getallen of circuits waarvan de antwoorden bekend zijn, tonen deze capaciteit niet aan. [Quantinuum-rapport over hardware](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Experimenteel artikel](https://arxiv.org/abs/2612.02257)

### Hoe lang duurt een kwantumaanval op RSA-2048?

**Polynomiale tijd beschrijft hoe de hoeveelheid werk schaalt met de invoergrootte.** Bij een specifieke sleutelgrootte moet de machine nog steeds een groot circuit uitvoeren. De tijd hangt af van de snelheid van foutcorrectie, logische bewerkingen en verwerking van metingen. Extra hardware maakt het mogelijk een deel van het werk parallel uit te voeren. Verschillende ontwerpen leveren verschillende schattingen voor dezelfde sleutelgrootte op. [Artikel van Shor over factorisatie](https://arxiv.org/abs/quant-ph/9508027) · [Googles schatting van middelen voor RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Gepubliceerde schatting voor één RSA-2048-modulus | Gemodelleerde fysieke qubits | Geschatte rekentijd |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Minder dan 1 miljoen ruisgevoelige qubits | Minder dan 1 week |
| Pappalardo en collega's, 2026, compact cat-qubitontwerp | Ongeveer 23.000 cat-qubits | 3,14 dagen |
| Pappalardo en collega's, 2026, sneller cat-qubitontwerp | Ongeveer 611.000 cat-qubits | 1,25 uur |

Dit zijn **schattingen van benodigde middelen voor voorgestelde machines**. Beide onderzoeken gaan uit van een foutcorrectiecyclus van 1 microseconde en een reactietijd voor besturing van 10 microseconden. Gidney gebruikt een oppervlaktecode en een poortfoutpercentage van 0,1%. De genoemde cat-qubitconfiguraties gaan uit van een kans van 0,05% op een faseflipsfout op circuitniveau en geen bitflips. Ruwe qubit-aantallen van verschillende ontwerpen vertegenwoordigen geen gelijkwaardige capaciteit. De schattingen zeggen hoe lang een uitvoering zou kunnen duren zodra geschikte hardware bestaat. Ze geven geen datum waarop die hardware beschikbaar komt. [Schatting van benodigde middelen door Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Schattingen van cat-qubitmiddelen](https://arxiv.org/abs/2610.37839v2)

**Eén geslaagde uitvoering richt zich op één modulus.** Het terughalen van de privésleutel van een opnieuw gebruikt RSA-certificaat kan elk systeem raken dat op diezelfde sleutel vertrouwt. Voor andere, onafhankelijk gegenereerde sleutels zijn afzonderlijke aanvallen nodig. Eerdere TLS-sessies met forward secrecy hebben hun eigen tijdelijke uitwisselingen. Dit onderscheid is van belang wanneer je gedeelde certificaatsleutels en ouder RSA-sleuteltransport inventariseert. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Waarom AES onderdeel van de stack blijft

**AES** beveiligt grote hoeveelheden gegevens met een geheime sleutel die beide partijen delen. Shor richt zich op factorisatie en discrete logaritmen, de wiskunde achter traditionele schema's met openbare sleutels. Voor AES is **Grovers algoritme** de algemene kwantumbedreiging. In een geïdealiseerde sleutelzoekactie halveert dit ongeveer het aantal pogingen van `2^k` naar `2^(k/2)` voor een sleutel van `k` bits. Dit is een kwadratische versnelling. De zoekkosten groeien nog steeds exponentieel met de sleutellengte. [NIST AES-standaard](https://csrc.nist.gov/pubs/fips/197/final) · [NIST-PQC-FAQ over Grovers algoritme](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Symmetrische versleuteling | Klassiek uitputtend zoeken, orde van pogingen | Geïdealiseerd zoeken met Grover, orde van queries |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

De rechterkolom telt **geïdealiseerde kwantumqueries** onder de aanname van een willekeurig gekozen sleutel en genoeg bekende platte en versleutelde tekst om deze te identificeren. Houd voor een schatting van de verstreken tijd rekening met een omkeerbaar AES-circuit en vele opeenvolgende iteraties met foutcorrectie. NIST merkt ook op dat parallellisatie van grote zoekacties het voordeel van Grover vermindert ten opzichte van parallel klassiek zoeken. AES-256 biedt meer marge tegen sleutelzoeken waar je profiel dit ondersteunt of vereist. [NIST-PQC-FAQ over praktisch kwantumzoeken](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Voorbeeld:** Een archief dat met AES-256 is versleuteld, is ook afhankelijk van de manier waarop de dienst de AES-sleutel beveiligt. Als het archief een met RSA omwikkelde sleutel bevat, kan een toekomstige RSA-doorbraak de sleutel blootleggen en normale AES-ontsleuteling mogelijk maken. Behoud de bulkversleuteling en geef voorrang aan de kwetsbare **sleuteluitwisseling of sleutelomwikkeling** op elk traject. [NIST SP 800-56B Rev. 2, RSA-sleuteltransport](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Cryptografische taak | Huidig voorbeeld | Postkwantummigratie |
|---|---|---|
| **Sessiesleutels vaststellen** | ECDHE, klassieke DH of RSA-sleuteltransport in oudere systemen | Gebruik een beoordeeld protocol met ML-KEM of hybride sleuteluitwisseling |
| **Identiteit of herkomst bewijzen** | RSA-PSS-, ECDSA- of EdDSA-handtekeningen | Plan compatibele ML-DSA- of SLH-DSA-ondertekening en -verificatie |
| **Verkeer of bestanden versleutelen** | AES met een geschikte modus, zoals AES-GCM voor TLS | Behoud geschikte symmetrische versleuteling en bescherm hoe de sleutels worden vastgesteld en opgeslagen |

*Begin met het dreigingsmodel. Bepaal welke bewerking met een openbare sleutel de gegevens of vertrouwensbeslissing beveiligt voordat je een vervanging kiest.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagram dat sleuteluitwisseling en identiteitsverificatie toont als afzonderlijke bewerkingen voordat AES de toepassingsgegevens beschermt" >}}

## Waarom migreren voordat een kwantumcomputer klaar is?

### Nu verzamelen, later ontsleutelen

Een derde partij die vandaag versleutelde uitwisselingen vastlegt, krijgt **een kopie van de cijfertekst en de openbare handshakegegevens**. Als partijen alleen traditionele sleuteluitwisseling met openbare sleutels gebruikten, kan een toekomstige kwantumaanval op een opgenomen handshake het onderliggende verkeer blootleggen. Zelfs tijdelijke ECDHE, dat forward secrecy biedt tegen latere compromittering van een langetermijnondertekeningssleutel, blijft afhankelijk van de beveiliging van de tijdelijke uitwisseling die over het netwerk is vastgelegd. Een ondersteunde **postkwantumhybride handshake** pakt deze specifieke blootstelling aan op de verbinding waar beide peers die onderhandelen. [NIST-routekaart voor de overgang](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Illustratief voorbeeld:** Een onderzoeksorganisatie verstuurt in 2026 onderzoeksresultaten en ondersteunende dossiers. De dossiers blijven **15 jaar** gevoelig, tot en met 2041. Als aanbesteding, vervanging, updates en uitroltests **vier jaar** duren, is de implementatie in 2030 afgerond.

Vergelijk **de vertrouwelijkheidsduur van gegevens plus de migratievoorlooptijd** met de onzekere tijd tot een praktische aanval. Lange inkooptrajecten en langlevende gegevens maken een vroege start waardevoller. [NIST IR 8547, timing van migratie](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Gegevens of bedrijfsmiddel | Eerste vraag |
|---|---|
| **Patiënt- of onderzoeksgegevens** | Hoelang zou een opgenomen overdracht nog gevoelige informatie onthullen? |
| **Back-ups en exports** | Welk mechanisme met openbare sleutels beschermt de opgeslagen AES-sleutels, en wie bewaart oudere kopieën? |
| **Firmware en bootvertrouwen** | Hoelang accepteren ingezette apparaten de huidige ondertekeningsroot, en hoe ontvangen ze een nieuwe? |
| **Kortlevende openbare inhoud** | Welke sessie vervoert ook inloggegevens of geauthenticeerd beheer naast de openbare inhoud? |

### Handtekeningen hebben een andere deadline

Een **ondertekeningssleutel** beschermt integriteit en herkomst. Zodra een aanvaller een praktische manier heeft om de privésleutelbewerking uit de openbare sleutel terug te halen of na te bootsen, kan een kwetsbare verifier een vervalste firmware-image of een vervalst certificaat accepteren. Apparaten die nog tien jaar ingezet blijven, hebben een praktische route nodig om nieuwe verificatiealgoritmen en trust anchors te installeren. De huidige firmwareondertekening verdient aandacht, ook wanneer de firmware geen privégegevens bevat. [NIST-routekaart voor de overgang](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [NSA-hub voor postkwantumbronnen](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Uitgewerkt voorbeeld:** Een vloot verifieert firmware met een sleutel die in de eerste-fase-bootloader is vastgelegd. Een nieuwe ondertekenaar op de buildserver installeren verandert de volgende handtekening, maar de vloot heeft nog steeds een compatibele verifier en trust anchor nodig. Ontwerp en test **de verifier-update voordat je de oude ondertekenaar uitschakelt**. Behoud ondertekende herstelpakketten en controleer het gedrag bij downgrades, ook wanneer een apparaat meerdere updatecycli overslaat.

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## De NIST-standaarden en wat ze vervangen

**FIPS 203** specificeert ML-KEM, een op modulaire roosters gebaseerd **mechanisme voor sleutelinkapseling**. De ene partij gebruikt de openbare inkapselsleutel van een peer om een cijfertekst en een gedeeld geheim te maken. De peer haalt hetzelfde geheim terug met de privésleutel voor decapsulatie. Een geauthenticeerd protocol leidt vervolgens verkeerssleutels af uit het gedeelde materiaal en gebruikt symmetrische versleuteling voor de toepassingsgegevens. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, aanbevelingen voor KEM's](https://csrc.nist.gov/pubs/sp/800/227/final)

| ML-KEM-parameterset | Inkapselsleutel | Cijfertekst |
|---|---:|---:|
| **ML-KEM-512** | 800 bytes | 768 bytes |
| **ML-KEM-768** | 1.184 bytes | 1.088 bytes |
| **ML-KEM-1024** | 1.568 bytes | 1.568 bytes |

*Alle drie de sets produceren een gedeeld geheim van 32 bytes. NIST beveelt ML-KEM-768 aan als algemene standaard in IR 8547. Volg het genoemde profiel wanneer een contract of toepasselijk beleid een andere set vereist.* [FIPS 203, tabel 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** specificeert ML-DSA voor digitale handtekeningen. Een ondertekenaar gebruikt een privésleutel en publiceert een handtekening. Een verifier gebruikt de openbare sleutel om de ondertekende bytes te controleren. **FIPS 205** specificeert SLH-DSA, dat diversiteit op basis van hashfuncties biedt met grotere handtekeningen. Kies op basis van beleid, handtekeninggrootte, ondertekenings- en verificatieprestaties, vertrouwensmodel en implementatiebeschikbaarheid. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| ML-DSA-parameterset | Openbare sleutel | Handtekening |
|---|---:|---:|
| **ML-DSA-44** | 1.312 bytes | 2.420 bytes |
| **ML-DSA-65** | 1.952 bytes | 3.309 bytes |
| **ML-DSA-87** | 2.592 bytes | 4.627 bytes |

*Deze groottes betreffen ruwe sleutels en handtekeningen. Certificaten en protocolcoderingen voegen bytes toe.* [FIPS 204, tabel 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, ML-DSA-certificaatidentificaties](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, SLH-DSA-certificaatidentificaties](https://www.rfc-editor.org/rfc/rfc9909.html)

**Algoritmediversiteit** is van belang omdat een nieuwe ontdekking rond gestructureerde roosters gevolgen kan hebben voor meerdere leden van dezelfde algoritmefamilie. NIST heeft **HQC**, een KEM op basis van foutcorrigerende codes, geselecteerd voor standaardisatie als toekomstig alternatief voor ML-KEM. De aankondiging van een selectie is een stap richting een standaard. Gebruik voor productieaankopen de gepubliceerde standaarden en gevalideerde opties die je beleid toestaat. [NIST-selectie van HQC](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## Hybride TLS, SSH, VPN's en certificaatondersteuning

### Wat hybride TLS beschermt

**RFC 10024** definieert drie hybride groepen voor sleuteluitwisseling in TLS 1.3. De algemeen gebruikte `X25519MLKEM768` combineert tijdelijke X25519-Diffie-Hellman met ML-KEM-768. TLS verwerkt beide geheimen met de constructie uit RFC 9954. De beoogde bescherming blijft bestaan als één component faalt, zolang de andere veilig blijft en het protocol en de implementatie aan de aannames voldoen. Een beleid voor hybride terugval moet je nog steeds testen. Een verbinding die alleen X25519 selecteert, bevat geen ML-KEM-bijdrage. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminologie voor hybride cryptografie](https://www.rfc-editor.org/rfc/rfc9794.html)

**Sleuteluitwisseling en authenticatie worden afzonderlijk onderhandeld.** Een dienst met een RSA-certificaat profiteert nog steeds van hybride sleuteluitwisseling tegen het passief opnemen van een sessie. Een klassieke handtekening tijdens de handshake of een klassieke certificaatketen blijft van belang bij de beoordeling van een toekomstige aanvaller die interactie met de verbinding heeft of een server nabootst. Registreer de onderhandelde groep, de handtekening tijdens de handshake en de certificaatketen als afzonderlijke velden. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Grafiek die X25519-shares van 32 bytes vergelijkt met X25519MLKEM768-shares van 1.216 bytes voor clients en 1.120 bytes voor servers" >}}

| TLS-groep voor sleuteluitwisseling | Client-share | Serverbijdrage |
|---|---:|---:|
| **X25519** | 32 bytes | 32 bytes |
| **X25519MLKEM768** | 1.216 bytes | 1.120 bytes |
| **SecP256r1MLKEM768** | 1.249 bytes | 1.153 bytes |
| **SecP384r1MLKEM1024** | 1.665 bytes | 1.665 bytes |

*De vergelijking gebruikt de lengtes van ruwe key-share-payloads.* De X25519-hybride voegt **1.184 bytes aan de clientzijde** en **1.088 bytes aan de serverzijde** toe ten opzichte van één X25519-share. Extensies, aanvullende aangeboden shares, certificaatketens en transportheaders brengen extra kosten met zich mee. [TLS 1.3-codering van key shares](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, groottes van hybride shares](https://www.rfc-editor.org/rfc/rfc10024.html)

### Waar de implementatie vastloopt

**Verbindingsgrootte en latentie** moet je afzonderlijk meten. Een grotere ClientHello wordt soms over meerdere TCP-segmenten verdeeld. Bij QUIC werkt de grootte van de hello samen met UDP-datagramgroottes en de versterkingslimiet van de server voordat het adres is gevalideerd. Oudere proxies of inspectieapparaten kunnen grotere berichten of onbekende groepen verkeerd verwerken. Meet **slagingspercentage, onderhandelde groep, handshakelatentie, nieuwe pogingen en CPU-belasting** op gewone en beperkte verbindingen. Alleen een grotere share vertelt je niets over de rondetijdkosten of aanhoudende doorvoer. [QUIC-transport, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS voor QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Test **volledige en hervatte sessies** afzonderlijk, en neem 0-RTT mee als je dienst vroege gegevens accepteert. Vroege gegevens gebruiken sleutels die uit de vooraf gedeelde sleutel zijn afgeleid voordat de server een nieuwe share bijdraagt. Een volledige handshake met een hybride groep toont welke uitwisseling de volledige handshake beschermde. Controleer de hervattingsmodus afzonderlijk bij het vaststellen van de dekking. [TLS 1.3, volledige handshake, hervatting en 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** introduceerde ondersteuning voor ML-KEM, ML-DSA en SLH-DSA en wijzigde het standaardgedrag van TLS zodat hybride groepen de voorkeur krijgen. De release-opmerkingen van OpenSSL beschrijven dat zowel `X25519MLKEM768` als `X25519` standaard worden aangeboden. Een toepassing kan een eigen bibliotheek bevatten, de groepslijst vastzetten, een andere provider laden of verbindingen bij een proxy beëindigen. Controleer het resultaat van de actieve dienst voor representatieve verbindingen. [Release-opmerkingen OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Documentatie over ondersteunde groepen in OpenSSL](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**Browserondersteuning is maar de helft van een TLS-implementatie.** Chrome 131 stapte over van de Kyber-hybride uit een conceptversie naar de definitieve ML-KEM-variant met een andere TLS-groepsidentifier. Op 3 december 2026 meldde Mozilla postkwantumbescherming bij **52% van de door Firefox gestarte TLS-handshakes** en wees beperkte serveradoptie aan als beperking. Meet welk percentage sessies op jouw dienst hybride sleuteluitwisseling onderhandelt. [Overstap van Chrome naar ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Update van Mozilla over de postkwantumuitrol](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** voegde `mlkem768x25519-sha256` toe en **10.0** maakte deze methode de standaardkeuze. Beide peers hebben nog steeds een compatibele configuratie nodig. OpenSSH **10.1** waarschuwt standaard als de geselecteerde sleuteluitwisseling geen postkwantumbescherming biedt. [Postkwantumondersteuning in OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, informatieve specificatie voor hybride SSH-sleuteluitwisseling](https://www.rfc-editor.org/rfc/rfc10042.html)

Controleer **SSH-host- en gebruikersauthenticatie** afzonderlijk. OpenSSH 10.6 schakelde het hybride handtekeningalgoritme `ssh-mldsa44-ed25519` in, en 10.6p2 stond het gebruik ervan toe als toegelaten CA-handtekeningalgoritme. Alleen de sleuteluitwisseling bijwerken laat de bestaande configuratie voor host- en gebruikersvertrouwen intact. [Release-opmerkingen OpenSSH 10.6 en 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

**VPN-implementaties** vereisen afzonderlijke controles voor het exacte protocol en de peers. IKEv2 heeft een raamwerk voor meerdere sleuteluitwisselingen en een andere extensie voor het combineren van een postkwantum vooraf gedeelde sleutel. Die RFC's beschrijven protocolmogelijkheden. De gateway, client, provisioning, geselecteerde algoritmen, hardware-offload en platformgebonden cryptografische module bepalen welke opties je VPN aanbiedt. [RFC 9370, meerdere IKEv2-sleuteluitwisselingen](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, IKEv2-postkwantum vooraf gedeelde sleutels](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="The NSA Just Issued an Urgent Warning About Encryption…" enable="true" >}}

### Eén veilig ogend eindpunt kan een klassieke verbinding verbergen

**Voorbeeld:** Een portaal voor uitkeringen onderhandelt hybride TLS vanaf een browser naar een CDN-edge. Het CDN beëindigt de browserverbinding en opent daarna een nieuwe verbinding naar de oorsprong van het portaal. Een opname van een verbinding tussen edge en oorsprong die alleen klassieke ECDHE gebruikt, blijft kwetsbaar voor latere ontsleuteling als een aanvaller de benodigde kwantumcapaciteiten verkrijgt. Controleer de instellingen van edge en oorsprong en neem zo nodig databaseverkeer, back-ups en andere downstreamverbindingen mee. [TLS-instellingen van Cloudflare voor oorsprongservers](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagram met afzonderlijke TLS-sessies tussen browser en edge en tussen edge en oorsprong, waarbij alleen de eerste hybride sleuteluitwisseling onderhandelt" >}}

### Certificaatondersteuning vereist een eigen migratie

**X.509-algoritme-identifiers** stellen software in staat het algoritme van een certificaat te coderen en herkennen. RFC 9881 definieert identifiers voor ML-DSA, RFC 9909 behandelt SLH-DSA en RFC 9935 behandelt ML-KEM-sleutels voor sleutelinkapseling. Een gepubliceerde identifier is slechts één onderdeel. Uitgiftebeleid, truststores, CA-tooling, vertrouwende partijen, controle van intrekkingen, testinfrastructuur en clients op oude besturingssystemen bepalen de werkelijke grenzen van de implementatie. Toon inschrijving, verlenging, intrekking en herstel aan binnen de echte vloot voordat je een nieuw certificaatprofiel verplicht stelt. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Waarom FIPS 140-3-validatie langer duurt dan softwareondersteuning

**FIPS 203 werd in augustus 2024 definitief.** Ondersteuning in een bibliotheek, een modulevalidatiecertificaat dat de implementatie dekt en productondersteuning in een goedgekeurde configuratie zijn afzonderlijke mijlpalen. Als beleid alle drie vereist, wordt de implementatiedatum bepaald door de laatste mijlpaal. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Bewijs | Wat het bewijs je vertelt |
|---|---|
| **FIPS 203, 204 of 205** | De algoritmen en parametersets die NIST heeft gestandaardiseerd |
| **Cryptographic Algorithm Validation Program (CAVP)** | De geteste algoritme-implementatie voldoet aan de toepasselijke vereisten |
| **CMVP-modulecertificaat** | Een gedefinieerde cryptografische module voldeed onder gedocumenteerde omstandigheden aan de FIPS 140-vereisten |
| **Configuratiehandleiding van de leverancier en runtimebewijs** | De productrelease koppelt aan de module en voert de vereiste bewerking uit in de goedgekeurde configuratie |

**Modulegrenzen** verklaren een groot deel van het verschil. Een laboratorium onderzoekt een specifieke module, inclusief aspecten als rollen, diensten, beheer van gevoelige beveiligingsparameters, zelftests en de operationele omgeving. Het Cryptographic Module Validation Program beoordeelt de inzending van het laboratorium. Een certificaat kan een voorbehoud bevatten, slechts bepaalde versies dekken of een dienst vermelden die de toepassende toepassing nooit aanroept. Het **Security Policy**-document van de module beschrijft de implementatievoorwaarden. De integratiedocumentatie van de leverancier moet uitleggen hoe het product daaraan voldoet. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [CMVP-beheershandleiding](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**De identifier van de hybride groep is van belang in de goedgekeurde modus.** RFC 10024 plaatst het ML-KEM-gedeelde geheim als eerste in `X25519MLKEM768`. Bij `SecP256r1MLKEM768` en `SecP384r1MLKEM1024` komt het ECDHE-geheim eerst. De goedgekeurde hybride afleiding die in de RFC wordt beschreven, vereist een gecertificeerde implementatie voor de eerste groep. Controleer het beveiligingsbeleid van de module en eventuele aanvullende eisen van je organisatie voor beide componenten. [RFC 10024, sectie 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Wat de gepubliceerde datums laten zien

**OpenSSL 3.5** bracht in april 2025 PQC-ondersteuning uit. Het **OpenSSL FIPS Provider 3.5.9-certificaat #5586** van NIST vermeldt **13 november 2026** als datum van de eerste validatie, met goedgekeurde ML-KEM-, ML-DSA- en SLH-DSA-diensten. Er zit ongeveer 19 maanden tussen de eerste bibliotheekrelease en dit modulecertificaat. Om de duur toe te schrijven, is afzonderlijk bewijs nodig voor ontwikkeling door de leverancier, laboratoriumtests en de tijd die de inzending bij de CMVP-beoordeling doorbracht. [Aankondiging van OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [CMVP-certificaat #5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Beveiligingsbeleid van de module](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

De **Sansec HSM Cryptographic Module, certificaat #5503**, vermeldt **25 augustus 2026** als datum van de eerste validatie en somt goedgekeurde bewerkingen op voor die drie algoritmefamilies. Het inkoopprobleem is een gevalideerde module vinden die de **exacte bewerking, integratie en omgeving** dekt die je product nodig heeft. Een goedgekeurde ondertekeningsbewerking in een HSM vereist bijvoorbeeld nog steeds een compatibele certificaatautoriteit en voldoende toepassingsondersteuning. [CMVP-certificaat #5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NIST gebruikte een **tijdelijk validatieprogramma** voor in aanmerking komende oudere inzendingen, met een certificaatvervaltermijn van twee jaar en een vastgelegd vervolgproces. De oorspronkelijke uiterste datum voor inzendingen lag vóór 1 januari 2024 en de uiterste kennisgevingsdatum vóór 1 oktober 2024. Een nieuwe PQC-module in 2026 heeft een actuele route nodig volgens de toepasselijke CMVP-regels. Vraag leveranciers om het daadwerkelijke certificaat of de actuele status, de verwachte reikwijdte en het doelplatform. [CMVP-programmatische overgangen](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Modules in behandeling](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagram dat een algoritmestandaard, geteste implementatie, modulecertificaat, productintegratie en onderhandelde productieverbinding met elkaar verbindt" >}}

### Wat je een leverancier moet vragen voordat je koopt

1. **Identificeer de exacte build.** Vraag naar de productbuild, versie van de cryptografische module, het certificaatnummer en de platforms die het beveiligingsbeleid dekt.
2. **Controleer de specifieke dienst.** Vraag welke goedgekeurde bewerkingen ML-KEM-inkapseling en -decapsulatie, sleuteluitwisseling in de gekozen hybride groep of ondertekening en verificatie dekken.
3. **Vraag om runtimebewijs.** Vraag hoe je de goedgekeurde modus en de onderhandelde groep kunt controleren. Controleer beide eindpunten en elke tussenliggende TLS-beëindiger.
4. **Bekijk de voorbehouden.** Bevestig relevante beperkingen op entropiebronnen, externe sleutels, parametersets, goedgekeurde besturingsomgevingen en updates.
5. **Plan vertragingen in.** Als de vereiste combinatie nog in behandeling is, houd de inkoop- of implementatieafhankelijkheid bij. Gebruik een conforme configuratie in productie en voer compatibiliteitstests gefaseerd uit waar je beleid dit toestaat.

**Voorbeeld:** Een gereguleerde klant vereist FIPS 140-3 voor een gateway. De leverancier toont een certificaat voor een andere modulebuild en een schermafbeelding van hybride onderhandeling op een testbuild. Vraag om het certificaat en beveiligingsbeleid voor de **productiebuild die aan de klant wordt geleverd** en controleer de daadwerkelijke hybridedienst in de goedgekeurde modus.

## Wat overheidstermijnen betekenen in december 2026

**Definitief NIST IR 8547** plant de afschaffing van bepaalde kwantumkwetsbare handtekening- en sleuteluitwisselingsschema's na **2030** en het verbod ervan volgens NIST-standaarden en -richtlijnen na **2035**. Het rapport bevat eerdere doelen voor federale systemen met een hogere prioriteit. Behandel deze datums als planningsdata voor standaardovergangen. Ze voorspellen niet wanneer een kwantumaanval praktisch wordt. [Definitief NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**Executive Order 14412 en OMB M-26-15** stellen een strakker migratietraject voor de Amerikaanse federale overheid vast. Het uitvoeringsbesluit stelt 31 december **2030** als datum voor postkwantumsleuteluitwisseling en 31 december **2031** voor postkwantumdigitale handtekeningen op federale bedrijfsmiddelen met hoge waarde en systemen met grote impact. Het OMB-memorandum voert de migratie uit voor de systemen die eronder vallen en sluit nationale-veiligheidssystemen uit. Controleer welke bevoegdheid van toepassing is voordat je een datum in een inkoop- of herstelplan opneemt. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

Sectie 6 van het besluit draagt NIST ook op om binnen 180 dagen na 22 juni 2026 **CMVP-processen te herzien om validatie te versnellen**. Een opdracht om validatie te versnellen laat de projectafhankelijkheid bestaan totdat het benodigde modulecertificaat en de productconfiguratie beschikbaar zijn. [Executive Order 14412, sectie 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**National Security Systems** volgen toepasselijke NSA- en CNSS-richtlijnen, waaronder CNSA 2.0 voor de toepassingen waarop dit van toepassing is. Op **2 december 2026** drong de NSA er bij eigenaren, beheerders en leveranciers van NSS op aan de migratie onmiddellijk te versnellen. De richtlijnen benadrukken cryptografische inventarissen, TLS- en vertrouwensafhankelijkheden, inkoop, gevalideerde producten en ondersteuning voor toekomstige algoritmewijzigingen. Andere organisaties moeten datums bepalen op basis van hun contracten, regelgeving en gegevenslevensduur. [NSA-advies van december 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [NSA-hub voor PQC-bronnen](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Tech giants, NSA issue urgent encryption warning" enable="true" >}}

## Wat recent onderzoek betekent voor bredere beveiliging

### Wat AI heeft veranderd aan de RSA-dreiging

**AI helpt onderzoekers nu al bij het zoeken naar betere circuits.** Een preprint uit november 2026 van Li en collega's gebruikt een LLM om verbeterde ontwerpen te zoeken voor de kwantumaritmetiek in het algoritme van Shor. Het team rapporteert een geraamd RSA-2048-circuit met minder dan een miljard Toffoli-bewerkingen, een type kwantumpoort dat zij gebruiken om de circuitkosten te tellen. Het werk verifieert ontwerponderdelen en schat de logische hoeveelheid werk. Het beschrijft niet de uitvoering van het volledige circuit of het terughalen van een echte RSA-2048-sleutel. [Li en collega's, kwantumcompilatie voor RSA-2048](https://arxiv.org/abs/2611.31158)

**AI-ondersteund onderzoek kan de benodigde kwantumbronnen verminderen of een klassieke kortere route vinden.** Die tweede uitkomst zou de dreiging ook zonder kwantumcomputer veranderen. In de beoordeling van 3 december vond de Duitse BSI op basis van de beschikbare informatie geen directe, wijdverspreide bedreiging voor normaal ingezette cryptografie. De instantie waarschuwde dat vooruitgang in AI-ondersteunde wiskunde bestaande migratietermijnen kan verkorten. Zoek bij een claim over het breken van RSA naar een representatieve modulus van 2.048 bits, onafhankelijk geverifieerde factoren of een geldige gelijkwaardige demonstratie en een opgegeven kostprijs. Zwak gegenereerde sleutels en verkleinde testgevallen beantwoorden beperktere vragen. [Risicobeoordeling van de BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

Dezelfde grenzen van bewijs gelden voor andere primitieve bouwstenen. Anthropic rapporteerde in juli 2026 een verbeterde aanval op **zeven van de tien rondes van AES-128**. Volledige AES-128 gebruikt alle tien. Afzonderlijk concludeerde de Britse NCSC dat recent theoretisch werk aan roosterproblemen geen praktische bedreiging oplevert voor gestandaardiseerde **ML-KEM of ML-DSA** en handhaafde de migratieadviezen. Lees welk algoritme, welke parameters en welk rekenmodel zijn getroffen voordat je een productiebesluit wijzigt. [Onderzoek van Anthropic naar AES met minder rondes](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Beoordeling van postkwantumonderzoek door de Britse NCSC](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### Wat als P gelijk is aan NP?

**P versus NP is een open vraag over klassieke berekeningen.** In grote lijnen bevat P beslissingsproblemen met polynomiale oplossingen. NP bevat beslissingsproblemen waarvan voorgestelde oplossingen in polynomiale tijd kunnen worden geverifieerd. Het beslissingsprobleem voor factorisatie vraagt of een getal een niet-triviale factor heeft die kleiner is dan een opgegeven grens. Een voorgestelde factor is eenvoudig te controleren door deling. Een efficiënte methode om die ja-neevragen te beantwoorden, zou je ook in staat stellen de grenzen te verkleinen totdat je een factor vindt. [Clay Mathematics Institute, P versus NP](https://www.claymath.org/millennium/p-vs-np/) · [Formele probleemstelling van Stephen Cook](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Een constructief, praktisch resultaat dat P = NP aantoont, zou gevolgen hebben die verder gaan dan RSA.** Een algemene efficiënte zoekmethode zou ook andere aannames over openbare sleutels en symmetrische sleutels bedreigen, omdat je een kandidaat-sleutel eenvoudig kunt controleren met bekende platte en versleutelde tekst. Polynomiale tijd alleen zegt niets over de praktische rekentijd bij gangbare parametergroottes. Een bewijs van P ≠ NP zou een scheiding in het slechtste geval aantonen en laat nog steeds ruimte voor efficiënte factorisatie of aanvallen op specifieke cryptografische problemen. Het algoritme van Shor toont al waarom de kwantumbedreiging voor RSA geen oplossing van deze klassieke vraag vereist. [Clay Mathematics Institute, P versus NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich over complexiteit in cryptografie](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Oorspronkelijk artikel van Shor](https://arxiv.org/abs/quant-ph/9508027)

**Beveiliging vereist inventarisatie over grenzen tussen organisaties.** Een zakelijke transactie kan browsers, beheerde gateways, SaaS van derden en opslag passeren. Browserreleases, beheerde diensten en netwerkapparaten volgen afzonderlijke planningen. Leg bij elke grens de eigenaar en het bewijs vast en neem vernieuwings- en vervangingsmijlpalen op in leverancierscontracten.

**Cryptografische wendbaarheid vraagt om een operationele definitie.** Een configureerbare lijst met algoritmen helpt wanneer een nieuw primitief algoritme beschikbaar komt. De vloot heeft nog steeds voldoende capaciteit, bibliotheken, trust anchors, monitoring en een herstelproces nodig om veilig over te stappen. Behandel wendbaarheid als **aangetoonde mogelijkheid om een nieuw goedgekeurd profiel te testen, uit te rollen, te meten en terug te draaien**. Behoud oude algoritmen alleen waar beleid dit toestaat en documenteer de uitfasering van uitzonderingen. Een feature flag zonder implementatiebewijs is een zwak signaal van gereedheid. [NIST-routekaart voor de overgang](https://csrc.nist.gov/pubs/ir/8547/final) · [NSA-hub voor PQC-bronnen](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Concentratie vergroot de urgentie zonder een overhaaste vervanging te vereisen.** Hybride sleuteluitwisseling helpt blootstelling aan een onverwachte zwakte te beperken. Onafhankelijke wiskundige benaderingen, zoals hashgebaseerde handtekeningen, geven verdedigers meer opties waar beleid en productbeperkingen dit toestaan. Meerdere vertrouwensafhankelijkheden tegelijk wijzigen vergroot het risico op storingen. Migreer per gevalideerd netwerkpad en verificatieketen en houd voor elke uitzondering iemand verantwoordelijk. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Bank Encryption is Not Broken! - Computerphile" enable="true" >}}

## Een implementatieplan met meetbare controles

### 1. Inventariseer cryptografische beslissingen

Leg **elk ondersteund eindpunt, elke client, elk protocol, elke cryptografische bibliotheek, certificaatketen, ondertekenaar, sleutelopslag, modulegrens en gegevenslevensduur** vast. Neem ook taken buiten interactief verkeer mee, zoals batch-exports, serviceaccounts, offline back-ups, apparaatregistratie en noodherstel. Bepaal wie beslist welk cryptografisch profiel elk pad gebruikt. Verzamel eerst een nulmeting voordat je standaardinstellingen wijzigt. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15, inventarisatie- en migratierichtlijnen](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Test hybride vertrouwelijkheid op een gecontroleerd pad

Kies één dienst met **langdurig gevoelige verkeersgegevens en eindpunten die je beheert**. Observeer of een representatieve client en server de verwachte groep onderhandelen en controleer daarna elke TLS-verbinding. Voeg een verouderde client, een beperkte verbinding en een tussenliggende component toe aan dezelfde test. Registreer de groep, slagingspercentage, p95-handshaketijd, fouten en herstelgedrag. Noteer wat je hebt gemeten en met welke softwareversies. Test de goedgekeurde configuratie afzonderlijk wanneer dit vereist is. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Test vertrouwen en ondertekening afzonderlijk

Noteer de **ondertekenaars en verifiers** voor certificaten, software, firmware, boot, pakketbronnen en intern ondertekende dossiers. Test nieuwe handtekeningen in een stagingomgeving met elke beoogde verifier, inclusief oudere hardware en offlinehersteltools. Stel een overgangsplan op voor sleutels, trust anchors en historische ondertekende objecten. Volg voor stateful hashgebaseerde handtekeningen de toepasselijke vereisten voor statusbeheer of gebruik een goedgekeurd alternatief dat past bij de workflow. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Stel een uitstapplan op voor software zonder ondersteuning

Houd voor elke afhankelijkheid zonder ondersteuning **de eigenaar, mijlpaal van de leverancier, beleidsimpact, getroffen gegevens en vervangingsdatum** bij. Geef elke uitzondering een vervaldatum en een meetbare reden voor afsluiting. Een hardgecodeerde cryptografische grens in een product dat nog jaren in gebruik blijft, is een inkoopprioriteit.

| Migratiecontrole | Bruikbaar bewijs |
|---|---|
| **Interoperabiliteit** | Testresultaten met de geselecteerde groep of handtekening voor elk vereist paar peers |
| **Prestaties** | Voor-en-na-metingen van verbindingssucces, p95-latentie, nieuwe pogingen, CPU-belasting en relevant transportgedrag |
| **Naleving** | Exact actief certificaat, beveiligingsbeleid, dienst, besturingsomgeving en resultaat van de controle op de goedgekeurde modus |
| **Continuïteit van vertrouwen** | Geverifieerde registratie, verlenging, intrekking, firmwareherstel en terugrolgedrag |
| **Oudere uitzonderingen** | Benoemde eigenaar, toegestane terugvalconfiguratie, reikwijdte en uitfaseringsdatum |

**Volgende stap:** Kies het netwerkpad dat je langst vertrouwelijke gegevens vervoert. Zoek de actieve sleuteluitwisselingsgroep op elke verbinding. Als het pad klassiek blijft, bepaal dan of de eerste blokkade een peer, productinstelling, protocol of validatievereiste is. Plan de migratie van ondertekening en trust anchors parallel. Beide plannen hebben bewijs nodig van het actieve systeem voordat je ze afsluit.

Lees voor achtergrond over het hardware- en rekenmodel het [overzicht van kwantumcomputers en cyberbeveiliging](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Bronnen

### NIST-standaarden, validatie en migratiebeleid

- [FIPS 203, ML-KEM-sleutelinkapseling](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, ML-DSA-digitale handtekeningen](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, SLH-DSA-digitale handtekeningen](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, security requirements for cryptographic modules](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, recommendations for key-encapsulation mechanisms](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Final NIST IR 8547, transition to post-quantum cryptography standards](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CMVP validated module search](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, securing the nation against advanced cryptographic attacks](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, execution of the migration to post-quantum cryptography](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Internetstandaarden

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, hybrid key exchange in TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, post-quantum and traditional hybrid TLS groups](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, ML-KEM and traditional hybrid SSH key exchange](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA voor X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA voor X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM voor X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Kwantumhardware en cryptanalyse

- [Shor's polynomial-time quantum algorithms for factoring and discrete logarithms](https://arxiv.org/abs/quant-ph/9508027)
- [Gidney's estimate for factoring RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo en collega’s, schattingen van de middelen voor RSA-2048 met cat-qubits](https://arxiv.org/abs/2610.37839v2)
- [Brown en collega’s, realtime foutdecodering op een kwantumprocessor](https://arxiv.org/abs/2612.02257)
- [Li en collega’s, AI-ondersteunde compilatie van RSA-2048-factorisatie](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Verder kijken

- [Did AI Just Crack Encryption?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Tech giants, NSA issue URGENT encryption warning: 'DO NOT IGNORE THIS'](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [The NSA Just Issued an Urgent Warning About Encryption…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Bank Encryption is Not Broken! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
