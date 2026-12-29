---
title: "Jak sprawdzić, czy pamięć ECC działa w systemie Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Sprawdź, czy ECC działa w systemie Linux. Porównaj obsługę sprzętową, ustawienia firmware i liczniki błędów pamięci."
genre: ["Poradniki sprzętowe", "Niezawodność systemów"]
tags: ["Pamięć ECC", "Linux", "EDAC", "Błędy pamięci", "Domowe laboratorium"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Ilustracja modułu pamięci nad ciemną płytą główną z turkusowymi ścieżkami"
coverCaption: ""
---

Aby sprawdzić, czy **pamięć ECC** jest włączona w systemie Linux, zweryfikuj konfigurację sprzętu, odczytaj aktywny tryb pamięci w firmware i poszukaj raportów o błędach pamięci na hoście. Odczyt licznika równy zero oznacza, że w danym okresie nie zarejestrowano błędów danego typu dla tego kontrolera. Brak liczników nie pozwala potwierdzić raportowania w systemie Linux.

Wykonaj te czynności na **fizycznym hoście**, czyli na serwerze domowym lub urządzeniu sieciowej pamięci masowej (NAS). Maszyna wirtualna widzi sprzęt i telemetrię udostępnione przez hipernadzorcę. [Omówienie pamięci ECC](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) wyjaśnia, jak korekcja błędów chroni dane.

## Sprawdź sprzęt i firmware

Porównaj **dokładny model procesora, płyty głównej lub NAS i numery katalogowe zainstalowanych modułów pamięci** z dokumentacją producenta. Sprawdź obsługiwany typ modułów i sposób obsadzenia gniazd. Poszukaj wyraźnego potwierdzenia obsługi ECC na poziomie systemu dla danej kombinacji procesora i pamięci. Mechanizm ECC wbudowany w układ DDR5 działa wewnątrz każdego układu DRAM i nie obejmuje połączenia z kontrolerem pamięci. [Omówienie ECC wewnątrz układu DDR5 firmy Kingston](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

W **BIOS-ie lub UEFI** sprawdź aktywny tryb pamięci, jeśli producent go wyświetla. Zapisz wersję firmware i dokładną wartość ustawienia. Jeśli płyta pokazuje tylko `Auto`, sprawdź opis producenta dla swojej konfiguracji. Wpis w wykazie sprzętu nie określa aktywnego trybu.

Użyj narzędzia [dmidecode](https://www.nongnu.org/dmidecode/), aby odczytać **SMBIOS**, czyli wykaz sprzętu udostępniany przez firmware. Typ 16 opisuje fizyczną tablicę pamięci. Typ 17 opisuje zainstalowane urządzenia pamięci. Odczytaj numer katalogowy modułu w każdym zajętym gnieździe i porównaj `Data Width` z `Total Width`, gdy obie wartości są dostępne.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

Wartość `Multi-bit ECC` w polu **`Error Correction Type`** typu 16 oznacza, że według firmware tablica pamięci obsługuje ten mechanizm. Większa szerokość całkowita to dodatkowa wskazówka. Przed wyciągnięciem wniosku potwierdź skonfigurowany tryb w firmware lub na podstawie danych sterownika. [Specyfikacja SMBIOS, typy 16 i 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Odczytaj telemetrię błędów pamięci w systemie Linux

**EDAC** w systemie Linux oznacza wykrywanie i korekcję błędów. Sterownik obsługujący raportowanie udostępnia kontrolery pamięci jako `mc0`, `mc1` itd. Wykonaj poniższe polecenia w powłoce zgodnej z POSIX, takiej jak `sh`. Polecenia tylko odczytują dane. [Dokumentacja EDAC w systemie Linux](https://docs.kernel.org/driver-api/edac.html)

```sh
for mc in /sys/devices/system/edac/mc/mc[0-9]*; do
  [ -d "$mc" ] || continue
  for field in mc_name ce_count ue_count seconds_since_reset; do
    [ -r "$mc/$field" ] || continue
    printf '%s/%s ' "${mc##*/}" "$field"
    cat "$mc/$field"
  done
done
```

**`ce_count`** zlicza błędy możliwe do skorygowania. **`ue_count`** zlicza błędy niemożliwe do skorygowania. Jeśli sterownik udostępnia **`seconds_since_reset`**, pole określa czas zliczania. Gdy plik `dimm_edac_mode` istnieje w katalogu `dimm*` lub `rank*`, podaje tryb danego modułu lub rangi zgłaszany przez sterownik. [Interfejs EDAC w sysfs systemu Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Jeśli pętla nie wypisze liczników, które da się odczytać, sprawdź **dziennik jądra z bieżącego uruchomienia**. Na hoście z systemd wykonaj poniższe polecenie. W innym środowisku sprawdź dziennik jądra poleceniem `sudo dmesg`. Szukaj wpisu, który wyraźnie dotyczy pamięci. Komunikat startowy sterownika lub ogólne zgłoszenie błędu sprzętowego nie pozwala potwierdzić raportowania błędów pamięci.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

W niektórych systemach błędy zgłasza **najpierw firmware**, które przekazuje rekord błędu systemowi operacyjnemu. Poszukaj w rekordzie sekcji dotyczącej pamięci. Przeczytaj całe zdarzenie w dzienniku i sprawdź dziennik zarządzania sprzętem, jeśli system go udostępnia. Brak wpisów nie pozwala potwierdzić przekazywania zdarzeń. Jeśli nie uzyskasz dostępu do dziennika, odnotuj to osobno. [Format rekordów błędów firmware w systemie Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Porównaj dwa hosty w domowym laboratorium

Te **przykłady poglądowe** pokazują, jak odczytać ten sam wpis w wykazie firmware przy różnych danych z systemu Linux.

| Dane | Host A z licznikami w systemie Linux | Host B bez liczników do odczytu |
| --- | --- | --- |
| Sprzęt | Producent obsługuje zainstalowany procesor, płytę i moduły DIMM | Producent obsługuje zainstalowany procesor, płytę i moduły DIMM |
| Firmware | SMBIOS podaje `Multi-bit ECC`. Aktywny tryb ECC jest widoczny | SMBIOS podaje `Multi-bit ECC`. Aktywny tryb jest niedostępny |
| Linux | `mc0/ce_count 0` i `mc0/ue_count 0` | Brak odczytywalnych liczników EDAC i rekordów błędów pamięci z bieżącego uruchomienia |
| Wniosek do zapisania | Według firmware ECC jest włączone. System Linux udostępnia liczniki z zerową liczbą zarejestrowanych błędów | Obsługa ECC jest udokumentowana. Aktywny tryb i raportowanie w systemie Linux pozostają niepotwierdzone |

*W przypadku hosta A zero dotyczy zaobserwowanego okresu. W przypadku hosta B zapisz, których danych brakuje, i sprawdź ścieżkę raportowania opisaną przez producenta.*

## Zapisz wyniki według listy kontrolnej

- **Sprzęt:** Zapisz model procesora, płyty lub NAS i numery katalogowe zainstalowanych modułów DIMM. Zachowaj opis konfiguracji obsługiwanej przez producenta.
- **Firmware:** Osobno zapisz wersję firmware, widoczny aktywny tryb pamięci i typ korekcji z SMBIOS.
- **Linux:** Zapisz wersję jądra z `uname -r`, nazwę kontrolera, liczniki CE i UE, czas od ostatniego wyzerowania, jeśli jest dostępny, oraz wpisy dotyczące błędów pamięci.
- **Decyzja:** Oceń osobno aktywny tryb ECC i raportowanie w systemie Linux. Zapisz odczyt początkowy wraz z datą. Jeśli błędy skorygowane się powtarzają, porównuj odczyty z tego samego okresu zliczania i postępuj zgodnie z diagnostyką producenta.
