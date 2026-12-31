---
title: "Nadpisywanie DoD 5220.22-M i obecne metody oczyszczania nośników"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Co oznaczał profil DoD 5220.22-M i jak wybrać oraz zweryfikować aktualną metodę oczyszczania nośników."
tags: ["DoD 5220.22-M", "Oczyszczanie nośników", "NISPOM", "NIST SP 800-88", "Nadpisywanie danych", "Bezpieczeństwo danych"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Dysk twardy z symbolem bezpiecznego usuwania danych"
coverCaption: ""
---

Program do kasowania dysków oferuje profil **DoD 5220.22-M**. Czy warto go użyć przed przekazaniem wycofanego dysku? Ta nazwa oznacza dawny profil nadpisywania. Dobierz technikę do urządzenia, wrażliwości danych, dalszego przeznaczenia nośnika i obowiązujących wymagań. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) przedstawia aktualne zasady oczyszczania nośników.

{{< section-alias "czym-jest-specyfikacja-dod-522022-m" "dlaczego-specyfikacja-dod-522022-m-jest-ważna" >}}

## Co oznaczała historyczna nazwa

DoD 5220.22-M był **podręcznikiem operacyjnym amerykańskiego krajowego programu bezpieczeństwa przemysłowego (NISPOM)**. Dawna tabela kasowania i oczyszczania określała kolejność nadpisywania dla objętych nią dysków magnetycznych. Polegała ona na zapisaniu znaku, jego dopełnienia i losowego znaku, po czym weryfikowano wynik. Tabela zabraniała oczyszczania w ten sposób nośników z informacjami o klauzuli „ściśle tajne”. Zobacz [historyczną tabelę NISPOM, technika d](https://allegrosupport.com/products/d522022m.pdf).

Departament Obrony USA usunął z podręcznika specyfikacje nadpisywania w 2006 r. Obecne [przepisy NISPOM, część 117 tytułu 32 CFR](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) regulują ochronę informacji niejawnych w krajowym programie bezpieczeństwa przemysłowego. W przypadku nośników objętych przepisami przestrzegaj wymagań umowy i wytycznych właściwego organu bezpieczeństwa. Zobacz § 117.15(g), § 117.18 i [NIST, wydanie zmienione 2, punkt 3.1.1, przypis 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "wdrażanie-specyfikacji-dod-522022-m" "jak-stosuje-się-specyfikację-dod-522022-m" "przykłady-oprogramowania-do-sanitacji-danych-zgodnego-z-dod-522022-m" >}}

## Wybierz aktualną metodę i narzędzie

- **Magnetyczny dysk twardy (HDD).** Zatwierdzone nadpisanie całej przestrzeni adresowalnej przez użytkownika spełnia wymagania metody Clear (kasowanie), jeśli polityka dopuszcza ten poziom. Gdy polityka wymaga Purge (gruntowne oczyszczenie), wybierz zatwierdzoną technikę obejmującą wymagane obszary urządzenia.
- **SSD, pamięć flash USB lub karta pamięci.** Zwykłe cykle nadpisywania nie docierają do obszarów, których system nadrzędny nie może adresować. Jeśli wymagana jest metoda Purge, użyj zatwierdzonej techniki obsługiwanej przez urządzenie. Jeśli zatwierdzona technika Purge jest niedostępna lub nie można jej zweryfikować, zastosuj zatwierdzone niszczenie.
- **Dowody z narzędzia.** Sprawdź dokładny model i interfejs, obszary objęte operacją, zgłoszone błędy i rejestry tworzone przez narzędzie. Sam profil producenta lub liczba cykli nie dowodzą zgodności ani skuteczności oczyszczania.

[Przewodnik po oczyszczaniu nośników na podstawie wydania zmienionego 2 NIST](/articles/nist-800-88-ways-of-sanitizing-removable-media/) wyjaśnia, jak wybrać między Clear (kasowanie), Purge (gruntowne oczyszczenie) i Destroy (zniszczenie). Omawia również warunki kasowania kryptograficznego oraz normy dla urządzeń przywołane w wydaniu zmienionym 2.

{{< section-alias "zgodność-ze-specyfikacją-dod-522022-m" "podsumowanie" >}}

## Sprawdź wynik przed przekazaniem nośnika

Sprawdź stan zakończenia i błędy albo, w przypadku niszczenia, obejrzyj pozostałości. Oceń wynik w odniesieniu do polityki i danych objętych operacją. Zapisz urządzenie, metodę, technikę i narzędzie, wykonawcę, datę, dowody weryfikacji, decyzję o przyjęciu wyniku i dalsze przeznaczenie nośnika. Urządzenia, których nie udało się oczyścić, pozostaw pod kontrolą do czasu wyboru innej zatwierdzonej techniki lub przekazania sprawy na wyższy szczebel. Zobacz [NIST, wydanie zmienione 2, punkty 4.5–4.6 i załącznik C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Jeśli na przykład polityka wymaga metody Purge przed wyniesieniem pamięci flash USB poza organizację, raport o powodzeniu trzech zwykłych cykli zapisu z systemu nadrzędnego nie spełnia tego wymagania. W razie braku zatwierdzonej techniki Purge dla urządzenia udokumentuj odrzucenie wyniku i zastosuj zatwierdzone niszczenie przed zwolnieniem nośnika spod kontroli.
