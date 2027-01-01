---
title: "Com descarregar un ISO net de Windows i instal·lar des de zero"
date: 2023-02-20
toc: true
draft: false
description: Aprèn a descarregar un fitxer ISO net de Windows i instal·lar Windows des de zero amb aquesta guia pas a pas.
tags:
- Windows 10
- Windows 11
- Fitxer ISO
- Instal·lació neta
- Eina de creació de mitjans
- USB d'arrencada
- Mitjà d'instal·lació
- BIOS
- Firmware UEFI
- Instal·lació personalitzada
- Clau de producte
- Sistema de 64 bits
- Sistema de 32 bits
- Rufus
- ImgBurn
- CDBurnerXP
- HashCalc
- Utilitat de comprovació de sumes MD5 i SHA
- Tipus de sistema
cover: /img/cover/A_cartoon_image_of_a_person_holding_a_USB_stick.webp
coverAlt: Una imatge de dibuixos animats d'una persona que sosté una memòria USB amb un logotip de Windows i una marca de verificació, davant d'una pantalla d'ordinador amb un logotip de Windows.
coverCaption: ''
lastmod: 2027-01-01
---

**Com descarregar un ISO net de Windows 10 o 11 i instal·lar Windows des de zero**

Si planeges instal·lar Windows en un ordinador nou o vols fer una instal·lació neta per eliminar qualsevol problema que estiguis experimentant, descarregar un fitxer ISO net de Windows és un primer pas essencial. En aquest article, cobrirem els passos per descarregar un ISO net de Windows 10 o 11 i t'orientarem durant el procés d'instal·lació.

## Part 1: Descarregar un fitxer ISO net de Windows

### Pas 1: Comprova el tipus de sistema

El primer pas per descarregar un ISO net de Windows és comprovar el tipus de sistema. Necessites saber si tens un sistema de 32 bits o de 64 bits, ja que això determinarà quin fitxer ISO descarregar.

Per comprovar el tipus de sistema a Windows 10, segueix aquests passos:

1. Obre el menú Inici i fes clic a "Configuració."
2. Fes clic a "Sistema."
3. Fes clic a "Quant a."
4. A sota de "Especificacions del dispositiu", comprova l'entrada "Tipus de sistema".

Si tens un sistema de 32 bits, hauràs de descarregar la versió de Windows de 32 bits. Si tens un sistema de 64 bits, pots descarregar la versió de 32 bits o de 64 bits, però recomanem la versió de 64 bits per a un millor rendiment.

### Pas 2: Descarrega l'Eina de creació de mitjans

Per descarregar un ISO net de Windows, utilitzarem l'Eina de creació de mitjans de Microsoft. La pots descarregar directament des del lloc web de Microsoft seguint aquests passos:

