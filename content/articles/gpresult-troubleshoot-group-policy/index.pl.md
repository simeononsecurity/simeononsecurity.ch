---
title: "GPResult: Diagnostyka brakujących zasad grupy w Windows"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Znajdź w GPResult brakujące lub odrzucone obiekty GPO i ustal, który obiekt określa obowiązujące ustawienie."
genre: ["Administracja systemem Windows", "Active Directory"]
tags: ["GPResult", "Zasady grupy", "Rozwiązywanie problemów"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Zazębiające się koła zębate na ciemnym tle."
coverCaption: ""
---

Dlaczego ustawienie systemu Windows nie objęło wybranego użytkownika lub komputera? **GPResult** pokazuje **wynikowy zestaw zasad (RSoP)** dla określonego konta lub urządzenia. Raport HTML pozwala ustalić, czy brakuje obiektu zasad grupy (GPO), czy system odmówił jego zastosowania, czy też zastosował go, ale inne GPO ma pierwszeństwo dla tego ustawienia.

- **Gdzie uruchomić polecenie.** Użyj wiersza polecenia na urządzeniu z Windows 11 lub Windows Server, którego dotyczy problem. Urządzenie musi należeć do domeny Active Directory.
- **Czego potrzebujesz.** Ustal, którego obiektu GPO i którego ustawienia oczekujesz. Zasady użytkownika sprawdź w sesji użytkownika, którego dotyczy problem, a zasady komputera w wierszu polecenia z podwyższonymi uprawnieniami.
- **Czas i stopień trudności.** Zebranie i odczytanie pierwszego raportu zajmuje około 5 do 10 minut. Odczyt raportu nie wymaga zmiany zasad domeny.

## Wygeneruj raport na komputerze, którego dotyczy problem

Pierwsze polecenie sprawdza zasady użytkownika. Uruchom je w sesji użytkownika, którego dotyczy problem. Drugie polecenie sprawdza zasady komputera. Uruchom je na tym samym urządzeniu w wierszu polecenia z podwyższonymi uprawnieniami.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Otwórz plik z folderu tymczasowego konta, które uruchomiło polecenie. Jeśli plik już istnieje, wybierz nową nazwę, aby zachować wcześniejszy raport. Przed porównaniem wyników sprawdź w raporcie nazwę użytkownika lub komputera oraz czas przetwarzania zasad. Aby uzyskać podsumowanie tekstowe w tym samym zakresie, użyj polecenia `gpresult /scope user /r` lub `gpresult /scope computer /r`. [Dokumentacja polecenia GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) opisuje opcje raportowania i szczegóły dotyczące poszczególnych platform.

W systemie Windows ARM64 użyj `"%SystemRoot%\SysWOW64\gpresult.exe"` zamiast `gpresult` z tymi samymi argumentami. Jeśli [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) odrzuci `/h`, użyj podsumowania `/r` i sprawdź dziennik zdarzeń według instrukcji poniżej.

## Odczytaj wynik i wybierz, co sprawdzić

| Co pokazuje raport | Co sprawdzić w następnej kolejności |
| --- | --- |
| Obiekt GPO widnieje wśród zasad odrzuconych lub odfiltrowanych | Przeczytaj uzasadnienie. Sprawdź filtr zabezpieczeń, filtr WMI lub to, czy odpowiednia sekcja obiektu GPO jest wyłączona. |
| Obiektu GPO nie ma na żadnej z dwóch list | Sprawdź jednostkę OU konta, włączone łącza, dziedziczenie i zdarzenia przetwarzania zasad grupy. |
| System zastosował obiekt GPO, ale ustawienie jest inne | Znajdź ustawienie w raporcie i sprawdź, z którego obiektu GPO pochodzi. Porównaj pierwszeństwo w Konsoli zarządzania zasadami grupy (GPMC). |

**Przykład.** Ana loguje się na `PC-01` i oczekuje, że `Pilot-User` usunie polecenie Uruchom z menu Start. Raport dla użytkownika wskazuje, że filtr zabezpieczeń odrzucił `Pilot-User`. Sprawdź członkostwo w odpowiedniej grupie pilotażowej oraz uprawnienia **Odczyt** i **Zastosuj zasady grupy** dla tego obiektu GPO w GPMC. Po wprowadzeniu zatwierdzonej poprawki wyloguj się, zaloguj ponownie i wygeneruj nowy raport. Sprawdź, czy system stosuje obiekt GPO i czy obiekt określa oczekiwane ustawienie. Ten przykład ilustruje wyniki, których należy szukać w raporcie.

W przypadku zasad użytkownika sprawdź także, czy [konto komputera ma uprawnienia odczytu](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) potrzebne do pobrania GPO.

## Gdy GPResult nie wyjaśnia przyczyny problemu

Na komputerze, którego dotyczy problem, otwórz w Podglądzie zdarzeń dziennik zasad grupy **Operacyjny**. Użyj identyfikatora **ActivityID**, aby powiązać zdarzenia z ostatnią nieudaną próbą przetwarzania zasad. Aby prześledzić zdarzenia, postępuj zgodnie z [instrukcją Microsoft dotyczącą rozwiązywania problemów z zasadami grupy](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance). Udostępniaj raporty wyłącznie w obrębie organizacji. Raporty mogą zawierać nazwy kont, nazwy urządzeń i ustawienia zasad.

Jeśli raport wskazuje niewłaściwe konto lub łącze, przed zmianą zakresu sprawdź, [jak system Windows stosuje obiekty GPO do użytkowników i komputerów](/articles/what-are-gpos-group-policy-objects/).
