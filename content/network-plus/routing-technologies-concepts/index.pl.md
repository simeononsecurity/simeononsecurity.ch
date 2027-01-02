---
title: "CompTIA Network+ N10-009: wybór tras i przełączanie bramy · QoS"
date: 2023-07-07
lastmod: 2027-01-01
toc: true
draft: false
description: "Porównaj preferencję źródeł, najdłuższe dopasowanie i przełączenie bramy. Sprawdź OSPF w laboratorium do N10-009. Sprawdź kolejki QoS."
genre: ["Technologia", "Tworzenie sieci", "Routing", "Protokoły sieciowe", "Zarządzanie siecią", "Routing dynamiczny", "Routing statyczny", "Zarządzanie przepustowością", "Jakość usług", "Urządzenia sieciowe"]
tags: ["technologie routingu", "protokoły routingu dynamicznego", "RIP", "OSPF", "EIGRP", "BGP", "stan łącza", "wektor odległości", "hybrydowe protokoły routingu", "routing statyczny", "trasy domyślne", "odległość administracyjna", "Routing zewnętrzny", "routing wewnętrzny", "czas na życie", "Zarządzanie przepustowością", "kształtowanie ruchu", "jakość usług", "urządzenia sieciowe", "routery", "przełączniki", "firewalle", "load balancery", "punkty dostępu", "optymalizacja sieci", "wydajność sieci", "bezpieczeństwo sieci", "architektura sieci", "ruch sieciowy"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "Ilustracja połączonych urządzeń sieciowych z danymi przepływającymi między nimi."
coverCaption: "Nawigacja po cyfrowej autostradzie: Optymalizacja routingu sieci w celu uzyskania najwyższej wydajności"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Wróć do kursu Network+](/network-plus-start)

## Wprowadzenie

W dzisiejszym połączonym świecie wydajny routing sieciowy jest niezbędny do płynnej transmisji danych i komunikacji. Technologie i koncepcje routingu odgrywają kluczową rolę w kierowaniu ruchem sieciowym i optymalizacji wydajności sieci. W tym artykule omówiono różne protokoły routingu, takie jak RIP, OSPF, EIGRP i BGP, a także protokoły stanu łącza, wektora odległości i routingu hybrydowego. Zagłębimy się również w konfigurację i wykorzystanie routingu statycznego i tras domyślnych. Dodatkowo porównamy i zestawimy ze sobą różne urządzenia i ich rozmieszczenie w sieci.

{{< youtube id="YRzr56cwgCg" >}}

## Protokoły routingu dynamicznego

Dynamiczne protokoły routingu zostały zaprojektowane w celu zautomatyzowania procesu wymiany informacji o routingu między routerami. Dostosowują się one do zmian w sieci, takich jak modyfikacje topologii lub awarie łączy, dynamicznie aktualizując tabele routingu. Przyjrzyjmy się bliżej niektórym powszechnie używanym protokołom routingu dynamicznego:

### Protokół informacji o routingu (RIP) {#routing-internet-protocol-rip}

