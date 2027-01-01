---
title: "CompTIA Network+ N10-009: Diagnozowanie sieci i zakres zmian"
date: 2023-07-27
lastmod: 2027-01-01
toc: true
draft: false
description: "Sprawdź hipotezę, ogranicz naprawę i przetestuj usługę dla użytkowników objętych awarią i grupy kontrolnej."
genre: ["Edukacja informatyczna", "Rozwiązywanie problemów z siecią", "Certyfikacja sieci", "Szkolenie IT", "Sieci komputerowe", "Umiejętności informatyczne", "Wiedza techniczna", "Specjaliści IT", "Koncepcje sieciowe", "Wsparcie sieciowe"]
tags: ["metodologia rozwiązywania problemów z siecią", "problemy z siecią", "Specjaliści IT", "Model OSI", "narzędzia sieciowe", "kroki rozwiązywania problemów", "wydajność sieci", "Umiejętności informatyczne", "rozwiązywanie problemów", "diagnostyka sieci", "dokumentowanie rozwiązywania problemów", "konfiguracja sieci", "współpraca użytkowników", "regulacje rządowe", "standardy branżowe", "PCI DSS", "HIPAA", "RODO", "dokumentacja sieciowa", "ciągłe doskonalenie", "sieciowa baza wiedzy", "funkcjonalność systemu", "środki zapobiegawcze", "optymalizacja wydajności sieci", "narzędzia do rozwiązywania problemów z siecią", "łączność sieciowa", "Szkolenie IT", "proces rozwiązywania problemów z siecią", "techniki rozwiązywania problemów z siecią", "najlepsze praktyki wsparcia sieciowego", "przewodnik rozwiązywania problemów z siecią"]
cover: "/img/cover/An_illustration_depicting_a_network_engineer_u.webp"
coverAlt: "Ilustracja przedstawiająca inżyniera sieciowego używającego szkła powiększającego do analizy połączeń sieciowych i rozwiązywania problemów."
coverCaption: "Uwolnij swoje umiejętności rozwiązywania problemów z siecią"
---

{{< section-alias "click-here-to-return-to-the-network-plus-course-page" >}}

[Wróć do kursu Network+](/network-plus-start)

## Wprowadzenie

Rozwiązywanie problemów z siecią jest kluczową umiejętnością dla profesjonalistów IT w celu identyfikacji i rozwiązywania problemów w sieciach komputerowych. Niezależnie od tego, czy jest to wolne połączenie internetowe, przerwy w sieci, czy problemy z łącznością, **rozwiązywanie problemów z siecią** pozwala na **diagnozowanie** i **naprawianie** tych problemów w skuteczny sposób. W tym artykule omówimy **metodologię** rozwiązywania problemów z siecią, w tym poszczególne kroki i używane narzędzia.

______

## Identyfikacja problemu

Pierwszym krokiem w rozwiązywaniu problemów z siecią jest **identyfikacja problemu**. Obejmuje to **zbieranie informacji**, **pytanie użytkowników** i **określenie objawów**. Aby zebrać informacje, możesz zacząć od zapytania użytkowników o problem, którego doświadczają. Zrozumienie objawów i zakresu problemu ma kluczowe znaczenie dla zawężenia możliwych przyczyn.

Na tym etapie ważne jest, aby udokumentować zebrane informacje, w tym dotknięte urządzenia, konfigurację sieci i wszelkie komunikaty o błędach. **Właściwa dokumentacja** pomaga w utrzymaniu zorganizowanego podejścia i pozwala na **efektywną współpracę** z innymi członkami zespołu lub zewnętrznym wsparciem, jeśli zajdzie taka potrzeba.

______

## Ustalenie teorii prawdopodobnej przyczyny

Po zebraniu niezbędnych informacji, następnym krokiem jest **ustalenie teorii prawdopodobnej przyczyny**. Wiąże się to z rozważeniem wielu podejść i wykorzystaniem **modelu OSI** jako ramy do rozwiązywania problemów.

Model **OSI (współdziałanie systemów otwartych)** to model koncepcyjny, który opisuje, w jaki sposób różne protokoły sieciowe współdziałają i umożliwiają komunikację między urządzeniami. Składa się on z siedmiu warstw: **fizycznej, łącza danych, sieci, transportu, sesji, prezentacji i aplikacji**. Analizując objawy i identyfikując, która warstwa jest dotknięta, można zawęzić potencjalne przyczyny.

