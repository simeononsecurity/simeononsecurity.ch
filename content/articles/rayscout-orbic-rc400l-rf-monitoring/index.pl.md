---
title: "RayScout na Orbic RC400L: monitoring Wi-Fi i sieci komórkowej"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Zobacz, jak RayScout łączy obserwacje Wi-Fi i sieci komórkowej z Orbic RC400L z alertami EFF Rayhunter."
genre: ["Bezpieczeństwo sieci bezprzewodowych", "Prywatność", "Diagnostyka sieci"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "monitoring Wi-Fi", "bezpieczeństwo sieci komórkowej"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Ilustracja redakcyjna przedstawiająca niewielki hotspot oraz osobne wzory sygnału Wi-Fi i sieci komórkowej."
coverCaption: ""
---
RayScout zmienia Orbic RC400L w lokalny pulpit do obserwacji Wi-Fi i sieci komórkowej. Niezależny projekt w Go autorstwa AnubisDarkwatch działa obok EFF Rayhunter i pobiera wybrane alerty Rayhunter. Największą korzyścią jest kontekst. Widzisz pobliskie środowisko bezprzewodowe i ustalenia Rayhunter w jednym miejscu, a następnie otwierasz Rayhunter, by sprawdzić właściwy zapis sygnałów komórkowych. [Projekt RayScout](https://github.com/anubisdarkwatch/RayScout)

Jeśli badasz wyłącznie nadzór nad siecią komórkową, zacznij od Rayhunter. Dodaj RayScout, gdy obserwacje Wi-Fi, eksporty powiązane z lokalizacją lub opcjonalne czujniki Bluetooth pomogą odpowiedzieć na konkretne pytanie. Ten przegląd dotyczy wersji RayScout 1.0.1, opublikowanej 2 grudnia 2026 r. Opisane funkcje pochodzą z oznaczonego kodu źródłowego i dokumentacji projektu. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Co obserwuje RayScout

| Wejście | Standardowy RC400L | Czego oczekiwać |
| --- | --- | --- |
| Wi-Fi | Tak | Obserwacje punktów dostępowych 2,4 i 5 GHz oraz wskazówki o producencie na podstawie prefiksów adresów MAC. |
| Sieć komórkowa | Tak | Informacje o komórce z modemu i osobne podsumowanie alertów Rayhunter. |
| Bluetooth Low Energy | Dodaj czujnik | Udokumentowany moduł XIAO ESP32-S3 przesyła obserwacje Bluetooth do huba. |
| GPS | Dodaj źródło lokalizacji | Telefon lub zgodny moduł dostarcza pozycję do rejestrowania danych geograficznych. |
| LoRa | Dodaj zgodny sprzęt | Opcjonalny przekaźnik Wio-SX1262 wysyła alerty przez radio. |

RayScout korzysta z narzędzi hotspotu do skanowania Wi-Fi i cyklicznie odpytuje modem o informacje o komórce. Skanowanie Wi-Fi może wysyłać zwykły ruch sondujący. Przekaźnik LoRa nadaje, gdy używasz go do alertów. RC400L to hotspot LTE. Obsługa nowszych pól komórkowych przez RayScout nie dodaje Orbic modemu 5G. [Dokumentacja RayScout dla wydania](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Instrukcja Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Dlaczego warto zachować Rayhunter

**Rayhunter analizuje własną sygnalizację komórkową hotspotu** pod kątem wzorców powiązanych z symulatorami stacji bazowych. **RayScout podsumowuje wybrane ustalenia Rayhunter** i zestawia je z własnymi obserwacjami. Otwórz oryginalny zapis w Rayhunter, gdy potrzebujesz nazwy heurystyki, czasu zdarzenia lub przechwycenia. Zmiana stacji w RayScout i ostrzeżenie Rayhunter to różne dowody. Żadne z nich nie wskazuje operatora pobliskiego nadajnika. [Wprowadzenie EFF do Rayhunter](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [Ustalenia EFF z wczesnych wdrożeń](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Załóżmy, że po dodaniu węzła mesh twój własny punkt dostępowy pojawia się pod drugim adresem radiowym. RayScout pozwala porównać obserwacje. Zanim uznasz nowy wpis za nieoczekiwany, sprawdź listę interfejsów radiowych routera. Jeśli Rayhunter zgłosi zdarzenie komórkowe w tym samym czasie, zbadaj i zapisz je osobno. Sam wspólny czas nie uzasadnia łączenia tych zdarzeń.

## Odczyt pulpitu i obsługa eksportów

W prywatnej sieci Wi-Fi Orbic otwórz **`http://192.168.1.1:8090`** dla RayScout i **`http://192.168.1.1:8080`** dla Rayhunter. Oba interfejsy używają HTTP. Traktuj sieć Wi-Fi hotspotu jako granicę dostępu i nie udostępniaj interfejsów w sieciach współdzielonych ani publicznych. Serwer RayScout udostępnia ustawienia i eksporty, a także obserwacje. [Dokumentacja pulpitu RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Przewodnik po interfejsie Rayhunter](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout eksportuje dane do formatów **WiGLE CSV, GeoJSON i KML** oraz opcjonalnie wysyła je do usług zewnętrznych. Zacznij od lokalnego eksportu. Przed udostępnieniem sprawdź współrzędne i identyfikatory radiowe. Zapis zebrany przy własnym sprzęcie może zawierać pobliskie sieci lub wiązać obserwacje z domem albo trasą podróży. [Dokumentacja RayScout dla wydania](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

W przypadku pracy **wyłącznie lokalnej** nie ustawiaj danych do wysyłania i zablokuj dostęp do internetu przed otwarciem **Live Map & Radar (mapa na żywo i radar)**. Karta domyślnie pokazuje Street Map (mapę uliczną) i pobiera zewnętrzne kafelki mapy, gdy dostępna jest lokalizacja. Widok radaru RSSI działa offline. [Kod źródłowy mapy i radaru RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Wybierz następny krok

Zacznij od [instrukcji instalacji RayScout](/articles/install-rayscout-orbic-rc400l/), aby uruchomić symulowany pulpit lub dodać hub do skonfigurowanego RC400L. Zobacz [laboratorium prywatności Orbic z trzema pulpitami](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/), które opisuje rolę DagShell i kolejność sprawdzania usług. [Porównanie urządzeń Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) omawia sprzęt. [Analiza bezpieczeństwa Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) dotyczy przeglądu zapisów.

**Informacja o sklepie.** Jeśli chcesz kupić przygotowane urządzenie Orbic, sprawdź [ofertę STS Collective z wyborem oprogramowania](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Szukaj RayScout w ofertach z opcją DagShell i przed zakupem potwierdź wybrane oprogramowanie. Użyj kodu **SIMEONONSECURITY**, aby uzyskać do 20% zniżki na kwalifikujące się produkty.
