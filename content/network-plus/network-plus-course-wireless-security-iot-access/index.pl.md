---
title: "CompTIA Network+ N10-009: bezpieczeństwo sieci bezprzewodowej i dostęp urządzeń IoT"
date: 2023-07-24
lastmod: 2027-01-01
toc: true
draft: false
description: "Przećwicz WPA2, WPA3, PSK, 802.1X i segmentację IoT przed egzaminem Network+ N10-009. Udokumentuj usterkę w laboratorium i sprawdź przywrócenie usługi."
genre: ["Egzamin certyfikacyjny CompTIA Network Plus", "Bezpieczeństwo bezprzewodowe", "Dostęp do IoT", "Filtrowanie adresów MAC", "Rozmieszczenie anteny", "Poziomy mocy", "Izolacja klienta", "Izolacja sieci gości", "Klucze współdzielone", "EAP", "Geofencing", "Captive Portal", "Bezpieczeństwo IoT", "Sieci bezprzewodowe", "Cyberbezpieczeństwo", "Certyfikacja IT", "Podstawy pracy w sieci", "Technologia informacyjna", "Nauka online", "Rozwój zawodowy"]
tags: ["CompTIA Network Plus", "Kurs Network Plus", "Bezpieczeństwo bezprzewodowe", "Dostęp do IoT", "Filtrowanie adresów MAC", "Rozmieszczenie anteny", "Poziomy mocy", "Izolacja klienta", "Izolacja sieci gości", "Klucze współdzielone", "EAP", "Geofencing", "Captive Portal", "Bezpieczeństwo IoT", "Sieci bezprzewodowe", "Cyberbezpieczeństwo", "Certyfikacja IT", "Podstawy pracy w sieci", "Nauka online", "Rozwój zawodowy", "Bezpieczeństwo sieci bezprzewodowej", "Technologia bezprzewodowa", "Najlepsze praktyki w zakresie bezpieczeństwa sieci", "Bezpieczeństwo urządzeń IoT", "Wytyczne FCC", "Środki bezpieczeństwa sieci", "Optymalizacja sieci bezprzewodowej", "Wydajność sieci bezprzewodowej", "Segmentacja sieci IoT", "Uwierzytelnianie sieci bezprzewodowej"]
cover: "/img/cover/A_cartoon_illustration_of_a_lock_securing_a_wi.webp"
coverAlt: "Rysunkowa ilustracja zamka zabezpieczającego połączenie sieci bezprzewodowej."
coverCaption: "Odblokuj moc bezpiecznych sieci bezprzewodowych i dostępu do IoT"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Wróć do kursu Network+](/network-plus-start)

Sieci bezprzewodowe stały się integralną częścią naszego życia, zapewniając wygodną łączność i umożliwiając korzystanie z Internetu rzeczy (IoT). Jednak wraz z rosnącą popularnością technologii bezprzewodowej, zapewnienie **bezpieczeństwa sieci bezprzewodowych** stało się sprawą najwyższej wagi. W tym artykule omówimy kluczowe kwestie związane z zabezpieczaniem sieci bezprzewodowych i zarządzaniem dostępem do IoT.

## Wdrażanie filtrowania adresów MAC i właściwe rozmieszczenie anteny

