---
title: "Lekcja 1: Hermes Agent do bezpieczeństwa i automatyzacji: profile, umiejętności i boty wyjaśnione"
date: 2026-10-21
lastmod: 2026-12-31
toc: true
draft: false
description: "Poznaj Hermes Agent i jego części, takie jak profile, umiejętności, pamięć, boty, brama i tablica kanban, i dowiedz się, kiedy trwały model bije agenta CLI dla pojedynczego projektu."
genre: ["Sztuczna inteligencja", "Automatyzacja", "Hostowanie własne", "Bezpieczeństwo AI"]
tags: ["hermes agent", "profile hermes", "boty hermes", "tryb bota", "orkiestracja agentów AI", "multiagentowy", "dyspozytor kanban", "umiejętności agenta", "stopniowe ujawnianie", "trwała pamięć", "lokalni agenci AI", "punkt końcowy zgodny z OpenAI", "ollama", "vllm", "llama.cpp", "tailscale", "prywatna krawędź", "broker AI", "agent kodujący CLI", "automatyzacja bezpieczeństwa", "profile agentów", "brama agentów", "agenci według harmonogramu", "agenci cron", "delegowanie zadań", "podagenci", "AI hostowana samodzielnie", "agentskills.io", "protokół kontekstu modelu", "AI w domowym laboratorium"]
cover: "/img/cover/hermes-agent-overview-security-automation.webp"
coverAlt: "Ilustracja kilku oznaczonych profili agentów połączonych ze wspólną tablicą koordynacji i lokalnym punktem końcowym modelu na ciemnym tle"
coverCaption: ""
---
[Wróć do kursu Hermes Agent i lokalna AI (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Hermes Agent to trwała platforma agentowa, a nie pojedyncze okno czatu.** Daje każdemu asystentowi własny katalog domowy z osobną konfiguracją, pamięcią, umiejętnościami, poświadczeniami i pracą według harmonogramu. Jedna instalacja uruchamia kilka nazwanych agentów naraz i koordynuje je przez wspólną tablicę.

**Agent kodujący CLI dla pojedynczego projektu żyje w jednym repozytorium przez jedną sesję.** Hermes zachowuje stan między sesjami i projektami, dostarcza wiadomości na platformach czatu i samodzielnie uruchamia zadania według harmonogramu. Ta strona definiuje części, mapuje terminy i pokazuje, kiedy trwały model zasługuje na dodatkową konfigurację. Twierdzenia tutaj pochodzą z dokumentacji Hermes sprawdzonej **21 października 2026 r.**

<!--more-->

## Najważniejsze wnioski

- **Profil to osobny dom agenta**, z własną konfiguracją, kluczami, pamięcią, umiejętnościami, zadaniami cron i bazą danych.
- **Umiejętności ładują się na żądanie**, więc wiedza proceduralna wchodzi do promptu tylko wtedy, gdy praca jej potrzebuje.
- **Pamięć pozostaje mała i zawsze obecna**, a wyszukiwanie sesji obsługuje nieograniczone przypominanie.
- **Brama hostuje jednego dyspozytora**, który kieruje karty z tablicy do profilu wskazanego na każdej karcie.
- **Wybieraj Hermes zamiast agenta CLI dla pojedynczego projektu**, gdy praca obejmuje wiele sesji, projektów, harmonogramów lub kilku skoordynowanych agentów.

## Zanim zaczniesz

**Wymagania wstępne:** działająca instalacja Hermes i swoboda w wierszu poleceń. Potrzebujesz jednego dostawcy modelu, lokalnego lub hostowanego, dostępnego przez punkt końcowy zgodny z OpenAI. Doświadczenie z kanban lub wieloma agentami nie jest wymagane.

**Szacowany czas:** około 15 minut czytania i mniej więcej godzina na postawienie drugiego profilu i pierwszej karty na tablicy. **Poziom trudności:** od podstawowego do średniego.

**Zakres:** to pierwsza strona w serii **Hermes Agent i lokalna AI: workflow z brokerem**. Obejmuje warstwę agentów. Kolejne strony opisują prywatną krawędź, brokera i backendy.

## Czym jest Hermes Agent?

**Hermes Agent** to produkt. **Agent** to działający asystent, który Ci odpowiada. **Profil** to trwały dom, z którego agent czyta i do którego pisze. Rozdzielenie tych trzech terminów usuwa większość zamieszania wokół konfiguracji wielu agentów.

Profil to osobny katalog domowy Hermes w **`~/.hermes/profiles/<name>/`**. Każdy zawiera własny **`config.yaml`**, **`.env`**, **`SOUL.md`**, wspomnienia, sesje, umiejętności, zadania cron i bazę danych stanu. Hermes traktuje katalog jako profil tylko wtedy, gdy zawiera plik tożsamości, taki jak `config.yaml`, `.env`, `SOUL.md`, `profile.yaml`, `auth.json` lub `state.db`. Pusty folder pozostawiony przez logowanie jest ignorowany.

Słowa wokół profili mają precyzyjne znaczenia. Użyj poniższej tabeli jako słownika w dalszej części strony.

| Termin | Znaczenie |
|---|---|
| **profil** | Trwały dom Hermes z własną konfiguracją, kluczami, pamięcią, sesjami, umiejętnościami, cron i stanem |
| **agent** | Działający asystent korzystający z profilu. Nazwa produktu to Hermes Agent |
| **Bot** | Profil widoczny na liście trybu bota z awatarem i przypiętym czatem |
| **bot komunikatora** | Konto Telegram, Discord lub Slack podłączone do bramy przez swój token bota |
| **podagent** | Potomek `delegate_task` z nową rozmową, tworzony do podzadania rozumowania |

*Każdy bot to profil. Nie każdy profil to bot.* [Oficjalna dokumentacja profili](https://hermes-agent.nousresearch.com/docs/user-guide/profiles) podaje każdą z tych definicji bezpośrednio.

## Profile: jeden dom na agenta

**Utwórz profil, a stanie się własnym aliasem poleceń.** Profil o nazwie `coder` daje od razu `coder chat`, `coder setup` i `coder gateway start`. Alias trzyma osobne agenty z dala od stanu innych.

Poniższe polecenia stawiają drugi profil. Są nieprzetestowanymi przykładami ilustracyjnymi zaczerpniętymi z udokumentowanego szybkiego startu.

```bash
hermes profile create researcher
researcher setup
researcher chat
```

**Trzymaj jednego agenta na dom.** Wskazanie dwóch procesów agenta na ten sam profil powoduje, że oba automatycznie zapisują pamięć, a każdy ładuje zapisy drugiego do promptu systemowego na początku sesji. Dwóch piszących w jednym domu łączy swoje wpisy w stan, którego nikt nie stworzył. Rozwiązaniem jest jeden profil na agenta, z zewnętrznym dostawcą pamięci, gdy agenci muszą współdzielić dane.

**Dlaczego czytelnik zajmujący się bezpieczeństwem lub automatyzacją powinien się tym przejmować:** osobne profile dają osobne poświadczenia i osobne ścieżki audytu. Agent badawczy z kluczami tylko do odczytu i agent wdrożeniowy z kluczami do zapisu nigdy nie dzielą `.env`, więc błąd w jednym nie dociera do drugiego.

## Umiejętności: wiedza na żądanie

**Umiejętności to dokumenty wiedzy ładowane na żądanie przez stopniowe ujawnianie.** Agent najpierw wyświetla listę umiejętności, otwiera jedną, gdy zadanie pasuje, i czyta powiązany plik tylko wtedy, gdy potrzebuje szczegółów. Pełna treść wchodzi do promptu dopiero na ostatnim kroku, co ogranicza zużycie tokenów.

Wzorzec ładowania ma trzy poziomy:

- **`skills_list()`** zwraca katalog nazw i jednowierszowych wyzwalaczy, około 3000 tokenów.
- **`skill_view(name)`** ładuje pełną treść `SKILL.md` jednej umiejętności, gdy praca tego wymaga.
- **`skill_view(name, path)`** otwiera powiązane odniesienie, szablon lub skrypt wewnątrz umiejętności.

Umiejętności znajdują się w **`~/.hermes/skills/`**, źródle prawdy. Dołączone umiejętności są zasiewane przy instalacji i przy każdym `hermes update`. Umiejętności zainstalowane z huba i utworzone przez agenta trafiają w to samo miejsce, a profil rezygnuje z nich znacznikiem `.no-bundled-skills`. Format jest zgodny z [otwartym standardem agentskills.io](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills), więc umiejętność napisana dla jednego hosta działa na innym.

> **Kluczowy wniosek:** umiejętności skalują wiedzę bez rozdymania każdego promptu. Agent płaci koszt tokenów procedury tylko wtedy, gdy ją wykonuje.

## Pamięć kontra umiejętności

**Pamięć to mały, zawsze obecny magazyn faktów. Umiejętności to procedury na żądanie.** Mieszanie obu to częsty błąd, dlatego poniższy podział ma znaczenie. Pamięć jedzie w promptcie systemowym w każdej turze, więc pozostaje niewielka. Umiejętności ładują się tylko wtedy, gdy są istotne, więc mieszczą długi materiał.

| Magazyn | Co zawiera | Rozmiar i ładowanie |
|---|---|---|
| **`MEMORY.md`** | Fakty o środowisku, konwencje, lekcje | 2200 znaków (około 800 tokenów), zawsze w promptcie |
| **`USER.md`** | Tożsamość i preferencje użytkownika | 1375 znaków (około 500 tokenów), zawsze w promptcie |
| **umiejętności** | Wiedza proceduralna | Ładowane na żądanie, brak kosztu promptu do otwarcia |
| **wyszukiwanie sesji** | Przypominanie „czy rozmawialiśmy o X" | Nieograniczone, wyszukiwanie pełnotekstowe w poprzednich sesjach |

Oba pliki pamięci znajdują się w **`~/.hermes/memories/`** i są wstrzykiwane jako zamrożona migawka na początku sesji. **Pamięć nie kompaktuje się automatycznie.** Zapis przekraczający limit znaków zwraca błąd zamiast po cichu usuwać wpisy, więc agent konsoliduje lub usuwa wpisy w tej samej turze i ponawia próbę. Wyszukiwanie sesji, oparte na wyszukiwaniu pełnotekstowym w bazie stanu, to osobne narzędzie do nieograniczonego przypominania. [Dokumentacja trwałej pamięci](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory) opisuje oba zachowania.

## Boty i boty komunikatorów

**Bot to profil, bez nowego elementu do nauki.** Tryb bota to interfejs pulpitu nad profilem, więc bot ma własną rolę, model, pamięć, umiejętności i awatar, wszystko przechowywane w `~/.hermes/profiles/<name>/`. CLI dociera do tego samego agenta poleceniem `hermes -p <bot> chat`, a rutyny bota pojawiają się w `hermes cron list`.

Słowo „bot" ma dwa znaczenia, więc trzymaj je osobno:

- **Bot** to profil widoczny na liście trybu bota. Budujesz specjalistę raz i pozostaje dostępny.
- **Bot komunikatora** to konto platformy, takie jak konto Telegram lub Discord, połączone przez bramę i identyfikowane przez swój token bota.

**Podagent** to ani jedno, ani drugie. To potomek `delegate_task` z nową rozmową, tworzony do podzadania rozumowania i znikający po jego zakończeniu. [Dokumentacja trybu bota](https://hermes-agent.nousresearch.com/docs/user-guide/bot-mode) potwierdza równoważność bota i profilu za nim.

## Brama i dyspozytor

**Brama to długotrwały proces hosta.** Dostarcza wiadomości platform, uruchamia cron i rutyny oraz domyślnie hostuje **dyspozytora** kanban. Tylko jedna brama posiada dyspozytora, więc bramy nigdy nie ścigają się o uruchomienie tej samej pracy. Inne bramy na profil wyłączają dyspozytora i zachowują dostarczanie wiadomości po stronie profilu.

Dyspozytor to pętla, domyślnie co 60 sekund, ze stałym zestawem obowiązków:

- **Promuje** gotowe zadania i odzyskuje nieaktualne lub przerwane roszczenia.
- **Roszczy** zadanie atomowo, aby dwóch pracowników nigdy nie chwyciło tej samej karty.
- **Uruchamia** profil wskazany na karcie jako własny proces systemu operacyjnego.

**Nieznany przypisany oznacza ciche odrzucenie.** Karta, której przypisany nie jest prawdziwą nazwą profilu, nigdy nie jest wysyłana i czeka bez błędu. Spraw, aby każda karta była oparta na profilu z `hermes profile list`, zanim ją utworzysz. Ten pojedynczy tryb awarii powoduje więcej zablokowanych tablic niż jakikolwiek inny.

## Koordynuj zadania na tablicy Kanban {#tablica-kanban-skoordynowana-praca}

**Tablica zamienia kilka profili w potok pracy.** Każda jednostka pracy to **karta**, z przypisanym, statusem, rodzicami, dziećmi, komentarzami i przekazaniem. Dyspozytor dopasowuje przypisanego karty do profilu i uruchamia dopasowany profil w przypiętym obszarze roboczym karty, z tożsamością zadania ustawioną w środowisku i blokiem wskazówek dodanym do promptu systemowego.

Zależności sterują przepływem. Karta podrzędna czeka w zaległościach, aż każdy rodzic osiągnie stan **done**, a następnie awansuje do **ready**. Oryginalne rozłożone zadanie pozostaje żywe jako rodzic, aby jego orkiestrator obudził się i ocenił wynik po zakończeniu dzieci.

Udokumentowany cykl życia przeprowadza roszczenie przez stały zestaw stanów:

| Etap | Znaczenie |
|---|---|
| **ready** | Promowany i czeka na wolnego pracownika |
| **running** | Zarezerwowany, proces pracownika jest aktywny |
| **review** | Przekazany do drugiej kontroli przed ukończeniem |
| **blocked** | Czeka na wkład człowieka lub zależność zewnętrzną |
| **done / archived** | Końcowy, wynik zapisany |

Pracownicy sterują tablicą przez dedykowany **zestaw narzędzi `kanban_*`**, a nie przez wywoływanie `hermes kanban` w powłoce. Podsumowanie ukończenia pracownika to samoopis, nie zweryfikowany fakt. W przypadku wszystkiego ze skutkami ubocznymi, takimi jak zapisane pliki lub przesłane dane, orkiestrator lub ścieżka recenzenta niezależnie sprawdza wynik, zanim praca zostanie uznana za ostateczną. [Dokumentacja referencyjna kanban](https://hermes-agent.nousresearch.com/docs/user-guide/features/kanban) opisuje tablicę, cykl życia i zestaw narzędzi.

## Kiedy Hermes Agent wygrywa z agentem CLI dla pojedynczego projektu {#kiedy-hermes-wygrywa-z-agentem-cli-dla-pojedynczego-projektu}

**Agent kodujący CLI dla pojedynczego projektu jest ograniczony do jednego repozytorium na jedną sesję.** To właściwe narzędzie do skupionych edycji w kopii roboczej. Hermes dodaje trwałość, harmonogramy, komunikację i koordynację wielu agentów, kosztem większej konfiguracji. Wybieraj według kształtu pracy, nie według marki.

| Obciążenie | Lepsze dopasowanie | Dlaczego |
|---|---|---|
| **Jednorazowe edycje w jednym repozytorium** | Agent CLI dla pojedynczego projektu | Ograniczony do sesji, bez stałej infrastruktury |
| **Praca wznawiana między sesjami** | Profil Hermes | Pamięć i umiejętności trwają w domu profilu |
| **Kilku agentów przy wspólnym zadaniu** | Tablica kanban Hermes | Trwałe karty, rodzice i wysyłka z jednym właścicielem |
| **Zadania według harmonogramu lub cykliczne** | Cron i rutyny Hermes | Zadania działają pod bramą bez obecności człowieka |
| **Dostarczanie przez platformy czatu** | Bot komunikatora Hermes | Brama kieruje Telegram, Discord lub Slack |
| **Osobne poświadczenia na rolę** | Profile Hermes | Każdy dom ma własny `.env` i ścieżkę audytu |

*Aby poznać widok oprogramowania wokół wywołania modelu od strony modelu, zobacz towarzyszący przewodnik po środowiskach agentowych w [Następnych krokach](#następne-kroki).* Krótka zasada: sięgaj po Hermes, gdy stan, harmonogram, izolacja lub koordynacja trwają dłużej niż jedna sesja. Zachowaj agenta CLI dla pojedynczego projektu do ograniczonych zadań w repozytorium.

## Gdzie pasują modele lokalne

**Profil ustala swój model z `config.yaml`, więc punkt końcowy to konfiguracja, nie kod.** Hermes rozmawia z dowolnym punktem końcowym zgodnym z OpenAI przez `provider: "custom"`, a aliasy `ollama`, `vllm` i `llamacpp` mapują na tę samą ścieżkę niestandardową z `base_url`. Jeden bazowy adres URL obsługuje każdy model wymieniony przez punkt końcowy.

Seria układa cztery warstwy. Agent siedzi na górze, a każda warstwa poniżej ukrywa zagadnienie przed warstwą powyżej:

- **Agenci** to profile Hermes i boty opisane na tej stronie.
- **Prywatna krawędź** to **Tailscale Aperture**, brama tożsamości tailnet bez publicznych portów, więc docierają do niej tylko urządzenia w Twoim tailnecie.
- **Broker** to jeden niezależny od backendu punkt końcowy zgodny z OpenAI przed kilkoma serwerami modeli.
- **Backendy** to procesy serwujące, takie jak Ollama, vLLM, llama.cpp lub Strata, po jednym punkcie końcowym.

Publiczna krawędź, taka jak LiteLLM, jest poza zakresem tej serii, która zamiast tego używa prywatnej ścieżki tylko w tailnecie. Poniższy fragment profilu wskazuje agenta na prywatną krawędź. To nieprzetestowany przykład ilustracyjny, a każda wartość w nawiasach kątowych jest zastępnikiem.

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

**Ustaw prawdziwe wartości, gdy punkt końcowy podaje je niepoprawnie.** Krawędź zgodna z OpenAI czasami ogłasza błędne okno kontekstu lub oczekuje `/v1/chat/completions`, podczas gdy profil domyślnie używa API wiadomości. Ustaw `model_overrides.<provider>.<model>.context_window` i `model.api_mode: chat_completions`, aby usunąć zgadywanie. Karta kanban przekazująca `model=` lub `provider=` nadpisuje profil dla tej jednej karty.

## Przykład: rozdziel pracę na dwa profile

**Wzorzec to jedna karta rodzica i jedno dziecię ograniczone bramką.** Profil badawczy zbiera źródła, a następnie profil pisarza tworzy szkic na podstawie gotowych badań. Dziecko pozostaje w zaległościach, aż rodzic osiągnie done.

Te polecenia są nieprzetestowanymi przykładami ilustracyjnymi. Zastąp każdy zastępnik i nigdy nie wklejaj prawdziwego hosta, klucza ani ścieżki użytkownika do karty.

```bash
hermes kanban create "Badanie: źródła korpusu wyszukiwania" \
  --assignee researcher

hermes kanban create "Szkic: przewodnik po wchłanianiu korpusu" \
  --assignee writer \
  --parents <PARENT_TASK_ID>
```

Wewnątrz agenta orkiestratora ten sam przepływ działa jako wywołania narzędzi, a nie czasowniki CLI. Agent wywołuje `kanban_create` dla rodzica, przechwytuje zwrócony identyfikator, a następnie wywołuje `kanban_create` dla dziecka z przechwyconym identyfikatorem w `parents`. Pisarz czyta badanie przez własne `kanban_show`, które zwraca przekazanie rodzica do potraktowania jako źródło prawdy.

Uruchom hosta obsługującego tablicę poniższymi poleceniami. To nieprzetestowane przykłady ilustracyjne.

```bash
hermes kanban init
hermes gateway start
hermes kanban watch
```

> **Oczekiwany wynik:** karta pisarza pozostaje w zaległościach, a następnie awansuje do ready w momencie, gdy karta badacza osiągnie done, a dyspozytor uruchamia profil pisarza w obszarze roboczym karty.

### Sprawdź pierwsze przekazanie

Powyższe karty badań i redagowania tworzą **sekwencję**. Na początku gotowa do podjęcia jest tylko jedna karta. Aby zobaczyć równoległy podział pracy na papierze, narysuj obok weryfikacji źródła drugą, niezależną kartę sprawdzenia warunków licencji. Autor powinien poczekać na oba wyniki. Jeśli kontrola źródła zakończy się wcześniej, nadal zabraknie szczegółów dotyczących uprawnień.

Przed pisaniem powiąż każde przekazanie z fragmentem źródła. Gdy karta ma status ukończonej, ale dokument jest niedostępny, odpowiadające mu twierdzenie nadal nie jest zweryfikowane.

## Rozwiązywanie problemów

Częste tryby awarii, każdy sformułowany tak, abyś rozpoznał go, zanim kosztuje godzinę.

- **Nieznany przypisany, zablokowana karta.** Karta, której przypisany nie jest prawdziwym profilem, nigdy nie jest wysyłana i nie zgłasza błędu. Sprawdź nazwę w `hermes profile list` przed utworzeniem karty.
- **Wiersz stanu odbiega od rzeczywistości.** Brama zgłasza bezczynność, podczas gdy pracownik kończy ostatnią turę, a dyspozytor odbiera zakończonego pracownika dopiero po krótkim opóźnieniu. Aby potwierdzić zakończenie przebiegu, czytaj zdarzenie końcowe zadania, a nie wiersz stanu.
- **Samoopis ukończenia nie jest weryfikacją.** Podsumowanie `kanban_complete` to twierdzenie. W przypadku zewnętrznych skutków ubocznych wymagaj ścieżki, adresu URL lub identyfikatora i sprawdź go, zanim uznasz pracę za wykonaną.
- **Monity zatwierdzenia przy chronionych plikach.** Zapis do `.env` lub konfiguracji dostawcy wywołuje monit zatwierdzenia polecenia, a bezgłowy pracownik się na nim zatrzymuje. Trzymaj pracowników z dala od chronionych plików, chyba że zadanie tego wymaga, i nigdy nie pozwól pracownikowi wpisać sekretu.
- **Dwóch agentów, jeden dom.** Współdzielenie profilu między procesami łączy automatycznie zapisywaną pamięć w stan, którego nikt nie stworzył. Daj każdemu agentowi własny profil.
- **Punkt końcowy zaniża kontekst lub ma zły tryb API.** Krawędź zgodna z OpenAI ogłasza błędne okno lub oczekuje innej trasy, co powoduje ciche przejście awaryjne lub błędy 404. Ustaw jawnie `context_window` i `api_mode`.
- **Zapis pamięci odrzucony.** Zapis pamięci przekraczający limit zwraca błąd, zamiast usuwać wpisy. Skonsoliduj lub usuń wpisy w tej samej turze, a następnie ponów próbę.

## Następne kroki

Znasz już części Hermes Agent i moment, w którym trwały model zasługuje na konfigurację. Kontynuuj z resztą serii i powiązanymi przewodnikami poniżej.

- Zbuduj listę i rozdziel pracę w [Boty i profile Hermes: workflow fan-out (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course/07-bot-profiles-fan-out/).
- Postaw jeden punkt końcowy przed kilkoma serwerami modeli w [Broker AI zgodny z OpenAI (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
- Dodaj prywatną krawędź tylko w tailnecie w [Tailscale Aperture jako lokalna brama AI (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course/05-tailscale-aperture-private-edge/).
- Przeczytaj pełną architekturę w [Hermes Agent i lokalna AI: workflow z brokerem (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/).
- Porównaj oprogramowanie wokół wywołania modelu w [Najlepsze środowiska agentów AI](/articles/best-ai-agent-harnesses/).
- Napisz reguły repozytorium, które czytają Twoi agenci, w [Pisanie AGENTS.md i CLAUDE.md dla agentów kodujących](/articles/effective-ai-agents-md-context/).
- Zacznij od podstaw w [Praktycznym kursie workflow AI](/effective-ai-course-start/).

Kontynuuj z [Lekcja 2: Wybór backendu](/hermes-local-ai-broker-course/02-choose-a-backend/).
