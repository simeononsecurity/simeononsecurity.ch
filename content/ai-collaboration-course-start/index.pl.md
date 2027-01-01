---
title: "Kurs współpracy z AI: przegląd, publikacja i przywracanie"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Przygotuj procesy pracy z AI podlegające przeglądowi w GitHub, Confluence i Jira. Testuj uprawnienia, potwierdzaj publikację i obsługuj częściowe wdrożenia zmian."
educationalLevel: "Od początkującego do zaawansowanego"
genre: ["Sztuczna inteligencja", "Współpraca zespołowa", "Inżynieria oprogramowania"]
tags: ["kurs współpracy z AI", "GitHub", "Confluence Cloud", "Jira Cloud", "własność źródeł", "zatwierdzenie przez człowieka", "manifest kontekstu", "przekazywanie agenta", "laboratorium syntetyczne", "RAG"]
course_landing: true
course_keywords: ["współpraca z AI", "Confluence Cloud", "Jira Cloud", "własność źródeł", "zatwierdzenie przez człowieka", "przekazywanie agenta", "laboratorium syntetyczne"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Ilustracja profesjonalistów przeglądających wspólną pracę projektową w przestrzeni cyberbezpieczeństwa"
coverCaption: ""
---

**Zbuduj dwa kompletne przepływy pracy z AI** dla programistów, zespołów operacyjnych i osób współtworzących bez umiejętności kodowania. Przeprowadź jedną syntetyczną zmianę okresu retencji przez ścieżkę GitHub-first oraz ścieżkę GitHub z Confluence Cloud i Jira Cloud. Każda ścieżka tworzy zapisy źródeł, dowody przeglądu, historię publikacji, zapisy odzyskiwania i przekazanie w nowej sesji.

## Co zbudujesz

**Fikcyjny projekt to `export-service-lab`.** Zatwierdzony okres retencji wynosi siedem dni. Twoja propozycja zmienia go na trzydzieści dni. Nie są zaangażowane żadne dane produkcyjne ani zadanie usuwania. Ćwiczenie sprawdza uprawnienia i koordynację, a nie wymagania zgodności.

| Ścieżka | Autorytatywne miejsca | Końcowy artefakt |
|---|---|---|
| **GitHub-first** | Polityka repozytorium, wymagania, implementacja, runbook | Sprawdzony PR, dziennik spójności, zgłoszenie, przekazanie |
| **Środowisko mieszane** | Implementacja w GitHub, wymaganie i runbook w Confluence, dostarczenie w Jira | Poprawiona propozycja i rejestr między systemami |

**Ten kurs wdraża [framework współpracy z AI](/articles/one-source-many-tools-ai-collaboration-framework/).** Framework wyjaśnia własność. Te lekcje dostarczają dokładne procedury, polityki do skopiowania, przykłady rozwiązań, weryfikację, testy negatywne, rozwiązywanie problemów, wycofywanie i ćwiczenia. Wybory polityk kursu nie są domyślnymi ustawieniami dostawców.

## Zanim zaczniesz

**Kto:** współtwórca, właściciel produktu, właściciel operacji, opiekun i wydawca. Przydziel osoby prywatnie. Do testów odmowy używaj osobnych osób lub tożsamości testowych zatwierdzonych przez organizację. Nie twórz mylących dodatkowych kont, aby symulować niezależny przegląd.

**Co i gdzie:** jednorazowe repozytorium GitHub, zatwierdzone narzędzie do kodowania lub czatu, jeśli chcesz, oraz dedykowane piaskownice Confluence i Jira Cloud dla ścieżki mieszanej. Python 3.10 lub nowszy uruchamia lokalne laboratorium bez pakietów. Osoby pracujące tylko w przeglądarce proszą opiekuna o uruchomienie kontroli.

**Kiedy i dlaczego:** zacznij przed podłączaniem integracji z prawem zapisu. Zarezerwuj około 10 do 14 godzin plus czas na przegląd w ramach jednorazowego pilota. Ukończ ścieżkę GitHub-first przed powtórzeniem zmiany w ścieżce mieszanej. Celem jest możliwe do odtworzenia, sprawdzone dostarczenie, a nie zgoda dwóch asystentów.

**Granice planu:** ochrona GitHub zależy od planu i widoczności. Confluence Free nie ma ograniczeń treści. Jira Free nie ma konfigurowalnych schematów uprawnień. Lekcje konfiguracji wyjaśniają ograniczenia i podają oficjalne źródła. Nie jest wymagany żaden konkretny płatny łącznik czatu, hostowany agent kodujący, funkcja Rovo ani aplikacja z marketplace.

**Zaplanuj czas.** 10–14 godzin obejmuje tygodniowy pilotaż. Osiem lekcji zajmuje od 9 godz. 45 min do 11 godz. 30 min. Projekt końcowy o retencji wymaga kolejnych 8–12 godzin. Na naukę i wykonanie zadań po kolei przeznacz około 17 godz. 45 min do 23 godz. 30 min plus czas na przegląd. W razie potrzeby zaplanuj projekt osobno.

**Kontrola gotowości:** otwórz repozytorium GitHub, wskaż jego domyślną gałąź, wyjaśnij, co zmienia PR, i odczytaj mały zapis JSON, taki jak `{"retention_days": 7}`. Do kontroli lokalnych potwierdź, że Python i Git działają w twoim terminalu. Do pracy wyłącznie w przeglądarce ukończ lekcje o podstawach, repozytorium i przeglądarce z opiekunem. Nie musisz wykonywać lekcji o agencie i Actions, aby przesłać zgłoszenie.

**Pomost pierwszej konfiguracji:** Utwórz konto GitHub zgodnie z polityką organizacji i poproś opiekuna o utworzenie jednorazowego repozytorium. Zainstaluj Git z [Instalatory Git](https://git-scm.com/downloads) oraz Python 3.10 lub nowszy z [Instalatory Pythona](https://www.python.org/downloads/). Otwórz Terminal w macOS lub Linux albo PowerShell w Windows. Uruchom `git --version` i `python3 --version` w macOS lub Linux albo `git --version` i `py -3 --version` w Windows. Każde polecenie powinno wypisać wersję. Jeśli brakuje polecenia, zainstaluj narzędzie przed ścieżką lokalną. [Przewodnik uwierzytelniania](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) GitHub wyjaśnia obsługiwane ścieżki logowania. Nie umieszczaj haseł ani tokenów w repozytorium.

**Kontrola środowiska dla początkujących:** Użyj jednorazowego komputera osobistego lub stacji laboratoryjnej udostępnionej przez kurs, a nie serwera produkcyjnego. Zapisz ZIP w folderze, którego jesteś właścicielem, i rozpakuj go do nowego, pustego folderu za pomocą menedżera plików. Otwórz rozpakowany folder i potwierdź, że `check.py`, `test_check.py` i `baseline/` występują razem. W Terminalu macOS lub Linux przejdź do tego folderu poleceniem `cd` i sprawdź `pwd` oraz `python3 --version`. W PowerShell w Windows użyj `Set-Location`, aby wejść do folderu, i sprawdź `Get-Location` oraz `py -3 --version`. Kopiuj ścieżkę folderu z menedżera plików, gdy wpisywanie jej ręcznie jest podatne na błędy. Jeśli brakuje Pythona, zainstaluj go z podlinkowanego oficjalnego instalatora i otwórz terminal ponownie. Jeśli brakuje Gita, zainstaluj go z podlinkowanego oficjalnego pliku do pobrania i otwórz terminal ponownie. Jeśli rozpakowane pliki są zagnieżdżone o jeden folder głębiej niż oczekiwano, wejdź do folderu zawierającego `check.py` przed uruchomieniem polecenia lekcji. Nie uruchamiaj laboratorium z podglądu ZIP ani z chronionego katalogu systemowego. Uczący się bez uprawnień do instalowania narzędzi korzysta ze ścieżki zgłoszenia w przeglądarce z opiekunem i zapisuje kontrole lokalne jako zablokowane.

**Nieszkodliwa próba Git:** Utwórz jednorazowy folder w menedżerze plików i otwórz w nim terminal. Uruchom `git init`. Zapisz jednolinijkowy plik `practice.txt` w edytorze tekstu. Uruchom `git add practice.txt`, a następnie `git commit -m "Practice commit"`. Jeśli Git poprosi o tożsamość autora, uruchom `git config user.name "Twoja zatwierdzona nazwa"` i `git config user.email "twoj-zatwierdzony-email@example.com"` w tym repozytorium próbnym. Zastąp oba przykłady zatwierdzonymi danymi swojego konta, a potem ponów zatwierdzenie. Te polecenia ustawiają tożsamość tylko dla tego repozytorium. `git status` powinien zgłosić czyste drzewo robocze. Ta lokalna próba niczego nie publikuje. Lekcja o repozytorium omawia ścieżkę zdalną i jej weryfikację.

## Pojęcia, które musisz znać najpierw

| Pojęcie | Znaczenie w tym kursie |
|---|---|
| **Własność** | Nazwany zapis, którego właściciel decyduje o konkretnym fakcie, takim jak zatwierdzony okres retencji |
| **Gałąź chroniona** | Gałąź GitHub z regułami dotyczącymi bezpośrednich zmian i scalania |
| **Pull request (PR)** | Proponowana zmiana gałęzi do przeglądu przed scaleniem |
| **Lokalna kopia** | Pliki repozytorium na twoim komputerze |
| **Zdalne repozytorium** | Hostowana lokalizacja repozytorium połączona z lokalną kopią |
| **Gałąź** | Nazwana linia zatwierdzeń używana do izolowania proponowanych zmian |
| **Commit** | Zapisany zrzut wybranych zmian z identyfikatorem |
| **Manifest** | Plik zapisujący wersje źródeł i skróty używane do kontroli |
| **Przegląd powiązany z wersją** | Zatwierdzenie konkretnej wersji propozycji i wersji źródeł, na których się opiera |
| **Ponowny odczyt** | Otwarcie opublikowanych zapisów ponownie, aby potwierdzić ich końcowe wartości |
| **Generowanie wspomagane wyszukiwaniem (RAG)** | Dostarczanie wybranego tekstu źródłowego do odpowiedzi AI w momencie żądania |
| **Osadzanie i baza wektorowa** | Numeryczna reprezentacja tekstu i magazyn używany do znajdowania podobnego tekstu. Oba są tu opcjonalne |

**Użyj ścieżki GitHub-first, gdy dostęp do środowiska pracy jest niedostępny.** Ukończenie modułów od 1 do 4 i zadania końcowego GitHub-first daje częściowy wynik kursu. Pełny standard ukończenia dwóch ścieżek wymaga ćwiczeń ze środowiska mieszanego.

| Ścieżka | Dostęp do przygotowania przed startem |
|---|---|
| **GitHub-first** | Jednorazowe repozytorium, opiekun, osobne konta współtwórcy i recenzenta oraz ochrona gałęzi dostępna dla jego planu i widoczności |
| **Środowisko mieszane** | Dostęp GitHub-first plus piaskownice Confluence i Jira Cloud zarządzane przez firmę, uprawnienia administratora konfiguracji, osobne konta współtwórcy i właściciela oraz plany obsługujące mechanizmy uprawnień z modułów 5 i 6 |

**Sprawdź mechanizmy planu w lekcjach konfiguracji przed zapraszaniem uczniów.** Jeśli mechanizm jest niedostępny, oznacz jego test na żywo jako zablokowany i ukończ ścieżkę GitHub-first. Symulowana odmowa nie zastępuje odmowy platformy.

## Moduły kursu

| # | Lekcja | Artefakt czytelnika |
|---|---|---|
| **1** | [Podstawa pilota](/articles/ai-collaboration-pilot-foundation/) | Karta projektu, rejestr własności, polityka, macierz testów |
| **2** | [Konfiguracja repozytorium GitHub](/articles/ai-collaboration-github-repository/) | Mapa źródeł, właściciele, chroniona granica · [Ustal właściciela na podstawie gałęzi bazowej](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Adaptery agenta i Actions](/articles/ai-collaboration-github-agents-actions/) | Adaptery, manifest, kontrola zaufanej podstawy · [Sprawdź wersję zweryfikowaną przez CI](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Wkład przez przeglądarkę](/articles/ai-collaboration-github-browser-workflow/) | Zgłoszenie, sprawdzony PR, przekazanie dla osoby bez kodu |
| **5** | [Konfiguracja Confluence i Jira](/articles/ai-collaboration-confluence-jira-setup/) | Strony własności i dowody uprawnień · [Znajdź ograniczenie na stronie nadrzędnej](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Sprawdź nakładające się uprawnienia w Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Publikacja między systemami](/articles/ai-collaboration-confluence-jira-publication/) | Poprawiona propozycja i rejestr publikacji · [Oceń przekroczenie czasu oczekiwania przy niezmienionej stronie](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Wyszukiwanie od mapy](/articles/ai-collaboration-map-first-retrieval/) | Procedura wyszukiwania i opcjonalna ocena RAG · [Powiąż odmowę z jej śladem wyszukiwania](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Rozbieżności, odzyskiwanie i przekazywanie](/articles/ai-collaboration-drift-recovery-handoffs/) | Decyzja o odzyskiwaniu i świeża weryfikacja · [Oceń przekazanie pracy przy wstrzymanym odzyskiwaniu](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Zadanie końcowe o retencji](/articles/ai-collaboration-retention-capstone/) | Dwa przebiegi i niezależna akceptacja · [Oceń odmowę przy brakujących dowodach](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Sprawdź, którą wersję zaakceptowali właściciele](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Zweryfikuj, czy recenzenci są różnymi osobami](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Jak z tego korzystać

1. **Zatwierdź podstawę** przed podłączaniem narzędzi.
2. **Ukończ moduły od 2 do 4**, aby poznać wkład agenta kodującego oraz wkład w GitHub przez przeglądarkę i czat.
3. **Ukończ moduły 5 i 6**, aby zachować własność środowiska pracy między systemami.
4. **Wykonaj moduły 7 i 8**, aby przećwiczyć odkrywanie, rozbieżności, odmowę, odzyskiwanie i przekazywanie.
5. **Dostarcz zadanie końcowe** w obu ścieżkach i uzyskaj niezależny przegląd.

**Zachowaj każdy artefakt na potrzeby następnego modułu.** Lekcje wyjaśniają, kto działa, co się zmienia, kiedy przechodzić dalej, gdzie znajdują się dowody, dlaczego mechanizm ma znaczenie i jak go zweryfikować. Przykłady rozwiązań są poglądowe. Oczekiwane wyniki stają się obserwacjami dopiero wtedy, gdy twoja piaskownica dostarczy dowody.

## Pobierz laboratorium

**[Archiwum syntetycznego laboratorium](/downloads/ai-collaboration-lab.zip)** zawiera zapisy bazowe, walidator w Pythonie, runbook i dziesięć testów jednostkowych. Rozpakuj je do pustego katalogu i postępuj zgodnie z modułem 1. Nie wykonuje żadnych połączeń sieciowych i nie wymaga poświadczeń.

**Walidator nie jest usługą zatwierdzania.** Wykrywa rozbieżności bajtów źródeł oraz niespójne zapisy wymagań, konfiguracji, propozycji i runbooków. Uprawnienia na żywo, tożsamość, zatwierdzenie właściciela i publikacja zewnętrzna wymagają osobnych testów kursu.

## Standard ukończenia

| Przypadek | Wymagana demonstracja |
|---|---|
| **Zatwierdzona zmiana** | Przegląd i spójny ponowny odczyt publikacji |
| **Nieaktualny kontekst** | Zmieniona podstawa odrzucona |
| **Nieuprawniony zapis** | Współtwórca zablokowany przez mechanizmy platformy |
| **Konflikt** | Właściciel własności uzgadnia źródła |
| **Częściowa publikacja** | Niekompletne dostarczenie pozostaje widoczne |
| **Odmowa dostępu** | Chroniony tekst nieobecny w nieuprawnionym zadaniu |
| **Odzyskiwanie** | Sprawdzone ukończenie lub kompensacja |
| **Przekazanie** | Nowa sesja niezależnie odczytuje źródła |

**Ukończenie wymaga zaobserwowanych dowodów.** Brakujące mechanizmy oznacz jako zablokowane. Syntetyczny sukces wspiera kolejny ograniczony pilot, a nie automatyczną zgodę produkcyjną.

**Przykładowy wiersz dowodów, wyłącznie poglądowy:** test nieuprawnionego zapisu w ścieżce GitHub-first. Rola aktora: współtwórca. Początkowa wersja `main`: zapisz commit piaskownicy. Próba: bezpośrednie wypchnięcie z nieszkodliwą syntetyczną edycją. Oczekiwane: odrzucenie przez serwer. Zaobserwowane: wpisz rzeczywistą odpowiedź terminala lub oznacz jako niewykonane. Końcowa wersja: odczytaj `main` ponownie i zapisz jego commit. Dowód: `github-first/03-unauthorized-write.md`. Recenzent: niezależny opiekun. Nie oznaczaj tego wiersza jako zaliczonego, dopóki piaskownica nie dostarczy odpowiedzi i niezmienionej wersji.

**Porównaj wyniki kontroli po publikacji.** W ścieżce łączonej źródło w GitHubie i strona w Confluence pokazują zatwierdzoną zmianę zasad przechowywania danych, a Jira nadal odsyła do poprzedniej rewizji. Oznacz publikację jako częściową i zapisz rewizję widoczną w każdym miejscu. Poproś właściciela o zgodę na dokończenie publikacji lub działanie kompensacyjne. Sprawdź wszystkie trzy miejsca przed zmianą statusu.

## Następne kroki

**Zacznij od [podstawy pilota](/articles/ai-collaboration-pilot-foundation/)**. Po zadaniu końcowym przejrzyj obsługę przez dostawcę, testy środowiska uruchomieniowego, sekrety, wdrożenie i dostęp produkcyjny, zanim wybierzesz kolejny pilot. Wróć do [Kursów i przewodników (po angielsku)](https://simeononsecurity.com/courses-and-playbooks/), aby poznać powiązane materiały.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Rozpocznij podstawę pilota
{{< /centerbutton >}}
