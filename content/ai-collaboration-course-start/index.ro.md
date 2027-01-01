---
title: "Curs de colaborare cu IA: revizuire, publicare și recuperare"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Construiește fluxuri de lucru cu IA supuse revizuirii în GitHub, Confluence și Jira. Testează permisiunile, verifică publicarea și remediază livrările parțiale."
educationalLevel: "Începător până la avansat"
genre: ["Inteligență artificială", "Colaborare în echipă", "Inginerie software"]
tags: ["curs de colaborare cu AI", "GitHub", "Confluence Cloud", "Jira Cloud", "autoritatea surselor", "aprobare umană", "manifest de context", "predare către agent", "laborator sintetic", "RAG"]
course_landing: true
course_keywords: ["colaborare cu AI", "Confluence Cloud", "Jira Cloud", "autoritatea surselor", "aprobare umană", "predare către agent", "laborator sintetic"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Ilustrație cu profesioniști care examinează munca comună de proiect într-un spațiu de lucru de securitate cibernetică"
coverCaption: ""
---

**Construiește două fluxuri complete de colaborare cu AI** pentru dezvoltatori, personal de operațiuni și contribuitori fără cunoștințe de cod. Du o singură schimbare sintetică de retenție prin varianta GitHub-first și prin varianta GitHub cu Confluence Cloud și Jira Cloud. Fiecare traseu produce înregistrări de surse, dovezi de revizuire, istoric de publicare, înregistrări de recuperare și o predare către o sesiune nouă.

## Ce vei construi

**Proiectul fictiv este `export-service-lab`.** Retenția aprobată începe de la șapte zile. Propunerea ta o schimbă la treizeci de zile. Nu sunt implicate date de producție sau sarcini de ștergere. Exercițiul testează autoritatea și coordonarea, nu cerințe de conformitate.

| Traseu | Case autoritare | Artefact final |
|---|---|---|
| **GitHub-first** | Politica depozitului, cerințe, implementare, runbook | PR revizuit, jurnal de consistență, Issue, predare |
| **Mediu de lucru mixt** | Implementare în GitHub, cerință și runbook în Confluence, livrare în Jira | Propunere corectată și registru între sisteme |

**Acest curs implementează [cadrul de colaborare cu AI](/articles/one-source-many-tools-ai-collaboration-framework/).** Cadrul explică proprietatea. Aceste lecții oferă proceduri exacte, politici copiabile, exemple lucrate, verificare, teste negative, depanare, revenire și exerciții. Alegerile de politică ale cursului nu sunt valori implicite ale furnizorilor.

## Înainte de a începe

**Cine:** contribuitor, proprietar de produs, proprietar de operațiuni, responsabil de întreținere și cel care publică. Atribuie persoane în mod privat. Folosește persoane separate sau identități de test aprobate de organizație pentru testele de refuz. Nu crea conturi suplimentare înșelătoare pentru a simula o revizuire independentă.

**Ce și unde:** un depozit GitHub de unică folosință, un instrument de codare sau chat aprobat dacă dorești, și medii sandbox dedicate Confluence și Jira Cloud pentru traseul mixt. Python 3.10 sau o versiune mai nouă rulează laboratorul local fără pachete. Contribuitorii care lucrează doar în browser îi cer responsabilului de întreținere să ruleze verificările.

**Când și de ce:** începe înainte de a conecta integrări cu drept de scriere. Rezervă aproximativ 10 până la 14 ore plus revizuire pentru un pilot de o săptămână. Finalizează traseul GitHub-first înainte de a repeta schimbarea în traseul mixt. Scopul este o livrare revizuită care poate fi reconstruită, nu acordul dintre doi asistenți.

**Limitele planului:** protecția GitHub depinde de plan și vizibilitate. Confluence Free nu are restricții de conținut. Jira Free nu are scheme de permisiuni configurabile. Lecțiile de configurare explică limitele și oferă referințe oficiale. Nu este necesar niciun conector de chat plătit anume, agent de codare găzduit, funcție Rovo sau aplicație din marketplace.

**Planifică timpul.** Cele 10–14 ore acoperă săptămâna pilot. Cele opt lecții durează între 9 h 45 min și 11 h 30 min. Proiectul final despre păstrarea datelor adaugă 8–12 ore. Rezervă aproximativ 17 h 45 min până la 23 h 30 min pentru studiu și execuție în ordine, plus verificarea. La nevoie, programează proiectul separat.

**Verificare de pregătire:** deschide un depozit GitHub, identifică ramura lui implicită, explică ce schimbă un PR și citește o mică înregistrare JSON precum `{"retention_days": 7}`. Pentru verificările locale, confirmă că Python și Git rulează în terminalul tău. Pentru munca doar în browser, finalizează lecțiile de fundamentare, depozit și browser împreună cu un responsabil de întreținere. Nu trebuie să rulezi lecția despre agent și Actions pentru a trimite un Issue.

**Punte pentru prima configurare:** Creează un cont GitHub conform politicii organizației tale și roagă un responsabil de întreținere să creeze un depozit de unică folosință. Instalează Git de pe [Programe de instalare Git](https://git-scm.com/downloads) și Python 3.10 sau o versiune mai nouă de pe [Programe de instalare Python](https://www.python.org/downloads/). Deschide Terminal pe macOS sau Linux, ori PowerShell pe Windows. Rulează `git --version` și `python3 --version` pe macOS sau Linux, ori `git --version` și `py -3 --version` pe Windows. Fiecare comandă trebuie să afișeze o versiune. Dacă lipsește o comandă, instalează instrumentul înainte de traseul local. [Ghidul de autentificare](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github) al GitHub explică metodele de conectare acceptate. Nu pune parole sau tokenuri într-un depozit.

**Verificare de mediu pentru începători:** Folosește un calculator personal de unică folosință sau o stație de laborator oferită de curs, nu un server de producție. Salvează arhiva ZIP într-un dosar pe care îl deții și extrage-o într-un dosar nou și gol cu managerul de fișiere. Deschide dosarul extras și confirmă că `check.py`, `test_check.py` și `baseline/` apar împreună. În Terminal pe macOS sau Linux, intră în acel dosar cu `cd` și verifică `pwd` și `python3 --version`. În PowerShell pe Windows, folosește `Set-Location` pentru a intra în dosar și verifică `Get-Location` și `py -3 --version`. Copiază calea dosarului din managerul de fișiere când tastarea este predispusă la erori. Dacă Python lipsește, instalează-l din programul oficial de instalare indicat și redeschide terminalul. Dacă Git lipsește, instalează-l din descărcarea oficială indicată și redeschide terminalul. Dacă fișierele extrase sunt imbricate cu un nivel mai adânc decât te așteptai, intră în dosarul care conține `check.py` înainte de a rula o comandă de lecție. Nu rula laboratorul din previzualizarea ZIP sau dintr-un director de sistem protejat. Un cursant fără permisiunea de a instala instrumente folosește ruta Issue în browser împreună cu un responsabil de întreținere și notează verificările locale ca blocate.

**Repetiție Git inofensivă:** Creează un dosar de unică folosință în managerul de fișiere și deschide un terminal acolo. Rulează `git init`. Salvează un fișier `practice.txt` cu o singură linie folosind un editor de text. Rulează `git add practice.txt`, apoi `git commit -m "Practice commit"`. Dacă Git cere o identitate de autor, rulează `git config user.name "Your approved name"` și `git config user.email "your-approved-email@example.com"` în acest depozit de repetiție. Înlocuiește ambele exemple cu datele contului tău aprobat, apoi reîncearcă commitul. Aceste comenzi setează identitatea doar pentru acest depozit. `git status` trebuie să raporteze un arbore de lucru curat. Această repetiție locală nu publică nimic. Lecția despre depozit acoperă ruta la distanță și verificarea ei.

## Termeni de care ai nevoie mai întâi

| Termen | Sensul în acest curs |
|---|---|
| **Autoritate** | Înregistrarea numită al cărei proprietar decide un fapt anume, cum ar fi retenția aprobată |
| **Ramura protejată** | O ramură GitHub cu reguli care guvernează schimbările directe și îmbinările |
| **Pull request (PR)** | O propunere de schimbare a unei ramuri, pentru revizuire înainte de îmbinare |
| **Copie locală** | Fișierele depozitului de pe calculatorul tău |
| **Depozit la distanță** | Locația găzduită a depozitului conectată la o copie locală |
| **Ramura** | O linie numită de commituri folosită pentru a izola schimbările propuse |
| **Commit** | O copie salvată a schimbărilor selectate, cu un identificator |
| **Manifest** | Un fișier care notează reviziile și hashurile surselor folosite la o verificare |
| **Revizuire legată de versiune** | Aprobarea unei anumite versiuni a propunerii și a versiunilor sursă din spatele ei |
| **Recitire** | Deschiderea din nou a înregistrărilor publicate pentru a confirma valorile lor finale |
| **Generare augmentată prin recuperare (RAG)** | Furnizarea unui text sursă selectat unui răspuns AI în momentul cererii |
| **Încorporare și bază de date vectorială** | O reprezentare numerică a textului și un depozit folosit pentru a găsi text similar. Ambele sunt opționale aici |

**Folosește ruta GitHub-first când accesul la mediul de lucru lipsește.** Finalizarea modulelor 1 până la 4 și a proiectului final GitHub-first produce un rezultat parțial de curs. Standardul complet de finalizare pe două trasee cere exercițiile din mediul de lucru mixt.

| Traseu | Acces de pregătit înainte de a începe |
|---|---|
| **GitHub-first** | Un depozit de unică folosință, un responsabil de întreținere, conturi separate de contribuitor și revizor, și protecție de ramură disponibilă pentru planul și vizibilitatea lui |
| **Mediu de lucru mixt** | Acces GitHub-first plus medii sandbox Confluence și Jira Cloud administrate de companie, drepturi de administrator pentru configurare, conturi separate de contribuitor și proprietar, și planuri care susțin controalele de permisiuni din modulele 5 și 6 |

**Verifică controalele planului în lecțiile de configurare înainte de a invita cursanți.** Dacă un control lipsește, marchează testul lui live ca blocat și finalizează ruta GitHub-first. Un refuz simulat nu înlocuiește un refuz al platformei.

## Modulele cursului

| # | Lecție | Artefact pentru cititor |
|---|---|---|
| **1** | [Fundamentul pilotului](/articles/ai-collaboration-pilot-foundation/) | Cartă, registru de autoritate, politică, matrice de teste |
| **2** | [Configurarea depozitului GitHub](/articles/ai-collaboration-github-repository/) | Harta surselor, proprietari, graniță protejată · [Identifică proprietarul din ramura de bază](/articles/ai-collaboration-github-repository/#find-code-owner-from-base-branch) |
| **3** | [Adaptoare de agent și Actions](/articles/ai-collaboration-github-agents-actions/) | Adaptoare, manifest, verificare a bazei de încredere · [Identifică revizia validată de CI](/articles/ai-collaboration-github-agents-actions/#match-ci-to-current-pr-revision) |
| **4** | [Contribuții din browser](/articles/ai-collaboration-github-browser-workflow/) | Issue, PR revizuit, predare pentru neprogramatori |
| **5** | [Configurarea Confluence și Jira](/articles/ai-collaboration-confluence-jira-setup/) | Pagini de autoritate și dovezi de permisiuni · [Identifică restricția de pe pagina părinte](/articles/ai-collaboration-confluence-jira-setup/#locate-parent-page-restriction) · [Verifică permisiunile suprapuse în Jira](/articles/ai-collaboration-confluence-jira-setup/#check-overlapping-jira-role-grants) |
| **6** | [Publicare între sisteme](/articles/ai-collaboration-confluence-jira-publication/) | Propunere corectată și registru de publicare · [Evaluează expirarea timpului de răspuns când pagina rămâne neschimbată](/articles/ai-collaboration-confluence-jira-publication/#hold-an-unresolved-write) |
| **7** | [Recuperare bazată pe hartă](/articles/ai-collaboration-map-first-retrieval/) | Procedură de căutare și evaluare RAG opțională · [Evaluează un refuz fără dovezi de context](/articles/ai-collaboration-map-first-retrieval/#grade-retrieval-with-missing-context-evidence) |
| **8** | [Derivă, recuperare și predări](/articles/ai-collaboration-drift-recovery-handoffs/) | Decizie de recuperare și verificare nouă · [Evaluează predarea când recuperarea este suspendată](/articles/ai-collaboration-drift-recovery-handoffs/#review-handoff-while-recovery-held) |
| **9** | [Proiectul final de retenție](/articles/ai-collaboration-retention-capstone/) | Două rulări și acceptare independentă · [Evaluează un refuz cu dovezi incomplete](/articles/ai-collaboration-retention-capstone/#grade-access-without-retrieval-evidence) · [Verifică ce revizie au aprobat responsabilii](/articles/ai-collaboration-retention-capstone/#grade-approvals-after-scope-change) · [Verifică dacă evaluatorii sunt persoane diferite](/articles/ai-collaboration-retention-capstone/#check-that-approvals-come-from-separate-reviewers) |

## Cum să îl folosești

1. **Aprobă fundamentul** înainte de a conecta instrumente.
2. **Finalizează modulele 2 până la 4** pentru contribuțiile GitHub ale agentului de codare și ale browserului sau chatului.
3. **Finalizează modulele 5 și 6** pentru a păstra autoritatea mediului de lucru între sisteme.
4. **Rulează modulele 7 și 8** pentru descoperire, derivă, refuz, recuperare și predare.
5. **Livrează proiectul final** pe ambele trasee și obține o revizuire independentă.

**Păstrează fiecare artefact pentru modulul următor.** Lecțiile explică cine acționează, ce se schimbă, când să continui, unde se află dovezile, de ce contează controlul și cum să îl verifici. Exemplele lucrate sunt ilustrative. Rezultatele așteptate devin observații doar după ce sandboxul tău produce dovezi.

## Descarcă laboratorul

**[Arhiva laboratorului sintetic](/downloads/ai-collaboration-lab.zip)** conține înregistrări de bază, un validator Python, un runbook și zece teste unitare. Extrage-o într-un director gol și urmează modulul 1. Nu face apeluri de rețea și nu cere acreditări.

**Validatorul nu este un serviciu de aprobare.** El detectează derive ale octeților sursă și înregistrări inconsistente de cerințe, configurare, propuneri și runbook. Permisiunile live, identitatea, aprobarea proprietarului și publicarea externă cer teste separate de curs.

## Standard de finalizare

| Caz | Demonstrație cerută |
|---|---|
| **Schimbare aprobată** | Revizuire și recitire consecventă a publicării |
| **Context învechit** | Bază schimbată respinsă |
| **Scriere neautorizată** | Contribuitor refuzat de controalele platformei |
| **Conflict** | Proprietarul autorității reconciliază sursele |
| **Publicare parțială** | Livrare incompletă rămasă vizibilă |
| **Refuz de acces** | Text protejat absent dintr-o sarcină neautorizată |
| **Recuperare** | Finalizare sau compensare revizuită |
| **Predare** | Sesiune nouă care citește sursele independent |

**Finalizarea cere dovezi observate.** Marchează controalele lipsă ca blocate. Succesul sintetic susține un alt pilot delimitat, nu o autorizare automată pentru producție.

**Rând de dovezi exemplu, doar ilustrativ:** testul de scriere neautorizată GitHub-first. Rolul actorului: contribuitor. Revizia inițială a lui `main`: notează commitul sandboxului. Încercare: push direct cu o editare sintetică inofensivă. Așteptat: respingere de la server. Observat: introdu răspunsul real al terminalului sau marchează ca nerulat. Revizia finală: citește din nou `main` și notează commitul lui. Dovezi: `github-first/03-unauthorized-write.md`. Revizor: responsabil de întreținere independent. Nu marca acest rând ca trecut până când sandboxul nu furnizează răspunsul și revizia neschimbată.

**Compară verificările făcute după publicare.** În traseul combinat, sursa din GitHub și pagina din Confluence afișează schimbarea aprobată privind păstrarea datelor, iar Jira trimite încă la revizia anterioară. Marchează publicarea drept parțială și consemnează revizia văzută la fiecare destinație. Cere responsabilului să aprobe finalizarea publicării sau o măsură compensatorie. Verifică toate cele trei destinații înainte de a schimba starea.

## Pași următori

**Începe cu [Fundamentul pilotului](/articles/ai-collaboration-pilot-foundation/)**. După proiectul final, revizuiește modul de tratare al furnizorului, testele de rulare, secretele, implementarea și accesul la producție înainte de a alege un alt pilot. Revino la [Cursuri și ghiduri (în engleză)](https://simeononsecurity.com/courses-and-playbooks/) pentru studiu conex.

{{< centerbutton href="/articles/ai-collaboration-pilot-foundation/" >}}
  Începe fundamentul pilotului
{{< /centerbutton >}}
