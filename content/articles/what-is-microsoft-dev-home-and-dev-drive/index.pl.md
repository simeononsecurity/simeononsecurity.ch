---
title: "Koniec wsparcia Dev Home i konfiguracja Dev Drive w Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft zakończył wsparcie Dev Home w maju 2025 r. Skonfiguruj dysk deweloperski w ustawieniach Windows 11."
tags: ["Dev Home", "Dev Drive", "Rozwój systemu Windows", "przepływ pracy deweloperskiej", "konfigurowalne widżety", "konfiguracja maszyny", "Integracja z serwisem GitHub", "zoptymalizowana pamięć masowa", "Programiści Windows", "usprawniony przepływ pracy", "zarządzanie kodem", "monitorowanie projektu", "optymalizacja pamięci masowej", "narzędzia programistyczne", "produktywność deweloperów", "Środowisko Windows", "Format woluminu ReFS", "optymalizacja wydajności", "wydajność systemu plików", "Repozytoria GitHub", "rozwiązanie pamięci masowej", "Windows 11", "zarządzanie pamięcią masową", "Efektywna współpraca", "aktywa deweloperskie", "narzędzia zwiększające produktywność", "Dokumenty programistyczne Windows", "efektywność rozwoju", "optymalizacja przepływu pracy", "Środowisko programistyczne Windows"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Rysunek przedstawiający programistę podczas pracy przy komputerze."
coverCaption: ""
---

Microsoft zakończył wsparcie Dev Home w maju 2025 r. Dev Drive nadal jest dostępny w Windows 11. Dysk deweloperski utworzysz w **Ustawieniach systemu Windows** bez instalowania Dev Home.

{{< section-alias "dev-drive-ulepszona-pamięć-masowa-dla-programistów-windows" "kluczowe-funkcje-dev-drive" >}}

## Konfiguracja dysku deweloperskiego w ustawieniach Windows 11

Dev Drive to wolumin oparty na systemie plików ReFS (Resilient File System), zoptymalizowany pod kątem pracy programistycznej. Potrzebujesz Windows 11 w kompilacji 22621.2338 lub nowszej, uprawnień administratora lokalnego i co najmniej 50 GB wolnego miejsca na dysku. Microsoft podaje 8 GB pamięci jako minimum i zaleca 16 GB.

1. Otwórz **Ustawienia** > **System** > **Pamięć** (Storage) > **Zaawansowane ustawienia pamięci** (Advanced storage settings) > **Dyski i woluminy**. Wybierz **Utwórz dysk deweloperski**.
2. Wybierz **Utwórz nowy dysk VHD**, aby skonfigurować wirtualny dysk twardy bez zmiany rozmiaru partycji. Wpisz nazwę, wybierz folder w swoim profilu użytkownika i ustaw pojemność na co najmniej 50 GB. Microsoft zaleca format **VHDX** i typ **Dynamicznie powiększający się**. Postępuj zgodnie z instrukcjami na ekranie, aby utworzyć wolumin.
3. Otwórz **Ten komputer** w Eksploratorze plików i sprawdź, czy widać nowy dysk. Przechowuj na nim repozytoria kodu źródłowego, pamięci podręczne pakietów i wyniki kompilacji. Aplikacje, takie jak edytor, pozostaw na dotychczasowym dysku.

Jeśli chcesz użyć partycji fizycznej, wybierz **Zmień rozmiar istniejącego woluminu**, aby zwolnić miejsce. Jeśli pojawi się opcja użycia nieprzydzielonego miejsca na dysku, możesz ją wybrać. Potrzebujesz co najmniej 50 GB nieprzydzielonego miejsca. Zrób kopię zapasową plików przed zmianą rozmiaru. Ustaw etykietę, literę dysku i rozmiar nowego woluminu. Windows oznacza nowy wolumin jako dysk deweloperski podczas formatowania. Windows nie obsługuje bezpośredniej konwersji istniejącego woluminu. Ponowne sformatowanie woluminu usuwa jego zawartość.

Jeśli brakuje opcji **Utwórz dysk deweloperski**, sprawdź dostępność aktualizacji Windows i uruchom komputer ponownie. Jeśli komputer jest zarządzany przez pracodawcę, zapytaj administratora, czy zasady zezwalają na korzystanie z dysku deweloperskiego.

{{< section-alias "dev-home-centrum-sterowania-dla-programistów-windows" "kluczowe-cechy-dev-home" >}}

## Do czego służył Dev Home

Dev Home był pulpitem dla programistów pracujących w systemie Windows. Widżety pokazywały aktywność procesora, układu graficznego, pamięci, sieci i GitHuba. Narzędzia do konfiguracji komputera ułatwiały instalowanie aplikacji, klonowanie repozytoriów, stosowanie konfiguracji WinGet i tworzenie dysku deweloperskiego. [Nagranie z premiery w 2023 r.](https://www.youtube.com/watch?v=bC-60KNgLuE) przedstawia dawną aplikację Dev Home.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "wnioski" "referencje" >}}

## Źródła

- [Microsoft Learn: Archiwalna dokumentacja Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: Konfiguracja dysku deweloperskiego w Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
