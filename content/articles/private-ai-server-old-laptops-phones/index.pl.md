---
title: "Które stare laptopy, komputery stacjonarne i telefony warto wykorzystać do prywatnej AI?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Użyj llama.cpp RPC, by zmieścić jeden model na dwóch komputerach, porównaj warianty konfiguracji Ollamy i zmierz szybkość przetwarzania promptów, zapas pamięci oraz pobór mocy na zapasowym sprzęcie."
genre: ["Lokalna AI", "Domowe laboratorium"]
tags: ["lokalna inferencja", "sprzęt w nowej roli", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Telefon wysyła zapytanie czatu do komputera stacjonarnego, a laptop wykonuje osobne zadanie transkrypcji."
coverCaption: ""
---

**Jeden model na dwóch komputerach?** Uruchom `llama-server` na komputerze z plikiem modelu, a na drugim uruchom węzeł roboczy llama.cpp RPC. Węzeł przechowuje część modelu i wykonuje obliczenia na własnym sprzęcie. W standardowej Ollamie drugi serwer to dodatkowe miejsce, do którego możesz wysłać całe żądanie. Wybierz rozwiązanie według tego, czego Ci brakuje: pamięci na jeden model, czasu na przetworzenie długiego promptu czy zasobów do obsługi drugiego użytkownika.

**Zacznij od najszybszego komputera, który już masz.** Wyślij jedno zapytanie z rzeczywistego zadania do lokalnego modelu, a potem zdecyduj, jaki problem rozwiązałoby drugie urządzenie. Dodatkowy laptop uzasadnia swój pobór prądu, jeśli kończy transkrypcje, gdy komputer stacjonarny obsługuje czat. Podział modelu między oba komputery ma sens, jeśli na każdym z osobna brakuje dostępnej pamięci, a po podziale model nadal odpowiada wystarczająco szybko na potrzeby zadania. Stary telefon często sprawdza się jako klient.

## Sprawdź, co zmieści się na jednym urządzeniu

Trzy telefony z 8 GB RAM każdy i laptop z 16 GB RAM mają łącznie **40 GB zainstalowanej pamięci RAM**. Aplikacja na laptopie widzi tylko pamięć laptopa. Część tej pamięci zajmują system operacyjny i inne programy. Środowisko uruchomieniowe modelu potrzebuje miejsca na wagi, bufory tymczasowe i pamięć podręczną klucz–wartość, która przechowuje informacje o wcześniejszych tokenach. Dłuższe rozmowy i większa liczba użytkowników korzystających z modelu jednocześnie zwiększają zapotrzebowanie na pamięć. Nawet jeśli plik modelu jest mniejszy niż pojemność zainstalowanej pamięci RAM, sprawdź, czy model się wczyta przy docelowej długości kontekstu. [Rozmiar modelu, kontekst i pamięć](/articles/local-ai-model-gpu-context-guide/)

| Sprzęt, który już masz | Zadanie na pierwszą próbę |
|---|---|
| **Stary komputer biurowy lub laptop** | Wczytaj lokalnie mały model skwantyzowany. Zmierz czas przygotowania streszczenia dokumentu, z którego regularnie korzystasz. |
| **Komputer stacjonarny do gier** | Sprawdź, czy zainstalowane środowisko uruchomieniowe wykrywa GPU. Obserwuj użycie pamięci GPU i systemowej pamięci RAM podczas wczytywania modelu. |
| **Zapasowy telefon** | Użyj przeglądarki jako klienta czatu lub uruchom niewielkie zadanie bez dostępu do sieci. Sprawdź stan baterii, zanim zostawisz urządzenie podłączone do zasilania. |
| **Drugi komputer o odpowiedniej wydajności** | Przydziel mu osobne zadanie, na przykład transkrypcję, generowanie reprezentacji wektorowych na potrzeby wyszukiwania lub uruchomienie drugiej kopii modelu do czatu. |

Kwantyzacja zapisuje wagi z mniejszą precyzją, dzięki czemu zajmują mniej pamięci. Model typu mieszanka ekspertów dla każdego tokenu korzysta z wag tylko części ekspertów, ale środowisko uruchomieniowe nadal potrzebuje dostępu do pozostałych. Przeniesienie części obliczeń na CPU lub wczytywanie danych z nośnika ogranicza zużycie pamięci GPU kosztem czasu przesyłania danych. Przed zakupem adaptera, przełącznika sieciowego lub GPU przetestuj dokładnie ten plik modelu, tę kompilację środowiska uruchomieniowego i tę długość kontekstu, których zamierzasz używać. [Inferencja i obsługa sprzętu w llama.cpp](https://github.com/ggml-org/llama.cpp)

### Ile dodatkowej pamięci zapewni drugi komputer?

Oszacujmy zapotrzebowanie na pamięć na przykładzie **Qwen2.5-14B-Instruct**. Plik GGUF w kwantyzacji Q4_K_M zajmuje na dysku 8,99 GB, czyli około 8,37 GiB. Karta z 8 GiB VRAM nie pomieści nawet samego pliku. Na każdym komputerze osobno zmierz ilość wolnej pamięci VRAM i wolnej systemowej pamięci RAM. W urządzeniu z pamięcią zunifikowaną procesor i GPU korzystają z tej samej puli. Zsumowanie obu wartości zawyżyłoby dostępną pojemność dwukrotnie. [Rozmiary plików po kwantyzacji](https://huggingface.co/bartowski/Qwen2.5-14B-Instruct-GGUF)

Długość kontekstu zmienia zapotrzebowanie na pamięć. Ten model ma 48 warstw, osiem głów kluczy i wartości oraz 128 elementów na głowę (5120 wymiarów stanu ukrytego podzielone przez 40 głów uwagi). Przy 16-bitowych kluczach i wartościach pamięć podręczna zajmuje około **192 KiB** na token: dwie tablice × 48 warstw × osiem głów × 128 elementów × dwa bajty. Dla jednej sekwencji liczącej 2048 tokenów pamięć podręczna zajmuje około 0,375 GiB. Przy 8192 tokenach potrzeba 1,5 GiB. Po dodaniu rozmiaru pliku otrzymujemy szacunki **8,75 GiB i 9,87 GiB**, bez uwzględnienia buforów obliczeniowych, alokacji pamięci i systemu operacyjnego. Inne modele i formaty pamięci podręcznej zmieniają wynik obliczeń. [Konfiguracja modelu Qwen](https://huggingface.co/Qwen/Qwen2.5-14B-Instruct/blob/main/config.json)

Jeśli karta w komputerze stacjonarnym ma 6 GiB wolnej pamięci, a karta w węźle roboczym ma 4 GiB wolnej pamięci, w przykładzie z dłuższym kontekstem zostaje tylko około 0,13 GiB zapasu. Spróbuj skrócić kontekst lub umieścić część warstw w systemowej pamięci RAM, a następnie wykonaj pomiary. ThinkPad W530 z 32 GB DDR3, kartą Quadro K2000M z 2 GB pamięci i dyskiem SSD stawia inne pytanie. Zacznij od inferencji na CPU i zapisz szybkość przetwarzania promptu oraz generowania odpowiedzi. Zanim uwzględnisz VRAM w obliczeniach, sprawdź, czy środowisko uruchomieniowe wykrywa kartę Quadro. Jeśli CPU przetwarza długie dokumenty zbyt wolno na potrzeby czatu, spróbuj wygenerować streszczenie przez noc, zanim dodasz laptop jako węzeł roboczy RPC. [Konfiguracja ThinkPada czytelnika](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgwZYb8YZC2moIbSHPV4AaABAg)

{{< figure src="qwen-14b-context-memory.webp" alt="Wagi Qwen2.5-14B i pamięć podręczna F16 wymagają około 8,75 GiB przy 2048 tokenach i 9,87 GiB przy 8192 tokenach, bez uwzględnienia buforów obliczeniowych." >}}

## Uruchom lokalny czat na najwydajniejszym komputerze

Użyj oficjalnej kompilacji llama.cpp przeznaczonej dla Twojego systemu operacyjnego i sprzętu. Wybierz mały **plik GGUF z modelem dostrojonym do wykonywania poleceń**, którego licencja obejmuje Twój sposób użycia. Format GGUF zapisuje model w postaci obsługiwanej przez zgodne środowiska uruchomieniowe. Gdy `llama-server` jest dostępny w ścieżce wyszukiwania poleceń, uruchom model z lokalnego pliku w terminalu. [Dokumentacja serwera llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Domyślnie serwer nasłuchuje na interfejsie pętli zwrotnej. Otwórz w przeglądarce **na tym samym komputerze** lokalny adres wyświetlony przy uruchomieniu i wyślij krótkie zapytanie. Przed pomiarem wydajności na tym samym GPU zatrzymaj serwer działający na pierwszym planie za pomocą `Ctrl+C`. Jeśli zabraknie pamięci, uruchom serwer ponownie z mniejszym modelem albo ogranicz kontekst do 2048 tokenów za pomocą `llama-server -m /path/to/model.gguf -c 2048`. W tym limicie zostaw miejsce zarówno na zapytanie, jak i na odpowiedź.

### Podłącz drugi komputer do llama-server

Użyj dwóch zaufanych komputerów z tą samą rewizją llama.cpp. Poniższe polecenia odpowiadają rewizji głównego projektu sprawdzonej 28 listopada 2026 r. To przykłady z dokumentacji. Na obu komputerach skompiluj llama.cpp z `-DGGML_RPC=ON` i backendem odpowiednim dla danego sprzętu, na przykład z `-DGGML_CUDA=ON` dla obsługiwanej karty NVIDIA. W tej rewizji plik wykonywalny węzła roboczego to `ggml-rpc-server`. Domyślnie udostępnia obsługiwane akceleratory, a gdy ich nie ma, udostępnia CPU jako urządzenie. Użyj węzła roboczego działającego na CPU, aby sprawdzić, jak sprawdzi się wolna systemowa pamięć RAM. Plik GGUF pozostaw na komputerze głównym. [Instrukcja kompilacji i użycia RPC dla wskazanej rewizji](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/rpc/README.md)

**Na węźle roboczym** uruchom poniższe polecenie z katalogu kompilacji. W logu startowym sprawdź, czy nasłuch odbywa się na interfejsie pętli zwrotnej oraz czy nazwa urządzenia i ilość wolnej pamięci są zgodne z oczekiwaniami. Opcja `-c` zapisuje duże tensory w pamięci podręcznej na dysku węzła roboczego, aby wykorzystać je przy kolejnych wczytaniach. Użyj zaufanego komputera z miejscem na tę pamięć podręczną.

```bash
./bin/ggml-rpc-server -c
```

**Na komputerze głównym** przekieruj lokalny port przez SSH. Zastąp `user@worker.example` nazwą użytkownika SSH i adresem węzła roboczego. Pozostaw ten terminal otwarty. W tym teście połączenie SSH przenosi ruch przez TCP. Usługa RPC nadal nasłuchuje na interfejsie pętli zwrotnej węzła roboczego. Dokumentacja projektu RPC określa ten backend jako eksperymentalny i nieodpowiedni do otwartych sieci ani środowisk wymagających szczególnej ochrony. [Lokalne przekierowanie portu przez SSH](https://man.openbsd.org/ssh.1#L)

```bash
ssh -NT -o ExitOnForwardFailure=yes \
  -L 127.0.0.1:50053:127.0.0.1:50052 user@worker.example
```

**W drugim terminalu na komputerze głównym** uruchom serwer z obsługą RPC i użyj tego samego pliku GGUF co w teście lokalnym. Tutaj `-c 2048` ustawia długość kontekstu. Tryb warstwowy rozmieszcza kolejne części modelu na wybranych urządzeniach. Komputer główny udostępnia interfejs czatu.

```bash
llama-server -m /path/to/model.gguf -c 2048 -ngl 99 \
  --split-mode layer --rpc 127.0.0.1:50053
```

Poszukaj w logach startowych wpisów o alokacji zdalnych buforów i sprawdź, czy w trakcie wczytywania modelu rośnie zużycie pamięci węzła roboczego. Wyślij ten sam prompt co w teście na jednym komputerze. Jeśli brakuje urządzenia zdalnego, sprawdź tunel, obie kompilacje i log startowy węzła roboczego. Jeśli wolniejszy węzeł dostaje za dużo warstw, sprawdź kolejność urządzeń i przetestuj inne proporcje w `--tensor-split`. Domyślnie ilość dostępnej pamięci decyduje o tym, jaką część modelu otrzyma każde urządzenie. Po każdej zmianie porównaj szybkość przetwarzania promptu i generowania odpowiedzi. Pamięć podręczna węzła zawierająca wcześniej zapisane wagi ogranicza przesyłanie wag przy wczytywaniu. Każdy generowany token nadal zależy od zdalnych warstw. [Opcje wyboru urządzeń i podziału modelu na serwerze](https://github.com/ggml-org/llama.cpp/blob/918fe468dbaae80bcdaf975c1b368023f2578ead/tools/server/README.md)

### Co się zmienia, jeśli wolisz Ollamę?

| Twój sprzęt lub obciążenie | Konfiguracja do porównania |
|---|---|
| **Dwie karty GPU w jednym komputerze** | Standardowa Ollama preferuje jedną kartę GPU, jeśli model się na niej mieści, a większe modele rozkłada na dostępne karty GPU w tym komputerze. Uruchom `ollama ps` po wczytaniu modelu, by sprawdzić jego rozmieszczenie między CPU a GPU. |
| **Dwa komputery, dwa niezależne żądania** | Uruchom cały model na każdym serwerze Ollamy. Kieruj żądania czatu do komputera stacjonarnego, a zadania streszczania do laptopa, lub uruchom ten sam model na obu serwerach, by obsługiwać kilku użytkowników jednocześnie. Wskazanie innego serwera w kliencie zmienia komputer, który odpowiada na żądanie. |
| **Dwa komputery, jeden model zbyt duży na jeden z nich** | Opisane w dokumentacji rozmieszczanie modelu na wielu GPU w standardowej Ollamie obejmuje jeden serwer. Użyj llama.cpp RPC, by podzielić model w formacie GGUF, lub porównaj wyniki forka klastrowego Ollamy od zewnętrznych twórców z wynikami testu lokalnego. Główny projekt śledzi inferencję na wielu komputerach w osobnym zgłoszeniu. |

Różnicę pokazują testy klastrowego forka Ollamy na dwóch urządzeniach GX10, każde ze 128 GB pamięci, połączonych łączem 200 Gb/s. GPT-OSS 120B mieścił się na jednym komputerze. Przy 512 tokenach promptu, 128 wygenerowanych tokenach i kontekście ustawionym na 32 768 tokenów opiekunowie projektu zmierzyli **42,7 tokenu wyjściowego/s na jednym komputerze, 33,8 przy rozdzieleniu warstw między komputery i 58,1 przy równoległości tensorowej**. Wczytywanie na zimno trwało odpowiednio 18, 78 i 86 sekund. Model DeepSeek o rozmiarze 156 GB przekraczał pojemność pamięci jednego komputera i osiągnął 14,5 tokenu wyjściowego/s po rozdzieleniu warstw między oba komputery. Te szybkości po rozgrzaniu to średnie z trzech przebiegów, podczas których pierwszy komputer obsługiwał też inne obciążenie. Domowa sieć Ethernet i różne modele GPU wymagają osobnego testu. [FAQ Ollamy o rozmieszczaniu modeli](https://docs.ollama.com/faq) · [Zgłoszenie obsługi wielu komputerów w głównym projekcie](https://github.com/ollama/ollama/issues/4643) · [Fork klastrowy i warunki pomiarów](https://github.com/shadoq/ollama-cluster/blob/51dce676d5f6792aa86a1c3d7bfdad9c05184e7e/docs/cluster.md)

## Osobno mierz szybkość odpowiedzi i przepustowość zadań wsadowych

Jeśli masz już kompilację llama.cpp i lokalny model w formacie GGUF, narzędzie testowe projektu osobno mierzy przetwarzanie zapytania i generowanie odpowiedzi. Zastąp przykładową ścieżkę poniżej własną. W przykładzie z dokumentacji test obejmuje 512 tokenów wejściowych, 128 tokenów wyjściowych i pięć powtórzeń. [Opcje llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Zapisz **tempo przetwarzania zapytania** (`pp`) i **tempo generowania** (`tg`). Następnie wyślij zapytanie z rzeczywistego zadania i zmierz czas od wysłania do pojawienia się pierwszego widocznego tokenu oraz od wysłania do zakończenia odpowiedzi. Model generujący cztery tokeny na sekundę potrzebuje około 64 sekund na napisanie odpowiedzi o długości 256 tokenów *od chwili rozpoczęcia generowania*. Długie zapytanie lub wczytywanie modelu od zera wydłuża oczekiwanie na pierwsze słowo. W przypadku kolejki zadań uruchamianej w nocy porównaj liczbę ukończonych zadań z użytecznym wynikiem na godzinę. Szybka odpowiedź z niedziałającym kodem nadal wymaga ponowienia zadania.

### Zmierz, ile czekają użytkownicy

Użyj tego samego pliku modelu, tej samej kwantyzacji, długości kontekstu, treści promptu i żądanej długości odpowiedzi. Uruchom to samo zadanie na jednym komputerze, a potem przez sieć. Powtórz test z nowym promptem o zbliżonej długości, aby pamięć podręczna promptów nie ukryła czasu potrzebnego na przetworzenie nowego tekstu. Zapisz osobno wynik jednego przebiegu na zimno, a następnie oblicz medianę z pięciu przebiegów po rozgrzaniu. Przy wielu użytkownikach zapisz zarówno łączną przepustowość, jak i czas oczekiwania każdego użytkownika. [Obserwacja czytelnika o przetwarzaniu promptów](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxqQhXdpZdENMwp0EN4AaABAg)

| Pomiar | Jak interpretować wynik |
|---|---|
| **Czas do pierwszego tokenu** | Czas od wysłania żądania do odebrania pierwszego fragmentu tekstu w strumieniu. Wczytywanie na zimno, kolejka i długi prompt wydłużają oczekiwanie. |
| **Tokeny promptu i tokeny wyjściowe na sekundę** | Jeśli Ollama przetwarza cały prompt bez korzystania z pamięci podręcznej promptów, podziel `prompt_eval_count` przez `prompt_eval_duration`. Dla odpowiedzi podziel `eval_count` przez `eval_duration`. W obu przypadkach pomnóż wynik przez miliard, ponieważ czasy są podane w nanosekundach. |
| **Szczytowe zużycie pamięci i użycie swapu** | Zapisz szczytowe użycie RAM i VRAM na każdym urządzeniu oraz aktywność swapu podczas generowania. Projekt PhoneBorg podał, że potrzeba było 14,5 GB, a oba telefony miały łącznie 15,1 GB wolnej pamięci. Gdy jeden telefon przenosił 1–2,5 GB danych do swapu, szybkość generowania spadła z 2,4 do 0,26 tokenu/s. |
| **Wczytywanie na zimno, ponowne wczytywanie na ciepło i energia** | Zapisz osobno czasy wczytywania w sekundach. Przy 1 Gb/s przesłanie 8 GiB zajmuje około 69 sekund nawet przy pełnej przepustowości łącza, bez uwzględnienia narzutu protokołu. Aby obliczyć zużycie energii na ukończone zadanie, zmierz pobór energii obu komputerów przy gniazdku podczas wykonywania tego samego zadania. |

Załóżmy, że dokument zawiera 4000 nowych tokenów promptu, a odpowiedź liczy 200 tokenów. Przy 100 tokenach promptu/s i 10 tokenach wyjściowych/s przetworzenie tekstu trwa 40 sekund, a wygenerowanie odpowiedzi 20 sekund. Dwukrotnie szybsze generowanie oszczędza 10 sekund. Dwukrotnie szybsze przetwarzanie promptu oszczędza 20 sekund. Żaden z tych szacunków nie uwzględnia kolejki ani wczytywania modelu. W Ollamie `load_duration` podaje czas wczytywania. Czas do pierwszego tokenu zmierz po stronie klienta, wysyłając żądanie z odpowiedzią strumieniową. [Pola z czasami w Ollamie](https://docs.ollama.com/api/generate) · [Pomiary PhoneBorg przy niedoborze pamięci](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-draft-on-the-host)

## Rozdzielać niezależne zadania czy podzielić jeden model?

{{< youtube id="HacERJp2D9o" enable="true" title="Nie wyrzucaj starego telefonu, dołącz go do lokalnego systemu AI" >}}

**Kierowanie żądań** polega na wysyłaniu każdego zadania w całości do jednego urządzenia. Na przykład stary laptop zapisuje treść wywiadu, a komputer stacjonarny streszcza poprzednie nagranie. Aby obsłużyć osoby korzystające z czatu jednocześnie, Open WebUI pozwala podłączyć kilka serwerów Ollama. Gdy identyfikatory modeli są zgodne, Open WebUI dobiera serwer zaplecza osobno dla każdego żądania. Jeśli użytkownicy oczekują spójnych odpowiedzi, używaj na obu serwerach tej samej wersji modelu i tej samej kwantyzacji. Kierowanie żądań pozwala obsługiwać więcej zadań jednocześnie. Szybkość każdej odpowiedzi zależy od serwera zaplecza wybranego do obsługi danego żądania. [Połączenia Open WebUI z serwerami Ollama](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-ollama/)

**Podział warstw** rozkłada jeden model na kilka urządzeń. Podczas generowania pojedynczej odpowiedzi wyniki pośrednie przechodzą przez sieć, gdy kolejne grupy warstw przetwarzają każdy token. Wolny węzeł obliczeniowy lub łącze o dużym opóźnieniu wydłuża oczekiwanie użytkownika przy każdym przekazaniu danych. **Równoległość tensorowa** dzieli operacje w obrębie warstw między węzły i wymaga częstej wymiany danych. W tym układzie lepiej zacząć od procesorów o zbliżonej wydajności i niezawodnych połączeń przewodowych. [Zaplecze RPC w llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/rpc/README.md) · [Distributed Llama](https://github.com/b4rtaz/distributed-llama)

Testy wydajności dwóch projektów pokazują, jak niewiele mówi sama liczba urządzeń. Porównuj wyniki *w obrębie* każdego testu. W projektach użyto różnych modeli, silników inferencji i sprzętu.

| Projekt i model | Wygenerowane tokeny na sekundę |
|---|---|
| **PhoneBorg**, Qwen3-30B-A3B-Instruct-2507, UD-Q3_K_XL, połączenie przez USB | Dwa telefony: **2.57**. Pięć telefonów: **1.66**. Dodatkowe urządzenia wydłużyły też czas wczytywania modelu od zera z 6.6 do 10.7 minuty. |
| **Distributed Llama v0.12.3**, Llama 3.2 3B Instruct Q40 na płytkach Raspberry Pi 5 z 8 GB RAM | Jedna płytka: **5.95**. Dwie: **10.33**. Cztery: **13.68**. W każdym przebiegu model przetworzył 19 tokenów wejściowych i wygenerował 77. |

Konfiguracja z pięcioma telefonami udostępniała modelowi łącznie więcej pamięci, ale generowała tokeny o około 35% wolniej niż szybsza para. Cztery jednakowe płytki Pi generowały około 2.3 razy więcej tokenów na sekundę niż jedna płytka. Jeśli model mieści się na najszybszym komputerze, najpierw przetestuj drugie, niezależne zadanie. Jeśli model się nie wczytuje, porównaj podział modelu między urządzenia połączone przewodowo z uruchomieniem mniejszego modelu lub przeniesieniem części obliczeń na CPU na najszybszym komputerze. [Pomiary PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md#big-brain-one-model-across-phones) · [Pomiary Distributed Llama](https://github.com/b4rtaz/distributed-llama/discussions/165)

### Trzy zastosowania zapasowego sprzętu

**Starsza karta GPU w drugim komputerze.** Jeden z użytkowników uruchomił Qwen2.5-72B-Instruct Q3_K_M na kartach RTX 3090 i RTX 3060 w dwóch komputerach połączonych przez gigabitowy Ethernet. Podał, że model zajął 20,7 GB na karcie 3090 i 10,5 GB na karcie 3060, a około 4,3 GB trafiło do pamięci systemowej. Użytkownik podał też szybkość generowania wynoszącą 3,76 tokenu/s. Od rozpoczęcia generowania zapisanie 200 tokenów zajęłoby więc około 53 sekund. W głównym wpisie użytkownik nie podał długości promptu ani rewizji serwera pozwalającej odtworzyć test. Potraktuj ten przypadek jako przykład zmieszczenia modelu na sprzęcie o różnych parametrach. [Konfiguracja użytkownika z kartami 3090 i 3060](https://www.reddit.com/r/LocalLLaMA/comments/1rml1x2/running_a_72b_model_across_two_machines_with/)

Model typu mixture-of-experts daje kolejną możliwość sprawdzenia rozmieszczenia modelu. Pozostaw mechanizm uwagi i jego pamięć podręczną na szybszym komputerze. Jeśli Twoja kompilacja obsługuje rozmieszczanie tensorów, przetestuj przeniesienie wag wybranych ekspertów na wolniejszy węzeł roboczy. Użyj tych samych promptów i zapisz szybkość ich przetwarzania oraz szybkość generowania odpowiedzi. Propozycji nie towarzyszył pomiar przyspieszenia ani zweryfikowane przypisanie tensorów do urządzeń dla konkretnego pliku GGUF. [Dyskusja o rozmieszczaniu ekspertów](https://www.youtube.com/watch?v=HacERJp2D9o&lc=UgxFVFtBn78UzURVopd4AaABAg)

**Telefon jako węzeł roboczy modelu.** Wersja klastrowa PrivateLM korzysta z koordynatora działającego na Androidzie i paruje obsługiwane telefony lub tablety jako węzły robocze. Twórca podaje około 4–5 tokenów/s dla modelu 26B rozłożonego na cztery urządzenia. O tym, co się zmieści, decydują RAM telefonu, limity aplikacji i użyta kwantyzacja. Jeśli telefon ma tylko 1 GB RAM, zacznij od pomiaru zadania głosowego lub zadania z użyciem aparatu, uruchomionego samodzielnie. Jeden z użytkowników podał, że te zadania już zajmowały niemal całą dostępną pamięć. [Wersja klastrowa PrivateLM](https://github.com/orailnoor/cross-platform-llm-client/releases/tag/1.0.7-cluster) · [Relacja użytkownika telefonu z małą ilością pamięci](https://www.youtube.com/watch?v=HacERJp2D9o&lc=Ugy7u4VW2ByjXSTon5t4AaABAg)

Aby wypróbować tę konfigurację na 2 telefonach z Androidem, skorzystaj z [instrukcji parowania, wczytywania modelu i sprawdzania przydziału wag na każdym telefonie w PrivateLM](/articles/run-one-llm-on-two-android-phones/).

**Telefon do szybszego przetwarzania promptów.** W teście wyspecjalizowanego forka Backburner połączono Maca z M4 Pro i 24 GB pamięci z iPhone’em 17 Pro Max przez USB-C 10 Gb/s. Przy zapisanym kontekście 16 tys. tokenów zespół projektu zmierzył czas przetworzenia dodatkowych 2000 tokenów. Sam Mac potrzebował 18,8 sekundy, a z telefonem 13,1 sekundy. W osobnym teście generowania przy kontekście 27–33 tys. tokenów szybkości wyniosły odpowiednio 25,0 i 25,1 tokenu/s. Osoba redagująca długi dokument krócej czeka na pierwsze słowo odpowiedzi. [Warunki i wyniki testów Backburner](https://github.com/StayLameBro/backburner#results)

## Zadbaj o prywatny dostęp i mierz pobór energii w gniazdku

**Sprawdź, kto ma dostęp do każdej usługi.** Ollama domyślnie nasłuchuje na adresie pętli zwrotnej, a jego lokalne API nie wymaga uwierzytelnienia. W systemie Linux sprawdź nasłuchujące gniazda za pomocą `ss -ltnp`. Aby uzyskać dostęp spoza domu, udostępnij przez prywatną sieć VPN interfejs użytkownika wymagający uwierzytelnienia i ogranicz dostęp do serwerów modeli. Eksperymentalne węzły obliczeniowe llama.cpp korzystające z RPC trzymaj poza otwartymi sieciami i nie przekazuj im danych wrażliwych. Przed wysłaniem prywatnych dokumentów sprawdź wybrany model, ustawienia awaryjnego przełączania na chmurę, wtyczki i dzienniki. [Domyślne ustawienia sieciowe Ollama](https://docs.ollama.com/faq) · [Uwierzytelnianie w API Ollama](https://docs.ollama.com/api/authentication) · [Lista kontrolna prywatności lokalnej AI](/articles/local-ai-privacy-boundary/)

**Wypróbuj telefon jako klienta.** Skonfiguruj na komputerze interfejs HTTPS wymagający uwierzytelnienia i pozostaw serwer modelu na interfejsie pętli zwrotnej. Połącz telefon z prywatną siecią, otwórz interfejs w przeglądarce telefonu, zaloguj się i wybierz ten sam lokalny model. Wyślij neutralne zapytanie, na przykład „Wymień trzy drzewa”. Sprawdź, czy żądanie pojawiło się w dzienniku komputera, a odpowiedź na telefonie. [Konfiguracja prywatnego dostępu do lokalnego serwera AI (po angielsku)](https://simeononsecurity.com/local-ai-secure-server-course/04-secure-server/)

**Zmierz w gniazdku moc pobieraną w spoczynku i pod obciążeniem.** Przy przykładowej stawce $0.115/kWh prąd dla komputera pracującego bez przerwy i pobierającego 20 W kosztuje około **$20.15 rocznie**. Wygenerowanie miliona tokenów wyjściowych przez zestaw pobierający z gniazdka średnio 4 W i generujący 4.5 tokenu na sekundę zajęłoby około **62 godzin i kosztowałoby $0.03**. Przykład zakłada ciągłe generowanie i pomija wczytywanie modelu oraz czas bezczynności. Jeśli zestaw pozostaje włączony dla kilku zapytań każdego wieczoru, zużycie energii w spoczynku ma większe znaczenie niż niski koszt wygenerowania tokenu.

Na wycofanym z użytku telefonie przetestuj długie zadanie przy wyłączonym ekranie. Gdy zaczyna brakować pamięci, Android odzyskuje ją, kończąc procesy o niższym priorytecie. Jeśli proces obliczeniowy kończy się w połowie zadania, dobry wynik krótkiego testu wydajności traci na znaczeniu. [Zarządzanie pamięcią w systemie Android](https://developer.android.com/topic/performance/memory-management)

Stan baterii również wpływa na ciągłość pracy. Jeśli bateria spuchła lub ekran odchodzi od obudowy, oddaj urządzenie do serwisu producenta lub do punktu zbiórki elektroodpadów. Google Research opisało **pilotaż z użyciem 20 telefonów** do oceniania prac studentów oraz planowaną instalację z użyciem 2000 telefonów na UC San Diego. Na potrzeby pracy w centrum danych badacze wymontowali płyty główne z telefonów i usunęli baterie. Pilotaż oceniania prac dostarcza danych o ponownym wykorzystaniu części. Jego wyniki niewiele mówią o szybkości modeli językowych na kompletnym telefonie. [Projekt Google Research dotyczący wycofanych telefonów](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/) · [Zalecenia Google dotyczące spuchniętej baterii](https://support.google.com/pixelphone/answer/15738128?hl=en)

**Zostaw dodatkowe urządzenie, jeśli dzięki niemu model się mieści, dwa zadania kończą się szybciej lub większy komputer pozostaje uśpiony, gdy mniejsze urządzenie wykonuje lekkie zadania.** Przed zmianą i po niej zapisz treść tego samego zapytania, długość odpowiedzi i odczyt miernika. Te trzy dane pomogą Ci ustalić, czy warto dołożyć kabel, zwiększyć ilość pamięci lub poprzestać na obecnym zestawie.

## Źródła

- [RepoChad, „Nie wyrzucaj starego telefonu, podłącz go do swojej lokalnej AI” (YouTube)](https://www.youtube.com/watch?v=HacERJp2D9o)
- [Metody i wyniki testów wydajności PhoneBorg](https://github.com/dzaczek/phoneborg/blob/main/docs/BENCHMARKS.md)
- [Test Distributed Llama na jednej, dwóch i czterech płytkach](https://github.com/b4rtaz/distributed-llama/discussions/165)
- [Dokumentacja testów wydajności llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)
- [Google Research, „Niskoemisyjna platforma obliczeniowa z wycofanych z użytku telefonów”](https://research.google/blog/a-low-carbon-computing-platform-from-your-retired-phones/)
