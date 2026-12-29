---
title: "Group Policy Objects (GPOs): una guia per al control de Windows"
date: 2023-06-11
toc: true
draft: false
description: "Què és un GPO de Windows, com s’aplica a usuaris i ordinadors i com verificar-ne el resultat amb GPResult."
genre:
- Gestió de Xarxes
- Objectes de Política de Grup
- GPOs
- Administració de Windows
- Infraestructura IT
- Seguretat de Xarxa
- Active Directory
- Gestió de Configuració
- Gestió de Política de Grup
- Optimització de Xarxa
tags:
- GPOs
- Objectes de Política de Grup
- Gestió de Xarxes
- Administració de Windows
- Active Directory
- Gestió de Configuració
- Seguretat de Xarxa
- Gestió de Política de Grup
- Optimització de Xarxa
- Infraestructura IT
- Gestió Eficaç de Xarxes
- Optimitzant la Configuració de Xarxa
- Polítiques de Seguretat Millorades
- simplificant les Operacions
- Millors Pràctiques de Política de Grup
- Resolució de Problemes amb GPOs
- Jerarquia i Herència dels GPOs
- Consola de Gestió de Política de Grup
- Eines de Gestió de Xarxa
- Consells per a la Resolució de Problemes amb GPOs
cover: /img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp
coverAlt: Una imatge d'estil simbòlic que il·lustra una xarxa d'engranatges interconnectats, simbolitzant la gestió i optimització eficient de la xarxa.
coverCaption: 'Desbloqueja el Poder dels GPOs: simplifica la Gestió de la teva Xarxa Avui!'
lastmod: 2026-12-29
---
## GPO 101: Tot el que Necessites Saber sobre els Objectes de Política de Grup

**Un objecte de política de grup (GPO)** és un conjunt de paràmetres de política de Windows que gestiones de manera centralitzada als **Serveis de domini de l'Active Directory (AD DS)**. Com apliques un paràmetre d'escriptori a un usuari i un paràmetre del tallafoc a un ordinador? Enllaça cada GPO allà on es troba el compte de destinació. L'exemple pilot següent mostra com comprovar tots dos resultats amb `gpresult`.

{{< youtube id="rEhTzP-ScBo" >}}

### Què són els GPOs i Com Funcionen?

Un GPO de domini té dues seccions. **Configuració de l'ordinador** gestiona els paràmetres del dispositiu, com ara les regles del tallafoc, i normalment es processa a l'arrencada. **Configuració de l'usuari** gestiona els paràmetres de l'usuari que ha iniciat sessió, com ara el comportament de l'escriptori, i normalment es processa a l'inici de sessió. Windows també actualitza en segon pla les polítiques aplicables. Amb el processament predeterminat, el compte d'ordinador i el compte d'usuari tenen cadascun un àmbit propi segons la seva ubicació a l'Active Directory.

#### Exemple pràctic: aplicar polítiques a un usuari i a un ordinador

En un domini de prova, posa el compte d'usuari `ana` a `OU=PilotUsers` i el compte de l'ordinador unit al domini `PC-01` a `OU=PilotComputers`. Deixa desactivat el processament de bucle invertit i comprova que tots dos enllaços estiguin habilitats i que els comptes previstos superin els filtres.

1. A la **Consola de gestió de polítiques de grup (GPMC)**, enllaça `Pilot-User` a `OU=PilotUsers`. A **Configuració de l'usuari**, habilita el paràmetre que treu Executa del menú Inici.
2. Enllaça `Pilot-Computer` a `OU=PilotComputers`. A **Configuració de l'ordinador**, activa el tallafoc de Windows per al perfil de domini.
3. Reinicia `PC-01` i inicia sessió com a `ana`. Executa `gpresult /scope user /r` a la sessió de l'Ana. En un símbol del sistema amb privilegis elevats a `PC-01`, executa `gpresult /scope computer /r`. Cerca `Pilot-User` als resultats de l'usuari i `Pilot-Computer` als resultats de l'ordinador.

