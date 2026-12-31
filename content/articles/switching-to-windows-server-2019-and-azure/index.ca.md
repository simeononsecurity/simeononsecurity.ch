---
title: "Windows Server 2019 o Azure: quina opció et convé?"
date: 2023-02-08
lastmod: 2026-12-31
toc: true
draft: false
description: "Compara l’actualització a Windows Server 2019 amb el pas a Azure pel que fa a seguretat, rendiment, integració, suport i adequació."
tags: ["Actualització a Server 2019", "Pas a Azure", "Infraestructura de TI", "Tecnologia empresarial", "Millores de seguretat", "Millores de rendiment", "Integració amb Azure", "Suport a llarg termini", "Escalabilitat", "Rendibilitat", "Fiabilitat més alta", "Anàlisi avançada", "Enfocament híbrid", "Infraestructura de TI flexible i resilient"]
cover: "/img/cover/An_image_of_a_server_room_with_racks_of_servers_on_one_side.webp"
coverAlt: "Imatge d’una sala de servidors, amb bastidors de servidors a un costat i un núvol a l’altre, i una persona al mig que els mira."
coverCaption: ""
---

## Introducció:

En l’entorn empresarial actual, que canvia de pressa, **les organitzacions busquen maneres de millorar la infraestructura de TI i seguir el ritme dels avenços tecnològics més recents**. Per això, moltes s’han de plantejar si **actualitzen el servidor actual o passen a una solució al núvol**. Aquest article explica per què les organitzacions poden valorar l’actualització del servidor a **Server 2019** o el pas a **Azure**.

### Criteris per decidir

| Opció | Més adequada per a | Limitació principal |
| --- | --- | --- |
| **Server 2019** | Càrregues de treball que necessiten control local, maquinari existent o baixa latència local | Tu t’encarregues dels pedaços, la capacitat i la recuperació davant desastres. |
| **Azure** | Càrregues de treball que necessiten capacitat elàstica o serveis de plataforma gestionats | Cal revisar els costos d’ús continuat, xarxa i transferència de dades. |
| **Híbrid** | Càrregues de treball repartides entre dependències locals i serveis al núvol | La identitat, les rutes de xarxa, la supervisió i els plans de recuperació passen a ser responsabilitats compartides. |

Abans de triar, documenta les dependències de les càrregues de treball, els objectius de recuperació, la ubicació de les dades i una estimació de costos a tres anys.

Per a un desplegament nou, compareu [Windows Server 2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025), amb suport ampliat fins al 15 de novembre de 2034. Manteniu 2019 entre les opcions si és l'única versió certificada pel proveïdor de l'aplicació. Anoteu la versió admesa i comproveu la [ruta d'actualització](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) de la versió i dels rols de servidor abans de triar entre l'actualització in situ i la migració.

### Per què actualitzar a Server 2019?

1. **Seguretat millorada**: Server 2019 incorpora diverses millores de seguretat que el fan més segur que el seu predecessor, Server 2012. Per exemple, inclou **Windows Defender Advanced Threat Protection (ATP)**, una solució de seguretat completa que ajuda a protegir contra amenaces cibernètiques sofisticades.

2. **Rendiment millorat**: Server 2019 incorpora moltes millores de rendiment respecte de Server 2012. Per exemple, és compatible amb tecnologies d’emmagatzematge més ràpides, com ara **NVMe**, i millora el suport per a càrregues de treball de computació d’alt rendiment.

3. **Millor integració amb Azure**: Server 2019 està dissenyat per funcionar bé amb Azure, cosa que facilita el trasllat de les càrregues de treball locals al núvol. Aquesta integració permet aprofitar **l’escalabilitat i la rendibilitat d’Azure** i conservar el control de la infraestructura local.

4. **Suport a llarg termini**: El suport estàndard de [Windows Server 2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) va acabar el 10 de gener de 2024. El suport ampliat ofereix actualitzacions de seguretat fins al 10 de gener de 2029. El suport ampliat de Windows Server 2012 i 2012 R2 va acabar el 10 d'octubre de 2023. El [calendari d'actualitzacions de seguretat ampliades](https://learn.microsoft.com/en-us/windows-server/get-started/extended-security-updates-overview) fixa el 13 d'octubre de 2026 com a fi del programa de tres anys.

### Per què passar a Azure?

1. **Escalabilitat**: Azure és una plataforma al núvol molt escalable que permet ampliar la infraestructura de TI de manera ràpida i senzilla quan canvien les necessitats. Així, les organitzacions poden respondre ràpidament a les necessitats canviants del negoci sense preocupar-se pels límits de la infraestructura local.

2. **Rendibilitat**: A Azure, Microsoft manté el maquinari. Compareu els costos a tres anys de còmput, llicències, emmagatzematge, còpies de seguretat, xarxa, transferència de dades i administració amb l'opció local.

3. **Fiabilitat més alta**: Azure ofereix serveis d'alta disponibilitat i recuperació de desastres. Trieu la redundància adequada, proveu una restauració i anoteu el temps de recuperació. Segons el [model de responsabilitat compartida](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), el vostre equip continua aplicant els pedaços al sistema operatiu convidat de les màquines virtuals d'Azure.

4. **Anàlisi avançada**: Azure inclou **eines d’anàlisi avançada**, com ara Azure Machine Learning i Azure Stream Analytics, que permeten obtenir informació útil de les dades de manera ràpida i senzilla. Això pot ajudar les organitzacions a prendre decisions empresarials més ben informades i a millorar la seva competitivitat general.

### Per què no fer totes dues coses?

Val la pena recordar que les organitzacions no han de triar entre actualitzar a Server 2019 o passar a Azure. Moltes opten per totes dues opcions perquè es complementen i ofereixen avantatges de cada entorn. Per exemple, una organització pot executar aplicacions empresarials crítiques localment a Server 2019 per tenir més control i seguretat, i aprofitar l’escalabilitat i la rendibilitat d’Azure per a càrregues de treball no crítiques. Aquest **enfocament híbrid permet aprofitar al màxim els beneficis de totes dues solucions i crear una infraestructura de TI flexible i resilient** que s’adapti a les necessitats empresarials canviants.

_________

## Conclusió:

Les organitzacions haurien de valorar l’actualització a Server 2019 o el pas a Azure, perquè totes dues solucions milloren la seguretat, el rendiment, la integració i el suport. Si aprofiten l’escalabilitat i la rendibilitat d’Azure o la seguretat i el rendiment millorats de Server 2019, poden millorar la infraestructura de TI i avançar-se a la competència. Amb un enfocament híbrid també poden aprofitar els avantatges de totes dues solucions i crear una infraestructura de TI flexible i resilient que s’adapti
