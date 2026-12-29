---
title: "Windows Server 2019 czy 2022 i kiedy ocenić wersję 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Porównaj Windows Server 2022 i Server 2019 pod względem bezpieczeństwa, zarządzania, automatyzacji, wydajności i planowania aktualizacji."
tags: ["Windows Server 2022", "Aktualizacja", "Biznes", "Bezpieczeństwo", "Zarządzanie", "Automatyzacja", "Wydajność", "Skalowalność", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Obraz serwerowni z rzędami serwerów z systemem Windows Server 2022. Serwery powinny być schludnie ułożone i dobrze oświetlone, co sugeruje dobrze utrzymaną i wydajną infrastrukturę IT."
coverCaption: ""
---
## Wprowadzenie

Wraz z rozwojem technologii rozwija się również oprogramowanie, którego używamy do prowadzenia naszych firm. Microsoft Windows Server obsługuje obciążenia firmowe na kilku wspieranych wersjach. Porównaj zabezpieczenia, zarządzanie i pojemność w 2019 i 2022, zanim wybierzesz docelowo 2022 lub 2025.

## Wybierz między 2019, 2022 a 2025

| Decyzja | Kiedy ją podjąć | Koniec rozszerzonego wsparcia Microsoft |
| --- | --- | --- |
| Pozostań przy [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | Wymagana aplikacja lub sterownik blokuje zmianę. Instaluj poprawki i ustal datę migracji. | 9 stycznia 2029 |
| Przejdź do [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | Dostawca obsługuje 2022 i nie certyfikował jeszcze 2025. | 14 października 2031 |
| Oceń [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | Obciążenie, sprzęt i dostawca obsługują nowszą wersję lub planujesz nowe wdrożenie. | 14 listopada 2034 |

[Daty obsługi systemu Windows Server opublikowane przez Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

__________________________________________________________________________________

### Ulepszone funkcje bezpieczeństwa

Jednym z kluczowych powodów uaktualnienia do systemu Windows Server 2022 są jego ulepszone funkcje zabezpieczeń. [Osłonięte maszyny wirtualne](https://learn.microsoft.com/en-us/windows-server/security/guarded-fabric-shielded-vm/guarded-fabric-and-shielded-vms) są dostępne już w Server 2019. W przypadku kontenerów Windows wersja 2022 pozwala uwierzytelniać grupowe zarządzane konta usług (gMSA) na hostach poza domeną za pomocą przenośnej tożsamości.

Windows Server 2022 domyślnie włącza TLS 1.3 na poziomie protokołu. Aplikacje również muszą go obsługiwać. Ochrona Secured-core zależy od zgodnego sprzętu, oprogramowania układowego, sterowników i konfiguracji. Zobacz [nowości w Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

[Microsoft Defender dla punktu końcowego](https://learn.microsoft.com/en-us/defender-endpoint/onboard-server), dawniej Defender ATP, wykrywa zagrożenia i wspiera reakcję w wersjach 2019 i 2022. Dołącz kwalifikujące się serwery do usługi.

__________________________________________________________________________________

### Ulepszone zarządzanie i automatyzacja

Centralna konsola [Windows Admin Center](https://learn.microsoft.com/en-us/windows-server/manage/windows-admin-center/plan/installation-options) obsługuje również Server 2019. Platforma ta ułatwia administratorom zarządzanie i monitorowanie serwerów, a także wykonywanie typowych zadań, takich jak tworzenie i wdrażanie maszyn wirtualnych. Na Server 2022 pokazuje także stan Secured-core i pozwala włączyć obsługiwane funkcje.

Automatyzuj aktualizacje i kopie zapasowe w obu wersjach, aby ograniczyć pracę ręczną i ujednolicić operacje. Ta ulepszona automatyzacja może zaoszczędzić firmom czas i pieniądze, ponieważ zmniejsza potrzebę ręcznej interwencji i zapewnia, że krytyczne zadania są wykonywane konsekwentnie i skutecznie. Przetestuj aktualizacje, kopie i odtwarzanie na wersji docelowej.

__________________________________________________________________________________

### Ulepszona wydajność i skalowalność

Microsoft podaje maksymalnie 48 TB pamięci i 2048 rdzeni logicznych dla Server 2022 na obsługiwanym sprzęcie. Są to limity hosta. Zmierz przepustowość i opóźnienie własnego obciążenia przed założeniem poprawy wydajności.

W Hyper-V na Server 2019 Microsoft podaje do 240 procesorów wirtualnych na maszynę drugiej generacji, a na Server 2022 do 1024. Oba hosty obsługują do 1024 uruchomionych maszyn wirtualnych na serwer. Przed doborem sprzętu sprawdź [limity Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/maximum-scale-limits) i systemu gościa.

__________________________________________________________________________________

## Sprawdź ścieżkę według roli i typu wdrożenia

Dla serwera poza klastrem Microsoft przewiduje bezpośrednie uaktualnienie w miejscu z 2019 do 2022 lub 2025 przy użyciu nośnika instalacyjnego. Sprawdź rolę, edycję, typ instalacji i język w [tabeli uaktualnień](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

Uaktualnienie kroczące systemu operacyjnego klastra pracy awaryjnej przechodzi o jedną wersję naraz, z 2019 do 2022, a potem do 2025. Odpowiednią procedurę znajdziesz w [tabeli ról i funkcji](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features). Stosuj uaktualnienia kroczące tylko do kwalifikujących się obciążeń, takich jak klastrowany Hyper-V lub skalowalny serwer plików. W klastrach pracy awaryjnej na Azure Local użyj Lifecycle Manager.

Tabela ról wskazuje możliwość uaktualnienia w miejscu oraz migracji serwera DNS, DHCP i serwera sieci Web (IIS). Wybierz migrację, jeśli rola ma trafić na innego hosta.

Dla Active Directory Domain Services Microsoft zaleca [dodanie nowego kontrolera domeny i obniżenie roli starego](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). W przypadku maszyny wirtualnej Azure zastosuj [procedurę uaktualnienia maszyny wirtualnej Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) i sprawdź wymaganie dotyczące dysków zarządzanych.

## Wnioski

Server 2022 udostępnia dodatkowe funkcje zabezpieczeń, zarządzania i pojemności. Porównaj je z wymaganiami aplikacji i przygotuj procedurę odtwarzania.

Najpierw oceń 2025 dla zgodnych systemów. Użyj 2022, jeśli wymaga tego zgodność. Wyznacz termin zakończenia każdego wyjątku dla 2019. Przed zaplanowaniem zmiany potwierdź ścieżkę, przetestuj odtwarzanie i zapisz kryteria wycofania zmiany.
