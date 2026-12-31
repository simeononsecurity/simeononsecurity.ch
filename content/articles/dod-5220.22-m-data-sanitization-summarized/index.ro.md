---
title: "Suprascrierea DoD 5220.22-M și metodele actuale de sanitizare a suporturilor"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Ce însemna suprascrierea DoD 5220.22-M și cum să alegi și să verifici o metodă actuală de sanitizare a suporturilor."
tags: ["DoD 5220.22-M", "Sanitizarea suporturilor", "NISPOM", "NIST SP 800-88", "Suprascrierea datelor", "Securitatea datelor"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Un hard disk cu un simbol pentru ștergerea în siguranță a datelor"
coverCaption: ""
---

Instrumentul de ștergere a discurilor oferă un profil **DoD 5220.22-M**. Este potrivit înainte de a elibera o unitate scoasă din uz? Denumirea indică un profil istoric de suprascriere. Alege tehnica în funcție de dispozitiv, sensibilitatea datelor, destinație și regulile aplicabile suportului. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) descrie cadrul actual pentru sanitizarea suporturilor.

{{< section-alias "ce-este-specificația-dod-522022-m" "de-ce-este-importantă-specificația-dod-522022-m" >}}

## Ce însemna denumirea istorică

DoD 5220.22-M era **manualul de operare al programului național de securitate industrială al Statelor Unite (NISPOM)**. Un tabel mai vechi de ștergere și sanitizare prevedea o secvență de suprascriere pentru discurile magnetice eligibile. Secvența scria un caracter, complementul acestuia și un caracter aleatoriu, apoi verifica rezultatul. Tabelul interzicea această metodă pentru suporturile cu informații încadrate la nivelul american Top Secret. Consultă [tabelul istoric NISPOM, metoda d](https://allegrosupport.com/products/d522022m.pdf).

Departamentul Apărării al Statelor Unite a eliminat specificațiile de suprascriere din manual în 2006. [Norma NISPOM, 32 CFR partea 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) reglementează în prezent protecția informațiilor clasificate în programul național de securitate industrială. Pentru suporturile clasificate vizate de normă, respectă cerințele contractuale aplicabile și îndrumările autorității de securitate competente. Consultă secțiunile 117.15(g) și 117.18 și [NIST Rev. 2, secțiunea 3.1.1, nota de subsol 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "implementarea-specificației-dod-522022-m" "cum-este-folosită-specificația-dod-522022-m" "exemple-de-software-de-sanitizare-a-datelor-conform-dod-522022-m" >}}

## Alege o metodă și un instrument actuale

- **Hard disk magnetic (HDD).** Suprascrierea aprobată a întregului spațiu adresabil de utilizator corespunde metodei Clear (ștergere) dacă politica permite acest nivel. Dacă politica cere Purge (purjare), alege o tehnică aprobată care acoperă zonele necesare ale dispozitivului.
- **SSD, memorie flash USB sau card de memorie.** Trecerile obișnuite de suprascriere nu ajung în zonele de stocare pe care sistemul gazdă nu le poate adresa. Dacă se cere Purge, folosește o tehnică aprobată pe care dispozitivul o acceptă. Dacă nicio tehnică Purge aprobată nu este în același timp disponibilă și verificabilă, folosește o tehnică de distrugere aprobată.
- **Dovezi produse de instrument.** Verifică modelul exact și interfața, zonele acoperite, erorile raportate și înregistrările generate. Un profil de la producător sau numărul de treceri nu demonstrează singur conformitatea ori eficiența sanitizării.

[Ghidul NIST Rev. 2 privind sanitizarea suporturilor](/articles/nist-800-88-ways-of-sanitizing-removable-media/) explică alegerea între Clear (ștergere), Purge (purjare) și Destroy (distrugere), cerințele prealabile pentru ștergerea criptografică și standardele pentru dispozitive la care trimite revizia 2.

{{< section-alias "conformitatea-cu-specificația-dod-522022-m" "concluzie" >}}

## Verifică rezultatul înainte de eliberarea suportului

Verifică starea de finalizare și erorile sau, în cazul distrugerii, inspectează resturile. Validează rezultatul în funcție de politica aplicabilă și datele vizate. Înregistrează dispozitivul, metoda, tehnica și instrumentul, operatorul, data, dovezile de verificare, decizia de validare și destinația suportului. Ține în custodie controlată dispozitivele pentru care sanitizarea a eșuat, în timp ce alegi altă tehnică aprobată sau trimiți cazul la nivelul de decizie superior. Consultă [NIST Rev. 2, secțiunile 4.5–4.6 și anexa C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

De exemplu, dacă politica impune Purge înainte ca o memorie flash USB să iasă din organizație, un raport care confirmă trei treceri obișnuite de scriere de la sistemul gazdă nu îndeplinește cerința. Dacă nu ai o tehnică Purge aprobată pentru dispozitiv, documentează respingerea și aplică o distrugere aprobată înainte de scoaterea din custodie.
