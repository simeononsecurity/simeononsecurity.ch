---
title: "Zasady grupy nie są stosowane? Znajdź przyczynę za pomocą GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Użyj GPResult, by znaleźć brakujące linki GPO, odmowy filtrowania zabezpieczeń i ustawienia nadpisane przez inne GPO."
genre: ["Administracja systemem Windows", "Rozwiązywanie problemów systemowych"]
tags: ["Zasady grupy", "GPResult", "Active Directory", "Pierwszeństwo GPO"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Ilustracja lupy nad nachodzącymi na siebie arkuszami raportu obok stacji roboczej"
coverCaption: ""
---

Ustawiasz zasadę komputera w Active Directory, ale stacja robocza nadal używa starego ustawienia. Dlaczego zasady grupy nie są stosowane? Uruchom GPResult na komputerze z problemem i sprawdź kolejno trzy rzeczy. **Czy obiekt GPO znajduje się w zakresie? Czy komputer przeszedł filtrowanie zabezpieczeń? Który obiekt GPO rozstrzyga o wartości ustawienia?**

Po zakończeniu ćwiczenia będziesz mieć sześć raportów HTML i zapis diagnostyczny łączący każdą zmianę z jej wynikiem. Aby przypomnieć sobie zasady łączenia i dziedziczenia, przeczytaj [omówienie obiektów zasad grupy](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Przygotuj jedną testową jednostkę organizacyjną i zapisz raporty

Użyj nieprodukcyjnej domeny Active Directory, jednej jednostki organizacyjnej (OU) o nazwie `GPResult-Lab` i jednej stacji roboczej z systemem Windows 11 Pro lub Enterprise x64 o nazwie `LAB-PC01`, dołączonej do domeny. Umieść **konto komputera** bezpośrednio w testowej jednostce organizacyjnej. Użyj konta z uprawnieniami do zarządzania testowymi obiektami GPO i ich linkami oraz zapewnij sobie lokalne uprawnienia administratora na kliencie.

W konsoli zarządzania zasadami grupy (GPMC) utwórz dwa obiekty GPO bez linków o nazwach `LAB-GP-Target` i `LAB-GP-Override`. W obu edytuj ustawienie **Konfiguracja komputera > Zasady > Szablony administracyjne > System > Wyświetlaj bardzo szczegółowe komunikaty o stanie**. Dla obiektu docelowego wybierz **Włączone**, a dla obiektu zastępującego wybierz **Wyłączone**. W obu pozostaw włączoną konfigurację komputera i domyślne filtrowanie zabezpieczeń. Nie dodawaj filtru WMI. Przed rozpoczęciem sprawdź dziedziczenie zasad grupy w testowej jednostce organizacyjnej, aby wykryć konkurujące obiekty GPO. Microsoft opisuje [ustawienie szczegółowych komunikatów o stanie](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Uruchom poniższe polecenia na `LAB-PC01` w **Wierszu polecenia** z uprawnieniami administratora. Przy każdym uruchomieniu użyj nowego folderu lokalnego. Przed zapisaniem raportu poczekaj na pomyślne przetworzenie zasad komputera. Wykonuj polecenia pojedynczo. Przerwij, jeśli nie uda się przygotować folderu lub odświeżyć zasad.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Otwórz plik HTML i sprawdź nazwę komputera, czas ostatniego przetworzenia zasad oraz kontroler domeny. W wynikach komputera wyszukaj nazwę obiektu GPO, a następnie ustawienie zasad i jego **Zwycięski obiekt GPO**. GPResult odczytuje ostatnio przetworzony wynikowy zestaw zasad (RSoP). GPUpdate żąda ponownego cyklu przetwarzania. Zobacz dokumentację poleceń [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) i [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate) firmy Microsoft.

## Porównaj trzy pary raportów sprzed zmiany i po niej

Poniżej znajdziesz **przykładowe fragmenty raportów** z oczekiwanymi wynikami. Wygeneruj własne pliki HTML w systemie Windows i w zapisie diagnostycznym użyj dokładnych komunikatów ze swoich raportów.

### 1. Obiekt GPO znajduje się poza zakresem

Gdy żaden z obiektów GPO nie ma linku, plik `01-scope-before.html` nie powinien zawierać obiektu `LAB-GP-Target` ani na liście zastosowanych, ani na liście odrzuconych obiektów. W GPMC potwierdź brak linku do docelowego obiektu w `GPResult-Lab`, we właściwych jednostkach nadrzędnych i we właściwej lokacji. Połącz docelowy obiekt GPO z testową jednostką organizacyjną. Pozostaw obiekt zastępujący bez linku.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Raport | Oczekiwany fragment |
|--------|------------------|
| **Przed** | Brak obiektu `LAB-GP-Target` |
| **Po** | Zastosowano obiekt `LAB-GP-Target`. Obiekt docelowy ma pierwszeństwo i ustawia wartość **Włączone**. |

### 2. Filtrowanie zabezpieczeń blokuje zastosowanie obiektu GPO

Zachowaj link docelowego obiektu GPO. W jego uprawnieniach **Delegowanie > Zaawansowane** pozostaw uprawnienie **Odczyt** dla grupy **Użytkownicy uwierzytelnieni** i wyczyść pole **Zezwalaj** przy uprawnieniu **Stosowanie zasad grupy**. Pozostaw pole Odmów niezaznaczone i sprawdź, czy komputer testowy nie ma uprawnienia do stosowania zasad grupy z innego źródła. Odśwież zasady i zapisz raport sprzed zmiany.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

W docelowym obiekcie GPO, w sekcji **Zakres > Filtrowanie zabezpieczeń**, dodaj `LAB-PC01` jako obiekt komputera. Sprawdź, czy komputer ma teraz uprawnienia **Odczyt** i **Stosowanie zasad grupy**. Odśwież zasady i zapisz raport po zmianie. Jeśli komputer nie jest widoczny, wybierz **Typy obiektów > Komputery** w oknie wyboru.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Raport | Oczekiwany fragment |
|--------|------------------|
| **Przed** | Filtrowanie zabezpieczeń zablokowało zastosowanie obiektu `LAB-GP-Target`. |
| **Po** | Zastosowano obiekt `LAB-GP-Target`. Obiekt docelowy ma pierwszeństwo i ustawia wartość **Włączone**. |

### 3. Inny obiekt GPO ma pierwszeństwo dla ustawienia

Zachowaj działające uprawnienia docelowego obiektu. Połącz `LAB-GP-Override` z tą samą jednostką organizacyjną i ustaw link na **pozycji 1 w kolejności linków**. W obrębie jednej jednostki organizacyjnej pierwszeństwo ma zwykle link z najniższym numerem. Zobacz [reguły przetwarzania zasad grupy](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) firmy Microsoft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

Na karcie **Połączone obiekty zasad grupy** jednostki organizacyjnej przenieś `LAB-GP-Target` na pozycję 1 w kolejności linków. Pozostaw oba linki włączone. Odśwież zasady i zapisz raport po zmianie.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Raport | Oczekiwany fragment |
|--------|------------------|
| **Przed** | Zastosowano oba obiekty GPO. Obiekt zastępujący ma pierwszeństwo i ustawia wartość **Wyłączone**. |
| **Po** | Zastosowano oba obiekty GPO. Obiekt docelowy ma pierwszeństwo i ustawia wartość **Włączone**. |

## Zapisz wyniki diagnostyki i przywróć stan laboratorium

Użyj uzupełnionego przykładu jako szablonu. Dołącz każdą parę raportów do zgłoszenia lub do zatwierdzonego repozytorium materiału dowodowego. Uwzględnij **czas przetwarzania zasad i kontroler domeny z każdego raportu**. Ogranicz dostęp do plików HTML, ponieważ identyfikują komputery, konta, grupy i ustawienia zasad.

| Pole zapisu | Przykład z laboratorium |
|--------------|-------------|
| **Cel** | `LAB-PC01`, zakres komputera, jednostka organizacyjna `GPResult-Lab` |
| **Oczekiwane ustawienie** | Wyświetlaj bardzo szczegółowe komunikaty o stanie, **Włączone** |
| **Zakres** | `01-scope-before.html` / `01-scope-after.html`. Dodano link do jednostki organizacyjnej. Obiekt docelowy stał się widoczny i został zastosowany. |
| **Zabezpieczenia** | `02-security-before.html` / `02-security-after.html`. Przyznano komputerowi testowemu uprawnienia Odczyt i Stosowanie zasad grupy. Odmowa zniknęła. |
| **Pierwszeństwo** | `03-precedence-before.html` / `03-precedence-after.html`. Przeniesiono link obiektu docelowego na pozycję 1. Pierwszeństwo uzyskał obiekt docelowy zamiast zastępującego. |

Skopiuj te pola do zgłoszenia dla każdego pliku HTML.

```text
Plik raportu:
Czas zapisania i strefa czasowa:
Czas ostatniego przetworzenia zasad komputera:
Kontroler domeny:
Stan GPO lub przyczyna odmowy:
Zwycięski GPO i wartość ustawienia:
```

Jeśli raport nadal zawiera stare dane lub odświeżenie się nie powiedzie, użyj ścieżki **Podgląd zdarzeń > Dzienniki aplikacji i usług > Microsoft > Windows > GroupPolicy > Operacyjne**. Odszukaj nieudany cykl według **ActivityID**, a następnie sprawdź zapisany błąd i ustal, który kontroler domeny przetwarzał zasady. Po edycji sprawdź, czy replikacja domeny udostępniła klientowi nowy stan obiektu GPO i linku, zanim wprowadzisz kolejne zmiany. Jeśli problem dotyczy zasad użytkownika, zbierz wyniki dla tego użytkownika, uruchamiając `gpresult /scope user /h user.html` w jego sesji. Microsoft opisuje korelację zdarzeń w [przewodniku rozwiązywania problemów z zasadami grupy](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance).

Na koniec usuń tylko dwa linki utworzone na potrzeby ćwiczenia, odśwież zasady komputera i zapisz raport po sprzątaniu. Sprawdź, czy oba testowe obiekty GPO zniknęły z raportu, i porównaj ustawienie ze stanem początkowym. Zachowaj dla każdej decyzji parę raportów sprzed zmiany i po niej, aby kolejny administrator wiedział, co się zmieniło i dlaczego.
