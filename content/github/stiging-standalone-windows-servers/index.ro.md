---
title: "Automatizarea conformității Windows Server STIG cu scripturi STIG"
date: 2020-09-09
lastmod: 2026-12-23
description: "Automatizare STIG istorică pentru Windows Server 2012 R2, 2016 și 2019 și evaluarea configurațiilor de referință actuale."
---

## Domeniul istoric

[Scriptul STIG pentru servere Windows independente](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) este o referință istorică pentru automatizarea setărilor de securitate ale serverelor independente mai vechi. Fișierul README enumeră următoarele configurații de referință pentru sistemul de operare:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

Acestea sunt revizii istorice, nu configurații de referință actuale sau dovezi de compatibilitate cu Windows Server 2022 ori 2025. Nu utilizați pe server automatizarea separată pentru clienții Windows 10/11.

## Evaluați cerințele actuale

Ghidurile tehnice de implementare a securității (STIG) descriu cerințe de configurare pentru produse și versiuni specifice. Automatizarea reduce activitățile repetitive, dar finalizarea executării unui script nu dovedește conformitatea. Examinați setările aplicabile rolurilor serverului, componentelor hardware, aplicațiilor instalate și politicii de securitate.

- Consultați [catalogul STIG al DoD](https://www.cyber.mil/stigs) pentru cerințele și reviziile actuale aplicabile.
- Verificați ediția sistemului de operare și starea actualizărilor de securitate în conformitate cu [politica Microsoft privind ciclul de viață](https://learn.microsoft.com/en-us/lifecycle/).
- Comparați setările cu [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). O configurație de referință Microsoft nu înlocuiește STIG-ul aplicabil.

## Înainte de modificarea configurației

1. Examinați codul sursă specific serverului și fiecare modificare a politicilor. Nu executați direct un script descărcat.
2. Faceți copii de rezervă ale politicilor și datelor existente și stabiliți un plan de recuperare.
3. Testați într-un mediu izolat echivalent cu serverul țintă înainte de implementarea în producție.
4. După implementarea aprobată, verificați funcționarea serviciilor și fiecare control STIG. Documentați separat excepțiile și verificările manuale.

Scriptul istoric nu este un ghid de instalare verificat pentru versiunile moderne de Windows Server și nu garantează conformitatea.
