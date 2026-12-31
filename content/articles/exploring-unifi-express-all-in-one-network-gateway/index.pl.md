---
title: "Ubiquiti UniFi Express: test kompaktowej bramy i punktu dostępowego WiFi 6"
date: 2024-01-03
lastmod: 2026-12-31
toc: true
draft: false
description: "Poznaj UniFi Express, kompaktową bramę z punktem dostępowym WiFi 6 i uproszczonym zarządzaniem."
genre: ["Recenzje techniczne", "Rozwiązania sieciowe", "Konfiguracja sieci domowej", "Urządzenia WiFi 6", "Informacje o UniFi Express", "Kompaktowa brama", "Bezprzewodowe punkty dostępowe", "Produkty Ubiquiti", "Bezpieczeństwo sieci", "Sieci małych firm"]
tags: ["UniFi Express", "WiFi 6", "Brama sieciowa", "Ubiquiti", "Bezprzewodowy punkt dostępowy", "Recenzja techniczna", "Bezpieczeństwo sieci", "Sieci domowe", "Kompaktowa brama", "Mała firma", "Urządzenie wielofunkcyjne", "Sieć mesh", "Konfiguracja urządzenia", "Łączność internetowa", "Rozwiązania Ubiquiti", "Dwurdzeniowy procesor", "Zasięg WiFi", "IDS/IPS", "Opcje VPN", "Zapora uwzględniająca aplikacje", "UniFi OS", "Bezprzewodowa sieć mesh", "Rozbudowa sieci", "Obsługa VLAN", "Informacje techniczne", "Ograniczenia urządzenia", "Ubiquiti Networks", "Wydajność routingu", "Uproszczone zarządzanie siecią"]
cover: "/img/cover/UniFi_Express_Connectivity.webp"
coverAlt: "Symboliczna ilustracja UniFi Express przedstawiająca kompaktową konstrukcję i płynną łączność, podkreślająca wydajność i innowacyjność"
coverCaption: "Uprość. Połącz. Wprowadź innowacje. UniFi Express, brama do łatwej obsługi sieci."
ref: ["/articles/the-ideal-ubiquiti-unifi-networking-setup-both-simple-and-advanced", "/articles/ubiquiti-unifi-good-for-home-use", "/articles/ubiquiti-unifi-vs-tp-link-omada"]
---
**Ubiquiti UniFi Express: kompaktowa i wydajna brama do sieci domowych oraz małych firm**

Wśród szybko rozwijających się rozwiązań sieciowych UniFi Express firmy Ubiquiti wyróżnia się kompaktową, wydajną bramą i punktem dostępowym WiFi 6. Ta szczegółowa recenzja omawia specyfikację, funkcje i porównanie UniFi Express, a także jego przydatność w sieciach domowych i małych firmach.

