---
title: "Testy NVIDIA RTX PRO Blackwell w lokalnych zadaniach AI: od 16 do 96 GB"
date: 2026-11-29
lastmod: 2026-11-29
toc: true
draft: false
description: "Porównaj pięć kart RTX PRO Blackwell w lokalnym czacie, generowaniu wideo i równoległej pracy agentów programistycznych. Zobacz, w których zadaniach 24, 32, 48 i 96 GB pamięci VRAM zmienia wynik."
genre: ["Sprzęt do AI", "Lokalna AI"]
tags: ["NVIDIA RTX PRO Blackwell", "Testy wydajności GPU", "VRAM", "agenci programistyczni", "generowanie wideo", "czas do pierwszego tokenu", "Qwen", "vLLM"]
cover: "/img/cover/rtx-pro-blackwell-local-ai-benchmarks.webp"
coverAlt: "Porównanie pojemności pamięci pięciu kart RTX PRO Blackwell, od 16 GB w modelu 2000 do 96 GB w modelu 6000."
coverCaption: ""
---

Do stacji roboczej obsługującej lokalny czat i generowanie wideo wybrałbym **RTX PRO 4500 z 32 GB**. Karta z 24 GB już radziła sobie z modelem o 27 miliardach parametrów przy precyzji 4-bitowej. Karta z 32 GB pomieściła wersję 8-bitową i ukończyła wszystkie dziewięć zadań wideo. Po przejściu na 48 GB żaden dodatkowy model z ośmiu testowanych nie zmieścił się w całości w pamięci GPU, ale liczba równocześnie działających agentów programistycznych wzrosła z **dziewięciu do 16**. [Testy wydajności Alexa Ziskinda](#references)

Wybór karty zależy od tego, co musi jednocześnie zmieścić się w pamięci. Jeśli korzystasz z niej samodzielnie, dobierz pojemność do swojego modelu lub najbardziej wymagającego zadania renderowania. Na współdzielonym serwerze uwzględnij pamięć na rozmowy i wagi. Serwer modelu udostępnia wszystkim użytkownikom jedną kopię wag. Każda aktywna rozmowa nadal potrzebuje pamięci na własny prompt i odpowiedź.

## Ile pamięci potrzebuje agent programistyczny?

Agent programistyczny odczytuje pliki, wywołuje narzędzia i wykorzystuje wyniki w kolejnych turach. Każda otwarta sesja przechowuje stan rozmowy w pamięci GPU. W teście **Agent Headroom** odtworzono zarejestrowaną sesję programistyczną wraz z wywołaniami narzędzi na tym samym modelu 9B na pięciu kartach. Każdy agent miał do dyspozycji do 64 000 tokenów kontekstu. Do wyniku wliczano tylko agentów, którzy ukończyli wszystkie tury. [Test agentów](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Największa karta miała sześciokrotnie więcej pamięci niż najmniejsza i obsłużyła **19 razy więcej agentów**. Na każdej karcie model zajmował pamięć tylko raz. Pozostałą pamięć można było przeznaczyć na kolejne sesje. Sesje nadal współdzieliły moc obliczeniową i przepustowość pamięci. Przy dwóch testowanych obciążeniach pojedynczy agent na karcie 4500 generował tekst szybciej niż pojedynczy agent na karcie 6000, ale karta 6000 obsłużyła jednocześnie o 29 agentów więcej.

| Model RTX PRO i pamięć VRAM | Agenci, którzy ukończyli wszystkie tury | Szybkość generowania na agenta przy tym obciążeniu |
|---|---:|---:|
| **2000 · 16 GB** | 2 | Brak danych |
| **4000 · 24 GB** | 5 | Brak danych |
| **4500 · 32 GB** | 9 | Około 61 tokenów/s |
| **5000 · 48 GB** | 16 | Brak danych |
| **6000 Max-Q · 96 GB** | 38 | Około 19 tokenów/s |

{{< figure src="agent-capacity.webp" alt="Na pięciu kartach RTX PRO liczba agentów, którzy ukończyli wszystkie tury przy równoległej pracy, rośnie kolejno od 2 przez 5, 9 i 16 do 38." caption="Ukończone sesje z jednym współdzielonym modelem 9B i oknem kontekstowym 64K tokenów na agenta." >}}

## Dlaczego użytkownicy czekają, nawet gdy model jest już załadowany

**Czas do pierwszego tokenu** to czas od wysłania żądania do otrzymania pierwszego fragmentu odpowiedzi. Przy 64 równoczesnych żądaniach do vLLM każdy użytkownik wysyłał 1 024 tokenów i prosił o 256 tokenów odpowiedzi. W przypadku Gemma 4 31B czas oczekiwania na pierwszy token spadł **z 29 sekund na karcie 5000 z 48 GB do 2,3 sekundy na karcie 6000 z 96 GB**. Dla zespołu czekającego przy terminalu te 26,7 sekundy mają większe znaczenie niż tempo generowania pozostałej części krótkiej odpowiedzi. [Test współdzielonego serwera](https://www.youtube.com/watch?v=TX-9duOkdIg&t=540s)

Karta z 32 GB pokazuje, jak powstaje kolejka przy innym modelu. Po załadowaniu modelu 27B na karcie 4500 w pamięci podręcznej kluczy i wartości (KV) mieściło się około **65 000 tokenów**. Pamięć podręczna przechowuje klucze i wartości z wcześniejszych tokenów, dzięki czemu model nie musi ich przeliczać na każdym kroku. Gdyby wszystkie 64 żądania jednocześnie osiągnęły pełną długość, dałyby łącznie **81 920 tokenów**, czyli 64 × (1 024 + 256). Same prompty liczyły 65 536 tokenów, czyli już niemal tyle, ile wynosiło zaokrąglone oszacowanie pojemności pamięci podręcznej. Czas oczekiwania na pierwszy token sięgnął **24,2 sekundy**. Duże zapotrzebowanie na pamięć podręczną częściowo tłumaczy to opóźnienie. Karty różnią się też mocą obliczeniową i przepustowością pamięci. Traktuj te czasy jako przykłady dla konkretnych obciążeń. Nie podano dokładnej statystyki opóźnienia, liczby powtórzeń ani ustawień pamięci podręcznej. [Jak działa pamięć podręczna KV według dokumentacji vLLM](https://docs.vllm.ai/en/latest/design/paged_attention/)

Aby umożliwić bezpośrednie porównanie, poniższa tabela i wykres pokazują wyniki dla **Gemma 4 31B** na obu kartach.

| Model RTX PRO i pamięć VRAM | Czas do pierwszego tokenu przy 64 żądaniach |
|---|---:|
| **5000 · 48 GB** | 29 sekund |
| **6000 Max-Q · 96 GB** | 2,3 sekundy |

{{< figure src="first-token-wait.webp" alt="Czas oczekiwania na pierwszy token w Gemma 4 31B przy 64 żądaniach: 29 sekund na PRO 5000 i 2,3 sekundy na PRO 6000." caption="Na obu kartach użyto tego samego modelu i tych samych długości żądań. Krótsze słupki oznaczają krótszy czas oczekiwania." >}}

## Kiedy 24 GB i 32 GB robią różnicę w pojedynczym zadaniu

W przypadku interaktywnego czatu najpierw sprawdź, czy **cały model mieści się w pamięci GPU**. Wszystkie pięć kart testowano w tej samej stacji roboczej Dell Precision z procesorem Xeon i 128 GB pamięci RAM. Kartą z 96 GB była RTX PRO 6000 Blackwell Max-Q Workstation Edition. Uruchomienie Qwen 27B w wersji 4-bitowej wymagało około 16,6 GB. W przypadku RTX PRO 2000 z 16 GB część obliczeń wykonywał procesor. Na RTX PRO 4000 z 24 GB zmieścił się cały model. Tempo generowania wzrosło **z 12,9 do 32,3 tokenów na sekundę**, czyli około 2,5 raza. Karta z 96 GB osiągnęła około 80 tokenów na sekundę w tym samym zadaniu czatowym. [Test z jednym użytkownikiem](https://www.youtube.com/watch?v=TX-9duOkdIg&t=193s)

| Model RTX PRO i pamięć VRAM | Gdzie działał model 4-bitowy | Tempo generowania w Qwen 27B |
|---|---|---:|
| **2000 · 16 GB** | GPU i CPU | 12,9 tokenów/s |
| **4000 · 24 GB** | Tylko GPU | 32,3 tokenów/s |
| **6000 Max-Q · 96 GB** | Tylko GPU | Około 80 tokenów/s |

{{< figure src="chat-output.webp" alt="W czacie z jednym użytkownikiem Qwen 27B osiąga na trzech kartach RTX PRO odpowiednio 12,9, 32,3 i około 80 tokenów na sekundę." caption="Jedna sesja czatu przy precyzji 4-bitowej. Karta z 16 GB wymagała wsparcia CPU." >}}

### Co daje przejście z 32 GB na 48 GB?

W porównaniu z użyciem **llama.cpp** na obu kartach zmieściło się tych samych sześć z ośmiu testowanych modeli. Karta 5000 z 48 GB szybciej przetwarzała prompt i generowała odpowiedź. Nie podano, którego modelu dotyczy każdy z wyników procentowych. Kolejny model w zestawie testowym wymagał około 60 GB. Przy hipotetycznym zadaniu wymagającym 40 GB karta z 48 GB miałaby wyraźną przewagę pod względem pojemności. Więcej o precyzji i kontekście znajdziesz w [poradniku sprzętowym dotyczącym Qwen na karcie z 32 GB](/articles/32gb-vram-qwen-27b-hardware-guide/).

| Faza inferencji | Wzrost tempa na karcie 5000 względem 4500 |
|---|---:|
| **Przetwarzanie promptu** | Około 30% |
| **Generowanie odpowiedzi** | Około 44% |

{{< figure src="phase-speed.webp" alt="PRO 5000 z 48 GB przetwarza prompty o około 30% szybciej i generuje odpowiedzi o około 44% szybciej niż PRO 4500 z 32 GB." caption="Każda wartość procentowa porównuje tę samą fazę na obu kartach. Wzrost tempa generowania o 44% skraca całe zadanie o mniej niż 44%." >}}

### Która karta wygeneruje wszystkie dziewięć klipów?

W generowaniu wideo kryterium zaliczenia jest prostsze. Test **LTX 2.5** w ComfyUI obejmował trzy rozdzielczości i trzy długości klipu: 5, 10 i 20 sekund. Klip zaliczano tylko wtedy, gdy całe zadanie wykonała karta. Początkowo karta z 16 GB wygenerowała klip 720p, pobierając dane na bieżąco z systemowej pamięci RAM. Po wyłączeniu tego trybu awaryjnego karta osiągnęła limit pamięci. [Test generowania wideo](https://www.youtube.com/watch?v=TX-9duOkdIg&t=341s)

| RTX PRO Blackwell | Klipy ukończone wyłącznie na GPU | Wynik testu |
|---|---:|---|
| **2000 · 16 GB** | 0 z 9 | Nawet najmniejsze zadanie przekroczyło pojemność pamięci GPU. |
| **4000 · 24 GB** | 6 z 9 | Trzy zadania wciąż przekraczały limit. |
| **4500 · 32 GB** | 9 z 9 | Wygenerowanie 20 sekund w rozdzielczości 1080p zajęło prawie dziewięć minut. |

{{< figure src="gpu-only-clips.webp" alt="Z dziewięciu zadań wideo wykonywanych wyłącznie na GPU karta PRO 2000 ukończyła zero, karta 4000 sześć, a karta 4500 dziewięć." caption="Trzy rozdzielczości i trzy długości klipu w ComfyUI. Klip zaliczano tylko wtedy, gdy całe generowanie przebiegło na GPU." >}}

Jeśli regularnie tworzysz 20-sekundowe klipy, przetestuj jeden z nich przed zakupem. Czas dziewięciu minut dotyczy jednego klipu. Liczba ukończonych zadań pokazuje, które karty poradziły sobie z całym zestawem. Dla pozostałych kombinacji rozdzielczości i długości nie podano czasów.

{{< youtube id="TX-9duOkdIg" enable="true" uploadDate="2026-11-28T08:53:46-08:00" title="5 NVIDIA GPUs… Where I’d Stop Spending" >}}

## Ile energii zużywa wykonanie zadania?

Wskaźnik **tokenów na dżul** określa, ile tekstu GPU generuje przy danym zużyciu energii. W czacie z jednym użytkownikiem na modelu 9B cztery mniejsze karty osiągnęły **od 76 do 79 tokenów na dżul**, a karta 6000 osiągnęła **51**. Przy takiej wydajności wygenerowanie 1 000 tokenów wymaga około **13 dżuli** na mniejszych kartach i **20 dżuli** na karcie 6000. Te liczby obejmują zużycie energii przez samą kartę, zmierzone za pomocą NVIDIA SMI. Miernik podłączony do gniazdka uwzględniłby również zużycie energii przez CPU i wentylatory oraz straty w zasilaczu. [Test zużycia energii](https://www.youtube.com/watch?v=TX-9duOkdIg&t=777s) · [Definicje pomiarów mocy karty według NVIDIA](https://docs.nvidia.com/deploy/nvidia-smi/index.html)

Przy obciążeniu generowanym przez 64 użytkowników cztery mniejsze karty osiągnęły około 15 tokenów na dżul, a karta 6000 około 10. Karta 4500 miała najniższe raportowane zużycie energii przez GPU w przeliczeniu na ukończony obraz lub klip. Karta 2000 nie ukończyła żadnego klipu wyłącznie na GPU, więc porównanie wszystkich pięciu kart pod względem zużycia energii w dżulach dla tego samego klipu generowanego wyłącznie na GPU byłoby mylące.

| Efektywność energetyczna karty GPU | RTX PRO od 2000 do 5000 | RTX PRO 6000 Max-Q |
|---|---:|---:|
| **Czat z jednym użytkownikiem na modelu 9B** | 76–79 tokenów/J | 51 tokenów/J |
| **Obsługa 64 użytkowników** | Około 15 tokenów/J | Około 10 tokenów/J |

{{< figure src="energy-efficiency.webp" alt="Efektywność energetyczna GPU w czacie z jednym użytkownikiem i przy obsłudze 64 użytkowników, wyrażona dla każdej grupy kart w wygenerowanych tokenach na dżul." caption="Wyższe wartości oznaczają więcej tekstu na dżul energii zużytej przez GPU. Zakres 76–79 obejmuje wyniki czterech mniejszych kart." >}}

Przy doborze sprzętu do współdzielonej usługi weź pod uwagę energię zużywaną na odpowiedź i czas oczekiwania akceptowalny dla użytkowników. Klip może wygenerować się przez noc, a oczekiwanie na odpowiedź agenta programistycznego wstrzymuje pracę w edytorze.

## Co jeszcze wynika z pomiarów?

**Dwie karty z 48 GB według szacunku obsłużyłyby 32 sesje agentów. Jedna karta z 96 GB ukończyła 38.** Załóżmy, że każda karta 5000 uruchamia własną kopię modelu 9B, a żądania rozkładają się równo między karty. Podwojenie zmierzonego wyniku 16 sesji daje szacunkowo 32 ukończone sesje na obu kartach łącznie. Karta 6000 samodzielnie ukończyła 38 sesji, czyli o sześć więcej i około 19% powyżej szacunku. Zarejestrowaną sesję odtworzono tylko w konfiguracjach jednokartowych. Rozdzielenie jednego modelu między dwie karty to inna konfiguracja.

| Konfiguracja do odtworzenia sesji na modelu 9B | Sesje | Podstawa wyniku |
|---|---:|---|
| **Jedna karta 5000 z 48 GB** | 16 | Pomiar |
| **Dwie karty 5000 po 48 GB** | 32 | Szacunek, po 16 na niezależną kopię modelu |
| **Jedna karta 6000 Max-Q z 96 GB** | 38 | Pomiar |

{{< figure src="agent-deployment-options.webp" alt="Na jednej karcie z 48 GB sesje ukończyło 16 agentów, a na jednej karcie z 96 GB ukończyło je 38 agentów. Dla dwóch niezależnie działających kart po 48 GB szacunek wynosi 32." caption="Kreskowany słupek oznacza szacunek. Kolejkowanie, pobór mocy i tempo generowania na agenta w konfiguracji dwukartowej wciąż wymagają pomiarów." >}}

**Tempo generowania wyższe o 44% skraca czas zadania o mniej niż 44%.** Załóżmy, że na karcie 4500 przetworzenie promptu zajmuje 50 sekund, a wygenerowanie odpowiedzi kolejne 50 sekund. Jeśli zmierzone wzrosty tempa o 30% i 44% dotyczą również twojego modelu, to samo zadanie na karcie 5000 zajmie około **73 sekund** (50 ÷ 1,30 na przetworzenie promptu plus 50 ÷ 1,44 na wygenerowanie odpowiedzi). Oszczędność to około 27 sekund bez uwzględniania kolejkowania i ładowania modelu. Zmierz czas obu faz własnego zadania, zanim ocenisz koszt wymiany karty.

**W tych zadaniach tekstowych uwzględnij na karcie 6000 zużycie energii przez GPU na token wyższe o mniej więcej połowę.** Energia na token to odwrotność liczby tokenów na dżul. Przy tej samej długości odpowiedzi modelu 9B podzielenie wartości z zakresu 76–79 przez 51 oznacza, że GPU karty 6000 zużywa **o 49–55% więcej energii**. Dane dla 64 użytkowników dają podobny szacunek: 15 ÷ 10, czyli około **50% więcej**. Dla zespołu intensywnie korzystającego z usługi krótszy czas oczekiwania na pierwszy token nadal ma znaczenie. Obliczenie nie uwzględnia ceny prądu ani czasu bezczynności.

## Którą kartę RTX PRO bym wybrał?

Do **jednej sesji czatu z modelem 27B przy precyzji 4-bitowej** wybrałbym kartę 4000 z 24 GB. Do **czatu przy precyzji 8-bitowej i pełnego zestawu zadań wideo** wybrałbym kartę 4500 z 32 GB. Karta 5000 z 48 GB ma sens, gdy konkretne zadanie przekracza limit 32 GB lub gdy od dziesięciu do 16 agentów musi równolegle ukończyć odtwarzaną sesję testową. W tym zestawieniu karta 6000 z 96 GB sprawdziła się przy obsłudze 64 użytkowników przez model Gemma oraz przy modelach zbyt dużych, by zmieścić się w 48 GB.

Przed zakupem zapisz długość swojego najdłuższego promptu w tokenach, szczytową liczbę równoczesnych sesji i liczbę sekund, przez które użytkownicy są gotowi czekać na pierwszy fragment odpowiedzi. Odtwórz takie obciążenie z modelem i precyzją, których zamierzasz używać. Przy wideo dodaj najdłuższy klip i sprawdź, czy mechanizm renderujący korzystał z systemowej pamięci RAM. W kolejnych przebiegach używaj tego samego pliku modelu, tej samej wersji środowiska wykonawczego i tej samej precyzji pamięci podręcznej. W porównaniu pięciu kart nie podano tych szczegółów ani zmienności wyników między przebiegami. Wybierz kartę o najmniejszej pojemności, która mieści się w twoim limicie czasu.

### Testowane modele GPU na Amazonie

Sprawdź w ofercie pojemność pamięci VRAM i wersję karty, zwłaszcza w przypadku **modelu 5000 z 48 GB** i **modelu 6000 Max-Q**. Jako uczestnik programu partnerskiego Amazon zarabiam na kwalifikujących się zakupach.

| RTX PRO Blackwell | Oferta w amerykańskim serwisie Amazon |
|---|---|
| **2000** | [RTX PRO 2000, 16 GB](https://www.amazon.com/dp/B0GLHTR212?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4000** | [RTX PRO 4000, 24 GB](https://www.amazon.com/dp/B0GLJYHH7W?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **4500** | [RTX PRO 4500, 32 GB](https://www.amazon.com/dp/B0FJQHCPPS?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **5000** | [RTX PRO 5000, 48 GB](https://www.amazon.com/dp/B0GLHLSYPC?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |
| **6000 Max-Q** | [RTX PRO 6000 Max-Q Workstation Edition, 96 GB](https://www.amazon.com/dp/B0FPZMMB23?&linkCode=ll2&tag=sos08d-20&linkId=6e5f71451a02e592e9c2f95e3d20d192&language=en_US&ref_=as_li_ss_tl) |

## Źródła {#references}

- [Alex Ziskind, *5 NVIDIA GPUs… Where I’d Stop Spending*](https://www.youtube.com/watch?v=TX-9duOkdIg). Opublikowano 28 listopada 2026 r. Konfiguracja stacji roboczej, obciążenia testowe i pomiary wykorzystane w tabelach i na wykresach. Sprzęt do porównania dostarczyła firma PNY.
- [Specyfikacje kart GPU NVIDIA RTX PRO do komputerów stacjonarnych](https://www.nvidia.com/en-us/products/workstations/professional-desktop-gpus/). Oferta modeli i pojemności pamięci.
- [vLLM, *Paged Attention*](https://docs.vllm.ai/en/latest/design/paged_attention/). Opis sposobu, w jaki mechanizm uwagi porządkuje klucze i wartości w pamięci GPU.
- [NVIDIA System Management Interface](https://docs.nvidia.com/deploy/nvidia-smi/index.html). Definicje odczytów poboru mocy karty.
