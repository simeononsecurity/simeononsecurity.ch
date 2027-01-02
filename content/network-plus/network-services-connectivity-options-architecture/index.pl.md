---
title: "CompTIA Network+ N10-009: DHCP, diagnostyka DNS i bezpieczny czas"
date: 2023-07-04
lastmod: 2027-01-02
toc: true
draft: false
description: "Diagnozuj awarie dzierżaw DHCP i negatywne odpowiedzi DNS w pamięci podręcznej. Sprawdzaj DNSSEC i źródła czasu z NTS."
genre: ["CompTIA Network+", "N10-009", "Sieci komputerowe", "Kurs certyfikacyjny"]
tags: ["CompTIA Network+", "N10-009", "Usługi sieciowe", "Laboratorium sieciowe", "Diagnostyka sieci", "Przygotowanie do egzaminu"]
cover: "/img/cover/A_cartoon_illustration_showcasing_various_networks.webp"
coverAlt: "Rysunkowa ilustracja przedstawiająca różne komponenty sieci i opcje łączności w chmurze"
coverCaption: "Odblokuj moc usług sieciowych i łączności w chmurze"
archive-genres: ["DHCP", "NTP", "Tworzenie sieci", "Usługi sieciowe", "Wymiana danych"]
archive-tags: ["Architektura kręgosłupa i liści", "Architektura sieci korporacyjnej", "Architektura sieci typu spine i leaf", "Architektura trójwarstwowa", "architektura", "Fibre Channel over Ethernet", "iSCSI", "kolokacja", "koncepcje chmury", "Lokalne centrum danych", "NTP", "oddział", "odkrywanie DHCP", "Opcje łączności w chmurze", "opcje łączności", "przepływy ruchu", "rodzaje sieci pamięci masowej", "sieci definiowane programowo", "sieci pamięci masowej", "sieć centrum danych", "sieć korporacyjna", "synchronizacja czasu w sieci", "Trójwarstwowa architektura sieci", "zalety sieci definiowanych programowo", "Zrozumienie DNS", "łączność w chmurze dla oddziałów"]
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Wróć do kursu Network+](/network-plus-start)

## Wprowadzenie

W świecie sieci różne usługi, opcje łączności i ramy architektoniczne odgrywają kluczową rolę w ustanowieniu wydajnej i niezawodnej komunikacji. W tym artykule zbadamy trzy podstawowe usługi sieciowe, a mianowicie Dynamic Host Configuration Protocol (DHCP), Domain Name System (DNS) i Network Time Protocol (NTP). Zagłębimy się w ich funkcje, omówimy podstawową architekturę sieci korporacyjnych i centrów danych oraz przedstawimy przegląd koncepcji chmury i opcji łączności.

## DHCP: uproszczenie konfiguracji sieci

{{< youtube id="e6-TaH5bkjo" >}}

**Dynamic Host Configuration Protocol (DHCP)** to usługa sieciowa, która automatyzuje przypisywanie adresów IP i parametrów konfiguracji sieci do urządzeń podłączonych do sieci. Poprzez dynamiczne przypisywanie adresów IP, DHCP upraszcza proces konfiguracji sieci, szczególnie w środowiskach o dużej skali.

### Zakres i zakresy wykluczeń

Zakres DHCP definiuje zakres adresów IP, które mogą być przypisane do urządzeń. W ramach zakresu można zdefiniować zakresy wykluczeń, aby zarezerwować określone adresy IP do przypisania statycznego lub uniemożliwić ich dynamiczne przypisanie do urządzeń.

### Rezerwacja i przypisanie dynamiczne

Rezerwacja DHCP wiąże adres z identyfikatorem klienta. Drukarka z rezerwacją nadal zgłasza żądanie dzierżawy. Wykluczenie pozostawia adres poza pulą dynamiczną dla urządzenia konfigurowanego ręcznie. Sprawdź dzierżawę przyznaną klientowi.

