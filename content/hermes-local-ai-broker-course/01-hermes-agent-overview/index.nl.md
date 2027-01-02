---
title: "Les 1: Hermes Agent voor beveiliging en automatisering: profielen, skills en bots uitgelegd"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Begrijp Hermes Agent en zijn onderdelen: profielen, skills, geheugen, bots, de gateway en het kanbanbord. Leer wanneer het persistente model beter werkt dan een CLI-codeeragent per project."
genre: ["Kunstmatige intelligentie", "Automatisering", "Zelf gehost", "AI-beveiliging"]
tags: ["hermes agent", "hermes-profielen", "bots van Hermes", "botmodus", "orchestratie van AI-agents", "systemen met meerdere agenten", "taakverdeling via Kanban", "agentvaardigheden", "progressieve ontsluiting", "persistent geheugen", "lokale AI-agents", "openai-compatibel eindpunt", "ollama", "vllm", "llama.cpp", "tailscale", "besloten netwerktoegang", "bemiddeling tussen AI-diensten", "cli-codeeragent", "beveiligingsautomatisering", "agentprofielen", "agentgateway", "geplande agents", "geplande agenttaken", "taak delegeren", "subagenten", "zelfgehoste AI", "agentskills.io", "model context protocol", "homelab-AI"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Illustratie van verschillende gelabelde agentprofielen die zijn gekoppeld aan een gedeeld coördinatiebord en een lokaal modeleindpunt op een donkere achtergrond"
coverCaption: ""
archive-tags: ["agent-skills", "ai-broker", "cron-agents", "hermes-bots", "kanban-dispatcher", "multi-agent", "private edge", "subagents"]
---
[Terug naar de cursus Hermes Agent en lokale AI (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent is een persistent agentplatform, niet één chatvenster.** Het geeft elke assistent een eigen thuismap met afzonderlijke configuratie, geheugen, skills, inloggegevens en gepland werk. Eén installatie draait meerdere benoemde agents tegelijk en coördineert ze via een gedeeld bord.

**Een CLI-codeeragent per project leeft binnen één repository voor één sessie.** Hermes bewaart status tussen sessies en tussen projecten, bezorgt berichten op chatplatforms en voert zelf geplande taken uit. Deze pagina definieert de onderdelen, brengt de termen in kaart en laat zien wanneer het persistente model de extra installatie waard is. De beweringen hier komen uit de Hermes-documentatie die is bekeken op **21 oktober 2026**.

<!--more-->

## Belangrijkste punten

- **Een profiel is een afzonderlijke agent-thuisbasis**, met eigen configuratie, sleutels, geheugen, skills, cron-taken en database.
- **Skills laden op aanvraag**, zodat procedurele kennis alleen in de prompt komt wanneer het werk die nodig heeft.
- **Geheugen blijft klein en altijd aanwezig**, terwijl sessiezoekopdrachten onbeperkt terugzoeken afhandelen.
- **De gateway host één dispatcher**, die bordkaarten routeert naar het profiel dat op elke kaart staat.
- **Kies Hermes boven een CLI-agent per project** wanneer werk zich uitstrekt over sessies, projecten, planningen of meerdere gecoördineerde agents.

## Voordat u begint

**Vereisten:** een werkende Hermes-installatie en vertrouwdheid met de opdrachtregel. U hebt één modelprovider nodig, lokaal of gehost, bereikbaar via een OpenAI-compatibel eindpunt. Ervaring met kanban of multi-agent is niet nodig.

**Geschatte tijd:** ongeveer 15 minuten om te lezen, en ruwweg een uur om een tweede profiel en een eerste bordkaart op te zetten. **Moeilijkheid:** beginner tot gevorderd.

**Reikwijdte:** dit is de eerste pagina in de reeks **Hermes Agent en lokale AI: een gebrokerde workflow**. Het behandelt de agentlaag. Latere pagina's behandelen de private edge, de broker en de backends.

## Wat is Hermes Agent?

**Hermes Agent** is het product. **De agent** is de draaiende assistent die u antwoordt. **Een profiel** is de persistente thuisbasis die de agent leest en schrijft. Deze drie termen uit elkaar houden verwijdert het meeste misverstand rond multi-agent-opstellingen.

Een profiel is een afzonderlijke Hermes-thuismap onder **`~/.hermes/profiles/<name>/`**. Elk profiel bevat zijn eigen **`config.yaml`**, **`.env`**, **`SOUL.md`**, herinneringen, sessies, skills, cron-taken en statusdatabase. Hermes behandelt een map alleen als profiel wanneer die een identiteitsbestand bevat zoals `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` of `state.db`. Een kale map die door loggen is achtergebleven, wordt genegeerd.

De woorden rond profielen hebben precieze betekenissen. Gebruik de onderstaande tabel als woordenlijst voor de rest van deze pagina.

| Term | Betekenis |
|---|---|
| **profiel** | Een persistente Hermes-thuisbasis met eigen configuratie, sleutels, geheugen, sessies, skills, cron en status |
| **agent** | De actieve assistent die een profiel gebruikt. Hermes Agent is de naam van het product |
| **Bot** | Een profiel dat in de Bot Mode-rooster verschijnt met een avatar en een vastgezette chat |
| **messaging-bot** | Een Telegram-, Discord- of Slack-account dat via zijn bottoken aan de gateway is gekoppeld |
| **subagent** | Een `delegate_task`-kind met een verse conversatie, gestart voor een redeneersubtaak |

*Elke Bot is een profiel. Niet elk profiel is een Bot.* De [officiële profieldocumentatie](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) geeft elk van deze definities rechtstreeks.

## Profielen: één thuisbasis per agent

**Maak een profiel en het wordt zijn eigen commando-alias.** Een profiel met de naam `coder` geeft u meteen `coder chat`, `coder setup` en `coder gateway start`. Het alias houdt afzonderlijke agents uit elkaars status.

De volgende commando's zetten een tweede profiel op. Het zijn ongeteste, illustratieve voorbeelden uit de gedocumenteerde quickstart.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Houd één agent per thuisbasis.** Twee agentprocessen op hetzelfde profiel laten beide automatisch geheugen schrijven, en elk laadt de schrijfsels van de ander bij sessiestart in zijn systeemprompt. Twee schrijvers op één thuisbasis stapelen elkaars items op tot een status die niemand heeft gemaakt. De oplossing is één profiel per agent, met een externe geheugenprovider wanneer agents moeten delen.

**Waarom een lezer op het gebied van beveiliging of automatisering dit belangrijk vindt:** afzonderlijke profielen geven afzonderlijke inloggegevens en afzonderlijke auditsporen. Een onderzoeksagent met alleen-lezen-sleutels en een implementatieagent met schrijfsleutels delen nooit een `.env`, dus een fout in de ene bereikt de andere niet.

## Procedures laden wanneer ze nodig zijn {#skills-kennis-op-aanvraag}

**Skills zijn kennisdocumenten op aanvraag die met progressieve ontsluiting worden geladen.** De agent somt eerst skills op, opent er een wanneer een taak past, en leest een gekoppeld bestand alleen wanneer hij de details nodig heeft. Volledige inhoud komt pas in de laatste stap in de prompt, wat het tokengebruik laag houdt.

Het laadpatroon heeft drie niveaus:

- **`skills_list()`** geeft de catalogus van namen en triggers van één regel terug, ongeveer 3.000 tokens.
- **`skill_view(name)`** laadt de volledige `SKILL.md`-tekst van één skill wanneer het werk daarom vraagt.
- **`skill_view(name, path)`** opent een gekoppelde referentie, template of script binnen de skill.

Skills staan in **`~/.hermes/skills/`**, de bron van waarheid. Meegeleverde skills worden gezaaid bij installatie en bij elke `hermes update`. Skills uit de hub en door agents gemaakte skills komen op dezelfde plek terecht, en een profiel kiest zich uit met een `.no-bundled-skills`-markering. Het formaat volgt de [open standaard van agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), dus een skill die voor de ene host is geschreven, leest op een andere.

> **Belangrijkste punt:** skills schalen kennis zonder elke prompt op te blazen. De agent betaalt de tokenkosten van een procedure alleen wanneer hij de procedure uitvoert.

## Geheugen en procedures die je op aanvraag laadt {#geheugen-versus-skills}

**Geheugen is een kleine, altijd aanwezige feitenopslag. Skills zijn procedures op aanvraag.** De twee mengen is een veelgemaakte fout, dus de onderstaande scheiding is belangrijk. Geheugen rijdt bij elke beurt mee in de systeemprompt en blijft daarom klein. Skills laden alleen wanneer ze relevant zijn en bevatten dus het lange materiaal.

| Opslag | Wat het bevat | Grootte en laden |
|---|---|---|
| **`MEMORY.md`** | Omgevingsfeiten, conventies, lessen | 2.200 tekens (~800 tokens), altijd in de prompt |
| **`USER.md`** | Identiteit en voorkeuren van de gebruiker | 1.375 tekens (~500 tokens), altijd in de prompt |
| **skills** | Procedurele kennis | Op aanvraag geladen, geen promptkosten tot ze worden geopend |
| **sessiezoekopdracht** | Terugzoeken van "hadden we het over X" | Onbeperkt, zoeken in volledige tekst over eerdere sessies |

Beide geheugenbestanden staan in **`~/.hermes/memories/`** en worden bij sessiestart als bevroren momentopname geïnjecteerd. **Geheugen wordt niet automatisch gecomprimeerd.** Een schrijfactie boven de tekenlimiet geeft een fout terug in plaats van items stil te laten vallen, dus consolideert of verwijdert de agent items in dezelfde beurt en probeert opnieuw. Sessiezoekopdracht, ondersteund door zoeken in volledige tekst over de statusdatabase, is het aparte instrument voor onbeperkt terugzoeken. De [documentatie over persistent geheugen](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) beschrijft beide gedragingen.

## Hermes Agent-profielen en accounts voor berichtendiensten {#bots-en-messaging-bots}

**Een Bot is een profiel, zonder nieuw primitief om te leren.** Bot Mode is een desktopinterface boven het profiel, dus een Bot heeft zijn eigen rol, model, geheugen, skills en avatar, allemaal opgeslagen onder `~/.hermes/profiles/<name>/`. De CLI bereikt dezelfde agent met `hermes -p <bot> chat`, en de routines van een Bot verschijnen in `hermes cron list`.

Het woord "bot" heeft twee betekenissen, dus houd ze uit elkaar:

- Een **Bot** is een profiel dat in het Bot Mode-rooster wordt getoond. U bouwt één keer een specialist en die blijft beschikbaar.
- Een **messaging-bot** is een platformaccount, zoals een Telegram- of Discord-account, verbonden via de gateway en geïdentificeerd door zijn bottoken.

Een **subagent** is geen van beide. Het is een `delegate_task`-kind met een verse conversatie, gestart voor een redeneersubtaak en verdwenen wanneer de subtaak eindigt. De [documentatie over Bot Mode](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) bevestigt de gelijkwaardigheid tussen een Bot en het profiel erachter.

## Berichten doorgeven en taken toewijzen {#de-gateway-en-de-dispatcher}

**De gateway is het langlevende hostproces.** Het bezorgt platformberichten, voert cron en routines uit en host standaard de kanban-**dispatcher**. Slechts één gateway bezit de dispatcher, dus gateways racen nooit om hetzelfde werk te starten. Andere gateways per profiel zetten de dispatcher uit en houden berichtbezorging in handen van het profiel.

De dispatcher is een lus, standaard elke 60 seconden, met een vaste set taken:

- **Promoot** klaarstaande taken en haalt verlopen of gecrashte claims terug.
- **Claimt** een taak atomisch zodat twee workers nooit dezelfde kaart pakken.
- **Start** het profiel dat op de kaart staat als een eigen besturingssysteemproces.

**Onbekende toegewezene betekent stil laten vallen.** Een kaart waarvan de toegewezene geen echte profielnaam is, wordt nooit verzonden en blijft wachten zonder foutmelding. Baseer elke kaart op een profiel uit `hermes profile list` voordat u hem maakt. Deze ene faalmodus veroorzaakt meer vastgelopen borden dan welke andere ook.

## Het kanbanbord: gecoördineerd werk

**Het bord maakt van meerdere profielen een werkpijplijn.** Elke werkeenheid is een **kaart**, met een toegewezene, een status, ouders, kinderen, opmerkingen en een overdracht. De dispatcher koppelt de toegewezene van een kaart aan een profiel en draait het gekoppelde profiel in de vastgezette werkruimte van de kaart, met de taakidentiteit in zijn omgeving en een begeleidingsblok toegevoegd aan zijn systeemprompt.

Afhankelijkheden regelen de stroom. Een kindkaart wacht in de backlog tot elke ouder **done** bereikt, en promoveert dan naar **ready**. De oorspronkelijke opgesplitste taak blijft leven als de ouder zodat zijn orchestrator wakker wordt om het resultaat te beoordelen zodra de kinderen klaar zijn.

De gedocumenteerde levenscyclus brengt een claim door een vaste set toestanden:

| Fase | Betekenis |
|---|---|
| **ready** | Gepromoveerd en wachtend op een vrije worker |
| **running** | Geclaimd, een workerproces is actief |
| **review** | Overgedragen voor een tweede controle voor done |
| **blocked** | Wacht op menselijke invoer of een externe afhankelijkheid |
| **done / archived** | Eindtoestand, resultaat vastgelegd |

Workers besturen het bord via een toegewijde **`kanban_*`-toolset**, niet door `hermes kanban` via de shell aan te roepen. De voltooiingssamenvatting van een worker is een zelfrapportage, geen geverifieerd feit. Voor alles met neveneffecten, zoals geschreven bestanden of uploads, controleert de orchestrator of een reviewbaan de uitvoer onafhankelijk opnieuw voordat het werk definitief is. De [Kanban-referentie](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) documenteert het bord, de levenscyclus en de toolset.

## Wanneer Hermes Agent beter is dan een CLI-agent per project {#wanneer-hermes-beter-is-dan-een-cli-agent-per-project}

**Een CLI-codeeragent per project is beperkt tot één repository voor één sessie.** Het is het juiste instrument voor gerichte bewerkingen binnen een checkout. Hermes voegt persistentie, planning, berichtbezorging en multi-agent-coördinatie toe, tegen de prijs van meer installatie. Kies op basis van de vorm van het werk, niet op basis van het merk.

| Werklast | Betere match | Waarom |
|---|---|---|
| **Eenmalige bewerkingen in één repository** | CLI-agent per project | Sessiegebonden, geen permanente infrastructuur |
| **Werk dat over sessies wordt hervat** | Hermes-profiel | Geheugen en skills blijven bewaard in de profielthuisbasis |
| **Meerdere agents op een gedeelde taak** | Hermes-kanbanbord | Duurzame kaarten, ouders en verzending door één eigenaar |
| **Geplande of terugkerende taken** | Hermes cron en routines | Taken draaien onder de gateway zonder mens erbij |
| **Bezorging op chatplatforms** | Hermes messaging-bot | De gateway routeert Telegram, Discord of Slack |
| **Afzonderlijke inloggegevens per rol** | Hermes-profielen | Elke thuisbasis heeft zijn eigen `.env` en auditspoor |

*Voor een modelgerichte kijk op de software rond een modelaanroep, zie de begeleidende gids over agent-harnassen in [Volgende stappen](#next-steps).* De korte regel: pak Hermes erbij wanneer status, planning, isolatie of coördinatie langer meegaan dan één sessie. Houd een CLI-agent per project voor afgebakende taken in de repository.

## Waar lokale modellen passen

**Een profiel haalt zijn model uit `config.yaml`, dus het eindpunt is configuratie, geen code.** Hermes praat met elk OpenAI-compatibel eindpunt via `provider: "custom"`, en de aliassen `ollama`, `vllm` en `llamacpp` verwijzen naar hetzelfde aangepaste pad met een `base_url`. Eén basis-URL bedient elk model dat het eindpunt vermeldt.

De reeks stapelt vier lagen. De agent zit bovenaan, en elke laag eronder verbergt een zorg voor de laag erboven:

- **Agents** zijn de Hermes-profielen en Bots die op deze pagina worden beschreven.
- **Besloten toegang** loopt via **Tailscale Aperture**, een gateway die apparaten op basis van hun tailnet-identiteit toelaat. De gateway heeft geen openbare poorten.
- **Broker** is één backend-agnostisch, OpenAI-compatibel eindpunt voor meerdere modelservers.
- **Backends** zijn de serveerprocessen, zoals Ollama, vLLM, llama.cpp of Strata, elk met één eindpunt.

Een openbare edge zoals LiteLLM valt buiten de reikwijdte van deze reeks, die in plaats daarvan het private pad gebruikt dat alleen via het tailnet loopt. Het volgende profielfragment wijst een agent naar een private edge. Het is een ongetest, illustratief voorbeeld, en elke waarde tussen punthaken is een plaatshouder.

```yaml
model:
  default: "<MODEL_ID>"
  provider: "custom"
  base_url: "https://<APERTURE_HOST>/v1"
  api_mode: chat_completions

model_overrides:
  custom:
    "<MODEL_ID>":
      context_window: 131072
```

**Zet de echte waarden vast wanneer het eindpunt ze te laag rapporteert.** Een OpenAI-compatibele edge adverteert soms een verkeerd contextvenster of verwacht `/v1/chat/completions` terwijl een profiel standaard een messages-API gebruikt. Stel `model_overrides.<provider>.<model>.context_window` en `model.api_mode: chat_completions` in om het giswerk weg te nemen. Een kanbankaart die `model=` of `provider=` meegeeft, overschrijft het profiel voor die ene kaart.

## Uitgewerkt voorbeeld: werk uitwaaieren naar twee profielen

**Het patroon is één ouderkaart en één gekoppeld kind.** Een onderzoeksprofiel verzamelt bronnen, daarna stelt een schrijversprofiel een concept op uit het afgeronde onderzoek. Het kind blijft in de backlog tot de ouder done bereikt.

Deze commando's zijn ongeteste, illustratieve voorbeelden. Vervang elke plaatshouder, en plak nooit een echte host, sleutel of gebruikerspad in een kaart.

```bash
hermes kanban create "Onderzoek: bronnen voor de retrieval-corpus" \
  --assignee researcher

hermes kanban create "Concept: handleiding voor corpusingestie" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Binnen een orchestrator-agent loopt dezelfde stroom als tool-aanroepen in plaats van CLI-werkwoorden. De agent roept `kanban_create` aan voor de ouder, bewaart het teruggegeven id en roept dan `kanban_create` aan voor het kind met het bewaarde id in `parents`. De schrijver leest het onderzoek via zijn eigen `kanban_show`, dat de overdracht van de ouder teruggeeft om als grondwaarheid te behandelen.

Start de host die het bord draait met de volgende commando's. Het zijn ongeteste, illustratieve voorbeelden.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Verwacht resultaat:** de schrijverskaart blijft in de backlog, promoveert dan naar ready op het moment dat de onderzoekerskaart done bereikt, en de dispatcher start het schrijversprofiel in de werkruimte van de kaart.

### Controleer de eerste overdracht

De onderzoeks- en schrijfkaarten hierboven vormen een **volgorde**. Aan het begin is maar één kaart klaar om op te pakken. Om de parallelle taakverdeling op papier te zien, teken je naast de broncontrole een tweede onafhankelijke onderzoekskaart voor de licentievoorwaarden. Laat de schrijver op beide resultaten wachten. Als de broncontrole als eerste klaar is, ontbreken de details over gebruiksrechten nog.

Koppel elke overdracht vóór het schrijven aan een passage in de bron. Is een kaart afgevinkt maar het document niet toegankelijk, dan blijft de bijbehorende bewering ongeverifieerd.

## Probleemoplossing

Veelvoorkomende faalmodi, elk zo geformuleerd dat u ze herkent voordat ze een uur kosten.

- **Onbekende toegewezene, vastgelopen kaart.** Een kaart waarvan de toegewezene geen echt profiel is, wordt nooit verzonden en geeft geen fout. Controleer de naam tegen `hermes profile list` voordat u de kaart maakt.
- **Statusregel loopt achter op de werkelijkheid.** Een gateway meldt inactief terwijl een worker zijn laatste beurt afrondt, en de dispatcher ruimt een afgeronde worker pas na een korte vertraging op. Lees de eindgebeurtenis van de taak, niet de statusregel, om te bevestigen dat een run is geëindigd.
- **Zelfgerapporteerde voltooiing is geen verificatie.** Een `kanban_complete`-samenvatting is een bewering. Voor externe neveneffecten vraagt u een pad, URL of id op en inspecteert u die voordat u het werk als klaar beschouwt.
- **Goedkeuringsprompts bij beschermde bestanden.** Schrijven naar `.env` of providerconfiguratie lokt een commando-goedkeuringsprompt uit, en een headless worker blijft daarop hangen. Houd workers weg van beschermde bestanden tenzij de taak ze vereist, en laat een worker nooit een geheim intypen.
- **Twee agents, één thuisbasis.** Een profiel delen tussen processen stapelt automatisch geschreven geheugen op tot een status die niemand heeft gemaakt. Geef elke agent een eigen profiel.
- **Eindpunt rapporteert context te laag of verkeerde API-modus.** Een OpenAI-compatibele edge adverteert een verkeerd venster of verwacht een andere route, wat stille terugval of 404's oplevert. Zet `context_window` en `api_mode` expliciet vast.
- **Geheugenschrijfactie geweigerd.** Een geheugenschrijfactie boven de limiet geeft een fout terug in plaats van items te laten vallen. Consolideer of verwijder items in dezelfde beurt en probeer opnieuw.

## Volgende stappen {#next-steps}

U kent nu de onderdelen van Hermes Agent en het punt waarop het persistente model zijn installatie waard is. Ga verder met de rest van de reeks en de gerelateerde gidsen hieronder.

- Bouw een rooster en waai werk uit in [Hermes Bots en profielen: een fan-out-workflow (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Zet één eindpunt voor meerdere modelservers in [De OpenAI-compatibele AI-broker (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Voeg de private edge toe die alleen via het tailnet loopt in [Tailscale Aperture als lokale AI-gateway (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Lees de volledige architectuur in [Hermes Agent en lokale AI: een gebrokerde workflow (in het Engels)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Vergelijk de software rond een modelaanroep in [Beste AI-agent-harnassen](/articles/best-ai-agent-harnesses/).
- Schrijf de repositoryregels die uw agents lezen in [AGENTS.md en CLAUDE.md schrijven voor codeeragents](/articles/effective-ai-agents-md-context/).
- Begin bij de basis in de [cursus Praktische AI-workflow](/effective-ai-course-start/).

Ga verder met [Les 2: Een backend kiezen](/hermes-local-ai-broker-course/02-choose-a-backend/).