Na przykład, jeśli problem jest związany z łącznością internetową, może być spowodowany przez problem w warstwie **Sieci**, taki jak nieprawidłowe adresowanie IP lub problemy z routingiem. Korzystając z modelu OSI, można opracować teorię na temat prawdopodobnej przyczyny i odpowiednio skoncentrować wysiłki związane z rozwiązywaniem problemów.

______

## Przetestuj teorię, aby określić przyczynę

Po ustaleniu teorii prawdopodobnej przyczyny, nadszedł czas na **sprawdzenie teorii** w celu ustalenia rzeczywistej przyczyny problemu. Ten krok obejmuje systematyczne podejście do **potwierdzenia lub ponownego ustalenia** teorii opracowanych w poprzednim kroku.

W zależności od charakteru problemu, możesz użyć różnych **narzędzi do rozwiązywania problemów sieciowych**, aby zebrać więcej informacji i zweryfikować swoje teorie. Narzędzia te mogą obejmować **ping**, **traceroute**, **analizatory sieci** i **skanery portów**. Korzystając z tych narzędzi, można wykonać testy w celu sprawdzenia łączności, przeanalizować ruch sieciowy i zidentyfikować wszelkie anomalie.

Na tym etapie ważne jest, aby **udokumentować swoje ustalenia** i w razie potrzeby zaktualizować teorię prawdopodobnej przyczyny. Dokumentacja ta pomaga w utrzymaniu **bazy wiedzy** na temat kroków rozwiązywania problemów i umożliwia **szybsze rozwiązywanie** podobnych problemów w przyszłości.

______

## Ustalenie planu działania

Mając potwierdzoną teorię przyczyny, następnym krokiem jest **ustalenie planu działania** w celu rozwiązania problemu. Plan ten powinien zawierać niezbędne kroki, procedury i zasoby wymagane do rozwiązania problemu. Ważne jest, aby wziąć pod uwagę **potencjalne skutki** proponowanego rozwiązania dla sieci i jej użytkowników.

