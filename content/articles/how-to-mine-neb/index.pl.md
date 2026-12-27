---
title: "Jak wydobywać NEB w Linuksie za pomocą karty NVIDIA i puli Suprnova"
date: 2026-11-28
lastmod: 2026-12-27
toc: true
draft: false
description: "Wydobywaj NEB pod Linuksem na karcie NVIDIA. Porównaj adresy TLS, opłaty i progi wypłat w Suprnova, HeroMiners, 2Miners i LuckyPool."
genre: ["Wydobycie na kartach graficznych", "Linux"]
tags: ["wydobywanie NEB", "Neural Engine Byte", "Suprminer", "Suprnova", "RTX 3070", "wypłaty z puli"]
cover: "/img/cover/neb-gpu-pool-payout.webp"
coverAlt: "Trzy etapy wydobywania NEB w puli: od udziału przesłanego przez kartę graficzną przez naliczenie nagrody przez pulę po wypłatę do portfela."
coverCaption: ""
---

**Aby wydobywać Neural Engine Byte (NEB) w Linuksie, podaj w Suprminer swój publiczny adres odbiorczy NEB i połącz się z pulą Suprnova przez port TLS 7806.** Pierwszą oznaką poprawnego działania jest zaakceptowany udział widoczny w programie wydobywczym. Drugą jest widoczny w puli worker przypisany do tego samego adresu. W naszym teście w listopadzie 2026 r. wszystkie trzy karty GeForce RTX 3070 przeszły obie kontrole. W teście przed grudniową aktualizacją sieci użyto Suprminer v1.9.63. [Instrukcja konfiguracji Suprnova](https://neb.suprnova.cc/StartMining.html)

## Najważniejsze informacje

- Podaj puli wyłącznie **publiczny adres odbiorczy**. Zaszyfrowany plik portfela i hasło przechowuj na zaufanym komputerze.
- Sprawdź, czy na **każdej wybranej karcie GPU zaakceptowano co najmniej jeden udział**, i zweryfikuj nazwę workera w Suprnova.
- Przed wyborem puli zapasowej porównaj [adresy pul wydobywczych NEB](#compare-neb-mining-pools).
- Śledź nagrody od statusu **„niepotwierdzone” do statusu „gotowe do wypłaty”**, zanim uwzględnisz je w saldzie środków dostępnych do wydania.

## Zanim zaczniesz

- **Sprzęt i czas.** W tej instrukcji korzystamy z Linuksa na x86-64 i karty NVIDIA RTX 3070. Wskazana wersja programu wydobywczego obsługuje karty z serii GTX 16 oraz RTX od 20 do 50. Zalecany jest sterownik NVIDIA w wersji 610 lub nowszej. Jeśli sterownik działa poprawnie, zarezerwuj około 15 do 30 minut na konfigurację oraz dodatkowy czas na udziały i wypłatę. Potrzebujesz dostępu do powłoki i katalogów, w których masz prawo zapisu. Uruchom program wydobywczy jako zwykły użytkownik.
- **Portfel i oprogramowanie.** Portfel udostępnia projekt NEB. Suprnova osobno udostępnia Suprminer. Zapisz pobrane pakiety w różnych katalogach, aby nie pomieszać plików z sumami kontrolnymi. [Wydanie portfela NEB](https://github.com/SilasEigen/neb/releases/tag/v1.2.0) · [Wydanie Suprminer użyte poniżej](https://github.com/ocminer/suprminer/releases/tag/v1.9.120)
- **Wybór kart.** Uruchom `nvidia-smi -L` i zapisz UUID każdej karty GPU przeznaczonej do tego testu. Najpierw zatrzymaj inne zadania wykonywane na tych kartach. Poniższy przykład polecenia korzysta z jednej karty GPU. Pula pozwala przypisać kilka kart GPU do jednego workera. [Instrukcja wydobywania NEB za pomocą Suprminer](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

## 1. Utwórz portfel i zapisz adres odbiorczy

Na zaufanym komputerze pobierz **pakiet portfela NEB 1.2.0** dla swojego systemu operacyjnego. Wydanie dla Linuksa zawiera klucz do weryfikacji podpisu, podpisaną listę sum kontrolnych i podpis archiwum. Porównaj odcisk klucza z odciskiem podanym w instrukcji wydania projektu, zweryfikuj podpis i archiwum, a następnie rozpakuj pakiet. Portfel i program wydobywczy mogą działać na różnych komputerach. [Wydanie portfela i instrukcja weryfikacji](https://github.com/SilasEigen/neb/blob/v1.2.0/README.md#releases)

Udostępniona wersja portfela dla Linuksa na x86-64 wymaga **glibc 2.34 lub nowszej**. Sprawdź wersję poleceniem `getconf GNU_LIBC_VERSION` na komputerze z portfelem. W przypadku Linuksa na x86-64 umieść w jednym katalogu archiwum oraz odpowiadające mu pliki `.sig` i `release-key.asc` z [wydania NEB 1.2.0](https://github.com/SilasEigen/neb/releases/tag/v1.2.0). Najpierw wyświetl klucz.

```bash
gpg --show-keys --with-fingerprint release-key.asc
```

Porównaj odcisk klucza z wartością **EBF3 A9A0 37BC D121 0464 2A30 D7FC 5241 9E25 BBC4** podaną w instrukcji wydania projektu. Kontynuuj tylko wtedy, gdy odciski są identyczne. Poniższe polecenia sprawdzają odłączony podpis archiwum przed rozpakowaniem.

```bash
wallet_archive=neb-1.2.0-linux-x86_64.tar.gz
gpg --import release-key.asc &&
  gpg --verify "$wallet_archive.sig" "$wallet_archive" &&
  tar -xzf "$wallet_archive"
```

Przejdź do rozpakowanego katalogu zawierającego `neb-wallet` i wybierz nieużywaną nazwę pliku portfela. Poniższe polecenia pochodzą z dokumentacji projektu. Jeśli masz już portfel w sieci głównej NEB, pomiń tworzenie portfela.

```bash
umask 077
./neb-wallet --wallet wallet.txt new
./neb-wallet --wallet wallet.txt address
```

**Zrób kopię zapasową zaszyfrowanego pliku portfela oraz hasła.** Na koparkę skopiuj wyłącznie publiczny adres zaczynający się od `neb1`. W Suprnova adres pełni funkcję identyfikatora konta. Podane niżej hasło do wydobywania `x` to wartość zastępcza używana przez pulę. [Dokumentacja portfela NEB](https://github.com/SilasEigen/neb/blob/v1.2.0/docs/testnet.md#wallet) · [Konfiguracja Suprnova](https://neb.suprnova.cc/StartMining.html)

## 2. Zweryfikuj Suprminer i sprawdź zbiór danych

Na obecnej sieci używaj z kartą NVIDIA **Suprminer v1.9.79 lub nowszego**. Od bloku 30420 z 9 grudnia 2026 r. każda próba wydobycia NEB wykorzystuje oba modele, Kepler i TESS. [Informacja Suprminer o aktualizacji sieci](https://github.com/ocminer/suprminer/releases/tag/v1.9.79)

Na koparce pobierz `suprminer-1.9.120-linux-x86_64.tar.gz` do pustego katalogu ze [strony pobierania Suprminer v1.9.120](https://github.com/ocminer/suprminer/releases/tag/v1.9.120). Poniższa suma kontrolna dotyczy **wyłącznie tej kompilacji dla kart NVIDIA w Linuksie**. Jeśli weryfikacja się nie powiedzie, przerwij pracę przed rozpakowaniem. W przypadku innego wydania pobierz sumę kontrolną dla konkretnego pliku. [Opublikowana suma kontrolna SHA-256](https://github.com/ocminer/suprminer/releases/download/v1.9.120/suprminer-1.9.120-linux-x86_64.tar.gz.sha256)

```bash
archive=suprminer-1.9.120-linux-x86_64.tar.gz
printf '%s  %s\n' \
  dfd8e43ec85fb52f838008e9ed9acb2d28e5f7f80bd1b03468758d0adfc16362 \
  "$archive" | sha256sum --check --strict - &&
  tar -xzf "$archive" &&
  cd suprminer-1.9.120
```

Ustaw UUID karty GPU na podstawie wyniku polecenia `nvidia-smi -L`. Przy pierwszym uruchomieniu Suprminer v1.9.120 pobiera i weryfikuje `neb-datasets.bin`. W przypadku instalacji bez dostępu do internetu skopiuj **zbiór danych sieci głównej o rozmiarze 16 087 037 bajtów** do katalogu z plikiem wykonywalnym albo przekaż `--neb-dataset /path/to/neb-datasets.bin`. Autotest porównuje wyniki GPU z wynikami referencyjnymi CPU dla obu typów zadań, po czym program kończy działanie. [Wydanie zbioru danych](https://github.com/SilasEigen/neb/releases/tag/v1.0.1) · [Autotest programu wydobywczego i opcje pracy bez dostępu do internetu](https://github.com/ocminer/suprminer/blob/v1.9.120/docs/NEB_RELEASE_GUIDE.md)

```bash
export CUDA_VISIBLE_DEVICES='GPU-REPLACE-WITH-YOUR-UUID'
./suprminer-neptune -a neb -d 0 --neb-test
```

## 3. Połącz się z pulą i zweryfikuj workera

Zastąp poniższy adres swoim adresem odbiorczym i zachowaj przyrostek `.rig01` jako nazwę workera. Uruchom program na pierwszym planie, aby widzieć błędy połączenia. **Port 7806 służy do wydobywania w puli przez szyfrowane połączenie. Port 7807 służy do wydobywania solo**, które ma inny schemat wypłat. [Porty i ustawienia Suprnova](https://neb.suprnova.cc/StartMining.html)

```bash
./suprminer-neptune -a neb -d 0 \
  -o stratum+ssl://neb.suprnova.cc:7806 \
  -u YOUR_NEB_ADDRESS.rig01 -p x
```

W tym przykładzie `-a` wybiera NEB, `-d` wskazuje widoczną kartę GPU, `-o` ustawia adres serwera puli, a `-u` przekazuje adres odbiorczy i nazwę workera. Jeśli próba na jednej karcie przebiegnie pomyślnie, karta GPU 0 będzie przyjmować zadania, a pod Twoim adresem pojawi się worker o nazwie `rig01`.

W teście na trzech kartach udostępniliśmy trzy wybrane karty, wpisując ich UUID w `CUDA_VISIBLE_DEVICES` jako listę rozdzieloną przecinkami, i użyliśmy `-d 0,1,2`. Te numery odpowiadają pozycjom kart na liście widocznych urządzeń. Każda z trzech kart przesłała udziały, które zostały zaakceptowane. **Sprawdź liczbę zaakceptowanych udziałów na każdej karcie**, a następnie wklej publiczny adres *bez* przyrostka z nazwą workera do [panelu workerów Suprnova](https://neb.suprnova.cc/YourStats.html).

### Porównanie pul wydobywczych NEB {#compare-neb-mining-pools}

Wybierz pobliski serwer TLS do wydobywania wspólnego. Zestawienie zawiera ustawienia opublikowane przez operatorów według stanu na 27 grudnia 2026 r. Połączenie TLS powiodło się na wszystkich czterech przykładowych portach. Listopadowy test dotyczył Suprnova. Przyjmowanie udziałów i wypłaty w pozostałych pulach wymagają próby wydobycia.

| Pula | Adres TLS do wydobywania wspólnego | Opłata puli | Minimalna wypłata w NEB |
|---|---|---|---|
| [Konfiguracja puli Suprnova](https://neb.suprnova.cc/StartMining.html) | `stratum+ssl://neb.suprnova.cc:7806` | 1% | 0.01 NEB |
| [Konfiguracja puli HeroMiners](https://neb.herominers.com/how-to-mine-neb/) | `stratum+ssl://us2.neb.herominers.com:1120` | 1% | 1 NEB |
| [Konfiguracja puli 2Miners](https://neb.2miners.com/help#servers-ssl) | `stratum+ssl://us-neb.2miners.com:19494` | 1% | [1 NEB](https://neb.2miners.com/) |
| [Konfiguracja puli LuckyPool](https://neb.luckypool.io/how-to-mine) | `stratum+ssl://eu.lproute.com:3370` | 1% | [1 NEB](https://luckypool.io/neb) |

W HeroMiners twój adres NEB służy jako login bez rejestracji. Usługa obsługuje wydobywanie wspólne i samodzielne. Wypłaty w NEB są realizowane co godzinę po osiągnięciu 1 NEB dostępnego do wypłaty. Do porównania z tabelą wybierz wydobywanie wspólne. [Opłaty i wypłaty w HeroMiners](https://neb.herominers.com/)

Aby ręcznie zmienić pulę, zatrzymaj program wydobywczy. Jeśli nowa pula obsługuje Suprminer, wpisz jej adres TLS jako wartość `-o`. Sprawdź instrukcję puli pod kątem formatu adresu, przyrostka identyfikatora koparki i hasła. Jeśli operator wskazuje inny program, użyj wersji zgodnej z grudniową aktualizacją. Po ponownym uruchomieniu poczekaj na zaakceptowany udział w dzienniku i wyszukaj swój publiczny adres w panelu nowej puli. Każda pula prowadzi oddzielne saldo. Przed zmianą porównaj stare saldo z progiem wypłaty.

## 4. Prześledź rozliczenie pierwszego udziału aż do wypłaty

Te etapy wypłaty dotyczą Suprnova.

| Co widzisz | Co sprawdzić |
|---|---|
| **Liczba zaakceptowanych udziałów rośnie, a saldo wciąż jest puste** | Udział potwierdza wykonaną pracę. Gdy pula znajduje bloki, Suprnova rozdziela nagrody według ostatnich N udziałów (PPLNS). |
| **Tempo haszowania różni się od wyników z listopada** | Przed blokiem 30420 Kepler i TESS działały z różną szybkością w naprzemiennych blokach. Porównuj próby z tymi samymi regułami sieci lub śledź naliczenia z wielu bloków. |
| **Autotest GPU kończy się błędem lub pula odrzuca wszystkie udziały** | Sprawdź wybraną kartę GPU i zbiór danych. Przed kontynuowaniem przeczytaj komunikat o pierwszej zgłoszonej rozbieżności. |
| **Saldo zawiera niepotwierdzone NEB** | Suprnova nalicza nagrodę za blok po pierwszym potwierdzeniu i udostępnia ją do wypłaty po 101 potwierdzeniach. |
| **Saldo dostępne do wypłaty osiąga 0.01 NEB** | Przy ustawieniach domyślnych wypatruj najbliższej godzinowej partii wypłat według czasu UTC. Odbiorcy dzielą się opłatą sieciową. |

Suprnova podaje dla Suprminer **opłatę na rzecz puli w wysokości 1%** i **opłatę deweloperską dla NEB w wysokości 0%**. W początkowym okresie obowiązywania nagrody za blok 19 z 20 nowo emitowanych NEB na blok trafia do górnika lub puli, a jedna jednostka trafia do projektu zgodnie z regułami konsensusu. Suprnova zatrzymuje opłaty transakcyjne z bloku. [Opłaty puli, czas dojrzewania nagród i warunki wypłat](https://neb.suprnova.cc/)

## Zdecyduj, czy kontynuować wydobywanie

Zakończ próbę uruchomioną na pierwszym planie skrótem **Ctrl+C**. Zapisz godziny pomiarów, saldo początkowe i końcowe, wypłaty oraz zużycie energii. Miernik podłączony do gniazdka uwzględnia pobór energii przez wentylatory i straty w zasilaczu. Te koszty mają największe znaczenie przy niewielkiej dziennej marży. Przykładowe obliczenia znajdziesz w [porównaniu opłacalności wydobywania NEB i Pearl na trzech kartach RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/). Więcej informacji o Kepler i TESS znajdziesz w artykule [co daje dowód trenowania w NEB](/articles/neb-blockchain-proof-of-training/).
