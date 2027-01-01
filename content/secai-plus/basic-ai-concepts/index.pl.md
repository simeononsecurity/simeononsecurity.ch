---
title: "CompTIA SecAI+ CY0-001: Podstawy AI i weryfikacja pochodzenia"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Sprawdź wersje pobranych źródeł i ustal, jakie informacje potwierdza podpisany zapis pochodzenia materiału."
genre: ["Kurs CompTIA SecAI+", "Pojęcia AI", "Uczenie maszynowe", "Głębokie uczenie", "Duże modele językowe", "Generatywna AI", "Zarządzanie danymi", "Bezpieczeństwo AI", "CY0-001", "Sztuczna inteligencja"]
tags: ["CompTIA SecAI+", "CY0-001", "uczenie maszynowe", "głębokie uczenie", "transformery", "generatywna AI", "duże modele językowe", "małe modele językowe", "inżynieria promptów", "prompty systemowe", "dostrajanie", "kwantyzacja", "przycinanie", "generowanie wspomagane wyszukiwaniem", "osadzenia", "przechowywanie wektorów", "rodowód danych", "proweniencja danych", "integralność danych", "cykl życia AI", "człowiek w pętli", "podstawy AI"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Futurystyczne centrum danych wypełnione rzędami świecących szaf serwerowych i holograficznych ekranów, na ciemnym tle z żywymi niebieskimi i zielonymi akcentami."
coverCaption: "Opanuj podstawy AI kryjące się za egzaminem CY0-001"
---

[Kliknij tutaj, aby wrócić do strony kursu CompTIA SecAI+ (po angielsku)](https://simeononsecurity.com/secai-plus-start/)

**Podstawowe pojęcia AI związane z cyberbezpieczeństwem** to **17%** egzaminu **CompTIA SecAI+ (CY0-001)**. Ta dziedzina buduje wspólne słownictwo potrzebne, zanim zaczniesz zabezpieczać AI lub wykorzystywać ją do obrony sieci. *Nie możesz chronić systemu, którego nie rozumiesz, więc najpierw opanuj te terminy. Każda późniejsza dziedzina je zakłada.*

AI nie jest magią. To statystyka, dane i moc obliczeniowa działające razem. Gdy zobaczysz, jak modele się uczą, jak prompty kierują nimi, jak jakość danych kształtuje ich zachowanie i jak model przechodzi przez swój cykl życia, ryzyka bezpieczeństwa staną się oczywiste, a zabezpieczenia zrozumiałe. Ta dziedzina ma trzy cele: porównać typy i techniki AI, wyjaśnić bezpieczeństwo danych dla AI i wyjaśnić bezpieczeństwo w całym cyklu życia AI.

## Podstawy AI i uczenia maszynowego

Ta dziedzina układa się w warstwy. Każda wewnętrzna warstwa to bardziej konkretne podejście do budowania systemów naśladujących ludzkie rozumowanie.

| Termin | Co oznacza |
|------|---------------|
| **Sztuczna inteligencja (AI)** | Każdy system naśladujący ludzkie rozumowanie lub podejmowanie decyzji |
| **Uczenie maszynowe (ML)** | Systemy, które uczą się wzorców z danych, zamiast kierować się jawnymi regułami |
| **Głębokie uczenie** | Uczenie maszynowe wykorzystujące wielowarstwowe sieci neuronowe do modelowania złożonych wzorców |
| **Generatywna AI** | AI tworząca nowe treści, takie jak tekst, obrazy, dźwięk lub kod |
| **Uczenie statystyczne** | Wyciąganie wniosków z danych metodami statystycznymi, a nie za pomocą ręcznie napisanej logiki |

*Uczenie statystyczne leży u podstaw całego uczenia maszynowego. Gdy widzisz pytanie o to, jak model się „uczy", odpowiedź prawie zawsze dotyczy wyodrębniania wzorców z danych, a nie zaprogramowanych reguł.*

## Kluczowe architektury modeli

Nowoczesną AI napędza kilka konkretnych projektów, a egzamin oczekuje, że będziesz je odróżniać.

- **Transformer** to architektura sieci neuronowej stojąca za nowoczesnymi modelami językowymi. Wykorzystuje mechanizm uwagi do ważenia, jak części danych wejściowych odnoszą się do siebie, co pozwala dobrze obsługiwać długi kontekst.
- **Generatywna sieć przeciwstawna (GAN)** łączy dwie konkurujące sieci. Generator tworzy fałszywe dane, a dyskryminator je ocenia, a generator poprawia się, aż dyskryminator nie potrafi już odróżnić jego wyników od prawdziwych danych.
- **Przetwarzanie języka naturalnego (NLP)** to zestaw technik, które pozwalają maszynom rozumieć, interpretować i tworzyć ludzki język.
- **Duży model językowy (LLM)** to model NLP trenowany na ogromnych korpusach tekstowych do generowania języka i rozumowania nad nim.
- **Mały model językowy (SLM)** to kompaktowy model dostrojony do wydajności i pracy na urządzeniu, gdzie liczą się koszt, opóźnienie i prywatność.

*GAN-y stoją za deepfake'ami, które wracają w dziedzinie 3. Zapamiętaj parę generator kontra dyskryminator.*

## Techniki trenowania modeli

Sposób, w jaki model się uczy, określa, jakich danych potrzebuje i gdzie może popełnić błąd.

| Metoda | Jak się trenuje |
|--------|---------------|
| **Uczenie nadzorowane** | Uczy się na parach oznaczonych danych wejściowych i wyjściowych |
| **Uczenie nienadzorowane** | Znajduje strukturę i skupienia w nieoznaczonych danych |
| **Uczenie ze wzmocnieniem** | Uczy się na podstawie nagród i kar podczas interakcji ze środowiskiem |
| **Uczenie sfederowane** | Trenuje lokalnie i udostępnia aktualizacje modelu do agregacji, zamiast rutynowo gromadzić surowe dane treningowe |

Uczenie sfederowane ogranicza rutynowe przesyłanie surowych danych, ale nie gwarantuje prywatności. Aktualizacje modelu i wytrenowany model mogą ujawniać informacje o uczestnikach. Oceń przepływ danych, zastosuj odpowiednie zabezpieczenia, takie jak bezpieczna agregacja, i przetestuj ryzyko prywatności. Zobacz [analizę ataków na prywatność w uczeniu sfederowanym według NIST](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

Po treningu bazowym dostrajasz model i zmniejszasz go na potrzeby produkcji:

- **Dostrajanie (fine-tuning)** dodaje dodatkowy trening, aby przystosować wstępnie wytrenowany model do konkretnego zadania lub dziedziny.
- **Przycinanie (pruning)** usuwa niepotrzebne wagi, aby zmniejszyć model bez większej utraty dokładności.
- **Kwantyzacja (quantization)** zmniejsza precyzję liczbową wag, aby oszczędzać pamięć i działać szybciej.
- **Walidacja modelu** testuje wytrenowany model na danych odłożonych, aby potwierdzić, że uogólnia, a nie zapamiętuje.
- **Epoka (epoch)** to jedno pełne przejście całego zbioru danych treningowych przez model.

### Porównaj mniejszy model z modelem odniesienia

Zespół chce szybciej klasyfikować zgłoszenia. **Przycinanie** usuwa wybrane parametry lub struktury. **Kwantyzacja** obniża precyzję liczbową. Zmierz wyniki obu metod na docelowym sprzęcie. Żadna nie gwarantuje przyspieszenia ani zachowania dokładności dla rzadkich klas.

W ramach **celu 1.1** porównaj modele na tych samych odłożonych przypadkach. Jeśli model odniesienia wykrywa 19 z 20 pilnych zgłoszeń, a mniejszy 15, czułość spada z 95% do 75%. *Przy wymaganej czułości 90% dla pilnych zgłoszeń odrzuć mniejszy model, nawet gdy rośnie ogólna dokładność.*

## Inżynieria promptów

Kierujesz zachowaniem modelu za pomocą promptów i ról, które mu nadajesz, bez ponownego trenowania.

- **Prompt systemowy** ustala rolę, reguły i ograniczenia modelu, zanim pojawią się jakiekolwiek dane wejściowe użytkownika.
- **Prompt użytkownika** to dane wejściowe dostarczane przez osobę podczas rozmowy.
- **Rola systemowa** przypisuje personę lub funkcję, którą model powinien przyjąć, na przykład surowego recenzenta bezpieczeństwa lub pomocnego nauczyciela.
- **Szablon promptu** to wielokrotnie używalna, parametryzowana struktura zapewniająca spójne dane wejściowe i wyjściowe. Nie jest granicą autoryzacji.

Liczba przykładów dołączonych do promptu również kształtuje odpowiedź:

| Technika | Liczba podanych przykładów |
|-----------|----------------|
| **Promptowanie zero-shot** | Brak, model opiera się na wcześniejszym treningu |
| **Promptowanie one-shot** | Jeden przykład do naśladowania |
| **Promptowanie multi-shot** | Kilka przykładów ustalających wzorzec |

Szablony promptów i prompty systemowe kierują zachowaniem. Egzekwuj uprawnienia dostępu i narzędzi poza modelem. Testuj niezaufane dane wejściowe pod kątem nadpisania instrukcji.

### Sprawdź, co model kopiuje z przykładów (cel 1.1)

Podsumowanie zgłoszenia musi zawierać pole `owner`. Instrukcja systemowa wymaga `unknown`, gdy zgłoszenie nie wskazuje osoby odpowiedzialnej. W każdym porównaniu użyj tego samego modelu, reguły i wcześniej niewidzianego zgłoszenia. W dostarczonych wynikach polecenie bez przykładów zwraca `unknown`. Z jednym przykładem model kopiuje `NetOps` mimo braku osoby odpowiedzialnej. Z dwoma przykładami, jednym z osobą i jednym bez, zwraca `unknown`. Uznaj pierwszy i trzeci wynik za poprawne. Przed przyjęciem szablonu sprawdź oba przypadki w nowych zgłoszeniach.

## Przetwarzanie danych dla AI

Modele są tak dobre, jak ich dane, więc zarządzaj nimi i weryfikuj je na każdym etapie.

- **Czyszczenie danych** koryguje lub usuwa niedokładne, niekompletne i zduplikowane rekordy.
- **Weryfikacja danych** potwierdza, że dane są poprawne i odpowiednie do celu przed trenowaniem.
- **Rodowód danych** dokumentuje ścieżkę danych od źródła przez każdą transformację.
- **Proweniencja danych** ustala, skąd dane pierwotnie pochodzą i jak zostały wytworzone.
- **Integralność danych** zapewnia, że dane są dokładne i niezmienione przez cały okres ich życia.
- **Augmentacja danych** rozszerza zbiór danych poprzez tworzenie zmodyfikowanych kopii istniejących rekordów.
- **Balansowanie danych** dostosowuje proporcje klas, aby model nie był stronniczy wobec klas większościowych.

*Rodowód kontra proweniencja myli ludzi. Proweniencja to pochodzenie, rodowód to pełna podróż obejmująca każdą zmianę po drodze.*

**Zapobiegaj wyciekom danych między zbiorami (1.2 i 1.3).** Grupuj rekordy według incydentu przed podziałem na zbiór treningowy, walidacyjny i testowy. W tym porównaniu stosuj augmentację danych i równoważenie klas tylko w zbiorze treningowym. Zachowaj realistyczne częstości klas w ocenie końcowej. Jeśli dwie wersje jednego zgłoszenia trafią do różnych zbiorów, powtórz grupowanie i ocenę.

## Typy danych

Dane występują w trzech formach, a forma określa sposób ich przechowywania i przetwarzania.

| Typ | Struktura | Przykład |
|------|-----------|---------|
| **Ustrukturyzowane** | Sztywny schemat wierszy i kolumn | Tabela relacyjnej bazy danych |
| **Półustrukturyzowane** | Znaczniki lub klucze, ale brak stałego schematu | JSON, XML lub pliki dzienników |
| **Nieustrukturyzowane** | Brak predefiniowanego modelu | Wolny tekst, obrazy, dźwięk lub wideo |

## Ugruntowanie za pomocą RAG

Aby wyniki były dokładne i aktualne, ugruntowujesz model w zaufanej wiedzy zewnętrznej, zamiast polegać wyłącznie na tym, co zapamiętał podczas treningu.

- **Generowanie wspomagane wyszukiwaniem (RAG)** pobiera odpowiednie dokumenty w czasie zapytania i podaje je modelowi, aby jego odpowiedź była oparta na zaufanych źródłach.
- **Osadzenia (embeddings)** to numeryczne reprezentacje wektorowe danych, które oddają znaczenie, dzięki czemu podobne elementy leżą blisko siebie w przestrzeni wektorowej.
- **Przechowywanie wektorów** to baza danych osadzeń, która obsługuje szybkie wyszukiwanie podobieństwa, aby znaleźć najbardziej odpowiednie treści dla zapytania.
- **Znakowanie wodne (watermarking)** osadza ukryty, wykrywalny znacznik, aby zidentyfikować treści generowane przez AI lub oznaczyć model.

**O czym świadczy brak znaku wodnego (1.2)?** Detektor nie znajduje znaku w skompresowanej kopii filmu szkoleniowego. Zapisz „nie wykryto znaku” i poproś o oryginał oraz zapis pochodzenia. Generator spoza systemu znakowania lub przeoczenie znaku dałyby taki sam wynik. [Wytyczne NIST dotyczące podpisanych zapisów pochodzenia](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) opisuje wpływ edycji na wykrywanie.

*RAG ogranicza halucynacje, dając modelowi fakty do cytowania, ale pobrane dokumenty stają się nową powierzchnią ataku. Zatrute dokumenty źródłowe trafiają prosto do odpowiedzi.*

### Sprawdź, co potwierdza podpisany zapis pochodzenia {#verify-signed-media-provenance}

Osoba sprawdzająca otrzymuje dwie kopie syntetycznego filmu szkoleniowego. Dla kopii A walidator potwierdza, że podpisany zapis pochodzenia dotyczy pliku, a podpisujący jest na liście zatwierdzonych wydawców. Zapis opisuje zainscenizowaną scenę. Kopię B skompresowano i przesłano osobno. Zapis jej pochodzenia jest niedostępny.

Dla A zapisz zweryfikowane powiązanie, zatwierdzonego podpisującego i opis inscenizacji z rejestru. Pochodzenie B pozostaw niezweryfikowane i poproś o oryginał lub udokumentowane powiązanie z zatwierdzoną wersją. Wymagaj niezależnych dowodów, zanim uznasz którykolwiek film za dowód rzeczywistego zdarzenia. [Wytyczne NIST dotyczące podpisanych zapisów pochodzenia](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## Bezpieczny cykl życia AI

Bezpieczeństwo nie jest krokiem, który dokładasz na końcu. Wbudowujesz je w każdy etap cyklu życia rozwoju modelu, od pierwszego pytania biznesowego po bieżącą konserwację.

| Etap | Co się dzieje | Fokus bezpieczeństwa |
|-------|--------------|----------------|
| **Przypadek użycia biznesowego** | Zdefiniuj problem i potwierdź, że odpowiada rzeczywistym potrzebom | Dostosuj projekt do celów firmy przed wydatkami |
| **Zbieranie danych** | Zbierz dane, z których model będzie się uczył | Weryfikuj wiarygodność i autentyczność każdego źródła |
| **Przygotowanie danych** | Oczyść, oznacz, zbalansuj i przekształć dane | Chroń integralność i wcześnie usuwaj wrażliwe pola |
| **Opracowanie lub wybór modelu** | Zbuduj model lub wybierz model | Sprawdź modele i biblioteki innych firm pod kątem ryzyka łańcucha dostaw |
| **Ocena modelu** | Zmierz dokładność, stronniczość i odporność | Testuj na danych przeciwstawnych, nie tylko na czystych danych |
| **Wdrożenie** | Udostępnij model w produkcji | Zastosuj kontrolę dostępu, zabezpieczenia i szyfrowanie |
| **Walidacja** | Potwierdź, że wdrożony model działa zgodnie z zamierzeniem | Sprawdź, czy uogólnia i spełnia wymagania w produkcji |
| **Monitorowanie i konserwacja** | Obserwuj działający model w czasie | Wykrywaj dryf, nadużycia, skoki kosztów i spadek dokładności |
| **Informacja zwrotna i iteracja** | Przekazuj wyniki z rzeczywistości do ulepszeń | Chroń pętlę informacji zwrotnej przed zatruciem i przekrzywieniem |

*Egzamin formułuje wiele pytań jako „na którym etapie należy zastosować tę kontrolę?". Przypisuj każdą kontrolę do jej etapu cyklu życia, zamiast uczyć się kontroli w izolacji.*

Przy wyborze źródeł danych najważniejsze są dwie cechy:

- **Wiarygodność** oznacza, że źródło jest niezawodne i wolne od złośliwych lub niskiej jakości rekordów.
- **Autentyczność** oznacza, że dane są prawdziwe i nie zostały sfałszowane ani zmienione w tranzycie.

## Projektowanie AI skoncentrowane na człowieku

Odpowiedzialna AI utrzymuje ludzi w kontroli nad decyzjami o istotnych skutkach. Cele wymieniają trzy poziomy udziału człowieka.

- **Człowiek w pętli (human-in-the-loop)** umieszcza osobę w ścieżce decyzyjnej, aby sprawdziła lub zatwierdziła konkretne wyniki AI, zanim wejdą w życie.
- **Nadzór człowieka** to szerszy, bieżący nadzór nad ogólnym zachowaniem i wynikami systemu.
- **Walidacja przez człowieka** polega na tym, że osoba potwierdza poprawność wyniku modelu, zanim zostanie mu zaufane lub na nim zadziała.

*Używaj człowieka w pętli, gdy pojedyncza decyzja wymaga zatwierdzenia, a nadzoru człowieka, gdy zarządzasz systemem jako całością. Rozróżnienie pojawia się zarówno w tej dziedzinie, jak i w dziedzinie 4.*

## Interpretuj wyniki AI bez pochopnych wniosków

Pojęcia zachodzą na siebie i nie tworzą ścisłej hierarchii. Uczenie statystyczne obejmuje wiele metod, często również uczenie maszynowe. Generatywna AI opisuje rodzinę zadań. Transformery i GAN to architektury. System generatywny może też używać innych architektur.

LLM tworzy prawdopodobną kontynuację na podstawie wejścia i wyuczonych parametrów. Płynność nie dowodzi poprawnego rozumowania, aktualności faktów ani dostępu do uprawnionego źródła. Przed użyciem oceń odpowiedź względem zadania, dowodów i skutków. Prompt lub rola zmienia instrukcje bez egzekwowania uprawnień czy poufności.

RAG dodaje pobrane materiały do kontekstu bez gwarancji poprawności faktów i cytowań. Sprawdź właściciela, aktualność, uprawnienia i jakość wyszukiwania. Traktuj tekst jako niezaufany ze względu na możliwe złośliwe polecenia lub zmanipulowane twierdzenia. Sprawdzaj uprawnienia podczas pobierania i wymagaj wskazania konkretnych fragmentów, gdy liczą się dowody.

Walidacja na odłożonych danych sprawdza uogólnianie przed wydaniem. W produkcji monitoruj zgodność ustawień z zatwierdzonym modelem, zmiany zachowania oraz możliwość uzyskania niebezpiecznych odpowiedzi przez użytkowników. Zapisz podział danych, warunki i próg akceptacji, aby określić zakres wyniku.

## Uwagi o deepfake’ach i formatach strukturalnych (cele 1.1 i 1.2)

Generatywne sieci przeciwstawne (GAN) tworzą syntetyczne media i deepfake’i. Modele dyfuzyjne i inne modele generatywne także tworzą lub zmieniają media. Rodzina modelu dostarcza kontekstu bez potwierdzania autentyczności obrazu, głosu czy filmu.

JSON i XML obsługują schematy i walidację bez wymogu jednego uniwersalnego schematu. JSON Schema i XML Schema narzucają strukturę, typy i ograniczenia dla aplikacji. Sprawdzaj zgodność ze schematem odbiorcy i zachowaj błędne lub nieoczekiwane dane do bezpiecznej analizy.

## Sprawdź wersję pobranego źródła (1.2)

W [ćwiczeniu wdrożeniowym offline (po angielsku)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab) porównaj żądanie `public-guide` z wykazem zatwierdzonych dokumentów. Odpowiedź wydaje się wiarygodna. Wejście modelu zawiera wersję r2 poradnika pomocy, a zasady wymagają wersji r3.

Zapisz żądanie, identyfikator dokumentu oraz wersję zaobserwowaną i zatwierdzoną. Poproś osobę odpowiedzialną za pobieranie treści o potwierdzenie wersji przekazanej do modelu. Identyfikator wskazuje dokument, a numer wersji wskazuje jego konkretną kopię. W ponownym teście oczekuj `support-guide` w wersji r3 oraz odpowiedzi uzyskanej zatwierdzoną ścieżką.

## Następne kroki

Gdy podstawy są gotowe, przejdź do [Zabezpieczanie systemów AI](/secai-plus/securing-ai-systems/), aby bronić modeli przed atakami przeciwstawnymi, a następnie do [Bezpieczeństwo wspomagane przez AI (po angielsku)](https://simeononsecurity.com/secai-plus/ai-assisted-security/), aby wykorzystać AI do obrony. Wróć do [kursu CompTIA SecAI+ (po angielsku)](https://simeononsecurity.com/secai-plus-start/) i przejrzyj [wskazówki dotyczące zdania egzaminów CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/).
