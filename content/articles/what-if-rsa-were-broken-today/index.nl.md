---
title: "Wat als RSA vandaag werd gebroken?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Bekijk welke gegevens een praktische RSA-kraak blootlegt, welke TLS-sessies vertrouwelijk blijven en hoe u certificaten, tokens en ondertekeningssystemen herstelt."
genre: ["Cryptografie", "Incidentrespons"]
tags: ["RSA", "compromittering van cryptografische sleutels", "TLS", "forward secrecy", "PKI", "codeondertekening", "crypto-agility"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Een gebarsten keramisch onderdeel op een donkere printplaat met blauwe en amberkleurige sporen."
coverCaption: ""
---

Als iemand een betrouwbare, betaalbare manier zou demonstreren om RSA-privésleutels uit gewone openbare sleutels terug te halen, zouden twee zaken onmiddellijk aandacht nodig hebben. **Opgenomen gegevens die met RSA-sleuteltransport zijn beschermd, zouden leesbaar kunnen worden. Systemen die op RSA-handtekeningen vertrouwen, zouden vervalste identiteiten, tokens of updates kunnen accepteren.** Eerdere TLS-sessies met tijdelijke Diffie-Hellman zouden vertrouwelijk blijven tegen alleen RSA-sleutelherstel, ervan uitgaande dat de uitwisseling veilig blijft en de sessiegeheimen privé zijn gebleven. [RFC 10015, verouderd TLS-sleuteltransport](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Dit is een hypothetisch incident. In de beoordeling van 3 december 2026 vond het Duitse BSI op basis van de beschikbare informatie geen onmiddellijke, wijdverspreide bedreiging voor normaal ingezette cryptografie. De reactie hieronder gaat uit van een onafhankelijk geverifieerde methode om RSA-privésleutels te herstellen tegen kosten die relevant zijn voor de getroffen systemen. Lees voor achtergrond over hoe een quantumcomputer dit punt zou kunnen bereiken de [migratiegids voor post-kwantumcryptografie](/articles/post-quantum-cryptography-rsa-migration/). [Beoordeling van het BSI van december 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## Wat geldt als een RSA-kraak?

De eerste beslissing is **welke sleutels en bewerkingen door het resultaat worden aangetast**. Een openbare RSA-sleutel bevat de modulus. Wie een correct gegenereerde modulus tegen praktische kosten kan ontbinden, kan de mogelijkheid van de privésleutel reconstrueren. Dat raakt zowel RSA-versleuteling als RSA-handtekeningen voor de betreffende sleutelgroottes. Een fout in de verwerking van één versleutelingsmodus door een bibliotheek heeft een beperktere reikwijdte. Het lekken van één privésleutel wijst op de systemen die dezelfde sleutel delen en op het vertrouwen dat die sleutel delegeert. [RFC 8017, RSA-versleuteling en -handtekeningen](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 deel 1, gecompromitteerde sleutels](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Gerapporteerd resultaat | Wat u moet vaststellen voordat u handelt | Eerste reactie |
|---|---|---|
| Eén privésleutel is blootgesteld | Waar dezelfde sleutel en het bijbehorende vertrouwen opnieuw worden gebruikt | Vervang de sleutel en verwijder het getroffen vertrouwen |
| Fout in bibliotheek of padding | Welke versies, bewerkingen en configuraties kwetsbaar zijn | Patch, schakel de getroffen modus uit en beoordeel sleutelblootstelling |
| Praktisch herstel van RSA-privésleutels | Welke sleutelgroottes en gewone sleutelverdelingen zijn getroffen, tegen welke kosten per sleutel | Plan om getroffen RSA-afhankelijkheden in producten te verwijderen |

Een uur per sleutel blijft relevant voor een certificaatautoriteit, een tokenuitgever of een updatesigner. Eén vertrouwde sleutel kan duizenden systemen omvatten. Dezelfde kosten hebben een ander effect op onafhankelijk gegenereerde sleutels die over niet-gerelateerde diensten zijn verdeeld. Vraag naar de **benodigde middelen per sleutel, het foutpercentage en bewijs van onafhankelijke reproductie** voordat u één demonstratie als maatstaf voor grootschalige blootstelling behandelt. Het wijzigen van de padding of hash laat een teruggehaalde RSA-privésleutel gecompromitteerd. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST-richtlijnen voor sleutelbeheer](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Welk eerder verkeer zou leesbaar worden?

### RSA-sleuteltransport in oudere TLS

Bij legacy TLS met een `TLS_RSA_*`-sleuteluitwisseling versleutelt de client het premaster secret met de openbare RSA-sleutel van de server. Als iemand de volledige handshake en het versleutelde verkeer heeft opgenomen, zou later herstel van de RSA-privésleutel het materiaal blootleggen waarmee de verkeerssleutels zijn afgeleid. Het gegevenscijfer kan AES-256 zijn geweest. De zwakte zit in de manier waarop de sessie de AES-sleutel verkreeg. **Het vandaag vervangen van het servercertificaat laat eerdere opnamen blootgesteld.** RFC 10015 ontmoedigt RSA-sleuteltransport in TLS 1.2 en DTLS 1.2. [RFC 10015, RSA-sleuteltransport](https://www.rfc-editor.org/rfc/rfc10015.html)

### Tijdelijke Diffie-Hellman met RSA-authenticatie

Bij een TLS 1.2-verbinding met `ECDHE_RSA` stelt tijdelijke elliptische-curve-Diffie-Hellman het gedeelde geheim vast en authenticeert RSA de uitwisseling. TLS 1.3 ondersteunt ook RSA-handtekeningen voor authenticatie, terwijl de volledige openbare-sleutelhandshakes afzonderlijke sleuteluitwisseling gebruiken. Alleen herstel van de RSA-ondertekeningssleutel zou het tijdelijke geheim niet uit de opname halen. **Toekomstige verbindingen lopen impersonatierisico als clients de gecompromitteerde authenticatie blijven vertrouwen.** Een aanvaller heeft ook een manier nodig om zich bij die clients als eindpunt voor te doen. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, authenticatie en forward secrecy](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Twee TLS-routes. RSA-sleuteltransport maakt opgenomen verkeer leesbaar na herstel van de serversleutel. Tijdelijke Diffie-Hellman beschermt eerder verkeer tegen alleen RSA-sleutelherstel, terwijl toekomstige met RSA geauthenticeerde sessies risico lopen op impersonatie." caption="Vergelijk sleuteluitwisseling en authenticatie voor elke opgenomen verbinding." >}}

Dit onderscheid geldt voor een **uitsluitend RSA-kraak**. Een quantumcomputer die Shors algoritme op voldoende schaal uitvoert, bedreigt ook de discrete logaritmen achter traditionele Diffie-Hellman en elliptische krommen. Beoordeel hervatte sessies en vroege data apart van volledige handshakes, want hun sleuteluitwisseling heeft andere eigenschappen. Een sessie met hybride ML-KEM-sleuteluitwisseling heeft een andere vertrouwelijkheidsafhankelijkheid, terwijl de certificaatketen en handtekeningen van de handshake afzonderlijk beoordeeld moeten worden. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, hervatten en vroege data](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, hybride TLS-groepen](https://www.rfc-editor.org/rfc/rfc10024.html)

### Versleutelde e-mail, back-ups en exports

Opgeslagen gegevens kennen dezelfde scheiding. Een versleuteld archief bevat vaak AES-cijfertekst naast een kopie van de gegevenssleutel die voor elke ontvanger is verpakt. **Een teruggehaalde RSA-ontvangersleutel zou elk toegankelijk ouder exemplaar dat voor die sleutel is verpakt in gevaar brengen.** Controleer het envelop- of sleutelbeheerrecord op het daadwerkelijke inpakalgoritme. S/MIME en CMS ondersteunen meerdere mechanismen. De bestandsindeling alleen bewijst dus geen blootstelling. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM in CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Als een derde partij de oude ingepakte sleutel en cijfertekst al bezit, laat het opnieuw inpakken van uw eigen kopie de kopie van die partij beschikbaar voor ontsleuteling. Gebruik voor gegevens die u beheert nieuwe gegevenssleutels met een ondersteund inpakmechanisme en versleutel opnieuw als bestaande gegevenssleutels blootgesteld kunnen zijn. Pas uw bewaartermijnen toe op archieven, onveranderlijke back-ups en bewaard incidentbewijs. [NIST SP 800-57 deel 1, sleutelherstel en compromittering](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Welke identiteiten zijn niet langer betrouwbaar?

### Websites en certificaatautoriteiten

Begin met het **volledige certificaatpad**. Een RSA-leafsleutel authenticeert een specifieke site of reeks namen. Een gecompromitteerde CA-sleutel heeft een groter effect omdat clients certificaten vertrouwen die onder de bevoegdheid van de CA zijn uitgegeven, binnen de toepasselijke naam- en beleidsbeperkingen. Een leafcertificaat met een openbare elliptische-curvesleutel kan nog steeds afhankelijk zijn van een RSA-intermediate of trust anchor. Controleer elke uitgeversleutel en de handtekening van de handshake die de client accepteert. [RFC 5280, validatie van certificaatpaden](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, certificaatauthenticatie](https://www.rfc-editor.org/rfc/rfc9846.html)

Voor één gecompromitteerde leaf zijn doorgaans een nieuwe sleutel, intrekking en heruitgifte nodig. **Een algoritmebrede kraak vereist ook gecoördineerde wijzigingen in wat clients en truststores accepteren.** Een nieuw certificaat met getroffen RSA herintroduceert de afhankelijkheid. Als de gecompromitteerde CA vertrouwd blijft, zorgt alleen het vervangen van een legitiem websitecertificaat er niet voor dat clients geen ander geldig certificaat van die CA accepteren. Coördineer acties voor CA en truststores, test het vervangingspad vanaf de echte clientvloot en houd rekening met systemen met vastgepinde sleutels. [TLS Baseline Requirements van het CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Een client vertrouwt een RSA-root en een RSA-intermediate. De intermediate ondertekent een ECDSA-leafcertificaat, zodat de verbinding op het niveau van de uitgever van RSA afhankelijk blijft." caption="Het openbare-sleutelalgoritme van de leaf is één afhankelijkheid. Controleer ook de uitgeversleutels en de trust anchor." >}}

### API-tokens en beheerderstoegang

Een API die `RS256` accepteert, vertrouwt RSA-handtekeningen over tokenclaims. Als de privésleutel van de uitgever terug te halen is, kan een vervalst token de handtekeningcontrole doorstaan bij diensten die de bijbehorende openbare sleutel nog vertrouwen. **Een korte geldigheidsduur beperkt hoe lang een gestolen token bruikbaar is.** Een teruggehaalde sleutel kan nog steeds handtekeningen voor nieuwe tokens maken zolang diensten die accepteren. Breng elke dienst in kaart die de uitgever accepteert, stop waar nodig met het accepteren van de getroffen ondertekeningssleutel en het algoritme, en controleer sleutels die API-gateways en applicaties hebben gecachet. [RFC 7518, JOSE-algoritmen](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, aanbevolen werkwijzen voor JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH scheidt host- en gebruikersauthenticatie ook van de transportsleuteluitwisseling. `rsa-sha2-256` en `rsa-sha2-512` gebruiken RSA-sleutels met sterkere hashfuncties dan het oude handtekeningschema `ssh-rsa`. Herstel van een RSA-sleutel tast die handtekeningen ook aan. Controleer vertrouwde serverhostsleutels, gebruikerssleutels en SSH-certificaatautoriteiten voordat u een omgeving veilig verklaart. Bied clients een geverifieerde manier om vervangende hostsleutels te leren. [RFC 8332, RSA-handtekeningen in SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, SSH-sleuteluitwisseling](https://www.rfc-editor.org/rfc/rfc9142.html)

### Software, firmware en langdurige handtekeningen

Software-updates zijn afhankelijk van de sleutels die clients herkennen. Als een apparaat een getroffen RSA-ondertekeningsroot vertrouwt, verandert een nieuwe signer op de buildserver de volgende release, maar blijft het verificatiebeleid op het apparaat hetzelfde. Plan **hoe geïnstalleerde verifiers een nieuwe trust anchor ontvangen en oude handtekeningen afwijzen** voordat u op de vervanging vertrouwt. Als elke toegestane sleutel voor de vertrouwensovergang gecompromitteerd is, is herstel mogelijk afhankelijk van een onafhankelijk distributie- of provisioneringskanaal. [Specificatie van The Update Framework, rootsleutels en herstel](https://theupdateframework.github.io/specification/latest/)

Bewaar voor een oudere release bekende goede artefacten, hashes, ondertekende metadata en onafhankelijke registraties. Een tijdstempel helpt alleen als de eigen vertrouwensketen en het tijdsbewijs betrouwbaar blijven. Controleer de herkomst van de tijdstempel en welk validatiebeleid voor historische handtekeningen geldt. [RFC 3161, tijdstempelprotocol](https://www.rfc-editor.org/rfc/rfc3161.html) · [NIST-richtlijnen voor sleutelbeheer](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Wat moeten incidentresponders als eerste doen?

### 1. Bevestig de reikwijdte en bewaar bewijs

Behandel het eerste bericht als een incidentaanwijzing. Zoek de getroffen bewerking, sleutelgrootte, vereiste middelen, demonstratie en onafhankelijke beoordeling. Houd apart bij wat de organisatie heeft bevestigd en wat nog openstaat. Bewaar **handshakegegevens, certificaatketens, ondertekeningssleutel-ID's, versies van truststores, bekende goede artefacten en relevante logs**. Bewaar beperkt toegankelijk bewijs volgens uw incidentbeleid. Historisch bewijs helpt vertrouwelijkheidsblootstelling te beoordelen. Huidige configuraties laten impersonatierisico zien. [NIST SP 800-61 Rev. 3, incidentrespons](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Rangschik werk op basis van vertrouwen en vertrouwelijkheidsblootstelling

| Afhankelijkheid | Te verzamelen bewijs | Eerste inperking |
|---|---|---|
| RSA-CA of ondertekeningsbevoegdheid | Vertrouwd pad, verifiers en gedelegeerde sleutels | Coördineer intrekking of wantrouwen en stel een geverifieerde vervanging in |
| RSA-tokenondertekenaar | Uitgever- en verifiersleutel-ID's, geaccepteerde algoritmen, sleutelverdeling | Stop met accepteren van de getroffen signer en herstel een geverifieerd ondertekeningspad |
| Legacy RSA-TLS-sleuteltransport | Onderhandelde sessies per netwerkverbinding en getroffen historische sleutel-ID's | Verwijder RSA-sleuteltransport en beoordeel blootstelling van bewaard verkeer |
| Met RSA verpakte gegevenssleutel | Kopieën van cijfertekst, ontvangerssleutels en bewaartermijn | Bescherm toegankelijke kopieën en roteer blootgesteld versleutelingsmateriaal |
| Firmware- of pakketondertekening | Vertrouwensankers van apparaten, updatebeleid en herstelmechanisme | Verifieer een veilige vertrouwensovergang voordat u het getroffen updatepad hervat |

Prioriteiten hangen af van **welk vertrouwen de meeste systemen bereikt en welk verlies van vertrouwelijkheid het moeilijkst omkeerbaar is**. Een identiteitsprovider met een hybride TLS-uitwisseling moet de tokenondertekeningssleutels nog steeds beoordelen. Geef een oude gateway vroeg aandacht als de vervoerde gegevens jarenlang gevoelig blijven. Noteer de eigenaar en het bewijs dat nodig is om elke actie af te sluiten. [NIST SP 800-57 deel 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST-richtlijnen voor crypto-agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Vervang vertrouwen en test het resultaat via echte verbindingen

Kies vervangingen op basis van de bevestigde fout. Als een klassiek resultaat RSA raakt en onafhankelijke analyse elliptische-curveschema's ondersteunt, biedt een bestaande elliptische-curvemogelijkheid mogelijk tijdelijke inperking voor een applicatie met compatibele peers. Als de bedreiging ook discrete logaritmen raakt, plan dan post-kwantumsleuteluitwisseling en authenticatie voor elk protocol. **ML-KEM en ML-DSA hebben verschillende functies.** Bevestig ondersteunde groepen, certificaatketen, goedgekeurde cryptografische module en dienst waar vereist, en herstelpad voordat u een vervanging afdwingt. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Test zowel succes als falen. Controleer of de vervanging werkt met verwachte clients, oude sleutels falen, rotatie gecachete verifiers bereikt en niet-ondersteunde clients een beheerste fout ontvangen. Test het browser-naar-edge-pad en het edge-naar-origin-pad apart. Noteer na de wijziging het geconfigureerde beleid samen met het algoritme dat elke geteste client of dienst heeft onderhandeld of geaccepteerd. [NIST-richtlijnen voor crypto-agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Een uitgewerkt incidentscenario

Een bedrijf ontdekt drie RSA-afhankelijkheden in zijn uitkeringsdienst. De website voor klanten heeft een TLS 1.3 RSA-certificaat en gebruikte tijdelijke ECDHE in de volledige sessies onder beoordeling. Een oudere gateway accepteerde statisch RSA-transport voor een partnerfeed. De API-gateways van hetzelfde bedrijf accepteren tokens van een RSA-uitgever. Ga ervan uit dat praktisch herstel van een RSA-sleutel alleen is bevestigd en er geen sessiegeheimen zijn gelekt.

1. **Identiteitsresponders** vervangen de tokenondertekenaar en verwijderen de oude sleutel bij elke verifier. In een gecontroleerde omgeving testen ze de afwijzing met een intern testtoken dat met de ingetrokken sleutel is ondertekend.
2. **Webresponders** vervangen het getroffen certificaatvertrouwen en controleren de resulterende ketens en handshake-algoritmen op ondersteunde clients. De opgenomen ECDHE-sessies vallen buiten de beoordeling van historisch ontsleutelen bij alleen RSA-herstel.
3. **Dataresponders** brengen de perioden en sleutels van de legacy-partnerfeed in kaart. Ze schakelen de oude uitwisseling uit en beoordelen welke eerder opgenomen overdrachten gevoelige gegevens blootleggen.

Alle drie de afhankelijkheden gebruiken RSA, maar het bewijs om ze af te sluiten verschilt. Het ene team controleert **afwijzing van uitgeversleutels**, een ander controleert het **actieve authenticatiepad** en het derde legt **historische blootstelling** vast. Houd die conclusies gescheiden in het incidentrecord. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Wat dit voor u betekent

Als u een getroffen dienst gebruikt, volg dan het geverifieerde advies en pas browser-, besturingssysteem- en applicatie-updates toe via vertrouwde distributiekanalen. Als de dienst bevestigt dat inloggegevens zijn blootgesteld, wijzig dan de getroffen gegevens via het geverifieerde herstelproces. Als berichten over een urgente beveiligingsupdate elkaar tegenspreken, bereik de leverancier of dienst dan via een bekende route voordat u handelt.

Als u een dienst beheert, kies dan één kritieke transactie en schrijf **elke sleutel op die geheimhouding vastlegt, de verbinding authenticeert, de identiteit ondertekent of een software-update verifieert**. Noteer wie elke verifier beheert en hoe die een vervanging ontvangt. Test de wijziging terwijl u een vertrouwd updatepad hebt. De nuttigste voorbereiding is bewijs dat uw systeem het nieuwe vertrouwen accepteert en het oude afwijst. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST-richtlijnen voor crypto-agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Bronnen

- [RFC 8017, RSA-cryptografiespecificaties](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, uitfasering van verouderde TLS 1.2- en DTLS 1.2-sleuteluitwisselingen](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, internetprofiel voor X.509-certificaten en CRL's](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 deel 1 Rev. 5, sleutelbeheer](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, aanbevelingen voor incidentrespons](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, richtlijnen voor de post-kwantumovergang](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, aandachtspunten voor crypto-agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
