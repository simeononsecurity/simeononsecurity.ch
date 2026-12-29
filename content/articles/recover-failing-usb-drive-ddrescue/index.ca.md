---
title: "Com recuperar fitxers d’una unitat USB que falla amb GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Recupera fitxers d’una unitat USB que falla al Linux. Reprèn la creació d’una imatge amb GNU ddrescue mitjançant un fitxer de mapa i verifica els fitxers recuperats."
genre: ["Recuperació de dades", "Linux"]
tags: ["GNU ddrescue", "recuperació de fitxers USB", "creació d’imatges de disc", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Una memòria USB al costat d’una unitat portàtil, amb un rastre de llum blava entre totes dues."
coverCaption: ""
---

Quan la teva unitat USB dona errors de lectura, el Linux encara en mostra la capacitat esperada? Si la unitat continua connectada, **crea una imatge de tota la unitat amb GNU ddrescue**. Desa la imatge de disc (una còpia de tot el dispositiu) i el fitxer de mapa (un registre del progrés de la còpia) en una altra unitat física.

Reprèn la còpia amb el fitxer de mapa i recupera els fitxers des de la imatge. Si perdre els fitxers seria inacceptable, atura’t i recorre a un servei professional de recuperació.

L’exercici fa servir una imatge de 16 MiB amb dos fitxers coneguts. Copiaràs el primer MiB, reprendràs la còpia amb el mateix fitxer de mapa i verificaràs els fitxers recuperats amb les sumes de verificació SHA-256 originals.

## Decideix si t’has d’aturar

**Atura’t i contacta amb un servei professional de recuperació** si no tens cap còpia de seguretat i perdre els fitxers seria inacceptable. Fes el mateix si el connector està malmès, la unitat s’escalfa més del normal, el Linux mostra una capacitat incorrecta o el dispositiu es desconnecta repetidament. Desconnecta la unitat quan s’hagi aturat la creació de la imatge. Evita tornar-la a connectar o intentar reparar-la repetidament.

Prova de fer una primera passada per crear la imatge si la unitat USB continua connectada, mostra la capacitat esperada i acceptes el risc de perdre dades. Mantén l’origen desmuntat. No formatïs la unitat que falla, no en reparis el sistema de fitxers ni hi desis res. Consulta les [recomanacions de seguretat de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Practica amb una imatge de prova

Obre un terminal al Debian o a l’Ubuntu amb accés d’administrador per instal·lar les eines de l’exercici. El paquet s’anomena `gddrescue` i l’ordre per crear la imatge és `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Crea l’origen i desa les sumes de verificació

Obre una sessió nova de terminal per fer l’exercici. Un cop creat el directori temporal, executa totes les ordres amb el teu usuari habitual i amb fitxers normals. El sistema de fitxers FAT comença al principi de la imatge, de manera que l’exercici no necessita una taula de particions ni muntar la imatge.

```bash
lab=$(mktemp -d) && cd "$lab" || exit 1
mkdir originals recovered
printf '123,456\n' > originals/REPORT.TXT
head -c 2097152 /dev/zero | LC_ALL=C tr '\000' 'A' > originals/SAMPLE.BIN
(cd originals && sha256sum REPORT.TXT SAMPLE.BIN) > SHA256SUMS

truncate -s 16M source.img
mkfs.fat source.img
mcopy -i source.img originals/REPORT.TXT originals/SAMPLE.BIN ::
```

### Copia el primer MiB i reprèn la còpia

La primera ordre limita la còpia a **1 MiB**. Així saps en quin punt s’aturarà la còpia de les dades de prova en bon estat. L’exercici no introdueix errors de lectura.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

La imatge hauria de tenir 1.048.576 bytes. El fitxer de mapa registra els intervals que ddrescue ha copiat. Conserva **els mateixos fitxers d’entrada, de sortida i de mapa** i treu el límit de mida. Ddrescue omet els intervals ja copiats i copia la resta. Consulta el [manual de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Si les imatges coincideixen, la mida serà de 16.777.216 bytes i `cmp` no mostrarà res. Una unitat real pot tenir intervals il·legibles. Perquè la imatge sigui completa, el total `rescued` del mapa ha de coincidir amb la mida de l’origen, i `non-tried`, `non-trimmed`, `non-scraped` i `bad-sector` han de ser zero. El fet que l’ordre hagi acabat no garanteix una imatge completa.

### Extreu i verifica tots dos fitxers

Llegeix els fitxers de `rescue.img` i escriu-los al directori separat `recovered`. Comprova-hi les sumes amb la llista generada a partir dels originals.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

A la sortida en anglès, totes dues línies haurien d’acabar amb `OK`. Si una suma no coincideix o hi manca un fitxer, la verificació ha fallat. En una recuperació real sense sumes prèvies, obre o prova els fitxers recuperats en un suport d’emmagatzematge en bon estat. Poder obrir-los dona menys garanties que comprovar que les sumes coincideixen.

## Crea una imatge de la unitat que falla al Linux

### Verifica l’origen i la destinació

Identifica el **dispositiu USB sencer** pel tipus de connexió, el model, el número de sèrie si està disponible i la mida. Per crear la imatge, fes servir l’entrada del disc, com ara `/dev/sdb`. Desmunta totes les particions muntades de l’origen amb el gestor de fitxers o amb `umount`. Confirma que ni l’origen ni les seves particions mostren punts de muntatge.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Fes servir **una altra unitat física** amb espai per a tota la capacitat de la unitat USB i per als fitxers recuperats. Tria un sistema de fitxers que admeti una imatge d’aquesta mida. Substitueix `/mnt/healthy` pel punt de muntatge real de la destinació. Comprova quin dispositiu de l’arbre que mostra `lsblk` correspon a l’origen indicat per `findmnt`.

Per exemple, si `findmnt` mostra `/dev/sdc1`, comprova que `lsblk` mostri la partició sota `/dev/sdc` i que la unitat USB que falla sigui un altre dispositiu, com ara `/dev/sdb`. Atura’t si el punt de muntatge no existeix o si no pots confirmar que la destinació és en una altra unitat física.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Assigna a `source` l’enllaç verificat al dispositiu sencer dins de `/dev/disk/by-id/`, sense sufix de partició. Situa `recovery` a la unitat en bon estat. Crea un directori nou per a cada dispositiu USB. Si no pots crear el directori o tens dubtes sobre l’enllaç d’origen, atura’t i comprova els camins.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Fes la primera passada

Comprova l’ordre dels arguments abans de confirmar. L’origen va primer, el fitxer d’imatge segon i el fitxer de mapa tercer. `--no-scrape` omet la fase de lectura minuciosa perquè ddrescue dediqui menys esforç a les zones difícils durant la primera passada.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Si t’has d’aturar, prem **Ctrl+C** i deixa que ddrescue desi el fitxer de mapa i acabi. Abans de reprendre la còpia, torna a confirmar la identitat del dispositiu i l’estat de muntatge. Torna a executar la mateixa ordre amb la mateixa imatge i el mateix fitxer de mapa. Mantén-los junts durant la recuperació i després. Consulta les [opcions de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Recupera els fitxers des de la imatge

Si l’eina de recuperació llegeix el sistema de fitxers de la imatge, prova de copiar els fitxers amb els noms i les carpetes intactes. Fes servir una eina que obri la imatge en mode de només lectura. Treballa sobre una còpia de la imatge si vols provar de reparar el sistema de fitxers.

Si no es pot llegir el sistema de fitxers, prova **PhotoRec** amb la imatge. Al Debian o a l’Ubuntu, instal·la el paquet `testdisk` per obtenir l’ordre `photorec`. PhotoRec cerca signatures de fitxers i, en general, no conserva els noms originals ni l’estructura de directoris.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Selecciona la partició corresponent a la imatge i tria **Search** (Cerca). Tria **Other** (Altres) per a FAT, exFAT o NTFS. Si PhotoRec ofereix **Whole** (Sencera) per a un sistema de fitxers malmès, tria aquesta opció per examinar tota la partició seleccionada.

Selecciona `photorec-output` a la unitat en bon estat. PhotoRec desa els fitxers recuperats en carpetes `recup_dir.*`. Consulta la [guia pas a pas de PhotoRec](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) per veure les pantalles de selecció.

### Decideix si tornes a llegir les zones il·legibles

Comprova els fitxers recuperats abans de tornar a llegir la unitat USB. Si encara falten fitxers essencials i la unitat es manté estable, confirma la identitat de l’origen i l’estat de muntatge abans de fer una passada addicional. Aquesta ordre també permet la fase de lectura minuciosa. El nombre de reintents no limita el temps.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Atura’t si la unitat comença a desconnectar-se, s’escalfa o empitjoren els problemes de lectura. Si ddrescue recupera més dades, repeteix l’extracció en un directori de sortida nou per conservar els fitxers anteriors. Recorre a un servei professional si els fitxers pendents ho justifiquen.

## Conserva els fitxers recuperats i verificats

Copia els fitxers recuperats que hagis verificat a una altra ubicació en bon estat. Mantén junts la imatge i el fitxer de mapa fins que hagis comprovat els fitxers que necessitaves. Per a altres plataformes i situacions, consulta la [comparativa d’eines de recuperació de dades](/articles/best-data-recovery-tools-recover-lost-files/).
