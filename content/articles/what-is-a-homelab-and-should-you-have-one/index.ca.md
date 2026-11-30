---
title: "Què és un homelab? Guia de configuració per a professionals de TI"
date: 2023-02-14
lastmod: 2026-11-29
toc: true
draft: false
description: "Guia pràctica dels homelabs sobre objectius, maquinari, xarxes, serveis, costos, manteniment i compromisos de seguretat."
genre: ["Laboratori domèstic", "Professionals de TI", "Estudiants", "Aficionats", "Xarxes", "Virtualització", "Automatització", "Maquinari", "Programari", "Bones pràctiques"]
tags: ["Laboratori domèstic", "Professionals de TI", "Estudiants", "Aficionats", "Xarxes", "Virtualització", "Automatització", "Maquinari", "Programari", "Bones pràctiques", "Laboratori personal", "Entorn d’aprenentatge", "Experimentació", "Desenvolupament d’habilitats", "Tecnologia", "Guia de configuració", "Temes avançats", "Documentació", "Còpia de seguretat", "Seguretat", "Organització", "Experiència pràctica", "Tecnologies reals", "Entorn segur", "Competències de TI", "Entusiastes de la tecnologia", "Aprenentatge de TI", "Experimentació tecnològica", "Laboratori a casa", "Habilitats tècniques"]
cover: "/img/cover/A_person_sitting_at_a_desk_with_a_computer_and_networking.webp"
coverAlt: "Una persona asseguda a un escriptori amb un ordinador i un equip de xarxa, envoltada de llibres i notes."
coverCaption: "Descobreix el poder d’aprendre amb el teu laboratori domèstic."
---

**Un laboratori domèstic** és un entorn personal per experimentar, aprendre i desenvolupar habilitats en diferents àrees de la tecnologia, com ara **xarxes**, **virtualització** i **automatització**. Amb maquinari potent i assequible és més fàcil que mai crear un laboratori que ofereixi un **entorn segur i controlat** per provar tecnologies noves.

______

## Per què crear un laboratori domèstic?

Hi ha molts motius per crear un laboratori domèstic. Per als **professionals de TI**, ofereix un entorn per provar tecnologies noves i desenvolupar habilitats sense arriscar un sistema de producció. Per als **estudiants i aficionats**, és una bona eina d'aprenentatge que proporciona **experiència pràctica** amb tecnologies i sistemes reals.

______

## Què necessites per construir un laboratori domèstic?

La construcció d'un laboratori domèstic requereix una combinació de maquinari i programari. Els components específics que necessitareu dependran dels objectius del vostre laboratori domèstic, però alguns components comuns inclouen:

