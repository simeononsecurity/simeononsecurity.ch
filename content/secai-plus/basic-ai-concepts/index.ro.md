---
title: "CompTIA SecAI+ CY0-001: Fundamente IA și verificarea provenienței"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Verifică reviziile surselor recuperate și stabilește ce susține un registru semnat despre proveniența conținutului."
genre: ["Curs CompTIA SecAI+", "Concepte de IA", "Învățare automată", "Învățare profundă", "Modele de limbaj mari", "IA generativă", "Gestionarea datelor", "Securitatea IA", "CY0-001", "Inteligență artificială"]
tags: ["CompTIA SecAI+", "CY0-001", "învățare automată", "învățare profundă", "transformere", "IA generativă", "modele de limbaj mari", "modele de limbaj mici", "ingineria prompturilor", "prompturi de sistem", "ajustare fină", "cuantizare", "tăiere", "generare augmentată prin recuperare", "embeddinguri", "stocare vectorială", "proveniența datelor", "originea datelor", "integritatea datelor", "ciclul de viață al IA", "om în buclă", "fundamentele IA"]
cover: "/img/cover/futuristic-data-center-cloud-computing-illustration.webp"
coverAlt: "Un centru de date futurist plin cu rânduri de rackuri de servere strălucitoare și afișaje holografice, pe un fundal întunecat cu accente vibrante de albastru și verde."
coverCaption: "Stăpâniți fundamentele IA din spatele examenului CY0-001"
---

