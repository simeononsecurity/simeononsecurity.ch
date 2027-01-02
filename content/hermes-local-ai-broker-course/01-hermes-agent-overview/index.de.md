---
title: "Lektion 1: Hermes Agent für Sicherheit und Automatisierung: Profile, Skills und Bots erklärt"
date: 2026-10-21
lastmod: 2027-01-02
toc: true
draft: false
description: "Verstehe Hermes Agent und seine Teile, also Profile, Skills, Speicher, Bots, das Gateway und das Kanban-Board, und lerne, wann das persistente Modell einen projektbezogenen CLI-Coding-Agenten schlägt."
genre: ["Künstliche Intelligenz", "Automatisierung", "Selbst gehostet", "KI-Sicherheit"]
tags: ["hermes agent", "hermes profile", "Bots von Hermes", "bot-modus", "orchestrierung von ki-agenten", "Mehragentensysteme", "Aufgabenverteilung mit Kanban", "Agentenfähigkeiten", "progressive offenlegung", "persistenter speicher", "lokale ki-agenten", "openai-kompatibler endpunkt", "ollama", "vllm", "llama.cpp", "tailscale", "privater Netzzugang", "ki-broker", "Programmieragent für die Kommandozeile", "sicherheitsautomatisierung", "agent-profile", "Zugangsvermittlung für Agenten", "geplante agenten", "cron-agenten", "aufgabe delegieren", "subagenten", "selbst gehostete ki", "agentskills.io", "model context protocol", "heimlabor-ki"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Illustration mehrerer beschrifteter Agent-Profile, die mit einem gemeinsamen Koordinationsboard und einem lokalen Modellendpunkt vor dunklem Hintergrund verbunden sind"
coverCaption: ""
archive-tags: ["agent-gateway", "agent-skills", "cli-coding-agent", "hermes bots", "kanban-dispatcher", "multi-agent", "private edge"]
---
[Zurück zum Kurs zu Hermes Agent und lokaler KI (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent ist eine persistente Agentenplattform, kein einzelnes Chatfenster.** Jeder Assistent bekommt ein eigenes Home-Verzeichnis mit eigener Konfiguration, eigenem Speicher, eigenen Skills, eigenen Anmeldedaten und eigener geplanter Arbeit. Eine Installation betreibt mehrere benannte Agenten gleichzeitig und koordiniert sie über ein gemeinsames Board.

**Ein projektbezogener CLI-Coding-Agent lebt für eine Sitzung in einem Repository.** Hermes behält Zustand über Sitzungen und Projekte hinweg, liefert Nachrichten auf Chat-Plattformen und führt geplante Aufgaben selbstständig aus. Diese Seite definiert die Teile, ordnet die Begriffe zu und zeigt, wann das persistente Modell seinen zusätzlichen Einrichtungsaufwand verdient. Die Aussagen hier stammen aus der Hermes-Dokumentation, geprüft am **21. Oktober 2026**.

<!--more-->

## Die wichtigsten Punkte

- **Ein Profil ist ein eigenes Agenten-Zuhause**, mit eigener Konfiguration, eigenen Schlüsseln, eigenem Speicher, eigenen Skills, eigenen Cron-Jobs und eigener Datenbank.
- **Skills werden bei Bedarf geladen**, prozedurales Wissen gelangt also nur in den Prompt, wenn die Arbeit es verlangt.
- **Der Speicher bleibt klein und immer vorhanden**, während die Sitzungssuche unbegrenzten Rückgriff übernimmt.
- **Das Gateway hostet einen Dispatcher**, der Board-Karten an das auf jeder Karte genannte Profil weiterleitet.
- **Greife zu Hermes statt zu einem projektbezogenen CLI-Agenten**, wenn Arbeit über Sitzungen, Projekte, Zeitpläne oder mehrere koordinierte Agenten reicht.

## Bevor du beginnst

**Voraussetzungen:** eine funktionierende Hermes-Installation und Sicherheit auf der Kommandozeile. Du brauchst einen Modellanbieter, lokal oder gehostet, erreichbar über einen OpenAI-kompatiblen Endpunkt. Kanban- oder Multi-Agent-Erfahrung ist nicht nötig.

**Geschätzter Aufwand:** etwa 15 Minuten zum Lesen und rund eine Stunde, um ein zweites Profil und eine erste Board-Karte aufzusetzen. **Schwierigkeit:** Einsteiger bis Fortgeschritten.

**Umfang:** Dies ist die erste Seite der Reihe **Hermes Agent und lokale KI: ein brokerisierter Workflow**. Sie behandelt die Agentenschicht. Spätere Seiten behandeln die private Edge, den Broker und die Backends.

## Was ist Hermes Agent?

**Hermes Agent** ist das Produkt. **Der Agent** ist der laufende Assistent, der dir antwortet. **Ein Profil** ist das persistente Zuhause, das der Agent liest und beschreibt. Wenn du diese drei Begriffe auseinanderhältst, löst sich der größte Teil der Verwirrung um Multi-Agent-Setups.

Ein Profil ist ein eigenes Hermes-Home-Verzeichnis unter **`~/.hermes/profiles/<name>/`**. Jedes enthält eigene **`config.yaml`**, **`.env`**, **`SOUL.md`**, Erinnerungen, Sitzungen, Skills, Cron-Jobs und Zustandsdatenbank. Hermes behandelt ein Verzeichnis nur dann als Profil, wenn es eine Identitätsdatei wie `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` oder `state.db` trägt. Ein bloßer Ordner, der beim Anmelden zurückbleibt, wird ignoriert.

Die Begriffe rund um Profile haben präzise Bedeutungen. Nutze die Tabelle unten als Glossar für den Rest dieser Seite.

| Begriff | Bedeutung |
|---|---|
| **Profil** | Ein persistentes Hermes-Zuhause mit eigener Konfiguration, eigenen Schlüsseln, eigenem Speicher, eigenen Sitzungen, Skills, Cron und Zustand |
| **Agent** | Der laufende Assistent, der ein Profil nutzt. Der Produktname ist Hermes Agent |
| **Bot** | Ein Profil, das im Bot-Modus-Verzeichnis mit Avatar und angeheftetem Chat erscheint |
| **Messaging-Bot** | Ein Telegram-, Discord- oder Slack-Konto, das über sein Bot-Token mit dem Gateway verbunden ist |
| **Subagent** | Ein `delegate_task`-Kind mit neuer Konversation, gestartet für eine Denk-Teilaufgabe |

*Jeder Bot ist ein Profil. Nicht jedes Profil ist ein Bot.* Die [offizielle Dokumentation zu Profilen](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) nennt jede dieser Definitionen direkt.

## Ein eigenes Profilverzeichnis für jeden Assistenten {#profile-ein-zuhause-pro-agent}

**Erstelle ein Profil, und es wird zu einem eigenen Befehlsalias.** Ein Profil namens `coder` liefert dir sofort `coder chat`, `coder setup` und `coder gateway start`. Der Alias hält getrennte Agenten aus dem Zustand der jeweils anderen heraus.

Die folgenden Befehle richten ein zweites Profil ein. Sie sind ungetestete, illustrative Beispiele aus dem dokumentierten Schnellstart.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Halte einen Agenten pro Zuhause.** Wenn du zwei Agentenprozesse auf dasselbe Profil richtest, schreiben beide automatisch Speicher, und jeder lädt beim Sitzungsstart die Einträge des anderen in seinen System-Prompt. Zwei Schreiber in einem Zuhause häufen gegenseitig ihre Einträge zu einem Zustand an, den niemand verfasst hat. Die Lösung ist ein Profil pro Agent, mit einem externen Speicheranbieter, wenn Agenten teilen müssen.

**Warum das für Sicherheit und Automatisierung zählt:** getrennte Profile geben getrennte Anmeldedaten und getrennte Audit-Spuren. Ein Recherche-Agent mit Leseschlüsseln und ein Deploy-Agent mit Schreibschlüsseln teilen nie eine `.env`, ein Fehler im einen erreicht also nicht den anderen.

## Verfahrenswissen bei Bedarf laden {#skills-wissen-auf-abruf}

**Skills sind Wissensdokumente auf Abruf, geladen mit progressiver Offenlegung.** Der Agent listet Skills zuerst auf, öffnet einen, wenn eine Aufgabe passt, und liest eine verlinkte Datei nur, wenn er das Detail braucht. Voller Inhalt gelangt erst im letzten Schritt in den Prompt, was den Tokenverbrauch niedrig hält.

Das Lademuster hat drei Stufen:

- **`skills_list()`** liefert den Katalog aus Namen und einzeiligen Auslösern, etwa 3.000 Tokens.
- **`skill_view(name)`** lädt den vollständigen `SKILL.md`-Inhalt eines Skills, wenn die Arbeit es verlangt.
- **`skill_view(name, path)`** öffnet eine verlinkte Referenz, Vorlage oder ein Skript innerhalb des Skills.

Skills liegen in **`~/.hermes/skills/`**, der maßgeblichen Quelle. Mitgelieferte Skills werden bei der Installation und bei jedem `hermes update` eingespielt. Aus dem Hub installierte und vom Agenten erstellte Skills landen am selben Ort, und ein Profil meldet sich mit einer `.no-bundled-skills`-Markierung ab. Das Format folgt dem [offenen Standard agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), ein für einen Host geschriebener Skill ist also auf einem anderen lesbar.

> **Wichtigster Punkt:** Skills skalieren Wissen, ohne jeden Prompt aufzublähen. Der Agent zahlt die Tokenkosten eines Verfahrens erst, wenn er das Verfahren ausführt.

## Speicher und bedarfsgeladene Anleitungen {#speicher-versus-skills}

**Speicher ist ein kleiner, immer vorhandener Faktenspeicher. Skills sind Verfahren auf Abruf.** Diese beiden zu vermischen ist ein häufiger Fehler, deshalb ist die Trennung unten wichtig. Der Speicher reist in jedem Durchlauf im System-Prompt mit und bleibt winzig. Skills laden nur bei Bedarf und halten so den langen Stoff.

| Speicher | Was er hält | Größe und Laden |
|---|---|---|
| **`MEMORY.md`** | Fakten zur Umgebung, Konventionen, Lehren | 2.200 Zeichen (etwa 800 Tokens), immer im Prompt |
| **`USER.md`** | Identität und Vorlieben des Nutzers | 1.375 Zeichen (etwa 500 Tokens), immer im Prompt |
| **Skills** | Prozedurales Wissen | Bei Bedarf geladen, keine Promptkosten bis zum Öffnen |
| **Sitzungssuche** | Rückgriff auf "haben wir X besprochen" | Unbegrenzt, Volltextsuche über vergangene Sitzungen |

Beide Speicherdateien liegen in **`~/.hermes/memories/`** und werden beim Sitzungsstart als eingefrorene Momentaufnahme eingespeist. **Der Speicher verdichtet sich nicht automatisch.** Ein Schreibvorgang über dem Zeichenlimit gibt einen Fehler zurück, statt Einträge still zu verwerfen. Der Agent konsolidiert oder entfernt Einträge also im selben Durchlauf und versucht es erneut. Die Sitzungssuche, gestützt auf Volltextsuche in der Zustandsdatenbank, ist das separate Werkzeug für unbegrenzten Rückgriff. Die [Dokumentation zum persistenten Speicher](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) beschreibt beide Verhaltensweisen.

## Hermes Agent-Profile und Konten für Nachrichtendienste {#bots-und-messaging-bots}

**Ein Bot ist ein Profil, ohne neues Primitiv zum Lernen.** Der Bot-Modus ist eine Desktop-Oberfläche über dem Profil, ein Bot hat also eigene Rolle, eigenes Modell, eigenen Speicher, eigene Skills und eigenen Avatar, alles unter `~/.hermes/profiles/<name>/` gespeichert. Die CLI erreicht denselben Agenten mit `hermes -p <bot> chat`, und die Routinen eines Bots erscheinen in `hermes cron list`.

Das Wort "Bot" hat zwei Bedeutungen, halte sie also auseinander:

- Ein **Bot** ist ein Profil, das im Bot-Modus-Verzeichnis erscheint. Du baust einen Spezialisten einmal, und er bleibt verfügbar.
- Ein **Messaging-Bot** ist ein Plattformkonto, etwa ein Telegram- oder Discord-Konto, das über das Gateway verbunden und durch sein Bot-Token identifiziert wird.

Ein **Subagent** ist keines von beiden. Er ist ein `delegate_task`-Kind mit neuer Konversation, gestartet für eine Denk-Teilaufgabe und verschwunden, wenn die Teilaufgabe endet. Die [Dokumentation zum Bot-Modus](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) bestätigt die Gleichsetzung von Bot und dem dahinterliegenden Profil.

## Nachrichtenvermittlung und Aufgabenverteilung {#das-gateway-und-der-dispatcher}

**Das Gateway ist der langlebige Hostprozess.** Es liefert Plattformnachrichten, führt Cron und Routinen aus und hostet standardmäßig den Kanban-**Dispatcher**. Nur ein Gateway besitzt den Dispatcher, Gateways laufen also nie um die Wette, um dieselbe Arbeit zu starten. Andere Gateway-Instanzen pro Profil schalten den Dispatcher ab und behalten die Nachrichtenzustellung beim Profil.

Der Dispatcher ist eine Schleife, standardmäßig alle 60 Sekunden, mit festen Aufgaben:

- **Fördert** bereite Aufgaben und holt veraltete oder abgestürzte Beanspruchungen zurück.
- **Beansprucht** eine Aufgabe atomar, damit zwei Worker nie dieselbe Karte greifen.
- **Startet** das auf der Karte genannte Profil als eigenen Betriebssystemprozess.

**Unbekannter Zuständiger bedeutet stilles Verwerfen.** Eine Karte, deren Zuständiger kein echter Profilname ist, wird nie ausgeliefert und wartet ohne Fehler. Verankere jede Karte in einem Profil aus `hermes profile list`, bevor du sie erstellst. Dieser einzelne Fehlermodus verursacht mehr hängende Boards als jeder andere.

## Aufgaben mit einer Kanban-Tafel koordinieren {#das-kanban-board-koordinierte-arbeit}

**Das Board macht aus mehreren Profilen eine Arbeitspipeline.** Jede Arbeitseinheit ist eine **Karte**, mit Zuständigem, Status, Eltern, Kindern, Kommentaren und Übergabe. Der Dispatcher ordnet den Zuständigen einer Karte einem Profil zu und führt das passende Profil im angehefteten Arbeitsbereich der Karte aus, mit der Aufgabenidentität in seiner Umgebung und einem Leitfadenblock im System-Prompt.

Abhängigkeiten steuern den Fluss. Eine Kindkarte wartet im Backlog, bis jedes Elternteil **done** erreicht, und wird dann zu **ready** befördert. Die ursprünglich zerlegte Aufgabe bleibt als Elternteil am Leben, damit ihr Orchestrator aufwacht und das Ergebnis bewertet, sobald die Kinder fertig sind.

Der dokumentierte Lebenszyklus führt eine Beanspruchung durch eine feste Menge von Zuständen:

| Phase | Bedeutung |
|---|---|
| **ready** | Befördert und wartet auf einen freien Worker |
| **running** | Beansprucht, ein Workerprozess ist aktiv |
| **review** | Zur zweiten Prüfung vor done übergeben |
| **blocked** | Wartet auf menschliche Eingabe oder eine externe Abhängigkeit |
| **done / archiviert** | Endzustand, Ergebnis festgehalten |

Worker steuern das Board über ein eigenes **`kanban_*`-Werkzeugset**, nicht durch Aufrufe von `hermes kanban` in der Shell. Die Abschlusszusammenfassung eines Workers ist eine Selbstauskunft, kein geprüfter Fakt. Bei allem mit Nebenwirkungen, etwa geschriebenen Dateien oder Uploads, prüft der Orchestrator oder eine Review-Spur die Ausgabe unabhängig nach, bevor die Arbeit gilt. Die [Kanban-Referenz](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) dokumentiert Board, Lebenszyklus und Werkzeugset.

## Wann Hermes Agent einen projektbezogenen CLI-Agenten schlägt {#wann-hermes-einen-projektbezogenen-cli-agenten-schlägt}

**Ein projektbezogener CLI-Coding-Agent ist auf ein Repository für eine Sitzung begrenzt.** Er ist das richtige Werkzeug für gezielte Änderungen in einem Checkout. Hermes ergänzt Persistenz, Zeitplanung, Messaging und Multi-Agent-Koordination, zum Preis von mehr Einrichtung. Wähle nach der Form der Arbeit, nicht nach der Marke.

| Arbeitslast | Besser geeignet | Warum |
|---|---|---|
| **Einmalige Änderungen in einem Repository** | Projektbezogener CLI-Agent | Sitzungsgebunden, keine dauerhafte Infrastruktur |
| **Arbeit über Sitzungen hinweg fortsetzen** | Hermes-Profil | Speicher und Skills bleiben im Profil-Zuhause |
| **Mehrere Agenten an einer gemeinsamen Aufgabe** | Hermes-Kanban-Board | Dauerhafte Karten, Eltern und Auslieferung mit einem Eigentümer |
| **Geplante oder wiederkehrende Aufgaben** | Hermes Cron und Routinen | Aufgaben laufen unter dem Gateway ohne anwesenden Menschen |
| **Zustellung auf Chat-Plattformen** | Hermes-Messaging-Bot | Das Gateway leitet Telegram, Discord oder Slack weiter |
| **Getrennte Anmeldedaten pro Rolle** | Hermes-Profile | Jedes Zuhause hat eigene `.env` und eigene Audit-Spur |

*Für eine modellzentrierte Sicht auf die Software rund um einen Modellaufruf siehe den Begleitleitfaden zu Agent-Harnesses unter [Nächste Schritte](#nächste-schritte).* Die kurze Regel: Greife zu Hermes, wenn Zustand, Zeitplan, Isolation oder Koordination eine einzelne Sitzung überdauern. Behalte einen projektbezogenen CLI-Agenten für begrenzte Aufgaben im Repository.

## Wo lokale Modelle hineinpassen

**Ein Profil ermittelt sein Modell aus `config.yaml`, der Endpunkt ist also Konfiguration, nicht Code.** Hermes spricht über `provider: "custom"` mit jedem OpenAI-kompatiblen Endpunkt, und die Aliasse `ollama`, `vllm` und `llamacpp` zeigen mit einer `base_url` auf denselben benutzerdefinierten Pfad. Eine Basis-URL bedient jedes Modell, das der Endpunkt auflistet.

Die Reihe stapelt vier Schichten. Der Agent sitzt oben, und jede Schicht darunter verbirgt ein Anliegen vor der Schicht darüber:

- **Agenten** sind die auf dieser Seite beschriebenen Hermes-Profile und Bots.
- **Private Edge** ist **Tailscale Aperture**, ein Gateway über Tailnet-Identität ohne öffentliche Ports, sodass nur Geräte in deinem Tailnet es erreichen.
- **Broker** ist ein backendunabhängiger, OpenAI-kompatibler Endpunkt vor mehreren Modellservern.
- **Backends** sind die Dienstprozesse wie Ollama, vLLM, llama.cpp oder Strata, je ein Endpunkt.

Eine öffentliche Edge wie LiteLLM liegt außerhalb dieser Reihe, die stattdessen den privaten, nur im Tailnet erreichbaren Weg nutzt. Der folgende Profilauszug richtet einen Agenten auf eine private Edge. Er ist ein ungetestetes, illustratives Beispiel, und jeder Wert in spitzen Klammern ist ein Platzhalter.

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

**Trage die echten Werte ein, wenn der Endpunkt sie zu niedrig meldet.** Eine OpenAI-kompatible Edge kündigt manchmal ein falsches Kontextfenster an oder erwartet `/v1/chat/completions`, während ein Profil standardmäßig eine Messages-API nutzt. Setze `model_overrides.<provider>.<model>.context_window` und `model.api_mode: chat_completions`, um das Raten zu beenden. Eine Kanban-Karte mit `model=` oder `provider=` überschreibt das Profil für diese eine Karte.

## Praxisbeispiel: Arbeit auf zwei Profile verteilen

**Das Muster ist eine Elternkarte und ein gesteuertes Kind.** Ein Rechercheprofil sammelt Quellen, danach entwirft ein Schreibprofil aus der fertigen Recherche. Das Kind bleibt im Backlog, bis das Elternteil done erreicht.

Diese Befehle sind ungetestete, illustrative Beispiele. Ersetze jeden Platzhalter und füge niemals einen echten Host, Schlüssel oder Nutzerpfad in eine Karte ein.

```bash
hermes kanban create "Recherche: Quellen für den Retrieval-Korpus" \
  --assignee researcher

hermes kanban create "Entwurf: Leitfaden zur Korpus-Erfassung" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Innerhalb eines Orchestrator-Agenten läuft derselbe Ablauf als Werkzeugaufrufe statt als CLI-Verben. Der Agent ruft `kanban_create` für das Elternteil auf, merkt sich die zurückgegebene ID und ruft dann `kanban_create` für das Kind mit der gemerkten ID in `parents` auf. Das Schreibprofil liest die Recherche über sein eigenes `kanban_show`, das die Übergabe des Elternteils als Grundwahrheit zurückgibt.

Starte den Host, der das Board betreibt, mit den folgenden Befehlen. Sie sind ungetestete, illustrative Beispiele.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Erwartetes Ergebnis:** Die Schreibkarte bleibt im Backlog und wird in dem Moment zu ready befördert, in dem die Recherchekarte done erreicht, und der Dispatcher startet das Schreibprofil im Arbeitsbereich der Karte.

### Prüfe die erste Übergabe

Die Recherche- und Schreibkarten oben bilden eine **Abfolge**. Am Anfang ist nur eine Karte zur Bearbeitung bereit. Um die parallele Verteilung auf Papier zu zeigen, zeichne neben der Quellenprüfung eine zweite, unabhängige Recherchekarte für die Lizenzbedingungen. Lass den Autor auf beide Ergebnisse warten. Wenn die Quellenprüfung zuerst fertig ist, fehlen ihm weiterhin die Angaben zu den Nutzungsrechten.

Ordne jede Übergabe vor dem Schreiben einer konkreten Textstelle zu. Wenn eine erledigte Karte auf ein nicht zugängliches Dokument verweist, ist die zugehörige Aussage weiterhin ungeprüft.

## Fehlerbehebung

Häufige Fehlermodi, jeder so formuliert, dass du ihn erkennst, bevor er eine Stunde kostet.

- **Unbekannter Zuständiger, hängende Karte.** Eine Karte, deren Zuständiger kein echtes Profil ist, wird nie ausgeliefert und zeigt keinen Fehler. Prüfe den Namen gegen `hermes profile list`, bevor du die Karte erstellst.
- **Statuszeile hinkt der Realität hinterher.** Ein Gateway meldet Leerlauf, während ein Worker seinen letzten Durchlauf beendet, und der Dispatcher räumt einen fertigen Worker erst nach kurzer Verzögerung ab. Prüfe das Endereignis der Aufgabe, nicht die Statuszeile, um ein beendetes Laufen zu bestätigen.
- **Selbst gemeldeter Abschluss ist keine Verifikation.** Eine `kanban_complete`-Zusammenfassung ist eine Behauptung. Bei externen Nebenwirkungen verlange einen Pfad, eine URL oder eine ID und prüfe sie, bevor du die Arbeit als fertig bezeichnest.
- **Genehmigungsaufforderungen bei geschützten Dateien.** Schreiben in `.env` oder Anbieterkonfiguration löst eine Befehlsgenehmigung aus, und ein headless Worker bleibt dabei hängen. Halte Worker von geschützten Dateien fern, außer die Aufgabe verlangt sie, und lass einen Worker nie ein Geheimnis eintippen.
- **Zwei Agenten, ein Zuhause.** Ein geteiltes Profil zwischen Prozessen häuft automatisch geschriebenen Speicher zu einem Zustand an, den niemand verfasst hat. Gib jedem Agenten ein eigenes Profil.
- **Endpunkt meldet Kontext zu niedrig oder falschen API-Modus.** Eine OpenAI-kompatible Edge kündigt ein falsches Fenster an oder erwartet eine andere Route, was stillen Rückfall oder 404er erzeugt. Setze `context_window` und `api_mode` ausdrücklich.
- **Speicherschreiben abgelehnt.** Ein Speicherschreiben über dem Limit gibt einen Fehler zurück, statt Einträge zu verwerfen. Konsolidiere oder entferne Einträge im selben Durchlauf und versuche es erneut.

## Nächste Schritte

Du kennst jetzt die Teile von Hermes Agent und den Punkt, an dem das persistente Modell seine Einrichtung verdient. Mach mit dem Rest der Reihe und den verwandten Leitfäden unten weiter.

- Baue ein Verzeichnis und verteile Arbeit in [Hermes-Bots und Profile: ein Fan-Out-Workflow (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Setze einen Endpunkt vor mehrere Modellserver in [Der OpenAI-kompatible KI-Broker (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Ergänze die private Edge nur im Tailnet in [Tailscale Aperture als lokales KI-Gateway (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Lies die vollständige Architektur in [Hermes Agent und lokale KI: ein brokerisierter Workflow (auf Englisch)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Vergleiche die Software rund um einen Modellaufruf in [Die besten KI-Agent-Harnesses](/articles/best-ai-agent-harnesses/).
- Schreibe die Repository-Regeln, die deine Agenten lesen, in [AGENTS.md und CLAUDE.md für Coding-Agenten schreiben](/articles/effective-ai-agents-md-context/).
- Beginne mit den Grundlagen im [Kurs für praktische KI-Workflows](/effective-ai-course-start/).

Mach weiter mit [Lektion 2: Ein Backend wählen](/hermes-local-ai-broker-course/02-choose-a-backend/).
