---
title: "Welche alten Laptops, PCs und Smartphones lohnen sich für private KI?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Teste die Leistung eines alten Rechners und entscheide, wann du KI-Aufträge an einzelne Geräte weiterleitest oder ein Modell auf mehrere Geräte verteilst. Prüfe Datenschutz, Akkuzustand und Stromkosten, bevor du einen Heimserver betreibst."
genre: ["Lokale KI", "Heimlabor"]
tags: ["Lokale Inferenz", "Weiterverwendete Hardware", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Ein Smartphone sendet eine Chat-Anfrage an einen Desktop-PC, während ein Laptop unabhängig davon eine Aufnahme transkribiert."
coverCaption: ""
---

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

## Starte einen lokalen Chat auf dem leistungsstärksten Rechner

Verwende den offiziellen llama.cpp-Build für dein Betriebssystem und deine Hardware. Wähle eine kleine **GGUF-Datei mit einem auf Anweisungen abgestimmten Modell**, dessen Lizenz deine Nutzung erlaubt. GGUF ist ein Modellformat für kompatible Laufzeitumgebungen. Wenn `llama-server` über deinen Suchpfad verfügbar ist, starte den Server mit der lokalen Modelldatei in einem Terminal. [Serverdokumentation zu llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

In der Standardkonfiguration lauscht der Server auf der Loopback-Adresse. Öffne die beim Start angezeigte lokale Adresse **auf demselben Rechner** im Browser und sende einen kurzen Prompt. Beende den im Vordergrund laufenden Server mit `Ctrl+C`, bevor du dieselbe GPU für den Benchmark verwendest. Wenn der Speicher für das Modell nicht ausreicht, starte den Server mit einem kleineren Modell neu oder begrenze den Kontext mit `llama-server -m /path/to/model.gguf -c 2048` auf 2.048 Tokens. Plane innerhalb dieser Grenze Platz für den Prompt und die Antwort ein.

## Miss die Geschwindigkeit im Dialog und den Durchsatz bei Stapelverarbeitung getrennt

Wenn du bereits einen llama.cpp-Build und ein lokales Modell im GGUF-Format hast, misst das Benchmark-Werkzeug des Projekts die Promptverarbeitung und die Ausgabegenerierung getrennt. Ersetze den Platzhalter für den Pfad im folgenden Beispiel. Das dokumentierte Beispiel verwendet 512 Prompt-Tokens, 128 Ausgabe-Tokens und fünf Wiederholungen. [Optionen für llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Notiere die **Rate der Promptverarbeitung** (`pp`) und die **Generierungsrate** (`tg`). Miss dann bei deiner tatsächlichen Anfrage jeweils die Zeit vom Absenden bis zum ersten sichtbaren Token und bis zur fertigen Antwort. Ein Modell, das vier Tokens pro Sekunde erzeugt, braucht *ab Beginn der Generierung* etwa 64 Sekunden für eine Antwort mit 256 Tokens. Ein langer Prompt oder ein Modell, das erst geladen werden muss, verlängert die Wartezeit bis zum ersten Wort. Vergleiche bei einer nächtlichen Auftragswarteschlange, wie viele Aufträge pro Stunde mit brauchbarem Ergebnis abgeschlossen werden. Auch eine schnelle Antwort mit fehlerhaftem Code erfordert einen weiteren Versuch.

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
