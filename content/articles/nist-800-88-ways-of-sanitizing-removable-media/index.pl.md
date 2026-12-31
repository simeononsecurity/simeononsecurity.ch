---
title: "NIST SP 800-88 Rev. 2. Przewodnik po bezpiecznym usuwaniu danych z nośników"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Dobierz Clear, Purge lub Destroy dla HDD, SSD i wymiennych nośników flash. Zweryfikuj i udokumentuj wynik."
tags: ["Bezpieczne usuwanie danych","NIST SP 800-88","Dyski twarde","Dyski SSD","Pamięci USB","Płyty optyczne","Bezpieczeństwo danych"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Osoba trzymająca pamięć USB w pobliżu niszczarki"
coverCaption: ""
---

Zwykłe usunięcie plików lub szybkie formatowanie nie zapobiega odzyskaniu poufnych danych z niektórych wycofanych dysków twardych, dysków SSD i pamięci USB. Jak bezpiecznie usunąć dane przed ponownym użyciem lub utylizacją nośnika? Wybierz **czyszczenie (Clear), gruntowne usunięcie danych (Purge) lub zniszczenie (Destroy)** odpowiednio do technologii zapisu, poufności danych, miejsca przekazania nośnika i zasad organizacji. We wrześniu 2025 r. [druga wersja dokumentu NIST SP 800-88](https://csrc.nist.gov/pubs/sp/800/88/r2/final) zastąpiła pierwszą.

{{< section-alias "dlaczego-należy-sanityzować-nośniki-wymienne" "metody-niszczenia-według-nist-800-88-revision-1" "fizyczne-niszczenie" "clear-czyszczenie" "purge-głębokie-czyszczenie" >}}

## Czyszczenie (Clear), gruntowne usunięcie danych (Purge) i zniszczenie (Destroy)

- **Czyszczenie (Clear)** stosuje techniki logiczne we wszystkich obszarach pamięci adresowalnych dla użytkownika. Ma zapobiec odzyskaniu danych prostymi, nieinwazyjnymi sposobami przez interfejs użytkownika.
- **Gruntowne usunięcie danych (Purge)** sprawia, że odzyskanie danych jest niewykonalne przy użyciu najnowocześniejszych technik laboratoryjnych. Nośnik nadal może nadawać się do użytku. Wybierz tę metodę, gdy pozwalają na to warunki. Zależnie od urządzenia zatwierdzona technika może wykorzystywać dedykowane polecenie nadpisywania, kasowanie bloków lub kasowanie kryptograficzne. Wielokrotne nadpisywanie z poziomu systemu nadal jest czyszczeniem (Clear).
- **Zniszczenie (Destroy)** sprawia, że odzyskanie danych jest niewykonalne przy użyciu najnowocześniejszych technik laboratoryjnych, a nośnika nie można ponownie użyć do przechowywania danych. Użyj zatwierdzonego sprzętu i procedury dostosowanej do nośnika.

Wersja 2 określa zasady wyboru metody i oceny skuteczności. Techniki właściwe dla danego urządzenia znajdziesz w normie [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) lub w innym standardzie uznawanym przez organizację. Sprawdź, czy zatwierdzona procedura obejmuje dokładny model i interfejs.

## Dobierz technikę do nośnika

- **Magnetyczny dysk twardy (HDD).** Jeśli zasady dopuszczają czyszczenie (Clear), zastosuj zatwierdzone nadpisywanie we wszystkich obszarach adresowalnych dla użytkownika. Przy gruntownym usuwaniu danych (Purge) zastosuj zatwierdzoną technikę wbudowaną w urządzenie. Jej udokumentowany zakres musi obejmować obszary niedostępne dla zwykłego zapisu, takie jak przemapowane sektory. Zatwierdzone rozmagnesowanie jest jedną z opcji dla zgodnych dysków magnetycznych, jeśli nie trzeba ich ponownie używać.
- **Dysk SSD.** Równoważenie zużycia, obszar rezerwowy i przemapowane bloki ograniczają obszar, który system może nadpisać. W przypadku gruntownego usuwania danych (Purge) użyj zatwierdzonej techniki obsługiwanej przez dysk, takiej jak kasowanie bloków lub kasowanie kryptograficzne spełniające wymagania. Rozmagnesowanie nie działa na dyski SSD.
- **Pamięć USB lub karta pamięci.** Jeśli zasady dopuszczają czyszczenie (Clear), użyj zatwierdzonej techniki obejmującej cały obszar pamięci adresowalny dla użytkownika. Sprawdź, czy dany model oraz sposób jego podłączenia pozwalają zastosować zatwierdzoną technikę gruntownego usuwania danych (Purge). Jeśli zasady wymagają gruntownego usuwania danych (Purge), a żadna zatwierdzona technika nie jest zarazem dostępna i możliwa do zweryfikowania, zastosuj zatwierdzoną metodę zniszczenia nośnika.
- **Płyta optyczna.** Jeśli żadna zatwierdzona technika logiczna nie zapewnia wymaganego poziomu ochrony, na przykład na płycie jednokrotnego zapisu CD, DVD lub Blu-ray, użyj zatwierdzonej techniki niszczenia nośników optycznych.

Stosuj **kasowanie kryptograficzne** tylko wtedy, gdy wszystkie dane objęte procedurą są odpowiednio szyfrowane od początku lub od ostatniego skutecznego usunięcia danych. Procedura musi bezpiecznie usunąć wszystkie istotne kopie kluczy, również odzyskiwalne kopie zapasowe i kopie przechowywane w depozycie. Przed wyborem techniki potwierdź wiarygodność jej implementacji i zakres kluczy. Zobacz [wersję 2, sekcję 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "wnioski" >}}

## Zweryfikuj wykonanie, oceń wynik i udokumentuj postępowanie

1. **Zweryfikuj wykonanie.** Sprawdź stan ukończenia operacji, błędy, anomalie i stan techniczny urządzenia. Po zniszczeniu obejrzyj pozostałości nośnika i potwierdź, jakiego sprzętu użyto.
2. **Oceń wynik.** Ustal, czy zastosowana technika i zgromadzone dowody spełniają wymagany poziom ochrony. Jeśli wynik oceny jest negatywny, zatrzymaj urządzenie w kontrolowanym miejscu przechowywania i użyj innej zatwierdzonej techniki lub wybierz skuteczniejszą metodę.
3. **Zapisz sposób postępowania z nośnikiem.** Odnotuj identyfikator urządzenia, typ nośnika, metodę, technikę, operatora, datę, dowody weryfikacji wykonania, wynik oceny i miejsce przekazania. Zobacz [wersję 2, sekcje 4.5 i 4.6 oraz załącznik C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Przykład dotyczy dysku SSD z danymi wrażliwymi przekazywanego poza organizację. Jeśli obowiązuje gruntowne usunięcie danych (Purge), a model obsługuje zatwierdzone kasowanie bloków, zapisz wynik polecenia i oceń zakres operacji przed przekazaniem. Jeśli urządzenie zgłosi błąd i nie ma innej zatwierdzonej techniki gruntownego usuwania danych, zatrzymaj dysk do czasu zatwierdzonego zniszczenia i odnotuj postępowanie z nośnikiem.

Jeśli narzędzie oferuje starszy profil nadpisywania, przed wyborem metody sprawdź jego faktyczny zakres i status zatwierdzenia. Zobacz [historię profili nadpisywania DoD 5220.22-M](/articles/dod-5220.22-m-data-sanitization-summarized/).
