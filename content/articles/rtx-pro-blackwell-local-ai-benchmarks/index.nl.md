---
title: "NVIDIA RTX PRO Blackwell-benchmarks voor lokale AI: 16 tot 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Vergelijk vijf RTX PRO Blackwell-GPU’s voor lokale chat, videogeneratie en gelijktijdig actieve programmeeragents. Bekijk waar 24, 32, 48 en 96 GB VRAM verschil maken."
genre: ["AI-hardware", "Lokale AI"]
tags: ["NVIDIA RTX PRO Blackwell", "GPU-benchmarks", "VRAM", "programmeeragents", "videogeneratie", "tijd tot het eerste token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Vijf RTX PRO Blackwell-kaarten vergeleken op geheugencapaciteit, van 16 GB op de 2000 tot 96 GB op de 6000."
coverCaption: ""
---

Voor een werkstation voor lokale chat en videogeneratie zou ik het bij de **RTX PRO 4500 met 32 GB** houden. De kaart met 24 GB kon al een model met 27 miljard parameters op 4-bitprecisie draaien. Op de kaart met 32 GB paste de 8-bitversie en werden alle negen videotaken voltooid. Met 48 GB paste geen extra model uit de testset van acht, maar steeg het aantal gelijktijdig actieve programmeeragents van **negen naar 16**. [Benchmarks van Alex Ziskind](#references)

Welke kaart je kiest, hangt af van wat er tegelijk in het geheugen moet passen. Voor één gebruiker stem je de kaart af op je model of je zwaarste rendertaak. Houd bij een gedeelde server rekening met het geheugen voor zowel gesprekken als modelgewichten. Een modelserver deelt één kopie van de gewichten tussen gebruikers. Elk actief gesprek heeft eigen geheugen nodig voor de prompt en het antwoord.

## Hoeveel geheugen heeft een programmeeragent nodig?

Een programmeeragent leest bestanden, roept tools aan en gebruikt de resultaten in latere gespreksbeurten. Elke open sessie houdt de gespreksstatus bij in het GPU-geheugen. De **Agent Headroom**-test speelde op vijf kaarten dezelfde opgenomen programmeersessie af met hetzelfde 9B-model, inclusief de toolaanroepen. Elke agent kreeg ruimte voor maximaal 64.000 tokens aan context. Een agent telde alleen mee als alle gespreksbeurten waren voltooid. [Benchmark voor programmeeragents](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

De grootste kaart had zes keer zoveel totaal geheugen als de kleinste en ondersteunde **19 keer zoveel agents**. Op elke kaart nam het model één keer ruimte in. Het geheugen boven op dat vaste verbruik bood plaats aan meer sessies. Die sessies deelden nog steeds de rekenkracht en geheugenbandbreedte. Bij de twee geteste belastingen genereerde een agent op de 4500 sneller tekst dan een agent op de 6000, terwijl de 6000 tegelijk 29 agents meer bediende.

| RTX PRO-model en VRAM | Agents die alle gespreksbeurten voltooiden | Uitvoersnelheid per agent bij die belasting |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Niet gerapporteerd |
| **4000 · 24 GB** | 5 | Niet gerapporteerd |
| **4500 · 32 GB** | 9 | Ongeveer 61 tokens/s |
| **5000 · 48 GB** | 16 | Niet gerapporteerd |
| **6000 Max-Q · 96 GB** | 38 | Ongeveer 19 tokens/s |

{{< figure src="agent-capacity.webp" alt="Het aantal gelijktijdig actieve agents dat alle gespreksbeurten voltooit, loopt op de vijf RTX PRO-kaarten op van 2 naar 5, 9, 16 en 38." caption="Voltooide sessies met één gedeeld 9B-model en een contextvenster van 64K per agent." >}}

## Waarom gebruikers ook bij een geladen model moeten wachten

**Tijd tot het eerste token** is de wachttijd tussen het versturen van een verzoek en de ontvangst van het eerste stukje antwoord. Bij 64 gelijktijdige verzoeken aan vLLM stuurde elke gebruiker 1.024 tokens en vroeg er 256 terug. Met Gemma 4 31B daalde de wachttijd tot het eerste token van **29 seconden op de 5000 met 48 GB naar 2,3 seconden op de 6000 met 96 GB**. Voor een team dat aan een terminal wacht, wegen die 26,7 seconden zwaarder dan de snelheid waarmee de rest van een kort antwoord verschijnt. [Benchmark voor gedeelde servers](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

De kaart met 32 GB laat met een ander model zien hoe een wachtrij ontstaat. Na het laden van het 27B-model had de 4500 in zijn key-value-cache (KV-cache) ruimte voor ongeveer **65.000 tokens**. De cache bewaart sleutels en waarden van eerdere tokens, zodat het model die niet bij elke stap opnieuw hoeft te berekenen. Als alle 64 verzoeken tegelijk hun volledige lengte bereikten, zouden ze samen **81.920 tokens** tellen, oftewel 64 × (1.024 + 256). Alleen al de prompts telden samen 65.536 tokens, dicht bij de afgeronde schatting van de cachecapaciteit. De wachttijd tot het eerste token liep op tot **24,2 seconden**. De druk op de cache helpt die vertraging te verklaren. Ook de rekenkracht en bandbreedte verschillen per kaart. Zie deze tijden als voorbeelden voor specifieke werklasten. Welke statistiek voor de wachttijd is gebruikt, hoeveel testruns er waren en welke cache-instellingen golden, is niet vermeld. [Uitleg van vLLM over de KV-cache](https://docs.vllm.ai/en/latest/design/paged_attention/)

Voor een directe vergelijking gebruiken de tabel en grafiek hieronder **Gemma 4 31B** op beide kaarten.

| RTX PRO-model en VRAM | Tijd tot het eerste token bij 64 verzoeken |
|---|---:|
| **5000 · 48 GB** | 29 seconden |
| **6000 Max-Q · 96 GB** | 2,3 seconden |

{{< figure src="first-token-wait.webp" alt="Wachttijd tot het eerste token met Gemma 4 31B bij 64 verzoeken: 29 seconden op de PRO 5000 en 2,3 seconden op de PRO 6000." caption="Beide kaarten draaiden hetzelfde model met dezelfde verzoeklengtes. Kortere balken betekenen minder wachttijd." >}}

## Waar 24 GB en 32 GB verschil maken voor één taak

Controleer voor interactieve chat eerst of het model **volledig op de GPU past**. Alle vijf kaarten draaiden in hetzelfde Dell Precision-werkstation met een Xeon-processor en 128 GB systeemgeheugen. De kaart met 96 GB was de RTX PRO 6000 Blackwell Max-Q Workstation Edition. Een testrun met Qwen 27B op 4-bitprecisie vergde ongeveer 16,6 GB. Bij de RTX PRO 2000 met 16 GB nam de CPU een deel van het werk over. Op de RTX PRO 4000 met 24 GB paste het volledige model. De uitvoersnelheid steeg van **12,9 naar 32,3 tokens per seconde**, ongeveer 2,5 keer zo snel. De kaart met 96 GB haalde bij dezelfde chattaak ongeveer 80 tokens per seconde. [Benchmark voor één gebruiker](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| RTX PRO-model en VRAM | Waar het 4-bitmodel draaide | Uitvoersnelheid van Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU en CPU | 12,9 tokens/s |
| **4000 · 24 GB** | Alleen GPU | 32,3 tokens/s |
| **6000 Max-Q · 96 GB** | Alleen GPU | Ongeveer 80 tokens/s |

{{< figure src="chat-output.webp" alt="Voor één gebruiker haalt Qwen 27B op drie RTX PRO-GPU’s 12,9, 32,3 en ongeveer 80 tokens per seconde." caption="Eén chatsessie op 4-bitprecisie. Bij de kaart met 16 GB nam de CPU een deel van het werk over." >}}

### Wat levert de overstap van 32 GB naar 48 GB op?

In de vergelijking met **llama.cpp** pasten op beide kaarten dezelfde zes van de acht geteste modellen. De 5000 met 48 GB verwerkte de prompt sneller en genereerde ook sneller een antwoord. Welk model bij elk percentage hoort, is niet vermeld. Het volgende model in de testset vergde ongeveer 60 GB. Bij een hypothetische werklast van 40 GB zou de kaart met 48 GB een duidelijk voordeel in capaciteit hebben. Lees meer over precisie en context in de [hardwaregids voor Qwen op 32 GB](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Inferentiefase | Snelheidswinst van de 5000 ten opzichte van de 4500 |
|---|---:|
| **Promptverwerking** | Ongeveer 30% |
| **Antwoordgeneratie** | Ongeveer 44% |

{{< figure src="phase-speed.webp" alt="De PRO 5000 met 48 GB verwerkt prompts ongeveer 30% sneller en genereert uitvoer ongeveer 44% sneller dan de PRO 4500 met 32 GB." caption="Elk percentage vergelijkt dezelfde fase op beide kaarten. Een 44% hogere generatiesnelheid verkort de totale taakduur met minder dan 44%." >}}

### Welke kaart voltooit alle negen videoclips?

Bij videogeneratie is het duidelijker of een kaart slaagt. De test met **LTX 2.5** in ComfyUI combineerde drie resoluties met speelduur van 5, 10 en 20 seconden. Een clip telde alleen mee als de volledige taak op de kaart draaide. De kaart met 16 GB genereerde aanvankelijk een clip in 720p door gegevens uit het systeemgeheugen te streamen. Toen die uitwijkmogelijkheid werd uitgeschakeld, bleek het GPU-geheugen onvoldoende. [Benchmark voor videogeneratie](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Voltooide clips op alleen de GPU | Wat veranderde |
|---|---:|---|
| **2000 · 16 GB** | 0 van 9 | Zelfs de kleinste taak vergde meer GPU-geheugen dan beschikbaar was. |
| **4000 · 24 GB** | 6 van 9 | Drie taken vergden nog steeds meer geheugen dan beschikbaar was. |
| **4500 · 32 GB** | 9 van 9 | Een clip van 20 seconden in 1080p genereren duurde bijna negen minuten. |

{{< figure src="gpu-only-clips.webp" alt="Aantal van de negen videotaken dat volledig op de GPU werd voltooid: nul op de PRO 2000, zes op de 4000 en negen op de 4500." caption="Drie resoluties en drie cliplengtes in ComfyUI. Een clip telde alleen mee als de generatie volledig op de GPU plaatsvond." >}}

Als je regelmatig clips van 20 seconden maakt, test dan vóór aankoop met zo’n clip. De negen minuten gelden voor één clip. Het aantal voltooide taken laat zien welke kaarten de volledige reeks afwerkten. De tijden voor de overige combinaties van resolutie en cliplengte zijn niet vermeld.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Hoeveel energie kost een voltooide taak?

**Tokens per joule** geeft aan hoeveel tekst een GPU genereert met een bepaalde hoeveelheid energie. Bij 9B-chat voor één gebruiker haalden de vier kleinere kaarten **76 tot 79 tokens per joule**, tegenover **51** op de 6000. Bij die waarden kosten 1.000 uitvoertokens ongeveer **13 joule** op de kleinere kaarten en **20 joule** op de 6000. Deze cijfers betreffen het energieverbruik van de GPU-kaart, gemeten met NVIDIA SMI. Een meter aan het stopcontact zou ook het verbruik van de CPU en ventilatoren en de verliezen in de voeding meenemen. [Energiebenchmark](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Definities van NVIDIA voor het vermogensverbruik van de GPU-kaart](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Bij een belasting van 64 gebruikers haalden de vier kleinere kaarten ongeveer 15 tokens per joule, tegenover ongeveer 10 op de 6000. De 4500 had het laagste gerapporteerde GPU-energieverbruik per voltooide afbeelding of clip. De 2000 voltooide geen clips volledig op de GPU, waardoor een vergelijking van alle vijf kaarten in joules voor dezelfde clip op alleen de GPU misleidend zou zijn.

| Energie-efficiëntie van de GPU-kaart | RTX PRO 2000 tot en met 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **9B-chat voor één gebruiker** | 76–79 tokens/J | 51 tokens/J |
| **Verzoeken van 64 gebruikers** | Ongeveer 15 tokens/J | Ongeveer 10 tokens/J |

{{< figure src="energy-efficiency.webp" alt="Energie-efficiëntie van de GPU’s bij chat voor één gebruiker en bij verzoeken van 64 gebruikers, gemeten in uitvoertokens per joule voor elke groep kaarten." caption="Hogere waarden betekenen meer tekst per joule aan GPU-energie. Het bereik van 76–79 omvat de vier kleinere kaarten." >}}

Weeg voor een gedeelde dienst het energieverbruik per antwoord af tegen de wachttijd die je gebruikers acceptabel vinden. Voor een clip die ’s nachts mag renderen gelden andere deadlines dan voor een programmeerassistent die een editor blokkeert.

## Wat valt er verder uit de metingen af te leiden?

**Voor twee kaarten met 48 GB komt de schatting uit op 32 agentsessies. Eén kaart met 96 GB voltooide er 38.** Stel dat elke 5000 een eigen kopie van het 9B-model draait en de verzoeken gelijk over beide kaarten worden verdeeld. Een verdubbeling van de 16 gemeten sessies komt uit op naar schatting 32 voltooide sessies voor de twee kaarten samen. De 6000 voltooide er zelfstandig 38, zes meer, oftewel ongeveer 19% boven de schatting. De opgenomen sessie is alleen afgespeeld op configuraties met één kaart. Eén model dat over beide kaarten is verdeeld, vormt een andere configuratie.

| Configuratie voor het afspelen van de opgenomen sessie met het 9B-model | Sessies | Grondslag |
|---|---:|---|
| **Eén 5000 met 48 GB** | 16 | Gemeten |
| **Twee 5000-kaarten met elk 48 GB** | 32 | Geschat, 16 per onafhankelijke modelkopie |
| **Eén 6000 Max-Q met 96 GB** | 38 | Gemeten |

{{< figure src="agent-deployment-options.webp" alt="Op één kaart met 48 GB voltooiden 16 agents alle gespreksbeurten, op één kaart met 96 GB waren dat er 38. Voor twee onafhankelijk draaiende kaarten met elk 48 GB is de schatting 32." caption="De gearceerde balk geeft een schatting weer. De wachttijd in de rij, het stroomverbruik en de snelheid per agent moeten voor de configuratie met twee kaarten nog worden getest." >}}

**Een 44% hogere uitvoersnelheid bespaart minder dan 44% van je tijd.** Stel dat een taak op de 4500 50 seconden nodig heeft om de prompt te verwerken en 50 seconden om het antwoord te genereren. Als de gemeten snelheidswinsten van 30% en 44% ook voor jouw model gelden, duurt hetzelfde werk op de 5000 ongeveer **73 seconden** (50 ÷ 1,30 voor de prompt plus 50 ÷ 1,44 voor het antwoord). Zonder wachttijd in de rij of laadtijd van het model is de besparing ongeveer 27 seconden. Meet beide fasen van je eigen taak voordat je de kosten van de upgrade afweegt.

**Reken bij deze teksttaken op grofweg de helft meer GPU-energie per token op de 6000.** Energie per token is het omgekeerde van tokens per joule. Bij evenveel uitvoertokens uit hetzelfde 9B-model komt 76–79 gedeeld door 51 neer op **49–55% meer GPU-energie** op de 6000. De cijfers voor 64 gebruikers geven een vergelijkbare schatting: 15 ÷ 10, oftewel ongeveer **50% meer**. De kortere wachttijd tot het eerste token blijft van waarde voor een drukbezet team. De berekening laat de prijs van elektriciteit en de uren zonder belasting buiten beschouwing.

## Welke RTX PRO zou ik kiezen?

Voor **één chatsessie met een 27B-model op 4-bitprecisie** zou ik de 4000 met 24 GB kiezen. Voor **chat op 8-bitprecisie en de volledige reeks videotaken** zou ik de 4500 met 32 GB kiezen. De 5000 met 48 GB is zinvol als een specifieke werklast de grens van 32 GB overschrijdt of als tien tot 16 agents tegelijk de opgenomen testsessie moeten voltooien. Binnen deze groep kwam de 6000 met 96 GB tot zijn recht bij de Gemma-test met 64 gebruikers en bij modellen die te groot zijn voor 48 GB.

Noteer vóór je aankoop hoeveel tokens je langste prompt telt, hoeveel sessies er op piekmomenten tegelijk actief zijn en hoeveel seconden je gebruikers op de eerste tekst willen wachten. Test die combinatie met het model en de precisie die je wilt gebruiken. Voeg voor video je langste clip toe en controleer of de renderer systeemgeheugen gebruikte. Houd het modelbestand, de runtimeversie en de cacheprecisie bij herhaalde testruns gelijk. Voor de vergelijking van de vijf kaarten zijn die gegevens en de variatie tussen testruns niet beschikbaar. Kies de kleinste kaart die je deadline haalt.

### Bekijk de geteste GPU-modellen op Amazon

Controleer de hoeveelheid VRAM en de uitvoering op de productpagina, vooral bij de **5000 met 48 GB** en de **6000 Max-Q**. Als Amazon-partner verdien ik aan in aanmerking komende aankopen.

| RTX PRO Blackwell | Productpagina op Amazon VS |
|---|---|
| **2000** | [RTX PRO 2000 met 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000 met 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500 met 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000 met 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition met 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Bronnen {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Gepubliceerd op 28 november 2026. Werkstationconfiguratie, werklasten en metingen voor de tabellen en grafieken. PNY leverde hardware voor de vergelijking.
- [Specificaties van NVIDIA RTX PRO-desktop-GPU’s](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Productaanbod en geheugencapaciteiten.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Hoe het attentiemechanisme sleutels en waarden in het GPU-geheugen organiseert.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definities voor vermogensmetingen van de GPU-kaart.