**Przed zakupem sprawdź numer modelu.** Pierwotny [UniFi Express (UX)](https://techspecs.ui.com/unifi/cloud-gateways/ux) zarządza czterema dodatkowymi urządzeniami UniFi. Ubiquiti zapowiada krytyczne poprawki bezpieczeństwa i wybrane usprawnienia dla gałęzi UniFi Network 9.0. Jeśli potrzebujesz Network 9.1 lub nowszego, porównaj [UniFi Express 7 (UX7)](https://techspecs.ui.com/unifi/cloud-gateways/ux7). Specyfikacja podaje zarządzanie co najmniej 30 urządzeniami oraz wykrywanie włamań i zapobieganie im. Przełączniki i punkty dostępowe dodawane do kontrolera licz oddzielnie od telefonów i laptopów w sieci Wi-Fi. Pięć dodatkowych urządzeń UniFi przekracza limit pierwszego UX.

## Odkryj UniFi Express

UniFi Express upraszcza zarządzanie siecią, łącząc zaporę nowej generacji, funkcje uwzględniające aplikacje i wbudowany punkt dostępowy WiFi 6 w smukłej, kompaktowej obudowie. W tej recenzji omówiono jego możliwości i ograniczenia oraz porównano go z innymi bramami UniFi.

{{< youtube id="VbIamWqXjAk" >}}

______

## Możliwości techniczne: specyfikacja UniFi Express

{{< figure src="sos-unifi-express.webp" alt="Pierwotny model Ubiquiti UniFi Express (UX)" caption="Pierwotny model Ubiquiti UniFi Express (UX)" link="https://amzn.to/418yMvj" >}}

UniFi Express ma dwurdzeniowy procesor ARM Cortex-A53 o taktowaniu 1 GHz i 1 GB pamięci DDR3L. Ekran o przekątnej 0,9 cala wyświetla bieżące informacje i wyróżnia się wśród solidnych parametrów technicznych urządzenia. Maksymalna przepustowość wynosi 1 Gb/s, ale urządzenie ma ograniczenia: nie obsługuje funkcji Suspicious Activity i obsługuje tylko 4 urządzeń UniFi.

- **Procesor:** dwurdzeniowy ARM Cortex-A53, 1 GHz
- **Pamięć:** 1 GB DDR3L
- **Wbudowana pamięć flash:** 10 GB
- **Ekran:** 0,9 cala
- **Maksymalna przepustowość SQM:** 1 Gb/s
- **Porty WAN:** 1x Gigabit RJ45
- **Porty LAN:** 1x Gigabit RJ45
- **Zasilanie:** USB-C (5 V / 3 A)
- **Maksymalny pobór mocy:** 10 W
- **Wymiary:** 98 x 98 x 30 mm

Te dane techniczne pomagają ocenić wydajność UniFi Express w różnych scenariuszach sieciowych.

______

## Możliwości WiFi 6: wbudowany punkt dostępowy

Jedną z najważniejszych funkcji UniFi Express jest wbudowany punkt dostępowy WiFi 6. Urządzenie nie obsługuje pasma 6 GHz (WiFi 6E), ale zapewnia wysoką przepustowość w pasmach 2,4 GHz i 5 GHz. Zasięg około 140 m² (1500 ft²) zapewnia stabilne połączenie na tym obszarze.

- **Moc nadawania 2,4 GHz:** 22 dBm
- **Moc nadawania 5 GHz:** 25 dBm
- **MIMO:** 2 x 2 (DL/UL MU-MIMO)
- **Przepustowość 2,4 GHz:** 573,5 Mb/s
- **Przepustowość 5 GHz:** 2,4 Gb/s
- **Jednoczesne urządzenia klienckie:** ponad 60

UniFi Express może też działać jako punkt dostępowy mesh, co ułatwia rozbudowę sieci.

______

## UniFi Express a inne bramy: porównanie

{{< figure src="sos-unifi-express-vs-unifi-gateway-lite.webp" alt="Ubiquiti UniFi Express w porównaniu z Ubiquiti UniFi Gateway Lite" caption="Ubiquiti UniFi Express w porównaniu z Ubiquiti UniFi Gateway Lite" link="https://amzn.to/3uPFKta" >}}

Porównanie UniFi Express, UniFi Gateway Lite, UniFi Dream Router (UDR) i UniFi Dream Machine Pro (UDM Pro/SE) firmy Ubiquiti pomaga wybrać bramę odpowiednią do różnych potrzeb sieciowych.

Ceny poniżej pochodzą z wcześniejszego porównania. Przed porównaniem ofert sprawdź model i aktualną kartę produktu.

### UniFi Express

[**UniFi Express**](https://amzn.to/418yMvj) to kompaktowa, wydajna brama wielofunkcyjna i punkt dostępowy WiFi 6. Urządzenie obsługuje aplikację UniFi Network, zapewnia routing z przepustowością 1 Gb/s, ma wbudowany punkt dostępowy i kosztuje 149 USD. Nie oferuje wykrywania zagrożeń IDS ani IPS.

### UniFi Gateway Lite

[**UniFi Gateway Lite**](https://amzn.to/3uPFKta) zastępuje UniFi Security Gateway i wymaga dodatkowej konsoli do zarządzania. Brama kosztuje 129 USD i zapewnia taką samą przepustowość routingu jak UniFi Express, czyli 1 Gb/s, ale nie ma wbudowanego punktu dostępowego. Obsługuje za to wykrywanie zagrożeń IDS i IPS, co zapewnia bardziej zaawansowaną ochronę.

### UniFi Dream Router (UDR)

[**UniFi Dream Router (UDR)**](https://amzn.to/41rpBq9) jest przeznaczony do użytku domowego i łączy wiele funkcji w jednym urządzeniu. Ma dwurdzeniowy procesor ARM Cortex-A53 1 GHz, 2 GB pamięci i przepustowość routingu 1 Gb/s. Obsługuje aplikacje UniFi Network i UniFi Protect oraz wykrywanie zagrożeń IDS i IPS. Za 199 USD otrzymujesz również wbudowany punkt dostępowy, dzięki czemu UDR sprawdza się w rozbudowanej sieci domowej.

### UniFi Dream Machine Pro (UDM Pro/SE)

[**UniFi Dream Machine Pro (UDM Pro/SE)**](https://amzn.to/3uP1tS1) to rozwiązanie dla firm. Brama ma dwurdzeniowy procesor Arm Cortex-A57 1,7 GHz, 4 GB pamięci RAM i przepustowość routingu 10 Gb/s. Obsługuje UniFi Network i UniFi Protect, wykrywanie zagrożeń IDS i IPS oraz wiele portów PoE. Sprawdza się w większych sieciach. Cena wynosi od 379 do 499 USD. Urządzenie oferuje rozbudowane funkcje do złożonych instalacji.

### Wybór odpowiedniej bramy

Wybierając jedną z tych bram, określ najpierw potrzeby swojej sieci. Jeśli wystarczą prosta obsługa, kompaktowa konstrukcja i podstawowa ochrona przed zagrożeniami, UniFi Express będzie dobrym wyborem. UniFi Gateway Lite lepiej odpowiada użytkownikom, którzy potrzebują zaawansowanego wykrywania zagrożeń. UniFi Dream Router i UniFi Dream Machine Pro/SE są przeznaczone odpowiednio do domu i firmy oraz obsługują bardziej rozbudowane sieci.

______

## Konfiguracja UniFi Express: łatwy start

UniFi Express potwierdza swoją reputację urządzenia typu plug and play podczas konfiguracji. Podłącz je do internetu przez port WAN i uruchom aplikację UniFi Network w telefonie, aby rozpocząć prostą konfigurację. Wymagane jest konto Ubiquiti, które łączy urządzenie z łatwym w obsłudze interfejsem programowym.

### Pierwsza konfiguracja

1. Podłącz UniFi Express do internetu.
2. Otwórz aplikację UniFi Network w telefonie.
3. Postępuj zgodnie z instrukcjami na ekranie. Nadaj UniFi Express nazwę i skonfiguruj sieć bezprzewodową.
4. Po wyświetleniu monitu połącz się z nową siecią bezprzewodową.

Prosta konfiguracja sprawia, że UniFi Express odpowiada użytkownikom, którzy cenią wygodę bez rezygnacji z funkcji.

#### Konfiguracja UniFi Network

Ustawienia sieci najlepiej zmieniać w przeglądarkowej aplikacji UniFi Network. Zaloguj się przez adres IP bramy lub stronę [https://unifi.ui.com](https://unifi.ui.com), aby otworzyć ustawienia. Obejrzyj poniższy film, aby zobaczyć pełną konfigurację urządzeń Ubiquiti UniFi.

{{< youtube id="bWJNZvXXgf8" >}}

______

## UniFi Express jako punkt dostępowy mesh: więcej możliwości

UniFi Express działa nie tylko jako samodzielna brama, ale też jako punkt dostępowy mesh w istniejącej sieci. Możesz użyć przewodowego lub bezprzewodowego łącza uplink. Urządzenie łatwo integruje się z siecią i zapewnia elastyczność.

- **Liczba obsługiwanych urządzeń:** 4 inne urządzenia UniFi Network
- **Oba porty jako LAN:** tak, w trybie mesh
- **Zgodność z mesh:** wszystkie punkty dostępowe UniFi 2. generacji lub nowsze
- **Obsługa VLAN:** niedostępna na portach LAN/WAN
- **Brama dla CloudKey:** nie, wymagany jest UniFi Gateway Lite

Dzięki tej elastyczności UniFi Express może działać jako punkt dostępowy i rozbudowywać sieć wraz ze zmianą potrzeb.

______

## Często zadawane pytania

{{< youtube id="0A7a9_6ZgCU" >}}

1. **Ile urządzeń obsługuje UniFi Express (UX)?**
   - UniFi Express obsługuje zarządzanie 4 innymi urządzeniami UniFi Network.

2. **Czy podczas pracy w trybie mesh można używać obu portów jako LAN?**
   - Tak. Po połączeniu UniFi Express z siecią mesh oba porty mogą działać jako porty LAN.

3. **Czy UX współpracuje w trybie mesh ze standardowymi punktami dostępowymi UniFi?**
   - Tak. UX może współpracować ze wszystkimi punktami dostępowymi UniFi 2. generacji lub nowszymi.

4. **Czy porty LAN/WAN obsługują VLAN?**
   - Nie można przypisać VLAN do portu LAN ani WAN.

5. **Czy UniFi Express może działać jako brama dla CloudKey?**
   - Nie. Jeśli używasz CloudKey, UX może działać tylko jako punkt dostępowy. Potrzebujesz wtedy UniFi Gateway Lite.

______

## Podsumowanie

UniFi Express to atrakcyjna brama Cloud Gateway dla początkujących, szczególnie do prostych sieci domowych i małych biur. Ma ograniczoną liczbę obsługiwanych urządzeń i nie obsługuje IDS/IPS, ale jej kompaktowa konstrukcja i wbudowany punkt dostępowy sprawiają, że dla wielu osób jest atrakcyjnym urządzeniem wielofunkcyjnym. Gdy potrzeby sieciowe się zmienią, UniFi Express nadal może działać jako punkt dostępowy.

______

## Źródła

1. [Strona produktu Ubiquiti UniFi Express](https://store.ui.com/us/en/pro/category/all-unifi-cloud-gateways/products/ux)
2. [Strona produktu Ubiquiti UniFi Gateway Lite](https://store.ui.com/us/en/products/uxg-lite)
3. [Dokumentacja Ubiquiti](https://help.ui.com/hc/en-us)
4. [Aplikacja UniFi Network](https://apps.apple.com/us/app/unifi/id1057750338) (iOS)
5. [Aplikacja UniFi Network](https://play.google.com/store/apps/details?id=com.ubnt.easyunifi&hl=en_US&gl=US) (Android)
6. [Aktualizacje UniFi OS](https://community.ui.com/releases)
7. [Recenzja UniFi Express w LazyAdmin](https://lazyadmin.nl/home-network/unifi-express-review/#:~:text=The%20UniFi%20Express%20is%20really,takes%20a%20couple%20of%20minutes.)