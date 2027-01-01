---
title: "CompTIA SecAI+ CY0-001: Zabezpieczanie systemów AI: weryfikacja dostępu i danych"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Sprawdź dozwolone pobieranie i porównaj zamaskowany widok z danymi wysyłanymi do modelu."
genre: ["Kurs CompTIA SecAI+", "Zabezpieczanie systemów AI", "Przeciwstawne uczenie maszynowe", "Bezpieczeństwo LLM", "Zagrożenia AI", "MITRE ATLAS", "OWASP", "Bezpieczeństwo AI", "CY0-001", "Cyberbezpieczeństwo"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "wstrzykiwanie promptów", "jailbreak", "zatruwanie modelu", "zatruwanie danych", "atak backdoor", "atak trojański", "inwersja modelu", "kradzież modelu", "wnioskowanie o członkostwie", "przekrzywianie modelu", "atak przez uczenie transferowe", "atak na integralność wyników", "niebezpieczna obsługa wyników", "nadmierna autonomia", "nadmierne zaufanie", "zabezpieczenia modelu", "firewall promptów", "łańcuch dostaw AI", "zasada najmniejszych uprawnień"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "Ilustracja bezpiecznego systemu AI z warstwami ochrony wokół modelu AI, z elementami wizualnymi takimi jak szyfrowanie, kontrola dostępu i systemy monitorowania, na ciemnym tle."
coverCaption: "Broń systemów AI przed atakami przeciwstawnymi na egzaminie CY0-001"
---

[Kliknij tutaj, aby wrócić do strony kursu CompTIA SecAI+ (po angielsku)](https://simeononsecurity.com/secai-plus-start/)

**Zabezpieczanie systemów AI** to **40%** egzaminu **CompTIA SecAI+ (CY0-001)**, co czyni je zdecydowanie najważniejszą dziedziną. Ta dziedzina obejmuje modelowanie zagrożeń, kontrolę i monitorowanie systemów AI, a następnie badanie ataków i wybór kontroli kompensujących. *Poświęć większość czasu na naukę tutaj. Powiąż zagrożenia z kilkoma zabezpieczeniami i ustal, jakie dowody będą potrzebne podczas ponownego testu.*

Systemy AI powiększają powierzchnię ataku. Model, dane treningowe, prompty, wyniki, agenci działający na tych wynikach i łańcuch dostaw, który dostarczył model, to cele. Bronisz każdej warstwy kontrolami zbudowanymi dla AI, nie tylko znanymi Ci kontrolami sieciowymi. Ta dziedzina ma sześć celów, a większość pytań egzaminacyjnych to scenariusze, w których musisz wybrać właściwą kontrolę lub nazwać widoczny atak.

## Zasoby do modelowania zagrożeń AI

Nie wymyślasz ryzyka AI od zera. Mapujesz swoje zabezpieczenia na publikowane frameworki i repozytoria, aby systematycznie obejmować znane zagrożenia.

| Zasób | Co zapewnia |
|----------|------------------|
| **OWASP LLM Top 10** | Najważniejsze ryzyka bezpieczeństwa aplikacji LLM, takie jak wstrzykiwanie promptów i niebezpieczna obsługa wyników |
| **OWASP ML Security Top 10** | Najważniejsze ryzyka dla systemów uczenia maszynowego, takie jak zatruwanie danych i kradzież modelu |
| **MITRE ATLAS** | Rzeczywiste taktyki i techniki przeciwników stosowane wobec systemów AI |
| **MIT AI Risk Repository** | Duży, przeszukiwalny katalog udokumentowanych ryzyk i szkód związanych z AI |
| **CVE AI Working Group** | Wysiłek standaryzacji katalogowania podatności AI jako CVE |
| **Frameworki modelowania zagrożeń** | Strukturalne metody, takie jak STRIDE, stosowane do przepływów danych i komponentów AI |

*MITRE ATLAS odzwierciedla ATT&CK, ale dla AI, więc Twoje podejście oparte na taktykach i technikach przenosi się bezpośrednio. Sięgaj po ATLAS, gdy scenariusz pyta, jak rzeczywisty przeciwnik zaatakowałby model.*

Gdy modelujesz zagrożenia systemu AI, mapuj przepływy danych tak samo jak w przypadku każdej aplikacji. Zidentyfikuj granice zaufania wokół modelu, danych treningowych, interfejsu promptów, odbiorców wyników i działań agentów, a następnie zapytaj, co atakujący mógłby zrobić na każdej granicy.

**Wybierz źródło (2.1).** Asystent wsparcia cytuje fragment listy płac. Zacznij od ujawnienia poufnych informacji w [Zagrożenia w aplikacjach z modelami językowymi według OWASP](https://genai.owasp.org/llm-top-10/). Ustal, kto zezwolił na pobranie danych. Przy ocenie procesu treningowego skorzystaj z [Zagrożenia w systemach uczenia maszynowego według OWASP](https://owasp.org/www-project-machine-learning-security-top-10/). Zanotuj wersję, ponieważ OWASP oznacza ten projekt uczenia maszynowego jako roboczy.

## Kontrole modelu i bramy

Utwardzasz sam model, a następnie umieszczasz przed nim bramę, która sprawdza i ogranicza każde żądanie.

**Kontrole modelu** rządzą zachowaniem samego modelu:

- **Ocena modelu** testuje model na wzorcach i danych przeciwstawnych, aby potwierdzić, że zachowuje się bezpiecznie przed wdrożeniem i po nim.
- **Zabezpieczenia modelu (guardrails)** utrzymują dane wejściowe i wyjściowe w bezpiecznych granicach, blokując niedozwolone tematy, formaty lub działania.
- **Szablony promptów** oddzielają instrukcje od danych użytkownika dla jasności. Nie zapobiegają wpływowi niezaufanego tekstu na model. Egzekwuj wrażliwe działania zewnętrznymi kontrolami autoryzacji.

**Kontrole bramy** stoją przed modelem i kontrolują ruch:

| Kontrola | Co ogranicza |
|---------|----------------|
| **Firewall promptów** | Sprawdza i filtruje prompty, zanim dotrą do modelu |
| **Limit szybkości** | Ile żądań klient może wysłać w oknie czasu |
| **Limit tokenów** | Liczba tokenów dozwolonych na żądanie lub odpowiedź |
| **Kwota wejściowa** | Rozmiar i ilość danych, które klient może przesłać |
| **Limit modalności** | Które typy danych wejściowych, takie jak tekst, obraz lub dźwięk, są akceptowane |
| **Kontrola dostępu do punktu końcowego** | Którzy klienci mogą w ogóle dotrzeć do punktu końcowego usługi AI |

Po wdrożeniu zabezpieczeń musisz udowodnić, że działają. **Testowanie i walidacja zabezpieczeń** celowo sonduje model złośliwymi promptami i przypadkami brzegowymi, aby potwierdzić, że zabezpieczenia blokują to, co powinny, i przepuszczają legalne użycie.

*Zabezpieczenie, którego nigdy nie testowałeś, to zabezpieczenie, któremu nie możesz ufać. Przeprowadź testy red team własnego firewalla promptów, zanim zrobi to atakujący.*

### Sprawdź limity bramy (2.2)

Asystent przyjmuje **do dwóch plików tekstowych na żądanie**, każdy do 1 MiB. Brama dopuszcza dziesięć żądań na minutę od każdego nadawcy. Testuj każdą regułę oddzielnie na plikach syntetycznych w nowym oknie czasowym.

| Przykładowe żądanie | Oczekiwany wynik |
|---|---|
| **Dwa krótkie pliki tekstowe** | Przechodzi kontrolę |
| **Trzy krótkie pliki tekstowe** | Odrzucenie ze względu na liczbę |
| **Plik tekstowy 2 MiB** | Odrzucenie ze względu na rozmiar |
| **Mały obraz** | Odrzucenie ze względu na modalność |
| **Jedenaste poprawne żądanie w ciągu minuty** | Odrzucenie ze względu na częstotliwość |

Przy każdym odrzuceniu sprawdź **decyzję bramy** i liczbę wywołań modelu. Oczekuj zera wywołań. Odmowa wygenerowana przez model nadal zużywa moc obliczeniową.

## Kontrola dostępu dla AI

Ograniczasz, kto i co może dotrzeć do każdej części systemu. Cel wymienia cztery odrębne powierzchnie, a każda potrzebuje własnej polityki.

- **Dostęp do modelu** ogranicza, kto może odpytywać, dostrajać, eksportować lub pobierać model.
- **Dostęp do danych** ogranicza, kto może czytać lub zmieniać dane treningowe i dane, które model pobiera w czasie działania.
- **Dostęp agenta** ogranicza, jakie działania może wykonywać autonomiczny agent i do jakich systemów może dotrzeć.
- **Dostęp sieciowy/API** uwierzytelnia i autoryzuje każde wywołanie interfejsu aplikacji AI oraz segmentuje sieć wokół niego.

*Stosuj zasadę najmniejszych uprawnień do wszystkich czterech powierzchni. Agent, który potrzebuje tylko czytać kalendarz, nigdy nie powinien mieć dostępu do zapisu w systemach produkcyjnych.*

## Kontrole bezpieczeństwa danych

Chronisz dane w trzech stanach i ograniczasz ilość wrażliwych danych, które model w ogóle widzi.

| Stan | Kontrola |
|-------|---------|
| **W tranzycie** | Szyfrowanie podczas przesyłania danych przez sieć, takie jak TLS |
| **W spoczynku** | Szyfrowanie przechowywanych danych treningowych, osadzeń i dzienników |
| **W użyciu** | Szyfrowanie lub poufne przetwarzanie podczas przetwarzania danych w pamięci |

Zmniejszasz też ryzyko związane z samymi danymi, zanim dotrą do modelu:

- **Anonimizacja danych** ma na celu ograniczenie powiązań z osobą. Usunięcie samych bezpośrednich identyfikatorów nie eliminuje ryzyka ponownej identyfikacji. Oceń identyfikatory pośrednie i zamierzony kontekst udostępnienia. Zobacz [Wskazówki NIST dotyczące usuwania identyfikatorów](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Etykiety klasyfikacji danych** wskazują poziom wrażliwości. O tym, dokąd trafiają dane, decydują zasady i mechanizm ich egzekwowania w punkcie kontroli.
- **Redakcja danych** trwale usuwa wrażliwe treści z rekordu.
- **Maskowanie danych** ukrywa wrażliwe wartości znakami zastępczymi, zachowując format.
- **Minimalizacja danych** polega na zbieraniu i przechowywaniu tylko danych ściśle niezbędnych.

*Minimalizacja ogranicza ilość zbieranych, przechowywanych i przesyłanych danych. Oceń pozostałe pola łącznie pod kątem ryzyka dla prywatności.*

**Sprawdź identyfikatory pośrednie (2.4).** Zgłoszenie pomija nazwisko pracownika, lecz wymienia jedynego kierownika nocnej zmiany w małym oddziale. Współpracownik rozpoznaje autora. Usuń zmianę i oddział, jeśli potrzebujesz tylko kategorii błędu. Oceń pozostałe pola łącznie, zanim uznasz próbkę za anonimową.

**Sprawdź kierowanie danych według klasyfikacji (2.4).** Dwa syntetyczne pliki testowe mają poprawne etykiety, odpowiednio Public (publiczny) i Restricted (ograniczony dostęp). Zasady zezwalają na przesyłanie do zewnętrznego modelu wyłącznie plików Public, lecz dziennik audytu pokazuje, że oba pliki dotarły do modelu. Wstrzymaj przesyłanie tą trasą i sprawdź egzekwowanie zasad przed wnioskowaniem. Po ponownym teście oczekuj jednego wywołania modelu dla Public, zera dla Restricted i wpisu o odmowie na podstawie zasad.

### Sprawdź, co zamaskowany podgląd wysyła do modelu {#verify-masked-preview-payload}

Klasyfikator zgłoszeń potrzebuje tylko kategorii błędu. Ekran przeglądu maskuje adres e-mail, ale zapis żądania pokazuje, że do modelu trafia pierwotny adres syntetyczny. Kontrola widoku działa, lecz kontrola minimalizacji danych wychodzących zawodzi.

Wstrzymaj wydanie, aż wysyłane żądanie będzie zawierało wyłącznie zatwierdzoną kategorię. Użyj nowego syntetycznego zgłoszenia i sprawdź zserializowane żądanie oraz zapisane zdarzenie. Potwierdź, że klasyfikator otrzymuje kategorię i że adresu nie ma w żadnym z tych zapisów. [Wskazówki NIST dotyczące maskowania i usuwania powiązań z tożsamością](https://csrc.nist.gov/pubs/sp/800/188/final)

## Monitorowanie i audyt

Obserwujesz system stale, chronisz wytwarzane dowody i audytujesz jego jakość.

- **Monitorowanie promptów** sprawdza zarówno zapytanie wysyłane przez użytkownika, jak i odpowiedź zwracaną przez model, pod kątem nadużyć lub naruszeń polityki.
- **Monitorowanie dzienników** przegląda dzienniki systemowe i dostępu pod kątem anomalii i wzorców ataków.
- **Sanityzacja dzienników** usuwa wrażliwe dane, takie jak prompty lub sekrety, z dzienników przed przechowaniem.
- **Ochrona dzienników** zabezpiecza dzienniki przed manipulacją i nieautoryzowanym dostępem, aby stanowiły wiarygodny dowód.
- **Poziom pewności odpowiedzi** odzwierciedla, jak pewny jest model co do odpowiedzi, co pomaga wychwycić wyniki o niskiej pewności, które mogą być błędne.
- **Monitorowanie szybkości** obserwuje wolumen żądań na klienta, aby wykrywać nadużycia, scrapowanie i próby ataku typu denial-of-service.

**Monitorowanie kosztów AI** śledzi wydatki, aby atak lub wymknięty spod kontroli agent nie nabijał po cichu ogromnego rachunku. Śledzisz cztery czynniki kosztowe:

| Czynnik kosztowy | Co mierzysz |
|-------------|------------------|
| **Prompty** | Wolumen i rozmiar przychodzących zapytań |
| **Pamięć masowa** | Koszt przechowywania osadzeń, wektorów i dzienników |
| **Odpowiedź** | Tokeny generowane z powrotem do klientów |
| **Przetwarzanie** | Moc obliczeniowa zużywana podczas wnioskowania |

Audytujesz też model pod kątem jakości i zgodności:

- **Halucynacje** to pewne siebie, ale fałszywe wyniki, które oznaczasz i korygujesz.
- **Dokładność** mierzy, jak często wyniki są poprawne względem stanu faktycznego.
- **Audyt stronniczości i sprawiedliwości** przegląda wyniki pod kątem niesprawiedliwego lub dyskryminującego zachowania.
- **Audyt dostępu** przegląda, kto odpytywał model i do jakich danych dotarł.

*Monitorowanie kosztów to kontrola bezpieczeństwa, nie tylko finansowa. Nagły skok wydatków często jest pierwszym widocznym znakiem ataku denial-of-service na model lub wycieku klucza API.*

**Zbadaj skok kosztów (2.5 i 2.6).** Usługa obsługuje 100 żądań na godzinę przed wydaniem i po nim. Średnia odpowiedź rośnie z 200 do 800 tokenów. Łączna liczba rośnie czterokrotnie z 20 000 do 80 000 tokenów na godzinę przy stałej częstotliwości żądań. Zanim podejrzysz nadużycie, porównaj długości według wersji modelu i nadawcy.

**Sprawdź zapisane zdarzenie i uprawnienia do odczytu (2.5).** Dodaj unikatowy znacznik `TEST-PRIVATE-482` do zgłoszenia testowego w trybie offline. Zapis zdarzenia powinien zawierać identyfikator żądania, czas i decyzję wynikającą z zasad, bez znacznika. Sprawdź, czy zdarzenie widnieje w eksporcie uprawnionego audytora i czy zwykły użytkownik testowy otrzymuje odmowę dostępu do tego samego wpisu. Obecność znacznika wskazuje na błąd oczyszczania danych. Nieuprawniony odczyt oznacza błąd kontroli dostępu.

Jeśli odpowiedzi wydłużyły się po zmianie szablonu, **przetestuj limit tokenów odpowiedzi** na przykładach. Sprawdź, czy krótsze odpowiedzi zawierają wymagane dowody. Sam limit częstotliwości nie skraca odpowiedzi.

## Ataki przeciwstawne

To serce tej dziedziny. Musisz rozpoznać każdy atak i warstwę, którą atakuje. Grupuj je według tego, co atakujący próbuje osiągnąć.

**Ataki na model i jego trening:**

| Atak | Co robi atakujący |
|--------|------------------------|
| **Zatruwanie danych** | Zniekształca dane treningowe, aby wpłynąć na model lub go sabotować |
| **Zatruwanie modelu** | Manipuluje parametrami modelu lub procesem trenowania, aby zepsuć zachowanie |
| **Atak backdoor** | Ukrywa wyzwalacz, który powoduje, że model zachowuje się tak, jak wybierze atakujący |
| **Atak trojański** | Osadza złośliwe zachowanie w pozornie normalnym modelu |
| **Atak przez uczenie transferowe** | Zmienia lub wykorzystuje wstępnie wytrenowany model, aby dalsze dostrajanie mogło odziedziczyć szkodliwe zachowanie. Testuj każdy pochodny model. |
| **Przekrzywianie modelu** | Powoli przesuwa zachowanie modelu w czasie, podając mu stronnicze dane zwrotne |
| **Atak na łańcuch dostaw AI** | Narusza modele, zbiory danych lub biblioteki innych firm, zanim ich użyjesz |

**Ataki przez prompty i dane wejściowe:**

| Atak | Co robi atakujący |
|--------|------------------------|
| **Wstrzykiwanie promptów** | Tworzy dane wejściowe, które nadpisują zamierzone instrukcje modelu |
| **Jailbreak** | Omija zabezpieczenia, aby uzyskać zabroniony wynik |
| **Manipulacja danymi wejściowymi** | Zaburza dane wejściowe na tyle, by wymusić błędną klasyfikację |
| **Wprowadzanie stronniczości** | Kieruje model ku przekrzywionym lub niesprawiedliwym wynikom |
| **Obchodzenie zabezpieczeń AI** | Znajduje sformułowanie lub kodowanie, które omija filtry bezpieczeństwa |
| **Manipulowanie integracjami aplikacji** | Wykorzystuje podłączone narzędzia i wtyczki modelu do działań w innych systemach |

**Ataki, które kradną model lub go psują:**

| Atak | Co robi atakujący |
|--------|------------------------|
| **Inwersja modelu** | Odtwarza wrażliwe dane treningowe z wyników modelu |
| **Kradzież modelu** | Wyodrębnia lub klonuje zastrzeżony model poprzez powtarzane zapytania |
| **Wnioskowanie o członkostwie** | Ustala, czy konkretny rekord znajdował się w danych treningowych |
| **Atak na integralność wyników** | Manipuluje wynikiem modelu w tranzycie, aby odbiorcy działali na sfałszowanych wynikach |
| **Denial-of-service na model (DoS)** | Zalewa model kosztownymi żądaniami, aby wyczerpać moc obliczeniową i budżet |
| **Ujawnienie informacji wrażliwych** | Nakłania model do ujawnienia sekretów, danych osobowych lub promptów systemowych |

Inwersja modelu szuka informacji o przykładach treningowych lub ich cechach. Wnioskowanie o członkostwie sprawdza, czy rekord był w zbiorze treningowym. Szyfrowanie chroni dane w tranzycie i w spoczynku, ale nie zatrzymuje wnioskowania z autoryzowanych wyników modelu. Ogranicz zapytania, mierz wyciek i rozważ metody trenowania chroniące prywatność, takie jak prywatność różnicowa.

## Ryzyka warstwy aplikacji

Aplikacja i agenci wokół modelu dodają własne ryzyka, zaczerpnięte z OWASP LLM Top 10.

- **Niebezpieczna obsługa wyników** ufa wynikowi modelu bez walidacji, umożliwiając ataki w dół łańcucha, takie jak cross-site scripting lub wstrzykiwanie poleceń.
- **Niebezpieczny projekt wtyczek** wystawia wtyczki modelu ze słabą walidacją danych wejściowych lub nadmiernymi uprawnieniami.
- **Nadmierna autonomia** przyznaje agentowi więcej autonomii, uprawnień lub dostępu do narzędzi, niż wymaga jego zadanie.
- **Nadmierne zaufanie** występuje, gdy ludzie ufają wynikom AI bez weryfikacji i działają na halucynacjach lub błędach.

*Traktuj każdy wynik modelu jako niezaufane dane wejściowe dla następnego systemu. Ten jeden nawyk zamyka dużą część podatności aplikacji LLM, w tym niebezpieczną obsługę wyników i nadużycie integracji.*

## Kontrole kompensujące

Analizując dowody ataku, wybierasz kontrole kompensujące, które bezpośrednio przeciwdziałają temu, co zaobserwowałeś. Dopasuj kontrolę do ataku.

| Kontrola | Ataki, którym przeciwdziała |
|---------|---------------------|
| **Firewall promptów** | Wstrzykiwanie promptów, jailbreak, obchodzenie zabezpieczeń |
| **Zabezpieczenia modelu** | Jailbreak, ujawnianie informacji wrażliwych, stronnicze wyniki |
| **Szablony promptów** | Poprawiają strukturę danych wejściowych, ale nie egzekwują ochrony przed wstrzykiwaniem promptów |
| **Kontrole dostępu** | Kradzież modelu, nieautoryzowany dostęp do danych, nadużycie agenta |
| **Zasada najmniejszych uprawnień** | Nadmierna autonomia, manipulowanie integracjami aplikacji |
| **Kontrole integralności danych** | Zatruwanie danych, przekrzywianie modelu, manipulacja łańcuchem dostaw |
| **Szyfrowanie** | Podsłuch lub manipulacja w tranzycie oraz ekspozycja przechowywanych danych. Nie zapobiega wnioskowaniu z autoryzowanych wyników. |
| **Ograniczanie szybkości** | Denial-of-service na model, kradzież modelu, wnioskowanie o członkostwie |

*Na podstawie dowodów wybierz zabezpieczenie, sprawdź jego skuteczność i zapisz, jakie ryzyko pozostaje.*

**Sprawdź liczbę żądań i dostępny czas przetwarzania (2.6).** Usługa dopuszcza dziesięć żądań na minutę. Procesy robocze mają w tym czasie łącznie 240 sekund na przetwarzanie. Każde z ośmiu przyjętych zadań wymaga 35 sekund pracy jednego procesu, co daje łącznie 280 sekund. Liczba żądań mieści się w limicie, lecz brakuje 40 sekund pracy procesów. Ogranicz nakład pracy na żądanie i wykonaj reprezentatywne krótkie oraz długie żądania. Porównaj czas oczekiwania w kolejce z celem usługi i sprawdź, czy zatwierdzone odpowiedzi nadal zawierają wymagane informacje.

## Cele egzaminu dotyczące danych w użyciu i priorytetów ryzyka modelu

Chroń dane podczas przetwarzania, przechowywania i przesyłania. Poufne przetwarzanie i bezpieczne enklawy chronią wybrane obciążenia zależnie od platformy i wdrożenia. Zachowaj kontrolę dostępu, zarządzanie kluczami, bezpieczną obsługę wejścia i weryfikację operatora. Opisz dane wejściowe, miejsce przetwarzania, kontrolę nad kluczami i przechowywanie wyników oraz dzienników.

Ustal priorytety według zasobu, dostępnego interfejsu, wrażliwości danych, łatwości wykorzystania, skutków biznesowych i istniejących zabezpieczeń. Ocena CVE pomaga ocenić podatny komponent. Sama nie określa ryzyka ścieżki wstrzyknięcia poleceń, zachowania modelu ani późniejszych szkód biznesowych. Zapisz dowody i niepewność każdej oceny i ponownie sprawdź konkretną ścieżkę po naprawie. Porównaj z [mapą celów CY0-001 (po angielsku)](https://simeononsecurity.com/secai-plus-start/) i publiczną dokumentacją bezpieczeństwa platformy.

## Granice zabezpieczeń i jakość dowodów

Zabezpieczenia ograniczają ryzyko bez gwarancji bezpieczeństwa. Filtry i mechanizmy ochronne pomijają czasem ataki pośrednie, wielojęzyczne, zakodowane lub wieloetapowe. Łącz je z minimalnymi uprawnieniami narzędzi, walidacją wyjścia, zatwierdzaniem ważnych działań i testami opartymi na rzeczywistych przepływach danych. Udany test dotyczy tylko danego przypadku i konfiguracji.

Ocena pewności pomaga tylko po kalibracji dla zadania i sprawdzeniu względem znanych wyników. Wysoka wartość nie gwarantuje poprawności. Wiele modeli generatywnych nie podaje wiarygodnego prawdopodobieństwa zgodności z faktami. Przy poważnych skutkach błędu wymagaj niezależnych dowodów lub kontroli człowieka.

Zwykłe wnioskowanie nie oznacza szyfrowania podczas użycia. Przy odpowiednim sprzęcie, obciążeniu, atestacji i wydawaniu kluczy poufne przetwarzanie chroni wybrane procesy przed niektórymi operatorami. Zapisz granicę zaufania i pozostałe narażenie. Przed potwierdzeniem usunięcia sprawdź maskowanie w replikach, pamięciach podręcznych, dziennikach, kopiach zapasowych i zbiorach pochodnych.

## Zbadaj wynik wyszukiwania między zespołami

Asystent cytuje chroniony dokument płacowy w odpowiedzi użytkownikowi pomocy technicznej. *Gdzie zapadła pierwsza błędna decyzja o dostępie?*

| Cel | Kontrola | Oczekiwana decyzja |
|---|---|---|
| **2.1 Model zagrożeń** | Prześledź żądanie przez bramę, wyszukiwarkę, model i pamięć podręczną odpowiedzi. | Oznacz zmiany tożsamości lub uprawnień dokumentu. |
| **2.2 Kontrole systemowe** | Porównaj nową i zapisaną odpowiedź na syntetycznych danych. | Pamięć podręczna musi respektować uprawnienia bieżącego nadawcy. |
| **2.3 Dostęp** | Porównaj wyniki kontrolera płac i użytkownika pomocy. | Tylko kontroler otrzymuje chroniony fragment. |
| **2.4 Obsługa danych** | Sprawdź tekst przekazany modelowi. | Usuń niedozwolone fragmenty przed wnioskowaniem nawet przy późniejszym filtrowaniu. |
| **2.5 Monitorowanie** | Powiąż ID żądania, rolę, ID dokumentu, decyzję i stan pamięci podręcznej. | Umożliw odtworzenie decyzji bez treści płacowych w dziennikach. |
| **2.6 Reakcja** | Ustal, czy źródłem jest wyszukiwarka czy wspólna pamięć podręczna. | Odizoluj ścieżkę, popraw filtrowanie lub izolację pamięci i po cofnięciu uprawnień powtórz oba testy. |

**Ostrożnie oceń ponowny test.** Po odebraniu kontrolerowi roli płacowej oczekuj odmowy dla obu użytkowników. Użyj innego uprawnionego kontrolera jako kontroli dodatniej, aby odróżnić pełną awarię od udanej naprawy.

## Sprawdź dostęp przed wnioskowaniem modelu (2.3 / 2.4)

W [ćwiczeniu wdrożeniowym offline (po angielsku)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab) odpowiedź na `restricted-guide` ma status odroczonej. Rejestr wejścia pokazuje mimo to, że kontekst modelu zawiera dokument `review-guide` w wersji r4. Porównaj dostęp na wejściu modelu z widoczną odpowiedzią. Odroczenie ogranicza informacje wyświetlone użytkownikowi, a rejestr ujawnia wcześniejszy błąd.

Wymagaj pustego kontekstu dla żądania z ograniczonym dostępem. Sprawdź też, czy uprawniony recenzent otrzyma zatwierdzone źródło i uzyska dozwolony wynik. Wykonaj oba testy. Jeśli oba konteksty są puste, test dla uprawnionego dostępu kończy się niepowodzeniem.

### Odróżnij brak testu dozwolonego żądania od jego niepowodzenia {#compare-authorized-retrieval-controls}

W kopii `release-retested.json` pozostaw `restricted-guide` bez zmian i ustaw kontekst `reviewer-draft` na `{}`. W osobnej kopii usuń całe żądanie `reviewer-draft`. Uruchom narzędzie weryfikujące bez dostępu do sieci dla obu kopii.

Obie próby zwracają kod wyjścia `1`. Pierwszy raport wskazuje niezgodność kontekstu dozwolonego żądania. Drugi wskazuje brak wymaganego testu. Przywróć dozwolone żądanie z `review-guide` w wersji `r4`, sprawdź oczekiwaną akcję utworzenia szkicu i potwierdź pusty kontekst ograniczonego żądania.

## Następne kroki

Gdy systemy AI są obronione, przejdź do [Bezpieczeństwo wspomagane przez AI (po angielsku)](https://simeononsecurity.com/secai-plus/ai-assisted-security/), aby zamienić AI w narzędzie obronne, a następnie do [Zarządzanie AI, ryzyko i zgodność (po angielsku)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/), aby zarządzać nią odpowiedzialnie. Przejrzyj podstawy w [Podstawowe pojęcia AI](/secai-plus/basic-ai-concepts/) i wróć do [kursu CompTIA SecAI+ (po angielsku)](https://simeononsecurity.com/secai-plus-start/).
