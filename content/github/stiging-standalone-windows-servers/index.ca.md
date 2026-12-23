---
title: "Automatització del compliment STIG de Windows Server amb scripts STIG"
date: 2020-09-09
lastmod: 2026-12-23
description: "Automatització STIG històrica per a Windows Server 2012 R2, 2016 i 2019 i criteris per avaluar les bases actuals."
---

## Abast històric

El [script STIG per a servidors Windows independents](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) és una referència històrica per automatitzar la configuració de seguretat en servidors antics. El README enumera aquestes bases del sistema operatiu:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

Són revisions històriques, no bases actuals ni proves de compatibilitat amb Windows Server 2022 o 2025. No utilitzeu l'automatització separada per a clients Windows 10/11 en un servidor.

## Avalueu els requisits actuals

Les guies d'implementació tècnica de seguretat (STIG) descriuen requisits de configuració per a productes i versions concrets. L'automatització redueix la feina repetitiva, però completar un script no demostra el compliment. Reviseu els paràmetres aplicables als rols del servidor, el maquinari, les aplicacions instal·lades i la política de seguretat.

- Consulteu el [catàleg STIG del DoD](https://www.cyber.mil/stigs) per trobar els requisits i la revisió vigents.
- Comproveu l'edició del sistema operatiu i l'estat de les actualitzacions de seguretat segons la [política de cicle de vida de Microsoft](https://learn.microsoft.com/en-us/lifecycle/).
- Compareu els paràmetres amb el [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Una base de Microsoft no substitueix la STIG aplicable.

## Abans d'aplicar canvis de configuració

1. Reviseu el codi específic del servidor i cada canvi de política. No executeu directament un script descarregat.
2. Feu còpies de seguretat de les polítiques i les dades existents i establiu un pla de recuperació.
3. Feu proves en un entorn aïllat equivalent al servidor de destinació abans del desplegament en producció.
4. Després del desplegament aprovat, verifiqueu el funcionament dels serveis i cada comprovació STIG. Documenteu per separat les excepcions i les comprovacions manuals.

El script històric no és una guia d'instal·lació verificada per a versions modernes de Windows Server i no garanteix el compliment.
