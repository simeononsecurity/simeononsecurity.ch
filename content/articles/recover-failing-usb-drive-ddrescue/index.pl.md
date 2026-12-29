---
title: "Jak odzyskać pliki z uszkodzonego dysku USB za pomocą GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Odzyskaj pliki z uszkodzonego dysku USB w Linuksie. Wznów tworzenie obrazu w GNU ddrescue z plikiem mapy i zweryfikuj odzyskane pliki."
genre: ["Odzyskiwanie danych","Linux"]
tags: ["GNU ddrescue","odzyskiwanie plików z USB","tworzenie obrazu dysku","PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Pamięć USB obok przenośnego dysku, z niebieską smugą światła między nimi."
coverCaption: ""
---

Czy dysk USB zgłasza błędy odczytu, choć Linux nadal pokazuje jego oczekiwaną pojemność? Jeśli dysk utrzymuje połączenie, **utwórz obraz całego dysku za pomocą GNU ddrescue**. Zapisz obraz dysku (kopię całego urządzenia) i plik mapy (zapis postępu tworzenia obrazu) na innym fizycznym dysku.

Wznów kopiowanie za pomocą pliku mapy i odzyskaj pliki z obrazu. Jeśli utrata plików jest nie do przyjęcia, przerwij pracę i skorzystaj z profesjonalnego odzyskiwania danych.

W poniższym ćwiczeniu użyjesz obrazu o rozmiarze 16 MiB z dwoma znanymi plikami. Skopiujesz pierwszy MiB, wznowisz pracę z tym samym plikiem mapy i porównasz sumy kontrolne SHA-256 odzyskanych plików z oryginalnymi.

## Ustal, czy przerwać pracę

**Przerwij pracę i skontaktuj się z profesjonalnym serwisem odzyskiwania danych**, jeśli nie masz kopii zapasowej, a utrata plików jest nie do przyjęcia. Postąp tak samo, jeśli złącze jest uszkodzone, dysk nadmiernie się nagrzewa, Linux podaje nieprawidłową pojemność lub urządzenie wielokrotnie traci połączenie. Odłącz dysk po zatrzymaniu tworzenia obrazu. Unikaj wielokrotnego podłączania i ponawiania prób naprawy.

Spróbuj wykonać pierwszy przebieg tworzenia obrazu, jeśli dysk USB utrzymuje połączenie, zgłasza oczekiwaną pojemność i akceptujesz ryzyko utraty danych. Nie montuj nośnika źródłowego. Nie formatuj uszkodzonego dysku, nie naprawiaj na nim systemu plików i niczego na nim nie zapisuj. Zobacz [zalecenia bezpieczeństwa GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Przećwicz procedurę na jednorazowym obrazie

W terminalu Debiana lub Ubuntu użyj uprawnień administratora, aby zainstalować narzędzia potrzebne do ćwiczenia. Pakiet nazywa się `gddrescue`, a polecenie tworzące obraz to `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Utwórz obraz źródłowy i zapisz sumy kontrolne

Otwórz nową powłokę na potrzeby ćwiczenia. Po utworzeniu katalogu tymczasowego uruchamiaj wszystkie polecenia jako zwykły użytkownik. Polecenia korzystają ze zwykłych plików. System plików FAT zaczyna się na początku obrazu, więc ćwiczenie nie wymaga tablicy partycji ani montowania.

```bash
lab=$(mktemp -d) && cd "$lab" || exit 1
mkdir originals recovered
printf '123,456\n' > originals/REPORT.TXT
head -c 2097152 /dev/zero | LC_ALL=C tr '\000' 'A' > originals/SAMPLE.BIN
(cd originals && sha256sum REPORT.TXT SAMPLE.BIN) > SHA256SUMS

truncate -s 16M source.img
mkfs.fat source.img
mcopy -i source.img originals/REPORT.TXT originals/SAMPLE.BIN ::
```

### Skopiuj pierwszy MiB i wznów kopiowanie

Pierwsze polecenie ogranicza kopiowanie do **1 MiB**. Dzięki temu kopiowanie sprawnych danych testowych zatrzyma się w znanym miejscu. Ćwiczenie nie symuluje błędów odczytu.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

Obraz powinien mieć 1 048 576 bajtów. W pliku mapy ddrescue zapisuje, które zakresy skopiował. Zachowaj **to samo źródło, ten sam plik docelowy i ten sam plik mapy**, po czym usuń ograniczenie rozmiaru. Ddrescue pominie gotowe zakresy i skopiuje resztę. Zobacz [podręcznik GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Jeśli obrazy są identyczne, spodziewaj się 16 777 216 bajtów i braku komunikatów z `cmp`. Na prawdziwym dysku mogą pozostać nieczytelne zakresy. W przypadku kompletnego obrazu wartość `rescued` w mapie musi odpowiadać rozmiarowi źródła, a wartości `non-tried`, `non-trimmed`, `non-scraped` i `bad-sector` muszą wynosić zero. Samo zakończenie działania polecenia nie potwierdza kompletności obrazu.

### Wydobądź i zweryfikuj oba pliki

Odczytaj pliki z `rescue.img` i zapisz je w osobnym katalogu `recovered`. W tym katalogu zweryfikuj sumy kontrolne według listy sporządzonej z oryginałów.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

W angielskim wyniku terminala oba wiersze powinny kończyć się komunikatem `OK`, który potwierdza zgodność. Różnica sum kontrolnych lub brak pliku oznacza niepowodzenie weryfikacji. Jeśli podczas rzeczywistego odzyskiwania nie masz wcześniejszych sum, otwórz lub przetestuj odzyskane pliki na sprawnym nośniku. Samo otwarcie pliku daje mniejszą pewność niż zgodność sum kontrolnych.

## Utwórz obraz uszkodzonego dysku w Linuksie

### Sprawdź źródło i miejsce docelowe

Rozpoznaj **całe urządzenie USB** po typie połączenia, modelu, numerze seryjnym, jeśli jest dostępny, oraz pojemności. Do utworzenia obrazu użyj wpisu dysku, np. `/dev/sdb`. Odmontuj wszystkie zamontowane partycje źródła w menedżerze plików lub poleceniem `umount`. Następnie upewnij się, że źródło i jego partycje nie mają punktów montowania.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Użyj **innego fizycznego dysku**, na którym zmieści się obraz o pełnej pojemności dysku USB oraz odzyskane pliki. Wybierz system plików obsługujący obraz o takim rozmiarze. Zastąp `/mnt/healthy` rzeczywistym punktem montowania miejsca docelowego. Porównaj źródło wskazane przez `findmnt` z drzewem urządzeń z `lsblk`.

Jeśli na przykład `findmnt` pokazuje `/dev/sdc1`, sprawdź, czy `lsblk` wyświetla tę partycję pod `/dev/sdc` i czy uszkodzony dysk USB jest innym urządzeniem, np. `/dev/sdb`. Przerwij, jeśli miejsce docelowe nie jest zamontowane lub nie masz pewności, czy znajduje się na osobnym dysku fizycznym.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

W zmiennej `source` wskaż zweryfikowane dowiązanie do całego urządzenia w katalogu `/dev/disk/by-id/`, bez końcówki określającej partycję. Ustaw `recovery` na sprawnym dysku. Utwórz nowy katalog dla każdego urządzenia USB. Jeśli nie uda się utworzyć katalogu lub masz wątpliwości co do dowiązania źródła, przerwij i sprawdź ścieżki.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Wykonaj pierwszy przebieg

Przed potwierdzeniem sprawdź kolejność argumentów. Najpierw podaj źródło, potem plik obrazu, a na końcu plik mapy. Opcja `--no-scrape` pomija etap szczegółowego odczytu, dzięki czemu w pierwszym przebiegu ddrescue poświęca mniej pracy na trudne obszary.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Jeśli musisz przerwać pracę, naciśnij **Ctrl+C** i poczekaj, aż ddrescue zapisze plik mapy i zakończy działanie. Przed wznowieniem jeszcze raz sprawdź, czy to właściwe urządzenie i czy nie jest zamontowane. Uruchom to samo polecenie z tym samym obrazem i plikiem mapy. Przechowuj oba pliki razem podczas odzyskiwania i po nim. Zobacz [opcje GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Odzyskaj pliki z obrazu

Jeśli narzędzie do odzyskiwania odczytuje system plików w obrazie, spróbuj skopiować pliki z zachowaniem nazw i układu katalogów. Użyj narzędzia, które otwiera obraz w trybie tylko do odczytu. Jeśli zamierzasz próbować naprawy systemu plików, pracuj na kopii obrazu.

Jeśli systemu plików nie da się odczytać, spróbuj użyć **PhotoRec** na obrazie. W Debianie lub Ubuntu zainstaluj pakiet `testdisk`, który zawiera polecenie `photorec`. PhotoRec szuka sygnatur plików i zwykle nie zachowuje ich oryginalnych nazw ani struktury katalogów.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Wybierz odpowiednią partycję w obrazie, a następnie opcję **Search** (szukaj). Dla FAT, exFAT lub NTFS wybierz **Other** (inny). Jeśli PhotoRec oferuje opcję **Whole** (cała partycja) dla uszkodzonego systemu plików, użyj jej, aby przeskanować całą wybraną partycję.

Wskaż `photorec-output` na sprawnym dysku. PhotoRec zapisze odzyskane pliki w folderach `recup_dir.*`. Kolejne ekrany wyboru opisuje [przewodnik PhotoRec krok po kroku](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step).

### Ustal, czy ponowić odczyt nieczytelnych obszarów

Sprawdź odzyskane pliki przed kolejnym odczytem dysku USB. Jeśli nadal brakuje ważnych plików, a dysk działa stabilnie, sprawdź tożsamość i stan zamontowania źródła, zanim ponowisz odczyt w jednym przebiegu. To polecenie pozwala też na szczegółowy odczyt trudnych obszarów. Liczba prób nie ogranicza czasu działania.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Przerwij, jeśli dysk zaczyna tracić połączenie, nagrzewa się lub coraz gorzej odczytuje dane. Jeśli ddrescue odzyska więcej danych, ponownie wydobądź pliki do nowego katalogu, aby zachować wcześniejsze wyniki. Skorzystaj z profesjonalnego odzyskiwania danych, jeśli uzasadnia to wartość pozostałych plików.

## Zachowaj zweryfikowane pliki

Skopiuj zweryfikowane odzyskane pliki w inne miejsce na sprawnym nośniku. Przechowuj obraz i plik mapy razem do czasu sprawdzenia potrzebnych plików. W przypadku innych platform i scenariuszy zobacz [zestawienie narzędzi do odzyskiwania danych](/articles/best-data-recovery-tools-recover-lost-files/).
