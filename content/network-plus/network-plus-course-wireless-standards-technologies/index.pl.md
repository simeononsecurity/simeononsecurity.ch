---
title: "CompTIA Network+ N10-009: standardy Wi-Fi i planowanie kanałów"
date: 2023-07-11
lastmod: 2027-01-01
toc: true
draft: false
description: "Porównaj standardy Wi-Fi, szybkość PHY i zmierzoną przepustowość. Zaplanuj kanały i oceń roaming na podstawie pomiarów do N10-009."
genre: ["Technologia", "Tworzenie sieci", "Sieć bezprzewodowa", "Egzamin certyfikacyjny", "CompTIA Network+", "Szkolenie IT", "Certyfikacja IT", "Standardy bezprzewodowe", "Technologie bezprzewodowe", "Technologia informacyjna"]
tags: ["CompTIA Network Plus", "Egzamin certyfikacyjny Network+", "Standardy bezprzewodowe", "Technologie bezprzewodowe", "802.11a", "802.11b", "802.11g", "802.11n", "802.11ac", "802.11ax", "Wi-Fi 4", "Wi-Fi 5", "Wi-Fi 6", "Częstotliwości", "Zasięg", "Łączenie kanałów", "Typy anten", "Standardy szyfrowania", "Konfiguracje SSID", "Sieć bezprzewodowa", "Egzamin z sieci bezprzewodowej", "Szkolenie w zakresie sieci bezprzewodowych", "Certyfikacja sieci bezprzewodowej", "Technologia sieci bezprzewodowej", "Bezpieczeństwo sieci bezprzewodowej", "Wydajność sieci bezprzewodowej", "Protokoły sieci bezprzewodowych", "Konfiguracja sieci bezprzewodowej", "Rozwiązywanie problemów z siecią bezprzewodową", "Najlepsze praktyki dotyczące sieci bezprzewodowych"]
cover: "/img/cover/A_cartoon_illustration_showcasing_different_wi.webp"
coverAlt: "Rysunkowa ilustracja przedstawiająca różne urządzenia i sygnały sieci bezprzewodowej."
coverCaption: "Uwolnij moc sieci bezprzewodowych"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Wróć do kursu Network+](/network-plus-start)

Sieci bezprzewodowe odgrywają kluczową rolę w naszym połączonym świecie, umożliwiając płynną komunikację i dostęp do Internetu. W ramach **CompTIA Network+ Certification Exam** niezbędne jest zrozumienie różnych standardów i technologii bezprzewodowych. W tym artykule omówimy **standardy 802.11**, częstotliwości, zasięg, łączenie kanałów, typy anten, standardy szyfrowania i konfiguracje SSID powszechnie stosowane w sieciach bezprzewodowych.

______

## Badanie różnych standardów 802.11

Standardy 802.11, powszechnie znane jako Wi-Fi, definiują specyfikacje bezprzewodowych sieci lokalnych (WLAN).
Przyjrzyjmy się niektórym z najbardziej rozpowszechnionych standardów 802.11:

| Standard | Rok | Pasmo częstotliwości | Maksymalna szybkość warstwy fizycznej (PHY) |
| --- | --- | --- | --- |
| 802.11a | 1999 | 5 GHz | 54 Mb/s |
| 802.11b | 1999 | 2,4 GHz | 11 Mb/s |
| 802.11g | 2003 | 2,4 GHz | 54 Mb/s |
| 802.11n | 2009 | 2,4 GHz / 5 GHz | Do 600 Mb/s |
| 802.11ac | 2013 | 5 GHz | Do 6,93 Gb/s |
| 802.11ax (Wi-Fi 6) | 2019 (certyfikacja) | 2,4 GHz / 5 GHz | Do 9,6 Gb/s |
| 802.11ax (Wi-Fi 6E) | 2021 (certyfikacja) | 6 GHz (rozszerzenie) | Do 9,6 Gb/s |

