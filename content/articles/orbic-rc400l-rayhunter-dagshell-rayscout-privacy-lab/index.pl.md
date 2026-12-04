---
title: "Laboratorium prywatności Orbic RC400L z Rayhunter, DagShell i RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Skonfiguruj laboratorium prywatności Orbic RC400L i przetestuj lokalne pulpity Rayhunter, DagShell oraz RayScout."
genre: ["Bezpieczeństwo sieci bezprzewodowych", "Prywatność", "Diagnostyka sieci"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "laboratorium prywatności"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Ilustracja redakcyjna przedstawiająca kompaktowy hotspot pośrodku trzech odrębnych paneli pulpitu."
coverCaption: ""
---

Orbic RC400L łączy trzy funkcje w kieszonkowym hotspocie LTE. **EFF Rayhunter** wykrywa nietypową sygnalizację komórkową. **DagShell** pokazuje interfejsy, trasy i stan połączenia hotspotu. **RayScout** dodaje obserwacje sieci Wi-Fi i obsługującej stacji bazowej oraz podsumowuje alerty Rayhunter. Na prywatnym stanowisku testów penetracyjnych te trzy widoki pomagają dokumentować własny sprzęt i ustalić, która warstwa wygenerowała wynik.

Zacznij od przygotowanego urządzenia albo istniejącego, autoryzowanego dostępu. Sprawdzaj jedną usługę naraz i zapisuj, co działa po ponownym uruchomieniu. Opiekun RayScout opisuje równoczesne działanie z Rayhunterem oraz opcjonalnym DagShell. Opisana konfiguracja trzech narzędzi została sprawdzona z dokumentacją i kodem źródłowym projektów. Wydajność i stabilność na jednym urządzeniu wymagają jeszcze testu sprzętowego. [Dokumentacja RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Trzy narzędzia i trzy lokalne pulpity

Połącz się z prywatną siecią Wi-Fi Orbic i wpisz pełny adres wraz ze schematem oraz portem. Poniższe adresy zakładają domyślną bramę hotspotu i domyślny port nasłuchiwania każdej usługi.

| Narzędzie | Pulpit | Zastosowanie |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Rozpocznij lub sprawdź zapis komórkowy, przejrzyj heurystyki i pobierz przechwycenie. |
| DagShell | `https://192.168.1.1:8443/` | Sprawdź czas działania, interfejsy hotspotu, trasy i aktywne połączenia. |
| RayScout | `http://192.168.1.1:8090` | Zobacz obserwacje Wi-Fi i stacji bazowej, stan Rayhunter oraz wyeksportuj lokalną sesję. |

Rayhunter i RayScout udostępniają pulpity przez HTTP. DagShell używa HTTPS z lokalnym certyfikatem. Ostrzeżenie przeglądarki oznacza, że przeglądarka nie potwierdziła zaufania do certyfikatu. Zanim zaufasz pulpitowi, sprawdź certyfikat lub urząd certyfikacji podpisujący w dokumentacji aprowizacji. Interfejsy administracyjne trzymaj w prywatnym łączu zarządzającym. [Dokumentacja interfejsu WWW EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Dostęp do pulpitu DagShell](https://github.com/dagnazty/DagShell#accessing) · [Dostęp do pulpitu RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Uruchamiaj po jednej usłudze

1. **Zacznij od Rayhunter.** Sprawdź, czy etykieta sprzętu wskazuje RC400L. Włóż zgodną kartę SIM do monitorowania sieci komórkowej. EFF informuje, że Rayhunter nie wymaga płatnego planu usług. Zwykłe korzystanie z internetu przez hotspot podlega osobnym wymaganiom operatora. Otwórz Rayhunter i sprawdź, czy zapis ma wiarygodny znacznik czasu. Zapisz niewielkie przechwycenie bazowe. [FAQ EFF Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Pomoc Verizon dotycząca Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Sprawdź DagShell na przygotowanym lub już zarządzanym urządzeniu.** Otwórz pulpit HTTPS, sprawdź czas działania i porównaj widoki IP oraz routingu ze znaną konfiguracją stanowiska. Sprawdź notatki aprowizacji dotyczące zainstalowanej kompilacji i certyfikatu. Ogranicz ćwiczenie do diagnostyki tylko do odczytu. [Dokumentacja projektu DagShell](https://dagnazty.github.io/DagShell/) · [Przewodnik DagShell i Rayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#uzupełniające-się-możliwości)
3. **Dodaj RayScout przez istniejący autoryzowany dostęp administracyjny USB.** Skorzystaj z [instrukcji instalacji RayScout](/articles/install-rayscout-orbic-rc400l/) dla koncentratora ARMv7 i pulpitu dostępnego wyłącznie przez USB. Ta konfiguracja otwiera się pod `http://127.0.0.1:8090` na podłączonym komputerze. Standardowa usługa RayScout powiązana z Wi-Fi używa adresu z tabeli. Przeczytaj [opis RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) przed dodaniem czujnika Bluetooth lub źródła GPS.
4. **Uruchom ponownie i powtórz kontrole.** Sprawdź standardową stronę administracyjną, zapis Rayhunter i stan DagShell. Uruchom RayScout ręcznie, jeśli użyto instrukcji USB. Dostępny pulpit potwierdza odpowiedź usługi WWW. Nowszy znacznik czasu zapisu, zaktualizowany stan sieci i świeże obserwacje sprawdzają trzy ścieżki danych.

**Ustal zakres instalacji.** Udokumentowane przepływy projektów korzystają z uprzywilejowanych ścieżek dostępu do Orbic. Wstępnie skonfigurowane urządzenie z Rayhunterem i DagShell daje punkt odniesienia dla dwóch pierwszych pulpitów. Procedura USB RayScout zakłada istniejący administracyjny dostęp USB. Jeśli urządzenie go nie ma, zacznij od symulowanego demo.

## Sprawdź usługi przy niewielkim obciążeniu

Użyj własnego punktu dostępowego i znanego układu sieci. W RayScout poszukaj świeżej obserwacji tego punktu. W DagShell sprawdź trasę i stan hotspotu. W Rayhunter zanotuj czas aktywnego zapisu i nazwane ostrzeżenia heurystyczne. Porównaj wyniki ze znaną konfiguracją i nie zmieniaj ustawień w trakcie testu.

**Różne porty nie izolują modułów radiowych.** RayScout odpytuje interfejsy AT modemu i odczytuje Rayhunter przez jego lokalny interfejs HTTP. Niektóre interfejsy modemu pokrywają się z DagShell. Jeśli wyniki zatrzymują się lub stają się niespójne, wyłącz dodatkowe odpytywanie modemu i ponownie sprawdź sam Rayhunter. Porównuj wyniki po każdej zmianie i zapisuj wersje oraz objawy. [Kolektor komórkowy RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [Konfiguracja urządzenia DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

Jeśli wszystkie trzy pulpity przestaną działać, otwórz standardową stronę administracyjną Orbic pod `http://192.168.1.1` i sprawdź Wi-Fi oraz bramę. Jeśli nie działa tylko jeden, zweryfikuj schemat i port, a następnie sprawdź, czy usługa działa. [Instrukcje standardowego panelu Verizon](https://www.verizon.com/support/knowledge-base-232789/)

Skorzystaj z [FAQ zgodności urządzeń Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#pytania-o-urządzenia-i-zgodność), aby zidentyfikować hotspot, z [przewodnika rozwiązywania problemów Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) w razie błędów zapisu oraz z [analizy bezpieczeństwa Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) do interpretacji wyników. Alert jest sygnałem do zbadania. Brak alertu nie wyklucza nadzoru. [Ustalenia EFF z wczesnych wdrożeń](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Zamów przygotowaną konfigurację bazową, jeśli jej potrzebujesz

STS Collective oferuje trzy odpowiednie opcje zamówienia Orbic. Wybierz RayScout, gdy dostępna jest opcja DagShell, a przed zamówieniem sprawdź wybór firmware, etykietę sprzętu i dołączone akcesoria. Użyj kodu **SIMEONONSECURITY**, aby uzyskać do 20% rabatu na kwalifikujące się produkty.

- [Orbic RC400L przygotowany z Rayhunterem i DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic z wyborem stanu i firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L z otwartym opakowaniem i opcjami firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Zbuduj konfigurację bazową wokół pierwszego pytania, na które chcesz odpowiedzieć. Użyj Rayhuntera do sygnalizacji komórkowej, DagShell do konfiguracji hotspotu, a RayScout do obserwacji pobliskich sieci bezprzewodowych. Przechowuj zapisy i dane lokalizacyjne lokalnie do czasu sprawdzenia ich zawartości.
