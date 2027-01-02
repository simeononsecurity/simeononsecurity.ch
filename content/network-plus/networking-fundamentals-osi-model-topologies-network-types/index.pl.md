---
title: "CompTIA Network+ N10-009: śledzenie pakietów OSI i weryfikacja tuneli"
date: 2023-07-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Śledź pakiety w sieciach VLAN i wirtualnych. Sprawdź przekazywanie GRE i ochronę IPsec na potrzeby N10-009."
genre: ["Technologia", "Tworzenie sieci", "Infrastruktura IT", "Architektura sieci", "Informatyka", "Transmisja danych", "Technologia informacyjna", "Bezpieczeństwo sieci", "Zarządzanie siecią", "Internet"]
tags: ["podstawy sieci", "Model OSI", "topologie sieci", "typy sieci", "enkapsulacja danych", "warstwy sieci", "Topologia siatki", "topologia gwiazdy", "topologia magistrali", "topologia pierścienia", "topologia hybrydowa", "sieć peer-to-peer", "sieć klient-serwer", "LAN", "MAN", "WAN", "WLAN", "PAN", "CAN", "SAN", "SDWAN", "MPLS", "mGRE", "vSwitch", "vNIC", "NFV", "hiperwizor", "łącza satelitarne", "DSL", "internet kablowy", "linia dzierżawiona", "metro-optyczny"]
cover: "/img/cover/A_symbolic_illustration_of_interconnected_nodes.webp"
coverAlt: "Symboliczna ilustracja połączonych węzłów tworzących sieć."
coverCaption: "Uwolnienie mocy podstaw sieci."
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Wróć do kursu Network+](/network-plus-start)

Podstawy sieci odgrywają kluczową rolę w dzisiejszym połączonym świecie. Niezależnie od tego, czy chodzi o przeglądanie Internetu, wysyłanie wiadomości e-mail czy strumieniowe przesyłanie filmów, wszystkie te czynności opierają się na solidnej infrastrukturze sieciowej. W tym artykule przedstawimy przegląd **podstaw sieci**, zaczynając od **modelu OSI** i **koncepcji enkapsulacji**. Zbadamy również różne ** topologie sieciowe** i ich charakterystykę.

## Przegląd modelu OSI i koncepcji enkapsulacji

Model **OSI (współdziałanie systemów otwartych)** to ramy koncepcyjne, które definiują funkcje sieci w siedmiu różnych warstwach. Każda warstwa ma określone obowiązki i współdziała z warstwami powyżej i poniżej. Zrozumienie modelu OSI jest niezbędne do zrozumienia, w jaki sposób dane są przesyłane i przetwarzane w sieci.

### Warstwy modelu OSI

{{< youtube id="G7aVKgGUe9c" >}}

1. **Warstwa 1 - Fizyczna**: Warstwa fizyczna zajmuje się faktyczną transmisją i odbiorem nieprzetworzonych strumieni bitów za pośrednictwem mediów fizycznych, takich jak przewody miedziane, kable światłowodowe lub połączenia bezprzewodowe.

2. **Warstwa 2 - Łącza danych**: Warstwa łącza danych przenosi ramki między bezpośrednio połączonymi interfejsami sieciowymi. Odbiorniki Ethernet wykrywają uszkodzenia za pomocą sekwencji kontrolnej ramki i odrzucają ramki, które nie przeszły kontroli.

3. **Warstwa 3 - Sieć**: Warstwa sieci ułatwia trasowanie pakietów danych od źródła do miejsca docelowego przez wiele węzłów sieci. Zajmuje się kwestiami związanymi z **przeciążeniem sieci**, **routingiem pakietów** i **adresowaniem IP**.

