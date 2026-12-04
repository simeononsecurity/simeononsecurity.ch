---
title: "Ce s-ar întâmpla dacă RSA ar fi compromis astăzi?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Află ce ar putea expune compromiterea practică a RSA, ce sesiuni TLS și-ar păstra confidențialitatea și cum să refaci certificatele, tokenurile și sistemele de semnare."
genre: ["Criptografie", "Răspuns la incidente"]
tags: ["RSA", "compromiterea cheilor criptografice", "TLS", "secretizarea redirecționării", "PKI", "semnarea codului", "agilitate criptografică"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "O componentă ceramică fisurată pe o placă de circuite întunecată, cu trasee albastre și de culoarea chihlimbarului."
coverCaption: ""
---

Dacă cineva ar demonstra o metodă fiabilă și accesibilă pentru recuperarea cheilor private RSA din chei publice obișnuite, două aspecte ar necesita atenție imediată. **Datele înregistrate și protejate prin transportul cheilor RSA ar putea deveni lizibile. Sistemele care se bazează pe semnături RSA ar putea accepta identități, tokenuri sau actualizări falsificate.** Sesiunile TLS anterioare care au folosit Diffie-Hellman efemer și-ar păstra confidențialitatea împotriva recuperării cheilor RSA de una singură, dacă schimbul rămâne sigur, iar secretele sesiunii rămân private. [RFC 10015, transportul vechi de chei TLS](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Acesta este un incident ipotetic. În evaluarea din 3 decembrie 2026, BSI din Germania nu a identificat, pe baza informațiilor disponibile, o amenințare imediată și generalizată la adresa criptografiei implementate în mod obișnuit. Răspunsul de mai jos presupune o metodă verificată independent de recuperare a cheilor private RSA, la un cost relevant pentru sistemele afectate. Pentru context despre cum ar putea ajunge un computer cuantic în acest punct, citește [ghidul de migrare post-cuantică](/articles/post-quantum-cryptography-rsa-migration/). [Evaluarea BSI din decembrie 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## Ce ar însemna compromiterea RSA?

Prima decizie este **ce chei și operațiuni afectează rezultatul**. O cheie publică RSA conține modulul. Factorizarea unui modul generat corect la un cost practic ar permite reconstruirea capacității cheii private, afectând atât criptarea, cât și semnăturile RSA pentru dimensiunile de cheie vizate. O eroare a unei biblioteci la gestionarea unui singur mod de criptare ar avea un domeniu mai restrâns. Scurgerea unei chei private indică sistemele care folosesc aceeași cheie și încrederea delegată de aceasta. [RFC 8017, criptare și semnături RSA](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 Partea 1, compromiterea cheilor](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Rezultatul raportat | Ce trebuie stabilit înainte de acțiune | Primul răspuns |
|---|---|---|
| O cheie privată a fost expusă | Unde sunt reutilizate aceeași cheie și încrederea asociată | Înlocuiește cheia și elimină încrederea afectată |
| Eroare într-o bibliotecă sau în padding | Ce versiuni, operațiuni și configurații sunt expuse | Aplică remedierea, dezactivează modul afectat și evaluează expunerea cheii |
| Recuperare practică a cheilor private RSA | Ce dimensiuni de chei și distribuții obișnuite sunt afectate și cât costă fiecare cheie | Planifică eliminarea dependențelor RSA afectate din produse |

Chiar și o oră pentru fiecare cheie ar conta pentru o autoritate de certificare, un emitent de tokenuri sau un semnatar de actualizări. O singură cheie de încredere ar putea acoperi mii de sisteme. Același cost are alt efect asupra cheilor generate independent și distribuite între servicii fără legătură. Cere **resursele per cheie, rata de eșec și dovezi de reproducere independentă** înainte să tratezi o demonstrație drept măsură a expunerii la scară largă. Schimbarea paddingului sau a funcției hash nu remediază compromiterea unei chei private RSA recuperate. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Ghidul NIST privind gestionarea cheilor](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Ce trafic anterior ar putea deveni lizibil?

### Transportul cheilor RSA în TLS vechi

În TLS vechi cu schimb de chei `TLS_RSA_*`, clientul criptează secretul premaster cu cheia publică RSA a serverului. Dacă cineva a înregistrat handshake-ul complet și traficul criptat, recuperarea ulterioară a cheii private RSA ar expune materialul folosit pentru derivarea cheilor de trafic. Cifrul de date ar fi putut fi AES-256. Slăbiciunea ține de modul în care sesiunea a obținut cheia AES. **Reînnoirea certificatului serverului astăzi nu ar proteja capturile anterioare.** RFC 10015 depreciază transportul cheilor RSA în TLS 1.2 și DTLS 1.2. [RFC 10015, transportul cheilor RSA](https://www.rfc-editor.org/rfc/rfc10015.html)

### Diffie-Hellman efemer cu autentificare RSA

Într-o conexiune TLS 1.2 `ECDHE_RSA`, Diffie-Hellman efemer cu curbă eliptică stabilește secretul comun, iar RSA autentifică schimbul. TLS 1.3 acceptă și semnături RSA pentru autentificare, în timp ce handshake-urile sale complete cu cheie publică folosesc un mecanism separat de stabilire a cheilor. Recuperarea exclusivă a cheii de semnătură RSA nu ar dezvălui secretul efemer din înregistrare. **Conexiunile viitoare sunt expuse impersonării dacă clienții continuă să aibă încredere în autentificarea compromisă.** Atacatorul ar avea nevoie și de o modalitate de a prezenta un endpoint fals acestor clienți. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, autentificare și secretizarea redirecționării](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Două căi TLS. Transportul cheilor RSA expune traficul înregistrat după recuperarea cheii serverului. Diffie-Hellman efemer protejează traficul anterior împotriva recuperării exclusive a RSA, în timp ce sesiunile viitoare autentificate cu RSA sunt expuse impersonării." caption="Compară stabilirea cheilor și autentificarea pentru fiecare conexiune înregistrată." >}}

Această distincție se aplică unei **compromiteri exclusiv a RSA**. Un sistem cuantic capabil să ruleze algoritmul lui Shor la scară suficientă ar amenința și logaritmii discreți folosiți de Diffie-Hellman tradițional și de curbele eliptice. Evaluează separat sesiunile reluate și datele timpurii față de handshake-urile complete, deoarece proprietățile lor de stabilire a cheilor diferă. O sesiune cu stabilire hibridă de chei ML-KEM are o altă dependență de confidențialitate, dar lanțul de certificate și semnăturile handshake-ului necesită o evaluare separată. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, reluare și date timpurii](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, grupuri TLS hibride](https://www.rfc-editor.org/rfc/rfc10024.html)

### E-mailuri criptate, copii de siguranță și exporturi

Datele stocate prezintă o distincție similară. O arhivă criptată stochează adesea text cifrat AES împreună cu o copie a cheii de date împachetată pentru fiecare destinatar. **Recuperarea cheii RSA a unui destinatar ar pune în pericol toate copiile vechi accesibile, împachetate cu acea cheie.** Verifică plicul criptografic sau înregistrările de gestionare a cheilor pentru algoritmul de împachetare folosit efectiv. S/MIME și CMS acceptă mai multe mecanisme, așadar formatul fișierului nu dovedește singur expunerea. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM în CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Dacă o terță parte deține deja cheia veche împachetată și textul cifrat, reîmpachetarea copiei tale o lasă pe a lor disponibilă pentru decriptare. Pentru datele pe care le controlezi, folosește chei de date noi cu un mecanism de împachetare acceptat și criptează din nou datele ale căror chei ar fi putut fi expuse. Aplică cerințele de păstrare arhivelor, copiilor de siguranță imuabile și dovezilor păstrate pentru incidente. [NIST SP 800-57 Partea 1, recuperarea și compromiterea cheilor](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Ce identități nu ar mai fi de încredere?

### Site-uri web și autorități de certificare

Începe cu **întregul lanț de certificate**. O cheie RSA finală autentifică un anumit site sau un set de nume. O cheie CA compromisă are efect mai larg, deoarece clienții au încredere în certificatele emise sub autoritatea CA, în limitele numelor și politicilor aplicabile. Un certificat final cu cheie publică pe curbă eliptică ar putea depinde în continuare de o CA intermediară RSA sau de o ancoră de încredere RSA. Verifică fiecare cheie emitentă și semnătura handshake-ului acceptată de client. [RFC 5280, validarea lanțului de certificare](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, autentificarea certificatelor](https://www.rfc-editor.org/rfc/rfc9846.html)

O cheie finală compromisă necesită de obicei o cheie nouă, revocarea certificatului și reemiterea lui. **O compromitere la nivelul algoritmului ar necesita și schimbări coordonate în ceea ce acceptă clienții și depozitele de încredere.** Un certificat nou care folosește RSA afectat ar recrea dependența. Dacă CA compromisă rămâne de încredere, înlocuirea exclusivă a certificatului unui site legitim lasă clienții să accepte un alt certificat valid emis de acea CA. Coordonează acțiunile CA și ale depozitelor de încredere, testează lanțul înlocuit pe flota reală de clienți și ține cont de sistemele cu chei fixate. [Cerințele de bază TLS ale CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Un client are încredere într-o rădăcină RSA și într-un intermediar RSA. Intermediarul semnează un certificat final ECDSA, astfel încât conexiunea rămâne dependentă de RSA la nivelul emitentului." caption="Algoritmul cheii publice din certificatul final este o dependență. Verifică și cheile emitente și ancora de încredere." >}}

### Tokenuri API și acces administrativ

Un API care acceptă `RS256` are încredere în semnături RSA peste revendicările tokenurilor. Dacă cheia privată a emitentului poate fi recuperată, un token falsificat ar putea trece verificarea semnăturii la serviciile care încă au încredere în cheia publică respectivă. **O durată de viață scurtă limitează valabilitatea unui token furat.** Cheia recuperată poate semna în continuare tokenuri noi cât timp serviciile o acceptă. Identifică toate serviciile care acceptă emitentul, oprește acceptarea cheii și a algoritmului afectat, după caz, și verifică cheile de semnare stocate în cache de gateway-urile API și aplicații. [RFC 7518, algoritmi JOSE](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, bune practici JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH separă și autentificarea gazdei și a utilizatorului de schimbul cheilor de transport. `rsa-sha2-256` și `rsa-sha2-512` folosesc chei RSA cu funcții hash mai puternice decât vechea schemă de semnătură `ssh-rsa`. Recuperarea unei chei RSA ar afecta și aceste semnături. Verifică cheile gazdă ale serverelor de încredere, cheile utilizatorilor și autoritățile de certificare SSH înainte să declari sigur un mediu. Stabilește o modalitate verificată prin care clienții să primească noile chei gazdă. [RFC 8332, semnături RSA în SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, schimbul cheilor SSH](https://www.rfc-editor.org/rfc/rfc9142.html)

### Software, firmware și semnături cu durată lungă

Actualizările software depind de cheile recunoscute de clienți. Dacă un dispozitiv are încredere într-o rădăcină de semnare RSA afectată, instalarea unui semnatar nou pe serverul de compilare schimbă versiunea următoare, dar nu și politica de verificare a dispozitivului. Planifică **modul în care verificatoarele instalate vor primi o nouă ancoră de încredere și vor respinge semnăturile vechi** înainte să te bazezi pe înlocuire. Dacă toate cheile autorizate pentru tranziția de încredere sunt compromise, recuperarea ar putea necesita un canal independent de distribuire sau de aprovizionare. [Specificația The Update Framework, chei rădăcină și recuperare](https://theupdateframework.github.io/specification/latest/)

Pentru o versiune veche, păstrează artefactele cunoscute ca fiind corecte, hash-urile, metadatele semnate și înregistrările independente. O marcă temporală ajută doar dacă propriul lanț de încredere și dovezile timpului rămân fiabile. Verifică sursa mărcii temporale și politica de validare pentru semnăturile istorice. [RFC 3161, protocolul mărcilor temporale](https://www.rfc-editor.org/rfc/rfc3161.html) · [Ghidul NIST privind gestionarea cheilor](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Ce ar trebui să facă mai întâi responsabilii de răspuns?

### 1. Confirmă domeniul și păstrează dovezile

Tratează primul raport ca pe un indiciu de incident. Identifică operațiunea afectată, intervalul dimensiunilor de cheie, resursele necesare, demonstrația și evaluarea independentă. Separă confirmările organizației de întrebările nerezolvate. Păstrează **metadatele handshake-ului, lanțurile de certificate, identificatorii cheilor de semnare, versiunile depozitelor de încredere, artefactele cunoscute ca fiind corecte și jurnalele relevante**. Protejează dovezile restricționate conform politicii de gestionare a incidentelor. Ai nevoie de dovezi istorice pentru a evalua pierderea confidențialității și de configurațiile curente pentru a evalua riscul de impersonare. [NIST SP 800-61 Rev. 3, răspuns la incidente](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Ordinează munca după riscul pentru încredere și confidențialitate

| Dependență | Dovezi de colectat | Prima măsură de limitare |
|---|---|---|
| CA RSA sau autoritate de semnare | Calea de încredere, verificatoarele și cheile delegate | Coordonează revocarea sau eliminarea încrederii și stabilește un înlocuitor verificat |
| Semnatar de tokenuri RSA | ID-urile cheilor emitentului și verificatoarelor, algoritmii acceptați, distribuția cheilor | Oprește acceptarea semnatarului afectat și restabilește o cale verificată de semnare |
| Transport vechi de chei TLS RSA | Sesiuni negociate pe fiecare segment de rețea și ID-uri istorice ale cheilor afectate | Elimină transportul cheilor RSA și evaluează expunerea traficului păstrat |
| Cheie de date împachetată cu RSA | Copii ale textului cifrat, cheile destinatarilor și retenția | Protejează copiile accesibile și schimbă materialul de criptare expus |
| Semnarea firmware-ului sau a pachetelor | Ancorele de încredere ale dispozitivelor, politica de actualizare și mecanismul de recuperare | Verifică o tranziție sigură a încrederii înainte de reluarea căii de actualizare afectate |

Prioritățile depind de **ce încredere ajunge la cele mai multe sisteme și ce pierdere de confidențialitate este cel mai greu de inversat**. Un furnizor de identitate cu schimb TLS hibrid trebuie să evalueze și cheile de semnare a tokenurilor. Acordă atenție timpurie unui gateway vechi dacă datele transmise vor rămâne sensibile ani la rând. Notează responsabilul și dovezile necesare pentru închiderea fiecărei acțiuni. [NIST SP 800-57 Partea 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Ghidul NIST privind agilitatea criptografică](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Înlocuiește încrederea și testează rezultatul pe căi reale

Alege înlocuirile în funcție de defectul confirmat. Dacă un rezultat clasic afectează RSA, iar o analiză independentă susține algoritmii cu curbe eliptice, o opțiune existentă cu curbe eliptice ar putea limita pe termen scurt riscul într-o aplicație cu parteneri compatibili. Dacă amenințarea afectează și logaritmii discreți, planifică stabilirea post-cuantică a cheilor și autentificarea pentru fiecare protocol. **ML-KEM și ML-DSA au funcții diferite.** Înainte de aplicarea înlocuirii, confirmă grupurile acceptate, lanțul de certificate, modulul criptografic aprobat și serviciul când este cazul, precum și calea de recuperare. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Testează atât succesul, cât și eșecul. Verifică dacă înlocuirea funcționează pe clienții așteptați, dacă vechile chei eșuează, dacă rotația ajunge la verificatoarele cu cache și dacă clienții fără suport primesc un eșec controlat. Testează separat segmentul browser-edge și edge-origin. După actualizare, înregistrează politica configurată împreună cu algoritmul negociat sau acceptat de fiecare client sau serviciu testat. [Ghidul NIST privind agilitatea criptografică](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Un scenariu practic de incident

O companie identifică trei dependențe RSA în serviciul său de beneficii. Site-ul pentru clienți are un certificat RSA pentru TLS 1.3, iar sesiunile complete analizate au folosit ECDHE efemer. Un gateway vechi accepta transport RSA static pentru fluxul unui partener. Gateway-urile API ale aceleiași companii acceptă tokenuri de la un emitent RSA. Presupune că recuperarea practică exclusiv a cheilor RSA a fost confirmată și că secretele sesiunii nu au fost divulgate.

1. **Responsabilii de identitate** înlocuiesc semnatarul tokenurilor și elimină cheia veche din fiecare verificator. Într-un mediu controlat, testează respingerea unui token intern de test semnat cu cheia retrasă.
2. **Responsabilii web** înlocuiesc încrederea în certificatul afectat și verifică lanțurile rezultate și algoritmii handshake-ului pe clienții compatibili. Sesiunile ECDHE înregistrate rămân în afara evaluării de decriptare istorică prin recuperarea exclusivă a RSA.
3. **Responsabilii de date** identifică perioadele și cheile folosite de fluxul vechi al partenerului. Dezactivează schimbul vechi și evaluează care transferuri înregistrate anterior ar putea expune date sensibile.

Toate cele trei dependențe implică RSA, dar dovezile necesare pentru închidere diferă. O echipă verifică **respingerea cheii emitentului**, alta verifică **calea de autentificare activă**, iar a treia documentează **expunerea istorică**. Păstrează separat aceste concluzii în evidența incidentului. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## Ce înseamnă asta pentru tine?

Dacă folosești un serviciu afectat, urmează avertizarea verificată a acestuia și aplică actualizările browserului, sistemului de operare și aplicațiilor din canale de distribuire de încredere. Dacă serviciul confirmă expunerea acreditărilor, schimbă acreditările afectate prin procesul de recuperare verificat. Dacă primești mesaje contradictorii despre o actualizare urgentă de securitate, contactează furnizorul sau serviciul printr-o cale cunoscută înainte să acționezi.

Dacă operezi un serviciu, alege o tranzacție critică și notează **toate cheile care stabilesc confidențialitatea, autentifică conexiunea, semnează identitatea sau verifică o actualizare software**. Înregistrează cine controlează fiecare verificator și cum primește o înlocuire. Testează schimbarea cât timp ai o cale de actualizare de încredere. Cea mai utilă pregătire este dovada că sistemul va accepta noua încredere și o va respinge pe cea veche. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Ghidul NIST privind agilitatea criptografică](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Referințe

- [RFC 8017, specificații de criptografie RSA](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, eliminarea schimburilor vechi de chei TLS 1.2 și DTLS 1.2](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, profilul Internet pentru certificate X.509 și CRL](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 Partea 1 Rev. 5, gestionarea cheilor](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, recomandări de răspuns la incidente](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, ghidul tranziției post-cuantice](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, considerații pentru obținerea agilității criptografice](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
