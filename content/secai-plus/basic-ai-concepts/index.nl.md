---
title: "CompTIA SecAI+ CY0-001: AI-basisbegrippen en herkomstcontrole"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Controleer opgehaalde bronrevisies en beoordeel welke beweringen door ondertekende herkomstgegevens worden ondersteund."
genre: ["CompTIA SecAI+ cursus", "AI-concepten", "Machinaal leren", "Diep leren", "Grote taalmodellen", "Generatieve AI", "Gegevensbeheer", "AI-beveiliging", "CY0-001", "Kunstmatige intelligentie"]
tags: ["CompTIA SecAI+", "CY0-001", "machinaal leren", "diep leren", "Transformer-architectuur", "generatieve AI", "grote taalmodellen", "kleine taalmodellen", "promptontwerp", "systeemprompts", "bijtraining van modellen", "quantisatie", "snoeien van modelgewichten", "generatie met opgehaalde bronnen", "vectorrepresentaties", "vectoropslag", "data-herkomst", "herkomstbewijs van gegevens", "gegevensintegriteit", "AI-levenscyclus", "menselijke tussenkomst in het proces", "AI-grondbeginselen"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Een futuristisch datacenter gevuld met rijen gloeiende serverracks en holografische displays, tegen een donkere achtergrond met levendige blauwe en groene accenten."
coverCaption: "Beheers de AI-grondbeginselen achter het CY0-001-examen"
archive-genres: ["Machine learning"]
archive-tags: ["data-provenance", "fine-tuning", "human-in-the-loop", "machine learning", "prompt engineering", "pruning", "retrieval-augmented generation", "transformers"]
---

[Klik hier om terug te gaan naar de CompTIA SecAI+ cursuspagina (in het Engels)](https://simeononsecurity.com/secai-plus-start/)

**Basisconcepten van AI voor cyberbeveiliging** vormt **17%** van het **CompTIA SecAI+ (CY0-001)**-examen. Dit domein bouwt de gedeelde woordenschat op die u nodig hebt voordat u AI kunt beveiligen of inzetten om een netwerk te verdedigen. *U kunt een systeem niet beschermen dat u niet begrijpt, dus beheers eerst deze begrippen. Elk later domein gaat ervan uit.*

AI is geen magie. Het is statistiek, data en rekenkracht die samenwerken. Zodra u ziet hoe modellen leren, hoe prompts ze sturen, hoe datakwaliteit hun gedrag bepaalt en hoe een model door zijn levenscyclus beweegt, worden de beveiligingsrisico's duidelijk en de verdedigingsmaatregelen logisch. Dit domein heeft drie doelstellingen: AI-typen en -technieken vergelijken, gegevensbeveiliging voor AI uitleggen en beveiliging gedurende de hele AI-levenscyclus uitleggen.

## Grondslagen van AI en machinaal leren {#grondslagen-van-ai-en-machine-learning}

Het vakgebied is in lagen opgebouwd. Elke binnenlaag is een specifiekere benadering om systemen te bouwen die menselijk redeneren nabootsen.

| Begrip | Wat het betekent |
|------|---------------|
| **Kunstmatige intelligentie (AI)** | Elk systeem dat menselijk redeneren of besluitvorming nabootst |
| **Machine learning (ML)** | Systemen die patronen uit data leren in plaats van expliciete regels te volgen |
| **Deep learning** | Machine learning met neurale netwerken van vele lagen om complexe patronen te modelleren |
| **Generatieve AI** | AI die nieuwe inhoud maakt, zoals tekst, afbeeldingen, audio of code |
| **Statistisch leren** | Conclusies trekken uit data met statistische methoden in plaats van handgeschreven logica |

*Statistisch leren vormt de basis van alle machine learning. Bij een vraag over hoe een model "leert", is het antwoord bijna altijd patroonextractie uit data, niet geprogrammeerde regels.*

## Belangrijke modelarchitecturen

Een paar specifieke ontwerpen drijven moderne AI aan, en het examen verwacht dat u ze uit elkaar houdt.

- Een **transformer** is de neurale-netwerkarchitectuur achter moderne taalmodellen. Hij gebruikt een attention-mechanisme om te wegen hoe delen van de invoer zich tot elkaar verhouden, waardoor hij lange context goed aankan.
- Een **generative adversarial network (GAN)** koppelt twee concurrerende netwerken. Een generator maakt nepdata en een discriminator beoordeelt die, en de generator verbetert tot de discriminator zijn uitvoer niet meer van echte data kan onderscheiden.
- **Natural language processing (NLP)** is het geheel van technieken waarmee machines menselijke taal begrijpen, interpreteren en produceren.
- Een **large language model (LLM)** is een NLP-model dat op enorme tekstcorpora is getraind om taal te genereren en erover te redeneren.
- Een **small language model (SLM)** is een compact model dat is afgestemd op efficiëntie en gebruik op het apparaat zelf, waar kosten, latentie en privacy belangrijk zijn.

*GAN's zijn de motor achter deepfakes, die terugkomen in domein 3. Onthoud de combinatie generator tegen discriminator.*

## Technieken voor modeltraining

Hoe een model leert, bepaalt welke data het nodig heeft en waar het mis kan gaan.

| Methode | Hoe het traint |
|--------|---------------|
| **Supervised learning** | Leert van gelabelde paren van invoer en uitvoer |
| **Unsupervised learning** | Vindt structuur en clusters in ongelabelde data |
| **Reinforcement learning** | Leert van beloningen en straffen tijdens interactie met een omgeving |
| **Federated learning** | Traint lokaal en deelt modelupdates voor aggregatie in plaats van routinematig ruwe trainingsgegevens te bundelen |

Federated learning vermindert routinematige overdracht van ruwe data, maar garandeert geen privacy. Modelupdates en het getrainde model kunnen informatie over deelnemers onthullen. Beoordeel de datastroom, pas passende bescherming toe zoals veilige aggregatie waar nodig, en test het privacyrisico. Zie [de analyse van NIST over privacyaanvallen op federated learning](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Na de basistraining past u het model aan en verkleint u het voor productie:

- **Fine-tuning** voegt extra training toe om een vooraf getraind model aan te passen aan een specifieke taak of domein.
- **Pruning** verwijdert onnodige gewichten om een model te verkleinen zonder groot nauwkeurigheidsverlies.
- **Quantisatie** verlaagt de numerieke precisie van gewichten om geheugen te besparen en sneller te draaien.
- **Modelvalidatie** test een getraind model op achtergehouden data om te bevestigen dat het generaliseert in plaats van memoriseert.
- Een **epoch** is één volledige doorgang van de hele trainingsdataset door het model.

### Vergelijk een kleiner model met een referentiemodel

Een team wil tickets sneller indelen. Bij **snoeien** verdwijnen geselecteerde parameters of structuren. **Kwantisatie** verlaagt de numerieke precisie. Meet beide technieken op de beoogde hardware. Geen van beide methoden garandeert meer snelheid of behoud van nauwkeurigheid bij zeldzame klassen.

Vergelijk voor **leerdoel 1.1** beide modellen op dezelfde apart gehouden gevallen. Herkent de referentie 19 van 20 urgente tickets en het kleine model 15, dan daalt de gevoeligheid van 95% naar 75%. *Eis je voor urgente tickets minstens 90% gevoeligheid, wijs dan het kleine model af, ook bij een hogere totale nauwkeurigheid.*

## Prompts ontwerpen {#prompt-engineering}

U stuurt het gedrag van een model via de prompts en rollen die u het geeft, zonder het opnieuw te trainen.

- Een **systeemprompt** legt de rol, regels en beperkingen van het model vast voordat er gebruikersinvoer binnenkomt.
- Een **gebruikersprompt** is de invoer die een persoon tijdens het gesprek levert.
- Een **systeemrol** wijst de persona of functie toe die het model moet aannemen, zoals een strenge beveiligingsreviewer of een behulpzame docent.
- Een **prompttemplate** is een herbruikbare, geparameteriseerde structuur voor consistente invoer en uitvoer. Het is geen autorisatiegrens.

Het aantal voorbeelden dat u in de prompt opneemt, bepaalt ook het antwoord:

| Techniek | Gegeven voorbeelden |
|-----------|----------------|
| **Zero-shot prompting** | Geen, het model vertrouwt op eerdere training |
| **Prompt met één voorbeeld (one-shot)** | Eén voorbeeld om te volgen |
| **Multi-shot prompting** | Meerdere voorbeelden om het patroon vast te leggen |

Prompttemplates en systeemprompts sturen gedrag. Handhaaf toegangs- en toolmachtigingen buiten het model. Test niet-vertrouwde invoer op het overschrijven van instructies.

### Controleer wat het model uit voorbeelden overneemt (doelstelling 1.1)

Een ticketsamenvatting vereist het veld `owner`. De systeeminstructie vraagt `unknown` als het ticket geen verantwoordelijke noemt. Gebruik voor elke vergelijking hetzelfde model, dezelfde regel en hetzelfde ongeziene ticket. In de aangeleverde resultaten geeft de prompt zonder voorbeelden `unknown` terug. Met één voorbeeld kopieert het model `NetOps` terwijl het ticket geen verantwoordelijke bevat. Met twee voorbeelden, één met en één zonder verantwoordelijke, geeft het `unknown` terug. Keur het eerste en derde resultaat goed. Test beide situaties met nieuwe tickets vóór je het sjabloon gebruikt.

## Gegevensverwerking voor AI

Modellen zijn alleen zo goed als hun data, dus u beheert en verifieert die bij elke stap.

- **Gegevensopschoning** corrigeert of verwijdert onnauwkeurige, onvolledige en dubbele records.
- **Gegevensverificatie** bevestigt dat data correct en geschikt is voor het doel voordat er wordt getraind.
- **Data-herkomst (lineage)** documenteert het pad van data vanaf de oorsprong door elke transformatie.
- **Data-provenance** stelt vast waar data oorspronkelijk vandaan kwam en hoe die is geproduceerd.
- **Gegevensintegriteit** waarborgt dat data gedurende de hele levensduur nauwkeurig en ongewijzigd is.
- **Gegevensaugmentatie** breidt een dataset uit door gewijzigde kopieën van bestaande records te maken.
- **Gegevensbalancering** past klasseverhoudingen aan zodat het model niet bevooroordeeld raakt richting meerderheidsklassen.

*Lineage versus provenance brengt mensen in de war. Provenance is de oorsprong, lineage is de volledige reis inclusief elke wijziging onderweg.*

**Voorkom datalekken tussen deelverzamelingen (1.2 en 1.3).** Groepeer records per incident voordat je trainings-, validatie- en testgegevens scheidt. Pas voor deze vergelijking alleen op de trainingsset gegevensuitbreiding en klassenbalancering toe. Behoud realistische klassefrequenties voor de eindevaluatie. Komen twee versies van hetzelfde ticket in verschillende sets terecht, groepeer dan opnieuw en herhaal de evaluatie.

## Gegevenstypen

Data komt in drie vormen, en de vorm bepaalt hoe u die opslaat en verwerkt.

| Type | Structuur | Voorbeeld |
|------|-----------|---------|
| **Gestructureerd** | Strak schema van rijen en kolommen | Een relationele databasetabel |
| **Semigestructureerd** | Tags of sleutels maar geen vast schema | JSON, XML of logbestanden |
| **Ongestructureerd** | Geen vooraf bepaald model | Vrije tekst, afbeeldingen, audio of video |

## Gronding met RAG

Om uitvoer nauwkeurig en actueel te houden, grondt u een model in betrouwbare externe kennis in plaats van alleen te vertrouwen op wat het tijdens de training heeft gememoriseerd.

- **Retrieval-augmented generation (RAG)** haalt relevante documenten op tijdens de query en voert ze aan het model, zodat het antwoord is gegrond in uw betrouwbare bronnen.
- **Embeddings** zijn numerieke vectorrepresentaties van data die betekenis vastleggen, zodat vergelijkbare items dicht bij elkaar liggen in de vectorruimte.
- **Vectoropslag** is een database van embeddings die snel gelijkeniszoeken ondersteunt om de meest relevante inhoud voor een query te vinden.
- **Watermerken** voegen een verborgen, detecteerbare markering toe om AI-gegenereerde inhoud te identificeren of een model te vingerafdrukken.

**Wat zegt een ontbrekend watermerk (1.2)?** Een detector vindt geen merk in een gecomprimeerde kopie van een trainingsvideo. Noteer ‘geen merk gedetecteerd’ en vraag het origineel en het herkomstbewijs op. Een generator buiten het markeringssysteem of een gemiste detectie levert hetzelfde resultaat op. [NIST-richtlijn voor ondertekende herkomstgegevens](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) bespreekt de invloed van bewerkingen op de detectie.

*RAG vermindert hallucinaties door het model feiten te geven om te citeren, maar de opgehaalde documenten worden een nieuw aanvalsoppervlak. Vergiftigde brondocumenten stromen rechtstreeks het antwoord in.*

### Controleer wat ondertekende herkomstgegevens aantonen {#verify-signed-media-provenance}

Een beoordelaar ontvangt twee kopieën van een synthetische trainingsvideo. Bij kopie A bevestigt de validator dat het ondertekende herkomstrecord bij het bestand hoort en dat de ondertekenaar op de lijst met goedgekeurde uitgevers staat. Het record beschrijft een in scène gezette situatie. Kopie B is afzonderlijk gecomprimeerd en geüpload. Er is geen herkomstrecord beschikbaar.

Leg bij A de gecontroleerde koppeling, de goedgekeurde ondertekenaar en de beschrijving van de scène vast. Laat de herkomst van B ongeverifieerd en vraag om het origineel of een gedocumenteerde koppeling met de goedgekeurde versie. Vereis onafhankelijk bewijs voordat je een van beide video’s als bewijs van een echte gebeurtenis behandelt. [NIST-richtlijn voor ondertekende herkomstgegevens](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## De veilige AI-levenscyclus

Beveiliging is geen stap die u achteraf toevoegt. U bouwt die in elke fase van de levenscyclus van modelontwikkeling in, van de eerste bedrijfsvraag tot doorlopend onderhoud.

| Fase | Wat er gebeurt | Beveiligingsfocus |
|-------|--------------|----------------|
| **Bedrijfsscenario** | Definieer het probleem en bevestig dat het bij echte behoeften past | Stem het project af op bedrijfsdoelen voordat u uitgeeft |
| **Gegevensverzameling** | Verzamel de data waarvan het model leert | Verifieer de betrouwbaarheid en echtheid van elke bron |
| **Gegevensvoorbereiding** | Reinig, label, balanceer en transformeer de data | Bescherm de integriteit en verwijder gevoelige velden vroeg |
| **Modelontwikkeling/-selectie** | Bouw of kies het model | Beoordeel modellen en bibliotheken van derden op toeleveringsrisico |
| **Modelevaluatie** | Meet nauwkeurigheid, bias en robuustheid | Test tegen adversariële invoer, niet alleen schone data |
| **Implementatie** | Breng het model in productie | Pas toegangscontroles, guardrails en versleuteling toe |
| **Validatie** | Bevestig dat het geïmplementeerde model zich gedraagt zoals bedoeld | Controleer of het generaliseert en aan de eisen voldoet in productie |
| **Monitoring en onderhoud** | Volg het live model in de tijd | Detecteer drift, misbruik, kostenpieken en verslechterde nauwkeurigheid |
| **Feedback en iteratie** | Voer resultaten uit de praktijk terug naar verbetering | Bescherm de feedbacklus tegen vergiftiging en vertekening |

*Het examen formuleert veel vragen als "in welke fase moet deze controle worden toegepast?" Koppel elke controle aan de fase in de levenscyclus in plaats van controles los te memoriseren.*

Wanneer u uw databronnen kiest, zijn twee eigenschappen het belangrijkst:

- **Betrouwbaarheid** betekent dat de bron degelijk is en vrij van kwaadaardige of laagwaardige records.
- **Echtheid** betekent dat de data oprecht is en niet is vervalst of onderweg is gemanipuleerd.

## Mensgericht AI-ontwerp

Verantwoorde AI houdt mensen de controle over ingrijpende beslissingen. De doelstellingen noemen drie niveaus van menselijke betrokkenheid.

- **Human-in-the-loop** plaatst een persoon in het beslispad om specifieke AI-uitvoer te beoordelen of goed te keuren voordat die ingaat.
- **Menselijk toezicht** is de bredere, doorlopende supervisie op het gedrag en de uitkomsten van het hele systeem.
- **Menselijke validatie** houdt in dat een persoon bevestigt dat de uitvoer van een model correct is voordat erop wordt vertrouwd of gehandeld.

*Gebruik human-in-the-loop wanneer een individuele beslissing goedkeuring nodig heeft, en menselijk toezicht wanneer u het systeem als geheel bestuurt. Het onderscheid komt terug in zowel dit domein als domein 4.*

## Beoordeel AI-resultaten zonder overdrijving

De begrippen overlappen en vormen geen strakke hiërarchie. Statistisch leren omvat veel methoden, waaronder vaak machinaal leren. Generatieve AI beschrijft een groep taken. Transformers en GAN’s zijn modelarchitecturen. Een generatief systeem heeft geen van beide nodig.

Een LLM genereert vanuit de invoer en geleerde parameters een waarschijnlijk vervolg. Een vloeiend antwoord bewijst geen correcte redenering, actuele feiten of toegang tot een toegestane bron. Beoordeel taak, bewijs en gevolgen voordat je erop vertrouwt. Een prompt of rol verandert instructies zonder rechten of vertrouwelijkheid af te dwingen.

RAG voegt opgehaald materiaal toe aan de context zonder juiste feiten of bronverwijzingen te garanderen. Controleer eigendom, actualiteit, toegangsrechten en ophaalkwaliteit. Behandel tekst als onvertrouwde invoer vanwege mogelijke schadelijke instructies of gemanipuleerde beweringen. Controleer rechten bij het ophalen en eis verwijzingen naar specifieke passages wanneer bewijs telt.

Validatie met achtergehouden gegevens toetst vóór vrijgave de generalisatie. Controleer in productie of de instellingen bij het goedgekeurde model passen, gedrag verschuift en gebruikers onveilige uitvoer uitlokken. Leg de gegevensverdeling, testomstandigheden en acceptatiegrens vast om de reikwijdte van het resultaat te bepalen.

## Nuances bij deepfakes en gestructureerde gegevensformaten (leerdoelen 1.1 en 1.2)

Generatieve netwerken met twee concurrerende delen (GAN’s) produceren synthetische media en deepfakes. Diffusiemodellen en andere generatieve modellen maken of wijzigen ook media. De modelfamilie geeft context zonder de echtheid van beeld, stem of video te bewijzen.

JSON en XML ondersteunen schema’s en validatie zonder één universeel schema te eisen. JSON Schema en XML Schema leggen structuur, typen en beperkingen per toepassing op. Valideer volgens het schema van het ontvangende systeem en bewaar misvormde of onverwachte invoer voor veilige analyse.

## Controleer de versie van de opgehaalde bron (1.2)

Vergelijk in het [offline vrijgavelab (Engelstalig)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab) het verzoek `public-guide` met de lijst van goedgekeurde documenten. Het antwoord klinkt aannemelijk. Het model kreeg versie r2 van de ondersteuningsgids, terwijl het beleid r3 vereist.

Noteer het verzoek, de document-ID en de waargenomen en goedgekeurde versies. Vraag de verantwoordelijke voor het ophalen welke versie het model heeft ontvangen. De ID identificeert het document en het versienummer wijst de gebruikte kopie aan. Verwacht bij de hertest `support-guide` op versie r3 en een antwoord via het goedgekeurde pad.

## Volgende stappen

Nu de grondbeginselen staan, gaat u verder naar [AI-systemen beveiligen](/secai-plus/securing-ai-systems/) om modellen tegen adversariële aanvallen te verdedigen, en daarna naar [AI-ondersteunde beveiliging (in het Engels)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) om AI in te zetten voor verdediging. Ga terug naar de [CompTIA SecAI+ cursus (in het Engels)](https://simeononsecurity.com/secai-plus-start/) en bekijk [tips om CompTIA-examens te halen](/articles/tips-and-tricks-for-passing-comptia-exams/).
