---
title: "CompTIA Network+ N10-009: Narzędzia sieciowe, przywracanie bramy i sąsiedzi"
date: 2023-07-29
toc: true
draft: false
description: "Sprawdź bramę i porównaj zapisy LLDP z obu końców łącza przełącznika z dokumentacją okablowania."
genre: ["CompTIA Network+", "N10-009", "Sieci komputerowe", "Kurs certyfikacyjny"]
tags: ["CompTIA Network+", "N10-009", "Narzędzia sieciowe", "Laboratorium sieciowe", "Diagnostyka sieci", "Przygotowanie do egzaminu"]
cover: /img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp
coverAlt: Atrakcyjna ilustracja w stylu kreskówkowym przedstawiająca specjalistę sieciowego pewnie korzystającego z różnych narzędzi i poleceń do diagnozowania sieci.
coverCaption: Wzmocnij swoje umiejętności rozwiązywania problemów sieciowych!
lastmod: 2027-01-02
archive-genres: ["Analiza WiFi", "Certyfikat CompTIA Network+", "Konfiguracja sieci", "Narzędzia sieciowe", "Narzędzia wiersza poleceń", "Przechwytywanie pakietów", "Rozwiązywanie problemów sieciowych", "Testowanie przepustowości"]
archive-tags: ["Analizator NetFlow", "Analizator protokołów", "Analizator WiFi", "arp", "Certyfikat Network Plus", "Dokumentacja i szkolenia", "Emulator terminala", "hostname", "ipconfig", "iperf", "Narzędzia programowe sieci", "netstat", "nslookup", "ping", "route", "Serwer TFTP", "show config", "show interface", "show route", "Skaner IP", "Tablice routingu", "Tester prędkości przepustowości", "traceroute"]
---

{{< section-alias "kliknij-tutaj-aby-wrócić-do-strony-kursu-network-plus" >}}

[Kliknij tutaj, aby wrócić do strony kursu Network Plus](/network-plus-start)

W dziedzinie sieci komputerowych posiadanie odpowiednich **narzędzi programowych sieci** i **narzędzi wiersza poleceń** może znacząco wpłynąć na skuteczne rozwiązywanie problemów i zarządzanie sieciami. Niezależnie od tego, czy przygotowujesz się do egzaminu certyfikacyjnego CompTIA Network+, czy po prostu chcesz rozwinąć swoje umiejętności sieciowe, zrozumienie tych narzędzi i poleceń jest niezbędne. W tym artykule przyjrzymy się kluczowym narzędziom programowym sieci i narzędziom wiersza poleceń, które każdy specjalista sieciowy powinien znać.

## Wprowadzenie

Specjaliści sieciowi korzystają z różnych narzędzi programowych i narzędzi wiersza poleceń, aby diagnozować problemy sieciowe, analizować ruch sieciowy i konfigurować urządzenia sieciowe. Narzędzia te pomagają monitorować wydajność sieci, identyfikować wąskie gardła i zapewniać płynne działanie sieci. Przyjrzyjmy się niektórym z najważniejszych narzędzi programowych sieci i narzędzi wiersza poleceń, które są powszechnie używane w branży.

______

## Narzędzia programowe sieci

