---
title: "Automatyzacja zgodności z Windows Server STIG za pomocą skryptów STIG"
date: 2020-09-09
lastmod: 2026-12-23
description: "Historyczna automatyzacja STIG dla Windows Server 2012 R2, 2016 i 2019 oraz ocena aktualnych konfiguracji bazowych."
---

## Zakres historyczny

[Skrypt STIG dla autonomicznych serwerów Windows](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) jest historycznym materiałem referencyjnym dotyczącym automatyzacji ustawień zabezpieczeń starszych serwerów autonomicznych. Plik README wymienia następujące konfiguracje bazowe systemu operacyjnego:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

Są to historyczne rewizje, a nie aktualne konfiguracje bazowe ani dowody zgodności z Windows Server 2022 lub 2025. Nie używaj na serwerze oddzielnej automatyzacji przeznaczonej dla klientów Windows 10/11.

## Ocena aktualnych wymagań

Techniczne wytyczne wdrażania zabezpieczeń (STIG) opisują wymagania konfiguracyjne dla określonych produktów i wersji. Automatyzacja ogranicza powtarzalną pracę, lecz zakończenie działania skryptu nie dowodzi zgodności z wymaganiami. Sprawdź ustawienia właściwe dla ról serwera, sprzętu, zainstalowanych aplikacji i polityki bezpieczeństwa.

- Sprawdź aktualne wymagania i rewizje w [katalogu STIG DoD](https://www.cyber.mil/stigs).
- Zweryfikuj edycję systemu i status aktualizacji zabezpieczeń na podstawie [zasad cyklu życia Microsoft](https://learn.microsoft.com/en-us/lifecycle/).
- Porównaj ustawienia za pomocą [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Konfiguracja bazowa Microsoft nie zastępuje właściwych wytycznych STIG.

## Przed zmianą konfiguracji

1. Przejrzyj kod źródłowy dla serwera oraz każdą zmianę zasad. Nie uruchamiaj pobranego skryptu bezpośrednio.
2. Utwórz kopie zapasowe istniejących zasad i danych oraz przygotuj plan odzyskiwania.
3. Przed wdrożeniem produkcyjnym przeprowadź testy w odizolowanym środowisku odpowiadającym serwerowi docelowemu.
4. Po zatwierdzonym wdrożeniu sprawdź działanie usług i poszczególne wymagania STIG. Oddzielnie udokumentuj wyjątki i kontrole ręczne.

Historyczny skrypt nie jest zweryfikowaną instrukcją instalacji dla nowoczesnych wersji Windows Server i nie gwarantuje zgodności z wymaganiami.
