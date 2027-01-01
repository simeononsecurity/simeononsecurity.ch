---
title: "CompTIA Network+ N10-009: ARP, NDP i konflikty adresów IPv6"
date: 2023-07-10
toc: true
draft: false
description: "Porównaj powiązania ARP z DHCP i statyczne. Sprawdź przywrócenie IPv6 na podstawie przechwyconych pakietów i stanu interfejsu."
genre:
- Technologia
- Sieci komputerowe
- Protokoły
- Certyfikacja Network+
- Rozwiązywanie problemów
- Bezpieczeństwo sieci
- IPv4
- IPv6
- Komunikacja sieciowa
- Rozwiązywanie adresów
tags:
- ARP
- Protokół Rozwiązywania Adresów
- Protokół Odkrywania Sąsiadów
- NDP
- adres IP
- adres MAC
- komunikacja sieciowa
- rozwiązywanie problemów
- optymalizacja sieci
- bezpieczeństwo sieci
- IPv4
- IPv6
- protokoły sieciowe
- rozwiązywanie adresów
- administratorzy sieci
- certyfikacja CompTIA Network+
- urządzenia sieciowe
- pamięć podręczna ARP
- podszywanie się pod ARP
- wiadomości NDP
- Reklama Routera
- Zapytanie Sąsiada
- Reklama Sąsiada
- Zapytanie Routera
- analiza ruchu sieciowego
- aktualizacje oprogramowania układowego
- wydajność sieci
- łączność sieciowa
- Rozwiązywanie adresów IP na adresy MAC
- Wyjaśnienie protokołu NDP
- Rozwiązywanie problemów z ARP i NDP
- Protokoły komunikacji sieciowej
- Optymalizacja wydajności sieci
- Zwiększanie bezpieczeństwa sieci
- Konfiguracja sieci IPv6
- Czyszczenie pamięci podręcznej ARP
- Wykrywanie podszywania się pod ARP
- Analiza ruchu sieciowego
cover: /img/cover/A_symbolic_illustration_depicting_the_seamless.webp
coverAlt: Symboliczna ilustracja przedstawiająca płynne połączenie między protokołami ARP i NDP.
coverCaption: 'Odkryj Potencjał ARP i NDP: Budowanie Niezawodnej Komunikacji Sieciowej.'
lastmod: 2027-01-01
---

{{< section-alias "kliknij-tutaj-aby-wrócić-do-strony-kursu-network-plus" >}}

[Kliknij tutaj, aby wrócić do strony kursu Network Plus](/network-plus-start)

## Wprowadzenie

W sieciach komputerowych protokół rozwiązywania adresów (ARP) oraz protokół odkrywania sąsiadów (NDP) odgrywają kluczowe role w rozwiązywaniu adresów IP na adresy MAC oraz zarządzaniu komunikacją sieciową. Zrozumienie tych protokołów jest niezbędne dla administratorów sieci oraz osób przygotowujących się do egzaminu certyfikacyjnego CompTIA Network+. Ten artykuł przedstawia kompleksowy przegląd ARP i NDP, ich funkcji oraz typowych technik rozwiązywania problemów.

### Jak działa ARP: Zrozumienie protokołu rozwiązywania adresów

**Protokół Rozwiązywania Adresów (ARP)** odgrywa kluczową rolę w lokalnej komunikacji sieciowej, umożliwiając urządzeniom ustalenie adresu MAC powiązanego z określonym adresem IP. Przyjrzyjmy się, jak działa ARP i jakie ma znaczenie dla łączności sieciowej.

#### Proces rozwiązywania adresów

Gdy urządzenie musi wysłać dane do innego urządzenia w lokalnej sieci, najpierw sprawdza swoją **pamięć podręczną ARP**, aby znaleźć adres MAC odpowiadający docelowemu adresowi IP. Jeśli adres MAC nie znajduje się w pamięci podręcznej, urządzenie inicjuje **żądanie ARP**.

Pakiet żądania ARP zawiera adres IP zamierzonego odbiorcy. Pakiet ten jest rozgłaszany do wszystkich urządzeń w sieci, prosząc o podanie adresu MAC powiązanego z określonym adresem IP.