**Filtrowanie MAC** zezwala na połączenia lub ich odmawia na podstawie listy adresów. Pomaga prowadzić inwentaryzację i stosować podstawowe reguły dostępu. Adres MAC widoczny w sieci może zostać podrobiony. W sieci osobistej użyj **WPA3 lub WPA2** z silnym hasłem. Dla zarządzanych użytkowników zastosuj **uwierzytelnianie klasy Enterprise**. Dobierz położenie anten do zasięgu, a uwierzytelnianie sprawdź osobno. Zobacz [zalecenia bezpieczeństwa Wi-Fi Alliance](https://www.wi-fi.org/beacon/the-beacon/whats-new-in-wi-fi-security).

Zaplanuj położenie anten z uwzględnieniem przeszkód i obszaru, który wymaga zasięgu. Zmierz sygnał na granicy tego obszaru i osobno sprawdź uwierzytelnianie.

## Ustawianie odpowiednich poziomów mocy dla sieci bezprzewodowych

Ustawienie odpowiednich poziomów mocy dla sieci bezprzewodowych ma kluczowe znaczenie dla zachowania bezpieczeństwa. Jeśli poziom mocy jest ustawiony zbyt wysoko, sygnał może wykraczać poza pożądany obszar zasięgu, zwiększając ryzyko nieautoryzowanego dostępu. Z kolei ustawienie zbyt niskiego poziomu mocy może skutkować słabą wydajnością sieci i ograniczonym zasięgiem.

Ważne jest, aby przeprowadzić **ankietę lokalizacji** i przeanalizować wymagania dotyczące zasięgu przed skonfigurowaniem poziomów mocy. Przeprowadzając dokładną analizę, można określić optymalne ustawienia mocy dla sieci bezprzewodowej, skutecznie równoważąc zasięg i bezpieczeństwo.

## Konfigurowanie izolacji klientów bezprzewodowych i sieci gościnnej

**Izolacja klientów** ogranicza bezpośrednią komunikację urządzeń w ramach tego samego punktu dostępowego lub segmentu sieci. Ogranicza część dróg ataku między klientami. Sprawdź zakres izolacji i przetestuj, które wspólne bramy oraz inne segmenty pozostają osiągalne.

Innym ważnym aspektem jest izolacja sieci dla gości. Sieci gościnne zapewniają dostęp do Internetu odwiedzającym, jednocześnie izolując ich od sieci głównej. Zapobiega to nieautoryzowanemu dostępowi do wrażliwych zasobów i chroni integralność sieci głównej.

## Klucze współdzielone (PSK) i metody uwierzytelniania EAP {#zrozumienie-kluczy-wstępnych-psk-i-protokołu-eap-extensible-authentication-protocol}

Jeśli chodzi o zabezpieczanie sieci bezprzewodowych, zrozumienie **kluczy współdzielonych** (PSK) i **EAP** (Extensible Authentication Protocol) jest niezbędne. PSK to hasła współdzielone między bezprzewodowym punktem dostępowym a urządzeniami klienckimi. Są one używane do ustanowienia bezpiecznego połączenia i zapobiegania nieautoryzowanemu dostępowi.

Z drugiej strony, EAP jest strukturą uwierzytelniania, która zapewnia bardziej niezawodny i skalowalny mechanizm uwierzytelniania. Oferuje różne metody, takie jak EAP-TLS, EAP-TTLS i PEAP, które umożliwiają silniejsze uwierzytelnianie i ochronę przed podsłuchem i nieautoryzowanym dostępem.

## Zasady dostępu zależne od lokalizacji i portal sieci bezprzewodowej {#odkrywanie-geofencing-i-captive-portal-w-celu-zwiększenia-bezpieczeństwa-sieci-bezprzewodowej}

Geofencing i portal dostępu to zaawansowane techniki, które mogą dodatkowo zwiększyć bezpieczeństwo sieci bezprzewodowej. Geofencing obejmuje definiowanie wirtualnych granic i ograniczanie dostępu do sieci w oparciu o lokalizację geograficzną urządzeń. Jest to szczególnie przydatne w scenariuszach, w których sieć powinna być dostępna tylko w określonym obszarze fizycznym.

Portal dostępowy wyświetla stronę logowania, płatności lub akceptacji warunków przed przyznaniem szerszego dostępu. Sama akceptacja warunków pozostawia tożsamość użytkownika niezweryfikowaną. Połącz portal z odpowiednim uwierzytelnianiem Wi-Fi, segmentacją i ograniczeniami dostępu dla gości.

## Rozważania dotyczące dostępu do IoT i zabezpieczania urządzeń IoT

Szybkie rozprzestrzenianie się urządzeń IoT wprowadza nowe wyzwania w zakresie bezpieczeństwa. Urządzenia IoT często mają ograniczone zasoby obliczeniowe i mogą nie mieć wbudowanych funkcji bezpieczeństwa. Dlatego też zabezpieczanie urządzeń IoT i zarządzanie dostępem do nich ma kluczowe znaczenie dla zapobiegania nieautoryzowanemu dostępowi i potencjalnemu wykorzystaniu.

Niektóre kluczowe kwestie dotyczące zabezpieczania urządzeń IoT obejmują:

1. **Unikalne dane uwierzytelniające**: Upewnij się, że każde urządzenie IoT ma unikalną nazwę użytkownika i hasło, aby zapobiec nieautoryzowanemu dostępowi.
2. **Aktualizacje oprogramowania sprzętowego**: Regularnie aktualizuj oprogramowanie sprzętowe urządzeń IoT, aby łatać luki w zabezpieczeniach i poprawiać ogólne bezpieczeństwo.
3. **Segmentacja sieci**: Segmentacja sieci w celu oddzielenia urządzeń IoT od krytycznych zasobów, aby ograniczyć potencjalne szkody w przypadku naruszenia.
4. **Reguły zapory sieciowej**: Skonfiguruj reguły zapory sieciowej, aby kontrolować ruch przychodzący i wychodzący urządzeń IoT, zezwalając tylko na niezbędną komunikację.

Przestrzegając tych zaleceń, można wzmocnić poziom bezpieczeństwa ekosystemu IoT.

______

Podsumowując, zabezpieczenie sieci bezprzewodowych i zarządzanie dostępem IoT ma kluczowe znaczenie dla utrzymania solidnego i chronionego środowiska cyfrowego. Wdrażając **filtrowanie MAC**, ustawiając odpowiednie poziomy mocy, konfigurując izolację sieci klienta i gościa, rozumiejąc PSK i EAP, badając geofencing i portal dostępu oraz rozważając środki bezpieczeństwa specyficzne dla IoT, organizacje i osoby prywatne mogą złagodzić ryzyko związane z technologią bezprzewodową i urządzeniami IoT. W obliczu stale ewoluujących zagrożeń ważne jest, aby być na bieżąco z najnowszymi praktykami bezpieczeństwa i przestrzegać odpowiednich **przepisów rządowych**, takich jak wytyczne **Federalnej Komisji Łączności (FCC)**.

Pamiętaj, że zabezpieczanie sieci bezprzewodowych i urządzeń IoT to ciągły proces, który wymaga regularnej oceny, aktualizacji i proaktywnych działań. Nadając priorytet bezpieczeństwu i przestrzegając najlepszych praktyk, można zapewnić bezpieczniejsze i bardziej niezawodne środowisko bezprzewodowe.

## Referencje

- [NIST SP 800-48 Rev. 1 (wycofana, źródło historyczne)](https://csrc.nist.gov/publications/detail/sp/800-48/rev-1/final)
- [Egzamin certyfikacyjny CompTIA Network+](https://www.comptia.org/certifications/network)

## Cele egzaminu dotyczące zagrożeń bezprzewodowych i dostępu

Fałszywy bliźniak imituje zaufaną sieć bezprzewodową, by przyciągnąć klientów. Nieautoryzowany punkt dostępowy (AP) jest podłączony do zarządzanego środowiska lub działa w jego pobliżu bez zgody. Sieć gościnna oddziela gości od zasobów personelu. Portal dostępowy prowadzi przez procedurę dostępu, lecz nie zastępuje szyfrowania ani kontroli tożsamości. Dla sprzętu prywatnego (BYOD) ustal zasady rejestracji, dostępu i wycofania. Urządzeniom IoT przydziel tylko niezbędne trasy i usługi.

Rozpoznawaj ataki po skutkach. Zalew adresów MAC przeciąża tablicę przełącznika i zaburza przekazywanie. Zatruwanie lub fałszowanie ARP tworzy błędne powiązanie warstw 3 i 2. Zatruwanie lub fałszowanie DNS zmienia wynik rozwiązywania nazwy. Socjotechnika skłania do ujawnienia danych logowania lub zgody na połączenie. Przed wskazaniem przyczyny porównaj dane przełącznika, DHCP, ARP, DNS, uwierzytelniania i kontrolera sieci bezprzewodowej. Segmentacja, uwierzytelniony dostęp, chronione zarządzanie i alarmy ograniczają ryzyko. Każdy środek wymaga testu i osoby odpowiedzialnej.

### Klasyfikuj zgłoszenia według skutków (cel 4.2)

Wybierz reakcję na każde fikcyjne zgłoszenie. Do potwierdzenia dowodami traktuj przyczynę jako hipotezę.

| Zgłoszenie | Skutek i pierwsza kontrola obronna |
|---|---|
| Usługa przestaje odpowiadać podczas gwałtownego wzrostu liczby żądań. | **Odmowa usługi (DoS)** obniża dostępność. Atak rozproszony (DDoS) ma wiele źródeł. Przed uznaniem wzrostu za atak porównaj ruch na łączu nadrzędnym, obciążenie serwera i oczekiwany popyt. |
| Kilku użytkowników po połączeniu z Wi-Fi widzi nietypowe ostrzeżenie o certyfikacie. | **Atak pośrednika** zagraża poufności lub integralności przez obserwację lub zmianę ruchu. Zatrzymaj dotknięte sesje. Sprawdź oczekiwany certyfikat, wykaz zarządzanych AP i zatwierdzone zmiany pośrednika proxy. |
| Serwer DNS zwraca kilku klientom nieoczekiwany adres. | **Fałszowanie DNS** daje nieprawdziwą odpowiedź. **Zatrucie pamięci podręcznej** zachowuje błędne dane dla kolejnych zapytań. Porównaj zaufane rekordy autorytatywne, TTL i dzienniki serwera rozwiązującego nazwy. |
| Po zwodniczej wiadomości o logowaniu pojawia się alarm na urządzeniu. | **Phishing** wywiera presję na ujawnienie informacji lub zatwierdzenie czynności. **Złośliwe oprogramowanie** wyrządza szkody. Zachowaj wiadomość i dowody z urządzenia, przestrzegaj procedury ograniczania skutków i sprawdź objawy na innych urządzeniach. |
| Gość wchodzi za pracownikiem przez kontrolowane drzwi bez okazania identyfikatora. | **Wejście za inną osobą** omija indywidualną kontrolę. Zgłoś zdarzenie ochronie fizycznej i zachowaj rejestry dostępu. |

### Odróżnij dwie awarie przydziału adresów (cel 4.2)

**Nieautoryzowany serwer DHCP** wydaje dzierżawy bez zgody. Klient może uzyskać działający adres z nieoczekiwaną bramą lub serwerem DNS. Porównaj źródło i opcje dzierżawy z zatwierdzonym wykazem DHCP. Zachowaj dowody i zgłoś rozbieżność. Gdy pula się wyczerpie, prawidłowy serwer nie ma adresu dla nowego klienta. Sprawdź liczbę wolnych dzierżaw przed przypisaniem awarii nieautoryzowanej usłudze.

### Rozpoznaj błędne założenie o przekazywaniu (cel 4.2)

Przy **zalewie adresów MAC** przełącznik z pełną tablicą może przestać poznawać nowe cele. Zależnie od zasad ruch jednostkowy o nieznanym celu dociera wtedy do dodatkowych portów VLAN. **Zatrucie ARP** pozostawia na hoście błędne powiązanie sąsiada. Porównaj zdarzenia uczenia przełącznika z wpisem bramy na hoście. Nieoczekiwane powiązanie grozi błędnym dostarczeniem lub utratą łączności. Przed eskalacją sprawdź rejestry zatwierdzonych przełączeń awaryjnych.

## Dalsza nauka

Przejdź do [metod wykrywania i zapobiegania (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) lub wróć do [kursu Network+](/network-plus-start/).

## Laboratorium, etap 10: bezpieczeństwo sieci bezprzewodowej

Rozbuduj [wspólną topologię kursu](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz stan początkowy jako `10-before`.

Skonfiguruj i sprawdź. Przygotuj schemat, konfigurację, zapis przechwyconego ruchu, dziennik, zgłoszenie lub protokół testu. Uwzględnij WPA2, WPA3, PSK, 802.1X, certyfikaty EAP, ochronę ramek, segmentację dla gości i IoT, izolację i rotację kluczy. Powiąż każdą decyzję z R1, R2, SW1, SW2, AP1, SRV1 lub urządzeniem końcowym. Zapisz wyniki oczekiwane i zaobserwowane.

### Wprowadź usterkę i przywróć usługę

Przypisz IOT1 do sieci VLAN personelu lub użyj słabego klucza testowego. Przywróć segmentację i usuń testowe dane uwierzytelniające.

### Dokument do oddania i warunek zaliczenia

Oddaj `10-network-plus-course-wireless-security-iot-access.md`. Uwzględnij cel, objęte zmianą węzły, ryzyko, sposób wycofania zmiany oraz dowody stanu początkowego, usterki, przywrócenia usługi i usunięcia zmian testowych.

Zaliczenie. Dokument porusza wszystkie wymienione zagadnienia, potwierdza diagnozę dowodami i wykazuje przywrócenie usługi oraz usunięcie zmian testowych.

[Poprzedni etap](/network-plus/network-plus-course-wireless-standards-technologies/) | [Następny etap (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

### Powtarzalna procedura i wypełniony przykład

Do segmentacji z WPA2-PSK wykorzystaj AP1 i AP2. Sprawdź połączenia z LAP1 do SRV1 i z IOT1 do wymaganej usługi DNS. Zablokuj pozostałe cele ruchu IoT za pomocą listy ACL na R1. Zapisz jeden dozwolony i jeden zablokowany przepływ. Wbudowane punkty dostępowe Packet Tracera nie odtwarzają pełnego łańcucha certyfikatów używanego przy firmowym EAP. Skorzystaj z dostarczonego oczekiwanego wyniku: `identity device01, server certificate valid, EAP success, VLAN 10, RADIUS Access-Accept`. Zaznacz, że pochodzi z przykładowego zapisu.

### Główne źródło

- [Cele egzaminu CompTIA Network+ N10-009, wersja 4.0](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele egzaminu N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