4. **Warstwa 4 - Transport**: Protokoły transportowe przenoszą dane między punktami końcowymi aplikacji. TCP zapewnia niezawodne dostarczanie we właściwej kolejności za pomocą potwierdzeń i retransmisji. UDP wysyła datagramy bez gwarancji dostarczenia. Wybierz sposób transportu odpowiedni do potrzeb aplikacji. Zobacz [specyfikację UDP](https://www.rfc-editor.org/rfc/rfc768) (RFC 768).

5. **Warstwa 5 - Sesja**: Warstwa sesji ustanawia, utrzymuje i kończy sesje komunikacyjne między aplikacjami. Zarządza **kontrolą dialogu** i **synchronizacją** między urządzeniami.

6. **Warstwa 6 - Prezentacja**: Warstwa prezentacji skupia się na **składzie** i **semantyce** informacji wymienianych między aplikacjami. Obsługuje **szyfrowanie danych**, **kompresję** i **formatowanie** w celu właściwej interpretacji.

7. **Warstwa 7 - Aplikacja**: Warstwa aplikacji reprezentuje rzeczywiste aplikacje i usługi sieciowe używane przez użytkowników końcowych. Zapewnia usługi takie jak **mail**, **transfer plików**, **przeglądanie stron internetowych** i **zdalny dostęp**.

### Enkapsulacja i dekapsulacja danych w kontekście modelu OSI

{{< youtube id="_fPzeQ9PHhA" >}}

Enkapsulacja danych to proces dodawania nagłówków i zwiastunów specyficznych dla protokołu do ładunku w każdej warstwie modelu OSI. Ta enkapsulacja umożliwia przesyłanie danych przez sieć i dotarcie do zamierzonego miejsca docelowego. I odwrotnie, dekapsulacja polega na usunięciu dodanych nagłówków i zwiastunów w każdej warstwie modelu OSI w celu wyodrębnienia oryginalnego ładunku.

W kontekście modelu OSI następujące elementy przyczyniają się do enkapsulacji i dekapsulacji danych:

- **Nagłówek Ethernet**: Nagłówek Ethernet zawiera źródłowy i docelowy adres MAC oraz pole typu lub długości. Sekwencja kontrolna znajduje się w stopce ramki.

- **Nagłówek protokołu internetowego (IP)**: Nagłówek IP zawiera źródłowy i docelowy adres IP, identyfikację pakietu, czas życia i inne istotne parametry dla komunikacji opartej na protokole IP.

- Nagłówki **Transmission Control Protocol (TCP)/User Datagram Protocol (UDP)**: Oba nagłówki zawierają numery portów i pole sumy kontrolnej. TCP zawiera numer sekwencyjny. UDP zawiera pole długości.

- **Flagi TCP**: Flagi TCP wskazują konkretne funkcje kontrolne i opcje podczas sesji TCP. Obejmują one flagi do nawiązywania połączeń, potwierdzania danych, kończenia połączeń i inne.

- **Ładunek**: Ładunek to rzeczywiste dane, które są przesyłane, takie jak strona internetowa, wiadomość e-mail lub plik multimedialny.

- **Maximum Transmission Unit (MTU)**: MTU reprezentuje maksymalny rozmiar pakietu danych, który może być przesyłany przez sieć bez fragmentacji.

## Badanie topologii sieci i ich charakterystyki

{{< youtube id="zbqrNg4C98U" >}}

Topologie sieci definiują fizyczny lub logiczny układ urządzeń sieciowych i połączeń między nimi. Każda topologia ma swoje mocne i słabe strony, a wybór odpowiedniej topologii zależy od różnych czynników, takich jak skalowalność, odporność na błędy i koszty.

### Topologia siatki

W **pełnej topologii siatki** każde urządzenie jest połączone z każdym innym urządzeniem, tworząc w pełni połączoną sieć. Taka redundancja zapewnia wysoką odporność na awarie, ale może być kosztowna i skomplikowana w implementacji. Topologie siatkowe są powszechnie stosowane w infrastrukturze krytycznej i środowiskach obliczeniowych o wysokiej wydajności.

W **częściowej topologii siatki** tylko wybrane pary urządzeń mają bezpośrednie łącza. Narysuj rzeczywiste połączenia, aby ustalić, które awarie zniesie sieć.

### Topologia gwiazdy/koncentratora i szprychy

W ** topologii gwiazdy** wszystkie urządzenia są podłączone do centralnego koncentratora lub przełącznika. Koncentrator działa jako centralny punkt połączenia, ułatwiając komunikację między urządzeniami. Ta topologia jest łatwa w zarządzaniu i zapewnia scentralizowaną kontrolę, ale może stworzyć pojedynczy punkt awarii, jeśli koncentrator ulegnie awarii.

### Topologia magistrali

W ** topologii magistrali** wszystkie urządzenia są podłączone do pojedynczej linii komunikacyjnej, zwanej magistralą. Dane są przesyłane sekwencyjnie wzdłuż magistrali, a urządzenia odbierają przeznaczone dla nich dane. Topologie magistrali są proste i opłacalne, ale mogą doświadczać przeciążenia sieci i mają ograniczoną skalowalność.

### Topologia pierścienia

W ** topologii pierścienia**, urządzenia są połączone w okrągły łańcuch, z każdym urządzeniem łączącym się z następnym i ostatnim urządzeniem łączącym się z pierwszym. Dane krążą w jednym kierunku wokół pierścienia. Topologie pierścieniowe oferują sprawiedliwy dostęp i mogą obsługiwać duże obciążenia, ale mogą być narażone na zakłócenia sieci w przypadku awarii urządzenia.

### Topologia hybrydowa

**Topologia hybrydowa** łączy w sobie wiele topologii, tworząc bardziej elastyczną i skalowalną sieć. Na przykład, połączenie topologii gwiazdy i pierścienia może zapewnić redundancję i odporność na błędy przy jednoczesnym zachowaniu skalowalności.

## Typy i charakterystyka sieci

{{< youtube id="6a-roIeJ_a4" >}}

Sieć obejmuje różne typy sieci, z których każda zaspokaja określone potrzeby i przypadki użycia. Oto kilka popularnych typów sieci:

### Sieć równorzędna (P2P) {#sieć-peer-to-peer-p2p}

W **sieci peer-to-peer (P2P)**, urządzenia łączą się ze sobą bezpośrednio, bez polegania na scentralizowanym serwerze. Sieci P2P są często wykorzystywane do udostępniania plików, aplikacji do współpracy i systemów zdecentralizowanych.

### Sieć klient-serwer

Sieć **klient-serwer** obejmuje klientów, którzy żądają usług lub zasobów, oraz serwery, które dostarczają te usługi lub zasoby. Sieci klient-serwer są szeroko stosowane w środowiskach korporacyjnych, gdzie scentralizowana kontrola i zarządzanie zasobami są niezbędne.

### Sieć lokalna (LAN)

**Sieć lokalna (LAN)** obejmuje niewielki obszar geograficzny, taki jak budynek biurowy lub dom. Umożliwia ona urządzeniom w sieci komunikację i współdzielenie zasobów. Sieci LAN są powszechnie używane do komunikacji wewnętrznej, udostępniania plików i drukarek.

### Sieć metropolitalna (MAN)

**Sieć metropolitalna (MAN)** obejmuje większy obszar geograficzny niż sieć LAN, ale mniejszy niż sieć WAN. Łączy ona wiele sieci LAN w obrębie miasta lub regionu metropolitalnego. Sieci MAN są często używane przez organizacje, które wymagają szybkiej łączności między swoimi oddziałami lub kampusami.

### Sieć rozległa (WAN)

**Sieć rozległa (WAN)** obejmuje duży obszar geograficzny, łącząc wiele sieci LAN lub MAN w różnych miastach, krajach lub kontynentach. Sieci WAN opierają się na różnych technologiach komunikacyjnych, takich jak linie dzierżawione, satelity i sieci optyczne, do przesyłania danych na duże odległości.

### Bezprzewodowa sieć lokalna (WLAN)

**Bezprzewodowa sieć lokalna (WLAN)** zapewnia bezprzewodową łączność na ograniczonym obszarze, zazwyczaj przy użyciu technologii Wi-Fi. Sieci WLAN są powszechnie spotykane w domach, biurach, kawiarniach i miejscach publicznych, umożliwiając użytkownikom podłączanie urządzeń bez fizycznych kabli.

### Sieć osobista (PAN)

**Sieć osobista (PAN)** obejmuje niewielki obszar, zazwyczaj w obrębie miejsca pracy danej osoby lub w jej bezpośrednim otoczeniu. Umożliwia komunikację między urządzeniami osobistymi, takimi jak smartfony, tablety i urządzenia do noszenia.

### Sieć kampusowa (CAN)

**Sieć kampusowa (CAN)** to sieć obejmująca kampus uniwersytecki lub duży kampus korporacyjny. Zapewnia ona łączność z różnymi budynkami i obiektami na terenie kampusu, ułatwiając komunikację i współdzielenie zasobów.

### Sieć pamięci masowej (SAN)

**Sieć SAN (Storage Area Network)** jest wyspecjalizowaną siecią przeznaczoną do przechowywania danych. Umożliwia ona wielu serwerom dostęp do współdzielonych zasobów pamięci masowej, takich jak macierze dyskowe lub biblioteki taśmowe, za pośrednictwem szybkiego połączenia.

### Sieć rozległa definiowana programowo (SDWAN)

**SDWAN (Software-Defined Wide Area Network)** to technologia, która upraszcza zarządzanie i konfigurację sieci WAN poprzez oddzielenie płaszczyzny kontroli sieci od sprzętu bazowego. Zapewnia scentralizowaną kontrolę i umożliwia organizacjom dynamiczne zarządzanie infrastrukturą WAN.

### Wieloprotokołowe przełączanie etykiet (MPLS)

**Komutacja etykiet wieloprotokołowych (MPLS)** przekazuje ruch na podstawie etykiet. Operatorzy używają MPLS do kierowania ruchem i świadczenia usług sieciowych. Samo MPLS nie szyfruje ani nie uwierzytelnia pakietów. Gdy potrzebna jest poufność lub integralność, dodaj odpowiednie szyfrowanie.

### Enkapsulacja wielopunktowa mGRE {#multipoint-generic-routing-encapsulation-mgre}

**Multipoint Generic Routing Encapsulation (mGRE)** to technika wykorzystywana do tworzenia wirtualnych sieci prywatnych (VPN) poprzez enkapsulację pakietów danych i wysyłanie ich przez sieć wielopunktową. Umożliwia ona wydajną komunikację między wieloma lokalizacjami lub punktami końcowymi.

### Sprawdź, co chroni tunel GRE (cele 1.4 i 1.8) {#verify-gre-forwarding-and-ipsec-protection}

Według zapisu z laboratorium oddział osiąga węzeł centralny przez sieć bazową. Węzeł usuwa enkapsulację GRE z pakietu testowego i przekazuje go do podsieci testowej. Obie bramy zgłaszają brak asocjacji bezpieczeństwa IPsec dla tego ruchu, choć polityka wymaga szyfrowania IPsec.

Zapisz, że przekazanie pakietu testowego się powiodło. Wymóg szyfrowania pozostaje niespełniony. Po zatwierdzonej zmianie sprawdź szyfrowanie w odpowiedniej asocjacji oraz selektory ruchu i porównaj liczniki chronionych pakietów podczas tego samego testu. GRE zapewnia enkapsulację. Szyfrowanie wymaga oddzielnego mechanizmu.

[Nagłówek GRE i ładunek](https://www.rfc-editor.org/rfc/rfc2784.html#section-2) · [Asocjacje bezpieczeństwa IPsec](https://www.rfc-editor.org/rfc/rfc4301.html#section-4.1)

## Koncepcje sieci wirtualnych

{{< youtube id="A29g5-Os-u8" >}}

Technologie wirtualizacji zrewolucjonizowały sposób projektowania i zarządzania sieciami. Oto kilka koncepcji sieci wirtualnych:

### Przełącznik wirtualny (vSwitch) {#vswitch}

**vSwitch**, czyli wirtualny przełącznik, to oparty na oprogramowaniu przełącznik sieciowy, który działa w zwirtualizowanym środowisku, takim jak hiperwizor. Umożliwia on komunikację między maszynami wirtualnymi (VM) i łączy je z siecią fizyczną.

### Wirtualna karta sieciowa (vNIC)

**Wirtualna karta sieciowa (vNIC)** to zwirtualizowana karta sieciowa, która emuluje fizyczną kartę sieciową w maszynie wirtualnej. Umożliwia ona maszynom wirtualnym komunikację z wirtualnym przełącznikiem i siecią fizyczną.

### Wirtualizacja funkcji sieciowych (NFV)

**Wirtualizacja funkcji sieciowych (NFV)** to podejście, które wirtualizuje funkcje sieciowe, takie jak zapory ogniowe, routery i load balancery, uruchamiając je na standardowych serwerach zamiast na dedykowanych urządzeniach sprzętowych. Oferuje elastyczność, skalowalność i oszczędność kosztów infrastruktury sieciowej.

### Hiperwizor

**Hiperwizor** to warstwa oprogramowania, która umożliwia tworzenie i zarządzanie maszynami wirtualnymi. Zapewnia abstrakcję sprzętową, umożliwiając uruchamianie wielu maszyn wirtualnych na jednym serwerze fizycznym.

### Znajdź nieprawidłowe przypisanie VLAN na przełączniku wirtualnym {#find-virtual-switch-vlan-mismatch}

Wykonaj ćwiczenie na dostarczonych zapisach, bez symulatora. Przełącznik wirtualny w laboratorium nie ma fizycznego łącza nadrzędnego. Dwie maszyny wirtualne w `VLAN 20` komunikują się. Trzecia korzysta z tej samej podsieci IPv4, ale jest podłączona do `VLAN 30` i nie może się z nimi połączyć. Laboratorium nie zapewnia routingu między tymi VLAN-ami.

Porównaj podłączenie wirtualnego interfejsu trzeciej maszyny z zatwierdzonym przydziałem do `VLAN 20`. Po zatwierdzonej korekcie sprawdź komunikację właściwych maszyn. Potwierdź, że osobna maszyna pozostawiona w `VLAN 30` nadal nie może się z nimi połączyć. Ścieżka w obrębie tego hosta działa bez fizycznego łącza nadrzędnego. [Przewodnik NIST po segmentacji sieci wirtualnych](https://csrc.nist.gov/pubs/sp/800/125/b/final)

## Linki do dostawców

{{< youtube id="M2cJtZXJrpE" >}}

Łącza dostawcy odnoszą się do różnych typów opcji łączności oferowanych przez dostawców usług. Oto kilka typowych linków dostawcy:

### Satelita

**Łącza satelitarne** wykorzystują satelity komunikacyjne do przesyłania danych na duże odległości. Są one często używane w odległych obszarach, gdzie inne opcje łączności są ograniczone.

### Cyfrowa linia abonencka (DSL)

**Digital Subscriber Line (DSL)** to technologia zapewniająca szybki dostęp do Internetu za pośrednictwem istniejących linii telefonicznych. Oferuje szybsze prędkości niż tradycyjne połączenia dial-up i jest szeroko dostępna w środowiskach mieszkalnych i biznesowych.

### Kabel

**Internet kablowy** wykorzystuje te same kable koncentryczne, co telewizja kablowa, aby zapewnić szybki dostęp do Internetu. Jest popularny w obszarach mieszkalnych i oferuje szybsze prędkości w porównaniu do DSL.

### Linia dzierżawiona

**Linia dzierżawiona** to dedykowane połączenie punkt-punkt między dwiema lokalizacjami. Zapewnia przewidywalną łączność. Szyfruj poufny ruch przesyłany tym łączem.

### Miejska sieć światłowodowa {#metro-optical}

Sieci **metro-optyczne** wykorzystują technologię światłowodową do zapewnienia szybkiej łączności na obszarze metropolitalnym. Oferują one wysoką przepustowość i niskie opóźnienia, idealne dla aplikacji intensywnie wykorzystujących dane.

______

Podsumowując, zrozumienie podstaw sieci ma kluczowe znaczenie dla budowania i utrzymywania niezawodnej i wydajnej infrastruktury sieciowej. Model **OSI** zapewnia ramy do zrozumienia, w jaki sposób dane są przesyłane i przetwarzane w różnych warstwach sieci. Dodatkowo, znajomość ** topologii sieci** pomaga w projektowaniu sieci, które spełniają określone wymagania dotyczące skalowalności, odporności na awarie i efektywności kosztowej. Zapoznając się z różnymi **typami sieci**, **koncepcjami sieci wirtualnych** i **łączami dostawców**, możemy podejmować świadome decyzje podczas konfigurowania i zarządzania sieciami.

Odniesienia:
- [Model OSI według Cisco](https://learningnetwork.cisco.com/s/article/osi-model-reference-chart)
- [Jak działa Internet, Uniwersytet Stanforda](https://web.stanford.edu/class/msande91si/www-spr04/readings/week1/InternetWhitepaper.htm)
- [Aktualne cele egzaminu N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Cele egzaminu dotyczące topologii i kierunku ruchu

W sieci kampusowej o trzech warstwach przełączniki dostępowe łączą urządzenia końcowe, dystrybucyjne agregują dostęp i stosują zasady, a rdzeń zapewnia szybki tranzyt. Rdzeń scalony łączy dystrybucję z rdzeniem. W układzie liść-kręgosłup każdy przełącznik liścia łączy się z każdym przełącznikiem szkieletowym, co ułatwia przewidywanie ruchu wschód-zachód między serwerami. Ruch północ-południe łączy centrum danych z sieciami zewnętrznymi. Układ promienisty prowadzi ruch oddziałów przez centralny węzeł. Siatka zapewnia wiele ścieżek, ale podnosi koszty łączy i zarządzania. Na schemacie porównaj domeny awarii, ścieżki ruchu i potrzeby rozbudowy.

### Prześledź jedno żądanie przez warstwy (cele 1.1 i 1.6)

PC-A żąda strony z SRV1 przez R1. Okablowanie tworzy **gwiazdę** wokół każdego przełącznika dostępowego. Oddzielne łącze R1 z R2 bezpośrednio łączy dwa końce w układzie **punkt-punkt**. Żądanie do lokalnego serwera nie wymaga przejścia przez łącze do R2.

| Warstwa | Czego szukać |
|---|---|
| Fizyczna i łącza danych | Sygnały przenoszą ramkę Ethernet pod adres MAC bramy. Sekwencja kontrolna ramki znajduje się w jej **stopce**. R1 tworzy nową ramkę dla następnej sieci. |
| Sieciowa i transportowa | Docelowy adres IP nadal należy do SRV1. TCP używa portów i numerów sekwencyjnych. Nagłówek UDP zawiera port źródłowy, port docelowy, długość i sumę kontrolną, bez numeru sekwencyjnego. |
| Sesji, prezentacji i aplikacji | Ciągłość sesji, kodowanie tekstu i odpowiedź HTTP ilustrują różne funkcje. Samo działające połączenie TCP nie dowodzi żadnej z nich. |

**Sprawdź diagnozę.** Przeglądarka otrzymuje potwierdzenie sukcesu HTTP, ale wyświetla nieczytelne znaki. Najpierw porównaj deklarowane i rzeczywiste kodowanie tekstu. Warstwa prezentacji OSI opisuje tę funkcję także wtedy, gdy tekst dekoduje aplikacja.

**Rozróżnij dwie obserwacje (1.1).** Przełącznik zgłasza osiem nowych błędów FCS przy odbiorze. Oznaczają one nieudaną kontrolę integralności. Zanim ustalisz przyczynę, porównaj liczniki na obu końcach łącza i sprawdź stan łącza. Podany nagłówek UDP zawiera numery portów, długość i sumę kontrolną. Brak pola numeru sekwencyjnego jest normalny. Zanim uznasz, że wiadomości dotarły w złej kolejności, sprawdź metadane aplikacji dotyczące kolejności, jeśli są dostępne.

## Następne kroki {#next-steps}

Przeczytaj [Kable, złącza i adresowanie IP (po angielsku)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/), a następnie wróć do [kursu Network+](/network-plus-start/).

## Laboratorium etapowe, etap 02: OSI i nowoczesne sieci

Rozbuduj [wspólną topologię](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz stan początkowy jako `02-before`.

**Skonfiguruj i sprawdź.** Pokaż zależność między PDU, enkapsulacją oraz adresami MAC i IP. Dla SD-WAN, VXLAN, automatycznego wdrażania, zerowego zaufania, SASE, SSE, podwójnego stosu, tuneli i NAT64 połącz wymagania i oczekiwane wyniki z urządzeniami topologii.

### Awaria i przywrócenie działania

Wyłącz łącze SW1–R1. Porównaj gwiazdę oraz siatkę pełną i częściową. Włącz łącze i sprawdź aplikację.

### Wynik do oddania i warunek zaliczenia

Oddaj **`02-networking-fundamentals-osi-model-topologies-network-types.md`** z celem, objętymi węzłami, ryzykiem, planem wycofania, dowodami stanu początkowego, awarii i naprawy oraz potwierdzeniem uporządkowania środowiska.

**Zaliczenie.** Dokument omawia wszystkie tematy i potwierdza diagnozę, przywrócenie usługi i uporządkowanie środowiska.

[Poprzedni etap (po angielsku)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) | [Następny etap (po angielsku)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)

### Sprawdź osobno ścieżkę IP i usługę WWW

W **trybie symulacji** wyślij prostą PDU z PC-A do SRV1, aby utworzyć żądanie echa ICMP. Gdy brakuje odwzorowania adresu, najpierw może pojawić się ARP. Porównaj PDU na wejściu i wyjściu R1. Adresy MAC się zmieniają, a końcowe adresy IPv4 to nadal `10.10.10.10` i `10.10.30.10`. R1 zmniejsza TTL.

W odrębnym teście włącz HTTP na SRV1 i otwórz `http://10.10.30.10/` w przeglądarce PC-A. Filtruj TCP i HTTP. Zapisz nawiązanie połączenia TCP, żądanie HTTP i otrzymaną stronę. Echo potwierdza osiągalność IP. Wczytana strona potwierdza przywrócenie usługi WWW. [Ćwiczenie Cisco z prostą PDU](https://contenthub.netacad.com/legacy/I2PT/1.1/en/course/files/3.1.1.3%20Packet%20Tracer%20-%20Explore%20Network%20Functionality%20Using%20PDUs.pdf) · [Ćwiczenie Cisco z symulacją HTTP](https://www.netacad.com/authoring-resources/courses/ff9e491c-49be-4734-803e-a79e6e83dab1/81e2c0bd-a702-5664-a945-dd7059cb0735/en-US/assets/3.5.5-packet-tracer---investigate-the-tcp-ip-and-osi-models-in-action.pdf_en-US_fc8920d4-7025-4939-b4b8-fcb9039dda8b.pdf)

### Porównaj awarię w różnych topologiach (cel 1.6)

Zaznacz trasę od PC-A do SRV1 przez SW1 i R1. Wyłącz jedynie łącze SW1–R1. Sprawdź osiągalność IP i wyświetlenie strony przed awarią, podczas niej i po naprawie. Drugie łącze między SW1 i SW2 ma inne zadanie i nie stanowi niezależnej bramy. Narysuj siatkę częściową i pełną. Usuń kolejno jedno łącze, a potem jedyny router. Sprawdź, czy pozostaje użyteczna trasa.

### Wybierz nowoczesny projekt sieci (cel 1.8)

Rozwiąż przypadki na papierze. Powiąż wymagania z urządzeniami topologii. Symulator służy do śledzenia pakietów i naprawy łącza.

| Wymaganie | Decyzja | Dowód akceptacji |
|---|---|---|
| R2 ma światłowód i łącze komórkowe, a ruch głosowy ma limit strat. | SD-WAN dobiera drogę na podstawie aplikacji i pomiarów. | Droga dla głosu zmienia się po przekroczeniu limitu strat. |
| Dwie lokalizacje mają przedłużyć segment Ethernet najemcy. | VXLAN przenosi jego ramki przez sieć routowaną. | Identyfikator najemcy jest zgodny, a pozostali są odizolowani. |
| Zamiennik SW2 ma pobrać zatwierdzoną konfigurację. | Automatyczne wdrożenie najpierw uwierzytelnia urządzenie. | Ewidencja i rejestracja są zgodne co do sprzętu, lokalizacji i rewizji. |
| Zdalny operator ma mieć tylko wgląd w panel. | Zerowe zaufanie sprawdza tożsamość, urządzenie i żądaną operację. | Odczyt działa, a zmiana jest odrzucana. |
| Użytkownicy potrzebują filtra WWW i kontroli dostępu. Oddział potrzebuje też wyboru trasy WAN. | SSE zapewnia usługi bezpieczeństwa. SASE łączy je z obsługą WAN. | Reguły bezpieczeństwa działają i oddział rejestruje wybór trasy. |
| PC-A i SRV1 używają obu rodzin adresów w trakcie migracji. | Podwójny stos uruchamia IPv4 i IPv6 równolegle. | Usługa działa w dwóch oddzielnych testach. |
| IPv6 musi pokonać odcinek obsługujący tylko IPv4. | Tunel IPv6 przez IPv4 łączy zgodne routery. | Zapis pokazuje zewnętrzny nagłówek IPv4 i wewnętrzny pakiet IPv6. |
| Urządzenie tylko z IPv6 szuka usługi tylko IPv4 po nazwie. | DNS64 tworzy adres syntetyczny, a NAT64 tłumaczy przepływ. | Sprawdź odpowiedź DNS, przetłumaczony przepływ i odpowiedź usługi. |

Przykład dla oddziału rozwijają [decyzje dotyczące sieci w chmurze (po angielsku)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/#choose-a-policy-for-a-new-branch-objective-18).

### Dokumenty egzaminacyjne

- [Cele egzaminu CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele N10-009, wersja 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
