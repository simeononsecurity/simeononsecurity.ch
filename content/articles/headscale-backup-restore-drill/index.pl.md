---
title: "Jak wykonać kopię zapasową Headscale i odtworzyć usługę na hoście zastępczym"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Zrób kopię Headscale z SQLite, odtwórz ją na odizolowanym hoście i sprawdź połączenia, DNS i trasy."
genre: ["Bezpieczeństwo sieci", "Samodzielny hosting"]
tags: ["Headscale", "SQLite", "odtwarzanie po awarii", "routing podsieci"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Dwie obudowy serwerowe i zabezpieczona kopia bazy danych przenoszona na serwer zastępczy."
coverCaption: ""
---

Twój serwer Headscale ulega awarii. Czy zarejestrowane urządzenia połączą się ponownie po przeniesieniu kopii SQLite na inny host? Odtwórz bazę, konfigurację i klucze serwera w jednym zestawie. Udostępnij pierwotny adres URL serwera koordynacji na odizolowanym hoście zastępczym i porównaj stan urządzeń ze stanem wyjściowym.

Podczas tego ćwiczenia z tworzenia kopii zapasowej i odtwarzania Headscale zmierzysz czas odtwarzania, zapiszesz wyniki pomyślnych kontroli i sprawdzisz powrót na pierwotny host. Użyj danych testowych i wcześniej zarejestrowanych klientów testowych, aby nie angażować produkcyjnej sieci tailnet.

## Przygotuj ćwiczenie odtwarzania

Użyj dwóch hostów z Linuksem lub maszyn wirtualnych z tą samą wersją Headscale. Zarezerwuj nazwę hosta serwera koordynacji dla środowiska testowego i uzyskaj dla niej zaufany certyfikat TLS. Jeśli chcesz zachować numeryczne identyfikatory właścicieli, ustaw na hoście zastępczym takie same identyfikatory użytkownika i grupy usługi jak na hoście źródłowym. Zapisz wersję i rodzaj instalacji. Poniższe polecenia zakładają standardowy pakiet dla Linuksa i systemd. W przypadku instalacji kontenerowej zatrzymaj kontener Headscale i wykonaj na hoście kopię zamontowanej konfiguracji oraz danych. [Wymagania instalacyjne Headscale](https://headscale.net/stable/setup/requirements/)

Umieść oba serwery, klientów, router podsieci i usługę testową w odizolowanym środowisku testowym. Umieść usługę testową w podsieci, do której klienci nie mają bezpośredniej trasy. Ogranicz dostęp do zewnętrznej infrastruktury. W razie potrzeby użyj serwera przekaźnikowego w środowisku testowym. Najpierw zarejestruj obu klientów testowych i router podsieci na hoście źródłowym. Przez całe ćwiczenie zachowaj ich lokalny stan Tailscale.

Przed zatrzymaniem hosta źródłowego zapisz **identyfikator i adres IP w sieci tailnet** każdego węzła, nazwę MagicDNS jednego z węzłów oraz jedną zatwierdzoną trasę podsieci. Potwierdź, że jeden klient dociera do nasłuchującej usługi, a dostęp drugiego jest blokowany. Z zablokowanego klienta wykonaj oddzielną dozwoloną próbę do tej samej usługi przez router, na przykład na drugim porcie. Powtórz wszystkie trzy próby po przełączeniu i po powrocie.

## Zabezpiecz bazę SQLite i tożsamość serwera

Przechowuj razem **pliki należące do tego samego zestawu kopii zapasowej**. Przed utworzeniem archiwum sprawdź ścieżki w konfiguracji działającej instalacji.

| Co uwzględnić | Co sprawdzić |
|---|---|
| SQLite i katalog danych | Skonfigurowaną ścieżkę bazy, ewentualne pliki dziennika i klucz Noise. Uwzględnij klucz wbudowanego przekaźnika, jeśli jest włączony. |
| Konfiguracja i polityka | Dołącz plik polityki, jeśli jest zapisana w pliku, oraz ewentualny plik z dodatkowymi rekordami DNS. Polityka przechowywana w bazie znajdzie się w kopii SQLite. Osobno zabezpiecz pliki wskazane w konfiguracji, które leżą poza standardowymi katalogami. |
| Zależności punktu dostępowego | Zachowaj konfigurację odwrotnego proxy, zaufane materiały TLS lub procedurę uzyskania certyfikatu oraz testowy rekord DNS. Udokumentuj nadpisania konfiguracji usługi, reguły zapory i osoby odpowiedzialne za poszczególne zależności. |

[Instrukcja tworzenia kopii zapasowej Headscale](https://headscale.net/stable/setup/upgrade/) zaleca zatrzymanie usługi i skopiowanie obu standardowych katalogów. Zatrzymaj także inne procesy zapisujące do bazy. Gdy SQLite używa dziennika zapisu z wyprzedzeniem, zatwierdzona zmiana może nadal znajdować się w pliku WAL. Jeśli WAL nadal istnieje, zachowaj go razem z odpowiadającą mu bazą danych. [Dziennik zapisu z wyprzedzeniem w SQLite](https://sqlite.org/wal.html)

Na hoście źródłowym użyj konta z uprawnieniami sudo. Polecenia utworzą prywatny katalog i zarchiwizują standardowe ścieżki. Jeśli ścieżka w kopii jest dowiązaniem symbolicznym, zabezpiecz również jego cel. Tworzenie kopii zapasowej zatrzymuje się po wystąpieniu błędu. Jeśli błąd wystąpi po zatrzymaniu Headscale, ustal przyczynę i ponownie uruchom usługę na hoście źródłowym, zanim wyznaczysz nowy termin ćwiczenia.

```bash
(
  set -e
  umask 077
  backup_dir=$(mktemp -d)
  printf '%s\n' "$backup_dir"
  sudo systemctl stop headscale
  sudo tar --numeric-owner -C / -cpf - etc/headscale var/lib/headscale \
    > "$backup_dir/headscale.tar"
  cd "$backup_dir"
  sha256sum headscale.tar > headscale.tar.sha256
  tar -tf headscale.tar
)
```

Porównaj zawartość archiwum ze spisem plików. Zapisz archiwum, sumę kontrolną i osobno zabezpieczone zależności poza hostem, w szyfrowanym magazynie z ograniczonym dostępem. Porównanie sumy kontrolnej z zaufaną kopią pozwala wykryć przypadkowe zmiany. Archiwum zawiera klucze prywatne i może zawierać dane uwierzytelniające. Na czas przełączenia pozostaw usługę Headscale na hoście źródłowym zatrzymaną i zachowaj jego pierwotny stan na potrzeby powrotu.

## Odtwórz usługę na hoście zastępczym

Zacznij mierzyć czas odtwarzania w chwili uznania hosta źródłowego za niedostępny. Wlicz pobranie archiwum i przygotowanie hosta zastępczego, jeśli następują po tej chwili. Zapisz, czy host zastępczy był już przygotowany.

1. Skopiuj zestaw kopii zapasowej do prywatnego katalogu na odizolowanym hoście zastępczym. Zainstaluj tę samą wersję Headscale. Aktualizacja Headscale może przeprowadzić migrację bazy danych, więc zmianę wersji zaplanuj w osobnym ćwiczeniu. [Kolejność aktualizacji Headscale](https://headscale.net/stable/setup/upgrade/)
2. Zatrzymaj Headscale na hoście zastępczym. Jeśli istnieją na nim początkowe katalogi `/etc/headscale` i `/var/lib/headscale`, przenieś je w inne miejsce. Odtwarzaj do pustych katalogów, aby stare pliki bazy i dziennika nie wymieszały się z odtworzonym zestawem.
3. Na hoście zastępczym wykonaj poniższe polecenia z prywatnego katalogu zawierającego kopię zapasową. Rozpakowanie rozpocznie się tylko wtedy, gdy suma kontrolna będzie poprawna.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Odtwórz zewnętrzne zależności. Sprawdź właściciela plików i uprawnienia konta usługi na hoście zastępczym, w tym prawo zapisu w katalogu SQLite. Potwierdź dostępność skonfigurowanych kluczy i polityki. [Instrukcja konfiguracji Headscale](https://headscale.net/stable/ref/configuration/) wyjaśnia, jak znaleźć ustawienia właściwe dla używanej wersji. Gdy Headscale jest zatrzymany, skopiuj odtworzony katalog bazy danych do oddzielnego miejsca z prawem zapisu i wykonaj w kopii `PRAGMA quick_check;` w programie wiersza poleceń SQLite. Oczekiwany wynik to `ok`.
5. Skieruj **testowy rekord DNS serwera koordynacji** na host zastępczy. Zachowaj ten sam adres `server_url` i nie podłączaj hosta źródłowego do punktu dostępowego. Daj zapisanym w pamięci podręcznej odpowiedziom DNS czas na wygaśnięcie w środowisku testowym.
6. Sprawdź konfigurację na hoście zastępczym i uruchom Headscale. Przerwij i ustal przyczynę, jeśli któreś z poleceń zakończy się błędem.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Sprawdź z klientów, czy nazwa serwera koordynacji kieruje do hosta zastępczego i czy certyfikat TLS jest zaufany. Następnie przejrzyj dzienniki hosta zastępczego oraz listy węzłów i tras. Kontrola integralności bazy danych i te polecenia dają wstępny obraz. Próby z klientów pokażą, czy odtworzona sieć działa.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Sprawdź ponowne połączenia, DNS, trasy i politykę

Użyj obu wcześniej zarejestrowanych klientów. W razie potrzeby uruchom ponownie ich demony Tailscale, aby wymusić nowe sesje. Nie wylogowuj klientów ani nie rejestruj ich ponownie. Zapisz, jakie czynności na klientach były potrzebne. Ruch między węzłami i obowiązująca polityka mogą nadal działać mimo awarii serwera koordynacji, ponieważ klienci przechowują stan sieci w pamięci podręcznej. Przed zaliczeniem ponownych połączeń potwierdź na hoście zastępczym nowe sesje koordynacji. [Zachowanie Tailscale podczas awarii serwera koordynacji](https://tailscale.com/docs/reference/coordination-server-down)

| Kontrola | Co zapisać |
|---|---|
| **Ponowne połączenie** | Host zastępczy pokazuje nową aktywność klientów. Porównaj identyfikatory i adresy IP węzłów z pierwotnymi wartościami. Zapisz, ilu klientów połączyło się ponownie w stosunku do ich łącznej liczby i czy ktoś musiał ponownie się zalogować. |
| **DNS** | Na kliencie z Linuksem uruchom `getent ahostsv4` z pełną nazwą MagicDNS drugiego węzła. Porównaj odpowiedź z zapisanym adresem IP węzła. Jeśli używasz rozdzielonego DNS lub dodatkowych rekordów, wykonaj po jednym zapytaniu dla każdego używanego wariantu. [DNS w Headscale](https://headscale.net/stable/ref/dns/) |
| **Trasa podsieci** | Porównaj zatwierdzone i aktywnie obsługiwane prefiksy za pomocą polecenia `headscale nodes list-routes`. Z uprawnionego klienta wyślij żądanie do aplikacji za routerem i sprawdź treść odpowiedzi. Klienci z Linuksem muszą mieć włączone przyjmowanie tras. [Trasy podsieci w Headscale](https://headscale.net/stable/ref/routes/) |
| **Polityka dostępu** | Z każdego klienta rozpocznij nowe połączenie z tą samą nasłuchującą usługą. Dozwolone żądanie powinno się powieść, a blokowane żądanie powinno zakończyć się niepowodzeniem w wybranym limicie czasu. Zanim przypiszesz niepowodzenie polityce, sprawdź trasę klienta bez dostępu i wykonaj oddzielną dozwoloną próbę. [Polityka dostępu w Headscale](https://headscale.net/stable/ref/policy/) |

Aby sprawdzić usługę, użyj testowego adresu URL za routerem, który zwraca znaną odpowiedź. Zastąp przykładowy adres i port wartościami ze swojego środowiska testowego. Uruchom polecenie z każdego klienta i zapisz wynik. Sam upływ limitu czasu nie wskazuje przyczyny.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Zatrzymaj pomiar czasu odtwarzania po zaliczeniu wszystkich wymaganych kontroli. Zapisz znacznik czasu archiwum i ostatnią znaną zmianę na hoście źródłowym. Sprawdź zmiany wprowadzone po wykonaniu kopii, zwłaszcza usunięcia węzłów, nowe rejestracje, zatwierdzenia tras, zmiany polityki i rotacje kluczy. Zastosuj konieczne poprawki przed udostępnieniem odtworzonej usługi produkcyjnej.

## Wróć na pierwotny host

Rozpocznij osobny pomiar po podjęciu decyzji o powrocie. Zatrzymaj host zastępczy i odłącz go od testowego punktu dostępowego. Skieruj rekord DNS lub ruch z proxy z powrotem na pierwotny host i uruchom tam usługę z zachowanymi danymi. Poczekaj na wygaśnięcie zapisanych w pamięci podręcznej odpowiedzi DNS dla punktu dostępowego. Potwierdź nowe sesje koordynacji na pierwotnej instancji oraz powtórz próby DNS, tras i polityki, zanim zatrzymasz pomiar.

Jeśli pierwotny host został utracony, skierowanie na niego rekordu DNS nie przywróci usługi. Użyj innego, czystego hosta z zapisanym zestawem kopii zapasowej i zgodnym oprogramowaniem. Jeśli host zastępczy przyjął zmiany po przełączeniu, uzgodnij je przed powrotem. W czasie przekazania utrzymuj tylko jeden serwer obsługujący punkt koordynacji.

## Zapisz wynik ćwiczenia

29 grudnia 2026 r. przeprowadziłem ćwiczenie z Headscale v0.29.9, SQLite i Tailscale v1.106.6. Dla instancji źródłowej i zastępczej użyłem oddzielnych sieciowych przestrzeni nazw i katalogów danych w jednej maszynie wirtualnej z Linuksem bez dostępu do Internetu. Przenoszony adres IP pozwolił zachować adres HTTP serwera koordynacji. Uruchomiłem ponownie Tailscale na zarejestrowanych węzłach, zachowując ich lokalny stan.

| Kontrola | Zaobserwowany wynik |
|---|---|
| Ponowne połączenia | W obu kierunkach ponownie połączyły się 3 z 3 węzłów. Obaj klienci i router podsieci zachowali identyfikatory węzłów i adresy IP w sieci tailnet bez ponownego logowania. |
| MagicDNS | Po odtworzeniu i po powrocie obaj klienci otrzymali pierwotny adres IP routera w sieci tailnet w odpowiedzi na zapytanie o pełną nazwę MagicDNS. |
| Trasa podsieci | Odtworzony prefiks pozostał zatwierdzony i aktywny. Uprawniony klient dotarł do aplikacji za routerem po obu przełączeniach. |
| Polityka dostępu | Po obu przełączeniach klient bez dostępu przekroczył limit czasu na porcie objętym ograniczeniem i dotarł do dozwolonego portu tej samej usługi. |
| Czas odtwarzania | **36,01 sekundy** od ogłoszenia awarii do zaliczenia wszystkich kontroli na instancji zastępczej. Weryfikacja sumy kontrolnej archiwum i kontrola integralności SQLite również zakończyły się powodzeniem. |
| Wynik powrotu | **72,12 sekundy** na powrót do pierwotnej instancji i zaliczenie tych samych kontroli. |

Czasy pochodzą z jednego pełnego przebiegu z wcześniej przygotowaną instancją zastępczą i lokalnym archiwum. Krótszy limit czasu przerwał wcześniejszy przebieg podczas kontroli ruchu TCP przez router. W środowisku testowym zapytania trafiały bezpośrednio do MagicDNS. Integracja z mechanizmem rozwiązywania nazw hosta, zmiany DNS punktu dostępowego, TLS i przekazywanie ruchu przez serwer przekaźnikowy wymagają osobnych kontroli.

Zachowaj czasy odtwarzania i powrotu wraz ze spisem zawartości kopii oraz wynikami prób. Przy kolejnym ćwiczeniu powtórz te same kontrole, by porównać czasy i zauważyć pominięte kontrole. Jeśli decydujesz, kto ma obsługiwać warstwę koordynacji, przeczytaj [porównanie Tailscale i Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
