---
title: "Instal·lar actualitzacions acumulatives de seguretat a Windows"
date: 2023-03-22
lastmod: 2027-01-01
toc: true
draft: false
description: "Aprèn a instal·lar actualitzacions acumulatives de seguretat a Windows i segueix les pràctiques recomanades per protegir el sistema dels ciberatacs."
tags: ["Windows", "actualitzacions de seguretat", "ciberseguretat", "seguretat del sistema", "Microsoft", "actualitzacions acumulatives", "gestió de pedaços", "còpia de seguretat de dades", "Spectre Meltdown", "xifratge", "vulnerabilitats del sistema", "actualitzacions del sistema", "desplegament de pedaços", "entorns no productius", "configuració del sistema", "seguretat informàtica", "sistema de gestió de pedaços", "anàlisi de vulnerabilitats", "notes de la versió", "manteniment del sistema"]
cover: "/img/cover/best-practices-for-installing-security-patches-on-windows.webp"
coverAlt: "Un tècnic d'orígens diversos seu davant d'un monitor que mostra la pantalla d'actualització de Windows. Al seu voltant hi ha dispositius tecnològics, en un entorn fosc amb detalls blaus i verds."
coverCaption: ""
---

**Instal·lar actualitzacions acumulatives de seguretat a Windows**

Microsoft publica **actualitzacions de seguretat acumulatives** per corregir vulnerabilitats de Windows. Tria el paquet segons la versió i l'arquitectura instal·lades. Inclou les correccions anteriors de la base de manteniment i les noves.

## Per què és important instal·lar actualitzacions acumulatives de seguretat

Les **actualitzacions acumulatives de seguretat** són essencials per mantenir segur el sistema Windows. Corregixen vulnerabilitats i mancances de seguretat que els atacants podrien aprofitar. No instal·lar-les pot provocar problemes de seguretat greus i filtracions de dades.

## Què són les actualitzacions acumulatives de seguretat

