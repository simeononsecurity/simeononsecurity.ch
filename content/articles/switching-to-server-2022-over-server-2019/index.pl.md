---
title: "Windows Server 2019 czy 2022 i kiedy ocenić wersję 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Porównaj Windows Server 2019 i 2022, sprawdź terminy wsparcia i wybierz ścieżkę uaktualnienia lub migracji dla swoich systemów."
tags: ["Windows Server 2022", "Aktualizacja", "Biznes", "Bezpieczeństwo", "Zarządzanie", "Automatyzacja", "Wydajność", "Skalowalność", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Obraz serwerowni z rzędami serwerów z systemem Windows Server 2022. Serwery powinny być schludnie ułożone i dobrze oświetlone, co sugeruje dobrze utrzymaną i wydajną infrastrukturę IT."
coverCaption: ""
---

## Wprowadzenie

Wybierz wersję dla każdego obciążenia. Pozostań tymczasowo przy Windows Server 2019, jeśli udokumentowana zależność uniemożliwia uaktualnienie. Przejdź do 2022, jeśli dostawca obsługuje tę wersję i nie certyfikował jeszcze 2025. W przypadku nowych wdrożeń lub systemów z potwierdzoną zgodnością oceń najpierw 2025.

## Wybierz między 2019, 2022 a 2025

| Decyzja | Kiedy ją podjąć | Koniec rozszerzonego wsparcia Microsoft |
| --- | --- | --- |
| Pozostań przy [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Wymagana aplikacja lub sterownik blokuje zmianę. Instaluj poprawki i ustal datę migracji. | 9 stycznia 2029 |
| Przejdź do [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | Dostawca obsługuje 2022 i nie certyfikował jeszcze 2025. | 14 października 2031 |
| Oceń [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | Obciążenie, sprzęt i dostawca obsługują nowszą wersję lub planujesz nowe wdrożenie. | 14 listopada 2034 |

[Daty obsługi systemu Windows Server opublikowane przez Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## Ulepszone funkcje bezpieczeństwa

Windows Server 2022 domyślnie włącza TLS 1.3 na poziomie protokołu. Aplikacje również muszą go obsługiwać. Ochrona Secured-core zależy od zgodnego sprzętu, oprogramowania układowego, sterowników i konfiguracji. Zobacz [nowości w Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

## Ulepszone zarządzanie i automatyzacja

Windows Admin Center obsługuje też Server 2019. Dla Server 2022 Microsoft dodał narzędzia do sprawdzania i włączania dostępnych funkcji Secured-core. Przetestuj automatyzację aktualizacji, kopii zapasowych i odtwarzania na wersji docelowej.

## Ulepszona wydajność i skalowalność

Microsoft podaje maksymalnie 48 TB pamięci i 2048 rdzeni logicznych dla Server 2022 na obsługiwanym sprzęcie. Są to limity hosta. Zmierz przepustowość i opóźnienie własnego obciążenia przed założeniem poprawy wydajności.

## Sprawdź ścieżkę według roli i typu wdrożenia

Dla serwera poza klastrem Microsoft przewiduje bezpośrednie uaktualnienie w miejscu z 2019 do 2022 lub 2025 przy użyciu nośnika instalacyjnego. Sprawdź rolę, edycję, typ instalacji i język w [tabeli uaktualnień](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Uaktualnienie kroczące systemu operacyjnego klastra pracy awaryjnej przechodzi o jedną wersję naraz, z 2019 do 2022, a potem do 2025. Odpowiednią procedurę znajdziesz w [tabeli ról i funkcji](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Stosuj uaktualnienia kroczące tylko do kwalifikujących się obciążeń, takich jak klastrowany Hyper-V lub skalowalny serwer plików. W klastrach pracy awaryjnej na Azure Local użyj Lifecycle Manager.

Tabela ról wskazuje możliwość uaktualnienia w miejscu oraz migracji serwera DNS, DHCP i serwera sieci Web (IIS). Wybierz migrację, jeśli rola ma trafić na innego hosta.

Dla Active Directory Domain Services Microsoft zaleca [dodanie nowego kontrolera domeny i obniżenie roli starego](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). W przypadku maszyny wirtualnej Azure zastosuj [procedurę uaktualnienia maszyny wirtualnej Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) i sprawdź wymaganie dotyczące dysków zarządzanych.

## Wnioski

Najpierw oceń 2025 dla zgodnych systemów. Użyj 2022, jeśli wymaga tego zgodność. Wyznacz termin zakończenia każdego wyjątku dla 2019. Przed zaplanowaniem zmiany potwierdź ścieżkę, przetestuj odtwarzanie i zapisz kryteria wycofania zmiany.