Si un usuari de fora de `PilotUsers` inicia sessió a `PC-01`, el GPO de l'ordinador es continua aplicant. Si l'Ana inicia sessió en un ordinador del domini de fora de `PilotComputers` que compleix els requisits, continua rebent el GPO de l'usuari. En dispositius compartits, com ara quioscos, el [processament de bucle invertit](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing#loopback-processing-mode) és una excepció. En mode de combinació, Windows també fa servir la llista de GPO de l'ordinador per determinar els paràmetres d'usuari. En mode de substitució, la fa servir en lloc de la llista de l'usuari.

Els GPOs ofereixen una configurabilitat extensa, permetent als administradors definir configuracions en diverses àrees, com ara:

1. **Polítiques de seguretat**. Fes servir els GPO per configurar el tallafoc de Windows, l'assignació de drets d'usuari i les opcions de seguretat.

2. **Instal·lació i Configuració de Programari**: Els GPOs faciliten la instal·lació i configuració automatitzada de paquets de programari als ordinadors destinataris. Els administradors poden definir GPOs que especifiquin quines aplicacions de programari s'han de desplegar i instal·lar automàticament als ordinadors dins del domini. Aquesta capacitat simplifica les tasques de gestió de programari i assegura configuracions de programari coherents a tota la xarxa.

3. **Configuracions d'Escritori**: Els GPOs permeten als administradors definir i aplicar configuracions d'escriptori als ordinadors en xarxa. Aquestes configuracions poden incloure fons d'escriptori, configuracions de protector de pantalla, preferències de la barra de tasques i altres aspectes visuals o funcionals de l'entorn d'escriptori. Utilitzant els GPOs per a configuracions d'escriptori, les organitzacions poden mantenir una experiència d'usuari estandarditzada a tots els seus ordinadors en xarxa.

4. **Scripts d'Inici de Sessió**: Els GPOs es poden utilitzar per executar scripts d'inici de sessió, que són conjunts d'instruccions que s'executen quan un usuari inicia sessió al seu ordinador. Els scripts d'inici de sessió poden realitzar diverses accions, com mapar unitats de xarxa, connectar-se a recursos de xarxa, executar ordres o configurar configuracions específiques d'usuari. Això permet als administradors automatitzar tasques i configuracions específiques d'usuari durant el procés d'inici de sessió.

La versatilitat i potència dels GPOs els converteixen en una eina vital per a una gestió eficient de xarxa, aplicació coherent de polítiques i administració simplificada. Per explorar més els GPOs i aprendre a aprofitar-los eficaçment, pots consultar la [documentació oficial de Microsoft sobre Política de Grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).

### Beneficis d'Utilitzar els GPOs

**Els Objectes de Política de Grup (GPOs)** ofereixen nombrosos avantatges quan es tracta de gestionar i configurar configuracions dins de la teva xarxa. Aquí tens alguns dels beneficis clau:

1. **Gestió i Configuració Centralitzada**: Els GPOs et permeten gestionar i configurar de manera centralitzada la configuració per a grups d'ordinadors o usuaris a la teva xarxa. Aquest enfocament centralitzat simplifica l'administració i estalvia temps i esforç, especialment en xarxes grans. En lloc de configurar manualment la configuració a cada ordinador o compte d'usuari, pots definir les polítiques una vegada i que s'apliquin automàticament als destinataris rellevants.

2. **Aplicació Consistent de Polítiques**: Amb els GPOs, pots aplicar polítiques i configuracions de manera consistent a tota la teva xarxa. Definint polítiques a nivell de domini o d'unitat organitzativa, pots assegurar que tots els ordinadors i usuaris compleixin amb les configuracions especificades. Aquesta coherència millora la seguretat i redueix el risc de vulnerabilitats o configuracions errònies que poden conduir a fallades de seguretat o problemes operatius.

3. **Automatització de tasques de gestió de xarxa**: Els GPO permeten l'automatització de diverses tasques de gestió de xarxa, simplificant les operacions i assegurant la coherència. Per exemple, pots utilitzar els GPO per automatitzar la **instal·lació i configuració de programari**, permetent desplegar paquets de programari als ordinadors destinataris sense intervenció manual. També pots aplicar **configuracions d'escriptori** com el fons de pantalla, el protector de pantalla i les opcions de seguretat a tota la xarxa. Els GPO també permeten l'execució de **scripts d'inici de sessió** que realitzen accions específiques quan els usuaris inicien sessió, com mapar unitats de xarxa o executar ordres personalitzades.

