---
title: "Instalarea actualizărilor cumulative de securitate în Windows"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Află cum să instalezi actualizări cumulative de securitate în Windows și urmează bune practici pentru a-ți proteja sistemul împotriva atacurilor cibernetice."
tags: ["Windows", "actualizări de securitate", "securitate cibernetică", "securitatea sistemului", "Microsoft", "actualizări cumulative", "gestionarea patch-urilor", "copii de rezervă", "Spectre Meltdown", "criptare", "vulnerabilități de sistem", "actualizări de sistem", "implementarea patch-urilor", "medii non-producție", "configurarea sistemului", "securitate IT", "sistem de gestionare a patch-urilor", "scanarea vulnerabilităților", "note de lansare", "întreținerea sistemului"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Un tehnician cu origini diverse stă la birou, în fața unui monitor care afișează ecranul de actualizare Windows. În jur se află dispozitive tehnologice, într-un decor întunecat cu accente albastre și verzi."
coverCaption: ""
---

**Instalarea actualizărilor cumulative de securitate în Windows**

Microsoft publică **actualizări cumulative de securitate** pentru a remedia vulnerabilitățile Windows. Alege pachetul potrivit versiunii Windows și arhitecturii procesorului. Include corecțiile anterioare ale bazei de întreținere și corecțiile noi.

## Importanța instalării actualizărilor cumulative de securitate

**Actualizările cumulative de securitate** sunt esențiale pentru a menține sistemul Windows în siguranță. Ele remediază vulnerabilități și breșe de securitate pe care atacatorii le-ar putea exploata. Neinstalarea acestor actualizări poate provoca probleme grave de securitate și breșe de date.

## Ce sunt actualizările cumulative de securitate

O **actualizare cumulativă** te scutește de instalarea separată a fiecărei actualizări lunare anterioare. Începând cu Windows 11 24H2, instalarea din Microsoft Update Catalog necesită în continuare punctele de control anterioare listate pentru actualizarea țintă. Consultă [ghidul Microsoft despre actualizările cu punct de control](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates).

______

## Pașii pentru instalarea actualizărilor cumulative de securitate

Instalarea unei **actualizări cumulative de securitate** în Windows presupune câțiva pași simpli:

1. **Caută actualizări:** deschide **Setări > Windows Update** în Windows 11 sau caută Windows Update din meniul Start. Selectează **Căutați actualizări**. Pe un calculator administrat, respectă calendarul organizației.

2. **Descarcă și instalează:** folosește Windows Update dacă este disponibil. Acesta gestionează automat cerințele legate de punctele de control. La instalarea manuală din catalog, alege arhitectura potrivită și aplică în ordine punctele necesare înaintea actualizării țintă.

3. **Repornește:** După încheierea instalării, repornește computerul pentru a aplica actualizările. Fă acest lucru chiar dacă Windows nu îți solicită repornirea, deoarece unele actualizări intră în vigoare doar după repornire.

4. **Verifică actualizarea instalată:** În Windows 11, deschide **Setări > Windows Update > Istoric actualizări** și caută numărul KB. Caută **`winver`** din meniul Start și compară compilarea sistemului în execuție cu intrarea versiunii tale din [istoricul versiunilor Windows 11 de la Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). Consultă [întrebările frecvente despre Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq) pentru calea din meniu.

**Exemplu practic.** [KB5066835](https://support.microsoft.com/help/5066835) corespunde compilării **26100.6899** pe Windows 11 24H2 și **26200.6899** pe 25H2. Dacă este instalată o actualizare cumulativă mai nouă, verifică numărul KB și compilarea ei în același tabel. Dacă dispozitivul rămâne sub compilarea țintă pentru versiunea sa, notează compilarea instalată, numărul KB vizat și eventualele erori din istoric înainte de a reîncerca.

**Citește notele de lansare** pentru funcțiile sau setările care cer un pas separat. Pentru măsurile împotriva Spectre și Meltdown, consultă [ghidul Microsoft pentru clienți Windows](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) privind setările de registry aplicabile și impactul asupra performanței.

Acești pași ajută la menținerea Windows la zi cu cele mai recente patch-uri de securitate și la protejarea sistemului împotriva amenințărilor cibernetice.

______

## Bune practici pentru instalarea actualizărilor cumulative de securitate

Urmează aceste bune practici pentru a instala corect **actualizările cumulative de securitate**.

### Citește informațiile despre patch-uri

Înainte să instalezi o **actualizare cumulativă de securitate**, citește cu atenție **notele de lansare**. Acestea conțin informații importante despre patch, cum ar fi probleme cunoscute, cerințe de sistem și condiții prealabile. Astfel poți verifica dacă patch-ul este compatibil cu sistemul și poți evita problemele de instalare.

De exemplu, **actualizarea Windows 10 din martie 2021** [KB5000802](https://support.microsoft.com/help/5000802) provoca blocări la imprimarea din anumite aplicații către unele imprimante pe versiunile 2004 și 20H2. Lista problemelor cunoscute descrie defectul și actualizarea corectivă publicată de Microsoft.

**Unele patch-uri necesită configurări suplimentare sau modificări ale setărilor după instalare.** Notele de lansare ale fiecărei actualizări oferă aceste informații. Urmează instrucțiunile cu atenție pentru a instala și configura corect patch-ul.

Pe scurt, citirea notelor de lansare înainte de instalarea unei actualizări cumulative de securitate este un pas important. Te ajută să eviți problemele și să instalezi actualizarea corect.```

### Patch-uri cumulative

Verifică **canalul de actualizare** înainte de a planifica o instalare manuală. Windows Update sau WSUS gestionează punctele de control. În Microsoft Update Catalog, deschide fereastra de descărcare a actualizării țintă și identifică punctele precedente înainte de a pregăti pachetul offline.

**Totuși, consultă notele de lansare ale fiecărui patch pentru a verifica dacă sunt incluse toate patch-urile precedente.** De regulă sunt incluse, dar pot exista excepții. Un patch publicat după ultima actualizare cumulativă s-ar putea să nu apară în cea mai nouă actualizare și să trebuiască instalat separat.

**Verifică separat schimbările de configurare.** Notele recente pot omite setări mai vechi de care ai încă nevoie, cum sunt unele setări de registry pentru Spectre și Meltdown. Verifică instrucțiunile inițiale pentru funcțiile folosite.

Patch-urile cumulative includ de obicei toate actualizările și patch-urile de securitate anterioare. Verifică totuși notele de lansare pentru a confirma că sistemul este protejat.

### Cerințe suplimentare

Verifică **cerințele suplimentare** înainte de distribuire. Setările aplicabile măsurilor împotriva Spectre și Meltdown depind de vulnerabilitate și de configurația sistemului. Testează impactul asupra performanței pe un dispozitiv reprezentativ.

**Pentru a evita problemele, consultă notele de lansare și respectă cerințele suplimentare.** Acestea pot presupune configurarea unor setări noi sau modificarea celor existente. Înțelege cum funcționează sistemul înainte de a-l modifica.

Cunoașterea cerințelor suplimentare ale unei **actualizări cumulative de securitate** ajută la menținerea protecției sistemului. Acordă timp pentru a consulta notele de lansare și cerințele.

### Fă copii de rezervă ale datelor

Este o practică bună să faci copii de rezervă înainte să instalezi actualizări sau patch-uri, în special **actualizări cumulative de securitate**. Acestea pot afecta semnificativ sistemul, iar o copie de rezervă te ajută să recuperezi datele dacă apare o problemă la instalare.

Poți folosi un hard disk extern, un serviciu cloud precum Dropbox sau Google Drive ori un program de backup precum Acronis sau EaseUS. Indiferent de metoda aleasă, creează o copie completă a sistemului și datelor și păstreaz-o într-un loc sigur.

Este util să creezi și un punct de restaurare înainte să instalezi patch-ul. Punctul de restaurare este o imagine a configurației și setărilor sistemului și te ajută să revii la o stare anterioară dacă apare o problemă.

Copierea de rezervă a datelor și crearea unui punct de restaurare înainte de instalarea unei **actualizări cumulative de securitate** protejează sistemul și datele în cazul problemelor de instalare.

### Instalează patch-uri în mod regulat

Instalează periodic **actualizări cumulative de securitate** pentru a-ți proteja sistemul. Aceste patch-uri remediază vulnerabilități și probleme de securitate noi.

De exemplu, în 2021 Microsoft a publicat mai multe patch-uri pentru vulnerabilitatea PrintNightmare. Aceasta le permitea atacatorilor să preia de la distanță controlul asupra sistemului unei victime. Instalarea patch-ului Microsoft proteja împotriva acestui tip de atac.

Instalarea promptă a patch-urilor menține sistemul la zi cu cele mai recente măsuri de securitate. Astfel poți preveni atacurile și menține funcționarea normală a sistemului.

### Testează într-un mediu non-producție

Testează **actualizările cumulative de securitate** într-un mediu non-producție înainte să le instalezi în producție. Această practică ajută la identificarea problemelor potențiale provocate de patch.

De exemplu, să presupunem că ai o aplicație web într-un mediu de producție. Înainte să instalezi un patch nou de securitate, testează-l într-un mediu non-producție pentru a verifica dacă provoacă probleme de compatibilitate sau performanță.

Testarea într-un mediu non-producție te ajută să găsești și să remediezi probleme înainte ca acestea să afecteze aplicația activă. Astfel reduci riscul de întrerupere sau pierdere de date cauzată de un patch netestat.

Testarea într-un mediu non-producție ajută la verificarea faptului că patch-ul nu va afecta negativ mediul de producție.

### Folosește un sistem de gestionare a patch-urilor

Un **sistem de gestionare a patch-urilor** este un instrument automatizat pentru gestionarea și implementarea **actualizărilor cumulative de securitate** pe mai multe sisteme. Automatizează implementarea patch-urilor și reduce timpul și efortul necesare pentru menținerea sistemelor la zi.

Folosește **Microsoft Configuration Manager** (fostul SCCM) pentru a distribui actualizări dintr-o consolă centrală. Configurează și sincronizează un punct de actualizare software, apoi așteaptă ca dispozitivele client să scaneze și să raporteze starea. Verifică actualizările instalate și erorile de scanare în colecția pilot înainte de a extinde implementarea.

Un sistem de gestionare a patch-urilor oferă mai multe avantaje:

- **Implementarea automată a patch-urilor:** automatizează implementarea și reduce timpul și efortul necesare pentru actualizarea sistemelor.
- **Gestionare centralizată:** oferă o consolă unică pentru urmărirea și implementarea patch-urilor pe mai multe sisteme.
- **Rapoarte și conformitate:** ajută la verificarea faptului că sistemele sunt actualizate și respectă politicile de securitate.

Un sistem de gestionare a patch-urilor simplifică procesul de implementare și ajută la menținerea tuturor sistemelor la zi, reducând riscul incidentelor de securitate și al întreruperilor.```

______

## Concluzie

Instalarea **actualizărilor cumulative de securitate** în Windows este esențială pentru protejarea sistemului. Urmează pașii și bunele practici prezentate în acest articol pentru a instala actualizările corect și a menține sistemul la zi. Fă întotdeauna copii de rezervă înainte de actualizare și testează periodic patch-urile într-un mediu non-producție înainte de implementarea în producție. Aceste practici reduc riscul atacurilor cibernetice și ajută la păstrarea securității sistemului.

## Referințe:

[1] Microsoft. (2021, 12 ianuarie). Security Update Guide. Consultat la 22 martie 2023 la https://msrc.microsoft.com/update-guide/

[2] Microsoft. Introducere în actualizările software din Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Consultat la 22 martie 2023 la https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Consultat la 22 martie 2023 la https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10 februarie). Guide to Enterprise Patch Management Technologies. Consultat la 22 martie 2023 la https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Consultat la 22 martie 2023 la https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