Gdy urządzenie z żądanym adresem IP otrzyma żądanie ARP, odpowiada pakietem **odpowiedzi ARP**. Pakiet ten zawiera adres MAC odpowiadającego urządzenia. Oryginalne urządzenie aktualizuje wtedy swoją pamięć podręczną ARP o nowo uzyskany adres MAC.

#### Pamięć podręczna ARP

Pamięć podręczna ARP, znana również jako tabela ARP, to lokalna baza danych przechowywana na urządzeniu. Zawiera ona rekordy mapowania adresów IP na adresy MAC odkryte za pomocą żądań i odpowiedzi ARP. Pamięć podręczna ARP pomaga zoptymalizować wydajność sieci, zmniejszając potrzebę częstych żądań ARP.

Jednak wpisy w pamięci podręcznej ARP mają ograniczony czas życia i mogą zostać unieważnione, jeśli odpowiadające urządzenie zmieni adres MAC lub stanie się niedostępne. Regularne procesy żądań i aktualizacji ARP zapewniają aktualność pamięci podręcznej.

#### Podszywanie się pod ARP

**Podszywanie się pod ARP** to złośliwa technika stosowana przez atakujących do manipulowania tabelami ARP i przechwytywania ruchu sieciowego. W podszywaniu się pod ARP atakujący wysyłają fałszywe odpowiedzi ARP z własnym adresem MAC, wprowadzając urządzenia w błąd, aby powiązały ich adres MAC z określonym adresem IP.

Przekierowując ruch sieciowy na swoje urządzenia, atakujący mogą podsłuchiwać lub modyfikować komunikację. Może to prowadzić do różnych zagrożeń bezpieczeństwa, w tym kradzieży danych i nieautoryzowanego dostępu.

Użyj **dynamicznej inspekcji ARP (DAI)** do sprawdzenia powiązań IPv4–MAC na portach objętych kontrolą. **Lista dozwolonych adresów MAC** dopuszcza określone adresy. Kontrola powiązania sprawdza również deklarowany adres IPv4.

