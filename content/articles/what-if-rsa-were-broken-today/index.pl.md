---
title: "Co by się stało, gdyby RSA zostało złamane dzisiaj?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Sprawdź, co ujawniłoby praktyczne złamanie RSA, które sesje TLS zachowałyby poufność oraz jak odzyskać kontrolę nad certyfikatami, tokenami i systemami podpisu."
genre: ["Kryptografia", "Reagowanie na incydenty"]
tags: ["RSA", "przejęcie klucza kryptograficznego", "TLS", "utajnianie z wyprzedzeniem", "PKI", "podpisywanie kodu", "elastyczność kryptograficzna"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Pęknięty element ceramiczny na ciemnej płytce drukowanej z niebieskimi i bursztynowymi ścieżkami."
coverCaption: ""
---

Gdyby ktoś zademonstrował niezawodny i niedrogi sposób odzyskiwania kluczy prywatnych RSA ze zwykłych kluczy publicznych, natychmiast trzeba byłoby zająć się dwiema sprawami. **Zarejestrowane dane chronione transportem klucza RSA mogłyby stać się czytelne. Systemy ufające podpisom RSA mogłyby akceptować sfałszowane tożsamości, tokeny lub aktualizacje.** Wcześniejsze sesje TLS korzystające z efemerycznego Diffiego-Hellmana zachowałyby poufność wobec samego odzyskania klucza RSA, o ile wymiana pozostałaby bezpieczna, a sekrety sesji nie zostałyby ujawnione. [RFC 10015, przestarzały transport klucza TLS](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

To hipotetyczny incydent. W ocenie z 3 grudnia 2026 r. niemiecki BSI nie stwierdził bezpośredniego, powszechnego zagrożenia dla standardowo wdrażanej kryptografii, biorąc pod uwagę dostępne informacje. Opisana reakcja zakłada niezależnie zweryfikowaną metodę odzyskiwania kluczy prywatnych RSA przy koszcie istotnym dla dotkniętych systemów. Przeczytaj [przewodnik migracji do kryptografii postkwantowej](/articles/post-quantum-cryptography-rsa-migration/), aby dowiedzieć się, jak komputer kwantowy mógłby doprowadzić do takiej sytuacji. [Ocena niemieckiego BSI z grudnia 2026 r.](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## Co oznaczałoby złamanie RSA?

Najpierw trzeba ustalić, **które klucze i operacje obejmuje wynik**. Klucz publiczny RSA zawiera moduł. Rozłożenie poprawnie wygenerowanego modułu na czynniki przy praktycznym koszcie pozwoliłoby odtworzyć możliwości klucza prywatnego. Dotyczyłoby to szyfrowania RSA i podpisów RSA dla objętych rozmiarem kluczy. Błąd biblioteki w obsłudze jednego trybu szyfrowania miałby węższy zakres. Wyciek jednego klucza prywatnego wskazuje na systemy współdzielące ten klucz oraz zaufanie, które on deleguje. [RFC 8017, szyfrowanie i podpisy RSA](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 część 1, przejęcie klucza](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Zgłoszony wynik | Co ustalić przed podjęciem działań | Pierwsza reakcja |
|---|---|---|
| Ujawnienie jednego klucza prywatnego | Gdzie ten sam klucz i związane z nim zaufanie są ponownie wykorzystywane | Wymień klucz i usuń dotknięte nim zaufanie |
| Błąd biblioteki lub dopełniania | Które wersje, operacje i konfiguracje naraża błąd | Zainstaluj poprawkę, wyłącz dotknięty tryb i oceń ujawnienie klucza |
| Praktyczne odzyskiwanie kluczy prywatnych RSA | Które rozmiary kluczy i typowe rozkłady kluczy są narażone oraz jaki jest koszt dla każdego klucza | Zaplanuj usunięcie dotkniętych zależności RSA z produktów |

Godzina na odzyskanie klucza nadal ma znaczenie w przypadku urzędu certyfikacji, wystawcy tokenów lub podmiotu podpisującego aktualizacje. Jeden zaufany klucz może obejmować tysiące systemów. Taki sam koszt ma inny wpływ na niezależnie wygenerowane klucze rozproszone między niepowiązanymi usługami. Zanim potraktujesz jedną demonstrację jako miarę masowego narażenia, zapytaj o **zasoby potrzebne na jeden klucz, odsetek niepowodzeń i dowody niezależnego odtworzenia wyniku**. Zmiana dopełniania lub funkcji skrótu nie naprawi przejętego klucza prywatnego RSA. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Wytyczne NIST dotyczące zarządzania kluczami](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Jaki wcześniejszy ruch sieciowy stałby się czytelny?

### Transport klucza RSA w starszym TLS

W starszym TLS z wymianą klucza `TLS_RSA_*` klient szyfruje sekret premaster publicznym kluczem RSA serwera. Jeśli ktoś zarejestrował pełne uzgadnianie połączenia i zaszyfrowany ruch, późniejsze odzyskanie klucza prywatnego RSA ujawniłoby materiał użyty do wyprowadzenia kluczy ruchu. Szyfrem danych mógł być AES-256. Słabość wynikałaby ze sposobu uzyskania klucza AES przez sesję. **Dzisiejsza wymiana certyfikatu serwera nie ochroni wcześniejszych zapisów.** RFC 10015 wycofuje transport klucza RSA w TLS 1.2 i DTLS 1.2. [RFC 10015, transport klucza RSA](https://www.rfc-editor.org/rfc/rfc10015.html)

### Efemeryczny Diffie-Hellman z uwierzytelnianiem RSA

W połączeniu TLS 1.2 `ECDHE_RSA` efemeryczny Diffie-Hellman na krzywych eliptycznych ustanawia wspólny sekret, a RSA uwierzytelnia wymianę. TLS 1.3 obsługuje też podpisy RSA do uwierzytelniania, natomiast pełne uzgadnianie z użyciem kluczy publicznych wykorzystuje osobną wymianę klucza. Samo odzyskanie klucza podpisującego RSA nie pozwoliłoby odczytać z zapisu efemerycznego sekretu. **Przyszłe połączenia są narażone na podszywanie się, jeśli klienci nadal ufają przejętemu uwierzytelnieniu.** Atakujący potrzebowałby też sposobu przedstawienia się tym klientom jako właściwy punkt końcowy. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, uwierzytelnianie i utajnianie z wyprzedzeniem](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Dwie ścieżki TLS. Transport klucza RSA ujawnia zapisany ruch po odzyskaniu klucza serwera. Efemeryczny Diffie-Hellman chroni wcześniejszy ruch przed samym odzyskaniem RSA, ale przyszłe sesje uwierzytelniane przez RSA są narażone na podszywanie się." caption="Porównaj ustanawianie klucza i uwierzytelnianie dla każdego zarejestrowanego połączenia." >}}

To rozróżnienie dotyczy **złamania wyłącznie RSA**. System kwantowy zdolny do uruchomienia algorytmu Shora na odpowiednią skalę zagroziłby też logarytmom dyskretnym stosowanym w tradycyjnym Diffiem-Hellmanie i krzywych eliptycznych. Wznowione sesje i dane wczesne oceń osobno od pełnych uzgodnień, ponieważ ich właściwości ustanawiania klucza są inne. Sesja korzystająca z hybrydowego ustanawiania klucza ML-KEM ma inną zależność dotyczącą poufności, ale łańcuch certyfikatów i podpisy uzgadniania nadal wymagają osobnej oceny. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, wznowienie i dane wczesne](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, hybrydowe grupy TLS](https://www.rfc-editor.org/rfc/rfc10024.html)

### Zaszyfrowana poczta, kopie zapasowe i eksporty

Przechowywane dane podlegają podobnemu podziałowi. Zaszyfrowane archiwum często zawiera szyfrogram AES oraz kopię klucza danych opakowaną dla każdego odbiorcy. **Odzyskanie klucza RSA odbiorcy zagroziłoby każdej dostępnej starszej kopii opakowanej tym kluczem.** Sprawdź zapis koperty lub zarządzania kluczami, aby ustalić użyty algorytm opakowania. S/MIME i CMS obsługują różne mechanizmy, więc sam format pliku nie dowodzi narażenia. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM w CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Jeśli osoba trzecia ma już stare opakowane klucze i szyfrogram, ponowne opakowanie własnej kopii nie pozbawi jej możliwości odszyfrowania. W przypadku kontrolowanych przez Ciebie danych zastosuj nowe klucze danych z obsługiwanym mechanizmem opakowania i zaszyfruj dane ponownie, jeśli istniejące klucze mogły zostać ujawnione. Zastosuj wymagania przechowywania do archiwów, niezmiennych kopii zapasowych i zachowanych dowodów incydentu. [NIST SP 800-57 część 1, odzyskiwanie i przejęcie klucza](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Które tożsamości przestałyby być wiarygodne?

### Witryny i urzędy certyfikacji

Zacznij od **pełnej ścieżki certyfikacji**. Klucz końcowy RSA uwierzytelnia konkretną witrynę lub zestaw nazw. Przejęty klucz CA ma szerszy wpływ, ponieważ klienci ufają certyfikatom wydanym z uprawnienia CA, z uwzględnieniem ograniczeń nazw i polityk. Certyfikat końcowy z publicznym kluczem krzywej eliptycznej może nadal zależeć od pośredniego CA RSA albo kotwicy zaufania. Sprawdź każdy klucz wystawcy i podpis uzgadniania akceptowany przez klienta. [RFC 5280, walidacja ścieżki certyfikatu](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, uwierzytelnianie certyfikatu](https://www.rfc-editor.org/rfc/rfc9846.html)

Pojedynczy przejęty klucz końcowy zwykle wymaga ponownego wygenerowania klucza, unieważnienia certyfikatu i wystawienia nowego. **Złamanie całego algorytmu wymagałoby też skoordynowanych zmian w tym, co akceptują klienci i magazyny zaufania.** Nowy certyfikat wykorzystujący dotknięte RSA odtworzyłby zależność. Jeśli przejęty urząd CA nadal jest zaufany, sama wymiana prawidłowego certyfikatu witryny nie powstrzyma klientów przed zaakceptowaniem innego ważnego certyfikatu wydanego przez ten urząd. Skoordynuj działania dotyczące CA i magazynów zaufania, sprawdź ścieżkę wymiany na rzeczywistych klientach i uwzględnij systemy z przypiętymi kluczami. [Wymagania bazowe TLS CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Klient ufa głównemu i pośredniemu certyfikatowi RSA. Certyfikat pośredni podpisuje końcowy certyfikat ECDSA, więc połączenie nadal zależy od RSA na poziomie wystawcy." caption="Algorytm klucza publicznego w certyfikacie końcowym to jedna zależność. Sprawdź też klucze wystawców i kotwicę zaufania." >}}

### Tokeny API i dostęp administratora

API akceptujące `RS256` ufa podpisom RSA na zestawach deklaracji tokena. Jeśli udałoby się odzyskać klucz prywatny wystawcy, podrobiony token mógłby przejść weryfikację podpisu w usługach nadal ufających odpowiedniemu kluczowi publicznemu. **Krótki czas życia ogranicza ważność skradzionego tokena.** Odzyskany klucz nadal pozwala tworzyć podpisy nowych tokenów, dopóki usługi go akceptują. Sprawdź każdą usługę akceptującą wystawcę, w razie potrzeby przestań akceptować dotknięty klucz i algorytm podpisujący oraz sprawdź klucze buforowane przez bramy API i aplikacje. [RFC 7518, algorytmy JOSE](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, dobre praktyki JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH również oddziela uwierzytelnianie hosta i użytkownika od transportowej wymiany klucza. `rsa-sha2-256` i `rsa-sha2-512` używają kluczy RSA z silniejszymi funkcjami skrótu niż stary schemat podpisu `ssh-rsa`. Odzyskanie klucza RSA zagroziłoby także tym podpisom. Zanim uznasz środowisko za bezpieczne, sprawdź zaufane klucze hostów serwerów, klucze użytkowników i urzędy certyfikacji SSH. Zapewnij klientom zweryfikowany sposób poznania zastępczych kluczy hostów. [RFC 8332, podpisy RSA w SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, wymiana klucza SSH](https://www.rfc-editor.org/rfc/rfc9142.html)

### Oprogramowanie, oprogramowanie sprzętowe i długotrwałe podpisy

Aktualizacje oprogramowania zależą od kluczy rozpoznawanych przez klientów. Jeśli urządzenie ufa dotkniętemu głównemu kluczowi podpisującemu RSA, nowy podmiot podpisujący na serwerze kompilacji zmieni kolejne wydanie, ale nie zmieni polityki weryfikacji urządzenia. Zaplanuj, **jak zainstalowane weryfikatory otrzymają nową kotwicę zaufania i odrzucą stare podpisy**, zanim oprzesz się na zamienniku. Jeśli przejęto każdy dopuszczony klucz zmiany zaufania, odzyskanie może wymagać niezależnego kanału dystrybucji lub provisioningu. [Specyfikacja The Update Framework, klucze główne i odzyskiwanie](https://theupdateframework.github.io/specification/latest/)

W przypadku starszego wydania zachowaj sprawdzone artefakty, skróty, podpisane metadane i niezależne zapisy. Znacznik czasu pomaga tylko wtedy, gdy jego własny łańcuch zaufania i dowody czasu są wiarygodne. Sprawdź źródło znacznika i politykę walidacji historycznych podpisów. [RFC 3161, protokół znaczników czasu](https://www.rfc-editor.org/rfc/rfc3161.html) · [Wytyczne NIST dotyczące zarządzania kluczami](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Co powinni najpierw zrobić reagujący na incydent?

### 1. Potwierdź zakres i zachowaj dowody

Traktuj pierwsze zgłoszenie jako trop incydentu. Ustal dotkniętą operację, zakres rozmiarów kluczy, wymagane zasoby, demonstrację i niezależną ocenę. Oddziel informacje potwierdzone przez organizację od nierozstrzygniętych kwestii. Zachowaj **metadane uzgadniania, łańcuchy certyfikatów, identyfikatory kluczy podpisujących, wersje magazynów zaufania, sprawdzone artefakty i istotne dzienniki**. Ogranicz dostęp do dowodów zgodnie z polityką obsługi incydentów. Dowody historyczne pomagają ocenić utratę poufności, a aktualne konfiguracje — ryzyko podszywania się. [NIST SP 800-61 Rev. 3, reagowanie na incydenty](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Ustal kolejność według narażenia zaufania i poufności

| Zależność | Zbierane dowody | Pierwsze działanie ograniczające |
|---|---|---|
| Urząd CA lub podpisujący RSA | Zaufana ścieżka, weryfikatory i delegowane klucze | Skoordynuj unieważnienie lub wycofanie zaufania i ustanów zweryfikowany zamiennik |
| Podpisujący tokeny RSA | Identyfikatory kluczy wystawcy i weryfikatora, akceptowane algorytmy, dystrybucja kluczy | Przestań akceptować dotknięty klucz i przywróć zweryfikowaną ścieżkę podpisu |
| Starszy transport klucza RSA w TLS | Uzgodnione sesje dla każdej łączności sieciowej i dotknięte historyczne identyfikatory kluczy | Usuń transport klucza RSA i oceń narażenie zachowanego ruchu |
| Opakowany klucz danych RSA | Kopie szyfrogramu, klucze odbiorców i okres przechowywania | Chroń dostępne kopie i zmień narażony materiał szyfrujący |
| Podpisywanie oprogramowania sprzętowego lub pakietów | Kotwice zaufania urządzeń, polityka aktualizacji i mechanizm odzyskiwania | Zweryfikuj bezpieczną zmianę zaufania przed wznowieniem dotkniętej ścieżki aktualizacji |

Priorytety zależą od tego, **które zaufanie dociera do największej liczby systemów i którą utratę poufności najtrudniej odwrócić**. Dostawca tożsamości z hybrydową wymianą TLS nadal wymaga oceny kluczy podpisujących tokeny. Zajmij się szybko starszą bramą, jeśli przenoszone dane pozostają poufne przez wiele lat. Wskaż właściciela i dowody potrzebne do zamknięcia każdej czynności. [NIST SP 800-57 część 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Wytyczne NIST dotyczące elastyczności kryptograficznej](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Zastąp zaufanie i przetestuj wynik na rzeczywistych ścieżkach

Wybierz zamienniki w oparciu o potwierdzony problem. Jeśli wynik klasyczny dotyczy RSA, a niezależna analiza wspiera algorytmy krzywych eliptycznych, istniejąca opcja oparta na takich krzywych może krótkoterminowo ograniczyć ryzyko aplikacji z kompatybilnymi partnerami. Jeśli zagrożenie obejmuje też logarytmy dyskretne, zaplanuj postkwantowe ustanawianie kluczy i uwierzytelnianie dla każdego protokołu. **ML-KEM i ML-DSA pełnią różne funkcje.** Przed wymuszeniem zamiennika sprawdź obsługiwane grupy, łańcuch certyfikatów, zatwierdzony moduł kryptograficzny i usługę, gdy są wymagane, oraz ścieżkę odzyskiwania. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Przetestuj powodzenie i niepowodzenie. Sprawdź, czy zamiennik działa z oczekiwanymi klientami, stare klucze są odrzucane, rotacja dociera do buforowanych weryfikatorów, a nieobsługiwani klienci otrzymują kontrolowany błąd. Osobno przetestuj połączenie przeglądarka–edge oraz edge–origin. Po zmianie zapisz skonfigurowaną politykę i algorytm wynegocjowany lub zaakceptowany przez każdego testowanego klienta albo usługę. [Wytyczne NIST dotyczące elastyczności kryptograficznej](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Przykładowy scenariusz incydentu

Firma znajduje trzy zależności RSA w usłudze świadczeń pracowniczych. Witryna dla klientów ma certyfikat RSA w TLS 1.3, a pełne analizowane sesje korzystały z efemerycznego ECDHE. Starsza brama akceptowała statyczny transport RSA dla kanału danych partnera. Bramki API tej samej firmy akceptują tokeny od wystawcy RSA. Przyjmij, że potwierdzono praktyczne odzyskanie wyłącznie klucza RSA i nie wyciekły sekrety sesji.

1. **Zespół tożsamości** zastępuje podmiot podpisujący tokeny i usuwa stary klucz ze wszystkich weryfikatorów. W kontrolowanym środowisku testuje odrzucenie wewnętrznego tokena testowego podpisanego wycofanym kluczem.
2. **Zespół witryny** zastępuje dotknięte zaufanie certyfikatom i sprawdza uzyskane łańcuchy oraz algorytmy uzgadniania na obsługiwanych klientach. Zarejestrowane sesje ECDHE pozostają poza oceną historycznego odszyfrowania przy samym odzyskaniu RSA.
3. **Zespół danych** ustala okresy i klucze wykorzystywane przez starszy kanał partnera. Wyłącza starą wymianę i ocenia, które wcześniej zarejestrowane transfery ujawniłyby poufne informacje.

Wszystkie trzy zależności obejmują RSA, ale wymagane dowody różnią się. Jeden zespół weryfikuje **odrzucanie klucza wystawcy**, drugi sprawdza **bieżącą ścieżkę uwierzytelniania**, a trzeci zapisuje **historyczne narażenie**. Zapisz te wnioski oddzielnie w rejestrze incydentu. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Co to oznacza dla Ciebie

Jeśli korzystasz z dotkniętej usługi, postępuj zgodnie ze zweryfikowanym komunikatem i instaluj aktualizacje przeglądarki, systemu operacyjnego i aplikacji z zaufanych kanałów dystrybucji. Jeśli usługa potwierdzi ujawnienie danych logowania, zmień je w zweryfikowanym procesie odzyskiwania. Jeśli komunikaty o pilnej aktualizacji zabezpieczeń są sprzeczne, przed działaniem skontaktuj się z dostawcą lub usługą znaną drogą.

Jeśli obsługujesz usługę, wybierz jedną krytyczną transakcję i zapisz **każdy klucz, który ustanawia poufność, uwierzytelnia połączenie, podpisuje tożsamość lub weryfikuje aktualizację oprogramowania**. Zapisz, kto kontroluje każdy weryfikator i jak otrzymuje on zamiennik. Przetestuj zmianę, gdy masz zaufaną ścieżkę aktualizacji. Najlepszym przygotowaniem są dowody, że system zaakceptuje nowe zaufanie i odrzuci stare. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Wytyczne NIST dotyczące elastyczności kryptograficznej](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Źródła

- [RFC 8017, specyfikacje kryptografii RSA](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, wycofanie przestarzałych wymian klucza TLS 1.2 i DTLS 1.2](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, profil internetowych certyfikatów X.509 i list CRL](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 część 1, rewizja 5, zarządzanie kluczami](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 rewizja 3, zalecenia dotyczące reagowania na incydenty](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, wytyczne dotyczące przejścia na kryptografię postkwantową](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, kwestie elastyczności kryptograficznej](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