[Faceți clic aici pentru a reveni la pagina cursului CompTIA SecAI+ (în engleză)](https://simeononsecurity.com/secai-plus-start/)

**Conceptele de bază ale IA legate de securitatea cibernetică** reprezintă **17%** din examenul **CompTIA SecAI+ (CY0-001)**. Acest domeniu construiește vocabularul comun de care aveți nevoie înainte de a putea securiza IA sau de a o folosi pentru a apăra o rețea. *Nu puteți proteja un sistem pe care nu îl înțelegeți, așa că stăpâniți mai întâi acești termeni. Fiecare domeniu ulterior îi presupune.*

IA nu este magie. Este statistică, date și putere de calcul care lucrează împreună. Odată ce vedeți cum învață modelele, cum prompturile le direcționează, cum calitatea datelor le modelează comportamentul și cum un model parcurge ciclul de viață, riscurile de securitate devin evidente, iar apărarea capătă sens. Acest domeniu are trei obiective: compararea tipurilor și tehnicilor de IA, explicarea securității datelor pentru IA și explicarea securității de-a lungul ciclului de viață al IA.

## Fundamentele IA și ale învățării automate

Domeniul se organizează în straturi. Fiecare strat interior este o abordare mai specifică de construire a sistemelor care imită raționamentul uman.

| Termen | Ce înseamnă |
|------|---------------|
| **Inteligență artificială (IA)** | Orice sistem care imită raționamentul sau luarea deciziilor umane |
| **Învățare automată (ML)** | Sisteme care învață tipare din date în loc să urmeze reguli explicite |
| **Învățare profundă** | Învățare automată care folosește rețele neuronale cu multe straturi pentru a modela tipare complexe |
| **IA generativă** | IA care creează conținut nou, precum text, imagini, audio sau cod |
| **Învățare statistică** | Extragerea de inferențe din date cu metode statistice, în loc de logică scrisă manual |

*Învățarea statistică stă la baza întregii învățări automate. Când vedeți o întrebare despre modul în care un model „învață”, răspunsul este aproape întotdeauna extragerea de tipare din date, nu reguli programate.*

## Arhitecturi cheie de modele

Câteva modele specifice alimentează IA modernă, iar examenul așteaptă să le distingeți.

- Un **transformer** este arhitectura de rețea neuronală din spatele modelelor de limbaj moderne. Folosește un mecanism de atenție pentru a cântări modul în care părțile intrării se raportează între ele, ceea ce îi permite să gestioneze bine contexte lungi.
- O **rețea generativă adversarială (GAN)** împerechează două rețele concurente. Un generator creează date false, iar un discriminator le judecă, iar generatorul se îmbunătățește până când discriminatorul nu mai poate distinge rezultatul său de datele reale.
- **Procesarea limbajului natural (NLP)** este ansamblul de tehnici care permit mașinilor să înțeleagă, să interpreteze și să producă limbaj uman.
- Un **model de limbaj mare (LLM)** este un model NLP antrenat pe corpusuri uriașe de text pentru a genera și a raționa asupra limbajului.
- Un **model de limbaj mic (SLM)** este un model compact ajustat pentru eficiență și utilizare pe dispozitiv, acolo unde contează costul, latența și confidențialitatea.

*GAN-urile sunt motorul din spatele deepfake-urilor, care revin în domeniul 3. Rețineți împerecherea generator contra discriminator.*

## Tehnici de antrenare a modelelor

Modul în care învață un model determină ce date are nevoie și unde poate greși.

| Metodă | Cum se antrenează |
|--------|---------------|
| **Învățare supervizată** | Învață din perechi de intrare și ieșire etichetate |
| **Învățare nesupervizată** | Găsește structură și grupuri în date neetichetate |
| **Învățare prin întărire** | Învață din recompense și penalizări pe măsură ce interacționează cu un mediu |
| **Învățare federată** | Antrenează local și partajează actualizările modelului pentru agregare, în loc să adune în mod obișnuit înregistrări brute de antrenament |

Învățarea federată reduce transferurile obișnuite de date brute, dar nu garantează confidențialitatea. Actualizările modelului și modelul antrenat pot dezvălui informații despre participanți. Evaluați fluxul de date, aplicați protecții adecvate, precum agregarea securizată, acolo unde este nevoie, și testați riscul de confidențialitate. Consultați [analiza NIST asupra atacurilor de confidențialitate în învățarea federată](https://www.nist.gov/blogs/cybersecurity-insights/privacy-attacks-federated-learning).

După antrenarea de bază, adaptați și reduceți modelul pentru producție:

- **Ajustarea fină** adaugă antrenare suplimentară pentru a adapta un model preantrenat la o sarcină sau un domeniu specific.
- **Tăierea (pruning)** elimină ponderi inutile pentru a reduce un model fără pierderi majore de acuratețe.
- **Cuantizarea** reduce precizia numerică a ponderilor pentru a economisi memorie și a rula mai rapid.
- **Validarea modelului** testează un model antrenat pe date reținute separat pentru a confirma că generalizează, în loc să memoreze.
- O **epocă** este o trecere completă a întregului set de date de antrenament prin model.

### Compară un model mai mic cu unul de referință

O echipă vrea să clasifice tichetele mai repede. **Tăierea conexiunilor** elimină anumiți parametri sau structuri. **Cuantizarea** reduce precizia numerică. Măsoară ambele tehnici pe echipamentul vizat. Niciuna nu garantează accelerarea sau păstrarea acurateții pentru clase rare.

Pentru **obiectivul 1.1**, compară modelele pe aceleași cazuri rezervate. Dacă referința detectează 19 din 20 de tichete urgente și modelul mic detectează 15, sensibilitatea scade de la 95% la 75%. *Dacă impui minimum 90% sensibilitate pentru tichetele urgente, respinge modelul mic chiar dacă acuratețea totală crește.*

## Ingineria prompturilor

Direcționați comportamentul unui model prin prompturile și rolurile pe care i le oferiți, fără a-l reantrena.

- Un **prompt de sistem** stabilește rolul, regulile și constrângerile modelului înainte să sosească orice intrare de la utilizator.
- Un **prompt de utilizator** este intrarea pe care o furnizează o persoană în timpul conversației.
- Un **rol de sistem** atribuie persona sau funcția pe care modelul trebuie să o adopte, precum un revizor de securitate strict sau un tutor util.
- Un **șablon de prompt** este o structură reutilizabilă și parametrizată pentru intrări și ieșiri consecvente. Nu este o graniță de autorizare.

Numărul de exemple incluse în prompt modelează și el răspunsul:

| Tehnică | Exemple oferite |
|-----------|----------------|
| **Promptare zero-shot** | Niciunul, modelul se bazează pe antrenarea anterioară |
| **Promptare one-shot** | Un singur exemplu de urmat |
| **Promptare multi-shot** | Mai multe exemple pentru a stabili tiparul |

Șabloanele de prompt și prompturile de sistem ghidează comportamentul. Impuneți permisiunile de acces și de utilizare a instrumentelor în afara modelului. Testați intrările nesigure pentru suprascrierea instrucțiunilor.

### Verifică ce copiază modelul din exemple (obiectivul 1.1)

Rezumatul unui tichet cere câmpul `owner`. Instrucțiunea de sistem cere `unknown` dacă tichetul nu numește un responsabil. Folosește același model, aceeași regulă și același tichet nou pentru fiecare comparație. În rezultatele oferite, cererea fără exemple întoarce `unknown`. Cu un exemplu, modelul copiază `NetOps` deși tichetul nu numește un responsabil. Cu două exemple, unul cu responsabil și unul fără, întoarce `unknown`. Notează ca rezultate corecte primul și al treilea. Testează ambele situații pe tichete noi înainte să adopți șablonul.

## Procesarea datelor pentru IA

Modelele sunt la fel de bune ca datele lor, așa că gestionați și verificați datele la fiecare pas.

- **Curățarea datelor** corectează sau elimină înregistrările inexacte, incomplete și duplicate.
- **Verificarea datelor** confirmă că datele sunt corecte și potrivite scopului înainte de antrenare.
- **Proveniența datelor (lineage)** documentează traseul datelor de la origine prin fiecare transformare.
- **Originea datelor (provenance)** stabilește de unde provin inițial datele și cum au fost produse.
- **Integritatea datelor** asigură că datele sunt exacte și nemodificate pe durata vieții lor.
- **Augmentarea datelor** extinde un set de date prin crearea de copii modificate ale înregistrărilor existente.
- **Echilibrarea datelor** ajustează proporțiile claselor, astfel încât modelul să nu fie părtinitor față de clasele majoritare.

*Confuzia între lineage și provenance îi încurcă pe mulți. Provenance este originea, lineage este călătoria completă, inclusiv fiecare schimbare pe parcurs.*

**Evită scurgerile de date între seturi (1.2 și 1.3).** Grupează înregistrările după incident înainte de separarea seturilor de antrenare, validare și testare. Pentru comparație aplică augmentarea datelor și echilibrarea claselor doar la antrenare. Păstrează frecvențe realiste ale claselor la evaluarea finală. Dacă două versiuni ale aceluiași tichet ajung în seturi diferite, regrupează și repetă evaluarea.

## Tipuri de date

Datele vin în trei forme, iar forma determină modul în care le stocați și le procesați.

| Tip | Structură | Exemplu |
|------|-----------|---------|
| **Structurate** | Schemă rigidă de rânduri și coloane | Un tabel de bază de date relaționale |
| **Semistructurate** | Etichete sau chei, dar fără schemă fixă | Fișiere JSON, XML sau jurnale |
| **Nestructurate** | Fără model predefinit | Text liber, imagini, audio sau video |

## Fundamentarea cu RAG

Pentru a menține rezultatele exacte și actuale, fundamentați un model pe cunoștințe externe de încredere, în loc să vă bazați doar pe ce a memorat în timpul antrenării.

- **Generarea augmentată prin recuperare (RAG)** recuperează documente relevante în momentul interogării și le oferă modelului, astfel încât răspunsul său să se bazeze pe sursele dumneavoastră de încredere.
- **Embeddingurile** sunt reprezentări vectoriale numerice ale datelor care capturează sensul, astfel încât elementele similare stau aproape în spațiul vectorial.
- **Stocarea vectorială** este o bază de date de embeddinguri care permite căutarea rapidă a similarității pentru a găsi conținutul cel mai relevant pentru o interogare.
- **Marcarea cu watermark** încorporează un marcaj ascuns și detectabil pentru a identifica conținutul generat de IA sau pentru a lua amprenta unui model.

**Ce indică lipsa filigranului (1.2)?** Un detector nu găsește marca în copia comprimată a unui videoclip de instruire. Notează „marcă nedetectată” și solicită originalul și dovada provenienței. Un generator din afara schemei de marcare sau o eroare de detecție ar da același rezultat. [Ghidul NIST privind proveniența semnată](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf) explică efectele editării asupra detecției.

*RAG reduce halucinațiile oferind modelului fapte pe care să le citeze, dar documentele recuperate devin o nouă suprafață de atac. Documentele sursă otrăvite ajung direct în răspuns.*

### Verifică ce susține un registru de proveniență semnat {#verify-signed-media-provenance}

Un evaluator primește două copii ale unui videoclip de instruire sintetic. Pentru copia A, instrumentul de verificare confirmă că registrul semnat de proveniență aparține fișierului și că semnatarul figurează pe lista editorilor aprobați. Registrul descrie o scenă regizată. Copia B a fost comprimată și încărcată separat. Nu are un registru de proveniență disponibil.

Pentru A, consemnează legătura verificată, semnatarul aprobat și descrierea scenei regizate din registru. Pentru B, lasă proveniența neverificată și cere fișierul original sau o legătură documentată cu versiunea aprobată. Cere dovezi independente înainte de a trata oricare dintre videoclipuri drept dovadă a unui eveniment real. [Ghidul NIST privind proveniența semnată](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-4.pdf)

## Ciclul de viață securizat al IA

Securitatea nu este un pas adăugat la final. O integrați în fiecare etapă a ciclului de viață al dezvoltării modelului, de la prima întrebare de business până la întreținerea continuă.

| Etapă | Ce se întâmplă | Focus de securitate |
|-------|--------------|----------------|
| **Caz de utilizare de business** | Definiți problema și confirmați că se potrivește nevoilor reale | Aliniați proiectul la obiectivele corporative înainte de a cheltui |
| **Colectarea datelor** | Adunați datele din care modelul va învăța | Verificați fiabilitatea și autenticitatea fiecărei surse |
| **Pregătirea datelor** | Curățați, etichetați, echilibrați și transformați datele | Protejați integritatea și eliminați devreme câmpurile sensibile |
| **Dezvoltarea/selectarea modelului** | Construiți sau alegeți modelul | Verificați modelele și bibliotecile terțe pentru riscul din lanțul de aprovizionare |
| **Evaluarea modelului** | Măsurați acuratețea, biasul și robustețea | Testați cu intrări adversariale, nu doar cu date curate |
| **Implementarea** | Lansarea modelului în producție | Aplicați controale de acces, garduri de protecție și criptare |
| **Validarea** | Confirmați că modelul implementat se comportă conform intenției | Verificați că generalizează și îndeplinește cerințele în producție |
| **Monitorizare și întreținere** | Urmăriți modelul live în timp | Detectați derivă, abuz, creșteri de cost și scăderea acurateței |
| **Feedback și iterație** | Reintroduce rezultatele din lumea reală în îmbunătățire | Protejați bucla de feedback împotriva otrăvirii și denaturării |

*Examenul formulează multe întrebări ca „în ce etapă ar trebui aplicat acest control?”. Legați fiecare control de etapa sa din ciclul de viață, în loc să memorați controalele izolat.*

Când alegeți sursele de date, două calități contează cel mai mult:

- **Fiabilitatea** înseamnă că sursa este de încredere și lipsită de înregistrări malițioase sau de calitate scăzută.
- **Autenticitatea** înseamnă că datele sunt autentice și nu au fost falsificate sau modificate în tranzit.

## Proiectare IA centrată pe om

IA responsabilă menține oamenii în controlul deciziilor importante. Obiectivele listează trei niveluri de implicare umană.

- **Omul în buclă (human-in-the-loop)** plasează o persoană în traseul deciziei pentru a revizui sau aproba anumite rezultate ale IA înainte de a produce efecte.
- **Supravegherea umană** este supravegherea mai largă și continuă a comportamentului și rezultatelor generale ale sistemului.
- **Validarea umană** presupune ca o persoană să confirme că rezultatul unui model este corect înainte de a fi acceptat sau folosit.

*Folosiți human-in-the-loop când o decizie individuală are nevoie de aprobare și supraveghere umană când guvernați sistemul în ansamblu. Distincția apare atât în acest domeniu, cât și în domeniul 4.*

## Interpretează rezultatele IA fără exagerări

Conceptele se suprapun fără a forma o ierarhie strictă. Învățarea statistică reunește numeroase metode și include adesea învățarea automată. IA generativă descrie o familie de sarcini. Transformatoarele și GAN sunt arhitecturi. Un sistem generativ poate funcționa fără ambele.

Un LLM generează o continuare probabilă pe baza intrării și a parametrilor învățați. Fluența nu dovedește raționament corect, fapte actuale sau acces la o sursă autorizată. Evaluează răspunsul după sarcină, dovezi și impact înainte să te bazezi pe el. Un prompt sau rol schimbă instrucțiunile fără să impună permisiuni sau confidențialitate.

RAG adaugă material recuperat în context fără a garanta fapte corecte sau citări. Verifică proprietarul sursei, actualitatea, permisiunile și calitatea recuperării. Tratează textul ca intrare nesigură din cauza posibilelor instrucțiuni rău intenționate sau afirmații manipulate. Verifică autorizarea la recuperare și cere trimiteri la pasaje concrete când contează dovezile.

Validarea pe date rezervate testează generalizarea înainte de lansare. În producție, urmărește dacă setările corespund modelului aprobat, dacă comportamentul se schimbă și dacă utilizatorii obțin rezultate nesigure. Notează împărțirea datelor, condițiile și pragul de acceptare pentru a delimita rezultatul.

## Precizări despre falsuri sintetice și formate structurate (obiectivele 1.1 și 1.2)

Rețelele generative adversariale (GAN) produc materiale sintetice și falsuri de tip deepfake. Modelele de difuzie și alte modele generative creează sau modifică și ele materiale. Familia modelului oferă context fără a dovedi autenticitatea unei imagini, voci sau înregistrări video.

JSON și XML acceptă scheme și validare fără să impună o schemă universală. JSON Schema și XML Schema permit impunerea structurii, tipurilor și restricțiilor pe aplicație. Validează după schema cerută de sistemul destinatar și păstrează intrările neașteptate sau incorect formate pentru analiză sigură.

## Verifică versiunea sursei preluate (1.2)

În [laboratorul de lansare offline (în engleză)](https://simeononsecurity.com/secai-plus-start/#offline-release-lab), compară cererea `public-guide` cu inventarul documentelor aprobate. Răspunsul pare plauzibil. Modelul a primit versiunea r2 a ghidului de asistență, iar politica cere versiunea r3.

Notează cererea, identificatorul documentului și versiunile observată și aprobată. Cere persoanei responsabile de preluare să confirme ce versiune a ajuns la model. Identificatorul indică documentul, iar versiunea indică exemplarul concret. La retestare, așteaptă `support-guide` în versiunea r3 și un răspuns pe traseul aprobat.

## Pașii următori

Cu fundamentele stabilite, continuați cu [Securizarea sistemelor de IA](/secai-plus/securing-ai-systems/) pentru a apăra modelele împotriva atacurilor adversariale, apoi cu [Securitatea asistată de IA (în engleză)](https://simeononsecurity.com/secai-plus/ai-assisted-security/) pentru a pune IA la lucru în apărare. Reveniți la [Cursul CompTIA SecAI+ (în engleză)](https://simeononsecurity.com/secai-plus-start/) și recapitulați [sfaturi pentru promovarea examenelor CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/).
