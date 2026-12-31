---
title: "VMware vs Hyper-V vs Proxmox: Comparació de la Virtualització"
date: 2023-11-25
toc: true
draft: false
description: Descobreix la comparació senzilla de VMware ESXi, Citrix XenServer, Hyper-V, Proxmox VE i XCP-NG i tria la teva solució de virtualització ideal per a l'èxit empresarial.
genre:
- Tecnologia
- Virtualització
- Infraestructura IT
- Virtualització de Servidors
- Programari Empresarial
- Computació en Núvol
- Solucions per a Centres de Dades
- Virtualització de Codi Obert
- Gestió de Màquines Virtuals
- Comparació de Virtualització
tags:
- VMware ESXi
- Citrix XenServer
- Hyper-V
- Comparació de Virtualització
- Plataformes de Virtualització
- Virtualització de Servidors
- Infraestructura IT
- Programari Empresarial
- Computació en Núvol
- Solucions per a Centres de Dades
- Proxmox VE
- XCP-NG
- Rendiment de la Virtualització
- Gestió de la Virtualització
- Casos d'Ús de la Virtualització
- Característiques de la Virtualització
- Costos de la Virtualització
- Solucions de Virtualització
- VMware contra Citrix i Microsoft
- Virtualització KVM
- Contenidors Linux
- Solucions VDI
- Virtualització per a Empreses
- Beneficis de la Virtualització
- Eficiència IT
- Eines de Virtualització
- Triar una Plataforma de Virtualització
- Virtualització de Codi Obert
- Llicències de Virtualització
cover: /img/cover/virtualization-server-comparison.webp
coverAlt: Una torre de servidor informàtic, un núvol i una caixa d'eines simbolitzant les opcions VMware ESXi, Citrix XenServer i Hyper-V.
coverCaption: 'Tria amb Saviesa: L''èxit de la teva Virtualització Comença Aquí.'
lastmod: 2026-12-31
---

**VMware ESXi contra Citrix XenServer, Hyper-V, Proxmox i XCP-NG**

**La virtualització** és una pedra angular de la infraestructura IT moderna, oferint a les empreses la **flexibilitat** i **eficiència** que necessiten per prosperar en un entorn digital en ràpida evolució. Entre les nombroses solucions de virtualització disponibles, **VMware ESXi**, **Citrix XenServer**, **Hyper-V**, **Proxmox** i **XCP-NG** són algunes de les opcions més populars. En aquest article, compararem aquestes plataformes de virtualització en termes de **característiques**, **rendiment** i adequació per a diversos casos d'ús.

## Introducció

**La virtualització** permet a les organitzacions executar **múltiples màquines virtuals (VMs)** en un únic servidor físic, **optimitzant l'ús de recursos** i **reduint els costos de maquinari**. Anem a aprofundir en la comparació d'aquestes **cinc solucions de virtualització destacades**:

### **VMware ESXi**

