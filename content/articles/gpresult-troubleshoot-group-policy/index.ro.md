---
title: "GPResult: Diagnosticarea unei politici de grup Windows care lipsește"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Găsește cu GPResult GPO-urile absente sau respinse și identifică GPO-ul care stabilește setarea aplicată."
genre: ["Administrare Windows", "Active Directory"]
tags: ["GPResult", "Politică de grup", "Depanare"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Roți dințate angrenate pe un fundal întunecat."
coverCaption: ""
---

De ce nu s-a aplicat o setare Windows utilizatorului sau calculatorului vizat? **GPResult** afișează **setul de politici rezultat (RSoP)** pentru un anumit cont sau dispozitiv. Raportul HTML arată dacă un obiect de politică de grup (GPO) lipsește, a fost respins sau s-a aplicat, dar alt GPO are prioritate pentru setarea respectivă.

- **Unde rulezi comanda.** Folosește Linia de comandă pe dispozitivul afectat cu Windows 11 sau Windows Server, înscris într-un domeniu Active Directory.
- **De ce ai nevoie.** Identifică GPO-ul și setarea pe care te aștepți să le vezi. Folosește sesiunea utilizatorului afectat pentru politica de utilizator și o linie de comandă cu privilegii ridicate pentru politica de calculator.
- **Timp și dificultate.** Rezervă aproximativ 5 până la 10 minute pentru a genera și a citi primul raport. Citirea raportului nu necesită modificări ale politicii de domeniu.

## Generează raportul pe calculatorul afectat

În sesiunea utilizatorului afectat, rulează prima comandă pentru politica de utilizator. Pentru politica de calculator, rulează a doua comandă din Linia de comandă cu privilegii ridicate, pe același dispozitiv.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Deschide fișierul din folderul temporar al contului care a rulat comanda. Dacă fișierul există deja, alege un nume nou pentru a păstra raportul anterior. Înainte de a compara rezultatele, verifică utilizatorul sau calculatorul indicat și momentul procesării politicilor. Pentru un rezumat text, folosește `gpresult /scope user /r` sau `gpresult /scope computer /r` pentru același tip de politică. [Documentația comenzii GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) prezintă opțiunile de raportare și detaliile specifice platformei.

Pe Windows ARM64, folosește `"%SystemRoot%\SysWOW64\gpresult.exe"` în loc de `gpresult`, cu aceleași argumente. Dacă [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) respinge `/h`, folosește rezumatul `/r` și verifică jurnalul de evenimente conform instrucțiunilor de mai jos.

## Citește rezultatul și alege ce verifici

| Ce arată raportul | Ce verifici în continuare |
| --- | --- |
| GPO-ul apare la politicile respinse sau excluse prin filtrare | Citește motivul. Verifică filtrul de securitate, filtrul WMI sau dacă secțiunea GPO relevantă este dezactivată. |
| GPO-ul nu apare în niciuna dintre liste | Verifică unitatea organizațională a contului, legăturile activate, moștenirea și evenimentele de procesare a politicii de grup. |
| GPO-ul s-a aplicat, dar setarea diferă | Găsește setarea în raport și verifică ce GPO a stabilit-o. Compară prioritățile în Consola de gestionare a politicii de grup (GPMC). |

**Exemplu.** Ana se autentifică pe `PC-01` și se așteaptă ca `Pilot-User` să elimine comanda Executare din meniul Start. Raportul ei de utilizator arată că filtrarea de securitate a respins `Pilot-User`. În GPMC, verifică apartenența la grupul pilot vizat și permisiunile GPO **Citire** și **Aplicare politică de grup**. După o corecție autorizată, deconectează-te, autentifică-te din nou și generează un raport nou. Verifică dacă GPO-ul se aplică și stabilește setarea așteptată. Acest exemplu arată ce rezultate să cauți în raport.

Pentru politicile de utilizator, verifică și dacă [contul calculatorului afectat are permisiunea de citire](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) necesară pentru a prelua GPO-ul.

## Dacă GPResult nu explică problema

Pe calculatorul afectat, deschide în Vizualizator evenimente jurnalul **Operațional** al politicii de grup. Folosește identificatorul **ActivityID** pentru a asocia evenimentele cu ultima procesare eșuată. Urmează [instrucțiunile Microsoft pentru depanarea politicii de grup](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) pentru a urmări evenimentele. Păstrează rapoartele în cadrul organizației. Acestea pot conține nume de conturi, nume de dispozitive și setări de politică.

Dacă raportul indică un cont greșit sau o legătură greșită, consultă [modul în care Windows aplică GPO-urile utilizatorilor și calculatoarelor](/articles/what-are-gpos-group-policy-objects/) înainte de a schimba aria de aplicare.