Utilitzant el poder dels GPO, pots aconseguir una gestió eficient, una aplicació coherent de les polítiques i una automatització simplificada de les tasques de gestió de xarxa. Això finalment condueix a una major productivitat, seguretat i estabilitat dins del teu entorn de xarxa.

Per aprendre més sobre els GPO i les seves capacitats, pots consultar la [documentació oficial de Microsoft sobre Group Policy](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).


### Jerarquia i herència dels GPO

Windows processa les polítiques de grup en aquest ordre predeterminat. **Política local → lloc → domini → OU pare → OU filla**. Una **unitat organitzativa (OU)** és un contenidor de l'Active Directory que conté objectes, com ara comptes d'usuari i d'ordinador. El GPO s'emmagatzema al domini. Els enllaços determinen on Windows el té en compte per aplicar-lo.

Per exemple, si enllaces un GPO a l'OU `Marketing`, els comptes que compleixen els requisits de l'OU filla `Design` normalment l'hereten. Si un GPO enllaçat a `Design` configura el mateix paràmetre, normalment té prioritat el GPO de l'OU filla. Un **enllaç forçat** o el **bloqueig de l'herència** canvien aquestes regles. Els filtres de seguretat i WMI restringeixen encara més els comptes als quals s'aplica el GPO enllaçat.

Consulta la [guia de Microsoft sobre el processament de polítiques de grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) per veure l'ordre de prioritat i les excepcions.


### Consola de Gestió de Polítiques de Grup (GPMC)
La **Consola de Gestió de Polítiques de Grup (GPMC)** és una eina potent que facilita la gestió dels **Group Policy Objects (GPO)** a la teva xarxa. Proporciona una interfície gràfica fàcil d'utilitzar per crear, editar i gestionar els GPO de manera eficient.

Amb la GPMC, pots realitzar diverses tasques relacionades amb la gestió dels GPO, incloent:

1. **Visualitzar i gestionar la jerarquia dels GPO**: La GPMC et permet visualitzar i navegar per la jerarquia dels GPO a la teva xarxa. Pots entendre fàcilment la relació entre diferents GPO i el seu enllaç amb les **Unitats Organitzatives (OUs)**.
2. **Crear i editar GPO**: La GPMC ofereix opcions intuïtives per crear nous GPO. Per exemple, pots fer clic dret sobre una OU i seleccionar "Crear un GPO en aquest domini i enllaçar-lo aquí." Això et permet associar fàcilment els GPO amb OUs específiques. Un cop creats, pots editar els GPO seleccionant-los a la GPMC i fent clic al botó "Editar."
3. **Enllaçar GPO a OUs**: La GPMC permet enllaçar GPO a OUs específiques, assegurant que les polítiques i configuracions definides als GPO s'apliquin als ordinadors i usuaris corresponents dins d'aquestes OUs. Aquest mecanisme d'enllaç ajuda a implementar configuracions dirigides per a diferents grups a la teva xarxa.
4. **Visualitzar l'estat i les configuracions dels GPO**: La GPMC proporciona informació completa sobre l'estat i les configuracions dels teus GPO. Pots comprovar fàcilment les polítiques aplicades, les configuracions i els detalls d'herència per a cada GPO. Aquesta visibilitat et permet validar i resoldre problemes en el desplegament dels GPO de manera efectiva.
5. **Delegar tasques de gestió dels GPO**: La GPMC suporta la delegació de tasques de gestió dels GPO a altres administradors. Aquesta funcionalitat et permet distribuir responsabilitats i simplificar els processos de gestió dels GPO dins de la teva organització.

Instal·la la GPMC com a característica de Windows Server o amb les **eines d'administració remota del servidor (RSAT)** en un client Windows compatible. Consulta la [guia de Microsoft per instal·lar i administrar la GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).