Una **actualització acumulativa** evita instal·lar per separat cada pedaç mensual anterior. Des de Windows 11 24H2, la instal·lació des del Microsoft Update Catalog encara requereix els punts de control previs indicats per al paquet objectiu. Consulta la [guia de Microsoft sobre actualitzacions de punt de control](https://learn.microsoft.com/en-us/windows/deployment/update/catalog-checkpoint-cumulative-updates).

______

## Passos per instal·lar actualitzacions acumulatives de seguretat

Instal·lar una **actualització acumulativa de seguretat** a Windows requereix uns quants passos senzills:

1. **Cerca actualitzacions:** Obre **Configuració > Windows Update** a Windows 11 o cerca Windows Update al menú Inici. Selecciona **Cerca actualitzacions**. En un ordinador gestionat, segueix el calendari de l'organització.

2. **Baixa i instal·la:** Fes servir Windows Update si està disponible. Gestiona automàticament els requisits dels punts de control. Si instal·les manualment des del catàleg, tria l'arquitectura correcta i aplica els punts necessaris en ordre abans del paquet objectiu.

3. **Reinicia:** Quan acabi la instal·lació, reinicia l'ordinador per aplicar les actualitzacions. Fes-ho encara que Windows no t'ho demani, ja que algunes actualitzacions només s'activen després del reinici.

4. **Verifica l'actualització instal·lada:** A Windows 11, obre **Configuració > Windows Update > Historial d'actualitzacions** i cerca el número de KB. Cerca **`winver`** a Inici i compara la compilació en execució amb l'entrada de la teva versió a l'[historial de versions de Windows 11 de Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information). Consulta les [preguntes freqüents de Windows Update](https://support.microsoft.com/en-us/windows/deployment/updates-lifecycle/windows-update-faq) per comprovar el camí del menú.

**Exemple pràctic.** [KB5066835](https://support.microsoft.com/help/5066835) correspon a la compilació **26100.6899** de Windows 11 24H2 i a la **26200.6899** de 25H2. Si hi ha una actualització acumulativa més recent, comprova'n el número de KB i la compilació a la mateixa taula. Si el dispositiu encara és per sota de la compilació prevista per a la seva versió, anota la compilació instal·lada, el KB objectiu i qualsevol error de l'historial abans de tornar-ho a provar.

**Llegeix les notes de la versió** per identificar funcions o configuracions que requereixin un pas addicional. Consulta la [guia de Microsoft per a clients Windows](https://support.microsoft.com/en-us/topic/kb4073119-windows-client-guidance-for-it-pros-to-protect-against-speculative-execution-side-channel-vulnerabilities-35820a8a-ae13-1299-88cc-357f104f5b11) per conèixer els ajustos del registre aplicables a Spectre i Meltdown i l'impacte en el rendiment.

Aquests passos ajuden a mantenir Windows al dia amb els pedaços de seguretat més recents i a protegir el sistema de les ciberamenaces.

______

## Pràctiques recomanades per instal·lar actualitzacions acumulatives de seguretat

Segueix aquestes pràctiques recomanades per instal·lar correctament les **actualitzacions acumulatives de seguretat**.

### Llegeix la informació dels pedaços

Abans d'instal·lar una **actualització acumulativa de seguretat**, llegeix atentament les **notes de la versió**. Contenen informació important sobre el pedaç, com ara problemes coneguts, requisits del sistema i prerequisits. Això t'ajuda a comprovar-ne la compatibilitat i evitar problemes d'instal·lació.

Per exemple, l'**actualització de Windows 10 del març de 2021** [KB5000802](https://support.microsoft.com/help/5000802) provocava errors greus en imprimir en algunes impressores des de certes aplicacions a les versions 2004 i 20H2. L'avís descriu el problema i l'actualització amb què Microsoft el va resoldre.

**Alguns pedaços poden requerir configuració addicional o canvis als paràmetres després de la instal·lació.** Les notes de la versió de cada actualització contenen aquesta informació. Segueix les instruccions per instal·lar i configurar correctament el pedaç.

En resum, llegir les notes de la versió abans d'instal·lar una actualització acumulativa de seguretat ajuda a evitar problemes i a instal·lar-la correctament.```

### Pedaços acumulatius

Comprova el **canal d'actualització** abans de planificar una instal·lació manual. Windows Update o WSUS resolen els punts de control. Al Microsoft Update Catalog, obre el diàleg de baixada del paquet objectiu i identifica els punts previs abans de preparar la instal·lació fora de línia.

**Tot i així, revisa les notes de la versió de cada pedaç per comprovar que inclou els pedaços anteriors.** Normalment és així, però hi pot haver excepcions. És possible que un pedaç publicat després de l'última actualització acumulativa no estigui inclòs a la més recent i s'hagi d'instal·lar per separat.

**Revisa els canvis de configuració per separat.** Les notes més recents poden ometre ajustos anteriors encara necessaris, com els del registre per a algunes mitigacions de Spectre i Meltdown. Revisa la guia original de les funcions que fas servir.

Els pedaços acumulatius solen incloure totes les actualitzacions de seguretat i els pedaços anteriors. Tot i així, revisa les notes de la versió per confirmar que el sistema està protegit.

### Requisits addicionals

Comprova els **requisits addicionals** abans del desplegament. Les mitigacions aplicables a Spectre i Meltdown depenen de la vulnerabilitat i de la configuració del sistema. Prova l'impacte en el rendiment amb un dispositiu representatiu.

**Per evitar problemes, revisa les notes de la versió i compleix els requisits addicionals.** Poden incloure configuracions noves o canvis a les existents. Entén com funciona el sistema abans de modificar-lo.

Conèixer els requisits addicionals d'una **actualització acumulativa de seguretat** ajuda a mantenir el sistema protegit. Dedica temps a revisar les notes de la versió i els requisits.

### Fes una còpia de seguretat de les dades

És una bona pràctica fer còpies de seguretat abans d'instal·lar actualitzacions o pedaços, sobretot **actualitzacions acumulatives de seguretat**. Poden tenir un impacte important en el sistema. Si hi ha cap problema durant la instal·lació, podràs recuperar les dades des de la còpia de seguretat.

Pots fer la còpia en un disc dur extern, en un servei al núvol com Dropbox o Google Drive, o amb un programa com Acronis o EaseUS. Sigui quin sigui el mètode, crea una còpia completa del sistema i de les dades i guarda-la en un lloc segur.

També és recomanable crear un punt de restauració abans d'instal·lar el pedaç. És una instantània de la configuració del sistema que permet tornar a un estat anterior si sorgeix cap problema.

Fer una còpia de seguretat i crear un punt de restauració abans d'instal·lar una **actualització acumulativa de seguretat** ajuda a protegir el sistema i les dades si la instal·lació falla.

### Instal·la pedaços regularment

Instal·la **actualitzacions acumulatives de seguretat** regularment per protegir el sistema. Aquests pedaços corregeixen noves vulnerabilitats i problemes de seguretat.

Per exemple, el 2021 Microsoft va publicar diversos pedaços per a la vulnerabilitat PrintNightmare. Permetia als atacants prendre el control remot del sistema d'una víctima. Instal·lar el pedaç de Microsoft protegia contra aquest tipus d'atac.

Instal·lar els pedaços aviat manté el sistema al dia amb les mesures de seguretat més recents. Això ajuda a prevenir atacs i a mantenir un funcionament correcte.

### Prova els pedaços en un entorn que no sigui de producció

Prova les **actualitzacions acumulatives de seguretat** en un entorn que no sigui de producció abans d'instal·lar-les en producció. Això ajuda a identificar problemes que el pedaç podria causar.

Per exemple, imagina que tens una aplicació web en un entorn de producció. Abans d'instal·lar un pedaç de seguretat nou, prova'l en un entorn que no sigui de producció per comprovar que no provoqui problemes de compatibilitat o rendiment.

Les proves en un entorn que no sigui de producció permeten detectar i corregir problemes abans que afectin l'aplicació activa. Això redueix el risc d'interrupció o pèrdua de dades per un pedaç no provat.

Provar en un entorn que no sigui de producció ajuda a comprovar que el pedaç no afecti negativament l'entorn de producció.

### Utilitza un sistema de gestió de pedaços

Un **sistema de gestió de pedaços** és una eina automatitzada que ajuda a gestionar i desplegar **actualitzacions acumulatives de seguretat** en diversos sistemes. Automatitza el desplegament i redueix el temps i la feina necessaris per mantenir els sistemes al dia.

Fes servir **Microsoft Configuration Manager** (abans SCCM) per desplegar actualitzacions des d’una consola central. Configura i sincronitza un punt d’actualització de programari i espera que els clients facin l’examen i en comuniquin l’estat. Revisa les actualitzacions instal·lades i els errors d’examen de la col·lecció pilot abans d’ampliar el desplegament.

Un sistema de gestió de pedaços ofereix diversos avantatges:

- **Desplegament automàtic de pedaços:** automatitza el desplegament i redueix el temps i la feina necessaris per actualitzar els sistemes.
- **Gestió centralitzada:** proporciona una consola única per fer el seguiment i desplegar pedaços en diversos sistemes.
- **Informes i compliment:** ajuda a comprovar que els sistemes estiguin actualitzats i compleixin les polítiques de seguretat.

Un sistema de gestió de pedaços simplifica el desplegament i ajuda a mantenir tots els sistemes al dia, cosa que redueix el risc d'incidents de seguretat i interrupcions.```

______

## Conclusió

Instal·lar **actualitzacions acumulatives de seguretat** a Windows és essencial per protegir el sistema. Segueix els passos i les pràctiques recomanades de l'article per instal·lar les actualitzacions correctament i mantenir el sistema al dia. Fes sempre una còpia de seguretat abans d'instal·lar actualitzacions i prova regularment els pedaços en un entorn que no sigui de producció abans de desplegar-los en producció. Aquestes pràctiques redueixen el risc de ciberatacs i ajuden a mantenir el sistema segur.

## Referències:

[1] Microsoft. (2021, 12 de gener). Security Update Guide. Consultat el 22 de març de 2023 a https://msrc.microsoft.com/update-guide/

[2] Microsoft. Introducció a les actualitzacions de programari de Configuration Manager. https://learn.microsoft.com/en-us/intune/configmgr/sum/understand/software-updates-introduction

[3] Acronis. (2022). Acronis True Image. Consultat el 22 de març de 2023 a https://www.acronis.com/en-us/products/true-image/

[4] EaseUS. (2022). Todo Backup. Consultat el 22 de març de 2023 a https://www.easeus.com/backup-software/

[5] National Institute of Standards and Technology. (2022, 10 de febrer). Guide to Enterprise Patch Management Technologies. Consultat el 22 de març de 2023 a https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r3.pdf

[6] National Cyber Security Centre. (2021). 10 Steps to Cyber Security. Consultat el 22 de març de 2023 a https://www.ncsc.gov.uk/guidance/10-steps-to-cyber-security
