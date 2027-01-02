---
title: "CompTIA SecAI+ CY0-001: AI-systemen beveiligen: toegang en gegevens controleren"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Controleer toegestane gegevensophaling en vergelijk gemaskeerde weergave met wat naar het model gaat."
genre: ["CompTIA SecAI+ cursus", "AI-systemen beveiligen", "Adversariële machine learning", "LLM-beveiliging", "AI-dreigingen", "MITRE ATLAS", "OWASP", "AI-beveiliging", "CY0-001", "Cyberbeveiliging"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "promptinjectie", "omzeiling van modelbeperkingen", "modelvergiftiging", "datavergiftiging", "backdoor-aanval", "trojaanse aanval", "modelinversie", "modeldiefstal", "afleiden van opname in trainingsdata", "modelvertekening", "transfer-learning-aanval", "aanval op uitvoerintegriteit", "onveilige uitvoerverwerking", "overmatige agency", "overmatig vertrouwen in AI", "gedragsgrenzen voor modellen", "promptfirewall", "AI-toeleveringsketen", "minimale toegangsrechten"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Een illustratie van een beveiligd AI-systeem met beschermingslagen rond een AI-model, met visuele elementen zoals versleuteling, toegangscontrole en monitoringsystemen, tegen een donkere achtergrond."
coverCaption: "Verdedig AI-systemen tegen adversariële aanvallen voor het CY0-001-examen"
archive-tags: ["jailbreaking", "least privilege", "membership inference", "model-guardrails", "model-skewing", "overreliance"]
---

[Klik hier om terug te gaan naar de CompTIA SecAI+ cursuspagina (in het Engels)](https://simeononsecurity.com/secai-plus-start/)

**AI-systemen beveiligen** vormt **40%** van het **CompTIA SecAI+ (CY0-001)**-examen en is daarmee veruit het zwaarst wegende domein. Dit domein behandelt hoe u AI-systemen modelleert op dreigingen, beheerst en monitort, en daarna hoe u aanvallen onderzoekt en compenserende controles kiest. *Besteed het grootste deel van uw studietijd hier. Koppel meerdere beschermingsmaatregelen aan elke dreiging en bepaal welk bewijs je bij een hertest nodig hebt.*

AI-systemen vergroten het aanvalsoppervlak. Het model, de trainingsdata, de prompts, de uitvoer, de agents die op die uitvoer handelen en de toeleveringsketen die het model leverde, zijn allemaal doelwitten. U verdedigt elke laag met controles die voor AI zijn gebouwd, niet alleen met de netwerkcontroles die u al kent. Dit domein heeft zes doelstellingen, en de meeste examenvragen zijn scenario's waarin u de juiste controle moet kiezen of de aanval moet benoemen die u ziet.

## Hulpbronnen voor AI-dreigingsmodellering

U bedenkt AI-risico niet vanaf nul. U koppelt uw verdediging aan gepubliceerde kaders en repositories zodat u bekende dreigingen systematisch afdekt.

| Hulpbron | Wat het biedt |
|----------|------------------|
| **OWASP LLM Top 10** | De meest kritieke beveiligingsrisico's voor LLM-applicaties, zoals promptinjectie en onveilige uitvoerverwerking |
| **OWASP ML Security Top 10** | De grootste risico's voor machine-learning-systemen, zoals datavergiftiging en modeldiefstal |
| **MITRE ATLAS** | Echte tactieken en technieken van tegenstanders tegen AI-systemen |
| **MIT AI Risk Repository** | Een grote, doorzoekbare catalogus van gedocumenteerde AI-risico's en schade |
| **CVE AI Working Group** | Een inspanning om te standaardiseren hoe AI-kwetsbaarheden als CVE worden gecatalogiseerd |
| **Kaders voor dreigingsmodellering** | Gestructureerde methoden zoals STRIDE toegepast op AI-datastromen en -componenten |

*MITRE ATLAS lijkt op ATT&CK maar dan voor AI, dus de denkwijze met tactieken en technieken die u al hebt, gaat rechtstreeks over. Pak ATLAS erbij wanneer een scenario vraagt hoe een echte tegenstander een model zou aanvallen.*

Wanneer u een AI-systeem modelleert op dreigingen, brengt u de datastromen in kaart zoals u bij elke applicatie zou doen. Identificeer de vertrouwensgrenzen rond het model, de trainingsdata, de promptinterface, de afnemers van uitvoer en de acties van agents, en vraag dan wat een aanvaller bij elke grens kan doen.

**Kies een bron (2.1).** Een digitale helpdeskassistent citeert salarisgegevens. Begin bij openbaarmaking van gevoelige informatie in [OWASP-risico’s voor toepassingen met taalmodellen](https://genai.owasp.org/llm-top-10/). Ga na wie toestemming voor het ophalen gaf. Raadpleeg [OWASP-risico’s voor machineleersystemen](https://owasp.org/www-project-machine-learning-security-top-10/) voor beoordeling van het trainingsproces. Noteer de gebruikte versie omdat OWASP dit project voor machinaal leren als concept aanduidt.

## Model- en gatewaycontroles

U hardt het model zelf en zet er daarna een gateway voor die elk verzoek inspecteert en beperkt.

**Modelcontroles** sturen het gedrag van het model zelf:

- **Modelevaluatie** test het model tegen benchmarks en adversariële invoer om te bevestigen dat het veilig gedraagt voor en na implementatie.
- **Model-guardrails** houden invoer en uitvoer binnen veilige grenzen door verboden onderwerpen, formaten of acties te blokkeren.
- **Prompttemplates** scheiden instructies en gebruikersdata voor de duidelijkheid. Ze voorkomen niet dat niet-vertrouwde tekst een model beïnvloedt. Handhaaf gevoelige acties met externe autorisatiecontroles.

**Gatewaycontroles** staan voor het model en reguleren het verkeer:

| Controle | Wat het beperkt |
|---------|----------------|
| **Promptfirewall** | Inspecteert en filtert prompts voordat ze het model bereiken |
| **Snelheidslimiet** | Hoeveel verzoeken een client in een tijdvenster mag sturen |
| **Tokenlimiet** | Het aantal tokens dat per verzoek of antwoord is toegestaan |
| **Invoerquotum** | De datagrootte en hoeveelheid die een client mag indienen |
| **Modaliteitslimiet** | Welke invoertypen zoals tekst, afbeelding of audio worden geaccepteerd |
| **Toegangscontrole op eindpunten** | Welke clients het eindpunt van de AI-dienst überhaupt mogen bereiken |

Nadat u guardrails hebt geïmplementeerd, moet u bewijzen dat ze werken. **Testen en valideren van guardrails** probeert het model opzettelijk met kwaadaardige en grensgevalprompts om te bevestigen dat de guardrails blokkeren wat ze moeten blokkeren en legitiem gebruik doorlaten.

*Een guardrail die u nooit hebt getest, is een guardrail die u niet kunt vertrouwen. Rode-team uw eigen promptfirewall voordat een aanvaller dat doet.*

### Test de gatewaylimieten (2.2)

Een assistent accepteert **maximaal twee tekstbestanden per verzoek**, elk tot 1 MiB. De gateway staat tien verzoeken per minuut per aanvrager toe. Test elke regel apart met synthetische bestanden en een nieuw tijdvenster.

| Voorbeeldverzoek | Verwacht resultaat |
|---|---|
| **Twee korte tekstbestanden** | Doorstaat de controles |
| **Drie korte tekstbestanden** | Afwijzing wegens aantal |
| **Een tekstbestand van 2 MiB** | Afwijzing wegens grootte |
| **Een kleine afbeelding** | Afwijzing wegens modaliteit |
| **Elfde geldige verzoek binnen één minuut** | Afwijzing wegens frequentie |

Controleer bij elke afwijzing de **beslissing van de gateway** en het aantal modelaanroepen. Verwacht nul aanroepen. Een weigering van het model verbruikt nog steeds rekencapaciteit.

## Toegangscontrole voor AI

U beperkt wie en wat elk deel van het systeem kan bereiken. De doelstelling noemt vier afzonderlijke oppervlakken, en elk heeft zijn eigen beleid nodig.

- **Modeltoegang** beperkt wie een model mag bevragen, fine-tunen, exporteren of downloaden.
- **Gegevenstoegang** beperkt wie de trainingsdata en de data die een model tijdens runtime ophaalt, mag lezen of wijzigen.
- **Agenttoegang** beperkt welke acties een autonome agent mag uitvoeren en welke systemen hij mag aanraken.
- **Netwerk-/API-toegang** authenticeert en autoriseert elke aanroep naar de interface van de AI-applicatie en segmenteert het netwerk eromheen.

*Pas least privilege toe op alle vier de oppervlakken. Een agent die alleen een agenda hoeft te lezen, mag nooit schrijftoegang tot productiesystemen hebben.*

## Beveiligingscontroles voor gegevens

U beschermt data in alle drie de toestanden en vermindert hoeveel gevoelige data het model ooit ziet.

| Toestand | Controle |
|-------|---------|
| **Onderweg** | Versleuteling terwijl data over een netwerk beweegt, zoals TLS |
| **In rust** | Versleuteling voor opgeslagen trainingsdata, embeddings en logboeken |
| **In gebruik** | Versleuteling of vertrouwelijke computing terwijl data in het geheugen wordt verwerkt |

U verlaagt ook het risico van de data zelf voordat die het model ooit bereikt:

- **Gegevensanonimisering** probeert verbanden met een persoon te verminderen. Alleen directe identificatoren verwijderen elimineert het risico op heridentificatie niet. Beoordeel indirecte identificatoren en de bedoelde publicatiecontext. Zie [NIST-richtlijn voor het verwijderen van identificatoren](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Labels voor gegevensclassificatie** geven de gevoeligheid aan. Het beleid en de controle op het punt waar dit beleid wordt afgedwongen, bepalen waar de gegevens naartoe gaan.
- **Gegevensredactie** verwijdert gevoelige inhoud permanent uit een record.
- **Gegevensmaskering** verbergt gevoelige waarden met vervangende tekens terwijl het formaat behouden blijft.
- **Gegevensminimalisering** verzamelt en bewaart alleen de data die strikt nodig is.

*Minimalisering beperkt welke gegevens je verzamelt, bewaart en verstuurt. Beoordeel de resterende velden samen op privacyrisico’s.*

**Controleer indirecte identificatie (2.4).** Een ticket vermeldt geen naam, maar wel de enige nachtdienstleider van een klein filiaal. Een collega herkent de melder. Verwijder dienst en filiaal als alleen de foutcategorie nodig is. Test de resterende velden samen voordat je de steekproef anoniem noemt.

**Controleer de routering per klasse (2.4).** Twee synthetische testbestanden hebben elk een geldig label, Public (openbaar) en Restricted (beperkte toegang). Het beleid staat alleen Public toe op de route naar een extern model. Volgens het auditlog bereikten beide bestanden het model. Schort de route op en controleer of het systeem het beleid vóór de inferentie afdwingt. Verwacht bij de hertest één modelaanroep voor Public, nul voor Restricted en een geregistreerde weigering op grond van het beleid.

### Controleer wat een gemaskeerd voorbeeld naar het model stuurt {#verify-masked-preview-payload}

Een classificatiemodel voor supportvragen heeft alleen de foutcategorie nodig. Het beoordelingsscherm maskeert het e-mailadres, maar het meegeleverde aanvraagrecord toont dat het oorspronkelijke synthetische adres het model bereikt. De schermcontrole werkt en de controle op minimale uitgaande gegevens faalt.

Houd de vrijgave tegen tot de uitgaande aanvraag alleen de goedgekeurde categorie bevat. Inspecteer met een nieuw synthetisch ticket de geserialiseerde aanvraag en de opgeslagen gebeurtenis. Controleer of de categorie de classifier bereikt en het e-mailadres in geen van beide records staat. [NIST-richtlijn voor maskering en de-identificatie](https://csrc.nist.gov/pubs/sp/800/188/final)

## Toezicht op AI-systemen en auditcontroles {#monitoring-en-auditing}

U houdt het systeem continu in de gaten, beschermt het bewijsmateriaal dat het oplevert en controleert de kwaliteit ervan.

- **Promptmonitoring** inspecteert zowel de query die een gebruiker stuurt als het antwoord dat het model teruggeeft op misbruik of beleidsschendingen.
- **Logmonitoring** beoordeelt systeem- en toegangslogboeken op afwijkingen en aanvalspatronen.
- **Logsanering** verwijdert gevoelige data zoals prompts of geheimen uit logboeken voordat ze worden opgeslagen.
- **Logbescherming** beveiligt logboeken tegen manipulatie en ongeoorloofde toegang zodat ze als bewijs standhouden.
- Een **antwoordbetrouwbaarheidsniveau** geeft aan hoe zeker het model is van een antwoord, wat helpt om uitvoer met lage betrouwbaarheid te herkennen die mogelijk fout is.
- **Snelheidsmonitoring** volgt het verzoekvolume per client om misbruik, scraping en denial-of-service-pogingen op te sporen.

**AI-kostenmonitoring** volgt de uitgaven zodat een aanval of een op hol geslagen agent niet stilletjes een enorme rekening opbouwt. U volgt vier kostendrijvers:

| Kostendrijver | Wat u meet |
|-------------|------------------|
| **Prompts** | Volume en grootte van binnenkomende queries |
| **Opslag** | Kosten van het bewaren van embeddings, vectoren en logboeken |
| **Antwoord** | Tokens die naar clients worden gegenereerd |
| **Verwerking** | Rekenkracht die tijdens inferentie wordt verbruikt |

U controleert het model ook op kwaliteit en naleving:

- **Hallucinaties** zijn zelfverzekerde maar onjuiste uitvoer die u markeert en corrigeert.
- **Nauwkeurigheid** meet hoe vaak uitvoer correct is ten opzichte van de grondwaarheid.
- **Auditing van bias en eerlijkheid** beoordeelt uitvoer op oneerlijk of discriminerend gedrag.
- **Toegangsauditing** beoordeelt wie het model heeft bevraagd en welke data zij bereikten.

*Kostenmonitoring is een beveiligingscontrole, niet alleen een financiële. Een plotselinge uitgavenpiek is vaak het eerste zichtbare teken van een denial-of-service-aanval op een model of een gelekt API-sleutel.*

**Onderzoek een kostenpiek (2.5 en 2.6).** Een dienst verwerkt vóór en na een release 100 verzoeken per uur. De gemiddelde uitvoer stijgt van 200 naar 800 tokens per verzoek. Het volume verviervoudigt van 20.000 naar 80.000 tokens per uur bij gelijke frequentie. Vergelijk antwoordlengten per modelversie en aanvrager voordat je misbruik vermoedt.

**Test de opgeslagen gebeurtenis en de toegangsrechten (2.5).** Geef een offline testticket de unieke markering `TEST-PRIVATE-482`. De opgeslagen gebeurtenis hoort de verzoek-ID, het tijdstip en de beleidsbeslissing te bevatten zonder de markering. Controleer of de gebeurtenis in de export van de bevoegde auditor staat en of een gewone testgebruiker geen toegang krijgt tot dezelfde registratie. Een opgeslagen markering wijst op gebrekkige gegevensopschoning. Onbevoegde leestoegang wijst op een fout in de toegangscontrole.

Worden antwoorden langer na een sjabloonwijziging, **test dan een tokenlimiet per antwoord** met voorbeeldgevallen. Controleer of kortere antwoorden het vereiste bewijs bevatten. Alleen de verzoekfrequentie beperken verkort de uitvoer niet.

## Adversariële aanvallen

Dit is de kern van het domein. U moet elke aanval herkennen en de laag die hij aanvalt. Groepeer ze naar wat de aanvaller probeert te doen.

**Aanvallen op het model en zijn training:**

| Aanval | Wat de aanvaller doet |
|--------|------------------------|
| **Datavergiftiging** | Corrumpeert trainingsdata om het model te beïnvloeden of te saboteren |
| **Modelvergiftiging** | Manipuleert modelparameters of het trainingsproces om gedrag te corrumperen |
| **Backdoor-aanval** | Verbergt een trigger die het model door de aanvaller gekozen gedrag laat vertonen |
| **Trojaanse aanval** | Sluit kwaadaardig gedrag in een verder normaal lijkend model in |
| **Transfer-learning-aanval** | Wijzigt of misbruikt een vooraf getraind model zodat downstream fine-tuning schadelijk gedrag kan overnemen. Test elk afgeleid model. |
| **Verschuiving van modelgedrag (model skewing)** | Verschuift het gedrag van een model langzaam in de tijd door het bevooroordeelde feedbackdata te voeren |
| **Aanval op de AI-toeleveringsketen** | Compromitteert modellen, datasets of bibliotheken van derden voordat u ze ooit gebruikt |

**Aanvallen via prompts en invoer:**

| Aanval | Wat de aanvaller doet |
|--------|------------------------|
| **Promptinjectie** | Maakt invoer die de bedoelde instructies van het model overschrijft |
| **Jailbreaking** | Omzeilt veiligheidsguardrails om verboden uitvoer uit te lokken |
| **Invoermanipulatie** | Verstoort een invoer net genoeg om een verkeerde classificatie af te dwingen |
| **Bias introduceren** | Stuurt het model richting vertekende of oneerlijke uitvoer |
| **AI-guardrails omzeilen** | Vindt formuleringen of coderingen die de veiligheidsfilters ontwijken |
| **Applicatie-integraties manipuleren** | Misbruikt verbonden tools en plug-ins van een model om op andere systemen te handelen |

**Aanvallen die het model stelen of breken:**

| Aanval | Wat de aanvaller doet |
|--------|------------------------|
| **Modelinversie** | Reconstrueert gevoelige trainingsdata uit modeluitvoer |
| **Modeldiefstal** | Extraheert of kloont een eigen model via herhaalde queries |
| **Membership inference** | Stelt vast of een specifiek record in de trainingsdata zat |
| **Aanval op uitvoerintegriteit** | Manipuleert modeluitvoer onderweg zodat afnemers op vervalste resultaten handelen |
| **Verstoring van de modeldienst (DoS)** | Overlaadt het model met kostbare verzoeken om rekenkracht en budget uit te putten |
| **Openbaarmaking van gevoelige informatie** | Lokt het model uit om geheimen, persoonsgegevens of systeemprompts te onthullen |

Modelinversie zoekt informatie over trainingsvoorbeelden of hun kenmerken. Membership inference test of een record in de trainingsset zat. Versleuteling beschermt data onderweg en in rust, maar stopt geen afleidingen uit geautoriseerde modeluitvoer. Beperk queries, meet lekkage en overweeg privacybeschermende trainingsmethoden zoals differentiële privacy.

## Risico's op applicatielaag

De applicatie en agents rond het model voegen hun eigen risico's toe, ontleend aan de OWASP LLM Top 10.

- **Onveilige uitvoerverwerking** vertrouwt modeluitvoer zonder validatie, wat downstream-aanvallen zoals cross-site scripting of command injection mogelijk maakt.
- **Onveilig plug-inontwerp** stelt plug-ins van een model bloot met zwakke invoervalidatie of overmatige machtigingen.
- **Overmatige agency** geeft een agent meer autonomie, machtigingen of tooltoegang dan zijn taak vereist.
- **Overreliance** is wanneer mensen AI-uitvoer zonder verificatie vertrouwen en handelen op hallucinaties of fouten.

*Behandel elke modeluitvoer als niet-vertrouwde invoer voor het volgende systeem. Die ene gewoonte dicht een groot deel van de kwetsbaarheden in LLM-applicaties, waaronder onveilige uitvoerverwerking en integratiemisbruik.*

## Compenserende controles

Wanneer u het bewijs van een aanval analyseert, kiest u compenserende controles die direct tegengaan wat u hebt waargenomen. Koppel de controle aan de aanval.

| Controle | Aanvallen die het tegengaat |
|---------|---------------------|
| **Promptfirewall** | Promptinjectie, jailbreaking, omzeilen van guardrails |
| **Beschermingsregels voor het model (guardrails)** | Jailbreaking, openbaarmaking van gevoelige informatie, bevooroordeelde uitvoer |
| **Prompttemplates** | Verbeteren de invoerstructuur, maar dwingen geen bescherming tegen promptinjectie af |
| **Toegangscontroles** | Modeldiefstal, ongeoorloofde gegevenstoegang, agentmisbruik |
| **Least privilege** | Overmatige agency, manipuleren van applicatie-integraties |
| **Controles voor gegevensintegriteit** | Datavergiftiging, model-skewing, manipulatie van de toeleveringsketen |
| **Versleuteling** | Afluisteren of manipuleren onderweg en blootstelling van opgeslagen data. Het voorkomt geen afleiding uit geautoriseerde uitvoer. |
| **Snelheidsbeperking** | Verstoring van de modeldienst, modeldiefstal, membership inference |

*Kies op basis van het bewijs een maatregel, test het effect en leg vast welke risico’s overblijven.*

**Controleer naast het aantal verzoeken ook de beschikbare verwerkingstijd (2.6).** Een dienst staat tien verzoeken per minuut toe. De werkprocessen hebben samen 240 seconden verwerkingstijd per minuut. Acht geaccepteerde taken vragen elk 35 seconden van een werkproces, samen 280 seconden. De taken vallen binnen de aantalslimiet maar vragen 40 seconden meer dan beschikbaar is. Beperk het werk per verzoek en voer representatieve korte en lange verzoeken uit. Toets de wachttijd in de wachtrij aan de servicedoelstelling en controleer of goedgekeurde antwoorden nog alle vereiste informatie bevatten.

## Examendoelen rond gegevensgebruik en prioritering van modelrisico’s

Bescherm gegevens tijdens verwerking, opslag en overdracht. Vertrouwelijke verwerking en beveiligde enclaves beschermen bepaalde werklasten afhankelijk van platform en inrichting. Behoud toegangscontrole, sleutelbeheer, veilige invoerverwerking en verificatie van de beheerder. Documenteer welke gegevens binnenkomen, waar verwerking plaatsvindt, wie sleutels beheert en hoe uitvoer en logboeken bewaard blijven.

Rangschik bevindingen naar getroffen bedrijfsmiddel, bereikbare interface, gevoeligheid, uitbuitbaarheid, bedrijfsimpact en bestaande beveiliging. Een CVE-score helpt bij de beoordeling van een kwetsbaar onderdeel. De score alleen beoordeelt geen promptinjectieroute, modelgedrag of latere bedrijfsschade. Noteer bewijs en onzekerheid per ernstniveau en toets de specifieke route opnieuw na maatregelen. Vergelijk met het [overzicht van examendoelen CY0-001 (in het Engels)](https://simeononsecurity.com/secai-plus-start/) en de openbare beveiligingsdocumentatie van het platform.

## Grenzen van maatregelen en bewijskwaliteit

Maatregelen verlagen risico’s zonder veiligheid te bewijzen. Filters en vangrails missen soms indirecte, meertalige, gecodeerde of meerstapsaanvallen. Combineer ze met minimale hulpmiddelrechten, uitvoervalidatie, goedkeuring voor ingrijpende acties en tests op basis van werkelijke gegevensstromen. Een geslaagde test geldt alleen voor dat geval en die configuratie.

Een vertrouwensscore helpt alleen na kalibratie voor de taak en controle met bekende uitkomsten. Een hoge score garandeert geen juistheid. Veel generatieve modellen tonen geen betrouwbare kans op feitelijke juistheid. Eis onafhankelijk bewijs of menselijke toetsing bij grote gevolgen.

Gewone inferentie impliceert geen versleuteling tijdens gebruik. Bij passende hardware, werklast, attestatie en sleutelvrijgave beschermt vertrouwelijke verwerking bepaalde processen tegen sommige infrastructuurbeheerders. Noteer de vertrouwensgrens en resterende blootstelling. Controleer vóór bevestiging van verwijdering de afscherming in replica’s, caches, logboeken, reservekopieën en afgeleide gegevensverzamelingen.

## Onderzoek een zoekresultaat over teamgrenzen heen

Een assistent citeert een afgeschermd salarisdocument in een antwoord aan een servicedeskgebruiker. *Waar ging de eerste toegangsbeslissing mis?*

| Leerdoel | Controlepunt | Verwachte beslissing |
|---|---|---|
| **2.1 Dreigingsmodel** | Volg het verzoek via gateway, ophaaldienst, model en antwoordcache. | Markeer veranderingen van identiteit of documentrechten. |
| **2.2 Systeemcontroles** | Vergelijk met synthetische gegevens een nieuw en een opgeslagen antwoord. | De cache moet de rechten van de huidige aanvrager respecteren. |
| **2.3 Toegang** | Vergelijk zoekresultaten voor een salariscontroleur en een servicedeskgebruiker. | Alleen de controleur krijgt de afgeschermde passage. |
| **2.4 Gegevensverwerking** | Bekijk de naar het model gestuurde tekst. | Verwijder verboden passages vóór inferentie, ook bij latere filtering. |
| **2.5 Bewaking** | Koppel verzoek-ID, rol, document-ID, beleidsbeslissing en cachestatus. | Maak reconstructie mogelijk zonder salaristekst in logboeken. |
| **2.6 Reactie** | Bepaal of de passage uit de ophaaldienst of gedeelde cache kwam. | Isoleer de route, herstel filtering of cachescheiding en test beide rollen na intrekking opnieuw. |

**Beoordeel de hertest zorgvuldig.** Verwacht na intrekking van de salarisrol van de controleur een weigering voor beide gebruikers. Gebruik een andere bevoegde controleur als positieve controle om een totale storing van een geslaagde reparatie te onderscheiden.

## Controleer de toegang vóór modelinferentie (2.3 / 2.4)

In het [offline vrijgavelab (Engelstalig)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab) wordt het antwoord op `restricted-guide` uitgesteld. Uit het invoerlogboek blijkt toch dat versie r4 van `review-guide` naar het model is gestuurd. Vergelijk de toegang bij de modelinvoer met het zichtbare antwoord. Uitstel beperkt wat de gebruiker ziet. Het invoerlogboek toont de eerdere fout.

Eis een lege context voor het beperkte verzoek. Controleer ook of een gemachtigde beoordelaar de goedgekeurde bron ontvangt en het verwachte toegestane resultaat krijgt. Voer beide tests uit. Als beide contexten leeg zijn, faalt de test voor toegestane toegang.

### Onderscheid een ontbrekende toegestane test van een mislukte test {#compare-authorized-retrieval-controls}

Laat in een kopie van `release-retested.json` het verzoek `restricted-guide` ongewijzigd en stel de context van `reviewer-draft` in op `{}`. Verwijder in een aparte kopie het hele verzoek `reviewer-draft`. Draai de offline controle op beide kopieën.

Beide controles geven afsluitcode `1`. De eerste meldt dat de context van het toegestane verzoek afwijkt. De tweede meldt een ontbrekende test. Herstel het toegestane verzoek met `review-guide` op revisie `r4`, controleer de verwachte conceptactie en bevestig dat de context van het beperkte verzoek leeg blijft.

## Volgende stappen

Nu AI-systemen zijn verdedigd, gaat u verder naar [AI-ondersteunde beveiliging (in het Engels)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) om AI tot een verdedigingsinstrument te maken, en daarna naar [AI-bestuur, risico en naleving (in het Engels)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/) om het verantwoord te beheren. Bekijk de grondbeginselen in [Basisconcepten van AI](/secai-plus/basic-ai-concepts/) en ga terug naar de [CompTIA SecAI+ cursus (in het Engels)](https://simeononsecurity.com/secai-plus-start/).
