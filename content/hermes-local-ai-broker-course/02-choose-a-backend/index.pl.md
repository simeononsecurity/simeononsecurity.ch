---
title: "Lekcja 2: Ollama, vLLM, llama.cpp i Strata: wybór lokalnego backendu wnioskowania w 2026 roku"
date: 2026-10-21
lastmod: 2026-12-31
toc: true
draft: false
description: "Porównaj Ollama, vLLM, llama.cpp i Strata jako backend wnioskowania za brokerem zgodnym z OpenAI. Cykl ładowania, kontrole kondycji, wiele GPU i tabela decyzyjna na 2026 rok."
genre: ["Lokalna AI", "AI hostowana samodzielnie", "Narzędzia deweloperskie", "Infrastruktura AI"]
tags: ["ollama kontra vllm", "llama.cpp kontra ollama", "vllm kontra llama.cpp", "silnik wnioskowania strata", "lokalny backend wnioskowania", "backend zgodny z openai", "backend brokera ai", "llm hostowany samodzielnie", "lokalne środowisko llm", "cykl ładowania modelu", "keep_alive ollama", "równoległość tensorowa vllm", "podział tensorów llama.cpp", "n-gpu-layers", "kwantyzacja gguf", "awq gptq fp8", "kwantyzacja pamięci podręcznej kv", "kondycja llama-server", "kontrola kondycji bez ładowania", "api ps ollama", "broker niezależny od backendu", "routing trwały", "rozładowanie po czasie bezczynności", "wnioskowanie na wielu gpu", "odciążanie mieszaniny ekspertów", "qwen3.8", "16gb vram", "lokalny agent kodujący", "hermes agent", "workflow agentowy z brokerem"]
cover: "/img/cover/ollama-vllm-llamacpp-strata-backend-comparison-2026.webp"
coverAlt: "Ilustracja porównująca cztery lokalne backendy wnioskowania zasilające jeden broker zgodny z OpenAI na ciemnym tle."
coverCaption: ""
---
[Wróć do kursu Hermes Agent i lokalna AI (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/)

**Backend to środowisko uruchomieniowe, które ładuje wagi modelu i generuje tokeny.** W konfiguracji z brokerem Twoi agenci nigdy nie rozmawiają z nim bezpośrednio. Docierają do brokera zgodnego z OpenAI, a broker przekazuje każde żądanie do jednego z kilku backendów na hoście GPU. Ta strona porównuje cztery backendy warte uruchomienia w 2026 roku: **Ollama**, **vLLM**, **llama.cpp** i **Strata**.

**Pytanie, na które odpowiada ta strona, jest wąskie.** Nie „które środowisko jest najlepsze" w oderwaniu, ale „które środowisko trafia za mojego brokera dla danego GPU i obciążenia". Data oceny to 21 października 2026 r., względem dokumentacji środowisk sprawdzonej 20 października 2026 r. Dobór sprzętu znajduje się w osobnych przewodnikach, podlinkowanych poniżej. Ten artykuł pozostaje na warstwie backendu.

## Najważniejsze wnioski

- **Ollama to jedyny backend, którego broker nigdy nie uruchamia.** Ładuje leniwie na żądanie i rozładowuje na `keep_alive`, i jako jedyny ma prawdziwy widok rezydencji bez ładowania.
- **vLLM obsługuje najszerszą powierzchnię OpenAI i najwyższą przepustowość współbieżną**, kosztem powolnego ładowania przy starcie procesu i konfiguracji równoległości tensorowej.
- **llama.cpp daje największą elastyczność GGUF na ograniczonym sprzęcie**, z odciążaniem GPU na warstwę, ułamkowymi podziałami i kwantyzacją pamięci podręcznej KV.
- **Strata celuje w model mieszaniny ekspertów znacznie większy niż GPU**, trzymając gorących ekspertów na karcie, a resztę w pamięci RAM systemu.
- **Broker, a nie backend, zwykle posiada cykl życia procesu** dla vLLM, llama.cpp i Strata, więc zwolnienie przy bezczynności oznacza zatrzymanie procesu przez brokera.

**Wymagania wstępne:** host GPU, działający broker zgodny z OpenAI przed nim i znajomość uruchamiania jednego modelu lokalnego. Najpierw przeczytaj przewodniki sprzętowe, jeśli nie dobrałeś VRAM do docelowego modelu.

**Czas i trudność:** średni poziom. Przeczytanie i wybór backendu zajmuje około piętnastu minut. Instalacja i dostrojenie wybranego środowiska zajmuje więcej i zależy od rozmiaru modelu.

## Gdzie zachodzi wnioskowanie {#gdzie-znajduje-się-backend}

Ten artykuł jest częścią serii **Hermes Agent plus lokalna AI: workflow agentowy z brokerem**. Warstwy biegną w jednym kierunku:

- **Agenci** wysyłają żądania czatu w stylu OpenAI.
- **Prywatna krawędź Tailscale** przenosi te żądania w Twoim tailnecie. Wzorzec publicznej krawędzi jest tutaj poza zakresem.
- **Broker zgodny z OpenAI** uwierzytelnia, kieruje według nazwy modelu i zarządza procesami backendów.
- **Backendy** ładują wagi i generują tokeny. Ten artykuł obejmuje backendy.

Broker wystawia jeden punkt końcowy i jedną przestrzeń nazw modeli. Za nim każdy backend zachowuje się inaczej, gdy zostanie poproszony o załadowanie, rozładowanie, zgłoszenie kondycji, podział między GPU i obsługę powierzchni OpenAI. Te różnice decydują, które środowisko przypiszesz do którego modelu.

______

## Cztery silniki wnioskowania {#cztery-backendy-w-skrócie}

**Wybieraj backend według formatu modelu i potrzeb cyklu życia, nie według lojalności wobec marki.** Każdy z nich jest zgodny z OpenAI na ścieżce brokera, więc agent widzi to samo API niezależnie od tego, który działa pod spodem.

| Backend | Rola za brokerem |
|---|---|
| **Ollama** | Brak zarządzania procesem przez brokera, natywne leniwe ładowanie i rozładowanie przy bezczynności, magazyn modeli GGUF |
| **vLLM** | Maksymalna przepustowość współbieżna i najszersza powierzchnia OpenAI na jednym modelu |
| **llama.cpp** | Elastyczność GGUF na ograniczonym lub mieszanym sprzęcie, drobnoziarniste odciążanie GPU |
| **Strata** | Model mieszaniny ekspertów znacznie większy niż GPU, z odciążaniem do pamięci RAM systemu |

*Dla większości konfiguracji jednoosobowych z jednym GPU konsumenckim punktem startowym jest Ollama lub llama.cpp. Sięgaj po vLLM, gdy liczy się współbieżność, a po Strata, gdy model jest znacznie większy niż karta.*

## Jak usługa pośrednicząca steruje silnikami {#jak-broker-steruje-każdym-backendem}

**Cykl ładowania to pierwsza prawdziwa różnica.** Ollama sam zarządza rezydencją modelu. Pozostałe trzy ładują jeden model przy starcie procesu, więc broker uruchamia je przy pierwszym żądaniu i zatrzymuje przy bezczynności.

| Backend | Ładowanie modelu i cykl życia |
|---|---|
| **Ollama** | Natywne leniwe ładowanie przy pierwszym żądaniu. Broker nigdy go nie uruchamia. Rozładowanie działa na `keep_alive` |
| **vLLM** | Ładuje jeden model przy starcie procesu. Broker uruchamia proces przy pierwszym żądaniu i zatrzymuje go przy bezczynności |
| **llama.cpp** | Ładuje jeden GGUF przy starcie procesu. Broker uruchamia i zatrzymuje proces `llama-server` |
| **Strata** | Ładowanie przy starcie procesu. Broker zarządza startem i zatrzymaniem. Natywne zachowanie przy bezczynności nie jest udokumentowane |

Leniwe ładowanie Ollama działa zgodnie z [API Ollama](https://github.com/ollama/ollama/blob/main/docs/api.md), gdzie `keep_alive` domyślnie wynosi `5m`, a wartość `0` natychmiast rozładowuje model. Broker steruje tym natywnie, zamiast zabijać proces. Dla vLLM, llama.cpp i Strata „rozładowanie przy bezczynności" oznacza zatrzymanie procesu potomnego przez brokera podczas przeglądu bezczynności, co zwalnia VRAM zajmowany przez proces.

**Jedno zastrzeżenie dotyczące zachowania vLLM przy bezczynności.** vLLM udostępnia natywne punkty końcowe trybu uśpienia do zwalniania i ponownego ładowania pamięci silnika bez pełnego restartu. Broker zatrzymujący proces nie używa tych punktów końcowych. Ogranicz każde twierdzenie o „zwalnianiu VRAM przy bezczynności" dla vLLM do zachowania zatrzymania procesu, chyba że Twój broker steruje trybem uśpienia.

______

## Kontrole kondycji bez ładowania

**Sonda kondycji powinna powiedzieć, że model żyje, bez wymuszania zimnego ładowania.** Tylko Ollama oferuje sondę odłączoną od ładowania. Środowiska zarządzane przez brokera są sprawdzane pod kątem żywotności, gdy ich proces działa, a rozładowany backend zgłasza się jako niezaładowany, zamiast być uruchamiany, by odpowiedzieć na ping.

| Backend | Sonda żywotności bez ładowania modelu |
|---|---|
| **Ollama** | `GET /api/tags` wymienia modele bez ładowania. Rezydencja jest widoczna przez `GET /api/ps` |
| **vLLM** | `GET /health`, gdy proces działa. Rozładowany widnieje jako niezaładowany, bez uruchamiania |
| **llama.cpp** | `GET /health` zwraca 503 podczas ładowania i 200, gdy gotowy. Sprawdzane tylko podczas działania |
| **Strata** | Domyślna trasa kondycji odpowiada 200, gdy działa proces należący do brokera |

`GET /api/ps` w Ollama wyróżnia się. Raportuje, co jest obecnie w VRAM i RAM, widok, którego pozostałe trzy nie dają bez ładowania.

**Traktuj `/health` llama.cpp jako bramkę gotowości, nie czysty ping żywotności.** Jego [README serwera](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md) dokumentuje odpowiedź 503 zgłaszającą „Loading model" podczas ładowania wag i odpowiedź 200 zgłaszającą `{"status":"ok"}` po gotowości. Uwzględnij okno 503 przy dostrajaniu limitów czasu gotowości.

Minimalna para sond wygląda tak. Oba polecenia są nieprzetestowane i ilustracyjne, a host i port to zastępniki zgodnie z zasadą redakcji.

```bash
curl http://<backend-host>:<port>/api/tags
```

```bash
curl http://<backend-host>:<port>/health
```

Udokumentowane zachowanie `/health` llama.cpp z README serwera sprawdzonego 20 października 2026 r., a nie przechwycone dane wyjściowe:

```text
Ładowanie:  HTTP 503, treść zgłasza "Loading model"
Gotowy:     HTTP 200, treść zgłasza {"status":"ok"}
```

## Sterowanie wieloma GPU

**Każdy backend dzieli model między karty innym pokrętłem.** llama.cpp używa podziałów ułamkowych, vLLM używa całkowitego stopnia równoległości, Ollama ustawia rozmieszczenie w demonie, a Strata pozostawia podział zależny od wdrożenia.

| Backend | Mechanizm wielu GPU |
|---|---|
| **Ollama** | Ustawiane w demonie przez `CUDA_VISIBLE_DEVICES` i `OLLAMA_*`, nie przez brokera |
| **vLLM** | `--tensor-parallel-size` (liczba całkowita) i `--pipeline-parallel-size`, plus `--gpu-memory-utilization` |
| **llama.cpp** | `--split-mode {layer,row,tensor}` z ułamkami `--tensor-split` i odciążaniem `--n-gpu-layers` |
| **Strata** | Dwie lub trzy karty tego samego producenta współdzielą model. Dokładne flagi podziału zależą od wdrożenia |

Praktyczny podział wygląda tak. vLLM chce całych GPU i stopnia równoległości, więc dwie karty oznaczają `--tensor-parallel-size 2`. llama.cpp akceptuje ułamki przez `--tensor-split` i odciąża wybraną liczbę warstw przez `--n-gpu-layers`, co pasuje do nierównych kart lub mieszanki karty i procesora. Publiczna dokumentacja Strata mówi, że dwie lub trzy karty jednego producenta współdzielą model, i nie publikuje flagi podziału w stylu brokera, więc traktuj jej mapowanie wielu GPU jako zależne od wdrożenia, a nie potwierdzone CLI.

______

## Powierzchnia zgodna z OpenAI

**Wszystkie cztery obsługują `POST /v1/chat/completions` przez brokera**, strumieniowo i niestrumieniowo, z modelem nadrzędnym przypiętym do identyfikatora modelu środowiska. Poza tą wspólną podstawą powierzchnie się rozchodzą.

| Backend | Udostępniane punkty końcowe |
|---|---|
| **Ollama** | `/v1/chat/completions` zgodny z OpenAI, plus natywne `/api/*`. Czat i strumieniowanie |
| **vLLM** | Najszersza: `/v1/completions`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`, `/v1/models`, Anthropic `/v1/messages` |
| **llama.cpp** | Czat, uzupełnianie i osadzenia OpenAI, Anthropic `/v1/messages`, trasa rerankingu i JSON ograniczony schematem |
| **Strata** | `/v1` zgodny z OpenAI, Anthropic `/v1/messages` i OpenAI Responses `/v1/responses` |

**Jeden szczegół vLLM wpływa na routing.** vLLM ignoruje pole `user` OpenAI, jak zauważono w [dokumentacji obsługi online vLLM](https://docs.vllm.ai/en/latest/serving/online_serving/). Jeśli polegasz na routingu trwałych sesji, steruj nim własnym nagłówkiem sesji brokera, a nie wartością `user`, ponieważ vLLM nie uszanuje `user`.

**llama.cpp dodaje wynik ograniczony schematem.** Jego serwer obsługuje ograniczenia gramatyki GBNF, więc wymuszasz poprawną strukturę JSON na backendzie. Pamiętaj, że natywna trasa `/completion` nie jest zgodna z OpenAI. Używaj `/v1/completions` dla klientów OpenAI.

## Kwantyzacja i format wag

**Format modelu decyduje, który backend w ogóle rozważasz.** Trzy z czterech żyją w świecie GGUF. vLLM jest wyjątkiem.

| Backend | Kwantyzacja i format wag |
|---|---|
| **Ollama** | Magazyn modeli GGUF, kwantyzacja wybierana przez `model:tag`, taki jak `q4_0` lub `q8_0` |
| **vLLM** | Wagi w formacie Hugging Face, FP16 i BF16 plus AWQ, GPTQ i FP8, zależnie od wersji |
| **llama.cpp** | GGUF, F16 i skwantyzowane, z wybieralną kwantyzacją pamięci podręcznej KV przez `--cache-type-k` i `--cache-type-v` |
| **Strata** | GGUF, zbudowane na llama.cpp i ggml, dostarczane w wariantach IQ3_S, Q2_0 i IQ2_XS |

*Obsługa kwantyzacji w vLLM zależy od wersji. Przypnij każde twierdzenie o AWQ, GPTQ lub FP8 do zainstalowanej wersji vLLM, zamiast zakładać stałą matrycę.*

## Rzeczywistość VRAM przed decyzją

**Rozmiar pliku wag to dolna granica, nie budżet.** Rozmiar pliku GGUF w gigabajtach dziesiętnych mówi o wagach, nie o pamięci roboczej. Dodaj pamięć podręczną KV, która rośnie z długością kontekstu, oraz bufory środowiska.

Dla skali na modelu klasy 27B opublikowane tabele plików GGUF pokazują wagę Qwen3.8 27B Q4_K_M o rozmiarze **17,44 GB** i wagę ISTA-DASLab GSQ-RCO IQ3_S o rozmiarze **11,8 GB**. Karta 16 GiB mieści około 17,18 miliarda bajtów, więc wagi Q4_K_M nie zostawiają miejsca przed pamięcią podręczną KV, a IQ3_S zostawia. To tylko rozmiary wag i nie obejmują pamięci roboczej.

Nie wyprowadzaj tutaj pełnych budżetów. Przewodniki sprzętowe już wykonują obliczenia:

- [Czy 16 GB VRAM wystarczy dla lokalnego LLM?](/articles/is-16gb-vram-enough-local-llm/) dla przypadku 16 GiB.
- [Przewodnik po lokalnych modelach AI, GPU i kontekście](/articles/local-ai-model-gpu-context-guide/) do dopasowania rozmiaru modelu do karty i kontekstu.
- [Kurs bezpiecznego lokalnego serwera AI (po angielsku)](https://simeononsecurity.com/local-ai-secure-server-course-start/) do budowy od początku do końca.

### Oblicz pozostałe miejsce

W przykładzie z **11,8 GB** podziel 11,8 miliarda bajtów przez 1 073 741 824. Otrzymasz około **10,99 GiB**. Po umieszczeniu wszystkich danych w urządzeniu o pojemności 16 GiB pozostaje około **5,01 GiB** przed innymi przydziałami pamięci. Jeśli ekran i pozostałe zadania zajmują już 2 GiB, na kontekst, bufory wykonania i zapas pozostaje około **3,01 GiB**.

Porównaj szczytowe użycie pamięci przy najdłuższym planowanym żądaniu z dostępną pojemnością. Krótka odpowiedź w czacie nie pozwala sprawdzić, czy długie żądanie zmieści się w pamięci.

## Strata i przypadek ogromnego modelu

**Strata istnieje dla jednego zadania: uruchomienie modelu znacznie większego niż GPU.** [Projekt Strata](https://github.com/Niko1221/Strata) uruchamia Qwen3.8-Flash-Next, model mieszaniny ekspertów z 125 miliardami parametrów, na komputerze do gier, trzymając często używanych ekspertów na karcie, a pełny zestaw ekspertów w pamięci RAM systemu. Projekt ma licencję MIT i jest zbudowany na llama.cpp i ggml.

Opublikowany przebieg innej firmy ilustruje podział pamięci. Na RTX 4060 Ti z 16 GB VRAM i 64 GB RAM zgłoszona konfiguracja załadowała 46,84 GiB wag ekspertów i utrzymywała 4431 ekspertów w rezydencji przy 8,45 GiB pamięci GPU, używając IQ3_S przy kontekście 65 536. Te liczby opisują jeden zgłoszony przebieg na modelu mieszaniny ekspertów. Nie uogólniaj ich na gęsty model 7B lub 27B. [Artykuł o lokalnym kodowaniu ze Strata i OpenCode](/articles/strata-opencode-local-coding-agent-16gb/) opisuje tę konfigurację w całości.

**Traktuj szczegóły cyklu życia Strata jako zarządzane przez brokera.** Jej publiczna dokumentacja opisuje aplikację na localhost oraz powierzchnie OpenAI, Anthropic i Responses, ale nie publikuje ścieżki kondycji w stylu brokera, mechanizmu wyłączania przy bezczynności ani dokładnych flag wielu GPU. Pozwól brokerowi zarządzać startem i zatrzymaniem i zweryfikuj każde natywne zachowanie przy bezczynności lub podziale względem zainstalowanej wersji.

______

## Który silnik wnioskowania wybrać {#który-backend-za-twoim-brokerem}

**Dopasuj backend do formatu modelu, GPU i oczekiwanej współbieżności.** Poniższe zasady odnoszą się bezpośrednio do różnic opisanych wyżej.

- **Wybierz Ollama, gdy chcesz zero zarządzania procesem przez brokera i natywne rozładowanie przy bezczynności.** To jedyny backend, którego broker nie uruchamia. Ładuje leniwie na żądanie, rozładowuje na `keep_alive` i daje prawdziwy widok rezydencji bez ładowania przez `/api/ps`.
- **Wybierz vLLM, gdy potrzebujesz przepustowości współbieżnej i najszerszej powierzchni OpenAI na jednym modelu.** Spodziewaj się powolnego pierwszego żądania podczas ładowania przy starcie, ustaw hojnie limity czasu gotowości i steruj trwałym routingiem nagłówkiem sesji brokera, ponieważ vLLM ignoruje `user`.
- **Wybierz llama.cpp, gdy chcesz elastyczności GGUF na ograniczonym lub mieszanym sprzęcie.** Odciążanie na warstwę, ułamkowe podziały GPU, kwantyzacja pamięci podręcznej KV, JSON ograniczony GBNF oraz powierzchnie OpenAI i Anthropic. Pamiętaj o oknie 503 na `/health` podczas ładowania.
- **Wybierz Strata, gdy celem jest model mieszaniny ekspertów znacznie większy niż GPU.** Trzyma gorących ekspertów na karcie, a resztę w RAM. Pozwól brokerowi zarządzać procesem, a szczegóły bezczynności, kondycji i podziału traktuj jako zależne od wdrożenia.

| Jeśli chcesz | Zacznij od |
|---|---|
| **Brak pilnowania procesów i natywne rozładowanie** | Ollama |
| **Wysoka współbieżność i najszersza powierzchnia API** | vLLM |
| **Drobnoziarniste odciążanie na małym lub mieszanym GPU** | llama.cpp |
| **Model MoE powyżej 100B na jednej karcie konsumenckiej** | Strata |

## Umieść dowolny z nich za pulą

**Gdy jedna publiczna nazwa modelu potrzebuje pojemności lub przełączenia awaryjnego, zgrupuj kilka backendów w pulę brokera.** Trwały routing utrzymuje rozmowę ciepłą na jednym członie puli dla lokalności KV, a przełączenie awaryjne ponawia próbę na innym członie przy błędzie przed pierwszym bajtem strumienia. Przełączenie awaryjne nigdy po cichu nie przechodzi na inny model. Zniknięty człon jest oznaczany jako nieudany przez kontrolę kondycji bez ładowania, zamiast być uruchamiany, by odpowiedzieć.

Tutaj broker zasługuje na swoje miejsce. Agent zachowuje jeden punkt końcowy i jedną nazwę modelu, podczas gdy warstwa backendu skaluje się, opróżnia i odzyskuje pod spodem.

## Następne kroki

- Przeczytaj [Jeden punkt końcowy dla każdego modelu: budowa brokera AI zgodnego z OpenAI (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/) o warstwie kierującej do tych backendów.
- Przeczytaj [Automatyczny routing lokalnej i chmurowej AI w jednej mieszance (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course/04-auto-routing-local-and-cloud/) o łączeniu lokalnych backendów z modelami hostowanymi.
- Przeczytaj główny artykuł serii, [Hermes Agent plus lokalna AI: workflow agentowy z brokerem (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course-start/), o pełnym stosie.
- Dobierz sprzęt za pomocą [Przewodnika po lokalnych modelach AI, GPU i kontekście](/articles/local-ai-model-gpu-context-guide/), zanim wybierzesz model.

Kontynuuj z [Lekcja 3: Broker zgodny z OpenAI (po angielsku)](https://simeononsecurity.com/hermes-local-ai-broker-course/03-openai-compatible-broker/).
