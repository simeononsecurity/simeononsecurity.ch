---
title: "Praktyczny kurs pracy z AI: kodowanie, testy i przekazywanie zadań"
date: 2026-10-10
lastmod: 2027-01-02
toc: true
draft: false
description: "Za pomocą ChatGPT i agentów programistycznych ustal zakres zadania, przetestuj zmianę lokalnie i sprawdź przekazanie do nowej sesji na podstawie kodu źródłowego i wyniku."
educationallevel: "Początkujący"
genre: ["Sztuczna inteligencja", "Inżynieria oprogramowania", "Produktywność"]
tags: ["kurs pracy z AI", "jak skutecznie korzystać z AI", "kurs ChatGPT", "kurs Claude", "Codex CLI", "Claude Code", "OpenCode", "serwer MCP", "agenci AI", "zarządzanie oknem kontekstu"]
course_landing: true
course_keywords: ["praca z AI", "ChatGPT", "Claude Code", "serwer MCP", "zarządzanie oknem kontekstu"]
cover: "/img/cover/effective-ai-course-start.webp"
coverAlt: "Praktyczna ścieżka kursu AI łącząca projekt czatu, repozytorium kodu, narzędzie, przegląd i końcowy wynik"
coverCaption: ""
---

**Poznaj jeden niezawodny przepływ pracy z AI.** Zacznij od nieszkodliwego zadania w czacie. Potem użyj tego samego fikcyjnego projektu warsztatowego, aby skonfigurować kontekst, edytować mały program, sprawdzić informacje zewnętrzne, zlecić przegląd i zweryfikować gotowy wynik.

## Dla kogo jest ten kurs

**Zacznij tutaj, jeśli używasz ChatGPT lub Claude i chcesz pracować bardziej niezawodnie.** Lekcje 1 i 2 nie wymagają kodu ani terminala. Agent kodujący to asystent AI z dostępem do plików projektu i narzędzi. Lekcja 0 przygotowuje lokalne laboratorium przed lekcjami o repozytorium. [Lekcja konfiguracji](/articles/effective-ai-course-setup/) zawiera polecenia i sposób przywrócenia stanu.

**Zaplanuj siedem do dziesięciu godzin** na wszystkie lekcje i ćwiczenia oraz 90 do 120 minut na zadanie końcowe. Używaj danych syntetycznych. Jedno konto czatu i jeden dostępny agent kodujący wystarczą do realizacji zajęć praktycznych. Nie potrzebujesz kont w każdym produkcie wymienionym w kursie.

**Ścieżka nauki** wykorzystuje konto czatu, lokalny Python i Git, źródła w przeglądarce oraz osobne czaty zamiast natywnych podagentów. Kroki MCP i agenta kodującego oznacza jako niewykonane, gdy dostęp jest niedostępny. Ta ścieżka uczy metody i lokalnych kontroli, nie twierdząc, że doszło do praktycznego użycia narzędzi, którego nie ma w zapisie.

| Ścieżka | Od czego zacząć | Zapis ukończenia |
|---|---|---|
| **Wprowadzenie w przeglądarce** | Lekcje 1 i 2 | Tylko artefakty czatu, nie pełne ukończenie kursu |
| **Kurs do nauki** | Lekcja 0, potem lekcje od 1 do 10 i 12 | Ręczne kontrole laboratorium, źródło w przeglądarce, symulowany wykonawca, niedostępne narzędzia oznaczone jako niewykonane |
| **Kurs połączony** | Lekcja 0, potem lekcje od 1 do 10 i 12 | Zaobserwowana edycja agenta kodującego, odczyt MCP, sesja wykonawcy i lokalne kontrole |

**Lekcja 11 jest opcjonalna na obu pełnych ścieżkach.** Ukończ lekcję 0 przed lekcją 3, nawet jeśli zacząłeś w przeglądarce. Zapis nauki i zapis połączony opisują różne dowody, a nie różne oceny zaliczenia.

## Co zbudujesz

**Wspólny projekt ćwiczeniowy** to fikcyjny warsztat. Projekt czatu przechowuje zatwierdzony harmonogram. Do pobrania laboratorium w Pythonie raportuje liczbę zadań warsztatowych. Lekcja 5 dodaje filtr statusu. Zadanie końcowe zaczyna się od świeżego laboratorium i dodaje raport JSON do odczytu przez inny program. Python 3.10 lub nowszy obsługuje rozwiązanie referencyjne z lekcji 5. [Archiwum startowe laboratorium](/downloads/effective-ai-course-lab.zip) zawiera pliki źródłowe, testy, dwa osobne wymagania i instrukcje resetowania.

