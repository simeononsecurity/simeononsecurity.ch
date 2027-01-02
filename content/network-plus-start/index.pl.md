---
title: "Kurs CompTIA Network+ N10-009 i ćwiczenia z diagnozowania usterek sieci"
date: 2023-07-28
toc: true
draft: false
description: "Ćwicz diagnostykę N10-009 z kolejnymi laboratoriami, finałem z trzema usterkami, zapisami poleceń i ćwiczeniem trasy powrotnej IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Sieci komputerowe", "Kurs certyfikacyjny"]
tags: ["CompTIA Network+", "N10-009", "laboratorium sieciowe", "koncepcje sieci", "implementacja sieci", "eksploatacja sieci", "bezpieczeństwo sieci", "rozwiązywanie problemów z siecią", "przygotowanie do egzaminu"]
course_landing: true
course_keywords: ["rozwiązywanie problemów z siecią"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "Kreskówkowa ilustracja osoby trzymającej odznakę certyfikacji Network+, otoczonej urządzeniami sieciowymi i kablami, symbolizująca kurs Network+ Mastery."
coverCaption: "Rozwijaj swoją karierę w sieciach komputerowych"
---

**Egzamin N10-009 obejmuje pięć dziedzin.** Przed zapisaniem się na egzamin sprawdź każdy temat w oficjalnych celach egzaminacyjnych. Ten kurs to przewodnik do nauki, a nie zamiennik praktyki konfiguracyjnej pod nadzorem.

| Dziedzina | Waga | Zakres nauki |
|---|---:|---|
| **Koncepcje sieci** | 23% | Protokoły, adresowanie, porty i architektura |
| **Implementacja sieci** | 20% | Routing, przełączanie, sieci bezprzewodowe i instalacja fizyczna |
| **Eksploatacja sieci** | 19% | Monitorowanie, dokumentacja, usługi i odzyskiwanie |
| **Bezpieczeństwo sieci** | 14% | Dostęp, segmentacja, utwardzanie i zagrożenia |
| **Rozwiązywanie problemów z siecią** | 24% | Metoda, izolowanie usterek, narzędzia i dowody |

## Zasoby

Aktualne nazwy tematów znajdziesz w dokumencie [N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652). Poniższe łącze AzureEdge prowadzi do wersji 4.0.

- [Wskazówki dotyczące zdawania egzaminów CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Test praktyczny Network+](/network-plus-practice-test/)
- [Oficjalne cele egzaminu Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Filmy Professor Messer o Network Plus](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Dodatkowe materiały do nauki](/recommendations/learning_resources/)

## Dziedzina 1: Koncepcje sieci (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="Przejrzysty graf przedstawiający połączone węzły sieci i warstwy modelu OSI wraz z ich funkcjami. Każda warstwa ma własny kolor i etykietę, co tworzy wizualny przewodnik po warstwach i ich wzajemnych relacjach." caption="Przechodzenie przez warstwy sieci: wizualny przewodnik po podstawach modelu OSI." >}}

### [śledzenie pakietów OSI i sieci wirtualne](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#wprowadzenie-do-podstaw-sieci}

- Wprowadzenie do znaczenia podstaw sieci
- Omówienie modelu OSI i koncepcji enkapsulacji
- Poznanie topologii sieci i ich cech
- Szczegółowe wyjaśnienie siedmiu warstw modelu OSI
- Funkcje, protokoły i przykłady związane z każdą warstwą
- Podkreślenie roli enkapsulacji w transmisji danych
- Poznanie różnych topologii: magistrali, gwiazdy, pierścienia, siatki i hybrydowej
- Zalety, wady i zastosowania każdej topologii
- Omówienie wpływu topologii na wydajność sieci i odporność na usterki
- Porównanie sieci LAN, WAN, MAN, PAN i WLAN
- Zrozumienie zasięgu i typowych zastosowań każdego typu sieci
- Rozróżnienie sieci klient-serwer i sieci równorzędnych
- Śledzenie ICMP i HTTP przez router, sprawdzenie naprawy łącza i porównanie nowoczesnych projektów sieci

[Znajdź nieprawidłowe przypisanie VLAN](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Sprawdź, co chroni tunel GRE (cele 1.4 i 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Kable, złącza i adresowanie IP (po angielsku)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#kable-złącza-i-adresowanie-ip}

- Omówienie typów kabli i ich właściwego zastosowania
- Wyjaśnienie złączy, standardów zarabiania i typów światłowodów
- Konfiguracja podsieci i zrozumienie schematów adresowania IP

### [Porty, protokoły i usługi sieciowe (po angielsku)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#porty-protokoły-i-usługi-sieciowe}

- Wyjaśnienie typowych portów i protokołów oraz ich zastosowań
- Wprowadzenie do szyfrowanych alternatyw dla bezpiecznej komunikacji
- Zrozumienie typów protokołu IP oraz połączeń zorientowanych na połączenie i bezpołączeniowych

### [Usługi sieciowe, DHCP, DNS i bezpieczny czas](/network-plus/network-services-connectivity-options-architecture/) {#usługi-sieciowe-opcje-łączności-i-architektura}

- Poznanie usług DHCP, DNS i NTP oraz ich działania
- [Porównanie zapisów klienta, przekaźnika i serwera przy nieudanej dzierżawie DHCP](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Sprawdź aktualność, odchyłkę i uwierzytelnienie próbki czasu](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Sprawdź DNSSEC przez szyfrowane połączenie](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Zdiagnozuj zapisaną w pamięci negatywną odpowiedź DNS](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Zrozumienie podstawowej architektury sieci korporacyjnej i centrów danych
- Podsumowanie koncepcji chmury i opcji łączności
- Wyjaśnienie typów połączeń w sieciach pamięci masowej
- Omówienie technologii Fibre Channel, FCoE i iSCSI

### [Przetwarzanie w chmurze i koncepcje infrastruktury (po angielsku)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#przetwarzanie-w-chmurze-i-koncepcje-infrastruktury}

- Zrozumienie modeli wdrożenia: publiczny, prywatny, hybrydowy i wspólnotowy
- Wyjaśnienie modeli usług: SaaS, IaaS, PaaS i DaaS
- Wprowadzenie do infrastruktury jako kodu i jej znaczenia w automatyzacji
- Poznanie wpływu chmury i współdzielenia zasobów na bezpieczeństwo
- Zrozumienie elastyczności i skalowalności w sieciach
- Podkreślenie znaczenia środków bezpieczeństwa sieci


## Dziedzina 2: Implementacja sieci (20%)

{{< figure src="network-devices-management.webp" alt="Technik sieciowy obsługuje panel sterowania z różnymi urządzeniami sieciowymi, takimi jak routery, przełączniki i punkty dostępu. Podłącza kable, konfiguruje ustawienia i optymalizuje wydajność sieci. Urządzenia mają etykiety i kolory ułatwiające rozpoznanie." caption="Panowanie nad siecią: sprawne zarządzanie urządzeniami sieciowymi." >}}

### [Wprowadzenie do urządzeń sieciowych (po angielsku)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#wprowadzenie-do-urządzeń-sieciowych}

- Omówienie urządzeń sieciowych i ich ról
- Wyjaśnienie działania przełączników warstwy 2, routerów, koncentratorów, punktów dostępu i innych urządzeń
- Porównanie różnych urządzeń sieciowych i ich funkcji

### [Technologie i koncepcje routingu](/network-plus/routing-technologies-concepts/)

- [Sprawdź opóźnienie w kolejce wyjściowej](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Zrozumienie dynamicznych protokołów routingu: RIP, OSPF, EIGRP, BGP
- Wyjaśnienie protokołów stanu łącza, wektora odległości i hybrydowych
- Konfiguracja i stosowanie routingu statycznego oraz tras domyślnych

### [Kolejki QoS, kształtowanie i ograniczanie ruchu (po angielsku)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#zarządzanie-przepustowością-i-qos}

- [Oblicz zaległość w kolejce podczas skoku ruchu i wybierz sposób ograniczania szybkości (po angielsku)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Wprowadzenie do zarządzania przepustowością i kształtowania ruchu
- Wyjaśnienie zasad i technik jakości usług (QoS)
- Wdrożenie QoS do priorytetyzacji ruchu sieciowego

### [Funkcje i konfiguracja przełączania Ethernet (po angielsku)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#funkcje-i-konfiguracja-przełączania-ethernet}

- Konfiguracja i wdrażanie sieci VLAN oraz Voice VLAN
- Wyjaśnienie konfiguracji portów, tagowania i agregacji łączy
- Wdrożenie bezpieczeństwa portów, mirroringu i ramek jumbo

### [Powiązania ARP i sprawdzanie konfliktów IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#protokół-arp-i-protokół-wykrywania-sąsiadów-ndp}

- Zrozumienie ARP i jego roli w tłumaczeniu adresów IP na adresy MAC
- Wyjaśnienie protokołu wykrywania sąsiadów (NDP) w sieciach IPv6
- Rozwiązywanie typowych problemów związanych z ARP i NDP

[Porównaj dane ARP dla DHCP i adresów statycznych](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Sprawdź przywrócenie łączności po konflikcie adresów IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Standardy i technologie sieci bezprzewodowych](/network-plus/network-plus-course-wireless-standards-technologies/)

- Poznanie standardów 802.11: a, b, g, n, ac, ax
- Częstotliwości, zasięg i łączenie kanałów w sieciach bezprzewodowych
- Omówienie typów anten, standardów szyfrowania i konfiguracji SSID

### [Technologie komórkowe i komunikacja bezprzewodowa (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#technologie-komórkowe-i-komunikacja-bezprzewodowa}

- Zrozumienie technologii komórkowych: CDMA, GSM, LTE, 3G, 4G, 5G
- Poznanie koncepcji MIMO i MU-MIMO w komunikacji bezprzewodowej
- Analiza rozwoju i skutków sieci komórkowych


## Dziedzina 3: Eksploatacja sieci (19%)

{{< figure src="network-performance-monitoring.webp" alt="Centrum operacji sieciowych (NOC) z wieloma ekranami pokazującymi metryki wydajności w czasie rzeczywistym, logi i dane z czujników środowiskowych. Technicy monitorują wydajność sieci i reagują na problemy. NOC jest uporządkowane i wyposażone w zaawansowane narzędzia monitorowania." caption="Optymalizacja wydajności sieci: wewnątrz centrum operacji sieciowych (NOC)." >}}

### [Monitorowanie i zarządzanie wydajnością (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#monitorowanie-i-zarządzanie-wydajnością}
- Wprowadzenie do metryk wydajności i czujników
- Zrozumienie metryk wydajności urządzeń i obudów
- Monitorowanie temperatury, użycia procesora i pamięci
- Metryki sieci: przepustowość, opóźnienie i jitter
- Omówienie SNMP (protokół zarządzania siecią)
- Wykorzystanie trapów, OID i MIB do monitorowania

### [Logi sieciowe i rejestrowanie zdarzeń (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#logi-sieciowe-i-rejestrowanie-zdarzeń}
- Znaczenie logów urządzeń sieciowych
- Przegląd logów i jego znaczenie
- Typy logów: logi ruchu, logi audytu, syslog
- Poziomy rejestrowania i poziomy ważności
- Statystyki i stan interfejsów oraz ich interpretacja
- Monitorowanie błędów i alertów interfejsów

### [Czynniki środowiskowe i czujniki (po angielsku)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#czynniki-środowiskowe-i-czujniki}
- Monitorowanie czynników środowiskowych: temperatury, wilgotności, zasilania
- Znaczenie monitorowania zalania i jego wpływu na sieć
- Wartości bazowe i ich znaczenie w monitorowaniu sieci
- Omówienie danych NetFlow w analizie sieci
- Śledzenie czasu działania sieci i przestojów

### [Plany, procedury i polityki (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#plany-procedury-i-polityki}
- Wprowadzenie do planów i procedur w eksploatacji sieci
- Zarządzanie zmianami i jego rola w utrzymaniu stabilności sieci
- Plan reagowania na incydenty, plan odtwarzania po awarii i plan ciągłości działania
- Cykl życia systemu i jego wpływ na eksploatację sieci
- Standardowe procedury operacyjne (SOP) w zarządzaniu siecią

### [Dokumentacja i polityki (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#dokumentacja-i-polityki}
- Znaczenie dokumentów i polityk organizacji
- Omówienie typowej dokumentacji: diagramów sieci, schematów okablowania
- Raporty z przeglądu obiektu oraz raporty z audytu i oceny
- Konfiguracje bazowe i ich rola w zarządzaniu siecią
- Zrozumienie typowych umów: NDA, SLA, MOU

### [Dostępność i odporność sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#dostępność-i-odporność-sieci}
- Wyjaśnienie koncepcji wysokiej dostępności (HA) i odtwarzania po awarii (DR)
- Równoważenie obciążenia i jego rola w zapewnianiu dostępności sieci
- Wielościeżkowość i zespolenie kart sieciowych dla nadmiarowości
- Nadmiarowy sprzęt i klastry dla większej odporności sieci
- Wsparcie obiektów i infrastruktury dla czasu działania sieci

### [Kopia zapasowa i odtwarzanie (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#kopia-zapasowa-i-odtwarzanie}
- Znaczenie kopii zapasowej i odtwarzania urządzeń sieciowych
- Tworzenie kopii i odtwarzanie stanu oraz konfiguracji urządzeń
- Zrozumienie typów lokalizacji odtworzeniowych: zimna, ciepła, gorąca i chmurowa
- Wdrażanie mechanizmów nadmiarowości i wysokiej dostępności (HA)
- MTTR, MTBF, RTO i RPO w eksploatacji sieci

## Dziedzina 4: Bezpieczeństwo sieci (14%)

{{< figure src="network-security-administration.webp" alt="Administrator sieci konfiguruje zaporę sieciową, wdraża listy kontroli dostępu (ACL) i zarządza aktualizacjami poprawek oraz oprogramowania układowego na urządzeniach sieciowych. Pracuje starannie, aby zwiększyć bezpieczeństwo sieci i chronić ją przed podatnościami." caption="Wzmacnianie bezpieczeństwa sieci: czujność administratora w działaniu." >}}

### [Techniki utwardzania sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#techniki-utwardzania-sieci}
- Wprowadzenie do utwardzania sieci
- Najlepsze praktyki utwardzania sieci
- Zabezpieczanie SNMP (protokół zarządzania siecią)
- Wdrażanie RA Guard
- Konfiguracja bezpieczeństwa portów i dynamicznej inspekcji ARP
- Ograniczanie ruchu płaszczyzny sterowania i prywatne sieci VLAN

### [Bezpieczeństwo fizyczne i jego znaczenie (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#bezpieczeństwo-fizyczne-i-jego-znaczenie}
- Zrozumienie znaczenia bezpieczeństwa fizycznego
- Wdrażanie najlepszych praktyk bezpieczeństwa fizycznego
- Zabezpieczanie portów przełącznika i wyłączanie niepotrzebnych usług
- Zmiana domyślnych haseł i wymuszanie złożoności haseł
- Wdrażanie DHCP snooping i zmiana domyślnej sieci VLAN

### [Zarządzanie poprawkami i oprogramowaniem układowym (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#zarządzanie-poprawkami-i-oprogramowaniem-układowym}
- Znaczenie zarządzania poprawkami i oprogramowaniem układowym w bezpieczeństwie sieci
- Najlepsze praktyki zarządzania poprawkami i aktualizacjami oprogramowania układowego
- Konfiguracja list kontroli dostępu i dostępu opartego na rolach
- Zrozumienie reguł zapory oraz odrzucania domyślnego i jawnego
- Zagadnienia bezpieczeństwa sieci bezprzewodowych i najlepsze praktyki

### [Bezpieczeństwo sieci bezprzewodowych i dostęp IoT](/network-plus/network-plus-course-wireless-security-iot-access/)
- Wdrażanie filtrowania MAC i właściwego rozmieszczenia anten
- Ustawianie odpowiednich poziomów mocy dla sieci bezprzewodowych
- Konfiguracja izolacji klientów bezprzewodowych i izolacji sieci gościnnej
- Zrozumienie kluczy współdzielonych (PSK) i protokołu EAP (rozszerzalny protokół uwierzytelniania)
- Poznanie geofencingu i portalu przechwytującego dla lepszego bezpieczeństwa sieci bezprzewodowej
- Zagadnienia dostępu IoT i zabezpieczania urządzeń IoT

### [Metody wykrywania i zapobiegania (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#metody-wykrywania-i-zapobiegania}
- Poznanie różnych metod wykrywania zagrożeń w bezpieczeństwie sieci
- Wdrażanie wykrywania opartego na kamerach i wykrywania ruchu
- Wykorzystanie tagów zasobów i mechanizmów wykrywania manipulacji
- Szkolenie pracowników i jego rola w zapobieganiu
- Wdrażanie sprzętu kontroli dostępu, takiego jak czytniki kart i biometria
- Znaczenie zamykania szaf rack, szaf i przedsionków kontroli dostępu

### [Utylizacja i czyszczenie zasobów (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#utylizacja-i-czyszczenie-zasobów}
- Najlepsze praktyki utylizacji zasobów w bezpieczeństwie sieci
- Wykonywanie przywracania ustawień fabrycznych i czyszczenie konfiguracji
- Czyszczenie urządzeń przed utylizacją w celu ochrony danych
- Właściwe metody bezpiecznej utylizacji zasobów sieciowych


## Dziedzina 5: Rozwiązywanie problemów z siecią (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="Technik sieciowy używa narzędzi diagnostycznych, takich jak tester kabli i laptop z oprogramowaniem sieciowym, aby diagnozować i usuwać problemy z łącznością. Wokół stoją szafa rack i kable." caption="Rozwiązywanie problemów z siecią w praktyce: technik usuwa problemy z łącznością." >}}

### [Metodyka rozwiązywania problemów z siecią](/network-plus/network-troubleshooting-methodology/)

- Wprowadzenie do rozwiązywania problemów z siecią
- Zidentyfikuj problem: zbierz informacje, zapytaj użytkowników i określ objawy
- Ustal teorię prawdopodobnej przyczyny: rozważ wiele podejść i wykorzystaj model OSI
- Sprawdź teorię, aby określić przyczynę: potwierdź lub odrzuć teorie
- Ustal plan działania: rozwiąż problem i wskaż możliwe skutki
- Wdróż rozwiązanie lub eskaluj: napraw problem albo eskaluj według potrzeb
- Zweryfikuj pełne działanie systemu: upewnij się, że problem zniknął, i wdróż środki zapobiegawcze
- Udokumentuj ustalenia, działania, wyniki i wnioski. Przed zamknięciem zgłoszenia sprawdź, czy użytkownik ukończył pierwotne zadanie.
- [Zaplanuj naprawę z możliwością wycofania zmiany](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Rozwiązywanie problemów z łącznością kablową (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#rozwiązywanie-problemów-z-łącznością-kablową}
- Typowe zagadnienia kabli: przepustowość, szybkość i odległość
- Zrozumienie kabli ekranowanych i nieekranowanych, kabli plenum i kabli do pionów
- Zastosowania kabli: kable rollover i konsolowe, kable krosowane oraz Power over Ethernet
- Rozwiązywanie typowych problemów z kablami: tłumienie, zakłócenia, błędne zarobienie, uszkodzone porty, przerwy i zwarcia
- Niezbędne narzędzia do kabli: zaciskarka, narzędzie uderzeniowe, generator tonu, tester kabli i inne

### [Narzędzia sieciowe, przywracanie bramy i sąsiedzi](/network-plus/network-plus-course-network-software-tools-commands/) {#narzędzia-i-polecenia-sieciowe}
- Poznanie podstawowych narzędzi sieciowych: analizator Wi-Fi, analizator protokołów, tester prędkości łącza i inne
- Zrozumienie narzędzi wiersza poleceń: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert i inne
- Podstawowe polecenia platform sieciowych do diagnostyki: `show interface`, `show config`, `show route` i inne. Przed wykonaniem polecenia sprawdź jego składnię w systemie operacyjnym urządzenia.
- Zagadnienia przy korzystaniu z narzędzi i poleceń: przegląd konfiguracji urządzeń, tabele routingu i inne
[Sprawdź, który przełącznik jest podłączony do łącza nadrzędnego](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Rozwiązywanie ogólnych problemów sieciowych (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#rozwiązywanie-ogólnych-problemów-sieciowych}
- Typowe problemy sieciowe: kolizje, burze rozgłoszeniowe, zduplikowane adresy MAC i IP, asymetryczny routing i inne
- Techniki dla konkretnych problemów: pętle przełączania, pętle routingu, problemy z serwerem DHCP i inne
- Zagadnienia wydajności sieci i wartości bazowe
- Rozwiązywanie problemów związanych z bezpieczeństwem: ustawienia zapory, zablokowane usługi, porty i adresy oraz inne
- Zagadnienia DNS, NTP, BYOD i funkcji licencjonowanych

## Stopniowe laboratorium N10-009

Korzystaj z **Cisco Packet Tracer** w najnowszej stabilnej wersji niebędącej wersją beta, udostępnianej przez Cisco Networking Academy. Środowisko bazowe wykorzystuje wyłącznie wbudowane urządzenia Packet Tracer. Pobieranie obrazu IOS nie jest potrzebne. Trzymaj projekt odizolowany od sieci produkcyjnych.

**Wymagania wstępne:** komputer obsługiwany przez bieżącą wersję Packet Tracer, bezpłatne konto Cisco Networking Academy oraz uprawnienia do instalowania oprogramowania i zapisywania plików projektu.

**Czas:** zaplanuj od 20 do 30 godzin na 29 punktów kontrolnych i 3 godziny na praktyczny egzamin końcowy.

### Topologia

```text
Chmura internetowa
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                   AP2 )) IOT1
```

- **R1** trasuje sieci VLAN kampusu i łączy się z R2 przez `10.255.0.0/30`.
- **R2** reprezentuje krawędź WAN. Jego interfejs loopback `198.51.100.1/32` reprezentuje zewnętrzny cel testowy.
- **SW1** i **SW2** używają dwóch łączy do późniejszych zadań z sieciami VLAN, drzewem rozpinającym i agregacją.
- **AP1** obsługuje SSID personelu w sieci VLAN 10. **AP2** obsługuje SSID IoT w sieci VLAN 40.
- **PC-A**, **PC-B**, **LAP1** i **IOT1** zapewniają punkty końcowe testów.
- **SRV1** jest podłączony do SW2 w sieci VLAN 30 pod adresem `10.10.30.10/24`. Udostępnia obsługiwane usługi Packet Tracer w miarę dodawania ich w lekcjach.

### Plan adresacji

| Segment | Prefiks IPv4 | Prefiks dokumentacyjny IPv6 | Brama |
|---|---|---|---|
| **VLAN 10 Użytkownicy** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` i `::1` |
| **VLAN 20 Głos** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` i `::1` |
| **VLAN 30 Serwery** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` i `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` i `::1` |
| **VLAN 99 Zarządzanie** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` i `::1` |
| **R1 do R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

Blok `2001:db8::/32` jest zarezerwowany do dokumentacji. Laboratorium używa go, aby uniknąć kolizji z rzeczywistymi przypisaniami IPv6.

Konfiguracja bazowa sprawdza łączność IPv4 z R2. Zarezerwowany adres tranzytowy IPv6 routera R2 skonfiguruj w opcjonalnym [ćwiczeniu z trasą powrotną IPv6 (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53), korzystając z osobnej kopii projektu.

### Legalne pobranie Packet Tracer

1. Utwórz konto Cisco Networking Academy lub użyj istniejącego.
2. Zapisz się na bezpłatny kurs Cisco [Kurs wprowadzający do Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000).
3. Pobierz najnowszy stabilny instalator niebędący wersją beta z tego kursu. Nie używaj luster, współdzielonych instalatorów ani obrazów IOS z zewnętrznych źródeł.
4. Zainstaluj pakiet dla swojego systemu operacyjnego, zaakceptuj licencję Cisco i zaloguj się.
5. Otwórz **Help > About**. Zapisz wersję w `00-environment.md`.

### Spis urządzeń

Dodaj te wbudowane urządzenia:

| Nazwa w laboratorium | Urządzenie Packet Tracer | Ilość |
|---|---|---:|
| **R1, R2** | router 2911 | 2 |
| **SW1, SW2** | przełącznik 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | dowolne bezprzewodowe urządzenie końcowe IoT | 1 |

### Dokładna mapa portów

| Port urządzenia | Port połączony | Rola |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Trasa tranzytowa |
| **R1 G0/1** | SW1 G0/1 | Trunk kampusowy 802.1Q |
| **SW1 G0/2** | SW2 G0/1 | Trunk przełącznikowy 802.1Q |
| **SW1 F0/1** | PC-A F0 | Dostęp do sieci VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | Dostęp do sieci VLAN 30 |
| **SW2 F0/2** | PC-B F0 | Dostęp do sieci VLAN 10 |
| **SW2 F0/3** | AP1 Port 0 | Dostęp personelu do sieci VLAN 10 |
| **SW2 F0/4** | AP2 Port 0 | Dostęp IoT do sieci VLAN 40 |
| **LAP1 Wireless0** | AP1 radio | Sieć bezprzewodowa personelu |
| **IOT1 wireless** | AP2 radio | Sieć bezprzewodowa IoT |

Używaj miedzianych kabli prostych do wszystkich połączeń przewodowych. Packet Tracer sam obsługuje krosowanie zależne od medium Ethernet w tych modelach urządzeń.

### Konfiguracja bazowa routera

Wprowadź tę konfigurację na R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Wprowadź tę konfigurację na R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Konfiguracja bazowa przełączników

Wprowadź ten wspólny blok na obu przełącznikach:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

Na SW1 wprowadź:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

Na SW2 wprowadź:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Konfiguracja punktów końcowych

Użyj **Desktop > IP Configuration** na każdym punkcie końcowym:

| Punkt końcowy | Adres IPv4 | Maska | Brama | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Otwórz kartę **Config** każdego punktu dostępu. Nadaj AP1 SSID `LAB-STAFF`, a AP2 SSID `LAB-IOT`. Wybierz WPA2-PSK, gdy jest dostępne. Utwórz klucz przeznaczony tylko do laboratorium i nie umieszczaj go na zgłaszanych zrzutach ekranu. Dołącz LAP1 do AP1, a IOT1 do AP2. Przypisz LAP1 adres `10.10.10.30/24`, a IOT1 adres `10.10.40.30/24` wraz z bramami ich sieci VLAN.

### Weryfikacja stanu bazowego

Uruchom:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Oczekiwane fakty:

- Interfejsy R1 G0/0 i G0/1 pokazują `up/up`.
- R1 wyświetla trasy połączone dla wszystkich pięciu sieci VLAN oraz `10.255.0.0/30`.
- SW1 i SW2 wyświetlają sieci VLAN 10, 20, 30, 40 i 99.
- Trunki przepuszczają wszystkie pięć sieci VLAN.
- PC-A osiąga swoją bramę, SRV1 i interfejs loopback R2.
- Trasa do `198.51.100.1` przechodzi przez `10.10.10.1` i `10.255.0.2`.

Zapisz plik jako `network-plus-n10-009-baseline.pkt`. Następnie zapisz drugą kopię dla każdego punktu kontrolnego. Nie edytuj pliku bazowego.

### Ograniczenia Packet Tracer i ścieżka dostarczonych dowodów

Packet Tracer nie odwzorowuje każdej technologii z N10-009. Wykonuj pracę w Packet Tracer tylko tam, gdzie wybrane urządzenie obsługuje dane polecenie lub usługę. W pozostałych przypadkach korzystaj z wypełnionych przykładowych dowodów w odpowiedniej lekcji.

| Temat | Ścieżka w kursie |
|---|---|
| **Mapy kabli, poziomy optyczne, OTDR, budżety PoE** | Przeanalizuj dostarczone dowody warstwy fizycznej. Nie twierdź, że wykonano symulowany pomiar. |
| **Temperatura, wilgotność, woda, zasilanie i NetFlow** | Przeanalizuj dostarczone próbki w stylu CSV i progi. |
| **LTE, 5G, rzeczywiste pomiary RF** | Przeanalizuj dostarczone dane radiowe i z badań. |
| **IAM w chmurze, rozliczenia, łączność bezpośrednia** | Użyj lokalnego projektu na papierze i dostarczonego pliku testowego polityki tras. Konto w chmurze i opłaty nie są potrzebne. |
| **SNMPv3, NTS, PTP, syslog TLS, zaawansowany RADIUS** | Użyj dostarczonych zapisów poleceń i próbek zdarzeń, gdy Packet Tracer nie ma danej funkcji. |
| **VRRP, równoważenie obciążenia, klastry, zasilanie, lokalizacje odtworzeniowe** | Użyj dostarczonego rekordu domeny awarii. W Packet Tracer uruchamiaj tylko przełączanie awaryjne łącza i trasy. |
| **Dostęp fizyczny, kamery, identyfikatory, utylizacja, awaria oprogramowania układowego** | Użyj fikcyjnych rekordów. Nie traktuj usunięcia projektu jako kontroli fizycznej ani czyszczenia nośników. |

### Konfiguracja stanu bazowego

1. Zbuduj dokładny spis urządzeń i mapę portów.
2. Zastosuj konfiguracje routerów i przełączników.
3. Zastosuj ustawienia punktów końcowych i sieci bezprzewodowej.
4. Uruchom każde polecenie weryfikacji stanu bazowego.
5. Napraw każdą niezgodność przed rozpoczęciem punktu kontrolnego 1.
6. Zapisz bazę tylko do odczytu i wyeksportuj konfiguracje urządzeń.

**Oczekiwane dowody stanu bazowego:** Każdy punkt końcowy osiąga swoją bramę. PC-A osiąga SRV1. R1 osiąga R2 pod `10.255.0.2`. Tabela MAC przełącznika pokazuje każdy podłączony punkt końcowy na oczekiwanym porcie dostępowym.

**Artefakt bazowy:** Zapisz `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt` i wyeksportowane konfiguracje. Zapisz nazwę i wersję symulatora.

### Zasady punktów kontrolnych

Każda lekcja tworzy numerowany artefakt. Każdy artefakt musi zawierać:

- **Zapis zmiany** z celem, dotkniętymi urządzeniami, ryzykiem i krokiem wycofania
- **Dowody przed** z polecenia, zrzutu, diagramu, licznika lub rekordu
- **Dowody usterki** z przydzielonej kontrolowanej awarii
- **Dowody odzyskania** po usunięciu usterki
- **Oświadczenie o uprzątnięciu** wskazujące przywrócony zrzut lub zachowaną zatwierdzoną zmianę

Punkt kontrolny jest zaliczony, gdy oczekiwane dowody się zgadzają, usterka jest zdiagnozowana na podstawie dowodów, usługa wraca po uprzątnięciu, a nazwany artefakt istnieje.

## Praktyczny egzamin końcowy

Zacznij od kopii `network-plus-n10-009-baseline.pkt`. Użyj tych trzech stałych usterek, aby uczący się nie potrzebował partnera:

1. Na SW2 wprowadź `interface g0/1` i `switchport trunk allowed vlan 10,20,40,99`.
2. Na PC-A otwórz **Desktop > IP Configuration** i zamień bramę domyślną na `10.10.10.254`.
3. Na R2 usuń `ip route 10.10.0.0 255.255.0.0 10.255.0.1` i dodaj `ip route 10.10.0.0 255.255.0.0 Null0`.

Wprowadzaj jedną usterkę naraz, nie czytając kroków naprawy poniżej. Zapisz każdą wadliwą kopię. Zdiagnozuj i napraw usterkę metodą z kursu.

1. Otwórz zgłoszenie i zapisz zakres, dotkniętych użytkowników, limity bezpieczeństwa i czas rozpoczęcia.
2. Narysuj oczekiwaną ścieżkę pakietu.
3. Zbierz dowody z interfejsów, sieci VLAN, tras, adresów, rozwiązywania nazw i usług.
4. Uszereguj co najmniej dwie teorie. Najpierw sprawdź teorię o najmniejszym wpływie.
5. Napraw każdą potwierdzoną przyczynę przez zapis zmiany.
6. Po naprawie zweryfikuj ruch użytkowników, ruch zarządzania, logi, czas i monitorowanie.
7. Przywróć czysty zrzut i powtórz podstawowe testy łączności.

**Zgłoś:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt` i `final-configs/`.

**Oczekiwane diagnozy:** Usterka 1 izoluje SRV1, a ruch sieci VLAN 10 nadal przechodzi przez trunk. Usterka 2 zatrzymuje PC-A poza jej lokalną podsiecią. Usterka 3 pozwala ruchowi opuścić R1, ale przerywa ścieżkę powrotną z R2.

**Kontrola naprawy:** Przywróć na SW2 listę dozwolonych sieci `10,20,30,40,99`, bramę PC-A do `10.10.10.1`, usuń trasę Null0 na R2 i przywróć `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Powtórz polecenia bazowe i porównaj wynik z `00-connectivity.txt`.

**Warunek zaliczenia:** Zidentyfikuj wszystkie trzy usterki, unikaj niepowiązanych zmian, zachowaj dowody przed i po, przywróć każdą wymaganą usługę, wyjaśnij każdą ścieżkę pakietu i wróć do dokładnego stanu bazowego.

### Praktyczny egzamin końcowy z gotowymi zapisami

Jeśli nie masz dostępu do symulatora lub nie możesz przechwycić pakietów, rozwiąż trzy zadania na podstawie **dostarczonych zapisów**. Każdy wiersz opisuje osobną próbę rozpoczętą od sprawnej konfiguracji bazowej. PC-A i PC-B należą do VLAN 10, a SRV1 do VLAN 30. Interfejs pętli zwrotnej znajduje się na R2. Zastosuj wiedzę z celów 2.1, 2.2, 5.1, 5.3 i 5.5. Zanim zajrzysz do diagnoz powyżej, zapisz dla każdej próby prawdopodobną usterkę, alternatywną hipotezę i jeden sposób weryfikacji.

| Próba | Obserwacje podczas awarii |
|---|---|
| **Próba A** | PC-A ma łączność z PC-B i własną bramą, ale nie z SRV1. Na SW1 lista dozwolonych sieci VLAN na łączu magistralnym obejmuje VLAN 30. Na SW2 lista obejmuje VLAN 10, 20, 40 i 99. Port dostępowy SRV1 jest aktywny w VLAN 30. |
| **Próba B** | PC-A ma łączność z PC-B i z bramą z konfiguracji bazowej po adresie IP. Na PC-A ustawiono inną bramę. W segmencie lokalnym widać zapytania ARP o skonfigurowaną bramę bez odpowiedzi. Próba połączenia z SRV1 po adresie IP kończy się niepowodzeniem na PC-A, a na PC-B się udaje. |
| **Próba C** | PC-A ma łączność z SRV1, a R1 z interfejsem pętli zwrotnej R2. R2 rejestruje żądanie echa z PC-A. Dla adresu PC-A router R2 wybiera trasę sumaryczną przez `Null0`. PC-A nie otrzymuje odpowiedzi. |

**Porównaj dane.** W próbie A wyniki wskazują na ograniczenie na łączu magistralnym, mimo że przenosi ono ruch VLAN 10. W próbie B prawdopodobną przyczyną jest błędna brama na PC-A. Prawidłowy router jest osiągalny bezpośrednio w sieci lokalnej. W próbie C żądanie dotarło do R2. Wybór trasy powrotnej powoduje odrzucenie odpowiedzi, więc w tej próbie problemem nie jest brak trasy do celu.

**Zweryfikuj każdą naprawę.** W próbie A oczekuj VLAN 30 na obu listach dozwolonych sieci oraz łączności PC-A i PC-B z SRV1. W próbie B brama na PC-A powinna odpowiadać konfiguracji bazowej, a SRV1 powinien być osiągalny z PC-A po adresie IP. W próbie C R2 powinien wybrać interfejs tranzytowy R1 jako następny skok do PC-A, a PC-A powinien odebrać odpowiedź z interfejsu pętli zwrotnej. Udany test po adresie IP potwierdza osiągalność celu. Jeśli dostęp do usługi po nazwie nadal nie działa, sprawdź osobno DNS i samą usługę.

**Prześlij zapisy.** Jeśli nie możesz wyeksportować przechwyconych pakietów, użyj pliku **`final-packet-evidence.txt`** zamiast **`final-captures.pcapng`**. Oznacz każdy fragment jako `supplied` (dostarczony) lub `observed` (zaobserwowany). Podaj punkt zbierania danych, kierunek ruchu, wynik i ograniczenia wnioskowania. Jeśli korzystasz wyłącznie z dostarczonych danych, narysuj topologię i zapisz oczekiwane wyniki po naprawie oraz przewidywaną konfigurację. Aby zaliczyć ćwiczenie, wyjaśnij wszystkie trzy usterki i opisz sposób sprawdzenia każdej naprawy wraz z oczekiwanym wynikiem. Oznacz przywrócenie usług i uporządkowanie migawek jako niesprawdzone, dopóki nie potwierdzisz obu czynności w symulatorze.

## Aktualny zakres egzaminu

Oficjalne cele N10-009 wymieniają pięć dziedzin: Koncepcje sieci 23%, Implementacja sieci 20%, Eksploatacja sieci 19%, Bezpieczeństwo sieci 14% i Rozwiązywanie problemów z siecią 24%. Przed rezerwacją egzaminu sprawdź dokument organizacji wydającej certyfikat.

- [Cele egzaminu CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele egzaminu CompTIA Network+ N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Prefiks dokumentacyjny IPv6, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Zakres numerowanych celów N10-009

Korzystaj z tej tabeli wraz z plikiem PDF w wersji 6.0 w sekcji „Aktualny zakres egzaminu”. Każdy odnośnik prowadzi do lekcji na podany temat. Sprawdź szczegółowe podpunkty w pliku PDF i zapisz, które przykłady wykraczają poza możliwości symulatora.

| Cel | Lekcje i zakres materiału |
|---|---|
| 1.1 Model odniesienia OSI | [Wprowadzenie do podstaw sieci](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Urządzenia, aplikacje i funkcje | [Wprowadzenie do urządzeń sieciowych (po angielsku)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Usługi sieciowe, opcje łączności i architektura](/network-plus/network-services-connectivity-options-architecture/), [Zarządzanie przepustowością i QoS (po angielsku)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Pojęcia i łączność w chmurze | [Przetwarzanie w chmurze i koncepcje infrastruktury (po angielsku)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Usługi sieciowe, opcje łączności i architektura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Porty, protokoły, usługi i rodzaje ruchu | [Porty, protokoły i usługi sieciowe (po angielsku)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Media transmisyjne i moduły nadawczo-odbiorcze | [Kable, złącza i adresowanie IP (po angielsku)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), [Rozwiązywanie problemów z łącznością kablową (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologie, architektury i rodzaje sieci | [Wprowadzenie do podstaw sieci](/network-plus/networking-fundamentals-osi-model-topologies-network-types/), [Usługi sieciowe, opcje łączności i architektura](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 Adresowanie sieci IPv4 | [Kable, złącza i adresowanie IP (po angielsku)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Współczesne środowiska sieciowe | [Przetwarzanie w chmurze i koncepcje infrastruktury (po angielsku)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Usługi sieciowe, opcje łączności i architektura](/network-plus/network-services-connectivity-options-architecture/), [Techniki utwardzania sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Technologie routingu | [Technologie i koncepcje routingu](/network-plus/routing-technologies-concepts/) |
| 2.2 Technologie i funkcje przełączania | [Funkcje i konfiguracja przełączania Ethernet (po angielsku)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Urządzenia i technologie bezprzewodowe | [Standardy i technologie sieci bezprzewodowych](/network-plus/network-plus-course-wireless-standards-technologies/), [Bezpieczeństwo sieci bezprzewodowych i dostęp IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Instalacje fizyczne | [Czynniki środowiskowe i czujniki (po angielsku)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/), [Bezpieczeństwo fizyczne i jego znaczenie (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Procesy i procedury organizacyjne | [Plany, procedury i polityki (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Dokumentacja i polityki (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), [Zarządzanie poprawkami i oprogramowaniem układowym (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Technologie monitorowania sieci | [Monitorowanie i zarządzanie wydajnością (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Logi sieciowe i rejestrowanie zdarzeń (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), [Narzędzia i polecenia sieciowe](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Zasady odtwarzania po awarii | [Dostępność i odporność sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/), [Kopia zapasowa i odtwarzanie (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 Usługi sieciowe IPv4 i IPv6 | [Usługi sieciowe, opcje łączności i architektura](/network-plus/network-services-connectivity-options-architecture/), [Protokół ARP i protokół wykrywania sąsiadów (NDP)](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), [Kable, złącza i adresowanie IP (po angielsku)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Metody dostępu do sieci i zarządzania nią | [Techniki utwardzania sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Bezpieczeństwo sieci bezprzewodowych i dostęp IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Narzędzia i polecenia sieciowe](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Podstawy bezpieczeństwa sieci | [Techniki utwardzania sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Bezpieczeństwo fizyczne i jego znaczenie (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Ataki sieciowe i ich skutki | [Bezpieczeństwo sieci bezprzewodowych i dostęp IoT](/network-plus/network-plus-course-wireless-security-iot-access/), [Techniki utwardzania sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Rozwiązywanie ogólnych problemów sieciowych (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Funkcje bezpieczeństwa i mechanizmy obrony sieci | [Techniki utwardzania sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Zarządzanie poprawkami i oprogramowaniem układowym (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), [Bezpieczeństwo sieci bezprzewodowych i dostęp IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Metodyka rozwiązywania problemów | [Metodyka rozwiązywania problemów z siecią](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Problemy z okablowaniem i interfejsami fizycznymi | [Rozwiązywanie problemów z łącznością kablową (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/), [Narzędzia i polecenia sieciowe](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Problemy z usługami sieciowymi | [Usługi sieciowe, opcje łączności i architektura](/network-plus/network-services-connectivity-options-architecture/), [Rozwiązywanie ogólnych problemów sieciowych (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Problemy z wydajnością | [Monitorowanie i zarządzanie wydajnością (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Rozwiązywanie ogólnych problemów sieciowych (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Dobór narzędzi lub protokołów | [Narzędzia i polecenia sieciowe](/network-plus/network-plus-course-network-software-tools-commands/), [Metodyka rozwiązywania problemów z siecią](/network-plus/network-troubleshooting-methodology/) |

### Dodatkowe powiązania podpunktów z wersji 6.0

Przy sprawdzaniu wymienionych punktów oficjalnego dokumentu w wersji 6.0 skorzystaj również z tych lekcji.

| Podpunkt celu | Odpowiednie lekcje |
|---|---|
| 3.2 Kopiowanie ruchu z portów i wersje SNMP | [Funkcje i konfiguracja przełączania Ethernet (po angielsku)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/), [Techniki utwardzania sieci (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 Sieci VPN bez klienta, z dzielonym i pełnym tunelem, hosty pośredniczące oraz zarządzanie w paśmie i poza nim | [Usługi sieciowe, opcje łączności i architektura](/network-plus/network-services-connectivity-options-architecture/), [Narzędzia i polecenia sieciowe](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Systemy pułapki i lokalizacja danych | [Metody wykrywania i zapobiegania (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Dokumentacja i polityki (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 Przeskakiwanie między sieciami VLAN, przeszukiwanie odpadów i podglądanie przez ramię | [Metody wykrywania i zapobiegania (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/), [Bezpieczeństwo fizyczne i jego znaczenie (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Roaming bezprzewodowy | [Standardy i technologie sieci bezprzewodowych](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Generator tonu i wizualny lokalizator uszkodzeń | [Rozwiązywanie problemów z łącznością kablową (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Zakres egzaminu próbnego

Podany bank pytań Network+ zawiera obecnie 68 pytań. Lekcje i tabele na tej stronie obejmują więcej tematów. Sam bank nie dowodzi pokrycia wszystkich celów N10-009. Użyj oficjalnych celów jako listy kontrolnej. Przy każdym temacie oznaczonym jako przerobiony zanotuj rozwiązany przykład lub decyzję diagnostyczną.
