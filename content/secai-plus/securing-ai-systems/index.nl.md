---
title: "CompTIA SecAI+ (CY0-001): AI-systemen beveiligen"
date: 2025-01-01
lastmod: 2026-12-08
toc: true
draft: false
description: "Beheers het beveiligen van AI-systemen voor het CompTIA SecAI+ CY0-001-examen. Leer kaders voor AI-dreigingsmodellering, model- en gatewaycontroles, toegangscontroles, gegevensbescherming, monitoring en auditing, en verdediging tegen adversariële aanvallen zoals promptinjectie en modelvergiftiging."
genre: ["CompTIA SecAI+ cursus", "AI-systemen beveiligen", "Adversariële machine learning", "LLM-beveiliging", "AI-dreigingen", "MITRE ATLAS", "OWASP", "AI-beveiliging", "CY0-001", "Cyberbeveiliging"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "promptinjectie", "jailbreaking", "modelvergiftiging", "datavergiftiging", "backdoor-aanval", "trojaanse aanval", "modelinversie", "modeldiefstal", "membership inference", "model-skewing", "transfer-learning-aanval", "aanval op uitvoerintegriteit", "onveilige uitvoerverwerking", "overmatige agency", "overreliance", "model-guardrails", "promptfirewall", "AI-toeleveringsketen", "least privilege"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Een illustratie van een beveiligd AI-systeem met beschermingslagen rond een AI-model, met visuele elementen zoals versleuteling, toegangscontrole en monitoringsystemen, tegen een donkere achtergrond."
coverCaption: "Verdedig AI-systemen tegen adversariële aanvallen voor het CY0-001-examen"
---

[Klik hier om terug te gaan naar de CompTIA SecAI+ cursuspagina](/secai-plus-start/)

**AI-systemen beveiligen** vormt **40%** van het **CompTIA SecAI+ (CY0-001)**-examen en is daarmee veruit het zwaarst wegende domein. Dit domein behandelt hoe u AI-systemen modelleert op dreigingen, beheerst en monitort, en daarna hoe u aanvallen onderzoekt en compenserende controles kiest. *Besteed het grootste deel van uw studietijd hier. Beheers de namen van de dreigingen en de ene controle die elke dreiging stopt.*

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

- **Gegevensanonimisering** probeert verbanden met een persoon te verminderen. Alleen directe identificatoren verwijderen elimineert het risico op heridentificatie niet. Beoordeel indirecte identificatoren en de bedoelde publicatiecontext. Zie [NIST IR 8053](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Labels voor gegevensclassificatie** markeren data naar gevoeligheid zodat controles automatisch worden toegepast.
- **Gegevensredactie** verwijdert gevoelige inhoud permanent uit een record.
- **Gegevensmaskering** verbergt gevoelige waarden met vervangende tekens terwijl het formaat behouden blijft.
- **Gegevensminimalisering** verzamelt en bewaart alleen de data die strikt nodig is.

*Minimalisering is de goedkoopste controle. Gevoelige data die u nooit hebt verzameld, kan niet lekken, niet worden afgeleid en niet worden gestolen.*

## Monitoring en auditing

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
| **Model-skewing** | Verschuift het gedrag van een model langzaam in de tijd door het bevooroordeelde feedbackdata te voeren |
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
| **Model denial of service (DoS)** | Overlaadt het model met kostbare verzoeken om rekenkracht en budget uit te putten |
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
| **Model-guardrails** | Jailbreaking, openbaarmaking van gevoelige informatie, bevooroordeelde uitvoer |
| **Prompttemplates** | Verbeteren de invoerstructuur, maar dwingen geen bescherming tegen promptinjectie af |
| **Toegangscontroles** | Modeldiefstal, ongeoorloofde gegevenstoegang, agentmisbruik |
| **Least privilege** | Overmatige agency, manipuleren van applicatie-integraties |
| **Controles voor gegevensintegriteit** | Datavergiftiging, model-skewing, manipulatie van de toeleveringsketen |
| **Versleuteling** | Afluisteren of manipuleren onderweg en blootstelling van opgeslagen data. Het voorkomt geen afleiding uit geautoriseerde uitvoer. |
| **Snelheidsbeperking** | Model denial of service, modeldiefstal, membership inference |

*Examenscenario's geven u symptomen en vragen om de oplossing. Lees het bewijs, benoem de aanval en kies dan de controle uit deze tabel die hem stopt. Het enkele beste antwoord is gericht op de specifieke beschreven techniek.*

## Volgende stappen

Nu AI-systemen zijn verdedigd, gaat u verder naar [AI-ondersteunde beveiliging](/secai-plus/ai-assisted-security/) om AI tot een verdedigingsinstrument te maken, en daarna naar [AI-bestuur, risico en naleving](/secai-plus/ai-governance-risk-compliance/) om het verantwoord te beheren. Bekijk de grondbeginselen in [Basisconcepten van AI](/secai-plus/basic-ai-concepts/) en ga terug naar de [CompTIA SecAI+ cursus](/secai-plus-start/).