IEEE opublikowało [802.11ac w 2013 r.](https://ieeexplore.ieee.org/document/7797535/) i [802.11ax w 2021 r.](https://standards.ieee.org/ieee/802.11ax/7180/). Dwa ostatnie lata w tabeli oznaczają rozpoczęcie certyfikacji [Wi-Fi 6](https://www.wi-fi.org/news-events/newsroom/wi-fi-certified-6-delivers-new-wi-fi-era) i [Wi-Fi 6E](https://www.wi-fi.org/news-events/newsroom/wi-fi-alliance-delivers-wi-fi-6e-certification-program). Wi-Fi 6E rozszerza 802.11ax na pasmo 6 GHz. Przed włączeniem pasma sprawdź lokalne przepisy i obsługę przez sprzęt. Tabela pokazuje granice warstwy fizycznej. W idealnych warunkach klient 802.11ac z jednym strumieniem przestrzennym osiąga około 433 Mb/s PHY na kanale 80 MHz, nawet jeśli punkt dostępowy obsługuje osiem strumieni. Do teoretycznego maksimum 6,93 Gb/s potrzeba ośmiu strumieni i 160 MHz. Porównaj wynegocjowaną szybkość z pomiarem przepustowości aplikacji. Zapisz szerokość kanału, liczbę strumieni, zakłócenia i obciążenie. [Tabela szybkości 802.11ac](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Research_IEEE802.11ac_The_Next_Evolution_of_Wi_Fi.v2.20120511.pdf)

______

## Częstotliwości, zasięg i łączenie kanałów w sieciach bezprzewodowych

Sieci bezprzewodowe wykorzystują różne częstotliwości, z których każda ma swoją unikalną charakterystykę. Przyjrzyjmy się typowym częstotliwościom i ich wpływowi na zasięg i łączenie kanałów.

### Częstotliwości i zasięg

- **2,4 GHz**: Ta częstotliwość jest powszechnie używana i zapewnia lepszy zasięg na większych odległościach. Jest ona jednak bardziej podatna na zakłócenia ze strony innych urządzeń, takich jak kuchenki mikrofalowe i telefony bezprzewodowe.

- **5GHz**: Częstotliwość 5 GHz oferuje wyższą szybkość transmisji danych i mniejsze zakłócenia w porównaniu do częstotliwości 2,4 GHz. Ma jednak krótszy zasięg ze względu na wyższe tłumienie sygnałów na tej częstotliwości.

- **6 GHz**. Wi-Fi 6E używa dodatkowego pasma i kanałów tam, gdzie zezwalają na to lokalne przepisy. Urządzenia muszą obsługiwać 6 GHz. Przy tej samej mocy i w tych samych warunkach sygnał 6 GHz zwykle ma przez ściany mniejszy zasięg niż 2,4 GHz. Zaplanuj rozmieszczenie punktów dostępowych na podstawie pomiarów w obiekcie.

### Kanały

Sieci bezprzewodowe są podzielone na kanały, a dostępne kanały mogą się różnić w zależności od domeny regulacyjnej.

**Wpływ regulacji prawnych**: Różne kraje mają określone przepisy dotyczące wykorzystania częstotliwości bezprzewodowych. Na przykład w Stanach Zjednoczonych Federalna Komisja Łączności (FCC) reguluje komunikację bezprzewodową zgodnie z częścią 15 swoich zasad i przepisów.

**Channel Bonding**: Łączenie kanałów pozwala na agregację wielu kanałów w celu zwiększenia ogólnej przepustowości dostępnej dla transmisji danych. Poprawia to wydajność sieci, umożliwiając przesyłanie większej ilości danych.

______

## Przegląd typów anten, standardów szyfrowania i konfiguracji SSID

Sieci bezprzewodowe opierają się na różnych komponentach, w tym antenach, standardach szyfrowania i konfiguracjach SSID. Przyjrzyjmy się szczegółowo każdemu z tych elementów.

### Typy anten

Sieci bezprzewodowe wykorzystują różne typy anten do przesyłania i odbierania sygnałów. Dwa popularne typy to:

- **Omni**: Anteny dookólne emitują sygnały we wszystkich kierunkach, dzięki czemu nadają się do zapewnienia zasięgu na dużym obszarze.

- **Kierunkowe**: Anteny kierunkowe skupiają sygnały w określonym kierunku, umożliwiając połączenia o większym zasięgu w danym kierunku.

### Standardy szyfrowania

Zapewnienie bezpieczeństwa sieci bezprzewodowych ma kluczowe znaczenie. Standardy szyfrowania odgrywają istotną rolę w ochronie ruchu sieciowego przed nieautoryzowanym dostępem. Niektóre powszechnie stosowane standardy szyfrowania obejmują:

Dobierz razem uwierzytelnianie i szyfrowanie. W nowej sieci wybierz WPA3, jeśli klienci je obsługują. Dla klientów bez WPA3 użyj WPA2 z CCMP opartym na AES. Wymienione niżej warianty WPA i TKIP dotyczą starszych sieci.

| Tryb | Typowe uwierzytelnianie | Zastosowanie |
|---|---|---|
| WPA2-Personal | Wspólne hasło (PSK) | Mała sieć ze zgodnymi klientami |
| WPA3-Personal | SAE | Nowa sieć osobista z klientami WPA3 |
| WPA2-Enterprise | 802.1X/EAP z serwerem uwierzytelniania | Zarządzani użytkownicy z indywidualnymi danymi uwierzytelniającymi |
| WPA3-Enterprise | 802.1X/EAP z zabezpieczeniami WPA3 | Zarządzani użytkownicy ze zgodnymi urządzeniami i infrastrukturą |

WiFi Protected Access (WPA)/WPA2 Personal: Wczesne sieci WPA-Personal zwykle stosowały TKIP i wspólne hasło. W WPA2-Personal stosuj CCMP z AES.

WPA/WPA2 Enterprise: Wczesne sieci WPA-Enterprise również korzystały z TKIP, wraz z 802.1X i serwerem uwierzytelniającym. W WPA2-Enterprise stosuj CCMP z AES.

Zachowaj zalecane uwierzytelnianie i szyfrowanie także wtedy, gdy ukrywasz SSID lub filtrujesz adresy MAC.

[Archiwalne cele egzaminu N10-009, wersja 4.0 (PDF)](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele egzaminu N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

### Konfiguracje SSID

Identyfikator zestawu usług (SSID) to unikalny identyfikator, który odróżnia jedną sieć bezprzewodową od drugiej. Istnieją różne konfiguracje SSID, aby zaspokoić określone wymagania sieciowe:

- **Podstawowy zestaw usług (BSS)**: BSS reprezentuje pojedynczy punkt dostępowy (AP) i powiązane z nim urządzenia klienckie.

- **Extended Service Set (ESS)**: ESS składa się z wielu punktów dostępowych połączonych ze sobą w celu utworzenia pojedynczej sieci logicznej.

- **Independent Basic Service Set (Ad-hoc)**: Sieci ad-hoc umożliwiają urządzeniom nawiązywanie bezpośrednich połączeń bez konieczności korzystania z punktu dostępowego.

- **Roaming**: Roaming umożliwia urządzeniom płynne przełączanie się między punktami dostępowymi w ramach tego samego ESS bez utraty łączności.

______

Podsumowując, zrozumienie standardów i technologii bezprzewodowych jest niezbędne dla profesjonalistów sieciowych, którzy chcą osiągnąć sukces w **CompTIA Network+ Certification Exam**. Badając różne standardy 802.11, częstotliwości, zasięg, łączenie kanałów, typy anten, standardy szyfrowania i konfiguracje SSID, osoby mogą zbudować solidne podstawy zasad sieci bezprzewodowych.

Pamiętaj, aby być na bieżąco z najnowszymi osiągnięciami i przepisami rządowymi związanymi z technologiami bezprzewodowymi, ponieważ szybko ewoluują. Opanowując te koncepcje, będziesz dobrze przygotowany do skutecznego projektowania, wdrażania i rozwiązywania problemów z sieciami bezprzewodowymi.

Który kanał wybrać? Pomiary poziomu sygnału i szumu opisują warunki odbioru. Na podstawie pomiarów widma i wykazu AP sprawdź zajętość kanałów oraz ich przydział do sąsiednich AP. W osobnym, fikcyjnym przykładzie dla 4 pobliskich AP dostępne są 4 dozwolone, sąsiadujące ze sobą kanały o szerokości 20 MHz w jednym bloku 80 MHz. Przydzielenie całego bloku każdemu AP wymusza ponowne wykorzystanie tych samych kanałów. Na początek przydziel każdemu AP inny kanał o szerokości 20 MHz. Przed zatwierdzeniem planu porównaj rzeczywistą przepustowość, liczbę retransmisji i czas zajęcia kanału w godzinie szczytu. [Poradnik Cisco Meraki dotyczący sieci Wi-Fi o dużej gęstości klientów](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

## Referencje

- [Federalna Komisja Łączności USA (FCC)](https://www.fcc.gov/)
- [Certyfikacje Wi-Fi Alliance](https://www.wi-fi.org/)

## Rozpoznaj sieć bezprzewodową i punkt dostępowy (cel 2.3)

SSID to nazwa sieci widoczna dla klientów. W rozszerzonym zestawie usług wiele punktów dostępowych używa tego samego SSID, a każdy interfejs radiowy ma odrębny BSSID. Niezależne sieci w pobliżu też używają tych samych nazw. Ustal faktyczny punkt dostępowy na podstawie BSSID, kanału i wykazu kontrolera. Zgodność SSID nie dowodzi wspólnego zarządzania.

### Zaplanuj drugie radio i sprawdź przełączenie klienta (cele 2.3 i 5.4)

Zaplanuj na papierze drugi AP dla pracowników. Pozostaw oddzielny AP IoT ze wspólnego laboratorium. W trybie **infrastruktury** klienci łączą się z AP. Sieć **ad hoc** łączy urządzenia bezpośrednio. Sieć **kratowa** używa łączy między węzłami do transportu szkieletowego. Most **punkt-punkt** łączy dwie stałe lokalizacje, często za pomocą anten kierunkowych.

**Autonomiczny AP** przechowuje własną konfigurację. **Lekki AP** pobiera centralne zasady z kontrolera. Na obu pracowniczych AP ustaw ten sam identyfikator rozszerzonego zestawu usług (ESSID) i zgodne zabezpieczenia. Zanotuj osobny BSSID każdego radia.

- **Plan kanałów.** W USA przy szerokości 20 MHz w paśmie 2,4 GHz sprawdź lokalne obciążenie i wybierz spośród rozłącznych kanałów 1, 6 i 11. W fikcyjnym pomiarze 1 jest obciążony mocno, 6 umiarkowanie, a 11 wolny. Zacznij od jednego AP na 11 z szerokością 20 MHz i ponów pomiar. Szersze kanały zajmują więcej widma. Sama siła sygnału nie wskazuje wolnego kanału.
- **Przepisy.** IEEE 802.11h obejmuje dynamiczny wybór częstotliwości (DFS) i sterowanie mocą nadawania. Na objętych wymogiem kanałach 5 GHz wykrycie radaru wymusza zmianę kanału. Porównaj zdarzenia kanałowe z godzinami rozłączeń.
- **Sterowanie pasmem.** AP zachęca zgodne urządzenia do przejścia na inne pasmo, np. 5 GHz. Klient decyduje o połączeniu. Zanim uwzględnisz dodatkową pojemność, sprawdź obsługę 6 GHz po obu stronach.

**Przejście między AP.** Laptop zmienia biuro. Sygnał pozostaje silny, zmienia się BSSID i uwierzytelnianie zawodzi. Najpierw porównaj profil zabezpieczeń i dzienniki uwierzytelniania drugiego AP. Gdy logowanie działa, lecz klient traci bramę, porównaj przydziały VLAN. Aby obliczyć stosunek sygnału do szumu (SNR) w dB, odejmij szum w dBm od mocy odebranej w dBm. Dla magazynu wynik wynosi `−74 − (−89) = 15 dB`.

## Dalsza nauka

Przejdź do [technologii komórkowych i komunikacji bezprzewodowej (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) lub wróć do [kursu Network+](/network-plus-start/).

## Laboratorium, etap 09: standardy Wi-Fi

Rozbuduj [wspólną topologię kursu](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz stan początkowy jako `09-before`.

**Cel i zadania.** Nanieś AP1 oraz drugi proponowany punkt dostępowy na rzut pomieszczeń. Zapisz SSID, BSSID, pasmo, kanał, szerokość, zabezpieczenia, antenę i typ klienta. Przeanalizuj sześć zestawów wartości RSSI, szumu i SNR. Wyjaśnij 802.11h, kierowanie klientów do innego pasma, roaming i różnice między autonomicznymi i zarządzanymi punktami dostępowymi. Rozróżnij szybkość PHY i zmierzoną przepustowość.

### Oczekiwane dowody

Zapisz wyniki poleceń, dane pakietów, liczniki, schematy lub zapisy potwierdzające poszczególne wyniki. Porównaj obserwacje z topologią i planem adresacji. Wyjaśnij każdą rozbieżność przed zmianą ustawień.

### Wprowadź usterkę i przywróć usługę

Umieść oba punkty dostępowe na tym samym szerokim kanale. Zapisz ryzyko rywalizacji o czas nadawania, popraw plan i zapisz nowy układ.

### Dokument do oddania i warunek zaliczenia

Oddaj **`09-wireless-channel-plan.md`** z celem, objętymi zmianą węzłami, ryzykiem, sposobem wycofania zmiany oraz dowodami stanu początkowego, usterki, przywrócenia usługi i usunięcia zmian testowych.

**Zaliczenie:** Powiąż szerokość i nakładanie kanałów, sygnał, szum, antenę, roaming oraz zabezpieczenia z wartościami pomiarowymi.

[Poprzedni etap](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) | [Następny etap](/network-plus/network-plus-course-wireless-security-iot-access/)

### Powtarzalna procedura i wypełniony przykład

Packet Tracer dostarcza danych o połączeniu z punktem dostępowym. Skalibrowane pomiary radiowe wymagają oddzielnych pomiarów na miejscu. Do analizy radiowej wykorzystaj dane dostarczone z rzutem: `Lobby -55/-92/37 dB, Office -62/-91/29 dB, Conference -67/-90/23 dB, Storage -74/-89/15 dB, Hall -59/-92/33 dB, Exterior -78/-88/10 dB`. Każda grupa zawiera RSSI, szum i SNR. Dobierz kanały i szerokości na podstawie właściwych danych. Oznacz podane próbki jako dane z zadania.

**Który kanał wybrać?** Sześć próbek opisuje warunki odbioru. Zbadaj widmo i sprawdź listę punktów dostępowych, aby ustalić zajętość oraz kanały sąsiadów. W osobnym fikcyjnym planie cztery pobliskie punkty mają do dyspozycji cztery dozwolone sąsiednie kanały 20 MHz w jednym bloku 80 MHz. Przydzielenie całego bloku każdemu wymusza użycie tego samego kanału. Zacznij od jednego kanału 20 MHz na punkt i porównaj przepustowość, ponowne transmisje i czas zajęcia medium w godzinie szczytu. [Poradnik Cisco Meraki o Wi-Fi w gęstych instalacjach](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/High_Density_Wi-Fi_Deployments)

### Główne źródła

- [Cele egzaminu CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Norma IEEE 802.11](https://standards.ieee.org/ieee/802.11/10548/)
