---
title: "Rentowność wydobycia NEB i Pearl na trzech kartach RTX 3070"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Porównaj nagrody naliczone przez pulę NEB z szacunkiem dla Pearl na tych samych kartach przy stawce $0.115/kWh. Sprawdź, przy jakiej cenie NEB pokrywa koszt prądu i co propozycja FP8 w Pearl oznacza dla serii RTX 30 i 40."
genre: ["Wydobycie na kartach graficznych", "Kryptowaluty"]
tags: ["NEB a Pearl", "rentowność wydobycia na RTX 3070", "Neural Engine Byte", "Pearl FP8", "koszt energii kart graficznych", "Ada Lovelace"]
cover: "/img/cover/neb-pearl-3070-daily-margin.webp"
coverAlt: "Dzienne marże po odjęciu kosztu prądu trzech kart RTX 3070. Po lewej nagrody naliczone w NEB, po prawej szacunek dla Pearl."
coverCaption: ""
---

Pearl osiągnął **wyższą szacowaną dzienną marżę po odjęciu kosztu prądu kart** na naszych trzech RTX 3070. Przy stawce $0.115/kWh przeliczenie potwierdzonych nagród Neural Engine Byte (NEB) na dobę dało **$1.01 po odjęciu kosztu energii kart** lub **$1.25**, gdyby wszystkie niepotwierdzone nagrody osiągnęły próg wypłaty. Dla Pearl (PRL) szacunek na tych samych kartach wyniósł **$2.81 dziennie**. W tej próbie NEB pokrył koszt energii pobranej przez karty. To wystarczający powód, by ponownie rozważyć NEB, jeśli wydobycie Pearl przestanie się opłacać. Marża nie obejmuje ceny zakupu kart.

## Ile NEB wydobyły trzy karty RTX 3070

**28 listopada 2026 r. o 19:38 czasu centralnego (America/Chicago)** test w Suprnova trwał od około 22.13 godziny. Wszystkie trzy karty działały w puli jako jeden worker. Interfejs API konta Suprnova wykazał **3.17454 NEB wypłacone, 0.86145 NEB potwierdzone i oczekujące na wypłatę oraz 0.51558 NEB niepotwierdzone**.

