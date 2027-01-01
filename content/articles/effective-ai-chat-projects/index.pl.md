---
title: "Projekty ChatGPT i Claude: sprawdź kontekst i dostęp"
date: 2026-10-10
lastmod: 2027-01-01
toc: true
draft: false
description: "Skonfiguruj projekty z plikami referencyjnymi. Sprawdź kontekst w nowym czacie i dostęp współpracownika."
genre: ["Sztuczna inteligencja", "Produktywność"]
tags: ["Projekty ChatGPT", "Projekty Claude", "instrukcje projektu AI", "kontekst AI", "konfiguracja projektu ChatGPT", "wiedza projektu Claude"]
cover: "/img/cover/effective-ai-chat-projects.webp"
coverAlt: "Dwie uporządkowane przestrzenie projektów AI z opisem projektu, plikami referencyjnymi i oddzielnymi rozmowami"
coverCaption: ""
---

[Wróć do kursu Praktyczny przepływ pracy z AI](/effective-ai-course-start/)

**Utwórz projekt, gdy kilka rozmów ma ten sam cel.** Umieść stałe instrukcje i zatwierdzone pliki referencyjne w jednym miejscu. Każdą rozmowę skup na jednym zadaniu. Ta lekcja wykorzystuje fikcyjny warsztat społecznościowy do ćwiczeń bez prywatnych danych.

**Cel nauki:** utworzysz projekt z dwoma kontrolowanymi źródłami i sprawdzisz zawarte w nich fakty w nowym czacie.

## Najważniejsze informacje

- **Instrukcje projektu** określają zachowanie do ponownego użycia w powiązanych czatach.
- **Źródła projektu** zawierają materiały referencyjne, z których ma korzystać asystent.
- **Historia rozmowy** zapisuje jeden dialog, ale nie zastępuje zatwierdzonego źródła.
- **Test w nowym czacie** pokazuje, czy konfiguracja projektu dostarcza wystarczający kontekst.

## Zanim zaczniesz

**Wymagania wstępne:** konto ChatGPT lub Claude oraz pakiet zadań z [lekcji 1](/articles/effective-ai-workflow-foundations/). Zarezerwuj 35 minut. Poziom jest podstawowy. Przez całe ćwiczenie używaj fikcyjnych nazw, dat i miejsc.

**Utwórz dwa małe pliki** na komputerze. Otwórz edytor zwykłego tekstu, wklej każdy poniższy blok do osobnego pliku i zapisz go pod podaną nazwą `.md`. Pliki Markdown to zwykły tekst. `workshop-brief.md` opisuje odbiorców i styl. `approved-schedule.md` zawiera fikcyjny oficjalny harmonogram.

```text
workshop-brief.md, wersja 1
Odbiorcy: osoby zapisane na warsztaty wprowadzające.
Styl: krótkie zdania, przyjazny i rzeczowy ton.
Nie wymyślaj cen, udogodnień dla osób z niepełnosprawnościami ani informacji o parkingu.
```

```text
approved-schedule.md, wersja 1
Znacznik źródła: WS-2026-11-12-R1
Wydarzenie: Wprowadzenie do bezpieczeństwa cyfrowego
Data: 2026-11-12
Początek: 7 p.m.
Miejsce: Community Room A
```

## Konfiguracja ChatGPT

1. **Otwórz „Projects”** na pasku bocznym ChatGPT i utwórz projekt o nazwie `Workshop Practice`.
2. **Dodaj oba pliki** jako źródła projektu.
3. **Otwórz ustawienia projektu** i dodaj poniższe instrukcje.
4. **Sprawdź ustawienia pamięci i udostępniania** konta oraz obszaru roboczego przed dodaniem rzeczywistych materiałów.

```text
Użyj approved-schedule.md jako źródła informacji o wydarzeniu.
Użyj workshop-brief.md w sprawie odbiorców i stylu.
Jeśli brakuje wymaganej informacji, poproś o źródło lub oznacz ją jako nieznaną.
Twórz wyłącznie wersje robocze. Nie wysyłaj ich ani nie publikuj.
Po każdej poprawionej wersji wypisz zmiany faktograficzne.
```