| Narzędzie/Polecenie | Opis |
|--------------|-------------|
| **Analizator WiFi** | Analizator WiFi to narzędzie służące do badania i optymalizacji sieci bezprzewodowych. Dostarcza szczegółowych informacji o pobliskich punktach dostępowych, sile sygnału, zakłóceniach kanałów i innych istotnych parametrach. Dzięki analizatorowi WiFi administratorzy sieci mogą wybrać najlepsze kanały dla swoich sieci bezprzewodowych, wykrywać źródła zakłóceń i optymalizować wydajność WiFi. |
| **Analizator protokołów / Przechwytywanie pakietów** | Analizator protokołów (znany również jako narzędzie do przechwytywania pakietów) służy do przechwytywania i analizy ruchu sieciowego na poziomie pakietów. Pozwala specjalistom sieciowym na inspekcję pojedynczych pakietów, analizę protokołów, rozwiązywanie problemów sieciowych oraz przeprowadzanie ocen bezpieczeństwa sieci. Popularne analizatory protokołów to Wireshark i tcpdump, które oferują rozbudowane funkcje przechwytywania i analizy pakietów sieciowych. |
| **Tester prędkości przepustowości** | Tester prędkości przepustowości mierzy szybkość i jakość połączenia internetowego. Pomaga ocenić wydajność sieci i zidentyfikować potencjalne ograniczenia przepustowości. Narzędzia takie jak Ookla Speedtest i Fast.com są powszechnie używane do pomiaru prędkości wysyłania i pobierania, opóźnień oraz innych parametrów wydajności sieci. |
| **Skaner portów** | Skaner portów to narzędzie sieciowe służące do wykrywania otwartych portów na docelowym systemie. Umożliwia administratorom sieci ocenę bezpieczeństwa poprzez identyfikację otwartych portów, które mogą być podatne na ataki. Nmap to popularne i potężne narzędzie do skanowania portów, które może wykrywać otwarte porty, identyfikować usługi działające na tych portach oraz dostarczać informacji o potencjalnych lukach bezpieczeństwa. |
| **Serwer Trivial File Transfer Protocol (TFTP)** | Serwer Trivial File Transfer Protocol (TFTP) umożliwia łatwy transfer plików między urządzeniami sieciowymi. Jest powszechnie używany do przesyłania plików konfiguracyjnych, aktualizacji oprogramowania układowego i innych plików związanych z siecią. Oprogramowanie takie jak Tftpd32 i SolarWinds TFTP Server jest szeroko stosowane jako serwery TFTP. |
| **Analizatory NetFlow** | Analizatory NetFlow zbierają i analizują dane przepływu z urządzeń sieciowych, dostarczając informacji o wzorcach ruchu sieciowego, wykorzystaniu przepustowości i wydajności aplikacji. Pomagają w monitorowaniu sieci, planowaniu pojemności i rozwiązywaniu problemów. Narzędzia takie jak SolarWinds NetFlow Traffic Analyzer i PRTG Network Monitor oferują kompleksowe możliwości analizy NetFlow. |
| **Emulator terminala** | Emulator terminala pozwala specjalistom sieciowym na dostęp i zarządzanie zdalnymi urządzeniami za pomocą interfejsów wiersza poleceń (CLI). Zapewnia tekstowy interfejs do konfigurowania i rozwiązywania problemów z urządzeniami sieciowymi. Popularne emulatory terminala to PuTTY (dla Windows) oraz Terminal (wbudowany w macOS i Linux). |
| **Skaner IP** | Skaner IP służy do wykrywania aktywnych hostów i urządzeń w sieci. Skanuje zakres adresów IP, aby zidentyfikować urządzenia aktualnie online. Advanced IP Scanner i Angry IP Scanner to popularne narzędzia do skanowania IP, które dostarczają informacji o wykrytych urządzeniach, takich jak adres IP, adres MAC i otwarte porty. |

### Wybierz sposób przesyłania plików do urządzeń (cel 1.4)

