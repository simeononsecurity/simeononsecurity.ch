---
title: "Welke oude laptops, pc’s en telefoons zijn nog bruikbaar voor privé-AI?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Verdeel met llama.cpp RPC een model over twee computers, vergelijk de mogelijkheden van Ollama en meet op reservehardware de snelheid van promptverwerking, de vrije geheugenruimte en het stroomverbruik."
genre: ["Lokale AI", "Thuislab"]
tags: ["lokale inferentie", "hergebruikte hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Een telefoon stuurt een chatverzoek naar een desktop, terwijl een laptop een aparte transcriptietaak uitvoert."
coverCaption: ""
---

**Eén model op twee computers?** Draai `llama-server` op de computer met het modelbestand en een llama.cpp RPC-worker op de andere. De worker bewaart een deel van het model en voert berekeningen uit op zijn eigen hardware. Bij de standaardversie van Ollama geeft een tweede server je een extra bestemming voor een volledig verzoek. Laat je keuze afhangen van wat je tekortkomt: geheugenruimte voor één model, tijd om een lange prompt te verwerken of capaciteit voor een tweede gebruiker.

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

### Hoeveel extra geheugen levert een tweede computer op?

Neem **Qwen2.5-14B-Instruct** als rekenvoorbeeld. Het GGUF-bestand in Q4_K_M neemt 8,99 GB op schijf in, ongeveer 8,37 GiB. Alleen al voor het bestand komt een GPU met 8 GiB tekort. Meet om te beginnen op elke computer afzonderlijk het vrije VRAM en het vrije systeemgeheugen. Op een apparaat met gedeeld geheugen gebruiken de CPU en GPU dezelfde geheugenpool. Als je beide meetelt, lijkt de capaciteit dubbel zo groot. [Groottes van gekwantiseerde bestanden](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

De contextlengte bepaalt mede hoeveel geheugen je nodig hebt. Dit model heeft 48 lagen, acht key/value-koppen en 128 waarden per kop (5.120 verborgen dimensies gedeeld door 40 attention-koppen). Met 16-bits sleutels en waarden kost één token in de cache ongeveer **192 KiB**: twee arrays × 48 lagen × acht koppen × 128 waarden × twee bytes. Voor één sequentie vragen 2.048 tokens ongeveer 0,375 GiB aan cache. Bij 8.192 tokens heeft de cache 1,5 GiB nodig. Tel de bestandsgrootte erbij op en je komt uit op voorlopige schattingen van **8,75 GiB en 9,87 GiB**, exclusief rekenbuffers, overige geheugentoewijzingen en het besturingssysteem. Andere modellen en cacheformaten veranderen de berekening. [Qwen-modelconfiguratie](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Met 6 GiB vrij GPU-geheugen op een desktop en 4 GiB vrij op een worker blijft in het voorbeeld met de langere context slechts ongeveer 0,13 GiB over. Probeer een kortere context of plaats een deel van de lagen in het systeemgeheugen van de host en meet vervolgens opnieuw. Bij een ThinkPad W530 met 32 GB DDR3, een Quadro K2000M met 2 GB en een SSD speelt een andere vraag. Begin met inferentie op de CPU en noteer de snelheid van promptverwerking en uitvoergeneratie. Controleer of je runtime de Quadro weergeeft voordat je VRAM meerekent. Als de CPU lange documenten te traag verwerkt voor een chatgesprek, probeer dan eerst ’s nachts een samenvatting te laten maken voordat je de laptop als RPC-worker toevoegt. [ThinkPad-configuratie van een lezer](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="De gewichten van Qwen2.5-14B en de F16-cache vragen ongeveer 8,75 GiB bij 2.048 tokens en 9,87 GiB bij 8.192 tokens, exclusief rekenbuffers." >}}

## Start een lokale chat op de krachtigste computer

Gebruik de officiële llama.cpp-build voor je besturingssysteem en hardware. Kies een klein **op instructies afgestemd GGUF-bestand** met een licentie die jouw gebruik toestaat. GGUF verpakt het model voor compatibele runtimes. Zorg dat `llama-server` in je PATH staat en start het lokale modelbestand vanuit een terminal. [Serverdocumentatie van llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Met de standaardinstellingen luistert de server op het loopbackadres. Open het lokale adres dat bij het opstarten verschijnt in een browser **op dezelfde computer** en stuur een korte prompt. Stop de server die op de voorgrond draait met `Ctrl+C` voordat je dezelfde GPU benchmarkt. Als het model onvoldoende geheugen heeft, start je de server opnieuw met een kleiner model of beperk je de context met `llama-server -m /path/to/model.gguf -c 2048` tot 2048 tokens. Houd binnen die limiet ruimte vrij voor zowel de prompt als het antwoord.

### Sluit een tweede computer aan op llama-server

Gebruik twee vertrouwde computers met dezelfde llama.cpp-revisie. De onderstaande opdrachten volgen de upstreamrevisie die op 28 november 2026 is gecontroleerd. Het zijn voorbeelden ter illustratie. Compileer op beide computers met `-DGGML_RPC=ON` en de backend voor de hardware, zoals `-DGGML_CUDA=ON` voor een ondersteunde NVIDIA-GPU. Het uitvoerbare bestand voor de worker heet in deze revisie `ggml-rpc-server`. Standaard stelt de worker ondersteunde accelerators beschikbaar. Als die ontbreken, stelt de worker een CPU-apparaat beschikbaar. Gebruik de CPU-worker om vrij systeemgeheugen te testen. Laat het GGUF-bestand op de hoofdhost staan. [RPC-bouw- en gebruikshandleiding voor deze revisie](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**Op de worker** voer je de volgende opdracht uit vanuit de buildmap. Controleer in het opstartlogboek of de listener op de loopbackinterface luistert en of de apparaatnaam en de hoeveelheid vrij geheugen overeenkomen met je verwachtingen. Met `-c` slaat de worker grote tensors op schijf op voor volgende laadbeurten. Gebruik een vertrouwde computer met voldoende ruimte voor de cache.

```bash
./bin/ggml-rpc-server -c
```

**Op de hoofdhost** stuur je een lokale poort door via SSH. Vervang `user@worker.example` door je SSH-aanmelding voor de worker. Laat deze terminal open. De SSH-verbinding transporteert het verkeer voor dit experiment via TCP. De RPC-listener blijft op de loopbackinterface van de worker luisteren. Het RPC-project noemt de backend experimenteel en ongeschikt voor open netwerken of gevoelige omgevingen. [Lokale poortdoorsturing via SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**In een tweede terminal op de hoofdhost** start je de server met RPC-ondersteuning en hetzelfde GGUF-bestand dat je lokaal hebt getest. Hier stelt `-c 2048` de contextlengte in. De laagmodus (layer mode) plaatst opeenvolgende delen van het model op de geselecteerde apparaten. De hoofdhost biedt de chatinterface aan.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Controleer bij het laden van het model of het opstartlogboek buffertoewijzingen op afstand vermeldt en of het geheugengebruik op de worker stijgt. Stuur dezelfde prompt als bij de test op één host. Als het externe apparaat ontbreekt, controleer dan de tunnel, beide builds en het opstartlogboek van de worker. Als een trage worker te veel lagen krijgt, controleer dan de volgorde van de apparaten en test een andere verhouding voor `--tensor-split`. Standaard bepaalt het beschikbare geheugen hoeveel elk apparaat krijgt. Vergelijk na elke wijziging de snelheid van promptverwerking en generatie. Dankzij een warme cache op de worker hoeven de reeds gecachte gewichten bij het laden niet opnieuw over de verbinding. Elk gegenereerd token blijft afhankelijk van de lagen op de worker. [Serveropties voor apparaten en modelverdeling](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### Wat verandert er als je liever Ollama gebruikt?

| Je hardware of werklast | Opstelling om te vergelijken |
|---|---|
| **Twee GPU’s in één computer** | De standaardversie van Ollama gebruikt bij voorkeur één GPU als het model daarop past en verdeelt grotere modellen over de beschikbare GPU’s op de host. Voer `ollama ps` uit terwijl het model geladen is om te zien hoe het over CPU en GPU is verdeeld. |
| **Twee computers, twee onafhankelijke verzoeken** | Draai op elke Ollama-server een volledig model. Stuur chatverzoeken naar de desktop en samenvattingsverzoeken naar de laptop, of gebruik hetzelfde model op beide servers om gebruikers tegelijk te bedienen. Als je een client op de andere server richt, verandert welke host antwoordt. |
| **Twee computers, één model dat te groot is** | De gedocumenteerde verdeling over meerdere GPU’s in de standaardversie van Ollama geldt voor één server. Gebruik llama.cpp RPC om een GGUF-model te verdelen, of vergelijk een Ollama-clusterfork van derden met je lokale referentiemeting. Het upstreamproject volgt inferentie over meerdere hosts als apart verzoek. |

Het verschil blijkt uit tests van een Ollama-clusterfork met twee GX10’s van elk 128 GB, gekoppeld via een verbinding van 200 Gb/s. GPT-OSS 120B paste op één computer. Met 512 prompttokens, 128 gegenereerde tokens en een ingestelde contextlengte van 32.768 tokens maten de beheerders **42,7 uitvoertokens/s op één host, 33,8 bij verdeling per laag en 58,1 met tensorparallellisme**. Koud laden duurde respectievelijk 18, 78 en 86 seconden. Een DeepSeek-model van 156 GB paste niet in het geheugen van één host en haalde 14,5 uitvoertokens/s met de lagen verdeeld over beide computers. Deze snelheden na het opwarmen zijn gemiddelden van drie runs, terwijl op de eerste computer ook een andere werklast draaide. Ethernet thuis en verschillende GPU’s vragen om een eigen test. [Ollama-FAQ over modelplaatsing](https://docs.ollama.com/faq) · [Upstreamverzoek voor meerdere hosts](https://github.com/ollama/ollama/issues/4643) · [Clusterfork en benchmarkomstandigheden](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Meet interactieve snelheid en batchdoorvoer apart

Als je al een llama.cpp-build en een lokaal model in GGUF-formaat hebt, meet de benchmarktool van het project de verwerking van de prompt en het genereren van uitvoer afzonderlijk. Vervang het voorbeeldpad hieronder. Dit gedocumenteerde voorbeeld gebruikt 512 prompttokens, 128 uitvoertokens en vijf herhalingen. [Opties voor llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Noteer de **snelheid van promptverwerking** (`pp`) en de **generatiesnelheid** (`tg`). Meet vervolgens bij je eigen verzoek de tijd vanaf verzending tot het eerste zichtbare token en de tijd vanaf verzending tot het volledige antwoord. Een model dat vier tokens per seconde genereert, heeft ongeveer 64 seconden nodig voor een antwoord van 256 tokens *vanaf het begin van de generatie*. Een lange prompt of een model dat eerst nog moet laden, verlengt de wachttijd tot het eerste woord. Vergelijk voor een nachtelijke wachtrij hoeveel bruikbare taken je per uur afrondt. Een snel antwoord met code die niet werkt, moet je alsnog opnieuw laten genereren.

### Meet hoe lang je gebruikers wachten

Houd het modelbestand, de kwantisatie, de context, de prompt en de gevraagde uitvoerlengte gelijk. Draai dezelfde werklast eerst op één host en daarna via het netwerk. Herhaal de test met een nieuwe prompt van vergelijkbare lengte, zodat de promptcache de verwerkingstijd van nieuwe tekst niet maskeert. Bewaar één koude run apart en neem daarna de mediaan van vijf warme runs. Noteer bij meerdere gebruikers zowel de totale doorvoer als de wachttijd per gebruiker. [Observatie van een lezer over promptverwerking](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Meting | Hoe je de uitkomst leest |
|---|---|
| **Tijd tot het eerste token** | De tijd tussen het versturen van het verzoek en de eerste tekst in de stream. Koud laden, een wachtrij en een lange prompt verlengen elk de wachttijd. |
| **Prompt- en uitvoertokens/s** | Deel in Ollama voor een prompt die volledig buiten de cache valt `prompt_eval_count` door `prompt_eval_duration`. Deel voor de uitvoer `eval_count` door `eval_duration`. Vermenigvuldig in beide gevallen de uitkomst met één miljard, omdat de tijden in nanoseconden staan. |
| **Piekgeheugen en swap** | Noteer per apparaat het piekgebruik van RAM en VRAM en de swapactiviteit tijdens het genereren. PhoneBorg meldde dat er 14,5 GB nodig was en in totaal 15,1 GB vrij was op twee telefoons. Toen één telefoon 1–2,5 GB naar swap verplaatste, daalde de generatiesnelheid van 2,4 naar 0,26 tokens/s. |
| **Koud laden, warm herladen en energie** | Noteer de laadtijden apart in seconden. Bij 1 Gb/s kost het versturen van 8 GiB zelfs op volle lijnsnelheid ongeveer 69 seconden, exclusief protocoloverhead. Meet voor het energieverbruik per voltooide taak beide computers aan het stopcontact tijdens dezelfde werklast. |

Stel dat een document 4.000 nieuwe prompttokens bevat en het antwoord 200 tokens telt. Bij 100 prompttokens/s en 10 uitvoertokens/s duurt het lezen 40 seconden en het schrijven 20 seconden. Verdubbeling van de uitvoersnelheid scheelt 10 seconden. Verdubbeling van de promptverwerkingssnelheid scheelt 20 seconden. Beide schattingen laten wachtrij- en laadtijd buiten beschouwing. In Ollama geeft `load_duration` de laadtijd aan. Meet bij een streamingverzoek aan de clientkant de tijd tot het eerste token. [Ollama-velden voor tijdsmetingen](https://docs.ollama.com/api/generate) · [Metingen van PhoneBorg bij geheugendruk](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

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

### Drie toepassingen voor reservehardware

**Een oudere GPU in een tweede pc.** Een eigenaar draaide Qwen2.5-72B-Instruct Q3_K_M verdeeld over een RTX 3090 en een RTX 3060 via gigabit-ethernet. De eigenaar meldde 20,7 GB op de 3090, 10,5 GB op de 3060, ongeveer 4,3 GB die uitweek naar het CPU-geheugen en 3,76 gegenereerde tokens/s. Zodra de generatie begint, duurt het schrijven van 200 tokens daarmee ongeveer 53 seconden. In het hoofdbericht vermeldde de eigenaar geen promptlengte of serverrevisie waarmee de test te reproduceren is. Zie dit als een voorbeeld van hoe een model op verschillende soorten hardware past. [Opstelling van de eigenaar met een 3090 en 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Een mixture-of-experts-model biedt een ander experiment met modelplaatsing. Houd attention en de bijbehorende cache op de snellere host en test wat er gebeurt als je de gewichten van geselecteerde experts naar de tragere worker verplaatst, mits je build plaatsing per tensor ondersteunt. Gebruik dezelfde prompts en noteer zowel de snelheid van promptverwerking als die van uitvoergeneratie. Bij de suggestie ontbraken een gemeten snelheidswinst en een geverifieerde tensortoewijzing voor een specifiek GGUF-bestand. [Discussie over de plaatsing van experts](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Een telefoon als modelworker.** De clusterrelease van PrivateLM gebruikt een Android-apparaat als coördinator en koppelt ondersteunde telefoons of tablets als workers. De ontwikkelaar meldt ongeveer 4–5 tokens/s voor een 26B-model verdeeld over vier apparaten. Het RAM van de telefoon, de limieten van de app en de gekozen kwantisatie bepalen wat past. Meet op een telefoon met slechts 1 GB RAM eerst een spraak- of camerataak afzonderlijk. Een eigenaar meldde dat zulke taken al bijna al het beschikbare geheugen gebruikten. [PrivateLM-clusterrelease](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Verslag van een eigenaar van een telefoon met weinig geheugen](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Wil je dit met 2 Android-telefoons proberen? Volg de [PrivateLM-handleiding voor het koppelen, laden en controleren van het aandeel per telefoon](/articles/run-one-llm-on-two-android-phones/).

**Een telefoon om prompts sneller te verwerken.** De gespecialiseerde fork van Backburner koppelde een Mac met een M4 Pro en 24 GB geheugen via USB-C met 10 Gb/s aan een iPhone 17 Pro Max. Bij een opgeslagen context van 16k tokens mat het project 18,8 seconden voor de Mac om een toevoeging van 2.000 tokens te verwerken en 13,1 seconden met de telefoon erbij. In een afzonderlijke generatietest bij een context van 27k–33k tokens lagen de snelheden op 25,0 en 25,1 tokens/s. Wie een lang document reviseert, hoeft zo minder lang op het eerste woord te wachten. [Testomstandigheden en resultaten van Backburner](https://github.com/StayLameBro/backburner#results)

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
