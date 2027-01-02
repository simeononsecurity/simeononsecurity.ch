---
title: "CompTIA SecAI+ CY0-001: Securizarea sistemelor IA: verifică accesul și datele"
date: 2025-01-01
lastmod: 2027-01-02
toc: true
draft: false
description: "Testează accesul autorizat la surse și compară afișarea mascată cu datele trimise modelului."
genre: ["Curs CompTIA SecAI+", "Securizarea sistemelor de IA", "Învățare automată adversarială", "Securitatea LLM", "Amenințări IA", "MITRE ATLAS", "OWASP", "Securitatea IA", "CY0-001", "Securitate cibernetică"]
tags: ["CompTIA SecAI+", "CY0-001", "OWASP LLM Top 10", "OWASP ML Security Top 10", "MITRE ATLAS", "MIT AI Risk Repository", "injecție de prompt", "ocolirea restricțiilor modelului", "otrăvirea modelului", "otrăvirea datelor", "atac cu backdoor", "atac troian", "inversarea modelului", "furtul modelului", "inferența de apartenență", "denaturarea modelului", "atac prin învățare prin transfer", "atac asupra integrității rezultatelor", "gestionarea nesigură a rezultatelor", "agenție excesivă", "supraîncredere", "garduri de protecție ale modelului", "firewall de prompturi", "lanțul de aprovizionare al IA", "privilegiu minim"]
cover: "/img/cover/comptia-secai-plus-securing-ai-systems.webp"
coverAlt: "O ilustrație a unui sistem de IA securizat cu straturi de protecție în jurul unui model de IA, cu elemente vizuale precum criptare, controlul accesului și sisteme de monitorizare, pe un fundal întunecat."
coverCaption: "Apărați sistemele de IA împotriva atacurilor adversariale pentru examenul CY0-001"
archive-tags: ["jailbreaking"]
---

