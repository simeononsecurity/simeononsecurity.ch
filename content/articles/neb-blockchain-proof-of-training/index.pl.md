---
title: "Czy dowód trenowania w NEB daje wyniki przydatne w nauce?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Oceń blockchain NEB na podstawie modeli Kepler i TESS, próby kontrolnej, która ujawniła słabość modelu na słabszych gwiazdach, oraz dowodów potrzebnych do trwałego wykorzystania w nauce."
genre: ["Blockchain", "Uczenie maszynowe", "Astronomia"]
tags: ["Neural Engine Byte", "dowód trenowania NEB", "Kepler", "TESS", "klasyfikatory astronomiczne", "dowód użytecznej pracy"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Porównanie 56 wskazań zaćmień na rzeczywistych krzywych blasku z 319 wskazaniami w próbie kontrolnej z odwróconym znakiem."
coverCaption: ""
---

Neural Engine Byte (NEB) tworzy **modele dostępne do niezależnej weryfikacji**. Najmocniejszy z opublikowanych testów pokazuje też, gdzie model przestaje być przydatny. Wśród sygnałów teleskopowych odłożonych na potrzeby oceny model NEB dla Transiting Exoplanet Survey Satellite (TESS) wykrył 223 z 250 zaćmień. W próbce słabszych gwiazd ten sam model wskazał więcej zaćmień w próbie kontrolnej z szumem niż w rzeczywistych obserwacjach. Dla astronoma wyniki te uzasadniają przetestowanie bezpłatnego modelu. Z perspektywy górnika rozważającego wieloletnie wydatki na prąd wciąż nie dowodzą, że znajdą się odbiorcy wyników pracy sieci. [Eksperyment TESS i próba kontrolna projektu](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Co dowód trenowania NEB pozostawia po utworzeniu bloku

**Dowód trenowania** uzależnia prawo do nagrody za wydobycie od wyniku obliczeń na danych treningowych. NEB stosuje arytmetykę całkowitoliczbową, dzięki czemu inne węzły odtwarzają wynik bez różnic. Funkcja skrótu BLAKE3 przekształca wynik i klucz próby w liczbę pełniącą funkcję losu. Spełnienie łatwiejszego progu sieci daje kwalifikujący się udział. Spełnienie bardziej rygorystycznego progu dla bloku pozwala górnikowi zaproponować blok. [Zasady kwalifikowania udziałów w NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

Sieć główna NEB ruszyła 18 listopada 2026 r. z dwoma **klasyfikatorami**, czyli małymi sieciami neuronowymi wytrenowanymi do przypisywania etykiet sygnałom. Model Kepler odróżnia możliwe tranzyty planet od wyników fałszywie dodatnich. Tranzyt to spadek jasności gwiazdy, gdy obiekt przechodzi przed jej tarczą. Model TESS odróżnia sygnały przypominające zaćmienia od sygnałów bezwartościowych. Każdy model ma własne wagi, czyli wartości liczbowe wyuczone podczas trenowania. Kolejne bloki na przemian korzystają z dwóch zbiorów danych. [Specyfikacja sieci głównej](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Architektura modeli](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| Od GPU do modelu gotowego do ponownego użycia | Co określa protokół |
|---|---|
| **Próba** | Nagłówek kandydującego bloku wyznacza 16 próbek. Obliczony na nich gradient treningowy, czyli proponowana korekta wag, pomaga wyznaczyć los. |
| **Udział kwalifikujący się do zapisu w łańcuchu** | Los spełniający próg udziału ustalony przez sieć kwalifikuje się do uwzględnienia w łańcuchu. Łatwiejsze do uzyskania udziały rozliczeniowe w puli wydobywczej służą innemu celowi. |
| **Aktualizacja modelu** | Blok zawiera listę kwalifikujących się udziałów z poprzedniej rundy. Węzły odtwarzają ich wkład i aktualizują odpowiednie wagi. Przy pustej liście wagi pozostają bez zmian. |
| **Eksport** | Węzeł udostępnia dane modelu za pośrednictwem wywołania `getmodel`. Badacze korzystają z migawek modelu, by oceniać osobne obserwacje i porównywać metody. |

To rozróżnienie ma znaczenie przy ocenie kosztów energii. Przy ustalonym stanie modelu górnicy zapisują w pamięci podręcznej dokładne wyniki obliczeń dla poszczególnych próbek i wykorzystują je ponownie w kolejnych próbach. Więcej prób oznacza więcej szans na wygraną. Nie oznacza proporcjonalnego postępu w trenowaniu modelu. Mechanizm konsensusu weryfikuje obliczenia. **Niezależna walidacja** pozwala ocenić wartość naukową. [Zasady dotyczące udziałów i aktualizacji](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Dokument techniczny o ponownym wykorzystaniu obliczeń i założeniach](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Interfejs węzła](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## W jakich warunkach wynik astronomiczny się sprawdza

Zespół projektu ocenił migawkę modelu TESS z **bloku 11 457** na 1860 sygnałach odłożonych na potrzeby oceny i pominiętych w trenowaniu. Reguła uznająca każdy sygnał za bezwartościowy osiąga 86.6% trafności, ponieważ takie sygnały dominują w próbce. NEB osiągnął 95.0%. Liczby błędów mówią czytelnikowi więcej niż ogólna trafność. [Ocena modelu TESS i przygotowanie danych](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| Sygnały odłożone na potrzeby oceny | Wynik |
|---|---:|
| **Wykryte znane zaćmienia** | 223 z 250 |
| **Przeoczone znane zaćmienia** | 27 z 250 |
| **Sygnały bezwartościowe oznaczone do weryfikacji** | 66 z 1610 |
| **Odsetek wskazań odpowiadających znanym zaćmieniom** | 223 z 289, około 77% |

W przypadku **1977 słabszych gwiazd**, których dane przetworzono w inny sposób, próba kontrolna ujawniła słabość modelu. Zespół odwrócił każdą krzywą blasku w pionie. Rzeczywisty spadek jasności staje się wtedy maksimum. Mimo to model uznał za zaćmienia 319 sygnałów na odwróconych krzywych i tylko 56 na rzeczywistych. Przekazanie astronomowi wszystkich wskazań modelu z tej próbki marnowałoby ograniczony czas dostępny na weryfikację. [Próba kontrolna na słabszych gwiazdach](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

Następnie zespół projektu sprawdził piksele obrazów źródłowych, aby ustalić, skąd pochodził spadek jasności. W dwóch przebiegach zespół zgłosił **sześć układów podwójnych zaćmieniowych**, czyli par gwiazd, które przechodzą jedna przed drugą. Pięć figurowało już w katalogach. Rozstrzygających dowodów dostarczyła analiza pikseli. Osobny program `neb-sky` przeszukuje większą liczbę krzywych blasku, korzystając z wątków CPU. Oprogramowanie wydobywcze projektu również oferuje tę funkcję, jeśli użytkownik ją włączy. Samo wydobycie bloku nie potwierdza udziału w tych poszukiwaniach. [Wyniki projektu](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Wydanie programu do przeszukiwania nieba](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## Co zapewniłoby NEB długoterminową zdolność do działania?

- **Zastosowanie naukowe.** Udostępnij niezależnemu zespołowi model o zamrożonych wagach i dane gwiazd, których model wcześniej nie analizował. Wyznacz stały budżet na weryfikację. Porównaj liczbę kandydatów wykrywanych na godzinę z wynikiem konwencjonalnego klasyfikatora lub metody rozpoczynającej analizę od pikseli. Opublikuj przeoczenia i fałszywe alarmy obok trafnych wykryć. Wcześniejszy test modelu Kepler pokazuje ryzyko. W ślepej próbie ze starszym modelem z sieci testowej, z bloku 1428, procedura wyszukiwania odnalazła 17 znanych sygnałów planetarnych, a klasyfikator oznaczył dziewięć z nich jako sygnały planet. [Odzyskiwanie sygnałów Keplera w ślepej próbie](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Wartość wynikająca z użycia blockchaina.** Porównaj NEB z konwencjonalnym trenowaniem na tych samych publicznych danych. Zastosuj tę samą miarę jakości na danych odłożonych do oceny i zmierz zużycie energii na wejściu zasilania sieciowego. Odtwarzalna historia wag ułatwia osobie spoza projektu audyt wyniku. Gdyby tańsze trenowanie zapewniło równie skuteczną lub skuteczniejszą wstępną selekcję sygnałów, osłabiłoby to ekonomiczne uzasadnienie wykorzystania wydobycia jako mechanizmu finansowania. [Dokument techniczny NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Trwałe bezpieczeństwo i finansowanie.** NEB zakłada jeden blok na minutę, wystartował z nagrodą emisyjną 20 NEB za blok, przeznacza 5% tej nagrody na projekt i zmniejsza ją o połowę co 450 000 bloków. W miarę spadku nagrody emisyjnej monitoruj udział niezależnych górników, przychody z opłat i dalsze wykorzystanie modeli. Obecność tokena w obrocie i działające oprogramowanie wydobywcze nie dowodzą ani istnienia stałych klientów, ani odporności na koncentrację wydobycia. [Parametry konsensusu](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Założenia projektu dotyczące bezpieczeństwa](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

Dotychczasowe wyniki NEB uzasadniają **próbę badawczą**. Długoterminowa inwestycja w wydobycie wymaga mocniejszych dowodów. Warto zwrócić uwagę na to, czy niezależny zespół, korzystając z opublikowanej migawki modelu, wykryje więcej rzeczywistych sygnałów w ramach ustalonego budżetu. Jeśli chcesz samodzielnie przetestować sieć, skorzystaj z [poradnika wydobywania NEB w puli](/articles/how-to-mine-neb/). Koszt eksperymentu oszacujesz na podstawie [porównania wydobycia NEB i Pearl na RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
