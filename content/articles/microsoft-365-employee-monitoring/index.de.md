---
title: "Was Ihr Arbeitgeber in Microsoft 365 sieht: Teams, Dateien und Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Erfahren Sie, wer Teams-Teilnahmen, Arbeitsdateien, gelöschte Chats und Copilot-Prompts in Microsoft 365 sieht und was sich auf einem verwalteten Gerät ändert."
genre: ["Datenschutz", "Cybersicherheit"]
tags: ["Microsoft 365", "Mitarbeiterüberwachung", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Redaktionelle Illustration eines Laptops mit getrennten Bereichen für Aktivitäten, Besprechungen und Dokumente"
coverCaption: ""
---

Ihr Arbeitgeber hat mehrere Möglichkeiten, **Aktivitäten und Inhalte in Ihrem geschäftlichen Microsoft-365-Konto** einzusehen. Ein Organisator in Teams sieht möglicherweise, wann Sie an einer Besprechung teilgenommen haben. Eine Person mit einer zugewiesenen Berichtsrolle sieht unter Umständen die Anzahl Ihrer Nachrichten. Ein Compliance-Ermittler mit den erforderlichen Berechtigungen kann Nachrichten abrufen, die gemäß einer Aufbewahrungsrichtlinie gespeichert wurden. Jede Ansicht dient einem anderen Zweck und hängt davon ab, **wer Zugriff hat, welche Einstellungen gelten und welche Daten noch vorhanden sind**. [Microsoft-365-Nutzungsberichte](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Teams-Richtlinie für Anwesenheitsberichte](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Wer sieht was in Microsoft 365?

Beginnen Sie mit **der Rolle der Person und der Frage, die sie beantworten möchte**. Ein Manager, der eine Besprechung organisiert hat, erhält über seine Organisatorrolle Zugriff. Für benannte Nutzungsberichte oder die Suche nach aufbewahrten Inhalten benötigt derselbe Manager gesonderte Berechtigungen.

| Microsoft-365-Funktion | Wer hat üblicherweise Zugriff? | Was zeigt die Funktion? |
|---|---|---|
| **Adoption Score** (Nutzungsbewertung) | Berechtigte Administrator- und Leseberechtigungsrollen | Nutzung auf Organisationsebene und optionale Gruppenaggregate |
| **Nutzungsberichte** | Zugewiesene Berichtsrollen und berechtigte Administratorrollen | Aktivitätszahlen und Datum der letzten Aktivität, Namen standardmäßig ausgeblendet |
| **Teams-Anwesenheit** | Besprechungsorganisator und berechtigte Mitorganisatoren | Anwesenheit und Zeitangaben, soweit die Richtlinie dies zulässt |
| **Viva Insights** | Aktivierte Manager und Führungskräfte | Aggregierte Muster der Zusammenarbeit, vorbehaltlich Datenschutzschwellen |
| **Purview Audit** | Autorisierte Auditbenutzer | Aufzeichnungen unterstützter Ereignisse |
| **Purview eDiscovery** | Autorisierte Ermittler | Durchsuchbare Inhalte innerhalb des Untersuchungsumfangs |

*Fragen Sie bei einem konkreten Vorfall zuerst, welche Funktion den Datensatz erstellt hat, bevor Sie aus einer Zahl, einem Zeitstempel oder einem Suchergebnis Schlüsse ziehen.*

## Teams-Aktivitäten und Anwesenheit richtig einordnen

### Adoption Score und benannte Nutzungsberichte

Der **Adoption Score** fasst zusammen, wie eine Organisation Microsoft 365 nutzt. Microsoft unterstützt auch optionale Berichte auf Gruppenebene, etwa nach Abteilung oder Region. Der **Teams User Activity-Bericht** ist ein separater Nutzungsbericht mit benutzerbezogenen Zahlen zu privaten Chatnachrichten, Kanalbeiträgen und Antworten, Anrufen und Besprechungen. [Überblick zum Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Datenschutzeinstellungen des Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Teams User Activity-Bericht](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft blendet **Benutzer-, Gruppen- und Standortkennungen** in Nutzungsberichten standardmäßig aus. Ein globaler Administrator kann die Einstellung ändern. Die Rolle **Usage Summary Reports Reader** erhält weiterhin Zusammenfassungen ohne Benutzerdetails. Laut Microsoft sind Berichte üblicherweise innerhalb von 24 bis 72 Stunden verfügbar. [Rollen und Datenschutzeinstellungen für Nutzungsberichte](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Achten Sie im Teams-Bericht auf die **Audiodauer**. Microsoft definiert das Feld als Teilnahmezeit bei Anrufen oder Besprechungen, in denen der Benutzer Audio gesendet oder empfangen hat. Ein Eintrag von 45 Minuten sagt wenig darüber aus, wie lange eine Person gesprochen hat. [Definitionen der Teams-Messwerte](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Besprechungsanwesenheit und Anrufqualität

**Anwesenheitsberichte** beziehen sich auf einzelne Besprechungen. Ein Teams-Administrator legt fest, ob Berichte ausgeschaltet, immer eingeschaltet oder dem Organisator überlassen sind. Wenn ein Bericht verfügbar ist, können der Organisator und berechtigte Mitorganisatoren darauf zugreifen. [Richtlinie für Besprechungsanwesenheit](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Zugriff für Organisatoren und Mitorganisatoren](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Zwei getrennte Richtlinieneinstellungen regeln **die Aufnahme von Teilnehmern** und **die Angaben zu Teilnehmern**. Mit **Identify me in attendance reports** entscheiden Teilnehmer, ob sie erscheinen, sofern ihre Richtlinie ihnen diese Wahl lässt. Die Einstellung für Details bestimmt, ob der Bericht Beitrittszeit, Verlassenszeit und Dauer oder nur die anwesenden Personen enthält. [Optionen der Anwesenheitsrichtlinie](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

Bei einem abgehackten Gespräch verwenden Supportteams das **Call Quality Dashboard**, um übergreifende Qualitätstrends zu untersuchen, und **Call Analytics**, um einzelne Anrufe oder Besprechungen zu diagnostizieren. Der Zugriff hängt von der Teams-Rolle ab. Diese Werkzeuge helfen bei der Untersuchung einer schlechten Verbindung. Der Anwesenheitsbericht zeigt dagegen, wer an der Besprechung teilgenommen hat. [Einrichtung und Rollen des Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Beispiel:** Bei einer fiktiven Projektbesprechung zeigt ein Bericht, dass ein Teilnehmer um 10:04 Uhr beigetreten ist und die Besprechung um 10:26 Uhr verlassen hat. Die Zeile erfasst **22 Minuten Verbindungszeit** für die angezeigte Sitzung. Prüfen Sie die Besprechungsnotizen oder Aufgabenliste, um festzustellen, wer die Folgeaufgabe übernommen hat. Der Anwesenheitsbericht beantwortet eine andere Frage.

### Was Viva Insights einem Manager zeigt

**Viva Insights** zeigt aktivierten Managern und Führungskräften aggregierte Muster der Zusammenarbeit, etwa die Zeit in Besprechungen. Microsoft unterscheidet zwischen der **Mindestteamgröße**, die zur Bestimmung der Managerberechtigung beiträgt, und der **Mindestgruppengröße**, unterhalb derer Ergebnisse in entsprechenden Ansichten unterdrückt werden. Microsoft nennt fünf als Mindestwert für diese Einstellungen und lässt höhere Schwellen zu. Der Zugriff für Manager hängt auch von der Konfiguration ab. [Manager-Einstellungen von Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Datenschutzmaßnahmen von Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Beispiel:** Wenn die Organisation eine Mindestgruppengröße von acht festlegt und in einer Gruppe während einer Woche nur sechs Personen in Outlook und Teams aktiv sind, unterdrückt Viva die organisationsbezogene Erkenntnis in Ansichten, für die der Schwellenwert gilt. Ein Aggregat für eine größere aktive Gruppe könnte ein Gespräch über wiederkehrende Besprechungen unterstützen. Bewerten Sie individuelle Beiträge anhand von **Arbeitsergebnissen und Gesprächen mit Mitarbeitern**.

## Was geschieht mit Dateien und gelöschten Nachrichten?

### Auditprotokolle und durchsuchbare Inhalte

**Microsoft Purview Audit** erfasst unterstützte Aktionen. Ein Ermittler mit Auditberechtigungen kann beispielsweise nach einem SharePoint-Download suchen und den protokollierten Vorgang, Benutzer, Zeitstempel und das Element prüfen. **eDiscovery** durchsucht Inhalte wie Nachrichten oder Dokumente an unterstützten Speicherorten. Der Zugriff hängt von den zugewiesenen Berechtigungen und dem Umfang des Falls ab. [Auditaktivitäten](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Eigenschaften von Auditdatensätzen](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [eDiscovery-Berechtigungen](https://learn.microsoft.com/en-us/purview/edisc-permissions)

Die Standardeinstellung von **Audit (Standard)** beträgt 180 Tage. Bei **Audit (Premium)** gilt für berechtigte Benutzer eine einjährige Standardaufbewahrung der Auditdatensätze für Exchange Online, SharePoint, OneDrive und Microsoft Entra. Für andere Aktivitäten sind standardmäßig in der Regel 180 Tage vorgesehen. Soweit zutreffend haben benutzerdefinierte Aufbewahrungsrichtlinien für Audits Vorrang. [Aufbewahrungsrichtlinien für Purview-Audits](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Diese Zeiträume gelten für **Ereignisdatensätze**. Für das zugrunde liegende Dokument oder den Chat gelten eigene Regeln.

{{< figure src="purview-audit-retention-comparison.webp" alt="Balkendiagramm zum Vergleich der 180-tägigen Standardeinstellung von Audit Standard mit der einjährigen Standardeinstellung für berechtigte Workloads in Premium" caption="Workload, Benutzerlizenz und benutzerdefinierte Richtlinien bestimmen die geltende Aufbewahrungsdauer für Auditdatensätze" >}}

### SharePoint-Versionen und das OneDrive eines ehemaligen Mitarbeiters

Der **Versionsverlauf** speichert frühere Dateiversionen innerhalb der Versionsgrenzen von SharePoint und OneDrive. Er hilft bei der Frage: „Was stand vor dieser Änderung in der Datei?“ Das **Auditprotokoll** hilft bei der Frage: „Welches Konto hat eine unterstützte Aktion an dieser Datei ausgeführt?“ Der Zugriff auf die Datei selbst richtet sich nach den Freigabeberechtigungen und Verwaltungsverfahren. [Grenzen des Versionsverlaufs von SharePoint und OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Wenn ein Mitarbeiter das Unternehmen verlässt, kann die **OneDrive-Delegierung** dem Manager nach dem Löschen des Kontos Zugriff geben. Microsoft beschreibt die automatische Delegierung an den aufgeführten Manager als Standardeinstellung, sofern sie konfiguriert ist, und bietet eine Option für einen zweiten Besitzer. Die standardmäßige OneDrive-Aufbewahrungsdauer nach dem Löschen eines Kontos beträgt 30 Tage und lässt sich anpassen. [Aufbewahrung und Löschung in OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Gelöschte Teams-Chats

Durch das Löschen einer Nachricht wird die sichtbare Kopie aus Teams entfernt. Eine **Aufbewahrungsrichtlinie oder eDiscovery-Sperre** kann eine Compliancekopie erhalten, die autorisierte Ermittler weiterhin finden können. Wie lange die Kopie erhalten bleibt, hängt von der geltenden Richtlinie oder Sperre ab. Eine in Teams freigegebene Datei hat ihren eigenen Lebenszyklus in SharePoint oder OneDrive. [Aufbewahrung für Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Teams-Inhalte in eDiscovery finden](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagramm: Eine gelöschte Teams-Nachricht verschwindet aus der Chatansicht, während eine Sperre eine durchsuchbare Compliancekopie erhält" >}}

## Wer sieht Microsoft-365-Copilot-Prompts?

**Microsoft 365 Copilot** berücksichtigt den Zugriff des angemeldeten Benutzers auf Organisationsinhalte. Wenn beispielsweise ein Richtlinienentwurf in SharePoint bereits für alle in der Organisation freigegeben ist, kann Copilot ihn einer zugriffsberechtigten Person anzeigen. Prüfen Sie bei einem unerwarteten Ergebnis, **wer die Datei öffnen darf**. [Datenschutz und Zugriffsberechtigungen für Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

Für **Copilot-Interaktionsdatensätze** gelten gesonderte Regeln. Auditdatensätze beschreiben Aktivitäten und aufgerufene Ressourcen. Microsoft gibt an, dass Prompt- und Antworttexte in einem verborgenen Ordner im Exchange-Postfach des Benutzers gespeichert werden. Autorisierte Ermittler suchen über eDiscovery nach geeigneten Inhalten. **Aufbewahrungsrichtlinien** regeln die Speicherung und Löschung der erfassten Interaktionen. [Copilot-Auditarchitektur](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Copilot-Daten in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Copilot-Aufbewahrungsrichtlinien](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Ändert ein privater Laptop, was Ihr Arbeitgeber sieht?

Auch ein privates Gerät erzeugt **Aktivitäten im geschäftlichen Konto**, wenn Sie sich anmelden und Teams, OneDrive oder andere Arbeitsdienste verwenden. Microsoft-Entra-Anmeldeprotokolle erfassen die Authentifizierung, darunter Benutzer, Anwendung und Anmeldestatus. [Microsoft-Entra-Anmeldeprotokolle](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

Bei der **Intune-Registrierung** sehen autorisierte Mitarbeiter Gerätekennungen wie Modell und Seriennummer. Laut Microsoft gehört der persönliche Browserverlauf nicht zu den durch die Registrierung offengelegten Informationen. Das beschreibt nur die Sichtbarkeit durch die Registrierung. Weitere Informationen zu Arbeitsplatzrichtlinien für private Geräte finden Sie im [Leitfaden zu Richtlinien für private Geräte](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Sichtbarkeit bei der Intune-Registrierung](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

Auf einem von **Microsoft Defender for Endpoint** erfassten Endgerät sehen Sicherheitsanalysten mit den erforderlichen Berechtigungen möglicherweise Netzwerkverbindungsereignisse. Die dokumentierte Tabelle `DeviceNetworkEvents` enthält ein Feld für eine externe URL oder Domäne. Eine erfasste Verbindung kann von einer Anwendung oder einem Hintergrundprozess stammen. Prüfen Sie deshalb den auslösenden Prozess, bevor Sie die Verbindung als Browserverhalten einer Person einordnen. [Felder für Defender-Netzwerkereignisse](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Zugriff auf Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams beobachtet Sie | Das wird angezeigt" enable="true" >}}

## Was sollten Sie IT oder HR fragen?

1. **Suchen Sie die Datenschutzhinweise Ihres Arbeitgebers.** Fragen Sie, welche Microsoft-365-Dienste und Gerätetools Daten erfassen, wofür die Organisation sie verwendet und wer benannte Datensätze sehen kann.
2. **Fragen Sie nach der konkreten Aktion.** Prüfen Sie bei einer Teams-Besprechung die Anwesenheitsrichtlinie und den Zugriff des Organisators. Fragen Sie bei einem gelöschten Chat oder einer Copilot-Interaktion nach Aufbewahrung und Sperren.
3. **Prüfen Sie die Geräteregistrierung getrennt.** Öffnen Sie bei einem in Intune registrierten Gerät **Company Portal → Device Details**, um zu prüfen, wie die Organisation das Gerät einstuft. Fragen Sie IT auch, welche Sicherheitstools oder Arbeitsprofile gelten.
4. **Beginnen Sie als Manager mit der anstehenden Entscheidung.** Verwenden Sie die Detailstufe, die für das Problem ausreicht. Prüfen Sie etwa, ob wiederkehrende Besprechungen mehr Teamzeit als erwartet beanspruchen, bevor Sie benannte Anwesenheitsdaten anfordern.

Für Arbeitsplätze im Vereinigten Königreich erläutert das **Information Commissioner’s Office** in seinen Leitlinien zur Mitarbeiterüberwachung Rechtsgrundlage, Transparenz, Erforderlichkeit und Verhältnismäßigkeit. Microsoft bietet Organisationen außerdem **Leitlinien zu Datenschutz-Folgenabschätzungen für Office 365**, wenn sie den Einsatz des Dienstes bewerten. Prüfen Sie zuerst die Regeln und Hinweise an Ihrem Arbeitsplatz. [ICO-Leitlinien zur Mitarbeiterüberwachung](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Microsoft-Leitlinien für Verantwortliche von Office-365-Daten](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Fragen Sie nach dem Namen des Berichts oder der Richtlinie**, wenn jemand behauptet, Microsoft 365 zeichne eine Aktivität auf. Die Antwort zeigt, welche Rollen Zugriff haben, was der Datensatz misst und ob die Organisation die zugrunde liegenden Inhalte noch aufbewahrt.

## Quellen

- [Microsoft-365-Berichte und Datenschutzeinstellungen für Kennungen](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Richtlinie für Anwesenheit und Beteiligung in Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Datenschutzmaßnahmen von Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) und [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Daten, Datenschutz und Sicherheit von Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Datenschutz und Mitarbeiterüberwachung, britisches Information Commissioner’s Office](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams beobachtet Sie | Das wird angezeigt, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
