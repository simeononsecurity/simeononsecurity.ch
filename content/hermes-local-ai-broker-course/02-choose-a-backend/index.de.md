---
title: "Lektion 2: Ollama, vLLM, llama.cpp und Strata: Ein lokales Inferenz-Backend im Jahr 2026 wählen"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Vergleiche Ollama, vLLM, llama.cpp und Strata als Inferenz-Backend hinter einem OpenAI-kompatiblen Broker. Ladezyklus, Gesundheitsprüfungen, Multi-GPU und eine Entscheidungstabelle für 2026."
genre: ["Lokale KI", "Selbst gehostete KI", "Entwicklerwerkzeuge", "KI-Infrastruktur"]
tags: ["Ollama im Vergleich zu vLLM", "llama.cpp im Vergleich zu Ollama", "vLLM im Vergleich zu llama.cpp", "strata inferenz-engine", "lokales inferenz-backend", "openai-kompatibles backend", "backend für ki-broker", "selbst gehostetes llm", "lokale llm-laufzeit", "ladezyklus für modelle", "keep_alive ollama", "Tensorparallelität in vLLM", "Tensoraufteilung in llama.cpp", "n-gpu-layers", "gguf-quantisierung", "awq gptq fp8", "kv-cache-quantisierung", "llama-server gesundheitsprüfung", "gesundheitsprüfung ohne laden", "api ps ollama", "backendunabhängiger broker", "feste Routenwahl pro Sitzung", "entladen bei leerlauf", "inferenz auf mehreren gpus", "mixture-of-experts-auslagerung", "qwen3.8", "16 GB Grafikspeicher", "lokaler coding-agent", "hermes agent", "brokerisierter agenten-workflow"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Eine Illustration, die vier lokale Inferenz-Backends vergleicht, die einen OpenAI-kompatiblen Broker vor dunklem Hintergrund speisen."
coverCaption: ""
archive-tags: ["llama.cpp vs ollama", "ollama vs vllm", "sticky-routing", "tensor-parallel vllm", "tensor-split llama.cpp", "vllm vs llama.cpp"]
---
[Zurück zum Kurs zu Hermes Agent und lokaler KI (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Das Backend ist die Laufzeit, die deine Modellgewichte lädt und Tokens beantwortet.** In einem brokerisierten Setup sprechen deine Agenten nie direkt damit. Sie erreichen einen OpenAI-kompatiblen Broker, und der Broker leitet jede Anfrage an eines von mehreren Backends auf einem GPU-Host weiter. Diese Seite vergleicht die vier Backends, die 2026 dort sinnvoll laufen: **Ollama**, **vLLM**, **llama.cpp** und **Strata**.

**Die hier beantwortete Frage ist eng.** Nicht "welche Laufzeit ist abstrakt die beste", sondern "welche Laufzeit gehört hinter meinen Broker für eine gegebene GPU und Arbeitslast". Bewertungsdatum ist der 21. Oktober 2026, gegen Laufzeitdokumentation, geprüft am 20. Oktober 2026. Die Hardware-Dimensionierung steht in separaten Leitfäden, unten verlinkt. Dieser Artikel bleibt auf der Backend-Schicht.

## Die wichtigsten Punkte

- **Ollama ist das einzige Backend, das der Broker nie startet.** Es lädt bei Bedarf pro Anfrage und entlädt über `keep_alive`, und es ist das einzige mit einer echten Ansicht des Belegungszustands ohne Laden.
- **vLLM bedient die breiteste OpenAI-Oberfläche und den höchsten Durchsatz bei Parallelität**, zum Preis eines langsamen Prozessstarts und einer Einrichtung für Tensor-Parallelität.
- **llama.cpp bietet die größte GGUF-Flexibilität auf knapper Hardware**, mit Auslagerung pro Schicht auf die GPU, anteiligen Aufteilungen und KV-Cache-Quantisierung.
- **Strata zielt auf ein Mixture-of-Experts-Modell, das weit größer als die GPU ist**, mit heißen Experten auf der Karte und dem Rest im Systemspeicher.
- **Der Broker, nicht das Backend, besitzt bei vLLM, llama.cpp und Strata meist den Prozesszyklus**, Freigabe bei Leerlauf heißt also, der Broker stoppt den Prozess.

**Voraussetzungen:** ein GPU-Host, ein funktionierender OpenAI-kompatibler Broker davor und Vertrautheit mit dem Betrieb eines lokalen Modells. Lies zuerst die Hardware-Leitfäden, wenn du den VRAM für dein Zielmodell noch nicht dimensioniert hast.

**Zeit und Schwierigkeit:** Fortgeschritten. Lesen und Auswählen eines Backends dauert etwa fünfzehn Minuten. Installation und Abstimmung der gewählten Laufzeit dauern länger und hängen von der Modellgröße ab.

## Wo die Inferenz läuft {#wo-das-backend-sitzt}

Dieser Artikel gehört zur Reihe **Hermes Agent plus lokale KI: ein brokerisierter Agenten-Workflow**. Die Schichtung läuft in eine Richtung:

- **Agenten** senden Chat-Anfragen im OpenAI-Stil.
- **Eine private Tailscale-Edge** trägt diese Anfragen innerhalb deines Tailnets. Das Muster mit öffentlicher Edge liegt hier außerhalb des Umfangs.
- **Ein OpenAI-kompatibler Broker** authentifiziert, leitet nach Modellname weiter und verwaltet Backend-Prozesse.
- **Backends** laden Gewichte und erzeugen Tokens. Dieser Artikel behandelt die Backends.

Der Broker stellt einen Endpunkt und einen Modellnamensraum bereit. Dahinter verhält sich jedes Backend anders, wenn es laden, entladen, Gesundheit melden, über GPUs aufteilen und die OpenAI-Oberfläche bedienen soll. Diese Unterschiede entscheiden, welche Laufzeit du an welches Modell bindest.

______

## Vier Inferenzdienste im Überblick {#die-vier-backends-im-überblick}

**Wähle das Backend nach Modellformat und Zyklusanforderungen, nicht nach Markentreue.** Jedes ist auf dem Broker-Pfad OpenAI-kompatibel, der Agent sieht also dieselbe API, unabhängig davon, welches darunter läuft.

| Backend | Rolle hinter dem Broker |
|---|---|
| **Ollama** | Keine Prozessverwaltung durch den Broker, natives Laden bei Bedarf und Entladen bei Leerlauf, GGUF-Modellspeicher |
| **vLLM** | Maximaler Durchsatz bei Parallelität und die breiteste OpenAI-Oberfläche auf einem Modell |
| **llama.cpp** | GGUF-Flexibilität auf knapper oder gemischter Hardware, feinkörnige Auslagerung auf die GPU |
| **Strata** | Ein Mixture-of-Experts-Modell, das weit größer als die GPU ist, mit Auslagerung in den Systemspeicher |

*Für die meisten Single-User-Agenten-Setups auf einer Consumer-GPU ist Ollama oder llama.cpp der Ausgangspunkt. Greife zu vLLM, wenn Parallelität zählt, und zu Strata, wenn das Modell weit größer als die Karte ist.*

## Wie der Vermittlungsdienst die Inferenzprozesse steuert {#wie-der-broker-die-backends-steuert}

**Der Ladezyklus ist der erste echte Unterschied.** Ollama verwaltet die Belegung seiner Modelle selbst. Die anderen drei laden ein Modell beim Prozessstart, ein Broker fährt sie also mit der ersten Anfrage hoch und fährt sie im Leerlauf herunter.

| Backend | Modellladen und Zyklus |
|---|---|
| **Ollama** | Natives Laden bei Bedarf mit der ersten Anfrage. Der Broker startet es nie. Entladen läuft über `keep_alive` |
| **vLLM** | Lädt ein Modell beim Prozessstart. Der Broker startet den Prozess mit der ersten Anfrage und stoppt ihn im Leerlauf |
| **llama.cpp** | Lädt ein GGUF beim Prozessstart. Der Broker startet und stoppt den `llama-server`-Prozess |
| **Strata** | Laden beim Prozessstart. Der Broker verwaltet Start und Stopp. Natives Leerlaufverhalten ist nicht dokumentiert |

Ollamas Laden bei Bedarf folgt der [API-Referenz von Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), in der `keep_alive` standardmäßig `5m` ist und ein Wert von `0` das Modell sofort entlädt. Der Broker steuert das nativ, statt einen Prozess zu beenden. Bei vLLM, llama.cpp und Strata bedeutet "Entladen bei Leerlauf", dass der Broker den Kindprozess in seinem Leerlaufdurchgang stoppt und den belegten VRAM freigibt.

**Ein Hinweis zum Leerlaufverhalten von vLLM.** vLLM bietet native Schlafmodus-Endpunkte, um den Speicher der Engine ohne vollen Neustart freizugeben und neu zu laden. Ein Broker, der den Prozess stoppt, nutzt diese Endpunkte nicht. Schränke jede Aussage "Leerlauf gibt VRAM frei" für vLLM auf das Prozessstopp-Verhalten ein, solange dein Broker den Schlafmodus nicht ansteuert.

______

## Gesundheitsprüfungen ohne Laden

**Eine Gesundheitsprüfung sollte dir sagen, dass ein Modell lebt, ohne ein kaltes Laden zu erzwingen.** Nur Ollama bietet eine vom Laden entkoppelte Prüfung. Die vom Broker verwalteten Laufzeiten werden auf Lebendigkeit geprüft, während ihr Prozess läuft, und ein entladenes Backend meldet sich als nicht geladen, statt zum Beantworten eines Pings gestartet zu werden.

| Backend | Lebendigkeitsprüfung ohne Modellladen |
|---|---|
| **Ollama** | `GET /api/tags` listet Modelle ohne Laden. Die Belegung zeigt `GET /api/ps` |
| **vLLM** | `GET /health`, während der Prozess läuft. Entladen zeigt sich als nicht geladen, ohne Start |
| **llama.cpp** | `GET /health` gibt 503 während des Ladens und 200, wenn bereit. Wird nur im Laufen geprüft |
| **Strata** | Eine Standard-Gesundheitsroute antwortet mit 200, während der vom Broker besessene Prozess läuft |

Ollamas `GET /api/ps` sticht heraus. Es meldet, was gerade im VRAM und im RAM liegt, eine Ansicht, die die anderen drei nicht ohne Laden bieten.

**Behandle llama.cpp `/health` als Bereitschaftsprüfung, nicht als reine Lebendigkeitsprüfung.** Die [README des Servers](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) dokumentiert eine 503-Antwort mit "Loading model" während des Ladens der Gewichte und eine 200-Antwort mit `{"status":"ok"}`, sobald bereit. Berücksichtige das 503-Fenster, wenn du Bereitschaftszeitlimits abstimmst.

Ein minimales Prüfpaar sieht so aus. Beide Befehle sind ungetestet und illustrativ, Host und Port sind gemäß der Redaktionsregel Platzhalter.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Dokumentiertes Verhalten von llama.cpp `/health`, aus der Server-README, geprüft am 20. Oktober 2026, keine erfasste Ausgabe:

```text
Lädt:     HTTP 503, Body meldet "Loading model"
Bereit:   HTTP 200, Body meldet {"status":"ok"}
```

## Steuerung über mehrere GPUs

**Jedes Backend verteilt ein Modell mit einem anderen Regler über Karten.** llama.cpp nutzt anteilige Aufteilungen, vLLM einen ganzzahligen Parallelitätsgrad, Ollama setzt die Platzierung am Daemon, und Strata hält die Aufteilung einsatzspezifisch.

| Backend | Mechanismus für mehrere GPUs |
|---|---|
| **Ollama** | Am Daemon über `CUDA_VISIBLE_DEVICES` und `OLLAMA_*` gesetzt, nicht vom Broker |
| **vLLM** | `--tensor-parallel-size` (ganzzahlig) und `--pipeline-parallel-size`, dazu `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` mit `--tensor-split`-Anteilen und `--n-gpu-layers`-Auslagerung |
| **Strata** | Zwei oder drei Karten desselben Herstellers teilen ein Modell. Genaue Split-Flags sind einsatzspezifisch |

Die praktische Aufteilung sieht so aus. vLLM will ganze GPUs und einen Parallelitätsgrad, zwei Karten bedeuten also `--tensor-parallel-size 2`. llama.cpp akzeptiert Anteile über `--tensor-split` und lagert eine gewählte Anzahl Schichten mit `--n-gpu-layers` aus, was zu ungleichen Karten oder einer Mischung aus Karte und CPU passt. Die öffentliche Dokumentation von Strata nennt zwei oder drei Karten eines Herstellers, die ein Modell teilen, und veröffentlicht kein Split-Flag im Broker-Stil. Behandle seine Multi-GPU-Zuordnung deshalb als einsatzspezifisch, nicht als bestätigte CLI.

______

## OpenAI-kompatible Oberfläche

**Alle vier bedienen `POST /v1/chat/completions` über den Broker**, mit Streaming und ohne, wobei das vorgelagerte Modell an die Modell-ID der Laufzeit gebunden ist. Über diesen gemeinsamen Boden hinaus gehen die Oberflächen auseinander.

| Backend | Bereitgestellte Endpunkte |
|---|---|
| **Ollama** | `/v1/chat/completions` OpenAI-kompatibel, dazu natives `/api/*`. Chat und Streaming |
| **vLLM** | Am breitesten: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, Anthropic `/v1/messages` |
| **llama.cpp** | OpenAI-Chat, Completions und Embeddings, Anthropic `/v1/messages`, eine Rerank-Route und schema-beschränktes JSON |
| **Strata** | `/v1` OpenAI-kompatibel, Anthropic `/v1/messages` und OpenAI Responses `/v1/responses` |

**Ein Detail bei vLLM wirkt sich auf das Routing aus.** vLLM ignoriert das OpenAI-Feld `user`, wie in der [Referenz zum Online-Serving von vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/) vermerkt. Wenn du dich auf Sticky-Session-Routing verlässt, steuere es mit dem eigenen Sitzungsheader des Brokers statt über den `user`-Wert, da vLLM `user` nicht beachtet.

**llama.cpp ergänzt schema-beschränkte Ausgabe.** Sein Server unterstützt GBNF-Grammatikbeschränkungen, du erzwingst also eine gültige JSON-Struktur im Backend. Beachte, dass die native Route `/completion` nicht OpenAI-kompatibel ist. Nutze `/v1/completions` für OpenAI-Clients.

## Quantisierung und Gewichtsformat

**Das Modellformat entscheidet, welches Backend du überhaupt erwägst.** Drei der vier leben in der GGUF-Welt. vLLM ist die Ausnahme.

| Backend | Quantisierung und Gewichtsformat |
|---|---|
| **Ollama** | GGUF-Modellspeicher, Quantisierung über `model:tag` gewählt, etwa `q4_0` oder `q8_0` |
| **vLLM** | Gewichte im Hugging-Face-Format, FP16 und BF16 plus AWQ, GPTQ und FP8, versionsabhängig |
| **llama.cpp** | GGUF, F16 und quantisiert, mit wählbarer KV-Cache-Quantisierung über `--cache-type-k` und `--cache-type-v` |
| **Strata** | GGUF, auf llama.cpp und ggml aufgebaut, mit Varianten IQ3_S, Q2_0 und IQ2_XS |

*Die Quantisierungsunterstützung von vLLM hängt von der Version ab. Binde jede Aussage zu AWQ, GPTQ oder FP8 an deine installierte vLLM-Version, statt eine feste Matrix anzunehmen.*

## VRAM-Realität vor der Entscheidung

**Die Größe der Gewichtsdatei ist eine Untergrenze, kein Budget.** Eine GGUF-Dateigröße in dezimalen GB nennt die Gewichte, nicht den laufenden Speicher. Addiere den KV-Cache, der mit der Kontextlänge wächst, plus Laufzeitpuffer.

Für ein Gefühl der Größenordnung bei einem Modell der 27B-Klasse zeigen veröffentlichte GGUF-Dateitabellen ein Qwen3.8 27B Q4_K_M-Gewicht mit **17,44 GB** und ein ISTA-DASLab GSQ-RCO IQ3_S-Gewicht mit **11,8 GB**. Eine 16-GiB-Karte fasst etwa 17,18 Milliarden Bytes, die Q4_K_M-Gewichte lassen also keinen Raum vor dem KV-Cache, IQ3_S schon. Das sind nur Gewichtsgrößen, sie enthalten keinen Laufzeitspeicher.

Leite hier keine vollen Budgets neu ab. Die Hardware-Leitfäden machen die Rechnung bereits:

- [Reichen 16 GB VRAM für ein lokales LLM?](/articles/is-16gb-vram-enough-local-llm/) für den 16-GiB-Fall.
- [Leitfaden zu lokalem KI-Modell, GPU und Kontext](/articles/local-ai-model-gpu-context-guide/) für die Zuordnung von Modellgröße zu Karte und Kontext.
- [Kurs zum sicheren lokalen KI-Server (auf Englisch)](https://simeononsecurity.com/local-ai-secure-server-course-start/) für den durchgängigen Aufbau.

### Berechne den verbleibenden Speicher

Teile im Beispiel mit **11,8 GB** die 11,8 Milliarden Byte durch 1.073.741.824. Das ergibt etwa **10,99 GiB**. Wenn alle diese Daten auf einem Gerät mit 16 GiB liegen, bleiben vor weiteren Speicherbelegungen etwa **5,01 GiB**. Belegen die Anzeige und andere Aufgaben bereits 2 GiB, bleiben etwa **3,01 GiB** für Kontext, Laufzeitpuffer und Reserve.

Vergleiche den höchsten Speicherverbrauch bei deiner längsten geplanten Anfrage mit der verfügbaren Kapazität. Eine kurze Chatantwort prüft nicht, ob die lange Anfrage in den Speicher passt.

## Strata und der Fall des überdimensionierten Modells

**Strata existiert für eine Aufgabe: ein Modell weit größer als die GPU laufen lassen.** Das [Strata-Projekt](https://github.com/Niko1221/Strata) betreibt Qwen3.8-Flash-Next, ein Mixture-of-Experts-Modell mit 125 Milliarden Parametern, auf einem Gaming-PC, indem häufig genutzte Experten auf der Karte bleiben und der volle Expertensatz im Systemspeicher. Das Projekt steht unter MIT-Lizenz und baut auf llama.cpp und ggml.

Ein veröffentlichter Drittanbieter-Lauf zeigt die Speicheraufteilung. Auf einer RTX 4060 Ti mit 16 GB VRAM und 64 GB RAM lud die gemeldete Konfiguration 46,84 GiB Expertengewichte und hielt 4.431 Experten mit 8,45 GiB GPU-Speicher resident, mit IQ3_S bei 65.536 Kontext. Diese Zahlen beschreiben einen gemeldeten Lauf auf einem Mixture-of-Experts-Modell. Verallgemeinere sie nicht auf ein dichtes 7B- oder 27B-Modell. Der [Artikel zu Strata und lokalem Coding mit OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) behandelt diese Konfiguration vollständig.

**Behandle die Zyklusdetails von Strata als brokerverwaltet.** Seine öffentliche Dokumentation beschreibt die App auf localhost und die Oberflächen OpenAI, Anthropic und Responses, veröffentlicht aber keinen Gesundheitspfad im Broker-Stil, keinen Mechanismus zum Herunterfahren bei Leerlauf und keine genauen Multi-GPU-Flags. Lass den Broker Start und Stopp besitzen und prüfe jedes native Leerlauf- oder Split-Verhalten gegen deine installierte Version.

______

## Welcher Inferenzdienst passt zur Bereitstellung {#welches-backend-hinter-deinem-broker}

**Ordne das Backend dem Modellformat, der GPU und der erwarteten Parallelität zu.** Die Regeln unten bilden die Unterschiede oben direkt ab.

- **Wähle Ollama, wenn du null Prozessverwaltung durch den Broker und natives Entladen bei Leerlauf willst.** Es ist das einzige Backend, das der Broker nicht startet. Es lädt bei Bedarf pro Anfrage, entlädt über `keep_alive` und bietet über `/api/ps` eine echte Belegungsansicht ohne Laden.
- **Wähle vLLM, wenn du Durchsatz bei Parallelität und die breiteste OpenAI-Oberfläche auf einem Modell brauchst.** Rechne mit einer langsamen ersten Anfrage, während es beim Start lädt, setze Bereitschaftszeitlimits großzügig und steuere Sticky-Routing mit dem Sitzungsheader des Brokers, da vLLM `user` ignoriert.
- **Wähle llama.cpp, wenn du GGUF-Flexibilität auf knapper oder gemischter Hardware willst.** Auslagerung pro Schicht, anteilige GPU-Aufteilungen, KV-Cache-Quantisierung, GBNF-beschränktes JSON und sowohl OpenAI- als auch Anthropic-Oberflächen. Denk an das 503-Fenster auf `/health` während des Ladens.
- **Wähle Strata, wenn das Ziel ein Mixture-of-Experts-Modell weit größer als die GPU ist.** Es hält heiße Experten auf der Karte und den Rest im RAM. Lass den Broker den Prozess verwalten und behandle Details zu Leerlauf, Gesundheit und Aufteilung als einsatzspezifisch.

| Wenn du willst | Beginne mit |
|---|---|
| **Keine Prozessbetreuung und natives Entladen** | Ollama |
| **Hohe Parallelität und die breiteste API-Oberfläche** | vLLM |
| **Feinkörnige Auslagerung auf einer kleinen oder gemischten GPU** | llama.cpp |
| **Ein MoE-Modell mit über 100B Parametern auf einer Consumer-Karte** | Strata |

## Inferenzdienste zu einer Gruppe zusammenfassen {#jedes-davon-hinter-einen-pool-stellen}

**Wenn ein öffentlicher Modellname Kapazität oder Failover braucht, gruppiere mehrere Backends in einem Broker-Pool.** Sticky-Routing hält eine Konversation für KV-Lokalität auf einem Pool-Mitglied warm, und Failover versucht bei einem Fehler ein anderes Mitglied, bevor das erste Byte eines Streams fließt. Failover wechselt nie still auf ein anderes Modell. Ein verschwundenes Mitglied wird durch die Gesundheitsprüfung ohne Laden als fehlerhaft markiert, statt zum Antworten gestartet zu werden.

Hier verdient sich der Broker seinen Platz. Der Agent behält einen Endpunkt und einen Modellnamen, während sich die Backend-Schicht darunter skaliert, entleert und erholt.

## Nächste Schritte

- Lies [Ein Endpunkt für jedes Modell: einen OpenAI-kompatiblen KI-Broker bauen (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) für die Schicht, die zu diesen Backends weiterleitet.
- Lies [Lokale und Cloud-KI automatisch in einem Mix routen (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) für die Mischung lokaler Backends mit gehosteten Modellen.
- Lies den Reihenmeister [Hermes Agent plus lokale KI: ein brokerisierter Agenten-Workflow (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/) für den vollen Stack.
- Dimensioniere deine Hardware mit dem [Leitfaden zu lokalem KI-Modell, GPU und Kontext](/articles/local-ai-model-gpu-context-guide/), bevor du dich auf ein Modell festlegst.

Mach weiter mit [Lektion 3: Der OpenAI-kompatible Broker (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