Starszy punkt dostępowy odczytuje publiczny obraz startowy przez TFTP. W zatwierdzonym przechwyceniu pierwsze żądanie trafia na port UDP 69. Serwer odpowiada z portu wybranego dla tego transferu. TFTP nie zapewnia uwierzytelniania użytkowników ani szyfrowania. Ogranicz wyjątek do odczytu z sieci wdrożeniowej. Konfiguracje z danymi uwierzytelniającymi przesyłaj przez uwierzytelnioną i szyfrowaną usługę. Sprawdź obraz i potwierdź odmowę dostępu spoza tej sieci przed zatwierdzeniem. [Specyfikacja TFTP, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Narzędzia wiersza poleceń

| Narzędzie/Polecenie | Opis |
|--------------|-------------|
| **Ping** | Polecenie ping to podstawowe narzędzie do diagnozowania sieci, używane do testowania łączności między urządzeniami. Wysyła komunikat ICMP Echo Request do docelowego adresu IP i oczekuje na odpowiedź ICMP Echo Reply. Analizując czas odpowiedzi ping oraz wskaźnik sukcesu, administratorzy sieci mogą określić, czy urządzenie jest osiągalne oraz ocenić opóźnienia w sieci. |
| **ipconfig / ifconfig / ip** | Polecenie ipconfig w systemie Windows, ifconfig w systemach Linux i macOS oraz ip w nowoczesnych dystrybucjach Linux służą do przeglądania i konfigurowania interfejsów sieciowych na urządzeniu. Dostarczają informacji o adresach IP, maskach podsieci, bramach domyślnych oraz innych parametrach interfejsów sieciowych. |
| **nslookup / dig** | Polecenie nslookup w systemie Windows oraz dig w systemach Linux i macOS służą do zapytań do serwerów DNS (Domain Name System) i pobierania informacji o nazwach domen, adresach IP oraz innych rekordach DNS. Te polecenia pomagają w rozwiązywaniu problemów z DNS i weryfikacji konfiguracji DNS. |
| **traceroute / tracert** | Polecenie traceroute w systemach Linux i macOS oraz tracert w systemie Windows służy do śledzenia trasy, jaką pakiety pokonują od urządzenia źródłowego do docelowego. Pokazuje pośrednie routery oraz ich czasy odpowiedzi, co pomaga administratorom sieci identyfikować opóźnienia i problemy z trasowaniem. |
| **arp** | Polecenie arp wyświetla i modyfikuje pamięć podręczną protokołu Address Resolution Protocol (ARP), która mapuje adresy IP na adresy MAC w lokalnej sieci. Pomaga w rozwiązywaniu problemów z łącznością sieciową oraz konfliktami adresów MAC. |
| **netstat** | Polecenie netstat dostarcza informacji o połączeniach sieciowych, nasłuchujących portach oraz statystykach sieci na urządzeniu. Pomaga monitorować aktywność sieciową, identyfikować otwarte porty oraz diagnozować problemy sieciowe. |
| **hostname** | Polecenie hostname wyświetla nazwę hosta urządzenia. Jest przydatne do identyfikacji urządzeń w sieci i może być używane w różnych zadaniach administracji siecią. |
| **route** | Polecenie route służy do przeglądania i modyfikowania tablicy routingu na urządzeniu. Wyświetla tablicę routingu IP, która zawiera informacje o celach sieciowych oraz powiązanych routerach następnego skoku. To polecenie jest kluczowe do rozwiązywania problemów z trasowaniem i konfigurowania tras statycznych. |
| **telnet** | Polecenie telnet pozwala specjalistom sieciowym na nawiązanie sesji wiersza poleceń zdalnie na innym urządzeniu. Jest powszechnie używane do zdalnego zarządzania, konfiguracji i diagnozowania urządzeń sieciowych. |
| **tcpdump** | Polecenie tcpdump to potężne narzędzie do przechwytywania pakietów dostępne w systemach Linux i macOS. Przechwytuje pakiety sieciowe i umożliwia szczegółową analizę ruchu sieciowego. Tcpdump oferuje rozbudowane opcje filtrowania, aby skupić się na konkretnych protokołach lub warunkach sieciowych. |
| **nmap** | Nmap to wszechstronne narzędzie do skanowania sieci, używane do wykrywania hostów, enumeracji usług oraz wykrywania podatności. Może skanować duże sieci i dostarcza szczegółowych informacji o wykrytych hostach, otwartych portach oraz działających usługach. |


______

## Podstawowe polecenia platform sieciowych

Oprócz wcześniej wymienionych narzędzi wiersza poleceń, administratorzy sieci często używają poleceń specyficznych dla danej platformy do zarządzania i diagnozowania urządzeń sieciowych. Oto kilka powszechnie używanych podstawowych poleceń platform sieciowych:

| Narzędzie/Polecenie | Opis |
|--------------|-------------|
| **`show interface`** | Polecenie `show interface` wyświetla szczegółowe informacje o interfejsach sieciowych na urządzeniu. Dostarcza statystyki, parametry konfiguracji oraz status operacyjny każdego interfejsu. To polecenie jest pomocne przy diagnozowaniu problemów związanych z interfejsami oraz monitorowaniu ich wydajności. |
| **`show config`** | Polecenie `show config` służy do przeglądania konfiguracji urządzenia sieciowego. Wyświetla bieżącą konfigurację, w tym ustawienia interfejsów, protokoły routingu, listy kontroli dostępu (ACL) oraz inne konfiguracje specyficzne dla urządzenia. Administratorzy sieci często używają tego polecenia do weryfikacji konfiguracji i rozwiązywania problemów z konfiguracją. |
| **`show route`** | Polecenie `show route` pokazuje tablicę routingu urządzenia sieciowego. Wyświetla trasy poznane przez urządzenie oraz powiązane routery następnego skoku. Administratorzy sieci polegają na tym poleceniu, aby weryfikować informacje o routingu, diagnozować problemy z trasowaniem i zapewniać prawidłowe przekazywanie pakietów. |

**Konfiguracja (5.5).** Znaczenie `show config` w tabeli zależy od platformy. W Cisco IOS polecenie `show running-config` wyświetla aktywną konfigurację, a `show startup-config` zapisaną konfigurację startową. Różnica wyjaśnia, dlaczego po restarcie zmiana może zniknąć.

**Przełącznik (5.5).** W wymaganiach egzaminacyjnych widnieje `show mac-address-table`. Wiele przełączników Cisco używa `show mac address-table`. Porównaj poznany adres MAC, VLAN i port z przypisaniem portu dostępowego w `show vlan`. Jeśli stacja powinna należeć do VLAN 30, a oba widoki pokazują port w VLAN 20, sprawdź przypisanie portu przed zmianą ustawień IP stacji.

______

## Uwagi dotyczące korzystania z narzędzi i poleceń sieciowych

Chociaż narzędzia programowe i polecenia wiersza poleceń są cennymi zasobami dla specjalistów sieciowych, warto pamiętać o kilku kwestiach:

### Przegląd konfiguracji urządzenia

Przed użyciem narzędzi i poleceń sieciowych upewnij się, że masz odpowiednie uprawnienia i dostęp do zarządzanych urządzeń. Ważne jest, aby przejrzeć konfiguracje urządzeń i zrozumieć potencjalny wpływ wszelkich zmian lub wykonywanych poleceń.

### Tablice routingu

Podczas analizy ruchu sieciowego lub rozwiązywania problemów z trasowaniem, zrozumienie tablicy routingu urządzeń sieciowych jest niezbędne. Tablica routingu decyduje o tym, jak pakiety są przekazywane w sieci, a posiadanie dokładnych i aktualnych informacji o routingu jest kluczowe dla skutecznego zarządzania siecią.

### Dokumentacja i szkolenia

Narzędzia programowe i polecenia wiersza poleceń często mają obszerną dokumentację i dostępne materiały szkoleniowe. Wykorzystaj te zasoby, aby zapoznać się z funkcjami i możliwościami używanych narzędzi. Kandydaci na egzamin CompTIA Network+ mogą odwołać się do oficjalnych celów egzaminu CompTIA Network+ oraz materiałów do nauki, aby uzyskać dogłębne omówienie narzędzi i poleceń sieciowych.

## Powtarzalna kolejność diagnozowania usługi

1. Sprawdź stan interfejsu i przydzielony adres. (`ipconfig /all`, `ip addr`)
2. Sprawdź bramę lokalną. (`ping <gateway-address>`)
3. Sprawdź zatwierdzony adres docelowy IP bez korzystania z DNS. (`ping <approved-test-address>`)
4. Zapytaj znany resolwer i porównaj odpowiedź DNS z oczekiwaną. (`nslookup example.com`, `dig example.com`)
5. Sprawdź tablicę routingu i prześledź trasę. (`route`, `ip route`, `tracert example.com`, `traceroute example.com`)
6. Sprawdź procesy nasłuchujące na portach lokalnych. (`netstat -ano`, `ss -tulpn`)
7. Określ pytanie i zakres przed rejestracją pakietów. (Wireshark, `tcpdump`)

## Dobór narzędzia do pytania

| Pytanie | Pierwsze narzędzie | Kolejna kontrola |
|---|---|---|
| **Czy ustawienia lokalne hosta są poprawne?** | `ipconfig`, `ip`, `ifconfig` | Porównaj adres, prefiks, bramę i ustawienia DNS z planem sieci. |
| **Czy istnieje trasa do celu?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) · Linux `ip route` | Sprawdź pasujący prefiks i następny skok. Prześledź ścieżkę, aby ustalić, które skoki odpowiadają. |
| **Czy DNS odpowiada?** | `nslookup`, `dig` | Odpytaj znany serwer rozwiązujący nazwy i porównaj odpowiedź z odpowiedzią serwera autorytatywnego. |
| **Która usługa nasłuchuje lokalnie?** | `netstat`, `ss` | Powiąż port z procesem i potwierdź właściciela usługi. |
| **Co przeszło przez interfejs?** | Wireshark, `tcpdump` | Zapisz krótki przechwyt w formacie pcapng i zanotuj filtr. |
| **Które hosty udostępniają usługę?** | Nmap | Sprawdzaj wyłącznie systemy objęte zgodą. |

