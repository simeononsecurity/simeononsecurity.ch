---
title: "Cursus AI-samenwerking: beoordelen, publiceren en herstellen"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Richt beoordeelde AI-werkprocessen in op GitHub, Confluence en Jira. Test machtigingen, controleer publicatie en herstel onvolledige leveringen."
educationalLevel: "Beginner tot gevorderd"
genre: ["Kunstmatige intelligentie", "Teamsamenwerking", "Softwareontwikkeling"]
tags: ["cursus AI-samenwerking", "GitHub", "Confluence Cloud", "Jira Cloud", "bronbevoegdheid", "menselijke goedkeuring", "contextmanifest", "agentoverdracht", "synthetisch lab", "RAG"]
course_landing: true
course_keywords: ["AI-samenwerking", "Confluence Cloud", "Jira Cloud", "bronbevoegdheid", "menselijke goedkeuring", "agentoverdracht", "synthetisch lab"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Illustratie van professionals die gedeeld projectwerk beoordelen in een cybersecuritywerkruimte"
coverCaption: ""
---

**Bouw twee complete workflows voor AI-samenwerking** voor ontwikkelaars, operationele medewerkers en bijdragers zonder programmeerachtergrond. Voer één synthetische wijziging in bewaartermijn door, eerst GitHub-first en daarna met GitHub plus Confluence Cloud en Jira Cloud. Elk traject levert bronverslagen, beoordelingsbewijs, publicatiegeschiedenis, herstelverslagen en een overdracht aan een nieuwe sessie op.

## Wat je gaat bouwen

**Het fictieve project is `export-service-lab`.** De goedgekeurde bewaartermijn begint bij zeven dagen. Je voorstel wijzigt die naar dertig dagen. Er is geen productiedata en geen verwijderjob in het spel. De oefening test bevoegdheid en afstemming, geen compliance-eisen.

| Traject | Bevoegde thuisbasis | Eindartefact |
|---|---|---|
| **GitHub-first** | Repositorybeleid, vereisten, implementatie, runbook | Beoordeelde PR, consistentielogboek, Issue, overdracht |
| **Gemengde werkplek** | GitHub-implementatie, Confluence-vereiste en runbook, Jira-oplevering | Vastgesteld voorstel en grootboek over systemen heen |

**Deze cursus past het [kader voor AI-samenwerking](/articles/one-source-many-tools-ai-collaboration-framework/) toe.** Het kader legt eigenaarschap uit. Deze lessen geven exacte procedures, beleid dat je kunt kopiëren, uitgewerkte voorbeelden, verificatie, negatieve tests, probleemoplossing, rollback en oefeningen. De beleidskeuzes in de cursus zijn geen standaardwaarden van leveranciers.

## Voordat je begint

**Wie:** bijdrager, productowner, operationeel verantwoordelijke, beheerder en publicatiebeheerder. Wijs personen privé toe. Gebruik aparte personen of door de organisatie goedgekeurde testidentiteiten voor weigeringstests. Maak geen misleidende extra accounts om onafhankelijke beoordeling te simuleren.

**Wat en waar:** een wegwerpbare GitHub-repository, een goedgekeurde coding- of chattool als je die wilt en aparte Confluence- en Jira Cloud-sandboxes voor het gemengde traject. Python 3.10 of nieuwer voert het lokale lab uit zonder pakketten. Bijdragers die alleen in de browser werken, vragen de beheerder om de controles uit te voeren.

**Wanneer en waarom:** begin voordat je integraties aansluit die kunnen schrijven. Reken op ongeveer 10 tot 14 uur plus beoordeling in een pilot van één week. Rond GitHub-first af voordat je de wijziging herhaalt in het gemengde traject. Het doel is reconstrueerbare, beoordeelde oplevering, niet overeenstemming tussen twee assistenten.

**Grenzen van het plan:** bescherming in GitHub hangt af van het abonnement en de zichtbaarheid. Confluence Free heeft geen inhoudsbeperkingen. Jira Free heeft geen instelbare machtigingsschema's. De installatielessen leggen de grenzen uit en geven officiële verwijzingen. Er is geen specifieke betaalde chatconnector, gehoste codingagent, Rovo-functie of marktplaatsapp nodig.

**Tijdplanning.** De 10–14 uur gelden voor de proefweek. De acht lessen kosten 9 uur en 45 minuten tot 11 uur en 30 minuten. De eindopdracht over bewaartermijnen voegt 8–12 uur toe. Reken voor studie en uitvoering achter elkaar op circa 17 uur en 45 minuten tot 23 uur en 30 minuten, plus beoordeling. Plan de eindopdracht zo nodig apart.

**Controle vooraf:** open een GitHub-repository, bepaal de standaardbranch, leg uit wat een PR wijzigt en lees een klein JSON-record zoals `{"retention_days": 7}`. Controleer voor lokale controles dat Python en Git in je terminal werken. Doe je alleen werk in de browser, rond dan de basis-, repository- en browserlessen af met een beheerder. Je hoeft de les over agents en Actions niet uit te voeren om een Issue in te dienen.

**Brug voor de eerste installatie:** maak een GitHub-account volgens het beleid van je organisatie en vraag een beheerder om een wegwerpbare repository aan te maken. Installeer Git via [Installatiebestanden voor Git](https://git-scm.com/downloads) en Python 3.10 of nieuwer via [Installatiebestanden voor Python](https://www.python.org/downloads/). Open Terminal op macOS of Linux, of PowerShell op Windows. Voer `git --version` en `python3 --version` uit op macOS of Linux, of `git --version` en `py -3 --version` op Windows. Elke opdracht hoort een versie te tonen. Ontbreekt een opdracht, installeer de tool dan voordat je aan het lokale traject begint. De [verificatiegids](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) van GitHub legt de ondersteunde inlogmethoden uit. Zet geen wachtwoorden of tokens in een repository.

**Controle van de omgeving voor beginners:** gebruik een wegwerpbare persoonlijke computer of een labwerkplek van de cursus, geen productieserver. Bewaar de ZIP in een map die je bezit en pak die uit naar een nieuwe lege map met de bestandsbeheerder. Open de uitgepakte map en controleer dat `check.py`, `test_check.py` en `baseline/` samen aanwezig zijn. Ga in Terminal op macOS of Linux met `cd` naar die map en controleer `pwd` en `python3 --version`. Gebruik in Windows PowerShell `Set-Location` om de map te openen en controleer `Get-Location` en `py -3 --version`. Kopieer het mappad uit de bestandsbeheerder wanneer overtypen foutgevoelig is. Ontbreekt Python, installeer het dan via de gekoppelde officiële installer en open de terminal opnieuw. Ontbreekt Git, installeer het dan via de gekoppelde officiële download en open de terminal opnieuw. Staan de uitgepakte bestanden één map dieper dan verwacht, ga dan naar de map met `check.py` voordat je een lesopdracht uitvoert. Voer het lab niet uit vanuit het ZIP-voorbeeld of een beschermde systeemmap. Een deelnemer zonder toestemming om tools te installeren gebruikt de Issue-route in de browser met een beheerder en noteert de lokale controles als Geblokkeerd.

**Onschuldige Git-oefening:** maak een wegwerpbare map in je bestandsbeheerder en open daar een terminal. Voer `git init` uit. Sla een bestand `practice.txt` van één regel op met een teksteditor. Voer `git add practice.txt` uit en daarna `git commit -m "Practice commit"`. Vraagt Git om een auteursidentiteit, voer dan `git config user.name "Je goedgekeurde naam"` en `git config user.email "je-goedgekeurde-email@example.com"` uit binnen deze oefenrepository. Vervang beide voorbeelden door je goedgekeurde accountgegevens en probeer de commit opnieuw. Deze opdrachten stellen de identiteit alleen in voor deze repository. `git status` hoort een schone werkmap te melden. Deze lokale oefening publiceert niets. De repositoryles behandelt de route naar de externe opslag en de verificatie daarvan.

## Termen die je eerst nodig hebt

| Term | Betekenis in deze cursus |
|---|---|
| **Bevoegdheid** | Het genoemde record waarvan de eigenaar een specifiek feit bepaalt, zoals een goedgekeurde bewaartermijn |
| **Beschermde branch** | Een GitHub-branch met regels voor directe wijzigingen en samenvoegingen |
| **Pull request (PR)** | Een voorgestelde branchwijziging ter beoordeling voor het samenvoegen |
| **Lokale kopie** | De repositorybestanden op je computer |
| **Remote** | De gehoste locatie van de repository die met een lokale kopie is verbonden |
| **Branch** | Een benoemde reeks commits om voorgestelde wijzigingen af te bakenen |
| **Commit** | Een vastgelegde momentopname van gekozen wijzigingen met een identificatie |
| **Manifest** | Een bestand met bronrevisies en hashes voor een controle |
| **Revisiegebonden beoordeling** | Goedkeuring van een specifieke versie van een voorstel en de bronversies daarachter |
| **Teruglezing** | Gepubliceerde records opnieuw openen om de definitieve waarden te bevestigen |
| **Retrieval-augmented generation (RAG)** | Geselecteerde brontekst aan een AI-antwoord toevoegen op het moment van de aanvraag |
| **Embedding en vectordatabase** | Een numerieke tekstweergave en een opslag om vergelijkbare tekst te vinden. Beide zijn hier optioneel |

**Gebruik de GitHub-first-route wanneer toegang op de werkplek ontbreekt.** Het afronden van module 1 tot en met 4 en de GitHub-first-eindopdracht levert een gedeeltelijk cursusresultaat op. De volledige afrondingsstandaard met twee trajecten vereist de oefeningen op de gemengde werkplek.

| Route | Toegang die je vooraf regelt |
|---|---|
| **GitHub-first** | Een wegwerpbare repository, een beheerder, aparte accounts voor bijdrager en beoordelaar en branchbescherming die beschikbaar is voor het abonnement en de zichtbaarheid |
| **Gemengde werkplek** | GitHub-first-toegang plus Confluence- en door het bedrijf beheerde Jira Cloud-sandboxes, beheerdersrechten voor de inrichting, aparte accounts voor bijdrager en eigenaar en abonnementen die de machtigingsinstellingen in module 5 en 6 ondersteunen |

**Controleer de abonnementsinstellingen in de installatielessen voordat je deelnemers uitnodigt.** Is een instelling niet beschikbaar, markeer de live test dan als Geblokkeerd en rond de GitHub-first-route af. Een gesimuleerde weigering vervangt geen weigering door het platform.

## Modules van de cursus

| # | Les | Artefact voor de deelnemer |
|---|---|---|
| **1** | [Stichting van de pilot](/articles/ai-collaboration-pilot-foundation/) | Handvest, bevoegdheidsregister, beleid, testmatrix |
| **2** | [GitHub-repository inrichten](/articles/ai-collaboration-github-repository/) | Bronkaart, eigenaren, beschermde grens · [Bepaal de eigenaar vanuit de doelbranch](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Agentadapters en Actions](/articles/ai-collaboration-github-agents-actions/) | Adapters, manifest, controle op vertrouwde basis · [Controleer welke revisie CI valideerde](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Bijdragen in de browser](/articles/ai-collaboration-github-browser-workflow/) | Issue, beoordeelde PR, overdracht voor niet-programmeurs |
| **5** | [Confluence en Jira inrichten](/articles/ai-collaboration-confluence-jira-setup/) | Bevoegdheidspagina's en bewijs van machtigingen · [Vind de beperking op de bovenliggende pagina](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Controleer overlappende rolrechten in Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Publicatie over systemen heen](/articles/ai-collaboration-confluence-jira-publication/) | Vastgesteld voorstel en publicatiegrootboek · [Beoordeel een time-out bij een ongewijzigde pagina](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Zoeken vanaf een kaart](/articles/ai-collaboration-map-first-retrieval/) | Opzoekprocedure en optionele RAG-beoordeling · [Koppel de weigering aan het bijbehorende opvraaglog](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Drift, herstel en overdrachten](/articles/ai-collaboration-drift-recovery-handoffs/) | Herstelbesluit en nieuwe verificatie · [Beoordeel een overdracht terwijl het herstel stilligt](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Eindopdracht over bewaartermijn](/articles/ai-collaboration-retention-capstone/) | Twee runs en onafhankelijke acceptatie · [Beoordeel een weigering met ontbrekend bewijs](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Controleer welke revisie de verantwoordelijken hebben goedgekeurd](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Controleer of de reviewers verschillende personen zijn](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Zo gebruik je de cursus

1. **Keur de stichting goed** voordat je tools aansluit.
2. **Rond module 2 tot en met 4 af** voor bijdragen via codingagents en via browser of chat aan GitHub.
3. **Rond module 5 en 6 af** om bevoegdheid op de werkplek over systemen heen te behouden.
4. **Voer module 7 en 8 uit** voor ontdekking, drift, weigering, herstel en overdracht.
5. **Lever de eindopdracht** op in beide trajecten en vraag een onafhankelijke beoordeling.

**Bewaar elk artefact voor de volgende module.** De lessen leggen uit wie handelt, wat er wijzigt, wanneer je verdergaat, waar bewijs staat, waarom de beheersmaatregel ertoe doet en hoe je die verifieert. Uitgewerkte voorbeelden zijn illustratief. Verwachte uitkomsten worden pas waarnemingen nadat je sandbox bewijs levert.

## Het lab downloaden

**Het [archief van het synthetische lab](/downloads/ai-collaboration-lab.zip)** bevat basisrecords, een Python-validator, een runbook en tien unit tests. Pak het uit in een lege map en volg module 1. Het lab doet geen netwerkoproepen en vraagt geen inloggegevens.

**De validator is geen goedkeuringsdienst.** Het programma detecteert drift in bronbytes en onlogische records voor vereiste, configuratie, voorstel en runbook. Live machtigingen, identiteit, goedkeuring door de eigenaar en externe publicatie vereisen aparte cursustests.

## Standaard voor afronding

| Situatie | Vereiste demonstratie |
|---|---|
| **Goedgekeurde wijziging** | Beoordeling en consistente teruglezing van de publicatie |
| **Verouderde context** | Gewijzigde basis wordt geweigerd |
| **Onbevoegde schrijfactie** | Bijdrager geweigerd door platforminstellingen |
| **Conflict** | Eigenaar van de bevoegdheid brengt bronnen met elkaar in overeenstemming |
| **Gedeeltelijke publicatie** | Onvolledige oplevering blijft zichtbaar |
| **Weigering van toegang** | Beschermde tekst ontbreekt in een onbevoegde taak |
| **Herstel** | Beoordeelde afronding of compensatie |
| **Overdracht** | Nieuwe sessie leest de bronnen onafhankelijk |

**Afronding vereist waargenomen bewijs.** Markeer ontbrekende beheersmaatregelen als Geblokkeerd. Synthetisch succes ondersteunt een volgende afgebakende pilot, geen automatische toestemming voor productie.

**Voorbeeldregel met bewijs, alleen ter illustratie:** test op een onbevoegde schrijfactie in het GitHub-first-traject. Rol van de actor: bijdrager. Beginrevisie van `main`: leg de commit van de sandbox vast. Poging: directe push met een onschuldige synthetische wijziging. Verwachting: weigering door de server. Waargenomen: vul de werkelijke terminaluitvoer in of markeer als Niet uitgevoerd. Eindrevisie: lees `main` opnieuw en leg de commit vast. Bewijs: `github-first/03-unauthorized-write.md`. Beoordelaar: onafhankelijke beheerder. Markeer deze regel pas als Geslaagd wanneer de sandbox de reactie en de ongewijzigde revisie levert.

**Vergelijk de controles na publicatie.** Stel dat in het gecombineerde traject de GitHub-bron en de Confluence-pagina de goedgekeurde wijziging van de bewaartermijn tonen, terwijl Jira nog naar de vorige revisie verwijst. Markeer de publicatie als gedeeltelijk en noteer per bestemming de waargenomen revisie. Vraag de verantwoordelijke om afronding of een compenserende maatregel goed te keuren. Controleer alle drie bestemmingen voordat je de status wijzigt.

## Volgende stappen

**Begin met [Stichting van de pilot](/articles/ai-collaboration-pilot-foundation/)**. Beoordeel na de eindopdracht de omgang met providers, runtime-tests, secrets, implementatie en productietoegang voordat je een volgende pilot kiest. Ga terug naar [Cursussen en playbooks (Engelstalig)](https://simeononsecurity.com/courses-and-playbooks/) voor verwante leermiddelen.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Start de stichting van de pilot
{{< /centerbutton >}}
