---
title: "Kurs Network Plus: Odkrywanie usług sieciowych, opcji łączności i architektury"
date: 2023-07-04
toc: true
draft: false
description: "Odkryj funkcje usług DHCP, DNS i NTP, poznaj architekturę sieci korporacyjnych i centrów danych oraz poznaj koncepcje chmury i opcje łączności w celu zapewnienia płynnej komunikacji i zarządzania danymi."
genre: ["Technologia", "Tworzenie sieci", "Łączność", "Wymiana danych", "Architektura sieci", "Przetwarzanie w chmurze", "Usługi sieciowe", "DNS", "DHCP", "NTP"]
tags: ["usługi sieciowe", "opcje łączności", "architektura", "DHCP", "DNS", "NTP", "sieć korporacyjna", "sieć centrum danych", "koncepcje chmury", "łączność", "Architektura trójwarstwowa", "sieci definiowane programowo", "Architektura kręgosłupa i liści", "przepływy ruchu", "oddział", "Lokalne centrum danych", "kolokacja", "sieci pamięci masowej", "Fibre Channel over Ethernet", "iSCSI", "odkrywanie DHCP", "Zrozumienie DNS", "synchronizacja czasu w sieci", "Architektura sieci korporacyjnej", "Opcje łączności w chmurze", "Trójwarstwowa architektura sieci", "zalety sieci definiowanych programowo", "Architektura sieci typu spine i leaf", "łączność w chmurze dla oddziałów", "rodzaje sieci pamięci masowej"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Rysunkowa ilustracja przedstawiająca różne komponenty sieci i opcje łączności w chmurze"
coverCaption: "Odblokuj moc usług sieciowych i łączności w chmurze"
---

#### [Wróć do kursu Network+](/network-plus-start) {#click-here-to-return-to-the-network-plus-course-page}

## Wprowadzenie

W świecie sieci różne usługi, opcje łączności i ramy architektoniczne odgrywają kluczową rolę w ustanowieniu wydajnej i niezawodnej komunikacji. W tym artykule zbadamy trzy podstawowe usługi sieciowe, a mianowicie Dynamic Host Configuration Protocol (DHCP), Domain Name System (DNS) i Network Time Protocol (NTP). Zagłębimy się w ich funkcje, omówimy podstawową architekturę sieci korporacyjnych i centrów danych oraz przedstawimy przegląd koncepcji chmury i opcji łączności.

## DHCP: uproszczenie konfiguracji sieci

{{< youtube id="e6-TaH5bkjo" >}}

**Dynamic Host Configuration Protocol (DHCP)** to usługa sieciowa, która automatyzuje przypisywanie adresów IP i parametrów konfiguracji sieci do urządzeń podłączonych do sieci. Poprzez dynamiczne przypisywanie adresów IP, DHCP upraszcza proces konfiguracji sieci, szczególnie w środowiskach o dużej skali.

### Zakres i zakresy wykluczeń

Zakres DHCP definiuje zakres adresów IP, które mogą być przypisane do urządzeń. W ramach zakresu można zdefiniować zakresy wykluczeń, aby zarezerwować określone adresy IP do przypisania statycznego lub uniemożliwić ich dynamiczne przypisanie do urządzeń.

### Rezerwacja i przypisanie dynamiczne

DHCP umożliwia rezerwację określonych adresów IP dla urządzeń, które wymagają przypisania statycznego. Zapewnia to, że krytyczne urządzenia, takie jak serwery lub drukarki sieciowe, zawsze otrzymują ten sam adres IP.

Z drugiej strony, dynamiczne przypisywanie polega na przydzielaniu dostępnych adresów IP z zakresu DHCP urządzeniom żądającym łączności sieciowej. Przypisanie dynamiczne jest przydatne dla urządzeń, które nie wymagają stałego adresu IP.

### Czas dzierżawy i opcje zakresu

Gdy urządzenie uzyskuje adres IP z serwera DHCP, robi to na określony czas zwany czasem dzierżawy. Czas dzierżawy można dostosować do wymagań środowiska sieciowego. Ponadto opcje zakresu DHCP można skonfigurować w celu zapewnienia urządzeniom dodatkowych parametrów, takich jak adresy serwerów DNS i domyślne bramy.

### Przekaźnik DHCP i IP Helper/UDP Forwarding

W większych sieciach agenci przekazywania DHCP lub adresy pomocnicze IP są używane do przekazywania żądań i odpowiedzi DHCP między klientami DHCP a serwerami znajdującymi się w różnych podsieciach. Umożliwia to centralizację usług DHCP i zapewnia wydajną alokację adresów IP w wielu segmentach sieci.

## DNS: Tłumaczenie nazw na adresy IP

{{< youtube id="mpQZVYPuDGU" >}}

**System nazw domen (DNS)** jest krytyczną usługą sieciową, która tłumaczy czytelne dla człowieka nazwy domen na odpowiadające im adresy IP, umożliwiając urządzeniom lokalizację i komunikację między sobą w Internecie i innych sieciach.

### Typy rekordów i globalna hierarchia

DNS wykorzystuje różne typy rekordów do zarządzania różnymi typami informacji. Obejmują one:

- **Adres (A)**: Mapuje nazwę domeny na adres IPv4.
- **AAAA**: Mapuje nazwę domeny na adres IPv6.
- **Nazwa kanoniczna (CNAME)**: Zapewnia alias lub alternatywną nazwę dla istniejącej nazwy domeny.
- **Wymiana poczty (MX)**: Określa serwer pocztowy odpowiedzialny za przyjmowanie wiadomości e-mail dla domeny.
- **Start of authority (SOA)**: Zawiera informacje administracyjne o strefie DNS.
- **Pointer (PTR)**: Wykonuje odwrotne wyszukiwanie DNS, mapując adres IP na nazwę domeny.
- **Text (TXT)**: Przechowuje dowolne dane tekstowe powiązane z domeną.
- **Usługa (SRV)**: Określa lokalizację określonych usług w domenie.
- **Serwer nazw (NS)**: Wskazuje autorytatywne serwery DNS dla domeny.

Rekordy te są zorganizowane w globalnej hierarchii, począwszy od głównych serwerów DNS, które przechowują informacje o domenach najwyższego poziomu (np. .com, .org). Ta hierarchiczna struktura umożliwia wydajne i zdecentralizowane rozwiązywanie nazw domen.

### Wewnętrzny a zewnętrzny DNS i transfery stref

DNS można podzielić na wewnętrzny i zewnętrzny. Wewnętrzny DNS obsługuje rozpoznawanie nazw w prywatnej sieci organizacji, podczas gdy zewnętrzny DNS zarządza rozpoznawaniem publicznie dostępnych domen.

Transfery stref to mechanizmy używane do replikacji danych strefy DNS między autorytatywnymi serwerami nazw. Transfery te zapewniają spójne i aktualne informacje na wielu serwerach DNS.

### Buforowanie DNS i czas życia (TTL)

Buforowanie DNS poprawia wydajność poprzez przechowywanie ostatnio rozwiązanych mapowań nazw domen i adresów IP. Pamięć podręczna może istnieć na serwerach DNS, routerach, a nawet pojedynczych urządzeniach. Wartość TTL (Time to Live) powiązana z rekordami DNS określa, jak długo buforowane informacje pozostają ważne, zanim będą musiały zostać odświeżone z autorytatywnych serwerów DNS.

### Odwrotny DNS i wyszukiwanie rekursywne

Reverse DNS, znany również jako reverse lookup, to proces rozwiązywania adresu IP na odpowiadającą mu nazwę domeny. Wyszukiwanie rekursywne odnosi się do procesu zapytań DNS, w którym resolver DNS przechodzi przez hierarchię DNS, aby uzyskać adres IP powiązany z daną nazwą domeny.

## NTP: synchronizacja czasu sieciowego

**Network Time Protocol (NTP)** to protokół sieciowy, który zapewnia dokładną synchronizację czasu między urządzeniami i sieciami. Precyzyjna synchronizacja czasu jest niezbędna dla wielu funkcji sieciowych, w tym uwierzytelniania, rejestrowania i koordynacji między systemami.

### Stratum i źródła czasu

NTP działa w oparciu o hierarchiczny model zwany warstwą. Warstwa 0 reprezentuje najdokładniejsze źródło czasu, zwykle dostarczane przez zegary atomowe lub systemy satelitarne. Serwery warstwy 1 synchronizują swój czas ze źródłami warstwy 0 i tak dalej.

### Klienci i serwery

W infrastrukturze NTP klienci wysyłają zapytania do serwerów NTP w celu uzyskania dokładnych informacji o czasie. Serwery NTP utrzymują dokładne odniesienia czasowe i świadczą usługi synchronizacji dla klientów.

## Architektura sieci korporacyjnych i centrów danych

{{< youtube id="23H0nA-_4YE" >}}

Aby zapewnić wydajne i skalowalne operacje sieciowe, organizacje często wdrażają określone ramy architektoniczne. Dwie powszechnie stosowane architektury sieciowe to architektura trójwarstwowa oraz architektura typu spine and leaf.

### Architektura trójwarstwowa

Architektura trójwarstwowa składa się z następujących warstw:

1. **Rdzeń**: Warstwa rdzenia zapewnia szybką łączność między różnymi częściami sieci i służy jako szkielet dla transmisji danych.
2. **Warstwa dystrybucji/agregacji**: Warstwa dystrybucji agreguje połączenia z przełączników warstwy dostępu i zapewnia egzekwowanie zasad, filtrowanie i funkcje bezpieczeństwa.
3. **Access/Edge**: Warstwa dostępu łączy urządzenia użytkowników końcowych, takie jak komputery i telefony IP, z siecią.

Architektura ta zapewnia skalowalność, odporność na awarie i logiczną segmentację usług sieciowych.

### Software-Defined Networking

Software-Defined Networking (SDN) to podejście architektoniczne, które oddziela płaszczyznę sterowania, odpowiedzialną za podejmowanie decyzji w sieci, od płaszczyzny danych, odpowiedzialnej za przekazywanie danych. SDN składa się z następujących warstw:

1. **Warstwa aplikacji**: Warstwa ta obejmuje aplikacje i usługi sieciowe, które współdziałają z kontrolerem SDN.
2. **Warstwa sterowania**: Warstwa kontrolna składa się z kontrolera SDN, który zarządza zasadami sieciowymi i konfiguracją.
3. **Warstwa infrastruktury**: Warstwa infrastruktury obejmuje przełączniki sieciowe i routery, które przekazują pakiety danych zgodnie z instrukcjami kontrolera SDN.
4. **Płaszczyzna zarządzania**: Płaszczyzna zarządzania obsługuje zadania zarządzania siecią, takie jak monitorowanie, udostępnianie i bezpieczeństwo.

SDN oferuje elastyczność, scentralizowane zarządzanie i programowalność, umożliwiając organizacjom dostosowanie infrastruktury sieciowej do zmieniających się wymagań.

### Architektura kręgosłupa i liścia

Architektura Spine and Leaf to skalowalne rozwiązanie o wysokiej przepustowości dla sieci centrów danych. Składa się ona z następujących komponentów:

- **Software-Defined Network**: Architektura spine and leaf często wykorzystuje zasady SDN do scentralizowanej kontroli i programowalności.
- **Top-of-Rack Switching**: Każda szafa w centrum danych jest podłączona do przełącznika top-of-rack, który zapewnia łączność z serwerami i innymi urządzeniami.
- **Backbone**: Warstwa kręgosłupa składa się z szybkich przełączników, które łączą wszystkie przełączniki listkowe.
- **Przepływ ruchu**: W architekturze spine i leaf ruch odbywa się zarówno w kierunku północ-południe (między centrum danych a sieciami zewnętrznymi), jak i w kierunku wschód-zachód (między serwerami w centrum danych).

Architektura ta oferuje lepszą wydajność, skalowalność i odporność na błędy w środowiskach centrów danych.

## Koncepcje chmury i opcje łączności

Przetwarzanie w chmurze zrewolucjonizowało sposób, w jaki organizacje przechowują, przetwarzają i uzyskują dostęp do danych i aplikacji. Zrozumienie koncepcji chmury i opcji łączności ma kluczowe znaczenie dla wykorzystania zalet usług w chmurze.

### Oddział a lokalne centrum danych vs. kolokacja

{{< youtube id="-V2NJCS6qSE" >}}

Rozważając łączność w chmurze, organizacje muszą wybierać między różnymi opcjami wdrożenia, takimi jak:

- **Oddział**: Oddziały zazwyczaj łączą się z chmurą za pośrednictwem dedykowanych połączeń sieciowych, takich jak tunele MPLS lub VPN.
- **Lokalne centrum danych**: Lokalne centra danych mogą nawiązywać bezpośrednie połączenia z dostawcami usług w chmurze, umożliwiając bezpieczną łączność o niskich opóźnieniach.
- **Kolokacja**: Organizacje kolokujące swoją infrastrukturę w zewnętrznych centrach danych mogą wykorzystać opcje łączności centrum danych, takie jak bezpośrednie połączenia krzyżowe z dostawcami usług w chmurze.

Każda opcja wdrożenia ma unikalne względy dotyczące projektowania sieci, bezpieczeństwa i wydajności.

### Sieci pamięci masowej

{{< youtube id="prkPpAPm4lA" >}}

Sieci pamięci masowej (SAN) zapewniają wysokowydajną łączność pamięci masowej za pośrednictwem dedykowanych sieci. Sieci SAN obsługują różne typy połączeń, w tym:

- **Fibre Channel over Ethernet (FCoE)**: FCoE umożliwia transport ruchu pamięci masowej Fibre Channel przez sieci Ethernet, zmniejszając potrzebę oddzielnych sieci specyficznych dla pamięci masowej.
- **Fibre Channel**: Fibre Channel to szybki protokół pamięci masowej, który ułatwia szybkie i niezawodne przesyłanie danych między serwerami i urządzeniami pamięci masowej.
- **Internet Small Computer Systems Interface (iSCSI)**: iSCSI umożliwia dostęp do pamięci masowej na poziomie bloków za pośrednictwem sieci IP, co czyni go przystępną cenowo i elastyczną alternatywą dla Fibre Channel.

Sieci SAN mają krytyczne znaczenie dla aplikacji wymagających szybkiego i wolnego od opóźnień dostępu do zasobów pamięci masowej.

## Podsumowanie

Usługi sieciowe, opcje łączności i ramy architektoniczne stanowią podstawę nowoczesnej komunikacji i wymiany danych. DHCP upraszcza konfigurację sieci, DNS tłumaczy nazwy domen na adresy IP, a NTP zapewnia dokładną synchronizację czasu. Zrozumienie architektury sieci korporacyjnych i centrów danych, takich jak architektura trójwarstwowa oraz architektura kręgosłupa i liści, pomaga w projektowaniu skalowalnych i wydajnych sieci. Ponadto znajomość koncepcji chmury i opcji łączności umożliwia organizacjom podejmowanie świadomych decyzji dotyczących korzystania z usług w chmurze. Rozumiejąc te podstawowe pojęcia, administratorzy sieci mogą budować solidne i niezawodne infrastruktury sieciowe, które spełniają zmieniające się potrzeby firm.

## Cele egzaminu dotyczące usług IPv6 i ścieżek zarządzania

Hosty IPv6 tworzą adresy z ogłoszeń routera dzięki bezstanowej autokonfiguracji adresów (SLAAC). Zależnie od projektu również DHCPv6 dostarcza ustawienia. DNSSEC sprawdza pochodzenie i integralność danych DNS. DNS przez HTTPS i DNS przez TLS szyfrują transmisję między klientem a serwerem rozwiązującym nazwy, ale same nie gwarantują poprawności odpowiedzi. NTP synchronizuje zegary. Protokół precyzyjnego czasu zwiększa dokładność synchronizacji w obsługiwanych sieciach. Network Time Security uwierzytelnia wymianę NTP. Dobierz źródło czasu i ochronę do wymogów dokładności i zaufania.

VPN między lokalizacjami łączy sieci, a VPN klient-lokalizacja zapewnia dostęp użytkownikowi zdalnemu. Portal bez osobnego klienta działa w przeglądarce. Tunel dzielony kieruje ruch do wybranych celów przez VPN, pozostały przez łącze lokalne. Pełny tunel przekazuje routowany ruch klienta przez bramę VPN. Wskaż trasy, usługę DNS i zabezpieczenia dla każdego wariantu.

Do zarządzania służą SSH, interfejs graficzny, API lub konsola. Serwer pośredniczący zapewnia kontrolowany punkt wejścia. Zarządzanie w paśmie używa sieci produkcyjnej. Zarządzanie poza pasmem korzysta z osobnej drogi, przydatnej przy awarii produkcji, i wymaga własnej kontroli dostępu oraz monitorowania. Zapisz uprawnionych użytkowników i miejsce rejestracji zdarzeń dostępu.

## Odróżnij lokalne mapowania nazw od odpowiedzi DNS (cel 3.4)

Jedna stacja otwiera starą wersję strony, druga dociera do nowego serwera. Obie uzyskują oczekiwaną odpowiedź po bezpośrednim odpytaniu tego samego serwera rozwiązującego nazwy DNS. **Porównaj adres używany przez każdą aplikację z odpowiedzią serwera.**

Lokalny plik hosts przypisuje nazwom adresy na jednym komputerze. Zależnie od systemu i aplikacji wpis lokalny czasem ma pierwszeństwo przed DNS. Sprawdź plik, kolejność rozwiązywania nazw i pamięć podręczną aplikacji na wadliwej stacji. Bezpośrednie pytanie DNS omija część tych kroków.

Na papierze przypisz PC-A nieaktualny wpis hosts dla `app.lab.example`, a SRV1 bieżący rekord DNS. Wyjaśnij, dlaczego zmiana wspólnego rekordu zakłóciłaby pracę innych klientów. Po zatwierdzonej korekcie lokalnej sprawdź uzyskany adres i zawartość strony.

### Wyjaśnij nieaktualną odpowiedź DNS (cel 3.4)

Przeanalizuj na papierze planową migrację serwera. **Serwer podstawowy** ma aktualną strefę. **Serwer dodatkowy** otrzymuje kopię przez transfer strefy. Oba udzielają odpowiedzi autorytatywnych dla swojej strefy. **Serwer rekursywny** śledzi odesłania lub korzysta z pamięci podręcznej w imieniu klienta.

| Odpytywany serwer | Numer seryjny strefy | Odpowiedź dla usługi |
|---|---|---|
| Podstawowy | 42 | Nowy adres |
| Dodatkowy | 41 | Stary adres |
| Rekursywny, odpowiedź nieautorytatywna | Brak danych | Stary adres, do końca TTL zostało 90 sekund |

**Pierwsza kontrola.** Sprawdź replikację na serwer dodatkowy. Samo odświeżenie pamięci klienta pozostawi serwer autorytatywny ze starymi danymi. Gdy numery się zrównają, sprawdź obie odpowiedzi autorytatywne i ponów zapytanie do serwera rekursywnego po wygaśnięciu starego TTL. Osobno sprawdź A lub AAAA w strefie wyszukiwania do przodu i PTR w strefie odwrotnej. Zmiana jednej strefy nie aktualizuje automatycznie drugiej.

### Sprawdź domyślną trasę IPv6 (cel 3.4)

Klient dostaje adres IPv6 z DHCPv6 i odczytuje rekord AAAA serwera. Lokalny transfer działa, lecz brakuje trasy poza podsieć. Sprawdź ogłoszenie routera i **czas ważności routera**. Zero wyklucza nadawcę z grona routerów domyślnych. Sam przydział adresu przez DHCPv6 nie zapewnia bramy domyślnej. Przy SLAAC sprawdź też, czy ogłoszony prefiks zezwala na autonomiczną konfigurację.

### Wybierz drogę dostępu podczas awarii (cel 3.5)

Awaria routingu w produkcji odcina zwykły serwer pośredniczący. Przejście z interfejsu graficznego na SSH tą samą niesprawną trasą nie pomoże. Wybierz zatwierdzoną **konsolę poza pasmem** z niezależnym dostępem. Przed pracami zweryfikuj kontrole tożsamości i rejestrację sesji. Po przywróceniu routingu przetestuj zarządzanie w paśmie z serwera pośredniczącego i potwierdź wznowienie automatycznych kontroli przez API.

### Wybierz interfejs zarządzania (cel 3.5)

Użyj **SSH** do szyfrowanej sesji wiersza poleceń, **graficznego interfejsu użytkownika (GUI)** do interaktywnego podglądu stanu lub **interfejsu programowania aplikacji (API)** do powtarzalnych zapytań o zasoby. Lokalna **konsola** daje bezpośredni dostęp podczas awarii sieci. Zdalny serwer konsoli nadal wymaga sprawnej trasy do administratora. Sprawdź sieć zarządzania przed zaplanowaniem zdalnego odzyskiwania.

### Odróżnij rezerwacje od wykluczeń (cel 3.4)

Drukarka wymaga przewidywalnego adresu z DHCP. **Rezerwacja** wiąże adres z tożsamością klienta drukarki. Ręcznie skonfigurowany router nie korzysta z dzierżawy. Umieść jego adres poza pulą dynamiczną lub zastosuj **wykluczenie**. Sprawdź dzierżawę drukarki i porównaj oferowaną bramę i serwer DNS z zatwierdzonymi opcjami zakresu. Po wymianie karty sieciowej zweryfikuj identyfikator klienta przed zmianą zakresu.

## Referencje

- DHCP: [https://www.ietf.org/rfc/rfc2131.txt](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [https://www.ietf.org/rfc/rfc1035.txt](https://www.ietf.org/rfc/rfc1035.txt)
- NTP: [https://www.ietf.org/rfc/rfc958.txt](https://www.ietf.org/rfc/rfc958.txt)
- Koncepcje chmury: [https://aws.amazon.com/what-is-cloud-computing/](https://aws.amazon.com/what-is-cloud-computing/)
- [Aktualne cele egzaminu N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
