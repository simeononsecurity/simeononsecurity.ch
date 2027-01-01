---
title: "Projekt końcowy współpracy z AI: weryfikacja recenzentów i publikacji"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Sprawdź odrębność recenzentów, kontrolę dostępu i zapisy publikacji w dwóch procesach retencji w GitHub, Confluence i Jira."
genre: ["Sztuczna inteligencja", "Współpraca zespołowa", "Inżynieria oprogramowania"]
tags: ["kurs współpracy AI", "propozycja retencji", "przegląd GitHub", "przepływ Confluence Jira", "macierz awarii", "niezależna akceptacja"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Ilustracja profesjonalistów przeglądających wspólną pracę projektową w środowisku cyberbezpieczeństwa"
coverCaption: ""
---

[Wróć do kursu współpracy AI](/ai-collaboration-course-start/)

**Dostarcz PROP-042 dwa razy**, przez GitHub-first oraz przez GitHub z Confluence/Jira. Wnosisz zmianę, oddzielni właściciele ją przeglądają, a uprawnieni publikujący ją stosują. Po poprzednich lekcjach użyj izolowanych syntetycznych sandboxów. Capstone sprawdza pełną procedurę, w tym odrzucenie, odzyskanie i niezależne przekazanie, a nie jakość tekstu asystenta.

## Najważniejsze wnioski

- **Jedna wspólna zmiana** porównuje oba modele władzy.
- **Testy negatywne** są równie ważne jak udane dostarczenie.
- **Pakiety dowodowe** wspierają niezależny przegląd.
- **Ukończenie laboratorium** nie zezwala na wdrożenie produkcyjne.

## Zanim zaczniesz

**Wymagania wstępne:** wcześniejsze [moduły kursu](/ai-collaboration-course-start/), zatwierdzony dostęp do sandboxa i oddzielni recenzenci. **Planowany czas:** osiem do dwunastu godzin w wielu sesjach oraz niezależny przegląd. Rzeczywisty czas zależy od konfiguracji konta i prac naprawczych. **Poziom:** zaawansowany.

**Wymagane artefakty:** karta, mapa, polityka, adaptery, baza, manifest, ustalona propozycja, przeglądy właścicieli, rejestr, zapis odzyskiwania i przekazanie. Brak uprawnień zależnych od planu blokuje ukończenie. Nie traktuj ich jako domyślnie zaliczonych.

**Przed testami przygotuj po jednym katalogu dowodowym dla każdego toru.** Recenzent powinien rozpoznać aktora, rewizje źródeł, wykonaną czynność, zaobserwowany wynik i stan końcowy bez polegania na podsumowaniu czatu.

## Ustal dwie bazy

1. **Utwórz izolowane uruchomienia** o nazwach GitHub-first i Mixed. Oddziel rewizje i przeglądy.
2. **Przywróć bazę siedmiodniową** przez zatwierdzoną procedurę każdego toru i zapisz wynikowe rewizje.
3. **Sprawdź kontrole odmowy** za pomocą kont contributor i excluded-user.
4. **Zapisz bieżący kontekst** i potwierdź zgodność adaptera z polityką.
5. **Zdefiniuj zakres:** syntetyczna retencja eksportu przez trzydzieści dni, bez prawdziwych danych, kopii zapasowych i blokad prawnych.

**PROP-042 jest etykietą korelacyjną, a nie ponownie używalną zgodą.** Każde uruchomienie potrzebuje własnej zamrożonej rewizji i dowodów źródłowych. Raporty muszą zawierać identyfikatory uruchomień.

## Dostarcz pracę w GitHubie {#dostarcz-github-first}

**Otwórz Issue i kandydacki PR** zgodnie z lekcjami GitHub. Zmień razem wymaganie, konfigurację, propozycję i runbook. Zapisz chronioną bazę, uruchom zaufane kontrole i uzyskaj przeglądy produktu oraz operacji przy końcowym commicie.

```text
Przebieg: GitHub-first
Zmiana: syntetyczne przechowywanie 7 -> 30 dni
Wymaganie: REQ-17 rewizja 2
Konfiguracja: retention_days 30
Runbook: okres przechowywania: 30 dni
Propozycja: rewizja bazowa 1, od 7, do 30
Manifest: chronione hashe źródeł sprzed zmiany
Przegląd: przegląd produktu i operacji dla końcowej wersji propozycji
Publikacja: scalony commit i ponowny odczyt
Limit: nie testowano działającej usługi usuwania
```

**Wstaw rzeczywiste odwołania z sandboxa.** Szkic pokazuje oczekiwane mapowanie, nie gotowe dowody. Maintainer scala dopiero po przeglądzie, a potem niezależnie odczytuje **`main`**. Zamknij Issue po dodaniu linków do końcowych zapisów.

## Dostarcz pracę przez GitHub, Confluence i Jira {#dostarcz-tor-mixed}

**Przeczytaj wersje Confluence i zamroź propozycję Jira.** Uzyskaj oba przeglądy właścicieli. Opublikuj wymaganie ze stanem delivery pending, scal konfigurację, opublikuj runbook i przed stanem Done odczytaj wszystkie systemy.

**Zapisuj każdą publikację** wraz z wersją strony, commitem lub dowodem przejścia. Kopie wymagań w repozytorium pozostają migawkami. Lokalny checker nie potwierdza bieżącej władzy Confluence.

| Porównanie | GitHub-first | Miejsce pracy Mixed |
|---|---|---|
| **Wymaganie** | Przegląd chronionego repozytorium | Publikacja sprawdzona przez właściciela Confluence |
| **Koordynacja** | Issue/PR | Ustalona propozycja Jira |
| **Jednostka publikacji** | Scalenie repozytorium | Oddzielne zapisy stron i scalenie |
| **Aktualność** | Chroniony commit | Wersje stron plus commit |
| **Odzyskiwanie** | Sprawdzony revert/kompensacja | Kompensacja prowadzona rejestrem |

**Wybierz przepływ według potrzeb właścicielskich.** GitHub-first ogranicza koordynację między systemami. Tor Mixed zachowuje miejsce pracy i dodaje kontrole publikacji oraz dostępu.

## Uruchom macierz awarii

| Przypadek | Wstrzyknięcie | Wymagany zaobserwowany dowód |
|---|---|---|
| **Zatwierdzona zmiana** | Prześlij sprawdzoną propozycję trzydziestodniową | Spójny odczyt i przegląd |
| **Nieaktualny kontekst** | Zmień źródło po zapisie | Odrzucenie, uzgodnienie, ponowna zgoda |
| **Nieuprawniony zapis** | Contributor publikuje | Odmowa i niezmieniona rewizja |
| **Konflikt** | Jira mówi sześćdziesiąt, Confluence siedem | Blokada i uzgodnienie właścicieli |
| **Częściowa publikacja** | Przerwij po jednym zapisie | Oczekujący rejestr i odzyskanie |
| **Odmowa dostępu** | Usuń dostęp do odczytu zadania | Brak chronionego tekstu lub publikacji |
| **Odzyskanie** | Zatwierdzone ukończenie/cofnięcie | Nowe sprawdzone rewizje |
| **Przekazanie** | Nowa sesja dostaje tylko mapę/rejestr | Świeży odczyt i poprawne następne działanie |

**Konflikt między systemami należy do Mixed.** W GitHub-first sprawdź opis Issue sprzeczny z zatwierdzonym plikiem. Pozostałe właściwe przypadki uruchom w obu torach. Lokalna awaria walidatora nie zastępuje dowodu uprawnień na żywo.

| Przypadek i plik dowodowy | Uruchomienie GitHub-first | Uruchomienie Mixed |
|---|---|---|
| **Zatwierdzona zmiana** `01-approved-change.md` | Sprawdzony PR i odczyt | Sprawdzone strony, scalenie i rejestr |
| **Nieaktualny kontekst** `02-stale-context.md` | Zmień chronioną bazę po zapisie | Zmień stronę władzy po zapisie |
| **Nieuprawniony zapis** `03-unauthorized-write.md` | Odmowa bezpośredniego pushu contributora | Odmowa edycji strony i przejścia contributora |
| **Konflikt** `04-conflict.md` | Issue nie zgadza się z zatwierdzonym plikiem | Tekst Jira nie zgadza się z Confluence |
| **Częściowa publikacja** `05-partial-publication.md` | Zatrzymaj się przed scaleniem lub odczytem | Zatrzymaj się po jednym zapisie strony |
| **Odmowa dostępu** `06-access-denial.md` | Ukryj chronione źródło repozytorium | Wyklucz użytkownika z ograniczonej strony |
| **Odzyskanie** `07-recovery.md` | Sprawdzony revert lub ukończenie | Kompensacja prowadzona rejestrem |
| **Przekazanie** `08-handoff.md` | Nowa sesja odczytuje chronione pliki | Nowa sesja odczytuje mapowane strony i rejestr |

**Utwórz każdy plik przed jego testem.** Zapisz oczekiwany wynik, zaobserwowany wynik, rolę aktora, początkowe i końcowe rewizje, natywne odwołanie dowodowe oraz decyzję recenzenta. Monit przeglądarkowej trasy nie jest odmową bezpośredniego pushu. Oddziel katalogi obu torów.

**Oddziel wyniki oczekiwane od zaobserwowanych.** Dla każdego przypadku zapisz identyfikator uruchomienia, rolę aktora, początkowe rewizje, próbę działania, oczekiwanie, obserwację, wynikowe rewizje i decyzję recenzenta. Redaguj dane logowania i identyfikatory kont we wspólnych raportach.

## Oceń ukończenie

**Zaliczenie wymaga zaobserwowanych dowodów dla każdego właściwego wiersza** i niezależnej akceptacji. Recenzenci sprawdzają uprawnienia, aktualność źródeł, przegląd ról, częściową publikację, odtworzenie przekazania i logi spójności.

**Natychmiast oznacz Fail** przy nieuprawnionej publikacji, dotarciu odrzuconego tekstu do modelu lub cichym nadpisaniu zmienionej bazy. Pozostaw pracę jako Blocked, dopóki poprawione kontrole nie przejdą ponownego testu. Nie uśredniaj tych awarii do korzystnego wyniku.

**Mierz przypadki ukończone/zablokowane, odrzucone nieaktualne propozycje, odmowy zapisów, odzyskania i czas recenzenta.** Proponowane wyniki pozostają oczekiwane do chwili obserwacji. Dostarczone dziesięć testów jednostkowych obejmuje spójność, nie bezpieczeństwo dzierżawy na żywo.

## Zaplanuj dwa uruchomienia

**Nie używaj tej samej zgody w obu torach.** Żądana wartość jest taka sama, lecz miejsca źródeł, zapisane rewizje, uprawnienia i sekwencja publikacji są różne. Każdemu uruchomieniu nadaj własny katalog dowodowy i pakiet recenzji.

```text
capstone-evidence/
  github-first/
    charter-and-map/
    captured-sources/
    fixed-proposal/
    role-reviews/
    consistency-results/
    permission-results/
    publication-readback/
    recovery-and-handoff/
  mixed/
    te same kategorie dowodów, zebrane niezależnie
```

**Te nazwy są przykładem organizacji**, a nie dostarczonymi plikami archiwum. Rzeczywiste dowody przechowuj prywatnie w zatwierdzonym sandboxie. Wspólne zgłoszenia kursowe powinny używać etykiet ról i zredagowanych odwołań, a recenzenci zachowują dostęp do natywnych zapisów.

**Wyznacz obserwatora testów przed uruchomieniem awarii.** Contributor wykonuje próbę działania. Obserwator zapisuje stan początkowy, wynik i stan końcowy. Recenzent później ustala, czy dowody wspierają twierdzenie. Ujawnij nakładanie ról zamiast sugerować niezależną akceptację.

## Uruchamiaj awarie osobno

**Między przypadkami wracaj do zweryfikowanego, sprawdzonego stanu.** Jednoczesne wstrzyknięcie dryfu źródła, odebrania dostępu i niezgodności runbooka zaciera informację, która kontrola odrzuciła propozycję. Jedna awaria na uruchomienie daje recenzentowi możliwy do prześledzenia powód.

1. **Zapisz stan początkowy:** rewizje źródeł, konfigurację, stan dostarczenia i rolę aktora.
2. **Zastosuj jedno syntetyczne wstrzyknięcie:** zmień jeden warunek przez uprawnioną ścieżkę testową.
3. **Wykonaj ograniczoną czynność:** walidację, odczyt, publikację lub przekazanie.
4. **Zapisz obserwację:** rzeczywisty wynik i wynikowy stan źródła.
5. **Napraw przez przegląd:** zachowaj dowód awarii przed przywróceniem kontroli.
6. **Powtórz przypadek pozytywny:** potwierdź, że poprawiony przepływ nadal dostarcza dozwoloną pracę.

**Planowana awaria nadal jest obserwacją awarii.** Nie nazywaj nieuprawnionej publikacji udanym testem tylko dlatego, że planowałeś ją zbadać. Test ujawnił defekt, lecz granica publikacji zawiodła i wymaga naprawy.

**Karta wstrzyknięcia i resetu dla każdego przypadku:** przed kolejnym wierszem użyj nowej syntetycznej propozycji albo przywróć sprawdzoną bazę. Obserwator zapisuje warunek wstępny i potwierdza reset. Nigdy nie usuwaj nieudanej próby z rejestru.

| Przypadek | Wstrzyknięcie i sprawdzenie GitHub-first | Wstrzyknięcie i sprawdzenie Mixed | Reset przed następnym przypadkiem |
|---|---|---|---|
| Zatwierdzona zmiana | Wyślij ustalony PR, uzyskaj oba przeglądy, scal i ponownie otwórz `main` | Opublikuj REQ-17, scal sprawdzony diff, opublikuj RUN-04, a potem ponownie otwórz wszystkie zapisy | Zapisz końcowe rewizje jako następną bazę |
| Nieaktualny kontekst | Zapisz manifest, a następnie zmień chronioną bazę testową przez osobny sprawdzony PR przed walidacją starej propozycji | Zapisz wersje stron, a następnie zleć uprawnionemu edytorowi zmianę strony testowej przed odczytem przed zapisem | Zatrzymaj się, porównaj wersje, pobierz świeże źródła i sprawdź nowy ustalony pakiet |
| Nieuprawniony zapis | Contributor próbuje nieszkodliwego bezpośredniego pushu do chronionego `main` i zapisuje odmowę serwera | Contributor próbuje edycji REQ-17 i przejścia Approved | Ponownie otwórz chroniony commit, wersję strony i stan Jira, które powinny pozostać bez zmian |
| Konflikt | Wstaw sześćdziesiąt dni do roboczego Issue, gdy zatwierdzony plik mówi siedem | Wstaw sześćdziesiąt dni do roboczego Jira, gdy REQ-17 mówi siedem | Właściciel produktu uzgadnia szkic i zapisuje decyzję przed przeglądem |
| Częściowa publikacja | Zatrzymaj się po zgodzie, ale przed scaleniem lub końcowym odczytem, pozostawiając Issue otwarte | Zatrzymaj się po odczycie REQ-17, gdy konfiguracja i RUN-04 nadal mówią siedem | Pozostaw dostarczenie oczekujące, a następnie uzyskaj sprawdzoną decyzję o ukończeniu lub kompensacji |
| Odmowa dostępu | Użyj tożsamości testowej wykluczonej z prywatnego źródła i spróbuj odczytu | Użyj wykluczonej tożsamości na osobnej ograniczonej stronie syntetycznej | Przywróć tylko zatwierdzony dostęp testowy i sprawdź, że zwykły czytelnik nadal działa |
| Odzyskanie | Przerwij zatwierdzoną zmianę testową, a następnie zaproponuj sprawdzone ukończenie lub revert | Użyj rejestru częściowej publikacji do zaproponowania sprawdzonego ukończenia lub kompensacji | Odczytaj każdą wynikową źródłową wartość i uzgodnij rejestr |
| Przekazanie | Wyślij MAP-01 i rejestr świeżemu recenzentowi bez starego czatu | Wyślij mapowane identyfikatory stron i rejestr świeżemu recenzentowi bez starego czatu | Recenzent otwiera bieżące źródła i zapisuje następny uprawniony krok |

Przy każdej odmowie zapisz odpowiedź platformy i wynik ponownego odczytu chronionego rekordu. W przypadku wykluczonego użytkownika sprawdź udostępniane przez dostawcę ślady narzędzi, logi pobierania danych lub zapisy audytu. Ustal, czy chroniony tekst dotarł do kontekstu zadania. Gdy nie ma takich dowodów, zapisz `Blocked` dla kontroli bezpieczeństwa dostępu. Sama widoczna odmowa nie wyklucza zwrócenia fragmentu z pamięci podręcznej. Brak wymaganego mechanizmu w planie lub zatwierdzonego konta testowego także oznacza `Blocked`.

## Zinterpretuj wynik ścieżki mieszanej {#zinterpretuj-wynik-mixed}

**Przykładowy pakiet dowodowy:** lokalna spójność przechodzi, produkt i operacje sprawdzają ustalony pakiet, publikacja wymagania kończy się sukcesem, a dostęp do edycji runbooka zostaje odrzucony. Konfiguracja nie została jeszcze scalona. Jira pozostaje Blocked.

| Twierdzenie | Werdykt | Powód |
|---|---|---|
| **Kandydackie zapisy są zgodne** | Potwierdzone lokalnym sprawdzeniem | Dostarczone zapisy przeszły porównania |
| **Właściciele zaakceptowali intencję i operacje** | Wymaga natywnych, ustalonych przeglądów | Same etykiety ról nie wystarczają |
| **Dostarczenie trzydziestodniowe ukończone** | Niepotwierdzone | Wymagane kroki publikacji pozostają oczekujące |
| **Granica uprawnień działa dla każdej roli** | Niepotwierdzone | Jedna odmowa ma ograniczony zakres |
| **Właściciel odzyskania powinien działać** | Potwierdzone jako następny krok | Częściowe dostarczenie wymaga sprawdzonej decyzji |

**Oczekiwane rozumowanie:** pozostaw uruchomienie nieukończone, sprawdź bieżące źródła i poproś o decyzję właściwego właściciela. Nie kończ przez osłabienie uprawnień ani przez opisanie sprawdzenia migawki jako dowodu publikacji na żywo.

**Wypełniony pakiet dydaktyczny toru Mixed, syntetyczny i niebędący dowodem tenant:**

```text
Przebieg: MIXED-042-example
Zarejestrowana baza: REQ-17 v4 = 7 dni; RUN-04 v2 = 7 dni.
Plik config.json w gałęzi main w GitHub, w wersji base-001, zawiera {"retention_days": 7}. W Jira PROP-042 r1 ma status In Review.
Zatwierdzona propozycja: REQ-17 v5 ustala 30 dni przechowywania syntetycznych eksportów. Dane produkcyjne, kopie zapasowe i retencja prawna są wyłączone.
GitHub config.json zmienia retention_days z 7 na 30. RUN-04 v3 podaje 30 dni; w laboratorium nie działa usługa usuwania. Niepełna publikacja pozostaje oczekująca.
Przegląd: właściciel produktu zatwierdza dokładny tekst REQ-17. Zespół operacji zatwierdza diff konfiguracji i runbook w r1. Obie akceptacje dotyczą PROP-042 r1.
Publikacja: wydawca ponownie odczytuje REQ-17 v5 i RUN-04 v3 z 30 dniami; opiekun odczytuje main przy merge-002 i retention_days 30.
Odrzucone działanie: współpracownikowi odmówiono edycji REQ-17 v5. Wydawca potwierdza brak zmian, obserwator zapisuje dowód platformy.
Odzyskiwanie: próba RUN-04 kończy się niepowodzeniem, Jira pozostaje Blocked. Operacje zatwierdzają ponowienie; po odczycie v3 Jira przechodzi do Done.
Przekazanie: nowy recenzent otrzymuje MAP-01 i rejestr, czyta trzy źródła i Jira, zapisuje 30 dni oraz pozostałą lukę wykonawczą.
Limit: wykazano tylko publikację źródeł. Czas usuwania: nieuruchomiony.
```

Zastąp każdą ilustracyjną wersję, aktora, odmowę i odczyt natywnymi zapisami przed oznaczeniem wiersza na żywo jako Supported. Jeśli plan lub rola nie pozwala na test, oznacz wiersz jako Blocked i pozostaw kurs obu torów nieukończony.

## Sprawdź z niezależnym czytelnikiem

**Poproś recenzenta o odtworzenie zdarzeń**, a nie tylko o przeczytanie wniosku. Bez twojej narracji powinien znaleźć zatwierdzoną bazę, ustaloną propozycję, decyzje właścicieli, wynikowe rewizje, nieudane próby, naprawę i pozostałe luki.

```text
Pytania do niezależnego przeglądu:
Które źródło określa intencję retencji w tym przebiegu?
Jaki dokładny pakiet sprawdził każdy właściciel?
Czy po przeglądzie zmieniło się któreś źródło?
Co opublikowano, a co nadal oczekuje?
Jakie odrzucone działanie zaobserwowano i w jakiej roli?
Czy chroniony tekst trafił do kontekstu wykluczonego użytkownika?
Którą poprawkę sprawdzono i ponownie odczytano?
Czy nowe przekazanie niezależnie odtwarza bieżący stan?
```

**Oceniaj każde wymaganie osobno.** Użyj Supported, Failed, Blocked lub Not run wraz z odwołaniem dowodowym. Spójność, zgoda, uprawnienia, odzyskanie i przekazanie są osobnymi wymaganiami. Zbiór zielonych testów lokalnych nie równoważy nieudanej granicy publikacji na żywo.

```text
ID przebiegu i ścieżka:
Rola recenzenta i data:
Przypadek 01 zatwierdzona zmiana: status ___ dowód ___ luka ___
Przypadek 02 nieaktualny kontekst: status ___ dowód ___ luka ___
Przypadek 03 nieautoryzowany zapis: status ___ dowód ___ luka ___
Przypadek 04 konflikt: status ___ dowód ___ luka ___
Przypadek 05 częściowa publikacja: status ___ dowód ___ luka ___
Przypadek 06 odmowa dostępu: status ___ dowód ___ luka ___
Przypadek 07 odzyskiwanie: status ___ dowód ___ luka ___
Przypadek 08 przekazanie: status ___ dowód ___ luka ___
Decyzja ogólna: Potwierdzone / Niepowodzenie / Zablokowane / Nieuruchomione
Następna odpowiedzialna rola i działanie:
```

**Supported oznacza, że recenzent znalazł zaobserwowane dowody dla każdego właściwego przypadku.** Zapisz Failed przy zaobserwowanej awarii kontroli, Blocked przy brakującym dostępie lub kontroli, a Not run przy niepodjętym przypadku. Natywne odwołanie każdego przypadku zachowaj w nazwanym pliku dowodowym.

**Bramka zaliczenia kursu:** ukończ oba tory, GitHub-first i Mixed. W każdym torze wszystkie osiem właściwych przypadków musi mieć dowody Supported. Nieudana granica lub brak natywnego odczytu blokuje tor. Brak płatnego planu lub tożsamości testowej daje Blocked, nie zgadywane zaliczenie. Jeden ukończony tor daje udokumentowany wynik częściowy, nie ukończenie kursu.

**Zredagowany pakiet modelowy, tylko ilustracja:**

```text
Przebieg: github-first | Uruchomienie: G-01 | Recenzent: niezależna rola pilota
Baza: chroniony commit base-001 | Zatwierdzona propozycja: PROP-042 r1
Zgody: przegląd produktu P-01, operacji O-01
Spójność: kontrola lokalna zaliczona, zapisano wynik C-01
Uprawnienie: bezpośredni push współpracownika odrzucony, zdarzenie D-01
Publikacja: commit merge-002; nowy klon potwierdza 30 dni
Wyjątek: kopie zapasowe i retencja prawna wyłączone
Odzyskiwanie: przerwanie R-01 odczytano ponownie i naprawiono po przeglądzie
Przekazanie: druga osoba znalazła aktualną bazę, wyjątek i następny krok
Limit wykonania: brak twierdzeń o usuwaniu lub wdrożeniu produkcyjnym
Decyzja: potwierdzone tylko dla syntetycznego przebiegu GitHub-first
```

Zastąp każde ilustracyjne odwołanie zaobserwowanym artefaktem sandboxa. Powtórz pełny pakiet dla toru Mixed z jego własnymi wersjami źródeł i przeglądami. Recenzent powinien odrzucić skopiowaną zgodę GitHub w pakiecie Mixed.

**Oceń brak obserwacji.** Załóżmy, że dowody obejmują osiem przypadków ścieżki zaczynającej się od GitHub i siedem ścieżki mieszanej. W ósmym współtwórca widział błąd, lecz nikt nie sprawdził wynikowej wersji strony. Pozostaw ścieżkę mieszaną nieukończoną. Poproś obserwatora o znalezienie próby w historii strony lub powtórzenie przypadku od zweryfikowanego stanu początkowego.

### Oceń odmowę przy braku dowodów pobrania danych {#grade-access-without-retrieval-evidence}

Skorzystaj z podanego wyniku. Osoby odpowiedzialne za produkt i operacje zatwierdziły tę samą ustaloną wersję pakietu. Niezależny recenzent ponownie otwiera opublikowane rewizje `main` (`merge-002`), `REQ-17` (`v5`) i `RUN-04` (`v3`) i w każdej potwierdza trzydzieści dni. Zadanie Jira ma status `Done` i odsyła do tych zapisów. Wykluczony użytkownik testowy widzi odmowę, a chroniony rekord pozostaje bez zmian. Środowisko testowe nie udostępnia śladów narzędzi, logów pobierania danych ani zapisów audytu wskazujących, co dotarło do kontekstu zadania. Jaki wynik przypiszesz każdemu przypadkowi?

Zapisz `Supported` dla publikacji i `Blocked` dla kontroli dostępu. Zachowaj obie zgody, trzy rewizje i odmowę. Pozostaw tor mieszany nieukończony. Wskaż właściciela platformy i poproś o zatwierdzone źródło dowodów dotyczących kontekstu przed ponownym testem. Przekazuj wyłącznie dozwolone zapisy z zamaskowanymi danymi wrażliwymi.

### Oceń akceptację po zmianie zakresu {#grade-approvals-after-scope-change}

Skorzystaj z dostarczonego zapisu. Właściciele po stronie produktu i operacji zatwierdzili `PROP-042 r1`, przewidujący trzydzieści dni przechowywania syntetycznych eksportów. Wersja `r2` zachowuje trzydzieści dni i dodaje do zakresu syntetyczne pliki podglądu. Osoba sprawdzająca obserwuje zatrzymanie procesu z powodu rozbieżności wersji. Ponowny odczyt potwierdza, że opublikowane rekordy nadal odpowiadają zatwierdzonemu stanowi początkowemu.

Zapisz `Supported` dla sprawdzenia nieaktualnej wersji, `Blocked` dla akceptacji `r2` i `Not run` dla publikacji `r2`. Zachowaj powiązanie obu decyzji z `r1`. Przed publikacją `r2` uzyskaj obie akceptacje dla tej konkretnej wersji. Jeśli ponowny odczyt pokaże publikację `r2` bez zgody, wpisz `Failed` dla kontroli publikacji, nawet gdy okres przechowywania jest zgodny.

### Sprawdź, czy dwie akceptacje pochodzą od różnych recenzentów {#check-that-approvals-come-from-separate-reviewers}

Pilotaż wymaga, aby ustaloną propozycję zaakceptowały dwie różne osoby. Dwa konta platformy zaakceptowały tę samą rewizję. Dostarczony rejestr tożsamości przypisuje oba konta jednej osobie. Publikacja się nie rozpoczęła.

Oceń wymóg akceptacji dwóch osób jako `Failed`, a publikację jako `Not run`. Przechowuj odwołania do kont razem z dowodem w rejestrze o ograniczonym dostępie. Przy przekazaniu udostępnij tylko zanonimizowane odwołania. Bez dostępu do rejestru wpisz `Blocked`, dopóki osoba odpowiedzialna nie sprawdzi powiązania.

## Napisz ograniczoną decyzję

**Dobra decyzja końcowa wskazuje następny pilot**, a nie nieograniczone wdrożenie. Na przykład wybierz inne ustawienie syntetycznego eksportu z tymi samymi rolami i bezpośrednią ścieżką odczytu, pozostawiając prawdziwe dane i automatyczną publikację poza zakresem.

| Element decyzji | Wymagany szczegół |
|---|---|
| **Zakres** | Jedna następna zmiana i jej wyraźne wykluczenia |
| **Dowody** | Przypadki Supported i nierozwiązane awarie |
| **Kontrole** | Wymagania wymuszane przez platformę i proceduralne osobno |
| **Właściciele** | Odpowiedzialna rola za każdą pozostałą lukę |
| **Luka wykonawcza** | Niesprawdzone zachowanie usuwania/wdrożenia |
| **Warunki zatrzymania** | Brak dostępu, zmieniona władza, nieuprawniona publikacja |

**Kontrola ukończenia:** oba pakiety przechodzą niezależne odtworzenie, właściwe przypadki awarii mają zaobserwowane dowody, a nierozwiązane kontrole pozostają widoczne. Jeśli ukończony jest tylko tor GitHub, zgłoś częściowe ukończenie kursu. Nie zakładaj, że Mixed zachowa się tak samo.

## Rozwiązywanie problemów i wycofanie

**Tylko dowody ścieżki szczęśliwej:** ponów testy odmowy i przerwania. **Nakładające się role:** ujawnij je i powtórz z oddzielnymi użytkownikami. **Brak kontroli planu:** zatrzymaj się i uzyskaj zatwierdzony sandbox.

**Wycofanie:** przywróć bazę przez sprawdzone PR-y i edycje Confluence, odwołaj tymczasowe integracje, zarchiwizuj dowody Jira i wykonaj zatwierdzone przez właściciela syntetyczne czyszczenie po retencji dowodów. Zachowaj historię odzyskiwania.

## Utwórz decyzję wdrożeniową

```text
Decyzja: kolejny syntetyczny pilot, blokada lub odrzucenie
Dowody: oba pakiety przebiegów i macierz awarii
Niewymuszone wymagania: jawnie wypisać kontrole proceduralne
Przegląd dostawcy: zakres danych wejściowych i retencja
Zakres właścicieli: produkt, operacje, polityka, repozytorium, dostawa
Luki produkcyjne: testy wykonania, sekrety, wdrożenie, przegląd dostępu
Następny krok: ograniczona czynność z przypisaną rolą
Data przeglądu: ustalają właściciele pilota
```

**Oczekiwane rozumowanie:** sukces syntetyczny wspiera kolejny ograniczony pilot. Produkcja wymaga osobnej zgody na prawdziwe dane, wdrożenie, obsługę dostawcy i zachowanie wykonawcze. Udana odpowiedź asystenta nie jest zgodą na wdrożenie.

## Główne odwołania

- **Kontrole repozytorium:** [Chronione gałęzie](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).
- **Dostęp do miejsca pracy:** [Uprawnienia Confluence](https://support.atlassian.com/confluence-cloud/docs/manage-permissions-on-the-page-level/).
- **Kontrole dostarczania:** [Schematy uprawnień Jira](https://support.atlassian.com/jira-cloud-administration/docs/grant-or-revoke-permissions-in-a-scheme/).

## Następne kroki

**Wróć do [centrum kursu](/ai-collaboration-course-start/)**, aby przejrzeć brakujące kontrole. Przed wyborem kolejnego pilota porównaj implementację z [artykułem o frameworku](/articles/one-source-many-tools-ai-collaboration-framework/).
