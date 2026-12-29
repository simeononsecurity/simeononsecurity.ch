---
title: "Budowanie wydajnych i bezpiecznych kontenerów Docker: Przewodnik dla początkujących"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Zbuduj i przetestuj kontener nginx z Dockerem. Opublikuj port lokalny, sprawdź odpowiedź HTTP i usuń zasoby testowe."
tags: ["docker", "pojemniki", "konteneryzacja", "devops", "wdrożenie", "przenośność", "efektywność", "bezpieczeństwo", "najlepsze praktyki", "Dockerfile", "obrazy bazowe", "zmienne środowiskowe", "montowanie woluminów", "użytkownik root", "aktualne obrazy", "rozwój oprogramowania", "obrazy kontenerów", "Docker Hub", "orkiestracja kontenerów", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Animowany obraz 3D bezpiecznego, dobrze zorganizowanego kontenera z umieszczonym na nim logo Docker, w otoczeniu różnych narzędzi i urządzeń związanych z inżynierią oprogramowania i DevOps."
coverCaption: ""
---

**Jak zbudować kontenery Docker**.

Docker to potężne narzędzie, które można wykorzystać do tworzenia przenośnych i łatwo wdrażanych aplikacji. W tym przewodniku omówimy podstawowe kroki tworzenia i budowania kontenerów Docker. Omówimy również kilka najlepszych praktyk i wskazówek, aby zapewnić, że kontenery Docker są wydajne, bezpieczne i łatwe w użyciu.

## Zrozumieć Dockera

Zanim zaczniemy budować kontenery Docker, ważne jest, aby zrozumieć, czym jest Docker i jak działa.

Obrazy Docker zawierają kod oraz zależności dla zgodnego systemu i architektury procesora. Kontener działa na podstawie obrazu. Kontenery Linux współdzielą jądro Linux. Przed uruchomieniem sprawdź montowania i uprawnienia.

Kontenery są lekkie i łatwe do wdrożenia, co czyni je popularnym wyborem do budowania i wdrażania aplikacji. Dzięki Dockerowi można tworzyć, zarządzać i uruchamiać kontenery za pomocą prostego interfejsu wiersza poleceń.

## Budowanie obrazu Dockera

Oto podstawowe kroki tworzenia obrazu Dockera:

1. **Utwórz plik Dockerfile**.
2. **Zbuduj obraz**.
3. **Uruchomić kontener**

Użyj lokalnego Docker Engine 28 lub nowszego albo aktualnego Docker Desktop w trybie kontenerów Linux. W Windows użyj terminala WSL z integracją Docker. Potrzebujesz internetu, Bash lub Zsh i curl.

### Krok 1: Utworzenie pliku Dockerfile

Sprawdź, czy Docker pokazuje klienta i serwer. Utwórz pusty katalog lub wybierz inną nazwę, jeśli katalog już istnieje. Zapisz stronę jako `index.html` i przepis budowania jako `Dockerfile` w tym katalogu.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="pl">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>Test nginx działa.</p>
</html>
```

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

Rozbijmy ten plik Dockerfile:

- `FROM ubuntu:24.04`.
- `RUN` aktualizuje listę pakietów i instaluje serwer WWW nginx.
- `COPY index.html /var/www/html/` kopiuje plik index.html do katalogu głównego kontenera.
- `EXPOSE 80`. Ta instrukcja dokumentuje port 80 kontenera. Nie publikuje portu na hoście. Zobacz [dokumentację Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- `CMD ["nginx", "-g", "daemon off;"]` uruchamia serwer nginx i uruchamia go na pierwszym planie.

### Krok 2: Zbudowanie obrazu

Zbuduj obraz w katalogu z oboma plikami. Kropka wskazuje bieżący katalog, `-t` nadaje nazwę obrazowi, a `--pull` sprawdza aktualny obraz bazowy.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### Krok 3: Uruchom, sprawdź i posprzątaj

Uruchom kontener i wyślij żądanie HTTP. `--pull=never` wymaga lokalnego obrazu. Oczekuj odpowiedzi HTTP 200 i zapisanej strony. Przy domyślnej konfiguracji sieci port jest publikowany na adresie zwrotnym IPv4. Informacje o starszych wersjach zawiera [dokumentacja publikowania portów Dockera](https://docs.docker.com/engine/network/port-publishing/).

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

Jeśli port 8080 jest zajęty, wybierz wolny port hosta i zmień adres URL. Jeśli strona się nie wczytuje, sprawdź `docker logs sos-nginx-lab`. Po próbie zatrzymaj i usuń kontener oraz obraz testowy.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## Najlepsze praktyki

Teraz, gdy już wiesz, jak budować kontenery Docker, przejdźmy do kilku najlepszych praktyk, aby upewnić się, że twoje kontenery Docker są wydajne, bezpieczne i łatwe w użyciu.

### Używaj małych obrazów bazowych

Aby kontenery Docker były małe i szybkie do wdrożenia, najlepiej jest używać małych obrazów bazowych, które zawierają tylko zależności, których potrzebuje Twoja aplikacja. Na przykład, zamiast używać pełnego systemu operacyjnego, takiego jak Ubuntu lub CentOS, można użyć mniejszego obrazu, takiego jak Alpine Linux lub BusyBox.

### Minimalizuj warstwy

Odśwież indeks i zainstaluj pakiet w jednej instrukcji RUN, aby nie użyć przestarzałego indeksu z pamięci podręcznej.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
vs
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### Użycie zmiennych środowiskowych

Użyj zmiennych środowiskowych do ustawień, które nie są tajne, na przykład portu aplikacji. Trzy fragmenty Node.js zakładają plik blokady wersji Yarn Classic i skrypt startowy.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# Ustaw katalog roboczy
WORKDIR /app

# Skopiuj package.json i yarn.lock do kontenera
COPY package.json yarn.lock ./

# Zainstaluj zależności
RUN yarn install --frozen-lockfile

# Skopiuj kod aplikacji do kontenera
COPY . .

# Udostępnij port aplikacji
ENV PORT=3000
EXPOSE 3000

# Uruchom aplikację
CMD ["yarn", "start"]
```

### Montowanie woluminów

Mocowania wolumenów są sposobem na dzielenie danych pomiędzy systemem hosta a kontenerem Docker. Ułatwia to zarządzanie danymi i zmniejsza rozmiar kontenera Docker. Na przykład, możesz użyć montowania woluminu do współdzielenia pliku bazy danych między systemem hosta a kontenerem.

Ex:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# Ustaw katalog roboczy
WORKDIR /app

# Skopiuj pliki package.json i yarn.lock do kontenera
COPY package.json yarn.lock ./

# Zainstaluj zależności
RUN yarn install --frozen-lockfile

# Skopiuj pozostały kod aplikacji do kontenera
COPY . .

# Udostępnij port aplikacji
ENV PORT=3000
EXPOSE 3000

# Uruchom aplikację
CMD ["yarn", "start"]

# Zamontuj wolumin na dane aplikacji
VOLUME ["/app/data"]
```

### Unikaj uruchamiania jako root

Jeśli obraz nie ma odpowiedniego użytkownika bez uprawnień root, utwórz go i wybierz przez USER. Próba nginx używa ustawień pakietu. Poza próbą uruchamiaj aplikacje bez uprawnień root.

```Dockerfile
FROM node:22-bookworm

# Utwórz użytkownika do uruchamiania kontenera
RUN useradd --user-group --create-home --shell /bin/false app

# Zmień katalog roboczy na katalog domowy użytkownika aplikacji
WORKDIR /home/app

# Zainstaluj zależności jako użytkownik aplikacji
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# Skopiuj kod jako użytkownik aplikacji
COPY --chown=app:app . .

# Udostępnij port
ENV PORT=3000
EXPOSE 3000

# Uruchom aplikację jako użytkownik aplikacji
CMD ["yarn", "start"]
```

### Aktualizuj obrazy

Przebuduj obraz z utrzymywanej bazy i aktualnych indeksów. Przetestuj nowy obraz i zastąp stary kontener. Aktualizacja bazy nie zmienia działającego kontenera. Osobno sprawdź zależności aplikacji.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Materiały do dalszej nauki
### Dokumentacja Docker
[Docker](https://www.docker.com/) to platforma open-source do budowania, wysyłania i uruchamiania aplikacji w kontenerach. Strona internetowa z dokumentacją Dockera zawiera szczegółowe informacje o tym, jak zainstalować, skonfigurować i używać Dockera w różnych systemach operacyjnych i przypadkach użycia. Strona zawiera również informacje na temat interfejsów API Dockera, poleceń Docker CLI oraz wskazówki dotyczące rozwiązywania problemów.

Niektóre przydatne sekcje dokumentacji Dockera obejmują:

- [Pierwsze kroki z Dockerem](https://docs.docker.com/get-started/)
- [Dokumentacja Docker CLI](https://docs.docker.com/engine/reference/commandline/cli/)
- [Dokumentacja API Docker](https://docs.docker.com/engine/api/v1.41/)
- [Dokumentacja Docker Compose](https://docs.docker.com/compose/compose-file/)
- [Dokumentacja Dockerfile](https://docs.docker.com/engine/reference/builder/)

Dokumentacja Dockera jest doskonałym źródłem wiedzy na temat używania Dockera i rozwiązywania wszelkich problemów, które możesz napotkać.

### Docker Hub
[Docker Hub](https://hub.docker.com/) to oparte na chmurze repozytorium, które umożliwia przechowywanie, udostępnianie i zarządzanie obrazami Dockera. Docker Hub obejmuje publiczne i prywatne repozytoria, a także zautomatyzowane kompilacje i przepływy pracy. Możesz użyć Docker Hub do przechowywania własnych obrazów Docker, jak również do znalezienia wstępnie zbudowanych obrazów dla popularnych aplikacji i narzędzi.

Niektóre przydatne funkcje Docker Hub obejmują:

- [Wyszukaj obrazy Dockera](https://hub.docker.com/search?type=image)
- [Przechowywanie obrazów Dockera w repozytoriach i zarządzanie nimi](https://hub.docker.com/repositories)
- Automatyczne kompilacje w Docker Hub są przestarzałe i zostaną wycofane 1 kwietnia 2027 r. Obsługiwany sposób kompilacji opisuje [przewodnik migracji](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/).

Docker Hub to podstawowe narzędzie do pracy z Dockerem, które może zaoszczędzić wiele czasu i wysiłku, jeśli chodzi o zarządzanie i udostępnianie obrazów Docker.


## Wnioski.

Docker to potężne narzędzie, które może pomóc uczynić Twoje aplikacje bardziej przenośnymi, wydajnymi i łatwymi do wdrożenia. Stosując się do tych najlepszych praktyk i wskazówek, można tworzyć kontenery Dockera, które są bezpieczne, łatwe w użyciu i szybkie do wdrożenia. Niezależnie od tego, czy budujesz nową aplikację, czy migrujesz istniejącą do Dockera, te kroki pomogą Ci rozpocząć tworzenie kontenerów Dockera.

