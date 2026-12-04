---
title: "Kryptografia postkwantowa a RSA: co migrować i co nadal blokuje wdrożenie"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Porównaj zagrożenia kwantowe dla RSA i AES, poznaj szacunki ataku na RSA-2048 i zaplanuj migrację postkwantową z uwzględnieniem TLS, wsparcia dostawców i FIPS 140-3."
genre: ["Kryptografia", "Cyberbezpieczeństwo"]
tags: ["kryptografia postkwantowa", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "migracja kryptograficzna"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Ilustracja redakcyjna pierścienia i siatki połączonych punktów obok układu półprzewodnikowego"
coverCaption: ""
---

**Kryptografia postkwantowa (PQC)** zastępuje algorytmy klucza publicznego, których podstawy matematyczne złamałby dostatecznie zaawansowany komputer kwantowy. Wzrost bezpieczeństwa wynika ze zmiany trudnego problemu. RSA opiera się na trudności rozkładu dużej liczby na czynniki. **ML-KEM**, standard NIST dotyczący postkwantowego uzgadniania kluczy, opiera się na problemie kratowym, dla którego nie znamy praktycznego ataku przy standaryzowanych parametrach. Nowoczesne szyfrowanie symetryczne, takie jak AES, pełni inną funkcję i nadal pozostaje częścią projektu. [Przegląd kryptografii postkwantowej NIST](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [Plan przejścia NIST](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 jest teoretycznie podatny. Na 3 grudnia 2026 r. nie ma publicznie zweryfikowanego złamania prawidłowo wygenerowanego modułu RSA-2048.** Algorytm kwantowy istnieje. Publiczne demonstracje sprzętu nadal nie zbliżają się do obliczeń z korekcją błędów wymaganych przez pełny atak. Badania wspomagane przez AI obniżyły niektóre szacunki nakładu pracy. Warto śledzić te postępy, nawet zanim pojawi się odpowiedni sprzęt. [Plan przejścia NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Ocena BSI z grudnia 2026 r.](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Badania nad obwodem kwantowym RSA-2048 wspomagane przez AI](https://arxiv.org/abs/2611.31158)

Zacznij od **połączeń przenoszących informacje, które warto dziś ukraść, a później odszyfrować**. Ulepsz uzgadnianie kluczy na każdym istotnym odcinku sieci, a uwierzytelnianie i podpisywanie przenieś osobnymi ścieżkami. Dla części wdrożeń istnieją już standardy i obsługa w oprogramowaniu. Problem pojawia się, gdy aplikacja ukrywa ustawienie, jeden z partnerów nie potrafi uzgodnić grupy albo wymagany **moduł FIPS 140-3** nie udostępnia zatwierdzonej usługi dla danej operacji.

## Najważniejsze wnioski

- **RSA i krzywe eliptyczne mają wspólną podatność kwantową.** Większe klucze RSA zwiększają klasyczny margines bezpieczeństwa, ale nie zmieniają problemu faktoryzacji. Algorytm Shora dotyczy też problemów logarytmu dyskretnego leżących u podstaw popularnych schematów Diffiego-Hellmana i krzywych eliptycznych.
- **Przyszłe złamanie RSA-2048 nadal wymagałoby czasu.** Opublikowane szacunki dla hipotetycznych maszyn wahają się od godzin do dni, a ich architektura i założenia dotyczące zasobów znacznie się różnią. AES ma inne zagrożenie kwantowe: ogólne przyspieszenie wyszukiwania kluczy.
- **Bezpieczne połączenie wykonuje kilka zadań kryptograficznych.** Połączenie TLS może używać hybrydowego uzgadniania kluczy ML-KEM, certyfikatu RSA lub ECDSA oraz AES-GCM do ochrony danych w transporcie. Każdy wybór odpowiada na inne pytanie dotyczące bezpieczeństwa.
- **FIPS 203 i FIPS 140-3 odpowiadają na różne pytania.** Pierwszy standard definiuje ML-KEM. Drugi określa wymagania walidacji konkretnego modułu kryptograficznego. Sprawdź zatwierdzoną operację dla dokładnej wersji, platformy i rozważanego trybu.
- **Opieraj się na dowodach z uzgadniania.** Informacja w opisie wydania, że przeglądarka, równoważnik obciążenia, VPN, aplikacja lub serwer obsługuje PQC, niewiele mówi o sesji. Sprawdź oba punkty końcowe i wybrany algorytm.
- **Już teraz chroń zaufanie wymagające długiego utrzymania.** Poufne dane są pilnym priorytetem, bo przechwycone kopie pozostają dostępne. Wcześnie zaplanuj też firmware, główne certyfikaty i podpisywanie artefaktów, ponieważ wymiana kluczy weryfikacyjnych trwa.

## Co sprawia, że kryptografia postkwantowa jest silniejsza od RSA?

### Zmienia się trudny problem

RSA używa modułu utworzonego przez pomnożenie dużych liczb pierwszych. Klasyczne komputery nie mają praktycznej, ogólnej metody faktoryzacji prawidłowo wygenerowanego modułu RSA o zalecanym rozmiarze. **Komputer kwantowy istotny z punktu widzenia kryptoanalizy**, czasem skracany do CRQC, dysponowałby dość niezawodnymi zasobami kwantowymi, by uruchomić algorytm Shora dla rzeczywistych parametrów kryptograficznych. Algorytm Shora rozwiązuje faktoryzację liczb całkowitych i logarytmy dyskretne w czasie wielomianowym w odpowiednim modelu kwantowym. [NIST IR 8547, algorytmy podatne na kwantowe ataki](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Przejście z RSA-2048 na **RSA-3072** zwiększa klasyczny margines bezpieczeństwa. Wytyczne NIST dotyczące zarządzania kluczami przypisują tym rozmiarom modułu odpowiednio około 112 i 128 bitów klasycznej siły bezpieczeństwa. Żadna z tych zmian nie zastępuje założenia o trudności faktoryzacji. **ECDH, ECDSA i EdDSA** używają krzywych eliptycznych i znacznie mniejszych kluczy publicznych, ale algorytm Shora dotyczy także leżącego u ich podstaw problemu logarytmu dyskretnego. [Wytyczne NIST dotyczące zarządzania kluczami](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** zmienia podstawę matematyczną na problem Module Learning With Errors. Nazwa opisuje dużą grupę uporządkowanych równań z niewielkimi błędami. Odzyskanie ukrytych informacji z danych publicznych wymaga rozwiązania innego problemu niż faktoryzacja RSA czy obliczenie logarytmu dyskretnego na krzywej eliptycznej. **ML-DSA** także korzysta ze struktur kratowych, ale wykonuje inne zadanie kryptograficzne. **SLH-DSA** tworzy podpisy na podstawie funkcji skrótu i zapewnia zatwierdzoną alternatywę z innej rodziny matematycznej. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Co pokazały dotąd procesory kwantowe

**Fizyczny kubit** to podatny na szum element sprzętowy. **Kubitem logicznym** nazywamy sposób kodowania informacji kwantowej w wielu kubitach fizycznych, dzięki któremu maszyna wykrywa i koryguje błędy podczas obliczeń. Ważna miara to liczba niezawodnych operacji logicznych, które maszyna utrzymuje podczas dużego obliczenia. Sama liczba kubitów pomija poziom błędów, obsługiwane operacje i czas wykonania obwodu. [Badania NIST nad odpornym na błędy obliczaniem na atomach neutralnych](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

W grudniu 2026 r. badacze Quantinuum poinformowali o **dekodowaniu błędów w czasie rzeczywistym i uniwersalnych operacjach logicznych** na Helios. Użyli kodu, który reprezentuje osiem kubitów logicznych za pomocą 30 fizycznych. Eksperyment pokazuje metodę korekcji błędów podczas użytecznych operacji na małym bloku kodowanym. Pełne uruchomienie algorytmu Shora wymagałoby znacznie większego systemu, który utrzyma potrzebne operacje logiczne i korekcję błędów przez całe obliczenie. Eksperymenty na małych liczbach lub obwodach ze znanymi wynikami nie potwierdzają tej zdolności. [Raport Quantinuum o sprzęcie](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Artykuł eksperymentalny](https://arxiv.org/abs/2612.02257)

### Ile trwałby kwantowy atak na RSA-2048?

**Czas wielomianowy opisuje skalowanie nakładu pracy wraz z rozmiarem danych wejściowych.** Dla konkretnego rozmiaru klucza maszyna nadal wykonuje duży obwód. Czas zależy od szybkości korekcji błędów, wykonywania operacji logicznych i reakcji na pomiary. Dodatkowy sprzęt pozwala wykonywać część pracy równolegle. Różne projekty dają różne szacunki dla tego samego rozmiaru klucza. [Praca Shora o faktoryzacji](https://arxiv.org/abs/quant-ph/9508027) · [Szacunek zasobów Google dla RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Opublikowany szacunek dla jednego modułu RSA-2048 | Modelowane kubity fizyczne | Przewidywany czas działania |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Mniej niż 1 mln kubitów podatnych na szum | Mniej niż tydzień |
| Pappalardo i współpracownicy, 2026, zwarta konstrukcja z kubitami cat | Około 23 tys. kubitów cat | 3,14 dnia |
| Pappalardo i współpracownicy, 2026, szybsza konstrukcja z kubitami cat | Około 611 tys. kubitów cat | 1,25 godziny |

Są to **szacunki zasobów dla proponowanych maszyn**. Oba badania zakładają cykl korekcji błędów trwający 1 mikrosekundę i reakcję sterowania w ciągu 10 mikrosekund. Gidney używa kodu powierzchniowego i wskaźnika błędu bramki 0,1%. Przytoczone konfiguracje kubitów cat zakładają prawdopodobieństwo odwrócenia fazy na poziomie obwodu równe 0,05% i brak odwróceń bitów. Surowe liczby kubitów w różnych projektach nie oznaczają równoważnych możliwości. Szacunki mówią, ile mógłby trwać atak po powstaniu odpowiedniego sprzętu. Nie określają daty jego dostępności. [Szacunek zasobów Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Szacunki dla kubitów cat](https://arxiv.org/abs/2610.37839v2)

**Jeden udany przebieg ataku dotyczy jednego modułu.** Odzyskanie klucza prywatnego używanego certyfikatu RSA wpłynęłoby na wszystkie systemy korzystające z tego samego klucza. Inne, niezależnie wygenerowane klucze nadal wymagałyby osobnych ataków, a wcześniejsze sesje TLS z poufnością przekazywania opierają się na własnych wymianach efemerycznych. Uwzględnij tę różnicę podczas inwentaryzacji współdzielonych kluczy certyfikatów i starszego transportu kluczy RSA. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Dlaczego AES pozostaje w stosie

**AES** chroni duże ilości danych za pomocą tajnego klucza współdzielonego przez obie strony. Shor wykorzystuje faktoryzację i logarytmy dyskretne, czyli podstawy tradycyjnych schematów klucza publicznego. Ogólnym zagrożeniem kwantowym dla AES jest **algorytm Grovera**, który w idealizowanym wyszukiwaniu klucza zmniejsza liczbę prób z około `2^k` do `2^(k/2)` dla klucza o długości `k` bitów. To przyspieszenie kwadratowe. Koszt wyszukiwania nadal rośnie wykładniczo wraz z długością klucza. [Standard AES NIST](https://csrc.nist.gov/pubs/fips/197/final) · [FAQ NIST PQC o algorytmie Grovera](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Szyfr symetryczny | Klasyczne pełne wyszukiwanie, liczba prób | Idealizowane wyszukiwanie Grovera, liczba zapytań |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

Prawa kolumna przedstawia **idealizowane zapytania kwantowe** przy założeniu losowego klucza i dostępu do wystarczającej ilości znanego tekstu jawnego oraz szyfrogramu, aby go rozpoznać. Szacując czas, uwzględnij odwracalny obwód AES i wiele kolejnych iteracji z korekcją błędów. NIST wskazuje też, że równoległe prowadzenie dużych wyszukiwań zmniejsza przewagę Grovera nad równoległym wyszukiwaniem klasycznym. AES-256 zapewnia większy margines dla wyszukiwania klucza, jeśli wymaga go twój profil. [FAQ NIST PQC o praktycznym wyszukiwaniu kwantowym](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Przykład:** Archiwum zaszyfrowane AES-256 nadal zależy od sposobu ochrony klucza AES. Jeśli archiwum zawiera klucz opakowany kluczem RSA, przyszłe złamanie RSA może ujawnić klucz i umożliwić zwykłe odszyfrowanie AES. Zachowaj szyfr danych, a priorytetowo potraktuj podatną **wymianę lub opakowanie klucza** na każdej ścieżce. [NIST SP 800-56B Rev. 2, transport kluczy RSA](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Zadanie kryptograficzne | Obecny przykład | Migracja postkwantowa |
|---|---|---|
| **Uzgadnianie kluczy sesji** | ECDHE, klasyczny DH lub transport kluczy RSA w starszych systemach | Użyj sprawdzonego protokołu obsługującego ML-KEM albo hybrydowe uzgadnianie kluczy |
| **Potwierdzanie tożsamości lub pochodzenia** | Podpisy RSA-PSS, ECDSA lub EdDSA | Zaplanuj zgodne podpisywanie i weryfikację ML-DSA albo SLH-DSA |
| **Szyfrowanie ruchu lub plików** | AES w odpowiednim trybie, takim jak AES-GCM w TLS | Zachowaj odpowiednie szyfrowanie symetryczne i chroń sposób uzgadniania oraz przechowywania kluczy |

*Najpierw model zagrożeń. Przed wyborem zamiennika ustal, która operacja klucza publicznego chroni dane lub decyzję dotyczącą zaufania.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagram pokazujący uzgadnianie klucza i weryfikację tożsamości jako osobne operacje przed ochroną danych aplikacji przez AES" >}}

## Dlaczego migrować przed powstaniem komputera kwantowego?

### Przechwyć dziś, odszyfruj później

Podmiot zewnętrzny, który dziś rejestruje szyfrowaną wymianę, zachowuje **kopię szyfrogramu i publiczne dane uzgadniania**. Jeśli strony użyły wyłącznie tradycyjnego uzgadniania klucza publicznego, przyszły atak kwantowy na zarejestrowane uzgadnianie zagrozi przesłanym danym. Nawet efemeryczne ECDHE, zapewniające poufność przekazywania wobec późniejszego przejęcia długoterminowego klucza podpisywania, nadal zależy od bezpieczeństwa efemerycznej wymiany zarejestrowanej w sieci. Obsługiwane **hybrydowe uzgadnianie postkwantowe** ogranicza to konkretne ryzyko na odcinku, na którym obie strony je negocjują. [Plan przejścia NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Przykład poglądowy:** Organizacja badawcza przesyła wyniki badań i dokumentację w 2026 r. Dane pozostają wrażliwe przez **15 lat**, do 2041 r. Jeśli zamówienia, wymiana systemów, aktualizacje i testy wdrożenia zajmą **cztery lata**, wdrożenie zakończy się w 2030 r.

Porównaj **okres poufności danych i czas potrzebny na migrację** z niepewnym terminem praktycznego ataku. Długie zakupy i długi okres wrażliwości danych zwiększają wartość wczesnego startu. [NIST IR 8547, harmonogram migracji](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Dane lub zasób | Pytanie, od którego warto zacząć |
|---|---|
| **Dokumentacja pacjentów lub badań** | Jak długo przechwycona transmisja nadal ujawniałaby poufne informacje? |
| **Kopie zapasowe i eksporty** | Który mechanizm klucza publicznego chroni zapisane klucze AES i kto przechowuje starsze kopie? |
| **Zaufanie do firmware i rozruchu** | Jak długo wdrożone urządzenia będą akceptować obecny klucz główny do podpisywania i jak otrzymają nowy? |
| **Krótkotrwałe treści publiczne** | Która sesja przenosi dane uwierzytelniające lub uwierzytelniony ruch administracyjny obok publicznego materiału? |

### Podpisy mają inny termin migracji

**Klucz podpisywania** chroni integralność i pochodzenie. Gdy napastnik potrafi odzyskać lub naśladować prywatną operację podpisu na podstawie klucza publicznego, podatny weryfikator może zaakceptować fałszywy obraz firmware albo certyfikat. Urządzenia pozostające w użyciu przez dekadę potrzebują praktycznej metody instalacji nowych algorytmów weryfikacji i kluczy zaufania. Zadbaj o obecne podpisywanie firmware, nawet gdy firmware nie zawiera danych prywatnych. [Plan przejścia NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [Centrum zasobów NSA dotyczące kryptografii postkwantowej](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Przykład:** Flota weryfikuje firmware za pomocą klucza umieszczonego na stałe w pierwszym etapie programu rozruchowego. Instalacja nowego podpisującego na serwerze kompilacji zmieni następny podpis, ale flota nadal potrzebuje zgodnego weryfikatora i kotwicy zaufania. Zaprojektuj i przetestuj **aktualizację weryfikatora przed wyłączeniem starego podpisującego**. Zachowaj podpisane pakiety odzyskiwania i sprawdź zachowanie przy cofnięciu wersji, także po pominięciu kilku cykli aktualizacji.

{{< youtube id="TRp1TyHHvoI" title="Czy AI właśnie złamała szyfrowanie?" enable="true" >}}

## Standardy NIST i zakres każdego z nich

**FIPS 203** określa ML-KEM, mechanizm **enkapsulacji klucza** oparty na kratach modułowych. Jedna strona używa publicznego klucza enkapsulacji partnera, aby utworzyć szyfrogram i wspólny sekret. Partner odzyskuje ten sam sekret przy użyciu prywatnego klucza dekapsulacji. Uwierzytelniony protokół wyprowadza potem klucze ruchu ze wspólnych danych i używa szyfrowania symetrycznego do ochrony danych aplikacji. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, zalecenia dotyczące KEM](https://csrc.nist.gov/pubs/sp/800/227/final)

| Zestaw parametrów ML-KEM | Klucz enkapsulacji | Szyfrogram |
|---|---:|---:|
| **ML-KEM-512** | 800 bajtów | 768 bajtów |
| **ML-KEM-768** | 1 184 bajty | 1 088 bajtów |
| **ML-KEM-1024** | 1 568 bajtów | 1 568 bajtów |

*Wszystkie trzy zestawy zwracają wspólny sekret o długości 32 bajtów. W IR 8547 NIST zaleca ML-KEM-768 jako ogólny wybór domyślny. Jeśli umowa lub obowiązująca polityka wymaga innego zestawu, stosuj wskazany profil.* [FIPS 203, tabela 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** określa ML-DSA do podpisów. Podpisujący używa klucza prywatnego i publikuje podpis. Weryfikator sprawdza podpisane bajty przy użyciu klucza publicznego. **FIPS 205** określa SLH-DSA, zapewniający różnorodność opartą na funkcjach skrótu i większe podpisy. Wybór zależy od polityki, rozmiaru podpisu, wydajności podpisywania i weryfikacji, modelu zaufania oraz dostępności implementacji. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| Zestaw parametrów ML-DSA | Klucz publiczny | Podpis |
|---|---:|---:|
| **ML-DSA-44** | 1 312 bajtów | 2 420 bajtów |
| **ML-DSA-65** | 1 952 bajty | 3 309 bajtów |
| **ML-DSA-87** | 2 592 bajty | 4 627 bajtów |

*Te rozmiary dotyczą surowych kluczy i podpisów. Certyfikaty i kodowanie protokołu dodają kolejne bajty.* [FIPS 204, tabela 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, identyfikatory certyfikatów ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, identyfikatory certyfikatów SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)

**Różnorodność algorytmów** ma znaczenie, bo nowe wyniki dotyczące krat strukturalnych mogą wpływać na więcej niż jednego członka wdrożonej rodziny algorytmów. NIST wybrał **HQC**, KEM oparty na kodach, do standaryzacji jako przyszłą alternatywę dla ML-KEM. Wybór algorytmu to etap poprzedzający standard. Przy zakupach produkcyjnych korzystaj z opublikowanych standardów i zatwierdzonych opcji dopuszczonych przez politykę. [Wybór HQC przez NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## Hybrydowe TLS, SSH, VPN i obsługa certyfikatów

### Co chroni hybrydowe TLS

**RFC 10024** definiuje trzy hybrydowe grupy uzgadniania kluczy TLS 1.3. Powszechnie wdrażana `X25519MLKEM768` łączy efemeryczne Diffie-Hellman X25519 z ML-KEM-768. TLS łączy oba sekrety konstrukcją opisaną w RFC 9954. Oczekiwana ochrona działa mimo awarii jednego składnika, jeśli drugi pozostaje bezpieczny, a protokół i implementacja spełniają swoje założenia. Politykę powrotu do trybu hybrydowego trzeba przetestować. Połączenie wybierające wyłącznie X25519 nie korzysta z ML-KEM. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminologia hybrydowa](https://www.rfc-editor.org/rfc/rfc9794.html)

**Uzgadnianie klucza i uwierzytelnianie są negocjowane osobno.** Usługa używająca certyfikatu RSA nadal korzysta z hybrydowego uzgadniania klucza przeciw pasywnemu przechwyceniu sesji. Klasyczny podpis uzgadniania lub łańcuch certyfikatów nadal ma znaczenie przy ocenie przyszłego napastnika, który nawiązuje połączenie albo podszywa się pod serwer. Zapisuj uzgodnioną grupę, podpis uzgadniania i łańcuch certyfikatów jako osobne pola. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Wykres porównujący 32-bajtowe udziały X25519 z udziałami X25519MLKEM768 o długości 1 216 bajtów po stronie klienta i 1 120 bajtów po stronie serwera" >}}

| Grupa wymiany kluczy TLS | Udział klienta | Udział serwera |
|---|---:|---:|
| **X25519** | 32 bajty | 32 bajty |
| **X25519MLKEM768** | 1 216 bajtów | 1 120 bajtów |
| **SecP256r1MLKEM768** | 1 249 bajtów | 1 153 bajty |
| **SecP384r1MLKEM1024** | 1 665 bajtów | 1 665 bajtów |

*Porównanie używa surowych długości udziałów kluczy.* Hybryda X25519 dodaje **1 184 bajty po stronie klienta** i **1 088 bajtów po stronie serwera** względem pojedynczego udziału X25519. Rozszerzenia, dodatkowe oferowane udziały, łańcuchy certyfikatów i nagłówki transportowe generują dalsze koszty. [Kodowanie udziałów TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, rozmiary udziałów hybrydowych](https://www.rfc-editor.org/rfc/rfc10024.html)

### Gdzie wdrożenie zawodzi

**Rozmiar połączenia i opóźnienie** wymagają osobnych pomiarów. Większy ClientHello czasem zajmuje kilka segmentów TCP. W QUIC rozmiar powitania wpływa na rozmiar datagramu UDP i limit wzmocnienia serwera przed walidacją adresu. Starsze serwery proxy lub urządzenia inspekcyjne mogą niepoprawnie obsługiwać większe komunikaty albo nieznane grupy. Mierz **odsetek udanych połączeń, uzgodnioną grupę, opóźnienie uzgadniania, ponowienia i użycie CPU** na zwykłych i ograniczonych łączach. Sam większy udział nie mówi o koszcie obiegu ani utrzymanej przepustowości. [Transport QUIC, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS dla QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Testuj osobno **pełne i wznowione sesje**. Uwzględnij też 0-RTT, jeśli usługa przyjmuje wczesne dane. Wczesne dane używają kluczy pochodzących ze wstępnie współdzielonego klucza, zanim serwer dostarczy nowy udział. Pełne uzgadnianie z grupą hybrydową pokazuje, która wymiana chroni pełną sesję. Tryb wznowienia sprawdź osobno. [TLS 1.3, pełne uzgadnianie, wznowienie i 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** dodał obsługę ML-KEM, ML-DSA i SLH-DSA oraz zmienił domyślne zachowanie TLS, aby preferować grupy hybrydowe. Informacje o wydaniu OpenSSL mówią, że domyślnie oferuje zarówno `X25519MLKEM768`, jak i `X25519`. Aplikacja może dołączać własną bibliotekę, przypinać listę grup, ładować innego dostawcę albo kończyć połączenia na serwerze proxy. Sprawdź wynik działania usługi dla reprezentatywnych połączeń. [Informacje o wydaniu OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Dokumentacja obsługiwanych grup OpenSSL](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**Obsługa w przeglądarce to tylko połowa wdrożenia TLS.** Chrome 131 przeszedł z hybrydy opartej na wersji roboczej Kyber na końcowy wariant ML-KEM z innym identyfikatorem grupy TLS. 3 grudnia 2026 r. Mozilla poinformowała o ochronie postkwantowej w **52% uzgodnień TLS inicjowanych przez Firefox** i wskazała ograniczone wdrożenia serwerowe jako przeszkodę. Zmierz odsetek sesji uzgadniających hybrydową wymianę klucza w swojej usłudze. [Przejście Chrome na ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Aktualizacja wdrożenia postkwantowego Mozilli](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** dodał `mlkem768x25519-sha256`, a **10.0** ustawił ten schemat jako domyślny. Oba punkty końcowe nadal muszą mieć zgodną konfigurację. OpenSSH **10.1** domyślnie ostrzega, gdy wybranej wymianie klucza brakuje ochrony postkwantowej. [Obsługa postkwantowa OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, informacyjna specyfikacja hybrydowej wymiany kluczy SSH](https://www.rfc-editor.org/rfc/rfc10042.html)

Osobno sprawdź **uwierzytelnianie hostów i użytkowników SSH**. OpenSSH 10.6 włączył hybrydowy algorytm podpisu `ssh-mldsa44-ed25519`, a 10.6p2 dopuścił go jako algorytm podpisu CA. Sama aktualizacja wymiany kluczy pozostawia dotychczasową konfigurację zaufania hostów i użytkowników. [Informacje o wydaniach OpenSSH 10.6 i 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

**Wdrożenia VPN** wymagają osobnych kontroli dokładnego protokołu i partnerów. IKEv2 ma strukturę obsługującą wiele wymian kluczy oraz inne rozszerzenie do łączenia postkwantowego klucza wstępnie współdzielonego. RFC opisują możliwości protokołu. Dostępne opcje VPN zależą od bramy, klienta, konfiguracji, wybranych algorytmów, akceleracji sprzętowej i modułu kryptograficznego danej platformy. [RFC 9370, wiele wymian kluczy IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, postkwantowe klucze wstępnie współdzielone IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="NSA wydała pilne ostrzeżenie o szyfrowaniu" enable="true" >}}

### Jeden bezpiecznie wyglądający punkt końcowy może ukrywać klasyczne połączenie

**Przykład:** Portal świadczeń uzgadnia hybrydowe TLS z przeglądarki do węzła brzegowego CDN. CDN kończy połączenie przeglądarki, a potem otwiera nowe połączenie z serwerem źródłowym portalu. Nagranie sesji od węzła brzegowego do źródła, która używa wyłącznie klasycznego ECDHE, pozostaje podatne na późniejsze odszyfrowanie po zdobyciu przez napastnika odpowiednich możliwości kwantowych. Sprawdź ustawienia węzła brzegowego i źródła. W razie potrzeby uwzględnij ruch do bazy danych, kopie zapasowe i kolejne odcinki. [Ustawienia TLS źródła Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagram pokazujący osobne sesje TLS od przeglądarki do węzła brzegowego i od niego do serwera źródłowego, z hybrydowym uzgadnianiem klucza tylko na pierwszym odcinku" >}}

### Obsługa certyfikatów wymaga osobnej migracji

**Identyfikatory algorytmów X.509** pozwalają oprogramowaniu kodować i rozpoznawać algorytm certyfikatu. RFC 9881 definiuje identyfikatory ML-DSA, RFC 9909 dotyczy SLH-DSA, a RFC 9935 obejmuje klucze ML-KEM używane do enkapsulacji kluczy. Opublikowany identyfikator to tylko jeden element. Rzeczywisty zakres wdrożenia wyznaczają zasady wystawiania, magazyny zaufania, narzędzia CA, strony ufające, sprawdzanie unieważnień, infrastruktura testowa i klienci ze starszymi systemami operacyjnymi. Zademonstruj rejestrację, odnowienie, unieważnienie i odzyskiwanie w rzeczywistej flocie przed wymaganiem nowego profilu certyfikatu. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Dlaczego walidacja FIPS 140-3 trwa dłużej niż dodanie obsługi w oprogramowaniu

**FIPS 203 zatwierdzono w sierpniu 2024 r.** Obsługa w bibliotece, certyfikat walidacji modułu obejmujący implementację oraz obsługa produktu w zatwierdzonej konfiguracji to osobne etapy. Jeśli polityka wymaga wszystkich trzech, termin wdrożenia wyznacza ostatni z nich. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Dowód | Co mówi ten dowód |
|---|---|
| **FIPS 203, 204 lub 205** | Algorytm i zestawy parametrów standaryzowane przez NIST |
| **Program walidacji algorytmów kryptograficznych (CAVP)** | Przetestowana implementacja algorytmu spełnia odpowiednie wymagania |
| **Certyfikat modułu CMVP** | Określony moduł kryptograficzny spełnił wymagania FIPS 140 w udokumentowanych warunkach |
| **Przewodnik konfiguracji dostawcy i dowód z działania** | Wydanie produktu łączy się z modułem i wykonuje wymaganą operację w zatwierdzonej konfiguracji |

**Granice modułu** wyjaśniają dużą część różnicy. Laboratorium bada konkretny moduł, w tym role, usługi, zarządzanie wrażliwymi parametrami bezpieczeństwa, autotesty i środowisko operacyjne. Program CMVP sprawdza dokumentację laboratorium. Certyfikat może zawierać zastrzeżenia, obejmować wybrane wersje lub wymieniać usługę, której aplikacja w ogóle nie wywołuje. **Polityka bezpieczeństwa** modułu określa warunki wdrożenia, a dokumentacja integracyjna dostawcy powinna wyjaśnić, jak produkt je spełnia. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [Podręcznik zarządzania CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**Identyfikator grupy hybrydowej ma znaczenie w zatwierdzonym trybie.** RFC 10024 umieszcza wspólny sekret ML-KEM jako pierwszy w `X25519MLKEM768`. Dla `SecP256r1MLKEM768` i `SecP384r1MLKEM1024` jako pierwszy pojawia się sekret ECDHE. Zatwierdzone wyprowadzanie klucza hybrydowego opisane w RFC wymaga certyfikowanej implementacji dla pierwszego schematu. Sprawdź politykę bezpieczeństwa modułu i dodatkowe wymagania organizacji dla obu składników. [RFC 10024, sekcja 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Co mówią publiczne daty

**OpenSSL 3.5** dodał obsługę PQC w kwietniu 2025 r. Certyfikat NIST **OpenSSL FIPS Provider 3.5.9 nr 5586** podaje datę pierwszej walidacji **13 listopada 2026 r.** i zatwierdzone usługi ML-KEM, ML-DSA i SLH-DSA. Między pierwszym wydaniem biblioteki a tym certyfikatem modułu minęło około 19 miesięcy. Aby przypisać przyczyny tego okresu, trzeba osobno zbadać rozwój u dostawcy, testy laboratoryjne i czas rozpatrywania wniosku przez CMVP. [Informacja o wydaniu OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [Certyfikat CMVP nr 5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Polityka bezpieczeństwa modułu](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

**Moduł kryptograficzny Sansec HSM, certyfikat nr 5503**, otrzymał pierwszą walidację **25 sierpnia 2026 r.** i wymienia zatwierdzone operacje dla tych trzech rodzin algorytmów. Problem zakupowy polega na znalezieniu walidowanego modułu obejmującego **dokładną operację, integrację i środowisko** wymagane przez produkt. Zatwierdzona operacja podpisywania w HSM nadal wymaga zgodnego urzędu certyfikacji i odpowiedniej obsługi aplikacji. [Certyfikat CMVP nr 5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NIST używał **ograniczonego czasowo programu przejściowej walidacji** dla kwalifikujących się starszych zgłoszeń. Certyfikaty wygasały po dwóch latach i wymagały określonej dalszej procedury. Pierwotny termin zgłoszeń przypadał przed 1 stycznia 2024 r., a termin powiadomień przed 1 października 2024 r. Nowy moduł PQC w 2026 r. wymaga aktualnej ścieżki zgodnej z zasadami CMVP. Poproś dostawcę o konkretny certyfikat albo status, oczekiwany zakres i platformę docelową. [Zmiany programowe CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Moduły w trakcie procesu](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagram łączący standard algorytmu, przetestowaną implementację, certyfikat modułu, integrację produktu i uzgodnione połączenie produkcyjne" >}}

### O co zapytać dostawcę przed zakupem

1. **Ustal dokładną kompilację.** Poproś o kompilację produktu, wersję modułu kryptograficznego, numer certyfikatu i platformy objęte polityką bezpieczeństwa.
2. **Sprawdź konkretną usługę.** Zapytaj, które zatwierdzone operacje obejmują enkapsulację i dekapsulację ML-KEM, uzgadnianie kluczy w wybranej grupie hybrydowej albo podpisywanie i weryfikację.
3. **Poproś o dowód z działania.** Zapytaj, jak sprawdzić zatwierdzony tryb i uzgodnioną grupę. Sprawdź oba punkty końcowe i każdy terminator TLS po drodze.
4. **Przejrzyj zastrzeżenia.** Potwierdź ograniczenia dotyczące źródeł entropii, kluczy zewnętrznych, zestawów parametrów, zatwierdzonych środowisk operacyjnych i aktualizacji.
5. **Zaplanuj opóźnienia.** Jeśli wymagana kombinacja nadal oczekuje na zatwierdzenie, śledź zależność zakupową lub wdrożeniową. W produkcji stosuj zgodną konfigurację, a testy zgodności przygotuj tam, gdzie pozwala polityka.

**Przykład:** Klient podlegający regulacjom wymaga FIPS 140-3 dla bramy. Dostawca przedstawia certyfikat dla innej kompilacji modułu oraz zrzut ekranu z negocjacji hybrydowej na kompilacji testowej. Poproś o certyfikat i politykę bezpieczeństwa dla **kompilacji produkcyjnej dostarczanej klientowi**, a następnie sprawdź rzeczywistą usługę hybrydową w zatwierdzonym trybie.

## Co oznaczają terminy rządowe w grudniu 2026 r.

**Końcowa wersja NIST IR 8547** przewiduje wycofanie wskazanych algorytmów podpisu i uzgadniania kluczy podatnych na ataki kwantowe po **2030 r.**, a zakaz ich stosowania w standardach i wytycznych NIST po **2035 r.** Raport podaje wcześniejsze terminy dla federalnych systemów o wyższym priorytecie. Traktuj te daty jako terminy planowania i przejścia na standardy. Nie przewidują one, kiedy atak kwantowy stanie się praktyczny. [Końcowa wersja NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**Rozporządzenie wykonawcze 14412 i memorandum OMB M-26-15** wyznaczają krótszy harmonogram migracji dla administracji federalnej USA. Rozporządzenie ustala 31 grudnia **2030 r.** jako termin przejścia na postkwantowe uzgadnianie kluczy oraz 31 grudnia **2031 r.** dla postkwantowych podpisów cyfrowych w federalnych zasobach o wysokiej wartości i systemach o dużym wpływie. Memorandum OMB wprowadza migrację dla objętych nim systemów i wyłącza systemy bezpieczeństwa narodowego. Przed użyciem terminu w planie zakupowym lub naprawczym sprawdź, który akt ma zastosowanie. [Rozporządzenie wykonawcze 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

Sekcja 6 rozporządzenia poleca też NIST **zrewidować procesy CMVP, aby przyspieszyć walidację** w ciągu 180 dni od 22 czerwca 2026 r. Polecenie przyspieszenia walidacji nie usuwa zależności projektu, dopóki wymagany certyfikat modułu i konfiguracja produktu nie będą dostępne. [Rozporządzenie wykonawcze 14412, sekcja 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**Systemy bezpieczeństwa narodowego** podlegają odpowiednim wytycznym NSA i CNSS, w tym CNSA 2.0 dla objętych nimi zastosowań. **2 grudnia 2026 r.** NSA wezwała właścicieli, operatorów i dostawców NSS do natychmiastowego przyspieszenia migracji. Wytyczne podkreślają inwentaryzację kryptografii, zależności TLS i zaufania, zakupy, walidowane produkty oraz obsługę przyszłych zmian algorytmów. Pozostałe organizacje powinny wyznaczyć terminy na podstawie umów, przepisów i okresu wrażliwości danych. [Komunikat NSA z grudnia 2026 r.](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [Centrum zasobów NSA PQC](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Giganci technologiczni i NSA ostrzegają przed pilnym problemem szyfrowania" enable="true" >}}

## Znaczenie najnowszych badań dla szerszego bezpieczeństwa

### Jak AI zmieniła zagrożenie dla RSA

**AI już pomaga badaczom szukać lepszych obwodów.** Preprint z listopada 2026 r. autorstwa Li i współpracowników używa LLM do wyszukiwania lepszych konstrukcji arytmetyki kwantowej w algorytmie Shora. Zespół podaje przewidywany obwód RSA-2048 wymagający mniej niż miliarda operacji Toffoliego, rodzaju bramki kwantowej używanego do szacowania kosztu obwodu. Praca weryfikuje składniki projektu i szacuje pracę logiczną. Nie opisuje wykonania pełnego obwodu ani odzyskania rzeczywistego klucza RSA-2048. [Li i współpracownicy, kompilacja kwantowa RSA-2048](https://arxiv.org/abs/2611.31158)

**Badania wspomagane przez AI mogą zmniejszyć wymagane zasoby kwantowe lub pomóc znaleźć klasyczne obejście.** Drugi wynik zmieniłby zagrożenie nawet bez komputera kwantowego. W ocenie z 3 grudnia niemiecki BSI nie stwierdził na podstawie dostępnych informacji bezpośredniego, powszechnego zagrożenia dla normalnie używanej kryptografii. Agencja ostrzegła, że postępy matematyki wspomaganej przez AI mogą skrócić obecne harmonogramy migracji. Przy doniesieniu o złamaniu RSA szukaj reprezentatywnego modułu 2048-bitowego, niezależnie zweryfikowanych czynników albo równoważnego poprawnego dowodu oraz podanego kosztu. Słabo wygenerowane klucze i zredukowane przypadki testowe odpowiadają na węższe pytania. [Ocena ryzyka BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

Ta sama granica dowodów dotyczy innych prymitywów. W lipcu 2026 r. Anthropic poinformował o ulepszonym ataku na **siedem z dziesięciu rund AES-128**. Pełny AES-128 używa wszystkich dziesięciu. Osobno brytyjska NCSC nie stwierdziła praktycznego zagrożenia dla standaryzowanych **ML-KEM ani ML-DSA** w związku z najnowszymi teoretycznymi pracami o problemach kratowych i podtrzymała zalecenia migracyjne. Przed zmianą decyzji produkcyjnej sprawdź zaatakowany algorytm, parametry i model obliczeń. [Badania Anthropic nad ograniczoną liczbą rund AES](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Ocena NCSC dotycząca badań nad kryptografią postkwantową](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### Co, jeśli P równa się NP?

**P vs. NP to otwarte pytanie o obliczenia klasyczne.** W uproszczeniu P obejmuje problemy decyzyjne z rozwiązaniami w czasie wielomianowym. NP obejmuje problemy decyzyjne, dla których proponowane rozwiązania da się zweryfikować w czasie wielomianowym. Decyzyjny problem faktoryzacji pyta, czy liczba ma nietrywialny czynnik nie większy od danego ograniczenia. Proponowany czynnik łatwo sprawdzić przez dzielenie. Wydajna metoda odpowiadania na te pytania tak lub nie pozwoliłaby też zawężać granic, aż do znalezienia czynnika. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Formalny opis problemu Stephena Cooka](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Konstruktywny i praktyczny dowód P = NP miałby skutki wykraczające poza RSA.** Ogólna wydajna metoda wyszukiwania zagroziłaby też innym założeniom klucza publicznego i kluczom symetrycznym, ponieważ kandydujący klucz można łatwo sprawdzić względem znanego tekstu jawnego i szyfrogramu. Sam czas wielomianowy nie określa praktycznego czasu działania przy typowych rozmiarach parametrów. Dowód P ≠ NP wykazałby rozdzielenie w najgorszym przypadku, ale nadal dopuszczałby wydajną faktoryzację lub ataki na konkretne problemy kryptograficzne. Algorytm Shora już pokazuje, że kwantowe zagrożenie dla RSA nie zależy od rozstrzygnięcia tego klasycznego pytania. [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich o złożoności obliczeniowej w kryptografii](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Pierwotna praca Shora](https://arxiv.org/abs/quant-ph/9508027)

**Bezpieczeństwo zależy od inwentaryzacji przekraczającej granice organizacji.** Transakcja biznesowa może przebiegać przez przeglądarki, zarządzane bramy, zewnętrzne SaaS i magazyny danych. Wydania przeglądarek, usług zarządzanych i urządzeń sieciowych mają osobne harmonogramy. Przy każdej granicy zapisuj właściciela i dowody. W umowach z dostawcami uwzględnij terminy odnowienia i wymiany.

**Zwinność algorytmiczna wymaga praktycznej definicji.** Konfigurowalna lista algorytmów pomaga po pojawieniu się nowego prymitywu. Flota nadal potrzebuje przepustowości, bibliotek, kotwic zaufania, monitorowania i procedury odzyskiwania, aby bezpiecznie przeprowadzić zmianę. Zdefiniuj zwinność jako **wykazaną zdolność do testowania, wdrażania, pomiaru i wycofywania nowego zatwierdzonego profilu**. Stare algorytmy zostaw tylko tam, gdzie pozwala polityka, i określ termin zakończenia wyjątków. Flaga funkcji bez dowodów wdrożenia słabo świadczy o gotowości. [Plan przejścia NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Centrum zasobów NSA PQC](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Koncentracja zwiększa pilność, ale nie wymaga pospiesznej wymiany.** Hybrydowe uzgadnianie kluczy zmniejsza ryzyko zaskakującej słabości. Niezależne podejścia matematyczne, takie jak podpisy oparte na funkcjach skrótu, dają obrońcom większy wybór tam, gdzie pozwalają na to polityka i produkt. Jednoczesna zmiana kilku zależności zaufania zwiększa ryzyko awarii. Migruj po zweryfikowanych ścieżkach sieciowych i łańcuchach weryfikacji. Przypisz odpowiedzialność za każdy wyjątek. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Szyfrowanie bankowe nie zostało złamane! - Computerphile" enable="true" >}}

## Plan wdrożenia z mierzalnymi kontrolami

### 1. Zrób inwentaryzację decyzji kryptograficznych

Zapisz **każdy obsługiwany punkt końcowy, klienta, protokół, bibliotekę kryptograficzną, łańcuch certyfikatów, podpisującego, magazyn kluczy, granicę modułu i okres wrażliwości danych**. Uwzględnij zadania poza ruchem interaktywnym, takie jak eksporty wsadowe, konta usługowe, kopie offline, wdrażanie urządzeń i odtwarzanie po awarii. Ustal, kto decyduje o profilu kryptograficznym na każdej ścieżce. Przed zmianą ustawień domyślnych zbierz punkt odniesienia. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15, wytyczne inwentaryzacji i migracji](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Przetestuj hybrydową poufność na kontrolowanej ścieżce

Wybierz jedną usługę z **długo przechowywanym wrażliwym ruchem i kontrolowanymi punktami końcowymi**. Sprawdź, czy reprezentatywny klient i serwer uzgadniają oczekiwaną grupę, a potem skontroluj każdy odcinek TLS. Do tego samego testu dodaj starszego klienta, ograniczone łącze i urządzenie pośredniczące. Zapisz grupę, odsetek powodzeń, 95. percentyl czasu uzgadniania, błędy i zachowanie podczas odzyskiwania. Opisz, co zmierzono i przy jakich wersjach oprogramowania. W razie potrzeby osobno przetestuj zatwierdzoną konfigurację. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Osobno przetestuj zaufanie i podpisywanie

Zbierz listę **podpisujących i weryfikatorów** certyfikatów, oprogramowania, firmware, rozruchu, repozytoriów pakietów i podpisanych wewnętrznie dokumentów. W środowisku testowym sprawdź nowe podpisy na każdym docelowym weryfikatorze, w tym starszym sprzęcie i narzędziach odzyskiwania offline. Przygotuj plan przejścia kluczy, kotwic zaufania i historycznych podpisanych obiektów. W przypadku podpisów opartych na stanowych funkcjach skrótu stosuj odpowiednie wymagania zarządzania stanem lub wybierz zatwierdzoną alternatywę pasującą do przepływu pracy. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Ustal plan odejścia od nieobsługiwanego oprogramowania

Dla każdej nieobsługiwanej zależności śledź **właściciela, termin dostawcy, wpływ na politykę, dane i datę wymiany**. Każdy wyjątek powinien mieć datę wygaśnięcia i mierzalne kryterium zamknięcia. Zakodowana na stałe granica kryptograficzna w produkcie, który będzie działał jeszcze przez lata, wymaga priorytetowego zakupu zamiennika.

| Kontrola migracji | Dowód do zebrania |
|---|---|
| **Interoperacyjność** | Wyniki testów pokazujące wybraną grupę lub podpis dla każdej wymaganej pary partnerów |
| **Wydajność** | Odsetek udanych połączeń, opóźnienie p95, ponowienia, CPU i zachowanie transportu przed zmianą i po niej |
| **Zgodność** | Dokładny aktywny certyfikat, polityka bezpieczeństwa, usługa, środowisko operacyjne i wynik zatwierdzonego trybu |
| **Ciągłość zaufania** | Zweryfikowane rejestrowanie, odnowienie, unieważnianie, odzyskiwanie firmware i wycofywanie zmian |
| **Starsze wyjątki** | Właściciel, dozwolony profil awaryjny, zakres i data wycofania |

**Następny krok:** Wybierz ścieżkę sieciową przenoszącą najdłużej wrażliwe dane. Sprawdź aktywną grupę uzgadniania kluczy na każdym odcinku. Jeśli ścieżka pozostaje klasyczna, ustal, czy pierwszą przeszkodą jest partner, ustawienie produktu, protokół czy wymaganie walidacji. Zaplanuj migrację podpisywania i kotwic zaufania równolegle. Oba plany wymagają dowodów z działającego systemu przed ich zamknięciem.

Wprowadzenie do sprzętu i modelu obliczeń znajdziesz w [przeglądzie komputerów kwantowych i cyberbezpieczeństwa](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Źródła

### Standardy NIST, walidacja i polityka migracji

- [FIPS 203, enkapsulacja kluczy ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, podpisy cyfrowe ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, podpisy cyfrowe SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, wymagania bezpieczeństwa dla modułów kryptograficznych](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, zalecenia dotyczące mechanizmów enkapsulacji kluczy](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Końcowy NIST IR 8547, przejście na standardy kryptografii postkwantowej](https://csrc.nist.gov/pubs/ir/8547/final)
- [Wyszukiwarka walidowanych modułów NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Rozporządzenie wykonawcze 14412, ochrona kraju przed zaawansowanymi atakami kryptograficznymi](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, realizacja migracji do kryptografii postkwantowej](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Standardy internetowe

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, hybrydowa wymiana kluczy w TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, postkwantowe i tradycyjne hybrydowe grupy TLS](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, hybrydowa wymiana kluczy ML-KEM i tradycyjna wymiana SSH](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA w X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA w X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM w X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Sprzęt kwantowy i kryptoanaliza

- [Algorytmy wielomianowe Shora do faktoryzacji i logarytmów dyskretnych](https://arxiv.org/abs/quant-ph/9508027)
- [Szacunek Gidneya dotyczący faktoryzacji RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo i współpracownicy, szacunki zasobów RSA-2048 z kubitami cat](https://arxiv.org/abs/2610.37839v2)
- [Brown i współpracownicy, dekodowanie błędów w czasie rzeczywistym na procesorze kwantowym](https://arxiv.org/abs/2612.02257)
- [Li i współpracownicy, kompilacja wspomagana przez AI do faktoryzacji RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Dalsze materiały wideo

- [Czy AI właśnie złamała szyfrowanie?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Giganci technologiczni i NSA wydają pilne ostrzeżenie o szyfrowaniu: „NIE IGNORUJ TEGO”](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [NSA wydała pilne ostrzeżenie o szyfrowaniu…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Szyfrowanie bankowe nie zostało złamane! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