Trzeci skok nie odpowiada, lecz czwarty i cel odpowiadają. Ruch z tego śladu był przekazywany dalej. Routery czasem ograniczają odpowiedzi ICMP. Przetestuj usługę przed zgłoszeniem awarii. [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

[Microsoft nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) · [Microsoft netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) · [Oficjalny podręcznik Nmap](https://nmap.org/book/man.html). Zapisz czas obserwacji, interfejs, adres źródłowy, cel, polecenie i wynik.

______

## Podsumowanie

Narzędzia programowe i polecenia wiersza poleceń odgrywają kluczową rolę w diagnozowaniu, analizie i konfiguracji sieci. Poznając i rozumiejąc te narzędzia, specjaliści sieciowi mogą efektywnie zarządzać i utrzymywać sieci, zapewniając optymalną wydajność i niezawodność. Niezależnie od tego, czy przygotowujesz się do egzaminu certyfikacyjnego CompTIA Network+, czy chcesz rozwijać swoje umiejętności sieciowe, opanowanie tych narzędzi wzmocni Twoją pozycję w pracy z sieciami.

## Bibliografia

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Ookla Speedtest](https://www.speedtest.net/)
- [Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [SolarWinds TFTP Server](https://www.solarwinds.com/free-tools/free-tftp-server)
- [Cele Network+ CompTIA](https://www.comptia.org/certifications/network)
- [Dokumentacja poleceń systemu Windows: nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Dokumentacja poleceń systemu Windows: netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Oficjalny podręcznik Nmap](https://nmap.org/book/man.html)
- [Aktualne cele egzaminu CompTIA Network+ N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Porównanie protokołów wykrywania sąsiadów (cel 5.5)

LLDP to niezależny od producenta protokół IEEE do wykrywania urządzeń w warstwie łącza danych. CDP to własny protokół wykrywania firmy Cisco. Po włączeniu oba przekazują sąsiadom identyfikator, port i możliwości urządzenia. Wybierz protokół obsługiwany na obu końcach, sprawdź powiązanie portu lokalnego z portem sąsiada i zastosuj zasady bezpieczeństwa przed włączeniem wykrywania w niezaufanych segmentach.

### Sprawdź łącze nadrzędne z obu stron {#verify-uplink-neighbor}

Zatwierdzony plan okablowania przewiduje połączenie przełączników A i B. Aktualny zapis LLDP na łączu nadrzędnym wskazuje przełącznik C. Przełącznik C zgłasza z kolei przełącznik A na odpowiadającym porcie. Porównaj lokalne interfejsy i ogłaszane identyfikatory portów zdalnych z dokumentacją. Stary wpis sąsiada lub jedna etykieta portu stanowi słabszy dowód.

Zapisz rozbieżność topologii i poproś właściciela sieci o prześledzenie przewidzianego kabla przed zmianą. Po naprawie sprawdź, czy oba przełączniki wskazują właściwego sąsiada i port. [Dokumentacja Cisco dotycząca monitorowania LLDP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Interpretacja danych o zasilaniu i rozwiązywaniu adresów (cel 5.5)

**Zasilanie.** Na zgodnych przełącznikach PoE rodzina poleceń `show power` podaje dane o zasilaniu. Na Cisco Catalyst polecenie `show power inline` pokazuje budżet mocy, zużycie i stan portów. Z budżetu 120 W przydzielono 110 W. Nowy punkt dostępowy wymaga 15 W, czyli o 5 W więcej niż pozostałe 10 W. Sprawdź limit portu i przyczynę odmowy, zanim uznasz kabel za wadliwy.

**Sąsiedzi.** Na zgodnym routerze użyj `show arp` i porównaj każdy adres IPv4 z adresem sprzętowym oraz interfejsem lokalnym. Po połączeniu z SRV1 przez R1 stacja PC-A powinna znać adres MAC lokalnej bramy. R1 ustala adres serwera w bezpośrednio podłączonej sieci VLAN serwerów. Brak wpisu przed pojawieniem się ruchu mówi niewiele. Powtórz kontrolę po dozwolonej próbie połączenia.

Jeśli symulator nie obsługuje PoE, przećwicz interpretację podanych wartości. Oznacz obliczenia oddzielnie od wyników odczytanych z urządzenia.

### Dobór dowodów przy awarii w jednym kierunku (cel 5.5)

Wykres pokazuje żądania bez odpowiedzi. Opiekun usługi potwierdza udane transakcje. Sprawdź punkt pomiarowy, zanim stwierdzisz utratę pakietów.

| Pytanie | Przydatny dowód |
|---|---|
| Czy monitor zarejestrował oba kierunki? | Porównaj porty źródłowe i kierunki kopiowania ruchu na przełączniku z udokumentowaną trasą. Przeciążony port docelowy gubi kopie nawet wtedy, gdy ruch produkcyjny dociera poprawnie. |
| Czy istnieje osobna kopia ruchu na łączu? | Sieciowy punkt dostępu testowego (TAP) kopiuje ruch do analizy. Niektóre modele rozdzielają kierunki na dwa wyjścia. Sprawdź oba wejścia w zatwierdzonym zapisie monitoringu. |
| Czy kabel dochodzi do właściwego gniazda? | Generator tonu i sonda identyfikują odcinek. Tester kabli sprawdza połączenia żył. Żadne z tych narzędzi nie wykrywa zakłóceń radiowych. |
| Czy kanał radiowy jest zajęty? | Analizator Wi-Fi pokazuje pobliskie sieci, kanały i poziomy sygnału. Porównaj je z licznikami czasu zajęcia kanału w punkcie dostępowym. Test prędkości mierzy przepływność na wybranej trasie. |

**Decyzja.** W przykładzie monitor rejestrował tylko kierunek żądań. Odnotuj lukę w monitoringu i porównaj zatwierdzoną próbkę z obu kierunków z tą samą transakcją w dzienniku aplikacji. Zachowaj wyłącznie dozwolone dane.

## Następne kroki {#next-steps}

Przeczytaj [Rozwiązywanie typowych problemów sieciowych (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/), a następnie wróć do [kursu Network+](/network-plus-start/).

## Laboratorium etapowe, etap 26: narzędzia sieciowe

Otwórz [wspólną topologię](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz `26-before`.

**Cel i zadania.** Utwórz folder dowodów ze znacznikami UTC. Zapisz adresy, wpisy sąsiadów, trasy, wyniki DNS, gniazda i próby połączeń. Dodaj dozwolony przepływ i przykładowy wynik dla SRV1. Zapisz platformę, polecenie, oczekiwany i zaobserwowany wynik oraz interpretację.

### Oczekiwane dowody {#expected-evidence}

Zapisz wyniki poleceń, dane pakietów, liczniki lub schematy potwierdzające wynik każdej próby. Porównaj obserwacje z topologią i planem adresacji. Wyjaśnij każdą rozbieżność przed zmianą stanu laboratorium.

### Awaria i przywrócenie działania

Ustaw błędną bramę domyślną na PC-A. Sprawdź osobno łącze lokalne, trasę, DNS i usługę. Przywróć poprawną bramę, sprawdź usługę i zakończ przechwytywanie.

### Wynik do oddania i warunek zaliczenia

Oddaj **`26-tool-transcript.txt`** z celem, węzłami, ryzykiem, planem wycofania, dowodami stanu początkowego, awarii i naprawy oraz potwierdzeniem uporządkowania.

**Zaliczenie:** Uzasadnij diagnozę dowodami z zakresu ćwiczenia. Wymień wykonane polecenia i wskaż zapisane wyniki stanowiące podstawę diagnozy. Po przywróceniu usługi powtórz jej test i zapisz wynik.

[Poprzedni etap (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Następny etap](/network-plus/network-troubleshooting-methodology/)

### Powtarzalna procedura

Uruchom `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1` i `nslookup app.lab.example` w konsoli PC-A w Packet Tracer. Na routerze i przełączniku użyj poleceń `show` ze wspólnej topologii. Zapisz pakiety w **trybie symulacji**. Przykładowy wiersz `10.10.30.10 tcp/80 open http` przedstawia zaobserwowaną usługę. Wykazanie podatności wymaga osobnych dowodów.

### Dokumenty egzaminacyjne

- [Cele egzaminu CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Nmap](https://nmap.org/book/man.html)