Z drugiej strony, dynamiczne przypisywanie polega na przydzielaniu dostępnych adresów IP z zakresu DHCP urządzeniom żądającym łączności sieciowej. Przypisanie dynamiczne jest przydatne dla urządzeń, które nie wymagają stałego adresu IP.

### Czas dzierżawy i opcje zakresu

Gdy urządzenie uzyskuje adres IP z serwera DHCP, robi to na określony czas zwany czasem dzierżawy. Czas dzierżawy można dostosować do wymagań środowiska sieciowego. Ponadto opcje zakresu DHCP można skonfigurować w celu zapewnienia urządzeniom dodatkowych parametrów, takich jak adresy serwerów DNS i domyślne bramy.

### Przekazywanie żądań DHCP między podsieciami {#przekaźnik-dhcp-i-ip-helperudp-forwarding}

Przekaźnik DHCP przekazuje komunikaty między klientami i serwerami w różnych podsieciach. W prostym wdrożeniu IPv4 serwer dobiera podsieć klienta i pulę na podstawie adresu przekaźnika w polu `giaddr`. Porównaj to pole z wybranym zakresem, aby odróżnić błąd przekaźnika od problemu z pulą. [RFC 2131, sekcja 4.3.1](https://www.rfc-editor.org/rfc/rfc2131#section-4.3.1)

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

Serwery główne DNS są autorytatywne dla strefy głównej. Kierują resolwery do serwerów domen najwyższego poziomu, takich jak .com i .org. Te wskazują serwery domen delegowanych.

### Wewnętrzny a zewnętrzny DNS i transfery stref

DNS można podzielić na wewnętrzny i zewnętrzny. Wewnętrzny DNS obsługuje rozpoznawanie nazw w prywatnej sieci organizacji, podczas gdy zewnętrzny DNS zarządza rozpoznawaniem publicznie dostępnych domen.

Transfery stref to mechanizmy używane do replikacji danych strefy DNS między autorytatywnymi serwerami nazw. Transfery te zapewniają spójne i aktualne informacje na wielu serwerach DNS.

### Buforowanie DNS i czas życia (TTL)

Pamięć podręczna DNS przechowuje odpowiedzi, aby ograniczyć ponowne zapytania. TTL określa, jak długo odpowiedź pozostaje w użyciu w normalnych warunkach. Po zmianie sprawdź osobno odpowiedź autorytatywną i odpowiedź resolwera rekurencyjnego.

### Odwrotny DNS i wyszukiwanie rekursywne

Reverse DNS, znany również jako reverse lookup, to proces rozwiązywania adresu IP na odpowiadającą mu nazwę domeny. Wyszukiwanie rekursywne odnosi się do procesu zapytań DNS, w którym resolver DNS przechodzi przez hierarchię DNS, aby uzyskać adres IP powiązany z daną nazwą domeny.

## NTP: synchronizacja czasu sieciowego

**Network Time Protocol (NTP)** to protokół sieciowy, który zapewnia dokładną synchronizację czasu między urządzeniami i sieciami. Precyzyjna synchronizacja czasu jest niezbędna dla wielu funkcji sieciowych, w tym uwierzytelniania, rejestrowania i koordynacji między systemami.

### Hierarchia źródeł czasu w NTP {#stratum-i-źródła-czasu}

Warstwa NTP oznacza pozycję w hierarchii synchronizacji. Serwer warstwy 1 jest połączony z zegarem odniesienia, np. odbiornikiem GNSS. Serwer synchronizowany przez NTP zgłasza warstwę o jeden wyższą od źródła. Sprawdź też odchyłkę, opóźnienie i stan źródła. Warstwa nie jest miarą bieżącego błędu zegara. [Specyfikacja NTPv4](https://www.rfc-editor.org/rfc/rfc5905)

### Klienci i serwery

W infrastrukturze NTP klienci wysyłają zapytania do serwerów NTP w celu uzyskania dokładnych informacji o czasie. Serwery NTP utrzymują dokładne odniesienia czasowe i świadczą usługi synchronizacji dla klientów.

### Sprawdź uwierzytelnione źródło czasu {#verify-authenticated-time-source}

Skorzystaj z dostarczonych zapisów. Zasady dla tej lokalizacji wymagają próbki czasu uwierzytelnionej przez Network Time Security (NTS) i bezwzględnego odchylenia zegara wynoszącego najwyżej 10 ms. Odchylenie źródła A wynosi 2 ms. Uzgadnianie kluczy NTS się powiodło, ale uwierzytelnienie najnowszej próbki pozostaje niepotwierdzone. Źródło B zgłasza odchylenie 8 ms i prawidłową, uwierzytelnioną próbkę czasu.

Wybierz źródło B. Oba odchylenia mieszczą się w limicie, lecz tylko B spełnia oba wymagania. Wymiana kluczy przygotowuje klienta do pracy z NTS. Klient musi jeszcze sprawdzić uwierzytelnienie wykorzystywanej próbki NTP.

W zapisie ponownej próby odnotuj wybrane źródło, zmierzone odchylenie i wynik uwierzytelnienia tej samej próbki. Gdy brakuje zapisu, źródło czasu pozostaje niezweryfikowane. [Specyfikacja Network Time Security](https://www.rfc-editor.org/rfc/rfc8915)

Po przerwie w działaniu łącza okazuje się, że ostatnia uwierzytelniona próbka z B pochodzi sprzed awarii. Najnowsza próbka wskazuje odchyłkę 4 ms, lecz nie ma zweryfikowanego wyniku uwierzytelnienia. Uznaj B za niezweryfikowane, dopóki świeża uwierzytelniona próbka nie spełni limitu 10 ms. Zapisz czas, odchyłkę i wynik uwierzytelnienia tej samej próbki.

## Architektura sieci korporacyjnych i centrów danych

{{< youtube id="23H0nA-_4YE" >}}

Aby zapewnić wydajne i skalowalne operacje sieciowe, organizacje często wdrażają określone ramy architektoniczne. Dwie powszechnie stosowane architektury sieciowe to architektura trójwarstwowa oraz architektura typu spine and leaf.

### Architektura trójwarstwowa

Architektura trójwarstwowa składa się z następujących warstw:

1. **Rdzeń**: Warstwa rdzenia zapewnia szybką łączność między różnymi częściami sieci i służy jako szkielet dla transmisji danych.
2. **Warstwa dystrybucji/agregacji**: Warstwa dystrybucji agreguje połączenia z przełączników warstwy dostępu i zapewnia egzekwowanie zasad, filtrowanie i funkcje bezpieczeństwa.
3. **Access/Edge**: Warstwa dostępu łączy urządzenia użytkowników końcowych, takie jak komputery i telefony IP, z siecią.

Architektura ta zapewnia skalowalność, odporność na awarie i logiczną segmentację usług sieciowych.

### Sieci definiowane programowo (SDN) {#software-defined-networking}

Software-Defined Networking (SDN) to podejście architektoniczne, które oddziela płaszczyznę sterowania, odpowiedzialną za podejmowanie decyzji w sieci, od płaszczyzny danych, odpowiedzialnej za przekazywanie danych. SDN składa się z następujących warstw:

1. **Warstwa aplikacji**: Warstwa ta obejmuje aplikacje i usługi sieciowe, które współdziałają z kontrolerem SDN.
2. **Warstwa sterowania**: Warstwa kontrolna składa się z kontrolera SDN, który zarządza zasadami sieciowymi i konfiguracją.
3. **Warstwa infrastruktury**: Warstwa infrastruktury obejmuje przełączniki sieciowe i routery, które przekazują pakiety danych zgodnie z instrukcjami kontrolera SDN.
4. **Płaszczyzna zarządzania**: Płaszczyzna zarządzania obsługuje zadania zarządzania siecią, takie jak monitorowanie, udostępnianie i bezpieczeństwo.

SDN oferuje elastyczność, scentralizowane zarządzanie i programowalność, umożliwiając organizacjom dostosowanie infrastruktury sieciowej do zmieniających się wymagań.

### Architektura kręgosłupa i liścia

Architektura Spine and Leaf to skalowalne rozwiązanie o wysokiej przepustowości dla sieci centrów danych. Składa się ona z następujących komponentów:

- **Sterowanie definiowane programowo**: Topologia spine-leaf określa połączenia przełączników. Opcjonalny kontroler SDN zarządza regułami centralnie.
- **Top-of-Rack Switching**: Każda szafa w centrum danych jest podłączona do przełącznika top-of-rack, który zapewnia łączność z serwerami i innymi urządzeniami.
- **Backbone**: Warstwa kręgosłupa składa się z szybkich przełączników, które łączą wszystkie przełączniki listkowe.
- **Przepływ ruchu**: W architekturze spine i leaf ruch odbywa się zarówno w kierunku północ-południe (między centrum danych a sieciami zewnętrznymi), jak i w kierunku wschód-zachód (między serwerami w centrum danych).

Architektura ta oferuje lepszą wydajność, skalowalność i odporność na błędy w środowiskach centrów danych.

## Koncepcje chmury i opcje łączności

Przetwarzanie w chmurze zrewolucjonizowało sposób, w jaki organizacje przechowują, przetwarzają i uzyskują dostęp do danych i aplikacji. Zrozumienie koncepcji chmury i opcji łączności ma kluczowe znaczenie dla wykorzystania zalet usług w chmurze.

### Oddział a lokalne centrum danych vs. kolokacja

{{< youtube id="-V2NJCS6qSE" >}}

Rozważając łączność w chmurze, organizacje muszą wybierać między różnymi opcjami wdrożenia, takimi jak:

- **Oddział**: Oddział może używać usługi operatora lub tunelu VPN w dostępnej sieci. Dobierz transport i szyfrowanie osobno.
- **Lokalne centrum danych**: Łącze bezpośrednie zapewnia prywatny tor. Sprawdź szyfrowanie oddzielnie. AWS Direct Connect domyślnie nie szyfruje danych w tranzycie. [Szyfrowanie w AWS Direct Connect](https://docs.aws.amazon.com/directconnect/latest/UserGuide/encryption-in-transit.html)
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

## Referencje

- DHCP: [RFC 2131](https://www.ietf.org/rfc/rfc2131.txt)
- DNS: [RFC 1035](https://www.ietf.org/rfc/rfc1035.txt)
- [NTPv4](https://www.rfc-editor.org/rfc/rfc5905)
- [NTS](https://www.rfc-editor.org/rfc/rfc8915)
- Koncepcje chmury: [Wprowadzenie do przetwarzania w chmurze](https://aws.amazon.com/what-is-cloud-computing/)
- [Cel 3.4 egzaminu N10-009, konfiguracja usług sieciowych (wersja 6.0, PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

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

### Zdiagnozuj zapisaną w pamięci negatywną odpowiedź DNS {#diagnose-cached-negative-dns-answer}

**Porównaj odpowiedź autorytatywną z pamięcią podręczną resolvera rekurencyjnego.** O 10:00:00 resolver zapisał `NXDOMAIN` dla `app.lab.example` na 120 sekund. O 10:00:40 oba serwery autorytatywne miały nowy rekord `A`. O 10:01:00 resolver nadal zwracał `NXDOMAIN`, a negatywna odpowiedź była ważna przez kolejne 60 sekund.

**Zachowaj nowy rekord.** Zapisz resolver, kod odpowiedzi i pozostały TTL. O 10:02:05 powtórz zapytanie o `A` przez ten sam resolver i sprawdź adres usługi. Jeśli osobne zapytanie o `AAAA` zwraca `NOERROR`, pustą sekcję odpowiedzi i rekord `SOA` strefy, nazwa istnieje i nie ma rekordu żądanego typu.

[Zapisywanie negatywnych odpowiedzi przez resolvery rekurencyjne](https://www.rfc-editor.org/rfc/rfc2308.html#section-5)

### Sprawdź domyślną trasę IPv6 (cel 3.4)

Klient dostaje adres IPv6 z DHCPv6 i odczytuje rekord AAAA serwera. Lokalny transfer działa, lecz brakuje trasy poza podsieć. Sprawdź ogłoszenie routera i **czas ważności routera**. Zero wyklucza nadawcę z grona routerów domyślnych. Sam przydział adresu przez DHCPv6 nie zapewnia bramy domyślnej. Przy SLAAC sprawdź też, czy ogłoszony prefiks zezwala na autonomiczną konfigurację.

### Wybierz drogę dostępu podczas awarii (cel 3.5)

Awaria routingu w produkcji odcina zwykły serwer pośredniczący. Przejście z interfejsu graficznego na SSH tą samą niesprawną trasą nie pomoże. Wybierz zatwierdzoną **konsolę poza pasmem** z niezależnym dostępem. Przed pracami zweryfikuj kontrole tożsamości i rejestrację sesji. Po przywróceniu routingu przetestuj zarządzanie w paśmie z serwera pośredniczącego i potwierdź wznowienie automatycznych kontroli przez API.

### Wybierz interfejs zarządzania (cel 3.5)

Użyj **SSH** do szyfrowanej sesji wiersza poleceń, **graficznego interfejsu użytkownika (GUI)** do interaktywnego podglądu stanu lub **interfejsu programowania aplikacji (API)** do powtarzalnych zapytań o zasoby. Lokalna **konsola** daje bezpośredni dostęp podczas awarii sieci. Zdalny serwer konsoli nadal wymaga sprawnej trasy do administratora. Sprawdź sieć zarządzania przed zaplanowaniem zdalnego odzyskiwania.

### Odróżnij rezerwacje od wykluczeń (cel 3.4)

Drukarka wymaga przewidywalnego adresu z DHCP. **Rezerwacja** wiąże adres z tożsamością klienta drukarki. Ręcznie skonfigurowany router nie korzysta z dzierżawy. Umieść jego adres poza pulą dynamiczną lub zastosuj **wykluczenie**. Sprawdź dzierżawę drukarki i porównaj oferowaną bramę i serwer DNS z zatwierdzonymi opcjami zakresu. Po wymianie karty sieciowej zweryfikuj identyfikator klienta przed zmianą zakresu.

### Zabezpiecz transfer strefy i sprawdź widoki DNS (cel 3.4)

Odpytaj wewnętrzny i publiczny resolwer z przeznaczonych dla nich sieci. Pierwszy powinien zwrócić prywatny adres aplikacji, a drugi publiczny adres usługi. Zapisz odpowiedź i TTL. Przed zmianą strefy sprawdź resolwer klienta i konfigurację widoku.

Uprawniony serwer wtórny potrzebuje nowego numeru seryjnego strefy wewnętrznej. TSIG uwierzytelnia komunikaty DNS za pomocą współdzielonego sekretu i chroni ich integralność. Aby chronić treść w tranzycie, użyj transferu po TLS z uwierzytelnianiem i autoryzacją obu stron, jeśli wdrożenie to obsługuje. Upewnij się, że numery seryjne są zgodne, a transfer wykonują jedynie uprawnione serwery wtórne. [Specyfikacja TSIG](https://www.rfc-editor.org/rfc/rfc8945) · [Wymagania transferu po TLS](https://www.rfc-editor.org/rfc/rfc9103#section-7.5)

### Sprawdź DNSSEC w szyfrowanym DNS (cel 3.4) {#check-dnssec-over-encrypted-dns}

Laboratorium wymaga uwierzytelnionego połączenia DNS przez HTTPS (DoH) i walidacji DNSSEC. Oba resolwery przechodzą kontrolę połączenia DoH. Resolver A zwraca oczekiwaną odpowiedź dla rekordu z poprawnym podpisem. Odrzuca dostarczony rekord z niepoprawnym podpisem i zapisuje błąd walidacji DNSSEC. Resolver B zwraca obie odpowiedzi.

Zatwierdź A dla tej polityki. Zapisz wynik połączenia DoH i oba wyniki DNSSEC dla tego samego resolwera. Działające szyfrowane połączenie potwierdza ochronę transportu w tej próbie. Dwa podpisane rekordy pozwalają sprawdzić, czy resolver wymusza walidację.

[Wymagania walidacji DNSSEC](https://www.rfc-editor.org/rfc/rfc4035#section-5)

## Dalsza nauka

Przejdź do [chmury obliczeniowej i infrastruktury (po angielsku)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) lub wróć do [kursu Network+](/network-plus-start/).

## Laboratorium etapowe, etap 05: usługi sieciowe

Rozbuduj [wspólną topologię](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz stan `05-before`.

**Skonfiguruj i sprawdź.** Zanotuj przewidywane i zaobserwowane wyniki dla DORA i przekaźnika DHCP, rekursji DNS, chronionych transferów, widoków DNS, DNSSEC, DoH, DoT, NTP, PTP, NTS, zarządzania przez VPN, serwerów pośredniczących i architektur. Powiąż każdą decyzję z urządzeniem w topologii.

### Awaria i przywrócenie działania

Wpisz błędny adres docelowy przekaźnika DHCP. Wykaż brak oferty, popraw adres i odnów dzierżawę klienta.

### Ustal miejsce awarii przydzielania adresu DHCP (cele 3.4 i 5.3) {#locate-failed-dhcp-lease}

PC-A nadal dociera do SRV1 dzięki ważnej dzierżawie DHCP. PC-B uruchamia się bez dzierżawy. Oba porty należą do VLAN 10. W dostarczonych zapisach wskaż pierwszy punkt awarii.

| Obserwacja | Interpretacja |
|---|---|
| Komunikat `DHCPDISCOVER` z PC-B dociera do R1 w VLAN 10. | Rozgłoszenie klienta dociera do przekaźnika. |
| R1 przekazuje żądanie pod błędny adres serwera. | Cel przekaźnika różni się od adresu SRV1 w konfiguracji bazowej. |
| SRV1 nie rejestruje żądania z PC-B. Pula `USERS` ma siedem wolnych adresów. | Awaria występuje przed przydzieleniem adresu przez SRV1. |

Przywróć SRV1 jako cel przekaźnika w laboratorium. Rozpocznij nową wymianę DHCP na PC-B. Zapisz cztery komunikaty (DORA). Porównaj przydzielony adres, prefiks, bramę i serwer DNS z planem sieci. Działające połączenie PC-A potwierdza usługę wyłącznie dla tego klienta.

[Przydzielanie adresów przez DHCP, RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html#section-3.1)

### Wynik do oddania i warunek zaliczenia

Oddaj **`05-network-services-connectivity-options-architecture.md`**. Uwzględnij cel, objęte urządzenia, ryzyko, wycofanie zmian, dowody stanu początkowego, awarii i naprawy oraz potwierdzenie uporządkowania środowiska.

**Zaliczenie.** Dokument omawia wszystkie tematy i potwierdza diagnozę, przywrócenie usługi i uporządkowanie środowiska.

[Poprzedni etap (po angielsku)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) | [Następny etap](/network-plus/routing-technologies-concepts/)

### Powtarzalna procedura i dane przykładowe

Włącz DHCP na SRV1. Utwórz pulę `USERS` z bramą `10.10.10.1`, DNS `10.10.30.10`, początkiem `10.10.10.100` i maską `255.255.255.0`. Dodaj `ip helper-address 10.10.30.10` na R1 G0/1.10. Ogranicz pulę do 25 adresów. PC-A powinien uzyskać przez DHCP wolny adres od `10.10.10.100` do `10.10.10.124` z prefiksem /24. W trybie symulacji zapisz wykrywanie, ofertę, żądanie i potwierdzenie (DORA). Przykładowe dane czasu: `NTPv4 source 10.10.30.10, stratum 3, offset 4 ms` · `NTS cookie accepted, authenticated NTP exchange` · `PTP grandmaster GM1, offset 180 ns`. Dla DoH, DoT, chronionych transferów i serwerów pośredniczących opisz założenia projektowe. Packet Tracer nie obsługuje wszystkich tych funkcji.

### Dokumenty egzaminacyjne

- [Cele egzaminu CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
