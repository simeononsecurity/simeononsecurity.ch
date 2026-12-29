---
title: "No s'aplica la directiva de grup? Diagnostica el problema amb GPResult"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Amb GPResult, detecta vincles GPO absents, denegacions de seguretat i paràmetres que un altre GPO substitueix."
genre: ["Administració de Windows", "Resolució de problemes de sistemes"]
tags: ["Directiva de grup", "GPResult", "Active Directory", "Precedència dels GPO"]
cover: "/img/cover/group-policy-gpresult-diagnostics.webp"
coverAlt: "Il·lustració d'una lupa sobre diversos fulls d'informe superposats al costat d'una estació de treball"
coverCaption: ""
---

Configures una directiva d'ordinador a Active Directory, però l'estació de treball continua fent servir el paràmetre anterior. Per què no s'aplica la directiva de grup? Executa GPResult a l'ordinador afectat i comprova tres coses per ordre. **El GPO és dins de l'àmbit d'aplicació? L'ordinador ha superat el filtratge de seguretat? Quin GPO ha prevalgut per a aquest paràmetre?**

Al final de l'exercici tindràs sis informes HTML i un registre de diagnòstic que relaciona cada canvi amb el resultat. Per repassar els vincles i l'herència, llegeix la [guia sobre els objectes de directiva de grup](/articles/what-are-gpos-group-policy-objects/).

<!--more-->

## Prepara una unitat organitzativa de prova i desa els informes

Fes servir un domini d'Active Directory fora de producció, una unitat organitzativa (OU) anomenada `GPResult-Lab` i una estació de treball amb Windows 11 Pro o Enterprise x64 anomenada `LAB-PC01` i unida al domini. Col·loca el **compte de l'ordinador** directament a l'OU de prova. Fes servir un compte autoritzat a gestionar els GPO del laboratori i els seus vincles. Assegura't de tenir accés d'administrador local al client.

