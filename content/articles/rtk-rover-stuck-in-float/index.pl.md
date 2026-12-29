---
title: "Dlaczego odbiornik ruchomy RTK pozostaje w trybie float"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Zdiagnozuj tryb float na podstawie wieku poprawek, odbieranych komunikatów RTCM i stanu rozwiązania UM980."
genre: ["Nawigacja satelitarna"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "Diagnostyka GNSS"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Ilustracja odbiornika ruchomego GNSS, stacji referencyjnej i przesyłanych między nimi poprawek."
coverCaption: ""
---

Wczoraj ekipa geodezyjna uzyskała **RTK fixed** na znanym punkcie kontrolnym za pomocą UM980. Dziś na tym samym punkcie i z tą samą usługą odbiornik pozostaje w trybie **float**. Klient zgłasza aktywne połączenie. Czy sprawdzić przesyłanie poprawek, czy przestawić antenę?

**Zacznij od odbiornika i zestaw trzy zapisy na jednej osi czasu.** Porównaj przychodzące komunikaty, wiek poprawek używanych według odbiornika i stan rozwiązania. Jeśli ramki zanikają przed zmianą stanu, prześledź transmisję. Kiedy docierają zgodne obserwacje i odbiornik używa aktualnych poprawek, sprawdź śledzenie sygnałów i dopasowanie źródła do miejsca. Ekipa jest fikcyjna. Symulacja pokazuje, jak czytać dane przed zmianą konfiguracji.

## Dlaczego ten sam punkt nie daje już rozwiązania fixed

**W trybie float odbiornik szacuje nieoznaczoności fazy nośnej.** Mierzy fazę fali radiowej, ale na początku nie zna całkowitej liczby długości fali pomiędzy satelitą a anteną. Float daje oszacowania rzeczywiste. Fixed ustala liczby całkowite. Liczą się ciągłość śledzenia, wspólne pomiary i geometria dostępnych satelitów. W tym samym miejscu geometria i odbiór mogą się zmienić z dnia na dzień. [Podstawy RTK opracowane przez ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Połączenie, wykorzystanie poprawek i ustalenie nieoznaczoności sprawdza się oddzielnie.** Sesja może pozostać otwarta, gdy mostek przestanie wysyłać dane. Poprawna ramka może zawierać stare pomiary. Odbiornik może używać aktualnych poprawek i nadal potrzebować bardziej ciągłych obserwacji fazy. Liczba satelitów nie wskazuje, które satelity i częstotliwości są wspólne. Porównaj trzy zapisy.

## Prześledź obserwację od bazy do odbiornika

**RTCM to format, a NTRIP to jeden ze sposobów przesyłania.** Baza lub sieć wysyła strumień do serwera dystrybucyjnego. Klient wybiera punkt dostępu i przekazuje bajty do wejścia poprawek. Bezpośrednie radio może dostarczyć RTCM bez serwera i punktu dostępu. Najpierw sprawdź, co dociera do odbiornika. [Omówienie NTRIP przez BKG](https://igs.bkg.bund.de/ntrip/about)

Sprawdź, czy punkt dostępu zapewnia **wirtualną stację referencyjną (VRS)**. Potrzebuje ona pozycji odbiornika, zwykle w aktualnych komunikatach NMEA GGA przesyłanych przez klienta. Potwierdź ich dostarczanie, jeśli usługa tego wymaga. Wysłana kopia pomaga wybrać lub wygenerować referencję. Lokalny GGA podaje również jakość rozwiązania. Przy bezpośrednim radiu sprawdzaj wyjście bazy i łącze lokalne. [Instrukcje Unicore dotyczące połączenia i GGA](https://en.unicore.com/faq/)

**Zarejestruj wejście przed zmianami.** Wykonaj pasywny zapis po stronie odbiornika lub zapisz bajty wysyłane przez mostek i oznacz miejsce rejestracji. Sprawdź oddzielnie port, parametry szeregowe i połączenie. Zapis serwera nie potwierdza dostawy. Zapis mostka nie potwierdza przyjęcia danych przez odbiornik.

Użyj **dekodera RTCM 3 sprawdzającego sumę kontrolną każdej ramki**. Zapisz czas nadejścia i typ prawidłowej ramki. Jeśli dostępne, dodaj identyfikator stacji i epokę obserwacji.

| Co dociera | Co sprawdzić |
| --- | --- |
| **Współrzędne referencji** | `1005` zawiera współrzędne anteny referencyjnej. `1006` uwzględnia wysokość anteny. Zaczekaj na przewidziany odstęp rzadszych komunikatów. |
| **Obserwacje fazy** | Komunikaty wielosygnałowe (MSM) grupują pomiary według konstelacji. `1074` to GPS MSM4, a `1094` Galileo MSM4. Sprawdź regularne, zgodne obserwacje wspólnych sygnałów. |
| **Poprawne ramki z powtarzającymi się epokami** | Czas komputera wskazuje nadejście. Epoki w danych wskazują, czy obserwacje postępują, czy mostek dostarcza opóźnione dane. |

**Zacznij od skonfigurowanego zestawu komunikatów.** Sprawdź listę dostawcy, obsługiwane formaty i sygnały. Porównaj identyfikatory ramek współrzędnych i obserwacji z tej samej stacji. Po ponownym połączeniu zanotuj zmiany stacji i współrzędnych i sprawdź zachowanie usługi lub VRS. Zobacz dodatek 2 do [instrukcji Unicore N4, wydanie 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf), oraz [opis interfejsu RTCM u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf), który odróżnia kontrolę ramki od jej wykorzystania.

## Zestaw wyjście odbiornika z zapisem na wejściu

**Używaj jednego zegara.** Zapisuj chwilę, w której komputer otrzymuje ramkę lub komunikat. Użyj jednego rejestratora albo zsynchronizuj zapisy. Oddziel epokę, chwilę dotarcia i raportowany wiek poprawki. Dla kontroli odstępów porównuj epoki tej samej rodziny komunikatów. Obliczając opóźnienie bezwzględne, uwzględnij zegary i skale czasu.

Zapisz **wersję oprogramowania, strumień, ustawienia portu i montaż anteny**. Użyj istniejących komunikatów albo zażądaj brakujących w terminalu. Zanotuj poprzednie ustawienia do przywrócenia.

**Opisz przebieg połączenia szeregowego.** UPrecise pokazuje komunikaty w oknie strumienia, a korekty odbiera w narzędziu RTCM. Jeśli programy nie współdzielą portu, użyj jednego programu na port albo oddzielnego wyjścia. Zachowaj zapisaną konfigurację. [Instrukcje Unicore dotyczące UPrecise](https://en.unicore.com/faq/)

1. **Jakość rozwiązania.** `GPGGA 1` żąda GGA z częstotliwością 1 Hz na bieżącym porcie. Polecenie zaczyna się od GP, a przykład od `$GNGGA`. Rozpoznawaj GGA bez względu na prefiks. Podziel przy przecinkach, zachowując puste pola. `qual` jest szóstą wartością po nagłówku, a z nagłówkiem pozycją 7. `4` to fixed, `5` float, `1` pozycjonowanie autonomiczne.
2. **Podawany wiek.** `BESTNAVA 1` żąda komunikatu ASCII `BESTNAV` z częstotliwością 1 Hz. Po separatorze (`;`) pole pozycji `diff_age` to dwunasta wartość po przecinkach, bezpośrednio za identyfikatorem stacji. W instrukcji to pozycja 13, bo liczy się nagłówek. Czytaj pierwsze pole wieku, oddzielne od pola prędkości. Zero dla pozycji oznacza brak używanej poprawki różnicowej. Zobacz sekcje 7.2.3 i 7.5.22.

**Porównuj trzy zapisy dla każdej próbki.** Sprawdź, czy od poprzedniego komunikatu odbiornika dotarł poprawny pomiar. Zachowaj czas każdej ramki. Jeśli obserwacja przyjdzie po próbce, porównaj ją z następną. Ułatwia to poprawne przypisanie krótkiej przerwy.

## Przećwicz przerwę z nieruchomą anteną

Ustaw antenę nieruchomo pod otwartym niebem. Zacznij od źródła, które daje stabilne fixed. Jeśli bieżący strumień pozostaje w trybie **float**, użyj sprawdzonego źródła. Wykonaj próbę, gdy żadna praca nie zależy od pozycji odbiornika.

1. **Zapisz odniesienie.** Zarejestruj stabilny odcinek o jakości GGA `4`, regularne pomiary i zwykły wiek. Zaczekaj na przewidziany odstęp wiadomości referencyjnych.
2. **Przerwij tylko drogę poprawek.** Wstrzymaj klienta lub mostek i oznacz ostatnią prawidłową obserwację. Zasilaj odbiornik, rejestruj dane i nie ruszaj anteny ani bazy. Ustal bezpieczny maksymalny czas. Wznów na granicy i zapisz, jeśli jakość pozostała `4`.
3. **Przywróć ten sam aktualny strumień.** Odrzuć stare ramki z kolejki. Oznacz pierwszą aktualną obserwację i pierwszy stały powrót do `4`, jeśli nastąpi. Powtórz w tym samym układzie. Rozwiązanie może przejść przez float, wrócić prosto do fixed, pozostać w float lub się nie zmienić.

**Symulacja programowa.** Wejście zawiera sztuczne zdarzenia z typami RTCM, bez ramek rzeczywistego łącza, danych z UM980 lub pracy terenowej. Symulator rejestruje `1005` i `1074` w sekundach 0 i 9, tylko `1074` w pozostałych aktywnych sekundach i nic od 4. do 8. sekundy. Każda obserwacja dociera 0.4 sekundy po swojej epoce.

Model przechodzi do **float** przy wieku 3 sekund, a do **pozycjonowania autonomicznego** przy 5. Trzy kolejne obserwacje od wznowienia przywracają **fixed**. Ustawienia dotyczą wyłącznie symulatora. Rzeczywiste przejścia UM980 zależą od oprogramowania, konfiguracji i warunków. Sekcja 4.44 opisuje konfigurowalny maksymalny wiek danych RTK. Sprawdź zgodność z wersją, zanotuj dostępne ustawienie i zachowaj je podczas próby.

| Czas (s) | Zdarzenia wg typu RTCM | Wiek (s) | Jakość GGA |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Brak | 3.4 | `5` |
| 8 | Brak | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

W sekundzie 6 zanik ramek i rosnący wiek oznaczają **brak nowych poprawek**. Zero w sekundzie 8 oznacza, że model nie używa poprawek. W sekundzie 9 wiek spada, ale rozwiązanie pozostaje float. Sama jakość GGA nie odróżnia utraty i przywracania transmisji.

## Wybierz zmianę i zweryfikuj wynik

**U fikcyjnej ekipy klient pozostaje połączony.** Na wejściu mostka są nowe epoki i poprawne sumy kontrolne. Na wejściu UM980 brakuje nowych obserwacji, wiek wzrasta, GGA pozostaje float. Ekipa stwierdza, że mostek połączył się ponownie z innym portem szeregowym. Wybiera właściwy port. Epoki na wejściu odbiornika znów postępują, podawany wiek wraca do sprawdzonego zakresu, a jakość GGA utrzymuje się na `4`. Antena pozostaje na miejscu.

- **Brak nowych poprawnych ramek.** Porównaj wejście i wyjście mostka z wejściem odbiornika. Jeśli mostek widzi nowe obserwacje, sprawdź port, szybkość i połączenie. Jeśli ich nie widzi, sprawdź klient, serwer i punkt dostępu lub radio. Przy VRS sprawdź aktualne GGA, jeśli są wymagane.
- **Ramki docierają, lecz wiek jest duży lub zero bez fixed.** Sprawdź postęp epok, stację, współrzędne, obsługę komunikatów i wspólne sygnały. Wypróbuj sprawdzony punkt dostępu dla tego samego miejsca z tą samą anteną i konfiguracją. Zmieniaj jedną rzecz naraz.
- **Odbiornik używa aktualnych danych, a float się utrzymuje.** Porównaj wspólne satelity i sygnały. Testuj pod otwartym niebem z dala od powierzchni odbijających. Sprawdź montaż anteny, kabel, pasma, zasięg i odległość od fizycznej bazy. Na dłuższej bazie efekty atmosferyczne są mniej zbliżone. Odbicia zakłócają fazę nawet blisko bazy. [Błędy RTK według ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Zakończ na znanym punkcie.** Wróć po pojedynczej zmianie i sprawdź trzy zapisy. Porównaj współrzędne w układzie projektu, uwzględniając wysokość anteny i tolerancję. Dla ważnych prac powtórz sprawdzenie po niezależnej inicjalizacji w odpowiednim czasie. Fixed oznacza rozwiązanie całkowite. Znany punkt sprawdza przydatność pozycji. W fikcyjnym projekcie granice wynoszą 3 cm poziomo i 5 cm pionowo. Po ponownej inicjalizacji jakość GGA znów utrzymuje się na `4`, a porównanie na punkcie spełnia oba limity. Zapisz port, powrót aktualnych obserwacji i porównanie na punkcie. [Terenowe wytyczne NOAA NGS dla GNSS z pojedynczą bazą](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Jeśli utrata pochodzi z własnej stacji, użyj [instrukcji bazy ESP32 i UM980 (po angielsku)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/), aby sprawdzić wyjście poprawek oraz połączenie z serwerem.