Wartość pola `totalBalance` w API puli wynosi 4.03599 NEB i obejmuje wcześniejsze wypłaty. Po doliczeniu niepotwierdzonych nagród suma naliczona na koncie puli wynosi 4.55157 NEB. Suma obejmuje także nagrody z dwóch krótkich prób konfiguracji przeprowadzonych bezpośrednio przed sesją pomiarową. [Zasady wypłat Suprnova](https://neb.suprnova.cc/) · [Dokumentacja API puli](https://neb.suprnova.cc/API.html)

Nagrody wyceniliśmy po **$0.442 za NEB**, według notowania pary NEB/USDT z SafeTrade udostępnianego przez pulę, przy założeniu parytetu USDT z dolarem. Źródło notowań podawało wolumen około 14 049 USDT za ostatnie 24 godziny. Kurs ostatniej transakcji służy do wyceny. Cena, po której da się sprzedać określoną ilość, zależy od ofert kupna, spreadu i opłat. W ramach testu nie sprzedawaliśmy NEB. [Notowania w Suprnova](https://neb.suprnova.cc/api/pools/neb/price) · [Rynki, na których notowany jest NEB](https://hashrate.no/coins/NEB/markets)

| USD dziennie, trzy karty | NEB, potwierdzone / z niepotwierdzonymi | Szacunek dla Pearl |
|---|---:|---:|
| **Przychód brutto przed opłatami** | Brak pomiaru | $3.67 |
| **Przychód po opłatach puli i programu wydobywczego** | $1.93 / $2.18 | $3.56 |
| **Koszt energii kart** | $0.93 | $0.75 |
| **Marża po odjęciu kosztu energii kart** | **$1.01 / $1.25** | **$2.81** |

Obliczenia opierają się na danych wejściowych bez zaokrągleń. **Pearl miał przewagę $1.55 dziennie na całej koparce** nawet po uwzględnieniu niepotwierdzonych nagród NEB. Marża NEB była o 55% niższa od marży Pearl. Wypłacone i oczekujące nagrody już uwzględniają prowizję puli Suprnova w wysokości 1%. Suprminer pobiera 0% prowizji za wydobycie NEB. Z 7837 odczytów telemetrycznych wynika, że karty pobierały średnio łącznie 336.9 W, czyli zużywały około 8.09 kWh dziennie. Dla każdej karty ustawiliśmy limit mocy na 120 W. [Zasady działania puli Suprnova](https://neb.suprnova.cc/)

## Jak oszacowaliśmy rentowność Pearl na tych samych kartach

Bezpośrednio przed zmianą monety program wydobywczy wskazywał **70.22, 70.25 i 70.23 TH/s** przy poborze mocy odpowiednio **89.6, 93.6 i 88.7 W**. Pomnożyliśmy łączną wydajność 210.70 TH/s przez bieżącą stawkę przychodu z Hashrate.no, wynoszącą $0.0174 dziennie za TH/s. Następnie uwzględniliśmy prowizję LuckyPool w wysokości 1% oraz opłatę dla dewelopera SRBMiner 3.9.0 w wysokości 2% za wydobycie Pearl i odjęliśmy koszt energii. Jednostka TH/s odnosi się do obliczeń wykonywanych dla Pearl. Iloraz wydajności Pearl w TH/s i wydajności NEB w MH/s nie miałby sensownej interpretacji. [Stawka przychodu Pearl](https://hashrate.no/coins/PRL) · [Zasady LuckyPool](https://pearl.luckypool.io/) · [Tabela opłat SRBMiner 3.9.0](https://github.com/doktor83/SRBMiner-Multi/blob/3.9.0/README.md)

| Jak odtworzyć porównanie | Obliczenie |
|---|---|
| **Przychód NEB w przeliczeniu na dobę** | Naliczone NEB × 24 ÷ 22.13 godziny × $0.442 |
| **Przychód Pearl po opłatach** | 210.70 × $0.0174 × 0.99 × 0.98 |
| **Dzienny koszt energii** | Pobór mocy kart w watach ÷ 1000 × 24 × $0.115 |

**Wyniki opierają się na różnych danych.** Dla NEB przeliczyliśmy na dobę faktycznie naliczone nagrody w puli. Dla Pearl wykorzystaliśmy odczyty sprzed zmiany monety oraz późniejszą stawkę rynkową. Żadna z kolumn nie pokazuje wypłat z tego samego 24-godzinnego okresu, trwałej zmiany w rankingu rentowności ani zysku obliczonego na podstawie pomiaru energii w gniazdku. Marża pomija pobór mocy przez resztę komputera, chłodzenie, straty w zasilaczu, koszty sprzętu, opłaty za wypłatę i koszty sprzedaży. Porównanie pomija też przychody z opcjonalnego wydobycia łączonego w Pearl. [Opcje wydobycia Pearl w puli](https://pearl.luckypool.io/) · [Konfiguracja i opłacalność wydobycia Pearl](/articles/pearl-prl-mining-guide-2026/)

## Co przejście Pearl na FP8 oznacza dla serii RTX 30 i 40

Na 28 listopada **FP8 w Pearl było już aktywne w sieci testowej**. Zmiana reguł konsensusu włączona do kodu 26 listopada pozostawiała wysokość bloku aktywacji w sieci głównej nieustaloną. FP8 oznacza tutaj operacje macierzowe na 8-bitowych liczbach zmiennoprzecinkowych z określonymi regułami zaokrąglania. Reguły obejmowały dwa profile arytmetyczne, H100 i B200. Sama obsługa niektórych operacji FP8 przez kartę nie wystarcza do uzyskania wyników akceptowanych w którymkolwiek z tych profili. [Zmiana reguł konsensusu Pearl włączona do kodu](https://github.com/pearl-research-labs/pearl/pull/528) · [Profile urządzeń w weryfikatorze](https://github.com/pearl-research-labs/pearl/blob/adbfbbac351311859f7f662060f40ef6e57fe109/zk-pow/src/v4/api/public_params.rs)

- **Seria RTX 30, w tym nasza 3070.** Rdzenie Tensor w architekturze Ampere nie wykonują natywnie operacji FP8. Jeśli sieć główna aktywuje profile włączone do kodu i nie pojawi się zgodny program wydobywczy nadający się do praktycznego użytku, dzisiejszy przychód z Pearl będzie słabą podstawą prognozy dla tych kart. [Tabele zdolności obliczeniowych NVIDIA](https://docs.nvidia.com/cuda/cuda-programming-guide/05-appendices/compute-capabilities.html)
- **Seria RTX 40.** Architektura Ada obsługuje operacje FP8 natywnie, lecz stosuje inne reguły akumulacji wyników. Osobna, otwarta propozycja opisuje profil Ada przetestowany na RTX 4070 Ti SUPER. Prace nad weryfikatorem konsensusu i systemem dowodów wciąż nie były ukończone. Na 28 listopada propozycja pozostawała otwarta. Nie testowaliśmy żadnej karty RTX 40. [Propozycja profilu urządzeń Ada i wyniki testów](https://github.com/pearl-research-labs/pips/pull/16)

## Czy NEB będzie kolejną opłacalną monetą po Pearl?

Wynik próby, **4.94 NEB dziennie**, obejmuje nagrody naliczone w puli, w tym niepotwierdzone. Przy tej wydajności **przychód pokrywał koszt energii kart przy cenie około $0.19/NEB**. Zrównanie się z marżą Pearl wynoszącą $2.81 wymagało ceny około **$0.76/NEB** przy stałej wydajności wydobycia, opłatach, koszcie energii i stawce przychodu Pearl. Po uwzględnieniu wyłącznie potwierdzonych nagród progi wzrastają odpowiednio do około $0.21 i $0.85. Aby obliczyć cenę, przy której wydobycie na twojej koparce pokrywa koszt prądu, podziel dzienny koszt energii przez liczbę monet wydobywanych dziennie.

**Nowi górnicy konkurowaliby o te same nagrody.** Jeśli dotychczasowi górnicy Pearl przeniosą się do NEB i po dostosowaniu trudności liczba naliczanych ci monet spadnie o połowę, przy cenie $0.442/NEB te trzy karty przyniosą około $1.09 przychodu i **$0.16 dziennie** po odjęciu kosztu energii kart, z uwzględnieniem niepotwierdzonych nagród. Dodatkowe 60 W poboru mierzonego w gniazdku kosztowałoby około $0.17 dziennie. Przy tak małej marży wyłączenie koparki jest realną opcją. Scenariusz zakłada stały kurs NEB i stały pobór mocy samych kart.

**Użyteczność wyników to osobny powód do przeprowadzenia testu.** Oprogramowanie Pearl łączy mnożenie macierzy z udostępnianiem modelu do inferencji przez program wydobywczy. Sama standardowa wypłata z puli nie mówi nic o popycie na usługi inferencji. NEB tworzy klasyfikatory do zastosowań astronomicznych, które da się wyeksportować. Eksperyment zespołu NEB na słabo świecących gwiazdach pokazał ograniczenia tych klasyfikatorów na danych spoza rozkładu treningowego. Wyniki techniczne obu projektów nie potwierdzają, że znajdzie się nabywca na efekty ich pracy. [Architektura wydobycia Pearl](https://github.com/pearl-research-labs/pearl) · [Wyniki naukowe NEB i perspektywy długoterminowe](/articles/neb-blockchain-proof-of-training/)

**Jeśli masz już kartę RTX 3070, warto uwzględnić NEB jako opcję rezerwową.** Przed zmianą monety ponownie sprawdź stan aktywacji w sieci głównej Pearl, obsługiwane wersje programów wydobywczych, trudność wydobycia NEB oraz kurs oferty kupna, po którym da się sprzedać monety. Przez kilka dni mierz rozliczone nagrody i zużycie energii w gniazdku. Uwzględnij też pobór mocy w spoczynku oraz wyniki konkurencyjnych monet. Test porównuje dwie monety na jednym modelu karty graficznej. Aby powtórzyć część testu dotyczącą NEB, skorzystaj z [instrukcji wydobycia w puli Suprnova](/articles/how-to-mine-neb/).
