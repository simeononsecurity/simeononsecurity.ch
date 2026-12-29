---
title: "De ce receptorul mobil RTK rămâne în soluție flotantă"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnostichează soluția RTK flotantă cu vârsta corecțiilor, mesajele RTCM primite și starea receptorului UM980."
genre: ["Navigație prin satelit"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "Depanare GNSS"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Ilustrație cu un receptor mobil GNSS, o stație de referință și fluxul de corecții dintre ele."
coverCaption: ""
---

Ieri, o echipă de topografie a obținut **RTK fix** pe un reper cunoscut cu receptorul UM980. Astăzi, în același punct și cu același serviciu, receptorul rămâne în **soluție flotantă**. Clientul indică o conexiune activă. Verifică echipa legătura de corecții sau mută antena?

**Începe la receptor și aliniază trei evidențe.** Compară mesajele primite, vârsta corecțiilor folosite conform receptorului și starea soluției. Dacă nu mai sosesc cadre înaintea schimbării de stare, urmărește transportul. Dacă sosesc observații compatibile și receptorul folosește corecții recente, verifică urmărirea sateliților și referința. Echipa este fictivă. Simularea arată cum citești indicii înainte să schimbi montajul.

## De ce același reper nu mai dă o soluție fixă

**Soluția flotantă descrie estimarea ambiguităților de fază.** Receptorul măsoară faza undei radio, dar la început nu știe numărul întreg de lungimi de undă între satelit și antenă. Soluția flotantă estimează numere reale. Cea fixă determină numere întregi. Contează continuitatea, observațiile comune și geometria sateliților utili. În același loc, geometria și recepția diferă de la o zi la alta. [Fundamentele RTK ale ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Conexiunea, folosirea corecțiilor și rezolvarea ambiguităților se verifică separat.** Sesiunea poate rămâne deschisă când puntea nu mai transmite receptorului. Un cadru intact poate conține date vechi. Receptorul poate folosi corecții recente și avea totuși nevoie de măsurători de fază continue. Numărul sateliților nu arată ce sateliți și frecvențe au în comun cele două capete. Compară cele trei evidențe.

## Urmărește o observație de la bază la receptor

**RTCM este formatul. NTRIP este unul dintre mijloacele de transport.** Baza sau rețeaua trimite fluxul la un server de distribuție. Clientul alege punctul de montare și transmite octeții la intrarea de corecții. O legătură radio poate livra direct RTCM fără server sau punct de montare. Verifică mai întâi ce ajunge la receptor. [Prezentarea NTRIP de la BKG](https://igs.bkg.bund.de/ntrip/about)

Verifică dacă punctul furnizează o **stație virtuală de referință (VRS)**. Aceasta are nevoie de poziția receptorului, de obicei prin mesaje NMEA GGA actuale de la client. Dacă furnizorul le cere, verifică dacă ajung. Copia trimisă ajută la alegerea sau generarea referinței. În GGA înregistrat local citești calitatea soluției. Pentru radio direct, verifică ieșirea bazei și legătura locală. [Instrucțiunile Unicore pentru conexiune și GGA](https://en.unicore.com/faq/)

**Observă intrarea înainte de a schimba montajul.** Capturează pasiv la receptor sau înregistrează exact octeții trimiși de punte și notează locul capturii. Verifică separat portul, parametrii seriali și cablarea. Jurnalul serverului nu confirmă livrarea. Jurnalul punții nu confirmă acceptarea de către receptor.

Folosește un **decodor RTCM 3 care verifică suma de control a fiecărui cadru**. Notează tipul și sosirea cadrelor valide. Adaugă identificatorul stației și epoca de observație dacă există.

| Ce sosește | Ce verifici |
| --- | --- |
| **Coordonate de referință** | `1005` conține coordonatele antenei de referință. `1006` include înălțimea. Așteaptă intervalul prevăzut pentru mesajele mai rare. |
| **Observații de fază** | Mesajele cu semnale multiple (MSM) grupează observațiile pe constelații. `1074` este GPS MSM4, iar `1094` Galileo MSM4. Verifică observații compatibile și regulate pentru semnalele urmărite la ambele capete. |
| **Cadre valide cu epoci repetate** | Ora calculatorului arată sosirea. Epocile din flux arată dacă observațiile înaintează sau dacă puntea livrează date întârziate. |

**Pornește de la setul configurat.** Consultă lista furnizorului și verifică formatele și semnalele acceptate. Compară identificatorii cadrelor de coordonate și observații pentru aceeași referință. După reconectare, notează schimbările și compară-le cu comportamentul așteptat al VRS sau al furnizorului. Vezi anexa 2 din [manualul comenzilor Unicore N4, revizia 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf) și [descrierea interfeței RTCM de la u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf), care distinge cadrele verificate de cele utilizate.

## Pune ieșirea receptorului lângă jurnalul de intrare

**Folosește un singur ceas de colectare.** Marchează când calculatorul vede cadrele și ieșirile. Folosește un colector sau sincronizează jurnalele. Deosebește epoca, sosirea și vârsta diferențială. Compară epoci din aceeași familie pentru cadență. Pentru întârzierea absolută, ține cont de ceasuri și de scările de timp.

Notează **firmware-ul, fluxul, parametrii porturilor și montajul antenei**. Folosește ieșirile existente sau cere-le pe cele lipsă din terminal. Notează setările vechi pentru restabilire.

**Identifică traseul serial.** UPrecise arată mesajele în fereastra fluxului și primește corecțiile prin instrumentul RTCM. Dacă aplicațiile nu partajează portul, folosește o singură aplicație pe port sau un port separat. Păstrează configurația salvată. [Instrucțiunile Unicore pentru UPrecise](https://en.unicore.com/faq/)

1. **Calitatea soluției.** `GPGGA 1` cere GGA la 1 Hz pe portul curent. Comanda începe cu GP, iar exemplul cu `$GNGGA`. Identifică tipul GGA indiferent de prefix. Împarte la virgule și păstrează câmpurile goale. `qual` este a șasea valoare după antet, sau elementul 7 dacă numeri și antetul. `4` înseamnă fix, `5` flotant, iar `1` poziționare autonomă.
2. **Vârsta raportată.** `BESTNAVA 1` cere jurnalul ASCII `BESTNAV` la 1 Hz. După delimitatorul (`;`), câmpul de poziție `diff_age` este a douăsprezecea valoare, imediat după identificator. În manual este elementul 13, cu antetul inclus. Citește primul câmp de vârstă, separat de cel pentru viteză. Zero la poziție înseamnă că nu se folosește nicio corecție diferențială. Vezi secțiunile 7.2.3 și 7.5.22.

**Compară cele trei jurnale pentru fiecare eșantion.** Notează dacă a sosit un cadru valid după eșantionul anterior și păstrează timpii cadrelor. Dacă o observație sosește după eșantion, compar-o cu următorul. Astfel atribui corect golurile scurte.

## Simulează o întrerupere cu antena nemișcată

Echipa are nevoie de o comparație. Așază antena nemișcată la cer liber și folosește o sursă care dă o soluție fixă stabilă. Dacă fluxul rămâne **flotant**, folosește o sursă verificată. Fă testul când nicio lucrare nu depinde de receptor.

1. **Înregistrează referința.** Capturează un interval stabil cu calitatea GGA `4`, observațiile recurente și vârsta obișnuită. Așteaptă intervalul mesajelor de referință.
2. **Întrerupe doar calea corecțiilor.** Oprește fluxul la client sau punte și marchează ultima observație validă. Continuă jurnalizarea cu receptorul pornit și fără mutarea antenei sau bazei. Alege o durată maximă sigură și reia la limită. Dacă valoarea rămâne `4`, notează.
3. **Restabilește același flux actual.** Elimină cadrele vechi din coadă. Marchează prima observație recentă și prima revenire stabilă la `4`, dacă se produce. Repetă același montaj. Soluția poate reveni direct, trece prin flotant, rămâne flotantă ori nu se poate schimba deloc în timpul pauzei.

**Simulare software.** Intrarea conține evenimente sintetice cu tipuri RTCM, fără cadre de pe o legătură reală, intrare UM980 sau captură de teren. Simulatorul înregistrează `1005` și `1074` în secundele 0 și 9, doar `1074` în celelalte secunde active și nimic de la 4 la 8 inclusiv. O observație sosește la 0.4 secunde după epocă.

Modelul trece în **flotant** la 3 secunde și în **poziționare autonomă** la 5. Trei observații consecutive după reluare readuc soluția **fixă**. Setările sunt doar ale simulatorului. Tranzițiile UM980 depind de firmware, configurație și condiții. Secțiunea 4.44 documentează o vârstă maximă RTK configurabilă. Verifică versiunea, notează setarea dacă este disponibilă și păstreaz-o în timpul testului.

| Timp (s) | Evenimente după tipul RTCM | Vârstă (s) | Calitate GGA |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Niciunul | 3.4 | `5` |
| 8 | Niciunul | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

În secunda 6, cadrele lipsă și vârsta în creștere arată **lipsa corecțiilor recente**. În secunda 8, zero arată că modelul nu le mai folosește. În secunda 9, vârsta scade, dar soluția rămâne flotantă. Numai calitatea GGA ar ascunde diferența între întrerupere și recuperare.

## Alege o schimbare și verifică rezultatul

**În cazul fictiv, clientul rămâne conectat.** La intrarea punții, epocile avansează și sumele de control sunt valide. La intrarea UM980 nu sunt observații noi, vârsta crește și GGA rămâne flotant. Echipa găsește puntea reconectată la alt port serial. Selectează portul prevăzut. La receptor, epocile avansează din nou, vârsta raportată revine în intervalul verificat, iar calitatea GGA se menține la `4`. Antena rămâne pe loc.

- **Nu sosesc cadre valide noi.** Compară intrarea și ieșirea punții cu intrarea receptorului. Dacă puntea are date noi, verifică portul, viteza și conectarea. Dacă nu le are, verifică clientul, serverul, punctul de montare sau legătura radio. Pentru VRS verifică dacă ajunge GGA actualizat când se cere.
- **Sosesc cadre, dar vârsta rămâne mare sau e zero fără fix.** Verifică epocile, stația, coordonatele, mesajele și semnalele comune. Încearcă un punct verificat pentru același loc cu aceeași antenă și aceleași setări. Schimbă un factor pe rând.
- **Corecțiile recente sunt folosite, dar soluția rămâne flotantă.** Compară sateliții și semnalele comune. Încearcă la cer liber, departe de suprafețe reflectante. Verifică montarea, cablul, benzile, acoperirea și distanța până la baza fizică. Efectele atmosferice seamănă mai puțin pe distanțe mari. Reflexiile afectează faza și aproape de bază. [Erorile RTK descrise de ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Încheie la reperul cunoscut.** După o schimbare izolată, revino și înregistrează din nou cele trei evidențe. Compară poziția în sistemul proiectului și verifică înălțimea și toleranța. La lucrări importante repetă după inițializare independentă, la un moment potrivit. Fix indică o soluție întreagă. Reperul verifică dacă poziția este potrivită lucrării. Proiectul fictiv admite 3 cm orizontal și 5 cm vertical. După o nouă inițializare, calitatea GGA rămâne din nou la `4`, iar comparația la reper respectă ambele limite. Înregistrează portul, reluarea observațiilor actuale și comparația la reper. [Ghidul NOAA NGS pentru teren cu bază unică GNSS](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Dacă întreruperea pornește din baza proprie, consultă [ghidul stației de bază ESP32 și UM980 (în engleză)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) pentru a verifica ieșirea și conexiunea la server.
