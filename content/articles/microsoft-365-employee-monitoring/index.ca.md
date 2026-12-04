---
title: "Què veu el teu ocupador a Microsoft 365: Teams, fitxers i Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Descobreix qui veu l'assistència a Teams, els fitxers de feina, els xats suprimits i els prompts de Copilot a Microsoft 365, i què canvia en un dispositiu gestionat."
genre: ["Privadesa", "Ciberseguretat"]
tags: ["Microsoft 365", "supervisió dels empleats", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Il·lustració editorial d'un portàtil amb plafons separats d'activitat, reunions i documents"
coverCaption: ""
---

El teu ocupador té diverses maneres de veure **l'activitat i el contingut del teu compte laboral de Microsoft 365**. L'organitzador d'una reunió de Teams pot veure quan t'hi has connectat. Una persona amb un rol assignat per consultar informes pot veure el nombre dels teus missatges, i un investigador de compliment amb els permisos necessaris pot recuperar missatges conservats segons una política de retenció. Cada vista té un propòsit diferent i depèn de **qui hi té accés, quins paràmetres s'apliquen i quines dades encara existeixen**. [Informes d'ús de Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Política d'assistència de Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Qui veu què a Microsoft 365?

Comença per **el rol de la persona i la pregunta que vol respondre**. Un responsable que ha organitzat una reunió hi accedeix amb el rol d'organitzador. Aquest mateix responsable necessita permisos diferents per consultar informes d'ús amb noms o cercar contingut retingut.

| Funció de Microsoft 365 | Qui sol tenir-hi accés | Què mostra la funció |
|---|---|---|
| **Adoption Score** (puntuació d’adopció) | Rols d'administrador i lector que compleixen els requisits | Adopció a tota l'organització i agregats opcionals per grup |
| **Informes d'ús** | Rols d'informes assignats i rols d'administrador habilitats | Recompte d'activitats i dates de l'última activitat, amb els noms ocults per defecte |
| **Assistència de Teams** | Organitzador i coorganitzadors habilitats | Assistència i horaris quan la política ho permet |
| **Viva Insights** | Responsables i líders amb la funció habilitada | Patrons de col·laboració agregats, subjectes a llindars de privadesa |
| **Purview Audit** | Usuaris autoritzats d'auditoria | Registres d'esdeveniments compatibles |
| **Purview eDiscovery** | Investigadors autoritzats | Contingut cercable dins de l'abast de la investigació |

*En un incident concret, pregunta quina funció ha creat el registre abans de treure conclusions d'un recompte, una marca de temps o un resultat de cerca.*

## Com interpretar l'activitat i l'assistència de Teams

### Adoption Score i informes d'ús amb noms

**Adoption Score** resumeix com utilitza Microsoft 365 una organització. Microsoft també permet informes opcionals per grup, com ara per departament o regió. L'**informe Teams User Activity** és un informe d'ús diferent amb recomptes per usuari de missatges de xats privats, publicacions i respostes als canals, trucades i reunions. [Visió general d'Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Controls de privadesa d'Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Informe Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Per defecte, Microsoft amaga **els identificadors d'usuaris, grups i llocs** als informes d'ús. Un administrador global pot canviar aquest paràmetre. El rol **Usage Summary Reports Reader** continua rebent resums sense dades d'usuari. Microsoft indica que els informes solen estar disponibles en un termini de 24 a 72 hores. [Rols i paràmetres de privadesa dels informes d'ús](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Para atenció a la **durada d'àudio** de l'informe de Teams. Microsoft defineix aquest camp com el temps de participació en trucades o reunions en què l'usuari ha enviat o rebut àudio. Una entrada de 45 minuts no indica quant de temps ha parlat una persona. [Definicions de mètriques de Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Assistència a reunions i qualitat de les trucades

Els **informes d'assistència** corresponen a reunions concretes. Un administrador de Teams decideix si els informes estan desactivats, sempre activats o si ho decideix l'organitzador. Quan un informe està disponible, hi poden accedir l'organitzador i els coorganitzadors habilitats. [Política d'assistència a reunions](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Accés d'organitzadors i coorganitzadors](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Dos paràmetres independents controlen **la inclusió dels assistents** i **les dades dels assistents**. Amb **Identify me in attendance reports**, els assistents poden triar si apareixen quan la seva política els dona aquesta opció. El paràmetre de detall determina si l'informe inclou l'hora d'entrada, l'hora de sortida i la durada, o només qui hi ha assistit. [Opcions de la política d'assistència](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

Si una trucada se sent entrecortada, els equips de suport utilitzen **Call Quality Dashboard** per investigar tendències generals de qualitat i **Call Analytics** per diagnosticar trucades o reunions concretes. L'accés depèn del rol de Teams. Aquestes eines ajuden a investigar una connexió deficient; l'informe d'assistència indica qui s'ha connectat a la reunió. [Configuració i rols de Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Exemple:** en una reunió de projecte fictícia, l'informe mostra que un assistent s'hi ha connectat a les 10:04 i n'ha sortit a les 10:26. La fila registra **22 minuts de connexió** per a la sessió indicada. Per confirmar qui ha acceptat la feina posterior, consulta les notes de la reunió o el registre de tasques. L'informe d'assistència respon una altra pregunta.

### Què mostra Viva Insights a un responsable

**Viva Insights** mostra als responsables i líders habilitats patrons agregats de col·laboració, com ara el temps dedicat a reunions. Microsoft distingeix entre la **mida mínima de l'equip**, que ajuda a determinar si un responsable compleix els requisits, i la **mida mínima del grup**, que amaga els resultats dels grups que no arriben al llindar en les vistes aplicables. Microsoft documenta cinc com a mínim per a aquests paràmetres i permet llindars superiors. L'accés dels responsables també depèn de la configuració. [Paràmetres de responsable de Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Proteccions de privadesa de Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Exemple:** si l'organització fixa la mida mínima del grup en vuit i només sis persones d'un grup estan actives a Outlook i Teams durant una setmana, Viva amaga la informació de l'organització a les vistes que apliquen aquest llindar. Un agregat d'un grup actiu més gran pot ajudar a parlar de les reunions recurrents. Avalua les aportacions individuals amb **resultats de la feina i converses amb el personal**.

## Què passa amb els fitxers i els missatges suprimits?

### Registres d'auditoria i contingut cercable

**Microsoft Purview Audit** registra les accions compatibles. Per exemple, un investigador amb permisos d'auditoria pot cercar una baixada de SharePoint i comprovar l'operació registrada, l'usuari, la marca de temps i l'element. **eDiscovery** cerca missatges o documents a les ubicacions compatibles. L'accés depèn dels permisos assignats i de l'abast del cas. [Activitats d'auditoria](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Propietats dels registres d'auditoria](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [Permisos d'eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

La configuració per defecte d'**Audit (Standard)** és de 180 dies. Amb **Audit (Premium)**, els registres d'auditoria d'Exchange Online, SharePoint, OneDrive i Microsoft Entra dels usuaris habilitats es conserven un any per defecte. Per a altres activitats, el termini per defecte sol ser de 180 dies. Les polítiques personalitzades de retenció d'auditoria prevalen quan s'apliquen. [Polítiques de retenció d'auditoria de Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Aquests períodes s'apliquen als **registres d'esdeveniments**. El document o xat original té les seves pròpies normes de retenció.

{{< figure src="purview-audit-retention-comparison.webp" alt="Gràfic de barres que compara els 180 dies per defecte d'Audit Standard amb l'any per defecte de Premium per a les càrregues de treball habilitades" caption="La càrrega de treball, la llicència de l'usuari i les polítiques personalitzades determinen el període de retenció d'auditoria aplicable" >}}

### Versions de SharePoint i OneDrive d'un antic empleat

L'**historial de versions** desa versions anteriors d'un fitxer dins dels límits de SharePoint i OneDrive. Ajuda a respondre: «Què deia el fitxer abans d'aquest canvi?». El **registre d'auditoria** ajuda a respondre: «Quin compte ha fet una acció compatible en aquest fitxer?». L'accés al fitxer depèn dels permisos per compartir i dels procediments administratius. [Límits de l'historial de versions de SharePoint i OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Quan un empleat marxa, la **delegació de OneDrive** pot donar accés al responsable després d'eliminar el compte. Microsoft documenta la delegació automàtica al responsable indicat com a opció per defecte quan està configurada, amb l'opció d'un segon propietari. El període de retenció per defecte de OneDrive després de suprimir un compte és de 30 dies i es pot configurar. [Retenció i supressió de OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Xats de Teams suprimits

Suprimir un missatge n'elimina la còpia visible de Teams. Una **política de retenció o una preservació d'eDiscovery** pot conservar una còpia de compliment que els investigadors autoritzats encara poden trobar. La durada depèn de la política o la preservació aplicable. Un fitxer compartit a Teams té un cicle de vida propi a SharePoint o OneDrive. [Retenció de Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Cerca de contingut de Teams a eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagrama que mostra com un missatge suprimit de Teams desapareix del xat mentre una preservació conserva una còpia de compliment cercable" >}}

## Qui veu els prompts de Microsoft 365 Copilot?

**Microsoft 365 Copilot** respecta els permisos que té l'usuari connectat sobre el contingut de l'organització. Per exemple, si un esborrany de política de SharePoint ja s'ha compartit amb tothom de l'organització, Copilot pot mostrar-lo a una persona amb accés. Si investigues un resultat inesperat, comprova **qui té permís per obrir el fitxer**. [Privadesa de dades i permisos d'accés de Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

Els **registres d'interacció de Copilot** segueixen normes diferents. Els registres d'auditoria descriuen l'activitat i els recursos consultats. Microsoft documenta que el text dels prompts i les respostes s'emmagatzema en una carpeta oculta de la bústia Exchange de l'usuari. Els investigadors autoritzats cerquen el contingut aplicable mitjançant eDiscovery. Les **polítiques de retenció** regulen la conservació i la supressió de les interaccions incloses. [Arquitectura d'auditoria de Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Dades de Copilot a eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Polítiques de retenció de Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Un portàtil personal canvia el que veu el teu ocupador?

Un dispositiu personal també crea **activitat al compte laboral** quan hi inicies sessió i utilitzes Teams, OneDrive o altres serveis de feina. Els registres d'inici de sessió de Microsoft Entra cobreixen l'autenticació, com ara l'usuari, l'aplicació i l'estat de l'inici de sessió. [Registres d'inici de sessió de Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

La **inscripció a Intune** exposa identificadors del dispositiu, com ara el model i el número de sèrie, al personal autoritzat. Microsoft indica que l'historial de navegació personal no és una dada que es vegi per la inscripció. Això descriu només la visibilitat de la inscripció. Per saber més sobre polítiques laborals per a dispositius personals, consulta la [guia de polítiques BYOD](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Visibilitat de la inscripció a Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

En un dispositiu cobert per **Microsoft Defender for Endpoint**, els analistes de seguretat amb els permisos necessaris poden veure esdeveniments de connexió de xarxa. La taula documentada `DeviceNetworkEvents` inclou un camp d'URL o domini remot. Una connexió registrada pot provenir d'una aplicació o d'un procés en segon pla. Comprova quin procés l'ha iniciada abans d'interpretar-la com a activitat de navegació d'una persona. [Camps d'esdeveniments de xarxa de Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Accés a Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams et vigila | Això és el que veu" enable="true" >}}

## Què pots preguntar a IT o a Recursos Humans

1. **Busca l'avís de privadesa de la feina.** Pregunta quins serveis de Microsoft 365 i eines de dispositiu recullen dades, per a què les utilitza l'organització i qui veu registres nominatius.
2. **Pregunta per l'acció concreta.** Per a una reunió de Teams, consulta la política d'assistència i l'accés de l'organitzador. Per a un xat suprimit o una interacció de Copilot, pregunta sobre la retenció i les preservacions.
3. **Comprova la inscripció del dispositiu a part.** Si està inscrit a Intune, obre **Company Portal → Device Details** per comprovar com el classifica l'organització. També pots preguntar a IT quines eines de seguretat o perfils laborals s'apliquen.
4. **Si ets responsable, comença per la decisió.** Utilitza la vista menys detallada que resolgui el problema. Per exemple, comprova si les reunions recurrents ocupen més temps de l'esperat abans de demanar registres d'assistència nominatius.

Per als llocs de feina del Regne Unit, l'**Information Commissioner’s Office** explica la base legal, la transparència, la necessitat i la proporcionalitat a la seva guia sobre supervisió de treballadors. Microsoft també ofereix **orientació sobre avaluacions d'impacte de protecció de dades** per a les organitzacions que valoren com desplegar i utilitzar Office 365. Comença per les normes i els avisos del teu lloc de feina. [Guia de l'ICO sobre supervisió de treballadors](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Guia de Microsoft per a responsables del tractament d'Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Pregunta el nom de l'informe o de la política** quan algú digui que Microsoft 365 registra una activitat. La resposta indica quins rols hi poden accedir, què mesura el registre i si l'organització encara conserva el contingut original.

## Referències

- [Informes de Microsoft 365 i paràmetres de privadesa dels identificadors](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Política d'assistència i participació de Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Proteccions de privadesa de Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) i [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Dades, privadesa i seguretat de Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Protecció de dades i supervisió dels treballadors, Information Commissioner’s Office del Regne Unit](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams et vigila | Això és el que veu, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
