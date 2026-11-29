---
title: "Które stare laptopy, komputery stacjonarne i telefony warto wykorzystać do prywatnej AI?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Przetestuj jeden stary komputer, zdecyduj, kiedy rozdzielać zadania AI między urządzenia, a kiedy podzielić model, i sprawdź prywatność, stan baterii oraz koszty prądu przed uruchomieniem domowego serwera."
genre: ["Lokalna AI", "Domowe laboratorium"]
tags: ["lokalna inferencja", "sprzęt w nowej roli", "llama.cpp", "PhoneBorg", "Distributed Llama", "Raspberry Pi 5"]
cover: "/img/cover/private-ai-spare-device-roles.webp"
coverAlt: "Telefon wysyła zapytanie czatu do komputera stacjonarnego, a laptop wykonuje osobne zadanie transkrypcji."
coverCaption: ""
---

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

## Uruchom lokalny czat na najwydajniejszym komputerze

Użyj oficjalnej kompilacji llama.cpp przeznaczonej dla Twojego systemu operacyjnego i sprzętu. Wybierz mały **plik GGUF z modelem dostrojonym do wykonywania poleceń**, którego licencja obejmuje Twój sposób użycia. Format GGUF zapisuje model w postaci obsługiwanej przez zgodne środowiska uruchomieniowe. Gdy `llama-server` jest dostępny w ścieżce wyszukiwania poleceń, uruchom model z lokalnego pliku w terminalu. [Dokumentacja serwera llama.cpp](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)

```bash
llama-server -m /path/to/model.gguf
```

Domyślnie serwer nasłuchuje na interfejsie pętli zwrotnej. Otwórz w przeglądarce **na tym samym komputerze** lokalny adres wyświetlony przy uruchomieniu i wyślij krótkie zapytanie. Przed pomiarem wydajności na tym samym GPU zatrzymaj serwer działający na pierwszym planie za pomocą `Ctrl+C`. Jeśli zabraknie pamięci, uruchom serwer ponownie z mniejszym modelem albo ogranicz kontekst do 2048 tokenów za pomocą `llama-server -m /path/to/model.gguf -c 2048`. W tym limicie zostaw miejsce zarówno na zapytanie, jak i na odpowiedź.

## Osobno mierz szybkość odpowiedzi i przepustowość zadań wsadowych

Jeśli masz już kompilację llama.cpp i lokalny model w formacie GGUF, narzędzie testowe projektu osobno mierzy przetwarzanie zapytania i generowanie odpowiedzi. Zastąp przykładową ścieżkę poniżej własną. W przykładzie z dokumentacji test obejmuje 512 tokenów wejściowych, 128 tokenów wyjściowych i pięć powtórzeń. [Opcje llama-bench](https://github.com/ggml-org/llama.cpp/blob/master/tools/llama-bench/README.md)

```bash
llama-bench -m /path/to/model.gguf -p 512 -n 128 -r 5
```

Zapisz **tempo przetwarzania zapytania** (`pp`) i **tempo generowania** (`tg`). Następnie wyślij zapytanie z rzeczywistego zadania i zmierz czas od wysłania do pojawienia się pierwszego widocznego tokenu oraz od wysłania do zakończenia odpowiedzi. Model generujący cztery tokeny na sekundę potrzebuje około 64 sekund na napisanie odpowiedzi o długości 256 tokenów *od chwili rozpoczęcia generowania*. Długie zapytanie lub wczytywanie modelu od zera wydłuża oczekiwanie na pierwsze słowo. W przypadku kolejki zadań uruchamianej w nocy porównaj liczbę ukończonych zadań z użytecznym wynikiem na godzinę. Szybka odpowiedź z niedziałającym kodem nadal wymaga ponowienia zadania.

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