W niektórych przypadkach rozwiązanie może wymagać wprowadzenia zmian w konfiguracji, wymiany wadliwego sprzętu lub aktualizacji oprogramowania układowego lub oprogramowania. Kluczowe jest przestrzeganie **najlepszych praktyk** i wszelkich odpowiednich **przepisów rządowych** lub **standardów branżowych** podczas procesu rozwiązywania problemów. Stosuj **PCI DSS** w objętych nim systemach płatności kartą i przestrzegaj obowiązków **HIPAA** lub **RODO** mających zastosowanie do danych. Zapisz wymagane zabezpieczenia i sprawdź je po zmianie. [Wymagania PCI DSS](https://www.pcisecuritystandards.org/standards/pci-dss/) · [Reguła bezpieczeństwa HIPAA](https://www.hhs.gov/hipaa/for-professionals/security/index.html) · [Artykuł 32 RODO](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679)

### Zaplanuj naprawę w ustalonym zakresie i jej wycofanie {#plan-a-scoped-repair}

Zatwierdzony zapis laboratorium pokazuje, że jeden zakres DHCP podaje błędny resolver DNS. Sąsiedni zakres tego samego serwera wciąż podaje zatwierdzony resolver. Dział wsparcia ma zgodę na poprawienie zakresu dotkniętego błędem. Których użytkowników mogłaby dotknąć zmiana całego serwera? Jaki wynik uzasadniłby wycofanie zmiany?

Zapisz poprzednią wartość opcji i zakres dotknięty błędem. Zmień tylko ten zakres. Sprawdź nową dzierżawę, rozwiązywanie nazw i pierwotne zadanie użytkownika. Powtórz test usługi z zakresu niedotkniętego awarią. Jeśli usługa w nim się pogorszy, zatrzymaj pracę i zastosuj zatwierdzone wycofanie. Zapisz oba wyniki przed zamknięciem zgłoszenia.

______

## Wdrożenie rozwiązania lub eskalacja

Po ustaleniu planu działania można przystąpić do **wdrożenia rozwiązania** w oparciu o wybrany sposób działania. Ten krok obejmuje wykonanie niezbędnych kroków w celu naprawienia problemu i przywrócenia normalnej funkcjonalności sieci.

Podczas wdrażania ważne jest **monitorowanie postępów** i sprawdzanie, czy zamierzone zmiany przynoszą oczekiwane rezultaty. Jeśli początkowe rozwiązanie nie zadziała lub napotkasz nieoczekiwane wyzwania, może być konieczne **eskalowanie problemu** do wyższego poziomu wsparcia, takiego jak inżynierowie sieci lub wsparcie dostawcy.

______

## Weryfikacja pełnej funkcjonalności systemu

Po wdrożeniu rozwiązania należy **zweryfikować pełną funkcjonalność systemu**. Ten krok gwarantuje, że problem został rozwiązany, a sieć działa zgodnie z oczekiwaniami. Możesz wykonać testy w celu sprawdzenia poprawności połączenia, sprawdzenia wszelkich pozostałych błędów i oceny ogólnej wydajności sieci.

Dodatkowo, kluczowe jest **wdrożenie środków zapobiegawczych** w celu uniknięcia podobnych problemów w przyszłości. Może to obejmować **aktualizację dokumentacji**, **konfigurację narzędzi monitorujących** lub **edukację użytkowników** w zakresie najlepszych praktyk dotyczących korzystania z sieci i rozwiązywania problemów.

______

## Dokumentowanie ustaleń, działań, wyników i wyciągniętych wniosków

Wreszcie, ważne jest, aby **udokumentować** wszystkie ustalenia, podjęte działania, wyniki i wnioski wyciągnięte z całego procesu rozwiązywania problemów. Dokumentacja ta służy jako **referencja** dla przyszłych scenariuszy rozwiązywania problemów i pomaga w **ciągłym doskonaleniu** operacji sieciowych.

Utrzymując **bazę wiedzy** na temat wcześniejszych problemów i ich rozwiązań, można usprawnić proces rozwiązywania problemów i uniknąć powtarzania tych samych kroków. Dokumentacja umożliwia również efektywne **dzielenie się wiedzą** w zespole i zapewnia zachowanie zbiorowej wiedzy specjalistycznej.

______

## Wnioski

Rozwiązywanie problemów sieciowych to systematyczny proces, który obejmuje identyfikowanie i rozwiązywanie problemów w sieciach komputerowych. Postępując zgodnie z dobrze zdefiniowaną metodologią, specjaliści IT mogą skutecznie diagnozować i naprawiać problemy sieciowe, minimalizując przestoje i zapewniając optymalną wydajność sieci.

Należy pamiętać o zbieraniu informacji, ustalaniu teorii w oparciu o model OSI, testowaniu tych teorii, tworzeniu planu działania, wdrażaniu rozwiązań, weryfikowaniu funkcjonalności systemu i dokumentowaniu całego procesu. Postępując zgodnie z tymi krokami i korzystając z odpowiednich narzędzi, możesz stać się biegłym specjalistą od rozwiązywania problemów z siecią.

## Wybierz punkt rozpoczęcia testów (cel 5.1)

PC-A nie otwiera strony na SRV1. Zapytaj o zmiany, potwierdź objaw i sprawdź proste przyczyny, takie jak odłączony kabel lub literówka w nazwie. Zapisuj niezależne usterki osobno, aby jedna naprawa nie ukryła drugiego problemu.

| Podejście | Pierwsza kontrola | Co wyznacza następny krok? |
|---|---|---|
| **Od dołu** | Sprawdź stan łącza i okablowanie. | Gdy łącze działa, sprawdź dostępowy VLAN i ustawienia IP. |
| **Od góry** | Przeczytaj błąd aplikacji i porównaj żądaną nazwę z oczekiwaną. | Błąd rozwiązywania nazwy wskazuje na ustawienia serwera rozwiązującego nazwy i dostępność DNS. |
| **Dziel i zwyciężaj** | Przetestuj usługę, która na pewno przyjmuje żądania po adresie IP. | Po sukcesie sprawdź rozwiązywanie nazw i ustawienia aplikacji. W przeciwnym razie sprawdź bramę, trasę i reguły filtrowania. |

Nieudany ping ma wiele możliwych przyczyn. Przed uznaniem braku reakcji za dowód przerwanej trasy sprawdź, czy cel zwykle odpowiada na ICMP.

### Zdecyduj, kiedy przekazać sprawę dalej (cel 5.1)

Po przeniesieniu biurek dzwoni dwóch użytkowników. Pierwszy zgłasza zgaszoną kontrolkę łącza. Drugi dociera do aplikacji po adresie, lecz dostaje błąd rozwiązywania nazwy. Utwórz osobne zgłoszenia i w miarę możliwości odtwórz każdy objaw w zatwierdzonym laboratorium.

W pierwszej sprawie sprawny przewód krosowy przywraca łącze, a użytkownik kończy transakcję. Zapisz wymianę, oznacz wadliwy przewód i zaktualizuj plan okablowania. W drugiej skonfigurowany serwer DNS zwraca nieoczekiwaną odpowiedź. Jeśli zmiana strefy przekracza twoje uprawnienia, przekaż sprawę administratorowi DNS. Podaj zapytanie, oczekiwany rekord, uzyskaną odpowiedź, czas i skutki biznesowe. Zamknij sprawę dopiero po wykonaniu pierwotnego zadania przez użytkownika z użyciem nazwy.

## Dalsza nauka

Przejdź do [diagnozowania problemów z połączeniami kablowymi (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) lub wróć do [kursu Network+](/network-plus-start/).

## Laboratorium, etap 27: metoda diagnozowania

Rozbuduj [wspólną topologię kursu](/network-plus-start/#stopniowe-laboratorium-n10-009) w odizolowanej kopii symulatora. Zapisz stan początkowy jako `27-before`.

**Zbuduj i zweryfikuj:** Przygotuj schemat, konfigurację, zapis przechwyconego ruchu, dziennik, zgłoszenie lub protokół testu. Uwzględnij zakres, bezpieczeństwo, stan początkowy, hipotezy, próby, zgodę na zmianę, wycofanie zmiany, weryfikację, potwierdzenie użytkownika, przekazanie sprawy i dokumentację. Powiąż każdą decyzję z R1, R2, SW1, SW2, AP1, SRV1 lub urządzeniem końcowym. Zapisz wyniki oczekiwane i zaobserwowane.

### Wprowadź usterkę i przywróć usługę

Wykorzystaj usterkę wskazaną przez drugą osobę. Najpierw sprawdź błędną hipotezę. Usuń przyczynę potwierdzoną dowodami i przywróć stan początkowy.

### Dokument do oddania i warunek zaliczenia

Oddaj **`27-network-troubleshooting-methodology.md`** z celem, objętymi zmianą węzłami, ryzykiem, sposobem wycofania zmiany oraz dowodami stanu początkowego, usterki, przywrócenia usługi i usunięcia zmian testowych.

**Zaliczenie:** Dokument obejmuje wszystkie tematy, uzasadnia diagnozę i pokazuje przywrócenie usługi oraz usunięcie zmian testowych.

[Poprzedni etap](/network-plus/network-plus-course-network-software-tools-commands/) | [Następny etap (po angielsku)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)

### Powtarzalna procedura i przykład zgłoszenia

Ustaw bramę PC-A na `10.10.10.254`, aby wywołać usterkę laboratoryjną. Porównaj ustawienie ze stanem początkowym. Jeśli test pod adresem IP się nie powiedzie, sprawdź trasę sieciową przed DNS. Przykładowy początek zgłoszenia: `scope PC-A beyond local subnet, safety no production access, baseline gateway 10.10.10.1, direct-IP test failed, observed gateway 10.10.10.254, gateway mismatch supported by ipconfig`. Popraw bramę, sprawdź SRV1 i adres pętli zwrotnej R2, zapisz potwierdzenie użytkownika i przywróć plik początkowy.

### Zdecyduj, czy zamknąć zgłoszenie (cel 5.1)

Skorzystaj z podanych wyników dla symulowanego oddziału. SRV1 obsługuje `portal.lab.example` i zwykle odpowiada na ICMP. Po przywróceniu bramy PC-A na `10.10.10.1`, PC-A łączy się z SRV1 pod adresem `10.10.30.10` i z pętlą zwrotną R2 pod adresem `198.51.100.1`. Użytkownik nadal widzi błąd rozpoznawania nazw. Odnotuj przywrócenie dostępu po IP i pozostaw zgłoszenie otwarte. Porównaj ustawiony serwer DNS i oczekiwany rekord z odpowiedzią. Przekaż sprawę administratorowi DNS, jeśli poprawka wykracza poza twoje uprawnienia.

Administrator DNS poprawia rekord testowy. PC-A znajduje adres SRV1 na podstawie nazwy, a użytkownik kończy pierwotne zadanie. Zapisz wynik i godzinę testu po adresie, poprawną odpowiedź na nazwę, działanie aplikacji i potwierdzenie użytkownika. Zaktualizuj opis stanu początkowego lub alert dotyczący rozbieżności bramy. Zamknij zgłoszenie po zapisaniu dowodów przywrócenia usługi i usunięcia zmian testowych.

### Główne źródło

- [Cele egzaminu CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Aktualne cele egzaminu N10-009 (PDF, 6.0)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
