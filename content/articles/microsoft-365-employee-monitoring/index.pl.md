---
title: "Co pracodawca widzi w Microsoft 365: Teams, pliki i Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Sprawdź, kto widzi obecność w Teams, pliki służbowe, usunięte czaty i prompty Copilot w Microsoft 365 oraz co zmienia się na zarządzanym urządzeniu."
genre: ["Prywatność", "Cyberbezpieczeństwo"]
tags: ["Microsoft 365", "monitorowanie pracowników", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Ilustracja redakcyjna laptopa z osobnymi panelami aktywności, spotkania i dokumentu"
coverCaption: ""
---

Twój pracodawca ma kilka sposobów sprawdzania **aktywności i treści na służbowym koncie Microsoft 365**. Organizator spotkania w Teams może zobaczyć, kiedy do niego dołączysz. Osoba z przypisaną rolą raportowania może zobaczyć liczbę Twoich wiadomości, a specjalista ds. zgodności z odpowiednimi uprawnieniami może pobrać wiadomości zachowane zgodnie z zasadami przechowywania. Każdy widok służy innemu celowi i zależy od tego, **kto ma dostęp, jakie ustawienia obowiązują i jakie dane nadal istnieją**. [Raporty użycia Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Zasady raportowania obecności w Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Kto co widzi w Microsoft 365?

Zacznij od **roli danej osoby i pytania, na które chce odpowiedzieć**. Menedżer, który zorganizował spotkanie, uzyskuje dostęp w ramach roli organizatora. Ten sam menedżer potrzebuje osobnych uprawnień, aby przeglądać raporty użycia z nazwiskami lub wyszukiwać zachowane treści.

| Funkcja Microsoft 365 | Kto zwykle ma dostęp | Co pokazuje funkcja |
|---|---|---|
| **Adoption Score** (wynik adopcji) | Kwalifikujące się role administratora i czytelnika | Wykorzystanie w całej organizacji i opcjonalne zestawienia grupowe |
| **Raporty użycia** | Przypisane role raportowania i kwalifikujące się role administratora | Liczby aktywności i daty ostatniej aktywności, domyślnie z ukrytymi nazwami |
| **Obecność w Teams** | Organizator spotkania i kwalifikujący się współorganizatorzy | Obecność i czas, jeśli pozwalają na to zasady |
| **Viva Insights** | Włączeni menedżerowie i kierownicy | Zagregowane wzorce współpracy z uwzględnieniem progów prywatności |
| **Purview Audit** | Upoważnieni użytkownicy audytu | Rejestry obsługiwanych zdarzeń |
| **Purview eDiscovery** | Upoważnieni badacze | Przeszukiwane treści w zakresie dochodzenia |

*W przypadku konkretnego zdarzenia najpierw ustal, która funkcja utworzyła zapis, zanim wyciągniesz wnioski z liczby, znacznika czasu lub wyniku wyszukiwania.*

## Jak odczytywać aktywność i obecność w Teams

### Adoption Score i raporty użycia z nazwami użytkowników

**Adoption Score** podsumowuje sposób korzystania przez organizację z Microsoft 365. Microsoft obsługuje też opcjonalne raportowanie na poziomie grup, na przykład według działu lub regionu. **Raport Teams User Activity** to osobny raport użycia, który podaje liczbę prywatnych wiadomości czatu, wpisów i odpowiedzi w kanałach, połączeń oraz spotkań dla poszczególnych użytkowników. [Omówienie Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Ustawienia prywatności Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Raport Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft domyślnie ukrywa w raportach użycia **identyfikatory użytkowników, grup i witryn**. Administrator globalny może zmienić to ustawienie. Rola **Usage Summary Reports Reader** nadal otrzymuje podsumowania bez danych użytkowników. Według Microsoft raporty są zazwyczaj dostępne w ciągu 24–72 godzin. [Role raportów użycia i ustawienia prywatności](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Zwróć uwagę na **czas trwania dźwięku** w raporcie Teams. Microsoft definiuje to pole jako czas uczestnictwa w połączeniach lub spotkaniach, podczas których użytkownik wysyłał albo odbierał dźwięk. Wpis 45 minut niewiele mówi o tym, jak długo dana osoba mówiła. [Definicje miar Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Obecność na spotkaniach i jakość połączeń

**Raporty obecności** dotyczą poszczególnych spotkań. Administrator Teams ustala, czy raporty są wyłączone, zawsze włączone czy zależne od organizatora. Gdy raport jest dostępny, dostęp mają organizator i kwalifikujący się współorganizatorzy. [Zasady raportowania obecności na spotkaniu](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Dostęp organizatora i współorganizatora](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Dwa osobne ustawienia zasad określają **uwzględnianie uczestników** i **szczegóły uczestników**. Opcja **Identify me in attendance reports** pozwala uczestnikom zdecydować, czy pojawią się w raporcie, jeśli ich zasady dają im taki wybór. Ustawienie szczegółów określa, czy raport zawiera godzinę dołączenia, opuszczenia i czas trwania, czy tylko listę obecnych. [Opcje zasad obecności](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

W razie problemów z jakością połączenia zespoły wsparcia używają **Call Quality Dashboard**, aby badać szersze trendy jakości, oraz **Call Analytics**, aby diagnozować konkretne połączenia lub spotkania. Dostęp zależy od roli w Teams. Te narzędzia pomagają analizować słabe połączenie. Raport obecności odpowiada na pytanie, kto dołączył do spotkania. [Konfiguracja i role Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Przykład:** W fikcyjnym spotkaniu projektowym raport pokazuje, że uczestnik dołączył o 10:04 i opuścił spotkanie o 10:26. Wiersz zapisuje **22 minuty połączenia** w pokazanej sesji. Aby ustalić, kto przyjął zadanie do wykonania, sprawdź notatki ze spotkania lub rejestr zadań. Raport obecności odpowiada na inne pytanie.

### Co Viva Insights pokazuje menedżerowi

**Viva Insights** pokazuje włączonym menedżerom i kierownikom zagregowane wzorce współpracy, takie jak czas spędzony na spotkaniach. Microsoft rozróżnia **minimalną wielkość zespołu**, która pomaga określić uprawnienia menedżera, oraz **minimalną wielkość grupy**, która ukrywa wyniki dla grup mniejszych od progu w odpowiednich widokach. Microsoft podaje pięć jako wartość minimalną dla tych ustawień i pozwala ustawić wyższe progi. Dostęp menedżera zależy również od konfiguracji. [Ustawienia menedżera Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Ochrona prywatności Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Przykład:** Jeśli organizacja ustawi minimalną wielkość grupy na osiem, a w ciągu tygodnia tylko sześć osób w danej grupie będzie aktywnych w Outlooku i Teams, Viva ukryje wgląd organizacyjny w widokach stosujących ten próg. Zestawienie dla większej aktywnej grupy może być podstawą do rozmowy o powtarzających się spotkaniach. Oceniaj indywidualny wkład na podstawie **wyników pracy i rozmów z pracownikami**.

## Co dzieje się z plikami i usuniętymi wiadomościami?

### Rejestry audytu i przeszukiwane treści

**Microsoft Purview Audit** rejestruje obsługiwane działania. Badacz z uprawnieniami audytowymi może na przykład wyszukać pobranie z SharePoint i sprawdzić zarejestrowaną operację, użytkownika, znacznik czasu oraz element. **eDiscovery** wyszukuje treści, takie jak wiadomości lub dokumenty, w obsługiwanych lokalizacjach. Dostęp zależy od przypisanych uprawnień i zakresu sprawy. [Działania audytowe](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Właściwości rejestru audytu](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [Uprawnienia eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

Domyślny okres dla **Audit (Standard)** wynosi 180 dni. W przypadku **Audit (Premium)** rejestry audytu Exchange Online, SharePoint, OneDrive i Microsoft Entra dla kwalifikujących się użytkowników są domyślnie przechowywane przez rok. Dla pozostałych działań domyślny okres wynosi zazwyczaj 180 dni. Tam, gdzie ma to zastosowanie, pierwszeństwo mają niestandardowe zasady przechowywania audytu. [Zasady przechowywania rejestrów audytu Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Te okresy dotyczą **rejestrów zdarzeń**. Dokument lub czat podlega własnym zasadom przechowywania.

{{< figure src="purview-audit-retention-comparison.webp" alt="Wykres słupkowy porównujący domyślne 180 dni dla Audit Standard z domyślnym rokiem dla kwalifikujących się obciążeń Premium" caption="Obowiązujący okres przechowywania rejestrów audytu zależy od obciążenia, licencji użytkownika i zasad niestandardowych" >}}

### Wersje SharePoint i OneDrive byłego pracownika

**Historia wersji** przechowuje wcześniejsze wersje pliku w granicach limitów SharePoint i OneDrive. Pomaga odpowiedzieć na pytanie: „Co zawierał plik przed tą zmianą?”. **Dziennik audytu** pomaga ustalić: „Które konto wykonało obsługiwaną czynność na tym pliku?”. Dostęp do samego pliku podlega uprawnieniom udostępniania i procedurom administracyjnym. [Limity historii wersji SharePoint i OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Po odejściu pracownika **delegowanie OneDrive** może dać menedżerowi dostęp po usunięciu konta. Microsoft opisuje automatyczne delegowanie wskazanemu menedżerowi jako ustawienie domyślne, gdy jest skonfigurowane, z możliwością wskazania drugiego właściciela. Domyślny okres przechowywania OneDrive po usunięciu konta wynosi 30 dni i można go zmienić. [Przechowywanie i usuwanie danych OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Usunięte czaty Teams

Usunięcie wiadomości usuwa widoczną kopię z Teams. **Zasady przechowywania lub blokada eDiscovery** mogą zachować kopię zgodności, którą upoważnieni badacze nadal mogą znaleźć. Czas jej przechowywania zależy od właściwych zasad lub blokady. Plik udostępniony w Teams ma własny cykl życia w SharePoint lub OneDrive. [Przechowywanie danych Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Wyszukiwanie treści Teams w eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagram pokazujący, że usunięta wiadomość Teams znika z widoku czatu, a blokada zachowuje przeszukiwaną kopię zgodności" >}}

## Kto widzi prompty Microsoft 365 Copilot?

**Microsoft 365 Copilot** respektuje dostęp zalogowanego użytkownika do treści organizacji. Jeśli na przykład projekt zasad w SharePoint został już udostępniony wszystkim w organizacji, Copilot może pokazać go osobie mającej dostęp. Badając nieoczekiwany wynik, sprawdź **kto ma uprawnienia do otwarcia pliku**. [Prywatność danych Microsoft Copilot i uprawnienia dostępu](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Rejestry interakcji Copilot** podlegają osobnym zasadom. Rejestry audytu opisują aktywność i użyte zasoby. Microsoft informuje, że tekst promptów i odpowiedzi jest przechowywany w ukrytym folderze skrzynki pocztowej Exchange użytkownika. Upoważnieni badacze wyszukują kwalifikujące się treści przez eDiscovery. **Zasady przechowywania** określają zachowanie i usuwanie objętych nimi interakcji. [Architektura audytu Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Dane Copilot w eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Zasady przechowywania Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Czy prywatny laptop zmienia to, co widzi pracodawca?

Na prywatnym urządzeniu nadal powstaje **aktywność na koncie służbowym**, gdy się logujesz i korzystasz z Teams, OneDrive lub innych usług służbowych. Dzienniki logowania Microsoft Entra obejmują uwierzytelnianie, w tym użytkownika, aplikację i stan logowania. [Dzienniki logowania Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

**Rejestracja w Intune** ujawnia upoważnionym pracownikom identyfikatory urządzenia, takie jak model i numer seryjny. Microsoft wymienia prywatną historię przeglądania jako informację, której rejestracja nie ujawnia. Opis dotyczy wyłącznie widoczności wynikającej z rejestracji. Więcej o zasadach pracy na prywatnych urządzeniach znajdziesz w [przewodniku po zasadach BYOD](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Widoczność przy rejestracji w Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

Na urządzeniu objętym **Microsoft Defender for Endpoint** analitycy bezpieczeństwa z wymaganymi uprawnieniami mogą widzieć zdarzenia połączeń sieciowych. Udokumentowana tabela `DeviceNetworkEvents` zawiera pole zdalnego adresu URL lub domeny. Zarejestrowane połączenie może pochodzić z aplikacji lub procesu działającego w tle, więc przed uznaniem go za aktywność przeglądania konkretnej osoby sprawdź proces, który je zainicjował. [Pola zdarzeń sieciowych Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Dostęp do Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams cię obserwuje | Oto, co widzi" enable="true" >}}

## O co zapytać dział IT lub HR?

1. **Znajdź informację o prywatności w miejscu pracy.** Zapytaj, które usługi Microsoft 365 i narzędzia urządzeń zbierają dane, do czego organizacja ich używa i kto widzi zapisy z nazwiskami.
2. **Zapytaj o konkretne działanie.** W przypadku spotkania Teams sprawdź zasady obecności i dostęp organizatora. Przy usuniętym czacie lub interakcji z Copilot zapytaj o przechowywanie i blokady.
3. **Osobno sprawdź rejestrację urządzenia.** Jeśli urządzenie jest zarejestrowane w Intune, otwórz **Company Portal → Device Details**, aby sprawdzić, jak organizacja je klasyfikuje. Zapytaj też dział IT o stosowane narzędzia zabezpieczeń i profile służbowe.
4. **Jako menedżer zacznij od decyzji.** Użyj widoku z najmniejszą ilością szczegółów, który wystarczy do rozwiązania problemu. Na przykład sprawdź, czy powtarzające się spotkania zajmują zespołowi więcej czasu, niż oczekiwano, zanim poprosisz o imienne dane obecności.

W przypadku miejsc pracy w Wielkiej Brytanii **Information Commissioner’s Office** omawia podstawę prawną, przejrzystość, konieczność i proporcjonalność w wytycznych dotyczących monitorowania pracowników. Microsoft udostępnia też organizacjom **wytyczne do oceny skutków dla ochrony danych przy wdrażaniu i używaniu Office 365**. Zacznij od zasad i powiadomień obowiązujących w Twoim miejscu pracy. [Wytyczne ICO dotyczące monitorowania pracowników](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Wytyczne Microsoft dla administratorów danych Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Zapytaj o nazwę raportu lub zasady**, gdy ktoś mówi, że Microsoft 365 śledzi daną aktywność. Odpowiedź wskaże role z dostępem, to, co mierzy zapis, oraz czy organizacja nadal przechowuje źródłową treść.

## Źródła

- [Raporty Microsoft 365 i ustawienia prywatności identyfikatorów](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Zasady obecności i zaangażowania w Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Ochrona prywatności Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) i [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Dane, prywatność i bezpieczeństwo Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Ochrona danych i monitorowanie pracowników, Information Commissioner’s Office w Wielkiej Brytanii](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams cię obserwuje | Oto, co widzi, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
