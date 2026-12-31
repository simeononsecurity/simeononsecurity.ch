---
title: "NIST SP 800-88 Rev. 2: ghid de sanitizare a mediilor de stocare"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Alege Clear, Purge sau Destroy pentru HDD-uri, SSD-uri și memorii flash detașabile. Verifică și documentează rezultatul."
tags: ["Sanitizarea mediilor", "NIST SP 800-88", "Discuri dure", "SSD-uri", "Memorii USB", "Discuri optice", "Securitatea datelor"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "O persoană ține o memorie USB lângă un tocător"
coverCaption: ""
---

După o ștergere obișnuită sau o formatare rapidă, fișierele sensibile pot rămâne recuperabile pe unele HDD-uri, SSD-uri și memorii USB scoase din uz. Cum sanitizezi dispozitivul înainte de reutilizare sau eliminare? Alege **Clear, Purge sau Destroy** în funcție de tehnologia de stocare, sensibilitatea datelor, destinație și politica organizației. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) a înlocuit revizia 1 în septembrie 2025.

{{< section-alias "de-ce-să-sanitizezi-mediile-detașabile" "tipuri-de-distrugere-din-nist-800-88-revision-1" "distrugere-fizică" "clear" "purge" >}}

## Curățare, purjare și distrugere

- **Curățare (Clear).** Aplică tehnici logice în toate locațiile de stocare adresabile de utilizator. Scopul este protecția împotriva recuperării simple și neinvazive prin interfața disponibilă utilizatorului.
- **Purjare (Purge).** Face recuperarea nefezabilă cu tehnici de laborator de ultimă generație și păstrează posibilitatea reutilizării suportului. Preferă purjarea când este posibil. În funcție de dispozitiv, o tehnică aprobată poate folosi o comandă dedicată de suprascriere, ștergerea blocurilor sau ștergerea criptografică. Suprascrierea repetată de la calculatorul gazdă nu transformă curățarea în purjare.
- **Distrugere (Destroy).** Face recuperarea nefezabilă cu tehnici de laborator de ultimă generație și împiedică reutilizarea pentru stocare. Folosește echipamente aprobate și un proces adecvat suportului.

Rev. 2 stabilește cadrul de alegere și evaluare. Pentru tehnici specifice dispozitivului, consultă [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) sau un alt standard acceptat de organizație. Verifică modelul exact și interfața în raport cu procedura aprobată.

## Alege tehnica în funcție de suport

- **Disc dur magnetic (HDD).** Dacă politica acceptă curățarea, aplică o suprascriere aprobată tuturor locațiilor adresabile de utilizator. Pentru purjare, folosește o tehnică nativă aprobată care acoperă în mod documentat zonele inaccesibile scrierilor obișnuite, de exemplu sectoarele realocate. Demagnetizarea aprobată este o opțiune pentru discuri compatibile, dacă reutilizarea nu este necesară.
- **SSD.** Uniformizarea uzurii, capacitatea de rezervă și blocurile realocate limitează scrierile de la calculatorul gazdă. Pentru purjare, folosește o tehnică aprobată pe care dispozitivul o acceptă, cum ar fi ștergerea blocurilor sau ștergerea criptografică în condițiile necesare. Demagnetizarea nu are efect asupra SSD-urilor.
- **Memorie USB sau card de memorie.** Dacă politica acceptă curățarea, folosește o tehnică aprobată care acoperă tot spațiul adresabil de utilizator. Verifică dacă dispozitivul și conexiunea oferă acces la o tehnică de purjare aprobată. Dacă purjarea este obligatorie și nicio tehnică aprobată nu este în același timp disponibilă și verificabilă, folosește un proces aprobat de distrugere.
- **Disc optic.** Dacă nicio tehnică logică aprobată nu asigură protecția necesară, de exemplu pe un CD, DVD sau Blu-ray inscriptibil o singură dată, folosește un proces aprobat de distrugere a mediilor optice.

Folosește **ștergerea criptografică** doar dacă o criptare adecvată a protejat toate datele vizate de la început sau de la ultima sanitizare eficientă și procedura sanitizează toate copiile relevante ale cheilor, inclusiv copiile de siguranță recuperabile și cele păstrate în custodie. Confirmă că implementarea oferă garanțiile necesare și identifică cheile acoperite. Consultă [Rev. 2, secțiunea 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "concluzie" >}}

## Verifică, validează și documentează

1. **Verifică execuția.** Controlează starea de finalizare, erorile, anomaliile și starea dispozitivului. În caz de distrugere, inspectează resturile și confirmă echipamentul folosit.
2. **Validează rezultatul.** Decide dacă tehnica și dovezile îndeplinesc cerințele de protecție. Dacă validarea eșuează, păstrează dispozitivul sub custodie controlată și folosește o altă tehnică aprobată sau o metodă mai strictă.
3. **Înregistrează destinația.** Notează identificatorul dispozitivului, tipul suportului, metoda, tehnica, operatorul, data, dovezile verificării, decizia de validare și destinația. Consultă [Rev. 2, secțiunile 4.5–4.6 și anexa C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

De exemplu, un SSD cu date sensibile urmează să părăsească organizația. Dacă politica cere purjare și modelul acceptă o tehnică aprobată de ștergere a blocurilor, notează rezultatul comenzii și validează acoperirea înainte de predare. Dacă SSD-ul raportează o eroare și nu mai există nicio tehnică de purjare aprobată, păstrează-l în custodie până la distrugerea aprobată și înregistrează destinația finală.

Dacă un instrument oferă un profil vechi de suprascriere, verifică acoperirea efectivă și aprobarea înainte de a alege metoda. Consultă [istoricul profilurilor de suprascriere DoD 5220.22-M](/articles/dod-5220.22-m-data-sanitization-summarized/).
