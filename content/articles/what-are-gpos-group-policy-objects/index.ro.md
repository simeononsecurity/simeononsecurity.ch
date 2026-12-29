---
title: "Group Policy Objects (GPOs): un ghid pentru controlul Windows"
date: 2023-06-11
toc: true
draft: false
description: "Ce este un GPO în Windows, cum se aplică utilizatorilor și calculatoarelor și cum verifici rezultatul cu GPResult."
genre:
- Gestionarea Rețelei
- Obiecte de Politică de Grup
- GPO-uri
- Administrare Windows
- Infrastructură IT
- Securitatea Rețelei
- Active Directory
- Gestionarea Configurațiilor
- Gestionarea Politicii de Grup
- Optimizarea Rețelei
tags:
- GPO-uri
- Obiecte de Politică de Grup
- Gestionarea Rețelei
- Administrare Windows
- Active Directory
- Gestionarea Configurațiilor
- Securitatea Rețelei
- Gestionarea Politicii de Grup
- Optimizarea Rețelei
- Infrastructură IT
- Gestionarea Eficientă a Rețelei
- Optimizarea Setărilor Rețelei
- Politici de Securitate Îmbunătățite
- simplificarea Operațiunilor
- Cele Mai Bune Practici pentru Politica de Grup
- Depanarea GPO-urilor
- Ierarhia și Moștenirea GPO-urilor
- Consola de Gestionare a Politicii de Grup
- Instrumente de Gestionare a Rețelei
- Sfaturi pentru Depanarea GPO-urilor
cover: /img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp
coverAlt: O imagine stil artă simbolică care ilustrează o rețea de roți dințate interconectate, simbolizând gestionarea și optimizarea eficientă a rețelei.
coverCaption: 'Dezvăluie Puterea GPO-urilor: simplifică-ți astăzi gestionarea rețelei!'
lastmod: 2026-12-29
---
## GPO 101: Tot ce trebuie să știi despre Obiectele de Politică de Grup

**Un obiect de politică de grup (GPO)** este o colecție de setări de politică Windows pe care le gestionezi centralizat în **Serviciile de domeniu Active Directory (AD DS)**. Cum aplici o setare de desktop unui singur utilizator și o setare de paravan de protecție unui singur calculator? Asociază fiecare GPO cu locația contului vizat. Exemplul pilot de mai jos arată cum verifici ambele rezultate cu `gpresult`.

{{< youtube id="rEhTzP-ScBo" >}}

### Ce sunt GPO-urile și cum funcționează?

Un GPO de domeniu are două secțiuni. **Configurație computer** gestionează setările dispozitivului, cum ar fi regulile paravanului de protecție. Windows le procesează de regulă la pornire. **Configurație utilizator** gestionează setările utilizatorului autentificat, cum ar fi comportamentul desktopului. Windows le procesează de regulă la autentificare. Windows actualizează și în fundal politicile aplicabile. În modul implicit de procesare, contul de calculator și contul de utilizator au fiecare propria arie de aplicare, în funcție de locația lor în Active Directory.

#### Exemplu pas cu pas: Aplică setări unui utilizator și unui calculator

Într-un domeniu de test, plasează contul de utilizator `ana` în `OU=PilotUsers` și contul calculatorului `PC-01`, înscris în domeniu, în `OU=PilotComputers`. Lasă procesarea în buclă dezactivată. Verifică dacă ambele legături GPO sunt activate și dacă acele conturi îndeplinesc criteriile de filtrare.

1. În **Consola de gestionare a politicii de grup (GPMC)**, asociază `Pilot-User` cu `OU=PilotUsers`. În **Configurație utilizator**, activează setarea care elimină comanda Executare din meniul Start.
2. Asociază `Pilot-Computer` cu `OU=PilotComputers`. În **Configurație computer**, activează Paravanul de protecție Windows pentru profilul de domeniu.
3. Repornește `PC-01` și autentifică-te ca `ana`. Rulează `gpresult /scope user /r` în sesiunea Anei. Pe `PC-01`, rulează `gpresult /scope computer /r` într-o linie de comandă cu privilegii ridicate. Caută `Pilot-User` în rezultatele pentru utilizator și `Pilot-Computer` în rezultatele pentru calculator.

