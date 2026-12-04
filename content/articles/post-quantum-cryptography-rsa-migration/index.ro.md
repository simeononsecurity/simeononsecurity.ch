---
title: "Criptografie post-cuantică versus RSA: ce trebuie migrat și ce încă blochează implementarea"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Comparați riscurile cuantice pentru RSA și AES, analizați estimările unui atac asupra RSA-2048 și planificați migrarea post-cuantică ținând cont de TLS, suportul furnizorilor și FIPS 140-3."
genre: ["Criptografie", "Securitate cibernetică"]
tags: ["criptografie post-cuantică", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "migrare criptografică"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Ilustrație editorială cu un inel și o rețea de puncte conectate lângă un pachet semiconductor"
coverCaption: ""
---

**Criptografia post-cuantică (PQC)** înlocuiește algoritmii cu cheie publică a căror matematică ar fi învinsă de un computer cuantic suficient de capabil. Îmbunătățirea securității vine din schimbarea problemei dificile. RSA se bazează pe dificultatea factorizării unui număr întreg mare. **ML-KEM**, standardul NIST pentru stabilirea post-cuantică a cheilor, se bazează pe o problemă de rețele pentru care nu se cunoaște niciun atac practic la parametrii standardizați. Criptarea simetrică modernă, precum AES, are un rol diferit și rămâne parte din proiectare. [Prezentarea NIST a criptografiei post-cuantice](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [Foaia de parcurs NIST pentru tranziție](https://csrc.nist.gov/pubs/ir/8547/final)

**RSA-2048 este vulnerabil în teorie. La 3 decembrie 2026, nu există nicio spargere verificată public a unui modul RSA-2048 generat corect.** Algoritmul cuantic există. Demonstrațiile publice cu hardware sunt încă departe de calculul cu corectarea erorilor necesar unui atac complet. Cercetarea asistată de IA a redus unele estimări ale volumului de lucru necesar. Aceste progrese merită atenție chiar înainte de apariția hardware-ului adecvat. [Foaia de parcurs NIST pentru tranziție](https://csrc.nist.gov/pubs/ir/8547/final) · [Evaluarea BSI din decembrie 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Cercetare asistată de IA privind circuite RSA-2048](https://arxiv.org/abs/2611.31158)

Începeți cu **conexiunile care transportă informații ce merită furate acum și decriptate mai târziu**. Actualizați stabilirea cheilor pe fiecare segment de rețea relevant, apoi migrați autentificarea și semnăturile pe traseele lor. Unele implementări au deja standarde și suport software. Lacuna apare când o aplicație ascunde setarea, unul dintre parteneri nu poate negocia grupul sau **modulul FIPS 140-3** necesar nu oferă un serviciu aprobat pentru operație.

## Idei principale

- **RSA și curbele eliptice au aceeași slăbiciune cuantică.** Cheile RSA mai mari măresc marja de securitate clasică, dar păstrează problema factorizării. Algoritmul lui Shor se aplică și problemelor logaritmului discret din spatele schemelor uzuale Diffie-Hellman și ale curbelor eliptice.
- **Chiar și spargerea viitoare a RSA-2048 ar necesita timp.** Estimările publicate pentru unele mașini ipotetice variază de la ore la zile, cu diferențe mari în ipotezele despre arhitectură și resurse. AES se confruntă cu altă amenințare cuantică, o accelerare generică a căutării cheilor.
- **O conexiune securizată îndeplinește mai multe roluri criptografice.** O conexiune TLS ar putea folosi stabilirea hibridă a cheilor cu ML-KEM, un certificat RSA sau ECDSA și AES-GCM pentru datele în tranzit. Fiecare alegere răspunde unei alte întrebări de securitate.
- **FIPS 203 și FIPS 140-3 răspund unor întrebări diferite.** Primul definește ML-KEM. Al doilea acoperă cerințele de validare pentru un anumit modul criptografic. Confirmați operația aprobată în versiunea, platforma și modul exact analizate.
- **Folosiți dovezi ale negocierii.** O notă de lansare care spune că un browser, echilibrator de sarcină, VPN, aplicație sau server acceptă PQC vă spune puține despre o sesiune până când verificați ambele capete și algoritmul ales.
- **Protejați acum încrederea de lungă durată.** Înregistrările confidențiale sunt o prioritate imediată deoarece copiile capturate persistă. Planificați din timp și pentru firmware, rădăcinile certificatelor și semnarea artefactelor, fiindcă schimbarea cheilor de verificare durează.

## De ce este criptografia post-cuantică mai puternică decât RSA?

### Problema dificilă se schimbă

RSA folosește un modul format prin înmulțirea unor numere prime mari. Computerele clasice nu dispun de o metodă generală practică pentru factorizarea unui modul RSA generat corect la dimensiunile recomandate. Un **computer cuantic relevant pentru criptanaliză**, abreviat uneori CRQC, ar avea suficiente resurse cuantice fiabile pentru a executa algoritmul lui Shor asupra unor parametri criptografici reali. În modelul cuantic relevant, algoritmul lui Shor rezolvă factorizarea numerelor întregi și logaritmii discreți în timp polinomial. [NIST IR 8547, algoritmi vulnerabili la calculul cuantic](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Trecerea de la RSA-2048 la **RSA-3072** îmbunătățește marja clasică. Recomandările NIST privind gestionarea cheilor asociază aceste dimensiuni ale modulului cu aproximativ 112, respectiv 128 de biți de securitate clasică. Niciuna dintre schimbări nu înlocuiește ipoteza factorizării. **ECDH, ECDSA și EdDSA** folosesc curbe eliptice cu chei publice mult mai mici, dar algoritmul lui Shor se aplică și problemei logaritmului discret care le stă la bază. [Recomandările NIST privind gestionarea cheilor](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** schimbă problema de bază în Module Learning With Errors. Pentru a înțelege denumirea, imaginați-vă o colecție mare de ecuații structurate cărora li se adaugă erori mici. Recuperarea informațiilor ascunse din datele publice necesită rezolvarea unei probleme diferite de factorizarea RSA sau calcularea unui logaritm discret pe curbă eliptică. **ML-DSA** se bazează tot pe rețele structurate, dar are un rol criptografic diferit. **SLH-DSA** construiește semnături cu funcții hash și oferă o alternativă aprobată pentru semnare dintr-o familie matematică diferită. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Ce au demonstrat procesoarele cuantice actuale

Un **qubit fizic** este un element hardware afectat de zgomot. Un **qubit logic** codifică informația cuantică prin mai mulți qubiți fizici, astfel încât mașina să detecteze și să corecteze erorile în timpul execuției. Măsura relevantă este numărul de operații logice fiabile pe care mașina le susține într-un calcul amplu. O simplă numărătoare a qubiților nu arată ratele de eroare, operațiile acceptate și timpul necesar pentru finalizarea unui circuit. [Cercetarea NIST privind calculul tolerant la erori cu atomi neutri](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

În decembrie 2026, cercetătorii Quantinuum au raportat **decodarea erorilor în timp real și operații logice universale** pe Helios, folosind un cod care încorporează opt qubiți logici în 30 de qubiți fizici. Experimentul demonstrează o modalitate de a corecta erorile în timpul unor operații utile pe un bloc mic codificat. O execuție Shor completă ar necesita un sistem mult mai mare, capabil să susțină operațiile logice necesare și corectarea erorilor pe durata întregului calcul. Experimentele cu numere întregi mici sau circuite cu răspuns cunoscut nu demonstrează această capacitate. [Raportul Quantinuum despre hardware](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Lucrare experimentală](https://arxiv.org/abs/2612.02257)

### Cât ar dura un atac cuantic asupra RSA-2048?

**Timpul polinomial descrie cum crește volumul de lucru în funcție de dimensiunea intrării.** Pentru o anumită dimensiune a cheii, mașina execută totuși un circuit mare. Durata depinde de viteza corectării erorilor, a operațiilor logice și a răspunsului la măsurători. Hardware-ul suplimentar permite unui proiect să execute în paralel o parte din lucru. Proiecte diferite produc estimări distincte pentru aceeași dimensiune a cheii. [Lucrarea lui Shor despre factorizare](https://arxiv.org/abs/quant-ph/9508027) · [Estimarea Google a resurselor pentru RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Estimare publicată pentru un modul RSA-2048 | Qubiți fizici modelați | Durată estimată |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Sub 1 milion de qubiți zgomotoși | Sub 1 săptămână |
| Pappalardo și colegii, 2026, proiect compact cu cat qubits | Aproximativ 23.000 de cat qubits | 3,14 zile |
| Pappalardo și colegii, 2026, proiect mai rapid cu cat qubits | Aproximativ 611.000 de cat qubits | 1,25 ore |

Acestea sunt **estimări de resurse pentru mașini propuse**. Ambele studii presupun un ciclu de corectare a erorilor de 1 microsecundă și un timp de reacție al controlului de 10 microsecunde. Gidney folosește un cod de suprafață și o rată de eroare a porții de 0,1%. Configurațiile citate cu cat qubits presupun o probabilitate de inversare a fazei la nivel de circuit de 0,05% și nicio inversare de bit. Numărul brut de qubiți din proiecte diferite nu măsoară capacități echivalente. Estimările arată cât ar putea dura o execuție după ce apare hardware adecvat. Nu indică data la care va exista un asemenea hardware. [Estimarea de resurse Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Estimări de resurse pentru cat qubits](https://arxiv.org/abs/2610.37839v2)

**O execuție reușită vizează un singur modul.** Recuperarea cheii private pentru un certificat RSA reutilizat ar afecta fiecare sistem care se bazează pe aceeași cheie. Alte chei generate independent ar necesita atacuri separate, iar sesiunile TLS anterioare cu forward secrecy au propriile schimburi efemere. Această distincție contează când inventariați chei de certificat partajate și vechi mecanisme RSA de transport al cheilor. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### De ce AES rămâne în stivă

**AES** protejează volume mari de date cu o cheie secretă partajată de ambele părți. Shor exploatează factorizarea și logaritmii discreți, matematica din spatele schemelor tradiționale cu cheie publică. Pentru AES, amenințarea cuantică generică este **algoritmul lui Grover**, care reduce numărul de încercări într-o căutare idealizată a cheii de la aproximativ `2^k` la `2^(k/2)` pentru o cheie de `k` biți. Aceasta este o accelerare pătratică. Costul căutării crește în continuare exponențial cu lungimea cheii. [Standardul AES NIST](https://csrc.nist.gov/pubs/fips/197/final) · [Întrebări frecvente NIST PQC despre algoritmul lui Grover](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Cifru simetric | Căutare exhaustivă clasică, ordinul încercărilor | Căutare idealizată Grover, ordinul interogărilor |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

Coloana din dreapta numără **interogări cuantice idealizate**, presupunând o cheie aleasă aleator și suficient text clar și cifrat cunoscut pentru a o identifica. Pentru a estima timpul efectiv, luați în calcul un circuit AES reversibil și multe iterații secvențiale cu corectarea erorilor. NIST mai observă că paralelizarea căutărilor mari reduce avantajul lui Grover față de o căutare clasică paralelă. AES-256 oferă o marjă mai mare pentru căutarea cheii acolo unde profilul dumneavoastră permite sau cere acest lucru. [Întrebări frecvente NIST PQC despre căutarea cuantică practică](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Exemplu:** O arhivă criptată cu AES-256 depinde și de modul în care serviciul își protejează cheia AES. Dacă arhiva conține o cheie încapsulată cu RSA, o viitoare spargere a RSA ar putea expune cheia și permite decriptarea AES obișnuită. Păstrați cifrul pentru datele în volum și prioritizați **schimbul sau încapsularea vulnerabilă a cheilor** pe fiecare traseu. [NIST SP 800-56B Rev. 2, transportul cheilor RSA](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Rol criptografic | Exemplu actual | Migrare post-cuantică |
|---|---|---|
| **Stabilirea cheilor de sesiune** | ECDHE, DH clasic sau transport RSA al cheilor în sisteme vechi | Folosiți un protocol analizat care acceptă ML-KEM sau stabilirea hibridă a cheilor |
| **Demonstrarea identității sau originii** | Semnături RSA-PSS, ECDSA sau EdDSA | Planificați semnături și verificare compatibile cu ML-DSA sau SLH-DSA |
| **Criptarea traficului sau fișierelor** | AES într-un mod adecvat, cum este AES-GCM pentru TLS | Păstrați criptarea simetrică adecvată și protejați modul de stabilire și stocare a cheilor |

*Începeți cu modelul de amenințări. Identificați operația cu cheie publică ce protejează datele sau decizia de încredere înainte să alegeți un înlocuitor.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagrama arată stabilirea cheilor și verificarea identității ca operații separate înainte ca AES să protejeze datele aplicației" >}}

## De ce să migrați înainte ca un computer cuantic să fie gata?

### Colectați acum, decriptați mai târziu

O terță parte care înregistrează astăzi schimburi criptate obține **o copie a textului cifrat și a datelor publice ale handshake-ului**. Dacă părțile au folosit doar stabilirea tradițională a cheilor cu cheie publică, un atac cuantic viitor asupra unui handshake înregistrat ar pune în pericol traficul respectiv. Chiar și ECDHE efemer, care oferă forward secrecy față de compromiterea ulterioară a unei chei de semnare pe termen lung, depinde în continuare de securitatea schimbului efemer înregistrat în rețea. Un **handshake hibrid post-cuantic** acceptat tratează această expunere anume pe segmentul în care ambii parteneri îl negociază. [Foaia de parcurs NIST pentru tranziție](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Exemplu ilustrativ:** O organizație de cercetare transferă rezultate de examinare și documente justificative în 2026. Documentele rămân sensibile **15 ani**, până în 2041. Dacă achiziția, înlocuirea, actualizările și testarea lansării durează **patru ani**, implementarea se termină în 2030.

Comparați **durata confidențialității datelor plus timpul de migrare** cu intervalul incert până la un atac practic. Achizițiile îndelungate și datele confidențiale pe termen lung fac începutul mai timpuriu și mai valoros. [NIST IR 8547, calendarul migrației](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Date sau activ | Întrebarea inițială |
|---|---|
| **Dosare medicale sau de cercetare** | Cât timp ar mai dezvălui informații sensibile un transfer înregistrat? |
| **Copii de rezervă și exporturi** | Ce mecanism cu cheie publică protejează cheile AES stocate și cine păstrează copiile vechi? |
| **Firmware și încrederea la boot** | Cât timp vor accepta dispozitivele instalate rădăcina de semnare actuală și cum vor primi una nouă? |
| **Conținut public cu durată scurtă** | Ce sesiune transportă acreditări sau trafic de administrare autentificat împreună cu materialul public? |

### Semnăturile au alt termen-limită

O **cheie de semnare** protejează integritatea și originea. Dacă un atacator găsește o modalitate practică de a recupera sau imita operația privată de semnare din cheia publică, un verificator vulnerabil ar putea accepta o imagine de firmware sau un certificat fals. Dispozitivele care vor rămâne în uz un deceniu au nevoie de o cale practică pentru instalarea unor noi algoritmi de verificare și ancore de încredere. Acordați atenție semnării firmware-ului actual chiar dacă acesta nu conține date private. [Foaia de parcurs NIST pentru tranziție](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [Centrul de resurse post-cuantice NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Exemplu detaliat:** O flotă verifică firmware-ul cu o cheie fixată în bootloader-ul din prima etapă. Instalarea unui semnatar nou pe serverul de compilare schimbă următoarea semnătură, dar flota are în continuare nevoie de un verificator și de o ancoră de încredere compatibile. Proiectați și testați **actualizarea verificatorului înainte de dezactivarea semnatarului vechi**. Păstrați pachete de recuperare semnate și verificați comportamentul de revenire la o versiune anterioară, inclusiv ce se întâmplă dacă un dispozitiv ratează mai multe cicluri de actualizare.

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Standardele NIST și ce înlocuiește fiecare

**FIPS 203** specifică ML-KEM, un **mecanism de încapsulare a cheilor** bazat pe rețele modulare. O parte folosește cheia publică de încapsulare a partenerului pentru a crea un text cifrat și un secret partajat. Partenerul recuperează același secret cu cheia sa privată de decapsulare. Un protocol autentificat derivă apoi chei de trafic din materialul partajat și folosește criptare simetrică pentru datele aplicației. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, recomandări pentru KEM](https://csrc.nist.gov/pubs/sp/800/227/final)

| Set de parametri ML-KEM | Cheie de încapsulare | Text cifrat |
|---|---:|---:|
| **ML-KEM-512** | 800 de octeți | 768 de octeți |
| **ML-KEM-768** | 1.184 de octeți | 1.088 de octeți |
| **ML-KEM-1024** | 1.568 de octeți | 1.568 de octeți |

*Toate cele trei seturi produc un secret partajat de 32 de octeți. NIST recomandă ML-KEM-768 ca opțiune generală implicită în IR 8547. Urmați profilul nominalizat când un contract sau o politică aplicabilă cere alt set.* [FIPS 203, Tabelul 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** specifică ML-DSA pentru semnături. Un semnatar folosește o cheie privată și publică o semnătură. Un verificator folosește cheia publică pentru a controla octeții semnați. **FIPS 205** specifică SLH-DSA, care oferă diversitate bazată pe hash și semnături mai mari. Alegeți în funcție de politică, dimensiunea semnăturii, performanța de semnare și verificare, modelul de încredere și disponibilitatea implementării. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| Set de parametri ML-DSA | Cheie publică | Semnătură |
|---|---:|---:|
| **ML-DSA-44** | 1.312 octeți | 2.420 de octeți |
| **ML-DSA-65** | 1.952 de octeți | 3.309 octeți |
| **ML-DSA-87** | 2.592 de octeți | 4.627 de octeți |

*Aceste dimensiuni includ cheile brute și semnăturile. Certificatele și codificările de protocol adaugă mai mulți octeți.* [FIPS 204, Tabelul 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, identificatori de certificate ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, identificatori de certificate SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)

**Diversitatea algoritmilor** contează fiindcă un rezultat nou privind rețelele structurate ar putea afecta mai mulți membri ai unei familii de algoritmi implementate. NIST a selectat **HQC**, un KEM bazat pe coduri, pentru standardizare ca alternativă viitoare la ML-KEM. Anunțul selecției este un pas către un standard. Pentru achizițiile destinate producției, folosiți standardele publicate și opțiunile validate permise de politica dumneavoastră. [Selecția HQC de către NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## TLS hibrid, SSH, VPN-uri și suportul certificatelor

### Ce protejează TLS hibrid

**RFC 10024** definește trei grupuri hibride pentru acordul de chei TLS 1.3. `X25519MLKEM768`, implementat frecvent, combină Diffie-Hellman efemer X25519 cu ML-KEM-768. TLS încorporează ambele secrete prin construcția descrisă în RFC 9954. Protecția urmărită supraviețuiește eșecului unei componente dacă cealaltă rămâne sigură, iar protocolul și implementarea respectă ipotezele lor. Politica de fallback hibrid trebuie și ea testată. O conexiune care selectează doar X25519 nu include contribuția ML-KEM. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminologie hibridă](https://www.rfc-editor.org/rfc/rfc9794.html)

**Stabilirea cheilor și autentificarea se negociază separat.** Un serviciu care folosește un certificat bazat pe RSA beneficiază totuși de stabilirea hibridă a cheilor împotriva înregistrării pasive a sesiunii. Semnătura clasică a handshake-ului sau lanțul de certificate contează în continuare când evaluați un atacator viitor care interacționează cu conexiunea sau imită serverul. Înregistrați separat grupul negociat, semnătura handshake-ului și lanțul de certificate. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Graficul compară share-uri X25519 de 32 de octeți cu share-uri X25519MLKEM768 de 1.216 octeți pentru clienți și 1.120 de octeți pentru servere" >}}

| Grup TLS de schimb de chei | Share-ul clientului | Share-ul serverului |
|---|---:|---:|
| **X25519** | 32 de octeți | 32 de octeți |
| **X25519MLKEM768** | 1.216 octeți | 1.120 de octeți |
| **SecP256r1MLKEM768** | 1.249 de octeți | 1.153 de octeți |
| **SecP384r1MLKEM1024** | 1.665 de octeți | 1.665 de octeți |

*Comparația folosește dimensiunile brute ale payload-ului key share.* Varianta hibridă X25519 adaugă **1.184 de octeți la client** și **1.088 de octeți la server** față de share-ul X25519 simplu. Extensiile, alte share-uri oferite, lanțurile de certificate și antetele de transport adaugă alte costuri. [Codificarea key share în TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, dimensiunile share-urilor hibride](https://www.rfc-editor.org/rfc/rfc10024.html)

### Unde se blochează implementarea

**Dimensiunea conexiunii și latența** necesită măsurători separate. Un ClientHello mai mare se întinde uneori pe mai multe segmente TCP. În QUIC, dimensiunea hello interacționează cu dimensiunea datagramelor UDP și limita de amplificare a serverului înainte de validarea adresei. Proxy-urile mai vechi sau echipamentele de inspecție pot trata incorect mesajele mai mari ori grupurile necunoscute. Măsurați **rata de succes, grupul negociat, latența handshake-ului, reîncercările și CPU** pe legături obișnuite și restricționate. Un share mai mare nu indică singur nici costul de dus-întors, nici debitul susținut. [Transport QUIC, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS pentru QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Testați separat **sesiunile complete și reluate** și includeți 0-RTT dacă serviciul acceptă date timpurii. Datele timpurii folosesc chei derivate din cheia pre-partajată înainte ca serverul să contribuie cu un share nou. Un handshake complet cu un grup hibrid arată ce schimb de chei a protejat handshake-ul complet. Verificați separat modul de reluare când stabiliți acoperirea. [TLS 1.3, handshake complet, reluare și 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** a introdus suport pentru ML-KEM, ML-DSA și SLH-DSA și a schimbat comportamentul TLS implicit pentru a prefera grupurile hibride. Notele de lansare OpenSSL spun că `X25519MLKEM768` și `X25519` sunt oferite implicit. O aplicație poate include propria bibliotecă, poate fixa lista de grupuri, poate încărca alt provider sau poate termina conexiunile într-un proxy. Verificați rezultatul serviciului în execuție pentru conexiuni reprezentative. [Notele OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Documentația OpenSSL despre grupurile acceptate](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**Suportul browserelor este doar jumătate dintr-o implementare TLS.** Chrome 131 a trecut de la hibridul Kyber preliminar la varianta finală ML-KEM, cu un identificator diferit de grup TLS. La 3 decembrie 2026, Mozilla a raportat protecție post-cuantică pentru **52% dintre handshake-urile TLS inițiate de Firefox** și a identificat adoptarea limitată de către servere drept o constrângere. Măsurați procentul sesiunilor de pe propriul serviciu care negociază stabilirea hibridă a cheilor. [Trecerea Chrome la ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Actualizarea Mozilla privind tranziția post-cuantică](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** a adăugat `mlkem768x25519-sha256`, iar **10.0** a făcut schema opțiunea implicită. Ambii parteneri au nevoie în continuare de o configurație compatibilă. OpenSSH **10.1** avertizează implicit când schimbul de chei selectat nu oferă protecție post-cuantică. [Suportul post-cuantic OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, specificație informativă pentru schimbul hibrid de chei SSH](https://www.rfc-editor.org/rfc/rfc10042.html)

Verificați separat **autentificarea gazdei și a utilizatorului SSH**. OpenSSH 10.6 a activat algoritmul hibrid de semnătură `ssh-mldsa44-ed25519`, iar 10.6p2 a permis folosirea lui ca algoritm de semnătură CA acceptat. Actualizarea doar a schimbului de chei păstrează configurația actuală de încredere pentru gazde și utilizatori. [Notele de lansare OpenSSH 10.6 și 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

**Implementările VPN** necesită verificări separate pentru protocolul și partenerii exacți. IKEv2 are un cadru pentru mai multe schimburi de chei și o altă extensie pentru combinarea unei chei pre-partajate post-cuantice. Aceste RFC-uri descriu capabilități ale protocolului. Gateway-ul, clientul, aprovizionarea, algoritmii selectați, accelerarea hardware și modulul criptografic specific platformei determină opțiunile oferite de VPN. [RFC 9370, schimburi multiple de chei IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, chei pre-partajate post-cuantice IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="The NSA Just Issued an Urgent Warning About Encryption…" enable="true" >}}

### Un endpoint cu aspect sigur poate ascunde un salt clasic

**Exemplu:** Un portal de beneficii negociază TLS hibrid între browser și un nod de margine CDN. CDN-ul încheie conexiunea browserului, apoi deschide una nouă spre originea portalului. O înregistrare a sesiunii dintre margine și origine care folosește doar ECDHE clasic rămâne vulnerabilă la decriptare ulterioară dacă un atacator obține capacitățile cuantice necesare. Verificați setările marginii și originii, apoi includeți traficul bazei de date, copiile de rezervă și alte trasee din aval când este cazul. [Setările TLS de origine Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagrama prezintă sesiuni TLS separate între browser și margine și între margine și origine, dintre care numai prima negociază stabilirea hibridă a cheilor" >}}

### Suportul certificatelor are nevoie de propria migrare

**Identificatorii de algoritm X.509** permit software-ului să codifice și să recunoască algoritmul unui certificat. RFC 9881 definește identificatori pentru ML-DSA, RFC 9909 acoperă SLH-DSA, iar RFC 9935 acoperă cheile ML-KEM folosite pentru încapsularea cheilor. Un identificator publicat este doar o parte a soluției. Politicile de emitere, depozitele de încredere, instrumentele CA, părțile care se bazează pe certificate, verificarea revocării, infrastructura de testare și clienții cu sisteme de operare vechi stabilesc limitele reale ale implementării. Demonstrați înregistrarea, reînnoirea, revocarea și recuperarea pe flota reală înainte de a impune un nou profil de certificat. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## De ce validarea FIPS 140-3 durează mai mult decât suportul software

**FIPS 203 a devenit final în august 2024.** Suportul bibliotecii, un certificat de validare pentru modul care acoperă implementarea și suportul produsului într-o configurație aprobată sunt etape separate. Dacă politica cere toate trei, data implementării depinde de ultima dintre ele. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Dovadă | Ce vă spune dovada |
|---|---|
| **FIPS 203, 204 sau 205** | Algoritmul și seturile de parametri standardizate de NIST |
| **Cryptographic Algorithm Validation Program (CAVP)** | Implementarea algoritmului testată respectă cerințele aplicabile |
| **Certificat CMVP pentru modul** | Un modul criptografic definit a îndeplinit cerințele FIPS 140 în condițiile documentate |
| **Ghidul de configurare al furnizorului și dovezi din execuție** | Versiunea produsului este legată de modul și efectuează operația necesară în configurația aprobată |

**Limitele modulului** explică o mare parte din diferență. Un laborator examinează un modul specific, inclusiv roluri, servicii, gestionarea parametrilor de securitate sensibili, autoteste și mediul operațional. Cryptographic Module Validation Program analizează dosarul laboratorului. Un certificat poate include o condiție, poate acoperi numai anumite versiuni sau poate lista un serviciu pe care aplicația consumatoare nu îl apelează niciodată. **Security Policy** a modulului precizează condițiile de implementare, iar documentația de integrare a furnizorului ar trebui să explice cum le îndeplinește produsul. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [Manualul de administrare CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**Identificatorul grupului hibrid contează în modul aprobat.** RFC 10024 plasează primul secretul partajat ML-KEM în `X25519MLKEM768`. Pentru `SecP256r1MLKEM768` și `SecP384r1MLKEM1024`, secretul ECDHE este primul. Derivarea hibridă aprobată descrisă în RFC necesită o implementare certificată pentru prima schemă. Verificați politica de securitate a modulului și orice cerințe suplimentare ale organizației pentru ambele componente. [RFC 10024, Secțiunea 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### Ce arată datele publice

**OpenSSL 3.5** a lansat suportul PQC în aprilie 2025. Certificatul NIST **OpenSSL FIPS Provider 3.5.9, nr. #5586** indică drept dată inițială de validare **13 noiembrie 2026** și listează servicii aprobate pentru ML-KEM, ML-DSA și SLH-DSA. Aproximativ 19 luni separă lansarea inițială a bibliotecii de acest certificat de modul. Atribuirea intervalului necesită dovezi distincte despre dezvoltarea furnizorului, testele de laborator și durata analizei CMVP. [Anunțul lansării OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [Certificatul CMVP #5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Politica de securitate a modulului](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

**Modulul criptografic Sansec HSM, certificatul #5503**, indică data inițială de validare **25 august 2026** și listează operații aprobate pentru cele trei familii de algoritmi. Problema achiziției este găsirea unui modul validat care acoperă **operația, integrarea și mediul exacte** de care are nevoie produsul. De exemplu, o operație de semnare aprobată într-un HSM necesită și o autoritate de certificare compatibilă și suficient suport al aplicației. [Certificatul CMVP #5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NIST a folosit un **program de validare interimară cu durată limitată** pentru dosarele mai vechi eligibile, cu expirarea certificatului după doi ani și o procedură de continuare definită. Termenul inițial de depunere era înainte de 1 ianuarie 2024, iar termenul de notificare înainte de 1 octombrie 2024. Un nou modul PQC în 2026 are nevoie de o cale actuală conform regulilor CMVP aplicabile. Cereți furnizorilor certificatul sau statutul real, domeniul preconizat și platforma-țintă. [Tranzițiile programatice CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Module în proces](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagrama conectează un standard de algoritm, o implementare testată, certificatul modulului, integrarea produsului și conexiunea de producție negociată" >}}

### Ce să întrebați furnizorul înainte de cumpărare

1. **Identificați versiunea exactă.** Cereți versiunea produsului, versiunea modulului criptografic, numărul certificatului și platformele acoperite de politica de securitate.
2. **Verificați serviciul concret.** Întrebați ce operații aprobate acoperă încapsularea și decapsularea ML-KEM, stabilirea cheilor în grupul hibrid ales sau semnarea și verificarea.
3. **Cereți dovezi din execuție.** Întrebați cum se verifică modul aprobat și grupul negociat. Controlați ambele capete și orice terminator TLS intermediar.
4. **Analizați condițiile.** Confirmați restricțiile relevante privind sursele de entropie, cheile externe, seturile de parametri, mediile operaționale aprobate și actualizările.
5. **Planificați întârzierile.** Dacă asocierea necesară este încă în proces, înregistrați o dependență de achiziție sau implementare. Folosiți o configurație conformă în producție și organizați teste de compatibilitate acolo unde politica permite.

**Exemplu:** Un client reglementat solicită FIPS 140-3 pentru un gateway. Furnizorul arată un certificat pentru altă versiune a modulului și o captură de ecran cu negociere hibridă pe o versiune de test. Cereți certificatul și politica de securitate pentru **versiunea de producție livrată clientului** și verificați serviciul hibrid real în modul aprobat.

## Ce înseamnă termenele guvernamentale în decembrie 2026

**NIST IR 8547 final** programează deprecierea schemelor specificate de semnare și stabilire a cheilor vulnerabile la calculul cuantic după **2030** și interzicerea lor în standardele și ghidurile NIST după **2035**. Raportul stabilește ținte mai timpurii pentru sistemele federale prioritare. Tratați aceste date drept repere pentru planificare și tranziția standardelor. Ele nu prezic când un atac cuantic va deveni practic. [NIST IR 8547 final](https://csrc.nist.gov/pubs/ir/8547/final)

**Ordinul executiv 14412 și OMB M-26-15** stabilesc o traiectorie federală americană mai strictă. Ordinul executiv stabilește 31 decembrie **2030** pentru stabilirea post-cuantică a cheilor și 31 decembrie **2031** pentru semnături digitale post-cuantice pe activele federale de mare valoare și sistemele cu impact ridicat. Memorandumul OMB aplică migrarea sistemelor vizate și exclude sistemele de securitate națională din domeniul său. Verificați ce autoritate se aplică înainte să folosiți o dată într-un plan de achiziție sau remediere. [Ordinul executiv 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

Secțiunea 6 a ordinului îi cere și NIST să **revizuiască procesele CMVP pentru a accelera validarea** în termen de 180 de zile de la 22 iunie 2026. Un ordin de accelerare a validării nu elimină dependența proiectului până când certificatul necesar al modulului și configurația produsului nu sunt disponibile. [Ordinul executiv 14412, Secțiunea 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**Sistemele de securitate națională** urmează ghidurile aplicabile NSA și CNSS, inclusiv CNSA 2.0 pentru utilizările acoperite. La **2 decembrie 2026**, NSA a îndemnat proprietarii, operatorii și furnizorii NSS să accelereze imediat migrarea. Ghidul evidențiază inventarele criptografice, dependențele TLS și de încredere, achizițiile, produsele validate și suportul pentru schimbări viitoare de algoritm. Alte organizații trebuie să determine termenele din contracte, reglementări și durata de viață a datelor. [Avizul NSA din decembrie 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [Centrul de resurse PQC al NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Tech giants, NSA issue urgent encryption warning" enable="true" >}}

## Ce înseamnă cercetările recente pentru securitatea generală

### Ce a schimbat IA în privința amenințării RSA

**IA îi ajută deja pe cercetători să caute circuite mai bune.** Un preprint din noiembrie 2026 de Li și colegii folosește un LLM pentru a căuta proiecte îmbunătățite ale aritmeticii cuantice din algoritmul lui Shor. Echipa estimează un circuit RSA-2048 cu mai puțin de un miliard de operații Toffoli, un tip de poartă cuantică folosit pentru a calcula costul circuitului. Lucrarea verifică elemente ale proiectului și estimează volumul de lucru logic. Nu raportează executarea circuitului complet sau recuperarea unei chei RSA-2048 reale. [Li și colegii, compilare cuantică RSA-2048](https://arxiv.org/abs/2611.31158)

**Cercetarea asistată de IA ar putea reduce necesarul de resurse cuantice sau ar putea ajuta la găsirea unei scurtături clasice.** Al doilea rezultat ar schimba amenințarea chiar și fără un computer cuantic. În evaluarea din 3 decembrie, BSI din Germania nu a identificat o amenințare imediată și generalizată la criptografia folosită în mod normal, pe baza informațiilor disponibile. Agenția a avertizat că progresele matematicii asistate de IA ar putea scurta termenele actuale ale migrației. Pentru o afirmație despre spargerea RSA, căutați un modul reprezentativ de 2.048 de biți, factori verificați independent sau o demonstrație echivalentă validă și un cost declarat. Cheile generate slab și cazurile de test reduse răspund unor întrebări mai restrânse. [Evaluarea riscului BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

Aceeași limită a dovezilor se aplică și altor primitive. Anthropic a raportat un atac îmbunătățit asupra a **șapte din zece runde AES-128** în iulie 2026. AES-128 complet folosește toate zece. Separat, NCSC din Regatul Unit nu a găsit o amenințare practică la adresa **ML-KEM sau ML-DSA** standardizate în cercetări teoretice recente despre problemele rețelelor și și-a menținut recomandările de migrare. Citiți algoritmul, parametrii și modelul de calcul afectate înainte de a schimba o decizie de producție. [Cercetarea Anthropic privind AES cu runde reduse](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Evaluarea NCSC britanică a cercetării post-cuantice](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### Dacă P ar fi egal cu NP?

**P versus NP este o întrebare deschisă despre calculul clasic.** În linii mari, P conține probleme de decizie cu soluții în timp polinomial. NP conține probleme ale căror soluții propuse pot fi verificate în timp polinomial. Problema de decizie a factorizării întreabă dacă un număr are un factor netrivial până la o limită dată. Un factor propus poate fi verificat ușor prin împărțire. O metodă eficientă de a răspunde la aceste întrebări cu da sau nu ar permite restrângerea limitelor până la găsirea unui factor. [Clay Mathematics Institute, P versus NP](https://www.claymath.org/millennium/p-vs-np/) · [Formularea formală a problemei de Stephen Cook](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Un rezultat constructiv și practic P = NP ar avea consecințe dincolo de RSA.** O căutare generală eficientă ar amenința și alte ipoteze cu cheie publică și chei simetrice, deoarece o cheie candidată se verifică ușor folosind text clar și cifrat cunoscut. Timpul polinomial, singur, nu oferă un timp de execuție practic pentru dimensiunile uzuale ale parametrilor. O demonstrație P ≠ NP ar stabili o separare în cazul cel mai nefavorabil, dar ar lăsa loc factorizării eficiente sau atacurilor asupra unor probleme criptografice specifice. Algoritmul lui Shor arată deja de ce amenințarea cuantică la adresa RSA nu depinde de rezolvarea acestei întrebări clasice. [Clay Mathematics Institute, P versus NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich despre complexitatea în criptografie](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Lucrarea originală a lui Shor](https://arxiv.org/abs/quant-ph/9508027)

**Securitatea depinde de inventarierea limitelor dintre organizații.** O tranzacție comercială poate trece prin browsere, gateway-uri gestionate, SaaS terț și stocare. Versiunile browserelor, serviciile gestionate și echipamentele de rețea urmează programe diferite. Înregistrați responsabilul și dovezile la fiecare limită și includeți în contractele furnizorilor reperele de reînnoire și înlocuire.

**Agilitatea algoritmilor are nevoie de o definiție operațională.** O listă configurabilă de algoritmi ajută când apare o primitivă nouă. Flota are nevoie în continuare de capacitate, biblioteci, ancore de încredere, monitorizare și un proces de recuperare pentru o tranziție sigură. Definiți agilitatea drept **capacitatea demonstrată de a testa, implementa, măsura și reveni la un profil nou aprobat**. Păstrați algoritmii vechi doar acolo unde politica permite și documentați data de retragere pentru excepții. Un indicator de funcție fără dovezi de implementare este un semnal slab de pregătire. [Foaia de parcurs NIST pentru tranziție](https://csrc.nist.gov/pubs/ir/8547/final) · [Centrul de resurse PQC al NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Concentrarea creează urgență fără să impună o înlocuire grăbită.** Stabilirea hibridă a cheilor reduce expunerea la o slăbiciune neașteptată. Abordările matematice independente, precum semnăturile bazate pe hash, oferă apărătorilor și alte opțiuni când politica și constrângerile produsului permit. Schimbarea mai multor dependențe de încredere simultan crește riscul de întrerupere. Migrați pe fiecare traseu de rețea și lanț de verificare validate, păstrând responsabilitatea pentru fiecare excepție. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Bank Encryption is Not Broken! - Computerphile" enable="true" >}}

## Un plan de implementare cu verificări măsurabile

### 1. Inventariați deciziile criptografice

Înregistrați **fiecare punct final acceptat, client, protocol, bibliotecă criptografică, lanț de certificate, semnatar, depozit de chei, limită a modulului și durata de viață a datelor**. Includeți sarcini din afara traficului interactiv, precum exporturi în lot, conturi de serviciu, copii de rezervă offline, înrolarea dispozitivelor și recuperarea în caz de dezastru. Identificați cine decide profilul criptografic folosit de fiecare traseu. Colectați o valoare de referință înainte de a schimba valorile implicite. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [Ghidul OMB M-26-15 privind inventarul și migrarea](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Testați pilot confidențialitatea hibridă pe un traseu controlat

Alegeți un serviciu cu **trafic sensibil pe termen lung și puncte finale pe care le controlați**. Observați dacă un client și un server reprezentative negociază grupul așteptat, apoi verificați fiecare segment TLS. Adăugați în același test un client vechi, o legătură restricționată și un intermediar. Înregistrați grupul, rata de succes, timpul p95 al handshake-ului, eșecurile și comportamentul de recuperare. Etichetați ce a fost măsurat și în ce versiuni software. Testați separat configurația aprobată când este necesar. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Testați separat încrederea și semnarea

Enumerați **semnatarii și verificatorii** pentru certificate, software, firmware, boot, depozite de pachete și înregistrări semnate intern. Testați semnăturile noi într-un mediu de pregătire cu fiecare verificator prevăzut, inclusiv hardware mai vechi și instrumente de recuperare offline. Stabiliți un plan de tranziție pentru chei, ancore de încredere și obiecte semnate istorice. Pentru semnături bazate pe hash cu stare, urmați cerințele aplicabile de gestionare a stării sau folosiți o alternativă aprobată potrivită fluxului de lucru. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Stabiliți un plan de eliminare pentru software fără suport

Pentru fiecare dependență fără suport, urmăriți **responsabilul, reperul furnizorului, impactul asupra politicii, datele afectate și data înlocuirii**. Atribuiți fiecărei excepții un termen de expirare și un motiv măsurabil de închidere. O limită criptografică fixată în cod într-un produs cu ani de utilizare rămași este o prioritate de achiziție.

| Verificarea migrării | Dovezi de colectat |
|---|---|
| **Interoperabilitate** | Rezultate care arată grupul sau semnătura selectată pentru fiecare pereche de parteneri necesară |
| **Performanță** | Succesul conexiunilor înainte și după, latența p95, reîncercările, CPU și comportamentul de transport relevant |
| **Conformitate** | Certificatul activ exact, politica de securitate, serviciul, mediul operațional și rezultatul modului aprobat |
| **Continuitatea încrederii** | Înregistrare, reînnoire, revocare, recuperare firmware și revenire verificate |
| **Excepții vechi** | Responsabil nominalizat, profil de rezervă permis, domeniu și dată de retragere |

**Următorul pas:** Alegeți traseul de rețea care transportă datele sensibile cu cea mai lungă durată de confidențialitate. Identificați grupul activ de stabilire a cheilor pe fiecare segment. Dacă traseul rămâne clasic, aflați dacă prima piedică este un partener, o setare de produs, un protocol sau o cerință de validare. Puneți migrarea semnăturilor și a ancorelor de încredere într-un calendar paralel. Ambele planuri au nevoie de dovezi din sistemul în funcțiune înainte să le închideți.

Pentru context despre hardware și modelul de calcul, citiți [prezentarea generală despre calculul cuantic și securitatea cibernetică](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Referințe

### Standarde NIST, validare și politica de migrare

- [FIPS 203, încapsularea cheilor ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, semnături digitale ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, semnături digitale SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, security requirements for cryptographic modules](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, recommendations for key-encapsulation mechanisms](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Final NIST IR 8547, transition to post-quantum cryptography standards](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CMVP validated module search](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, securing the nation against advanced cryptographic attacks](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, execution of the migration to post-quantum cryptography](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Standarde Internet

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, hybrid key exchange in TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, post-quantum and traditional hybrid TLS groups](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, ML-KEM and traditional hybrid SSH key exchange](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA pentru X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA pentru X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM pentru X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Hardware cuantic și criptoanaliză

- [Shor's polynomial-time quantum algorithms for factoring and discrete logarithms](https://arxiv.org/abs/quant-ph/9508027)
- [Gidney's estimate for factoring RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo și colaboratorii, estimări ale resurselor pentru factorizarea RSA-2048 cu qubiți cat](https://arxiv.org/abs/2610.37839v2)
- [Brown și colaboratorii, decodarea în timp real a erorilor pe un procesor cuantic](https://arxiv.org/abs/2612.02257)
- [Li și colaboratorii, compilare asistată de IA pentru factorizarea RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Pentru vizionare suplimentară

- [Did AI Just Crack Encryption?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Tech giants, NSA issue URGENT encryption warning: 'DO NOT IGNORE THIS'](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [The NSA Just Issued an Urgent Warning About Encryption…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Bank Encryption is Not Broken! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
