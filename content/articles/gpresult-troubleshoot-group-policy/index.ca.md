---
title: "GPResult: diagnostica per què falta una política de grup de Windows"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Fes servir GPResult per trobar GPO de Windows absents o denegats i identificar quin GPO determina un paràmetre."
genre: ["Administració de Windows", "Active Directory"]
tags: ["GPResult", "Polítiques de grup", "Resolució de problemes"]
cover: "/img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp"
coverAlt: "Engranatges interconnectats sobre un fons fosc."
coverCaption: ""
---

Per què un paràmetre de Windows no s'ha aplicat a l'usuari o a l'ordinador previst? **GPResult** mostra el **conjunt resultant de polítiques (RSoP)** d'un compte o dispositiu concret. Fes servir l'informe HTML per saber si un objecte de política de grup (GPO) és absent, s'ha denegat o s'ha aplicat però una altra política té prioritat per al mateix paràmetre.

- **On executar-lo.** Fes servir el símbol del sistema al dispositiu afectat, amb Windows 11 o Windows Server, unit a un domini de l'Active Directory.
- **Què et cal.** Identifica el GPO i el paràmetre esperats. Per a la política d'usuari, fes servir la sessió de l'usuari afectat. Per a la política d'ordinador, obre un símbol del sistema amb privilegis elevats.
- **Temps i dificultat.** Dedica uns 5–10 minuts a obtenir i llegir el primer informe. La lectura no requereix cap canvi a les polítiques del domini.

## Genera l'informe a l'ordinador afectat

Executa la primera ordre a la sessió de l'usuari afectat per consultar la política d'usuari. Per consultar la política d'ordinador, executa la segona ordre en un símbol del sistema amb privilegis elevats al mateix dispositiu.

```bat
gpresult /scope user /h "%TEMP%\gp-user.html"
gpresult /scope computer /h "%TEMP%\gp-computer.html"
```

Obre el fitxer des de la carpeta temporal del compte que ha executat l'ordre. Si ja existeix, tria un altre nom de fitxer per conservar l'informe anterior. Comprova l'usuari o l'ordinador que hi consta i l'hora de processament abans de comparar els resultats. Per obtenir un resum de text, fes servir `gpresult /scope user /r` o `gpresult /scope computer /r` en el mateix àmbit. La [referència de l'ordre GPResult](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) enumera les opcions de l'informe i els detalls de cada plataforma.

Al Windows ARM64, substitueix `gpresult` per `"%SystemRoot%\SysWOW64\gpresult.exe"` amb els mateixos arguments. Si [Windows Server Core](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/agpm-gpresult-not-working) rebutja `/h`, fes servir el resum `/r` i les comprovacions del registre d’esdeveniments indicades més avall.

## Interpreta el resultat i tria què comprovar

| Què mostra l'informe | Què cal comprovar |
| --- | --- |
| El GPO apareix entre les polítiques denegades o filtrades | Llegeix-ne el motiu. Comprova el filtre de seguretat, el filtre WMI o si la secció corresponent del GPO està desactivada. |
| El GPO no apareix en cap de les dues llistes | Comprova la unitat organitzativa (OU) del compte, els enllaços habilitats, l'herència i els esdeveniments de processament de polítiques de grup. |
| El GPO s'ha aplicat, però el paràmetre és diferent | Localitza el paràmetre a l'informe i comprova quin GPO l'ha establert. Compara l'ordre de prioritat a la Consola de gestió de polítiques de grup (GPMC). |

**Exemple.** L'Ana inicia sessió a `PC-01` i espera que `Pilot-User` tregui Executa del menú Inici. L'informe d'usuari indica que el filtre de seguretat ha denegat `Pilot-User`. Comprova si el compte pertany al grup pilot previst i revisa a la GPMC els permisos **Lectura** i **Aplica la política de grup** del GPO. Després d'una correcció autoritzada, tanca la sessió, torna a iniciar-la i genera un informe nou. Comprova que el GPO s'aplica i estableix el paràmetre esperat. L'exemple il·lustra què hauries de veure a l'informe.

Per a la política d’usuari, comprova també que el [compte de l’ordinador afectat tingui permís de lectura](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/cannot-apply-user-gpo-when-computer-objects-dont-have-read-permissions) per recuperar el GPO.

## Si GPResult no explica el problema

A l'ordinador afectat, obre el registre **Operatiu** de polítiques de grup al Visualitzador d'esdeveniments. Fes servir l'**ActivityID** per associar els esdeveniments amb el processament fallit més recent. Segueix la [guia de Microsoft per resoldre problemes de polítiques de grup](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) per rastrejar aquests esdeveniments. Mantén els informes dins de la teva organització. Poden contenir noms de comptes, noms de dispositius i paràmetres de política.

Si l'informe apunta a un compte o a un enllaç incorrectes, consulta [com s'apliquen els GPO de Windows a usuaris i ordinadors](/articles/what-are-gpos-group-policy-objects/) abans de canviar-ne l'àmbit.
