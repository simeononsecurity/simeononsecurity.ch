---
title: "Fi del suport de Dev Home i configuració de Dev Drive al Windows 11"
date: 2023-06-15
lastmod: 2026-12-31
toc: true
draft: false
description: "Microsoft va deixar de donar suport a Dev Home el maig del 2025. Crea un Dev Drive a la configuració del Windows 11."
tags: ["Dev Home", "Dev Drive", "desenvolupament de Windows", "flux de treball de desenvolupament", "ginys personalitzables", "configuració de màquines", "integració amb GitHub", "emmagatzematge optimitzat", "desenvolupadors de Windows", "flux de treball simplificat", "gestió del codi", "seguiment de projectes", "optimització de l'emmagatzematge", "eines de desenvolupament", "productivitat dels desenvolupadors", "entorn de Windows", "format de volum ReFS", "optimització del rendiment", "rendiment del sistema de fitxers", "repositoris de GitHub", "solució d'emmagatzematge", "Windows 11", "gestió de l'emmagatzematge", "col·laboració eficient", "recursos de desenvolupament", "eines de productivitat", "Windows Dev Docs", "eficiència del desenvolupament", "optimització del flux de treball", "entorn de desenvolupament de Windows"]
cover: "/img/cover/A_cartoon_illustration_depicting_a_developer_working.webp"
coverAlt: "Il·lustració d’un desenvolupador que treballa davant d’un ordinador."
coverCaption: ""
---

Microsoft va deixar de donar suport a Dev Home el maig del 2025. Dev Drive continua disponible al Windows 11. Pots crear una unitat de desenvolupament des de la **Configuració del Windows** sense instal·lar Dev Home.

{{< section-alias "dev-drive-emmagatzematge-avançat-per-a-desenvolupadors-de-windows" "funcions-principals-de-dev-drive" >}}

## Configura Dev Drive al Windows 11

Dev Drive és un volum d’emmagatzematge basat en el sistema de fitxers resilient (ReFS), optimitzat per a tasques de desenvolupament. Necessites el Windows 11 amb la compilació 22621.2338 o posterior, permisos d’administrador local i almenys 50 GB d’espai lliure al disc. Microsoft indica un mínim de 8 GB de memòria i en recomana 16 GB.

1. Obre **Configuració** (Settings) > **Sistema** (System) > **Emmagatzematge** (Storage) > **Configuració avançada d’emmagatzematge** (Advanced storage settings) > **Discos i volums** (Disks & volumes). Selecciona **Crea una unitat de desenvolupament** (Create dev drive).
2. Selecciona **Crea un VHD nou** (Create new VHD) per configurar un disc dur virtual sense redimensionar cap partició. Posa-hi un nom, tria una carpeta del teu perfil d’usuari i assigna-li una capacitat d’almenys 50 GB. Microsoft recomana **VHDX** i **Expansió dinàmica** (Dynamically expanding). Completa els passos restants per crear el volum.
3. Obre **Aquest ordinador** (This PC) a l’Explorador de fitxers i comprova que hi aparegui la unitat nova. Fes-la servir per als repositoris de codi, les memòries cau de paquets i els fitxers de compilació. Mantén les aplicacions, com ara l’editor, a la unitat habitual.

Per fer servir una partició física, tria **Redimensiona un volum existent** (Resize an existing volume) per alliberar espai o tria l’opció per fer servir espai sense assignar al disc si apareix. Necessites almenys 50 GB d’espai sense assignar. Fes una còpia de seguretat abans de redimensionar el volum. Indica l’etiqueta, la lletra de la unitat i la mida del volum nou. El Windows designa el volum com a Dev Drive en formatar-lo. El Windows no admet la conversió directa d’un volum existent. Tornar a formatar un volum n’esborra el contingut.

Si no apareix **Crea una unitat de desenvolupament** (Create dev drive), cerca actualitzacions del Windows i reinicia l’ordinador. Si la teva organització gestiona l’ordinador, pregunta a l’administrador si la política permet fer servir Dev Drive.

{{< section-alias "dev-home-el-centre-de-control-per-a-desenvolupadors-de-windows" "funcions-principals-de-dev-home" >}}

## Per a què servia Dev Home

Dev Home era un tauler per a desenvolupadors del Windows. Els ginys mostraven dades de la CPU, la GPU, la memòria i la xarxa, així com l’activitat de GitHub. Les eines de configuració permetien instal·lar aplicacions, clonar repositoris, aplicar una configuració de WinGet i crear una unitat de desenvolupament. El [vídeo de llançament del 2023](https://www.youtube.com/watch?v=bC-60KNgLuE) presenta l’antiga aplicació Dev Home.

{{< youtube id="bC-60KNgLuE" >}}

{{< section-alias "conclusió" >}}

## Referències

- [Microsoft Learn: documentació arxivada de Dev Home](https://learn.microsoft.com/en-us/previous-versions/windows/dev-home/setup)
- [Microsoft Learn: com configurar una unitat de desenvolupament al Windows 11](https://learn.microsoft.com/en-us/windows/dev-drive/)
