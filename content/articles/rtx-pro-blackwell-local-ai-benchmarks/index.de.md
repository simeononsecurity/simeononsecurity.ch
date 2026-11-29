---
title: "NVIDIA RTX PRO Blackwell im Benchmark für lokale KI: 16 bis 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Fünf RTX PRO Blackwell GPUs im Vergleich bei lokalem Chat, Videogenerierung und parallelen Coding-Agenten. Wo 24, 32, 48 und 96 GB VRAM das Ergebnis verändern."
genre: ["KI-Hardware", "Lokale KI"]
tags: ["NVIDIA RTX PRO Blackwell", "GPU-Benchmarks", "VRAM", "Coding-Agenten", "Videogenerierung", "Zeit bis zum ersten Token", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Fünf RTX PRO Blackwell Grafikkarten im Vergleich nach Speicherkapazität, von 16 GB bei der 2000 bis 96 GB bei der 6000."
coverCaption: ""
---

Für eine Workstation mit lokalem Chat und Videogenerierung würde ich bei der **RTX PRO 4500 mit 32 GB** bleiben. Schon die Karte mit 24 GB kam mit einem Modell mit 27 Milliarden Parametern bei 4 Bit Präzision zurecht. Auf die 32-GB-Karte passte die 8-Bit-Version, und sie schloss alle neun Videoaufträge ab. Mit 48 GB passte kein weiteres der acht getesteten Modelle in den GPU-Speicher, doch die Zahl der gleichzeitig bedienten Coding-Agenten stieg von **neun auf 16**. [Benchmarks von Alex Ziskind](#references)

Für die Kaufentscheidung zählt, was gleichzeitig in den Speicher passen muss. Für die Einzelnutzung richten Sie die Kartenauswahl nach Ihrem Modell oder dem anspruchsvollsten Renderauftrag. Für einen gemeinsam genutzten Server kalkulieren Sie den Speicherbedarf der Unterhaltungen zusätzlich zu den Modellgewichten ein. Ein Modellserver nutzt für alle Benutzer eine gemeinsame Kopie der Gewichte. Jede aktive Unterhaltung braucht weiterhin Speicher für ihren eigenen Prompt und ihre Antwort.

## Wie viel Speicher braucht ein Coding-Agent?

Ein Coding-Agent liest Dateien, ruft Werkzeuge auf und verwendet die Ergebnisse in späteren Interaktionsrunden. Jede offene Sitzung hält ihren Gesprächszustand im GPU-Speicher. Der Test **Agent Headroom** spielte eine aufgezeichnete Coding-Sitzung samt Werkzeugaufrufen auf fünf Karten mit demselben 9B-Modell nach. Pro Agent standen bis zu 64.000 Token Kontext zur Verfügung. Ein Agent zählte nur, wenn er jede Runde abschloss. [Benchmark für Coding-Agenten](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Im Vergleich zur kleinsten Karte unterstützte die größte bei sechsmal so viel Gesamtspeicher **19-mal so viele Agenten**. Das Modell belegte auf jeder Karte nur einmal Speicher. Der darüber hinaus verfügbare Speicher bot Platz für weitere Sitzungen. Diese Sitzungen teilten sich weiterhin Rechenleistung und Speicherbandbreite. Bei den jeweils getesteten Lasten erzeugte ein Agent auf der 4500 schneller Text als ein Agent auf der 6000, doch die 6000 bediente 29 Agenten mehr gleichzeitig.

| RTX PRO Modell und VRAM | Agenten mit Abschluss aller Runden | Ausgaberate pro Agent bei dieser Last |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Keine Angabe |
| **4000 · 24 GB** | 5 | Keine Angabe |
| **4500 · 32 GB** | 9 | Ca. 61 Token/s |
| **5000 · 48 GB** | 16 | Keine Angabe |
| **6000 Max-Q · 96 GB** | 38 | Ca. 19 Token/s |

{{< figure src="agent-capacity.webp" alt="Auf fünf RTX PRO Karten steigt die Zahl der parallel laufenden Agenten, die alle Runden abschließen, von 2 auf 5, 9, 16 und 38." caption="Abgeschlossene Sitzungen mit einem gemeinsam genutzten 9B-Modell und einem Kontextfenster von 64K pro Agent." >}}

## Warum Benutzer auch bei geladenem Modell warten

Die **Zeit bis zum ersten Token** misst, wie lange es vom Absenden einer Anfrage bis zum Eintreffen des ersten Teils der Antwort dauert. Bei 64 gleichzeitigen Anfragen an vLLM sendete jeder Benutzer 1.024 Token und forderte 256 Token als Antwort an. Mit Gemma 4 31B sank die Wartezeit bis zum ersten Token von **29 Sekunden auf der 5000 mit 48 GB auf 2,3 Sekunden auf der 6000 mit 96 GB**. Für ein Team, das am Terminal wartet, sind diese 26,7 Sekunden wichtiger als das Tempo, mit dem der Rest einer kurzen Antwort erscheint. [Benchmark für gemeinsam genutzte Server](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Die Karte mit 32 GB veranschaulicht die Wartezeit in der Warteschlange anhand eines anderen Modells. Nach dem Laden des 27B-Modells hatte die 4500 in ihrem Key-Value-Cache (KV-Cache) Platz für etwa **65.000 Token**. Der Cache speichert Schlüssel und Werte früherer Token, damit das Modell sie nicht bei jedem Schritt neu berechnen muss. Wenn alle 64 Anfragen gleichzeitig ihre volle Länge erreichten, ergäbe das insgesamt **81.920 Token**, also 64 × (1.024 + 256). Schon die Prompts allein umfassten 65.536 Token und lagen damit nahe am gerundeten Schätzwert für den Cache. Die Wartezeit bis zum ersten Token betrug **24,2 Sekunden**. Die hohe Auslastung des Caches erklärt einen Teil der Verzögerung. Die Karten unterscheiden sich auch in Rechenleistung und Speicherbandbreite. Diese Zeiten dienen als Beispiele für konkrete Lastfälle. Die genaue Latenzkennzahl, die Zahl der Testläufe und die Cache-Einstellungen sind nicht angegeben. [Erklärung des KV-Caches in der vLLM-Dokumentation](https://docs.vllm.ai/en/latest/design/paged_attention/)

Für einen direkten Vergleich beziehen sich die folgende Tabelle und das Diagramm bei beiden Karten auf **Gemma 4 31B**.

| RTX PRO Modell und VRAM | Zeit bis zum ersten Token bei 64 Anfragen |
|---|---:|
| **5000 · 48 GB** | 29 Sekunden |
| **6000 Max-Q · 96 GB** | 2,3 Sekunden |

{{< figure src="first-token-wait.webp" alt="Wartezeit bis zum ersten Token bei 64 Anfragen mit Gemma 4 31B: 29 Sekunden auf der PRO 5000 und 2,3 Sekunden auf der PRO 6000." caption="Beide Karten liefen mit demselben Modell und denselben Anfragelängen. Kürzere Balken bedeuten kürzere Wartezeiten." >}}

## Wann 24 GB und 32 GB bei einem einzelnen Auftrag den Unterschied machen

Prüfen Sie bei interaktivem Chat zuerst, ob das Modell **vollständig in den GPU-Speicher passt**. Alle fünf Karten liefen in derselben Dell Precision Workstation mit Xeon-Prozessor und 128 GB Arbeitsspeicher. Die Karte mit 96 GB war die RTX PRO 6000 Blackwell Max-Q Workstation Edition. Ein Testlauf mit Qwen 27B in 4-Bit-Präzision benötigte etwa 16,6 GB. Bei der RTX PRO 2000 mit 16 GB übernahm die CPU einen Teil der Arbeit. Auf die RTX PRO 4000 mit 24 GB passte das gesamte Modell. Die Ausgaberate stieg von **12,9 auf 32,3 Token pro Sekunde**, also auf etwa das 2,5-Fache. Die Karte mit 96 GB erreichte bei derselben Chat-Aufgabe rund 80 Token pro Sekunde. [Benchmark für die Einzelnutzung](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| RTX PRO Modell und VRAM | Wo das 4-Bit-Modell lief | Ausgaberate mit Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU und CPU | 12,9 Token/s |
| **4000 · 24 GB** | Nur GPU | 32,3 Token/s |
| **6000 Max-Q · 96 GB** | Nur GPU | Ca. 80 Token/s |

{{< figure src="chat-output.webp" alt="Qwen 27B erreicht im Chat mit einem Benutzer auf drei RTX PRO GPUs 12,9, 32,3 und rund 80 Token pro Sekunde." caption="Eine Chatsitzung mit 4 Bit Präzision. Bei der Karte mit 16 GB musste die CPU einen Teil der Berechnungen übernehmen." >}}

### Was bringt der Wechsel von 32 GB auf 48 GB?

Im Vergleich mit **llama.cpp** passten dieselben sechs der acht getesteten Modelle auf beide Karten. Die 5000 mit 48 GB war sowohl beim Verarbeiten des Prompts als auch beim Generieren der Antwort schneller. Welches Modell der jeweiligen Prozentangabe zugrunde liegt, ist nicht angegeben. Das nächstgrößere Modell im Testfeld benötigte etwa 60 GB. Eine hypothetische Arbeitslast mit einem Speicherbedarf von 40 GB würde der Karte mit 48 GB einen klaren Kapazitätsvorteil verschaffen. Mehr zu Präzision und Kontext steht im [Hardware-Leitfaden für Qwen mit 32 GB](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Inferenzphase | Steigerung der Verarbeitungsrate der 5000 gegenüber der 4500 |
|---|---:|
| **Prompt-Verarbeitung** | Ca. 30% |
| **Antwortgenerierung** | Ca. 44% |

{{< figure src="phase-speed.webp" alt="Die PRO 5000 mit 48 GB verarbeitet Prompts mit einer etwa 30% höheren Rate und erzeugt Ausgaben mit einer etwa 44% höheren Rate als die PRO 4500 mit 32 GB." caption="Jeder Prozentwert vergleicht dieselbe Phase auf beiden Karten. Eine um 44% höhere Generierungsrate verkürzt die Dauer eines Auftrags um weniger als 44%." >}}

### Welche Karte stellt alle neun Videoclips fertig?

Bei der Videogenerierung zeigt sich deutlicher, welche Karte einen Auftrag abschließt. Der Test mit **LTX 2.5** in ComfyUI kombinierte drei Auflösungen mit Cliplängen von 5, 10 und 20 Sekunden. Ein Clip zählte nur, wenn der gesamte Auftrag auf der Karte lief. Die Karte mit 16 GB erzeugte zunächst einen Clip in 720p, indem sie Daten aus dem Arbeitsspeicher nachlud. Erst nach dem Abschalten dieser Ausweichlösung zeigte sich die Speichergrenze. [Benchmark zur Videogenerierung](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Ausschließlich auf der GPU fertiggestellte Clips | Ergebnis im Detail |
|---|---:|---|
| **2000 · 16 GB** | 0 von 9 | Schon der kleinste Auftrag überschritt den verfügbaren GPU-Speicher. |
| **4000 · 24 GB** | 6 von 9 | Drei Aufträge überschritten weiterhin die Speichergrenze. |
| **4500 · 32 GB** | 9 von 9 | Die Generierung eines 20-Sekunden-Clips in 1080p dauerte fast neun Minuten. |

{{< figure src="gpu-only-clips.webp" alt="Von neun Videoaufträgen liefen null auf der PRO 2000, sechs auf der 4000 und neun auf der 4500 vollständig auf der GPU." caption="Drei Auflösungen und drei Cliplängen in ComfyUI. Ein Clip zählte nur, wenn die gesamte Generierung auf der GPU lief." >}}

Wenn Sie regelmäßig 20-Sekunden-Clips erstellen, testen Sie vor dem Kauf mit einem solchen Clip. Die neun Minuten gelten für einen einzelnen Clip. Die Anzahl der abgeschlossenen Aufträge zeigt, welche Karten alle Kombinationen bewältigten. Für die übrigen Kombinationen aus Auflösung und Cliplänge liegen keine Zeitangaben vor.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Wie viel Energie braucht ein Auftrag bis zum Abschluss?

Die Kennzahl **Token pro Joule** gibt an, wie viel Text eine GPU mit einer bestimmten Energiemenge erzeugt. Im 9B-Chat mit einem Benutzer lieferten die vier kleineren Karten **76 bis 79 Token pro Joule**, die 6000 erreichte **51**. Bei diesen Werten benötigen 1.000 Ausgabetoken auf den kleineren Karten rund **13 Joule** und auf der 6000 rund **20 Joule**. Die Zahlen beziehen sich auf den mit NVIDIA SMI gemessenen Energieverbrauch der Grafikkarte. Ein Messgerät an der Steckdose würde auch den Verbrauch der CPU und der Lüfter sowie die Verluste des Netzteils erfassen. [Benchmark zum Energieverbrauch](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [NVIDIA-Definitionen zur Leistungsaufnahme der Grafikkarte](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Bei einer Last von 64 Benutzern lieferten die vier kleineren Karten rund 15 Token pro Joule, die 6000 rund 10. Die 4500 erzielte den niedrigsten angegebenen GPU-Energieverbrauch pro fertiggestelltem Bild oder Clip. Die 2000 stellte keinen Clip allein auf der GPU fertig. Ein Vergleich aller fünf Karten in Joule für denselben ausschließlich auf der GPU generierten Clip wäre deshalb irreführend.

| Energieeffizienz der Grafikkarte | RTX PRO 2000 bis 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **9B-Chat mit einem Benutzer** | 76–79 Token/J | 51 Token/J |
| **Betrieb mit 64 Benutzern** | Ca. 15 Token/J | Ca. 10 Token/J |

{{< figure src="energy-efficiency.webp" alt="GPU-Energieeffizienz beim Chat mit einem Benutzer und im Betrieb mit 64 Benutzern, gemessen in Ausgabetoken pro Joule für jede Kartengruppe." caption="Höhere Werte bedeuten mehr Text pro Joule GPU-Energie. Der Bereich von 76–79 umfasst die vier kleineren Karten." >}}

Wägen Sie bei einem gemeinsam genutzten Dienst den Energieverbrauch pro Antwort gegen die Wartezeit ab, die Ihre Benutzer akzeptieren. Für einen Clip, der über Nacht fertig wird, gelten andere Zeitvorgaben als für einen Coding-Assistenten, der einen Editor blockiert.

## Was lässt sich aus den Messwerten noch ableiten?

**Für zwei Karten mit je 48 GB ergibt die Hochrechnung 32 Agentensitzungen. Eine einzelne Karte mit 96 GB schloss 38 ab.** Angenommen, auf jeder 5000 läuft eine eigene Kopie des 9B-Modells, und die Anfragen verteilen sich gleichmäßig auf beide Karten. Verdoppelt man die gemessenen 16 Sitzungen, ergeben sich rechnerisch 32 abgeschlossene Sitzungen für das Kartenpaar. Die 6000 schloss allein 38 ab, also sechs mehr oder rund 19% über der Hochrechnung. Im Test lief die aufgezeichnete Sitzung nur auf Konfigurationen mit jeweils einer Karte. Ein Kartenpaar, auf das ein einziges Modell aufgeteilt ist, stellt eine andere Konfiguration dar.

| Konfiguration für den Test mit der aufgezeichneten 9B-Sitzung | Sitzungen | Grundlage |
|---|---:|---|
| **Eine 5000 mit 48 GB** | 16 | Gemessen |
| **Zwei 5000 mit je 48 GB** | 32 | Hochgerechnet, 16 pro unabhängiger Modellkopie |
| **Eine 6000 Max-Q mit 96 GB** | 38 | Gemessen |

{{< figure src="agent-deployment-options.webp" alt="Auf einer 48-GB-Karte schlossen 16 Agenten alle Runden ab, auf einer 96-GB-Karte 38. Für zwei unabhängig betriebene 48-GB-Karten ergibt die Hochrechnung 32." caption="Der schraffierte Balken zeigt einen Schätzwert. Warteschlangenverhalten, Leistungsaufnahme und Ausgaberate pro Agent für den Betrieb mit zwei Karten müssen noch im Test ermittelt werden." >}}

**Eine um 44% höhere Ausgaberate spart weniger als 44% der Zeit.** Angenommen, ein Auftrag benötigt auf der 4500 jeweils 50 Sekunden für die Verarbeitung des Prompts und für die Generierung der Antwort. Wenn die gemessenen Steigerungen von 30% und 44% auch für Ihr Modell gelten, dauert derselbe Auftrag auf der 5000 etwa **73 Sekunden** (50 ÷ 1,30 für den Prompt plus 50 ÷ 1,44 für die Antwort). Ohne Wartezeit in der Warteschlange und ohne Laden des Modells beträgt die Ersparnis etwa 27 Sekunden. Messen Sie beide Phasen Ihres eigenen Auftrags, bevor Sie die Kosten des Upgrades bewerten.

**Rechnen Sie bei diesen Textaufgaben auf der 6000 mit etwa 50% mehr GPU-Energie pro Token.** Die Energie pro Token ist der Kehrwert der Kennzahl Token pro Joule. Bei gleicher Ausgabelänge mit dem 9B-Modell ergibt 76–79 geteilt durch 51 einen **um 49–55% höheren GPU-Energieverbrauch** auf der 6000. Die Werte für 64 Benutzer ergeben eine ähnliche Schätzung: 15 ÷ 10, also etwa **50% mehr**. Für ein stark ausgelastetes Team bleibt die kürzere Wartezeit bis zum ersten Token ein Vorteil. Die Rechnung berücksichtigt weder Stromkosten noch Leerlaufzeiten.

## Welche RTX PRO würde ich wählen?

Für **eine 27B-Chatsitzung mit 4 Bit Präzision** würde ich die 4000 mit 24 GB wählen. Für **8-Bit-Chat und alle getesteten Videoaufträge** würde ich zur 4500 mit 32 GB greifen. Die 5000 mit 48 GB lohnt sich, wenn eine konkrete Arbeitslast mehr als 32 GB benötigt oder wenn zehn bis 16 Agenten den aufgezeichneten Sitzungsablauf parallel abschließen müssen. Im Vergleich spielte die 6000 mit 96 GB ihre Vorteile bei der Gemma-Last mit 64 Benutzern und bei Modellen aus, die mehr als 48 GB benötigen.

Halten Sie vor dem Kauf fest, wie viele Token Ihr längster Prompt umfasst, wie viele Sitzungen in der Spitze gleichzeitig laufen und wie viele Sekunden Ihre Benutzer auf den Beginn der Antwort warten. Stellen Sie diese Last mit dem vorgesehenen Modell und der vorgesehenen Präzision nach. Testen Sie für Video auch Ihren längsten Clip und prüfen Sie, ob der Renderer den Arbeitsspeicher genutzt hat. Verwenden Sie bei wiederholten Läufen dieselbe Modelldatei, dieselbe Version der Laufzeitumgebung und dieselbe Cache-Präzision. Für den Vergleich der fünf Karten fehlen diese Angaben und Daten zur Streuung zwischen den Läufen. Wählen Sie die kleinste Karte, die Ihre Zeitvorgabe einhält.

### Die getesteten GPU-Modelle auf Amazon

Prüfen Sie im Angebot den VRAM und die Ausführung, besonders bei der **5000 mit 48 GB** und der **6000 Max-Q**. Als Amazon-Partner verdiene ich an qualifizierten Käufen.

| RTX PRO Blackwell | Angebot bei Amazon USA |
|---|---|
| **2000** | [RTX PRO 2000, 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000, 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500, 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000, 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition, 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Quellen {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Veröffentlicht am 28. November 2026. Beschreibt den Workstation-Aufbau und die Arbeitslasten und liefert die Messwerte für Tabellen und Diagramme. PNY stellte Hardware für den Vergleich bereit.
- [Technische Daten der NVIDIA RTX PRO Desktop-GPUs](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Modellübersicht und Speicherkapazitäten.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Beschreibt, wie der Attention-Mechanismus Schlüssel und Werte im GPU-Speicher organisiert.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definitionen der Messwerte zur Leistungsaufnahme der Grafikkarte.