RIP to protokół wektora odległości, w którym domyślna metryka oznacza liczbę skoków. Wartość 16 wskazuje nieosiągalny cel. RIPv2 przenosi trasy IPv4, a RIPng jest osobnym protokołem dla IPv6. [Specyfikacja RIPv2](https://www.rfc-editor.org/rfc/rfc2453) · [Specyfikacja RIPng](https://www.rfc-editor.org/rfc/rfc2080)

### Trasowanie według stanu łączy z OSPF {#open-shortest-path-first-ospf}

OSPF stosuje algorytm Dijkstry i sumuje koszty interfejsów wyjściowych. Preferuje ścieżkę o najniższym łącznym koszcie. Część urządzeń wylicza domyślny koszt z przepustowości. Sprawdź przepustowość odniesienia i przypisane koszty. [RFC 2328, sekcja 16](https://www.rfc-editor.org/rfc/rfc2328#section-16)

### Rozszerzony protokół routingu bramy wewnętrznej (EIGRP)

Cisco opracowało EIGRP jako zaawansowany protokół wektora odległości. Niektóre materiały nazywają go hybrydowym. EIGRP korzysta z algorytmu DUAL i wspiera równoważenie ruchu na trasach o różnych kosztach oraz agregowanie tras.

### Protokół bramy granicznej (BGP)

Border Gateway Protocol (BGP) to protokół bramy zewnętrznej używany do routingu między systemami autonomicznymi (AS) w Internecie. BGP jest wysoce skalowalny i umożliwia systemom autonomicznym wymianę informacji o routingu. Wykorzystuje atrybuty ścieżek i zasady do podejmowania decyzji dotyczących routingu w oparciu o czynniki takie jak zasady sieciowe, długość ścieżki i ścieżka AS.

## Protokoły stanu łącza, wektora odległości i routingu hybrydowego

Protokoły routingu można podzielić na protokoły stanu łącza, wektora odległości i hybrydowe w oparciu o ich działanie i informacje, których używają do określania tras.

### Protokoły routingu stanu łącza

Routery OSPF synchronizują bazę stanu łączy wewnątrz obszaru i obliczają ścieżki na podstawie kosztów łączy. Routery graniczne ogłaszają osiągalne prefiksy między obszarami.

### Protokoły routingu wektora odległości

Protokoły routingu wektora odległości, takie jak RIP, wykorzystują prostą metrykę (np. liczbę przeskoków) i wymieniają informacje o routingu z sąsiednimi routerami. Routery okresowo ogłaszają swoje tabele routingu sąsiednim routerom, umożliwiając im zbudowanie obrazu sieci. Protokoły wektora odległości mają ograniczoną wiedzę na temat całej sieci i mogą być podatne na pętle routingu.

### Hybrydowe protokoły routingu

EIGRP utrzymuje tabelę z celami i trasami ogłoszonymi przez sąsiadów. DUAL ocenia te trasy i wybiera możliwe alternatywy. Tabela różni się od bazy stanu łączy obszaru OSPF.

## Trasowanie statyczne i trasy domyślne {#routing-statyczny-i-trasy-domyślne}

Routing statyczny polega na ręcznym konfigurowaniu tablicy routingu na routerach, określając ścieżki dostępu do określonych sieci. Jest on zwykle używany w scenariuszach, w których zmiany topologii sieci są minimalne lub przewidywalne. Trasy statyczne są łatwe w konfiguracji i mogą być przydatne w przypadku małych sieci lub określonych segmentów sieci.

Trasa domyślna, znana również jako brama ostatniej instancji, jest używana, gdy nie istnieje wyraźna trasa dla sieci docelowej. Działa jako trasa przechwytująca i jest skonfigurowana na routerach, aby kierować ruch do bramy domyślnej, gdy router nie ma wiedzy o sieci docelowej.

## Odległość administracyjna, zewnętrzna vs. wewnętrzna i czas życia

{{< youtube id="HR59xk4umWY" >}}

### Odległość administracyjna

Odległość administracyjna (AD) porządkuje źródła, które oferują użyteczne trasy do tego samego prefiksu. Cisco IOS domyślnie przypisuje 110 do OSPF i 120 do RIP, dlatego dla identycznego prefiksu wybiera OSPF. Wartość jest lokalna i konfigurowalna. [Dokumentacja Cisco o AD](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Trasowanie zewnętrzne i wewnętrzne {#routing-zewnętrzny-a-wewnętrzny}

Zewnętrzne protokoły routingu, takie jak BGP, są używane do wymiany informacji o routingu między systemami autonomicznymi (AS). Obsługują one routing pomiędzy różnymi organizacjami i dostawcami usług. Z drugiej strony, wewnętrzne protokoły routingu, takie jak RIP, OSPF i EIGRP, są używane do routingu wewnątrz systemu autonomicznego.

### Czas życia (TTL)

Czas życia (TTL) ogranicza czas przebywania pakietu IPv4 w sieci. Każdy przekazujący router zmniejsza TTL co najmniej o jeden. W IPv6 limit skoków zmniejsza się o jeden przy każdym przekazaniu. Przy zerze pakiet jest odrzucany. [Przekazywanie IPv4](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [Nagłówek IPv6](https://www.rfc-editor.org/rfc/rfc8200#section-3)

## Zarządzanie przepustowością

Efektywne zarządzanie przepustowością ma kluczowe znaczenie dla optymalizacji wydajności sieci i zapewnienia płynnego przepływu ruchu. Dwa ważne aspekty zarządzania przepustowością to kształtowanie ruchu i jakość usług (QoS).

### Kształtowanie ruchu

Kształtowanie ruchu to technika wykorzystywana do kontrolowania szybkości transmisji danych w sieci. Gdy ruch przekracza ustawioną szybkość wysyłania, mechanizm kształtowania umieszcza pakiety w kolejce i wysyła je, gdy zwalnia się przepustowość. Polityka szeregowania ustala, które klasy ruchu są obsługiwane najpierw. Kolejka zwiększa opóźnienie i odrzuca pakiety po zapełnieniu. [Przykład obliczeń dla kolejki (po angielsku)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

### Jakość usług (QoS)

Quality of Service (QoS) odnosi się do zdolności sieci do nadawania priorytetów i przydzielania zasobów różnym typom ruchu w oparciu o ich znaczenie i wymagania. Mechanizmy QoS, takie jak priorytetyzacja ruchu, alokacja przepustowości i zarządzanie przeciążeniami, pomagają zapewnić optymalną wydajność dla aplikacji działających w czasie rzeczywistym, takich jak głos i wideo.

### Sprawdź opóźnienie w kolejce wyjściowej {#verify-egress-queue-delay}

Podczas tworzenia kopii zapasowej rośnie opóźnienie połączeń głosowych i zapełnia się kolejka wyjściowa łącza oddziału. Zapisy routingu przed kopiowaniem i w jego trakcie wskazują ten sam następny węzeł.

Porównaj opóźnienie i utratę pakietów według klas w obu okresach. Przy działającej kopii sprawdź w laboratorium priorytet dla dozwolonego ruchu głosowego. Zapisz opóźnienie rozmów, szybkość kopiowania, odrzucenia w kolejce i następny węzeł.

## Porównanie i rozmieszczenie urządzeń

Różne urządzenia odgrywają określone role w sieci i mają różne funkcje, które sprawiają, że nadają się do określonych zadań. Porównajmy i porównajmy niektóre popularne urządzenia sieciowe i omówmy ich odpowiednie rozmieszczenie:

- **Routery**: Routery są odpowiedzialne za kierowanie ruchem pomiędzy różnymi sieciami. Działają one w warstwie sieciowej (warstwa 3) i wykorzystują protokoły routingu do określenia najlepszej ścieżki transmisji danych.

- **Przełączniki**: Przełączniki działają w warstwie łącza danych (warstwa 2) i ułatwiają komunikację między urządzeniami w sieci lokalnej (LAN). Używają adresów MAC do przekazywania pakietów danych do zamierzonego odbiorcy.

- **Firewalle**: Firewalle chronią sieci przed nieautoryzowanym dostępem i złośliwym ruchem. Egzekwują one zasady bezpieczeństwa poprzez inspekcję ruchu sieciowego i zezwalanie lub blokowanie określonych połączeń w oparciu o wcześniej zdefiniowane reguły.

- **Balansery obciążenia**: Load balancery rozdzielają przychodzący ruch sieciowy na wiele serwerów w celu optymalizacji wykorzystania zasobów, poprawy wydajności i zapewnienia wysokiej dostępności.

- **Punkty dostępowe**: Punkty dostępowe (AP) zapewniają bezprzewodową łączność z urządzeniami w sieci. Umożliwiają komunikację bezprzewodową poprzez przesyłanie i odbieranie danych między urządzeniami bezprzewodowymi a siecią przewodową.

Umiejscowienie tych urządzeń zależy od architektury sieci i wymagań. **Routery** są zwykle umieszczane na obwodzie sieci, aby obsługiwać ruch między sieciami. **Przełączniki** są wdrażane w sieciach LAN, aby łączyć urządzenia i ułatwiać lokalną komunikację. **Zapory sieciowe** są umieszczane pomiędzy sieciami w celu ochrony przed zagrożeniami zewnętrznymi. **Balancery obciążenia** są umieszczane przed serwerami internetowymi, aby efektywnie rozprowadzać ruch. **Punkty dostępowe** są strategicznie rozmieszczone, aby zapewnić zasięg sieci bezprzewodowej w pożądanych obszarach.

______

## Wnioski

Zrozumienie **technologii i koncepcji routingu** jest kluczowe dla administratorów sieci i specjalistów IT. **Dynamiczne protokoły routingu**, takie jak **RIP, OSPF, EIGRP i BGP** automatyzują proces wymiany informacji o routingu i dostosowują się do zmian w sieci. **Protokoły stanu łącza, wektora odległości i routingu hybrydowego** oferują różne podejścia do określania optymalnych tras. **Routing statyczny i trasy domyślne** zapewniają ręczną kontrolę nad decyzjami dotyczącymi routingu. Techniki **zarządzania przepustowością**, takie jak **kształtowanie ruchu i QoS**, zapewniają efektywne wykorzystanie sieci. Odpowiednie porównanie i rozmieszczenie urządzeń sieciowych zwiększa wydajność i bezpieczeństwo sieci.

Opanowując **technologie i koncepcje routingu**, administratorzy sieci mogą budować **solidne i wydajne sieci**, które spełniają wymagania nowoczesnej łączności.

## Cele egzaminu dotyczące wyboru trasy i redundancji bram

Protokół wybiera kandydatów według swoich metryk i reguł. Dla tego samego prefiksu preferencja lub odległość administracyjna rozstrzyga, która użyteczna trasa zostanie zainstalowana. Podczas przekazywania router wybiera najdłuższy pasujący zainstalowany prefiks z tablicy przekazywania (FIB). Trasa domyślna działa przy braku bardziej szczegółowego dopasowania.

N10-009 wymienia BGP, EIGRP i OSPF jako przykłady routingu dynamicznego. EIGRP to zaawansowany protokół wektora odległości. Niektóre podręczniki nazywają go hybrydowym, ale nie tworzy pełnej mapy topologii jak OSPF. RIP i RIPng służą do porównań i nie występują w aktualnych celach. RIPv2 przenosi trasy IPv4, a RIPng to odrębna wersja dla IPv6.

Translacja adresów sieciowych (NAT) zmienia adresy na granicy sieci. Translacja portów (PAT) używa też portów transportowych, aby hosty wewnętrzne współdzieliły adres zewnętrzny. Protokół redundancji pierwszego skoku (FHRP) pozwala kilku bramom oferować wirtualny adres IP (VIP). Podinterfejsy obsługują wiele oznakowanych sieci logicznych na jednym fizycznym interfejsie routera. Zapisz w laboratorium urządzenie dla każdej funkcji, kierunek translacji, bramę klienta i przebieg ruchu po awarii bramy. Podstawowy układ z jednym routerem w Packet Tracer nie pokazuje przełączenia. Użyj dostarczonych danych.

Odróżnij wymagany materiał od przykładów uzupełniających według [oficjalnych celów N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4).
- [Aktualne cele egzaminu N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Odczytaj zapisy przekazywania i przełączenia awaryjnego (cel 2.1)

Przy zainstalowanej trasie domyślnej i `192.0.2.0/24` pakiet do `192.0.2.40` wybiera /24 ze względu na **długość prefiksu**. Podczas tworzenia tablicy dystans administracyjny rozstrzyga między źródłami tego samego prefiksu. Mniejszy dystans trasy domyślnej nie zastąpi /24.

**Sprawdź translację.** Dwaj klienci wewnętrzni łączą się z tą samą usługą zdalną z identycznego numeru portu źródłowego. PAT przypisuje ten sam adres zewnętrzny i różne porty źródłowe po translacji. Odwrotne mapowania kierują odpowiedzi do właściwych klientów. Statyczna NAT 1:1 rezerwuje oddzielny adres dla każdego adresu wewnętrznego. W układzie podstawowym za R2 nie ma usługi zewnętrznej. Przeanalizuj dane na papierze.

Sprawdź poniższy fikcyjny zapis **FHRP**. Obie bramy istnieją tylko w tym ćwiczeniu na papierze.

| Obserwacja | Przed konserwacją | Podczas konserwacji |
|---|---|---|
| Brama A | Aktywna | Wyłączona |
| Brama B | W gotowości | Aktywna |
| Brama klienta | Wspólny VIP | Ten sam VIP |
| Żądanie klienta do zdalnej usługi | Powodzenie | Przekroczony czas oczekiwania |

**Decyzja.** Role zmieniły się zgodnie z planem, ale usługa nadal nie działa. Sprawdź trasę z bramy B do sieci nadrzędnej i drogę powrotną. Zachowaj VIP klienta i po naprawie ponów żądanie.

______

### Ustal, którą trasę zainstalować i której użyć do przekazania pakietu (cel 2.1)

Dla `192.0.2.0/24` OSPF podaje koszt 30 i AD 110. RIP podaje dwa skoki i AD 120. Oba następne skoki są dostępne. Domyślne preferencje Cisco wybierają OSPF, ponieważ prefiks jest identyczny. Koszt OSPF i liczba skoków RIP to różne miary.

Zainstalowana jest także statyczna trasa domyślna o AD 1. Pakiety do `192.0.2.40` podążają trasą /24, a do `203.0.113.7` trasą domyślną. Po wycofaniu trasy OSPF router instaluje /24 z RIP, o ile pozostaje dostępna. Zapisz wybrany prefiks, źródło, następny skok i wynik testu usługi po zmianie.

## Dalsza nauka

Przejdź do [zarządzania przepustowością i QoS (po angielsku)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) lub wróć do [kursu Network+](/network-plus-start/).

## Laboratorium, etap 06: trasowanie {#laboratorium-etap-06-routing}

Rozbuduj [wspólną topologię kursu](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz stan początkowy jako `06-before`.

**Zbuduj i zweryfikuj:** Przygotuj schemat, konfigurację, zapis ruchu, dziennik, zgłoszenie lub protokół testu. Uwzględnij najdłuższe dopasowanie prefiksu, źródło trasy, metryki, trasy statyczne i domyślne, koszt OSPF, NAT, PAT, FHRP, VIP i podinterfejsy. Powiąż każdą decyzję z R1, R2, SW1, SW2, AP1, SRV1 lub urządzeniem końcowym. Zapisz wyniki oczekiwane i zaobserwowane.

### Wprowadź usterkę i przywróć usługę

Dodaj bardziej szczegółową trasę z błędnym następnym skokiem. Zapisz dowody dotyczące trasy i śledzenia pakietu, a potem usuń trasę.

### Dokument do oddania i warunek zaliczenia

Oddaj **`06-routing-technologies-concepts.md`** z celem, objętymi zmianą węzłami, ryzykiem, metodą wycofania zmiany oraz dowodami stanu początkowego, usterki, przywrócenia usługi i usunięcia zmian testowych.

**Zaliczenie:** Dokument porusza wszystkie tematy i dostarcza dowodów diagnozy, przywrócenia i usunięcia zmian.

[Poprzedni etap](/network-plus/network-services-connectivity-options-architecture/) | [Następny etap (po angielsku)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Powtarzalna procedura i wypełniony przykład

Skorzystaj z podinterfejsów i tras z kursu. Na R1 skonfiguruj OSPF poleceniami `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0` i `network 10.255.0.0 0.0.0.3 area 0`. Na R2 dodaj `network 10.255.0.0 0.0.0.3 area 0` i `network 198.51.100.1 0.0.0.0 area 0`. Sprawdź za pomocą `show ip ospf neighbor` i `show ip route ospf`. Oczekuj stanu sąsiada `FULL` oraz trasy `198.51.100.1/32` na R1. Użyj `show ip route <destination>`, by sprawdzić najdłuższy pasujący prefiks. NAT/PAT dodaj tylko na R2, po określeniu interfejsów wewnętrznego i zewnętrznego. Przeanalizuj dostarczony wynik FHRP. Początkowa topologia ma jedną bramę wewnętrzną.

### Materiały egzaminacyjne {#primary-reference}

Porównaj dowody z celem egzaminacyjnym 2.1. Oddziel obserwacje FHRP z dostarczonego zapisu od własnych pomiarów w symulatorze.

- [Aktualne cele N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
