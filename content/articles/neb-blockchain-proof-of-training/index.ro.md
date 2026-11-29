---
title: "Produce dovada de antrenare a NEB rezultate utile pentru cercetare?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Evaluează blockchainul NEB pe baza modelelor sale Kepler și TESS, a unui test de control nereușit pe stele mai puțin luminoase și a dovezilor necesare pentru utilizarea științifică pe termen lung."
genre: ["Blockchain", "Învățare automată", "Astronomie"]
tags: ["Neural Engine Byte", "dovada de antrenare NEB", "Kepler", "TESS", "clasificatoare pentru astronomie", "dovada muncii utile"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Comparație între 56 de semnalări de eclipse pe curbele de lumină reale și 319 de semnalări în testul de control cu semnul inversat."
coverCaption: ""
---

Neural Engine Byte (NEB) produce **modele disponibile pentru examinare independentă**. Testul publicat care oferă cele mai solide dovezi arată și unde modelul încetează să mai fie util. Pe semnalele telescopice rezervate pentru evaluare, modelul NEB pentru Transiting Exoplanet Survey Satellite (TESS) a identificat 223 din 250 de eclipse. Pe un eșantion de stele mai puțin luminoase, același model a semnalat mai multe eclipse în testul de control cu zgomot decât în observațiile reale. Pentru un astronom, aceste rezultate justifică testarea unui model gratuit. Pentru un miner care cântărește costul energiei electrice pe mai mulți ani, cererea pentru rezultatele produse rămâne nedovedită. [Experimentul TESS și testul de control ale proiectului](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Ce rămâne după un bloc în sistemul NEB bazat pe dovada de antrenare

**Dovada de antrenare** condiționează eligibilitatea pentru o recompensă de minerit de un calcul efectuat pe datele de antrenare. NEB folosește aritmetică întreagă, astfel încât celelalte noduri să reproducă exact rezultatul. O funcție hash numită BLAKE3 transformă rezultatul și cheia încercării într-un bilet numeric. Dacă biletul îndeplinește pragul mai permisiv al rețelei, minerul obține o contribuție eligibilă. Dacă îndeplinește pragul mai strict pentru bloc, minerul poate propune un bloc. [Regulile NEB pentru contribuții](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

Rețeaua principală NEB a fost lansată pe 18 noiembrie 2026 cu două **clasificatoare**, rețele neuronale mici antrenate să atribuie etichete semnalelor. Modelul Kepler separă posibilele tranzituri planetare de rezultatele fals pozitive. Un tranzit este o scădere a luminozității unei stele atunci când un obiect trece prin fața ei. Modelul TESS separă semnalele asemănătoare eclipselor de semnalele fără relevanță. Fiecare model are propriile ponderi, valorile numerice învățate în timpul antrenării. Blocurile folosesc alternativ cele două seturi de date. [Specificația rețelei principale](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Arhitectura modelelor](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| De la GPU la un model reutilizabil | Ce stabilește protocolul |
|---|---|
| **Încercare** | Un antet candidat selectează 16 eșantioane. Gradientul calculat pe baza lor în cadrul antrenării, care indică o ajustare propusă a ponderilor, contribuie la calcularea unui bilet de loterie. |
| **Contribuție la lanț** | Un bilet care îndeplinește pragul stabilit de rețea pentru contribuții este eligibil pentru includere. Contribuțiile cu prag mai permisiv, folosite de un pool pentru evidența internă, au un scop distinct. |
| **Actualizarea modelului** | Un bloc enumeră contribuțiile eligibile din runda precedentă. Nodurile reproduc efectul acestora și actualizează ponderile asociate. Dacă lista este goală, ponderile rămân neschimbate. |
| **Export** | Un nod pune la dispoziție datele modelului prin apelul `getmodel`. Cercetătorii folosesc instantanee ale modelului pentru a evalua observații separate și a compara metodele. |

Distincția contează când evaluezi costul energiei. Cât timp modelul rămâne în aceeași stare, minerii păstrează în cache rezultatele exacte ale calculelor pentru fiecare eșantion și le refolosesc la încercările ulterioare. Mai multe încercări înseamnă mai multe șanse de câștig. Progresul antrenării nu crește neapărat în aceeași proporție. Consensul verifică rezultatul calculului. **Validarea independentă** măsoară valoarea științifică. [Regulile pentru contribuții și actualizări](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Documentul tehnic despre reutilizare și ipoteze](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Interfața nodului](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## În ce condiții se susține rezultatul astronomic

Echipa proiectului a evaluat instantaneul modelului TESS de la **blocul 11 457** pe 1 860 de semnale excluse din antrenare. O regulă care clasifică toate semnalele drept irelevante obține o acuratețe de 86.6%, deoarece semnalele irelevante predomină în eșantion. NEB a atins 95.0%. Numărul erorilor de fiecare tip spune mai mult decât scorul general. [Evaluarea TESS și pregătirea datelor](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| Pe semnalele rezervate pentru evaluare | Rezultat |
|---|---:|
| **Eclipse cunoscute identificate** | 223 din 250 |
| **Eclipse cunoscute omise** | 27 din 250 |
| **Semnale irelevante marcate pentru verificare** | 66 din 1 610 |
| **Proporția semnalărilor care corespund unei eclipse cunoscute** | 223 din 289, aproximativ 77% |

Pe un eșantion de **1 977 de stele mai puțin luminoase**, ale căror date au fost prelucrate printr-un alt flux de procesare, un test de control a scos la iveală o slăbiciune. Echipa a inversat semnul fiecărei curbe de lumină. O scădere reală a luminozității devine astfel un vârf. Cu toate acestea, modelul a clasificat drept eclipse 319 semnale de pe curbele inversate și doar 56 de pe curbele reale. Dacă toate semnalările modelului din acest eșantion ar ajunge la un astronom, s-ar irosi din timpul limitat disponibil pentru verificare. [Testul de control pe stele mai puțin luminoase](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

Echipa proiectului a examinat apoi pixelii din imaginile de origine pentru a verifica de unde provenea o scădere a luminozității. În două rulări, echipa a raportat **șase sisteme binare cu eclipse**, perechi de stele care trec una prin fața celeilalte. Cinci figurau deja în cataloage. Verificarea pixelilor a furnizat dovezile decisive. Programul separat `neb-sky` examinează mai multe curbe de lumină pe fire de execuție ale procesorului. Programele de minerit ale proiectului oferă și ele această căutare ca funcție opțională. Minarea unui bloc nu demonstrează în sine participarea la această căutare. [Rezultatele proiectului](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Versiunea publicată pentru căutarea pe cer](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## Ce ar face NEB viabil pe termen lung?

- **Utilizare științifică.** Pune la dispoziția unei echipe independente un model cu ponderi fixe, date despre stele pe care modelul nu le-a mai întâlnit și un buget fix de verificare. Compară numărul de candidați identificați pe oră cu cel obținut folosind un clasificator convențional sau o metodă de căutare care pornește de la pixeli. Publică omisiunile și alarmele false alături de reușite. Un test Kepler anterior ilustrează riscul. Într-o verificare în orb cu modelul mai vechi de pe rețeaua de testare, de la blocul 1 428, căutarea a regăsit 17 semnale planetare cunoscute, iar clasificatorul a etichetat nouă dintre ele drept semnale de origine planetară. [Regăsirea în orb a semnalelor Kepler](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Valoarea adusă de blockchain.** Compară NEB cu o rulare convențională de antrenare pe aceleași date publice, folosind aceeași metrică pe datele rezervate pentru evaluare și măsurând energia consumată la priză. Un istoric reproductibil al ponderilor permite unei persoane din afara proiectului să auditeze un rezultat. O rulare de antrenare mai ieftină, cu rezultate la fel de bune sau mai bune la trierea semnalelor, ar slăbi argumentul economic pentru minerit ca mecanism de finanțare. [Documentul tehnic NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Securitate și finanțare pe termen lung.** NEB vizează un bloc pe minut, a pornit de la 20 NEB pe bloc, alocă proiectului 5% din subvenția pe bloc și reduce subvenția la jumătate la fiecare 450 000 de blocuri. Urmărește participarea minerilor independenți, veniturile din comisioane și utilizarea în continuare a modelelor pe măsură ce scade subvenția. Un token tranzacționat și un program de minerit funcțional nu dovedesc nici existența unor clienți care revin, nici reziliența la concentrarea activității de minerit. [Parametrii de consens](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Ipotezele de securitate ale proiectului](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

NEB merită **testat în cercetare**. O investiție pe termen lung în minerit cere dovezi mai solide. Rezultatul de urmărit este dacă o echipă din afara proiectului identifică mai multe semnale reale cu un instantaneu publicat al modelului, în limita unui buget fix. Pentru a testa rețeaua, urmează [ghidul de minerit NEB într-un pool](/articles/how-to-mine-neb/). Pentru a estima costul experimentului, consultă [comparația dintre NEB și Pearl pe RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
