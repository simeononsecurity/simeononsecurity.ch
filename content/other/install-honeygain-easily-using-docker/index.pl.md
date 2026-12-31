---
title: "Jak uruchomić Honeygain w Dockerze"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Uruchom Honeygain w Dockerze. Sprawdź limity urządzeń, potwierdź rejestrację i zakończ udostępnianie."
tags: ["Honeygain", "Docker", "udostępnianie internetu", "domowy adres IP", "przepustowość"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "Ilustracja osoby podłączającej router internetowy do stosu pieniędzy."
coverCaption: ""
---

Honeygain udostępnia Twoje łącze internetowe swoim klientom i nalicza środki na Twoim koncie za kwalifikujący się ruch. Zarobki zależą od popytu w Twoim regionie. Użyj oficjalnego obrazu Dockera, aby uruchomić jeden kontener, sprawdzić rejestrację urządzenia i zakończyć udostępnianie w dowolnej chwili. [Dlaczego zarobki w Honeygain się zmieniają](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "zainstaluj-honey-gain-zarabiaj-pasywnie-dzieląc-się-swoim-internetem" "alternatywne-instrukcje-dla-raspberry-pi" >}}

## Obsługiwane platformy i limity urządzeń

Oficjalny obraz Honeygain działa jako kontener linuksowy. Tag `latest` obejmuje `linux/amd64`, `linux/386`, `linux/arm64` i `linux/arm/v7`. Sprawdź architekturę hosta Dockera przed pobraniem obrazu. W Windows lub macOS użyj Docker Desktop z kontenerami linuksowymi. Na Raspberry Pi sprawdź zarówno model płytki, jak i architekturę zainstalowanego systemu operacyjnego. [Oficjalny obraz](https://hub.docker.com/r/honeygain/honeygain) · [Opublikowane tagi obrazu](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain dopuszcza **jedno aktywnie udostępniające urządzenie na publiczny adres IP** i **do 10 urządzeń udostępniających jednocześnie na konto**. Kontenery i aplikacje na tym samym łączu podlegają temu samemu limitowi. Uruchamiaj Honeygain tylko na łączu, które masz prawo udostępniać. [Limity urządzeń Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "utwórz-konto-honey-gain" >}}

## Utwórz konto Honeygain

W razie potrzeby utwórz konto. Kontener wymaga adresu e-mail konta i hasła do Honeygain. Jeżeli rejestracja odbyła się przez Google lub Facebooka, najpierw ustaw hasło, korzystając z procedury resetowania hasła Honeygain. [Zarejestruj się przez nasz link polecający](https://r.honeygain.me/HONEY9149D) · [Instrukcja resetowania hasła Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Zainstaluj Dockera

Zainstaluj Docker Engine w Linuksie lub Docker Desktop w obsługiwanym systemie Windows albo macOS. Pobierz obraz i przeczytaj warunki użytkowania przed ich zaakceptowaniem. [Instrukcja instalacji Dockera](https://docs.docker.com/get-started/get-docker/) · [Konfiguracja Honeygain w Dockerze](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "zainstaluj-kontener-docker" "samouczek-wideo" >}}

## Uruchom kontener

Jeśli akceptujesz warunki, uruchom poniższy blok w Bashu. Zastąp `ACCOUNT_EMAIL` swoim adresem e-mail, a `DEVICE_NAME` nazwą unikalną wśród urządzeń na Twoim koncie. Wpisz hasło Honeygain, gdy powłoka o nie poprosi. Wpisywane znaki pozostaną ukryte. Kontener działa w tle bez automatycznych restartów.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

Dzięki ukrytemu monitowi wpisywane polecenie nie zawiera hasła wprost. Docker mimo to zapisuje argumenty aplikacji w konfiguracji kontenera. Każdy, kto ma uprawnienia do sprawdzania konfiguracji tego kontenera w Dockerze, ma dostęp do tych argumentów. Używaj osobnego hasła do Honeygain i zaufanego hosta Dockera. Nie umieszczaj danych logowania ani niezanonimizowanych wyników inspekcji w skryptach, zrzutach ekranu ani zgłoszeniach do pomocy technicznej. [Dokumentacja inspekcji kontenerów Dockera](https://docs.docker.com/engine/cli/formatting/)

## Potwierdź rejestrację urządzenia

```bash
docker ps --filter 'name=^/honeygain$'
```

Sprawdź, czy stan to `Up` (uruchomiony). Zaloguj się do panelu Honeygain i znajdź na liście urządzeń nazwę podaną jako `DEVICE_NAME`. Sam działający kontener Dockera nie potwierdza rejestracji. Jeśli urządzenia nie ma na liście, sprawdź lokalnie logi kontenera pod kątem błędów logowania lub sieci. Jeśli Honeygain zgłasza `Network overused` (sieć jest już używana), zatrzymaj inne urządzenie Honeygain udostępniające połączenie przez ten sam publiczny adres IP i spróbuj ponownie. [Panel Honeygain](https://dashboard.honeygain.com/) · [Pomoc przy błędzie zajętej sieci](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "wnioski" >}}

## Zakończ udostępnianie

Zatrzymaj kontener i powtórz powyższe sprawdzenie stanu. Na liście uruchomionych kontenerów nie powinno być wiersza Honeygain.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

Jeśli ta konfiguracja nie jest Ci już potrzebna, usuń zatrzymany kontener wraz z jego zapisaną konfiguracją. Honeygain usuwa nieaktywne urządzenia z panelu po 14 dniach. [Zarządzanie Honeygain w Dockerze](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [Zasady usuwania urządzeń](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[Jak zabezpieczyć aplikacje do udostępniania internetu](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