### Creació i edició de GPO
Crear i editar **Group Policy Objects (GPO)** és un procés relativament senzill utilitzant la **Consola de Gestió de Polítiques de Grup (GPMC)**. Per crear un nou GPO, simplement fes clic dret sobre la OU on vols enllaçar el GPO i selecciona "Crear un GPO en aquest domini i enllaçar-lo aquí." Després pots donar un nom al GPO i configurar les seves opcions.
Per exemple, enllaça un GPO de tallafoc a una OU de prova que contingui comptes d'ordinador. Ajusta les opcions del tallafoc a **Configuració de l'ordinador** i comprova el resultat en un ordinador pilot abans d'ampliar l'àmbit de l'enllaç.

Per editar un GPO, simplement selecciones el GPO al GPMC i fas clic al botó "Editar". Això obrirà l'**Editor de Directives de Grup**, que et permet configurar els paràmetres del GPO. Dins de l'Editor de Directives de Grup, pots navegar per diferents categories de polítiques i modificar-ne els paràmetres segons les teves necessitats.
Per exemple, suposem que tens un GPO existent que defineix la configuració de l'escriptori per a un grup d'usuaris. Pots seleccionar el GPO al GPMC, fer clic al botó "Editar" i després navegar a la secció "Configuració d'Usuari" dins de l'Editor de Directives de Grup. Des d'allà, pots modificar diversos paràmetres relacionats amb l'entorn d'escriptori, com ara el fons de pantalla, el protector de pantalla o la redirecció de carpetes.

Quan crees i edites GPOs, és important seguir les **millors pràctiques** per assegurar que els teus GPOs siguin efectius i eficients. Això inclou **provar els GPOs** en un entorn no productiu abans de desplegar-los a la teva xarxa, i **documentar les configuracions dels teus GPOs** per a futures consultes. Seguir aquestes pràctiques ajuda a minimitzar el risc de conseqüències no desitjades i assegura que els teus GPOs s'ajustin als requisits de la teva xarxa.

Per a informació més detallada sobre la creació i edició de GPOs, pots consultar la [documentació oficial de Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).

### Configuracions i paràmetres comuns dels GPO

Pel que fa als **Objectes de Directiva de Grup (GPOs)**, hi ha molts paràmetres i configuracions que es poden utilitzar per gestionar i controlar la teva xarxa. Aquí tens alguns dels paràmetres i configuracions més comuns:

- **Polítiques de seguretat**. Fes servir els GPO per configurar el tallafoc de Windows, l'assignació de drets d'usuari i les opcions de seguretat.

- **Instal·lació i configuració de programari**: Els GPOs proporcionen un mecanisme potent per a **desplegar aplicacions** i **configurar paràmetres d'aplicacions** als ordinadors de la xarxa. Pots utilitzar els GPOs per instal·lar automàticament paquets de programari, personalitzar la configuració d'aplicacions i assegurar configuracions de programari coherents a tota la xarxa. Per exemple, pots desplegar eines de productivitat com Microsoft Office o aplicacions específiques de negoci per a la teva organització.

- **Configuració de l'escriptori**: Amb els GPOs, pots definir i aplicar **configuracions d'escriptori** als ordinadors de la xarxa. Això inclou configurar el fons d'escriptori, el protector de pantalla, les preferències de la barra de tasques i més. Aplicant configuracions d'escriptori estandarditzades, pots garantir una experiència d'usuari consistent i mantenir una cohesió visual a tota l'organització.

- **Scripts d'inici de sessió**: Els GPOs permeten l'execució d'**scripts d'inici de sessió** quan els usuaris inicien sessió als seus ordinadors. Aquests scripts poden realitzar diverses accions, com mapar unitats de xarxa, connectar-se a recursos, executar ordres o configurar paràmetres específics d'usuari. Els scripts d'inici de sessió automatitzen tasques repetitives i permeten personalitzar l'entorn d'usuari durant l'inici de sessió.

