---
title: "Instalacja RayScout na Orbic RC400L z autoryzowanym dostępem przez USB"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Uruchom wersję demonstracyjną RayScout lub zainstaluj hub na Orbic RC400L z uprawnieniami administratora przez USB."
genre: ["Bezpieczeństwo sieci bezprzewodowych", "Prywatność", "Diagnostyka sieci"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "instalacja"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Ilustracja redakcyjna małego hotspotu połączonego z laptopem przez USB."
coverCaption: ""
---

Zainstaluj RayScout, kopiując hub ARMv7 projektu na Orbic RC400L, którego **istniejąca sesja debugowania USB ma już uprawnienia administratora**. Uruchom hub na pierwszym planie i otwórz panel przez przekierowanie USB. W przypadku standardowego Orbica lub urządzenia bez istniejącego dostępu administratora zacznij od wersji demonstracyjnej na komputerze. Otrzymasz ten sam interfejs z symulowanymi obserwacjami.

Ten przewodnik dotyczy wydania **v1.0.1**. Pliki desktopowe są instalatorami dla odpowiednich systemów operacyjnych. Oddzielny plik `rayscout-linux-armv7` to używany tutaj plik wykonywalny huba. Instalator i oznaczony tagiem plik README różnią się dostępnymi opcjami menu, a instalator sieciowy korzysta z uprzywilejowanej ścieżki dostępu do urządzenia. Bezpośrednia procedura kopiowania poniżej używa istniejącej sesji USB. Sprawdzono ją względem oznaczonego tagiem kodu źródłowego. Uruchomienia na urządzeniu jeszcze nie zweryfikowano. [Wydanie RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Sprawdź urządzenie i pobierz pliki

1. Odczytaj etykietę sprzętu. Użyj **Orbic RC400L** z działającym EFF Rayhunter. Podobnie wyglądający RC400LX lub inne urządzenie obsługiwane przez Rayhunter wymaga osobnych dowodów zgodności. [Wymagania sprzętowe RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Wyeksportuj potrzebne nagrania Rayhunter i zapisz je poza hotspotem. Naładuj urządzenie i podłącz je do komputera przewodem USB obsługującym transmisję danych. Na komputerze musi działać Android Debug Bridge (ADB). [Sterowanie nagraniami EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Dokumentacja Android Debug Bridge](https://developer.android.com/tools/adb)
3. Pobierz `rayscout-linux-armv7` z oznaczonego tagiem wydania oraz plik [`rules.json` z tego samego tagu](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Oblicz SHA-256 pliku wykonywalnego poleceniem `shasum -a 256 rayscout-linux-armv7` w macOS, `sha256sum rayscout-linux-armv7` w Linuksie lub `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` w PowerShell. Porównaj pełną wartość z polem `digest` zasobu ARMv7 w [metadanych wydania GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). Zgodność potwierdza, że pobrany plik odpowiada opublikowanemu zasobowi.

## Przenieś i uruchom hub przez USB

Na komputerze sprawdź sesję USB. Na potrzeby tej procedury podłącz tylko Orbica. Kontynuuj, gdy ADB wyświetli oczekiwane urządzenie ze stanem `device`, a istniejąca powłoka zwróci `uid=0`. Jeśli ADB zgłosi `unauthorized` albo powłoka zwróci inny identyfikator użytkownika, zatrzymaj się przed kopiowaniem plików. [Dokumentacja urządzeń ADB i powłoki](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

W folderze zawierającym dwa pobrane pliki zapisz poniższą treść jako `config.json`. Oba nasłuchujące adresy są przypisane do interfejsu loopback urządzenia. Przykład używa osobnego katalogu danych i wyłącza przekazywanie GPS podczas sprawdzania panelu.

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

Utwórz nowy katalog tymczasowy. Te kroki instalują osobną kopię pliku wykonywalnego i pozostawiają ustawienia uruchamiania oraz zapory bez zmian. [Kod źródłowy konfiguracji RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Kontynuuj tylko wtedy, gdy ADB wyświetli **Staging directory created**. Wykonaj poniższe polecenia w podanej kolejności i zatrzymaj się, jeśli przesyłanie plików lub zmiana uprawnień się nie powiedzie.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

W powłoce Orbica uruchom hub na pierwszym planie.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Pozostaw ten terminal otwarty. W drugim terminalu skonfiguruj przekazywanie portu. Opcja `--no-rebind` nie pozwala ADB zastąpić istniejącego przekierowania portu na komputerze. [Opis poleceń ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Po poprawnym przekierowaniu otwórz na podłączonym komputerze **`http://127.0.0.1:8090`**. Jeśli ADB zgłosi konflikt, zatrzymaj się i sprawdź istniejące mapowanie. Upewnij się, że panel się ładuje i pokazuje stan Rayhunter. Porównaj stan z panelem Rayhunter dostępnym przez Wi-Fi hotspotu. Nowa obserwacja własnego punktu dostępowego sprawdza ścieżkę zbierania danych. Poczekaj na aktualizację kolektorów i użyj logu pierwszego planu do diagnozowania problemów.

Po zakończeniu naciśnij **Ctrl+C** w terminalu, w którym działa RayScout. Jeśli utworzono opisane wyżej przekierowanie, usuń je poleceniem `adb forward --remove tcp:8090`. Pliki tymczasowe i ewentualna zapisana sesja pozostaną w `/data/rayscout-local`. Zgodnie z tą procedurą po ponownym uruchomieniu trzeba ręcznie uruchomić hub. Instalacja skonfigurowana do dostępu przez Wi-Fi domyślnie używa **`http://192.168.1.1:8090`**. Ta konfiguracja USB korzysta z adresu przekierowanego na komputer. [Kod źródłowy uruchamiania RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [Dokumentacja panelu RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Wypróbuj panel bez Orbica

W systemie macOS lub Linux zainstaluj obsługiwany łańcuch narzędzi Go. Moduł wymaga co najmniej Go 1.22. Pobierz i rozpakuj źródła v1.0.1 w nowym katalogu, przejdź do `orbic-hub`, a następnie zbuduj plik wykonywalny huba. Użyj tymczasowej konfiguracji, aby demo utrzymywało HTTP, wejście GPS i pliki sesji lokalnie. [Instalacja Go](https://go.dev/doc/install) · [Moduł RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

Otwórz **`http://127.0.0.1:8090`** i poczekaj na symulowane obserwacje. Test desktopowy na komputerze Mac z Apple Silicon potwierdził działanie panelu demo i przykładowych obserwacji. Oznaczone tagiem źródła v1.0.1 wewnętrznie podają wersję `1.0.0`, dlatego pobrany plik identyfikuj za pomocą tagu lub opublikowanego skrótu. Zatrzymaj demo klawiszami **Ctrl+C**. [Uruchamianie demonstracyjne RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Zacznij od odpowiedniego sprzętu

STS Collective oferuje [przygotowane urządzenia Orbic z wyborem oprogramowania układowego](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Szukaj RayScout, jeśli oferta obejmuje DagShell. Jeśli planujesz samodzielną instalację huba, przed zamówieniem sprawdź etykietę RC400L i istniejący dostęp administratora przez USB. Kod **SIMEONONSECURITY** daje do 20% zniżki na kwalifikujące się produkty.

Przeczytaj [co RayScout dodaje do Rayhuntera](/articles/rayscout-orbic-rc400l-rf-monitoring/) przed dodaniem czujników lub eksportów. Skorzystaj z [przewodnika po laboratorium prywatności Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/), aby sprawdzić wszystkie trzy usługi, albo z [przewodnika rozwiązywania problemów z Rayhunterem](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) dotyczącego nagrań i diagnostyki urządzenia.