**VMware ESXi**, desenvolupat per [VMware](https://www.vmware.com/products/esxi.html), és una plataforma de virtualització destacada, reconeguda pel seu rendiment constant i una gran quantitat de característiques. Famosa en entorns empresarials, compta amb una impressionant gamma de capacitats, incloent la innovadora **vMotion** per a migracions en viu de VM sense interrupcions, el **Distributed Resource Scheduler (DRS)** per a l'optimització de recursos, i **High Availability (HA)** per garantir la tolerància a fallades en entorns crítics.

{{< youtube id="B_H3TJlbEiw" >}}

A més, VMware assegura als usuaris accés a una documentació completa i un suport robust per a ESXi, convertint-lo en una opció fiable per a organitzacions que volen millorar la seva infraestructura de virtualització.

### **Citrix XenServer**

**Citrix XenServer**, una plataforma de virtualització de codi obert, és reconeguda per la seva interfície fàcil d'usar i eines de gestió eficients. Destaca per característiques com **XenMotion** per a migracions suaus de VM i **XenCenter** per a la gestió centralitzada. Notablement, Citrix posa un gran èmfasi en solucions d'escriptori virtual (VDI), fent de **XenServer** una opció popular per a organitzacions que busquen implementar entorns VDI robustos.

{{< youtube id="X8A7YZLGxwM" >}}

Per a més informació i característiques detallades, pots explorar [Citrix XenServer](https://www.citrix.com/en-in/products/citrix-hypervisor/).


### **Hyper-V**

**Hyper-V de Microsoft** és una solució de virtualització robusta, integrant-se perfectament amb **Windows Server**. Ofereix una alternativa econòmica, especialment atractiva per a empreses profundament immerses en l'ecosistema Microsoft. Hyper-V ve reforçat amb característiques clau com **Hyper-V Replica**, que proporciona un mecanisme sòlid de recuperació davant desastres, i **Windows PowerShell**, que ajuda els entusiastes de l'automatització. Aquesta plataforma de virtualització és una excel·lent elecció per a organitzacions que busquen una integració fluida amb la seva infraestructura centrada en Windows.

{{< youtube id="Em7zAMMrd70" >}}

Per a més informació i característiques detallades, pots explorar [Microsoft Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-technology-overview).

### **Proxmox Virtual Environment (Proxmox VE)**

**Proxmox Virtual Environment (Proxmox VE)** ofereix una solució de virtualització innovadora, combinant de manera fluida dues tecnologies potents: **KVM (Kernel-based Virtual Machine)** per a un desplegament robust de màquines virtuals i **LXC (Linux Containers)** per a una contenidorització lleugera i eficient. Aquesta aproximació distintiva permet als usuaris aprofitar les capacitats tant de VMs com de contenidors en una plataforma única i unificada. Proxmox VE facilita la gestió amb la seva intuïtiva **interfície web de gestió** i reforça la fiabilitat amb suport per a **clústers**, assegurant **alta disponibilitat** dels recursos.

{{< youtube id="GMAvmHEWAMU" >}}

Per a més informació i característiques detallades, pots explorar [Proxmox VE](https://www.proxmox.com/proxmox-ve).

### **XCP-NG**

**XCP-NG**, una plataforma de virtualització de codi obert, es basa en la fundació de **XenServer** per oferir una alternativa completament de codi obert, equipada amb característiques similars a l'oferta propietària de Citrix. Destaca per la seva compatibilitat fluida amb càrregues de treball XenServer i compta amb una interfície web fàcil d'usar que simplifica la gestió de la virtualització. Es presenta com una opció atractiva per a organitzacions que busquen solucions de virtualització econòmiques, assegurant llibertat davant el bloqueig de proveïdors.

{{< youtube id="XLQp_jI5vNs" >}}

Per a una visió més detallada i accés a XCP-NG, pots visitar el [lloc web de XCP-NG](https://xcp-ng.org/).

## Comparació de Característiques

Comparem aquestes plataformes de virtualització basant-nos en característiques clau:

| Característica | VMware ESXi | Citrix XenServer | Hyper-V | Proxmox VE | XCP-NG |
|------------------------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| **Rendiment i Escalabilitat** | | | | | |
| Alt Rendiment | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| Escalabilitat | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| Llicència Requerida per Funcions Avançades | ✔️ | Algunes funcions | No | No | No |
| **Gestió i Facilitat d'Ús** | | | | | |
| Interfície Amigable | Corba d'aprenentatge | Amigable | Integració amb Windows | Amigable | Amigable |
| Eines Avançades de Gestió | ✔️ | ✖️ | Automatització PowerShell | Interfície Web | Interfície Web |
| **Llicències i Costos** | | | | | |
| Versió Gratuïta Disponible | Fora de producció (8.0 U3e) | Bàsic de codi obert | Inclòs amb Windows Server | Codi obert | Codi obert |
| Costos de Llicència | ✔️ | De pagament (Avançat) | Sense cost addicional | Sense cost addicional | Sense cost addicional |
| **Casos d'Ús** | | | | | |
| Grans Empreses | ✔️ | ✖️ | ✖️ | ✔️ | ✔️ |
| Solucions VDI | ✖️ | ✔️ | ✖️ | ✖️ | ✖️ |
| Entorns Centrats en Windows | ✖️ | ✖️ | ✔️ | ✖️ | ✖️ |
| Màquines Virtuals i Contenidors | ✖️ | ✖️ | ✖️ | ✔️ | ✔️ |
| Desplegaments Petits i Mitjans | ✖️ | ✔️ | ✖️ | ✖️ | ✔️ |


### **Rendiment i Escalabilitat**

Quan s'avaluen plataformes de virtualització, el **rendiment** i l'**escalabilitat** són consideracions crítiques. Vegem com cada una d'aquestes plataformes destaca en aquests aspectes:

- **VMware ESXi:** **VMware ESXi** és reconegut pel seu **rendiment excepcional** i **escalabilitat impressionant**. És una opció principal per a càrregues de treball intensives en recursos, gestionant sense esforç **grans clústers de servidors**. Per exemple, ESXi pot manejar eficaçment bases de dades, llocs web d'alt trànsit o aplicacions d'analítica de dades sense problemes.

- **Citrix XenServer:** XenServer ofereix un **rendiment sòlid** i **escalabilitat**, posicionant-se com una opció versàtil per a moltes aplicacions. Tot i que funciona bé en diversos escenaris, cal tenir en compte que algunes **funcions avançades poden requerir llicència**, cosa que pot afectar el cost global per a casos d'ús específics.

- **Hyper-V:** **Hyper-V** ofereix un **rendiment fiable**, especialment quan està **integrat amb entorns Windows**. Destaca en l'acollida de càrregues de treball exigents, fent-lo adequat per a empreses molt invertides en tecnologies Microsoft. No obstant això, cal mencionar que, en certs escenaris, pot tenir **limitacions** en comparació amb VMware ESXi.

- **Proxmox VE:** Proxmox VE impressiona pel seu **rendiment robust**, especialment en el context de màquines virtuals. La combinació única de **tecnologies KVM i LXC** ofereix un equilibri harmoniós entre **flexibilitat** i **eficiència**. Això fa que Proxmox VE sigui una opció atractiva per a organitzacions que busquen una solució de virtualització versàtil que s'adapti a una varietat de càrregues de treball.

- **XCP-NG:** XCP-NG demostra ser un **bon rendiment** en l'àmbit de la virtualització. No només ofereix un rendiment notable sinó que també serveix com una **alternativa econòmica** a Citrix XenServer. Brilla en **desplegaments petits i mitjans**, proporcionant a les organitzacions una solució de codi obert i econòmica que no compromet el rendiment.

En resum, cada plataforma de virtualització destaca de manera diferent pel que fa a rendiment i escalabilitat, adaptant-se a diverses necessitats i càrregues de treball organitzatives.

## Límits actuals del cicle de vida

Els noms dels productes i els models de suport han canviat des que es va publicar aquesta comparació. Considera la taula antiga de funcions com a context històric. Abans de prendre una decisió de producció, confirma la versió exacta, la subscripció, la compatibilitat del maquinari i el suport dels sistemes convidats.

| Plataforma | Documentació actual comprovada | Límit de planificació |
|---|---|---|
| **VMware ESXi** | Les referències VMware existents descriuen les funcions d'ESXi i vSphere | Abans de renovar o migrar, confirma el nom actual del producte Broadcom, els drets d'ús i la matriu de suport |
| **XenServer** | La [documentació de XenServer](https://docs.xenserver.com/us/en/xenserver/8/technical-overview/faq.html) identifica XenServer 8.4 i indica suport fins al novembre de 2028 | Consulta la HCL i la llista de convidats compatibles. XenServer 8.4 és un flux d'actualització, no una LTSR de Citrix Virtual Apps and Desktops |
| **Hyper-V** | La [documentació de Microsoft Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/overview?pivots=windows-server) cobreix Windows Server 2025, 2022, 2019 i 2016 | Alinea la versió de l'amfitrió, la llicència de Windows Server, el disseny del clúster i els serveis d'integració del convidat |
| **Proxmox VE** | [Proxmox VE 9.2](https://www.proxmox.com/en/about/company-details/press-releases/proxmox-virtual-environment-9-2) és la versió actual esmentada aquí | Abans d'actualitzar, comprova la ruta d'actualització, el nivell del repositori, el suport del maquinari i la versió del servidor de còpies de seguretat |
| **XCP-ng** | Aquest article manté el context original d'XCP-ng i l'enllaç oficial del projecte | Abans de moure càrregues de treball, verifica la versió actual, el suport de Xen Orchestra i la ruta de conversió |

Aquestes entrades descriuen l'**estat de la documentació**, no una classificació del rendiment. Les pàgines de versió dels proveïdors descriuen les funcions compatibles. No prediuen el rendiment, la latència ni el temps de recuperació de la teva càrrega de treball.
## Límits de migració entre Xen i ESXi

Moure una VM entre hipervisors és un **projecte de conversió**, no una còpia de fitxers. La documentació de XenServer descriu la importació i exportació OVF per a càrregues VMware i Hyper-V. El resultat encara requereix revisar els controladors del convidat, provar l'arrencada, la xarxa i l'aplicació, i preparar un pla de reversió.

| Aspecte de la migració | Comprova-ho abans del canvi |
|---|---|
| **Format del disc** | Converteix els discos virtuals amb una eina verificada i conserva l'origen fins al final de la validació |
| **Controladors del convidat** | Elimina les eines obsoletes i instal·la les eines de convidat de la plataforma de destinació |
| **Mode d'arrencada** | Alinea BIOS o UEFI i confirma l'ordre dels discos d'arrencada |
| **Identitat de xarxa** | Prepara una adreça MAC nova o reserva amb cura la identitat anterior |
| **Llicències** | Torna a comprovar les condicions de llicència del sistema operatiu, les aplicacions i el maquinari virtual |
| **Còpies de seguretat** | Restaura una VM convertida en un entorn aïllat abans del canvi a producció |

Les funcions de migració en directe depenen de la plataforma. L'emmagatzematge compartit, la compatibilitat de CPU, el disseny dels commutadors virtuals i les llicències de gestió també afecten els límits. Exportar una VM demostra que el paquet és portable. No demostra que l'aplicació es pugui recuperar.
## Llista de verificació per decidir la virtualització

Registra aquestes dades abans de triar una plataforma:

- **Càrrega de treball:** sistemes operatius convidats, bases de dades, dispositius GPU, contenidors i disponibilitat necessària.
- **Emmagatzematge:** discos locals, NFS, SMB, iSCSI, Fibre Channel, instantànies i destinacions de còpia de seguretat.
- **Operacions:** interfície de gestió, eines d'automatització, supervisió, finestra de pedaços i habilitats dels operadors.
- **Suport:** versió actual, llista de compatibilitat del maquinari, suport dels convidats, llicències i via d'escalada.
- **Recuperació:** mètode de restauració, temps previst, ordre de dependències i reversió provada.

***Tria la plataforma amb la ruta de recuperació provada més clara per a les teves càrregues de treball.***

### **Gestió i Facilitat d'Ús**

La gestió eficient i la facilitat d'ús tenen un paper fonamental en l'àmbit de la virtualització. Aquí teniu una mirada més propera a com cada plataforma facilita l'administració d'entorns virtuals:

- **VMware ESXi:** Tot i que **VMware ESXi** ofereix **eines de gestió completes**, té una **corba d'aprenentatge** per als nous usuaris. No obstant això, VMware afronta aquest repte amb **vCenter Server**, una solució que **millora significativament les capacitats de gestió**. Aquesta plataforma de gestió centralitzada simplifica tasques com la provisió de VM, la supervisió i l'assignació de recursos, fent-la indispensable per a desplegaments grans.

- **Citrix XenServer:** **XenCenter** de Citrix destaca per la seva **interfície amigable**, que simplifica molt el procés de configuració i gestió d'entorns virtuals. Els administradors, tant experimentats com nous en virtualització, poden navegar i realitzar tasques fàcilment, fent de XenServer una opció atractiva per a qui prioritza la facilitat d'ús.

- **Hyper-V:** **Hyper-V** destaca en **entorns centrats en Windows**, gràcies a la seva **integració fluida amb Windows Server**. Aquesta integració simplifica les tasques de gestió, permetent als administradors utilitzar eines i fluxos de treball familiars. A més, l'**automatització amb PowerShell** és un recurs potent per als administradors, permetent automatitzar tasques rutinàries i mantenir l'eficiència.

- **Proxmox VE:** **Proxmox VE** introdueix una **interfície de gestió web** que destaca per la seva **intuitivitat** i **accessibilitat**. Aquesta interfície simplifica la gestió tant de **VMs com de contenidors**, oferint una solució unificada per gestionar càrregues de treball diverses. Tant si superviseu una sola VM com si orquestreu un entorn containeritzat, l'enfocament amigable de Proxmox VE fa que la gestió sigui senzilla.

- **XCP-NG:** **XCP-NG** s'alinea amb la facilitat d'ús proporcionant una **interfície web** que recorda XenCenter. Aquesta interfície ajuda els administradors a **navegar i configurar entorns virtuals** sense esforç. El seu disseny familiar assegura una transició suau per a qui ja està acostumat a l'oferta de Citrix, fent-la una opció sense complicacions per gestionar recursos virtualitzats.

En resum, cada plataforma de virtualització ofereix el seu propi enfocament a la gestió i facilitat d'ús, adaptant-se a administradors amb diferents nivells d'experiència i preferències.

### **Llicències i Costos**

Entendre els aspectes financers de les plataformes de virtualització és essencial per prendre decisions informades. Aquí teniu un desglossament de les llicències i costos associats a cada plataforma:

- **VMware ESXi:** Les [notes d’ESXi 8.0 Update 3e](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/release-notes/esxi-update-and-patch-release-notes/vsphere-esxi-80u3e-release-notes.html) descriuen un **vSphere Hypervisor gratuït** per a entorns fora de producció. Broadcom no proporciona suport per a aquesta edició. Gestiona cada amfitrió amb el Host Client. L’edició gratuïta no es connecta al vCenter i admet fins a vuit vCPU per màquina virtual. Si necessites gestió centralitzada, màquines virtuals més grans o suport del proveïdor, confirma la llicència de pagament aplicable i el preu. Les funcions avançades i el suport encareixen els desplegaments grans.

- **Citrix XenServer:** Citrix ofereix un enfocament de dos nivells. L'**edició de codi obert** de XenServer proporciona **funcions bàsiques sense cost**, cosa que la fa una opció atractiva per a usuaris amb pressupost limitat. D'altra banda, Citrix ofereix una **versió de pagament** que desbloqueja funcions addicionals i accés a **serveis professionals de suport**. Les organitzacions poden triar l'edició que s'ajusti als seus requisits i limitacions pressupostàries.

- **Hyper-V:** **Hyper-V** és una opció rendible per a organitzacions ja integrades en l'ecosistema Microsoft. Ve **inclòs amb les llicències de Windows Server**, eliminant la necessitat de pagar llicències de virtualització separades. Aquesta integració simplifica els costos en entorns centrats en Windows, millorant l'eficiència global de costos.

- **Proxmox VE:** Proxmox VE adopta un **model de codi obert**, fent-lo **gratuit per a tots els usuaris**. Aquest enfocament s'alinea amb el compromís de la plataforma amb la virtualització oberta i accessible. No obstant això, per a empreses que busquen **suport addicional** i assistència, Proxmox ofereix **subscripcions de suport opcionals**. Aquestes subscripcions poden ser valuoses per a organitzacions que volen orientació professional mantenint la plataforma bàsica gratuïta.

- **XCP-NG:** XCP-NG és una solució de virtualització **totalment de codi obert i gratuïta**, que posa èmfasi en l'accessibilitat i l'economia. És una excel·lent opció per a organitzacions que busquen capacitats robustes de virtualització sense la càrrega dels costos de llicència. La naturalesa de codi obert d'XCP-NG assegura una transparència completa en termes de despeses.

En resum, les llicències i els costos associats a aquestes plataformes de virtualització varien, permetent a les organitzacions triar l'opció que millor s'adapti a les seves limitacions financeres i requisits.

## **Casos d'ús**

Determinar la plataforma de virtualització adequada depèn dels requisits i objectius únics de la vostra organització. Aquí teniu una exploració detallada dels casos d'ús ideals per a cadascuna d'aquestes solucions de virtualització:

- **VMware ESXi:** Dissenyat per a **grans empreses**, VMware ESXi destaca en escenaris que requereixen **rendiment excel·lent**, un conjunt ampli de **funcions avançades** i capacitat financera per a llicències. És l'opció preferida per a organitzacions amb grans necessitats de recursos, demandes d'alta disponibilitat i entorns de virtualització complexos.

- **Citrix XenServer:** XenServer de Citrix sobresurt quan les organitzacions prioritzen **solucions d'infraestructura de desktop virtual (VDI)**. La seva força rau en la **simplicitat d'ús** i les **eines de gestió eficients**. Si el vostre enfocament és proporcionar serveis de desktop remot o suportar molts desktops virtuals, XenServer és una elecció estratègica.

- **Hyper-V:** Hyper-V de Microsoft és la millor opció per a empreses profundament integrades en l'**ecosistema tecnològic de Microsoft**. Ofereix una solució de virtualització rendible ja que ve empaquetada amb les **llicències de Windows Server**. Això la fa especialment atractiva per a organitzacions que depenen molt dels productes i serveis de Microsoft.

- **Proxmox VE:** Proxmox VE emergeix com una solució versàtil, adreçada a entorns que requereixen tant **màquines virtuals (VM) com contenidors**. La seva característica principal és la **interfície fàcil d'usar**, fent-la accessible per a administradors amb diferents nivells d'experiència. Proxmox VE s'adapta a organitzacions que busquen flexibilitat i eficiència en la gestió de càrregues de treball diverses.

- **XCP-NG:** XCP-NG representa una opció atractiva per a aquells que busquen una **alternativa de codi obert** amb un rendiment notable. La seva **compatibilitat amb càrregues de treball de XenServer** assegura una transició suau per a organitzacions que volen migrar sense quedar lligades a un proveïdor. XCP-NG és adequat per a desplegaments petits i mitjans que prioritzen tant l'eficiència de costos com la funcionalitat.

En essència, l'elecció d'una plataforma de virtualització hauria d'ajustar-se estretament a les necessitats específiques de la vostra organització, ja sigui en rendiment, simplicitat, consideracions pressupostàries o flexibilitat.

## Llista per seleccionar una plataforma el 2026

La primera decisió és el suport i les llicències, no el nombre de funcions. Abans del desplegament, confirma la ruta actual de versions, la llista de compatibilitat del maquinari, la integració de còpies de seguretat, l'accés de gestió i el pla de sortida.

Fes servir aquestes preguntes per reduir les opcions:

- Necessites integració amb convidats Windows, flexibilitat Linux o totes dues coses?
- La plataforma admet la CPU, el controlador d'emmagatzematge, l'adaptador de xarxa i els dispositius passthrough?
- Com aplicaràs pedaços als amfitrions sense perdre l'accés de gestió?
- Com restauraràs un convidat en un altre maquinari?
- Què passa quan venç una subscripció, una llicència o un contracte de suport del proveïdor?

Proxmox VE publica guies d'administració per a la versió actual. Microsoft manté la [documentació de Hyper-V](https://learn.microsoft.com/en-us/virtualization/hyper-v-on-windows/). Consulta la documentació VMware al portal de suport actual de Broadcom, perquè els noms dels productes, l'accés a les descàrregues i les vies de llicència van canviar després de l'adquisició. Considera històriques les taules antigues de proves si no indiquen el maquinari, el convidat, l'emmagatzematge i la càrrega de treball.

## **Conclusió**

En el món de la virtualització, on competeixen **VMware ESXi**, **Citrix XenServer**, **Hyper-V**, **Proxmox VE** i **XCP-NG**, no hi ha un campió universal. Cada plataforma aporta les seves fortaleses i limitacions úniques, fent que l'elecció depengui profundament de les demandes específiques.

Per arribar a la selecció òptima, és imprescindible realitzar una anàlisi exhaustiva dels requisits de la vostra organització. Considereu factors com les **expectatives de rendiment**, les **limitacions pressupostàries**, la **integració amb tecnologies existents** i les **interfaces de gestió preferides**. Només a través d'aquesta avaluació diligent podreu identificar la solució de virtualització que millor s'alineï amb les vostres aspiracions i necessitats operatives.

Recordeu que el panorama de la virtualització és dinàmic, i el que serveix per a una organització pot no encaixar en una altra. No és només una batalla de plataformes, sinó una alineació estratègica de la tecnologia amb els vostres objectius i circumstàncies particulars. Trieu amb saviesa, i el vostre camí en la virtualització serà una base sòlida per als vostres esforços informàtics.

Per a documentació detallada i descàrregues d'aquestes plataformes de virtualització, visiteu els seus llocs web respectius:

- [VMware ESXi](https://www.vmware.com/products/esxi.html)
- [Citrix XenServer](https://www.citrix.com/en-in/products/citrix-hypervisor/)
- [Hyper-V](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/hyper-v-technology-overview)
- [Proxmox VE](https://www.proxmox.com/proxmox-ve)
- [XCP-NG](https://xcp-ng.org/)

## Referències

- [Documentació de VMware ESXi](https://docs.vmware.com/en/VMware-vSphere/index.html)
- [Documentació de Citrix XenServer](https://docs.citrix.com/en-us/citrix-hypervisor.html)
- [Documentació de Microsoft Hyper-V](https://docs.microsoft.com/en-us/virtualization/hyper-v-on-windows/)
- [Documentació de Proxmox VE](https://pve.proxmox.com/wiki/Main_Page)
- [Documentació de XCP-NG](https://xcp-ng.org/docs/)
