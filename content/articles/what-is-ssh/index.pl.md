---
title: "Przewodnik po SSH: Bezpieczny dostęp zdalny, klucze i przesyłanie plików"
date: 2023-06-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Dowiedz się, do czego służy SSH, jak tworzyć klucze, weryfikować klucze hosta, przesyłać pliki oraz zarządzać ustawieniami klienta i serwera."
tags: ["SSH", "Secure Shell", "zdalny dostęp", "zdalne zarządzanie", "szyfrowanie", "uwierzytelnianie", "integralność danych", "przenośność", "przesyłanie plików", "SCP", "SFTP", "klucze SSH", "Ed25519", "konfiguracja SSH", "znane hosty", "protokół sieciowy", "zdalne wykonywanie poleceń", "OpenSSH", "uwierzytelnianie dwuskładnikowe", "kryptografia klucza publicznego", "adres IP", "nazwa domenowa", "terminal", "wiersz poleceń", "bezpieczeństwo", "administratorzy systemów", "programiści", "metody uwierzytelniania", "tunelowanie"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_securely_connecting.webp"
coverAlt: "Ilustracja przedstawia osobę bezpiecznie łączącą się z serwerem za pomocą SSH."
coverCaption: ""
---

**Czym jest SSH i jak z niego korzystać?**

**SSH** (Secure Shell) to protokół sieciowy do szyfrowanego zdalnego logowania, wykonywania poleceń, przekierowywania portów i przesyłania plików. Klient SSH łączy się z serwerem SSH przez niezaufaną sieć. Serwer potwierdza swoją tożsamość kluczem hosta, a użytkownik uwierzytelnia się hasłem, kluczem publicznym lub inną skonfigurowaną metodą.

[Podręcznik OpenBSD `ssh(1)`](https://man.openbsd.org/ssh) opisuje klienta jako narzędzie do bezpiecznej, szyfrowanej komunikacji między niezaufanymi hostami. Ten przewodnik koncentruje się na **OpenSSH**, implementacji dostępnej w wielu systemach Linux, macOS, BSD i Windows.

{{< youtube id="Atbl7D_yPug" enable="true" >}}

**Poziom:** Początkujący. **Czas:** 15 minut.

## Najważniejsze informacje

- SSH sprawdza klucz hosta serwera przed uwierzytelnieniem użytkownika.
- Klucz Ed25519 chroniony hasłem jest zalecanym punktem wyjścia dla nowych użytkowników.
- Używaj `ssh` do zdalnych poleceń, `scp` do kopiowania plików, a `sftp` do interaktywnego przesyłania.
- Przetestuj nowy klucz w osobnej sesji przed wyłączeniem uwierzytelniania hasłem.

## Zanim zaczniesz

- Zainstaluj klienta OpenSSH na lokalnym komputerze.
- Przygotuj nazwę hosta lub adres IP serwera, nazwę konta, port SSH i zatwierdzoną metodę uwierzytelniania.
- Uzyskaj odcisk klucza hosta z zaufanej konsoli, dokumentacji administratora lub innego niezależnego źródła.
- Podczas instalowania klucza publicznego lub zmieniania ustawień serwera zachowaj dostęp przez obecne logowanie hasłem albo lokalną konsolę.

Polecenia powłoki w tym przewodniku używają składni POSIX w systemach Linux, macOS, BSD lub zgodnym środowisku. Użytkownicy OpenSSH w Windows powinni dostosować ścieżki i polecenia dotyczące uprawnień do PowerShell albo WSL. Polecenia klienta uruchamiaj na lokalnym komputerze. Polecenia serwera, w tym `sshd -t`, uruchamiaj na serwerze SSH z dostępem do jego konfiguracji i kluczy hosta.

## SSH w skrócie

| Zadanie | Narzędzie | Wynik |
|---------|-----------|-------|
| **Logowanie zdalne** | `ssh` | Otwarcie powłoki lub uruchomienie polecenia na zdalnym hoście |
| **Tworzenie klucza** | `ssh-keygen` | Utworzenie klucza prywatnego i odpowiadającego mu publicznego |
| **Kopiowanie plików** | `scp` | Kopiowanie plików przez połączenie SSH |
| **Transfer interaktywny** | `sftp` | Przeglądanie i przesyłanie plików przez SFTP |
| **Ustawienia klienta** | `~/.ssh/config` | Zapisanie opcji połączenia dla każdego hosta |
| **Ustawienia serwera** | `/etc/ssh/sshd_config` | Konfiguracja demona OpenSSH |

*Zaszyfrowany kanał chroni transmisję. Nadal musisz sprawdzić cel, ograniczyć dostęp kluczy i przeanalizować każde zdalne polecenie.*

## Zalety SSH

SSH oddziela **uwierzytelnianie hosta** od **uwierzytelniania użytkownika**. Klient sprawdza klucz hosta serwera, czyli jego tożsamość kryptograficzną. Następnie serwer sprawdza hasło użytkownika, klucz publiczny lub inną dozwoloną metodę.

1. **Bezpieczeństwo**: SSH szyfruje sesję między klientem a serwerem. Szyfrowanie chroni dane logowania, polecenia i zwracane dane podczas przesyłania przez niezaufaną sieć.

2. **Uwierzytelnianie**: SSH obsługuje hasła, klucze publiczne, metody keyboard-interactive i inne metody zatwierdzone przez serwer. Przy uwierzytelnianiu kluczem publicznym klucz prywatny pozostaje na kliencie, który podczas logowania dowodzi, że użytkownik go posiada.

3. **Integralność danych**: Transport SSH chroni wiadomości przed niezauważoną modyfikacją. Poprawna szyfrowana sesja nadal wymaga prawidłowej weryfikacji klucza hosta.

4. **Przenośność**: Klienci i serwery OpenSSH są dostępne w systemach Linux, macOS, BSD i Windows. Podstawowy przepływ pracy z `ssh`, `scp` i `sftp` działa na tych platformach.

5. **Elastyczność**: SSH obsługuje zdalne polecenia, przesyłanie plików, przekierowanie portów i inne funkcje połączeń. Używaj ich tylko do zatwierdzonego celu i zaufanej lokalizacji.

| Metoda uwierzytelniania | Zaleta | Kompromis operacyjny |
|-------------------------|--------|----------------------|
| **Hasło** | Znane i łatwe do wdrożenia | Narażone na zgadywanie i ponowne użycie danych logowania |
| **Klucz publiczny** | Klucz prywatny pozostaje na kliencie | Wymaga zarządzania cyklem życia klucza i planu odzyskiwania |
| **Klucz publiczny z hasłem** | Dodatkowo chroni skopiowany plik klucza prywatnego | Wymaga podania hasła albo agenta SSH |
| **Keyboard-interactive lub uwierzytelnianie wieloskładnikowe (MFA)** | Dodaje wyzwanie kontrolowane przez serwer | Wymaga obsługi po stronie serwera i klienta |

***Klucz użytkownika chroniony hasłem to domyślny wybór do interaktywnej administracji.***

## Jak korzystać z SSH

### Generowanie kluczy SSH

Przed użyciem uwierzytelniania kluczem publicznym utwórz parę kluczy SSH. Para obejmuje **klucz publiczny** dla zdalnego konta i **klucz prywatny** dla lokalnego klienta. Umieść klucz publiczny w pliku `~/.ssh/authorized_keys` zdalnego konta. Zachowaj klucz prywatny na kliencie i chroń go hasłem.

1. Zainstaluj **OpenSSH** na lokalnym komputerze, jeśli go tam nie ma. Skorzystaj z oficjalnej dokumentacji systemu operacyjnego.

2. Otwórz terminal lub wiersz poleceń i uruchom pierwotne przykładowe polecenie RSA:

```shell

ssh-keygen -t rsa -b 4096

```

Do nowego klucza użytkownika użyj **Ed25519** w systemie z aktualną obsługą OpenSSH:

```shell
ssh-keygen -t ed25519 -C "reader@example.com"
```

Aktualny podręcznik OpenBSD wymienia Ed25519 jako domyślny typ klucza, gdy `ssh-keygen` nie otrzyma opcji `-t`. Pierwotne polecenie RSA przydaje się w starszych systemach i przy wymaganiach zgodności. Flaga `-b` określa rozmiar klucza RSA. Ed25519 ma stały rozmiar klucza.

3. Po wyświetleniu monitu podaj nazwę pliku i silne hasło. Naciśnij Enter, aby przyjąć domyślną nazwę pliku, tylko jeśli klucz będzie używany przez właściwe konto. Puste hasło nie chroni skopiowanego klucza prywatnego w spoczynku.

4. Para kluczy zostanie utworzona. Klucz publiczny ma rozszerzenie `.pub`. Klucz prywatny nie ma rozszerzenia i musi pozostać tajny.

Zainstaluj klucz publiczny przez istniejące logowanie hasłem lub lokalną sesję konsoli. W systemie z `ssh-copy-id` uruchom:

```shell
ssh-copy-id -i ~/.ssh/id_ed25519.pub username@remote_server_ip
```

W poleceniu Ed25519 użyj `~/.ssh/id_ed25519.pub`. Zachowane polecenie RSA tworzy `~/.ssh/id_rsa.pub`, więc przy instalacji klucza RSA podstaw tę ścieżkę. Jeśli nie masz `ssh-copy-id`, uruchom na kliencie przez istniejące logowanie hasłem:

```shell
cat ~/.ssh/id_ed25519.pub | ssh username@remote_server_ip 'umask 077 && mkdir -p ~/.ssh && cat >> ~/.ssh/authorized_keys'
```

Polecenie tworzy zdalny katalog `.ssh` z ograniczonymi uprawnieniami i dopisuje wiersz z kluczem publicznym. Sprawdź, czy zdalny plik `~/.ssh/authorized_keys` zawiera właściwy klucz. Plik ten wymienia klucze publiczne, które mogą się logować. Jeśli jedyną drogą dostępu jest lokalna konsola, dopisz tam ten sam wiersz klucza, a następnie ustaw tryb katalogu `~/.ssh` na `700`, a pliku `authorized_keys` na `600`.

Jeśli wybrano przykład RSA, zamień każdą późniejszą ścieżkę `id_ed25519` na `id_rsa`.

Otwórz nowy terminal i sprawdź klucz przed zmianą ustawień uwierzytelniania serwera:

```shell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -i ~/.ssh/id_ed25519 username@remote_server_ip
```

Sprawdź, czy nowa sesja otwiera właściwe konto. Zachowaj bieżącą sesję na wypadek, gdyby test się nie powiódł.

Przed instalacją lub kontrolą klucza sprawdź odcisk klucza publicznego:

```shell
ssh-keygen -l -f ~/.ssh/id_ed25519.pub
```

*Nie wklejaj klucza prywatnego do zgłoszenia, czatu, historii powłoki ani zdalnego polecenia. Po podejrzeniu ujawnienia zastąp klucz prywatny i usuń odpowiadający mu klucz publiczny ze wszystkich uprawnionych kont.*

### Łączenie się ze zdalnym serwerem

Aby połączyć się zdalnie przez SSH, wykonaj następujące kroki:

1. Uzyskaj **adres IP** albo nazwę domenową serwera.

2. Otwórz terminal lub wiersz poleceń i rozpocznij połączenie SSH:

```shell
ssh username@remote_server_ip
```

Zastąp `username` nazwą użytkownika na serwerze, a `remote_server_ip` jego rzeczywistym adresem IP lub nazwą domenową.

3. Przy pierwszym połączeniu SSH wyświetli ostrzeżenie o kluczu hosta. Przed jego zaakceptowaniem porównaj odcisk z zaufaną konsolą, dokumentacją administratora lub innym niezależnym źródłem. Klient zapisuje zaakceptowane klucze hosta w `~/.ssh/known_hosts`.

4. Po monicie podaj hasło konta albo hasło do wybranego klucza prywatnego. Wybierz nazwany klucz opcją `-i`:

```shell
ssh -i ~/.ssh/id_ed25519 username@remote_server_ip
```

5. Po pomyślnym uwierzytelnieniu SSH otworzy zdalną powłokę. Zmiana klucza hosta wymaga wyjaśnienia przed kolejnym logowaniem. Nie omijaj sprawdzania klucza hosta, aby uciszyć ostrzeżenie.

Aby przejrzeć odciski zapisane dla znanych hostów, użyj:

```shell
ssh-keygen -l -f ~/.ssh/known_hosts
```

### Przesyłanie plików przez SSH

SSH obsługuje również bezpieczne przesyłanie plików. **SCP** kopiuje pliki przez połączenie SSH. **SFTP** zapewnia interaktywną sesję transferu plików.

1. Otwórz terminal lub wiersz poleceń na lokalnym komputerze.

2. Skopiuj plik z komputera lokalnego na serwer tym poleceniem:

```shell

scp /path/to/local/file username@remote_server_ip:/path/to/remote/location

```

Zastąp `/path/to/local/file` rzeczywistą lokalną ścieżką i nazwą pliku. Zastąp również `username@remote_server_ip:/path/to/remote/location` właściwą nazwą użytkownika, serwerem i zdalną lokalizacją.

Jeśli konfiguracja klienta nie wybiera właściwego klucza, wskaż nazwany klucz prywatny opcją `-i`:

```shell
scp -i ~/.ssh/id_ed25519 /path/to/local/file username@remote_server_ip:/path/to/remote/location
```

3. Przy pierwszym połączeniu często pojawia się ostrzeżenie o autentyczności hosta. Przed kontynuowaniem sprawdź odcisk serwera.

4. Jeśli pojawi się monit, podaj hasło konta albo hasło wybranego klucza prywatnego. Plik zostanie skopiowany przez połączenie SSH.

Do interaktywnej sesji SSH File Transfer Protocol (SFTP) użyj:

```shell
sftp username@remote_server_ip
```

Od OpenSSH 9.0 `scp` domyślnie używa SFTP. Opcja `-O` wybiera starszy protokół SCP dla zgodności z serwerem lub wzorcem nazwy pliku wymagającym trybu starszego. Pozostań przy trybie domyślnym, chyba że udokumentowana potrzeba zgodności wymaga `-O`.

### Konfiguracja SSH

Pliki konfiguracyjne SSH zmieniają zachowanie klienta i serwera. Główny plik serwera to zazwyczaj `/etc/ssh/sshd_config`. Plik klienta dla użytkownika to `~/.ssh/config`.

Utwórz alias klienta, by powtarzane połączenia korzystały z tych samych sprawdzonych ustawień:

```sshconfig
Host lab-server
    HostName remote_server_ip
    User username
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Połącz się za pomocą aliasu:

```shell
ssh lab-server
```

`IdentityFile` wskazuje klucz. `IdentitiesOnly yes` ogranicza oferowane klucze do skonfigurowanych tożsamości. Chroń katalog i plik konfiguracji klienta:

```shell
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config
```

Demon OpenSSH domyślnie odczytuje klucze publiczne z `~/.ssh/authorized_keys`. Przed zastosowaniem zmian po stronie serwera sprawdź składnię konfiguracji i dostępność kluczy hosta:

```shell
sshd -t
```

Uruchom tę kontrolę na serwerze z uprawnieniami potrzebnymi do odczytu konfiguracji i kluczy hosta. Nie sprawdza ona klucza użytkownika w `authorized_keys` ani nie potwierdza, że logowanie kluczem publicznym działa. Podczas testowania nowego klucza zachowaj otwartą istniejącą sesję. Ustaw `PasswordAuthentication no` dopiero po udanym logowaniu kluczem publicznym w osobnej sesji i zapewnieniu drogi odzyskiwania dostępu.

| Obszar konfiguracji | Plik lub opcja | Pytanie kontrolne |
|---------------------|----------------|-------------------|
| **Alias klienta** | `~/.ssh/config` | Czy alias wskazuje właściwy host i użytkownika? |
| **Tożsamość klienta** | `IdentityFile` | Czy klucz należy do właściwego konta? |
| **Wybór tożsamości** | `IdentitiesOnly` | Czy klient zaoferuje tylko sprawdzony klucz? |
| **Autoryzacja serwera** | `~/.ssh/authorized_keys` | Czy każdy klucz ma właściciela i plan usunięcia? |
| **Uwierzytelnianie awaryjne hasłem** | `PasswordAuthentication` | Czy przed zmianą istnieje sprawdzona metoda odzyskania dostępu? |

## Rozwiązywanie problemów z SSH

Zacznij od efektywnej konfiguracji klienta i szczegółowego wyjścia diagnostycznego. Te kontrole ujawniają błędne aliasy, użytkowników, klucze i ścieżki plików kluczy hosta bez zmiany ustawień serwera:

```shell
ssh -G lab-server
ssh -vvv lab-server
```

Jeśli uwierzytelnianie kluczem nie działa, sprawdź po kolei:

- **Tożsamość hosta**: Porównaj wyświetlony odcisk z zaufanym zapisem.
- **Para kluczy**: Porównaj odcisk lokalnego klucza publicznego z kluczem zainstalowanym dla zdalnego konta.
- **Uprawnienia plików**: Zabezpiecz `~/.ssh`, `config`, klucze prywatne i `authorized_keys` przed innymi użytkownikami.
- **Wybór klienta**: Sprawdź `IdentityFile` i `IdentitiesOnly` w efektywnej konfiguracji.
- **Składnia serwera**: Uruchom `sshd -t` przed przeładowaniem zmienionej konfiguracji serwera.
- **Odzyskiwanie dostępu**: Zachowaj osobną sesję administracyjną, dopóki nowe logowanie nie zadziała.

W przypadku problemu z połączeniem oddziel kontrolę sieci od kontroli uwierzytelniania:

- **Rozpoznawanie nazw**: Sprawdź nazwę hosta za pomocą systemowych narzędzi DNS. Użyj adresu IP dopiero po potwierdzeniu go z zaufanego źródła.
- **Port i zapora**: Użyj skonfigurowanego portu SSH. Sprawdź, czy zapora serwera zezwala na sieć klienta.
- **Odmowa połączenia**: Sprawdź, czy demon SSH działa i nasłuchuje na oczekiwanym adresie i porcie.
- **Przekroczenie czasu połączenia**: Przed zmianą kluczy sprawdź routing, grupy zabezpieczeń, zapory hosta i dostęp przez VPN.
- **Dzienniki serwera**: Przejrzyj dzienniki demona SSH na serwerze pod kątem odrzuconej nazwy użytkownika, klucza lub polityki.
- **Uprawnienia klucza zdalnego**: Sprawdź, czy konto jest właścicielem `~/.ssh`, `authorized_keys` ma restrykcyjne uprawnienia, a katalog nadrzędny pozwala SSH odczytać tę ścieżkę.

## Podsumowanie

SSH to bezpieczny protokół zdalnego dostępu i zarządzania serwerami oraz komputerami. Szyfrowanie, weryfikacja klucza hosta, metody uwierzytelniania i narzędzia transferu plików służą administratorom, programistom i innym uprawnionym użytkownikom.

Zacznij od klucza chronionego hasłem, sprawdź odcisk serwera, używaj aliasu klienta dla każdego hosta i zachowaj sesję odzyskiwania podczas zmian serwera. Zyskasz w ten sposób powtarzalny przepływ pracy SSH, nie traktując szyfrowania jako zamiennika kontroli dostępu.

W kolejnym kroku przeczytaj [przewodnik utwardzania systemu Linux](/articles/dos-and-donts-for-hardening-linux/) dotyczący zabezpieczeń hosta. Przy powtarzalnej administracji sprawdź [Ansible dla początkujących](/articles/ansible-for-beginners/) oraz używany tam przepływ połączeń SSH.

______

## Następne kroki

- Zastąp przykładowe hosty, nazwy użytkowników i ścieżki wartościami sprawdzonymi dla twojego środowiska.
- Zapisz odciski kluczy hosta i właścicieli kluczy w dokumentacji administracyjnej.
- Przetestuj drugie logowanie administracyjne przed zmianą ustawień hasła lub zapory.
- Dodaj przegląd konfiguracji SSH do procesu utwardzania systemu i automatyzacji.

## Źródła

- [SSH w Wikipedii](https://en.wikipedia.org/wiki/Secure_Shell)
- [Dokumentacja SCP](https://man.openbsd.org/scp)
- [Dokumentacja pliku konfiguracji SSH](https://man.openbsd.org/sshd_config)
- [Podręcznik OpenSSH `ssh-keygen(1)`](https://man.openbsd.org/ssh-keygen)
- [Podręcznik OpenSSH `ssh(1)`](https://man.openbsd.org/ssh)
- [Podręcznik OpenSSH `ssh_config(5)`](https://man.openbsd.org/ssh_config)
- [Podręcznik OpenSSH `sshd(8)`](https://man.openbsd.org/sshd)
- [Informacje o wydaniach OpenSSH](https://www.openssh.org/releasenotes.html)