- **Paràmetres de Microsoft Edge**. Fes servir les plantilles administratives d'Edge per gestionar opcions com ara la pàgina d'inici i la configuració del servidor intermediari. Consulta la [guia de Microsoft per configurar Edge amb polítiques de grup](https://learn.microsoft.com/en-us/deployedge/configure-microsoft-edge).

- **Configuració de Windows Update**: Els GPOs permeten configurar la **configuració de Windows Update** als ordinadors de la xarxa. Pots especificar polítiques d'actualització automàtica, programar instal·lacions d'actualitzacions i controlar el comportament de les actualitzacions. Això assegura que els ordinadors de la teva xarxa estiguin actualitzats amb els últims pegats de seguretat i actualitzacions de funcionalitats.

Microsoft documenta com l'[àmbit i el filtratge de les polítiques de grup](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope) determinen a qui s'apliquen aquests paràmetres.

Utilitzant el poder dels GPOs i personalitzant aquests paràmetres per adaptar-los als objectius de la teva organització, pots establir un entorn de xarxa ben gestionat i controlat, adaptat als teus requisits específics.

### Resolució de problemes amb GPOs

Comença per l'ordinador i l'usuari afectats. Els resultats mostren quines polítiques ha aplicat Windows a la sessió i al dispositiu.

- **Hi falta un GPO**. Executa `gpresult /scope user /r` a la sessió de l'usuari afectat. Per a la política d'ordinador, executa `gpresult /scope computer /r` en un símbol del sistema amb privilegis elevats al dispositiu afectat. Si no hi apareix el GPO, comprova l'OU del compte, l'estat de l'enllaç, la secció corresponent del GPO i els filtres de seguretat o WMI.
- **Preval un paràmetre incorrecte**. Fes servir un informe HTML de GPResult per identificar el paràmetre efectiu i el GPO que té prioritat. A la GPMC, **Resultats de la política de grup** mostra els resultats observats i **Modelització de la política de grup** simula els canvis proposats.
- **Els resultats difereixen entre controladors de domini**. Comprova la rèplica del contenidor del GPO a l'Active Directory i la rèplica dels seus fitxers a SYSVOL.

Fes servir la [guia de resolució de problemes amb GPResult](/articles/gpresult-troubleshoot-group-policy/) per generar un informe HTML i interpretar les polítiques absents o denegades. Per comparar els informes abans i després de cada canvi, segueix la [pràctica de GPResult en una sola OU de prova](/articles/group-policy-not-applying-gpresult/).

Segueix la [guia de Microsoft per resoldre problemes de polítiques de grup](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) per obtenir l'informe de GPResult i revisar el registre d'esdeveniments de les polítiques de grup. La [referència de l'ordre `gpresult`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) enumera les opcions de l'informe.

### Millors pràctiques per a la gestió de GPO

Per maximitzar l'eficàcia i eficiència dels vostres **Objectes de Política de Grup (GPO)**, cal seguir les **millors pràctiques per a la gestió de GPO**. Seguint aquestes pràctiques, podeu assegurar el funcionament fluid de les vostres **tasques de gestió de xarxa**. Aquí teniu algunes pràctiques recomanades:

- **Proveu els GPO en un entorn no productiu**: Abans de desplegar els GPO a la vostra xarxa de producció, cal **provar-los en un entorn no productiu**. Això us permet identificar i corregir possibles problemes o conflictes abans que afectin la xarxa en viu.

- **Documenteu les configuracions dels GPO**: **Documentar les configuracions dels vostres GPO** és essencial per a futures consultes i resolució de problemes. Aquesta documentació hauria d'incloure detalls com el **propòsit del GPO**, les seves **configuracions** i qualsevol **dependència o requisit**.

- **Utilitzeu noms descriptius**: Assigneu **noms descriptius i significatius** als vostres GPO. Noms clars i intuïtius faciliten identificar el propòsit o la funció de cada GPO, especialment quan gestioneu molts GPO a la vostra xarxa.

- **Limita l'àmbit amb filtres**. L'enllaç d'un GPO defineix l'àmbit inicial. El filtratge de seguretat restringeix els usuaris o ordinadors segons els permisos. El filtratge WMI avalua les condicions a l'ordinador de destinació.

- **Eviteu la sobrecomplicació dels GPO**: Tot i que els GPO ofereixen gran flexibilitat, és important **evitar sobrecomplicar-los**. Incloure massa configuracions en un sol GPO pot dificultar-ne la gestió i la resolució de problemes. En canvi, considereu crear GPO separats per a diferents propòsits o configuracions, mantenint cada GPO centrat en un conjunt específic de configuracions.

Implementant aquestes millors pràctiques, podeu optimitzar la gestió dels vostres GPO, simplificar les tasques de configuració de xarxa i garantir un funcionament consistent i eficient de la vostra xarxa.

Per a més orientació sobre les millors pràctiques en la gestió de GPO, podeu consultar la **documentació oficial de Microsoft sobre la gestió de Group Policy**. Aquest recurs proporciona informació detallada i recomanacions per ajudar-vos a gestionar eficaçment els GPO a la vostra xarxa.

## Conclusió

{{< figure src="gpo-hierarchy-inheritance-active-directory.webp" alt="Diagrama que mostra la jerarquia i herència dels GPOs dins d'un domini d'Active Directory, des dels GPOs a nivell de domini fins als GPOs d'unitats organitzatives" >}}

Per concloure, els **Objectes de Política de Grup (GPO)** ofereixen beneficis importants en la gestió i configuració de paràmetres dins d'una xarxa Windows. Utilitzant la jerarquia i herència dels GPO, la Consola de Gestió de Polítiques de Grup (GPMC) i seguint les millors pràctiques, podeu gestionar eficaçment els GPO i mantenir la coherència a tota la xarxa.

Els GPO proporcionen un control centralitzat sobre aspectes crítics com les **polítiques de seguretat**, les **instal·lacions de programari** i les **configuracions d'escriptori**. Aquest nivell de control ajuda a aplicar configuracions estandarditzades, millorar la seguretat i simplificar les tasques de gestió de xarxa.

Tria l'enllaç segons la ubicació del compte de destinació. Amb el processament predeterminat, fes servir l'OU del compte d'ordinador per als paràmetres del dispositiu i l'OU del compte d'usuari per als paràmetres d'usuari. Comprova tots dos resultats en un ordinador pilot abans d'aplicar els GPO a més comptes.

La **Consola de Gestió de Polítiques de Grup (GPMC)** és una eina potent que facilita la gestió i administració dels GPO. Proporciona una interfície completa per crear, editar i enllaçar GPO als contenidors adequats de la vostra xarxa. A més, la GPMC permet realitzar tasques avançades com còpies de seguretat i restauració, informes i delegació de permisos administratius.

Quan solucioneu problemes amb els GPO, eines com **GPResult** i **Modelatge de Polítiques de Grup** poden ajudar a diagnosticar i resoldre problemes. GPResult us permet veure les configuracions de GPO aplicades a un ordinador o usuari específic, mentre que el Modelatge de Polítiques de Grup us permet simular l'aplicació dels GPO per identificar conflictes o discrepàncies.

Seguint les **millors pràctiques per a la gestió de GPO**, incloent provar els GPO en un entorn no productiu, documentar configuracions, utilitzar noms descriptius, implementar filtratge de seguretat i evitar la sobrecomplicació, podeu optimitzar l'eficàcia i eficiència dels vostres GPO.

En general, els GPO ajuden els administradors de TI a simplificar les tasques de gestió de xarxa, aplicar configuracions coherents i millorar la seguretat en les seves xarxes Windows. Adoptar els GPO i les seves eines i millors pràctiques associades pot millorar significativament l'administració de TI i contribuir a un entorn de xarxa ben gestionat.

Per a més informació i orientació detallada sobre la gestió de GPO, podeu consultar la **documentació oficial de Microsoft sobre Group Policy**. Aquest recurs proporciona informació completa, exemples i millors pràctiques per ajudar-vos a utilitzar els GPO de manera efectiva a la vostra xarxa.

## Referències

- [Visió general de Group Policy - Documentació de Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)
- [Consola de gestió de polítiques de grup (GPMC) a Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Solucionar problemes de Group Policy - Documentació de Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)
- [Àmbit i filtratge de les polítiques de grup a Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
