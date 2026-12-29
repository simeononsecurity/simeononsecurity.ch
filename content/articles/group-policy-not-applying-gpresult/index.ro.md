---
title: "Politica de grup nu se aplică? Diagnostichează problema cu GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Folosește GPResult pentru a găsi legături GPO lipsă, refuzuri de securitate și setări suprascrise de alt GPO."
genre: ["Administrare Windows", "Depanarea sistemelor"]
tags: ["Politică de grup", "GPResult", "Active Directory", "Prioritatea GPO"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Ilustrație cu o lupă deasupra unor pagini de raport suprapuse lângă o stație de lucru"
coverCaption: ""
---

Configurezi o politică pentru computere în Active Directory, dar stația de lucru continuă să folosească vechea setare. De ce nu se aplică politica de grup? Rulează GPResult pe computerul afectat și verifică trei lucruri, în această ordine. **Obiectul GPO se află în domeniul de aplicare? Computerul a trecut de filtrarea de securitate? Care obiect GPO a avut prioritate pentru setare?**

La finalul exercițiului vei avea șase rapoarte HTML și o fișă de diagnosticare care asociază fiecare modificare cu rezultatul ei. Pentru a recapitula legăturile și moștenirea, citește [prezentarea obiectelor politicii de grup](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Pregătește o unitate organizațională de test și salvează rapoartele

Folosește un domeniu Active Directory care nu este în producție, o singură unitate organizațională (OU) numită `GPResult-Lab` și o singură stație de lucru numită `LAB-PC01`, asociată domeniului, cu Windows 11 Pro sau Enterprise x64. Plasează **contul computerului** direct în OU de test. Folosește un cont autorizat să gestioneze obiectele GPO de laborator și legăturile lor. Asigură-te că ai și acces de administrator local pe client.

În Consola de gestionare a politicii de grup (GPMC), creează două obiecte GPO fără legături, numite `LAB-GP-Target` și `LAB-GP-Override`. În fiecare, editează **Configurație computer > Politici > Șabloane administrative > Sistem > Afișează mesaje de stare foarte detaliate**. Pentru obiectul țintă selectează **Activat**, iar pentru cel care îl suprascrie selectează **Dezactivat**. Lasă configurația computerului activă în ambele obiecte, păstrează filtrarea de securitate implicită și nu adăuga niciun filtru WMI. Înainte de a începe, verifică moștenirea politicii de grup în OU de test pentru a identifica obiecte GPO concurente. Microsoft documentează [setarea pentru mesajele de stare detaliate](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Rulează comenzile următoare pe `LAB-PC01` într-o fereastră **Linie de comandă** deschisă cu drepturi de administrator. Folosește un folder local nou pentru fiecare rulare. Înainte de a salva raportul, așteaptă finalizarea cu succes a procesării politicii de computer. Executați comenzile pe rând. Opriți-vă dacă pregătirea dosarului sau actualizarea politicii eșuează.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Deschide fișierul HTML și verifică numele computerului, ora ultimei procesări a politicii și controlerul de domeniu. În rezultatele computerului, caută numele obiectului GPO, apoi setarea politicii și **Obiectul GPO câștigător**. GPResult citește setul rezultat de politici (RSoP) de la ultima procesare. GPUpdate solicită un nou ciclu de procesare. Consultă documentația Microsoft pentru comenzile [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) și [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Compară trei perechi de rapoarte, înainte și după modificări

Aceste **fragmente de raport cu rol ilustrativ** arată rezultatele așteptate. Generează fișierele HTML pe propriul sistem Windows și folosește în fișa de diagnosticare mesajele exacte din rapoartele tale.

### 1. Obiectul GPO este în afara domeniului de aplicare

Cât timp niciunul dintre obiectele GPO nu este legat, raportul `01-scope-before.html` nu ar trebui să afișeze `LAB-GP-Target` nici printre obiectele aplicate, nici printre cele refuzate. În GPMC, confirmă că obiectul țintă nu are o legătură în `GPResult-Lab`, la niciun nivel superior aplicabil și la niciun site aplicabil. Leagă obiectul țintă la OU de test. Lasă fără legătură obiectul care îl suprascrie.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Raport | Fragment așteptat |
|--------|------------------|
| **Înainte** | `LAB-GP-Target` lipsește |
| **După** | `LAB-GP-Target` este aplicat. Obiectul țintă are prioritate cu valoarea **Activat**. |

### 2. Filtrarea de securitate refuză aplicarea obiectului GPO

Păstrează legătura pentru obiectul țintă. În permisiunile din **Delegare > Complex**, păstrează permisiunea **Citire** pentru **Utilizatori autentificați** și debifează **Permitere** la permisiunea **Aplicare politică de grup**. Lasă caseta Refuzare debifată și verifică dacă computerul de test nu primește permisiunea de aplicare în alt mod. Actualizează politica și salvează raportul de dinaintea modificării.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

În **Domeniu de aplicare > Filtrare de securitate** din obiectul GPO țintă, adaugă `LAB-PC01` ca obiect de tip computer. Verifică dacă acesta are acum permisiunile **Citire** și **Aplicare politică de grup**. Actualizează politica și salvează raportul de după modificare. Dacă nu apare calculatorul, selectați **Tipuri de obiecte > Computere** în fereastra de selecție.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Raport | Fragment așteptat |
|--------|------------------|
| **Înainte** | Raportul indică faptul că filtrarea de securitate a refuzat aplicarea obiectului `LAB-GP-Target`. |
| **După** | `LAB-GP-Target` este aplicat. Obiectul țintă are prioritate cu valoarea **Activat**. |

### 3. Alt obiect GPO are prioritate pentru setare

Păstrează permisiunile funcționale ale obiectului țintă. Leagă `LAB-GP-Override` la aceeași OU și pune-l pe **poziția 1 în ordinea legăturilor**. În aceeași OU, legătura cu numărul cel mai mic are de regulă prioritate. Consultă [regulile Microsoft de procesare a politicii de grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing).

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

În fila **Obiecte legate ale politicii de grup** din OU, mută `LAB-GP-Target` pe poziția 1 în ordinea legăturilor. Lasă ambele legături active. Actualizează politica și salvează raportul de după modificare.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Raport | Fragment așteptat |
|--------|------------------|
| **Înainte** | Ambele obiecte GPO sunt aplicate. Obiectul care suprascrie are prioritate cu valoarea **Dezactivat**. |
| **După** | Ambele obiecte GPO sunt aplicate. Obiectul țintă are prioritate cu valoarea **Activat**. |

## Salvează fișa de diagnosticare și readu laboratorul la starea inițială

Folosește exemplul completat drept șablon. Atașează fiecare pereche de rapoarte la tichet sau la depozitul aprobat pentru dovezi. Include **ora procesării politicii și controlerul de domeniu din fiecare raport**. Restricționează accesul la fișierele HTML, deoarece acestea identifică echipamente, conturi, grupuri și setări de politică.

| Câmp din fișă | Exemplu din laborator |
|--------------|-------------|
| **Țintă** | `LAB-PC01`, domeniu de aplicare pentru computer, unitatea organizațională `GPResult-Lab` |
| **Setare așteptată** | Afișează mesaje de stare foarte detaliate, **Activat** |
| **Domeniu de aplicare** | `01-scope-before.html` / `01-scope-after.html`. Am adăugat legătura la OU. Obiectul țintă a devenit vizibil și s-a aplicat. |
| **Securitate** | `02-security-before.html` / `02-security-after.html`. Am acordat computerului de test permisiunile Citire și Aplicare politică de grup. Refuzul a dispărut. |
| **Prioritate** | `03-precedence-before.html` / `03-precedence-after.html`. Am mutat legătura țintei pe poziția 1. Obiectul țintă a preluat prioritatea de la cel care îl suprascria. |

Copiați aceste câmpuri în tichet pentru fiecare fișier HTML.

```text
Fișierul raportului:
Ora capturii și fusul orar:
Ora ultimei procesări a politicii calculatorului:
Controlerul de domeniu:
Starea GPO sau motivul refuzului:
GPO cu prioritate și valoarea setării:
```

Dacă raportul continuă să afișeze date vechi sau actualizarea eșuează, folosește **Vizualizator evenimente > Jurnale de aplicații și servicii > Microsoft > Windows > GroupPolicy > Operațional**. Identifică ciclul eșuat după **ActivityID**, apoi verifică eroarea înregistrată și controlerul de domeniu care a procesat politica. După o modificare, verifică dacă noua stare a obiectului GPO și a legăturii a ajuns la client prin replicarea domeniului înainte de a face alte schimbări. Dacă problema ține de politica aplicată utilizatorului, colectează rezultatele utilizatorului afectat în sesiunea acestuia cu `gpresult /scope user /h user.html`. [Ghidul Microsoft de depanare a politicii de grup](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) arată cum să corelezi evenimentele.

La final, elimină doar cele două legături de laborator, actualizează politica de computer și salvează un raport după curățare. Verifică dacă ambele obiecte GPO de laborator lipsesc și compară setarea cu valoarea de referință inițială. Păstrează perechea de rapoarte înainte și după pentru fiecare decizie, astfel încât următorul administrator să vadă ce s-a schimbat și de ce.
