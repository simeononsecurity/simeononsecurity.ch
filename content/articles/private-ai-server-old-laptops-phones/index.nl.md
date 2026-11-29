---
title: "Welke oude laptops, pc’s en telefoons zijn nog bruikbaar voor privé-AI?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Meet de prestaties van één oude computer, bepaal wanneer je AI-taken apart toewijst of een model over apparaten verdeelt, en controleer de privacy, accustaat en stroomkosten voordat je thuis een server laat draaien."
genre: ["Lokale AI", "Thuislab"]
tags: ["lokale inferentie", "hergebruikte hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Een telefoon stuurt een chatverzoek naar een desktop, terwijl een laptop een aparte transcriptietaak uitvoert."
coverCaption: ""
---

**Begin met de snelste computer die je al hebt.** Voer een prompt uit de praktijk uit op een lokaal model en bepaal vervolgens welk probleem een tweede apparaat zou oplossen. Een reservelaptop is zijn stroomverbruik waard als hij transcripties afrondt terwijl de desktop de chat afhandelt. Een model over beide computers verdelen is zinvol als geen van beide genoeg bruikbaar geheugen heeft en het verdeelde model nog snel genoeg antwoordt voor je taak. Een oude telefoon komt vaak goed van pas als client.

## Controleer wat op één apparaat past

Drie telefoons met elk 8 GB en een laptop met 16 GB hebben samen **40 GB geïnstalleerd RAM**. Een toepassing op de laptop ziet alleen het geheugen van die laptop. Het besturingssysteem en andere programma’s hebben een deel daarvan nodig. De runtime van het model heeft ruimte nodig voor de gewichten, tijdelijke buffers en een sleutel-waardecache die informatie over eerdere tokens bewaart. Langere gesprekken en meer gelijktijdige gebruikers vragen om meer geheugen. Ook als het modelbestand kleiner is dan het geïnstalleerde RAM, moet je testen of het model laadt bij de beoogde contextlengte. [Modelgrootte, context en geheugen](/articles/local-ai-model-gpu-context-guide/)

| Hardware die je al hebt | Eerste taak om te proberen |
|---|---|
| **Oude kantoor-pc of laptop** | Laad lokaal een klein gekwantiseerd model. Meet hoelang het duurt om een document samen te vatten dat je regelmatig gebruikt. |
| **Gamingdesktop** | Controleer of de geïnstalleerde runtime de GPU herkent. Houd het GPU-geheugen en het systeem-RAM in de gaten terwijl het model laadt. |
| **Reservetelefoon** | Gebruik de browser als chatclient of voer een kleine offline taak uit. Controleer de staat van de accu voordat je het apparaat aan de lader laat zitten. |
| **Tweede geschikte computer** | Geef deze computer een eigen taak, zoals spraak transcriberen, embeddings voor zoekopdrachten genereren of een tweede exemplaar van het chatmodel draaien. |

Bij kwantisatie sla je gewichten met een lagere precisie op, zodat ze minder geheugen innemen. Een mixture-of-experts-model gebruikt voor elk token een deel van de expertgewichten, maar de runtime moet ook toegang hebben tot de overige experts. Door een deel van het model op de CPU te draaien of modelgegevens vanaf opslag te laden, bespaar je schaars GPU-geheugen ten koste van overdrachtstijd. Test het exacte modelbestand, de specifieke runtimebuild en de contextlengte voordat je een adapter, netwerkswitch of GPU koopt. [Inferentie en hardwarebackends in llama.cpp](https://github.com/ggml-org/llama.cpp)

## Start een lokale chat op de krachtigste computer

Gebruik de officiële llama.cpp-build voor je besturingssysteem en hardware. Kies een klein **op instructies afgestemd GGUF-bestand** met een licentie die jouw gebruik toestaat. GGUF verpakt het model voor compatibele runtimes. Zorg dat `llama-server` in je PATH staat en start het lokale modelbestand vanuit een terminal. [Serverdocumentatie van llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Met de standaardinstellingen luistert de server op het loopbackadres. Open het lokale adres dat bij het opstarten verschijnt in een browser **op dezelfde computer** en stuur een korte prompt. Stop de server die op de voorgrond draait met `Ctrl+C` voordat je dezelfde GPU benchmarkt. Als het model onvoldoende geheugen heeft, start je de server opnieuw met een kleiner model of beperk je de context met `llama-server -m /path/to/model.gguf -c 2048` tot 2048 tokens. Houd binnen die limiet ruimte vrij voor zowel de prompt als het antwoord.

## Meet interactieve snelheid en batchdoorvoer apart

Als je al een llama.cpp-build en een lokaal model in GGUF-formaat hebt, meet de benchmarktool van het project de verwerking van de prompt en het genereren van uitvoer afzonderlijk. Vervang het voorbeeldpad hieronder. Dit gedocumenteerde voorbeeld gebruikt 512 prompttokens, 128 uitvoertokens en vijf herhalingen. [Opties voor llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Noteer de **snelheid van promptverwerking** (`pp`) en de **generatiesnelheid** (`tg`). Meet vervolgens bij je eigen verzoek de tijd vanaf verzending tot het eerste zichtbare token en de tijd vanaf verzending tot het volledige antwoord. Een model dat vier tokens per seconde genereert, heeft ongeveer 64 seconden nodig voor een antwoord van 256 tokens *vanaf het begin van de generatie*. Een lange prompt of een model dat eerst nog moet laden, verlengt de wachttijd tot het eerste woord. Vergelijk voor een nachtelijke wachtrij hoeveel bruikbare taken je per uur afrondt. Een snel antwoord met code die niet werkt, moet je alsnog opnieuw laten genereren.

## Stuur je afzonderlijke taken door of verdeel je één model?

{{< youtube id="HacERJp2D9o" enable="true" title="Gooi je oude telefoon niet weg, gebruik hem voor je lokale AI" >}}

**Routering per verzoek** stuurt elke volledige taak naar één apparaat. Een oude laptop transcribeert bijvoorbeeld een interview terwijl de desktop de vorige opname samenvat. Voor gelijktijdige chatgebruikers ondersteunt Open WebUI meerdere Ollama-servers. Als de model-ID’s overeenkomen, kiest Open WebUI per verzoek een backend. Gebruik op beide servers dezelfde modelversie en kwantisatie als gebruikers consistente antwoorden verwachten. Routering vergroot de capaciteit voor gelijktijdige taken. De snelheid van elk antwoord hangt af van de backend die voor dat verzoek is gekozen. [Ollama-verbindingen in Open WebUI](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

**Lagen verdelen** spreidt één model over meerdere computers. Voor één antwoord gaan tussenresultaten over het netwerk terwijl opeenvolgende groepen lagen elk token verwerken. Door een trage worker of een verbinding met hoge latentie moet de gebruiker bij elke overdracht wachten. **Tensorparallellisme** verdeelt bewerkingen binnen lagen over workers en vereist frequente communicatie. Gelijkwaardige processors en betrouwbare bekabelde verbindingen vormen een beter uitgangspunt voor deze opzet. [RPC-backend van llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Benchmarks van twee projecten laten zien waarom het aantal apparaten op zichzelf weinig zegt. Vergelijk de metingen *binnen* elke test. De projecten gebruikten verschillende modellen, inferentie-engines en hardware.

| Project en model | Gegenereerde tokens per seconde |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, via USB | Twee telefoons: **2.57**. Vijf telefoons: **1.66**. Met de extra apparaten steeg ook de laadtijd bij een koude start van 6.6 naar 10.7 minuten. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 op Raspberry Pi 5-borden met 8 GB | Eén bord: **5.95**. Twee borden: **10.33**. Vier borden: **13.68**. Bij elke meting verwerkte het model 19 prompttokens en genereerde het 77 tokens. |

Met vijf telefoons had het model in totaal meer geheugen en lag de generatiesnelheid ongeveer 35% lager dan bij het snellere tweetal. Vier identieke Pi-borden genereerden per seconde ongeveer 2.3 keer zoveel tokens als één bord. Als een model op je snelste computer past, test dan eerst een tweede, zelfstandige taak. Als een model niet laadt, vergelijk dan een verdeling over bekabelde apparaten met een kleiner model of met offloading naar de CPU op je snelste computer. [Metingen van PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Metingen van Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

## Houd de toegang privé en meet het verbruik aan het stopcontact

**Controleer wie toegang heeft tot elke dienst.** Ollama luistert standaard op het loopbackadres en de lokale API vereist geen authenticatie. Bekijk op Linux welke sockets luisteren met `ss -ltnp`. Wil je buitenshuis toegang, maak dan een frontend met authenticatie bereikbaar via een privé-VPN en beperk de toegang tot de achterliggende modelservers. Houd experimentele llama.cpp-workers die RPC gebruiken weg van open netwerken en gevoelige gegevens. Controleer het geselecteerde model, eventuele terugval op een clouddienst, plug-ins en logbestanden voordat je privédocumenten verstuurt. [Standaardnetwerkinstellingen van Ollama](https://docs.ollama.com/faq) · [Authenticatie voor de Ollama-API](https://docs.ollama.com/api/authentication) · [Privacychecklist voor lokale AI](/articles/local-ai-privacy-boundary/)

**Probeer de telefoon als client.** Stel op de host een HTTPS-frontend met authenticatie in en laat de modelserver alleen op loopback luisteren. Verbind je telefoon met je privénetwerk, open de frontend in de browser van je telefoon, log in en kies hetzelfde lokale model. Stuur een onschuldige prompt, zoals ‘Noem drie bomen.’ Controleer of het verzoek in het logbestand van de host staat en of het antwoord op de telefoon verschijnt. [Privétoegang tot een lokale AI-server instellen (Engelstalig)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Meet het vermogen in rust en onder belasting aan het stopcontact.** Bij een voorbeeldtarief van $0.115/kWh kost een computer van 20 W die altijd aanstaat ongeveer **$20.15 per jaar** aan stroom. Een systeem dat aan het stopcontact gemiddeld 4 W opneemt en 4.5 tokens per seconde genereert, zou voor één miljoen uitvoertokens ongeveer **62 uur en $0.03** nodig hebben. Het voorbeeld gaat uit van continue generatie en laat de laadtijd van het model en de tijd in rust buiten beschouwing. Als de opstelling online blijft voor een handvol verzoeken per avond, weegt het stroomverbruik in rust zwaarder dan lage kosten per token.

Test op een afgedankte telefoon een lange taak met het scherm uit. Bij geheugendruk maakt Android geheugen vrij door processen met een lagere prioriteit te beëindigen. Als een worker halverwege een taak uitvalt, zegt een snelle score in een korte benchmark minder. [Geheugenbeheer in Android](https://developer.android.com/topic/performance/memory-management)

De staat van de accu heeft ook invloed op de beschikbaarheid. Bij een opgezwollen accu of een loskomend scherm is reparatie door de fabrikant of verantwoorde recycling aangewezen. Google Research beschreef een **proef met 20 telefoons** voor het beoordelen van opdrachten van studenten en een geplande installatie met 2000 telefoons bij UC San Diego. De onderzoekers gebruikten uitgebouwde moederborden en verwijderden de accu’s voor gebruik in het datacenter. De beoordelingsproef levert gegevens op over hergebruik van onderdelen. De resultaten zeggen weinig over de snelheid van taalmodellen op een intacte telefoon. [Google Research over hergebruik van afgedankte telefoons](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Advies van Google bij een opgezwollen accu](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Houd het extra apparaat als een model nu wel past, twee taken eerder klaar zijn of de grotere computer in slaapstand blijft terwijl een kleiner apparaat licht werk doet.** Noteer voor en na de wijziging dezelfde prompt, de lengte van de uitvoer en de waarde op de stroommeter. Met die drie controles bepaal je of een kabel of meer geheugen een zinvolle volgende upgrade is, of dat je het bij je huidige opstelling houdt.

## Bronnen

- [RepoChad, ‘Gooi je oude telefoon niet weg, voeg hem toe aan je lokale AI’ (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Benchmarkmethoden en resultaten van PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Test van Distributed Llama met één, twee en vier borden](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Benchmarkdocumentatie van llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, ‘Een computerplatform met een lage CO₂-uitstoot op basis van afgedankte telefoons’](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