[Faceți clic aici pentru a reveni la pagina cursului CompTIA SecAI+ (în engleză)](https://simeononsecurity.com/secai-plus-start/)

**Securizarea sistemelor de IA** reprezintă **40%** din examenul **CompTIA SecAI+ (CY0-001)**, ceea ce îl face de departe cel mai ponderat domeniu. Acest domeniu acoperă modul în care modelați amenințările, controlați și monitorizați sistemele de IA, apoi modul în care investigați atacurile și alegeți controale compensatorii. *Petreceți cea mai mare parte a timpului de studiu aici. Asociază amenințările cu mai multe măsuri de protecție și stabilește ce dovezi trebuie strânse la fiecare retestare.*

Sistemele de IA extind suprafața de atac. Modelul, datele de antrenament, prompturile, rezultatele, agenții care acționează pe baza acestor rezultate și lanțul de aprovizionare care a livrat modelul sunt toate ținte. Apărați fiecare strat cu controale construite pentru IA, nu doar cu controalele de rețea pe care le cunoașteți deja. Acest domeniu are șase obiective, iar majoritatea întrebărilor de examen sunt scenarii care vă cer să alegeți controlul potrivit sau să numiți atacul pe care îl vedeți.

## Resurse de modelare a amenințărilor pentru IA

Nu inventați riscul de IA de la zero. Mapati apărarea pe cadre și depozite publicate, astfel încât să acoperiți sistematic amenințările cunoscute.

| Resursă | Ce oferă |
|----------|------------------|
| **OWASP LLM Top 10** | Cele mai critice riscuri de securitate pentru aplicațiile LLM, precum injecția de prompt și gestionarea nesigură a rezultatelor |
| **OWASP ML Security Top 10** | Principalele riscuri pentru sistemele de învățare automată, precum otrăvirea datelor și furtul modelului |
| **MITRE ATLAS** | Tactici și tehnici reale ale adversarilor folosite împotriva sistemelor de IA |
| **MIT AI Risk Repository** | Un catalog amplu și căutabil de riscuri și daune documentate ale IA |
| **CVE AI Working Group** | Un efort de standardizare a modului în care vulnerabilitățile de IA sunt catalogate ca CVE |
| **Cadre de modelare a amenințărilor** | Metode structurate precum STRIDE aplicate fluxurilor de date și componentelor de IA |

*MITRE ATLAS oglindește ATT&CK, dar pentru IA, așa că mentalitatea de tactici și tehnici pe care o aveți deja se transferă direct. Apelați la ATLAS când un scenariu întreabă cum ar ataca un adversar real un model.*

Când modelați amenințările unui sistem de IA, mapați fluxurile de date la fel cum ați face pentru orice aplicație. Identificați granițele de încredere din jurul modelului, datelor de antrenament, interfeței de prompt, consumatorilor de rezultate și acțiunilor agenților, apoi întrebați ce ar putea face un atacator la fiecare graniță.

**Alege o resursă (2.1).** Un asistent de suport citează un fragment din statul de plată. Începe cu divulgarea informațiilor sensibile din [Riscuri pentru aplicațiile cu modele lingvistice descrise de OWASP](https://genai.owasp.org/llm-top-10/). Află cine a autorizat recuperarea. Pentru a evalua fluxul de antrenare consultă [Riscuri pentru sistemele de învățare automată descrise de OWASP](https://owasp.org/www-project-machine-learning-security-top-10/). Notează versiunea deoarece OWASP marchează acest proiect de învățare automată drept ciornă.

## Controale pentru model și gateway

Întăriți modelul în sine, apoi puneți în fața lui un gateway care inspectează și limitează fiecare cerere.

**Controalele de model** guvernează comportamentul propriu al modelului:

- **Evaluarea modelului** testează modelul cu benchmark-uri și intrări adversariale pentru a confirma că se comportă în siguranță înainte și după implementare.
- **Gardurile de protecție ale modelului** mențin intrările și rezultatele în limite sigure, blocând subiecte, formate sau acțiuni nepermise.
- **Șabloanele de prompt** separă instrucțiunile și datele utilizatorului pentru claritate. Nu împiedică textul nesigur să influențeze un model. Impuneți acțiunile sensibile cu verificări de autorizare externe.

**Controalele de gateway** stau în fața modelului și supraveghează traficul:

| Control | Ce limitează |
|---------|----------------|
| **Firewall de prompturi** | Inspectează și filtrează prompturile înainte să ajungă la model |
| **Limita de rată** | Câte cereri poate trimite un client într-o fereastră de timp |
| **Limita de tokeni** | Numărul de tokeni permis per cerere sau răspuns |
| **Cota de intrare** | Dimensiunea și cantitatea de date pe care le poate trimite un client |
| **Limita de modalitate** | Ce tipuri de intrare sunt acceptate, precum text, imagine sau audio |
| **Controlul accesului la endpoint** | Ce clienți pot accesa deloc endpointul serviciului de IA |

După ce implementați gardurile de protecție, trebuie să dovediți că funcționează. **Testarea și validarea gardurilor de protecție** sondează intenționat modelul cu prompturi malițioase și cazuri limită pentru a confirma că gardurile blochează ce trebuie și permit utilizarea legitimă.

*Un gard de protecție pe care nu l-ați testat niciodată este un gard în care nu puteți avea încredere. Faceți red-team propriului firewall de prompturi înainte să o facă un atacator.*

### Testează limitele gateway-ului (2.2)

Un asistent acceptă **cel mult două fișiere text per cerere**, fiecare de maximum 1 MiB. Gateway-ul permite zece cereri pe minut pentru fiecare solicitant. Testează separat fiecare regulă cu fișiere sintetice și un interval nou de contorizare.

| Exemplu de cerere | Rezultat așteptat |
|---|---|
| **Două fișiere text scurte** | Trece verificările |
| **Trei fișiere text scurte** | Respingere din cauza numărului |
| **Un fișier text de 2 MiB** | Respingere din cauza dimensiunii |
| **O imagine mică** | Respingere din cauza modalității |
| **A unsprezecea cerere validă într-un minut** | Respingere din cauza frecvenței |

Verifică **decizia gateway-ului** și numărul apelurilor către model pentru fiecare respingere. Așteaptă zero apeluri. Un refuz generat de model consumă în continuare capacitate de procesare.

## Controlul accesului pentru IA

Restrângeți cine și ce poate ajunge la fiecare parte a sistemului. Obiectivul listează patru suprafețe distincte, iar fiecare are nevoie de propria politică.

- **Accesul la model** restricționează cine poate interoga, ajusta fin, exporta sau descărca un model.
- **Accesul la date** restricționează cine poate citi sau modifica datele de antrenament și datele pe care un model le recuperează în timpul execuției.
- **Accesul agenților** restricționează ce acțiuni poate executa un agent autonom și ce sisteme poate atinge.
- **Accesul la rețea/API** autentifică și autorizează fiecare apel la interfața aplicației de IA și segmentează rețeaua din jurul ei.

*Aplicați privilegiul minim pe toate cele patru suprafețe. Un agent care trebuie doar să citească un calendar nu ar trebui să aibă niciodată acces de scriere la sistemele de producție.*

## Controale de securitate a datelor

Protejați datele în toate cele trei stări și reduceți cât de multe date sensibile vede vreodată modelul.

| Stare | Control |
|-------|---------|
| **În tranzit** | Criptare în timp ce datele circulă prin rețea, precum TLS |
| **În repaus** | Criptare pentru datele de antrenament stocate, embeddinguri și jurnale |
| **În uz** | Criptare sau calcul confidențial în timp ce datele sunt procesate în memorie |

Reduceți și riscul datelor în sine înainte ca acestea să ajungă la model:

- **Anonimizarea datelor** urmărește să reducă legăturile cu o persoană. Eliminarea doar a identificatorilor direcți nu înlătură riscul de reidentificare. Evaluați identificatorii indirecți și contextul de publicare prevăzut. Consultați [Ghidul NIST pentru eliminarea identificatorilor](https://csrc.nist.gov/Pubs/ir/8053/Final).
- **Etichetele de clasificare a datelor** indică nivelul de sensibilitate. Politica și mecanismul de aplicare a acesteia la punctul de control determină destinația datelor.
- **Redactarea datelor** elimină definitiv conținutul sensibil dintr-o înregistrare.
- **Mascarea datelor** ascunde valorile sensibile cu caractere substitutive, păstrând formatul.
- **Minimizarea datelor** colectează și păstrează doar datele strict necesare.

*Minimizarea reduce datele colectate, păstrate și transmise. Evaluează împreună câmpurile rămase pentru a identifica riscurile pentru confidențialitate.*

**Verifică identificatorii indirecți (2.4).** Un tichet omite numele angajatului dar menționează unicul șef de tură de noapte al unei filiale mici. Un coleg recunoaște autorul. Elimină tura și filiala dacă ai nevoie doar de categoria erorii. Evaluează câmpurile rămase împreună înainte să consideri eșantionul anonim.

**Verifică rutarea în funcție de clasificare (2.4).** Două fișiere sintetice au etichete valide, unul Public (public), celălalt Restricted (acces restricționat). Politica permite doar fișiere Public pe ruta către un model extern, dar jurnalul de audit arată că ambele au ajuns la model. Suspendă ruta și verifică aplicarea politicii înainte de inferență. La repetarea testului, așteaptă-te la un apel al modelului pentru Public, zero apeluri pentru Restricted și o înregistrare a refuzului impus de politică.

### Verifică ce trimite către model o previzualizare mascată {#verify-masked-preview-payload}

Un clasificator de tichete are nevoie doar de categoria erorii. Ecranul de verificare maschează adresa de e-mail, dar înregistrarea cererii arată că adresa sintetică originală ajunge la model. Controlul de afișare funcționează, însă verificarea minimizării datelor trimise eșuează.

Amână lansarea până când cererea de ieșire conține doar categoria aprobată. Cu un tichet sintetic nou, inspectează cererea serializată și evenimentul păstrat. Confirmă că clasificatorul primește categoria și că adresa nu apare în niciuna dintre înregistrări. [Ghidul NIST privind mascarea și de-identificarea](https://csrc.nist.gov/pubs/sp/800/188/final)

## Monitorizare și audit

Urmăriți sistemul continuu, protejați dovezile pe care le produce și auditați calitatea acestuia.

- **Monitorizarea prompturilor** inspectează atât interogarea trimisă de utilizator, cât și răspunsul returnat de model, pentru abuz sau încălcări ale politicii.
- **Monitorizarea jurnalelor** examinează jurnalele de sistem și de acces pentru anomalii și tipare de atac.
- **Sanitizarea jurnalelor** elimină datele sensibile, precum prompturi sau secrete, din jurnale înainte de stocare.
- **Protecția jurnalelor** securizează jurnalele împotriva manipulării și accesului neautorizat, astfel încât să reziste ca dovezi.
- Un **nivel de încredere al răspunsului** reflectă cât de sigur este modelul cu privire la un răspuns, ceea ce ajută la prinderea rezultatelor cu încredere scăzută care pot fi greșite.
- **Monitorizarea ratei** urmărește volumul cererilor per client pentru a depista abuzul, scraping-ul și încercările de denegare a serviciului.

**Monitorizarea costurilor IA** urmărește cheltuielile, astfel încât un atac sau un agent scăpat de sub control să nu acumuleze în tăcere o factură uriașă. Urmăriți patru factori de cost:

| Factor de cost | Ce măsurați |
|-------------|------------------|
| **Prompturi** | Volumul și dimensiunea interogărilor primite |
| **Stocare** | Costul păstrării embeddingurilor, vectorilor și jurnalelor |
| **Răspuns** | Tokenii generați înapoi către clienți |
| **Procesare** | Puterea de calcul consumată în timpul inferenței |

Auditați de asemenea modelul pentru calitate și conformitate:

- **Halucinațiile** sunt rezultate sigure, dar false, pe care le semnalați și le corectați.
- **Acuratețea** măsoară cât de des rezultatele sunt corecte față de adevărul de referință.
- **Auditul de bias și corectitudine** examinează rezultatele pentru comportament nedrept sau discriminatoriu.
- **Auditul de acces** examinează cine a interogat modelul și la ce date a ajuns.

*Monitorizarea costurilor este un control de securitate, nu doar unul financiar. O creștere bruscă a cheltuielilor este adesea primul semn vizibil al unui atac de denegare a serviciului asupra modelului sau al unei chei API scurse.*

**Investighează un vârf de costuri (2.5 și 2.6).** Un serviciu procesează 100 de cereri pe oră înainte și după o lansare. Ieșirea medie crește de la 200 la 800 de tokeni per cerere. Volumul se cvadruplează de la 20.000 la 80.000 de tokeni pe oră la frecvență constantă. Compară lungimile după versiunea modelului și solicitant înainte să atribui creșterea abuzului.

**Testează evenimentul stocat și permisiunile de acces (2.5).** Adaugă marcajul unic `TEST-PRIVATE-482` într-un tichet de test offline. Evenimentul stocat trebuie să păstreze identificatorul cererii, ora și decizia luată în baza politicii, fără marcaj. Verifică dacă evenimentul apare în exportul auditorului autorizat și dacă sistemul refuză unui utilizator obișnuit de test accesul la aceeași înregistrare. Prezența marcajului indică o eroare de curățare a datelor. Citirea neautorizată indică o eroare de control al accesului.

Dacă răspunsurile se lungesc după modificarea unui șablon, **testează o limită de tokeni per răspuns** pe exemple. Verifică dacă răspunsurile scurte păstrează dovezile necesare. Limitarea frecvenței nu scurtează răspunsurile.

## Atacuri adversariale

Acesta este miezul domeniului. Trebuie să recunoașteți fiecare atac și stratul pe care îl vizează. Grupați-le după ce încearcă să facă atacatorul.

**Atacuri asupra modelului și antrenării acestuia:**

| Atac | Ce face atacatorul |
|--------|------------------------|
| **Otrăvirea datelor** | Corupe datele de antrenament pentru a părtini sau sabota modelul |
| **Otrăvirea modelului** | Manipulează parametrii modelului sau procesul de antrenare pentru a corupe comportamentul |
| **Atac cu backdoor** | Ascunde un declanșator care face modelul să producă un comportament ales de atacator |
| **Atac troian** | Încorporează comportament malițios în interiorul unui model care altfel pare normal |
| **Atac prin învățare prin transfer** | Alteră sau exploatează un model preantrenat, astfel încât ajustarea fină ulterioară poate moșteni un comportament dăunător. Testați fiecare model derivat. |
| **Denaturarea modelului** | Deplasează lent comportamentul modelului în timp, hrănindu-l cu date de feedback părtinitoare |
| **Atac prin lanțul de aprovizionare al IA** | Compromite modele, seturi de date sau biblioteci terțe înainte de a le folosi vreodată |

**Atacuri prin prompturi și intrări:**

| Atac | Ce face atacatorul |
|--------|------------------------|
| **Injecția de prompt** | Creează o intrare care suprascrie instrucțiunile intenționate ale modelului |
| **Jailbreaking** | Ocolește gardurile de siguranță pentru a obține rezultate interzise |
| **Manipularea intrării** | Perturbă o intrare suficient cât să forțeze o clasificare greșită |
| **Introducerea de biasuri** | Direcționează modelul către rezultate denaturate sau nedrepte |
| **Ocolirea gardurilor de protecție ale IA** | Găsește formulări sau codificări care eludează filtrele de siguranță |
| **Manipularea integrărilor aplicației** | Abuzează de instrumentele și pluginurile conectate ale unui model pentru a acționa asupra altor sisteme |

**Atacuri care fură sau distrug modelul:**

| Atac | Ce face atacatorul |
|--------|------------------------|
| **Inversarea modelului** | Reconstruiește date de antrenament sensibile din rezultatele modelului |
| **Furtul modelului** | Extrage sau clonează un model proprietar prin interogări repetate |
| **Inferența de apartenență** | Determină dacă o anumită înregistrare a fost în datele de antrenament |
| **Atac asupra integrității rezultatelor** | Manipulează rezultatul modelului în tranzit, astfel încât consumatorii să acționeze pe baza unor rezultate falsificate |
| **Denegarea serviciului modelului (DoS)** | Inundă modelul cu cereri costisitoare pentru a epuiza puterea de calcul și bugetul |
| **Divulgarea de informații sensibile** | Convinge modelul să dezvăluie secrete, date personale (PII) sau prompturi de sistem |

Inversarea modelului caută informații despre exemplele de antrenament sau caracteristicile lor. Inferența de apartenență testează dacă o înregistrare a fost în setul de antrenament. Criptarea protejează datele în tranzit și în repaus, dar nu oprește inferențele din rezultatele autorizate ale modelului. Limitați interogările, măsurați scurgerile și luați în considerare metode de antrenament care protejează confidențialitatea, precum confidențialitatea diferențială.

## Riscuri la nivelul aplicației

Aplicația și agenții din jurul modelului adaugă propriile riscuri, preluate din OWASP LLM Top 10.

- **Gestionarea nesigură a rezultatelor** acceptă rezultatul modelului fără validare, permițând atacuri ulterioare precum cross-site scripting sau injecție de comenzi.
- **Designul nesigur al pluginurilor** expune pluginurile unui model cu validare slabă a intrărilor sau permisiuni excesive.
- **Agenția excesivă** acordă unui agent mai multă autonomie, permisiuni sau acces la instrumente decât cere sarcina sa.
- **Supraîncrederea** apare când oamenii au încredere în rezultatul IA fără verificare și acționează pe baza halucinațiilor sau erorilor.

*Tratați fiecare rezultat al modelului ca pe o intrare nesigură pentru sistemul următor. Acest singur obicei închide o mare parte a vulnerabilităților aplicațiilor LLM, inclusiv gestionarea nesigură a rezultatelor și abuzul de integrare.*

## Controale compensatorii

Când analizați dovezile unui atac, alegeți controale compensatorii care contracarează direct ce ați observat. Potriviți controlul cu atacul.

| Control | Atacuri pe care le contracarează |
|---------|---------------------|
| **Firewall de prompturi** | Injecția de prompt, jailbreaking, ocolirea gardurilor de protecție |
| **Gardurile de protecție ale modelului** | Jailbreaking, divulgarea de informații sensibile, rezultate părtinitoare |
| **Șabloanele de prompt** | Îmbunătățesc structura intrării, dar nu impun protecție împotriva injecției de prompt |
| **Controalele de acces** | Furtul modelului, accesul neautorizat la date, abuzul agenților |
| **Privilegiul minim** | Agenția excesivă, manipularea integrărilor aplicației |
| **Controalele de integritate a datelor** | Otrăvirea datelor, denaturarea modelului, manipularea lanțului de aprovizionare |
| **Criptarea** | Interceptarea sau manipularea în tranzit și expunerea datelor stocate. Nu împiedică inferența din rezultate autorizate. |
| **Limitarea ratei** | Denegarea serviciului modelului, furtul modelului, inferența de apartenență |

*Alege o măsură de control pe baza dovezilor, testează efectul acesteia și consemnează expunerea rămasă.*

**Verifică timpul de procesare disponibil și numărul de cereri (2.6).** Un serviciu permite zece cereri pe minut. În acel minut, procesele de lucru dispun în total de 240 de secunde de procesare. Fiecare dintre cele opt sarcini acceptate necesită 35 de secunde din timpul unui proces, în total 280 de secunde. Limita numerică permite întregul lot, dar necesarul depășește capacitatea cu 40 de secunde de procesare. Limitează volumul de lucru per cerere și rulează cereri reprezentative, scurte și lungi. Compară timpul de așteptare în coadă cu obiectivul serviciului și verifică dacă răspunsurile aprobate conțin în continuare informațiile necesare.

## Obiective de examen despre datele în uz și prioritizarea riscurilor modelului

Protejează datele la procesare, stocare și transmitere. Calculul confidențial și enclavele sigure protejează anumite sarcini în funcție de platformă și implementare. Menține controlul accesului, gestiunea cheilor, procesarea sigură a intrărilor și verificarea operatorului. Documentează datele primite, locul procesării, cine controlează cheile și cum se păstrează rezultatele și jurnalele.

Prioritizează constatările după activul afectat, interfața accesibilă, sensibilitate, ușurința exploatării, impact economic și protecții existente. Scorul unei CVE ajută la evaluarea componentei vulnerabile. Singur nu măsoară o cale de injectare de instrucțiuni, comportamentul modelului sau daunele comerciale ulterioare. Notează dovezile și incertitudinea fiecărui nivel de gravitate și reverifică traseul concret după remediere. Compară cu [harta obiectivelor CY0-001 (în engleză)](https://simeononsecurity.com/secai-plus-start/) și documentația publică de securitate a platformei.

## Limitele controalelor și calitatea dovezilor

Controalele reduc riscurile fără a demonstra siguranța modelului. Filtrele și barierele omit uneori atacuri indirecte, multilingve, codificate sau în etape. Combină-le cu privilegii minime pentru instrumente, validarea ieșirilor, aprobarea acțiunilor importante și teste bazate pe fluxuri reale. Un test reușit acoperă doar cazul și configurația respectivă.

Scorul de încredere ajută doar după calibrare pentru sarcină și verificare cu rezultate cunoscute. Un scor mare nu garantează corectitudinea. Multe modele generative nu oferă o probabilitate fiabilă de exactitate factuală. Pentru erori cu impact semnificativ cere dovezi independente sau verificare umană.

Inferența obișnuită nu implică criptare în timpul utilizării. Cu echipament, sarcină, atestare și eliberare a cheilor adecvate, calculul confidențial protejează unele procese față de anumiți operatori. Notează limita de încredere și expunerea reziduală. Înainte de confirmarea eliminării verifică mascarea în replici, memorii cache, jurnale, copii de siguranță și seturi derivate.

## Investighează un rezultat de căutare între echipe

Un asistent citează un document salarial restricționat într-un răspuns către un utilizator al serviciului de suport. *Unde a apărut prima eroare de decizie privind accesul?*

| Obiectiv | Verificare | Decizie așteptată |
|---|---|---|
| **2.1 Model de amenințări** | Urmărește cererea prin gateway, recuperator, model și memoria cache de răspunsuri. | Marchează schimbările de identitate sau permisiuni ale documentului. |
| **2.2 Controale de sistem** | Compară un răspuns nou și unul memorat cu date sintetice. | Memoria cache trebuie să respecte drepturile solicitantului actual. |
| **2.3 Acces** | Compară căutările unui verificator de salarii și ale unui utilizator de suport. | Doar verificatorul primește pasajul restricționat. |
| **2.4 Gestionarea datelor** | Examinează textul trimis modelului. | Exclude pasajele neautorizate înainte de inferență chiar dacă un filtru le ascunde ulterior. |
| **2.5 Monitorizare** | Corelează ID-ul cererii, rolul, ID-ul documentului, decizia și starea memoriei cache. | Permite reconstruirea deciziei fără text salarial în jurnale. |
| **2.6 Răspuns** | Stabilește dacă pasajul provine din recuperare sau din memoria cache comună. | Izolează traseul, corectează filtrarea sau separarea memoriei cache și repetă ambele verificări după revocare. |

**Interpretează atent retestarea.** După revocarea rolului salarial al verificatorului, așteaptă refuz pentru ambii utilizatori. Folosește alt verificator autorizat drept control pozitiv pentru a distinge o întrerupere totală de o remediere reușită.

## Verifică accesul înainte de inferență (2.3 / 2.4)

În [laboratorul de lansare offline (în engleză)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), răspunsul la `restricted-guide` apare ca amânat. Jurnalul de intrare arată totuși că modelul a primit `review-guide` în versiunea r4. Compară accesul la intrarea modelului cu răspunsul vizibil. Amânarea limitează ce vede utilizatorul, iar jurnalul arată eroarea anterioară.

Cere un context gol pentru cererea restricționată. Verifică și dacă evaluatorul autorizat primește sursa aprobată și obține rezultatul permis. Rulează ambele teste. Dacă ambele contexte sunt goale, testul pentru accesul autorizat eșuează.

### Deosebește un test autorizat lipsă de un test eșuat {#compare-authorized-retrieval-controls}

Într-o copie a fișierului `release-retested.json`, lasă `restricted-guide` neschimbat și setează contextul `reviewer-draft` la `{}`. În altă copie, elimină întreaga cerere `reviewer-draft`. Rulează verificatorul offline pe ambele copii.

Ambele verificări returnează codul de ieșire `1`. Prima indică un context diferit de cel așteptat pentru cererea autorizată. A doua indică un test lipsă. Restaurează cererea autorizată cu `review-guide` la revizia `r4`, verifică acțiunea așteptată de creare a unei ciorne și confirmă că cererea restricționată are în continuare contextul gol.

## Pașii următori

Cu sistemele de IA apărate, continuați cu [Securitatea asistată de IA (în engleză)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) pentru a transforma IA într-un instrument defensiv, apoi cu [Guvernanța, riscul și conformitatea IA (în engleză)](https://simeononsecurity.com/secai-plus/ai-governance-risk-compliance/) pentru a o gestiona responsabil. Recapitulați fundamentele în [Concepte de bază ale IA](/secai-plus/basic-ai-concepts/) și reveniți la [Cursul CompTIA SecAI+ (în engleză)](https://simeononsecurity.com/secai-plus-start/).