Dacă un utilizator din afara `PilotUsers` se autentifică pe `PC-01`, GPO-ul pentru calculator continuă să se aplice. Dacă Ana se autentifică pe un calculator de domeniu eligibil din afara `PilotComputers`, GPO-ul pentru utilizator continuă să i se aplice. Pe dispozitivele partajate, cum ar fi terminalele de tip chioșc, [procesarea în buclă](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing#loopback-processing-mode) este o excepție. În modul de îmbinare, Windows folosește și lista de GPO-uri a calculatorului pentru a stabili setările utilizatorului. În modul de înlocuire, folosește lista calculatorului în locul celei a utilizatorului.

GPO-urile oferă o configurabilitate extinsă, permițând administratorilor să definească setări în diverse domenii, cum ar fi:

1. **Politici de securitate**. Folosește GPO-uri pentru a configura Paravanul de protecție Windows, atribuirea drepturilor de utilizator și opțiunile de securitate.

2. **Instalarea și Configurarea Software-ului**: GPO-urile facilitează instalarea și configurarea automată a pachetelor software pe calculatoarele țintă. Administratorii pot defini GPO-uri care specifică ce aplicații software trebuie distribuite și instalate automat pe calculatoarele din domeniu. Această capacitate simplifică sarcinile de gestionare a software-ului și asigură configurații software consistente în întreaga rețea.

3. **Setări Desktop**: GPO-urile permit administratorilor să definească și să aplice setări desktop pe calculatoarele din rețea. Aceste setări pot include fundalul desktopului, configurațiile de screensaver, preferințele pentru bara de activități și alte aspecte vizuale sau funcționale ale mediului desktop. Folosind GPO-urile pentru setările desktop, organizațiile pot menține o experiență standardizată pentru utilizatori pe calculatoarele din rețea.

4. **Scripturi de Autentificare**: GPO-urile pot fi utilizate pentru a executa scripturi de autentificare, care sunt seturi de instrucțiuni ce rulează când un utilizator se conectează la calculatorul său. Scripturile de autentificare pot efectua diverse acțiuni, cum ar fi maparea unităților de rețea, conectarea la resurse de rețea, executarea de comenzi sau configurarea unor setări specifice utilizatorului. Aceasta permite administratorilor să automatizeze sarcini și configurații specifice utilizatorilor în timpul procesului de autentificare.

Versatilitatea și puterea GPO-urilor le fac un instrument vital pentru gestionarea eficientă a rețelei, aplicarea consecventă a politicilor și administrarea simplificată. Pentru a explora mai mult GPO-urile și a învăța cum să le folosești eficient, poți consulta [documentația oficială Microsoft despre Politica de Grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).

### Beneficiile utilizării GPO-urilor

**Obiectele de Politică de Grup (GPO)** oferă numeroase avantaje în gestionarea și configurarea setărilor din rețeaua ta. Iată câteva dintre beneficiile cheie:

1. **Gestionare și Configurare Centralizată**: GPO-urile îți permit să gestionezi și să configurezi centralizat setările pentru grupuri de calculatoare sau utilizatori din rețeaua ta. Această abordare centralizată simplifică administrarea și economisește timp și efort, în special în rețelele mari. În loc să configurezi manual setările pe fiecare calculator sau cont de utilizator, poți defini politicile o singură dată și acestea se aplică automat țintelor relevante.

2. **Aplicarea Consistentă a Politicilor**: Cu GPO-urile, poți aplica politici și setări în mod consecvent în întreaga rețea. Definind politici la nivel de domeniu sau unitate organizațională, te asiguri că toate calculatoarele și utilizatorii respectă configurațiile specificate. Această consistență sporește securitatea și reduce riscul vulnerabilităților sau configurărilor greșite care pot duce la breșe de securitate sau probleme operaționale.

3. **Automatizarea sarcinilor de administrare a rețelei**: GPO-urile permit automatizarea diverselor sarcini de administrare a rețelei, simplificând operațiunile și asigurând consistența. De exemplu, poți folosi GPO-urile pentru a automatiza **instalarea și configurarea software-ului**, permițând distribuirea pachetelor software către calculatoarele țintă fără intervenție manuală. De asemenea, poți impune **setări desktop** precum fundalul, screensaver-ul și opțiunile de securitate în întreaga rețea. GPO-urile permit și executarea **scripturilor de autentificare** care realizează acțiuni specifice la logarea utilizatorilor, cum ar fi maparea unităților de rețea sau rularea comenzilor personalizate.

Folosind puterea GPO-urilor, poți obține o administrare eficientă, aplicarea consistentă a politicilor și automatizarea simplificată a sarcinilor de administrare a rețelei. Acest lucru conduce în final la o productivitate, securitate și stabilitate sporite în mediul tău de rețea.

Pentru a afla mai multe despre GPO-uri și capabilitățile lor, poți consulta [documentația oficială Microsoft despre Group Policy](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).


### Ierarhia și moștenirea GPO

Windows procesează politica de grup în această ordine implicită. **Politică locală → site → domeniu → OU părinte → OU copil**. O **unitate organizațională (OU)** este un container din Active Directory care conține obiecte precum conturi de utilizator și de calculator. Active Directory stochează GPO-ul la nivelul domeniului. Legăturile stabilesc unde Windows îl ia în considerare pentru aplicare.

De exemplu, dacă asociezi un GPO cu unitatea organizațională `Marketing`, conturile eligibile din unitatea sa copil `Design` moștenesc, de regulă, setările. Când un GPO asociat cu `Design` configurează aceeași setare, acesta are, de regulă, prioritate. O **legătură cu aplicare forțată** sau **blocarea moștenirii** schimbă aceste reguli. Filtrele de securitate și WMI restrâng și mai mult lista conturilor cărora li se aplică un GPO asociat.

Consultă [documentația Microsoft despre procesarea politicii de grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) pentru regulile de prioritate și excepții.


### Consola de administrare a politicilor de grup (GPMC)
**Consola de administrare a politicilor de grup (GPMC)** este un instrument puternic care facilitează gestionarea **Group Policy Objects (GPO-uri)** în rețeaua ta. Oferă o interfață grafică prietenoasă pentru crearea, editarea și administrarea eficientă a GPO-urilor.

Cu GPMC, poți realiza diverse sarcini legate de administrarea GPO-urilor, inclusiv:

1. **Vizualizarea și gestionarea ierarhiei GPO**: GPMC îți permite să vizualizezi și să navighezi în ierarhia GPO din rețeaua ta. Poți înțelege ușor relația dintre diferitele GPO-uri și legătura lor cu **Unitățile Organizatorice (OU)**.
2. **Crearea și editarea GPO-urilor**: GPMC oferă opțiuni intuitive pentru crearea de GPO-uri noi. De exemplu, poți face clic dreapta pe un OU și selecta „Creează un GPO în acest domeniu și leagă-l aici.” Aceasta îți permite să asociezi ușor GPO-uri cu OU-uri specifice. Odată create, poți edita GPO-urile selectându-le în GPMC și făcând clic pe butonul „Editare”.
3. **Legarea GPO-urilor la OU-uri**: GPMC îți permite să legi GPO-uri la OU-uri specifice, asigurând aplicarea politicilor și setărilor definite în GPO-uri calculatoarelor și utilizatorilor corespunzători din acele OU-uri. Acest mecanism de legare ajută la implementarea configurațiilor țintite pentru diferite grupuri din rețeaua ta.
4. **Vizualizarea stării și setărilor GPO**: GPMC oferă informații detaliate despre starea și setările GPO-urilor tale. Poți verifica ușor politicile aplicate, configurațiile și detaliile moștenirii pentru fiecare GPO. Această vizibilitate îți permite să validezi și să depanezi eficient implementările GPO.
5. **Delegarea sarcinilor de administrare GPO**: GPMC suportă delegarea sarcinilor de administrare GPO către alți administratori. Această funcție îți permite să distribui responsabilități și să simplifici procesele de administrare GPO în cadrul organizației tale.

Instalează GPMC ca funcționalitate Windows Server sau prin **Instrumentele de administrare la distanță a serverului (RSAT)** pe un client Windows compatibil. Consultă [ghidul Microsoft pentru instalarea și gestionarea GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).


### Crearea și editarea GPO-urilor
Crearea și editarea **Group Policy Objects (GPO-uri)** este un proces relativ simplu folosind **Consola de administrare a politicilor de grup (GPMC)**. Pentru a crea un GPO nou, faci clic dreapta pe OU-ul unde dorești să fie legat GPO-ul și selectezi „Creează un GPO în acest domeniu și leagă-l aici”. Apoi poți da un nume GPO-ului și configura setările sale.
De exemplu, asociază un GPO pentru paravanul de protecție cu o unitate organizațională de test care conține conturi de calculator. Configurează opțiunile paravanului în **Configurație computer** și verifică rezultatul pe un calculator pilot înainte de a extinde aria legăturii.

Pentru a edita un GPO, pur și simplu selectați GPO-ul în GPMC și faceți clic pe butonul „Editare”. Aceasta va deschide **Editorul de Politici de Grup**, care vă permite să configurați setările din GPO. În cadrul Editorului de Politici de Grup, puteți naviga prin diferite categorii de politici și modifica setările acestora în funcție de cerințele dvs.
De exemplu, să presupunem că aveți un GPO existent care definește setările desktop pentru un grup de utilizatori. Puteți selecta GPO-ul în GPMC, faceți clic pe butonul „Editare” și apoi navigați la secțiunea „Configurare utilizator” din Editorul de Politici de Grup. De acolo, puteți modifica diverse setări legate de mediul desktop, cum ar fi fundalul, economizorul de ecran sau redirecționarea folderelor.

Atunci când creați și editați GPO-uri, este important să urmați **cele mai bune practici** pentru a vă asigura că GPO-urile dvs. sunt eficiente și funcționale. Aceasta include **testarea GPO-urilor** într-un mediu non-producție înainte de a le implementa în rețeaua dvs. și **documentarea configurațiilor GPO** pentru referințe viitoare. Urmarea acestor practici ajută la minimizarea riscului de consecințe neintenționate și asigură că GPO-urile dvs. sunt aliniate cu cerințele rețelei.

Pentru informații mai detaliate despre crearea și editarea GPO-urilor, puteți consulta [documentația oficială Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).

### Setări și configurații comune ale GPO-urilor

În ceea ce privește **Obiectele de Politică de Grup (GPO)**, există multe setări și configurații care pot fi utilizate pentru a gestiona și controla rețeaua dvs. Iată câteva dintre cele mai comune setări și configurații:

- **Politici de securitate**. Folosește GPO-uri pentru a configura Paravanul de protecție Windows, atribuirea drepturilor de utilizator și opțiunile de securitate.

- **Instalarea și configurarea software-ului**: GPO-urile oferă un mecanism puternic pentru **implementarea aplicațiilor** și **configurarea setărilor aplicațiilor** pe calculatoarele din rețea. Puteți utiliza GPO-urile pentru a instala automat pachete software, personaliza setările aplicațiilor și asigura configurații software consistente în întreaga rețea. De exemplu, puteți implementa instrumente de productivitate precum Microsoft Office sau aplicații specifice activității organizației dvs.

- **Setări desktop**: Cu ajutorul GPO-urilor, puteți defini și impune **setări desktop** pe calculatoarele din rețea. Aceasta include configurarea fundalului desktop, economizorului de ecran, preferințelor pentru bara de activități și altele. Prin impunerea unor setări desktop standardizate, puteți asigura o experiență utilizator consistentă și menține coeziunea vizuală în întreaga organizație.

- **Scripturi de autentificare**: GPO-urile permit executarea **scripturilor de autentificare** atunci când utilizatorii se conectează la calculatoarele lor. Aceste scripturi pot efectua diverse acțiuni, cum ar fi maparea unităților de rețea, conectarea la resurse, executarea comenzilor sau configurarea setărilor specifice utilizatorului. Scripturile de autentificare automatizează sarcinile repetitive și permit personalizarea mediului utilizatorului în timpul autentificării.

- **Setări Microsoft Edge**. Folosește șabloanele administrative Edge pentru a gestiona opțiuni precum pagina de pornire și setările proxy. Consultă [ghidul Microsoft pentru configurarea Edge cu politica de grup](https://learn.microsoft.com/en-us/deployedge/configure-microsoft-edge).

- **Setări Windows Update**: GPO-urile vă permit să configurați **setările Windows Update** pe calculatoarele din rețea. Puteți specifica politici de actualizare automată, programa instalarea actualizărilor și controla comportamentul actualizărilor. Aceasta asigură că calculatoarele din rețeaua dvs. rămân actualizate cu cele mai recente patch-uri de securitate și actualizări de funcționalitate.

Microsoft prezintă modul în care [aria de aplicare și filtrarea politicii de grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope) stabilesc cui i se aplică aceste setări.

Folosind puterea GPO-urilor și personalizând aceste setări pentru a se potrivi obiectivelor organizației dvs., puteți stabili un mediu de rețea bine gestionat și controlat, adaptat cerințelor dvs. specifice.

### Depanarea problemelor GPO

Începe cu utilizatorul și calculatorul afectat. Rezultatele arată ce politici a aplicat Windows sesiunii și dispozitivului respectiv.

- **Lipsește un GPO**. În sesiunea utilizatorului afectat, rulează `gpresult /scope user /r`. Pentru politica de calculator, rulează `gpresult /scope computer /r` într-o linie de comandă cu privilegii ridicate pe dispozitivul afectat. Dacă GPO-ul lipsește, verifică unitatea organizațională a contului, starea legăturii, secțiunea GPO relevantă și eventualele filtre de securitate sau WMI.
- **Are prioritate setarea greșită**. Verifică într-un raport GPResult în format HTML care setare se aplică și ce GPO are prioritate. În GPMC, **Rezultatele politicii de grup** afișează rezultatele observate, iar **Modelarea politicii de grup** simulează modificările propuse.
- **Rezultatele diferă între controlerele de domeniu**. Verifică atât replicarea containerului GPO în Active Directory, cât și replicarea fișierelor sale în SYSVOL.

Folosește [ghidul de depanare cu GPResult](/articles/gpresult-troubleshoot-group-policy/) pentru a genera un raport HTML și a înțelege de ce lipsesc sau au fost respinse politicile. Pentru a compara rapoartele înainte și după fiecare modificare, urmați [exercițiul GPResult într-o singură unitate organizațională de test](/articles/group-policy-not-applying-gpresult/).

Urmează [ghidul Microsoft pentru depanarea politicii de grup](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) ca să colectezi raportul GPResult și să verifici jurnalul de evenimente al politicii de grup. [Documentația comenzii `gpresult`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) prezintă opțiunile de raportare.

### Cele mai bune practici pentru gestionarea GPO

Pentru a maximiza eficacitatea și eficiența **Obiectelor de Politică de Grup (GPO)**, trebuie să urmați **cele mai bune practici pentru gestionarea GPO**. Respectând aceste practici, puteți asigura funcționarea lină a **sarcinilor de administrare a rețelei**. Iată câteva practici recomandate:

- **Testați GPO-urile într-un mediu non-producție**: Înainte de a implementa GPO-urile în rețeaua de producție, trebuie să **le testați într-un mediu non-producție**. Acest lucru vă permite să identificați și să corectați eventualele probleme sau conflicte înainte de a afecta rețeaua live.

- **Documentați configurațiile GPO**: **Documentarea configurațiilor GPO** este esențială pentru referințe viitoare și depanare. Această documentație ar trebui să includă detalii precum **scopul GPO-ului**, **setările** sale și orice **dependețe sau cerințe**.

- **Folosiți nume descriptive**: Atribuiți **nume descriptive și semnificative** GPO-urilor. Numele clare și intuitive facilitează identificarea scopului sau funcției fiecărui GPO, mai ales când gestionați multe GPO-uri în rețeaua dvs.

- **Restrânge aria de aplicare prin filtrare**. O legătură GPO stabilește aria inițială. Filtrarea de securitate restrânge lista utilizatorilor sau a calculatoarelor eligibile pe baza permisiunilor. Filtrarea WMI evaluează condițiile pe calculatorul țintă.

- **Evitați supraîncărcarea GPO-urilor**: Deși GPO-urile oferă o mare flexibilitate, este important să **evitați supraîncărcarea lor**. Includerea prea multor setări sau configurații într-un singur GPO poate face dificilă gestionarea și depanarea. În schimb, luați în considerare crearea de GPO-uri separate pentru scopuri sau configurații diferite, menținând fiecare GPO concentrat pe un set specific de setări.

Prin implementarea acestor cele mai bune practici, puteți optimiza gestionarea GPO-urilor, simplifica sarcinile de configurare a rețelei și asigura funcționarea consecventă și eficientă a rețelei dvs.

Pentru îndrumări suplimentare privind cele mai bune practici în gestionarea GPO, puteți consulta **documentația oficială Microsoft despre gestionarea Politicii de Grup**. Această resursă oferă informații detaliate și recomandări pentru a vă ajuta să gestionați eficient GPO-urile în rețeaua dvs.

## Concluzie

{{< figure src="gpo-hierarchy-inheritance-active-directory.webp" alt="Diagramă care arată ierarhia și moștenirea GPO-urilor în cadrul unui domeniu Active Directory, de la GPO-urile la nivel de domeniu până la GPO-urile unităților organizaționale" >}}

În concluzie, **Obiectele de Politică de Grup (GPO)** oferă beneficii semnificative în gestionarea și configurarea setărilor într-o rețea Windows. Folosind ierarhia și moștenirea GPO, utilizând Consola de Management a Politicii de Grup (GPMC) și respectând cele mai bune practici, puteți gestiona eficient GPO-urile și menține consistența în rețeaua dvs.

GPO-urile oferă control centralizat asupra aspectelor critice precum **politicile de securitate**, **instalările de software** și **setările desktopului**. Acest nivel de control ajută la impunerea configurațiilor standardizate, sporirea securității și simplificarea sarcinilor de administrare a rețelei.

Alege unde creezi legătura în funcție de locația contului vizat. În modul implicit de procesare, folosește unitatea organizațională a contului de calculator pentru setările dispozitivului și unitatea organizațională a contului de utilizator pentru setările utilizatorului. Verifică ambele rezultate pe un calculator pilot înainte de a aplica GPO-urile pe scară mai largă.

**Consola de Management a Politicii de Grup (GPMC)** este un instrument puternic care facilitează gestionarea și administrarea GPO-urilor. Oferă o interfață cuprinzătoare pentru crearea, editarea și legarea GPO-urilor la containerele potrivite din rețeaua dvs. De asemenea, GPMC vă permite să efectuați sarcini avansate precum backup și restaurare, raportare și delegarea permisiunilor administrative.

Când depanați problemele GPO, instrumente precum **GPResult** și **Modelarea Politicii de Grup** pot ajuta la diagnosticarea și rezolvarea problemelor. GPResult vă permite să vizualizați setările GPO aplicate unui anumit calculator sau utilizator, în timp ce Modelarea Politicii de Grup vă permite să simulați aplicarea GPO-urilor pentru a identifica eventuale conflicte sau discrepanțe.

Urmând **cele mai bune practici pentru gestionarea GPO**, inclusiv testarea GPO-urilor într-un mediu non-producție, documentarea configurațiilor, folosirea numelor descriptive, implementarea filtrării de securitate și evitarea supraîncărcării, puteți optimiza eficacitatea și eficiența GPO-urilor dvs.

În general, GPO-urile ajută administratorii IT să simplifice sarcinile de administrare a rețelei, să impună configurații consistente și să sporească securitatea în rețelele Windows. Adoptarea GPO-urilor și a instrumentelor și practicilor asociate poate îmbunătăți semnificativ administrarea IT și contribui la un mediu de rețea bine gestionat.

Pentru informații suplimentare și îndrumări detaliate privind gestionarea GPO-urilor, puteți consulta **documentația oficială Microsoft despre Politica de Grup**. Această resursă oferă informații cuprinzătoare, exemple și cele mai bune practici pentru a vă ajuta să utilizați eficient GPO-urile în rețeaua dvs.

## Referințe

- [Prezentare generală a Politicii de Grup - Documentație Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)
- [Consola de gestionare a politicii de grup (GPMC) pe Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Depanarea Politicii de Grup - Documentație Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)
- [Aria de aplicare și filtrarea politicii de grup pe Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