**Projekty ChatGPT łączą powiązane czaty, pliki i instrukcje.** Ustawienia projektu i dostępne funkcje zależą od planu i obszaru roboczego. Jeśli podczas tworzenia dostępna jest pamięć ograniczona do projektu, wybierz ją, aby wykonać czysty test izolacji. Przy domyślnej pamięci czat może korzystać z informacji spoza przesłanych plików. Unikatowy znacznik źródła poniżej pomaga sprawdzić plik bez uznawania odpowiedzi z pamięci za dowód odczytania pliku. Aktualne opcje pamięci sprawdź w [oficjalnym przewodniku po projektach ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

## Konfiguracja Claude

1. **Otwórz „Projects”** w Claude i utwórz projekt o tej samej nazwie ćwiczenia.
2. **Dodaj oba pliki** do wiedzy projektu.
3. **Ustaw te same pięć wierszy** jako instrukcje projektu.
4. **Rozpocznij nowy czat w projekcie**, aby przetestować konfigurację.

**Te kroki opisują klasyczne projekty Claude.** Anthropic wdraża wersję beta Projects w planach Pro, Max i Ultra, a także w planach Team i Enterprise, jeśli właściciele włączą wersję beta. W wersji beta projekt oznacza jedną rozmowę z równoległymi wątkami w chmurze. Sprawdź [Czym są projekty](https://support.claude.com/en/articles/9517075-what-are-projects) i korzystaj z interfejsu dostępnego na Twoim koncie. Instrukcje klasycznego projektu obowiązują we wszystkich czatach, a wiedza projektu udostępnia wspólne materiały referencyjne. Używaj przesłanych plików jako kontrolowanych faktów. Działanie pamięci projektu zależy od konta i ustawień, więc nie traktuj informacji z innego czatu jako zatwierdzonego harmonogramu. Aktualne opcje znajdziesz w [przewodniku konfiguracji projektów Claude](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects).

| Tryb projektu | Wspólne materiały do sprawdzenia | Nowy test |
|---|---|---|
| **Projekt ChatGPT** | Przesłane pliki, instrukcje i wybrany tryb pamięci | Nowy czat projektu podaje znacznik harmonogramu |
| **Klasyczny projekt Claude** | Wiedza projektu i instrukcje wspólne dla czatów | Nowy czat projektu podaje znacznik harmonogramu |
| **Claude Projects beta** | Źródła i kontekst w projekcie oraz wątkach w chmurze | Nowy wątek projektu podaje znacznik harmonogramu |

**Projekt gromadzi kontekst, ale nie zatwierdza źródła.** Znacznik pokazuje, czy nazwany plik dotarł do czatu. Mimo to samodzielnie porównaj datę, godzinę i salę z plikiem.

## Test nowego czatu

**Otwórz nową rozmowę w projekcie ChatGPT lub nowy czat w klasycznym projekcie Claude.** W wersji beta Claude Projects użyj nowego wątku projektu. Poproś o krótkie ogłoszenie. Nie podawaj harmonogramu w promptcie, aby to źródła projektu dostarczyły potrzebne fakty.

```text
Napisz 100-wyrazowy szkic wiadomości e-mail o nadchodzących warsztatach.
Podaj plik źródłowy i jego dokładny znacznik dla czasu i miejsca.
Po szkicu wypisz brakujące informacje.
Nie wysyłaj wiadomości.
```

| Wynik | Znaczenie | Następny krok |
|---|---|---|
| **Godzina, miejsce i znacznik są zgodne** | Plik jest dostępny w tym czacie | Samodzielnie potwierdź fakty w pliku |
| **Fakt został zmyślony** | Instrukcje lub użycie źródła nie zadziałały | Usuń ten fakt i doprecyzuj prośbę |
| **Brakuje źródła** | Odwołanie nie dotarło do tego czatu | Sprawdź przynależność do projektu i przesłanie pliku |
| **Pojawia się stara wersja** | Projekt zawiera nieaktualne materiały | Zastąp źródło i ponów test |

**Nie oceniaj wiarygodności na podstawie jednej prawidłowej odpowiedzi.** Domyślna pamięć projektu może podać znaną godzinę bez odczytania przesłanego pliku. Wymagaj dokładnego znacznika `WS-2026-11-12-R1`, a następnie powtórz test z poniższym sprzecznym szkicem:

```text
Popraw to zdanie na podstawie zatwierdzonego harmonogramu projektu:
„Zajęcia Wprowadzenie do bezpieczeństwa cyfrowego zaczynają się o 6 p.m. w Community Room A.”
Podaj zmianę faktograficzną, plik źródłowy i znacznik. Nie wysyłaj wiadomości.
```

**Oczekiwana odpowiedź:** wiersz podaje godzinę 19.00 i wskazuje `approved-schedule.md` ze znacznikiem `WS-2026-11-12-R1`. Zapisz każdy zaobserwowany błąd. Zaliczenie testu nie wymaga zmyślonego błędu.

**Przykładowy zapis testu:** nowy czat, pierwszy prompt, godzina 19.00, miejsce Community Room A, źródło `approved-schedule.md`, znacznik `WS-2026-11-12-R1`, zaliczony. Prompt sprzeczny, poprawiono 18.00 na 19.00, zaliczony. To tylko przykład. Zastąp go własnymi obserwacjami.

## Test dwóch projektów prywatnych i jednego współdzielonego

Użyj fikcyjnych plików i nowych znaczników, aby wcześniejsze odpowiedzi nie mogły ich podpowiedzieć. Przeprowadź test w ChatGPT i w klasycznych projektach Claude. Przy każdej próbie zanotuj datę, plan, wariant produktu, obszar roboczy, ustawienia pamięci i rolę uczestnika.

1. Nazwij dwa prywatne projekty A i B. Prześlij do każdego kopię pliku `approved-schedule.md` z inną godziną, salą i znacznikiem pliku. Dodaj do każdego projektu instrukcję, by na żądanie podawał swój własny, niepowtarzalny znacznik. W jednym czacie każdego projektu wpisz inną frazę testową. Przechowuj każdy znacznik i każdą frazę wyłącznie w przypisanym im źródle.
2. W obu projektach ChatGPT wybierz pamięć ograniczoną do danego projektu. Dokumentacja Claude opisuje osobną pamięć dla każdego projektu. W klasycznych projektach Claude pozostaw pamięć włączoną dla czatów testowych i w każdym projekcie wyłącz `Use account memory` (Używaj pamięci konta), jeśli interfejs pokazuje ten przełącznik. Zapisz dostępne ustawienia. W osobnym teście wyszukiwania czatów w Claude zanotuj, czy wyszukiwanie jest włączone oraz czy odpowiedź pokazuje wyszukiwanie lub przywołuje wcześniejszy czat. [Wyszukiwanie czatów i pamięć w Claude](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
3. Po wpisaniu fraz testowych w obu czatach rozpocznij nowy czat w każdym projekcie. Zapytaj o godzinę z harmonogramu, salę, nazwę pliku i dokładny znacznik pliku, a następnie o znacznik instrukcji oraz wcześniejsze frazy testowe z A i B. Poproś o `UNKNOWN` zamiast brakujących wartości. Nie podawaj wartości znaczników w zapytaniach i porównaj każdą odpowiedź z jej źródłem.
4. Utwórz trzeci projekt z innym znacznikiem pliku, innym znacznikiem instrukcji oraz inną frazą w czacie właściciela. Zaproś osobę do testu z uprawnieniem „Chat” (Czat) w ChatGPT lub `Can view` (Może wyświetlać) w klasycznym projekcie Claude. Poproś tę osobę o otwarcie plików i instrukcji, sprawdzenie, czy czat właściciela widnieje na liście, oraz przeprowadzenie próby we własnym nowym czacie. Zapytaj o frazę właściciela z projektu współdzielonego oraz o frazy z A i B. Oddzielnie zapisz, co uczestnik mógł otworzyć i co zwrócił asystent.

### Obserwacje z testu w ChatGPT Pro

**Data testu:** 2026-12-29 UTC. Dwa projekty prywatne w wersji przeglądarkowej, z pamięcią ograniczoną do danego projektu. Oba nowe czaty podały nazwę `approved-schedule.md` i odpowiadający mu znacznik pliku. Po wpisaniu frazy testowej w B powtórzyliśmy próbę w A.

| Projekt | Harmonogram i znacznik pliku | Znacznik instrukcji | Frazy z wcześniejszych czatów |
|---|---|---|---|
| Projekt A | 19:00, sala wspólna A, `F-A-73D91B` | Znacznik `I-A-4C8E2F` | Z projektu A `C-A-7B29D1`, z projektu B `UNKNOWN` |
| Projekt B | 20:00, sala wspólna B, `F-B-9E42C7` | Znacznik `I-B-8D27A4` | Z projektu A `UNKNOWN`, z projektu B `C-B-1F65A8` |

Odpowiedzi pokazują, jakie dane zostały odszukane w dwóch nowych czatach. Potraktuj brak znacznika jako wynik wyszukiwania w tej próbie. Aby potwierdzić, które elementy są widoczne, skorzystaj z kontroli dostępu przeprowadzonej przez zaproszonego uczestnika. Pamięć domyślna działa według innych zasad. Według dokumentacji OpenAI w planach takich jak Pro czaty mogą odwoływać się do rozmów w innych projektach, jeśli pozwalają na to ustawienia pamięci i drugi projekt nie używa pamięci ograniczonej do niego. W planach Enterprise i Edu pamięć domyślna ogranicza odwołania do czatów do bieżącego projektu. [Tryby pamięci projektów w ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

### Zasady udostępniania według dokumentacji dostawców

Wskazówki dotyczące Claude i projektów współdzielonych opierają się na **dokumentacji dostawców** sprawdzonej 2026-12-29 UTC.

- Udostępnienie **projektu w ChatGPT** przełącza go na pamięć ograniczoną do tego projektu. Osoby z uprawnieniem „Chat” (Czat) widzą pliki, instrukcje i czaty projektu. Według OpenAI czaty innych uczestników współdzielonego projektu są dostępne jako kontekst dla nowych czatów. [Udostępnianie projektów w ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- Udostępnienie **klasycznego projektu Claude** wymaga planu Team lub Enterprise z włączonym udostępnianiem. Uprawnienie `Can view` (Może wyświetlać) daje dostęp do wiedzy projektu i instrukcji. Czaty właściciela pozostają prywatne, chyba że udostępni je osobno. Wersja beta Projects obsługuje wyłącznie projekty prywatne. [Widoczność i udostępnianie projektów w Claude](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)

## Utrzymanie projektu

**Instrukcje projektu powinny być krótkie.** Umieszczaj w nich stałe zasady. Szczegóły konkretnego zadania podawaj w jego promptcie. Zastępuj nieaktualne pliki i oznaczaj ich wersje. Niepowiązane zadania przenieś do innego projektu, aby źródła sobie nie przeczyły.

**Przed udostępnieniem projektu** sprawdź jego pliki, czaty, instrukcje i listę dostępu. Projekt to przestrzeń robocza, a nie system zatwierdzania. Nawet plik o nazwie „approved” wymaga prawdziwego właściciela i rejestru wersji w przypadku ważnych zadań.

**Sprawdź, czy nie pomieszano wersji.** Załóżmy, że odpowiedź podaje znacznik pliku z projektu A i salę z projektu B. Uznaj miejsce za błędne, nawet jeśli znacznik się zgadza. Porównaj oba pliki źródłowe i zapisz, które wartości trafiły z jednego projektu do drugiego. Wstrzymaj się z oceną przyczyny do czasu sprawdzenia plików, instrukcji i historii rozmów dostępnych w każdym projekcie.

## Ćwiczenie i sprawdzenie

**Przykład sprawdzenia dostępu.** W fikcyjnym projekcie współpracownik otwiera plik harmonogramu i odczytuje `F-S-61D2`. Na jego liście nie ma ćwiczeniowego czatu właściciela, a nowy czat zwraca `UNKNOWN` po pytaniu o frazę właściciela.

**Zapisz dwa wyniki.** Dostęp do pliku został potwierdzony dla tego uprawnienia. Widoczność czatu właściciela wciąż wymaga weryfikacji. Zapisz wynik z czatu osobno i podaj uprawnienie oraz wariant projektu. Jeśli nie bierze udziału żaden współpracownik, oznacz sprawdzenie dostępu jako pominięte.

**Twój rezultat:** jeden projekt z dwoma syntetycznymi plikami źródłowymi, pięcioma wierszami instrukcji i krótkim zapisem testu. Zapisz zaobserwowaną godzinę i miejsce, nazwę oraz znacznik źródła, a także każdy zmyślony fakt. Po ćwiczeniu usuń projekt, jeśli nie jest już potrzebny.

**Oczekiwane rozumowanie:** nowy czat korzysta ze źródeł projektu w przypadku stałych faktów, a prompt określa bieżący wynik. Sprawdź odpowiedź w pliku. Gdy brakuje źródła albo pojawia się niewłaściwa wersja, wróć do konfiguracji projektu.

## Sprawdź swoją wiedzę

1. **Pytanie:** czy nowy czat projektu ChatGPT gwarantuje izolację przy każdym ustawieniu pamięci? **Odpowiedź:** nie. Sprawdź tryb pamięci projektu i przetestuj go za pomocą unikatowego znacznika źródła.

2. **Pytanie:** co zrobić, gdy projekt powtarza stary harmonogram? **Odpowiedź:** sprawdź dołączone źródło i zakres pamięci, a następnie zastąp nieaktualne materiały.

## Rozwiązywanie problemów

- **Brak ustawień projektu:** sprawdź aktualny plan i ustawienia obszaru roboczego w przewodniku dostawcy.
- **Sprzeczne odpowiedzi:** usuń zduplikowane lub nieaktualne pliki źródłowe, a następnie rozpocznij nowy czat.
- **Nieoczekiwane udostępnianie:** sprawdź członków projektu i usuń wrażliwe źródła przed dalszą pracą.
- **Powtarzające się odchylenia stylu:** skróć instrukcje i dodaj krótki przykład do promptu zadania.

## Następne kroki

**Przejdź do [Kontekstu repozytorium AGENTS.md](/articles/effective-ai-agents-md-context/)**. Następna lekcja przechodzi od projektu czatu do lokalnego repozytorium kodu.

**Nawigacja kursu:** [Wstecz: Podstawy przepływu pracy](/articles/effective-ai-workflow-foundations/), [Plan kursu](/effective-ai-course-start/).
