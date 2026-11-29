---
title: "Welche alten Laptops, PCs und Smartphones lohnen sich für private KI?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Verteile ein Modell mit llama.cpp RPC auf zwei Rechner, vergleiche die Möglichkeiten mit Ollama und miss auf ungenutzter Hardware, wie schnell Prompts verarbeitet werden, wie viel Speicher frei bleibt und wie hoch die Leistungsaufnahme ist."
genre: ["Lokale KI", "Heimlabor"]
tags: ["Lokale Inferenz", "Weiterverwendete Hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Ein Smartphone sendet eine Chat-Anfrage an einen Desktop-PC, während ein Laptop unabhängig davon eine Aufnahme transkribiert."
coverCaption: ""
---

**Ein Modell auf zwei Rechnern?** Starte `llama-server` auf dem Rechner mit der Modelldatei und einen llama.cpp-RPC-Worker auf dem anderen. Der Worker hält einen Teil des Modells im Speicher und führt die zugehörigen Berechnungen auf seiner eigenen Hardware aus. Bei der Standardversion von Ollama kannst du mit einem zweiten Server eine ganze Anfrage an einen anderen Rechner schicken. Entscheidend ist, was dir fehlt: RAM oder VRAM für ein Modell, Zeit zum Einlesen eines langen Prompts oder Kapazität für einen zweiten Nutzer.

**Fang mit dem schnellsten Rechner an, den du bereits hast.** Teste ein lokales Modell mit einem Prompt aus deinem Alltag. Entscheide dann, welches Problem ein zweites Gerät lösen soll. Der Stromverbrauch eines Zweitlaptops lohnt sich, wenn er Transkripte fertigstellt, während der Desktop-PC den Chat bedient. Ein Modell auf beide Rechner zu verteilen ist sinnvoll, wenn keiner allein genügend nutzbaren Speicher hat und das verteilte Modell für deine Aufgabe noch schnell genug antwortet. Ein altes Smartphone eignet sich oft als Client.

## Prüfe, was auf ein einzelnes Gerät passt

Drei Smartphones mit je 8 GB RAM und ein Laptop mit 16 GB RAM kommen zusammen auf **40 GB installierten Arbeitsspeicher**. Eine Anwendung auf dem Laptop hat nur Zugriff auf dessen Arbeitsspeicher. Das Betriebssystem und andere Programme benötigen einen Teil davon. Die Laufzeitumgebung braucht Platz für die Modellgewichte, temporäre Puffer und einen Schlüssel-Wert-Cache, der Informationen zu früheren Tokens speichert. Längere Gespräche und mehr gleichzeitige Nutzer erhöhen den Speicherbedarf. Auch wenn die Modelldatei kleiner als der installierte Arbeitsspeicher ist, solltest du das Laden mit der vorgesehenen Kontextlänge testen. [Modellgröße, Kontext und Speicherbedarf](/articles/local-ai-model-gpu-context-guide/)

| Bereits vorhandene Hardware | Erste Aufgabe zum Ausprobieren |
|---|---|
| **Alter Büro-PC oder Laptop** | Lade lokal ein kleines quantisiertes Modell. Miss, wie lange es für die Zusammenfassung eines Dokuments braucht, das du regelmäßig verwendest. |
| **Gaming-PC** | Prüfe, ob die installierte Laufzeitumgebung die GPU erkennt. Beobachte beim Laden des Modells die Belegung von GPU-Speicher und Arbeitsspeicher. |
| **Übriges Smartphone** | Verwende den Browser als Chat-Client oder führe eine kleine Aufgabe offline aus. Prüfe den Akkuzustand, bevor du das Gerät am Ladegerät lässt. |
| **Zweiter leistungsfähiger Rechner** | Gib dem Rechner eine eigene Aufgabe. Lass ihn zum Beispiel transkribieren, Embeddings für die Suche erzeugen oder eine zweite Kopie des Chatmodells ausführen. |

Bei der Quantisierung werden die Gewichte mit geringerer Genauigkeit gespeichert, um den Speicherbedarf zu senken. Ein Mixture-of-Experts-Modell verwendet für jedes Token nur einen Teil der Gewichte seiner Experten. Die Laufzeitumgebung braucht weiterhin Zugriff auf die übrigen Experten. Das Auslagern auf die CPU oder das Nachladen vom Datenträger spart knappen GPU-Speicher und kostet Übertragungszeit. Teste die konkrete Modelldatei, den Build der Laufzeitumgebung und die vorgesehene Kontextgröße, bevor du einen Adapter, einen Switch oder eine GPU kaufst. [Inferenz und Hardware-Backends in llama.cpp](https://github.com/ggml-org/llama.cpp)

### Wie viel zusätzlichen Speicher bringt ein zweiter Rechner?

Nimm **Qwen2.5-14B-Instruct** als Beispiel, um den Speicherbedarf abzuschätzen. Die GGUF-Datei in Q4_K_M belegt 8,99 GB auf dem Datenträger, also rund 8,37 GiB. Schon die Datei allein ist größer als der Speicher einer GPU mit 8 GiB. Miss zuerst auf jedem Rechner den freien VRAM und den freien Arbeitsspeicher getrennt. Bei einem Gerät mit einheitlichem Speicher greifen CPU und GPU auf denselben Speicher zu. Zählst du ihn für beide, erscheint die Kapazität doppelt so groß. [Dateigrößen der quantisierten Varianten](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

Die Kontextlänge beeinflusst den Speicherbedarf. Dieses Modell hat 48 Schichten, acht Key/Value-Heads und 128 Werte pro Head (5.120 Dimensionen im Hidden State geteilt durch 40 Attention-Heads). Bei Schlüsseln und Werten mit je 16 Bit belegt ein Token im Cache rund **192 KiB**: zwei Arrays × 48 Schichten × acht Heads × 128 Werte × zwei Byte. Für eine Sequenz mit 2.048 Tokens braucht der Cache rund 0,375 GiB. Bei 8.192 Tokens sind es 1,5 GiB. Zusammen mit der Dateigröße ergibt das einen geschätzten Speicherbedarf von **8,75 GiB beziehungsweise 9,87 GiB**, jeweils ohne Rechenpuffer, weitere Speicherzuweisungen und das Betriebssystem. Bei anderen Modellen und Cacheformaten ändert sich die Rechnung. [Qwen-Modellkonfiguration](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Bei einem Desktop mit 6 GiB freiem GPU-Speicher und einem Worker, dessen RPC-Gerät noch 4 GiB frei hat, bleiben im Beispiel mit längerem Kontext nur rund 0,13 GiB übrig. Probiere einen kürzeren Kontext aus oder lege einige Schichten in den Arbeitsspeicher des Hosts und miss anschließend nach. Bei einem ThinkPad W530 mit 32 GB DDR3, einer Quadro K2000M mit 2 GB und einer SSD stellt sich eine andere Frage. Beginne mit CPU-Inferenz und erfasse die Geschwindigkeit der Promptverarbeitung und der Ausgabe. Prüfe, ob deine Laufzeitumgebung die Quadro aufführt, bevor du ihren VRAM einrechnest. Wenn die CPU lange Dokumente für den Chat zu langsam einliest, lass testweise über Nacht eine Zusammenfassung erstellen, bevor du den Laptop als RPC-Worker einbindest. [ThinkPad-Konfiguration aus der Leserschaft](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Die Gewichte von Qwen2.5-14B und der F16-Cache benötigen zusammen etwa 8,75 GiB bei 2.048 Tokens und 9,87 GiB bei 8.192 Tokens, jeweils ohne Rechenpuffer." >}}

## Starte einen lokalen Chat auf dem leistungsstärksten Rechner

Verwende den offiziellen llama.cpp-Build für dein Betriebssystem und deine Hardware. Wähle eine kleine **GGUF-Datei mit einem auf Anweisungen abgestimmten Modell**, dessen Lizenz deine Nutzung erlaubt. GGUF ist ein Modellformat für kompatible Laufzeitumgebungen. Wenn `llama-server` über deinen Suchpfad verfügbar ist, starte den Server mit der lokalen Modelldatei in einem Terminal. [Serverdokumentation zu llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

In der Standardkonfiguration lauscht der Server auf der Loopback-Adresse. Öffne die beim Start angezeigte lokale Adresse **auf demselben Rechner** im Browser und sende einen kurzen Prompt. Beende den im Vordergrund laufenden Server mit `Ctrl+C`, bevor du dieselbe GPU für den Benchmark verwendest. Wenn der Speicher für das Modell nicht ausreicht, starte den Server mit einem kleineren Modell neu oder begrenze den Kontext mit `llama-server -m /path/to/model.gguf -c 2048` auf 2.048 Tokens. Plane innerhalb dieser Grenze Platz für den Prompt und die Antwort ein.

### Einen zweiten Rechner an llama-server anbinden

Verwende zwei vertrauenswürdige Rechner mit derselben llama.cpp-Revision. Die folgenden Befehle entsprechen der Upstream-Revision, die am 28. November 2026 geprüft wurde. Sie dienen als Dokumentationsbeispiele. Kompiliere llama.cpp auf beiden Rechnern mit `-DGGML_RPC=ON` und dem zur jeweiligen Hardware passenden Backend, etwa `-DGGML_CUDA=ON` für eine unterstützte NVIDIA-GPU. In dieser Revision heißt das Worker-Programm `ggml-rpc-server`. Standardmäßig stellt es unterstützte Beschleuniger bereit. Sind keine vorhanden, stellt es ein CPU-Gerät bereit. Teste mit dem CPU-Worker, wie sich freier Arbeitsspeicher nutzen lässt. Lass die GGUF-Datei auf dem Hauptrechner. [RPC-Anleitung für Build und Betrieb zur verwendeten Revision](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**Auf dem Worker** führst du den folgenden Befehl im Build-Verzeichnis aus. Prüfe im Startprotokoll, ob der Dienst auf der Loopback-Schnittstelle lauscht und ob Gerätename und freier Speicher deinen Erwartungen entsprechen. Mit `-c` speichert der Worker große Tensoren für spätere Ladevorgänge auf seinem Datenträger zwischen. Verwende einen vertrauenswürdigen Rechner mit ausreichend Platz für den Cache.

```bash
./bin/ggml-rpc-server -c
```

**Auf dem Hauptrechner** leitest du einen lokalen Port per SSH weiter. Ersetze `user@worker.example` durch deinen SSH-Login für den Worker. Lass dieses Terminal offen. In diesem Versuch läuft der Datenverkehr über die SSH-Verbindung per TCP. Der RPC-Dienst lauscht weiterhin nur auf der Loopback-Schnittstelle des Workers. Das RPC-Projekt stuft das Backend als experimentell und für offene Netze oder sensible Umgebungen als ungeeignet ein. [Lokale Portweiterleitung mit SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**In einem zweiten Terminal auf dem Hauptrechner** startest du den Server mit RPC-Unterstützung und derselben GGUF-Datei wie beim lokalen Benchmark. Hier legt `-c 2048` die Kontextlänge fest. Im Layer-Modus liegen aufeinanderfolgende Teile des Modells auf den ausgewählten Geräten. Der Hauptrechner stellt die Chat-Schnittstelle bereit.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Achte im Startprotokoll auf Pufferzuweisungen auf dem Worker und darauf, ob dessen Speicherverbrauch beim Laden des Modells steigt. Sende denselben Prompt wie beim Lauf auf einem einzelnen Rechner. Fehlt das entfernte Gerät, prüfe den Tunnel, beide Builds und das Startprotokoll des Workers. Bekommt ein langsamer Worker zu viele Schichten, prüfe die Gerätereihenfolge und teste ein anderes Aufteilungsverhältnis mit `--tensor-split`. Standardmäßig bestimmt der verfügbare Speicher, wie viel jedes Gerät übernimmt. Vergleiche nach jeder Änderung die Geschwindigkeit der Promptverarbeitung und der Ausgabe. Sind die Gewichte bereits im Cache des Workers, entfällt ihre Übertragung beim Laden. Jedes erzeugte Token hängt weiterhin von den Schichten auf dem Worker ab. [Serveroptionen für Geräte und Modellaufteilung](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### Was ändert sich, wenn du lieber Ollama nutzt?

| Deine Hardware oder Arbeitslast | Konfiguration für den Vergleich |
|---|---|
| **Zwei GPUs in einem Rechner** | Die Standardversion von Ollama bevorzugt eine einzelne GPU, wenn das Modell darauf passt, und verteilt größere Modelle auf die verfügbaren GPUs desselben Rechners. Führe bei geladenem Modell `ollama ps` aus, um die Verteilung auf CPU und GPUs zu prüfen. |
| **Zwei Rechner, zwei unabhängige Anfragen** | Betreibe auf jedem Ollama-Server ein vollständiges Modell. Leite Chats an den Desktop und Zusammenfassungen an den Laptop oder setze für gleichzeitige Nutzer auf beiden Rechnern dasselbe Modell ein. Wenn du im Client den anderen Server einstellst, antwortet der andere Rechner. |
| **Zwei Rechner, ein Modell, das für einen zu groß ist** | Die dokumentierte Verteilung auf mehrere GPUs in der Standardversion von Ollama gilt für einen einzelnen Server. Teile ein GGUF-Modell mit llama.cpp RPC auf oder vergleiche einen Ollama-Cluster-Fork eines Drittanbieters mit deiner lokalen Referenzmessung. Das Ollama-Projekt verfolgt Inferenz über mehrere Rechner in einem eigenen Issue. |

Der Unterschied zeigt sich in Tests eines Ollama-Cluster-Forks mit zwei GX10 mit jeweils 128 GB über eine Verbindung mit 200 Gbit/s. GPT-OSS 120B passte auf einen Rechner. Mit 512 Prompt-Tokens, 128 erzeugten Tokens und einer eingestellten Kontextlänge von 32.768 Tokens maßen die Maintainer **42,7 Ausgabetokens/s auf einem Rechner, 33,8 bei Aufteilung nach Schichten und 58,1 mit Tensorparallelität**. Die Kaltladevorgänge dauerten in derselben Reihenfolge 18, 78 und 86 Sekunden. Ein DeepSeek-Modell mit 156 GB überstieg den Speicher eines Rechners und erreichte 14,5 Ausgabetokens/s, als seine Schichten auf beide Rechner verteilt waren. Diese Raten bei bereits geladenem Modell sind Mittelwerte aus drei Läufen. Auf dem ersten Rechner lief nebenbei eine weitere Arbeitslast. Heim-Ethernet und unterschiedliche GPUs erfordern eigene Messungen. [Ollama-FAQ zur Modellverteilung](https://docs.ollama.com/faq) · [Anfrage zur Inferenz über mehrere Rechner im Ollama-Projekt](https://github.com/ollama/ollama/issues/4643) · [Cluster-Fork und Benchmarkbedingungen](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Miss die Geschwindigkeit im Dialog und den Durchsatz bei Stapelverarbeitung getrennt

Wenn du bereits einen llama.cpp-Build und ein lokales Modell im GGUF-Format hast, misst das Benchmark-Werkzeug des Projekts die Promptverarbeitung und die Ausgabegenerierung getrennt. Ersetze den Platzhalter für den Pfad im folgenden Beispiel. Das dokumentierte Beispiel verwendet 512 Prompt-Tokens, 128 Ausgabe-Tokens und fünf Wiederholungen. [Optionen für llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Notiere die **Rate der Promptverarbeitung** (`pp`) und die **Generierungsrate** (`tg`). Miss dann bei deiner tatsächlichen Anfrage jeweils die Zeit vom Absenden bis zum ersten sichtbaren Token und bis zur fertigen Antwort. Ein Modell, das vier Tokens pro Sekunde erzeugt, braucht *ab Beginn der Generierung* etwa 64 Sekunden für eine Antwort mit 256 Tokens. Ein langer Prompt oder ein Modell, das erst geladen werden muss, verlängert die Wartezeit bis zum ersten Wort. Vergleiche bei einer nächtlichen Auftragswarteschlange, wie viele Aufträge pro Stunde mit brauchbarem Ergebnis abgeschlossen werden. Auch eine schnelle Antwort mit fehlerhaftem Code erfordert einen weiteren Versuch.

### Miss, wie lange deine Nutzer warten

Verwende dieselbe Modelldatei, Quantisierung, Kontextlänge und denselben Prompt sowie dieselbe angeforderte Ausgabelänge. Führe dieselbe Arbeitslast erst auf einem Rechner und dann über das Netzwerk aus. Wiederhole den Vergleich mit einem neuen Prompt ähnlicher Länge, damit der Prompt-Cache den Aufwand für das Einlesen von neuem Text nicht verdeckt. Erfasse einen Kaltlauf separat und bilde anschließend den Median aus fünf Warmläufen. Erfasse bei mehreren Nutzern sowohl den Gesamtdurchsatz als auch die Wartezeit jedes Nutzers. [Beobachtung aus der Leserschaft zur Promptverarbeitung](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Messgröße | So deutest du den Wert |
|---|---|
| **Zeit bis zum ersten Token** | Zeit vom Absenden der Anfrage bis zum ersten per Streaming übertragenen Text. Ein Kaltladevorgang, eine Warteschlange und ein langer Prompt verlängern jeweils die Wartezeit. |
| **Prompt- und Ausgabetokens/s** | Teile in Ollama bei einem Prompt, für den kein Teil aus dem Cache stammt, `prompt_eval_count` durch `prompt_eval_duration`. Für die Ausgabe teilst du `eval_count` durch `eval_duration`. Multipliziere den jeweiligen Quotienten mit einer Milliarde, da die Zeitangaben in Nanosekunden vorliegen. |
| **Spitzenwerte beim Speicherverbrauch und Swap** | Erfasse für jedes Gerät den höchsten RAM- und VRAM-Verbrauch sowie die Swap-Aktivität während der Ausgabe. PhoneBorg meldete für zwei Smartphones zusammen einen Bedarf von 14,5 GB bei 15,1 GB freiem Speicher. Als eines der Smartphones 1 bis 2,5 GB auslagerte, sank die Ausgaberate von 2,4 auf 0,26 Tokens/s. |
| **Kaltladen, erneutes Laden mit warmem Cache und Energie** | Erfasse die Ladezeiten separat in Sekunden. Bei 1 Gbit/s dauert die Übertragung von 8 GiB selbst bei voller Leitungsrate rund 69 Sekunden, ohne Protokoll-Overhead. Miss für den Energieverbrauch pro abgeschlossenem Auftrag beide Rechner bei gleicher Arbeitslast an der Steckdose. |

Angenommen, ein Dokument enthält 4.000 neue Prompt-Tokens und die Antwort umfasst 200 Tokens. Bei 100 Prompt-Tokens/s und 10 Ausgabetokens/s dauert das Einlesen 40 Sekunden und die Ausgabe 20 Sekunden. Eine doppelt so schnelle Ausgabe spart 10 Sekunden. Eine doppelt so schnelle Promptverarbeitung spart 20 Sekunden. Beide Schätzungen lassen Wartezeiten in der Warteschlange und Ladezeiten außen vor. In Ollama gibt `load_duration` die Ladedauer an. Miss bei einer Streaming-Anfrage auf Clientseite die Zeit bis zum ersten Token. [Ollama-Felder für Zeitmessungen](https://docs.ollama.com/api/generate) · [PhoneBorg-Messungen bei knappem Speicher](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## Unabhängige Aufträge weiterleiten oder ein Modell aufteilen?

{{< youtube id="HacERJp2D9o" enable="true" title="Wirf dein altes Handy nicht weg, nutze es für deine lokale KI" >}}

Beim **Routing von Anfragen** geht jeder vollständige Auftrag an ein einzelnes Gerät. Ein alter Laptop transkribiert zum Beispiel ein Interview, während der Desktop-PC die vorherige Aufnahme zusammenfasst. Für den gleichzeitigen Chatbetrieb mit mehreren Nutzern unterstützt Open WebUI mehrere Ollama-Server. Wenn die Modellkennungen übereinstimmen, wählt Open WebUI für jede Anfrage ein Backend aus. Verwende auf beiden Servern dieselbe Modellversion und Quantisierung, wenn die Nutzer konsistente Antworten erwarten. Durch das Routing lassen sich mehr Aufträge gleichzeitig bearbeiten. Wie schnell eine Antwort entsteht, hängt vom Backend ab, das die jeweilige Anfrage bearbeitet. [Ollama-Server mit Open WebUI verbinden](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

Bei der **Aufteilung nach Schichten** wird ein Modell auf mehrere Rechner verteilt. Innerhalb einer einzelnen Antwort wandern Zwischenwerte über das Netzwerk, während aufeinanderfolgende Schichtgruppen jedes Token verarbeiten. Ein langsamer Rechenknoten oder eine Verbindung mit hoher Latenz verlängert die Wartezeit bei jeder Übergabe. **Tensorparallelität** verteilt Rechenoperationen innerhalb der Schichten auf mehrere Rechenknoten und erfordert häufigen Datenaustausch. Gleichartige Prozessoren und zuverlässige Kabelverbindungen sind für diesen Aufbau die bessere Ausgangsbasis. [RPC-Backend von llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Zwei Benchmarks der Projekte zeigen, wie wenig die Gerätezahl für sich genommen aussagt. Vergleiche die Messwerte jeweils *innerhalb* eines Tests. Die Projekte verwendeten unterschiedliche Modelle, Inferenz-Engines und Hardware.

| Projekt und Modell | Erzeugte Tokens pro Sekunde |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, über USB | Zwei Smartphones (**2.57**). Fünf Smartphones (**1.66**). Mit den zusätzlichen Geräten stieg auch die Ladezeit für das zuvor noch nicht geladene Modell von 6.6 auf 10.7 Minuten. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 auf Raspberry Pi 5 mit je 8 GB RAM | Eine Platine (**5.95**). Zwei Platinen (**10.33**). Vier Platinen (**13.68**). Jeder Durchlauf verarbeitete 19 Prompt-Tokens und erzeugte 77 Ausgabe-Tokens. |

Mit fünf Smartphones stand dem Modell insgesamt mehr Speicher zur Verfügung. Die Generierungsrate sank gegenüber dem schnelleren Zweiergespann um etwa 35%. Vier gleich ausgestattete Pi-Platinen erreichten etwa das 2.3-Fache der Ausgaberate einer einzelnen Platine. Wenn das Modell auf deinen schnellsten Rechner passt, teste zuerst einen unabhängigen zweiten Auftrag. Wenn sich ein Modell nicht laden lässt, vergleiche die Verteilung über ein kabelgebundenes Netzwerk mit einem kleineren Modell oder der Auslagerung auf die CPU, jeweils auf dem schnellsten Rechner. [Messwerte von PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Messwerte von Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Drei Einsatzmöglichkeiten für ungenutzte Hardware

**Eine ältere GPU in einem zweiten PC.** Ein Anwender betrieb Qwen2.5-72B-Instruct in Q3_K_M auf einer RTX 3090 und einer RTX 3060 über Gigabit-Ethernet. Er meldete 20,7 GB auf der 3090, 10,5 GB auf der 3060, rund 4,3 GB zusätzlich im CPU-Arbeitsspeicher und 3,76 erzeugte Tokens/s. Damit dauert die Ausgabe von 200 Tokens ab Beginn der Generierung etwa 53 Sekunden. Im ursprünglichen Beitrag nannte der Anwender weder die Promptlänge noch eine Serverrevision, mit der sich der Lauf reproduzieren ließe. Das Beispiel zeigt, wie das Modell auf unterschiedliche Hardware verteilt in den Speicher passt. [Konfiguration des Anwenders mit 3090 und 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Ein Mixture-of-Experts-Modell bietet eine weitere Möglichkeit, die Verteilung zu testen. Lass Attention und den zugehörigen Cache auf dem schnelleren Rechner und teste, wie sich ausgewählte Expertengewichte auf dem langsameren Worker auswirken, sofern dein Build die gezielte Platzierung von Tensoren unterstützt. Verwende dieselben Prompts und erfasse sowohl die Rate der Promptverarbeitung als auch die Ausgaberate. Zu dem Vorschlag gab es weder eine gemessene Beschleunigung noch eine verifizierte Tensorzuordnung für eine bestimmte GGUF-Datei. [Diskussion zur Platzierung der Experten](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Ein Smartphone als Modell-Worker.** Die Cluster-Version von PrivateLM nutzt ein Android-Gerät zur Koordination und bindet unterstützte Smartphones oder Tablets als Worker ein. Der Entwickler berichtet von rund 4 bis 5 Tokens/s für ein 26B-Modell auf vier Geräten. Wie groß das Modell sein darf, hängt vom Arbeitsspeicher der Smartphones, den Grenzen der App und der konkreten Quantisierung ab. Miss bei einem Smartphone mit nur 1 GB RAM zunächst den Speicherverbrauch einer Sprach- oder Kameraaufgabe für sich. Ein Nutzer berichtete, dass diese Aufgaben bereits fast den gesamten verfügbaren Speicher beanspruchten. [Cluster-Version von PrivateLM](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Erfahrungsbericht zu einem Smartphone mit wenig Arbeitsspeicher](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Wenn du das mit 2 Android-Handys ausprobieren willst, folge der [PrivateLM-Anleitung zum Koppeln, Laden und Prüfen des Anteils jedes Handys](/articles/run-one-llm-on-two-android-phones/).

**Ein Smartphone zum schnelleren Einlesen von Prompts.** Für den spezialisierten Fork von Backburner verband das Projekt einen M4 Pro Mac mit 24 GB und ein iPhone 17 Pro Max per USB-C mit 10 Gbit/s. Bei 16.000 Tokens gespeichertem Kontext maß das Projekt 18,8 Sekunden für das Einlesen von 2.000 zusätzlichen Tokens auf dem Mac und 13,1 Sekunden mit Unterstützung des iPhones. In einem separaten Ausgabetest mit 27.000 bis 33.000 Tokens Kontext lagen die Raten bei 25,0 und 25,1 Tokens/s. Wer ein langes Dokument überarbeitet, wartet so kürzer auf das erste Wort. [Backburner-Testbedingungen und Ergebnisse](https://github.com/StayLameBro/backburner#results)

## Beschränke den Zugriff und erfasse den Stromverbrauch an der Steckdose

**Prüfe, wer auf welchen Dienst zugreifen kann.** Ollama bindet sich standardmäßig an die Loopback-Adresse. Seine lokale API erfordert keine Authentifizierung. Unter Linux siehst du mit `ss -ltnp`, welche Sockets auf Verbindungen warten. Stelle für den Zugriff von unterwegs ein Frontend mit Authentifizierung über ein privates VPN bereit und beschränke den Zugriff auf die zugehörigen Modell-Backends. Halte experimentelle RPC-Rechenknoten von llama.cpp von offenen Netzen und sensiblen Daten fern. Prüfe das ausgewählte Modell, einen möglichen Rückgriff auf Cloud-Dienste, Plug-ins und Protokolle, bevor du private Dokumente sendest. [Standard-Netzwerkeinstellungen von Ollama](https://docs.ollama.com/faq) · [Authentifizierung für die Ollama-API](https://docs.ollama.com/api/authentication) · [Datenschutz-Checkliste für lokale KI](/articles/local-ai-privacy-boundary/)

**Teste das Smartphone als Client.** Richte auf dem Rechner ein HTTPS-Frontend mit Authentifizierung ein und belasse den Modellserver auf der Loopback-Adresse. Verbinde das Smartphone mit deinem privaten Netzwerk, öffne das Frontend im Browser, melde dich an und wähle dasselbe lokale Modell aus. Sende einen unverfänglichen Prompt wie „Nenne drei Bäume.“ Prüfe im Protokoll des Rechners, ob die Anfrage eingegangen ist, und auf dem Smartphone, ob die Antwort erscheint. [Privaten Zugriff auf einen lokalen KI-Server einrichten (auf Englisch)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Miss die Leistungsaufnahme an der Steckdose im Leerlauf und unter Last.** Bei einem beispielhaften Strompreis von 0,115 US-Dollar/kWh kostet ein durchgehend laufender Rechner mit 20 W Leistungsaufnahme etwa **20,15 US-Dollar pro Jahr** an Strom. Ein System, das im Mittel 4 W an der Steckdose aufnimmt und 4,5 Tokens pro Sekunde erzeugt, bräuchte für eine Million Ausgabe-Tokens **rund 62 Stunden und Strom im Wert von etwa 0,03 US-Dollar**. Das Beispiel geht von durchgehender Generierung aus. Das Laden des Modells und der Leerlauf fließen nicht ein. Wenn der Rechner für eine Handvoll Anfragen am Abend dauerhaft online bleibt, fällt der Stromverbrauch im Leerlauf stärker ins Gewicht als ein niedriger Preis pro Token.

Teste auf einem ausgemusterten Smartphone einen längeren Auftrag bei ausgeschaltetem Bildschirm. Bei Speicherknappheit gibt Android Arbeitsspeicher frei, indem es Prozesse mit niedrigerer Priorität beendet. Wenn der Rechenprozess mitten im Auftrag endet, verliert ein guter Wert aus einem kurzen Benchmark an Aussagekraft. [Speicherverwaltung unter Android](https://developer.android.com/topic/performance/memory-management)

Auch der Akkuzustand beeinflusst die Verfügbarkeit. Wenn sich der Akku aufbläht oder das Display ablöst, wende dich an den Kundendienst des Herstellers oder lass das Gerät fachgerecht recyceln. Google Research beschrieb ein **Pilotprojekt mit 20 Smartphones** zur Bewertung von Aufgaben, die Studierende eingereicht hatten, sowie eine geplante Installation mit 2.000 Smartphones an der UC San Diego. Für den Einsatz im Rechenzentrum verwendeten die Forschenden ausgebaute Hauptplatinen und entfernten die Akkus. Das Pilotprojekt liefert Erkenntnisse über die Wiederverwendung von Bauteilen. Seine Ergebnisse sagen wenig darüber aus, wie schnell Sprachmodelle auf einem vollständigen Smartphone laufen. [Projekt von Google Research zur Weiterverwendung ausgemusterter Smartphones](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Googles Hinweise zu aufgeblähten Akkus](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Behalte das zusätzliche Gerät, wenn ein Modell dadurch in den Speicher passt, zwei Aufträge früher fertig werden oder der größere Rechner im Ruhezustand bleiben darf, während ein kleineres Gerät einfache Aufgaben übernimmt.** Halte vorher und nachher jeweils den Prompt, die Ausgabelänge und den Messwert des Strommessgeräts fest. Anhand dieser drei Angaben siehst du, ob als Nächstes ein Kabel, mehr Arbeitsspeicher oder gar keine Anschaffung sinnvoll ist.

## Quellen

- [RepoChad, „Wirf dein altes Smartphone nicht weg: Binde es in deine lokale KI ein“ (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Benchmark-Methoden und Ergebnisse von PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Test von Distributed Llama mit einer, zwei und vier Platinen](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Benchmark-Dokumentation zu llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, „Eine emissionsarme Rechenplattform aus ausgemusterten Smartphones“](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