A la consola d'administració de directives de grup (GPMC), crea dos GPO sense vincular amb els noms `LAB-GP-Target` i `LAB-GP-Override`. En cadascun, edita **Configuració de l'ordinador > Directives > Plantilles administratives > Sistema > Mostra missatges d'estat molt detallats**. Defineix el GPO objectiu com a **Habilitat** i el GPO de substitució com a **Inhabilitat**. Deixa habilitada la configuració de l'ordinador en tots dos, mantén el filtratge de seguretat predeterminat i no hi afegeixis cap filtre WMI. Abans de començar, comprova l'herència de la directiva de grup a l'OU de prova per identificar GPO que competeixin entre si. Microsoft documenta el [paràmetre dels missatges d'estat detallats](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-admx-logon#verbosestatus).

Executa les ordres següents a `LAB-PC01` en un **Símbol del sistema** amb privilegis elevats. Fes servir una carpeta local nova per a cada execució. Abans de desar un informe, espera que el sistema acabi de processar correctament la directiva d'ordinador. Executa les ordres d’una en una. Atura’t si falla la preparació de la carpeta o l’actualització de la directiva.

```cmd
set "GPRESULT_RUN=%USERPROFILE%\GPResult-Lab-%RANDOM%-%RANDOM%"
mkdir "%GPRESULT_RUN%" && cd /d "%GPRESULT_RUN%"
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-before.html
```

Obre l'HTML i comprova el nom de l'ordinador, l'hora de l'últim processament de la directiva i el controlador de domini. Als resultats de l'ordinador, cerca el nom del GPO i, a continuació, cerca el paràmetre de la directiva i el **GPO guanyador**. GPResult llegeix l'últim conjunt resultant de directives (RSoP) processat. GPUpdate sol·licita un cicle de processament nou. Consulta la documentació de Microsoft sobre les ordres [GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) i [GPUpdate](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpupdate).

## Compara tres parells d'informes d'abans i després dels canvis

Aquests **fragments d'informe il·lustratius** mostren els resultats esperats. Genera els teus fitxers HTML al Windows i copia al registre de diagnòstic els missatges exactes dels teus informes.

### 1. El GPO queda fora de l'àmbit d'aplicació

Sense cap dels dos GPO vinculats, `01-scope-before.html` hauria d'ometre `LAB-GP-Target` tant de la llista de GPO aplicats com de la de GPO denegats. A la GPMC, confirma que no hi ha cap vincle al GPO objectiu a `GPResult-Lab`, a cap contenidor superior aplicable ni a cap lloc aplicable. Vincula el GPO objectiu a l'OU de prova. Deixa el GPO de substitució sense vincular.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 01-scope-after.html
```

| Informe | Fragment esperat |
|--------|------------------|
| **Abans** | No apareix `LAB-GP-Target` |
| **Després** | S'ha aplicat `LAB-GP-Target`. El GPO objectiu preval amb el valor **Habilitat**. |

### 2. El filtratge de seguretat denega l'aplicació del GPO

Mantén vinculat el GPO objectiu. Als permisos de **Delegació > Opcions avançades**, mantén el permís de **Lectura** per als **Usuaris autenticats** i desmarca **Permet** al permís **Aplica la directiva de grup**. Deixa la casella Denega desmarcada i comprova que l'ordinador de prova no rep el permís d'aplicació per cap altra via. Actualitza la directiva i desa l'informe anterior al canvi.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-before.html
```

A **Àmbit > Filtratge de seguretat** del GPO objectiu, afegeix `LAB-PC01` com a objecte d'ordinador. Comprova que l'ordinador ara té els permisos **Lectura** i **Aplica la directiva de grup**. Actualitza la directiva i desa l'informe posterior al canvi. Si l’ordinador no apareix, selecciona **Tipus d’objecte > Ordinadors** al selector.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 02-security-after.html
```

| Informe | Fragment esperat |
|--------|------------------|
| **Abans** | `LAB-GP-Target` apareix com a denegat pel filtratge de seguretat. |
| **Després** | S'ha aplicat `LAB-GP-Target`. El GPO objectiu preval amb el valor **Habilitat**. |

### 3. Un altre GPO preval per al paràmetre

Mantén els permisos operatius del GPO objectiu. Vincula `LAB-GP-Override` a la mateixa OU i situa'l a la **posició 1 de l'ordre dels vincles**. Dins d'una OU, el vincle amb el número més baix sol tenir precedència. Consulta les [regles de processament de directives de grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) de Microsoft.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-before.html
```

A la pestanya **Objectes de directiva de grup vinculats** de l'OU, mou `LAB-GP-Target` a la posició 1 de l'ordre dels vincles. Deixa tots dos vincles habilitats. Actualitza la directiva i desa l'informe posterior al canvi.

```cmd
gpupdate /target:computer /force
gpresult /scope computer /h 03-precedence-after.html
```

| Informe | Fragment esperat |
|--------|------------------|
| **Abans** | S'han aplicat tots dos GPO. El GPO de substitució preval amb el valor **Inhabilitat**. |
| **Després** | S'han aplicat tots dos GPO. El GPO objectiu preval amb el valor **Habilitat**. |

## Desa el registre de diagnòstic i restaura el laboratori

Fes servir l'exemple emplenat com a plantilla. Adjunta cada parell d'informes al tiquet o al repositori de proves autoritzat. Inclou-hi **l'hora de processament i el controlador de domini de cada informe**. Restringeix l'accés als fitxers HTML perquè identifiquen ordinadors, comptes, grups i paràmetres de directiva.

| Camp del registre | Exemple del laboratori |
|--------------|-------------|
| **Objectiu** | `LAB-PC01`, àmbit d'ordinador, OU `GPResult-Lab` |
| **Paràmetre esperat** | Mostra missatges d'estat molt detallats, **Habilitat** |
| **Àmbit** | `01-scope-before.html` / `01-scope-after.html`. S'ha afegit el vincle a l'OU. El GPO objectiu ha aparegut a l'informe i s'ha aplicat. |
| **Seguretat** | `02-security-before.html` / `02-security-after.html`. S'han concedit els permisos de lectura i aplicació de la directiva de grup a l'ordinador de prova. La denegació ha desaparegut. |
| **Precedència** | `03-precedence-before.html` / `03-precedence-after.html`. S'ha mogut el vincle del GPO objectiu a la posició 1. El GPO objectiu ha passat a prevaldre sobre el de substitució. |

Copia aquests camps a la incidència per a cada fitxer HTML.

```text
Fitxer de l’informe:
Hora de captura i zona horària:
Hora de l’últim processament de la directiva d’ordinador:
Controlador de domini:
Estat del GPO o motiu de denegació:
GPO guanyador i valor de la configuració:
```

Si l'informe continua mostrant dades antigues o l'actualització falla, obre **Visualitzador d'esdeveniments > Registres d'aplicacions i serveis > Microsoft > Windows > GroupPolicy > Operatiu**. Identifica el cicle fallit mitjançant el seu **ActivityID** i comprova l'error registrat i quin controlador de domini ha processat la directiva. Després d'un canvi, comprova que el client rep el nou estat del GPO i del vincle a través de la replicació del domini abans de fer cap altre canvi. Si el problema afecta la directiva d'usuari, recull els resultats de l'usuari afectat a la seva sessió amb `gpresult /scope user /h user.html`. La [guia de resolució de problemes de directives de grup](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) de Microsoft explica com correlacionar els esdeveniments.

En acabar, elimina només els dos vincles del laboratori, actualitza la directiva d'ordinador i desa un informe de neteja. Comprova que no hi apareix cap dels dos GPO del laboratori i compara el paràmetre amb el valor de referència inicial. Conserva els informes d'abans i després per a cada decisió perquè el proper administrador vegi què ha canviat i per què.
