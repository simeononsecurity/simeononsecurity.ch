---
title: "Wat je werkgever ziet in Microsoft 365: Teams, bestanden en Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Ontdek wie in Microsoft 365 Teams-deelname, werkbestanden, verwijderde chats en Copilot-prompts ziet, en wat er verandert op een beheerd apparaat."
genre: ["Privacy", "Cyberbeveiliging"]
tags: ["Microsoft 365", "werknemersmonitoring", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Redactionele illustratie van een laptop met afzonderlijke panelen voor activiteit, vergaderingen en documenten"
coverCaption: ""
---

Je werkgever heeft verschillende manieren om **activiteit en inhoud in je Microsoft 365-werkaccount** te bekijken. Een Teams-organisator ziet mogelijk wanneer je aan een vergadering deelnam. Iemand met een toegewezen rapportagerol kan mogelijk je berichtaantallen zien, en een compliance-onderzoeker met de juiste machtigingen kan berichten ophalen die onder een bewaarbeleid zijn bewaard. Elk overzicht dient een ander doel en hangt af van **wie toegang heeft, welke instellingen gelden en welke gegevens nog bestaan**. [Microsoft 365-gebruiksrapporten](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Teams-beleid voor aanwezigheid](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Wie ziet wat in Microsoft 365?

Begin met **de rol van de persoon en de vraag die diegene probeert te beantwoorden**. Een manager die een vergadering heeft georganiseerd, krijgt toegang via de rol van organisator. Diezelfde manager heeft aparte machtigingen nodig om rapporten met benoemde gebruikers te bekijken of bewaarde inhoud te doorzoeken.

| Microsoft 365-functie | Wie doorgaans toegang heeft | Wat de functie toont |
|---|---|---|
| **Adoption Score** (adoptiescore) | In aanmerking komende beheerders- en lezersrollen | Adoptie op organisatieniveau en optionele groepsaggregaten |
| **Gebruiksrapporten** | Toegewezen rapportage- en in aanmerking komende beheerdersrollen | Activiteitsaantallen en datums van laatste activiteit, standaard zonder zichtbare namen |
| **Teams-aanwezigheid** | Vergaderorganisator en in aanmerking komende medeorganisatoren | Aanwezigheid en tijdstippen wanneer het beleid dit toestaat |
| **Viva Insights** | Ingeschakelde managers en leidinggevenden | Geaggregeerde samenwerkingspatronen, afhankelijk van privacydrempels |
| **Purview Audit** | Bevoegde auditgebruikers | Registraties van ondersteunde gebeurtenissen |
| **Purview eDiscovery** | Bevoegde onderzoekers | Doorzoekbare inhoud binnen de reikwijdte van het onderzoek |

*Vraag bij een specifiek incident welke functie de registratie heeft gemaakt voordat je conclusies trekt uit een aantal, tijdstip of zoekresultaat.*

## Teams-activiteit en aanwezigheid begrijpen

### Adoption Score en gebruiksrapporten met gebruikersnamen

**Adoption Score** vat samen hoe een organisatie Microsoft 365 gebruikt. Microsoft ondersteunt ook optionele rapportage op groepsniveau, bijvoorbeeld per afdeling of regio. Het **Teams User Activity-rapport** is een afzonderlijk gebruiksrapport met aantallen per gebruiker voor privéchatberichten, kanaalberichten en antwoorden, oproepen en vergaderingen. [Overzicht van Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Privacyinstellingen van Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Teams User Activity-rapport](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft verbergt **gebruikers-, groeps- en site-identificatiegegevens** standaard in gebruiksrapporten. Een globale beheerder kan deze instelling wijzigen. De rol **Usage Summary Reports Reader** krijgt samenvattingen zonder gebruikersgegevens. Microsoft geeft aan dat rapporten doorgaans binnen 24 tot 72 uur beschikbaar zijn. [Rollen en privacyinstellingen voor gebruiksrapporten](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Let op de **audiotijd** in het Teams-rapport. Microsoft definieert dit veld als de deelnameperiode aan oproepen of vergaderingen waarin de gebruiker audio heeft verzonden of ontvangen. Een vermelding van 45 minuten zegt weinig over hoe lang iemand sprak. [Definities van Teams-statistieken](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Vergaderingsaanwezigheid en gesprekskwaliteit

**Aanwezigheidsrapporten** zijn afkomstig van afzonderlijke vergaderingen. Een Teams-beheerder stelt in of rapporten uitstaan, altijd aanstaan of aan de organisator worden overgelaten. Als een rapport beschikbaar is, hebben de organisator en in aanmerking komende medeorganisatoren toegang. [Beleid voor vergaderingsaanwezigheid](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Toegang voor organisatoren en medeorganisatoren](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Twee afzonderlijke beleidsinstellingen bepalen **wie als aanwezige wordt opgenomen** en **welke aanwezigheidsgegevens worden getoond**. Met **Identify me in attendance reports** kiezen deelnemers of ze verschijnen wanneer hun beleid die keuze toestaat. De instelling voor details bepaalt of het rapport de aankomsttijd, vertrektijd en duur vermeldt, of alleen wie aanwezig was. [Opties voor aanwezigheidsbeleid](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

Bij een haperend gesprek gebruiken supportteams het **Call Quality Dashboard** om bredere kwaliteitstrends te onderzoeken en **Call Analytics** om afzonderlijke oproepen of vergaderingen te diagnosticeren. De toegang hangt af van de Teams-rol. Deze hulpmiddelen helpen een slechte verbinding te onderzoeken. Het aanwezigheidsrapport laat zien wie aan de vergadering deelnam. [Instellen van Call Quality Dashboard en rollen](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Voorbeeld:** In een fictieve projectvergadering laat een rapport zien dat een deelnemer om 10:04 uur deelnam en om 10:26 uur vertrok. De regel registreert **22 minuten verbindingstijd** voor de getoonde sessie. Controleer de vergadernotities of taakregistratie om vast te stellen wie het vervolgwerk op zich nam. Het aanwezigheidsrapport beantwoordt een andere vraag.

### Wat Viva Insights een manager laat zien

**Viva Insights** toont ingeschakelde managers en leidinggevenden geaggregeerde samenwerkingspatronen, zoals de tijd die aan vergaderingen wordt besteed. Microsoft maakt onderscheid tussen **minimale teamgrootte**, die bepaalt of een manager in aanmerking komt, en **minimale groepsgrootte**, die resultaten onder de drempel in toepasselijke weergaven verbergt. Microsoft documenteert vijf als minimum voor deze instellingen en staat hogere drempels toe. Toegang voor managers hangt ook af van de configuratie. [Managerinstellingen van Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Privacybescherming van Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Voorbeeld:** Als de organisatie de minimale groepsgrootte op acht zet en in een groep gedurende een week slechts zes mensen actief zijn in Outlook en Teams, verbergt Viva het organisatie-inzicht in weergaven die deze drempel gebruiken. Een aggregaat voor een grotere actieve groep kan aanleiding geven tot een gesprek over terugkerende vergaderingen. Beoordeel individuele bijdragen aan de hand van **werkresultaten en gesprekken met medewerkers**.

## Wat gebeurt er met bestanden en verwijderde berichten?

### Auditregistraties en doorzoekbare inhoud

**Microsoft Purview Audit** registreert ondersteunde acties. Een onderzoeker met auditmachtigingen kan bijvoorbeeld zoeken naar een SharePoint-download en de vastgelegde bewerking, gebruiker, tijdstempel en het item controleren. **eDiscovery** doorzoekt inhoud, zoals berichten of documenten, op ondersteunde locaties. Toegang hangt af van toegewezen machtigingen en de reikwijdte van de zaak. [Auditactiviteiten](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Eigenschappen van auditregistraties](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [eDiscovery-machtigingen](https://learn.microsoft.com/en-us/purview/edisc-permissions)

De standaard voor **Audit (Standard)** is 180 dagen. Met **Audit (Premium)** geldt voor auditregistraties van Exchange Online, SharePoint, OneDrive en Microsoft Entra van daarvoor in aanmerking komende gebruikers standaard een jaar. Voor andere activiteiten geldt doorgaans een standaardperiode van 180 dagen. Waar van toepassing hebben aangepaste bewaarbeleidsregels voor auditregistraties voorrang. [Bewaarbeleid voor Purview-auditregistraties](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Deze perioden gelden voor **gebeurtenisregistraties**. Het document of de chat zelf volgt eigen bewaarbeleidsregels.

{{< figure src="purview-audit-retention-comparison.webp" alt="Staafdiagram dat de standaardperiode van 180 dagen voor Audit Standard vergelijkt met de standaardperiode van één jaar voor in aanmerking komende workloads in Premium" caption="De workload, gebruikerslicentie en aangepaste beleidsregels bepalen welke bewaartermijn voor auditregistraties geldt" >}}

### SharePoint-versies en OneDrive van een voormalige medewerker

**Versiegeschiedenis** bewaart eerdere versies van een bestand binnen de versiebeperkingen van SharePoint en OneDrive. Daarmee kun je de vraag beantwoorden: “Wat stond er in het bestand vóór deze wijziging?” Het **auditlogboek** helpt beantwoorden: “Welk account voerde een ondersteunde actie op dit bestand uit?” Toegang tot het bestand zelf volgt de deelmachtigingen en administratieve procedures. [Limieten voor versiegeschiedenis van SharePoint en OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Als een medewerker vertrekt, geeft **OneDrive-delegatie** de manager mogelijk toegang nadat het account is verwijderd. Microsoft documenteert dat het account standaard automatisch aan de vermelde manager wordt gedelegeerd wanneer dit is geconfigureerd, met een optie voor een tweede eigenaar. De standaardbewaartermijn van OneDrive na verwijdering van een account is 30 dagen en kan worden aangepast. [Bewaren en verwijderen in OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Verwijderde Teams-chats

Door een bericht te verwijderen, verdwijnt de zichtbare kopie uit Teams. Een **bewaarbeleid of eDiscovery-bewaring** kan een compliancekopie behouden die bevoegde onderzoekers nog kunnen vinden. Hoe lang de kopie blijft bestaan, hangt af van het toepasselijke beleid of de bewaring. Een bestand dat in Teams is gedeeld, volgt een eigen levenscyclus in SharePoint of OneDrive. [Bewaren van Teams-gegevens](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Teams-inhoud vinden met eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagram waarin een verwijderd Teams-bericht uit de chatweergave verdwijnt terwijl een bewaring een doorzoekbare compliancekopie behoudt" >}}

## Wie ziet Microsoft 365 Copilot-prompts?

**Microsoft 365 Copilot** volgt de toegang van de aangemelde gebruiker tot organisatie-inhoud. Als een concept van een SharePoint-beleid bijvoorbeeld al met iedereen in de organisatie is gedeeld, kan Copilot het tonen aan iemand die er toegang toe heeft. Controleer **wie het bestand mag openen** wanneer je een onverwacht resultaat onderzoekt. [Gegevensprivacy en toegangsrechten van Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Copilot-interactieregistraties** volgen afzonderlijke regels. Auditregistraties beschrijven activiteit en geraadpleegde bronnen. Volgens Microsoft wordt de tekst van prompts en antwoorden opgeslagen in een verborgen map in de Exchange-postbus van de gebruiker. Bevoegde onderzoekers zoeken daar via eDiscovery naar in aanmerking komende inhoud. **Bewaarbeleid** bepaalt hoe gedekte interacties worden bewaard en verwijderd. [Controlearchitectuur van Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Copilot-gegevens in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Bewaarbeleid voor Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Verandert een persoonlijke laptop wat je werkgever ziet?

Ook op een persoonlijk apparaat ontstaat **activiteit op je werkaccount** wanneer je je aanmeldt en Teams, OneDrive of andere werkdiensten gebruikt. Aanmeldingslogboeken van Microsoft Entra bevatten gegevens over verificatie, waaronder de gebruiker, toepassing en status van de aanmelding. [Aanmeldingslogboeken van Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

Bij **Intune-inschrijving** zijn apparaatkenmerken zoals het model en serienummer zichtbaar voor bevoegde medewerkers. Microsoft vermeldt dat persoonlijke browsegeschiedenis niet zichtbaar is via inschrijving. Dit beschrijft alleen wat de inschrijving zichtbaar maakt. Lees voor meer over werkplekbeleid voor persoonlijke apparaten de [gids voor beleid voor eigen apparaten](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Zichtbaarheid bij Intune-inschrijving](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

Op een apparaat met **Microsoft Defender for Endpoint** kunnen beveiligingsanalisten met de juiste machtigingen netwerkverbindingsgebeurtenissen zien. De gedocumenteerde tabel `DeviceNetworkEvents` bevat een veld voor een externe URL of domeinnaam. Een geregistreerde verbinding kan afkomstig zijn van een toepassing of achtergrondproces. Controleer daarom het startende proces voordat je de verbinding als browseactiviteit van een persoon uitlegt. [Velden voor Defender-netwerkgebeurtenissen](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Toegang tot Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams houdt je in de gaten | Dit is wat ze zien" enable="true" >}}

## Wat kun je aan IT of HR vragen?

1. **Zoek het privacybeleid van je werkplek.** Vraag welke Microsoft 365-diensten en apparaathulpmiddelen gegevens verzamelen, waarvoor de organisatie die gebruikt en wie benoemde registraties kan zien.
2. **Vraag naar de specifieke actie.** Controleer bij een Teams-vergadering het aanwezigheidsbeleid en de toegang van de organisator. Vraag bij een verwijderde chat of Copilot-interactie naar bewaartermijnen en bewaringsmaatregelen.
3. **Controleer apparaatinschrijving afzonderlijk.** Als het apparaat bij Intune is ingeschreven, open dan **Company Portal → Device Details** om te zien hoe de organisatie het apparaat classificeert. Vraag IT ook welke beveiligingshulpmiddelen of werkprofielen gelden.
4. **Begin als manager bij de beslissing.** Gebruik de minst gedetailleerde weergave die bij het probleem past. Controleer bijvoorbeeld eerst of terugkerende vergaderingen meer teamtijd kosten dan verwacht voordat je aanwezigheidsgegevens op naam opvraagt.

Voor werkplekken in het Verenigd Koninkrijk bespreekt het **Information Commissioner’s Office** de rechtmatige grondslag, transparantie, noodzaak en evenredigheid in de richtlijnen voor werknemersmonitoring. Microsoft biedt ook **richtlijnen voor gegevensbeschermingseffectbeoordelingen van Office 365** aan organisaties die hun gebruik van de dienst beoordelen. Begin met de regels en kennisgevingen die op je eigen werkplek gelden. [Richtlijnen van ICO voor werknemersmonitoring](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Microsoft-richtlijnen voor verwerkingsverantwoordelijken van Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Vraag naar de naam van het rapport of beleid** wanneer iemand zegt dat Microsoft 365 een activiteit bijhoudt. Het antwoord maakt duidelijk welke rollen toegang hebben, wat de registratie meet en of de organisatie de onderliggende inhoud nog bewaart.

## Referenties

- [Microsoft 365-rapporten en privacyinstellingen voor identificatiegegevens](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Beleid voor aanwezigheid en betrokkenheid in Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Privacybescherming van Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) en [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Gegevens, privacy en beveiliging van Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Gegevensbescherming en werknemersmonitoring, Information Commissioner’s Office in het VK](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams houdt je in de gaten | Dit is wat ze zien, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
