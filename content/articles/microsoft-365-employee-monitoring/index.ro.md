---
title: "Ce vede angajatorul tău în Microsoft 365: Teams, fișiere și Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Află cine vede prezența în Teams, fișierele de lucru, conversațiile șterse și prompturile Copilot în Microsoft 365 și ce se schimbă pe un dispozitiv gestionat."
genre: ["Confidențialitate", "Securitate cibernetică"]
tags: ["Microsoft 365", "monitorizarea angajaților", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Ilustrație editorială a unui laptop cu panouri separate pentru activitate, întâlniri și documente"
coverCaption: ""
---

Angajatorul tău are mai multe modalități de a vedea **activitatea și conținutul din contul tău de serviciu Microsoft 365**. Organizatorul unei întâlniri Teams poate vedea când te-ai conectat. O persoană cu un rol de raportare atribuit poate vedea numărul mesajelor tale, iar un investigator de conformitate cu permisiunile necesare poate recupera mesajele păstrate conform unei politici de retenție. Fiecare vizualizare are un scop diferit și depinde de **cine are acces, ce setări se aplică și ce date mai există**. [Rapoarte de utilizare Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Politica de prezență Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Cine vede ce în Microsoft 365?

Începe cu **rolul persoanei și întrebarea la care încearcă să răspundă**. Un manager care a organizat o întâlnire are acces prin rolul de organizator. Același manager are nevoie de permisiuni separate pentru a vedea rapoarte de utilizare cu nume sau pentru a căuta conținut păstrat.

| Funcție Microsoft 365 | Cine are de obicei acces | Ce afișează funcția |
|---|---|---|
| **Adoption Score** (scor de adoptare) | Roluri eligibile de administrator și cititor | Utilizarea la nivelul organizației și agregări opționale pe grupuri |
| **Rapoarte de utilizare** | Roluri de raportare atribuite și roluri eligibile de administrator | Numărul activităților și datele ultimei activități, cu numele ascunse implicit |
| **Prezență Teams** | Organizatorul întâlnirii și coorganizatorii eligibili | Prezența și orele, dacă politica permite |
| **Viva Insights** | Manageri și lideri cu funcția activată | Tipare agregate de colaborare, supuse pragurilor de confidențialitate |
| **Purview Audit** | Utilizatori autorizați pentru audit | Înregistrări ale evenimentelor acceptate |
| **Purview eDiscovery** | Investigatori autorizați | Conținut care poate fi căutat în domeniul investigației |

*În cazul unui incident concret, află ce funcție a generat înregistrarea înainte să tragi concluzii pe baza unui număr, a unui marcaj temporal sau a unui rezultat de căutare.*

## Cum interpretezi activitatea și prezența în Teams

### Adoption Score și rapoarte de utilizare cu nume

**Adoption Score** rezumă modul în care o organizație folosește Microsoft 365. Microsoft permite și rapoarte opționale pe grupuri, de exemplu pe departament sau regiune. **Raportul Teams User Activity** este un raport de utilizare separat, cu numărul de mesaje din conversații private, postări și răspunsuri în canale, apeluri și întâlniri pentru fiecare utilizator. [Prezentare generală Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Setări de confidențialitate Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Raport Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

În mod implicit, Microsoft ascunde **identificatorii utilizatorilor, grupurilor și site-urilor** în rapoartele de utilizare. Un administrator global poate schimba această setare. Rolul **Usage Summary Reports Reader** primește în continuare rezumate fără detalii despre utilizatori. Microsoft spune că rapoartele devin de obicei disponibile în 24–72 de ore. [Roluri și setări de confidențialitate pentru rapoartele de utilizare](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Acordă atenție **duratei audio** din raportul Teams. Microsoft definește câmpul ca timpul de participare la apeluri sau întâlniri în care utilizatorul a trimis sau a primit audio. O valoare de 45 de minute nu arată cât timp a vorbit o persoană. [Definițiile indicatorilor Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Prezența la întâlniri și calitatea apelurilor

**Rapoartele de prezență** se referă la întâlniri individuale. Un administrator Teams stabilește dacă rapoartele sunt dezactivate, mereu activate sau lăsate la latitudinea organizatorului. Când un raport este disponibil, organizatorul și coorganizatorii eligibili au acces. [Politica de prezență la întâlniri](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Accesul organizatorilor și coorganizatorilor](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Două setări distincte controlează **includerea participanților** și **detaliile participanților**. Prin **Identify me in attendance reports**, participanții aleg dacă apar când politica le oferă această opțiune. Setarea detaliilor stabilește dacă raportul include ora intrării, ora plecării și durata sau doar lista participanților. [Opțiunile politicii de prezență](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

Dacă un apel se întrerupe, echipele de asistență folosesc **Call Quality Dashboard** pentru a analiza tendințele generale de calitate și **Call Analytics** pentru a diagnostica apeluri sau întâlniri individuale. Accesul depinde de rolul Teams. Aceste instrumente ajută la investigarea unei conexiuni slabe. Raportul de prezență arată cine s-a conectat la întâlnire. [Configurarea și rolurile Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Exemplu:** la o întâlnire de proiect fictivă, un raport arată că un participant s-a conectat la 10:04 și a plecat la 10:26. Rândul înregistrează **22 de minute de conectare** pentru sesiunea afișată. Pentru a confirma cine a acceptat activitatea ulterioară, verifică notițele întâlnirii sau registrul de sarcini. Raportul de prezență răspunde la o altă întrebare.

### Ce îi arată Viva Insights unui manager

**Viva Insights** le afișează managerilor și liderilor cu funcția activată tipare agregate de colaborare, cum ar fi timpul petrecut în întâlniri. Microsoft diferențiază **dimensiunea minimă a echipei**, care ajută la stabilirea eligibilității managerului, de **dimensiunea minimă a grupului**, sub care rezultatele sunt ascunse în anumite vizualizări. Microsoft indică cinci ca valoare minimă pentru aceste setări și permite praguri mai mari. Accesul managerilor depinde și de configurare. [Setările managerilor Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Protecțiile de confidențialitate Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Exemplu:** dacă organizația stabilește dimensiunea minimă a grupului la opt, iar într-o săptămână doar șase persoane dintr-un grup sunt active în Outlook și Teams, Viva ascunde analiza organizațională în vizualizările care aplică pragul. Un agregat pentru un grup activ mai mare poate ajuta la o discuție despre întâlnirile recurente. Evaluează contribuțiile individuale folosind **rezultatele muncii și discuțiile cu angajații**.

## Ce se întâmplă cu fișierele și mesajele șterse?

### Înregistrări de audit și conținut care poate fi căutat

**Microsoft Purview Audit** înregistrează acțiunile acceptate. De exemplu, un investigator cu permisiuni de audit poate căuta o descărcare din SharePoint și verifica operațiunea înregistrată, utilizatorul, marcajul temporal și elementul. **eDiscovery** caută mesaje sau documente în locațiile acceptate. Accesul depinde de permisiunile atribuite și de domeniul cazului. [Activități de audit](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Proprietățile înregistrărilor de audit](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [Permisiuni eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

Perioada implicită pentru **Audit (Standard)** este de 180 de zile. Cu **Audit (Premium)**, înregistrările de audit Exchange Online, SharePoint, OneDrive și Microsoft Entra pentru utilizatorii eligibili au o perioadă implicită de un an. Pentru alte activități, perioada implicită este de obicei 180 de zile. Politicile personalizate de retenție a auditului au prioritate când se aplică. [Politici de retenție pentru auditul Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Aceste perioade se aplică **înregistrărilor de evenimente**. Documentul sau conversația originală are reguli proprii de retenție.

{{< figure src="purview-audit-retention-comparison.webp" alt="Grafic cu bare care compară perioada implicită de 180 de zile pentru Audit Standard cu anul implicit pentru sarcinile eligibile din Premium" caption="Sarcina, licența utilizatorului și politicile personalizate stabilesc perioada de retenție a auditului" >}}

### Versiunile SharePoint și OneDrive-ul unui fost angajat

**Istoricul versiunilor** păstrează versiuni anterioare ale unui fișier în limitele SharePoint și OneDrive. Ajută la răspunsul „Ce conținea fișierul înainte de această modificare?”. **Jurnalul de audit** ajută la răspunsul „Ce cont a efectuat o acțiune acceptată asupra acestui fișier?”. Accesul la fișier depinde de permisiunile de partajare și de procedurile administrative. [Limitele istoricului versiunilor SharePoint și OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Când un angajat pleacă, **delegarea OneDrive** îi poate oferi managerului acces după ștergerea contului. Microsoft documentează delegarea automată către managerul indicat ca setare implicită atunci când este configurată, cu opțiunea unui al doilea proprietar. Perioada implicită de retenție OneDrive după ștergerea contului este de 30 de zile și poate fi configurată. [Retenția și ștergerea datelor OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Conversații Teams șterse

Ștergerea unui mesaj elimină copia vizibilă din Teams. O **politică de retenție sau o păstrare eDiscovery** poate conserva o copie de conformitate pe care investigatorii autorizați o pot găsi în continuare. Durata depinde de politica sau păstrarea aplicabilă. Un fișier partajat în Teams are un ciclu de viață separat în SharePoint sau OneDrive. [Retenția pentru Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Găsirea conținutului Teams în eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagramă care arată un mesaj Teams șters din conversație, în timp ce o păstrare menține o copie de conformitate care poate fi căutată" >}}

## Cine vede prompturile Microsoft 365 Copilot?

**Microsoft 365 Copilot** respectă accesul utilizatorului conectat la conținutul organizației. De exemplu, dacă o schiță de politică SharePoint este deja partajată cu toată organizația, Copilot o poate afișa unei persoane care are acces. Când investighezi un rezultat neașteptat, verifică **cine are permisiunea de a deschide fișierul**. [Confidențialitatea datelor și permisiunile de acces Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Înregistrările interacțiunilor Copilot** urmează reguli separate. Înregistrările de audit descriu activitatea și resursele accesate. Microsoft documentează că textul prompturilor și răspunsurilor este stocat într-un folder ascuns din căsuța poștală Exchange a utilizatorului. Investigatorii autorizați caută prin eDiscovery conținutul eligibil. **Politicile de retenție** stabilesc păstrarea și ștergerea interacțiunilor incluse. [Arhitectura de audit Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Date Copilot în eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Politici de retenție Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Un laptop personal schimbă ce vede angajatorul?

Un dispozitiv personal generează totuși **activitate în contul de serviciu** când te conectezi și folosești Teams, OneDrive sau alte servicii de lucru. Jurnalele de conectare Microsoft Entra includ informații de autentificare, precum utilizatorul, aplicația și starea conectării. [Jurnale de conectare Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

**Înregistrarea în Intune** expune personalului autorizat identificatori precum modelul și numărul de serie al dispozitivului. Microsoft precizează că istoricul personal de navigare nu este printre informațiile vizibile prin înregistrare. Aceasta descrie doar vizibilitatea înregistrării. Pentru detalii despre regulile de lucru cu dispozitive personale, consultă [ghidul politicii BYOD](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Ce devine vizibil la înregistrarea în Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

Pe un dispozitiv acoperit de **Microsoft Defender for Endpoint**, analiștii de securitate cu permisiunile necesare pot vedea evenimente de conectare la rețea. Tabelul documentat `DeviceNetworkEvents` include un câmp pentru URL-ul sau domeniul la distanță. O conexiune înregistrată poate proveni de la o aplicație sau de la un proces de fundal. Verifică procesul care a inițiat conexiunea înainte să o interpretezi drept activitate de navigare a unei persoane. [Câmpuri pentru evenimente de rețea Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Acces la Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams te urmărește | Iată ce se vede" enable="true" >}}

## Ce să întrebi departamentul IT sau HR

1. **Găsește notificarea de confidențialitate de la locul de muncă.** Întreabă ce servicii Microsoft 365 și instrumente pentru dispozitive colectează date, de ce le folosește organizația și cine vede înregistrările cu nume.
2. **Întreabă despre acțiunea concretă.** Pentru o întâlnire Teams, verifică politica de prezență și accesul organizatorului. Pentru o conversație ștearsă sau o interacțiune Copilot, întreabă despre retenție și păstrare.
3. **Verifică separat înregistrarea dispozitivului.** Dacă este înregistrat în Intune, deschide **Company Portal → Device Details** pentru a vedea cum îl clasifică organizația. Întreabă IT și ce instrumente de securitate sau profiluri de lucru se aplică.
4. **Dacă ești manager, pornește de la decizie.** Folosește cea mai puțin detaliată vizualizare potrivită problemei. De exemplu, verifică dacă întâlnirile recurente ocupă mai mult timp decât se aștepta înainte să ceri date nominale de prezență.

Pentru locurile de muncă din Regatul Unit, **Information Commissioner’s Office** discută baza legală, transparența, necesitatea și proporționalitatea în ghidul său de monitorizare a lucrătorilor. Microsoft oferă organizațiilor și **îndrumări pentru evaluări de impact asupra protecției datelor** atunci când evaluează implementarea și utilizarea Office 365. Începe cu regulile și notificările aplicabile la locul tău de muncă. [Ghidul ICO privind monitorizarea lucrătorilor](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Ghid Microsoft pentru operatorii de date Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Cere numele raportului sau al politicii** când cineva spune că Microsoft 365 înregistrează o activitate. Răspunsul arată ce roluri au acces, ce măsoară înregistrarea și dacă organizația păstrează încă acel conținut.

## Referințe

- [Rapoarte Microsoft 365 și setări de confidențialitate pentru identificatori](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Politica de prezență și participare Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Protecțiile de confidențialitate Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) și [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Date, confidențialitate și securitate Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Protecția datelor și monitorizarea lucrătorilor, Information Commissioner’s Office din Regatul Unit](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams te urmărește | Iată ce se vede, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