1. Ves a la [pàgina de descàrrega de Windows 10 de Microsoft](https://www.microsoft.com/en-us/software-download/windows10).
2. Desplaça't fins a la secció "Crear mitjà d'instal·lació de Windows 10" i fes clic a "Descarrega l'eina ara."
3. Desa el fitxer al teu ordinador.

Si vols descarregar Windows 11, el procés és similar. Pots descarregar l'Eina de creació de mitjans des de la [pàgina de descàrrega de Windows 11 de Microsoft](https://www.microsoft.com/en-us/software-download/windows11) i seguir els mateixos passos.

### Pas 3: Executa l'Eina de creació de mitjans

Un cop hagis descarregat l'Eina de creació de mitjans, executa-la al teu ordinador. Se't preguntarà si vols actualitzar el teu PC actual o crear un mitjà d'instal·lació. Tria l'opció "Crear mitjà d'instal·lació" i fes clic a "Següent."

### Pas 4: Tria l'idioma, l'edició i l'arquitectura

El següent pas és triar l'idioma, l'edició i l'arquitectura. Pots deixar l'opció d'idioma configurada al teu idioma actual o triar un altre idioma si ho prefereixes.

Per a l'edició, tria la versió de Windows que vols instal·lar. Se't donarà l'opció entre Windows 10 Home i Windows 10 Pro, o Windows 11 Home i Windows 11 Pro.

Per a l'arquitectura, selecciona el tipus de sistema que vas determinar al Pas 1. Si tens un sistema de 64 bits, recomanem seleccionar la versió de 64 bits per a un millor rendiment.

### Pas 5: Tria el tipus de mitjà

El següent pas és triar el tipus de mitjà. Pots crear una unitat USB d'arrencada o descarregar un fitxer ISO.

Si tries crear una unitat USB d'arrencada, necessitaràs una unitat USB amb almenys 8 GB d'espai. L'Eina de creació de mitjans formatarà automàticament la unitat i copiarà els fitxers necessaris.

Si tries descarregar un fitxer ISO, l'Eina de creació de mitjans descarregarà el fitxer i el desarà al teu ordinador. Després podràs utilitzar una eina de tercers per crear una unitat USB d'arrencada o gravar l'ISO en un DVD.

### Pas 6: Descarrega el fitxer ISO

Si vas triar descarregar un fitxer ISO, l'Eina de creació de mitjans començarà a descarregar-lo. Això pot trigar una estona, depenent de la velocitat de la teva connexió a internet.

Un cop finalitzada la descàrrega, l'eina verificarà el fitxer per assegurar-se que és un ISO net.

### Pas 7: Verifica el fitxer ISO

Verificar el fitxer ISO és un pas essencial per assegurar que el fitxer que has descarregat és net i no ha estat modificat. Per verificar el fitxer, pots utilitzar una eina com [HashCalc](https://www.slavasoft.com/hashcalc/) o [Utilitat de comprovació de sumes MD5 i SHA](https://raylin.wordpress.com/downloads/md5-sha-1-checksum-utility/).

Un cop hagis descarregat i instal·lat l'eina de verificació, obre-la i selecciona el fitxer ISO que vas descarregar. L'eina calcularà el valor hash del fitxer i el compararà amb el valor hash proporcionat per Microsoft a la pàgina de descàrrega de Windows. Si els valors hash coincideixen, el fitxer ISO és net i es pot utilitzar per instal·lar Windows.

## Part 2: Instal·lar Windows des d'un ISO net

Un cop tinguis un fitxer ISO net de Windows, pots utilitzar-lo per instal·lar Windows al teu ordinador. Aquí tens els passos a seguir:

### Pas 1: Crea el mitjà d'instal·lació

Abans de poder instal·lar Windows des del fitxer ISO, necessites crear un mitjà d'instal·lació. Pots fer-ho utilitzant una unitat USB d'arrencada o un DVD.

Per crear una unitat USB d'arrencada, pots utilitzar una eina com [Rufus](https://rufus.ie/) o [Eina de descàrrega USB/DVD de Windows](https://www.microsoft.com/en-us/download/windows-usb-dvd-download-tool). Simplement connecta la unitat USB, obre l'eina i segueix les instruccions per crear la unitat d'arrencada.

Si prefereixes utilitzar un DVD, pots utilitzar una eina com [ImgBurn](https://www.imgburn.com/) o [CDBurnerXP](https://cdburnerxp.se/en/home). Insereix el DVD, obre l'eina i segueix les instruccions per gravar el fitxer ISO al DVD.

### Pas 2: Arrenca des del mitjà d'instal·lació

Un cop hagis creat el mitjà d'instal·lació, necessites arrencar l'ordinador des d'aquest mitjà. Per fer-ho, pot ser necessari canviar l'ordre d'arrencada al BIOS o firmware UEFI del teu ordinador.

Per entrar al BIOS o firmware UEFI, reinicia l'ordinador i prem la tecla que apareix a la pantalla. Normalment és F2, F10 o Supr. Un cop dins del BIOS o firmware UEFI, busca el menú "Arrencada" i canvia l'ordre d'arrencada perquè el teu mitjà d'instal·lació estigui al principi de la llista.

### Pas 3: Instal·la Windows

Un cop l'ordinador hagi arrencat des del mitjà d'instal·lació, veuràs la pantalla de configuració de Windows. Segueix les instruccions per instal·lar Windows al teu ordinador.

Se't demanarà que seleccionis l'idioma, la zona horària i la distribució del teclat. Després se't demanarà que introdueixis la clau de producte. Si no tens clau de producte, pots triar l'opció "No tinc clau de producte" i continuar amb la instal·lació. Podràs activar Windows més endavant un cop instal·lat.

A continuació, se't demanarà que seleccionis el tipus d'instal·lació. Tria l'opció "Personalitzada" per fer una instal·lació neta.

A continuació se't demanarà que seleccionis la partició on vols instal·lar Windows. Si estàs instal·lant Windows en un ordinador nou o en un ordinador amb un disc dur buit, veuràs espai no assignat. Selecciona l'espai no assignat i fes clic a "Següent" per crear una nova partició i instal·lar Windows.

Un cop finalitzada la instal·lació, Windows es reiniciarà i se't demanarà que configuris el teu compte d'usuari.

## Comprovacions actuals per a una instal·lació neta

Microsoft publica les opcions actuals de descàrrega de Windows 11 a la [pàgina de descàrrega de programari de Windows 11](https://www.microsoft.com/en-us/software-download/windows11). El 10 d’octubre de 2026, la pàgina mostra l’actualització de Windows 11 de 2026, versió 26H2. La [pàgina ISO de Windows 10](https://www.microsoft.com/en-us/software-download/windows10iso) encara ofereix els mitjans de Windows 10 22H2.

El suport de Windows 10 va acabar el 14 d’octubre de 2025. Microsoft ja no ofereix actualitzacions de funcions ni correccions de seguretat gratuïtes per a Windows 10. Per a una instal·lació nova, tria Windows 11 si el maquinari compleix els requisits. Fes servir Windows 10 quan hi hagi una necessitat de compatibilitat concreta i consulta les [indicacions de final de suport de Windows 10](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-10-support-has-ended-on-october-14-2025) i l’opció Consumer Extended Security Updates (ESU).

| Comprovació | Windows 10 | Windows 11 |
|---|---|---|
| Arquitectura | Mitjans de 32 o 64 bits, segons la CPU | Cal una CPU de 64 bits |
| Microprogramari | Consulta els requisits del fabricant del dispositiu | Compatible amb UEFI i Secure Boot |
| Maquinari de confiança | Els requisits de Windows 10 varien segons el dispositiu | Cal TPM 2.0 |
| Suport el 10 d’octubre de 2026 | Finalitzat, amb opcions ESU limitades | La pàgina de la versió actual indica 26H2 |

Abans d’esborrar el disc, comprova aquests punts:

1. Fes una còpia de seguretat dels fitxers, les exportacions del navegador, les claus de recuperació i les llicències d’aplicacions. Una instal·lació personalitzada no conserva l’antic Windows quan n’elimines les particions.
2. Confirma quin és el disc de destinació i anota’n la capacitat. Si pots, desconnecta els altres discos per reduir el risc de seleccionar-ne un d’incorrecte.
3. Per a Windows 11, comprova UEFI, compatibilitat amb Secure Boot, TPM 2.0, almenys 4 GB de memòria i 64 GB d’emmagatzematge. Consulta els [requisits de Windows 11](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements).
4. Crea l’USB d’instal·lació amb mitjans oficials de Microsoft. Les rèpliques de descàrrega de tercers afegeixen un risc per a la integritat de l’origen.
5. Si descarregues una ISO directament, compara’n el valor SHA-256 amb un valor de confiança del mateix editor. Executa això a PowerShell:

```powershell
Get-FileHash .\Win.iso -Algorithm SHA256
```

Les pàgines ISO de Microsoft mostren valors SHA-256 després de triar l’edició i l’idioma. Compara el valor de l’arquitectura, l’idioma i la versió exactes que has descarregat. Un hash demostra que el fitxer coincideix amb el valor publicat; no n’acredita l’autenticitat si no hi ha un valor de confiança de l’editor.

Després de la instal·lació, instal·la els controladors de microprogramari i de xarxa del fabricant del dispositiu, executa Windows Update fins que no apareguin més actualitzacions, comprova que Microsoft Defender estigui actiu i activa BitLocker si l’edició i el maquinari ho admeten. Desa la clau de recuperació en un lloc protegit separat. Microsoft també explica les opcions d’instal·lació neta i recuperació a [Reinstal·lar Windows amb mitjans d’instal·lació](https://support.microsoft.com/en-us/windows/deployment/install-upgrade/reinstall-windows-with-the-installation-media).

### Comprova UEFI, Secure Boot i TPM

En una instal·lació existent de Windows, executa `msinfo32`. Comprova que `BIOS Mode` (mode BIOS) indiqui `UEFI` i que `Secure Boot State` (estat de Secure Boot) indiqui `On` (activat). Executa `tpm.msc` i confirma que el processador de seguretat indiqui la versió 2.0 de l’especificació. Microsoft inclou UEFI, la capacitat Secure Boot i TPM 2.0 entre els requisits mínims de Windows 11.

Per confirmar per separat l’actualització dels certificats, [comprova els certificats d’arrencada segura de 2023 del Windows 11 (en anglès)](https://simeononsecurity.com/articles/windows-11-secure-boot-2023-certificates/) a Seguretat del Windows o al Visualitzador d’esdeveniments.

Si el microprogramari utilitza el mode Legacy o CSM, no canviïs l’opció sense una còpia de seguretat. El canvi pot impedir que arrenqui la instal·lació actual. Per instal·lar Windows 11 des de zero, tria al menú d’arrencada l’entrada USB que comença per `UEFI:`. Si la instal·lació requereix desactivar temporalment Secure Boot, segueix les instruccions del fabricant del dispositiu i torna’l a activar en acabar.

### Tria el mètode d’instal·lació

La pàgina de descàrrega de Windows 11 ofereix Installation Assistant, Media Creation Tool i una ISO x64 amb diverses edicions. Tria Media Creation Tool per crear fàcilment un USB d’instal·lació. Tria la ISO si vols desar el fitxer, crear mitjans amb Rufus o guardar-ne una còpia per a una màquina virtual. La clau de producte o la llicència digital selecciona l’edició corresponent dins la ISO amb diverses edicions.

La pàgina de Windows 10 ofereix Media Creation Tool i una pàgina per descarregar directament la ISO. Media Creation Tool de Windows 11 crea mitjans x64, no Arm64. Per a un dispositiu Arm compatible, fes servir l’opció Arm64 de la pàgina de Windows 11 de Microsoft.

Quan Rufus o una altra eina d’escriptura USB et demani l’esquema de particions, tria GPT i UEFI per a un sistema Windows 11 modern. Confirma la unitat USB de destinació abans de començar. El procés esborra la unitat seleccionada.

### Activació i edició corresponent

L’activació de Windows requereix una llicència digital o una clau de producte de 25 caràcters. En reinstal·lar un dispositiu que ja té una llicència digital, tria `I don't have a product key` (No tinc una clau de producte). Instal·la la mateixa edició de la llicència, com Home o Pro. Una altra edició necessita una llicència vàlida o una clau pròpia. Després de la instal·lació, comprova l’activació a `Settings > System > Activation` a Windows 11 o a `Settings > Update & Security > Activation` a Windows 10. Consulta les indicacions de Microsoft per [activar Windows](https://support.microsoft.com/en-us/windows/activation/activate-windows).

El Windows 11 Home i el Windows 11 Pro per a ús personal requereixen connexió a Internet i un compte Microsoft durant la configuració inicial. Prepara l’accés al compte abans de començar. Un dispositiu nou sense llicència digital necessita una clau de producte vàlida o la compra d’una llicència després de la instal·lació.

### Protecció del primer inici

Completa aquestes comprovacions abans d’instal·lar les aplicacions habituals:

1. Executa Windows Update, reinicia i torna a comprovar-ho fins que no apareguin més actualitzacions.
2. Instal·la els controladors de microprogramari, chipset, emmagatzematge, gràfics i xarxa del fabricant de l’ordinador o de la placa base.
3. Obre Windows Security. Comprova Virus & threat protection, Firewall & network protection i App & browser control. Consulta les [indicacions de seguretat del dispositiu](https://support.microsoft.com/en-us/windows/security/windows-security/device-security-in-the-windows-security-app) de Microsoft.
4. A Device security, confirma l’estat de Secure Boot i del processador de seguretat. Activa Memory integrity després de comprovar si hi ha controladors incompatibles.
5. Activa Device Encryption o BitLocker quan l’edició i el maquinari ho admetin. Device Encryption està disponible en més edicions, inclosos alguns dispositius Windows Home. BitLocker Drive Encryption és disponible a Pro, Enterprise i Education. Desa la clau de recuperació fora de l’ordinador i consulta les [indicacions de recuperació de BitLocker](https://support.microsoft.com/en-us/windows/security/encryption/find-your-bitlocker-recovery-key) per confirmar-ne la ubicació.
6. Fes servir un compte estàndard per a la feina diària si el dispositiu permet un accés d’administrador separat. Reserva aquest accés per instal·lar programari i fer canvis al sistema.
7. Instal·la aplicacions de fonts del fabricant o de Microsoft. Elimina les utilitats del fabricant i les extensions del navegador que no facis servir. Activa les actualitzacions de les aplicacions quan estiguin disponibles.

Per als dispositius gestionats, consulta la [documentació de seguretat de Windows](https://learn.microsoft.com/en-us/windows/security/) de Microsoft i aplica la línia base de seguretat adequada després de provar-la amb les aplicacions de l’empresa.

## Problemes habituals

| Problema | Acció |
|---|---|
| L’USB no apareix | Obre el menú d’arrencada d’un sol ús, tria l’entrada USB que comença per `UEFI:` i consulta les instruccions del microprogramari del fabricant. |
| Windows 11 rebutja el dispositiu | Comprova la CPU, el mode UEFI, Secure Boot, TPM 2.0, la memòria i l’emmagatzematge. No eludis els requisits en un dispositiu que necessiti suport de Microsoft i elegibilitat per rebre actualitzacions. |
| L’activació falla | Connecta’t a Internet, inicia sessió amb el compte vinculat a la llicència digital i confirma que l’edició instal·lada coincideix amb la llicència. |
| Els valors SHA-256 no coincideixen | No facis servir la ISO. Torna-la a baixar des de la pàgina ISO de Microsoft i compara el valor de l’idioma, l’arquitectura i la versió exactes. |
| Windows no té xarxa després de la instal·lació | Fes servir un altre dispositiu per baixar el controlador de xarxa del fabricant de l’ordinador o de la placa base i instal·la’l des d’un mitjà extraïble. |

## Conclusió

Descarregar una ISO neta de Windows i instal·lar-la des de zero pot semblar complicat, però és un procés senzill. Si segueixes els passos d’aquesta guia, tindràs una instal·lació neta de Windows, el sistema activat i un primer inici més segur. Fes servir mitjans oficials de Microsoft, fes coincidir la llicència i l’edició, verifica la ISO i protegeix la clau de recuperació abans d’esborrar el disc.