| Etap | Artefakt czytelnika |
|---|---|
| **Czat** | Syntetyczny harmonogram, instrukcje projektu, poprawione przypomnienie |
| **Repozytorium** | Krótki `AGENTS.md`, opcjonalny wskaźnik `CLAUDE.md`, pakiet zadań |
| **Narzędzia** | Zapis odczytu MCP lub oznaczona kontrola źródła w przeglądarce |
| **Agenci** | Krótki raport wykonawcy i decyzja o integracji |
| **Dostarczenie** | Diff raportu JSON, testy, zapis użycia, przekazanie w nowej sesji |

## Lekcje kursu

| # | Lekcja | Kończysz z |
|---|---|---|
| **0** | [Konfiguracja laboratorium kursu](/articles/effective-ai-course-setup/) | Bezpieczny folder ćwiczeń i zaliczona podstawa |
| **1** | [Korzystanie z AI w niezawodnym przepływie pracy](/articles/effective-ai-workflow-foundations/) | Poprawiony e-mail i zapis przeglądu |
| **2** | [Projekty ChatGPT i Claude: sprawdź kontekst i dostęp](/articles/effective-ai-chat-projects/) | Źródła projektu, próba w nowym czacie i sprawdzenie dostępu |
| **3** | [Pisanie kontekstu repozytorium w AGENTS.md](/articles/effective-ai-agents-md-context/) | Mapa projektu i granica źródeł |
| **4** | [Pisanie pakietów zadań](/articles/effective-ai-task-packets/) | Ograniczone zlecenie zadania kodowego |
| **5** | [Pierwsze zadanie agenta kodującego](/articles/effective-ai-coding-agent-first-task/) | Ograniczona edycja, diff i wynik testów |
| **6** | [Kontrola okien kontekstu](/articles/effective-ai-context-window-management/) | Zwarte przekazanie przetestowane w nowej sesji |
| **7** | [Podłączanie i testowanie MCP](/articles/effective-ai-mcp-server-setup/) | Zapis odczytu narzędzia i usunięcia |
| **8** | [Weryfikacja wyników AI](/articles/effective-ai-output-verification/) | Zapis źródeł, diffu, testów, prywatności i kosztów |
| **9** | [Delegowanie do agentów](/articles/effective-ai-agent-delegation/) | Jeden niezależny raport wykonawcy i jedna notatka o integracji |
| **10** | [Ograniczone pętle celów](/articles/effective-ai-bounded-agent-loops/) | Kontrakt ponawiania i przekazanie przy niepowodzeniu · [Ustal, które polecenie zakończyło się sukcesem](/articles/effective-ai-bounded-agent-loops/#check-the-program-exit-status) |
| **11** | [Ocena wyspecjalizowanych agentów](/articles/effective-ai-specialized-agent-evaluation/) | Opcjonalny arkusz dostępu i decyzja o pilocie |
| **12** | [Ukończenie zadania końcowego](/articles/effective-ai-capstone/) | Zweryfikowany raport JSON i świeże przekazanie · [Sprawdź status nieobecny w danych początkowych](/articles/effective-ai-capstone/#verify-unfamiliar-status-counts) · [Sprawdź typy liczników w JSON](/articles/effective-ai-capstone/#verify-json-count-types) |

**Zachowaj kolejność przy pierwszym przejściu.** Opcjonalna lekcja o wyspecjalizowanych agentach pomaga ocenić trwałe narzędzia, takie jak OpenClaw i Hermes Agent. Nie jest wymagana do wykonania zadania końcowego.

## Omówione narzędzia

**ChatGPT i Claude** pojawiają się w lekcjach o projekcie i źródłach. **Codex w aplikacji desktopowej ChatGPT, Codex CLI, Claude Code CLI i OpenCode** pojawiają się w pierwszym zadaniu kodowym. Późniejsze lekcje omawiają `AGENTS.md`, `CLAUDE.md`, serwery MCP, agentów wykonawczych, okna kontekstu, pętle celów i platformy wyspecjalizowanych agentów.

| Powierzchnia | Realizuje zadanie ćwiczeniowe | Najlepsze zastosowanie w tym kursie |
|---|---|---|
| **Projekt czatu ChatGPT lub Claude** | Czat z przesłanymi źródłami projektu | Szkic warsztatu i kontrole źródeł |
| **Codex desktop lub CLI** | Zadanie agenta w wybranym lokalnym lub hostowanym obszarze roboczym | Edycja repozytorium, diff i testy |
| **Claude Code CLI** | Sesja agenta otwarta z folderu laboratorium | Edycja repozytorium i przegląd wykonawcy |
| **OpenCode TUI** | Sesja agenta z wybranym dostawcą i lokalnym projektem | Edycja repozytorium z wyborem dostawcy |
| **OpenClaw lub Hermes Agent** | Osobne trwałe środowisko agenta, zależne od skonfigurowanego hosta | Opcjonalna ocena wyzwalaczy, pamięci i dostępu |

**Wybierz jedną powierzchnię kodowania do laboratorium.** Sprawdź jej aktywny obszar roboczy, dostawcę, ustawienia uprawnień oraz wykonanie lokalne lub zdalne przed udostępnieniem plików. [Pierwsze zadanie kodowe](/articles/effective-ai-coding-agent-first-task/) podaje ścieżkę uruchomienia. [Lekcja o wyspecjalizowanych agentach](/articles/effective-ai-specialized-agent-evaluation/) omawia trwałe środowiska.

**Szczegółowy wybór produktów ma już własne przewodniki.** Skorzystaj z [porównania agentów kodujących CLI](/articles/cli-coding-agents-comparison/) i [porównania agentów kodujących GUI](/articles/gui-coding-agents-comparison/), jeśli potrzebujesz dłuższego wyboru produktu. Ten kurs skupia główną ścieżkę na jednym małym projekcie.

## Standard ukończenia

**Ukończ artefakt każdej lekcji i sprawdź go.** Zadanie końcowe wymaga siedmiu punktów kontrolnych: krótki opis projektu, mapa repozytorium, źródło zewnętrzne, przegląd wykonawcy, ograniczona edycja, niezależne testy i świeże przekazanie. Zapisuj zaobserwowane wyniki osobno od oczekiwanych przykładów. Oznacz krok jako niewykonany, gdy korzystasz ze ścieżki zastępczej.

**Kompletny wynik połączony** obejmuje diff kodu ograniczony do dozwolonych plików, przechodzące testy, domyślną liczbę 4, poprawny JSON z dwoma otwartymi i dwoma ukończonymi zadaniami, błąd dla nieprawidłowego formatu oraz nową sesję wskazującą źródło i wynik. Skonfigurowane narzędzie lub sama wiadomość agenta nie zalicza punktu kontrolnego.

Przekazując pracę do nowej sesji, poproś o wskazanie pliku z laboratorium i wymagania przed otwarciem zmiany. Porównaj odpowiedź z zapisanym wymaganiem, a potem sprawdź trzy wyniki projektu końcowego na podstawie zachowanych wyników poleceń. Jeśli jakiejś funkcji brakowało, przedstaw zastępcze dowody i wskaż punkt kontrolny ścieżki połączonej, który nadal wymaga weryfikacji.

**Sprawdź przekazanie ponownie po zmianie.** Zapis przekazania wskazuje pomyślną kontrolę JSON, ale dziennik poleceń pochodzi sprzed ostatniej edycji. Pozostaw punkt kontroli otwarty. Wykonaj tę samą kontrolę na ostatecznej rewizji, zapisz polecenie i kod zakończenia, a następnie zaktualizuj zapis przekazania. Kolejna sesja powinna wiedzieć, która rewizja przeszła kontrolę.

## Co dalej po tym kursie

**Ten kurs uczy początkującej obsługi w jednym małym repozytorium.** [Kurs wdrażania współpracy z AI](/ai-collaboration-course-start/) omawia uprawnienia zespołu i publikację w GitHub, Confluence i Jira. Jego laboratorium retencji, uprawnienia i prace nad odzyskiwaniem zaczynają się po poznaniu tutejszego przepływu pracy. [Framework współpracy z AI](/articles/one-source-many-tools-ai-collaboration-framework/) wyjaśnia szerszą własność źródeł.

**Zacznij od [konfiguracji kursu](/articles/effective-ai-course-setup/)**. Wróć do [Kursów i przewodników (po angielsku)](https://simeononsecurity.com/courses-and-playbooks/), aby poznać inne ścieżki nauki.

{{< centerbutton href="/articles/effective-ai-course-setup/" >}}
  Rozpocznij konfigurację kursu
{{< /centerbutton >}}