Aby uzyskać bardziej szczegółowe informacje i przykłady, możesz odwołać się do [dokumentacji Protokółu Rozwiązywania Adresów (ARP)](https://www.rfc-editor.org/rfc/rfc826) udostępnionej przez Internet Engineering Task Force (IETF).

Zrozumienie działania ARP jest niezbędne dla administratorów i inżynierów sieci, umożliwiając im rozwiązywanie problemów z łącznością sieciową oraz wdrażanie odpowiednich środków bezpieczeństwa.

## Wyjaśnienie NDP w sieciach IPv6

W sieciach IPv6 protokół odkrywania sąsiadów (NDP) pełni funkcje podobne do ARP w sieciach IPv4. NDP zapewnia rozwiązywanie adresów, wykrywanie routerów, wykrywanie niedostępności sąsiadów oraz wykrywanie duplikatów adresów w sieciach IPv6.

### Jak działa NDP {#jak-działa-arp-zrozumienie-funkcji-ndp}

Protokół Odkrywania Sąsiadów (NDP) jest kluczowym elementem sieci IPv6, pełniąc funkcje podobne do Protokółu Rozwiązywania Adresów (ARP) w sieciach IPv4. W tym artykule zagłębimy się w działanie NDP i jego kluczowe funkcje, przedstawiając jasne wyjaśnienia i przykłady.

#### Rozwiązywanie adresów

Pierwszą funkcją NDP jest rozwiązywanie adresów, które polega na przekształcaniu adresów IPv6 na odpowiadające im adresy warstwy łącza (np. adresy MAC) w lokalnej sieci. Proces ten jest niezbędny, aby urządzenia mogły się ze sobą komunikować w sieci. Podobnie jak ARP w IPv4, NDP umożliwia urządzeniom znalezienie adresu MAC powiązanego z określonym adresem IPv6.

#### Wykrywanie routerów

NDP ułatwia wykrywanie routerów w sieci, pozwalając urządzeniom uzyskać adresy IPv6 i możliwości routingu routerów. Dzięki wykrywaniu routerów urządzenia mogą skutecznie kierować ruch IPv6 i zapewniać prawidłową łączność. Routery odgrywają kluczową rolę w przekazywaniu pakietów między sieciami, a NDP pomaga je identyfikować i komunikować się z nimi.

#### Wykrywanie niedostępności sąsiadów (NUD)

Wykrywanie niedostępności sąsiadów (NUD) sprawdza osiągalność następnego skoku IPv6 podczas wysyłania ruchu. Potwierdzeniem jest postęp protokołu wyższej warstwy lub oczekiwane ogłoszenie sąsiada. Gdy potwierdzenia nie ma, nadawca wysyła zapytania do sąsiada w trybie unicast. Po nieudanych próbach należy usunąć wpis z pamięci sąsiadów. Kolejny pakiet może zapoczątkować ponowny wybór następnego skoku, w tym innego dostępnego routera domyślnego. [RFC 4861, sekcja 7.3.3](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Sprawdź sąsiada przed trasą.** PC-A ma prawidłową domyślną trasę IPv6. Wpis bramy ma stan `STALE`, czyli poprzednie potwierdzenie wygasło. Wyślij pakiet testowy. Sprawdź postęp protokołu wyższej warstwy albo zapytania i odpowiedzi. Jeśli brama nie odpowiada na próby, sprawdź łącze i zatwierdzone routery domyślne przed zmianą tras.

#### Wykrywanie Duplikatów Adresów (DAD)

Aby zapobiec konfliktom adresów, NDP wykorzystuje Wykrywanie Duplikatów Adresów (DAD). Przed przypisaniem adresu IPv6 do urządzenia, DAD sprawdza, czy adres nie jest już używany w sieci. Urządzenie wysyła komunikat Sąsiedzkiego Zapytania (Neighbor Solicitation), aby sprawdzić duplikaty adresów. Jeśli wykryty zostanie konflikt, urządzenie musi wybrać inny adres IPv6, aby zapewnić unikalność i uniknąć zakłóceń w sieci.

Te funkcje łącznie przyczyniają się do płynnego działania sieci IPv6, zapewniając efektywną komunikację i prawidłowe trasowanie. Zrozumienie działania NDP i jego znaczenia w protokołach sieciowych jest kluczowe dla administratorów i inżynierów sieci.

Aby uzyskać bardziej szczegółowe informacje i przykłady, możesz odwołać się do [Specyfikacji protokołu IPv6 Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861) udostępnionej przez Internet Engineering Task Force (IETF).

### Komunikaty NDP i SLAAC {#jak-działa-arp-zrozumienie-komunikatów-ndp-i-slaac}

Aby zrozumieć, jak działa protokół Address Resolution Protocol (ARP) w sieciach IPv4, ważne jest poznanie funkcji protokołu Neighbor Discovery Protocol (NDP) w sieciach IPv6. NDP wykorzystuje różne typy komunikatów do realizacji swoich funkcji, zapewniając efektywną komunikację sieciową. Przyjrzyjmy się szczegółom komunikatów NDP i ich znaczeniu.

#### Komunikaty NDP

NDP wykorzystuje różne typy komunikatów do realizacji swoich funkcji:

- **Sąsiedzka Prośba (Neighbor Solicitation, NS):** Gdy urządzenie potrzebuje znaleźć adres warstwy łącza sąsiada, wysyła komunikat NS jako zapytanie. Komunikat ten skłania sąsiada do podania swojego adresu warstwy łącza.

- **Sąsiedzka Reklama (Neighbor Advertisement, NA):** W odpowiedzi na komunikat NS urządzenie wysyła komunikat NA, który zawiera jego adres warstwy łącza. Komunikat NA pomaga w procesie rozwiązywania adresów, umożliwiając urządzeniom komunikację między sobą.

- **Prośba o Router (Router Solicitation, RS):** Aby wykryć routery w sieci, urządzenie wysyła komunikat RS. Komunikat ten pomaga zidentyfikować obecność routerów i umożliwia dalszą komunikację z nimi.

- **Reklama Routera (Router Advertisement, RA):** Routery okresowo wysyłają komunikaty RA, aby ogłosić swoją obecność i dostarczyć informacje konfiguracyjne sieci. Komunikaty te są kluczowe dla urządzeń, aby uzyskać niezbędne dane o sieci, takie jak prefiksy sieci i inne parametry konfiguracyjne.

#### NDP i Bezstanowa Autokonfiguracja Adresów (SLAAC)

NDP odgrywa istotną rolę w procesie Bezstanowej Autokonfiguracji Adresów (SLAAC) w sieciach IPv6. SLAAC pozwala urządzeniom generować własne adresy IPv6 na podstawie informacji o prefiksie sieci uzyskanych z komunikatów Router Advertisement. Wykorzystując komunikaty RA protokołu NDP, urządzenia mogą automatycznie konfigurować swoje interfejsy sieciowe odpowiednimi adresami IPv6.

Aby uzyskać bardziej szczegółowe informacje na temat protokołu Neighbor Discovery i jego roli w sieciach IPv6, możesz odwołać się do [Specyfikacji protokołu IPv6 Neighbor Discovery](https://www.rfc-editor.org/rfc/rfc4861) udostępnionej przez Internet Engineering Task Force (IETF).

Zrozumienie mechanizmów NDP i jego związku z ARP w sieciach IPv4 jest niezbędne dla administratorów i inżynierów sieci, umożliwiając im zapewnienie efektywnej i bezpiecznej komunikacji sieciowej.

## Rozwiązywanie problemów z ARP i NDP

Pracując z **ARP** i **NDP**, administratorzy sieci mogą napotkać różne problemy wpływające na łączność sieciową. Oto kilka powszechnych technik rozwiązywania tych problemów:

1. **Czyszczenie pamięci podręcznej ARP:** Jeśli w pamięci podręcznej ARP znajdują się niepoprawne lub przestarzałe wpisy, ich wyczyszczenie może rozwiązać problemy z łącznością. Można to zrobić za pomocą polecenia `arp` w [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) lub polecenia `arp -d` w [Linux](https://man7.org/linux/man-pages/man8/arp.8.html).

2. **Weryfikacja wpisów w tabeli ARP:** Administratorzy powinni sprawdzić, czy wpisy adresów MAC w tabeli ARP odpowiadają właściwym adresom IP. Nieprawidłowe wpisy można poprawić ręcznie za pomocą polecenia `arp`.

3. **Wykrywanie podszywania się pod ARP (ARP spoofing):** Aby wykryć podszywanie się pod ARP, administratorzy mogą używać narzędzi takich jak **Arpwatch** lub **Wireshark** do monitorowania ruchu ARP i identyfikowania niezgodności lub nieoczekiwanych zmian w mapowaniach adresów MAC.

4. **Rozwiązywanie problemów z konfiguracją NDP:** W sieciach IPv6, jeśli urządzenia nie otrzymują poprawnych informacji konfiguracyjnych z komunikatów Router Advertisement, administratorzy powinni sprawdzić ustawienia NDP routera oraz zapewnić prawidłowy interwał i parametry konfiguracji reklam routera.

5. **Analiza ruchu sieciowego:** Podczas rozwiązywania problemów z ARP i NDP analiza ruchu sieciowego za pomocą narzędzi do przechwytywania pakietów, takich jak **Wireshark**, może dostarczyć cennych informacji o komunikacji między urządzeniami. To może pomóc zidentyfikować anomalie lub błędy w komunikatach ARP lub NDP.

6. **Aktualizacje oprogramowania sprzętowego urządzeń sieciowych:** Utrzymywanie urządzeń sieciowych w najnowszej wersji oprogramowania sprzętowego może pomóc w rozwiązaniu znanych problemów lub luk związanych z ARP i NDP. Sprawdź stronę producenta w poszukiwaniu aktualizacji i postępuj zgodnie z zalecanym procesem aktualizacji.

Pamiętaj, że rozwiązywanie problemów sieciowych wymaga systematycznego podejścia, obejmującego zbieranie informacji, izolowanie problemu oraz stosowanie odpowiednich rozwiązań na podstawie analizy problemu.

Aby uzyskać więcej informacji na temat rozwiązywania problemów z ARP i NDP, zapoznaj się z dokumentacją i zasobami udostępnianymi przez odpowiednie systemy operacyjne lub producentów sprzętu sieciowego.

## Sprawdź pamięć sąsiadów i zabezpieczenia sieci

Sprawdź interfejs, VLAN, prefiks i bramę przed pamięcią sąsiadów. Zapisz stan i adres MAC przed usunięciem wpisu.

Windows

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Przed opróżnieniem pamięci podręcznej sprawdź kolejno:

1. Potwierdź interfejs, VLAN, adres IP, prefiks i bramę domyślną.
2. Sprawdź stan wpisu w pamięci podręcznej. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE` oznaczają różne etapy ustalania adresu sąsiada.
3. Przechwyć ruch na łączu objętym problemem. Poszukaj żądania ARP bez odpowiedzi, nieoczekiwanej odpowiedzi lub rozgłoszeń IPv6 z niezatwierdzonego routera.
4. Porównaj zaobserwowany adres MAC z tablicą przekazywania przełącznika i oczekiwaną ewidencją urządzeń.
5. Zapisz nieaktualny wpis przed usunięciem, a potem powtórz test. Wcześniejsze opróżnienie pamięci usuwa materiał dowodowy.

`REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, `INCOMPLETE`

Porównaj MAC z ewidencją i tablicą przełącznika. Przy problemach z rozwiązywaniem adresów szukaj na łączu zapytania bez odpowiedzi.

DAI sprawdza ARP na podstawie właściwych powiązań adresów [Przewodnik Cisco o dynamicznej inspekcji ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf). RA Guard filtruje ogłoszenia routera zależnie od roli portu i obsługi sprzętowej. Sprawdź każdy mechanizm osobno. [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html) [RFC 826](https://www.rfc-editor.org/rfc/rfc826) definiuje rozpoznawanie adresów IPv4. Kwestie bezpieczeństwa opisano w [Wykrywanie sąsiadów w RFC 4861](https://www.rfc-editor.org/rfc/rfc4861). Pozytywny wynik obu kontroli sam w sobie nie potwierdza, że urządzenie jest zaufane.

## Podsumowanie: Zrozumienie ARP i NDP w komunikacji sieciowej

Podsumowując, **protokół Address Resolution Protocol (ARP)** oraz **protokół Neighbor Discovery Protocol (NDP)** odgrywają kluczowe role w komunikacji sieciowej i rozwiązywaniu adresów. Zrozumienie działania ARP pozwala na diagnozowanie i optymalizację łączności sieciowej.

ARP odpowiada za rozwiązywanie adresów IP na adresy MAC w sieciach lokalnych. Działa poprzez wysyłanie **pakietów zapytań i odpowiedzi ARP**, aby **uzyskać adres MAC powiązany** z określonym adresem IP. **Pamięć podręczna ARP**, czyli **tabela ARP**, przechowuje te mapowania, aby **optymalizować wydajność sieci**.

Podobnie, **NDP realizuje podobne funkcje w sieciach IPv6**. Rozwiązuje adresy IPv6 na adresy warstwy łącza oraz ułatwia wykrywanie routerów, wykrywanie niedostępności sąsiadów i wykrywanie duplikatów adresów.

Wdrażając środki bezpieczeństwa, takie jak inspekcja ARP i filtrowanie adresów MAC, można ograniczyć ryzyko związane z podszywaniem się pod ARP (ARP spoofing), złośliwą techniką wykorzystywaną do przechwytywania ruchu sieciowego.

Zrozumienie tych protokołów jest niezbędne dla administratorów sieci oraz osób przygotowujących się do egzaminów certyfikacyjnych z zakresu sieci. Dzięki wiedzy zdobytej w tym artykule możesz skutecznie rozwiązywać typowe problemy sieciowe oraz zapewnić optymalną wydajność i bezpieczeństwo.

Aby uzyskać bardziej szczegółowe informacje i przykłady, możesz odwołać się do [dokumentacji protokołu Address Resolution Protocol (ARP)](https://www.rfc-editor.org/rfc/rfc826) udostępnionej przez Internet Engineering Task Force (IETF) oraz specyfikacji [IPv6 Neighbor Discovery Protocol](https://www.rfc-editor.org/rfc/rfc4861).

## Źródła

- [Address Resolution Protocol (ARP)](https://www.rfc-editor.org/rfc/rfc826)
- [Wykrywanie sąsiadów w IPv6](https://www.rfc-editor.org/rfc/rfc4861)
- [IPv6 Stateless Address Autoconfiguration](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [Egzamin certyfikacyjny CompTIA Network+](https://www.comptia.org/certifications/network)
- [Aktualne cele egzaminu CompTIA Network+ N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Następne kroki {#next-steps}

Przeczytaj [Standardy i technologie bezprzewodowe](/network-plus/network-plus-course-wireless-standards-technologies/), a następnie wróć do [kursu Network+](/network-plus-start/).

## Laboratorium etapowe, etap 08: ARP i NDP

Otwórz [wspólną topologię](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz `08-before`.

**Cel i zadania.** Wyczyść pamięci podręczne. Zapisz żądanie i odpowiedź ARP, zapytania i ogłoszenia routerów i sąsiadów oraz DAD. Zanotuj stany sąsiadów. Opisz DHCP snooping jako warunek DAI oraz role portów i ograniczenia RA Guard.

### Oczekiwane dowody

Zapisz wynik odczytu pamięci podręcznej sąsiadów i przechwycone pakiety przed awarią oraz po przywróceniu działania. Porównaj interfejs oraz adresy IP i MAC z wpisu z przechwyconą odpowiedzią. Gdy symulator pominie zdarzenie, opisz oczekiwane zachowanie oddzielnie od obserwacji.

### Sprawdź dane ARP dla adresów DHCP i statycznych {#compare-dai-binding-evidence}

W sieci VLAN przełącznika Catalyst z `DAI` dwa urządzenia wysyłają pakiety ARP z kontrolowanych portów dostępowych. Adresy IPv4 i MAC laptopa pasują do powiązania z inspekcji DHCP. Drukarka ze statycznym adresem nie ma powiązania DHCP ani pasującej reguły ARP `ACL`. Zapis pokazuje, że laptop przechodzi kontrolę, a przełącznik odrzuca pakiet ARP drukarki.

Porównaj drukarkę z zatwierdzonym wpisem inwentarza i statycznym powiązaniem na stosowanej liście ARP `ACL`. Po zatwierdzonej zmianie sprawdź oba urządzenia i potwierdź, że niezgodny adres nadal jest odrzucany. Dla każdej kontroli zapisz źródło powiązania i decyzję. [Przewodnik Cisco o dynamicznej inspekcji ARP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Awaria i przywrócenie działania

Przypisz powielony adres IPv6. Zachowaj dowód DAD, usuń duplikat i wyczyść nieaktualne wpisy. Potwierdź przywrócenie łączności.

### Sprawdź konflikt adresów IPv6 na podstawie dwóch zapisów {#verify-ipv6-address-conflict}

Skorzystaj z dostarczonych zapisów. Początkowo adres hosta jest tymczasowy. Następnie w przechwyconych pakietach pojawia się ogłoszenie sąsiada od drugiego hosta dla tego samego adresu docelowego. Pierwszy host zgłasza duplikat i nie używa adresu.

Zapis przywrócenia łączności pokazuje, że host używa zatwierdzonego adresu po zakończeniu wykrywania duplikatów adresów (DAD). Ping z tego adresu do innego urządzenia w tej samej sieci VLAN działa. Sam brak odpowiedzi w przechwyconych pakietach nie potwierdza przywrócenia łączności. W raporcie podaj zgodny adres docelowy, wynik sprawdzenia lokalnego adresu i ponownej próby w tej samej sieci VLAN. [Procedura DAD w sekcji 5.4 dokumentu RFC 4862](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Wynik do oddania i warunek zaliczenia

Oddaj **`08-arp-ndp-capture.md`** z celem, węzłami, ryzykiem, planem wycofania, dowodami stanu początkowego, awarii i naprawy oraz potwierdzeniem uporządkowania.

**Zaliczenie:** Rozróżnij rozwiązywanie adresów, osiągalność sąsiadów, wykrywanie routerów i wybór tras.

[Poprzedni etap (po angielsku)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Następny etap](/network-plus/network-plus-course-wireless-standards-technologies/)

### Powtarzalna procedura

W **trybie symulacji** filtruj ARP i ICMPv6 na łączu PC-A–SW1. Uruchom `arp -d` i `ping 10.10.10.1` na PC-A. Zapisz rozgłoszeniowe żądanie i odpowiedź unicast. Sprawdź `show ipv6 neighbors` na R1. Użyj `2001:db8:10::10/64` dla PC-A i `2001:db8:10::1/64` dla R1. Jeżeli symulator pomija DAD, zapisz osobno oczekiwaną sekwencję: źródło `::`, multicast węzła docelowego, zapytanie sąsiada i brak ogłoszenia dla wolnego adresu.

### Dokumenty egzaminacyjne

- [Cele egzaminu CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