- **Un ordinador o servidor que serveixi d'amfitrió principal**. Per exemple: [Dell PowerEdge R740](https://www.dell.com/en-us/work/shop/povw/poweredge-r740).
- **Equip de xarxa**, com ara **commutadors** i **encaminadors**. Per exemple: [Cisco Catalyst 2960 Series](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-2960-series-switches/data_sheet_c78-584733.html).
- **Programari de virtualització**, com ara **VMware** o **VirtualBox**. Per exemple: [VMware Workstation](https://www.vmware.com/products/workstation-pro.html) i [VMware ESXi](https://www.vmware.com/products/esxi-and-esx.html).
- **Sistemes operatius**, com ara **Windows** i **Linux**. Per exemple: [Ubuntu Linux](https://ubuntu.com/).
- **Emmagatzematge**, com ara **discs durs** i **unitats d'estat sòlid (SSD)**. Per exemple: [Samsung 860 EVO](https://www.samsung.com/us/computing/memory-storage/solid-state-drives/ssd-860-evo-sata-3-2-5-inch-1tb-mz-76e1t0b-am/).

______

## Configurant el vostre laboratori a casa

Un cop tingueu tots els components de maquinari i programari necessaris, podeu començar a configurar el vostre laboratori domèstic. Aquests són alguns passos per començar:

1. **Trieu una ubicació**: trieu un espai amb **alimentació i connexió a Internet adequades**.

2. **Munteu el maquinari**: munteu els **components de maquinari**, inclosos **l'amfitrió principal i l'equip de xarxa** i els **dispositius d'emmagatzematge**.

3. **Instal·leu programari de virtualització**: **instal·leu programari de virtualització** a l'amfitrió principal. Us permetrà executar **diverses màquines virtuals (VM)** al mateix maquinari físic. Les plataformes habituals inclouen **VMware** i **VirtualBox**.

4. **Configureu la xarxa**: configureu **l'equip de xarxa** per proporcionar **connexió a Internet** a les màquines virtuals.

5. **Instal·leu sistemes operatius**: **instal·leu sistemes operatius** a les màquines virtuals amb el programari de virtualització. Per exemple, trieu **Windows Server** per provar aplicacions de servidor o **Ubuntu Linux** per experimentar amb programari de codi obert.

6. **Comenceu a experimentar**: **experimenteu** al laboratori domèstic instal·lant i configurant diverses aplicacions.

______

## Temes avançats de laboratori a casa

Un cop hàgiu configurat un laboratori domèstic bàsic, podeu començar a explorar temes més avançats. Algunes àrees d'atenció populars inclouen:

- **Xarxes**: estudieu i proveu diferents configuracions, incloses les **VLAN**, les **VPN** i els **tallafocs**.

- **Virtualització**: proveu plataformes com ara **VMware ESXi**, **Microsoft Hyper-V** i **Proxmox**.

- **Automatització**: automatitzeu tasques del laboratori domèstic amb eines com **Ansible**, **Puppet** o **Chef**.

- **Emmagatzematge**: proveu diferents solucions, com ara **Network Attached Storage (NAS)**, **Storage Area Networks (SAN)** i **Direct Attached Storage (DAS)**.

- **Computació al núvol**: proveu serveis com **Amazon Web Services (AWS)**, **Microsoft Azure** i **Google Cloud Platform**.

______

## Bones pràctiques per al laboratori domèstic

Aquestes són algunes de les millors pràctiques que cal seguir per crear i mantenir un laboratori domèstic:

- **Documenteu la configuració**: registreu els ajustos del laboratori domèstic, inclosos els diagrames de xarxa, les especificacions de maquinari i les versions de programari. Per als diagrames, podeu fer servir **Microsoft Visio** o **draw.io**.

- **Feu còpies de seguretat de les dades**: copieu-les periòdicament per protegir-les de fallades de maquinari i pèrdues. Podeu automatitzar les còpies amb **Veeam Backup & Replication** o **rsync**.

- **Feu servir una xarxa separada**: aïlleu el laboratori domèstic de la xarxa domèstica per evitar riscos de seguretat i conflictes. Creeu un segment amb **VLAN** o separeu físicament les xarxes.

- **Mantingueu-vos organitzat**: mantingueu el vostre laboratori domèstic organitzat i ordenat, per facilitar-vos la cerca i la resolució de problemes.

______

## Què és un laboratori domèstic?

Un **homelab** és un entorn privat on executes tecnologia per aprendre, provar, allotjar serveis propis o practicar recuperacions. Pot ser un ordinador de sobretaula usat amb unes quantes màquines virtuals. També pot ser un bastidor amb un hipervisor, un commutador gestionable, un NAS i una destinació de còpia de seguretat separada.

El límit útil el determina el **propòsit**, no l'equipament. Un laboratori et permet provar canvis abans que arribin a un servei de la feina o de casa. Un laboratori semblant a producció també necessita registres de canvis, controls d'accés, actualitzacions i un pla de recuperació.

## Et convé tenir un laboratori domèstic?

Un homelab és adequat si tens un objectiu concret. Alguns exemples són aprendre administració de Linux, provar regles VLAN, assajar la restauració d'un NAS o allotjar un servei privat. Comença amb un projecte mesurable, com ara desplegar una màquina virtual i restaurar-la des d'una còpia de seguretat.

| Objectiu | Punt de partida útil més petit |
|---|---|
| **Aprendre sistemes operatius** | Un ordinador compatible amb la virtualització i dues VM de prova |
| **Practicar xarxes** | Un commutador gestionable o virtual amb una xarxa de laboratori aïllada |
| **Desar dades de casa** | Un NAS amb instantànies i una destinació de còpia separada |
| **Allotjar contingut multimèdia** | Un servidor amb prou emmagatzematge, amplada de banda i transcodificació provada |
| **Desenvolupar competències professionals** | Un projecte documentat amb configuració versionada i registre de recuperació |

Les despeses recurrents inclouen electricitat, substitució de l'emmagatzematge, actualitzacions, soroll i el teu temps. Un servidor usat no sempre és més barat que un ordinador silenciós o un sistema petit. Calcula el consum energètic anual abans de comprar maquinari i tria components i microprogramari que puguis mantenir.

## Cicle de vida i pla de recuperació

Tracta cada plataforma com una **dependència amb versions registrades**. Anota l'hipervisor, els sistemes operatius convidats, la disposició de l'emmagatzematge, el microprogramari i les versions de les aplicacions. Consulta la pàgina de cicle de vida del proveïdor abans d'actualitzar. Alguns exemples actuals són [Windows Server 2025 Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview?pivots=windows-server), [Proxmox VE 9.2](https://www.proxmox.com/en/about/company-details/press-releases/proxmox-virtual-environment-9-2) i l'[estat del programari de TrueNAS](https://www.truenas.com/docs/softwarereleases/). Un tutorial del 2023 no demostra que un desplegament del 2026 tingui suport.

Per a les dades que vols conservar, segueix un **pla de còpies de seguretat 3-2-1**. Desa tres còpies en dos tipus d'emmagatzematge i mantén-ne una fora del laboratori. CISA descriu aquest model a [Data Backup Options](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf). Les instantànies i la paritat ajuden davant d'algunes fallades, però no substitueixen una còpia independent.

## Prova de còpies de seguretat del laboratori domèstic

Fes aquesta prova després de configurar-lo i després de canvis importants a l'emmagatzematge o la plataforma:

1. Tria un fitxer, un conjunt de dades d'una aplicació i una màquina virtual.
2. Restaura cada element en una ubicació diferent. No sobreescriguis l'origen.
3. Obre el fitxer restaurat i inicia l'aplicació o la VM restaurada.
4. Anota el temps de recuperació, les dependències que falten, els permisos i la reparació següent.
5. Revisa el resultat cada sis mesos.

***Una còpia de seguretat sense una restauració provada és una suposició, no un pla de recuperació.***

## Revisió de seguretat i costos del laboratori domèstic el 2026

Comença amb un objectiu d'aprenentatge, un pla de recuperació i un pressupost fix d'energia. Un sistema petit amb serveis documentats ensenya més que un sistema gran que ningú manté.

Abans d'exposar un servei, posa les interfícies d'administració en una xarxa separada, fes servir credencials d'administrador úniques, activa les actualitzacions i conserva una còpia fora de línia o separada. Prova una restauració abans de desar dades importants al laboratori. Tracta les imatges, els complements i els scripts obtinguts fora del projecte principal com a codi no fiable.

Registra mensualment:

- Consum elèctric en repòs i al pic
- Estat de l'emmagatzematge i antiguitat de la còpia
- Estat de les actualitzacions de l'hipervisor i els sistemes convidats
- Ports accessibles des d'Internet
- Resultats de les proves de recuperació
- Serveis que no has utilitzat recentment

Proxmox VE, TrueNAS i altres projectes publiquen les seves pròpies instruccions d'instal·lació i seguretat. Abans d'obrir l'accés remot, llegeix la [documentació actual de Proxmox VE](https://pve.proxmox.com/pve-docs/) i les [recomanacions de CISA per a xarxes domèstiques](https://www.cisa.gov/topics/cyber-threats-and-advisories). Una VPN o una xarxa overlay privada és més fàcil de revisar que diverses redireccions directes de ports.

______

## Conclusió

**Un laboratori domèstic pot ser una eina valuosa per als professionals de les TI, els estudiants i els aficionats**, proporcionant un entorn segur i controlat per a l'aprenentatge, l'experimentació i el desenvolupament d'habilitats. Seguint les millors pràctiques i explorant temes avançats, podeu maximitzar el potencial del vostre laboratori domèstic i continuar fent créixer les vostres habilitats i coneixements en tecnologia.

Tant si aspireu a ser enginyer de xarxes com si sou administrador de sistemes o aficionat a la tecnologia, un laboratori domèstic us ajuda a **adquirir experiència pràctica** amb tecnologies i sistemes reals. Us permet **provar i validar tecnologies noves** sense afectar els sistemes de producció.

El temps i l'esforç que invertiu a construir i mantenir el vostre laboratori domèstic donen fruit a llarg termini. Es converteix en un **espai d'aprenentatge continu**, que us permet estar al dia de les últimes tendències i tecnologies del sector. Podeu ampliar la comprensió dels **conceptes de xarxa**, explorar la **virtualització**, automatitzar tasques amb eines potents com **Ansible** o **Puppet**, i explorar diverses solucions d'emmagatzematge i de computació al núvol.

Recordeu **documentar la vostra configuració** i **fer còpies de seguretat de les dades** per tenir una referència fiable i protegir-vos de possibles fallades. Feu servir una **xarxa separada** per mantenir la seguretat i l'estabilitat del vostre laboratori domèstic. Mantenir el laboratori **organitzat** millora l'eficiència i facilita la resolució de problemes.

Comenceu avui el vostre laboratori domèstic i aprofiteu les possibilitats que ofereix. Allibereu la creativitat, manteniu la curiositat i **amplieu contínuament els límits** de la vostra experiència tecnològica.
